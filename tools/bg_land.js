function drawBg(W, H) {
  const f = (n) => n.toFixed(1);
  let s = `<rect width="${W}" height="${H}" fill="#eef5ee"/>`;
  for (let x = 0; x <= W; x += 48) s += `<line x1="${x}" y1="0" x2="${x}" y2="${H}" stroke="#dbe7dd"/>`;
  for (let y = 0; y <= H; y += 48) s += `<line x1="0" y1="${y}" x2="${W}" y2="${y}" stroke="#dbe7dd"/>`;
  const hill = (cx, cy, n, sx, sy, seed, lab) => {
    for (let k = 1; k <= n; k++) {
      const r = 34 * k; let d = "";
      for (let i = 0; i <= 72; i++) { const t = i / 72 * Math.PI * 2, w = 1 + .12 * Math.sin(3 * t + k * .7 + seed) + .07 * Math.cos(5 * t - k + seed); d += (i ? "L" : "M") + f(cx + Math.cos(t) * r * sx * w) + "," + f(cy + Math.sin(t) * r * sy * w); }
      s += `<path d="${d}Z" fill="none" stroke="${k % 4 === 0 ? "#8fbfa6" : "#bfdacb"}" stroke-width="${k % 4 === 0 ? 1.6 : 1}"/>`;
      if (k % 4 === 0) s += `<text x="${f(cx + r * sx + 6)}" y="${f(cy + 4)}" font-size="11" fill="#6c9c83" font-family="Inter,sans-serif">${lab + k * 2} m</text>`;
    }
  };
  hill(W * .12, H * .2, 9, 1.5, .8, 0, 30); hill(W * .9, H * .82, 10, 1.4, .9, 2, 20); hill(W * .55, H * 1.05, 6, 1.8, .6, 4, 12);
  const ry = (x) => H * .64 - (x / W) * H * .12 + Math.sin(x / 160) * 10;
  let road = ""; for (let x = -10; x <= W + 10; x += 10) road += (x < 0 ? "M" : "L") + x + "," + f(ry(x));
  s += `<path d="${road}" stroke="#e7dec8" stroke-width="26" fill="none"/><path d="${road}" stroke="#c9b98f" stroke-width="1.2" stroke-dasharray="10 8" fill="none"/>`;
  s += `<text x="${f(W * .06)}" y="${f(ry(W * .06) + 30)}" font-size="12" fill="#8a7b55" font-style="italic" font-family="Inter,sans-serif">Access road (15 m)</text>`;
  // plots along the road
  const n = Math.max(3, Math.round(W / 220)), pw = W / n; let b = 1;
  for (let i = 0; i < n; i++) {
    const x0 = i * pw + 8, x1 = (i + 1) * pw - 8, top = (x) => ry(x) - 22, depth = H * .2;
    const P = [[x0, top(x0) - depth], [x1, top(x1) - depth + 8], [x1, top(x1)], [x0, top(x0)]];
    const main = i === n - 1;
    s += `<polygon points="${P.map((p) => p.map(f).join(",")).join(" ")}" fill="${main ? "rgba(31,157,110,.14)" : "none"}" stroke="${main ? "#0b5d4b" : "#86b39c"}" stroke-width="${main ? 2.4 : 1.2}" ${main ? "" : 'stroke-dasharray="6 4"'}/>`;
    s += `<text x="${f((x0 + x1) / 2)}" y="${f(top((x0 + x1) / 2) - depth / 2)}" text-anchor="middle" font-size="${main ? 14 : 11}" font-weight="600" fill="${main ? "#0b5d4b" : "#6c9c83"}" font-family="Fraunces,Georgia,serif">PLOT ${i + 4}</text>`;
    if (main) P.forEach(([x, y], j) => { s += `<circle cx="${f(x)}" cy="${f(y)}" r="5.5" fill="#fff" stroke="#0b5d4b" stroke-width="2"/><circle cx="${f(x)}" cy="${f(y)}" r="1.8" fill="#0b5d4b"/><text x="${f(x + (j === 1 || j === 2 ? 9 : -9))}" y="${f(y + (j < 2 ? -9 : 17))}" text-anchor="${j === 1 || j === 2 ? "start" : "end"}" font-size="10.5" font-weight="600" fill="#33574a" font-family="Inter,sans-serif">SC/LA ${4417 + b++}</text>`; });
  }
  // plots below the road
  for (let i = 0; i < n; i++) {
    const x0 = i * pw + pw * .3 + 8, x1 = x0 + pw - 16, top = (x) => ry(x) + 24;
    s += `<polygon points="${[[x0, top(x0)], [x1, top(x1)], [x1, top(x1) + H * .17], [x0, top(x0) + H * .17]].map((p) => p.map(f).join(",")).join(" ")}" fill="none" stroke="#86b39c" stroke-width="1.2" stroke-dasharray="6 4"/>`;
  }
  s += `<g transform="translate(${W - 46} 64)"><circle r="26" fill="#eef5ee" stroke="#86b39c"/><path d="M0 -20 L8 12 L0 6 L-8 12Z" fill="#0b5d4b"/><path d="M0 -20 L0 6 L-8 12Z" fill="#1f9d6e"/><text y="-28" text-anchor="middle" font-size="12" font-weight="700" fill="#0b5d4b" font-family="Inter,sans-serif">N</text></g>`;
  s += `<g transform="translate(20 ${H - 22})" font-family="Inter,sans-serif" font-size="10.5" fill="#33574a"><rect width="44" height="6" fill="#0b5d4b"/><rect x="44" width="44" height="6" fill="#fff" stroke="#0b5d4b"/><rect x="88" width="44" height="6" fill="#0b5d4b"/><text y="-5">0</text><text x="120" y="-5">300 m</text></g>`;
  return s;
}
