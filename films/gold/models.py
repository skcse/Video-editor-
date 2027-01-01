"""Realistic objects for the gold film, built from code and photographed in Blender on a clear background.
blender-python models.py OUT_DIR [--only a,b] [--quick]      writes NAME.png, or NAME/000.png... for moving ones"""
import sys, json, math, pathlib, time, argparse, random
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "parle-g"))
import bpy, bmesh, numpy as np, toon as T
from toon import empty, link, ball, ring, box, can, text, mat, clamp, mix, smooth, ramp, rnd, pi
from mathutils import Vector
rad = math.radians


# ---- materials ----
def _new(k):
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; nt = m.node_tree; T._m[k] = m; return m, nt, nt.nodes["Principled BSDF"]
def lin(c): return (*[(int(c[i:i+2], 16) / 255) ** 2.2 for i in (1, 3, 5)], 1)
def _noise(nt, b, scale, strength, dist=.02, detail=4, stretch=(1, 1, 1)):
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = stretch; n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = detail; nt.links.new(tc.outputs["Object"], mp.inputs["Vector"]); nt.links.new(mp.outputs[0], n.inputs["Vector"])
    if strength: bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = strength; bp.inputs["Distance"].default_value = dist; nt.links.new(n.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    return n
def metal(c="#ffb834", r=.2, bump=.05):
    k = ("metal", c, r, bump)
    if k not in T._m:
        m, nt, b = _new(k); b.inputs["Base Color"].default_value = lin(c); b.inputs["Metallic"].default_value = 1; b.inputs["Roughness"].default_value = r; n = _noise(nt, b, 7, bump, .03); mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = r * .85; mr.inputs["To Max"].default_value = r * 1.2; nt.links.new(n.outputs["Fac"], mr.inputs["Value"]); nt.links.new(mr.outputs[0], b.inputs["Roughness"])
    return T._m[k]
def cloth(c, sheen=.6, r=.95, bump=.25):
    k = ("cloth", c, sheen)
    if k not in T._m: m, nt, b = _new(k); b.inputs["Base Color"].default_value = lin(c); b.inputs["Roughness"].default_value = r; b.inputs["Sheen Weight"].default_value = sheen; b.inputs["Sheen Roughness"].default_value = .4; b.inputs["Specular IOR Level"].default_value = .15; _noise(nt, b, 90, bump, .006)
    return T._m[k]
def gloss(c, r=.12, coat=1.):
    k = ("gloss", c, r)
    if k not in T._m: m, nt, b = _new(k); b.inputs["Base Color"].default_value = lin(c); b.inputs["Roughness"].default_value = r; b.inputs["Coat Weight"].default_value = coat; b.inputs["Coat Roughness"].default_value = .05
    return T._m[k]
def stone(c, r=.75):
    k = ("stone", c)
    if k not in T._m: m, nt, b = _new(k); b.inputs["Base Color"].default_value = lin(c); b.inputs["Roughness"].default_value = r; _noise(nt, b, 14, .25, .02, 6)
    return T._m[k]
def wood(c="#5a2d16", c2="#2c1208", r=.35, stretch=(1, 1, 9)):
    k = ("wood", c, c2, r, stretch)
    if k not in T._m:
        m, nt, b = _new(k); b.inputs["Roughness"].default_value = r; b.inputs["Coat Weight"].default_value = .4; b.inputs["Coat Roughness"].default_value = .2; n = _noise(nt, b, 3.2, .12, .01, 8, tuple(10 / s for s in stretch)); cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position = .35; cr.color_ramp.elements[1].position = .65; cr.color_ramp.elements[0].color = lin(c2); cr.color_ramp.elements[1].color = lin(c); nt.links.new(n.outputs["Fac"], cr.inputs["Fac"]); nt.links.new(cr.outputs[0], b.inputs["Base Color"])
    return T._m[k]


# ---- shapes ----
def lathe(p, prof, m, loc=(0, 0, 0), seg=96, rot=(0, 0, 0), sx=1., sy=1.):
    """Spin a side-profile [(radius, height)...] into a smooth turned object."""
    pts = []                                    # soften the profile a little
    P = [Vector((r, z)) for r, z in prof]
    for i, q in enumerate(P):
        if 0 < i < len(P) - 1: a, c = P[i-1], P[i+1]; la, lc = (q - a).length, (c - q).length; f = min(.3, .02 / max(la, 1e-6)); g = min(.3, .02 / max(lc, 1e-6)); pts += [q.lerp(a, f), q.lerp(c, g)]
        else: pts.append(q)
    vs, fs = [], []; n = len(pts)
    for j in range(seg): a = j / seg * 2 * pi; vs += [(math.cos(a) * q.x * sx, math.sin(a) * q.x * sy, q.y) for q in pts]
    for j in range(seg):
        for i in range(n - 1): k = (j + 1) % seg; fs.append((j * n + i, k * n + i, k * n + i + 1, j * n + i + 1))
    me = bpy.data.meshes.new("l"); me.from_pydata(vs, [], fs); me.materials.append(m); me.validate(); b = bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b, verts=b.verts, dist=1e-5); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free()
    for f in me.polygons: f.use_smooth = True
    o = link(bpy.data.objects.new("l", me), p); o.location = loc; o.rotation_euler = rot; e = o.modifiers.new("e", "EDGE_SPLIT"); e.split_angle = rad(50); return o
