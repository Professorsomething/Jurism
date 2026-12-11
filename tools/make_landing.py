import sys, os
HERE=os.path.dirname(os.path.abspath(__file__))
root=sys.argv[1]
JUSTICE='''<g class="hd clean">
<circle cx="50" cy="15" r="3.2"/>
<path d="M50 18.5 L50 80"/>
<path d="M36 88 Q50 80 64 88 Z"/><path d="M42 82.5 L58 82.5"/>
<path d="M17 29 Q33 22.5 50 26 Q67 22.5 83 29"/>
<path d="M45 32 Q50 35 55 32"/>
<path d="M18 29.5 L9 54 M18 29.5 L27 54"/><path d="M5.5 54 Q18 64 30.5 54 Z"/>
<path d="M82 29.5 L73 54 M82 29.5 L91 54"/><path d="M69.5 54 Q82 64 94.5 54 Z"/>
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
      alt="A survey plan of a plot with beacons, bearings and contour lines" if land else "A share certificate with an engraved border and a company seal",
      herobg="#f3f7f2" if land else "#eef2f8",
      cardcss="a.card { border-top: 3px solid var(--a2); }" if land else "a.card { border-color: #c9d3e4; box-shadow: inset 0 0 0 4px #fff, inset 0 0 0 5px #d8e0ee; }",
      hero=open(HERE+"/hero_land.js").read() if land else open(HERE+"/hero_co.js").read(),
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
  .heroWrap {{ background: {t['herobg']}; border-bottom: 1px solid var(--rule); }}
  .band {{ display: block; width: 100%; max-width: 960px; margin: 0 auto; aspect-ratio: 800 / 250; height: auto; }}
  {t['cardcss']}
  @media (prefers-reduced-motion: no-preference) {{ .seal {{ animation: sp 90s linear infinite; transform-origin: center; transform-box: fill-box; }} @keyframes sp {{ to {{ transform: rotate(360deg); }} }} }}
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
  .hd.clean {{ filter: none; stroke-width: 2.4; }}
  .card h2 {{ margin: 0 0 8px; font: 600 21px/1.2 Fraunces, Georgia, serif; color: var(--a); }}
  .card p {{ margin: 0 0 14px; color: var(--ink2); font-size: 15px; }}
  .go {{ font-weight: 600; color: var(--a2); font-size: 15px; }}
  footer {{ margin-top: 36px; padding-top: 16px; border-top: 1px solid var(--rule); color: var(--ink2); font-size: 14px; }}
  footer a {{ color: var(--a); }}
  @media (prefers-reduced-motion: no-preference) {{ a.card:hover .hd:not(.clean) {{ animation: wob .5s ease-in-out; transform-origin: 50% 50%; }} @keyframes wob {{ 30% {{ transform: rotate(-4deg); }} 70% {{ transform: rotate(3deg); }} }} }}
</style>
<script src="analytics.js"></script>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="rough"><feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="1.8"/></filter></svg>
<div class="heroWrap"><svg class="band" id="band" viewBox="0 0 800 250" preserveAspectRatio="xMidYMid meet" role="img" aria-label="{t['alt']}"></svg></div>
<main>
  <p class="kick">Jurism</p>
  <h1>{t['title']}</h1>
  <p class="lede">{t['lede']}</p>
  <div class="grid">
    <a class="card" href="pq/">{tile(JUSTICE,"The scales of justice")}<h2>{t['c1'][0]}</h2><p>{t['c1'][1]}</p><span class="go">Open &rarr;</span></a>
    <a class="card" href="{t['c2'][2]}">{tile(GAVEL,"A gavel")}<h2>{t['c2'][0]}</h2><p>{t['c2'][1]}</p><span class="go">Open &rarr;</span></a>
  </div>
  <footer>{t['foot']} Compiled by <a href="https://linkedin.com/in/isaacadebi" rel="noopener">Isaac Adebiyi</a>.</footer>
</main>
<script>
{{
{t['hero']}}}
</script>
</body>
</html>
'''
for subj,d in [("land","land-law"),("co","company-law")]:
    open(f"{root}/{d}/index.html","w").write(page(subj))
