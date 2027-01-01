"""Works out every picture of light the film needs, once. python3 prep.py high|low|lamp|side  ->  sim/*.npz, sim/side_*.npy; python3 prep.py range -> sim/range.json"""
import sys, json, numpy as np, pathlib
import light as L, cv2
what = sys.argv[1]; pathlib.Path("sim").mkdir(exist_ok=True); ZS = np.array([7, 9, 12, 16, 21, 28, 38, 52.])
if what in ("high", "low", "lamp"):
    road, X, Z = L.ground(what); near, th = [], []
    for z in ZS: near.append(L.spread(L.veil(what, z).astype(np.float32))); th.append(L.thing(what, z)[0])
    np.savez(f"sim/{what}.npz", z=ZS, full=L.spread(L.veil(what, 1e9).astype(np.float32)), road=road.astype(np.float32), near=np.array(near, np.float32), thing=np.array(th, np.float32), gain=np.float32(1)); print(what, "veil", float(L.veil(what, 1e9).max()), "road", float(road.max()), "thing 24 m", float(np.interp(24, ZS, [q.max() for q in th])))
if what == "side":                                                     # light scattered towards someone standing beside the road; 54 px a metre, lamp at pixel (356, 708)
    H, W = 250, 270; y, x = np.mgrid[0:H, 0:W] * 4 + 2.; dx, dy = (x - 352) / 54, (708 - y) / 54; d = np.hypot(dx, dy) + .25; ang = np.degrees(np.arctan2(dy, dx))
    for m in ("high", "low"): I = cv2.GaussianBlur((L.beam(m, np.zeros_like(ang), ang)).astype(np.float32), (0, 0), 3) * (dx > 0) * (y < 800); a = I / (d + 1.2) * np.exp(-.07 * d); np.save(f"sim/side_{m}.npy", (1 - np.exp(-a * (7 if m == "high" else 15))).astype(np.float32) ** .5); print(m, a.mean())
if what == "range":                                                     # how far the white line (2 % or more brighter than what is round it, 5 % is our limit) and the dark trolley stand out
    R = {}
    for m in ("high", "low", "lamp"):
        v, g = L.spread(L.veil(m, 1e9).astype(np.float32)), L.ground(m)[0]; c = []; zs = np.arange(5, 45, .5)
        for z in zs: a, b = int((L.HOR + L.EYE[1] / z * L.F) / L.L), int((540 + (1.85 - L.EYE[0]) / z * L.F) / L.L); c.append(g[a, b] * .77 / (v[a, b] + g[a, b] * .03))
        R[m] = float(max([z for z, q in zip(zs, c) if q >= .05] or [0])); print(m, "white line seen from", R[m], "m")
    json.dump(R, open("sim/range.json", "w"))
