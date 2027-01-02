"""The MCB film in 3D: a bathroom with a geyser on the wall and an x-ray person at the tap, a house board with its switches, an MCB and an RCCB cut open. Built from code, no real brand.
blender-python things.py OUT_DIR [--only a,b] [--quick] [--samples n]"""
import sys, math, pathlib, random, importlib.util
import numpy as np, bpy, bmesh
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(1, str(ROOT / "gold"))
def load(n, f): s = importlib.util.spec_from_file_location(n, ROOT / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
G = load("geyserT", "geyser/things.py")
from models import *
from models import _new, words
rr, mesh, glow, STEEL, UP, CHROME, CU = G.rr, G.mesh, G.glow, G.STEEL, G.UP, G.CHROME, G.CU
# ---- the bathroom: one unit is 20 cm, the floor at 0, the person about 8.4 high ----
def bath():
    r = empty(None); G.wall(r, 13, 12, 1.02, -.4, t=.9); fl = gloss("#c9cdd0", .12, .9); [box(r, (i * 1.5 - 6, k * 1.5 - 5.2, -.06), (1.48, 1.48, .1), fl, .01) for i in range(9) for k in range(5)]
    e = empty(r, (1.55, 0, 4.62)); G.shut(e); ch = metal(CHROME, .13, .02)
    for x in (-.42, .42): can(r, (1.55 + x, 0, 6.05), .062, .9, ch, .01); ball(r, (1.55 + x, 0, 5.6), .085, ch); can(r, (1.55 + x, .5, 5.6), .062, 1., ch, .01, UP)
    x = 1.55; can(r, (x, .55, 4.35), .10, 1.0, ch, .02, UP); can(r, (x, .97, 4.35), .24, .05, ch, .02, UP); can(r, (x, .05, 4.35), .17, .34, ch, .03, UP); curve(r, [(x, -.05, 4.35), (x - .2, -.45, 4.42), (x - .34, -.75, 4.30), (x - .36, -.80, 4.02)], .075, ch); box(r, (x + .02, -.14, 4.60), (.10, .12, .34), ch, .03); can(r, (x, .0, 4.50), .07, .2, ch, .02); G.bucket(empty(r, (1.95, -.5, .12)), 0, 0); return r, None
def limb(vs, es, rads):
    """a smooth body grown around a stick figure"""
    me = bpy.data.meshes.new("b"); me.from_pydata(vs, es, []); o = link(bpy.data.objects.new("b", me)); bpy.context.view_layer.objects.active = o; o.modifiers.new("s", "SKIN"); sk = o.data.skin_vertices[0].data
    for q, (a, b) in zip(sk, rads): q.radius = (a, b)
    sk[0].use_root = True; s = o.modifiers.new("u", "SUBSURF"); s.levels = s.render_levels = 3; return o
def xray(c="#37c8ff", rim=2.6):
    m = bpy.data.materials.new("xr"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); out = nt.nodes.new("ShaderNodeOutputMaterial"); mx = nt.nodes.new("ShaderNodeMixShader"); tr = nt.nodes.new("ShaderNodeBsdfTransparent"); em = nt.nodes.new("ShaderNodeEmission"); lw = nt.nodes.new("ShaderNodeLayerWeight"); rp = nt.nodes.new("ShaderNodeMapRange"); em.inputs[0].default_value = lin(c); em.inputs[1].default_value = rim; tr.inputs[0].default_value = (.55, .72, .80, 1); lw.inputs[0].default_value = .35; rp.inputs["From Min"].default_value = .12; rp.inputs["From Max"].default_value = .95; rp.inputs["To Min"].default_value = .10; rp.inputs["To Max"].default_value = 1.
    nt.links.new(lw.outputs["Facing"], rp.inputs["Value"]); nt.links.new(rp.outputs[0], mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0]); return m
