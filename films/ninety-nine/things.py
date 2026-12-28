"""Objects for the ₹99 film, built from code and photographed in Blender on a clear background.
blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, math, pathlib
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(1, str(HERE.parent / "gold"))
import numpy as np, bpy, bmesh, models as M
from models import *
from models import _spin
from mathutils import Vector, noise
BRASS, STEEL = "#e6ae4c", "#d4d6d8"

def mesh(p, vs, fs, m, smooth_=True):
    me = bpy.data.meshes.new("m"); me.from_pydata([tuple(v) for v in vs], [], fs); me.materials.append(m); me.validate(); [setattr(f, "use_smooth", smooth_) for f in me.polygons]; return link(bpy.data.objects.new("m", me), p)
def brain(p=None, c="#ee8f86"):
    r = empty(p); k = ("brain", c)
    if k not in T._m:
        m, nt, b = M._new(k); b.inputs["Base Color"].default_value = lin(c); b.inputs["Roughness"].default_value = .32; b.inputs["Coat Weight"].default_value = .5; b.inputs["Coat Roughness"].default_value = .15; b.inputs["Subsurface Weight"].default_value = .25; b.inputs["Subsurface Radius"].default_value = (.12, .05, .04)
    def make():
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7, radius=1); o = bpy.context.object
        for v in o.data.vertices:
            q = v.co.normalized(); x, y, z = q; s = Vector((abs(x), y, z)) * 2.15 + Vector((3.1 if x > 0 else 7.7, 0, 0)); w = noise.noise_vector(s * .9) * .55; g = noise.noise(s * 1.15 + w) + .45 * noise.noise(s * 2.3 + w * 1.6); d = 1 - math.exp(-(g / .13) ** 2)
            R = 1 + .085 * d - .20 * math.exp(-(x / .055) ** 2) * (z > -.35); R -= .10 * math.exp(-((z + .16 + .34 * (y + .1)) / .07) ** 2) * min(1, abs(x) * 2.4) * (y < .45)      # the long side fold
            v.co = Vector((x * .80, y * 1.14, (z * .84 if z > 0 else z * .60))) * R; v.co.z += .06 * math.cos(y * 2)
    o = T._obj(T._keep("brain", lambda: (make(), None)[1]), r, (0, 0, 0), T._m[k]); [setattr(f, "use_smooth", True) for f in o.data.polygons]
    vs, fs = [], []; n, h = 90, 60
    for i in range(h + 1):
        a = i / h * pi
        for j in range(n): t = j / n * 2 * pi; R = 1 + .05 * abs(math.sin(a * 17)); vs.append((math.sin(a) * math.cos(t) * .56 * R, .74 + math.sin(a) * math.sin(t) * .40 * R, -.50 + math.cos(a) * .30 * R))
    fs = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(h) for j in range(n)]; mesh(r, vs, fs, T._m[k]); lathe(r, [(.02, -.62), (.15, -.60), (.17, -.3), (.24, .1), (0, .2)], T._m[k], (0, .34, -.55), rot=(rad(-14), 0, 0)); return r
def dress(p=None, c="#c21f3a"):
    r = empty(p); g = metal(BRASS, .16); f = cloth("#efe2c8", .3); m = cloth(c, .5, .75, .12); n, h = 240, 120; prof = [(0, 1.02), (.25, .95), (.8, .74), (1.3, .50), (1.62, .345), (1.72, .335), (1.95, .40), (2.2, .455), (2.38, .44), (2.50, .40)]; vs = []
    for i in range(h + 1):
        z = i / h * 2.5; R = float(np.interp(z, [q[0] for q in prof], [q[1] for q in prof])); a = .115 * smooth(clamp((1.55 - z) / 1.5))
        for j in range(n): t = j / n * 2 * pi; e = R * (1 + a * math.sin(15 * t + .7 * math.sin(3 * t)) + .4 * a * math.sin(7 * t + 1)); top = .10 * math.exp(-((math.sin(t) + 1) / .35) ** 2) * (i / h) ** 14; vs.append((e * math.cos(t), e * math.sin(t) * .74, z + .02 * math.sin(5 * t) * (1 - i / h) - top))
    o = mesh(r, vs, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(h) for j in range(n)], m); q = o.modifiers.new("s", "SOLIDIFY"); q.thickness = .02; q = o.modifiers.new("b", "SMOOTH"); q.iterations = 3
    lathe(r, [(0, 1.4), (.30, 1.6), (.30, 1.75), (.40, 2.2), (.41, 2.42), (.37, 2.62), (.24, 2.75), (.135, 2.84), (.12, 3.05), (0, 3.05)], f, sy=.74); lathe(r, [(.13, 3.04), (.14, 3.08), (.05, 3.13), (.03, 3.2), (.05, 3.24), (0, 3.29)], g)
    lathe(r, [(.350, 1.60), (.362, 1.66), (.355, 1.73)], gloss("#5e0c1c", .3), sy=.76)
    for k in (-1, 1): curve(r, [(k * .24, -.27, 2.40), (k * .25, -.24, 2.60), (k * .24, -.02, 2.73), (k * .25, .22, 2.6), (k * .24, .30, 2.45)], .028, m)
    can(r, (0, 0, .2), .03, 2.4, g, .004)
    for a in (90, 210, 330): curve(r, [(0, 0, -.55), (math.cos(rad(a)) * .3, math.sin(rad(a)) * .3, -.62), (math.cos(rad(a)) * .62, math.sin(rad(a)) * .62, -.95)], .032, g); ball(r, (math.cos(rad(a)) * .62, math.sin(rad(a)) * .62, -.95), .05, g)
    can(r, (0, 0, -.45), .03, .6, g, .004); return r
def rupee1(p=None):
    r = empty(p); a, b = metal(STEEL, .2, .05), metal("#8d9196", .32); e = empty(r); e.rotation_euler = (pi/2, 0, 0); lathe(e, [(0, -.06), (.85, -.06), (.87, -.085), (.98, -.085), (1.0, -.065), (1.0, .065), (.98, .085), (.87, .085), (.85, .06), (0, .06)], a, seg=160)
    for k in (1, -1):
        words(r, "₹1", (0, -k * .066, .02), 1.0, b, (pi/2, 0, 0 if k > 0 else pi), .03, .012)
        for i in range(48): t = i / 48 * 2 * pi; ball(r, (math.cos(t) * .78, -k * .062, math.sin(t) * .78), .018, a)
    return r
def pricetag(p=None, a="₹99", b="₹100", c="#e9d3a6"):
    r = empty(p); g, dk = metal(BRASS, .16), gloss("#a5142c", .3, .6); w, h, q = .82, 1.0, .34; hole = [(math.cos(t) * .10, .74 + math.sin(t) * .10) for t in [i / 32 * 2 * pi for i in range(32)]]
    poly(r, [(-w, -h), (w, -h), (w, h - q), (w - q, h), (-w + q, h), (-w, h - q)], .05, stone(c, .8), .02, rot=(pi/2, 0, 0), holes=(hole,))
    for k in (1, -1): ring(r, (0, -k * .045, .74), .115, .026, g); words(r, a if k > 0 else b, (0, -k * .05, -.18), .86 if k > 0 else .68, dk, (pi/2, 0, 0 if k > 0 else pi), .03, .012); [poly(r, [(-w + .1, z - .012), (w - .1, z - .012), (w - .1, z + .012), (-w + .1, z + .012)], .012, g, .003, (0, -k * .046, 0), (pi/2, 0, 0)) for z in (-.86, .47)]
    curve(r, [(-.01, .06, .74), (-.03, .0, .95), (-.06, 0, 1.5), (0, 0, 3.4)], .020, cloth("#c9a15a", .2)); curve(r, [(.01, -.06, .74), (.03, .0, .95), (.05, 0, 1.5), (0, 0, 3.4)], .020, cloth("#c9a15a", .2)); return r
def register(p=None):
    r = empty(p); g, g2, w = metal(BRASS, .2, .1), metal("#a8701f", .3), wood("#6d3518", "#34160a", .22, (9, 1, 1)); pl = lambda pts, d, m, x=0, bev=.02: poly(r, pts, d, m, bev, (x, 0, 0), (pi/2, 0, pi/2))
    box(r, (0, 0, .06), (2.5, 2.0, .12), w, .03); [box(r, (k * 1.17, 0, .36), (.12, 1.9, .5), w, .02) for k in (-1, 1)]; box(r, (0, .9, .36), (2.3, .1, .5), w, .02); box(r, (0, 0, .64), (2.5, 2.0, .08), w, .03)
    side = [(-.86, .68), (.86, .68), (.86, 1.9), (.5, 2.12), (.12, 2.02), (-.02, 1.72), (-.10, 1.45), (-.74, 1.0), (-.86, .88)]; pl(side, 2.1, g, bev=.05); [pl([(y * .93, .1 + z * .93) for y, z in side], .03, g2, k * 1.10, .012) for k in (-1, 1)]
    n = Vector((0, -.45, .64)).normalized(); face = math.atan2(.45, .64)
    for i in range(4):
        for j in range(8): u = .14 + i * .24; q = Vector((-.84 + j * .24, mix(-.74, -.10, u), mix(1.0, 1.45, u))); e = empty(r, tuple(q + n * .05)); e.rotation_euler = (face, 0, 0); can(e, (0, 0, .06), .022, .14, g2, .003); can(e, (0, 0, .15), .082, .035, gloss("#f4ead4" if (i + j) % 5 else "#a5142c", .25), .012); ring(e, (0, 0, .15), .085, .012, g, (0, 0, 0))
    for x in (-.7, 0, .7): lathe(r, [(.17, 0), (.16, .02), (.08, .05), (0, .06)], g2, (x, -.02, 1.78), 32, (rad(68), 0, 0))
    box(r, (0, .42, 2.34), (1.72, .30, .56), g, .06); box(r, (0, .28, 2.34), (1.48, .06, .38), gloss("#160d10", .1), .015); words(r, "₹99", (0, .235, 2.35), .36, mat("#ffd98a", .4, glow=1.6), (pi/2, 0, 0), .006, .002); lathe(r, [(.10, 0), (.06, .05), (.05, .12), (.09, .18), (.05, .25), (0, .28)], g, (0, .42, 2.62))
    can(r, (1.2, .25, 1.35), .05, .2, g2, .01, (0, pi/2, 0)); curve(r, [(1.28, .25, 1.35), (1.30, .05, 1.25), (1.30, -.18, 1.12)], .035, g); lathe(r, [(0, 0), (.06, .02), (.075, .15), (.05, .3), (0, .32)], w, (1.28, -.18, 1.12), 32, (0, pi/2, 0))
    d = empty(r); box(d, (0, -.97, .36), (2.2, .07, .46), w, .02); box(d, (0, -.05, .16), (2.16, 1.76, .04), w, .005); [box(d, (x, -.05, .27), (.04, 1.76, .24), w, .005) for x in (-1.06, -.35, .35, 1.06)]; box(d, (0, -.35, .27), (2.1, .04, .22), w, .005); ring(d, (0, -1.03, .34), .11, .025, g); can(d, (0, -1.01, .44), .05, .03, g, .006, (pi/2, 0, 0)); R = random.Random(4)
    for i, x in enumerate((-.7, 0, .7)): [can(d, (x + R.uniform(-.24, .24), R.uniform(-.86, -.44), .36 + .030 * (j // 6)), .10, .024, [metal(STEEL, .2), metal("#ffb834", .24), metal("#c97a3a", .28)][i], .006, (R.uniform(-.12, .12), R.uniform(-.12, .12), 0)) for j in range(30)]
    return r, lambda u: setattr(d, "location", (0, -.95 * u, 0))
def handbag(p=None, c="#0f4a3c"):
    r = empty(p); g = metal(BRASS, .12); k = ("leather", c)
    if k not in T._m: m, nt, b = M._new(k); b.inputs["Base Color"].default_value = lin(c); b.inputs["Roughness"].default_value = .32; b.inputs["Coat Weight"].default_value = .3; M._noise(nt, b, 60, .18, .008)
    m = T._m[k]; lathe(r, [(0, -.5), (1.4, -.5), (1.45, -.45), (1.45, -.32), (1.38, -.28), (1.36, -.1), (1.40, -.05), (1.40, 0), (0, 0)], stone("#f0e6d2", .35)); ring(r, (0, 0, -.19), 1.375, .03, g, (0, 0, 0)); front = [(-.98, .06), (.98, .06), (.80, 1.22), (-.80, 1.22)]
    poly(r, front, .50, m, .07, rot=(pi/2, 0, 0)); poly(r, [(-.87, .78), (.87, .78), (.84, 1.05), (.81, 1.27), (-.81, 1.27), (-.84, 1.05)], .58, m, .05, rot=(pi/2, 0, 0)); poly(r, [(-.34, .52), (.34, .52), (.42, .84), (-.42, .84)], .60, m, .04, rot=(pi/2, 0, 0))
    box(r, (0, -.36, .66), (.30, .05, .24), g, .03); can(r, (0, -.40, .66), .07, .05, g, .012, (pi/2, 0, 0))
    for x in (-1, 1): box(r, (x * .5, -.355, .95), (.07, .03, .34), m, .01); ring(r, (x * .5, -.33, 1.30), .085, .02, g); [ball(r, (x * .82, y, .03), .05, g) for y in (-.2, .2)]
    curve(r, [(-.5, -.30, 1.32), (-.50, -.24, 1.75), (-.28, -.18, 2.12), (.28, -.18, 2.12), (.50, -.24, 1.75), (.5, -.30, 1.32)], .05, m); [curve(r, [((-.8 + .72 * s) * (.99 - .0 * z), -.327 + 0 * z, z) for z in (.12, .4, .72)], .004, g) for s in ()]; return r
def tophat(p=None):
    r = empty(p); f = gloss("#141018", .28, .5); lathe(r, [(0, 1.32), (.70, 1.32), (.745, 1.27), (.70, .9), (.63, .45), (.61, .1), (.66, .035), (.98, .02), (1.06, .06), (1.10, .12), (1.07, .10), (.98, -.02), (.6, -.03), (0, -.03)], f, sy=1.05); lathe(r, [(.622, .09), (.632, .1), (.662, .40), (.650, .41)], gloss("#c21f3a", .3), sy=1.05)
    w = empty(r, (.98, -.72, .02)); w.rotation_euler = (rad(-14), rad(-34), 0); can(w, (0, 0, .78), .045, 1.25, gloss("#141018", .15), .006); [can(w, (0, 0, z), .048, .24, gloss("#fbf3e0", .2), .01) for z in (.10, 1.46)]; return r
def gauge(p=None):
    r = empty(p); g = metal(BRASS, .15); lathe(r, [(0, -.1), (1.12, -.1), (1.2, -.02), (1.2, .08), (1.12, .16), (1.02, .14), (.98, .06), (0, .06)], g, rot=(pi/2, 0, 0)); can(r, (0, -.065, 0), .99, .01, gloss("#fbf3e0", .4, .2), .002, (pi/2, 0, 0)); k = mat("#1b1418", .4)
    for i in range(48): u = i / 47; t = rad(mix(-125, 125, u)); a = mix(-125, 125, u); box(r, (math.sin(t) * .80, -.073, math.cos(t) * .80), (.082, .008, .16), mat(["#2f9e6e", "#f2b233", "#d3202f"][min(2, int(u * 3))], .5), .001, (0, t, 0))
    for i in range(11): t = rad(mix(-125, 125, i / 10)); box(r, (math.sin(t) * .64, -.075, math.cos(t) * .64), (.022, .01, .09), k, .002, (0, t, 0))
    words(r, "0", (-.44, -.075, -.36), .20, k, ex=.004, bev=.001); words(r, "ASAR", (0, -.075, -.62), .17, k, ex=.004, bev=.001); return r
def curved(D, n=8):
    """a smooth line through the points"""
    D = [D[0], *D, D[-1]]; q = []
    for i in range(1, len(D) - 2): q += [tuple(.5 * (2 * b + (c - a) * x + (2 * a - 5 * b + 4 * c - d) * x * x + (3 * b - a - 3 * c + d) * x ** 3) for a, b, c, d in zip(*D[i - 1:i + 3])) for x in [u / n for u in range(n)]]
    return q + [D[-1]]
def gullak(p=None):
    r = empty(p); c = stone("#b5562c", .7); w = stone("#f6e9cf", .7); pr = [(0, 0), (.46, 0), (.50, .04), (.62, .14), (.90, .48), (1.0, .85), (.95, 1.20), (.74, 1.50), (.46, 1.66), (.24, 1.72), (.15, 1.80), (.15, 1.86), (.20, 1.93), (.17, 2.03), (0, 2.08)]; pr = curved(pr); lathe(r, pr, c)
    Rz = lambda z: float(np.interp(z, [q[1] for q in pr[1:]], [q[0] for q in pr[1:]]))
    for z in (.56, 1.14): ring(r, (0, 0, z), Rz(z) + .004, .018, w, (0, 0, 0))
    for i in range(18): t = i / 18 * 2 * pi; ball(r, (math.cos(t) * (Rz(.85) + .005), math.sin(t) * (Rz(.85) + .005), .85), (.055, .055, .055) if i % 2 else (.03, .03, .10), w)
    e = empty(r, (0, -.60, 1.585)); e.rotation_euler = (rad(35), 0, 0); box(e, (0, 0, 0), (.60, .13, .06), stone("#8f3f1c", .7), .02); box(e, (0, 0, .012), (.50, .055, .06), mat("#120604", .9), .002); return r
def lens(p=None):
    r = empty(p); g = metal(BRASS, .14); lathe(r, [(.92, -.07), (1.0, -.09), (1.06, -.05), (1.06, .05), (1.0, .09), (.92, .07), (.90, 0), (.92, -.07)], g, rot=(pi/2, 0, 0)); e = empty(r); e.rotation_euler = (0, rad(140), 0); lathe(e, [(.07, 1.04), (.075, 1.2), (.11, 1.22), (.11, 1.30), (.08, 1.32), (.10, 1.5), (.13, 1.9), (.12, 2.25), (.06, 2.36), (0, 2.38)], wood("#5a2d16", "#2c1208", .18)); [ring(e, (0, 0, z), R, .015, g, (0, 0, 0)) for z, R in ((1.26, .112), (2.2, .122))]; return r

if __name__ == "__main__":
    main(dict(
        brain=J((-6.5, -5.6, 2.4), (0, .05, -.10), 3.0, _spin(brain, -14, 14), 24, res=860), dress=J((-.6, -9, 1.6), (0, 0, 1.12), 4.7, still(dress), res=1100), rupee=J((0, -9, .5), (0, 0, 0), 2.4, _spin(rupee1, 0, 180), 24, res=640),
        tag=J((0, -9, .3), (0, 0, .15), 2.9, _spin(pricetag, 0, 180), 24, res=860), register=J((-2.6, -8, 3.4), (.05, -.30, 1.12), 4.3, register, 16, lambda: 0, res=960), handbag=J((-1.6, -8, 1.7), (0, 0, .78), 3.7, still(handbag), res=1000), tophat=J((-1.2, -8, 2.2), (.1, 0, .62), 3.1, still(tophat), res=900),
        gauge=J((0, -9, 0), (0, 0, 0), 2.6, still(gauge), res=860), gullak=J((0, -8, 2.7), (0, 0, 1.0), 2.9, still(gullak), res=900), lens=J((0, -9, .5), (.65, 0, -.72), 4.3, still(lens), res=900)), ("rupee", "tag", "gauge"))
