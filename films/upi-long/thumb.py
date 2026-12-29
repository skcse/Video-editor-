"""The YouTube thumbnail, 1280 x 720. python3 thumb.py -> ../../out/upi-long-thumb.png"""
import sys, pathlib; sys.argv = sys.argv[:1]
import film; from film import *
s = surf(); c = s.getCanvas(); t = 1.2; back(c, "lemon", t, 1300, 560); burst(c, t, "#fff2c0", 1330, 560, a=.30); ground(c, 1430, 950, 860, .35); obj(c, "soundbox", 1420, 570, 1060, rot=-4, sh=.45)
for x, y, z, k in ((1010, 930, 200, .1), (1200, 1000, 150, .02), (1800, 930, 210, .03), (1835, 150, 170, .05)): coin(c, x, y, z, 0, k)
def fit(s_, x, y, w, col): z = 100 * w / blob(s_, 8, 100)[1]; left(c, s_, x, y, z, col, f=8); return z
fit("UPI FREE", 62, 300, 800, "#2a0a40"); rrect(c, 58, 370, 812, 218, 40, "#d3202f", 1, .4, "#a8101e"); fit("KAMAATA", 96, 540, 736, "#fff6e2"); fit("KAUN?", 60, 900, 810, "#2a0a40")
im = s.makeImageSnapshot().resize(1280, 720, skia.SamplingOptions(skia.CubicResampler.Mitchell())); im.save(str(ROOT_OUT := pathlib.Path(__file__).resolve().parent.parent.parent / "out/upi-long-thumb.png"), skia.kPNG); print(ROOT_OUT)
