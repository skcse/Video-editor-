"""The ATM short's opening, one picture: a cash machine at night, straight from the front, so film.py can draw on its screen and slots.
At full size one unit is 400 pixels on the machine's front; its top is at y 740. blender-python opening.py OUT_DIR [--scale .4]"""
import sys, pathlib, math
import things as O
from things import *
def aim(o, q): o.rotation_euler = (Vector(q) - o.location).to_track_quat("-Z", "Y").to_euler()
def lamp(loc, at_, e, c, size=.5, size2=None): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.color = c; l.shape = "RECTANGLE"; l.size = size; l.size_y = size2 or size; o = link(bpy.data.objects.new("l", l)); o.location = loc; aim(o, at_); o.visible_camera = False; return o
def shot():
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.020, .030, .060, 1); R = random.Random(4); O.machine(None, 1.)
    [box(None, (-3.6 + i * .9 + (.45 if j % 2 else 0), .95, .22 + j * .44), (.885, .10, .425), gloss("#24406a" if (i * 3 + j) % 4 else "#2c4c7c", .22, .7), .012) for i in range(10) for j in range(16)]; box(None, (0, .92, 4.62), (2.9, .16, .14), glow("strip", "#bfe6ff", 9.), .02); box(None, (0, 0, -.05), (12, 8, .1), gloss("#20262f", .12, .8), .01)
    for s in (-1, 1): box(None, (s * 1.78, .55, 2.2), (.06, .9, 4.6), gloss("#9fc4e8", .08, .9), .01); box(None, (s * 1.78, .08, 2.2), (.08, .05, 4.6), metal(STEEL, .25), .01)
    lamp((-3.2, -5.6, 5.4), (0, -.6, 2.2), 260, (1, .86, .70), 1.6, 1.6); lamp((3.4, -4.6, 3.4), (0, -.6, 2.), 120, (.50, .72, 1), 1.2, 2.4); lamp((0, -.6, 5.2), (0, .3, 2.6), 130, (.70, .88, 1), 2.4, .4); lamp((0, -6, 1.0), (0, -.7, 1.4), 60, (.80, .88, 1), 2., 1.)
    c = bpy.data.cameras.new("c"); D = 12.; c.sensor_fit = "VERTICAL"; c.sensor_height = 36; c.lens = 36 * D / (1920 / 400); c.dof.use_dof = True; c.dof.focus_distance = D; c.dof.aperture_fstop = 1.4; cm = link(bpy.data.objects.new("c", c)); z = 3.60 - (960 - 740) / 400; cm.location = (0, -.78 - D, z); cm.rotation_euler = (pi / 2, 0, 0); bpy.context.scene.camera = cm; return cm
if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); s_ = float(sys.argv[sys.argv.index("--scale") + 1]) if "--scale" in sys.argv else 1.
    T.reset(); shot(); sc = bpy.context.scene; R = sc.render; R.engine = "CYCLES"; R.resolution_x, R.resolution_y = int(1080 * s_) // 2 * 2, int(1920 * s_) // 2 * 2; R.image_settings.file_format = "PNG"; c = sc.cycles; c.samples = 64 if s_ == 1 else 20; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 6; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; sc.view_settings.view_transform = "Standard"; R.filepath = str((out / "00000.png").resolve()); bpy.ops.render.render(write_still=True); print("DONE opening")
