import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
root = sys.argv[1]
src = open(os.path.join(HERE, "icons.py")).read()
SCALES = re.search(r"SCALES='''(.*?)'''", src, re.S).group(1)
GAVEL = re.search(r"GAVEL='''(.*?)'''", src, re.S).group(1)
def page(land):
    t = dict(
      title="Land Law" if land else "Company Law",
      lede="Past questions and multiple-choice practice for Land Law, built from the class notes." if land else "Past questions and a quiz for Company Law under CAMA 2020, built from the class notes.",
      dye="#0d5a47" if land else "#24366e", light="#e3f3ea" if land else "#dfe6fb",
      a="#0b5d4b" if land else "#1c3458", a2="#1f9d6e" if land else "#2f5ea8",
      c1=("Past questions and answers", "Every paper from 2015/16 to 2025/26, broken into parts, with the law, the cases and how to answer.") if land else ("Past questions and answers", "Past questions broken into parts, with the law, the authorities, a visual and an answer outline."),
      c2=("MCQ practice", "Multiple-choice questions by topic, plus a case deep dive. Every answer explained in plain English.", "mcq/") if land else ("Company Law Quiz", "Multiple-choice questions by topic, with CAMA 2020 and UK Companies Act 2006 section drills.", "quiz/"),
      foot="Notes by Halleluyah Omole and Oyinkansola Oyawoye, with special thanks to them." if land else "Notes by Halleluyah Omole and Chris Agbata, with special thanks to them.",
      desc="Land Law past questions and answers and MCQ practice, built from the class notes." if land else "Company Law past questions and answers and a quiz under CAMA 2020, built from the class notes.",
      alt="A survey plan of plots, beacons, a road and contour lines" if land else "A share certificate with an engraved border and a company seal",
      bg=open(os.path.join(HERE, "bg_land.js" if land else "bg_co.js")).read(),
      pad="clamp(70px, 12vh, 130px)" if land else "clamp(150px, 20vh, 190px)",
      cardx="a.card { border-top: 3px solid var(--a2); }" if land else "a.card { border-color: #c9d3e4; box-shadow: inset 0 0 0 4px #fff, inset 0 0 0 5px #d8e0ee; } .panel { border: 1px solid #1c3458; outline: 1px solid #9fb3d4; outline-offset: -7px; }")
    def tile(icon, label, clean=False):
        return f'<svg class="ic" viewBox="0 0 100 100" role="img" aria-label="{label}"><rect width="100" height="100" fill="{t["dye"]}"/><circle cx="50" cy="50" r="46" fill="none" stroke="{t["light"]}" stroke-opacity=".28" stroke-width="1.5" stroke-dasharray="2 5"/>{icon}</svg>'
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
  :root {{ --a: {t['a']}; --a2: {t['a2']}; --dye: {t['dye']}; --light: {t['light']}; --ink: #1d2320; --ink2: #4d5852; --rule: #e3e1da; color-scheme: light; }}
  * {{ box-sizing: border-box; min-width: 0; }}
  html, body {{ min-height: 100%; }}
  body {{ margin: 0; font: 16px/1.55 Inter, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; color: var(--ink); overflow-x: clip; }}
  #bg {{ position: fixed; inset: 0; width: 100%; height: 100%; z-index: 0; display: block; }}
  main {{ position: relative; z-index: 1; max-width: 820px; margin: 0 auto; padding: {t['pad']} 16px 56px; }}
  .panel {{ background: rgba(255,255,255,.84); -webkit-backdrop-filter: blur(3px); backdrop-filter: blur(3px); border-radius: 18px; padding: clamp(22px, 4vw, 36px); box-shadow: 0 18px 50px rgba(20,30,40,.16); }}
  .kick {{ font-size: 13px; font-weight: 600; color: var(--a2); margin: 0 0 6px; }}
  h1 {{ font: 700 clamp(34px, 6vw, 48px)/1.05 Fraunces, Georgia, serif; margin: 0 0 12px; color: var(--a); }}
  .lede {{ color: var(--ink2); margin: 0 0 26px; max-width: 60ch; }}
  .grid {{ display: grid; gap: 16px; grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr)); }}
  a.card {{ position: relative; display: block; text-decoration: none; color: inherit; background: #fff; border: 1px solid var(--rule); border-radius: 14px; padding: 20px 20px 18px; transition: transform .15s; }}
  a.card:hover {{ transform: translateY(-2px); }}
  a.card:focus-visible {{ outline: 3px solid var(--a2); outline-offset: 2px; }}
  {t['cardx']}
  .ic {{ display: block; width: 96px; height: 96px; border-radius: 12px; margin: 0 0 14px; }}
  .hd {{ fill: none; stroke: var(--light); stroke-width: 2.6; stroke-linecap: round; stroke-linejoin: round; filter: url(#rough); }}
  .hd.clean {{ filter: none; stroke-width: 2.4; }}
  .card h2 {{ margin: 0 0 8px; font: 600 21px/1.2 Fraunces, Georgia, serif; color: var(--a); }}
  .card p {{ margin: 0 0 14px; color: var(--ink2); font-size: 15px; }}
  .go {{ font-weight: 600; color: var(--a2); font-size: 15px; }}
  footer {{ margin-top: 26px; padding-top: 14px; border-top: 1px solid var(--rule); color: var(--ink2); font-size: 14px; }}
  footer a {{ color: var(--a); }}
  @media (prefers-reduced-motion: no-preference) {{
    a.card:hover .hd:not(.clean) {{ animation: wob .5s ease-in-out; transform-origin: 50% 50%; }} @keyframes wob {{ 30% {{ transform: rotate(-4deg); }} 70% {{ transform: rotate(3deg); }} }}
    .seal {{ animation: sp 90s linear infinite; transform-origin: center; transform-box: fill-box; }} @keyframes sp {{ to {{ transform: rotate(360deg); }} }}
  }}
</style>
<script src="analytics.js"></script>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="rough"><feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="1.8"/></filter></svg>
<svg id="bg" role="img" aria-label="{t['alt']}"></svg>
<main>
  <div class="panel">
    <p class="kick">Jurism</p>
    <h1>{t['title']}</h1>
    <p class="lede">{t['lede']}</p>
    <div class="grid">
      <a class="card" href="pq/">{tile(SCALES, "The scales of justice")}<h2>{t['c1'][0]}</h2><p>{t['c1'][1]}</p><span class="go">Open &rarr;</span></a>
      <a class="card" href="{t['c2'][2]}">{tile(GAVEL, "A gavel")}<h2>{t['c2'][0]}</h2><p>{t['c2'][1]}</p><span class="go">Open &rarr;</span></a>
    </div>
    <footer>{t['foot']} Compiled by <a href="https://linkedin.com/in/isaacadebi" rel="noopener">Isaac Adebiyi</a>.</footer>
  </div>
</main>
<script>
{{
{t['bg']}
  const bg = document.getElementById("bg");
  let last = "";
  const draw = () => {{ const W = Math.round(bg.clientWidth), H = Math.round(bg.clientHeight); if (!W || !H || last === W + "x" + H) return; last = W + "x" + H; bg.setAttribute("viewBox", "0 0 " + W + " " + H); bg.innerHTML = drawBg(W, H); }};
  const ro = new ResizeObserver(draw); ro.observe(bg); draw();
}}
</script>
</body>
</html>
'''
BASE = "https://jurism.pages.dev"
def social(d, title, desc):
    return (f'<link rel="icon" type="image/png" href="../favicon.png"><link rel="apple-touch-icon" href="../apple-touch-icon.png">'
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="Jurism">'
            f'<meta property="og:title" content="{title} · Jurism"><meta property="og:description" content="{desc}">'
            f'<meta property="og:url" content="{BASE}/{d}/"><meta property="og:image" content="{BASE}/og-image.png">'
            f'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta property="og:image:alt" content="Jurism: learning through guided reasoning">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{BASE}/og-image.png">\n')
for land, d, title, desc in [(True, "land-law", "Land Law", "Land Law past questions and answers and MCQ practice, built from the class notes."),
                             (False, "company-law", "Company Law", "Company Law past questions and answers and a quiz under CAMA 2020, built from the class notes.")]:
    os.makedirs(f"{root}/{d}", exist_ok=True)
    h = page(land)
    i = h.index("</head>")
    open(f"{root}/{d}/index.html", "w").write(h[:i] + social(d, title, desc) + h[i:])
