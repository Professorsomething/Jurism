# Jurism

Study tools for law students, served with GitHub Pages. Each subject lives in its own folder and is not linked from the others.

| Subject | Folder | Apps |
|---|---|---|
| Land Law | `land-law/` | `pq/` past questions and answers, `mcq/` MCQ practice |
| Company Law | `company-law/` | `pq/` past questions and answers, `quiz/` Company Law Quiz |

## Analytics

Each subject has its own `analytics.js`. Set `GC_CODE` there to a GoatCounter site code to switch counting on. It counts page views plus three events in the quiz apps: `quiz-start/<topic>`, `quiz-retry/<topic>` and `quiz-finish/<score band>`. GoatCounter sets no cookies and stores no personal data.

## Updating an app

The apps are exported from claude.ai artifacts. To update one, replace its `index.html` with the new export, then add back the line `<script src="../analytics.js"></script>` before `</head>` and, in the quiz apps, the two `window.jurismEvent(...)` lines in `start()` and `results()`.

## Landing pages

`tools/make_landing.py` writes both subject landing pages (survey-plan and share-certificate art from tools/hero_*.js, scales and hand-drawn gavel icons). Run `python3 tools/make_landing.py .` from the repo root after editing it.
