"""Narration for the short "Pressure cooker bomb kaise ban jaata hai?". RAW is what is spoken (Devanagari; `_` is a space inside one word). CAP is what is shown, word for word."""
RAW = {
    1: "ये कुकर, बम बन सकता है। और ग़लती अक्सर... दाल की होती है।",
    2: "अंदर भाप बंद है, इसलिए पानी एक_सौ_बीस डिग्री तक गरम होता है। ज़्यादा भाप, इस पतली नली से, सीटी बनकर निकलती है।",
    3: "पर दाल बनाती है झाग। कुकर ऊपर तक भरा? तो झाग नली में घुसा... और नली जाम।",
    4: "अब सीटी नहीं आती। और प्रेशर... बढ़ता ही जा रहा है।",
    5: "अब बचाता है, ये छोटा सा सेफ़्टी वाल्व। हद से ज़्यादा गरम हुआ, तो ये पिघल जाता है... और भाप बाहर।",
    6: "पर ये नक़ली हो, या सालों पुराना? तो ढक्कन ही उड़ जाता है!",
    7: "तो दाल, आधे कुकर से ज़्यादा नहीं। बंद करने से पहले, नली के आर-पार देखो। और सेफ़्टी वाल्व, हर साल बदलो। असली वाला।",
}
CAP = {
    1: "Ye COOKER, BOMB ban sakta hai. Aur galti aksar... DAAL ki hoti hai.",
    2: "Andar BHAAP band hai, isliye paani 120 DEGREE tak garam hota hai. Zyada bhaap, is patli NALI se, SEETI bankar nikalti hai.",
    3: "Par daal banati hai JHAAG. Cooker UPAR tak bhara? Toh jhaag nali mein GHUSA... aur nali JAAM.",
    4: "Ab SEETI nahi aati. Aur PRESSURE... BADHTA hi ja raha hai.",
    5: "Ab bachata hai, ye chhota sa SAFETY VALVE. Hadd se zyada garam hua, toh ye PIGHAL jaata hai... aur bhaap BAHAR.",
    6: "Par ye NAKLI ho, ya saalon PURANA? Toh DHAKKAN hi UD jaata hai!",
    7: "Toh daal, AADHE cooker se zyada NAHI. Band karne se PEHLE, nali ke AAR-PAAR dekho. Aur safety valve, HAR SAAL badlo. ASLI waala.",
}
TAKES = {"A": [1, 2], "B": [3, 4], "C": [5, 6], "D": [7]}
GAPS = {"A": .40, "B": .40, "C": .40}
def words(line): return [((t.split("|") + [""])[0], (t.split("|") + [""])[1], False, 0) for t in RAW[line].split(" ")]
def spoken(line): return " ".join(w[0] for w in words(line)).replace("_", " ")
for l in RAW: assert len(RAW[l].split(" ")) == len(CAP[l].split(" ")), (l, len(RAW[l].split(" ")), len(CAP[l].split(" ")))
if __name__ == "__main__": print(sum(len(words(l)) for l in RAW), "words")
