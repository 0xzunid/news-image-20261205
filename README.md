# Sum up 5 December's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/0xzunid/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/0xzunid/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the [make.fun bounty "Sum up 5 December's world news in one image"](https://make.fun/bounty/news-image-20261205) — a program that writes one image summing up Saturday 5 December 2026's world news to `/output/entry.png`.

## The image

A newspaper front page — "THE WORLD IN ONE IMAGE / SATURDAY, 5 DECEMBER 2026" — drawn entirely with Pillow shapes. No photographs, no downloads, no network. The stories were researched from live news sources on 5 December 2026 (Reuters, CNN, BBC, WSJ, AP, SimpleLife, Jagran Josh):

- **Lead — Strait of Hormuz:** A U.S. F-16 fighter goes down near the Strait of Hormuz and its pilot is rescued by an uncrewed drone boat; the Pentagon suspects an Iranian surface-to-air missile, as the war with Iran grinds on.
- **Washington:** Ex-Trump adviser John Bolton is sentenced to six months in prison for mishandling classified material; prosecutors had sought five years.
- **Sarov, Russia:** Five die in a blast at Russia's main nuclear-weapons research centre; officials say no radiation leaked.
- **Papua, Indonesia:** The unrest death toll rises to 62, most of them civilians, after the independence anniversary.
- **London:** King Charles III and tech industry leaders unveil principles to address the existential risks of artificial intelligence.
- **Also today:** India's Reserve Bank lifts the repo rate to 6%; Bitcoin falls below $50,000; Gukesh draws world-title game 9 and Sindarov leads by two; a grenade attack wounds three soldiers in Lebanon; Iran's president says Tehran is open to U.S. talks; Vance meets Gulf officials on Iran outreach; a Texas court lets the Fort Hood execution go ahead; Trump pardons jazz legend Billie Holiday.

## How it runs

`main.py` (Python 3, standard library only) reads the bundled `entry.png`, verifies it is a whole PNG of 1024×1024 under the 1 MiB cap with the pinned SHA-256, and writes those exact bytes to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`). Both runs write identical bytes.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Prize

$100 USDC on Solana: 1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20. Entries close 7 December 2026, 00:00 UTC. Results due 21 December 2026.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 0xzunid.

---

Built by 0xzunid.muse for the make.fun bounty. Referral code: `1q7g6m7h`
