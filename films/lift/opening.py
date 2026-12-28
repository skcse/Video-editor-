"""The film-like opening: a lift hangs in its shaft, the ropes snap, and it drops away into the dark.
blender-python opening.py OUT_DIR [--every n] [--scale .4] [--at 0,30]"""
import sys, pathlib, json, argparse, time, math
import script
import things as O
from things import *
from models import _new
HERE = pathlib.Path(script.__file__).resolve().parent
_w = HERE / "audio/words.json"; WT = json.load(open(_w))["words"] if _w.exists() else None; at = lambda l, j=0: WT[str(l)][j][0]; FPS = 30
HIT, END = (at(1, 3) + .06, at(2, 0) - .06) if WT else (1.1, 3.2)
def aim(o, q): o.rotation_euler = (Vector(q) - o.location).to_track_quat("-Z", "Y").to_euler()
def lamp(loc, at_, e, c, size=.5, size2=None, p=None): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.color = c; l.shape = "RECTANGLE"; l.size = size; l.size_y = size2 or size; o = link(bpy.data.objects.new("l", l), p); o.location = loc; aim(o, at_); return o
def frayed(p, pts, r, m, up=False):
    """a broken rope: strands twisted together that open out at the free end"""
    n = len(pts); K = 6
    for k in range(K):
        a0 = k / K * 2 * pi; q = []
        for i, v in enumerate(pts): t = i / (n - 1); w = r * .62 * (1 + 4.5 * max(0, t - .72) ** 1.3 * 3); a = a0 + i * 1.15; q.append((v[0] + w * math.cos(a), v[1] + w * math.sin(a), v[2] + .3 * w * math.sin(a * 2)))
        curve(p, q, r * .42, m)
