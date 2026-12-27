"""Turn the downloaded paintings (sources in credits.md) into film assets: crops, and paper-cut figures."""
import json, sys, pathlib, numpy as np, cv2
from PIL import Image
RAW, FILM = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
P = pathlib.Path(__file__).parent / "assets/prep"
J = {"hayman": ("hayman.jpg", None), "fleet": ("fleet.jpg", None), "siraj": ("siraj.jpg", None), "plan": ("plan.jpg", (.02, .08, .91, .935)),
     "hardy": ("hardy.jpg", (.105, .145, .895, .855)), "stewart": ("stewart.jpg", (.008, .015, .992, .985)), "treaty": ("treaty.jpg", None), "penny": ("penny.jpg", None),
     "mirjafar": ("mirjafar.png", None), "litho": ("siraj2.jpg", None), "calcutta": ("calcutta.png", None)}
meta = {}
for k, (f, c) in J.items():
    im = Image.open(RAW / f).convert("RGB"); W, H = im.size
    if c: im = im.crop((int(c[0]*W), int(c[1]*H), int(c[2]*W), int(c[3]*H)))
    im.thumbnail((2700, 2700), Image.LANCZOS); im.save(P / "photos" / f"{k}.jpg", quality=88); meta[k] = {"w": im.width, "h": im.height}
(P / "photos/meta.json").write_text(json.dumps(meta))
for k in ("clive", "jafar", "siraj", "trio", "elephant"):
    im = Image.open(FILM / f"cut_{k}.png").convert("RGBA"); a = np.asarray(im).copy(); m = a[..., 3]
    if k in ("trio", "elephant"):            # soft model mattes: firm them up and drop the haze
        g = (m > 120).astype(np.uint8); n, l, s, _ = cv2.connectedComponentsWithStats(g)
        g = np.isin(l, [i for i in range(1, n) if s[i, 4] > .01 * g.size]).astype(np.float32); m = (cv2.GaussianBlur(g, (0, 0), 1) * 255).astype(np.uint8); a[..., 3] = m
    if k == "elephant": L = a[..., :3].mean(2, keepdims=True); a[..., :3] = (L * np.array([1.12, 1.0, .80]) * 1.05).clip(0, 255)   # newsprint green -> warm sepia
    ys, xs = np.where(m > 30); a = a[ys.min():ys.max()+1, xs.min():xs.max()+1]
    pad = max(12, int(.02 * a.shape[0])); a = np.pad(a, ((pad, pad), (pad, pad), (0, 0)))
    if k == "trio": a = cv2.resize(a, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC); pad *= 3
    r = max(4, int(.0085 * a.shape[0])); e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1,)*2)
    edge = cv2.GaussianBlur(cv2.dilate((a[..., 3] > 60).astype(np.float32), e), (0, 0), 1.2)[..., None]
    al = a[..., 3:].astype(np.float32) / 255; rgb = a[..., :3] * al + np.array([246, 240, 226], np.float32) * (1 - al)
    out = Image.fromarray(np.dstack([rgb, np.maximum(edge, al) * 255]).clip(0, 255).astype(np.uint8), "RGBA"); out.save(P / f"cut_{k}.png"); print(k, out.size)
# the Nawab's turban on its own, for the moment he lays it down
im = Image.open(RAW / "siraj.jpg").convert("RGB"); pts = np.array([(697,985),(702,945),(760,928),(820,933),(850,955),(852,985),(820,1003),(805,1022),(775,1010),(750,985),(720,975)])
m = np.zeros((im.height, im.width), np.uint8); cv2.fillPoly(m, [pts], 255); r = np.dstack([np.asarray(im), cv2.GaussianBlur(m, (0, 0), 1)])[915:1035, 685:865]
r = cv2.resize(r, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC); e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)); al = r[..., 3:].astype(np.float32) / 255
ed = cv2.GaussianBlur(cv2.dilate((r[..., 3] > 90).astype(np.float32), e), (0, 0), 1.2)[..., None]
Image.fromarray(np.dstack([r[..., :3] * al + np.array([246, 240, 226]) * (1 - al), np.maximum(ed, al) * 255]).clip(0, 255).astype(np.uint8), "RGBA").save(P / "cut_turban.png")
