# ATM ne ₹10,000 kaate... note nahi aaye!

What the bank owes you when an ATM takes the money but gives no notes. Facts and sources: `SCRIPT.md`.

1. Voice, the relaxed one: `python ../voice/talk.py atm A:12 B:12 C:12 D:12`; check with `../voice/check.py`
2. `python3 align_long.py A=12 B=12 C=12 D=12`, `python3 snap.py`, `python3 fixtimes.py` (keeps pauses up to .7 s, so it sounds like talk)
3. `python3 screen.py`, `blender-python things.py objects`, `blender-python opening.py cinema`. Copy `rupee/`, `bank.png`, `wallet.png` (emi), `bundle.png` (upi-long), `gavel.png`, `block.png` (vault) and `policecap.png` (natwarlal) into `objects/`
4. `python3 sound.py`, `python3 film.py ../../out/atm-short.mp4 --audio audio/mix.wav`

`yaad()` in `../upi-long/wide.py` draws the YAAD RAKHO card; every new useful film ends with it.
