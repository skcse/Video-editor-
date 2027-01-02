"""Steam, worked out once. python3 sim.py -> sim/burst.npy (the lid flies off), sim/jet.npy (the whistle, the open safety valve); 30 pictures a second, 1080 x 1000, cells of 5"""
import sys, json, pathlib, numpy as np, cv2
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "flow")); from flow import Flow, blob
def save(name, fr, lv): pathlib.Path("sim").mkdir(exist_ok=True); np.save(f"sim/{name}.npy", np.array(fr)); json.dump([round(float(q), 4) for q in lv], open(f"sim/{name}.json", "w")); print(name, np.array(fr).shape, [round(float(lv[int(i * (len(lv) - 1) / 8)]), 3) for i in range(9)], flush=True)
C, K = 5, 3; W, H = 1080 // C, 1000 // C
def noises(seed, ks=(11, 19, 31, 47, 61)): R = np.random.default_rng(seed); N = [cv2.resize(R.normal(0, 1, (k, k)).astype(np.float32), (W * K, H * K), interpolation=cv2.INTER_CUBIC) for k in ks]; return N, [cv2.resize(q, (W, H), interpolation=cv2.INTER_AREA) for q in N]
def burst(n=120, per=2):
    """the pot is a wall up to its rim (y 500); the water inside boils at once and blows upwards"""
    s = np.zeros((H, W), int); s[0] = 2; s[:, 0] = 2; s[:, -1] = 2; s[-1] = 1; s[100:160, 53:57] = 1; s[100:160, 159:163] = 1; s[156:160, 53:163] = 1; f = Flow(s, K, lift=.09, swirl=.60, calm=.994, top=1.25, dt=.9); fr, lv = [], []; N, small = noises(8); inside = np.zeros((H, W), np.float32); inside[103:155, 58:158] = 1; inside = cv2.GaussianBlur(inside, (0, 0), 3)
    for i in range(n):
        u = i / 30; a = np.exp(-u / .42); tex = np.clip(.6 + .7 * N[i % 5], 0, 2); big = cv2.resize(inside, (W * K, H * K)) * tex
        for _ in range(per): f.T = cv2.resize(f.gas, (W, H), interpolation=cv2.INTER_AREA); f.step(np.clip(big, 0, 2) * .20 * a, None, 1., .998, (inside * a * small[(i + 1) % 5] * .8, inside * a * -1.1), np.clip(inside * (1 + .6 * small[i % 5]), 0, 3) * .135 * a)
        fr.append((np.clip(f.gas, 0, 1.25) / 1.25 * 255).astype(np.uint8)); lv.append(f.gas.mean())
    save("burst", fr, lv)
def jet(n=150, per=2):
    """a thin, fast jet from a hole at the bottom middle (540, 940), for the whistle and the valve; drawn smaller where it is needed"""
    s = np.zeros((H, W), int); s[0] = 2; s[:, 0] = 2; s[:, -1] = 2; s[-1] = 1; f = Flow(s, K, lift=.05, swirl=.5, calm=.996, top=1.25, dt=.9); fr, lv = [], []; N, small = noises(3); hole = blob(H, W, 108, 190, 4.5, 5)
    for i in range(n):
        g = np.clip(.85 + .35 * np.sin(i * 1.7) * np.sin(i * .6), .3, 1.3); big = cv2.resize(hole, (W * K, H * K)) * np.clip(.8 + .5 * N[i % 5], 0, 2)
        for _ in range(per): f.T = cv2.resize(f.gas, (W, H), interpolation=cv2.INTER_AREA); f.step(big * .5 * g, None, 1., .985, (hole * small[i % 5] * .9, hole * -2.6 * g))
        fr.append((np.clip(f.gas, 0, 1.25) / 1.25 * 255).astype(np.uint8)); lv.append(f.gas.mean())
    save("jet", fr, lv)
if __name__ == "__main__":
    for q in sys.argv[1:] or ("burst", "jet"): dict(burst=burst, jet=jet)[q]()
