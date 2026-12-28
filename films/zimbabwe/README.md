# 100 trillion ka note (Zimbabwe)

A 44-second vertical Short for "Aisa Kyun?" (playlist: Paisa Kyun?). Same premium-object look as `films/natwarlal`, with its own colours, objects and an mbira tune written for it. The last shot runs the first one backwards, so it loops.

## Make it again
Shared tools: `films/voice` (voice and word check), `films/gold` (`motion.py`, `models.py`, `soundkit.py`, `settle.py`), `films/plassey/align.py`. Full steps: `films/HOW_TO_MAKE.md`.
1. Voice parts A-3, B-5, C-5, D-3 (part and seed), then `align.py` and `settle.py`, give `audio/voice.flac` and `audio/words.json`
2. `python3 note.py` draws `note.png`
3. `blender-python things.py objects` and `blender-python opening.py cinema`; copy `padlock.png` (vault) into `objects/`. The map outline comes from the `world-atlas` package in `node_modules`
4. `python3 sound.py`, then `python3 film.py OUT.mp4 --audio audio/mix.wav`

## What the video says, and where it comes from
Read from search summaries of these pages, not the full pages.

| Claim | Source and limits |
|---|---|
| 100 trillion has 14 zeros | 100,000,000,000,000 |
| It did not cover a week of bus rides | Widely reported when the notes were withdrawn in 2015 |
| The government was short of money and printed more | The usual summary of the 2000s crisis; farm output, debt and politics also played a part |
| Goods did not grow with the notes, so prices ran | Standard explanation of hyperinflation. The single loaf is a picture, not a statistic |
| 2008: prices doubled every day | Hanke and Kwok, Cato Journal, 2009: about every 24.7 hours in mid-November 2008. An estimate, and the video says "andaza". 100, 200, 400 is only an example |
| Each new note had more zeros | Notes and cheques of 100,000, 100 million and 100 billion dollars came before the 100 trillion one (January 2009). The coloured notes are made up |
| 2009: the government gave up its own dollar | Suspended in April 2009; foreign money was used instead |
| The bank later took the notes back at 40 US cents | 2015: 250 trillion to 1 US dollar, so 100 trillion is 40 cents |
| Some dealers now sell it for thousands of rupees | Planet Banknote asked about US$89 to 129 in late 2026. Another site says US$8 to 20, so the video says "kuch dealer" and shows "dealer ka maanga daam" |

The note is our own drawing and says "Kahani ke liye banaya note". The coin, bank, bus and landscape are made up too.

Links: https://en.wikipedia.org/wiki/Zimbabwean_one_hundred_trillion_dollar_note , https://www.nbcnews.com/business/economy/175-quadrillion-zimbabwean-dollars-now-equals-5-n374171 , https://learn.planetbanknote.com/zimbabwe-100-trillion-dollar-note-value/
