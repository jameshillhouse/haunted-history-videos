"""Lizzie Borden (1892-1893). One builder per shot id. Violence is never shown: no bodies, no weapons in use, no blood.
Only closed doors, clocks, rooms, objects and faces. Reuses the Greenbrier long video's helper props (courtroom, stamps, boxes)."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost'))
from greenbrier_shots import *
B.clear()   # keep the helpers, drop Greenbrier's shot builders

# ---------------------------------------------------------------- cast (model sheet)
def hicollar(col='#F4F1EA'): return f'<path d="M-14 -154 Q0 -140 14 -154 L12 -140 Q0 -130 -12 -140 Z" fill="{col}" stroke="#161616" stroke-width="2"/><circle cx="0" cy="-138" r="4" fill="{GOLD}" stroke="#161616" stroke-width="1.4"/>'
def wapron(): return '<path d="M-26 -136 H26 L32 -54 H-32 Z" fill="#F4F1EA" stroke="#161616" stroke-width="3"/>'
def watch_chain(): return f'<path d="M-30 -104 Q-10 -94 8 -104" stroke="{GOLD}" stroke-width="3" fill="none"/>'
def badge2(): return f'<circle cx="20" cy="-128" r="8" fill="{GOLD}" stroke="#161616" stroke-width="1.6"/>'

LIZZIE = dict(skin='peach', suit=('#6B3A5A', '#542C47'), hair='bun', hair_col='auburn', tie=None, lapels=False, extras=hicollar())
LIZZIE_BLACK = dict(LIZZIE, suit=('#26262B', '#18181C'), extras=hicollar('#FFFFFF'))
ANDREW = dict(skin='peach', suit='black', hair='bald', hair_col='white', beard='white', tie='#2B2C30', extras=watch_chain())
ABBY = dict(skin='peach', suit=('#5C6E8A', '#4A5A72'), hair='bun', hair_col='grey', tie=None, lapels=False, extras=hicollar('#EDE6D6'))
EMMA = dict(skin='peach', suit=('#3E5A48', '#2F4637'), hair='bun', hair_col='dark', glasses=True, tie=None, lapels=False, extras=hicollar())
BRIDGET = dict(skin='white', suit='teal', hair='bun', hair_col='auburn', tie=None, lapels=False, extras=wapron())
MORSE = dict(skin='white', suit='brown', hair='side', hair_col='grey', moustache='grey', hat='bowler', hat_col='#3A2C24', tie='#2B2C30')
OFFICER = dict(skin='white', suit='navy', hair='none', hat='cap', hat_col='#232E47', tie=None, lapels=False, extras=badge2())
CLERK = dict(skin='white', suit='labcoat', hair='side', hair_col='brown', glasses=True, tie='#2F3D5C')
ALICE = dict(skin='white', suit='pink', hair='bun', hair_col='brown', tie=None, lapels=False, extras=hicollar())
SEAMSTRESS = dict(skin='white', suit='olive', hair='bun', hair_col='black', tie=None, lapels=False)
KNOWLTON = dict(skin='white', suit='black', hair='side', hair_col='dark', moustache='dark', tie='#C0392F')
GOVERNOR = dict(skin='white', suit='grey', hair='bald', hair_col='grey', beard='grey', tie='#2B2C30')
BLAISDELL = dict(skin='white', suit='black', hair='bald', hair_col='white', beard='white', glasses=True, tie=None)
JUDGES = [dict(JUDGE), dict(JUDGE, moustache=None, beard='grey', glasses=False), dict(JUDGE, hair='side', hair_col='grey', glasses=False)]
OWNER = dict(skin='white', suit='hoodie', hair='swoop', hair_col='dark', tie=None, lapels=False, glasses=True)
GUIDE = dict(skin='white', suit=('#5B4A7A', '#483B62'), hair='long', hair_col='black', tie=None, lapels=False)
ACTRESS = dict(skin='white', suit='maroon', hair='curly', hair_col='blonde', tie=None, lapels=False, extras=pearls())
GL = dict(skin=GHOST_SKIN, suit=('#F4F6F8', '#D6E0E6'), hair='swoop', hair_col='#DDE6EA', glasses=True, tie=None, lapels=False, extras='<path d="M-44 -60 L-56 0 H56 L44 -60 Z" fill="#F4F6F8" stroke="#161616" stroke-width="3"/>')


def nightgown(x, y, s=1, op=.55):
    p = person(0, 0, 1, expr='neutral', **GL)
    return f'<g transform="translate({x} {y}) scale({s})" opacity="{op}"><ellipse cx="0" cy="-130" rx="95" ry="165" fill="#BFE6FF" opacity=".22"/>{p}</g>'


# ---------------------------------------------------------------- locations and props
GREEN, GREEN_SH, TRIM2 = '#5F7F5B', '#4C6849', '#EDE6D6'


def bhouse(x, y, s=1, night=False, lit=None):
    """The Borden house: a narrow green clapboard house, gable end to the street. (x, y) = centre of the base."""
    win = ('#2E3A52' if lit else '#F2D98B') if night else '#8FA6B6'
    o = [f'<rect x="-150" y="-330" width="300" height="330" fill="{GREEN}" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<rect x="80" y="-330" width="70" height="330" fill="{GREEN_SH}"/>']
    o += [f'<path d="M-150 {yy} H150" stroke="{GREEN_SH}" stroke-width="2"/>' for yy in range(-320, 0, 18)]
    o.append(f'<path d="M-172 -330 L0 -470 L172 -330 Z" fill="#3E3A36" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>')
    o.append(f'<path d="M-150 -330 L0 -452 L150 -330 Z" fill="{GREEN}" stroke="{INK}" stroke-width="2.4"/>')
    for wx, wy, k in ((-110, -300, 'u1'), (40, -300, 'u2'), (-28, -420, 'att'), (-110, -190, 'd1'), (40, -190, 'd2')):
        ww, wh = (56, 34) if k == 'att' else (56, 78)
        c = '#F2D98B' if (lit and k in lit) else win
        o.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="{c}" stroke="{TRIM2}" stroke-width="6"/><rect x="{wx - 3}" y="{wy - 3}" width="{ww + 6}" height="{wh + 6}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
                 f'<path d="M{wx + ww / 2} {wy} V{wy + wh}" stroke="{TRIM2}" stroke-width="3"/>')
        if k != 'att':
            o.append(f'<rect x="{wx - 12}" y="{wy}" width="10" height="{wh}" fill="#2F3A2E" stroke="{INK}" stroke-width="1.6"/><rect x="{wx + ww + 2}" y="{wy}" width="10" height="{wh}" fill="#2F3A2E" stroke="{INK}" stroke-width="1.6"/>')
    o.append(f'<rect x="-48" y="-96" width="70" height="96" fill="#4A3A30" stroke="{INK}" stroke-width="{LW2}"/><circle cx="12" cy="-48" r="4" fill="{GOLD}"/>')
    o.append(f'<path d="M-70 -104 H44 L36 -118 H-62 Z" fill="{TRIM2}" stroke="{INK}" stroke-width="2.4"/>')
    o.append(f'<rect x="-64" y="-6" width="102" height="10" fill="#9A938A" stroke="{INK}" stroke-width="2"/><rect x="-74" y="4" width="122" height="10" fill="#9A938A" stroke="{INK}" stroke-width="2"/>')
    if night: o.append(f'<rect x="-180" y="-480" width="360" height="490" fill="#0E1630" opacity=".2"/>')
    return g(x, y, s, ''.join(o))


def small_house(x, y, s=1, col='#C9B79A', night=False):
    win = '#F2D98B' if night else '#8FA6B6'
    return g(x, y, s, f'<rect x="-110" y="-240" width="220" height="240" fill="{col}" stroke="{INK}" stroke-width="{LW2}"/>'
                      f'<path d="M-126 -240 L0 -330 L126 -240 Z" fill="#5A4A44" stroke="{INK}" stroke-width="{LW2}"/>'
                      + ''.join(f'<rect x="{wx}" y="{wy}" width="46" height="60" fill="{win}" stroke="{INK}" stroke-width="2.4"/>' for wx in (-80, 34) for wy in (-210, -110)))


def second_street(night=False, house_x=None, s=1.0, lit=None):
    sky_c = NIGHT_SKY if night else '#A9C9DA'
    hz = Y(.8)
    o = [fill_bg(sky_c)]
    if night: o += [stars(40), moon(X(.86), Y(.14), 34)]
    else: o += [cloud(X(.2), Y(.12), .8), cloud(X(.72), Y(.08), .6)]
    o.append(small_house(X(.12), hz, .95, '#C9B79A', night) + small_house(X(.88), hz, .9, '#B9C3C9', night))
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#3B3F47" if night else "#9A938A"}"/>'
             f'<rect x="-200" y="{hz}" width="{W() + 400}" height="18" fill="#C9C2B4" stroke="{INK}" stroke-width="2.4"/>')
    o.append(f'<path d="M{X(.3)} {hz} V{hz - 70} M{X(.7)} {hz} V{hz - 70}" stroke="{INK}" stroke-width="3"/>')
    o.append(''.join(f'<rect x="{X(k) - 10}" y="{hz - 76}" width="20" height="10" fill="#FFFFFF" stroke="{INK}" stroke-width="1.6"/>' for k in (.3, .7)))
    o.append(bhouse(house_x or X(.5), hz + 4, s, night, lit))
    o.append(f'<path d="M-200 {hz + 18} H{W() + 200}" stroke="{INK}" stroke-width="3"/>')
    return ''.join(o)


def the_hill(arrow_=False):
    hz = Y(.82)
    o = [fill_bg('#A9C9DA'), cloud(X(.15), Y(.1), .7)]
    o.append(f'<path d="M-200 {Y(.42)} Q{X(.3)} {Y(.2)} {X(.62)} {Y(.36)} T{W() + 200} {Y(.4)} V{hz} H-200 Z" fill="#7DA05E" stroke="{INK}" stroke-width="3"/>')
    for i, (fx_, fy, k) in enumerate(((.18, .4, .5), (.36, .3, .55), (.6, .36, .5), (.8, .38, .5))):
        o.append(g(X(fx_), Y(fy), k, victorian(0, 0, 1).replace('#6F8FB8', ['#D9B48A', '#C9A0A8', '#E2DACB', '#B9C3C9'][i]).replace('#57769C', '#A8946C')))
    o.append(sign(X(.5), Y(.12), 'THE HILL', size=30, fill='#F2EBD0'))
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#9A938A"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>')
    o.append(bhouse(X(.5), hz + 6, .42))
    if arrow_: o.append(G(arrow(X(.7), hz - 60, X(.56), hz - 110, RED, 30), wipe(.6, .4)) + caps(X(.8), hz - 30, 'THE BORDENS', 26, '#FFFFFF'))
    return ''.join(o)


def wall_paper(col='#C9B89A', dot='#A8966E'):
    return fill_bg(col) + ''.join(f'<path d="M{x} {y} q8 -14 16 0 q-8 14 -16 0" fill="{dot}" opacity=".6"/>' for x in range(-20, W() + 40, 74) for y in range(30, H(), 84))


def clock(x, y, r=60, hh=9, mm=30, kf_hand=None):
    ha, ma = math.radians((hh % 12 + mm / 60) * 30 - 90), math.radians(mm * 6 - 90)
    o = (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FBF8F0" stroke="{INK}" stroke-width="{LW2 + 1}"/>'
         + ''.join(f'<path d="M{x + r * .82 * math.cos(a):.0f} {y + r * .82 * math.sin(a):.0f} L{x + r * .94 * math.cos(a):.0f} {y + r * .94 * math.sin(a):.0f}" stroke="{INK}" stroke-width="3"/>' for a in [i * math.pi / 6 for i in range(12)])
         + f'<path d="M{x} {y} L{x + r * .5 * math.cos(ha):.0f} {y + r * .5 * math.sin(ha):.0f}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
    mh = f'<path d="M{x} {y} L{x + r * .78 * math.cos(ma):.0f} {y + r * .78 * math.sin(ma):.0f}" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>'
    return o + (G(mh, kf_hand, (x, y)) if kf_hand else mh) + f'<circle cx="{x}" cy="{y}" r="5" fill="{INK}"/>'


def sofa(x, y, s=1, col='#7C3A3A'):
    return g(x, y, s, f'<rect x="-170" y="-110" width="340" height="70" rx="20" fill="{col}" stroke="{INK}" stroke-width="{LW2}"/>'
                      f'<rect x="-180" y="-60" width="360" height="50" rx="12" fill="{col}" stroke="{INK}" stroke-width="{LW2}"/>'
                      f'<rect x="-196" y="-90" width="34" height="80" rx="14" fill="#6A3030" stroke="{INK}" stroke-width="3"/><rect x="162" y="-90" width="34" height="80" rx="14" fill="#6A3030" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M-160 -10 V8 M160 -10 V8" stroke="{INK}" stroke-width="6"/>')


def parlor(night=False):
    hz = Y(.82)
    o = [wall_paper('#3D4A63' if night else '#C9B89A', '#2E3A52' if night else '#A8966E')]
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>')
    o.append(window(X(.66), Y(.14), 220, 230, 'night' if night else 'sky') + curtain(X(.66) - 60, Y(.1), 70, 300, '#6E4C36', 'r'))
    o.append(portrait(X(.08), Y(.16), 150, 180, '<rect width="2000" height="2000" fill="#B9A27A"/>'))
    if night: o.append(overlay_dark(.25))
    return ''.join(o)


def upstairs(door_open=False, dark=False):
    """Upstairs hall: wallpaper, the guest room door, stair rail."""
    hz = Y(.84)
    o = [wall_paper('#B9A98A' if not dark else '#4A4458', '#9A8A6A' if not dark else '#3A3448')]
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD_D}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>')
    dx, dw, dh = X(.5) - 90, 180, 380
    o.append(f'<rect x="{dx - 14}" y="{hz - dh - 14}" width="{dw + 28}" height="{dh + 14}" fill="#E9E1CF" stroke="{INK}" stroke-width="{LW2}"/>')
    if door_open:
        o.append(f'<rect x="{dx}" y="{hz - dh}" width="{dw}" height="{dh}" fill="#141218"/><path d="M{dx} {hz - dh} L{dx + 40} {hz - dh + 20} V{hz - 10} L{dx} {hz} Z" fill="#6B4A31" stroke="{INK}" stroke-width="3"/>')
    else:
        o.append(door(dx, hz - dh, dw, dh, '#6B4A31'))
    o.append(f'<path d="M{X(.06)} {hz - 140} H{X(.3)}" stroke="{WOOD_D}" stroke-width="12" stroke-linecap="round"/>' + ''.join(f'<path d="M{x} {hz} V{hz - 140}" stroke="{WOOD_D}" stroke-width="5"/>' for x in range(int(X(.07)), int(X(.3)), 30)))
    if dark: o.append(overlay_dark(.3))
    return ''.join(o)


def stove(x, y, s=1, fire=False, kf_fire=None):
    fl = (f'<path d="M-40 -70 Q-30 -130 -10 -90 Q0 -150 14 -92 Q30 -126 40 -70 Z" fill="#F7B13C" stroke="{INK}" stroke-width="2"/>'
          f'<ellipse cx="0" cy="-90" rx="90" ry="70" fill="#F7A23C" opacity=".18"/>')
    o = (f'<rect x="-100" y="-160" width="200" height="150" rx="8" fill="#2E2F34" stroke="{INK}" stroke-width="{LW2}"/>'
         f'<rect x="-110" y="-176" width="220" height="20" rx="4" fill="#3A3C42" stroke="{INK}" stroke-width="3"/>'
         f'<rect x="-60" y="-120" width="120" height="70" rx="6" fill="#1A1A1E" stroke="{INK}" stroke-width="3"/>'
         f'<rect x="30" y="-420" width="34" height="250" fill="#2E2F34" stroke="{INK}" stroke-width="3"/>'
         f'<path d="M-90 -10 V10 M90 -10 V10" stroke="{INK}" stroke-width="8"/>')
    if fire: o += g(0, -40, 1, G(fl, kf_fire) if kf_fire else fl)
    return g(x, y, s, o)


def kitchen():
    hz = Y(.82)
    return (fill_bg('#B9A47E') + ''.join(f'<path d="M{x} -200 V{hz}" stroke="#A8936C" stroke-width="3"/>' for x in range(0, int(W()) + 80, 64))
            + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#6B5A48"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
            + f'<rect x="{X(.08)}" y="{Y(.22)}" width="240" height="18" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'
            + ''.join(f'<rect x="{X(.08) + 20 + i * 54}" y="{Y(.22) - 50}" width="34" height="50" rx="6" fill="{c}" stroke="{INK}" stroke-width="2.4"/>' for i, c in enumerate(('#C9B26A', '#8FA6B6', '#B85A44', '#F4F1EA'))))


def hatchet_head(x, y, s=1, rot=0):
    return g(x, y, s, f'<path d="M-50 -24 L30 -24 Q60 -40 70 -10 Q60 20 30 10 L-50 10 Z" fill="#9AA0A8" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M-50 -14 L-80 -12 L-80 0 L-50 2 Z" fill="#8A6440" stroke="{INK}" stroke-width="2.4"/>'
                      f'<path d="M40 -26 Q66 -40 72 -10" stroke="#FFFFFF" stroke-width="3" fill="none" opacity=".7"/>', rot=rot)


def cellar():
    hz = Y(.84)
    o = [fill_bg('#2A2622'), ''.join(f'<rect x="{x}" y="{y}" width="120" height="50" fill="none" stroke="#3A342E" stroke-width="3"/>' for x in range(-40, int(W()) + 80, 124) for y in range(0, int(hz), 54))]
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#3A332C"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<rect x="{X(.56)}" y="{Y(.5)}" width="360" height="16" fill="{WOOD}" stroke="{INK}" stroke-width="3"/><path d="M{X(.58)} {Y(.5) + 16} V{hz} M{X(.56) + 340} {Y(.5) + 16} V{hz}" stroke="{WOOD_D}" stroke-width="8"/>')
    return ''.join(o)


def lantern_glow(x, y, r=260): return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .8}" fill="#F7D35C" opacity=".14"/>'


def lantern(x, y, s=1):
    return g(x, y, s, f'<rect x="-20" y="-60" width="40" height="56" rx="6" fill="#F7D35C" stroke="{INK}" stroke-width="3"/><path d="M-26 -64 H26 M-20 -2 H20" stroke="{INK}" stroke-width="5"/><path d="M-12 -64 Q0 -90 12 -64" fill="none" stroke="{INK}" stroke-width="3"/>')


def drugstore():
    hz = Y(.82)
    o = [fill_bg('#D9CBB0'), f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>']
    for r in range(3):
        y = Y(.14) + r * 90
        o.append(f'<rect x="{X(.05)}" y="{y + 60}" width="{X(.9)}" height="12" fill="{WOOD_D}" stroke="{INK}" stroke-width="2.4"/>')
        o.append(''.join(f'<rect x="{x}" y="{y + 10}" width="30" height="50" rx="8" fill="{["#7FA9C9", "#C9B26A", "#B85A44", "#7FBF6A"][(x // 40 + r) % 4]}" stroke="{INK}" stroke-width="2"/>' for x in range(int(X(.07)), int(X(.93)), 44)))
    o.append(f'<rect x="-200" y="{hz - 130}" width="{W() + 400}" height="130" fill="{WOOD_D}" stroke="{INK}" stroke-width="{LW2}"/><rect x="-200" y="{hz - 146}" width="{W() + 400}" height="18" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>')
    return ''.join(o)


def poison(x, y, s=1):
    return g(x, y, s, f'<path d="M-30 0 V-80 Q-30 -100 -12 -104 V-130 H12 V-104 Q30 -100 30 -80 V0 Z" fill="#5A7A9A" stroke="{INK}" stroke-width="3"/>'
                      f'<rect x="-16" y="-142" width="32" height="14" fill="#6B4A31" stroke="{INK}" stroke-width="2"/>'
                      f'<rect x="-24" y="-74" width="48" height="44" fill="#F4F1EA" stroke="{INK}" stroke-width="2"/>' + caps(0, -52, 'POISON', 11, RED))


def barn(x, y, s=1):
    return g(x, y, s, f'<rect x="-160" y="-220" width="320" height="220" fill="#8E9196" stroke="{INK}" stroke-width="{LW2}"/>'
                      + ''.join(f'<path d="M{xx} -220 V0" stroke="#74777C" stroke-width="3"/>' for xx in range(-140, 160, 28))
                      + f'<path d="M-180 -220 L0 -320 L180 -220 Z" fill="#5A4A44" stroke="{INK}" stroke-width="{LW2}"/>'
                      f'<rect x="-60" y="-150" width="120" height="150" fill="#2A2320" stroke="{INK}" stroke-width="3"/><rect x="-30" y="-280" width="60" height="40" fill="#2A2320" stroke="{INK}" stroke-width="3"/>')


def yard():
    hz = Y(.8)
    return fill_bg('#A9C9DA') + cloud(X(.8), Y(.12), .7) + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#7DA05E"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>' + fence(hz + 4, col='#B9AE9B')


def dress(x, y, s=1, col='#5C78A8'):
    return g(x, y, s, f'<path d="M0 -200 V-186 M-30 -180 Q0 -200 30 -180" stroke="{INK}" stroke-width="4" fill="none"/>'
                      f'<path d="M-30 -180 L-60 -150 L-44 -136 L-34 -146 L-70 0 H70 L34 -146 L44 -136 L60 -150 L30 -180 Q0 -166 -30 -180 Z" fill="{col}" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>'
                      f'<path d="M-50 -40 Q0 -30 50 -40" stroke="#465E88" stroke-width="3" fill="none"/>')


def cell():
    hz = Y(.84)
    o = [fill_bg('#6E6A66'), ''.join(f'<rect x="{x}" y="{y}" width="100" height="46" fill="none" stroke="#5E5A56" stroke-width="3"/>' for x in range(-40, int(W()) + 80, 104) for y in range(0, int(hz), 50))]
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#4A4642"/>')
    o.append(f'<rect x="{X(.66)}" y="{Y(.16)}" width="120" height="90" fill="#9FB9C8" stroke="{INK}" stroke-width="3"/>' + ''.join(f'<path d="M{X(.66) + k} {Y(.16)} V{Y(.16) + 90}" stroke="{INK}" stroke-width="5"/>' for k in (24, 48, 72, 96)))
    o.append(f'<rect x="{X(.18)}" y="{hz - 70}" width="260" height="40" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>')
    return ''.join(o)


def bars_front():
    return ''.join(f'<rect x="{x}" y="-20" width="14" height="{H() + 40}" fill="#3A3C42" stroke="{INK}" stroke-width="2.4"/>' for x in range(30, int(W()), 110))


def chalkboard(t, extra=''):
    o = (fill_bg('#7A6A5A') + f'<rect x="{X(.1)}" y="{Y(.1)}" width="{X(.8)}" height="{Y(.62)}" fill="#2F4A3A" stroke="{WOOD}" stroke-width="18"/>'
         f'<rect x="{X(.1) - 9}" y="{Y(.1) - 9}" width="{X(.8) + 18}" height="{Y(.62) + 18}" fill="none" stroke="{INK}" stroke-width="3"/>'
         + text(X(.5), Y(.41), t, 64, SCRIPT, '#F4F1EA') + f'<rect x="{X(.3)}" y="{Y(.72) + 10}" width="{X(.4)}" height="14" fill="{WOOD_D}" stroke="{INK}" stroke-width="2"/>')
    return o + extra


def church():
    hz = Y(.86)
    o = [fill_bg('#E9DFC8'), window(X(.12), Y(.08), 140, 220, '#C9D8E8'), window(X(.78), Y(.08), 140, 220, '#C9D8E8')]
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>')
    return ''.join(o)


def pew(y, x0=-40, x1=None):
    x1 = x1 or W() + 40
    return f'<rect x="{x0}" y="{y - 60}" width="{x1 - x0}" height="70" rx="6" fill="{WOOD}" stroke="{INK}" stroke-width="{LW2}"/><rect x="{x0}" y="{y - 74}" width="{x1 - x0}" height="16" rx="6" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>'


def maplecroft(x, y, s=1, night=False):
    return g(x, y, s, victorian(0, 0, 1, night).replace('#6F8FB8', '#C9B48A').replace('#57769C', '#A8946C'))


def hill_street(night=False):
    hz = Y(.8)
    o = [fill_bg(NIGHT_SKY if night else '#A9C9DA')]
    if night: o += [stars(40), moon(X(.84), Y(.14), 30)]
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#2C3A3A" if night else "#7DA05E"}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>')
    o.append(tree(X(.12), hz + 10, 1.1, night=night) + tree(X(.9), hz + 10, 1.0, night=night))
    o.append(maplecroft(X(.52), hz + 6, .9, night))
    if night: o.append(overlay_dark(.15))
    return ''.join(o)


def courthouse_nb(x, y, s=1):
    return g(x, y, s, courthouse(0, 0, 1).replace('#A8513C', '#B9B2A4').replace('#8E4231', '#A39C8E'))


def court_scene(judges=True, jex=None):
    return courtroom(JUDGES if judges else None, jex)


def table(x, y, w=360):
    return f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="18" fill="{WOOD}" stroke="{INK}" stroke-width="3"/><rect x="{x - w / 2 + 14}" y="{y + 18}" width="{w - 28}" height="100" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>'


def booking_card(x, y, t='GUEST ROOM\nBOOKED', s=1):
    return g(x, y, s, f'<rect x="-120" y="-70" width="240" height="140" rx="10" fill="#FBF8F0" stroke="{INK}" stroke-width="3"/>' + caps(0, 0, t, 28, '#2F4A6B'))


def ghost_marks(x, y, t='hee hee', size=34):
    return text(x, y, t, size, SCRIPT, '#DDEBF4', extra=';opacity:.8')


def monument(x, y, s=1):
    return g(x, y, s, f'<rect x="-60" y="-300" width="120" height="270" fill="#8A93A0" stroke="{INK}" stroke-width="{LW2}"/><path d="M-70 -300 L0 -350 L70 -300 Z" fill="#7A8290" stroke="{INK}" stroke-width="3"/>'
                      f'<rect x="-100" y="-34" width="200" height="34" fill="#7A8290" stroke="{INK}" stroke-width="3"/>' + caps(0, -180, 'BORDEN', 26, '#2E3440'))


def sitting(x, y, s, who, **k): return person(x, y, s, stance='sit', **dict(who, **k))


def tag(x, y, t, size=28, col='#FFFFFF'): return wtext(x, y, t, size)


# ================================================================= builders
# ---- COLD OPEN
@b
def _o01(sh):
    fx('whoosh', sh)
    return S(sh, second_street() + caption(sh, 'Fall River, Massachusetts.', .6), 'pull')
@b
def _o02(sh):
    st, en, d = span(sh)
    o = second_street(s=1.25, house_x=X(.5)) + popin(sign(X(.5), Y(.3), 'OPEN', size=34, fill='#F2EBD0'), .3, (X(.5), Y(.3)))
    guest = G(person(X(.2), FY + 40, P, expr='happy', arms='hold', skin='white', suit='blue', hair='swoop', hair_col='brown', tie=None, lapels=False,
                     extras='<rect x="40" y="-90" width="60" height="44" rx="6" fill="#8A3F2A" stroke="#161616" stroke-width="3"/>', walk=(0, d)), [[0, {'tx': -150}], [d, {'tx': 60}, 'l']])
    return S(sh, o + guest, 'push', 1.05)
@b
def _o03(sh):
    o = upstairs() + boxpop(sh, X(.84), Y(.2), '1892', '1892', fill='#5E6B78', size=48)
    o += popin(booking_card(X(.18), Y(.3), 'MOST\nREQUESTED', 1.4), wt(sh, 'most'), (X(.18), Y(.3)))
    fx('pop', sh, wt(sh, 'most'))
    return S(sh, o, cam=push(span(sh)[2], 1.12), o=(X(.5), Y(.5)))
@b
def _o05(sh):
    o = chalkboard('') + crowd(-40, W() + 40, H() + 60, 2, 1.0, seed=3, hats=0)
    return S(sh, o, 'push', 1.04)
@b
def _o06(sh):
    t = .1
    o = fill_bg('#7A6A5A') + f'<rect x="{X(.1)}" y="{Y(.1)}" width="{X(.8)}" height="{Y(.62)}" fill="#2F4A3A" stroke="{WOOD}" stroke-width="18"/>'
    o += text(X(.5), Y(.41), 'Lizzie Borden took an axe', 70, SCRIPT, '#F4F1EA', kf=typewrite(t, max(t + .5, line(sh)['t1'])))
    return S(sh, o, 'push', 1.08)
@b
def _o07(sh):
    tt = wt(sh, 'not')
    o = court_scene(False) + jurybox(X(.14), FY + 40, 6, .8, 'determined')
    return S(sh, o + slam_stamp(sh, X(.5), Y(.3), 'NOT GUILTY', tt, size=84, col=GREEN), cam=shake(tt + .12, 8, .3))
@b
def _o08(sh): return S(sh, host_say(sh, 'surprised', 'shrug'), 'push', 1.06)
@b
def _o09(sh):
    t2 = wt(sh, 'if', ) if False else wt(sh, 'how')
    o = fill_bg('#1E2230') + f'<rect x="{X(.5) - 4}" y="-20" width="8" height="{H() + 40}" fill="#F2EBD0" opacity=".5"/>'
    o += person(X(.28), FY + 20, P * 1.1, expr='neutral', arms='hold', **LIZZIE_BLACK)
    o += popin(text(X(.74), Y(.45), '?', 300, SCRIPT_B, '#F2EBD0'), .3, (X(.74), Y(.45)))
    o += boxpop(sh, X(.74), Y(.14), 'WHO?', 'who', fill=RED, size=40) + boxpop(sh, X(.28), Y(.14), 'HOW?', tt=t2, fill='#5E6B78', size=40)
    return S(sh, o, 'push', 1.05)
@b
def _o10(sh):
    o = parlor(night=True) + candle(X(.62), FY - 70, 1.1) + table(X(.56), FY - 70, 300)
    o += person(X(.4), FY + 30, P * 1.05, expr='smug', arms='hold', **ANDREW)
    o += ''.join(popin(coin(X(.54) + i * 34, FY - 84, .7), .3 + i * .25, (X(.54) + i * 34, FY - 84)) for i in range(4))
    for i in range(4): fx('coins', sh, .3 + i * .25, .3)
    return S(sh, o, 'push', 1.06)
# ---- CH1
@b
def _c1_01(sh):
    hz = Y(.8)
    mills = ''.join(f'<rect x="{x}" y="{hz - 200}" width="160" height="200" fill="#A8513C" stroke="{INK}" stroke-width="3"/><rect x="{x + 120}" y="{hz - 330}" width="26" height="130" fill="#8E4231" stroke="{INK}" stroke-width="3"/>'
                    + ''.join(f'<rect x="{x + 14 + k * 36}" y="{hz - 170 + r * 50}" width="20" height="28" fill="#F2D98B" stroke="{INK}" stroke-width="2"/>' for k in range(4) for r in range(3)) for x in (X(.05), X(.6)))
    o = fill_bg('#C9D3DA') + mills + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#9A938A"/>' + small_house(X(.4), hz + 4, .7) + bhouse(X(.5), hz + 6, .55)
    return t_place(sh, o + f'<path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>', 'Fall River, 1892.')
@b
def _c1_02(sh):
    o = spot(sh, dict(ANDREW, expr='neutral', arms='hips'), 'Andrew Borden')
    return o + scene(sh['start'], sh['end'], frame_svg(boxpop(sh, X(.2), Y(.2), '69', '69', size=60), 'age'), bg='transparent', z=2)
@b
def _c1_03(sh):
    o = info_bg() + person(X(.5), FY + 40, P, expr='smug', arms='present', **ANDREW)
    o += boxpop(sh, X(.18), Y(.2), 'MILLS', 'mills', fill='#A8513C') + boxpop(sh, X(.5), Y(.12), 'BANKS', 'banks', fill='#3E6FA8') + boxpop(sh, X(.82), Y(.2), 'REAL ESTATE', 'real', fill=GREEN)
    return S(sh, o)
@b
def _c1_04(sh): return t_stat(sh, '$10 MILLION', "IN TODAY'S MONEY (ONE ESTIMATE)", info_bg() + money_pile(X(.5), Y(.92), 600), word='$10')
@b
def _c1_05(sh):
    t = .8
    purse = f'<path d="M30 -120 Q60 -150 90 -120 L96 -84 H24 Z" fill="#6B4A2E" stroke="{INK}" stroke-width="3"/>'
    moth = G(f'<path d="M0 0 q-14 -18 -26 -4 q12 10 26 4 q14 -18 26 -4 q-12 10 -26 4" fill="#D8CDB8" stroke="{INK}" stroke-width="2"/>', [[0, {'o': 0, 'tx': 0, 'ty': 0}], [t, {'o': 1}], [t + 1.4, {'tx': 120, 'ty': -160}, 'o']], (X(.5), Y(.4)))
    o = parlor() + person(X(.42), FY + 30, P * 1.2, expr='smug', arms='hold', **dict(ANDREW, extras=watch_chain() + purse)) + g(X(.42) + 70, Y(.42), 1, moth)
    fx('whoosh', sh, t, .3)
    return S(sh, o, 'push', 1.07)
@b
def _c1_06(sh):
    o = kitchen() + g(X(.35), FY, 1.4, f'<path d="M-50 -100 H50 L40 0 H-40 Z" fill="#9AA0A8" stroke="{INK}" stroke-width="3"/><path d="M-50 -100 Q0 -150 50 -100" fill="none" stroke="{INK}" stroke-width="3"/>')
    o += g(X(.66), Y(.42), 1.3, f'<path d="M-60 0 H20 V-40 H40 V0" fill="none" stroke="#9AA0A8" stroke-width="18" stroke-linecap="round"/><path d="M-60 0 H20 V-40 H40 V0" fill="none" stroke="{INK}" stroke-width="2"/>')
    o += popin(mark(X(.7), Y(.42), False, 3), wt(sh, 'no'), (X(.7), Y(.42))) + boxpop(sh, X(.5), Y(.12), 'NO INDOOR PLUMBING', 'plumbing', fill=RED, size=40)
    return S(sh, o)
@b
def _c1_07(sh): return S(sh, the_hill(True), 'pan')
@b
def _c1_08(sh):
    o = spot(sh, dict(ABBY, expr='happy', arms='hold'), 'Abby Borden')
    return o + scene(sh['start'], sh['end'], frame_svg(boxpop(sh, X(.2), Y(.2), '64', '64', size=60), 'age'), bg='transparent', z=2)
@b
def _c1_09(sh):
    t2 = wt(sh, 'remarried')
    sarah = portrait(X(.12), Y(.16), 300, 360, person(X(.12) + 150, Y(.16) + 480, 1.2, skin='white', suit=('#5A4A6A', '#483B58'), hair='bun', hair_col='dark', tie=None, lapels=False, expr='neutral'))
    wed = portrait(X(.6), Y(.16), 340, 360, person(X(.6) + 110, Y(.16) + 470, 1.05, **ANDREW) + person(X(.6) + 230, Y(.16) + 470, 1.05, expr='happy', **ABBY))
    o = wall_paper() + sarah + tag(X(.12) + 150, Y(.86), 'Sarah', 40) + boxpop(sh, X(.12) + 150, Y(.1), '1863', '1863', size=36)
    o += popin(wed, t2, (X(.6) + 170, Y(.4)))
    return S(sh, o, 'pan')
@b
def _c1_10(sh):
    o = parlor() + person(X(.5), FY + 30, P * 1.15, expr='neutral', arms='hold', **EMMA)
    o += label(sh, X(.8), Y(.18), 'Emma', (X(.56), FY + 30 - 270 * P * 1.15), wt(sh, 'Emma')) + boxpop(sh, X(.2), Y(.2), '41', '41', size=60)
    return S(sh, o, 'push')
@b
def _c1_11(sh):
    o = spot(sh, dict(LIZZIE, expr='neutral', arms='hold'), 'Lizzie')
    return o + scene(sh['start'], sh['end'], frame_svg(boxpop(sh, X(.2), Y(.2), '32', '32', size=60), 'age'), bg='transparent', z=2)
@b
def _c1_12(sh):
    o = second_street(s=.9, house_x=X(.7)) + person(X(.3), FY + 50, P, expr='happy', look=4, **LIZZIE)
    o += thought(X(.32), Y(.2), 300, 200, inner=g(X(.32), Y(.2) + 70, .28, maplecroft(0, 0, 1)), trail=(X(.3), Y(.4)), kf=pop(.4, .3)); fx('pop', sh, .4)
    return S(sh, o, 'push')
@b
def _c1_13(sh):
    o = parlor() + sitting(X(.4), FY + 30, P * 1.1, ANDREW, expr='smug', arms='cross')
    return S(sh, o + gbub(sh, X(.68), Y(.22), "basically: We're fine\nright here.", tail=(X(.44), Y(.42))), 'push')
@b
def _c1_14(sh):
    o = parlor() + table(X(.5), FY - 60, 520)
    o += person(X(.3), FY + 30, P, expr='neutral', look=-5, flip=True, **LIZZIE) + person(X(.7), FY + 30, P, expr='sad', look=5, flip=True, **ABBY)
    return S(sh, o, 'pan')
@b
def _c1_16(sh):
    t2 = wt(sh, 'Others')
    pins = '<path d="M30 -110 l30 -20 M34 -100 l30 -20" stroke="#9AA0A8" stroke-width="3"/>'
    o = wall_paper('#D9C7B0') + person(X(.3), FY + 30, P, expr='smug', arms='present', **dict(SEAMSTRESS, extras=pins))
    o += label(sh, X(.18), Y(.12), 'a seamstress', (X(.3), FY + 30 - 270 * P), .3)
    o += popin(person(X(.68), FY + 30, P * .95, expr='happy', arms='shrug', skin='white', suit='brown', hair='bun', hair_col='brown', tie=None, lapels=False)
               + person(X(.84), FY + 30, P * .95, expr='happy', arms='shrug', skin='white', suit='grey', hair='side', hair_col='grey', moustache='grey'), t2, (X(.76), Y(.6)))
    o += popin(bubble(X(.76), Y(.18), 'They got along\nfine!', size=34, kf=None), t2, (X(.76), Y(.18))); fx('pop', sh, t2)
    return S(sh, o)
# ---- CH2
@b
def _c2_01(sh):
    hz = Y(.8)
    shop = g(X(.4), hz, 1, f'<rect x="-200" y="-260" width="400" height="260" fill="#D9CBB0" stroke="{INK}" stroke-width="{LW2}"/><rect x="-150" y="-180" width="160" height="150" fill="#8FA6B6" stroke="{INK}" stroke-width="3"/>' + door(50, -170, 90, 170, '#6B4A31'))
    o = fill_bg('#A9C9DA') + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#9A938A"/>' + shop + sign(X(.4), hz - 300, 'DRUGSTORE', size=34, fill='#F2EBD0')
    o += popin(calendar(X(.82), Y(.36), 'AUGUST 1892', circle=2, w=240), .3, (X(.82), Y(.36))); fx('ding', sh, .3)
    return S(sh, o, 'pull')
@b
def _c2_02(sh):
    tt = wt(sh, 'prussic')
    o = drugstore() + person(X(.72), FY - 40, P, expr='neutral', flip=True, **CLERK) + person(X(.3), FY + 60, P, expr='neutral', look=5, arms='present', **LIZZIE)
    o += popin(poison(X(.56), Y(.66) - 6, 1.1), tt, (X(.56), Y(.6))) + boxpop(sh, X(.5), Y(.1), 'PRUSSIC ACID = POISON', 'poison', fill=RED, size=36)
    return S(sh, o, 'push')
@b
def _c2_03(sh):
    st, en, d = span(sh)
    o = drugstore() + person(X(.72), FY - 40, P, expr='neutral', flip=True, arms='cross', **CLERK) + poison(X(.56), Y(.66) - 6, 1.1)
    o += G(person(X(.3), FY + 60, P, expr='neutral', walk=(0, d), flip=True, **LIZZIE), [[0, {'tx': 0}], [d, {'tx': -X(.35)}, 'l']])
    o += popin(mark(X(.56), Y(.4), False, 2), .3, (X(.56), Y(.4)))
    return S(sh, o)
@b
def _c2_04(sh):
    o = second_street(s=1.15) + popin(calendar(X(.84), Y(.34), 'AUGUST 1892', circle=3, w=240), wt(sh, 'August'), (X(.84), Y(.34))); fx('ding', sh, wt(sh, 'August'))
    return S(sh, o, 'push')
@b
def _c2_05(sh):
    hz = Y(.72)
    o = fill_bg('#A9D3EA') + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="60" fill="#4FA3B8"/><rect x="-200" y="{hz + 60}" width="{W() + 400}" height="{H()}" fill="#EED9A6"/>'
    o += small_house(X(.7), hz + 80, .8, '#F4F1EA') + person(X(.36), FY + 40, P, expr='happy', arms='hold', **EMMA) + post_sign(X(.12), FY + 50, 'FAIRHAVEN', 24)
    return S(sh, o, 'push')
@b
def _c2_06(sh):
    o = parlor() + table(X(.5), FY - 60, 560)
    o += sitting(X(.3), FY + 30, P * .95, ANDREW, expr='neutral', look=5) + sitting(X(.5), FY + 30, P * .95, ABBY, expr='neutral') + sitting(X(.7), FY + 30, P * .95, MORSE, expr='happy', look=-5)
    o += label(sh, X(.86), Y(.14), 'John Morse', (X(.72), FY + 30 - 250 * P * .95), wt(sh, 'John'))
    return S(sh, o, 'push')
@b
def _c2_07(sh):
    pail = '<path d="M40 -60 H80 L76 -20 H44 Z" fill="#9AA0A8" stroke="#161616" stroke-width="3"/>'
    o = parlor() + person(X(.3), FY + 30, P, expr='neutral', arms='hold', **dict(BRIDGET, extras=wapron() + pail)) + person(X(.72), FY + 30, P, expr='neutral', look=-4, **LIZZIE)
    o += label(sh, X(.14), Y(.12), 'Bridget Sullivan', (X(.3), FY + 30 - 270 * P), wt(sh, 'Bridget'))
    o += label(sh, X(.86), Y(.12), 'Lizzie', (X(.72), FY + 30 - 270 * P), wt(sh, 'Lizzie'))
    return S(sh, o, 'push')
@b
def _c2_08(sh):
    st, en, d = span(sh)
    o = second_street(s=1.2, house_x=X(.5))
    o += G(person(X(.42), FY + 50, P, expr='neutral', walk=(0, d), **ANDREW) + person(X(.56), FY + 50, P, expr='happy', walk=(0, d), **MORSE), [[0, {'tx': 0}], [d, {'tx': X(.4)}, 'l']])
    return S(sh, o)
@b
def _c2_09(sh):
    o = wall_paper() + f'<rect x="-200" y="{Y(.88)}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>' + staircase(X(.2), Y(.9), 9, 80, 48)
    sheets = '<rect x="30" y="-118" width="70" height="40" rx="6" fill="#FBF8F0" stroke="#161616" stroke-width="3"/>'
    o += person(X(.46), Y(.9) - 48 * 4, P * .95, expr='neutral', arms='hold', **dict(ABBY, extras=hicollar('#EDE6D6') + sheets))
    return S(sh, o, 'push')
@b
def _c2_10(sh):
    o = yard() + bhouse(X(.56), Y(.8) + 6, 1.15)
    lad = f'<path d="M{X(.3)} {Y(.8)} L{X(.38)} {Y(.36)} M{X(.36)} {Y(.8)} L{X(.44)} {Y(.36)}" stroke="{WOOD}" stroke-width="8"/>' + ''.join(f'<path d="M{X(.3) + k * .08 * W() / 6:.0f} {Y(.8) - k * Y(.07):.0f} H{X(.36) + k * .08 * W() / 6:.0f}" stroke="{WOOD}" stroke-width="6"/>' for k in range(1, 6))
    o += lad + person(X(.4), Y(.56), P * .8, expr='neutral', arms='up', **BRIDGET)
    return S(sh, o, 'push')
@b
def _c2_11(sh):
    o = upstairs(dark=True) + clock(X(.84), Y(.24), 70, 9, 30) + boxpop(sh, X(.84), Y(.48), '9:30', '9:30', fill='#5E6B78', size=40)
    fx('thud', sh, 1.0, .25)
    return S(sh, o, cam=push(span(sh)[2], 1.1), o=(X(.5), Y(.5)))
@b
def _c2_12(sh):
    st, en, d = span(sh)
    o = info_bg() + clock(X(.5), Y(.46), 150, 9, 30, kf_hand=[[0, {'r': 0}], [d * .8, {'r': 540}, 'io']])
    return S(sh, o + boxpop(sh, X(.5), Y(.86), 'ABOUT 1.5 HOURS APART', 'hour', fill=RED, size=40))
@b
def _c2_13(sh):
    o = parlor() + sofa(X(.45), FY + 20, 1.3)
    nap = lying(X(.36), FY - 70, .9, ANDREW, 'closed')
    o += nap + label(sh, X(.8), Y(.14), 'the sitting room', (X(.55), Y(.6)), .3)
    return S(sh, o, 'push')
@b
def _c2_14(sh):
    o = fill_bg('#8A7A6A') + f'<path d="M{X(.2)} {H()} L{X(.6)} {Y(.1)} L{X(.72)} {Y(.1)} L{X(.32)} {H()} Z" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'
    o += person(X(.46), Y(.62), P, expr='neutral', **BRIDGET) + overlay_dark(.15)
    return S(sh, o, 'push')
@b
def _c2_15(sh):
    o = parlor() + sofa(X(.45), FY + 20, 1.3) + clock(X(.86), Y(.5), 60, 11, 0) + boxpop(sh, X(.86), Y(.74), 'AFTER 11', '11', fill='#5E6B78', size=36)
    fx('thud', sh, 1.0, .25)
    return S(sh, o + overlay_dark(.15), cam=push(span(sh)[2], 1.08))
@b
def _c2_16(sh):
    o = yard() + barn(X(.62), Y(.8) + 4, 1.1) + person(X(.62), Y(.8) + 10, P * .9, expr='neutral', **LIZZIE) + label(sh, X(.24), Y(.16), 'the barn', (X(.5), Y(.4)), wt(sh, 'barn'))
    return S(sh, o, 'pull')
@b
def _c2_17(sh):
    o = wall_paper() + f'<rect x="-200" y="{Y(.86)}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>' + f'<rect x="{X(.56)}" y="{Y(.86) - 400}" width="200" height="400" fill="#141218" stroke="{INK}" stroke-width="{LW2}"/>'
    o += person(X(.36), FY + 50, P * 1.2, expr='shocked', look=6, **LIZZIE)
    fx('boom', sh, .2, .4)
    return S(sh, o, 'push', 1.1)
@b
def _c2_18(sh):
    o = wall_paper() + f'<rect x="-200" y="{Y(.88)}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>' + staircase(X(.5), Y(.9), 8, 70, 46)
    o += person(X(.3), FY + 50, P * 1.1, expr='shocked', arms='up', **LIZZIE)
    return S(sh, o + gbub(sh, X(.56), Y(.2), 'DOCTOR!', tail=(X(.34), Y(.4)), t0=wt(sh, 'doctor')), 'push')
@b
def _c2_19(sh):
    st, en, d = span(sh)
    o = second_street(s=.8, house_x=X(.14)) + small_house(X(.78), Y(.8), 1.0, '#E2DACB') + sign(X(.78), Y(.8) - 120, 'CLOSED', size=26, fill='#F2EBD0')
    o += G(person(X(.3), FY + 50, P * .9, expr='worried', walk=(0, d), **BRIDGET), [[0, {'tx': 0}], [d * .7, {'tx': X(.32)}, 'l']])
    o += popin(mark(X(.78), Y(.34), False, 2), wt(sh, 'home'), (X(.78), Y(.34)))
    return S(sh, o)
@b
def _c2_20(sh):
    st, en, d = span(sh)
    o = second_street(s=.9, house_x=X(.8))
    o += G(person(X(.7), FY + 50, P * .9, expr='worried', flip=True, walk=(0, d), **BRIDGET), [[0, {'tx': 0}], [d, {'tx': -X(.6)}, 'l']])
    return S(sh, o)
@b
def _c2_21(sh):
    o = upstairs(door_open=True, dark=True)
    return S(sh, o, cam=push(span(sh)[2], 1.2), o=(X(.5), Y(.5)))
# ---- CH3
@b
def _c3_01(sh):
    o = parlor() + person(X(.26), FY + 30, P, expr='neutral', look=5, **OFFICER) + person(X(.46), FY + 30, P, expr='determined', arms='hold', look=5, **dict(OFFICER, extras=badge2() + '<rect x="16" y="-118" width="30" height="40" fill="#FBF8F0" stroke="#161616" stroke-width="2"/>'))
    o += person(X(.74), FY + 30, P, expr='neutral', look=-4, flip=True, **LIZZIE)
    return S(sh, o, 'push')
@b
def _c3_02(sh):
    o = parlor() + person(X(.5), FY + 30, P * 1.1, expr='neutral', **LIZZIE)
    for i, (x, t) in enumerate(((.16, 'version 1'), (.84, 'version 2'), (.5, 'version 3?'))):
        y = Y(.2) if i < 2 else Y(.08)
        o += popin(notebook(X(x), y + 40, t, 220, 130, rot=[-4, 4, 0][i]), .3 + i * .5, (X(x), y)); fx('paper', sh, .3 + i * .5, .5)
    return S(sh, o, 'push')
@b
def _c3_03(sh):
    o = parlor() + person(X(.28), FY + 30, P * .95, expr='angry', look=5, **OFFICER)
    o += person(X(.62), feet_for(Y(.48), 2.2), 2.2, expr='neutral', **LIZZIE)
    o += boxpop(sh, X(.86), Y(.14), 'NO TEARS', 'tear', fill='#5E6B78', size=36)
    return S(sh, o, 'push', 1.06, o=(X(.62), Y(.48)))
@b
def _c3_04(sh):
    o = drugstore() + person(X(.72), FY - 40, P, expr='neutral', flip=True, **CLERK) + person(X(.3), FY + 60, P, expr='surprised', look=5, arms='hold', **OFFICER) + poison(X(.56), Y(.66) - 6, 1.1)
    return S(sh, o, cam=punch(wt(sh, 'prussic'), 1.5, .6), o=(X(.56), Y(.6)))
@b
def _c3_05(sh):
    o = cellar() + lantern_glow(X(.56), Y(.5)) + hatchet_head(X(.66), Y(.5) - 14, 1.2) + person(X(.3), FY + 40, P, expr='surprised', arms='hold', look=6, **dict(OFFICER, extras=badge2())) + lantern(X(.3) + 60, FY - 110, 1)
    return S(sh, o, 'push', 1.06)
@b
def _c3_06(sh):
    o = cellar() + lantern_glow(X(.5), Y(.5), 400) + hatchet_head(X(.5), Y(.52), 3.2)
    o += boxpop(sh, X(.5), Y(.16), 'CLEAN BLADE', 'clean', fill='#5E6B78', size=44) + popin(text(X(.82), Y(.5), '?', 180, SCRIPT_B, '#F2EBD0'), 1.0, (X(.82), Y(.5)))
    return S(sh, o, 'push', 1.06)
@b
def _c3_07(sh):
    o = wall_paper('#C9C2B0') + table(X(.5), FY - 70, 600) + person(X(.3), FY + 30, P, expr='neutral', **BLAISDELL) + person(X(.72), FY + 30, P, expr='worried', flip=True, **LIZZIE)
    o += boxpop(sh, X(.18), Y(.14), '5 DAYS LATER', 'Five', size=36) + boxpop(sh, X(.8), Y(.14), 'TESTIFIED 3 DAYS', 'three', fill=RED, size=36)
    return S(sh, o, 'push')
@b
def _c3_08(sh):
    o = fill_bg('#4A3324')
    for i in range(3):
        x = X(.26 + i * .24)
        o += document(x, Y(.52), 260, 340, 'INQUEST', 8, rot=[-6, 3, -2][i])
        o += popin(text(x + 50, Y(.5), '?', 90, SCRIPT_B, RED), .4 + i * .5, (x + 50, Y(.5))); fx('pop', sh, .4 + i * .5, .4)
    return S(sh, o, 'push', 1.06)
@b
def _c3_09(sh): return t_stat(sh, 'ONLY TIME', 'SHE TESTIFIED UNDER OATH IN COURT', wall_paper('#C9C2B0') + witness_chair(X(.5), FY + 40, 1.0), word='only', col=RED)
@b
def _c3_10(sh):
    st, en, d = span(sh)
    o = second_street(s=1.0, house_x=X(.72))
    o += G(person(X(.5), FY + 50, P, expr='determined', walk=(0, d), **OFFICER) + person(X(.38), FY + 50, P, expr='sad', walk=(0, d), **LIZZIE), [[0, {'tx': X(.1)}], [d, {'tx': -X(.25)}, 'l']])
    o += popin(calendar(X(.14), Y(.3), 'AUGUST 1892', circle=10, w=220), wt(sh, 'August'), (X(.14), Y(.3))); fx('ding', sh, wt(sh, 'August'))
    return S(sh, o)
@b
def _c3_11(sh):
    o = cell() + sitting(X(.32), FY + 10, P, LIZZIE, expr='sad')
    o += f'<path d="M{X(.08)} {Y(.92)} H{X(.6)}" stroke="#F2EBD0" stroke-width="4"/>' + caps(X(.34), Y(.96), '9.5 FT', 26, '#F2EBD0')
    o += bars_front() + boxpop(sh, X(.8), Y(.6), '9 MONTHS', 'nine', fill=RED, size=44) + boxpop(sh, X(.8), Y(.78), '9.5 x 7.5 FT', 'feet', size=36)
    return S(sh, o, 'push')
@b
def _c3_12(sh):
    tt = wt(sh, 'probably')
    o = wall_paper('#C9C2B0') + table(X(.5), FY - 90, 520) + person(X(.5), FY - 20, P, expr='determined', **BLAISDELL)
    o += label(sh, X(.18), Y(.14), 'Judge Josiah Blaisdell', (X(.44), FY - 20 - 270 * P), wt(sh, 'Judge'))
    return S(sh, o + gbub(sh, X(.8), Y(.2), 'Probably\nguilty.', tail=(X(.56), Y(.34)), t0=tt), 'push')
@b
def _c3_13(sh):
    o = fill_bg('#232326') + stage(X(.5), FY) + G(dress(X(.5), FY - 40, 1.6), fade(.2, .5))
    fx('boom', sh, .1, .4)
    return S(sh, o, 'push', 1.06)
@b
def _c3_14(sh): return spot(sh, dict(ALICE, expr='worried', arms='hold'), 'Alice Russell')
@b
def _c3_15(sh):
    tt = wt(sh, 'burned')
    o = kitchen() + stove(X(.6), FY + 20, 1.3, True, kf_fire=fade(tt, .4)) + person(X(.3), FY + 40, P, expr='neutral', arms='present', look=5, **LIZZIE)
    o += G(dress(X(.46), FY - 120, .5), [[0, {'o': 1}], [tt, {'o': 1, 'tx': 0}], [tt + .6, {'o': 0, 'tx': 80}, 'i']])
    o += boxpop(sh, X(.18), Y(.12), 'THE SUNDAY AFTER', 'Sunday', size=34)
    fx('whoosh', sh, tt, .4)
    return S(sh, o, 'push')
@b
def _c3_16(sh):
    o = kitchen() + person(X(.36), FY + 40, P * 1.1, expr='neutral', arms='hold', **LIZZIE) + dress(X(.5), FY - 40, .7)
    return S(sh, o + gbub(sh, X(.7), Y(.2), 'basically: Just\nold paint.', tail=(X(.4), Y(.36))), 'push')
# ---- CH4
@b
def _c4_01(sh):
    hz = Y(.8)
    o = fill_bg('#C9D3DA') + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#9A938A"/>' + courthouse_nb(X(.5), hz, .95) + crowd(-40, X(.3), hz + 60, 2, .7, seed=4) + crowd(X(.7), W() + 40, hz + 60, 2, .7, seed=5)
    return t_place(sh, o, 'New Bedford, June 1893.')
@b
def _c4_02(sh):
    o = fill_bg('#4A3324')
    for i, (x, y, r, h) in enumerate(((.25, .45, -8, 'THE BORDEN TRIAL'), (.55, .5, 4, 'LIZZIE IN COURT'), (.78, .42, -3, 'ALL EYES ON\nNEW BEDFORD'))):
        o += popin(newspaper(X(x), Y(y), 420, 300, h, '', '', rot=r, masthead='THE DAILY PAPER'), .2 + i * .35, (X(x), Y(y))); fx('paper', sh, .2 + i * .35, .5)
    return S(sh, o, 'push', 1.06)
@b
def _c4_03(sh):
    t2 = wt(sh, 'Others')
    o = fill_bg('#4A3324') + newspaper(X(.28), Y(.5), 480, 420, 'A VENGEFUL\nHARPY', '', '', rot=-4, masthead='ONE PAPER')
    o += popin(newspaper(X(.72), Y(.5), 480, 420, 'A SPOTLESS\nCHRISTIAN WOMAN', '', '', rot=3, masthead='ANOTHER PAPER'), t2, (X(.72), Y(.5))); fx('paper', sh, t2, .6)
    return S(sh, o, 'push', 1.04)
@b
def _c4_04(sh):
    o = court_scene(False) + person(X(.4), FY + 40, P * 1.05, expr='determined', arms='point_r', **KNOWLTON) + table(X(.4), FY - 40, 340)
    o += label(sh, X(.76), Y(.14), 'Hosea Knowlton, D.A.', (X(.44), FY + 40 - 270 * P * 1.05), wt(sh, 'Hosea'))
    return S(sh, o, 'push')
@b
def _c4_05(sh):
    o = court_scene(False) + person(X(.36), FY + 40, P * 1.05, expr='smug', **GOVERNOR) + person(X(.62), FY + 40, P, expr='neutral', **LIZZIE_BLACK) + table(X(.5), FY - 40, 520)
    o += label(sh, X(.16), Y(.14), 'a former governor', (X(.34), FY + 40 - 270 * P * 1.05), wt(sh, 'former'))
    return S(sh, o, 'push')
@b
def _c4_06(sh):
    tt = wt(sh, 'appointed')
    o = court_scene(True) + G(arrow(X(.12), Y(.12), X(.36), Y(.3), RED, 30), wipe(tt, .4)) + boxpop(sh, X(.24), Y(.08), 'APPOINTED BY THE GOVERNOR', tt=tt + .3, fill=RED, size=28)
    return S(sh, o, 'push')
@b
def _c4_07(sh):
    o = court_scene(False) + jurybox(X(.14), FY + 40, 6, .8)
    pitch = f'<path d="M0 0 V-120 M-20 -120 V-150 M0 -120 V-154 M20 -120 V-150 M-20 -120 H20" stroke="{INK}" stroke-width="5" fill="none"/>'
    o += boxpop(sh, X(.2), Y(.12), '12 MEN', 'twelve', size=40) + boxpop(sh, X(.5), Y(.12), 'HALF FARMERS', 'farmers', fill=GREEN, size=36)
    o += popin(g(X(.5) + 140, Y(.2) + 60, .6, pitch), wt(sh, 'farmers'), (X(.6), Y(.2)))
    o += boxpop(sh, X(.8), Y(.12), 'NO ONE FROM FALL RIVER', 'Nobody', fill=RED, size=30)
    return S(sh, o, 'push')
@b
def _c4_08(sh):
    o = fill_bg('#A9C9DA') + courthouse_nb(X(.5), Y(.8), .8) + f'<rect x="-200" y="{Y(.8)}" width="{W() + 400}" height="{H()}" fill="#9A938A"/>'
    for i, x in enumerate((.2, .4, .62, .82)):
        o += person(X(x), FY + 60, P * .9, expr='determined', arms='up' if i % 2 else 'hold', skin='white', suit=['maroon', 'navy', 'olive', 'pink'][i], hair='bun', hair_col=['brown', 'black', 'auburn', 'grey'][i], tie=None, lapels=False)
    o += boxpop(sh, X(.5), Y(.12), 'NO WOMEN ON JURIES', 'Women', fill=RED, size=38)
    return S(sh, o, 'pan')
@b
def _c4_09(sh):
    st, en, d = span(sh)
    o = court_scene(False) + table(X(.5), FY - 60, 700)
    for i, it in enumerate((document(0, -60, 80, 100, '', 3), poison(0, 0, .8), hatchet_head(0, -20, .8))):
        x = X(.32 + i * .18)
        o += G(g(x, FY - 64, 1, it), [[0, {'ty': 0, 'o': 1}], [.4 + i * .4, {'ty': 0}], [.9 + i * .4, {'ty': 200, 'o': 0}, 'i']])
        fx('whoosh', sh, .4 + i * .4, .3)
    return S(sh, o, 'push')
@b
def _c4_10(sh):
    o = fill_bg('#4A3324') + document(X(.5), Y(.5), 380, 480, 'INQUEST TESTIMONY', 9)
    return S(sh, o + slam_stamp(sh, X(.5), Y(.55), 'RULED OUT', wt(sh, 'never'), size=70), 'push', 1.06)
@b
def _c4_11(sh):
    o = fill_bg('#4A3324') + poison(X(.5), Y(.8), 2.8)
    return S(sh, o + slam_stamp(sh, X(.5), Y(.42), 'RULED OUT', wt(sh, 'Out'), size=70), 'push', 1.04)
@b
def _c4_12(sh):
    o = wall_paper('#DCE3E6', '#C9D3DA') + table(X(.5), FY - 60, 760) + person(X(.24), FY + 30, P, expr='neutral', arms='hold', **dict(CLERK, glasses=True, hair='bald', hair_col='grey'))
    o += hatchet_head(X(.5), FY - 80, .9) + hatchet_head(X(.66), FY - 84, .9, rot=8) + g(X(.58), FY - 160, 1, f'<circle r="44" fill="#DCEFF7" stroke="{INK}" stroke-width="6" opacity=".9"/><path d="M30 30 L70 70" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>')
    o += label(sh, X(.14), Y(.12), 'a Harvard chemist', (X(.24), FY + 30 - 270 * P), wt(sh, 'Harvard')) + boxpop(sh, X(.78), Y(.14), 'NO BLOOD FOUND', 'no', fill=GREEN, size=36)
    return S(sh, o, 'push')
@b
def _c4_13(sh): return S(sh, court_scene(False) + witness_chair(X(.5), FY + 40, 1.4) + boxpop(sh, X(.5), Y(.12), 'NEVER TESTIFIED', 'never', fill='#5E6B78', size=40), 'push', 1.08)
@b
def _c4_14(sh):
    fl = f'<path d="M30 -120 l14 -40 M40 -120 l20 -34 M24 -120 l0 -44" stroke="#3F9A50" stroke-width="4"/><circle cx="44" cy="-162" r="10" fill="#E8A0B0" stroke="{INK}" stroke-width="2"/><circle cx="60" cy="-156" r="9" fill="#F4F1EA" stroke="{INK}" stroke-width="2"/><circle cx="24" cy="-166" r="9" fill="#E8A0B0" stroke="{INK}" stroke-width="2"/>'
    fan = '<path d="M-34 -110 L-80 -150 Q-60 -170 -40 -166 Z" fill="#2B2C30" stroke="#161616" stroke-width="2"/>'
    o = court_scene(False) + person(X(.5), feet_for(Y(.46), 1.9), 1.9, expr='neutral', arms='hold', **dict(LIZZIE_BLACK, extras=hicollar('#FFFFFF') + fl + fan))
    return S(sh, o, 'push', 1.05, o=(X(.5), Y(.46)))
@b
def _c4_15(sh): return news(sh, 'MISS BORDEN IN COURT', 'quiet, modest and well-bred', 'quiet', 'ONE PAPER, 1893')
@b
def _c4_16(sh):
    o = court_scene(False) + jurybox(X(.5), FY + 40, 4, .8, 'closed') + person(X(.24), FY + 40, P, expr='talk', arms='point_r', **KNOWLTON)
    o += clock(X(.86), Y(.2), 56, 5, 0) + boxpop(sh, X(.66), Y(.12), '5 HOURS', 'five', fill=RED, size=40)
    return S(sh, o, 'pan')
@b
def _c4_17(sh):
    t2 = wt(sh, 'plea')
    o = court_scene(True, ['talk', 'neutral', 'neutral'])
    o += popin(newspaper(X(.8), Y(.74), 360, 260, 'THE CHARGE', 'a plea for the innocent', '', rot=4, masthead='A MAJOR PAPER'), t2 - .4, (X(.8), Y(.74))); fx('paper', sh, t2 - .4)
    return S(sh, o, 'push')
@b
def _c4_18(sh):
    o = wall_paper('#C9C2B0') + door(X(.28), FY - 330, 190, 330, '#5A3A28') + sign(X(.28) + 95, FY - 370, 'JURY ROOM', size=26, fill='#F2EBD0')
    o += clock(X(.72), Y(.4), 110, 3, 30) + boxpop(sh, X(.72), Y(.8), 'ABOUT 90 MINUTES', '90', fill='#5E6B78', size=40)
    return S(sh, o, 'push')
@b
def _c4_19(sh):
    o = wall_paper('#C9C2B0') + table(X(.5), FY - 50, 900)
    for i in range(5):
        o += sitting(X(.16 + i * .17), FY + 20, P * .85, dict(skin='white', suit=['black', 'brown', 'grey', 'navy', 'olive'][i], hair=['side', 'bald', 'swoop', 'curly', 'side'][i], hair_col=['dark', 'grey', 'brown', 'black', 'grey'][i], tie=None), expr=['closed', 'smug', 'neutral', 'closed', 'happy'][i])
    o += clock(X(.5), Y(.14), 50, 4, 0, kf_hand=[[0, {'r': 0}], [span(sh)[2], {'r': 360}, 'l']]) + boxpop(sh, X(.82), Y(.12), 'WAITING...', 'waited', fill='#5E6B78', size=34)
    return S(sh, o, 'push')
@b
def _c4_20(sh):
    tt = wt(sh, 'Not')
    o = court_scene(False) + jurybox(X(.12), FY + 40, 4, .8) + person(X(.76), feet_for(Y(.5), 1.6), 1.6, expr='surprised', **LIZZIE_BLACK)
    o += popin(calendar(X(.5), Y(.24), 'JUNE 1893', circle=19, w=220), .2, (X(.5), Y(.24)))
    return S(sh, o + slam_stamp(sh, X(.46), Y(.58), 'NOT GUILTY', tt, size=80, col=GREEN), cam=shake(tt + .12, 8, .3))
# ---- CH5
@b
def _c5_01(sh):
    st, en, d = span(sh)
    trunk = '<rect x="36" y="-76" width="56" height="40" rx="4" fill="#6B4A2E" stroke="#161616" stroke-width="3"/>'
    hz = Y(.82)
    o = fill_bg('#A9C9DA') + f'<path d="M-200 {hz} L{W() + 200} {Y(.4)} V{H() + 200} H-200 Z" fill="#7DA05E" stroke="{INK}" stroke-width="3"/>' + maplecroft(X(.86), Y(.44), .5)
    o += G(person(X(.3), hz - 30, P * .9, expr='happy', walk=(0, d), **dict(LIZZIE, extras=hicollar() + trunk)) + person(X(.18), hz, P * .9, expr='neutral', walk=(0, d), **dict(EMMA, extras=hicollar() + trunk)),
           [[0, {'tx': 0, 'ty': 0}], [d, {'tx': X(.25), 'ty': -Y(.16)}, 'l']])
    return S(sh, o)
@b
def _c5_02(sh): return S(sh, hill_street() + popin(post_sign(X(.2), FY + 70, 'MAPLECROFT', 26), wt(sh, 'Maplecroft'), (X(.2), Y(.6))), 'pull')
@b
def _c5_03(sh):
    tt = wt(sh, 'Lizbeth')
    o = info_bg() + person(X(.5), FY + 40, P * 1.1, expr='smug', **LIZZIE)
    o += sign(X(.26), Y(.24), 'LIZZIE', size=44, fill='#F2EBD0') + G(f'<path d="M{X(.26) - 90} {Y(.24)} H{X(.26) + 90}" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>', wipe(tt - .3, .3))
    o += popin(sign(X(.74), Y(.24), 'LIZBETH', size=44, fill='#F2EBD0'), tt, (X(.74), Y(.24))); fx('ding', sh, tt)
    return S(sh, o, 'push')
@b
def _c5_05(sh):
    o = church() + pew(FY + 60) + pew(FY - 80)
    o += sitting(X(.5), FY + 20, P * .9, LIZZIE_BLACK, expr='sad')
    o += ''.join(sitting(X(x), FY - 120, P * .8, dict(skin='grey', suit='grey', hair='none', tie=None, lapels=False), expr='neutral', look=(-5 if x > .5 else 5)) for x in (.08, .16, .84, .92))
    return S(sh, o, 'pan')
@b
def _c5_06(sh):
    o = hill_street(night=True)
    for i in range(5):
        x0, x1 = X(.05 + i * .02), X(.4 + i * .08)
        o += G(f'<ellipse cx="{x0}" cy="{Y(.9)}" rx="12" ry="15" fill="#F4F1EA" stroke="{INK}" stroke-width="2"/>', [[0, {'o': 0}], [.3 + i * .35, {'o': 1, 'tx': 0, 'ty': 0}], [.8 + i * .35, {'tx': x1 - x0, 'ty': -Y(.4), 'o': 1}, 'o'], [.84 + i * .35, {'o': 0}]])
        fx('click', sh, .8 + i * .35, .5)
    o += crowd(-60, X(.22), H() + 40, 1, .9, seed=9, hats=0)
    return S(sh, o, 'push')
@b
def _c5_07(sh):
    o = fill_bg('#D9CBB0') + document(X(.36), Y(.5), 380, 460, 'WARRANT', 8, rot=-4) + boxpop(sh, X(.36), Y(.1), '1897 · PROVIDENCE', '1897', size=34)
    return S(sh, o + slam_stamp(sh, X(.74), Y(.5), 'NEVER TRIED', wt(sh, 'never'), size=56, col='#2F4A6B'), 'push')
@b
def _c5_08(sh):
    o = hill_cemetery(snow=False) + monument(X(.5), FY + 60, 1.3) + boxpop(sh, X(.8), Y(.2), 'MORE THAN $2,000', '$2,000', fill=GREEN, size=36)
    return S(sh, o, 'push')
@b
def _c5_09(sh):
    st, en, d = span(sh)
    case = '<rect x="36" y="-80" width="60" height="44" rx="6" fill="#3A2C24" stroke="#161616" stroke-width="3"/>'
    o = hill_street() + G(person(X(.5), FY + 50, P, expr='sad', walk=(0, d), **dict(EMMA, extras=hicollar() + case)), [[0, {'tx': 0}], [d, {'tx': -X(.4)}, 'l']])
    return S(sh, o + boxpop(sh, X(.84), Y(.14), '1905', '1905', size=48))
@b
def _c5_10(sh):
    t2 = wt(sh, 'Emma')
    o = fill_bg('#232326') + curtain(-20, -20, X(.28), H() + 40) + curtain(X(.72), -20, X(.3), H() + 40, side='l') + stage(X(.42), FY)
    o += person(X(.42), FY, P * 1.05, expr='grin', arms='up', **ACTRESS) + label(sh, X(.16), Y(.12), "Nance O'Neil", (X(.4), FY - 290 * P), wt(sh, 'Nance'))
    o += popin(person(X(.8), FY + 60, P, expr='angry', arms='cross', flip=True, **EMMA), t2, (X(.8), Y(.6)))
    return S(sh, o, 'push')
@b
def _c5_11(sh): return close(sh, dict(EMMA, expr='determined'), wall_paper() + f'<rect x="-200" y="{Y(.83)}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>', side=1)
@b
def _c5_12(sh):
    o = fill_bg(NIGHT_SKY) + stars(50) + small_house(X(.25), Y(.86), 1.1, '#C9B79A', True) + maplecroft(X(.72), Y(.86), .65, True)
    o += f'<rect x="{X(.5) - 3}" y="0" width="6" height="{H()}" fill="#F2EBD0" opacity=".4"/>'
    return S(sh, o, 'push', 1.04)
@b
def _c5_13(sh):
    o = hill_street(night=True) + popin(calendar(X(.14), Y(.3), 'JUNE 1927', circle=0, w=220), wt(sh, 'June'), (X(.14), Y(.3))); fx('ding', sh, wt(sh, 'June'), .4)
    return S(sh, o, 'push')
@b
def _c5_14(sh):
    st, en, d = span(sh)
    o = fill_bg('#1E2230') + candle(X(.36), Y(.7), 1.8) + G(candle(X(.64), Y(.7), 1.8), [[0, {'o': 1}], [d * .6, {'o': 1}], [d * .8, {'o': .25}]])
    return S(sh, o + boxpop(sh, X(.5), Y(.16), '9 DAYS LATER', 'nine', fill='#5E6B78', size=44), 'push')
@b
def _c5_15(sh):
    o = hill_cemetery(snow=False, grey=True) + monument(X(.3), FY + 50, .9) + gravestone(X(.62), FY + 60, 1.0, 'LIZBETH', '#B4B6B8')
    return S(sh, o + boxpop(sh, X(.8), Y(.16), 'NO ONE INVITED', 'invited', fill='#5E6B78', size=34), 'push', 1.06)
# ---- EPILOGUE
@b
def _e01(sh): return S(sh, chalkboard('Lizzie Borden took an axe') + popin(text(X(.84), Y(.24), '?', 140, SCRIPT_B, '#F2D35C'), wt(sh, 'Nobody'), (X(.84), Y(.24))), 'push', 1.05)
@b
def _e02(sh):
    o = fill_bg('#4A3324') + newspaper(X(.5), Y(.52), 620, 460, 'FILLER', 'a little rhyme', '', rot=-3, masthead='A NEWSPAPER, 1894')
    return S(sh, o + boxpop(sh, X(.84), Y(.16), '1894', '1894', size=50) + boxpop(sh, X(.18), Y(.16), '< 1 YEAR AFTER', 'year', fill=RED, size=30), 'push', 1.08)
@b
def _e03(sh):
    t1, t2 = wt(sh, 'hatchet'), wt(sh, 'stepmother')
    o = chalkboard('', text(X(.36), Y(.3), 'AXE', 72, SCRIPT, '#F4F1EA') + text(X(.36), Y(.52), 'MOTHER', 72, SCRIPT, '#F4F1EA'))
    o += G(f'<path d="M{X(.26)} {Y(.3)} H{X(.46)}" stroke="{RED}" stroke-width="10"/>', wipe(t1 - .2, .3)) + popin(text(X(.66), Y(.3), 'HATCHET', 72, SCRIPT, '#F2D35C'), t1, (X(.66), Y(.3)))
    o += G(f'<path d="M{X(.22)} {Y(.52)} H{X(.5)}" stroke="{RED}" stroke-width="10"/>', wipe(t2 - .2, .3)) + popin(text(X(.7), Y(.52), 'STEPMOTHER', 64, SCRIPT, '#F2D35C'), t2, (X(.7), Y(.52)))
    return S(sh, o, 'push', 1.04)
@b
def _e04(sh): return S(sh, chalkboard('Lizzie Borden took an axe') + slam_stamp(sh, X(.5), Y(.46), 'NOT GUILTY', wt(sh, 'not'), size=80, col=GREEN), 'push')
@b
def _e05(sh):
    o = second_street(s=1.15) + popin(sign(X(.5), Y(.16), 'BED & BREAKFAST · MUSEUM', size=30, fill='#F2EBD0'), .4, (X(.5), Y(.16)))
    return S(sh, o + boxpop(sh, X(.14), Y(.3), '1996', '1996', size=46), 'push')
@b
def _e06(sh):
    o = second_street(s=1.15) + popin(g(X(.2), FY + 60, 1, f'<rect x="-6" y="-160" width="12" height="160" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>' + sign(0, -170, 'SOLD', size=40, fill=RED, col='#FFFFFF')), .3, (X(.2), Y(.6)))
    return S(sh, o + boxpop(sh, X(.84), Y(.14), '2021', '2021', size=46) + boxpop(sh, X(.84), Y(.28), 'GHOST TOUR COMPANY', 'ghost', fill='#5B4A7A', size=26), 'push')
@b
def _e07(sh):
    st, en, d = span(sh)
    t1, t2, t3 = wt(sh, 'flickering'), wt(sh, 'doors'), wt(sh, 'giggling')
    o = upstairs(door_open=True, dark=True) + G(overlay_dark(.5), [[t1, {'o': 0}]] + [[t1 + k * .12, {'o': (k % 2) * 1.0}, 'h'] for k in range(1, 7)] + [[t1 + .9, {'o': 0}, 'h']])
    o += G(f'<path d="M{X(.5) - 90} {Y(.84) - 380} L{X(.5) - 50} {Y(.84) - 360} V{Y(.84) - 10} L{X(.5) - 90} {Y(.84)} Z" fill="#6B4A31" stroke="{INK}" stroke-width="3"/>', [[t2, {'sx': 1}], [t2 + .6, {'sx': -.3}, 'o']], (X(.5) - 90, Y(.6)))
    o += popin(ghost_marks(X(.24), Y(.3), 'hee hee', 44), t3, (X(.24), Y(.3))) + popin(ghost_marks(X(.8), Y(.22), 'hee', 40), t3 + .3, (X(.8), Y(.22)))
    fx('click', sh, t1, .4); fx('whoosh', sh, t2, .3)
    return S(sh, o, 'push')
@b
def _e08(sh):
    o = upstairs(dark=True) + lantern_glow(X(.36), Y(.5)) + person(X(.36), FY + 60, P * 1.1, expr='surprised', look=-6, arms='hold', **GUIDE) + lantern(X(.36) + 60, FY - 100)
    o += popin(ghost_marks(X(.66), Y(.3), 'pssst...', 44), wt(sh, 'whispers'), (X(.66), Y(.3))) + label(sh, X(.14), Y(.12), 'a guide', (X(.32), FY + 60 - 290 * P), .3)
    return S(sh, o, 'push')
@b
def _e09(sh):
    o = upstairs(dark=True) + G(nightgown(X(.66), FY + 60, P), fade(.5, .6)) + person(X(.24), FY + 60, P, expr='shocked', look=6, skin='white', suit='teal', hair='buzz', hair_col='brown', tie=None, lapels=False)
    o += popin(label_arrow(X(.86), Y(.14), 'the owner?', (X(.68), Y(.44)), 36), wt(sh, 'him'), (X(.86), Y(.14)))
    return S(sh, o, 'push')
@b
def _e10(sh): return close(sh, dict(OWNER, expr='neutral'), host_wall(), side=1)
@b
def _e11(sh):
    o = upstairs() + popin(booking_card(X(.82), Y(.3), 'MOST\nREQUESTED', 1.4), wt(sh, 'requested'), (X(.84), Y(.3))); fx('ding', sh, wt(sh, 'requested'))
    return S(sh, o, cam=push(span(sh)[2], 1.12), o=(X(.5), Y(.5)))
@b
def _e12(sh):
    st, en, d = span(sh)
    bits = [chalkboard('Lizzie Borden took an axe'), yard() + barn(X(.5), Y(.8), 1.2), kitchen() + stove(X(.5), FY + 20, 1.4, True),
            court_scene(True), hill_street(night=True)]
    lay = ''
    for i, b_ in enumerate(bits):
        t0, t1 = i * d / len(bits), (i + 1) * d / len(bits)
        lay += G(b_ + f'<rect x="-200" y="-200" width="{W() + 400}" height="{H() + 400}" fill="#C9B26A" opacity=".18"/>', [[t0 - .001, {'o': 0}], [t0, {'o': 1}, 'h'], [t1 - .001, {'o': 1}], [t1, {'o': 0}, 'h']] if i else [[0, {'o': 1}], [t1 - .001, {'o': 1}], [t1, {'o': 0}, 'h']])
        fx('whoosh', sh, t0, .3)
    return S(sh, lay, 'push', 1.05)
@b
def _e13(sh):
    t1, t2, t3 = wt(sh, 'jury'), wt(sh, 'rhyme'), wt(sh, 'No')
    o = fill_bg('#1E2230') + person(X(.5), FY + 40, P * 1.2, expr='neutral', arms='hold', **LIZZIE_BLACK)
    o += boxpop(sh, X(.18), Y(.2), 'JURY: NOT GUILTY', tt=t1, fill=GREEN, size=36) + boxpop(sh, X(.82), Y(.2), 'RHYME: GUILTY', tt=t2, fill=RED, size=36) + boxpop(sh, X(.5), Y(.08), 'NO ONE ELSE CHARGED', tt=t3, fill='#5E6B78', size=36)
    return S(sh, o, 'push')
@b
def _e14(sh): return S(sh, second_street(night=True, s=1.2, lit=('u1',)), 'push', 1.08)
@b
def _e15(sh):
    ln = line(sh)
    o = host_wall() + host(X(.38), H() * 1.3, 3.0, expr='grin', arms='point_r', talk=(ln['t0'], ln['t1']))
    thumb = portrait(X(.62), Y(.2), 360, 230, f'<rect x="{X(.62)}" y="{Y(.2)}" width="360" height="230" fill="#8FAE9C"/>' + g(X(.62) + 180, Y(.2) + 220, .7, marker(0, 0, 1)))
    o += popin(thumb + caps(X(.62) + 180, Y(.2) + 260, 'THE GREENBRIER GHOST', 24, '#FFFFFF'), wt(sh, 'Greenbrier'), (X(.75), Y(.35)))
    o += popin(sign(X(.62) + 180, Y(.12), 'SUBSCRIBE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'subscribe'), (X(.75), Y(.12)))
    return S(sh, o)
@b
def _end(sh): return scene(sh['start'], sh['end'], end_card(), xin=.4)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
