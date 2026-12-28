"""Record a film's narration in the channel's voice (AI voice, not a real person).
python say.py FILM KEY:SEED [KEY:SEED ...]   e.g.  python say.py natwarlal A:3 B:5 C:5 D:3   -> films/FILM/takes/A-3.wav ..."""
import importlib.util, pathlib, sys, time, torch, soundfile as sf
from voxcpm import VoxCPM
HERE = pathlib.Path(__file__).resolve().parent; film = HERE.parent / sys.argv[1]
spec = importlib.util.spec_from_file_location("script", film / "script.py"); script = importlib.util.module_from_spec(spec); spec.loader.exec_module(script)
REF = str(HERE / "ref.flac")
REF_TEXT = "एक तरफ़, पचास हज़ार सैनिक। दूसरी तरफ़... सिर्फ़ तीन हज़ार। और जीता कौन? तीन हज़ार वाला! वो भी, एक ही दिन में। कैसे? क्योंकि ये जंग मैदान में नहीं... सौदे में जीती गई थी।"
m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False); sr = m.tts_model.sample_rate; (film / "takes").mkdir(exist_ok=True)
for a in sys.argv[2:]:
    k, seed = a.split(":"); t = time.time(); torch.manual_seed(int(seed)); text = " ".join(script.spoken(i) for i in script.TAKES[k])
    w = m.generate(text=text, prompt_wav_path=REF, prompt_text=REF_TEXT, reference_wav_path=REF, cfg_value=2.0, inference_timesteps=10)
    sf.write(film / "takes" / f"{k}-{seed}.wav", w, sr); print(k, round(len(w) / sr, 1), "s of voice, made in", round(time.time() - t), "s", flush=True)
