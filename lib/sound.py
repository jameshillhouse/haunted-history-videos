"""python3 sound.py <name>   (run in the story folder)
Mixes vo_<name>.wav + SFX cues + music bed -> final_<name>.wav at -14 LUFS, and writes <name>.srt (+ chapters_<name>.txt).
Music: a shot in script_<name>.json may carry "mood": warm|tense|mystery|triumph; it holds until the next "mood". Default mystery.
Cards and chapter titles get the bed dipped. A shot with id "end" (Subscribe card) gets the outro bed brought up."""
import sys, json, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'kit'))
from sfx_cc import *
which = sys.argv[1]
tl = json.load(open(f'vo_{which}.json')); meta = {s['id']: s for s in json.load(open(f'script_{which}.json'))['shots']}
cues = json.load(open(f'cues_{which}.json')); T = tl['total']
marks = [(0, 'mystery')]
for s in tl['shots']:
    m = meta[s['id']].get('mood')
    if m: marks.append((s['start'], m))
secs = [[a, (marks[i + 1][0] if i + 1 < len(marks) else T + 1), m] for i, (a, m) in enumerate(marks) if (i + 1 == len(marks) or marks[i + 1][0] > a)]
dips = [[s['start'], s['end'], .35] for s in tl['shots'] if meta[s['id']].get('kind') in ('card', 'title')]
n = int((T + 1) * SR); f = np.zeros((n, 2))
for name, t, gain in cues['fx']: place(f, fx(name), t, gain)
b = bed(T + 1, secs, dips)[:n]
for s in tl['shots']:
    if s['id'] == 'end': b[int(s['start'] * SR):] *= 2.2
mix(f'vo_{which}.wav', f, b, f'final_{which}.wav')
def ts(x): h, r = divmod(x, 3600); m, s = divmod(r, 60); return f'{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s % 1) * 1000):03d}'
out, k = [], 1
for s in tl['shots']:
    for ln in s['lines']:
        out.append(f"{k}\n{ts(s['start'] + ln['t0'])} --> {ts(s['start'] + ln['t1'])}\n{ln['text']}\n"); k += 1
open(f'{which}.srt', 'w').write('\n'.join(out))
titles = [s for s in tl['shots'] if meta[s['id']].get('kind') == 'title']
if titles:
    ch = [('0:00', 'Cold open')] + [(f"{int(s['start'] // 60)}:{int(s['start'] % 60):02d}", meta[s['id']]['note']) for s in titles]
    open(f'chapters_{which}.txt', 'w').write('\n'.join(f'{a} {b_}' for a, b_ in ch))
print('mixed', which, f'{T:.1f}s')
