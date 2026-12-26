"""Short: The SS Ourang Medan (legend; the ship may never have existed). Generic freighters, no real flags or emblems.
Deaths stay off screen: only empty decks and shocked faces."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'mary-celeste'))
from shotlib import *
from mary_celeste_shots import sailor_cap, captain_cap, waves, deck, SEA, SEA_D

RADIO = dict(skin='white', suit='olive', hair='side', hair_col='dark', tie=None, lapels=False,
             extras='<path d="M-50 -230 Q0 -290 50 -230" fill="none" stroke="#2B2B2E" stroke-width="7"/><rect x="-60" y="-218" width="18" height="34" rx="6" fill="#2B2B2E"/><rect x="42" y="-218" width="18" height="34" rx="6" fill="#2B2B2E"/>')
BOARD1 = dict(skin='peach', suit='blue', hair='none', tie=None, lapels=False, extras=sailor_cap())
BOARD2 = dict(skin='white', suit='teal', hair='none', tie=None, lapels=False, moustache='brown', extras=sailor_cap('#C9D6DF'))
OFFICER = dict(skin='white', suit='navy', hair='side', hair_col='grey', beard='grey', tie=None, shirt='#F4F1EA', extras=captain_cap())
RESEARCH = dict(skin='white', suit='grey', hair='curly', hair_col='brown', glasses=True, tie='#3E6FA8')
SCHERLI = dict(skin='white', suit='brown', hair='swoop', hair_col='black', moustache='black', tie='#2F3D5C')       # 1940s writer, moustache cue


def freighter(x, y, s=1, name='OURANG MEDAN', smoke=False, col='#3A3F48'):
    """Generic 1940s cargo steamer, side view; (x, y) = waterline centre."""
    o = [f'<path d="M-300 -80 L290 -80 L250 20 L-270 20 Z" fill="{col}" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>',
         f'<path d="M-296 -66 H286" stroke="#B5563E" stroke-width="10"/><path d="M-270 10 H250" stroke="#8C3A2E" stroke-width="14"/>',
         f'<rect x="-60" y="-170" width="150" height="90" fill="#E8E2D4" stroke="{INK}" stroke-width="3"/>',
         ''.join(f'<circle cx="{cx}" cy="-130" r="9" fill="#3E4656" stroke="{INK}" stroke-width="2"/>' for cx in (-36, -6, 24, 54)),
         f'<rect x="-40" y="-205" width="100" height="35" fill="#E8E2D4" stroke="{INK}" stroke-width="3"/>',
         f'<path d="M10 -205 L0 -290 H60 L52 -205 Z" fill="#2B2C30" stroke="{INK}" stroke-width="3"/><path d="M4 -265 H58" stroke="#C0392F" stroke-width="10"/>',
         f'<path d="M-200 -80 V-260 M200 -80 V-240" stroke="#5A4A3A" stroke-width="8"/><path d="M-200 -250 L-120 -80 M200 -230 L130 -80" stroke="{INK}" stroke-width="2"/>',
         f'<path d="M-260 -110 V-80 H-150 V-110 Z M150 -110 V-80 H260 V-110 Z" fill="#8A6440" stroke="{INK}" stroke-width="3"/>']
    if name: o.append(caps(-170, -40, name, 22, '#F2EEE4'))
    if smoke:
        o.append(''.join(f'<circle cx="{30 + k * 22}" cy="{-310 - k * 40}" r="{24 + k * 9}" fill="#55575C" opacity="{.8 - k * .1:.2f}" stroke="{INK}" stroke-width="2"/>' for k in range(5)))
    return g(x, y, s, ''.join(o))


def sea_scene(night=False, fog=False, hz=None):
    hz = hz or Y(.55)
    o = fill_bg('#1E2A44' if night else '#AFC9DA')
    o += (stars(50) if night else cloud(X(.2), Y(.1), .9) + cloud(X(.78), Y(.18), .7))
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#203A55" if night else SEA}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += waves(hz + 40) + waves(hz + 220)
    return o


def fog_layer(op=.55):
    return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="260" ry="70" fill="#D9E2E8" opacity="{op}"/>' for x, y in ((X(.1), Y(.5)), (X(.7), Y(.45)), (X(.4), Y(.62)), (X(.95), Y(.6))))


def boxw(sh, x, y, t, word, fill='#5E6B78', size=48):
    tt = wt(sh, word); fx('pop', sh, tt)
    return popin(price_box(x, y, t, fill=fill, size=size), tt, (x, y))


def stamp(x, y, t, col=RED, size=60, w=380):
    return (f'<g transform="rotate(-12 {x} {y})"><rect x="{x - w / 2}" y="{y - 50}" width="{w}" height="100" rx="8" fill="#FFFFFF" opacity=".88"/>'
            f'<rect x="{x - w / 2}" y="{y - 50}" width="{w}" height="100" rx="8" fill="none" stroke="{col}" stroke-width="9"/>' + caps(x, y, t, size, col) + '</g>')


def radio_waves(x, y, t, n=3, flip=False):
    o = ''
    for k in range(n):
        r = 40 + k * 34
        a = (f'<path d="M{x - r * (1 if not flip else -1) * .7:.0f} {y - r * .7:.0f} A{r} {r} 0 0 {0 if flip else 1} {x - r * (1 if not flip else -1) * .7:.0f} {y + r * .7:.0f}" '
             f'fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>')
        o += G(a, [[0, {'o': 0}], [t + k * .15, {'o': 0}], [t + k * .15 + .1, {'o': 1}]])
    return o


@b
def _o01(sh):
    t = wt(sh, 'Nobody')
    o = sea_scene(night=True) + f'<g opacity=".55">{freighter(X(.5), Y(.56), .9, name="")}</g>' + fog_layer()
    o += popin(caps(X(.5), Y(.32), '?', 200, '#FFFFFF', stroke=INK, sw=8), .3, (X(.5), Y(.32)))
    o += popin(stamp(X(.5), Y(.15), 'NO RECORD', RED, 60, 400), t, (X(.5), Y(.15))); fx('thud', sh, t, .8); fx('pop', sh, .3)
    return S(sh, o, 'push', 1.06)


@b
def _o02(sh):
    hz = Y(.55)
    land = f'<path d="M-200 {hz} Q{X(.2)} {hz - 120} {X(.45)} {hz - 60} Q{X(.6)} {hz - 30} {X(.7)} {hz} Z" fill="#5E8A4E" stroke="{INK}" stroke-width="3"/>'
    return t_place(sh, sea_scene() + land + freighter(X(.62), Y(.72), .6), 'Straits of Malacca, 1940s.')


@b
def _o03(sh):
    t = wt(sh, 'distress'); t2 = wt(sh, 'Ourang')
    o = sea_scene()
    o += freighter(X(.18), Y(.66), .38, name='', col='#5A4A3A') + freighter(X(.82), Y(.68), .38, name='', col='#3E5A6E')
    o += freighter(X(.5), Y(.76), .55, name='')
    o += radio_waves(X(.5), Y(.6), t) + radio_waves(X(.5), Y(.6), t, flip=True)
    o += popin(sign(X(.5), Y(.14), 'OURANG MEDAN', size=50, fill='#F2EEE4'), t2, (X(.5), Y(.14)))
    o += popin(caps(X(.5), Y(.26), 'S.O.S.', 60, RED, stroke='#FFFFFF', sw=6), t, (X(.5), Y(.26))); fx('ding', sh, t, .5)
    return S(sh, o, 'push', 1.05)


def radio_room():
    hz = Y(.66)
    o = room('#7C8A84', '#5A5248', hz, wainscot=Y(.5))
    o += ''.join(f'<circle cx="{x}" cy="{Y(.2)}" r="30" fill="#E8E2D4" stroke="{INK}" stroke-width="4"/>' for x in (X(.15), X(.85)))
    o += f'<rect x="{X(.05)}" y="{Y(.3)}" width="{X(.9)}" height="{Y(.16)}" rx="10" fill="#4A4F45" stroke="{INK}" stroke-width="{LW2}"/>'
    o += ''.join(f'<circle cx="{X(.12) + i * 90}" cy="{Y(.38)}" r="18" fill="#2B2C30" stroke="#E8E2D4" stroke-width="3"/>' for i in range(7))
    return o


@b
def _o04(sh):
    ln = line(sh)
    s = P * 1.2
    hx, hy = X(.5), Y(.56)
    o = radio_room() + person(hx, feet_for(hy, s), s, expr='worried', arms='hold', talk=(ln['t0'], ln['t1']), **RADIO)
    o += desk(hx, hy + 150, 600, 300) + g(hx + 60, hy + 150, 1.4, f'<rect x="-40" y="-14" width="80" height="14" fill="#6B452E" stroke="{INK}" stroke-width="2.4"/><path d="M-30 -14 L30 -26" stroke="#2B2C30" stroke-width="6"/><circle cx="30" cy="-26" r="7" fill="#2B2C30"/>')
    o += say(X(.5), Y(.13), 'All officers,\nincluding the captain,\ndead in chartroom\nand on the bridge.', 48, to=(hx, hy - 60 * s), kf=appear(ln['t0']))
    o += wtext(X(.5), Y(.7), 'the 1952 version', 34)
    return S(sh, o, 'push', 1.05, o=(hx, hy))


@b
def _o05(sh):
    t = wt(sh, 'I')
    tape = f'<rect x="-200" y="{Y(.42)}" width="{W() + 400}" height="110" fill="#F4EFE2" stroke="{INK}" stroke-width="4"/>'
    dots = ''.join(f'<rect x="{x}" y="{Y(.42) + 20}" width="{w}" height="14" rx="7" fill="{INK}"/>' for x, w in ((40, 14), (70, 40), (130, 14), (160, 14), (190, 40), (250, 14)))
    o = fill_bg('#161616') + tape + dots
    o += G(caps(X(.5), Y(.42) + 70, 'I  DIE', 72, RED), [[0, {'chars': 0}], [t, {'chars': 0}], [t + .6, {'chars': 1}, 'l']])
    o += popin(caps(X(.5), Y(.24), 'THEN SILENCE', 46, '#FFFFFF'), wt(sh, 'two') if False else .9, (X(.5), Y(.24)))
    o += boxw(sh, X(.5), Y(.66), '2 LAST WORDS', 'two', '#5E6B78', 46)
    return S(sh, o, 'push', 1.08, o=(X(.5), Y(.46)))


@b
def _o06(sh):
    t1, t2 = wt(sh, 'wounds'), wt(sh, 'dog')
    o = deck() + person(X(.22), FY + 40, P, expr='shocked', look=4, **BOARD1) + person(X(.5), FY + 50, P, expr='shocked', look=0, **OFFICER) + person(X(.8), FY + 40, P, expr='shocked', look=-4, flip=True, **BOARD2)
    bowl = f'<ellipse cx="0" cy="0" rx="40" ry="14" fill="#B5563E" stroke="{INK}" stroke-width="3"/><path d="M-40 0 V-16 H40 V0" fill="#B5563E" stroke="{INK}" stroke-width="3"/>' + caps(0, -6, 'DOG', 16, '#FFFFFF')
    o += popin(g(X(.62), Y(.86), 1.4, bowl), t2, (X(.62), Y(.86)))
    o += popin(sign(X(.5), Y(.12), 'SILVER STAR CREW', size=34, fill='#F2EEE4'), wt(sh, 'Silver'), (X(.5), Y(.12)))
    o += boxw(sh, X(.5), Y(.23), 'NO WOUNDS', 'wounds', RED, 44)
    return S(sh, o, 'push', 1.05)


@b
def _o07(sh):
    st, en, d = span(sh)
    t = wt(sh, 'exploded')
    o = sea_scene() + G(freighter(X(.55), Y(.62), .7, smoke=True), [[0, {'o': 1}], [t + .2, {'o': 1}], [t + .6, {'o': .25}]])
    o += G(burst(X(.55), Y(.5), 170, '#F7B23C', 16) + burst(X(.55), Y(.5), 100, '#FFF1A8', 12), [[0, {'o': 0, 's': .3}], [t, {'o': 0, 's': .3}], [t + .05, {'o': 1}], [t + .35, {'s': 1.1}, 'b']], (X(.55), Y(.5)))
    o += G(caps(X(.5), Y(.2), 'BOOM', 110, '#FFFFFF', stroke=INK, sw=8), slam(t), (X(.5), Y(.2)))
    rowboat = (f'<path d="M-90 -20 H90 L70 10 H-70 Z" fill="#8A6440" stroke="{INK}" stroke-width="3"/>'
               + ''.join(person(x, -10, .35, expr='shocked', **BOARD1) for x in (-50, 0, 50)))
    o += G(g(X(.3), Y(.82), 1.3, rowboat), [[0, {'tx': 80}], [d, {'tx': -60}, 'l']])
    o += popin(sign(X(.78), Y(.34), 'CARGO HOLD', size=28, fill='#F2EEE4'), wt(sh, 'cargo'), (X(.78), Y(.34)))
    fx('boom', sh, t, .9)
    return S(sh, o, 'push', 1.05)


def crate(x, y, lab, col='#B98A52'):
    return (f'<rect x="{x - 110}" y="{y - 90}" width="220" height="170" fill="{col}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{x - 110} {y - 90} L{x + 110} {y + 80} M{x + 110} {y - 90} L{x - 110} {y + 80}" stroke="#8A6440" stroke-width="6"/>'
            + f'<rect x="{x - 100}" y="{y - 30}" width="200" height="56" fill="#F4EFE2" stroke="{INK}" stroke-width="2.4"/>' + caps(x, y - 2, lab, 30))


@b
def _o08(sh):
    o = info_bg()
    for (x, y, lab, w) in ((X(.5), Y(.2), 'NERVE GAS?', 'nerve'), (X(.5), Y(.42), 'CHEMICALS?', 'chemicals'), (X(.5), Y(.64), 'BOILER FIRE?', 'boiler')):
        tt = wt(sh, w); fx('thud', sh, tt, .5)
        o += G(crate(x, y, lab), slide(tt, 0, -120, .3), (x, y))
    return S(sh, o, 'push', 1.04)


@b
def _o09(sh):
    t = wt(sh, 'No')
    o = room('#D9C7A8', WOOD, FY - 110, wainscot=Y(.45)) + bookshelf(-20, Y(.06), 230, Y(.42), 3) + bookshelf(W() - 210, Y(.06), 230, Y(.42), 6)
    o += person(X(.5), FY - 20, P, expr='surprised', arms='hold', **RESEARCH) + desk(X(.5), FY - 110, W() * .9, 220)
    book = (f'<rect x="{X(.5) - 200}" y="{FY - 190}" width="400" height="80" rx="6" fill="#2F4A6B" stroke="{INK}" stroke-width="4"/>'
            + caps(X(.5), FY - 150, "LLOYD'S REGISTER", 30, '#F2EEE4'))
    o += popin(book, wt(sh, 'Lloyd'), (X(.5), FY - 150))
    o += popin(sign(X(.5), Y(.13), 'DUTCH SHIPPING LISTS', size=32, fill='#F2EEE4'), wt(sh, 'Dutch'), (X(.5), Y(.13)))
    o += G(stamp(X(.5), Y(.28), 'NOT FOUND', RED, 64, 400), slam(t, 2), (X(.5), Y(.28))); fx('thud', sh, t + .12, .9)
    return S(sh, o, 'push', 1.05)


@b
def _o10(sh):
    t = wt(sh, 'no')
    o = fill_bg('#4A3324')
    o += f'<rect x="{X(.08)}" y="{Y(.24)}" width="{X(.84)}" height="{Y(.4)}" rx="8" fill="#6B2E2A" stroke="{INK}" stroke-width="4"/>'
    o += f'<rect x="{X(.1)}" y="{Y(.25)}" width="{X(.39)}" height="{Y(.38)}" fill="#FBFAF6" stroke="{INK}" stroke-width="3"/><rect x="{X(.51)}" y="{Y(.25)}" width="{X(.39)}" height="{Y(.38)}" fill="#FBFAF6" stroke="{INK}" stroke-width="3"/>'
    o += ''.join(f'<path d="M{X(.13)} {Y(.3) + i * 34} H{X(.46)}" stroke="#555" stroke-width="2.4"/>' for i in range(12))
    o += caps(X(.7), Y(.3), 'RESCUES:', 30)
    o += popin(sign(X(.5), Y(.13), 'SILVER STAR LOG', size=40, fill=GOLD), wt(sh, 'Silver'), (X(.5), Y(.13)))
    o += G(stamp(X(.7), Y(.45), 'NONE', RED, 60, 240), slam(t, 2), (X(.7), Y(.45))); fx('thud', sh, t + .12, .9)
    o += popin(mark(X(.25), Y(.7), True, 2), wt(sh, 'real'), (X(.25), Y(.7))) + popin(caps(X(.5), Y(.7), 'REAL SHIP', 40, '#FFFFFF'), wt(sh, 'real'), (X(.5), Y(.7)))
    return S(sh, o, 'push', 1.05, o=(X(.6), Y(.45)))


@b
def _o11(sh):
    t = wt(sh, '1940')
    o = room('#C9B48C', WOOD, FY - 110, wainscot=Y(.46)) + person(X(.5), FY - 20, P, expr='smug', arms='hold', **SCHERLI) + desk(X(.5), FY - 110, W() * .9, 220)
    o += g(X(.5), FY - 110, 1.3, f'<rect x="-80" y="-50" width="160" height="50" rx="8" fill="#2B2C30" stroke="{INK}" stroke-width="3"/><rect x="-50" y="-90" width="100" height="44" fill="#FBFAF6" stroke="{INK}" stroke-width="2"/>')
    o += label(sh, X(.5), Y(.12), 'Silvio Scherli', (X(.5), FY - 20 - 300 * P), wt(sh, 'Silvio'))
    o += G(newspaper(X(.78), Y(.66), 260, 300, 'IL MISTERO\nDELL OURANG\nMEDAN', '', '', rot=8, masthead='TRIESTE, 1940'), pop(t, .3), (X(.78), Y(.66)))
    o += boxw(sh, X(.2), Y(.3), '1940', '1940', '#5E6B78', 56)
    return S(sh, o, 'push', 1.05)


def map_bg():
    o = fill_bg('#7FB3D5')
    o += f'<path d="{blob(X(.25), Y(.3), 160, 110, seed=3)}" fill="#C9B98A" stroke="{INK}" stroke-width="3"/>'
    o += f'<path d="{blob(X(.15), Y(.5), 90, 160, seed=5)}" fill="#C9B98A" stroke="{INK}" stroke-width="3"/>'
    o += f'<path d="{blob(X(.75), Y(.62), 70, 40, seed=8)}" fill="#C9B98A" stroke="{INK}" stroke-width="3"/>'
    o += f'<path d="{blob(X(.88), Y(.56), 40, 26, seed=9)}" fill="#C9B98A" stroke="{INK}" stroke-width="3"/>'
    return o


def pin(x, y, col=RED):
    return f'<path d="M{x} {y} C{x - 30} {y - 40} {x - 26} {y - 70} {x} {y - 70} C{x + 26} {y - 70} {x + 30} {y - 40} {x} {y} Z" fill="{col}" stroke="{INK}" stroke-width="3"/><circle cx="{x}" cy="{y - 48}" r="9" fill="#FFF"/>'


@b
def _o12(sh):
    t = wt(sh, 'somewhere')
    t2 = wt(sh, 'Solomon')
    a, bb = (X(.25), Y(.5)), (X(.78), Y(.56))
    o = map_bg() + caps(X(.3), Y(.6), 'MALACCA', 30, INK)
    o += G(pin(*a), [[0, {'o': 1}], [t, {'o': 1}], [t + .2, {'o': .25}]])
    o += G(f'<path d="M{a[0]} {a[1] - 30} Q{X(.5)} {Y(.2)} {bb[0]} {bb[1] - 30}" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-dasharray="14 12"/>', draw(t, .6))
    o += G(pin(*bb, GREEN), pop(t + .6), bb)
    o += popin(caps(X(.72), Y(.7), 'SOLOMON\nISLANDS', 34, INK), t2, (X(.72), Y(.7)))
    o += popin(sign(X(.5), Y(.12), '1940 VERSION', size=40, fill='#F2EEE4'), .2, (X(.5), Y(.12)))
    fx('whoosh', sh, t, .5)
    return S(sh, o, 'push', 1.04)


@b
def _o14(sh):
    o = host_wall() + host(X(.5), H() * 1.15, 2.6, expr='grin', arms='up', talk=(line(sh)['t0'], line(sh)['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)
