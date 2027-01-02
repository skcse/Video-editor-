# Pressure cooker bomb kaise ban jaata hai?

Foam from dal climbs into the thin vent tube and blocks it; then only the small safety valve is left.

**Facts and sources**
- Water boils at about 120 degrees at 1 bar above the air's pressure, the working pressure of a kitchen cooker.
- Frothing foods: fill no more than half; look through the vent tube against the light before closing; the safety valve is a fusible part, change it after one year of everyday use, genuine parts only (Hawkins instruction books and hawkinscookers.com). The same for the metallic safety plug and the gasket (TTK Prestige manual). The valve melts mainly from heat.
- Dried beans, peas and similar foods froth and can clog the vent pipe; a clogged vent cannot relieve pressure (Presto manual).
- No whistle for a long time: turn the gas off, do not touch or open the cooker until it has cooled.
- The cut, the steam and the burst are for the picture; the steam is worked out with `../flow/flow.py`.

1. Voice, relaxed: `python ../voice/talk.py cooker A:7 B:12 C:12 D:12`; check with `../voice/check.py`
2. `python3 align_long.py A=7 B=12 C=12 D=12`, `python3 snap.py`, `python3 fixtimes.py`
3. `python3 sim.py`, blender-python `things.py objects --samples 24`
4. `python3 sound.py`, `python3 film.py ../../out/cooker-short.mp4 --audio audio/mix.wav`
