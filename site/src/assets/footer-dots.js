/* Darts dot wordmark. Needs a canvas with id "dart-dots" placed before this script. */
(() => {
  const cv = document.getElementById("dart-dots");
  if (!cv) return;
  const ctx = cv.getContext("2d");
  if (!ctx) return;
  const INK = "#111214", RED = "#d6381a", COLORS = [RED, RED, "#1f9e78", "#a1a6b0", "#d6d3cb"];
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  let dots = [], W = 0, H = 0, step = 10, mouse = null, dart = null, frame = 0;
  cv.setAttribute("role", "img");
  cv.setAttribute("aria-label", "Darts");

  function build() {
    W = cv.clientWidth; if (!W) return;
    H = Math.round(W * 0.3);
    const dpr = Math.min(Math.max(devicePixelRatio || 1, 2), 3);
    cv.width = W * dpr; cv.height = H * dpr; cv.style.height = H + "px";
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    step = Math.max(3.4, W / 190);

    // draw the target mark + word off screen, then sample it on a grid
    const SS = 3;   // supersample the shape so dot sizes follow its true edges
    const off = document.createElement("canvas"); off.width = W * SS; off.height = H * SS;
    const o = off.getContext("2d", { willReadFrequently: true });
    o.scale(SS, SS);
    let size = H * 0.85;
    const font = () => `800 ${size}px "Plus Jakarta Sans", system-ui, sans-serif`;
    o.font = font();
    const R = H * 0.36, gap = R * 0.45;
    size *= Math.min(1, (W * 0.94 - 2 * R - gap) / o.measureText("Darts").width);
    o.font = font();
    const x0 = (W - 2 * R - gap - o.measureText("Darts").width) / 2, cx = x0 + R, cy = H / 2;
    o.textBaseline = "alphabetic"; o.fillStyle = INK;
    o.fillText("Darts", x0 + 2 * R + gap, cy + size * 0.36);
    const disc = (r, c) => { o.fillStyle = c; o.beginPath(); o.arc(cx, cy, r, 0, 7); o.fill(); };
    disc(R, INK);
    o.globalCompositeOperation = "destination-out"; disc(R * 0.72, "#000");
    o.globalCompositeOperation = "source-over"; disc(R * 0.48, INK);
    o.globalCompositeOperation = "destination-out"; disc(R * 0.28, "#000");
    o.globalCompositeOperation = "source-over"; disc(R * 0.16, RED);

    const OW = off.width, OH = off.height, px = o.getImageData(0, 0, OW, OH).data;
    dots = [];
    for (let y = step / 2; y < H; y += step) for (let x = step / 2; x < W; x += step) {
      let cover = 0, red = 0;
      for (let j = 0; j < 5; j++) for (let k = 0; k < 5; k++) {
        const sx = ((x + ((k + 0.5) / 5 - 0.5) * step) * SS) | 0;
        const sy = ((y + ((j + 0.5) / 5 - 0.5) * step) * SS) | 0;
        if (sx < 0 || sy < 0 || sx >= OW || sy >= OH) continue;
        const i = (sy * OW + sx) * 4;
        if (px[i + 3] > 128) { cover++; if (px[i] > 120) red++; }
      }
      cover /= 25;
      if (cover > 0.2) dots.push({ hx: x, hy: y, x, y, vx: 0, vy: 0, heat: 0,
        r: step * 0.44 * Math.sqrt(cover), base: red > cover * 12 ? RED : INK,
        alt: COLORS[Math.random() * COLORS.length | 0], hollow: Math.random() < 0.2 });
    }
    wake();
  }

  function push(mx, my, radius, force) {
    for (const d of dots) {
      const dx = d.x - mx, dy = d.y - my, dist = Math.hypot(dx, dy) || 1;
      if (dist < radius) {
        const f = (1 - dist / radius) * force * (0.5 + Math.random());
        d.vx += dx / dist * f; d.vy += dy / dist * f; d.heat = 1;
      }
    }
  }

  function render(now) {
    frame = 0;
    let busy = false;
    if (mouse) push(mouse.x, mouse.y, Math.max(45, W * 0.065), 1.6);
    ctx.clearRect(0, 0, W, H);
    for (const d of dots) {
      d.vx = (d.vx + (d.hx - d.x) * 0.018) * 0.9;
      d.vy = (d.vy + (d.hy - d.y) * 0.018) * 0.9;
      d.x += d.vx; d.y += d.vy; d.heat *= 0.975;
      if (d.heat > 0.02 || Math.abs(d.x - d.hx) > 0.2 || Math.abs(d.vx) > 0.05) busy = true;
      ctx.beginPath(); ctx.arc(d.x, d.y, d.r, 0, Math.PI * 2);
      const hot = d.heat > 0.15;
      ctx.fillStyle = ctx.strokeStyle = hot ? d.alt : d.base;
      if (hot && d.hollow) { ctx.lineWidth = 1; ctx.stroke(); } else ctx.fill();
    }
    if (dart) { drawDart(now); busy = true; }
    if (busy || mouse) wake();
  }

  function drawDart(now) {
    const t = now - dart.start, u = Math.min(t / 420, 1);
    const x = dart.x - (1 - u) * W * 0.6, y = dart.y - (1 - u) * H * 0.25 - Math.sin(u * Math.PI) * H * 0.2;
    if (u === 1 && !dart.hit) { dart.hit = true; push(dart.x, dart.y, W * 0.13, 11); }
    if (t > 1400) { dart = null; return; }
    ctx.save();
    ctx.globalAlpha = Math.min(1, (1400 - t) / 300);
    ctx.translate(x, y);
    ctx.rotate(0.32 + (dart.hit ? 0.16 * Math.exp(-(t - 420) / 130) * Math.sin(t / 17) : 0));
    ctx.scale(W / 1100, W / 1100);
    const poly = (c, pts) => { ctx.fillStyle = c; ctx.beginPath(); pts.forEach(p => ctx.lineTo(...p)); ctx.fill(); };
    poly("#a1a6b0", [[0, 0], [-30, -3], [-30, 3]]);
    poly("#24262c", [[-30, -8], [-92, -8], [-92, 8], [-30, 8]]);
    poly(INK, [[-92, -3.5], [-132, -3.5], [-132, 3.5], [-92, 3.5]]);
    poly(RED, [[-122, 0], [-150, -30], [-182, -30], [-164, 0], [-182, 30], [-150, 30]]);
    ctx.restore();
  }

  const wake = () => { frame ||= requestAnimationFrame(render); };
  const pos = e => { const r = cv.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top }; };
  if (!still) {
    cv.addEventListener("pointermove", e => { mouse = pos(e); wake(); });
    cv.addEventListener("pointerleave", () => { mouse = null; });
    cv.addEventListener("pointercancel", () => { mouse = null; });
    cv.addEventListener("pointerup", e => { if (e.pointerType === "touch") mouse = null; });
    cv.addEventListener("pointerdown", e => { dart = { ...pos(e), start: performance.now(), hit: false }; wake(); });
  }
  new ResizeObserver(() => {
    if (cv.clientWidth !== W) requestAnimationFrame(() => { if (cv.clientWidth !== W) build(); });
  }).observe(cv);
  (document.fonts ? document.fonts.load('800 100px "Plus Jakarta Sans"') : Promise.resolve()).finally(build);
})();
