# Brake fail. Ab TUM?

The first film of the third format in `IDEAS.md` ("Agar TUM hote?").

**Steps and sources**
- Pump the pedal, also with ABS; engine braking with lower gears; parking brake, let go for a moment if the car skids; look for an open place, you can still steer: Rhode Island DMV driver's manual, "Total Brake Failure" (dmv.ri.gov/node/1246); South Australia, footbrake failure (dit.sa.gov.au/ontherighttrack). Amar Ujala and Navbharat Live give the same steps in Hindi.
- Do not switch the engine off before the car has stopped, the steering can lock. Handbrake never with a jerk: the back wheels lock and the car spins.
- After stopping, do not drive on, even if the brakes seem to work again (RACV).
- Never downhill in neutral: then the brakes do all the work and can overheat (Georgia driver's manual on mountain driving; Hyogo police).

**Speed on screen** is worked out in `ghat.py`: a 6 % slope, rolling and air drag, engine braking of 0.12, 0.75 and 1.55 m/s2 in 4th, 3rd and 2nd gear, and a handbrake of about 2 m/s2. It is an example, not a promise.

1. Voice, relaxed: `python ../voice/talk.py brake A:12 B:12 C:12 D:12`; check with `../voice/check.py`
2. `python3 align_long.py`, `python3 snap.py`, `python3 fixtimes.py`
3. `blender-python things.py objects` (pedals, gear lever, handbrake, hazard button)
4. `python3 sound.py`, `python3 film.py ../../out/brake-short.mp4 --audio audio/mix.wav`
