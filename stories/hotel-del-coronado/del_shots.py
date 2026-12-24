"""Short: Hotel del Coronado and Kate Morgan (9:16). Legend framed as legend. Her death is said once; the staircase is shown empty at
dawn, no body, no weapon. Generic white beach hotel with red turret roofs, no logo. Kate, Alan May and the 2021 writer are generic cast."""
import sys, os, math
_D = os.path.dirname(os.path.abspath(__file__))
for p in ('greenbrier-ghost', 'lizzie-borden', 'stanley-hotel', 'queen-mary'): sys.path.insert(0, os.path.join(_D, '..', p))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib'))
from lizzie_shots import *
from stanley_shots import lobby, suitcase, key_board, hallway
from queen_shots import sea, palm
B.clear()

KATE = dict(skin='peach', suit=('#2B2C30', '#1D1E21'), hair='bun', hair_col='dark', tie=None, lapels=False, extras=hicollar('#F4F1EA'))
KATE_GHOST = dict(skin=GHOST_SKIN, suit=('#3A3F4A', '#2C3038'), hair='bun', hair_col='#C9D3DA', tie=None, lapels=False)
DESK = dict(skin='white', suit='maroon', hair='side', hair_col='grey', moustache='grey', tie='#2B2C30')
MAY = dict(skin='white', suit='navy', hair='side', hair_col='grey', glasses=True, tie='#C0392F')
WRITER = dict(skin='white', suit='blue', hair='swoop', hair_col='brown', tie=None, lapels=False)
WHITE, ROOF = '#F6F2E8', '#C0453A'


def turret(x, y, w, h, roof_h):
    return (f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="{WHITE}" stroke="{INK}" stroke-width="{LW2}"/>'
            f'<path d="M{x - w / 2 - 14} {y - h} L{x} {y - h - roof_h} L{x + w / 2 + 14} {y - h} Z" fill="{ROOF}" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>'
            f'<path d="M{x} {y - h - roof_h} V{y - h - roof_h - 26}" stroke="{INK}" stroke-width="3"/>')


def hotel_del(x, y, s=1, night=False):
    """Generic Victorian beach resort: long white wings, red roofs, one big round-topped tower. (x, y) = base centre."""
    win_on, win_off = '#F2D98B', ('#2E3C5A' if night else '#7E95A6')
    o = [f'<rect x="-340" y="-210" width="680" height="210" fill="{WHITE}" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<path d="M-360 -210 L-320 -260 H320 L360 -210 Z" fill="{ROOF}" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>']
    o.append(turret(-250, -200, 90, 110, 90) + turret(250, -200, 90, 110, 90))
    o.append(f'<rect x="-90" y="-330" width="180" height="330" fill="{WHITE}" stroke="{INK}" stroke-width="{LW2}"/>'
             f'<path d="M-112 -330 Q0 -470 112 -330 Z" fill="{ROOF}" stroke="{INK}" stroke-width="{LW2}"/>'
             f'<rect x="-16" y="-450" width="32" height="40" fill="{WHITE}" stroke="{INK}" stroke-width="3"/><path d="M-24 -450 L0 -478 L24 -450 Z" fill="{ROOF}" stroke="{INK}" stroke-width="3"/>')
    k = 0
    for row in range(3):
        for col in range(14):
            wx = -322 + col * 47
            if -100 < wx < 90: continue
            on = night and (row * 5 + col * 3) % 4 == 0
            o.append(f'<rect x="{wx}" y="{-190 + row * 62}" width="24" height="38" fill="{win_on if on else win_off}" stroke="{INK}" stroke-width="2"/>')
    for row in range(4):
        o.append(f'<rect x="-50" y="{-300 + row * 64}" width="26" height="40" fill="{win_off}" stroke="{INK}" stroke-width="2"/><rect x="24" y="{-300 + row * 64}" width="26" height="40" fill="{win_on if night and row == 1 else win_off}" stroke="{INK}" stroke-width="2"/>')
    o.append(door(-30, -70, 60, 70, '#6B452E'))
    return g(x, y, s, ''.join(o))


def beach(night=False, dusk=False, hz=None):
    hz = hz or Y(.5)
    sky_c = NIGHT_SKY if night else ('#E7A97E' if dusk else '#A9D3EA')
    o = fill_bg(sky_c) + (stars(40) + moon(X(.8), Y(.1), 34) if night else '')
    o += sea(hz, night)
    o += f'<path d="M-200 {Y(.66)} Q{X(.5)} {Y(.62)} {W() + 200} {Y(.68)} V{H() + 200} H-200 Z" fill="{"#8C8570" if night else "#E9D7A8"}" stroke="{INK}" stroke-width="3"/>'
    return o