def curve(p, pts, r, m, cyclic=False, taper=None):
    c = bpy.data.curves.new("c", "CURVE"); c.dimensions = "3D"; c.bevel_depth = r; c.bevel_resolution = 8; c.use_fill_caps = True; c.resolution_u = 16; s = c.splines.new("NURBS"); s.points.add(len(pts) - 1); s.use_cyclic_u = cyclic; s.use_endpoint_u = not cyclic; s.order_u = 4 if len(pts) > 3 else 3
    for i, (q, v) in enumerate(zip(s.points, pts)): q.co = (*v, 1); q.radius = taper(i / (len(pts) - 1)) if taper else 1
    c.materials.append(m); return link(bpy.data.objects.new("c", c), p)
def poly(p, pts, depth, m, bev=.02, loc=(0, 0, 0), rot=(0, 0, 0), holes=()):
    c = bpy.data.curves.new("p", "CURVE"); c.dimensions = "2D"; c.fill_mode = "BOTH"; c.extrude = depth / 2; c.bevel_depth = bev; c.bevel_resolution = 3
    for q in (pts, *holes):
        s = c.splines.new("POLY"); s.points.add(len(q) - 1); s.use_cyclic_u = True
        for a, b in zip(s.points, q): a.co = (*b, 0, 1)
    c.materials.append(m); o = link(bpy.data.objects.new("p", c), p); o.location = loc; o.rotation_euler = rot; return o
def words(p, s, loc, size, m, rot=(pi/2, 0, 0), ex=.015, bev=.004, font=None):
    o = text(p, s, loc, size, m, rot, ex, bev)
    f = str(HERE / "fonts/tight800.ttf"); o.data.font = bpy.data.fonts.get("tight") or bpy.data.fonts.load(f); o.data.font.name = "tight"; return o


