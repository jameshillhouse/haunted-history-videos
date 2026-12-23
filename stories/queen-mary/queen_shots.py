"""Short: The Queen Mary (9:16). Legend framed as legend. No deaths shown: the Curacoa collision is left out, Door 13 is an
empty door with a year, the pool girl is only a faint shape. Generic liner, no company logo or funnel livery marks."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost')); sys.path.insert(0, os.path.join(_D, '..', 'lizzie-borden'))
from lizzie_shots import *
B.clear()

GUEST = dict(skin='white', suit='teal', hair='curly', hair_col='auburn', tie=None, lapels=False)
GUEST2 = dict(skin='white', suit='navy', hair='side', hair_col='dark', tie='#C0392F')
SWIM1 = dict(skin=GHOST_SKIN, suit=('#DCE8EF', '#B9CDD9'), hair='bun', hair_col='#E4ECF0', tie=None, lapels=False, hat='cap', hat_col='#EEF5F9')
SWIM2 = dict(skin=GHOST_SKIN, suit=('#E8EEF2', '#C4D4DE'), hair='long', hair_col='#E4ECF0', tie=None, lapels=False)
GIRL = dict(skin=GHOST_SKIN, suit=('#EEF3F6', '#CFDDE6'), hair='long', hair_col='#E4ECF0', tie=None, lapels=False)
CREWGHOST = dict(skin=GHOST_SKIN, suit=('#7FA3C9', '#6688AE'), hair='side', hair_col='#E4ECF0', beard='#E4ECF0', tie=None, lapels=False)


def liner(x, y, s=1, grey=False, night=False):
    """Generic three-funnel ocean liner, side view. (x, y) = waterline centre. ~680 px long at s=1."""
    hull = '#6E7378' if grey else '#1E1F23'
    sup = '#8E9196' if grey else '#F4F1EA'
    fun = '#7C8085' if grey else '#D9772E'
    fun_top = '#5A5E63' if grey else '#1E1F23'
    win = '#F2D98B' if night else ('#5A5E63' if grey else '#3A3E45')
    o = [f'<path d="M-340 -70 H330 Q352 -66 344 -40 L320 0 H-318 Q-336 -30 -340 -70 Z" fill="{hull}" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>']
    if not grey: o.append(f'<path d="M-322 -6 H322" stroke="#C0392F" stroke-width="10"/>')
    for k in range(-300, 320, 24): o.append(f'<circle cx="{k}" cy="-44" r="4.5" fill="{win}"/>')
    o.append(f'<rect x="-270" y="-112" width="520" height="44" fill="{sup}" stroke="{INK}" stroke-width="{LW2}"/>'
             f'<rect x="-220" y="-150" width="400" height="40" fill="{sup}" stroke="{INK}" stroke-width="{LW2}"/>'
             f'<rect x="-150" y="-182" width="250" height="34" fill="{sup}" stroke="{INK}" stroke-width="{LW2}"/>')
    for yy, x0, x1 in ((-92, -255, 235), (-132, -205, 165)):
        for k in range(x0, x1, 22): o.append(f'<rect x="{k}" y="{yy}" width="11" height="12" fill="{win}" stroke="{INK}" stroke-width="1.4"/>')
    for fx_ in (-150, -30, 90):
        o.append(f'<path d="M{fx_ - 30} -180 L{fx_ - 22} -290 H{fx_ + 38} L{fx_ + 34} -180 Z" fill="{fun}" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>'
                 f'<path d="M{fx_ - 22} -290 H{fx_ + 38} L{fx_ + 37} -262 H{fx_ - 24} Z" fill="{fun_top}" stroke="{INK}" stroke-width="2.4"/>')
    o.append(f'<path d="M-300 -112 L-330 -200 M230 -150 L250 -230" stroke="{INK}" stroke-width="3"/>')
    return g(x, y, s, ''.join(o))


def sea(y, night=False, grey=False):
    col = '#24365A' if night else ('#6F7E8A' if grey else '#3E7FB0')
    o = f'<rect x="-200" y="{y}" width="{W() + 400}" height="{H()}" fill="{col}"/><path d="M-200 {y} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    for i, yy in enumerate(range(int(y + 30), int(H() + 20), 46)):
        o += ''.join(f'<path d="M{xx + (i % 2) * 40} {yy} q20 -10 40 0" stroke="#FFFFFF" stroke-width="3" fill="none" opacity=".35"/>' for xx in range(-40, int(W()) + 60, 120))
    return o


def harbor(night=False, grey=False, sky_col=None, hz=None):
    hz = hz or Y(.6)
    sky_c = sky_col or ('#1E2A44' if night else ('#A7ADB3' if grey else '#A9D3EA'))
    o = fill_bg(sky_c) + (stars() + moon(X(.82), Y(.1)) if night else '')
    return o + sea(hz, night, grey)


def palm(x, y, s=1):
    lv = ''.join(f'<path d="M0 -300 Q{60 * math.cos(a):.0f} {-330 + 40 * math.sin(a):.0f} {120 * math.cos(a):.0f} {-280 + 50 * abs(math.sin(a)):.0f}" stroke="#3F7A3A" stroke-width="16" fill="none" stroke-linecap="round"/>'
                 for a in [math.pi * k / 5 for k in range(6)])
    return g(x, y, s, f'<path d="M-10 0 Q-24 -150 0 -300 L12 -300 Q-4 -150 10 0 Z" fill="#8A6240" stroke="{INK}" stroke-width="3"/>' + lv)


def pool_room(night=True):
    """Art deco indoor pool, drained: tiled walls, columns, an empty basin with a ladder."""
    o = fill_bg('#2E4A5E' if night else '#7FB3C9')
    for xx in range(0, int(W()) + 60, 60):
        o += f'<path d="M{xx} -200 V{Y(.58)}" stroke="#25404F" stroke-width="2" opacity=".6"/>'
    for yy in range(0, int(Y(.58)), 60):
        o += f'<path d="M-200 {yy} H{W() + 200}" stroke="#25404F" stroke-width="2" opacity=".6"/>'
    for cx in (X(.08), X(.92)):
        o += f'<rect x="{cx - 34}" y="{Y(.04)}" width="68" height="{Y(.56)}" fill="#C9B79A" stroke="{INK}" stroke-width="{LW2}"/><rect x="{cx - 46}" y="{Y(.02)}" width="92" height="24" fill="#B59F7E" stroke="{INK}" stroke-width="3"/>'
    o += f'<path d="M{X(.2)} {Y(.12)} Q{X(.5)} {Y(.02)} {X(.8)} {Y(.12)}" stroke="{GOLD}" stroke-width="8" fill="none"/>'
    # deck and empty basin
    o += f'<rect x="-200" y="{Y(.58)}" width="{W() + 400}" height="{H()}" fill="#D9D2C2"/><path d="M-200 {Y(.58)} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += f'<path d="M{X(.06)} {Y(.66)} H{X(.94)} L{X(.88)} {Y(.84)} H{X(.12)} Z" fill="#5C8FA8" stroke="{INK}" stroke-width="{LW2}"/>'
    o += f'<path d="M{X(.12)} {Y(.84)} H{X(.88)} L{X(.94)} {Y(.66)}" fill="none" stroke="#3E6F86" stroke-width="2"/>'
    for xx in range(int(X(.14)), int(X(.86)), 40): o += f'<path d="M{xx} {Y(.68)} V{Y(.83)}" stroke="#4E7F98" stroke-width="2"/>'
    lx = X(.78)
    o += f'<path d="M{lx} {Y(.62)} V{Y(.76)} M{lx + 26} {Y(.62)} V{Y(.76)}" stroke="#D8DDE2" stroke-width="6"/>' + ''.join(f'<path d="M{lx} {yy} H{lx + 26}" stroke="#D8DDE2" stroke-width="4"/>' for yy in (Y(.66), Y(.7), Y(.74)))
    return o + (overlay_dark(.3) if night else '')


def engine_room():
    o = fill_bg('#3A3F48')
    for yy in (Y(.08), Y(.16)):
        o += f'<rect x="-200" y="{yy}" width="{W() + 400}" height="26" fill="#6E5238" stroke="{INK}" stroke-width="3"/>'
    for xx in (X(.1), X(.9)):
        o += f'<rect x="{xx - 22}" y="{Y(.2)}" width="44" height="{Y(.6)}" fill="#5A5E66" stroke="{INK}" stroke-width="3"/>'
        o += ''.join(f'<circle cx="{xx}" cy="{yy}" r="5" fill="#8E9196" stroke="{INK}" stroke-width="1.6"/>' for yy in range(int(Y(.24)), int(Y(.78)), 60))
    o += f'<rect x="-200" y="{Y(.78)}" width="{W() + 400}" height="{H()}" fill="#2A2E35"/><path d="M-200 {Y(.78)} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    for xx in range(-20, int(W()) + 40, 40): o += f'<path d="M{xx} {Y(.78)} L{xx + 30} {Y(.82)}" stroke="#3A3F48" stroke-width="3"/>'
    return o


def wt_door(x, y, s=1, num='13'):
    """Heavy watertight door seen head-on, painted number. (x, y) = floor centre."""
    return g(x, y, s, f'<rect x="-120" y="-380" width="240" height="380" rx="40" fill="#7C8590" stroke="{INK}" stroke-width="{LW2}"/>'
                      f'<rect x="-96" y="-354" width="192" height="330" rx="30" fill="#8E97A2" stroke="{INK}" stroke-width="3"/>'
                      + ''.join(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#5A5E66" stroke="{INK}" stroke-width="2"/>' for cx in (-104, 104) for cy in (-330, -190, -50))
                      + f'<rect x="60" y="-220" width="44" height="16" rx="6" fill="#4A4D54" stroke="{INK}" stroke-width="2"/>'
                      + caps(0, -240, num, 120, '#F2EBDD'))


def swimmer(x, y, s, who, t, op=.55):
    return G(person(x, y, s, expr='closed', **who), [[0, {'o': 0}], [t, {'o': 0}], [t + .6, {'o': op}]])


def wet_prints(sh, x0, y, t0, n=5, dx=None):
    dx = dx or X(.13)
    o = ''
    for i in range(n):
        x = x0 + i * dx; t = t0 + i * .22
        o += G(f'<ellipse cx="{x}" cy="{y + (10 if i % 2 else -10)}" rx="13" ry="22" fill="#5C8FA8" opacity=".75" stroke="#3E6F86" stroke-width="2"/>', pop(t, .2), (x, y))
    return o


def tour_board(x, y, rows, sh, t0):
    o = f'<rect x="{x - 260}" y="{y - 20}" width="520" height="{len(rows) * 70 + 40}" rx="10" fill="#4A3324" stroke="{INK}" stroke-width="{LW2}"/>'
    for i, (t, col) in enumerate(rows):
        tt = t0 + i * .25
        o += popin(sign(x, y + 40 + i * 70, t, w=470, size=34, fill=col, col='#FFFFFF'), tt, (x, y + 40 + i * 70))
    return o


@b
def _q01(sh):
    o = harbor(True) + liner(X(.5), Y(.6), 1.0, night=True)
    t = wt(sh, 'famous')
    o += G(ghost(X(.3), Y(.6) - 112 * 1.0, .32, 'lady', 'neutral', .6) + ghost(X(.62), Y(.6) - 150, .3, 'lady', 'closed', .5), [[0, {'o': 0}], [t, {'o': 0}], [t + .6, {'o': 1}]])
    o += boxpop(sh, X(.5), Y(.15), 'PASSENGER RECORD', 'record', fill=GREEN, size=42)
    o += boxpop(sh, X(.5), Y(.68), 'NEVER ABOARD?', 'never', fill='#6B4A7A', size=44)
    return S(sh, o, 'push', 1.06, o=(X(.5), Y(.45)))


@b
def _q02(sh):
    o = harbor(False) + f'<rect x="-200" y="{Y(.6)}" width="{X(.3) + 200}" height="60" fill="#8A6240" stroke="{INK}" stroke-width="3"/>' + liner(X(.58), Y(.62), .9)
    o += cloud(X(.25), Y(.1), .8) + boxpop(sh, X(.5), Y(.16), 'MAY 27, 1936', 'May', size=48)
    o += boxpop(sh, X(.5), Y(.27), 'FIRST VOYAGE', 'first', fill='#3E7C7A', size=40)
    return t_place(sh, o, 'Southampton, England.')


@b
def _q03(sh):
    o = harbor(False, grey=True) + liner(X(.5), Y(.6), 1.0, grey=True)
    o += crowd(X(.02), X(.98), Y(.9), rows=2, s=.9, seed=8, hats=.9)
    o += popin(sign(X(.5), Y(.15), 'THE GREY GHOST', size=46, fill='#5A5E63', col='#FFFFFF'), wt(sh, 'Grey'), (X(.5), Y(.15))); fx('whoosh', sh, wt(sh, 'Grey'))
    o += boxpop(sh, X(.5), Y(.68), 'WWII TROOPSHIP', 'troops', size=40)
    return S(sh, o, 'pan')


@b
def _q04(sh):
    t = wt(sh, '16,683')
    o = info_bg() + crowd(-20, W() + 20, Y(.86), rows=4, s=.8, seed=3, hats=.8)
    o += G(stat_card(X(.5), Y(.3), '16,683', '', GREEN, size=96), pop(t), (X(.5), Y(.3))); fx('ding', sh, t)
    o += boxpop(sh, X(.5), Y(.14), '1943', '1943', size=44) + boxpop(sh, X(.5), Y(.44), 'ONE VOYAGE', 'one', size=44)
    return S(sh, o, 'push', 1.04)


@b
def _q05(sh):
    o = harbor(False, sky_col='#F2C28A') + palm(X(.1), Y(.62), .9) + palm(X(.92), Y(.62), .8) + liner(X(.5), Y(.62), .9)
    o += boxpop(sh, X(.5), Y(.14), '1,001 CROSSINGS', '1,001', size=42)
    o += boxpop(sh, X(.5), Y(.26), 'LONG BEACH, 1967', 'Long', fill='#3E7C7A', size=40)
    o += boxpop(sh, X(.5), Y(.7), '$3.45 MILLION', '3.45', fill=GREEN, size=48)
    return S(sh, o, 'push', 1.05)


@b
def _q06(sh):
    o = harbor(True, hz=Y(.42)) + liner(X(.5), Y(.42), .7, night=True)
    o += popin(sign(X(.33), Y(.13), 'HOTEL', size=56, fill=GOLD), wt(sh, 'hotel'), (X(.33), Y(.13)))
    o += boxpop(sh, X(.72), Y(.13), '1970s', '1970s', size=44)
    o += f'<rect x="-200" y="{Y(.62)}" width="{W() + 400}" height="{H()}" fill="#6B452E"/><path d="M-200 {Y(.62)} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += person(X(.3), Y(.9), P, expr='worried', look=5, **GUEST) + person(X(.7), Y(.9), P, expr='surprised', look=-5, **GUEST2)
    o += gbub(sh, X(.5), Y(.5), 'basically:\nIs this ship haunted?', tail=(X(.68), Y(.62)), t0=wt(sh, 'guests'), size=44)
    return S(sh, o, 'push')


@b
def _q07(sh):
    t = wt(sh, 'women')
    o = pool_room(True) + swimmer(X(.32), Y(.62), P * .85, SWIM1, t) + swimmer(X(.66), Y(.62), P * .8, SWIM2, t + .4, .45)
    o += boxpop(sh, X(.5), Y(.14), '1930s SWIMSUITS', '1930s', fill='#6B4A7A', size=42)
    o += popin(sign(X(.5), Y(.76), 'DRAINED', size=34, fill='#F4F1EA'), wt(sh, 'drained'), (X(.5), Y(.76)))
    return S(sh, o, 'push', 1.06)


@b
def _q08(sh):
    ln = line(sh)
    s = P * 1.25
    hy = Y(.4)
    o = pool_room(True) + wet_prints(sh, X(.5), Y(.64), .1, 4, X(.12))
    o += person(X(.28), feet_for(hy, s), s, expr='shocked', look=6, talk=(ln['t0'], ln['t1']), **GUEST)
    o += say(X(.5), Y(.15), 'Why are there\nwet footprints?\nThere\'s no water!', 52, to=(X(.32), hy - 50 * s), kf=appear(ln['t0']))
    return S(sh, o, 'push', 1.06, o=(X(.4), Y(.4)))


@b
def _q09(sh):
    t = wt(sh, 'Jackie')
    o = pool_room(True) + G(person(X(.3), Y(.64), P * .6, expr='happy', **GIRL), [[0, {'o': 0}], [.3, {'o': 0}], [1.0, {'o': .4}]])
    o += label(sh, X(.5), Y(.2), 'the tours call her "Jackie"', (X(.32), Y(.46)), t)
    tr = wt(sh, 'records')
    o += popin(document(X(.66), Y(.5), 260, 300, "CUNARD'S RECORDS", 6, rot=4), tr, (X(.66), Y(.5)))
    o += slam_stamp(sh, X(.66), Y(.54), 'NO DROWNING', wt(sh, 'drowning'), size=34)
    return S(sh, o, 'push', 1.05)


@b
def _q10(sh):
    o = engine_room() + f'<ellipse cx="{X(.5)}" cy="{Y(.5)}" rx="{X(.5)}" ry="{Y(.3)}" fill="#F7D35C" opacity=".08"/>' + wt_door(X(.5), Y(.78), 1.15)
    o += boxpop(sh, X(.5), Y(.14), '1966', '1966', size=48)
    o += popin(sign(X(.5), Y(.24), 'DOOR 13', size=40, fill=RED, col='#FFFFFF'), wt(sh, 'Door'), (X(.5), Y(.24)))
    return S(sh, o, 'push', 1.07, o=(X(.5), Y(.5)))


@b
def _q11(sh):
    t = wt(sh, 'man')
    o = engine_room() + wt_door(X(.64), Y(.78), .9)
    o += G(person(X(.32), Y(.78), P * 1.05, expr='neutral', look=3, **CREWGHOST), [[0, {'o': 0}], [t, {'o': 0}], [t + .7, {'o': .5}]])
    o += boxpop(sh, X(.5), Y(.14), 'BLUE OVERALLS', 'blue', fill=BLUE, size=44)
    o += wtext(X(.32), Y(.4), 'guests say...', 46)
    return S(sh, o, 'push', 1.05)


@b
def _q12(sh):
    o = harbor(False, sky_col='#E9C79A') + liner(X(.5), Y(.6), 1.0)
    o += slam_stamp(sh, X(.5), Y(.3), 'SOLD', wt(sh, 'sold'), size=80)
    tg = wt(sh, 'ghost')
    o += G(ghost(X(.2), Y(.52), .36, 'lady', 'grin', .7) + ghost(X(.82), Y(.52), .36, 'lady', 'happy', .7, flip=True), pop(tg, .4), (X(.5), Y(.5)))
    o += boxpop(sh, X(.5), Y(.13), 'THEN THE STORIES', 'took', fill='#6B4A7A', size=42)
    return S(sh, o, 'push')


@b
def _q13(sh):
    rows = [('HAUNTED TOUR', '#6B4A7A'), ('GHOST TOUR', '#6B4A7A'), ('HAUNTED TOUR', '#6B4A7A'), ('HISTORY TOUR', '#5E6B78'), ('SHIP TOUR', '#5E6B78')]
    o = fill_bg('#8E9196') + tour_board(X(.5), Y(.22), rows, sh, .1)
    o += boxpop(sh, X(.5), Y(.68), 'MORE THAN HALF: HAUNTED', 'half', fill=RED, size=38)
    return S(sh, o, 'push', 1.04)


@b
def _q15(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='shrug', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    o += popin(sign(X(.5), Y(.26), 'BRING A TOWEL', size=36, fill='#5C8FA8', col='#FFFFFF'), wt(sh, 'towel'), (X(.5), Y(.26)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
