"""Chapter Short 'Nyack, part 5: Buyer Beware' (cut from Chapter 4). Reuses the long video's builders where they fit."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'stambovsky-v-ackley'))
import stambovsky_shots as L
from stambovsky_shots import *

B5 = {}
def b5(fn): B5[fn.__name__.split('_', 1)[1]] = fn; return fn


def stamp(x, y, t, col=RED, size=80, w=380):
    return (f'<g transform="rotate(-14 {x} {y})"><rect x="{x - w / 2}" y="{y - 55}" width="{w}" height="110" rx="8" fill="none" stroke="{col}" stroke-width="9"/>'
            + caps(x, y, t, size, col) + '</g>')


@b5
def _q01(sh):
    o = courtroom([LEHNER], ['sad']) + document(X(.5), Y(.66), 300, 200, 'COMPLAINT', 3, rot=-4)
    o += gbub(sh, X(.5), Y(.12), 'Sigh...', (X(.5), Y(.3)), .4)
    return S(sh, o, 'push', 1.1, o=(X(.5), Y(.4)))


@b5
def _q02(sh):
    t = .15
    o = courtroom([LEHNER], ['sad']) + document(X(.5), Y(.6), 420, 300, 'COMPLAINT', 5, rot=-4)
    o += G(stamp(X(.5), Y(.6), 'DISMISSED', size=64, w=400), slam(t, 2.0), (X(.5), Y(.6)))
    fx('thud', sh, t + .12, 1.0)
    return S(sh, o, cam=shake(t + .12, 10, .3))


@b5
def _q03(sh): return t_place(sh, house_scene(), 'Nyack, New York.')


@b5
def _q04(sh):
    t = wt(sh, '$650')
    o = house_scene() + person(X(.27), FY + 40, P * .95, expr='happy', look=4, extras=briefcase(), **JEFF)
    o += person(X(.74), FY + 40, P * .95, expr='grin', arms='present', flip=True, **HELEN)
    o += label(sh, X(.27), Y(.14), 'Jeffrey', (X(.27), FY + 40 - 250 * P * .95), .2)
    o += label(sh, X(.74), Y(.14), 'Helen', (X(.74), FY + 40 - 250 * P * .95), .5)
    o += popin(price_box(X(.5), Y(.3), '$650,000', fill=GREEN, size=56), t, (X(.5), Y(.3))); fx('ding', sh, t)
    return S(sh, o, 'push', 1.05)


@b5
def _q05(sh):
    st, en, d = span(sh)
    t = wt(sh, 'Helen')
    o = L.B['c2_11'](sh)
    # add the 'for years' beat: Helen's newspaper and magazine pop in up top
    extra = popin(newspaper(X(.3), Y(.2), 260, 200, 'GHOSTS OF NYACK', rot=-6, masthead='LOCAL PAPER'), t, (X(.3), Y(.2)))
    extra += popin(price_box(X(.72), Y(.16), 'FOR YEARS', fill='#5E6B78', size=40), t + .4, (X(.72), Y(.16)))
    fx('paper', sh, t, .7)
    return o.replace('</svg></div></div>', extra + '</svg></div></div>', 1)


@b5
def _q06(sh):
    st, en, d = span(sh)
    doc = document(0, 0, 150, 190, 'LAWSUIT', 3)
    j = G(person(X(.5), FY, P * 1.05, expr='determined', arms='hold', walk=(0, d), extras=f'<g transform="translate(40 -90) scale(.42)">{doc}</g>', **JEFF),
          [[0, {'tx': -X(.25)}], [d, {'tx': X(.12)}, 'l']])
    return S(sh, manhattan() + j, 'push', 1.05)


@b5
def _q12(sh):
    ln = line(sh)
    s = P * 1.5
    o = info_bg() + ghost(X(.5), FY + 120, s, 'soldier', 'smug', .85, arms='cross')
    o += say(X(.5), Y(.24), 'Also your\nproblem.', TS + 6, to=(X(.5), FY + 120 - 250 * s), kf=appear(ln['t0']))
    return S(sh, o, 'push', 1.08, o=(X(.5), Y(.4)))


@b5
def _q13(sh):
    t = wt(sh, 'dismissed')
    o = courtroom([LEHNER], ['sad']) + G(document(X(.5), Y(.62), 340, 240, 'COMPLAINT', 4, rot=-4, stamp='DISMISSED'), slam(t), (X(.5), Y(.62)))
    o += popin(price_box(X(.5), Y(.13), 'APRIL 1990', fill='#5E6B78', size=48), wt(sh, 'April'), (X(.5), Y(.13)))
    fx('thud', sh, t + .12, .9)
    return S(sh, o, 'push', 1.05)


@b5
def _q14(sh):
    t = wt(sh, 'remedy')
    o = courtroom([LEHNER], ['sad'])
    o += label(sh, X(.5), Y(.12), 'Justice Edward Lehner', (X(.5), Y(.3)), .3)
    o += popin(price_box(X(.5), Y(.6), 'NO REMEDY', fill=RED, size=56), t, (X(.5), Y(.6))); fx('pop', sh, t)
    return S(sh, o, 'push', 1.08, o=(X(.5), Y(.4)))


@b5
def _q17(sh):
    t, t2, t3 = wt(sh, '1991'), wt(sh, 'three'), wt(sh, 'haunted')
    o = fill_bg('#4A3324') + document(X(.5), Y(.48), 520, 660, 'DEED: 1 LAVETA PLACE', 10)
    o += popin(price_box(X(.3), Y(.13), '1991', fill='#5E6B78', size=50), t, (X(.3), Y(.13)))
    o += popin(price_box(X(.7), Y(.13), '3 TO 2', fill=GREEN, size=50), t2, (X(.7), Y(.13)))
    o += G(stamp(X(.5), Y(.5), 'HAUNTED'), slam(t3, 2.2), (X(.5), Y(.5)))
    fx('pop', sh, t); fx('pop', sh, t2); fx('thud', sh, t3 + .12, 1.0); fx('boom', sh, t3 + .12, .5)
    return S(sh, o, cam=shake(t3 + .12, 10, .3))


@b5
def _q18(sh):
    o = host_wall() + host(X(.5), H() * 1.15, 2.6, expr='grin', arms='up', talk=(line(sh)['t0'], line(sh)['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)


MAP = {'q07': 'c4_01', 'q08': 'c4_02', 'q09': 'c4_04', 'q10': 'c4_05', 'q11': 'c4_06', 'q15': 'c4_10'}


def build(sh, meta):
    if meta.get('kind') == 'card': return t_card(sh, wrap(ltext(sh), 16))
    sid = sh['id']
    return B5[sid](sh) if sid in B5 else L.B[MAP[sid]](sh)
