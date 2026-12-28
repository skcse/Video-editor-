"""Script for "Parle-G ₹5 ka hi kyun?". Each word is `spoken|caption`.
`*` marks the key word (highlighted), `/` ends an on-screen caption chunk, `~` shares the caption before it."""
RAW = {
    1: "पारले|*Parle-G जी|~ ने|ne / एक|ek बार|baar दाम|daam बढ़ाया।|badhaya / सिर्फ़,|Sirf पचास|*50 पैसे!|*paise!",
    2: "और|Aur छह|6 महीने|mahine में,|mein / चालीस|*40% परसेंट|~ बिक्री|bikri ग़ायब!|*gayab!",
    3: "साल|Saal दो|*2004 हज़ार|~ चार।|~ / चार|₹4 रुपये|~ का|ka पैकेट,|packet / साढ़े|*₹4.50 चार|~ का|ka हो|ho गया।|gaya",
    4: "लोगों|Logon ने|ne ख़रीदना|kharidna / ही|hi छोड़|*chhod दिया।|diya / कंपनी|Company को|ko / ग़ुस्से|*gusse वाली|wali चिट्ठियाँ|chitthiyan / तक|tak लिखीं!|likhin!",
    5: "कंपनी|Company घबरा|*ghabra गई।|gayi / दाम|Daam वापस...|wapas / चार|*₹4 रुपये।|~",
    6: "पर|Par अब|ab एक|ek मुसीबत|*museebat थी।|thi / आटा|*Aata महँगा,|mehenga / चीनी|*cheeni महँगी,|mehengi / तेल|*tel महँगा...|mehenga / और|aur दाम|daam / बढ़ा|badha सकते|sakte नहीं!|*nahi!",
    7: "तुम|Tum होते,|hote / तो|toh क्या|*kya करते?|*karte?",
    8: "कंपनी|Company ने|ne दाम|daam को|ko / हाथ|haath नहीं|*nahi लगाया...|lagaya / पैकेट|packet छोटा|*chhota कर|kar दिया!|diya!",
    9: "पहले|Pehle था|tha सौ|*100 ग्राम।|*gram / फिर|Phir अट्ठासी।|*88 / फिर|Phir साढ़े|*82.5 बयासी।|~ / और|Aur दो|2022 हज़ार|~ बाईस|~ तक,|tak / सिर्फ़|sirf पचपन|*55 ग्राम!|*gram!",
    10: "और|Aur दाम?|daam? / दो|2021 हज़ार|~ इक्कीस|~ तक|tak वही|wahi / चार|*₹4 रुपये।|~ / फिर,|Phir पाँच।|*₹5",
    11: "अब|Ab हिसाब|*hisaab लगाओ।|lagao / पहले|Pehle एक|1 किलो|kilo पड़ता|padta था,|tha / चालीस|*₹40 रुपये|~ का।|ka / और|Aur अब?|ab? / नब्बे|*₹90 के|ke भी|bhi पार!|*paar!",
    12: "और|Aur मज़े|maze की|ki बात?|baat? / वज़न|*Wazan तो|toh पैकेट|packet पर|par / साफ़|saaf लिखा|likha होता|hota है।|hai / बस,|Bas, पढ़ता|*padhta कौन|*kaun है?|hai?",
    13: "तो|Toh अगली|agli बार,|baar / पैकेट|packet पलट|*palat के|ke देखना।|dekhna",
    14: "क्योंकि|Kyunki हम|hum / पकड़ते|*pakadte क्या|kya हैं?|hain? / सिर्फ़,|Sirf पचास|*50 पैसे।|*paise",
}
TAKES = {"A": [1, 2, 3, 4], "B": [5, 6, 7, 8], "C": [9, 10, 11], "D": [12, 13, 14]}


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
