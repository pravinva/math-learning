"""Narration for the hoist films. Reuses the Vertex AI Gemini TTS helpers from dpen100."""
import importlib.util, json, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "tts", ROOT.parents[1] / "dpen100/manim-decision-loops/make_narration.py")
tts = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tts)
AUDIO = ROOT / "audio"
AUDIO.mkdir(exist_ok=True)
tts.AUDIO_DIR = AUDIO
script = json.loads((ROOT / "script.json").read_text())
token = tts.get_access_token()


def make(row):
    key, _, text = row
    wav, txt = AUDIO / f"{key}.wav", AUDIO / f"{key}.txt"
    if not (wav.exists() and txt.exists() and txt.read_text() == text):
        for attempt in range(5):
            try:
                data, mime = tts.generate_speech_vertex(token, text)
                break
            except Exception as err:
                print(key, "retry", err, flush=True)
                time.sleep(6 * (attempt + 1))
        else:
            raise RuntimeError(key)
        raw = AUDIO / f"{key}-raw.wav"
        tts.write_wav(raw, data, mime)
        tts.to_manim_wav(raw, wav)
        raw.unlink()
        txt.write_text(text)
    return key, round(tts.duration(wav), 3)


rows = [r for film in script.values() for r in film]
with ThreadPoolExecutor(4) as pool:
    durations = dict(pool.map(make, rows))
(AUDIO / "durations.json").write_text(json.dumps(durations, indent=1))
for film, rs in script.items():
    print(film, round(sum(durations[r[0]] for r in rs), 1), "s")
print({r[0]: round(len(r[2].split()) / durations[r[0]], 2) for r in rows})
