"""Objects for the 100 trillion note film, built from code and photographed in Blender on a clear background.
blender-python things.py OUT_DIR [--only a,b] [--quick]        (make note.png first: python3 note.py)"""
import sys, math, json, pathlib, random, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(1, str(ROOT / "gold"))
_s = importlib.util.spec_from_file_location("thingsN", ROOT / "natwarlal/things.py"); N = importlib.util.module_from_spec(_s); _s.loader.exec_module(N)
import numpy as np, bpy, bmesh, models as M
from models import *
from models import _new, _noise, _spin, words
from mathutils import Vector, noise as mn
mesh, curved, rock, iron, rect, UP = N.mesh, N.curved, N.rock, N.iron, N.rect, N.UP
HERE = pathlib.Path(__file__).resolve().parent          # the imports above bring their own HERE
BRASS, GOLD, NW, NH = N.BRASS, N.GOLD, 2.6, 2.6 * 1160 / 2400

def notemat():
    if "notem" not in T._m:
        m, nt, b = _new("notem"); t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(str(HERE / "note.png")); nt.links.new(t.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .62; b.inputs["Specular IOR Level"].default_value = .25
    return T._m["notem"]
def note3(p=None, w=NW, nx=56, nz=22):
    """one banknote as a soft sheet; returns (object, wave) where wave(phase, amount, curl) bends it"""
    h = w * NH / NW; vs = [((i / nx - .5) * w, 0, (k / nz - .5) * h) for k in range(nz + 1) for i in range(nx + 1)]; fs = [(k * (nx+1) + i, k * (nx+1) + i + 1, (k+1) * (nx+1) + i + 1, (k+1) * (nx+1) + i) for k in range(nz) for i in range(nx)]
    me = bpy.data.meshes.new("note"); me.from_pydata(vs, [], fs); uv = me.uv_layers.new()
    for l in me.loops: v = me.vertices[l.vertex_index].co; uv.data[l.index].uv = (v.x / w + .5, v.z / h + .5)
    me.materials.append(notemat()); [setattr(q, "use_smooth", True) for q in me.polygons]; o = link(bpy.data.objects.new("note", me), p); sd = o.modifiers.new("s", "SOLIDIFY"); sd.thickness = .008 * w / NW
    def wave(ph, amt=.07, curl=.0):
        for v, (x0, _, z0) in zip(me.vertices, vs): x, z = x0 / w, z0 / h; v.co = (x0 * (1 - .10 * abs(curl)), w / NW * (amt * math.sin(x * 5.2 - ph + z * 1.3) + amt * .45 * math.sin(x * 9 + ph * 2 - z * 2) + curl * (x * 2) ** 2 * .5), z0)
        me.update()
    wave(0); return o, wave
def notes():
    r = empty(None); o, w = note3(r); r.rotation_euler = (rad(-6), 0, rad(-9)); return r, lambda u: w(2 * pi * u, .075, .10)
def edge():
    """the side of a pile of paper"""
    if "edge" not in T._m: m, nt, b = _new("edge"); b.inputs["Roughness"].default_value = .8; n = _noise(nt, b, 6, .5, .02, 4, (.25, .25, 26)); cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = lin("#9db7a8"); cr.color_ramp.elements[1].color = lin("#f3ead0"); cr.color_ramp.elements[0].position = .38; cr.color_ramp.elements[1].position = .62; nt.links.new(n.outputs["Fac"], cr.inputs[0]); nt.links.new(cr.outputs[0], b.inputs["Base Color"])
    return T._m["edge"]
def bundle(p=None, w=1.5, t=.30, band="#b3231f", loc=(0, 0, 0), rot=(0, 0, 0)):
    """a banded stack of notes, lying flat"""
    r = empty(p, loc); r.rotation_euler = rot; h = w * NH / NW; box(r, (0, 0, t/2), (w, h, t), edge(), .012); o, wv = note3(r, w * .995, 8, 4); wv(0, 0, 0); o.rotation_euler = (-pi/2, 0, 0); o.location = (0, 0, t + .004); b = cloth(band, .1, .7); box(r, (0, 0, t/2), (w * .15, h + .012, t + .022), b, .008); return r
def pile(p=None, n=7, seed=3): r = empty(p); R = random.Random(seed); [bundle(r, 1.9, .30, loc=(R.uniform(-.07, .07), R.uniform(-.05, .05), i * .31), rot=(0, 0, rad(R.uniform(-7, 7)))) for i in range(n)]; return r
def boulder(p, loc, s, seed, m):
    """one big weathered granite rock"""
    b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=5, radius=1.)
    for v in b.verts:
        d = v.co.normalized(); q = Vector([math.copysign(abs(c) ** .72, c) for c in d]); k = 1 + .16 * mn.noise(d * 1.3 + Vector((seed * 7.1, 0, 0))) + .05 * mn.noise(d * 3.6 + Vector((0, seed * 3.3, 0))) + .012 * mn.noise(d * 14); v.co = Vector((q.x * s[0], q.y * s[1], q.z * s[2])) * k
    me = bpy.data.meshes.new("b"); b.to_mesh(me); b.free(); me.materials.append(m); [setattr(f, "use_smooth", True) for f in me.polygons]; o = link(bpy.data.objects.new("b", me), p); o.location = loc; return o
