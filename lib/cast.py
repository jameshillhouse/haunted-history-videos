"""Model sheet for 'The Legally Haunted House': fixed character dicts, the host mascot, ghosts and locations.
Every chapter file imports this so the cast never drifts."""
import sys, math
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'kit'))
import animlib
from cc_kit import *

# ---------------------------------------------------------------- palette / grade
NIGHT_SKY, NIGHT_GROUND = '#1E2A44', '#2C3A3A'
HOUSE_BLUE = ('#6F8FB8', '#57769C')
TRIM = '#F2EEE4'
GHOST_SKIN = ('#EEF5F9', '#C9DAE4')
GHOST_SUIT = ('#DCE8EF', '#B9CDD9')

# ---------------------------------------------------------------- extras
def eye_bags(look=0):
    """The host's tired eyes: two soft arcs under the eyes."""
    ey = HEAD_C - 2
    return ''.join(f'<path d="M{x + look - 9} {ey + 10} Q{x + look} {ey + 16} {x + look + 9} {ey + 10}" stroke="#8C6B5A" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
                   for x in (-14, 14))


def tweed():
    """Herringbone flecks on the jacket body."""
    o = []
    for r, y in enumerate(range(-140, -62, 13)):
        for x in range(-34, 36, 12):
            dx = 4 if (r + x // 12) % 2 else -4
            o.append(f'<path d="M{x} {y} l{dx} 6" stroke="#4A3324" stroke-width="1.6" opacity=".55"/>')
    o.append('<path d="M-40 -100 Q-30 -96 -22 -100 M22 -100 Q30 -96 40 -100" stroke="#3E2A1D" stroke-width="2"/>')  # pocket flaps
    return ''.join(o)


def pearls():
    return ''.join(f'<circle cx="{14 * math.sin(a):.1f}" cy="{-146 + 9 * math.cos(a):.1f}" r="3.4" fill="#FBF8F0" stroke="{INK}" stroke-width="1.2"/>'
                   for a in [math.pi * (-.5 + i / 8) for i in range(9)])


def briefcase():
    return (f'<rect x="56" y="-72" width="44" height="32" rx="4" fill="#5A3A24" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M70 -72 v-6 h16 v6" fill="none" stroke="{INK}" stroke-width="3"/><path d="M54 -76 L62 -72" stroke="{INK}" stroke-width="3"/>')


def tricorn(col='#C9D6DE'):
    """Revolutionary War three-cornered hat, seen from the front: two side points and a front peak, brim turned up."""
    cy = HEAD_C
    return (f'<path d="M-66 {cy - 30} Q-40 {cy - 58} -20 {cy - 74} Q0 {cy - 92} 20 {cy - 74} Q40 {cy - 58} 66 {cy - 30} '
            f'Q30 {cy - 46} 0 {cy - 24} Q-30 {cy - 46} -66 {cy - 30} Z" fill="{col}" stroke="{INK}" stroke-width="{LW}" stroke-linejoin="round"/>'
            f'<path d="M-52 {cy - 38} Q-26 {cy - 48} 0 {cy - 32} Q26 {cy - 48} 52 {cy - 38}" stroke="#E9F0F4" stroke-width="3" fill="none"/>'
            f'<circle cx="0" cy="{cy - 30}" r="5" fill="#E9F0F4" stroke="{INK}" stroke-width="1.6"/>')


def coat_buttons():
    return ''.join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#E9F0F4" stroke="{INK}" stroke-width="1.2"/>' for x in (-10, 10) for y in (-118, -100, -82))


def cloak(col='#C24A4A'):
    return (f'<path d="M-40 -150 Q-62 -90 -58 -4 L58 -4 Q62 -90 40 -150 Q0 -160 -40 -150 Z" fill="{col}" stroke="{INK}" stroke-width="{LW}" stroke-linejoin="round" opacity=".85"/>')


def hand_temple():
    return f'<path d="M34 -136 Q60 -170 42 -204" fill="none" stroke="{INK}" stroke-width="{LW - .6}" stroke-linecap="round"/><circle cx="42" cy="-206" r="7" fill="#FFFFFF" stroke="{INK}" stroke-width="2.4"/>'


# ---------------------------------------------------------------- the cast (one dict each, reused everywhere)
HELEN = dict(skin='peach', suit='maroon', hair='bun', hair_col='auburn', tie=None, lapels=False, extras=pearls())
GEORGE = dict(skin='peach', suit='olive', hair='bald', hair_col='grey', moustache='grey', tie='#2F3D5C')
CYNTHIA = dict(skin='peach', suit='pink', hair='long', hair_col='blonde', tie=None, lapels=False)
JEFF = dict(skin='peach', suit='navy', hair='side', hair_col='dark', tie='#E3B53A', shirt='#DDE8F4')            # yellow power tie = his trait
PATRICE = dict(skin='peach', suit='teal', hair='long', hair_col='dark', tie=None, lapels=False)
# named side characters: white faces + one costume cue
RUBIN = dict(skin='white', suit='black', hair='bald', hair_col='grey', glasses=True, tie=None)                   # robe, round glasses
SMITH = dict(skin='white', suit='black', hair='side', hair_col='grey', beard='grey', tie=None)                   # robe, beard
LEHNER = dict(skin='white', suit='black', hair='swoop', hair_col='grey', moustache='grey', tie=None)              # robe, moustache
AGENT = dict(skin='white', suit='brown', hair='swoop', hair_col='blonde', tie='#C0392F')
INSPECTOR = dict(skin='white', suit='orange', hair='none', hat='hard', hat_col='#F2C230', tie=None, lapels=False)
ARCHITECT = dict(skin='white', suit='grey', hair='curly', hair_col='brown', glasses=True, tie=None,
                 extras='<path d="M-14 -152 L0 -144 L14 -152 L14 -136 L0 -144 L-14 -136 Z" fill="#C0392F" stroke="#161616" stroke-width="2"/>')
KID = dict(skin='white', suit='green', hair='spiky', hair_col='brown', tie=None, lapels=False)
KRESKIN = dict(skin='white', suit='black', hair='swoop', hair_col='dark', tie='#6B4A7A', arms='down', extras=hand_temple())
# the host / narrator mascot: short dark hair, glasses, tweed jacket, tired eyes
HOST = dict(skin='peach', suit=('#8A6A4A', '#6E5238'), shirt='#F1ECE0', tie='#3F5A3A', hair='side', hair_col='black',
            glasses=True, extras=tweed() + eye_bags())


def host(x, y, s=1, expr='neutral', arms='down', talk=None, flip=False, look=0):
    d = dict(HOST)
    d['extras'] = tweed() + eye_bags(look)
    return person(x, y, s, expr=expr, arms=arms, talk=talk, flip=flip, look=look, **d)


def ghost(x, y, s=1, kind='soldier', expr='happy', opacity=.62, arms='down', flip=False):
    """Pale, see-through spirits with a cold glow. soldier = Revolutionary War man (tricorn), lady = red cloak."""
    if kind == 'soldier':
        p = person(0, 0, 1, skin=GHOST_SKIN, suit=('#B8C8D8', '#9AAEC2'), hair='side', hair_col='#E4ECF0', tie=None, shirt='#FFFFFF',
                   expr=expr, arms=arms, extras=coat_buttons() + tricorn())
    else:
        p = person(0, 0, 1, skin=GHOST_SKIN, suit=GHOST_SUIT, hair='long', hair_col='#E4ECF0', tie=None, lapels=False,
                   expr=expr, arms=arms, body=None, extras='')
        p = p.replace('<ellipse cx="0" cy="2"', '<ellipse cx="0" cy="2"', 1)
        p = f'<g>{cloak()}</g>' + p
    glow = f'<ellipse cx="0" cy="-130" rx="90" ry="160" fill="#BFE6FF" opacity=".18"/>'
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})" opacity="{opacity}">{glow}{p}</g>'


