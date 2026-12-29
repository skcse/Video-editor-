"""Phones for the fake payment short; everything else is reused. python3 screens.py, then blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, pathlib, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(1, str(ROOT / "gold"))
def load(n, f): s = importlib.util.spec_from_file_location(n, ROOT / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
U = load("thingsU", "upi-long/things.py"); U.HERE = HERE
from models import *
def samaan(p=None): G = load("thingsD", "delivery-long/things.py"); w0 = G.words; G.words = lambda q, s, loc, size, m, *a, **k: w0(q, "SAAMAAN" if s == "₹390" else s, loc, size * (.62 if s == "₹390" else 1), m, *a, **k); return G.grocerybag(p)
if __name__ == "__main__":
    ph = lambda s, x=-1.1: J((x, -9, .4), (0, 0, 0), 2.5, still(lambda: U.phone(s, None, .62)), res=1700)
    main(dict(samaan=J((-2.0, -9, 2.4), (0, 0, 1.45), 3.9, still(samaan), res=1200), fake=ph("fake"), perfect=ph("perfect"), bank0=ph("bank0", 1.1), bank1=ph("bank1", 1.1)))
