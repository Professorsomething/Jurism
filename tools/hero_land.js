const W = 800, H = 250;
function survey() {
  let s = `<rect width="${W}" height="${H}" fill="#f3f7f2"/>`;
  // grid
  for (let x = 0; x <= W; x += 40) s += `<line x1="${x}" y1="0" x2="${x}" y2="${H}" stroke="#dfe9e1" stroke-width="1"/>`;
  for (let y = 0; y <= H; y += 40) s += `<line x1="0" y1="${y}" x2="${W}" y2="${y}" stroke="#dfe9e1" stroke-width="1"/>`;
  // contours around a hill
  for (let k = 1; k <= 9; k++) {
    const r = 26 * k, pts = [];
    for (let i = 0; i <= 64; i++) {
      const t = i / 64 * Math.PI * 2, w = 1 + 0.12 * Math.sin(3 * t + k * .7) + 0.07 * Math.cos(5 * t - k);
      pts.push([(150 + Math.cos(t) * r * 1.5 * w).toFixed(1), (70 + Math.sin(t) * r * .8 * w).toFixed(1)]);
    }
    s += `<path d="M${pts.map(p => p.join(",")).join("L")}Z" fill="none" stroke="${k % 5 === 0 ? "#8fbfa6" : "#bcd9c8"}" stroke-width="${k % 5 === 0 ? 1.6 : 1}"/>`;
    if (k % 5 === 0) s += `<text x="${150 + r * 1.5 + 6}" y="74" font-size="10" fill="#6c9c83" font-family="Inter">${40 + k * 2} m</text>`;
  }
  // road
  s += `<path d="M0 214 C 200 196, 420 232, 800 198" stroke="#e8dfc9" stroke-width="16" fill="none"/><path d="M0 214 C 200 196, 420 232, 800 198" stroke="#c9b98f" stroke-width="1" stroke-dasharray="8 7" fill="none"/>`;
  s += `<text x="560" y="236" font-size="10.5" fill="#8a7b55" font-family="Inter" font-style="italic">Access road (15 m)</text>`;
  // plot polygon
  const P = [[430, 52], [640, 38], [668, 168], [452, 182]];
  s += `<polygon points="${P.map(p => p.join(",")).join(" ")}" fill="#1f9d6e" fill-opacity=".10" stroke="#0b5d4b" stroke-width="2.2"/>`;
  // neighbours
  s += `<polyline points="430,52 380,40 360,170 452,182" fill="none" stroke="#7fae96" stroke-width="1.2" stroke-dasharray="5 4"/><polyline points="640,38 760,30 780,160 668,168" fill="none" stroke="#7fae96" stroke-width="1.2" stroke-dasharray="5 4"/>`;
  // bearings
  const L = [["86°10'", "210.4 m", 535, 36, -4], ["78°03'", "132.9 m", 670, 104, 78], ["266°13'", "216.8 m", 560, 194, -4], ["260°56'", "130.9 m", 422, 118, -82]];
  L.forEach(([b, d, x, y, r]) => s += `<text x="${x}" y="${y}" transform="rotate(${r} ${x} ${y})" text-anchor="middle" font-size="10.5" fill="#0b5d4b" font-family="Inter">${b}  ${d}</text>`);
  // beacons
  ["SC/LA 4417", "SC/LA 4418", "SC/LA 4419", "SC/LA 4420"].forEach((n, i) => {
    const [x, y] = P[i];
    s += `<circle cx="${x}" cy="${y}" r="5.5" fill="#fff" stroke="#0b5d4b" stroke-width="2"/><circle cx="${x}" cy="${y}" r="1.8" fill="#0b5d4b"/>`;
    s += `<text x="${x + (i % 3 ? 10 : -10)}" y="${y + (i < 2 ? -9 : 18)}" text-anchor="${i % 3 ? "start" : "end"}" font-size="10" font-weight="600" fill="#33574a" font-family="Inter">${n}</text>`;
  });
  s += `<text x="549" y="112" text-anchor="middle" font-size="13" font-weight="600" fill="#0b5d4b" font-family="Fraunces,serif">PLOT 7</text><text x="549" y="128" text-anchor="middle" font-size="10.5" fill="#3f6f5d" font-family="Inter">Area: 2.813 ha</text>`;
  // north arrow + scale
  s += `<g transform="translate(748 64)"><path d="M0 -30 L10 12 L0 4 L-10 12Z" fill="#0b5d4b"/><path d="M0 -30 L0 4 L-10 12Z" fill="#1f9d6e"/><text y="28" text-anchor="middle" font-size="12" font-weight="700" fill="#0b5d4b" font-family="Inter">N</text></g>`;
  s += `<g transform="translate(24 236)" font-family="Inter" font-size="9.5" fill="#33574a"><rect width="40" height="5" fill="#0b5d4b"/><rect x="40" width="40" height="5" fill="#fff" stroke="#0b5d4b"/><rect x="80" width="40" height="5" fill="#0b5d4b"/><text y="-4">0</text><text x="112" y="-4">300 m</text></g>`;
  return s;
}

document.getElementById("band").innerHTML = survey();
