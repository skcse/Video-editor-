# Band kamre mein angeethi?

Idea 1 of `IDEAS.md`: one room, two ways.


Facts: coal gives off carbon monoxide, which has no colour or smell. CDC and the US product safety agency: never burn charcoal indoors; an open window does not make it safe; people who are asleep can die before they notice. Delhi, Chhattarpur Enclave, 22 December 2026: a family slept with an angeethi, a 19-year-old woman died, three were taken to hospital; police suspect carbon monoxide (The Tribune and others), so the film must not say more than that.

1. Voice, relaxed: `python ../voice/talk.py angeethi A:12 B:12 C:12 D:12`; check with `../voice/check.py`
2. `python3 align_long.py`, `python3 snap.py`, `python3 fixtimes.py`
3. `python3 sim.py` (about a minute: the closed room, the window a little open, the stove outside)
4. `python3 sound.py`, `python3 film.py ../../out/angeethi-short.mp4 --audio audio/mix.wav`

The picture tools (word by word captions, bar, headers, camera) are in `../flow/ways.py`, the air in `../flow/flow.py`.
