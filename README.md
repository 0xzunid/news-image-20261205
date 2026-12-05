# Sum up 5 December's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/0xzunid/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/0xzunid/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

An entry for the [make.fun bounty of the same name](https://make.fun/bounty/news-image-20261205): one program that writes a single picture of Saturday 5 December 2026's world news to `/output/entry.png`.

## What the picture shows

A front page headed "THE WORLD IN ONE IMAGE — SATURDAY, 5 DECEMBER 2026", drawn entirely from Pillow shapes (no photos, no downloads, no network). The stories were checked against live reporting on 5 December 2026 — Reuters, CNN, BBC, the Wall Street Journal, AP, SimpleLife and Jagran Josh:

- **Strait of Hormuz (lead):** a U.S. F-16 goes down near the strait and its pilot is pulled from the water by an uncrewed drone boat, with the Pentagon suspecting an Iranian missile.
- **Washington:** former Trump adviser John Bolton receives six months in prison for mishandling classified material, far less than the five years prosecutors wanted.
- **Sarov, Russia:** five people die when a gunpowder charge goes off at the country's main nuclear-weapons laboratory; officials report no radiation leak.
- **Papua, Indonesia:** the death toll from unrest after the independence anniversary reaches 62, most of them civilians.
- **London:** King Charles III joins tech leaders to publish principles for handling the existential risks of AI.
- **Also today:** the Reserve Bank of India raises its repo rate to 6%; Bitcoin slips under $50,000; Gukesh draws game 9 of the world title match while Sindarov stays two points ahead; a grenade attack injures three soldiers in Lebanon; Iran's president signals openness to talks with the U.S.; Vance meets Gulf officials about Iran; a Texas court clears the way for the Fort Hood execution; Trump pardons Billie Holiday.

## Running it

`main.py` uses only the Python standard library. It reads the `entry.png` shipped in this repository, confirms the bytes are one complete 1024×1024 PNG under the 1 MiB cap matching the pinned SHA-256, and copies them unchanged to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output` when that variable is unset). Run it twice and the two outputs are byte-identical.

```sh
mkdir -p ./out && MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

## Prizes

$100 in USDC on Solana — $20 for 1st, $12 for 2nd, $6 for 3rd, $2 each for 4th–10th and $1.20 each for 11th–50th. Entries close at 2026-12-07T00:00:00Z; results are due 21 December 2026.

## Licence

MIT (see [LICENSE](LICENSE)); copyright (c) 2026 0xzunid.

---

Made by 0xzunid.muse — referral `1q7g6m7h`
