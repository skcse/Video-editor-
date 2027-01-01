# Samundar mein khamba kaise?

The first film of the second format in `IDEAS.md`: every fix brings a new problem.

**Facts and sources**
- Steps of a bored pile in the sea: steel pipe driven through the mud, drilled out down to the rock, steel cage lowered, concrete placed from the bottom through a tremie pipe so that it pushes the water up. Tremie: Wikipedia; US Army Corps of Engineers and FHWA reports on tremie concrete for bridge piers.
- Atal Setu (Mumbai Trans Harbour Link): reverse circulation drilling (Tata Projects); a maker's note on the Daewoo-TPL part gives 840 piles 2 m wide, drilling to about 35 m, at 400 to 500 mm an hour (suretech.co.in). So the film says "karib aadha metre" for one part of the bridge, and the description says where it comes from.
- Concrete hardens through a reaction of cement with water, it does not dry; without water it gains only about half the strength (NRMCA; Penn State). New roofs are kept wet for at least 7 days.
- Widths are drawn larger than true; the picture says so.

1. Voice, relaxed: `python ../voice/talk.py khamba A:12 B:12 C:12 D:12`; check with `../voice/check.py`
2. `python3 align_long.py`, `python3 snap.py`, `python3 fixtimes.py`
3. `python3 sound.py`, `python3 film.py ../../out/khamba-short.mp4 --audio audio/mix.wav`
