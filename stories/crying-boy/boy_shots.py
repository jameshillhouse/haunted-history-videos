"""Short: The Crying Boy painting (9:16). The print on screen is our own generic cartoon of a crying child, not the
Bragolin artwork. Fires are cartoon flames and soot; nobody is shown hurt. Real people are generic cast with name labels."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
for p in ('../../lib', '../flannan-isles', '../lizzie-borden', '../greenbrier-ghost'): sys.path.insert(0, os.path.join(_D, p))
from flannan_shots import *
B.clear()

KIDP = dict(skin='peach', suit=('#6E8AA8', '#56708C'), hair='swoop', hair_col='#8A5A3A', tie=None, lapels=False)
PETER = dict(skin='white', suit=('#2B2C30', '#1D1E21'), hair='none', hat='hard', hat_col='#C9A233', tie=None, lapels=False, moustache='dark')
WILK = dict(skin='white', suit='navy', hair='bald', hair_col='grey', glasses=True, tie='#C0392F')
MRSW = dict(skin='white', suit='pink', hair='bun', hair_col='grey', tie=None, lapels=False, extras=pearls())
OWNER = dict(skin='white', suit='green', hair='side', hair_col='brown', tie=None, lapels=False)
TESTER = dict(skin='white', suit='labcoat', hair='curly', hair_col='grey', glasses=True, tie=None)


def cprint(cx, cy, w=260, h=330, rot=0):
    """Our own generic 'crying child' print: oval-free cartoon bust on a warm brown ground."""
    cid = uid('cp')
    bust = person(cx, cy + h * .9, h / 330 * 1.25, expr='crying', **KIDP)
    return (f'<g transform="rotate({rot} {cx} {cy})"><rect x="{cx - w / 2 - 16}" y="{cy - h / 2 - 16}" width="{w + 32}" height="{h + 32}" fill="#B8862E" stroke="{INK}" stroke-width="{LW2}"/>'
            f'<clipPath id="{cid}"><rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}"/></clipPath>'
            f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="#7A5236" stroke="{INK}" stroke-width="2"/>'
            f'<g clip-path="url(#{cid})"><ellipse cx="{cx}" cy="{cy - h * .1}" rx="{w * .45}" ry="{h * .4}" fill="#9A6A44"/>{bust}</g></g>')


def back_print(cx, cy, w=260, h=330, rot=0):
    return (f'<g transform="rotate({rot} {cx} {cy})"><rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="#8A6A44" stroke="{INK}" stroke-width="{LW2}"/>'
            f'<path d="M{cx - w * .35} {cy - h * .3} L{cx} {cy - h * .42} L{cx + w * .35} {cy - h * .3}" fill="none" stroke="#C9B79A" stroke-width="3"/></g>')


def flame(x, y, s=1):
    return g(x, y, s, f'<path d="M0 0 C-60 0 -70 -60 -40 -110 C-30 -70 -10 -80 -14 -130 C20 -100 50 -70 30 -20 C46 -40 56 -60 52 -84 C80 -40 70 0 0 0 Z" fill="#F08A2E" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M0 -6 C-30 -6 -34 -40 -18 -66 C-10 -44 6 -50 4 -76 C24 -50 30 -10 0 -6 Z" fill="#F7D35C"/>')


def soot_room():
    o = parlor() + f'<rect x="-200" y="-200" width="{W() + 400}" height="{H() + 400}" fill="#2A2522" opacity=".55"/>'
    for i, (x, y, r) in enumerate(((.2, .3, 120), (.7, .2, 160), (.4, .6, 140), (.85, .55, 110))):
        o += f'<path d="{blob(X(x), Y(y), r, r * .7, seed=i + 2)}" fill="#151210" opacity=".35"/>'
    return o


def smoke_puffs(sh, n=5):
    o = ''
    for i in range(n):
        x, y = X(.15) + i * X(.18), Y(.1) + (i % 2) * Y(.05)
        o += G(f'<path d="{blob(x, y, 70, 50, seed=i + 9)}" fill="#6E6A66" opacity=".55"/>', [[0, {'ty': 30, 'o': 0}], [1.2 + i * .2, {'ty': -20, 'o': .9}]])
    return o


def bonfire(x, y, s=1, n=7):
    o = ''.join(g(x + (i - n / 2) * 46 * s, y - (i % 3) * 30 * s, s * .45, back_print(0, 0, 200, 250, rot=-30 + i * 11) if i % 2 else cprint(0, 0, 200, 250, rot=20 - i * 7)) for i in range(n))
    return o + flame(x - 60 * s, y + 30 * s, 1.6 * s) + flame(x + 70 * s, y + 30 * s, 1.4 * s) + flame(x, y + 40 * s, 2.0 * s)


@b
def _b01(sh):
    o = fill_bg('#1E1A24') + cprint(X(.5), Y(.4), 300, 380) + G(flame(X(.3), Y(.66), 1.4) + flame(X(.5), Y(.68), 1.8) + flame(X(.7), Y(.66), 1.4), pop(wt(sh, 'burned'), .3), (X(.5), Y(.66)))
    o += boxpop(sh, X(.5), Y(.1), '1985', '1985', fill=RED, size=56)
    o += popin(caps(X(.5), Y(.18), 'A CURSED PAINTING?', 48, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'painting'), (X(.5), Y(.18)))
    fx('whoosh', sh, wt(sh, 'burned'), .5)
    return S(sh, o, 'push', 1.06)
@b
def _b02(sh):
    o = sky('#B9C3C9', '#8E8A84', Y(.66)) + ''.join(small_house(X(.12) + i * X(.25), Y(.66), .9, ['#B5654A', '#A85A44', '#C07055', '#9E5640'][i % 4]) for i in range(4))
    o += cloud(X(.25), Y(.2), 1.2) + cloud(X(.72), Y(.3), 1.0)
    return S(sh, o + caption(sh, 'Rotherham, 1985.', .2), 'pull')
@b
def _b03(sh):
    t = wt(sh, 'untouched')
    o = soot_room() + cprint(X(.5), Y(.36), 240, 300) + G(f'<ellipse cx="{X(.5)}" cy="{Y(.36)}" rx="200" ry="240" fill="#F7D35C" opacity=".22"/>', fade(t, .4)) + smoke_puffs(sh)
    o += popin(caps(X(.5), Y(.12), "THE HALLS' HOUSE", 46, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'Ron'), (X(.5), Y(.12)))
    o += popin(caps(X(.5), Y(.6), 'UNTOUCHED?', 56, '#FFFFFF', stroke=INK, sw=6), t, (X(.5), Y(.6)))
    return S(sh, o, 'push', 1.05, o=(X(.5), Y(.36)))
@b
def _b04(sh):
    o = wall_paper('#C9B89A', '#A8966E') + cprint(X(.5), Y(.4), 440, 560)
    o += label(sh, X(.5), Y(.7), 'signed "G. Bragolin"', (X(.62), Y(.6)), wt(sh, 'signed'))
    o += boxpop(sh, X(.5), Y(.1), 'MASS-PRODUCED PRINT', 'mass', fill='#5E6B78', size=40)
    return S(sh, o, 'push', 1.06)
@b
def _b05(sh):
    o = fill_bg('#000')
    o += person(X(.5), Y(.42), 1.4, expr='determined', arms='point_r', **PETER) + label(sh, X(.5), Y(.06) + 30, "Peter Hall, firefighter\n(Ron's brother)", (X(.5), Y(.16)), wt(sh, 'Peter'))
    for i in range(3):
        x0, y0, pw, ph = i * W() / 3, Y(.45), W() / 3, Y(.25)
        inner = soot_room() + cprint(x0 + pw / 2, y0 + ph * .45, 120, 150)
        o += G(panel(x0, y0, pw, ph, inner, '#3A3430'), slide(wt(sh, 'finding') + i * .3, 0, 40)); fx('whoosh', sh, wt(sh, 'finding') + i * .3, .3)
    return S(sh, o, 'push', 1.04)
@b
def _b06(sh): return news(sh, 'BLAZING CURSE OF\nTHE CRYING BOY', 'September 1985', 'Blazing', mast='THE SUN')
@b
def _b07(sh):
    o = fill_bg('#E9E1CF') + ''.join(f'<rect x="-40" y="{Y(.2) + r * Y(.19)}" width="{W() + 80}" height="16" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>' for r in range(1, 4))
    for r in range(3):
        for c in range(4):
            o += g(X(.14) + c * X(.24), Y(.12) + r * Y(.19) + 70, .5, cprint(0, 0, 200, 250))
    o += popin(sign(X(.5), Y(.06) + 20, 'DEPARTMENT STORE', size=30, fill='#F2EBD0'), .2, (X(.5), Y(.06)))
    o += G(stat_card(X(.5), Y(.66), '50,000', 'COPIES SOLD (THE SUN SAID)', GREEN, size=72), pop(wt(sh, '50')), (X(.5), Y(.66))); fx('ding', sh, wt(sh, '50'), .6)
    return S(sh, o, 'push', 1.05)
@b
def _b08(sh):
    ln = line(sh)
    hx, hy = X(.4), Y(.5)
    o = parlor() + person(hx, feet_for(hy, 2.6), 2.6, expr='worried', arms='present', talk=(ln['t0'], ln['t1']), **OWNER)
    o += cprint(X(.82), Y(.62), 180, 230, rot=8)
    o += say(X(.5), Y(.16), "Right. That's going\nin the bin.", 52, to=(hx + 40, hy - 120), kf=appear(ln['t0']))
    return S(sh, o, 'push', 1.06, o=(hx, hy))
@b
def _b09(sh):
    o = fill_bg('#141A2A') + stars(50) + f'<rect x="-200" y="{Y(.66)}" width="{W() + 400}" height="{H()}" fill="#2E3A2A"/>' + bonfire(X(.5), Y(.6), 1.5)
    o += boxpop(sh, X(.5), Y(.11), '2,500 PRINTS', '2,500', fill=RED, size=52)
    o += popin(sign(X(.5), Y(.21), 'HALLOWEEN 1985', size=40, fill='#E08A2E', col='#FFFFFF'), wt(sh, 'Halloween'), (X(.5), Y(.21)))
    o += place_caption('Near Reading.', 52, kf=type_cps(wt(sh, 'near'), 'Near Reading.', 16))
    fx('whoosh', sh, wt(sh, 'burned'), .5)
    return S(sh, o, 'push', 1.06)
@b
def _b10(sh):
    o = stage(X(.5), Y(.66)) + G(person(X(.5), Y(.66), 1.7, expr='smug', arms='hold', **WILK), fade(0, .35))
    o += label(sh, X(.5), Y(.1), 'Alan Wilkinson,\nfire officer', (X(.46), Y(.3)), wt(sh, 'Alan'))
    o += boxpop(sh, X(.5), Y(.7), '50 FIRES SINCE 1973', 'fifty', fill='#5E6B78', size=44)
    o += slam_stamp(sh, X(.5), Y(.24) + 60, 'CARELESSNESS', wt(sh, 'carelessness'), size=50)
    return S(sh, o, 'push', 1.05)
@b
def _b11(sh):
    o = t_close(sh, dict(MRSW, expr='smug'), wrap(ltext(sh), 16), True, parlor(), side=1)
    return o
@b
def _b12(sh):
    t = wt(sh, 'hardboard')
    o = info_bg() + f'<g transform="skewY(-8)"><rect x="{X(.15)}" y="{Y(.36)}" width="{X(.7)}" height="90" fill="#6B4A31" stroke="{INK}" stroke-width="{LW2}"/>'
    o += ''.join(f'<path d="M{X(.15) + 10} {Y(.36) + 18 + k * 18} H{X(.85) - 10}" stroke="#4E3121" stroke-width="3"/>' for k in range(4))
    o += f'<rect x="{X(.15)}" y="{Y(.36) - 14}" width="{X(.7)}" height="14" fill="#E9D7A8" stroke="{INK}" stroke-width="2"/></g>'
    o += popin(caps(X(.5), Y(.2), 'HIGH DENSITY\nHARDBOARD', 56, INK), t, (X(.5), Y(.2)))
    o += popin(caps(X(.5), Y(.6), 'BARELY BURNS', 50, RED), wt(sh, 'barely'), (X(.5), Y(.6)))
    return S(sh, o, 'push', 1.05)
@b
def _b13(sh):
    st, en, d = span(sh)
    t = wt(sh, 'string')
    o = fill_bg('#D9DDE2') + f'<rect x="-200" y="{Y(.7)}" width="{W() + 400}" height="{H()}" fill="#9A9EA4"/>' + person(X(.18), Y(.74), 1.2, expr='surprised', arms='point_r', **TESTER)
    strg = f'<path d="M{X(.6)} {Y(.14)} L{X(.5)} {Y(.26)} M{X(.6)} {Y(.14)} L{X(.7)} {Y(.26)}" stroke="#C9A96E" stroke-width="4"/>'
    o += f'<circle cx="{X(.6)}" cy="{Y(.14)}" r="7" fill="{INK}"/>' + G(strg, [[0, {'o': 1}], [t + .4, {'o': 1}], [t + .45, {'o': 0}, 'h']])
    o += G(cprint(X(.6), Y(.36), 220, 280), [[0, {'ty': 0, 'r': 0}], [t + .45, {'ty': 0, 'r': 0}], [min(d, t + 1.1), {'ty': Y(.3), 'r': 0}, 'i']], (X(.6), Y(.36)))
    o += flame(X(.5), Y(.72), .9) + flame(X(.7), Y(.72), .8)
    o += boxpop(sh, X(.3), Y(.1), '2010', '2010', fill='#5E6B78', size=48) + popin(sign(X(.62), Y(.06) + 18, 'BBC RADIO TEST', size=30, fill='#F2EBD0'), wt(sh, 'BBC'), (X(.62), Y(.06)))
    o += popin(caps(X(.5), Y(.62) + 10, 'STRING BURNS FIRST', 40, '#FFFFFF', stroke=INK, sw=5), t, (X(.5), Y(.62)))
    return S(sh, o, 'push', 1.04)
@b
def _b14(sh):
    o = fill_bg('#3A3430') + f'<rect x="-200" y="{Y(.5)}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>' + f'<g transform="translate(0 0)">{back_print(X(.5), Y(.58), 360, 200)}</g>'
    o += flame(X(.18), Y(.5), .8) + flame(X(.84), Y(.5), .7)
    o += popin(caps(X(.5), Y(.16), 'FACE DOWN', 64, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'face'), (X(.5), Y(.16)))
    o += popin(sign(X(.5), Y(.3), 'FIRE-RETARDANT VARNISH', size=34, fill='#F2EBD0'), wt(sh, 'varnish'), (X(.5), Y(.3)))
    return S(sh, o, 'push', 1.06)
@b
def _b16(sh):
    ln = line(sh)
    o = host_wall() + cprint(X(.24), Y(.4), 150, 190) + host(X(.56), H() * 1.2, 3.4, expr='talk', arms='point_l', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'follow'), (X(.5), Y(.14)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
