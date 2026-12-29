"""Hand corrections of word starts (line, word, seconds), found by listening. Run once, after settle.py and before hold.py."""
import json
d = json.load(open("audio/words.json")); w = d["words"]
for l, j, a in ((1, 5, 3.09), (2, 2, 5.18), (3, 9, 13.14), (3, 12, 14.14), (4, 0, 14.87), (4, 1, 15.0), (5, 2, 23.15), (6, 6, 29.36)): q = w[str(l)][j]; q[0] = a; q[1] = max(a + .05, q[1])
json.dump(d, open("audio/words.json", "w"))
