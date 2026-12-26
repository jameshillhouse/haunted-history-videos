"""Short: Hampton Court's Haunted Gallery (legend). Generic Tudor palace, no real emblems; real people as generic cast with labels.
Reuses the Tower of London story's Henry VIII, French hood, crown and keep."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'tower-of-london'))
from shotlib import *
from tower_shots import french_hood, crown, HENRY, HIST, tower_scene, stamp

BRICK, BRICK_D, STONE = '#B5563E', '#934331', '#E4DDCC'

CATH = dict(skin='peach', suit=('#3F6B4A', '#2F5238'), hair='long', hair_col='auburn', tie=None, lapels=False, extras=french_hood('#2B2433', GOLD) + pearls())
CATH_Q = dict(CATH, extras=CATH['extras'] + crown(y=-262))
def halberd():
    return (f'<path d="M58 -40 V-330" stroke="{WOOD}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M58 -330 L80 -300 L58 -290 Z" fill="#9AA3AD" stroke="{INK}" stroke-width="3"/><path d="M58 -318 C30 -320 26 -290 40 -276 L58 -290 Z" fill="#9AA3AD" stroke="{INK}" stroke-width="3"/>')
def flat_cap(col='#1F1A22'):
    cy = HEAD_C
    return f'<ellipse cx="0" cy="{cy - 38}" rx="54" ry="14" fill="{col}" stroke="{INK}" stroke-width="3.4"/><path d="M-34 {cy - 44} C-30 {cy - 66} 30 {cy - 66} 34 {cy - 44} Z" fill="{col}" stroke="{INK}" stroke-width="3.4"/>'
GUARD = dict(skin='white', suit=('#A8332E', '#86262C'), hair='none', tie=None, lapels=False, moustache='black', extras=flat_cap() + halberd())
GUARD2 = dict(GUARD, moustache=None, beard='brown')
TOUR1 = dict(skin='white', suit='teal', hair='bun', hair_col='blonde', tie=None, lapels=False)
TOUR2 = dict(skin='white', suit='orange', hair='long', hair_col='dark', tie=None, lapels=False)
TOUR3 = dict(skin='white', suit='blue', hair='buzz', hair_col='brown', tie=None, lapels=False, glasses=True)
WOOD_PR = dict(skin='white', suit='navy', hair='bun', hair_col='brown', tie=None, shirt='#F4F1EA')


def cath_ghost(x, y, s=1, op=.6, expr='shocked', arms='up', flip=False):
    p = person(0, 0, 1, skin=GHOST_SKIN, suit=GHOST_SUIT, hair='long', hair_col='#E4ECF0', tie=None, lapels=False, expr=expr, arms=arms,
               extras=french_hood('#C9DAE4', '#EEF5F9'))
    glow = '<ellipse cx="0" cy="-130" rx="95" ry="170" fill="#BFE6FF" opacity=".2"/>'
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})" opacity="{op}">{glow}{p}</g>'


def palace(cx, base, s=1):
    """Generic red-brick Tudor gatehouse: two octagonal turrets, crenels, twisted chimneys, arched gate."""
    o = [f'<rect x="-330" y="-220" width="660" height="220" fill="{BRICK}" stroke="{INK}" stroke-width="{LW2}"/>',
         ''.join(f'<rect x="{x}" y="-240" width="24" height="20" fill="{BRICK}" stroke="{INK}" stroke-width="2.6"/>' for x in range(-330, 320, 48)),
         ''.join(f'<path d="M{x} -150 h54 v-50 h-54 Z M{x + 27} -200 v50 M{x} -175 h54" fill="#3E4656" stroke="{STONE}" stroke-width="5"/>' for x in (-290, -200, 150, 240))]
    for tx in (-110, 70):
        o.append(f'<rect x="{tx}" y="-380" width="40" height="380" fill="{BRICK_D}" stroke="{INK}" stroke-width="{LW2}"/>')
        o.append(f'<path d="M{tx - 6} -380 C{tx - 6} -420 {tx + 46} -420 {tx + 46} -380 Z" fill="#5E6670" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<rect x="-70" y="-330" width="140" height="330" fill="{BRICK}" stroke="{INK}" stroke-width="{LW2}"/>')
    o.append(f'<path d="M-46 0 V-90 Q0 -150 46 -90 V0 Z" fill="#3A2A22" stroke="{STONE}" stroke-width="7"/>')
    o.append(f'<path d="M-40 -280 h80 v-30 h-80 Z" fill="#3E4656" stroke="{STONE}" stroke-width="5"/>')
    for cx_ in (-250, -180, 190, 260):
        o.append(f'<path d="M{cx_ - 10} -220 V-300 M{cx_ + 10} -220 V-300" stroke="{BRICK_D}" stroke-width="14"/><rect x="{cx_ - 22}" y="-312" width="44" height="14" fill="{BRICK_D}" stroke="{INK}" stroke-width="2.4"/>')
    return g(cx, base, s, ''.join(o))


def palace_scene():
    hz = Y(.62)
    return (fill_bg('#A9D3EA') + cloud(X(.2), Y(.12), .9) + cloud(X(.8), Y(.18), .7) + palace(X(.5), hz, .95)
            + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#6E9A55"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
            + f'<path d="M{X(.45)} {hz} L{X(.3)} {H() + 40} H{X(.7)} L{X(.55)} {hz} Z" fill="#D9CDB0" stroke="{INK}" stroke-width="2.4"/>')


def gallery(night=False):
    """Long panelled gallery in one-point perspective with portraits; a chapel door at the far end."""
    vx, vy = X(.5), Y(.42)
    wall = '#7A5236' if not night else '#3E2C22'
    o = [fill_bg('#C9B48C' if not night else '#4A4256')]
    o.append(f'<path d="M-200 -200 L{vx - 70} {vy - 110} L{vx - 70} {vy + 110} L-200 {H() + 200} Z" fill="{wall}" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<path d="M{W() + 200} -200 L{vx + 70} {vy - 110} L{vx + 70} {vy + 110} L{W() + 200} {H() + 200} Z" fill="{wall}" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<path d="M-200 {H() + 200} L{vx - 70} {vy + 110} H{vx + 70} L{W() + 200} {H() + 200} Z" fill="#8A6440" stroke="{INK}" stroke-width="3"/>')
    for k in range(1, 9):
        f = k / 9
        o.append(f'<path d="M{vx - 70 - (vx + 270) * (1 - f) ** 2:.0f} {vy + 110 + (H() + 90 - vy) * (1 - f) ** 2:.0f} H{vx + 70 + (W() - vx + 130) * (1 - f) ** 2:.0f}" stroke="#6B4A31" stroke-width="2"/>')
    for side in (-1, 1):
        for f, sz in ((.18, 120), (.5, 70), (.72, 40)):
            x = vx + side * (70 + (X(.5) + 60) * (1 - f) ** 1.6)
            y = vy - 30 * (1 - f) - 40
            o.append(f'<rect x="{x - sz * .4:.0f}" y="{y - sz * .6:.0f}" width="{sz * .8:.0f}" height="{sz:.0f}" fill="#C9A24A" stroke="{INK}" stroke-width="2.4"/>'
                     f'<rect x="{x - sz * .3:.0f}" y="{y - sz * .5:.0f}" width="{sz * .6:.0f}" height="{sz * .8:.0f}" fill="#5E4A5A"/>'
                     f'<circle cx="{x:.0f}" cy="{y - sz * .15:.0f}" r="{sz * .14:.0f}" fill="#E2C9A8"/>')
    o.append(door(vx - 48, vy - 80, 96, 190, '#4E3121'))
    o.append(caps(vx, vy - 98, 'CHAPEL', 22, '#F2EEE4'))
    if night: o.append(overlay_dark(.3))
    return ''.join(o)


def side_gallery(night=False):
    """Gallery seen from the side: panelled wall, portraits, floorboards, chapel door on the right."""
    hz = Y(.66)
    o = [room('#C9B48C' if not night else '#4A4256', '#8A6440', hz, wainscot=Y(.44))]
    for x in (X(.12), X(.42)):
        o.append(portrait(x - 70, Y(.2), 140, 170, f'<circle cx="{x}" cy="{Y(.29)}" r="30" fill="#E2C9A8"/><rect x="{x - 40}" y="{Y(.32)}" width="80" height="60" fill="#5E4A5A"/>'))
    o.append(door(X(.74), Y(.34), 150, hz - Y(.34), '#4E3121') + sign(X(.74) + 75, Y(.3), 'CHAPEL', size=30, fill='#F2EEE4'))
    if night: o.append(overlay_dark(.3))
    return ''.join(o)


def boxw(sh, x, y, t, word, fill='#5E6B78', size=48):
    tt = wt(sh, word); fx('pop', sh, tt)
    return popin(price_box(x, y, t, fill=fill, size=size), tt, (x, y))


@b
def _h01(sh):
    st, en, d = span(sh)
    t2 = wt(sh, 'nobody')
    o = gallery(night=True) + G(cath_ghost(X(.5), Y(.86), 1.25, .7), [[0, {'s': .55, 'o': 0}], [.3, {'o': 1}], [d, {'s': 1.0}, 'l']], (X(.5), Y(.86)))
    o += boxw(sh, X(.5), Y(.15), '1541', '1541', '#5E6B78', 56)
    o += G(document(X(.5), Y(.42), 260, 300, 'RECORDS', 0, rot=-4) + caps(X(.5), Y(.46), '???', 80, RED), pop(t2, .3), (X(.5), Y(.42)))
    fx('pop', sh, t2)
    return S(sh, o, 'push', 1.05)


@b
def _h02(sh): return t_place(sh, palace_scene(), 'Hampton Court, 1541.')


@b
def _h03(sh):
    s = P * 1.05
    o = fill_bg('#7C2F35') + curtain(-40, 0, 200, Y(.7), side='l') + curtain(W() - 160, 0, 200, Y(.7)) + f'<rect x="-200" y="{FY - 20}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>'
    o += person(X(.28), FY + 40, s * 1.05, expr='smug', look=4, arms='hips', **HENRY) + person(X(.72), FY + 40, s, expr='happy', look=-4, **CATH_Q)
    o += label(sh, X(.28), Y(.12), 'Henry VIII', (X(.28), FY + 40 - 285 * s), .2) + label(sh, X(.7), Y(.17), 'Catherine\nHoward', (X(.72), FY + 40 - 305 * s), .6)
    o += boxw(sh, X(.5), Y(.7), '5TH WIFE', 'fifth', GOLD, 44)
    return S(sh, o, 'pan')


@b
def _h04(sh):
    t = wt(sh, 'confined')
    hz = Y(.66)
    o = room('#B9A27E', WOOD, hz, wainscot=Y(.46)) + window(X(.1), Y(.16), 180, 200, '#E9A47E')
    o += door(X(.6), Y(.3), 150, hz - Y(.3), '#4E3121')
    o += person(X(.56), hz + 30, P * .8, expr='neutral', look=-4, **GUARD) + person(X(.9), hz + 30, P * .8, expr='neutral', look=-4, flip=True, **GUARD2)
    o += person(X(.3), FY + 50, P * 1.05, expr='worried', look=4, arms='hold', **CATH)
    o += popin(stamp(X(.5), Y(.14), 'CONFINED', RED, 56, 340), t, (X(.5), Y(.14))); fx('thud', sh, t, .7)
    o += popin(sign(X(.32), Y(.36), 'ACCUSED', size=34, fill='#F2EEE4'), wt(sh, 'accused'), (X(.32), Y(.36)))
    return S(sh, o, 'push', 1.05)


@b
def _h05(sh):
    st, en, d = span(sh)
    o = side_gallery()
    o += G(person(X(.12), FY + 50, P * 1.05, expr='shocked', look=5, arms='up', walk=(0, d), **CATH), [[0, {'tx': -60}], [d, {'tx': X(.42)}, 'l']])
    o += wtext(X(.5), Y(.12), 'the story goes...', 46)
    o += popin(sign(X(.5), Y(.76), 'HENRY AT PRAYER', size=30, fill=GOLD), wt(sh, 'prayer'), (X(.5), Y(.76)))
    fx('whoosh', sh, .2, .4)
    return S(sh, o, 'pan')


@b
def _h06(sh):
    t = wt(sh, 'caught')
    o = side_gallery() + person(X(.38), FY + 50, P * 1.05, expr='crying', look=5, arms='up', **CATH)
    o += G(person(X(.12), FY + 50, P * .95, expr='angry', look=5, arms='point_r', **GUARD), slide(t, -200, 0, .3))
    o += G(person(X(.7), FY + 50, P * .95, expr='angry', look=-5, arms='point_l', flip=True, **GUARD2), slide(t, 200, 0, .3))
    o += gbub(sh, X(.5), Y(.17), 'basically:\nHENRY!', (X(.38), FY + 50 - 300 * P), .2)
    fx('thud', sh, t + .3, .5)
    return S(sh, o, 'push', 1.06)


@b
def _h07(sh):
    o = tower_scene(night=True) + boxw(sh, X(.5), Y(.15), 'FEBRUARY 1542', 'February', '#5E6B78', 48)
    o += label(sh, X(.5), Y(.28), 'Tower of London', (X(.5), Y(.42)), wt(sh, 'Tower'))
    return S(sh, o, 'push', 1.06)


@b
def _h08(sh):
    t = wt(sh, 'scream')
    o = gallery() + person(X(.22), FY + 70, P * 1.0, expr='shocked', look=4, **TOUR1) + person(X(.75), FY + 70, P * 1.0, expr='shocked', look=-4, flip=True, **TOUR3)
    scream = caps(X(.5), Y(.24), 'AAAAH—', 84, '#FFFFFF', stroke=INK, sw=6)
    o += G(scream, [[t - .01, {'o': 0, 's': .7}], [t + .05, {'o': 1}], [t + .25, {'s': 1}, 'b'], [t + 1.1, {'o': 1}], [t + 1.11, {'o': 0}, 'h']], (X(.5), Y(.24)))
    o += boxw(sh, X(.5), Y(.66), 'A FEW SECONDS', 'few', '#5E6B78', 44)
    return S(sh, o, 'push', 1.06)


@b
def _h09(sh):
    o = gallery(night=True) + G(cath_ghost(X(.5), Y(.72), .8, .5, expr='sad', arms='down'), fade(.2, .8))
    o += popin(sign(X(.5), Y(.16), 'THE HAUNTED\nGALLERY', size=48, fill='#F2EEE4'), wt(sh, 'Haunted'), (X(.5), Y(.16)))
    return S(sh, o, 'pull')


@b
def _h10(sh):
    st, en, d = span(sh)
    t = wt(sh, 'fainted')
    o = gallery() + f'<g opacity=".9">{mark(X(.5), Y(.68), False, 2.2)}</g>'
    a = person(X(.3), FY + 50, P * .95, expr='worried', look=4, **TOUR1)
    bb = person(X(.7), FY + 50, P * .95, expr='worried', look=-4, flip=True, **TOUR2)
    o += G(a, [[0, {'r': 0}], [t, {'r': 0}], [t + .5, {'r': -80}, 'i']], (X(.3), FY + 50)) + G(bb, [[0, {'r': 0}], [t + .3, {'r': 0}], [t + .8, {'r': 80}, 'i']], (X(.7), FY + 50))
    fx('thud', sh, t + .5, .5); fx('thud', sh, t + .8, .5)
    o += boxw(sh, X(.5), Y(.14), '1999', '1999', '#5E6B78', 56) + boxw(sh, X(.5), Y(.26), '2 FAINTED', 'two', RED, 44)
    return S(sh, o, 'push', 1.04)


@b
def _h11(sh):
    st, en, d = span(sh)
    t = wt(sh, 'figure')
    mw, mh = 560, 420
    inner = (f'<rect width="{mw}" height="{mh}" fill="#4F5A55"/><rect x="0" y="{mh * .7}" width="{mw}" height="{mh * .3}" fill="#3A433F"/>'
             + f'<rect x="{mw * .55}" y="{mh * .18}" width="{mw * .22}" height="{mh * .56}" fill="#2E3532" stroke="#9AA39E" stroke-width="3"/>'
             + G(f'<path d="M{mw * .4} {mh * .78} C{mw * .36} {mh * .5} {mw * .4} {mh * .3} {mw * .46} {mh * .26} C{mw * .52} {mh * .3} {mw * .56} {mh * .5} {mw * .52} {mh * .78} Z" fill="#C9D2CE" opacity=".8"/>'
                 f'<circle cx="{mw * .46}" cy="{mh * .24}" r="{mh * .06}" fill="#C9D2CE" opacity=".8"/>', fade(t, .4))
             + f'<circle cx="34" cy="30" r="10" fill="{RED}"/>' + caps(80, 31, 'REC', 24, '#FFFFFF', 'start')
             + caps(mw - 20, mh - 22, 'FIRE DOOR CAM', 20, '#FFFFFF', 'end'))
    o = fill_bg('#2B2F36') + monitor(X(.5), Y(.42), mw, mh, inner)
    o += boxw(sh, X(.5), Y(.13), '2003', '2003', '#5E6B78', 56)
    return S(sh, o, 'push', 1.08, o=(X(.5), Y(.42)))


@b
def _h12(sh):
    ln = line(sh)
    o = t_close(sh, dict(WOOD_PR, expr='worried'), "We're baffled too.", True, gallery())
    lab = label(sh, X(.5), Y(.13), 'palace spokeswoman', (X(.3), Y(.4)), .2)
    return o.replace('</svg></div></div>', lab + '</svg></div></div>', 1)


@b
def _h13(sh):
    t = wt(sh, 'Not')
    o = room('#D9C7A8', WOOD, FY - 110, wainscot=Y(.45)) + bookshelf(-20, Y(.08), 220, Y(.4))
    o += person(X(.5), FY - 20, P * 1.0, expr='surprised', look=0, arms='hold', **HIST) + desk(X(.5), FY - 110, W() * .9, 220)
    o += document(X(.3), FY - 150, 150, 110, '', 3, rot=-8) + document(X(.7), FY - 150, 150, 110, '', 3, rot=6)
    o += popin(sign(X(.5), Y(.14), 'TUDOR LETTERS', size=36, fill='#F2EEE4'), wt(sh, 'Tudor'), (X(.5), Y(.14)))
    o += G(f'<g transform="rotate(-12 {X(.5)} {Y(.3)})"><rect x="{X(.5) - 190}" y="{Y(.3) - 50}" width="380" height="100" rx="8" fill="#FFFFFF"/></g>' + stamp(X(.5), Y(.3), 'NO RUN', RED, 64, 360), slam(t, 2), (X(.5), Y(.3)))
    fx('thud', sh, t + .12, .9)
    return S(sh, o, 'push', 1.05)


@b
def _h15(sh):
    o = host_wall() + host(X(.5), H() * 1.15, 2.6, expr='grin', arms='up', talk=(line(sh)['t0'], line(sh)['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)
