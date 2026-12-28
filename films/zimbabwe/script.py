"""Script for "14 zero wala note". Each word is `spoken|caption`.
`*` marks the key word (highlighted), `/` ends an on-screen caption chunk, `~` shares the caption before it."""
RAW = {
    1: "इस|Is नोट|*note पर|par / चौदह|*14 ज़ीरो|*zero हैं!|hain! / पर|Par इससे|isse / हफ़्ते|*hafte भर|*bhar का|ka / बस|*bus किराया|*kiraya भी|bhi नहीं|*nahi निकलता|nikalta था!|tha!",
    2: "देश?|Desh? / ज़िम्बाब्वे।|*Zimbabwe / सरकार|*Sarkar के|ke पास|paas पैसा|*paisa कम|*kam पड़ा,|pada / तो|toh उसने|usne नोट|*note छापे।|*chhaape / और|*Aur छापे।|*chhaape / और|*Aur छापे!|*chhaape!",
    3: "पर|Par नोट|*note बढ़े,|*badhe / सामान|*saamaan नहीं!|*nahi! / तो|Toh दाम|*daam भागने|*bhaagne लगे।|lage",
    4: "दो|*2008 हज़ार|~ आठ|~ में|mein / दाम,|daam हर|*har दिन|*din डबल!|*double! / आज|Aaj सौ,|*100 / कल|kal दो|*200 सौ,|~ / परसों|parson चार|*400 सौ!|~",
    5: "हर|Har बार|baar नया|*naya नोट,|*note / और|aur ज़्यादा|*zyada ज़ीरो।|*zero / फिर|Phir आया|aaya ये|ye वाला,|wala / सौ|*100 ट्रिलियन!|*trillion!",
    6: "दो|*2009 हज़ार|~ नौ|~ में|mein / सरकार|*sarkar ने|ne हार|*haar मानी।|*maani / अपना|Apna डॉलर|*dollar ही|hi बंद!|*band!",
    7: "बाद|Baad में|mein बैंक|*bank ने|ne ये|ye नोट|note वापस|*wapas लिया।|*liya / दाम?|*Daam? / सिर्फ़|Sirf चालीस|*40 सेंट!|*cent!",
    8: "और|Aur आज?|*aaj? / कुछ|Kuch डीलर|*dealer इसे|ise / हज़ारों|*hazaaron रुपये|*rupaye में|mein बेचते|bechte हैं!|hain!",
    9: "तो|Toh सरकार|*sarkar नोट|note छापकर|chhaapkar / अमीर|*ameer क्यों|*kyun नहीं|nahi बनती?|banti? / क्योंकि|Kyunki नोट|*note काग़ज़|*kaagaz है...|hai... / असली|asli चीज़|cheez भरोसा|*bharosa है।|hai",
}
TAKES = {"A": [1, 2, 3], "B": [4, 5], "C": [6, 7], "D": [8, 9]}
GAPS = {"A": .45, "B": .45, "C": .40}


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
