"""Short: The ghosts of Flight 401 (9:16). No crash shown: a night sky and a dark swamp only; nobody hurt on screen.
Generic wide-body jet with no livery or logo. Loft and Repo are generic cast with name labels; their 'ghosts' are the same
cast drawn pale, as the claims describe. The airline official's line is a real quote (Serling via Skeptoid)."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
for p in ('../../lib', '../flannan-isles', '../lizzie-borden', '../greenbrier-ghost'): sys.path.insert(0, os.path.join(_D, p))
from flannan_shots import *
B.clear()

UNI = ('#2F3D5C', '#232E47')
LOFT = dict(skin='peach', suit=UNI, hair='side', hair_col='grey', hat='cap', hat_col='#232E47', tie='#2B2C30', extras=brass())
REPO = dict(skin='peach', suit=UNI, hair='bald', hair_col='dark', glasses=True, tie='#2B2C30', extras=brass())
STOCK = dict(skin='peach', suit=UNI, hair='swoop', hair_col='brown', tie='#2B2C30', extras=brass())
ATT = dict(skin='white', suit=('#5C8FC9', '#4A76A8'), hair='bun', hair_col='blonde', tie=None, lapels=False)
ATT2 = dict(skin='white', suit=('#5C8FC9', '#4A76A8'), hair='long', hair_col='dark', tie=None, lapels=False)
CAPT = dict(skin='white', suit=UNI, hair='none', hat='cap', hat_col='#232E47', tie='#2B2C30')
BOSS = dict(skin='white', suit='grey', hair='side', hair_col='grey', tie='#C0392F')
REP = dict(skin='white', suit='navy', hair='swoop', hair_col='brown', glasses=True, tie='#2F3D5C')
PALE = (GHOST_SKIN, ('#DCE8EF', '#B9CDD9'))


def pale(who): return dict(who, skin=GHOST_SKIN, suit=PALE[1], hat_col='#C9DAE4', hair_col='#DDE6EA')


def jet(x, y, s=1, lights=True):
    """Generic three-engine wide-body jet, side view, facing right, plain white with a grey stripe."""
    o = (f'<path d="M-300 -10 Q-310 -40 -280 -46 L220 -46 Q300 -46 320 -20 Q300 6 220 6 L-280 6 Q-300 4 -300 -10 Z" fill="#F4F4F2" stroke="{INK}" stroke-width="{LW2}"/>'
         f'<path d="M-280 -22 H260" stroke="#8E9196" stroke-width="8"/>'
         f'<path d="M-240 -46 L-290 -150 L-230 -150 L-160 -46 Z" fill="#F4F4F2" stroke="{INK}" stroke-width="{LW2}"/>'
         f'<rect x="-270" y="-128" width="90" height="34" rx="16" fill="#DADAD6" stroke="{INK}" stroke-width="3"/>'
         f'<path d="M-40 -6 L-140 80 L-90 80 L40 -6 Z" fill="#DADAD6" stroke="{INK}" stroke-width="{LW2}"/>'
         f'<rect x="-120" y="16" width="80" height="30" rx="14" fill="#C9C9C4" stroke="{INK}" stroke-width="3"/>'
         + ''.join(f'<circle cx="{x_}" cy="-30" r="5" fill="#2F3D5C"/>' for x_ in range(-250, 230, 22))
         + f'<path d="M262 -36 L290 -36 L300 -24 L262 -24 Z" fill="#2F3D5C"/>')
    if lights: o += '<circle cx="320" cy="-20" r="6" fill="#F26B5B"/><circle cx="-300" cy="-14" r="5" fill="#7CF08A"/>'
    return g(x, y, s, o)


def night_sky(): return fill_bg('#121A30') + stars(70) + moon(X(.8), Y(.12), 36)


def cockpit(light_on=False, dark=True):
    o = fill_bg('#1E2433')
    o += f'<path d="M-40 {Y(.1)} L{X(.3)} {Y(.06)} L{X(.7)} {Y(.06)} L{W() + 40} {Y(.1)} L{W() + 40} {Y(.34)} L-40 {Y(.34)} Z" fill="#0E1322" stroke="{INK}" stroke-width="{LW2}"/>' + stars(30, 9).replace('r="', 'r="0.')
    o += f'<path d="M{X(.5)} {Y(.06)} V{Y(.34)}" stroke="#3A3F48" stroke-width="14"/>'
    o += f'<rect x="-40" y="{Y(.5)}" width="{W() + 80}" height="{Y(.5)}" fill="#3A3F48" stroke="{INK}" stroke-width="{LW2}"/>'
    for i in range(6):
        cx = X(.12) + i * X(.152)
        o += f'<circle cx="{cx}" cy="{Y(.56)}" r="30" fill="#1E2230" stroke="{INK}" stroke-width="3"/><path d="M{cx} {Y(.56)} L{cx + 16} {Y(.56) - 18}" stroke="#F4F4F2" stroke-width="3"/>'
    col = '#7CF08A' if light_on else '#4A4D54'
    o += f'<rect x="{X(.44)}" y="{Y(.62)}" width="{X(.12)}" height="44" rx="6" fill="#2B2E35" stroke="{INK}" stroke-width="3"/><circle cx="{X(.5)}" cy="{Y(.62) + 22}" r="13" fill="{col}" stroke="{INK}" stroke-width="2"/>'
    o += caps(X(.5), Y(.62) + 64, 'GEAR', 20, '#C9CCD0')
    return o


def altimeter(cx, cy, r=150, kf=None):
    o = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#1E2230" stroke="{INK}" stroke-width="6"/>' + f'<circle cx="{cx}" cy="{cy}" r="{r - 14}" fill="none" stroke="#5A5E66" stroke-width="3"/>'
    for k in range(10):
        a = math.pi * 2 * k / 10 - math.pi / 2
        o += f'<path d="M{cx + (r - 20) * math.cos(a):.0f} {cy + (r - 20) * math.sin(a):.0f} L{cx + (r - 40) * math.cos(a):.0f} {cy + (r - 40) * math.sin(a):.0f}" stroke="#F4F4F2" stroke-width="5"/>'
        o += caps(cx + (r - 62) * math.cos(a), cy + (r - 62) * math.sin(a), str(k), 26, '#F4F4F2')
    hand = f'<path d="M{cx} {cy + 14} L{cx} {cy - r + 30}" stroke="#F7D35C" stroke-width="9" stroke-linecap="round"/>'
    return o + G(hand, kf or [], (cx, cy)) + f'<circle cx="{cx}" cy="{cy}" r="12" fill="#F4F4F2" stroke="{INK}" stroke-width="3"/>'


def swamp(night=True):
    hz = Y(.52)
    o = night_sky() + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#1D2E2A"/>' + waves(hz + 40, '#5A7A72', 4, 11, .35)
    for i in range(14):
        x = X(.03) + i * X(.075)
        o += f'<path d="M{x} {hz + 20} Q{x - 6} {hz - 60 - (i % 4) * 14} {x + 4} {hz - 90 - (i % 3) * 20}" stroke="#2F4A3A" stroke-width="6" fill="none"/>'
    return o


def galley(oven_face=False, op=.0):
    o = fill_bg('#D9DCE0') + f'<rect x="-40" y="{Y(.7)}" width="{W() + 80}" height="{H()}" fill="#8E9196"/>'
    o += f'<rect x="{X(.1)}" y="{Y(.14)}" width="{X(.8)}" height="{Y(.5)}" fill="#B9BDC3" stroke="{INK}" stroke-width="{LW2}"/>'
    for r in range(2):
        for c in range(2):
            x0, y0 = X(.14) + c * X(.38), Y(.17) + r * Y(.24)
            o += f'<rect x="{x0}" y="{y0}" width="{X(.34)}" height="{Y(.21)}" rx="8" fill="#C9CCD0" stroke="{INK}" stroke-width="3"/>'
    ox, oy = X(.14), Y(.17)
    o += f'<rect x="{ox + 30}" y="{oy + 30}" width="{X(.34) - 60}" height="{Y(.21) - 70}" fill="#2B2E35" stroke="{INK}" stroke-width="3"/>'
    o += caps(ox + X(.17), oy + Y(.21) - 22, 'OVEN', 24, INK)
    return o


def oven_face(cx, cy, s=.5, kf=None):
    return G(person(cx, feet_for(cy, s), s, expr='neutral', **pale(REPO)), kf or fade(0, .5))


# ================================================================= builders
@b
def _f01(sh):
    o = fill_bg('#E6E2D8') + f'<rect x="-40" y="{Y(.7)}" width="{W() + 80}" height="{H()}" fill="#5C6E8A"/>'
    for r in range(3):
        for c in range(3):
            x, y = X(.18) + c * X(.32), Y(.36) + r * Y(.14)
            o += f'<rect x="{x - 50}" y="{y - 60}" width="100" height="110" rx="20" fill="#3E5A7A" stroke="{INK}" stroke-width="3"/>'
    o += ''.join(f'<ellipse cx="{X(.1) + k * X(.2)}" cy="{Y(.18)}" rx="40" ry="26" fill="#AFC6D6" stroke="{INK}" stroke-width="3"/>' for k in range(5))
    o += G(person(X(.32), Y(.74), 1.3, expr='neutral', **pale(LOFT)), [[0, {'o': 0}], [.6, {'o': .7}]])
    o += G(person(X(.68), Y(.74), 1.3, expr='neutral', flip=True, **pale(REPO)), [[0, {'o': 0}], [.9, {'o': .7}]])
    o += popin(caps(X(.5), Y(.08) + 24, 'BACK AT WORK?', 56, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'showing'), (X(.5), Y(.1)))
    o += boxpop(sh, X(.5), Y(.78) - 20, '1972', '1972', fill=RED, size=50)
    return S(sh, o, 'push', 1.06)
@b
def _f02(sh):
    st, en, d = span(sh)
    o = night_sky() + f'<path d="M{X(.1)} {Y(.62)} Q{X(.5)} {Y(.3)} {X(.9)} {Y(.62)}" stroke="#F7D35C" stroke-width="5" stroke-dasharray="14 12" fill="none"/>'
    o += caps(X(.14), Y(.68), 'NEW YORK', 30, '#FFFFFF') + caps(X(.86), Y(.68), 'MIAMI', 30, '#FFFFFF')
    o += G(jet(X(.5), Y(.42), .9), [[0, {'tx': -260}], [d, {'tx': 120}, 'l']])
    o += popin(sign(X(.5), Y(.13), 'FLIGHT 401', size=48, fill='#F4F4F2'), wt(sh, 'Flight'), (X(.5), Y(.13)))
    return S(sh, o + caption(sh, 'December 29, 1972.', .2), 'push', 1.04)
@b
def _f03(sh):
    o = cockpit(False)
    o += person(X(.2), Y(.74), 1.0, expr='worried', look=5, **LOFT) + person(X(.8), Y(.74), 1.0, expr='worried', look=-5, flip=True, **STOCK)
    o += person(X(.5), Y(.52), .7, expr='worried', **REPO)
    o += G(f'<circle cx="{X(.5)}" cy="{Y(.62) + 22}" r="48" fill="none" stroke="#F26B5B" stroke-width="6"/>', pop(wt(sh, 'light')), (X(.5), Y(.64)))
    o += popin(caps(X(.5), Y(.2), 'GEAR LIGHT?', 48, '#FFFFFF', stroke=INK, sw=5), wt(sh, 'landing'), (X(.5), Y(.2)))
    return S(sh, o, cam=punch(wt(sh, 'focused'), 1.5, .6), o=(X(.5), Y(.64)))
@b
def _f04(sh):
    st, en, d = span(sh)
    t = wt(sh, 'nobody')
    o = fill_bg('#1E2433') + altimeter(X(.5), Y(.4), 190, [[0, {'r': 0}], [t, {'r': -30}, 'l'], [d, {'r': -200}, 'i']])
    o += popin(stamp(X(.5), Y(.13), 'AUTOPILOT OFF', RED, 46), wt(sh, 'autopilot'), (X(.5), Y(.13)))
    o += popin(caps(X(.5), Y(.7), 'NOBODY NOTICED', 48, '#FFFFFF', stroke=INK, sw=5), t, (X(.5), Y(.7)))
    fx('click', sh, wt(sh, 'knocked'), .5)
    return S(sh, o, 'push', 1.08)
@b
def _f05(sh):
    o = swamp() + wtext(36, Y(.44), 'The Everglades.', 52, 'start', kf=type_cps(.2, 'The Everglades.', 16))
    o += G(stat_card(X(.5), Y(.66), '101 OF 176', 'ABOARD DIED', '#5E6B78', size=60), pop(wt(sh, '101')), (X(.5), Y(.66)))
    fx('thud', sh, wt(sh, '101'), .5)
    return S(sh, o, 'push', 1.04)
@b
def _f06(sh):
    o = stage(X(.3), Y(.6)) + stage(X(.7), Y(.6)).replace(fill_bg('#232326'), '')
    o += G(person(X(.3), Y(.6), 1.3, expr='neutral', **LOFT), fade(wt(sh, 'Captain'), .3)) + G(person(X(.72), Y(.6), 1.3, expr='neutral', **REPO), fade(wt(sh, 'flight'), .3))
    o += label(sh, X(.26), Y(.12), 'Capt. Bob Loft', (X(.3), Y(.3)), wt(sh, 'Captain'))
    o += label(sh, X(.72), Y(.68), 'Don Repo,\nflight engineer', (X(.72), Y(.52)), wt(sh, 'flight'))
    return S(sh, o, 'push', 1.05)
@b
def _f07(sh):
    t = wt(sh, 'oven')
    o = fill_bg('#6E6A66') + f'<rect x="-40" y="{Y(.66)}" width="{W() + 80}" height="{H()}" fill="#4A4642"/>'
    o += f'<rect x="{X(.1)}" y="{Y(.4)}" width="{X(.8)}" height="{Y(.26)}" fill="{WOOD}" stroke="{INK}" stroke-width="{LW2}"/>' + caps(X(.5), Y(.53), 'SPARE PARTS', 44, '#F2EBDD')
    o += popin(caps(X(.5), Y(.14), 'SUPPOSEDLY...', 52, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'supposedly'), (X(.5), Y(.14)))
    o += G(f'<rect x="{X(.3)}" y="{Y(.2)}" width="{X(.4)}" height="{Y(.16)}" rx="8" fill="#C9CCD0" stroke="{INK}" stroke-width="3"/><rect x="{X(.35)}" y="{Y(.23)}" width="{X(.3)}" height="{Y(.08)}" fill="#2B2E35"/>' + caps(X(.5), Y(.34), 'GALLEY OVEN', 24),
           pop(t), (X(.5), Y(.28)))
    fx('pop', sh, t, .6)
    return S(sh, o, 'push', 1.05)
@b
def _f08(sh):
    t = wt(sh, 'face')
    o = galley() + oven_face(X(.31), Y(.29), .5, [[0, {'o': 0}], [t, {'o': 0}], [t + .8, {'o': .8}]])
    o += person(X(.72), Y(.8), 1.3, expr='shocked', look=-6, arms='up', **ATT)
    fx('boom', sh, t, .35)
    return S(sh, o, cam=punch(t, 1.5, .8), o=(X(.31), Y(.27)))
@b
def _f09(sh):
    ln = line(sh)
    hx, hy = X(.5), Y(.5)
    o = fill_bg('#2B2E35') + f'<rect x="{X(.06)}" y="{Y(.26)}" width="{X(.88)}" height="{Y(.5)}" rx="20" fill="#3E4A5A" stroke="{INK}" stroke-width="8"/>'
    o += G(person(hx, feet_for(hy, 2.6), 2.6, expr='neutral', talk=(ln['t0'], ln['t1']), **pale(REPO)), [[0, {'o': .8}]])
    o += say(X(.5), Y(.13), 'Watch out for fire\non this airplane.', 52, to=(hx, hy - 130), kf=appear(ln['t0']))
    o += wtext(X(.5), Y(.8), "(Fuller's 1976 book)", 30)
    return S(sh, o, 'push', 1.06, o=(hx, hy))
@b
def _f10(sh):
    t = wt(sh, 'vanish')
    o = cockpit(True) + G(person(X(.2), Y(.74), 1.0, expr='neutral', **pale(LOFT)), [[0, {'o': .7}], [t, {'o': .7}], [t + .5, {'o': 0}]])
    o += person(X(.62), Y(.8), 1.2, expr='shocked', **CAPT) + person(X(.87), Y(.8), 1.0, expr='surprised', flip=True, **ATT) + person(X(.4), Y(.82), .9, expr='surprised', **ATT2)
    o += popin(stamp(X(.5), Y(.14), 'FLIGHT CANCELLED', RED, 42), wt(sh, 'cancelled'), (X(.5), Y(.14)))
    fx('whoosh', sh, t, .4)
    return S(sh, o, 'push', 1.04)
@b
def _f11(sh):
    bk = (f'<rect x="{X(.22)}" y="{Y(.18)}" width="{X(.56)}" height="{Y(.44)}" rx="8" fill="#2A3550" stroke="{INK}" stroke-width="{LW2}"/>'
          f'<rect x="{X(.22)}" y="{Y(.18)}" width="26" height="{Y(.44)}" fill="#1B2436"/>' + caps(X(.52), Y(.27), 'THE GHOST\nOF FLIGHT 401', 46, '#F4ECC8')
          + g(X(.52), Y(.48), .55, jet(0, 0, 1, False)) + caps(X(.52), Y(.58), 'JOHN G. FULLER', 24, '#C9CCD0'))
    o = fill_bg('#4A3324') + popin(bk, .15, (X(.5), Y(.4))) + boxpop(sh, X(.5), Y(.7), '1976', '1976', fill=RED, size=56)
    fx('paper', sh, .1, .6)
    return S(sh, o, 'push', 1.06)
@b
def _f12(sh):
    return t_desk(sh, dict(BOSS, expr='angry', arms='hips'), office('#9AA6B2'), 'Garbage.', voiced=False, plaque_txt='AIRLINE CEO',
                  props=label(sh, X(.5), Y(.72), 'Frank Borman', (X(.5), Y(.62)), .3))
@b
def _f13(sh):
    ln = line(sh)
    hx, hy = X(.5), Y(.56)
    o = office('#9AA6B2') + person(hx, feet_for(hy, 2.6), 2.6, expr='smug', arms='shrug', talk=(ln['t0'], ln['t1']), **REP)
    o += say(X(.5), Y(.2), wrap(ltext(sh), 24), 44, to=(hx, hy - 125), kf=appear(ln['t0']))
    o += label(sh, X(.5), Y(.76), 'airline official,\nto Robert Serling', (X(.62), Y(.62)), .2)
    return S(sh, o, 'push', 1.05, o=(hx, hy))
@b
def _f14(sh):
    o = cockpit(True) + person(X(.2), Y(.74), 1.0, expr='happy', look=5, **CAPT) + person(X(.8), Y(.74), 1.0, expr='happy', look=-5, flip=True, **dict(STOCK, skin='white'))
    o += G(document(X(.5), Y(.3), 300, 240, 'CHECKLIST', 0), pop(.2), (X(.5), Y(.3)))
    for i in range(3):
        o += G(mark(X(.4), Y(.3) - 30 + i * 40, True, .8) + f'<path d="M{X(.45)} {Y(.3) - 30 + i * 40} H{X(.62)}" stroke="#555" stroke-width="3"/>', pop(.5 + i * .35), (X(.4), Y(.3)))
    o += popin(caps(X(.5), Y(.08) + 14, 'CREWS WORK TOGETHER', 40, '#FFFFFF', stroke=INK, sw=5), wt(sh, 'crews'), (X(.5), Y(.08)))
    return S(sh, o, 'push', 1.05)
@b
def _f16(sh):
    ln = line(sh)
    o = host_wall() + g(X(.24), Y(.4), .3, jet(0, 0, 1)) + host(X(.58), H() * 1.2, 3.4, expr='talk', arms='point_l', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'follow'), (X(.5), Y(.14)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
