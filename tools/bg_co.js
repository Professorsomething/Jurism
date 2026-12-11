function drawBg(W, H) {
  const f = (n) => n.toFixed(1);
  let s = `<rect width="${W}" height="${H}" fill="#eef2f8"/>`;
  const rose = (cx, cy, R, r, d, n, sy, op, sw) => { let p = ""; for (let i = 0; i <= 1440; i++) { const t = i / 1440 * Math.PI * 2 * n, x = (R - r) * Math.cos(t) + d * Math.cos((R - r) / r * t), y = (R - r) * Math.sin(t) - d * Math.sin((R - r) / r * t); p += (i ? "L" : "M") + f(cx + x) + "," + f(cy + y * sy); } return `<path d="${p}" fill="none" stroke="#2f5ea8" stroke-width="${sw}" opacity="${op}"/>`; };
  // big watermark rosette
  const m = Math.min(W, H);
  s += rose(W / 2, H * .55, m * .52, m * .19, m * .3, 29, 1, .16, .8);
  // wave bands on all four sides
  const B = 30;
  for (let k = 0; k < 12; k++) {
    let a = "", b = "", l = "", r = "";
    for (let x = 0; x <= W; x += 5) { a += (x ? "L" : "M") + x + "," + f(B / 2 + 8 * Math.sin(x / 18 + k * .5)); b += (x ? "L" : "M") + x + "," + f(H - B / 2 + 8 * Math.sin(x / 18 - k * .5)); }
    for (let y = 0; y <= H; y += 5) { l += (y ? "L" : "M") + f(B / 2 + 8 * Math.sin(y / 18 + k * .5)) + "," + y; r += (y ? "L" : "M") + f(W - B / 2 + 8 * Math.sin(y / 18 - k * .5)) + "," + y; }
    [a, b, l, r].forEach((d) => s += `<path d="${d}" stroke="#2f5ea8" stroke-width=".7" fill="none" opacity=".5"/>`);
  }
  s += `<rect x="${B + 8}" y="${B + 8}" width="${W - 2 * B - 16}" height="${H - 2 * B - 16}" fill="none" stroke="#1c3458" stroke-width="1.6"/><rect x="${B + 14}" y="${B + 14}" width="${W - 2 * B - 28}" height="${H - 2 * B - 28}" fill="none" stroke="#9fb3d4" stroke-width=".8"/>`;
  // corner rosettes
  [[B + 14, B + 14], [W - B - 14, B + 14], [B + 14, H - B - 14], [W - B - 14, H - B - 14]].forEach(([x, y]) => s += `<circle cx="${x}" cy="${y}" r="16" fill="#eef2f8"/>` + rose(x, y, 16, 6, 10, 6, 1, .9, .6));
  // serial number, wording, signatures
  const sm = W < 600;
  s += `<text x="${B + 34}" y="${B + 48}" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="${sm ? 15 : 20}" fill="#1c3458">No. 0001</text><text x="${B + 34}" y="${B + 66}" font-family="Inter,sans-serif" font-size="11" fill="#4a5a75">Ordinary shares</text>`;
  s += `<text x="${W / 2}" y="${H - B - 30}" text-anchor="middle" font-family="Inter,sans-serif" font-size="${sm ? 9.5 : 11.5}" letter-spacing="1.5" fill="#4a5a75">${sm ? "CAMA 2020" : "INCORPORATED UNDER THE COMPANIES AND ALLIED MATTERS ACT 2020"}</text>`;
  if (!sm) {
    const sy = H - B - 74;
    s += `<path d="M${B + 50} ${sy} c12 -18 22 4 34 -9 s16 9 28 -4 s12 7 26 -2" fill="none" stroke="#1c3458" stroke-width="1.4"/><line x1="${B + 40}" y1="${sy + 8}" x2="${B + 190}" y2="${sy + 8}" stroke="#1c3458"/><text x="${B + 115}" y="${sy + 24}" text-anchor="middle" font-family="Inter,sans-serif" font-size="11" fill="#4a5a75">Director</text>`;
    s += `<path d="M${W - B - 180} ${sy} c10 -14 22 6 32 -7 s12 3 28 -7" fill="none" stroke="#1c3458" stroke-width="1.4"/><line x1="${W - B - 190}" y1="${sy + 8}" x2="${W - B - 40}" y2="${sy + 8}" stroke="#1c3458"/><text x="${W - B - 115}" y="${sy + 24}" text-anchor="middle" font-family="Inter,sans-serif" font-size="11" fill="#4a5a75">Secretary</text>`;
  }
  // seal, top right
  const R = sm ? 40 : 60, sx = W - B - 24 - R, sy2 = B + 24 + R;
  let g = `<g class="seal"><circle cx="${sx}" cy="${sy2}" r="${R}" fill="#c33d3d"/>`;
  for (let i = 0; i < 48; i++) { const t = i / 48 * Math.PI * 2; g += `<circle cx="${f(sx + Math.cos(t) * R)}" cy="${f(sy2 + Math.sin(t) * R)}" r="${R * .08}" fill="#c33d3d"/>`; }
  g += `<circle cx="${sx}" cy="${sy2}" r="${R * .8}" fill="none" stroke="#f5c9c4" stroke-width="1.2"/><circle cx="${sx}" cy="${sy2}" r="${R * .53}" fill="none" stroke="#f5c9c4"/>`;
  g += `<path id="arc" d="M ${sx - R * .66} ${sy2} a ${R * .66} ${R * .66} 0 1 1 ${R * 1.32} 0 a ${R * .66} ${R * .66} 0 1 1 ${-R * 1.32} 0" fill="none"/><text font-family="Inter,sans-serif" font-size="${R * .155}" font-weight="600" letter-spacing="1.5" fill="#fde8e5"><textPath href="#arc">COMMON SEAL · JURISM PLC · RC 2020 ·</textPath></text></g>`;
  s += g + `<text x="${sx}" y="${sy2 + R * .1}" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="${R * .27}" fill="#fde8e5">CAMA</text>`;
  return s;
}