# ---- the objects ----
def ingot(p=None, s=1., label=True):
    r = empty(p); r.scale = (s,) * 3
    def make():
        bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.scale = (2.4, 1.05, .62); bpy.ops.object.transform_apply(scale=True)
        for v in o.data.vertices:
            if v.co.z > 0: v.co.x *= .87; v.co.y *= .74
        b = o.modifiers.new("b", "BEVEL"); b.width = .075; b.segments = 6; bpy.ops.object.modifier_apply(modifier="b")
    g = metal(); T._obj(T._keep("ingot", make), r, (0, 0, .31), g)
    if label:
        dk = metal("#a8630f", .34)
        poly(r, [(x * .9, y * .27) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .004, metal("#f0aa32", .34), .006, (0, 0, .621)); words(r, "FINE GOLD", (0, .10, .632), .19, dk, (0, 0, 0), .006, .003); words(r, "999.9", (0, -.115, .632), .19, dk, (0, 0, 0), .006, .003)
        words(r, "1 KILO", (0, -.475, .30), .2, dk, (rad(68), 0, 0), .006, .003)
    return r
def bowler(p=None, s=1., c="#17131a", band="#5e1424"):
    r = empty(p); r.scale = (s,) * 3; f = cloth(c, .25)
    dome = [(.60, .0), (.605, .12), (.60, .28), (.57, .42), (.50, .55), (.38, .65), (.22, .70), (0, .715)]; q = []; D = [dome[0], *dome, (-.22, .70)]
    for i in range(1, len(D) - 2):               # a smooth line through the points
        for u in range(8): x = u / 8; q.append(tuple(.5 * (2 * b + (c0 - a) * x + (2 * a - 5 * b + 4 * c0 - d) * x * x + (3 * b - a - 3 * c0 + d) * x ** 3) for a, b, c0, d in zip(*D[i - 1:i + 3])))
    lathe(r, q + [dome[-1]], f, sx=.92, sy=1.08); brim = [(.58, .03), (.70, .0), (.82, .015), (.90, .07), (.925, .13), (.90, .145), (.86, .10), (.80, .055), (.70, .04), (.58, .06)]; o = lathe(r, brim, f, sx=.92, sy=1.08)
    for v in o.data.vertices: v.co.z += (v.co.x / .92) ** 2 * .10 - (v.co.y / 1.08) ** 2 * .05
    lathe(r, [(.612, .035), (.616, .05), (.613, .17), (.606, .18)], gloss(band, .35, .3), sx=.92, sy=1.08); b = box(r, (.565, -.12, .11), (.06, .26, .15), gloss(band, .35, .3), .02); return r
def telephone(p=None, s=1.):
    r = empty(p); r.scale = (s,) * 3; k, g = gloss("#0b0a0e", .1), metal("#e6ae4c", .14)
    lathe(r, [(0, .0), (.56, 0), (.58, .03), (.57, .08), (.50, .13), (.40, .16), (.30, .19), (.20, .23), (.14, .30), (.115, .42), (.10, .60), (.095, 1.1), (.10, 1.42), (.125, 1.46), (.125, 1.52), (.09, 1.55), (0, 1.56)], k)
    for z, R in ((.10, .565), (.235, .205), (1.44, .128)): ring(r, (0, 0, z), R, .018, g, (0, 0, 0))
    can(r, (0, -.03, 1.60), .11, .24, g, .03, (pi/2, 0, 0)); lathe(r, [(.05, 0), (.075, .06), (.08, .12), (.12, .17), (.20, .24), (.235, .30), (.24, .33), (.215, .33), (.17, .27), (.08, .20), (0, .19)], k, (0, -.12, 1.62), rot=(rad(100), 0, 0)); ring(r, (0, -.445, 1.565), .235, .012, g, (rad(100), 0, 0))
    h = empty(r, (.36, .0, 1.18)); h.rotation_euler = (0, rad(6), 0); lathe(h, [(0, -.36), (.06, -.36), (.07, -.33), (.062, -.28), (.055, -.1), (.06, .05), (.085, .10), (.14, .15), (.155, .20), (.155, .25), (.13, .27), (0, .27)], k); ring(h, (0, 0, .12), .115, .012, g, (0, 0, 0)); curve(r, [(0, .02, 1.36), (.12, 0, 1.38), (.22, 0, 1.33), (.28, -.10, 1.30), (.36, -.13, 1.31)], .022, g); curve(r, [(0, .02, 1.36), (.12, 0, 1.38), (.22, 0, 1.33), (.28, .10, 1.30), (.36, .13, 1.31)], .022, g)
    curve(r, [(.37, 0, .84), (.44, .1, .5), (.72, .25, .1), (.8, .5, .03), (.45, .75, .03), (.1, .55, .03)], .022, cloth("#3a1a12", .2)); return r, h
def flag(p=None, s=1.):
    r = empty(p); r.scale = (s,) * 3; g = metal("#e6ae4c", .14); lathe(r, [(0, 0), (.30, 0), (.31, .03), (.29, .07), (.16, .11), (.07, .15), (.035, .22), (.028, .3)], g); can(r, (0, 0, 1.15), .02, 1.9, g, .004); lathe(r, [(.02, 0), (.05, .02), (.055, .06), (.03, .1), (.012, .17), (0, .2)], g, (0, 0, 2.08))
    if "jack" not in bpy.data.images:
        w, h = 600, 360; y, x = np.mgrid[0:h, 0:w].astype(float); X, Y = x - w/2 + .5, y - h/2 + .5; im = np.zeros((h, w, 4)); blue, wt, rd = (.02, .05, .22, 1), (.88, .86, .80, 1), (.55, .02, .04, 1); L = math.hypot(w, h); im[:] = blue; d1, d2 = (X * h - Y * w) / L, (X * h + Y * w) / L; im[(abs(d1) < 36) | (abs(d2) < 36)] = wt
        side = np.where(X < 0, 1, -1); im[((d1 * side > 0) & (d1 * side < 24)) | ((d2 * side < 0) & (d2 * side > -24))] = rd; im[(abs(X) < 60) | (abs(Y) < 60)] = wt; im[(abs(X) < 36) | (abs(Y) < 36)] = rd; I = bpy.data.images.new("jack", w, h, float_buffer=True); I.colorspace_settings.name = "Linear Rec.709"; I.pixels = im.ravel().tolist(); I.pack()
    m, nt, b = _new("jackm"); t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images["jack"]; nt.links.new(t.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .75; b.inputs["Sheen Weight"].default_value = .4
    nx, nz = 60, 24; W, H, z0 = 1.55, .93, 1.12; me = bpy.data.meshes.new("cloth"); vs = [(i / nx * W, 0, z0 + k / nz * H) for k in range(nz + 1) for i in range(nx + 1)]; fs = [(k * (nx+1) + i, k * (nx+1) + i + 1, (k+1) * (nx+1) + i + 1, (k+1) * (nx+1) + i) for k in range(nz) for i in range(nx)]; me.from_pydata(vs, [], fs); uv = me.uv_layers.new()
    for l in me.loops: v = me.vertices[l.vertex_index].co; uv.data[l.index].uv = (v.x / W, (v.z - z0) / H)
    me.materials.append(m); [setattr(q, "use_smooth", True) for q in me.polygons]; o = link(bpy.data.objects.new("cloth", me), r)
    def wave(u):
        for v, (x0, _, zz) in zip(me.vertices, vs): x = x0 / W; q = (zz - z0) / H; a = 2 * pi * u; v.co = (x0 * (.97 - .02 * math.sin(x * 5 - a)), (math.sin(x * 7.5 - a) * .15 + math.sin(x * 13 - 2 * a + q * 2) * .045) * min(1, x * 1.6), zz - .10 * x * x + .035 * math.sin(x * 6 - a + 1) * x)
        me.update()
    wave(0); return r, wave
def disc(p, R, c="#efe2c4", rim="#e6ae4c"): lathe(p, [(0, -.22), (R - .03, -.22), (R, -.19), (R, -.03), (R - .03, 0), (0, 0)], stone(c, .6)); ring(p, (0, 0, -.11), R + .005, .025, metal(rim, .2), (0, 0, 0))
def arch(w, h, n=14): return [(-w/2, 0), (w/2, 0)] + [(w/2 * math.cos(a), h - w/2 + w/2 * 1.15 * math.sin(a)) for a in [i / n * pi for i in range(n + 1)]]
def london(p=None):
    r = empty(p); c, c2, dk, g = stone("#e9d9b4"), stone("#d9c394"), stone("#5b3d22"), metal("#e6ae4c", .2); disc(r, 2.0); R = random.Random(3)
    t = empty(r, (.05, .1, 0)); w = .62; box(t, (0, 0, 1.55), (w, w, 3.1), c, .02); box(t, (0, 0, .15), (w + .14, w + .14, .3), c2, .02)
    for z in (.75, 1.35, 1.95, 2.55): box(t, (0, 0, z), (w + .06, w + .06, .05), c2, .01)
    for k in (-1, 1):
        for j in (-1, 1): box(t, (k * w/2, j * w/2, 1.55), (.09, .09, 3.12), c2, .02); lathe(t, [(.05, 0), (.05, .2), (.07, .22), (0, .55)], c2, (k * .33, j * .33, 3.62), 16)
        for i in range(-1, 2): [box(t, (i * .16, k * (w/2 + .003), z), (.07, .02, .42), dk, .004) for z in (1.05, 1.65, 2.25)]; [box(t, (k * (w/2 + .003), i * .16, z), (.02, .07, .42), dk, .004) for z in (1.05, 1.65, 2.25)]
    box(t, (0, 0, 3.25), (w + .14, w + .14, .78), c, .02); box(t, (0, 0, 3.66), (w + .24, w + .24, .07), c2, .02); box(t, (0, 0, 2.86), (w + .22, w + .22, .06), c2, .02)
    for rot in range(4): e = empty(t, (0, 0, 3.26)); e.rotation_euler = (0, 0, rot * pi/2); can(e, (0, -.39, 0), .29, .03, gloss("#fffaf0", .3), .005, (pi/2, 0, 0)); ring(e, (0, -.41, 0), .29, .025, g); box(e, (0, -.415, .09), (.025, .02, .2), dk, .005); box(e, (.06, -.415, .03), (.14, .02, .03), dk, .005, (0, -.5, 0)); [box(e, (.235 * math.sin(a), -.41, .235 * math.cos(a)), (.016, .012, .045), dk, .002, (0, a, 0)) for a in [i * pi / 6 for i in range(12)]]
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=.60, radius2=.2, depth=.62); o = bpy.context.object; o.parent = t; o.location = (0, 0, 4.0); o.rotation_euler = (0, 0, pi/4); o.data.materials.append(dk); box(t, (0, 0, 4.4), (.27, .27, .22), c, .01); bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=.24, radius2=.0, depth=.85); o = bpy.context.object; o.parent = t; o.location = (0, 0, 4.92); o.rotation_euler = (0, 0, pi/4); o.data.materials.append(dk); ball(t, (0, 0, 5.38), .045, g)
    for i in range(15):
        a = 2.5 + i / 14 * 4.45; d = 1.42 + .12 * R.random(); x, y = math.cos(a) * d, math.sin(a) * d; h = .5 + .75 * R.random() * (1 if y > -.3 else .4); w = .40 + .1 * R.random(); e = empty(r, (x, y, 0)); e.rotation_euler = (0, 0, a + pi/2); q = [c, c2, stone("#c9ae7c")][i % 3]; box(e, (0, 0, h/2), (w, w, h), q, .015); poly(e, [(-w/2 - .03, 0), (w/2 + .03, 0), (0, .24)], w, dk, .008, (0, 0, h), (pi/2, 0, 0)); box(e, (w * .28, .05, h + .2), (.07, .07, .22), c2, .01)
        for zz in range(int(h / .24)): [box(e, (xx * w, -w/2, .16 + zz * .24), (.07, .02, .11), dk, .004) for xx in (-.25, .25)]
    for x in (-.95, .85): lathe(r, [(.07, 0), (.03, .06), (.02, .5), (.05, .52), (.06, .64), (.0, .7)], dk, (x, -1.35, 0), 16)
    return r