def rocks(p=None):
    """balancing rocks, the sort Zimbabwe is known for"""
    r = empty(p); a, b_, c = rock("#a8815c", "#5b4433", 1.4), rock("#b98f63", "#6b4f38", 1.6), rock("#96745a", "#4e3c30", 1.5); o = boulder(r, (0, 0, .62), (1.55, 1.2, .72), 1, a); boulder(r, (-.12, .0, 1.62), (.92, .8, .46), 2, b_).rotation_euler = (0, rad(6), 0); boulder(r, (.10, 0, 2.62), (1.35, 1.0, .68), 3, c).rotation_euler = (0, rad(-7), 0); boulder(r, (1.9, .5, .34), (.72, .6, .42), 5, b_); boulder(r, (-1.95, .3, .28), (.6, .5, .34), 6, c); return r
def tyre(p, loc, R, w, rot=UP):
    k, s = cloth("#1a1614", .1, .85), metal("#b9bcc0", .3); e = empty(p, loc); e.rotation_euler = rot; o = ring(e, (0, 0, 0), R - w * .5, w * .5, k, (0, 0, 0)); lathe(e, [(R - w * .85, -w * .34), (R - w * .78, 0), (R - w * .85, w * .34)], s); lathe(e, [(0, -w * .5), (w * .32, -w * .5), (w * .32, w * .5), (0, w * .5)], s); [curve(e, [(math.cos(a) * w * .2, math.sin(a) * w * .2, 0), (math.cos(a) * (R - w * .8), math.sin(a) * (R - w * .8), 0)], .018, s) for a in np.linspace(0, 2 * pi, 13)[:-1]]; return e