def resort(night=False, dusk=False):
    o = beach(night, dusk, Y(.56))
    o += hotel_del(X(.5), Y(.64), .95, night) + palm(X(.08), Y(.76), .9) + palm(X(.92), Y(.78), .8)
    return o


def stairs_beach(dawn=True):
    """Outside wooden staircase down to the sand, empty."""
    o = beach(False, dawn, Y(.42))
    o += f'<rect x="-200" y="{Y(.08)}" width="{X(.42) + 200}" height="{Y(.4)}" fill="{WHITE}" stroke="{INK}" stroke-width="{LW2}"/>'
    for i in range(9):
        x0, y0 = X(.1) + i * 46, Y(.48) + i * 26
        o += f'<rect x="{x0}" y="{y0}" width="70" height="14" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/>'
    o += f'<path d="M{X(.08)} {Y(.4)} L{X(.68)} {Y(.74)}" stroke="{WOOD_D}" stroke-width="10" stroke-linecap="round"/>'
    o += ''.join(f'<path d="M{X(.08) + i * 92} {Y(.4) + i * 52} V{Y(.48) + i * 52}" stroke="{WOOD_D}" stroke-width="6"/>' for i in range(7))
    if dawn: o += f'<rect x="-200" y="-200" width="{W() + 400}" height="{H() + 400}" fill="#E7A97E" opacity=".15"/>'
    return o


def register(x, y, s=1, t='Lottie A. Bernard\nDetroit'):
    o = (f'<path d="M-180 0 L-170 -150 H170 L180 0 Z" fill="#FBF8F0" stroke="{INK}" stroke-width="{LW2}"/><path d="M0 -150 V0" stroke="{INK}" stroke-width="2.4"/>'
         + ''.join(f'<path d="M-160 {-126 + i * 22} H-20 M20 {-126 + i * 22} H160" stroke="#B9B2A2" stroke-width="2"/>' for i in range(6)))
    return g(x, y, s, o) + text(x + 90 * s, y - 80 * s, t, 26 * s, SCRIPT, '#2F3D5C')


def tv(x, y, s=1, on_t=None):
    o = g(x, y, s, f'<rect x="-80" y="-120" width="160" height="110" rx="10" fill="#2B2C30" stroke="{INK}" stroke-width="3"/><rect x="-66" y="-108" width="132" height="86" rx="6" fill="#1A1D22"/>'
                   f'<path d="M-40 0 L-50 20 M40 0 L50 20" stroke="{INK}" stroke-width="5"/>')
    if on_t is not None:
        o += G(g(x, y, s, '<rect x="-66" y="-108" width="132" height="86" rx="6" fill="#BFE6FF"/>' + ''.join(f'<path d="M-60 {-100 + i * 12} H60" stroke="#8FB6D0" stroke-width="3"/>' for i in range(7))), appear(on_t))
    return o


def room_3327(night=True):
    hz = Y(.72)
    o = [wall_paper('#3E4A63', '#33405A'), f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#4E3121"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>',
         window(X(.56), Y(.2), 220, 240, 'night'), bed(X(.4), hz + 30, 420, '#A8343A')]
    if night: o.append(overlay_dark(.25))
    return ''.join(o)


def ceiling_fan(x, y, s=1, spin_t=None):
    blades = ''.join(f'<ellipse cx="{70 * math.cos(a):.0f}" cy="{14 * math.sin(a):.0f}" rx="66" ry="12" fill="#6B452E" stroke="{INK}" stroke-width="2.4" transform="rotate({math.degrees(a) * .0:.0f})"/>' for a in (0, math.pi))
    body = f'<path d="M0 -80 V-14" stroke="{INK}" stroke-width="6"/><ellipse cx="0" cy="0" rx="26" ry="14" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/>'
    spin = G(f'<g transform="translate({x} {y}) scale({s})">' + f'<ellipse cx="0" cy="4" rx="140" ry="16" fill="#6B452E" stroke="{INK}" stroke-width="2.4"/>' + '</g>', [[0, {'sx': 1}]] + ([[spin_t + k * .15, {'sx': (1 if k % 2 == 0 else -.2)}, 'io'] for k in range(1, 20)] if spin_t is not None else []), (x, y))
    return spin + g(x, y, s, body)