def desks(p=None):
    r = empty(p); disc(r, 2.9, "#7b1a2a"); ring(r, (0, 0, .0), 2.6, .02, metal("#e6ae4c", .25), (0, 0, 0)); ring(r, (0, 0, .0), 2.5, .008, metal("#e6ae4c", .25), (0, 0, 0)); wd, wd2 = wood(), wood("#6d3a1d", "#3a1a0c")
    for i in range(5):
        a = rad(-90 + (i - 2) * 66 + 180); e = empty(r, (math.cos(a) * 1.72, math.sin(a) * 1.72, 0)); e.rotation_euler = (0, 0, a - pi/2 + pi); e.scale = (.78,) * 3
        box(e, (0, 0, .86), (1.55, .85, .08), wd2, .03); box(e, (0, 0, .905), (1.3, .62, .012), cloth("#14533f", .3), .004)
        for k in (-1, 1): box(e, (k * .55, 0, .42), (.36, .72, .82), wd, .02); [(box(e, (k * .55, -.37, z), (.28, .03, .2), wd2, .01), ball(e, (k * .55, -.395, z), .022, metal("#e6ae4c", .2))) for z in (.2, .43, .66)]
        q, _ = telephone(e, .42); q.location = (-.42, .05, .91); f, _ = flag(e, .40); f.location = (.32, .08, .91); b = bowler(e, .44); b.location = (0, .98, 1.02); ball(e, (0, .98, .92), (.2, .2, .22), cloth("#26202c", .3)); T.ball(e, (0, 1.0, .52), (.36, .24, .4), cloth("#26202c", .3))
    q = empty(r, (0, 0, 0)); lathe(q, [(0, 0), (.42, 0), (.44, .04), (.36, .1), (.3, .5), (.36, .58), (.44, .62), (0, .62)], wd); g = ingot(q, .33); g.location = (0, 0, .62); return r
