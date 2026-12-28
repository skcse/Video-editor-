"""Parle-G in 13 clay scenes. Every action hangs on a spoken word: W(line, word) is when that word starts.
blender-python film.py OUT_DIR WIDTH SAMPLES [--shots a,b] [--part i/n] [--times 1.2,3.4] [--fps 15]"""
import sys, os, json, math, pathlib, time, argparse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import bpy, script, toon as T
from toon import *

def load():
    f = HERE / "audio/words.json"
    if f.exists(): d = json.load(open(f)); return {int(k): v for k, v in d["words"].items()}, d["duration"]
    w, t = {}, .2                                  # no recording yet: guess
    for l in script.RAW:
        w[l] = []
        for sp, *_ in script.words(l): d = .16 + .045 * len(sp); w[l].append([t, t + d]); t += d
        t += .25
    return w, t + .8
WORDS, DUR = load()
W = lambda l, j: WORDS[l][j][0]
E = lambda l: WORDS[l][-1][1]
def talk(t):
    for l in WORDS.values():
        for a, b in l:
            if a <= t < b: return .16 + .5 * abs(math.sin(t * 13))
    return 0.


def pyramid(cam):
    studio("#12908a", "#0f7d78"); boss = Person("boss", size=.66); pk = []
    for r, n in enumerate((4, 3, 2, 1)):
        for i in range(n): pk.append((r, i - (n - 1) / 2, Packet(size=.66)))
    sg = sign(None, (0, 0, 0), "₹4", "₹4.50", (1.9, .95), fs=.85, fs2=.66); c = coin(None, (0, 0, 0), 1.7); pc = text(None, "-40%", (0, 0, 0), 1.3, mat("#ff4a2e", .35, .4), ex=.12, bev=.03)
    up, co, go = W(1, 6), W(1, 8), W(2, 4); H = .535
    def f(t):
        fall = drop(t, go + .1, .5); k = 1 - fall
        for r, x, p in pk:
            if r == 0:
                s = 1 if x > 0 else -1; u = clamp((t - go) / 1.0) ** 1.15; j = math.sin(t * 40 + x) * .02 * ramp(t, W(2, 1), .8) * (t < go); d = 1.2 if abs(x) > 1 else 1.0
                p.root.location = (x * 1.3 + j + s * u * 5.5 * d, -2.6 * u, H/2 + math.sin(min(1, u * 1.1) * pi) * (1.5 if abs(x) > 1 else 2.3)); p.root.rotation_euler = (0, s * u * 5, 0)
            else: p.root.location = (x * 1.3 + wob(t, go + .2, .04), 0, H/2 + r * H - fall * H); p.root.rotation_euler = (0, wob(t, go + .15, .10, 3.5, 4) * (1 if r % 2 else -1), 0)
        top = 4 * H - fall * H; sh = ramp(t, go, .12); turnd = pi * back(clamp((t - up) / .5), 1.4); calm = ramp(t, go + .9, .4)
        pump = (1 - ramp(t, co + .6, .4)); hz = 2.72 + .13 * abs(math.sin(t * 5.2)) * pump; air = .55 * math.sin(clamp((t - go) / .5) * pi) + .34 * math.sin(clamp((t - up + .05) / .42) * pi) + .10 * abs(math.sin(t * 5.2)) * pump * (t < up)
        boss.pose(t, loc=(0, 0, top + air), dz=-.12 * ramp(t, go + .45, .12) + .1 * ramp(t, go + .7, .3), side=(3 + 5 * pump) * math.sin(t * 5.2) + wob(t, go + .4, 14, 2.5, 3), head=(-6 + 16 * sh, 0, 0), look=(0, mix(.5, -1, sh)), eye=1 + .3 * sh, brow=.4 + 1.2 * sh, tilt=mix(-.3, .8, sh), smile=mix(1, -.9, sh), open=mix(.55 * (t < co + .8), .95, sh), sweat=sh, L=(-.78, -.25, hz), R=(.78, -.25, hz))
        sg.location = (.0, .05, top + air + hz * .66 + .98 + wob(t, up + .3, .08)); sg.rotation_euler = (0, wob(t, up, .16, 3, 3), turnd)
        u = drop(t, co - .12, .75); c.location = (.15, -2.2, mix(9.5, .86, u)); c.rotation_euler = (0, .12, max(0, 1 - ramp(t, co - .2, 1.3)) * 14 + wob(t, co + .5, .3, 1.2, 1.4)); c.location.x += 6 * clamp((t - W(2, 0)) / .7) ** 2
        q = pop(t, go + .05); pc.scale = (max(.001, q),) * 3; pc.location = (0, -1.4, 5.6); pc.rotation_euler = (pi/2, wob(t, go, .2, 3, 3) - .06, 0); pc.hide_render = q <= 0
        z = ramp(t, co - .5, .9); D = mix(8.2, 12.6, z); s = wob(t, co + .12, .08, 9, 7) + wob(t, go + .45, .12, 9, 6); m = ramp(t, go + .7, 1.6); D = mix(D, 9.9, m); aim(cam, (mix(-1.6, .3, ramp(t, 0, 2.2)), -D, mix(3.6, 2.9, z) + s), (0, 0, mix(3.05, 1.75, z) + .5 * ramp(t, W(2, 2), .5) + .95 * m + s))
    return f


