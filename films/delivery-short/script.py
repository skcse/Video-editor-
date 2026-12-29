"""Narration for the short "Aapne doodh mangaya... company ko ₹79 ka nuksaan!". A word is spoken Devanagari; `|79` gives the digits a speech checker may write instead."""
RAW = {
    1: "आपने दूध मँगाया... और कंपनी को सेवेंटी|79 नाइन|79 रुपये का नुक़सान!",
    2: "आपने दिए, तीन|390 सौ|390 नब्बे।|390 सामान ख़रीदकर, कंपनी के पास बचे... बहत्तर!|72",
    3: "पर एक ऑर्डर का पूरा ख़र्चा? एक|151 सौ|151 इक्यावन!|151",
    4: "फिर भी वो ख़ुश है। क्यों?",
    5: "क्योंकि वो दूध नहीं बेच रही। वो आपकी आदत ख़रीद रही है!",
    6: "अब धनिया भी ऑनलाइन! ऐप खोलो, सबसे ऊपर कौन? जिसने पैसे दिए!",
    7: "सिर्फ़ ऐड्स से, एक|1 साल में, सोलह|1636 सौ|1636 छत्तीस|1636 करोड़!",
    8: "अब बताओ: हर डिलीवरी पर पचास|50 रुपये लगें, तब भी मँगाओगे?",
}
TAKES = {"A": [1], "B": [2], "C": [3, 4], "D": [5], "E": [6], "F": [7], "G": [8]}
GAPS = {"A": .30, "B": .36, "C": .30, "D": .36, "E": .34, "F": .40}
def words(line): return [((t.split("|") + [""])[0], (t.split("|") + [""])[1], False, 0) for t in RAW[line].split(" ")]
def spoken(line): return " ".join(w[0] for w in words(line)).replace("_", " ")
if __name__ == "__main__": print(sum(len(words(l)) for l in RAW), "words"); [print(l, spoken(l)) for l in RAW]
