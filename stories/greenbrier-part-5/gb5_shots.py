"""Chapter Short: Greenbrier Ghost, part 5 (cut from Chapter 5 'The Witness'). Reuses the long video's cast, sets and Ch5 builders.
Mary Jane's three voiced lines are her printed 1897 testimony; the lawyers' bubbles are paraphrase (basically:)."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost'))
from greenbrier_shots import *


def lab(sh, x, y, t, to, t0): return G(label(sh, x, y, t, to, t0), appear(max(0.01, t0)))
def overlay(sh, svg):
    st, en, d = span(sh)
    return scene(st, en, frame_svg(svg, 'overlay'), bg='transparent', z=2)


@b
def _h01(sh):
    o = court97(False) + witness_chair(X(.5), FY + 10, 1.2)
    o += G(gzona(X(.5), FY - 40, P * .9, 'smug', op=.55), fade(.3, .6))
    o += person(X(.2), FYC + 40, P * .9, expr='smug', arms='point_r', **GARDNER) + person(X(.8), FYC + 40, P * .9, expr='smug', flip=True, **RUCKER)
    o += boxpop(sh, X(.5), Y(.14), "THE DEFENSE'S IDEA?", 'own', fill=RED, size=40)
    return S(sh, o, 'push', 1.06)


@b
def _p03(sh):
    o = court97(True, 'determined') + person(X(.78), FYC + 30, P * 1.05, expr='worried', look=-3, **SHUE_SUIT)
    o += lab(sh, X(.5), Y(.1), 'Judge J. M. McWhorter', (X(.5), Y(.3)), .2)
    o += lab(sh, X(.3), Y(.62), 'Trout Shue', (X(.68), FYC + 30 - 240 * P * 1.05), wt(sh, 'Trout'))
    return S(sh, o, 'push', 1.05)


_c5_05_base = B['c5_05']


@b
def _c5_05(sh): return _c5_05_base(sh) + overlay(sh, label(sh, X(.5), Y(.12), 'Mary Jane Heaster', (X(.5), Y(.36)), wt(sh, 'Mary')))


@b
def _h17(sh): return news(sh, 'THE SHUE CASE', 'the evidence was entirely circumstantial', 'entirely', 'THE LOCAL PAPER, 1897')


@b
def _h18(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='point_r', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR THE\nFINAL PART', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)
