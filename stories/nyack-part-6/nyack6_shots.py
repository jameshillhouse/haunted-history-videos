"""Chapter Short 'Nyack, part 6: Legally Haunted' (cut from Chapter 5). Reuses the long video's and part 5's builders where they fit."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'stambovsky-v-ackley'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'nyack-part-5'))
import stambovsky_shots as L
import nyack5_shots as N5
from stambovsky_shots import *

B6 = {}
def b6(fn): B6[fn.__name__.split('_', 1)[1]] = fn; return fn


@b6
def _p01(sh):
    o = L.B['r01'](sh)
    t = wt(sh, '1991')
    extra = popin(price_box(X(.5), Y(.26), '1991', fill='#5E6B78', size=48), t, (X(.5), Y(.26)))
    fx('pop', sh, t)
    return o.replace('</svg></div></div>', extra + '</svg></div></div>', 1)


@b6
def _p03(sh): return t_place(sh, house_scene(), 'Nyack, New York.')


@b6
def _p04(sh):
    t1, t2 = wt(sh, 'Reader'), wt(sh, 'local')
    o = ackley_hall() + person(X(.5), FY + 40, P * 1.05, expr='grin', arms='present', **HELEN)
    o += popin(magazine(X(.27), Y(.2), 220, 290, -6), t1, (X(.27), Y(.2))); fx('paper', sh, t1, .6)
    o += popin(newspaper(X(.74), Y(.2), 260, 220, 'GHOSTS!', rot=5, masthead='LOCAL PAPER'), t2, (X(.74), Y(.2))); fx('paper', sh, t2, .6)
    o += label(sh, X(.5), Y(.4), 'Helen Ackley', (X(.5), FY + 40 - 250 * P * 1.05), .2)
    return S(sh, o, 'push', 1.05)


@b6
def _p07(sh):
    t = wt(sh, 'first')
    o = courtroom([LEHNER], ['sad']) + document(X(.5), Y(.6), 420, 300, 'LAWSUIT', 5, rot=-4)
    o += G(N5.stamp(X(.5), Y(.6), 'DISMISSED', size=64, w=400), slam(t, 2.0), (X(.5), Y(.6)))
    fx('thud', sh, t + .12, 1.0)
    return S(sh, o, cam=shake(t + .12, 10, .3))


@b6
def _p08(sh): return spot(sh, dict(RUBIN, expr='smug'), 'Justice Rubin')


@b6
def _p09(sh):
    o = logic_boxes(sh, 0)
    o += popin(price_box(X(.5), Y(.18), "READER'S DIGEST", fill='#5E6B78', size=30), wt(sh, 'reported'), (X(.5), Y(.18)))
    o += popin(price_box(X(.5), Y(.31), 'LOCAL PAPER', fill='#5E6B78', size=30), wt(sh, 'print'), (X(.5), Y(.31)))
    t = wt(sh, 'deny')
    o += G(arrow(X(.5), Y(.38), X(.5), Y(.5), RED, 40), wipe(t - .3, .3))
    o += popin(price_box(X(.5), Y(.58), "CAN'T TAKE IT BACK", fill=RED, size=36), t, (X(.5), Y(.58))); fx('ding', sh, t)
    return S(sh, o)


@b6
def _p17(sh):
    o = host_wall() + host(X(.5), H() * 1.15, 2.6, expr='grin', arms='up', talk=(line(sh)['t0'], line(sh)['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)


MAP = {'p02': ('L', 'c5_09'), 'p05': ('N5', 'q04'), 'p06': ('L', 'c5_07b'), 'p10': ('L', 'c5_08'),
       'p11': ('L', 'c5_11'), 'p12': ('L', 'c5_13'), 'p13': ('L', 'c5_17'), 'p14': ('L', 'c5_20'), 'p15': ('L', 'c5_22'), 'p16': ('L', 'c5_24')}


def build(sh, meta):
    if meta.get('kind') == 'card': return t_card(sh, wrap(ltext(sh), 16))
    sid = sh['id']
    if sid in B6: return B6[sid](sh)
    src, k = MAP[sid]
    return (L.B if src == 'L' else N5.B5)[k](sh)
