"""The film-like opening: a note with 14 zeros hangs in the evening air, then drops on a barrow full of the same.
blender-python opening.py OUT_DIR [--every n] [--scale .4] [--at 0,30]"""
import sys, pathlib, json, argparse, time, math
import script
import things as O
from things import *
HERE = pathlib.Path(script.__file__).resolve().parent
_w = HERE / "audio/words.json"; WT = json.load(open(_w))["words"] if _w.exists() else None; at = lambda l, j=0: WT[str(l)][j][0]; FPS = 30
DROP, END = (at(1, 5) - .10, at(1, 11) - .06) if WT else (1.75, 2.75)
def aim(o, q): o.rotation_euler = (Vector(q) - o.location).to_track_quat("-Z", "Y").to_euler()
def lamp(loc, at_, e, c, size=.5, size2=None): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.color = c; l.shape = "RECTANGLE"; l.size = size; l.size_y = size2 or size; o = link(bpy.data.objects.new("l", l)); o.location = loc; aim(o, at_); return o
def sky():
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes["Background"]; tc, sp, cr = (nt.nodes.new(n) for n in ("ShaderNodeTexCoord", "ShaderNodeSeparateXYZ", "ShaderNodeValToRGB")); nt.links.new(tc.outputs["Generated"], sp.inputs[0]); nt.links.new(sp.outputs["Z"], cr.inputs[0]); nt.links.new(cr.outputs[0], bg.inputs[0]); e = cr.color_ramp.elements; e[0].position, e[0].color = 0, (1.0, .52, .16, 1); e[1].position, e[1].color = 1, (.01, .05, .10, 1)
    for q, c in ((.05, (1.0, .46, .14, 1)), (.13, (.80, .34, .16, 1)), (.25, (.22, .24, .26, 1)), (.42, (.03, .12, .19, 1))): e.new(q).color = c
    bg.inputs[1].default_value = .85
def ground():
    n = 110; vs = [((i / n - .5) * 60, k / n * 62 - 14, .10 * mn.noise(Vector((i * .31, k * .33, 0))) + .035 * mn.noise(Vector((i * 1.3, k * 1.4, 2)))) for k in range(n + 1) for i in range(n + 1)]; mesh(None, vs, [(k * (n+1) + i, k * (n+1) + i + 1, (k+1) * (n+1) + i + 1, (k+1) * (n+1) + i) for k in range(n) for i in range(n)], rock("#a4502a", "#6e2f18", .8))
def grass(x, y, s, R, ms):
    vs, fs = [], []
    for _ in range(34): a, l, b = R.uniform(0, 6.28), s * R.uniform(.5, 1), R.uniform(.1, .55); dx, dy = math.cos(a) * b * l, math.sin(a) * b * l; ox, oy = x + R.uniform(-.12, .12) * s, y + R.uniform(-.12, .12) * s; w = .014 * s; i = len(vs); vs += [(ox - w, oy, 0), (ox + w, oy, 0), (ox + dx * .45 + w * .7, oy + dy * .45, l * .62), (ox + dx * .45 - w * .7, oy + dy * .45, l * .62), (ox + dx, oy + dy, l)]; fs += [(i, i + 1, i + 2, i + 3), (i + 3, i + 2, i + 4)]
    mesh(None, vs, fs, R.choice(ms), False)
def tree(x, y, s):
    """a flat-topped thorn tree"""
    b, lf = cloth("#2a1a12", .1), [cloth("#26381a", .3), cloth("#1c2c14", .3)]; R = random.Random(int(x * 10)); curve(None, [(x, y, 0), (x + .1 * s, y, .9 * s), (x - .05 * s, y, 1.7 * s)], .07 * s, b)
    for i in range(6): a = i / 6 * 6.28; curve(None, [(x, y, 1.2 * s), (x + math.cos(a) * .5 * s, y + math.sin(a) * .4 * s, 1.8 * s), (x + math.cos(a) * 1.1 * s, y + math.sin(a) * .9 * s, 2.15 * s)], .03 * s, b)
    for _ in range(70): a, d = R.uniform(0, 6.28), R.random() ** .5 * 1.6; o = ball(None, (x + math.cos(a) * d * s, y + math.sin(a) * d * .8 * s, (2.25 + R.uniform(-.06, .14) - .10 * d) * s), .22 * s * R.uniform(.7, 1.2), R.choice(lf)); o.scale = (o.scale[0] * 1.5, o.scale[1] * 1.3, o.scale[2] * .40)
