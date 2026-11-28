# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Erica-Chan/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Erica-Chan/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Friday 27 November 2026 — The World in One Day: 40 stories, 9 regions, 13 drawn scenes — missiles over Kyiv, mines in the Strait of Hormuz, EU stalls on €45bn.

## Run it

```sh
python3 compose_poster.py
python3 validate_poster.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`compose_poster.py` draws the broadsheet from `stories.json` (every scene is
drawn procedurally with PIL — no photographs, no copied artwork) and writes
`entry.png` (1024×1024). `validate_poster.py` is the local gate: image size
and dimensions, story counts, the date check, and scene coverage.

---

<sub>Entered on [make.fun](https://make.fun/?ref=96p1ekwa&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