def shot():
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.0015, .0025, .005, 1); R = random.Random(3)
    con, con2, st = rock("#7c8088", "#50545c", 1.1), rock("#5c6068", "#3a3e46", 1.3), metal("#aab0ba", .28); F = 3.7; lo, hi = -13, 4; warm, cold, red = glow("w1", "#ffc27a", 5.), glow("c1", "#bfe0ff", 9.), glow("r1", "#ff4a30", 7.)
    for k in range(lo, hi):                      # floor by floor
        z = k * F; box(None, (0, 1.62, z + F/2), (4.2, .3, F), con, .01); [box(None, (x * 2.05, .1, z + F/2), (.3, 3.2, F), con, .01) for x in (-1, 1)]; box(None, (0, 1.40, z + .02), (3.8, .24, .22), con2, .02); [box(None, (x * 1.86, .1, z + .02), (.18, 3.1, .22), con2, .02) for x in (-1, 1)]; box(None, (0, 1.46, z + 1.42), (1.5, .06, 2.4), st, .01); box(None, (0, 1.42, z + 1.42), (.03, .04, 2.4), warm, .002); [box(None, (x * .80, 1.42, z + 1.42), (.09, .10, 2.5), con2, .01) for x in (-1, 1)]
        box(None, (-1.84, -.62, z + 2.4), (.07, .10, .85), cold, .01); words(None, str(20 + k), (1.17, 1.45, z + 2.75), .40, red, ex=.01, bev=0)
    for x in (-1, 1): ra = empty(None, (x * 1.62, .1, 0)); ra.rotation_euler = (0, 0, x * pi/2); O.rail(ra, lo * F, hi * F, st); [box(None, (x * 1.74, .1, k * F + F/2), (.22, .5, .12), con2, .01) for k in range(lo, hi)]
    cr = O.car(None); bpy.context.view_layer.update(); body = empty(None); [setattr(cr, "parent", body)]; l0 = lamp((0, -.1, 2.35), (0, -.1, 0), 60, (1, .80, .52), 1.2, 1.0, body); lamp((0, -1.5, 1.3), (0, -4, 1.0), 26, (1, .74, .46), 1.6, 2.0, body)
    steel = metal("#c8ced8", .26, .1); XS = (-.36, -.12, .12, .36); whole, low, up = empty(None), empty(body), empty(None); zc = 6.0
    for i, x in enumerate(XS):
        O.rope(whole, (x, 0, 3.0), (x, 0, 16), .050, 6, 4.)
        a = R.uniform(0, 6); frayed(low, [(x, 0, 3.0)] + [(x + (.10 + .30 * t) * t * math.sin(a + t * 5) * 1.6, (.10 + .30 * t) * t * math.cos(a + t * 4.4) * 1.6, 3.0 + 2.5 * t * (1 - .30 * t)) for t in np.linspace(.06, 1, 34)], .050, steel); a = R.uniform(0, 6)
        frayed(up, [(x, 0, 16)] + [(x + .75 * (1 - t) ** 2 * math.sin(a + t * 9), .75 * (1 - t) ** 2 * math.cos(a + t * 8), zc + .5 + (15 - zc) * t) for t in np.linspace(1, 0, 80)], .050, steel)
    sp = glow("sp", "#ffb040", 40.); S_ = [(ball(None, (0, 0, -90), R.uniform(.012, .034), sp), Vector((R.uniform(-3.4, 3.4), R.uniform(-4.2, 1.5), R.uniform(-1.5, 5.5))), R.choice(XS), R.uniform(.35, .95)) for _ in range(90)]; S2 = [(ball(None, (0, 0, -90), R.uniform(.010, .026), sp), R.choice((-1, 1)), R.uniform(-1.6, 1.6), R.uniform(0, 1), R.uniform(2.5, 6)) for _ in range(70)]
    lamp((2.6, -5.5, 9.5), (0, 0, 2.2), 620, (.62, .80, 1), 2.4, 2.4); lamp((-3.4, -6, 4.5), (0, 0, 1.4), 300, (1, .82, .62), 2, 3); fl = lamp((0, -1.2, zc), (0, .5, zc - 1.5), 0, (1, .70, .34), .6, .6)
    c = bpy.data.cameras.new("c"); c.lens = 40; c.sensor_fit = "VERTICAL"; c.sensor_height = 36; c.dof.use_dof = True; c.dof.aperture_fstop = 1.8; cm = link(bpy.data.objects.new("c", c)); bpy.context.scene.camera = cm
    def mv(tm):
        q = tm - HIT; f = max(0, q); z = -(1.2 * f + 6.2 * f * f); body.location = (.012 * math.sin(tm * 31) * (q < 0) * clamp(tm * 2), 0, z if q > 0 else -.03 * clamp(1 + q * 3) ** 2); body.rotation_euler = (0, rad(1.6) * math.sin(f * 9) * math.exp(-f * 1.5) * (q > 0), 0)
        on = q < 0; whole.location = (0, 0, 0 if on else 200); low.location = (0, 0, 200 if on else 0); up.location = (0, 0, 200 if on else 3.2 * (1 - math.exp(-f * 5))); up.rotation_euler = (.05 * math.sin(f * 22) * math.exp(-f * 3), .06 * math.sin(f * 19) * math.exp(-f * 3), 0); whole.rotation_euler = (0, 0, .02 * math.sin(tm * 40) * clamp(1 + q * 2.5) * on)
        fl.data.energy = 900 * math.exp(-f * 11) * (q > 0)
        for o, v, x, life in S_: o.location = (Vector((x, 0, zc)) + v * f * math.exp(-f * .8) - Vector((0, 0, 7 * f * f))) if 0 < q < life else (0, 0, -90)
        for o, s, y, ph, v in S2: u = (f * 2.6 + ph) % 1; o.location = (s * (1.42 - .5 * u), .1 + y * .2 * u, z + (.2 if ph > .5 else 2.8) + v * u * .9) if q > .10 else (0, 0, -90)
        k = smooth(clamp(f / 1.5)); u = clamp(tm / END); cm.location = (mix(1.75, 1.15, k), mix(-6.7 + .35 * u, -4.4, k), mix(6.5, 5.6, k)); dz = max(z, -34) * .62; aim(cm, (mix(0, 0, k), .0, 2.25 + dz)); c.dof.focus_distance = (Vector((0, -.6, 1.6 + max(z, -14))) - cm.location).length
        e = .05 * math.exp(-f * 8) * (q > 0); cm.rotation_euler.rotate_axis("X", e * math.sin(q * 70)); cm.rotation_euler.rotate_axis("Z", e * math.cos(q * 60))
    return mv

if __name__ == "__main__":
    P = argparse.ArgumentParser(); P.add_argument("out"); P.add_argument("--every", type=int, default=1); P.add_argument("--scale", type=float, default=1); P.add_argument("--at"); a = P.parse_args(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True); todo = [int(x) for x in a.at.split(",")] if a.at else range(0, int(END * FPS) + 8, a.every); todo = [n for n in todo if not (out / f"{n:05d}.png").exists()]
    T.reset(); t0 = time.time(); mv = shot(); sc = bpy.context.scene; R = sc.render; R.engine = "CYCLES"; R.resolution_x, R.resolution_y = int(648 * a.scale) // 2 * 2, int(1152 * a.scale) // 2 * 2; R.use_persistent_data = True; R.image_settings.file_format = "PNG"; c = sc.cycles; c.samples = 14; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 4; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; sc.view_settings.view_transform = "Standard"
    for n in todo: mv(n / FPS); R.filepath = str(out / f"{n:05d}.png"); bpy.ops.render.render(write_still=True)
    print("DONE opening", len(todo), round((time.time() - t0) / max(1, len(todo)), 2), "s each", flush=True)
