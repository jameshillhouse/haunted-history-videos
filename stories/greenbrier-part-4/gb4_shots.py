"""Chapter Short: Greenbrier Ghost, part 4 (cut from Chapter 4 'The Schoolhouse' of the long video). Reuses the long video's cast, sets and Ch4 builders.
No body or injury is ever shown; the finding is stated once on a document. Shue's 'can't prove it' is a paraphrase (basically:)."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost'))
from greenbrier_shots import *


def lab(sh, x, y, t, to, t0): return G(label(sh, x, y, t, to, t0), appear(max(0.01, t0)))
def snow(n=60): return ''.join(f'<circle cx="{(i * 97) % int(W())}" cy="{(i * 53) % int(H())}" r="3" fill="#FFFFFF" opacity=".8"/>' for i in range(n))
def overlay(sh, svg):
    st, en, d = span(sh)
    return scene(st, en, frame_svg(svg, 'overlay'), bg='transparent', z=2)


@b
def _h01(sh):
    o = hill_cemetery(snow=False, grey=True)
    for i, (who, x) in enumerate(((KNAPP, .26), (DOC2, .5), (DOC3, .74))):
        o += popin(person(X(x), FYC + 30, P * .8, expr='determined', **who), .3 + i * .25, (X(x), FYC - 150)); fx('pop', sh, .3 + i * .25, .4)
    o += boxpop(sh, X(.5), Y(.14), '3 DOCTORS', 'three', fill='#5E6B78', size=52)
    o += popin(sign(X(.5), Y(.26), 'JAIL', size=48, fill=RED, col='#FFFFFF'), wt(sh, 'jail'), (X(.5), Y(.26)))
    fx('boom', sh, wt(sh, 'jail'), .4)
    return S(sh, o, 'push', 1.06)


@b
def _h02(sh): return t_place(sh, mountains(snow=True) + farmhouse(X(.5), FY, .95, snow=True) + snow(), 'Greenbrier County, 1897.')


@b
def _h04(sh):
    o = town() + person(X(.5), FYC, P * 1.05, expr='smug', arms='shrug', **SHUE_SUIT)
    o += lab(sh, X(.5), Y(.13), 'Trout Shue', (X(.5), FYC - 300 * P * 1.05), .2)
    o += gbub(sh, X(.5), Y(.3), "basically:\nThey can't\nprove a thing.", tail=(X(.5), FYC - 260 * P * 1.05), t0=wt(sh, 'never'))
    return S(sh, o, 'push', 1.05)


@b
def _h07(sh):
    t = wt(sh, 'dislocated')
    o = fill_bg('#4A3324') + document(X(.5), Y(.46), 580, 760, 'POST-MORTEM, 1897', 0)
    o += text(X(.5), Y(.42), 'Neck dislocated.\nWindpipe crushed.', 54, SCRIPT, INK)
    o += G(f'<path d="M{X(.5) - 220} {Y(.5)} Q{X(.5)} {Y(.52)} {X(.5) + 220} {Y(.495)}" stroke="{RED}" stroke-width="8" fill="none" stroke-linecap="round"/>', draw(t, .4))
    o += caption(sh, 'Doctors\' report, 1897.', .1)
    fx('thud', sh, t, .6)
    return S(sh, o, 'push', 1.08)


@b
def _h08(sh):
    t = wt(sh, 'everlasting')
    o = info_bg() + notebook(X(.5), Y(.42), 'Everlasting\nfaint.', 560, 380, struck=True, kf_strike=draw(t + .3, .35))
    o += boxpop(sh, X(.5), Y(.66), 'FIRST DIAGNOSIS', tt=.1, fill='#5E6B78', size=40)
    fx('click', sh, t + .3)
    return S(sh, o, 'push', 1.05)


_c4_07_base = B['c4_07']


@b
def _c4_07(sh): return _c4_07_base(sh) + overlay(sh, boxpop(sh, X(.5), Y(.14), '4 WEEKS LATER', 'four', fill='#5E6B78', size=48) + boxpop(sh, X(.5), Y(.25), 'CHARGED: MURDER', 'charged', fill=RED, size=42))


@b
def _c4_12(sh):
    o = prison() + popin(sign(X(.5), Y(.2), 'SERVED A TERM', size=50, fill='#F2EBD0', col=RED), wt(sh, 'served'), (X(.5), Y(.2)))
    return S(sh, o, 'push', 1.05)


@b
def _c4_13(sh):
    hz = Y(.72)
    bars = ''.join(f'<path d="M{x} -200 V{H() + 200}" stroke="#3A3E45" stroke-width="14"/>' for x in range(int(X(.08)), int(W()), 110))
    o = fill_bg('#6E6A66') + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#55524E"/>' + person(X(.5), FYC, P * 1.1, expr='smug', arms='shrug', **SHUE_SUIT) + bars
    o += boxpop(sh, X(.5), Y(.16), '7 WOMEN?', 'seven', fill=RED, size=56)
    o += caption(sh, 'Reportedly.', .2)
    return S(sh, o, 'push', 1.06)


@b
def _h15(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='point_r', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR PART 5', size=48, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)


# ---- QA fixes (storyboard 2026-12-16)
@b
def _h04(sh):
    s = P * 1.05; hy = FYC - 196 * s
    o = town() + person(X(.5), FYC, s, expr='smug', arms='shrug', **SHUE_SUIT)
    o += lab(sh, X(.22), Y(.62), 'Trout Shue', (X(.42), hy + 40), .2)
    o += gbub(sh, X(.5), Y(.24), "basically:\nThey can't\nprove a thing.", tail=(X(.5), hy - 60), t0=wt(sh, 'never'))
    return S(sh, o, 'push', 1.05)


@b
def _c4_02(sh):
    o = mountains(snow=True, hz=Y(.64)) + schoolhouse(X(.5), FY, .9)
    return S(sh, o + label(sh, X(.5), Y(.15), 'one-room\nschoolhouse', (X(.5), FY - 400), .3), 'pull')


@b
def _c4_10(sh):
    inner = '<rect width="2000" height="2000" x="-1000" y="-1000" fill="#CFC4AE"/>' + person(X(.5), Y(.42) + 170, .7, skin='grey', suit='grey', hair='bun', hair_col='#777777', tie=None, lapels=False, expr='angry')
    o = plank_room(False) + portrait(X(.5) - 150, Y(.42) - 180, 300, 360, inner) + caps(X(.5), Y(.86), 'WIFE NO. 1', 34, '#FFFFFF')
    o += slam_stamp(sh, X(.5), Y(.64), 'DIVORCED', wt(sh, 'divorce'), size=60)
    o += popin(price_box(X(.5), Y(.14), 'GREAT CRUELTY', fill=RED, size=40), wt(sh, 'cruelty'), (X(.5), Y(.14)))
    return S(sh, o)
