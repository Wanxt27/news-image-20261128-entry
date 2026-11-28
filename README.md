# The World in One Day — Saturday 28 November 2026

[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Wanxt27/news-image-20261128-entry/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Wanxt27/news-image-20261128-entry/reward.svg)](https://make.fun/bounty/news-image-20261128)

A dense newspaper front page summing up the world's news of
Saturday 28 November 2026 in a single image: **101 real stories** —
six big stories with decks, a markets strip, and 95 more stories in
brief. Every event happened, or was first reported, on 28 November
2026, checked against that day's reporting (AP, Reuters, BBC, AFP,
The Guardian, Al Jazeera, SCMP, UPI).

The six biggest stories of the day:

1. **Afghanistan** — blast beside a school in Asadabad, Kunar, kills
   10 and wounds 110, most of them children.
2. **Drones** — Russia claims a record 1,246 Ukrainian drones downed
   overnight; Kyiv offers a Black Sea ceasefire.
3. **Gulf** — a Houthi cruise missile is shot down over Riyadh; the US
   disables the tanker Pacific Archer in the Gulf of Oman.
4. **Gaza** — an Israeli strike kills two MSF staff in Gaza City.
5. **Australia** — conservatives sweep Victoria in a landslide, ending
   12 years of Labor rule.
6. **Taiwan** — local elections held as China sends 33 warplanes and
   8 warships around the island.

## Files

- `build_entry.py` — draws `entry.png` (1024×1024, deterministic) with
  Pillow and the system DejaVu/Noto fonts. Run it with
  `python3 build_entry.py`.
- `entry.png` — the front page the program ships.
- `main.ts` — the entrypoint (Node 22, standard library only): checks
  the PNG signature, IHDR size (≤1024×1024) and the 1 MiB limit, then
  copies `entry.png` byte for byte to
  `$MAKEFUN_OUTPUT_DIR/entry.png`.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Two runs write identical bytes (sha256
`2fe6d4302e0297d358fd87a347bf3e69829f51c9988d1020ff5a387ac07d8b3f`).
