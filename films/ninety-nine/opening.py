"""The dark, film-like opening: a price tag, a spinning ₹1 coin, a brain lighting up.
blender-python opening.py OUT_DIR [--every n] [--scale .4] [--only 1,2,3]"""
import sys, pathlib, json, argparse, time, math
HERE = pathlib.Path(__file__).resolve().parent; import script
sys.path.insert(1, str(HERE.parent / "gold"))
import things as O
from things import *
HERE = pathlib.Path(script.__file__).resolve().parent      # the imports above bring their own
WT = json.load(open(HERE / "audio/words.json"))["words"]; at = lambda l, j=0: WT[str(l)][j][0]; FPS = 30; A1, A2, END = at(1, 5) - .06, at(1, 12) - .06, at(2) - .06
def world(v): w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes["Background"]; b.inputs[0].default_value = (.5, .75, .8, 1); b.inputs[1].default_value = v
def lamp(loc, at_, e, c, size=.5, size2=None): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.color = c; l.shape = "RECTANGLE"; l.size = size; l.size_y = size2 or size; o = link(bpy.data.objects.new("l", l)); o.location = loc; aim(o, at_); return o
def aim(o, q): o.rotation_euler = (Vector(q) - o.location).to_track_quat("-Z", "Y").to_euler()
def cam(lens, stop):
    c = bpy.data.cameras.new("c"); c.lens = lens; c.sensor_fit = "VERTICAL"; c.sensor_height = 36; c.dof.use_dof = True; c.dof.aperture_fstop = stop; o = link(bpy.data.objects.new("c", c)); bpy.context.scene.camera = o
    def put(p, look, focus=None, roll=0.): o.location = p; aim(o, look); o.rotation_euler.rotate_axis("Z", roll); c.dof.focus_distance = (Vector(focus or look) - Vector(p)).length
    return put
WARM, COOL = (1, .82, .56), (.45, .80, .85)
def back(col, y=6): box(None, (0, y, 3), (40, .1, 30), gloss(col, .7, 0), .002)

def shot1():
    """the tag swings in the dark while a light slides across ₹99"""
    world(.05); back("#0a2621"); g = empty(None, (0, 0, 3.55)); t_ = O.pricetag(g, "₹99", "₹99"); t_.location = (0, 0, -3.55); key = lamp((-3, -3, 2), (0, 0, 0), 300, WARM, .8, 3); rim = lamp((3.4, 2.4, 1.6), (0, 0, 0), 420, COOL, .6, 3); lamp((-3.2, 2.6, .5), (0, 0, 0), 200, COOL, .6, 3); lamp((0, 4.5, 3), (0, 6, .6), 160, (.2, .8, .65), 2, 2); lamp((0, -5, 3.5), (0, 0, -.2), 130, WARM, 3, 1.4); put = cam(58, 1.8)
    def mv(t): u = t / A1; e = 1 - (1 - u) ** 2; s = math.exp(-t * .55); g.rotation_euler = (rad(3 * s * math.sin(t * 3.1)), rad(9 * s * math.cos(t * 2.5)), rad(20 * s * math.cos(t * 1.9 + .6))); key.location = (mix(-3.6, 3.0, e), -3.2, 1.8); aim(key, (0, 0, -.1)); put((mix(-.7, .2, e), mix(-5.3, -7.2, e), mix(-.5, .1, e)), (mix(-.42, 0, e), 0, mix(.15, .75, e)), (0, -.08, -.18), rad(mix(-5, 0, e)))
    return mv
