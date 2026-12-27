# Plassey: the battle that was bought

A 66-second vertical film. One camera moves over real paintings and a real battle map.

It runs on the [cinematic-skill](https://github.com/Moh4696/cinematic-skill) film engine (MIT, not copied here).

```bash
git clone https://github.com/Moh4696/cinematic-skill
export CINEMATIC_FILM=$PWD/cinematic-skill/skills/cinematic-film/scripts
pip install skia-python numpy pillow scipy opencv-python-headless
python3 render.py --cues && python3 sound.py                  # effects list, then the soundtrack
python3 render.py --out ../../out/plassey-short.mp4 --audio audio/mix.wav
```

- `script.py`: the words, and which of them light up on screen.
- `scene.py`: what happens when. Everything is tied to spoken words, not to seconds.
- `parts.py`: cut-out figures, armies, coin, rain, captions.
- `sound.py`: makes all music and effects from scratch.
- `align.py`: joins the voice recordings and finds the time of every word. To use a new voice, run this again.
- `prep.py`: how the pictures were cropped and the figures outlined.
- `credits.md`: every picture, its artist and its licence.

The narrator is an invented AI voice (VoxCPM2, Apache 2.0), not a copy of any real person.
