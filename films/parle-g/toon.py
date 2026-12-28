"""A small clay-look cartoon kit for Blender: people with joints and faces, packets, coins, signs, lights.
Nothing is keyframed: every frame, the film sets each pose from the current time."""
import bpy, math, pathlib
from mathutils import Vector, Matrix, Euler
HERE = pathlib.Path(__file__).resolve().parent
pi = math.pi


# ---- motion helpers (seconds) ----
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def mix(a, b, u): return a + (b - a) * u
def smooth(u): return u * u * (3 - 2 * u)
def ramp(t, t0, d=.4, e=smooth): return e(clamp((t - t0) / d))
def back(u, k=2.0): return 1 + (k + 1) * (u - 1) ** 3 + k * (u - 1) ** 2
def pop(t, t0, d=.4): return 0. if t <= t0 else back(clamp((t - t0) / d))
def wob(t, t0, amp, f=4.5, dec=5.): return 0. if t < t0 else amp * math.sin((t - t0) * f * 2 * pi) * math.exp(-(t - t0) * dec)
def drop(t, t0, d=.55):
    """0 -> 1 with a bounce, like something landing"""
    u = clamp((t - t0) / d); n = 7.5625
    if u < .3636: return n * u * u
    if u < .7273: u -= .5455; return n * u * u + .75
    if u < .9091: u -= .8182; return n * u * u + .9375
    u -= .9545; return n * u * u + .984375
def keys(t, *k):
    if t <= k[0][0]: return k[0][1]
    for (a, x), (b, y) in zip(k, k[1:]):
        if t < b: return mix(x, y, smooth((t - a) / (b - a)))
    return k[-1][1]
def vkeys(t, *k): return tuple(keys(t, *[(a, v[i]) for a, v in k]) for i in range(3))
def rnd(n): x = math.sin(n * 127.1 + 311.7) * 43758.5453; return x - math.floor(x)


# ---- making things ----
_m, _mesh, FONT = {}, {}, None
def reset():
    global FONT
    bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear(); _mesh.clear(); FONT = bpy.data.fonts.load(str(HERE / "fonts/baloo.ttf"))
def link(o, p=None): bpy.context.scene.collection.objects.link(o); o.parent = p; return o
def mat(c, r=.5, coat=0., metal=0., glow=0.):
    k = (c, r, coat, metal, glow)
    if k not in _m:
        m = bpy.data.materials.new(str(k)); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; col = (*[(int(c[i:i+2], 16) / 255) ** 2.2 for i in (1, 3, 5)], 1)
        b.inputs["Base Color"].default_value = col; b.inputs["Roughness"].default_value = r; b.inputs["Coat Weight"].default_value = coat; b.inputs["Metallic"].default_value = metal
        if glow: b.inputs["Emission Color"].default_value = col; b.inputs["Emission Strength"].default_value = glow
        _m[k] = m
    return _m[k]
def empty(p=None, loc=(0, 0, 0)): o = link(bpy.data.objects.new("e", None), p); o.location = loc; return o
def _obj(me, p, loc, m, scale=(1, 1, 1), rot=(0, 0, 0)):
    o = link(bpy.data.objects.new("o", me), p); o.location = loc; o.scale = scale; o.rotation_euler = rot
    o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = m; return o
def _keep(name, make):
    if name not in _mesh:
        make(); o = bpy.context.object; bpy.ops.object.shade_smooth(); me = o.data; me.materials.append(None); bpy.data.objects.remove(o); _mesh[name] = me
    return _mesh[name]
def ball(p, loc, s, m, rot=(0, 0, 0)):
    me = _keep("ball", lambda: bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=20)); return _obj(me, p, loc, m, s if hasattr(s, "__len__") else (s,) * 3, rot)
def ring(p, loc, R, r, m, rot=(pi/2, 0, 0)):
    me = _keep(f"ring{R},{r}", lambda: bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=40, minor_segments=12)); return _obj(me, p, loc, m, rot=rot)
