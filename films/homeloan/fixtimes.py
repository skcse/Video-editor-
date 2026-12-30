"""Hand corrections of word starts (line, word, seconds), then every pause longer than KEEP seconds is cut down to KEEP in the voice, and the word times move with it.
After the result a breath is added, so that it can be read. Run once, after align_long.py and snap.py."""
import json, subprocess, numpy as np
KEEP, SR = .34, 48000
HOLD = {6: .60}                                       # line: seconds the picture stays longer after it
d = json.load(open("audio/words.json")); w = d["words"]
FIX = ((2, 8, 8.76), (3, 5, 11.58), (3, 6, 12.18), (3, 7, 12.58), (4, 9, 19.47), (4, 17, 22.24), (6, 6, 30.56), (6, 10, 32.50), (6, 11, 32.72), (6, 16, 35.06), (6, 17, 35.32))      # (line, word, seconds)
for l, j, a in FIX: q = w[str(l)][j]; q[0] = a; q[1] = max(a + .05, q[1])
x = np.frombuffer(subprocess.run(f"ffmpeg -v error -i audio/voice.flac -f f32le -ac 1 -ar {SR} -".split(), capture_output=True, check=True).stdout, np.float32); h = SR // 50; e = 20 * np.log10(np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1)) + 1e-6); q = e < -44; cuts = []; i = 0
while i < len(q):
    j = i
    while j < len(q) and q[j]: j += 1
    if (j - i) / 50 > KEEP + .06 and i > 0 and j < len(q): m = (i / 50 + j / 50) / 2; g = (j - i) / 50 - KEEP; cuts.append((m - g / 2, m + g / 2))
    i = max(j, i + 1)
def new(t): return round(t - sum(min(max(0, t - a), b - a) for a, b in cuts), 3)
out, p = [], 0
for a, b in cuts: out.append(x[int(p * SR):int(a * SR)]); p = b
out.append(x[int(p * SR):]); y = np.concatenate(out)
for l in w: w[l] = [[new(a), new(b)] for a, b in w[l]]
for l, z in HOLD.items():
    a = (w[str(l)][-1][1] + w[str(l + 1)][0][0]) / 2; y = np.concatenate([y[:int(a * SR)], np.zeros(int(z * SR), np.float32), y[int(a * SR):]])
    for k in w:
        if int(k) > l: w[k] = [[round(p_ + z, 3), round(q_ + z, 3)] for p_, q_ in w[k]]
last = max(v[-1][1] for v in w.values()); d["duration"] = round(last + 1.05, 2); json.dump(d, open("audio/words.json", "w")); subprocess.run(f"ffmpeg -y -v error -f f32le -ar {SR} -ac 1 -i - audio/voice.flac".split(), input=y.astype(np.float32).tobytes(), check=True); print(len(cuts), "pauses shortened by", round(sum(b - a for a, b in cuts), 1), "s; film", d["duration"], "s")
