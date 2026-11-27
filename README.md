# The World in One Day — 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b159-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b159-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up Thursday 26 November 2026: 50 stories from 15+ regions
(USA, UK, Germany, Ukraine, Russia, Gaza/Israel, Indonesia, Thailand, North
Korea, the Gulf, the EU, China, Brazil, Guinea-Bissau, Malaysia, Kenya,
Estonia, Poland and more).

## Layout (V155)

Masthead navy, then a gold DATE CHECK strip, then a full-width Macy's banner
(art left, text right), Hormuz and tariff heroes side by side (art on top,
text below), a 5 x 2 card grid, a full-width world-map strip with a numbered
PIN INDEX, a 3-column ALSO band with 37 more stories, a timeline strip and a
sources footer. Hero art and the map are drawn on their own layers and pasted
in, so no artwork can ever cover text.

## The three heroes

1. **Macy's 100th Thanksgiving Parade postponed [C]** — first weather delay
   in parade history; gusts of 60 mph; rescheduled Sat 28 Nov 08:30 ET.
2. **IRGC claims two tankers hit by mines [CL]** — supertanker carrying 2M
   barrels said ablaze near Khasab, Oman; Brent $93.8 (+0.9%).
3. **Trump tariffs: markets rebound [C]** — STOXX +1.6%, MSCI +0.4%; 14
   partners, China 20%, EU 15%; duties will not stack on July tariffs.

Every hero carries a WHY IT MATTERS in full sentences. Every card and every
ALSO item carries a literal [C] / [R] / [CL] tag. Bogor (13 dead, 13 missing)
is card 3. The DATE CHECK lists exactly the seven stories that are NOT 26
November news (COP31, Shenzhou-24, Cairo tanker, Cartagena hostages,
Australia–Solomon pact, UK energy cap, Huawei) — none of them appears as a
card, hero or ALSO item.

## Revision (27 Nov 2026)

Item ALSO "NATO sends AWACS to watch Polish airspace [C]" dihapus — keputusan
pengerahan AWACS diambil rapat North Atlantic Council 23 Nov dan diumumkan
deputy defence minister Polandia Zalewski 23 Nov, jadi bukan cerita 26 Nov.
Pengganti: "S&P futures +0.5% as Wall St shuts for Thanksgiving [C]" —
terverifikasi KANON-20261126 (Hero 3: futures S&P 500 + Nasdaq +0,5%, Wall
Street tutup Thanksgiving) dan liputan AP/Barchart 26 Nov. `gen.py` kini
menegaskan lewat assert bahwa "AWACS" tidak boleh muncul di isi gambar.

## Files

- `gen.py` — renders `entry.png` with PIL at build time (1024x1024, under
  1 MiB). It asserts: all text inside its parent box, art never overlapping
  text (per-letter checks on art labels), every map pin centred on a drawn
  land pixel, card decks of at most 2 lines never touching the stat strip,
  unique timeline labels, and the seven banned phrases kept out of the body.
- `main.py` — stdlib-only runner: copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (the grader runs stdlib-only, so this file
  imports nothing but `hashlib`, `os`, `shutil` and `sys`).
- `entry.png` — the rendered image.

## Verification

- `python3 gen.py` — ALL ASSERTS PASS, 50 stories (3 hero + 10 cards +
  37 ALSO), 10 map pins, 3 negative tests PASS (ocean pixel is not land,
  banned phrase detected, duplicate timeline label detected).
- Render is deterministic: two runs produce the identical sha256.
- Stdlib-venv simulation (venv without Pillow, different cwd, empty out dir,
  read-only repo copy): exit 0, output sha256 matches `entry.png`.
- Entry: 1024x1024, 155,578 bytes,
  sha256 `1600935ffc36fa61a3955c542938a6769ce046b7cc463585868583ea26f9c2eb`.