BODY = dict(hip=(-1.95, -1.0, 4.35), belly=(-1.95, -1.0, 5.00), chest=(-1.92, -1.0, 5.85), neck=(-1.90, -1.0, 6.62), chin=(-1.84, -1.06, 6.98), head=(-1.86, -1.0, 7.45), crown=(-1.90, -1.0, 7.84), shR=(-1.12, -1.15, 6.28), elR=(-.22, -1.35, 5.28), wrR=(.72, -1.05, 4.66), haR=(1.14, -.88, 4.46), shL=(-2.72, -.95, 6.28), elL=(-3.02, -1.0, 5.15), wrL=(-2.90, -1.25, 4.15), haL=(-2.84, -1.32, 3.76), hR=(-1.56, -1.05, 4.02), knR=(-1.34, -1.20, 2.20), anR=(-1.38, -1.05, .36), toR=(-1.12, -1.62, .14), hL=(-2.34, -1.0, 4.02), knL=(-2.52, -1.10, 2.20), anL=(-2.66, -1.0, .36), toL=(-2.78, -1.58, .14))
def person():
    R = dict(hip=(.66, .46), belly=(.58, .42), chest=(.74, .48), neck=(.22, .22), chin=(.30, .30), head=(.42, .44), crown=(.30, .30), shR=(.30, .30), elR=(.20, .20), wrR=(.145, .13), haR=(.17, .11), shL=(.30, .30), elL=(.20, .20), wrL=(.145, .13), haL=(.17, .13), hR=(.40, .40), knR=(.26, .26), anR=(.16, .16), toR=(.17, .12), hL=(.40, .40), knL=(.26, .26), anL=(.16, .16), toL=(.17, .12)); k = list(BODY); I = k.index; E_ = [("hip", "belly"), ("belly", "chest"), ("chest", "neck"), ("neck", "chin"), ("chin", "head"), ("head", "crown"), ("chest", "shR"), ("shR", "elR"), ("elR", "wrR"), ("wrR", "haR"), ("chest", "shL"), ("shL", "elL"), ("elL", "wrL"), ("wrL", "haL"), ("hip", "hR"), ("hR", "knR"), ("knR", "anR"), ("anR", "toR"), ("hip", "hL"), ("hL", "knL"), ("knL", "anL"), ("anL", "toL")]
    o = limb([BODY[q] for q in k], [(I(a), I(b)) for a, b in E_], [R[q] for q in k]); o.data.materials.append(xray()); m = o.modifiers.new("r", "REMESH"); m.mode = "VOXEL"; m.voxel_size = .045; m.use_smooth_shade = True; s = o.modifiers.new("sm", "SMOOTH"); s.iterations = 7; s.factor = .5; return empty(None), None
# ---- the board ----
IV, GR = "#dcdcd6", "#d7dadd"
def module(p, x, w=.90, lever=True, on=True, label="C16", col="#1d2026", test=False, press=0.):
    """one breaker, seen from the front, on its rail; y = 0 is the front of the board"""
    e = empty(p, (x, 0, 0)); b = gloss(IV, .32, .25); poly(e, rr(w - .03, 2.4, .05), .8, b, .02, (0, .42, 0), UP); poly(e, rr(w - .03, 1.75, .05), .42, b, .02, (0, -.28, 0), UP); box(e, (0, -.50, .10), (w * .62 if w < 1 else .62, .03, .78), gloss("#26292f", .5, .2), .02) if not test else None
    k = gloss("#5a626e", .4, .1); words(e, label, (0 if not test else .45, -.516, -.60), .24, k, UP, .002, .001)
    h = empty(e, ((0 if not test else .45), -.46, .10)); hl(h, on, col); box(e, (0 if not test else .45, -.52, .62), (.26, .012, .07), glow("gr" if on else "rd", "#28c060" if on else "#e03020", .6), .004)
    if test: box(e, (.45, -.50, .10), (.60, .03, .78), gloss("#26292f", .5, .2), .02); box(e, (-.45, -.50, .12), (.46, .05, .46), gloss("#3a3e46", .5, .2), .03); box(e, (-.45, -.56 + .065 * press, .12), (.34, .10, .34), gloss("#ffc81e", .25, .5), .05); words(e, "T", (-.45, -.616 + .065 * press, .12), .24, gloss("#3a2a04", .4), UP, .002, .001); words(e, "TEST", (-.45, -.516, -.28), .19, k, UP, .002, .001)
    return e
