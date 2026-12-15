"""Short: Robert the Doll (Key West). The doll is a simple cartoon toy in a sailor suit (no photo likeness). Real people are generic cast
with labels. Haunting claims framed as claims/legend."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from shotlib import *

GENE_KID = dict(skin='peach', suit='navy', hair='swoop', hair_col='brown', tie=None, lapels=False)
GENE = dict(skin='peach', suit=('#7A6A8A', '#62546F'), hair='side', hair_col='brown', moustache='brown', tie='#C0392F')   # artist's beret-free, moustache = trait
GRANDPA = dict(skin='white', suit='brown', hair='bald', hair_col='white', beard='white', tie=None)
MYRTLE = dict(skin='white', suit='teal', hair='bun', hair_col='grey', glasses=True, tie=None, lapels=False)
TOURIST = dict(skin='peach', suit='orange', hair='long', hair_col='dark', tie=None, lapels=False)
CURATOR = dict(skin='white', suit='grey', hair='side', hair_col='dark', tie='#2B2C30')
SEA = '#3FA3B8'


def boxpop(sh, x, y, t, word=None, tt=None, fill='#5E6B78', size=44):
    tt = tt if tt is not None else (wt(sh, word) if word else .3)
    fx('pop', sh, tt, .5)
    return popin(price_box(x, y, t, fill=fill, size=size), tt, (x, y))


def lab(sh, x, y, t, to, t0): return G(label(sh, x, y, t, to, t0), appear(max(.01, t0)))
def host_up(sh, expr='talk', arms='point_r'):
    ln = line(sh)
    return host_wall() + host(X(.5), H() * 1.2, 3.4, expr=expr, arms=arms, talk=(ln['t0'], ln['t1']))


def doll(x, y, s=1, expr='smug', look=0, flip=False):
    """Robert: a stiff little stuffed doll in a white sailor suit with a navy collar; button eyes, stitched mouth. (x, y) = feet."""
    eyes = f'<circle cx="{-13 + look}" cy="-150" r="6" fill="#161616"/><circle cx="{13 + look}" cy="-150" r="6" fill="#161616"/>'
    mouth = {'smug': f'<path d="M-12 -128 Q0 -122 12 -132" stroke="#161616" stroke-width="3" fill="none"/>',
             'grin': f'<path d="M-14 -132 Q0 -118 14 -132" stroke="#161616" stroke-width="3" fill="none"/>'}.get(expr, f'<path d="M-10 -128 H10" stroke="#161616" stroke-width="3"/>')
    o = (f'<ellipse cx="0" cy="2" rx="34" ry="7" fill="#000" opacity=".16"/>'
         f'<rect x="-22" y="-50" width="16" height="50" fill="#F4F2EA" stroke="{INK}" stroke-width="3"/><rect x="6" y="-50" width="16" height="50" fill="#F4F2EA" stroke="{INK}" stroke-width="3"/>'
         f'<path d="M-30 -110 H30 L34 -46 H-34 Z" fill="#F4F2EA" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"/>'
         f'<path d="M-30 -110 L0 -84 L30 -110 L30 -96 L0 -72 L-30 -96 Z" fill="#2F3D5C" stroke="{INK}" stroke-width="2.4"/>'
         f'<path d="M-4 -82 L4 -82 L8 -64 L0 -70 L-8 -64 Z" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>'
         f'<path d="M-30 -104 L-46 -64 M30 -104 L46 -64" stroke="#F4F2EA" stroke-width="14" stroke-linecap="round"/>'
         f'<path d="M-30 -104 L-46 -64 M30 -104 L46 -64" stroke="{INK}" stroke-width="2" stroke-linecap="round" opacity=".4"/>'
         f'<circle cx="0" cy="-148" r="36" fill="#E8D2B8" stroke="{INK}" stroke-width="3.4"/>'
         f'<path d="M-36 -156 Q-30 -190 0 -186 Q30 -190 36 -156 Q20 -172 0 -170 Q-20 -172 -36 -156 Z" fill="#9A7A52" stroke="{INK}" stroke-width="2.4"/>'
         f'<path d="M-30 -178 H30 L22 -196 H-22 Z" fill="#F4F2EA" stroke="{INK}" stroke-width="2.4"/>'
         + eyes + mouth + f'<path d="M-22 -138 l4 4 M20 -140 l-3 5" stroke="#A07A5A" stroke-width="2"/>')
    return g(x, y, s, o, flip)


def glass_case(x, y, s=1, letters=True):
    o = f'<rect x="-120" y="-330" width="240" height="330" fill="#CFE6EE" opacity=".35" stroke="{INK}" stroke-width="4"/>'
    o += f'<rect x="-140" y="0" width="280" height="60" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>'
    o += '<path d="M-90 -300 L-40 -40 M-50 -310 L0 -80" stroke="#FFFFFF" stroke-width="8" opacity=".45"/>'
    return g(x, y, s, f'<g transform="translate(0 -20) scale(1.35)">{doll(0, 0, 1).replace("<g transform", "<g transform", 1)}</g>' + o)


def letter(x, y, rot=0, t=''):
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x - 46}" y="{y - 34}" width="92" height="68" fill="#FBFAF6" stroke="{INK}" stroke-width="2.4"/>'
            + (text(x, y, t, 20, SCRIPT, INK) if t else ''.join(f'<path d="M{x - 34} {y - 18 + k * 12} H{x + 30}" stroke="#777" stroke-width="2"/>' for k in range(4))) + '</g>')


def museum_wall(col='#D9CDB4'):
    return room(col, '#8C6A4A', Y(.74))


def letters_wall(sh, n=10, t0=.6):
    o = ''
    pts = [(.14, .16), (.86, .18), (.12, .34), (.88, .36), (.2, .5), (.8, .52), (.3, .1), (.7, .1), (.1, .62), (.9, .64)]
    for i, (px, py) in enumerate(pts[:n]):
        o += popin(letter(X(px), Y(py), (-12 + i * 7) % 24 - 12, ['SORRY', '', 'Forgive me', '', 'sorry!!', '', 'I asked!', '', 'SORRY', ''][i]), t0 + i * .18, (X(px), Y(py)))
    return o


def key_west(day=True):
    o = sky('#9FD3E8' if day else '#E9A47E') + f'<rect x="-200" y="{Y(.6)}" width="{W() + 400}" height="{H()}" fill="{SEA}"/>'
    o += buildings(Y(.74), seed=21, palette=('#F2E6C8', '#BFE0D6', '#F4C7B8', '#F7F1E1', '#D9E8F2'), hmin=.12, hmax=.22)
    o += f'<rect x="-200" y="{Y(.74)}" width="{W() + 400}" height="{H()}" fill="#D9CDB4"/><path d="M-200 {Y(.74)} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += palm(X(.1), Y(.76), 1.2) + palm(X(.92), Y(.78), 1.0)
    return o


def palm(x, y, s=1):
    fr = ''.join(f'<path d="M0 -300 Q{dx * .6} {-330 + dy * .3} {dx} {-300 + dy}" stroke="#3F8A4A" stroke-width="16" fill="none" stroke-linecap="round"/>' for dx, dy in ((-120, 30), (120, 30), (-90, -40), (90, -40), (0, -70)))
    return g(x, y, s, f'<path d="M-10 0 Q-20 -150 0 -300 L14 -300 Q0 -150 10 0 Z" fill="#8A6A4A" stroke="{INK}" stroke-width="3"/>' + fr)


def turret_house(x, y, s=1, glow=False):
    win = '#F2D98B' if glow else '#7E95A6'
    o = (f'<rect x="-200" y="-300" width="400" height="300" fill="#F7F1E1" stroke="{INK}" stroke-width="{LW2}"/>'
         f'<path d="M-220 -300 L0 -380 L220 -300 Z" fill="#7C8A96" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>'
         f'<rect x="100" y="-440" width="110" height="200" fill="#F7F1E1" stroke="{INK}" stroke-width="{LW2}"/><path d="M90 -440 L155 -520 L220 -440 Z" fill="#7C8A96" stroke="{INK}" stroke-width="{LW2}"/>'
         f'<rect x="-220" y="-130" width="440" height="20" fill="#F7F1E1" stroke="{INK}" stroke-width="3"/>'
         + ''.join(f'<path d="M{px} -110 V0" stroke="{INK}" stroke-width="4"/>' for px in range(-200, 220, 50))
         + door(-30, -100, 60, 100, '#5E8A6A'))
    wins = [(-150, -260), (-60, -260), (30, -260), (130, -400)]
    o += ''.join(f'<rect x="{wx}" y="{wy}" width="50" height="70" fill="{win}" stroke="{INK}" stroke-width="3"/>' for wx, wy in wins)
    return g(x, y, s, o), [(x + (wx + 25) * s, y + (wy + 64) * s) for wx, wy in wins]


def fort():
    o = sky('#9FD3E8') + f'<rect x="-200" y="{FY}" width="{W() + 400}" height="{H()}" fill="#B9AE9B"/>'
    o += f'<path d="M{X(.04)} {FY} V{Y(.42)} H{X(.96)} V{FY} Z" fill="#A9533A" stroke="{INK}" stroke-width="{LW2}"/>'
    o += ''.join(f'<rect x="{X(.04) + i * 60}" y="{Y(.42) - 30}" width="36" height="30" fill="#A9533A" stroke="{INK}" stroke-width="3"/>' for i in range(int(X(.92) / 60) + 1))
    o += ''.join(f'<path d="M{X(.12) + i * 110} {FY - 20} V{FY - 120} Q{X(.12) + i * 110 + 40} {FY - 170} {X(.12) + i * 110 + 80} {FY - 120} V{FY - 20} Z" fill="#3A2A22" stroke="{INK}" stroke-width="3"/>' for i in range(5))
    return o


@b
def _r01(sh):
    o = museum_wall() + glass_case(X(.5), Y(.66), 1.3) + letters_wall(sh, 10, wt(sh, 'letters'))
    return S(sh, o, 'push', 1.08)


@b
def _r02(sh): return t_place(sh, key_west(), 'Key West, early 1900s.')


@b
def _r03(sh):
    o = key_west() + person(X(.36), FY + 10, P * .8, expr='happy', look=5, arms='hold', **GENE_KID) + doll(X(.66), FY + 10, 1.5, 'smug', look=-3)
    o += lab(sh, X(.3), Y(.2), 'Gene Otto', (X(.36), FY + 10 - 300 * P * .8), wt(sh, 'Gene'))
    o += lab(sh, X(.72), Y(.32), 'Robert', (X(.66), FY - 250), wt(sh, 'named'))
    return S(sh, o, 'push')


@b
def _r04(sh):
    parcel = gift_box(0, 0, 1, '#C9A24A')
    inner = g(X(.5) - 40, Y(.28) + 90, .4, person(0, 0, 1, **GRANDPA)) + g(X(.5) + 60, Y(.28) + 40, .9, parcel)
    o = key_west() + person(X(.5), FY + 10, P * .8, expr='worried', arms='chin', **GENE_KID)
    o += thought(X(.5), Y(.26), 440, 330, inner, trail=(X(.5), Y(.48)), kf=pop(.3, .3))
    o += popin(sign(X(.5), Y(.08), 'GERMANY?', size=40), wt(sh, 'Germany'), (X(.5), Y(.08)))
    return S(sh, o, 'push')


@b
def _r05(sh):
    shadow = person(0, 0, 1, skin=('#2A2630', '#2A2630'), suit=('#2A2630', '#2A2630'), hair='bun', hair_col='#2A2630', tie=None, lapels=False, arms='present', expr='smug')
    o = fill_bg('#2A2440') + f'<rect x="-200" y="{FY}" width="{W() + 400}" height="{H()}" fill="#3A3448"/>' + g(X(.34), FY, P, shadow)
    o += gift_box(X(.64), FY - 160, 1.2, '#6B3A5A') + person(X(.8), FY + 20, P * .7, expr='surprised', flip=True, look=-5, **GENE_KID)
    o += popin(stamp_(X(.5), Y(.16), 'LEGEND'), .3, (X(.5), Y(.16)))
    return S(sh, o, 'push', 1.06)


def stamp_(x, y, t, col=RED, size=60):
    w = tw(t, size, 'caps') + 60
    return (f'<g transform="rotate(-8 {x} {y})"><rect x="{x - w / 2}" y="{y - size * .75}" width="{w}" height="{size * 1.5}" rx="8" fill="#FFFFFF" stroke="{col}" stroke-width="8"/>'
            + caps(x, y, t, size, col) + '</g>')


@b
def _r06(sh):
    o = room('#E9D7A8', WOOD, Y(.74)) + f'<rect x="{X(.06)}" y="{Y(.56)}" width="{X(.88)}" height="30" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>'
    o += doll(X(.3), Y(.56), 1.1, 'neutral') + doll(X(.5), Y(.56), 1.1, 'neutral') + doll(X(.7), Y(.56), 1.1, 'neutral')
    o += popin(sign(X(.5), Y(.14), 'STEIFF', size=56, fill='#F2EBDD'), wt(sh, 'Steiff'), (X(.5), Y(.14)))
    o += popin(sign(X(.5), Y(.25), 'GERMAN TOY MAKER', size=34, fill='#8DA1B1'), wt(sh, 'German'), (X(.5), Y(.25)))
    return S(sh, o, 'pan')


@b
def _r07(sh):
    easel = (f'<path d="M{X(.6)} {FY} L{X(.7)} {Y(.36)} L{X(.8)} {FY}" stroke="{WOOD}" stroke-width="10" fill="none"/>'
             f'<rect x="{X(.6)}" y="{Y(.38)}" width="{X(.2)}" height="{Y(.16)}" fill="#FBFAF6" stroke="{INK}" stroke-width="3"/><circle cx="{X(.7)}" cy="{Y(.46)}" r="30" fill="#3FA3B8"/>')
    o = room('#BFE0D6', WOOD, Y(.74)) + window(X(.08), Y(.14), 220, 240, 'sky') + easel + person(X(.42), FY + 20, P, expr='happy', arms='point_r', look=5, **GENE)
    o += f'<rect x="{X(.06)}" y="{Y(.6)}" width="150" height="20" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>' + doll(X(.06) + 75, Y(.6), 1.0, 'smug')
    o += popin(sign(X(.5), Y(.1), 'ARTIST', size=40), wt(sh, 'artist'), (X(.5), Y(.1)))
    return S(sh, o, 'push')


@b
def _r08(sh):
    st, en, d = span(sh)
    house, wins = turret_house(X(.5), FY, 1.15)
    o = key_west(day=False) + house
    n = len(wins)
    for i, (wx, wy) in enumerate(wins):
        t0 = d * i / n
        o += G(doll(wx, wy, .32, 'smug'), [[0, {'o': 0}], [max(0.01, t0), {'o': 0}, 'h'], [t0 + .01, {'o': 1}, 'h'], [t0 + d / n, {'o': 1}], [t0 + d / n + .01, {'o': 0 if i < n - 1 else 1}, 'h']])
    o += person(X(.14), FY + 60, P * .75, expr='shocked', look=5, **dict(skin='white', suit='green', hair='bun', hair_col='brown', tie=None, lapels=False))
    o += caption(sh, 'Neighbors claimed...', .1)
    return S(sh, o, 'push', 1.06)


@b
def _r09(sh):
    o = ceiling_room(False) + person(X(.36), FY + 20, P, expr='surprised', look=5, arms='hold', **MYRTLE) + doll(X(.72), FY + 20, 1.5, 'smug', look=-4)
    o += lab(sh, X(.36), Y(.14), 'Myrtle Reuter', (X(.36), FY + 20 - 300 * P), wt(sh, 'Myrtle'))
    o += boxpop(sh, X(.7), Y(.3), '1974', '1974', fill='#5E6B78', size=52)
    return S(sh, o, 'push')


@b
def _r10(sh):
    o = museum_wall('#C9D6DE') + person(X(.3), FY + 20, P, expr='worried', arms='present', look=5, **MYRTLE) + gift_box(X(.5), FY - 150, 1.1, '#8A6A4A')
    o += person(X(.74), FY + 20, P, expr='surprised', flip=True, look=-5, arms='hold', **CURATOR)
    o += boxpop(sh, X(.5), Y(.14), '1994', '1994', fill='#5E6B78', size=56)
    o += gbub(sh, X(.4), Y(.28), 'basically: He moves\non his own.', (X(.3), Y(.42)), t0=wt(sh, 'She'))
    return S(sh, o, 'push')


@b
def _r11(sh):
    o = fort() + popin(sign(X(.5), Y(.16), 'FORT EAST MARTELLO', size=42, fill='#F2EBDD'), wt(sh, 'Fort'), (X(.5), Y(.16)))
    o += boxpop(sh, X(.5), Y(.3), 'ONE RULE', 'rule', fill=RED, size=50)
    return S(sh, o, 'pull')


@b
def _r12(sh):
    cam = '<rect x="-34" y="-24" width="68" height="46" rx="6" fill="#2B2C30" stroke="#161616" stroke-width="3"/><circle cx="4" cy="0" r="14" fill="#6E8AA0" stroke="#161616" stroke-width="3"/>'
    cam = '<g transform="translate(0 -112)">' + cam + '</g>'
    return t_close(sh, dict(TOURIST, expr='happy', arms='hold', extras=cam), 'Robert, may I\ntake your picture?', True, museum_wall(), s=2.6)


@b
def _r13(sh):
    t = wt(sh, 'broke')
    camera = g(X(.32), Y(.42), 2.2, '<rect x="-60" y="-40" width="120" height="80" rx="10" fill="#2B2C30" stroke="#161616" stroke-width="4"/><circle cx="6" cy="0" r="26" fill="#6E8AA0" stroke="#161616" stroke-width="4"/><rect x="-46" y="-56" width="30" height="16" fill="#2B2C30" stroke="#161616" stroke-width="3"/>')
    spark = ''.join(f'<path d="M{X(.32) + dx} {Y(.3) + dy} l12 -20 l-4 16 l14 -6" stroke="#F2C230" stroke-width="5" fill="none"/>' for dx, dy in ((-80, 0), (60, -20), (100, 40)))
    photo = (f'<rect x="{X(.56)}" y="{Y(.48)}" width="240" height="280" fill="#FBFAF6" stroke="{INK}" stroke-width="4"/>'
             f'<rect x="{X(.56) + 20}" y="{Y(.48) + 20}" width="200" height="200" fill="#2A2630"/>'
             + ''.join(f'<path d="M{X(.56) + 20} {Y(.48) + 40 + k * 30} L{X(.56) + 220} {Y(.48) + 30 + k * 30}" stroke="#8A8A8A" stroke-width="5" opacity=".6"/>' for k in range(6)))
    o = museum_wall('#4E4058') + camera + G(spark, pop(t)) + popin(photo, wt(sh, 'photos'), (X(.68), Y(.6)))
    o += caption(sh, 'Some say...', .1)
    fx('click', sh, t, .7)
    return S(sh, o, 'push', 1.06)


@b
def _r14(sh):
    o = museum_wall() + glass_case(X(.5), Y(.66), 1.3) + letters_wall(sh, 10, .1)
    o += popin(sign(X(.5), Y(.07), 'SORRY, ROBERT', size=44, fill='#FBFAF6'), wt(sh, 'Sorry'), (X(.5), Y(.07)))
    return S(sh, o, 'push', 1.06)


@b
def _r15(sh):
    o = museum_wall() + glass_case(X(.5), Y(.6), 1.3)
    o += ''.join(letter(X(.12) + (i % 6) * 100, Y(.7) - (i // 6) * 30, (i * 13) % 30 - 15) for i in range(18))
    o += boxpop(sh, X(.5), Y(.12), '100+ YEARS OLD', 'hundred', fill='#5E6B78', size=44)
    o += boxpop(sh, X(.5), Y(.22), 'MORE MAIL THAN YOU', 'mail', fill=RED, size=40)
    return S(sh, o, 'push', 1.06)


@b
def _r16(sh):
    o = host_up(sh)
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=48, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    o += popin(sign(X(.5), Y(.24), 'ASK FIRST', size=40, fill='#F2EBDD'), wt(sh, 'ask'), (X(.5), Y(.24)))
    return S(sh, o)