def box(p, loc, s, m, bev=.06, rot=(0, 0, 0)):
    def make():
        bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.scale = s; bpy.ops.object.transform_apply(scale=True)
        b = o.modifiers.new("b", "BEVEL"); b.width = min(bev, min(s) * .48); b.segments = 4; bpy.ops.object.modifier_apply(modifier="b")
    return _obj(_keep(f"box{tuple(s)}{bev}", make), p, loc, m, rot=rot)
def can(p, loc, r, h, m, bev=.04, rot=(0, 0, 0)):
    def make():
        bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, vertices=48); o = bpy.context.object
        b = o.modifiers.new("b", "BEVEL"); b.width = min(bev, h * .4); b.segments = 3; b.limit_method = "ANGLE"; bpy.ops.object.modifier_apply(modifier="b")
    return _obj(_keep(f"can{r},{h},{bev}", make), p, loc, m, rot=rot)
class Tube:
    """A bendy tube through three points."""
    def __init__(s, p, r, m, n=3):
        c = bpy.data.curves.new("t", "CURVE"); c.dimensions = "3D"; c.bevel_depth = r; c.bevel_resolution = 6; c.use_fill_caps = True; c.resolution_u = 14; s.s = c.splines.new("NURBS"); s.s.points.add(n - 1)
        s.s.use_endpoint_u = True; s.s.order_u = 3; c.materials.append(m); s.o = link(bpy.data.objects.new("t", c), p); s.c = c
    def set(s, *pts):
        for q, v in zip(s.s.points, pts): q.co = (*v, 1)
        s.c.update_tag()
def text(p, body, loc, size, m, rot=(pi/2, 0, 0), ex=.03, bev=.008):
    c = bpy.data.curves.new("x", "FONT"); c.body = body; c.font = FONT; c.size = size; c.extrude = ex; c.bevel_depth = bev; c.align_x = "CENTER"; c.align_y = "CENTER"; c.resolution_u = 5; c.materials.append(m)
    o = link(bpy.data.objects.new("x", c), p); o.location = loc; o.rotation_euler = rot; return o
def show(o, on):
    for x in [o, *o.children_recursive]: x.hide_render = not on


LOOKS = dict(
    hero=dict(skin="#c98653", hair="#2a1c1a", style="mop", top="#ffb81c", legs="#2f4a8a", shoe="#f4f1ea", fit="tee", glasses=1),
    boss=dict(skin="#d99c6a", hair="#4a4350", style="side", top="#343a66", legs="#262a4a", shoe="#17141f", fit="suit", belly=1.28, tash=1),
    uncle=dict(skin="#b5744a", hair="#a19ca6", style="bald", top="#f3eee0", legs="#5f76b0", shoe="#5b3a2a", fit="vest", belly=1.2, tash=1),
    aunty=dict(skin="#bf7d50", hair="#241a1f", style="bun", top="#d23d72", legs="#d23d72", shoe="#7a3b22", fit="saree"),
    man=dict(skin="#a4683f", hair="#1f181c", style="side", top="#3fae90", legs="#efe6d2", shoe="#7a4a2a", fit="tee2", tash=1),
    girl=dict(skin="#c98a5b", hair="#33201d", style="pony", top="#8a5fe0", legs="#30334f", shoe="#e4472b", fit="tee2"))


