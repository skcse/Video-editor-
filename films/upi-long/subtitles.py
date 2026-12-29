"""Subtitles for YouTube, from the word times. python3 subtitles.py -> ../../out/upi-long-hinglish.srt"""
import json, pathlib, re, script
T = json.load(open("audio/words.json"))["words"]; src = open("SCRIPT.md").read().split("\n---")[0]
L = [q.strip() for q in src.split("\n") if q.strip() and not q.startswith("#")][1:]      # the lines the owner approved
f = lambda t: f"{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d},{int(t%1*1000):03d}"
text = " ".join(L); text = re.sub(r"\s+", " ", text); sent = re.findall(r"[^.!?]+(?:\.\.\.|[.!?])+[\"”]?", text); hs = []
for l in script.RAW:                             # spoken sentences with their times
    w = script.words(l); cur = []
    for j, q in enumerate(w):
        cur.append(j)
        if re.search(r"[।?!]$|\.\.\.$", q[0]): hs.append((T[str(l)][cur[0]][0], T[str(l)][cur[-1]][1])); cur = []
    if cur: hs.append((T[str(l)][cur[0]][0], T[str(l)][cur[-1]][1]))
print(len(sent), "written sentences,", len(hs), "spoken sentences")
if __name__ == "__main__":
    for i, s in enumerate(sent): print(i, s.strip(), "|", [round(x, 1) for x in hs[i]] if i < len(hs) else "")
