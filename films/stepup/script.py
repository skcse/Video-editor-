"""Narration for the short "Same 10,000 ki SIP: ek ko 1 crore, doosre ko 2 crore", from the channel owner's idea. A word is spoken Devanagari; `_` is a space inside one word; `|10` gives the digits a speech checker may write instead."""
RAW = {
    1: "सेम दस|10000 हज़ार|10000 की एस_आई_पी। एक को मिले एक|1 करोड़...|1 दूसरे को दो|2 करोड़!|2 कैसे?",
    2: "पहले दोस्त ने, बीस|20 साल तक, हर महीने वही दस|10000 हज़ार|10000 डाले।",
    3: "दूसरे ने बस एक चीज़ बदली। हर साल सैलरी बढ़ी, तो एस_आई_पी भी दस|10 परसेंट बढ़ा दी।",
    4: "बारह|12 परसेंट रिटर्न मानो, तो पहला पहुँचा, क़रीब एक|1 करोड़|1 पर। और दूसरा? क़रीब दो|2 करोड़!|2",
    5: "पर रुको, ये जादू नहीं है! दूसरे ने पैसा भी ज़्यादा डाला। चौबीस|24 लाख|24 नहीं, क़रीब सत्तर|70 लाख!|70",
    6: "आख़िरी साल में उसकी एस_आई_पी थी, इकसठ|61000 हज़ार|61000 महीना! पर सैलरी भी तो, उतनी ही बढ़ चुकी थी।",
    7: "अब सच बताओ। आप कौन से दोस्त हो? पहला... या दूसरा?",
}
TAKES = {"A": [1], "B": [2], "C": [3], "D": [4], "E": [5], "F": [6], "G": [7]}
GAPS = {"A": .30, "B": .30, "C": .34, "D": .36, "E": .34, "F": .32}
def words(line): return [((t.split("|") + [""])[0], (t.split("|") + [""])[1], False, 0) for t in RAW[line].split(" ")]
def spoken(line): return " ".join(w[0] for w in words(line)).replace("_", " ")
if __name__ == "__main__": print(sum(len(words(l)) for l in RAW), "words"); [print(l, spoken(l)) for l in RAW]
