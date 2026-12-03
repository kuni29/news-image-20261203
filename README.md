# The World in One Picture — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/kuni29/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/kuni29/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image that sums up the world's news of Thursday 3 December 2026:
47 stories across 12 regions — Kyiv hit with 25 dead, the Epstein files
bill going to Trump, and Nvidia's Huang facing the Senate over China chips.

The front page is laid out in `design.html` (code-drawn SVG scenes, no
photos, no AI imagery) and rendered once to `entry.png`. `main.py` copies
that PNG byte for byte to the grader's output path, so two runs write
identical bytes.

## Bounty

[news-image-20261203 on make.fun](https://make.fun/bounty/news-image-20261203)

## Build

```sh
node render.mjs   # renders design.html to entry.png at 1024x1024
python3 main.py out/entry.png
```

## License

MIT — see `LICENSE`.