def shop_set():
    studio("#f3b45c", "#c9803a"); cols = ["#e4472b", "#ffc83d", "#3fae90", "#8a5fe0", "#f28f3b", "#3f9fd0", "#e05a92"]
    for r, z in enumerate((2.0, 3.15, 4.3)):
        box(None, (0, 2.6, z), (8.4, .9, .12), mat("#9a5526", .7), .03)
        for i in range(9):
            x = -3.6 + i * .9; h = .55 + rnd(i * 3 + r) * .3; c = cols[int(rnd(i * 7 + r * 31) * 7)]
            if (i + r) % 3 == 0: can(None, (x, 2.4, z + .06 + h/2), .3, h, mat("#e8f4f4", .1, .7), .08); can(None, (x, 2.4, z + .1 + h), .31, .13, mat("#e4472b", .4), .03)
            else: box(None, (x, 2.4, z + .06 + h/2), (.62, .5, h), mat(c, .5, .2), .05); box(None, (x, 2.13, z + .1 + h/2), (.4, .03, h * .4), mat("#fff6e6", .6), .01)
    for i in range(11): box(None, (-4 + i * .8, 1.1, 5.75), (.8, 1.6, .16), mat("#e4372b" if i % 2 else "#fff3dc", .7), .05, (.5, 0, 0)); ball(None, (-4 + i * .8, .35, 5.32), (.4, .1, .24), mat("#e4372b" if i % 2 else "#fff3dc", .7))
    box(None, (0, .3, .62), (6.4, .9, 1.25), mat("#b8662f", .6), .06); box(None, (0, .25, 1.3), (6.7, 1.15, .16), mat("#e39a55", .45, .2), .05)
    for x in (-2.1, -.7, .7, 2.1): box(None, (x, -.16, .62), (1.1, .05, .8), mat("#a55826", .6), .02)


def shop(cam):
    shop_set(); un = Person("uncle", (.35, 1.15, .35), size=.86, seed=1); he = Person("hero", size=.86, seed=.4); sg = sign(None, (0, 0, 0), "₹4", "₹4.50", (1.35, .85), fs=.8, fs2=.52); yr = sign(None, (0, 0, 0), "2004", size=(1.7, .8), color="#1d1a2b", ink="#ffc83d", frame="#ffc83d", fs=.7); p = Packet(loc=(-.35, -.05, 1.66), size=.62)
    fl, t0 = W(3, 8), W(3, 0)
    def f(t):
        a = ramp(t, t0 - .15, 1.15, lambda u: u); s = ramp(t, fl + .1, .18); x = mix(-3.4, -1.05, a)
        if a < 1: he.walk(t, 2.0, loc=(x, -1.15, 0), face=68, look=(.4, 0), smile=.9)
        else:
            g = ramp(t, t0 + 1.0, .3); he.pose(t, loc=(x, -1.15, 0), face=mix(68, 38, g), lean=-3 + 10 * s, head=(0, 5 * math.sin(t * 3) * (1 - s), 0), look=(.6, .2), eye=1 + .28 * s, brow=1.5 * s, tilt=.5 * s, smile=mix(.8, -.8, s), open=mix(.1, .9, s), L=vkeys(t, (fl, (-.6, -.5, 1.2)), (fl + .25, (-.62, -.45, 2.5))), R=vkeys(t, (t0 + 1.1, (.6, -.3, 1.1)), (t0 + 1.5, (.45, -.95, 1.75)), (fl + .1, (.45, -.95, 1.75)), (fl + .35, (.66, -.45, 2.5))), dz=.05 * math.sin(clamp((t - fl - .1) / .3) * pi))
        un.pose(t, look=(-.5, -.2), smile=mix(.6, -.2, s), brow=.9 * s, side=4 * math.sin(t * 2.6), head=(0, 6 * math.sin(t * (2.6 + 2.4 * s)), 0), L=(-.75, -.75, 1.4), R=vkeys(t, (fl - .3, (.75, -.7, 1.35)), (fl - .05, (.75, -.95, 1.75)), (fl + .4, (.75, -.95, 1.75)), (fl + .7, (1.0, -.5, 1.8))))
        sg.location = (1.12, -.12, 1.9); sg.rotation_euler = (0, wob(t, fl, .15, 3, 3), pi * back(clamp((t - fl + .05) / .5), 1.5)); q = pop(t, W(3, 1)); yr.scale = (max(.001, q),) * 3; yr.location = (0, -.6, 4.75 + .04 * math.sin(t * 3)); yr.rotation_euler = (0, wob(t, W(3, 1), .2, 3, 3), 0)
        z = ramp(t, fl, .5); aim(cam, (mix(-.5, .3, a), -mix(12.2, 11.2, z), 2.9), (0, 0, mix(1.75, 1.7, z)))
    return f


