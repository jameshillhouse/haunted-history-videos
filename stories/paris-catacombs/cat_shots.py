"""Short: The Paris Catacombs (9:16). Cartoon bones only (round skulls, simple femurs), no gore, nobody hurt on screen.
Real people are generic cast with name labels."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
for p in ('../../lib', '../flannan-isles', '../lizzie-borden', '../greenbrier-ghost'): sys.path.insert(0, os.path.join(_D, p))
from flannan_shots import *
B.clear()

KING = dict(skin='white', suit=('#3E4F8E', '#2F3D70'), hair='long', hair_col='white', tie=None, lapels=False)
INSP = dict(skin='white', suit='brown', hair='side', hair_col='white', tie=None, lapels=False, extras=coat_buttons())
THURY = dict(skin='white', suit='navy', hair='swoop', hair_col='brown', tie=None, extras=coat_buttons())
NEIGH = dict(skin='white', suit=('#8A6A9A', '#6E5480'), hair='bun', hair_col='brown', tie=None, lapels=False)
WORKER = dict(skin='white', suit='brown', hair='none', hat='cap', hat_col='#4E3121', tie=None, lapels=False)
PRIEST = dict(skin='white', suit='black', hair='bald', hair_col='grey', tie=None, lapels=False, extras=collar())
TOURIST = dict(skin='white', suit='orange', hair='curly', hair_col='blonde', tie=None, lapels=False)
COP = dict(skin='white', suit='navy', hair='none', hat='cap', hat_col='#232E47', tie=None, lapels=False, extras=badge2())
STONE, STONE_D = '#C9B999', '#A8976F'


def skull(x, y, s=1):
    return g(x, y, s, f'<path d="M-20 6 Q-24 -24 0 -26 Q24 -24 20 6 L14 14 H-14 Z" fill="#EFE6CF" stroke="{INK}" stroke-width="2.4"/>'
                      f'<circle cx="-8" cy="-6" r="5.5" fill="#3A2E24"/><circle cx="8" cy="-6" r="5.5" fill="#3A2E24"/><path d="M-6 10 V14 M0 10 V14 M6 10 V14" stroke="{INK}" stroke-width="1.6"/>')


def bone(x, y, s=1, rot=0):
    return g(x, y, s, f'<path d="M-30 -4 H30 M-30 4 H30" stroke="{INK}" stroke-width="2"/><rect x="-30" y="-5" width="60" height="10" fill="#EFE6CF"/>'
                      f'<circle cx="-32" cy="-5" r="6" fill="#EFE6CF" stroke="{INK}" stroke-width="2"/><circle cx="-32" cy="5" r="6" fill="#EFE6CF" stroke="{INK}" stroke-width="2"/>'
                      f'<circle cx="32" cy="-5" r="6" fill="#EFE6CF" stroke="{INK}" stroke-width="2"/><circle cx="32" cy="5" r="6" fill="#EFE6CF" stroke="{INK}" stroke-width="2"/>', rot=rot)


def bone_wall(x0, y0, x1, y1, s=.9):
    """Neat ossuary wall: rows of bone ends with a band of skulls."""
    o = f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#D8CCB0" stroke="{INK}" stroke-width="3"/>'
    rows = int((y1 - y0) / (30 * s))
    for r in range(rows):
        yy = y0 + 16 * s + r * 30 * s
        band = r in (rows // 3, 2 * rows // 3)
        xx = x0 + 18 * s + (14 * s if r % 2 else 0)
        while xx < x1 - 14 * s:
            o += skull(xx, yy, .55 * s) if band else f'<circle cx="{xx:.0f}" cy="{yy:.0f}" r="{9 * s:.0f}" fill="#EFE6CF" stroke="{INK}" stroke-width="1.8"/>'
            xx += (26 if band else 22) * s
    return o


def tunnel_bg(lit=True):
    """Stone gallery in perspective: arched vault, floor, warm lamps."""
    cx, vy = X(.5), Y(.36)
    o = fill_bg('#2A231C')
    o += f'<path d="M-40 {Y(.86)} L{cx - 90} {vy + 90} L{cx + 90} {vy + 90} L{W() + 40} {Y(.86)} Z" fill="#8A7A5E" stroke="{INK}" stroke-width="3"/>'
    o += f'<path d="M-40 -40 L{cx - 90} {vy - 60} Q{cx} {vy - 130} {cx + 90} {vy - 60} L{W() + 40} -40 Z" fill="#6E6048" stroke="{INK}" stroke-width="3"/>'
    o += f'<path d="M-40 -40 L{cx - 90} {vy - 60} L{cx - 90} {vy + 90} L-40 {Y(.86)} Z" fill="{STONE}" stroke="{INK}" stroke-width="3"/>'
    o += f'<path d="M{W() + 40} -40 L{cx + 90} {vy - 60} L{cx + 90} {vy + 90} L{W() + 40} {Y(.86)} Z" fill="{STONE_D}" stroke="{INK}" stroke-width="3"/>'
    o += f'<path d="M{cx - 90} {vy - 60} Q{cx} {vy - 130} {cx + 90} {vy - 60} V{vy + 90} H{cx - 90} Z" fill="#120E0A" stroke="{INK}" stroke-width="3"/>'
    if lit: o += lantern_glow(X(.2), Y(.3), 160) + lantern_glow(X(.8), Y(.3), 160)
    return o


def paris_street(cracked=False, night=False):
    hz = Y(.5)
    o = sky('#1E2A44' if night else '#C9D3DA') + buildings(hz, seed=21, palette=('#E2D6BC', '#D4C4A2', '#CDBE9E', '#E8DCC4'))
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{Y(.08)}" fill="#8E8A84" stroke="{INK}" stroke-width="3"/>'
    o += f'<rect x="-200" y="{Y(.58)}" width="{W() + 400}" height="{H()}" fill="#B5A485"/>'
    for r in range(4):  # quarry galleries below
        o += f'<path d="M{X(.05) + r * X(.25)} {Y(.78)} Q{X(.15) + r * X(.25)} {Y(.66)} {X(.25) + r * X(.25)} {Y(.78)} Z" fill="#3A2E24" stroke="{INK}" stroke-width="2.4"/>'
    if night: o += overlay_dark(.35)
    return o


def cart(x, y, s=1, load=True):
    o = (f'<rect x="-90" y="-70" width="180" height="60" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'
         f'<circle cx="-50" cy="-6" r="28" fill="#6B452E" stroke="{INK}" stroke-width="3"/><circle cx="50" cy="-6" r="28" fill="#6B452E" stroke="{INK}" stroke-width="3"/>'
         f'<path d="M90 -50 L150 -30" stroke="{INK}" stroke-width="5"/>')
    if load: o += f'<path d="M-86 -70 Q0 -120 86 -70 Z" fill="#2B2C30" stroke="{INK}" stroke-width="3"/>'
    return g(x, y, s, o)


def torch(x, y, s=1):
    return g(x, y, s, f'<rect x="-5" y="-60" width="10" height="60" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>'
                      f'<path d="M0 -60 C-22 -64 -18 -96 0 -110 C18 -96 22 -64 0 -60 Z" fill="#F08A2E" stroke="{INK}" stroke-width="2"/>') + lantern_glow(x, y - 100 * s, 120 * s)


def graves(y, n=9, seed=3):
    import random
    r = random.Random(seed)
    o = ''
    for i in range(n):
        x = X(.06) + i * X(.11) + r.uniform(-10, 10)
        yy = y + (i % 3) * 30
        o += f'<path d="M{x - 18} {yy} V{yy - 50} M{x - 34} {yy - 36} H{x - 2}" stroke="{INK}" stroke-width="6"/>' if i % 2 else gravestone(x, yy, .7)
    return o


# ================================================================= builders
@b
def _p01(sh):
    hz = Y(.34)
    o = sky('#C9D3DA') + buildings(hz, seed=21, palette=('#E2D6BC', '#D4C4A2', '#CDBE9E', '#E8DCC4'), hmin=.5, hmax=.9)
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="24" fill="#8E8A84" stroke="{INK}" stroke-width="3"/>'
    o += f'<rect x="-200" y="{hz + 24}" width="{W() + 400}" height="{H()}" fill="#3A2E24"/>' + bone_wall(X(.06), hz + 70, X(.94), Y(.72))
    o += G(stat_card(X(.5), Y(.56), '6 MILLION', 'PEOPLE BELOW PARIS', GREEN, size=64), pop(wt(sh, '6')), (X(.5), Y(.56)))
    fx('ding', sh, wt(sh, '6'), .6)
    return S(sh, o, cam=pull(span(sh)[2], 1.5, dur=2.4, ty0=-160))
@b
def _p02(sh):
    st, en, d = span(sh)
    t = wt(sh, 'caved')
    o = paris_street()
    o += G(f'<path d="M{X(.15)} {Y(.5)} L{X(.3)} {Y(.62)} L{X(.5)} {Y(.56)} L{X(.7)} {Y(.66)} L{X(.88)} {Y(.52)} Z" fill="#1A140F" stroke="{INK}" stroke-width="3"/>', pop(t, .3, .2), (X(.5), Y(.57)))
    o += popin(sign(X(.5), Y(.13), "RUE DE L'ENFER", size=44, fill='#2F3D5C', col='#FFFFFF'), wt(sh, 'Rue') if wt(sh, 'Rue') else .3, (X(.5), Y(.13)))
    o += popin(caps(X(.5), Y(.22), '"ROAD TO HELL"', 40, '#FFFFFF', stroke=INK, sw=5), wt(sh, 'Road'), (X(.5), Y(.22)))
    o += boxpop(sh, X(.5), Y(.7), '300 METERS', '300', fill=RED, size=50)
    fx('boom', sh, t, .6)
    return S(sh, o + wtext(36, Y(.31), 'Paris, 1774.', 52, 'start', kf=type_cps(.1, 'Paris, 1774.', 16)), cam=shake(t, 8, .4) + [[d, {'tx': 0}]])
@b
def _p03(sh):
    o = paris_street() + G(person(X(.16), Y(.86), .9, expr='determined', arms='hold', **INSP) + lantern(X(.16) + 30, Y(.76), .7), fade(wt(sh, '1777'), .3))
    o += popin(person(X(.8), Y(.57), 1.0, expr='smug', arms='point_l', hat=None, **KING) + label(sh, X(.7), Y(.13), 'Louis XVI', (X(.78), Y(.37)), wt(sh, 'King')), wt(sh, 'King'), (X(.8), Y(.47)))
    o += popin(caps(X(.42), Y(.67), 'LIMESTONE QUARRIES', 38, '#FFFFFF', stroke=INK, sw=5), wt(sh, 'limestone'), (X(.42), Y(.67)))
    o += boxpop(sh, X(.26), Y(.22), '1777', '1777', fill='#5E6B78', size=50)
    return S(sh, o, 'push', 1.05)
@b
def _p04(sh):
    hz = Y(.5)
    o = sky('#B9C3C9', '#7E8A6E', hz)
    o += buildings(hz - 10, seed=5, palette=('#CDBE9E', '#D4C4A2'), hmin=.5, hmax=.8) + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#7E8A6E"/>'
    o += graves(hz + 90, 9) + graves(hz + 190, 9, 8)
    o += popin(sign(X(.5), Y(.13), 'HOLY INNOCENTS CEMETERY', size=34, fill='#F2EBD0'), .2, (X(.5), Y(.13)))
    o += G(stat_card(X(.5), Y(.66), '10 CENTURIES', 'IN USE (NEARLY)', '#5E6B78', size=56), pop(wt(sh, 'ten')), (X(.5), Y(.66)))
    fx('ding', sh, wt(sh, 'ten'), .5)
    return S(sh, o, 'pan')
@b
def _p05(sh):
    t = wt(sh, 'Gas')
    o = fill_bg('#6E5A44') + f'<rect x="-200" y="{Y(.66)}" width="{W() + 400}" height="{H()}" fill="#4A3A2A"/>'
    o += ''.join(f'<rect x="{xx}" y="{yy}" width="96" height="48" fill="#8A7458" stroke="{INK}" stroke-width="2"/>' for yy in range(int(Y(.1)), int(Y(.66)), 48) for xx in range(-40 + (48 if (yy // 48) % 2 else 0), W(), 96))
    o += G(f'<path d="M{X(.5)} {Y(.1)} L{X(.46)} {Y(.3)} L{X(.55)} {Y(.4)} L{X(.48)} {Y(.62)}" stroke="{INK}" stroke-width="7" fill="none"/>', draw(t - .3, .4))
    o += G(''.join(f'<path d="{blob(X(.5) + dx, Y(.36) + dy, 90, 60, seed=i + 4)}" fill="#8FC46A" opacity=".55"/>' for i, (dx, dy) in enumerate(((-100, -40), (90, 0), (-40, 80), (60, -120)))),
           [[0, {'o': 0, 's': .5}], [t, {'o': 0, 's': .5}], [t + 1.0, {'o': 1, 's': 1}, 'o']], (X(.5), Y(.36)))
    o += person(X(.2), Y(.74), 1.1, expr='worried', arms='hold', **NEIGH) + person(X(.82), Y(.74), 1.1, expr='sad', flip=True, **dict(WORKER, hat=None, hair='side'))
    o += boxpop(sh, X(.5), Y(.08) + 20, 'SPRING 1780', '1780', fill='#5E6B78', size=44)
    fx('thud', sh, t, .5)
    return S(sh, o, 'push', 1.05)
@b
def _p06(sh):
    ln = line(sh)
    hx, hy = X(.5), Y(.5)
    o = fill_bg('#8A7458') + G(f'<path d="{blob(X(.5), Y(.42), 300, 200, seed=7)}" fill="#8FC46A" opacity=".35"/>', fade(0, .4))
    o += person(hx, feet_for(hy, 2.6), 2.6, expr='worried', arms='chin', talk=(ln['t0'], ln['t1']), **NEIGH)
    o += say(X(.5), Y(.16), 'Does anyone else\nsmell that?', 54, to=(hx, hy - 130), kf=appear(ln['t0']))
    return S(sh, o, 'push', 1.06, o=(hx, hy))
@b
def _p07(sh):
    st, en, d = span(sh)
    o = paris_street(night=True) + stars(30)
    o += popin(stamp(X(.5), Y(.13), 'CLOSED', RED, 56), wt(sh, 'shut'), (X(.5), Y(.13)))
    t = wt(sh, 'night')
    o += G(cart(X(.3), Y(.56), 1.0) + person(X(.62), Y(.58), .8, expr='neutral', arms='hold', **WORKER) + torch(X(.66), Y(.44), .9),
           [[0, {'tx': -300}], [t, {'tx': -120}, 'o'], [d, {'tx': 80}, 'l']])
    o += boxpop(sh, X(.5), Y(.7), 'DECEMBER 1785', '1785', fill='#5E6B78', size=44)
    return S(sh, o, 'push', 1.05)
@b
def _p08(sh):
    o = tunnel_bg() + person(X(.5), Y(.72), 1.2, expr='closed', arms='up', **PRIEST)
    o += G(burst(X(.5), Y(.3), 80, '#F7D35C'), pop(wt(sh, 'blessed')), (X(.5), Y(.3)))
    o += boxpop(sh, X(.5), Y(.12), 'APRIL 7, 1786', 'April', fill=GOLD, size=48)
    o += popin(sign(X(.5), Y(.22) + 6, "THE CITY'S OSSUARY", size=34, fill='#F2EBD0'), wt(sh, 'ossuary'), (X(.5), Y(.22)))
    return S(sh, o, 'push', 1.05)
@b
def _p09(sh):
    o = fill_bg('#2A231C') + bone_wall(-20, Y(.08), W() + 20, Y(.8), 1.1) + overlay_dark(.25)
    o += G(stat_card(X(.5), Y(.44), '6 MILLION+', 'PEOPLE IN ALL', GREEN, size=66), pop(wt(sh, '6')), (X(.5), Y(.44)))
    fx('ding', sh, wt(sh, '6'), .6)
    return S(sh, o, 'pan')
@b
def _p10(sh):
    st, en, d = span(sh)
    o = tunnel_bg() + bone_wall(X(.04), Y(.3), X(.38), Y(.7))
    o += G(bone_wall(X(.62), Y(.3), X(.96), Y(.7)), [[0, {'wipe': 0}], [min(d, 2.5), {'wipe': 1}, 'l']], None)
    o += person(X(.5), Y(.74), 1.0, expr='happy', arms='present', **THURY)
    o += label(sh, X(.5), Y(.12), 'Héricart de Thury,\ninspector', (X(.5), Y(.42)), wt(sh, 'inspector'))
    o += boxpop(sh, X(.5), Y(.24) + 10, 'FROM 1810', '1810', fill='#5E6B78', size=40)
    return S(sh, o, 'push', 1.04)
@b
def _p11(sh):
    o = fill_bg('#E9E1C8')
    import random
    r = random.Random(4)
    paths = ''
    for i in range(26):
        x0, y0 = r.uniform(X(.06), X(.94)), r.uniform(Y(.18), Y(.66))
        paths += f'<path d="M{x0:.0f} {y0:.0f} L{x0 + r.uniform(-140, 140):.0f} {y0 + r.uniform(-90, 90):.0f}" stroke="#6B5A40" stroke-width="7" stroke-linecap="round"/>'
    o += f'<rect x="{X(.04)}" y="{Y(.15)}" width="{X(.92)}" height="{Y(.54)}" fill="#F5EEDA" stroke="{INK}" stroke-width="{LW2}"/>' + G(paths, draw(wt(sh, '300'), 1.0))
    o += G(f'<path d="M{X(.4)} {Y(.42)} L{X(.6)} {Y(.44)}" stroke="#C0392F" stroke-width="12" stroke-linecap="round"/>', pop(wt(sh, '1')), (X(.5), Y(.43)))
    o += boxpop(sh, X(.3), Y(.75) - 20, '1.5 KM BONES', '1', fill=RED, size=40)
    o += boxpop(sh, X(.72), Y(.08) + 20, '300 KM TUNNELS', '300', fill='#5E6B78', size=40)
    fx('paper', sh, 0, .5)
    return S(sh, o, 'push', 1.05)
@b
def _p12(sh):
    o = tunnel_bg() + G(f'<path d="M{X(.5)} {Y(.0)} V{Y(.28)}" stroke="#111" stroke-width="16"/>', draw(wt(sh, 'black') - .2, .5))
    o += person(X(.5), Y(.76), 1.2, expr='worried', look=-4, arms='shrug', **TOURIST)
    o += label(sh, X(.72), Y(.36), 'the black line', (X(.53), Y(.16)), wt(sh, 'line'))
    o += G(bubble(X(.5), Y(.44), 'Which way\nis out?', None, 40), pop(wt(sh, 'separated')), (X(.5), Y(.44)))
    fx('pop', sh, wt(sh, 'separated'), .5)
    return S(sh, o, 'push', 1.06, o=(X(.5), Y(.3)))
@b
def _p13(sh):
    t = wt(sh, 'police')
    o = fill_bg('#0E0C0A') + f'<rect x="{X(.1)}" y="{Y(.2)}" width="{X(.8)}" height="{Y(.2)}" fill="#DCE6F0" stroke="{INK}" stroke-width="3"/>'
    o += ''.join(f'<rect x="{X(.14) + c * X(.19)}" y="{Y(.5) + r * 60}" width="70" height="40" rx="8" fill="#7C2F35" stroke="{INK}" stroke-width="2.4"/>' for r in range(2) for c in range(4))
    o += G(f'<path d="M{X(.96)} {Y(.66)} L{X(.1)} {Y(.2)} L{X(.1)} {Y(.62)} Z" fill="#F7E7A0" opacity=".25"/>', fade(t, .3))
    o += G(person(X(.86), Y(.74), 1.0, expr='surprised', arms='point_l', flip=True, **COP), fade(t, .3))
    o += boxpop(sh, X(.3), Y(.08) + 20, 'ILLEGAL SINCE 1955', '1955', fill=RED, size=36)
    o += boxpop(sh, X(.5), Y(.3), 'SECRET CINEMA, 2004', '2004', fill='#2F3D5C', size=36)
    fx('click', sh, t, .5)
    return S(sh, o, 'push', 1.05)
@b
def _p15(sh):
    ln = line(sh)
    o = host_wall() + g(X(.2), Y(.4), 1.6, skull(0, 0)) + host(X(.58), H() * 1.2, 3.4, expr='talk', arms='point_l', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'follow'), (X(.5), Y(.14)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