def wheelbarrow(p=None, cash=True, seed=4):
    """a builder's barrow, heaped with money"""
    r = empty(p); g, k, w = gloss("#1f6b5a", .3, .5), metal("#7d8084", .4, .1), wood("#b57a3c", "#6d4018", .5, (9, 1, 1))
    top, bot = [(-1.25, -.78), (1.05, -.70), (1.05, .70), (-1.25, .78)], [(-.95, -.52), (.45, -.46), (.45, .46), (-.95, .52)]; zt, zb = 1.42, .74; vs = [(x, y, zt) for x, y in top] + [(x, y, zb) for x, y in bot]; o = mesh(r, vs, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], g, False); sd = o.modifiers.new("s", "SOLIDIFY"); sd.thickness = .035; bv = o.modifiers.new("b", "BEVEL"); bv.width = .02; bv.segments = 3
    curve(r, [(*q, zt) for q in top], .035, k, True) if False else [curve(r, [(*top[i], zt), (*top[(i + 1) % 4], zt)], .035, k) for i in range(4)]; [ball(r, (*q, zt), .04, k) for q in top]
    for y in (-1, 1): curve(r, [(1.42, y * .13, .42), (.7, y * .36, .68), (-.6, y * .56, .80), (-1.5, y * .62, 1.02), (-2.35, y * .62, 1.10)], .042, w); curve(r, [(-2.02, y * .62, 1.07), (-2.42, y * .62, 1.105)], .062, cloth("#1a1614", .1)); curve(r, [(-.55, y * .54, .78), (-.72, y * .56, .3), (-.80, y * .56, .02)], .035, k); curve(r, [(.55, y * .40, .74), (1.1, y * .2, .62), (1.42, y * .13, .44)], .026, k)
    curve(r, [(-.80, -.56, .10), (-.80, .56, .10)], .03, k); curve(r, [(1.42, -.18, .42), (1.42, .18, .42)], .035, k); tyre(r, (1.42, 0, .42), .42, .17)
    if cash:
        R = random.Random(seed); n = 0
        for lay, (cnt, z, sx, sy) in enumerate(((5, 1.20, .42, .12), (9, 1.40, .72, .30), (9, 1.56, .74, .36), (6, 1.74, .52, .26), (3, 1.94, .26, .12))):
            for i in range(cnt): bundle(r, .78, .17, ("#b3231f", "#1f4f8a", "#e0a020")[n % 3], (-.12 + R.uniform(-sx, sx), R.uniform(-sy, sy), z + R.uniform(-.04, .05)), (rad(R.uniform(-13, 13)), rad(R.uniform(-13, 13)), R.uniform(0, 2 * pi))); n += 1
    return r
def press(p=None):
    """an old printing machine; the rollers turn"""
    r = empty(p); g, g2, b, s, d = gloss("#23424e", .32, .4), gloss("#16303a", .34, .4), metal(BRASS, .25), metal("#c9ccd2", .2), iron("#3a3a3e"); side = [(-1.35, 0), (1.35, 0), (1.35, .30), (1.12, .42), (1.05, 1.35), (.80, 2.25), (.35, 2.62), (-.35, 2.62), (-.80, 2.25), (-1.05, 1.35), (-1.12, .42), (-1.35, .30)]
    for y in (-1.02, 1.02): poly(r, side, .16, g, .03, (0, y, 0), UP, ([(.42 * math.cos(a), .92 + .30 * math.sin(a)) for a in np.linspace(0, 2 * pi, 28)[:-1]],)); [ball(r, (x, y - .10, z), .055, b) for x, z in ((-1.1, .18), (1.1, .18), (-.62, 2.2), (.62, 2.2))]
    box(r, (0, 0, .12), (2.9, 2.3, .20), g2, .03); rolls = []
    for x, z, R_, m in ((0, 2.10, .40, s), (0, 1.34, .36, b), (-.60, 1.70, .20, d), (.60, 1.70, .20, d)):
        e = empty(r, (x, 0, z)); e.rotation_euler = UP; q = empty(e); lathe(q, [(0, -.93), (R_, -.93), (R_, .93), (0, .93)], m); [box(q, (math.cos(a) * R_, math.sin(a) * R_, 0), (.05, .05, 1.7), g2 if m is not d else s, .01).__setattr__("rotation_euler", (0, 0, a)) for a in np.linspace(0, 2 * pi, 5)[:-1]]; rolls.append((q, 1 if z > 2 or R_ < .3 and x < 0 else -1, R_))
    box(r, (1.55, 0, 1.62), (1.1, 1.7, .05), wood("#8a5528", "#4c2a10", .4, (9, 1, 1)), .01).rotation_euler = (0, rad(14), 0); box(r, (-1.5, 0, 1.78), (1.0, 1.7, .05), wood("#8a5528", "#4c2a10", .4, (9, 1, 1)), .01).rotation_euler = (0, rad(12), 0); bundle(r, 1.25, .30, "#e9e2cf", (-1.5, 0, 1.80), (0, rad(12), pi/2))
    w = empty(r, (0, -1.22, 1.72)); w.rotation_euler = UP; h = empty(w); ring(h, (0, 0, 0), .62, .055, b, (0, 0, 0)); [curve(h, [(0, 0, 0), (math.cos(a) * .6, math.sin(a) * .6, 0)], .04, b) for a in np.linspace(0, 2 * pi, 6)[:-1]]; lathe(h, [(0, -.1), (.12, -.1), (.12, .12), (0, .12)], b); lathe(h, [(0, 0), (.06, 0), (.075, .30), (0, .33)], gloss("#7a1a14", .2), (.55, 0, .04))
    def mv(u): [setattr(q, "rotation_euler", (0, 0, s_ * u * pi / 2)) for q, s_, _ in rolls]; h.rotation_euler = (0, 0, u * 2 * pi / 5)
    mv(0); return r, mv