def leave(cam):
    shop_set(); un = Person("uncle", (0, 1.15, .35), size=.86, seed=1); sg = sign(None, (1.35, -.12, 1.9), "₹4.50", size=(1.35, .85), fs=.52, ink="#e4372b"); t0 = W(4, 0) - .1
    for i in range(3): Packet(loc=(-1.7 + i * .55, -.05, 1.66), size=.5, back_text=None).root.rotation_euler[2] = .5
    who = [Person(n, size=s, seed=i * .23) for i, (n, s) in enumerate((("hero", .84), ("aunty", .82), ("man", .9), ("girl", .74)))]
    def f(t):
        for i, p in enumerate(who):
            x = -1.5 + i * 1.05 + (t - t0) * 1.55 - .5; p.walk(t, 1.9, .4, loc=(x, -1.2 - .5 * (i % 2), 0), face=72, look=(.5, 0), smile=-.9, tilt=-1, brow=-.3, head=(0, 0, 0))
        u = ramp(t, t0 + .4, .4); un.pose(t, look=(.7, -.1), smile=-.9, open=.55 * abs(math.sin(t * 7)) * u, brow=1.2, tilt=.9, side=6 * u, L=(-.6, -.7, 1.5), R=vkeys(t, (t0 + .3, (.7, -.6, 1.4)), (t0 + .7, (1.05, -.7, 2.0 + .1 * math.sin(t * 9)))))
        aim(cam, (.6, -11.6, 2.9), (.1, 0, 1.7))
    return f


def letter(i):
    r = empty(); box(r, (0, 0, 0), (.95, .07, .62), mat("#fff6e4", .6), .02)
    for k in (-1, 1): box(r, (k * .22, -.045, .1), (.6, .02, .028), mat("#a8977c", .6), .008, (0, k * .62, 0))
    ball(r, (0, -.07, -.04), (.17, .06, .17), mat("#e4372b", .4, .4))
    for k in (-1, 1): ball(r, (k * .06, -.13, -.02), (.02, .012, .026), mat("#1d1a2b", .4)); box(r, (k * .07, -.13, .035), (.08, .014, .018), mat("#1d1a2b", .4), .005, (0, k * .5 * -1, 0))
    box(r, (0, -.13, -.1), (.09, .014, .018), mat("#1d1a2b", .4), .005); return r


def letters(cam):
    studio("#4c63c9", "#3a4ea8"); box(None, (0, 0, 1.0), (4.3, 1.5, .18), mat("#a55a2a", .45, .3), .06)
    for x in (-1.8, 1.8): box(None, (x, 0, .45), (.5, 1.2, .95), mat("#8a4620", .6), .05)
    boss = Person("boss", (0, 1.25, .25), size=1.0); L = []; t0, pn, bk = W(4, 6), W(5, 1), W(5, 3); n = 46
    for i in range(n):
        a = i / n; ly = int(i / 8); x = (rnd(i) - .5) * (3.7 - ly * .35); y = -.75 + rnd(i + 50) * .75; z = 1.18 + ly * .24 + rnd(i + 9) * .12
        if i % 6 == 5: x, y, z = (rnd(i) - .5) * 4.4, -1.6 - rnd(i) * .8, .12 + rnd(i + 3) * .2
        L.append((letter(i), t0 + .15 + a * (W(5, 0) - t0 - .3), (x, y, z), (rnd(i + 70) - .5) * 1.3))
    sg = sign(None, (0, 0, 0), "₹4", "₹4.50", (1.9, 1.0), fs=.9, fs2=.68, ink="#0f8a50")
    def f(t):
        s = ramp(t, pn, .15); b = ramp(t, bk, .35, back); jig = .05 * s * (1 - b) * math.sin(t * 45)
        for o, at, (x, y, z), r in L:
            u = clamp((t - at + .5) / .5); hop = .5 * math.sin(clamp((t - bk) / .45) * pi) * (z > .5); spread = 1 + .25 * ramp(t, bk, .3) * (z > .5); o.location = (x * spread + (1 - u) * r, y, mix(8.5, z, u * u) + hop); o.rotation_euler = (-.75 * (1 if z > .5 else 1.5), r * .8 + (1 - u) * 5 * r + hop * r, r * .3); show(o, u > 0)
        boss.pose(t, loc=(0, 1.25 - .35 * b, .25 + .75 * b), dz=-.25 + .25 * b, side=jig * 60, head=(6 - 10 * b, jig * 40, 0), look=(math.sin(t * 3) * .7 * (1 - b), mix(.8, 0, s)), eye=1 + .3 * s * (1 - .7 * b), brow=.8 + .8 * s, tilt=.9 * (1 - b * .4), smile=mix(-.7, .5, b), open=mix(.5 + .3 * math.sin(t * 8), .7 * s, s) * (1 - .4 * b), sweat=1, L=vkeys(t, (pn, (-.75, -.35, 1.6)), (pn + .2, (-.62, -.42, 2.5)), (bk, (-.62, -.42, 2.5)), (bk + .3, (-.72, -.45, 3.05))), R=vkeys(t, (pn, (.75, -.35, 1.6)), (pn + .2, (.62, -.42, 2.5)), (bk, (.62, -.42, 2.5)), (bk + .3, (.72, -.45, 3.05))))
        sg.location = (0, .75, mix(1.2, 5.2, b)); show(sg, b > .02); sg.rotation_euler = (0, wob(t, bk + .3, .12, 3, 3), pi * (1 + back(clamp((t - W(5, 5) + .1) / .45), 1.4)))
        z = ramp(t, pn, .5); aim(cam, (.3 * math.sin(t), -mix(12.4, 11.2, z), 3.3), (0, 0, mix(2.05, 2.35, b)))
    return f


