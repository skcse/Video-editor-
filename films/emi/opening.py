"""The film-like opening: a phone on a shop counter, "0% byaaj"... and a hidden pipe that carries coins down to the bank's safe.
blender-python opening.py OUT_DIR [--every n] [--scale .4] [--at 0,30]"""
import sys, pathlib, json, argparse, time, math
import script
import things as O
from things import *
from models import _new
HERE = pathlib.Path(script.__file__).resolve().parent
_w = HERE / "audio/words.json"; WT = json.load(open(_w))["words"] if _w.exists() else None; at = lambda l, j=0: WT[str(l)][j][0]; FPS = 30
DIP, END = (at(1, 5) - .22, at(1, 10) + .23) if WT else (1.7, 3.6)
def aim(o, q): o.rotation_euler = (Vector(q) - o.location).to_track_quat("-Z", "Y").to_euler()
def lamp(loc, at_, e, c, size=.5, size2=None): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.color = c; l.shape = "RECTANGLE"; l.size = size; l.size_y = size2 or size; o = link(bpy.data.objects.new("l", l)); o.location = loc; aim(o, at_); return o
def smoothpath(P, n=26):
    """a rounded line through the corner points (x, z), evenly spaced"""
    Q = []
    for i, p in enumerate(P):
        p = np.array(p, float)
        if 0 < i < len(P) - 1: a, c = np.array(P[i-1], float), np.array(P[i+1], float); la, lc = np.linalg.norm(a - p), np.linalg.norm(c - p); r = min(.42, la * .48, lc * .48); s, e = p + (a - p) / la * r, p + (c - p) / lc * r; Q += [(1 - t) ** 2 * s + 2 * t * (1 - t) * p + t * t * e for t in np.linspace(0, 1, 12)]
        else: Q.append(p)
    Q = np.array(Q); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; S = np.linspace(0, d[-1], int(d[-1] * n)); return np.c_[np.interp(S, d, Q[:, 0]), np.interp(S, d, Q[:, 1])], d[-1]