def globe(p=None):
    r = empty(p); s = empty(r, (0, 0, 0)); R = 1.5; ball(s, (0, 0, 0), R, gloss("#3d0a18", .28, .6)); d = json.load(open(HERE / "data/land-110m.json")); sc, tr = d["transform"]["scale"], d["transform"]["translate"]; arcs = []
    for a in d["arcs"]:
        x = y = 0; q = []
        for dx, dy in a: x += dx; y += dy; q.append((x * sc[0] + tr[0], y * sc[1] + tr[1]))
        arcs.append(q)
    bm = bmesh.new(); rings = []
    for g in d["objects"]["land"]["geometries"]:
        for pg in g["arcs"]:
            q = []
            for a in pg[0]: seg = arcs[a] if a >= 0 else arcs[~a][::-1]; q += seg if not q else seg[1:]
            rings.append(np.array(q))
    lon, lat = np.meshgrid(np.arange(-180, 180, .75) + .375, np.arange(-84, 84, .75) + .375); P = np.c_[lon.ravel(), lat.ravel()]; inside = np.zeros(len(P), bool)
    for q in rings:                              # which grid squares are land: count crossings along each row
        x0, y0, x1, y1 = q[:-1, 0], q[:-1, 1], q[1:, 0], q[1:, 1]; hit = np.zeros(len(P), bool)
        for a, b, c, d2 in zip(x0, y0, x1, y1):
            if b != d2: m = (P[:, 1] > min(b, d2)) & (P[:, 1] <= max(b, d2)); hit[m] ^= P[m, 0] < a + (P[m, 1] - b) * (c - a) / (d2 - b)
        inside |= hit
    G = inside.reshape(lon.shape); vs, fs, ix = [], [], {}
    def v(i, j):
        k = (i, j % 480)
        if k not in ix: la, lo = rad(-84 + i * .75), rad(-180 + j * .75); ix[k] = len(vs); vs.append((R * math.cos(la) * math.cos(lo), R * math.cos(la) * math.sin(lo), R * math.sin(la)))
        return ix[k]
    for i, j in zip(*np.nonzero(G)): fs.append((v(i, j), v(i, j + 1), v(i + 1, j + 1), v(i + 1, j)))
    me = bpy.data.meshes.new("land"); me.from_pydata(vs, [], fs); me.materials.append(metal("#ffc04a", .3, .15)); o = link(bpy.data.objects.new("land", me), s); q = o.modifiers.new("s", "SMOOTH"); q.iterations = 4; q = o.modifiers.new("t", "SOLIDIFY"); q.thickness = .045; q.offset = 1; [setattr(f, "use_smooth", True) for f in me.polygons]
    for la in (-60, -30, 0, 30, 60): ring(s, (0, 0, R * math.sin(rad(la))), R * math.cos(rad(la)), .004, metal("#b9803a", .3), (0, 0, 0))
    return s
def coin2(p=None):
    r = empty(p); a, b = metal("#ffb834", .24, .08), metal("#b8701a", .34); prof = [(0, -.07), (.86, -.07), (.87, -.09), (.98, -.09), (1.0, -.07), (1.0, .07), (.98, .09), (.87, .09), (.86, .07), (0, .07)]; e = empty(r); e.rotation_euler = (pi/2, 0, 0); lathe(e, prof, a, seg=160)
    for i in range(120): t = i / 120 * 2 * pi; box(e, (math.cos(t), math.sin(t), 0), (.02, .022, .13), a, .004, (0, 0, t))
    for k, s in ((1, "$"), (-1, "₹")):
        words(r, s, (0, -k * .075, .0), 1.5, b, (pi/2, 0, 0 if k > 0 else pi), .035, .014)
        for i in range(60): t = i / 60 * 2 * pi; ball(r, (math.cos(t) * .78, -k * .07, math.sin(t) * .78), .016, a)
    return r
def balance(p=None):
    r = empty(p); g = metal("#e6ae4c", .15); lathe(r, [(0, 0), (.75, 0), (.77, .04), (.72, .1), (.45, .15), (.2, .22), (.09, .34), (.07, .6), (.10, .66), (.07, .72), (.055, 1.5), (.05, 2.35), (.1, 2.42), (.1, 2.5), (.05, 2.56), (.0, 2.72)], g); bm = empty(r, (0, -.02, 2.38)); curve(bm, [(-1.35, 0, .0), (-.9, 0, .12), (-.3, 0, .06), (0, 0, .03), (.3, 0, .06), (.9, 0, .12), (1.35, 0, 0)], .045, g, taper=lambda u: .6 + 1.2 * (1 - abs(2 * u - 1))); ball(bm, (0, 0, .03), .11, g); pans = []
    for k in (-1, 1):
        q = empty(r); [curve(q, [(0, 0, 0), (math.cos(t) * .28, math.sin(t) * .28, -.55), (math.cos(t) * .56, math.sin(t) * .56, -1.12)], .012, g) for t in (rad(90), rad(210), rad(330))]; ring(q, (0, 0, 0), .05, .014, g); lathe(q, [(0, -1.25), (.25, -1.235), (.45, -1.19), (.57, -1.12), (.585, -1.12), (.46, -1.215), (.25, -1.26), (0, -1.275)], g); pans.append((k, q))
    i = ingot(pans[1][1], .36); i.location = (0, 0, -1.235); c = coin2(pans[0][1]); c.scale = (.36,) * 3; c.location = (0, .05, -.87); c.rotation_euler = (rad(-8), 0, pi)
    def tilt(a): bm.rotation_euler = (0, a, 0); [setattr(q, "location", (k * 1.35 * math.cos(a), -.02, 2.38 - k * 1.35 * math.sin(a))) for k, q in pans]
    tilt(0); return r, tilt
