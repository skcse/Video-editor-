"""The third short's opening: the order is at the door, and coins keep running out of the bag.
blender-python opening.py OUT_DIR [--scale .4] [--at 0,30]"""
import sys, pathlib, json, argparse, time, math, importlib.util
import script
HERE = pathlib.Path(script.__file__).resolve().parent; ROOT = HERE.parent
s_ = importlib.util.spec_from_file_location("things", ROOT / "delivery-long/things.py"); O = importlib.util.module_from_spec(s_); sys.modules["things"] = O; s_.loader.exec_module(O)
from things import *
HERE = pathlib.Path(script.__file__).resolve().parent
_w = HERE / "audio/words.json"; WT = json.load(open(_w))["words"] if _w.exists() else None; at = lambda l, j=0: WT[str(l)][j][0]; FPS = 30; END = at(2, 0) + .3 if WT else 4.2
def aim(o, q): o.rotation_euler = (Vector(q) - o.location).to_track_quat("-Z", "Y").to_euler()
def lamp(loc, at_, e, c, size=.5, size2=None): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.color = c; l.shape = "RECTANGLE"; l.size = size; l.size_y = size2 or size; o = link(bpy.data.objects.new("l", l)); o.location = loc; aim(o, at_); return o
def shot():
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.014, .016, .034, 1); R = random.Random(4)
    d = O.door(None); d.scale = (1.35,) * 3; d.location = (.34, 1.2, 0); box(None, (0, 2.0, 4.5), (16, .3, 9), stone("#d8c4a0", .85), .02); [box(None, (i * 1.7 + .85 * (j % 2), -j * 1.7 + .4, -.10), (1.68, 1.68, .10), stone("#8a7664" if (i + j) % 2 else "#a08c76", .35), .015) for i in range(-6, 7) for j in range(6)]
    pt = empty(None, (-2.55, .55, 0)); lathe(pt, [(0, 0), (.42, 0), (.56, .78), (.62, .80), (.62, .92), (.50, .92), (.46, .80), (0, .80)], gloss("#c8562a", .5, .3)); [curve(pt, [(0, 0, .8), (math.cos(a) * .25, math.sin(a) * .25, 1.5), (math.cos(a) * R.uniform(.5, .9), math.sin(a) * R.uniform(.4, .7), R.uniform(1.5, 2.3))], .035, gloss("#2f7a34", .4, .3)) for a in np.linspace(0, 6.0, 15)]
    b = O.grocerybag(None); b.scale = (.98,) * 3; b.location = (-.10, -.75, .0); b.rotation_euler = (0, 0, rad(-8)); cs = O.E.copies(18, lambda i: ((0, 0, -9), (0, 0, 0)), .30); G_ = []
    for i, c in enumerate(cs): G_.append((c, R.uniform(-1.05, 1.05), R.uniform(2.6, 5.4), i * .17 - .25, R.uniform(.9, 1.3), R.uniform(0, 6)))
    lamp((-3.6, -5.6, 6.4), (0, 0, 1), 430, (1, .84, .62), 1.6, 1.6); lamp((5.4, -4.6, 3.4), (0, 0, 1), 120, (.50, .64, 1), 2.4, 3.0); lamp((-.2, .55, 4.75), (-.1, -1.2, 0), 150, (1, .80, .46), .5, .4); f = lamp((-1.4, -12, 4.6), (0, 0, 1), 260, (1, .88, .70), 7., 4.); f.visible_camera = False
    c = bpy.data.cameras.new("c"); c.lens = 42; c.dof.use_dof = True; c.dof.aperture_fstop = 2.0; cm = link(bpy.data.objects.new("c", c)); bpy.context.scene.camera = cm
    def mv(tm):
        b.rotation_euler = (0, 0, rad(-8) + rad(.8) * math.sin(tm * 23) * min(1, tm * 4))
        for o, a, v_, t0, sp, ph in G_:
            k = (tm - t0) * sp
            if k <= 0 and t0 > 0: o.location = (0, 0, -9); continue
            k = max(0, k); y = -1.45 - v_ * (1 - math.exp(-k * .85)); x = -.05 + math.sin(a) * (1.45 - .0 + abs(y + 1.45)) * .62 * (1 - math.exp(-k * 1.2)); r = .30; dist = math.hypot(x + .05, y + 1.45); lean = min(1., max(0., (k - 2.6) / 1.2)); o.location = (x, y, max(.05, r * math.cos(lean * pi / 2) + .02)); o.rotation_euler = (pi/2 - lean * pi / 2 * .96, 0, 0); o.rotation_euler = (pi/2 * (1 - lean) + .03, -dist / r * .0, math.atan2(-(y + 1.45), x + .05) + ph * .06)
        u = min(1., tm / END); cm.location = (mix(-.7, .45, u), mix(-10.2, -9.0, u), mix(3.5, 3.1, u)); aim(cm, (mix(-.05, 0, u), -.6, mix(2.55, 2.45, u))); c.dof.focus_distance = (Vector((-.1, -1.2, 1.2)) - cm.location).length
    return mv
if __name__ == "__main__":
    P = argparse.ArgumentParser(); P.add_argument("out"); P.add_argument("--scale", type=float, default=1); P.add_argument("--at"); a = P.parse_args(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True); todo = [int(x) for x in a.at.split(",")] if a.at else range(0, int(END * FPS) + 2); todo = [n for n in todo if not (out / f"{n:05d}.png").exists()]
    T.reset(); t0 = time.time(); mv = shot(); sc = bpy.context.scene; R = sc.render; R.engine = "CYCLES"; R.resolution_x, R.resolution_y = int(720 * a.scale) // 2 * 2, int(1280 * a.scale) // 2 * 2; R.use_persistent_data = True; R.image_settings.file_format = "PNG"; c = sc.cycles; c.samples = 16; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 5; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; sc.view_settings.view_transform = "Standard"
    for n in todo: mv(n / FPS); R.filepath = str(out / f"{n:05d}.png"); bpy.ops.render.render(write_still=True)
    print("DONE opening", len(todo), round((time.time() - t0) / max(1, len(todo)), 2), "s each", flush=True)
