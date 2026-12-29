/* Darts site script. Zero dependencies, zero cookies, zero third-party trackers.
   Search runs in the browser; optional AI re-rank posts to /api/recommend;
   cookieless aggregate counts post to /api/event (honours DNT / GPC). */
(function () {
  "use strict";
  var root = document.body.getAttribute("data-root") || "";
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  /* ------------------------------------------------ cookieless aggregate beacon */
  var noTrack = navigator.doNotTrack === "1" || window.doNotTrack === "1" || navigator.globalPrivacyControl === true;
  function track(payload) {
    if (noTrack || !payload || !payload.event) return;
    try {
      var url = root + "api/event";
      var body = JSON.stringify(payload);
      if (navigator.sendBeacon) {
        var blob = new Blob([body], { type: "application/json" });
        if (navigator.sendBeacon(url, blob)) return;
      }
      fetch(url, { method: "POST", body: body, keepalive: true, credentials: "omit", headers: { "Content-Type": "application/json" } }).catch(function () {});
    } catch (e) { /* never break UI */ }
  }
  function refDomain() {
    if (!document.referrer) return "";
    try { return new URL(document.referrer).hostname || ""; } catch (e) { return ""; }
  }
  // Fire one anonymous aggregate pageview on load
  track({ event: "pv", path: location.pathname || "/", ref: refDomain() });
  // Track zip downloads and outbound clicks (never stores user identity)
  document.addEventListener("click", function (e) {
    var a = e.target && e.target.closest ? e.target.closest("a") : null;
    if (!a) return;
    var href = a.getAttribute("href") || "";
    var dlKit = href.match(/downloads\/dart-kit-([a-z0-9-]+)\.zip/i);
    if (dlKit) { track({ event: "click_kit_download", id: dlKit[1].toLowerCase() }); return; }
    var dlSkill = href.match(/downloads\/dart-([a-z0-9-]+)\.zip/i);
    if (dlSkill) { track({ event: "click_download", id: dlSkill[1].toLowerCase() }); return; }
    if (a.closest("[data-search-results]")) {
      var sm = href.match(/skills\/([a-z0-9-]+)\//i);
      if (sm) { track({ event: "click_result", id: sm[1].toLowerCase() }); return; }
    }
    if (href.indexOf("buymeacoffee.com/alphaahad") !== -1) track({ event: "click_outbound_bmc" });
    else if (href.indexOf("github.com/alphaahad") !== -1) track({ event: "click_outbound_github" });
    else if (href.indexOf("linkedin.com/in/ahad-nadeemm") !== -1) track({ event: "click_outbound_linkedin" });
    else if (href.indexOf("mailto:") === 0) track({ event: "click_outbound_mail" });
  });

  /* ------------------------------------------------------------ search */
  var indexPromise = null;
  function loadIndex() {
    if (!indexPromise) {
      indexPromise = fetch(root + "search-index.json", { credentials: "omit" })
        .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); });
    }
    return indexPromise;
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
    var aiTimer = 0, aiAbort = null, trackTimer = 0;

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
      clearTimeout(trackTimer);
      if (aiAbort) { aiAbort.abort(); aiAbort = null; }
      var q = input.value.trim();
      if (!q) {
        results.innerHTML = ""; if (!full) results.hidden = true;
        if (status) status.textContent = "";
        return;
      }
      loadIndex().then(function (items) {
        if (input.value.trim() !== q) return;
        var found = window.DartsSearch.search(items, q), ts = window.DartsSearch.terms(q);
        results.hidden = false;
        trackTimer = setTimeout(function () {
          if (input.value.trim() !== q) return;
          track({ event: found.length ? "search" : "search_zero" });
        }, 700);
        if (!found.length) {
          results.innerHTML = '<p class="result-empty">No skills match “' + escapeHtml(q) + '” yet. Try a simpler word, <a href="' + root + 'markets/">browse by field</a>, or <a href="' + root + 'contribute/">suggest a skill</a>.</p>';
          if (status) status.textContent = "No skills found.";
          return;
        }
        renderList(found, ts, q, null);
        if (status) status.textContent = found.length === 1 ? "1 skill found." : found.length + " skills found.";

        if (!noTrack && ts.length >= 3 && typeof AbortController !== "undefined") {
          var optin = document.createElement("div");
          optin.className = "result-ai-optin";
          optin.innerHTML =
            '<button type="button" class="btn-ai-rerank" data-ai-rerank>Improve ranking with AI</button>' +
            '<span class="result-ai-note">Optional: sends this query and top matches to Google Gemini.</span>';
          results.insertBefore(optin, results.firstChild);
          var aiBtn = optin.querySelector("[data-ai-rerank]");
          if (aiBtn) {
            aiBtn.addEventListener("click", function () {
              if (input.value.trim() !== q) return;
              aiBtn.disabled = true;
              aiBtn.textContent = "Ranking\u2026";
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
                if (!data || !data.ok || !Array.isArray(data.recommendations) || !data.recommendations.length) {
                  aiBtn.textContent = "AI ranking unavailable";
                  return;
                }
                if (input.value.trim() !== q) return;
                var recMap = {};
                data.recommendations.forEach(function (rec, idx) {
                  if (rec && rec.id) recMap[rec.id] = { idx: idx, reason: rec.reason || "" };
                });
                renderList(found, ts, q, recMap);
                track({ event: "search_ai" });
              }).catch(function () {
                aiBtn.textContent = "AI ranking unavailable";
              });
            });
          }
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
  function fallbackCopy(text, done) {
    var ta = document.createElement("textarea");
    ta.value = text; ta.setAttribute("readonly", ""); ta.className = "visually-hidden";
    document.body.appendChild(ta); ta.select();
    try { if (document.execCommand("copy")) done(); } catch (e) { /* ignore */ }
    ta.remove();
  }
  function wireCopy(btn, getText) {
    var label = btn.querySelector(".copy-label");
    btn.addEventListener("click", function () {
      var text = getText();
      track({ event: text && text.indexOf("/api/mcp") !== -1 ? "click_copy_mcp" : "click_copy" });
      var done = function () {
        if (!label) return;
        label.classList.add("out");
        setTimeout(function () { label.textContent = "Copied"; label.classList.remove("out"); }, 150);
        btn.classList.remove("confirmed"); void btn.offsetWidth; btn.classList.add("confirmed");
        setTimeout(function () {
          label.classList.add("out");
          setTimeout(function () { label.textContent = "Copy"; label.classList.remove("out"); }, 150);
        }, 1800);
      };
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(done, function () { fallbackCopy(text, done); });
      } else {
        fallbackCopy(text, done);
      }
    });
  }
  document.querySelectorAll("[data-copy]").forEach(function (btn) {
    wireCopy(btn, function () { return btn.getAttribute("data-copy") || ""; });
  });
  document.querySelectorAll("main pre").forEach(function (pre) {
    if (pre.closest(".cmd") || (pre.parentElement && pre.parentElement.classList.contains("pre-wrap"))) return;
    var wrap = document.createElement("div");
    wrap.className = "pre-wrap";
    pre.parentNode.insertBefore(wrap, pre);
    wrap.appendChild(pre);
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "copy pre-copy";
    btn.setAttribute("aria-label", "Copy code block");
    var sp = document.createElement("span");
    sp.className = "copy-label";
    sp.textContent = "Copy";
    btn.appendChild(sp);
    wrap.appendChild(btn);
    wireCopy(btn, function () { return (pre.textContent || "").trim(); });
  });

  /* ------------------------------------------------------------ navigation drawer */
  var menuOpenBtn = document.querySelector("[data-menu-open]");
  var menuCloseBtn = document.querySelector("[data-menu-close]");
  var navBackdrop = document.getElementById("nav-backdrop");
  var navOverlay = document.getElementById("nav-overlay");
  var drawerTimer = 0;
  function setDrawer(open) {
    if (!navOverlay || !navBackdrop) return;
    clearTimeout(drawerTimer);
    if (open) {
      navBackdrop.hidden = false; navOverlay.hidden = false;
      document.body.classList.add("drawer-open");
      requestAnimationFrame(function () {
        navBackdrop.classList.add("open"); navOverlay.classList.add("open");
      });
      if (menuOpenBtn) menuOpenBtn.setAttribute("aria-expanded", "true");
      if (menuCloseBtn) menuCloseBtn.focus({ preventScroll: true });
    } else {
      navBackdrop.classList.remove("open"); navOverlay.classList.remove("open");
      document.body.classList.remove("drawer-open");
      if (menuOpenBtn) { menuOpenBtn.setAttribute("aria-expanded", "false"); menuOpenBtn.focus({ preventScroll: true }); }
      drawerTimer = setTimeout(function () {
        if (!navOverlay.classList.contains("open")) { navBackdrop.hidden = true; navOverlay.hidden = true; }
      }, reduceMotion.matches ? 0 : 280);
    }
  }
  if (menuOpenBtn) menuOpenBtn.addEventListener("click", function () { setDrawer(true); });
  if (menuCloseBtn) menuCloseBtn.addEventListener("click", function () { setDrawer(false); });
  if (navBackdrop) navBackdrop.addEventListener("click", function () { setDrawer(false); });
  if (navOverlay) {
    navOverlay.querySelectorAll(".drawer-links a").forEach(function (link) {
      link.addEventListener("click", function (e) {
        if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
        if (reduceMotion.matches) return;
        var href = link.getAttribute("href");
        if (!href) return;
        e.preventDefault();
        var li = link.closest("li");
        navOverlay.querySelectorAll(".drawer-links li.is-chosen").forEach(function (el) { el.classList.remove("is-chosen"); });
        if (li) li.classList.add("is-chosen");
        navOverlay.classList.add("is-expanding");
        var ul = navOverlay.querySelector(".drawer-links");
        if (ul) ul.scrollTop = 0;
        setTimeout(function () { window.location.href = href; }, 340);
      });
    });
  }
  window.addEventListener("pageshow", function () {
    if (!navOverlay) return;
    navOverlay.classList.remove("is-expanding", "open");
    navOverlay.querySelectorAll(".is-chosen").forEach(function (el) { el.classList.remove("is-chosen"); });
    navOverlay.hidden = true;
    if (navBackdrop) { navBackdrop.classList.remove("open"); navBackdrop.hidden = true; }
    document.body.classList.remove("drawer-open");
    if (menuOpenBtn) menuOpenBtn.setAttribute("aria-expanded", "false");
  });
  document.addEventListener("keydown", function (e) {
    if (!navOverlay || !navOverlay.classList.contains("open")) return;
    if (e.key === "Escape") { setDrawer(false); return; }
    if (e.key === "Tab") {
      var focusable = navOverlay.querySelectorAll('a[href], button:not([disabled]), [tabindex]:not([tabindex="-1"])');
      if (!focusable.length) return;
      var first = focusable[0], last = focusable[focusable.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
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
