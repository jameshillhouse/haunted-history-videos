"""Chapter Short: The Flannan Isles, part 4: The Legend Grows (9:16). Reuses the long video's Chapter 5 builders
whose on-screen facts were re-checked 2026-12-30 (sources.md). Nobody is shown hurt or in the water."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
for p in ('../../lib', '../flannan-isles', '../lizzie-borden', '../greenbrier-ghost'): sys.path.insert(0, os.path.join(_D, p))
from flannan_shots import *
FB = dict(B)
B.clear()


@b
def _q01(sh):
    o = seascape(hz=Y(.66)) + overlay_dark(.3) + island(X(.5), Y(.68), 1.25, True, True, 'r')
    o += boxpop(sh, X(.5), Y(.12), '1900: 3 KEEPERS VANISHED', 'Three', fill=RED, size=40)
    o += boxpop(sh, X(.5), Y(.22), 'A POEM + A FAKE LOG', 'poem', fill='#5E6B78', size=40)
    return S(sh, o, 'push', 1.06)
@b
def _q02(sh):
    o = seascape(hz=Y(.62)) + island(X(.5), Y(.66), 1.0, False, False, None) + caption(sh, 'Eilean Mor, December 1900.', .2)
    o += popin(caps(X(.5), Y(.16), 'NO TRACE', 70, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'no'), (X(.5), Y(.16)))
    return S(sh, o, 'pull')
@b
def _q03(sh):
    pics = (lambda x, y: f'<path d="M{x - 90} {y + 20} q30 -80 60 0 q30 80 60 0 q30 -80 60 -20" fill="none" stroke="#3F9A50" stroke-width="22" stroke-linecap="round"/><circle cx="{x + 92}" cy="{y - 2}" r="20" fill="#3F9A50" stroke="{INK}" stroke-width="3"/>',
            lambda x, y: person(x, y + 120, .55, expr='smug', hat='fedora', hat_col='#2B2C30', suit='black', skin='white', hair='none', tie=None),
            lambda x, y: person(x, y + 120, .55, expr='grin', skin='white', suit='maroon', hair='none', hat='top', hat_col='#2B2C30', beard='black', tie=None))
    o = fill_bg('#000')
    for i, (w_, lab, pf, bg) in enumerate(zip(('serpent', 'spies', 'Pirates'), ('SEA SERPENT', 'FOREIGN SPIES', 'PIRATES'), pics, ('#3F6E8C', '#4A4458', '#5A3C2A'))):
        x0, y0, pw, ph = 0, Y(.1) + i * Y(.207), W(), Y(.2)
        t = 0 if i == 0 else wt(sh, w_)
        inner = pf(X(.3), y0 + ph * .45) + caps(X(.68), y0 + ph * .5, lab, 44, '#FFFFFF')
        o += G(panel(x0, y0, pw, ph, inner, bg), slide(t, 60, 0) if i else fade(0, .2)); fx('whoosh', sh, t, .3)
    return S(sh, o)
@b
def _q04(sh):
    o = seascape(night=True, hz=Y(.7)) + island(X(.5), Y(.74), .9, True, True, 'l') + G(fill_ghost(X(.3), Y(.6), 1.1, .5), fade(.4, 1.0)) + overlay_dark(.15)
    o += popin(caps(X(.5), Y(.15), 'THE PHANTOM OF\nTHE SEVEN HUNTERS', 46, '#FFFFFF'), wt(sh, 'Phantom'), (X(.5), Y(.15)))
    return S(sh, o, 'push', 1.06)
@b
def _q05(sh):
    o = bookshelf(-20, -20, W() + 40, H() + 40, 6) + overlay_dark(.3) + person(X(.5), FY + 20, P * 1.1, expr='smug', arms='hold', **GIBSON)
    o += label(sh, X(.5), Y(.13), 'Wilfrid Wilson Gibson, poet', (X(.42), Y(.4)), .3) + boxpop(sh, X(.5), Y(.69), '1912: "FLANNAN ISLE"', '1912', fill='#5E6B78', size=40)
    return S(sh, o, 'push', 1.05)
@b
def _q06(sh): return close(sh, dict(GIBSON, expr='talk'), bookshelf(-20, -20, W() + 40, H() + 40, 6) + overlay_dark(.3), side=1)
@b
def _q07(sh):
    t3, t4 = wt(sh, 'overtoppled'), wt(sh, 'None')
    o = fill_bg('#4A3324') + f'<rect x="{X(.1)}" y="{Y(.12)}" width="{X(.8)}" height="{Y(.58)}" fill="#F4EDD9" stroke="{INK}" stroke-width="{LW2}"/>'
    for i, s_ in enumerate(('a door ajar,', 'an untouched meal,', 'an overtoppled chair.')):
        o += G(text(X(.5), Y(.24) + i * Y(.12), s_, 48, SCRIPT, INK), fade(t3, .2)) if i == 2 else text(X(.5), Y(.24) + i * Y(.12), s_, 48, SCRIPT, INK)
    o += slam_stamp(sh, X(.5), Y(.6), 'NOT IN THE REPORT', t4, size=44)
    return S(sh, o, 'push', 1.05)
@b
def _q08(sh):
    o = info_bg() + person(X(.5), FY, P, expr='grin', arms='present', **GADDIS) + label(sh, X(.3), Y(.12), 'Vincent Gaddis', (X(.44), Y(.46)), .3)
    bx, by, bw, bh = X(.6), Y(.2), 220, 300
    bk = f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#3A2A5E" stroke="{INK}" stroke-width="{LW2}"/>' + caps(bx + bw / 2, by + 90, 'INVISIBLE\nHORIZONS', 30, '#F7D35C') + caps(bx + bw / 2, by + 240, '1965', 44, '#FFFFFF')
    return S(sh, o + popin(bk, wt(sh, '1965'), (bx + bw / 2, by + bh / 2)), 'push', 1.05)
@b
def _q09(sh):
    o = fill_bg('#4A3324') + logbook(X(.5), Y(.48), 660, 560, '', '')
    for i, (w_, t_) in enumerate((('Gales', 'Gales!'), ('crying', 'McArthur crying!'), ('praying', 'All three praying!'))):
        o += gbub(sh, X(.5), Y(.26) + i * Y(.17), t_, t0=wt(sh, w_))
    o += stamp(X(.5), Y(.69), 'AS PRINTED IN 1965', '#6B4A31', 30, rot=-3)
    return S(sh, o, 'push', 1.05)
@b
def _q10(sh): return FB['c5_09'](sh)
@b
def _q11(sh):
    t = wt(sh, 'fake')
    mx, my, mw, mh = X(.5), Y(.46), 380, 500
    o = fill_bg('#5E5A6E') + (f'<g transform="rotate(-4 {mx} {my})"><rect x="{mx - mw / 2}" y="{my - mh / 2}" width="{mw}" height="{mh}" fill="#F4EFE2" stroke="{INK}" stroke-width="{LW2}"/>'
         f'<rect x="{mx - mw / 2}" y="{my - mh / 2}" width="{mw}" height="{mh * .16}" fill="#B23A3A" stroke="{INK}" stroke-width="{LW2}"/>' + caps(mx, my - mh / 2 + mh * .08, '1929', 40, '#FFFFFF')
         + caps(mx, my - mh * .18, 'TRUE STRANGE\nSTORIES', 40) + g(mx, my + mh * .38, .45, tower(0, 0, 1, False)) + '</g>')
    o += popin(caps(X(.5), Y(.14), 'BY "ERNEST FALLON" ?', 40, '#FFFFFF'), wt(sh, 'Ernest'), (X(.5), Y(.14)))
    return S(sh, o + slam_stamp(sh, X(.5), Y(.5), 'FAKE NAME?', t, size=56), 'push', 1.05)
@b
def _q12(sh): return FB['c5_11'](sh)
@b
def _q13(sh): return FB['c4_05'](sh)
@b
def _q14(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='point_r', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'PART 5: THE REAL RECORDS', size=34, fill='#F2EBD0'), wt(sh, 'Next'), (X(.5), Y(.14)))
    o += popin(sign(X(.5), Y(.25), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.25)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
