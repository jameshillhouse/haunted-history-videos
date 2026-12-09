"""The Hope Diamond curse (Short). Cast + props for this story, then one builder per shot."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from shotlib import *

def wig_hat(col='#3A2A40'):
    cy = HEAD_C
    return f'<path d="M-58 {cy - 30} Q0 {cy - 70} 58 {cy - 30} Q0 {cy - 44} -58 {cy - 30} Z" fill="{col}" stroke="{INK}" stroke-width="{LW}"/><path d="M-30 {cy - 46} C-30 {cy - 90} 30 {cy - 90} 30 {cy - 46} Z" fill="{col}" stroke="{INK}" stroke-width="{LW}"/>'
def crown():
    cy = HEAD_C
    return f'<path d="M-38 {cy - 34} L-44 {cy - 80} L-20 {cy - 58} L0 {cy - 90} L20 {cy - 58} L44 {cy - 80} L38 {cy - 34} Z" fill="{GOLD}" stroke="{INK}" stroke-width="{LW}" stroke-linejoin="round"/><circle cx="0" cy="{cy - 52}" r="6" fill="#C0392F" stroke="{INK}" stroke-width="2"/>'
def necklace_gem():
    return f'<path d="M-24 -150 Q0 -118 24 -150" fill="none" stroke="#E8E8E8" stroke-width="4"/>' + gem(0, -120, .28)
def postal_cap():
    cy = HEAD_C
    return f'<path d="M-42 {cy - 22} C-44 {cy - 66} 44 {cy - 66} 42 {cy - 22} Z" fill="#3B4F7A" stroke="{INK}" stroke-width="{LW}"/><path d="M-46 {cy - 24} H46 L52 {cy - 12} H-40 Z" fill="#161616"/>'
TAVERNIER = dict(skin='white', suit='brown', hair='long', hair_col='dark', moustache='dark', tie=None, lapels=False, extras=wig_hat())
LOUIS = dict(skin='white', suit='blue', hair='curly', hair_col='brown', tie=None, lapels=False, extras=crown())
HOPE = dict(skin='white', suit='black', hair='side', hair_col='grey', tie='#C0392F', glasses=True)
CARTIER = dict(skin='white', suit='black', hair='side', hair_col='black', moustache='black', tie='#E8E8E8')
EVALYN = dict(skin='peach', suit='maroon', hair='bun', hair_col='black', tie=None, lapels=False)          # lead: colour face, maroon gown
WINSTON = dict(skin='white', suit='grey', hair='bald', hair_col='grey', glasses=True, tie='#2F3D5C')
POSTMAN = dict(skin='white', suit='navy', hair='none', tie=None, extras=postal_cap())

def gem(x, y, s=1, glow=False):
    o = (f'<path d="M-60 -20 L-36 -50 H36 L60 -20 L0 52 Z" fill="#3E6FD0" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
         f'<path d="M-60 -20 H60 M-36 -50 L-20 -20 L0 52 L20 -20 L36 -50 M-20 -20 L0 -50 L20 -20" fill="none" stroke="#9CC0FF" stroke-width="2.5"/>'
         f'<path d="M-30 -42 L-14 -24" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".8"/>')
    if glow: o = burst(0, 0, 120, '#BFD8FF') + o
    return g(x, y, s, o)
def parcel(x, y, s=1, label=True):
    o = (f'<rect x="-120" y="-80" width="240" height="160" rx="6" fill="#C9A06A" stroke="{INK}" stroke-width="5"/>'
         f'<path d="M-120 0 H120 M0 -80 V80" stroke="#8A6440" stroke-width="6"/>')
    if label: o += f'<rect x="10" y="10" width="96" height="56" fill="#FBFAF6" stroke="{INK}" stroke-width="2.5"/>' + caps(58, 30, 'REGISTERED', 13, RED) + caps(58, 50, 'MAIL', 16)
    return g(x, y, s, o)
def palace():
    hz = Y(.7)
    o = fill_bg('#E9D7A8') + ''.join(f'<rect x="{x}" y="{Y(.08)}" width="70" height="{hz - Y(.08)}" fill="#F2E6C4" stroke="{INK}" stroke-width="3"/>' for x in (30, 300, 570))
    o += curtain(X(.18), Y(.06), 150, 420) + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#7C2F35"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    return o
def museum():
    hz = Y(.72)
    o = fill_bg('#D8D2C4') + ''.join(f'<rect x="{X(.1) + i * X(.2)}" y="{Y(.2)}" width="{X(.08)}" height="{hz - Y(.2)}" fill="#EDE6D6" stroke="{INK}" stroke-width="3"/>' for i in range(5))
    o += f'<path d="M{X(.04)} {Y(.2)} L{X(.5)} {Y(.06)} L{X(.96)} {Y(.2)} Z" fill="#EDE6D6" stroke="{INK}" stroke-width="3"/>' + caps(X(.5), Y(.16), 'MUSEUM', 34)
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#BDB4A2"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    return o
def fx_(n, sh, t, gain=.6): fx(n, sh, t, gain)
PB = lambda sh, word, txt, y=.22, col=RED, size=58: (G(price_box(X(.5), Y(y), txt, fill=col, size=size), pop(wt(sh, word)), (X(.5), Y(y))))

@b
def _d01(sh):
    st, en, d = span(sh)
    return S(sh, fill_bg('#1E2A44') + stars(50) + burst(X(.5), Y(.48), 260, '#2E4A7A') + G(parcel(X(.5), Y(.48), 1.8), bob(0, d, 6, .8)) + G(gem(X(.5), Y(.24), 1.3, True), pop(wt(sh, 'cursed'))), 'pull')
@b
def _d02(sh):
    t = wt(sh, '$145'); fx_('ding', sh, t)
    return S(sh, fill_bg('#1E2A44') + parcel(X(.5), Y(.55), 1.8) + G(price_box(X(.5), Y(.25), '$145.29', fill=GREEN, size=84), pop(t), (X(.5), Y(.25))), 'push', 1.08)
@b
def _d03(sh):
    hz = Y(.64)
    o = fill_bg('#F3C27A') + f'<circle cx="{X(.78)}" cy="{Y(.18)}" r="60" fill="#F7E07A" stroke="{INK}" stroke-width="3"/>'
    o += f'<path d="{blob(X(.3), hz, 260, 90, seed=4)}" fill="#C98E52" stroke="{INK}" stroke-width="3"/>' + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#D9A867"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += ''.join(f'<path d="M{x} {hz} L{x + 40} {hz - 140} L{x + 80} {hz}" fill="#B9733F" stroke="{INK}" stroke-width="3"/>' for x in (X(.55), X(.68)))
    return t_place(sh, o, 'India, 1600s.')
@b
def _d04(sh):
    t = wt(sh, 'blue')
    return S(sh, stage(X(.5), Y(.66)) + person(X(.42), Y(.66), 1.8, expr='grin', arms='present', **TAVERNIER) + G(gem(X(.72), Y(.44), .8, True), pop(t), (X(.72), Y(.44)))
             + label(sh, X(.5), Y(.12), 'Jean-Baptiste Tavernier', (X(.4), Y(.22)), .3))
@b
def _d05(sh):
    t = wt(sh, '1668'); fx_('ding', sh, t)
    o = palace() + person(X(.32), Y(.8), 1.4, expr='happy', arms='present', **TAVERNIER) + person(X(.7), Y(.8), 1.55, expr='grin', arms='hold', flip=True, **LOUIS) + gem(X(.62), Y(.5), .5)
    o += G(price_box(X(.5), Y(.2), '1668', fill='#5E6B78', size=60), pop(t), (X(.5), Y(.2))) + G(plaque(X(.7), Y(.86), 'KING LOUIS XIV', size=26), pop(wt(sh, 'King')))
    return S(sh, o)
@b
def _d06(sh):
    st, en, d = span(sh)
    head = (f'<path d="M{X(.5) - 170} {Y(.7)} L{X(.5) - 150} {Y(.2)} Q{X(.5)} {Y(.1)} {X(.5) + 150} {Y(.2)} L{X(.5) + 170} {Y(.7)} Z" fill="#8A8F86" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="{X(.5) - 70}" cy="{Y(.36)}" rx="40" ry="26" fill="#3E6FD0" stroke="{INK}" stroke-width="4"/><ellipse cx="{X(.5) + 70}" cy="{Y(.36)}" rx="40" ry="26" fill="#1A1A1A" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{X(.5) - 60} {Y(.56)} H{X(.5) + 60}" stroke="{INK}" stroke-width="6"/>')
    o = fill_bg('#2B2A3A') + head + G(person(X(.82), Y(.74), .95, expr='shocked', arms='hold', flip=True, **TAVERNIER), slide(.3, dx=120))
    o += G(gbub_safe(X(.5), Y(.16), '"the story goes..."'), pop(.2), (X(.5), Y(.16)))
    return S(sh, o, cam=punch(d * .5, 1.25, .5), o=(X(.5) + 70, Y(.36)))
def gbub_safe(x, y, t): return bubble(x, y, t, size=44, kf=[])
@b
def _d07(sh):
    st, en, d = span(sh)
    t = wt(sh, 'peacefully')
    snow = ''.join(f'<circle cx="{(i * 97) % int(W())}" cy="{(i * 151) % int(H() * .7)}" r="5" fill="#FFFFFF"/>' for i in range(40))
    o = fill_bg('#B9C9D6') + snow + f'<rect x="-200" y="{Y(.7)}" width="{W() + 400}" height="{H()}" fill="#F4F6F8"/>' + person(X(.5), Y(.8), 1.6, expr='happy', **TAVERNIER) + caption(sh, 'Russia.', .2)
    o += G(f'<g transform="rotate(-12 {X(.5)} {Y(.22)})"><rect x="{X(.5) - 220}" y="{Y(.22) - 55}" width="440" height="110" rx="8" fill="none" stroke="{RED}" stroke-width="9"/>' + caps(X(.5), Y(.22), 'CURSE: MYTH', 64, RED) + '</g>', slam(t), (X(.5), Y(.22)))
    fx_('thud', sh, t + .12, .8)
    return S(sh, o)
@b
def _d08(sh):
    st, en, d = span(sh)
    th = lambda x, s: person(x, Y(.8), s, skin='grey', suit='black', hair='none', tie=None, lapels=False, expr='smug', walk=(0, d),
                             extras=f'<rect x="-46" y="{HEAD_C - 14}" width="92" height="22" fill="#161616"/>')
    o = palace() + G(th(X(.3), 1.3) + th(X(.62), 1.2) + gem(X(.64), Y(.5), .45), [[0, {'tx': -60}], [d, {'tx': X(.5)}, 'i']])
    o += G(price_box(X(.5), Y(.2), '1792', fill='#5E6B78', size=60), pop(wt(sh, '1792')), (X(.5), Y(.2)))
    return S(sh, o)
@b
def _d09(sh):
    t = wt(sh, '1839'); t2 = wt(sh, 'Hence')
    book = f'<rect x="{X(.62)}" y="{Y(.48)}" width="150" height="110" fill="#2F4A6B" stroke="{INK}" stroke-width="4"/>' + caps(X(.62) + 75, Y(.48) + 55, 'CATALOG', 22, '#F2EEE4')
    o = office() + person(X(.4), Y(.82), 1.55, expr='smug', arms='present', **HOPE) + book + gem(X(.62) + 75, Y(.44), .4)
    o += G(price_box(X(.22), Y(.24), '1839', fill='#5E6B78', size=56), pop(t), (X(.22), Y(.24))) + label(sh, X(.6), Y(.3), 'Henry Philip Hope', (X(.44), Y(.42)), wt(sh, 'Henry'))
    o += G(sign(X(.5), Y(.1), 'THE HOPE DIAMOND', size=44, fill=GOLD), pop(.2), (X(.5), Y(.16)))
    return S(sh, o)
@b
def _d11(sh):
    t = wt(sh, 'Evalyn')
    o = room('#E2D2B4', WOOD, Y(.78)) + caps(X(.5), Y(.1), 'PARIS, 1910', 48, INK)
    o += person(X(.28), Y(.82), 1.4, expr='grin', arms='present', **CARTIER) + person(X(.72), Y(.82), 1.45, expr='angry', arms='cross', flip=True, **EVALYN)
    o += gem(X(.44), Y(.56), .5) + label(sh, X(.7), Y(.22), 'Evalyn Walsh McLean', (X(.72), Y(.38)), t) + G(plaque(X(.28), Y(.88), 'PIERRE CARTIER', size=24), pop(wt(sh, 'Pierre')))
    o += gbub(sh, X(.56), Y(.4), 'basically: I hate\nthe setting.', (X(.7), Y(.5)), t + .4, 40)
    return S(sh, o)
@b
def _d12(sh):
    t = wt(sh, 'weekend')
    o = info_bg() + calendar(X(.5), Y(.3), 'WEEKEND', w=420) + G(f'<rect x="{X(.5) - 70}" y="{Y(.58)}" width="140" height="40" rx="12" fill="#7C2F35" stroke="{INK}" stroke-width="4"/>' + gem(X(.5), Y(.56), .7, True), pop(.3), (X(.5), Y(.58)))
    o += G(mark(X(.5), Y(.3), True, 3), pop(t), (X(.5), Y(.3)))
    return S(sh, o, 'push', 1.06)
@b
def _d13(sh):
    t = wt(sh, '$180'); fx_('coins', sh, t)
    o = info_bg() + money_pile(X(.5), Y(.66), 240, 3) + G(price_box(X(.5), Y(.24), '$180,000', fill=GREEN, size=80), pop(t), (X(.5), Y(.24)))
    o += G(price_box(X(.5), Y(.38), '1911', fill='#5E6B78', size=48), pop(wt(sh, '1911')), (X(.5), Y(.38)))
    return S(sh, o)
@b
def _d14(sh):
    t = wt(sh, 'sellers')
    o = info_bg() + person(X(.5), Y(.8), 1.7, expr='smug_closed', arms='present', **CARTIER) + G(sign(X(.5), Y(.18), '"CURSED!"', size=60, fill='#2B2A3A', col='#F2EEE4'), pop(wt(sh, 'curse')), (X(.5), Y(.18)))
    o += G(bubble(X(.5), Y(.33), 'Some historians: the\nsellers spread it', size=36, kf=[]), pop(t), (X(.5), Y(.33)))
    return S(sh, o, 'push', 1.05)
@b
def _d15(sh):
    t = wt(sh, 'wore')
    o = fill_bg('#5A3C4A') + burst(X(.5), Y(.42), 300, '#7A4C5E') + person(X(.5), Y(.86), 2.1, expr='grin', arms='hips', extras=necklace_gem(), **{k: v for k, v in EVALYN.items() if k != 'extras'})
    return S(sh, o, 'push', 1.06, o=(X(.5), Y(.5)))
@b
def _d16(sh):
    t = wt(sh, '1958')
    o = street() + person(X(.28), Y(.82), 1.4, expr='happy', arms='present', **WINSTON) + person(X(.72), Y(.82), 1.4, expr='surprised', arms='hold', flip=True, **POSTMAN) + parcel(X(.62), Y(.56), .5)
    o += G(price_box(X(.5), Y(.18), '1958', fill='#5E6B78', size=56), pop(t), (X(.5), Y(.18))) + label(sh, X(.3), Y(.3), 'Harry Winston', (X(.28), Y(.44)), wt(sh, 'Harry'))
    return S(sh, o)
@b
def _d17(sh):
    t = wt(sh, '$145'); fx_('ding', sh, t)
    o = museum() + parcel(X(.5), Y(.62), 1.4) + G(price_box(X(.5), Y(.32), '$145.29', fill=GREEN, size=72), pop(t), (X(.5), Y(.32)))
    o += G(caps(X(.5), Y(.42), 'MOSTLY INSURANCE', 40, INK), pop(wt(sh, 'mostly')), (X(.5), Y(.42)))
    return S(sh, o, 'push', 1.06)
@b
def _d18(sh):
    ln = line(sh)
    return S(sh, host_wall() + host(X(.5), H() * 1.05, 2.6, expr='grin', arms='up', talk=(ln['t0'], ln['t1'])) + popin(sign(X(.5), Y(.14), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), .3, (X(.5), Y(.14))))
