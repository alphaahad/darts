/* Live aggregate analytics loader for /stats/ (CSP-safe, zero deps). */
(function () {
  "use strict";
  var box = document.getElementById("live-analytics");
  if (!box) return;
  var root = document.body.getAttribute("data-root") || "../";
  var body = document.getElementById("live-analytics-body");
  var updated = document.getElementById("live-analytics-updated");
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
        '<div class="funnel-meta"><span>' + esc(st.step) + '</span><span><strong>' + fmt(st.count) + '</strong> (' + w.toFixed(1) + '%)</span></div>' +
        '<div class="funnel-track"><div class="funnel-fill" style="width:' + w.toFixed(1) + '%"></div></div>' +
      '</div>';
    }).join("");
    return '<div class="stats-panel"><h3>' + esc(title) + '</h3>' + rows + (note ? '<p class="small">' + esc(note) + '</p>' : '') + '</div>';
  }

  function renderTop(title, items, fmtKey) {
    if (!items || !items.length) {
      return '<div class="stats-panel"><h3>' + esc(title) + '</h3><p class="small">No data yet in this window.</p></div>';
    }
    var rows = items.slice(0, 8).map(function (it) {
      var label = fmtKey ? fmtKey(it.key) : esc(it.key);
      return '<li><span>' + label + '</span><strong>' + fmt(it.count) + '</strong></li>';
    }).join("");
    return '<div class="stats-panel"><h3>' + esc(title) + '</h3><ul class="top-list" role="list">' + rows + '</ul></div>';
  }

  function renderDaily(daily) {
    if (!daily || !daily.length) return "";
    var maxPv = Math.max.apply(null, daily.map(function (d) { return (d.web_pv || 0) + (d.mcp_calls || 0) + (d.api_calls || 0); }).concat([1]));
    var bars = daily.map(function (d) {
      var total = (d.web_pv || 0) + (d.mcp_calls || 0) + (d.api_calls || 0);
      var h = Math.max(total ? 6 : 2, Math.round((total / maxPv) * 100));
      var lbl = esc(d.date.slice(5));
      var tip = esc(d.date + ": " + d.web_pv + " views, " + d.downloads + " downloads, " + d.mcp_calls + " MCP, " + d.api_calls + " API");
      return '<div class="spark-col" title="' + tip + '"><div class="spark-bar" style="height:' + h + '%"></div><span class="spark-lbl">' + lbl + '</span></div>';
    }).join("");
    return '<div class="stats-panel spark-panel"><h3>Daily activity (views + MCP + API)</h3><div class="spark-grid" aria-label="Daily activity bars">' + bars + '</div></div>';
  }

  function load(days) {
    buttons.forEach(function (b) {
      var on = Number(b.getAttribute("data-metrics-days")) === days;
      b.setAttribute("aria-pressed", on ? "true" : "false");
      b.classList.toggle("active", on);
    });
    body.innerHTML = '<p class="small">Loading aggregate counts&hellip;</p>';
    fetch(root + "api/metrics?days=" + days, { credentials: "omit" })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (data) {
        if (!data || !data.enabled) {
          body.innerHTML = '<p class="stats-offline">' + esc((data && data.reason) || "Live aggregate counters are not configured yet.") + '</p>';
          if (updated) updated.textContent = "Storage not connected";
          return;
        }
        var k = data.kpis || {};
        var kpis = '<div class="kpi-grid">' +
          '<div class="kpi-card"><span class="kpi-val">' + fmt(k.pageviews) + '</span><span class="kpi-lbl">Pageviews</span></div>' +
          '<div class="kpi-card"><span class="kpi-val">' + fmt(k.searches) + '</span><span class="kpi-lbl">Searches</span></div>' +
          '<div class="kpi-card"><span class="kpi-val">' + fmt(k.downloads) + '</span><span class="kpi-lbl">Zip Downloads</span></div>' +
          '<div class="kpi-card"><span class="kpi-val">' + fmt(k.copies) + '</span><span class="kpi-lbl">Copy Clicks</span></div>' +
          '<div class="kpi-card"><span class="kpi-val">' + fmt(k.mcp_calls) + '</span><span class="kpi-lbl">MCP Calls</span></div>' +
          '<div class="kpi-card"><span class="kpi-val">' + fmt(k.api_calls) + '</span><span class="kpi-lbl">API v1 Calls</span></div>' +
        '</div>';

        var f = data.funnels || {};
        var funnels = '<div class="stats-grid">' +
          renderFunnel("Website funnel", f.web, "Zero-result search rate: " + Number(f.search_zero_rate_pct || 0).toFixed(1) + "%") +
          renderFunnel("MCP v3 funnel", f.mcp, "Zero-match find_dart rate: " + Number(f.mcp_zero_rate_pct || 0).toFixed(1) + "%") +
          renderFunnel("Kit funnel", f.kits, "Kit page views to kit zip downloads.") +
        '</div>';

        var skillLink = function (id) { return '<a href="' + root + 'skills/' + encodeURIComponent(id) + '/">' + esc(id) + '</a>'; };
        var tops = '<div class="stats-grid">' +
          renderTop("Top skills viewed", data.top_skills_viewed, skillLink) +
          renderTop("Top skills downloaded", data.top_skills_downloaded, skillLink) +
          renderTop("Top skills via MCP", data.top_skills_mcp, skillLink) +
          renderTop("Top referrer domains", data.top_referrers) +
          renderTop("Top pages", data.top_pages) +
          renderTop("Top MCP clients", data.top_mcp_clients) +
        '</div>';

        body.innerHTML = kpis + renderDaily(data.daily) + funnels + tops;
        if (updated) updated.textContent = "Last " + data.days + " days · updated " + (data.updated_at || "");
      })
      .catch(function () {
        body.innerHTML = '<p class="stats-offline">Live aggregate counts could not load right now.</p>';
      });
  }

  buttons.forEach(function (b) {
    b.addEventListener("click", function () {
      load(Number(b.getAttribute("data-metrics-days")) || 7);
    });
  });
  load(7);
})();