class Person:
    """Stands at the origin of `root`, faces the camera (-Y), about 3.4 units tall."""
    def __init__(s, look, loc=(0, 0, 0), face=0., size=1., seed=0.):
        L = s.L = LOOKS[look]; s.size, s.seed = size, seed; b = L.get("belly", 1.); s.bw = b
        sk, hr, tp, lg, sh, ink, wh = mat(L["skin"], .5), mat(L["hair"], .6), mat(L["top"], .8), mat(L["legs"], .85), mat(L["shoe"], .6), mat("#1d1a2b", .35), mat("#ffffff", .15, .6)
        s.root = empty(None, loc); s.root.rotation_euler = (0, 0, math.radians(face)); s.hip = empty(s.root, (0, 0, .95)); s.neck = empty(s.hip, (0, 0, 1.12)); s.sk = sk
        H = s.hip; ball(H, (0, 0, .5), (.52 * b, .42 * b, .62), tp); ball(H, (0, 0, .06), (.44 * b, .37 * b, .3), lg if L["fit"] != "saree" else tp)
        fy = -.415 * b
        if L["fit"] == "tee": text(H, "?", (0, fy - .0, .46), .62, ink, ex=.03)
        if L["fit"] == "suit":
            ball(H, (0, fy + .12, .72), (.2, .13, .36), wh); ball(H, (0, fy - .0, .62), (.07, .05, .26), mat("#d6322b", .5)); ball(H, (0, fy + .06, .9), (.08, .06, .06), mat("#d6322b", .5))
            for k in (-1, 1): ball(H, (k * .19, fy + .13, .7), (.11, .13, .38), mat("#2a2f55", .8), (0, k * -.32, 0))
        if L["fit"] == "saree":
            bpy.ops.mesh.primitive_cone_add(radius1=.62, radius2=.36, depth=1.0, vertices=48); o = bpy.context.object; o.parent = s.root; o.location = (0, 0, .56); o.data.materials.append(tp); bpy.ops.object.shade_smooth(); ring(s.root, (0, 0, .1), .61, .045, mat("#ffc83d", .4), (0, 0, 0))
            ring(H, (0, 0, .52), .56, .06, mat("#ffc83d", .4), (.2, .85, 0))
        if L["fit"] == "vest": ball(H, (0, fy + .1, .92), (.2, .12, .16), sk)
        N = s.neck; ball(N, (0, 0, .6), (.78, .68, .74), sk)
        s.eyes, s.pup, s.brow = [], [], []
        for k in (-1, 1):
            ball(N, (k * .77, .02, .54), (.14, .1, .18), sk); e = empty(N, (k * .27, -.58, .67)); s.eyes.append(e); ball(e, (0, 0, 0), (.19, .12, .22), wh)
            q = empty(e, (0, -.1, 0)); s.pup.append(q); ball(q, (0, 0, 0), (.095, .045, .105), ink); ball(q, (.03, -.04, .04), (.028, .015, .028), wh)
            if L.get("glasses"): ring(N, (k * .27, -.69, .67), .25, .028, ink)
            t = Tube(N, .042, hr); s.brow.append(t)
        if L.get("glasses"): ball(N, (0, -.7, .7), (.04, .02, .02), ink)
        ball(N, (0, -.7, .49), (.1, .1, .085), sk)
        if L.get("tash"):
            for k in (-1, 1): ball(N, (k * .13, -.68, .36), (.17, .07, .065), hr, (0, k * .3, 0))
        s.mz = .2 if L.get("tash") else .27; s.lip = Tube(N, .03, ink); s.mouth = empty(N, (0, -.615, s.mz)); ball(s.mouth, (0, 0, 0), (.2, .07, .17), mat("#5c1220", .5)); ball(s.mouth, (0, -.03, -.09), (.12, .05, .07), mat("#e4576a", .5)); ball(s.mouth, (0, -.035, .12), (.13, .04, .04), wh)
        st = L["style"]
        if st in ("mop", "side", "bun", "pony"): ball(N, (0, .1, .98 if st == "mop" else .9), (.79, .64, .48 if st == "mop" else .56), hr)
        if st == "mop":
            for i in range(16): a = i / 16 * 2 * pi; ball(N, (math.cos(a) * .5, math.sin(a) * .42 + .06, 1.06 + .1 * math.sin(i * 2.3)), (.3, .28, .26), hr)
        if st == "side": ball(N, (.18, -.3, 1.2), (.56, .32, .2), hr, (0, .22, 0)); ball(N, (-.45, -.25, 1.08), (.25, .3, .2), hr)
        if st == "bun": ball(N, (0, .55, 1.25), .32, hr); ball(N, (0, -.7, .92), .045, mat("#d6322b", .4))
        if st == "pony":
            for k in (-1, 1): ball(N, (k * .85, .15, .75), (.2, .2, .4), hr, (0, k * -.3, 0)); ball(N, (k * .72, .15, 1.05), .1, mat("#ffc83d", .4))
            ball(N, (0, -.32, 1.12), (.56, .3, .18), hr)
        if st == "bald":
            for k in (-1, 1): ball(N, (k * .7, .15, .72), (.17, .32, .26), hr)
        s.arm, s.slv, s.hand, s.leg, s.shoe = [], [], [], [], []
        for k in (-1, 1):
            s.arm.append(Tube(H, .115, sk)); s.slv.append(Tube(H, .165, tp) if L["fit"] != "vest" else None); h = empty(H); ball(h, (0, 0, 0), .165, sk); ball(h, (-k * .1, -.05, .12), (.06, .06, .1), sk); s.hand.append(h)
            s.leg.append(Tube(s.root, .165, lg)); f = empty(s.root); ball(f, (0, -.12, .1), (.19, .31, .13), sh); s.shoe.append(f)
        s.drops = [ball(N, (0, 0, 0), (.06, .06, .09), mat("#7fd3f7", .1, .5)) for _ in range(3)]
        s.pose(0)

    def pose(s, t, dz=0., lean=0., side=0., head=(0, 0, 0), look=(0, 0), eye=1., brow=0., tilt=0., smile=.5, open=0., L=None, R=None, fL=None, fR=None, squash=1., sweat=0., loc=None, face=None, size=None):
        """L/R are hand targets and fL/fR feet, in the person's own space (x: screen left/right, y: minus is forward, z: up)."""
        br = math.sin(t * 2.7 + s.seed) * .012; q = squash; S = size or s.size; s.root.scale = (S * (2 - q), S * (2 - q), S * q)
        if loc: s.root.location = loc
        if face is not None: s.root.rotation_euler[2] = math.radians(face)
        s.hip.location = (0, 0, .95 + dz + br); s.hip.rotation_euler = (math.radians(lean), math.radians(side), 0)
        s.neck.rotation_euler = [math.radians(v) for v in head]
        bl = (t + s.seed * 1.37) % 3.3; e = max(.08, eye * (abs(bl - .07) / .07 if bl < .14 else 1))
        for k, E, P, B in zip((-1, 1), s.eyes, s.pup, s.brow):
            E.scale = (1, 1, e); P.location = (clamp(look[0], -1, 1) * .08, -.1 + abs(look[0]) * .012, clamp(look[1], -1, 1) * .09); z = 1.0 + brow * .1; x = k * .27; d = tilt * .09
            B.set((x - .17, -.66, z + (d if k < 0 else -d) * -1), (x, -.72, z + .1), (x + .17, -.66, z + (d if k < 0 else -d)))
        op = max(0, open); show(s.mouth, op > .08); s.lip.o.hide_render = op > .08; s.mouth.scale = (1 - .15 * op + .1 * smile, 1, max(.1, op)); s.mouth.location[2] = s.mz - op * .06
        w, m = .2, s.mz; s.lip.set((-w, -.63, m + smile * .07), (0, -.73, m - smile * .1), (w, -.63, m + smile * .07))
        M = (Matrix.Translation(s.hip.location) @ s.hip.rotation_euler.to_matrix().to_4x4()).inverted()
        for i, (k, tg) in enumerate(zip((-1, 1), (L, R))):
            sh = Vector((k * .43 * (1 + (s.bw - 1) * .6), 0, .86)); h = M @ Vector(tg or (k * .72 * s.bw, -.12, 1.02)); v = h - sh; ln = 1.18
            if v.length > ln: h = sh + v.normalized() * ln
            v = h - sh; bend = math.sqrt(max(0, ln * ln - v.length_squared)) * .62; el = (sh + h) / 2 + Vector((k * .8, .25, -.5)).normalized() * bend
            s.arm[i].set(sh, el, h); s.hand[i].location = h; d = h - el; s.hand[i].rotation_euler = (0, math.atan2(d.x, d.z) * .6, 0)
            if s.slv[i]: u = .72 if s.L["fit"] == "suit" else .44; a1 = sh.lerp(el, u); s.slv[i].set(sh, a1, a1.lerp(el.lerp(h, u), u))
        for i, (k, tg) in enumerate(zip((-1, 1), (fL, fR))):
            f = Vector(tg or (k * .25, 0, 0)); hp = Vector((k * .21, 0, .95 + dz)); an = f + Vector((0, 0, .16)); v = an - hp; bend = math.sqrt(max(0, .84 ** 2 - v.length_squared)) * .7
            s.leg[i].set(hp, (hp + an) / 2 + Vector((k * .1, -bend, 0)), an); s.shoe[i].location = f; s.shoe[i].rotation_euler = (-f.z * 1.1, 0, k * .12)
        for i, d in enumerate(s.drops):
            u = (t * 1.3 + i / 3) % 1; d.hide_render = sweat <= 0 or u > .85; d.location = ((-.86, .88, -.7)[i] * (1 + .2 * u), -.25, 1.15 - u * .75); d.scale = [v * (1 - u * .5) for v in (.065, .065, .1)]

    def walk(s, t, speed=1.7, stride=.42, **k):
        p = t * speed + s.seed; f = lambda u: (0, 0, 0)
        def foot(ph):
            u = ph % 1
            return (-stride * (1 - 4 * u), 0) if u < .5 else (stride * (1 - 4 * (u - .5)), math.sin((u - .5) * 2 * pi) * .3)
        (a, az), (b, bz) = foot(p), foot(p + .5); sw = math.sin(p * 2 * pi) * .5; k.setdefault("L", (-.62 * s.bw, sw, 1.05)); k.setdefault("R", (.62 * s.bw, -sw, 1.05))
        s.pose(t, dz=.05 * abs(math.cos(p * 2 * pi)) - .02, lean=k.pop("lean", -4), side=math.sin(p * 2 * pi) * 3, fL=(-.22, a, az), fR=(.22, b, bz), **k)


