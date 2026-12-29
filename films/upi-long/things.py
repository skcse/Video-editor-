"""Objects for the UPI film, built from code and photographed on a clear background. No real app, bank, shop or note is shown.
python3 screens.py, then blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, math, pathlib, random, importlib.util
import numpy as np, bpy, bmesh
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(1, str(ROOT / "gold"))
_s = importlib.util.spec_from_file_location("thingsE", ROOT / "emi/things.py"); E = importlib.util.module_from_spec(_s); _s.loader.exec_module(E)
import models as M
from models import *
from models import _new, words
from mathutils import Vector
HERE = pathlib.Path(__file__).resolve().parent
rr, mesh, rock, glow, UP, BRASS, STEEL = E.rr, E.mesh, E.rock, E.glow, E.UP, E.BRASS, E.STEEL
def pic(name, e=.55, r=.12):
    k = f"pic{name}{e}"
    if k not in T._m: m, nt, b = _new(k); t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(str(HERE / f"img/{name}.png")); nt.links.new(t.outputs[0], b.inputs["Base Color"]); nt.links.new(t.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = e; b.inputs["Roughness"].default_value = r
    return T._m[k]
def plane(p, w, h, m, loc=(0, 0, 0), rot=(0, 0, 0)):
    """a flat picture, facing -y"""
    o = mesh(p, [(-w/2, 0, -h/2), (w/2, 0, -h/2), (w/2, 0, h/2), (-w/2, 0, h/2)], [(0, 1, 2, 3)], m, False); uv = o.data.uv_layers.new()
    for l in o.data.loops: v = o.data.vertices[l.vertex_index].co; uv.data[l.index].uv = (v.x / w + .5, v.z / h + .5)
    o.location = loc; o.rotation_euler = rot; return o
def phone(screen, p=None, e=.5): E.screenmat = lambda q=1.: pic(screen, e); return E.phone(p, e)
def soundbox(p=None, txt_="₹800", body="#f06a24"):
    """the little box that says "...rupaye prapt hue" """
    r = empty(p); b, dk, g = gloss(body, .22, .8), gloss("#15101c", .25, .5), metal(BRASS, .24); poly(r, rr(2.2, 1.9, .34), .80, b, .10, (0, 0, 1.02), UP); poly(r, rr(1.86, 1.56, .24), .05, gloss("#fff2dc", .35, .4), .02, (0, -.49, 1.02), UP); poly(r, rr(1.60, .52, .10), .04, dk, .01, (0, -.53, 1.46), UP); words(r, txt_, (0, -.565, 1.46), .40, glow("led", "#7dffb0", 2.2), ex=.002, bev=0)
    R0 = .46; [can(r, (x * .115 + (.0575 if z % 2 else 0), -.525, .74 + z * .10), .034, .04, dk, .004, (pi/2, 0, 0)) for x in range(-7, 8) for z in range(-4, 5) if (x * .115 + (.0575 if z % 2 else 0)) ** 2 / .62 ** 2 + (z * .10) ** 2 / .36 ** 2 < 1]
    [can(r, (x, 0, 2.05), .10, .10, dk if x else gloss("#d3202f", .2), .02) for x in (-.34, 0, .34)]; [box(r, (x * .8, 0, .02), (.36, .70, .10), dk, .03) for x in (-1, 1)]; lathe(r, [(0, 0), (.05, 0), (.05, .02), (0, .02)], glow("dot", "#7dffb0", 6.), (.86, -.52, .50), 24, UP); return r
def qr(p=None):
    r = empty(p); e = empty(r, (0, 0, .16)); e.rotation_euler = (rad(-10), 0, 0); q = empty(e, (0, 0, 1.24)); poly(q, rr(1.80, 2.48, .10), .05, gloss("#fffdf6", .1), .015, rot=UP); plane(q, 1.70, 2.38, pic("qr", .12, .3), (0, -.045, 0)); box(r, (0, .02, .11), (2.0, .72, .22), wood("#7a3f1c", "#45200c", .3, (9, 1, 1)), .05); return r
def remote(p=None):
    r = empty(p); r.rotation_euler = (0, rad(14), rad(-8)); k, b = gloss("#1c1824", .25, .6), gloss("#4a4458", .3, .4); poly(r, rr(.84, 3.0, .26), .26, k, .07, rot=UP); f = -.215; can(r, (.0, f, 1.22), .10, .06, gloss("#d3202f", .15), .02, (pi/2, 0, 0)); ring(r, (0, f, .62), .24, .06, b); can(r, (0, f, .62), .11, .06, gloss("#ffc83a", .2), .02, (pi/2, 0, 0))
    [poly(r, rr(.17, .13, .05), .05, b, .012, (x * .23, f, -.02 - z * .24), UP) for x in (-1, 0, 1) for z in range(4)]; words(r, "UPI", (0, f - .01, -1.18), .24, gloss("#fff2dc", .3), ex=.004); return r
def postbox(p=None):
    """the round red Indian letter box"""
    r = empty(p); rd, bk, g = gloss("#d01c22", .2, .8), gloss("#141014", .3, .4), metal(BRASS, .25); lathe(r, [(0, 0), (.80, 0), (.82, .05), (.82, .34), (.76, .40), (0, .40)], bk); lathe(r, [(0, .38), (.72, .38), (.72, 2.30), (.76, 2.34), (.88, 2.40), (.90, 2.48), (.84, 2.56), (.66, 2.70), (.36, 2.80), (0, 2.84)], rd); [ring(r, (0, 0, z), .725, .025, rd, (0, 0, 0)) for z in (.62, 2.18)]
    e = empty(r, (0, 0, 0)); box(e, (0, -.71, 1.98), (.80, .12, .14), bk, .02); box(e, (0, -.74, 2.09), (.90, .22, .05), rd, .015, (rad(16), 0, 0)); poly(e, rr(1.02, .56, .06), .05, gloss("#fff6e2", .3), .012, (0, -.735, 1.42), UP); words(e, "NPCI", (0, -.775, 1.42), .36, gloss("#a01018", .25), ex=.01); ring(e, (.0, -.72, .92), .10, .02, g); return r
def rack(p=None):
    """a cupboard of computers that never sleeps"""
    r = empty(p); k, k2 = gloss("#1a1e2a", .3, .5), gloss("#2c3344", .35, .3); [box(r, (x * .92, 0, 1.75), (.10, 1.3, 3.5), k, .02) for x in (-1, 1)]; box(r, (0, 0, 3.48), (1.94, 1.3, .10), k, .02); box(r, (0, 0, .05), (1.94, 1.3, .10), k, .02); box(r, (0, .5, 1.75), (1.8, .2, 3.4), k, .01); R = random.Random(2); L = [glow("lg", "#5affa0", 7.), glow("la", "#ffb03a", 7.), glow("lb", "#5ab8ff", 7.)]
    for i in range(9):
        z = .34 + i * .355; box(r, (0, -.05, z), (1.70, 1.05, .30), k2, .02); [box(r, (-.62 + j * .075, -.585, z), (.030, .02, .19), k, .002) for j in range(10)]; [ball(r, (.34 + j * .115, -.59, z + (.05 if j % 2 else -.05)), .026, R.choice(L)) for j in range(4)]; can(r, (.78, -.59, z), .05, .03, metal(STEEL, .3), .01, (pi/2, 0, 0))
    return r
def samosa(p=None, seed=1):
    """one crisp samosa"""
    R = random.Random(seed); H = 1.25; vs = [(0, 0, H)] + [(math.cos(a) * 1.0, math.sin(a) * .92, 0) for a in (rad(-90), rad(30), rad(150))]; o = mesh(p, vs, [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)], rock("#d98a34", "#8a4412", 2.6), True); bpy.context.view_layer.objects.active = o
    b = o.modifiers.new("b", "BEVEL"); b.width = .17; b.segments = 5; s = o.modifiers.new("s", "SUBSURF"); s.levels = s.render_levels = 3; t = bpy.data.textures.new(f"n{seed}", "CLOUDS"); t.noise_scale = .30; d = o.modifiers.new("d", "DISPLACE"); d.texture = t; d.strength = .10; d.mid_level = .5; t2 = bpy.data.textures.new(f"m{seed}", "CLOUDS"); t2.noise_scale = .06; d = o.modifiers.new("d2", "DISPLACE"); d.texture = t2; d.strength = .025; return o
def plate(p=None):
    r = empty(p); st = metal(STEEL, .16, .01); lathe(r, [(0, 0), (1.5, 0), (1.95, .16), (2.0, .20), (1.96, .23), (1.5, .07), (0, .07)], st, seg=120)
    for i, (x, y, a, s) in enumerate(((-.72, .28, 20, .95), (.50, .50, 140, .92), (-.02, -.62, 65, .98))): o = samosa(r, i + 1); o.location = (x, y, .10); o.rotation_euler = (0, 0, rad(a)); o.scale = (s,) * 3
    q = empty(r, (1.18, -.60, .08)); lathe(q, [(0, 0), (.30, 0), (.42, .30), (.45, .32), (.40, .32), (.30, .06), (0, .06)], st); lathe(q, [(0, .22), (.37, .22), (0, .235)], gloss("#3f7a1c", .1)); return r
def atm(p=None):
    r = empty(p); b, w, k = gloss("#1f4f9a", .25, .6), gloss("#e8ecf4", .3, .4), gloss("#12161e", .3, .4); box(r, (0, 0, 1.75), (1.9, 1.3, 3.5), w, .06); box(r, (0, -.05, 3.22), (1.96, 1.36, .62), b, .05); words(r, "ATM", (0, -.745, 3.21), .50, glow("atm", "#ffffff", 1.6), ex=.01); box(r, (0, -.62, 2.34), (1.36, .12, .86), k, .03); box(r, (0, -.69, 2.34), (1.18, .02, .70), glow("scr", "#4aa0ff", 1.2), .005); words(r, "₹", (0, -.71, 2.34), .52, glow("scw", "#ffffff", 2.), ex=.002, bev=0)
    e = empty(r, (0, -.78, 1.62)); e.rotation_euler = (rad(28), 0, 0); box(e, (0, 0, 0), (1.5, .60, .10), b, .03); [box(e, (-.40 + i * .17, -.14 + j * .13, .07), (.12, .09, .05), w if j else gloss("#ffc83a", .3), .01) for i in range(3) for j in range(3)]; box(e, (.42, .02, .06), (.42, .07, .05), k, .01)
    box(r, (0, -.655, 1.10), (1.10, .08, .16), k, .02); [box(r, (-.02 + i * .02, -.86 - i * .02, 1.10 + i * .016), (.92, .52, .012), cloth("#a8cc9a", .05, .8), .002) for i in range(4)]; box(r, (0, -.60, .45), (1.5, .14, .50), b, .03); return r
def van(p=None):
    """the van that carries cash"""
    r = empty(p); b, dk, w, g = gloss("#2c5a44", .25, .7), gloss("#10141a", .15), gloss("#f0e6cc", .3, .4), metal(STEEL, .25); box(r, (-.55, 0, 1.42), (3.1, 1.6, 1.8), b, .10); box(r, (1.60, 0, 1.06), (1.3, 1.5, 1.08), b, .12); box(r, (1.42, 0, 1.78), (.90, 1.42, .62), b, .12); box(r, (1.86, 0, 1.76), (.10, 1.24, .46), dk, .03, (0, rad(-14), 0)); box(r, (1.42, -.72, 1.78), (.58, .06, .40), dk, .03); box(r, (-.55, -.81, 1.42), (2.9, .04, .52), w, .01); words(r, "CASH", (-.55, -.84, 1.41), .50, gloss("#2c5a44", .3), ex=.01)
    box(r, (.35, 0, .50), (4.0, 1.5, .16), dk, .03); box(r, (2.28, 0, .62), (.14, 1.5, .26), g, .04); [ball(r, (2.25, y * .55, 1.02), .13, glow("hl", "#fff0c0", 3.)) for y in (-1, 1)]; [box(r, (x, 0, 2.40), (.30, .30, .16), glow("bc", "#ffb03a", 2.5), .04) for x in (1.3,)]
    for x in (-1.45, 1.50):
        for y in (-.72, .72): lathe(r, [(0, -.16), (.28, -.16), (.46, -.14), (.50, -.06), (.50, .06), (.46, .14), (.28, .16), (0, .16)], cloth("#15151a", .1, .7), (x, y, .50), 64, (pi/2, 0, 0)); lathe(r, [(0, 0), (.26, 0), (.24, .05), (0, .07)], g, (x, y - .15 if y < 0 else y + .10, .50), 40, (pi/2, 0, 0))
    return r
def card(p=None):
    r = empty(p); r.rotation_euler = (rad(-6), rad(-10), rad(-10)); poly(r, rr(3.2, 2.0, .16), .035, gloss("#3a1a6a", .12), .012, rot=UP); f = -.036; poly(r, rr(.46, .36, .06), .012, metal("#ffc860", .2), .004, (-1.10, f, .22), UP); [box(r, (-1.10, f - .012, .22 + z), (.44, .004, .010), gloss("#6a4a10", .4), .001) for z in (-.08, .08)]
    words(r, "CREDIT CARD", (-.62, f, .70), .22, gloss("#ffe0a0", .2), ex=.003); words(r, "1234  5678  9012  3456", (0, f, -.26), .235, metal("#e8e0f8", .2), ex=.008); words(r, "SIRF ANIMATION", (-.78, f, -.72), .13, gloss("#c8b0f0", .3), ex=.002); can(r, (1.12, f, -.66), .24, .014, metal("#ffc860", .2), .003, (pi/2, 0, 0)); words(r, "₹", (1.12, f - .012, -.66), .34, gloss("#3a1a6a", .3), ex=.003); return r
def saree(p=None):
    """three folded sarees with gold borders"""
    r = empty(p); R = random.Random(3); gd = metal("#ffc860", .32)
    for i, (c, a) in enumerate((("#7a1a7a", 4), ("#c01450", -3), ("#e0482a", 2))):
        e = empty(r, (0, 0, .06 + i * .50)); e.rotation_euler = (0, 0, rad(a)); m = cloth(c, .7, .75)
        for k in range(4): w, d = 2.8 - i * .1 + R.uniform(-.05, .05), 1.8 + R.uniform(-.05, .05); z = k * .115; box(e, (0, 0, z), (w, d, .100), m, .045); [box(e, (x * (w/2 - .30), 0, z), (.30, d + .012, .106), gd, .045) for x in (-1, 1)]; [box(e, (x * (w/2 - .56), 0, z), (.05, d + .010, .104), gd, .045) for x in (-1, 1)]
        [lathe(e, [(0, 0), (.075, 0), (.05, .02), (0, .022)], gd, (x, y, 3 * .115 + .048), 20) for x in (-.55, -.18, .18, .55) for y in (-.45, 0, .45)]
    return r
def fridge(p=None):
    r = empty(p); w, g = gloss("#dfe8ee", .14, .9), metal(STEEL, .16); box(r, (0, .06, 1.95), (1.9, 1.4, 3.8), gloss("#b8c4cc", .3, .4), .10); box(r, (0, -.68, 2.95), (1.88, .16, 1.70), w, .07); box(r, (0, -.68, 1.05), (1.88, .16, 1.92), w, .07); [can(r, (-.74, -.86, z), .035, h, g, .01) for z, h in ((2.75, .90), (1.40, .90))]; [ball(r, (-.74, -.80, z), .05, g) for z in (2.32, 3.18, .97, 1.83)]; poly(r, rr(.42, .30, .05), .04, gloss("#ffc83a", .3), .01, (.42, -.79, 3.18), UP); poly(r, rr(.36, .36, .05), .04, gloss("#ff6a5a", .3), .01, (.10, -.79, 2.86), UP); [box(r, (x * .7, 0, .03), (.24, 1.1, .10), gloss("#22262c", .4), .02) for x in (-1, 1)]; return r
def govt(p=None):
    """a made-up government building with a dome"""
    r = empty(p); c, c2, dk, g = stone("#e6b888"), stone("#cf9560"), stone("#4a2a14"), metal(BRASS, .22); [box(r, (0, -.05 * (3 - i), .08 + i * .15), (5.4 - i * .28, 2.6 - i * .22, .16), c2 if i % 2 else c, .02) for i in range(3)]; box(r, (0, .25, 1.35), (4.5, 1.4, 1.75), c, .02); box(r, (0, .25, 2.32), (4.8, 1.75, .20), c2, .03); [box(r, (x, -.46, 1.20), (.30, .06, 1.05), dk, .01) for x in (-1.75, -1.17, -.58, 0, .58, 1.17, 1.75)]
    [lathe(r, [(0, 0), (.15, 0), (.15, .08), (.115, .12), (.10, 1.50), (.15, 1.60), (.15, 1.70), (0, 1.70)], c, (x, -.68, .50), 40) for x in (-2.05, -1.46, -.87, -.29, .29, .87, 1.46, 2.05)]; box(r, (0, -.70, 2.24), (4.5, .16, .30), c2, .02); poly(r, rr(1.70, .40, .05), .05, gloss("#fff2dc", .35, .3), .012, (0, -.80, 2.24), UP); words(r, "SARKAR", (0, -.84, 2.24), .29, gloss("#7a2a10", .3), ex=.01)
    can(r, (0, .25, 2.72), .98, .62, c, .03); [box(r, (math.cos(a) * .98, .25 + math.sin(a) * .98, 2.72), (.16, .10, .38), dk, .01, (0, 0, a + pi/2)) for a in np.linspace(0, 2 * pi, 17)[:-1]]; lathe(r, [(1.04, 0), (1.08, .05), (1.02, .10), (.98, .28), (.84, .58), (.58, .84), (.28, .98), (.12, 1.02), (.10, 1.14), (.06, 1.18), (.03, 1.52), (0, 1.54)], c2, (0, .25, 3.03)); ball(r, (0, .25, 4.60), .07, g); return r
def headset(p=None):
    r = empty(p); k, s, o = gloss("#1c1c26", .25, .6), cloth("#2a2a36", .3, .8), gloss("#f06a24", .2, .7); curve(r, [(1.0 * math.cos(a), 0, 1.0 * math.sin(a) * 1.12) for a in np.linspace(rad(-6), rad(186), 24)], .085, k); curve(r, [(.92 * math.cos(a), 0, .92 * math.sin(a) * 1.10) for a in np.linspace(rad(35), rad(145), 14)], .11, s)
    for x in (-1, 1): e = empty(r, (x * .98, 0, -.22)); e.rotation_euler = (0, x * pi/2, 0); lathe(e, [(0, -.26), (.40, -.26), (.46, -.20), (.46, -.06), (.40, 0), (0, 0)], s); lathe(e, [(0, 0), (.42, 0), (.42, .12), (.34, .18), (0, .19)], k); lathe(e, [(0, .19), (.20, .19), (.18, .22), (0, .22)], o)
    curve(r, [(-1.08, -.06, -.40), (-1.05, -.40, -.78), (-.70, -.80, -.98), (-.28, -.92, -1.0)], .035, k); ball(r, (-.24, -.93, -1.0), (.15, .10, .10), s); return r
def umbrella(p=None):
    r = empty(p); r.rotation_euler = (rad(8), rad(-14), 0); n = 8; cs = (cloth("#1f7a8a", .4, .7), cloth("#fff0d0", .3, .8))
    for i in range(n):
        vs, fs = [], []; m = 12
        for j in range(m + 1):
            u = j / m; R0 = 1.75 * math.sin(u * pi/2 * .98); z = 1.05 * math.cos(u * pi/2 * .98) + .10 * (1 - u)
            for k in range(m + 1): a = (i + k / m) / n * 2 * pi; dip = 1 - .10 * math.sin(k / m * pi) * u; vs.append((R0 * dip * math.cos(a), R0 * dip * math.sin(a), z + .16 * u ** 3 * math.sin(k / m * pi)))
        for j in range(m): [fs.append((j * (m+1) + k, j * (m+1) + k + 1, (j+1) * (m+1) + k + 1, (j+1) * (m+1) + k)) for k in range(m)]
        o = mesh(r, vs, fs, cs[i % 2], True); q = o.modifiers.new("s", "SOLIDIFY"); q.thickness = .03
    can(r, (0, 0, -.35), .04, 3.0, metal(STEEL, .2), .01); lathe(r, [(0, 0), (.06, 0), (.03, .16), (0, .18)], metal(BRASS, .2), (0, 0, 1.12), 24); curve(r, [(0, 0, -1.6), (0, 0, -1.95), (.10, 0, -2.18), (.32, 0, -2.22), (.48, 0, -2.06), (.48, 0, -1.92)], .075, wood("#7a3f1c", "#45200c", .3)); return r
def megaphone(p=None):
    r = empty(p); r.rotation_euler = (0, rad(-14), rad(-34)); w, o = gloss("#fff2dc", .25, .7), gloss("#e8382a", .2, .8); lathe(r, [(.24, -1.0), (.26, -.4), (.34, .1), (.55, .65), (.90, 1.10), (1.02, 1.18), (1.04, 1.22), (.98, 1.20), (.84, 1.06), (.48, .60), (.26, .08), (.0, .0)], w, rot=(0, -pi/2, 0)); lathe(r, [(.98, 1.13), (1.06, 1.18), (1.06, 1.27), (1.0, 1.25)], o, rot=(0, -pi/2, 0)); lathe(r, [(0, -1.28), (.30, -1.28), (.36, -1.20), (.36, -.74), (.28, -.66), (0, -.66)], o, rot=(0, -pi/2, 0)); curve(r, [(.62, 0, -.26), (.60, 0, -.60), (.52, 0, -.92)], .12, o); box(r, (.60, -.10, -.42), (.10, .10, .20), gloss("#1c1824", .3), .03); return r
def bundle(p=None, n=1):
    """packs of made-up ₹500 notes"""
    r = empty(p); R = random.Random(4); pp, bd = cloth("#e4ecd8", .05, .9), gloss("#e8602a", .4, .2)
    for i in range(n):
        e = empty(r, (R.uniform(-.10, .10) * (n > 1), R.uniform(-.06, .06) * (n > 1), i * .47)); e.rotation_euler = (0, 0, rad(R.uniform(-5, 5) * (n > 1))); [box(e, (R.uniform(-.012, .012), R.uniform(-.012, .012), .025 + k * .044), (2.4, 1.04, .036), pp, .003) for k in range(10)]; o = plane(e, 2.4, 1.04, pic("note", .08, .6), (0, 0, .452), (-pi/2, 0, 0)); box(e, (.62, 0, .228), (.34, 1.07, .476), bd, .008)
    return r
def _pizza():
    """two objects from the pizza film, with rupee coins instead"""
    q = importlib.util.spec_from_file_location("thingsP", ROOT / "pizza/things.py"); m = importlib.util.module_from_spec(q); q.loader.exec_module(m); m.btc = lambda p=None, *a, **k: E.rupee(p); return m
if __name__ == "__main__":
    ph = lambda s: J((-1.4, -9, .5), (0, 0, 0), 2.5, still(lambda: phone(s)), res=1300)
    main(dict(
        soundbox=J((-2.2, -9, 2.6), (0, 0, 1.02), 3.0, still(soundbox), res=1300), qr=J((-1.8, -9, 2.2), (0, 0, 1.40), 3.4, still(qr), res=1200), pay=ph("pay"), done=ph("done"), app=ph("app"), remote=J((-1.2, -9, .8), (0, 0, 0), 3.5, still(remote), res=1000), postbox=J((-1.2, -9, 2.6), (0, 0, 1.44), 3.5, still(postbox), res=1200), rack=J((-3.2, -9, 3.2), (0, 0, 1.75), 4.6, still(rack), res=1200),
        plate=J((-1.0, -8, 5.2), (0, 0, .45), 4.6, still(plate), res=1300), atm=J((-3.0, -9, 3.0), (0, -.1, 1.75), 4.5, still(atm), res=1200), van=J((2.6, -9, 2.6), (.25, 0, 1.25), 5.3, still(van), res=1300), card=J((0, -9, .6), (0, 0, 0), 3.8, still(card), res=1100), saree=J((-2.2, -8, 4.0), (0, 0, .58), 3.9, still(saree), res=1000), fridge=J((-3.4, -9, 3.0), (0, 0, 1.95), 4.8, still(fridge), res=1100),
        govt=J((-2.6, -10, 2.8), (0, 0, 2.20), 6.2, still(govt), res=1300), headset=J((-2.4, -9, 1.6), (0, -.1, 0), 3.2, still(headset), res=1000), umbrella=J((-1.4, -9, -1.0), (0, 0, -.45), 4.6, still(umbrella), res=1000), megaphone=J((-1.0, -9, 1.6), (0, 0, 0), 3.3, still(megaphone), res=1000), bundle=J((-2.4, -8, 4.2), (0, 0, .24), 3.1, still(bundle), res=1000), sprout=J((-.8, -9, 2.0), (0, 0, 1.42), 3.4, still(lambda: _pizza().sprout()), res=1000), coinheap=J((0, -9, 3.0), (0, 0, 1.18), 5.0, still(lambda: _pizza().coinheap()), res=1300), stack=J((-2.4, -9, 2.6), (0, 0, 1.18), 3.7, still(lambda: bundle(None, 5)), res=1100)))