def hl(h, on, col): h.rotation_euler = (rad(-26 if on else 26), 0, 0); m = gloss(col, .25, .5); box(h, (0, -.10, 0), (.50, .40, .20), m, .05); box(h, (0, -.30, 0), (.46, .10, .16), m, .04); return h
def boardb(rc=True, mc=True, press=0., none=False):
    def b():
        r = empty(None); box(r, (0, 2.0, 0), (30, .2, 20), cloth("#c9bda6", .1, .9, .12), .01); pl = gloss("#cfd3d7", .3, .4); poly(r, rr(8.3, 5.6, .35), .9, pl, .06, (0, .95, 0), UP); poly(r, rr(7.5, 4.3, .2), .30, gloss("#cfd4d9", .3, .4), .03, (0, .62, 0), UP); poly(r, rr(7.42, 4.2, .18), .10, pl, .02, (0, -.22, 0), UP, holes=[rr(6.42, 1.84, .05)]); box(r, (0, .0, 0), (6.9, .05, 2.2), gloss("#6c737c", .5, .2), .01); box(r, (0, .8, 0), (7.2, .1, .5), metal("#b9c0c8", .3), .01)
        module(r, -2.28, 1.80, True, rc, "30mA", "#1f5fc8", True, press) if not none else [poly(r, rr(.87, 1.75, .05), .42, gloss(IV, .32, .25), .02, (x, -.28, 0), UP) for x in (-2.73, -1.83)]; [module(r, -.90 + i * .90, .90, True, mc or i != 1, l) for i, l in enumerate(("C16", "C16", "C10", "C6", "C6"))]; return r, None
    return b
# ---- cut open ----
def mcb(on=True, hot=0.):
    """the side of an MCB: the strip that bends with heat, the coil, the contact, the lever"""
    def b():
        r = empty(None); body = gloss("#eceae2", .35, .2); inn = gloss("#3d434e", .5, .2); cu, st, br = metal(CU, .25, .05), metal("#c9d0d8", .25, .04), metal("#d6b45a", .28, .05); out = [(-1.7, -2.3), (1.7, -2.3), (1.7, -1.1), (2.2, -1.1), (2.2, 1.1), (1.7, 1.1), (1.7, 2.3), (-1.7, 2.3)]; q = [(x * .93, y * .945) for x, y in out]; box(r, (0, 1.6, 0), (30, .2, 20), cloth("#16343a", .2, .95, .3), .01); poly(r, out, .9, body, .05, (0, .5, 0), UP, holes=[q]); poly(r, q, .06, inn, .005, (0, .75, 0), UP)
        hm, hs = G.glowing("#c8a06a", "#ff5a1e", .3, .8); hs(hot); bend = .34 if not on else .06; curve(r, [(-1.15, .1, -1.55), (-1.14, .1, -.8), (-1.10 + bend * .35, .1, -.2), (-1.08 + bend, .1, .45)], .085, hm); box(r, (-1.16, .1, -1.60), (.34, .3, .22), br, .04)
        R = .30; curve(r, [(.15 + R * math.cos(a), .1 + R * math.sin(a), -.95 + .085 * a / (2 * pi) * 1.9) for a in np.linspace(0, 2 * pi * 7, 140)], .052, cu); can(r, (.15, .1, -.38), .15, 1.35, st, .03)
        an = rad(37 if on else 78); cx_, cz_ = -.35 + .914 * math.cos(an), 1.35 - .914 * math.sin(an); box(r, (.62, .1, .78), (.24, .24, .24), br, .04); ball(r, (.50, .1, .78), .11, metal("#e8ecf0", .15)); box(r, ((cx_ - .35) / 2, .1, (cz_ + 1.35) / 2), (1.02, .20, .15), br, .03, (0, an, 0)); can(r, (-.35, .1, 1.35), .15, .34, st, .03, UP); ball(r, (cx_ + .02, .1, cz_), .11, metal("#e8ecf0", .15)); [box(r, (1.18, .1, -.9 + i * .17), (.52, .34, .05), st, .01) for i in range(10)]; box(r, (1.18, -.0, -.06), (.62, .02, 1.75), gloss("#2c3038", .5), .01) if 0 else None
        h = empty(r, (1.55, .1, .35)); h.rotation_euler = (0, rad(-30 if on else 30), 0); m = gloss("#1d2026", .25, .5); can(h, (0, 0, 0), .34, .5, m, .04, UP); box(h, (.50, 0, 0), (.80, .46, .30), m, .08); [(can(r, (x, .1, z), .20, .6, st, .03), box(r, (x, .1, z + s * .33), (.30, .06, .06), mat("#22252b", .6), .01)) for x, z, s in ((-1.15, -1.95, -1), (.62, 1.80, 1))]; curve(r, [(.62, .1, 1.5), (.66, .1, 1.1), (.66, .1, .88)], .06, cu); curve(r, [(-1.10 + bend, .1, .45), (-.9, .05, .2), (-.45, .0, -.3), (-.20, .05, -.95)], .035, cu); curve(r, [(.44, .1, -.1), (.20, .05, .5), (-.35, .05, .9), (-.38, .1, 1.30)], .035, cu); return r, None
    return b
