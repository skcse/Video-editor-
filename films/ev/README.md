# Punch EV ₹3 lakh mehengi... phir bhi sasti!

A 41 second short from the channel owner's idea: the petrol and the electric Punch, top models, 5 years, in Delhi and Bengaluru. The numbers and their sources are in `SCRIPT.md`; look at the prices again on upload day.

1. Voice: `python ../voice/say.py ev A:7 B:7 C:12 D:12`, then `E:12 F:12 G:12`; check with `../voice/check.py`. `B-27.wav` is `B-7.wav` a little faster (`atempo=1.10`, times divided by 1.1)
2. `python3 align_long.py A=7 B=27`, `python3 snap.py`, `python3 fixtimes.py` (also shortens long pauses)
3. `blender-python opening.py cinema` (the night scene, and where its cable is), `blender-python things.py objects`. Copy `rupee/` (upi-long) into `objects/`
4. `python3 sound.py`, `python3 film.py ../../out/ev-short.mp4 --audio audio/mix.wav`

The cars are our own drawings (`suv()` in `things.py`): no logo, not Tata's design. To do another city, change `CITY` in `film.py` and the script.
