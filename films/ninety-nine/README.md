# ₹99 kyun, ₹100 kyun nahi?

A 57-second vertical Short for "Aisa Kyun?" (playlist: Paisa Kyun?). Same premium-object look as `films/gold`, with its own colours, objects, story and music.

## Make it again
The animation tools (`motion.py`), Blender materials (`models.py`) and instruments (`soundkit.py`) are shared from `films/gold`.
1. `python3 ../plassey/align.py TAKES A.wav B.wav C.wav D.wav`, then `settle.py` from the gold film, give `audio/voice.flac` and `audio/words.json`
2. `blender-python things.py objects` and `blender-python opening.py cinema`
3. `python3 sound.py`, then `python3 film.py OUT.mp4 --audio audio/mix.wav`

## What the video says, and where it comes from
Read from search summaries and abstracts, not the full papers.

| Claim | Source |
|---|---|
| One dress tested at $34, $39, $44: $39 sold about a third more than $34; $44 sold about the same as $34 | Eric Anderson and Duncan Simester, "Effects of $9 Price Endings on Retail Sales", Quantitative Marketing and Economics, 2003 (figures quoted from the authors in a secondary account) |
| We take in the left digit first, so ₹299 feels much less than ₹300, but ₹359 and ₹360 feel the same | Manoj Thomas and Vicki Morwitz, "Penny Wise and Pound Foolish", Journal of Consumer Research, 2005 (tested with $2.99/$3.00 and $3.59/$3.60; rupee amounts are our example) |
| Many expensive brands write round prices | Common "prestige pricing" practice; research also finds that some luxury products do use odd prices, so the video says "kai" (many), not all |
| Odd prices began so that clerks had to open the till | A popular legend. Robert Schindler (Rutgers) tells it as a legend; no first-hand evidence found. The video says so |

The dress, handbag, prices on it, banknotes and coin are made up. No real brand or real currency design is shown.
