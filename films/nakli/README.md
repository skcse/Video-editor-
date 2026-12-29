# Ye payment nakli hai. Pakad sakte ho?

A 33 second short. The question is on the screen from the first picture, there is a ticking 3-2-1 to find the mistake, and the last picture is the same as the first, so it runs round.

1. Voice: `python ../voice/say.py nakli A:12 B:12 C:12 D:5 E:12 F:12 G:12`, check with `../voice/check.py`. `B-20.wav` is `B-12.wav` cut after "dekho" (the voice counted too fast; the count is done by the picture).
2. `python3 align_long.py A=12 B=20 C=12 D=5 E=12 F=12 G=12`, `python3 snap.py`, `python3 fixtimes.py`
3. `python3 screens.py`, `blender-python things.py objects`, `blender-python backdrop.py cinema/back.png`. Copy into `objects/`: hat, specs, stamp (natwarlal), `rupee/` (upi-long), kirana (delivery-long)
4. `python3 sound.py`, `python3 film.py ../../out/nakli-short.mp4 --audio audio/mix.wav`

`../upi-long/tall.py` has the drawing tools for upright films.