def rccb(on=True, press=0.):
    """inside an RCCB: both wires go through one ring; a thin winding feels the difference"""
    def b():
        r = empty(None); box(r, (0, 1.6, 0), (30, .2, 20), cloth("#16343a", .2, .95, .3), .01); body = gloss("#eceae2", .35, .2); out = rr(4.9, 5.0, .25); poly(r, out, .9, body, .05, (0, .6, 0), UP, holes=[rr(4.55, 4.65, .2)]); poly(r, rr(4.55, 4.65, .2), .06, gloss("#3d434e", .5, .2), .005, (0, .95, 0), UP); ph, nu, cu, st = gloss("#d8281c", .3, .5), gloss("#2b6fe0", .3, .5), metal(CU, .25, .05), metal("#c9d0d8", .25, .04)
        t = empty(r, (-.45, .05, -.35)); t.rotation_euler = (rad(72), 0, 0); ring(t, (0, 0, 0), .98, .30, gloss("#7a8290", .35, .4), (0, 0, 0)); [ring(t, (.98 * math.cos(a), .98 * math.sin(a), 0), .325, .030, cu, (pi / 2, 0, a)) for a in np.linspace(rad(-60), rad(60), 22)]
        for x, m in ((-.80, ph), (-.10, nu)): can(r, (x, .05, 0), .115, 3.7, m, .02); [(can(r, (x, .05, s * 1.98), .21, .42, st, .03), box(r, (x, .05, s * 2.20), (.30, .06, .05), mat("#22252b", .6), .01)) for s in (-1, 1)]
        curve(r, [(.30, -.20, -.12), (.72, -.10, .05), (1.05, .0, .25)], .035, cu); curve(r, [(.38, -.20, -.40), (.80, -.10, -.35), (1.05, .0, -.05)], .035, cu); box(r, (1.42, .05, .12), (.80, .5, .80), gloss("#20242c", .35, .4), .06); can(r, (1.42, .05, .66), .10, .40 + (.0 if on else .22), st, .02); words(r, "RELAY", (1.42, -.215, .12), .17, gloss("#9aa4b4", .4), UP, .002, .001)
        h = empty(r, (1.42, .0, 1.38)); h.rotation_euler = (0, rad(-34 if on else 30), 0); m = gloss("#1f5fc8", .25, .5); can(h, (0, 0, 0), .30, .5, m, .04, UP); box(h, (.52, 0, 0), (.80, .46, .28), m, .08)
        box(r, (1.42, .02, -1.25), (1.0, .4, 1.0), gloss("#2c3038", .5, .2), .05); box(r, (1.42, -.26 + .14 * press, -1.25), (.70, .34, .70), gloss("#ffc81e", .25, .5), .09); words(r, "T", (1.42, -.445 + .14 * press, -1.25), .46, gloss("#3a2a04", .4), UP, .002, .001); return r, None
    return b
C_ = ((-1.5, -14, 1.3), (-2.02, 0, .02), 3.5); H_ = ((-.15, -30, 4.9), (-.15, 0, 4.25), 9.9); D_ = ((1.2, -14, 1.4), (-.05, 0, .0), 8.6); M_ = ((-.5, -14, .8), (.25, 0, 0), 5.9); R_ = ((-.5, -14, .9), (0, 0, 0), 5.9)
JOBS = dict(bath=J(*H_, bath, res=1404), body=J(*H_, person, res=1404), board=J(*D_, boardb(), res=1300), boardoff=J(*D_, boardb(False), res=1300), boardno=J(*D_, boardb(none=True), res=1300), near=J(*C_, boardb(), res=1200), nearpress=J(*C_, boardb(press=1.), res=1200), nearoff=J(*C_, boardb(False), res=1200), mcb=J(*M_, mcb(), res=1200), mcbhot=J(*M_, mcb(True, 4.), res=1200), mcboff=J(*M_, mcb(False), res=1200), rccb=J(*R_, rccb(), res=1200), rccboff=J(*R_, rccb(False), res=1200), rccbtest=J(*R_, rccb(False, 1.), res=1200))
if __name__ == "__main__": main(JOBS)
