"""Short: The Edinburgh (South Bridge) Vaults. Generic Georgian bridge and stone vaults; real people as generic cast with labels.
Ghost tales framed as tour stories; nothing graphic."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from shotlib import *

STONE, STONE_D, DARK = '#B8AE9C', '#9A8F7C', '#2A2622'
COBBLER = dict(skin='white', suit='brown', hair='bald', hair_col='grey', moustache='grey', tie=None, lapels=False,
               extras='<path d="M-30 -140 H30 V-60 H-30 Z" fill="#C9B08A" stroke="#161616" stroke-width="2.4"/>')
KEEPER = dict(skin='white', suit='maroon', hair='curly', hair_col='auburn', tie=None, lapels=False, beard='auburn')
MOTHER = dict(skin='white', suit='grey', hair='bun', hair_col='brown', tie=None, lapels=False)
CHILD = dict(skin='white', suit='olive', hair='spiky', hair_col='brown', tie=None, lapels=False)
GAMBLER = dict(skin='white', suit='black', hair='side', hair_col='dark', tie=RED, hat='top')
CRIER = dict(skin='white', suit='navy', hair='none', tie=None, lapels=False, hat='bowler', hat_col='#2B2C30', moustache='brown')
ROWAN = dict(skin='peach', suit=('#2F4A7A', '#233A61'), hair='buzz', hair_col='dark', tie=None, lapels=False,
             extras='<path d="M-44 -118 H44 M-44 -96 H44" stroke="#FFFFFF" stroke-width="8"/>')      # rugby-shirt hoops = his cue
SCI = dict(skin='white', suit='labcoat', hair='curly', hair_col='brown', glasses=True, tie='#3E6FA8')
VIS1 = dict(skin='white', suit='teal', hair='long', hair_col='blonde', tie=None, lapels=False)
VIS2 = dict(skin='white', suit='orange', hair='swoop', hair_col='dark', tie=None, lapels=False)


def vault(night=True, lamp_x=None, cracks=False):
    """Inside one barrel-vaulted stone room: arched ceiling, rough stone walls, flagstone floor."""
    hz = Y(.66)
    o = [fill_bg(DARK)]
    o.append(f'<path d="M-200 {hz} V{Y(.3)} Q{X(.5)} {Y(-.02)} {W() + 200} {Y(.3)} V{hz} Z" fill="{STONE_D if night else STONE}" stroke="{INK}" stroke-width="{LW2}"/>')
    for r in range(8):
        for c in range(6):
            x = -40 + c * 150 + (75 if r % 2 else 0); y = Y(.3) + r * 60
            if y < hz - 20: o.append(f'<rect x="{x}" y="{y}" width="140" height="52" rx="10" fill="none" stroke="#7E7462" stroke-width="2.4"/>')
    for k in range(1, 5):
        o.append(f'<path d="M-200 {Y(.3) - k * 10} Q{X(.5)} {Y(-.02) + k * 50} {W() + 200} {Y(.3) - k * 10}" fill="none" stroke="#7E7462" stroke-width="2.4"/>')
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#5A5248"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>')
    o += [f'<path d="M{x} {hz} L{x - 60} {H()}" stroke="#463F37" stroke-width="3"/>' for x in range(0, int(W()) + 100, 140)]
    if lamp_x is not None:
        o.append(f'<ellipse cx="{lamp_x}" cy="{Y(.36)}" rx="220" ry="240" fill="#F2C96B" opacity=".16"/>'
                 f'<path d="M{lamp_x} {Y(.4)} q-14 -22 0 -40 q14 18 0 40" fill="#F2B84A" stroke="{INK}" stroke-width="2"/>'
                 f'<rect x="{lamp_x - 22}" y="{Y(.4)}" width="44" height="18" rx="6" fill="#6B5B4A" stroke="{INK}" stroke-width="2.6"/>')
    if night: o.append(overlay_dark(.2))
    return ''.join(o)


def bridge(cx, deck_y, s=1, n=7, rooms=False, lit=()):
    """Stone bridge with tall arches; buildings stand on top. rooms=True shows rooms built into the arches."""
    w = 110 * s
    o = []
    x0 = cx - n * w / 2
    o.append(f'<rect x="{x0 - 20}" y="{deck_y}" width="{n * w + 40}" height="{Y(.36)}" fill="{STONE}" stroke="{INK}" stroke-width="{LW2}"/>')
    for i in range(n):
        ax = x0 + i * w + 12
        fill = '#3B4A5A' if not rooms else ('#F2C96B' if i in lit else '#2A2622')
        o.append(f'<path d="M{ax} {deck_y + Y(.36)} V{deck_y + 90} Q{ax + (w - 24) / 2} {deck_y + 30} {ax + w - 24} {deck_y + 90} V{deck_y + Y(.36)} Z" fill="{fill}" stroke="{INK}" stroke-width="3"/>')
        if rooms:
            for fy in (deck_y + 150, deck_y + 260):
                o.append(f'<path d="M{ax} {fy} H{ax + w - 24}" stroke="#7E7462" stroke-width="5"/>')
    return ''.join(o)


def bridge_scene(rooms=False, lit=(), n=7):
    deck = Y(.3)
    o = [fill_bg('#B9C9D6'), cloud(X(.2), Y(.06), .8)]
    o.append(buildings(deck, -60, W() + 60, seed=8, palette=('#B7A88E', '#A89A80', '#C4B79E'), hmin=.35, hmax=.6))
    o.append(bridge(X(.5), deck, 1, n, rooms, lit))
    o.append(f'<rect x="-200" y="{deck - 10}" width="{W() + 400}" height="14" fill="#8A8172" stroke="{INK}" stroke-width="2.4"/>')
    o.append(f'<rect x="-200" y="{deck + Y(.36)}" width="{W() + 400}" height="{H()}" fill="#6E6658"/><path d="M-200 {deck + Y(.36)} H{W() + 200}" stroke="{INK}" stroke-width="3"/>')
    return ''.join(o)


def cutaway(sh):
    """Street on top, the bridge's dark rooms underneath."""
    road = Y(.3)
    o = [fill_bg('#B9C9D6'), buildings(road, -60, W() + 60, seed=4, palette=('#B7A88E', '#A89A80', '#C4B79E'), hmin=.4, hmax=.65)]
    o.append(f'<rect x="-200" y="{road}" width="{W() + 400}" height="{H()}" fill="{STONE_D}" stroke="{INK}" stroke-width="{LW2}"/>')
    o.append(f'<rect x="-200" y="{road}" width="{W() + 400}" height="22" fill="#6E6658" stroke="{INK}" stroke-width="3"/>')
    k = 0
    for r, y in enumerate((Y(.38), Y(.5), Y(.62))):
        for c in range(4):
            x = 30 + c * 172 + (40 if r % 2 else 0)
            t = .4 + k * .12; k += 1
            room_ = f'<path d="M{x} {y + 110} V{y + 40} Q{x + 65} {y - 10} {x + 130} {y + 40} V{y + 110} Z" fill="#161412" stroke="{INK}" stroke-width="3"/>'
            o.append(room_ + G(f'<path d="M{x} {y + 110} V{y + 40} Q{x + 65} {y - 10} {x + 130} {y + 40} V{y + 110} Z" fill="#F2C96B" opacity=".55"/>', fade(t, .2)))
    return ''.join(o)


