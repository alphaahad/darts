/* Darts site script. Zero dependencies, zero tracking, nothing sent anywhere. */
(function () {
  "use strict";
  var root = document.body.getAttribute("data-root") || "";
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  /* ------------------------------------------------------------ flip card */
  function initFlip(el) {
    var inner = el.querySelector("[data-flip-inner]");
    var front = el.querySelector('[data-face="front"]');
    var back = el.querySelector('[data-face="back"]');
    if (!inner || !front || !back) return;

    var angle = 0, velocity = 0, target = 0, raf = 0, last = 0, zeta = 1, response = 0.5;
    var showingBack = false;

    function setFaces(backVisible) {
      if (backVisible === showingBack) return;
      showingBack = backVisible;
      front.inert = backVisible; back.inert = !backVisible;
      front.setAttribute("aria-hidden", String(backVisible));
      back.setAttribute("aria-hidden", String(!backVisible));
      el.classList.toggle("show-back", backVisible);
      // If focus was on the face that just turned away, move it to the matching button on the new face.
      var hidden = backVisible ? front : back, shown = backVisible ? back : front;
      if (hidden.contains(document.activeElement)) {
        var btn = shown.querySelector("[data-flip-toggle]");
        if (btn) btn.focus({ preventScroll: true });
      }
    }
    front.inert = false; back.inert = true; back.setAttribute("aria-hidden", "true"); front.setAttribute("aria-hidden", "false");

    function render() {
      var a = ((angle % 360) + 360) % 360;
      setFaces(a > 90 && a < 270);
      var lift = Math.abs(Math.sin(angle * Math.PI / 180));
      inner.style.transform = "scale(" + (1 - 0.05 * lift).toFixed(4) + ") rotateY(" + angle.toFixed(2) + "deg)";
    }

    // Spring in Apple's terms: damping ratio (zeta) and response (seconds).
    function step(now) {
      // Real elapsed time (capped), split into small sub-steps so the spring stays stable on slow frames.
      var dt = Math.min(0.1, (now - last) / 1000 || 0.016);
      last = now;
      var k = Math.pow(2 * Math.PI / response, 2);
      var c = 4 * Math.PI * zeta / response;
      var sub = Math.max(1, Math.ceil(dt / 0.004)), h = dt / sub;
      for (var i = 0; i < sub; i++) {
        var acc = -k * (angle - target) - c * velocity;
        velocity += acc * h;
        angle += velocity * h;
      }
      render();
      if (Math.abs(angle - target) < 0.05 && Math.abs(velocity) < 0.5) {
        angle = target; velocity = 0; render(); raf = 0; return;
      }
      raf = requestAnimationFrame(step);
    }
    function animateTo(t, opts) {
      target = t; zeta = (opts && opts.zeta) || 1; response = (opts && opts.response) || 0.5;
      if (opts && typeof opts.velocity === "number") velocity = opts.velocity;
      if (!raf) { last = performance.now(); raf = requestAnimationFrame(step); }
    }

    function toggle() {
      if (reduceMotion.matches) {
        setFaces(!showingBack);
      } else {
        // Continue in the same direction from wherever the card is right now.
        var next = Math.round(target / 180) * 180 + 180;
        animateTo(next, { zeta: 1, response: 0.55 });
      }
    }
    el.querySelectorAll("[data-flip-toggle]").forEach(function (b) { b.addEventListener("click", toggle); });

    function applyMode() {
      if (reduceMotion.matches) {
        if (raf) cancelAnimationFrame(raf); raf = 0;
        el.classList.add("rm"); el.classList.remove("is-draggable");
        inner.style.transform = "";
        angle = target = showingBack ? 180 : 0;
      } else {
        el.classList.remove("rm"); el.classList.add("is-draggable");
        angle = target = showingBack ? 180 : 0; render();
      }
    }
    applyMode();
    if (reduceMotion.addEventListener) reduceMotion.addEventListener("change", applyMode);

    // Direct manipulation: drag sideways to turn the card, 1:1, then fling.
    var drag = null, suppressClick = false;
    inner.addEventListener("pointerdown", function (e) {
      if (reduceMotion.matches || e.button !== 0) return;
      if (e.target.closest("a, input, textarea") ) return;
      drag = { id: e.pointerId, x0: e.clientX, y0: e.clientY, a0: angle, active: false, hist: [], w: inner.offsetWidth || 320 };
    });
    inner.addEventListener("pointermove", function (e) {
      if (!drag || e.pointerId !== drag.id) return;
      var dx = e.clientX - drag.x0, dy = e.clientY - drag.y0;
      if (!drag.active) {
        if (Math.abs(dy) > 10 && Math.abs(dy) > Math.abs(dx)) { drag = null; return; } // it's a scroll
        if (Math.abs(dx) < 10) return; // hysteresis before committing
        drag.active = true; drag.x0 = e.clientX; dx = 0;
        if (raf) { cancelAnimationFrame(raf); raf = 0; }
        drag.a0 = angle; // start from the presentation value
        inner.setPointerCapture(e.pointerId);
        el.classList.add("is-dragging");
      }
      angle = drag.a0 + dx * (180 / drag.w);
      var now = performance.now();
      drag.hist.push({ t: now, a: angle });
      while (drag.hist.length > 2 && now - drag.hist[0].t > 100) drag.hist.shift();
      render();
    });
    function endDrag(e) {
      if (!drag || e.pointerId !== drag.id) return;
      var d = drag; drag = null;
      if (!d.active) return;
      el.classList.remove("is-dragging");
      suppressClick = true; setTimeout(function () { suppressClick = false; }, 0);
      var v = 0, h = d.hist;
      if (h.length > 1) {
        var a = h[0], b = h[h.length - 1];
        if (b.t - a.t > 0) v = (b.a - a.a) / ((b.t - a.t) / 1000); // deg/s
      }
      // Project where the flick is going, then snap to the nearest face.
      var rate = 0.99;
      var projected = angle + (v / 1000) * rate / (1 - rate);
      var snap = Math.round(projected / 180) * 180;
      snap = Math.max(d.a0 - 180, Math.min(d.a0 + 180, snap));
      animateTo(snap, { zeta: Math.abs(v) > 200 ? 0.8 : 1, response: 0.45, velocity: v });
    }
    inner.addEventListener("pointerup", endDrag);
    inner.addEventListener("pointercancel", endDrag);
    inner.addEventListener("click", function (e) { if (suppressClick) { e.preventDefault(); e.stopPropagation(); } }, true);

    // One gentle hint, once, that the card can be turned (skipped for reduced motion).
    if (!reduceMotion.matches && "IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (entries) {
        if (!entries[0].isIntersecting) return;
        io.disconnect();
        setTimeout(function () {
          if (drag || target !== 0 || angle !== 0) return;
          animateTo(0, { zeta: 0.55, response: 0.7, velocity: -160 });
        }, 900);
      }, { threshold: 0.6 });
      io.observe(el);
    }
  }
  document.querySelectorAll("[data-flip]").forEach(initFlip);

  /* ------------------------------------------------------------ search */
  var indexPromise = null;
  function loadIndex() {
    if (!indexPromise) {
      indexPromise = fetch(root + "search-index.json", { credentials: "omit" })
        .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(function (items) {
          items.forEach(function (it) {
            it._n = norm(it.n); it._d = norm(it.d); it._r = norm(it.m + " " + it.r); it._x = norm(it.x); it._kw = norm(it.kw); it._a = norm(it.a);
          });
          return items;
        });
    }
    return indexPromise;
  }
  function norm(s) { return (s || "").toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, ""); }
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
  function search(items, q) {
    var ts = terms(q);
    if (!ts.length) return [];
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
  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; });
  }
  function highlight(text, ts) {
    var pats = ts.filter(function (t) { return t.length >= 3; }).map(function (t) {
      return t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    });
    if (!pats.length) return escapeHtml(text);
    var re = new RegExp("(" + pats.join("|") + ")", "ig");
    return String(text).split(re).map(function (part, i) {
      return i % 2 === 1 ? "<mark>" + escapeHtml(part) + "</mark>" : escapeHtml(part);
    }).join("");
  }
  function resultHtml(it, ts, reason) {
    var flags = [];
    if (it.p) flags.push("Awaiting human sign-off");
    if (it.v) flags.push("Verified creator");
    var ai = reason ? '<span class="result-reason"><span class="result-ai-badge">Recommended</span> ' + escapeHtml(reason) + "</span>" : "";
    return '<li><a href="' + root + "skills/" + encodeURIComponent(it.id) + '/">' +
      '<span class="result-name">' + highlight(it.n, ts) + "</span>" +
      ai +
      '<span class="result-desc">' + highlight(it.d, ts) + "</span>" +
      '<span class="result-meta">' + escapeHtml(it.m + ", " + it.r) + ". Class " + escapeHtml(it.k) + ": " + escapeHtml(it.rk.toLowerCase()) + "." +
      (flags.length ? " " + escapeHtml(flags.join(". ")) + "." : "") + "</span></a></li>";
  }

  document.querySelectorAll("[data-search-form]").forEach(function (form) {
    var input = form.querySelector("[data-search-input]");
    var status = form.querySelector("[data-search-status]");
    var full = form.hasAttribute("data-search-full");
    var results = full ? document.querySelector("[data-search-results]") : form.querySelector("[data-search-results]");
    if (!input || !results) return;
    var limit = full ? 500 : 5;
    var aiTimer = 0, aiAbort = null;

    function renderList(found, ts, q, recMap) {
      var list = found.slice();
      if (recMap) {
        var top = [], rest = [];
        list.forEach(function (it) { if (recMap[it.id]) top.push(it); else rest.push(it); });
        top.sort(function (a, b) { return recMap[a.id].idx - recMap[b.id].idx; });
        list = top.concat(rest);
      }
      var shown = list.slice(0, limit);
      var html = '<ul class="result-list" role="list">' + shown.map(function (it) {
        return resultHtml(it, ts, recMap && recMap[it.id] ? recMap[it.id].reason : "");
      }).join("") + "</ul>";
      if (list.length > shown.length) {
        html += '<p class="result-more"><a href="' + root + "search/?q=" + encodeURIComponent(q) + '">See all ' + list.length + " results</a></p>";
      }
      results.innerHTML = html;
    }

    function run() {
      clearTimeout(aiTimer);
      if (aiAbort) { aiAbort.abort(); aiAbort = null; }
      var q = input.value.trim();
      if (!q) {
        results.innerHTML = ""; if (!full) results.hidden = true;
        if (status) status.textContent = "";
        return;
      }
      loadIndex().then(function (items) {
        if (input.value.trim() !== q) return;
        var found = search(items, q), ts = terms(q);
        results.hidden = false;
        if (!found.length) {
          results.innerHTML = '<p class="result-empty">No skills match “' + escapeHtml(q) + '” yet. Try a simpler word, <a href="' + root + 'markets/">browse by field</a>, or <a href="' + root + 'contribute/">suggest a skill</a>.</p>';
          if (status) status.textContent = "No skills found.";
          return;
        }
        renderList(found, ts, q, null);
        if (status) status.textContent = found.length === 1 ? "1 skill found." : found.length + " skills found.";

        if (ts.length >= 3 && typeof AbortController !== "undefined") {
          aiTimer = setTimeout(function () {
            if (input.value.trim() !== q) return;
            aiAbort = new AbortController();
            var payload = {
              query: q.slice(0, 240),
              candidates: found.slice(0, 35).map(function (it) {
                return { id: it.id, n: it.n, d: it.d, m: it.m, r: it.r, kw: it.kw || "" };
              })
            };
            fetch(root + "api/recommend", {
              method: "POST",
              credentials: "omit",
              headers: { "Content-Type": "application/json" },
              body: JSON.stringify(payload),
              signal: aiAbort.signal
            }).then(function (r) { return r.ok ? r.json() : null; }).then(function (data) {
              if (!data || !data.ok || !Array.isArray(data.recommendations) || !data.recommendations.length) return;
              if (input.value.trim() !== q) return;
              var recMap = {};
              data.recommendations.forEach(function (rec, idx) {
                if (rec && rec.id) recMap[rec.id] = { idx: idx, reason: rec.reason || "" };
              });
              renderList(found, ts, q, recMap);
            }).catch(function () { /* keep local Layer 1 results silently */ });
          }, 500);
        }
      }).catch(function () {
        results.hidden = false;
        results.innerHTML = '<p class="result-empty">Search could not load. You can still <a href="' + root + 'markets/">browse by field</a>.</p>';
      });
    }
    input.addEventListener("input", run);
    input.addEventListener("focus", function () { loadIndex().catch(function () {}); }, { once: true });
    input.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && !full) { input.value = ""; run(); }
    });
    if (full) {
      var q0 = new URLSearchParams(location.search).get("q");
      if (q0) { input.value = q0; run(); } else { input.focus(); }
      form.addEventListener("submit", function (e) {
        e.preventDefault();
        var url = new URL(location.href); url.searchParams.set("q", input.value.trim());
        history.replaceState(null, "", url); run();
      });
    }
  });

  /* ------------------------------------------------------------ filters */
  document.querySelectorAll("[data-listing]").forEach(function (listing) {
    var form = listing.querySelector(".facets-form");
    var details = listing.querySelector("[data-facets]");
    var rows = Array.prototype.slice.call(listing.querySelectorAll(".skill-row"));
    var count = listing.querySelector("[data-count]");
    var none = listing.querySelector("[data-none]");
    var total = rows.length;
    if (details) {
      var wide = window.matchMedia("(min-width: 901px)");
      if (wide.matches) details.open = true;
    }
    if (!form) return;
    function apply() {
      var groups = {};
      form.querySelectorAll("input:checked").forEach(function (cb) { (groups[cb.name] = groups[cb.name] || []).push(cb.value); });
      var shown = 0;
      rows.forEach(function (row) {
        var ok = Object.keys(groups).every(function (key) {
          var have = (row.getAttribute("data-" + key) || "").split(" ");
          return groups[key].some(function (v) { return have.indexOf(v) !== -1; });
        });
        row.hidden = !ok; if (ok) shown++;
      });
      var active = Object.keys(groups).length > 0;
      count.textContent = active ? "Showing " + shown + " of " + total + " skills" : (total === 1 ? "1 skill" : total + " skills");
      none.hidden = shown !== 0;
    }
    form.addEventListener("change", apply);
    form.addEventListener("reset", function () { setTimeout(apply, 0); });
    var clear = listing.querySelector("[data-clear]");
    if (clear) clear.addEventListener("click", function () { form.reset(); setTimeout(apply, 0); });
  });

  /* ------------------------------------------------------------ copy buttons */
  document.querySelectorAll("[data-copy]").forEach(function (btn) {
    var label = btn.querySelector(".copy-label");
    btn.addEventListener("click", function () {
      var text = btn.getAttribute("data-copy");
      var done = function () {
        label.classList.add("out");
        setTimeout(function () { label.textContent = "Copied"; label.classList.remove("out"); }, 150);
        btn.classList.remove("confirmed"); void btn.offsetWidth; btn.classList.add("confirmed");
        setTimeout(function () {
          label.classList.add("out");
          setTimeout(function () { label.textContent = "Copy"; label.classList.remove("out"); }, 150);
        }, 1800);
      };
      if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(done, function () {});
      else {
        var ta = document.createElement("textarea"); ta.value = text; ta.setAttribute("readonly", ""); ta.style.position = "fixed"; ta.style.opacity = "0";
        document.body.appendChild(ta); ta.select();
        try { document.execCommand("copy"); done(); } catch (e) { /* ignore */ }
        ta.remove();
      }
    });
  });

  /* ------------------------------------------------------------ navigation drawer */
  var menuOpenBtn = document.querySelector("[data-menu-open]");
  var menuCloseBtn = document.querySelector("[data-menu-close]");
  var navBackdrop = document.getElementById("nav-backdrop");
  var navOverlay = document.getElementById("nav-overlay");
  function setDrawer(open) {
    if (!navOverlay || !navBackdrop) return;
    if (open) {
      navBackdrop.hidden = false; navOverlay.hidden = false;
      requestAnimationFrame(function () {
        navBackdrop.classList.add("open"); navOverlay.classList.add("open");
      });
      if (menuOpenBtn) menuOpenBtn.setAttribute("aria-expanded", "true");
      if (menuCloseBtn) menuCloseBtn.focus({ preventScroll: true });
    } else {
      navBackdrop.classList.remove("open"); navOverlay.classList.remove("open");
      if (menuOpenBtn) { menuOpenBtn.setAttribute("aria-expanded", "false"); menuOpenBtn.focus({ preventScroll: true }); }
      setTimeout(function () {
        if (!navOverlay.classList.contains("open")) { navBackdrop.hidden = true; navOverlay.hidden = true; }
      }, 300);
    }
  }
  if (menuOpenBtn) menuOpenBtn.addEventListener("click", function () { setDrawer(true); });
  if (menuCloseBtn) menuCloseBtn.addEventListener("click", function () { setDrawer(false); });
  if (navBackdrop) navBackdrop.addEventListener("click", function () { setDrawer(false); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && navOverlay && navOverlay.classList.contains("open")) setDrawer(false);
  });

  /* ------------------------------------------------------------ scroll rail & back-to-top */
  var thumb = document.getElementById("scroll-thumb");
  var scrollTick = 0;
  function updateRail() {
    scrollTick = 0;
    if (!thumb) return;
    var max = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
    var p = Math.min(1, Math.max(0, window.scrollY / max));
    thumb.style.setProperty("--scroll-y", (p * 255).toFixed(1) + "%");
  }
  window.addEventListener("scroll", function () {
    if (!scrollTick) scrollTick = requestAnimationFrame(updateRail);
  }, { passive: true });
  updateRail();

  document.querySelectorAll("[data-back-top]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: reduceMotion.matches ? "auto" : "smooth" });
    });
  });

  /* ------------------------------------------------------------ blur-to-sharp & hairline reveals */
  var animEls = document.querySelectorAll(".reveal-blur, .draw-line");
  if (animEls.length) {
    if (reduceMotion.matches || !("IntersectionObserver" in window)) {
      animEls.forEach(function (el) { el.classList.add("in-view"); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("in-view");
            io.unobserve(entry.target);
          }
        });
      }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
      animEls.forEach(function (el) { io.observe(el); });
    }
  }

  /* ------------------------------------------------------------ '/' search shortcut */
  document.addEventListener("keydown", function (e) {
    if (e.key === "/" && !e.metaKey && !e.ctrlKey && !e.altKey) {
      var active = document.activeElement;
      if (active && /^(INPUT|TEXTAREA|SELECT)$/.test(active.tagName)) return;
      var si = document.querySelector("[data-search-input]");
      if (si) {
        e.preventDefault();
        si.focus();
      }
    }
  });
})();
