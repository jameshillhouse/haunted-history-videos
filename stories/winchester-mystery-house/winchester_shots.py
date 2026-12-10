"""Winchester Mystery House (Short). Cast + locations for this story, then one builder per shot."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from shotlib import *

# ---------------- cast
def veil():
    cy = HEAD_C
    return (f'<path d="M-30 {cy - 46} Q0 {cy - 66} 30 {cy - 46} L28 {cy - 34} H-28 Z" fill="#1E1E22" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M-46 {cy - 36} Q-62 {cy + 30} -54 {cy + 70} L-40 {cy + 70} Q-46 {cy + 10} -34 {cy - 34} Z" fill="#1E1E22" opacity=".75"/>'
            f'<path d="M46 {cy - 36} Q62 {cy + 30} 54 {cy + 70} L40 {cy + 70} Q46 {cy + 10} 34 {cy - 34} Z" fill="#1E1E22" opacity=".75"/>')
SARAH = dict(skin='peach', suit=('#2A2830', '#1C1A20'), hair='bun', hair_col='dark', tie=None, lapels=False, extras=veil())   # black mourning dress + veil
CARP = dict(skin='white', suit='olive', hair='none', hat='cap', hat_col='#8A6440', tie=None, lapels=False, moustache='brown')
TOURIST = dict(skin='white', suit='orange', hair='curly', hair_col='blonde', tie=None, lapels=False,
               extras='<rect x="-24" y="-128" width="48" height="32" rx="5" fill="#2B2B2E" stroke="#161616" stroke-width="3"/><circle cx="0" cy="-112" r="9" fill="#9FB9C8" stroke="#161616" stroke-width="2"/>')
MEDIUM = dict(skin='white', suit='pink', hair='long', hair_col='grey', tie=None, lapels=False,
              extras='<path d="M-46 -232 Q0 -262 46 -232 L40 -214 Q0 -236 -40 -214 Z" fill="#6B4A7A" stroke="#161616" stroke-width="3"/>')
HISTORIAN = dict(skin='white', suit='grey', hair='side', hair_col='grey', glasses=True, tie='#2F3D5C')

# ---------------- locations
WALL, ROOF, TRIM_ = '#E8D7B0', '#9C4A3A', '#F4F1EA'
def wing(x, y, w, h, roof=True, tower=False, win=2):
    o = f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{WALL}" stroke="{INK}" stroke-width="{LW2}"/>'
    for i in range(win):
        wx = x + (i + .5) * w / win - 16
        for wy in (y - h + 22, y - h / 2 + 4):
            if wy + 44 < y: o += f'<rect x="{wx:.0f}" y="{wy:.0f}" width="32" height="44" fill="#7E95A6" stroke="{TRIM_}" stroke-width="5"/>'
    if roof: o += f'<path d="M{x - 14} {y - h} L{x + w / 2} {y - h - (90 if tower else 50)} L{x + w + 14} {y - h} Z" fill="{ROOF}" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>'
    return o
WINGS = [(-.05, .78, .3, .16), (.25, .78, .22, .22), (.45, .78, .26, .18), (.7, .78, .28, .2), (.12, .62, .18, .14),
         (.5, .6, .14, .2), (.33, .56, .12, .12), (.78, .58, .12, .16), (.6, .4, .1, .18)]
def mansion(n=9, times=None, hz=None):
    """The sprawling house; wings in WINGS order. times = pop time per wing (None = all shown)."""
    o = ''
    for i, (fx_, fy, fw, fh) in enumerate(WINGS[:n]):
        x, y, w, h = X(fx_), Y(fy), X(fw), Y(fh)
        part = wing(x, y, w, h, True, fh > .17, max(1, int(fw * 10)))
        o += G(part, pop(times[i], .3, .7), (x + w / 2, y)) if times else part
    return o
def yard(night=False):
    hz = Y(.78)
    o = fill_bg('#1E2A44' if night else '#A9D3EA')
    o += (stars() + moon(X(.8), Y(.1))) if night else cloud(X(.2), Y(.1), .9) + cloud(X(.75), Y(.16), .7)
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#2C3A3A" if night else "#7DA05E"}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    return o
def farmhouse(x, y, s=1):
    return g(x, y, s, wing(-130, 0, 260, 170, True, False, 2).replace(f'{-130 - 14}', '-144') + door(-26, -90, 52, 90, '#7A5236'))
def orchard(hz):
    return ''.join(tree(X(x), hz + 10, .7, '#5E8A4A') for x in (.06, .2, .8, .94))
def interior(col='#E3CFA4'):
    hz = Y(.74)
    return fill_bg(col) + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>' + \
        ''.join(f'<path d="M{x} -200 V{hz}" stroke="#D2BC8E" stroke-width="3"/>' for x in range(0, int(W()) + 60, 60))
def ceiling(y):
    return f'<rect x="-200" y="-200" width="{W() + 400}" height="{y + 200}" fill="#D9D2C2" stroke="{INK}" stroke-width="{LW2}"/>' + ''.join(f'<path d="M{x} -200 V{y}" stroke="#BDB4A2" stroke-width="3"/>' for x in range(0, int(W()) + 100, 90))
def stairs_to_ceiling(x0, y0, n=9, step=52, rise=52):
    return staircase(x0, y0, n, step, rise)
def hammer(x, y, s=1, rot=0):
    return g(x, y, s, f'<rect x="-6" y="-10" width="12" height="90" rx="4" fill="#A87A4A" stroke="{INK}" stroke-width="3"/><rect x="-34" y="-30" width="68" height="26" rx="4" fill="#5A5E66" stroke="{INK}" stroke-width="3"/>', rot=rot)
def crystal_ball(x, y, s=1):
    return g(x, y, s, f'<path d="M-50 0 L-36 -26 H36 L50 0 Z" fill="#6B452E" stroke="{INK}" stroke-width="3"/><circle cx="0" cy="-74" r="52" fill="#BFE6FF" stroke="{INK}" stroke-width="4" opacity=".9"/><path d="M-24 -96 Q-14 -110 2 -112" stroke="#FFF" stroke-width="6" fill="none"/>')
def wisp(x, y, s=1, o=.6):
    return f'<g opacity="{o}">' + g(x, y, s, f'<path d="M-60 0 Q-60 -120 0 -120 Q60 -120 60 0 L40 -16 L20 0 L0 -16 L-20 0 L-40 -16 Z" fill="#EEF5F9" stroke="{INK}" stroke-width="4"/><circle cx="-18" cy="-70" r="8" fill="{INK}"/><circle cx="18" cy="-70" r="8" fill="{INK}"/>') + '</g>'


# ---------------- shots
@b
def _w01(sh):
    st, en, d = span(sh)
    times = [.1 + i * (d - .8) / 9 for i in range(9)]
    for t in times: fx('thud', sh, t, .25)
    t = wt(sh, '36')
    return S(sh, yard() + mansion(9, times) + popin(price_box(X(.5), Y(.16), '36 YEARS', fill=RED, size=60), t, (X(.5), Y(.16))), 'pull')
@b
def _w02(sh):
    o = yard(True) + mansion() + overlay_dark(.25)
    for i, (x, y) in enumerate(((.15, .4), (.85, .34), (.5, .22), (.32, .5), (.7, .5))):
        o += G(wisp(X(x), Y(y), .8), [[0, {'o': 0}], [.3 + i * .25, {'o': 0}], [.8 + i * .25, {'o': 1}]] + bob(.8, 5, 6, 1.2), (X(x), Y(y)))
    o += popin(sign(X(.5), Y(.86), 'LEGEND SAYS...', size=46, fill='#F2EEE4', col=RED), wt(sh, 'Legend'), (X(.5), Y(.86)))
    return S(sh, o, 'push', 1.06)
@b
def _w03(sh):
    hz = Y(.66)
    o = fill_bg('#A9D3EA') + cloud(X(.25), Y(.12), .9) + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#8FB46A"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += orchard(hz) + farmhouse(X(.5), hz + 4, 1.1)
    return t_place(sh, o, 'San Jose, 1886.')
@b
def _w04(sh):
    st, en, d = span(sh)
    t = wt(sh, 'eight')
    cx, fy, s = X(.5), Y(.66), 1.9
    o = stage(cx, fy) + G(person(cx, fy, s, expr='neutral', arms='hold', **SARAH), fade(0, .35)); fx('boom', sh, 0, .45)
    o += label(sh, cx, Y(.16), 'Sarah Winchester', (cx + 40, fy - 196 * s - 60), .4)
    o += popin(price_box(X(.5), Y(.8), '8 ROOMS', fill='#5E6B78', size=56), t, (X(.5), Y(.8))); fx('pop', sh, t)
    return S(sh, o, 'push', 1.06)
@b
def _w05(sh):
    t1, t2 = wt(sh, 'baby'), wt(sh, 'husband')
    o = interior('#BFB0C9') + person(X(.5), FY + 40, P * 1.1, expr='sad', **SARAH)
    p1 = portrait(X(.08), Y(.12), 260, 210, f'<rect x="{X(.08)}" y="{Y(.12)}" width="300" height="300" fill="#DCCFB8"/>' + g(X(.08) + 130, Y(.12) + 150, .9, f'<ellipse rx="70" ry="34" fill="#F4EFE2" stroke="{INK}" stroke-width="3"/><circle cx="-40" cy="-14" r="22" fill="#F3CDA1" stroke="{INK}" stroke-width="3"/>'))
    p2 = portrait(X(.56), Y(.12), 260, 210, f'<rect x="{X(.56)}" y="{Y(.12)}" width="300" height="300" fill="#DCCFB8"/>' + person(X(.56) + 130, Y(.12) + 250, .55, skin='white', suit='black', hair='side', hair_col='dark', moustache='dark'))
    o += popin(p1, t1, (X(.08) + 130, Y(.2))) + popin(p2, t2, (X(.56) + 130, Y(.2)))
    o += popin(sign(X(.72), Y(.33), 'RIFLE FAMILY', size=38, fill=GOLD), wt(sh, 'Winchester'), (X(.72), Y(.33)))
    return S(sh, o)
@b
def _w06(sh): return t_stat(sh, '$20 MILLION', 'INHERITED', yard() + mansion(1) + overlay_dark(.2), word='$20', col=GREEN)
@b
def _w07(sh):
    st, en, d = span(sh)
    o = yard() + mansion(4)
    o += G(wing(X(.62), Y(.78), X(.3), Y(.24), True, True, 3), [[0, {'sy': 0}], [wt(sh, 'didn'), {'sy': 0}], [wt(sh, 'didn') + .6, {'sy': 1}, 'b']], (X(.77), Y(.78)))
    for i, x in enumerate((.2, .45)):
        o += person(X(x), Y(.92), 1.1, expr='determined', arms='up', flip=i == 1, **CARP)
        o += G(hammer(X(x) + (60 if i == 0 else -60), Y(.92) - 260, .9), wiggle(0, d, 25, .35), (X(x), Y(.92) - 230))
        for k in range(int(d / .35)): fx('click', sh, k * .35 + i * .17, .4)
    return S(sh, o, 'push', 1.05)
@b
def _w08(sh):
    st, en, d = span(sh)
    o = interior() + stairs_to_ceiling(X(.1), Y(.74), 9, 52, 54) + ceiling(Y(.42))
    o += popin(price_box(X(.5), Y(.86), 'STAIRS TO THE CEILING', fill=RED, size=38), wt(sh, 'ceiling'), (X(.5), Y(.86)))
    return S(sh, o, cam=push(d, 1.12, ty1=40), o=(X(.6), Y(.35)))
@b
def _w09(sh):
    l1, l2 = sh['lines'][0], sh['lines'][1]
    o = interior() + stairs_to_ceiling(X(.1), Y(.74), 9, 52, 54) + ceiling(Y(.42))
    o += person(X(.25), Y(.98), 1.3, expr='surprised', arms='point_r', look=5, talk=(l1['t0'], l1['t1']), **TOURIST)
    o += person(X(.75), Y(.98), 1.3, expr='smug', look=-5, flip=True, talk=(l2['t0'], l2['t1']), **CARP)
    o += say(X(.5), Y(.4), 'Where does this\nstaircase go?', 50, to=(X(.27), Y(.98) - 250 * 1.3), kf=appear(l1['t0']) + vanish(l1['t1'] + .2))
    o += say(X(.5), Y(.4), 'Up.\nThen nowhere.', 56, to=(X(.73), Y(.98) - 250 * 1.3), kf=appear(l2['t0']))
    return S(sh, o, 'pan')
@b
def _w10(sh):
    t1, t2 = wt(sh, 'Doors'), wt(sh, 'Windows')
    o = interior()
    bricks = f'<rect x="{X(.12)}" y="{Y(.34)}" width="200" height="{Y(.4)}" fill="#B5553F" stroke="{INK}" stroke-width="3"/>' + ''.join(f'<path d="M{X(.12)} {Y(.34) + k * 30} H{X(.12) + 200}" stroke="#7E3A2A" stroke-width="3"/>' for k in range(1, 18))
    o += bricks + G(door(X(.12), Y(.34), 200, Y(.4), '#7A5236'), [[0, {'sx': 1}], [t1 + .2, {'sx': 1}], [t1 + .6, {'sx': .15}, 'o']], (X(.12), Y(.5)))
    o += popin(window(X(.58), Y(.36), 220, 240, '#D9C7A0') + caps(X(.58) + 110, Y(.36) + 120, 'MORE\nHOUSE', 34), t2, (X(.68), Y(.46)))
    o += popin(caps(X(.26), Y(.24), 'DOOR → WALL', 40, RED), t1 + .6, (X(.26), Y(.24))) + popin(caps(X(.74), Y(.24), 'INSIDE WINDOW', 40, RED), t2 + .3, (X(.74), Y(.24)))
    return S(sh, o)
@b
def _w11(sh):
    st, en, d = span(sh)
    o = fill_bg('#3A2D4A') + f'<rect x="-200" y="{Y(.7)}" width="{W() + 400}" height="{H()}" fill="#5A3E5E"/>'
    o += person(X(.32), Y(.86), 1.4, expr='closed', arms='hold', **MEDIUM) + crystal_ball(X(.62), Y(.7), 1.3)
    o += person(X(.84), Y(.86), 1.2, expr='worried', flip=True, look=-4, **SARAH)
    o += ''.join(G(wisp(X(x), Y(.6), .55), [[0, {'o': 0}], [wt(sh, 'ghosts') + i * .3, {'o': 0}], [wt(sh, 'ghosts') + i * .3 + .5, {'o': 1}]], (X(x), Y(.6))) for i, x in enumerate((.48, .62, .76)))
    o += gbub(sh, X(.45), Y(.2), 'basically:\nkeep building,\nor else!', (X(.32), Y(.48)), wt(sh, 'unless'), 46)
    o += popin(sign(X(.5), Y(.42), 'THE STORY GOES...', size=40, fill='#F2EEE4', col='#6B4A7A'), .2, (X(.5), Y(.42)))
    return S(sh, o)
@b
def _w12(sh):
    t = wt(sh, 'legend')
    o = info_bg() + person(X(.5), Y(.86), 1.6, expr='smug', arms='shrug', **HISTORIAN)
    o += G(document(X(.5), Y(.24), 420, 240, 'THE MEDIUM STORY', 3, stamp='LEGEND'), slam(t), (X(.5), Y(.24))); fx('thud', sh, t + .12, .8)
    o += label(sh, X(.5), Y(.44), 'historians', (X(.5), Y(.52)), .3)
    return S(sh, o)
@b
def _w13(sh):
    o = yard() + mansion() + overlay_dark(.25)
    for i, (w_, txt, col) in enumerate((('160', '160 ROOMS', '#5E6B78'), ('10,000', '10,000 WINDOWS', '#3E6FA8'), ('2,000', '2,000 DOORS', RED))):
        t = wt(sh, w_); o += popin(price_box(X(.5), Y(.18 + i * .12), txt, fill=col, size=54), t, (X(.5), Y(.18 + i * .12))); fx('pop', sh, t)
    return S(sh, o, 'push', 1.04)
@b
def _w14(sh):
    t = wt(sh, 'September')
    o = interior('#C9B89A') + person(X(.5), FY + 40, P * 1.05, expr='closed', **SARAH)
    o += popin(stat_card(X(.5), Y(.18), 'SEPT. 5, 1922', '', '#5E6B78', size=58), t, (X(.5), Y(.18)))
    o += G(hammer(X(.78), Y(.8), 1.2, 90), [[0, {'ty': -140, 'r': 0}], [t, {'ty': -140}], [t + .5, {'ty': 0}, 'b']], (X(.78), Y(.8)))
    fx('thud', sh, t + .5, .5)
    return S(sh, o, 'push', 1.05)
@b
def _w16(sh):
    o = yard() + mansion() + crowd(X(.05), X(.95), Y(.92), 2, 1.0, seed=3)
    o += popin(sign(X(.5), Y(.2), 'WINCHESTER\nMYSTERY HOUSE', size=48, fill=GOLD), wt(sh, 'Winchester'), (X(.5), Y(.2)))
    o += popin(price_box(X(.82), Y(.36), '1923', fill='#5E6B78', size=44), wt(sh, 'next'), (X(.82), Y(.36))); fx('crowd', sh, .1, .4)
    return S(sh, o, 'pull')
@b
def _w17(sh):
    st, en, d = span(sh)
    o = interior() + stairs_to_ceiling(X(.1), Y(.74), 9, 52, 54) + ceiling(Y(.42)) + overlay_dark(.35)
    o += G(wisp(X(.82), Y(.42) + 80, .8), [[0, {'o': 0}], [d * .4, {'o': 0}], [d * .4 + .6, {'o': 1}]], (X(.82), Y(.38)))
    return S(sh, o, cam=push(d, 1.15), o=(X(.75), Y(.4)))
@b
def _w18(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.05, 2.6, expr='grin', arms='up', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)
