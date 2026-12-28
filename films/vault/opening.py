"""The dark, film-like opening: down a stone passage to the door, over a floor of gold, then an empty room.
blender-python opening.py OUT_DIR [--every n] [--scale .4] [--only 1,2,3]"""
import sys, pathlib, json, argparse, time, math
import script
import things as O
from things import *
HERE = pathlib.Path(script.__file__).resolve().parent
_w = HERE / "audio/words.json"; WT = json.load(open(_w))["words"] if _w.exists() else None; at = lambda l, j=0: WT[str(l)][j][0]; FPS = 30
A1, A2, END = (at(1, 6) - .06, at(1, 11) - .06, at(2) - .06) if WT else (1.6, 3.6, 5.4)
def world(v, c=(.35, .45, .6)): w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes["Background"]; b.inputs[0].default_value = (*c, 1); b.inputs[1].default_value = v
def aim(o, q): o.rotation_euler = (Vector(q) - o.location).to_track_quat("-Z", "Y").to_euler()
def lamp(loc, at_, e, c, size=.5, size2=None): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.color = c; l.shape = "RECTANGLE"; l.size = size; l.size_y = size2 or size; o = link(bpy.data.objects.new("l", l)); o.location = loc; aim(o, at_); return o
def point(loc, e, c, r=.12): l = bpy.data.lights.new("p", "POINT"); l.energy = e; l.color = c; l.shadow_soft_size = r; o = link(bpy.data.objects.new("p", l)); o.location = loc; return l
def cam(lens, stop):
    c = bpy.data.cameras.new("c"); c.lens = lens; c.sensor_fit = "VERTICAL"; c.sensor_height = 36; c.dof.use_dof = True; c.dof.aperture_fstop = stop; o = link(bpy.data.objects.new("c", c)); bpy.context.scene.camera = o
    def put(p, look, focus=None, roll=0.): o.location = p; aim(o, look); o.rotation_euler.rotate_axis("Z", roll); c.dof.focus_distance = (Vector(focus or look) - Vector(p)).length
    return put
FIRE, COOL = (1, .52, .18), (.35, .55, .8)
flick = lambda t, k: 1 + .16 * math.sin(t * 13 + k * 2.1) + .10 * math.sin(t * 23.7 + k * 4.4)

def blocks(y, w, h, tones, bw=1.15, bh=.52, z0=0., seed=1, p=None):
    """a wall of cut stones facing us"""
    R = random.Random(seed); box(p, (0, y + .16, z0 + h/2), (w, .1, h), rock("#2c241c", "#1c1610"), .002); ms = [rock(a, b, 6.) for a, b in tones]
    for j in range(int(h / bh) + 1):
        x = -w/2 - (j % 2) * bw * .5
        while x < w/2 + bw: q = bw * R.uniform(.8, 1.2); box(p, (x + q/2, y + R.uniform(-.02, .03), z0 + (j + .5) * bh), (q - .025, .24, bh - .025), R.choice(ms), .03); x += q
