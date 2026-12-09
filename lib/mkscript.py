import json, sys
def make(path, voices, shots):
    out = []
    for t in shots:
        sid, kind, lines, note = t[:4]; extra = t[4] if len(t) > 4 else {}
        vo = []
        for l in lines:
            who, text = l[0], l[1]
            d = {'text': text}
            if who != 'N': d['who'] = who
            if len(l) > 2: d['say'] = l[2]
            vo.append(d)
        e = {'id': sid, 'kind': kind, 'note': note}
        if vo: e['vo'] = vo
        e.update(extra); out.append(e)
    json.dump({'voices': voices, 'gap': [0.35, 0.75], 'shots': out}, open(path, 'w'), indent=1)
    words = sum(len(l[1].split()) for t in shots for l in t[2])
    print(path, len(out), 'shots', words, 'words')
