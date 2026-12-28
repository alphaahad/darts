/* Live aggregate analytics loader for /stats/ (100% CSP-safe: ZERO inline style= attributes). */
(function () {
  "use strict";
  var box = document.querySelector(".stats-page");
  if (!box) return;
  var root = document.body.getAttribute("data-root") || "../";
  var body = document.getElementById("live-analytics-body");
  var updated = document.getElementById("live-analytics-updated");
  var statusBox = document.getElementById("live-analytics-status");
  var buttons = box.querySelectorAll("[data-metrics-days]");

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function fmt(n) { return Number(n || 0).toLocaleString("en-GB"); }

  function renderFunnel(title, steps, note) {
    var rows = (steps || []).map(function (st) {
      var w = Math.max(0, Math.min(100, Number(st.pct || 0)));
      return '<div class="funnel-row">' +
        '<div class="funnel-meta">' +
          '<span class="funnel-step">' + esc(st.step) + '</span>' +
          '<span class="funnel-val"><strong>' + fmt(st.count) + '</strong> <span class="funnel-pct">' + w.toFixed(1) + '%</span></span>' +
        '</div>' +
        '<progress class="funnel-progress" max="100" value="' + w.toFixed(1) + '" aria-label="' + esc(st.step) + ' ' + w.toFixed(1) + ' percent"></progress>' +
      '</div>';
    }).join("");
    return '<article class="stats-panel">' +
      '<div class="stats-panel-head"><h3>' + esc(title) + '</h3></div>' +
      '<div class="funnel-list">' + rows + '</div>' +
      (note ? '<p class="stats-panel-note">' + esc(note) + '</p>' : '') +
    '</article>';
  }

  function renderTop(title, items, fmtKey) {
    if (!items || !items.length) {
      return '<article class="stats-panel">' +
        '<div class="stats-panel-head"><h3>' + esc(title) + '</h3></div>' +
        '<p class="stats-empty">No activity recorded yet in this window.</p>' +
      '</article>';
    }
    var maxC = Math.max.apply(null, items.slice(0, 8).map(function (it) { return Number(it.count || 0); }).concat([1]));
    var rows = items.slice(0, 8).map(function (it, idx) {
      var label = fmtKey ? fmtKey(it.key) : esc(it.key);
      var pct = Math.max(2, Math.round((Number(it.count || 0) / maxC) * 100));
      return '<li class="top-row">' +
        '<span class="top-rank">' + (idx + 1) + '</span>' +
        '<span class="top-label">' + label + '</span>' +
        '<span class="top-count">' + fmt(it.count) + '</span>' +
        '<progress class="top-bar" max="100" value="' + pct + '" aria-hidden="true"></progress>' +
      '</li>';
    }).join("");
    return '<article class="stats-panel">' +
      '<div class="stats-panel-head"><h3>' + esc(title) + '</h3></div>' +
      '<ul class="top-list" role="list">' + rows + '</ul>' +
    '</article>';
  }

  function renderDaily(daily) {
    if (!daily || !daily.length) return "";
    var totals = daily.map(function (d) {
      return (d.web_pv || 0) + (d.mcp_calls || 0) + (d.api_calls || 0);
    });
    var sumAll = totals.reduce(function (a, b) { return a + b; }, 0);
    var maxVal = Math.max.apply(null, totals.concat([1]));
    var W = 1000, H = 190, padL = 42, padR = 12, padT = 18, padB = 34;
    var plotW = W - padL - padR;
    var plotH = H - padT - padB;
    var step = plotW / daily.length;
    var barW = Math.max(8, Math.min(44, step * 0.62));
    var labelEvery = daily.length > 14 ? 5 : 1;

    var grid = [0, 0.5, 1].map(function (frac) {
      var y = padT + plotH * (1 - frac);
      var lbl = Math.round(maxVal * frac);
      return '<line x1="' + padL + '" y1="' + y.toFixed(1) + '" x2="' + (W - padR) + '" y2="' + y.toFixed(1) + '" stroke="rgba(40,40,40,0.12)" stroke-width="1"/>' +
             '<text x="' + (padL - 8) + '" y="' + (y + 4).toFixed(1) + '" text-anchor="end" class="chart-axis">' + fmt(lbl) + '</text>';
    }).join("");

    var bars = daily.map(function (d, i) {
      var val = totals[i];
      var bh = val > 0 ? Math.max(4, (val / maxVal) * plotH) : 2;
      var x = padL + i * step + (step - barW) * 0.5;
      var y = padT + plotH - bh;
      var tip = esc(d.date + ": " + d.web_pv + " views, " + d.downloads + " downloads, " + d.mcp_calls + " MCP, " + d.api_calls + " API");
      var showLbl = (i % labelEvery === 0) || (i === daily.length - 1);
      var lbl = showLbl
        ? '<text x="' + (x + barW * 0.5).toFixed(1) + '" y="' + (H - 10) + '" text-anchor="middle" class="chart-axis">' + esc(d.date.slice(5)) + '</text>'
        : "";
      var valLbl = (val > 0 && daily.length <= 10)
        ? '<text x="' + (x + barW * 0.5).toFixed(1) + '" y="' + (y - 6).toFixed(1) + '" text-anchor="middle" class="chart-val">' + fmt(val) + '</text>'
        : "";
      var fill = val > 0 ? "#111111" : "rgba(40,40,40,0.16)";
      return '<g><title>' + tip + '</title>' +
        '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + barW.toFixed(1) + '" height="' + bh.toFixed(1) + '" fill="' + fill + '"/>' +
        valLbl + lbl + '</g>';
    }).join("");

    return '<article class="stats-panel spark-panel">' +
      '<div class="stats-panel-head">' +
        '<h3>Daily activity</h3>' +
        '<span class="caption-mono">' + fmt(sumAll) + ' total events (views + MCP + API)</span>' +
      '</div>' +
      '<div class="chart-wrap">' +
        '<svg class="daily-chart" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Daily activity bar chart">' +
          grid + bars +
        '</svg>' +
      '</div>' +
    '</article>';
  }

  function load(days) {
    buttons.forEach(function (b) {
      var on = Number(b.getAttribute("data-metrics-days")) === days;
      b.setAttribute("aria-pressed", on ? "true" : "false");
      b.classList.toggle("active", on);
    });
    fetch(root + "api/metrics?days=" + days, { credentials: "omit" })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (data) {
        if (!data || !data.enabled) {
          body.innerHTML = '<p class="stats-offline">' + esc((data && data.reason) || "Live aggregate counters are not configured yet.") + '</p>';
          if (updated) updated.textContent = "Storage offline";
          if (statusBox) statusBox.classList.remove("is-live");
          return;
        }
        var k = data.kpis || {};
        var kpis = '<div class="kpi-grid">' +
          '<div class="kpi-card"><span class="kpi-lbl">Pageviews</span><span class="kpi-val">' + fmt(k.pageviews) + '</span></div>' +
          '<div class="kpi-card"><span class="kpi-lbl">Searches</span><span class="kpi-val">' + fmt(k.searches) + '</span></div>' +
          '<div class="kpi-card"><span class="kpi-lbl">Zip downloads</span><span class="kpi-val">' + fmt(k.downloads) + '</span></div>' +
          '<div class="kpi-card"><span class="kpi-lbl">Copy clicks</span><span class="kpi-val">' + fmt(k.copies) + '</span></div>' +
          '<div class="kpi-card"><span class="kpi-lbl">MCP v3 calls</span><span class="kpi-val">' + fmt(k.mcp_calls) + '</span></div>' +
          '<div class="kpi-card"><span class="kpi-lbl">API v1 calls</span><span class="kpi-val">' + fmt(k.api_calls) + '</span></div>' +
        '</div>';

        var f = data.funnels || {};
        var funnels = '<div class="stats-grid stats-grid-3">' +
          renderFunnel("Website funnel", f.web, "Zero-result searches: " + Number(f.search_zero_rate_pct || 0).toFixed(1) + "%") +
          renderFunnel("MCP v3 funnel", f.mcp, "Zero-match find_dart: " + Number(f.mcp_zero_rate_pct || 0).toFixed(1) + "%") +
          renderFunnel("Kit funnel", f.kits, "Kit page views to kit zip downloads.") +
        '</div>';

        var skillLink = function (id) { return '<a href="' + root + 'skills/' + encodeURIComponent(id) + '/">' + esc(id) + '</a>'; };
        var tops = '<div class="stats-grid stats-grid-3">' +
          renderTop("Top skills viewed", data.top_skills_viewed, skillLink) +
          renderTop("Top skills downloaded", data.top_skills_downloaded, skillLink) +
          renderTop("Top skills via MCP", data.top_skills_mcp, skillLink) +
          renderTop("Top referrers", data.top_referrers) +
          renderTop("Top pages", data.top_pages) +
          renderTop("Top MCP clients", data.top_mcp_clients) +
        '</div>';

        body.innerHTML = kpis + renderDaily(data.daily) + funnels + tops;
        var ts = data.updated_at ? data.updated_at.replace("T", " ").replace("Z", " UTC") : "";
        if (updated) updated.textContent = "Live · " + data.days + "d · " + ts;
        if (statusBox) statusBox.classList.add("is-live");
      })
      .catch(function () {
        body.innerHTML = '<p class="stats-offline">Live aggregate counts could not load right now.</p>';
        if (updated) updated.textContent = "Unavailable";
        if (statusBox) statusBox.classList.remove("is-live");
      });
  }

  buttons.forEach(function (b) {
    b.addEventListener("click", function () {
      load(Number(b.getAttribute("data-metrics-days")) || 7);
    });
  });
  load(7);
})();