def boxw(sh, x, y, t, word, fill='#5E6B78', size=48):
    tt = wt(sh, word); fx('pop', sh, tt)
    return popin(price_box(x, y, t, fill=fill, size=size), tt, (x, y))


def stamp(x, y, t, col=RED, size=60, w=380):
    return (f'<g transform="rotate(-12 {x} {y})"><rect x="{x - w / 2}" y="{y - 50}" width="{w}" height="100" rx="8" fill="#FFFFFF" opacity=".85"/>'
            f'<rect x="{x - w / 2}" y="{y - 50}" width="{w}" height="100" rx="8" fill="none" stroke="{col}" stroke-width="9"/>' + caps(x, y, t, size, col) + '</g>')


def walkers(d):
    gy = Y(.3) - 4
    return (G(extra(X(.15), gy, .45, 'grey', 'navy', walk=(0, d)), [[0, {'tx': -40}], [d, {'tx': 120}, 'l']])
            + G(extra(X(.8), gy, .45, 'grey', 'brown', hat='bowler', flip=True, walk=(0, d)), [[0, {'tx': 40}], [d, {'tx': -140}, 'l']]))


@b
def _v01(sh):
    st, en, d = span(sh)
    o = cutaway(sh) + walkers(d) + boxw(sh, X(.5), Y(.12), 'ABOUT 120 ROOMS', 'hundred', RED, 46)
    return S(sh, o, 'push', 1.05, o=(X(.5), Y(.5)))


