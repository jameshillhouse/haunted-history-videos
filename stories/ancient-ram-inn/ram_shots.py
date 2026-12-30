"""Short: The Ancient Ram Inn (9:16). Ghost claims shown as claims (bubbles, 'the story goes'); nobody is hurt.
Real people (John and Caroline Humphries) are generic cast with name labels."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
for p in ('../../lib', '../flannan-isles', '../lizzie-borden', '../greenbrier-ghost'): sys.path.insert(0, os.path.join(_D, p))
from flannan_shots import *
B.clear()

HUMPHRIES = dict(skin='white', suit=('#7A6A4E', '#5F523C'), hair='bald', hair_col='grey', beard='grey', tie='#3F5A3A')
CAROLINE = dict(skin='peach', suit='maroon', hair='long', hair_col='dark', tie=None, lapels=False)
CARER = dict(skin='white', suit='teal', hair='none', tie=None, lapels=False)
ARCH = dict(skin='white', suit='olive', hair='curly', hair_col='brown', glasses=True, tie=None, lapels=False)
BREWER = dict(skin='white', suit='black', hair='none', hat='bowler', hat_col='#2B2C30', moustache='black', tie='#C0392F')
STONE, STONE_D, ROOF = '#B9A98A', '#9C8C6E', '#4A3F3A'


def inn(x, y, s=1, night=False):
    """Long, low stone house with a steep roof, small windows and a hanging sign. (x, y) = ground centre."""
    win = '#F2D98B' if night else '#7E95A6'
    o = [f'<rect x="-230" y="-200" width="460" height="200" fill="{STONE}" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<rect x="90" y="-200" width="140" height="200" fill="{STONE_D}"/>',
         f'<path d="M-260 -196 L-150 -330 L150 -330 L260 -196 Z" fill="{ROOF}" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>',
         f'<rect x="100" y="-380" width="40" height="70" fill="{STONE_D}" stroke="{INK}" stroke-width="{LW2}"/>']
    for k in range(9):
        o.append(f'<path d="M{-220 + k * 52} -60 h30 M{-200 + k * 52} -120 h30" stroke="{STONE_D}" stroke-width="3"/>')
    for wx, wy in ((-180, -160), (-60, -160), (120, -160), (-180, -80), (120, -80)):
        o.append(f'<rect x="{wx}" y="{wy}" width="56" height="48" fill="{win}" stroke="{INK}" stroke-width="3"/><path d="M{wx + 28} {wy} V{wy + 48} M{wx} {wy + 24} H{wx + 56}" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<rect x="-26" y="-110" width="64" height="110" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="{LW2}"/><circle cx="26" cy="-56" r="5" fill="{GOLD}"/>')
    o.append(f'<path d="M-240 -240 h70 M-205 -240 v14" stroke="{INK}" stroke-width="5"/><rect x="-262" y="-226" width="114" height="70" rx="4" fill="#4A3324" stroke="{INK}" stroke-width="3"/>'
             + caps(-205, -191, 'ANCIENT\nRAM INN', 20, '#F2EBDD'))
    return g(x, y, s, ''.join(o))


def inn_scene(night=False, s=1.2):
    hz = Y(.66)
    o = sky('#1F2B44' if night else '#A9D3EA', '#5E7A4E' if night else '#6F9A5A', hz)
    if night: o += stars(50) + moon(X(.8), Y(.1), 36)
    else: o += cloud(X(.2), Y(.1), .9) + cloud(X(.75), Y(.16), .7)
    o += tree(X(.08), hz + 10, 1.1, night=night) + inn(X(.52), hz + 20, s, night)
    return o + (overlay_dark(.15) if night else '')


def ghosts(t0=.2, n=5, op=.45):
    pts = ((.18, .5), (.82, .46), (.3, .32), (.7, .3), (.5, .2))[:n]
    return ''.join(G(fill_ghost(X(x), Y(y), .45, op), fade(t0 + i * .25, .5)) for i, (x, y) in enumerate(pts))


@b
def _r01(sh):
    o = inn_scene(True) + ghosts(.3)
    o += boxpop(sh, X(.5), Y(.12), 'ABOUT 20 GHOSTS', 'twenty', fill=RED, size=46)
    o += gbub(sh, X(.5), Y(.24), 'Knock knock.', t0=wt(sh, 'knocked'))
    return S(sh, o, 'push', 1.06)
@b
def _r02(sh):
    hz = Y(.7)
    o = sky('#E9C79A') + cloud(X(.3), Y(.12), .8) + f'<path d="M-200 {Y(.5)} Q{X(.3)} {Y(.36)} {X(.6)} {Y(.46)} T{W() + 200} {Y(.42)} V{hz} H-200 Z" fill="#7FA36A" stroke="{INK}" stroke-width="{LW2}"/>'
    o += buildings(hz, seed=7, palette=('#D8CDB8', '#C9B79A', '#E2DACB', '#BFAE8E'), hmin=.18, hmax=.28)
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#B9AE9B"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
    o += caption(sh, 'Wotton-under-Edge, England.', .2)
    return S(sh, o, 'pull')
@b
def _r03(sh):
    o = inn_scene(False) + popin(caps(X(.5), Y(.13), 'THE STORY GOES...', 48, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'story'), (X(.5), Y(.13)))
    o += boxpop(sh, X(.5), Y(.23), 'BUILT IN 1145?', '1145', fill='#5E6B78', size=48)
    return S(sh, o, 'pull')
@b
def _r04(sh):
    o = inn_scene(False) + boxpop(sh, X(.5), Y(.13), 'A PUB BY ABOUT 1820', '1820', fill='#5E6B78', size=42)
    o += slam_stamp(sh, X(.5), Y(.26), 'CLOSED: 1960s', wt(sh, 'closed'), size=50)
    return S(sh, o, 'push', 1.05)
@b
def _r05(sh):
    o = inn_scene(False, 1.0) + person(X(.3), Y(.74), P * .8, expr='happy', arms='present', **BREWER) + person(X(.68), Y(.74), P * .8, expr='grin', arms='hold', **HUMPHRIES)
    o += label(sh, X(.62), Y(.13), 'John Humphries', (X(.68), Y(.47)), .3) + boxpop(sh, X(.26), Y(.2), '1968', '1968', fill=RED, size=50)
    o += popin(caps(X(.3), Y(.42), 'BREWERY', 30, '#FFFFFF', stroke=INK, sw=5), wt(sh, 'brewery'), (X(.3), Y(.42)))
    return S(sh, o, 'push', 1.05)
@b
def _r06(sh):
    o = inn_scene(True) + ghosts(.6, 4) + popin(sign(X(.5), Y(.16), 'THE MOST HAUNTED\nBUILDING IN ENGLAND', size=36, fill='#F2EBD0'), wt(sh, 'most'), (X(.5), Y(.16)))
    o += popin(caps(X(.5), Y(.28), '(SAID THE FAMILY)', 32, '#FFFFFF'), wt(sh, 'family'), (X(.5), Y(.28)))
    return S(sh, o, 'push', 1.06)
@b
def _r07(sh):
    hz = Y(.52)
    o = fill_bg('#1F2B44') + stars(40) + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#3A2E28"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
    o += inn(X(.5), hz, .95, True)
    o += ''.join(G(f'<path d="{blob(X(x), Y(y), 34, 22, seed=i + 2)}" fill="#6E625A" stroke="{INK}" stroke-width="3"/>', fade(.4 + i * .2, .3)) for i, (x, y) in enumerate(((.25, .6), (.5, .64), (.74, .6))))
    o += popin(caps(X(.5), Y(.68), 'PAGAN BURIAL GROUND?', 44, '#F7D35C'), wt(sh, 'pagan'), (X(.5), Y(.68)))
    o += popin(caps(X(.5), Y(.13), 'LEGEND', 54, '#FFFFFF'), .2, (X(.5), Y(.13)))
    return S(sh, o, 'push', 1.06)
@b
def _r08(sh):
    o = room('#8E7F6A', WOOD, Y(.74), wainscot=Y(.5)) + door(X(.52), Y(.3), 200, Y(.44)) + sign(X(.62), Y(.25), "BISHOP'S ROOM", size=30, fill='#F2EBD0')
    o += person(X(.24), Y(.76), P * .9, expr='worried', arms='point_r', flip=False, **HUMPHRIES)
    o += gbub(sh, X(.36), Y(.13), 'Not a night in there.', t0=wt(sh, 'would'))
    return S(sh, o, 'push', 1.05)
@b
def _r09(sh):
    o = room('#C9B79A', WOOD, Y(.72)) + window(X(.6), Y(.2), 220, 180, 'night')
    o += person(X(.42), Y(.76), P, expr='sad', arms='hold', **HUMPHRIES)
    o += f'<rect x="{X(.42) + 2}" y="{Y(.76) - 64}" width="26" height="64" rx="8" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/>'
    o += f'<path d="M{X(.42) + 60} {Y(.76)} L{X(.42) + 46} {Y(.76) - 150} M{X(.42) + 30} {Y(.76) - 150} H{X(.42) + 62}" stroke="#8A6A3E" stroke-width="9" stroke-linecap="round"/>'
    o += boxpop(sh, X(.3), Y(.14), '2016', '2016', fill='#5E6B78', size=48) + boxpop(sh, X(.7), Y(.14), 'AGE 87', '87', fill=RED, size=48)
    o += popin(caps(X(.5), Y(.25), 'BROKEN LEG', 40, INK), wt(sh, 'broke'), (X(.5), Y(.25)))
    return S(sh, o, 'push', 1.05)
@b
def _r10(sh):
    o = inn_scene(True, 1.0) + person(X(.36), Y(.8), P * .8, expr='worried', arms=((-54, -76), (54, -110)), **CARER) + person(X(.62), Y(.8), P * .8, expr='worried', flip=True, arms=((-54, -76), (54, -110)), **CARER)
    o += popin(sign(X(.5), Y(.16), 'ONLY IN PAIRS', size=46, fill=RED, col='#FFFFFF'), wt(sh, 'pairs'), (X(.5), Y(.16)))
    return S(sh, o, 'push', 1.05)
@b
def _r11(sh):
    ln = line(sh)
    s = 3.0
    hx, hy = X(.5), Y(.52)
    o = room('#8E7F6A', WOOD, Y(.9), wainscot=Y(.6)) + person(hx, feet_for(hy, s), s, talk=(ln['t0'], ln['t1']), expr='worried', **CAROLINE)
    o += say(X(.5), Y(.24), wrap(ln['text'], 18), 48, to=(hx, hy - 150), kf=appear(ln['t0']))
    o += label(sh, X(.5), Y(.68), 'Caroline Humphries,\nhis daughter', (X(.62), Y(.6)), .1)
    return S(sh, o, 'push', 1.05, o=(hx, hy))
@b
def _r12(sh):
    rings = ''.join(f'<circle cx="0" cy="0" r="{r}" fill="none" stroke="#8A6A3E" stroke-width="3"/>' for r in range(12, 90, 13))
    slice_ = g(X(.68), Y(.42), 1, f'<circle r="96" fill="#E2C38E" stroke="{INK}" stroke-width="{LW2}"/>{rings}')
    o = info_bg() + person(X(.32), FY, P, expr='determined', arms='point_r', **ARCH) + popin(slice_, .3, (X(.68), Y(.42)))
    o += label(sh, X(.4), Y(.13), 'Buildings archaeologist', (X(.34), Y(.42)), .3) + popin(caps(X(.68), Y(.6), 'TREE RINGS', 34, INK), wt(sh, 'tree'), (X(.68), Y(.6)))
    return S(sh, o, 'push', 1.05)
@b
def _r13(sh):
    t = wt(sh, '1495')
    o = info_bg() + caps(X(.5), Y(.14), 'THE LEGEND', 40, INK) + price_box(X(.5), Y(.22), '1145', fill='#5E6B78', size=60)
    o += G(f'<path d="M{X(.32)} {Y(.25)} L{X(.68)} {Y(.19)}" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>', draw(t, .3))
    o += G(arrow(X(.5), Y(.3), X(.5), Y(.42), RED, 40), wipe(t - .2, .3))
    o += caps(X(.5), Y(.48), 'THE TIMBERS', 40, INK) + boxpop(sh, X(.5), Y(.57), 'WINTER 1495-96', tt=t, fill=GREEN, size=56)
    return S(sh, o, 'push', 1.05)
@b
def _r14(sh):
    o = fill_bg('#4A3324') + logbook(X(.5), Y(.4), 640, 460, 'SITE RECORDS\n~~~~~~\n~~~~~~', '~~~~~~\n~~~~~~', size=36)
    o += popin(caps(X(.5), Y(.12), 'PAGAN CEMETERY?', 48, '#FFFFFF'), wt(sh, 'pagan'), (X(.5), Y(.12)))
    o += slam_stamp(sh, X(.5), Y(.42), 'NOT IN THE RECORDS', wt(sh, 'records'), size=44)
    return S(sh, o, 'push', 1.05)
@b
def _r15(sh):
    o = inn_scene(True) + ghosts(.2, 5) + boxpop(sh, X(.5), Y(.12), '20 GHOSTS?', 'twenty', fill='#5E6B78', size=46)
    o += boxpop(sh, X(.5), Y(.23), '350 YEARS YOUNGER', '350', fill=RED, size=46)
    return S(sh, o, 'push', 1.06)
@b
def _r16(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='point_r', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.18), 'FOLLOW FOR MORE', size=46, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.18)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
