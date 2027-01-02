"""Outlier Desk for Hindi and Hinglish Shorts: finds videos of small channels that did far better than that channel's usual video.
python3 tools/outlier_desk.py OUT.json [topic ...]      public YouTube pages only, a few requests at a time"""
import json, re, statistics, subprocess, sys, urllib.parse
from concurrent.futures import ThreadPoolExecutor
TOPICS = ["lift me fas jaye to kya kare", "brake fail ho jaye to", "train ka toilet kahan jata hai", "airport luggage kahan jata hai", "aisa kyun hota hai 3d animation", "kaise kaam karta hai 3d animation hindi", "agar ye ho jaye to kya hoga", "jaan kaise bachaye 3d", "sardi me ye galti mat karna", "geyser blast kaise hota hai", "saap kaat le to kya kare", "building me aag lag jaye to", "car pani me gir jaye to", "truck blind spot bike", "dam kaise banta hai 3d", "metro tunnel kaise banti hai", "upi payment kaise kaam karta hai", "gas cylinder blast se kaise bache", "pressure cooker kaise kaam karta hai", "flight me door khul jaye to"]
def page(u): return subprocess.run(["curl", "-s", "-L", "-m", "20", "-H", "Accept-Language: en", u], capture_output=True, text=True).stdout
def num(s):
    m = re.search(r"([\d.,]+)\s*(billion|million|thousand|B|M|K)?", s)
    return int(float(m[1].replace(",", "")) * {"billion": 1e9, "B": 1e9, "million": 1e6, "M": 1e6, "thousand": 1e3, "K": 1e3}.get(m[2], 1)) if m else 0
def shorts(html):
    """[(id, title, views, age)] of every Short on a page"""
    out = {}
    for v, t in re.findall(r'"shortsLockupViewModel":\{"entityId":"shorts-shelf-item-([\w-]{11})","accessibilityText":"((?:[^"\\]|\\.)*)"', html):
        a = re.match(r"(.*), ([\d.,]+ ?(?:billion|million|thousand)?) views?(?:, ([^,]*? ago))? - play Short", json.loads(f'"{t}"'), re.S)
        if a: out[v] = (v, a[1], num(a[2]), a[3] or "")
    return list(out.values())
def search(q): return [(q, *s) for s in shorts(page("https://www.youtube.com/results?search_query=" + urllib.parse.quote(q + " shorts")))]
def owner(v):
    try: d = json.loads(page(f"https://www.youtube.com/oembed?url=https://www.youtube.com/shorts/{v}&format=json")); return d["author_name"], d["author_url"]
    except Exception: return None
def channel(u): h = page(u + "/shorts"); s = re.search(r"([\d.,]+ ?(?:K|M|B|thousand|million|billion)?) subscribers?", h); v = [x[2] for x in shorts(h)]; return num(s[1]) if s else None, statistics.median(v) if len(v) >= 5 else None, len(v)
if __name__ == "__main__":
    topics = sys.argv[2:] or TOPICS
    with ThreadPoolExecutor(4) as ex:
        found = {}
        for r in ex.map(search, topics): [found.setdefault(s[1], s) for s in r]
        top = sorted((s for s in found.values() if s[3] >= 300_000), key=lambda s: -s[3])[:90]; who = dict(zip([s[1] for s in top], ex.map(owner, [s[1] for s in top]))); urls = sorted({w[1] for w in who.values() if w}); ch = dict(zip(urls, ex.map(channel, urls)))
    rows = []
    for q, v, title, n, age in top:
        if not who[v]: continue
        subs, med, k = ch[who[v][1]]
        if med and subs is not None: rows.append(dict(video=f"https://www.youtube.com/shorts/{v}", title=title, views=n, age=age, channel=who[v][0], subscribers=subs, usual=int(med), times=round(n / max(med, 1), 1), topic=q))
    rows.sort(key=lambda r: -r["times"]); json.dump(rows, open(sys.argv[1], "w"), ensure_ascii=False, indent=1); print(len(found), "Shorts seen,", len(rows), "compared with their channel"); new = lambda r: re.match(r"\d+ (minute|hour|day|week)", r["age"]) or re.match(r"[1-3] month", r["age"])
    show = lambda r: print(f"{r['times']:>8}x {r['views']/1e6:6.1f}M views, {r['subscribers']:>8} subscribers, usual {r['usual']:>7} | {r['age']:>13} | {r['title'][:72]} | {r['channel'][:22]}")
    print("FRESH (up to 3 months old)"); [show(r) for r in rows if new(r)]; print("ALL TIME"); [show(r) for r in rows[:25]]
