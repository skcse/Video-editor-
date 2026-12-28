# Sone ka rate roz kaun tay karta hai? (Aisa Kyun?)

A one-minute vertical video at 60 pictures a second. Realistic 3D objects on rich plain colours, very large
words, and a dark film-like opening. Everything is made from Python; no stock pictures, clips or sounds.

```bash
pip install bpy skia-python numpy scipy opencv-python pillow    # bpy is Blender as a Python package
python3 ../plassey/align.py TAKES a.wav b.wav && python3 settle.py   # only after a new voice recording
python3 models.py objects                  # photographs every object on a clear background
python3 opening.py cinema                  # the dark opening: gold, five hats, a door closing
python3 sound.py                           # music and effects, made from scratch
python3 film.py out.mp4 --audio audio/mix.wav
python3 film.py sheet.jpg --still 3,8.5,20 # look at a few moments first
```

- `script.py`: the words. `audio/words.json`: when each one is spoken.
- `models.py`: the objects (gold bar, hat, phone, flag, London, desks, globe, coin, scales, stamp, Gateway of India, jewellery, plane...). Reuse them.
- `motion.py`: the engine: colours, giant words, circles, chalk drawings, the moves between scenes. Reuse it for the next videos.
- `film.py`: the 24 scenes. Every move is tied to a spoken word, not to a second.

The narrator is an invented AI voice (VoxCPM2, Apache 2.0), not a copy of any real person.
Font: Inter Tight (SIL Open Font License 1.1, `fonts/OFL.txt`), Latin and Latin Extended files joined into one.
Coastlines: Natural Earth (public domain) through `world-atlas`. No country borders are drawn.
The men in the opening are faceless on purpose; no real person is shown.

## Rules this film follows

Taken from reading two open animation skills (`Vincentwei1021/video-shotcraft`, `remi-kailli/blender-procedural-animation-skill`; ideas only, no code copied):
one hero object per scene; the key word or number stays still long enough to read; things speed up and slow down, never one flat
speed; glow only on the two or three biggest words; whole-picture shakes at most three times; effects sound like the real object.

## Where the facts come from

I could read search extracts of these, not the full articles.

| In the video | Source |
|---|---|
| 1919, five London firms, a closed room, a phone and a small flag for each; no price while a flag is up | LBMA, Alchemist issue 17, "The London Gold Fix"; Rothschild Archive, "Flag from the Gold Fixing Room, New Court" |
| Now a computer auction, twice a day, 10:30 and 3:00 London time, in dollars | LBMA Gold Price, run by ICE Benchmark Administration since 20 March 2015 |
| Import tax 15% | Raised from 6% on 13 May 2026 (10% customs + 5% cess): CNBC and World Gold Council, May 2026 |
| GST 3% | World Gold Council; TaxGuru |
| ₹100 becomes ₹118 | Worked out: 100 x 1.15 x 1.03 = 118.45. Before the making charge |
| A Mumbai body asks big dealers and publishes a daily rate | India Bullion and Jewellers Association (IBJA); secondary sources agree |

Simplified on purpose: the phones and flags came in over the years, not all on the first day of 1919; the market
price can sit a little above or below "world price plus tax"; the price board and the trading screen show made-up
numbers. The import tax can change, so check it before making a follow-up.
