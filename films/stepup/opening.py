"""The step-up SIP short's opening, one picture: a stone ledge on a roof at sunrise. The two trees are put on it by film.py.
blender-python opening.py OUT_DIR [--scale .4]"""
import sys, pathlib, math
import things as O
from things import *
from models import _new
def aim(o, q): o.rotation_euler = (Vector(q) - o.location).to_track_quat("-Z", "Y").to_euler()
def lamp(loc, at_, e, c, size=.5, size2=None): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.color = c; l.shape = "RECTANGLE"; l.size = size; l.size_y = size2 or size; o = link(bpy.data.objects.new("l", l)); o.location = loc; aim(o, at_); o.visible_camera = False; return o
def sky():
    m, nt, b = _new("sky"); g = nt.nodes.new("ShaderNodeTexCoord"); s = nt.nodes.new("ShaderNodeSeparateXYZ"); r = nt.nodes.new("ShaderNodeValToRGB"); e = nt.nodes.new("ShaderNodeEmission"); e.inputs["Strength"].default_value = .95; nt.links.new(g.outputs["Generated"], s.inputs[0]); nt.links.new(s.outputs["Z"], r.inputs["Fac"]); nt.links.new(r.outputs[0], e.inputs["Color"]); nt.links.new(e.outputs[0], nt.nodes["Material Output"].inputs["Surface"]); q = r.color_ramp; q.elements[0].position = .0; q.elements[0].color = (1., .55, .18, 1); q.elements[1].position = 1.; q.elements[1].color = (.02, .07, .20, 1)
    for p, c in ((.22, (1., .38, .14, 1)), (.42, (.46, .17, .22, 1)), (.66, (.09, .11, .28, 1))): e_ = q.elements.new(p); e_.color = c
    mesh(None, [(-40, 34, -9), (40, 34, -9), (40, 34, 22), (-40, 34, 22)], [(0, 1, 2, 3)], m, False)
def shot():
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.10, .08, .10, 1); sky(); R = random.Random(9); st = stone("#a88a6c", .7)
    [box(None, (i * 1.62 + .1, 0, -.20), (1.60, 2.6, .40), stone(("#b09070", "#a4866a", "#b89a7a")[i % 3], .7), .03) for i in range(-6, 7)]; box(None, (0, -.05, -1.7), (24, 2.2, 2.6), stone("#8a6a52", .85), .02); ball(None, (3.0, 32.5, 2.4), 1.7, glow("sun", "#ffdf9a", 5.))
    for i in range(60): x = -26 + i * .9 + R.uniform(-.3, .3); h = R.uniform(1.5, 7.5); y = 22 + R.uniform(0, 7); box(None, (x, y, -9 + h / 2 + 3), (R.uniform(.7, 1.5), 1.2, h + 4), stone(R.choice(("#4a3040", "#5a3a44", "#3c2a3c")), .9), .02)
    for i in range(70): ball(None, (R.uniform(-14, 14), R.uniform(18, 21), R.uniform(-6, .6)), R.uniform(.05, .09), glow(f"bk{i % 3}", ("#ffb45a", "#ffe0a8", "#ff8a4a")[i % 3], 16.))
    lamp((5.0, 5.5, 4.2), (0, 0, 0), 620, (1, .66, .36), 3., 2.); lamp((-5, -6, 6), (0, 0, 0), 420, (.80, .86, 1), 4., 4.); lamp((0, -8, 3), (0, 0, -.6), 160, (1, .9, .8), 4., 3.)
    c = bpy.data.cameras.new("c"); c.lens = 45; c.dof.use_dof = True; c.dof.aperture_fstop = 1.2; cm = link(bpy.data.objects.new("c", c)); cm.location = (0, -10.6, 2.35); aim(cm, (0, 0, 1.95)); c.dof.focus_distance = 10.5; bpy.context.scene.camera = cm; return cm
if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); s_ = float(sys.argv[sys.argv.index("--scale") + 1]) if "--scale" in sys.argv else 1.
    T.reset(); shot(); sc = bpy.context.scene; R = sc.render; R.engine = "CYCLES"; R.resolution_x, R.resolution_y = int(1080 * s_) // 2 * 2, int(1920 * s_) // 2 * 2; R.image_settings.file_format = "PNG"; c = sc.cycles; c.samples = 64 if s_ == 1 else 20; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 6; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; sc.view_settings.view_transform = "Standard"; R.filepath = str((out / "00000.png").resolve()); bpy.ops.render.render(write_still=True); print("DONE opening")
