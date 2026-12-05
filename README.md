# The Daily Ledger — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/qingchengfengxue/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/qingchengfengxue/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-page editorial summary of the world's news of Friday, 4 December 2026,
drawn as a single 1024×1024 PNG for the make.fun `news-image-20261204` bounty.

## What the image contains

- A masthead naming the day in full: **Friday 4 December 2026**
- A "Friday in numbers" strip of seven figures from the day's reporting
- Fifteen illustrated story cards, each with a region label, a source tag and
  a `FRI 4 DEC` date stamp — spanning the Middle East, Europe, Asia, Africa,
  the Americas and Oceania
- A stylised world map with twelve story pins
- Twenty-four additional dated briefs
- A date-check footer that names stories deliberately excluded because they
  belong to 3 December, not the 4th

All illustrations are original vector glyphs drawn in `draw.py`; no photographs
or third-party artwork are used. Sources are labelled per card.

## Files

- `entry.png` — the entry image (204,788 bytes, 1024×1024)
- `main.ts` — Node 22 entrypoint; copies `entry.png` to `/output/entry.png`
- `draw.py` — the Pillow program that renders `entry.png` deterministically

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

The program uses only the Node standard library, reads nothing outside its own
repository, and writes the same bytes on every run.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
