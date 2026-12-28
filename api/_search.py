"""Python port of ``site/src/assets/search.js`` for the Darts search index.

``search(items, query)`` ranks raw ``search-index.json`` entries (keys ``id``,
``n``, ``d``, ``m``, ``r``, ``x``, ``kw``, ``a``, ``k``, ``rk``, ``p``, ``v``)
best first. It mirrors the JS implementation exactly: the same NFKD
normalisation, stop words, stemming, field weights, synonym fallback, all-terms
bonus and tie-breaking.

KEEP IN SYNC with ``site/src/assets/search.js``. The shared fixtures in
``tests/search-fixtures.json`` (run against ``tests/search-index-sample.json``
by ``tests/search_parity.mjs`` and ``tests/test_search_parity.py``) fail when
the two implementations drift apart.

Standard library only.
"""
from __future__ import annotations

import re
import string
import unicodedata

_COMBINING = re.compile(r"[\u0300-\u036f]")
_TOKEN_SPLIT = re.compile(r"[^a-z0-9]+")
_SUFFIX = re.compile(r"(ing|ers|er|es|s|ed)$")

STOP = {
    "a", "an", "the", "to", "for", "of", "and", "my", "me", "i", "with", "help", "how", "do",
    "in", "on", "something", "need", "skill", "skills", "dart", "darts", "make", "create", "build",
    "want", "use", "using", "pulled", "from", "that", "this", "can", "would", "like", "into", "get",
    "give", "please", "best", "should", "could",
}

GENERIC = {
    "plan", "plans", "planning", "guide", "guides", "checklist", "template", "templates",
    "builder", "writer", "helper", "assistant", "workflow", "framework", "playbook",
    "system", "process", "strategy", "overview", "summary", "basic", "basics",
}

SYNONYMS = {
    "jira": ["sprint", "agile", "backlog", "ticket", "pm", "scrum", "roadmap"],
    "sprint": ["agile", "scrum", "standup", "retrospective", "product", "jira"],
    "table": ["spreadsheet", "xlsx", "excel", "csv", "markdown", "matrix", "report"],
    "report": ["summary", "analysis", "metrics", "dashboard", "status", "memo"],
    "reports": ["summary", "analysis", "metrics", "dashboard", "status", "memo"],
    "cv": ["resume", "job", "career", "interview", "cover"],
    "budget": ["finance", "expense", "money", "ledger", "cash"],
    "lease": ["rent", "tenant", "contract", "legal", "landlord"],
    "accessibility": ["wcag", "aria", "contrast", "a11y", "screenreader"],
    "email": ["outreach", "newsletter", "reply", "cold", "inbox"],
    "linkedin": ["social", "content", "outreach", "marketing", "post", "newsletter", "personal"],
    "distribution": ["marketing", "launch", "growth", "social", "channel", "content", "campaign"],
    "grow": ["growth", "marketing", "acquisition", "launch", "audience", "distribution"],
    "plumber": ["plumbing", "trades", "contractor", "quote", "repair"],
    "escrow": ["property", "closing", "real", "lease", "contract"],
    "401k": ["retirement", "pension", "investing", "finance", "savings"],
    "taxation": ["tax", "deduction", "filing", "accounting", "finance"],
    "dissertation": ["thesis", "academic", "research", "paper", "writing"],
    "bibliography": ["citation", "citations", "reference", "references", "academic"],
    "k8s": ["kubernetes", "container", "cluster", "devops", "helm"],
    "groceries": ["grocery", "meal", "food", "budget", "shopping"],
    "passport": ["visa", "travel", "embassy", "immigration", "documents"],
}

# JS sorts equal scores with String#localeCompare. ICU's order for the ASCII
# characters used in skill names is captured here so the port breaks ties the
# same way; anything outside it falls back to a decomposed code point key.
_PUNCT_ORDER = " _-,;:!?.'\"()@*/&#%+="
_PRIMARY: dict[str, int] = {ch: i for i, ch in enumerate(_PUNCT_ORDER)}
_BASE = len(_PUNCT_ORDER)
for _i, _ch in enumerate(string.digits):
    _PRIMARY[_ch] = _BASE + _i
_BASE += len(string.digits)
for _i, _ch in enumerate(string.ascii_lowercase):
    _PRIMARY[_ch] = _BASE + _i


def _collate_key(s: str) -> tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]:
    """Sort key approximating JS ``localeCompare`` (primary, accents, case)."""
    primary: list[int] = []
    secondary: list[int] = []
    tertiary: list[int] = []
    for ch in s:
        decomposed = unicodedata.normalize("NFD", ch)
        base = decomposed[0].lower()
        if base in _PRIMARY:
            primary.append(_PRIMARY[base])
        else:
            primary.append(10**6 + ord(base))
        secondary.append(sum(ord(mark) for mark in decomposed[1:]))
        tertiary.append(0 if ch == ch.lower() else 1)
    return tuple(primary), tuple(secondary), tuple(tertiary)


def norm(s: str | None) -> str:
    if not s:
        return ""
    return _COMBINING.sub("", unicodedata.normalize("NFKD", s.lower()))


def terms(q: str | None) -> list[str]:
    return [t for t in _TOKEN_SPLIT.split(norm(q)) if t and t not in STOP]


def stem_match(hay: str, t: str) -> bool:
    if not hay:
        return False
    if t in hay:
        return True
    if len(t) > 4:
        s = _SUFFIX.sub("", t, count=1)
        if len(s) > 3 and s in hay:
            return True
    return False


def _fields(it: dict) -> dict[str, str]:
    return {
        "_n": norm(it.get("n")),
        "_r": norm((it.get("m") or "") + " " + (it.get("r") or "")),
        "_d": norm(it.get("d")),
        "_x": norm(it.get("x")),
        "_kw": norm(it.get("kw")),
        "_a": norm(it.get("a")),
    }


def search(items: list[dict], query: str) -> list[dict]:
    ts = terms(query)
    if not ts:
        return []
    has_specific = any(t not in GENERIC for t in ts)
    scored: list[tuple[dict, float]] = []
    for it in items:
        f = _fields(it)
        score = 0.0
        matched_all = True
        spec_hits = 0
        for t in ts:
            s = 0.0
            if stem_match(f["_n"], t):
                s += 8
            if stem_match(f["_r"], t):
                s += 4
            if stem_match(f["_d"], t):
                s += 2.5
            if stem_match(f["_kw"], t):
                s += 2
            if stem_match(f["_x"], t):
                s += 1.5
            if stem_match(f["_a"], t):
                s += 1
            if not s and t in SYNONYMS:
                for syn in SYNONYMS[t]:
                    if (stem_match(f["_n"], syn) or stem_match(f["_d"], syn)
                            or stem_match(f["_kw"], syn) or stem_match(f["_r"], syn)):
                        s = max(s, 1.8)
            if not s:
                matched_all = False
            else:
                if has_specific and t in GENERIC:
                    s *= 0.35
                else:
                    spec_hits += 1
            score += s
        if score > 0:
            scored.append((it, score + (10.0 if matched_all else 0.0) + spec_hits * 2.5))
    scored.sort(key=lambda pair: (-pair[1], _collate_key(pair[0].get("n") or "")))
    return [it for it, _ in scored]