class Packet:
    def __init__(s, p=None, loc=(0, 0, 0), size=1., face=False, back_text="NET WT. 55 g"):
        s.root = empty(p, loc); s.size = size; y, r = mat("#ffc21a", .3, .5), mat("#e4372b", .35, .4); d = mat("#e09a10", .4)
        s.body = empty(s.root); box(s.body, (0, 0, 0), (1.5, .36, .8), y, .15); box(s.body, (0, 0, -.27), (1.42, .375, .17), r, .06)
        s.ends = []
        for k in (-1, 1):
            e = empty(s.root); s.ends.append((k, e)); box(e, (k * .07, 0, 0), (.2, .07, .8), y, .02)
            for i in range(7): box(e, (k * .19, 0, -.34 + i * .113), (.07, .06, .075), y, .02, (0, pi/4, 0))
            for x in (.03, .1): box(e, (k * x, 0, 0), (.022, .09, .78), d, .01)
        s.name = empty(s.root); text(s.name, "Parle-G", (0, -.2, .1), .44, r, ex=.02); w = text(s.name, "Parle-G", (0, -.187, .1), .44, mat("#ffffff", .3), ex=.01); w.data.offset = .02
        s.rev = text(s.name, back_text, (0, .2, .1), .22, mat("#1d1a2b", .4), (pi/2, 0, pi), .01) if back_text else None
        s.face = []
        if face:
            show(s.name, False); wh, ink = mat("#ffffff", .15, .6), mat("#1d1a2b", .35)
            for k in (-1, 1): e = empty(s.root, (k * .24, -.19, .16)); ball(e, (0, 0, 0), (.15, .07, .17), wh); q = ball(e, (0, -.06, 0), (.07, .03, .08), ink); s.face.append((k, e, q))
            s.lip = Tube(s.root, .024, ink)
        s.set(1)
    def set(s, f, t=0., fear=0.):
        s.root.scale = (s.size,) * 3; s.body.scale = (f, 1, 1); g = min(1, f * 1.02); s.name.scale = (g, 1, g)
        for k, e in s.ends: e.location = (k * .75 * f, 0, 0)
        for k, e, q in s.face: e.location[0] = k * .24 * (.45 + .55 * f); e.scale = (1 + .15 * fear,) * 3; q.location[0] = math.sin(t * 24) * .03 * fear + .02
        if s.face: a = .06 * (1 - 2 * fear); s.lip.set((-.12, -.2, -.05 + a), (0, -.215, -.05 - a), (.12, -.2, -.05 + a))


