"""Joins the voice parts and gives every spoken word its time, for a film with many parts.
python3 align_long.py [KEY=SEED ...]     uses takes/KEY-*.wav (the only one, or the seed you name) and the .wav.json from ../voice/check.py"""
import glob, json, os, pathlib, re, subprocess, sys, script
pick = dict(a.split("=") for a in sys.argv[1:]); D = pathlib.Path("takes/al"); D.mkdir(exist_ok=True); fs = []
AL = {"flight": "फ्लाइट", "cancel": "कैंसिल", "sandwich": "सैंडविच", "refund": "रिफंड", "hotel": "होटल", "airline": "एयरलाइन", "air": "एयर", "late": "लेट", "save": "सेव", "airport": "एयरपोर्ट", "seva": "सेवा", "sewa": "सेवा", "airsewa": "एयरसेवा", "airseva": "एयरसेवा", "emi": "ईएमआई", "sip": "एसआईपी", "extra": "एक्स्ट्रा", "home": "होम", "bonus": "बोनस", "phone": "फोन", "salary": "सैलरी", "return": "रिटर्न", "same": "सेम", "percent": "परसेंट", "upi": "यूपीआई", "npci": "एनपीसीआई", "qr": "क्यूआर", "rbi": "आरबीआई", "atm": "एटीएम", "sms": "एसएमएस", "app": "ऐप", "apps": "ऐप्स", "pin": "पिन", "loan": "लोन", "phonepe": "फोनपे", "paytm": "पेटीएम", "ads": "ऐड्स", "computer": "कंप्यूटर", "code": "कोड", "cash": "कैश", "tax": "टैक्स", "card": "कार्ड", "credit": "क्रेडिट", "bank": "बैंक", "free": "फ्री", "system": "सिस्टम", "payment": "पेमेंट", "post": "पोस्ट", "office": "ऑफिस", "remote": "रिमोट", "message": "मैसेज", "scan": "स्कैन", "fraud": "फ्रॉड", "customer": "कस्टमर", "care": "केयर", "zero": "जीरो", "%": "परसेंट"}
for k in script.TAKES:
    c = [f"takes/{k}-{pick[k]}.wav"] if k in pick else sorted(glob.glob(f"takes/{k}-*.wav")); assert len(c) == 1, (k, c); n = os.path.basename(c[0]); j = json.load(open(c[0] + ".json"))
    for q in j:
        w = q["text"].strip(" ,.?!।:").lower()
        if w in AL: q["text"] = AL[w]
    json.dump(j, open(D / (n + ".json"), "w")); (D / n).unlink(missing_ok=True); os.symlink(os.path.abspath(c[0]), D / n); fs.append(n)
subprocess.run([sys.executable, "../plassey/align.py", str(D), *fs], check=True); subprocess.run([sys.executable, "../gold/settle.py"], check=True)
