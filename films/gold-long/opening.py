"""The film-like shot: a gold biscuit on a velvet stand. Fire flashes in the windows, the hall shakes, and the gold falls.
blender-python opening.py OUT_DIR [--every n] [--scale .4] [--at 0,30]"""
import sys, pathlib, json, argparse, time, math
import script
import things as O
from things import *
HERE = pathlib.Path(script.__file__).resolve().parent
_w = HERE / "audio/words.json"; WT = json.load(open(_w))["words"] if _w.exists() else None; at = lambda l, j=0: WT[str(l)][j][0]; FPS = 30
HIT, END = (at(1, 5) + .16, at(2, 0) + .30) if WT else (2.6, 4.2)      # the moment it lands; the last picture
TIP, FLY = .55, .46                                    # seconds of leaning over, and of falling
def aim(o, q): o.rotation_euler = (Vector(q) - o.location).to_track_quat("-Z", "Y").to_euler()
def lamp(loc, at_, e, c, size=.5, size2=None): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.color = c; l.shape = "RECTANGLE"; l.size = size; l.size_y = size2 or size; o = link(bpy.data.objects.new("l", l)); o.location = loc; aim(o, at_); return o
ease = lambda u: (lambda q: q * q * q * (q * (6 * q - 15) + 10))(max(0., min(1., u)))
flash = lambda t: max(0., .20 + .16 * math.sin(t * 9.1) + .10 * math.sin(t * 23.7) + sum(math.exp(-max(0, t - q) * 7) * (t > q) * a for q, a in ((.10, 1.3), (.62, .8), (1.05, 1.1), (1.7, .7), (2.4, .9), (3.1, .6), (3.8, .8))))
def shot():
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.010, .008, .018, 1)
    wall, col, tile_, dk, g, v = stone("#5a4250", .8), stone("#b8a08a", .6), gloss("#2a1c26", .10, 1.), gloss("#120c12", .4, .4), metal(BRASS, .16), cloth("#8a1024", 1.0, .9)
    for i in range(-6, 7): [box(None, (i * 1.9 + .95 * (j % 2), j * 1.9 - 6.0, -.05), (1.88, 1.88, .10), tile_, .012) for j in range(6)]
    sky = glow("warsky", "#ff5a1c", 1.2); y0 = 4.4; box(None, (0, y0 + .9, 7.0), (22, .2, 15), wall, .01)
    for x in (-5.4, 0, 5.4):
        p = [(-1.15, 0), (1.15, 0), (1.15, 3.9)] + [(1.15 * math.cos(a), 3.9 + 1.15 * math.sin(a)) for a in np.linspace(0, pi, 20)[1:]]; poly(None, p, .05, sky, .001, (x, y0 + .72, 1.3), UP); poly(None, [(q[0] * 1.16, q[1] * 1.03 - .10) for q in p], .10, col, .03, (x, y0 + .80, 1.3), UP); [box(None, (x + k * .38, y0 + .62, 3.9), (.07, .07, 5.2), dk, .01) for k in (-1, 0, 1)]; [box(None, (x, y0 + .62, 1.3 + k), (2.3, .07, .07), dk, .01) for k in (1.3, 2.6, 3.9)]
        R = random.Random(int(x * 10)); [box(None, (x - 1.0 + i * .22, y0 + .66, 1.3 + h/2), (.21, .03, h), dk, .002) for i in range(10) for h in [R.uniform(.35, 1.25)]]      # a dark town outside
    for x in (-2.7, 2.7): lathe(None, [(0, 0), (.62, 0), (.62, .22), (.48, .34), (.42, .5), (.38, 7.6), (0, 7.6)], col, (x, y0 + .2, 0), 60)
    H_ = 2.30; lathe(None, smooth([(0, 0), (1.05, 0), (1.05, .14), (.86, .26), (.62, .42), (.56, 1.70), (.66, 1.90), (.90, 2.0), (.94, 2.12), (0, 2.12)], 4), col, seg=90); lathe(None, [(0, 2.12), (.84, 2.12), (.92, 2.17), (.92, H_ - .05), (.84, H_), (0, H_ + .012)], v, seg=90); ring(None, (0, 0, 2.14), .92, .022, g, (0, 0, 0))
    for x in (-2.5, 2.9): lathe(None, [(0, 0), (.34, 0), (.34, .05), (.10, .12), (.055, .2), (.055, 1.62), (.09, 1.68), (.12, 1.78), (.09, 1.90), (0, 1.94)], g, (x, -.9, 0), 48)
    curve(None, [(-2.5, -.9, 1.62), (-3.6, -.7, 1.18), (-4.8, -.4, 1.62)], .055, v); curve(None, [(2.9, -.9, 1.62), (4.0, -.7, 1.18), (5.2, -.4, 1.62)], .055, v)
    s = .78; hb = 1.2 * s; pivot = empty(None, (0, -.08, H_ + .01)); b = O.biscuit(pivot); b.scale = (s,) * 3; b.location = (0, .08, hb); land = Vector((.75, -2.35, .10))
    R = random.Random(5); ck = gloss("#050305", .6, 0); cr = []
    for i in range(9):
        a = i / 9 * 2 * pi + R.uniform(-.2, .2); L = R.uniform(.7, 1.5); q = [(land.x, land.y, .004)]; [q.append((land.x + math.cos(a + R.uniform(-.25, .25)) * L * k / 4, land.y + math.sin(a + R.uniform(-.25, .25)) * L * k / 4, .004)) for k in range(1, 5)]; cr.append(curve(None, q, .012, ck))
    bits = []
    for i in range(26): m = box(None, (0, 0, -5), (R.uniform(.03, .11),) * 2 + (R.uniform(.02, .06),), tile_ if i % 3 else g, .004); bits.append((m, R.uniform(0, 2 * pi), R.uniform(1.0, 3.4), R.uniform(1.6, 4.2), R.uniform(-9, 9)))
    key = lamp((-3.4, -5.2, 7.6), (0, 0, 2.8), 520, (1, .86, .62), 1.2, 1.2); lamp((5.5, -5.5, 4.0), (.4, -1.5, .8), 130, (.55, .62, 1), 2.4, 3.0); rim = lamp((0, 3.4, 5.2), (0, 0, 2.8), 0, (1, .34, .10), 4.4, 3.4); rim.visible_camera = False; front = lamp((-1.6, -13, 5.2), (0, 0, 2.6), 420, (1, .88, .66), 8., 4.6); front.visible_camera = False; low = lamp((.6, -4.6, 4.6), (.75, -2.3, 0), 150, (1, .82, .55), 1.6, 1.0); low.visible_camera = False; low.visible_glossy = False
    c = bpy.data.cameras.new("c"); c.lens = 42; c.dof.use_dof = True; c.dof.aperture_fstop = 1.8; cm = link(bpy.data.objects.new("c", c)); bpy.context.scene.camera = cm; em = T._m["warsky"].node_tree.nodes["Principled BSDF"]; t1 = HIT - FLY; t0 = t1 - TIP
    def mv(tm):
        f = flash(tm); em.inputs["Emission Strength"].default_value = .5 + 2.6 * f; rim.data.energy = 60 + 640 * f; q = max(0., 1 - abs(tm - .2) * 0); sh = .035 * min(1, tm / .15) * math.exp(-max(0, tm - HIT) * 2.5) + .12 * math.exp(-max(0, tm - HIT) * 6) * (tm > HIT)
        if tm < t1:
            u = max(0., (tm - t0) / TIP); th = rad(52) * u ** 2.6 + rad(2.2) * math.sin(tm * 21) * min(1, tm / .2) * (1 - u); pivot.location = (.10 * u * u, -.08 - .72 * u * u, H_ + .01); pivot.rotation_euler = (th, rad(1.6) * math.sin(tm * 17 + 1) * (1 - u), rad(5) * u); b.location = (0, .08, hb)
        else:
            u = min(1., (tm - t1) / FLY); th0 = rad(52); th = th0 + (rad(270) - th0) * u; C0 = Vector((.10, -.80 - math.sin(th0) * hb + .08, H_ + math.cos(th0) * hb)); p = C0.lerp(land, u); p.z = C0.z + .55 * u + (land.z - C0.z - .55) * u * u; k = max(0., tm - HIT)
            if k > 0: B = .26; j = k / B; p.z = land.z + (.38 * 4 * j * (1 - j) if j < 1 else .09 * 4 * ((k - B) / .14) * (1 - (k - B) / .14) if k < B + .14 else 0); th = rad(270) + (rad(13) * math.sin(pi * j) if j < 1 else 0)
            b.location = (0, 0, 0); pivot.location = p; pivot.rotation_euler = (th, 0, rad(5) + rad(-19) * min(1., (tm - t1) / (FLY + .2)))
        for o in cr: o.hide_render = tm < HIT
        for m, a, v_, vz, w_ in bits:
            k = tm - HIT; d = v_ * (1 - math.exp(-k * 2.2)) / 2.2 if k > 0 else 0; z = max(.03, .05 + vz * k - 4.9 * k * k * 1.6) if k > 0 else -5; m.location = (land.x + math.cos(a) * (d + .3), land.y + math.sin(a) * (d + .3), z); m.rotation_euler = (w_ * min(k, .6), w_ * .7 * min(k, .6), a)
        k = ease((tm - t1 + .10) / (FLY + .55)); n = lambda i: sh * math.sin(tm * (41 + 9 * i) + i * 2); v = min(1., tm / END); cm.location = (mix(-.9 + .5 * v, .95, k) + n(0), mix(-8.6 + .7 * v, -8.0, k), mix(3.35, 4.7, k) + n(1)); aim(cm, (mix(0, .72, k) + n(2) * .6, mix(0, -2.2, k), mix(3.05, .35, k) + n(3) * .6)); c.dof.focus_distance = (pivot.matrix_world.translation - cm.location).length if tm > t1 else (Vector((0, -.1, 3.2)) - cm.location).length
    return mv
if __name__ == "__main__":
    P = argparse.ArgumentParser(); P.add_argument("out"); P.add_argument("--every", type=int, default=1); P.add_argument("--scale", type=float, default=1); P.add_argument("--at"); a = P.parse_args(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True); todo = [int(x) for x in a.at.split(",")] if a.at else range(0, int(END * FPS) + 2, a.every); todo = [n for n in todo if not (out / f"{n:05d}.png").exists()]
    T.reset(); t0 = time.time(); mv = shot(); sc = bpy.context.scene; R = sc.render; R.engine = "CYCLES"; R.resolution_x, R.resolution_y = int(1280 * a.scale) // 2 * 2, int(720 * a.scale) // 2 * 2; R.use_persistent_data = True; R.image_settings.file_format = "PNG"; c = sc.cycles; c.samples = 16; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 5; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; sc.view_settings.view_transform = "Standard"
    for n in todo: mv(n / FPS); bpy.context.view_layer.update(); mv(n / FPS); R.filepath = str(out / f"{n:05d}.png"); bpy.ops.render.render(write_still=True)
    print("DONE opening", len(todo), round((time.time() - t0) / max(1, len(todo)), 2), "s each", flush=True)
