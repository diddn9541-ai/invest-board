# invest-board

An open-source, agent-maintained **investment-notes PWA**: one dated morning post per day, plus wiki-style notes whose versions pile up so you can review how a judgment changed over time. The content is written by a small team of AI bots and published as plain JSON; the front end is vanilla HTML/CSS/JS with a service worker (network-first for `data.json`, so new posts show up on next open).

**Live demo:** https://diddn9541-ai.github.io/invest-board/

> Sample content only. The notes are summaries of AI-agent research logs about public companies and public filings. Not investment advice. Contains no personal portfolio, account or financial data.

## Features
- Date-ordered posts and wiki-style notes with version history ("N edits" log)
- Tabs by note type (morning post / company / study / schedule / review), hashtag text filters
- Installable PWA (manifest + service worker), works offline
- Pure static files, no build step, no backend — host anywhere (GitHub Pages used here)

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
| `bots`, `org` | the AI-bot team that produces the content |

To use it for your own notes, replace `data.json` with your content following the same shape.

## How it's maintained
A daily routine run by the AI bot team writes the post, runs a pre-deploy lint (schema, date order, label wording, a privacy/ownership-wording filter) and pushes the static files to `gh-pages`.

## License
MIT — see [LICENSE](LICENSE).