@b
def _v02(sh): return t_place(sh, bridge_scene(), 'Edinburgh, 1788.')


@b
def _v03(sh):
    lit = (1, 3, 5)
    o = bridge_scene(rooms=True, lit=lit, n=6) + boxw(sh, X(.5), Y(.12), '19 ARCHES', 'Nineteen', '#5E6B78', 50)
    o += popin(sign(X(.5), Y(.74), 'ROOMS INSIDE', size=36, fill='#F2EEE4'), wt(sh, 'rooms'), (X(.5), Y(.74)))
    return S(sh, o, 'pull')


@b
def _v04(sh):
    o = vault(False, lamp_x=X(.5))
    o += person(X(.27), FY + 40, P, expr='happy', look=4, arms='hold', **COBBLER) + person(X(.74), FY + 40, P, expr='grin', look=-4, arms='present', flip=True, **KEEPER)
    o += popin(sign(X(.27), Y(.2), 'COBBLER', size=34, fill=GOLD), wt(sh, 'cobblers'), (X(.27), Y(.2)))
    o += popin(sign(X(.74), Y(.13), 'TAVERN', size=34, fill=GOLD), wt(sh, 'Taverns'), (X(.74), Y(.13)))
    o += popin(barrel_(X(.9), FY + 40), wt(sh, 'storerooms'), (X(.9), FY))
    return S(sh, o, 'pan')


def barrel_(x, y, s=1.3):
    return g(x, y, s, f'<path d="M-30 0 Q-40 -40 -30 -80 H30 Q40 -40 30 0 Z" fill="#9C6A3A" stroke="{INK}" stroke-width="3"/><path d="M-36 -22 H36 M-36 -58 H36" stroke="#4A4A4A" stroke-width="5"/>')


def drips(sh, xs, y0, y1, t0=.2, period=.9):
    st, en, d = span(sh)
    o = ''
    for i, x in enumerate(xs):
        t = t0 + i * .3
        keys = []
        while t < d:
            keys += [[round(t, 3), {'ty': 0, 'o': 1}], [round(t + period * .8, 3), {'ty': y1 - y0, 'o': 1}, 'i'], [round(t + period * .8 + .01, 3), {'o': 0}, 'h']]
            t += period
        if keys:
            o += G(f'<path d="M{x} {y0} q-10 18 0 26 q10 -8 0 -26" fill="#8FD0F0" stroke="{INK}" stroke-width="2"/>', [[0, {'o': 0}]] + keys)
    return o


@b
def _v05(sh):
    t = wt(sh, 'never')
    o = vault(True, lamp_x=X(.8)) + person(X(.4), FY + 40, P * 1.05, expr='worried', look=-2, arms='shrug', **COBBLER)
    o += drips(sh, (X(.38), X(.6), X(.2)), Y(.12), FY + 40 - 300 * P)
    o += popin(stamp(X(.5), Y(.2), 'NOT\nWATERPROOFED', RED, 40, 400), t, (X(.5), Y(.2))); fx('thud', sh, t, .7)
    return S(sh, o, 'push', 1.05)


@b
def _v06(sh):
    st, en, d = span(sh)
    o = vault(True) + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="16" fill="#5C7E96" opacity=".8"/>' for x, y, rx in ((X(.3), Y(.7), 120), (X(.7), Y(.76), 160), (X(.5), Y(.86), 100)))
    o += drips(sh, (X(.3), X(.7)), Y(.12), Y(.68))
    o += G(person(X(.6), FY + 40, P, expr='sad', look=-5, arms='hold', walk=(0, d), flip=True, extras=g(0, -100, .7, '<rect x="-50" y="-40" width="100" height="70" fill="#C9A06A" stroke="#161616" stroke-width="3"/>'),
                  **{k: v for k, v in COBBLER.items() if k != 'extras'}), [[0, {'tx': 0}], [d, {'tx': -X(.5)}, 'l']])
    o += boxw(sh, X(.5), Y(.12), '1795', '1795', '#5E6B78', 56)
    return S(sh, o, 'push', 1.04)


