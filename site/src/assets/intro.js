/* Darts intro: loaded as the first element inside <body> on the homepage only. */
(() => {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  try {
    if (sessionStorage.getItem("darts-intro-seen")) return;
    sessionStorage.setItem("darts-intro-seen", "1");
  } catch (e) { /* storage unavailable */ }

  const FLIGHT = 700, HOLD = 350, REVEAL = 650, DELAY = 60;
  const el = document.createElement("div");
  el.className = "dart-intro";
  el.setAttribute("aria-hidden", "true");
  el.innerHTML = `<svg viewBox="-280 -280 560 560">
    <defs>
      <filter id="board-grain" x="0%" y="0%" width="100%" height="100%">
        <feTurbulence type="fractalNoise" baseFrequency="0.82" numOctaves="3" seed="11" result="n"/>
        <feColorMatrix type="saturate" values="0" in="n" result="g"/>
        <feComponentTransfer in="g" result="c">
          <feFuncR type="linear" slope="1.5" intercept="-0.25"/>
          <feFuncG type="linear" slope="1.5" intercept="-0.25"/>
          <feFuncB type="linear" slope="1.5" intercept="-0.25"/>
        </feComponentTransfer>
        <feComposite in="c" in2="SourceGraphic" operator="in"/>
      </filter>
    </defs>
    <g class="b"><circle r="236" fill="none" stroke="#d6d3cb" stroke-width="1.5" stroke-dasharray="3 7"/><path d="M-268 0H-210M210 0H268M0-268V-210M0 210V268" stroke="#a1a6b0" stroke-width="1.5"/><circle r="194" fill="#fff" stroke="#111214" stroke-width="3"/><path fill="#111214" d="M-16.9 -106.7A108 108 0 0 1 16.9 -106.7L5.3 -33.6A34 34 0 0 0 -5.3 -33.6Z"/><path fill="#4b4e54" d="M-19.7 -124.4A126 126 0 0 1 19.7 -124.4L16.9 -106.7A108 108 0 0 0 -16.9 -106.7Z"/><path fill="#111214" d="M-26.6 -167.9A170 170 0 0 1 26.6 -167.9L19.7 -124.4A126 126 0 0 0 -19.7 -124.4Z"/><path fill="#4b4e54" d="M-29.4 -185.7A188 188 0 0 1 29.4 -185.7L26.6 -167.9A170 170 0 0 0 -26.6 -167.9Z"/><path fill="#f4f3ef" d="M16.9 -106.7A108 108 0 0 1 49.0 -96.2L15.4 -30.3A34 34 0 0 0 5.3 -33.6Z"/><path fill="#111214" d="M19.7 -124.4A126 126 0 0 1 57.2 -112.3L49.0 -96.2A108 108 0 0 0 16.9 -106.7Z"/><path fill="#f4f3ef" d="M26.6 -167.9A170 170 0 0 1 77.2 -151.5L57.2 -112.3A126 126 0 0 0 19.7 -124.4Z"/><path fill="#111214" d="M29.4 -185.7A188 188 0 0 1 85.4 -167.5L77.2 -151.5A170 170 0 0 0 26.6 -167.9Z"/><path fill="#111214" d="M49.0 -96.2A108 108 0 0 1 76.4 -76.4L24.0 -24.0A34 34 0 0 0 15.4 -30.3Z"/><path fill="#4b4e54" d="M57.2 -112.3A126 126 0 0 1 89.1 -89.1L76.4 -76.4A108 108 0 0 0 49.0 -96.2Z"/><path fill="#111214" d="M77.2 -151.5A170 170 0 0 1 120.2 -120.2L89.1 -89.1A126 126 0 0 0 57.2 -112.3Z"/><path fill="#4b4e54" d="M85.4 -167.5A188 188 0 0 1 132.9 -132.9L120.2 -120.2A170 170 0 0 0 77.2 -151.5Z"/><path fill="#f4f3ef" d="M76.4 -76.4A108 108 0 0 1 96.2 -49.0L30.3 -15.4A34 34 0 0 0 24.0 -24.0Z"/><path fill="#111214" d="M89.1 -89.1A126 126 0 0 1 112.3 -57.2L96.2 -49.0A108 108 0 0 0 76.4 -76.4Z"/><path fill="#f4f3ef" d="M120.2 -120.2A170 170 0 0 1 151.5 -77.2L112.3 -57.2A126 126 0 0 0 89.1 -89.1Z"/><path fill="#111214" d="M132.9 -132.9A188 188 0 0 1 167.5 -85.4L151.5 -77.2A170 170 0 0 0 120.2 -120.2Z"/><path fill="#111214" d="M96.2 -49.0A108 108 0 0 1 106.7 -16.9L33.6 -5.3A34 34 0 0 0 30.3 -15.4Z"/><path fill="#4b4e54" d="M112.3 -57.2A126 126 0 0 1 124.4 -19.7L106.7 -16.9A108 108 0 0 0 96.2 -49.0Z"/><path fill="#111214" d="M151.5 -77.2A170 170 0 0 1 167.9 -26.6L124.4 -19.7A126 126 0 0 0 112.3 -57.2Z"/><path fill="#4b4e54" d="M167.5 -85.4A188 188 0 0 1 185.7 -29.4L167.9 -26.6A170 170 0 0 0 151.5 -77.2Z"/><path fill="#f4f3ef" d="M106.7 -16.9A108 108 0 0 1 106.7 16.9L33.6 5.3A34 34 0 0 0 33.6 -5.3Z"/><path fill="#111214" d="M124.4 -19.7A126 126 0 0 1 124.4 19.7L106.7 16.9A108 108 0 0 0 106.7 -16.9Z"/><path fill="#f4f3ef" d="M167.9 -26.6A170 170 0 0 1 167.9 26.6L124.4 19.7A126 126 0 0 0 124.4 -19.7Z"/><path fill="#111214" d="M185.7 -29.4A188 188 0 0 1 185.7 29.4L167.9 26.6A170 170 0 0 0 167.9 -26.6Z"/><path fill="#111214" d="M106.7 16.9A108 108 0 0 1 96.2 49.0L30.3 15.4A34 34 0 0 0 33.6 5.3Z"/><path fill="#4b4e54" d="M124.4 19.7A126 126 0 0 1 112.3 57.2L96.2 49.0A108 108 0 0 0 106.7 16.9Z"/><path fill="#111214" d="M167.9 26.6A170 170 0 0 1 151.5 77.2L112.3 57.2A126 126 0 0 0 124.4 19.7Z"/><path fill="#4b4e54" d="M185.7 29.4A188 188 0 0 1 167.5 85.4L151.5 77.2A170 170 0 0 0 167.9 26.6Z"/><path fill="#f4f3ef" d="M96.2 49.0A108 108 0 0 1 76.4 76.4L24.0 24.0A34 34 0 0 0 30.3 15.4Z"/><path fill="#111214" d="M112.3 57.2A126 126 0 0 1 89.1 89.1L76.4 76.4A108 108 0 0 0 96.2 49.0Z"/><path fill="#f4f3ef" d="M151.5 77.2A170 170 0 0 1 120.2 120.2L89.1 89.1A126 126 0 0 0 112.3 57.2Z"/><path fill="#111214" d="M167.5 85.4A188 188 0 0 1 132.9 132.9L120.2 120.2A170 170 0 0 0 151.5 77.2Z"/><path fill="#111214" d="M76.4 76.4A108 108 0 0 1 49.0 96.2L15.4 30.3A34 34 0 0 0 24.0 24.0Z"/><path fill="#4b4e54" d="M89.1 89.1A126 126 0 0 1 57.2 112.3L49.0 96.2A108 108 0 0 0 76.4 76.4Z"/><path fill="#111214" d="M120.2 120.2A170 170 0 0 1 77.2 151.5L57.2 112.3A126 126 0 0 0 89.1 89.1Z"/><path fill="#4b4e54" d="M132.9 132.9A188 188 0 0 1 85.4 167.5L77.2 151.5A170 170 0 0 0 120.2 120.2Z"/><path fill="#f4f3ef" d="M49.0 96.2A108 108 0 0 1 16.9 106.7L5.3 33.6A34 34 0 0 0 15.4 30.3Z"/><path fill="#111214" d="M57.2 112.3A126 126 0 0 1 19.7 124.4L16.9 106.7A108 108 0 0 0 49.0 96.2Z"/><path fill="#f4f3ef" d="M77.2 151.5A170 170 0 0 1 26.6 167.9L19.7 124.4A126 126 0 0 0 57.2 112.3Z"/><path fill="#111214" d="M85.4 167.5A188 188 0 0 1 29.4 185.7L26.6 167.9A170 170 0 0 0 77.2 151.5Z"/><path fill="#111214" d="M16.9 106.7A108 108 0 0 1 -16.9 106.7L-5.3 33.6A34 34 0 0 0 5.3 33.6Z"/><path fill="#4b4e54" d="M19.7 124.4A126 126 0 0 1 -19.7 124.4L-16.9 106.7A108 108 0 0 0 16.9 106.7Z"/><path fill="#111214" d="M26.6 167.9A170 170 0 0 1 -26.6 167.9L-19.7 124.4A126 126 0 0 0 19.7 124.4Z"/><path fill="#4b4e54" d="M29.4 185.7A188 188 0 0 1 -29.4 185.7L-26.6 167.9A170 170 0 0 0 26.6 167.9Z"/><path fill="#f4f3ef" d="M-16.9 106.7A108 108 0 0 1 -49.0 96.2L-15.4 30.3A34 34 0 0 0 -5.3 33.6Z"/><path fill="#111214" d="M-19.7 124.4A126 126 0 0 1 -57.2 112.3L-49.0 96.2A108 108 0 0 0 -16.9 106.7Z"/><path fill="#f4f3ef" d="M-26.6 167.9A170 170 0 0 1 -77.2 151.5L-57.2 112.3A126 126 0 0 0 -19.7 124.4Z"/><path fill="#111214" d="M-29.4 185.7A188 188 0 0 1 -85.4 167.5L-77.2 151.5A170 170 0 0 0 -26.6 167.9Z"/><path fill="#111214" d="M-49.0 96.2A108 108 0 0 1 -76.4 76.4L-24.0 24.0A34 34 0 0 0 -15.4 30.3Z"/><path fill="#4b4e54" d="M-57.2 112.3A126 126 0 0 1 -89.1 89.1L-76.4 76.4A108 108 0 0 0 -49.0 96.2Z"/><path fill="#111214" d="M-77.2 151.5A170 170 0 0 1 -120.2 120.2L-89.1 89.1A126 126 0 0 0 -57.2 112.3Z"/><path fill="#4b4e54" d="M-85.4 167.5A188 188 0 0 1 -132.9 132.9L-120.2 120.2A170 170 0 0 0 -77.2 151.5Z"/><path fill="#f4f3ef" d="M-76.4 76.4A108 108 0 0 1 -96.2 49.0L-30.3 15.4A34 34 0 0 0 -24.0 24.0Z"/><path fill="#111214" d="M-89.1 89.1A126 126 0 0 1 -112.3 57.2L-96.2 49.0A108 108 0 0 0 -76.4 76.4Z"/><path fill="#f4f3ef" d="M-120.2 120.2A170 170 0 0 1 -151.5 77.2L-112.3 57.2A126 126 0 0 0 -89.1 89.1Z"/><path fill="#111214" d="M-132.9 132.9A188 188 0 0 1 -167.5 85.4L-151.5 77.2A170 170 0 0 0 -120.2 120.2Z"/><path fill="#111214" d="M-96.2 49.0A108 108 0 0 1 -106.7 16.9L-33.6 5.3A34 34 0 0 0 -30.3 15.4Z"/><path fill="#4b4e54" d="M-112.3 57.2A126 126 0 0 1 -124.4 19.7L-106.7 16.9A108 108 0 0 0 -96.2 49.0Z"/><path fill="#111214" d="M-151.5 77.2A170 170 0 0 1 -167.9 26.6L-124.4 19.7A126 126 0 0 0 -112.3 57.2Z"/><path fill="#4b4e54" d="M-167.5 85.4A188 188 0 0 1 -185.7 29.4L-167.9 26.6A170 170 0 0 0 -151.5 77.2Z"/><path fill="#f4f3ef" d="M-106.7 16.9A108 108 0 0 1 -106.7 -16.9L-33.6 -5.3A34 34 0 0 0 -33.6 5.3Z"/><path fill="#111214" d="M-124.4 19.7A126 126 0 0 1 -124.4 -19.7L-106.7 -16.9A108 108 0 0 0 -106.7 16.9Z"/><path fill="#f4f3ef" d="M-167.9 26.6A170 170 0 0 1 -167.9 -26.6L-124.4 -19.7A126 126 0 0 0 -124.4 19.7Z"/><path fill="#111214" d="M-185.7 29.4A188 188 0 0 1 -185.7 -29.4L-167.9 -26.6A170 170 0 0 0 -167.9 26.6Z"/><path fill="#111214" d="M-106.7 -16.9A108 108 0 0 1 -96.2 -49.0L-30.3 -15.4A34 34 0 0 0 -33.6 -5.3Z"/><path fill="#4b4e54" d="M-124.4 -19.7A126 126 0 0 1 -112.3 -57.2L-96.2 -49.0A108 108 0 0 0 -106.7 -16.9Z"/><path fill="#111214" d="M-167.9 -26.6A170 170 0 0 1 -151.5 -77.2L-112.3 -57.2A126 126 0 0 0 -124.4 -19.7Z"/><path fill="#4b4e54" d="M-185.7 -29.4A188 188 0 0 1 -167.5 -85.4L-151.5 -77.2A170 170 0 0 0 -167.9 -26.6Z"/><path fill="#f4f3ef" d="M-96.2 -49.0A108 108 0 0 1 -76.4 -76.4L-24.0 -24.0A34 34 0 0 0 -30.3 -15.4Z"/><path fill="#111214" d="M-112.3 -57.2A126 126 0 0 1 -89.1 -89.1L-76.4 -76.4A108 108 0 0 0 -96.2 -49.0Z"/><path fill="#f4f3ef" d="M-151.5 -77.2A170 170 0 0 1 -120.2 -120.2L-89.1 -89.1A126 126 0 0 0 -112.3 -57.2Z"/><path fill="#111214" d="M-167.5 -85.4A188 188 0 0 1 -132.9 -132.9L-120.2 -120.2A170 170 0 0 0 -151.5 -77.2Z"/><path fill="#111214" d="M-76.4 -76.4A108 108 0 0 1 -49.0 -96.2L-15.4 -30.3A34 34 0 0 0 -24.0 -24.0Z"/><path fill="#4b4e54" d="M-89.1 -89.1A126 126 0 0 1 -57.2 -112.3L-49.0 -96.2A108 108 0 0 0 -76.4 -76.4Z"/><path fill="#111214" d="M-120.2 -120.2A170 170 0 0 1 -77.2 -151.5L-57.2 -112.3A126 126 0 0 0 -89.1 -89.1Z"/><path fill="#4b4e54" d="M-132.9 -132.9A188 188 0 0 1 -85.4 -167.5L-77.2 -151.5A170 170 0 0 0 -120.2 -120.2Z"/><path fill="#f4f3ef" d="M-49.0 -96.2A108 108 0 0 1 -16.9 -106.7L-5.3 -33.6A34 34 0 0 0 -15.4 -30.3Z"/><path fill="#111214" d="M-57.2 -112.3A126 126 0 0 1 -19.7 -124.4L-16.9 -106.7A108 108 0 0 0 -49.0 -96.2Z"/><path fill="#f4f3ef" d="M-77.2 -151.5A170 170 0 0 1 -26.6 -167.9L-19.7 -124.4A126 126 0 0 0 -57.2 -112.3Z"/><path fill="#111214" d="M-85.4 -167.5A188 188 0 0 1 -29.4 -185.7L-26.6 -167.9A170 170 0 0 0 -77.2 -151.5Z"/><circle r="188" fill="none" stroke="#e2dfd7" stroke-width="1.2"/><circle r="170" fill="none" stroke="#e2dfd7" stroke-width="1.2"/><circle r="126" fill="none" stroke="#e2dfd7" stroke-width="1.2"/><circle r="108" fill="none" stroke="#e2dfd7" stroke-width="1.2"/><circle r="34" fill="#d8d6cf" stroke="#111214" stroke-width="3"/><circle r="15" fill="#111214"/><circle r="194" fill="#808080" filter="url(#board-grain)" opacity="0.28"/></g>
    <circle class="r" r="15" fill="none" stroke="#111214" stroke-width="4" opacity="0"/>
    <g class="d" opacity="0" stroke-linejoin="round">
      <path d="M0 0L-34-3V3Z" fill="#a1a6b0" stroke="#111214" stroke-width="1"/>
      <rect x="-98" y="-8" width="66" height="16" rx="7" fill="#24262c" stroke="#fff" stroke-width="2"/>
      <path d="M-82-7V7M-70-7V7M-58-7V7" stroke="#a1a6b0" stroke-width="3"/>
      <rect x="-142" y="-4" width="46" height="8" fill="#111214" stroke="#fff" stroke-width="1.5"/>
      <path d="M-134 0L-163-34H-198L-180 0L-198 34H-163Z" fill="#24262c" stroke="#f4f3ef" stroke-width="3"/>
      <path d="M-134 0H-180" stroke="#111214" stroke-width="2.5"/>
    </g>
  </svg>`;
  document.body.appendChild(el);
  const svg = el.firstElementChild;
  const [board, ring, dart] = [".b", ".r", ".d"].map(s => el.querySelector(s));
  const unit = svg.getBoundingClientRect().width / 560 || 1;
  const x0 = -(innerWidth / 2) / unit - 220, y0 = 140, cx = x0 * 0.42, cy = -210;
  let frame, start, gone = false;
  const done = () => {
    if (gone) return;
    gone = true;
    cancelAnimationFrame(frame);
    clearTimeout(safety);
    el.remove();
    removeEventListener("keydown", done);
  };
  const safety = setTimeout(done, 3500);
  el.addEventListener("click", done);
  addEventListener("keydown", done);

  function draw(t) {
    const u = Math.min(Math.max(t / FLIGHT, 0), 1), p = u * (0.6 + 0.4 * u), q = 1 - p;
    const x = q * q * x0 + 2 * q * p * cx, y = q * q * y0 + 2 * q * p * cy;
    let angle = Math.atan2(q * (cy - y0) - p * cy, q * (cx - x0) - p * cx) * 180 / Math.PI;
    const after = t - FLIGHT;
    let shake = 0;
    if (after >= 0) {
      const decay = Math.exp(-after / 130);
      angle += 9 * decay * Math.sin(after / 17);
      shake = 7 * decay * Math.sin(after / 22);
      const r = Math.min(after / 450, 1);
      ring.setAttribute("r", 15 + 230 * (1 - (1 - r) ** 2));
      ring.setAttribute("opacity", 1 - r);
    }
    board.setAttribute("transform", `translate(${shake} 0)`);
    dart.setAttribute("opacity", t < 0 ? 0 : 1);
    dart.setAttribute("transform", `translate(${x + shake} ${y}) rotate(${angle}) scale(${1.9 - 0.75 * p})`);

    const v = Math.min(Math.max((after - HOLD) / REVEAL, 0), 1);
    if (v > 0) {
      const e = v * v * v, hole = e * Math.hypot(innerWidth, innerHeight) / 2 + v * 20;
      const mask = `radial-gradient(circle at 50% 50%, transparent ${hole}px, #000 ${hole + 1}px)`;
      el.style.webkitMaskImage = el.style.maskImage = mask;
      svg.style.transform = `scale(${1 + 0.6 * e})`;
      svg.style.opacity = 1 - e;
    }
  }
  const tick = now => {
    start ??= now;
    const t = now - start - DELAY;
    draw(t);
    if (t < FLIGHT + HOLD + REVEAL) frame = requestAnimationFrame(tick); else done();
  };
  frame = requestAnimationFrame(tick);
})();
