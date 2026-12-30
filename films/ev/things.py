"""Cars, a petrol pump and a home charger for the EV short, built from code. No real car or brand.
blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, math, pathlib, random, importlib.util
import numpy as np, bpy, bmesh
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(1, str(ROOT / "gold"))
def load(n, f): s = importlib.util.spec_from_file_location(n, ROOT / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
U = load("thingsU", "upi-long/things.py")
from models import *
from models import _new, words
from mathutils import Vector
E = U.E; rr, mesh, glow, UP, BRASS, STEEL, can = E.rr, E.mesh, E.glow, E.UP, E.BRASS, E.STEEL, E.can
WX, WR = 1.27, .355                                   # where the wheels are, and how big
def arch(x, R=.445):
    """the lower edge of the body, with room for the wheels"""
    b = .27 + .06 * max(0, abs(x) - 1.7) / .3
    for w in (-WX, WX):
        d = abs(x - w)
        if d < R: b = max(b, WR + math.sqrt(R * R - d * d) - .02)
    return b
def top(x):
    P_ = [(-2.02, .84), (-1.96, .98), (-1.7, 1.055), (-1.0, 1.06), (0, 1.045), (.80, 1.03), (1.05, 1.01), (1.55, .955), (1.85, .88), (1.98, .78), (2.04, .68)]
    return float(np.interp(x, [p[0] for p in P_], [p[1] for p in P_]))
def half(x): a = max(0, abs(x) - 1.25) / .78; return .90 * (1 - .20 * a ** 2.6)
def shell(p, m, dark):
    """the painted body: cross-sections joined along the length"""
    xs = sorted({*np.linspace(-2.02, 2.04, 72).round(4), *[round(s * WX + .445 * math.cos(a), 4) for s in (-1, 1) for a in np.linspace(0, math.pi, 25)]}); vs, fs, n = [], [], 0
    for x in xs:
        b, t, h = arch(x), top(x), half(x); r = .10; S_ = [(0, b + .02), (h * .80, b + .01), (h * .975, b)]
        for z in np.linspace(b + .03, max(b + .04, t - r), 9): S_.append((h * (1 - .085 * abs((z - .70) / .42) ** 2.2) + (.012 if .80 < z < .86 else 0), z))
        w = S_[-1][0]; S_ += [(w - r * (1 - math.cos(a)) * 1.25, t - r + r * math.sin(a)) for a in np.linspace(.35, math.pi / 2, 5)]; S_ += [(w * .55, t + .022), (0, t + .032)]
        n = len(S_); vs += [(x, -y, z) for y, z in S_] + [(x, y, z) for y, z in reversed(S_[1:-1])]
    k = 2 * n - 2
    for i in range(len(xs) - 1): fs += [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for j in range(k)]
    fs += [tuple(range(k))[::-1], tuple((len(xs) - 1) * k + j for j in range(k))]; o = mesh(p, vs, fs, m, True); return o
def cabin(p, m, glass):
    """windows and roof in one piece; the faces choose their own material"""
    nz, na = 22, 150; vs, fs, mi = [], [], []
    for j in range(nz + 1):
        t = j / nz; q = t ** .92; z = 1.02 + .58 * (1 - (1 - t) ** 1.25); xf, xr, h = mix(1.12, .20, q), mix(-1.93, -1.60, q ** 1.4), mix(.815, .655, q); e = 5.0
        if j == nz: xf, xr, h = xf - .10, xr + .08, h - .08; z += .012
        for i in range(na): a = 2 * math.pi * i / na; ca, sa = math.cos(a), math.sin(a); r = (abs(ca) ** e + abs(sa) ** e) ** (-1 / e); vs.append(((xf + xr) / 2 + (xf - xr) / 2 * ca * r, h * sa * r, z))
    for j in range(nz):
        for i in range(na):
            f = (j * na + i, j * na + (i + 1) % na, (j + 1) * na + (i + 1) % na, (j + 1) * na + i); c = [sum(vs[q][k] for q in f) / 4 for k in range(3)]; t = (j + .5) / nz; xf = mix(1.12, .20, t ** .92); side = abs(c[1]) > mix(.815, .655, t) * .86
            body = t > .83 or t < .05 or (side and (c[0] < -1.42 + .10 * t or abs(c[0] + .42) < .035 or c[0] > xf - .16)) or (not side and c[0] < 0 and t < .30); fs.append(f); mi.append(0 if body else 1)
    fs.append(tuple(nz * na + i for i in range(na))); mi.append(0); o = mesh(p, vs, fs, m, True); o.data.materials.append(glass); [setattr(q, "material_index", mi[i]) for i, q in enumerate(o.data.polygons)]; return o
def wheel(p, x, y, spin=0., ev=False):
    r = empty(p, (x, y, WR)); r.rotation_euler = (0, spin, 0); s = -1 if y < 0 else 1; rub, al, dk = cloth("#131316", .05, .9), metal("#d5dae2", .18, .02), gloss("#15171b", .35, .4)
    lathe(r, [(.215, -.115), (.31, -.125), (.345, -.10), (WR, -.05), (WR, .05), (.345, .10), (.31, .125), (.215, .115)], rub, seg=72, rot=UP); lathe(r, [(0, -.03), (.235, -.03), (.235, .03), (0, .03)], dk, seg=60, rot=UP); ring(r, (0, s * .098, 0), .222, .017, al, UP)
    for i in range(5):
        a = i * 2 * math.pi / 5
        if ev: q = poly(r, [(-.075, .035), (.075, .035), (.105, .215), (-.02, .215)], .030, al, .008, (0, s * .085, 0), UP)
        else: q = poly(r, [(-.030, .03), (.030, .03), (.042, .218), (-.042, .218)], .040, al, .010, (0, s * .085, 0), UP)
        q.rotation_euler = (pi / 2, a, 0) if False else q.rotation_euler; e = empty(r); q.parent = e; e.rotation_euler = (0, a, 0)
    can(r, (0, s * .105, 0), .046, .03, dk, .006, UP); return r
def suv(kind="ev", p=None, spin=0., lights=1.):
    """a compact SUV, 4 metres long; it looks towards +x"""
    ev = kind == "ev"; r = empty(p); paint = gloss("#0fa89a" if ev else "#e8662a", .13, 1.); glass, blk, trim, sil = gloss("#0a0f16", .05, 1.), gloss("#17191d", .45, .3), cloth("#1c1e22", .08, .8), metal("#cfd5dd", .2, .02); shell(r, paint, blk); cabin(r, paint, glass); [wheel(r, x, y, spin, ev) for x in (-WX, WX) for y in (-.80, .80)]
    box(r, (0, 0, .42), (3.2, 1.30, .30), blk, .02)                          # the dark underside
    for s in (-1, 1):
        for w in (-WX, WX): curve(r, [(w + .462 * math.cos(a), s * (half(w + .462 * math.cos(a)) * .985), WR + .462 * math.sin(a) - .015) for a in np.linspace(-.10, math.pi + .10, 25)], .030, trim)
        box(r, (0, s * .872, .305), (1.66, .06, .13), trim, .025); [box(r, (x, s * .893, .70), (.010, .02, .62), blk, .002) for x in (.72, -.42, -.98)]; [box(r, (x, s * .905, .90), (.20, .03, .034), sil if not ev else paint, .012) for x in (.28, -.74)]
        m = empty(r, (.80, s * .92, 1.10)); box(m, (0, s * .055, 0), (.12, .20, .13), paint, .04); box(m, (-.062, s * .055, 0), (.006, .16, .09), glass, .003); curve(r, [(.55, s * .60, 1.625), (.30, s * .61, 1.66), (-1.30, s * .60, 1.66), (-1.5, s * .59, 1.61)], .018, sil)
    hl, tl = glow("headlight", "#f4fbff", 14. * lights), glow("taillight", "#ff2a1a", 5. * lights)
    if ev:
        curve(r, [(1.93, y, .795 - .03 * abs(y)) for y in np.linspace(-.70, .70, 21)] if False else [(2.035 - .15 * abs(y / .74) ** 2.4, y, .765) for y in np.linspace(-.74, .74, 25)], .017, hl); [box(r, (1.90, s * .66, .665), (.10, .20, .075), hl, .02) for s in (-1, 1)]; box(r, (1.985, 0, .43), (.10, 1.10, .13), trim, .03); poly(r, rr(.62, .15, .03), .02, gloss("#eafff6", .3), .005, (2.055, 0, .57), (pi/2, 0, pi/2)); words(r, "EV", (2.072, 0, .57), .13, gloss("#0a6a4a", .3), (pi/2, 0, pi/2), .003)
        can(r, (1.27, -.862, .905), .001, .001, blk); poly(r, rr(.17, .17, .05), .02, blk, .006, (1.02, -.892, .88), UP); ring(r, (1.02, -.905, .88), .055, .010, glow("port", "#6affb8", 6. * lights), UP)
    else:
        poly(r, rr(1.12, .27, .07), .06, blk, .012, (2.0, 0, .655), (pi/2, 0, pi/2)); [box(r, (2.045, 0, .575 + i * .053), (.02, 1.02, .014), sil, .004) for i in range(4)]; [box(r, (1.885, s * .70, .775), (.13, .20, .085), hl, .025) for s in (-1, 1)]; box(r, (1.985, 0, .41), (.10, 1.10, .12), trim, .03); poly(r, rr(.62, .14, .03), .02, gloss("#fff6e2", .3), .005, (2.06, 0, .455), (pi/2, 0, pi/2)); words(r, "PETROL", (2.076, 0, .455), .11, gloss("#a8301a", .3), (pi/2, 0, pi/2), .003); can(r, (-2.0, -.55, .27), .05, .16, sil, .01, (0, pi/2, 0)); poly(r, rr(.20, .20, .05), .012, paint, .006, (-1.30, -.900, .97), UP)
    [box(r, (-1.955, s * .66, .86), (.07, .26, .10), tl, .02) for s in (-1, 1)]; box(r, (-1.99, 0, .42), (.10, 1.2, .16), trim, .03); return r
def pump(p=None):
    """a petrol pump with its nozzle"""
    r = empty(p); a, w, k, s = gloss("#d8361e", .16, .9), gloss("#fbf4e6", .2, .8), gloss("#1a1c22", .35, .4), metal(STEEL, .2); box(r, (0, 0, .10), (1.9, 1.15, .20), stone("#8a8478"), .03); box(r, (0, 0, 1.62), (1.45, .82, 2.9), a, .10); box(r, (0, -.03, 2.10), (1.22, .82, 1.45), w, .06); poly(r, rr(1.02, .52, .06), .03, k, .01, (0, -.45, 2.42), UP); words(r, "₹₹₹₹", (0, -.475, 2.42), .30, glow("lcdp", "#ffb040", 2.6), ex=.002, bev=0); words(r, "PETROL", (0, -.45, 1.78), .24, gloss("#a8301a", .3), ex=.008); box(r, (0, 0, 3.17), (1.60, .92, .26), a, .08)
    drop = [(0, .30), (.05, .19), (.13, .05), (.155, -.05), (.12, -.15), (0, -.20), (-.12, -.15), (-.155, -.05), (-.13, .05), (-.05, .19)]; poly(r, drop, .03, w, .008, (0, -.44, .98), UP); n = empty(r, (.86, -.12, 1.75)); n.rotation_euler = (0, rad(8), 0); box(n, (0, 0, .10), (.16, .20, .46), k, .05); curve(n, [(0, -.02, .30), (.06, -.10, .44), (.10, -.26, .46), (.10, -.42, .30)], .035, s); box(n, (.02, -.14, .06), (.05, .06, .26), a, .02); curve(r, [(.86, -.05, 1.62), (1.16, -.16, 1.10), (1.10, -.22, .52), (.86, -.10, .66), (.74, 0, 1.2), (.74, 0, 2.6)], .045, k); return r
def charger(p=None):
    """a home charger on a piece of wall"""
    r = empty(p); wl, b, k, g = stone("#e9dcc2", .85), gloss("#f4f8fa", .16, .9), gloss("#1a1f26", .35, .4), glow("cg", "#5affb0", 6.); box(r, (0, .20, 1.7), (2.9, .22, 3.4), wl, .03); poly(r, rr(1.20, 1.70, .30), .30, b, .06, (-.10, -.08, 2.15), UP); poly(r, rr(.92, .62, .12), .02, k, .008, (-.10, -.30, 2.50), UP); words(r, "GHAR", (-.10, -.322, 2.50), .26, glow("ct", "#7dffc0", 3.), ex=.002, bev=0); ring(r, (-.10, -.30, 1.82), .20, .026, g, UP); poly(r, [(.03, .15), (-.09, -.02), (-.01, -.02), (-.04, -.15), (.09, .03), (.01, .03)], .02, g, .003, (-.10, -.30, 1.82), UP)
    curve(r, [(-.10, -.16, 1.30), (-.12, -.30, .70), (.30, -.42, .34), (.86, -.40, .60), (.98, -.34, 1.30), (.94, -.30, 1.72)], .055, k); h = empty(r, (.94, -.30, 1.80)); h.rotation_euler = (0, rad(-6), 0); box(h, (0, 0, .16), (.18, .20, .46), k, .06); can(h, (0, 0, .47), .125, .20, b, .02); can(h, (0, 0, .585), .10, .04, k, .008); return r
def spanner(p=None):
    r = empty(p); r.rotation_euler = (0, rad(32), 0); s = metal("#d5dae2", .18, .02); poly(r, [(-.16, -1.0), (.16, -1.0), (.13, .85), (-.13, .85)], .13, s, .03, rot=UP)
    for z, a0 in ((1.12, pi/2), (-1.24, -pi/2)): pts = [(.40 * math.cos(a), .40 * math.sin(a)) for a in np.linspace(a0 + .55, a0 + 2 * pi - .55, 30)]; g_ = .17; pts += [(g_ * (1 if math.cos(a0 - .3 * 0 + .0) >= 0 else 1) * -1 if False else pts[-1][0], pts[-1][1]), (pts[-1][0] * .8, .02 * math.sin(a0)), (pts[0][0] * .8, .02 * math.sin(a0))]; poly(r, pts, .16, s, .03, (0, 0, z), UP)
    return r
def turned(k, a, spin=0.): return lambda: (setattr(suv(k, spin=spin), "rotation_euler", (0, 0, rad(a))), None)[::-1][1:] and (None, None)
def show(k, a):
    def b(): r = suv(k); r.rotation_euler = (0, 0, rad(a)); return r, None
    return b
def drive(k, a):
    def b():
        r = suv(k); r.rotation_euler = (0, 0, rad(a)); W_ = [q for q in r.children if q.type == "EMPTY" and abs(q.location.z - WR) < .001]
        def mv(u): [setattr(q, "rotation_euler", (0, rad(72) * u, 0)) for q in W_]
        return r, mv
    return b
if __name__ == "__main__":
    side = dict(cam=(0, -14, 1.9), at=(0, 0, .82), span=4.7)
    main(dict(ev=J((-1.2, -12, 3.2), (0, 0, .78), 4.5, show("ev", -148), res=1300), petrol=J((1.2, -12, 3.2), (0, 0, .78), 4.5, show("petrol", -32), res=1300), evside=dict(**side, build=drive("ev", 180), n=8, move=None, res=1200), petrolside=dict(**side, build=drive("petrol", 180), n=8, move=None, res=1200),
        pump=J((-2.4, -10, 3.2), (.10, 0, 1.62), 4.2, still(pump), res=1000), charger=J((-2.4, -10, 3.0), (.05, 0, 1.68), 4.2, still(charger), res=1000), spanner=J((-1.0, -9, 1.2), (0, 0, 0), 3.4, still(spanner), res=700)), (), ("evside", "petrolside"))
