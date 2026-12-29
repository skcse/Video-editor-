"""Phones for the fake payment short; everything else is reused. python3 screens.py, then blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, pathlib, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(1, str(ROOT / "gold"))
def load(n, f): s = importlib.util.spec_from_file_location(n, ROOT / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
U = load("thingsU", "upi-long/things.py"); U.HERE = HERE
from models import *
def thief(p=None):
    """a hat, dark glasses and a moustache, and nobody inside"""
    N = load("thingsN", "natwarlal/things.py"); r = empty(p); h = bowler(r, 1.0); h.location = (0, 0, .62); h.rotation_euler = (rad(8), rad(-7), 0); s = N.specs(r) if hasattr(N, "specs") else None
    if isinstance(s, tuple): s = s[0]
    return r
if __name__ == "__main__":
    ph = lambda s, x=-1.1: J((x, -9, .4), (0, 0, 0), 2.5, still(lambda: U.phone(s, None, .62)), res=1700)
    main(dict(fake=ph("fake"), perfect=ph("perfect"), bank0=ph("bank0", 1.1), bank1=ph("bank1", 1.1)))