def stamp(p=None):
    r = empty(p); w = wood("#8a4a22", "#5a2a10", .25); g = metal("#e6ae4c", .15); box(r, (0, 0, .13), (1.5, .9, .1), gloss("#8c1220", .5, 0), .02); box(r, (0, 0, .3), (1.56, .96, .26), w, .05); lathe(r, [(.22, .42), (.2, .5), (.12, .62), (.11, .85), (.17, 1.05), (.27, 1.25), (.3, 1.42), (.26, 1.58), (.14, 1.68), (0, 1.7)], w); ring(r, (0, 0, .46), .215, .03, g, (0, 0, 0)); return r
def gateway(p=None):
    r = empty(p); c, c2, dk, g = stone("#e2b878"), stone("#cf9d58"), stone("#5a3214"), metal("#e6ae4c", .2); disc(r, 2.3); f = lambda x, w, h, d, m, holes, y=0, z=0: poly(r, [(-w/2, 0), (w/2, 0), (w/2, h), (-w/2, h)], d, m, .012, (x, y, z), (pi/2, 0, 0), holes)
    f(0, 1.5, 2.15, 1.0, c, [arch(.86, 1.75)]); [f(k * 1.18, .86, 1.5, .85, c, [arch(.42, 1.05)]) for k in (-1, 1)]; box(r, (0, .3, .95), (.9, .05, 1.8), dk, .01); [box(r, (k * 1.18, .3, .6), (.45, .05, 1.1), dk, .01) for k in (-1, 1)]
    for z, w in ((2.17, 1.66), (1.92, 1.56)): box(r, (0, 0, z), (w, 1.12 if z > 2 else 1.04, .07), c2, .015)
    for k in (-1, 1): box(r, (k * 1.18, 0, 1.53), (.98, .97, .07), c2, .015); box(r, (k * 1.18, 0, 1.28), (.9, .89, .04), c2, .01)
    for k in (-1, 1):
        for j in (-1, 1):
            x, y = k * .72, j * .46; can(r, (x, y, 1.1), .13, 2.2, c2, .01); [can(r, (x, y, z), .15, .05, c, .01) for z in (.1, .7, 1.4, 2.2)]; [can(r, (x + .08 * math.cos(t), y + .08 * math.sin(t), 2.42), .014, .36, c, .003) for t in [i * pi/3 for i in range(6)]]; lathe(r, [(.16, 0), (.17, .03), (.13, .05), (.14, .12), (.11, .22), (.05, .29), (.015, .32), (.012, .42), (0, .44)], c, (x, y, 2.6), 40)
    lathe(r, [(.44, 0), (.46, .05), (.42, .07), (.43, .2), (.36, .38), (.2, .5), (.04, .55), (.02, .6), (0, .72)], c, (0, 0, 2.2), 64); [box(r, (0, -.53, .1 + i * .09), (.1, .02, .05), c2, .004) for i in ()]
    for i in range(3): box(r, (0, -.75 - i * .16, .1 - i * .035), (3.4 + i * .1, .18, .2 - i * .06), c2, .01)
    for x in (-1.75, 1.8): curve(r, [(x, -.7, 0), (x + .03, -.7, .5), (x - .05, -.7, 1.0)], .035, dk); [curve(r, [(x - .05, -.7, 1.0), (x - .05 + .25 * math.cos(t), -.7 + .25 * math.sin(t), 1.12), (x - .05 + .46 * math.cos(t), -.7 + .46 * math.sin(t), .86)], .035, stone("#7a8a3a"), taper=lambda u: 1.3 - u) for t in [i * 2 * pi / 8 for i in range(8)]]
    return r
