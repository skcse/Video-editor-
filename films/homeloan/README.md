# Saal mein 1 EMI extra... ₹16 lakh bach gaye!

A short from the channel owner's idea: what one extra EMI a year does to a ₹80 lakh home loan. The numbers and their sources are in `SCRIPT.md`.

1. Voice: `python ../voice/say.py homeloan A:12 B:7 C:7 D:7`, then `E:7 F:12 G:7` (F-7 was flat); check with `../voice/check.py`
2. `python3 align_long.py A=12 F=12`, `python3 snap.py`, `python3 fixtimes.py` (also shortens long pauses)
3. `python3 screen.py`, then `blender-python things.py objects` and `blender-python opening.py cinema`. Copy `rupee/` and `bank.png` (emi) into `objects/`
4. `python3 sound.py`, `python3 film.py ../../out/homeloan-short.mp4 --audio audio/mix.wav`

The chains in the opening are points joined by sticks that really fall (`fall()` in `film.py`). For another loan, change `P0, RATE, N` in `film.py` (it checks its own numbers) and the script.
