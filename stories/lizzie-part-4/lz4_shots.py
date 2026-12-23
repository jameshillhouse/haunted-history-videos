"""Chapter Short: Lizzie Borden, part 4: Lizbeth (9:16). Reuses the long video's cast and props. Gentle, nothing graphic."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost')); sys.path.insert(0, os.path.join(_D, '..', 'lizzie-borden'))
from lizzie_shots import *
B.clear()


def dog(x, y, s=1, col='#C99A5E'):
    return g(x, y, s, f'<ellipse cx="0" cy="2" rx="60" ry="8" fill="#000" opacity=".15"/>'
                      f'<path d="M-40 0 V-30 M-20 0 V-30 M24 0 V-30 M42 0 V-30" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
                      f'<ellipse cx="0" cy="-46" rx="58" ry="30" fill="{col}" stroke="{INK}" stroke-width="3.4"/>'
                      f'<path d="M-54 -56 Q-84 -80 -70 -40" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
                      f'<circle cx="56" cy="-86" r="30" fill="{col}" stroke="{INK}" stroke-width="3.4"/>'
                      f'<ellipse cx="38" cy="-90" rx="12" ry="22" fill="#8A6240" stroke="{INK}" stroke-width="2.6"/>'
                      f'<circle cx="64" cy="-92" r="4" fill="{INK}"/><ellipse cx="84" cy="-80" rx="7" ry="5" fill="{INK}"/>'
                      f'<path d="M66 -70 Q74 -64 80 -70" fill="none" stroke="{INK}" stroke-width="2.6"/>')


def cat(x, y, s=1, col='#8E9196'):
    return g(x, y, s, f'<ellipse cx="0" cy="2" rx="40" ry="7" fill="#000" opacity=".15"/>'
                      f'<path d="M30 -10 Q70 -20 56 -70" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M30 -10 Q70 -20 56 -70" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round"/>'
                      f'<path d="M-34 0 Q-40 -60 0 -64 Q40 -60 34 0 Z" fill="{col}" stroke="{INK}" stroke-width="3.4"/>'
                      f'<circle cx="0" cy="-86" r="28" fill="{col}" stroke="{INK}" stroke-width="3.4"/>'
                      f'<path d="M-24 -100 L-22 -128 L-6 -110 Z M24 -100 L22 -128 L6 -110 Z" fill="{col}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
                      f'<path d="M-14 -88 Q-9 -84 -4 -88 M4 -88 Q9 -84 14 -88" fill="none" stroke="{INK}" stroke-width="2.6"/>'
                      f'<path d="M-4 -78 L4 -78 L0 -73 Z" fill="#C66B86"/>')


@b
def _l01(sh):
    o = court_scene(False) + person(X(.5), feet_for(Y(.46), 1.8), 1.8, expr='neutral', **LIZZIE_BLACK)
    o += label(sh, X(.26), Y(.2), 'Lizzie Borden', (X(.42), Y(.32)), .2)
    o += slam_stamp(sh, X(.5), Y(.64), 'NOT GUILTY', wt(sh, 'not'), size=72, col=GREEN)
    o += boxpop(sh, X(.5), Y(.14), 'SOMEONE ELSE?', 'someone', fill='#6B4A7A', size=44)
    return S(sh, o, 'push', 1.05)
@b
def _l02(sh): return t_place(sh, hill_street(), 'Fall River, 1893.')
@b
def _l03(sh):
    o = hill_street() + boxpop(sh, X(.5), Y(.14), '14 ROOMS', '14', size=48)
    o += popin(sign(X(.5), Y(.64), 'MAPLECROFT', size=40, fill='#D8CFC0'), wt(sh, 'Maplecroft'), (X(.5), Y(.64))); fx('ding', sh, wt(sh, 'Maplecroft'), .5)
    return S(sh, o, 'push', 1.06)
@b
def _l04(sh):
    tt = wt(sh, 'Lizbeth')
    o = info_bg() + person(X(.5), FY + 40, P * 1.1, expr='smug', **LIZZIE)
    o += sign(X(.27), Y(.2), 'LIZZIE', size=44, fill='#F2EBD0') + G(f'<path d="M{X(.27) - 90} {Y(.2)} H{X(.27) + 90}" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>', wipe(tt - .3, .3))
    o += popin(sign(X(.73), Y(.2), 'LIZBETH', size=44, fill='#F2EBD0'), tt, (X(.73), Y(.2))); fx('ding', sh, tt)
    return S(sh, o, 'push')
@b
def _l05(sh):
    o = church() + pew(FY + 60) + pew(FY - 80)
    o += sitting(X(.5), FY + 20, P * .9, LIZZIE_BLACK, expr='sad')
    o += ''.join(sitting(X(x), FY - 120, P * .8, dict(skin='grey', suit='grey', hair='none', tie=None, lapels=False), expr='neutral', look=(-5 if x > .5 else 5)) for x in (.06, .94))
    o += boxpop(sh, X(.5), Y(.14), 'EMPTY PEWS', 'empty', fill='#5E6B78', size=44)
    return S(sh, o, 'pan')
@b
def _l06(sh):
    o = hill_street(night=True)
    for i in range(5):
        x0, x1 = X(.05 + i * .02), X(.4 + i * .08)
        o += G(f'<ellipse cx="{x0}" cy="{Y(.9)}" rx="12" ry="15" fill="#F4F1EA" stroke="{INK}" stroke-width="2"/>', [[0, {'o': 0}], [.3 + i * .35, {'o': 1, 'tx': 0, 'ty': 0}], [.8 + i * .35, {'tx': x1 - x0, 'ty': -Y(.4), 'o': 1}, 'o'], [.84 + i * .35, {'o': 0}]])
        fx('click', sh, .8 + i * .35, .5)
    o += crowd(-60, X(.22), H() + 40, 1, .9, seed=9, hats=0)
    o += gbub(sh, X(.5), Y(.16), 'DING DONG!', t0=wt(sh, 'doorbell'), size=44)
    return S(sh, o, 'push')
@b
def _l08(sh):
    o = hill_cemetery(snow=False) + monument(X(.5), FY + 60, 1.3) + boxpop(sh, X(.5), Y(.14), 'MORE THAN $2,000', '$2,000', fill=GREEN, size=40)
    return S(sh, o, 'push')
@b
def _l09(sh):
    o = fill_bg('#232326') + curtain(-20, -20, X(.24), H() + 40) + curtain(X(.76), -20, X(.26), H() + 40, side='l') + stage(X(.5), FY)
    o += person(X(.36), FY, P * .95, expr='grin', arms='up', **ACTRESS) + person(X(.7), FY + 20, P * .9, expr='happy', look=-5, **LIZZIE)
    o += label(sh, X(.36), Y(.14), "Nance O'Neil, actress", (X(.36), FY - 290 * P * .95), .15)
    return S(sh, o, 'push')
@b
def _l10(sh):
    st, en, d = span(sh)
    case = '<rect x="36" y="-80" width="60" height="44" rx="6" fill="#3A2C24" stroke="#161616" stroke-width="3"/>'
    o = hill_street() + G(person(X(.5), FY + 50, P, expr='sad', walk=(0, d), **dict(EMMA, extras=hicollar() + case)), [[0, {'tx': 0}], [d, {'tx': -X(.35)}, 'l']])
    o += label(sh, X(.7), Y(.24), 'Emma', (X(.52), Y(.36)), .1)
    return S(sh, o + boxpop(sh, X(.5), Y(.13), '1905', '1905', size=52))
@b
def _l11(sh): return close(sh, dict(EMMA, expr='determined'), wall_paper() + f'<rect x="-200" y="{Y(.83)}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>', side=1, s=2.5)
@b
def _l12(sh):
    o = fill_bg(NIGHT_SKY) + stars(50) + small_house(X(.25), Y(.7), 1.0, '#C9B79A', True) + maplecroft(X(.72), Y(.7), .5, True)
    o += f'<rect x="{X(.5) - 3}" y="0" width="6" height="{H()}" fill="#F2EBD0" opacity=".4"/>'
    o += boxpop(sh, X(.5), Y(.14), 'NEVER AGAIN', 'never', fill='#5E6B78', size=48)
    return S(sh, o, 'push', 1.04)
@b
def _l13(sh):
    st, en, d = span(sh)
    t2 = wt(sh, 'nine')
    o = fill_bg('#1E2230') + popin(calendar(X(.5), Y(.24), 'JUNE 1927', circle=0, w=340), wt(sh, 'June'), (X(.5), Y(.24))); fx('ding', sh, wt(sh, 'June'), .4)
    o += candle(X(.34), Y(.66), 1.8) + G(candle(X(.66), Y(.66), 1.8), [[0, {'o': 1}], [t2, {'o': 1}], [t2 + .8, {'o': .25}]])
    return S(sh, o + boxpop(sh, X(.5), Y(.48), '9 DAYS LATER', 'nine', fill='#5E6B78', size=44), 'push')
@b
def _l14(sh):
    o = fill_bg('#4A3324') + document(X(.5), Y(.42), 440, 520, 'LAST WILL', 9, rot=-2, sig=True)
    o += boxpop(sh, X(.5), Y(.13), 'EMMA: NOTHING', 'nothing', fill=RED, size=40)
    o += boxpop(sh, X(.5), Y(.58), 'ABOUT $30,000', '$30,000', fill=GREEN, size=48)
    o += popin(sign(X(.5), Y(.69), 'ANIMAL RESCUE\nLEAGUE', size=30, fill='#F2EBD0'), wt(sh, 'Animal'), (X(.5), Y(.69)))
    return S(sh, o, 'push', 1.05)
@b
def _l15(sh):
    o = wall_paper() + f'<rect x="-200" y="{Y(.83)}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>'
    o += person(X(.5), FY + 40, P, expr='happy', **LIZZIE) + dog(X(.22), FY + 50, 1.2) + cat(X(.8), FY + 50, 1.2)
    q = '"fond of animals...\ntheir need is great"'
    o += G(wtext(X(.5), Y(.16), q, 50), appear(wt(sh, 'fond')))
    return S(sh, o, 'push')
@b
def _l17(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='shrug', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FULL STORY ON THE CHANNEL', size=34, fill=RED, col='#FFFFFF'), wt(sh, 'full'), (X(.5), Y(.14)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
