"""The one new object for this film: a shopping bag, photographed in two layers so the phone can drop into it.
Everything else is reused from films/emi/things.py. blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, math, pathlib, importlib.util
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(1, str(ROOT / "gold"))
_s = importlib.util.spec_from_file_location("thingsE", ROOT / "emi/things.py"); E = importlib.util.module_from_spec(_s); _s.loader.exec_module(E)
from models import *
from models import words
W_, D_, H_ = 2.1, .86, 2.3
paper = lambda: gloss("#167066", .42, .25)
def handle(r, y): curve(r, [(-.42, y, H_ - .10), (-.40, y, H_ + .30), (-.22, y, H_ + .56), (0, y, H_ + .64), (.22, y, H_ + .56), (.40, y, H_ + .30), (.42, y, H_ - .10)], .032, metal(E.BRASS, .3))
def back(p=None):
    r = empty(p); m = paper(); box(r, (0, D_/2, H_/2), (W_, .03, H_), m, .008); [box(r, (x * W_/2, 0, H_/2), (.03, D_, H_), m, .008) for x in (-1, 1)]; box(r, (0, 0, .02), (W_, D_, .03), m, .005); handle(r, D_/2); return r
def front(p=None):
    r = empty(p); m = paper(); box(r, (0, -D_/2, H_/2), (W_, .03, H_), m, .010); [box(r, (x * W_/2, 0, H_/2), (.03, D_, H_), m, .008) for x in (-1, 1)]; handle(r, -D_/2 - .02); [ball(r, (x * .42, -D_/2 - .03, H_ - .12), .05, metal(E.BRASS, .25)) for x in (-1, 1)]
    box(r, (0, -D_/2 - .02, 1.05), (1.62, .012, .62), gloss("#fff2d8", .4, .2), .004); words(r, "DUKAAN", (0, -D_/2 - .032, 1.04), .37, gloss("#c8281c", .3), ex=.006); return r
if __name__ == "__main__":
    q = ((-1.5, -10, 2.3), (0, 0, 1.42), 3.7)
    main(dict(bagback=J(*q, still(back), res=1200), bagfront=J(*q, still(front), res=1200)))
