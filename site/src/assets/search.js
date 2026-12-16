/* Darts search: the single implementation of index normalisation, query
   tokenising, stemming, synonyms and scoring.

   Loaded as a classic script (before site.js) in the browser, and required
   directly by the Node parity test. No build step, no dependencies.

   KEEP IN SYNC with api/_search.py, its Python port. The fixtures in
   tests/search-fixtures.json (run against tests/search-index-sample.json by
   tests/search_parity.mjs and tests/test_search_parity.py) enforce it. */
(function (root, factory) {
  "use strict";
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.DartsSearch = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  function norm(s) { return (s || "").toLowerCase().normalize("NFKD").replace(/[\u0300-\u036f]/g, ""); }

  var STOP = {
    a: 1, an: 1, the: 1, to: 1, for: 1, of: 1, and: 1, my: 1, me: 1, i: 1, with: 1, help: 1, how: 1, do: 1,
    in: 1, on: 1, something: 1, need: 1, skill: 1, skills: 1, dart: 1, darts: 1, make: 1, create: 1, build: 1,
    want: 1, use: 1, using: 1, pulled: 1, from: 1, that: 1, this: 1, can: 1, would: 1, like: 1, into: 1, get: 1,
    give: 1, please: 1, best: 1, should: 1, could: 1
  };

  var SYNONYMS = {
    jira: ["sprint", "agile", "backlog", "ticket", "pm", "scrum", "roadmap"],
    sprint: ["agile", "scrum", "standup", "retrospective", "product", "jira"],
    table: ["spreadsheet", "xlsx", "excel", "csv", "markdown", "matrix", "report"],
    report: ["summary", "analysis", "metrics", "dashboard", "status", "memo"],
    reports: ["summary", "analysis", "metrics", "dashboard", "status", "memo"],
    cv: ["resume", "job", "career", "interview", "cover"],
    budget: ["finance", "expense", "money", "ledger", "cash"],
    lease: ["rent", "tenant", "contract", "legal", "landlord"],
    accessibility: ["wcag", "aria", "contrast", "a11y", "screenreader"],
    email: ["outreach", "newsletter", "reply", "cold", "inbox"]
  };

  function terms(q) {
    return norm(q).split(/[^a-z0-9]+/).filter(function (t) { return t && !STOP[t]; });
  }

  function stemMatch(hay, t) {
    if (!hay) return false;
    if (hay.indexOf(t) !== -1) return true;
    if (t.length > 4) { var s = t.replace(/(ing|ers|er|es|s|ed)$/, ""); if (s.length > 3 && hay.indexOf(s) !== -1) return true; }
    return false;
  }

  // Fill the lowercased search fields once per item; already-prepared items are left alone.
  function prepare(items) {
    items.forEach(function (it) {
      if (it._n !== undefined) return;
      it._n = norm(it.n); it._d = norm(it.d); it._r = norm(it.m + " " + it.r);
      it._x = norm(it.x); it._kw = norm(it.kw); it._a = norm(it.a);
    });
    return items;
  }

  function search(items, q) {
    var ts = terms(q);
    if (!ts.length) return [];
    prepare(items);
    var out = [];
    items.forEach(function (it) {
      var score = 0, all = true;
      ts.forEach(function (t) {
        var s = 0;
        if (stemMatch(it._n, t)) s += 8;
        if (stemMatch(it._r, t)) s += 4;
        if (stemMatch(it._d, t)) s += 2.5;
        if (stemMatch(it._kw, t)) s += 2;
        if (stemMatch(it._x, t)) s += 1.5;
        if (stemMatch(it._a, t)) s += 1;
        if (!s && SYNONYMS[t]) {
          SYNONYMS[t].forEach(function (syn) {
            if (stemMatch(it._n, syn) || stemMatch(it._d, syn) || stemMatch(it._kw, syn) || stemMatch(it._r, syn)) s = Math.max(s, 1.8);
          });
        }
        if (!s) all = false;
        score += s;
      });
      if (score > 0) out.push({ it: it, score: score + (all ? 10 : 0) });
    });
    out.sort(function (a, b) { return b.score - a.score || a.it.n.localeCompare(b.it.n); });
    return out.map(function (o) { return o.it; });
  }

  return { search: search, terms: terms };
});
