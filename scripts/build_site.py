#!/usr/bin/env python3
"""Build the Darts website.

Reads skills/*/source.json, the skill folders and taxonomy/taxonomy.json,
and writes a static site to site/dist/. Python standard library only.

    python scripts/build_site.py              # public build: approved skills only
    python scripts/build_site.py --preview    # also skills awaiting human sign-off
    python scripts/build_site.py --sample     # preview, plus batch candidates as sample data

Everything read from a skill is treated as untrusted text: it is HTML-escaped
and never executed. Only http(s) links are written into pages.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import io
import json
import os
import re
import shutil
import string
import sys
import zipfile
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "site" / "src"
DIST = ROOT / "site" / "dist"
REPO_URL = "https://github.com/alphaahad/darts"
ZIP_TIME = (2026, 1, 1, 0, 0, 0)  # fixed timestamp so zips are reproducible
SKIP_NAMES = {"source.json", ".DS_Store", "Thumbs.db", "desktop.ini", "__pycache__", ".git"}
SAMPLE_MIN = 5  # below this many skills, --preview falls back to batch sample data

AUDIENCE_PLAIN = {
    "everyone": "Anyone",
    "professional": "People who do this work",
    "specialist": "Specialists",
    "students": "Students",
    "parents": "Parents and carers",
    "seniors": "Older adults",
    "small-business": "Small businesses",
    "freelancers": "Freelancers",
    "accessibility": "People using assistive tech",
    "non-native": "Second-language speakers",
}
TOOL_PLAIN = {"claude": "Claude", "gemini": "Gemini", "codex": "Codex", "other": "Other assistants"}
RISK = {
    "A": ("Instructions only", "Plain written instructions your assistant reads. It runs no programs of its own and does not go online."),
    "B": ("Runs programs on your computer", "The programs come with the skill and stay on your computer: it does not go online. Skills like this need two reviews and a test in a sealed computer before approval."),
    "C": ("Goes online", "Connects only to the websites or services listed on this label. Skills like this need two reviews and a test with every connection watched before approval."),
}

# ---------------------------------------------------------------- helpers

def esc(value) -> str:
    return html.escape("" if value is None else str(value), quote=True)


def safe_url(url) -> str | None:
    if isinstance(url, str) and re.match(r"^https?://[^\s\"'<>]+$", url):
        return url
    return None


def link(url, text, cls="") -> str:
    u = safe_url(url)
    c = f' class="{cls}"' if cls else ""
    if not u:
        return esc(text)
    return f'<a href="{esc(u)}"{c} rel="noopener">{esc(text)}</a>'


def fmt_date(value) -> str:
    try:
        d = dt.date.fromisoformat(str(value))
    except (TypeError, ValueError):
        return esc(value or "")
    return f"{d.day} {d.strftime('%B')} {d.year}"


def nice_name(name: str, sid: str) -> str:
    if name and (name != name.lower() or " " in name):
        return name
    words = (name or sid).replace("_", "-").split("-")
    small = {"and", "of", "for", "to", "the", "a", "in", "on"}
    out = []
    for i, w in enumerate(words):
        if w.upper() in {"PDF", "CV", "ADHD", "MCP", "UI", "SEO", "AB", "K12", "ELI5"}:
            out.append(w.upper())
        elif i and w in small:
            out.append(w)
        else:
            out.append(w[:1].upper() + w[1:])
    return " ".join(out)


def plural(n: int, one: str, many: str | None = None) -> str:
    return f"{n} {one if n == 1 else (many or one + 's')}"


def human_size(n: int) -> str:
    if n < 1024:
        return f"{n} bytes"
    if n < 1024 * 1024:
        return f"{n / 1024:.0f} KB"
    return f"{n / 1024 / 1024:.1f} MB"


def repo_short(url: str) -> str:
    m = re.match(r"https?://github\.com/([^/]+/[^/#?]+)", url or "")
    return m.group(1).removesuffix(".git") if m else (url or "")


def inline_md(text: str) -> str:
    """Escape, then allow `code`, **bold** and [text](https://link)."""
    out = esc(text)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)

    def _lnk(m):
        u = html.unescape(m.group(2))
        return f'<a href="{esc(u)}" rel="noopener">{m.group(1)}</a>' if safe_url(u) else m.group(1)

    out = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", _lnk, out)
    out = re.sub(r"(?<![\"'>=])(https?://[^\s<]+[^\s<.,;)])", r'<a href="\1" rel="noopener">\1</a>', out)
    return out


def render_md(text: str) -> str:
    """A small Markdown subset for CHANGES.md: headings, paragraphs, lists, pipe tables."""
    lines = text.replace("\r\n", "\n").split("\n")
    out, para, i = [], [], 0

    def flush():
        if para:
            out.append("<p>" + "<br>".join(inline_md(p) for p in para) + "</p>")
            para.clear()

    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            flush(); i += 1; continue
        m = re.match(r"^(#{1,6})\s+(.*)", ln)
        if m:
            flush()
            lvl = min(len(m.group(1)) + 2, 6)
            out.append(f"<h{lvl}>{inline_md(m.group(2))}</h{lvl}>")
            i += 1; continue
        if ln.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            flush()
            cells = lambda s: [c.strip() for c in s.strip().strip("|").split("|")]
            head = cells(ln)
            i += 2
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(cells(lines[i])); i += 1
            t = ['<div class="table-wrap"><table><thead><tr>']
            t += [f'<th scope="col">{inline_md(h)}</th>' for h in head]
            t.append("</tr></thead><tbody>")
            for r in rows:
                t.append("<tr>" + "".join(f"<td>{inline_md(c)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t)); continue
        if re.match(r"^\s*([-*]|\d+\.)\s+", ln):
            flush()
            ordered = bool(re.match(r"^\s*\d+\.", ln))
            items = []
            while i < len(lines) and re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]):
                items.append(re.sub(r"^\s*([-*]|\d+\.)\s+", "", lines[i])); i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline_md(x)}</li>" for x in items) + f"</{tag}>")
            continue
        para.append(ln.strip()); i += 1
    flush()
    return "\n".join(out)


