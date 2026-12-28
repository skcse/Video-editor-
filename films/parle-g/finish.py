"""Clay frames -> finished video: upscale, captions, headline, next-video card, soundtrack.
python3 finish.py FRAMES_DIR OUT.mp4 [--fps 15] [--audio audio/mix.wav]   (or --still 3.2,9 for a check sheet)"""
import argparse, json, math, pathlib, subprocess
import numpy as np, skia
import script
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent; W, H, FPS = 1080, 1920, 30
d = json.load(open(HERE / "audio/words.json")); T = {int(k): v for k, v in d["words"].items()}; DUR = d["duration"]
FACE = skia.Typeface.MakeFromFile(str(HERE / "fonts/baloo.ttf")); INK, WHITE, YEL, RED = 0xFF1D1A2B, 0xFFFFFFFF, 0xFFFFC83D, 0xFFE4372B
clamp = lambda x: max(0., min(1., x))
def back(u, k=2.): return 1 + (k + 1) * (u - 1) ** 3 + k * (u - 1) ** 2

CH = []                                         # caption chunks: [(text, start, key)...]
for l in script.RAW:
    g = {}
    for (sp, cap, key, c), (a, b) in zip(script.words(l), T[l]):
        if cap != "~": g.setdefault(c, []).append([cap, a, key])
    for c in g.values(): CH.append(c)
ENDS = [n[0][1] - .05 for n in CH[1:]] + [DUR - .9]

def text(c, s, x, y, size, col, stroke=None, sw=0):
    f = skia.Font(FACE, size); f.setEdging(skia.Font.Edging.kAntiAlias); b = skia.TextBlob(s, f)
    if stroke is not None: c.drawTextBlob(b, x, y, skia.Paint(AntiAlias=True, Color=stroke, Style=skia.Paint.kStroke_Style, StrokeWidth=sw, StrokeJoin=skia.Paint.kRound_Join))
    c.drawTextBlob(b, x, y, skia.Paint(AntiAlias=True, Color=col))
width = lambda s, size: skia.Font(FACE, size).measureText(s)

def captions(c, t):
    i = next((i for i, g in enumerate(CH) if g[0][1] - .05 <= t < ENDS[i]), None)
    if i is None: return
    g = CH[i]; size = 96; gap = 24; tot = sum(width(w, size) for w, *_ in g) + gap * (len(g) - 1)
    if tot > 940: size *= 940 / tot; tot = sum(width(w, size) for w, *_ in g) + gap * (len(g) - 1)
    u = back(clamp((t - g[0][1] + .05) / .16)); c.save(); c.translate(W/2, 1530); c.scale(.8 + .2 * u, .8 + .2 * u); x = -tot / 2
    for s, a, key in g:
        w = width(s, size); on = t >= a - .04; p = back(clamp((t - a + .04) / .18)) if on else 0
        if key and on:
            c.save(); c.translate(x + w/2, -size * .32); c.scale(.7 + .3 * p, .7 + .3 * p); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2 - 18, -size * .56, w + 36, size * 1.12), 18, 18)
            c.drawRRect(r.makeOffset(0, 8), skia.Paint(AntiAlias=True, Color=0x66000000)); c.drawRRect(r, skia.Paint(AntiAlias=True, Color=YEL)); c.restore(); text(c, s, x, 0, size, INK)
        else: text(c, s, x, 0, size, WHITE if on else 0xFFB9B6C4, INK, 18)
        x += w + gap
    c.restore()

def card(c, t, t0, t1, rows, y):
    """A tilted label that pops in and drops out."""
    if not t0 <= t < t1: return
    u = back(clamp((t - t0) / .28), 1.6) if t0 > 0 else 1; o = clamp((t - t1 + .2) / .2); c.save(); c.translate(W/2, y - 500 * o * o); c.rotate(-2.2); c.scale(max(.01, u), max(.01, u)); yy = 0
    for s, size, bg, fg in rows:
        w = width(s, size) + 60; h = size * 1.22; r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2, yy, w, h), 20, 20); c.drawRRect(r.makeOffset(0, 10), skia.Paint(AntiAlias=True, Color=0x55000000)); c.drawRRect(r, skia.Paint(AntiAlias=True, Color=bg)); text(c, s, -w/2 + 30, yy + size * .93, size, fg); yy += h - 6
    c.restore()

def frame(src, t):
    im = np.array(src.convert("RGBA").resize((W, H), Image.LANCZOS)) if src.size != (W, H) else np.array(src.convert("RGBA")); im = np.ascontiguousarray(im); s = skia.Surface.MakeRaster(skia.ImageInfo.Make(W, H, skia.ColorType.kRGBA_8888_ColorType, skia.AlphaType.kPremul_AlphaType))
    with s as c:
        c.drawImage(skia.Image.fromarray(im, colorType=skia.ColorType.kRGBA_8888_ColorType), 0, 0); captions(c, t)
        card(c, t, T[14][6][0] + .4, DUR + 9, [("AGLA VIDEO", 58, 0xFF1D1A2B, YEL), ("Sone ka rate kaun tay", 80, RED, WHITE), ("karta hai?", 80, RED, WHITE)], 130)
    return s.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[..., :3]

if __name__ == "__main__":
    P = argparse.ArgumentParser(); P.add_argument("frames"); P.add_argument("out"); P.add_argument("--fps", type=int, default=15); P.add_argument("--audio"); P.add_argument("--still"); a = P.parse_args(); fr = pathlib.Path(a.frames); last = max(int(p.stem) for p in fr.glob("*.png"))
    get = lambda t: Image.open(fr / f"{min(last, int(t * a.fps + 1e-6)):05d}.png")
    if a.still:
        ts = [float(x) for x in a.still.split(",")]; sh = Image.new("RGB", (360 * len(ts), 640)); [sh.paste(Image.fromarray(frame(get(t), t)).resize((360, 640), Image.LANCZOS), (i * 360, 0)) for i, t in enumerate(ts)]; sh.save(a.out); raise SystemExit
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *(["-i", a.audio, "-c:a", "aac", "-b:a", "192k", "-shortest"] if a.audio else []), "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-movflags", "+faststart", a.out], stdin=subprocess.PIPE)
    for n in range(int(DUR * FPS)): p.stdin.write(np.ascontiguousarray(frame(get(n / FPS), n / FPS)).tobytes())
    p.stdin.close(); p.wait()
