# UPI free hai... toh kamaata kaun hai?

The first long, wide-screen video for "Aisa Kyun?". About 5 minutes, one ₹800 payment followed all the way. The script (approved by the channel owner) and all sources are in `SCRIPT.md`.

## Make it again
1. `python3 screens.py`, then `blender-python things.py objects`. Copy the reused objects into `objects/`: shop, safe, wallet, bank, lens, `rupee/` (emi), bagfront, bagback (emi2), stamp, clock (gold), laptop (pizza), padlock (vault), `press/` (zimbabwe)
2. Voice: `python ../voice/say.py upi-long A:12 B:5 ...` one job at a time, then `python ../voice/check.py takes/X.wav`
3. `python3 align_long.py` (joins the parts, word times), then `python3 snap.py` (words that began inside a pause), `python3 patch.py` (two swallowed words) and `python3 boxvoice.py` (the talking box). Seeds used: A 12, D 12, E 12, F 7, G 12, I 12, S 12, X 12, all others 5
4. `blender-python opening.py cinema` (needs the word times)
5. `python3 sound.py`, then `python3 film.py OUT.mp4 --audio audio/mix.wav --jobs 4`
6. `python3 subtitles.py` (SRT files for YouTube), `python3 thumb.py` (thumbnail)

## Files
- `wide.py`: the shared motion engine set up for 1920 x 1080, with panels, plates, sound rings, calendar pages. Use it for the next long video.
- `film.py`: `A(line, "spoken word")` gives the time of a word, so scenes never depend on counting words.
- `sound.py`: one tune that changes in every chapter.

## Care
- The UPI fee news (section 6 of the script) can change any day. Check it before uploading.
- PhonePe, Paytm, RBI and NPCI are named with public figures; no logo, app screen or note design is copied. QR patterns are random and cannot be scanned.
