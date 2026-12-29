"""Objects for the no-cost EMI film, built from code and photographed in Blender on a clear background.
No real bank, shop, app or phone is shown. blender-python things.py OUT_DIR [--only a,b] [--quick]      (python3 screen.py first)"""
import sys, math, pathlib, random, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(1, str(ROOT / "gold"))
_s = importlib.util.spec_from_file_location("thingsL", ROOT / "lift/things.py"); L = importlib.util.module_from_spec(_s); _s.loader.exec_module(L)
import numpy as np, bpy, bmesh, models as M
from models import *
from models import _new, _noise, _spin, words
from mathutils import Vector
HERE = pathlib.Path(__file__).resolve().parent
mesh, curved, rock, iron, rect, UP, glow = L.mesh, L.curved, L.rock, L.iron, L.rect, L.UP, L.glow
BRASS, GOLD, STEEL = L.BRASS, L.GOLD, L.STEEL

def rr(w, h, r, n=8):
    """a rectangle with round corners"""
    q = []; [q.append((sx * (w/2 - r) + r * math.cos(a), sy * (h/2 - r) + r * math.sin(a))) for sx, sy, a0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 1.5 * pi)) for a in np.linspace(a0, a0 + pi/2, n)]; return q
def screenmat(e=1.):
    k = f"scr{e}"
    if k not in T._m: m, nt, b = _new(k); t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(str(HERE / "screen.png")); nt.links.new(t.outputs[0], b.inputs["Base Color"]); nt.links.new(t.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = e; b.inputs["Roughness"].default_value = .10; b.inputs["Coat Weight"].default_value = 1
    return T._m[k]
def phone(p=None, e=.55):
    """a plain made-up phone, 1.0 wide and 2.08 high, facing -y"""
    r = empty(p); poly(r, rr(1.0, 2.08, .15), .085, metal("#8f7fb8", .22, .02), .022, rot=UP); poly(r, rr(.965, 2.045, .135), .012, gloss("#08070c", .06), .004, (0, -.062, 0), UP); w, h = .92, .92 * 1900 / 900; h = 1.98; o = mesh(r, [(-w/2, -.0725, -h/2), (w/2, -.0725, -h/2), (w/2, -.0725, h/2), (-w/2, -.0725, h/2)], [(0, 1, 2, 3)], screenmat(e), False); uv = o.data.uv_layers.new()
    for l in o.data.loops: v = o.data.vertices[l.vertex_index].co; uv.data[l.index].uv = (v.x / w + .5, v.z / h + .5)
    [box(r, (.53, 0, z), (.03, .04, l_), metal("#8f7fb8", .22, .02), .01) for z, l_ in ((.42, .22), (.06, .14))]; return r
def rupee(p=None, s="₹"):
    """a gold coin with a rupee sign"""
    r = empty(p); g, g3 = metal("#ffc048", .24, .03), metal("#ffd070", .12, .02); e = empty(r); e.rotation_euler = UP; lathe(e, [(0, -.075), (.86, -.075), (.90, -.11), (.985, -.11), (1.0, -.09), (1.0, .09), (.985, .11), (.90, .11), (.86, .075), (0, .075)], g, seg=96); [ring(e, (0, 0, k * .078), .78, .012, g3, (0, 0, 0)) for k in (-1, 1)]; [words(r, s, (0, -k * .08, .02), 1.50, metal("#fff0b8", .34, .02), (pi/2, 0, 0 if k > 0 else pi), .05, .012) for k in (1, -1)]; return r
def spin(): top = empty(None); top.rotation_euler = (rad(-13), 0, 0); r = rupee(top); return top, lambda u: setattr(r, "rotation_euler", (0, 0, 2 * pi * u))
def copies(n, place, scale=.3):
    """n coins sharing one mesh; place(i) gives (position, rotation)"""
    base = rupee(None); bpy.context.view_layer.update(); src = [o for o in base.children_recursive if o.data]; inv = base.matrix_world.inverted(); out = []
    for i in range(n):
        q, a = place(i); e = empty(None, tuple(q)); e.scale = (scale,) * 3; e.rotation_euler = a
        for s in src: c = s.copy(); bpy.context.collection.objects.link(c); c.parent = e; c.matrix_local = inv @ s.matrix_world
        out.append(e)
    [bpy.data.objects.remove(o, do_unlink=True) for o in src]; return out
def heapof(n, cx, cy, cz, w, d, h, seed=3, s=.3):
    R = random.Random(seed)
    def pl(i): k = i / n; x, y = R.uniform(-w/2, w/2), R.uniform(-d/2, d/2); top = h * (1 - (2 * abs(x) / w) ** 2 * .55); return (cx + x, cy + y, cz + s * .1 + top * k), (pi/2 + R.uniform(-.5, .5), R.uniform(-.5, .5), R.uniform(0, 6.28))
    return copies(n, pl, s)
def safe(p=None, coins=110, plate="BANK", top=False):
    """an open safe, 2.6 wide, full of coins"""
    r = empty(p); g, g2, st, br, dk = gloss("#1f4f8a", .30, .5), gloss("#163a68", .32, .5), metal(STEEL, .22), metal(BRASS, .22), cloth("#141a24", .1, .8); W_, D_, H_ = 2.6, 1.9, 2.5; t = .20; [box(r, q, s, g, .03) for q, s in (((-W_/2 + t/2, 0, H_/2), (t, D_ - .012, H_ - .012)), ((W_/2 - t/2, 0, H_/2), (t, D_ - .012, H_ - .012)), ((0, 0, t/2), (W_, D_, t)), ((0, D_/2 - t/2 - .004, H_/2), (W_ - .02, t, H_ - .02)))]; box(r, (0, D_/2 - t - .01, H_/2), (W_ - 2 * t, .02, H_ - t), dk, .002)
    if top: [box(r, (x * .86, 0, H_ - t/2), (.88, D_, t), g, .03) for x in (-1, 1)]; ring(r, (0, 0, H_ + .02), .46, .07, br, (0, 0, 0))
    else: box(r, (0, 0, H_ - t/2), (W_, D_, t), g, .03)
    [box(r, (x * (W_/2 - .22), y, -.07), (.30, .30, .16), st, .03) for x in (-1, 1) for y in (-.6, .6)]; box(r, (0, -D_/2 - .02, H_ - t/2 - .0), (1.25, .05, .30), br, .02); words(r, plate, (0, -D_/2 - .055, H_ - t/2 - .01), .25, glow("plate", "#fff2cc", 1.2), ex=.012)
    h = empty(r, (W_/2, -D_/2, 0)); h.rotation_euler = (0, 0, rad(-148)); d = empty(h, (-W_/2, 0, 0)); d.location = (-W_/2, 0, 0); box(d, (0, .0, H_/2), (W_ - .06, .22, H_ - .06), g2, .03); lathe(d, [(0, 0), (.52, 0), (.52, .05), (.46, .08), (0, .08)], st, (0, -.11, H_/2), 60, UP); [curve(d, [(0, -.24, H_/2), (math.cos(a) * .42, -.24, H_/2 + math.sin(a) * .42)], .04, br) for a in np.linspace(.3, .3 + 2 * pi, 6)[:-1]]; ball(d, (0, -.24, H_/2), .10, br); [can(d, (-W_/2 + .02, .02, z), .07, .30, st, .01).__setattr__("rotation_euler", (0, pi/2, 0)) for z in (.5, 1.25, 2.0)]
    if coins: heapof(coins, 0, -.15, t, W_ - 2 * t - .5, D_ - .75, 1.15, 3, .30)
    return r
def shop(p=None):
    """a small shop with a striped awning"""
    r = empty(p); wl, wd, gl, k, br = stone("#f0dcb8", .7), wood("#7a3f1c", "#45200c", .4, (1, 1, 9)), glow("window", "#ffd08a", .28), cloth("#2a1a14", .1), metal(BRASS, .24); box(r, (0, .5, 1.75), (3.9, 1.6, 3.5), wl, .02); box(r, (0, .5, 3.55), (4.1, 1.8, .16), wood("#8a4a22", "#5a2a10", .4, (9, 1, 1)), .02); box(r, (-.62, -.32, 1.32), (2.15, .06, 1.55), gl, .01); [box(r, (-.62 + x * 1.10, -.35, 1.32), (.10, .10, 1.7), wd, .01) for x in (-1, 0, 1)]; [box(r, (-.62, -.35, 1.32 + z * .80), (2.3, .10, .10), wd, .01) for z in (-1, 1)]; box(r, (-.62, -.42, .42), (2.4, .26, .12), wd, .01)
    for i in range(4): e = empty(r, (-1.42 + i * .53, -.46, .86)); e.scale = (.36,) * 3; e.rotation_euler = (rad(-8), 0, 0); phone(e, .30)
    box(r, (1.22, -.33, 1.12), (.98, .08, 2.15), wd, .015); box(r, (1.22, -.38, 1.42), (.66, .03, 1.05), gl, .006); ball(r, (.88, -.42, 1.02), .05, br); n = 10; W_ = 4.3
    for i in range(n): x = -W_/2 + (i + .5) * W_ / n; m = cloth(("#c8281c", "#fff2dc")[i % 2], .1, .8); o = mesh(r, [(x - W_/n/2, -.31, 2.92), (x + W_/n/2, -.31, 2.92), (x + W_/n/2, -1.12, 2.42), (x - W_/n/2, -1.12, 2.42)], [(0, 1, 2, 3)], m, False); sd = o.modifiers.new("s", "SOLIDIFY"); sd.thickness = .05; lathe(r, [(0, -.03), (W_/n/2, -.03), (W_/n/2, .03), (0, .03)], m, (x, -1.12, 2.42), 24, UP)
    box(r, (0, -.36, 3.20), (3.0, .10, .48), gloss("#1d5a52", .25), .02); words(r, "DUKAAN", (0, -.42, 3.19), .36, glow("sign", "#ffe08a", 1.6), ex=.012); box(r, (0, -.3, .03), (4.3, 1.9, .10), stone("#a89274"), .02); return r
def pos(p=None):
    """a card machine"""
    r = empty(p); b, k, sc, w = gloss("#24303e", .28, .5), gloss("#3a4858", .3, .4), glow("lcd", "#a8dcc0", .22), gloss("#e8ecf0", .3, .3); e = empty(r); e.rotation_euler = (rad(-24), 0, 0); poly(e, rr(1.35, 2.7, .22), .46, b, .06, rot=UP); poly(e, rr(1.06, .72, .06), .04, sc, .01, (0, -.29, .72), UP); words(e, "EMI", (0, -.315, .72), .34, gloss("#12301f", .4), ex=.004)
    [poly(e, rr(.27, .19, .05), .07, m, .015, (-.36 + c * .36, -.30, .12 - i * .27), UP) for i in range(4) for c, m in ((0, k if i < 3 else gloss("#d3202f", .25)), (1, k if i < 3 else gloss("#e0a020", .25)), (2, k if i < 3 else gloss("#1f9a4a", .25)))]; box(e, (0, -.02, 1.38), (1.02, .30, .06), gloss("#0c1016", .4), .01); poly(e, rr(.98, .62, .05), .035, gloss("#e0a83a", .16), .008, (0, .02, -1.50), UP); box(e, (-.30, -.004, -1.42), (.20, .03, .15), metal("#ffe08a", .2), .01); return r
def sign(s, w):
    """a fairground sign with bulbs round the edge"""
    def b():
        r = empty(None); h = 1.35; box(r, (0, .06, 0), (w, .28, h), gloss("#b01c28", .22, .7), .05); box(r, (0, -.08, 0), (w - .30, .04, h - .30), gloss("#fff2d8", .3), .02); words(r, s, (0, -.12, -.01), .98, gloss("#b01c28", .2), ex=.05, bev=.01); n, m = int(w / .26), int(h / .26); bl = glow("bulb", "#ffd070", 5.); [ball(r, (-w/2 + .09 + (w - .18) * i / n, -.11, k * (h/2 - .09)), .055, bl) for i in range(n + 1) for k in (-1, 1)]; [ball(r, (k * (w/2 - .09), -.11, -h/2 + .09 + (h - .18) * i / m), .055, bl) for i in range(1, m) for k in (-1, 1)]; return r
    return b
def wallet(p=None):
    """a full wallet"""
    r = empty(p); lt, st = cloth("#6a3a1c", .2, .55), cloth("#e0b070", .1); cols = ("#8fc09a", "#b9a3d8", "#e0b070", "#8fb4d8")
    for i in range(6): e = empty(r, (-.10 + i * .05, .12 - i * .03, .72 + .05 * (i % 3))); e.rotation_euler = (0, rad(-5 + i * 2.2), 0); m = cloth(cols[i % 4], .05, .8); box(e, (0, 0, 0), (2.35, .014, 1.05), m, .004); box(e, (0, -.010, .28), (2.12, .004, .34), cloth("#f4ecd8", .05, .8), .002); words(e, ("₹500", "₹200", "₹100", "₹500")[i % 4], (-.78, -.016, .28), .26, gloss("#3a2a20", .5), ex=.001, bev=0)
    [poly(r, rr(2.75, 1.55, .16), .13, lt, .045, (0, y, 0), UP) for y in (-.10, .24)]; n = 34; [box(r, (-1.22 + 2.44 * i / n, -.215, z), (.042, .012, .012), st, .002) for i in range(n + 1) for z in (-.66, .66)]; poly(r, rr(.70, .42, .10), .07, lt, .02, (1.10, -.21, .06), UP); lathe(r, [(0, 0), (.085, 0), (.08, .03), (0, .035)], metal(BRASS, .2), (1.20, -.25, .06), 32, UP); return r

if __name__ == "__main__":
    main(dict(
        phone=J((-1.6, -9, .6), (0, 0, 0), 2.5, still(phone), res=1500), rupee=J((0, -9, .5), (0, 0, 0), 2.35, spin, 24, res=640), safe=J((-2.6, -9, 2.6), (.62, -.35, 1.2), 5.3, still(safe), res=1200), shop=J((-2.4, -10, 2.2), (0, 0, 1.72), 5.4, still(shop), res=1200), pos=J((-1.8, -9, 1.6), (0, 0, -.05), 3.7, still(pos), res=1500),
        signno=J((-.8, -9, .4), (0, 0, 0), 2.9, still(sign("NO-", 2.35)), res=900), signcost=J((-.8, -9, .4), (0, 0, 0), 3.5, still(sign("COST", 3.05)), res=1000), wallet=J((-1.4, -9, 2.0), (0, 0, .28), 3.6, still(wallet), res=1000)), (), ("rupee",))
