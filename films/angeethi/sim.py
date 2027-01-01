"""The gas in the room, worked out once. python3 sim.py [closed gap open]  -> sim/NAME.npy (frames at 30 a second) and sim/NAME.json"""
import sys, json, pathlib, numpy as np, cv2
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "flow")); from flow import Flow, blob
from room import *
H, W = H_ // CELL, W_ // CELL; S = lambda *r: tuple(int(round(q / CELL)) for q in r)
def house(door=False, gap=False):
    """0 air, 1 wall, 2 open air at the edge"""
    s = np.zeros((H, W), int); s[0] = 2; s[:, 0] = 2; s[:, -1] = 2; l, t, r, b = S(*IN); w = S(WALL)[0]; s[t - w:t, l - w:r + w] = 1; s[t:, l - w:l] = 1; s[t:, r:r + w] = 1; d0, d1 = S(*DOOR); w0, w1 = S(*WIN)
    if door: s[d0:d1, r:r + w] = 0
    if gap: s[w1 - S(GAP)[0]:w1, l - w:l] = 0
    s[-1, :] = np.where(s[-1] == 2, 2, s[-1]); return s
def stove(x, y, a=1.): return a * blob(H, W, x / CELL, y / CELL, 9, 3.2).astype(np.float32), a * blob(H * K, W * K, x * K / CELL, y * K / CELL, 27, 9).astype(np.float32)
l, t, r, b = IN; ROOM = (slice(t * K // CELL, b * K // CELL), slice(l * K // CELL, r * K // CELL))
def save(name, fr, lv): pathlib.Path("sim").mkdir(exist_ok=True); np.save(f"sim/{name}.npy", np.array(fr)); json.dump([round(float(q), 4) for q in lv], open(f"sim/{name}.json", "w")); print(name, len(fr), "pictures; gas", [round(float(lv[int(i * (len(lv) - 1) / 6)]), 2) for i in range(7)], flush=True)
def keep(f, fr, lv): fr.append((np.clip(f.gas, 0, 1.25) / 1.25 * 255).astype(np.uint8)); lv.append(f.gas[ROOM].mean())
def closed(n=600, per=2, a=.42):
    f = Flow(house(), K); h, g = stove(*STOVE); fr, lv = [], []
    for i in range(n): [f.step(g * a, h * .16) for _ in range(per)]; keep(f, fr, lv); (pathlib.Path("sim").mkdir(exist_ok=True), np.savez(f"sim/state{i}.npz", u=f.u, v=f.v, T=f.T, gas=f.gas)) if i in (int(n * .22), n - 1) else None
    save("closed", fr, lv)
def start(f, name): d = np.load(name); f.u, f.v, f.T, f.gas = d["u"], d["v"], d["T"], d["gas"]
def gap(n=170, per=2, a=.42, first=599):
    f = Flow(house(gap=True), K); start(f, f"sim/state{first}.npz"); h, g = stove(*STOVE); fr, lv = [], []
    for i in range(n): [f.step(g * a, h * .16) for _ in range(per)]; keep(f, fr, lv)
    save("gap", fr, lv)
def open_(n=330, per=3, first=132, shut=250):
    """the stove is out and carried outside; the warm bad air leaves through the top of the door, cold clean air comes in below"""
    f = Flow(house(door=True), K); start(f, f"sim/state{first}.npz"); f.T = np.maximum(f.T, (cv2.resize(f.gas, (W, H), interpolation=cv2.INTER_AREA) > .02) * .25); m = np.zeros((H, W), np.float32); ll, tt, rr, bb = S(*IN); m[tt:bb, ll:rr] = .16; f.T = np.maximum(f.T, m); h, g = stove(*OUT, .5); fr, lv = [], []
    for i in range(n):
        if i == shut: f.walls(house())
        [f.step(g * .10 if i > 60 else None, h * .05 if i > 60 else None, fade=.9985) for _ in range(per)]; keep(f, fr, lv)
    save("open", fr, lv)
if __name__ == "__main__":
    for q in sys.argv[1:] or ("closed", "gap", "open"): dict(closed=closed, gap=gap, open=open_)[q]()
