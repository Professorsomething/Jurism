# Jurism

Study tools for law students, served with GitHub Pages. Each subject lives in its own folder and is not linked from the others.

| Subject | Folder | Apps |
|---|---|---|
| Land Law | `land-law/` | `pq/` past questions and answers, `mcq/` MCQ practice |
| Company Law | `company-law/` | `pq/` past questions and answers, `quiz/` Company Law Quiz |

## Analytics

Each subject has its own `analytics.js`. Set `GC_CODE` there to a GoatCounter site code to switch counting on. It counts page views plus three events in the quiz apps: `quiz-start/<topic>`, `quiz-retry/<topic>` and `quiz-finish/<score band>`. GoatCounter sets no cookies and stores no personal data.

## Updating an app

The apps are exported from claude.ai artifacts. To update one, replace its `index.html` with the new export, then add back the line `<script src="../analytics.js"></script>` before `</head>` and, in the quiz apps, the two `window.jurismEvent(...)` lines in `start()` and `results()`. Also copy back the icon and link-preview tags (`favicon.png`, `og:*`, `twitter:*`) from the old file's `<head>`.

## Landing pages

`tools/make_landing.py` writes both subject landing pages: a full-screen backdrop (survey plan from `tools/bg_land.js`, share certificate from `tools/bg_co.js`) with the options on top, and the scales and gavel icons from `tools/icons.py`. Run `python3 tools/make_landing.py .` from the repo root.

## Icon and link previews

`favicon.png` and `apple-touch-icon.png` (the B coin from the Jurism logo) and `og-image.png` (the full logo, 1200x630) sit at the root. Every page links them; `og:image` points at https://jurism.pages.dev so previews work wherever the link is shared.
