"""Short: The Stanley Hotel (9:16). Legend framed as legend. Stephen King and F.O. Stanley are generic cast with name labels.
No film or novel characters or film imagery; the hotel is a generic white hotel with a red roof, no logo. The 1911 explosion is a small
puff of smoke at a closed door, nobody hurt on screen."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost')); sys.path.insert(0, os.path.join(_D, '..', 'lizzie-borden'))
from lizzie_shots import *
B.clear()

# ---------------------------------------------------------------- cast (model sheet)
STANLEY = dict(skin='peach', suit='grey', hair='bald', hair_col='white', beard='white', tie='#2B2C30', hat='bowler', hat_col='#4A4A4A')
MAID = dict(skin='white', suit='navy', hair='bun', hair_col='brown', tie=None, lapels=False, extras=wapron())
KING = dict(skin='peach', suit=('#6E5A3A', '#56462C'), hair='swoop', hair_col='black', glasses=True, tie=None, lapels=False)   # round glasses, brown jacket
WIFE = dict(skin='peach', suit='teal', hair='long', hair_col='dark', tie=None, lapels=False)
CLERK2 = dict(skin='white', suit='maroon', hair='side', hair_col='grey', tie='#2B2C30', shirt='#F4F1EA')
FLORA = dict(skin=GHOST_SKIN, suit=GHOST_SUIT, hair='bun', hair_col='#E4ECF0', tie=None, lapels=False)
WHITE, WHITE_D, ROOF = '#F4F1EA', '#D9D3C6', '#B23A30'


def hotel(x, y, s=1, night=False, lit=None, dark=False):
    """Generic grand white hotel: long four-storey block, red roof, central portico and cupola. (x, y) = base centre."""
    win_on, win_off = '#F2D98B', ('#2E3C5A' if night else '#7E95A6')
    o = [f'<rect x="-330" y="-300" width="660" height="300" fill="{WHITE}" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<rect x="250" y="-300" width="80" height="300" fill="{WHITE_D}"/>',
         f'<path d="M-350 -300 L-300 -350 H300 L350 -300 Z" fill="{ROOF}" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>',
         f'<rect x="-90" y="-390" width="180" height="90" fill="{WHITE}" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<path d="M-110 -390 L0 -440 L110 -390 Z" fill="{ROOF}" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>',
         f'<rect x="-18" y="-480" width="36" height="44" fill="{WHITE}" stroke="{INK}" stroke-width="3"/><path d="M-26 -480 L0 -508 L26 -480 Z" fill="{ROOF}" stroke="{INK}" stroke-width="3"/>']
    k = 0
    for row in range(4):
        wy = -280 + row * 70
        for col in range(10):
            wx = -306 + col * 62
            if row == 3 and -100 < wx < 70: continue
            on = (lit is not None and k == lit) or (night and lit is None and (row * 7 + col * 3) % 5 == 0)
            o.append(f'<rect x="{wx}" y="{wy}" width="32" height="46" fill="{win_on if on else win_off}" stroke="{INK}" stroke-width="2.2"/>')
            k += 1
    o.append(f'<rect x="-110" y="-90" width="220" height="16" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>')
    for px in (-100, -50, 30, 80):
        o.append(f'<rect x="{px}" y="-74" width="16" height="74" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>')
    o.append(door(-30, -74, 60, 74, '#6B452E'))
    if dark: o.append('<rect x="-360" y="-520" width="720" height="520" fill="#0E1630" opacity=".25"/>')
    return g(x, y, s, ''.join(o))


def estes(night=False, hz=None):
    return mountains(night=night, hz=hz) + ''.join(tree(X(fx_), (hz or Y(.64)) + 6, .8, night=night) for fx_ in (.06, .94))


def steam_car(x, y, s=1, driver=None):
    o = [f'<rect x="-140" y="-70" width="280" height="50" rx="10" fill="#3E5A48" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<path d="M-60 -70 V-120 H70 V-70" fill="none" stroke="{INK}" stroke-width="5"/><rect x="-70" y="-128" width="150" height="12" fill="#2B2B2E" stroke="{INK}" stroke-width="2.4"/>',
         f'<rect x="90" y="-110" width="40" height="44" rx="6" fill="#9C9EA2" stroke="{INK}" stroke-width="3"/>']
    for wx in (-90, 90):
        o.append(f'<circle cx="{wx}" cy="-18" r="34" fill="#2B2B2E" stroke="{INK}" stroke-width="3"/><circle cx="{wx}" cy="-18" r="12" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>')
    inner = ''.join(o)
    if driver: inner = driver + inner
    return g(x, y, s, inner)


def steam_puffs(x, y, t0, n=3):
    return ''.join(G(f'<path d="{blob(x + i * 34, y - i * 46, 30 + i * 6, 22 + i * 5, seed=i + 2)}" fill="#FFFFFF" stroke="{INK}" stroke-width="2.4" opacity=".9"/>',
                     [[0, {'o': 0, 's': .4}], [t0 + i * .35, {'o': 0, 's': .4}], [t0 + i * .35 + .3, {'o': .9, 's': 1}, 'o']], (x + i * 34, y - i * 46)) for i in range(n))


def hallway(dark=True, doors=('215', '217', '219'), hi=None):
    """Hotel corridor: striped wallpaper, red runner carpet, numbered doors with brass plates."""
    hz = Y(.7)
    o = [wall_paper('#4A4458' if dark else '#C9B89A', '#3A3448' if dark else '#A8966E'),
         f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#5E2A2A"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<path d="M{X(.3)} {H() + 50} L{X(.44)} {hz} H{X(.56)} L{X(.7)} {H() + 50} Z" fill="#8A3A36" stroke="{INK}" stroke-width="3"/>']
    n = len(doors)
    for i, num in enumerate(doors):
        cx = X(.5) if n == 1 else X(.18 + .64 * i / (n - 1))
        dw, dh = (200, 380) if n == 1 else (150, 300)
        o.append(f'<rect x="{cx - dw / 2 - 10}" y="{hz - dh - 10}" width="{dw + 20}" height="{dh + 10}" fill="#E9E1CF" stroke="{INK}" stroke-width="{LW2}"/>' + door(cx - dw / 2, hz - dh, dw, dh, '#6B452E'))
        o.append(f'<rect x="{cx - 44}" y="{hz - dh * .78 - 20}" width="88" height="40" rx="6" fill="{GOLD}" stroke="{INK}" stroke-width="2.6"/>' + caps(cx, hz - dh * .78, num, 30))
    if dark: o.append(overlay_dark(.22))
    return ''.join(o)


def piano(x, y, s=1):
    o = [f'<rect x="-150" y="-230" width="300" height="230" rx="8" fill="#2B2024" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<rect x="-130" y="-210" width="260" height="90" rx="4" fill="#3A2C30" stroke="{INK}" stroke-width="2.4"/>',
         f'<rect x="-170" y="-110" width="340" height="40" fill="#F8F6F0" stroke="{INK}" stroke-width="3"/>']
    o += [f'<path d="M{-170 + i * 17} -110 V-70" stroke="{INK}" stroke-width="1.4"/>' for i in range(1, 20)]
    o += [f'<rect x="{-164 + i * 17}" y="-110" width="9" height="24" fill="#161616"/>' for i in range(19) if i % 7 not in (2, 6)]
    o.append(f'<rect x="-150" y="-70" width="300" height="70" fill="#2B2024" stroke="{INK}" stroke-width="{LW2}"/>')
    o.append(f'<rect x="-90" y="-50" width="180" height="20" rx="6" fill="#5E3C29" stroke="{INK}" stroke-width="2.4"/>')
    return g(x, y, s, ''.join(o))


def note(x, y, s=1):
    return g(x, y, s, f'<path d="M0 0 V-60 L36 -70 V-12" fill="none" stroke="#F4F1EA" stroke-width="7" stroke-linejoin="round"/>'
                      f'<ellipse cx="-10" cy="2" rx="14" ry="10" fill="#F4F1EA" stroke="{INK}" stroke-width="2"/><ellipse cx="26" cy="-10" rx="14" ry="10" fill="#F4F1EA" stroke="{INK}" stroke-width="2"/>')


def suitcase(x, y, s=1, col='#8A5A3A'):
    return g(x, y, s, f'<rect x="-110" y="-120" width="220" height="120" rx="12" fill="{col}" stroke="{INK}" stroke-width="{LW2}"/>'
                      f'<path d="M-40 -120 V-146 H40 V-120" fill="none" stroke="{INK}" stroke-width="7"/><path d="M-110 -70 H110" stroke="#5E3C29" stroke-width="3"/>'
                      f'<rect x="-70" y="-128" width="20" height="16" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><rect x="50" y="-128" width="20" height="16" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>')


def shirt_fold(x, y, s=1, col='#DCE6F0'):
    return g(x, y, s, f'<rect x="-50" y="-22" width="100" height="44" rx="6" fill="{col}" stroke="{INK}" stroke-width="3"/><path d="M-14 -22 L0 -6 L14 -22" fill="none" stroke="{INK}" stroke-width="2.4"/>')


def key217(x, y, s=1):
    return g(x, y, s, f'<circle cx="-70" cy="0" r="26" fill="none" stroke="{GOLD}" stroke-width="12"/><circle cx="-70" cy="0" r="26" fill="none" stroke="{INK}" stroke-width="2"/>'
                      f'<rect x="-46" y="-7" width="120" height="14" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><rect x="50" y="7" width="12" height="18" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>'
                      f'<path d="M-96 0 L-140 34" stroke="{INK}" stroke-width="3"/><rect x="-220" y="20" width="110" height="70" rx="10" fill="#A8343A" stroke="{INK}" stroke-width="3"/>'
                      + caps(-165, 56, '217', 40, '#FFFFFF'))


def lobby(night=True):
    hz = Y(.7)
    o = [fill_bg('#3E3A52' if night else '#E4D4B0'), f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>',
         f'<path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>']
    for cx in (X(.12), X(.88)):
        o.append(f'<rect x="{cx - 22}" y="-20" width="44" height="{hz + 20}" fill="#EDE6D6" stroke="{INK}" stroke-width="{LW2}"/>')
    o.append(f'<path d="M{X(.3)} {Y(.08)} H{X(.7)}" stroke="{GOLD}" stroke-width="4"/>')
    for i in range(5):
        cx = X(.3 + i * .1)
        o.append(f'<path d="M{cx} {Y(.08)} V{Y(.12)}" stroke="{INK}" stroke-width="2"/><circle cx="{cx}" cy="{Y(.13)}" r="10" fill="{"#F2D98B" if not night or i == 2 else "#8A8470"}" stroke="{INK}" stroke-width="2"/>')
    if night: o.append(overlay_dark(.2))
    return ''.join(o)


def key_board(x, y, n=12, gone=None):
    o = [f'<rect x="{x - 150}" y="{y}" width="300" height="160" fill="{WOOD_D}" stroke="{INK}" stroke-width="{LW2}"/>']
    for i in range(n):
        r, c = divmod(i, 6)
        kx, ky = x - 125 + c * 50, y + 30 + r * 70
        o.append(f'<circle cx="{kx}" cy="{ky}" r="5" fill="{GOLD}"/>')
        if i != gone: o.append(f'<path d="M{kx} {ky} V{ky + 30}" stroke="{GOLD}" stroke-width="5"/><rect x="{kx - 9}" y="{ky + 26}" width="18" height="16" fill="#A8343A" stroke="{INK}" stroke-width="1.6"/>')
    return ''.join(o)


def typewriter(x, y, s=1):
    return g(x, y, s, f'<path d="M-120 0 L-100 -80 H100 L120 0 Z" fill="#3E5A48" stroke="{INK}" stroke-width="{LW2}"/>'
                      f'<rect x="-80" y="-150" width="160" height="80" fill="#FBFAF6" stroke="{INK}" stroke-width="3"/><rect x="-110" y="-96" width="220" height="18" rx="8" fill="#2B2B2E" stroke="{INK}" stroke-width="2.4"/>'
                      + ''.join(f'<circle cx="{-80 + c * 32}" cy="{-50 + r * 22}" r="8" fill="#F4F1EA" stroke="{INK}" stroke-width="2"/>' for r in range(2) for c in range(6))
                      + ''.join(f'<path d="M-60 {-136 + i * 14} H{40 - (30 if i == 3 else 0)}" stroke="#555" stroke-width="2.4"/>' for i in range(4)))


def book(x, y, s=1, t='THE SHINING', yr='1977'):
    return g(x, y, s, f'<rect x="-110" y="-160" width="220" height="320" rx="6" fill="#2F3D5C" stroke="{INK}" stroke-width="{LW2}"/>'
                      f'<rect x="-110" y="-160" width="26" height="320" fill="#232E47" stroke="{INK}" stroke-width="3"/>'
                      + caps(13, -60, t.replace(' ', '\n'), 36, '#F2D98B') + f'<path d="M-50 40 H76" stroke="#F2D98B" stroke-width="3"/>' + caps(13, 90, 'A NOVEL', 22, '#F4F1EA'))


def film_reel(x, y, s=1):
    return g(x, y, s, f'<circle r="110" fill="#6E7378" stroke="{INK}" stroke-width="{LW2}"/><circle r="22" fill="#2B2B2E" stroke="{INK}" stroke-width="3"/>'
                      + ''.join(f'<circle cx="{62 * math.cos(a):.0f}" cy="{62 * math.sin(a):.0f}" r="26" fill="#2B2B2E" stroke="{INK}" stroke-width="3"/>' for a in [i * math.pi / 3 for i in range(6)])
                      + f'<path d="M90 60 Q170 120 230 80" fill="none" stroke="#2B2B2E" stroke-width="22"/>')


def hose_cloud(cx, cy, w, h, t0):
    inner = (hallway_mini(cx, cy, w, h)
             + G(f'<path d="M{cx + w * .06} {cy - h * .02} q20 30 0 50 t10 60 t50 30" fill="none" stroke="#C0392F" stroke-width="12" stroke-linecap="round"/>'
                 f'<circle cx="{cx + w * .16}" cy="{cy + h * .3}" r="12" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>', fade(t0 + .3, .5)))
    return thought(cx, cy, w, h, inner, trail=(cx - 40, cy + h * .7), kf=pop(t0, .3))


def hallway_mini(cx, cy, w, h):
    """Corridor in perspective inside the dream cloud, a small boy running toward us."""
    x0, x1, y0, y1 = cx - w * .32, cx + w * .32, cy - h * .26, cy + h * .26
    vx0, vx1, vy0, vy1 = cx - w * .08, cx + w * .08, cy - h * .08, cy + h * .04
    o = (f'<path d="M{x0} {y0} L{vx0} {vy0} V{vy1} L{x0} {y1} Z" fill="#B9A98A" stroke="{INK}" stroke-width="2.4"/>'
         f'<path d="M{x1} {y0} L{vx1} {vy0} V{vy1} L{x1} {y1} Z" fill="#B9A98A" stroke="{INK}" stroke-width="2.4"/>'
         f'<path d="M{x0} {y1} L{vx0} {vy1} H{vx1} L{x1} {y1} Z" fill="#8A3A36" stroke="{INK}" stroke-width="2.4"/>'
         f'<rect x="{vx0}" y="{vy0}" width="{vx1 - vx0}" height="{vy1 - vy0}" fill="#2B2B2E"/>')
    o += person(cx - w * .12, cy + h * .22, .32, expr='surprised', arms='up', stance='walk', skin='peach', suit='blue', hair='curly', hair_col='brown', tie=None, lapels=False)
    return o


def plaque_door(cx, y, t):
    return sign(cx, y, t, size=26, fill=GOLD)


def guests_line(y, n=4, s=None):
    s = s or P * .75
    cols = ['olive', 'navy', 'pink', 'teal', 'orange']; hairs = ['curly', 'side', 'long', 'swoop', 'bun']
    return ''.join(person(X(.12 + i * .2), y, s, skin='white', suit=cols[i % 5], hair=hairs[i % 5], hair_col=['brown', 'black', 'blonde', 'auburn', 'grey'][i % 5],
                          tie=None, lapels=False, expr='grin', arms='hold', extras='') for i in range(n))


# ---------------------------------------------------------------- shots
@b
def _h01(sh):
    o = estes(night=True) + hotel(X(.5), Y(.66), .98, night=True, lit=13)
    o += boxpop(sh, X(.5), Y(.16), 'ALMOST EMPTY', 'empty', fill='#6B4A7A', size=46)
    return S(sh, o, 'pull')
@b
def _h02(sh):
    o = estes() + cloud(X(.25), Y(.12), .9) + cloud(X(.75), Y(.2), .7)
    o += boxpop(sh, X(.5), Y(.3), '1903', '1903', size=52)
    return t_place(sh, o, 'Estes Park, Colorado.')
@b
def _h03(sh):
    o = estes() + steam_car(X(.5), FY + 10, 1.25, driver=person(-20, -60, 1.0, expr='happy', look=4, **STANLEY))
    o += steam_puffs(X(.74), FY - 140, .6)
    o += label(sh, X(.5), Y(.18), 'F.O. Stanley', (X(.48), Y(.34)), wt(sh, 'F.O.'))
    o += boxpop(sh, X(.5), Y(.08), 'STEAM CAR MAKER', 'Steam', fill=GREEN, size=38)
    return S(sh, o, 'push')
@b
def _h04(sh):
    tt = wt(sh, 'opened')
    o = estes() + G(hotel(X(.5), Y(.66), .98), [[0, {'sy': 0}], [tt - .2, {'sy': 0}], [tt + .9, {'sy': 1}, 'b']], (X(.5), Y(.66)))
    o += boxpop(sh, X(.5), Y(.16), '1909', '1909', size=56); fx('whoosh', sh, tt)
    return S(sh, o, 'push', 1.05)
@b
def _h05(sh):
    tb = wt(sh, 'gas')
    o = hallway(True, ('217',)) + person(X(.24), FY + 60, P * .9, expr='neutral', arms='hold', **MAID)
    o += G(f'<path d="{blob(X(.5), Y(.42), 150, 110, seed=5, n=11, jit=.4)}" fill="#E9E4DA" stroke="{INK}" stroke-width="3" opacity=".9"/>', [[0, {'o': 0, 's': .3}], [tb, {'o': 0, 's': .3}], [tb + .35, {'o': .95, 's': 1}, 'o'], [tb + 1.6, {'o': .95}], [tb + 2.4, {'o': 0}]], (X(.5), Y(.42)))
    fx('boom', sh, tb, .5)
    o += label(sh, X(.3), Y(.14), 'Elizabeth Wilson,\nchambermaid', (X(.24), Y(.36)), wt(sh, 'maid'))
    o += boxpop(sh, X(.74), Y(.14), '1911', '1911', size=46)
    o += boxpop(sh, X(.62), Y(.64), 'SHE SURVIVED', 'survived', fill=GREEN, size=40)
    return S(sh, o, 'push')
@b
def _h06(sh):
    t0 = line(sh)['t0']
    o = hallway(True, ('217',)) + f'<rect x="-200" y="{Y(.7)}" width="{W() + 400}" height="{H()}" fill="#5E2A2A" opacity=".0"/>'
    o += suitcase(X(.5), FY + 10, 1.6)
    for i, col in enumerate(('#DCE6F0', '#F2D98B', '#C66B86')):
        tt = .5 + i * .4
        o += G(shirt_fold(X(.5), FY - 140, 1.3, col), [[0, {'ty': -260, 'o': 0}], [tt, {'ty': -260, 'o': 0}], [tt + .05, {'o': 1}], [tt + .45, {'ty': 0}, 'o'], [tt + .5, {'o': 0}, 'h']]); fx('pop', sh, tt + .4, .3)
    o += G(f'<g opacity=".55">{person(X(.84), FY + 40, P * .8, expr="smug", flip=True, **dict(MAID, skin=GHOST_SKIN, suit=GHOST_SUIT))}</g>', fade(.2, .6))
    o += gbub(sh, X(.5), Y(.3), 'basically:\nCheck out.', tail=(X(.76), Y(.42)), t0=wt(sh, 'packs'), size=46)
    return S(sh, o, 'push')
@b
def _h07(sh):
    o = wall_paper('#3E3A52', '#2E2A42') + f'<rect x="-200" y="{Y(.7)}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/><path d="M-200 {Y(.7)} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
    o += piano(X(.5), FY + 10, 1.3) + overlay_dark(.18)
    for i, (nx, ny) in enumerate(((.3, .4), (.6, .34), (.42, .26), (.7, .22))):
        tt = .4 + i * .5
        o += G(note(X(nx), Y(ny), 1.1), [[0, {'o': 0, 'ty': 30}], [tt, {'o': 0, 'ty': 30}], [tt + .4, {'o': 1, 'ty': 0}, 'o']]); fx('ding', sh, tt, .18)
    o += label(sh, X(.5), Y(.12), "Flora Stanley's piano", (X(.5), Y(.44)), wt(sh, 'Flora'))
    return S(sh, o, 'push', 1.07)
@b
def _h08(sh):
    o = lobby(True) + key_board(X(.5), Y(.18)) + person(X(.5), FY - 50, P * .8, expr='happy', **CLERK2) + desk(X(.5), FY - 70, 560, 220)
    o += person(X(.2), FY + 110, P * .95, expr='happy', look=4, arms='hold', **KING) + person(X(.82), FY + 110, P * .9, expr='happy', look=-4, flip=True, **WIFE)
    o += suitcase(X(.33), FY + 120, .6)
    o += label(sh, X(.26), Y(.34), 'Stephen King', (X(.2), Y(.5)), wt(sh, 'writer'))
    o += popin(calendar(X(.76), Y(.36), 'SEPT 1974', w=200), wt(sh, 'September'), (X(.76), Y(.36)))
    return S(sh, o, 'push', 1.05)
@b
def _h09(sh):
    return close(sh, dict(KING, expr='talk'), lobby(True), s=2.8)
@b
def _h10(sh):
    o = lobby(True) + key_board(X(.5), Y(.2), gone=4) + desk(X(.5), FY - 70, 560, 220)
    o += popin(key217(X(.62), Y(.6), 1.2), wt(sh, '217'), (X(.56), Y(.6)))
    o += popin(sign(X(.5), Y(.44), 'CLOSING FOR\nWINTER', size=40, fill='#F4F1EA'), wt(sh, 'closed'), (X(.5), Y(.44))); fx('pop', sh, wt(sh, 'closed'))
    o += boxpop(sh, X(.5), Y(.12), 'ROOM 217', '217', fill=RED, size=48)
    return S(sh, o, 'push')
@b
def _h11(sh):
    o = bedroom(True) + hose_cloud(X(.5), Y(.32), 560, 400, .2)
    return S(sh, o, 'push', 1.05)
@b
def _h12(sh):
    tb, ty = wt(sh, 'book'), wt(sh, '1977')
    o = fill_bg('#E4D4B0') + f'<rect x="-200" y="{Y(.66)}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/><path d="M-200 {Y(.66)} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
    o += window(X(.1), Y(.1), 260, 220, 'sky')
    o += G(typewriter(X(.5), Y(.62), 1.5), [[0, {'o': 1}], [tb - .2, {'o': 1}], [tb, {'o': 0}]])
    o += G(book(X(.5), Y(.46), 1.15), pop(tb)); fx('ding', sh, tb)
    o += boxpop(sh, X(.5), Y(.76), '1977', tt=ty, size=52)
    return S(sh, o, 'push')
@b
def _h13(sh):
    o = info_bg() + film_reel(X(.44), Y(.29), .95) + boxpop(sh, X(.5), Y(.1), '1980 MOVIE', '1980', size=46)
    tn = wt(sh, 'Not')
    o += G(f'<rect x="{X(.08)}" y="{Y(.39)}" width="{X(.84)}" height="{Y(.1)}" rx="12" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/>', fade(tn, .1))
    o += slam_stamp(sh, X(.5), Y(.44), 'NOT FILMED HERE', tn, size=46, rot=-4)
    o += person(X(.34), FY + 90, P * 1.0, expr='angry', arms='cross', **KING)
    o += gbub(sh, X(.72), Y(.56), 'basically:\nNot a fan.', tail=(X(.44), Y(.6)), t0=wt(sh, 'loathed'), size=42)
    return S(sh, o, 'push')
@b
def _h14(sh):
    o = hallway(False, ('217',)) + plaque_door(X(.5), Y(.14), 'STEPHEN KING SUITE')
    o += guests_line(FY + 110, 4)
    o += boxpop(sh, X(.5), Y(.46), 'PAY EXTRA', 'extra', fill=GREEN, size=44)
    return S(sh, o, 'pan')
@b
def _h16(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='shrug', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    o += popin(key217(X(.62), Y(.3), .8), wt(sh, 'Skip'), (X(.6), Y(.3)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
