"""The dark, film-like opening: one lamp, one gold bar, five hats, a door closing.
blender-python opening.py OUT_DIR [--every n] [--scale .4] [--part i/n]"""
import sys, math, pathlib, argparse, time
import models as M
from models import *
sys.path.insert(0, str(M.HERE))
import json, script
f = M.HERE / "audio/words.json"; WT = json.load(open(f))["words"] if f.exists() else None; at = lambda l, j=0: WT[str(l)][j][0]
_b, _c = T.box, T.can
def box(p, loc, s, m, bev=.06, rot=(0, 0, 0)): return _b(p, loc, s, m, max(bev, .002), rot)
def can(p, loc, r, h, m, bev=.04, rot=(0, 0, 0)): return _c(p, loc, r, h, m, max(bev, .001), rot)
FPS = 30; A1, A2, END = at(1, 3) - .06, at(1, 8) - .06, at(2) - .06

def world(v=.02):
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes["Background"]; b.inputs[0].default_value = (.55, .6, 1, 1); b.inputs[1].default_value = v
def lamp(kind, loc, at_, e, c, size=.2, size2=None, angle=60):
    l = bpy.data.lights.new("l", kind); l.energy = e; l.color = c; o = link(bpy.data.objects.new("l", l)); o.location = loc; o.rotation_euler = (Vector(at_) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    if kind == "AREA": l.shape = "RECTANGLE"; l.size = size; l.size_y = size2 or size
    elif kind == "SPOT": l.spot_size = rad(angle); l.spot_blend = .6; l.shadow_soft_size = size
    return o
def cam(lens=60, stop=2.):
    c = bpy.data.cameras.new("c"); c.lens = lens; c.sensor_fit = "VERTICAL"; c.sensor_height = 36; c.dof.use_dof = True; c.dof.aperture_fstop = stop; o = link(bpy.data.objects.new("c", c)); bpy.context.scene.camera = o
    def put(p, look, focus=None, roll=0.): o.location = p; o.rotation_euler = (Vector(look) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); o.rotation_euler.rotate_axis("Z", roll); c.dof.focus_distance = (Vector(focus or look) - Vector(p)).length
    return put
def haze(p, top, bottom, h, a=.12, c=(1, .72, .38, 1)):
    """a soft cone of lit air under a lamp"""
    k = ("haze", a)
    if k not in T._m:
        m = bpy.data.materials.new(str(k)); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o = nt.nodes.new("ShaderNodeOutputMaterial"); mx = nt.nodes.new("ShaderNodeMixShader"); tr = nt.nodes.new("ShaderNodeBsdfTransparent"); em = nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = c; lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = .35; inv = nt.nodes.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1; pw = nt.nodes.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 2.5; tc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); p2 = nt.nodes.new("ShaderNodeMath"); p2.operation = "POWER"; p2.inputs[1].default_value = 1.4; mu = nt.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; m2 = nt.nodes.new("ShaderNodeMath"); m2.operation = "MULTIPLY"; m2.inputs[1].default_value = a
        L = nt.links.new; L(lw.outputs["Facing"], inv.inputs[1]); L(inv.outputs[0], pw.inputs[0]); L(tc.outputs["Generated"], sp.inputs[0]); L(sp.outputs["Z"], p2.inputs[0]); L(pw.outputs[0], mu.inputs[0]); L(p2.outputs[0], mu.inputs[1]); L(mu.outputs[0], m2.inputs[0]); L(m2.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(em.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0]); T._m[k] = m
    q = lathe(p, [(bottom, -h), (top, 0)], T._m[k]); q.visible_shadow = q.visible_glossy = q.visible_diffuse = False; return q
def dust(n, box_, seed=1, r=.006):
    R = random.Random(seed); m = mat("#ffc67a", glow=3.); return [(ball(None, (0, 0, 0), r * R.uniform(.5, 1.6), m), [R.uniform(a, b) for a, b in box_], R.uniform(0, 6)) for _ in range(n)]
def drift(D, t): [setattr(o, "location", (x + .05 * math.sin(t * .7 + k), y + .04 * math.cos(t * .5 + k), z + .05 * math.sin(t * .4 + 2 * k))) for o, (x, y, z), k in D]
def man(p, x, y, face):
    """only a hat and shoulders against the light: no face, on purpose"""
    e = empty(p, (x, y, 0)); e.rotation_euler = (0, 0, face); s = cloth("#15111a", .12); lathe(e, [(.0, 0), (.42, 0), (.46, .3), (.50, .72), (.47, .92), (.34, 1.03), (.17, 1.09), (.13, 1.2), (0, 1.2)], s, sx=.62, sy=1.12); ball(e, (0, 0, 1.36), (.18, .165, .22), mat("#241814", .7)); ring(e, (0, 0, 1.12), .14, .035, gloss("#e9e2d6", .6, 0), (0, 0, 0)); b = bowler(e, .345); b.location = (0, 0, 1.43)
    for k in (-1, 1): curve(e, [(0, k * .46, .86), (.12, k * .58, .52), (.42, k * .42, .36), (.62, k * .16, .385)], .10, s)
    return e
