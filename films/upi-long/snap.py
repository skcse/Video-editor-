"""Moves a word that starts inside a pause to the moment the sound really begins. python3 snap.py    (after align_long.py, before boxvoice.py)"""
import json, subprocess, numpy as np
d = json.load(open("audio/words.json")); x = np.frombuffer(subprocess.run("ffmpeg -v error -i audio/voice.flac -f f32le -ac 1 -ar 16000 -".split(), capture_output=True, check=True).stdout, np.float32); e = np.sqrt((x[:len(x) // 160 * 160].reshape(-1, 160) ** 2).mean(1)); q = e < .02 * np.percentile(e, 99); i = 0; W = [w for l in sorted(d["words"], key=int) for w in d["words"][l]]
while i < len(q):
    j = i
    while j < len(q) and q[j]: j += 1
    if j - i > 12:
        a, b = i / 100, j / 100
        for w in W:
            if a + .04 < w[0] < b - .01: print(round(w[0], 2), "->", b); w[1] = max(w[1], b + .06); w[0] = b
    i = max(j, i + 1)
json.dump(d, open("audio/words.json", "w"))
