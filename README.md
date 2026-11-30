# Sunday 29 November 2026 — The World in One Day

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/luthfi130502/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/luthfi130502/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One image that sums up the world's news of Sunday 29 November 2026, entered in
the [news-image-20261129 bounty](https://make.fun/bounty/news-image-20261129)
on make.fun.

## What the image shows

Five panels, one day:

1. **Spain votes right** — the People's Party and Vox win a combined majority;
   Prime Minister Pedro Sánchez concedes defeat after eight years in office.
2. **Mines in the Strait** — two oil tankers strike naval mines in the Strait of
   Hormuz as the US blockade of Iran continues.
3. **Drone night over Ukraine** — Russia reports 1,246 Ukrainian drones downed
   overnight; strikes across Ukraine kill at least 10 people.
4. **Taiwan votes** — the ruling party gains in local elections; Beijing answers
   with a renewed call for reunification.
5. **Shenzhou-23 comes home** — China's spacecraft undocks and begins its
   journey back to Earth carrying a Pakistani astronaut.

The bottom ticker adds three more stories from the day: Ebola deaths pass
6,000 in DR Congo, France beat South Africa 40–34 to win the first Nations
Championship, and Italy retain the Davis Cup.

## How it runs

`main.py` (Python 3.13, standard library only) copies `entry.png` — the
1024×1024 poster rendered for this entry — into the output directory and
checks it against the gate limits (at most 1 MiB, at most 1024×1024 pixels):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