# ---------------------------------------------------------------- locations
def victorian(x, y, s=1, night=False, shabby=False):
    """1 LaVeta Place as a generic blue Queen Anne: turret, gables, wraparound porch. (x, y) = centre of the base."""
    b, sh = HOUSE_BLUE
    if shabby: b, sh = '#8E9AA6', '#76828E'
    win = '#F2D98B' if night else '#7E95A6'
    L = LW2
    o = []
    # main body
    o.append(f'<rect x="-170" y="-300" width="340" height="300" fill="{b}" stroke="{INK}" stroke-width="{L}"/>')
    o.append(f'<rect x="90" y="-300" width="80" height="300" fill="{sh}"/>')
    # main gable roof
    o.append(f'<path d="M-190 -300 L10 -440 L190 -300 Z" fill="#3E4656" stroke="{INK}" stroke-width="{L}" stroke-linejoin="round"/>')
    o.append(f'<path d="M-40 -330 L10 -380 L60 -330 Z" fill="{TRIM}" stroke="{INK}" stroke-width="2"/><circle cx="10" cy="-344" r="10" fill="{win}" stroke="{INK}" stroke-width="2"/>')
    # turret
    o.append(f'<rect x="-250" y="-360" width="100" height="360" fill="{b}" stroke="{INK}" stroke-width="{L}"/>')
    o.append(f'<path d="M-262 -360 L-200 -480 L-138 -360 Z" fill="#3E4656" stroke="{INK}" stroke-width="{L}" stroke-linejoin="round"/>')
    o.append(f'<path d="M-200 -480 V-500" stroke="{INK}" stroke-width="3"/><circle cx="-200" cy="-503" r="5" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>')
    # siding lines
    for yy in range(-290, -10, 22):
        o.append(f'<path d="M-170 {yy} H170 M-250 {yy} H-150" stroke="{sh}" stroke-width="1.6"/>')
    # windows
    def w(wx, wy, ww=44, wh=66):
        return (f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="{win}" stroke="{TRIM}" stroke-width="6"/>'
                f'<rect x="{wx - 3}" y="{wy - 3}" width="{ww + 6}" height="{wh + 6}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
                f'<path d="M{wx + ww / 2} {wy} V{wy + wh}" stroke="{TRIM}" stroke-width="4"/>')
    for wx in (-120, -30, 60):
        o.append(w(wx, -270))
    o.append(w(-222, -320)); o.append(w(-222, -220))
    if shabby:
        o.append(f'<path d="M-30 -270 L14 -204 M14 -270 L-30 -204" stroke="{INK}" stroke-width="3"/>')
    # porch
    o.append(f'<rect x="-270" y="-130" width="460" height="16" fill="{TRIM}" stroke="{INK}" stroke-width="{L}"/>')
    for px in range(-258, 190, 64):
        o.append(f'<rect x="{px}" y="-114" width="10" height="94" fill="{TRIM}" stroke="{INK}" stroke-width="2.4"/>')
    o.append(f'<rect x="-270" y="-24" width="460" height="24" fill="#8A8178" stroke="{INK}" stroke-width="{L}"/>')
    o.append(f'<path d="M-270 -60 H190" stroke="{TRIM}" stroke-width="5"/><path d="M-270 -60 H190" stroke="{INK}" stroke-width="1.2"/>')
    o.append(door(-20, -110, 56, 88, '#5A3A28'))
    o.append(f'<path d="M-10 0 h40 v14 h-40 Z" fill="#8A8178" stroke="{INK}" stroke-width="2"/>')
    return g(x, y, s, ''.join(o))


