"""Narration for the short "Brake fail. Ab TUM?", the first of the third format in IDEAS.md (now it is up to you). RAW is what is spoken (Devanagari; `_` is a space inside one word). CAP is what is shown, word for word."""
RAW = {
    1: "पहाड़ी रास्ता। ढलान। तुमने ब्रेक दबाया... और पैडल सीधा नीचे। ब्रेक_फ़ेल! अब गाड़ी कौन रोकेगा? तुम।",
    2: "पहली बात, इंजन बंद मत करना। वरना स्टीयरिंग लॉक हो सकता है।",
    3: "अब ब्रेक को पंप करो। दबाओ, छोड़ो। दबाओ, छोड़ो। कई बार, थोड़ा प्रेशर लौट आता है।",
    4: "साथ ही, गियर नीचे। चौथे से तीसरा... तीसरे से दूसरा। अब इंजन ही, गाड़ी को पकड़ेगा।",
    5: "फिर हैंडब्रेक। पर झटके से नहीं। धीरे... धीरे। एकदम खींचा, तो गाड़ी घूम जाएगी।",
    6: "हॉर्न बजाओ, हैज़र्ड जलाओ, और ख़ाली जगह की तरफ़ मोड़ो। लो... रुक गई।",
    7: "याद रखना। पंप, गियर, हैंडब्रेक। और ये उस दोस्त को भेजो, जो ढलान पर, गाड़ी न्यूट्रल कर देता है।",
}
CAP = {
    1: "Pahaadi raasta. Dhalaan. Tumne BRAKE dabaya... aur pedal seedha NEECHE. BRAKE_FAIL! Ab gaadi kaun rokega? TUM.",
    2: "Pehli baat, ENGINE band MAT karna. Warna steering LOCK ho sakta hai.",
    3: "Ab brake ko PUMP karo. Dabao, chhodo. Dabao, chhodo. Kai baar, thoda PRESSURE laut aata hai.",
    4: "Saath hi, GEAR neeche. Chauthe se TEESRA... teesre se DOOSRA. Ab ENGINE hi, gaadi ko pakdega.",
    5: "Phir HANDBRAKE. Par jhatke se NAHI. DHEERE... DHEERE. Ekdum kheencha, toh gaadi GHOOM jaayegi.",
    6: "HORN bajao, HAZARD jalao, aur KHAALI jagah ki taraf modo. Lo... RUK gayi.",
    7: "Yaad rakhna. PUMP, GEAR, HANDBRAKE. Aur ye us DOST ko bhejo, jo dhalaan par, gaadi NEUTRAL kar deta hai.",
}
TAKES = {"A": [1, 2], "B": [3, 4], "C": [5, 6], "D": [7]}
GAPS = {"A": .35, "B": .35, "C": .40}
def words(line): return [((t.split("|") + [""])[0], (t.split("|") + [""])[1], False, 0) for t in RAW[line].split(" ")]
def spoken(line): return " ".join(w[0] for w in words(line)).replace("_", " ")
for l in RAW: assert len(RAW[l].split(" ")) == len(CAP[l].split(" ")), (l, len(RAW[l].split(" ")), len(CAP[l].split(" ")))
if __name__ == "__main__": print(sum(len(words(l)) for l in RAW), "words")
