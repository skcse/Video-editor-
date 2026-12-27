"""Records the Hindi narration for the shorts and writes the line timings.

Uses the Kokoro model (Apache 2.0) on this computer; nothing is uploaded.
  pip install misaki phonemizer-fork espeakng-loader onnxruntime numpy
  Unpack kokoro-multi-lang-v1_0 (sherpa-onnx "tts-models" release) somewhere.
  KOKORO_DIR=/path/to/kokoro-multi-lang-v1_0 python3 scripts/voice.py
Writes public/shorts/<id>-voice.mp3 and src/shorts/timing.json.
"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import espeakng_loader
import numpy as np
import onnxruntime as ort
from phonemizer.backend.espeak.wrapper import EspeakWrapper

EspeakWrapper.set_library(espeakng_loader.get_library_path())
EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
from misaki.espeak import EspeakG2P

ROOT = Path(__file__).resolve().parent.parent
MODEL = Path(os.environ["KOKORO_DIR"])
RATE, FPS = 24000, 30
VOICE = 34  # hm_psi, a male Hindi voice
LEAD, GAP, TAIL = 6, 7, 42  # frames: before the first line, between lines, at the end

vocab = {}
for row in (MODEL / "tokens.txt").read_text(encoding="utf8").splitlines():
    symbol, index = row.rsplit(" ", 1)
    vocab[symbol or " "] = int(index)
styles = np.fromfile(MODEL / "voices.bin", dtype=np.float32).reshape(-1, 510, 1, 256)
options = ort.SessionOptions()
options.intra_op_num_threads = 2
session = ort.InferenceSession(str(MODEL / "model.onnx"), options)
g2p = EspeakG2P(language="hi")


def phonemes(text):
    p = g2p(text)
    p = p[0] if isinstance(p, tuple) else p
    return p.replace("r.ʰ", "ɽʰ").replace("r.", "ɽ")


def speak(p, speed):
    ids = [vocab[c] for c in p if c in vocab]
    audio = session.run(None, {
        "tokens": np.array([[0, *ids, 0]], dtype=np.int64),
        "style": styles[VOICE][len(ids)],
        "speed": np.array([speed], dtype=np.float32),
    })[0].flatten()
    loud = np.where(np.abs(audio) > 0.01)[0]
    return audio[max(0, loud[0] - 480): loud[-1] + 1200]


timing_file = ROOT / "src/shorts/timing.json"
timing = json.loads(timing_file.read_text()) if timing_file.exists() else {}
scripts = json.loads((ROOT / "src/shorts/scripts.json").read_text(encoding="utf8"))
for name in sys.argv[1:] or scripts:
    script = scripts[name]
    ps = [phonemes(l["hi"]) for l in script["lines"]]
    with ThreadPoolExecutor(2) as pool:
        clips = list(pool.map(lambda p: speak(p, script.get("speed", 1.05)), ps))
    frame, lines, parts = LEAD, [], [np.zeros(LEAD * RATE // FPS, np.float32)]
    for clip, line in zip(clips, script["lines"]):
        length = int(np.ceil(len(clip) / RATE * FPS))
        lines.append({"from": frame, "to": frame + length})
        gap = line.get("gap", GAP)
        padded = np.zeros((length + gap) * RATE // FPS, np.float32)
        padded[: len(clip)] = clip
        parts.append(padded)
        frame += length + gap
    total = frame + TAIL
    audio = np.concatenate([*parts, np.zeros(TAIL * RATE // FPS, np.float32)])
    out = ROOT / f"public/shorts/{name}-voice.mp3"
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(RATE), "-ac", "1", "-i", "-",
         "-af", "highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-16:TP=-1.5",
         "-ar", "44100", "-b:a", "128k", str(out)],
        input=audio.astype(np.float32).tobytes(), check=True)
    timing[name] = {"duration": total, "lines": lines}
    print(name, round(total / FPS, 1), "seconds")
timing_file.write_text(json.dumps(timing, indent=1) + "\n")
