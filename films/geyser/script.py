"""Narration for the short "Geyser bomb kaise ban jaata hai?". RAW is what is spoken (Devanagari; `_` is a space inside one word). CAP is what is shown, word for word."""
RAW = {
    1: "ये गीज़र, बम बन सकता है। बस इसके तीन पहरेदार... फ़ेल हो जाएँ।",
    2: "पहला, थर्मोस्टैट। पानी गरम हुआ, तो बिजली बंद। दूसरा, कटआउट। पहला अटक गया, तो ये बिजली काट देगा।",
    3: "दोनों फ़ेल? तो पानी गरम होता ही जाएगा। और गरम पानी फैलता है। पंद्रह लीटर में, पूरा एक कप।",
    4: "टैंक बंद है, तो प्रेशर बढ़ता है। इसीलिए तीसरा, सेफ़्टी वाल्व। यही एक कप, बूँद बूँद बाहर।",
    5: "और हम? टपकता देखा... और वाल्व ही बंद कर दिया!",
    6: "अब पानी सौ डिग्री के पार, पर दबाव उसे उबलने नहीं देता। और जैसे ही टैंक फटा... एक झटके में, हज़ारों लीटर भाप!",
    7: "तो गरम होते वक़्त टपके, तो टपकने दो। महीने में एक बार लीवर उठाकर देखो। और नहाने से पहले, स्विच बंद।",
}
CAP = {
    1: "Ye GEYSER, BOMB ban sakta hai. Bas iske TEEN pehredaar... FAIL ho jaayein.",
    2: "Pehla, THERMOSTAT. Paani garam hua, toh BIJLI band. Doosra, CUT-OUT. Pehla atak gaya, toh ye bijli KAAT dega.",
    3: "DONO fail? Toh paani garam hota hi jaayega. Aur garam paani PHAILTA hai. 15 LITRE mein, poora ek CUP.",
    4: "Tank BAND hai, toh PRESSURE badhta hai. Isiliye teesra, SAFETY VALVE. Yahi ek cup, BOOND BOOND bahar.",
    5: "Aur HUM? Tapakta dekha... aur valve hi BAND kar diya!",
    6: "Ab paani 100 DEGREE ke paar, par DABAAV use ubalne nahi deta. Aur jaise hi tank PHATA... ek jhatke mein, HAZAARON litre BHAAP!",
    7: "Toh garam hote waqt TAPKE, toh TAPAKNE do. Mahine mein ek baar LEVER uthakar dekho. Aur nahaane se pehle, SWITCH band.",
}
TAKES = {"A": [1, 2], "B": [3, 4], "C": [5, 6], "D": [7]}
GAPS = {"A": .40, "B": .40, "C": .40}
def words(line): return [((t.split("|") + [""])[0], (t.split("|") + [""])[1], False, 0) for t in RAW[line].split(" ")]
def spoken(line): return " ".join(w[0] for w in words(line)).replace("_", " ")
for l in RAW: assert len(RAW[l].split(" ")) == len(CAP[l].split(" ")), (l, len(RAW[l].split(" ")), len(CAP[l].split(" ")))
if __name__ == "__main__": print(sum(len(words(l)) for l in RAW), "words")
