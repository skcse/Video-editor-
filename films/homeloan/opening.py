"""The home loan short's opening, one picture: the house at dusk, with its lights on. The chains and the lock are drawn over it by film.py.
blender-python opening.py OUT_DIR [--scale .4]"""
import sys, pathlib, math
import things as O
from things import *
def aim(o, q): o.rotation_euler = (Vector(q) - o.location).to_track_quat("-Z", "Y").to_euler()
def lamp(loc, at_, e, c, size=.5, size2=None): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.color = c; l.shape = "RECTANGLE"; l.size = size; l.size_y = size2 or size; o = link(bpy.data.objects.new("l", l)); o.location = loc; aim(o, at_); o.visible_camera = False; return o
def sky():
    """a dusk sky on a far wall: orange low down, deep blue above"""
    m, nt, b = _new("sky"); g = nt.nodes.new("ShaderNodeTexCoord"); s = nt.nodes.new("ShaderNodeSeparateXYZ"); r = nt.nodes.new("ShaderNodeValToRGB"); e = nt.nodes.new("ShaderNodeEmission"); e.inputs["Strength"].default_value = .75; nt.links.new(g.outputs["Generated"], s.inputs[0]); nt.links.new(s.outputs["Z"], r.inputs["Fac"]); nt.links.new(r.outputs[0], e.inputs["Color"]); nt.links.new(e.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
    q = r.color_ramp; q.elements[0].position = .0; q.elements[0].color = (.95, .32, .09, 1); q.elements[1].position = 1.; q.elements[1].color = (.012, .016, .055, 1)
    for p, c in ((.10, (.62, .15, .10, 1)), (.24, (.20, .06, .16, 1)), (.45, (.045, .035, .13, 1))): e_ = q.elements.new(p); e_.color = c
    E.L.curved if 0 else mesh(None, [(-40, 34, -.5), (40, 34, -.5), (40, 34, 26), (-40, 34, 26)], [(0, 1, 2, 3)], m, False)
def shot():
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.020, .026, .060, 1); sky(); R = random.Random(4); box(None, (0, 8, -.05), (90, 60, .10), gloss("#23262e", .20, .6), .01)
    [box(None, (0, y, .012), (90, .02, .01), stone("#15171c"), .002) for y in (-4.4, -2.9)]
    for i in range(46): x = R.uniform(-15, 15); y = R.uniform(15, 30); ball(None, (x, y, R.uniform(.3, 1.) * (y * .16)), R.uniform(.05, .10), glow(f"bk{i % 4}", ("#ffb45a", "#ffd9a0", "#ff7a4a", "#9ac4ff")[i % 4], 26.))
    for i in range(22): x = -16 + i * 1.5 + R.uniform(-.3, .3); h = R.uniform(1.6, 4.6); box(None, (x, 27 + R.uniform(-2, 2), h / 2), (1.3, 1.2, h), stone("#1a1420", .9), .02)
    h = O.house(None, 5.2); h.rotation_euler = (0, 0, rad(-13)); h.location = (0, .4, 0)
    lamp((-6.5, -7.5, 6.5), (0, 0, 1.6), 620, (1, .80, .60), 3., 3.); lamp((7.0, -2.0, 5.0), (0, 0, 2.0), 520, (.45, .60, 1), 2., 4.); lamp((-3.5, 7.5, 6.0), (0, 0, 2.6), 760, (1, .50, .28), 5., 2.); lamp((0, -9, 2.4), (0, 0, 1.4), 120, (1, .9, .8), 3., 3.)
    c = bpy.data.cameras.new("c"); c.lens = 45; c.dof.use_dof = True; c.dof.aperture_fstop = 1.6; cm = link(bpy.data.objects.new("c", c)); cm.location = (0, -13.6, 2.6); aim(cm, (0, 0, 3.55)); c.dof.focus_distance = 13.0; bpy.context.scene.camera = cm; return cm
if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); s_ = float(sys.argv[sys.argv.index("--scale") + 1]) if "--scale" in sys.argv else 1.
    T.reset(); shot(); sc = bpy.context.scene; R = sc.render; R.engine = "CYCLES"; R.resolution_x, R.resolution_y = int(1080 * s_) // 2 * 2, int(1920 * s_) // 2 * 2; R.image_settings.file_format = "PNG"; c = sc.cycles; c.samples = 64 if s_ == 1 else 20; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 6; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; sc.view_settings.view_transform = "Standard"; R.filepath = str((out / "00000.png").resolve()); bpy.ops.render.render(write_still=True); print("DONE opening")
