# No-cost EMI, second version

The channel owner wrote this script. It follows one ₹12,000 phone from the shop to the last rupee. Same look and tune as `films/emi`, whose opening shot and objects it reuses.

## Make it again
1. Make `films/emi` first (objects and the opening frames), then copy its `objects/` and `cinema/` here, and `stamp.png` from `films/gold/objects`
2. `blender-python things.py objects` (the shopping bag, in two layers)
3. Voice parts, then `align.py`, `settle.py`, `fixtimes.py`: see "Voice" below
4. `python3 sound.py`, then `python3 film.py OUT.mp4 --audio audio/mix.wav`

## Voice
Parts (part and seed) A-12, E-12, B-5, C-5, D-7. The hook (A) was recorded alone with "E M I" spelled out, because in a longer take it blurred. E-12 is the end of a longer take of lines 1 and 2 (seed 12), cut at 3.66 s.

## The sum (an example, not a real offer)
- Six payments of ₹2,000 = ₹12,000. The bank gives the shop about ₹11,500, so it earns about ₹500. That is close to 15% a year.
- GST on the interest: 18% of ₹500 = ₹90. Processing fee ₹199 + 18% GST = ₹235. Together ₹325.

## Limits
- Sources for the bank, shop discount, GST and fee are in `films/emi/README.md`; they were read as search summaries, not full pages.
- The discount is sometimes paid by the phone's brand, not the shop. Some offers have no fee. A lower cash price is not always given, so the script says "shayad".
- The bars in the ₹500 scene are cut (zigzag line), because the true gap is too thin to see.