def tree(x, y, s=1, col='#4E7A46', night=False):
    c = '#2C4A3A' if night else col
    return g(x, y, s, f'<rect x="-10" y="-90" width="20" height="90" fill="#5A3C29" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="{blob(0, -150, 80, 70, seed=int(x) % 97)}" fill="{c}" stroke="{INK}" stroke-width="3"/>')


def river(y0, night=False):
    c = '#3A5578' if night else '#7FA9C9'
    return (f'<rect x="-200" y="{y0}" width="{W() + 400}" height="70" fill="{c}"/>'
            + ''.join(f'<path d="M{x} {y0 + 24 + (x % 3) * 12} q20 -6 40 0" stroke="#FFFFFF" stroke-width="2.4" fill="none" opacity=".5"/>' for x in range(-40, W() + 40, 90)))


def moon(cx, cy, r=46):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#F4ECC8" stroke="{INK}" stroke-width="3"/><circle cx="{cx - 14}" cy="{cy - 8}" r="8" fill="#E3D9AE"/>'


def stars(n=60, seed=4):
    import random
    r = random.Random(seed)
    return ''.join(f'<circle cx="{r.uniform(0, W()):.0f}" cy="{r.uniform(0, H() * .5):.0f}" r="{r.uniform(.8, 2):.1f}" fill="#FFF" opacity="{r.uniform(.4, .9):.2f}"/>' for _ in range(n))


