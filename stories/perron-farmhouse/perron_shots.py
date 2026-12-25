"""Short: The Perron farmhouse (9:16), Harrisville / Burrillville, Rhode Island. Legend framing: every haunting claim is "the family said"
or "they said". The film is never named and none of its characters, posters or imagery appear; only a generic film reel.
Roger and Carolyn Perron, Ed and Lorraine Warren and Bathsheba Sherman are generic cast with labels. The daughters are small background
figures. Nobody is hurt on screen; the bed tilts, the broom slides."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
for p in ('greenbrier-ghost', 'lizzie-borden'): sys.path.insert(0, os.path.join(_D, '..', p))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib'))
from lizzie_shots import *
B.clear()

ROGER = dict(skin='peach', suit=('#6E5A3A', '#56462C'), hair='side', hair_col='dark', moustache='dark', tie=None, shirt='#E9E2D0')
CAROLYN = dict(skin='peach', suit='teal', hair='long', hair_col='dark', tie=None, lapels=False)
GIRLS = [dict(skin='peach', suit=c, hair=h, hair_col=hc, tie=None, lapels=False) for c, h, hc in
         (('pink', 'long', 'brown'), ('orange', 'bun', 'dark'), ('green', 'long', 'blonde'), ('blue', 'swoop', 'brown'), ('maroon', 'bun', 'auburn'))]
ED = dict(skin='white', suit='grey', hair='side', hair_col='grey', moustache='grey', tie='#2F3D5C')
LORRAINE = dict(skin='white', suit=('#5B4A7A', '#483B62'), hair='swoop', hair_col='brown', tie=None, lapels=False)
BATH = dict(skin='white', suit=('#6E5A4A', '#57463A'), hair='bun', hair_col='grey', tie=None, lapels=False, extras=hicollar())
GUIDE1 = dict(skin='white', suit='hoodie', hair='swoop', hair_col='brown', tie=None, lapels=False)
GUIDE2 = dict(skin='white', suit='navy', hair='long', hair_col='blonde', tie=None, lapels=False)


def trees(hz, seed=2):
    o = ''
    for i, xx in enumerate((.04, .2, .86, .96)):
        o += tree(X(xx), hz + 6, .9 + .2 * (i % 2))
    return o


def farm(night=False, glow=False, s=1.1):
    hz = Y(.66)
    o = fill_bg(NIGHT_SKY if night else '#A9C7D6')
    if night: o += stars(40) + moon(X(.82), Y(.12), 30)
    o += trees(hz) + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#2C3A3A" if night else "#7DA05E"}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
    o += farmhouse(X(.5), hz + 20, s, glow=glow, smoke=not night)
    o += ''.join(f'<ellipse cx="{x}" cy="{hz + 60}" rx="40" ry="16" fill="#9A9C9E" stroke="{INK}" stroke-width="2"/>' for x in range(-20, int(W()) + 60, 74))
    if night: o += overlay_dark(.18)
    return o


def reel(x, y, s=1):
    holes = ''.join(f'<circle cx="{36 * math.cos(a):.0f}" cy="{36 * math.sin(a):.0f}" r="14" fill="#1E2230"/>' for a in [i * 1.2566 for i in range(5)])
    return g(x, y, s, f'<circle r="70" fill="#5A5E66" stroke="{INK}" stroke-width="4"/>{holes}<circle r="10" fill="#1E2230"/>'
                      f'<path d="M60 40 Q120 60 150 20" stroke="#2B2C30" stroke-width="22" fill="none"/>')


def broom(x, y, s=1, rot=0):
    return g(x, y, s, f'<rect x="-6" y="-260" width="12" height="200" fill="#B8864E" stroke="{INK}" stroke-width="2.4"/>'
                      f'<path d="M-30 0 L-14 -64 H14 L30 0 Z" fill="#E2C46A" stroke="{INK}" stroke-width="3"/>'
                      + ''.join(f'<path d="M{k} -6 L{k * .5} -60" stroke="#B89A3E" stroke-width="2"/>' for k in (-18, -6, 6, 18)), rot=rot)


def dirt(x, y, s=1): return g(x, y, s, f'<path d="M-40 0 Q-20 -30 0 -34 Q20 -30 40 0 Z" fill="#6B4A31" stroke="{INK}" stroke-width="2.4"/>')


def stink(x, y, t0):
    return G(''.join(f'<path d="M{x + dx} {y} q-14 -24 0 -48 q14 -24 0 -48" stroke="#7FBF6A" stroke-width="6" fill="none" stroke-linecap="round"/>' for dx in (-40, 0, 40)),
             [[0, {'o': 0, 'ty': 20}], [t0, {'o': 0, 'ty': 20}], [t0 + .4, {'o': .9, 'ty': 0}, 'o']])


def witch(x, y, s=1, op=.85, hat=True):
    p = person(0, 0, 1, skin=('#3A3D44', '#2B2E33'), suit=('#1E2026', '#15161A'), hair='long', hair_col='#15161A', tie=None, lapels=False, expr='smug')
    hat_ = f'<path d="M-60 {HEAD_C - 30} H60 L20 {HEAD_C - 44} L-8 {HEAD_C - 140} L-20 {HEAD_C - 44} Z" fill="#15161A" stroke="{INK}" stroke-width="3"/>'
    return f'<g transform="translate({x} {y}) scale({s})" opacity="{op}">{p}{hat_ if hat else ""}</g>'


def seance_table(x, y, w=460):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="44" fill="{WOOD_D}" stroke="{INK}" stroke-width="{LW2}"/>'
            f'<rect x="{x - 14}" y="{y + 30}" width="28" height="110" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>'
            + candle(x - 90, y - 4, 1.1) + candle(x + 90, y - 4, 1.1))


def cracked(x, y, s=1):
    return g(x, y, s, f'<path d="M-60 0 V-130 Q0 -190 60 -130 V0 Z" fill="#A6A8AA" stroke="{INK}" stroke-width="4"/>'
                      f'<path d="M-10 -168 L6 -130 L-12 -96 L10 -60 L-4 -20" stroke="{INK}" stroke-width="4" fill="none"/>'
                      f'<path d="M30 -150 L40 -120 L26 -100" stroke="{INK}" stroke-width="3" fill="none"/>'
                      + caps(-28, -70, '1885', 20))


def beam(x, y, ang, L=260):
    import math as m
    x1, y1 = x + L * m.cos(m.radians(ang - 10)), y + L * m.sin(m.radians(ang - 10))
    x2, y2 = x + L * m.cos(m.radians(ang + 10)), y + L * m.sin(m.radians(ang + 10))
    return f'<path d="M{x} {y} L{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f} Z" fill="#F7E8A0" opacity=".35"/>'


def girls_row(y, t0=None):
    o = ''
    for i, k in enumerate(GIRLS):
        x = X(.2 + i * .15)
        fig = person(x, y, .62 + .04 * (i % 3), expr='happy', look=(i - 2) * 2, **k)
        o += G(fig, pop(t0 + i * .1)) if t0 is not None else fig
    return o


# ================================================================= shots
@b
def _p01(sh):
    t1, t2 = wt(sh, 'movie'), wt(sh, 'woman')
    o = farm(True, True, 1.0) + popin(reel(X(.24), Y(.2), 1.0), t1, (X(.24), Y(.2)))
    o += popin(cracked(X(.76), Y(.3), 1.1) + text(X(.76), Y(.12), '?', 120, SCRIPT_B, '#F2D35C'), t2, (X(.76), Y(.24)))
    fx('whoosh', sh, t1, .5)
    return S(sh, o, cam=push(span(sh)[2], 1.08))
@b
def _p02(sh):
    o = t_place(sh, farm(False, False, 1.1), 'Harrisville, Rhode Island.')
    return o
@b
def _p03(sh):
    t1, t2 = wt(sh, 'five'), wt(sh, 'ten')
    fp = FY - 70
    o = farm(False, False, .8) + person(X(.25), fp, P * .95, expr='happy', look=4, **ROGER) + person(X(.75), fp, P * .95, expr='happy', look=-4, **CAROLYN)
    o += girls_row(FY + 30, t1)
    o += label(sh, X(.24), Y(.24), 'Roger Perron', (X(.25), fp - 290 * P * .95), wt(sh, 'Roger'))
    o += G(label(sh, X(.74), Y(.24), 'Carolyn Perron', (X(.75), fp - 290 * P * .95), wt(sh, 'Carolyn')), appear(wt(sh, 'Carolyn')))
    o += boxpop(sh, X(.28), Y(.12), '1970s', '1970s', fill='#5E6B78', size=40)
    o += boxpop(sh, X(.5), Y(.56), '5 DAUGHTERS', tt=t1, fill=RED, size=34) + boxpop(sh, X(.7), Y(.12), 'ABOUT 10 YEARS', tt=t2, fill='#2F4A6B', size=34)
    return S(sh, o, 'push')
@b
def _p04(sh):
    t1, t2 = wt(sh, 'broom'), wt(sh, 'dirt')
    o = kitchen() + G(broom(X(.3), Y(.7), 1.3, -8), [[0, {'tx': 0}], [t1, {'tx': 0}], [t1 + 1.2, {'tx': 280}, 'io']])
    o += ''.join(popin(dirt(X(.25 + i * .25), Y(.72), 1.2), t2 + .2 * i, (X(.25 + i * .25), Y(.71))) for i in range(3))
    o += G(caps(X(.5), Y(.16), 'the family said', 44, '#F2EBD0', stroke=INK, sw=6), pop(.2), (X(.5), Y(.16)))
    fx('whoosh', sh, t1, .4)
    return S(sh, o, 'push')
@b
def _p05(sh):
    t1, t2 = wt(sh, 'lifted'), wt(sh, 'smell')
    bedg = G(bed97(X(.5), Y(.66), 420, '#5C6E8A'), [[0, {'r': 0}], [t1, {'r': 0}], [t1 + .4, {'r': -7}, 'o'], [t1 + 1.0, {'r': 0}, 'b']], (X(.5), Y(.66)))
    o = plank_room(True) + bedg + stink(X(.5), Y(.5), t2)
    o += G(caps(X(.5), Y(.16), 'they said', 44, '#F2EBD0'), pop(.2), (X(.5), Y(.16)))
    fx('thud', sh, t1 + .4, .7)
    return S(sh, o, 'push', 1.07)
@b
def _p06(sh):
    t = wt(sh, 'seance')
    o = plank_room(True) + person(X(.24), FY + 20, P * .9, expr='determined', look=6, arms='present', **ED) + person(X(.76), FY + 20, P * .9, expr='closed', look=-6, arms='up', **LORRAINE)
    o += seance_table(X(.5), Y(.66))
    o += label(sh, X(.2), Y(.15), 'Ed Warren', (X(.24), FY + 20 - 290 * P * .9), wt(sh, 'Ed'))
    o += G(label(sh, X(.72), Y(.27), 'Lorraine Warren', (X(.76), FY + 20 - 290 * P * .9), wt(sh, 'Lorraine')), appear(wt(sh, 'Lorraine')))
    o += popin(sign(X(.5), Y(.4), 'SEANCE', size=44, fill='#5B4A7A', col='#FFFFFF'), t, (X(.5), Y(.4)))
    return S(sh, o, 'push')
@b
def _p07(sh):
    t = wt(sh, 'several')
    o = plank_room(True) + person(X(.68), FY + 20, P, expr='angry', look=-5, arms='cross', **ROGER)
    o += G(clock(X(.28), Y(.32), 90, 9, 0), [[0, {'r': 0}], [span(sh)[2], {'r': 0}]], (X(.28), Y(.32)))
    o += G(f'<path d="M{X(.28)} {Y(.32)} V{Y(.32) - 70}" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>', [[0, {'r': 0}], [span(sh)[2], {'r': 1080}, 'l']], (X(.28), Y(.32)))
    o += boxpop(sh, X(.5), Y(.14), 'SEVERAL HOURS', tt=t, fill='#5E6B78', size=44)
    o += label(sh, X(.7), Y(.42), 'Roger', (X(.68), FY + 20 - 290 * P), .2)
    return S(sh, o, 'push')
@b
def _p08(sh): return close(sh, dict(ROGER, expr='angry', arms='point_r'), plank_room(True))
@b
def _p09(sh):
    t1, t2 = wt(sh, 'Bathsheba'), wt(sh, 'witch')
    o = plank_room(True) + overlay_dark(.3) + f'<ellipse cx="{X(.5)}" cy="{Y(.52)}" rx="230" ry="330" fill="#BFE6FF" opacity=".22"/>' + G(witch(X(.5), FY + 40, P * 1.1, .9), fade(.1, .6))
    o += G(label(sh, X(.5), Y(.14), 'Bathsheba Sherman?', (X(.5), FY + 40 - 330 * P * 1.1), t1), appear(t1))
    o += popin(sign(X(.5), Y(.68), 'SUPPOSED WITCH', size=40, fill='#3F9A50', col='#FFFFFF'), t2, (X(.5), Y(.68)))
    return S(sh, o, 'push', 1.07)
@b
def _p10(sh):
    t = wt(sh, '1885')
    cx, fy = X(.5), H() * .66
    o = stage(cx, fy) + G(person(cx, fy, 1.9, expr='neutral', arms='hold', **BATH), fade(0, .35))
    o += label(sh, X(.3), Y(.27), 'Bathsheba\nSherman', (cx - 70, fy - 196 * 1.9), .2)
    o += boxpop(sh, cx, Y(.13), 'DIED 1885', tt=t, fill='#5E6B78', size=48)
    o += G(caps(cx, Y(.7), 'ordinary local woman', 40, '#F2EBD0'), pop(wt(sh, 'ordinary')), (cx, Y(.7)))
    return S(sh, o, 'push')
@b
def _p11(sh):
    t1, t2 = wt(sh, 'evidence'), wt(sh, 'vandals')
    o = hill_cemetery(snow=False) + cracked(X(.5), Y(.66), 2.2)
    o += slam_stamp(sh, X(.5), Y(.2), 'NO EVIDENCE', t1, size=56)
    o += G(caps(X(.5), Y(.32), 'headstone damaged', 40, '#F2EBD0', stroke=INK, sw=6), pop(t2), (X(.5), Y(.32)))
    return S(sh, o, 'push', 1.06)
@b
def _p12(sh):
    t1 = wt(sh, 'just')
    o = farm(False, False, 1.0) + popin(post_sign(X(.82), Y(.74), 'SOLD', 30), wt(sh, 'bought'), (X(.82), Y(.6)))
    o += boxpop(sh, X(.5), Y(.13), '2019', '2019', fill='#5E6B78', size=48)
    o += popin(stat_card(X(.5), Y(.27), 'UNDER $440,000', '', GREEN, size=52), t1, (X(.5), Y(.27))); fx('coins', sh, t1, .6)
    return S(sh, o, 'push')
@b
def _p13(sh):
    t = wt(sh, 'shadow')
    o = farm(True, True, 1.0)
    o += person(X(.2), FY + 60, P * .8, expr='surprised', look=6, arms='point_r', **GUIDE1) + person(X(.82), FY + 60, P * .8, expr='worried', look=-6, arms='point_l', flip=False, **GUIDE2)
    o += beam(X(.2) + 104 * P * .8, FY + 60 - 142 * P * .8, -40) + beam(X(.82) - 104 * P * .8, FY + 60 - 142 * P * .8, 220)
    o += G(witch(X(.5), Y(.66) + 4, .9, .55, hat=False), fade(t, .5))
    o += popin(sign(X(.5), Y(.16), 'TOURS + OVERNIGHT STAYS', size=30, fill='#F2EBD0'), wt(sh, 'tours'), (X(.5), Y(.16)))
    return S(sh, o, 'push', 1.06)
@b
def _p14(sh):
    o = farm(False, False, 1.0) + boxpop(sh, X(.5), Y(.13), '2022', '2022', fill='#5E6B78', size=48)
    o += popin(stat_card(X(.5), Y(.28), 'OVER $1.5 MILLION', 'SOLD AGAIN', GREEN, size=52), wt(sh, 'million') - .4, (X(.5), Y(.28))); fx('ding', sh, wt(sh, 'million'), .6)
    return S(sh, o, 'push')
@b
def _p15(sh):
    o = close(sh, dict(CAROLYN, expr='sad'), farm(False, False, .7) + overlay_dark(.1))
    return o
@b
def _p16(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='shrug', talk=(ln['t0'], ln['t1']))
    o += popin(broom(X(.82), Y(.36), 1.0, 12), wt(sh, 'broom'), (X(.82), Y(.3)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
