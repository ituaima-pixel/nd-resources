"""Make the autistic girls and women video voiceover and captions.
Usage: python3 voice.py <model_dir> <out_dir>           (Kokoro, open-source, British voice bf_emma)
   or: python3 voice.py --clips <clips_dir> <out_dir>   (ready-made clips 01.mp3 ... NN.mp3, one per script line,
       e.g. Microsoft neural voices made with edge-tts; needs ffmpeg)
model_dir holds kokoro-v1.0.onnx and voices-v1.0.bin from
https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0
Writes voice.wav, timing.json (cue start/end per line) and captions.vtt."""
import json, sys, os
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

HERE = os.path.dirname(os.path.abspath(__file__))
model_dir, out = sys.argv[1], sys.argv[2]
VOICE, SPEED = "bf_emma", 0.95
LINE_GAP, SCENE_GAP, LEAD_IN, TAIL = 0.3, 0.75, 0.8, 2.0

CLIPS = None
if model_dir == "--clips":
    CLIPS, out = sys.argv[2], sys.argv[3]
    import subprocess
    def clip(n):
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", os.path.join(CLIPS, f"{n:02d}.mp3"), "-f", "f32le", "-ac", "1", "-ar", "24000", "-"], capture_output=True, check=True).stdout
        return np.frombuffer(raw, dtype=np.float32), 24000
else:
    k = Kokoro(os.path.join(model_dir, "kokoro-v1.0.onnx"), os.path.join(model_dir, "voices-v1.0.bin"))
script = json.load(open(os.path.join(HERE, "script.json")))
sr = 24000
parts = [np.zeros(int(LEAD_IN * sr), dtype=np.float32)]
t = LEAD_IN
timing = []
for si, scene in enumerate(script):
    s_start = t
    cues = []
    for li, line in enumerate(scene["lines"]):
        n_line = sum(len(x["lines"]) for x in script[:si]) + li + 1
        audio, r = clip(n_line) if CLIPS else k.create(line.get("say", line["text"]), voice=VOICE, speed=SPEED, lang="en-gb")
        assert r == sr
        audio = np.asarray(audio, dtype=np.float32)
        # trim near-silence at ends so cue times are tight
        idx = np.where(np.abs(audio) > 0.01)[0]
        if len(idx): audio = audio[max(0, idx[0] - 600): idx[-1] + 1200]
        d = len(audio) / sr
        cues.append({"start": round(t, 3), "end": round(t + d, 3), "text": line["text"]})
        parts.append(audio); t += d
        gap = LINE_GAP if li < len(scene["lines"]) - 1 else (SCENE_GAP if si < len(script) - 1 else TAIL)
        parts.append(np.zeros(int(gap * sr), dtype=np.float32)); t += gap
    timing.append({"scene": scene["scene"], "start": round(s_start, 3), "cues": cues})
for i, s in enumerate(timing):
    s["end"] = timing[i + 1]["start"] if i + 1 < len(timing) else round(t, 3)
sf.write(os.path.join(out, "voice.wav"), np.concatenate(parts), sr)
json.dump({"duration": round(t, 3), "scenes": timing}, open(os.path.join(out, "timing.json"), "w"), indent=1, ensure_ascii=False)

def ts(x):
    h, m = int(x // 3600), int(x % 3600 // 60); s = x % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}"
vtt = ["WEBVTT", "Kind: captions", "Language: en-GB", ""]
n = 1
for s in timing:
    for c in s["cues"]:
        vtt += [str(n), f"{ts(c['start'])} --> {ts(c['end'] + 0.25)}", c["text"], ""]; n += 1
open(os.path.join(out, "captions.vtt"), "w").write("\n".join(vtt))
print("duration", round(t, 1))
