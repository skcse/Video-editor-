"""Makes the words "aath sau rupaye prapt hue" sound as if the little box says them: small speaker, slight echo.
python3 boxvoice.py    (run once, after settle.py and any hand corrections)"""
import json, pathlib, re, subprocess, numpy as np, script
from scipy.signal import butter, sosfilt
H = pathlib.Path("audio"); d = json.load(open(H / "words.json")); assert not d.get("boxed"), "already done"
sr = 48000; x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", H / "voice.flac", "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"], capture_output=True, check=True).stdout, np.float32).astype(float).copy()
n = lambda s: re.sub(r"[^\u0900-\u097F]", "", s)
for l in (7, 29, 50):
    ws = [n(q[0]) for q in script.words(l)]; i = ws.index("आठ"); j = next(k for k in range(i, len(ws)) if ws[k].startswith("हुए")); T = d["words"][str(l)]; a = int((T[i][0] - .04) * sr); b = int(min(T[j][1] + .10, T[j + 1][0] - .02 if j + 1 < len(T) else 1e9) * sr); s = x[a:b].copy(); r = np.sqrt((s ** 2).mean())
    y = sosfilt(butter(4, [380, 3600], "band", fs=sr, output="sos"), s); y = np.tanh(y / (np.abs(y).max() + 1e-9) * 2.6); y += .35 * sosfilt(butter(2, [900, 1500], "band", fs=sr, output="sos"), y); e = int(.045 * sr); z = y.copy(); z[e:] += .22 * y[:-e]; z *= r * 1.12 / np.sqrt((z ** 2).mean()); f = int(.02 * sr); w = np.ones(len(z)); w[:f] = np.linspace(0, 1, f); w[-f:] = np.linspace(1, 0, f); x[a:b] = x[a:b] * (1 - w) + z * w; print(l, round(a / sr, 2), round(b / sr, 2))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "1", "-ar", str(sr), "-i", "-", H / "voice.flac"], input=x.astype(np.float32).tobytes(), check=True); d["boxed"] = True; json.dump(d, open(H / "words.json", "w"))
