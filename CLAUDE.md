# CLAUDE.md

Notes and plans for HBQRP's 2027 build of Bob Kopski's *Hobby Spectrum Analyzer* (Electronics Now, Sept–Nov 1996),
kept as Markdown and served as a GitHub Pages site by `index.html`. The user is new to electronics: explain plainly.

## Required: log every interaction

**Every interaction with Claude in this folder must be appended to `claude-log.md`**, now and in the future.
Append an entry at the **bottom** in this format:

```markdown
## YYYY-MM-DD — <short title>

### Prompt
> the user's prompt, verbatim (quote every line)

### Response
- concise summary of what Claude answered or did
- files created / changed
```

- One `##` per entry (the site shows each `##` as a section, newest first, and each `###` as a card).
  Optional extra cards: `### Key findings`, `### Open items`.
- Log in the same turn, before finishing. Never rewrite or delete earlier entries.

## Site layout

| File | Purpose |
|------|---------|
| `index.html` | The site. Loads the Markdown files with `fetch()` and renders them with marked.js (CDN). Docs are listed in `DOCS` near the top of the script: no `menu` → a tab in the top bar; `menu: '<group>'` → listed under that heading in the ☰ menu. The home page (`HOME_ID`) is `README.md`. |
| `bookmarks.md` | One Markdown table: `Title \| URL \| Category \| Tags \| Added \| Notes`. Tags comma-separated, Added `YYYY-MM-DD`. Keep it a single table. |
| `concepts.md` | `##` = topic or board, `###` = one concept. Every card ends with a **Learn more:** line citing *AoE3* / *LAoE* chapters, *Lessons in Electric Circuits* (LIEC, https://www.ibiblio.org/kuphaldt/electricCircuits/, linked to the exact chapter or `#xtocid…` section), the side quest that practises it, and the Kopski article/figure. |
| `concepts-quiz.md` | Quiz under the Concepts tab (`#concepts/quiz`), ported from the `os` site. `##` = section, `###` = question; options `- [ ]` wrong / `- [x]` right (several `[x]` = select all); `- [=] text` = an accepted typed answer. Every question's first line is `Added: <ISO 8601 date-time with offset>`; **add one, set to the current time, when writing a new question**, and never change it. Text after the options is the explanation: link back to the concept (`concepts.md#<card-slug>`) and the side quest. Graded in the browser; answers in `localStorage` `quiz:concepts`, history in `quiz-history:concepts`. Random quizzes: `#concepts/quiz/r/<code>`; one question: `#concepts/quiz/q/<section slug>--<question slug>`. Renaming a `##` or `###` heading changes the question's id and drops saved answers, so avoid it. |
| `bibliography.md` | Bibliography (☰ menu, "Reference"). `##` sections with bullet lists (no `###`). Add any new source cited in Concepts or a side quest. |
| `claude-log.md` | Claude's interaction log (above). |
| `log.md` | Log written by people, not agents. **Claude must never add or edit entries here.** |
| `beginner_side_quest_N/README.md` | Side quests, in the ☰ menu. Titles for the menu are in `QUEST_TITLES` in `index.html`; the count is `QUESTS` in `sw.js`. "Done" ticks are saved in `localStorage` key `quests:done`. |
| `sw.js`, `manifest.webmanifest`, `icons/` | PWA: installable and works offline. `sw.js` is network first and caches every GET; its `PRECACHE` list holds every doc, so **add new `.md` files there too**. |
| `.github/workflows/pages.yml` | Deploys to GitHub Pages on every push to `main`. Writes `version.json` (`sha`, commit `date`, `built`), which the header shows and the page polls to offer a **Reload** popup; stamps the commit into `sw.js` (`__BUILD__`) so installed copies refresh. Leaves out `*.pdf` (the site links to World Radio History's copies), and `*.csv` and `NOTES_*.md`, which hold club members' email addresses: **never publish those on the site**. |
| `.nojekyll` | Stops Jekyll from converting `.md` to `.html` if the site is ever deployed from a branch. |

## Conventions

- Keep the `##` / `###` heading structure: the site splits documents on those headings for sections, cards, search and the "Open ↗" links.
- Relative links between Markdown files (e.g. `../beginner_side_quest_9/README.md`) are turned into site links; links to other files (`.svg`, `.py`, `.txt`) are served as-is.
- To add a document: add it to `DOCS` in `index.html` and to `PRECACHE` in `sw.js`.
- The site remembers where the reader was (`localStorage`: `lastHash` = last page, `pos` = scroll position per page). Opening the site with no `#page` returns to the last page; the brand link goes to `#home` explicitly.
- Local preview: `python -m http.server 8000`, then open http://localhost:8000 (`fetch` doesn't work from `file://`). There is no `version.json` locally, so the header falls back to the GitHub API (which can't see a private repo) and shows "menu" instead of a hash.
- Side-quest figures are rebuilt with `uv run --no-project --with schemdraw python tools/make_side_quest_figures.py`.