def house_scene(night=False, shabby=False, s=None):
    """The hero location: the Victorian at the end of a dead-end road, Hudson behind it."""
    s = s or (1.0 if W() > H() else .95)
    hz = H() * (.74 if W() > H() else .64)
    sky_c = NIGHT_SKY if night else ('#B9C9CF' if shabby else '#A9D3EA')
    o = [fill_bg(sky_c)]
    if night: o += [stars(), moon(W() * .8, H() * .16)]
    else: o += [cloud(W() * .2, H() * .14, .9), cloud(W() * .7, H() * .1, .7)]
    o.append(f'<path d="M-200 {hz - 120} Q{W() * .3} {hz - 190} {W() * .55} {hz - 130} T{W() + 200} {hz - 140} V{hz} H-200 Z" fill="{"#2A3550" if night else "#8FAE8C"}"/>')  # far bank hills
    o.append(river(hz - 70, night))
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{NIGHT_GROUND if night else "#7DA05E"}"/>')
    o.append(f'<path d="M{W() * .5 - 40} {hz} L{W() * .5 - 260} {H() + 20} H{W() * .5 + 260} L{W() * .5 + 40} {hz} Z" fill="{"#3B3F47" if night else "#A6A097"}" stroke="{INK}" stroke-width="3"/>')  # the road
    o.append(tree(W() * .14, hz + 10, 1.1, night=night)); o.append(tree(W() * .9, hz + 20, 1.2, night=night))
    o.append(victorian(W() * .55, hz + 6, s, night, shabby))
    o.append(f'<path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>')
    if night:
        o.append(f'<rect x="-200" y="-200" width="{W() + 400}" height="{H() + 400}" fill="#0E1630" opacity=".18"/>')
    return ''.join(o)


def wallpaper(col='#E9D7A8', dot='#C9A96E'):
    return fill_bg(col) + ''.join(f'<path d="M{x} {y} l8 -12 l8 12 l-8 12 Z" fill="{dot}" opacity=".55"/>'
                                  for x in range(-20, W() + 40, 70) for y in range(20, H(), 80))


def staircase(x, y, n=7, step=44, rise=40, col=WOOD):
    o = [f'<path d="M{x} {y} ' + ''.join(f'v{-rise} h{step} ' for _ in range(n)) + f'V{y} Z" fill="{col}" stroke="{INK}" stroke-width="{LW2}"/>']
    o.append(f'<path d="M{x + 10} {y - rise - 60} L{x + step * n} {y - rise * (n + 1) - 60}" stroke="{WOOD_D}" stroke-width="10" stroke-linecap="round"/>')
    for i in range(n):
        bx = x + 16 + i * step
        o.append(f'<path d="M{bx} {y - rise * (i + 1)} V{y - rise * (i + 1) - 62}" stroke="{WOOD_D}" stroke-width="4"/>')
    return ''.join(o)


