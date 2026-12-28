"""Script for "Is darwaze ke peeche kya hai?". Each word is `spoken|caption`.
`*` marks the key word (highlighted), `/` ends an on-screen caption chunk, `~` shares the caption before it."""
RAW = {
    1: "इस|Is दरवाज़े|*darwaze के|ke पीछे|peeche / क्या|*kya है?|*hai? / शायद|Shayad हज़ारों|*hazaaron करोड़|*crore का|ka सोना!|*sona! / या|Ya शायद...|shayad... / कुछ|*kuch नहीं!|*nahi!",
    2: "केरल|*Kerala का|ka / पद्मनाभस्वामी|*Padmanabhaswamy मंदिर।|mandir / दो|*2011 हज़ार|~ ग्यारह|~ में,|mein / सुप्रीम|*Supreme कोर्ट|*Court के|ke हुक्म|hukm पर,|par / तहख़ाने|*tehkhane खुले।|*khule",
    3: "अंदर?|*Andar? / सोने|Sone के|ke सिक्के!|*sikke! / जवाहरात!|*Jawaharat! / और|Aur अठारह|*18 फ़ुट|*foot लंबी,|lambi / सोने|sone की|ki चेन!|*chain!",
    4: "अंदाज़ा?|*Andaza? / एक|*₹1 लाख|*lakh करोड़!|*crore! / हर|Har इंडियन|*Indian को|ko बाँटो,|baanto / तो|toh सात|*₹700 सौ|~ रुपये|~ सबको!|sabko!",
    5: "पर|Par एक|*ek तहख़ाना|tehkhana रह|reh गया।|gaya / वॉल्ट|*Vault बी!|*B! / लोहे|Lohe का|ka दरवाज़ा|darwaza जाम!|*jaam! / ताला|*Taala तोड़ने|todne से|se पहले|pehle ही,|hi / कोर्ट|*Court ने|ne रोक|*rok दिया।|*diya",
    6: "कहते|Kehte हैं,|hain / नाग|*Naag पहरा|*pehra देते|dete हैं।|hain / और|Aur ये|ye सिर्फ़|sirf मंत्र|*mantra से|se खुलेगा।|khulega / सबूत?|*Saboot? / कोई|*Koi नहीं।|*nahi",
    7: "पर|Par असली|asli झटका|*jhatka सुनो!|suno! / कोर्ट|*Court के|ke ऑडिटर|*auditor ने|ne कहा,|kaha / रिकॉर्ड|*Record में|mein ये|ye दरवाज़ा,|darwaza / पहले|pehle कई|*kai बार|*baar / खुल|*khul चुका|*chuka है!|hai!",
    8: "राजपरिवार|*Rajparivar बोला,|bola / नहीं!|*Nahi! / सिर्फ़|Sirf बाहर|*bahar वाला|wala कमरा|*kamra खुला|khula था।|tha",
    9: "आज|*Aaj भी|bhi वो|wo बंद|*band है।|hai / अंदर|Andar ख़ज़ाना|*khazana है...|hai / या|ya ख़ाली|*khaali कमरा?|*kamra? / आप|Aap होते,|hote / तो|toh खोलते?|*kholte?",
}
TAKES = {"A": [1, 2, 3], "B": [4, 5], "C": [6, 7], "D": [8, 9]}
GAPS = {"A": .55, "B": .45, "C": .40}


def words(line):
    """[(spoken, caption, key, chunk)]"""
    out, chunk = [], 0
    for tok in RAW[line].split(" "):
        if tok == "/":
            chunk += 1
            continue
        sp, cap = tok.split("|")
        out.append((sp, cap.lstrip("*"), cap.startswith("*"), chunk))
    return out


def spoken(line):
    return " ".join(w[0] for w in words(line))


if __name__ == "__main__":
    n = sum(len(words(i)) for i in RAW)
    print(n, "words;", " ".join(c for i in RAW for _, c, _, _ in words(i) if c != "~"))
