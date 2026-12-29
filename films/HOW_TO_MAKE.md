# How to make a new video (works on a Mac too)

Look at `films/emi` first: it is the newest film and the best one to copy the structure from. Topics and facts: `NEXT_VIDEOS.md`. Titles and descriptions: `YOUTUBE.md`.

## Set up once
Needs about 15 GB free, `ffmpeg`, and Python 3.13. Three separate environments:
- pictures: `pip install skia-python numpy scipy`
- 3D: `pip install bpy==5.3.1 numpy`
- voice: `pip install voxcpm==2.0.3 transformers librosa soundfile torch` (downloads about 6 GB of models on first use)

The 3D code uses the processor by default. On an Apple chip, try the graphics chip: set Cycles' `compute_device_type` to `METAL`, enable the device, and set `scene.cycles.device = "GPU"`. Do one quick test picture and compare both the time and the look before a full run.
The voice model is heavy. With 8 GB of memory, close other apps and record one part at a time. Not tested on a Mac yet.

## Steps for a film called NAME
1. Make `films/NAME/script.py` (copy the format from `films/vault`; about 110 to 135 words, 45 to 55 seconds). Copy `.gitignore` too.
2. `python films/voice/say.py NAME A:3 B:5 C:5 D:3`, then `python films/voice/check.py films/NAME/takes/*.wav`. Record a part again with another number if a word is wrong or the tone jumps.
3. Inside `films/NAME`: `python ../plassey/align.py takes A-3.wav B-5.wav C-5.wav D-3.wav`, then `python ../gold/settle.py`. Look over the word times.
4. `things.py` (3D objects) and `opening.py` (one or two short film-like shots). Use `--quick` first.
5. `film.py OUT.jpg --still 1,2,3` for previews; fix overlaps before the full render.
6. `sound.py` for music and effects (`python3 ../voice/cover.py` lists word starts hidden by an effect), then `film.py ../../out/NAME-short.mp4 --audio audio/mix.wav`.
7. Check: every word right, no black or frozen parts, text readable on a phone, loudness near -14.5 LUFS.
8. Add a `README.md` with sources and a section in `YOUTUBE.md`.

Run one heavy step at a time.

## House style
- One realistic 3D object per idea on a rich plain colour, very big words arriving with the voice, a film-like opening. No cartoon people, little glow.
- Strong question or surprise in the first two seconds.
- No "next video" card at the end; finish on the story's last line or a question.
- Say clearly what is legend, estimate or fact. No investment advice.

## Long videos (wide screen)
Copy `films/upi-long`. It has the wide-screen engine (`wide.py`), word times by the word itself (`A(12, "डब्बा")`), chapters, subtitles and a thumbnail.
- One job at a time: the voice slows to a quarter of its speed when something else renders, and the word checker and the voice model together run out of memory.
- The voice program needs more memory with every part it records and is killed after about 13 parts. Record at most 5 parts per run, and count the files afterwards.
- `wide.py` also holds the shared scene tools (scene, item, chapter, pushed, says, arrow, dial, Shot) and `tune.py` the shared music. `films/delivery-long` uses them, so copy that film for the next one.
- Say numbers that sound alike in English: "unyaasi" (79) is heard as "navaasi" (89), so the voice says "seventy nine". "App se" is heard as "aap se"; use another word there.
- After joining the voice, look for words that are almost silent (`patch.py` shows how to put one in again) and for words marked before a pause (`snap.py`).
- Keep loud effects off spoken numbers. Listen to the finished mix part by part.
- Every scene gets a very slow camera push (`push` in `film.py`), so no picture stands still. Keep words 60 pixels from the edge.
- Times for 5 minutes: voice about 2 hours, film-like opening 30 minutes, full render 30 minutes.