@b
def _v07(sh):
    o = vault(True, lamp_x=X(.5))
    o += crowd(-40, W() + 40, FY + 120, 2, 1.1, seed=5, tones=('#6E6E77', '#7E7E86', '#5E5E66'))
    o += person(X(.3), FY + 60, P * .95, expr='sad', look=4, **MOTHER) + person(X(.55), FY + 70, P * .7, expr='worried', **CHILD) + person(X(.78), FY + 60, P * .95, expr='sad', look=-4, flip=True, **dict(KEEPER, suit='grey'))
    o += popin(sign(X(.5), Y(.12), 'ONE ROOM', size=40, fill='#F2EEE4'), wt(sh, 'one'), (X(.5), Y(.12)))
    return S(sh, o, 'push', 1.05)


def still(x, y, s=1):
    return g(x, y, s, f'<ellipse cx="0" cy="-70" rx="70" ry="70" fill="#C97A3A" stroke="{INK}" stroke-width="4"/><path d="M-20 -136 V-170 Q0 -190 40 -170 L130 -120" fill="none" stroke="#C97A3A" stroke-width="14"/>'
                      f'<path d="M-20 -136 V-170 Q0 -190 40 -170 L130 -120" fill="none" stroke="{INK}" stroke-width="2"/><rect x="110" y="-120" width="50" height="120" rx="8" fill="#8A6440" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M-60 0 Q0 -30 60 0" fill="#E2703A" stroke="{INK}" stroke-width="2"/>')


@b
def _v08(sh):
    t1, t2 = wt(sh, 'gambling'), wt(sh, 'whisky')
    o = vault(True, lamp_x=X(.3))
    o += popin(person(X(.25), FY + 10, P * .9, expr='smug', look=4, **GAMBLER) + f'<rect x="{X(.05)}" y="{FY - 110}" width="{X(.45)}" height="30" fill="#2F5A3A" stroke="{INK}" stroke-width="3"/>'
               + f'<rect x="{X(.2)}" y="{FY - 140}" width="30" height="30" rx="5" fill="#FFF" stroke="{INK}" stroke-width="2.4"/><rect x="{X(.28)}" y="{FY - 136}" width="30" height="30" rx="5" fill="#FFF" stroke="{INK}" stroke-width="2.4"/>', t1, (X(.25), FY))
    o += popin(still(X(.72), FY + 30, 1.2), t2, (X(.72), FY))
    o += boxw(sh, X(.5), Y(.12), '1815', '1815', '#5E6B78', 56)
    return S(sh, o, 'push', 1.05)


@b
def _v09(sh):
    ln = line(sh)
    s = P * 1.25
    hx, hy = X(.5), Y(.5)
    o = bridge_scene() + person(hx, feet_for(hy, s), s, expr='happy', arms='up', talk=(ln['t0'], ln['t1']), **CRIER)
    o += newspaper(X(.5), Y(.66), 380, 230, 'WHISKY UNDER\nTHE BRIDGE', '', '', rot=-4, masthead='EVENING COURANT, 1815')
    o += say(X(.5), Y(.16), 'A private distillery,\nof considerable extent,\nunder the arch of\nthe South Bridge!', 44, to=(hx, hy - 60 * s), kf=appear(ln['t0']))
    fx('paper', sh, .1, .7)
    return S(sh, o, 'push', 1.05)


@b
def _v11(sh):
    st, en, d = span(sh)
    o = vault(True)
    rub = ''.join(f'<circle cx="{X(.5) + math.cos(i * 1.7) * 220 * (i / 40):.0f}" cy="{Y(.62) - (i % 7) * 30:.0f}" r="{18 + (i % 4) * 8}" fill="#8A8172" stroke="{INK}" stroke-width="2.4"/>' for i in range(40))
    o += G(rub, [[0, {'ty': -Y(.6)}], [d * .45, {'ty': 0}, 'o']])
    bricks = ''.join(f'<rect x="{-40 + c * 100 + (50 if r % 2 else 0)}" y="{Y(.66) - (r + 1) * 46}" width="96" height="44" fill="#9C5A3E" stroke="{INK}" stroke-width="2.4"/>' for r in range(15) for c in range(9))
    o += G(bricks, [[0, {'o': 0}], [d * .55, {'o': 0}], [d * .7, {'o': 1}]])
    o += boxw(sh, X(.5), Y(.12), 'SEALED', 'sealed', RED, 52)
    fx('thud', sh, d * .3, .6)
    return S(sh, o, 'push', 1.04)


