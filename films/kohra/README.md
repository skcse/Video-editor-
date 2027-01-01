# Kohre mein high beam?

Idea 2 of `IDEAS.md`: one night, two beams.

**What the calculation says** (`light.py`, `prep.py`; fog in which one can see about 60 m by day, light scattered once by the drops plus a soft glow for the rest): with high beam the white lane line stands out (5 % brighter than what is round it) to about 7.5 m, with low beam to about 17.5 m. This hardly depends on how strong the high beam is, because the white wall grows with it. A dark trolley without lights does **not** show up earlier with low beam: it comes late with both, so the film says exactly that and ends on speed.

**Sources**
- US National Weather Service, fog pages (weather.gov/safety/fog-driving, weather.gov/sto/fogsafety with the California Highway Patrol): low beam; high beam reflects off the fog, "white wall"; be able to stop within the distance you can see.
- Kurukshetra administration, January 2026 (Amar Ujala): low beam and fog lights on, no high beam. Behror police: about 30 km/h or less in thick fog. Cyberabad police (Deccan Chronicle): hazard lights only when the vehicle is stopped.
- Stopping at 60 km/h: 1.5 s to react (25 m) and braking at 5 m/s2 on a wet road (28 m) = 53 m. At 25 km/h: about 15 m.

1. Voice, relaxed: `python ../voice/talk.py kohra A:12 B:12 C:12 D:12`; check with `../voice/check.py`
2. `python3 align_long.py`, `python3 snap.py`, `python3 fixtimes.py`
3. `python3 prep.py high`, `low`, `lamp`, `side`, `range` (the light, half a minute)
4. `python3 sound.py`, `python3 film.py ../../out/kohra-short.mp4 --audio audio/mix.wav`
