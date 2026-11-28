# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/gokonk-7/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/gokonk-7/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One image summing up Sunday 29 November 2026 world news: a newspaper front page drawn as flat pictograms. Six lead stories in a grid — Spain's snap election, the US disabling a ship breaching the Iran blockade, two MSF medics killed in Gaza, a school explosion in Afghanistan, Taiwan counting its local-election votes, and UK net migration at a 29-year low — plus a ticker strip with four more stories from the day (Japan's defence plan, New Zealand's coalition, Wall Street's best week in over a year, the US storm clean-up). Every story happened, or was first reported, on 29 November 2026, checked against AP, Reuters and El País coverage; nothing is invented.

The image is drawn by `draw.py` (Pillow, DejaVu fonts) into `entry.png` (1024×1024, under 1 MiB). `main.py` re-renders it when Pillow is available and otherwise copies the committed `entry.png`, so it runs in the grader's plain Python 3.13 image with no Pillow and a read-only repo directory, writing only to `MAKEFUN_OUTPUT_DIR` (or `/output`).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That writes `out/entry.png` — the same bytes as the committed `entry.png`, verified byte-identical across runs and across the render and copy paths.

---

<sub>Entered on [make.fun](https://make.fun/?ref=sqj6a0rx&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
