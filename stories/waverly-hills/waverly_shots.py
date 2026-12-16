"""Short: Waverly Hills Sanatorium, Louisville (legend). No patient deaths shown: the tunnel carries a sheet-covered gurney seen from afar.
Ghost claims framed as what ghost hunters say. The owners are generic cast with name labels. Room 502 legend deliberately left out."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost')); sys.path.insert(0, os.path.join(_D, '..', 'west-virginia-penitentiary'))
from wvp_shots import *   # hall(), flashlight(), GUIDE, TOUR + greenbrier helpers (mountains, schoolhouse, boxpop, notebook, stamp ...)

NURSE = dict(skin='white', suit=('#F4F4F2', '#D9D9D4'), hair='bun', hair_col='brown', tie=None, lapels=False,
             extras='<path d="M-30 -236 H30 L24 -256 H-24 Z" fill="#FFFFFF" stroke="#161616" stroke-width="3"/><path d="M-6 -250 H6 M0 -256 V-244" stroke="#C0392F" stroke-width="3"/>')
TEACHER = dict(skin='white', suit='maroon', hair='bun', hair_col='auburn', tie=None, lapels=False)
TINA = dict(skin='peach', suit='teal', hair='long', hair_col='blonde', tie=None, lapels=False)
CHARLIE = dict(skin='peach', suit='hoodie', hair='side', hair_col='grey', moustache='grey', tie=None, lapels=False)
PATIENT = dict(skin='white', suit=('#E8E2D2', '#CFC8B6'), hair='side', hair_col='brown', tie=None, lapels=False)
BRICK, BRICK_D = '#A65A44', '#8A4636'


def lab(sh, x, y, t, to, t0): return G(label(sh, x, y, t, to, t0), appear(max(.01, t0)))


def sanatorium(x, y, s=1, night=False, lit=True):
    """The 1926 building: long brick block, four floors of open porches, central tower. (x, y) = centre of base."""
    win = '#F2D98B' if (night and lit) else ('#2A2E36' if night else '#C9D7E2')
    o = [f'<rect x="-330" y="-430" width="660" height="430" fill="{BRICK}" stroke="{INK}" stroke-width="5"/>',
         f'<rect x="-80" y="-520" width="160" height="100" fill="{BRICK_D}" stroke="{INK}" stroke-width="5"/><path d="M-96 -520 H96 L80 -548 H-80 Z" fill="#5A3A30" stroke="{INK}" stroke-width="4"/>']
    for k in range(4):
        yy = -410 + k * 100
        o.append(f'<rect x="-310" y="{yy}" width="620" height="70" fill="{win}" stroke="{INK}" stroke-width="3"/>')
        o.append(''.join(f'<path d="M{xx} {yy} V{yy + 70}" stroke="{BRICK}" stroke-width="10"/>' for xx in range(-270, 300, 60)))
        o.append(f'<path d="M-314 {yy + 70} H314" stroke="#E9E2D2" stroke-width="8"/>')
    o.append(f'<path d="M-40 0 V-60 Q0 -90 40 -60 V0 Z" fill="#3A2A22" stroke="{INK}" stroke-width="4"/>')
    return g(x, y, s, ''.join(o))


def hilltop(night=False, hz=None):
    hz = hz or Y(.66)
    sky = NIGHT_SKY if night else '#A9D3EA'
    o = fill_bg(sky) + (stars(60) + moon(X(.84), Y(.08), 30) if night else '')
    o += f'<path d="M-200 {hz + 60} Q{X(.5)} {hz - 90} {W() + 200} {hz + 60} V{H() + 200} H-200 Z" fill="{"#2C3A3A" if night else "#7DA05E"}" stroke="{INK}" stroke-width="3"/>'
    o += ''.join(tree(X(x), hz + 40, .55, night=night) for x in (.06, .94))
    return o


def gurney(x, y, s=1):
    return g(x, y, s, f'<rect x="-90" y="-40" width="180" height="14" fill="#B9BDC4" stroke="{INK}" stroke-width="3"/><path d="M-70 -26 V0 M70 -26 V0" stroke="{INK}" stroke-width="4"/>'
                      f'<circle cx="-70" cy="4" r="7" fill="#3A3E45"/><circle cx="70" cy="4" r="7" fill="#3A3E45"/>'
                      f'<path d="M-86 -40 Q-80 -74 -40 -70 Q20 -84 86 -60 V-40 Z" fill="#F4F4F2" stroke="{INK}" stroke-width="3"/>')


def crate(x, y, s=1): return g(x, y, s, f'<rect x="-40" y="-60" width="80" height="60" fill="#B98A55" stroke="{INK}" stroke-width="3"/><path d="M-40 -60 L40 0 M40 -60 L-40 0" stroke="#8A6440" stroke-width="3"/>')


def tunnel_inside():
    o = fill_bg('#2A2622')
    o += f'<path d="M-40 {H() + 40} L{X(.32)} {Y(.4)} H{X(.68)} L{W() + 40} {H() + 40} Z" fill="#4E4740" stroke="{INK}" stroke-width="3"/>'
    o += f'<path d="M{X(.32)} {Y(.4)} Q{X(.5)} {Y(.3)} {X(.68)} {Y(.4)} V{Y(.52)} H{X(.32)} Z" fill="#14120F" stroke="{INK}" stroke-width="3"/>'
    o += ''.join(f'<path d="M{X(.5) - (X(.5) + 40) * k} {Y(.4) + (H() - Y(.4)) * k} Q{X(.5)} {Y(.3) - (Y(.3) + 200) * k * .4} {X(.5) + (X(.5) + 40) * k} {Y(.4) + (H() - Y(.4)) * k}" stroke="#6A6258" stroke-width="6" fill="none"/>' for k in (.2, .45, .75))
    o += ''.join(f'<circle cx="{X(.5)}" cy="{Y(.36) - k * 60}" r="{10 + k * 4}" fill="#F2D98B" opacity=".8"/>' for k in range(0, 1))
    return o


def creeper(x, y, s=1):
    return g(x, y, s, '<ellipse cx="0" cy="0" rx="30" ry="70" fill="#0A0A10" opacity=".8"/><circle cx="0" cy="-80" r="26" fill="#0A0A10" opacity=".8"/>'
                      '<path d="M-20 -30 L-80 -80 M20 -30 L80 -80 M-20 40 L-80 90 M20 40 L80 90" stroke="#0A0A10" stroke-width="12" stroke-linecap="round" opacity=".8"/>')


def shadow_man(x, y, s=1):
    return g(x, y, s, '<circle cx="0" cy="-196" r="44" fill="#0A0A10" opacity=".75"/><path d="M-44 -150 Q0 -160 44 -150 L40 -40 L30 0 H-30 L-40 -40 Z" fill="#0A0A10" opacity=".75"/>')


@b
def _w01(sh):
    o = hilltop(True) + sanatorium(X(.5), Y(.66), .95, night=True)
    o += boxpop(sh, X(.5), Y(.13), '60,000 DEATHS?', '60', fill=RED, size=52)
    o += boxpop(sh, X(.5), Y(.24), 'A GHOST STORY TOO', 'ghost', fill='#3E4A6A', size=40)
    return S(sh, o, 'push', 1.07)


@b
def _w02(sh): return t_place(sh, hilltop() + sanatorium(X(.5), Y(.66), .95), 'Louisville, Kentucky, 1910.')


@b
def _w03(sh):
    hz = Y(.7)
    o = fill_bg('#A9D3EA') + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#7DA05E"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += f'<rect x="{X(.1)}" y="{hz - 230}" width="{X(.8)}" height="230" fill="#E9E2D2" stroke="{INK}" stroke-width="4"/><path d="M{X(.06)} {hz - 230} L{X(.5)} {hz - 330} L{X(.94)} {hz - 230} Z" fill="#5E6B78" stroke="{INK}" stroke-width="4"/>'
    o += ''.join(f'<rect x="{X(x)}" y="{hz - 180}" width="70" height="90" fill="#C9D7E2" stroke="{INK}" stroke-width="3"/>' for x in (.16, .4, .64))
    o += person(X(.3), FYC + 20, P * .9, expr='determined', arms='hold', **NURSE)
    o += boxpop(sh, X(.5), Y(.13), 'TUBERCULOSIS', 'tuberculosis', fill=RED, size=48)
    o += lab(sh, X(.72), Y(.82) - 120, 'Waverly Hills', (X(.62), hz - 240), .2)
    return S(sh, o, 'pull')


@b
def _w04(sh):
    book = '<g transform="translate(0 -104)"><rect x="-30" y="-20" width="60" height="40" fill="#2F4A6B" stroke="#161616" stroke-width="2.4"/></g>'
    o = mountains(hz=Y(.64)) + schoolhouse(X(.66), FY, .7) + person(X(.24), FYC + 10, P * .95, expr='happy', arms='hold', **dict(TEACHER, extras=book))
    o += popin(sign(X(.32), Y(.36), 'WAVERLEY\nNOVELS', size=36, fill='#F2EBD0'), wt(sh, 'Waverley'), (X(.32), Y(.36)))
    o += boxpop(sh, X(.5), Y(.13), 'WAVERLEY SCHOOL', 'schoolhouse', fill='#5E6B78', size=42)
    return S(sh, o, 'push', 1.05)


@b
def _w05(sh):
    o = hilltop() + sanatorium(X(.5), Y(.68), 1.0)
    o += boxpop(sh, X(.5), Y(.13), '1926', '1926', fill='#5E6B78', size=56)
    o += boxpop(sh, X(.5), Y(.8), 'OPEN PORCHES', 'porches', fill=RED, size=40)
    return S(sh, o, 'pull')


@b
def _w06(sh):
    hz = Y(.72)
    o = fill_bg('#F2D98B') + f'<circle cx="{X(.82)}" cy="{Y(.12)}" r="60" fill="#FFF2A8" stroke="{INK}" stroke-width="3"/>'
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#B9AE9B"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += ''.join(f'<path d="M{x} {Y(.2)} V{hz}" stroke="#E9E2D2" stroke-width="16"/>' for x in (X(.04), X(.96)))
    for i, x in enumerate((.28, .72)):
        o += f'<rect x="{X(x) - 140}" y="{hz - 80}" width="280" height="30" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/><path d="M{X(x) - 130} {hz - 50} V{hz} M{X(x) + 130} {hz - 50} V{hz}" stroke="{INK}" stroke-width="4"/>'
        o += person(X(x) - 40, hz - 40, P * .7, expr='closed' if i else 'happy', stance='none', **PATIENT)
        o += f'<path d="M{X(x) - 100} {hz - 130} Q{X(x)} {hz - 160} {X(x) + 140} {hz - 120} V{hz - 70} H{X(x) - 100} Z" fill="#7C9AC0" stroke="{INK}" stroke-width="3"/>'
    for i, (t, w) in enumerate((('FRESH AIR', 'fresh'), ('SUNLIGHT', 'sunlight'), ('FOOD + REST', 'food'))):
        o += boxpop(sh, X(.5), Y(.24) + i * 76, t, w, fill='#5E6B78', size=40)
    return S(sh, o, 'push', 1.04)


@b
def _w07(sh):
    hz = Y(.3)
    o = fill_bg('#A9D3EA') + f'<path d="M-200 {hz} L{X(.4)} {hz - 40} L{W() + 200} {Y(.78)} V{H() + 200} H-200 Z" fill="#8A6E50" stroke="{INK}" stroke-width="4"/>'
    o += f'<path d="M-200 {hz} L{X(.4)} {hz - 40} L{W() + 200} {Y(.78)}" stroke="#7DA05E" stroke-width="30" fill="none"/>'
    o += g(X(.16), hz + 10, .32, sanatorium(0, 0, 1))
    tun = f'<path d="M{X(.24)} {hz + 60} L{X(.92)} {Y(.82)}" stroke="#2A2622" stroke-width="44" stroke-linecap="round"/><path d="M{X(.24)} {hz + 60} L{X(.92)} {Y(.82)}" stroke="#4E4740" stroke-width="30" stroke-linecap="round"/>'
    o += G(tun, draw(wt(sh, 'tunnel'), .7))
    o += popin(sign(X(.62), Y(.42), 'TUNNEL', size=40, fill='#F2EBD0'), wt(sh, 'tunnel') + .4, (X(.62), Y(.42)))
    fx('whoosh', sh, wt(sh, 'tunnel'), .3)
    return S(sh, o, 'push', 1.04)


@b
def _w08(sh):
    st, en, d = span(sh)
    o = tunnel_inside()
    o += G(crate(X(.5), Y(.62), .9), [[0, {'ty': 300, 's': 1.4}], [wt(sh, 'supplies') + .6, {'ty': -120, 's': .6}, 'l']], (X(.5), Y(.62)))
    t2 = wt(sh, 'dead')
    o += G(gurney(X(.5), Y(.6), 1.0), [[0, {'o': 0}], [t2, {'o': 0, 'ty': -120, 's': .5}], [t2 + .1, {'o': 1}], [d, {'ty': 260, 's': 1.3}, 'l']], (X(.5), Y(.6)))
    o += boxpop(sh, X(.5), Y(.13), 'SUPPLIES UP', 'supplies', fill='#5E6B78', size=44)
    o += boxpop(sh, X(.5), Y(.23), 'OUT OF SIGHT', 'sight', fill=RED, size=44)
    return S(sh, o, 'none')


@b
def _w09(sh):
    hz = Y(.7)
    o = hilltop(True, hz=Y(.66)) + f'<path d="M{X(.3)} {hz} V{hz - 160} Q{X(.5)} {hz - 260} {X(.7)} {hz - 160} V{hz} Z" fill="#14120F" stroke="{INK}" stroke-width="5"/>'
    o += f'<path d="M{X(.26)} {hz} V{hz - 170} Q{X(.5)} {hz - 290} {X(.74)} {hz - 170} V{hz}" fill="none" stroke="#8C857C" stroke-width="18"/>'
    o += popin(sign(X(.5), Y(.18), '"THE BODY CHUTE"', size=46, fill='#F2EBD0', col=RED), wt(sh, 'body'), (X(.5), Y(.18)))
    fx('boom', sh, wt(sh, 'body'), .35)
    return S(sh, o, 'push', 1.08)


@b
def _w10(sh):
    bottle = g(X(.5), Y(.46), 1.4, f'<rect x="-40" y="-110" width="80" height="110" rx="10" fill="#E9A84A" opacity=".9" stroke="{INK}" stroke-width="3"/><rect x="-44" y="-134" width="88" height="28" rx="6" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/><rect x="-30" y="-80" width="60" height="40" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
    o = info_bg() + popin(bottle, .2, (X(.5), Y(.4))) + boxpop(sh, X(.5), Y(.13), 'NEW DRUGS', 'drugs', fill=GREEN, size=48)
    o += slam_stamp(sh, X(.5), Y(.66), 'CLOSED, EARLY 1960s', wt(sh, 'closed'), size=40)
    return S(sh, o, 'push', 1.05)


@b
def _w11(sh):
    hz = Y(.72)
    o = hilltop(True, hz=Y(.62)) + sanatorium(X(.5), Y(.58), .55, night=True, lit=False)
    o += person(X(.3), FYC, P * .9, expr='happy', **TINA) + person(X(.7), FYC, P * .9, expr='grin', flip=True, **CHARLIE)
    o += lab(sh, X(.18), Y(.6) + 20, 'Tina', (X(.27), FYC - 196 * P * .9 + 10), wt(sh, 'Tina'))
    o += lab(sh, X(.84), Y(.6) + 20, 'Charlie', (X(.74), FYC - 196 * P * .9 + 10), wt(sh, 'Charlie'))
    o += boxpop(sh, X(.5), Y(.12), 'BOUGHT IN 2001', '2001', fill='#5E6B78', size=46)
    o += boxpop(sh, X(.5), Y(.22), 'OVERNIGHT TOURS', 'night', fill=RED, size=44)
    return S(sh, o, 'push', 1.05)


@b
def _w12(sh):
    st, en, d = span(sh)
    o = hall(False) + overlay_dark(.12)
    o += G(shadow_man(X(.35), FYC, P * .85), [[0, {'tx': -X(.3), 'o': 0}], [.3, {'o': 1}], [d, {'tx': X(.3)}, 'l']])
    t = wt(sh, 'Creeper')
    o += G(creeper(X(.78), Y(.4), 1.0), [[0, {'o': 0, 'ty': 120}], [t, {'o': 0, 'ty': 120}], [t + .2, {'o': 1}], [d, {'ty': -60}, 'l']], (X(.78), Y(.4)))
    o += popin(sign(X(.5), Y(.13), '"THE CREEPER"', size=44, fill='#F2EBD0', col=RED), t, (X(.5), Y(.13)))
    o += caption(sh, 'What ghost hunters say.', .1)
    return S(sh, o, 'push', 1.05)


@b
def _w13(sh):
    t1, t2 = wt(sh, '60'), wt(sh, '8')
    o = info_bg() + popin(price_box(X(.5), Y(.3), '60,000', fill='#5E6B78', size=80), max(.05, t1 - .2), (X(.5), Y(.3)))
    o += G(f'<path d="M{X(.5) - 190} {Y(.3) + 10} L{X(.5) + 190} {Y(.3) - 20}" stroke="{RED}" stroke-width="12" stroke-linecap="round"/>', draw(t1 + .5, .3))
    o += popin(price_box(X(.5), Y(.52), 'ABOUT 8,000', fill=RED, size=72), t2, (X(.5), Y(.52)))
    o += boxpop(sh, X(.5), Y(.68), 'HISTORIANS\' ESTIMATE', tt=t2 + .4, fill='#3E4A6A', size=34)
    fx('click', sh, t1 + .5); fx('ding', sh, t2, .5)
    return S(sh, o, 'push', 1.04)


@b
def _w15(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='point_r', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=48, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)


# ---- QA fixes (storyboard 2026-12-16)
def pavilion(hz):
    o = f'<rect x="{X(.1)}" y="{hz - 230}" width="{X(.8)}" height="230" fill="#E9E2D2" stroke="{INK}" stroke-width="4"/><path d="M{X(.06)} {hz - 230} L{X(.5)} {hz - 330} L{X(.94)} {hz - 230} Z" fill="#5E6B78" stroke="{INK}" stroke-width="4"/>'
    return o + ''.join(f'<rect x="{X(x)}" y="{hz - 180}" width="70" height="90" fill="#C9D7E2" stroke="{INK}" stroke-width="3"/>' for x in (.16, .4, .64))


@b
def _w02(sh):
    hz = Y(.7)
    o = fill_bg('#A9D3EA') + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#7DA05E"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>' + pavilion(hz)
    o += ''.join(tree(X(x), hz + 10, .6) for x in (.04, .96))
    return t_place(sh, o, 'Louisville, Kentucky, 1910.')


@b
def _w11(sh):
    o = hilltop(True, hz=Y(.62)) + sanatorium(X(.5), Y(.58), .55, night=True, lit=False)
    s = P * .9; hy = FYC - 196 * s
    o += person(X(.3), FYC, s, expr='happy', **TINA) + person(X(.7), FYC, s, expr='grin', flip=True, **CHARLIE)
    o += lab(sh, X(.14), Y(.4), 'Tina', (X(.27), hy - 50), wt(sh, 'Tina'))
    o += lab(sh, X(.86), Y(.4), 'Charlie', (X(.73), hy - 50), wt(sh, 'Charlie'))
    o += boxpop(sh, X(.5), Y(.12), 'BOUGHT IN 2001', '2001', fill='#5E6B78', size=46)
    o += boxpop(sh, X(.5), Y(.22), 'OVERNIGHT TOURS', 'night', fill=RED, size=44)
    return S(sh, o, 'push', 1.05)
