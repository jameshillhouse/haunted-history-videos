"""Villisca (Short). Non-graphic: the victims are never drawn. House, church, courts, and the house's later life only."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from shotlib import *

# ---------------- cast (generic, white faces, name labels)
DETECTIVE = dict(skin='white', suit='brown', hair='none', hat='fedora', hat_col='#5A4A3A', moustache='dark', tie='#2F3D5C')
KELLY = dict(skin='white', suit='black', hair='side', hair_col='dark', tie=None, shirt='#FFFFFF', glasses=True)
DARWIN = dict(skin='white', suit='blue', hair='bald', hair_col='grey', glasses=True, tie=None, lapels=False)
MARTHA = dict(skin='white', suit='pink', hair='curly', hair_col='grey', tie=None, lapels=False)
GUEST = dict(skin='peach', suit='orange', hair='swoop', hair_col='brown', tie=None, lapels=False)
GUEST2 = dict(skin='white', suit='teal', hair='long', hair_col='dark', tie=None, lapels=False)
HUNTER = dict(skin='white', suit='hoodie', hair='buzz', hair_col='dark', tie=None, lapels=False)

# ---------------- locations
SIDING, SIDING_D = '#F1EEE6', '#D6D1C4'


def farmhouse(cx, y, s=1, lit=None, dark=False):
    """Plain white two-storey frame house with a porch. lit = list of window indexes with lamps on (0-4)."""
    lit = lit or []
    o = [f'<rect x="-170" y="-280" width="340" height="280" fill="{SIDING}" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<rect x="100" y="-280" width="70" height="280" fill="{SIDING_D}"/>',
         f'<path d="M-190 -280 L0 -400 L190 -280 Z" fill="#5C5A5E" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>']
    for yy in range(-266, -6, 20): o.append(f'<path d="M-170 {yy} H170" stroke="{SIDING_D}" stroke-width="1.6"/>')
    wins = [(-120, -250), (40, -250), (-120, -150), (60, -150), (-20, -360)]
    for i, (wx, wy) in enumerate(wins):
        col = '#F2D98B' if i in lit else ('#26304A' if dark else '#7E95A6')
        w_, h_ = (40, 40) if i == 4 else (56, 76)
        o.append(f'<rect x="{wx}" y="{wy}" width="{w_}" height="{h_}" fill="{col}" stroke="{INK}" stroke-width="3"/><path d="M{wx + w_ / 2} {wy} V{wy + h_}" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<rect x="-190" y="-84" width="380" height="14" fill="{SIDING}" stroke="{INK}" stroke-width="3"/>')
    for px in range(-182, 190, 60): o.append(f'<rect x="{px}" y="-70" width="8" height="60" fill="{SIDING}" stroke="{INK}" stroke-width="2"/>')
    o.append(door(-26, -74, 52, 74, '#6B4A31'))
    o.append(f'<rect x="-190" y="-12" width="380" height="12" fill="#8A8178" stroke="{INK}" stroke-width="3"/>')
    return g(cx, y, s, ''.join(o))


WIN_XY = [(-120, -250), (40, -250), (-120, -150), (60, -150)]


def lamp_windows(cx, y, s, times):
    """Lit windows that go dark at the given local times (overlay on a dark farmhouse)."""
    o = ''
    for (wx, wy), t in zip(WIN_XY, times):
        x0, y0 = cx + wx * s, y + wy * s
        o += G(f'<rect x="{x0 + 2}" y="{y0 + 2}" width="{56 * s - 4}" height="{76 * s - 4}" fill="#F2D98B"/>', [[0, {'o': 1}], [t, {'o': 1}], [t + .25, {'o': 0}]])
    return o


def yard(night=False, dusk=False):
    hz = Y(.66)
    o = fill_bg('#1E2A44' if night else ('#C98A6E' if dusk else '#A9D3EA'))
    if night: o += stars(50, 7) + moon(X(.8), Y(.1), 38)
    elif not dusk: o += cloud(X(.25), Y(.1), .8)
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#26322E" if night else "#7DA05E"}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += tree(X(.08), hz + 20, 1.1, night=night) + tree(X(.94), hz + 10, .9, night=night)
    return o


def house_shot(night=False, dusk=False, lit=None, s=1.0):
    o = yard(night, dusk) + farmhouse(X(.5), Y(.66) + 4, s, lit, dark=night or dusk)
    if night: o += overlay_dark(.2)
    return o


def church(cx, y, s=1):
    return g(cx, y, s, f'<rect x="-150" y="-220" width="300" height="220" fill="#F1EEE6" stroke="{INK}" stroke-width="{LW2}"/>'
                       f'<path d="M-170 -220 L0 -330 L170 -220 Z" fill="#7C2F35" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>'
                       f'<rect x="-40" y="-470" width="80" height="200" fill="#F1EEE6" stroke="{INK}" stroke-width="{LW2}"/>'
                       f'<path d="M-50 -470 L0 -560 L50 -470 Z" fill="#7C2F35" stroke="{INK}" stroke-width="{LW2}"/>'
                       f'<path d="M0 -600 V-560 M-14 -586 H14" stroke="{INK}" stroke-width="5"/>'
                       f'<path d="M-20 -420 V-380 Q0 -400 20 -380 V-420 Q0 -440 -20 -420" fill="#F2D98B" stroke="{INK}" stroke-width="2"/>'
                       + ''.join(f'<path d="M{x} -150 V-80 Q{x + 20} -100 {x + 40} -80 V-150 Q{x + 20} -175 {x} -150" fill="#9FB9C8" stroke="{INK}" stroke-width="2.4"/>' for x in (-120, 80))
                       + door(-30, -110, 60, 110, '#6B4A31'))


def town(caption_=None):
    hz = Y(.62)
    o = fill_bg('#E9C79A') + cloud(X(.7), Y(.12), .8)
    o += buildings(hz, seed=31, palette=('#C9A27A', '#B5553F', '#D8CDB8', '#9C7A5A'), hmin=.18, hmax=.3)
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#B9AE9B"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="16" fill="#CFC6B6" stroke="{INK}" stroke-width="2.4"/>'
    o += post_sign(X(.78), Y(.86), 'VILLISCA', 30)
    return o


def room1912(night=False):
    hz = Y(.72)
    o = wallpaper('#3D4A63' if night else '#D9C9A6', '#2E3A52' if night else '#B9A57A')
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
    if night: o += overlay_dark(.3)
    return o


def oil_lamp(x, y, s=1, on=True):
    return g(x, y, s, f'<ellipse cx="0" cy="0" rx="34" ry="10" fill="#B88A3A" stroke="{INK}" stroke-width="3"/><path d="M-26 -4 Q-34 -50 0 -54 Q34 -50 26 -4 Z" fill="#C9A24A" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M-16 -54 Q-24 -110 0 -124 Q24 -110 16 -54 Z" fill="{"#FFF3C2" if on else "#E9EEF2"}" opacity=".85" stroke="{INK}" stroke-width="3"/>'
                      + (f'<path d="M0 -70 Q-8 -86 0 -100 Q8 -86 0 -70" fill="#F2A23A"/>' if on else ''))


def sleeping_bag(x, y, s=1, col='#3E7C7A'):
    return g(x, y, s, f'<rect x="-110" y="-30" width="220" height="60" rx="28" fill="{col}" stroke="{INK}" stroke-width="3"/><path d="M60 -30 V30" stroke="{INK}" stroke-width="2.4"/><ellipse cx="-80" cy="0" rx="26" ry="20" fill="#F4F1E8" stroke="{INK}" stroke-width="2.4"/>')


def corkboard(cx, cy, w=520, h=360):
    o = f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="#C69C6D" stroke="{INK}" stroke-width="{LW2}"/>'
    pts = [(-.3, -.25), (.25, -.3), (-.2, .2), (.3, .15), (0, -.02)]
    for i, (px, py) in enumerate(pts):
        x, y = cx + px * w, cy + py * h
        o += f'<rect x="{x - 48}" y="{y - 36}" width="96" height="72" fill="#F4F1E8" stroke="{INK}" stroke-width="2.4"/>' + caps(x, y + 2, '?', 46, RED)
    o += ''.join(f'<path d="M{cx + pts[a][0] * w} {cy + pts[a][1] * h} L{cx + pts[b][0] * w} {cy + pts[b][1] * h}" stroke="{RED}" stroke-width="3"/>' for a, b in ((0, 4), (1, 4), (2, 4), (3, 4), (0, 2)))
    return o


def flashlight(x, y, s=1, ang=-30, beam=True):
    b = (f'<path d="M30 -8 L320 -90 L320 90 L30 8 Z" fill="#FFF7C2" opacity=".35"/>' if beam else '')
    return f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">{b}<rect x="-30" y="-10" width="60" height="20" rx="5" fill="#3A3D44" stroke="{INK}" stroke-width="3"/></g>'


def meter(x, y, s=1):
    return g(x, y, s, f'<rect x="-26" y="-50" width="52" height="90" rx="8" fill="#F2C230" stroke="{INK}" stroke-width="3"/><rect x="-16" y="-38" width="32" height="26" fill="#2B2F35"/>'
                      + ''.join(f'<circle cx="{-12 + k * 12}" cy="0" r="5" fill="{c}" stroke="{INK}" stroke-width="1.6"/>' for k, c in enumerate(('#3F9A50', '#F2C230', '#C0392F'))))


# ---------------- shots
@b
def _v01(sh):
    st, en, d = span(sh)
    t = wt(sh, 'solved')
    o = house_shot(night=True) + popin(sign(X(.5), Y(.14), 'UNSOLVED', size=56, fill='#F2EEE4', col=RED), t, (X(.5), Y(.14)))
    o += popin(price_box(X(.5), Y(.25), '100+ YEARS', fill='#5E6B78', size=44), wt(sh, 'century'), (X(.5), Y(.25)))
    fx('pop', sh, t)
    return S(sh, o, cam=push(d, 1.1), o=(X(.5), Y(.5)))


@b
def _v02(sh):
    t = wt(sh, 'book')
    o = house_shot(night=True, lit=[0]) + popin(sleeping_bag(X(.5), Y(.84), 1.6), t, (X(.5), Y(.84)))
    o += popin(sign(X(.5), Y(.14), 'BOOK A NIGHT', size=52, fill=GOLD), t, (X(.5), Y(.14))); fx('ding', sh, t)
    return S(sh, o, 'push', 1.06)


@b
def _v03(sh): return t_place(sh, town(), 'Villisca, Iowa,\nJune 9, 1912.')


@b
def _v04(sh):
    t = wt(sh, 'Children')
    hz = Y(.66)
    o = yard(dusk=True) + church(X(.5), hz + 4, 1.0)
    o += popin(sign(X(.5), Y(.74), "CHILDREN'S DAY", size=44, fill='#F2EEE4', col='#3E6FA8'), t, (X(.5), Y(.74)))
    o += label(sh, X(.5), Y(.12), 'the Moore family', (X(.5), hz - 120), .3)
    fx('pop', sh, t)
    return S(sh, o, 'pull')


@b
def _v05(sh):
    t = wt(sh, 'Lena')
    o = house_shot(dusk=True, lit=[0, 1, 2, 3])
    o += label(sh, X(.5), Y(.12), 'Lena and Ina Stillinger', (X(.5) + 60, Y(.66) - 250), t)
    o += popin(price_box(X(.5), Y(.76), '+2 GUESTS', fill='#5E6B78', size=44), t + .6, (X(.5), Y(.76)))
    return S(sh, o, 'push', 1.05)


@b
def _v06(sh):
    st, en, d = span(sh)
    t = wt(sh, 'eight')
    o = house_shot(night=True) + lamp_windows(X(.5), Y(.66) + 4, 1.0, [.2, .5, .8, 1.1])
    o += popin(price_box(X(.5), Y(.16), '8 LIVES LOST', fill='#3A3D44', size=50), t, (X(.5), Y(.16)))
    o += G(f'<rect x="-200" y="-200" width="{W() + 400}" height="{H() + 400}" fill="#000"/>', [[0, {'o': 0}], [d - .8, {'o': 0}], [d, {'o': .5}]])
    fx('thud', sh, t, .35)
    return S(sh, o, cam=push(d, 1.12), o=(X(.5), Y(.5)))


@b
def _v07(sh):
    st, en, d = span(sh)
    o = room('#B9AFA0', WOOD, Y(.74)) + corkboard(X(.5), Y(.3), 560, 380)
    o += person(X(.5), Y(.96), 1.6, expr='worried', arms='chin', look=-3, **DETECTIVE)
    return S(sh, o, 'push', 1.06)


@b
def _v08(sh):
    t1, t2 = wt(sh, 'confessed'), wt(sh, 'took')
    o = courtroom() + person(X(.5), Y(.98), 1.6, expr='neutral', **KELLY)
    o += popin(price_box(X(.22), Y(.1), '1917', fill='#5E6B78', size=48), wt(sh, '1917'), (X(.22), Y(.1)))
    doc = document(X(.6), Y(.3), 300, 260, 'CONFESSION', 4)
    o += popin(doc, t1, (X(.6), Y(.3)))
    o += G(f'<g transform="rotate(-12 {X(.6)} {Y(.32)})"><rect x="{X(.6) - 150}" y="{Y(.32) - 40}" width="300" height="80" rx="8" fill="none" stroke="{RED}" stroke-width="7"/>' + caps(X(.6), Y(.32), 'TAKEN BACK', 48, RED) + '</g>', slam(t2, 2), (X(.6), Y(.32)))
    o += label(sh, X(.24), Y(.42), 'Kelly', (X(.42), Y(.52)), .3)
    fx('thud', sh, t2 + .12, .8)
    return S(sh, o, 'push', 1.04)


@b
def _v09(sh):
    t1, t2 = wt(sh, 'agree'), wt(sh, 'second')
    def box(y, txt, col, sub):
        return (f'<rect x="{X(.1)}" y="{y - 130}" width="{X(.8)}" height="260" rx="16" fill="#F4F1E8" stroke="{INK}" stroke-width="4"/>'
                + crowd(X(.18), X(.82), y + 100, 1, .6, seed=int(y)) + caps(X(.5), y - 80, sub, 36) + price_box(X(.5), y - 20, txt, fill=col, size=46))
    o = fill_bg('#4A3324') + popin(box(Y(.24), 'NO VERDICT', '#5E6B78', 'JURY 1'), .2, (X(.5), Y(.24))) + popin(box(Y(.56), 'NOT GUILTY', GREEN, 'JURY 2'), t2, (X(.5), Y(.56)))
    fx('pop', sh, .2); fx('ding', sh, t2)
    return S(sh, o, 'push', 1.04)


@b
def _v11(sh):
    t1, t2 = wt(sh, '1994'), wt(sh, 'restored')
    o = house_shot() + person(X(.26), Y(.96), 1.25, expr='happy', arms='hold', look=4, **DARWIN) + person(X(.76), Y(.96), 1.25, expr='happy', arms='point_l', flip=True, look=-4, **MARTHA)
    o += label(sh, X(.5), Y(.5), 'Darwin and Martha Linn', (X(.28), Y(.64)), wt(sh, 'Darwin'))
    o += popin(price_box(X(.5), Y(.12), '1994', fill='#5E6B78', size=52), t1, (X(.5), Y(.12)))
    o += popin(sign(X(.5), Y(.36), 'BACK TO 1912', size=44, fill=GOLD), t2, (X(.5), Y(.36)))
    fx('pop', sh, t1); fx('ding', sh, t2)
    return S(sh, o, 'push', 1.05)


@b
def _v12(sh):
    t1, t2 = wt(sh, 'water'), wt(sh, 'outlets')
    o = room1912()
    tap = g(X(.3), Y(.34), 1.6, f'<path d="M-40 0 H20 Q40 0 40 20 V40" fill="none" stroke="#9AA0A8" stroke-width="16" stroke-linecap="round"/><rect x="-20" y="-24" width="20" height="24" fill="#9AA0A8" stroke="{INK}" stroke-width="2"/>')
    plug = g(X(.7), Y(.34), 1.6, f'<rect x="-30" y="-44" width="60" height="88" rx="8" fill="#F4F1E8" stroke="{INK}" stroke-width="3"/><path d="M-8 -20 V-6 M8 -20 V-6 M-8 14 V28 M8 14 V28" stroke="{INK}" stroke-width="4"/>')
    o += popin(tap, t1 - .2, (X(.3), Y(.34))) + popin(mark(X(.3), Y(.34), False, 4.2), t1 + .2, (X(.3), Y(.34)))
    o += popin(plug, t2 - .3, (X(.7), Y(.34))) + popin(mark(X(.7), Y(.34), False, 4.2), t2 + .1, (X(.7), Y(.34)))
    o += oil_lamp(X(.5), Y(.68), 1.6)
    fx('pop', sh, t1 + .2); fx('pop', sh, t2 + .1)
    return S(sh, o, 'push', 1.04)


@b
def _v13(sh):
    t = wt(sh, 'sleeping')
    o = room1912(night=True) + oil_lamp(X(.86), Y(.72), 1.2)
    o += person(X(.28), Y(.8), 1.2, expr='neutral', look=4, **GUEST2) + person(X(.68), Y(.8), 1.2, expr='worried', look=-4, flip=True, **GUEST)
    o += popin(sleeping_bag(X(.3), Y(.88), 1.3) + sleeping_bag(X(.72), Y(.9), 1.3, '#C66B86'), t, (X(.5), Y(.88)))
    o += popin(sign(X(.5), Y(.13), 'TOURS BY DAY', size=44, fill='#F2EEE4'), wt(sh, 'tour'), (X(.5), Y(.13)))
    o += popin(sign(X(.5), Y(.23), 'OVERNIGHT STAYS', size=44, fill=GOLD), wt(sh, 'stay'), (X(.5), Y(.23)))
    return S(sh, o, 'push', 1.04)


@b
def _v14(sh):
    st, en, d = span(sh)
    ln = line(sh)
    o = room1912(night=True) + person(X(.5), Y(1.05), 2.4, expr='worried', look=-3, arms='hold', talk=(ln['t0'], ln['t1']), **GUEST)
    o += G(flashlight(X(.5) + 110, Y(1.05) - 104 * 2.4, 1.4, -20), wiggle(0, d, 8, .6), (X(.5), Y(.7)))
    o += say(X(.5), Y(.15), "So. Who's taking\nfirst watch?", 54, to=(X(.5), Y(1.05) - 250 * 2.4), kf=appear(ln['t0']))
    return S(sh, o, 'push', 1.05, o=(X(.5), Y(.4)))


@b
def _v15(sh):
    st, en, d = span(sh)
    t = wt(sh, 'ghosts')
    o = room1912(night=True) + person(X(.3), Y(.92), 1.3, expr='determined', arms='point_r', **HUNTER) + person(X(.72), Y(.92), 1.3, expr='surprised', flip=True, **GUEST2)
    o += G(meter(X(.42), Y(.6), 1.2), wiggle(0, d, 10, .3), (X(.42), Y(.6)))
    o += popin(sign(X(.5), Y(.14), 'GHOST HUNTERS', size=48, fill='#F2EEE4', col='#6B4A7A'), t, (X(.5), Y(.14)))
    return S(sh, o, 'pan')


@b
def _v16(sh):
    st, en, d = span(sh)
    t1, t2 = wt(sh, '1912'), wt(sh, 'answer')
    o = house_shot(night=True, lit=[4]) + popin(price_box(X(.5), Y(.13), '1912', fill='#5E6B78', size=52), t1, (X(.5), Y(.13)))
    o += popin(caps(X(.5), Y(.32), '?', 170, '#FFFFFF'), t2, (X(.5), Y(.32))); fx('pop', sh, t2)
    return S(sh, o, cam=pull(d, 1.3, dur=d))


@b
def _v17(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.15, 2.6, expr='neutral', arms='down', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)