def squeeze(cam):
    studio("#c8385a", "#a82c4b"); boss = Person("boss", size=.78); items = [("AATA", "#d9b27a", W(6, 5)), ("CHEENI", "#f3efe6", W(6, 7)), ("TEL", "#f2a51c", W(6, 9))]; h = .74; S = []
    for n, c, at in items:
        r = empty(); (box(r, (0, 0, 0), (2.9, 1.3, h), mat(c, .8), .26) if n != "TEL" else box(r, (0, 0, 0), (2.9, 1.3, h), mat(c, .25, .5), .08)); text(r, n, (0, -.665, 0), .56, mat("#7a2a18" if n != "TEL" else "#ffffff", .5)); a = text(r, "▲" if False else "+", (1.12, -.67, 0), .7, mat("#e4372b", .4)); S.append((r, at))
    cl = empty(None, (0, 0, 4.2)); box(cl, (0, 0, .34), (4.6, 1.7, .68), mat("#1d1a2b", .5), .08); text(cl, "₹4 SE ZYADA NAHI", (0, -.87, .34), .43, mat("#ffc83d", .4))
    for x in (-1.7, 1.7): can(cl, (x, 0, 3.2), .06, 5.2, mat("#1d1a2b", .5))
    no = W(6, 15); t0 = W(6, 0)
    def f(t):
        base = 0
        for i, (r, at) in enumerate(S):
            above = sum(h * ramp(t, a2 - .08, .28, back) for _, a2 in S[i+1:]); u = ramp(t, at - .08, .28, back); r.location = (0, 0, -h/2 + h * u - (1 - u) * .2 + above); r.scale = (1, 1, 1); r.rotation_euler = (0, wob(t, at, .05, 4, 4), 0); show(r, t > at - .1); base += h * u if t > at - .1 else 0
        heave = .07 * max(0, math.sin((t - S[2][1]) * 7)) * (t > S[2][1] + .3); base += heave
        for r, _ in S: r.location[2] += heave
        room = 4.2 - base; need = 3.42 * .78; q = min(1, room / need); p = clamp(base / (3 * h)); sh = ramp(t, no, .1); cl.location[2] = 4.2 + wob(t, no, .05, 8, 4); tz = min(3.15, room / (.78 * q) - .1)
        i = 1 - ramp(t, W(6, 5) - .3, .3); boss.pose(t, loc=(0, -.05, base), squash=q, side=p * 3 * math.sin(t * 22) + i * 5 * math.sin(t * 3), head=(-4 + 6 * i, p * 4 * math.sin(t * 17), i * 24 * math.sin(t * 4.2)), look=(math.sin(t * 2.4) * .5, .5 - 1.0 * (p < .9) * p), eye=1 + .25 * p, brow=.5 + p, tilt=.8, smile=mix(.1, -1, p), open=mix(.1, .75, p) + .2 * sh, sweat=min(1, .4 + p), L=(mix(-.7, -.85, p), -.2, mix(1.1, tz, p)), R=(mix(mix(.7, .62, i), .85, p), mix(-.2, -.45, i), mix(mix(1.1, 2.5, i), tz, p)))
        z = ramp(t, W(6, 5) - .25, .5); y = ramp(t, t0, E(6) - t0); aim(cam, (.5 - y, -mix(7.6, 11.9, z), mix(2.2, 2.7, z)), (0, 0, mix(1.25, 1.95, z)))
    return f


def ask(cam):
    studio("#6a48d0", "#5838b4"); he = Person("hero", size=1.0, seed=.8); Q = [text(None, "?", (0, 0, 0), .9 + .5 * rnd(i), mat(("#ffc83d", "#ff5a3c", "#5fd0c4")[i % 3], .35, .4), ex=.09, bev=.03) for i in range(8)]; t0, k = W(7, 0), W(7, 3)
    def f(t):
        for i, q in enumerate(Q):
            a = i / 8 * 2 * pi + t * .5; s = pop(t, k - .3 + i * .05); q.location = (math.cos(a) * 1.9, 1.0 + .3 * math.sin(a), 2.55 + math.sin(a) * 1.75); q.scale = (max(.001, s),) * 3; q.rotation_euler = (pi/2, .3 * math.sin(t * 2 + i), .5 * math.sin(t * 1.7 + i))
        p = ramp(t, t0 - .1, .3, back); g = ramp(t, k, .3); he.pose(t, lean=4 * p, head=(4, 7 * g * math.sin(t * 3), 0), look=(0, 0), brow=.4 + .9 * g, tilt=.3 * g, smile=.6, open=talk(t), R=vkeys(t, (t0 - .1, (.7, -.3, 1.2)), (t0 + .2, (.3, -1.25, 1.75)), (k, (.3, -1.25, 1.75)), (k + .3, (.95, -.5, 1.95))), L=vkeys(t, (k, (-.7, -.2, 1.1)), (k + .3, (-.95, -.5, 1.95))))
        z = ramp(t, t0, .9); aim(cam, (0, -mix(7.2, 6.5, z), 2.6), (0, 0, 1.95))
    return f


