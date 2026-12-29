"""Hand corrections of word starts (line, word, seconds): short words the checker placed inside the pause before them. Run once, after settle.py."""
import json
d = json.load(open("audio/words.json")); w = d["words"]
for l, j, a in ((1, 3, 1.95), (1, 4, 2.09), (2, 16, 9.53), (2, 17, 9.65), (8, 0, 34.67), (8, 1, 34.80)): q = w[str(l)][j]; q[0] = a; q[1] = max(a + .05, q[1])
json.dump(d, open("audio/words.json", "w"))
