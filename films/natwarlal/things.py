"""Objects for the Natwarlal film, built from code and photographed in Blender on a clear background.
The Taj Mahal is a simplified model. No real person is shown: he is only ever a hat, glasses and a moustache.
blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, math, pathlib, random, importlib.util
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(1, str(ROOT / "gold"))
_s = importlib.util.spec_from_file_location("thingsV", ROOT / "vault/things.py"); V = importlib.util.module_from_spec(_s); _s.loader.exec_module(V)
import numpy as np, bpy, bmesh, models as M
from models import *
from models import _spin, words
from mathutils import Vector
mesh, curved, rock, iron = V.mesh, V.curved, V.rock, V.iron
BRASS, GOLD = V.BRASS, V.GOLD

def arch(w, h, x=0., z=0., n=10):
    """outline of a pointed Mughal arch, w wide and h high, standing at z"""
    s = h - w * .62; L = [(-w/2, 0), (-w/2, s)] + [(-w/2 * math.cos(a) ** .8 if a < pi/2 else 0, s + w * .62 * (math.sin(a) ** 1.0) * (.86 + .14 * (a / (pi/2)) ** 3)) for a in np.linspace(.12, pi/2, n)]
    return [(x + a, z + b) for a, b in L + [(-a, b) for a, b in reversed(L[:-1])]]
def rect(w, h, x=0., z=0.): return [(x - w/2, z), (x + w/2, z), (x + w/2, z + h), (x - w/2, z + h)]
UP = (pi/2, 0, 0)
def onion(p, loc, s, m, g, tall=1.):
    """a dome with its gold spike"""
    r = empty(p, loc); r.scale = (s, s, s * tall); lathe(r, curved([(.80, 0), (.93, .22), (.985, .52), (.95, .86), (.79, 1.18), (.52, 1.46), (.24, 1.68), (.09, 1.82), (0, 1.90)]), m); lathe(r, [(.20, 1.66), (.26, 1.72), (.16, 1.80), (.06, 1.86), (.05, 1.96), (.10, 2.02), (.05, 2.09), (.035, 2.16), (.075, 2.22), (.03, 2.29), (.018, 2.45), (0, 2.62)], g); return r
def chhatri(p, loc, s, m, g, n=8):
    r = empty(p, loc); r.scale = (s,) * 3; lathe(r, [(0, 0), (.62, 0), (.62, .08), (0, .08)], m, seg=8); [can(r, (math.cos(a) * .48, math.sin(a) * .48, .42), .055, .72, m, .01) for a in np.linspace(0, 2 * pi, n + 1)[:-1]]; lathe(r, [(0, .76), (.56, .76), (.74, .74), (.74, .80), (.58, .90), (0, .90)], m, seg=8); lathe(r, [(0, .1), (.30, .1), (.30, .76), (0, .76)], stone("#8d8478"), seg=8); onion(r, (0, 0, .90), .52, m, g); return r
def taj(p=None):
    """a simplified Taj Mahal in white marble"""
    r = empty(p); m, m2, sh, ink, g = stone("#d3c9b8", .6), stone("#c4b79f", .6), stone("#8f8270", .75), stone("#4e4238", .75), metal(GOLD, .2); B, H, c = 1.62, 1.95, .46; z0 = .42
    box(r, (0, 0, .21), (7.2, 7.2, .42), m2, .02); box(r, (0, 0, .40), (7.3, 7.3, .06), m, .01); [poly(r, arch(.42, .26, x, .06), .02, sh, .004, (0, -3.60, 0), UP) for x in np.linspace(-3.2, 3.2, 13) if abs(x) > .5]; [box(r, (0, -3.72 - i * .09, .36 - i * .075), (1.1, .12, .06), m, .006) for i in range(5)]
    poly(r, [(-B, -B + c), (-B + c, -B), (B - c, -B), (B, -B + c), (B, B - c), (B - c, B), (-B + c, B), (-B, B - c)], H, m, .012, (0, 0, z0 + H/2)); poly(r, [(-B, -B + c), (-B + c, -B), (B - c, -B), (B, -B + c), (B, B - c), (B - c, B), (-B + c, B), (-B, B - c)], .07, m2, .03, (0, 0, z0 + H))
    def niche(e, x, z, w, h, d=.10): poly(e, rect(w * 1.42, h * 1.20, x, z - .03), d, m, .008, (0, -d/2, 0), UP, (arch(w, h, x, z),)); poly(e, arch(w, h, x, z), .01, sh, .002, (0, -.012, 0), UP); poly(e, arch(w * .52, h * .62, x, z), .012, ink, .002, (0, -.02, 0), UP)
    for q in (0, pi/2, -pi/2):                   # front and two sides
        e = empty(r, (math.sin(q) * B, -math.cos(q) * B, z0)); e.rotation_euler = (0, 0, q); w, h = 1.28, 2.34; poly(e, rect(w, h), .40, m, .012, (0, -.02, 0), UP, (arch(.80, 1.74, 0, .02),)); poly(e, arch(.80, 1.74, 0, .02), .01, sh, .002, (0, .0, 0), UP); poly(e, arch(.40, .92, 0, .02), .03, m2, .008, (0, -.02, 0), UP, (arch(.29, .74, 0, .03),)); poly(e, arch(.29, .74, 0, .03), .01, ink, .002, (0, -.02, 0), UP); poly(e, arch(.30, .40, 0, 1.04), .01, ink, .002, (0, -.012, 0), UP)
        poly(e, rect(w - .10, h - .10, 0, .04), .01, ink, .003, (0, -.232, 0), UP, (rect(w - .15, h - .15, 0, .065),)); poly(e, rect(w - .30, h - .34, 0, .10), .01, ink, .003, (0, -.232, 0), UP, (rect(w - .335, h - .375, 0, .117),)); box(e, (0, -.02, h + .03), (w + .06, .46, .07), m2, .012)
        for k in (-1, 1): can(e, (k * (w/2 + .01), -.22, h/2 + .12), .035, h + .24, m, .005); lathe(e, [(.05, 0), (.06, .04), (.03, .09), (.05, .15), (.015, .22), (0, .34)], m, (k * (w/2 + .01), -.22, h + .24), 16)
        for k in (-1, 1): niche(e, k * .89, .12, .32, .72); niche(e, k * .89, 1.06, .32, .72)
    for q in (pi/4, -pi/4): e = empty(r, (math.sin(q) * (B - c/2) * math.sqrt(2), -math.cos(q) * (B - c/2) * math.sqrt(2), z0)); e.rotation_euler = (0, 0, q); niche(e, 0, .12, .34, .72); niche(e, 0, 1.06, .34, .72)
    z = z0 + H; lathe(r, [(0, 0), (.90, 0), (.92, .05), (.86, .09), (.84, .66), (.90, .70), (.92, .76), (.84, .80), (0, .80)], m, (0, 0, z + .03)); [ring(r, (0, 0, z + y), .90, .018, m2, (0, 0, 0)) for y in (.18, .64)]; onion(r, (0, 0, z + .80), 1.08, m, g, 1.02); [chhatri(r, (k * 1.02, j * 1.02, z + .05), .62, m, g) for k in (-1, 1) for j in (-1, 1)]
    for k in (-1, 1):
        for j in (-1, 1):
            t = empty(r, (k * 3.22, j * 3.22, z0)); lathe(t, [(0, 0), (.34, 0), (.34, .14), (.27, .18), (.255, 1.18), (.38, 1.26), (.38, 1.33), (.24, 1.35), (.225, 2.28), (.34, 2.36), (.34, 2.43), (.21, 2.45), (.195, 3.32), (.31, 3.40), (.31, 3.47), (0, 3.48)], m, seg=40); chhatri(t, (0, 0, 3.46), .44, m, g)
    return r
def soldboard(p=None, s="SOLD", col="#c4101f"):
    """a painted wooden board on two posts"""
    r = empty(p); w, w2 = wood("#f0dfb8", "#d9c08c", .5, (9, 1, 1)), wood("#6d3a1c", "#34180a", .5); [box(r, (k * 1.15, .10, .55), (.16, .14, 2.6), w2, .02) for k in (-1, 1)]; [box(r, (0, 0, 1.30 + i * .36), (3.0, .10, .345), w, .015) for i in (-1, 0, 1)]; [box(r, (0, -.03, 1.30 + k * .60), (3.12, .12, .09), w2, .015) for k in (-1, 1)]; [box(r, (k * 1.53, -.03, 1.30), (.09, .12, 1.28), w2, .015) for k in (-1, 1)]; words(r, s, (0, -.062, 1.30), .98, gloss(col, .35, .3), ex=.014, bev=.004); [lathe(r, [(0, .03), (.03, .025), (.045, 0)], iron(), (k * 1.15, -.055, 1.30 + j * .36), 14, UP) for k in (-1, 1) for j in (-1, 1)]; return r
def specs(p=None):
    """round glasses over a curled moustache: a disguise with nobody in it"""
    r = empty(p); g, k = metal("#e6ae4c", .14), cloth("#120c0e", .5, .6, .5); [ring(r, (x * .50, 0, .42), .36, .030, g) for x in (-1, 1)]; gl = mat("#cfe6ee", .02, 1.)
    for x in (-1, 1): curve(r, [(x * .85, 0, .47), (x * 1.0, .02, .50), (x * 1.05, .30, .50), (x * 1.0, .9, .44)], .022, g); lathe(r, [(0, 0), (.34, 0)], gloss("#1a2a34", .03), (x * .50, .01, .42), 48, UP)
    curve(r, [(-.15, 0, .46), (-.07, -.03, .54), (.07, -.03, .54), (.15, 0, .46)], .024, g)
    for x in (-1, 1):
        for i in range(5): d = (i - 2) * .035; curve(r, [(x * .02, -.10, -.34 + d), (x * .24, -.16, -.30 + d * 1.2), (x * .52, -.13, -.48 + d), (x * .80, -.08, -.46 + d * .6), (x * .98, -.05, -.26 + d * .25), (x * .93, -.05, -.10), (x * .82, -.05, -.12)], .085, k, taper=lambda u: (.72 + .5 * math.sin(pi * min(1, u * 1.7))) * (1 - u ** 2.2) + .10)
    return r
def peaked(p=None, c="#b08b56", band="#4a2c18", vis="#160e0c"):
    """a uniform cap with a shiny peak and a plain star badge (made up)"""
    r = empty(p); f, b, v, g = cloth(c, .35, .9, .2), cloth(band, .2), gloss(vis, .08), metal(GOLD, .16); lathe(r, [(.60, 0), (.62, .02), (.62, .26), (.60, .28)], b, sy=1.12); o = lathe(r, curved([(.61, .26), (.70, .36), (.86, .47), (.90, .53), (.84, .60), (.55, .63), (.2, .635), (0, .635)]), f, sy=1.10)
    for q in o.data.vertices: q.co.z += -q.co.y * .24 * (q.co.z > .3)
    vs, fs = [], []; A, B = 40, 8
    for i in range(A + 1):
        a = mix(-1.18, 1.18, i / A)
        for j in range(B + 1): d = j / B; R = 1 + d * .52 * math.cos(a * 1.25) ** .7; vs.append((math.sin(a) * .62 * R, -math.cos(a) * .69 * R, .06 - .24 * d ** 1.2 * math.cos(a) - .03 * abs(math.sin(a)) * d))
    fs = [(i * (B + 1) + j, (i + 1) * (B + 1) + j, (i + 1) * (B + 1) + j + 1, i * (B + 1) + j + 1) for i in range(A) for j in range(B)]; o = mesh(r, vs, fs, v); q = o.modifiers.new("s", "SOLIDIFY"); q.thickness = .035
    curve(r, [(math.sin(a) * .645, -math.cos(a) * .725, .09) for a in np.linspace(-1.25, 1.25, 15)], .028, g); e = empty(r, (0, -.735, .40)); e.rotation_euler = (rad(-14), 0, 0); lathe(e, [(0, .05), (.10, .04), (.14, .02), (.16, 0)], g, rot=UP); poly(e, [((.17 if i % 2 else .085) * math.sin(i * pi/5 + pi), (.17 if i % 2 else .085) * math.cos(i * pi/5 + pi)) for i in range(10)], .05, metal("#ffd877", .12), .01, (0, -.05, 0), UP); return r
def cup(p=None):
    """an upside-down copper tumbler for the find-the-coin trick"""
    r = empty(p); c = metal("#c8703a", .2, .22); lathe(r, [(.60, 0), (.64, .01), (.65, .06), (.61, .09), (.585, .40), (.55, .80), (.50, 1.12), (.47, 1.20), (.40, 1.235), (.34, 1.21), (0, 1.20)], c); [ring(r, (0, 0, z), R, .022, metal(BRASS, .16), (0, 0, 0)) for z, R in ((.22, .602), (.98, .525))]; return r
def goods(p=None):
    """a pile of shop goods: a crate, a radio, cloth rolls, a brass pot"""
    r = empty(p); w, w2, k, g = wood("#b8854a", "#8a5c2c", .55, (9, 1, 1)), wood("#8a5a2e", "#5a3416", .55), gloss("#7a2016", .16), metal(BRASS, .16); box(r, (0, 0, .62), (2.5, 1.5, 1.2), wood("#6b431f", "#3c220e", .6), .02); [box(r, (0, -.78, .20 + i * .28), (2.56, .07, .25), w, .015) for i in range(4)]; [box(r, (x, -.83, .62), (.20, .06, 1.24), w2, .015) for x in (-1.15, 0, 1.15)]; [box(r, (x, 0, 1.24), (.44, 1.58, .06), w, .012) for x in np.linspace(-1.0, 1.0, 5)]
    q = empty(r, (-.42, -.10, 1.28)); q.rotation_euler = (0, 0, rad(8)); box(q, (0, 0, .44), (1.38, .46, .86), k, .09); box(q, (-.26, -.24, .42), (.68, .03, .62), cloth("#d9b678", .2), .02); [box(q, (-.26, -.262, .18 + i * .096), (.66, .015, .022), g, .005) for i in range(6)]; can(q, (.38, -.25, .56), .20, .05, g, .015, UP); can(q, (.38, -.28, .56), .15, .04, gloss("#f4e6c4", .2), .01, UP); [can(q, (.26 + i * .24, -.26, .20), .07, .08, g, .015, UP) for i in range(2)]; curve(q, [(-.55, 0, .86), (-.5, 0, 1.06), (0, 0, 1.12), (.5, 0, 1.06), (.55, 0, .86)], .035, g)
    for i, c in enumerate(("#1d6a78", "#e08a1c", "#a3203a")): x, z = ((.62, 1.43), (.98, 1.43), (.80, 1.74))[i]; e = empty(r, (x, -.02, z)); e.rotation_euler = (pi/2, 0, 0); lathe(e, [(0, -.72), (.16, -.72), (.18, -.70), (.18, .70), (.16, .72), (0, .72)], cloth(c, .8)); [ring(e, (0, 0, .722), R, .010, cloth("#f1e2bf", .2), (0, 0, 0)) for R in (.05, .10, .145)]
    e = empty(r, (1.62, -.55, 0)); lathe(e, curved([(0, 0), (.20, 0), (.40, .18), (.42, .42), (.26, .62), (.17, .70), (.26, .82)]) + [(.24, .82)], g); return r
def casefile(p=None, c="#d9a45a", rib="#b01020"):
    """one fat police file tied with ribbon"""
    r = empty(p); f, pg, b = cloth(c, .1, .8, .2), stone("#f3e8cd", .8), cloth(rib, .3); box(r, (0, 0, .02), (2.6, 1.8, .04), f, .015); box(r, (0, .02, .34), (2.6, 1.8, .04), f, .015); R = random.Random(3); [box(r, (R.uniform(-.03, .03), R.uniform(-.03, .03), .055 + i * .0265), (2.46, 1.68, .022), pg, .003, (0, 0, R.uniform(-.015, .015))) for i in range(10)]; box(r, (0, .885, .18), (2.6, .04, .34), f, .012); box(r, (.55, 0, .18), (.09, 1.90, .40), b, .02); return r
def jail(p=None):
    """a stone doorway with a barred gate; move(u) swings it open"""
    r = empty(p); s, s2, st = rock("#8d8f92", "#5d6064"), rock("#74777b", "#4a4d51", 5.), metal("#6f757c", .32, .15)
    for k in (-1, 1): [box(r, (k * 1.52, 0, .28 + i * .56), (.72, .60, .54), s if (i + (k > 0)) % 2 else s2, .04) for i in range(6)]
    box(r, (0, 0, 3.62), (3.80, .64, .52), s2, .04); box(r, (0, -.05, -.08), (3.9, .9, .16), s2, .03); dk = mat("#0d0c10", .9); box(r, (0, 1.6, 1.7), (2.5, .05, 3.5), dk, .002); [box(r, (k * 1.18, .8, 1.7), (.05, 1.6, 3.5), dk, .002) for k in (-1, 1)]; box(r, (0, .8, 3.35), (2.4, 1.6, .05), dk, .002); box(r, (0, .8, 0), (2.4, 1.6, .05), rock("#4d4a48", "#2e2c2b"), .002)
    h = empty(r, (-1.14, -.14, 0)); L = empty(h, (1.14, 0, 0)); [box(L, (0, 0, z), (2.26, .13, .15), st, .02) for z in (.12, 1.68, 3.26)]; [box(L, (x, 0, 1.68), (.13, .13, 3.26), st, .02) for x in (-1.07, 1.07)]; [can(L, (x, 0, 1.68), .052, 3.1, st, .01) for x in np.linspace(-.80, .80, 6)]; lk = empty(L, (.98, -.12, 1.68)); box(lk, (0, 0, 0), (.42, .14, .50), iron(), .03); lathe(lk, [(0, .04), (.05, .035), (.07, 0)], metal(BRASS, .2), (0, -.07, .06), 20, UP); [can(h, (0, 0, z), .06, .30, iron(), .01) for z in (.55, 2.75)]
    def move(u): h.rotation_euler = (0, 0, rad(-118) * u)
    move(0); return r, move
def wheelchair(p=None):
    """an empty wheelchair"""
    r = empty(p); st, k, c = metal("#c9ced4", .16), gloss("#15131a", .3), cloth("#14324a", .4)
    for x in (-1, 1):
        e = empty(r, (x * .66, .18, .78)); e.rotation_euler = (0, 0, pi/2); ring(e, (0, 0, 0), .74, .050, k); ring(e, (0, 0, 0), .685, .022, st); ring(e, (0, -x * -.09, 0), .60, .018, st); can(e, (0, 0, 0), .075, .16, st, .02, UP); [curve(e, [(math.cos(a) * .06, .03 * (-1) ** i, math.sin(a) * .06), (math.cos(a + .12) * .69, 0, math.sin(a + .12) * .69)], .006, st) for i, a in enumerate(np.linspace(0, 2 * pi, 25)[:-1])]
        curve(r, [(x * .52, .52, .30), (x * .52, .52, .95), (x * .52, .54, 1.55), (x * .52, .60, 1.86), (x * .52, .84, 1.90)], .036, st); can(r, (x * .52, .92, 1.90), .055, .26, k, .02, UP); curve(r, [(x * .52, .50, 1.24), (x * .52, .10, 1.26), (x * .52, -.42, 1.26), (x * .52, -.56, 1.18), (x * .52, -.56, .80), (x * .50, -.66, .40), (x * .48, -.86, .22)], .034, st); box(r, (x * .52, -.06, 1.30), (.13, .72, .07), k, .03); curve(r, [(x * .52, .52, .80), (x * .52, -.10, .80), (x * .52, -.56, .80)], .032, st); curve(r, [(x * .52, .52, .36), (x * .52, -.1, .36), (x * .52, -.52, .36)], .028, st)
        e = empty(r, (x * .52, -.50, .17)); e.rotation_euler = (0, 0, pi/2); ring(e, (0, 0, 0), .13, .042, k); can(e, (0, 0, 0), .09, .05, st, .01, UP); can(r, (x * .52, -.50, .36), .03, .22, st, .005); box(r, (x * .26, -.92, .20), (.36, .26, .04), k, .015, (rad(16), 0, 0))
    box(r, (0, -.04, .84), (.98, 1.06, .10), c, .045); q = empty(r, (0, .53, 1.36)); box(q, (0, 0, 0), (.98, .07, .84), c, .03, (rad(-3), 0, 0)); [curve(r, [(-.5 * k, .5, .32), (0, .5, .55), (.5 * k, .5, .78)], .022, st) for k in (-1, 1)]; return r
def station(p=None):
    """an Indian-style yellow station board on a piece of platform"""
    r = empty(p); y, k, c, p2 = gloss("#ffc21a", .35, .3), gloss("#17120c", .4, .2), rock("#a29a8e", "#7d766b", 5.), gloss("#1c1a1e", .4); box(r, (0, .1, -.12), (4.6, 1.7, .26), c, .03); box(r, (0, -.60, .02), (4.6, .16, .02), y, .004); [can(r, (x, 0, 1.15), .085, 2.3, p2, .01) for x in (-1.45, 1.45)]; [lathe(r, [(.12, 0), (.14, .03), (.10, .10), (0, .16)], p2, (x, 0, 3.02), 20) for x in (-1.45, 1.45)]; [can(r, (x, 0, 2.6), .085, .9, p2, .01) for x in (-1.45, 1.45)]
    box(r, (0, -.10, 2.22), (4.1, .12, 1.36), k, .03); box(r, (0, -.14, 2.22), (3.98, .10, 1.24), y, .02); words(r, "NEW DELHI", (0, -.20, 2.22), .72, k, ex=.008, bev=.002); return r
def garland(p=None):
    """an empty gilt frame wearing a string of marigolds"""
    r = empty(p); g, g2 = metal("#e9b04a", .22, .2), metal("#b97e2a", .34, .2); w, h = 1.0, 1.28; poly(r, [(-w - .24, -h - .24), (w + .24, -h - .24), (w + .24, h + .24), (-w - .24, h + .24)], .14, g, .06, rot=UP, holes=([(-w, -h), (w, -h), (w, h), (-w, h)],)); poly(r, [(-w - .04, -h - .04), (w + .04, -h - .04), (w + .04, h + .04), (-w - .04, h + .04)], .10, g2, .03, (0, -.12, 0), UP, ([(-w + .05, -h + .05), (w - .05, -h + .05), (w - .05, h - .05), (-w + .05, h - .05)],)); box(r, (0, .06, 0), (2 * w, .03, 2 * h), stone("#ead8b0"), .004); [lathe(r, [(0, .06), (.05, .05), (.09, .02), (.10, 0)], g2, (sx * (w + .12), -.13, sz * (h + .12)), 20, UP) for sx in (-1, 1) for sz in (-1, 1)]
    ms = [cloth("#ff8a12", .9, .9, .9), cloth("#ffb51e", .9, .9, .9)]; R = random.Random(2); n = 58
    for i in range(n):
        t = i / (n - 1) * 2 - 1; x = t * (w + .22) * (1 - .10 * (1 - t * t)); z = h + .26 - 2.02 * (1 - t * t) ** .62; m = ms[(i // 4) % 2]
        for j in range(9): a = R.random() * 2 * pi; ball(r, (x + .058 * math.cos(a) + R.uniform(-.015, .015), -.22 - R.uniform(0, .07), z + .058 * math.sin(a)), R.uniform(.048, .066), m)
    return r

if __name__ == "__main__":
    main(dict(
        taj=J((0, -12, 1.7), (0, 0, 2.75), 9.7, still(taj), res=1400), soldboard=J((-.8, -8, 1.6), (0, 0, .82), 3.8, still(soldboard), res=900), specs=J((0, -8, .4), (0, 0, .05), 2.7, still(specs), res=900), policecap=J((-1.6, -8, 1.7), (0, -.1, .26), 2.5, still(peaked), res=800), officercap=J((0, -8, 1.0), (0, -.1, .26), 2.5, still(lambda: peaked(None, "#1c2a44", "#0c1424")), res=800),
        hat=J((0, -8, 1.0), (0, 0, .33), 2.5, still(bowler), res=800), cup=J((0, -8, 1.6), (0, 0, .58), 1.9, still(cup), res=700), goods=J((-2.0, -8, 2.4), (.15, 0, 1.02), 4.2, still(goods), res=1100), casefile=J((-1.4, -8, 2.6), (0, 0, .18), 3.3, still(casefile), res=800), jail=J((-1.4, -10, 2.2), (0, 0, 1.85), 5.0, jail, 16, res=960),
        wheelchair=J((-4.6, -8, 2.6), (0, 0, .98), 3.2, still(wheelchair), res=1100), station=J((-1.6, -9, 1.7), (0, 0, 1.42), 5.3, still(station), res=1200), garland=J((-.8, -9, .3), (0, 0, .06), 3.95, still(garland), res=1000)), ("jail", "hat", "officercap"))
