"""Short: Resurrection Mary (9:16). Legend throughout. Mary is drawn pale and see-through; no crash, death or victim shown.
Real people (Jerry Palus) are generic cast with a name label. The bar is unnamed."""
import sys, os, random
_D = os.path.dirname(os.path.abspath(__file__))
for p in ('../../lib', '../bobby-mackeys', '../greenbrier-ghost', '../bachelors-grove'): sys.path.insert(0, os.path.join(_D, p))
from mackey_shots import *
B.clear()
from grove_shots import headstone, woods
B.clear()
try: boxpop
except NameError:
    def boxpop(sh, x, y, t, word=None, tt=None, fill='#5E6B78', size=44):
        tt = tt if tt is not None else (wt(sh, word) if word else .3)
        fx('pop', sh, tt, .5)
        return popin(price_box(x, y, t, fill=fill, size=size), tt, (x, y))


def calendar_card(sh, t, tt=.2, x=None, y=None):
    x, y = x or X(.82), y or Y(.18)
    fx('paper', sh, tt, .5)
    o = (f'<rect x="{x - 110}" y="{y - 70}" width="220" height="150" rx="8" fill="#F4F1EA" stroke="{INK}" stroke-width="3"/>'
         f'<rect x="{x - 110}" y="{y - 70}" width="220" height="40" rx="8" fill="{RED}" stroke="{INK}" stroke-width="3"/>' + caps(x, y + 26, t, 40))
    return popin(o, tt, (x, y))

# ---------------------------------------------------------------- cast
MARY = dict(skin=GHOST_SKIN, suit=('#FFFFFF', '#DCE8EF'), hair='long', hair_col='#F1DB8A', tie=None, lapels=False)
PALUS = dict(skin='white', suit='brown', hair='side', hair_col='dark', tie='#C0392F')
DRIVER = dict(skin='white', suit='navy', hair='none', hat='fedora', hat_col='#3A2A20', tie='#D8A43A')
CABBIE = dict(skin='white', suit='grey', hair='none', hat='cap', hat_col='#2B2C30', tie=None, lapels=False)
GUARD = dict(skin='white', suit='black', hair='bald', hair_col='grey', moustache='grey', tie='#2B2C30')
FOLK = dict(skin='white', suit='olive', hair='curly', hair_col='grey', glasses=True, tie=None)


def mary(x, y, s=1, op=.7, expr='neutral', arms='down', flip=False, look=0):
    p = person(0, 0, 1, expr=expr, arms=arms, look=look, extras='<path d="M-44 -60 Q0 -40 44 -60 L58 -4 Q0 8 -58 -4 Z" fill="#FFFFFF" stroke="#161616" stroke-width="3"/>', **MARY)
    glow = '<ellipse cx="0" cy="-130" rx="95" ry="170" fill="#DFF3FF" opacity=".25"/>'
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})" opacity="{op}">{glow}{p}</g>'


def car(x, y, s=1, flip=False, body='#2F3D5C', lights=True, inner=''):
    """Generic 1930s sedan, side view. (x, y) = ground centre. inner = SVG drawn in the windows (car coords)."""
    o = ''
    if lights: o += '<path d="M190 -70 L420 -120 L420 -10 Z" fill="#F7E7A0" opacity=".28"/>'
    o += (f'<path d="M-190 -40 Q-200 -90 -150 -96 L-90 -100 Q-70 -170 -20 -172 L80 -172 Q120 -170 140 -110 L170 -104 Q200 -98 200 -60 L200 -36 Z" fill="{body}" stroke="{INK}" stroke-width="4"/>'
          f'<path d="M-70 -104 Q-56 -160 -20 -160 L20 -160 L20 -104 Z" fill="#9FC3D8" stroke="{INK}" stroke-width="3"/>'
          f'<path d="M32 -104 V-160 H78 Q108 -158 124 -108 Z" fill="#9FC3D8" stroke="{INK}" stroke-width="3"/>'
          + inner +
          f'<path d="M-200 -40 H200" stroke="{INK}" stroke-width="4"/><rect x="-206" y="-46" width="40" height="12" rx="4" fill="#C9CCD0" stroke="{INK}" stroke-width="2"/>'
          f'<circle cx="188" cy="-78" r="12" fill="#F7E7A0" stroke="{INK}" stroke-width="3"/>'
          + ''.join(f'<circle cx="{wx}" cy="-30" r="34" fill="#222" stroke="{INK}" stroke-width="4"/><circle cx="{wx}" cy="-30" r="14" fill="#9A9C9E" stroke="{INK}" stroke-width="2"/>' for wx in (-120, 120)))
    return g(x, y, s, o, flip)