def bus(p=None):
    """a small town minibus"""
    r = empty(p); wt, bl, gl, k, cr = gloss("#f3efe4", .16), gloss("#1c5fa8", .16), mat("#0f2028", .04, 1.), cloth("#1a1614", .1, .8), metal("#d5d8dc", .12); L = [(-2.1, .42), (2.02, .42), (2.10, .62), (2.08, 1.12), (1.62, 1.28), (1.22, 2.12), (1.02, 2.24), (-1.95, 2.24), (-2.12, 2.08)]; Lc = [(-2.11, .40), (2.04, .40), (2.12, .62), (2.11, .92), (-2.13, .92)]
    poly(r, L, 1.66, wt, .09, rot=UP); poly(r, Lc, 1.70, bl, .085, rot=UP); box(r, (-.05, 0, 1.01), (4.28, 1.86, .035), gloss("#f2b01e", .2), .008)
    for y in (-1, 1): [poly(r, q, .02, gl, .012, (0, y * .925, 0), UP) for q in (rect(.70, .66, -1.66, 1.36), rect(.78, .66, -.84, 1.36), rect(.78, .66, .02, 1.36), [(.50, 1.36), (1.40, 1.36), (1.08, 2.02), (.50, 2.02)])]; box(r, (.46, y * .925, 1.2), (.018, .02, 1.5), k, .002); box(r, (.62, y * .94, 1.16), (.16, .03, .04), cr, .01)
    ws_ = mesh(r, [(1.665, -.74, 1.33), (1.665, .74, 1.33), (1.265, .68, 2.13), (1.265, -.68, 2.13)], [(0, 1, 2, 3)], gl, False); ws_.location = (.075, 0, .035); sd = ws_.modifiers.new("s", "SOLIDIFY"); sd.thickness = .02
    for y in (-1, 1): lathe(r, [(0, 0), (.14, 0), (.15, .03), (.11, .06), (0, .07)], gloss("#fff3c8", .05), (2.17, y * .62, .80), 32, (0, pi/2, 0)); ring(r, (2.18, y * .62, .80), .15, .02, cr, (0, pi/2, 0)); box(r, (2.19, y * .62, .57), (.03, .20, .06), gloss("#f08a1c", .1), .01)
    box(r, (2.20, 0, .80), (.03, .76, .16), k, .01); box(r, (2.19, 0, .42), (.12, 1.80, .13), cr, .04); [curve(r, [(1.62, y * .9, 1.42), (1.80, y * 1.10, 1.50), (1.80, y * 1.12, 1.62)], .02, k) for y in (-1, 1)]; [box(r, (1.80, y * 1.12, 1.62), (.05, .12, .24), k, .02) for y in (-1, 1)]
    for x in (-1.35, 1.36): [lathe(r, [(0, 0), (.44, 0), (.44, .03), (0, .03)], k, (x, y * .925 - .015, .44), 40, UP) for y in (-1, 1)]; [tyre(r, (x, y * .86, .37), .37, .22) for y in (-1, 1)]; [lathe(r, [(0, -.11), (.20, -.11), (.17, .02), (0, .02)], cr, (x, -.86, .37), 32, UP)]
    for i in range(3): box(r, (-1.45 + i * .78, 0, 2.42), (.62, 1.0 - .1 * i, .26 + .06 * (i % 2)), (wood("#9a5a2a", "#5c3012", .5), cloth("#a03a2a"), cloth("#d9a441"))[i], .04)
    [curve(r, [(-2.0, y * .7, 2.40), (.9, y * .7, 2.40)], .018, cr) for y in (-1, 1)]; [can(r, (x, y * .7, 2.35), .014, .14, cr, .002) for x in (-2.0, -1.0, 0, .9) for y in (-1, 1)]; return r
