"""Objects for the temple-vault film, built from code and photographed in Blender on a clear background.
The door, temple tower, jewels and lamp are imagined: none is a copy of the real ones.
blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, math, pathlib, random, importlib.util
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(1, str(ROOT / "gold"))
_s = importlib.util.spec_from_file_location("things99", ROOT / "ninety-nine/things.py"); N9 = importlib.util.module_from_spec(_s); _s.loader.exec_module(N9)
import numpy as np, bpy, bmesh, models as M
from models import *
from models import _spin
from mathutils import Vector, noise
mesh, curved = N9.mesh, N9.curved
BRASS, GOLD = "#e6ae4c", "#ffb834"

def iron(c="#4b423d", rust="#7a4220", r=.48, amt=.5):
    """dark old iron with some rust in it"""
    k = ("iron", c, rust, r, amt)
    if k not in T._m:
        m, nt, b = M._new(k); b.inputs["Metallic"].default_value = .8; b.inputs["Roughness"].default_value = r; n = M._noise(nt, b, 5, .30, .03, 8); cr = nt.nodes.new("ShaderNodeValToRGB"); e = cr.color_ramp.elements; e[0].position, e[0].color = .42, lin(c); e[1].position, e[1].color = .42 + .5 * (1 - amt) + .06, lin(rust); nt.links.new(n.outputs["Fac"], cr.inputs["Fac"]); nt.links.new(cr.outputs[0], b.inputs["Base Color"])
    return T._m[k]
def rock(c="#8a7a66", c2="#5a4c3e", scale=3.):
    """weathered granite"""
    k = ("rock", c, c2, scale)
    if k not in T._m:
        m, nt, b = M._new(k); b.inputs["Roughness"].default_value = .82; n = M._noise(nt, b, scale, .55, .05, 10); cr = nt.nodes.new("ShaderNodeValToRGB"); e = cr.color_ramp.elements; e[0].position, e[0].color = .36, lin(c2); e[1].position, e[1].color = .64, lin(c); nt.links.new(n.outputs["Fac"], cr.inputs["Fac"]); nt.links.new(cr.outputs[0], b.inputs["Base Color"])
    return T._m[k]
def coin_mesh(m):
    """one old gold coin, shared by every copy"""
    k = "coin:" + m.name
    if k not in bpy.data.meshes:
        o = lathe(None, [(0, -.018), (.105, -.018), (.11, -.024), (.125, -.024), (.13, -.018), (.13, .018), (.125, .024), (.11, .024), (.105, .018), (.075, .018), (.07, .024), (0, .026)], m, seg=28); o.data.name = k; bpy.data.objects.remove(o)
    return bpy.data.meshes[k]
def heap(p, R, H, n, seed=1, loc=(0, 0, 0), power=1.):
    """a mound of coins: many copies of one coin lying on a cone"""
    r = empty(p, loc); g = [metal(GOLD, .2), metal("#f0a02a", .26), metal("#ffcb58", .18)]; ms = [coin_mesh(m) for m in g]; q = random.Random(seed); f = lambda d: H * (1 - min(1, d / R)) ** power; lathe(r, [(0, 0), (R * .96, 0)] + [(R * .96 * (1 - i / 10), f(R * i and R * (1 - i / 10)) * .93) for i in range(1, 11)], g[1])
    for i in range(n):
        a = q.random() * 2 * pi; d = R * math.sqrt(q.random()) * 1.03; o = link(bpy.data.objects.new("c", ms[i % 3]), r); sl = math.atan2(f(max(0, d - .06)) - f(d + .06), .12); o.location = (math.cos(a) * d, math.sin(a) * d, f(d) + q.uniform(-.01, .05)); n_ = Vector((math.cos(a) * math.sin(sl), math.sin(a) * math.sin(sl), math.cos(sl))) + Vector((q.gauss(0, .28), q.gauss(0, .28), 0)); o.rotation_euler = n_.to_track_quat("Z", "Y").to_euler(); o.scale = (q.uniform(.9, 1.12),) * 3
    return r

def vaultdoor(p=None, gold=True, room=True):
    """a stone doorway with two iron leaves; move(u) swings them open"""
    r = empty(p); s, s2, fe, st = rock("#a8947a", "#6f5d49"), rock("#8f7b62", "#59493a", 5.), iron(), iron("#6a5d52", "#5a3a24", .4, .25); g = metal("#b98a3e", .32, .15)
    for k in (-1, 1):
        box(r, (k * 1.36, 0, 1.6), (.62, .62, 3.2), s, .03); box(r, (k * 1.36, -.06, .16), (.78, .74, .32), s2, .04); box(r, (k * 1.36, -.06, 3.06), (.76, .74, .26), s2, .04); [box(r, (k * 1.36, -.315, z), (.40, .04, .50), s2, .03) for z in (.75, 1.40, 2.05, 2.62)]; [lathe(r, [(0, .05), (.06, .045), (.13, .02), (.16, 0)], s, (k * 1.36, -.33, z), 24, (pi/2, 0, 0)) for z in (.75, 1.40, 2.05, 2.62)]
    box(r, (0, 0, 3.42), (3.6, .72, .46), s, .04); box(r, (0, -.05, 3.72), (3.9, .86, .16), s2, .04); poly(r, [(-1.5, 0), (1.5, 0), (1.2, .30), (.55, .46), (0, .78), (-.55, .46), (-1.2, .30)], .55, s, .04, (0, 0, 3.80), (pi/2, 0, 0)); [lathe(r, [(0, .07), (.05, .06), (.10, .03), (.13, 0)], s2, (x, -.36, 3.42), 20, (pi/2, 0, 0)) for x in np.linspace(-1.5, 1.5, 11)]
    lathe(r, [(0, .10), (.10, .085), (.18, .05), (.27, .02), (.30, 0)], g, (0, -.28, 4.10), 32, (pi/2, 0, 0)); [lathe(r, [(0, .05), (.04, .045), (.07, 0)], g, (.20 * math.cos(a), -.30, 4.10 + .20 * math.sin(a)), 14, (pi/2, 0, 0)) for a in np.linspace(0, 2 * pi, 9)[:-1]]
    for i in range(2): box(r, (0, -.40 - i * .28, -.08 - i * .13), (3.5 + i * .4, .5, .14), s2, .03)
    if room:
        dk = mat("#140a06", .9); box(r, (0, 1.9, 1.55), (2.6, .05, 3.2), dk, .002); [box(r, (k * 1.3, 1.0, 1.55), (.05, 1.8, 3.2), dk, .002) for k in (-1, 1)]; box(r, (0, 1.0, 3.15), (2.6, 1.8, .05), dk, .002); box(r, (0, 1.0, -.02), (2.6, 1.8, .05), dk, .002)
        if gold: pile = heap(r, 1.10, 1.35, 480, 3, (0, 1.30, 0)); l = bpy.data.lights.new("in", "AREA"); l.size = 1.2; l.energy = 0; l.color = (1, .72, .32); o = link(bpy.data.objects.new("in", l), r); o.location = (0, .55, 2.95); o.rotation_euler = (rad(-14), 0, 0); inside = l
    leaves = []
    for k in (-1, 1):
        h = empty(r, (k * 1.05, -.08, 0)); L = empty(h, (-k * 1.05, 0, 0)); x0 = k * .525; box(L, (x0, 0, 1.6), (1.03, .12, 3.14), fe, .015)
        for z in (.18, .82, 1.60, 2.38, 3.02): box(L, (x0, -.075, z), (1.02, .035, .17), st, .012); [ball(L, (x0 + dx, -.10, z), (.036, .030, .036), st) for dx in np.linspace(-.42, .42, 6)]
        for x in (k * .075, k * .98): box(L, (x, -.072, 1.6), (.11, .03, 3.1), st, .01)
        for z in (.50, 1.21, 1.99, 2.70): [lathe(L, [(0, .11), (.02, .08), (.055, .02), (.07, 0)], st, (x0 + dx, -.06, z), 14, (pi/2, 0, 0)) for dx in (-.25, 0, .25)]
        ring(L, (k * .30, -.15, 1.44), .13, .022, g, (rad(80), 0, 0)); lathe(L, [(0, .10), (.05, .09), (.08, .03), (.10, 0)], g, (k * .30, -.09, 1.585), 20, (pi/2, 0, 0)); leaves.append((k, h))
    lk = empty(r, (0, -.23, 1.60)); box(lk, (0, .04, .04), (.62, .05, .11), st, .012); q = padlock(lk); q.scale = (.30,) * 3; q.location = (0, -.06, -.34)
    def move(u):
        for k, h in leaves: h.rotation_euler = (0, 0, k * rad(112) * u)
        lk.scale = (1, 1, 1) if u < .01 else (.0001,) * 3
        if room and gold: inside.energy = 420 * min(1, u * 5); pile.scale = (1, 1, 1) if u > .01 else (.0001,) * 3
    move(0); return r, move
def padlock(p=None):
    r = empty(p); b, d, s = metal("#b07a34", .34, .25), iron("#3a322e", "#5e3a22", .4, .3), metal("#8c8378", .3, .2); poly(r, [(-.62, -.62), (.62, -.62), (.74, -.40), (.74, .45), (.55, .66), (-.55, .66), (-.74, .45), (-.74, -.40)], .46, b, .06, rot=(pi/2, 0, 0)); poly(r, [(-.50, -.50), (.50, -.50), (.60, -.34), (.60, .38), (.44, .54), (-.44, .54), (-.60, .38), (-.60, -.34)], .52, metal("#8f5f26", .4, .3), .04, rot=(pi/2, 0, 0))
    curve(r, [(-.42, 0, .55), (-.42, 0, .95), (-.42, 0, 1.25), (-.22, 0, 1.52), (.22, 0, 1.52), (.42, 0, 1.25), (.42, 0, .95), (.42, 0, .55)], .105, s); [ball(r, (x, -.30, z), .055, s) for x in (-.46, .46) for z in (-.34, .36)]
    lathe(r, [(0, .05), (.20, .05), (.24, .03), (.26, 0)], s, (0, -.29, .02), 40, (pi/2, 0, 0)); can(r, (0, -.345, .06), .07, .02, mat("#0a0605", .9), .002, (pi/2, 0, 0)); poly(r, [(-.035, 0), (.035, 0), (.06, -.17), (-.06, -.17)], .02, mat("#0a0605", .9), .002, (0, -.345, .05), (pi/2, 0, 0)); return r
def tower(p=None):
    """a South Indian temple gateway tower, simplified"""
    r = empty(p); c, c2, dk, g = stone("#eadcbc"), stone("#d8c290"), mat("#3a2414", .8), metal(GOLD, .18); disc(r, 2.7, "#d9b98a"); box(r, (0, 0, .10), (4.0, 2.2, .2), c2, .02)
    poly(r, [(-1.75, 0), (1.75, 0), (1.65, 1.35), (-1.65, 1.35)], 1.7, c, .02, (0, 0, .2), (pi/2, 0, 0), ()); poly(r, [(-.42, 0), (.42, 0), (.42, 1.05), (-.42, 1.05)], .06, c2, .03, (0, -.90, .2), (pi/2, 0, 0)); box(r, (0, -.94, .66), (.62, .04, .92), dk, .004)
    for k in (-1, 1):
        for x in (.70, 1.05, 1.42): can(r, (k * x, -.88, .85), .055, 1.25, c2, .01); lathe(r, [(.055, 0), (.10, .05), (.10, .09), (0, .1)], c2, (k * x, -.88, 1.42), 16)
        [box(r, (k * x, -.875, .72), (.17, .03, .5), dk, .004) for x in (.875, 1.235)]
    z = 1.55; box(r, (0, 0, z + .04), (3.62, 1.94, .10), c2, .02); n = 7
    for i in range(n):
        w, d, h = 3.05 - i * .27, 1.45 - i * .12, .44 - i * .018; z0 = z + .09; box(r, (0, 0, z0 + h/2), (w, d, h), c, .015); box(r, (0, 0, z0 + h), (w + .16, d + .16, .07), c2, .02); m = max(3, 9 - i) | 1
        for j in range(m):
            x = (j / (m - 1) - .5) * (w - .22); big = j == m // 2; q = .30 if big else .17
            if big: box(r, (x, -d/2 - .02, z0 + h * .44), (.20, .08, h * .66), dk, .004); poly(r, [(-.17, 0), (.17, 0), (.11, .13), (0, .19), (-.11, .13)], .10, g if i % 2 == 0 else c2, .01, (x, -d/2 - .05, z0 + h * .76), (pi/2, 0, 0))
            else: lathe(r, [(.075, 0), (.085, .02), (.07, .05), (.075, h * .55), (.10, h * .6), (.085, h * .72), (.03, h * .84), (0, h * .92)], c2 if j % 2 else c, (x, -d/2 - .03, z0 + .02), 14)
        for y in (-.5, 0, .5): [lathe(r, [(.07, 0), (.07, h * .55), (.10, h * .6), (.03, h * .84), (0, h * .92)], c2, (k * (w/2 + .02), y * (d - .25), z0 + .02), 12) for k in (-1, 1)]
        z = z0 + h - .02
    w, d = 1.22, .60; box(r, (0, 0, z + .12), (w, d, .14), c, .02); e = empty(r, (0, 0, z + .24)); vs = [(math.cos(a) * .40, math.sin(a) * .44) for a in np.linspace(-.25, pi + .25, 20)]; poly(e, vs, 1.30, c2, .03, (0, 0, 0), (pi/2, 0, pi/2)); [poly(e, [(x * .86, y * .86) for x, y in vs], .06, g, .02, (k * .68, 0, 0), (pi/2, 0, pi/2)) for k in (-1, 1)]
    for i in range(7): lathe(r, [(.05, 0), (.03, .03), (.065, .10), (.05, .16), (.02, .19), (.03, .22), (.0, .33)], g, ((i - 3) * .185, 0, z + .66), 18)
    for x, h in ((-2.25, 2.1), (2.3, 1.7)): curve(r, [(x, -.5, 0), (x + .05, -.5, h * .5), (x - .06, -.5, h)], .05, stone("#7a5a38")); [curve(r, [(x - .06, -.5, h), (x - .06 + .3 * math.cos(t), -.5 + .3 * math.sin(t), h + .16), (x - .06 + .62 * math.cos(t), -.5 + .62 * math.sin(t), h - .18)], .05, stone("#5f8a3a"), taper=lambda u: 1.2 - u) for t in [i * 2 * pi / 9 for i in range(9)]]
    return r
def coinpot(p=None):
    """a copper pot running over with gold coins"""
    r = empty(p); cu = metal("#c8703a", .26, .3); pr = curved([(0, 0), (.52, .0), (.80, .16), (1.02, .55), (1.0, .95), (.78, 1.28), (.62, 1.40), (.60, 1.50), (.74, 1.62)]); lathe(r, pr + [(.80, 1.64), (.78, 1.60)], cu); ring(r, (0, 0, 1.63), .77, .035, cu, (0, 0, 0)); [ring(r, (0, 0, z), R, .022, metal("#8f4a24", .35), (0, 0, 0)) for z, R in ((.55, 1.03), (1.30, .765))]; heap(r, .76, .62, 230, 5, (0, 0, 1.52)); heap(r, 1.0, .42, 230, 8, (1.15, -.55, 0)); heap(r, .8, .30, 150, 9, (-1.2, -.60, 0)); q = random.Random(4); ms = coin_mesh(metal(GOLD, .2))
    for i in range(70): a = q.uniform(-pi, 0); d = q.uniform(1.0, 2.1); o = link(bpy.data.objects.new("c", ms), r); o.location = (math.cos(a) * d * 1.05, math.sin(a) * d * .75, .03); o.rotation_euler = (q.gauss(0, .12), q.gauss(0, .12), 0)
    for i in range(9): o = link(bpy.data.objects.new("c", ms), r); t = i / 8; o.location = (.70 + .18 * t + .05 * q.random(), -.45 - .10 * t, 1.62 - 1.2 * t); o.rotation_euler = (q.random() * 3, q.random() * 3, 0)
    return r
def oldcoin(p=None):
    """an old gold coin with a made-up sun on one side and a boat on the other"""
    r = empty(p); a, b = metal(GOLD, .22, .22), metal("#c07a1c", .36, .2); e = empty(r); e.rotation_euler = (pi/2, 0, 0); o = lathe(e, [(0, -.06), (.84, -.06), (.87, -.09), (.97, -.085), (1.0, -.05), (1.0, .05), (.97, .085), (.87, .09), (.84, .06), (0, .06)], a, seg=160)
    for v in o.data.vertices: t = math.atan2(v.co.y, v.co.x); R = math.hypot(v.co.x, v.co.y); k = 1 + (.018 * math.sin(3 * t + 1) + .012 * math.sin(7 * t)) * (R > .8); v.co.x *= k; v.co.y *= k
    lathe(r, [(0, .06), (.12, .05), (.22, .02), (.26, 0)], b, (0, -.055, 0), 40, (pi/2, 0, 0)); [poly(r, [(-.05, .32), (.05, .32), (0, .60)], .03, b, .012, (0, -.066, 0), (pi/2, t, 0)) for t in np.linspace(0, 2 * pi, 17)[:-1]]
    poly(r, [(-.5, -.10), (.5, -.10), (.34, -.34), (-.34, -.34)], .03, b, .015, (0, .066, 0), (pi/2, 0, pi)); poly(r, [(.02, -.04), (.02, .5), (.42, -.04)], .03, b, .012, (0, .066, 0), (pi/2, 0, pi)); poly(r, [(-.05, -.04), (-.05, .40), (-.36, -.04)], .03, b, .012, (0, .066, 0), (pi/2, 0, pi)); [ball(r, (math.cos(t) * .76, k * .062, math.sin(t) * .76), .022, a) for k in (1, -1) for t in np.linspace(0, 2 * pi, 49)[:-1]]; return r
def gem(p, loc, s, m, sz=(1, 1, 1), rot=(0, 0, 0)):
    """a cut stone facing the camera"""
    n = 10; vs = [(0, -.42, 0)] + [(math.cos(t) * .55, -.42, math.sin(t) * .55) for t in np.linspace(0, 2 * pi, n + 1)[:-1]] + [(math.cos(t + pi/n), -.12, math.sin(t + pi/n)) for t in np.linspace(0, 2 * pi, n + 1)[:-1]] + [(0, .3, 0)]; fs = [(0, 1 + (i + 1) % n, 1 + i) for i in range(n)] + [(1 + i, 1 + (i + 1) % n, 1 + n + i) for i in range(n)] + [(1 + (i + 1) % n, 1 + n + (i + 1) % n, 1 + n + i) for i in range(n)] + [(1 + n + i, 1 + n + (i + 1) % n, 1 + 2 * n) for i in range(n)]; o = mesh(p, vs, fs, m, False); o.location = loc; o.scale = tuple(s * k for k in sz); o.rotation_euler = rot; return o
def necklace(p=None):
    """a layered gold necklace with green and red stones"""
    r = empty(p); g, g2 = metal("#ffc04a", .14), metal("#e39a24", .24); em, ru = gloss("#02704a", .04), gloss("#a80a22", .04); U = lambda w, h, t: (w * math.sin(t), 0, 1.15 - (h) * (1 - abs(t / 2.2) ** 2.3) * 1.0 if 0 else 1.2 - h * (.5 + .5 * math.cos(t)) ** .8)
    for L, (w, h, n, big) in enumerate(((.80, 1.25, 46, .062), (1.02, 1.85, 58, .070), (1.24, 2.55, 74, .080))):
        for i in range(n):
            t = mix(-2.5, 2.5, i / (n - 1)); q = Vector(U(w, h, t)); q.y = -.05 * L; ball(r, q, big, g if i % 4 else g2)
            if i % 4 == 2 and abs(t) < 1.9: d = (q - Vector((0, q.y, .7))).normalized(); a = math.atan2(d.x, -d.z); c = q + d * (.155 + .02 * L); lathe(r, [(0, .05), (.09, .045), (.115, .02), (.12, 0)], g, tuple(c + Vector((0, .02, 0))), 24, (pi/2, 0, 0), sx=1); gem(r, tuple(c + Vector((0, -.03, 0))), .078, em if (i // 4 + L) % 2 else ru); ball(r, tuple(c + d * .15), .032, g)
    z = 1.2 - 2.55 - .52; lathe(r, [(0, .08), (.30, .075), (.38, .05), (.42, 0)], g, (0, -.08, z), 64, (pi/2, 0, 0)); gem(r, (0, -.20, z), .24, em, (1, .8, 1.15)); [gem(r, (math.cos(t) * .335, -.17, z + math.sin(t) * .335), .05, ru) for t in np.linspace(0, 2 * pi, 13)[:-1]]
    for x in (-.24, 0, .24): curve(r, [(x, -.10, z - .34), (x, -.10, z - .48), (x, -.10, z - .60)], .012, g); lathe(r, [(0, 0), (.05, .03), (.075, .10), (.05, .18), (.015, .24), (0, .25)], em if x == 0 else ru, (x, -.10, z - .82), 20)
    return r
PER = 1.30
def chain(p=None):
    """an endless hanging gold chain; two links repeat every PER"""
    r = empty(p); g = metal("#ffbe46", .13, .04)
    for i in range(-7, 8):
        a, b = .21, .24; pts = [(math.cos(t) * a, 0, math.sin(t) * a + (b if math.sin(t) > 0 else -b)) for t in np.linspace(0, 2 * pi, 25)[:-1]]; o = curve(r, pts, .078, g, True); o.location = (0, 0, i * PER / 2); o.rotation_euler = (0, 0, rad(24) if i % 2 == 0 else rad(-66))
    def move(u): c = bpy.context.scene.camera; c.data.type = "ORTHO"; c.data.ortho_scale = PER * 3; c.location = (0, -12, 0); c.rotation_euler = (pi/2, 0, 0)
    return r, move
def gavel(p=None):
    r = empty(p); w, g = wood("#7a3a1c", "#3a180a", .2, (9, 1, 1)), metal(BRASS, .16); lathe(r, [(0, -.62), (.30, -.62), (.36, -.58), (.36, -.46), (.31, -.42), (.33, -.2), (.34, 0), (.33, .2), (.31, .42), (.36, .46), (.36, .58), (.30, .62), (0, .62)], w); ring(r, (0, 0, 0), .345, .035, g, (0, 0, 0)); h = empty(r); h.rotation_euler = (0, pi/2, 0); lathe(h, [(.075, .25), (.07, .6), (.085, 1.2), (.10, 1.8), (.12, 2.2), (.10, 2.42), (0, 2.46)], wood("#7a3a1c", "#3a180a", .2)); ring(h, (0, 0, .40), .085, .02, g, (0, 0, 0)); return r
def block(p=None): r = empty(p); w = wood("#7a3a1c", "#3a180a", .2, (9, 1, 1)); lathe(r, [(0, 0), (1.0, 0), (1.05, .05), (1.02, .12), (.88, .16), (.86, .30), (.80, .36), (0, .37)], w); ring(r, (0, 0, .22), .885, .022, metal(BRASS, .16), (0, 0, 0)); return r
def cobra(p=None):
    """a bronze cobra on its coils"""
    r = empty(p); b = metal("#a8742e", .30, .5); b2 = metal("#6e4a1e", .4, .4); lathe(r, [(0, -.16), (1.25, -.16), (1.30, -.10), (1.26, -.02), (1.1, 0), (0, 0)], b2); pts = []
    for i in range(64): a = i / 63 * 2 * pi * 2.9 - .6; q = i / 63; R = mix(.98, .42, q ** 1.1); pts.append((math.cos(a) * R, math.sin(a) * R * .82, .16 + q * .62))
    x, y, z = pts[-1]; pts += [(x * .7, y - .02, z + .16), (.10, .22, 1.10), (0, .26, 1.42), (0, .20, 1.78), (0, .08, 2.12), (0, -.05, 2.40), (0, -.18, 2.58)]; n = len(pts); curve(r, pts, .19, b, taper=lambda u: min(1, .15 + u * 5) * (1 if u < .86 else mix(1, .62, (u - .86) / .14)))
    vs, fs = [], []; A, B = 48, 24                # the spread hood: a curved shield behind the head
    for i in range(B + 1):
        v = i / B; zz = mix(1.42, 2.72, v); w = .60 * math.sin(pi * min(1, v * 1.02) ** .78) ** .75 + .10
        for j in range(A + 1): u = j / A * 2 - 1; vs.append((u * w, .24 - .42 * v ** 1.6 + .16 * u * u * -1 + .03 * math.cos(u * 26) * (1 - abs(u)), zz))
    fs = [(i * (A + 1) + j, i * (A + 1) + j + 1, (i + 1) * (A + 1) + j + 1, (i + 1) * (A + 1) + j) for i in range(B) for j in range(A)]; o = mesh(r, vs, fs, b); q = o.modifiers.new("s", "SOLIDIFY"); q.thickness = .07; q.offset = 0
    for i in range(9): zz = 1.62 + i * .105; w = .17 + .04 * math.sin(i / 8 * pi); v = (zz - 1.42) / 1.3; curve(r, [(-w, .22 - .42 * v ** 1.6 - .05, zz), (0, .18 - .42 * v ** 1.6 - .07, zz - .03), (w, .22 - .42 * v ** 1.6 - .05, zz)], .022, b2)
    ball(r, (0, -.30, 2.70), (.20, .30, .145), b); ball(r, (0, -.50, 2.66), (.14, .16, .10), b); ru = mat("#ff3a1c", .2, glow=2.2); [ball(r, (k * .135, -.44, 2.765), .036, ru) for k in (-1, 1)]; [curve(r, [(0, -.62, 2.63), (k * .02, -.76, 2.62), (k * .07, -.86, 2.60)], .012, gloss("#8a1020", .3)) for k in (-1, 1)]; return r
def oillamp(p=None):
    """a tall brass lamp with five small flames"""
    r = empty(p); g = metal("#eab04a", .16); lathe(r, [(0, 0), (.72, 0), (.76, .05), (.68, .11), (.44, .17), (.24, .26), (.12, .40), (.09, .58), (.15, .66), (.15, .72), (.08, .80), (.065, 1.15), (.12, 1.22), (.12, 1.28), (.065, 1.36), (.06, 1.70), (.13, 1.80), (.30, 1.86), (.56, 1.95), (.66, 2.04), (.62, 2.05), (.40, 1.98), (.12, 1.95), (.07, 2.02), (.06, 2.30), (.12, 2.36), (.12, 2.42), (.05, 2.50), (.09, 2.60), (.06, 2.72), (0, 2.90)], g); f = mat("#ffb23e", .5, glow=9); fc = mat("#fff0b8", .5, glow=16)
    for i in range(5): a = rad(-90 + (i - 2) * 48); x, y = math.cos(a) * .60, math.sin(a) * .60; lathe(r, [(0, 0), (.035, .03), (.055, .09), (.04, .17), (.015, .25), (0, .30)], f, (x, y, 2.05), 16); lathe(r, [(0, 0), (.02, .02), (.028, .06), (0, .14)], fc, (x * 1.06, y * 1.06, 2.07), 12)
    lathe(r, [(0, 0), (.50, .02), (.58, .06), (0, .065)], gloss("#6a4410", .1), (0, 0, 1.94)); return r
def ledger(p=None):
    """an open account book, facing us, with blank pages"""
    r = empty(p); c, pg, g = cloth("#6e1220", .3, .7, .2), stone("#efe0bd", .8), metal(BRASS, .2); box(r, (0, .14, 0), (4.30, .10, 2.95), c, .05); [box(r, (k * 2.02, .08, z), (.34, .12, .34), g, .03) for k in (-1, 1) for z in (-1.33, 1.33)]
    for k in (-1, 1):
        for i in range(5):
            n = 24; vs = []; w = 2.02 - i * .012
            for a in range(n + 1): u = a / n; x = u * w; y = .05 - .05 * i - .20 * math.sin(pi * min(1, u * 1.0)) ** .8 * (1 - .55 * u) * (.35 + .13 * i); vs += [(k * x, y, -1.36 + .004 * i), (k * x, y, 1.36 - .004 * i)]
            mesh(r, vs, [(2 * a, 2 * a + 2, 2 * a + 3, 2 * a + 1) for a in range(n)], pg)
    curve(r, [(.12, -.30, 1.42), (.10, -.34, .4), (.14, -.33, -.8), (.10, -.30, -1.75)], .035, cloth("#c9a15a", .2)); return r
def crown(p=None):
    r = empty(p); g, v = metal("#ffc04a", .14), cloth("#7b1024", .4); ru, em = gloss("#a80a22", .04), gloss("#02704a", .04); lathe(r, [(.94, 0), (1.0, .0), (1.03, .05), (1.0, .10), (1.0, .42), (1.03, .47), (1.0, .52), (.94, .52), (.94, 0)], g); lathe(r, [(.92, .3), (.98, .7), (.90, 1.15), (.55, 1.48), (.2, 1.56), (0, 1.54)], v)
    for i in range(16):
        a = i / 16 * 2 * pi - pi/2; e = empty(r, (0, 0, 0)); e.rotation_euler = (0, 0, a + pi/2)
        if i % 2 == 0: gem(e, (0, -1.03, .26), .13, ru if i % 4 else em, (1, .7, 1)); poly(e, [(-.16, 0), (.16, 0), (.20, .22), (.08, .30), (0, .58), (-.08, .30), (-.20, .22)], .06, g, .02, (0, -.99, .50), (pi/2, 0, 0)); gem(e, (0, -1.05, .72), .07, em if i % 4 else ru, (1, .7, 1)); ball(e, (0, -.99, 1.12), .055, g)
        else: [ball(e, (0, -1.02, z), .05, stone("#f4ead8", .3)) for z in (.18, .34)]; ball(e, (0, -.99, .60), .07, g)
    for i in range(4): a = i * pi / 4; curve(r, [(math.cos(a), math.sin(a), .5), (math.cos(a) * 1.05, math.sin(a) * 1.05, 1.1), (math.cos(a) * .6, math.sin(a) * .6, 1.66), (0, 0, 1.62), (-math.cos(a) * .6, -math.sin(a) * .6, 1.66), (-math.cos(a) * 1.05, -math.sin(a) * 1.05, 1.1), (-math.cos(a), -math.sin(a), .5)], .05, g)
    ball(r, (0, 0, 1.78), .15, g); lathe(r, [(0, 0), (.05, .05), (.09, .16), (.05, .28), (0, .34)], g, (0, 0, 1.90), 20); return r
def rooms(p=None):
    """the two rooms, cut open: a lit outer one, a shut iron door, a dark inner one"""
    r = empty(p); s, s2, fe, st = rock("#c9b08a", "#94795a"), rock("#a88e6c", "#6d573f", 4.), iron(), iron("#6a5d52", "#5a3a24", .4, .25); box(r, (0, 0, -.12), (5.4, 2.4, .24), s2, .03); box(r, (0, 1.1, 1.15), (5.4, .2, 2.3), s, .02); box(r, (0, 0, 2.38), (5.5, 2.45, .2), s2, .03); box(r, (2.6, 0, 1.15), (.2, 2.4, 2.3), s, .02); box(r, (-2.6, .75, 1.15), (.2, .9, 2.3), s, .02); [box(r, (x, y, 1.15), (.24, w, 2.3), s, .02) for x, y, w in ((.05, .85, .5), (.05, -.85, .5))]; box(r, (.05, 0, 2.05), (.24, 1.3, .5), s, .02)
    e = empty(r, (-.10, 0, 0)); e.rotation_euler = (0, 0, rad(-90)); box(e, (0, 0, .92), (1.25, .08, 1.80), fe, .012); [box(e, (0, -.05, z), (1.24, .03, .13), st, .01) for z in (.22, .92, 1.62)]; [ball(e, (x, -.075, z), .028, st) for x in np.linspace(-.42, .42, 5) for z in (.22, .92, 1.62)]; q = padlock(e); q.scale = (.17,) * 3; q.location = (.30, -.10, .86)
    q = oillamp(r); q.scale = (.44,) * 3; q.location = (-1.65, -.25, 0); l = bpy.data.lights.new("p", "POINT"); l.energy = 90; l.color = (1, .7, .35); l.shadow_soft_size = .15; o = link(bpy.data.objects.new("p", l), r); o.location = (-1.55, -.55, 1.25); [box(r, (-2.1 + i * .16, .75, .12 + i * .0), (.42, .3, .22), wood("#6d3518", "#34160a", .4), .02) for i in (0, 4)]; return r

if __name__ == "__main__":
    main(dict(
        door=J((0, -11, 2.0), (0, 0, 2.05), 5.6, vaultdoor, 20, res=1000), doordark=J((0, -11, 2.0), (0, 0, 2.05), 5.6, lambda: vaultdoor(None, False), 20, res=1000), padlock=J((-1.6, -8, 1.6), (0, 0, .42), 2.7, still(padlock), res=860), tower=J((-2.2, -9, 3.0), (0, 0, 2.75), 6.9, still(tower), res=1300), coinpot=J((-.6, -8, 3.2), (0, 0, .95), 5.0, still(coinpot), res=1200),
        oldcoin=J((0, -9, .5), (0, 0, 0), 2.4, _spin(oldcoin, 0, 180), 24, res=640), necklace=J((0, -9, 0), (0, 0, -.62), 4.4, still(necklace), res=1200), chain=J((0, -9, 0), (0, 0, 0), 3.9, chain, 2, res=1200), gavel=J((0, -8, 1.2), (.95, 0, 0), 3.6, still(gavel), res=900), block=J((0, -8, 2.0), (0, 0, .15), 2.5, still(block), res=700),
        cobra=J((-1.1, -8, 2.0), (0, 0, 1.36), 3.7, still(cobra), res=1100), oillamp=J((0, -8, 2.6), (0, 0, 1.42), 3.4, still(oillamp), res=1000), ledger=J((0, -9, 1.0), (0, 0, 0), 4.9, still(ledger), res=1200), crown=J((-.8, -8, 2.6), (0, 0, 1.05), 3.1, still(crown), res=900), lens=J((0, -9, .5), (.65, 0, -.72), 4.3, still(N9.lens), res=900), rooms=J((-4.6, -8, 3.0), (0, 0, 1.05), 6.4, still(rooms), res=1300)), ("oldcoin", "door", "doordark"))