def room(p):
    w, w2 = wood("#3a1c0e", "#1a0a05", .3), wood("#4a2412", "#200d06", .3); box(p, (0, 0, 4.2), (9, 9, .1), wood("#241108", "#120603", .5), 0); box(p, (0, 0, -.78), (9, 9, .04), wood("#3a1f10", "#1c0d06", .25, (1, 9, 1)), 0)
    for a in range(4):
        e = empty(p); e.rotation_euler = (0, 0, a * pi / 2)
        if a == 2: continue                     # the open side, where the door is
        box(e, (0, 3.4, 1.4), (7.2, .1, 6.4), w, 0); [box(e, (x * 1.05, 3.32, z), (.86, .07, h), w2, .03) for x in range(-3, 4) for z, h in ((.0, 1.2), (1.95, 2.3), (3.7, .9))]; box(e, (0, 3.3, .72), (7, .12, .08), w2, .02)
def table(p):
    t = wood("#5b2c15", "#2a1108", .16, (1, 7, 1)); lathe(p, [(0, .22), (1.18, .22), (1.24, .25), (1.24, .30), (1.18, .33), (0, .33)], t); lathe(p, [(0, .331), (.86, .331), (.88, .334), (.86, .337), (0, .337)], cloth("#123b30", .4)); lathe(p, [(.5, -.76), (.3, -.6), (.16, -.4), (.2, .1), (.5, .22)], t)
def pendant(p, z=2.45):
    g = metal("#b98435", .3); can(p, (0, 0, z + 1.2), .012, 2.2, g, 0); lathe(p, [(.07, .24), (.09, .2), (.16, .12), (.42, -.02), (.44, -.05), (.41, -.03), (.12, .1), (0, .12)], gloss("#0d2a20", .15), (0, 0, z)); ball(p, (0, 0, z - .0), .07, mat("#ffd08a", glow=30.)); haze(p, .36, 1.75, 2.1, .10).location = (0, 0, z - .04)
    return lamp("SPOT", (0, 0, z), (0, 0, 0), 900, (1, .74, .42), .10, angle=96)

def shot1():
    """macro: light slides across the engraved numbers"""
    world(.015); r = empty(); g = ingot(r); box(r, (0, 0, -.05), (30, 30, .1), gloss("#0c0709", .5, 0), 0); key = lamp("AREA", (-3, 1.2, 1.9), (0, 0, .6), 420, (1, .84, .56), .9, 2.6); lamp("AREA", (3, 2.8, 1.0), (0, 0, .3), 150, (.55, .68, 1), .5, 2.6); front = lamp("AREA", (-1.5, -4, 2.2), (0, 0, .4), 260, (1, .84, .6), 3.6, 1.6); put = cam(62, 1.6);
    def mv(t): u = t / A1; e = u * u * (3 - 2 * u); key.location = (mix(-3.4, 2.4, e), 1.4, 1.9); key.rotation_euler = (Vector((0, 0, .6)) - key.location).to_track_quat("-Z", "Y").to_euler(); x = mix(-.62, .30, e); put((mix(1.5, -.5, e), mix(-4.3, -5.5, e), mix(2.3, 3.0, e)), (mix(.35, 0, e), -.05, mix(.72, .86, e)), (mix(.4, 0, e), -.35, .55), rad(mix(-6, 0, e)))
    return mv
def shot2():
    """five hats round the table"""
    world(.03); r = empty(); room(r); table(r); sp = pendant(r); g = ingot(r, .30); g.location = (0, 0, .337); g.rotation_euler = (0, 0, rad(18))
    for i in range(5): a = rad(90 + (i - 2) * 50); man(r, math.cos(a) * 1.52, math.sin(a) * 1.52, a + pi).scale = (1.0,) * 3
    lamp("AREA", (-2.9, 2.6, 1.9), (0, .6, 1.3), 80, (.45, .6, 1), .5, 2.6); lamp("AREA", (2.9, 2.6, 1.9), (0, .6, 1.3), 80, (.45, .6, 1), .5, 2.6); lamp("AREA", (0, -3.0, 3.6), (0, .4, 1.2), 70, (1, .76, .5), 2.4, .6); lamp("AREA", (0, -.2, .9), (0, 1.6, 1.3), 16, (1, .68, .36), 1.2, .4); put = cam(33, 2.6); D = dust(26, ((-1.0, 1.0), (-.6, 1.2), (.9, 2.2)), 4, .0035); L = A2 - A1
    def mv(t): u = (t - A1) / L; e = 1 - (1 - u) ** 2.2; a = rad(mix(-16, 9, e)); R = mix(3.5, 4.9, e); put((math.sin(a) * R, -math.cos(a) * R, mix(1.15, 2.2, e)), (0, .4, mix(1.45, 1.75, e)), (0, mix(-.1, 1.1, clamp(u * 2.2)), .8)); drift(D, t)
    return mv