def lamp(x, y, on=True):
    return (f'<path d="M{x - 30} {y - 120} L{x + 30} {y - 120} L{x + 20} {y - 160} L{x - 20} {y - 160} Z" fill="{"#F4D98A" if on else "#C9B98A"}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x} {y - 120} V{y - 10}" stroke="{INK}" stroke-width="5"/><ellipse cx="{x}" cy="{y - 6}" rx="26" ry="8" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>')


def ackley_hall(night=False):
    """Inside the house: patterned wallpaper, staircase, portrait, lamp."""
    hz = H() * (.78 if W() > H() else .7)
    o = [wallpaper('#3D4A63' if night else '#E9D7A8', '#2E3A52' if night else '#C9A96E')]
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>')
    o.append(f'<rect x="-200" y="{hz - 70}" width="{W() + 400}" height="70" fill="{PANEL}" stroke="{INK}" stroke-width="{LW2}"/>')
    if W() > H():
        o.append(staircase(W() * .55, hz, 8))
        o.append(portrait(W() * .12, H() * .14, 170, 210, person(W() * .12 + 85, H() * .14 + 260, .8, skin='white', suit='black', hair='side', hair_col='grey', moustache='grey')))
        o.append(door(W() * .36, hz - 300, 130, 300, '#6B4A31'))
        o.append(lamp(W() * .9, hz))
    else:
        o.append(staircase(W() * .3, hz, 7))
        o.append(portrait(W() * .08, H() * .1, 170, 210, person(W() * .08 + 85, H() * .1 + 260, .8, skin='white', suit='black', hair='side', hair_col='grey', moustache='grey')))
    if night: o.append(f'<rect x="-200" y="-200" width="{W() + 400}" height="{H() + 400}" fill="#0E1630" opacity=".3"/>')
    return ''.join(o)


def bed(cx, y, w=380, col='#C66B86'):
    return (f'<rect x="{cx - w / 2 - 14}" y="{y - 190}" width="24" height="190" fill="{WOOD}" stroke="{INK}" stroke-width="{LW2}"/>'
            f'<rect x="{cx + w / 2 - 10}" y="{y - 120}" width="24" height="120" fill="{WOOD}" stroke="{INK}" stroke-width="{LW2}"/>'
            f'<rect x="{cx - w / 2}" y="{y - 90}" width="{w}" height="60" rx="8" fill="#F5F1E6" stroke="{INK}" stroke-width="{LW2}"/>'
            f'<path d="M{cx - w / 2 + 90} {y - 96} H{cx + w / 2} V{y - 30} H{cx - w / 2 + 90} Z" fill="{col}" stroke="{INK}" stroke-width="{LW2}"/>'
            f'<ellipse cx="{cx - w / 2 + 50}" cy="{y - 104}" rx="44" ry="20" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/>')


def bedroom(night=True):
    hz = H() * (.8 if W() > H() else .72)
    o = [fill_bg('#3C4466' if night else '#D9C7E0'), f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>',
         f'<path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>',
         window(W() * .62 if W() > H() else W() * .3, H() * .14, 220, 200, 'night' if night else 'sky'),
         f'<ellipse cx="{W() * .34 if W() > H() else W() * .5}" cy="{hz + 50}" rx="260" ry="34" fill="#7C5A8A" stroke="{INK}" stroke-width="3"/>',
         bed(W() * .32 if W() > H() else W() * .5, hz + 10, 380 if W() > H() else 420),
         f'<rect x="{W() * .5 if W() > H() else W() * .78}" y="{hz - 90}" width="90" height="90" fill="{WOOD_D}" stroke="{INK}" stroke-width="{LW2}"/>',
         lamp(W() * .5 + 45 if W() > H() else W() * .78 + 45, hz - 90, on=not night),
         portrait(W() * .08, H() * .16, 150, 120, '<rect width="2000" height="2000" fill="#C9B26A"/>'),
         calendar(W() * .86 if W() > H() else W() * .2, H() * .5, 'APRIL', w=150) if W() > H() else '']
    return ''.join(o)


