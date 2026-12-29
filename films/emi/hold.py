"""A half-second pause after "...kahan se hai?", so the pile of coins and the question can be seen.
python3 hold.py    (run once, after settle.py and the hand corrections)"""
import json, pathlib, subprocess, numpy as np
H = pathlib.Path("audio"); d = json.load(open(H / "words.json")); PAUSE = .50
assert not d.get("held"), "already done"
sr = int(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=sample_rate", "-of", "csv=p=0", H / "voice.flac"], capture_output=True, text=True, check=True).stdout)
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", H / "voice.flac", "-f", "f32le", "-ac", "1", "-"], capture_output=True, check=True).stdout, np.float32).copy()
a, b = d["words"]["1"][-1][0] + .12, d["words"]["2"][0][0]; w = sr // 50; i = min(range(int(a * sr), int(b * sr) - w, w // 4), key=lambda k: (x[k:k + w] ** 2).mean()) + w // 2
f = min(w // 2, 400); x[i - f:i] *= np.linspace(1, 0, f); x[i:i + f] *= np.linspace(0, 1, f)
y = np.concatenate([x[:i], np.zeros(int(PAUSE * sr), np.float32), x[i:]])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "1", "-ar", str(sr), "-i", "-", H / "voice.flac"], input=y.tobytes(), check=True)
for l, W in d["words"].items():
    if int(l) > 1: [q.__setitem__(slice(0, 2), [round(q[0] + PAUSE, 3), round(q[1] + PAUSE, 3)]) for q in W]
d["duration"] = round(d["duration"] + PAUSE, 2); d["held"] = True; json.dump(d, open(H / "words.json", "w")); print("pause put at", round(i / sr, 3), "now", d["duration"], "s")
