"""Puts in two words that the voice had swallowed ("Pehla", "Do"), recorded again on their own: takes/fix-1.wav, takes/fix-2.wav.
python3 patch.py    (once, after snap.py and before boxvoice.py)"""
import json, pathlib, subprocess, numpy as np
H = pathlib.Path("audio"); d = json.load(open(H / "words.json")); w = d["words"]; assert not d.get("patched"), "already done"; sr = 48000
rd = lambda p: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"], capture_output=True, check=True).stdout, np.float32).astype(float).copy()
x = rd(H / "voice.flac"); rms = lambda s: np.sqrt((s[np.abs(s) > .1 * np.abs(s).max()] ** 2).mean())
for f, l, nxt, gap in (("takes/fix-1.wav", 21, 1, .10), ("takes/fix-2.wav", 31, 1, .36)):
    s = rd(f); on = np.where(np.abs(s) > .03 * np.abs(s).max())[0]; s = s[max(0, on[0] - 480):on[-1] + 1200]; a, b = w[str(l)][0][0], w[str(l)][nxt][0]; ref = x[int(b * sr):int((b + .5) * sr)]; s *= rms(ref) / rms(s) * 1.0; k = 480; s[:k] *= np.linspace(0, 1, k); s[-k:] *= np.linspace(1, 0, k)
    i1 = int((b + .02) * sr); i0 = int((a - .05) * sr); st = max(i0, i1 - int(gap * sr) - len(s)); x[i0:int((b - .02) * sr)] *= 0; x[st:st + len(s)] += s; w[str(l)][0] = [round(st / sr + .01, 3), round((st + len(s)) / sr, 3)]; print(f, "at", round(st / sr, 2), "to", round((st + len(s)) / sr, 2), "next word", b)
for l, j, a in ((17, 14, 90.02), (17, 15, 90.20)): w[str(l)][j][0] = a; w[str(l)][j][1] = a + .15
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "1", "-ar", str(sr), "-i", "-", H / "voice.flac"], input=x.astype(np.float32).tobytes(), check=True); d["patched"] = True; json.dump(d, open(H / "words.json", "w"))
