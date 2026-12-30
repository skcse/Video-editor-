"""Objects for the flight rights short: a lonely sandwich, a passenger jet, a thali, a hotel at night and a phone, built from code. No real airline, hotel, app or food brand.
python3 screen.py, then blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, math, pathlib, random, importlib.util
import numpy as np, bpy, bmesh
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(1, str(ROOT / "gold"))
def load(n, f): s = importlib.util.spec_from_file_location(n, ROOT / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
E = load("thingsE", "emi/things.py")
from models import *
from models import _new, _noise, words
from mathutils import Vector
HERE = pathlib.Path(__file__).resolve().parent; E.HERE = HERE; rr, mesh, glow, UP, BRASS, STEEL = E.rr, E.mesh, E.glow, E.UP, E.BRASS, E.STEEL
def crumb(c="#f6e3bc", c2="#e2c48e", s=26, b=.5, d=.03):
    """bread, rice or roti: two colours in small spots, a little rough"""
    k = ("crumb", c, c2, s, b)
    if k not in T._m: m, nt, bs = _new(k); bs.inputs["Roughness"].default_value = .85; n = _noise(nt, bs, s, b, d, 6); cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position = .38; cr.color_ramp.elements[1].position = .62; cr.color_ramp.elements[0].color = lin(c2); cr.color_ramp.elements[1].color = lin(c); nt.links.new(n.outputs["Fac"], cr.inputs["Fac"]); nt.links.new(cr.outputs[0], bs.inputs["Base Color"]); bs.inputs["Subsurface Weight"].default_value = .08
    return T._m[k]
def sandwich(p=None):
    """one triangle sandwich, its cut side to the front, on a paper napkin"""
    r = empty(p); br, cr, R = crumb(), stone("#a8642a", .7), random.Random(4); tri = lambda k, y=0.: [(-1.32 * k, y), (1.32 * k, y), (1.32 * k * .10, y + 1.30 * k), (-1.32 * k * .10, y + 1.30 * k)]
    [poly(r, [(-1.45, -.42), (1.55, -.60), (1.35, 1.62), (-1.30, 1.50)], .010, cloth(k, .1, .8, .05), .003, (0, 0, .010 + .022 * i), (0, 0, rad(a))) for i, (a, k) in enumerate(((9, "#c9d6e6"), (0, "#f4f7fb")))]
    for z in (.09, .73): poly(r, tri(1), .24, br, .03, (0, 0, z + .14)); [curve(r, [(s * 1.32, 0, z + .14), (s * .73, .65, z + .14), (s * .14, 1.30, z + .14)], .150, cr) for s in (-1, 1)]; curve(r, [(-.14, 1.30, z + .14), (0, 1.33, z + .14), (.14, 1.30, z + .14)], .150, cr)
    poly(r, tri(1.02, -.03), .05, gloss("#ffb52a", .4, .3), .012, (0, 0, .42)); [can(r, (x, .22, .47), .30, .10, gloss("#d8301f", .25, .6), .02) for x in (-.80, -.22, .36, .88)]; [can(r, (x, .20, .525), .23, .015, gloss("#f06a48", .3, .5), .004) for x in (-.80, -.22, .36, .88)]
    n = 90; vs, fs = [], []
    for i in range(n + 1): x = -1.36 + 2.72 * i / n; a = math.sin(i * .9) * .045 + math.sin(i * .37 + 1) * .035; vs += [(x, -.13 + math.sin(i * .6) * .05, .58 + a), (x * .96, .25, .60 + a * .4), (x * .60, .75, .60)]
    for i in range(n): k = i * 3; fs += [(k, k + 3, k + 4, k + 1), (k + 1, k + 4, k + 5, k + 2)]
    o = mesh(r, vs, fs, gloss("#5fae34", .4, .3), True); q = o.modifiers.new("s", "SOLIDIFY"); q.thickness = .03; return r
def jet(p=None, tail="#e8662a", lights=1.):
    """a passenger jet with a plain white body; its nose is at +x"""
    r = empty(p); w, gl, dk, g, tl = gloss("#f6f8fb", .16, 1.), gloss("#0c1420", .06, 1.), gloss("#2a3038", .35, .4), metal(STEEL, .22), gloss(tail, .16, 1.)
    b = lathe(r, [(0, -3.60), (.07, -3.56), (.16, -3.30), (.30, -2.75), (.42, -2.10), (.50, -1.40), (.50, 2.30), (.485, 2.60), (.43, 2.92), (.33, 3.18), (.19, 3.36), (.08, 3.43), (0, 3.45)], w, seg=96, rot=(0, pi/2, 0))
    for v in b.data.vertices:
        if v.co.z < -1.4: v.co.x -= .115 * (-1.4 - v.co.z) ** 1.25 * .55          # the tail end sweeps up
    for s in (-1, 1):
        poly(r, [(.95, s * .30), (-.15, s * .30), (-1.55, s * 3.35), (-1.10, s * 3.35)][::s], .05, w, .02, (0, 0, -.18)); poly(r, [(-1.12, 0), (-1.55, 0), (-1.80, .42), (-1.58, .42)][::-1], .035, tl, .012, (0, s * 3.36, -.16), UP)
        poly(r, [(-2.55, s * .16), (-3.10, s * .16), (-3.62, s * 1.22), (-3.34, s * 1.22)][::s], .04, w, .015, (0, 0, .22)); en = empty(r, (.42, s * 1.22, -.50)); lathe(en, [(0, -.50), (.12, -.48), (.20, -.30), (.27, .10), (.27, .40), (.25, .46), (.225, .42), (.215, .25), (0, .22)], w, seg=48, rot=(0, pi/2, 0)); ring(en, (.44, 0, 0), .245, .022, g, (0, pi/2, 0)); lathe(en, [(0, .24), (.21, .25), (0, .36)], dk, seg=36, rot=(0, pi/2, 0)); box(en, (-.12, 0, .26), (.50, .05, .22), w, .02)
        [box(r, (-1.75 + i * .165, s * .492, .115), (.075, .03, .115), gl, .014) for i in range(25)]; box(r, (-1.0, s * .503, -.06), (3.6, .012, .035), tl, .004); [box(r, (x, s * .497, -.02), (.17, .02, .40), stone("#dfe4ea", .5), .02) for x in (2.52, -1.98)]
        q = box(r, (2.93, s * .235, .235), (.26, .20, .12), gl, .025); q.rotation_euler = (0, rad(32), rad(-s * 24))
    poly(r, [(-2.25, .38), (-3.52, .55), (-3.78, 1.62), (-3.36, 1.62)][::-1], .06, tl, .02, (0, 0, 0), UP); ball(r, (-1.32, -3.40, -.10), .045, glow("navr", "#ff3a2a", 16. * lights)); ball(r, (-1.32, 3.40, -.10), .045, glow("navg", "#3aff8a", 16. * lights)); ball(r, (0, 0, .52), .045, glow("bcn", "#ff4a3a", 10. * lights)); return r
def thali(p=None):
    """a steel plate with dal, sabzi, dahi, rice and two rotis"""
    r = empty(p); st, R = metal(STEEL, .17, .01), random.Random(6); lathe(r, [(0, 0), (1.72, 0), (1.90, .04), (1.98, .20), (2.02, .22), (2.02, .25), (1.95, .25), (1.86, .09), (1.70, .05), (0, .05)], st, seg=120)
    def bowl(x, y, food): e = empty(r, (x, y, .05)); lathe(e, [(0, 0), (.32, 0), (.44, .10), (.50, .36), (.53, .39), (.49, .40), (.43, .34), (.38, .12), (0, .05)], st, seg=64); lathe(e, [(0, .30), (.44, .30), (.40, .325), (0, .34)], food, seg=48); return e
    d = bowl(-1.10, .78, gloss("#f0a81e", .22, .7)); [ball(d, (R.uniform(-.25, .25), R.uniform(-.25, .25), .345), R.uniform(.02, .04), gloss(R.choice(("#3f8a2a", "#c8341a")), .4)) for _ in range(9)]; s = bowl(0, 1.24, gloss("#a8481a", .35, .5)); [ball(s, (R.uniform(-.30, .30), R.uniform(-.28, .28), .36), R.uniform(.07, .12), gloss(R.choice(("#5fa83a", "#f08a2a", "#e8c84a", "#4a8a2c")), .4, .4)) for _ in range(18)]; bowl(1.10, .78, gloss("#fdfaf2", .3, .5))
    o = ball(r, (.88, -.52, .06), (.78, .62, .42), crumb("#fffdf6", "#efe6d2", 60, 1., .05)); 
    for i in range(170): a, q = R.uniform(0, 6.28), math.sqrt(R.random()); x, y = math.cos(a) * q * .74, math.sin(a) * q * .58; e = ball(r, (.88 + x, -.52 + y, .07 + .42 * math.sqrt(max(0, 1 - q * q * .9))), (.055, .020, .020), gloss("#fffef8", .5, .2)); e.rotation_euler = (0, R.uniform(-.4, .4), R.uniform(0, 3.1))
    for i, (x, y, a) in enumerate(((-.72, -.52, 10), (-.58, -.66, -25))): e = lathe(r, [(0, 0), (.80, 0), (.83, .025), (.80, .05), (.55, .075), (0, .06)], crumb("#ecc98c", "#b87a3a", 5.5, .5, .02), (x, y, .08 + i * .07), 64); e.rotation_euler = (rad(2), rad(3 * (i * 2 - 1)), rad(a))
    poly(r, [(.30 * math.cos(t), .30 * math.sin(t)) for t in np.linspace(0, pi, 14)], .12, gloss("#e8d83a", .3, .5), .03, (.10, .22, .14), (0, 0, rad(-20))); lathe(r, [(0, 0), (.13, 0), (.11, .06), (0, .08)], gloss("#a82a12", .25, .7), (-.12, .42, .06), 24); return r
def hotel(p=None):
    """a small hotel with a lit sign"""
    r = empty(p); wl, tr, dk, R = stone("#c9583a", .7), stone("#fff0d8", .6), gloss("#2a2024", .35, .4), random.Random(8); on, off = glow("won", "#ffc86a", 2.4), gloss("#26324a", .12, .9); box(r, (0, 0, .06), (3.6, 2.6, .12), stone("#8a8078"), .03); box(r, (0, 0, 2.45), (2.7, 1.7, 4.7), wl, .03); box(r, (0, 0, 4.86), (2.95, 1.95, .16), tr, .03); box(r, (0, 0, 5.02), (2.5, 1.5, .20), wl, .02); [box(r, (x, -.02, 2.45), (.14, 1.78, 4.7), tr, .02) for x in (-1.33, 1.33)]
    for j in range(4):
        z = 1.72 + j * .82; box(r, (0, -.02, z - .42), (2.74, 1.76, .06), tr, .01)
        for i in range(4): x = -.93 + i * .62; box(r, (x, -.86, z), (.44, .05, .54), tr, .01); box(r, (x, -.885, z), (.35, .03, .45), on if R.random() < .62 else off, .006); box(r, (x, -.905, z), (.025, .02, .45), tr, .003)
    box(r, (0, -.87, .66), (1.10, .06, 1.10), on, .01); [box(r, (x, -.90, .66), (.05, .05, 1.12), dk, .008) for x in (-.55, 0, .55)]; [box(r, (x, -.87, .72), (.52, .05, .66), on, .01) for x in (-.96, .96)]; box(r, (0, -1.20, 1.30), (1.7, .80, .10), gloss("#d3202f", .25, .7), .03); [can(r, (x, -1.52, .68), .035, 1.16, metal(BRASS, .2), .006) for x in (-.76, .76)]
    s = empty(r, (0, -.30, 5.50)); [box(s, (x, .05, -.25), (.07, .07, .50), dk, .008) for x in (-.9, 0, .9)]; poly(s, rr(2.75, .80, .14), .14, dk, .02, (0, 0, .20), UP); words(s, "HOTEL", (0, -.10, .20), .62, glow("hsign", "#ffe28a", 5.), ex=.012); [lathe(r, [(0, 0), (.16, 0), (.20, .30), (0, .30)], stone("#8a5a3a"), (x, -1.32, .12), 24) for x in (-1.25, 1.25)]; [ball(r, (x + R.uniform(-.1, .1), -1.32 + R.uniform(-.08, .08), .52 + R.uniform(0, .30)), R.uniform(.12, .18), cloth("#3f8a34", .4)) for x in (-1.25, 1.25) for _ in range(7)]; return r
def phone(p=None): r = empty(p); q = E.phone(r, .60); q.rotation_euler = (0, 0, rad(-14)); return r
def plane3(): r = jet(); r.rotation_euler = (rad(4), rad(-9), rad(22)); return r
if __name__ == "__main__":
    main(dict(sandwich=J((-1.3, -9, 4.4), (0, .35, .40), 3.7, still(sandwich), res=1100), jet=J((-1.0, -14, 3.0), (-.15, 0, .15), 7.6, still(plane3), res=1300), thali=J((0, -9, 7.6), (0, 0, .15), 4.7, still(thali), res=1200), hotel=J((-3.2, -13, 3.6), (0, 0, 2.95), 6.7, still(hotel), res=1200), phone=J((-1.2, -9, .6), (0, 0, 0), 2.4, still(phone), res=1000)))
