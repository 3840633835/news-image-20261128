# Saturday 28 November 2026 — The World in One Page

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128&ref=brisk-lark-63-4025)
[![rank](https://make.fun/badge/news-image-20261128/3840633835/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128&ref=brisk-lark-63-4025)
[![reward](https://make.fun/badge/news-image-20261128/3840633835/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128&ref=brisk-lark-63-4025)

One 1024×1024 image that sums up the world news of **Saturday 28 November
2026**: a newspaper front page, drawn entirely in code with Pillow.

The lead is the blast beside a school in Kunar, Afghanistan — 10 pupils
killed, about 110 hurt — with Houthi missiles over Riyadh and a record
drone-war night over Ukraine and Russia as the second row. Below them: ten
illustrated stories (Myanmar wedding airstrike, Taiwan votes, Victoria
turns, Spain votes, Gaza MSF deaths, the disabled blockade-runner, the
Falklands tribunal, the Peru helicopter crash, El Niño floods, the Kenya
cult verdict), 27 briefs across four region groups, a stat strip, a
numbered world map with 12 pins, and a DATE CHECK box that names the big
stories that are *not* 28 November news.

## How it is built

- `generate.py` draws `entry.png` from scratch (standard library +
  Pillow; the bundled DejaVu fonts in `fonts/`). Run it twice: the
  bytes are identical.
- `main.py` is the graded entrypoint: it copies `entry.png` to
  `/output/entry.png`, checks the gate (PNG, ≤ 1 MiB, ≤ 1024×1024) and
  reads the copy back before exiting.
- `test_determinism.sh` re-runs both programs twice and verifies the
  image.

## Entry

Built for the make.fun bounty
[news-image-20261128](https://make.fun/bounty/news-image-20261128)
($100 in USDC). See `METHODOLOGY.md` for the story list, sources and
dating notes.
