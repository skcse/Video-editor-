"""Script for "No-cost EMI ka asli hisaab", written by the channel owner. Each word is `spoken|caption`.
`*` marks the key word (highlighted), `/` ends an on-screen caption chunk, `~` shares the caption before it."""
RAW = {
    1: "नो|*No-cost कॉस्ट|~ ई_एम_आई!|*EMI! / तो|Toh बैंक|*bank कमाता|*kamaata कहाँ|*kahan से|se है?|hai?",
    2: "मान|Maan लो,|lo फ़ोन|*phone / बारह|*₹12,000 हज़ार|~ का।|ka / छह|*6 महीने,|*mahine / हर|har महीने|mahine दो|*₹2,000 हज़ार।|~ / टोटल?|*Total? / वही|Wahi बारह|*₹12,000! हज़ार!|~ / तो|Toh इंटरेस्ट|*interest कहाँ|*kahan गया?|*gaya?",
    3: "फ़ोन|*Phone तो|toh आप|aap आज|*aaj ही|*hi ले|*le गए।|*gaye / दुकानदार|*Dukaandaar को|ko पैसे|*paise किसने|*kisne दिए?|*diye? / बैंक|*Bank ने!|*ne!",
    4: "पर|Par पूरे|*poore बारह|*₹12,000 हज़ार|~ नहीं।|*nahi / सिर्फ़|Sirf क़रीब|kareeb साढ़े|*₹11,500! ग्यारह|~ हज़ार!|~ / और|Aur आपसे|*aapse लेगा|*lega पूरे|poore बारह|*₹12,000! हज़ार!|~",
    5: "बीच|Beech के|ke पाँच|*₹500? सौ?|~ / वही|*Wahi है|hai बैंक|*bank का|ka इंटरेस्ट!|*interest!",
    6: "दुकानदार|*Dukaandaar पाँच|*₹500 सौ|~ कम|*kam क्यों|*kyun लेता|leta है?|hai? / क्योंकि|Kyunki उसका|uska फ़ोन|*phone बिक|*bik गया!|*gaya!",
    7: "पर|Par थोड़ा|thoda बिल|*bill आपका|*aapka भी|*bhi है।|hai / इंटरेस्ट|Interest पर|par जीएसटी,|*GST नब्बे|*₹90 रुपये।|~ / प्रोसेसिंग|Processing फ़ीस,|*fee मान|maan लो,|lo दो|*₹235 सौ|~ पैंतीस|~ रुपये।|~",
    8: "तो|Toh नो|*no-cost कॉस्ट|~ ईएमआई|*EMI पड़ा...|pada... / तीन|*₹325 सौ|~ पच्चीस|~ रुपये|~ का!|ka!",
    9: "अगली|Agli बार|baar पूछो,|*poocho: / कैश|*“Cash में|mein कितने|*kitne का|ka है?|hai?” / शायद|Shayad और|aur सस्ता|*sasta मिले!|*mile!",
}
TAKES = {"A": [1], "E": [2], "B": [3, 4], "C": [5, 6], "D": [7, 8, 9]}      # the hook has a take of its own
GAPS = {"A": .62, "E": .45, "B": .45, "C": .62}      # the first gap holds on the pile of coins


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
    return " ".join(w[0] for w in words(line)).replace("_", " ")


if __name__ == "__main__":
    n = sum(len(words(i)) for i in RAW)
    print(n, "words;", " ".join(c for i in RAW for _, c, _, _ in words(i) if c != "~"))
