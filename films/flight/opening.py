"""The flight short's opening: a table in an airport hall, a big window, a jet waiting in the fog. The sandwich and the money are put on the table by film.py.
blender-python opening.py OUT_DIR [--scale .4]      then python3 soften.py"""
import sys, pathlib, math
import things as O
from things import *
from models import _new
def aim(o, q): o.rotation_euler = (Vector(q) - o.location).to_track_quat("-Z", "Y").to_euler()
def lamp(loc, at_, e, c, size=.5, size2=None): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.color = c; l.shape = "RECTANGLE"; l.size = size; l.size_y = size2 or size; o = link(bpy.data.objects.new("l", l)); o.location = loc; aim(o, at_); o.visible_camera = False; return o
def wall(y, z0, z1, stops, e=1.):
    m, nt, b = _new(f"wall{y}"); g = nt.nodes.new("ShaderNodeTexCoord"); s = nt.nodes.new("ShaderNodeSeparateXYZ"); r = nt.nodes.new("ShaderNodeValToRGB"); q = nt.nodes.new("ShaderNodeEmission"); q.inputs["Strength"].default_value = e; nt.links.new(g.outputs["Generated"], s.inputs[0]); nt.links.new(s.outputs["Z"], r.inputs["Fac"]); nt.links.new(r.outputs[0], q.inputs["Color"]); nt.links.new(q.outputs[0], nt.nodes["Material Output"].inputs["Surface"]); k = r.color_ramp; k.elements[0].position, k.elements[0].color = stops[0]; k.elements[1].position, k.elements[1].color = stops[-1]
    for p, c in stops[1:-1]: x = k.elements.new(p); x.color = c
    mesh(None, [(-50, y, z0), (50, y, z0), (50, y, z1), (-50, y, z1)], [(0, 1, 2, 3)], m, False)
def shot():
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.060, .085, .13, 1); R = random.Random(5)
    wall(46, -6, 26, [(0, (.30, .36, .44, 1)), (.25, (.26, .34, .46, 1)), (.6, (.10, .17, .31, 1)), (1, (.03, .06, .15, 1))]); box(None, (0, 26, -4.1), (120, 44, .2), gloss("#5a6472", .35, .4), .01)
    j = O.jet(None, "#e8662a", 3.); j.scale = (1.75,) * 3; j.rotation_euler = (0, 0, rad(-158)); j.location = (.2, 15.5, -1.25)
    for i in range(34): x, y = R.uniform(-22, 22), R.uniform(24, 40); ball(None, (x, y, -3.7 + R.uniform(0, .2)), .10, glow(f"rw{i % 3}", ("#ffb04a", "#9ad0ff", "#ffe8b0")[i % 3], 30.))
    for x in (-13, 9, 17): box(None, (x, 34, 2), (.25, .25, 12), stone("#4a5462"), .02); [ball(None, (x + k * .5, 33.7, 8), .26, glow("mast", "#fff0c8", 40.)) for k in (-1, 0, 1)]
    fr = gloss("#1c2430", .3, .6); [box(None, (x, 5.6, 3), (.16, .22, 14), fr, .02) for x in (-4.6, -1.55, 1.55, 4.6)]; [box(None, (0, 5.6, z), (14, .20, .14), fr, .02) for z in (-1.4, 5.2)]; box(None, (0, 4.4, -3.2), (30, 12, .1), gloss("#3a3f4a", .10, .9), .01)
    for x in (-2.9, -1.45, 0, 1.45, 2.9): box(None, (x, 3.6, -2.05), (1.2, .16, 1.15), cloth("#27405e", .3), .08); box(None, (x, 3.2, -2.55), (1.2, .9, .16), cloth("#27405e", .3), .06)
    box(None, (0, .15, -.12), (9, 3.1, .24), wood("#7a4a2a", "#4a2814", .22, (9, 1, 1)), .04); box(None, (0, -1.42, -2.75), (12, .10, 5.2), gloss("#1c2836", .3, .5), .03); [box(None, (x, -1.49, -2.75), (.03, .04, 5.0), metal("#8a96a8", .3), .006) for x in (-3.0, -1.0, 1.0, 3.0)]
    lamp((-3.6, -4.0, 5.2), (0, 0, 0), 330, (1, .80, .56), 1.6, 1.6); lamp((3.8, -1.0, 4.2), (0, 0, 0), 130, (.60, .78, 1), 2., 2.); lamp((0, 9, 9), (0, 16, -1), 1500, (.75, .86, 1), 10., 6.); lamp((-9, 6, 4), (0, 15, -1), 900, (.85, .92, 1), 6., 6.)
    c = bpy.data.cameras.new("c"); c.lens = 45; c.dof.use_dof = True; c.dof.aperture_fstop = 1.4; cm = link(bpy.data.objects.new("c", c)); cm.location = (0, -10.2, 3.0); aim(cm, (0, 0, 2.02)); c.dof.focus_distance = 10.2; bpy.context.scene.camera = cm; return cm
if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); s_ = float(sys.argv[sys.argv.index("--scale") + 1]) if "--scale" in sys.argv else 1.
    T.reset(); shot(); sc = bpy.context.scene; R = sc.render; R.engine = "CYCLES"; R.resolution_x, R.resolution_y = int(1080 * s_) // 2 * 2, int(1920 * s_) // 2 * 2; R.image_settings.file_format = "PNG"; c = sc.cycles; c.samples = 64 if s_ == 1 else 20; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 6; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; sc.view_settings.view_transform = "Standard"; R.filepath = str((out / "00000.png").resolve()); bpy.ops.render.render(write_still=True); print("DONE opening")