def shot2():
    """₹1 spins on dark glass, slows, and falls flat"""
    world(.04); back("#0a2621"); box(None, (0, 0, -.1), (30, 14, .2), gloss("#06100e", .13, 0), .002); piv = empty(None); tilt = empty(piv); c = O.rupee1(tilt); c.scale = (.8,) * 3; lamp((-2.6, -2.6, 3.2), (0, 0, .6), 330, WARM, 1.2, 2.4); lamp((3.2, 2.2, 2.0), (0, 0, .6), 420, COOL, .6, 3); lamp((-3.4, 2.4, 1.2), (0, 0, .6), 260, COOL, .5, 3); lamp((0, 4.2, 2.6), (0, 6, 1.4), 170, (.2, .8, .65), 2, 2); lamp((1.8, -4.5, 2.4), (0, 0, .6), 170, WARM, 2.6, 1.6); put = cam(60, 2.2); L = A2 - A1
    def mv(t): u = (t - A1) / L; f = clamp((u - .58) / .34); lean = rad(4 + 84 * f ** 2.2); a = 15.5 * u - 7.5 * u * u + (.4 * math.sin(f * 24) * (1 - f)); piv.rotation_euler = (0, 0, a * pi / 2.0); tilt.rotation_euler = (-lean, 0, 0); R = .8; tilt.location = (0, 0, R * math.cos(lean) + .07 * math.sin(lean)); c.location = (0, 0, 0); put((mix(-1.2, .5, u), mix(-5.0, -5.6, u), mix(.75, 2.7, u ** 1.4)), (0, 0, mix(1.25, .9, u)), (0, 0, mix(.8, .1, f)), rad(mix(4, 0, u)))
    return mv
def shot3():
    """lights come on behind the brain"""
    world(.03); back("#2a0a14"); b = O.brain(None); b.location = (0, 0, 1.0); box(None, (0, 0, -1.2), (30, 14, .2), gloss("#0d0508", .16, 0), .002); on = [lamp((-3.4, 1.8, 2.2), (0, 0, 1), 1, (1, .32, .36), .6, 3), lamp((3.4, 1.8, 2.2), (0, 0, 1), 1, (.35, .85, .9), .6, 3), lamp((0, -3.8, 4.2), (0, 0, 1), 1, WARM, 2.4, 1.6), lamp((0, 4.4, 1), (0, 6, 1.2), 1, (1, .25, .3), 3, 3)]; pw = (900, 800, 330, 420); put = cam(56, 2.4); L = END - A2
    def mv(t): u = (t - A2) / L; [setattr(l.data, "energy", e * (.03 + .97 * smooth(clamp((t - A2 - d) / .16)) * (1 + .5 * math.exp(-max(0, t - A2 - d) * 7)))) for l, e, d in zip(on, pw, (.02, .16, .34, .30))]; b.rotation_euler = (0, 0, rad(mix(-62, -36, u))); e = 1 - (1 - u) ** 2; put((mix(.5, 0, e), mix(-4.6, -6.0, e), mix(1.3, 1.9, e)), (0, 0, mix(1.05, 1.42, e)), (0, -.8, 1.1), rad(mix(-4, 0, e)))
    return mv

if __name__ == "__main__":
    P = argparse.ArgumentParser(); P.add_argument("out"); P.add_argument("--every", type=int, default=1); P.add_argument("--scale", type=float, default=1); P.add_argument("--only", default="1,2,3"); a = P.parse_args(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    ed = [0, round(A1 * FPS), round(A2 * FPS), int(END * FPS) + 8]
    for i, f in enumerate((shot1, shot2, shot3)):
        if str(i + 1) not in a.only: continue
        todo = [n for n in range(ed[i], ed[i + 1], a.every) if not (out / f"{n:05d}.png").exists()]
        if not todo: continue
        T.reset(); t0 = time.time(); mv = f(); sc = bpy.context.scene; R = sc.render; R.engine = "CYCLES"; R.resolution_x, R.resolution_y = int(648 * a.scale) // 2 * 2, int(1152 * a.scale) // 2 * 2; R.use_persistent_data = True; R.image_settings.file_format = "PNG"; c = sc.cycles; c.samples = 12; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 5; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.caustics_reflective = c.caustics_refractive = False; sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = 0
        if i == 1: R.use_motion_blur = False
        for n in todo: mv(n / FPS); R.filepath = str(out / f"{n:05d}.png"); bpy.ops.render.render(write_still=True)
        print("DONE shot", i + 1, len(todo), round((time.time() - t0) / len(todo), 2), "s each", flush=True)
