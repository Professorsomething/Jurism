import sys
root=sys.argv[1]
JUSTICE='''<g class="hd">
<circle cx="61" cy="23" r="7"/>
<path d="M54.2 22.6 Q61 21 67.8 22.6"/><path d="M67.6 22.8 l5 3.2 M67.6 23.4 l3.6 5"/>
<path d="M61 30 L61 33.5"/>
<path d="M53 36 Q61 32.5 69 36 Q73 60 77 90 Q61 94 45 90 Q49 60 53 36Z"/>
<path d="M54 50 Q61 53.5 68 50"/>
<path d="M56 56 Q57 72 53 88 M61 55 Q62 72 61 91 M66 56 Q68 72 70 88"/>
<path d="M54 38.5 Q43 32 31 16"/>
<path d="M30 16.5 L30 11.5"/><path d="M14 15.5 Q30 10.5 46 15.5"/>
<path d="M15.5 15.6 L10.5 29 M15.5 15.6 L20.5 29"/><path d="M8.5 29 Q15.5 35 22.5 29Z"/>
<path d="M44.5 15.6 L39.5 29 M44.5 15.6 L49.5 29"/><path d="M37.5 29 Q44.5 35 51.5 29Z"/>
<path d="M68.5 38.5 Q75 46 77 54"/>
<circle cx="77" cy="50.5" r="1.6"/><path d="M71.5 55 L83 54.2"/>
<path d="M75.8 56 L77.2 89.5 L79.2 88 L78.4 56"/>
</g>'''
GAVEL='''<g class="hd">
<g transform="rotate(-40 52 40)">
<rect x="35" y="22" width="36" height="18" rx="3.5"/>
<path d="M41 22 L41 40 M65 22 L65 40"/>
<path d="M33 25 L33 37 M73 25 L73 37"/>
<path d="M51 40 L51 82 M55 40 L55 82"/>
<path d="M51 82 Q53 85 55 82"/>
</g>
<path d="M30 80 L86 80 L86 89 Q58 93 30 89Z"/>
<path d="M34 80 Q58 74 82 80"/>
<path d="M18 30 l6 4 M14 40 l7 1 M22 22 l3 6"/>
</g>'''
def page(subj):
    land = subj=="land"
    t = dict(
      title="Land Law" if land else "Company Law",
      lede="Past questions and multiple-choice practice for Land Law, built from the class notes." if land else "Past questions and a quiz for Company Law under CAMA 2020, built from the class notes.",
      dye="#0d5a47" if land else "#24366e", light="#e3f3ea" if land else "#dfe6fb",
      a="#0b5d4b" if land else "#1c3458", a2="#1f9d6e" if land else "#2f5ea8",
      paper="#f8f6f1" if land else "#f5f6fa",
      c1=("Past questions and answers", "Every paper from 2015/16 to 2025/26, broken into parts, with the law, the cases and how to answer.") if land else ("Past questions and answers","Past questions broken into parts, with the law, the authorities, a visual and an answer outline."),
      c2=("MCQ practice","Multiple-choice questions by topic, plus a case deep dive. Every answer explained in plain English.","mcq/") if land else ("Company Law Quiz","Multiple-choice questions by topic, with CAMA 2020 and UK Companies Act 2006 section drills.","quiz/"),
      foot="Notes by Halleluyah Omole and Oyinkansola Oyawoye, with special thanks to them." if land else "Notes by Halleluyah Omole and Chris Agbata, with special thanks to them.",
      desc="Land Law past questions and answers and MCQ practice, built from the class notes." if land else "Company Law past questions and answers and a quiz under CAMA 2020, built from the class notes.")
    def tile(icon,label):
        return f'''<svg class="ic" viewBox="0 0 100 100" role="img" aria-label="{label}"><rect width="100" height="100" fill="{t['dye']}"/><circle cx="50" cy="50" r="46" fill="none" stroke="{t['light']}" stroke-opacity=".28" stroke-width="1.5" stroke-dasharray="2 5"/>{icon}</svg>'''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
  :root {{ --a: {t['a']}; --a2: {t['a2']}; --dye: {t['dye']}; --light: {t['light']}; --paper: {t['paper']}; --ink: #1d2320; --ink2: #4d5852; --rule: #e3e1da; color-scheme: light; }}
  * {{ box-sizing: border-box; min-width: 0; }}
  body {{ margin: 0; font: 16px/1.55 Inter, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; color: var(--ink); background: var(--paper); overflow-x: clip; }}
  .band {{ display: block; width: 100%; height: clamp(130px, 22vw, 220px); background: var(--dye); }}
  main {{ max-width: 820px; margin: 0 auto; padding: 36px 20px 40px; }}
  .kick {{ font-size: 13px; font-weight: 600; color: var(--a2); margin: 0 0 6px; }}
  h1 {{ font: 700 clamp(34px, 6vw, 48px)/1.05 Fraunces, Georgia, serif; margin: 0 0 12px; color: var(--a); }}
  .lede {{ color: var(--ink2); margin: 0 0 28px; max-width: 60ch; }}
  .grid {{ display: grid; gap: 16px; grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr)); }}
  a.card {{ position: relative; display: block; text-decoration: none; color: inherit; background: #fff; border: 1px solid var(--rule); border-radius: 14px; padding: 22px 22px 20px; overflow: hidden; transition: transform .15s, box-shadow .15s; }}
  a.card:hover {{ transform: translateY(-2px); box-shadow: 0 10px 26px rgba(0,0,0,.09); }}
  a.card:focus-visible {{ outline: 3px solid var(--a2); outline-offset: 2px; }}
  .ic {{ display: block; width: 104px; height: 104px; border-radius: 12px; margin: 0 0 16px; }}
  .hd {{ fill: none; stroke: var(--light); stroke-width: 2.6; stroke-linecap: round; stroke-linejoin: round; filter: url(#rough); }}
  .card h2 {{ margin: 0 0 8px; font: 600 21px/1.2 Fraunces, Georgia, serif; color: var(--a); }}
  .card p {{ margin: 0 0 14px; color: var(--ink2); font-size: 15px; }}
  .go {{ font-weight: 600; color: var(--a2); font-size: 15px; }}
  footer {{ margin-top: 36px; padding-top: 16px; border-top: 1px solid var(--rule); color: var(--ink2); font-size: 14px; }}
  footer a {{ color: var(--a); }}
  @media (prefers-reduced-motion: no-preference) {{ a.card:hover .hd {{ animation: wob .5s ease-in-out; transform-origin: 50% 50%; }} @keyframes wob {{ 30% {{ transform: rotate(-4deg); }} 70% {{ transform: rotate(3deg); }} }} }}
</style>
<script src="analytics.js"></script>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="rough"><feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="1.8"/></filter></svg>
<svg class="band" id="band" viewBox="0 0 1000 200" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Adire textile pattern"></svg>
<main>
  <p class="kick">Jurism</p>
  <h1>{t['title']}</h1>
  <p class="lede">{t['lede']}</p>
  <div class="grid">
    <a class="card" href="pq/">{tile(JUSTICE,"Lady Justice")}<h2>{t['c1'][0]}</h2><p>{t['c1'][1]}</p><span class="go">Open &rarr;</span></a>
    <a class="card" href="{t['c2'][2]}">{tile(GAVEL,"A gavel")}<h2>{t['c2'][0]}</h2><p>{t['c2'][1]}</p><span class="go">Open &rarr;</span></a>
  </div>
  <footer>{t['foot']} Compiled by <a href="https://linkedin.com/in/isaacadebi" rel="noopener">Isaac Adebiyi</a>.</footer>
</main>
<script>
{{
  const DYE = "{t['dye']}", LIGHT = "{t['light']}", Z = 50, W = 1000, H = 200;
  const shade = (h) => {{ const n = parseInt(h.slice(1), 16), f = (v) => Math.round(v * .82).toString(16).padStart(2, "0"); return "#" + f(n >> 16) + f((n >> 8) & 255) + f(n & 255); }};
  const L = (d, w) => '<path d="' + d + '" fill="none" stroke="' + LIGHT + '" stroke-width="' + (w || 2.2) + '" stroke-linecap="round"/>';
  function motif(type, x, y, bg) {{
    const c = x + Z / 2, m = y + Z / 2;
    let s = '<rect x="' + x + '" y="' + y + '" width="' + Z + '" height="' + Z + '" fill="' + bg + '"/>';
    if (type === 0) for (let r = Z * .42; r > 3; r -= Z * .1) s += '<circle cx="' + c + '" cy="' + m + '" r="' + r.toFixed(1) + '" fill="none" stroke="' + LIGHT + '" stroke-width="2"/>';
    if (type === 1) {{ let d = ""; for (let i = 0; i < 120; i++) {{ const t = i / 120 * Math.PI * 6, r = i / 120 * Z * .42; d += (i ? "L" : "M") + (c + Math.cos(t) * r).toFixed(1) + "," + (m + Math.sin(t) * r).toFixed(1); }} s += L(d); }}
    if (type === 2) for (let i = 1; i < 6; i++) s += L("M" + (x + 6) + " " + (y + i * Z / 6) + " Q " + c + " " + (y + i * Z / 6 - 6) + " " + (x + Z - 6) + " " + (y + i * Z / 6));
    if (type === 3) {{ s += L("M" + c + " " + (y + 6) + " L" + c + " " + (y + Z - 6)); for (let i = 0; i < 4; i++) {{ const yy = y + 14 + i * (Z - 24) / 3; s += L("M" + c + " " + (yy + 8) + " Q " + (c - 14) + " " + yy + " " + (c - 18) + " " + (yy - 8)) + L("M" + c + " " + (yy + 8) + " Q " + (c + 14) + " " + yy + " " + (c + 18) + " " + (yy - 8)); }} }}
    if (type === 4) for (let i = 0; i < 5; i++) for (let j = 0; j < 5; j++) s += '<circle cx="' + (x + 8 + i * (Z - 16) / 4) + '" cy="' + (y + 8 + j * (Z - 16) / 4) + '" r="' + ((i + j) % 2 ? 2.2 : 3.6) + '" fill="' + LIGHT + '"/>';
    if (type === 5) {{ for (let i = 0; i < 8; i++) {{ const t = i / 8 * Math.PI * 2; s += L("M" + c + " " + m + " L" + (c + Math.cos(t) * Z * .42).toFixed(1) + " " + (m + Math.sin(t) * Z * .42).toFixed(1), 2); }} s += '<circle cx="' + c + '" cy="' + m + '" r="' + (Z * .14) + '" fill="' + LIGHT + '"/>'; }}
    if (type === 6) for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) {{ const xx = x + Z / 6 + i * Z / 3, yy = y + Z / 6 + j * Z / 3; s += L("M" + (xx - 6) + " " + yy + " L" + (xx + 6) + " " + yy + " M" + xx + " " + (yy - 6) + " L" + xx + " " + (yy + 6), 2); }}
    return s;
  }}
  let s = "", k = 0;
  for (let j = 0; j < H / Z; j++) for (let i = 0; i < W / Z; i++) s += motif((i * 3 + j * 5 + (k++ % 2)) % 7, i * Z, j * Z, (i + j) % 2 ? DYE : shade(DYE));
  for (let i = 0; i <= W / Z; i++) s += '<line x1="' + i * Z + '" y1="0" x2="' + i * Z + '" y2="' + H + '" stroke="' + LIGHT + '" stroke-opacity=".25"/>';
  for (let j = 0; j <= H / Z; j++) s += '<line x1="0" y1="' + j * Z + '" x2="' + W + '" y2="' + j * Z + '" stroke="' + LIGHT + '" stroke-opacity=".25"/>';
  document.getElementById("band").innerHTML = s;
}}
</script>
</body>
</html>
'''
for subj,d in [("land","land-law"),("co","company-law")]:
    open(f"{root}/{d}/index.html","w").write(page(subj))
