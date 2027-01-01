"""Narration for the short "Gas leak! Light jalaoge?", idea 3 of IDEAS.md. RAW is what is spoken (Devanagari; `_` is a space inside one word). CAP is what is shown, word for word."""
RAW = {
    1: "रात को घर आए, गैस की बदबू... और तुमने लाइट का स्विच दबाया? रुको! पहले ये देखो।",
    2: "सिलेंडर की गैस, हवा से भारी होती है। तो ये ऊपर नहीं जाती... चुपचाप फ़र्श पर फैलती है, और दिखती भी नहीं।",
    3: "अब स्विच दबाया। अंदर एक छोटी सी चिंगारी बनी... और बस, उतना ही काफ़ी है।",
    4: "तो करना क्या है? कोई स्विच नहीं। ना ऑन, ना ऑफ़। पंखा भी नहीं।",
    5: "सबसे पहले, रेगुलेटर बंद। फिर दरवाज़ा पूरा खोलो... क्योंकि गैस नीचे है, तो नीचे से ही निकलेगी। खिड़की भी खोल दो।",
    6: "सबको बाहर ले जाओ, और बाहर से फ़ोन लगाओ। एक, नौ, शून्य, छह।",
    7: "याद रखना। गैस की बदबू आए, तो स्विच नहीं... दरवाज़ा। और ये वीडियो, मम्मी को ज़रूर भेजो।",
}
CAP = {
    1: "Raat ko ghar aaye, GAS ki badbu... aur tumne light ka SWITCH dabaya? RUKO! Pehle ye dekho.",
    2: "Cylinder ki gas, hawa se BHAARI hoti hai. Toh ye upar NAHI jaati... chupchaap FARSH par phailti hai, aur dikhti bhi nahi.",
    3: "Ab SWITCH dabaya. Andar ek chhoti si CHINGAARI bani... aur bas, utna hi KAAFI hai.",
    4: "Toh karna kya hai? Koi SWITCH nahi. Na ON, na OFF. PANKHA bhi nahi.",
    5: "Sabse pehle, REGULATOR band. Phir DARWAZA poora kholo... kyunki gas NEECHE hai, toh neeche se hi niklegi. KHIDKI bhi khol do.",
    6: "Sabko BAHAR le jaao, aur bahar se PHONE lagao. 1, 9, 0, 6.",
    7: "Yaad rakhna. Gas ki BADBU aaye, toh switch NAHI... DARWAZA. Aur ye video, MUMMY ko zaroor bhejo.",
}
TAKES = {"A": [1, 2], "B": [3, 4], "C": [5, 6], "D": [7]}
GAPS = {"A": .40, "B": .40, "C": .40}
def words(line): return [((t.split("|") + [""])[0], (t.split("|") + [""])[1], False, 0) for t in RAW[line].split(" ")]
def spoken(line): return " ".join(w[0] for w in words(line)).replace("_", " ")
for l in RAW: assert len(RAW[l].split(" ")) == len(CAP[l].split(" ")), (l, len(RAW[l].split(" ")), len(CAP[l].split(" ")))
if __name__ == "__main__": print(sum(len(words(l)) for l in RAW), "words")
