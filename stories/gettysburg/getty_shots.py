"""Short: Gettysburg's Devil's Den (9:16). Legend framed as claims. No dead soldiers are drawn: rocks, cameras, a rifle, an X on the map."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost'))
from greenbrier_shots import *
B.clear()

TOURIST = dict(skin='white', suit='teal', hair='long', hair_col='brown', tie=None, lapels=False)
TOURIST2 = dict(skin='white', suit='orange', hair='swoop', hair_col='black', tie=None, lapels=False, hat='cap', hat_col='#2F3D5C')
CAMMAN = dict(skin='white', suit='brown', hair='side', hair_col='dark', beard='dark', hat='bowler', hat_col='#3A2C24', tie=None)
CAMMAN2 = dict(skin='white', suit='black', hair='side', hair_col='brown', moustache='brown', tie='#2B2C30')
NESBITT = dict(skin='white', suit='navy', hair='side', hair_col='grey', moustache='grey', glasses=True, tie=None, lapels=False)
HIPPIE = dict(skin=GHOST_SKIN, suit=('#C9D2D8', '#AAB6BE'), hair='long', hair_col='#E4ECF0', hat='fedora', hat_col='#D6DEE4', tie=None, lapels=False)
SOLDIER = dict(skin=GHOST_SKIN, suit=('#B8BEC6', '#9AA2AC'), hair='side', hair_col='#E4ECF0', hat='cap', hat_col='#A8B0BA', tie=None, lapels=False, extras=coat_buttons())


def spirit(x, y, s, who, op=.6, **k):
    p = person(0, 0, 1, **dict(who, **k))
    return f'<g transform="translate({x} {y}) scale({s})" opacity="{op}"><ellipse cx="0" cy="-130" rx="95" ry="165" fill="#BFE6FF" opacity=".22"/>{p}</g>'


def rocks(x, y, s=1, seed=3):
    cols = ['#8E9196', '#9EA1A6', '#7E8186', '#A8AAAE']
    o = ''
    for i, (dx, dy, rx, ry) in enumerate(((-150, -60, 120, 80), (60, -90, 150, 110), (190, -40, 100, 70), (-40, -20, 110, 60), (-230, -20, 80, 50), (110, -10, 120, 50))):
        o += f'<path d="{blob(dx, dy, rx, ry, seed=seed + i, n=8, jit=.18)}" fill="{cols[i % 4]}" stroke="{INK}" stroke-width="{LW2}"/>'
        o += f'<path d="M{dx - rx * .4} {dy - ry * .5} q{rx * .3} -{ry * .2} {rx * .6} 0" stroke="#C9CBCE" stroke-width="4" fill="none" opacity=".7"/>'
    return g(x, y, s, o)


def devils_den(dusk=False, night=False):
    hz = Y(.62)
    sky_c = NIGHT_SKY if night else ('#E9A47E' if dusk else '#A9C9DA')
    o = [fill_bg(sky_c)]
    if night: o.append(stars(40))
    else: o.append(cloud(X(.22), Y(.12), .8))
    o.append(f'<path d="M-200 {hz - 60} Q{X(.4)} {hz - 140} {X(.8)} {hz - 70} T{W() + 200} {hz - 80} V{hz} H-200 Z" fill="{"#2A3550" if night else "#7A8E6A"}"/>')
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#2C3A3A" if night else "#8FA86A"}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>')
    o.append(tree(X(.1), hz + 10, .9, night=night) + tree(X(.92), hz + 20, 1.0, night=night))
    o.append(rocks(X(.5), hz + 60, 1.0))
    if dusk: o.append(f'<rect x="-200" y="-200" width="{W() + 400}" height="{H() + 400}" fill="#3A2A4A" opacity=".22"/>')
    if night: o.append(overlay_dark(.2))
    return ''.join(o)


def box_camera(x, y, s=1):
    return g(x, y, s, f'<path d="M0 -150 L-60 0 M0 -150 L60 0 M0 -150 L0 0" stroke="#5A3C29" stroke-width="7"/>'
                      f'<rect x="-60" y="-230" width="90" height="80" fill="#6B452E" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M30 -222 L80 -206 V-174 L30 -158 Z" fill="#2B2C30" stroke="{INK}" stroke-width="3"/><rect x="80" y="-204" width="18" height="28" fill="#3A3C42" stroke="{INK}" stroke-width="2.4"/>'
                      f'<path d="M-60 -230 Q-100 -200 -96 -150 H-60 Z" fill="#2B2C30" stroke="{INK}" stroke-width="2.4"/>')


def battery(x, y, full=True, s=1):
    c = '#3F9A50' if full else RED
    w = 70 if full else 10
    return g(x, y, s, f'<rect x="-44" y="-22" width="88" height="44" rx="6" fill="#FFFFFF" stroke="{INK}" stroke-width="4"/><rect x="44" y="-10" width="8" height="20" fill="{INK}"/>'
                      f'<rect x="-38" y="-16" width="{w}" height="32" rx="3" fill="{c}"/>')


def phone_bat(cx, cy, full=False, w=200, h=380, kf_full=None):
    empty = battery(w / 2 - 10, h / 2 - 40, False, 1.2)
    fullb = battery(w / 2 - 10, h / 2 - 40, True, 1.2)
    if kf_full:
        inner = G(empty, [[0, {'o': 1}]] + vanish(kf_full)) + G(fullb, appear(kf_full))
    else:
        inner = fullb if full else empty
    return smartphone(cx, cy, w, h, f'<rect width="{w}" height="{h}" fill="#1E2430"/>' + inner)


def rifle(x, y, s=1, rot=0):
    return g(x, y, s, f'<path d="M-120 -6 L90 -6 L90 6 L-60 6 L-90 20 L-130 20 Z" fill="#6B452E" stroke="{INK}" stroke-width="3"/><path d="M-20 -6 H140" stroke="#5A5E66" stroke-width="7"/>', rot=rot)


def old_photo(cx, cy, w, h, title=True):
    inner = (f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="#C9B48A"/>'
             + g(cx, cy + h * .2, w / 700, rocks(0, 0, 1, 11).replace('#8E9196', '#8E7A5A').replace('#9EA1A6', '#9E8A6A').replace('#7E8186', '#7E6A4A').replace('#A8AAAE', '#A8946C'))
             + f'<rect x="{cx - w * .45}" y="{cy - h * .12}" width="{w * .9}" height="{h * .14}" fill="#8E7A5A" stroke="{INK}" stroke-width="2"/>'
             + g(cx - w * .1, cy + h * .05, w / 900, rifle(0, 0, 1, -18)))
    o = portrait(cx - w / 2 - 14, cy - h / 2 - 14, w + 28, h + 28, inner)
    return o


@b
def _h01(sh):
    o = devils_den(dusk=True) + G(spirit(X(.72), Y(.56), .9, SOLDIER, expr='angry'), fade(wt(sh, 'ghost'), .6))
    o += popin(phone_bat(X(.32), Y(.36), False, 170, 320), wt(sh, 'cameras'), (X(.32), Y(.36)))
    fx('pop', sh, wt(sh, 'cameras'))
    return S(sh, o, 'push', 1.07)
@b
def _h02(sh): return t_place(sh, mountains(hz=Y(.66)) + fence(Y(.7)), 'Gettysburg, July 1863.')
@b
def _h03(sh): return t_stat(sh, 'ABOUT 51,000', 'KILLED, WOUNDED OR MISSING', mountains(hz=Y(.66), dusk=True) + overlay_dark(.3), word='51', col=RED)
@b
def _h04(sh):
    o = devils_den() + post_sign(X(.2), Y(.7), "DEVIL'S\nDEN", size=30)
    o += boxpop(sh, X(.7), Y(.16), 'DAY 2', 'day', fill=RED, size=56)
    return S(sh, o, 'pull')
@b
def _h05(sh):
    o = devils_den() + box_camera(X(.52), FY + 30, 1.4) + person(X(.24), FY + 50, P * .85, expr='determined', look=5, **CAMMAN) + person(X(.8), FY + 50, P * .8, expr='neutral', look=-4, flip=True, **CAMMAN2)
    o += label(sh, X(.5), Y(.14), "Alexander Gardner's team", (X(.3), Y(.4)), wt(sh, 'Alexander'))
    return S(sh, o, 'push')
@b
def _h06(sh):
    o = fill_bg('#3A2A20') + old_photo(X(.5), Y(.4), 560, 420)
    o += popin(sign(X(.5), Y(.66), 'HOME OF A REBEL\nSHARPSHOOTER', size=30, fill='#F2EBD0'), wt(sh, 'rebel'), (X(.5), Y(.66)))
    return S(sh, o, 'push', 1.08)
@b
def _h07(sh):
    o = info_bg()
    for i in range(6):
        r, c = divmod(i, 2)
        x, y = X(.29 + c * .42), Y(.25 + r * .145)
        o += popin(old_photo(x, y, 230, 140), max(.1, wt(sh, 'historian')) + i * .15, (x, y)); fx('paper', sh, max(.1, wt(sh, 'historian')) + i * .15, .3)
    o += boxpop(sh, X(.5), Y(.12), 'SAME BODY, 6 PHOTOS', 'six', fill='#5E6B78', size=32)
    o += slam_stamp(sh, X(.5), Y(.66), 'STAGED', wt(sh, 'staged'), size=84)
    return S(sh, o, 'push', 1.04)
@b
def _h08(sh):
    t40 = wt(sh, '40')
    o = fill_bg('#8FA86A') + ''.join(f'<path d="{blob(X(a), Y(bb), r, r * .8, seed=k + 20, n=8, jit=.2)}" fill="#9EA1A6" stroke="{INK}" stroke-width="{LW2}"/>' for k, (a, bb, r) in enumerate(((.2, .2, 90), (.8, .26, 110), (.15, .62, 100), (.84, .64, 80), (.5, .08, 70))))
    o += mark(X(.3), Y(.5), False, 2) + mark(X(.72), Y(.34), False, 2)
    path = f'<path d="M{X(.3)} {Y(.5)} Q{X(.5)} {Y(.52)} {X(.68)} {Y(.36)}" stroke="#FFFFFF" stroke-width="8" stroke-dasharray="18 14" fill="none"/>'
    o += G(path, draw(t40 - .2, .8))
    o += boxpop(sh, X(.5), Y(.6), 'ABOUT 40 YARDS', '40', fill=RED, size=40)
    o += popin(rifle(X(.62), Y(.2), 1.1, -10) + sign(X(.4), Y(.15), 'PROP?', size=30, fill='#F2EBD0'), wt(sh, 'prop'), (X(.55), Y(.2)))
    return S(sh, o, 'push', 1.04)
@b
def _h09(sh):
    tw_ = wt(sh, 'work')
    o = devils_den() + person(X(.3), FY + 50, P * .95, expr='worried', arms='hold', look=5, **TOURIST) + phone_bat(X(.66), Y(.4), w=200, h=360, kf_full=tw_)
    fx('ding', sh, tw_, .5)
    return S(sh, o, 'push')
@b
def _h10(sh):
    o = devils_den(dusk=True) + spirit(X(.72), FY + 40, P * .95, SOLDIER, expr='angry', op=.65) + box_camera(X(.48), FY + 60, 1.0)
    o += person(X(.2), FY + 60, P * .85, expr='smug', arms='point_r', look=5, **NESBITT)
    o += label(sh, X(.26), Y(.38), 'Mark Nesbitt,\nghost tours', (X(.2), Y(.5)), .2)
    o += gbub(sh, X(.5), Y(.16), 'basically: If any ghost\nhates photographers,\nit\'s that soldier.', tail=(X(.26), Y(.34)), t0=wt(sh, 'if'), size=36)
    return S(sh, o, 'push')
@b
def _h11(sh):
    tp = wt(sh, 'pointed')
    o = devils_den() + person(X(.24), FY + 60, P * .9, expr='surprised', look=5, **TOURIST)
    o += G(spirit(X(.7), FY + 40, P * .95, HIPPIE, expr='happy', arms='point_l', op=.7), fade(wt(sh, 'barefoot'), .4))
    o += label(sh, X(.62), Y(.2), 'the "helpful hippie"', (X(.7), Y(.36)), wt(sh, 'barefoot'))
    return S(sh, o, 'push')
@b
def _h12(sh): return close(sh, dict(HIPPIE, arms='point_r'), devils_den(), side=1)
@b
def _h13(sh):
    o = devils_den() + person(X(.24), FY + 60, P * .9, expr='shocked', look=6, **TOURIST)
    puff = ''.join(f'<circle cx="{X(.7) + dx}" cy="{FY - 120 + dy}" r="{r}" fill="#E9E4D8" stroke="{INK}" stroke-width="3"/>' for dx, dy, r in ((-40, 0, 40), (20, -30, 50), (50, 20, 36), (-10, 40, 34)))
    o += G(puff, [[0, {'o': 0, 's': .4}], [.05, {'o': 1}], [.5, {'s': 1.2}, 'o'], [1.4, {'o': 0}]], (X(.7), FY - 120))
    fx('whoosh', sh, 0, .4)
    return S(sh, o, 'push', 1.05)
@b
def _h14(sh):
    o = town() + f'<rect x="{X(.2)}" y="{Y(.42)}" width="{X(.6)}" height="{Y(.3)}" fill="#6B3A5A" stroke="{INK}" stroke-width="{LW2}"/>'
    o += f'<rect x="{X(.28)}" y="{Y(.5)}" width="{X(.44)}" height="{Y(.12)}" fill="#F2D98B" stroke="{INK}" stroke-width="3"/>'
    o += sign(X(.5), Y(.38), 'GHOST TOURS', size=40, fill='#1E2A44', col='#F2EBD0')
    o += boxpop(sh, X(.5), Y(.14), 'AMERICAN BATTLEFIELD TRUST', 'American', fill='#2F3D5C', size=28)
    o += boxpop(sh, X(.5), Y(.24), 'STARTED: 1990s', '1990s', fill=RED, size=40)
    o += popin(''.join(cash(X(.5) + (i - 1) * 90, Y(.66), .9, (i - 1) * 15) for i in range(3)), wt(sh, 'sell'), (X(.5), Y(.66))); fx('coins', sh, wt(sh, 'sell'), .5)
    return S(sh, o, 'push')
@b
def _h16(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='shrug', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'follow'), (X(.5), Y(.14)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