def shot1():
    """a slow walk between oil lamps towards the shut door"""
    world(.035); r, mv_ = O.vaultdoor(None, False, False); s, s2 = rock("#8f7d68", "#544537"), rock("#75644f", "#43372b", 5.); blocks(.42, 9, 8, (("#8a7762", "#77654f"), ("#7a6852", "#6a5944"), ("#968470", "#80705a")), z0=-.3); fl = rock("#6a5a48", "#3a2f25", 2.); fl.node_tree.nodes["Principled BSDF"].inputs["Coat Weight"].default_value = .55; fl.node_tree.nodes["Principled BSDF"].inputs["Coat Roughness"].default_value = .22
    for i in range(9):
        for j in range(-2, 3): box(None, (j * 1.25, -1.35 - i * 1.25, -.33 + .008 * ((i * 7 + j * 3) % 3)), (1.235, 1.235, .2), fl, .03)
    fires = []
    for i in range(4):
        y = -1.6 - i * 2.5
        for k in (-1, 1):
            box(None, (k * 2.75, y, 2.4), (.62, .62, 5.6), s, .05); box(None, (k * 2.75, y, .10), (.86, .86, .7), s2, .06); box(None, (k * 2.75, y, 4.2), (.9, .9, .3), s2, .05); box(None, (k * 3.2, y - 1.25, 2.4), (.2, 2.4, 5.6), s2, .02)
        box(None, (0, y, 4.9), (6.4, .7, .6), s, .05)
    for i, (x, y, z) in enumerate(((-1.72, -1.15, 1), (1.72, -1.15, 1), (-1.95, -4.4, 1.05), (1.95, -4.4, 1.05))): q = O.oillamp(None); q.location = (x, y, -.23); q.scale = (.60 * z,) * 3; fires.append(point((x * .93, y - .45, 1.55 * z), 105 if i < 2 else 75, FIRE))
    lamp((0, -3, 4.5), (0, 0, 2.6), 55, COOL, 2, .6); lamp((0, -8.5, 3.8), (0, 0, 1.6), 95, (1, .72, .42), 1.6, 1.2); e0 = [f.energy for f in fires]; put = cam(38, 2.4)
    def mv(t): u = t / A1; e = u + .10 * math.sin(u * pi); [setattr(f, "energy", q * flick(t, i)) for i, (f, q) in enumerate(zip(fires, e0))]; put((mix(.25, 0, e), mix(-9.6, -7.5, e), mix(1.1, 1.7, e)), (0, 0, mix(2.45, 2.15, e)), (0, -.2, 1.8), rad(mix(-1.5, 0, e)))
    return mv
def shot2():
    """a light slides over the treasure"""
    world(.05, (.6, .4, .2)); box(None, (0, 0, -.06), (16, 16, .1), metal("#c07a1c", .3), .002); blocks(6.2, 16, 8, (("#7a5f42", "#69503a"), ("#6a5238", "#5a4530"), ("#86694a", "#705638")), 1.5, .7); q = O.coinpot(None); q.location = (.25, 0, .10); q2 = O.coinpot(None); q2.location = (-2.3, 2.6, .25); q2.rotation_euler = (0, 0, 1.2); q3 = O.coinpot(None); q3.location = (2.7, 2.9, .3); q3.rotation_euler = (0, 0, 2.4); O.heap(None, 2.4, .75, 900, 21, (-1.6, -.9, -.02)); O.heap(None, 2.2, .65, 800, 22, (1.9, -1.2, -.02)); O.heap(None, 2.6, 1.5, 800, 23, (.2, 4.4, 0)); n = O.necklace(None); n.scale = (.52,) * 3; n.location = (-.92, -1.95, .80); n.rotation_euler = (rad(-52), 0, rad(14)); c = O.crown(None); c.scale = (.40,) * 3; c.location = (1.45, -1.75, .52); c.rotation_euler = (rad(-14), rad(10), .4)
    key = lamp((-3, -3.4, 3.6), (0, 0, .8), 520, (1, .78, .42), .9, 1.8); lamp((3.6, 2.6, 3.2), (0, 0, .8), 480, (1, .58, .22), .8, 3); lamp((-3.8, 2.4, 2.4), (0, 0, .8), 260, (.6, .75, .9), .6, 3); lamp((0, -6, 4.8), (0, 0, .8), 210, (1, .84, .6), 3, 1.6); put = cam(46, 2.0); L = A2 - A1
    def mv(t): u = clamp((t - A1) / L); e = 1 - (1 - u) ** 1.7; key.location = (mix(-4.2, 3.4, u), -3.4, 3.4); aim(key, (mix(-.8, .5, u), 0, .9)); put((mix(-.9, .35, e), mix(-4.6, -6.6, e), mix(1.0, 2.55, e)), (mix(-.35, .05, e), 0, mix(.95, 1.55, e)), (.1, -.5, 1.2), rad(mix(-3, 0, e)))
    return mv
