"""The pressure cooker in 3D: on a gas stove in an Indian kitchen, shut and cut open, its lid alone, its vent tube and its safety valve from close. Built from code, no real brand.
blender-python things.py OUT_DIR [--only a,b] [--quick] [--samples n]
One unit is 200 picture units: picture (x, y) of 1080 x 1000 is the point ((x - 540) / 200, 0, (1000 - y) / 200)."""
import sys, math, pathlib, random, importlib.util
import numpy as np, bpy, bmesh
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(1, str(ROOT / "gold"))
def load(n, f): s = importlib.util.spec_from_file_location(n, ROOT / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
G = load("geyserT", "geyser/things.py")
from models import *
from models import _new, words
rr, mesh, glow, STEEL, UP, half = G.rr, G.mesh, G.glow, G.STEEL, G.UP, G.half
def arc_(cx, cz, r, a0, a1, n=8): return [(cx + r * math.cos(rad(a)), cz + r * math.sin(rad(a))) for a in np.linspace(a0, a1, n)]
BO = [(0, 1.02), *arc_(1.10, 1.27, .25, -90, 0), (1.35, 2.40), (1.46, 2.43), (1.46, 2.50)]; BI = [(0, 1.10), *arc_(1.08, 1.29, .19, -90, 0), (1.27, 2.44), (1.30, 2.50)]      # the pot, outside and inside
LO = [(1.56, 2.40), (1.56, 2.58), *arc_(1.40, 2.60, .16, 0, 62, 5), (1.0, 2.86), (.55, 2.95), (0, 2.98)]; LI = [(1.50, 2.40), (1.50, 2.56), *arc_(1.38, 2.57, .10, 0, 62, 5), (.98, 2.79), (.54, 2.88), (0, 2.91)]      # the lid
def alu(): return metal("#c9ced4", .26, .05)
def kitchen(r):
    R = random.Random(6); box(r, (0, 1.9, 2.4), (9, .1, 8), mat("#cfc4b0", .9), .01); ms = [gloss(q, .16, .7) for q in ("#a8482a", "#a14326", "#b04e2f", "#9c4024")]; t = .72; nx, nz = 12, 9; [box(r, ((i - nx / 2 + .5) * t, 1.82, .1 + (k + .5) * t), (t - .024, .07, t - .024), ms[R.randrange(4)], .014) for i in range(nx) for k in range(nz)]
    box(r, (0, .2, .06), (9, 4.2, .16), gloss("#1c1d21", .10, .8), .03); st = metal("#b9c0c8", .22, .03); box(r, (0, 0, .26), (4.7, 2.6, .26), st, .06); blk = gloss("#15161a", .35, .3); can(r, (0, 0, .42), .62, .10, blk, .02); can(r, (0, 0, .54), .46, .14, metal("#b08a42", .3, .06), .03); [box(r, (1.02 * math.cos(a), 1.02 * math.sin(a), .80), (.74, .07, .09), blk, .02, (0, 0, a)) for a in (rad(20), rad(110), rad(200), rad(290))]; ring(r, (0, 0, .78), 1.34, .045, blk, (0, 0, 0)); [can(r, (1.36 * math.cos(a), 1.36 * math.sin(a), .58), .045, .40, blk, .01) for a in (rad(20), rad(110), rad(200), rad(290))]
    [(can(r, (x, -1.34, .27), .15, .10, blk, .02, UP), box(r, (x, -1.42, .27), (.05, .06, .22), gloss("#2a2d34", .3, .4), .02)) for x in (-1.5, 1.5)]
def grip(r, z, k=1.): h = gloss("#121317", .32, .4); box(r, (2.02 * k, 0, z), (1.15, .30, .16), h, .07); box(r, (1.48 * k, 0, z), (.22, .20, .12), metal(STEEL, .25), .02)
def pot(r, cut=False):
    a = alu()
    if not cut: lathe(r, BO + BI[::-1], a, seg=128)
    else: half(r, BI, metal("#aab0b8", .34, .06)); half(r, BO, a); wall(r, BO, BI)
    grip(r, 2.26); box(r, (-1.60, 0, 2.26), (.44, .34, .14), gloss("#121317", .32, .4), .06)
def wall(r, o, i, m=None):
    """the cut edge: the metal between two outlines, left and right"""
    q = o + i[::-1]; m = m or metal("#eef1f4", .45, .02); ps = [(x, z) for x, z in o] + [(x, z) for x, z in i[::-1]]; full = [(-x, z) for x, z in o[::-1]] + [(x, z) for x, z in o[1:]] if o[0][0] == 0 else None
    if o[0][0] == 0: pts = [(-x, z) for x, z in o[::-1]] + o[1:] + i[::-1] + [(-x, z) for x, z in i[1:]]
    else: pts = [(-x, z) for x, z in o] + o[::-1][1:] + i + [(-x, z) for x, z in i[::-1]][1:]
    poly(r, pts, .03, m, .003, (0, 0, 0), UP)
def weight(r, z=0., tilt=0.):
    e = empty(r, (0, 0, 3.22 + z)); e.rotation_euler = (0, rad(tilt), 0); b = gloss("#16171b", .3, .5); lathe(e, [(0, 0), (.15, 0), (.17, .03), (.17, .20), (.13, .24), (.13, .30), (.20, .34), (.21, .46), (.17, .52), (0, .53)], metal("#c2c8cf", .2, .04)); lathe(e, [(.212, .35), (.216, .36), (.222, .45), (.19, .53), (0, .55)], b); return e
def tube(r, cut=False):
    st = metal("#cfd5db", .2, .04); can(r, (0, 0, 3.10), .062, .36, st, .01); lathe(r, [(.06, 2.95), (.16, 2.95), (.17, 2.97), (.17, 3.03), (.15, 3.05), (.06, 3.05)], st, seg=6 * 8)
VX = -.74
def safety(r, melted=False, k=1.):
    """the small round valve with its soft metal heart"""
    br = metal("#c79a45", .26, .06); e = empty(r, (VX, 0, 2.905)); e.rotation_euler = (0, rad(-14), 0); e.scale = (k,) * 3; lathe(e, [(.05, 0), (.19, 0), (.20, .02), (.20, .09), (.18, .11), (.05, .11)], br, seg=48); lathe(e, [(.05, .10), (.13, .10), (.14, .12), (.14, .17), (.12, .19), (.055, .19)], br, seg=48)
    if melted: can(e, (0, 0, .10), .062, .14, mat("#060504", .9), .005); [ball(e, (.075 * math.cos(a), .075 * math.sin(a), .185), (.026, .026, .014), metal("#dfe3e8", .15)) for a in (.4, 1.7, 2.6, 4.1, 5.3)]
    else: can(e, (0, 0, .125), .060, .15, metal("#e9edf1", .22, .1), .012)
    return e
def lid(r, cut=False, wt=True, melted=False):
    a = metal("#d3d8dd", .2, .05)
    if not cut: lathe(r, LI[::-1][:0] + LO + LI[::-1], a, seg=128)
    else: half(r, LI, metal("#aab0b8", .34, .06)); half(r, LO, a); wall(r, LO, LI); rb = gloss("#1a1b1f", .5, .1); [poly(r, [(s * x, z) for x, z in rr(.14, .10, .03)] if 0 else [(s * 1.405 + x, 2.535 + z) for x, z in rr(.15, .07, .025)], .05, rb, .004, (0, -.006, 0), UP) for s in (-1, 1)]
    tube(r); weight(r) if wt else None; safety(r, melted); grip(r, 2.50)
def full(what):
    def b():
        r = empty(None); kitchen(r) if what not in ("lid", "pot") else None
        if what in ("closed", "pot"): pot(r)
        if what in ("closed", "lid"): lid(r)
        if what in ("cut", "cutmelt"): pot(r, True); lid(r, True, True, what == "cutmelt")
        return r, None
    return b
def top(melted=False, wt=True):
    """the lid seen from above: the tube under the whistle, and the safety valve"""
    def b(): r = empty(None); kitchen(r); pot(r); lid(r, False, wt, melted); return r, None
    return b
def under(clear=True):
    """the lid held up against the light: can one see through the tube?"""
    def b():
        r = empty(None); e = empty(r); e.rotation_euler = (rad(-62), 0, 0); a = metal("#c3c9d0", .28, .06); lathe(e, [(x, z - 2.7) for x, z in LI], a, seg=128); lathe(e, [(x, z - 2.7) for x, z in LO], a, seg=128); ring(e, (0, 0, -.16), 1.42, .05, gloss("#1a1b1f", .5, .1), (0, 0, 0)); lathe(e, [(.07, .10), (.17, .10), (.18, .13), (.17, .20)], metal("#cfd5db", .2, .04), seg=48); can(e, (0, 0, .135), .075, .02, glow("lt", "#fff6d8", 9.) if clear else stone("#d9a520", .9), .002); lathe(e, [(.05, .07), (.20, .07), (.21, .10), (.21, .16)], metal("#c79a45", .26, .06), (VX, 0, 0), 48); can(e, (VX, 0, .09), .06, .03, metal("#e9edf1", .22, .1), .005); box(e, (2.02, 0, -.2), (1.15, .30, .16), gloss("#121317", .32, .4), .07); box(r, (0, 4, 0), (30, .2, 20), cloth("#3a2014", .2, .95, .3), .01); return r, None
    return b
def nozzle():
    """the middle of the lid cut open: the thin tube, and the whistle sitting on it"""
    r = empty(None); kitchen(r); a, e_ = metal("#aab0b8", .34, .06), metal("#eef1f4", .45, .02); half(r, LI, a); half(r, LO, metal("#d3d8dd", .2, .05)); tin = .055; side_ = lambda pts, m, d=.03, y=0.: [poly(r, [(s * x, z) for x, z in (pts if s > 0 else pts[::-1])], d, m, .002, (0, y, 0), UP) for s in (-1, 1)]; side_([(x, z) for x, z in LO if x > .3] + [(.16, 2.972), (.16, 2.905)] + [(x, z) for x, z in LI[::-1] if x > .3], e_); st = metal("#e3e7eb", .3, .02)
    side_([(tin, 2.80), (.15, 2.80), (.15, 2.89), (.10, 2.90), (.10, 2.97), (.16, 2.98), (.16, 3.05), (.10, 3.06), (.10, 3.27), (tin, 3.30)], st, .04, -.004); half(r, [(tin, 2.80), (tin, 3.30)], metal("#7c848e", .4, .06)); half(r, [(.10, 3.06), (.10, 3.28)], st); half(r, [(.16, 2.98), (.16, 3.05)], st); return r, None
def whistle():
    """the weight alone, cut in half, so that it can jump"""
    r = empty(None); m = metal("#c2c8cf", .2, .04); e = empty(r, (0, 0, 3.22)); half(e, [(.125, 0), (.15, 0), (.17, .03), (.17, .20), (.13, .24), (.13, .30), (.20, .34), (.21, .46), (.17, .52), (0, .53)], m); half(e, [(.212, .35), (.222, .45), (.19, .53), (0, .55)], gloss("#16171b", .3, .5)); c = metal("#eef1f4", .45, .02)
    [poly(e, [(s * x, z) for x, z in (q if s > 0 else q[::-1])], .04, k, .002, (0, 0, 0), UP) for s in (-1, 1) for q, k in (([(.0, .16), (.025, .09), (.115, .09), (.115, 0), (.15, 0), (.17, .03), (.17, .20), (.13, .24), (.13, .30), (.20, .34), (0, .34)], c), ([(0, .345), (.205, .345), (.222, .45), (.19, .53), (0, .55)], gloss("#24262c", .35, .4)))]; return r, None
F_ = ((0, -9, 2.5), (0, 0, 2.5), 5.4); T_ = ((-.9, -6, 6.6), (-.28, 0, 2.95), 2.9); N_ = ((0, -9, 3.12), (0, 0, 3.12), 1.35); U_ = ((0, -9, 0), (.15, 0, 0), 4.2)
JOBS = dict(room=J(*F_, full("room"), res=1404), closed=J(*F_, full("closed"), res=1404), pot=J(*F_, full("pot"), res=1404), lid=J(*F_, full("lid"), res=1404), cut=J(*F_, full("cut"), res=1404), cutmelt=J(*F_, full("cutmelt"), res=1404), top=J(*T_, top(), res=1200), topmelt=J(*T_, top(True), res=1200), nozzle=J(*N_, nozzle, res=1200), whistle=J(*N_, whistle, res=1200), under=J(*U_, under(), res=1200), underjam=J(*U_, under(False), res=1200))
if __name__ == "__main__": main(JOBS, ("under", "underjam"))