def touch(cam):
    studio("#ef7a35", "#d5642a"); boss = Person("boss", (0, .5, 0), size=1.0); pk = Packet(face=True, size=.92); sg = sign(None, (0, 0, 0), "₹4", size=(1.3, 1.0), fs=.85)
    for x in (-1.45, 1.4): can(None, (x, -.55, .5), .72, 1.0, mat("#fff0d6", .5, .3), .08); can(None, (x, -.55, 1.03), .8, .12, mat("#e4372b", .4, .4), .04)
    a0, no, pkt, sq = W(8, 2), W(8, 5), W(8, 7), W(8, 8)
    def f(t):
        r = ramp(t, a0 - .1, .4); n = ramp(t, no - .05, .2); g = ramp(t, pkt - .15, .3); s = ramp(t, sq, .35, back); fz = mix(1, .56, s)
        shake = 14 * math.sin((t - no) * 16) * n * (1 - g); hw = .92 * .97 * fz + .12
        boss.pose(t, side=mix(-7 * r, 9, g), lean=4 * g, head=(7, 0, mix(-28 * r, 30, g) + shake), look=(mix(-.7 * r, .8, g), -.5), brow=mix(.5, .2, g), tilt=mix(.6, -1, g), smile=mix(-.3, 1, g), open=mix(.15, .55 * s, g), sweat=(1 - g) * r,
            L=vkeys(t, (a0 - .1, (-.7, -.3, 1.2)), (a0 + .3, (-1.3, -.95, 2.42)), (no, (-1.3, -.95, 2.42)), (no + .2, (-.8, -.6, 2.75)), (pkt - .1, (-.8, -.6, 2.75)), (pkt + .25, (1.4 - hw, -1.1, 1.62))) if s <= 0 else (1.4 - hw, -1.1, 1.62),
            R=vkeys(t, (pkt - .1, (.7, -.3, 1.2)), (pkt + .25, (1.4 + hw, -1.1, 1.62))) if s <= 0 else (1.4 + hw, -1.1, 1.62))
        pk.root.location = (1.4, -.6, 1.5); pk.set(fz, t, max(ramp(t, pkt - .1, .2) * (1 - .3 * s), 0)); pk.root.rotation_euler[1] = wob(t, sq + .2, .12, 4, 4)
        sg.location = (-1.45, -.6, 1.65); sg.rotation_euler = (0, .02 * math.sin(t * 2), 0); z = ramp(t, pkt - .1, .5); aim(cam, (mix(-.4, .5, z), -mix(12, 10.8, z), 3), (mix(0, .25, z), 0, 1.7))
    return f


def weigh(cam):
    studio("#2487c4", "#1c6fa4"); G = [(100, W(9, 0) - .5), (88, W(9, 5)), (82.5, W(9, 7)), (55, W(9, 15))]; pk = Packet(size=1.75)
    box(None, (0, .1, .62), (3.7, 1.7, 1.1), mat("#fff0d6", .5, .3), .16); box(None, (0, .1, 1.5), (3.9, 1.8, .16), mat("#c9d3da", .2, 0, .8), .06); can(None, (0, .1, 1.28), .5, .4, mat("#8d99a6", .3, 0, .8)); box(None, (0, -.77, .64), (2.7, .1, .78), mat("#14202b", .3, .5), .05); nm = [text(None, f"{g:g} g", (0, -.84, .64), .72, mat("#7dffb0", .4, 0, 0, 1.6), ex=.01, bev=0) for g, _ in G]
    for k in (-1, 1):
        for i in range(6): box(None, (k * 1.72, -.1, 1.75 + i * .27), (.05, .05, .15), mat("#ffffff", .5), .015)
    B = []
    for j, (g, at) in enumerate(G[1:]):
        for i in range((2, 1, 4)[j]): B.append((*biscuit(None, (0, 0, 0), .8, True), at + i * .09, 1 if (i + j) % 2 else -1, i))
    yr = sign(None, (0, .4, 5.2), "2022", size=(1.9, .85), color="#1d1a2b", ink="#ffc83d", frame="#ffc83d", fs=.75); y0 = W(9, 10)
    def f(t):
        w = 100.; hit = 0
        for g, at in G[1:]: w = mix(w, g, ramp(t, at, .3, back)); hit += wob(t, at + .05, .06, 5, 5)
        cur = max(i for i, (_, at) in enumerate(G) if t >= at); [setattr(o, "hide_render", i != cur) for i, o in enumerate(nm)]; pk.set(w / 100, t); pk.root.location = (0, -.05, 2.28 + abs(hit)); pk.root.rotation_euler = (0, hit, 0)
        for r, run, at, s, i in B:
            u = t - at; show(r, u > 0)
            if u > 0:
                j = clamp(u / .55); land = .43 if u > .55 else 0; z = mix(2.3, .43, j * j) + math.sin(j * pi) * 1.0; r.location = (s * (1.1 + j * .55 + max(0, u - .55) * 1.7), -1.5 - .3 * i, z + (.08 * abs(math.sin(t * 20)) if u > .55 else 0)); r.rotation_euler = (0, s * j * 6.28 + (s * .18 if u > .55 else 0), 0); run(t)
        q = pop(t, y0); yr.scale = (max(.001, q),) * 3; yr.rotation_euler = (0, wob(t, y0, .2, 3, 3), 0); z = ramp(t, y0, .8); aim(cam, (.5 * math.sin(t * .7), -mix(11.6, 11.2, z), 3.1), (0, 0, mix(1.95, 2.05, z)))
    return f


