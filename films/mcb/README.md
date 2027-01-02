# MCB hai, phir bhi current kyun?

The MCB guards the wires. The RCCB, with its small TEST button, guards people.

**Facts and sources**
- An MCB protects wires from overload and short circuit, not a person from a shock; an RCCB compares the current that goes with the current that comes back (Schneider Electric India blog, L&T SuFin).
- 100 mA or more, up to 2 A, can make the heart tremble (ventricular fibrillation), probably the most common cause of death from a shock; wet skin is taken as about 1,000 ohm (NIOSH 98-131, CDC). A 16 A MCB never notices 0.1 A.
- RCCB for people: 30 mA; it must fall within 0.3 s at 30 mA and within 0.04 s at 250 mA (IS 12640 and IEC 61008, as explained by Hager). Residual current devices are required by Regulation 44 of the CEA safety regulations of 2023 (BIS note).
- TEST button: Schneider Electric advises monthly in harsh surroundings, the United Kingdom asks for every six months, Indian home guides say monthly. The film says once a month.
- The button cuts the power of the circuits behind it; push the lever up again afterwards. Earthing is still needed. Work on the board only by an electrician.
- The glowing person and the current are for the picture.

1. Voice, relaxed: `python ../voice/talk.py mcb A:12 B:12 C:12 D:12`; check with `../voice/check.py`
2. `python3 align_long.py`, `python3 snap.py`, `python3 fixtimes.py`
3. blender-python `things.py objects --samples 24`
4. `python3 sound.py`, `python3 film.py ../../out/mcb-short.mp4 --audio audio/mix.wav`
