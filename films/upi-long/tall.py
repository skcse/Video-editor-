"""The tools of wide.py turned upright, 1080 x 1920, for shorts. from tall import *
Keep words between y 200 and 1500 and away from the lower right corner: YouTube and Instagram put their buttons there."""
import pathlib as _p
_s = (_p.Path(__file__).resolve().parent / "wide.py").read_text()
for _a, _b in (("W = M.W = 1920; H = M.H = 1080; CX, CY = 960, 540", "W = M.W = 1080; H = M.H = 1920; CX, CY = 540, 960"), ("M.VIG = P(", "_wide_vig = P("), ("x=960, y=600", "x=540, y=1080"), ("x=960, y=560", "x=540, y=960"), ("h = w * 9 // 16; col = min(5, len(ts))", "h = w * 16 // 9; col = min(8, len(ts))"), ('if "--w" in v else 480', 'if "--w" in v else 270')):
    assert _a in _s, _a; _s = _s.replace(_a, _b)
exec(compile(_s, str(_p.Path(__file__).resolve().parent / "wide.py"), "exec"))
