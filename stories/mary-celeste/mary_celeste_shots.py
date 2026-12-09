"""The Mary Celeste (Short). Cast + locations for this story, then one builder per shot."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from shotlib import *

# ---------------- cast
def captain_cap(col='#1F2A3C'):
    cy = HEAD_C
    return (f'<path d="M-40 {cy - 26} C-40 {cy - 66} 40 {cy - 66} 40 {cy - 26} Z" fill="{col}" stroke="{INK}" stroke-width="{LW}"/>'
            f'<path d="M-46 {cy - 26} H46 L56 {cy - 14} H-30 Z" fill="#161616"/><circle cx="0" cy="{cy - 42}" r="7" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>')
def sailor_cap(col='#F4F1EA'):
    cy = HEAD_C
    return f'<path d="M-36 {cy - 30} C-36 {cy - 60} 36 {cy - 60} 36 {cy - 30} Z" fill="{col}" stroke="{INK}" stroke-width="{LW}"/><rect x="-40" y="{cy - 34}" width="80" height="10" fill="#2F3D5C" stroke="{INK}" stroke-width="2"/>'
BRIGGS = dict(skin='peach', suit='navy', hair='side', hair_col='dark', beard='dark', tie=None, shirt='#F4F1EA', extras=captain_cap())
SARAH = dict(skin='peach', suit='maroon', hair='bun', hair_col='brown', tie=None, lapels=False)
GIRL = dict(skin='peach', suit='pink', hair='bun', hair_col='brown', tie=None, lapels=False)
DEVEAU = dict(skin='white', suit='blue', hair='none', tie=None, lapels=False, extras=sailor_cap())
SAILOR2 = dict(skin='white', suit='teal', hair='none', tie=None, lapels=False, moustache='brown', extras=sailor_cap('#C9D6DF'))
FLOOD = dict(skin='white', suit='black', hair='curly', hair_col='white', tie=None, glasses=True)      # wig-white curls = costume cue
DOYLE = dict(skin='white', suit='brown', hair='side', hair_col='brown', moustache='brown', tie='#2F3D5C')

# ---------------- locations
SEA, SEA_D, SKY = '#3E6F98', '#2E5678', '#AFC9DA'
def ship(x, y, s=1, name='MARY CELESTE', boat=True, sails=True, tattered=False):
    """A two-masted brigantine side view; (x, y) = waterline centre."""
    o = [f'<path d="M-230 -70 L230 -70 L190 20 L-200 20 Z" fill="#4E3121" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>',
         f'<path d="M-226 -60 H224" stroke="#E8E2D4" stroke-width="8"/>', f'<path d="M-226 -60 H224" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M230 -70 L320 -110" stroke="{INK}" stroke-width="6"/>']
    if name: o.append(caps(0, -22, name, 26, '#F2EEE4'))
    for mx in (-90, 90):
        o.append(f'<path d="M{mx} -70 V-420" stroke="#3A2618" stroke-width="10"/>')
        if sails:
            for k, (w_, y0) in enumerate(((150, -400), (170, -310), (190, -220))):
                rip = (f' L{mx + 10} {y0 + 70} L{mx - 6} {y0 + 50}' if tattered and k == 1 else '')
                o.append(f'<path d="M{mx - w_ / 2} {y0} H{mx + w_ / 2} Q{mx + w_ / 2 + 12} {y0 + 40} {mx + w_ / 2 - 4} {y0 + 80} H{mx - w_ / 2 + 4}{rip} Q{mx - w_ / 2 - 8} {y0 + 40} {mx - w_ / 2} {y0} Z" fill="#F4EFE2" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<path d="M-90 -420 L-300 -80 M90 -420 L310 -108" stroke="{INK}" stroke-width="2"/>')
    if boat: o.append(f'<path d="M-40 -90 H60 L50 -72 H-30 Z" fill="#8A6440" stroke="{INK}" stroke-width="3"/>')
    return g(x, y, s, ''.join(o))
def waves(y, col=SEA_D, n=12):
    return ''.join(f'<path d="M{x} {y + (i % 3) * 26} q24 -14 48 0" stroke="#FFFFFF" stroke-width="3" fill="none" opacity=".55"/>' for i, x in enumerate(range(-40, int(W()) + 60, 70)))
def seascape(sky_c=SKY, sea_c=SEA, hz=None):
    hz = hz or Y(.55)
    return fill_bg(sky_c) + cloud(X(.2), Y(.12), .9) + cloud(X(.78), Y(.2), .7) + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{sea_c}"/>' + f'<path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>' + waves(hz + 40) + waves(hz + 200)
def deck(night=False):
    hz = Y(.62)
    o = fill_bg('#7C93A6' if not night else '#2B3A55') + f'<rect x="-200" y="{hz - 30}" width="{W() + 400}" height="30" fill="{SEA}"/>'
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#A2774E"/>' + ''.join(f'<path d="M-200 {hz + k * 40} H{W() + 200}" stroke="#7E5A38" stroke-width="3"/>' for k in range(1, 18))
    o += f'<rect x="-200" y="{hz - 60}" width="{W() + 400}" height="24" fill="#6B452E" stroke="{INK}" stroke-width="3"/>' + ''.join(f'<rect x="{x}" y="{hz - 40}" width="12" height="40" fill="#6B452E" stroke="{INK}" stroke-width="2"/>' for x in range(-20, int(W()) + 40, 60))
    o += f'<path d="M{X(.8)} -200 V{hz + 20}" stroke="#3A2618" stroke-width="22"/>'
    return o
def barrel(x, y, s=1):
    return g(x, y, s, f'<path d="M-30 0 Q-40 -40 -30 -80 H30 Q40 -40 30 0 Z" fill="#9C6A3A" stroke="{INK}" stroke-width="3"/><path d="M-36 -22 H36 M-36 -58 H36" stroke="#4A4A4A" stroke-width="5"/>')
def wheel(x, y, s=1):
    sp = ''.join(f'<path d="M0 0 L{70 * math.cos(a):.0f} {70 * math.sin(a):.0f}" stroke="#6B452E" stroke-width="8" stroke-linecap="round"/>' for a in [i * math.pi / 4 for i in range(8)])
    return g(x, y, s, sp + f'<circle r="50" fill="none" stroke="#6B452E" stroke-width="12"/><circle r="50" fill="none" stroke="{INK}" stroke-width="2"/><circle r="12" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>')
import math

# ---------------- shots
@b
def _m01(sh):
    st, en, d = span(sh)
    return S(sh, seascape('#6E86A8', '#2E5678') + G(ship(X(.5), Y(.6), .95), bob(0, d, 6, 1.6)) + G(sign(X(.5), Y(.14), '10 ABOARD', size=56, fill='#F2EEE4'), pop(.3), (X(.5), Y(.14))), 'pull')
@b
def _m02(sh):
    st, en, d = span(sh)
    w = G(wheel(X(.45), Y(.5), 1.8), [[0, {'r': 0}], [d, {'r': 70}, 'io']], (X(.45), Y(.5)))
    t = wt(sh, 'never'); fx('whoosh', sh, t, .3)
    return S(sh, deck() + f'<rect x="{X(.45) - 10}" y="{Y(.5)}" width="20" height="{Y(.14)}" fill="#6B452E" stroke="{INK}" stroke-width="3"/>' + w
             + G(sign(X(.5), Y(.2), '0 FOUND', size=56, fill=RED, col='#FFFFFF'), pop(t), (X(.5), Y(.2))), 'push', 1.08)
@b
def _m03(sh):
    hz = Y(.6)
    o = fill_bg('#C9D6DF') + skyline(hz - 20, '#9FB3C2', 9) + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{SEA}"/>' + waves(hz + 50)
    o += ''.join(f'<rect x="{x}" y="{hz - 10}" width="16" height="140" fill="#6B452E" stroke="{INK}" stroke-width="2"/>' for x in (40, 110, 180))
    o += f'<rect x="-20" y="{hz - 20}" width="240" height="24" fill="#8A6440" stroke="{INK}" stroke-width="3"/>'
    o += ship(X(.62), hz + 60, .7)
    return t_place(sh, o, 'New York, 1872.')
@b
def _m04(sh):
    st, en, d = span(sh)
    sp = G(ship(X(.5), Y(.62), .9), [[0, {'tx': -X(.25)}], [d, {'tx': X(.15)}, 'l']])
    return S(sh, seascape() + sp + G(post_sign(X(.82), Y(.5), 'GENOA →', 30), pop(wt(sh, 'Genoa')), (X(.82), Y(.4))), 'none')
@b
def _m05(sh):
    o = fill_bg('#3A2A1E') + ''.join(barrel(X(.14) + c * 104, Y(.72) - r * 84, 1.2) for r in range(4) for c in range(6) if c + r < 8)
    t = wt(sh, '1,700'); fx('ding', sh, t)
    o += G(stat_card(X(.5), Y(.24), '1,700', 'BARRELS OF ALCOHOL', RED, size=84), pop(t), (X(.5), Y(.24)))
    return S(sh, o, 'push', 1.05)
@b
def _m06(sh):
    st, en, d = span(sh)
    o = deck() + person(X(.24), Y(.8), 1.5, expr='determined', **BRIGGS) + person(X(.58), Y(.8), 1.45, expr='happy', **SARAH) + person(X(.84), Y(.8), .85, expr='grin', **GIRL)
    t0, t1 = wt(sh, 'two-year-old'), wt(sh, 'seven')
    o += G(price_box(X(.84), Y(.36), 'AGE 2', fill='#5E6B78', size=40), pop(t0), (X(.84), Y(.36)))
    o += G(price_box(X(.5), Y(.25), '+ 7 CREW', fill=RED, size=52), pop(t1), (X(.5), Y(.25))); fx('pop', sh, t1)
    o += label(sh, X(.4), Y(.13), 'Capt. Benjamin Briggs', (X(.24), Y(.8) - 290 * 1.5), .3)
    return S(sh, o, 'push', 1.04)
@b
def _m07(sh):
    st, en, d = span(sh)
    o = seascape() + ship(X(.86), Y(.56), .22, name='', sails=True, tattered=True) + person(X(.32), FY + 60, 1.6, expr='surprised', arms='point_r', **DEVEAU) + G(sign(X(.6), Y(.3), 'DEI GRATIA', size=40, fill='#F2EEE4'), pop(wt(sh, 'Dei')), (X(.6), Y(.3)))
    o += caption(sh, 'Dec. 4, 1872.', 1.0)
    return S(sh, o, 'push', 1.06)
@b
def _m08(sh):
    st, en, d = span(sh)
    boat = G(g(X(.3), Y(.72), 1.2, f'<path d="M-110 -20 H110 L80 30 H-80 Z" fill="#8A6440" stroke="{INK}" stroke-width="4"/>' + person(-40, -10, .6, expr='worried', **DEVEAU) + person(40, -10, .6, expr='worried', flip=True, **SAILOR2)), [[0, {'tx': -80}], [d, {'tx': 40}, 'o']])
    return S(sh, seascape() + ship(X(.62), Y(.62), .8, tattered=True, boat=False) + boat + gbub(sh, X(.4), Y(.22), 'Ahoy?', (X(.3), Y(.52)), .5, 56))
@b
def _m10(sh):
    t = wt(sh, 'gone')
    o = deck() + f'<rect x="{X(.2)}" y="{Y(.66)}" width="{X(.6)}" height="{Y(.1)}" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="18 12"/>'
    o += f'<path d="M{X(.25)} {Y(.66)} V{Y(.44)} M{X(.75)} {Y(.66)} V{Y(.44)}" stroke="{INK}" stroke-width="10"/>' + f'<path d="M{X(.25)} {Y(.44)} L{X(.32)} {Y(.4)} M{X(.75)} {Y(.44)} L{X(.68)} {Y(.4)}" stroke="{INK}" stroke-width="6"/>'
    o += G(price_box(X(.5), Y(.3), 'LIFEBOAT: GONE', fill=RED, size=52), pop(t), (X(.5), Y(.3)))
    fx('pop', sh, t)
    return S(sh, o, 'push', 1.08)
@b
def _m11(sh):
    t = wt(sh, 'six'); fx('ding', sh, t)
    hz = Y(.66)
    o = room('#C9A97A', '#6B452E', hz) + window(X(.08), Y(.16), 160, 140, '#9FC3DA')
    o += f'<rect x="{X(.5)}" y="{hz - 120}" width="300" height="120" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>'
    o += g(X(.62), hz - 120, 1, f'<rect x="-50" y="-60" width="100" height="60" rx="8" fill="#5A3A24" stroke="{INK}" stroke-width="3"/>') + g(X(.86), hz - 120, 1, f'<path d="M-30 0 L-24 -70 H24 L30 0 Z" fill="#E8E2D4" stroke="{INK}" stroke-width="3"/>')
    o += barrel(X(.16), hz + 140, 1.3) + barrel(X(.34), hz + 150, 1.3)
    o += G(stat_card(X(.5), Y(.3), '6 MONTHS', 'OF FOOD AND WATER', GREEN, size=76), pop(t), (X(.5), Y(.3)))
    return S(sh, o, 'pan')
@b
def _m12(sh):
    t = wt(sh, 'November')
    slate = (f'<rect x="{X(.5) - 260}" y="{Y(.22)}" width="520" height="{Y(.46)}" rx="10" fill="#6B452E" stroke="{INK}" stroke-width="5"/>'
             f'<rect x="{X(.5) - 232}" y="{Y(.22) + 28}" width="464" height="{Y(.46) - 56}" fill="#2E3A3A" stroke="{INK}" stroke-width="3"/>')
    o = fill_bg('#3A2A1E') + slate + text(X(.5), Y(.3), 'LOG', 46, CAPS, '#E9EEF0')
    o += G(text(X(.5), Y(.46), 'Nov. 25, 1872', 70, SCRIPT, '#F2F2F2'), type_cps(t, 'Nov. 25, 1872', 24)) + G(text(X(.5), Y(.58), '...', 70, SCRIPT, '#F2F2F2'), pop(t + 1.2))
    return S(sh, o, cam=punch(t, 1.3, .6), o=(X(.5), Y(.46)))
@b
def _m13(sh):
    rock = f'<path d="M{X(.05)} {Y(.4)} L{X(.3)} {Y(.12)} L{X(.45)} {Y(.18)} L{X(.62)} {Y(.4)} Z" fill="#9A8F7A" stroke="{INK}" stroke-width="3"/>'
    o = fill_bg('#E6D3A8') + window(X(.1), Y(.08), 460, 280, '#A9D3EA').replace('</g>', rock + '</g>', 1)
    o += t_desk_inline()
    return t_desk(sh, dict(FLOOD, expr='angry', arms='point_r'), fill_bg('#E6D3A8') + window(X(.1), Y(.06), 520, 260, '#A9D3EA'), plaque_txt='GIBRALTAR',
                  props=label(sh, X(.5), Y(.12), 'the attorney general', (X(.5), Y(.25)), .3))
def t_desk_inline(): return ''
@b
def _m14(sh):
    o = info_bg() + person(X(.5), Y(.7), 1.6, expr='worried', arms='shrug', **FLOOD)
    for i, (x, y) in enumerate(((.2, .25), (.8, .3), (.5, .14))):
        o += popin(text(X(x), Y(y), '?', 120, CAPS, '#FFFFFF', stroke=INK, sw=6), .2 + i * .25, (X(x), Y(y)))
    return S(sh, o, 'push', 1.06)
@b
def _m15(sh):
    t = wt(sh, 'wrong'); fx('thud', sh, t, .5)
    doc = document(X(.5), Y(.3), 520, 300, '', 0) + caps(X(.5), Y(.26), 'MARIE CELESTE', 56) + G(f'<path d="M{X(.5) - 210} {Y(.26)} H{X(.5) + 210}" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>', draw(t, .3)) + G(caps(X(.5), Y(.36), 'MARY', 52, RED), pop(t + .3), (X(.5), Y(.36)))
    return S(sh, fill_bg('#C9B89A') + doc + person(X(.36), Y(.86), 2.0, expr='smug', arms='hold', **DOYLE) + label(sh, X(.76), Y(.64), 'Arthur Conan\nDoyle', (X(.52), Y(.53)), .5) + G(price_box(X(.8), Y(.47), '1884', fill='#5E6B78', size=40), pop(wt(sh, '1884')), (X(.8), Y(.47))))
@b
def _m16(sh):
    st, en, d = span(sh)
    t2 = wt(sh, 'clogged')
    fumes = ''.join(G(f'<path d="{blob(X(x), Y(.4), 60, 40, seed=i + 2)}" fill="#C9E39A" opacity=".75" stroke="{INK}" stroke-width="2"/>', [[0, {'o': 0, 'ty': 40}], [.3 + i * .2, {'o': 0, 'ty': 40}], [1.0 + i * .2, {'o': 1, 'ty': 0}]]) for i, x in enumerate((.25, .5, .75)))
    pump = G(g(X(.5), Y(.66), 1.4, f'<rect x="-30" y="-150" width="60" height="150" fill="#7A7F86" stroke="{INK}" stroke-width="4"/><path d="M0 -150 L80 -190" stroke="{INK}" stroke-width="10"/>') + price_box(X(.5), Y(.3), 'CLOGGED PUMP?', fill=RED, size=50), fade(t2, .2))
    hide = G(fill_bg('#3A2A1E') + ''.join(barrel(X(.2) + c * 110, Y(.68), 1.3) for c in range(5)) + fumes + price_box(X(.5), Y(.24), 'ALCOHOL FUMES?', fill='#5E6B78', size=50), [[t2 - .001, {'o': 1}], [t2, {'o': 0}, 'h']])
    return S(sh, fill_bg('#2E5678') + waves(Y(.8)) + waves(Y(.9)) + pump + hide, 'push', 1.05)
@b
def _m17(sh):
    st, en, d = span(sh)
    o = seascape('#E9A47E', '#4A5F84') + G(ship(X(.5), Y(.6), .9, sails=True, tattered=True), [[0, {'tx': 0}], [d, {'tx': X(.12)}, 'l']]) + g(X(.12), Y(.6), .35, f'<path d="M-110 -20 H110 L80 30 H-80 Z" fill="#8A6440" stroke="{INK}" stroke-width="5"/>')
    return S(sh, o, 'pull', o=(X(.5), Y(.5)))
@b
def _m18(sh):
    ln = line(sh)
    return S(sh, host_wall() + host(X(.5), H() * 1.05, 2.6, expr='grin', arms='up', talk=(ln['t0'], ln['t1'])) + popin(sign(X(.5), Y(.14), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), .3, (X(.5), Y(.14))))