def zim(p=None):
    """the outline of the country as a thick golden-edged plaque"""
    d = json.load(open(ROOT.parent / "node_modules/world-atlas/countries-50m.json")); g = next(q for q in d["objects"]["countries"]["geometries"] if str(q.get("id")) == "716"); s, t = d["transform"]["scale"], d["transform"]["translate"]; pts = []
    for i in (g["arcs"][0] if g["type"] == "Polygon" else g["arcs"][0][0]):
        x = y = 0; A = []
        for dx, dy in d["arcs"][i if i >= 0 else ~i]: x += dx; y += dy; A.append((x * s[0] + t[0], y * s[1] + t[1]))
        A = A if i >= 0 else A[::-1]; pts += A[1:] if pts else A
    pts = pts[:-1]; cx, cy = (min(a for a, _ in pts) + max(a for a, _ in pts)) / 2, (min(b for _, b in pts) + max(b for _, b in pts)) / 2; k = 2.7 / (max(a for a, _ in pts) - min(a for a, _ in pts)); pts = [((a - cx) * k * math.cos(rad(19)), (b - cy) * k) for a, b in pts]; k = 2.7 / 2 / max(abs(a) for a, _ in pts); pts = [(a * k, b * k) for a, b in pts]
    r = empty(p); poly(r, pts, .30, metal(GOLD, .2), .05, rot=UP); poly(r, [(a * .965, b * .965) for a, b in pts], .06, gloss("#1f7a4a", .3, .4), .012, (0, -.20, 0), UP)
    hx, hy = (31.05 - cx) / 1, (-17.83 - cy); X, Z = hx * (2.7 / (33.06 - 25.24)), hy * (2.7 / (33.06 - 25.24)) / math.cos(rad(19)); e = empty(r, (X, -.25, Z)); e.rotation_euler = (rad(62), 0, 0); lathe(e, [(0, 0), (.02, .02), (.035, .5), (0, .5)], metal("#d5d8dc", .15)); ball(e, (0, 0, .60), .17, gloss("#d3202f", .08)); return r
def bank(p=None):
    """a central bank, as plain as a stamp: steps, columns, a sign"""
    r = empty(p); m, m2, sh = stone("#e6d6b8", .6), stone("#cdb890", .6), stone("#6a5238", .8); [box(r, (0, -.2 * (3 - i) / 2, .09 + i * .16), (5.0 - i * .24, 2.6 + (3 - i) * .22, .17), m2 if i % 2 else m, .015) for i in range(4)]; box(r, (0, .45, 1.75), (4.1, 1.5, 2.3), m2, .02)
    for i in range(6): lathe(r, [(0, 0), (.25, 0), (.25, .08), (.20, .13), (.185, .3), (.165, 1.95), (.21, 2.02), (.26, 2.08), (.26, 2.16), (0, 2.16)], m, (-1.85 + i * .74, -.78, .66), 28)
    box(r, (0, .02, 2.96), (4.45, 1.95, .26), m, .02); box(r, (0, .02, 3.13), (4.62, 2.05, .09), m2, .02); poly(r, [(-2.32, 0), (2.32, 0), (0, .98)], 1.9, m, .03, (0, .02, 3.18), UP); poly(r, [(-1.75, .13), (1.75, .13), (0, .82)], .05, m2, .01, (0, -.965, 3.18), UP); lathe(r, [(0, 0), (.24, 0), (.24, .05), (0, .06)], metal(GOLD, .2), (0, -.98, 3.50), 40, UP)
    poly(r, N.arch(.86, 1.62, 0, 0), .05, sh, .01, (0, -.32, .66), UP); poly(r, N.arch(.70, 1.50, 0, 0), .05, wood("#5a2d16", "#2c1208", .4), .01, (0, -.36, .66), UP); [poly(r, N.arch(.40, .95, x, .55), .04, sh, .01, (0, -.32, .66), UP) for x in (-1.48, -.74, .74, 1.48)]; words(r, "BANK", (0, -.99, 2.96), .30, metal("#8a5a1c", .3)); return r