def shot3():
    """the same kind of room with nothing in it but dust and one thin beam"""
    world(.035); s, s2 = rock("#83786a", "#4a4138"), rock("#6b6155", "#3a332b", 2.); box(None, (0, 0, -.1), (7, 10, .2), s2, .02); blocks(3.5, 7, 5.4, (("#8b8175", "#786e62"), ("#7b7166", "#6a6156"), ("#989084", "#80766a"))); [box(None, (k * 2.7, 0, 2.5), (.3, 10, 5.4), s, .02) for k in (-1, 1)]; box(None, (0, 0, 5.1), (7, 10, .3), s2, .02); R = random.Random(2); [box(None, (R.uniform(-2.2, 2.2), R.uniform(.4, 3.2), .03), (R.uniform(.06, .2), R.uniform(.05, .16), R.uniform(.04, .1)), s2, .02, (0, 0, R.random() * 3)) for _ in range(26)]
    wd = wood("#4a2c18", "#1e0f07", .7); q = empty(None, (.35, 1.3, 0)); q.rotation_euler = (0, 0, rad(-24)); box(q, (0, 0, .05), (1.7, .95, .08), wd, .015); [box(q, (0, k * .45, .34), (1.7, .06, .56), wd, .015) for k in (-1, 1)]; [box(q, (k * .82, 0, .34), (.06, .9, .56), wd, .015) for k in (-1, 1)]; h = empty(q, (0, .47, .62)); h.rotation_euler = (rad(76), 0, 0); h2 = box(h, (0, .46, 0), (1.74, .96, .08), wd, .015); [box(q, (x, -.485, .34), (.10, .02, .58), iron(), .006) for x in (-.6, .6)]; c = link(bpy.data.objects.new("c", O.coin_mesh(metal(GOLD, .2)))); c.location = (-.75, .15, .02)
    b = bpy.data.lights.new("s", "SPOT"); b.energy = 3000; b.color = (.78, .88, 1); b.spot_size = rad(27); b.spot_blend = .5; b.shadow_soft_size = .1; o = link(bpy.data.objects.new("s", b)); o.location = (-1.5, .4, 4.8); aim(o, (.25, 1.15, 0)); lamp((0, -5, 3.4), (0, 2, 1.2), 150, (.5, .65, .9), 2, 2); put = cam(38, 2.8); L = END - A2
    bm = mat("#a9c4e6", 1, glow=.0); 
    def mv(t): u = clamp((t - A2) / L); e = 1 - (1 - u) ** 2; put((mix(-.25, 0, e), mix(-2.9, -4.1, e), mix(1.8, 2.1, e)), (.1, 1.2, mix(.75, 1.5, e)), (.2, 1.0, .4), rad(mix(2.5, 0, e)))
    return mv

if __name__ == "__main__":
    P = argparse.ArgumentParser(); P.add_argument("out"); P.add_argument("--every", type=int, default=1); P.add_argument("--scale", type=float, default=1); P.add_argument("--only", default="1,2,3"); a = P.parse_args(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    ed = [0, round(A1 * FPS), round(A2 * FPS), int(END * FPS) + 8]
    for i, f in enumerate((shot1, shot2, shot3)):
        if str(i + 1) not in a.only: continue
        todo = [n for n in range(ed[i], ed[i + 1], a.every) if not (out / f"{n:05d}.png").exists()]
        if not todo: continue
        T.reset(); t0 = time.time(); mv = f(); sc = bpy.context.scene; R = sc.render; R.engine = "CYCLES"; R.resolution_x, R.resolution_y = int(648 * a.scale) // 2 * 2, int(1152 * a.scale) // 2 * 2; R.use_persistent_data = True; R.image_settings.file_format = "PNG"; c = sc.cycles; c.samples = 14; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 5; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = 0
        for n in todo: mv(n / FPS); R.filepath = str(out / f"{n:05d}.png"); bpy.ops.render.render(write_still=True)
        print("DONE shot", i + 1, len(todo), round((time.time() - t0) / len(todo), 2), "s each", flush=True)
