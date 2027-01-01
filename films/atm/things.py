"""Objects for the ATM short: a cash machine seen from the front, the back of a bank card and a phone that takes a photo, built from code. No real bank.
python3 screen.py, then blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, math, pathlib, random, importlib.util
import numpy as np, bpy, bmesh
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(1, str(ROOT / "gold"))
def load(n, f): s = importlib.util.spec_from_file_location(n, ROOT / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
E = load("thingsE", "emi/things.py")
from models import *
from models import _new, words
from mathutils import Vector
HERE = pathlib.Path(__file__).resolve().parent; E.HERE = HERE; rr, mesh, glow, UP, BRASS, STEEL = E.rr, E.mesh, E.glow, E.UP, E.BRASS, E.STEEL
def machine(p=None, lit=1.):
    """the front of a cash machine, 2.3 wide and 3.6 high; the cash slot is empty. Its front is at y = -.70"""
    r = empty(p); w, b, b2, k, st = gloss("#e9edf4", .28, .5), gloss("#1550a8", .22, .8), gloss("#0e3a7e", .28, .6), gloss("#10141b", .28, .5), metal(STEEL, .24); F = -.70
    box(r, (0, 0, 1.80), (2.30, 1.40, 3.60), w, .07); box(r, (0, -.04, 3.33), (2.36, 1.46, .50), b, .06); words(r, "ATM", (0, F - .085, 3.33), .36, glow("atmw", "#ffffff", 3. * lit), ex=.012); [box(r, (x, F - .05, 3.33), (.34, .03, .05), glow("led", "#5ad0ff", 5. * lit), .01) for x in (-.78, .78)]
    box(r, (0, F + .02, 2.66), (1.90, .12, .92), b2, .05); box(r, (0, F - .05, 2.66), (1.74, .06, .78), k, .03); box(r, (0, F - .085, 2.66), (1.60, .012, .66), glow("scr", "#0d3f86", .9 * lit), .004); [box(r, (s * .905, F - .05, 2.66 + i * .19), (.07, .05, .11), st, .012) for s in (-1, 1) for i in (-1, 0, 1)]
    e = empty(r, (0, F - .16, 2.07)); e.rotation_euler = (rad(30), 0, 0); box(e, (0, 0, 0), (2.06, .56, .12), b, .04); box(e, (.02, -.02, .065), (.80, .46, .02), k, .01); [box(e, (-.28 + i * .155, .12 - j * .125, .095), (.125, .095, .05), w, .014) for i in range(3) for j in range(3)]; [box(e, (-.28 + 3 * .155 + .01, .12 - j * .125, .095), (.14, .095, .05), gloss(c, .25, .6), .014) for j, c in enumerate(("#e0341f", "#ffc42e", "#26a85a"))]
    box(e, (.76, .02, .075), (.42, .20, .05), k, .015); box(e, (.76, .02, .105), (.32, .035, .02), mat("#000000", .9), .002); box(e, (.76, .15, .085), (.30, .03, .02), glow("cardled", "#4affa0", 6. * lit), .006); box(e, (-.76, .02, .075), (.42, .20, .05), k, .015); box(e, (-.76, .02, .105), (.34, .035, .02), mat("#000000", .9), .002)
    box(r, (0, F - .03, 1.55), (1.66, .10, .42), k, .04); box(r, (0, F - .07, 1.57), (1.40, .05, .22), st, .02); box(r, (0, F - .088, 1.57), (1.30, .03, .145), mat("#020304", .95), .004); box(r, (0, F - .085, 1.395), (1.30, .02, .035), glow("cashled", "#ffb02a", 7. * lit), .008); words(r, "CASH", (0, F - .09, 1.715), .085, glow("cw", "#dfe8f4", 1.2 * lit), ex=.003)
    box(r, (0, F - .01, .62), (1.90, .06, 1.10), b, .05); [box(r, (0, F - .05, .30 + i * .09), (1.2, .02, .03), b2, .006) for i in range(4)]; box(r, (0, 0, .05), (2.2, 1.3, .10), k, .02); return r
def cardback(p=None):
    """the back of a bank card, with the bank's own number"""
    r = empty(p); r.rotation_euler = (rad(-6), rad(8), rad(8)); poly(r, rr(3.2, 2.0, .16), .035, gloss("#12346e", .14), .012, rot=UP); f = -.036; box(r, (0, f, .58), (3.2, .012, .38), gloss("#08090c", .18, .8), .002); box(r, (-.42, f, .12), (2.0, .012, .30), cloth("#f6f2e6", .05, .7, .05), .003); [box(r, (-.42, f - .008, .03 + i * .06), (1.9, .002, .012), gloss("#c8d4ea", .5, .1), .001) for i in range(4)]; words(r, "* * *", (.94, f, .09), .24, gloss("#ffffff", .3), ex=.003)
    words(r, "CUSTOMER CARE", (0, f, -.22), .185, gloss("#bfe0ff", .3), ex=.003); words(r, "1800 - XXX - XXXX", (0, f, -.53), .33, glow("num", "#ffe06a", 1.5), ex=.005); words(r, "SIRF ANIMATION KE LIYE", (0, f, -.83), .105, gloss("#8fb0dc", .3), ex=.002); return r
def phone(p=None): r = empty(p); q = E.phone(r, .60); q.rotation_euler = (0, 0, rad(-12)); return r
if __name__ == "__main__":
    main(dict(atmf=J((0, -14, 2.3), (0, 0, 1.82), 4.3, still(machine), res=1400), cardback=J((-.6, -9, .8), (0, 0, 0), 3.7, still(cardback), res=1200), phone=J((-1.2, -9, .6), (0, 0, 0), 2.4, still(phone), res=1000)))
