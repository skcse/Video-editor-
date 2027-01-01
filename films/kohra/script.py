"""Narration for the short "Kohre mein high beam?", idea 2 of IDEAS.md. RAW is what is spoken (Devanagari; `_` is a space inside one word). CAP is what is shown, word for word."""
RAW = {
    1: "घना कोहरा... और तुमने हाई_बीम जला दी? यही सबसे बड़ी ग़लती है।",
    2: "देखो, कोहरा मतलब, हवा में लटकी पानी की करोड़ों बूँदें। हाई_बीम सीधी इन्हीं पर पड़ती है... और रोशनी लौटकर, तुम्हारी ही आँखों में आती है।",
    3: "सामने क्या दिखा? बस एक सफ़ेद दीवार। ना सड़क की लाइन, ना किनारा।",
    4: "अब लो_बीम करो। रोशनी नीचे, सड़क पर गई। वही कोहरा, वही रात... पर अब सड़क की लाइन, साफ़ दिख रही है।",
    5: "लेकिन एक सच और सुनो। आगे बिना लाइट की ट्रॉली खड़ी हो ना... तो वो लो_बीम में भी, देर से दिखती है। इसलिए रफ़्तार बस उतनी रखो, कि जितना दिखे... उतने में गाड़ी रुक जाए।",
    6: "याद रखना। कोहरे में, लो_बीम। और ये वीडियो उस दोस्त को भेजो, जो रात में गाड़ी चलाता है।",
}
CAP = {
    1: "Ghana kohra... aur tumne HIGH_BEAM jala di? Yahi sabse badi GALTI hai.",
    2: "Dekho, kohra matlab, hawa mein latki paani ki KARODON boondein. HIGH_BEAM seedhi inhi par padti hai... aur roshni LAUTKAR, tumhari hi AANKHON mein aati hai.",
    3: "Saamne kya dikha? Bas ek SAFED deewar. Na sadak ki LINE, na KINARA.",
    4: "Ab LOW_BEAM karo. Roshni NEECHE, sadak par gayi. Wahi kohra, wahi raat... par ab sadak ki LINE, saaf DIKH rahi hai.",
    5: "Lekin ek SACH aur suno. Aage bina light ki TROLLEY khadi ho na... toh woh LOW_BEAM mein bhi, DER se dikhti hai. Isliye raftaar bas UTNI rakho, ki jitna DIKHE... utne mein gaadi RUK jaaye.",
    6: "Yaad rakhna. Kohre mein, LOW_BEAM. Aur ye video us DOST ko bhejo, jo raat mein gaadi chalata hai.",
}
TAKES = {"A": [1, 2], "B": [3, 4], "C": [5], "D": [6]}
GAPS = {"A": .40, "B": .40, "C": .40}
def words(line): return [((t.split("|") + [""])[0], (t.split("|") + [""])[1], False, 0) for t in RAW[line].split(" ")]
def spoken(line): return " ".join(w[0] for w in words(line)).replace("_", " ")
for l in RAW: assert len(RAW[l].split(" ")) == len(CAP[l].split(" ")), (l, len(RAW[l].split(" ")), len(CAP[l].split(" ")))
if __name__ == "__main__": print(sum(len(words(l)) for l in RAW), "words"); [print(l, spoken(l)) for l in RAW]
