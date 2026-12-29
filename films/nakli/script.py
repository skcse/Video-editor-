"""Narration for the short "Ye payment nakli hai. Pakad sakte ho?". A word is spoken Devanagari; `|31` gives the digits a speech checker may write instead."""
RAW = {
    1: "ये पेमेंट नक़ली है! पकड़ सकते हो?",
    2: "स्क्रीन ध्यान से देखो।",
    3: "तारीख़ देखो: इकतीस|31 जून! जून में इकतीस|31 होता ही नहीं!",
    4: "पर असली ठग, ये ग़लती नहीं करता। उसके पास नक़ली ऐप होता है!",
    5: "दुकान का नाम, सही रक़म, हरा टिक। सब परफ़ेक्ट!",
    6: "दिल्ली में एक आदमी ने ऐसे ही, दो|200 सौ|200 से ज़्यादा दुकानदार ठगे!",
    7: "तो पकड़ोगे कैसे? उसकी स्क्रीन मत देखो। अपना फ़ोन देखो!",
    8: "पैसा आपके बैंक ऐप में दिखे, तभी सामान दो।",
    9: "और हाँ, इस स्क्रीन में एक और ग़लती है। कमेंट में बताओ!",
}
TAKES = {"A": [1], "B": [2], "C": [3], "D": [4, 5], "E": [6], "F": [7, 8], "G": [9]}
GAPS = {"A": .30, "B": 2.55, "C": .34, "D": .34, "E": .40, "F": .40}      # the long one is the ticking 3, 2, 1
def words(line): return [((t.split("|") + [""])[0], (t.split("|") + [""])[1], False, 0) for t in RAW[line].split(" ")]
def spoken(line): return " ".join(w[0] for w in words(line)).replace("_", " ")
if __name__ == "__main__": print(sum(len(words(l)) for l in RAW), "words"); [print(l, spoken(l)) for l in RAW]
