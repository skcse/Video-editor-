"""Script for "Duniya ka sabse mehnga pizza". Each word is `spoken|caption`.
`*` marks the key word (highlighted), `/` ends an on-screen caption chunk, `~` shares the caption before it."""
RAW = {
    1: "दो|*2 पिज़्ज़ा।|*pizza / दाम?|*Daam? / दस|*10,000 हज़ार|~ बिटकॉइन!|*Bitcoin! / आज|Aaj वो|wo साढ़े|*₹4,500 चार|~ हज़ार|~ करोड़|*crore के|ke हैं!|hain!",
    2: "साल|Saal दो|*2010 हज़ार|~ दस।|~ / बिटकॉइन|*Bitcoin बिलकुल|bilkul नया|*naya था।|tha / उससे|Usse कुछ|*kuch ख़रीद|*khareed ही|hi नहीं|*nahi सकते|sakte थे।|the",
    3: "लास्लो|*Laszlo नाम|naam के|ke आदमी|aadmi ने|ne लिखा,|*likha / दो|*2 पिज़्ज़ा|*pizza ला|la दो,|do / दस|*10,000 हज़ार|~ बिटकॉइन|*Bitcoin दूँगा!|doonga!",
    4: "चार|*4 दिन,|*din / किसी|kisi ने|ne नहीं|*nahi सुना।|suna / फिर|Phir उन्नीस|*19 साल|saal के|ke जेरेमी|*Jeremy ने|ne / पिज़्ज़ा|*pizza भिजवा|*bhijwa दिए।|diye",
    5: "तब|Tab उन|un बिटकॉइन|*Bitcoin का|ka दाम?|*daam? / सिर्फ़|Sirf इकतालीस|*41 डॉलर!|*dollar!",
    6: "पर|Par असली|asli झटका|*jhatka सुनो!|suno! / लास्लो|*Laszlo रुका|*ruka नहीं।|*nahi / उस|Us साल|saal / वो|wo पिज़्ज़ा|*pizza मँगाता|mangata रहा।|raha",
    7: "कहते|Kehte हैं,|hain / क़रीब|kareeb एक|*1 लाख|*lakh बिटकॉइन|*Bitcoin / ऐसे|aise ही|hi उड़ा|*uda दिए!|*diye!",
    8: "पछतावा?|*Pachhtava? / वो|Wo बोला,|bola / किसी|*kisi को|ko तो|toh / शुरू|*shuru करना|*karna था!|tha!",
    9: "तो|Toh ये|ye सबसे|sabse महँगा|*mehnga पिज़्ज़ा|*pizza था...|tha... / या|ya सबसे|sabse ज़रूरी?|*zaroori?",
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
