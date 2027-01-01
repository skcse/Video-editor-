"""Narration for the short "Samundar ke beech khamba kaise?", first film of the second format in IDEAS.md (every fix brings a new problem). RAW is what is spoken (Devanagari; `_` is a space inside one word). CAP is what is shown, word for word."""
RAW = {
    1: "समुंदर के बीच, इतना भारी खंभा... पर नीचे तो पानी है, और कीचड़। फिर ये खड़ा कैसे हुआ?",
    2: "पहले, लोहे का एक मोटा पाइप, नीचे तक ठोका जाता है। ताकि आसपास का कीचड़, अंदर ना गिरे।",
    3: "पर पाइप के अंदर भी तो कीचड़ है! तो मशीन खोदती है... सीधा चट्टान तक। अटल_सेतु पर, एक घंटे में, सिर्फ़ आधा मीटर।",
    4: "अब नई मुसीबत। पाइप तो पानी से भरा है। ऊपर से कंक्रीट डाला, तो सब बह जाएगा।",
    5: "इसलिए पहले, सरिये का पिंजरा उतरता है। फिर एक पतला पाइप, एकदम नीचे तक। कंक्रीट नीचे से भरता है... और पानी को ऊपर धकेल देता है।",
    6: "पर पानी में ये सूखेगा कैसे? कंक्रीट सूखता नहीं... जमता है। पानी के अंदर भी, पत्थर बन जाता है। इसीलिए तो नई छत पर, हफ़्ते भर पानी डालते हैं।",
    7: "ऐसे कई खंभे, ऊपर एक मोटी टोपी, और उस पर पुल। ये उसे भेजो, जो हर पुल पर पूछता है... ये बना कैसे?",
}
CAP = {
    1: "Samundar ke beech, itna BHAARI khamba... par neeche toh PAANI hai, aur KEECHAD. Phir ye khada KAISE hua?",
    2: "Pehle, LOHE ka ek mota PIPE, neeche tak thoka jaata hai. Taaki aaspaas ka keechad, andar NA gire.",
    3: "Par pipe ke ANDAR bhi toh KEECHAD hai! Toh machine KHODTI hai... seedha CHATTAN tak. ATAL_SETU par, ek ghante mein, sirf AADHA METRE.",
    4: "Ab nayi MUSIBAT. Pipe toh PAANI se bhara hai. Upar se CONCRETE daala, toh sab BEH jaayega.",
    5: "Isliye pehle, sariye ka PINJRA utarta hai. Phir ek PATLA pipe, ekdum NEECHE tak. Concrete NEECHE se bharta hai... aur paani ko UPAR dhakel deta hai.",
    6: "Par paani mein ye SOOKHEGA kaise? Concrete SOOKHTA NAHI... JAMTA hai. Paani ke andar bhi, PATTHAR ban jaata hai. Isiliye toh nayi CHHAT par, hafte bhar PAANI daalte hain.",
    7: "Aise KAI khambe, upar ek moti TOPI, aur us par PUL. Ye USE bhejo, jo har PUL par poochhta hai... ye BANA kaise?",
}
TAKES = {"A": [1, 2], "B": [3], "C": [4, 5], "D": [6, 7]}
GAPS = {"A": .40, "B": .40, "C": .40}
def words(line): return [((t.split("|") + [""])[0], (t.split("|") + [""])[1], False, 0) for t in RAW[line].split(" ")]
def spoken(line): return " ".join(w[0] for w in words(line)).replace("_", " ")
for l in RAW: assert len(RAW[l].split(" ")) == len(CAP[l].split(" ")), (l, len(RAW[l].split(" ")), len(CAP[l].split(" ")))
if __name__ == "__main__": print(sum(len(words(l)) for l in RAW), "words")
