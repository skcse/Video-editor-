"""Narration for the short "Punch EV 3 lakh mehengi... phir bhi sasti!", from the channel owner's idea and script, with real prices of one car. A word is spoken Devanagari; `_` is a space inside one word; `|3` gives the digits a speech checker may write instead."""
RAW = {
    1: "पंच ई_वी, पेट्रोल पंच से, क़रीब तीन|3 लाख|3 महँगी है... फिर भी सस्ती पड़ेगी! कैसे?",
    2: "टॉप मॉडल, ऑन_रोड। दिल्ली में, पेट्रोल ग्यारह|11 लाख,|11 ई_वी तेरह|13.8 लाख|13.8 अस्सी।|13.8 बेंगलुरु में, पेट्रोल ग्यारह|11.8 लाख|11.8 अस्सी,|11.8 और ई_वी पंद्रह|15 लाख!|15",
    3: "अब चलाओ, पाँच|5 साल। पचहत्तर|75000 हज़ार|75000 किलोमीटर।",
    4: "पेट्रोल का ख़र्चा? पाँच|5 लाख|5 से ऊपर! और घर पर ई_वी चार्ज? सिर्फ़ नब्बे|90000 हज़ार!|90000",
    5: "सर्विसिंग भी जोड़ो। तो ई_वी ने बचाए: दिल्ली में, एक|1.4 लाख|1.4 चालीस|1.4 हज़ार!|1.4 बेंगलुरु में, डेढ़|1.5 लाख!|1.5",
    6: "पर रुको! ई_वी सबके लिए नहीं है।",
    7: "घर पर चार्जिंग है, और महीने में बारह|1200 सौ|1200 किलोमीटर से ज़्यादा? ई_वी लो। सात|700 सौ|700 से कम? पेट्रोल ही बेस्ट है!",
    8: "आपका शहर कौन सा है? कमेंट में बताओ!",
}
TAKES = {"A": [1], "B": [2], "C": [3, 4], "D": [5], "E": [6], "F": [7], "G": [8]}
GAPS = {"A": .30, "B": .32, "C": .34, "D": .40, "E": .30, "F": .34}
def words(line): return [((t.split("|") + [""])[0], (t.split("|") + [""])[1], False, 0) for t in RAW[line].split(" ")]
def spoken(line): return " ".join(w[0] for w in words(line)).replace("_", " ")
if __name__ == "__main__": print(sum(len(words(l)) for l in RAW), "words"); [print(l, spoken(l)) for l in RAW]
