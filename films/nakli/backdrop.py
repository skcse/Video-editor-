"""One blurred picture of a kirana counter at night, upright, to stand behind the phone. blender-python backdrop.py OUT.png [--scale .4]"""
import sys, pathlib, runpy
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(ROOT / "upi-long"))
import opening as Q
from opening import *
T.reset(); mv = Q.shot(); mv(0); hid = [o for o in bpy.data.objects if o.type == "MESH" and any(m and m.name.startswith(("pay", "done")) for m in getattr(o.data, "materials", []))]
sc = bpy.context.scene; c = sc.camera; c.location = (.2, -9.0, 3.3); aim(c, (.2, 0, 2.6)); c.data.lens = 44; c.data.dof.focus_distance = 5.2; c.data.dof.aperture_fstop = .55
for o in bpy.data.objects:
    if o.location.y < -1.0 and o.type == "EMPTY": [setattr(k, "hide_render", True) for k in (o, *o.children_recursive)]
s_ = float(sys.argv[sys.argv.index("--scale") + 1]) if "--scale" in sys.argv else 1.; R = sc.render; R.engine = "CYCLES"; R.resolution_x, R.resolution_y = int(1080 * s_), int(1920 * s_); R.image_settings.file_format = "PNG"; k = sc.cycles; k.samples = 40; k.use_denoising = True; k.denoiser = "OPENIMAGEDENOISE"; k.max_bounces = 5; k.sample_clamp_indirect = 4; sc.view_settings.view_transform = "Standard"; R.filepath = str(pathlib.Path(sys.argv[1]).resolve()); bpy.ops.render.render(write_still=True); print("DONE backdrop")
