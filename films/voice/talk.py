"""Record a film's narration as relaxed talk, not as an announcer (AI voice, not a real person).
python talk.py FILM KEY:SEED [KEY:SEED ...] [--voice same|man|woman]   -> films/FILM/takes/A-3.wav ...      at most 4 parts a run
"same" is the channel's voice (ref.flac) told how to talk; say.py copies the dramatic way of speaking in ref.flac as well.
Write the script as spoken language, put several lines in one part so they flow, and keep the pauses when joining (KEEP in fixtimes.py about .7)."""
import importlib.util, pathlib, sys, time, torch, soundfile as sf
from voxcpm import VoxCPM
HERE = pathlib.Path(__file__).resolve().parent; v = "same"; a_ = sys.argv[1:]
if "--voice" in a_: i = a_.index("--voice"); v = a_[i + 1]; del a_[i:i + 2]
film = HERE.parent / a_[0]; spec = importlib.util.spec_from_file_location("script", film / "script.py"); script = importlib.util.module_from_spec(spec); spec.loader.exec_module(script)
HOW = "relaxed, natural, expressive, small pauses, soft smile)"
STYLE = dict(same=("(casual and relaxed, chatting with a close friend, natural everyday conversation, soft smile, easy pace with small pauses)", str(HERE / "ref.flac")), man=("(A 27-year-old Indian man with a warm, friendly voice, chatting casually in Hindi with a close friend over tea, " + HOW, None), woman=("(A 26-year-old Indian woman with a warm, lively voice, chatting casually in Hindi with a close friend, " + HOW, None))
st, ref = STYLE[v]; m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False); sr = m.tts_model.sample_rate; (film / "takes").mkdir(exist_ok=True)
for a in a_[1:]:
    k, seed = a.split(":"); t = time.time(); torch.manual_seed(int(seed)); w = m.generate(text=st + " ".join(script.spoken(i) for i in script.TAKES[k]), cfg_value=2.0, inference_timesteps=14, **(dict(reference_wav_path=ref) if ref else {})); sf.write(film / "takes" / f"{k}-{seed}.wav", w, sr); print(k, round(len(w) / sr, 1), "s of voice, made in", round(time.time() - t), "s", flush=True)
