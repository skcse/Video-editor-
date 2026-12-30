"""Narration for the short "Ye car 3 lakh mehengi hai... phir bhi sasti padegi!", from the channel owner's own script, made shorter. A word is spoken Devanagari; `_` is a space inside one word; `|3` gives the digits a speech checker may write instead."""
RAW = {
    1: "ये इलेक्ट्रिक कार, तीन|3 लाख|3 महँगी है... फिर भी सस्ती पड़ेगी! कैसे?",
    2: "पेट्रोल वाली, साढ़े|11.5 ग्यारह|11.5 लाख।|11.5 ई_वी, साढ़े|14.5 चौदह|14.5 लाख।|14.5",
    3: "मान लो, पाँच|5 साल में पचहत्तर|75000 हज़ार|75000 किलोमीटर चले।",
    4: "पेट्रोल का ख़र्चा? पूरे पाँच|5 लाख!|5 और घर पर ई_वी चार्ज? सिर्फ़ नब्बे|90000 हज़ार!|90000",
    5: "सर्विसिंग भी जोड़ो। पेट्रोल, साढ़े|17.5 सत्रह|17.5 लाख।|17.5 ई_वी, पंद्रह|15.8 लाख|15.8 अस्सी|15.8 हज़ार।|15.8 सीधा, एक|1.7 लाख|1.7 सत्तर|1.7 हज़ार|1.7 की बचत!",
    6: "पर रुको! ई_वी सबके लिए नहीं है।",
    7: "घर पर चार्जिंग है, और महीने में बारह|1200 सौ|1200 किलोमीटर से ज़्यादा चलते हो? ई_वी लो। सात|700 सौ|700 से कम? पेट्रोल ही बेस्ट है!",
    8: "आप महीने में कितना चलाते हो?",
}
TAKES = {"A": [1], "B": [2, 3], "C": [4], "D": [5], "E": [6], "F": [7, 8]}
GAPS = {"A": .30, "B": .32, "C": .34, "D": .40, "E": .30}
def words(line): return [((t.split("|") + [""])[0], (t.split("|") + [""])[1], False, 0) for t in RAW[line].split(" ")]
def spoken(line): return " ".join(w[0] for w in words(line)).replace("_", " ")
if __name__ == "__main__": print(sum(len(words(l)) for l in RAW), "words"); [print(l, spoken(l)) for l in RAW]
