"""Narration for the short "Band kamre mein angeethi?", idea 1 of IDEAS.md. RAW is what is spoken (Devanagari; `_` is a space inside one word; `|19` gives the digits a speech checker may write). CAP is what is shown, word for word."""
RAW = {
    1: "रात को, बंद कमरे में अंगीठी जलाकर सोते हो? ज़रा ये देखो।",
    2: "कोयला जलता है, तो एक गैस निकलती है। ना रंग, ना बदबू। पहले ये ऊपर जाती है... फिर धीरे_धीरे, पूरा कमरा भर देती है।",
    3: "और जो सो रहा है ना, उसे पता भी नहीं चलता। पिछले महीने दिल्ली में, एक परिवार ऐसे ही सोया था। सुबह, उन्नीस|19 साल की लड़की नहीं उठी।",
    4: "अच्छा, खिड़की थोड़ी सी खोल दें तो? वो भी काफ़ी नहीं है।",
    5: "तो करना क्या है? सोने से पहले अंगीठी बुझाओ, और बाहर रख दो। बस। हवा साफ़, और नींद चैन की।",
    6: "याद रखना। अंगीठी जलाकर, कभी मत सोना। और ये वीडियो, अपने घरवालों को ज़रूर भेजना।",
}
CAP = {
    1: "Raat ko, band kamre mein angeethi jalakar sote ho? Zara ye dekho.",
    2: "Koyla jalta hai, toh ek GAS nikalti hai. Na rang, na badbu. Pehle ye upar jaati hai... phir dheere-dheere, poora kamra BHAR deti hai.",
    3: "Aur jo so raha hai na, use PATA bhi nahi chalta. Pichhle mahine Dilli mein, ek parivaar aise hi soya tha. Subah, 19 saal ki ladki NAHI uthi.",
    4: "Achchha, KHIDKI thodi si khol dein toh? Woh bhi KAAFI nahi hai.",
    5: "Toh karna kya hai? Sone se PEHLE angeethi bujhao, aur BAHAR rakh do. Bas. Hawa SAAF, aur neend chain ki.",
    6: "Yaad rakhna. Angeethi jalakar, KABHI mat sona. Aur ye video, apne gharwalon ko zaroor BHEJNA.",
}
TAKES = {"A": [1, 2], "B": [3], "C": [4, 5], "D": [6]}
GAPS = {"A": .40, "B": .40, "C": .40}
def words(line): return [((t.split("|") + [""])[0], (t.split("|") + [""])[1], False, 0) for t in RAW[line].split(" ")]
def spoken(line): return " ".join(w[0] for w in words(line)).replace("_", " ")
assert all(len(RAW[l].split(" ")) == len(CAP[l].split(" ")) for l in RAW), [(l, len(RAW[l].split(" ")), len(CAP[l].split(" "))) for l in RAW]
if __name__ == "__main__": print(sum(len(words(l)) for l in RAW), "words"); [print(l, spoken(l)) for l in RAW]
