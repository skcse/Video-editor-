"""Two true flows, worked out once. python3 sim.py [heat steam]  -> sim/NAME.npy (30 pictures a second) and sim/NAME.json
heat:  the water in the tank (264 x 328 picture units, cells of 3) warmed by the copper loops: hot water rises and gathers on top
steam: the tank bursts at the bottom; hot water turns into steam on the spot and pushes the air of the bathroom away (1080 x 1000, cells of 5)"""
import sys, json, pathlib, numpy as np, cv2
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "flow")); from flow import Flow, blob
def save(name, fr, lv): pathlib.Path("sim").mkdir(exist_ok=True); np.save(f"sim/{name}.npy", np.array(fr)); json.dump([round(float(q), 4) for q in lv], open(f"sim/{name}.json", "w")); print(name, np.array(fr).shape, [round(float(lv[int(i * (len(lv) - 1) / 8)]), 3) for i in range(9)], flush=True)
TW, TH, TC, TK = 264, 328, 3, 3
def heat(n=900, per=2):
    W, H = TW // TC + 4, TH // TC + 4; s = np.ones((H, W), int); yy, xx = np.mgrid[0:H, 0:W]; x, y = (xx - 2 + .5) * TC, (yy - 2 + .5) * TC; r = 62; dx = np.maximum(np.abs(x - TW / 2) - (TW / 2 - r), 0); dy = np.maximum(np.abs(y - TH / 2) - (TH / 2 - r), 0); s[np.hypot(dx, dy) < r] = 0
    f = Flow(s, TK, lift=.030, swirl=.10, calm=.996, top=1.3); K = TK; B = lambda px, py, rx, ry: blob(H * K, W * K, (px / TC + 2) * K, (py / TC + 2) * K, rx, ry); src = np.maximum.reduce([B(x0, 250, 5, 62) for x0 in (86, 112, 138, 164)]); src[:int((130 / TC + 2) * K)] = 0; wet = f.mask > .5; fr, lv = [], []; c = slice(2 * K, -2 * K)
    for i in range(n):
        for _ in range(per): f.T = cv2.resize(f.gas, (f.W, f.H), interpolation=cv2.INTER_AREA) / 1.; f.step(src * .0132 * (1 + .25 * np.sin(i * .13)), None, 1.); g = cv2.GaussianBlur(f.gas, (0, 0), .55); m = cv2.GaussianBlur(f.mask, (0, 0), .55); f.gas = np.where(wet, g / np.maximum(m, .2), 0).astype(np.float32)
        far = cv2.GaussianBlur(f.gas, (0, 0), 5) / np.maximum(cv2.GaussianBlur(f.mask, (0, 0), 5), .02); q = np.where(wet, f.gas, far)[c, c]; fr.append((np.clip(q, 0, 1.25) / 1.25 * 255).astype(np.uint8)); lv.append(q[wet[c, c]].mean())
    save("heat", fr, lv)
def steam(n=150, per=2):
    C, K = 5, 3; W, H = 1080 // C, 1000 // C; s = np.zeros((H, W), int); s[0] = 2; s[:, 0] = 2; s[:, -1] = 2; s[-1] = 1; f = Flow(s, K, lift=.075, swirl=.62, calm=.994, top=1.25, dt=.9); fr, lv = [], []; R = np.random.default_rng(5); N = [cv2.resize(R.normal(0, 1, (k, k)).astype(np.float32), (W * K, H * K), interpolation=cv2.INTER_CUBIC) for k in (11, 19, 31, 47, 61)]; small = [cv2.resize(q, (W, H), interpolation=cv2.INTER_AREA) for q in N]
    for i in range(n):
        u = i / 30; a = np.exp(-u / .40); hole = blob(H, W, 108 + 9 * np.sin(i * .9), 118 + 30 * u, 15 + 60 * u, 10 + 46 * u); tex = np.clip(.55 + .75 * N[i % 5], 0, 2); big = cv2.resize(hole, (W * K, H * K), interpolation=cv2.INTER_LINEAR) * tex
        for _ in range(per): f.T = cv2.resize(f.gas, (W, H), interpolation=cv2.INTER_AREA); f.step(np.clip(big, 0, 2) * .34 * a, None, 1., .9982, (hole * a * small[(i + 1) % 5] * 2.2, hole * a * (small[(i + 2) % 5] * 1.8 + .25)), np.clip(hole * (1 + .6 * small[i % 5]), 0, 3) * .26 * a)
        fr.append((np.clip(f.gas, 0, 1.25) / 1.25 * 255).astype(np.uint8)); lv.append(f.gas.mean())
    save("steam", fr, lv)
if __name__ == "__main__":
    for q in sys.argv[1:] or ("heat", "steam"): dict(heat=heat, steam=steam)[q]()
