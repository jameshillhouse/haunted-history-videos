"""Short: The Lemp Mansion (St. Louis). Real people are generic cast with name labels. Deaths: one line, no method, nothing depicted.
Haunting claims framed as staff/guest stories and legend."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from shotlib import *

ADAM = dict(skin='white', suit='brown', hair='bald', hair_col='grey', beard='grey', tie=None, extras='')
WILLIAM = dict(skin='peach', suit='black', hair='side', hair_col='brown', beard='brown', tie='#8A1F2A')      # full brown beard = his trait
WORKER = dict(skin='white', suit=('#6E5A44', '#58472F'), hair='none', hat='cap', hat_col='#3A3E45', tie=None, lapels=False)
WAITER = dict(skin='white', suit='black', hair='side', hair_col='dark', tie='#2B2C30', shirt='#FFFFFF')
GUEST1 = dict(skin='white', suit='teal', hair='long', hair_col='blonde', tie=None, lapels=False)
GUEST2 = dict(skin='white', suit='navy', hair='swoop', hair_col='brown', tie='#C0392F')
LAV = '#A98BC9'


def boxpop(sh, x, y, t, word=None, tt=None, fill='#5E6B78', size=44):
    tt = tt if tt is not None else (wt(sh, word) if word else .3)
    fx('pop', sh, tt, .5)
    return popin(price_box(x, y, t, fill=fill, size=size), tt, (x, y))


def lab(sh, x, y, t, to, t0): return G(label(sh, x, y, t, to, t0), appear(max(.01, t0)))
def host_up(sh, expr='talk', arms='point_r'):
    ln = line(sh)
    return host_wall() + host(X(.5), H() * 1.2, 3.4, expr=expr, arms=arms, talk=(ln['t0'], ln['t1']))


def mansion(x, y, s=1, night=False, lit=True):
    """Big three-storey red-brick Italianate house with a white cornice and tall arched windows. (x, y) = centre of the base."""
    win = '#F2D98B' if (night and lit) else ('#3A4867' if night else '#7E95A6')
    o = [f'<rect x="-230" y="-420" width="460" height="420" fill="#B5573E" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<rect x="-246" y="-446" width="492" height="30" fill="#F1ECE2" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<path d="M-230 -446 L0 -500 L230 -446 Z" fill="#5E3C29" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>']
    for row, wy in enumerate((-390, -260, -140)):
        for wx in (-180, -100, 60, 140):
            o.append(f'<path d="M{wx} {wy + 90} V{wy + 14} Q{wx + 20} {wy - 6} {wx + 40} {wy + 14} V{wy + 90} Z" fill="{win}" stroke="{INK}" stroke-width="3"/>'
                     f'<path d="M{wx - 6} {wy + 6} Q{wx + 20} {wy - 18} {wx + 46} {wy + 6}" fill="none" stroke="#F1ECE2" stroke-width="7"/>')
    o.append(f'<rect x="-60" y="-120" width="120" height="120" fill="#F1ECE2" stroke="{INK}" stroke-width="3"/>' + door(-34, -110, 68, 110, '#4E3121'))
    o.append(f'<rect x="-90" y="-136" width="180" height="20" fill="#F1ECE2" stroke="{INK}" stroke-width="3"/>')
    if night: o.append(f'<rect x="-230" y="-420" width="460" height="420" fill="#0E1630" opacity=".25"/>')
    return g(x, y, s, ''.join(o))


def street_night():
    return fill_bg('#1B2440') + stars(60, 3) + moon(X(.8), Y(.1), 36) + f'<rect x="-200" y="{FY}" width="{W() + 400}" height="{H()}" fill="#3A3E45"/><path d="M-200 {FY} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'


def street_day():
    return sky('#A9C6D6') + cloud(X(.2), Y(.1), .9) + f'<rect x="-200" y="{FY}" width="{W() + 400}" height="{H()}" fill="#B9AE9B"/><path d="M-200 {FY} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'


def barrel(x, y, s=1):
    return g(x, y, s, f'<path d="M-40 0 Q-52 -50 -40 -100 H40 Q52 -50 40 0 Z" fill="#8A5A36" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M-46 -24 H46 M-48 -76 H48" stroke="#3A3E45" stroke-width="6"/><ellipse cx="0" cy="-100" rx="40" ry="8" fill="#6B452E" stroke="{INK}" stroke-width="3"/>')


def cave(n=8):
    o = [fill_bg('#2E2622')]
    o.append(f'<path d="M-200 {Y(.2)} Q{X(.5)} {Y(.02)} {W() + 200} {Y(.2)} V-200 H-200 Z" fill="#4A3C33" stroke="{INK}" stroke-width="{LW2}"/>')
    o.append(f'<rect x="-200" y="{FY}" width="{W() + 400}" height="{H()}" fill="#5A4A3E"/><path d="M-200 {FY} H{W() + 200}" stroke="{INK}" stroke-width="3"/>')
    for i in range(n):
        o.append(barrel(X(.06) + i * X(.13), FY + 10, .9))
    for i in range(n - 1):
        o.append(barrel(X(.12) + i * X(.13), FY - 90, .8))
    return ''.join(o)


def brewery():
    o = [street_day()]
    for i, (x, h) in enumerate(((.02, .4), (.3, .5), (.62, .44))):
        o.append(f'<rect x="{X(x)}" y="{FY - Y(h)}" width="{X(.34)}" height="{Y(h)}" fill="#A9533A" stroke="{INK}" stroke-width="{LW2}"/>')
        o.append(''.join(f'<rect x="{X(x) + 20 + k * 52}" y="{FY - Y(h) + 30 + r * 70}" width="30" height="44" fill="#7E95A6" stroke="{INK}" stroke-width="2"/>' for k in range(4) for r in range(int(Y(h) / 70) - 1)))
    o.append(f'<rect x="{X(.44)}" y="{FY - Y(.66)}" width="44" height="{Y(.2)}" fill="#8A3E2C" stroke="{INK}" stroke-width="3"/>')
    o.append(G(f'<circle cx="{X(.44) + 22}" cy="{FY - Y(.7)}" r="26" fill="#E8E4DA" opacity=".8"/><circle cx="{X(.44) + 52}" cy="{FY - Y(.75)}" r="34" fill="#E8E4DA" opacity=".6"/>', [[0, {'ty': 0}], [6, {'ty': -60}, 'l']]))
    return ''.join(o)


def portrait_wall(n=3, dark=False):
    o = [room('#6A5470' if dark else '#D9C9A3', WOOD, Y(.74), wainscot=Y(.5))]
    return ''.join(o)


def face_portrait(x, y, who, w=170, h=210, ribbon=False):
    k = h / 250
    inner = g(x + w / 2, y + h * .42 + 196 * k, k, person(0, 0, 1, **who))
    o = portrait(x, y, w, h, inner)
    if ribbon: o += f'<path d="M{x + w - 40} {y} L{x + w} {y} L{x + w} {y + 40} Z" fill="#111" stroke="{INK}" stroke-width="2"/>'
    return o


def piano(x, y, s=1):
    keys = ''.join(f'<rect x="{-150 + k * 20}" y="-128" width="20" height="40" fill="#FFFFFF" stroke="{INK}" stroke-width="1.6"/>' for k in range(15))
    blk = ''.join(f'<rect x="{-136 + k * 20}" y="-128" width="12" height="24" fill="#161616"/>' for k in range(14) if k % 7 not in (2, 6))
    return g(x, y, s, f'<rect x="-170" y="-330" width="340" height="210" rx="10" fill="#2B2220" stroke="{INK}" stroke-width="{LW2}"/>' + keys + blk
             + f'<rect x="-170" y="-90" width="340" height="30" fill="#2B2220" stroke="{INK}" stroke-width="3"/><path d="M-150 -60 V0 M150 -60 V0" stroke="#2B2220" stroke-width="16"/>'
             + f'<rect x="-60" y="-300" width="120" height="70" fill="#F4EFE2" stroke="{INK}" stroke-width="2"/>')


def dining(night=True):
    o = room('#7A2E35', WOOD, Y(.74), wainscot=Y(.52)) + f'<rect x="{X(.1)}" y="{Y(.14)}" width="{X(.8)}" height="10" fill="{GOLD}"/>'
    o += window(X(.62), Y(.2), 200, 230, 'night' if night else 'city')
    return o


def table(x, y, w=420):
    return (f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="22" fill="#F7F4EC" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x - w / 2} {y + 22} L{x - w / 2 + 20} {y + 110} H{x + w / 2 - 20} L{x + w / 2} {y + 22} Z" fill="#F7F4EC" stroke="{INK}" stroke-width="3"/>'
            + candle(x, y, 1.0) + ''.join(f'<ellipse cx="{x + dx}" cy="{y + 4}" rx="34" ry="8" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>' for dx in (-130, 130)))


def candle(x, y, s=1):
    return g(x, y, s, f'<rect x="-8" y="-50" width="16" height="50" fill="#F4EFE2" stroke="{INK}" stroke-width="2"/><path d="M0 -50 Q-8 -62 0 -78 Q8 -62 0 -50" fill="#F2C230" stroke="{INK}" stroke-width="1.6"/>'
                      '<circle cx="0" cy="-64" r="30" fill="#F2D98B" opacity=".25"/>')


def stamp(x, y, t, col=RED, size=72, w=None, rot=-8):
    w = w or tw(t, size, 'caps') + 60
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x - w / 2}" y="{y - size * .75}" width="{w}" height="{size * 1.5}" rx="8" fill="#FFFFFF" stroke="{col}" stroke-width="8"/>'
            + caps(x, y, t, size, col) + '</g>')


@b
def _l01(sh):
    st, en, d = span(sh)
    o = street_night() + mansion(X(.5), FY, 1.25, night=True)
    o += person(X(.16), FY + 60, P * .8, expr='happy', look=5, **GUEST1) + person(X(.84), FY + 60, P * .8, expr='worried', look=-5, flip=True, **GUEST2)
    o += popin(sign(X(.5), Y(.12), 'DINNER TONIGHT', size=40, fill='#F2EBDD'), wt(sh, 'dinner'), (X(.5), Y(.12)))
    return S(sh, o, cam=pull(d, 1.4, dur=min(2.6, d)), o=(X(.5), Y(.4)))


@b
def _l02(sh):
    o = sky('#E9C79A') + f'<rect x="-200" y="{Y(.62)}" width="{W() + 400}" height="{H()}" fill="#5E7E9A"/>' + buildings(Y(.62), seed=8, hmin=.18, hmax=.32)
    o += ''.join(f'<path d="M{x} {Y(.66) + (x * 3) % 60} q20 -6 40 0" stroke="#FFFFFF" stroke-width="2.4" fill="none" opacity=".4"/>' for x in range(-40, int(W()) + 40, 60))
    return t_place(sh, o, 'St. Louis, 1840s.')


@b
def _l03(sh):
    o = room(CREAM_WALL, WOOD, Y(.74)) + bookshelf(X(.06), Y(.18), 220, 420, 3)
    o += person(X(.56), FY, P, expr='happy', arms='hold', **ADAM) + f'<rect x="{X(.08)}" y="{Y(.58)}" width="{X(.84)}" height="{Y(.18)}" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'
    o += popin(barrel(X(.78), Y(.58), 1.1), wt(sh, 'beer'), (X(.78), Y(.5)))
    o += popin(sign(X(.3), Y(.12), 'GROCER', size=40), .3, (X(.3), Y(.12)))
    o += lab(sh, X(.62), Y(.22), 'Adam Lemp', (X(.56), FY - 300 * P), wt(sh, 'Adam'))
    return S(sh, o, 'push')


@b
def _l04(sh):
    o = cave() + person(X(.5), FY + 30, P * 1.05, expr='happy', arms='hold', look=4, **WILLIAM)
    o += f'<circle cx="{X(.5) + 4}" cy="{FY - 120 * P}" r="70" fill="#F2D98B" opacity=".25"/>'
    o += lab(sh, X(.5), Y(.14), 'William Lemp', (X(.5), FY + 30 - 310 * P), wt(sh, 'William'))
    o += popin(sign(X(.5), Y(.26), 'COLD CAVES', size=36, fill='#8DA1B1'), wt(sh, 'caves'), (X(.5), Y(.26)))
    return S(sh, o, 'pan')


@b
def _l05(sh):
    o = cave(9) + barrel(X(.2), FY - 190, .8) + barrel(X(.82), FY - 190, .8)
    return S(sh, o + '', 'push') if False else t_close(sh, dict(WORKER, expr='worried'), 'Boss, the cave\nis full again.', True, cave(9), s=2.6)


@b
def _l06(sh):
    o = brewery() + popin(sign(X(.5), Y(.14), 'LEMP BREWERY', size=48, fill='#F2EBDD'), .2, (X(.5), Y(.14)))
    o += boxpop(sh, X(.5), Y(.25), 'BIGGEST IN ST. LOUIS', 'biggest', fill=GREEN, size=40)
    o += popin(g(X(.5), Y(.62), 1.4, barrel(0, 0, 1)) + caps(X(.5), Y(.66), 'FALSTAFF', 50, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'Falstaff'), (X(.5), Y(.6)))
    return S(sh, o, 'push')


@b
def _l07(sh):
    o = street_day() + tree(X(.06), FY, 1.0) + mansion(X(.5), FY, 1.25) + person(X(.84), FY + 40, P * .8, expr='happy', flip=True, **WILLIAM)
    o += boxpop(sh, X(.5), Y(.13), '1876', '1876', fill='#5E6B78', size=56)
    return S(sh, o, 'pull')


@b
def _l09(sh):
    o = room('#6A5470', WOOD, Y(.74), wainscot=Y(.5)) + face_portrait(X(.5) - 140, Y(.16), dict(skin='white', suit='black', hair='swoop', hair_col='brown', tie='#2B2C30'), 280, 340, ribbon=True)
    o += caps(X(.5), Y(.48), 'FREDERICK', 40, '#FFFFFF', stroke=INK, sw=5)
    o += boxpop(sh, X(.5), Y(.58), '1901', '1901', fill='#3E4A6A', size=56)
    o += candle(X(.2), Y(.72), 1.3) + candle(X(.8), Y(.72), 1.3)
    return S(sh, o, 'push', 1.06)


@b
def _l10(sh):
    st, en, d = span(sh)
    o = room('#4E4058', WOOD, Y(.74), wainscot=Y(.5))
    for i, (x, y) in enumerate(((.08, .14), (.56, .14), (.32, .38))):
        o += popin(face_portrait(X(x), Y(y), dict(skin='white', suit='black', hair=['side', 'bald', 'swoop'][i], hair_col='grey', tie='#2B2C30'), 200, 240, ribbon=True), .2 + i * .4, (X(x) + 100, Y(y) + 120))
    o += candle(X(.15), Y(.72), 1.3) + candle(X(.85), Y(.72), 1.3)
    o += boxpop(sh, X(.5), Y(.66), '3', 'three', fill='#3E4A6A', size=64)
    o += G(overlay_dark(1), [[0, {'o': 0}], [d * .5, {'o': 0}], [d, {'o': .35}, 'io']])
    return S(sh, o, 'push', 1.05)


@b
def _l11(sh):
    o = brewery() + crowd(-40, W() + 40, FY + 40, 2, .9, seed=11)
    o += boxpop(sh, X(.5), Y(.14), '1922', '1922', fill='#5E6B78', size=48)
    o += G(stamp(X(.5), Y(.28), 'SOLD $588,000', size=56), slam(wt(sh, '588')), (X(.5), Y(.28)))
    shoe = g(0, 0, 1, '<path d="M-60 0 V-50 H-10 Q0 -20 40 -14 Q70 -10 70 0 Z" fill="#6B452E" stroke="#161616" stroke-width="3"/>')
    o += popin(g(X(.5), Y(.48), 1.6, shoe) + caps(X(.5), Y(.53), 'SHOE COMPANY', 40, '#FFFFFF', stroke=INK, sw=5), wt(sh, 'shoe'), (X(.5), Y(.46)))
    fx('thud', sh, wt(sh, '588'), .6)
    return S(sh, o, 'push')


@b
def _l12(sh):
    o = street_night() + mansion(X(.5), FY, 1.25, night=True)
    o += popin(sign(X(.5), Y(.12), 'ROOMS FOR RENT', size=36, fill='#F2EBDD'), .2, (X(.5), Y(.12)))
    o += popin(sign(X(.5), Y(.22), 'RESTAURANT + INN', size=40, fill=RED, col='#FFFFFF'), wt(sh, 'restaurant'), (X(.5), Y(.22)))
    o += boxpop(sh, X(.5), Y(.66), '1975', '1975', fill='#5E6B78', size=56)
    return S(sh, o, 'push')


@b
def _l13(sh):
    st, en, d = span(sh)
    o = dining() + piano(X(.4), FY, 1.25) + person(X(.82), FY + 30, P * .95, expr='shocked', look=-5, flip=True, arms='hold', **WAITER)
    notes = ''.join(G(text(X(.3) + i * 60, Y(.34), '♪', 70, "font-family:'DejaVu Sans',sans-serif", '#F2EBDD'), [[0, {'o': 0, 'ty': 0}], [.4 + i * .5, {'o': 0, 'ty': 0}], [.6 + i * .5, {'o': 1}], [1.8 + i * .5, {'o': 0, 'ty': -80}, 'l']]) for i in range(4))
    o += notes + caption(sh, 'Staff and guests say...', .1)
    for k in range(3): fx('ding', sh, .5 + k * .6, .2)
    return S(sh, o, 'push', 1.06)


@b
def _l14(sh):
    lady = dict(skin='white', suit=('#A98BC9', '#8E70B0'), hair='bun', hair_col='blonde', tie=None, lapels=False)
    o = room('#5A4A68', WOOD, Y(.74), wainscot=Y(.5)) + face_portrait(X(.5) - 150, Y(.14), lady, 300, 360)
    swirl = ''.join(f'<path d="M{X(.2) + i * 90} {Y(.66)} q30 -40 0 -80 q-30 -40 0 -80" stroke="{LAV}" stroke-width="7" fill="none" opacity=".75"/>' for i in range(6))
    o += G(swirl, [[0, {'o': 0, 'ty': 40}], [1.2, {'o': 1, 'ty': 0}, 'o']])
    o += caps(X(.5), Y(.48), 'LILLIAN LEMP', 40, '#FFFFFF', stroke=INK, sw=5)
    o += popin(sign(X(.5), Y(.08) + 30, 'THE LAVENDER LADY?', size=38, fill=LAV), wt(sh, 'Lavender'), (X(.5), Y(.1)))
    return S(sh, o, 'push', 1.06)


@b
def _l15(sh):
    o = dining() + table(X(.5), FY - 120, 460)
    o += person(X(.2), FY + 20, P * .85, expr='happy', look=5, **GUEST1) + person(X(.8), FY + 20, P * .85, expr='worried', look=-5, flip=True, **GUEST2)
    o += popin(sign(X(.5), Y(.14), "BILLY'S OFFICE", size=40, fill='#F2EBDD'), wt(sh, 'office'), (X(.5), Y(.14)))
    o += G(f'<path d="M{X(.25)} {Y(.14)} H{X(.75)}" stroke="{RED}" stroke-width="8"/>', wipe(wt(sh, 'dining') - .2, .3))
    o += boxpop(sh, X(.5), Y(.25), 'DINING ROOM', 'dining', fill=RED, size=44)
    return S(sh, o, 'push')


@b
def _l16(sh):
    o = host_up(sh)
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=48, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)