def biscuit(p, loc, size=1., legs=False):
    r = empty(p, loc); r.scale = (size,) * 3; b, d = mat("#e0a04c", .75), mat("#a9672a", .8); box(r, (0, 0, 0), (.72, .16, .48), b, .07)
    for i in range(9): x = -.27 + i * .0675; [ball(r, (x, -.08, z), .016, d) for z in (-.17, .17)]
    for i in range(4): z = -.1 + i * .066; [ball(r, (x, -.08, z), .016, d) for x in (-.29, .29)]
    if not legs: box(r, (0, -.075, 0), (.28, .03, .13), d, .015); return r, None
    ink, wh = mat("#1d1a2b", .35), mat("#ffffff", .15, .6)
    for k in (-1, 1): ball(r, (k * .11, -.09, .05), (.075, .04, .085), wh); ball(r, (k * .11 + .01, -.125, .05), (.034, .02, .04), ink)
    ball(r, (0, -.09, -.1), (.045, .02, .05), mat("#5c1220", .5)); lg = [Tube(r, .03, ink) for _ in range(2)]
    def run(t):
        for k, l in zip((-1, 1), lg): a = math.sin(t * 20 + k * 1.57); l.set((k * .13, 0, -.22), (k * .13 + a * .06, -.02, -.34), (k * .13 + a * .14, -.02, -.46 + max(0, math.cos(t * 20 + k * 1.57)) * .1))
    return r, run


