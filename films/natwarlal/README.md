# Isne Taj Mahal kaise bech diya? (Natwarlal)

A vertical Short for "Aisa Kyun?" (playlist: Paisa Kyun?). Same premium-object look as `films/vault`, with its own colours, objects and a sneaky heist tune. Natwarlal is shown as a hat, dark glasses and a moustache with nobody inside: no real person's likeness is used. It ends on a question that loops back to the first picture.

## Make it again
Shared tools: `films/voice` (voice and word check), `films/gold` (`motion.py`, `models.py`, `soundkit.py`, `settle.py`), `films/plassey/align.py`. Full steps: `films/HOW_TO_MAKE.md`.
1. Voice parts A-3, B-5, C-5, D-3 (part and seed), then `align.py` and `settle.py`, give `audio/voice.flac` and `audio/words.json`
2. `blender-python things.py objects` and `blender-python opening.py cinema`; copy `stamp.png` (gold), `tophat.png` (ninety-nine), `ledger.png`, `lens.png`, `oldcoin/` (vault) into `objects/`
3. `python3 sound.py`, then `python3 film.py OUT.mp4 --audio audio/mix.wav`

## What the video says, and where it comes from
Read from search summaries of these pages; the pages themselves could not be opened.

| Claim | Source and limits |
|---|---|
| He "sold" the Taj Mahal three times | Legend. Wikipedia says "supposedly"; no police or court record was found. The video opens with "Kehte hain" and says "Pakka saboot humein nahi mila" |
| Real name Mithilesh Kumar Srivastava | Wikipedia, "Natwarlal" |
| Took goods from shops and paid with forged bank drafts | Wirally, "Facts about Natwarlal, the conman" |
| Wanted by the police of 8 states, over 100 cases, 113 years of sentences in all | Wikipedia and Zee News, "Natwarlal: 10 things about conman" |
| Escaped again and again | Counts differ (8, 9 or 10), so the video says "baar-baar" |
| 1996: vanished at New Delhi station, aged 84, in a wheelchair, with police escort | Zee News and others. Most say 24 June, one says 4 June; one gives his age as 86 |
| Two deaths: brother says 1996, lawyer says 2009 | Wikipedia. The brother says he cremated him in Ranchi; the lawyer gives 25 July 2009 |

Links: https://en.wikipedia.org/wiki/Natwarlal , https://zeenews.india.com/news/india/natwarlal-10-things-about-conman-who-sold-taj-mahal-parliament-several-times_1833677.html , https://wirally.com/facts-about-natwarlal-the-conman/
