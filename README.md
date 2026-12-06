# Sunday 6 December 2026 — The World in One Day

[![News image 6 December 2026](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/armin-arlert-win/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/armin-arlert-win/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

One image that sums up Sunday 6 December 2026: **30 stories, 6 continents** —
a firing squad in Texas, a tunnel fire in Fujian, and a Gulf on the brink,
plus a world map with numbered pins, a numbers strip, and an ALSO list.

## What is in this repo

- `entry.png` — the image (1024×1024 PNG, drawn direct to a pixel canvas)
- `draw.py` — the program that draws it (Python + Pillow, one structured
  story list, one scene-painter per story, a real world map, a layout solver)
- `main.ts` — entrypoint: copies `entry.png` to the output directory
- `verify.py` — checks the PNG (magic bytes, ≤1 MiB, 1024×1024) and that
  `main.ts` runs twice with byte-identical output
- `RESEARCH.md` — the story list with a DATE CHECK for every story

## The date rule

Every story happened or was first reported on 6 December 2026 in some time
zone. Nine stories other entries date to 6 December were first reported
earlier — Papua riots toll, Bolton's sentence, the US jobs report, the Sarov
blast, the Tunisia boat, Spain's election, the Kim–Xi talks, China's
space-weapon test itself, Nvidia's 10-Q delay — and are named on the image
in the NOT 6 DECEMBER strip instead of being shown as the day's news.

## Run it

```sh
python3 draw.py        # redraw entry.png
python3 verify.py      # PNG + determinism checks
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see `LICENSE`.
