"""The film-like opening: the Taj at dusk across its pool, and a SOLD board that crashes down in front of it.
blender-python opening.py OUT_DIR [--every n] [--scale .4]"""
import sys, pathlib, json, argparse, time, math
import script
import things as O
from things import *
HERE = pathlib.Path(script.__file__).resolve().parent
_w = HERE / "audio/words.json"; WT = json.load(open(_w))["words"] if _w.exists() else None; at = lambda l, j=0: WT[str(l)][j][0]; FPS = 30
HIT, END = (at(1, 7) + .06, at(1, 9) - .06) if WT else (1.7, 3.0)
def aim(o, q): o.rotation_euler = (Vector(q) - o.location).to_track_quat("-Z", "Y").to_euler()
def lamp(loc, at_, e, c, size=.5, size2=None): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.color = c; l.shape = "RECTANGLE"; l.size = size; l.size_y = size2 or size; o = link(bpy.data.objects.new("l", l)); o.location = loc; aim(o, at_); return o
def sky():
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes["Background"]; tc, sp, cr = (nt.nodes.new(n) for n in ("ShaderNodeTexCoord", "ShaderNodeSeparateXYZ", "ShaderNodeValToRGB")); nt.links.new(tc.outputs["Generated"], sp.inputs[0]); nt.links.new(sp.outputs["Z"], cr.inputs[0]); nt.links.new(cr.outputs[0], bg.inputs[0]); e = cr.color_ramp.elements; e[0].position, e[0].color = 0, (1.0, .36, .10, 1); e[1].position, e[1].color = 1, (.02, .03, .09, 1)
    for q, c in ((.05, (.95, .30, .12, 1)), (.14, (.55, .16, .18, 1)), (.27, (.18, .08, .20, 1)), (.45, (.05, .045, .14, 1))): e.new(q).color = c
    bg.inputs[1].default_value = .85
def cypress(x, y, h, R): m = [cloth(c, .3) for c in ("#12301c", "#0d2616", "#183a22")]; o = lathe(None, [(0, 0), (.06, 0), (.07, .12), (.22, .22), (.27, .55), (.25, 1.0), (.17, 1.55), (.07, 2.0), (0, 2.15)], R.choice(m), (x, y, 0), 28); o.scale = (h, h, h * 1.05); [setattr(v.co, "x", v.co.x * R.uniform(.88, 1.12)) for v in o.data.vertices]
def shot():
    sky(); R = random.Random(4); t = O.taj(None); t.location = (0, 0, 0); gr, pv, red = cloth("#1d3a1c", .3), rock("#a08a70", "#7a6650", 4.), rock("#8a4a34", "#64301f", 4.); box(None, (0, -14, -.16), (60, 60, .2), gr, .01); box(None, (0, -15, -.05), (4.6, 22, .1), red, .01); [box(None, (k * 1.12, -15, .02), (.30, 22, .16), pv, .02) for k in (-1, 1)]; [box(None, (0, y, .02), (2.5, .30, .16), pv, .02) for y in (-4.1, -26)]
    wt = mat("#0b1a24", .035, 1.); nt = wt.node_tree; b = nt.nodes["Principled BSDF"]
    if not wt.get("w"): M._noise(nt, b, 5, .05, .02, 3, (1, .35, 1)); wt["w"] = 1
    box(None, (0, -15, .03), (1.96, 21.8, .05), wt, .002); [cypress(k * 1.85, -5.6 - i * 1.7, .78, R) for i in range(9) for k in (-1, 1)]; [cypress(k * (5 + R.random() * 5), R.uniform(-3, 5), R.uniform(1.2, 1.9), R) for k in (-1, 1) for _ in range(9)]
    bd = O.soldboard(None); S = .60; bd.scale = (S,) * 3; lamp((-16, -10, 6), (0, 0, 2.5), 5200, (1, .50, .22), 4, 4); lamp((12, -16, 9), (0, 0, 3), 2300, (.50, .56, 1), 5, 5); lamp((0, -34, 9), (0, 0, 2.5), 3000, (1, .74, .56), 7, 3); lamp((-2.4, -23.5, 4.4), (0, -18.4, .8), 150, (1, .80, .56), 1.2, 1.2)
    ms = mat("#c8d8ee", .06, 1.); dust = [(ball(None, (0, 0, -9), R.uniform(.010, .030), ms), R.uniform(-.95, .95), R.uniform(-.6, .3), R.uniform(.8, 2.6)) for _ in range(110)]        # a splash
    c = bpy.data.cameras.new("c"); c.lens = 45; c.sensor_fit = "VERTICAL"; c.sensor_height = 36; c.dof.use_dof = True; c.dof.aperture_fstop = 1.6; cm = link(bpy.data.objects.new("c", c)); bpy.context.scene.camera = cm
    def mv(tm):
        u = clamp(tm / END); e = 1 - (1 - u) ** 1.6; q = tm - HIT; cm.location = (mix(.7, .0, e), mix(-22.6, -24.6, e), mix(1.35, 1.75, e)); aim(cm, (0, 0, mix(4.0, 3.55, e))); k = .05 * math.exp(-q * 9) * (q > 0); cm.rotation_euler.rotate_axis("X", k * math.sin(q * 60) * .35); cm.rotation_euler.rotate_axis("Z", k * math.cos(q * 50) * .35); c.dof.focus_distance = mix(22, 8.5, smooth(clamp((q + .12) / .4)))
        f = clamp((-q) / .28); z = 6.5 * f ** 1.0 * (1 + f) / 2 if q < 0 else 0; bd.location = (0, -18.2, (z if q > -.28 else 30) - .02); bd.rotation_euler = (rad(-5) * math.exp(-max(0, q) * 6) * math.cos(max(0, q) * 24) * (q > 0), rad(7 * f) + rad(4) * math.exp(-max(0, q) * 7) * math.sin(max(0, q) * 28) * (q > 0), rad(-5))
        for o, x, y, v in dust: o.location = (x * (.9 + 1.2 * max(0, q)), -18.2 + y * (.3 + q), .02 + v * q - 2.6 * q * q) if 0 < q < 1 else (0, 0, -9)
    return mv

if __name__ == "__main__":
    P = argparse.ArgumentParser(); P.add_argument("out"); P.add_argument("--every", type=int, default=1); P.add_argument("--scale", type=float, default=1); P.add_argument("--at"); a = P.parse_args(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True); todo = [int(x) for x in a.at.split(",")] if a.at else range(0, int(END * FPS) + 8, a.every); todo = [n for n in todo if not (out / f"{n:05d}.png").exists()]
    T.reset(); t0 = time.time(); mv = shot(); sc = bpy.context.scene; R = sc.render; R.engine = "CYCLES"; R.resolution_x, R.resolution_y = int(648 * a.scale) // 2 * 2, int(1152 * a.scale) // 2 * 2; R.use_persistent_data = True; R.image_settings.file_format = "PNG"; c = sc.cycles; c.samples = 14; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 4; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; sc.view_settings.view_transform = "Standard"
    for n in todo: mv(n / FPS); R.filepath = str(out / f"{n:05d}.png"); bpy.ops.render.render(write_still=True)
    print("DONE opening", len(todo), round((time.time() - t0) / max(1, len(todo)), 2), "s each", flush=True)
