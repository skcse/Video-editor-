"""Join the narration takes and give every script word its real spoken time.
python3 align.py TAKES_DIR A.wav B-3.wav C-3.wav D-3.wav   (each needs a .json of [{text, timestamp}] beside it, from a speech recogniser)"""
import difflib, json, pathlib, re, subprocess, sys, numpy as np
sys.path.insert(0, ".")          # run it from the folder of the film it is for
import script
SR = 48000; d = pathlib.Path(sys.argv[1]); LEAD, GAPS, TAIL = .22, getattr(script, "GAPS", {"A": .42, "B": .45, "C": .5}), 1.1
norm = lambda w: re.sub(r"[^\u0900-\u097F0-9]", "", w).replace("़", "").replace("ँ", "ं").replace("यूं", "यों")
digits = lambda w: re.sub(r"[^0-9]", "", w).rstrip("0")
sim = lambda a, b, cap="": 1. if digits(cap) and digits(cap) == digits(b) else difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()
read = lambda p: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32)
out, words, t0 = [np.zeros(int(LEAD * SR), np.float32)], {}, LEAD
for k, f in zip(script.TAKES, sys.argv[2:]):
    x = read(d / f); a = np.abs(x); on = np.where(a > .02 * a.max())[0]; s, e = max(0, on[0] - int(.03*SR)), min(len(x), on[-1] + int(.12*SR)); x = x[s:e] / np.sqrt((x[a > .03]**2).mean()) * .12
    S = [(l, w[0], w[1]) for l in script.TAKES[k] for w in script.words(l)]; H = [(c["text"], max(0, c["timestamp"][0] - s/SR), (c["timestamp"][1] or len(x)/SR) - s/SR) for c in json.load(open(d / (f + ".json"))) if norm(c["text"])]
    n, m = len(S), len(H); C = np.zeros((n+1, m+1)); B = {}
    for i in range(n+1):
        for j in range(m+1):
            o = [(0, None)] if i == j == 0 else []
            if i and j: q = sim(S[i-1][1], H[j-1][0], S[i-1][2]); o.append((C[i-1, j-1] + (q if q > .4 else -.4), (i-1, j-1)))
            if i: o.append((C[i-1, j] - .3, (i-1, j)))
            if j: o.append((C[i, j-1] - .3, (i, j-1)))
            C[i, j], B[i, j] = max(o, key=lambda z: z[0])
    T = [None] * n; i, j = n, m; bad = []
    while i or j:
        pi, pj = B[i, j]
        if pi < i and pj < j and sim(S[i-1][1], H[j-1][0], S[i-1][2]) > .4: T[i-1] = [H[j-1][1], H[j-1][2]]
        i, j = pi, pj
    for i in range(n):                          # fill the few the recogniser spelled differently
        if T[i] is None:
            bad.append(S[i][1]); l = next((T[q][1] for q in range(i-1, -1, -1) if T[q]), 0); q = next((q for q in range(i+1, n) if T[q]), None); r = T[q][0] if q else len(x)/SR; g = (q or n) - i; T[i] = [l, l + (r - l) / max(1, g)]
    print(k, f"{len(x)/SR:.1f}s matched {n-len(bad)}/{n}", bad)
    for (l, *_), (a, b) in zip(S, T): words.setdefault(l, []).append([round(t0 + a, 3), round(t0 + max(b, a + .05), 3)])
    g = np.zeros(int(GAPS.get(k, 0) * SR), np.float32); out += [x, g]; t0 += (len(x) + len(g)) / SR
v = np.concatenate(out + [np.zeros(int(TAIL * SR), np.float32)]); D = len(v) / SR
pathlib.Path("audio").mkdir(exist_ok=True); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "audio/voice.flac"], input=(v / np.abs(v).max() * .9).astype(np.float32).tobytes(), check=True)
json.dump({"words": words, "duration": round(D, 3)}, open("audio/words.json", "w")); print("total", round(D, 1), "s")