def bread(p=None, slices=True):
    """a plain loaf"""
    r = empty(p); L = curved([(-.62, 0), (.62, 0), (.66, .10), (.64, .52), (.76, .72), (.74, .95), (.48, 1.13), (0, 1.18), (-.48, 1.13), (-.74, .95), (-.76, .72), (-.64, .52), (-.66, .10)], 5)[:-1]
    if "crust" not in T._m:
        m, nt, b = _new("crust"); b.inputs["Roughness"].default_value = .5; b.inputs["Coat Weight"].default_value = .25; b.inputs["Coat Roughness"].default_value = .35; n = _noise(nt, b, 5, .35, .03, 7); g = nt.nodes.new("ShaderNodeSeparateXYZ"); tc = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"], g.inputs[0]); ad = nt.nodes.new("ShaderNodeMath"); ad.operation = "MULTIPLY_ADD"; ad.inputs[1].default_value = .35; nt.links.new(n.outputs["Fac"], ad.inputs[0]); nt.links.new(g.outputs["Y"], ad.inputs[2]); cr = nt.nodes.new("ShaderNodeValToRGB"); e = cr.color_ramp.elements; e[0].position, e[0].color = .15, lin("#e2a352"); e[1].position, e[1].color = 1.3 / 1.35, lin("#7a3410"); q = e.new(.62); q.color = lin("#b9682a"); nt.links.new(ad.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], b.inputs["Base Color"])
        m, nt, b = _new("crumb"); b.inputs["Base Color"].default_value = lin("#f3dcae"); b.inputs["Roughness"].default_value = .95; b.inputs["Subsurface Weight"].default_value = .15; _noise(nt, b, 26, .9, .04, 5)
    cu, cb = T._m["crust"], T._m["crumb"]; S = lambda k: [(a * k, .59 + (b_ - .59) * k) for a, b_ in L]; R90 = (pi/2, 0, pi/2); poly(r, L, 1.9, cu, .05, (.22, 0, 0), R90); poly(r, S(.93), .02, cb, .01, (1.24, 0, 0), R90)
    if slices:
        for x, y, tl in ((1.62, -.04, 17), (2.0, -.10, 34)): e = empty(r, (x, y, 0)); e.rotation_euler = (0, rad(tl), 0); poly(e, L, .12, cu, .03, rot=R90); poly(e, S(.93), .02, cb, .01, (.10, 0, 0), R90)
    return r
def whiteflag():
    if "jack" not in bpy.data.images: I = bpy.data.images.new("jack", 8, 8, float_buffer=True); I.colorspace_settings.name = "Linear Rec.709"; I.pixels[:] = [.86, .84, .79, 1] * 64
    return M.flag()
def cent(p=None):
    r = empty(p); s = metal("#e4e7ec", .32, .03); e = empty(r); e.rotation_euler = UP; lathe(e, [(0, -.07), (.97, -.07), (1.0, -.05), (1.0, .05), (.97, .07), (.90, .07), (.88, .045), (0, .045)], s, seg=128); ring(e, (0, 0, .048), .78, .012, s, (0, 0, 0)); words(r, "10", (0, -.06, .13), .78, metal("#f4f6f9", .22), ex=.05); words(r, "CENTS", (0, -.06, -.42), .27, metal("#f4f6f9", .22), ex=.05); return r
