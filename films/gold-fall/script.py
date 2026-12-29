"""Narration for the short "Jang chhid gayi... aur sona gir gaya!". A word is spoken Devanagari; `|9` gives the digits a speech checker may write instead."""
RAW = {
    1: "जंग छिड़ गई... और सोना गिर गया!",
    2: "उल्टा होना चाहिए था ना? डर लगे, तो लोग सोना ख़रीदते हैं।",
    3: "डॉमिनो देखो। जंग हुई, तो तेल महँगा। तेल महँगा, तो सब महँगा। महँगाई रोकने को... ब्याज बढ़ा!",
    4: "और सोना, ब्याज से डरता है। क्योंकि सोना... ब्याज देता ही नहीं!",
    5: "नतीजा? दस|10 ग्राम सोना, एक|1.8 लाख|1.8 अस्सी|1.8 हज़ार|1.8 से गिरकर, क़रीब एक|1.25 लाख|1.25 पच्चीस|1.25 हज़ार!|1.25",
    6: "पर एक राज़ है: दुनिया के सरकारी बैंक, चुपचाप सोना ख़रीद रहे हैं!",
    7: "अब आप बताओ: सोना अभी लोगे? या रुकोगे?",
}
TAKES = {"A": [1], "B": [2], "C": [3], "D": [4], "E": [5], "F": [6, 7]}
GAPS = {"A": .30, "B": .30, "C": .36, "D": .36, "E": .40}
def words(line): return [((t.split("|") + [""])[0], (t.split("|") + [""])[1], False, 0) for t in RAW[line].split(" ")]
def spoken(line): return " ".join(w[0] for w in words(line)).replace("_", " ")
if __name__ == "__main__": print(sum(len(words(l)) for l in RAW), "words"); [print(l, spoken(l)) for l in RAW]