def gate(cx, y, w=None, bent=False, night=True):
    """Iron cemetery gate between stone pillars, with headstones behind."""
    w = w or X(.7)
    o = ''.join(headstone(cx + dx, y - 40 - k * 6, .9, 0, kind) for k, (dx, kind) in enumerate(((-220, 'round'), (-60, 'cross'), (110, 'flat'), (240, 'round'))))
    o += ''.join(f'<rect x="{px - 34}" y="{y - 330}" width="68" height="330" fill="#A9A49A" stroke="{INK}" stroke-width="4"/><rect x="{px - 44}" y="{y - 350}" width="88" height="26" fill="#8E897F" stroke="{INK}" stroke-width="4"/>' for px in (cx - w / 2, cx + w / 2))
    o += f'<path d="M{cx - w / 2 + 34} {y - 280} H{cx + w / 2 - 34} M{cx - w / 2 + 34} {y - 30} H{cx + w / 2 - 34}" stroke="#1E1E1E" stroke-width="8"/>'
    xs = list(range(int(cx - w / 2 + 60), int(cx + w / 2 - 40), 34))
    for i, bx in enumerate(xs):
        mid = len(xs) // 2
        if bent and i in (mid - 1, mid):
            dx = -26 if i == mid - 1 else 26
            o += f'<path d="M{bx} {y - 300} Q{bx + dx} {y - 160} {bx} {y - 20}" stroke="#1E1E1E" stroke-width="8" fill="none"/>'
        else:
            o += f'<path d="M{bx} {y - 300} V{y - 20}" stroke="#1E1E1E" stroke-width="8"/><path d="M{bx - 8} {y - 296} L{bx} {y - 316} L{bx + 8} {y - 296}" fill="#1E1E1E"/>'
    return o


def archer(night=True, hz=None):
    hz = hz or Y(.62)
    o = fill_bg(NIGHT_SKY if night else '#A9D3EA') + (stars(40) + moon(X(.82), Y(.1), 30) if night else '')
    o += ''.join(tree(X(k), hz + 6, 1.1, '#2F4A34', night) for k in (.05, .2, .82, .96))
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#26392C"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += f'<rect x="-200" y="{hz + 60}" width="{W() + 400}" height="150" fill="#3E3E42" stroke="{INK}" stroke-width="3"/>'
    o += ''.join(f'<path d="M{x} {hz + 135} h60" stroke="#F2D35C" stroke-width="6"/>' for x in range(-40, int(W()) + 60, 140))
    return o


def ballroom():
    hz = Y(.66)
    o = fill_bg('#2E2440') + ''.join(f'<circle cx="{X(k)}" cy="{Y(.1) + (i % 2) * 40}" r="10" fill="#F7D35C" opacity=".8"/>' for i, k in enumerate((.1, .24, .38, .52, .66, .8, .94)))
    o += f'<path d="M-200 {Y(.1)} Q{X(.5)} {Y(.18)} {W() + 200} {Y(.1)}" stroke="#F7D35C" stroke-width="2" fill="none" opacity=".6"/>'
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += ''.join(f'<path d="M{x} {hz} L{x - 120} {H() + 40}" stroke="{WOOD_D}" stroke-width="3"/>' for x in range(-40, int(W()) + 200, 90))
    o += sign(X(.5), Y(.22), 'BALLROOM', size=40, fill='#7C2F35', col='#F7D35C')
    return o