def years(cam):
    studio("#37a868", "#2b8c55"); he = Person("hero", size=.92, seed=.2); pk = Packet(size=.5); bl = sign(None, (0, 0, 0), "₹4", "₹5", (1.5, 1.15), fs=1.0); st = Tube(None, .018, mat("#ffffff", .6)); Y = [2004, 2008, 2012, 2016, 2021]; P = []
    for y in Y: r = empty(); can(r, (0, 0, .9), .07, 1.8, mat("#8a4620", .6)); s = sign(r, (0, -.05, 1.9), str(y), size=(1.6, .72), color="#1d1a2b" if y != 2021 else "#ffc83d", ink="#ffffff" if y != 2021 else "#1d1a2b", frame="#ffc83d", fs=.6); P.append(r)
    for i in range(7): P.append(None)
    dash = [box(None, (0, 0, 0), (.9, .16, .03), mat("#d8f3df", .7), .01) for _ in range(9)]; t0, a21, five = W(10, 0) - .2, W(10, 4), W(10, 10)
    def f(t):
        go = ramp(t, a21 + .1, .4); d = mix(0, 4 * 2.9, smooth(clamp((t - t0) / (a21 - t0 + .3)))); mv = t < a21 + .25
        for i, y in enumerate(Y): P[i].location = (-.55 + i * 2.9 - d + 1.7 * (i == 4) , 1.3, 0)
        for i, o in enumerate(dash): o.location = ((i * 1.7 - d) % 15.3 - 7, -1.0, .01)
        h = (.95, -.35, 2.05)
        if mv: he.walk(t, 2.3, .45, loc=(-.35, -.4, 0), face=62, smile=.8, look=(.3, .1), R=h)
        else:
            s = ramp(t, five, .2); he.pose(t, loc=(-.35, -.4, 0), face=mix(62, 18, go), look=(.5, .9), head=(-12, 0, 0), eye=1 + .2 * s, brow=.6 + s, smile=mix(.4, -.4, s), open=.65 * s, R=h, L=(-.7, -.3, 1.1))
        q = .92; b = (.75, -.35, 4.25 + .07 * math.sin(t * 2.6)); bl.location = b; bl.rotation_euler = (0, .06 * math.sin(t * 2.1) + wob(t, five, .2, 3, 3), pi * back(clamp((t - five + .08) / .5), 1.5)); m = he.root.matrix_basis; bpy.context.view_layer.update(); hp = he.hand[1].matrix_world.translation; st.set(hp, ((hp.x + b[0]) / 2 + .15, hp.y, (hp.z + b[2]) / 2 - .2), (b[0], b[1], b[2] - .6))
        hl = he.hand[0].matrix_world.translation; pk.root.location = (hl.x, hl.y - .12, hl.z + .02); pk.set(.75); aim(cam, (.2, -11.2, 2.9), (.1, 0, 1.95))
    return f


def kilo(cam):
    studio("#f0a92a", "#d99018"); he = Person("hero", (0, .7, 0), size=.8, seed=.6); g1, g2 = W(11, 8), W(11, 13); A, B = [], []
    gm, ge = mat("#f7b733", .22, 0, .85), mat("#9a5f0c", .4)
    def c(): r = empty(); can(r, (0, 0, 0), .62, .27, gm, .05); ring(r, (0, 0, .13), .5, .03, gm, (0, 0, 0)); [box(r, (math.sin(a / 16 * 2 * pi) * .62, -math.cos(a / 16 * 2 * pi) * .62, 0), (.03, .03, .2), ge, .008, (0, 0, a / 16 * 2 * pi)) for a in range(16)]; return r
    A = [c() for _ in range(4)]; B = [c() for _ in range(9)]; ink = mat("#1d1a2b", .4); l1 = text(None, "₹40", (0, 0, 0), .85, mat("#ffffff", .4), ex=.08, bev=.02); l2 = text(None, "₹90+", (0, 0, 0), .74, mat("#e4372b", .35, .4), ex=.09, bev=.025)
    s1 = sign(None, (-1.32, -1.35, .3), "PEHLE", size=(1.35, .5), fs=.42); s2 = sign(None, (1.32, -1.35, .3), "AB", size=(1.35, .5), fs=.42, ink="#e4372b"); kg = sign(None, (0, -.4, 5.25), "1 KILO", size=(2.5, .85), color="#1d1a2b", ink="#ffc83d", frame="#ffffff", fs=.72); t0 = W(11, 0)
    def f(t):
        for S, at, x, dt in ((A, g1 - .25, -1.45, .1), (B, g2 - .3, 1.45, .085)):
            for i, o in enumerate(S): u = drop(t, at + i * dt, .4); show(o, t > at + i * dt); o.location = (x + .04 * math.sin(i * 2.7), -.6, mix(6.5, .16 + i * .275, u))
        for o, at, x, n in ((l1, g1 + .3, -1.45, 4), (l2, g2 + .5, 1.3, 9)): q = pop(t, at); o.scale = (max(.001, q),) * 3; o.location = (x, -.8, n * .275 + .55); o.hide_render = q <= 0
        for o, d in ((s1, .1), (s2, .22)): o.scale = (max(.001, pop(t, W(11, 3) + d)),) * 3
        q = pop(t, W(11, 4) - .1); kg.scale = (max(.001, q),) * 3; kg.rotation_euler = (0, wob(t, W(11, 4), .15, 3, 3), 0); a, b = ramp(t, g1 - .2, .3), ramp(t, g2 - .1, .35)
        he.pose(t, look=(mix(-.9 * a, .9, b), mix(-.3, .8, b)), head=(-10 * b + 6 * a, 0, mix(-18 * a, 24, b)), eye=1 + .3 * b, brow=.3 + 1.2 * b, tilt=.5 * b, smile=mix(.6, -.6, b), open=mix(talk(t) * (t < W(11, 3)), .95, b), L=vkeys(t, (g2, (-.65, -.35, 1.25)), (g2 + .3, (-.62, -.5, 2.55))), R=vkeys(t, (t0, (.65, -.35, 1.25)), (t0 + .3, (.62, -.8, 2.1)), (W(11, 3) - .1, (.62, -.8, 2.1)), (W(11, 3) + .3, (.65, -.35, 1.25)), (g2, (.65, -.35, 1.25)), (g2 + .3, (.62, -.5, 2.55))), lean=6 * b)
        z = ramp(t, W(11, 3) - .1, .5); aim(cam, (0, -mix(7.4, 11.8, z), 2.9), (0, 0, mix(1.6, 1.9, z)))
    return f


