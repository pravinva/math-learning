"""Write captions and one storyboard still per beat for a rendered film."""
import json
import re
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
film = sys.argv[1]
rows = {r[0]: r for r in json.loads((root / "script.json").read_text())[film]}
dur = json.loads((root / "audio/durations.json").read_text())
cues = json.loads((root / f"audio/{film}.cues.json").read_text())


def ts(t):
    return f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{t % 60:06.3f}"


out = ["WEBVTT", ""]
for (key, start), (_, nxt) in zip(cues, cues[1:]):
    text = rows[key][2]
    pos = 0
    for sent in re.findall(r"[^.?!]+[.?!]", text):
        a, b = pos / len(text), (pos + len(sent)) / len(text)
        pos += len(sent)
        out += [f"{ts(start + a * dur[key])} --> {ts(start + b * dur[key])}", sent.strip(), ""]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{nxt - 0.3:.2f}", "-i", str(root.parent / f"video/{film}.mp4"),
                    "-frames:v", "1", "-vf", "scale=640:-1", "-q:v", "4", str(root.parent / f"frames/{key}.jpg")], check=True)
(root.parent / f"video/{film}.vtt").write_text("\n".join(out))

# storyboard.js lists every beat with its start time, so a still can jump to its place in the film.
script = json.loads((root / "script.json").read_text())
story = {}
for name, rs in script.items():
    p = root / f"audio/{name}.cues.json"
    if p.exists():
        t = dict(json.loads(p.read_text()))
        if "end" not in t or any(r[0] not in t for r in rs):
            continue  # another film is still rendering; its own finish step adds it
        story[name] = [{"id": k, "t": round(t[k], 2), "title": h, "text": x} for k, h, x in rs]
(root.parent / "storyboard.js").write_text("window.STORY = " + json.dumps(story, indent=1) + ";\n")
