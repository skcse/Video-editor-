"""Script for "Isne Taj Mahal kaise bech diya?". Each word is `spoken|caption`.
`*` marks the key word (highlighted), `/` ends an on-screen caption chunk, `~` shares the caption before it."""
RAW = {
    1: "कहते|Kehte हैं,|hain / इस|is आदमी|*aadmi ने|ne / ताज|*Taj महल|*Mahal बेच|*bech दिया!|*diya! / एक|Ek बार|baar नहीं,|nahi / तीन|*teen बार!|*baar!",
    2: "नाम?|Naam? / नटवरलाल।|*Natwarlal / काम?|Kaam? / लोगों|Logon को|ko ठगना।|*thagna / कभी|Kabhi सरकारी|*sarkari अफ़सर,|*afsar / कभी|kabhi कोई|koi और!|*aur!",
    3: "दुकान|*Dukaan से|se माल|*maal लेता,|leta / नकली|*nakli ड्राफ़्ट|*draft देता,|deta / और|aur... ग़ायब!|*gaayab!",
    4: "आठ|*8 राज्यों|*rajyon की|ki पुलिस|police पीछे।|peeche / सौ|*100+ से|~ ज़्यादा|~ केस।|*case / सज़ा?|Saza? / एक|*113 सौ|~ तेरह|~ साल!|*saal!",
    5: "पर|Par जेल|*jail उसे|use / रोक|*rok नहीं|*nahi पाई।|paayi / वो|Wo बार-बार|*baar-baar भागा।|*bhaaga",
    6: "उन्नीस|*1996 सौ|~ छियानवे।|~ / उम्र|Umar चौरासी|*84 साल,|saal / व्हीलचेयर|*wheelchair पर।|par / दिल्ली|*Delhi स्टेशन,|*station / पुलिस|police साथ|saath में...|mein... / और|aur वो|wo फिर|*phir ग़ायब!|*gaayab!",
    7: "फिर|Phir मौत|*maut भी|bhi दो|*do बार!|*baar! / भाई|*Bhai बोला,|bola / उन्नीस|*1996 सौ|~ छियानवे|~ में।|mein / वकील|*Vakeel बोला,|bola / दो|*2009 हज़ार|~ नौ|~ में!|mein!",
    8: "और|Aur ताज|*Taj महल?|*Mahal? / किसने|*Kisne ख़रीदा,|*khareeda / कब|*kab ख़रीदा?|*khareeda? / पक्का|Pakka सबूत|*saboot हमें|humein नहीं|*nahi मिला।|mila",
    9: "तो|Toh उसने|usne ताज|*Taj महल|*Mahal बेचा...|*becha... / या|ya हमें|*humein ये|ye कहानी?|*kahani?",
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
