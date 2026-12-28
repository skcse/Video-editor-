"""Objects for the 10,000 Bitcoin pizza film, built from code and photographed in Blender on a clear background.
blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, math, pathlib, random, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(1, str(ROOT / "gold"))
_s = importlib.util.spec_from_file_location("thingsZ", ROOT / "zimbabwe/things.py"); Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
import numpy as np, bpy, bmesh, models as M
from models import *
from models import _new, _noise, _spin, words
from mathutils import Vector, noise as mn
HERE = pathlib.Path(__file__).resolve().parent
mesh, curved, rock, iron, rect, UP, tyre = Z.mesh, Z.curved, Z.rock, Z.iron, Z.rect, Z.UP, Z.tyre
BRASS, GOLD = Z.BRASS, Z.GOLD

# ---- materials ----
def baked(k, cols, scale, r, bump, coat=.3, sss=0., detail=6, pos=(.3, .5, .68)):
    """food: a few colours mottled together"""
    if k not in T._m:
        m, nt, b = _new(k); b.inputs["Roughness"].default_value = r; b.inputs["Coat Weight"].default_value = coat; b.inputs["Coat Roughness"].default_value = .25; b.inputs["Subsurface Weight"].default_value = sss; b.inputs["Subsurface Radius"].default_value = (.08, .04, .02); n = _noise(nt, b, scale, bump, .03, detail); cr = nt.nodes.new("ShaderNodeValToRGB"); e = cr.color_ramp.elements; e[0].position, e[0].color = pos[0], lin(cols[0]); e[1].position, e[1].color = pos[2], lin(cols[2]); q = e.new(pos[1]); q.color = lin(cols[1]); nt.links.new(n.outputs["Fac"], cr.inputs[0]); nt.links.new(cr.outputs[0], b.inputs["Base Color"])
    return T._m[k]
crust = lambda: baked("pcrust", ("#8a4312", "#d08a3c", "#efc27a"), 2.6, .55, .5, .15)
cheese = lambda: baked("pcheese", ("#c8741a", "#eaa935", "#f6cf78"), 2.2, .30, .35, .6, .25)
sauce = lambda: baked("psauce", ("#7a1408", "#b8260f", "#d2401a"), 5., .32, .5, .7)
salami = lambda: baked("psalami", ("#74130c", "#a02216", "#bf4632"), 9., .34, .3, .6, .1, 8, (.36, .52, .72))
leaf = lambda: baked("pleaf", ("#1c4a16", "#2f6e22", "#4a8c30"), 5., .4, .3, .5)
card = lambda c="#c89a62", c2="#b08048": wood(c2, c, .8, (3, 3, 3))

def disc_mesh(p, f, R, m, nr=46, na=120, wob=lambda a: 1.):
    """a round surface whose height is f(x, y)"""
    vs, fs = [(0, 0, f(0, 0))], []
    for i in range(1, nr + 1):
        for j in range(na): a = j / na * 2 * pi; r = R * i / nr * wob(a); x, y = r * math.cos(a), r * math.sin(a); vs.append((x, y, f(x, y)))
    for j in range(na): fs.append((0, 1 + j, 1 + (j + 1) % na))
    for i in range(nr - 1):
        for j in range(na): a, b = 1 + i * na + j, 1 + i * na + (j + 1) % na; fs.append((a, a + na, b + na, b))
    return mesh(p, vs, fs, m, True)
N3 = lambda x, y, s, k=0.: mn.noise(Vector((x * s, y * s, k)))
def pepper(p, x, y, z, s, R):
    e = empty(p, (x, y, z)); e.rotation_euler = (R.uniform(-.10, .10), R.uniform(-.10, .10), R.uniform(0, 6)); lathe(e, [(0, .005), (.80, .012), (.90, .05), (.98, .065), (1.0, .04), (.98, 0), (0, -.01)], salami(), seg=40); e.scale = (s, s, s * 1.15); lathe(e, [(.90, .052), (.955, .070), (.985, .06)], baked("pburn", ("#4a0c08", "#6a140c", "#8a2416"), 8., .4, .3, .5), seg=40)
def basil(p, x, y, z, s, a):
    vs, fs = [], []; n, m_ = 12, 6
    for i in range(n + 1):
        u = i / n; w = .42 * math.sin(pi * u ** .8) ** .8
        for j in range(m_ + 1): v = j / m_ * 2 - 1; vs.append((u - .5, w * v, .16 * abs(v) ** 1.5 * math.sin(pi * u) + .05 * math.sin(u * 9) * abs(v) + .10 * math.sin(pi * u)))
    for i in range(n):
        for j in range(m_): k = i * (m_ + 1) + j; fs.append((k, k + 1, k + m_ + 2, k + m_ + 1))
    o = mesh(p, vs, fs, leaf(), True); o.location = (x, y, z); o.rotation_euler = (0, 0, a); o.scale = (s,) * 3; sd = o.modifiers.new("s", "SOLIDIFY"); sd.thickness = .03; return o
def pizza(p=None, seed=1, tops=True, face=False):
    """a round pizza, radius 1.5, with a puffy baked edge"""
    r = empty(p); R = random.Random(seed); s0 = seed * 3.7; wob = lambda a: 1 + .018 * N3(math.cos(a) * 1.4, math.sin(a) * 1.4, 1, s0); prof = [(0, 0), (1.42, 0), (1.52, .05), (1.57, .15), (1.54, .27), (1.44, .335), (1.33, .30), (1.26, .20), (1.24, .12), (0, .12)]
    o = lathe(r, curved(prof[:2] + prof[2:], 5), crust(), seg=150)
    for v in o.data.vertices:
        d = math.hypot(v.co.x, v.co.y)
        if d > .2: a = math.atan2(v.co.y, v.co.x); k = wob(a) * (1 + .010 * N3(v.co.x, v.co.y, 5, s0)); q = 1 + (.20 * N3(math.cos(a) * 2.2, math.sin(a) * 2.2, 1, s0 + 5) + .10 * N3(math.cos(a) * 6, math.sin(a) * 6, 1, s0)) * (v.co.z > .16); v.co = (v.co.x * k, v.co.y * k, v.co.z * q)
    disc_mesh(r, lambda x, y: .150 + .012 * N3(x, y, 4, s0), 1.31, sauce(), wob=wob); h = lambda x, y: .178 + .035 * N3(x, y, 1.6, s0) + .014 * N3(x, y, 5, s0) - .055 * smooth(clamp((math.hypot(x, y) - 1.10) / .16)); disc_mesh(r, h, 1.27, cheese(), wob=lambda a: 1 + .055 * N3(math.cos(a) * 3, math.sin(a) * 3, 1, s0 + 2) + .03 * N3(math.cos(a) * 8, math.sin(a) * 8, 1, s0)); tan = baked("ptoast", ("#a85a14", "#d8902e", "#f2b850"), 6., .35, .4, .5)
    for _ in range(26): a, d = R.uniform(0, 6.28), R.random() ** .5 * 1.12; x, y = d * math.cos(a), d * math.sin(a); o = ball(r, (x, y, h(x, y) - .005), R.uniform(.04, .10), tan if R.random() < .55 else cheese()); o.scale = (o.scale[0] * 1.3, o.scale[1] * 1.1, o.scale[2] * .28)
    if tops and not face:
        P_ = [(0.05, .02)] + [(.62 * math.cos(a), .62 * math.sin(a)) for a in np.linspace(.3, 6.58, 7)[:-1]] + [(1.03 * math.cos(a), 1.03 * math.sin(a)) for a in np.linspace(0, 2 * pi, 11)[:-1]]
        for x, y in P_: x, y = x + R.uniform(-.06, .06), y + R.uniform(-.06, .06); pepper(r, x, y, h(x, y) + .032, .215 * R.uniform(.92, 1.06), R)
        for _ in range(9): a, d = R.uniform(0, 6.28), R.uniform(.2, 1.0); x, y = d * math.cos(a), d * math.sin(a); basil(r, x, y, h(x, y) + .075, R.uniform(.26, .36), R.uniform(0, 6))
    if face:                                     # two olives and a smile of red pepper
        ol, rp = gloss("#1a1420", .12), gloss("#c8200e", .14)
        for k in (-1, 1): e = empty(r, (k * .44, .36, .22)); ring(e, (0, 0, .04), .14, .075, ol, (0, 0, 0))
        curve(r, [(math.cos(a) * .82, math.sin(a) * .80 + .05, .27) for a in np.linspace(pi * 1.16, pi * 1.84, 9)], .075, rp, taper=lambda u: .35 + .65 * math.sin(pi * u)); [basil(r, x, y, .27, s, a) for x, y, s, a in ((-.16, 1.0, .42, 2.2), (.12, 1.02, .42, .9), (0, .96, .36, 1.6))]
    return r
def btc(p=None, m=None):
    """a gold coin with a big B and its four little ticks, face towards -y"""
    r = empty(p); g, g2, g3 = metal("#ffc048", .24, .03), metal("#f0b03a", .26, .10), metal("#ffd070", .12, .02); e = empty(r); e.rotation_euler = UP
    lathe(e, [(0, -.075), (.86, -.075), (.90, -.11), (.985, -.11), (1.0, -.09), (1.0, .09), (.985, .11), (.90, .11), (.86, .075), (0, .075)], g, seg=128); [ring(e, (0, 0, s * .078), .80, .010, g3, (0, 0, 0)) for s in (-1, 1)]; [lathe(e, [(0, 0), (.022, 0), (.018, .012), (0, .016)], g3, (math.cos(a) * .72, math.sin(a) * .72, .075), 12) for a in np.linspace(0, 2 * pi, 49)[:-1]]
    for q in (0, pi):
        f = empty(r); f.rotation_euler = (0, 0, q); t = empty(f); t.rotation_euler = (0, rad(13), 0); words(t, "B", (.0, -.08, .0), 1.50, g3, ex=.05, bev=.012)
        for x in (-.17, .07):
            for z in (-1, 1): box(t, (x, -.10, z * .515 + .0), (.105, .06, .17), g3, .012)
    return r
def boxshut(p=None, n=1):
    r = empty(p); w, w2, red = card(), card("#a87a46", "#8e6032"), cloth("#c3281c", .05, .7)
    for i in range(n): z = i * .40; R = random.Random(i + 3); e = empty(r, (R.uniform(-.05, .05), R.uniform(-.05, .05), z)); e.rotation_euler = (0, 0, rad(R.uniform(-5, 5) if n > 1 else 0)); box(e, (0, 0, .18), (3.3, 3.3, .35), w, .02); box(e, (0, 0, .352), (3.34, 3.34, .022), w, .008); box(e, (0, -1.665, .30), (3.30, .012, .10), w2, .003); lathe(e, [(.98, 0), (1.06, 0), (1.06, .004), (.98, .004)], red, (0, 0, .364)); words(e, "PIZZA", (0, 0, .366), .52, red, (0, 0, 0), .002, .0)
    return r
def boxopen(p=None, seed=1, lid=104):
    """an open box with the pizza in it"""
    r = empty(p); w, w2 = card(), card("#dcb27a", "#c49660"); box(r, (0, 0, .02), (3.3, 3.3, .03), w2, .004); [box(r, q, s, w, .006) for q, s in (((0, -1.64, .17), (3.3, .03, .33)), ((-1.64, 0, .17), (.03, 3.3, .33)), ((1.64, 0, .17), (.03, 3.3, .33)), ((0, 1.64, .17), (3.3, .03, .33)))]
    h = empty(r, (0, 1.65, .34)); h.rotation_euler = (rad(lid - 180), 0, 0) if False else (rad(180 - lid), 0, 0); L = empty(h); box(L, (0, 1.65, .0), (3.3, 3.3, .03), w2, .006); [box(L, q, s, w, .006) for q, s in (((-1.63, 1.65, .12), (.03, 3.2, .24)), ((1.63, 1.65, .12), (.03, 3.2, .24)), ((0, 3.28, .12), (3.2, .03, .24)))]
    pz = pizza(r, seed); pz.location = (0, 0, .04); return r
def laptop(p=None):
    """an ordinary 2010 laptop, screen facing us"""
    r = empty(p); s, k, d, sc = gloss("#3a3f48", .32, .4), gloss("#15171b", .25, .4), metal("#a8adb5", .3), gloss("#0e2436", .12); box(r, (0, -.35, .06), (3.5, 2.3, .13), s, .05); box(r, (0, -.02, .128), (3.1, 1.15, .012), k, .01); [box(r, (-1.40 + i * .2154, .40 - j * .205, .145), (.185, .17, .03), gloss("#24272d", .4, .2), .012) for i in range(14) for j in range(4)]; box(r, (0, -.42, .145), (1.3, .17, .03), gloss("#24272d", .4, .2), .012); box(r, (0, -.98, .130), (.85, .50, .008), d, .008)
    u = empty(r, (0, .80, .12)); u.rotation_euler = (rad(-6), 0, 0); box(u, (0, .03, 1.16), (3.5, .10, 2.30), s, .05); box(u, (0, -.026, 1.18), (3.30, .02, 2.06), k, .02); box(u, (0, -.040, 1.20), (3.06, .012, 1.82), sc, .004); [lathe(r, [(0, -.25), (.07, -.25), (.07, .25), (0, .25)], d, (x, .78, .13), 24, (0, pi/2, 0)) for x in (-1.2, 1.2)]; return r
def scooter(p=None):
    """a delivery scooter with a hot box on the back"""
    r = empty(p); c, w, k, s, br = gloss("#d8301c", .12), gloss("#f6efe0", .16), cloth("#1a1614", .1, .85), metal("#cfd2d8", .16), gloss("#6e3a1c", .4, .3); [tyre(r, (x, 0, .38), .38, .20) for x in (-1.15, 1.25)]
    poly(r, [(-1.75, .62), (-1.62, .98), (-1.10, 1.16), (-.40, 1.18), (-.22, .92), (-.18, .50), (-.30, .36), (-.72, .36), (-.82, .62), (-1.08, .84), (-1.40, .82)], .62, c, .10, rot=UP); poly(r, [(-.45, .34), (.62, .34), (.66, .44), (-.45, .46)], .60, k, .03, rot=UP); box(r, (.08, 0, .35), (1.15, .52, .10), c, .04)
    poly(r, [(.52, .36), (.70, .36), (1.02, 1.55), (.94, 1.62), (.82, 1.58)], .66, c, .06, rot=UP); poly(r, [(.60, .52), (.70, .52), (.92, 1.36), (.86, 1.40)], .34, w, .07, rot=UP); curve(r, [(1.25, 0, .38), (1.12, 0, .80), (.98, 0, 1.45), (.90, 0, 1.92)], .055, s); poly(r, [(1.62, .60), (1.52, .86), (1.24, .96), (.96, .84), (.86, .62), (1.02, .72), (1.24, .80), (1.46, .74)], .26, c, .05, rot=UP); poly(r, [(.80, 1.60), (1.06, 1.60), (1.14, 1.82), (1.06, 2.02), (.82, 2.0)], .30, c, .08, rot=UP); lathe(r, [(0, 0), (.15, 0), (.16, .04), (.12, .08), (0, .09)], gloss("#fff3c8", .04), (1.13, 0, 1.82), 32, (0, pi/2, 0)); ring(r, (1.15, 0, 1.82), .16, .02, s, (0, pi/2, 0))
    curve(r, [(.74, -.52, 1.96), (.90, -.24, 1.98), (.92, 0, 1.95), (.90, .24, 1.98), (.74, .52, 1.96)], .032, s); [curve(r, [(.80, y * .40, 1.97), (.70, y * .58, 1.96)], .055, k) for y in (-1, 1)]; [(curve(r, [(.88, y * .28, 2.0), (.94, y * .40, 2.22), (.94, y * .46, 2.30)], .012, s), lathe(r, [(0, 0), (.11, 0), (.10, .03), (0, .035)], k, (.95, y * .48, 2.36), 24, (0, -pi/2, 0))) for y in (-1, 1)]
    poly(r, [(-1.30, 1.18), (-.24, 1.18), (-.16, 1.28), (-.30, 1.38), (-.90, 1.40), (-1.30, 1.34)], .46, br, .06, rot=UP); box(r, (-1.42, 0, 1.24), (.70, .62, .05), s, .02); b = empty(r, (-1.38, 0, 1.27)); box(b, (0, 0, .50), (1.02, .98, 1.0), c, .06); box(b, (0, 0, .90), (1.06, 1.02, .16), w, .05); box(b, (0, -.50, .45), (.70, .02, .44), w, .02); words(b, "PIZZA", (0, -.515, .45), .21, gloss("#c3281c", .3)); lathe(r, [(0, 0), (.06, 0), (.075, .62), (0, .62)], s, (-.55, -.34, .30), 24, (0, -pi/2, 0)); box(r, (-1.79, 0, .84), (.05, .20, .10), gloss("#ff5030", .1), .02); return r
def sprout(p=None):
    """a brand new coin, growing in a pot"""
    r = empty(p); lathe(r, [(0, 0), (.52, 0), (.70, .82), (.80, .82), (.82, 1.02), (.72, 1.03), (.70, .92), (0, .92)], stone("#b8562c", .6)); disc_mesh(r, lambda x, y: .93 + .05 * N3(x, y, 7), .69, rock("#4a2c18", "#24140a", 6.), 16, 60); g = gloss("#4c9a34", .3, .5); curve(r, [(0, 0, .90), (.05, 0, 1.25), (-.04, 0, 1.6), (.0, 0, 1.96)], .042, g)
    for k, z, a in ((-1, 1.36, .5), (1, 1.52, -.4)): o = basil(r, k * .36, 0, z + .10, .80, 0 if k > 0 else pi); o.rotation_euler = (rad(50), rad(-24 * k) if k > 0 else rad(-24), 0 if k > 0 else pi)
    c = btc(r); c.location = (0, 0, 2.36); c.scale = (.46,) * 3; c.rotation_euler = (0, 0, rad(-12)); return r
def coinheap(p=None):
    """a hill of them"""
    r = empty(p); base = btc(None); bpy.context.view_layer.update(); src = [o for o in base.children_recursive if o.data]; R = random.Random(5); n = 235
    for i in range(n):
        q = max(0, (i - 95) / (n - 95)); rr = R.uniform(1.25, 2.15) if i < 95 else 2.0 * R.random() ** .5 * (1 - .85 * q); a = R.uniform(0, 6.28); h = 1.75 * max(0, 1 - (rr / 2.15) ** 1.15) * R.uniform(.80, 1.0); e = empty(r, (rr * math.cos(a), rr * math.sin(a) * .85, max(.06, h))); e.scale = (.46,) * 3; e.rotation_euler = (pi/2 + R.uniform(-.65, .65), R.uniform(-.6, .6), R.uniform(0, 6.28))
        for s in src: c = s.copy(); bpy.context.collection.objects.link(c); c.parent = e; c.matrix_local = base.matrix_world.inverted() @ s.matrix_world
    lathe(r, [(0, 1.40), (.5, 1.15), (1.1, .60), (1.45, .16), (1.5, 0), (0, 0)], metal("#8a5a14", .4)); top = btc(r); top.location = (.05, -.15, 2.12); top.scale = (.72,) * 3; top.rotation_euler = (rad(-14), rad(8), rad(-10)); bpy.data.objects.remove(base, do_unlink=True); [bpy.data.objects.remove(o, do_unlink=True) for o in src]; return r
def dominoes():
    """a small push at one end, a giant at the other"""
    r = empty(None); D = []; x = -2.6; R = random.Random(2)
    for i in range(8): h = .42 * 1.30 ** i; t, w = h * .16, h * .52; e = empty(r, (x + t/2, 0, 0)); b = empty(e, (-t/2, 0, h/2)); m = gloss(("#f6efe0", "#d8301c")[i % 2], .16); box(b, (0, 0, 0), (t, w, h), m, .018 * h); q = empty(b, (-t * .50 - .002, 0, 0)); D.append((e, h, t)); x += h * .50 + .02; c = btc(b); c.scale = (w * .36,) * 3; c.location = (t * .5 + .01, 0, 0); c.rotation_euler = (0, 0, pi/2); c2 = btc(b); c2.scale = (w * .36,) * 3; c2.location = (-t * .5 - .01, 0, 0); c2.rotation_euler = (0, 0, -pi/2)
    def mv(u):
        T_ = u * 9.2; 
        for i, (e, h, t) in enumerate(D): k = clamp(T_ - i); full = rad(62) if i < 7 else rad(90); e.rotation_euler = (0, full * k * k, 0)
    mv(0); return r, mv
def till():
    """the old shop till from the 99 rupee film, with its little sign changed"""
    q = importlib.util.spec_from_file_location("things99", ROOT / "ninety-nine/things.py"); K = importlib.util.module_from_spec(q); q.loader.exec_module(K); w0 = K.words; K.words = lambda p, s, *a, **k: w0(p, "$ ONLY" if "99" in s else s, *a, **k); r = K.register(); r = r[0] if isinstance(r, tuple) else r; return r
def spin(): top = empty(None); top.rotation_euler = (rad(-13), 0, 0); r = btc(top); return top, lambda u: setattr(r, "rotation_euler", (0, 0, 2 * pi * u))

if __name__ == "__main__":
    main(dict(
        btc=J((0, -9, .5), (0, 0, 0), 2.35, spin, 24, res=720), pizza=J((0, -7, 6.4), (0, 0, .1), 3.6, still(pizza), res=1200), smile=J((0, -5.2, 8), (0, 0, .1), 3.5, still(lambda: pizza(None, 4, False, True)), res=1100), boxopen=J((-1.6, -8, 5.0), (0, .75, 1.35), 6.6, still(boxopen), res=1300), box=J((-2.6, -8, 3.6), (0, 0, .2), 4.9, still(boxshut), res=1000),
        laptop=J((0, -9, 1.7), (0, 0, 1.15), 4.0, still(laptop), res=1200), scooter=J((3.6, -8, 1.8), (-.18, 0, 1.18), 4.2, still(scooter), res=1200), sprout=J((-.8, -9, 2.0), (0, 0, 1.42), 3.4, still(sprout), res=1000), coinheap=J((0, -9, 3.0), (0, 0, 1.18), 5.0, still(coinheap), res=1300), till=J((-2.6, -8, 3.4), (.05, -.30, 1.12), 4.3, still(till), res=960), dominoes=J((-3.4, -9, 2.6), (.95, 0, 1.15), 7.2, dominoes, 22, res=1100)), ("sprout",), ("btc",))
