"""Hand corrections of word starts (line, word, seconds), read off the loudness of the voice, and a shorter tail. Run once, after align_long.py and snap.py."""
import json
d = json.load(open("audio/words.json")); w = d["words"]
for l, j, a in ((3, 3, 8.08), (5, 6, 16.74), (6, 8, 20.64), (6, 9, 20.86)): q = w[str(l)][j]; q[0] = a; q[1] = max(a + .05, q[1])
d["duration"] = 33.5; json.dump(d, open("audio/words.json", "w"))
