"""Script for "₹99 kyun, ₹100 kyun nahi?". Each word is `spoken|caption`.
`*` marks the key word (highlighted), `/` ends an on-screen caption chunk, `~` shares the caption before it."""
RAW = {
    1: "निन्यानवे|*₹99 रुपये...|~ / सौ|*₹100 क्यों|kyun नहीं?|nahi? / एक|Ek रुपये|rupaye से|se किसे|kise फ़र्क़|*fark पड़ता|padta है?|hai? / आपके|Aapke दिमाग़|*dimaag को!|ko!",
    2: "अमेरिका|*America में|mein एक|ek टेस्ट|*test हुआ।|hua / एक|Ek ही|hi ड्रेस,|*dress / तीन|*teen दाम।|*daam / थर्टी|*$34 फ़ोर,|~ थर्टी|*$39 नाइन,|~ और|aur फ़ॉर्टी|*$44 फ़ोर|~ डॉलर।|~",
    3: "सबसे|Sabse ज़्यादा|zyada कौन|kaun सी|si बिकी?|*biki? / सबसे|Sabse सस्ती?|*sasti? / नहीं!|*Nahi! / थर्टी|*$39 नाइन|~ वाली!|wali!",
    4: "क्यों?|*Kyun? / क्योंकि|Kyunki दिमाग़|dimaag दाम|daam को|ko / बाएँ|*left से|se पढ़ता|padhta है।|hai",
    5: "दो|*₹299 सौ|~ निन्यानवे|~ देखा,|dekha / तो|toh दिमाग़|dimaag ने|ne पकड़ा...|pakda / दो!|*2! / तीन|*₹300 सौ|~ देखा,|dekha / तो|toh तीन!|*3!",
    6: "फ़र्क़|Fark सिर्फ़|sirf एक|*₹1 रुपये|~ का,|ka / पर|par लगता|lagta है|hai बहुत|*bahut बड़ा!|*bada!",
    7: "पर|Par ये|ye ट्रिक|*trick / हर|har जगह|jagah नहीं|*nahi चलती।|*chalti / थ्री|*₹360 सिक्स्टी|~ वाले|wale को|ko / थ्री|*₹359 फ़िफ़्टी|~ नाइन|~ कर|kar दो?|do? / असर|Asar लगभग|lagbhag ज़ीरो!|*zero! / क्योंकि|Kyunki पहला|pehla नंबर|number / वही|*wahi रहा।|raha",
    8: "और|Aur कई|kai महँगे|mehenge ब्रांड?|*brand? / वो|Wo सीधा|seedha लिखते|likhte हैं,|hain / पचास|*₹50,000 हज़ार!|~ / क्योंकि|Kyunki उन्हें|unhe सस्ता|*sasta दिखना|dikhna ही|hi नहीं।|*nahi",
    9: "एक|Ek पुरानी|purani कहानी|*kahani भी|bhi है।|hai / दाम|Daam निन्यानवे|*99 रखो,|rakho / तो|toh छुट्टा|*chhutta देने|dene को|ko / गल्ला|*galla खोलना|kholna पड़ेगा,|padega / और|aur नौकर|naukar चोरी|*chori नहीं|nahi कर|kar पाएगा!|payega!",
    10: "पर|Par कितनी|kitni सच?|*sach? / पक्का|Pakka सबूत|*saboot नहीं|*nahi मिलता।|*milta",
    11: "तो|Toh अगली|agli बार,|baar / एक|*₹1 रुपया|~ जोड़कर|jodkar पढ़ना।|*padhna",
    12: "वरना|Warna एक|*₹1 रुपया|~ बचाने|bachane में|mein / पूरे|poore निन्यानवे|*₹99 चले|chale जाएँगे...|jayenge...",
}
TAKES = {"A": [1, 2, 3], "B": [4, 5, 6], "C": [7, 8], "D": [9, 10, 11, 12]}
GAPS = {"A": 1.0, "B": .45, "C": .45}          # a longer breath after the result, so it can be read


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
