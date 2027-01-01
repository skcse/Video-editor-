"""Cooking gas in the kitchen, worked out once. It is heavier than air, so it sinks. python3 sim.py [leak open]  -> sim/NAME.npy (30 pictures a second) and sim/NAME.json"""
import sys, json, pathlib, numpy as np, cv2
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "flow")); from flow import Flow, blob
from room import *
H, W = H_ // CELL, W_ // CELL; S = lambda *r: tuple(int(round(q / CELL)) for q in r)
def kitchen(door=False, win=False):
    s = np.zeros((H, W), int); s[0] = 2; s[:, 0] = 2; s[:, -1] = 2; l, t, r, b = S(*IN); w = S(WALL)[0]; s[t - w:t, l - w:r + w] = 1; s[t:, l - w:l] = 1; s[t:, r:r + w] = 1; d0, d1 = S(*DOOR); w0, w1 = S(*WIN); x0, x1, y0, y1 = S(*SLAB); s[y0:y1, x0:x1] = 1; cx = S(CYL[0])[0]; s[S(770)[0]:S(890)[0], cx - 15:cx + 15] = 1
    if door: s[d0:d1, r:r + w] = 0
    if win: s[w0:w1, l - w:l] = 0
    return s
l, t, r, b = IN; ROOM = (slice(t * K // CELL, b * K // CELL), slice(l * K // CELL, r * K // CELL))
class Heavy(Flow):
    """weight comes from how much gas is there, not from warmth"""
    def go(s, src=None, fade=1., wind=None): s.lift = -.075; s.T = cv2.resize(s.gas, (s.W, s.H), interpolation=cv2.INTER_AREA); s.step(src, None, 1., fade, wind)
def save(name, fr, lv): pathlib.Path("sim").mkdir(exist_ok=True); np.save(f"sim/{name}.npy", np.array(fr)); json.dump([round(float(q), 4) for q in lv], open(f"sim/{name}.json", "w")); print(name, len(fr), "pictures; gas", [round(float(lv[int(i * (len(lv) - 1) / 6)]), 3) for i in range(7)], flush=True)
def keep(f, fr, lv): fr.append((np.clip(f.gas, 0, 1.25) / 1.25 * 255).astype(np.uint8)); lv.append(f.gas[ROOM].mean())
SRC = blob(H * K, W * K, LEAK[0] * K / CELL, LEAK[1] * K / CELL, 13, 7)
def leak(n=700, per=2, a=.55):
    f = Heavy(kitchen(), K); fr, lv = [], []
    for i in range(n): [f.go(SRC * a * (1 + .5 * np.sin(i * .21) * np.sin(i * .057))) for _ in range(per)]; keep(f, fr, lv)
    np.savez("sim/state.npz", u=f.u, v=f.v, gas=f.gas); save("leak", fr, lv)
def open_(n=380, per=2):
    """the regulator is shut; the door, then the window, stand open. Nothing else pushes the air but a light night breeze"""
    f = Heavy(kitchen(True, True), K); d = np.load("sim/state.npz"); f.u, f.v, f.gas = d["u"], d["v"], d["gas"]; fr, lv = [], []; br = np.zeros((H, W), np.float32); w0, w1 = S(*WIN); br[w0:w1, :S(IN[0])[0] + 3] = .0035
    x = S(IN[2] + WALL)[0]; away = np.ones((H, W), np.float32); away[:, x:] = np.linspace(.995, .93, W - x); big = cv2.resize(away, (W * K, H * K))      # outside, the night air carries the gas off for good
    for i in range(n):
        for _ in range(per): f.go(None, .9996, (br, 0 * br)); f.gas *= big; f.v[:, x:] *= .97
        keep(f, fr, lv)
    save("open", fr, lv)
if __name__ == "__main__":
    pathlib.Path("sim").mkdir(exist_ok=True)
    for q in sys.argv[1:] or ("leak", "open"): dict(leak=leak, open=open_)[q]()