# ================================================================= shots
@b
def _k01(sh):
    st, en, d = span(sh)
    o = resort(dusk=True) + G(person(X(.3), Y(.74), P * .8, expr='neutral', walk=(0, d * .7), **dict(KATE, extras=hicollar('#F4F1EA') + '<rect x="40" y="-90" width="60" height="44" rx="6" fill="#3A2C24" stroke="#161616" stroke-width="3"/>')),
                              [[0, {'tx': -140}], [d * .7, {'tx': 60}, 'l']])
    o += boxpop(sh, X(.5), Y(.13), '1892', '1892', size=52)
    o += popin(sign(X(.5), Y(.24), 'CHECKED OUT?', size=34, fill='#5B4A7A', col='#FFFFFF'), wt(sh, 'never'), (X(.5), Y(.24)))
    fx('whoosh', sh)
    return S(sh, o, 'push', 1.06)
@b
def _k02(sh): return t_place(sh, resort(), 'Coronado, California.')
@b
def _k03(sh):
    o = lobby(False) + key_board(X(.72), Y(.16), 12, 3) + person(X(.72), Y(.4) + 196 * P * .95, P * .95, expr='happy', look=-5, **DESK) + table(X(.6), Y(.6), 480)
    o += person(X(.2), FY + 70, P, expr='neutral', look=5, **KATE)
    o += popin(register(X(.46), Y(.6), .7), .3, (X(.46), Y(.55)))
    o += boxpop(sh, X(.5), Y(.13), 'ROOM 302', '302', fill='#2F4A6B', size=46)
    o += label(sh, X(.3), Y(.25), 'Lottie A. Bernard?', (X(.2), FY + 70 - 290 * P), .6)
    return S(sh, o, 'push')
@b
def _k04(sh):
    t = wt(sh, 'never')
    o = lobby(True) + window(X(.4), Y(.16), 260, 280, 'dusk') + person(X(.5), FY + 50, P * 1.05, expr='worried', look=-4, **KATE)
    o += clock(X(.82), Y(.2), 56, 5, 0)
    o += gbub(sh, X(.5), Y(.13), 'basically:\nanyone here for me?', t0=.3)
    return S(sh, o, 'push')
@b
def _k05(sh):
    o = stairs_beach(True) + boxpop(sh, X(.5), Y(.13), '5 DAYS LATER', 'Five', fill='#5E6B78', size=46)
    fx('boom', sh, wt(sh, 'found'), .35)
    return S(sh, o, cam=pull(span(sh)[2], 1.3, dur=3))
@b
def _k06(sh):
    o = fill_bg('#4A3324') + newspaper(X(.5), Y(.42), 600, 700, 'WHO IS THE\nBEAUTIFUL\nSTRANGER?', 'no one knew her name', '', rot=-2, masthead='SAN DIEGO, 1892')
    fx('paper', sh, .1, .8)
    return S(sh, o, cam=push(span(sh)[2], 1.1), o=(X(.5), Y(.3)))
@b
def _k07(sh):
    o = stage(X(.5), FY) + G(person(X(.5), FY, P * 1.2, expr='sad', **KATE), fade(0, .35))
    o += label(sh, X(.5), Y(.12), 'Kate Morgan', (X(.5), FY - 290 * P * 1.2), .3)
    o += boxpop(sh, X(.2), Y(.62), 'MARRIED', 'married', fill='#6B4A7A', size=38) + boxpop(sh, X(.8), Y(.62), 'IOWA', 'Iowa', fill='#2F4A6B', size=42)
    fx('boom', sh, 0, .4)
    return S(sh, o, 'push')
@b
def _k08(sh):
    t1, t2 = wt(sh, 'verdict'), wt(sh, '1980s')
    o = fill_bg('#3A3448') + popin(document(X(.3), Y(.4), 280, 360, 'VERDICT', 6, rot=-4, stamp='OWN HAND', stamp_col='#5E6B78'), t1, (X(.3), Y(.4)))
    o += G(person(X(.72), FY + 40, P, expr='determined', arms='point_l', **MAY), fade(t2 - .1, .3))
    o += boxpop(sh, X(.72), Y(.14), '1980s', tt=t2, fill='#5E6B78', size=46)
    o += G(label(sh, X(.72), Y(.26), 'Alan May, lawyer', (X(.72), FY + 40 - 290 * P), t2 + .2), appear(t2))
    o += gbub(sh, X(.38), Y(.7), 'MURDER?', t0=wt(sh, 'murder'), size=52)
    return S(sh, o, 'push')
