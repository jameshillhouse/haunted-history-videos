"""Short: Alcatraz (legend, San Francisco Bay, 1934-1963). Hauntings framed as claims and legend. Capone is generic cast with a label."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from shotlib import *

STRIPES = '<path d="M-44 -132 H44 M-45 -112 H45 M-44 -92 H44 M-40 -72 H40" stroke="#2B2C30" stroke-width="7"/>'
CAPONE = dict(skin='peach', suit=('#E8E4DA', '#CFCABE'), hair='side', hair_col='black', tie=None, lapels=False, extras=STRIPES + '<path d="M-20 -206 l12 6" stroke="#9C5866" stroke-width="3"/>')
WARDEN = dict(skin='white', suit='navy', hair='side', hair_col='white', glasses=True, tie='#2B2C30')
RANGER = dict(skin='white', suit='olive', hair='none', hat='fedora', hat_col='#8A6A4A', tie=None, lapels=False)
VISITOR = dict(skin='white', suit='orange', hair='curly', hair_col='brown', tie=None, lapels=False)
SKEP1 = dict(skin='white', suit='hoodie', hair='buzz', hair_col='dark', glasses=True, tie=None, lapels=False)
SKEP2 = dict(skin='white', suit='teal', hair='long', hair_col='blonde', tie=None, lapels=False)
BAY = '#3E6A8E'


def boxpop(sh, x, y, t, word=None, tt=None, fill='#5E6B78', size=44):
    tt = tt if tt is not None else (wt(sh, word) if word else .3)
    fx('pop', sh, tt, .5)
    return popin(price_box(x, y, t, fill=fill, size=size), tt, (x, y))


def lab(sh, x, y, t, to, t0): return G(label(sh, x, y, t, to, t0), appear(max(.01, t0)))


def island(night=True, dusk=False, fog=False):
    sky_ = NIGHT_SKY if night else ('#E7A97E' if dusk else '#A9C6D6')
    hz = Y(.56)
    o = [fill_bg(sky_)]
    if night: o += [stars(), moon(X(.8), Y(.12), 34)]
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#1F3550" if night else BAY}"/>')
    o.append(''.join(f'<path d="M{x} {hz + 30 + (x * 7) % 200} q20 -6 40 0" stroke="#FFFFFF" stroke-width="2.4" fill="none" opacity=".35"/>' for x in range(-40, int(W()) + 40, 70)))
    rock = f'<path d="M{X(.02)} {hz + 40} L{X(.12)} {hz - 60} L{X(.35)} {hz - 110} L{X(.7)} {hz - 120} L{X(.9)} {hz - 70} L{X(.98)} {hz + 40} Z" fill="#7C6E5E" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>'
    o.append(rock)
    win = '#F2D98B' if night else '#7E95A6'
    o.append(f'<rect x="{X(.22)}" y="{hz - 230}" width="{X(.56)}" height="130" fill="#D8D2C4" stroke="{INK}" stroke-width="{LW2}"/>'
             + ''.join(f'<rect x="{X(.25) + i * 34}" y="{hz - 200}" width="18" height="26" fill="{win if i % 3 else "#3A3E45"}" stroke="{INK}" stroke-width="2"/><rect x="{X(.25) + i * 34}" y="{hz - 160}" width="18" height="26" fill="{"#3A3E45" if i % 2 else win}" stroke="{INK}" stroke-width="2"/>' for i in range(11)))
    o.append(f'<rect x="{X(.8)}" y="{hz - 300}" width="30" height="190" fill="#E9E4D6" stroke="{INK}" stroke-width="3"/><path d="M{X(.8) - 8} {hz - 300} H{X(.8) + 38} L{X(.8) + 15} {hz - 330} Z" fill="#5E6670" stroke="{INK}" stroke-width="3"/>')
    if night: o.append(f'<path d="M{X(.815)} {hz - 290} L{X(.3)} {hz - 420} L{X(.3)} {hz - 360} Z" fill="#F7E7A0" opacity=".18"/>')
    if fog: o.append(''.join(G(f'<ellipse cx="{X(x)}" cy="{hz + dy}" rx="260" ry="50" fill="#E6ECEF" opacity=".55"/>', [[0, {'tx': -60}], [8, {'tx': 80}, 'l']]) for x, dy in ((.2, -40), (.7, 10), (.4, 60))))
    return ''.join(o)


def cellblock(night=True, n=5, label_=None):
    hz = Y(.74)
    o = [fill_bg('#55606A' if not night else '#2C343C'), f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#8C9196"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>']
    for tier in range(3):
        y0 = Y(.16) + tier * Y(.19)
        o.append(f'<rect x="-20" y="{y0 + Y(.17)}" width="{W() + 40}" height="12" fill="#9AA0A6" stroke="{INK}" stroke-width="2.4"/>')
        for i in range(n):
            x0 = X(.04) + i * X(.96) / n
            o.append(f'<rect x="{x0}" y="{y0}" width="{X(.96) / n - 12}" height="{Y(.17)}" fill="#1E2328" stroke="{INK}" stroke-width="3"/>'
                     + ''.join(f'<path d="M{x0 + k} {y0} V{y0 + Y(.17)}" stroke="#AEB4BA" stroke-width="5"/>' for k in range(10, int(X(.96) / n - 12), 18)))
    if night: o.append(overlay_dark(.2))
    return ''.join(o)


def cell_door(x, y, s=1, open_=0, lbl='14-D'):
    bars = ''.join(f'<path d="M{k} -300 V0" stroke="#AEB4BA" stroke-width="10"/>' for k in range(-80, 90, 32))
    return g(x, y, s, f'<rect x="-110" y="-320" width="220" height="320" fill="#0E1114" stroke="{INK}" stroke-width="4"/>'
             + f'<g transform="translate({-200 * open_} 0)">{bars}<path d="M-96 -300 H96 M-96 -150 H96" stroke="#AEB4BA" stroke-width="10"/></g>'
             + f'<rect x="-60" y="-372" width="120" height="44" fill="#E9E4D6" stroke="{INK}" stroke-width="3"/>' + caps(0, -350, lbl, 34))


def shower_room(empty=True):
    hz = Y(.74)
    o = [fill_bg('#BFC9CC'), ''.join(f'<path d="M{x} -200 V{hz}" stroke="#A9B3B6" stroke-width="2"/>' for x in range(0, int(W()) + 60, 40)),
         ''.join(f'<path d="M-200 {y} H{W() + 200}" stroke="#A9B3B6" stroke-width="2"/>' for y in range(0, int(hz), 40)),
         f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#8C9599"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>']
    for x in (.2, .5, .8):
        o.append(f'<path d="M{X(x)} {Y(.12)} V{Y(.2)} H{X(x) + 40}" stroke="#7E868A" stroke-width="8" fill="none"/><ellipse cx="{X(x) + 46}" cy="{Y(.21)}" rx="20" ry="8" fill="#7E868A" stroke="{INK}" stroke-width="2"/>')
    return ''.join(o)


def banjo(x, y, s=1, rot=-30):
    return g(x, y, s, f'<rect x="-6" y="-170" width="12" height="130" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/><circle cx="0" cy="0" r="44" fill="#F1ECE0" stroke="{INK}" stroke-width="4"/>'
                      f'<circle cx="0" cy="0" r="50" fill="none" stroke="#B9BEC4" stroke-width="5"/><path d="M-3 -168 V30 M3 -168 V30" stroke="#888" stroke-width="1"/>', rot=rot)


def note(x, y, s=1): return g(x, y, s, f'<path d="M0 0 V-50 L30 -58 V-8" stroke="{INK}" stroke-width="5" fill="none"/><ellipse cx="-8" cy="0" rx="12" ry="9" fill="{INK}"/><ellipse cx="22" cy="-8" rx="12" ry="9" fill="{INK}"/>')


@b
def _a01(sh):
    st, en, d = span(sh)
    o = island(night=True) + boxpop(sh, X(.5), Y(.14), 'CLOSED 1963', '1963', size=46)
    o += G(text(X(.3), Y(.3), 'CLANG!', 52, CAPS, '#FFFFFF', stroke=INK, sw=5), pop(wt(sh, 'noise')), (X(.3), Y(.3)))
    fx('thud', sh, wt(sh, 'noise'), .8)
    return S(sh, o, 'push', 1.08)


@b
def _a02(sh): return t_place(sh, island(night=False), 'San Francisco Bay, 1934.')


@b
def _a03(sh):
    o = cellblock(False) + boxpop(sh, X(.5), Y(.08), 'FEDERAL PENITENTIARY', 'federal', fill='#2F3D5C', size=34) + boxpop(sh, X(.5), Y(.62), '336 CELLS', '336', fill=RED, size=56)
    return S(sh, o, 'pan')


@b
def _a04(sh):
    t = wt(sh, '1,600')
    o = cellblock(False) + overlay_dark(.3) + person(X(.5), FY, P * 1.1, expr='smug', arms='cross', **CAPONE)
    o += boxpop(sh, X(.5), Y(.12), '29 YEARS', '29', size=40)
    o += G(price_box(X(.5), Y(.24), 'FEWER THAN 1,600 MEN', fill=RED, size=40), pop(t), (X(.5), Y(.24)))
    o += lab(sh, X(.78), Y(.34), 'Al Capone', (X(.58), FY - 300 * P * 1.1), wt(sh, 'Capone'))
    return S(sh, o, 'push')


@b
def _a05(sh):
    o = shower_room() + person(X(.42), FY, P * 1.1, expr='happy', arms='hold', **CAPONE) + banjo(X(.44), FY - 150, 1.2)
    o += ''.join(G(note(X(x), Y(y), .9), pop(.2 + i * .3)) for i, (x, y) in enumerate(((.7, .42), (.78, .3), (.66, .22))))
    return S(sh, o + gbub(sh, X(.5), Y(.12), 'basically:\nAny requests?', (X(.45), Y(.36)), size=42), 'push')


@b
def _a06(sh):
    st, en, d = span(sh)
    o = fill_bg('#2C343C') + f'<rect x="-200" y="{Y(.74)}" width="{W() + 400}" height="{H()}" fill="#5E6468"/>' + cell_door(X(.5), Y(.74), 1.5)
    return S(sh, o, cam=push(d, 1.2), o=(X(.5), Y(.45)))


@b
def _a07(sh):
    st, en, d = span(sh)
    t = wt(sh, '20')
    therm = g(X(.8), Y(.5), 1.3, f'<rect x="-14" y="-160" width="28" height="160" rx="14" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/><circle cx="0" cy="10" r="24" fill="#5FA8E0" stroke="{INK}" stroke-width="3"/>')
    merc = G(f'<rect x="{X(.8) - 8}" y="{Y(.5) - 180}" width="16" height="180" fill="#5FA8E0"/>', [[0, {'sy': 1}], [t, {'sy': 1}], [t + .8, {'sy': .3}, 'o']], (X(.8), Y(.5)))
    o = fill_bg('#2C343C') + f'<rect x="-200" y="{Y(.74)}" width="{W() + 400}" height="{H()}" fill="#5E6468"/>' + cell_door(X(.24), Y(.74), 1.0, .6)
    o += G(person(X(.56), FY, P, expr='worried', arms='cross', **VISITOR), wiggle(0, d, 2, .12, 'tx'), (X(.56), FY)) + therm + merc
    o += boxpop(sh, X(.5), Y(.14), 'ALMOST 20 DEGREES COLDER', tt=t, fill='#3E6FA8', size=38)
    return S(sh, o, 'push')


@b
def _a08(sh):
    t = wt(sh, 'sobbing')
    o = cellblock(True) + person(X(.38), FY, P * 1.1, expr='surprised', look=6, **WARDEN)
    o += ''.join(G(f'<path d="M{X(.7) + k * 26} {Y(.46) - k * 6} q20 {30 + k * 10} 0 {60 + k * 20}" stroke="#BFE6FF" stroke-width="5" fill="none"/>', pop(t + k * .15)) for k in range(3))
    o += lab(sh, X(.38), Y(.12), 'Warden Johnston', (X(.38), FY - 300 * P * 1.1), wt(sh, 'Warden'))
    o += G(gbub(sh, X(.7), Y(.3), '*sob*', None, t0=t, size=40), [[0, {'o': 1}]])
    return S(sh, o, 'push', 1.06)


@b
def _a09(sh):
    st, en, d = span(sh)
    o = cellblock(True, 4) + overlay_dark(.2)
    o += f'<path d="M{X(.3)} {FY - 200} L{X(.95)} {Y(.3)} L{X(.95)} {Y(.62)} Z" fill="#F7E7A0" opacity=".22"/>'
    o += person(X(.28), FY, P, expr='shocked', arms='point_r', **RANGER) + boxpop(sh, X(.5), Y(.08), '1992', '1992', size=40)
    for w_, x, y in (('footsteps', .7, .24), ('crashing', .5, .34), ('doors', .76, .46)):
        tt = wt(sh, w_); fx('thud', sh, tt, .6)
        o += popin(text(X(x), Y(y), {'footsteps': 'STEP STEP', 'crashing': 'CRASH!', 'doors': 'CLANG!'}[w_], 58, CAPS, '#FFFFFF', stroke=INK, sw=5), tt, (X(x), Y(y)))
    return S(sh, o, cam=shake(wt(sh, 'crashing'), 6, .25))


@b
def _a10(sh):
    st, en, d = span(sh)
    o = shower_room() + overlay_dark(.35)
    o += ''.join(G(note(X(x), Y(y), 1.0), [[0, {'o': 0, 'ty': 40}], [.3 + i * .4, {'o': 0, 'ty': 40}], [1 + i * .4, {'o': .9, 'ty': 0}], [d, {'ty': -80}]]) for i, (x, y) in enumerate(((.3, .5), (.55, .4), (.75, .5), (.45, .28))))
    return S(sh, o, 'push', 1.08)


@b
def _a11(sh):
    st, en, d = span(sh)
    hz = Y(.56)
    view = (fill_bg('#8FA8B8') + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{BAY}"/>'
            + f'<path d="M{X(.1)} {hz - 10} H{X(.9)}" stroke="#C0392F" stroke-width="10"/>'
            + ''.join(f'<rect x="{X(x) - 10}" y="{hz - 170}" width="20" height="170" fill="#C0392F" stroke="{INK}" stroke-width="3"/>' for x in (.3, .7))
            + f'<path d="M{X(.05)} {hz - 20} Q{X(.3)} {hz - 170} {X(.5)} {hz - 60} Q{X(.7)} {hz - 170} {X(.95)} {hz - 20}" stroke="#C0392F" stroke-width="5" fill="none"/>')
    wall = (f'<path d="M-200 -200 H{W() + 200} V{H() + 200} H-200 Z M{X(.12)} {Y(.2)} V{Y(.62)} H{X(.88)} V{Y(.2)} Z" fill="#8C9196" fill-rule="evenodd" stroke="{INK}" stroke-width="4"/>'
            + ''.join(f'<path d="M{X(x)} {Y(.2)} V{Y(.62)}" stroke="#4A4E56" stroke-width="10"/>' for x in (.3, .5, .7)))
    winds = ''.join(G(f'<path d="M{X(.2)} {Y(y)} q60 -20 120 0 t120 0" stroke="#FFFFFF" stroke-width="5" fill="none" opacity=".8"/>', [[0, {'tx': -200, 'o': 0}], [.3 + k * .3, {'o': 1}], [d, {'tx': 400, 'o': 0}, 'l']]) for k, y in enumerate((.32, .44, .54, .7)))
    o = view + wall + winds + boxpop(sh, X(.5), Y(.08), 'D BLOCK', 'D', fill='#2F3D5C', size=40)
    fx('whoosh', sh, .3, .5)
    return S(sh, o, 'push', 1.05)


@b
def _a12(sh):
    o = fill_bg('#2C343C') + f'<rect x="-200" y="{Y(.74)}" width="{W() + 400}" height="{H()}" fill="#5E6468"/>' + cell_door(X(.5), Y(.74), 1.5, .7)
    o += person(X(.34), FY, P * .95, expr='neutral', arms='shrug', look=5, **SKEP1) + person(X(.68), FY, P * .95, expr='smug', arms='cross', flip=True, look=-5, **SKEP2)
    return S(sh, o + gbub(sh, X(.5), Y(.14), 'basically:\nJust drafty.', (X(.66), Y(.4)), size=46), 'push')


@b
def _a13(sh):
    st, en, d = span(sh)
    return S(sh, island(night=False, dusk=True, fog=True) + overlay_dark(.15) + boxpop(sh, X(.5), Y(.12), 'EVIL ISLAND?', 'evil', fill=RED, size=46), 'pull')


@b
def _a14(sh):
    scarf = '<path d="M-44 -150 Q0 -130 44 -150 L46 -134 Q0 -112 -46 -134 Z M20 -140 L34 -90 L48 -94 L36 -140 Z" fill="#C0392F" stroke="#161616" stroke-width="3"/>'
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.3, 3.4, expr='talk', arms='down', talk=(ln['t0'], ln['t1']))
    o += f'<g transform="translate({X(.5)} {H() * 1.3}) scale(3.4)">{scarf}</g>'
    o += popin(sign(X(.5), Y(.13), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.13)))
    return S(sh, o)
