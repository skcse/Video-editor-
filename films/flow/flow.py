"""A small true air-flow simulator for the "one thing, two ways" films: gas, smoke, hot or wet air in a house cut open.
Air cannot pass walls, hot air rises, and the gas is carried at a finer grid so that the swirls are sharp.
    f = Flow(solid, K=3)            solid: array (H, W) of 0 air, 1 wall, 2 open air at the edge of the picture
    f.step(src=..., heat=...)       src: gas added this step (fine grid), heat: warmth added (coarse grid)
    f.step(grow=...)                new gas made on the spot (water turning to steam) pushes everything outwards
    f.gas                           the gas, 0 to about 1, (H*K, W*K)
    f.walls(solid)                  a door opens or closes"""
import numpy as np, cv2
import scipy.sparse as sp, scipy.sparse.linalg as sl
cv2.setNumThreads(2)
class Flow:
    def __init__(s, solid, K=3, lift=.16, swirl=.22, calm=.9985, dt=.9, seed=3, top=1.6):
        s.H, s.W = solid.shape; s.K, s.lift, s.swirl, s.calm, s.dt, s.top = K, lift, swirl, calm, dt, top; s.rng = np.random.default_rng(seed); z = lambda: np.zeros((s.H, s.W), np.float32); s.u, s.v, s.T = z(), z(), z(); s.gas = np.zeros((s.H * K, s.W * K), np.float32); s.yy, s.xx = np.mgrid[0:s.H, 0:s.W].astype(np.float32); s.Y, s.X = np.mgrid[0:s.H * K, 0:s.W * K].astype(np.float32); s.walls(solid)
    def walls(s, solid):
        """which faces let air through, and the pressure equation solved once"""
        s.solid = solid; a = solid != 1; s.fu = np.zeros_like(a); s.fv = np.zeros_like(a); s.fu[:, 1:] = a[:, 1:] & a[:, :-1]; s.fv[1:] = a[1:] & a[:-1]; fl = solid == 0; n = int(fl.sum()); s.id = -np.ones(solid.shape, int); s.id[fl] = np.arange(n); s.fl = fl; D = np.zeros(solid.shape); R, C_ = [], []
        for f, (dy, dx) in ((s.fu, (0, 1)), (s.fv, (1, 0))):
            y, x = np.nonzero(f); i, j = s.id[y, x], s.id[y - dy, x - dx]; np.add.at(D, (y, x), 1); np.add.at(D, (y - dy, x - dx), 1); k = (i >= 0) & (j >= 0); R += [i[k], j[k]]; C_ += [j[k], i[k]]
        r, c = np.concatenate(R), np.concatenate(C_); s.lu = sl.splu(sp.csc_matrix((np.ones(len(r)), (r, c)), (n, n)) - sp.diags(np.maximum(D[fl], 1e-3) + 1e-6, format="csc")); s.mask = cv2.resize(a.astype(np.float32), (s.W * s.K, s.H * s.K), interpolation=cv2.INTER_NEAREST)
    def adv(s, f, mode=cv2.INTER_LINEAR): return cv2.remap(f, s.xx - s.dt * s.u, s.yy - s.dt * s.v, mode, borderMode=cv2.BORDER_REPLICATE)
    def step(s, src=None, heat=None, cool=.9992, fade=1., wind=None, grow=None):
        s.T = np.clip(s.adv(s.T, cv2.INTER_CUBIC), 0, 1.3) * cool; a = s.solid != 1
        if heat is not None: s.T += heat; s.u += s.rng.normal(0, .035) * heat / max(1e-6, heat.max()) * 6
        s.T *= a; s.v -= s.dt * s.lift * s.T
        if wind is not None: s.u += wind[0]; s.v += wind[1]
        w = np.gradient(s.v, axis=1) - np.gradient(s.u, axis=0); gy, gx = np.gradient(np.abs(w)); m = np.hypot(gx, gy) + 1e-5; s.u += s.dt * s.swirl * (gy / m) * w; s.v -= s.dt * s.swirl * (gx / m) * w; u, v = s.adv(s.u) * s.calm, s.adv(s.v) * s.calm; u *= s.fu; v *= s.fv
        d = np.zeros_like(u); d[:, :-1] += u[:, 1:]; d -= u; d[:-1] += v[1:]; d -= v; d = d if grow is None else d - grow; p = np.zeros(u.shape); p[s.fl] = s.lu.solve(d[s.fl].astype(np.float64)); p = p.astype(np.float32); u[:, 1:] -= (p[:, 1:] - p[:, :-1]) * s.fu[:, 1:]; v[1:] -= (p[1:] - p[:-1]) * s.fv[1:]; s.u, s.v = u, v
        U, V = (cv2.resize(q, (s.W * s.K, s.H * s.K), interpolation=cv2.INTER_LINEAR) * s.K for q in (u, v)); g = cv2.remap(s.gas, s.X - s.dt * U, s.Y - s.dt * V, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        if src is not None: g += src
        s.gas = np.clip(g * s.mask * fade, 0, s.top)
def blob(H, W, x, y, rx, ry): yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); return np.exp(-(((xx - x) / rx) ** 2 + ((yy - y) / ry) ** 2))
