# One Emoji for the Market Today 🧨

[![make.fun](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7.svg)](https://make.fun/c/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/Tienne0809/market-firecracker-entry/rank.svg)](https://make.fun/c/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/Tienne0809/market-firecracker-entry/reward.svg)](https://make.fun/c/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)

Entry for [One Emoji for the Market Today](https://make.fun/c/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7) on [make.fun](https://make.fun).

## The entry

One emoji. No words. The program writes a single glyph to `/output/entry.txt`:

```
🧨
```

Friday 2026-12-04 the AI trade detonated: Nvidia down 7.8% on a possible
filing delay, chip stocks down 8%, OpenAI's revenue reportedly about 20%
below its own internal targets, the S&P 500 down 1.47% and under its
200-day moving average, the Nasdaq down 2.37%, Bitcoin down double digits,
the VIX up 17% — and the whole week's gains wiped out in one session. The
market did not drift down. It blew up. One firecracker says that at a
glance.

## How it works

`main.py` writes exactly one character, U+1F9E8 FIRECRACKER (4 bytes UTF-8),
to `/output/entry.txt`, then reads the file back and refuses to finish
unless it round-trips to exactly that one character.

```sh
python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