def coin(p, loc, size=1., label="50", sub="PAISE", gold=False):
    r = empty(p, loc); r.scale = (size,) * 3; m = mat("#f5b52a" if gold else "#d5dde3", .22, 0, .85); k = mat("#7a4a08" if gold else "#2f3a48", .4); can(r, (0, 0, 0), .5, .11, m, .03, (pi/2, 0, 0))
    for y, z in ((-.056, 0), (.056, pi)):
        ring(r, (0, y, 0), .43, .022, m); text(r, label, (0, y * 1.15, .05 if sub else 0), .46, k, (pi/2, 0, z), .012, .004)
        if sub: text(r, sub, (0, y * 1.15, -.22), .15, k, (pi/2, 0, z), .01, .003)
    return r


def sign(p, loc, front, back_=None, size=(1.7, 1.0), color="#ffffff", ink="#0d5560", ink2="#e4372b", fs=.72, fs2=None, frame="#1d1a2b"):
    """A chunky board. Turn it by pi to read the back."""
    r = empty(p, loc); w, h = size; box(r, (0, 0, 0), (w + .14, .1, h + .14), mat(frame, .5), .08); box(r, (0, 0, 0), (w, .16, h), mat(color, .5, .3), .06); text(r, front, (0, -.09, 0), fs, mat(ink, .4))
    if back_: text(r, back_, (0, .09, 0), fs2 or fs, mat(ink2, .4), (pi/2, 0, pi))
    return r


def studio(wall="#138a86", floor=None, bright=1., warm=(1, .93, .82)):
    """Seamless wall and floor, three soft lights, a camera."""
    sc = bpy.context.scene; f = mat(floor or wall, .85); w = mat(wall, .9); box(None, (0, 4.4, 4), (40, .2, 24), w, .01); box(None, (0, 0, -.1), (40, 14, .2), f, .01)
    def area(p, e, s, c, t=(0, 0, 1.8)):
        l = bpy.data.lights.new("l", "AREA"); l.energy = e * bright; l.size = s; l.color = c; o = link(bpy.data.objects.new("l", l)); o.location = p; o.rotation_euler = (Vector(t) - Vector(p)).to_track_quat("-Z", "Y").to_euler()
    area((-4.5, -6, 7.5), 780, 3., warm); area((5.5, -5, 4), 260, 4, (.75, .87, 1)); area((2, 2.6, 7), 330, 2, (1, .85, .62))
    wd = bpy.data.worlds.new("w"); sc.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.62, .76, .85, 1); bg.inputs[1].default_value = .45
    c = bpy.data.cameras.new("c"); c.lens = 50; c.sensor_fit = "VERTICAL"; c.sensor_height = 36; o = link(bpy.data.objects.new("c", c)); sc.camera = o; return o
def aim(cam, pos, at, roll=0.): cam.location = pos; cam.rotation_euler = ((Vector(at) - Vector(pos)).to_track_quat("-Z", "Y") @ Euler((0, 0, math.radians(roll))).to_quaternion()).to_euler()
