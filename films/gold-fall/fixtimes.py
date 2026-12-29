"""A shorter tail and one word start, read off the loudness of the voice. Run once, after align_long.py and snap.py."""
import json
d = json.load(open("audio/words.json")); d["words"]["2"][8][0] = 5.74; d["duration"] = 32.5; json.dump(d, open("audio/words.json", "w"))
