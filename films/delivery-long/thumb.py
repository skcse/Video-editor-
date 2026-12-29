"""The YouTube thumbnail, 1280 x 720. python3 thumb.py -> ../../out/delivery-long-thumb.png"""
import sys, pathlib; sys.argv = sys.argv[:1]
import film; from film import *
s = surf(); c = s.getCanvas(); t = 1.2; back(c, "blue", t, 1330, 560); burst(c, t, "#9ad0ff", 1380, 600, a=.16); ground(c, 1420, 985, 900, .4); obj(c, "scooter", 1430, 640, 980, rot=-5, sh=.45); [obj(c, n, x, y, z, rot=r, sh=.4) for n, x, y, z, r in (("milk", 1130, 210, 300, -16), ("chips", 1440, 150, 290, 9))]
for x, y, z, k in ((1735, 240, 190, .1), (1010, 960, 170, .02), (1850, 520, 150, .05)): coin(c, x, y, z, 0, k)
def fit(s_, x, y, w, col): z = 100 * w / blob(s_, 8, 100)[1]; left(c, s_, x, y, z, col, f=8); return z
fit("HAR ORDER PAR", 62, 210, 800, "#fff6e2"); rrect(c, 52, 268, 830, 372, 46, "#d3202f", 1, .45, "#a8101e"); fit("- ₹79", 100, 555, 730, "#ffe04a"); fit("PHIR BHI", 62, 815, 640, "#fff6e2"); fit("KHUSH?", 62, 1010, 760, "#ffe04a")
im = s.makeImageSnapshot().resize(1280, 720, skia.SamplingOptions(skia.CubicResampler.Mitchell())); p = pathlib.Path(__file__).resolve().parent.parent.parent / "out/delivery-long-thumb.png"; im.save(str(p), skia.kPNG); print(p)
