# Quran Galaxy

The whole Quran as a galaxy: **every one of the 6,236 verses is a star**, each surah is a cluster, and the 114 clusters sit on a spiral from Al-Fatiha (centre) to An-Nas (outer edge).

**Live site:** https://drfarooqai.github.io/quran-galaxy/

## What you can do
- Tap a star to read the verse (Arabic + English), with its topics and verses that share Arabic phrases.
- **Galaxy**, **Sphere** or **Stream** view (Stream: every Arabic word of the Quran flies past in order in 60 seconds); colour by Makki/Madani, Juz, or Quran order.
- **Search** a topic ("patience"), an English or Arabic word, or a reference ("2:255"). Topic and word searches join all matches into one tree by shared Arabic words.
- **Topic thread:** one line through every verse of a topic, in Quran order.
- **⚔ Verse path:** connect two verses through shared Arabic phrases.
- **▶ Replay revelation:** the surahs light up in revelation order.
- **✦ My sky:** verses you open stay lit (saved only in your browser, no login).
- **⤴ Share as picture:** a verse card image for WhatsApp or LinkedIn.
- **Root View:** type an Arabic root (`صبر`, `ص ب ر` or Buckwalter `Sbr`) to light up every verse it appears in, with its count, word forms, Makki/Madani split, when it appears in revelation order, and the roots it pairs with most often. Tap a pair to see the verses that share both.
- Deep links: `#v2-255` opens that verse.

## Build
```
python scripts/build_data.py   # needs the raw files in data/ (see below)
python scripts/make_site.py    # writes site/index.html + site/verses.json
python scripts/build_roots.py  # writes site/roots.json (downloads the root data into data/ on first run)
cd site && python -m http.server 8000
```
On Windows set `PYTHONUTF8=1` first. The raw source files are not in this repo; download them into `data/`:
- `ara-quransimple.json`, `eng-ummmuhammad.json`, `info.json` from [fawazahmed0/quran-api](https://github.com/fawazahmed0/quran-api)
- `order.json` is included (made with `scripts/get_revelation_order.mjs`, npm `quran-meta`).

The site in `site/` is published to GitHub Pages by `.github/workflows/pages.yml`.

## Sources and licences
- **Arabic text:** Tanzil Quran Text (Simple), unchanged.
  Tanzil Quran Text Copyright (C) 2007-2021 Tanzil Project. License: Creative Commons Attribution 3.0.
  This copy of the text is verbatim. Please check updates at https://tanzil.net/updates/. Source: https://tanzil.net
- **English translation:** Saheeh International, as distributed by Tanzil (https://tanzil.net/trans/) for non-commercial use. This site is free and non-commercial.
- **Juz and surah names:** fawazahmed0/quran-api. **Revelation order, Makki/Madani:** npm `quran-meta` (Hafs).
- **Roots:** Quranic Arabic Corpus morphology v0.4 (https://corpus.quran.com, GNU GPL), Arabic-script edition from https://github.com/mustafa0x/quran-morphology. The source file is not republished here; `roots.json` holds only counts and verse lists derived from it.
- **Similar-wording links, topics, search trees and root pairs** are computed by this project and are approximate.

No translation of the Quran can be fully accurate or replace the Arabic text.
