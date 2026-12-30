"""Narration for the short "Flight cancel? Sandwich nahi, 10,000 maango", from the channel owner's idea. A word is spoken Devanagari; `_` is a space inside one word; `|24` gives the digits a speech checker may write instead."""
RAW = {
    1: "फ़्लाइट कैंसिल, और हाथ में सिर्फ़ एक सैंडविच? रुको! आपका हक़, दस|10000 हज़ार|10000 रुपये तक का है!",
    2: "पहले, देरी। दो|2 घंटे लेट? खाना फ़्री!",
    3: "छह|6 घंटे से ज़्यादा लेट? पूरा रिफ़ंड, या दूसरी फ़्लाइट। चुनोगे आप!",
    4: "और रात की फ़्लाइट, छह|6 घंटे से ज़्यादा लेट? तो होटल भी फ़्री!",
    5: "अब, कैंसिल। चौबीस|24 घंटे से कम पहले बताया? तो रिफ़ंड के साथ, पाँच|5 से दस|10000 हज़ार|10000 रुपये भी!",
    6: "पर एक पेंच है। वजह कोहरा है? तो ये पैसा नहीं मिलेगा, और खाना, होटल भी ज़रूरी नहीं। पर रिफ़ंड? वो तब भी आपका है!",
    7: "एयरलाइन ना माने? एयर_सेवा पर शिकायत करो।",
    8: "सेव कर लो, एयरपोर्ट पर काम आएगा। और बताओ, आपकी फ़्लाइट सबसे ज़्यादा कितनी लेट हुई?",
}
TAKES = {"A": [1], "B": [2], "B2": [3], "C": [4], "D": [5], "E": [6], "F": [7], "G": [8]}
GAPS = {"A": .30, "B": .26, "B2": .30, "C": .32, "D": .34, "E": .32, "F": .30}
def words(line): return [((t.split("|") + [""])[0], (t.split("|") + [""])[1], False, 0) for t in RAW[line].split(" ")]
def spoken(line): return " ".join(w[0] for w in words(line)).replace("_", " ")
if __name__ == "__main__": print(sum(len(words(l)) for l in RAW), "words"); [print(l, spoken(l)) for l in RAW]