@b
def _k09(sh):
    t = wt(sh, '3327')
    o = hallway(True, ('3327',))
    o += G(f'<rect x="{X(.5) - 80}" y="{Y(.12)}" width="160" height="70" rx="8" fill="#F2EBD0" stroke="{INK}" stroke-width="3"/>' + caps(X(.5), Y(.12) + 35, '302', 44), [[0, {'o': 1}], [t - .2, {'o': 1}], [t, {'o': 0}]])
    o += G(f'<path d="M{X(.5) - 90} {Y(.12) + 35} H{X(.5) + 90}" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>', [[0, {'o': 0}], [t - .9, {'o': 0}], [t - .6, {'o': 1}], [t - .2, {'o': 1}], [t, {'o': 0}]])
    o += boxpop(sh, X(.5), Y(.66), 'ROOM 3327', tt=t, fill='#2F4A6B', size=48)
    return S(sh, o, cam=push(span(sh)[2], 1.08), o=(X(.5), Y(.4)))
@b
def _k10(sh):
    t1, t2, t3 = wt(sh, 'flicker'), wt(sh, 'TV'), wt(sh, 'cold')
    o = room_3327() + tv(X(.82), Y(.72) - 90, 1.1, t2) + f'<rect x="{X(.82) - 70}" y="{Y(.72) - 90}" width="140" height="90" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>'
    o += G(overlay_dark(.5), [[t1, {'o': 0}]] + [[t1 + k * .12, {'o': (k % 2) * 1.0}, 'h'] for k in range(1, 7)] + [[t1 + .9, {'o': 0}, 'h']])
    for i in range(3):
        y = Y(.3 + i * .08)
        o += G(f'<path d="M{X(.1)} {y} q60 -24 120 0 t120 0" stroke="#DDEBF4" stroke-width="5" fill="none" opacity=".7"/>', [[0, {'o': 0, 'tx': -60}], [t3 + i * .15, {'o': 0, 'tx': -60}], [t3 + i * .15 + .6, {'o': .8, 'tx': 60}, 'o']])
    fx('click', sh, t1, .4); fx('whoosh', sh, t3, .3)
    return S(sh, o, 'push')
@b
def _k11(sh):
    t = wt(sh, 'initials')
    o = ceiling_room(True) + G(text(X(.5), Y(.2), 'K M', 110, SCRIPT, '#DDEBF4', extra=';opacity:.6'), fade(t, .8))
    o += person(X(.5), FY + 60, P * 1.05, expr='shocked', skin='white', suit='teal', hair='buzz', hair_col='dark', tie=None, lapels=False)
    return S(sh, o, cam=push(span(sh)[2], 1.08), o=(X(.5), Y(.2)))
@b
def _k12(sh):
    t = wt(sh, 'woman')
    o = beach(True, hz=Y(.5)) + G(person(X(.6), Y(.74), P * .9, expr='sad', **KATE_GHOST), [[0, {'o': 0}], [t, {'o': 0}], [t + .8, {'o': .55}]])
    o += boxpop(sh, X(.5), Y(.14), 'A WOMAN IN BLACK', 'woman', fill='#2B2C30', size=40)
    return S(sh, o, 'pan')
@b
def _k13(sh):
    o = room_3327(False) + boxpop(sh, X(.5), Y(.13), '2021', '2021', size=50)
    o += person(X(.3), FY + 60, P, expr='closed', **WRITER)
    o += label(sh, X(.74), Y(.44), 'a writer', (X(.38), Y(.52)), .5)
    o += popin(sign(X(.5), Y(.25), 'NOTHING.', size=44, fill='#F2EBD0'), wt(sh, 'Nothing'), (X(.5), Y(.25)))
    return S(sh, o, 'push')
@b
def _k14(sh):
    t = wt(sh, 'fan')
    o = room_3327(False) + ceiling_fan(X(.5), Y(.14), 1.1, t)
    o += person(X(.76), FY + 60, P, expr='shocked', look=-6, **dict(WRITER, extras='<rect x="40" y="-90" width="60" height="44" rx="6" fill="#8A3F2A" stroke="#161616" stroke-width="3"/>'))
    o += popin(ghost_marks(X(.3), Y(.3), 'whirrr...', 48), t + .2, (X(.3), Y(.3)))
    fx('whoosh', sh, t, .4)
    return S(sh, o, 'push')
@b
def _k16(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='shrug', talk=(ln['t0'], ln['t1']))
    o += popin(booking_card(X(.5), Y(.14), 'ROOM 3327\nSTILL BOOKED', 1.3), .2, (X(.5), Y(.14)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