def stamp(cx, cy, t, col=RED, rot=-12, size=56):
    w = tw(t, size, 'caps') + 60
    return f'<g transform="rotate({rot} {cx} {cy})"><rect x="{cx - w / 2}" y="{cy - size * .8}" width="{w}" height="{size * 1.6}" rx="8" fill="none" stroke="{col}" stroke-width="7"/>' + caps(cx, cy + 2, t, size, col) + '</g>'


def truck(x, y, s=1):
    return g(x, y, s, f'<rect x="-160" y="-170" width="220" height="140" fill="#8A4A2E" stroke="{INK}" stroke-width="4"/><path d="M60 -130 H130 L170 -80 V-30 H60 Z" fill="#B9653A" stroke="{INK}" stroke-width="4"/>'
                      f'<path d="M76 -120 H124 L150 -86 H76 Z" fill="#9FC3D8" stroke="{INK}" stroke-width="3"/>'
                      + ''.join(f'<circle cx="{wx}" cy="-28" r="30" fill="#222" stroke="{INK}" stroke-width="4"/>' for wx in (-110, 110)))


# ---------------------------------------------------------------- shots
@b
def _r01(sh):
    st, en, d = span(sh)
    t = wt(sh, 'vanishes')
    inner = G(f'<g transform="translate(-10 -60) scale(.42)">{person(0, 0, 1, expr="neutral", look=4, **MARY)}</g>', [[0, {'o': 1}], [t, {'o': 1}], [t + .5, {'o': 0}]])
    o = archer() + gate(X(.5), Y(.66), X(.8)) + G(car(X(.5), Y(.8), .9, inner=inner), [[0, {'tx': -X(.4)}], [t - .2, {'tx': 0}, 'o']])
    o += popin(caps(X(.5), Y(.12), 'RESURRECTION MARY', 52, '#FFFFFF', stroke=INK, sw=6), .2, (X(.5), Y(.12)))
    o += popin(caps(X(.5), Y(.2), '(A LEGEND)', 36, '#BFE6FF'), .5, (X(.5), Y(.2)))
    fx('whoosh', sh, t, .5)
    return S(sh, o, 'push', 1.04)
@b
def _r02(sh):
    o = archer() + post_sign(X(.78), Y(.68), 'ARCHER AVE', 28) + popin(caps(X(.5), Y(.14), 'CHICAGO', 40, '#FFFFFF') + arrow(X(.36), Y(.2), X(.66), Y(.2), '#F7D35C', 26), wt(sh, 'Chicago'), (X(.5), Y(.16)))
    return t_place(sh, o, 'Archer Avenue, 1930s.')
@b
def _r03(sh):
    st, en, d = span(sh)
    cx, fy = W() / 2, H() * .66
    o = stage(cx, fy) + G(mary(cx, fy, 1.8, .85), fade(0, .4)) + label(sh, cx, H() * .1, 'the story goes...', (cx + 150, fy - 470), .3)
    o += popin(caps(X(.24), Y(.72), 'WHITE DRESS', 34, '#FFFFFF'), wt(sh, 'white'), (X(.24), Y(.72))) + popin(caps(X(.76), Y(.72), 'DANCING SHOES', 34, '#FFFFFF'), wt(sh, 'dancing'), (X(.76), Y(.72)))
    fx('boom', sh, 0, .4)
    return S(sh, o, 'push', 1.06)
@b
def _r04(sh):
    st, en, d = span(sh)
    o = ballroom()
    o += G(mary(X(.42), Y(.72), 1.1, .8, 'happy', 'up'), wiggle(0, d, 4, .5)) + G(person(X(.62), Y(.72), 1.1, expr='grin', arms='up', flip=True, skin='white', suit='navy', hair='swoop', hair_col='brown', tie='#D8A43A'), wiggle(0, d, -4, .5))
    o += crowd(-40, W() + 40, H() + 40, 1, 1.0, seed=8)
    return S(sh, o, 'pan')
