"""Script for "Lift ki rassi toot gayi". Each word is `spoken|caption`.
`*` marks the key word (highlighted), `/` ends an on-screen caption chunk, `~` shares the caption before it."""
RAW = {
    1: "लिफ़्ट|*Lift की|ki रस्सी|*rassi टूट|*toot गई!|*gayi! / तो|Toh क्या|kya आप|*aap गिरेंगे?|*girenge?",
    2: "पहली|Pehli बात,|baat / रस्सी|rassi एक|*ek नहीं,|*nahi / चार|*4 से|*se आठ|*8 होती|hoti हैं!|hain! / और|Aur अक्सर|aksar एक|*ek ही,|*hi / पूरी|*poori लिफ़्ट|*lift उठा|utha सकती|sakti है।|hai",
    3: "अब|Ab मान|maan लो,|lo / सारी|*saari टूट|*toot गईं!|*gayi! / लिफ़्ट|Lift तेज़|*tez हुई...|hui... / तो|toh ऊपर|upar लगा|laga / ये|ye गवर्नर|*governor जाग|*jaag जाता|*jaata है!|hai!",
    4: "और|Aur लिफ़्ट|lift के|ke नीचे|neeche लगे|lage ब्रेक,|*brake / पटरी|*patri को|ko जकड़|*jakad लेते|lete हैं!|hain! / खट!|*Khat! / लिफ़्ट|Lift रुक|*ruk गई।|*gayi",
    5: "ये|Ye आइडिया|*idea अठारह|*1854 सौ|~ चौवन|~ का|ka है!|hai! / ओटिस|*Otis नाम|naam का|ka आदमी|aadmi / ख़ुद|*khud लिफ़्ट|lift पर|par चढ़ा,|*chadha / और|aur बोला,|bola / रस्सी|*rassi काट|*kaat दो!|*do!",
    6: "लिफ़्ट|Lift बस|bas कुछ|*kuch इंच|*inch गिरी,|giri / और|aur रुक|*ruk गई!|*gayi!",
    7: "तो|Toh लिफ़्ट|lift कभी|*kabhi गिरी|*giri ही|hi नहीं?|*nahi? / गिरी|*Giri है!|*hai! / उन्नीस|*1945 सौ|~ पैंतालीस|~ में,|mein / एक|ek प्लेन|*plane इमारत|imaarat से|se टकराया।|*takraya / रस्सियाँ|*Rassiyan कट|*kat गईं।|gayi",
    8: "बेट्टी|Betty नाम|naam की|ki लड़की|ladki / पचहत्तर|*75 मंज़िल|*manzil गिरी...|giri... / और|aur ज़िंदा|*zinda बची!|*bachi!",
    9: "तो|Toh लिफ़्ट|lift फँस|*phas जाए,|jaaye / तो|toh डरो|*daro मत।|*mat / दरवाज़ा|*Darwaza मत|*mat खींचो...|kheencho... / अलार्म|*alarm दबाओ!|*dabao!",
}
TAKES = {"A": [1, 2], "B": [3, 4], "C": [5, 6], "D": [7, 8, 9]}
GAPS = {"A": .45, "B": .45, "C": .45}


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
