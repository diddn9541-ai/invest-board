# invest-board

An open-source, agent-maintained **investment-notes PWA**: one dated morning post per day, plus wiki-style notes whose versions pile up so you can review how a judgment changed over time. The content is written by a small team of AI agents and published as plain JSON; the front end is vanilla HTML/CSS/JS with a service worker (network-first for `data.json`, so new posts show up on next open).

**Live demo:** https://diddn9541-ai.github.io/invest-board/

> Sample content only. The notes are summaries of AI-agent research logs about public companies and public filings. Not investment advice. Contains no personal portfolio, account or financial data.

## Features
- Date-ordered posts and wiki-style notes with version history ("N edits" log)
- Tabs by note type (morning post / company / study / schedule / review), hashtag text filters
- Installable PWA (manifest + service worker), works offline
- Pure static files, no build step, no backend — host anywhere (GitHub Pages used here)

## How it's built

This board is maintained daily by a team of AI agents running on **Grok Bot**. The published site itself is static: it does not call an AI API at runtime.

Roles, described generically:

- **Chief-of-staff agent** — drafts the daily morning post from the research notes, and coordinates the rest of the team.
- **Research agents** — each follows a public company (filings, earnings commentary, and other public sources) and updates that company's versioned note.
- **Review agent** — reads the draft independently and flags inconsistencies or wording problems before it goes out.
- **Automated gate (`check.py`)** — a linter that must pass before deploy. It checks schema, date and history order, label wording, and a privacy filter (no ownership wording, share counts, account or loan details, or other personal financial data).
- **Deploy** — a script publishes only the static files (`index.html`, `app.js`, `data.json`, styles, icons, service worker) to the `gh-pages` branch, which GitHub Pages serves.

Daily workflow:

```mermaid
flowchart LR
  A[Collect research] --> B[Write post and notes]
  B --> C[Automated checks]
  C --> D[Independent review]
  D --> E[Deploy to GitHub Pages]
```

```mermaid
flowchart TB
  subgraph agents [Grok Bot agent team]
    R[Research agents]
    C[Chief-of-staff agent]
    V[Review agent]
  end
  R -->|notes on public companies| C
  C -->|morning post draft| G[check.py gate]
  G -->|must pass| V
  V -->|approved static files| P[GitHub Pages]
```

## Run locally
```bash
git clone https://github.com/diddn9541-ai/invest-board
cd invest-board
python3 -m http.server 8000   # then open http://localhost:8000
```
(The `gh-pages` branch holds the deployed site; `main` holds the same files plus docs.)

## Data format
Everything lives in `data.json`:

| key | meaning |
|---|---|
| `meta` | title, summary, `updated` (KST minute), schema note |
| `issues[]` | dated morning posts, newest first |
| `notes[]` | wiki-style notes (company / study / schedule / review) with `versions` |
| `tickers`, `study`, `calendar` | legacy structures kept for compatibility |
| `bots`, `org` | the AI-agent team that produces the content |

To use it for your own notes, replace `data.json` with your content following the same shape.

## License
MIT — see [LICENSE](LICENSE).
