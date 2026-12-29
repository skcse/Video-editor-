"""Subtitles for YouTube: the approved Hinglish script, timed by the spoken words. python3 subtitles.py -> ../../out/upi-long.srt"""
import json, pathlib, re, script
src = open("SCRIPT.md").read().split("\n---")[0]; L = [q.strip() for q in src.split("\n") if q.strip() and not q.startswith("#")][1:]
sent = [s.strip() for s in re.findall(r"[^.!?]+(?:\.\.\.|[.!?])+[\"”]?", re.sub(r"(\d)\.(\d)", r"\1·\2", " ".join(L)))]; sent = [s.replace("·", ".") for s in sent]
for q, first in (("Toh bill kaun bharta hai?", "Pehla: sarkar."), ("Toh sahi kaun?", "Ek taraf:")): sent.insert(next(i for i, x in enumerate(sent) if x.startswith(first)), q)      # headings that are spoken
def spoken():
    """(line, first word, last word) of every spoken sentence"""
    out = []
    for l in script.RAW:
        a = 0; w = script.words(l)
        for j, q in enumerate(w):
            if re.search(r"[।?!]$|\.\.\.$", q[0]) or j == len(w) - 1: out.append((l, a, j)); a = j + 1
    return out
if __name__ == "__main__":
    S = spoken(); assert len(S) == len(sent), (len(S), len(sent)); T = json.load(open("audio/words.json"))["words"]; f = lambda t: f"{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d},{int(t%1*1000):03d}"
    C = [];                                      # short sentences share a caption
    for s, (l, a, b) in zip(sent, S):
        t0, t1 = T[str(l)][a][0], T[str(l)][b][1]
        if C and t0 - C[-1][1] < .7 and len(C[-1][2]) + len(s) < 62 and t1 - C[-1][0] < 5.5: C[-1] = (C[-1][0], t1, C[-1][2] + " " + s)
        else: C.append((t0, t1, s))
    o = []
    for i, (a, b, s) in enumerate(C):
        b = min(b + .5, C[i + 1][0] - .04 if i + 1 < len(C) else 1e9); w = s.split(); h = len(s) / 2; k = min(range(1, len(w)), key=lambda q: abs(len(" ".join(w[:q])) - h)) if len(s) > 42 and len(w) > 1 else 0; o.append(f"{i + 1}\n{f(a)} --> {f(b)}\n" + ((" ".join(w[:k]) + "\n" + " ".join(w[k:])) if k else s) + "\n")
    p = pathlib.Path("../../out/upi-long.srt"); p.write_text("\n".join(o)); print(len(o), "captions", p)
