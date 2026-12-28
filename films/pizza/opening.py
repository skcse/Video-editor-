"""The film-like opening: a hot pizza on a kitchen table at night, and gold coins raining on it like toppings.
blender-python opening.py OUT_DIR [--every n] [--scale .4] [--at 0,30]"""
import sys, pathlib, json, argparse, time, math
import script
import things as O
from things import *
from models import _new
HERE = pathlib.Path(script.__file__).resolve().parent
_w = HERE / "audio/words.json"; WT = json.load(open(_w))["words"] if _w.exists() else None; at = lambda l, j=0: WT[str(l)][j][0]; FPS = 30
RAIN, END = (at(1, 2) + .12, at(1, 6) - .04) if WT else (1.0, 2.6)
def aim(o, q): o.rotation_euler = (Vector(q) - o.location).to_track_quat("-Z", "Y").to_euler()
def lamp(loc, at_, e, c, size=.5, size2=None): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.color = c; l.shape = "RECTANGLE"; l.size = size; l.size_y = size2 or size; o = link(bpy.data.objects.new("l", l)); o.location = loc; aim(o, at_); return o
def shot():
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.030, .022, .035, 1); R = random.Random(11)
    wd = wood("#6e3a1a", "#2e1407", .32, (9, 1, 1)); [box(None, (0, -4.2 + i * 1.02, -.12), (16, 1.0, .2), wd, .025) for i in range(13)]; wall = cloth("#3a1f2a", .2); box(None, (0, 9.6, 3.5), (30, .2, 16), wall, .01)
    base = empty(None); base.location = (0, 0, .02); lathe(base, [(0, 0), (1.78, 0), (1.84, .04), (1.84, .10), (0, .10)], wood("#b9834a", "#855524", .5, (1, 9, 1)), seg=90); pz = O.pizza(base, 1); pz.location = (0, 0, .10); b2 = O.boxopen(None, 7, 100); b2.location = (1.55, 4.6, 0); b2.rotation_euler = (0, 0, rad(-16))
    for x, y, z, s, c in [(R.uniform(-5, 5), 9.3, R.uniform(1.2, 8.5), R.uniform(.07, .15), R.choice(((1, .62, .22), (1, .45, .16), (1, .80, .5)))) for _ in range(34)]:       # string lights, far out of focus
        m = mat("#ffb060", .5); k = f"glow{c}"
        if k not in T._m: g, nt, b = _new(k); b.inputs["Emission Color"].default_value = (*c, 1); b.inputs["Emission Strength"].default_value = 14
        ball(None, (x, y, z), s, T._m[k])
    gl = lathe(None, [(0, 0), (.42, 0), (.50, 1.35), (.46, 1.35), (.39, .08), (0, .08)], mat("#dff0f0", .03, 1.), (-1.95, 2.5, 0), 48); lathe(None, [(0, .09), (.385, .09), (.455, 1.05), (0, 1.05)], gloss("#5a1a08", .05), (-1.95, 2.5, 0), 48)
    for x, y, a in ((-1.75, -1.25, .5), (1.72, -.95, 2.2), (-1.95, .5, 1.4)): O.basil(None, x, y, .06, .42, a)
    lamp((-4.8, 6.9, 6.2), (0, 0, .2), 950, (1, .66, .34), 2.2, 2.2); lamp((5.2, -2.6, 3.8), (0, 0, .3), 330, (1, .48, .22), 1.4, 3); lamp((0, -7, 5.5), (0, 0, .3), 190, (.80, .86, 1), 5, 3); lamp((-.5, 8.5, 3.6), (0, 9.6, 3.5), 260, (1, .40, .24), 5, 3)
    src0 = O.btc(None); bpy.context.view_layer.update(); src = [o for o in src0.children_recursive if o.data]; C = []; n = 64
    for i in range(n):                           # each coin has a place to land; later ones land higher
        q = i / n; r_ = 1.30 * R.random() ** .6 * (1 - .25 * q); a = R.uniform(0, 6.28); e = empty(None); e.scale = (.265,) * 3
        for s in src: c = s.copy(); bpy.context.collection.objects.link(c); c.parent = e; c.matrix_local = src0.matrix_world.inverted() @ s.matrix_world
        x, y = r_ * math.cos(a), r_ * math.sin(a); C.append((e, x, y, .40 + .42 * q * max(0, 1 - r_ / 1.45) + .05 * R.random(), (-pi/2 + R.uniform(-.28, .28), R.uniform(-.28, .28), R.uniform(-.9, .9)), RAIN + .28 + (END - RAIN - .62) * q ** .8, R.uniform(-7, 7), R.uniform(-9, 9)))
    [bpy.data.objects.remove(o, do_unlink=True) for o in src]
    c = bpy.data.cameras.new("c"); c.lens = 50; c.sensor_fit = "VERTICAL"; c.sensor_height = 36; c.dof.use_dof = True; c.dof.aperture_fstop = 1.0; cm = link(bpy.data.objects.new("c", c)); bpy.context.scene.camera = cm
    def mv(tm):
        u = smooth(clamp(tm / END)); cm.location = (mix(-.55, .35, u), mix(-6.1, -7.5, u), mix(3.35, 4.0, u)); aim(cm, (0, .1, mix(1.30, 1.42, u))); c.dof.focus_distance = (Vector((0, -.35, .4)) - cm.location).length
        for e, x, y, z, rot, th, sx, sy in C:
            q = th - tm
            if q > .55: e.location = (0, 0, -30); continue
            f = max(0, q); hop = 0
            if q < 0: v = clamp(-q / .22); hop = .16 * 4 * v * (1 - v)
            e.location = (x, y - .12 * f, z + 2.6 * f + 10 * f * f + hop); k = f + (.05 * math.exp(q * 14) if q < 0 else .05); e.rotation_euler = (rot[0] + sx * f + .5 * math.exp(q * 16) * math.sin(q * 40) * (q < 0), rot[1] + sy * f, rot[2])
    return mv

if __name__ == "__main__":
    P = argparse.ArgumentParser(); P.add_argument("out"); P.add_argument("--every", type=int, default=1); P.add_argument("--scale", type=float, default=1); P.add_argument("--at"); a = P.parse_args(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True); todo = [int(x) for x in a.at.split(",")] if a.at else range(0, int(END * FPS) + 8, a.every); todo = [n for n in todo if not (out / f"{n:05d}.png").exists()]
    T.reset(); t0 = time.time(); mv = shot(); sc = bpy.context.scene; R = sc.render; R.engine = "CYCLES"; R.resolution_x, R.resolution_y = int(648 * a.scale) // 2 * 2, int(1152 * a.scale) // 2 * 2; R.use_persistent_data = True; R.image_settings.file_format = "PNG"; c = sc.cycles; c.samples = 14; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 4; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; sc.view_settings.view_transform = "Standard"
    for n in todo: mv(n / FPS); R.filepath = str(out / f"{n:05d}.png"); bpy.ops.render.render(write_still=True)
    print("DONE opening", len(todo), round((time.time() - t0) / max(1, len(todo)), 2), "s each", flush=True)
