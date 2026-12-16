"""Short: Eastern State Penitentiary, Philadelphia (legend). Ghost claims framed as what a locksmith, visitors and legend say.
Real people (Dickens, Capone) are generic cast with name labels. Capone's bubble is an invented beat marked basically:."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost')); sys.path.insert(0, os.path.join(_D, '..', 'west-virginia-penitentiary'))
from wvp_shots import *   # castle(), hall(), flashlight(), GUIDE, TOUR, INMATE + greenbrier helpers (prison, boxpop, stamp, notebook ...)

GUARD = dict(skin='white', suit='navy', hair='none', hat='cap', hat_col='#2F3D5C', tie=None, extras=badge())
HOOD = '<path d="M-48 -186 C-52 -250 52 -250 48 -186 C50 -158 30 -146 0 -146 C-30 -146 -50 -158 -48 -186 Z" fill="#8A7A5A" stroke="#161616" stroke-width="4"/><circle cx="-14" cy="-198" r="5" fill="#161616"/><circle cx="14" cy="-198" r="5" fill="#161616"/>'
HOODED = dict(INMATE, extras=INMATE['extras'] + HOOD)
DICKENS = dict(skin='white', suit='brown', hair='swoop', hair_col='dark', beard='dark', moustache='dark', tie='#7C2F35')
CAPONE = dict(skin='white', suit='navy', hair='side', hair_col='black', hat='fedora', hat_col='#C9C2B2', tie='#C0392F')
LOCKSMITH = dict(skin='white', suit=('#4D6FA3', '#3C5986'), hair='none', hat='cap', hat_col='#C0392F', tie=None, lapels=False)


def lab(sh, x, y, t, to, t0): return G(label(sh, x, y, t, to, t0), appear(max(.01, t0)))
def overlay(sh, svg):
    st, en, d = span(sh)
    return scene(st, en, frame_svg(svg, 'overlay'), bg='transparent', z=2)


def cell(fancy=False, dark=False):
    """One vaulted cell, seen from the door: arched ceiling, round skylight, light beam."""
    o = fill_bg('#8E8A84') + f'<path d="M{X(.08)} {Y(.72)} V{Y(.3)} Q{X(.5)} {Y(.06)} {X(.92)} {Y(.3)} V{Y(.72)} Z" fill="#B9B2A6" stroke="{INK}" stroke-width="4"/>'
    o += f'<rect x="-200" y="{Y(.72)}" width="{W() + 400}" height="{H()}" fill="#77726A"/><path d="M-200 {Y(.72)} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += f'<ellipse cx="{X(.5)}" cy="{Y(.15)}" rx="44" ry="18" fill="#F2F0DA" stroke="{INK}" stroke-width="3"/>'
    o += f'<path d="M{X(.5) - 40} {Y(.15)} L{X(.5) - 170} {Y(.74)} H{X(.5) + 170} L{X(.5) + 40} {Y(.15)} Z" fill="#FFF6C8" opacity=".28"/>'
    if fancy:
        o += f'<ellipse cx="{X(.5)}" cy="{Y(.8)}" rx="300" ry="50" fill="#9C3B32" stroke="{INK}" stroke-width="3"/><ellipse cx="{X(.5)}" cy="{Y(.8)}" rx="230" ry="34" fill="none" stroke="{GOLD}" stroke-width="5"/>'
        o += portrait(X(.12), Y(.3), 150, 120, f'<rect x="{X(.12)}" y="{Y(.3)}" width="150" height="120" fill="#A9C3A0"/>' + blob_hill())
        o += f'<rect x="{X(.66)}" y="{Y(.52)}" width="130" height="110" rx="10" fill="#6B452E" stroke="{INK}" stroke-width="3"/><circle cx="{X(.66) + 40}" cy="{Y(.52) + 55}" r="26" fill="#3A2A22" stroke="{INK}" stroke-width="2"/>'
        o += ''.join(f'<rect x="{X(.66) + 80}" y="{Y(.52) + 22 + k * 22}" width="34" height="10" fill="{GOLD}"/>' for k in range(3))
    if dark: o += overlay_dark(.35)
    return o


def blob_hill(): return f'<path d="M{X(.12)} {Y(.3) + 120} Q{X(.12) + 70} {Y(.3) + 50} {X(.12) + 150} {Y(.3) + 100} V{Y(.3) + 120} Z" fill="#6F9A5A"/>'


def wheel(cx, cy, r=250, t0=None):
    """Top-down plan: central hub + 7 radiating cellblocks."""
    o = f'<rect x="{cx - r - 40}" y="{cy - r - 40}" width="{2 * r + 80}" height="{2 * r + 80}" fill="#C9C2B2" stroke="{INK}" stroke-width="5"/>'
    for i in range(7):
        a = math.radians(-90 + i * 360 / 7)
        x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a)
        blk = f'<path d="M{cx} {cy} L{x2:.0f} {y2:.0f}" stroke="#161616" stroke-width="44" stroke-linecap="square"/><path d="M{cx} {cy} L{x2:.0f} {y2:.0f}" stroke="#8C857C" stroke-width="36" stroke-linecap="square"/>'
        o += G(blk, wipe(t0 + i * .12, .25)) if t0 is not None else blk
    return o + f'<circle cx="{cx}" cy="{cy}" r="44" fill="#6E6A66" stroke="{INK}" stroke-width="4"/>'


def face_ghost(x, y, s=1):
    return g(x, y, s, '<ellipse cx="0" cy="0" rx="34" ry="44" fill="#DDEEF6" opacity=".55" stroke="#BFE6FF" stroke-width="3"/>'
                      '<ellipse cx="-12" cy="-8" rx="6" ry="9" fill="#2A3550" opacity=".7"/><ellipse cx="12" cy="-8" rx="6" ry="9" fill="#2A3550" opacity=".7"/><ellipse cx="0" cy="20" rx="8" ry="11" fill="#2A3550" opacity=".6"/>')


def shadow_man(x, y, s=1):
    return g(x, y, s, '<circle cx="0" cy="-196" r="44" fill="#0A0A10" opacity=".75"/><path d="M-44 -150 Q0 -160 44 -150 L40 -40 L30 0 H-30 L-40 -40 Z" fill="#0A0A10" opacity=".75"/>')


@b
def _e01(sh):
    o = castle(True)
    o += G(f'<rect x="{X(.2) - 14}" y="{Y(.7) - 380}" width="28" height="56" fill="#BFE6FF" opacity=".85"/>', fade(.6, .6))
    o += boxpop(sh, X(.5), Y(.14), 'TOTAL SILENCE', 'silence', fill='#3E4A6A', size=50)
    o += boxpop(sh, X(.5), Y(.26), 'NEVER QUIET?', 'quiet', fill=RED, size=50)
    fx('boom', sh, wt(sh, 'quiet'), .35)
    return S(sh, o, 'push', 1.08)


@b
def _e02(sh): return t_place(sh, prison(), 'Philadelphia, 1829.')


@b
def _e03(sh):
    o = info_bg() + wheel(X(.5), Y(.46), 240, wt(sh, 'Seven'))
    o += boxpop(sh, X(.5), Y(.12), 'EASTERN STATE PENITENTIARY', tt=.1, fill='#4A3324', size=30)
    o += boxpop(sh, X(.5), Y(.76), '7 CELLBLOCKS', 'Seven', fill=RED, size=48)
    fx('whoosh', sh, wt(sh, 'Seven'), .3)
    return S(sh, o, 'push', 1.05)


@b
def _e04(sh):
    bible = '<g transform="translate(0 -104)"><rect x="-26" y="-18" width="52" height="36" fill="#2B2C30" stroke="#161616" stroke-width="2.4"/><path d="M0 -14 V12 M-8 -4 H8" stroke="#D8A43A" stroke-width="3"/></g>'
    o = cell() + person(X(.5), FYC - 10, P, expr='sad', arms='hold', stance='sit', **dict(INMATE, extras=INMATE['extras'] + bible))
    for i, (t, w) in enumerate((('1 CELL', 'One'), ('1 SKYLIGHT', 'skylight'), ('1 BIBLE', 'Bible'))):
        tt = wt(sh, w) if i else wt(sh, 'cell') - .1
        o += boxpop(sh, X(.5), Y(.24) + i * 76, t, tt=tt, fill='#5E6B78', size=40)
    return S(sh, o, 'push', 1.05)


@b
def _e05(sh):
    st, en, d = span(sh)
    pair = G(person(X(.38), FYC, P, expr='neutral', walk=(0, d), **HOODED) + person(X(.66), FYC, P, expr='determined', walk=(0, d), **GUARD),
             [[0, {'tx': X(.2)}], [d, {'tx': -X(.1)}, 'l']])
    o = hall(False) + pair + boxpop(sh, X(.5), Y(.14), 'HOODED', 'hood', fill=RED, size=50)
    return S(sh, o, 'push', 1.04)


@b
def _e06(sh):
    t = wt(sh, '$780')
    o = info_bg() + g(X(.5), Y(.66), .55, prison_icon()) + G(stat_card(X(.5), Y(.36), '$780,000', 'NEARLY', GREEN, size=76), pop(t), (X(.5), Y(.36)))
    o += boxpop(sh, X(.5), Y(.18), 'ONE OF THE PRICIEST IN AMERICA', 'priciest', fill='#5E6B78', size=28)
    fx('coins', sh, t, .5)
    return S(sh, o, 'push', 1.04)


def prison_icon():
    return (f'<rect x="-300" y="-200" width="600" height="200" fill="#9A938A" stroke="{INK}" stroke-width="5"/>'
            + ''.join(f'<rect x="{x}" y="-230" width="40" height="34" fill="#9A938A" stroke="{INK}" stroke-width="4"/>' for x in range(-300, 280, 70))
            + f'<path d="M-60 0 V-110 Q0 -170 60 -110 V0 Z" fill="#3A3030" stroke="{INK}" stroke-width="5"/>')


@b
def _e07(sh):
    s = P * 1.0; hy = FYC - 196 * s
    o = hall(False) + person(X(.3), FYC, s, expr='worried', arms='hold', look=4, **DICKENS)
    o += lab(sh, X(.3), Y(.34), 'Charles Dickens', (X(.3), hy - 60), .2)
    o += boxpop(sh, X(.72), Y(.14), '1842', '1842', fill='#5E6B78', size=48)
    o += popin(notebook(X(.62), Y(.5), 'worse than any\ntorture of\nthe body', 360, 260, rot=3), wt(sh, 'worse'), (X(.62), Y(.5)))
    fx('paper', sh, wt(sh, 'worse'), .5)
    return S(sh, o, 'push', 1.05)


@b
def _e08(sh):
    o = cell(fancy=True) + person(X(.42), FYC, P, expr='smug', arms='hips', **CAPONE)
    o += lab(sh, X(.72), Y(.3), 'Al Capone', (X(.5), FYC - 196 * P - 40), .2)
    o += boxpop(sh, X(.5), Y(.12), '8 MONTHS', 'eight', fill=RED, size=50)
    o += boxpop(sh, X(.5), Y(.86), 'RUGS / PAINTINGS / RADIO', 'rugs', fill='#5E6B78', size=34)
    return S(sh, o, 'push', 1.05)


@b
def _e09(sh):
    o = hall(True)
    o += ''.join(f'<path d="M{X(x)} {Y(.2)} q20 60 -10 120 q-20 50 10 110" stroke="#4E7A46" stroke-width="10" fill="none"/>' for x in (.66, .78, .9))
    o += ''.join(f'<path d="M{X(x)} {Y(y)} l18 30 l-12 26 l20 34" stroke="#161616" stroke-width="3" fill="none"/>' for x, y in ((.7, .4), (.85, .3)))
    o += slam_stamp(sh, X(.5), Y(.2), 'CLOSED', wt(sh, 'closed'), size=64)
    return S(sh, o, 'pull')


@b
def _e10(sh):
    s = P * 1.0
    o = hall(True) + person(X(.62), FYC, s, expr='shocked', arms='up', **LOCKSMITH)
    for i, (x, y) in enumerate(((.12, .34), (.3, .28), (.2, .5), (.86, .3))):
        o += G(face_ghost(X(x), Y(y), 1.1), fade(wt(sh, 'faces') + i * .2, .4))
    o += G(f'<ellipse cx="{X(.62)}" cy="{FYC - 120 * s}" rx="{90 * s}" ry="{170 * s}" fill="none" stroke="#BFE6FF" stroke-width="6" opacity=".6"/>', fade(wt(sh, 'force'), .3))
    o += popin(sign(X(.5), Y(.13), 'CELLBLOCK 4', size=44, fill='#D8D2C4'), .2, (X(.5), Y(.13)))
    o += lab(sh, X(.3), Y(.6), 'a locksmith', (X(.55), FYC - 196 * s + 30), .5)
    o += caption(sh, 'Early 1990s.', .1)
    fx('boom', sh, wt(sh, 'force'), .35)
    return S(sh, o, 'push', 1.07)


@b
def _e11(sh):
    st, en, d = span(sh)
    o = hall(False) + overlay_dark(.12)
    o += G(shadow_man(X(.3), FYC, P * .9), [[0, {'tx': -X(.3), 'o': 0}], [.3, {'o': 1}], [d, {'tx': X(.5)}, 'l']])
    o += G(shadow_man(X(.7), FYC + 20, P * .8), [[0, {'tx': X(.4), 'o': 0}], [.6, {'o': .8}], [d, {'tx': -X(.4)}, 'l']])
    o += popin(sign(X(.5), Y(.13), 'CELLBLOCK 6', size=40, fill='#D8D2C4'), wt(sh, 'darting') - .3, (X(.5), Y(.13)))
    o += popin(sign(X(.5), Y(.23), 'CELLBLOCK 12', size=40, fill='#D8D2C4'), wt(sh, 'laughter'), (X(.5), Y(.23)))
    o += popin(text(X(.5), Y(.34), 'ha ha ha...', 54, SCRIPT, '#DDEEF6'), wt(sh, 'laughter') + .2, (X(.5), Y(.34)))
    o += caption(sh, 'What visitors say.', .1)
    return S(sh, o, 'push', 1.05)


@b
def _e12(sh):
    s = P; hy = FYC - 196 * s
    o = cell(dark=True) + person(X(.36), FYC, s, expr='worried', arms='shrug', look=5, **CAPONE)
    o += G(shadow_man(X(.76), FYC, P * .9), fade(.2, .6))
    o += gbub(sh, X(.5), Y(.24), 'basically:\nLeave me alone!', tail=(X(.4), hy - 60), t0=wt(sh, 'begged'))
    o += caption(sh, 'Legend.', .1)
    return S(sh, o, 'push', 1.06)


@b
def _e13(sh):
    o = hall(False) + ''.join(person(X(x), FYC + 40, P * .7, expr='neutral', look=-4, **TOUR[i]) for i, x in enumerate((.12, .26, .4)))
    o += person(X(.7), FYC, P, expr='smug', arms='shrug', flip=True, **GUIDE)
    o += boxpop(sh, X(.5), Y(.14), 'NOT CLAIMED HAUNTED', 'museum', fill='#5E6B78', size=40)
    o += boxpop(sh, X(.5), Y(.25), 'MOSTLY SKEPTICS', 'skeptics', fill=RED, size=44)
    return S(sh, o, 'push', 1.04)


@b
def _e15(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='point_r', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=48, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)
