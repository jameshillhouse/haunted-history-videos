"""Short: The Tower of London and Anne Boleyn (legend). Generic castle drawing, no real emblems; real people as generic cast."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from shotlib import *

STONE, STONE_D = '#E4DDCC', '#C9C0AA'
GREENS = '#6E9A55'


def french_hood(col='#2B2433', band=GOLD):
    cy = -196
    return (f'<path d="M-52 {cy + 20} C-58 {cy - 50} -30 {cy - 66} 0 {cy - 66} C30 {cy - 66} 58 {cy - 50} 52 {cy + 20} '
            f'L40 {cy + 30} C44 {cy - 30} 26 {cy - 48} 0 {cy - 48} C-26 {cy - 48} -44 {cy - 30} -40 {cy + 30} Z" fill="{col}" stroke="{INK}" stroke-width="3.6"/>'
            f'<path d="M-44 {cy + 10} C-44 {cy - 40} 44 {cy - 40} 44 {cy + 10}" fill="none" stroke="{band}" stroke-width="6"/>')


def crown(col=GOLD, y=-252):
    return (f'<path d="M-30 {y + 16} L-34 {y - 14} L-16 {y} L0 {y - 22} L16 {y} L34 {y - 14} L30 {y + 16} Z" fill="{col}" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="0" cy="{y - 22}" r="5" fill="{RED}" stroke="{INK}" stroke-width="2"/>')


def baby(col='#F4EFE2'):
    return (f'<ellipse cx="0" cy="-112" rx="30" ry="20" fill="{col}" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="-14" cy="-118" r="13" fill="#F3CDA1" stroke="{INK}" stroke-width="2.4"/><path d="M-19 -118 h3 M-11 -118 h3" stroke="{INK}" stroke-width="2.4"/>')


ANNE = dict(skin='peach', suit=('#2B2433', '#1E1926'), hair='long', hair_col='dark', tie=None, lapels=False, extras=french_hood() + pearls())
ANNE_Q = dict(ANNE, extras=french_hood() + pearls() + crown(y=-262))
HENRY = dict(skin='white', suit=('#7C2F35', '#622328'), hair='side', hair_col='#B5653A', beard='#B5653A', tie=None, lapels=False, extras=crown(y=-252))
SOLDIER = dict(skin='peach', suit=('#2F4A33', '#233827'), hair='side', hair_col='brown', tie=None, lapels=False, hat='cap', hat_col='#1F2E22')
OFFICER = dict(skin='white', suit=('#9C2F2A', '#7C2420'), hair='side', hair_col='grey', moustache='grey', tie=None)
HIST = dict(skin='white', suit='grey', hair='curly', hair_col='brown', glasses=True, tie='#3E6FA8')


def anne_ghost(x, y, s=1, op=.62, expr='neutral', arms='down', flip=False):
    p = person(0, 0, 1, skin=GHOST_SKIN, suit=GHOST_SUIT, hair='long', hair_col='#E4ECF0', tie=None, lapels=False, expr=expr, arms=arms,
               extras=french_hood('#C9DAE4', '#EEF5F9'))
    glow = '<ellipse cx="0" cy="-130" rx="95" ry="170" fill="#BFE6FF" opacity=".2"/>'
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})" opacity="{op}">{glow}{p}</g>'


def white_figure(x, y, s=1, op=.7):
    return (f'<g transform="translate({x} {y}) scale({s})" opacity="{op}"><ellipse cx="0" cy="-130" rx="100" ry="175" fill="#DFF3FF" opacity=".35"/>'
            f'<path d="M-50 0 C-60 -120 -50 -230 0 -250 C50 -230 60 -120 50 0 L30 -16 L10 0 L-10 -16 L-30 0 Z" fill="#F4FAFF" stroke="#9FB8C8" stroke-width="4"/>'
            f'<circle cx="-15" cy="-190" r="6" fill="#7E95A6"/><circle cx="15" cy="-190" r="6" fill="#7E95A6"/></g>')


def crenel(x0, x1, y, h=22, w=26, col=STONE):
    return ''.join(f'<rect x="{xx}" y="{y - h}" width="{w}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="3"/>' for xx in range(int(x0), int(x1 - w + 1), w * 2))


def keep(cx, base, s=1, night=False):
    """A generic square Norman keep with four corner turrets (domed caps). (cx, base) = bottom centre."""
    c, d = (STONE, STONE_D) if not night else ('#8E93A6', '#757A8E')
    win = '#F2D98B' if night else '#3E4656'
    o = [f'<rect x="-150" y="-300" width="300" height="300" fill="{c}" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<rect x="80" y="-300" width="70" height="300" fill="{d}"/>', crenel(-150, 150, -300, 18, 22, c)]
    for tx in (-170, 130):
        o.append(f'<rect x="{tx}" y="-360" width="40" height="360" fill="{c}" stroke="{INK}" stroke-width="{LW2}"/>')
        o.append(f'<path d="M{tx - 4} -360 C{tx - 4} -400 {tx + 44} -400 {tx + 44} -360 Z" fill="#5E6670" stroke="{INK}" stroke-width="3"/>')
        o.append(f'<path d="M{tx + 20} -392 V-410" stroke="{INK}" stroke-width="3"/>')
    for wy in (-250, -170, -90):
        for wx in (-90, -20, 50):
            o.append(f'<path d="M{wx} {wy + 34} V{wy + 8} Q{wx + 11} {wy - 6} {wx + 22} {wy + 8} V{wy + 34} Z" fill="{win}" stroke="{INK}" stroke-width="2.4"/>')
    return g(cx, base, s, ''.join(o))


def tower_scene(night=False, s=None):
    s = s or .95
    hz = Y(.62)
    o = [fill_bg(NIGHT_SKY if night else '#A9D3EA')]
    o += [stars(), moon(X(.8), Y(.12))] if night else [cloud(X(.2), Y(.1), .9), cloud(X(.75), Y(.16), .7)]
    o.append(keep(X(.5), hz - 40, s, night))
    wc = '#8E93A6' if night else STONE_D
    o.append(f'<rect x="-200" y="{hz - 90}" width="{W() + 400}" height="90" fill="{wc}" stroke="{INK}" stroke-width="{LW2}"/>' + crenel(-40, W() + 40, hz - 90, 20, 26, wc))
    o.append(f'<path d="M{X(.5) - 50} {hz} V{hz - 60} Q{X(.5)} {hz - 110} {X(.5) + 50} {hz - 60} V{hz} Z" fill="#3A2A22" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#2F4A3A" if night else GREENS}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>')
    if night: o.append(overlay_dark(.2))
    return ''.join(o)


def green_scene(night=False, dawn=False):
    """Tower Green: lawn inside the walls, chapel at one side."""
    hz = Y(.5)
    sky_c = NIGHT_SKY if night else ('#E9B89A' if dawn else '#A9D3EA')
    wc = '#8E93A6' if night else STONE_D
    o = [fill_bg(sky_c)] + ([stars(40)] if night else [])
    o.append(f'<rect x="-200" y="{hz - 220}" width="{W() + 400}" height="220" fill="{wc}" stroke="{INK}" stroke-width="{LW2}"/>' + crenel(-40, W() + 40, hz - 220, 20, 26, wc))
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#2F4A3A" if night else GREENS}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>')
    return ''.join(o)


def chapel(cx, base, s=1, night=False):
    c = '#B9B2A0' if not night else '#7C8194'
    win = '#F2D98B' if night else '#3E4656'
    o = (f'<rect x="-170" y="-170" width="340" height="170" fill="{c}" stroke="{INK}" stroke-width="{LW2}"/>'
         f'<path d="M-185 -170 L0 -250 L185 -170 Z" fill="#5E6670" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>'
         f'<rect x="110" y="-300" width="70" height="300" fill="{c}" stroke="{INK}" stroke-width="{LW2}"/>' + crenel(110, 180, -300, 16, 14, c)
         + ''.join(f'<path d="M{wx} -40 V-110 Q{wx + 18} -134 {wx + 36} -110 V-40 Z" fill="{win}" stroke="{INK}" stroke-width="2.4"/>' for wx in (-140, -70, 0, 60))
         + f'<path d="M126 -200 V-250 Q145 -270 164 -250 V-200 Z" fill="{win}" stroke="{INK}" stroke-width="2.4"/>')
    return g(cx, base, s, o)


def stamp(x, y, t, col=RED, size=70, w=420):
    return (f'<g transform="rotate(-12 {x} {y})"><rect x="{x - w / 2}" y="{y - 50}" width="{w}" height="100" rx="8" fill="none" stroke="{col}" stroke-width="9"/>'
            + caps(x, y, t, size, col) + '</g>')


def boxw(sh, x, y, t, word, fill='#5E6B78', size=48):
    tt = wt(sh, word); fx('pop', sh, tt)
    return popin(price_box(x, y, t, fill=fill, size=size), tt, (x, y))


@b
def _a01(sh):
    st, en, d = span(sh)
    cx, fy, s = X(.5), Y(.66), 1.9
    o = stage(cx, fy) + G(person(cx, fy, s, expr='neutral', arms='hold', **ANNE_Q), fade(0, .35)); fx('boom', sh, 0, .45)
    o += label(sh, cx, Y(.12), 'Anne Boleyn', (cx + 40, fy - 196 * s - 90), .3)
    o += boxw(sh, X(.5), Y(.7), 'LESS THAN 3 YEARS', 'three', GOLD, 44)
    return S(sh, o, 'push', 1.06)


@b
def _a02(sh):
    t = wt(sh, 'five')
    o = tower_scene(night=True) + G(anne_ghost(X(.3), Y(.6), .95, .75), fade(.2, .6))
    o += boxw(sh, X(.5), Y(.14), 'ALMOST 500 YEARS', 'five', '#5E6B78', 44)
    return S(sh, o, 'push', 1.08)


@b
def _a03(sh): return t_place(sh, tower_scene(), 'London, 1536.')


@b
def _a04(sh):
    s = P * 1.05
    o = fill_bg('#7C2F35') + curtain(-40, 0, 200, Y(.7), side='l') + curtain(W() - 160, 0, 200, Y(.7)) + f'<rect x="-200" y="{FY - 20}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>'
    o += person(X(.28), FY + 40, s * 1.05, expr='smug', look=4, arms='hips', **HENRY) + person(X(.72), FY + 40, s, expr='happy', look=-4, **ANNE_Q)
    o += label(sh, X(.28), Y(.12), 'Henry VIII', (X(.28), FY + 40 - 285 * s), .2) + label(sh, X(.72), Y(.17), 'Anne', (X(.72), FY + 40 - 300 * s), .6)
    return S(sh, o, 'pan')


@b
def _a05(sh):
    t, t2 = wt(sh, 'daughter'), wt(sh, 'son')
    s = P * 1.05
    o = fill_bg('#7C2F35') + f'<rect x="-200" y="{FY - 20}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>'
    o += person(X(.7), FY + 40, s, expr='happy', arms='hold', **dict(ANNE_Q, extras=ANNE_Q['extras'] + baby()))
    o += person(X(.28), FY + 40, s * 1.05, expr='worried', look=4, arms='chin', **HENRY)
    o += label(sh, X(.72), Y(.62), 'Elizabeth', (X(.69), FY + 40 - 120 * s), t)
    boy = g(X(.36), Y(.26), 1.6, baby('#9FC3E6'))
    o += thought(X(.36), Y(.2), 260, 200, boy + caps(X(.36), Y(.27), 'A SON', 30, '#2F4A7A'), trail=(X(.3), Y(.36)), kf=pop(t2, .3))
    fx('pop', sh, t2)
    return S(sh, o, 'push', 1.05)


@b
def _a06(sh):
    t = wt(sh, 'charged')
    doc = document(X(.5), Y(.48), 520, 640, 'CHARGES', 0, rot=-2)
    items = ''
    for i, (w, txt) in enumerate((('adultery', 'adultery'), ('incest', 'incest'), ('plotting', 'plotting against\nthe king'))):
        tt = wt(sh, w); y = Y(.36) + i * 110
        items += G(text(X(.5), y, txt, 50, SCRIPT, INK), pop(tt, .25), (X(.5), y)); fx('pop', sh, tt, .5)
    o = fill_bg('#4A3324') + G(doc, slide(.1, 0, 200, .35), (X(.5), Y(.48))) + items
    o += boxw(sh, X(.5), Y(.12), 'MAY 1536', 'May', '#5E6B78', 48)
    fx('paper', sh, .1, .8)
    return S(sh, o, 'push', 1.05)


@b
def _a07(sh):
    t = wt(sh, 'made')
    o = info_bg() + person(X(.27), FY + 40, P, expr='angry', look=4, arms='point_r', **HIST)
    o += person(X(.73), FY + 40, P, expr='worried', look=-4, arms='chin', flip=True, **dict(HIST, hair='bald', hair_col='grey', beard='grey'))
    o += document(X(.5), Y(.32), 320, 380, 'CHARGES', 6, rot=3)
    o += G(stamp(X(.5), Y(.36), 'MADE UP?', size=60, w=360), slam(t, 2), (X(.5), Y(.36))); fx('thud', sh, t + .12, .9)
    return S(sh, o, 'push', 1.05)


@b
def _a08(sh):
    t = wt(sh, '19')
    o = green_scene(dawn=True)
    scaff = (f'<rect x="{X(.5) - 170}" y="{Y(.5) - 10}" width="340" height="60" fill="{WOOD}" stroke="{INK}" stroke-width="{LW2}"/>'
             + ''.join(f'<rect x="{X(.5) + dx}" y="{Y(.5) + 50}" width="18" height="70" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>' for dx in (-160, -60, 40, 142))
             + f'<path d="M{X(.5) - 170} {Y(.5) - 10} H{X(.5) + 170}" stroke="#2A1A10" stroke-width="5"/>')
    o += scaff + crowd(-40, W() + 40, Y(.74), 3, 1.0, seed=7, tones=('#5E5E66', '#6E6E77', '#55555C'))
    o += boxw(sh, X(.5), Y(.14), 'MAY 19, 1536', '19', '#5E6B78', 50)
    o += popin(sign(X(.5), Y(.3), 'TOWER GREEN', size=34, fill='#F2EEE4'), wt(sh, 'Tower'), (X(.5), Y(.3)))
    return S(sh, o, 'push', 1.05)


@b
def _a09(sh):
    t1, t2 = wt(sh, 'axe'), wt(sh, 'swordsman')
    axe = g(X(.5), Y(.3), 1.4, f'<path d="M0 80 V-80" stroke="{WOOD}" stroke-width="14" stroke-linecap="round"/><path d="M0 -70 C40 -90 70 -60 60 -20 C40 -30 20 -34 0 -30 Z" fill="#9AA3AD" stroke="{INK}" stroke-width="4"/>')
    o = info_bg() + popin(axe, t1, (X(.5), Y(.3))) + G(mark(X(.5), Y(.3), False, 6), pop(t1 + .35), (X(.5), Y(.3)))
    o += popin(sign(X(.5), Y(.58), 'SWORDSMAN\nFROM CALAIS', size=46, fill=GOLD), t2, (X(.5), Y(.58)))
    fx('pop', sh, t1); fx('thud', sh, t1 + .35, .6); fx('ding', sh, t2)
    return S(sh, o, 'push', 1.05)


@b
def _a10(sh):
    o = green_scene(dawn=True) + chapel(X(.5), Y(.56), 1.0) + overlay_dark(.15)
    o += label(sh, X(.5), Y(.15), 'Chapel of St Peter\nad Vincula', (X(.42), Y(.4)), .3)
    return S(sh, o, 'pull')


@b
def _a11(sh):
    st, en, d = span(sh)
    o = green_scene(night=True) + chapel(X(.78), Y(.52), .75, night=True)
    proc = anne_ghost(X(.42), Y(.7), .9, .75)
    for i, x in enumerate((.24, .1, -.04)):
        proc += anne_ghost(X(x), Y(.72) + i * 8, .8, .45, flip=False) if i != 1 else ghost(X(x), Y(.72) + 8, .8, 'soldier', 'neutral', .45)
    o += G(proc, [[0, {'tx': -60, 'o': 0}], [.5, {'o': 1}], [d, {'tx': 90}, 'l']])
    o += overlay_dark(.15)
    return S(sh, o, 'push', 1.05)


@b
def _a12(sh):
    return S(sh, tower_scene(night=True) + boxw(sh, X(.5), Y(.14), '1864', '1864', '#5E6B78', 60), 'push', 1.08)


def kings_house(cx, base, night=True):
    c = '#C9B08A' if not night else '#7E7A86'
    beams = ''.join(f'<path d="M{x} -260 V0" stroke="#3A2A22" stroke-width="8"/>' for x in range(-200, 220, 80))
    o = (f'<rect x="-220" y="-260" width="440" height="260" fill="{c}" stroke="{INK}" stroke-width="{LW2}"/>{beams}'
         f'<path d="M-240 -260 L0 -360 L240 -260 Z" fill="#4A3A34" stroke="{INK}" stroke-width="{LW2}"/>'
         + ''.join(f'<rect x="{x}" y="-200" width="50" height="60" fill="#F2D98B" stroke="{INK}" stroke-width="3"/>' for x in (-170, -25, 120)))
    return g(cx, base, 1, o)


@b
def _a13(sh):
    o = green_scene(night=True) + kings_house(X(.5), Y(.56)) + lamp(X(.88), Y(.74))
    o += lying(X(.62), Y(.68), P * .75, dict(SOLDIER, arms='down'))
    o += popin(sign(X(.5), Y(.12), "KING'S HOUSE", size=40, fill='#F2EEE4'), wt(sh, 'King'), (X(.5), Y(.12)))
    o += label(sh, X(.5), Y(.84), 'a soldier', (X(.5), Y(.68)), .3) if False else ''
    return S(sh, o + overlay_dark(.1), 'push', 1.06, o=(X(.5), Y(.65)))


@b
def _a14(sh):
    t = wt(sh, 'challenged')
    o = green_scene(night=True) + G(white_figure(X(.72), FY + 30, 1.25, .75), fade(wt(sh, 'white'), .5))
    o += person(X(.26), FY + 40, P, expr='worried', look=5, arms='point_r', **SOLDIER)
    o += gbub(sh, X(.36), Y(.2), 'basically:\nHalt! Who\ngoes there?', (X(.28), FY + 40 - 250 * P), t)
    o += boxw(sh, X(.72), Y(.18), '3 TIMES', 'three', RED, 48)
    return S(sh, o, 'push', 1.05)


@b
def _a15(sh):
    st, en, d = span(sh)
    t = wt(sh, 'charged')
    o = green_scene(night=True) + white_figure(X(.62), FY + 30, 1.25, .6)
    sol = G(person(X(.3), FY + 40, P, expr='angry', look=5, arms='point_r', walk=(t, d), **SOLDIER), [[0, {'tx': 0}], [t, {'tx': 0}], [d, {'tx': X(.6)}, 'i']])
    o += sol + G(caps(X(.5), Y(.2), 'WHOOSH', 64, '#FFFFFF'), pop(d * .75), (X(.5), Y(.2)))
    fx('whoosh', sh, d * .7, .6)
    return S(sh, o, 'push', 1.04)


@b
def _a16(sh):
    o = room('#D9C7A8', WOOD, FY - 110, wainscot=Y(.45))
    o += person(X(.22), FY - 40, P * .85, expr='angry', **OFFICER) + person(X(.5), FY - 50, P * .85, expr='angry', **dict(OFFICER, moustache='black', hair='bald')) + person(X(.78), FY - 40, P * .85, expr='angry', **OFFICER)
    o += desk(X(.5), FY - 110, W() * .92, 200) + document(X(.5), FY - 30, 300, 150, 'NEGLECT OF DUTY', 2, rot=-2)
    o += popin(sign(X(.5), Y(.12), 'COURT-MARTIAL', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'court'), (X(.5), Y(.12)))
    return S(sh, o, 'push', 1.05)


@b
def _a17(sh):
    t = wt(sh, 'He')
    win = (f'<rect x="{X(.5) - 200}" y="{Y(.2)}" width="400" height="360" fill="#9A9686" stroke="{INK}" stroke-width="{LW2}"/>'
           f'<path d="M{X(.5) - 150} {Y(.2) + 330} V{Y(.2) + 120} Q{X(.5)} {Y(.2) + 20} {X(.5) + 150} {Y(.2) + 120} V{Y(.2) + 330} Z" fill="#2A3550" stroke="{INK}" stroke-width="4"/>')
    faces = person(X(.42), Y(.2) + 470, 1.1, expr='shocked', look=4, **dict(OFFICER, suit=('#2F4A33', '#233827'), moustache=None)) + person(X(.6), Y(.2) + 470, 1.1, expr='surprised', look=-4, **dict(SOLDIER, hat=None))
    cid = 'wclip'
    o = fill_bg('#7E7A70') + win + f'<clipPath id="{cid}"><path d="M{X(.5) - 150} {Y(.2) + 330} V{Y(.2) + 120} Q{X(.5)} {Y(.2) + 20} {X(.5) + 150} {Y(.2) + 120} V{Y(.2) + 330} Z"/></clipPath><g clip-path="url(#{cid})">{faces}</g>'
    o += popin(sign(X(.5), Y(.12), 'BLOODY TOWER', size=36, fill='#F2EEE4'), wt(sh, 'Bloody'), (X(.5), Y(.12)))
    o += boxw(sh, X(.5), Y(.555), '2 WITNESSES', 'two', GREEN, 50)
    o += G(f'<g transform="rotate(-12 {X(.5)} {Y(.68)})"><rect x="{X(.5) - 210}" y="{Y(.68) - 50}" width="420" height="100" rx="8" fill="#FFFFFF"/></g>' + stamp(X(.5), Y(.68), 'ACQUITTED', GREEN, 64, 400), slam(t, 2), (X(.5), Y(.68))); fx('thud', sh, t + .12, .9)
    return S(sh, o, 'push', 1.05)


@b
def _a18(sh):
    o = host_wall() + host(X(.5), H() * 1.15, 2.6, expr='grin', arms='up', talk=(line(sh)['t0'], line(sh)['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)