def shot3():
    """seen from the passage: the door swings shut and takes the light with it"""
    world(.03); r = empty(); room(r); table(r); pendant(r); g = ingot(r, .30); g.location = (0, 0, .337)
    for i in range(5): a = rad(90 + (i - 2) * 50); man(r, math.cos(a) * 1.52, math.sin(a) * 1.52, a + pi)
    d, d2, br = wood("#4a2412", "#1e0c05", .28), wood("#5a2d16", "#271006", .28), metal("#e6ae4c", .16); y = -3.4; w, h = 1.62, 3.5; z0 = -.76
    for k in (-1, 1): box(r, (k * (w/2 + 1.6), y, 1.5), (3.2, .24, 5), wood("#2a130a", "#120604", .4), 0); box(r, (k * (w/2 + .10), y - .14, z0 + h/2), (.2, .14, h + .2), d2, .03)
    box(r, (0, y, z0 + h + 1.3), (w + 7, .26, 2.6), wood("#2a130a", "#120604", .4), 0); box(r, (0, y - .15, z0 + h + .1), (w + .44, .17, .24), d2, .03); box(r, (0, y - 3, z0 - .02), (8, 6, .04), wood("#2e170c", "#150904", .18, (1, 9, 1)), 0); hg = empty(r, (-w/2, y - .06, z0)); box(hg, (w/2, 0, h/2), (w - .02, .1, h - .02), d, .015)
    for zz, hh in ((.75, 1.1), (2.35, 1.8)):
        for xx in (.45, 1.17): box(hg, (xx, -.055, zz), (.56, .04, hh), d2, .035); box(hg, (xx, -.08, zz), (.40, .03, hh - .18), d, .03)
    ball(hg, (w - .14, -.17, 1.62), .065, br); can(hg, (w - .14, -.10, 1.62), .025, .12, br, .004, (pi/2, 0, 0)); box(hg, (w - .14, -.058, 1.56), (.10, .015, .36), br, .008); box(hg, (w/2, -.09, 2.62), (.62, .02, .17), br, .012); words(hg, "NO ENTRY", (w/2, -.102, 2.62), .115, metal("#5a3208", .5), ex=.004, bev=.001)
    lamp("AREA", (-2.2, y - 3.4, 3.2), (0, y, 1.2), 190, (.46, .6, 1), 1.0, 2.6); lamp("AREA", (1.6, y - 1.3, 2.9), (-.3, y, 1.2), 60, (1, .7, .4), .3, .8); lamp("AREA", (0, y - 2.6, 3.9), (0, y, .9), 60, (1, .8, .56), 1.6, .4); put = cam(42, 2.0); L = END - A2
    def mv(t): u = (t - A2) / L; c = clamp(u / .78); hg.rotation_euler = (0, 0, -rad(mix(74, 0, c * c * (2.2 - 1.2 * c)))); k = math.exp(-max(0, u - .78) * 14) * (u > .78) * .012; put((mix(.35, .12, u), y - mix(5.0, 4.2, u), mix(1.15, 1.25, u) + k), (0, y, 1.55 + k), (.3, y, 1.1))
    return mv

if __name__ == "__main__":
    P = argparse.ArgumentParser(); P.add_argument("out"); P.add_argument("--every", type=int, default=1); P.add_argument("--scale", type=float, default=1.); P.add_argument("--samples", type=int, default=12); P.add_argument("--threads", type=int, default=0); a = P.parse_args(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True); N = int(END * FPS) + 8
    for fn, a0, b0 in ((shot1, 0, A1), (shot2, A1, A2), (shot3, A2, N / FPS)):
        fr = [n for n in range(0, N, a.every) if a0 <= n / FPS < b0 and not (out / f"{n:05d}.png").exists()]
        if not fr: continue
        T.reset(); mv = fn(); sc = bpy.context.scene; R = sc.render; R.engine = "CYCLES"; R.resolution_x, R.resolution_y = int(648 * a.scale), int(1152 * a.scale); R.use_persistent_data = True; R.image_settings.file_format = "PNG"; c = sc.cycles; c.samples = a.samples; c.use_adaptive_sampling = True; c.adaptive_threshold = .04; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 5; c.transparent_max_bounces = 8; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"; sc.view_settings.exposure = .55
        if a.threads: R.threads_mode = "FIXED"; R.threads = a.threads
        t0 = time.time()
        for n in fr: mv(n / FPS); R.filepath = str(out / f"{n:05d}.png"); bpy.ops.render.render(write_still=True)
        print("DONE", fn.__name__, len(fr), round((time.time() - t0) / len(fr), 2), "s each", flush=True)
