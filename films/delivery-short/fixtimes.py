"""Hand corrections of word starts (line, word, seconds), read off the loudness of the voice, and a shorter tail. Run once, after align_long.py and snap.py."""
import json
d = json.load(open("audio/words.json")); w = d["words"]
for l, j, a in ((1, 6, 2.50), (1, 7, 2.86), (1, 8, 3.12), (1, 10, 3.52), (3, 7, 11.80), (3, 8, 12.16), (4, 0, 12.97), (4, 1, 13.10), (4, 2, 13.20), (6, 4, 19.78), (7, 7, 25.50), (7, 8, 25.66), (7, 9, 25.98)): q = w[str(l)][j]; q[0] = a; q[1] = max(a + .05, q[1])
w["3"][8][1] = 12.56; d["duration"] = 32.0; json.dump(d, open("audio/words.json", "w"))
