"""python3 build.py <name> <16:9|9:16> <shots_module>  (run in the story folder; reads script_<name>.json + vo_<name>.json)
-> page_<name>.html, cues_<name>.json, stills_<name>.txt"""
import sys, json, os, traceback
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'kit')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import animlib
which = sys.argv[1]
animlib.set_format(sys.argv[2])
sys.path.insert(0, os.getcwd())
shots = __import__(sys.argv[3])
from cast import fonts_head
from animlib import page
script = json.load(open(f'script_{which}.json')); tl = json.load(open(f'vo_{which}.json'))
meta = {s['id']: s for s in script['shots']}
S, bad = [], []
for sh in tl['shots']:
    m = meta[sh['id']]; sh = dict(sh, **{k: v for k, v in m.items() if k in ('xout', 'xin')})
    try: S.append(shots.build(sh, m))
    except Exception as e: bad.append(sh['id']); traceback.print_exc(limit=2)
open(f'page_{which}.html', 'w').write(page(S, fonts_head(os.path.expanduser('~/fonts'))))
json.dump({'total': tl['total'], 'fx': shots.CUES}, open(f'cues_{which}.json', 'w'))
st = [round(s['start'] + (s['end'] - s['start']) * .7, 2) for s in tl['shots']]
open(f'stills_{which}.txt', 'w').write(','.join(map(str, st)))
print(which, len(S), 'shots', 'BAD:', bad, f"total {tl['total']:.1f}s")
