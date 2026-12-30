"""Narration for the short "Punch EV 3 lakh mehengi... phir bhi sasti!", from the channel owner's idea and script, with real prices of one car. A word is spoken Devanagari; `_` is a space inside one word; `|3` gives the digits a speech checker may write instead."""
RAW = {
    1: "पंच ई_वी, पेट्रोल पंच से, क़रीब तीन|3 लाख|3 महँगी है... फिर भी सस्ती पड़ेगी! कैसे?",
    2: "दोनों के टॉप मॉडल लो। पेट्रोल पंच: ग्यारह|11 लाख।|11 पंच ई_वी: तेरह|13.8 लाख|13.8 अस्सी|13.8 हज़ार।|13.8",
    3: "अब चलाओ, पाँच|5 साल। पचहत्तर|75000 हज़ार|75000 किलोमीटर।",
    4: "पेट्रोल का ख़र्चा? पूरे पाँच|5 लाख!|5 और घर पर ई_वी चार्ज? सिर्फ़ नब्बे|90000 हज़ार!|90000",
    5: "सर्विसिंग भी जोड़ो। पेट्रोल का टोटल: सोलह|16.4 लाख|16.4 चालीस|16.4 हज़ार।|16.4 ई_वी का: पंद्रह|15 लाख।|15 सीधा, एक|1.4 लाख|1.4 चालीस|1.4 हज़ार|1.4 की बचत!",
    6: "पर रुको! ई_वी सबके लिए नहीं है।",
    7: "घर पर चार्जिंग है, और महीने में बारह|1200 सौ|1200 किलोमीटर से ज़्यादा? ई_वी लो। सात|700 सौ|700 से कम? पेट्रोल ही बेस्ट है!",
    8: "आप महीने में कितना चलाते हो?",
}
TAKES = {"A": [1], "B": [2], "C": [3, 4], "D": [5], "E": [6], "F": [7, 8]}
GAPS = {"A": .30, "B": .32, "C": .34, "D": .40, "E": .30}
def words(line): return [((t.split("|") + [""])[0], (t.split("|") + [""])[1], False, 0) for t in RAW[line].split(" ")]
def spoken(line): return " ".join(w[0] for w in words(line)).replace("_", " ")
if __name__ == "__main__": print(sum(len(words(l)) for l in RAW), "words"); [print(l, spoken(l)) for l in RAW]
