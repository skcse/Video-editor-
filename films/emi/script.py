"""Script for "No-cost EMI ka sach". Each word is `spoken|caption`.
`*` marks the key word (highlighted), `/` ends an on-screen caption chunk, `~` shares the caption before it."""
RAW = {
    1: "नो|*No-cost कॉस्ट|~ ईएमआई!|*EMI! / ब्याज|*Byaaj ज़ीरो!|*zero! / तो|Toh बैंक|*bank कमाता|*kamaata कहाँ|*kahan से|se है?|hai?",
    2: "मान|Maan लो,|lo फ़ोन|*phone / बारह|*₹12,000 हज़ार|~ का।|ka / छह|*6 महीने,|*mahine / दो-दो|*₹2,000 हज़ार।|~ / पूरे|Poore बारह|*₹12,000 हज़ार!|~ / सब|Sab सही?|*sahi?",
    3: "नहीं!|*Nahi! / बैंक|*Bank ब्याज|*byaaj लेता|leta है!|hai! / इस|Is मिसाल|misaal में,|mein / क़रीब|kareeb पाँच|*₹540 सौ|~ चालीस|~ रुपये।|rupaye",
    4: "तो|Toh आपको|aapko दिखा|*dikha क्यों|*kyun नहीं?|*nahi? / क्योंकि|Kyunki उतनी|utni छूट,|*chhoot / दुकान|*dukaan या|ya कंपनी|*company दे|de देती|deti है!|hai! / ब्याज|*Byaaj गया|*gaya नहीं...|*nahi... / बस|bas किसी|*kisi और|*aur ने|ne भरा!|*bhara!",
    5: "पर|Par रुको!|*ruko! / उस|Us ब्याज|byaaj पर|par जीएसटी,|*GST / आप|*aap देते|*dete हो!|ho! / और|Aur प्रोसेसिंग|*processing फ़ीस|*fee भी!|bhi!",
    6: "कुल|*Kul मिलाकर?|*milakar? / क़रीब|Kareeb तीन|*₹330 सौ|~ तीस|~ रुपये|rupaye ज़्यादा!|*zyada! / नाम|Naam नो|*no-cost... कॉस्ट...|~ / पर|par कॉस्ट|*cost है!|*hai!",
    7: "और|Aur एक|ek छुपा|*chhupa ख़र्चा!|*kharcha! / पूरा|Poora पैसा|paisa एक|*ek साथ|*saath देते,|dete / तो|toh शायद|shayad डिस्काउंट|*discount मिलता!|*milta!",
    8: "आरबीआई|*RBI ने|ne दो|*2013 हज़ार|~ तेरह|~ में|mein ही|hi कहा|kaha था,|tha / ज़ीरो|*zero परसेंट|*percent ब्याज,|*byaaj / होता|*hota ही|hi नहीं!|*nahi!",
    9: "तो|Toh ईएमआई|*EMI बुरी|*buri नहीं...|*nahi... / बस|bas बटन|button दबाने|dabane से|se पहले,|*pehle / टोटल|*total देखो!|*dekho!",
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
