"""Script for "Sone ka rate kaun tay karta hai?". Each word is `spoken|caption`.
`*` marks the key word (highlighted), `/` ends an on-screen caption chunk, `~` shares the caption before it."""
RAW = {
    1: "सोने|*Sone का|ka रेट...|rate / पाँच|*paanch आदमी|*aadmi / तय|tay करते|karte थे!|the! / एक|Ek बंद|*band कमरे|*kamre में।|mein",
    2: "साल|Saal उन्नीस|*1919 सौ|~ उन्नीस,|~ / लंदन।|*London / पाँच|Paanch कंपनियाँ।|companiyan / हर|Har मेज़|mez पर|par / एक|ek फ़ोन...|*phone / और|aur एक|ek छोटा|chhota सा|sa झंडा।|*jhanda",
    3: "झंडा|Jhanda ऊपर?|*upar? / मतलब|Matlab रुको।|*ruko! / सब|Sab झंडे|jhande नीचे?|*neeche? / रेट|Rate पक्का!|*pakka!",
    4: "और|Aur वही|wahi रेट,|rate / पूरी|*poori दुनिया|*duniya देखती|dekhti थी।|thi",
    5: "आज|Aaj वो|wo कमरा|kamra नहीं|nahi रहा।|raha / अब|Ab बोली|boli कंप्यूटर|*computer पर|par / लगती|lagti है।|hai / दिन|Din में|mein दो|*do बार,|*baar / लंदन|London में|mein ही।|hi",
    6: "पर|Par वो|wo रेट|rate है|hai / डॉलर|*dollar में।|mein / भारत|India आते-आते,|aate-aate / कहानी|kahani बदल|*badal जाती|jaati है!|hai!",
    7: "पहले|Pehle डॉलर|*dollar / बनता|banta है|hai रुपया।|*rupaya / रुपया|Rupaya कमज़ोर,|*kamzor / तो|toh सोना|sona महँगा।|*mehenga",
    8: "फिर|Phir इम्पोर्ट|import टैक्स,|tax / पंद्रह|*15% परसेंट!|~ / ऊपर|Upar से|se जीएसटी,|GST / तीन|*3% परसेंट!|~",
    9: "यानी|Yaani सौ|*₹100 रुपये|~ का|ka सोना,|sona / आपको|aapko पड़ता|padta है|hai / एक|*₹118 सौ|~ अठारह|~ का!|ka!",
    10: "फिर|Phir रोज़,|*roz / मुंबई|Mumbai की|ki एक|ek संस्था,|sanstha / बड़े|bade डीलरों|*dealers से|se / दाम|daam पूछती|poochhti है,|hai / और|aur निकालती|nikaalti है|hai / आज|*aaj का|ka रेट।|*rate",
    11: "और|Aur आपका|aapka सुनार?|*sunaar? / वो|Wo ऊपर|upar से|se जोड़ता|jodta है,|hai / मेकिंग|*making चार्ज।|*charge",
    12: "तो|Toh असली|asli जवाब?|*jawab? / कोई|Koi एक|*ek आदमी|aadmi नहीं।|nahi / लंदन,|*London डॉलर,|*dollar / सरकार|*sarkar और|aur सुनार।|*sunaar / चारों|Chaaron मिलके!|milke!",
    13: "अगली|Agli बार|baar बिल|*bill में|mein देखना,|dekhna / सोने|sone के|ke कितने,|*kitne / और|aur बाक़ी|baaki के|ke कितने।|*kitne",
    14: "वरना|Warna पहले|pehle तो|toh / कितना|kitna आसान|*aasaan था...|tha...",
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
