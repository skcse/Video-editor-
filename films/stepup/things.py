"""Two money trees that grow from the same sprout, for the step-up SIP short. One coin on a tree is 10 lakh: the first tree has 10, the second 20.
blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, math, pathlib, random, importlib.util
import numpy as np, bpy, bmesh
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(1, str(ROOT / "gold"))
def load(n, f): s = importlib.util.spec_from_file_location(n, ROOT / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
E = load("thingsE", "emi/things.py")
from models import *
from models import _new, words
from mathutils import Vector
HERE = pathlib.Path(__file__).resolve().parent; rr, mesh, glow, UP, BRASS, STEEL = E.rr, E.mesh, E.glow, E.UP, E.BRASS, E.STEEL
def softcoin(p=None, s="₹"):
    """the gold coin of the EMI film, less shiny, so the sign can be read from far"""
    r = empty(p); g, g3 = metal("#ffb52e", .50, .02), metal("#ffcf66", .36, .02); e = empty(r); e.rotation_euler = UP; lathe(e, [(0, -.075), (.86, -.075), (.90, -.11), (.985, -.11), (1.0, -.09), (1.0, .09), (.985, .11), (.90, .11), (.86, .075), (0, .075)], g, seg=72); ring(e, (0, 0, .078), .78, .014, g3, (0, 0, 0)); words(r, s, (0, -.09, .02), 1.55, gloss("#7a4206", .5, .2), (pi/2, 0, 0), .05, .012); return r
E.rupee = softcoin
def pot(p, c, c2):
    r = empty(p); m, m2 = stone(c, .65), stone(c2, .6); lathe(r, [(0, 0), (.50, 0), (.54, .04), (.70, .86), (.70, .88), (.62, .88), (.60, .78), (0, .78)], m); lathe(r, [(.70, .80), (.78, .80), (.80, .84), (.80, 1.02), (.77, 1.06), (.66, 1.06), (.64, .90), (.68, .84)], m2); lathe(r, [(0, .94), (.40, .96), (.65, .92)], stone("#3a2418", .95)); R = random.Random(2); [ball(r, (math.cos(a) * q, math.sin(a) * q, .95), R.uniform(.03, .07), stone(R.choice(("#4a3020", "#2c1a10", "#5a4030")), .95)) for a, q in ((R.uniform(0, 6.28), R.uniform(.1, .56)) for _ in range(26))]; return r
def leafmesh(k):
    """a pointed leaf, folded a little along the middle"""
    n = 9; vs, fs = [], []
    for i in range(n + 1): u = i / n; w = .15 * math.sin(math.pi * u ** .8) ** .9; z = .42 * u; b = -.06 * u * u; vs += [(-w, b + .035 * w / .15, z), (0, b, z), (w, b + .035 * w / .15, z)]
    for i in range(n): fs += [(3 * i, 3 * i + 1, 3 * i + 4, 3 * i + 3), (3 * i + 1, 3 * i + 2, 3 * i + 5, 3 * i + 4)]
    me = bpy.data.meshes.new(f"leaf{k}"); me.from_pydata(vs, [], fs); [setattr(q, "use_smooth", True) for q in me.polygons]; me.materials.append(gloss(("#3f9a34", "#57b03e", "#2f7f2c")[k], .34, .35)); return me
def plan(kind):
    """the whole tree, worked out once: branches, leaves and coins, and when each one comes"""
    big_ = kind == "b"; R = random.Random(11 if big_ else 7); H = 4.15 if big_ else 2.55; T_ = lambda u: Vector((.20 * math.sin(u * 3.4) * (1 if big_ else .7), .05 * math.sin(u * 5), .92 + H * .86 * u)); tr = [T_(u) for u in np.linspace(0, 1, 9)]; TE = .84; when = lambda u: TE * (.5 - math.sin(math.asin(1 - 2 * min(.999, u)) / 3)); br, lv, cn = [(tr, .125 if big_ else .085, 0., TE)], [], []; n = 13 if big_ else 7
    for i in range(n):
        u = .30 + .68 * i / (n - 1); a = i * 2.4 + .5; L_ = (1.62 if big_ else 1.02) * (1 - .52 * (u - .3) ** 1.2) * R.uniform(.88, 1.1); q0 = T_(u); d = Vector((math.cos(a), math.sin(a) * .62, 0)); pts = [q0 + d * L_ * s + Vector((0, 0, L_ * (.55 * s - .10 * s * s + .10 * math.sin(s * 5 + i)))) for s in np.linspace(0, 1, 6)]; t0 = when(u) - .03; br.append((pts, .055 if big_ else .042, t0, min(1., t0 + .24))); m = 24 if big_ else 21
        for j in range(m): s = .22 + .78 * j / (m - 1); k = min(4, int(s * 5)); q = pts[k].lerp(pts[k + 1], s * 5 - k); lv.append((q, (R.uniform(-1.2, 1.2), R.uniform(-1.3, 1.3), R.uniform(0, 6.28)), R.uniform(.95, 1.45), min(.90, t0 + .20 * s), R.randrange(3)))
        cn.append((pts[-1] + Vector((0, 0, -.28)), t0 + .26))
    for j in range(34 if big_ else 22): q = T_(1 - .20 * R.random()); lv.append((q, (R.uniform(-1.0, 1.0), R.uniform(-1.0, 1.0), R.uniform(0, 6.28)), R.uniform(1.0, 1.5), R.uniform(.74, .86), R.randrange(3)))
    need = (20 if big_ else 10) - len(cn); src = [b for b in br[1:]]
    for i in range(need): pts = src[(i * 2 + 1) % len(src)][0]; q = pts[2].lerp(pts[3], .3); cn.append((q + Vector((0, 0, -.40)), src[(i * 2 + 1) % len(src)][2] + .26))
    for _ in range(200):                                    # no coin hides another
        for i in range(len(cn)):
            for j in range(i):
                a, b = cn[i][0], cn[j][0]; dx, dz = a.x - b.x, a.z - b.z; d = math.hypot(dx, dz) + 1e-6
                if d < .60: k = (.60 - d) / 2 / d; a.x += dx * k; b.x -= dx * k; a.z += dz * k; b.z -= dz * k
            cn[i][0].z = max(1.75, cn[i][0].z)
    for q, _ in cn: q.y = -.62 + .10 * q.y
    return br, lv, cn
def sub(pts, u):
    n = (len(pts) - 1) * u; k = min(int(n), len(pts) - 2); return [tuple(q) for q in pts[:k + 1]] + [tuple(pts[k].lerp(pts[k + 1], n - k))]
def tree(kind):
    def b():
        r = empty(None); pot(r, *(("#d8642e", "#e87a3e") if kind == "a" else ("#1a9a88", "#28b09c"))); br, lv, cn = plan(kind); bark = stone("#7a5230", .85); green = stone("#6a9a3a", .7); L_ = [leafmesh(k) for k in range(3)]; coins = E.copies(len(cn), lambda i: (cn[i][0], (rad(-15), 0, rad(-16 + 32 * ((i * 37) % 10) / 9))), .01); leaves = []; tw = []
        for q, a, s, t0, k in lv: o = bpy.data.objects.new("lf", L_[k]); link(o, r); o.location = q; o.rotation_euler = a; leaves.append((o, s, t0))
        def mv(u):
            for o in tw: bpy.data.objects.remove(o, do_unlink=True)
            tw.clear(); g = .10 + .90 * u; e_ = lambda x: 0 if x <= 0 else 1 if x >= 1 else x * x * (3 - 2 * x)
            for i, (pts, rd, t0, t1) in enumerate(br):
                f = e_((g - t0) / (t1 - t0)) if i else max(.12, e_(g / t1))
                if f > .03: q = sub(pts, f); q = q if len(q) > 2 else [q[0], tuple((Vector(q[0]) + Vector(q[1])) / 2), q[1]]; tw.append(curve(r, q, rd * (.35 + .65 * g), bark if g > .30 else green, taper=lambda s, i=i: 1 - (.72 if i else .62) * s))
            for o, s, t0 in leaves: k = e_((g - t0) / .12) * s; o.scale = (max(k, .0001),) * 3; o.hide_render = k < .01
            for o, (q, t0) in zip(coins, cn): x = (g - min(t0, .90)) / .10; k = 0 if x <= 0 else 1 if x >= 1 else 1 - (1 - x) ** 2 * (1 - 1.2 * x); o.scale = (max(.0001, .262 * k),) * 3; [setattr(c, "hide_render", k < .01) for c in o.children_recursive]
            tip = Vector(sub(br[0][0], max(.12, e_(g / br[0][3])))[-1]); k = 1.35 * (1 - .75 * e_((g - .70) / .18)); more = e_((g - .14) / .16)      # the young leaves ride on the tip of the trunk
            for a, h, f in ((-.95, 0, 1), (.95, 0, 1), (-1.3, -.22, more), (1.25, -.30, more), (-.35, .02, more), (.45, .04, more), (-1.2, -.52, more), (1.3, -.62, more)):
                if f > .02: o = bpy.data.objects.new("sp", L_[1 if h else 0]); link(o, r); o.location = tip + Vector((0, -.03, h)); o.rotation_euler = (0, a, 0); o.scale = (k * f,) * 3; tw.append(o)
        return r, mv
    return b
def hat(p=None):
    """a magician's hat with a star wand"""
    r = empty(p); r.rotation_euler = (rad(-8), rad(10), 0); k, b = cloth("#17131c", .35), gloss("#d3202f", .3, .5); lathe(r, [(0, 0), (.66, 0), (.72, .9), (.78, 1.42), (.72, 1.44), (.66, .9), (.60, .06), (0, .06)], k); lathe(r, [(.665, .06), (.68, .06), (.70, .34), (.685, .34)], b); lathe(r, [(.60, -.02), (1.14, .02), (1.20, .10), (1.14, .06), (.62, .03)], k); return r
if __name__ == "__main__":
    c = dict(cam=(0, -14, 3.1), at=(0, 0, 2.72), span=6.1); main(dict(treea=dict(**c, build=tree("a"), n=24, move=None, res=800), treeb=dict(**c, build=tree("b"), n=30, move=None, res=1000)))
