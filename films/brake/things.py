"""Close-ups for the brake-fail short: pedals with a foot, a gear lever, a handbrake, the hazard button. Built from code, no real car.
blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, math, pathlib, random, importlib.util
import numpy as np, bpy, bmesh
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(1, str(ROOT / "gold"))
def load(n, f): s = importlib.util.spec_from_file_location(n, ROOT / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
E = load("thingsE", "emi/things.py")
from models import *
from models import _new, words
from mathutils import Vector
HERE = pathlib.Path(__file__).resolve().parent; E.HERE = HERE; rr, mesh, glow, STEEL = E.rr, E.mesh, E.glow, E.STEEL
def loft(p, secs, m, n=36, sharp=2.3):
    """a skin over cross-sections (y, half width, height, bottom), like the upper of a shoe"""
    vs, fs = [], []
    for y, w, h, b in secs:
        for i in range(n): a = i / n * 2 * pi; c, s = math.cos(a), math.sin(a); k = lambda v: math.copysign(abs(v) ** (2 / sharp), v); vs.append((w * k(c), y, b + (h - b) * (.5 + .5 * k(s))))
    for j in range(len(secs) - 1): fs += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    fs += [tuple(range(n)), tuple(reversed(range((len(secs) - 1) * n, len(secs) * n)))]; o = mesh(p, vs, fs, m, True); s_ = o.modifiers.new("s", "SUBSURF"); s_.levels = s_.render_levels = 1; return o
def shoe(p):
    """a plain white sneaker and the end of a pair of jeans; the heel is at 0, the toes point to +y"""
    w, rub = cloth("#eceae4", .1, .75, .08), gloss("#f7f6f2", .45, .2); out = [(.40 * math.cos(a) * (1 if math.sin(a) > 0 else .9), .42 * math.sin(a)) for a in np.linspace(pi, 2 * pi, 12)] + [(.40, .7), (.47, 1.25), (.48, 1.65), (.40, 2.05), (.18, 2.30), (-.08, 2.34), (-.32, 2.14), (-.45, 1.75), (-.43, 1.2), (-.37, .7)]
    for _ in range(3): out = [q for a, b in zip(out, out[1:] + out[:1]) for q in ((.75 * a[0] + .25 * b[0], .75 * a[1] + .25 * b[1]), (.25 * a[0] + .75 * b[0], .25 * a[1] + .75 * b[1]))]      # round the corners
    poly(p, out, .16, rub, .05, (0, 0, .10)); poly(p, [(x * 1.02, y * 1.01) for x, y in out], .03, gloss("#1f5fd0", .4, .2), .01, (0, 0, .13))
    loft(p, [(-.43, .05, .52, .34), (-.40, .20, .66, .22), (-.30, .33, .86, .16), (0, .37, .92, .16), (.45, .38, .90, .16), (.85, .40, .80, .16), (1.25, .44, .66, .16), (1.65, .45, .52, .16), (2.0, .37, .42, .16), (2.18, .24, .34, .16), (2.27, .05, .25, .19)], w); [curve(p, [(-.26, y, h), (-.1, y + .03, h + .09), (.1, y + .03, h + .09), (.26, y, h)], .034, gloss("#1f5fd0", .6, .1)) for y, h in ((.80, .80), (.98, .74), (1.16, .68), (1.34, .61))]
    poly(p, rr(.34, .62, .14), .05, w, .03, (0, .74, .86), (rad(-18), 0, 0)); return p
def footwell(r):
    carpet = cloth("#22252d", .3, .97, .5); box(r, (0, .4, -.06), (9, 8, .12), carpet, .01); box(r, (0, 2.9, 2.4), (9, .2, 6), cloth("#15171d", .2, .95, .4), .01); box(r, (0, -.55, .03), (3.6, 2.6, .05), cloth("#101218", .1, .8, .2), .02); [box(r, (-1.5 + i * .25, -.55, .065), (.05, 2.3, .03), gloss("#1b1e26", .6, .1), .01) for i in range(13)]
def pedal(r, x, w, h, z, m):
    """hangs from above; returns its hinge"""
    e = empty(r, (x, 2.1, 3.9)); curve(e, [(0, 0, 0), (0, .10, -1.1), (0, -.28, -2.0), (0, -.42, z - 3.9 + .1)], .075, m); q = empty(e, (0, -.52, z - 3.9)); q.rotation_euler = (rad(58), 0, 0); box(q, (0, 0, 0), (w, h, .09), m, .03); box(q, (0, 0, .06), (w * .94, h * .92, .07), gloss("#0b0c10", .55, .2), .03); n = max(3, int(h / .15)); [box(q, (0, -h * .38 + i * h * .76 / (n - 1), .105), (w * .80, .045, .035), gloss("#1d2028", .5, .2), .012) for i in range(n)]; return e
def pedals():
    """the clutch, the brake and the accelerator; u = 1 is the brake on the floor"""
    r = empty(None); footwell(r); st = metal("#aab2be", .28, .04); pedal(r, -1.45, .74, .66, 1.25, st); b = pedal(r, 0, 1.36, .78, 1.25, st); a = pedal(r, 1.45, .50, 1.05, 1.05, st); f = empty(r); f.scale = (.90, .90, .90); shoe(f); ball(f, (0, -.37, .44), (.10, .08, .12), cloth("#eceae4", .1, .75, .08)); g = empty(r); jean = cloth("#2b4a7c", .3, .9, .35); curve(g, [(0, .06, -.16), (0, -.12, .10), (-.05, -1.5, .98), (-.25, -5.2, 2.6), (-.5, -9, 4.4)], .42, jean, taper=lambda u: 1.0 + .35 * u); ring(g, (0, .05, -.10), .425, .04, cloth("#3a5f98", .3, .9, .3), (rad(-30), 0, 0))
    def mv(u):
        """the ball of the foot stays on the pad; the leg follows the ankle"""
        p = rad(55 + 15 * u); y = .55 + 1.36 * u; b.rotation_euler = (rad(1 + 21 * u), 0, 0); f.rotation_euler = (p, 0, 0); f.location = (.02, y, .05); g.location = (.02, y + .09 * math.cos(p) - .70 * math.sin(p), .05 + .09 * math.sin(p) + .70 * math.cos(p))
    mv(0); return r, mv
SLOT = {1: (-.42, .62), 2: (-.42, -.62), 3: (0, .62), 4: (0, -.62), 5: (.42, .62)}
def gear():
    """a five-speed lever: u goes 4th, 3rd, 2nd"""
    r = empty(None); blk, st = gloss("#14161c", .35, .5), metal(STEEL, .2); box(r, (0, 4, -.25), (26, 24, .3), cloth("#1b1d24", .2, .95, .4), .02); poly(r, rr(2.5, 3.2, .35), .22, gloss("#23262f", .4, .4), .05, (0, 0, 0)); ring(r, (0, 0, .13), .98, .055, st, (0, 0, 0)); boot = lathe(r, [(0, .12), (.95, .12), (.80, .28), (.84, .40), (.60, .55), (.63, .67), (.38, .84), (.40, .95), (.16, 1.10), (0, 1.10)], cloth("#0f1014", .15, .6, .3), seg=5 * 12)
    piv = empty(r, (0, 0, -.5)); can(piv, (0, 0, 1.75), .085, 2.0, st, .01); k = empty(piv, (0, 0, 2.95)); ball(k, (0, 0, 0), (.50, .50, .46), blk); can(k, (0, 0, .36), .34, .16, st, .03); can(k, (0, 0, .425), .29, .07, gloss("#0c0d12", .2), .02); lathe(k, [(.0, -.52), (.20, -.52), (.24, -.44), (.20, -.36), (0, -.36)], st); wm = glow("gw", "#ffffff", .9); z = .468
    for n, (x, y) in {1: (-.14, .13), 3: (0, .13), 5: (.14, .13), 2: (-.14, -.13), 4: (0, -.13), "R": (.14, -.13)}.items(): words(k, str(n), (x, y, z), .105, wm, (0, 0, 0), .002, .001)
    [box(k, (x, 0, z), (.014, .12, .006), wm, .002) for x in (-.14, 0, .14)]; box(k, (0, 0, z), (.29, .014, .006), wm, .002)
    def at(x, y): piv.rotation_euler = (rad(-15 * y), rad(13 * x), 0); boot.rotation_euler = (rad(-7 * y), rad(6 * x), 0)
    def mv(u):
        s = lambda a, b: smooth((u - a) / (b - a)) if 0 <= (u - a) / (b - a) <= 1 else float(u > b); x4, y4 = SLOT[4]; x3, y3 = SLOT[3]; x2, y2 = SLOT[2]; y = mix(y4, y3, s(0, .36)); x = 0
        if u > .5: y = mix(y3, 0, s(.5, .66)); x = mix(0, x2, s(.66, .80)); y = mix(y, y2, s(.80, 1.)) if u > .8 else y
        at(x / .42, y / .62)
    mv(0); return r, mv
def handbrake():
    """u = 0 down, 1 pulled up"""
    r = empty(None); blk = gloss("#15171d", .38, .5); box(r, (0, 4, -.35), (26, 28, .4), cloth("#1b1d24", .2, .95, .4), .02); poly(r, rr(1.7, 5.4, .4), .30, gloss("#262a34", .4, .4), .06, (0, .1, -.02)); box(r, (0, .25, .17), (.62, 3.0, .03), mat("#050608", .9), .01); [box(r, (s * 2.15, 0, .35), (1.7, 11, 1.3), cloth("#5a2230", .3, .9, .4), .3) for s in (-1, 1)]; [curve(r, [(s * 1.42, -5.3, .96), (s * 1.41, 0, 1.0), (s * 1.42, 5.3, .96)], .022, cloth("#f0d8c0", .2, .9, .2)) for s in (-1, 1)]
    e = empty(r, (0, -1.35, .12)); can(e, (0, 1.1, .10), .13, 2.3, metal(STEEL, .24), .02, (pi/2, 0, 0)); lathe(e, [(0, 0), (.20, 0), (.25, .10), (.25, .9), (.29, 1.2), (.25, 1.55), (.22, 1.62), (0, 1.62)], blk, (0, 1.9, .12), rot=(rad(-90), 0, 0)); [ring(e, (0, 2.1 + i * .16, .12), .252, .014, gloss("#2c3039", .4, .3)) for i in range(6)]; can(e, (0, 3.60, .12), .095, .20, metal("#e8ecf2", .12, .02), .03, (pi/2, 0, 0)); ring(e, (0, 3.50, .12), .20, .03, metal(STEEL, .2)); boot = loft(r, [(-1.2, .34, .30, .10), (-.7, .36, .52, .10), (-.2, .34, .44, .10), (.2, .30, .30, .10)], cloth("#0f1014", .15, .6, .3))
    def mv(u): e.rotation_euler = (rad(4 + 30 * u), 0, 0)
    mv(0); return r, mv
def hazard():
    """the red triangle button between two air vents"""
    r = empty(None); d = gloss("#1b1e26", .42, .4); box(r, (0, .3, 0), (9, .5, 6), d, .05); [box(r, (s * 2.0, 0, .2), (2.1, .2, 1.5), gloss("#0b0c10", .5, .3), .12) for s in (-1, 1)]; [box(r, (s * 2.0, -.12, -.30 + i * .25), (1.86, .18, .05), gloss("#2c313c", .35, .5), .02, (rad(24), 0, 0)) for s in (-1, 1) for i in range(5)]; b = empty(r); box(b, (0, -.02, .2), (1.3, .30, 1.15), gloss("#16181f", .25, .6), .14); tri = lambda q: [(q * math.cos(a), q * math.sin(a)) for a in (pi / 2, pi / 2 + 2 * pi / 3, pi / 2 + 4 * pi / 3)]; m = bpy.data.materials.new("hz"); m.use_nodes = True; bs = m.node_tree.nodes["Principled BSDF"]; bs.inputs["Base Color"].default_value = lin("#5a0a10"); bs.inputs["Emission Color"].default_value = lin("#ff1a22")
    for q in (.44, .22): poly(b, tri(q), .02, m, .012, (0, -.185, .14), (pi/2, 0, 0), holes=[tri(q * .68)])
    box(r, (0, 0, -.85), (5.2, .2, .22), metal("#9aa2b0", .3, .03), .06)
    def mv(u): bs.inputs["Emission Strength"].default_value = 7. * (u > .5) + .04; b.location = (0, .07 * (u > .2), 0)
    mv(0); return r, mv
if __name__ == "__main__":
    main(dict(pedals=J((1.9, -7, 6.0), (-.02, 1.05, 1.15), 4.4, pedals, 10, res=800), gear=J((-1.7, -7, 6.6), (0, .05, 1.05), 4.6, gear, 22, res=800), hand=J((-3.6, -5.5, 5.2), (0, .55, .85), 5.0, handbrake, 12, res=800), hazard=J((-.9, -9, 1.2), (0, 0, .05), 4.2, hazard, 2, res=800)))
