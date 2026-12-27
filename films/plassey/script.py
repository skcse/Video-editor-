"""Script for the Plassey short: one story, told to a friend. Each word is `spoken|caption`.
`*` marks the key word (highlighted), `/` ends an on-screen caption chunk."""
RAW = {
    1: "एक|Ek तरफ़,|taraf / पचास|*50,000 हज़ार|~ सैनिक।|sainik",
    2: "दूसरी|Doosri तरफ़...|taraf / सिर्फ़|sirf तीन|*3,000 हज़ार।|~",
    3: "और|Aur जीता|jeeta कौन?|kaun? / तीन|*3,000 हज़ार|~ वाला!|wala! / वो|Woh भी,|bhi / एक|*ek ही|*hi दिन|*din में।|mein",
    4: "कैसे?|Kaise? / क्योंकि|Kyunki ये|yeh जंग|jung / मैदान|maidan में|mein नहीं...|nahi / सौदे|*saude में|mein / जीती|jeeti गई|gayi थी।|thi",
    5: "साल|Saal सत्रह|*1757 सौ|~ सत्तावन।|~ / बंगाल,|*Bengal / उस|us वक़्त|waqt हिंदुस्तान|Hindustan / का|ka सबसे|sabse अमीर|*ameer सूबा।|suba",
    6: "यहाँ|Yahan का|ka नवाब|nawab / सिराजुद्दौला।|*Siraj-ud-Daulah / और|Aur उसके|uske सामने...|saamne / एक|ek कंपनी।|*company / हाँ,|Haan, कंपनी!|*company! / ईस्ट|*East इंडिया|*India कंपनी।|*Company",
    7: "कंपनी|Company का|ka अफ़सर,|afsar / रॉबर्ट|*Robert क्लाइव।|*Clive / फ़ौज|Fauj कम|kam थी,|thi / तो|toh उसने|usne क्या|kya किया?|kiya? / दुश्मन|Dushman का|ka सेनापति|*senapati / ही|hi ख़रीद|*khareed लिया।|liya",
    8: "नाम|Naam था,|tha / मीर|*Mir जाफ़र।|*Jafar / और|Aur क़ीमत?|keemat? / नवाब|Nawab की|ki गद्दी।|*gaddi",
    9: "तेईस|*23 जून।|*June / पलासी|*Plassey का|ka मैदान।|maidan / अचानक|Achanak तेज़|tez बारिश...|*baarish / और|aur नवाब|nawab का|ka बारूद|*barood / भीग|bheeg गया।|gaya",
    10: "कहते|Kehte हैं,|hain / सिराज|Siraj ने|ne अपनी|apni पगड़ी|*pagdi / मीर|Mir जाफ़र|Jafar के|ke सामने|saamne / रख|rakh दी।|di / बोला,|Bola, / इसकी|iski लाज|*laaj बचा|bacha लो।|lo",
    11: "मीर|Mir जाफ़र|Jafar ने|ne / क़सम|*kasam खाई...|khaayi / और|aur फिर|phir / अपनी|apni फ़ौज|fauj लेकर,|lekar / बस|bas खड़ा|*khada देखता|*dekhta रहा।|raha",
    12: "शाम|Shaam तक,|tak / खेल|khel ख़त्म।|*khatam / कुछ|Kuch दिन|din बाद,|baad / सिराज|Siraj मारा|*maara गया।|gaya / और|Aur गद्दी|*gaddi मिली,|mili / मीर|Mir जाफ़र|Jafar को।|ko",
    13: "और|Aur कंपनी|company को?|ko? / बंगाल|Bengal का|ka ख़ज़ाना।|*khazana / नावें|Naavein भर|*bhar भर|*bhar के।|ke",
    14: "लेकिन|Lekin रुको।|*ruko / तीन|*3 साल|*saal बाद,|baad / कंपनी|company ने|ne / मीर|Mir जाफ़र|Jafar को|ko भी,|bhi / गद्दी|gaddi से|se उतार|*utaar दिया।|diya",
    15: "और|Aur आज|aaj भी|bhi बंगाल|Bengal में,|mein / गद्दार|*gaddar को|ko / क्या|kya कहते|kehte हैं?|hain? / मीर|*Mir जाफ़र।|*Jafar",
}
TAKES = {"A": [1, 2, 3, 4], "B": [5, 6, 7, 8], "C": [9, 10, 11], "D": [12, 13, 14, 15]}


def words(line):
    """[(spoken, caption, key, chunk)]; caption '~' means it shares the previous word's caption."""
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