@b
def _v12(sh):
    t = wt(sh, 'dug')
    o = vault(True)
    o += ''.join(f'<circle cx="{x}" cy="{Y(.64) - k * 34}" r="{30 - k * 3}" fill="#8A8172" stroke="{INK}" stroke-width="2.4"/>' for k in range(5) for x in (X(.78) + k * 12, X(.9) - k * 8))
    beam = f'<path d="M{X(.44)} {Y(.4)} L{X(.95)} {Y(.25)} L{X(.95)} {Y(.55)} Z" fill="#FFF3B0" opacity=".35"/>'
    shovel = '<path d="M-60 -110 L60 -10" stroke="#6B452E" stroke-width="8"/><path d="M50 -24 L80 0 L60 20 L36 -6 Z" fill="#9AA3AD" stroke="#161616" stroke-width="3"/>'
    o += beam + G(person(X(.36), FY + 40, P * 1.1, expr='determined', look=5, arms='hold', **{k: v for k, v in ROWAN.items() if k != 'extras'} | {'extras': ROWAN['extras'] + shovel}), wiggle(t, t + 2.5, 3, .5), (X(.36), FY))
    o += label(sh, X(.5), Y(.12), 'Norrie Rowan,\nformer rugby player', (X(.36), FY + 40 - 330 * P), .3)
    o += boxw(sh, X(.72), Y(.72), '1980s', '1980s', '#5E6B78', 48)
    return S(sh, o, 'push', 1.05)


def ghost_boy(x, y, s=1, op=.6):
    p = person(0, 0, 1, skin=GHOST_SKIN, suit=GHOST_SUIT, hair='spiky', hair_col='#E4ECF0', tie=None, lapels=False, expr='happy', arms='point_r')
    return f'<g transform="translate({x} {y}) scale({s})" opacity="{op}"><ellipse cx="0" cy="-130" rx="90" ry="160" fill="#BFE6FF" opacity=".2"/>{p}</g>'


def boot(x, y, s=1):
    return g(x, y, s, f'<path d="M-20 -80 H20 V-20 H60 Q70 0 50 6 H-20 Z" fill="#3A2A22" stroke="#F2EEE4" stroke-width="3"/>')


@b
def _v13(sh):
    t1, t2 = wt(sh, 'boy'), wt(sh, 'Boots')
    o = vault(True, lamp_x=X(.2))
    candle = '<rect x="60" y="-150" width="12" height="30" fill="#F4EFE2" stroke="#161616" stroke-width="2"/><path d="M66 -150 q-8 -14 0 -24 q8 10 0 24" fill="#F2B84A"/>'
    o += person(X(.22), FY + 40, P * .95, expr='worried', look=4, arms='present', extras=candle, **VIS1)
    o += person(X(.5), FY + 50, P * .95, expr='shocked', look=-4, **VIS2)
    o += G(ghost_boy(X(.78), FY + 50, P * .7, .65), fade(t1, .4))
    o += G(boot(X(.3), Y(.24), 1.2) + boot(X(.48), Y(.2), 1.2), pop(t2), (X(.4), Y(.2))) + G(caps(X(.72), Y(.2), 'MR BOOTS', 40, '#FFFFFF'), pop(t2 + .2), (X(.72), Y(.2)))
    o += G(caps(X(.72), Y(.3), 'THE TALE GOES', 34, '#FFFFFF'), fade(t1, .3))
    fx('pop', sh, t2)
    return S(sh, o, 'push', 1.05)


@b
def _v14(sh):
    t = wt(sh, 'strange')
    o = info_bg()
    for x, lab, n in ((X(.27), 'HAUNTED\nNAME', 5), (X(.73), 'NO\nREPUTATION', 1)):
        o += f'<path d="M{x - 110} {Y(.62)} V{Y(.3)} Q{x} {Y(.2)} {x + 110} {Y(.3)} V{Y(.62)} Z" fill="#2A2622" stroke="{INK}" stroke-width="4"/>' + caps(x, Y(.66), lab, 28, INK)
        o += ''.join(G(mark(x - 60 + (i % 3) * 60, Y(.36) + (i // 3) * 70, True, 1.2), pop(t + i * .2), (x, Y(.4))) for i in range(n))
    o += person(X(.5), Y(.98), P * .8, expr='surprised', arms='hold', **SCI)
    o += boxw(sh, X(.5), Y(.12), '2003 STUDY', '2003', '#5E6B78', 50)
    return S(sh, o, 'push', 1.04)


@b
def _v16(sh):
    o = host_wall() + host(X(.5), H() * 1.15, 2.6, expr='grin', arms='up', talk=(line(sh)['t0'], line(sh)['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)
