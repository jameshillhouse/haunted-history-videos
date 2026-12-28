"""Chapter Short: The Flannan Isles, part 2: The Empty Lighthouse (9:16). Reuses the long video's cast, places and some builders
(only ones whose on-screen facts were re-checked 2026-12-28). Nobody is shown in the water or hurt."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
for p in ('../../lib', '../flannan-isles', '../lizzie-borden', '../greenbrier-ghost'): sys.path.insert(0, os.path.join(_D, p))
from flannan_shots import *
FB = dict(B)
B.clear()


def tagbox(sh, x, y, t, word, fill='#5E6B78', size=44): return boxpop(sh, x, y, t, word, fill=fill, size=size)


@b
def _h01(sh):
    o = seascape(hz=Y(.66)) + overlay_dark(.3) + island(X(.5), Y(.68), 1.25, True, True, 'r')
    o += tagbox(sh, X(.5), Y(.1), '3 KEEPERS', 'Three', fill=RED, size=52)
    o += G(caps(X(.5), Y(.17), 'VANISHED', 50, '#FFFFFF', stroke=INK, sw=6), pop(wt(sh, 'vanished')), (X(.5), Y(.17)))
    o += G(burst(X(.5) + 75, Y(.68) - 435, 40, '#FFF3B0', 10), pop(wt(sh, 'lamps')), (X(.5) + 75, Y(.68) - 435))
    fx('ding', sh, wt(sh, 'lamps'), .4)
    return S(sh, o, 'push', 1.06)
@b
def _h02(sh):
    o = seascape(hz=Y(.62)) + island(X(.5), Y(.64), 1.1, False, True, None)
    o += calendar_card(sh, 'DEC 26', wt(sh, 'Boxing'), X(.5), Y(.2))
    return t_place(sh, o, 'Eilean Mor, 1900.')
@b
def _h03(sh):
    st, en, d = span(sh)
    o = seascape(hz=Y(.5)) + island(X(.84), Y(.48), .45, lit=False, chapel_=False)
    o += G(steamer(X(.42), Y(.56), .75) + smoke(X(.42), Y(.56) - 110, .6), [[0, {'tx': -60}], [d, {'tx': 60}, 'l']])
    o += f'<rect x="-200" y="{Y(.74)}" width="{W() + 400}" height="{H()}" fill="#2B2C30" stroke="{INK}" stroke-width="3"/>'
    o += person(X(.5), Y(.76), P * .95, expr='determined', **MOORE)
    o += label(sh, X(.5), Y(.12), 'Joseph Moore, relief keeper', (X(.5), Y(.36)), .3)
    return S(sh, o, 'push', 1.04)
@b
def _h04(sh): return FB['c2_08'](sh)
@b
def _h05(sh):
    t = wt(sh, 'rocket')
    o = seascape(hz=Y(.8)) + f'<rect x="-200" y="{Y(.74)}" width="{W() + 400}" height="60" fill="#2B2C30" stroke="{INK}" stroke-width="3"/>'
    o += person(X(.3), Y(.76), P * 1.1, expr='worried', arms='up', **HARVIE) + label(sh, X(.5), Y(.14), 'Captain Harvie', (X(.3), Y(.4)), .3)
    rk = f'<path d="M{X(.42)} {Y(.7)} Q{X(.6)} {Y(.1)} {X(.78)} {Y(.24)}" fill="none" stroke="#F7D35C" stroke-width="5" stroke-dasharray="14 10"/>'
    o += G(rk, draw(t, .8)) + G(burst(X(.78), Y(.24), 60, '#F7D35C'), pop(t + .8))
    fx('whoosh', sh, t, .5); fx('boom', sh, t + .8, .3)
    return S(sh, o, 'push', 1.05)
@b
def _h06(sh): return FB['c2_10'](sh)
@b
def _h07(sh): return FB['c3_01'](sh)
@b
def _h08(sh): return FB['c3_02'](sh)
@b
def _h09(sh): return FB['c3_04'](sh)
@b
def _h10(sh):
    o = bunk_room() + G(caps(X(.5), Y(.86), 'NOBODY', 50, '#FFFFFF', stroke=INK, sw=6), pop(.4), (X(.5), Y(.86)))
    return S(sh, o, 'pan')
@b
def _h11(sh):
    o = pegs((False, False, True))
    o += popin(mark(X(.28), Y(.5), False, 1.4), wt(sh, 'gone'), (X(.28), Y(.5))) + popin(mark(X(.5), Y(.5), False, 1.4), wt(sh, 'gone') + .2, (X(.5), Y(.5)))
    o += tagbox(sh, X(.38), Y(.12), '2 GONE', 'Two', fill=RED, size=48)
    o += tagbox(sh, X(.72), Y(.8), '1 LEFT', 'oilskins', fill=GREEN, size=44)
    return S(sh, o, 'push', 1.05)
@b
def _h13(sh):
    st, en, d = span(sh)
    o = fill_bg('#C4C9CE') + f'<path d="M-200 {Y(.5)} Q{X(.5)} {Y(.42)} {W() + 200} {Y(.52)} V{H() + 200} H-200 Z" fill="{TURF}" stroke="{INK}" stroke-width="3"/>'
    o += ''.join(G(person(X(k), Y(.72) - j * 30, .8, expr='worried', arms='chin' if j else 'down', flip=bool(j), walk=(0, d), **SAILOR), [[0, {'tx': 0}], [d, {'tx': 60 if j else -60}, 'l']]) for j, k in enumerate((.2, .5, .8)))
    o += popin(caps(X(.5), Y(.16), 'NO TRACE', 60, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'No'), (X(.5), Y(.16)))
    return S(sh, o, 'pan')
@b
def _h14(sh): return FB['c3_12'](sh)
@b
def _h15(sh): return FB['c3_13'](sh)
@b
def _h16(sh):
    o = seascape(night=True, hz=Y(.68)) + f'<rect x="-200" y="{Y(.66)}" width="{W() + 400}" height="{H()}" fill="#2F4A30"/>' + tower(X(.72), Y(.7), 1.2, True, 'l', True)
    o += ''.join(person(X(.12) + i * 75, Y(.72), .65, expr='determined', **k) for i, k in enumerate((MOORE, SAILOR, SAILOR, dict(SAILOR, hat_col='#2B2C30'))))
    o += tagbox(sh, X(.5), Y(.14), 'MOORE + 3 MEN', 'buoymaster', fill='#5E6B78', size=44)
    o += G(caps(X(.5), Y(.24), 'THE LIGHT STAYS ON', 42, '#F7D35C'), pop(wt(sh, 'light')), (X(.5), Y(.24)))
    return S(sh, o + overlay_dark(.1), 'push', 1.04)
@b
def _h17(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='point_r', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'PART 3: THE WEST LANDING', size=34, fill='#F2EBD0'), wt(sh, 'Next'), (X(.5), Y(.14)))
    o += popin(sign(X(.5), Y(.25), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.25)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
