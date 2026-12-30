"""Short: The Dyatlov Pass incident (9:16). Non-graphic: no injuries or bodies are shown; the hikers are small figures,
the tent, footprints and documents carry the story. Real people are generic cast with name labels."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
for p in ('../../lib', '../flannan-isles', '../lizzie-borden', '../greenbrier-ghost'): sys.path.insert(0, os.path.join(_D, p))
from flannan_shots import *
B.clear()

PARKA = lambda c: dict(skin='peach', suit=c, tie=None, lapels=False)
DYATLOV = dict(PARKA(('#3E6FA8', '#2F5A8A')), hair='swoop', hair_col='dark', hat='cap', hat_col='#C0392F')   # red cap = his trait
YUDIN = dict(PARKA(('#5C8A4E', '#4A7140')), hair='curly', hair_col='brown', glasses=True)
HIKERS = [PARKA(c) for c in (('#C66B86', '#A85570'), ('#D9772E', '#B95F20'), ('#3E7C7A', '#2F6260'), ('#7C2F35', '#622328'))]
GAUME = dict(skin='white', suit='blue', hair='side', hair_col='dark', beard='dark', tie=None, lapels=False)
PUZRIN = dict(skin='white', suit='grey', hair='bald', hair_col='grey', glasses=True, tie='#2F3D5C')
PROSEC = dict(skin='white', suit='navy', hair='side', hair_col='grey', tie='#C0392F')
SNOW, SNOW_D = '#F4F6F8', '#C9D3DC'


def peaks(night=False, hz=None):
    hz = hz or Y(.62)
    o = fill_bg('#1A2238' if night else '#B7CCDD') + (stars(60) if night else '')
    for x, h, w in ((-.1, .3, .5), (.35, .38, .6), (.8, .28, .5)):
        cx = X(x + .15)
        o += f'<path d="M{cx - X(w) / 2} {hz} L{cx} {hz - Y(h)} L{cx + X(w) / 2} {hz} Z" fill="{"#8E99AD" if night else SNOW}" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>'
        o += f'<path d="M{cx} {hz - Y(h)} L{cx + X(w) / 2} {hz} L{cx + X(w) / 6} {hz} Z" fill="{"#6E7890" if night else SNOW_D}"/>'
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#B8C2D2" if night else SNOW}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
    return o + (overlay_dark(.2) if night else '')


def tent(x, y, s=1, slit=None, night=False):
    c, cd = ('#B8A878', '#9A8B5E') if not night else ('#8E8462', '#706749')
    o = (f'<path d="M-130 0 L0 -110 L130 0 Z" fill="{c}" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>'
         f'<path d="M0 -110 L130 0 L60 0 Z" fill="{cd}"/><path d="M0 -110 V0" stroke="{INK}" stroke-width="2.4"/>'
         f'<path d="M-150 0 H150" stroke="{INK}" stroke-width="3"/>')
    if slit is not None:
        o += G(f'<path d="M-70 -50 L-20 -78 L40 -40" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>', draw(slit, .5))
    return g(x, y, s, o)


def pines(y, n=6, s=1, night=False):
    c = '#2E4A3A' if night else '#3F6B4A'
    return ''.join(g(X(.1) + i * X(.8) / max(1, n - 1), y, s, f'<path d="M0 -120 L40 -40 H20 L50 0 H-50 L-20 -40 H-40 Z" fill="{c}" stroke="{INK}" stroke-width="3"/><path d="M0 0 V14" stroke="{INK}" stroke-width="6"/>') for i in range(n))


@b
def _d01(sh):
    o = peaks(True) + tent(X(.5), Y(.66), 1.6, slit=wt(sh, 'cut'), night=True)
    o += boxpop(sh, X(.3), Y(.13), '9 HIKERS', 'Nine', fill='#5E6B78', size=46) + boxpop(sh, X(.7), Y(.13), 'MINUS 30', '30', fill='#3E6FA8', size=46)
    o += popin(caps(X(.5), Y(.25), 'WHY?', 80, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'nobody'), (X(.5), Y(.25)))
    return S(sh, o, 'push', 1.06)
@b
def _d02(sh): return S(sh, peaks() + pines(Y(.72), 5, .8) + caption(sh, 'Northern Urals, 1959.', .2), 'pull')
@b
def _d03(sh):
    o = stage(X(.5), Y(.66)) + G(person(X(.5), Y(.66), 1.9, expr='determined', arms='hold', **DYATLOV), fade(0, .35))
    o += G(f'<path d="M{X(.24)} {Y(.665)} L{X(.76)} {Y(.645)}" stroke="#C0392F" stroke-width="10" stroke-linecap="round"/>', fade(0, .35))
    o += popin(sign(X(.5), Y(.12), 'URAL POLYTECHNIC\nINSTITUTE', size=30, fill='#F2EBD0'), wt(sh, 'Ural'), (X(.5), Y(.12)))
    o += label(sh, X(.3), Y(.24), 'Igor Dyatlov,\nleader', (X(.42), Y(.3)), wt(sh, 'Igor')) + boxpop(sh, X(.76), Y(.3), 'AGE 23', '23', fill=RED, size=44)
    fx('boom', sh, 0, .4)
    return S(sh, o, 'push', 1.05)
@b
def _d04(sh):
    d = span(sh)[2]
    o = peaks() + ''.join(person(X(.62) + i * 60, Y(.7), .6, expr='happy', **k) for i, k in enumerate(HIKERS[:3]))
    o += G(person(X(.3), Y(.74), .8, expr='sad', flip=True, walk=(0, d), **YUDIN), [[0, {'tx': 0}], [d, {'tx': -120}, 'l']])
    o += label(sh, X(.34), Y(.14), 'Yuri Yudin', (X(.3), Y(.5)), .3)
    o += popin(caps(X(.5), Y(.26), 'TURNED BACK', 46, INK), wt(sh, 'turned'), (X(.5), Y(.26)))
    return S(sh, o, 'push', 1.05)
@b
def _d05(sh):
    o = peaks(hz=Y(.5)) + f'<path d="M-200 {Y(.8)} L{W() + 200} {Y(.5)} V{H()} H-200 Z" fill="{SNOW_D}" stroke="{INK}" stroke-width="{LW2}"/>' + tent(X(.5), Y(.68), 1.1)
    o += calendar_card(sh, 'FEB 1, 1959', wt(sh, 'February'), X(.5), Y(.13))
    o += popin(post_sign(X(.78), Y(.6), 'DEAD\nMOUNTAIN', 26), wt(sh, 'Dead'), (X(.78), Y(.5)))
    o += boxpop(sh, X(.26), Y(.27), '9 CAMPED', 'nine', fill='#5E6B78', size=40)
    return S(sh, o, 'push', 1.05)
@b
def _d06(sh):
    o = fill_bg('#1A2238') + stars(40) + f'<rect x="-200" y="{Y(.72)}" width="{W() + 400}" height="{H()}" fill="#B8C2D2"/>' + tent(X(.5), Y(.72), 2.4, slit=wt(sh, 'cut'), night=True)
    o += popin(caps(X(.5), Y(.18), 'CUT FROM THE INSIDE', 46, '#FFFFFF'), wt(sh, 'inside'), (X(.5), Y(.18)))
    fx('whoosh', sh, wt(sh, 'cut'), .5)
    return S(sh, o, cam=punch(wt(sh, 'cut'), 1.3, .5), o=(X(.47), Y(.6)))
@b
def _d07(sh):
    o = peaks(True, Y(.4)) + f'<path d="M-200 {Y(.4)} L{W() + 200} {Y(.75)} V{H()} H-200 Z" fill="#B8C2D2" stroke="{INK}" stroke-width="{LW2}"/>'
    o += tent(X(.12), Y(.44), .6, night=True) + g(0, 0, 1, pines(Y(.74), 3, .7, True).replace('', ''))
    for i in range(9):
        x, y = X(.2) + i * X(.07), Y(.47) + i * Y(.028)
        o += G(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="5" fill="#4A5568"/>', pop(.2 + i * .15, .15), (x, y))
    o += boxpop(sh, X(.5), Y(.14), 'A MILE OR SO', 'mile', fill='#5E6B78', size=44)
    o += popin(caps(X(.5), Y(.25), 'SOME IN JUST SOCKS', 44, '#FFFFFF'), wt(sh, 'socks'), (X(.5), Y(.25)))
    return S(sh, o, 'pan')
@b
def _d08(sh):
    o = peaks() + tent(X(.5), Y(.7), 1.1).replace('M-70', 'M-70') + ''.join(person(X(.18) + i * X(.64), Y(.76), .75, expr='sad', flip=i == 1, **dict(SAILOR, suit='grey')) for i in range(2))
    o += calendar_card(sh, 'FEB 26, 1959', wt(sh, 'February'), X(.5), Y(.13))
    o += popin(caps(X(.5), Y(.26), 'NONE OF THE 9 SURVIVED', 42, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'None'), (X(.5), Y(.26)))
    return S(sh, o, 'push', 1.04)
@b
def _d09(sh):
    o = fill_bg('#4A3324') + document(X(.5), Y(.42), 520, 640, 'CASE FILE, 1959', 12, rot=-2)
    o += slam_stamp(sh, X(.5), Y(.5), 'A COMPELLING\nNATURAL FORCE', wt(sh, 'compelling'), size=40, w=440)
    return S(sh, o, 'push', 1.06)
@b
def _d10(sh):
    yeti = lambda x, y: person(x, y + 120, .55, skin=('#E8E8E8', '#C8C8C8'), suit=('#E8E8E8', '#C8C8C8'), hair='spiky', hair_col='#E8E8E8', expr='angry', arms='up', tie=None, lapels=False)
    mil = lambda x, y: person(x, y + 120, .55, skin='white', suit='olive', hair='none', hat='cap', hat_col='#4A4F31', expr='smug', tie=None, lapels=False)
    ali = lambda x, y: person(x, y + 120, .55, skin=('#8FD08A', '#6FB06A'), suit='grey', hair='none', expr='surprised', tie=None, lapels=False)
    o = fill_bg('#000')
    for i, (w_, lab, pf, bg) in enumerate(zip(('yeti', 'Military', 'Aliens'), ('A YETI', 'MILITARY TESTS', 'ALIENS'), (yeti, mil, ali), ('#5E7A9A', '#5E6440', '#3A2A5E'))):
        x0, y0, pw, ph = 0, Y(.1) + i * Y(.207), W(), Y(.2)
        t = wt(sh, w_) - .1
        inner = pf(X(.3), y0 + ph * .45) + caps(X(.68), y0 + ph * .5, lab, 44, '#FFFFFF')
        o += G(panel(x0, y0, pw, ph, inner, bg), slide(t, 60, 0)); fx('whoosh', sh, t, .3)
    return S(sh, o)
@b
def _d11(sh):
    o = office('#9AA6B2') + person(X(.5), FY - 40, P, expr='determined', arms='hold', **PROSEC) + desk(X(.5), Y(.6), 640, 300) + document(X(.5), Y(.58), 240, 70, '', 1, rot=-3)
    o += boxpop(sh, X(.3), Y(.13), '2020', '2020', fill='#5E6B78', size=48)
    o += slam_stamp(sh, X(.5), Y(.25), 'AVALANCHE', wt(sh, 'avalanche'), size=56)
    o += popin(caps(X(.5), Y(.36), 'RUSSIAN PROSECUTORS', 40, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'Russian'), (X(.5), Y(.36)))
    return S(sh, o, 'push', 1.05)
@b
def _d12(sh):
    o = info_bg() + person(X(.28), FY, P * .9, expr='happy', arms='present', **GAUME) + person(X(.72), FY, P * .9, expr='determined', arms='point_l', **PUZRIN)
    o += label(sh, X(.26), Y(.3), 'Johan\nGaume', (X(.28), Y(.44)), wt(sh, 'Johan')) + label(sh, X(.74), Y(.3), 'Alexander\nPuzrin', (X(.72), Y(.44)), wt(sh, 'Alexander'))
    o += boxpop(sh, X(.5), Y(.13), '2021', '2021', fill=GREEN, size=52)
    return S(sh, o, 'push', 1.05)
@b
def _d13(sh):
    d = span(sh)[2]
    t1, t2 = wt(sh, 'cut'), wt(sh, 'slab')
    x0, y0, x1, y1 = -20, Y(.3), W() + 20, Y(.68)
    o = info_bg() + f'<path d="M{x0} {y0} L{X(.55)} {Y(.52)} L{X(.7)} {Y(.52)} L{x1} {y1} V{H()} H{x0} Z" fill="{SNOW}" stroke="{INK}" stroke-width="{LW2}"/>'
    o += tent(X(.62), Y(.52), .55)
    o += popin(caps(X(.66), Y(.6), 'THE CUT', 36, INK), t1, (X(.66), Y(.6)))
    slab = f'<path d="M{X(.05)} {Y(.31)} L{X(.45)} {Y(.46)} L{X(.45)} {Y(.43)} L{X(.08)} {Y(.29)} Z" fill="#E3EAF0" stroke="{INK}" stroke-width="3"/>'
    o += G(slab, [[0, {'tx': 0, 'ty': 0}], [t2, {'tx': 0, 'ty': 0}], [min(d, t2 + 1.2), {'tx': X(.1), 'ty': Y(.038)}, 'i']])
    o += popin(caps(X(.3), Y(.2), 'HOURS LATER: A SLAB SLIPS', 36, INK), t2 - .4, (X(.3), Y(.2)))
    fx('whoosh', sh, t2, .5)
    return S(sh, o, 'push', 1.04)
@b
def _d14(sh): return close(sh, dict(PUZRIN, expr='talk'), info_bg(), side=1)
@b
def _d15(sh): return close(sh, dict(GAUME, expr='talk'), info_bg(), side=1)
@b
def _d16(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='point_r', talk=(ln['t0'], ln['t1']))
    o += popin(post_sign(X(.26), Y(.34), 'DYATLOV\nPASS', 26), wt(sh, 'pass'), (X(.26), Y(.25)))
    o += popin(sign(X(.55), Y(.14), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.55), Y(.14)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
