"""What a driver sees in fog, worked out ray by ray: light leaves the headlamps, drops send some of it back (that is the white wall), the rest reaches the road and the trolley.
    see(mode, z, t)  -> picture (H, W, 3) for mode "high", "low" or "lamp", a trolley z metres ahead
python3 light.py     -> sim/high.npy ... and sim/range.json: how far away the trolley can be made out"""
import sys, json, pathlib, numpy as np, cv2
cv2.setNumThreads(2); W, H, L = 1080, 1000, 4                       # full picture, and the fog is worked out at a quarter of it
BETA, EYE, F, HOR = .052, (.38, 1.22), 900., 430                    # fog: one can see about 60 m by day. Eye: right-hand driver; focal length and horizon in pixels
LAMPS = [(-.72, .68), (.72, .68)]; LOWS = [(-.66, .34), (.66, .34)]
def beam(mode, ax, ay):
    """brightness of one lamp in a direction (degrees right, degrees up)"""
    g = lambda q, w: np.exp(-(q / w) ** 2)
    if mode == "high": return 1.0 * g(ax, 7) * g(ay, 3.2) + .34 * g(ax, 17) * g(ay, 7)
    cut = 1 / (1 + np.exp((ay + .8) / .28)); return cut * (.95 * g(ax - 1.5, 15) * g(ay + 1.9, 2.3) + .30 * g(ax, 30) * g(ay + 5, 6))
def fogl(ax, ay): return .55 / (1 + np.exp((ay + 1.3) / .3)) * np.exp(-(ax / 38) ** 2) * np.exp(-((ay + 4) / 5) ** 2)
def phase(c): hg = lambda g: (1 - g * g) / (1 + g * g - 2 * g * c) ** 1.5 / (4 * np.pi); return .88 * hg(.82) + .12 * hg(-.55)
def lamps(mode): return [(x, y, lambda a, b, m=("high" if mode == "high" else "low"): beam(m, a, b)) for x, y in LAMPS] + ([(x, y, fogl) for x, y in LOWS] if mode == "lamp" else [])
def arrive(mode, X, Y, Z):
    """light that reaches a point, lamp by lamp: (strength, unit direction)"""
    o = []
    for lx, ly, I in lamps(mode): dx, dy, dz = X - lx, Y - ly, np.maximum(Z - 1.4, 1e-3); d = np.sqrt(dx * dx + dy * dy + dz * dz); o.append((I(np.degrees(np.arctan2(dx, dz)), np.degrees(np.arctan2(dy, np.hypot(dx, dz)))) / d ** 2 * np.exp(-BETA * d), dx / d, dy / d, dz / d))
    return o
yy, xx = np.mgrid[0:H // L, 0:W // L].astype(np.float32); DX, DY = (xx * L + L / 2 - W / 2) / F, (HOR - yy * L - L / 2) / F; N = np.sqrt(DX ** 2 + DY ** 2 + 1); DX, DY, DZ = DX / N, DY / N, 1 / N
def veil(mode, zmax, dens=None):
    """light sent back by the drops between the eye and the thing behind"""
    out = np.zeros_like(DX); road = np.where(DY < -1e-4, EYE[1] / np.maximum(-DY, 1e-4), 1e9); s0 = 1.5; edges = s0 * (70 / s0) ** np.linspace(0, 1, 46)
    for a, b in zip(edges[:-1], edges[1:]):
        s = (a + b) / 2; X, Y, Z = EYE[0] + DX * s, EYE[1] + DY * s, DZ * s; on = (s < road) & (Z < zmax); k = BETA * (b - a) * np.exp(-BETA * s) * on
        if dens is not None: k = k * (1 + dens(s))
        for E_, ux, uy, uz in arrive(mode, X, Y, Z): out += k * E_ * phase(-(ux * DX + uy * DY + uz * DZ))
    return out
def ground(mode):
    """the road's brightness, before its own colour"""
    s = EYE[1] / np.maximum(-DY, 1e-3); X, Z = EYE[0] + DX * s, DZ * s; o = np.zeros_like(DX)
    for E_, ux, uy, uz in arrive(mode, X, np.zeros_like(X), Z): o += E_ * np.maximum(-uy, .02)
    return np.where(DY < -2e-3, o / np.pi * np.exp(-BETA * np.minimum(s, 400)), 0), X, Z
def thing(mode, z):
    """the back of the trolley, straight on"""
    X, Y = EYE[0] + DX / DZ * z, EYE[1] + DY / DZ * z; o = np.zeros_like(DX)
    for E_, ux, uy, uz in arrive(mode, X, Y, np.full_like(X, z)): o += E_ * uz
    return o / np.pi * np.exp(-BETA * np.sqrt(z * z + 1.)), X, Y
def contrast(mode, z):
    """how much the trolley stands out from the fog round it"""
    v0, v1 = veil(mode, 1e9), veil(mode, z); t, X, Y = thing(mode, z); body = (np.abs(X) < 1.25) & (Y > .55) & (Y < 2.3); near = (np.abs(X) < 3.2) & (np.abs(X) > 1.5) & (Y > .55) & (Y < 2.3); a, b = (v1 + .16 * t)[body].mean(), v0[near].mean(); return abs(a - b) / (b + 2.5e-7)
if __name__ == "__main__":
    R = {}
    for m in ("high", "low", "lamp"): zs = np.arange(6, 70, 1.); c = [contrast(m, z) for z in zs]; ok = [z for z, q in zip(zs, c) if q > .06]; R[m] = float(max(ok)) if ok else 0.; print(m, "trolley seen from", R[m], "m; contrast at 12, 20, 30, 40 m:", [round(float(contrast(m, z)), 3) for z in (12, 20, 30, 40)], "veil", float(veil(m, 1e9).mean()))
    json.dump(R, open("sim/range.json", "w"))
