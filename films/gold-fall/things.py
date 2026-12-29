"""The gold short's objects: all from ../gold-long/things.py, plus the grocery bag. (first: python3 ../gold-long/screens.py) blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, pathlib, importlib.util
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(1, str(ROOT / "gold"))
def load(n, f): s = importlib.util.spec_from_file_location(n, ROOT / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
G = load("thingsGL", "gold-long/things.py"); from models import *
if __name__ == "__main__":
    main(dict(biscuit=J((-1.7, -9, 1.0), (0, 0, 0), 2.95, still(G.lit(G.biscuit)), res=1200), biscuits=J((-1.6, -9, 1.8), (0, 0, 1.18), 4.5, still(G.lit(G.biscuits)), res=1100), barrel=J((-1.6, -9, 2.6), (0, 0, 1.36), 3.5, still(G.barrel), res=800), bankz=J((-2.2, -10, 2.4), (.12, 0, 2.05), 6.3, still(G.bankof("SARKARI BANK")), res=1200), card=J((-1.8, -9, .6), (0, 0, -.16), 3.0, still(G.card), res=1000), bspin=J((0, -9, .6), (0, 0, 0), 2.95, G.spin, 28, res=640)), (), ("bspin",))
