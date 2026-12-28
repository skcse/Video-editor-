"""Listen to takes with a speech recogniser: prints the words heard and saves their times (FILE.wav.json) for films/plassey/align.py.
python check.py FILE.wav [FILE.wav ...]"""
import json, sys, warnings, librosa
warnings.filterwarnings("ignore")
from transformers import pipeline
p = pipeline("automatic-speech-recognition", model="openai/whisper-large-v3-turbo", dtype="float32")
for f in sys.argv[1:]:
    y, sr = librosa.load(f, sr=16000)
    r = p({"raw": y, "sampling_rate": 16000}, generate_kwargs={"language": "hi", "task": "transcribe"}, return_timestamps="word", chunk_length_s=30)
    print(f, f"{len(y) / 16000:.1f} s |", r["text"], flush=True); json.dump(r["chunks"], open(f + ".json", "w"), ensure_ascii=False)
