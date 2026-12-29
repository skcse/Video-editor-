# No-cost EMI... toh bank kamaata kahan se hai?

A vertical Short for "Aisa Kyun?" (playlist: Paisa Kyun?). Same premium-object look as `films/lift`, with its own colours, objects and a shiny mall-disco tune that the bill keeps interrupting. The idea came from the channel owner. The last shot returns to the first, so it loops.

## Make it again
Shared tools: `films/voice` (voice and word check), `films/gold` (`motion.py`, `models.py`, `soundkit.py`, `settle.py`), `films/plassey/align.py`. Full steps: `films/HOW_TO_MAKE.md`.
1. Voice parts (part and seed) A-12, B-5, C-5, D-7, then `align.py`, `settle.py`, `fixtimes.py` and `hold.py` (a half-second pause on the pile of coins), give `audio/voice.flac` and `audio/words.json`
2. `python3 screen.py`, then `blender-python things.py objects` and `blender-python opening.py cinema`; copy `bank.png` (zimbabwe) and `lens.png` (vault) into `objects/`
3. `python3 sound.py`, then `python3 film.py OUT.mp4 --audio audio/mix.wav`

## The sum (an example, not a real offer)
Phone ₹12,000, six payments of ₹2,000, interest 16% a year (1.333% a month), processing fee ₹199.
- What six payments of ₹2,000 are worth today at that rate: ₹11,459. So the interest is ₹541, and the shop or brand takes ₹541 off the price to match it.
- GST on the interest: 18% of ₹541 = ₹97. Fee ₹199, GST on it ₹36.
- Paid beyond ₹12,000: 97 + 199 + 36 = **₹332**, said as "kareeb ₹330". Total ₹12,332.
- At 13% to 18% interest the extra comes to about ₹314 to ₹344.

## What the video says, and where it comes from
Read from search summaries of these pages, not the full pages.

| Claim | Source and limits |
|---|---|
| The bank still charges interest | Razorpay offer documents; SBI Card terms ("interest subvention") |
| The shop or company gives a discount of the same size | Razorpay: the merchant bears the cost as an upfront discount. SBI Card: brands or manufacturers bear it |
| You pay GST on that interest | Several explainers agree (18%). Not checked against a tax document |
| And often a processing fee | Fees seen in 2026: ₹45 to ₹299 plus GST, by card. Some offers waive it |
| Paying at once might have brought a discount | Often true in sales, not always, so the video says "shayad" |
| RBI, 2013: zero percent interest does not exist | RBI circular of 17 September 2013: "the very concept of zero percent interest is non-existent". It told banks not to hide interest in fees. It is not described as a ban |

The film says EMI is not bad, only that the total should be checked first. The RBI page is a plain drawing with a quoted line, not a copy of the document.

Links: https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=8461 , https://razorpay.com/docs/payments/offers/no-cost-emi/faqs , https://www.sbicard.com/sbi-card-en/assets/docs/html/personal/offers/calculator/cal-tc.html
