"""Ohio State Reformatory (Short). Cast + locations for this story, then one builder per shot."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from shotlib import *

# ---------------- cast (real people: generic cast, white faces, one cue, name labels)
SCOFIELD = dict(skin='white', suit='black', hair='side', hair_col='grey', beard='grey', tie='#7C2F35')              # 1880s beard
RAMEY = dict(skin='white', suit='teal', hair='long', hair_col='dark', tie=None, lapels=False,
             extras='<rect x="-18" y="-138" width="36" height="24" rx="3" fill="#F4F1E8" stroke="#161616" stroke-width="2"/>')  # staff badge
HELEN_G = dict(skin='white', suit=('#5C6E9A', '#47587E'), hair='bun', hair_col='brown', tie=None, lapels=False, extras=pearls())
ARTHUR = dict(skin='white', suit='navy', hair='bald', hair_col='grey', moustache='grey', glasses=True, tie='#C0392F')
INMATE = dict(skin='grey', suit=('#8B8B8B', '#6E6E6E'), hair='none', tie=None, lapels=False,
              extras=''.join(f'<path d="M-44 {y} H44" stroke="#3E3E3E" stroke-width="5"/>' for y in (-140, -120, -100, -80)))
HUNTER = dict(skin='white', suit='hoodie', hair='buzz', hair_col='dark', tie=None, lapels=False)
STAFF = dict(skin='white', suit='green', hair='curly', hair_col='brown', tie=None, lapels=False)

# ---------------- locations
STONE, STONE_D, ROOF_C = '#B8A48A', '#9C8870', '#5B4A5E'


def castle(cx, y, s=1, night=False, lit=(), ghost_win=None):
    """The reformatory front: long stone block, a tall central tower pair with pointed roofs, end turrets. (cx, y) = base centre."""
    win = lambda on: '#F2D98B' if on else ('#2A3350' if night else '#6E8496')
    o = []
    o.append(f'<rect x="-330" y="-230" width="660" height="230" fill="{STONE}" stroke="{INK}" stroke-width="{LW2}"/>')
    o.append(f'<rect x="200" y="-230" width="130" height="230" fill="{STONE_D}"/>')
    o.append(f'<path d="M-344 -230 L-300 -280 H300 L344 -230 Z" fill="{ROOF_C}" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>')
    k = 0
    for row, wy in enumerate((-200, -130)):
        for wx in range(-300, 320, 56):
            if -90 < wx < 60: continue
            on = k in lit; k += 1
            o.append(f'<path d="M{wx} {wy + 50} V{wy + 12} Q{wx + 14} {wy - 4} {wx + 28} {wy + 12} V{wy + 50} Z" fill="{win(on)}" stroke="{INK}" stroke-width="2.4"/>')
    for tx in (-90, 30):   # twin central towers
        o.append(f'<rect x="{tx}" y="-430" width="60" height="430" fill="{STONE}" stroke="{INK}" stroke-width="{LW2}"/>')
        o.append(f'<path d="M{tx - 10} -430 L{tx + 30} -540 L{tx + 70} -430 Z" fill="{ROOF_C}" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>')
        for wy in (-400, -330, -260):
            o.append(f'<path d="M{tx + 18} {wy + 40} V{wy + 10} Q{tx + 30} {wy - 4} {tx + 42} {wy + 10} V{wy + 40} Z" fill="{win(False)}" stroke="{INK}" stroke-width="2.4"/>')
    o.append(f'<rect x="-30" y="-330" width="60" height="330" fill="{STONE_D}" stroke="{INK}" stroke-width="{LW2}"/>')
    o.append(f'<path d="M-40 -330 L0 -380 L40 -330 Z" fill="{ROOF_C}" stroke="{INK}" stroke-width="{LW2}"/>')
    o.append(f'<path d="M-24 0 V-70 Q0 -100 24 -70 V0 Z" fill="#4A3324" stroke="{INK}" stroke-width="3"/>')
    for tx in (-360, 330):   # end turrets
        o.append(f'<rect x="{tx}" y="-300" width="30" height="300" fill="{STONE}" stroke="{INK}" stroke-width="{LW2}"/>')
        o.append(f'<path d="M{tx - 8} -300 L{tx + 15} -350 L{tx + 38} -300 Z" fill="{ROOF_C}" stroke="{INK}" stroke-width="3"/>')
    for yy in range(-210, 0, 30):
        o.append(f'<path d="M-330 {yy} H-90 M90 {yy} H330" stroke="{STONE_D}" stroke-width="1.4"/>')
    if ghost_win:
        o.append(ghost_win)
    return g(cx, y, s, ''.join(o))


def grounds(night=False, dusk=False):
    hz = Y(.66)
    sky_c = '#1E2A44' if night else ('#E9A47E' if dusk else '#A9D3EA')
    o = fill_bg(sky_c)
    if night: o += stars() + moon(X(.82), Y(.1))
    elif not dusk: o += cloud(X(.2), Y(.1), .8) + cloud(X(.78), Y(.16), .6)
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#2C3A3A" if night else "#7DA05E"}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += f'<path d="M{X(.5) - 20} {hz} L{X(.5) - 200} {H() + 20} H{X(.5) + 200} L{X(.5) + 20} {hz} Z" fill="{"#3B3F47" if night else "#A6A097"}" stroke="{INK}" stroke-width="3"/>'
    return o


def reformatory(night=False, dusk=False, **kw):
    o = grounds(night, dusk) + castle(X(.5), Y(.66) + 4, .98, night, **kw)
    if night: o += overlay_dark(.18)
    return o


def cellblock(tiers=6, dark=False):
    """Front-on wall of stacked cells with railings: the steel cell block."""
    o = fill_bg('#3A3F48' if dark else '#8E9196')
    top, bot = Y(.12), Y(.8)
    th = (bot - top) / tiers
    for r in range(tiers):
        y0 = top + r * th
        for c in range(6):
            x0 = X(.04) + c * X(.16)
            o += f'<rect x="{x0}" y="{y0 + 8}" width="{X(.14)}" height="{th - 22}" fill="{"#1C1F24" if dark else "#4A4F58"}" stroke="{INK}" stroke-width="2.4"/>'
            o += ''.join(f'<path d="M{x0 + k * X(.14) / 6} {y0 + 8} V{y0 + th - 14}" stroke="#C9CCD0" stroke-width="3"/>' for k in range(1, 6))
        o += f'<rect x="-20" y="{y0 + th - 14}" width="{W() + 40}" height="12" fill="#6F747B" stroke="{INK}" stroke-width="2"/>'
        o += f'<path d="M-20 {y0 + th - 34} H{W() + 20}" stroke="#C9CCD0" stroke-width="3"/>'
    o += f'<rect x="-20" y="{bot}" width="{W() + 40}" height="{H()}" fill="#5A5E66"/>'
    if dark: o += overlay_dark(.3)
    return o


def flashlight(x, y, s=1, ang=-30, beam=True):
    b = (f'<path d="M30 -8 L320 -90 L320 90 L30 8 Z" fill="#FFF7C2" opacity=".35"/>' if beam else '')
    return f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">{b}<rect x="-30" y="-10" width="60" height="20" rx="5" fill="#3A3D44" stroke="{INK}" stroke-width="3"/></g>'


def corridor(col='#C9BBA0', night=True):
    hz = Y(.74)
    o = fill_bg(col) + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#6B5A4A"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
    o += door(X(.08), hz - 300, 150, 300, '#6B4A31') + door(X(.7), hz - 300, 150, 300, '#6B4A31')
    if night: o += overlay_dark(.35)
    return o


def pipe(x, y, s=1):
    return g(x, y, s, f'<path d="M-50 0 H10 Q30 0 30 -20 V-46 H64 V-16 Q64 24 20 24 H-50 Z" fill="#6B452E" stroke="{INK}" stroke-width="3"/>')


def smoke(x, y, s=1):
    return g(x, y, s, '<path d="M0 0 C-30 -40 30 -70 0 -110 C-30 -150 30 -180 0 -220" fill="none" stroke="#E9EEF2" stroke-width="12" stroke-linecap="round" opacity=".75"/>')


def clapboard(x, y, s=1, rot=0):
    stripes = ''.join(f'<path d="M{-80 + k * 32} -60 l20 -24 h16 l-20 24 Z" fill="#FFFFFF"/>' for k in range(5))
    return g(x, y, s, f'<rect x="-80" y="-60" width="160" height="110" fill="#2B2B2E" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M-80 -60 L-74 -90 L86 -86 L80 -60 Z" fill="#2B2B2E" stroke="{INK}" stroke-width="3"/>{stripes}'
                      + caps(0, -12, 'SCENE 1', 26, '#FFFFFF') + caps(0, 22, 'TAKE 1', 22, '#FFFFFF'), rot=rot)


def movie_camera(x, y, s=1):
    return g(x, y, s, f'<rect x="-70" y="-60" width="130" height="80" rx="8" fill="#3A3D44" stroke="{INK}" stroke-width="3"/>'
                      f'<circle cx="-36" cy="-86" r="30" fill="#5A5E66" stroke="{INK}" stroke-width="3"/><circle cx="24" cy="-86" r="30" fill="#5A5E66" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M60 -40 L100 -56 V4 L60 -12 Z" fill="#3A3D44" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M-10 20 L-50 150 M-10 20 L30 150 M-10 20 V150" stroke="{INK}" stroke-width="6"/>')


def rose(x, y, s=1):
    return g(x, y, s, f'<path d="M0 0 V60" stroke="#3F7A3A" stroke-width="6"/><circle r="20" fill="#C0392F" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M-8 -4 Q0 -14 8 -4 Q0 6 -8 -4" fill="none" stroke="#7E1F1A" stroke-width="2.4"/>')


def cal_page(x, y, txt, s=1):
    return g(x, y, s, f'<rect x="-90" y="-100" width="180" height="200" fill="#F4F1E8" stroke="{INK}" stroke-width="3"/><rect x="-90" y="-100" width="180" height="46" fill="{RED}" stroke="{INK}" stroke-width="3"/>' + caps(0, 20, txt, 64))


# ---------------- shots
@b
def _r01(sh):
    t = wt(sh, 'castle')
    return S(sh, reformatory(dusk=True, lit=(2, 5, 9, 14)) + popin(sign(X(.5), Y(.14), 'A PRISON?', size=48, fill='#F2EEE4', col=RED), t, (X(.5), Y(.14))), 'pull')


@b
def _r02(sh):
    st, en, d = span(sh)
    o = reformatory(night=True, lit=(4,))
    for i, x in enumerate((.2, .5, .8)):
        o += person(X(x), Y(.96), 1.25, back=True, **HUNTER)
        o += G(flashlight(X(x) + 40, Y(.96) - 150, 1.2, -60 + i * 20), wiggle(0, d, 6, .8), (X(x) + 40, Y(.96) - 150))
    t = wt(sh, 'ghosts')
    o += popin(sign(X(.5), Y(.13), 'OVERNIGHT GHOST HUNT', size=40, fill='#F2EEE4', col='#6B4A7A'), t, (X(.5), Y(.13))); fx('pop', sh, t)
    return S(sh, o, 'push', 1.06)


@b
def _r03(sh):
    hz = Y(.66)
    o = grounds() + g(X(.5), hz + 4, .98, f'<rect x="-330" y="-120" width="660" height="120" fill="{STONE}" stroke="{INK}" stroke-width="{LW2}"/>'
                                             f'<rect x="-90" y="-260" width="60" height="260" fill="{STONE}" stroke="{INK}" stroke-width="{LW2}"/>')
    for x in range(int(X(.08)), int(X(.95)), 70):    # scaffolding
        o += f'<path d="M{x} {hz} V{hz - 320}" stroke="#8A6440" stroke-width="6"/>'
    for yy in (hz - 120, hz - 220, hz - 320):
        o += f'<path d="M{X(.06)} {yy} H{X(.96)}" stroke="#8A6440" stroke-width="8"/>'
    o += person(X(.78), Y(.9), 1.2, expr='determined', arms='hold', skin='white', suit='olive', hair='none', hat='cap', hat_col='#8A6440', tie=None, lapels=False)
    return t_place(sh, o, 'Mansfield, Ohio, 1886.')


@b
def _r04(sh):
    t = wt(sh, 'turn')
    o = info_bg() + person(X(.5), Y(.88), 1.8, expr='happy', arms='present', **SCOFIELD)
    bp = (f'<rect x="{X(.5) - 260}" y="{Y(.13)}" width="520" height="300" fill="#2F5C8C" stroke="{INK}" stroke-width="4"/>'
          + g(X(.5), Y(.13) + 270, .55, castle(0, 0, 1).replace(STONE, 'none').replace(STONE_D, 'none').replace(ROOF_C, 'none').replace(INK, '#E9F1F8')))
    o += popin(bp, .25, (X(.5), Y(.2)))
    o += label(sh, X(.5), Y(.42), 'Levi Scofield, architect', (X(.5) + 40, Y(.88) - 196 * 1.8 - 50), .5)
    o += popin(sign(X(.5), Y(.77), 'TURN YOUR LIFE AROUND', size=34, fill=GOLD), t, (X(.5), Y(.77))); fx('pop', sh, t)
    return S(sh, o)


@b
def _r05(sh):
    st, en, d = span(sh)
    t1, t2, t3 = wt(sh, '1896'), wt(sh, '150'), wt(sh, 'first-time')
    o = reformatory()
    walk = ''.join(person(X(.12 + i * .2), Y(.94), .95, walk=(0, d), **INMATE) for i in range(4))
    o += G(walk, [[0, {'tx': -120}], [d, {'tx': 60}, 'l']])
    o += popin(price_box(X(.3), Y(.12), '1896', fill='#5E6B78', size=50), t1, (X(.3), Y(.12))) + popin(price_box(X(.72), Y(.12), '150 INMATES', fill=GREEN, size=42), t2, (X(.72), Y(.12)))
    o += popin(sign(X(.5), Y(.7), 'FIRST-TIME OFFENDERS', size=36, fill='#F2EEE4'), t3, (X(.5), Y(.7)))
    for t in (t1, t2, t3): fx('pop', sh, t)
    return S(sh, o, 'push', 1.04)


@b
def _r06(sh):
    t = wt(sh, 'largest')
    o = cellblock() + popin(stat_card(X(.5), Y(.36), "WORLD'S LARGEST", '', GREEN, w=600, size=64), t, (X(.5), Y(.36)))
    o += popin(sign(X(.5), Y(.52), 'FREE-STANDING\nSTEEL CELL BLOCK', size=40, fill='#F2EEE4'), t + .4, (X(.5), Y(.52)))
    fx('ding', sh, t)
    return S(sh, o, cam=pull(span(sh)[2], 1.5, dur=2.2))


@b
def _r07(sh):
    t = wt(sh, '1,900')
    o = cellblock() + overlay_dark(.2) + popin(price_box(X(.5), Y(.4), 'BUILT FOR 1,900', fill='#5E6B78', size=56), t, (X(.5), Y(.4)))
    fx('pop', sh, t)
    return S(sh, o, 'push', 1.05)


@b
def _r08(sh):
    ln = line(sh)
    t = wt(sh, '3,500')
    o = cellblock() + overlay_dark(.35) + person(X(.5), Y(1.02), 2.4, expr='talk', talk=(ln['t0'], ln['t1']), **RAMEY)
    o += say(X(.5), Y(.15), 'At our worst, we were\ncloser to 3,500, which\nis a crazy number.', 46, to=(X(.5), Y(1.02) - 250 * 2.4), kf=appear(ln['t0']))
    o += label(sh, X(.26), Y(.33), 'Ashleigh Ramey', (X(.4), Y(.42)), .1)
    o += popin(price_box(X(.74), Y(.33), '3,500', fill=RED, size=60), t, (X(.74), Y(.33))); fx('thud', sh, t, .5)
    return S(sh, o, 'push', 1.04, o=(X(.5), Y(.4)))


@b
def _r09(sh):
    t = wt(sh, 'shut')
    o = fill_bg('#4A3324') + document(X(.5), Y(.46), 520, 620, 'FEDERAL COURT ORDER', 10)
    o += popin(price_box(X(.5), Y(.13), '1990', fill='#5E6B78', size=56), wt(sh, '1990'), (X(.5), Y(.13)))
    o += G(f'<g transform="rotate(-12 {X(.5)} {Y(.5)})"><rect x="{X(.5) - 170}" y="{Y(.5) - 55}" width="340" height="110" rx="8" fill="none" stroke="{RED}" stroke-width="9"/>' + caps(X(.5), Y(.5), 'CLOSED', 80, RED) + '</g>', slam(t, 2.2), (X(.5), Y(.5)))
    fx('thud', sh, t + .12, 1.0)
    return S(sh, o, cam=shake(t + .12, 8, .3))


@b
def _r10(sh):
    t = wt(sh, 'Shawshank')
    o = reformatory() + movie_camera(X(.75), Y(.82), 1.3) + G(clapboard(X(.28), Y(.82), 1.3, -6), [[0, {'r': 0}], [t - .2, {'r': 0}], [t, {'r': -4}, 'o']], (X(.28), Y(.82)))
    o += person(X(.55), Y(.98), 1.1, back=True, skin='white', suit='brown', hair='none', hat='cap', hat_col='#3A3D44')
    o += popin(sign(X(.5), Y(.13), 'HOLLYWOOD', size=56, fill=GOLD), wt(sh, 'Hollywood'), (X(.5), Y(.13)))
    fx('click', sh, t, .8)
    return S(sh, o, 'pan')


@b
def _r12(sh):
    cx, fy, s = X(.5), Y(.66), 1.9
    o = stage(cx, fy) + G(person(cx, fy, s, expr='happy', arms='hold', **HELEN_G), fade(0, .35)); fx('boom', sh, 0, .45)
    o += label(sh, cx, Y(.14), "Helen Glattke", (cx + 40, fy - 196 * s - 60), .3)
    o += popin(sign(cx, Y(.76), "THE WARDEN'S WIFE", size=36, fill=GOLD), wt(sh, 'warden'), (cx, Y(.76)))
    return S(sh, o, 'push', 1.06)


@b
def _r13(sh):
    """Gentle: a quiet room, the closet door, a calendar page. No gun shown in use, no injury."""
    t1, t2 = wt(sh, '1950'), wt(sh, 'died')
    o = corridor('#B9AFC2', night=False) + f'<rect x="{X(.7)}" y="{Y(.74) - 300}" width="150" height="40" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>'
    o += popin(cal_page(X(.38), Y(.34), '1950', 1.3), t1, (X(.38), Y(.34)))
    o += G(f'<rect x="-200" y="-200" width="{W() + 400}" height="{H() + 400}" fill="#0E1630"/>', [[0, {'o': 0}], [t2, {'o': 0}], [t2 + .8, {'o': .45}]])
    o += G(rose(X(.38), Y(.62), 1.4), fade(t2 + .2, .5))
    return S(sh, o, 'push', 1.04)


@b
def _r14(sh):
    st, en, d = span(sh)
    t = wt(sh, 'roses')
    o = corridor() + person(X(.55), Y(.94), 1.5, expr='surprised', look=-5, **STAFF)
    sw = '<path d="M0 0 C40 -30 80 10 120 -20 C160 -50 200 -10 240 -40" fill="none" stroke="#F2A6B8" stroke-width="10" stroke-linecap="round" opacity=".8"/>'
    o += G(g(X(.05), Y(.48), 1, sw) + rose(X(.12), Y(.5), .9) + rose(X(.32), Y(.42), .8), [[0, {'o': 0, 'tx': -60}], [t, {'o': 0, 'tx': -60}], [t + .6, {'o': 1, 'tx': 0}, 'o']])
    o += gbub(sh, X(.6), Y(.27), 'Roses...?', (X(.58), Y(.42)), t, 48)
    o += popin(sign(X(.5), Y(.12), 'STAFF SAY...', size=40, fill='#F2EEE4', col='#6B4A7A'), .2, (X(.5), Y(.12)))
    return S(sh, o, 'push', 1.05)


@b
def _r15(sh):
    st, en, d = span(sh)
    t1, t2 = wt(sh, '1959'), wt(sh, 'pipe')
    hz = Y(.7)
    o = room('#8E8070', WOOD, hz, wainscot=Y(.48)) + window(X(.08), Y(.14), 240, 220, 'night')
    o += label(sh, X(.58), Y(.13), 'Arthur Glattke, warden', (X(.7), Y(.3)), .1)
    o += G(person(X(.7), Y(.72), 1.4, expr='neutral', **ARTHUR), [[0, {'o': 1}], [t1 + .5, {'o': 1}], [t1 + 1.0, {'o': 0}]])
    o += chair_back(X(.7), Y(.72) + 20, w=170, h=250) if False else ''
    o += desk(X(.55), Y(.66), 520, 300) + pipe(X(.5), Y(.655), 1.1)
    o += G(smoke(X(.55), Y(.61), 1.1), [[0, {'o': 0}], [t2, {'o': 0}], [t2 + .7, {'o': 1}]] + bob(t2, d, 8, 1.4))
    o += popin(price_box(X(.28), Y(.48), '1959', fill='#5E6B78', size=50), t1, (X(.28), Y(.48)))
    fx('pop', sh, t1)
    return S(sh, o, 'push', 1.05)


@b
def _r17(sh):
    st, en, d = span(sh)
    gw = G(g(155, -175, .32, ghost(0, 0, 1, 'soldier', 'neutral', .9)), [[0, {'o': 0}], [d * .35, {'o': 0}], [d * .35 + .6, {'o': 1}]])
    o = reformatory(night=True, lit=(), ghost_win=f'<rect x="138" y="-200" width="34" height="50" fill="#F2D98B" opacity=".7"/>' + gw)
    return S(sh, o, cam=push(d, 1.6), o=(X(.5) + 155 * .98, Y(.66) - 180))


@b
def _r18(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.15, 2.6, expr='grin', arms='up', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)
