"""Moves words that the checker marked too early (inside, or just before, a real silence) to the moment their sound begins.
python3 snap.py    (after align_long.py, before patch.py and boxvoice.py)"""
import json, re, subprocess, numpy as np, script
SKIP = {(21, 0), (31, 0)}                        # said too softly by the voice; recorded again, see patch.py
d = json.load(open("audio/words.json")); w = d["words"]; x = np.frombuffer(subprocess.run("ffmpeg -v error -i audio/voice.flac -f f32le -ac 1 -ar 16000 -".split(), capture_output=True, check=True).stdout, np.float32)
e = 20 * np.log10(np.sqrt((x[:len(x) // 160 * 160].reshape(-1, 160) ** 2).mean(1)) + 1e-6); q = e < -46; P = []; i = 0; n = 0
while i < len(q):
    j = i
    while j < len(q) and q[j]: j += 1
    if j - i >= 16: P.append((i / 100, j / 100))
    i = max(j, i + 1)
for l in sorted(w, key=int):
    W = w[l]; S = script.words(int(l))
    for j, k in enumerate(W):
        if (int(l), j) in SKIP: continue
        for a, b in P:
            if a - .09 <= k[0] < b - .02 and not (k[0] < a and re.search(r"[।?!,.:]$", S[j][0])):
                m = [i for i in range(j, len(W)) if W[i][0] < b + .02]; nx = next((W[i][0] for i in range(m[-1] + 1, len(W))), b + .6); g = min(.17, max(.05, (nx - b) / len(m))); n += 1; print(f"{l}:{j} {S[j][0]} {k[0]:.2f} -> {b:.2f}" + (f" (+{len(m) - 1})" if len(m) > 1 else ""), end=" | ")
                for h, i in enumerate(m): W[i][0] = round(b + h * g, 3); W[i][1] = max(W[i][1], W[i][0] + .05)
                break
json.dump(d, open("audio/words.json", "w")); print("\n", n, "words moved")
