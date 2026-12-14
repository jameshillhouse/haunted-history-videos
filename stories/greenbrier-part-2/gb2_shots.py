"""Chapter Short: Greenbrier Ghost, part 2 (cut from Chapter 2 of the long video). Reuses the long video's cast and sets.
No body or injury is ever shown: doorways, objects and faces only. Sheet story framed as 'the story goes'."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost'))
from greenbrier_shots import *   # ZONA, SHUE, MARY, ANDY, KNAPP, gzona, mountains, farmhouse, plank_room, candle, tub, folded_sheet, notebook, ...


def lab(sh, x, y, t, to, t0): return G(label(sh, x, y, t, to, t0), appear(max(0.01, t0)))


def snow(n=60): return ''.join(f'<circle cx="{(i * 97) % int(W())}" cy="{(i * 53) % int(H())}" r="3" fill="#FFFFFF" opacity=".8"/>' for i in range(n))


@b
def _g01(sh):
    st, en, d = span(sh)
    t = wt(sh, 'Her')
    o = fill_bg('#3A3448') + G(notebook(X(.5), Y(.32), 'Everlasting\nfaint.', 520, 300), pop(.1), (X(.5), Y(.32)))
    o += G(g(X(.5), Y(.64), 3.0, folded_sheet(0, 0, 1)), pop(t), (X(.5), Y(.6)))
    o += G(g(X(.5), Y(.64), 3.0, folded_sheet(0, 0, 1, '#C25050')), [[0, {'o': 0}], [t + .8, {'o': 0}], [t + 2.0, {'o': 1}, 'io']])
    fx('paper', sh, .1, .5); fx('boom', sh, t + .8, .4)
    return S(sh, o, 'push', 1.07)


@b
def _g02(sh): return t_place(sh, mountains(snow=True) + farmhouse(X(.5), FY, .95, snow=True) + snow(), 'Greenbrier County, 1897.')


@b
def _g03(sh):
    o = forge() + person(X(.3), FYC, P * .95, expr='happy', look=5, **ZONA) + person(X(.68), FYC, P, expr='neutral', look=-5, flip=True, **SHUE)
    o += lab(sh, X(.26), Y(.13), 'Zona', (X(.3), FYC - 290 * P * .95), wt(sh, 'Zona'))
    o += lab(sh, X(.72), Y(.22), 'Erasmus Shue', (X(.68), FYC - 300 * P), wt(sh, 'Erasmus'))
    return S(sh, o, 'push', 1.05)


@b
def _g04(sh):
    o = mountains(snow=True) + farmhouse(X(.78), FY - 40, .6, snow=True) + person(X(.3), FYC, P, expr='neutral', arms='point_r', **SHUE)
    o += person(X(.66), FYC + 20, P * .72, expr='happy', flip=True, look=-5, **ANDY)
    o += lab(sh, X(.62), Y(.16), 'Andy Jones', (X(.66), FYC + 20 - 290 * P * .72), wt(sh, 'Andy'))
    return S(sh, o + snow(30), 'pan')


@b
def _g05(sh):
    o = mountains(snow=True) + farmhouse(X(.55), FY, 1.15, snow=True, smoke=False) + f'<rect x="{X(.55) - 30}" y="{FY - 126}" width="60" height="126" fill="#141218"/>'
    o += person(X(.24), FYC + 40, P * .9, expr='shocked', look=5, **ANDY)
    fx('boom', sh, .2, .35)
    return S(sh, o, cam=push(span(sh)[2], 1.12), o=(X(.45), FY - 150))


@b
def _g06(sh):
    bag = '<path d="M44 -84 h50 v36 h-50 Z" fill="#2B2B2E" stroke="#161616" stroke-width="3"/><path d="M58 -84 q11 -14 22 0" fill="none" stroke="#161616" stroke-width="3"/>'
    o = mountains(snow=True) + farmhouse(X(.74), FY - 30, .7, snow=True) + person(X(.36), FYC, P, expr='worried', arms='hold', **dict(KNAPP, extras=bag))
    o += lab(sh, X(.36), Y(.12), 'Dr. Knapp', (X(.36), FYC - 300 * P), wt(sh, 'Dr'))
    o += boxpop(sh, X(.7), Y(.25), '1 HOUR LATER', 'hour', size=36)
    o += boxpop(sh, X(.7), Y(.35), 'HIGH COLLAR + VEIL', 'collar', fill=RED, size=30)
    return S(sh, o + snow(30), 'push')


@b
def _g07(sh):
    t = wt(sh, 'everlasting')
    o = fill_bg('#4A3324') + popin(notebook(X(.5), Y(.45), 'Everlasting\nfaint.', 560, 360), max(0, t - .2), (X(.5), Y(.45)))
    fx('paper', sh, t, .6)
    return S(sh, o, 'push', 1.08)


@b
def _g08(sh):
    hz = Y(.72)
    o = plank_room(True, hz) + candle(X(.16), hz - 30, 1.1) + f'<ellipse cx="{X(.66)}" cy="{hz - 40}" rx="130" ry="40" fill="#F5F1E6" stroke="{INK}" stroke-width="3"/>'
    o += person(X(.5), FYC, P * 1.05, expr='worried', arms='point_r', look=5, **SHUE_SUIT) + crowd(X(.8), W() + 80, FY + 40, 1, .7, seed=3)
    return S(sh, o, 'push', 1.06)


@b
def _g09(sh):
    t2 = wt(sh, 'clothing')
    o = fill_bg('#3A3448') + f'<ellipse cx="{X(.5)}" cy="{Y(.5)}" rx="{X(.42)}" ry="120" fill="#F5F1E6" stroke="{INK}" stroke-width="4"/>'
    o += popin(folded_sheet(X(.26), Y(.52), 1.3), wt(sh, 'folded'), (X(.26), Y(.5)))
    o += popin(g(X(.74), Y(.52), 1.2, f'<path d="M-60 0 Q-70 -40 -40 -44 H40 Q70 -40 60 0 Z" fill="#6E4C36" stroke="{INK}" stroke-width="3"/>'), t2, (X(.74), Y(.5)))
    fx('paper', sh, wt(sh, 'folded'), .5)
    return S(sh, o + overlay_dark(.15) + candle(X(.5), Y(.8), 1.1), 'push', 1.08)


@b
def _g10(sh):
    hz = Y(.72)
    o = plank_room(True, hz) + candle(X(.16), hz - 30, 1.1) + person(X(.5), FYC, P * 1.1, expr='happy', arms='present', **SHUE_SUIT)
    return S(sh, o + gbub(sh, X(.5), Y(.17), "basically:\nShe'll rest\neasier.", (X(.5), Y(.36))), 'push')


@b
def _g11(sh):
    o = hill_cemetery() + person(X(.3), FYC, P, expr='smug', arms='present', **SHUE_SUIT) + person(X(.72), FYC, P, expr='sad', arms='hold', flip=True, **MARY)
    o += folded_sheet(X(.5), FYC - 130, .8)
    o += lab(sh, X(.72), Y(.14), 'Mary Jane', (X(.72), FYC - 300 * P), wt(sh, 'mother'))
    return S(sh, o + gbub(sh, X(.36), Y(.26), 'Mother,\nyou keep it.', (X(.3), Y(.4)), t0=wt(sh, 'sheet')), 'push')


@b
def _g12(sh):
    st, en, d = span(sh)
    t = wt(sh, 'water')
    hz = Y(.72)
    o = plank_room(True, hz) + person(X(.24), FYC, P, expr='worried', arms='point_r', look=5, **MARY)
    o += tub(X(.64), hz + 30, 1.6) + G(tub(X(.64), hz + 30, 1.6, '#B03A3A'), [[0, {'o': 0}], [t, {'o': 0}], [t + 1.0, {'o': 1}, 'io']])
    fx('boom', sh, t + .3, .45)
    return S(sh, o, cam=push(d, 1.12), o=(X(.6), Y(.6)))


@b
def _g13(sh):
    hz = Y(.72)
    sheet_ = lambda x, k: g(x, Y(.42), k, f'<rect x="-70" y="-90" width="140" height="120" fill="#E9B4AE" stroke="{INK}" stroke-width="3"/><path d="M-60 -60 Q0 -40 60 -66" stroke="#D08A82" stroke-width="5" fill="none"/>')
    o = plank_room(False, hz)
    pot = f'<path d="M{X(.2) - 70} {Y(.6)} H{X(.2) + 70} L{X(.2) + 56} {Y(.68)} H{X(.2) - 56} Z" fill="#3A3E45" stroke="{INK}" stroke-width="3"/>'
    o += popin(pot + sheet_(X(.2), 1.0) + caps(X(.2), Y(.72), 'BOILED', 42, '#FFFFFF', stroke=INK, sw=4), wt(sh, 'boiled'), (X(.2), Y(.5)))
    o += popin(f'<path d="M{X(.35)} {Y(.32)} H{X(.65)}" stroke="{INK}" stroke-width="3"/>' + sheet_(X(.5), 1.0) + caps(X(.5), Y(.58), 'AIRED', 42, '#FFFFFF', stroke=INK, sw=4), wt(sh, 'hung'), (X(.5), Y(.42)))
    o += popin(sheet_(X(.8), 1.0) + ''.join(f'<path d="M{X(.8) + dx} {Y(.34)} l8 8 m-8 0 l8 -8" stroke="#DDF2FF" stroke-width="3"/>' for dx in (-40, 0, 36)) + caps(X(.8), Y(.58), 'FROZEN', 42, '#FFFFFF', stroke=INK, sw=4), wt(sh, 'froze'), (X(.8), Y(.42)))
    o += boxpop(sh, X(.5), Y(.18), 'STILL REDDISH', 'reddish', fill=RED, size=44)
    return S(sh, o, 'push', 1.05)


@b
def _g15(sh):
    st, en, d = span(sh)
    o = mary_bedroom(True) + person(X(.36), FYC, P, expr='closed', arms='hold', **MARY)
    o += G(gzona(X(.7), FYC - 10, P * .9, 'sad', op=.55), [[0, {'o': 0}], [d * .6, {'o': 0}], [d, {'o': 1}, 'io']])
    return S(sh, o, 'push', 1.07)


@b
def _g16(sh):
    o = host_say(sh, expr='talk', arms='point_r')
    o += popin(sign(X(.5), Y(.13), 'FOLLOW FOR PART 3', size=46, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.13)))
    return S(sh, o)
