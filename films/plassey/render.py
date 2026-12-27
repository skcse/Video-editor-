"""python3 render.py --probe 1,5 | --sheet every_s | --out out.mp4 [--audio a.wav] [--size 1080x1920]"""
import argparse, json, multiprocessing as mp, os, pathlib, subprocess, sys
import skia, numpy as np
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent; os.chdir(HERE)
import scene
from parts import Captions, en


class D:                                        # the bits of the engine's Doc that the renderer reads
    prep, dir = HERE / "assets/prep", HERE


def make(size):
    f, ch = scene.build(); w, h = map(int, size.split("x")); r = en.Renderer(f, w, h, D); s = w / 3840; cap = Captions(ch, r.res, w, h)
    lay = skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.ColorType.kRGBA_8888_ColorType, skia.AlphaType.kPremul_AlphaType))
    def frame(n):
        img = r.frame(n).astype(np.float32)
        with lay as c: c.clear(0); cap.draw(c, n / f.fps)
        a = lay.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[int(h*.6):int(h*.82)].astype(np.float32); y = int(h*.6); k = a[..., 3:] / 255
        img[y:y + len(a)] = img[y:y + len(a)] * (1 - k) + a[..., :3] * k      # captions sit above the film grade, so they stay crisp
        return img.clip(0, 255).astype(np.uint8)
    return f, frame


def part(a):
    size, a0, a1, out = a; f, frame = make(size)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", size, "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-threads", "2",
                          "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", out], stdin=subprocess.PIPE)
    for n in range(a0, a1): p.stdin.write(np.ascontiguousarray(frame(n)).tobytes())
    p.stdin.close(); p.wait()


if __name__ == "__main__":
    P = argparse.ArgumentParser(); P.add_argument("--size", default="1080x1920"); P.add_argument("--probe"); P.add_argument("--sheet", type=float); P.add_argument("--out", default="out.mp4"); P.add_argument("--audio"); P.add_argument("--cues", action="store_true"); P.add_argument("--workers", type=int, default=4); P.add_argument("--t0", type=float, default=0); P.add_argument("--t1", type=float); a = P.parse_args()
    f, _ = scene.build(); N = int(f.duration * 30)
    if a.cues: json.dump({"duration": f.duration, "cues": f.all_cues(), "room_tone": []}, open("sfx_cues.json", "w"), indent=0); print(len(f.all_cues()), "cues")
    elif a.probe or a.sheet:
        ts = [float(x) for x in a.probe.split(",")] if a.probe else list(np.arange(a.t0, min(a.t1 or 999, f.duration - .04), a.sheet)); _, fr = make(a.size); w, h = map(int, a.size.split("x")); C = min(len(ts), 9)
        s = Image.new("RGB", (w * C, h * -(-len(ts) // C)))
        for i, t in enumerate(ts): s.paste(Image.fromarray(fr(int(t * 30))), (i % C * w, i // C * h))
        s.save(a.out if a.out != "out.mp4" else "sheet.png")
    else:
        w = pathlib.Path("tmp"); w.mkdir(exist_ok=True); n0, n1 = int(a.t0*30), int(a.t1*30) if a.t1 else N; m = a.workers * 4; b = [n0 + (n1-n0)*i//m for i in range(m+1)]; jobs = [(a.size, b[i], b[i+1], f"tmp/p{i:02d}.mp4") for i in range(m)]
        with mp.get_context("spawn").Pool(a.workers) as p: p.map(part, jobs, chunksize=1)
        (w / "l.txt").write_text("".join(f"file 'p{i:02d}.mp4'\n" for i in range(m)))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", "tmp/l.txt", *(["-i", a.audio, "-c:a", "aac", "-b:a", "192k", "-shortest"] if a.audio else []), "-c:v", "copy", "-movflags", "+faststart", a.out], check=True)