def frame(p=None):
    """the same note, now behind glass on a stand"""
    r = empty(p); g, w, v = metal("#e9b04a", .2, .2), wood("#4a2412", "#200d05", .25, (9, 1, 1)), cloth("#5e1024", 1., .9); W_, H_ = 1.72, 1.02; e = empty(r, (0, 0, 1.55)); e.rotation_euler = (rad(-7), 0, 0); poly(e, [(-W_ - .2, -H_ - .2), (W_ + .2, -H_ - .2), (W_ + .2, H_ + .2), (-W_ - .2, H_ + .2)], .16, g, .06, rot=UP, holes=([(-W_, -H_), (W_, -H_), (W_, H_), (-W_, H_)],)); box(e, (0, .05, 0), (2 * W_, .03, 2 * H_), v, .004); o, wv = note3(e, 2.75); wv(0, .012, .0); o.location = (0, -.02, 0)
    box(r, (0, .06, .16), (3.3, 1.1, .30), w, .05); box(r, (0, .06, .36), (2.9, .8, .14), w, .04); box(r, (0, -.51, .17), (1.3, .03, .17), g, .01); return r
def boat(p=None):
    """the note, folded into a paper boat"""
    r = empty(p); m = notemat(); B, Tt, zt, y = .78, 1.62, .78, .50; U = lambda x, z: ((x + 1.65) / 3.3, .5 + (z - .45) * .5)
    def panel(vs, fs): me = bpy.data.meshes.new("bt"); me.from_pydata(vs, [], fs); uv = me.uv_layers.new(); [setattr(uv.data[l.index], "uv", U(*(me.vertices[l.vertex_index].co.x, me.vertices[l.vertex_index].co.z))) for l in me.loops]; me.materials.append(m); o = link(bpy.data.objects.new("bt", me), r); sd = o.modifiers.new("s", "SOLIDIFY"); sd.thickness = .016; return o
    for k in (-1, 1): panel([(-B, 0, 0), (B, 0, 0), (Tt, 0, zt), (0, k * y, zt * .92), (-Tt, 0, zt), (0, k * y * .55, .02)], [(0, 5, 3, 4), (5, 1, 2, 3)]); panel([(-.80, k * .10, .30), (.80, k * .10, .30), (0, k * .015, 1.62)], [(0, 1, 2)])
    return r

if __name__ == "__main__":
    main(dict(
        note=J((0, -9, .2), (0, 0, 0), 3.0, notes, 16, res=1080), pile=J((-2.2, -8, 3.4), (0, 0, 1.0), 3.5, still(pile), res=900), bundle=J((-2.2, -8, 4.0), (0, 0, .14), 2.6, still(lambda: bundle(None, 1.9, .34)), res=800),
        barrow=J((-3.6, -8, 3.0), (-.25, 0, 1.05), 4.6, still(wheelbarrow), res=1200), press=J((-5.2, -8, 3.2), (0, 0, 1.3), 4.7, press, 8, res=1000), bus=J((5.0, -8, 2.4), (0, 0, 1.22), 5.3, still(bus), res=1200), zim=J((-1.6, -9, .8), (0, 0, 0), 3.4, still(zim), res=1000), bank=J((-2.2, -10, 1.8), (0, 0, 2.05), 6.0, still(bank), res=1200),
        bread=J((3.4, -8, 2.6), (.62, 0, .54), 4.3, still(bread), res=1000), whiteflag=J((-.8, -9, 1.6), (.66, 0, 1.12), 2.75, whiteflag, 16, res=760), cent=J((-.9, -9, .5), (0, 0, 0), 2.4, still(cent), res=700), frame=J((-1.6, -9, 2.0), (0, 0, 1.42), 4.7, still(frame), res=1200), boat=J((-1.2, -8, 2.0), (0, 0, .78), 3.7, still(boat), res=1000)), ("cent", "press"), ("note", "press", "whiteflag"))