def courtroom(judges=None, exprs=None):
    """Appellate courtroom: dark panelling, raised bench, generic round seal (no real emblem)."""
    hz = H() * (.82 if W() > H() else .74)
    o = [fill_bg('#6E5240')]
    for xx in range(-160, W() + 200, 160):
        o.append(f'<rect x="{xx + 12}" y="40" width="136" height="{hz - 200}" fill="none" stroke="#4E3828" stroke-width="3"/>')
    o.append(f'<circle cx="{W() / 2}" cy="{H() * .2}" r="70" fill="{GOLD}" stroke="{INK}" stroke-width="{LW2}"/><circle cx="{W() / 2}" cy="{H() * .2}" r="50" fill="none" stroke="#8A6A2A" stroke-width="3"/>'
             + caps(W() / 2, H() * .2, 'LAW', 30, '#5A4012'))
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#4E3121"/>')
    if judges: o.append(bench_judges(judges, exprs))
    o.append(f'<rect x="{W() * .08}" y="{hz - 190}" width="{W() * .84}" height="190" fill="{WOOD_D}" stroke="{INK}" stroke-width="{LW2}"/>'
             f'<rect x="{W() * .06}" y="{hz - 206}" width="{W() * .88}" height="20" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="{LW2}"/>')
    for k in range(5):
        px = W() * (.14 + k * .18)
        o.append(f'<rect x="{px}" y="{hz - 160}" width="{W() * .14}" height="130" fill="none" stroke="#3A2418" stroke-width="2.4"/>')
    return ''.join(o)


def bench_judges(names, exprs=None, s=None):
    """Judges seated behind the bench (draw after courtroom()). names = list of cast dicts."""
    hz = H() * (.82 if W() > H() else .74)
    s = s or (1.0 if W() > H() else .8)
    n = len(names)
    o = []
    for i, d in enumerate(names):
        x = W() * (.5 + (i - (n - 1) / 2) * (.17 if W() > H() else .19))
        dd = dict(d)
        if exprs: dd['expr'] = exprs[i]
        o.append(person(x, hz - 206 + 90 * s, s, **dd))
    return ''.join(o)


def manhattan():
    return street('#B9AE9B', '#C9D6DF', seed=21)


def florida():
    hz = H() * (.72 if W() > H() else .66)
    o = [fill_bg('#F3C27A'), f'<circle cx="{W() * .78}" cy="{H() * .22}" r="70" fill="#F7E07A" stroke="{INK}" stroke-width="3"/>',
         f'<rect x="-200" y="{hz - 40}" width="{W() + 400}" height="44" fill="#4FA3B8"/>',
         f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#EED9A6"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>']
    for px, sc in ((W() * .12, 1.0), (W() * .88, .85)):
        leaves = ''.join(f'<path d="M0 -300 Q{60 * math.cos(a):.0f} {-330 + 30 * math.sin(a):.0f} {120 * math.cos(a):.0f} {-280 + 60 * abs(math.sin(a)):.0f}" stroke="#3F7A3A" stroke-width="18" fill="none" stroke-linecap="round"/>' for a in [math.pi * (1 + i / 5) for i in range(6)])
        o.append(g(px, hz + 10, sc, f'<path d="M-8 0 Q10 -150 0 -300" stroke="#8A6440" stroke-width="22" fill="none"/>' + leaves))
    return ''.join(o)


def host_wall():
    """Plain backdrop for the host's fourth-wall asides: dusty study wall with a framed old house photo."""
    return (fill_bg('#5E5A6E') + bookshelf(-30, H() * .1, 260, H() * .9, 5)
            + portrait(W() - 300, H() * .12, 220, 170, f'<rect x="{W() - 286}" y="{H() * .12 + 14}" width="192" height="142" fill="#9AA6B2"/>'
                       + g(W() - 190, H() * .12 + 150, .22, victorian(0, 0, 1, False, True).replace('<g transform', '<g transform', 1))))


def name_tag(x, y, t, size=30):
    return caps(x, y, t, size, '#FFFFFF')
