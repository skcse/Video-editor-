"""The gold short's opening: the shot of ../gold-long/opening.py, upright, timed to this film's voice.
blender-python opening.py OUT_DIR [--every n] [--scale .4] [--at 0,30]"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import script
src = (HERE.parent / "gold-long/opening.py").read_text()
for a, b in (("import things as O", "import importlib.util as _u; _s = _u.spec_from_file_location('things', pathlib.Path(script.__file__).resolve().parent.parent / 'gold-long/things.py'); O = _u.module_from_spec(_s); sys.modules['things'] = O; _s.loader.exec_module(O)"), ("int(1280 * a.scale) // 2 * 2, int(720 * a.scale) // 2 * 2", "int(720 * a.scale) // 2 * 2, int(1280 * a.scale) // 2 * 2"), ("mix(3.05, .35, k) + n(3) * .6", "mix(3.95, 1.45, k) + n(3) * .6"), ("mix(0, .72, k) + n(2) * .6", "mix(0, .60, k) + n(2) * .6"), ("mix(-8.6 + .7 * v, -8.0, k)", "mix(-8.3 + .6 * v, -8.3, k)")):
    assert a in src, a; src = src.replace(a, b)
exec(compile(src, str(HERE.parent / "gold-long/opening.py"), "exec"))
