"""The film-like shot: a kirana shop counter. A phone pays, the box lights up and speaks.
blender-python opening.py OUT_DIR [--every n] [--scale .4] [--at 0,30]"""
import sys, pathlib, json, argparse, time, math
import script
import things as O
from things import *
HERE = pathlib.Path(script.__file__).resolve().parent
_w = HERE / "audio/words.json"; WT = json.load(open(_w))["words"] if _w.exists() else None; at = lambda l, j=0: WT[str(l)][j][0]; FPS = 30
PAY, SAY, END = (at(1, 6), at(1, 7) + .22, at(1, 7) + 1.1) if WT else (2.0, 2.5, 3.5)      # the tap, the light, the last picture (it is held after that)
def aim(o, q): o.rotation_euler = (Vector(q) - o.location).to_track_quat("-Z", "Y").to_euler()
def lamp(loc, at_, e, c, size=.5, size2=None): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.color = c; l.shape = "RECTANGLE"; l.size = size; l.size_y = size2 or size; o = link(bpy.data.objects.new("l", l)); o.location = loc; aim(o, at_); return o
def show(e, on): [setattr(o, "hide_render", not on) for o in (e, *e.children_recursive)]
def jar(x, y, z, c, lid, s=1.):
    r = empty(None, (x, y, z)); r.scale = (s,) * 3; lathe(r, [(0, 0), (.40, 0), (.44, .05), (.44, .92), (.36, 1.02), (.36, 1.06), (0, 1.06)], gloss(c, .10, 1.), seg=48); lathe(r, [(0, 1.04), (.40, 1.04), (.40, 1.22), (.36, 1.26), (0, 1.26)], gloss(lid, .25, .5), seg=48); poly(r, rr(.52, .40, .05), .02, gloss("#fff6e2", .4, .2), .005, (0, -.445, .50), UP); return r