def jewels(p=None):
    r = empty(p); v, g = cloth("#7b1024", .25), metal("#ffc04a", .13); ru = gloss("#a3001c", .05); lathe(r, [(0, 0), (1.45, 0), (1.52, .08), (1.52, .22), (1.42, .32), (1.1, .37), (0, .38)], v); ring(r, (0, 0, .04), 1.53, .03, g, (0, 0, 0)); R = random.Random(2)
    lathe(r, [(0, .38), (.34, .38), (.33, .5), (.29, 1.5), (.27, 1.62), (.2, 1.7), (0, 1.72)], v, (-.32, .25, 0))
    for i, z in enumerate((.62, .80, .98, 1.16, 1.34)):
        e = empty(r, (-.32, .25, z)); e.rotation_euler = (rad(6 * (R.random() - .5)), rad(8 * (R.random() - .5)), i); RR = .47; ring(e, (0, 0, 0), RR, .055, g, (0, 0, 0))
        for j in range(36): t = j / 36 * 2 * pi; ball(e, (math.cos(t) * (RR + .05), math.sin(t) * (RR + .05), 0), .032 if (i + j) % 3 else .038, ru if (i % 2 == 0 and j % 3 == 0) else g)
    e = empty(r, (.72, -.55, .62)); e.rotation_euler = (rad(78), 0, rad(24)); ring(e, (0, 0, 0), .22, .04, g, (0, 0, 0)); ball(e, (0, .29, 0), (.11, .09, .11), ru); [ball(e, (math.cos(t) * .12, .27, math.sin(t) * .12), .028, g) for t in [i * pi/5 for i in range(10)]]
    pts = [(math.cos(t) * .62 + .72, math.sin(t) * .52 + .32, .41 + .03 * math.sin(t * 3)) for t in [i / 40 * 2 * pi for i in range(40)]]
    for i, q in enumerate(pts): ball(r, q, .055 if i % 4 else .07, ru if i % 8 == 0 else g)
    return r
def monitor(p=None):
    r = empty(p); a, k = metal("#d9d4cc", .3), gloss("#08070a", .15); box(r, (0, 0, 1.55), (3.3, .12, 2.05), a, .05); box(r, (0, -.055, 1.55), (3.2, .03, 1.95), k, .03); box(r, (0, .15, .55), (.45, .08, 1.0), a, .03); box(r, (0, .1, .03), (1.3, .75, .06), a, .03); return r
def clockface(p=None):
    r = empty(p); g = metal("#e6ae4c", .15); lathe(r, [(0, -.1), (1.12, -.1), (1.2, -.02), (1.2, .08), (1.12, .16), (1.02, .14), (.98, .06), (0, .06)], g, rot=(pi/2, 0, 0)); can(r, (0, -.065, 0), .99, .01, gloss("#fbf3e0", .4, .2), .002, (pi/2, 0, 0)); k = mat("#1b1418", .4)
    for i in range(60): t = i / 60 * 2 * pi; L = .11 if i % 5 == 0 else .045; box(r, (math.sin(t) * (.92 - L/2), -.075, math.cos(t) * (.92 - L/2)), (.032 if i % 5 == 0 else .012, .01, L), k, .002, (0, t, 0))
    return r
def plane(p=None):
    r = empty(p); w, m, g = gloss("#f6ecd6", .25), gloss("#8a1428", .2), metal("#e6ae4c", .15)
    lathe(r, [(0, -1.9), (.06, -1.88), (.16, -1.6), (.30, -1.0), (.42, -.3), (.46, .3), (.44, .8), (.34, 1.2), (.18, 1.42), (0, 1.5)], w, rot=(0, pi/2, 0)); lathe(r, [(.305, -1.0), (.425, -.3), (.465, .3), (.445, .8), (.40, 1.0)], m, rot=(0, pi/2, 0), sx=.25, sy=1.012) if 0 else None
    for y in (-1, 1): box(r, (.15, y * 1.35, -.12), (.85, 2.3, .1), w, .045, (0, 0, y * .12)); lathe(r, [(0, -.5), (.1, -.45), (.19, 0), (.2, .3), (.15, .42), (0, .45)], m, (.42, y * .95, -.25), rot=(0, pi/2, 0)); [box(r, (.9, y * .95, -.25), (.02, .06, .62), g, .01, (a, 0, 0)) for a in (.4, .4 + pi/2)]; box(r, (-1.6, y * .45, .1), (.45, .8, .06), w, .03)
    poly(r, [(-1.95, 0), (-1.25, 0), (-1.65, .85), (-1.95, .85)], .07, m, .02, (0, 0, .12), (pi/2, 0, 0))
    for i in range(7): ball(r, (-.75 + i * .24, -.40 - .02 * min(i, 5), .13), (.055, .04, .07), gloss("#24303c", .05))
    ball(r, (1.12, 0, .2), (.2, .24, .13), gloss("#24303c", .05)); return r