def shot():
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.022, .016, .030, 1); br, cu = metal(BRASS, .22), metal("#d8793a", .24, .04)
    mb, wd, wall, vel = rock("#e8dcc8", "#b8a488", 1.2), wood("#6a2f18", "#33140a", .32, (9, 1, 1)), cloth("#3a1840", .3), cloth("#5a1230", 1., .9)
    box(None, (0, .2, 2.14), (9, 3.0, .22), mb, .04); box(None, (0, -1.28, 1.98), (9, .10, .12), br, .02); box(None, (0, 1.25, -1.4), (9, .1, 7), wd, .01); [box(None, (x, 1.17, -1.4), (.10, .08, 7), wood("#8a4322", "#4c1f0e", .3, (1, 1, 9)), .02) for x in np.arange(-3.6, 3.7, 1.2)]; box(None, (0, 0, -4.62), (9, 3.4, .22), wood("#4a2412", "#200d05", .4, (9, 1, 1)), .02); box(None, (0, 4.6, 6.5), (22, .1, 9), wall, .01)
    R = random.Random(5)                         # shop lights, far out of focus
    for _ in range(26):
        c = R.choice(((1, .62, .22), (1, .32, .52), (.55, .45, 1))); k = f"bk{c}"
        if k not in T._m: g, nt, b = _new(k); b.inputs["Emission Color"].default_value = (*c, 1); b.inputs["Emission Strength"].default_value = 12
        ball(None, (R.uniform(-4.5, 4.5), 4.4, R.uniform(2.8, 8.4)), R.uniform(.08, .17), T._m[k])
    st = empty(None, (0, 0, 2.25)); lathe(st, [(0, 0), (.80, 0), (.82, .04), (.76, .12), (0, .12)], vel, seg=80); ring(st, (0, 0, .05), .82, .022, br, (0, 0, 0)); ph = O.phone(None, 1.0); ph.location = (0, .02, 3.42); ph.rotation_euler = (rad(-5), 0, 0); cd = empty(None, (.90, -.36, 2.25)); cd.scale = (.80,) * 3; cd.rotation_euler = (0, 0, rad(-14)); q = empty(cd, (0, 0, .36)); q.rotation_euler = (rad(-14), 0, 0); box(q, (0, 0, 0), (.86, .03, .70), cloth("#fff6e2", .05, .7), .01); words(q, "0%", (0, -.022, .09), .36, gloss("#c81e2a", .3), ex=.004); words(q, "BYAAJ", (0, -.022, -.20), .17, gloss("#2a1240", .3), ex=.004)
    P_, L_ = smoothpath([(0, 2.02), (0, 1.35), (1.02, .95), (1.02, .45), (-1.02, -.05), (-1.02, -.60), (0, -.98), (0, -1.90)]); T_ = np.gradient(P_, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; r_ = .27
    for nx, y in ((1, 0), (-1, 0), (.62, .80), (-.62, .80)): curve(None, [(p[0] + r_ * nx * t[1], r_ * y, p[1] - r_ * nx * t[0]) for p, t in zip(P_, T_)], .030 if y == 0 else .022, cu)
    for i in range(4, len(P_) - 8, 17): e = empty(None, (P_[i][0], 0, P_[i][1])); e.rotation_mode = "QUATERNION"; e.rotation_quaternion = Vector((T_[i][0], 0, T_[i][1])).to_track_quat("Z", "Y"); ring(e, (0, 0, 0), r_, .024, br, (0, 0, 0))
    lathe(None, [(.30, 0), (.40, 0), (.40, .10), (.30, .10)], br, (0, 0, 1.94), 48); sf = O.safe(None, 0, "BANK", True); sf.location = (0, .05, -4.42); O.heapof(150, 0, -.15, -4.20, 1.75, 1.05, 1.25, 3, .27)
    n = 15; C = O.copies(n, lambda i: ((0, 0, 50), (0, 0, 0)), .225); F = O.copies(12, lambda i: ((0, 0, 50), (0, 0, 0)), .225)
    lamp((-3.6, -5.5, 6.4), (0, 0, 3.4), 420, (1, .86, .72), 2.6, 2.6); lamp((3.8, 1.8, 5.6), (0, 0, 3.4), 300, (1, .40, .62), 1.2, 3.); lamp((-3.0, -5.0, 1.0), (0, 0, -.6), 330, (1, .76, .48), 2.4, 3.); lamp((3.2, -4.2, -1.6), (0, 0, -3.0), 240, (.62, .74, 1), 2., 3.); lamp((0, -1.15, 1.7), (0, 0, -1.5), 60, (1, .72, .36), 1.8, .3); lamp((0, -.55, -2.1), (0, 0, -3.6), 34, (1, .80, .48), 1.2, .6)
    c = bpy.data.cameras.new("c"); c.lens = 45; c.sensor_fit = "VERTICAL"; c.sensor_height = 36; c.dof.use_dof = True; c.dof.aperture_fstop = 1.6; cm = link(bpy.data.objects.new("c", c)); bpy.context.scene.camera = cm; S = np.linspace(0, L_, len(P_)); g = 5.4
    def mv(tm):
        for i, e in enumerate(C):                # rolling down the pipe, evenly spaced, for ever
            s = (tm * 2.7 + i * L_ / n) % L_; x, z = np.interp(s, S, P_[:, 0]), np.interp(s, S, P_[:, 1]); e.location = (x, -.01, z); e.rotation_euler = (0, -s / .225 * (1 if i % 2 else 1), 0)
        for i, e in enumerate(F): q = ((tm * 2.7 / L_ * 30 + i) % 12) / 12 * .62; z = -1.9 - 1.2 * q - g * q * q; e.location = (.16 * math.sin(i * 2.4) * q * 3, -.05 + .1 * math.cos(i * 1.7), z) if z > -3.15 else (0, 0, 50); e.rotation_euler = (q * 9 + i, q * 5, i)
        u = clamp((tm - DIP) / (END - DIP - .25)); k = u * u * u * (u * (6 * u - 15) + 10); v = clamp(tm / max(.1, DIP)); d = mix(-5.5 + .30 * v, -10.6, k); az = mix(4.16, -.95, k); cm.location = (mix(-.62 + .30 * v, .0, k), d, mix(4.10, -.55, k)); aim(cm, (mix(.17, 0, k), 0, az)); c.dof.focus_distance = -d - .05
    return mv

if __name__ == "__main__":
    P = argparse.ArgumentParser(); P.add_argument("out"); P.add_argument("--every", type=int, default=1); P.add_argument("--scale", type=float, default=1); P.add_argument("--at"); a = P.parse_args(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True); todo = [int(x) for x in a.at.split(",")] if a.at else range(0, int((at(2, 0) + .24) * FPS) + 1, a.every); todo = [n for n in todo if not (out / f"{n:05d}.png").exists()]
    T.reset(); t0 = time.time(); mv = shot(); sc = bpy.context.scene; R = sc.render; R.engine = "CYCLES"; R.resolution_x, R.resolution_y = int(648 * a.scale) // 2 * 2, int(1152 * a.scale) // 2 * 2; R.use_persistent_data = True; R.image_settings.file_format = "PNG"; c = sc.cycles; c.samples = 14; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 4; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; sc.view_settings.view_transform = "Standard"
    for n in todo: mv(n / FPS); R.filepath = str(out / f"{n:05d}.png"); bpy.ops.render.render(write_still=True)
    print("DONE opening", len(todo), round((time.time() - t0) / max(1, len(todo)), 2), "s each", flush=True)
