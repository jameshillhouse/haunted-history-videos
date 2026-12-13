"""Short: The Bell Witch (legend, Adams, Tennessee, 1817-1821). Everything supernatural is framed as legend. No likenesses."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from shotlib import *

JOHN = dict(skin='peach', suit=('#6E5A44', '#574634'), hair='bald', hair_col='white', beard='white', tie=None, lapels=False)          # white beard, brown homespun
BETSY = dict(skin='peach', suit=('#6F8FB8', '#57769C'), hair='long', hair_col='auburn', tie=None, lapels=False,
             extras='<path d="M-16 -151 Q0 -138 16 -151 L12 -142 Q0 -132 -12 -142 Z" fill="#FFFFFF" stroke="#161616" stroke-width="2"/>')
LUCY = dict(skin='peach', suit=('#6B4A6A', '#563B55'), hair='bun', hair_col='brown', tie=None, lapels=False)
BATTS = dict(skin='white', suit='grey', hair='bun', hair_col='grey', tie=None, lapels=False, glasses=True)
GENERAL = dict(skin='white', suit='navy', hair='side', hair_col='white', hat='top', hat_col='#2B2C30', tie=None,
               extras='<path d="M-30 -146 h20 M10 -146 h20" stroke="#D8A43A" stroke-width="6"/>')
EDITOR = dict(skin='white', suit='black', hair='side', hair_col='grey', moustache='grey', glasses=True, tie='#7C2F35')


def kate(x, y, s=1, op=.55):
    """The spirit: a formless glow with two eyes (never a person)."""
    return (f'<g transform="translate({x} {y}) scale({s})" opacity="{op}"><ellipse cx="0" cy="0" rx="120" ry="90" fill="#BFE6FF" opacity=".35"/>'
            f'<path d="M-70 20 Q-80 -60 0 -70 Q80 -60 70 20 Q50 0 30 24 Q10 0 -10 24 Q-30 0 -50 24 Z" fill="#EEF5F9" stroke="#9AB4C4" stroke-width="3"/>'
            f'<ellipse cx="-20" cy="-20" rx="7" ry="10" fill="#2A3A4A"/><ellipse cx="20" cy="-20" rx="7" ry="10" fill="#2A3A4A"/></g>')


def cabin(x, y, s=1, night=False):
    win = '#F2D98B' if night else '#7E95A6'
    logs = ''.join(f'<rect x="-170" y="{yy}" width="340" height="22" rx="10" fill="#8A6440" stroke="#161616" stroke-width="2.4"/>' for yy in range(-176, 0, 22))
    return g(x, y, s, logs + f'<path d="M-195 -176 L0 -290 L195 -176 Z" fill="#5A4636" stroke="#161616" stroke-width="{LW2}" stroke-linejoin="round"/>'
             f'<rect x="120" y="-300" width="40" height="140" fill="#9A938A" stroke="#161616" stroke-width="3"/>' + door(-28, -120, 56, 120, '#5A3A28')
             + ''.join(f'<rect x="{wx}" y="-140" width="50" height="50" fill="{win}" stroke="#161616" stroke-width="3"/>' for wx in (-130, 80)))


def farm(night=False):
    hz = Y(.64)
    o = [fill_bg(NIGHT_SKY if night else '#A9D3EA')]
    if night: o += [stars(), moon(X(.8), Y(.12), 34)]
    o.append(f'<path d="M-200 {hz - 60} Q{X(.3)} {hz - 130} {X(.6)} {hz - 70} T{W() + 200} {hz - 80} V{hz} H-200 Z" fill="{"#2A3550" if night else "#8FAE8C"}" stroke="#161616" stroke-width="3"/>')
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#2C3A3A" if night else "#9DB35E"}"/><path d="M-200 {hz} H{W() + 200}" stroke="#161616" stroke-width="3"/>')
    o.append(''.join(f'<path d="M{x} {hz + 20 + (x % 3) * 30} q10 -40 20 0" stroke="{"#3A4A3A" if night else "#6E8A3A"}" stroke-width="4" fill="none"/>' for x in range(-20, int(W()) + 20, 50)))
    return ''.join(o)


def cabin_room(night=True):
    hz = Y(.72)
    o = [fill_bg('#5A4636' if not night else '#33283A'), ''.join(f'<path d="M-200 {yy} H{W() + 200}" stroke="{"#46372A" if not night else "#271E2C"}" stroke-width="5"/>' for yy in range(20, int(hz), 34))]
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD_D}"/><path d="M-200 {hz} H{W() + 200}" stroke="#161616" stroke-width="{LW2}"/>')
    o.append(f'<rect x="{X(.06)}" y="{Y(.3)}" width="180" height="160" fill="{NIGHT_SKY if night else "#A9D3EA"}" stroke="#161616" stroke-width="{LW2}"/><path d="M{X(.06) + 90} {Y(.3)} v160 M{X(.06)} {Y(.3) + 80} h180" stroke="{WOOD}" stroke-width="8"/>')
    if night: o.append(overlay_dark(.25))
    return ''.join(o)


def quilt_bed(cx, y, w=420, who=None, expr='closed'):
    return g(cx, y, 1.5, _qbed(0, 0, 300, who, expr))


def _qbed(cx, y, w=420, who=None, expr='closed'):
    o = bed(cx, y, w, '#8A4A4A')
    if who: o += f'<g transform="translate({cx - w / 2 + 152} {y - 98}) rotate(-90)">{person(0, 0, .55, expr=expr, **who)}</g>' + \
                 f'<path d="M{cx - w / 2 + 90} {y - 116} Q{cx} {y - 146} {cx + w / 2} {y - 108} V{y - 42} H{cx - w / 2 + 90} Z" fill="#8A4A4A" stroke="#161616" stroke-width="{LW2}"/>'
    return o


def book(x, y, s=1, title='1894', open_=False):
    if open_:
        return g(x, y, s, '<path d="M0 0 L-140 -20 V-200 L0 -180 Z" fill="#F4EFE2" stroke="#161616" stroke-width="4"/><path d="M0 0 L140 -20 V-200 L0 -180 Z" fill="#F4EFE2" stroke="#161616" stroke-width="4"/>'
                      + ''.join(f'<path d="M{-120} {-160 + k * 24} L-20 {-146 + k * 24} M20 {-146 + k * 24} L120 {-160 + k * 24}" stroke="#999" stroke-width="3"/>' for k in range(6)))
    return g(x, y, s, f'<rect x="-110" y="-150" width="220" height="150" rx="6" fill="#7C2F35" stroke="#161616" stroke-width="4"/>' + caps(0, -75, title, 40, '#F2EBD0'))


@b
def _w01(sh):
    st, en, d = span(sh)
    o = fill_bg('#3A2A24') + book(X(.5), Y(.62), 1.6, open_=True) + G(kate(X(.5), Y(.4), .9, .7), [[0, {'ty': 80, 'o': 0}], [.6, {'o': 1}], [d, {'ty': -40}, 'o']])
    o += popin(sign(X(.5), Y(.14), 'DECADES LATER', size=44, fill='#F2EBD0'), wt(sh, 'decades'), (X(.5), Y(.14)))
    fx('whoosh', sh, .3, .5)
    return S(sh, o, 'push', 1.06)


@b
def _w02(sh): return t_place(sh, farm() + cabin(X(.5), Y(.64) + 10, .95), 'Adams, Tennessee, 1817.')


@b
def _w03(sh):
    st, en, d = span(sh)
    t = wt(sh, 'fired')
    dog = G(g(X(.75), Y(.6), 1.1, '<path d="M-60 0 Q-70 -50 -20 -50 H40 L60 -80 L70 -40 Q60 0 40 0 Z" fill="#2A2A30" stroke="#161616" stroke-width="3"/><circle cx="50" cy="-58" r="5" fill="#F7E07A"/>'),
            [[0, {'o': 1}], [t + .2, {'o': 1}], [t + .6, {'o': 0}]])
    rifle = '<path d="M30 -140 L120 -170" stroke="#5A3A28" stroke-width="9" stroke-linecap="round"/>'
    o = farm() + person(X(.3), Y(.72), P, expr='determined', arms='point_r', **dict(JOHN, extras=rifle)) + dog
    o += label(sh, X(.3), Y(.14), 'John Bell', (X(.3), Y(.72) - 300 * P), .2)
    fx('thud', sh, t, .8)
    return S(sh, o, 'push', 1.05)


@b
def _w04(sh):
    o = farm(night=True) + cabin(X(.5), Y(.64) + 10, 1.1, night=True)
    for i, (w_, x, y) in enumerate((('knocking', .25, .26), ('doors', .72, .32), ('walls', .4, .42))):
        tt = wt(sh, w_); fx('thud', sh, tt, .6)
        o += popin(text(X(x), Y(y), 'KNOCK', 50, CAPS, '#FFFFFF', stroke='#161616', sw=5), tt, (X(x), Y(y)))
    return S(sh, o, cam=shake(wt(sh, 'doors'), 6, .25))


@b
def _w05(sh):
    o = cabin_room() + quilt_bed(X(.5), Y(.7), 440, BETSY, 'shocked')
    o += person(X(.82), Y(.74), P * .9, expr='shocked', look=-5, flip=True, **JOHN)
    return S(sh, o, 'push', 1.08)


@b
def _w06(sh):
    ln = line(sh)
    o = cabin_room() + quilt_bed(X(.5), Y(.74), 440, BETSY, 'shocked') + G(kate(X(.5), Y(.3), 1.0, .7), fade(0, .6))
    o += say(X(.5), Y(.12), wrap(ltext(sh), 18), TS, to=(X(.5), Y(.25)), kf=appear(ln['t0']))
    return S(sh, o, 'push', 1.05)


@b
def _w07(sh):
    o = cabin_room() + quilt_bed(X(.5), Y(.72), 440, BETSY, 'worried')
    o += G(text(X(.7), Y(.36), 'SLAP!', 54, CAPS, '#FFFFFF', stroke='#161616', sw=5), pop(wt(sh, 'slapped')), (X(.7), Y(.36)))
    o += G(text(X(.4), Y(.42), 'PINCH!', 50, CAPS, '#FFFFFF', stroke='#161616', sw=5), pop(wt(sh, 'pinched')), (X(.4), Y(.42)))
    fx('pop', sh, wt(sh, 'slapped')); fx('pop', sh, wt(sh, 'pinched'))
    return S(sh, o + label(sh, X(.5), Y(.2), 'Betsy Bell', (X(.24), Y(.5)), .2), 'push')


@b
def _w08(sh):
    t = wt(sh, 'nothing')
    o = farm() + person(X(.5), Y(.74), P * 1.1, expr='surprised', arms='shrug', **BATTS)
    o += label(sh, X(.5), Y(.14), 'Kate Batts', (X(.5), Y(.74) - 300 * P), wt(sh, 'Kate'))
    o += popin(price_box(X(.5), Y(.28), 'LIKELY NOT HER', fill=GREEN, size=40), t, (X(.5), Y(.28))); fx('ding', sh, t)
    return S(sh, o)


@b
def _w09(sh):
    st, en, d = span(sh)
    wagon = g(X(.68), Y(.7), 1, f'<rect x="-110" y="-90" width="220" height="70" fill="{WOOD}" stroke="#161616" stroke-width="3"/><circle cx="-70" cy="-16" r="28" fill="#5A3A28" stroke="#161616" stroke-width="3"/><circle cx="70" cy="-16" r="28" fill="#5A3A28" stroke="#161616" stroke-width="3"/>')
    o = farm() + G(wagon + person(X(.34), Y(.74), P, expr='determined', arms='point_r', walk=(0, d), **GENERAL), [[0, {'tx': -X(.3)}], [d, {'tx': X(.05)}, 'l']])
    return S(sh, o + label(sh, X(.5), Y(.14), 'Andrew Jackson', (X(.36), Y(.42)), wt(sh, 'Andrew')), 'push')


@b
def _w10(sh):
    st, en, d = span(sh)
    run = ''.join(G(person(X(x), Y(.74), P * .85, skin='white', suit='navy', hair='none', hat='cap', hat_col='#2F3D5C', tie=None, lapels=False, expr='shocked', walk=(0, d)),
                    [[0, {'tx': 0}], [d, {'tx': -X(.9)}, 'l']]) for x in (.55, .78, 1.0))
    o = farm(night=True) + run + gbub(sh, X(.5), Y(.2), 'basically:\nNope!', (X(.6), Y(.42)))
    return S(sh, o)


@b
def _w11(sh):
    t = wt(sh, 'December')
    chair = g(X(.5), Y(.72), 1.6, f'<path d="M-50 0 Q0 20 50 0" stroke="{WOOD_D}" stroke-width="8" fill="none"/><rect x="-40" y="-70" width="80" height="14" fill="{WOOD}" stroke="#161616" stroke-width="3"/><rect x="-40" y="-170" width="12" height="100" fill="{WOOD}" stroke="#161616" stroke-width="3"/><rect x="28" y="-170" width="12" height="100" fill="{WOOD}" stroke="#161616" stroke-width="3"/><path d="M-36 -70 V0 M36 -70 V0" stroke="{WOOD}" stroke-width="8"/>')
    o = cabin_room() + G(chair, wiggle(0, span(sh)[2], 4, 1.2), (X(.5), Y(.72)))
    o += popin(price_box(X(.5), Y(.18), 'DEC. 20, 1820', fill='#5E6B78', size=48), t, (X(.5), Y(.18))); fx('ding', sh, t, .4)
    return S(sh, o, 'push', 1.06)


@b
def _w12(sh):
    st, en, d = span(sh)
    o = farm(night=True) + cabin(X(.5), Y(.64) + 10, 1.1, night=True) + G(kate(X(.55), Y(.5), .6, .7), [[0, {'tx': 0, 'ty': 0}], [d, {'tx': 200, 'ty': -400, 'o': 0}, 'i']])
    o += popin(price_box(X(.5), Y(.16), '1821', fill='#5E6B78', size=44), wt(sh, '1821'), (X(.5), Y(.16)))
    o += popin(price_box(X(.5), Y(.28), 'BACK IN 7 YEARS', fill=RED, size=40), wt(sh, 'seven'), (X(.5), Y(.28)))
    return S(sh, o)


@b
def _w13(sh):
    hz = Y(.72)
    shelves = ''.join(f'<rect x="{X(.1)}" y="{y}" width="{X(.8)}" height="14" fill="{WOOD}" stroke="#161616" stroke-width="3"/>' for y in (Y(.3), Y(.45), Y(.6)))
    o = room('#D8D2C4', WOOD, hz) + f'<rect x="{X(.1)}" y="{Y(.16)}" width="{X(.8)}" height="{Y(.48)}" fill="#B9A88A" stroke="#161616" stroke-width="{LW2}"/>' + shelves
    o += popin(sign(X(.5), Y(.1), 'RECORDS FROM THE TIME: NONE', size=36, fill='#F2EBD0', col=RED), wt(sh, 'records'), (X(.5), Y(.1)))
    return S(sh, o, 'push', 1.06)


@b
def _w14(sh):
    t = wt(sh, '1894')
    o = room('#C9B79A', WOOD, Y(.72)) + person(X(.5), Y(.76), P, expr='smug', arms='hold', **EDITOR) + desk(X(.5), Y(.6), 520, 300)
    o += popin(book(X(.5), Y(.36), 1.2, '1894'), t, (X(.5), Y(.3))); fx('ding', sh, t, .5)
    return S(sh, o, 'push')


@b
def _w15(sh):
    st, en, d = span(sh)
    o = fill_bg('#3A2A24') + G(book(X(.5), Y(.66), 1.6, '1894'), slam(.2, 1.4), (X(.5), Y(.6)))
    o += ''.join(G(f'<circle cx="{X(.5) + dx}" cy="{Y(.66)}" r="{r}" fill="#C9B79A" opacity=".6"/>', [[0, {'o': 0}], [.3, {'o': 1}], [d, {'ty': -120, 'o': 0}]]) for dx, r in ((-160, 18), (-60, 24), (60, 20), (170, 16)))
    fx('thud', sh, .32, .6)
    return S(sh, o + gbub(sh, X(.5), Y(.24), 'basically:\nNo one left\nto ask.', None, size=44), 'push')


@b
def _w16(sh):
    hz = Y(.64)
    o = farm(night=True) + f'<path d="M{X(.15)} {hz + 60} Q{X(.15)} {Y(.36)} {X(.5)} {Y(.34)} Q{X(.85)} {Y(.36)} {X(.85)} {hz + 60} Z" fill="#6E6A66" stroke="#161616" stroke-width="{LW2}"/>'
    o += f'<path d="M{X(.3)} {hz + 60} Q{X(.3)} {Y(.44)} {X(.5)} {Y(.43)} Q{X(.7)} {Y(.44)} {X(.7)} {hz + 60} Z" fill="#121016" stroke="#161616" stroke-width="3"/>'
    o += sign(X(.5), Y(.28), 'BELL WITCH CAVE', size=32, fill='#F2EBD0') + crowd(X(.05), X(.95), Y(.78), 1, .9, seed=5)
    o += G(kate(X(.5), Y(.52), .4, .6), [[0, {'o': 0}], [wt(sh, 'Just'), {'o': 0}], [wt(sh, 'Just') + .5, {'o': 1}]])
    return S(sh, o, 'push', 1.06)


@b
def _w17(sh):
    o = host_wall() + host(X(.5), H() * 1.15, 2.6, expr='grin', arms='up', talk=(line(sh)['t0'], line(sh)['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)
