"""Narration for the short "MCB hai, phir bhi current?". RAW is what is spoken (Devanagari; `_` is a space inside one word). CAP is what is shown, word for word."""
RAW = {
    1: "घर में एमसीबी है... फिर भी करंट लग गया! क्यों?",
    2: "क्योंकि एमसीबी आपको नहीं, तार को बचाता है। तार में सोलह एम्पियर से ज़्यादा जाए, तभी ये गिरता है।",
    3: "और जान लेने के लिए? एम्पियर का दसवाँ हिस्सा भी काफ़ी है। इतने से, एमसीबी को पता भी नहीं चलता।",
    4: "तो आपको कौन बचाता है? आर_सी_सी_बी। ये बस इतना देखता है, जितना करंट गया... उतना वापस आया?",
    5: "ज़रा सा भी कम? मतलब करंट, किसी के शरीर से जा रहा है। और पलक झपकते ही, बिजली बंद।",
    6: "इस पर एक छोटा सा बटन है, टेस्ट। महीने में एक बार दबाओ। गिर गया, तो ठीक। नहीं गिरा... तो इलेक्ट्रीशियन बुलाओ।",
    7: "और घर में आर_सी_सी_बी है ही नहीं? तो जल्दी लगवाओ। जाओ, अभी अपना बोर्ड देखो।",
}
CAP = {
    1: "Ghar mein MCB hai... phir bhi CURRENT lag gaya! KYUN?",
    2: "Kyunki MCB aapko NAHI, TAAR ko bachata hai. Taar mein 16 AMPERE se zyada jaaye, tabhi ye GIRTA hai.",
    3: "Aur JAAN lene ke liye? Ampere ka DASVAAN hissa bhi kaafi hai. Itne se, MCB ko PATA bhi nahi chalta.",
    4: "Toh AAPKO kaun bachata hai? RCCB. Ye bas itna dekhta hai, jitna current GAYA... utna WAPAS aaya?",
    5: "Zara sa bhi KAM? Matlab current, kisi ke SHARIR se ja raha hai. Aur PALAK jhapakte hi, bijli BAND.",
    6: "Is par ek chhota sa BUTTON hai, TEST. Mahine mein ek baar DABAO. Gir gaya, toh THEEK. NAHI gira... toh ELECTRICIAN bulao.",
    7: "Aur ghar mein RCCB hai HI nahi? Toh jaldi LAGWAO. Jaao, abhi apna BOARD dekho.",
}
TAKES = {"A": [1, 2], "B": [3, 4], "C": [5, 6], "D": [7]}
GAPS = {"A": .40, "B": .40, "C": .40}
def words(line): return [((t.split("|") + [""])[0], (t.split("|") + [""])[1], False, 0) for t in RAW[line].split(" ")]
def spoken(line): return " ".join(w[0] for w in words(line)).replace("_", " ")
for l in RAW: assert len(RAW[l].split(" ")) == len(CAP[l].split(" ")), (l, len(RAW[l].split(" ")), len(CAP[l].split(" ")))
if __name__ == "__main__": print(sum(len(words(l)) for l in RAW), "words")
