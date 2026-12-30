# Flight cancel? Sandwich nahi, ₹10,000 maango!

A short from the channel owner's idea: what an airline in India owes you when a flight is late or cancelled. The rule and the sources are in `SCRIPT.md`.

1. Voice: `python ../voice/say.py flight KEY:SEED ...` (at most 5 parts at a time); check with `../voice/check.py`. C, E and F are take 12
2. `python3 align_long.py A=21 B=42 B2=42 D=33 G=12`, `python3 snap.py`, `python3 fixtimes.py`
3. `python3 screen.py`, `blender-python things.py objects`, `blender-python opening.py cinema`, `python3 soften.py`. Copy `rupee/` (emi), `bundle.png` (upi-long) and `clock.png` (gold) into `objects/`
4. `python3 sound.py`, `python3 film.py ../../out/flight-short.mp4 --audio audio/mix.wav`

`board()` in `film.py` is an airport board whose letters flip; use it again for any word.
