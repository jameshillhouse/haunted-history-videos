"""Chapter Short: The Flannan Isles, part 5: The Real Records (9:16). Reuses the long video's Epilogue builders where their
on-screen facts were re-checked 2026-12-31 (sources.md). Nobody is shown in the water or hurt."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
for p in ('../../lib', '../flannan-isles', '../lizzie-borden', '../greenbrier-ghost'): sys.path.insert(0, os.path.join(_D, p))
from flannan_shots import *
FB = dict(B)
B.clear()


def paper(cx, cy, w, h, title, rot=-1):
    return fill_bg('#4A3324') + document(cx, cy, w, h, title, 0, rot=rot)


@b
def _p01(sh):
    o = seascape(hz=Y(.66)) + overlay_dark(.3) + island(X(.5), Y(.68), 1.25, True, True, 'r')
    o += boxpop(sh, X(.5), Y(.12), '1900: 3 KEEPERS VANISHED', 'Three', fill=RED, size=40)
    o += boxpop(sh, X(.3), Y(.23), 'LEGENDS', 'legends', fill='#6B4A7A', size=40)
    o += boxpop(sh, X(.7), Y(.23), 'PAPERWORK', 'paperwork', fill='#5E6B78', size=40)
    return S(sh, o, 'push', 1.06)
@b
def _p02(sh):
    st, en, d = span(sh)
    o = seascape(hz=Y(.56)) + island(X(.74), Y(.56), .6, False, False, None)
    o += G(steamer(X(.36), Y(.62), .8) + smoke(X(.36), Y(.62) - 120, .6), [[0, {'tx': -50}], [d, {'tx': 40}, 'l']])
    o += calendar_card(sh, 'DEC 26, 1900', wt(sh, 'December'), X(.5), Y(.18))
    o += popin(caps(X(.5), Y(.34), 'NOBODY THERE', 52, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'nobody'), (X(.5), Y(.34)))
    return t_place(sh, o, 'Eilean Mor, 1900.')
@b
def _p03(sh):
    st, en, d = span(sh)
    o = seascape(hz=Y(.62)) + f'<rect x="-200" y="{Y(.62)}" width="{W() + 400}" height="{H()}" fill="{TURF}"/>' + tower(X(.8), Y(.62), 1.0, False, None)
    for i, (k, nm, w_) in enumerate(((DUCAT, 'Ducat', 'James'), (MARSHALL, 'Marshall', 'Thomas'), (MCARTHUR, 'McArthur', 'Donald'))):
        x, t = X(.2) + i * X(.24), wt(sh, w_)
        o += G(person(x, Y(.7), .95, expr='neutral', **k), [[0, {'o': 1}], [d * .72, {'o': 1}], [d * .95, {'o': 0}]])
        o += popin(caps(x, Y(.26) + (i % 2) * Y(.06), nm.upper(), 36, '#FFFFFF', stroke=INK, sw=5), t, (x, Y(.28)))
    o += popin(caps(X(.5), Y(.12), 'GONE', 72, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'gone'), (X(.5), Y(.12)))
    return S(sh, o, 'push', 1.05)
@b
def _p04(sh):
    o = landing_scene(storm=False, twisted=True, box=False) + popin(caps(X(.5), Y(.14), 'NO BODIES FOUND', 54, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'bodies'), (X(.5), Y(.14)))
    return S(sh, o, 'push', 1.06)
@b
def _p05(sh):
    t = wt(sh, 'Disappeared')
    o = paper(X(.5), Y(.42), 640, 620, 'REGISTER OF LIGHTKEEPERS')
    o += text(X(.5), Y(.32), 'Ducat, James\nMarshall, Thomas', 44, SCRIPT, INK)
    o += G(text(X(.5), Y(.5), '"Disappeared, on or about\n15 December 1900"', 42, SCRIPT, RED), fade(t, .3))
    o += popin(caps(X(.5), Y(.1), 'IN RED INK', 48, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'red'), (X(.5), Y(.1)))
    return S(sh, o, 'push', 1.06, o=(X(.5), Y(.48)))
@b
def _p06(sh):
    o = paper(X(.5), Y(.42), 640, 620, 'REGISTER OF DEATHS', rot=1)
    o += text(X(.5), Y(.3), 'Ducat, James\nMarshall, Thomas', 44, SCRIPT, INK) + caps(X(.5), Y(.42), 'CAUSE:', 36, INK)
    return S(sh, o + slam_stamp(sh, X(.5), Y(.54), 'PROBABLY DROWNING', wt(sh, 'Probably'), size=46), 'push', 1.05)
@b
def _p07(sh):
    t1, t2, t3 = wt(sh, 'Ducat'), wt(sh, 'McArthur'), wt(sh, 'Marshall')
    o = seascape(hz=Y(.28)).replace('#B9CFDB', '#C4C9CE') + f'<rect x="-200" y="{Y(.36)}" width="{W() + 400}" height="{H()}" fill="#C9B79A"/><path d="M-200 {Y(.36)} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    fam1 = person(X(.14), Y(.5), .7, expr='sad', **WIDOW) + ''.join(person(X(.3) + k * 62, Y(.5), .45, expr='sad', **KIDW) for k in range(4))
    fam2 = person(X(.14), Y(.7), .7, expr='sad', **WIDOW) + ''.join(person(X(.3) + k * 62, Y(.7), .45, expr='sad', **KIDW) for k in range(2))
    o += G(fam1, fade(t1, .3)) + G(fam2, fade(t2, .3))
    o += popin(caps(X(.5), Y(.545), 'DUCAT: WIFE + 4 CHILDREN', 36, INK), t1 + .2, (X(.5), Y(.545)))
    o += popin(caps(X(.72), Y(.62), 'McARTHUR:\nWIFE + 2', 38, INK), t2 + .2, (X(.72), Y(.62)))
    o += popin(caps(X(.5), Y(.14), 'MARSHALL: UNMARRIED', 40, '#FFFFFF', stroke=INK, sw=5), t3, (X(.5), Y(.2)))
    return S(sh, o, 'push', 1.04)
@b
def _p08(sh):
    o = paper(X(.5), Y(.42), 600, 640, 'BOARD OF TRADE', rot=2)
    o += text(X(.5), Y(.32), 'Pensions + gratuities:\nMrs. Ducat and family\n\nGratuities:\nMrs. McArthur and family', 36, SCRIPT, INK)
    return S(sh, o + slam_stamp(sh, X(.5), Y(.6), 'MARCH 1901', wt(sh, 'March'), col='#3E6FA8', size=56), 'push', 1.05)
@b
def _p09(sh):
    o = office('#9AA6B2') + desk(X(.5), Y(.64), 640, 300) + document(X(.5), Y(.6), 300, 120, '', 3, rot=-4)
    o += popin(sign(X(.5), Y(.18), 'NATIONAL RECORDS\nOF SCOTLAND', size=34, fill='#F2EBD0'), wt(sh, 'National'), (X(.5), Y(.18)))
    o += popin(caps(X(.5), Y(.36), 'THE LOGBOOK?', 50, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'logbook'), (X(.5), Y(.36)))
    return S(sh, o, 'push', 1.05)
@b
def _p10(sh):
    ln = line(sh)
    o = paper(X(.5), Y(.42), 640, 640, 'NATIONAL RECORDS OF SCOTLAND')
    o += text(X(.5), Y(.42), wrap('"' + ln['text'] + '"', 20), 44, SCRIPT, INK, kf=typewrite(ln['t0'], ln['t1']))
    return S(sh, o, 'push', 1.06)
@b
def _p11(sh):
    o = lamp_room(True) + f'<rect x="{X(.08)}" y="{Y(.5)}" width="160" height="180" rx="10" fill="#8C9199" stroke="{INK}" stroke-width="3"/>' + ''.join(f'<circle cx="{X(.08) + 40 + k * 40}" cy="{Y(.55)}" r="8" fill="{["#7CF08A", "#F7D35C", "#47E2F0"][k]}"/>' for k in range(3))
    o += calendar_card(sh, 'SEPT 28, 1971', wt(sh, 'September'), X(.5), Y(.15))
    o += popin(caps(X(.5), Y(.3), 'AUTOMATIC', 50, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'automatic'), (X(.5), Y(.3)))
    o += popin(caps(X(.5), Y(.68), 'NO KEEPERS NOW', 40, '#FFFFFF', stroke=INK, sw=5), wt(sh, 'keepers'), (X(.5), Y(.68)))
    return S(sh, o, 'push', 1.05)
@b
def _p12(sh):
    o = isle_scene(night=True, beam='l') + G(fill_ghost(X(.24), Y(.56), .9, .4), fade(.3, 1.2))
    o += popin(caps(X(.5), Y(.14), 'THE PHANTOM OF\nTHE SEVEN HUNTERS', 46, '#FFFFFF', stroke=INK, sw=5), wt(sh, 'Phantom'), (X(.5), Y(.14)))
    return S(sh, o, 'push', 1.06)
@b
def _p13(sh): return FB['e10'](sh)
@b
def _p15(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='point_r', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FLANNAN ISLES: THE END', size=34, fill='#F2EBD0'), .2, (X(.5), Y(.14)))
    o += popin(sign(X(.5), Y(.25), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.25)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
