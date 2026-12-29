"""Chapter Short: The Flannan Isles, part 3: The West Landing (9:16). Reuses the long video's Chapter 4 builders
whose on-screen facts were re-checked 2026-12-29. Nobody is shown in the water or hurt."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
for p in ('../../lib', '../flannan-isles', '../lizzie-borden', '../greenbrier-ghost'): sys.path.insert(0, os.path.join(_D, p))
from flannan_shots import *
FB = dict(B)
B.clear()


@b
def _p01(sh):
    o = seascape(hz=Y(.66)) + overlay_dark(.3) + island(X(.5), Y(.68), 1.25, True, True, 'r')
    o += boxpop(sh, X(.5), Y(.12), '3 KEEPERS VANISHED', 'Three', fill=RED, size=44)
    o += boxpop(sh, X(.5), Y(.22), 'CLUE: 110 FT UP', '110', fill='#5E6B78', size=44)
    return S(sh, o, 'push', 1.06)
@b
def _p02(sh):
    o = landing_scene() + person(X(.5), Y(.62), P * .9, expr='determined', **MUIRHEAD) + label(sh, X(.5), Y(.13), 'Superintendent\nRobert Muirhead', (X(.46), Y(.33)), .4)
    o += calendar_card(sh, 'DEC 29, 1900', wt(sh, 'December'), X(.5), Y(.7))
    return S(sh, o, 'push', 1.05)
@b
def _p03(sh):
    t = wt(sh, '13')
    o = fill_bg('#4A3324') + logbook(X(.5), Y(.42), 640, 460, 'Dec 11  ~~~~~~\nDec 12  ~~~~~~', 'Dec 13  ~~~~~~\n', size=44)
    o += popin(price_box(X(.5), Y(.66), 'LAST ENTRY: DEC 13', fill=RED, size=40), wt(sh, 'stopped'), (X(.5), Y(.66)))
    return S(sh, o, 'push', 1.06)
@b
def _p04(sh):
    t = wt(sh, '9')
    o = fill_bg('#4A3324') + slate(X(.5), Y(.38), 600, 480, ('Dec 14  ~~~~~~~~', 'Dec 15  9 a.m.  ~~~~', 'barometer, thermometer, wind'), 40)
    o += popin(price_box(X(.5), Y(.66), '9 A.M., DEC 15', fill=RED, size=44), t, (X(.5), Y(.66)))
    return S(sh, o, 'push', 1.05)
@b
def _p07(sh): return S(sh, landing_scene() + measure(X(.12), Y(.86), Y(.62), '70 FT', wt(sh, '70'), sh, 'r') + place_caption('The west landing.', 52, corner='tl', kf=type_cps(.25, 'The west landing.', 16)), 'push', 1.05)
@b
def _p08(sh): return FB['c4_09'](sh)
@b
def _p09(sh): return FB['c4_10'](sh)
@b
def _p10(sh): return FB['c4_11'](sh)
@b
def _p11(sh): return FB['c4_13'](sh)
@b
def _p12(sh): return FB['c4_14'](sh)
@b
def _p13(sh): return FB['c4_18'](sh)
@b
def _p14(sh): return FB['c4_16'](sh)
@b
def _p15(sh):
    ln = line(sh)
    st, en, d = span(sh)
    w = G(wave_big(X(.3), Y(.86), 1.2), [[0, {'tx': -400, 'o': 0}], [.3, {'o': 1}], [d * .6, {'tx': 200}, 'o'], [d, {'tx': 600, 'o': 0}]])
    o = landing_scene(storm=True, box=False) + w + say(X(.5), Y(.3), wrap(ln['text'], 22), 46, kf=appear(ln['t0']))
    fx('boom', sh, d * .3, .5); fx('whoosh', sh, .2, .6)
    return S(sh, o, cam=shake(d * .3, 10, .5))
@b
def _p16(sh):
    o = seascape(hz=Y(.6)) + island(X(.5), Y(.64), .8, False, True, None)
    o += popin(caps(X(.5), Y(.16), 'NO TRACE', 64, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'No'), (X(.5), Y(.16)))
    return S(sh, o, 'push', 1.04)
@b
def _p18(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='point_r', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'PART 4: THE LEGEND GROWS', size=34, fill='#F2EBD0'), wt(sh, 'Next'), (X(.5), Y(.14)))
    o += popin(sign(X(.5), Y(.25), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.25)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
