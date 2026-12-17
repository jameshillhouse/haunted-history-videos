"""Short: Gef the talking mongoose. Gef is only ever a pair of eyes in a gap in the wall (no one could show him). Real people are generic cast
with labels. Voirrey is never shown doing anything wrong; the ventriloquism idea is attributed to skeptics. Invented bubbles are marked basically:."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost'))
from shotlib import *
from greenbrier_shots import mountains, farmhouse, fence, plank_room, court97, stamp, slam_stamp, boxpop, FYC

JAMES = dict(skin='peach', suit='olive', hair='bald', hair_col='grey', moustache='grey', tie=None)                 # moustache + bald = trait
MARGARET = dict(skin='peach', suit='maroon', hair='bun', hair_col='brown', tie=None, lapels=False)
VOIRREY = dict(skin='peach', suit='teal', hair='long', hair_col='dark', tie=None, lapels=False)
PRICE = dict(skin='white', suit='brown', hair='bald', hair_col='grey', glasses=True, tie='#2B2C30')
LAMBERT = dict(skin='white', suit='navy', hair='side', hair_col='dark', glasses=True, tie='#C0392F')
LEVITA = dict(skin='white', suit='black', hair='bald', hair_col='white', moustache='white', tie='#2B2C30')
OWNER = dict(skin='white', suit='brown', hair='none', hat='cap', hat_col='#5E6440', tie=None, lapels=False)


def lab(sh, x, y, t, to, t0): return G(label(sh, x, y, t, to, t0), appear(max(.01, t0)))


def gef_eyes(x, y, s=1, t0=None, blink=True):
    """A dark gap in the wall boards with two glowing eyes. Gef is never seen whole."""
    hole = f'<path d="M-70 -30 Q-60 -64 0 -66 Q60 -64 70 -30 Q66 30 0 34 Q-66 30 -70 -30 Z" fill="#151515" stroke="{INK}" stroke-width="4"/>'
    eyes = f'<ellipse cx="-22" cy="-14" rx="11" ry="13" fill="#F6D24A"/><ellipse cx="22" cy="-14" rx="11" ry="13" fill="#F6D24A"/><ellipse cx="-20" cy="-12" rx="4" ry="9" fill="#151515"/><ellipse cx="24" cy="-12" rx="4" ry="9" fill="#151515"/>'
    if blink: eyes = G(eyes, [[0, {'sy': 1}], [1.2, {'sy': 1}], [1.27, {'sy': .1}, 'l'], [1.34, {'sy': 1}, 'l']], (0, -14))
    inner = hole + eyes
    o = g(x, y, s, inner)
    return G(o, pop(t0, .3), (x, y)) if t0 is not None else o


def kitchen(): return plank_room(False, hz=Y(.74))


def host_up(sh, expr='talk', arms='point_r'):
    ln = line(sh)
    return host_wall() + host(X(.5), H() * 1.2, 3.4, expr=expr, arms=arms, talk=(ln['t0'], ln['t1']))


def farm(dusk=False):
    hz = Y(.64)
    return mountains(dusk=dusk, hz=hz) + fence(FY + 30) + farmhouse(X(.56), FY - 10, .85)


@b
def _g01(sh):
    s = P * .95
    o = info_bg() + person(X(.24), FYC + 30, s, expr='happy', arms='up', **LAMBERT) + person(X(.78), FYC + 30, s, expr='angry', look=-4, flip=True, **LEVITA)
    o += g(X(.5), Y(.32), 1, f'<rect x="-110" y="-90" width="220" height="150" fill="{WOOD}" stroke="{INK}" stroke-width="4"/>') + gef_eyes(X(.5), Y(.32), 1.1)
    o += boxpop(sh, X(.5), Y(.13), 'TALKING MONGOOSE?', 'mongoose', fill='#5E6B78', size=40)
    o += slam_stamp(sh, X(.5), Y(.5), 'WON', wt(sh, 'won'), col=GREEN, size=80)
    return S(sh, o, 'push', 1.05)


@b
def _g02(sh): return t_place(sh, farm(), 'Isle of Man, 1931.')


@b
def _g03(sh):
    s = P * .85
    o = kitchen() + gef_eyes(X(.5), Y(.3), .9, wt(sh, 'creature'))
    o += person(X(.18), FYC + 40, s, expr='surprised', look=3, **JAMES) + person(X(.5), FYC + 40, s * .8, expr='surprised', **VOIRREY) + person(X(.82), FYC + 40, s, expr='worried', look=-3, flip=True, **MARGARET)
    hy = FYC + 40 - 290 * s
    o += lab(sh, X(.2), Y(.46), 'James', (X(.18), hy + 20), wt(sh, 'James')) + lab(sh, X(.8), Y(.46), 'Margaret', (X(.82), hy + 20), wt(sh, 'Margaret'))
    o += lab(sh, X(.34), Y(.56), 'Voirrey', (X(.46), FYC + 40 - 230 * s * .8), wt(sh, 'Voirrey'))
    fx('pop', sh, wt(sh, 'creature'), .5)
    return S(sh, o, 'push', 1.05)


@b
def _g04(sh):
    o = fill_bg(WOOD) + ''.join(f'<path d="M{x} -100 V{H() + 100}" stroke="{WOOD_D}" stroke-width="5"/>' for x in range(30, int(W()), 110))
    o += gef_eyes(X(.5), Y(.42), 2.4)
    o += lab(sh, X(.5), Y(.24), 'Gef', (X(.5), Y(.36)), wt(sh, 'Gef'))
    o += boxpop(sh, X(.5), Y(.1), 'EXTRA EXTRA CLEVER', 'extra', fill=GREEN, size=38)
    o += boxpop(sh, X(.5), Y(.6), 'NEW DELHI, 1852', 'New', fill='#5E6B78', size=40)
    return S(sh, o, 'push', 1.08, o=(X(.5), Y(.42)))


@b
def _g05(sh):
    ln = line(sh)
    o = kitchen() + gef_eyes(X(.62), Y(.42), 1.3)
    o += person(X(.24), FYC + 60, P, expr='shocked', look=4, **JAMES)
    o += say(X(.42), Y(.24), wrap(ln['text'], 14), TS, to=(X(.6), Y(.38)), kf=appear(ln['t0']))
    return S(sh, o, 'push', 1.05)


def rabbit(x, y, s=1):
    return g(x, y, s, f'<ellipse cx="0" cy="-26" rx="40" ry="26" fill="#9C8A74" stroke="{INK}" stroke-width="3"/><ellipse cx="34" cy="-44" rx="18" ry="16" fill="#9C8A74" stroke="{INK}" stroke-width="3"/>'
                      f'<ellipse cx="30" cy="-76" rx="7" ry="20" fill="#9C8A74" stroke="{INK}" stroke-width="3"/><ellipse cx="44" cy="-74" rx="7" ry="20" fill="#9C8A74" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M36 -48 q4 3 8 0" stroke="{INK}" stroke-width="2.4" fill="none"/>')


@b
def _g06(sh):
    o = kitchen() + door(X(.6), Y(.4), 170, Y(.34), '#5A3A28')
    o += popin(rabbit(X(.5), FY + 20, 1.3) + rabbit(X(.66), FY + 30, 1.2), wt(sh, 'rabbits'), (X(.58), FY))
    o += person(X(.22), FYC + 50, P, expr='grin', arms='hold', **MARGARET) + gef_eyes(X(.78), Y(.3), .8)
    o += gbub(sh, X(.56), Y(.16), "basically: Guess\nwho's courting!", tail=(X(.74), Y(.27)), t0=wt(sh, 'gossip'))
    return S(sh, o, 'push', 1.05)


@b
def _g07(sh):
    st, en, d = span(sh)
    s = P * .9
    pair = G(person(X(.3), FYC + 40, s, expr='neutral', walk=(0, min(d, 2)), **PRICE) + person(X(.62), FYC + 40, s, expr='smug', walk=(0, min(d, 2)), **LAMBERT),
             [[0, {'tx': -X(.4)}], [min(d, 2), {'tx': 0}, 'o']])
    o = farm() + pair
    o += lab(sh, X(.22), Y(.3), 'Harry Price', (X(.3), FYC + 40 - 280 * s), wt(sh, 'Harry'))
    o += lab(sh, X(.72), Y(.4), 'Richard Lambert, BBC', (X(.62), FYC + 40 - 280 * s), wt(sh, 'Richard'))
    o += boxpop(sh, X(.5), Y(.12), '1935', '1935', fill='#5E6B78', size=52)
    return S(sh, o, 'push', 1.04)


@b
def _g08(sh):
    td = wt(sh, 'dog')
    scope = g(X(.5), Y(.6), 1.5, f'<rect x="-70" y="-10" width="140" height="24" rx="6" fill="#3A3E45" stroke="{INK}" stroke-width="3"/><path d="M30 -10 Q60 -120 0 -200" stroke="#3A3E45" stroke-width="22" fill="none"/>'
                                     f'<rect x="-30" y="-250" width="40" height="110" rx="8" fill="#5A5E66" stroke="{INK}" stroke-width="3" transform="rotate(-20)"/><rect x="-60" y="-70" width="120" height="12" fill="#BFD9E6" stroke="{INK}" stroke-width="2"/>')
    o = info_bg() + scope + G(caps(X(.5), Y(.18), 'SHHH...', 50, '#FFFFFF'), [[0, {'o': 1}], [max(.1, td - .4), {'o': 1}], [td - .1, {'o': 0}]])
    o += boxpop(sh, X(.5), Y(.66), 'HAIR SAMPLE', 'hair', fill='#5E6B78', size=40)
    o += slam_stamp(sh, X(.5), Y(.3), 'DOG HAIR', td, size=70)
    return S(sh, o, 'push', 1.05)


@b
def _g09(sh):
    s = P * 1.05
    o = wallpaper('#6E5A4A', '#8A7460') + person(X(.5), FYC + 40, s, expr='smug', arms='point_r', **LEVITA)
    o += lab(sh, X(.28), Y(.46), 'Sir Cecil Levita', (X(.44), FYC + 40 - 260 * s), wt(sh, 'Sir'))
    o += gbub(sh, X(.5), Y(.18), "basically: He's\noff his head!", tail=(X(.52), FYC + 40 - 330 * s), t0=wt(sh, 'off'))
    return S(sh, o, 'push', 1.05)


@b
def _g10(sh):
    o = court97(True, 'neutral') + person(X(.3), FYC + 40, P, expr='grin', arms='up', **LAMBERT)
    o += boxpop(sh, X(.72), Y(.44), 'SLANDER', 'slander', fill='#5E6B78', size=40)
    o += slam_stamp(sh, X(.5), Y(.28), 'WON', wt(sh, 'won'), col=GREEN, size=80)
    o += boxpop(sh, X(.5), Y(.12), '£7,600', '7', fill=GREEN, size=56)
    fx('coins', sh, wt(sh, '7'), .5)
    return S(sh, o, 'push', 1.05)


@b
def _g12(sh):
    o = kitchen() + gef_eyes(X(.7), Y(.3), .9) + person(X(.36), FYC + 50, P, expr='neutral', look=4, **VOIRREY)
    waves = ''.join(f'<path d="M{X(.46) + k * 26} {Y(.38) - k * 8} q14 -16 0 -32" stroke="#FFFFFF" stroke-width="4" fill="none" opacity=".8"/>' for k in range(4))
    o += G(waves, fade(wt(sh, 'throwing'), .3))
    o += boxpop(sh, X(.5), Y(.12), 'VENTRILOQUISM?', 'throwing', fill=RED, size=42)
    o += lab(sh, X(.24), Y(.24), 'the skeptics\' theory', (X(.36), Y(.4)), wt(sh, 'Skeptics'))
    return S(sh, o, 'push', 1.05)


@b
def _g13(sh):
    s = P * .9
    o = farm(dusk=True) + person(X(.24), FYC + 40, s, expr='grin', arms='up', **OWNER) + person(X(.78), FYC + 40, s, expr='determined', arms='cross', flip=True, **VOIRREY)
    o += boxpop(sh, X(.5), Y(.12), '1946', '1946', fill='#5E6B78', size=52)
    o += gbub(sh, X(.3), Y(.25), "basically:\nGot him!", tail=(X(.24), FYC + 40 - 330 * s), t0=wt(sh, 'shot'))
    o += gbub(sh, X(.7), Y(.36), "basically:\nNot Gef.", tail=(X(.78), FYC + 40 - 330 * s), t0=wt(sh, 'wasn'))
    o += lab(sh, X(.22), Y(.46), 'new owner', (X(.24), FYC + 40 - 250 * s), wt(sh, 'new'))
    return S(sh, o, 'push', 1.05)


@b
def _g15(sh):
    o = host_up(sh, 'talk', 'shrug')
    o += popin(sign(X(.5), Y(.14), 'WHAT WAS GEF?', size=48, fill=RED, col='#FFFFFF'), wt(sh, 'mongoose'), (X(.5), Y(.14)))
    return S(sh, o)
