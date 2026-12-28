# Lift ki rassi toot gayi! Toh kya aap girenge?

A vertical Short for "Aisa Kyun?" (playlist: Cheezein Kyun?). Same premium-object look as `films/pizza`, with its own machines, colours and a ticking thriller tune that turns into a saloon piano for 1854. The last shot runs the first one backwards, so it loops.

## Make it again
Shared tools: `films/voice` (voice and word check), `films/gold` (`motion.py`, `models.py`, `soundkit.py`, `settle.py`), `films/plassey/align.py`. Full steps: `films/HOW_TO_MAKE.md`.
1. Voice parts (part and seed) A-7, B-5, C-5, D-3, then `align.py` and `settle.py`, give `audio/voice.flac` and `audio/words.json`
2. `blender-python things.py objects` and `blender-python opening.py cinema`
3. `python3 sound.py`, then `python3 film.py OUT.mp4 --audio audio/mix.wav`

## What the video says, and where it comes from
Read from search summaries of these pages, not the full pages.

| Claim | Source and limits |
|---|---|
| A lift hangs on 4 to 8 steel ropes, and often one alone can carry it | Science ABC, "How safe are you in an elevator". Applies to ordinary rope lifts; the video says "aksar" |
| If it goes too fast, a governor trips | Science ABC and US lift rules: weights swing out and grab the governor rope |
| Brakes under the car grip the rails | Same sources. The wedges in the video are simplified |
| 1854: Otis stood on a lift and had the rope cut | ASME; Wikipedia, "Elisha Otis". New York Crystal Palace. Axe, says the Otis company; a drawing shows a knife |
| It dropped only a few inches | ASME |
| 1945: a plane hit a building and a lift's ropes were cut | 28 July 1945, a B-25 in fog, Empire State Building (Wikipedia, NPR). The crash is not shown, and the tower is not a copy |
| Betty fell 75 floors and lived | Betty Lou Oliver, 20: Guinness World Records, longest lift fall survived. She was badly hurt. Trapped air is the popular explanation, not a proven one, so the video gives none |
| Stuck: do not force the doors, press the alarm | Otis and National Elevator Industry advice |

Links: https://www.scienceabc.com/innovation/how-safe-are-you-in-an-elevator , https://www.asme.org/topics-resources/content/Elisha-Graves-Otis , https://www.guinnessworldrecords.com/world-records/73541-longest-fall-survived-in-a-lift-elevator , https://en.wikipedia.org/wiki/1945_Empire_State_Building_B-25_crash , https://blog.otis.com/us/5-steps-to-take-if-your-elevator-stops
