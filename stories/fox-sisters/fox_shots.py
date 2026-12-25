"""Short: The Fox sisters (9:16), Hydesville NY 1848 to New York 1888. Documented. Maggie and Kate are small cartoon kids playing a
prank; nobody is hurt. The murdered peddler is only the spirit's claim: a pale ghost with a pack, no body shown. Leah's ticket bubble is
marked basically:. Newspaper props carry no real masthead or invented headline."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
for p in ('greenbrier-ghost', 'lizzie-borden'): sys.path.insert(0, os.path.join(_D, '..', p))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib'))
from lizzie_shots import *
B.clear()

MAGGIE = dict(skin='peach', suit=('#5C78A8', '#4A6290'), hair='long', hair_col='dark', tie=None, lapels=False, extras=hicollar())
KATE = dict(skin='peach', suit=('#C66B86', '#A85570'), hair='bun', hair_col='dark', tie=None, lapels=False, extras=hicollar())
MAGGIE_OLD = dict(skin='peach', suit=('#26262B', '#18181C'), hair='bun', hair_col='dark', tie=None, lapels=False, extras=hicollar('#FFFFFF'))
LEAH = dict(skin='peach', suit='maroon', hair='bun', hair_col='dark', tie=None, lapels=False, extras=hicollar())
CMTE = [dict(skin='white', suit=c, hair='side', hair_col=h, tie='#F4F1EA', moustache=m, hat=hat, hat_col='#2B2C30') for c, h, m, hat in
        (('black', 'grey', 'grey', 'top'), ('navy', 'dark', None, None), ('brown', 'white', 'white', 'bowler'))]
KS = 1.05   # kids' scale


def rap(sh, x, y, t, word='RAP', size=58, rot=-8):
    fx('thud', sh, t, .9)
    return G(caps(x, y, word, size, '#F2D35C', rot=rot, stroke=INK, sw=6), pop(t, .2), (x, y))


def hydesville(night=True):
    hz = Y(.66)
    o = fill_bg(NIGHT_SKY if night else '#A9C7D6') + (stars(40) + moon(X(.8), Y(.1), 30) if night else '')
    o += tree(X(.1), hz + 6, 1.0, night=night) + tree(X(.9), hz + 6, .9, night=night)
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#2C3A3A" if night else "#7DA05E"}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
    o += farmhouse(X(.5), hz + 20, .95, glow=night, smoke=False)
    if night: o += overlay_dark(.15)
    return o


def girls_room(night=True):
    return plank_room(night)


def peddler(x, y, s=1, op=.6):
    p = person(0, 0, 1, skin=GHOST_SKIN, suit=('#DCE8EF', '#B9CDD9'), hair='side', hair_col='#E4ECF0', tie=None, lapels=False, expr='sad',
               hat='bowler', hat_col='#C9D6DE', arms='hold')
    pack = f'<rect x="-70" y="-160" width="50" height="80" rx="10" fill="#C9D6DE" stroke="{INK}" stroke-width="3"/>'
    glow = '<ellipse cx="0" cy="-130" rx="90" ry="160" fill="#BFE6FF" opacity=".18"/>'
    return f'<g transform="translate({x} {y}) scale({s})" opacity="{op}">{glow}{pack}{p}</g>'


def tickets(x, y, s=1):
    return g(x, y, s, f'<circle r="34" fill="#F2D35C" stroke="{INK}" stroke-width="3"/><circle r="12" fill="#B8862E" stroke="{INK}" stroke-width="2"/>'
                      f'<path d="M20 26 L130 60 L120 90 L10 56 Z" fill="#F2D35C" stroke="{INK}" stroke-width="3"/>' + caps(70, 58, 'ADMIT', 16))


def hall(curtains=True):
    o = stage(X(.5), Y(.56), '#2A1E22')
    if curtains: o += curtain(-40, -20, 220, Y(.62), side='r') + curtain(W() - 180, -20, 220, Y(.62), side='l')
    return o


def magnifier(x, y, s=1, rot=0):
    return g(x, y, s, f'<path d="M30 30 L90 90" stroke="#4E3121" stroke-width="16" stroke-linecap="round"/>'
                      f'<circle r="40" fill="#CFE6EE" opacity=".6" stroke="{INK}" stroke-width="6"/>', rot=rot)


def stool_foot(x, y, s=1):
    stool = (f'<rect x="-120" y="-20" width="240" height="30" rx="8" fill="{WOOD}" stroke="{INK}" stroke-width="{LW2}"/>'
             f'<path d="M-100 10 L-110 160 M100 10 L110 160 M-40 10 L-44 160 M40 10 L44 160" stroke="{WOOD_D}" stroke-width="14"/>')
    foot = (f'<path d="M-40 -400 L-30 -60 Q-34 -30 0 -22 L110 -22 Q140 -26 136 -48 Q128 -70 70 -80 L30 -100 L40 -400 Z" fill="#E9E2D0" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<ellipse cx="118" cy="-46" rx="18" ry="14" fill="#F3CDA1" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M-44 -400 H44 V-300 H-44 Z" fill="#26262B" stroke="{INK}" stroke-width="4"/>')
    return g(x, y, s, stool + foot)


def tiny_table(x, y, s=1):
    return g(x, y, s, f'<ellipse cx="0" cy="0" rx="70" ry="18" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>'
                      + ''.join(f'<circle cx="{-60 + i * 40}" cy="-30" r="16" fill="#9A9A9A" stroke="{INK}" stroke-width="2.4"/>' for i in range(4))
                      + candle(0, -12, .5, False))


# ================================================================= shots
@b
def _f01(sh):
    t1, t2 = wt(sh, 'Forty'), wt(sh, 'faked')
    o = girls_room(True) + rap(sh, X(.26), Y(.2), .3) + rap(sh, X(.74), Y(.26), .7, 'RAP', 52, 8)
    o += boxpop(sh, X(.5), Y(.38), '40 YEARS LATER', tt=t1, fill='#5E6B78', size=44)
    o += popin(stool_foot(X(.5), Y(.68), .8), t2 - .1, (X(.5), Y(.6)))
    return S(sh, o, 'push', 1.06)
@b
def _f02(sh): return t_place(sh, hydesville(True), 'Hydesville, New York, 1848.')
@b
def _f03(sh):
    t1, t2 = wt(sh, '14'), wt(sh, 'Kate')
    o = girls_room(False) + person(X(.3), FY + 20, P * KS, expr='smug', look=5, **MAGGIE)
    o += G(person(X(.72), FY + 20, P * KS * .9, expr='grin', look=-5, **KATE), fade(t2 - .1, .3))
    o += label(sh, X(.26), Y(.2), 'Maggie Fox', (X(.3), FY + 20 - 290 * P * KS), wt(sh, 'Maggie'))
    o += G(label(sh, X(.74), Y(.3), 'Kate Fox', (X(.72), FY + 20 - 270 * P * KS * .9), t2), appear(t2))
    o += boxpop(sh, X(.3), Y(.66), 'AGE 14', tt=t1, fill='#5E6B78', size=40) + boxpop(sh, X(.72), Y(.66), 'ABOUT 11', 'about', fill='#5E6B78', size=40)
    return S(sh, o, 'push')
@b
def _f04(sh):
    t1, t2 = wt(sh, 'raps'), wt(sh, 'snapped')
    o = girls_room(True) + bed97(X(.5), Y(.72), 440, '#5C6E8A')
    o += person(X(.36), Y(.72) - 20, P * KS * .85, expr='smug', look=4, **MAGGIE) + person(X(.64), Y(.72) - 20, P * KS * .8, expr='grin', look=-4, arms='up', **KATE)
    o += rap(sh, X(.2), Y(.2), t1) + rap(sh, X(.8), Y(.24), t1 + .4, 'RAP', 50, 8)
    o += G(caps(X(.66), Y(.3), 'snap!', 50, '#DDEBF4', rot=6), pop(t2), (X(.66), Y(.3))); fx('click', sh, t2, .8)
    o += rap(sh, X(.4), Y(.14), wt(sh, 'back'), 'RAP!', 52, -4)
    return S(sh, o, 'push')
@b
def _f05(sh):
    ln = line(sh)
    o = close(sh, dict(MAGGIE, expr='smug'), girls_room(True))
    return o
@b
def _f06(sh):
    t1, t2 = wt(sh, 'yes'), wt(sh, 'letters')
    o = fill_bg('#1E2230') + popin(stat_card(X(.5), Y(.26), 'RAPS = YES / NO', '', GREEN, size=54), t1, (X(.5), Y(.26)))
    o += popin(stat_card(X(.5), Y(.48), 'RAPS = LETTERS', 'A B C D E F G ...', '#3E6FA8', size=54), t2, (X(.5), Y(.48)))
    fx('thud', sh, t1, .8); fx('thud', sh, t2, .8)
    return S(sh, o, 'push', 1.04)
@b
def _f07(sh):
    t1, t2 = wt(sh, 'peddler'), wt(sh, 'identified')
    o = cellar() + lantern_glow(X(.4), Y(.55), 300) + G(peddler(X(.38), Y(.84), P * 1.05, .65), fade(t1 - .2, .5))
    o += G(label(sh, X(.36), Y(.14), '"a peddler"', (X(.38), Y(.84) - 300 * P), t1), appear(t1))
    o += slam_stamp(sh, X(.6), Y(.3), 'NO SUCH MAN FOUND', t2, size=36)
    return S(sh, o, 'push')
@b
def _f08(sh):
    t = wt(sh, 'business')
    o = girls_room(False) + person(X(.3), FY + 20, P * 1.1, expr='smug', look=5, arms='hold', **LEAH) + tickets(X(.3), FY + 20 - 104 * P * 1.1, .9)
    o += label(sh, X(.72), Y(.4), 'Leah, older sister', (X(.34), FY + 20 - 300 * P * 1.1), .2)
    o += gbub(sh, X(.56), Y(.2), 'basically:\nTICKETS!', tail=(X(.36), Y(.38)), t0=t)
    return S(sh, o, 'push')
@b
def _f09(sh):
    t = wt(sh, '400')
    o = hall() + person(X(.4), Y(.56), P * KS * .8, expr='smug', **MAGGIE) + person(X(.6), Y(.56), P * KS * .75, expr='grin', **KATE)
    o += crowd(-60, W() + 60, H() * .82, 3, 1.0, seed=4, hats=.4)
    o += boxpop(sh, X(.5), Y(.12), 'ROCHESTER, NOV 1849', 'November', fill='#5E6B78', size=36)
    o += boxpop(sh, X(.5), Y(.22), 'NEARLY 400 PAID', tt=t, fill=GREEN, size=40); fx('crowd', sh, .2, .5)
    return S(sh, o, 'pull')
@b
def _f10(sh):
    t = wt(sh, 'trick')
    o = girls_room(False) + person(X(.5), FY + 20, P * KS * .9, expr='smug', **KATE)
    o += person(X(.16), FY + 30, P * .9, expr='determined', look=6, arms='point_r', **CMTE[0]) + person(X(.84), FY + 30, P * .9, expr='worried', look=-6, **CMTE[1])
    o += magnifier(X(.66), Y(.44), 1.1, 0)
    o += slam_stamp(sh, X(.5), Y(.2), 'NO TRICK FOUND', t, size=50, col='#1F6B32')
    return S(sh, o, 'push')
@b
def _f11(sh):
    t1, t2 = wt(sh, '1880s'), wt(sh, '8')
    o = info_bg() + ''.join(popin(tiny_table(X(.2 + (i % 3) * .3), Y(.5 + (i // 3) * .12), .9), .2 + i * .15, (X(.2 + (i % 3) * .3), Y(.5 + (i // 3) * .12))) for i in range(6))
    o += boxpop(sh, X(.5), Y(.13), 'BY THE 1880s', tt=t1, fill='#5E6B78', size=40)
    o += popin(stat_card(X(.5), Y(.3), '8 MILLION', 'BELIEVERS (ONE ESTIMATE)', GREEN, size=64), t2, (X(.5), Y(.3))); fx('ding', sh, t2, .6)
    return S(sh, o, 'push')
@b
def _f12(sh):
    t1, t2 = wt(sh, 'October'), wt(sh, '2,000')
    o = hall() + person(X(.5), Y(.56), P * 1.05, expr='determined', **MAGGIE_OLD) + crowd(-60, W() + 60, H() * .84, 3, 1.0, seed=9, hats=.5)
    o += label(sh, X(.24), Y(.25), 'Maggie, 54', (X(.46), Y(.56) - 290 * P * 1.05), wt(sh, 'Maggie')) if False else ''
    o += boxpop(sh, X(.5), Y(.12), 'NEW YORK, OCT 1888', tt=t1, fill='#5E6B78', size=36)
    o += boxpop(sh, X(.5), Y(.66), '2,000 PEOPLE', tt=t2, fill=RED, size=40); fx('crowd', sh, .1, .5)
    return S(sh, o, 'pull')
@b
def _f13(sh):
    t = wt(sh, '1,500')
    cx, cy = X(.5), Y(.44)
    o = fill_bg('#4A3324') + newspaper(cx, cy, W() - 120, 700, 'THE FOX SISTERS', 'the whole story', '', rot=-2, masthead='NEW YORK, 1888')
    o += popin(stat_card(cx, Y(.3), '$1,500 OFFERED', '', GREEN, size=56), t, (cx, Y(.3))); fx('coins', sh, t, .6); fx('paper', sh, 0, .8)
    return S(sh, o, 'push', 1.06)
@b
def _f14(sh):
    t1 = wt(sh, 'cracked')
    o = hall(False) + stool_foot(X(.5), Y(.62), 1.15)
    o += boxpop(sh, X(.5), Y(.13), 'TOE JOINTS', tt=t1, fill='#5E6B78', size=48)
    ws = [w for ln in sh['lines'] for w in ln['words'] if w[0].lower().startswith('rap')]
    for i, w in enumerate(ws[:2]): o += rap(sh, X(.3 + i * .4), Y(.28 + i * .04), w[1], 'RAP', 64, -8 + 16 * i)
    return S(sh, o, cam=push(span(sh)[2], 1.12), o=(X(.66), Y(.56)))
@b
def _f15(sh): return close(sh, dict(MAGGIE_OLD, expr='smug'), hall(False))
@b
def _f16(sh):
    t1, t2 = wt(sh, 'back'), wt(sh, 'poor')
    o = hill_cemetery(snow=False, grey=True)
    o += G(gravestone(X(.32), Y(.66), 1.4, 'KATE') + gravestone(X(.68), Y(.66), 1.4, 'MAGGIE'), fade(t2 - .2, .4))
    o += slam_stamp(sh, X(.5), Y(.18), 'TOOK IT BACK', t1, size=50)
    o += G(caps(X(.5), Y(.32), 'both died poor', 44, '#F2EBD0', stroke=INK, sw=6), pop(t2), (X(.5), Y(.32)))
    return S(sh, o, 'push', 1.05)
@b
def _f17(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='shrug', talk=(ln['t0'], ln['t1']))
    t = wt(sh, 'Rap')
    o += rap(sh, X(.3), Y(.14), t + .4) + rap(sh, X(.7), Y(.18), t + .7, 'RAP', 58, 8)
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