@b
def _r05(sh):
    o = archer() + car(X(.42), Y(.82), 1.0, lights=True) + mary(X(.78), Y(.8), 1.05, .8, 'neutral', 'point_l', look=-4)
    o += gbub(sh, X(.62), Y(.3), 'Can you drive\nme home?', tail=(X(.76), Y(.5)), t0=wt(sh, 'ride'))
    return S(sh, o, 'push', 1.05)
@b
def _r06(sh):
    t = wt(sh, 'cold')
    inner = f'<g transform="translate(10 -64) scale(.42)">{person(0, 0, 1, expr="worried", look=-4, **PALUS)}</g><g transform="translate(-50 -64) scale(.4)" opacity=".8">{person(0, 0, 1, expr="neutral", look=4, **MARY)}</g>'
    o = archer() + car(X(.5), Y(.8), 1.25, flip=True, inner=inner)
    o += label(sh, X(.5), Y(.14), 'Jerry Palus, 1939', (X(.46), Y(.52)), .3)
    o += popin(caps(X(.5), Y(.28), 'HANDS: "AS COLD AS ICE"', 38, '#BFE6FF', stroke=INK, sw=5), wt(sh, 'hands'), (X(.5), Y(.28)))
    o += popin(caps(X(.5), Y(.2), '1939', 44, '#F7D35C', stroke=INK, sw=5), wt(sh, '1939'), (X(.5), Y(.2)))
    return S(sh, o, 'push', 1.06)
@b
def _r07(sh):
    o = archer() + gate(X(.5), Y(.66), X(.8)) + car(X(.56), Y(.82), .9, lights=True, inner=f'<g transform="translate(-10 -60) scale(.42)" opacity=".8">{person(0, 0, 1, expr="closed", **MARY)}</g>')
    o += popin(caps(X(.5), Y(.12), 'RESURRECTION CEMETERY', 40, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'Resurrection'), (X(.5), Y(.12)))
    return S(sh, o, 'push', 1.05)
@b
def _r09(sh):
    roles = [('DRIVER', DRIVER), ('CABBIE', CABBIE), ('DRIVER', dict(DRIVER, suit='grey')), ('DRIVER', dict(PALUS, suit='teal'))]
    return t_panels(sh, [(lab, dict(k, expr='shocked', arms='hold')) for lab, k in roles], wall='#2E3A55', phone=False)
@b
def _r10(sh):
    o = archer() + gate(X(.5), Y(.7), X(.9), bent=True) + overlay_dark(.1)
    o += calendar_card(sh, 'AUG 1976', wt(sh, 'August'), X(.5), Y(.17))
    o += popin(caps(X(.5), Y(.3), '2 BARS BENT', 48, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'two'), (X(.5), Y(.3)))
    return S(sh, o, cam=punch(wt(sh, 'two'), 1.25, .7), o=(X(.5), Y(.5)))
@b
def _r11(sh):
    t2 = wt(sh, 'cemetery')
    o = archer() + gate(X(.5), Y(.7), X(.9), bent=True)
    o += crowd(-40, X(.45), Y(.82), 1, .8, seed=3) + gbub(sh, X(.3), Y(.24), "Mary did it!", tail=(X(.2), Y(.62)), t0=.2)
    o += person(X(.76), Y(.86), P, expr='smug', arms='point_l', **GUARD) + gbub(sh, X(.66), Y(.38), 'A truck hit it.', tail=(X(.74), Y(.56)), t0=t2)
    o += G(truck(X(.56), Y(.9), .55), pop(t2 + .4))
    return S(sh, o, 'push', 1.04)
