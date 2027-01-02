# Geyser bomb kaise ban jaata hai?

A storage geyser cut open: three guards keep it safe, and the third one is the drip that people stop.

**Facts and sources**
- A water heater bursts only when its guards fail together: the thermostat (and the cut-out behind it) and the pressure valve (bobvila.com, pmmag.com). Thermostat, thermal cut-out and multi-function safety valve: Crompton and Haier India pages.
- Dripping from the valve while heating is normal, the water expands; the valve must not be blocked; lift its handle once a month, water coming out means it works (Haier India support pages).
- One cup: 15 litres of water from 15 to 60 degrees grow by about 240 ml (density 999.1 and 983.2 kg per cubic metre).
- Steam: water at 150 degrees stays liquid at about 3.8 bar. When the tank opens, 9.4 % of it boils at once: 15 litres give about 1.3 kg, or 2,200 litres of steam. An estimate for the picture, the real temperature at the burst differs.
- Switch off before the bath: advice of a Haryana Police constable and of makers (electric shock).
- Not every geyser valve has a lever; then a mechanic checks it. Dripping that never stops, or never comes, also needs a mechanic.
- Heat in the water and the steam are worked out with `../flow/flow.py`; widths and the bucket under the geyser are for the picture.

1. Voice, relaxed: `python ../voice/talk.py geyser A:12 B:12 C:12 D:12`; check with `../voice/check.py`
2. `python3 align_long.py A=12 B=12 C=12 D=12`, `python3 snap.py`, `python3 fixtimes.py`
3. `python3 sim.py`, blender-python `things.py objects` (big pictures `--samples 24`, `lever,plug` 12)
4. `python3 sound.py`, `python3 film.py ../../out/geyser-short.mp4 --audio audio/mix.wav`
