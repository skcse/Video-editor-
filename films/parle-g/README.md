# Parle-G ka packet chhota kyun hua? (Aisa Kyun?)

A 57-second vertical video in a clay-animation look, made with Blender from Python.

```bash
pip install bpy skia-python numpy scipy pillow            # bpy is Blender as a Python package
python3 film.py frames 648 6                              # 15 pictures a second; safe to stop and restart
python3 sound.py                                          # music and effects, made from scratch
python3 finish.py frames out.mp4 --audio audio/mix.wav    # captions, end card, final video
```

- `script.py`: the words, and which ones light up on screen.
- `toon.py`: the character kit (hero, boss, shopkeeper, customers) and props. Reuse it for the next videos.
- `film.py`: the 13 scenes. Every action is tied to a spoken word, not to a second.
- `../plassey/align.py`, run from this folder, joins new voice recordings and finds the time of each word.

The packet is a simple drawing with the brand's name on it. It does not use the company's logo or artwork.
The narrator is an invented AI voice (VoxCPM2, Apache 2.0), not a copy of any real person.
Font: Baloo 2 (SIL Open Font License 1.1), https://github.com/google/fonts/tree/main/ofl/baloo2

## Where the facts come from

I could read search extracts of these, not the full articles.

| In the video | Source |
|---|---|
| 2004: ₹4 to ₹4.50 for the 100 g pack, sales down over 40% in six months, undone | Pricing case study 910A22, "Parle-G"; Business Standard, "Price warrior", 2009 (rise undone after sales fell and customers wrote in to protest; no percentage in the extract) |
| 100 g, then 88 g, then 82.5 g | The same case study and copies of it |
| 55 g by 2022; ₹4 until 2021, then ₹5 | Outlook Business, "₹5, ₹10 Pack Maths No Longer Adds Up For FMCG Majors" |
| ₹40 a kilo, then over ₹90 | Worked out: ₹4 / 100 g = ₹40; ₹5 / 55 g = ₹90.9 |

Later changes are not in the video: about ₹4.45 after the September 2025 tax cut, and an 11% smaller
pack reported in December 2026 (Business Today, quoting BNP Paribas).