def shot():
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.030, .020, .026, 1); R = random.Random(9); wd = wood("#8a4a22", "#4c200c", .26, (9, 1, 1))
    box(None, (0, .5, -.14), (14, 4.6, .28), wd, .04); box(None, (0, -1.80, -.14), (14, .10, .34), metal(BRASS, .28), .03); box(None, (0, 4.6, 2.6), (22, .1, 9), cloth("#12444a", .3), .01)
    for z in (.95, 2.72): box(None, (0, 3.5, z - .06), (15, 1.1, .12), wood("#6a3214", "#34150a", .4, (9, 1, 1)), .02)
    cs = ("#e0482a", "#ffb52a", "#8a2a5a", "#4a8a3a", "#f0e0b0", "#c86a2a", "#5a2a14", "#e87a9a"); ld = ("#d3202f", "#1f4f9a", "#f0c040", "#1f7a4a")
    for z in (.95, 2.72):
        x = -6.4
        while x < 6.6:
            if R.random() < .72: s = R.uniform(.85, 1.1); jar(x, 3.35 + R.uniform(-.1, .1), z, R.choice(cs), R.choice(ld), s); x += .98 * s
            else: h = R.uniform(.7, 1.15); box(None, (x, 3.4, z + h/2), (.62, .34, h), gloss(R.choice(cs), .3, .5), .03, (0, 0, R.uniform(-.1, .1))); box(None, (x, 3.4 - .175, z + h * .62), (.44, .02, h * .30), gloss("#fff6e2", .4, .2), .004); x += .80
    for i in range(9): x = -5.2 + i * 1.3; c = R.choice(cs); [box(None, (x + R.uniform(-.05, .05), 3.0, 5.0 - j * .52), (.44, .05, .46), gloss(c, .18, .8), .04, (R.uniform(-.1, .1), 0, R.uniform(-.12, .12))) for j in range(R.choice((2, 3)))]
    for x, y, z in ((-3.6, 2.2, 4.5), (0.4, 2.4, 4.9), (4.2, 2.1, 4.4)): ball(None, (x, y, z), .17, glow("bulb", "#ffcf80", 16.)); can(None, (x, y, z + .28), .10, .20, metal(BRASS, .3), .02); can(None, (x, y, z + 1.6), .015, 2.6, cloth("#15151a", .1), .002)
    sq = O.qr(None); sq.location = (-1.95, .45, 0); sq.rotation_euler = (0, 0, rad(14)); A, B = O.soundbox(None, " "), O.soundbox(None, "₹800")
    for q in (A, B): q.location = (1.35, .25, .02); q.rotation_euler = (0, 0, rad(-10)); q.scale = (1.02,) * 3
    for x, y, s in ((3.7, .9, 1.), (4.5, .55, .9)): jar(x, y, 0, R.choice(cs), R.choice(ld), s)
    P1, P2 = O.phone("pay", None, .7), O.phone("done", None, .8)
    lamp((-4.5, -5.5, 6.0), (0, 0, 1), 620, (1, .86, .68), 2.6, 2.6); lamp((5.5, -3.5, 3.6), (1, 0, 1), 260, (1, .62, .42), 1.2, 3.); lamp((0, 2.2, 5.2), (0, 3.4, 2), 260, (1, .74, .44), 6., .5); lamp((-6, 1.5, 2.6), (0, 0, 1), 150, (.55, .78, 1), 1., 3.); led = lamp((1.2, -1.6, 1.6), (1.2, 0, 1.2), 0., (.5, 1, .72), .8, .5); led.visible_glossy = False
    c = bpy.data.cameras.new("c"); c.lens = 50; c.dof.use_dof = True; c.dof.aperture_fstop = 1.1; cm = link(bpy.data.objects.new("c", c)); bpy.context.scene.camera = cm; ease = lambda u: (lambda q: q * q * q * (q * (6 * q - 15) + 10))(max(0., min(1., u)))
    def mv(tm):
        i = ease((tm + .55) / 1.5); d = max(0, tm - PAY); hop = math.exp(-d * 7) * math.sin(d * 26) * .05 * (d > 0); go = ease((tm - SAY - .10) / 1.1)
        for q, on in ((P1, tm < PAY), (P2, tm >= PAY)): q.location = (mix(4.4, -.28, i) - .95 * go, mix(-2.3, -1.25, i) + .1 * go, mix(.7, 1.30, i) + .025 * math.sin(tm * 2.2) + hop); q.rotation_euler = (rad(-6), rad(mix(24, -4, i) - 4 * go), rad(mix(30, 8, i))); q.scale = (.92,) * 3; show(q, on)
        s = tm >= SAY; show(A, not s); show(B, s); led.data.energy = 70 * math.exp(-max(0, tm - SAY) * 1.6) * s + 16 * s; b = 1 + .030 * math.exp(-max(0, tm - SAY) * 6) * math.sin(max(0, tm - SAY) * 40) * s; B.scale = (1.02 * b,) * 3
        k = ease((tm - PAY + .15) / (END - PAY)); v = max(0., min(1., tm / END)); cm.location = (mix(-.35 + .35 * v, .95, k), mix(-9.4 + .5 * v, -7.9, k), mix(2.55, 2.05, k)); aim(cm, (mix(-.10, .62, k), 0, mix(1.78, 1.66, k))); c.dof.focus_distance = (Vector((mix(-.2, 1.3, k), mix(-1.2, -.25, k), 1.2)) - cm.location).length
    return mv
if __name__ == "__main__":
    P = argparse.ArgumentParser(); P.add_argument("out"); P.add_argument("--every", type=int, default=1); P.add_argument("--scale", type=float, default=1); P.add_argument("--at"); a = P.parse_args(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True); todo = [int(x) for x in a.at.split(",")] if a.at else range(0, int(END * FPS) + 2, a.every); todo = [n for n in todo if not (out / f"{n:05d}.png").exists()]
    T.reset(); t0 = time.time(); mv = shot(); sc = bpy.context.scene; R = sc.render; R.engine = "CYCLES"; R.resolution_x, R.resolution_y = int(1280 * a.scale) // 2 * 2, int(720 * a.scale) // 2 * 2; R.use_persistent_data = True; R.image_settings.file_format = "PNG"; c = sc.cycles; c.samples = 14; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 4; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; sc.view_settings.view_transform = "Standard"
    for n in todo: mv(n / FPS); R.filepath = str(out / f"{n:05d}.png"); bpy.ops.render.render(write_still=True)
    print("DONE opening", len(todo), round((time.time() - t0) / max(1, len(todo)), 2), "s each", flush=True)