@b
def _r12(sh):
    t1, t2 = wt(sh, '1927'), wt(sh, '1934')
    o = fill_bg('#2B3A4A') + mary(X(.5), Y(.8), 1.4, .5, 'neutral', 'shrug')
    o += boxpop(sh, X(.5), Y(.16), 'WHO WAS SHE?', 'who', fill='#5E6B78', size=50)
    o += popin(document(X(.28), Y(.36), 240, 200, '1927?', 2, rot=-5), t1, (X(.28), Y(.36))) + popin(document(X(.72), Y(.36), 240, 200, '1934?', 2, rot=5), t2, (X(.72), Y(.36)))
    fx('paper', sh, t1, .5); fx('paper', sh, t2, .5)
    return S(sh, o, 'push', 1.04)
@b
def _r13(sh):
    o = fill_bg('#2B3A4A') + document(X(.5), Y(.4), 420, 520, 'CASE FILE: MARY', 8) + G(stamp(X(.5), Y(.46), 'UNPROVEN'), slam(.3))
    fx('thud', sh, .35, .7)
    return S(sh, o, 'push', 1.05)
@b
def _r14(sh):
    o = bookshelf(-20, -20, W() + 40, H() + 40, 6) + overlay_dark(.3) + person(X(.5), FY + 20, P * 1.1, expr='smug', arms='hold', **FOLK)
    bk = f'<rect x="{X(.5) - 150}" y="{Y(.2) - 100}" width="300" height="200" rx="6" fill="#7C2F35" stroke="{INK}" stroke-width="4"/>' + caps(X(.5), Y(.2) - 20, 'THE VANISHING', 30, '#F7D35C') + caps(X(.5), Y(.2) + 24, 'HITCHHIKER', 34, '#F7D35C')
    o += popin(bk, wt(sh, 'vanishing'), (X(.5), Y(.2))) + popin(caps(X(.5), Y(.36), 'CENTURIES OLD', 44, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'centuries'), (X(.5), Y(.36)))
    return S(sh, o, 'push', 1.05)
@b
def _r15(sh):
    hz = Y(.62)
    o = fill_bg('#3A2A20') + ''.join(f'<rect x="{X(.1) + i * 90}" y="{Y(.12)}" width="40" height="110" rx="10" fill="{c}" stroke="{INK}" stroke-width="3"/>' for i, c in enumerate(('#3F9A50', '#C0392F', '#D8A43A', '#6B4A7A', '#3E6FA8', '#8A6A4A')))
    o += f'<rect x="-200" y="{Y(.12) + 110}" width="{W() + 400}" height="14" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="40" fill="{WOOD}" stroke="{INK}" stroke-width="4"/><rect x="-200" y="{hz + 40}" width="{W() + 400}" height="{H()}" fill="{WOOD_D}" stroke="{INK}" stroke-width="4"/>'
    gx, gy = X(.5), hz
    o += f'<path d="M{gx - 46} {gy - 180} L{gx + 46} {gy - 180} L{gx + 36} {gy} L{gx - 36} {gy} Z" fill="#C0392F" stroke="{INK}" stroke-width="4"/><path d="M{gx + 20} {gy - 180} L{gx + 50} {gy - 240}" stroke="#5C8A4E" stroke-width="10" stroke-linecap="round"/>'
    o += f'<path d="M{gx - 30} {gy - 160} L{gx - 26} {gy - 30}" stroke="#FFFFFF" stroke-width="6" opacity=".35"/>'
    o += mary(X(.8), hz + 20, .9, .35, 'happy', look=-4) + popin(caps(X(.5), Y(.42), 'SAVED FOR MARY', 44, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'Bloody'), (X(.5), Y(.42)))
    return S(sh, o, cam=push(span(sh)[2], 1.12), o=(gx, gy - 100))
@b
def _r16(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='point_r', talk=(ln['t0'], ln['t1'])) + mary(X(.86), Y(.56), .7, .45, look=-4)
    o += popin(sign(X(.5), Y(.14), 'KEEP DRIVING', size=40, fill='#F2EBD0'), wt(sh, 'keep'), (X(.5), Y(.14)))
    o += popin(sign(X(.5), Y(.25), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.25)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 16))
    return B[sh['id']](sh)