def read(cam):
    studio("#12908a", "#0f7d78"); pk = Packet(size=2.15, back_text="55 g"); pk.rev.data.size = .36; pk.rev.location = (-.19, .2, .0); text(pk.name, "NET WT.", (-.19, .2, .27), .15, mat("#1d1a2b", .4), (pi/2, 0, pi), .01); pk.root.location = (0, 1.2, 2.75); he = Person("hero", size=.8, seed=.9); m = empty(); ring(m, (0, 0, 0), .72, .065, mat("#1d1a2b", .3, .5)); can(m, (0, 0, -1.05), .07, .65, mat("#e4372b", .4, .4)); m2 = empty()
    P = [Person(n, size=s, seed=i * .4) for i, (n, s) in enumerate((("girl", .8), ("man", .95), ("aunty", .86)))]; ph = [box(None, (0, 0, 0), (.24, .05, .42), mat("#1d1a2b", .2, .6), .03) for _ in P]; t0, sf, pd = W(12, 0) - .1, W(12, 8), W(12, 12)
    def f(t):
        pk.root.rotation_euler = (0, .03 * math.sin(t * 1.4), pi); g = ramp(t, W(12, 4), .5); q = ramp(t, sf, .4); s = ramp(t, pd + .2, .3)
        he.pose(t, loc=(-1.0, -.7, 0), face=mix(10, -150 + 180, g) if False else mix(0, 24, g) * (1 - s), look=(.6 * (1 - s), .7 * (1 - s)), head=(-10 * g * (1 - s), 0, 0), open=talk(t) * (.5 + .5 * s), brow=.3 + .8 * s, tilt=.4 * s, smile=.6 - .5 * s, R=vkeys(t, (W(12, 4), (.7, -.4, 1.4)), (W(12, 6), (.95, -.45, 2.35)), (pd, (.95, -.45, 2.35)), (pd + .35, (.98, -.4, 1.75))), L=vkeys(t, (pd, (-.7, -.2, 1.1)), (pd + .35, (-.98, -.4, 1.75))))
        bpy.context.view_layer.update(); h = he.hand[1].matrix_world.translation; m.location = (h.x + .65, h.y - .1, h.z + .93); m.rotation_euler = (0, .61, 0)
        for i, (p, o) in enumerate(zip(P, ph)):
            k = 1 if i % 2 == 0 else -1; x = k * (-3.6 - i * .5 + (t - pd + .35) * 3.0); y = -2.3 - .5 * i; p.walk(t, 2.1, .42, loc=(x, y, 0), face=70 * k, head=(24, 0, 0), look=(0, -.9), smile=.2, R=(.3, -.75, 1.65), L=(-.3, -.75, 1.6)); c = math.radians(70 * k); d = .95 * p.size; o.location = (x + math.sin(c) * d, y - math.cos(c) * d, 1.72 * p.size); o.rotation_euler = (-.5, 0, c); show(p.root, t > pd - .5); show(o, t > pd - .5)
        z = ramp(t, sf, 1.2); aim(cam, (.2, -mix(11.6, 11.0, z), 2.9), (0, 0, 1.85))
        for p in P: p.lip.o.hide_render |= t <= pd - .5; [setattr(d, "hide_render", True) for d in p.drops]
    return f


