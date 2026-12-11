"""Chapter Short 'Nyack, part 4: Ghost, Published' (cut from Chapter 2). Reuses the long video's builders where they fit."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'stambovsky-v-ackley'))
import stambovsky_shots as L
from stambovsky_shots import *

B4 = {}
def b4(fn): B4[fn.__name__.split('_', 1)[1]] = fn; return fn


def mag(cx, cy, w=300, h=400, rot=0):
    """Generic magazine cover: date band, a little house drawing. No real masthead or article title."""
    return (f'<g transform="rotate({rot} {cx} {cy})"><rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="#F4EFE2" stroke="{INK}" stroke-width="{LW2}"/>'
            f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h * .16}" fill="#B23A3A" stroke="{INK}" stroke-width="{LW2}"/>'
            + caps(cx, cy - h / 2 + h * .08, 'MAY 1977', w * .11, '#FFFFFF')
            + caps(cx, cy - h * .2, 'TRUE STORIES', w * .085)
            + g(cx, cy + h * .36, .38, victorian(0, 0, 1, False)) + '</g>')


def megaphone(x, y, s=1):
    return g(x, y, s, f'<path d="M0 -14 L70 -44 L70 44 L0 14 Z" fill="{RED}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
                      f'<rect x="-22" y="-16" width="24" height="32" rx="4" fill="#3A3D44" stroke="{INK}" stroke-width="3"/>')


@b4
def _p02(sh):
    st, en, d = span(sh)
    t = wt(sh, 'whole')
    o = house_scene() + person(X(.5), FY + 60, P * 1.15, expr='grin', arms='point_r', **HELEN)
    o += G(megaphone(X(.5) + 110, FY + 60 - 150 * P * 1.15, 1.3), pop(.2), (X(.5) + 110, Y(.5)))
    for i in range(3):
        r = 60 + i * 50
        o += G(f'<path d="M{X(.5) + 230} {FY + 60 - 150 * P * 1.15 - r} q{r * .5} {r} 0 {r * 2}" fill="none" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round"/>',
               [[0, {'o': 0}], [t + i * .15, {'o': 0}], [t + i * .15 + .1, {'o': 1}, 'h']])
    o += popin(sign(X(.5), Y(.12), 'OUR HOUSE IS HAUNTED!', size=40, fill='#F2EEE4', col=RED), t, (X(.5), Y(.12)))
    fx('pop', sh, t)
    return S(sh, o, 'push', 1.05)


@b4
def _p03(sh): return t_place(sh, house_scene(), 'Nyack, New York.')


@b4
def _p04(sh):
    st, en, d = span(sh)
    cx, fy, s = X(.5), Y(.66), 1.9
    o = stage(cx, fy) + G(person(cx, fy, s, expr='happy', arms='hold', **HELEN), fade(0, .35)); fx('boom', sh, 0, .45)
    o += label(sh, cx, Y(.14), 'Helen Ackley', (cx + 40, fy - 196 * s - 60), .4)
    t = min(wt(sh, 'ghosts'), d * .45)
    o += G(ghost(X(.17), fy + 60, 1.0, 'soldier', 'grin', .85), fade(t, .4)) + G(ghost(X(.83), fy + 60, 1.0, 'lady', 'happy', .85, flip=True), fade(t + .15, .4))
    return S(sh, o, 'push', 1.06)


@b4
def _p05(sh):
    st, en, d = span(sh)
    t = wt(sh, 'Reader')
    tw_ = g(X(.66), FY - 20, 1.2, f'<rect x="-90" y="-40" width="180" height="50" rx="8" fill="#3E4656" stroke="{INK}" stroke-width="4"/><rect x="-60" y="-100" width="120" height="70" fill="#F7F5EE" stroke="{INK}" stroke-width="3"/>')
    o = ackley_hall() + person(X(.3), FY + 120, P * 1.1, expr='grin', look=4, arms='point_r', **HELEN) + desk(X(.66), FY - 20, 300, 400) + tw_
    for k in range(int(t / .18)): fx('click', sh, .1 + k * .18, .3)
    o += popin(mag(X(.62), Y(.27), 260, 340, -5), t, (X(.62), Y(.27))); fx('ding', sh, t)
    o += popin(price_box(X(.82), Y(.1), '1977', fill='#5E6B78', size=48), wt(sh, '1977'), (X(.82), Y(.1)))
    return S(sh, o, 'push', 1.05)


@b4
def _p06(sh):
    t = wt(sh, '1982')
    o = house_scene() + G(newspaper(X(.5), Y(.52), 520, 420, 'GHOSTS OF NYACK', 'by Helen Ackley', rot=-6, masthead='THE LOCAL PAPER'), slide(.15, 0, 300, .35), (X(.5), Y(.52)))
    o += popin(price_box(X(.5), Y(.18), '1982', fill='#5E6B78', size=56), t, (X(.5), Y(.18))); fx('paper', sh, .15, .8)
    return S(sh, o, 'push', 1.06)


@b4
def _p07(sh):
    ln = line(sh)
    o = ackley_hall(night=True) + ghost(X(.5), FY + 60, P * 1.25, 'soldier', 'grin', .8, arms='hold')
    o += newspaper(X(.5), FY + 60 - 104 * P * 1.25, 230, 170, 'GHOSTS OF NYACK', rot=-4, masthead='LOCAL PAPER')
    o += say(X(.5), Y(.16), 'Finally.\nSome good press.', TS + 4, to=(X(.5), FY + 60 - 250 * P * 1.25), kf=appear(ln['t0']))
    return S(sh, o, 'push', 1.08, o=(X(.5), Y(.4)))


@b4
def _p08(sh):
    t1, t2 = wt(sh, '1989'), wt(sh, 'five')
    flag = f'<path d="M{X(.2)} {FY - 280} V{FY - 60}" stroke="{INK}" stroke-width="5"/><path d="M{X(.2)} {FY - 280} L{X(.2) + 90} {FY - 255} L{X(.2)} {FY - 230} Z" fill="{RED}" stroke="{INK}" stroke-width="3"/>'
    o = house_scene() + crowd(X(.3), X(.98), FY + 70, 2, 1.1, seed=9) + person(X(.14), FY + 40, P, skin='white', suit='green', hair='side', hair_col='brown', expr='grin', arms='point_r') + flag
    o += popin(price_box(X(.3), Y(.12), '1989', fill='#5E6B78', size=50), t1, (X(.3), Y(.12))) + popin(price_box(X(.72), Y(.12), '5 HOMES', fill=GREEN, size=50), t2, (X(.72), Y(.12)))
    fx('pop', sh, t1); fx('pop', sh, t2); fx('crowd', sh, .1, .3)
    return S(sh, o, 'pan')


@b4
def _p13(sh):
    t1, t2 = wt(sh, '$650'), wt(sh, '$32')
    o = fill_bg('#4A3324') + document(X(.5), Y(.48), 520, 640, 'PURCHASE CONTRACT', 12, sig=True, rot=-2)
    o += popin(price_box(X(.5), Y(.2), '$650,000', fill=GREEN, size=60), t1, (X(.5), Y(.2)))
    o += popin(price_box(X(.5), Y(.64), '$32,500 DOWN', fill=RED, size=52), t2, (X(.5), Y(.64)))
    fx('ding', sh, t1); fx('coins', sh, t2)
    return S(sh, o, 'push', 1.05)


@b4
def _p15(sh):
    st, en, d = span(sh)
    t = wt(sh, 'haunted')
    o = fill_bg('#4A3324') + document(X(.5), Y(.46), 560, 700, 'DEED: 1 LAVETA PLACE', 10)
    o += popin(price_box(X(.5), Y(.13), '1991', fill='#5E6B78', size=52), wt(sh, '1991'), (X(.5), Y(.13)))
    o += label(sh, X(.5), Y(.66), 'appeals court', (X(.5), Y(.72)), .4) if False else ''
    o += G(f'<g transform="rotate(-14 {X(.5)} {Y(.5)})"><rect x="{X(.5) - 190}" y="{Y(.5) - 55}" width="380" height="110" rx="8" fill="none" stroke="{RED}" stroke-width="9"/>' + caps(X(.5), Y(.5), 'HAUNTED', 80, RED) + '</g>', slam(t, 2.2), (X(.5), Y(.5)))
    o += popin(sign(X(.5), Y(.68), 'AS A MATTER OF LAW', size=40, fill='#F2EEE4'), wt(sh, 'matter'), (X(.5), Y(.68)))
    fx('thud', sh, t + .12, 1.0); fx('boom', sh, t + .12, .5)
    return S(sh, o, cam=shake(t + .12, 10, .3))


@b4
def _p16(sh):
    o = house_scene() + person(X(.44), FY + 60, P * 1.1, expr='smug', arms='present', **HELEN)
    o += mag(X(.44) - 140, FY + 60 - 95 * P * 1.1, 120, 160, -8)
    o += G(ghost(X(.72), FY + 40, P, 'soldier', 'grin', .75, arms='wave', flip=True), fade(.3, .4))
    return S(sh, o, 'push', 1.06)


@b4
def _p17(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.15, 2.6, expr='grin', arms='up', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)


MAP = {'p01': 'c2_01', 'p09': 'c2_09', 'p10': 'c2_10', 'p11': 'c2_11', 'p12': 'c3_02'}


def build(sh, meta):
    k = meta.get('kind')
    if k == 'card': return t_card(sh, wrap(ltext(sh), 16))
    sid = sh['id']
    return B4[sid](sh) if sid in B4 else L.B[MAP[sid]](sh)
