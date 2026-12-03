"""Find when each script line is spoken in a module's voiceover, and write timing.json + captions.vtt.
Usage: python3 timing.py <course-id> <module> <voice.mp3> <work_dir>
The ElevenLabs text (prompts.cjs) puts a 0.9 s pause between lines and 1.5 s between scenes, so we pick
the pauses that best fit each line's word count (longer pauses preferred, scene breaks favoured)."""
import json, os, re, subprocess, sys
cid, mod, src, work = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
os.makedirs(work, exist_ok=True)
V = json.load(open(os.path.join(os.path.dirname(__file__), '../../courses/video', cid + '.json')))
M = next(m for m in V['modules'] if m['module'] == mod)
lines = [(si, l) for si, s in enumerate(M['scenes']) for l in s['lines']]
words = [len((l.get('say') or l['text']).split()) for _, l in lines]
scene_end = [i < len(lines) - 1 and lines[i + 1][0] != lines[i][0] for i in range(len(lines))]
n = len(lines)
log = subprocess.run(['ffmpeg', '-hide_banner', '-i', src, '-af', 'silencedetect=noise=-38dB:d=0.3', '-f', 'null', '-'], capture_output=True, text=True).stderr
h, m, s = re.search(r'Duration: (\d+):(\d+):([\d.]+)', log).groups(); dur = int(h) * 3600 + int(m) * 60 + float(s)
sil = list(zip([float(x) for x in re.findall(r'silence_start: (-?[\d.]+)', log)], [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]))
lead = sil[0][1] if sil and sil[0][0] < .05 else 0.0
tail = sil[-1][0] if sil and sil[-1][1] > dur - .05 else dur
gaps = [(a, b) for a, b in sil if a > lead + .3 and b < tail - .3]
G = len(gaps)
r = (tail - lead - sum(b - a for a, b in gaps)) / sum(words)  # seconds of speech per word
pts = [(lead, lead)] + gaps + [(tail, tail)]
def cost(i, a, b):
    speech = pts[b][0] - pts[a][1] - sum(y - x for x, y in gaps[a:b - 1])
    want = r * words[i]
    pause = pts[b][1] - pts[b][0]
    return ((speech - want) / want) ** 2 * 4 - (pause * (2.0 if scene_end[i] else 1.0) if 0 < b <= G else 0)
INF = 1e18; D = {0: 0.0}; P = []
for i in range(n):
    ND, NP = {}, {}
    for b in (range(1, G + 1) if i < n - 1 else [G + 1]):
        for a, c0 in D.items():
            if a < b:
                c = c0 + cost(i, a, b)
                if c < ND.get(b, INF): ND[b], NP[b] = c, a
    D = ND; P.append(NP)
cuts, b = [], G + 1
for i in range(n - 1, -1, -1): cuts.append(b); b = P[i][b]
cuts = cuts[::-1]
starts = [lead] + [pts[c][1] for c in cuts[:-1]]
ends = [pts[c][0] for c in cuts]
cues = [{'start': round(s0, 3), 'end': round(e0, 3), 'text': l['text'], 'scene': si} for (si, l), s0, e0 in zip(lines, starts, ends)]
scenes = []
for si, sc in enumerate(M['scenes']):
    cs = [c for c in cues if c['scene'] == si]
    scenes.append({'type': sc['type'], 'start': cs[0]['start'], 'end': cs[-1]['end'], 'cues': [{'start': c['start'], 'end': c['end']} for c in cs]})
# each scene runs until the next one starts
for a, b2 in zip(scenes, scenes[1:]): a['until'] = b2['start']
scenes[-1]['until'] = dur
json.dump({'course': cid, 'module': mod, 'title': M['title'], 'duration': round(dur + .4, 3), 'scenes': scenes, 'data': M['scenes']}, open(os.path.join(work, 'timing.json'), 'w'), indent=1)
def ts(t): return '%02d:%02d:%06.3f' % (t // 3600, t % 3600 // 60, t % 60)
with open(os.path.join(work, 'captions.vtt'), 'w') as f:
    f.write('WEBVTT\n\n')
    for i, c in enumerate(cues):
        f.write(f"{i + 1}\n{ts(c['start'])} --> {ts(c['end'] + .25)}\n{c['text']}\n\n")
for c, w in zip(cues, words): print(f"{c['start']:7.2f}-{c['end']:7.2f} {c['end']-c['start']:5.2f}s ({w:2d}w) {c['text'][:60]}")
