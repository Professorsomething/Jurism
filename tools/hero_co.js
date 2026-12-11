const W = 800, H = 250;
function guilloche(cx, cy, R, r, d, n, col, op) {
  let p = "";
  for (let i = 0; i <= 1440; i++) {
    const t = i / 1440 * Math.PI * 2 * n;
    const x = (R - r) * Math.cos(t) + d * Math.cos((R - r) / r * t), y = (R - r) * Math.sin(t) - d * Math.sin((R - r) / r * t);
    p += (i ? "L" : "M") + (cx + x).toFixed(1) + "," + (cy + y * .55).toFixed(1);
  }
  return `<path d="${p}" fill="none" stroke="${col}" stroke-width=".6" opacity="${op}"/>`;
}
function certificate() {
  let s = `<rect width="${W}" height="${H}" fill="#eef2f8"/>`;
  // wave bands top and bottom
  for (let k = 0; k < 14; k++) {
    let a = "", b = "";
    for (let x = 0; x <= W; x += 4) {
      a += (x ? "L" : "M") + x + "," + (14 + 8 * Math.sin(x / 18 + k * .45)).toFixed(1);
      b += (x ? "L" : "M") + x + "," + (H - 14 + 8 * Math.sin(x / 18 - k * .45)).toFixed(1);
    }
    s += `<path d="${a}" stroke="#2f5ea8" stroke-width=".7" fill="none" opacity=".55"/><path d="${b}" stroke="#2f5ea8" stroke-width=".7" fill="none" opacity=".55"/>`;
  }
  s += `<rect x="18" y="34" width="${W - 36}" height="${H - 68}" fill="#fbfcfe" stroke="#1c3458" stroke-width="1.6"/><rect x="24" y="40" width="${W - 48}" height="${H - 80}" fill="none" stroke="#9fb3d4" stroke-width=".8"/>`;
  // rosettes
  s += guilloche(120, 125, 80, 29, 48, 29, "#2f5ea8", .55);
  s += `<text x="120" y="121" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="20" fill="#1c3458">No. 0001</text><text x="120" y="140" text-anchor="middle" font-family="Inter" font-size="10" fill="#1c3458">Ordinary shares</text>`;
  // certificate wording
  s += `<text x="400" y="78" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="23" fill="#1c3458" letter-spacing="1">SHARE CERTIFICATE</text>`;
  s += `<text x="400" y="100" text-anchor="middle" font-family="Inter" font-size="11.5" fill="#4a5a75">Incorporated under the Companies and Allied Matters Act 2020</text>`;
  s += `<line x1="270" y1="132" x2="530" y2="132" stroke="#9fb3d4"/><text x="400" y="126" text-anchor="middle" font-family="Fraunces,serif" font-style="italic" font-size="15" fill="#1c3458">This is to certify that the holder is a member</text>`;
  s += `<line x1="290" y1="178" x2="400" y2="178" stroke="#1c3458"/><text x="345" y="192" text-anchor="middle" font-family="Inter" font-size="9.5" fill="#4a5a75">Director</text>`;
  s += `<line x1="420" y1="178" x2="530" y2="178" stroke="#1c3458"/><text x="475" y="192" text-anchor="middle" font-family="Inter" font-size="9.5" fill="#4a5a75">Secretary</text>`;
  s += `<path d="M300 172 c10 -16 18 4 28 -8 s14 8 24 -4 s10 6 22 -2" fill="none" stroke="#1c3458" stroke-width="1.3"/><path d="M432 172 c8 -12 20 6 30 -6 s10 2 26 -6" fill="none" stroke="#1c3458" stroke-width="1.3"/>`;
  // seal
  const sx = 676, sy = 128;
  let seal = `<g class="seal"><circle cx="${sx}" cy="${sy}" r="62" fill="#c33d3d"/>`;
  for (let i = 0; i < 48; i++) { const t = i / 48 * Math.PI * 2; seal += `<circle cx="${(sx + Math.cos(t) * 62).toFixed(1)}" cy="${(sy + Math.sin(t) * 62).toFixed(1)}" r="5" fill="#c33d3d"/>`; }
  seal += `<circle cx="${sx}" cy="${sy}" r="50" fill="none" stroke="#f5c9c4" stroke-width="1.2"/><circle cx="${sx}" cy="${sy}" r="33" fill="none" stroke="#f5c9c4" stroke-width="1"/>`;
  seal += `<path id="arc" d="M ${sx - 41} ${sy} a 41 41 0 1 1 82 0 a 41 41 0 1 1 -82 0" fill="none"/><text font-family="Inter" font-size="9.5" font-weight="600" letter-spacing="1.6" fill="#fde8e5"><textPath href="#arc">COMMON SEAL · JURISM PLC · RC 2020 ·</textPath></text></g>`;
  s += seal + `<text x="${sx}" y="${sy + 6}" text-anchor="middle" font-family="Fraunces,serif" font-weight="700" font-size="17" fill="#fde8e5">CAMA</text>`;
  return s;
}

document.getElementById("band").innerHTML = certificate();