# ---------------------------------------------------------------- data

def load_taxonomy():
    t = json.loads((ROOT / "taxonomy" / "taxonomy.json").read_text(encoding="utf-8"))
    markets = t["markets"]
    roles = {}
    for m in markets:
        for r in m["roles"]:
            roles[f"{m['id']}/{r['id']}"] = (m, r)
    return t, markets, roles


def skill_files(folder: Path):
    """Regular files in a skill folder (no symlinks), excluding source.json."""
    files = []
    for dirpath, dirnames, filenames in os.walk(folder, followlinks=False):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_NAMES and not (Path(dirpath) / d).is_symlink())
        for f in sorted(filenames):
            p = Path(dirpath) / f
            if f in SKIP_NAMES or p.is_symlink() or not p.is_file():
                continue
            if p.parent == folder and f == "source.json":
                continue
            files.append(p)
    return files


def load_skills(statuses, roles):
    skills, warnings = [], []
    for sj in sorted((ROOT / "skills").glob("*/source.json")):
        try:
            data = json.loads(sj.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            warnings.append(f"{sj.parent.name}: unreadable source.json ({e})")
            continue
        status = (data.get("review") or {}).get("status")
        if status not in statuses:
            continue
        if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", str(data.get("id", ""))) or data["id"] != sj.parent.name:
            warnings.append(f"{sj.parent.name}: id does not match folder; skipped")
            continue
        if data.get("categories", {}).get("primary") not in roles:
            warnings.append(f"{data['id']}: unknown primary role {data.get('categories', {}).get('primary')}; skipped")
            continue
        data["_folder"] = sj.parent
        data["_sample"] = False
        skills.append(data)
    return skills, warnings


def load_sample(existing_ids, roles):
    """Batch candidates mapped onto the source.json shape, clearly marked as sample data."""
    out = []
    for bj in sorted((ROOT / "candidates").glob("batch-*/batch.json")):
        try:
            data = json.loads(bj.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if isinstance(data, dict):
            data = data.get("candidates", [])
        for c in data:
            if not isinstance(c, dict) or not all(k in c for k in ("id", "name", "description", "categories", "source", "authors", "license")):
                continue
            if c["id"] in existing_ids or str(c.get("status", "")).startswith("rejected"):
                continue
            if c.get("categories", {}).get("primary") not in roles:
                continue
            scan = c.get("scan", {})
            risk = (c.get("first_pass") or {}).get("suggested_risk_class") or scan.get("suggested_min_class") or "A"
            out.append({
                "id": c["id"], "name": c["name"], "description": c["description"],
                "categories": c["categories"], "source": c["source"], "authors": c["authors"],
                "license": c["license"], "labels": [], "modified": False,
                "content_sha256": scan.get("content_sha256", ""), "risk_class": risk,
                "capabilities": None,
                "review": {"status": "awaiting-sign-off", "reviewers": [], "ai_assisted": True,
                           "standard_version": "1.2", "approved": None, "next_review_due": None,
                           "checklist": None},
                "_folder": None, "_sample": True,
            })
            existing_ids.add(c["id"])
    return out


# ---------------------------------------------------------------- page pieces

class Site:
    def __init__(self, args):
        self.args = args
        self.preview = args.preview or args.sample
        bp = (args.base_path or "/").strip()
        if not bp.startswith("/"):
            bp = "/" + bp
        if not bp.endswith("/"):
            bp += "/"
        self.base_path = bp
        self.tpl = {p.stem: string.Template(p.read_text(encoding="utf-8")) for p in (SRC / "templates").glob("*.html")}
        self.taxonomy, self.markets, self.roles = load_taxonomy()
        statuses = {"approved"} | ({"awaiting-sign-off"} if self.preview else set())
        self.skills, self.warnings = load_skills(statuses, self.roles)
        if args.sample or (self.preview and len(self.skills) < SAMPLE_MIN):
            self.skills += load_sample({s["id"] for s in self.skills}, self.roles)
        self.skills.sort(key=lambda s: nice_name(s["name"], s["id"]).lower())
        for s in self.skills:
            s["_name"] = nice_name(s["name"], s["id"])
            prim = s["categories"]["primary"]
            s["_roles"] = [prim] + [r for r in s["categories"].get("also", []) if r in self.roles and r != prim]
        self.by_role = {k: [] for k in self.roles}
        for s in self.skills:
            for r in s["_roles"]:
                self.by_role[r].append(s)

    # -- layout
    def page(self, rel_path: str, title: str, body: str, description: str, current: str = "", body_class: str = "", root_override: str | None = None):
        depth = rel_path.count("/")
        root = root_override if root_override is not None else ("../" * depth)
        nav = []
        for key, href, label in [("browse", "markets/", "Browse Fields"), ("safety", "safety/", "Safety Standard"),
                                 ("credits", "credits/", "Credits Policy"), ("contribute", "contribute/", "Suggest a Skill"),
                                 ("about", "about/", "About")]:
            cur = ' aria-current="page"' if key == current else ""
            nav.append(f'<li><a href="{root}{href}"{cur}><span>{label}</span><span>&rarr;</span></a></li>')
        banner = ""
        if self.preview:
            banner = ('<div class="preview-banner" role="note"><div class="wrap">'
                      "<strong>Preview build.</strong> This copy includes skills still awaiting human sign-off. "
                      "They are marked on every page and are not part of the public site yet.</div></div>")
        intro = f'\n<script src="{root}assets/intro.js"></script>' if body_class == "home" else ""
        out = self.tpl["base"].substitute(
            title=esc(title), description=esc(description), root=root, body=body,
            nav="\n".join(nav), preview_banner=banner, body_class=body_class,
            intro_script=intro, repo=REPO_URL, year=dt.date.today().year,
        )
        dest = DIST / rel_path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(out, encoding="utf-8")

    def skill_url(self, s, root):
        return f"{root}skills/{s['id']}/"

    def badges(self, s, compact=False):
        b = []
        if s["review"]["status"] == "awaiting-sign-off":
            b.append('<span class="badge badge-pending">Awaiting human sign-off</span>')
        elif s["review"]["status"] == "review-overdue":
            b.append('<span class="badge badge-pending">Review overdue</span>')
        if s.get("_sample"):
            b.append('<span class="badge badge-pending">Sample data</span>')
        labels = s.get("labels") or []
        if "verified-creator" in labels:
            b.append('<span class="badge badge-verified"><svg aria-hidden="true" viewBox="0 0 16 16" width="14" height="14"><path d="M3 8.5l3 3 7-7" fill="none" stroke="currentColor" stroke-width="2"/></svg>Verified creator</span>')
        if s.get("modified"):
            b.append('<span class="badge">Changed by Darts</span>')
        if "non-commercial" in labels:
            b.append('<span class="badge">Non-commercial use only</span>')
        if "copyleft" in labels:
            b.append(f'<span class="badge">Copyleft: changes stay under {esc(s.get("license"))}</span>')
        if "no-derivatives" in labels:
            b.append('<span class="badge">No changes allowed</span>')
        return f'<span class="badges">{"".join(b)}</span>' if b else ""

    def authors_text(self, s, links=True):
        names = [a for a in s.get("authors", []) if a.get("name")]
        parts = [link(a.get("url"), a["name"].rstrip(".")) if links else esc(a["name"].rstrip(".")) for a in names]
        if len(parts) <= 2:
            return " and ".join(parts)
        return ", ".join(parts[:-1]) + " and " + parts[-1]

    def skill_row(self, s, root, heading="h3"):
        cats = s["categories"]
        m, r = self.roles[cats["primary"]]
        data = {
            "audience": " ".join(cats.get("audience", [])),
            "level": cats.get("level", ""),
            "task": " ".join(cats.get("task", [])),
            "tools": " ".join(cats.get("tools", [])),
        }
        attrs = " ".join(f'data-{k}="{esc(v)}"' for k, v in data.items())
        risk = s.get("risk_class", "A")
        return f"""<li class="skill-row" {attrs}>
  <{heading} class="skill-row-name"><a href="{self.skill_url(s, root)}">{esc(s['_name'])}</a></{heading}>
  <p class="skill-row-desc">{esc(s['description'])}</p>
  <p class="skill-row-meta"><span>By {self.authors_text(s, links=False)}</span><span>{esc(r['name'])}</span><span class="risk-inline"><b class="risk-letter" aria-hidden="true">{esc(risk)}</b>{esc(RISK.get(risk, ('',))[0])}</span>{self.badges(s)}</p>
</li>"""

    def facets(self, skills):
        tax = self.taxonomy["facets"]
        groups = [("audience", "Who it's for", AUDIENCE_PLAIN), ("level", "Experience needed", None),
                  ("task", "What it does", None), ("tools", "Works with", TOOL_PLAIN)]
        out = []
        for key, legend, plain in groups:
            counts = {}
            for s in skills:
                v = s["categories"].get(key)
                for x in ([v] if isinstance(v, str) else (v or [])):
                    counts[x] = counts.get(x, 0) + 1
            if len(counts) < 2 and key != "audience":
                continue
            if not counts:
                continue
            order = list(tax[key]["values"].keys())
            opts = []
            for val in order:
                if val not in counts:
                    continue
                label = (plain or {}).get(val) or val.capitalize()
                hint = tax[key]["values"][val]
                opts.append(f'<label class="chip" title="{esc(hint)}"><input type="checkbox" name="{key}" value="{esc(val)}"><span>{esc(label)} <span class="chip-n">{counts[val]}</span></span></label>')
            out.append(f'<fieldset><legend>{legend}</legend><div class="chips">{"".join(opts)}</div></fieldset>')
        if not out:
            return ""
        return f"""<details class="facets" data-facets>
  <summary>Filter these skills</summary>
  <form class="facets-form" aria-label="Filter skills">{''.join(out)}
    <button type="reset" class="btn-text">Clear filters</button>
  </form>
</details>"""

    def skill_list(self, skills, root, empty_html, heading="h3"):
        if not skills:
            return empty_html
        rows = "\n".join(self.skill_row(s, root, heading) for s in skills)
        return f"""<div class="listing" data-listing>
  {self.facets(skills) if len(skills) > 2 else ''}
  <div class="listing-main">
    <p class="listing-count" aria-live="polite" data-count>{plural(len(skills), 'skill')}</p>
    <ul class="skill-list" role="list">{rows}</ul>
    <p class="listing-none" data-none hidden>No skills match these filters. <button type="button" class="btn-text" data-clear>Clear filters</button></p>
  </div>
</div>"""

    # -- skill facts label (used on skill pages and the home card)
    def facts_label(self, s, root, heading="h2", stamp=True, compact=False):
        risk = s.get("risk_class", "A")
        rname, rdesc = RISK.get(risk, ("Unknown", ""))
        cap = s.get("capabilities")
        rows = []
        if cap is None:
            rows.append(("What it can do", "Not declared yet. This is sample data from a review batch."))
        else:
            ex = cap.get("executes_code")
            rows.append(("Runs programs", "No" if not ex else "Yes: " + ", ".join(esc(x) for x in ex)))
            net = cap.get("network") or []
            rows.append(("Goes online", "No" if not net else "Only to:<ul class=\"fl-list\">" + "".join(f"<li>{esc(d)}</li>" for d in net) + "</ul>"))
            fs = cap.get("filesystem") or {}

            def scope(v, verb):
                if v == "none":
                    return "No"
                if v == "working-folder":
                    return f"Only in the folder you give it"
                if isinstance(v, list):
                    return "Only " + ", ".join(f"<code>{esc(p)}</code>" for p in v)
                return esc(v)

            rows.append(("Reads your files", scope(fs.get("read"), "read")))
            rows.append(("Changes your files", scope(fs.get("write"), "write")))
            cred = cap.get("credentials") or []
            rows.append(("Passwords or keys", "None" if not cred else "Asks for " + ", ".join(f"<code>{esc(c)}</code>" for c in cred)))
            pk = cap.get("installs_packages") or []
            rows.append(("Installs software", "No" if not pk else ", ".join(f"<code>{esc(p)}</code>" for p in pk)))
            de = cap.get("destructive_actions") or []
            rows.append(("Deletes or overwrites", "No" if not de else "Only after asking you: " + ", ".join(esc(d) for d in de)))
            rows.append(("Lasting changes", "None to your computer or assistant"))
        rv = s["review"]
        status = rv.get("status")
        if status == "approved":
            stamp_txt, review_txt = "Approved", f"Approved {fmt_date(rv.get('approved'))}"
        elif status == "review-overdue":
            stamp_txt, review_txt = "Review overdue", "Re-review overdue"
        else:
            stamp_txt, review_txt = "Awaiting sign-off", "First pass done. Awaiting human sign-off."
        src = s["source"]
        commit = src.get("commit", "")
        tree = f"{src['url'].rstrip('/')}/tree/{commit}/{src.get('path', '')}".rstrip("/") if commit else src["url"]
        if compact:
            keep = {"Runs programs", "Goes online", "Reads your files", "Changes your files", "Passwords or keys", "What it can do"}
            rows = [(k, v) for k, v in rows if k in keep]
        cap_rows = "".join(f'<div class="fl-row"><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows)
        risk_desc = "" if compact else f"<br>{esc(rdesc)}"
        orig_row = "" if compact else f'<div class="fl-row"><dt>Original</dt><dd>{link(tree, repo_short(src["url"]))} at <code>{esc(commit[:7])}</code></dd></div>'

        stamp_html = f'<span class="fl-stamp" aria-hidden="true">{stamp_txt}</span>' if stamp else ""
        return f"""<section class="facts" aria-labelledby="fl-{esc(s['id'])}-{heading}">
  {stamp_html}
  <{heading} class="fl-title" id="fl-{esc(s['id'])}-{heading}">Dart facts</{heading}>
  <p class="fl-sub">{esc(s['_name'])}</p>
  <div class="fl-risk"><span class="fl-risk-letter">{esc(risk)}</span><span><b>Class {esc(risk)}</b><br>{esc(rname)}{risk_desc}</span></div>
  <dl class="fl-rows">{cap_rows}</dl>
  <dl class="fl-rows fl-credit">
    <div class="fl-row"><dt>Made by</dt><dd>{self.authors_text(s)}</dd></div>
    <div class="fl-row"><dt>Licence</dt><dd>{esc(s.get('license'))}</dd></div>
    {orig_row}
    <div class="fl-row"><dt>Review</dt><dd>{review_txt}</dd></div>
  </dl>
</section>"""

    # -- zip
    def build_zip(self, s):
        folder = s["_folder"]
        files = skill_files(folder)
        buf = io.BytesIO()
        listing = []
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
            for p in files:
                rel = p.relative_to(folder).as_posix()
                data = p.read_bytes()
                zi = zipfile.ZipInfo(f"{s['id']}/{rel}", ZIP_TIME)
                zi.compress_type = zipfile.ZIP_DEFLATED
                zi.external_attr = 0o644 << 16
                z.writestr(zi, data)
                listing.append((rel, len(data)))
            credits = self.credits_txt(s).encode("utf-8")
            zi = zipfile.ZipInfo(f"{s['id']}/CREDITS.txt", ZIP_TIME)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            z.writestr(zi, credits)
            listing.append(("CREDITS.txt", len(credits)))
        out = DIST / "downloads" / f"dart-{s['id']}.zip"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(buf.getvalue())
        return out.stat().st_size, sorted(listing)

    def credits_txt(self, s):
        src = s["source"]
        lines = [
            f"{s['_name']}",
            "",
            "Authors: " + ", ".join(f"{a['name']} ({a.get('role', 'author')})" + (f" {a['url']}" if a.get("url") else "") for a in s["authors"]),
            f"Original: {src['url']}" + (f" (path {src['path']})" if src.get("path") else ""),
            f"Exact version: commit {src.get('commit')}, retrieved {src.get('retrieved')}",
            f"Licence: {s.get('license')} (full text in {s.get('license_file', 'LICENSE')})",
        ]
        if s.get("copyright"):
            lines.append(f"Copyright: {s['copyright']}")
        if s.get("notice_file"):
            lines.append(f"Notice: see {s['notice_file']}")
        if s.get("modified"):
            lines.append(f"Changed by Darts: yes. See {s.get('changes_file') or 'CHANGES.md'}. The original author has not approved these changes unless stated there.")
        else:
            lines.append("Changed by Darts: no. These are the author's files as reviewed.")
        rv = s["review"]
        lines += [
            f"Risk class: {s.get('risk_class')} ({RISK.get(s.get('risk_class'), ('',))[0]})",
            f"Review status: {rv.get('status')}" + (f", approved {rv.get('approved')}" if rv.get("approved") else ""),
            f"Content SHA-256: {s.get('content_sha256')}",
            "",
            f"Listed by Darts, a free, non-commercial collection: {REPO_URL}",
            "Being listed does not mean the author endorses Darts.",
            "",
        ]
        return "\n".join(lines)

    # -- pages
    def build_skill(self, s):
        root = "../../"
        cats = s["categories"]
        m, r = self.roles[cats["primary"]]
        src = s["source"]
        commit = src.get("commit", "")
        path = src.get("path", "")
        base = src["url"].rstrip("/")
        exact = f"{base}/tree/{commit}/{path}".rstrip("/") if commit else base
        latest = f"{base}/tree/HEAD/{path}".rstrip("/") if path else base
        rv = s["review"]

        # install
        if s.get("_sample"):
            install = """<section class="install" aria-labelledby="get"><h2 id="get">Get this skill</h2>
<p class="note">This is sample data from a review batch, so there is no download yet. Skills become downloadable once they are prepared and reviewed.</p></section>"""
            files_html = ""
        else:
            size, listing = self.build_zip(s)
            sid = esc(s["id"])
            pending = ""
            if rv.get("status") != "approved":
                pending = '<p class="note"><strong>Not signed off yet.</strong> A person has not approved this skill. In the public site it stays hidden until they do.</p>'
            caution = ""
            cap = s.get("capabilities") or {}
            bits = []
            if cap.get("executes_code"):
                bits.append("runs programs on your computer")
            if cap.get("network"):
                bits.append("connects to the websites listed on its label")
            if bits:
                caution = ('<p class="note"><strong>Before you add it:</strong> this skill ' + " and ".join(bits) +
                           ". Your assistant should ask before it does; read what it plans to do before you agree.</p>")
            install = f"""<section class="install" aria-labelledby="get">
  <h2 id="get">Get this Dart</h2>
  {pending}
  <p class="install-lead">Download one zip bundle, then drop it into your assistant. No proprietary installer required.</p>
  <p><a class="btn btn-primary" href="{root}downloads/dart-{sid}.zip" download><svg aria-hidden="true" viewBox="0 0 20 20" width="20" height="20"><path d="M10 3v10m0 0l-4-4m4 4l4-4M4 16h12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>Download dart-{sid}.zip <span class="btn-sub">{human_size(size)}</span></a></p>
  {caution}
  <div class="howto">
    <details>
      <summary>Add to Claude (website or desktop app)</summary>
      <ol>
        <li>Download <code>dart-{sid}.zip</code> above. Keep it as a zip; don't open it.</li>
        <li>In Claude, open <strong>Customize</strong> → <strong>Skills</strong> (or <strong>Settings</strong> → <strong>Capabilities</strong> → <strong>Skills</strong>).</li>
        <li>Choose <strong>+</strong> / <strong>Upload a skill</strong> and pick <code>dart-{sid}.zip</code>.</li>
        <li>Make sure the skill is switched on. Claude uses it when your request matches what it's for.</li>
      </ol>
      <p class="small">Skills need a Claude plan that includes them, with file creation and code execution turned on in Settings → Capabilities.</p>
    </details>
    <details>
      <summary>Add to Claude Code</summary>
      <ol>
        <li>Unzip the download. You get a folder called <code>{sid}</code>.</li>
        <li>Move that folder into <code>~/.claude/skills/</code> to use it everywhere, or into <code>.claude/skills/</code> inside one project.</li>
        <li>Start a new Claude Code session. Claude uses the skill when your request matches what it's for, or when you ask for it by name.</li>
      </ol>
      <div class="cmd"><code>unzip dart-{sid}.zip -d ~/.claude/skills/</code><button type="button" class="copy" data-copy="unzip dart-{sid}.zip -d ~/.claude/skills/" aria-label="Copy command"><span class="copy-label">Copy</span></button></div>
    </details>
    <details>
      <summary>Use with Gemini or another assistant</summary>
      <p>Skills are plain folders with a <code>SKILL.md</code> file, an open format that more assistants are adopting.</p>
      <ul>
        <li><strong>Gemini CLI:</strong> unzip the folder into <code>~/.gemini/skills/</code> (or <code>~/.agents/skills/</code>), or into <code>.gemini/skills/</code> / <code>.agents/skills/</code> inside a project, then start a new session or run <code>/skills reload</code>.</li>
        <li><strong>OpenAI Codex:</strong> unzip the folder into <code>~/.codex/skills/</code> (or <code>~/.agents/skills/</code>), or into <code>.codex/skills/</code> inside a project, then use <code>/skills</code> or <code>${sid}</code>.</li>
        <li><strong>Antigravity:</strong> unzip the folder into <code>.agents/skills/</code> inside your project.</li>
        <li><strong>Any chat assistant:</strong> open <code>SKILL.md</code> from the zip and paste it at the start of your conversation, or attach it as a file. This works for instructions-only skills (Class A); skills with programs need an assistant that can run them.</li>
      </ul>
    </details>
  </div>
</section>"""
            items = "".join(f'<li><code>{esc(n)}</code><span>{human_size(b)}</span></li>' for n, b in listing)
            files_html = f"""<section aria-labelledby="files"><h2 id="files">What's in the zip</h2>
<p>{plural(len(listing) - 1, 'file')} exactly as reviewed, plus <code>CREDITS.txt</code> with the credit and review record.</p>
<ul class="filelist" role="list">{items}</ul></section>"""

        # changes
        changes_html = ""
        if s.get("modified"):
            cf = s.get("changes_file") or "CHANGES.md"
            cp = (s["_folder"] / cf) if s.get("_folder") else None
            body = render_md(cp.read_text(encoding="utf-8")) if cp and cp.is_file() else "<p>Details are in CHANGES.md.</p>"
            changes_html = f"""<section aria-labelledby="changes"><h2 id="changes">Changed by Darts</h2>
<p>We changed this skill after review. Every change is listed below and in <code>{esc(cf)}</code> in the zip. The author has not approved these changes unless it says so.</p>
<details class="changes"><summary>Read the list of changes</summary><div class="prose">{body}</div></details></section>"""

        # who
        aud = ", ".join(AUDIENCE_PLAIN.get(a, a) for a in cats.get("audience", []))
        lvl = self.taxonomy["facets"]["level"]["values"].get(cats.get("level"), cats.get("level", ""))
        tasks = ", ".join(self.taxonomy["facets"]["task"]["values"].get(t, t) for t in cats.get("task", []))
        tools = ", ".join(TOOL_PLAIN.get(t, t) for t in cats.get("tools", [])) or "Not stated"
        also = [self.roles[x] for x in s["_roles"][1:]]
        also_html = ""
        if also:
            also_html = '<div class="dl-row"><dt>Also listed in</dt><dd>' + ", ".join(
                f'<a href="{root}markets/{am["id"]}/{ar["id"]}/">{esc(ar["name"])}</a>' for am, ar in also) + "</dd></div>"

        # review record
        reviewers = ", ".join(esc(x) for x in rv.get("reviewers", [])) or "Not recorded"
        rec = [
            ("Status", {"approved": "Approved", "awaiting-sign-off": "Awaiting human sign-off",
                        "review-overdue": "Review overdue"}.get(rv.get("status"), esc(rv.get("status")))),
            ("Reviewed by", reviewers + (" (AI-assisted first pass)" if rv.get("ai_assisted") and "AI" not in reviewers else "")),
        ]
        if rv.get("approved"):
            rec.append(("Approved", fmt_date(rv["approved"])))
        if rv.get("next_review_due"):
            rec.append(("Next full review", fmt_date(rv["next_review_due"])))
        rec.append(("Safety standard", f"Version {esc(rv.get('standard_version'))}"))
        if rv.get("checklist"):
            rec.append(("Checklist", link(f"{REPO_URL}/blob/main/{quote(rv['checklist'])}", "Read the review checklist")))
        if src.get("retrieved"):
            rec.append(("Copied from source", fmt_date(src["retrieved"])))
        if s.get("content_sha256"):
            rec.append(("Content fingerprint", f'<code class="hash">{esc(s["content_sha256"])}</code>'))
        rec_html = "".join(f'<div class="dl-row"><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rec)

        verified = ""
        if "verified-creator" in (s.get("labels") or []):
            verified = '<p class="small">"Verified creator" means it was published by the official account of the company that makes the tool. It says who published it, not that it is safe: it was reviewed like every other skill.</p>'
        extra_credit = []
        if s.get("copyright"):
            extra_credit.append(esc(s["copyright"]))
        if s.get("basis") == "permission" and s.get("permission"):
            extra_credit.append("Used with the author's written permission.")
        ib = s.get("inspired_by")
        if ib:
            extra_credit.append("Inspired by " + link(ib.get("url"), ib.get("name")) + (f" by {esc(ib['author'])}" if ib.get("author") else "") + ".")

        body = f"""<div class="wrap skill-page">
<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{root}markets/">Browse</a></li><li><a href="{root}markets/{m['id']}/">{esc(m['name'])}</a></li><li><a href="{root}markets/{m['id']}/{r['id']}/">{esc(r['name'])}</a></li></ol></nav>
<header class="skill-head">
  <h1>{esc(s['_name'])}</h1>
  {self.badges(s)}
  <p class="lead">{esc(s['description'])}</p>
  <dl class="credit-line">
    <div><dt>Made by</dt><dd>{self.authors_text(s)}</dd></div>
    <div><dt>Licence</dt><dd>{esc(s.get('license'))}</dd></div>
    <div><dt>Original</dt><dd><a href="{esc(exact)}" rel="noopener">Version we reviewed</a> <code>{esc(commit[:7])}</code>, or the <a href="{esc(latest)}" rel="noopener">latest version</a> (not reviewed)</dd></div>
  </dl>
  {"<p class='small'>" + " ".join(extra_credit) + "</p>" if extra_credit else ""}
  {verified}
</header>
<div class="skill-grid">
  <div class="skill-main">
    {install}
    <section aria-labelledby="who"><h2 id="who">Who it's for</h2>
      <dl class="dl">
        <div class="dl-row"><dt>Written for</dt><dd>{esc(aud)}</dd></div>
        <div class="dl-row"><dt>Experience needed</dt><dd>{esc(lvl)}</dd></div>
        <div class="dl-row"><dt>What it does</dt><dd>{esc(tasks)}</dd></div>
        <div class="dl-row"><dt>Checked with</dt><dd>{esc(tools)}</dd></div>
        {also_html}
      </dl>
    </section>
    {changes_html}
    {files_html}
    <section aria-labelledby="record"><h2 id="record">Review record</h2>
      <dl class="dl">{rec_html}</dl>
      <p class="small">Found a problem with this skill? Please <a href="mailto:ahadnadeem16@gmail.com?subject=Darts%20Security%20Report%3A%20{html.escape(s['id'])}&body=Skill%3A%20{html.escape(s['id'])}%0AWhat%20you%20found%3A%20">email ahadnadeem16@gmail.com privately</a>, not in a public issue. Wrote this skill? You can <a href="{root}credits/#your-rights">correct your credit or ask us to remove it</a>.</p>
    </section>
  </div>
  <aside class="skill-side" aria-label="Skill facts">{self.facts_label(s, root)}</aside>
</div>
</div>"""
        self.page(f"skills/{s['id']}/index.html", f"{s['_name']} | Darts", body, s["description"][:160], "browse")

    def empty_role(self, r, root):
        return f"""<div class="empty"><p><strong>No skills here yet.</strong> We list a skill only after it passes review, so some kinds of work are still empty.</p>
<p>Know a good one? <a href="{root}contribute/">Suggest a skill</a> and we'll review it.</p></div>"""

    def build_markets(self):
        # index
        rows = []
        for m in self.markets:
            n = len({s["id"] for r in m["roles"] for s in self.by_role[f"{m['id']}/{r['id']}"]})
            roles = ", ".join(esc(r["name"]) for r in m["roles"])
            reg = '<span class="reg">Information only, not professional advice</span>' if m.get("regulated") else ""
            rows.append(f"""<li class="market-row"><a href="{m['id']}/"><span class="market-name">{esc(m['name'])}</span><span class="market-count">{plural(n, 'dart')}</span></a>
<p class="market-desc">{esc(m['description'])} {reg}</p><p class="market-roles">{roles}</p></li>""")
        body = f"""<div class="wrap">
<h1>Browse by field</h1>
<p class="lead">{len(self.markets)} fields and {len(self.roles)} kinds of work, from running a home to running a hospital ward. Pick the one closest to what you do.</p>
<ul class="market-index" role="list">{''.join(rows)}</ul></div>"""
        self.page("markets/index.html", "Browse by field | Darts", body, "Browse verified AI assistant Darts by field and role.", "browse")

        for m in self.markets:
            root = "../../"
            mskills, seen = [], set()
            role_rows = []
            for r in m["roles"]:
                lst = self.by_role[f"{m['id']}/{r['id']}"]
                for s in lst:
                    if s["id"] not in seen:
                        seen.add(s["id"]); mskills.append(s)
                ex = ", ".join(esc(e) for e in r.get("examples", []))
                role_rows.append(f"""<li><a class="role-link" href="{r['id']}/"><span class="role-name">{esc(r['name'])}</span><span class="role-count{' is-zero' if not lst else ''}">{plural(len(lst), 'dart') if lst else 'None yet'}</span></a><p class="role-ex">{ex}</p></li>""")
            reg = ""
            if m.get("regulated"):
                reg = '<p class="note"><strong>Information, not advice.</strong> Skills in this field help you understand and prepare. They are not a substitute for a qualified professional, and they are written to tell you when to see one.</p>'
            body = f"""<div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{root}markets/">Browse</a></li><li><span aria-current="page">{esc(m['name'])}</span></li></ol></nav>
<h1>{esc(m['name'])}</h1>
<p class="lead">{esc(m['description'])}</p>
{reg}
<h2>Kinds of work</h2>
<ul class="role-grid" role="list">{''.join(role_rows)}</ul>
<h2 id="all">All skills in {esc(m['name'])}</h2>
{self.skill_list(sorted(mskills, key=lambda s: s['_name'].lower()), root, '<p class="empty">No skills in this field yet. <a href="' + root + 'contribute/">Suggest one</a>.</p>')}
</div>"""
            self.page(f"markets/{m['id']}/index.html", f"{m['name']} | Darts", body, m["description"], "browse")

            for r in m["roles"]:
                root = "../../../"
                lst = self.by_role[f"{m['id']}/{r['id']}"]
                ex = ", ".join(esc(e) for e in r.get("examples", []))
                body = f"""<div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{root}markets/">Browse</a></li><li><a href="../">{esc(m['name'])}</a></li><li><span aria-current="page">{esc(r['name'])}</span></li></ol></nav>
<h1>{esc(r['name'])}</h1>
<p class="lead">Skills for things like {ex}.</p>
{reg}
{self.skill_list(lst, root, self.empty_role(r, root), 'h2')}
</div>"""
                self.page(f"markets/{m['id']}/{r['id']}/index.html", f"{r['name']} | {m['name']} | Darts", body, f"Verified Darts for {r['name']}.", "browse")

    def pick_featured(self):
        def score(s):
            return (
                s["categories"]["primary"].startswith("everyday/"),
                s.get("risk_class") == "A",
                not s.get("_sample"),
                s.get("basis") != "own-work",
                "everyone" in s["categories"].get("audience", []),
                len(s["description"]) < 220,
            )
        return max(self.skills, key=score) if self.skills else None

    def build_home(self):
        root = ""
        everyday = next((m for m in self.markets if m["id"] == "everyday"), self.markets[0])
        ev_rows = []
        for r in everyday["roles"]:
            lst = self.by_role[f"everyday/{r['id']}"]
            ex = ", ".join(esc(e) for e in r.get("examples", [])[:3])
            cnt = plural(len(lst), "dart") if lst else "None yet"
            ev_rows.append(f"""<li><a class="role-link" href="markets/everyday/{r['id']}/"><span class="role-name">{esc(r['name'])}</span><span class="role-count{' is-zero' if not lst else ''}">{cnt}</span><span class="role-arrow" aria-hidden="true">&rarr;</span></a><p class="role-ex">{ex}</p></li>""")
        fields = []
        for m in self.markets:
            if m["id"] == "everyday":
                continue
            n = len({s["id"] for r in m["roles"] for s in self.by_role[f"{m['id']}/{r['id']}"]})
            fields.append(f'<li><a href="markets/{m["id"]}/"><span>{esc(m["name"])}</span><span class="field-n">{n or ""}<span class="visually-hidden"> {"darts" if n != 1 else "dart"}</span></span></a></li>')

        feat = self.pick_featured()
        card = ""
        if feat:
            fm, fr = self.roles[feat["categories"]["primary"]]
            desc = feat["description"]
            if len(desc) > 190:
                desc = desc[:187].rsplit(" ", 1)[0] + "..."
            card = f"""<div class="flip" data-flip>
  <div class="flip-stage">
    <div class="flip-inner" data-flip-inner>
      <article class="face face-front" data-face="front" aria-label="Example skill: {esc(feat['_name'])}">
        <p class="card-field">{esc(fm['name'])}, {esc(fr['name'])}</p>
        <h2 class="card-name">{esc(feat['_name'])}</h2>
        <p class="card-desc">{esc(desc)}</p>
        <dl class="card-specs">
          <div><dt>Class</dt><dd>Class {esc(feat.get('risk_class', 'A'))}</dd></div>
          <div><dt>Network</dt><dd>{'None' if not (feat.get('capabilities') or {}).get('network') else 'Scoped'}</dd></div>
          <div><dt>Version</dt><dd>{esc((feat.get('source') or {}).get('commit', '')[:7] or 'Pinned')}</dd></div>
        </dl>
        <p class="card-by">By {self.authors_text(feat, links=False)} &middot; {esc(feat.get('license'))}</p>
        <div class="card-actions"><button type="button" class="btn btn-secondary flip-btn" data-flip-toggle><svg aria-hidden="true" viewBox="0 0 20 20" width="20" height="20"><path d="M4 10a6 6 0 0 1 10.2-4.3M16 4v3.5h-3.5M16 10a6 6 0 0 1-10.2 4.3M4 16v-3.5h3.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>Inspect Dart facts</button></div>
      </article>
      <div class="face face-back" data-face="back">
        {self.facts_label(feat, root, heading="h2", compact=True)}
        <div class="card-actions"><button type="button" class="btn btn-secondary flip-btn" data-flip-toggle>Turn back</button><a class="btn-text" href="skills/{esc(feat['id'])}/">Open this Dart</a></div>
      </div>
    </div>
  </div>
  <p class="flip-hint" aria-hidden="true">Drag horizontally to spin the flight card.</p>
</div>"""
        n = len(self.skills)
        count_txt = (f"{n:,} {'dart' if n == 1 else 'darts'}" + (" (preview)" if self.preview else "")) if n else "In calibration"
        body = self.tpl["home"].substitute(
            root=root, everyday_roles="".join(ev_rows), fields="".join(fields),
            count=esc(count_txt), n_markets=len(self.markets), n_roles=len(self.roles), repo=REPO_URL,
        )
        self.page("index.html", "Darts: precision verified skills for your AI assistant", body,
                  "Free, safety-reviewed skills (Darts) that teach Claude, Gemini and Codex how to handle everyday life and work cleanly.",
                  body_class="home")

    def build_static(self):
        pages = {
            "safety": ("Safety standard | Darts", "How every Dart is inspected before it is listed.", "safety"),
            "credits": ("Credits policy | Darts", "How skill authors are credited and how their rights are respected.", "credits"),
            "contribute": ("Suggest a skill | Darts", "Suggest a skill, help review, or improve the standards.", "contribute"),
            "about": ("About | Darts", "Free, non-commercial, zero tracking, self-hosted.", "about"),
            "search": ("Search | Darts", "Search all verified Darts.", ""),
        }
        for key, (title, desc, cur) in pages.items():
            body = self.tpl[key].substitute(root="../", repo=REPO_URL)
            self.page(f"{key}/index.html", title, body, desc, cur)
        body = self.tpl["notfound"].substitute(root=self.base_path, repo=REPO_URL)
        self.page("404.html", "Page not found | Darts", body, "Page not found.", root_override=self.base_path)

    def build_index(self):
        idx = []
        for s in self.skills:
            m, r = self.roles[s["categories"]["primary"]]
            kw_parts = list((s.get("categories") or {}).get("task") or [])
            if s.get("_folder"):
                sp = s["_folder"] / "SKILL.md"
                if sp.is_file():
                    raw = sp.read_text(encoding="utf-8", errors="replace")
                    heads = re.findall(r"^#{1,3}\s+(.+)$", raw, re.M)
                    kw_parts.extend(h.strip() for h in heads[:8])
            kw = " ".join(kw_parts)[:180]
            idx.append({
                "id": s["id"], "n": s["_name"], "d": s["description"][:240],
                "m": m["name"], "r": r["name"],
                "x": " ".join(self.roles[x][1]["name"] + " " + " ".join(self.roles[x][1].get("examples", [])) for x in s["_roles"]),
                "kw": kw,
                "a": ", ".join(a["name"] for a in s.get("authors", [])),
                "k": s.get("risk_class", "A"), "rk": RISK.get(s.get("risk_class"), ("",))[0],
                "p": s["review"]["status"] != "approved",
                "v": "verified-creator" in (s.get("labels") or []),
            })
        (DIST / "search-index.json").write_text(json.dumps(idx, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    def build(self):
        # Empty dist/ but keep the folder itself, so a preview server running inside it survives a rebuild.
        DIST.mkdir(parents=True, exist_ok=True)
        for child in DIST.iterdir():
            if child.is_dir() and not child.is_symlink():
                shutil.rmtree(child)
            else:
                child.unlink()
        shutil.copytree(SRC / "assets", DIST / "assets", dirs_exist_ok=True)
        self.build_home()
        self.build_markets()
        for s in self.skills:
            self.build_skill(s)
        self.build_static()
        self.build_index()
        (DIST / ".nojekyll").write_text("", encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--preview", action="store_true", help="also include skills awaiting human sign-off")
    ap.add_argument("--sample", action="store_true", help="preview plus batch candidates as sample data")
    ap.add_argument("--base-path", default="/", help="mount path used for 404.html root links (default: /)")
    args = ap.parse_args(argv)
    site = Site(args)
    site.build()
    for w in site.warnings:
        print("warning:", w, file=sys.stderr)
    shown = len(site.skills)
    print(f"Built {DIST.relative_to(ROOT)}: {shown} darts, {len(site.markets)} markets, {len(site.roles)} roles"
          + (" (preview)" if site.preview else ""))
    if not site.preview and shown == 0:
        print("No approved skills yet. Use --preview to include skills awaiting sign-off.")


if __name__ == "__main__":
    main()
