# Aapne doodh mangaya... company ko ₹79 ka nuksaan!

A 32 second short from the long delivery film (on hold). The whole title is on the first picture, with coins rolling out of the bag.

1. Voice: `python ../voice/say.py delivery-short A:7 B:12 C:12 D:12 E:7`, then `F:12 G:12`; check with `../voice/check.py`
2. `python3 align_long.py A=7 E=7`, `python3 snap.py`, `python3 fixtimes.py`
3. `python3 ../delivery-long/screens.py`, `blender-python opening.py cinema --at 0` (one picture), `blender-python things.py objects`. Copy into `objects/`: `rupee/`, laptop (upi-long)
4. `python3 sound.py`, `python3 film.py ../../out/delivery-short.mp4 --audio audio/mix.wav`