def shot():
    sky(); R = random.Random(7); ground(); r1 = O.rocks(None); r1.location = (-3.3, 9.5, -.1); r1.scale = (1.75,) * 3; r2 = O.rocks(None); r2.location = (6.4, 17, -.1); r2.scale = (2.1,) * 3; r2.rotation_euler = (0, 0, 2.2); tree(4.6, 13, 1.5); tree(-9.5, 20, 2.0); tree(12, 26, 2.2)
    ms = [cloth(c, .3) for c in ("#c79a4a", "#a8782e", "#d9b566")]; [grass(x, y, s, R, ms) for x, y, s in [(R.uniform(-7, 7), R.uniform(1.2, 14), R.uniform(.35, .75)) for _ in range(120)] + [(-1.9, -1.5, .45), (1.8, -1.1, .5), (-2.3, .2, .6), (2.4, .3, .55), (1.2, -2.2, .35)]]
    b = O.wheelbarrow(None, True); b.rotation_euler = (0, 0, rad(-152)); b.location = (.15, .3, 0); [O.bundle(None, .78, .17, c, l, q) for c, l, q in (("#b3231f", (-1.15, -1.0, .06), (0, 0, .5)), ("#1f4f8a", (1.15, -1.25, .05), (0, 0, -.7)), ("#e0a020", (.55, -1.7, .05), (0, 0, .2)))]
    lamp((-9, 7, 5.5), (0, .3, 1.2), 2600, (1, .50, .20), 3, 3); lamp((6, -7, 6), (0, 0, 1.6), 620, (.62, .80, 1), 4, 4); lamp((-2.5, -9, 5.0), (0, 0, 2.0), 390, (1, .86, .70), 4, 3); lamp((8, 16, 8), (-1, 10, 2), 2600, (1, .56, .28), 4, 4)
    nt_, wave = O.note3(None); c = bpy.data.cameras.new("c"); c.lens = 45; c.sensor_fit = "VERTICAL"; c.sensor_height = 36; c.dof.use_dof = True; c.dof.aperture_fstop = 1.2; cm = link(bpy.data.objects.new("c", c)); bpy.context.scene.camera = cm; S0, S1 = .46, .46
    def mv(tm):
        u = inout_(clamp((tm - DROP) / (END - DROP - .12))); v = clamp(tm / DROP); cm.location = (mix(.0, .55, u) + .05 * math.sin(tm), mix(-6.35 + .22 * v, -8.4, u), mix(3.02, 2.35, u)); aim(cm, (0, 0, mix(3.13, 2.00, u)))
        q = clamp((tm - DROP) / (END - DROP - .22)); k = q * q * (3 - 2 * q); x = .20 * math.sin(k * 7.2) * (1 - k); z = mix(2.94, 2.06, k); nt_.scale = (S0,) * 3; nt_.location = (x + .02 * math.sin(tm * 2), mix(-3.35, -.35, k), z + .015 * math.sin(tm * 3.1)); nt_.rotation_euler = (rad(mix(-3, -62, smooth(k)) + 14 * math.sin(k * 9) * (1 - k)), rad(2.5 * math.sin(tm * 2.3) + 24 * math.sin(k * 7.2 + .4) * (1 - k) * (k > 0)), rad(mix(4 - 6 * v, 12, k))); wave(tm * 5.2, .085, .10 - .05 * k); c.dof.focus_distance = max(.5, (Vector(nt_.location) - cm.location).length)
    return mv
def inout_(u): return u * u * u * (u * (6 * u - 15) + 10)

if __name__ == "__main__":
    P = argparse.ArgumentParser(); P.add_argument("out"); P.add_argument("--every", type=int, default=1); P.add_argument("--scale", type=float, default=1); P.add_argument("--at"); a = P.parse_args(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True); todo = [int(x) for x in a.at.split(",")] if a.at else range(0, int(END * FPS) + 8, a.every); todo = [n for n in todo if not (out / f"{n:05d}.png").exists()]
    T.reset(); t0 = time.time(); mv = shot(); sc = bpy.context.scene; R = sc.render; R.engine = "CYCLES"; R.resolution_x, R.resolution_y = int(648 * a.scale) // 2 * 2, int(1152 * a.scale) // 2 * 2; R.use_persistent_data = True; R.image_settings.file_format = "PNG"; c = sc.cycles; c.samples = 14; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 4; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; sc.view_settings.view_transform = "Standard"
    for n in todo: mv(n / FPS); R.filepath = str(out / f"{n:05d}.png"); bpy.ops.render.render(write_still=True)
    print("DONE opening", len(todo), round((time.time() - t0) / max(1, len(todo)), 2), "s each", flush=True)