def flip(cam):
    studio("#6a48d0", "#5838b4"); he = Person("hero", size=1.0, seed=.1); pk = Packet(size=.95, back_text="55 g"); pk.rev.data.size = .5; a = W(13, 4)
    def f(t):
        u = clamp((t - a + .05) / .55); g = ramp(t, a + .3, .3); up = .25 * math.sin(u * pi); pk.set(.8); pk.root.location = (0, -1.15, 1.62 + up + .02 * math.sin(t * 4)); pk.root.rotation_euler = (0, wob(t, a + .5, .08, 3, 3), pi * back(u, 1.3))
        he.pose(t, lean=5, head=(8 - 6 * g, 5 * math.sin(t * 2), 0), look=(0, mix(-.8, 0, g)), brow=.3 + g, tilt=-.2, smile=.9, open=talk(t), L=(-.86, -1.02, 1.55 + up * .5), R=(.86, -1.02, 1.55 + up * .5)); z = ramp(t, W(13, 0), 1.4); aim(cam, (0, -mix(8.4, 7.6, z), 2.6), (0, 0, 1.75))
    return f


def ending(cam):
    studio("#12908a", "#0f7d78"); he = Person("hero", size=1.0, seed=.5); c = coin(None, (0, 0, 0), .95); k = W(14, 6)
    def f(t):
        g = ramp(t, W(14, 5), .3); u = drop(t, k - .15, .6); sp = max(0, 1 - ramp(t, k - .2, 1.2)) * 12 + (t - k) * 1.1 * (t > k); c.location = (0, -1.35, mix(7.5, 2.02, u) + .04 * math.sin(t * 5)); c.rotation_euler = (0, 0, sp if t > k else sp); show(c, t > k - .16); s = ramp(t, k + .5, .4)
        he.pose(t, lean=3, head=(-12 * g * (1 - u) + 6 * u - 4 * s, 7 * s, 0), look=(0, mix(mix(0, 1, g), -.8 * (1 - s), u)), brow=.4 + .8 * s, tilt=-.3 * s, smile=.7 + .3 * s, open=talk(t) * .9, L=vkeys(t, (W(14, 0), (-.85, -.55, 1.7)), (W(14, 5), (-.85, -.55, 1.7)), (W(14, 5) + .3, (-.26, -1.15, 1.4))), R=vkeys(t, (W(14, 0), (.85, -.55, 1.7)), (W(14, 5), (.85, -.55, 1.7)), (W(14, 5) + .3, (.26, -1.15, 1.4)))); z = ramp(t, k, 1.2); aim(cam, (0, -mix(8.2, 7.0, z), 2.6), (0, 0, 1.85))
    return f


cut = lambda l, j=0: W(l, j) - .08
SHOTS = [("pyramid", 0., pyramid), ("shop", cut(3), shop), ("leave", cut(4), leave), ("letters", cut(4, 6), letters), ("squeeze", cut(6), squeeze), ("ask", cut(7), ask), ("touch", cut(8), touch), ("weigh", cut(9), weigh), ("years", cut(10), years), ("kilo", cut(11), kilo), ("read", cut(12), read), ("flip", cut(13), flip), ("ending", cut(14), ending)]
SPANS = [(n, a, (SHOTS[i+1][1] if i + 1 < len(SHOTS) else DUR), fn) for i, (n, a, fn) in enumerate(SHOTS)]


if __name__ == "__main__":
    P = argparse.ArgumentParser(); P.add_argument("out"); P.add_argument("width", type=int); P.add_argument("samples", type=int); P.add_argument("--shots"); P.add_argument("--part"); P.add_argument("--times"); P.add_argument("--fps", type=int, default=15); P.add_argument("--threads", type=int, default=0); a = P.parse_args()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True); fr = [float(x) for x in a.times.split(",")] if a.times else [n / a.fps for n in range(int(DUR * a.fps))]
    if a.part: i, n = map(int, a.part.split("/")); fr = fr[i::n]
    for name, t0, t1, fn in SPANS:
        if a.shots and name not in a.shots.split(","): continue
        ts = [t for t in fr if t0 <= t < t1]; todo = [(t, out / (f"{round(t * a.fps):05d}.png" if not a.times else f"{name}-{t:06.2f}.png")) for t in ts]; todo = [x for x in todo if not x[1].exists()]
        if not todo: continue
        T.reset(); sc = bpy.context.scene; cam_fn = {}; real = T.studio
        def studio(*k, **q): cam_fn["c"] = real(*k, **q); return cam_fn["c"]
        class Cam:                                  # scenes are handed the camera before the studio exists
            def __setattr__(s, k, v): setattr(cam_fn["c"], k, v)
        globals()["studio"] = studio; up = fn(Cam()); r = sc.render; r.engine = "CYCLES"; r.resolution_x = a.width; r.resolution_y = a.width * 16 // 9; r.use_persistent_data = True; r.image_settings.file_format = "PNG"; r.image_settings.compression = 20
        c = sc.cycles; c.samples = a.samples; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.denoising_prefilter = "FAST"; c.denoising_quality = "BALANCED"; c.max_bounces = 3; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.use_adaptive_sampling = True; c.adaptive_threshold = .04; c.caustics_reflective = c.caustics_refractive = False; sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"; sc.view_settings.exposure = .42
        if a.threads: r.threads_mode = "FIXED"; r.threads = a.threads
        for t, p in todo: s = time.time(); up(t); r.filepath = str(p); bpy.ops.render.render(write_still=True); print("FRAME", name, round(t, 2), round(time.time() - s, 2), "s", flush=True)
