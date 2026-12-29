"""The third short's objects, all from ../delivery-long/things.py. (first: python3 ../delivery-long/screens.py) blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, pathlib, importlib.util
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(1, str(ROOT / "gold"))
def load(n, f): s = importlib.util.spec_from_file_location(n, ROOT / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
G = load("thingsDL", "delivery-long/things.py"); from models import *
if __name__ == "__main__":
    ph = lambda s: J((-1.4, -9, .5), (0, 0, 0), 2.5, still(lambda: G.phone(s)), res=1400)
    main(dict(milk=J((-1.6, -9, 1.0), (0, 0, 0), 2.55, still(G.milk), res=1100), dhaniya=J((-.6, -9, 1.2), (.10, 0, .14), 3.75, still(G.dhaniya), res=1100), grocerybag=J((-2.0, -9, 2.4), (0, 0, 1.45), 3.9, still(G.grocerybag), res=1100), shop=ph("shop"), order=ph("order"), darkstore=J((-2.6, -10, 2.6), (0, 0, 1.75), 5.7, still(G.darkstore), res=700), helmet=J((-3.6, -9, 1.6), (0, 0, .22), 2.75, still(G.helmet), res=700), billboard=J((-2.6, -10, .8), (0, 0, 2.15), 5.6, still(G.billboard), res=1100), magnet=J((-1.4, -9, .8), (0, 0, -.16), 2.9, still(G.magnet), res=1000), kirana=J((-2.4, -10, 2.2), (0, 0, 1.72), 5.4, still(G.kirana), res=1000), scooter=J((3.6, -8, 1.8), (-.18, 0, 1.18), 4.2, still(G.scooter), res=1000)))
