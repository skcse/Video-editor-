# Gas leak! Light jalaoge?

Idea 3 of `IDEAS.md`: one kitchen, two ways.

**Facts and sources**
- Cooking gas (LPG) is heavier than air and collects low down (Hong Kong EMSD; UK Health Security Agency pages on LPG). The film's air simulation treats it that way, so it runs out of the open door along the floor.
- Smell of gas: do not operate electric switches, put out flames, cap on the valve, call the distributor (Ujjwala consumer guidance, pmuy.gov.in). Regulator off, doors and windows open, do not switch anything on or off.
- 1906 is the round-the-clock LPG leak helpline of IndianOil, HPCL and BPCL (hindustanpetroleum.com, iocl.com/help).
- The colour of the gas and the speed of the leak are only for explaining; the gas itself cannot be seen.

1. Voice, relaxed: `python ../voice/talk.py gasleak A:12 B:12 C:12 D:12`; check with `../voice/check.py`
2. `python3 align_long.py`, `python3 snap.py`, `python3 fixtimes.py`
3. `python3 sim.py` (about a minute: the leak, then the open door)
4. `python3 sound.py`, `python3 film.py ../../out/gasleak-short.mp4 --audio audio/mix.wav`
