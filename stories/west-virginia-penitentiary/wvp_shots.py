"""Short: West Virginia Penitentiary, Moundsville (legend). Executions mentioned by number only, nothing shown.
Ghost claims framed as what guards and guides tell. Trout Shue reuses the Greenbrier model sheet."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost'))
from greenbrier_shots import *   # prison(), SHUE_SUIT, gzona, boxpop, stamp, slam_stamp, mountains ...

INMATE = dict(skin='white', suit=('#C9B98E', '#AE9F76'), hair='buzz', hair_col='dark', tie=None, lapels=False,
              extras='<path d="M-44 -120 H44 M-44 -90 H44" stroke="#8A7A50" stroke-width="5"/>')
GUIDE = dict(skin='peach', suit=('#2F2F36', '#222228'), hair='long', hair_col='auburn', tie=None, lapels=False)
JUSTICE = dict(skin='white', suit='black', hair='bald', hair_col='grey', glasses=True, tie=None)
TOUR = [dict(skin='white', suit=c, hair=h, hair_col=hc, tie=None, lapels=False) for c, h, hc in
        (('orange', 'curly', 'brown'), ('teal', 'long', 'blonde'), ('hoodie', 'buzz', 'black'), ('pink', 'bun', 'dark'))]


def lab(sh, x, y, t, to, t0): return G(label(sh, x, y, t, to, t0), appear(max(.01, t0)))


def flashlight(x, y, s=1, ang=-20):
    return g(x, y, s, f'<path d="M0 0 L520 -120 L520 120 Z" fill="#F7E7A0" opacity=".22"/><rect x="-40" y="-12" width="50" height="24" rx="6" fill="#3A3E45" stroke="{INK}" stroke-width="2.4"/>', rot=ang)


def castle(night=True):
    o = prison(rain=False)
    if night: o = o.replace('#7C8590', NIGHT_SKY, 1) + stars(40) + moon(X(.82), Y(.1), 30) + overlay_dark(.25)
    return o


def hall(dark=True):
    hz = Y(.74)
    o = [fill_bg('#4A4640' if not dark else '#1E1D22'), f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#6A645C"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>']
    for k in range(7):  # cells receding on the left wall
        x0 = -40 + k * 70; sc = 1 - k * .1; top = Y(.2) + k * 30
        o.append(f'<rect x="{x0}" y="{top}" width="{60 * sc + 20}" height="{hz - top - k * 20}" fill="#0E0E12" stroke="{INK}" stroke-width="2.4"/>'
                 + ''.join(f'<path d="M{x0 + j} {top} V{hz - k * 20}" stroke="#8A8F96" stroke-width="4"/>' for j in range(8, int(60 * sc + 20), 14)))
    o.append(f'<path d="M{X(.6)} {Y(.2)} L{W() + 40} {Y(.05)} V{hz + 60} L{X(.6)} {hz} Z" fill="#5A544C" stroke="{INK}" stroke-width="3"/>')
    if dark: o.append(overlay_dark(.3))
    return ''.join(o)


def mound(x, y, s=1):
    return g(x, y, s, f'<path d="M-300 0 Q-150 -260 0 -270 Q150 -260 300 0 Z" fill="#6F9A5A" stroke="{INK}" stroke-width="4"/><path d="M-200 -60 Q0 -120 200 -60" stroke="#5E8A4A" stroke-width="4" fill="none"/>'
                      f'<ellipse cx="0" cy="-262" rx="40" ry="8" fill="#5E8A4A"/>')


@b
def _m01(sh):
    o = castle(True) + boxpop(sh, X(.5), Y(.14), 'UP TO $1,099', '1,099', fill=RED, size=52)
    o += G(flashlight(X(.4), Y(.6), 1, -30), fade(wt(sh, 'night'), .4))
    o += boxpop(sh, X(.5), Y(.26), 'ON PURPOSE.', 'purpose', fill='#5E6B78', size=40)
    return S(sh, o, 'push', 1.07)


@b
def _m02(sh): return t_place(sh, mountains() + prison(), 'Moundsville, West Virginia, 1866.')


@b
def _m03(sh):
    st, en, d = span(sh)
    blk = lambda: '<rect x="-36" y="-150" width="72" height="44" fill="#C9A77E" stroke="#161616" stroke-width="3"/>'
    o = mountains() + f'<rect x="{X(.05)}" y="{FY - 240}" width="{X(.5)}" height="240" fill="#C9A77E" stroke="{INK}" stroke-width="{LW2}"/>'
    o += ''.join(f'<path d="M{X(.05)} {FY - 240 + k * 40} H{X(.55)}" stroke="#A8875E" stroke-width="3"/>' for k in range(1, 6))
    o += ''.join(G(person(X(x), FY + 20, P * .85, expr='worried', arms='up', walk=(0, d), **dict(INMATE, extras=INMATE['extras'] + '<g transform="translate(0 -110)">' + blk() + '</g>')),
                   [[0, {'tx': X(.25)}], [d, {'tx': -X(.05)}, 'l']]) for x in (.62, .86))
    o += boxpop(sh, X(.5), Y(.13), 'HAND-CUT SANDSTONE', 'sandstone', fill='#8A6A4A', size=38)
    return S(sh, o, 'push', 1.04)


@b
def _m04(sh):
    o = mountains() + prison() + boxpop(sh, X(.5), Y(.1), '1876', '1876', size=52)
    o += boxpop(sh, X(.5), Y(.22), 'JOLIET PRISON x 1/2', 'half', fill=RED, size=38)
    return S(sh, o, 'pan')


@b
def _m05(sh):
    t = wt(sh, 'Five')
    hz = Y(.72)
    o = fill_bg('#3A3A40') + f'<rect x="{X(.2)}" y="{Y(.22)}" width="{X(.6)}" height="{hz - Y(.22)}" fill="#7C7468" stroke="{INK}" stroke-width="{LW2}"/>'
    o += f'<rect x="{X(.24)}" y="{hz - 70}" width="{X(.3)}" height="40" fill="#D8D2C4" stroke="{INK}" stroke-width="3"/>'
    o += person(X(.5), hz, P * 1.05, expr='worried', arms=((-110, -150), (110, -150)), **INMATE)
    o += ''.join(f'<path d="M{X(.2) + k} {Y(.22)} V{hz}" stroke="#8A8F96" stroke-width="7"/>' for k in range(0, int(X(.6)) + 1, 40) if k in (0, int(X(.6)) // 40 * 40))
    o += boxpop(sh, X(.5), Y(.12), '5 FT x 7 FT', tt=t, fill=RED, size=56)
    return S(sh, o, cam=push(span(sh)[2], 1.1), o=(X(.5), Y(.45)))


@b
def _m07(sh):
    o = castle(False) + overlay_dark(.3) + boxpop(sh, X(.5), Y(.12), '94 MEN', '94', fill='#2B2C30', size=56)
    o += boxpop(sh, X(.5), Y(.24), '1899 - 1959', '1899', size=44)
    return S(sh, o, 'push', 1.05)


@b
def _m08(sh):
    t = wt(sh, 'closed')
    o = court97(True, 'determined') + boxpop(sh, X(.5), Y(.08), '1986', '1986', size=44)
    o += G(price_box(X(.5), Y(.2), 'CRUEL AND UNUSUAL', fill='#5E6B78', size=40), pop(wt(sh, 'cruel')), (X(.5), Y(.2)))
    o += slam_stamp(sh, X(.5), Y(.36), 'CLOSED 1995', t, size=60)
    fx('pop', sh, wt(sh, 'cruel'), .5)
    return S(sh, o, 'push')


@b
def _m09(sh):
    st, en, d = span(sh)
    hz = Y(.72)
    o = fill_bg('#3A3A40') + f'<rect x="{X(.1)}" y="{Y(.2)}" width="{X(.8)}" height="{hz - Y(.2)}" fill="#6E685E" stroke="{INK}" stroke-width="{LW2}"/>'
    o += f'<rect x="{X(.62)}" y="{Y(.26)}" width="120" height="110" fill="#1E2A44" stroke="{INK}" stroke-width="3"/>' + ''.join(f'<path d="M{X(.62) + k} {Y(.26)} V{Y(.26) + 110}" stroke="#8A8F96" stroke-width="5"/>' for k in (30, 60, 90))
    o += person(X(.36), hz, P * 1.05, expr='worried', look=4, **dict(SHUE_SUIT, suit=INMATE['suit'], tie=None, lapels=False))
    o += G(gzona(X(.62) + 60, Y(.26) + 300, .5, 'neutral', op=.5), [[0, {'o': 0}], [wt(sh, 'Ghost'), {'o': 0}], [wt(sh, 'Ghost') + .8, {'o': 1}]])
    o += lab(sh, X(.34), Y(.12), 'Erasmus "Trout" Shue', (X(.36), hz - 300 * P * 1.05), wt(sh, 'Trout'))
    return S(sh, o, 'push', 1.06)


@b
def _m10(sh):
    st, en, d = span(sh)
    t = wt(sh, 'shadow')
    shadow = '<path d="M-40 0 Q-50 -120 -30 -170 Q0 -250 30 -170 Q50 -120 40 0 Z" fill="#050507"/><circle cx="0" cy="-200" r="38" fill="#050507"/>'
    o = hall(True) + G(g(X(.72), Y(.74), 1.6, shadow), [[0, {'o': 0, 'tx': 0}], [t, {'o': 0, 'tx': 0}], [t + .4, {'o': .9}], [d, {'tx': -X(.4), 'o': .2}, 'l']])
    for w_, x, y in (('cold', .3, .14), ('voices', .7, .22)):
        o += boxpop(sh, X(x), Y(y), {'cold': 'COLD SPOTS', 'voices': 'VOICES'}[w_], w_, fill='#3E6FA8', size=38)
    o += boxpop(sh, X(.5), Y(.32), 'SHADOW MAN', tt=t, fill=RED, size=42)
    fx('whoosh', sh, t, .5)
    return S(sh, o, 'push', 1.06)


@b
def _m11(sh):
    hz = Y(.66)
    o = fill_bg('#A9D3EA') + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#9DB35E"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += mound(X(.5), hz + 30, 1.0) + f'<rect x="-200" y="{hz + 120}" width="{W() + 400}" height="70" fill="#6A6A6E"/>'
    o += boxpop(sh, X(.5), Y(.12), 'GRAVE CREEK MOUND', 'Grave', fill='#4E6B45', size=42)
    o += boxpop(sh, X(.5), Y(.23), 'LARGEST IN EASTERN N. AMERICA', 'largest', fill='#5E6B78', size=34)
    return S(sh, o, 'pull')


@b
def _m12(sh):
    st, en, d = span(sh)
    o = hall(True) + overlay_dark(.2)
    xs = (.3, .46, .62, .78)
    o += ''.join(person(X(x), FY + 10, P * .8, expr=('worried', 'shocked', 'grin', 'worried')[i], look=-4, **TOUR[i]) for i, x in enumerate(xs))
    o += ''.join(G(flashlight(X(x) - 20, FY - 150, .8, 200 + i * 8), wiggle(0, d, 6, .8), (X(x), FY - 150)) for i, x in enumerate(xs[:3]))
    o += boxpop(sh, X(.5), Y(.12), 'LIGHTS OUT', 'lights', fill='#2B2C30', size=46)
    fx('click', sh, wt(sh, 'out'), .6)
    return S(sh, o, 'push', 1.05)


@b
def _m13(sh):
    o = castle(True) + boxpop(sh, X(.5), Y(.18), 'GROUP TOUR: $15', '15', fill=GREEN, size=46)
    o += boxpop(sh, X(.5), Y(.32), 'PRIVATE GHOST HUNT: $1,099', '1,099', fill=RED, size=38)
    return S(sh, o, 'push', 1.05)


@b
def _m14(sh):
    ln = line(sh)
    o = host_wall() + overlay_dark(.45) + host(X(.5), H() * 1.3, 3.4, expr='talk', arms='down', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.13), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.13)))
    return S(sh, o)
