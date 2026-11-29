"""Split one full voiceover recording (e.g. from ElevenLabs or a phone) into one clip per script line.
Usage: python3 split_voice.py <recording> <clips_dir> <reference_timing.json>
reference_timing.json is a timing.json from voice.py made with Kokoro for the same script; its line lengths
tell us roughly where each line should end, and we cut at the pause nearest to that (longer pauses preferred).
Then: python3 voice.py --clips <clips_dir> <work_dir>. Listen to a couple of clips to check."""
import json, os, re, subprocess, sys
src, out, ref = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
R = json.load(open(ref)); lens = [c["end"] - c["start"] for s in R["scenes"] for c in s["cues"]]
n = len(lens)
log = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", "silencedetect=noise=-38dB:d=0.15", "-f", "null", "-"], capture_output=True, text=True).stderr
h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", log).groups(); dur = int(h) * 3600 + int(m) * 60 + float(s)
sil = list(zip([float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)], [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]))
lead = sil[0][1] if sil and sil[0][0] < .05 else 0.0
tail = sil[-1][0] if sil and sil[-1][1] > dur - .05 else dur
gaps = [(a, b) for a, b in sil if a > lead + .3 and b < tail - .3]
# choose cut pauses so each line's length is closest to its reference length (scaled), preferring longer pauses
G = len(gaps); mids = [(x + y) / 2 for x, y in gaps]
r = (tail - lead) / sum(lens)
pts = [lead] + mids + [tail]           # point 0 = start, 1..G = pauses, G+1 = end
def seg(i, a, b):
    d = pts[b] - pts[a]; pause = (gaps[b - 1][1] - gaps[b - 1][0]) if 0 < b <= G else 0
    return ((d - r * lens[i]) / (r * lens[i])) ** 2 - 0.4 * pause
INF = 1e18; D = {(0, 0): 0.0}; P = {}
for i in range(n):
    targets = range(1, G + 1) if i < n - 1 else [G + 1]
    for b in targets:
        best = INF
        for a in range(0 if i == 0 else 1, b):
            if (i, a) in D:
                c = D[(i, a)] + seg(i, a, b)
                if c < best: best, P[(i + 1, b)] = c, a
        if best < INF: D[(i + 1, b)] = best
    if i == 0: D.pop((0, 0), None)
cut, b = [], G + 1
for i in range(n, 0, -1): a = P[(i, b)]; cut.append(a); b = a
cut = cut[::-1][1:]
pick = [c - 1 for c in cut]
bounds = [max(0, lead - .05)] + [(gaps[j][0] + gaps[j][1]) / 2 for j in pick] + [min(dur, tail + .1)]
for i in range(n):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-ss", f"{bounds[i]:.3f}", "-to", f"{bounds[i+1]:.3f}", "-ar", "24000", "-ac", "1", os.path.join(out, f"{i+1:02d}.mp3")], check=True)
    print(f"{i+1:02d} {bounds[i]:6.2f}-{bounds[i+1]:6.2f}  {bounds[i+1]-bounds[i]:5.2f}s  (ref {lens[i]:.2f}s, pause {gaps[pick[i]][1]-gaps[pick[i]][0] if i < n-1 else 0:.2f})")
