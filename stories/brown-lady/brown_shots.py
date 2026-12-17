"""Short: The Brown Lady of Raynham Hall. The 1936 photo is redrawn as a simple cartoon (veiled pale figure on a staircase), never reproduced.
Real people (Provand, Shira, Price, Townshend) are generic cast with name labels. Ghost claims framed as story/legend. No magazine logo."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from shotlib import *

PROVAND = dict(skin='peach', suit='grey', hair='side', hair_col='dark', moustache='dark', tie='#2F3D5C')          # moustache = trait
SHIRA = dict(skin='tan', suit='navy', hair='swoop', hair_col='black', glasses=True, tie='#C0392F')               # round glasses = trait
PRICE = dict(skin='white', suit='brown', hair='bald', hair_col='grey', glasses=True, tie='#2B2C30')
TOWNSHEND = dict(skin='white', suit='maroon', hair='curly', hair_col='white', tie=None, shirt='#FFFFFF')         # white periwig
GUEST = dict(skin='white', suit='navy', hair='side', hair_col='brown', moustache='brown', tie=None, hat='bicorn' if False else None)
MAGICIAN = dict(skin='white', suit='black', hair='none', hat='top', hat_col='#2B2C30', tie='#C0392F')
DOROTHY = dict(skin='peach', suit=('#7A5236', '#5E3F29'), hair='bun', hair_col='dark', tie=None, lapels=False)
FYC = FY + 20
def frame_pic(x, y, w, h, inner): return portrait(x - w / 2, y - h / 2, w, h, inner)
BROWN_GHOST = (('#E9E2D6', '#CBBFAE'))


def boxpop(sh, x, y, t, word=None, tt=None, fill='#5E6B78', size=44):
    tt = tt if tt is not None else (wt(sh, word) if word else .3)
    fx('pop', sh, tt, .5)
    return popin(price_box(x, y, t, fill=fill, size=size), tt, (x, y))


def lab(sh, x, y, t, to, t0): return G(label(sh, x, y, t, to, t0), appear(max(.01, t0)))


# ---- staircase hall: steps rise from bottom-left to the landing at upper right
NST, SX0, SY0 = 12, X(.04), Y(.74)
SW, SR = (X(.86) - X(.04)) / NST, (Y(.74) - Y(.36)) / NST


def step_pt(k): return SX0 + (k + .5) * SW, SY0 - (k + 1) * SR


def hall(night=False, dark=0):
    o = fill_bg('#7E6A55' if not night else '#3E3A48')
    for xx in range(-60, int(W()) + 120, 120):
        o += f'<rect x="{xx + 10}" y="{Y(.06)}" width="100" height="{Y(.5)}" fill="none" stroke="#5E4C3C" stroke-width="3"/>'
    o += portrait(X(.08), Y(.1), 150, 190, f'<rect x="{X(.08)}" y="{Y(.1)}" width="150" height="190" fill="#B8A07C"/>')
    o += f'<rect x="-200" y="{SY0}" width="{W() + 400}" height="{H()}" fill="#4E3121"/>'
    pts = f'M{SX0} {SY0} ' + ''.join(f'V{SY0 - (k + 1) * SR:.0f} H{SX0 + (k + 1) * SW:.0f} ' for k in range(NST)) + f'H{W() + 200} V{SY0} Z'
    o += f'<path d="{pts}" fill="{WOOD}" stroke="{INK}" stroke-width="{LW2}"/>'
    o += f'<rect x="{X(.86)}" y="{SY0 - NST * SR}" width="{X(.3)}" height="{NST * SR}" fill="{WOOD_D}" stroke="{INK}" stroke-width="{LW2}"/>'
    run = ''.join(f'<rect x="{SX0 + k * SW + 6:.0f}" y="{SY0 - (k + 1) * SR:.0f}" width="{SW - 12:.0f}" height="{SR * .35:.0f}" fill="#8E2F32"/>' for k in range(NST))
    o += run
    rail = f'M{SX0 + 10} {SY0 - SR - 120} L{X(.86)} {SY0 - NST * SR - 120} H{W() + 100}'
    for k in range(0, NST, 1):
        bx, by = SX0 + (k + .3) * SW, SY0 - (k + 1) * SR
        o += f'<path d="M{bx:.0f} {by:.0f} V{by - 118:.0f}" stroke="{WOOD_D}" stroke-width="5"/>'
    o += f'<path d="{rail}" fill="none" stroke="{WOOD_D}" stroke-width="14" stroke-linecap="round"/><path d="{rail}" fill="none" stroke="{INK}" stroke-width="2" opacity=".5"/>'
    o += f'<rect x="{SX0 - 6}" y="{SY0 - SR - 150}" width="22" height="{SR + 150}" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>'
    if night: o += overlay_dark(.3)
    if dark: o += overlay_dark(dark)
    return o


def lady(x, y, s=1, op=.55, glow=True):
    """The Brown Lady as the photo is described: a pale veiled form, no face detail, a glow."""
    body = (f'<path d="M-46 0 C-50 -80 -44 -150 -30 -190 C-24 -236 24 -236 30 -190 C44 -150 50 -80 46 0 Z" fill="{BROWN_GHOST[0]}" stroke="#8E8676" stroke-width="3"/>'
            f'<path d="M-34 -196 C-30 -250 30 -250 34 -196 C40 -150 30 -120 20 -100 C10 -120 -10 -120 -20 -100 C-30 -120 -40 -150 -34 -196 Z" fill="#F6F2EA" stroke="#8E8676" stroke-width="3"/>'
            f'<path d="M-12 -170 Q0 -160 12 -170" stroke="#9E9686" stroke-width="3" fill="none"/>')
    gl = f'<ellipse cx="0" cy="-120" rx="90" ry="170" fill="#FFF6DC" opacity=".22"/>' if glow else ''
    return f'<g transform="translate({x} {y}) scale({s})" opacity="{op}">{gl}{body}</g>'


def camera(x, y, s=1, cloth=True):
    o = (f'<path d="M-40 0 L-6 -170 M40 0 L6 -170 M0 0 L0 -170" stroke="#5A4030" stroke-width="7" stroke-linecap="round"/>'
         f'<rect x="-50" y="-250" width="70" height="80" fill="#3A2A22" stroke="{INK}" stroke-width="3"/>'
         f'<path d="M20 -246 L70 -232 V-188 L20 -174 Z" fill="#2B2B2E" stroke="{INK}" stroke-width="3"/>'
         f'<circle cx="74" cy="-210" r="14" fill="#6E8AA0" stroke="{INK}" stroke-width="3"/>')
    if cloth: o += f'<path d="M-56 -256 Q-90 -220 -80 -150 L-50 -170 Z" fill="#232326" stroke="{INK}" stroke-width="3"/>'
    return g(x, y, s, o)


def flashgun(x, y, s=1):
    return g(x, y, s, f'<path d="M0 0 V-40" stroke="#5A5E66" stroke-width="10"/><path d="M-30 -40 L30 -40 L20 -80 L-20 -80 Z" fill="#C9CCD0" stroke="{INK}" stroke-width="3"/><circle cx="0" cy="-60" r="12" fill="#FFF6C2" stroke="{INK}" stroke-width="2"/>')


def raynham():
    hz = Y(.66)
    o = sky('#9DB4C8') + cloud(X(.2), Y(.12), .9) + cloud(X(.78), Y(.18), .7)
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#6E9A58"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
    x0, x1, top = X(.04), X(.96), hz - 300
    o += f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="300" fill="#C9A47A" stroke="{INK}" stroke-width="{LW2}"/>'
    for gx in (X(.2), X(.5), X(.8)):
        o += f'<path d="M{gx - 80} {top} L{gx} {top - 110} L{gx + 80} {top} Z" fill="#C9A47A" stroke="{INK}" stroke-width="{LW2}"/>'
        o += f'<rect x="{gx - 22}" y="{top - 70}" width="44" height="54" fill="#7E95A6" stroke="{INK}" stroke-width="2.4"/>'
    for r in range(2):
        for k in range(7):
            wx = x0 + 30 + k * (x1 - x0 - 60) / 7
            o += f'<rect x="{wx:.0f}" y="{top + 40 + r * 120}" width="44" height="80" fill="#7E95A6" stroke="{INK}" stroke-width="2.4"/><path d="M{wx + 22:.0f} {top + 40 + r * 120} v80" stroke="#F2EEE4" stroke-width="3"/>'
    o += door(X(.5) - 40, hz - 120, 80, 120, '#4E3121')
    o += tree(X(.02), hz + 40, .9) + tree(X(.98), hz + 30, .8)
    return o


def host_up(sh, expr='talk', arms='point_r'):
    ln = line(sh)
    return host_wall() + host(X(.5), H() * 1.2, 3.4, expr=expr, arms=arms, talk=(ln['t0'], ln['t1']))


@b
def _b01(sh):
    gx, gy = step_pt(8)
    o = hall(dark=.15) + G(lady(gx, gy, P * .85, .5), fade(.6, .8)) + camera(X(.2), FY + 60, 1.2)
    o += boxpop(sh, X(.5), Y(.13), 'FAMOUS GHOST PHOTO', 'famous', fill=RED, size=40)
    o += boxpop(sh, X(.5), Y(.22), 'JUST A STAIRCASE?', 'staircase', fill='#5E6B78', size=36)
    return S(sh, o, 'push', 1.07, o=(gx, gy - 150))


@b
def _b02(sh): return t_place(sh, raynham(), 'Raynham Hall, Norfolk, 1936.')


@b
def _b03(sh):
    s = P * .95
    o = hall() + camera(X(.5), FY + 70, 1.1)
    o += person(X(.2), FYC + 40, s, expr='neutral', arms='hold', **PROVAND) + person(X(.8), FYC + 40, s, expr='happy', look=-3, flip=True, **SHIRA)
    o += lab(sh, X(.24), Y(.3), 'Hubert Provand', (X(.2), FYC + 40 - 290 * s), .2)
    o += lab(sh, X(.74), Y(.4), 'Indre Shira', (X(.8), FYC + 40 - 290 * s), wt(sh, 'Indre'))
    o += popin(sign(X(.5), Y(.13), 'COUNTRY LIFE\nMAGAZINE', size=38, fill='#F4F1E8'), wt(sh, 'Country'), (X(.5), Y(.13)))
    return S(sh, o, 'push', 1.05)


@b
def _b05(sh):
    st, en, d = span(sh)
    gx, gy = step_pt(9)
    tv = wt(sh, 'veiled')
    walk = G(lady(gx, gy, P * .8, .55), [[0, {'o': 0, 'tx': 30, 'ty': -20}], [tv, {'o': 0, 'tx': 30, 'ty': -20}], [tv + .6, {'o': 1}], [d, {'tx': -40, 'ty': 30}, 'l']])
    o = hall(dark=.12) + walk + person(X(.24), FYC + 60, P, expr='surprised', look=4, **SHIRA) + flashgun(X(.4), FY + 40, 1.0)
    return S(sh, o, 'push', 1.05, o=(gx, gy - 150))


@b
def _b06(sh): return t_close(sh, dict(SHIRA, expr='shocked', arms='point_r'), wrap(ltext(sh), 16), True, hall(dark=.12))


@b
def _b07(sh):
    st, en, d = span(sh)
    gx, gy = step_pt(9)
    o = hall() + lady(gx, gy, P * .8, .5) + G(f'<rect x="-200" y="-200" width="{W() + 400}" height="{H() + 400}" fill="#FFFFFF"/>', [[0, {'o': 1}], [d * .8, {'o': 0}, 'o']])
    o += G(caps(X(.5), Y(.4), 'FLASH!', 110, RED), [[0, {'o': 1}], [d * .7, {'o': 0}]])
    fx('click', sh, 0, .9); fx('boom', sh, 0, .35)
    return S(sh, o, 'punch')


@b
def _b08(sh):
    bg = hall(dark=.1) + camera(X(.85), FY + 80, 1.3)
    return t_close(sh, dict(PROVAND, expr='surprised', arms='shrug'), wrap(ltext(sh), 16), True, bg)


def photo(cx, cy, w, h, fig=True, kf=None, rot=-3):
    cid = uid('ph')
    sc = w / W()
    inner = f'<g transform="translate({cx - w / 2} {cy - h / 2}) scale({sc:.3f} {h / H():.3f})">{hall()}{lady(*step_pt(8), P * .85, .7) if fig else ""}</g>'
    figkf = ''
    o = (f'<g transform="rotate({rot} {cx} {cy})"><rect x="{cx - w / 2 - 16}" y="{cy - h / 2 - 16}" width="{w + 32}" height="{h + 48}" fill="#F6F2E8" stroke="{INK}" stroke-width="3"/>'
         f'<clipPath id="{cid}"><rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}"/></clipPath>'
         f'<g clip-path="url(#{cid})" style="filter:grayscale(1)">{inner}</g>'
         f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="2"/></g>')
    return o


@b
def _b09(sh):
    t = wt(sh, 'pale')
    o = fill_bg('#5A1E1E') + f'<rect x="-200" y="{Y(.62)}" width="{W() + 400}" height="{H()}" fill="#3A1414"/>'
    o += f'<path d="M-20 {Y(.1)} H{W() + 20}" stroke="#2A0E0E" stroke-width="4"/>'
    o += photo(X(.5), Y(.4), 440, 560, fig=False) + G(photo(X(.5), Y(.4), 440, 560, fig=True), fade(t - .2, .9))
    o += boxpop(sh, X(.5), Y(.13), 'THE NEGATIVE', tt=.2, fill='#5E6B78', size=40)
    return S(sh, o, 'push', 1.08, o=(X(.5), Y(.4)))


@b
def _b10(sh):
    inner = f'<rect x="{X(.5) - 170}" y="{Y(.36) - 220}" width="340" height="440" fill="#CFC4AE"/>' + person(X(.5), Y(.36) + 300, 1.35, expr='sad', **DOROTHY)
    o = wallpaper('#6E5A4A', '#8A7460') + frame_pic(X(.5), Y(.36), 340, 440, inner)
    o += lab(sh, X(.5), Y(.66), 'Dorothy Walpole', (X(.5), Y(.58)), wt(sh, 'Dorothy'))
    o += boxpop(sh, X(.5), Y(.08), 'THE STORY GOES', tt=.1, fill='#5E6B78', size=34)
    o += boxpop(sh, X(.5), Y(.74) - 20, "ROBERT WALPOLE'S SISTER", 'sister', fill='#7C2F35', size=30)
    return S(sh, o, 'push', 1.05)


@b
def _b11(sh):
    t = wt(sh, 'locked')
    o = room('#6E5A4A', WOOD_D, Y(.74), wainscot=Y(.5)) + door(X(.62), Y(.32), 200, Y(.42), '#5A3A28')
    o += popin(g(X(.62) + 170, Y(.54), 1.2, f'<rect x="-22" y="-10" width="44" height="40" rx="6" fill="{GOLD}" stroke="{INK}" stroke-width="3"/><path d="M-14 -10 V-26 Q0 -44 14 -26 V-10" fill="none" stroke="{INK}" stroke-width="6"/>'), t, (X(.62) + 170, Y(.54)))
    o += person(X(.26), FYC + 30, P, expr='angry', arms='point_r', **TOWNSHEND)
    o += lab(sh, X(.3), Y(.2), 'Lord Townshend', (X(.26), FYC + 30 - 290 * P), wt(sh, 'Lord'))
    o += caption(sh, 'Legend.', .2)
    fx('thud', sh, t, .6)
    return S(sh, o, 'push', 1.05)


@b
def _b12(sh):
    gx, gy = step_pt(10)
    tp = wt(sh, 'pistol')
    o = hall(night=True) + lady(gx, gy, P * .75, .55)
    pistol = f'<path d="M88 -150 h34 v10 h-24 l-6 14 h-10 Z" fill="#3A3E45" stroke="{INK}" stroke-width="2.4"/>'
    o += person(X(.24), FYC + 60, P, expr='determined', arms='point_r', extras=pistol, **GUEST)
    o += boxpop(sh, X(.3), Y(.12), '1835', '1835', fill='#5E6B78', size=48) + boxpop(sh, X(.7), Y(.12), '1836', '1836', fill=RED, size=48)
    o += G(bubble(X(.5), Y(.26), 'BANG!', size=44, shout=True), pop(tp + .4)); fx('thud', sh, tp + .4, .8)
    return S(sh, o, 'push', 1.05)


@b
def _b14(sh):
    t = wt(sh, 'double')
    o = info_bg() + G(f'<g opacity=".55">{photo(X(.5) + 26, Y(.4) + 20, 420, 540, fig=False, rot=-1)}</g>', fade(t, .5)) + f'<g opacity=".8">{photo(X(.5), Y(.4), 420, 540)}</g>'
    o += boxpop(sh, X(.5), Y(.12), 'DOUBLE EXPOSURE?', 'double', fill=RED, size=42)
    o += lab(sh, X(.5), Y(.72) - 10, 'skeptics', (X(.5), Y(.65)), wt(sh, 'Skeptics'))
    return S(sh, o, 'push', 1.05)


@b
def _b15(sh):
    gx, gy = step_pt(8)
    sheet = g(gx, gy, P * .8, f'<path d="M-50 0 C-56 -100 -40 -230 0 -240 C40 -230 56 -100 50 0 Q34 -14 20 0 Q8 -14 -6 0 Q-20 -14 -34 0 Z" fill="#F7F7F5" stroke="{INK}" stroke-width="3.4"/>'
                                    f'<ellipse cx="-14" cy="-180" rx="7" ry="10" fill="{INK}"/><ellipse cx="14" cy="-180" rx="7" ry="10" fill="{INK}"/>')
    o = hall() + sheet + person(X(.2), FYC + 60, P * .9, expr='grin', arms='present', **MAGICIAN)
    o += boxpop(sh, X(.5), Y(.12), '1986', '1986', fill='#5E6B78', size=52)
    o += lab(sh, X(.3), Y(.3), 'a magician', (X(.2), FYC + 60 - 300 * P * .9), wt(sh, 'magician'))
    o += lab(sh, X(.72), Y(.62), 'a man in a sheet', (gx, gy - 120), wt(sh, 'bedsheet'))
    return S(sh, o, 'push', 1.05)


@b
def _b16(sh):
    neg = f'<rect x="80" y="-170" width="70" height="90" fill="#2A2A30" stroke="{INK}" stroke-width="3"/><path d="M96 -150 v50" stroke="#DDD" stroke-width="6" opacity=".7"/>'
    o = wallpaper('#5E5A6E', '#76728A') + person(X(.42), FYC + 40, P * 1.1, expr='determined', arms='present', extras=neg, **PRICE)
    o += lab(sh, X(.22), Y(.4), 'Harry Price', (X(.36), FYC + 40 - 260 * P * 1.1), wt(sh, 'Harry'))
    o += popin(sign(X(.5), Y(.24), '"ENTIRELY INNOCENT\nOF ANY FAKING"', size=32, fill='#F4F1E8'), wt(sh, 'entirely'), (X(.5), Y(.24)))
    return S(sh, o, 'push', 1.05)


@b
def _b18(sh):
    o = host_up(sh, 'talk', 'shrug')
    o += popin(sign(X(.5), Y(.14), 'REAL OR FAKE?', size=48, fill=RED, col='#FFFFFF'), wt(sh, 'Real'), (X(.5), Y(.14)))
    return S(sh, o)