# ---- photography ----
def studio(cam=(0, -9, 3), at=(0, 0, 1), span=4.2, warm=1.):
    sc = bpy.context.scene; w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes["Background"]; tc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); cr = nt.nodes.new("ShaderNodeValToRGB"); nt.links.new(tc.outputs["Generated"], sp.inputs[0]); nt.links.new(sp.outputs["Z"], cr.inputs[0]); nt.links.new(cr.outputs[0], bg.inputs[0]); e = cr.color_ramp.elements; e[0].position, e[0].color = 0, (.10, .05, .03, 1); e[1].position, e[1].color = 1, (.95, .86, .72, 1); q = e.new(.46); q.color = (.30, .19, .12, 1); q = e.new(.56); q.color = (.62, .50, .36, 1); bg.inputs[1].default_value = 1.
    def soft(p, s, e, c):
        l = bpy.data.lights.new("l", "AREA"); l.shape = "RECTANGLE"; l.size, l.size_y = s; l.energy = e; l.color = c; o = link(bpy.data.objects.new("l", l)); o.location = p; o.rotation_euler = (Vector(at) - Vector(p)).to_track_quat("-Z", "Y").to_euler()
    soft((-5, -5.5, 6.5), (2.6, 4), 900, (1, .94, .85)); soft((6, -3, 3.5), (1.2, 5), 420, (1, .88, .72)); soft((1.5, 5, 6), (5, 1.2), 700, (1, .9, .78)); soft((-6, 2, 2), (1, 4), 260, (.85, .9, 1)); d = (Vector(cam) - Vector(at)).normalized(); side = Vector((0, 0, 1)).cross(d).normalized(); soft(tuple(Vector(at) + d * 10 - side * 3.2 + Vector((0, 0, 3.4))), (7, 4.2), 820, (1, .95, .86))
    c = bpy.data.cameras.new("c"); c.type = "PERSP"; c.lens = 90; o = link(bpy.data.objects.new("c", c)); d = Vector(cam) - Vector(at); d.normalize(); D = span * 90 / 36; o.location = Vector(at) + d * D; o.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); sc.camera = o
def J(cam, at, span, build, n=1, move=None, res=1000): return dict(cam=cam, at=at, span=span, build=build, n=n, move=move, res=res)
def still(f): return lambda: (f(), None)
def _spin(f, a0, a1):
    def b(): r = f(); r = r[0] if isinstance(r, tuple) else r; return r, lambda u: setattr(r, "rotation_euler", (0, 0, rad(mix(a0, a1, u))))
    return b
def _flag(): return flag()
def _bal(): r, t = balance(); return r, lambda u: t(rad(mix(-13, 13, u)))
JOBS = dict(
    ingot=J((0, -8, 4.2), (0, 0, .3), 3.3, _spin(ingot, -42, 42), 36, res=820), bowler=J((1.6, -8, 1.9), (0, 0, .33), 2.35, still(bowler), res=800), telephone=J((-1.5, -8, 2.0), (.1, 0, .95), 2.6, still(telephone), res=1000),
    flag=J((-.8, -9, 1.6), (.66, 0, 1.12), 2.75, _flag, 30, res=760), london=J((-2.6, -8, 3.8), (0, 0, 2.35), 6.4, still(london), res=1300), desks=J((0, -7, 6.2), (0, 0, .35), 7.0, still(desks), res=1300),
    globe=J((0, -8, 2.4), (0, 0, 0), 3.4, _spin(globe, -90 + 15, -90 - 82), 44, res=820), coin=J((0, -9, .6), (0, 0, 0), 2.4, _spin(coin2, 0, 180), 30, res=740), balance=J((0, -9, 2.0), (0, 0, 1.4), 4.1, _bal, 21, res=860),
    stamp=J((-2.5, -8, 3.5), (0, 0, .8), 2.6, still(stamp), res=800), gateway=J((-2.4, -8, 2.7), (0, 0, 1.25), 5.4, still(gateway), res=1200), jewels=J((0, -8, 4.6), (0, 0, .72), 3.9, still(jewels), res=1100),
    monitor=J((0, -9, 1.55), (0, 0, 1.28), 3.7, still(monitor), res=1000), clock=J((0, -9, 0), (0, 0, 0), 2.6, still(clockface), res=700), plane=J((1.4, -8, 1.6), (-.2, 0, .1), 4.6, still(plane), res=1000))

def main(JOBS, bright=(), loops=()):
    P = argparse.ArgumentParser(); P.add_argument("out"); P.add_argument("--only"); P.add_argument("--quick", action="store_true"); P.add_argument("--ev", type=float, default=-.45); P.add_argument("--threads", type=int, default=0); P.add_argument("--samples", type=int, default=0); a = P.parse_args(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    for name, j in JOBS.items():
        if a.only and name not in a.only.split(","): continue
        n = j["n"]; fr = [0, n // 2, n - 1] if a.quick and n > 1 else range(n); fs = [(i, out / (f"{name}.png" if n == 1 else f"{name}/{i:03d}.png")) for i in fr]; fs = [x for x in fs if not x[1].exists()]
        if not fs: continue
        T.reset(); t0 = time.time(); r, mv = j["build"](); studio(j["cam"], j["at"], j["span"]); sc = bpy.context.scene; R = sc.render; R.engine = "CYCLES"; R.resolution_x = R.resolution_y = 380 if a.quick else j["res"]; R.film_transparent = True; R.use_persistent_data = True; R.image_settings.file_format = "PNG"; R.image_settings.color_mode = "RGBA"; c = sc.cycles; c.samples = a.samples or (12 if a.quick else (14 if n > 1 else 30)); c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 6; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.caustics_reflective = c.caustics_refractive = False; sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "Medium High Contrast" if 0 else "None"; sc.view_settings.exposure = a.ev + (.4 if name in bright else 0)
        if a.threads: R.threads_mode = "FIXED"; R.threads = a.threads
        for i, p in fs:
            if mv: mv(i / (n if name in loops else n - 1))
            R.filepath = str(p); bpy.ops.render.render(write_still=True)
        print("DONE", name, len(fs), round(time.time() - t0, 1), "s", flush=True)

if __name__ == "__main__": main(JOBS, ("ingot", "coin", "globe", "balance", "clock"), ("flag",))
