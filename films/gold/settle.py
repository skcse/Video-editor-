"""Speech checkers often start a word inside the pause before it. Move such starts to where the sound really begins.
python3 settle.py    (run once, after ../plassey/align.py)"""
import json, pathlib, subprocess, numpy as np
H = pathlib.Path(__file__).resolve().parent / "audio"; d = json.load(open(H / "words.json")); SR = 16000
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", H / "voice.flac", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32)
h = SR // 100; e = np.array([np.sqrt((x[i:i+h] ** 2).mean()) for i in range(0, len(x) - h, h)]); quiet = e < .06 * np.percentile(e, 95); W = [w for l in sorted(d["words"], key=int) for w in d["words"][l]]
for k, w in enumerate(W):
    a, b = int(w[0] * 100), int((W[k + 1][0] if k + 1 < len(W) else w[1]) * 100); best = None; run = 0
    for i in range(max(0, a - 6), max(a + 1, b - 8)):
        run = run + 1 if quiet[i] else 0
        if run >= 10 and i - run < a + 45: best = i + 1
    if best and (~quiet[best:b]).sum() > max(6, 1.5 * (~quiet[a:best]).sum()) and best / 100 > w[0] + .05:   # only if the word itself comes after the pause
        print(f"{w[0]:.2f} -> {best / 100:.2f}"); w[0] = best / 100; w[1] = max(w[1], w[0] + .08)
d["duration"] = round(W[-1][1] + 1.9, 2)       # time to read the end card
json.dump(d, open(H / "words.json", "w"))
