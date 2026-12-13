"""The Greenbrier Ghost (1897). One builder per shot id. Violence is never shown: no body, no injury, only rooms, objects and faces."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from shotlib import *

# ---------------------------------------------------------------- cast (model sheet)
def collar(): return '<path d="M-16 -151 Q0 -138 16 -151 L12 -142 Q0 -132 -12 -142 Z" fill="#FFFFFF" stroke="#161616" stroke-width="2"/>'
def apron(): return ('<path d="M-30 -140 H30 L34 -52 H-34 Z" fill="#6B4A2E" stroke="#161616" stroke-width="3"/>'
                     '<path d="M-30 -140 L-38 -150 M30 -140 L38 -150" stroke="#161616" stroke-width="3"/>')
def shawl(): return '<path d="M-40 -150 Q0 -128 40 -150 L44 -112 Q0 -96 -44 -112 Z" fill="#A8343A" stroke="#161616" stroke-width="3"/>'
def bowtie(): return '<path d="M-12 -150 L0 -144 L12 -150 L12 -138 L0 -144 L-12 -138 Z" fill="#2F3D5C" stroke="#161616" stroke-width="2"/>'
def badge(): return f'<path d="M14 -128 l5 10 l11 1 l-8 7 l3 11 l-11 -6 l-11 6 l3 -11 l-8 -7 l11 -1 Z" fill="{GOLD}" stroke="#161616" stroke-width="1.6"/>'

ZONA = dict(skin='peach', suit=('#5E8A6A', '#4A7055'), hair='bun', hair_col='dark', tie=None, lapels=False, extras=collar())
SHUE = dict(skin='tan', suit=('#4E4A52', '#3C3940'), hair='side', hair_col='black', moustache='black', tie=None, lapels=False, extras=apron())
SHUE_SUIT = dict(skin='tan', suit='black', hair='side', hair_col='black', moustache='black', tie='#2B2C30')
MARY = dict(skin='peach', suit=('#3E3A4A', '#2E2B38'), hair='bun', hair_col='grey', tie=None, lapels=False, extras=shawl())
ANDY = dict(skin='white', suit='blue', hair='none', hat='cap', hat_col='#6E4C36', tie=None, lapels=False)
NEIGHBOUR = dict(skin='white', suit='brown', hair='bun', hair_col='brown', tie=None, lapels=False)
KNAPP = dict(skin='white', suit='black', hair='side', hair_col='grey', beard='grey', hat='bowler', hat_col='#2B2C30', tie=None)
PRESTON = dict(skin='white', suit='navy', hair='side', hair_col='dark', moustache='dark', tie='#C0392F')
GARDNER = dict(skin='white', suit='grey', hair='swoop', hair_col='brown', glasses=True, tie=None, extras=bowtie())
RUCKER = dict(skin='white', suit='brown', hair='bald', hair_col='grey', beard='white', tie='#2B2C30')
JUDGE = dict(skin='white', suit='black', hair='bald', hair_col='white', moustache='white', glasses=True, tie=None)
DEPUTY = dict(skin='white', suit='olive', hair='none', hat='fedora', hat_col='#6E4C36', tie=None, extras=badge())
DOC2 = dict(skin='white', suit='black', hair='curly', hair_col='brown', glasses=True, tie=None)
DOC3 = dict(skin='white', suit='black', hair='bald', hair_col='grey', moustache='grey', tie=None)
GZ = dict(ZONA, skin=GHOST_SKIN, suit=('#E6F0F4', '#C6D8E2'), hair_col='#DDE6EA')


def gzona(x, y, s=1, expr='sad', arms='down', op=.6, look=0):
    p = person(0, 0, 1, expr=expr, arms=arms, look=look, **GZ)
    return f'<g transform="translate({x} {y}) scale({s})" opacity="{op}"><ellipse cx="0" cy="-130" rx="95" ry="165" fill="#BFE6FF" opacity=".22"/>{p}</g>'


# ---------------------------------------------------------------- locations and props
def mountains(snow=False, dusk=False, night=False, hz=None):
    hz = hz or (Y(.74) if WIDE else Y(.64))
    skyc = NIGHT_SKY if night else ('#E7A97E' if dusk else ('#C9D3DA' if snow else '#A9D3EA'))
    far, mid = ('#2A3550', '#33405A') if night else (('#9A8AA0', '#7E7290') if dusk else (('#B8C2CC', '#9DAAB4') if snow else ('#8FAE9C', '#6F9A7A')))
    gr = '#E9EEF2' if snow else ('#2C3A3A' if night else '#7DA05E')
    o = [fill_bg(skyc)]
    if night: o += [stars(), moon(X(.82), Y(.14), 34)]
    o.append(f'<path d="M-200 {hz - 160} L{X(.15)} {hz - 250} L{X(.32)} {hz - 170} L{X(.52)} {hz - 280} L{X(.7)} {hz - 180} L{X(.88)} {hz - 260} L{W() + 200} {hz - 150} V{hz} H-200 Z" fill="{far}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    if snow:
        o.append(f'<path d="M{X(.52) - 40} {hz - 230} L{X(.52)} {hz - 280} L{X(.52) + 46} {hz - 226} L{X(.52) + 14} {hz - 238} L{X(.52)} {hz - 222} Z" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<path d="M-200 {hz - 70} Q{X(.25)} {hz - 150} {X(.5)} {hz - 80} T{W() + 200} {hz - 90} V{hz} H-200 Z" fill="{mid}" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H() + 200}" fill="{gr}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>')
    if dusk: o.append(overlay_dark(.12))
    if night: o.append(overlay_dark(.15))
    return ''.join(o)


def fence(y, x0=-40, x1=None, col='#8A6A4A'):
    x1 = x1 or W() + 40
    o = f'<path d="M{x0} {y - 40} H{x1} M{x0} {y - 70} H{x1}" stroke="{col}" stroke-width="8"/><path d="M{x0} {y - 40} H{x1} M{x0} {y - 70} H{x1}" stroke="{INK}" stroke-width="1.5" opacity=".5"/>'
    return o + ''.join(f'<rect x="{x}" y="{y - 90}" width="12" height="90" fill="{col}" stroke="{INK}" stroke-width="2.4"/>' for x in range(int(x0), int(x1), 110))


def farmhouse(x, y, s=1, snow=False, glow=False, smoke=True):
    win = '#F2D98B' if glow else '#7E95A6'
    o = (f'<rect x="-150" y="-170" width="300" height="170" fill="#EDE6D6" stroke="{INK}" stroke-width="{LW2}"/>'
         + ''.join(f'<path d="M-150 {yy} H150" stroke="#D3CAB6" stroke-width="2"/>' for yy in range(-160, 0, 18))
         + f'<path d="M-172 -170 L0 -280 L172 -170 Z" fill="{"#F4F7F9" if snow else "#6B4A3A"}" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>'
         + f'<rect x="70" y="-290" width="34" height="80" fill="#9A5A44" stroke="{INK}" stroke-width="3"/>'
         + door(-26, -110, 52, 110, '#6B4A31')
         + ''.join(f'<rect x="{wx}" y="-140" width="50" height="56" fill="{win}" stroke="{INK}" stroke-width="3"/><path d="M{wx + 25} -140 V-84 M{wx} -112 H{wx + 50}" stroke="#F4F1EA" stroke-width="4"/>' for wx in (-120, 70)))
    if smoke: o += ''.join(f'<circle cx="{87 + i * 14}" cy="{-310 - i * 30}" r="{14 + i * 5}" fill="#E8E8E8" opacity="{.7 - i * .15}"/>' for i in range(4))
    return g(x, y, s, o)


def marker(x, y, s=1, inscribed=True):
    """A generic cast-metal roadside history marker (not a copy of any real design)."""
    o = (f'<rect x="-10" y="-150" width="20" height="150" fill="#5E6670" stroke="{INK}" stroke-width="3"/>'
         f'<rect x="-130" y="-330" width="260" height="190" rx="10" fill="#2F4A6B" stroke="{INK}" stroke-width="{LW2}"/>'
         f'<rect x="-120" y="-320" width="240" height="170" rx="6" fill="none" stroke="#E9DDB2" stroke-width="3"/>'
         + caps(0, -295, 'GREENBRIER GHOST', 26, '#F2EBD0'))
    if inscribed: o += ''.join(f'<path d="M-96 {yy} H{96 - (30 if i % 3 == 2 else 0)}" stroke="#E9DDB2" stroke-width="3" opacity=".8"/>' for i, yy in enumerate(range(-268, -165, 16)))
    return g(x, y, s, o)


def road_scene(dusk=False):
    hz = Y(.74) if WIDE else Y(.64)
    o = mountains(dusk=dusk, hz=hz)
    o += f'<path d="M{X(.5) - 30} {hz} L{X(.5) - 340} {H() + 20} H{X(.5) + 340} L{X(.5) + 30} {hz} Z" fill="#6A6A6E" stroke="{INK}" stroke-width="3"/>'
    o += ''.join(f'<path d="M{X(.5)} {hz + 10 + i * 40} V{hz + 30 + i * 40}" stroke="#F2D35C" stroke-width="{4 + i}"/>' for i in range(5))
    return o


def anvil(x, y, s=1):
    return g(x, y, s, f'<path d="M-70 -70 H60 Q90 -70 100 -54 H40 L30 -40 H-40 L-50 -54 Q-70 -56 -70 -70 Z" fill="#4A4E56" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M-24 -40 H24 L34 0 H-34 Z" fill="#3A3E45" stroke="{INK}" stroke-width="3"/>')


def forge(night=False):
    hz = Y(.8) if WIDE else Y(.72)
    o = [fill_bg('#3A2A24'), ''.join(f'<path d="M{x} -200 V{hz}" stroke="#2E211C" stroke-width="4"/>' for x in range(0, int(W()) + 80, 70))]
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#2A2320"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>')
    fx_ = X(.8) if WIDE else X(.7)
    o.append(f'<rect x="{fx_ - 110}" y="{hz - 130}" width="220" height="130" fill="#6E6A66" stroke="{INK}" stroke-width="3"/>'
             f'<ellipse cx="{fx_}" cy="{hz - 130}" rx="100" ry="22" fill="#E8772E" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M{fx_ - 60} {hz - 132} Q{fx_ - 40} {hz - 200} {fx_ - 20} {hz - 140} Q{fx_} {hz - 230} {fx_ + 24} {hz - 140} Q{fx_ + 46} {hz - 190} {fx_ + 64} {hz - 132} Z" fill="#F7B13C" stroke="{INK}" stroke-width="2"/>'
             f'<ellipse cx="{fx_}" cy="{hz - 180}" rx="220" ry="160" fill="#F7A23C" opacity=".14"/>')
    o.append(''.join(g(X(.1) + i * 50, Y(.2), 1, f'<path d="M0 0 V50" stroke="{INK}" stroke-width="3"/><path d="M-12 50 Q0 80 12 50" fill="none" stroke="#9A9EA6" stroke-width="7"/>') for i in range(4)))
    return ''.join(o)


def plank_room(night=True, hz=None):
    hz = hz or (Y(.8) if WIDE else Y(.72))
    wall = '#3A3448' if night else '#C9A77E'
    o = [fill_bg(wall), ''.join(f'<path d="M{x} -200 V{hz}" stroke="{"#2E293A" if night else "#A8875E"}" stroke-width="3"/>' for x in range(0, int(W()) + 80, 64))]
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD_D if night else WOOD}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>')
    o.append(window(X(.66) if WIDE else X(.55), Y(.12), 200 if WIDE else 220, 180, 'night' if night else 'sky'))
    if night: o.append(overlay_dark(.2))
    return ''.join(o)


def candle(x, y, s=1, glow=True):
    o = (f'<ellipse cx="0" cy="-70" rx="120" ry="110" fill="#F7D35C" opacity=".16"/>' if glow else '') + \
        (f'<rect x="-30" y="-6" width="60" height="8" rx="4" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><rect x="-10" y="-54" width="20" height="50" fill="#F4F1EA" stroke="{INK}" stroke-width="2.4"/>'
         f'<path d="M0 -84 Q12 -66 0 -56 Q-12 -66 0 -84 Z" fill="#F7B13C" stroke="{INK}" stroke-width="2"/>')
    return g(x, y, s, o)


def bed97(cx, y, w=360, quilt='#7C5A8A'):
    return (f'<rect x="{cx - w / 2 - 12}" y="{y - 170}" width="22" height="170" fill="{WOOD}" stroke="{INK}" stroke-width="{LW2}"/>'
            f'<rect x="{cx + w / 2 - 10}" y="{y - 110}" width="22" height="110" fill="{WOOD}" stroke="{INK}" stroke-width="{LW2}"/>'
            f'<rect x="{cx - w / 2}" y="{y - 80}" width="{w}" height="54" rx="8" fill="#F5F1E6" stroke="{INK}" stroke-width="{LW2}"/>'
            f'<path d="M{cx - w / 2 + 80} {y - 86} H{cx + w / 2} V{y - 26} H{cx - w / 2 + 80} Z" fill="{quilt}" stroke="{INK}" stroke-width="{LW2}"/>'
            + ''.join(f'<path d="M{cx - w / 2 + 80 + k} {y - 86} V{y - 26}" stroke="#5E4470" stroke-width="2"/>' for k in range(40, int(w) - 80, 40))
            + f'<ellipse cx="{cx - w / 2 + 44}" cy="{y - 94}" rx="40" ry="18" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/>')


def mary_bedroom(night=True):
    hz = Y(.8) if WIDE else Y(.72)
    bx = X(.36) if WIDE else X(.5)
    return plank_room(night, hz) + bed97(bx, hz + 6, 380 if WIDE else 420) + candle(X(.6) if WIDE else X(.84), hz - 80, 1.1) + \
        f'<rect x="{(X(.6) if WIDE else X(.84)) - 50}" y="{hz - 80}" width="100" height="80" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>'


def schoolhouse(x, y, s=1, glow=False):
    win = '#F2D98B' if glow else '#7E95A6'
    o = (f'<rect x="-170" y="-180" width="340" height="180" fill="#F1ECE2" stroke="{INK}" stroke-width="{LW2}"/>'
         f'<path d="M-190 -180 L0 -280 L190 -180 Z" fill="#8E3A32" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>'
         f'<rect x="-26" y="-370" width="52" height="100" fill="#F1ECE2" stroke="{INK}" stroke-width="3"/><path d="M-40 -370 L0 -410 L40 -370 Z" fill="#8E3A32" stroke="{INK}" stroke-width="3"/>'
         f'<path d="M-12 -330 Q0 -356 12 -330 Z" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>' + door(-30, -120, 60, 120, '#7A5236')
         + ''.join(f'<rect x="{wx}" y="-150" width="46" height="70" fill="{win}" stroke="{INK}" stroke-width="3"/>' for wx in (-140, -86, 40, 94)))
    return g(x, y, s, o)


def courthouse(x, y, s=1):
    o = (f'<rect x="-260" y="-260" width="520" height="260" fill="#A8513C" stroke="{INK}" stroke-width="{LW2}"/>'
         + ''.join(f'<path d="M-260 {yy} H260" stroke="#8E4231" stroke-width="2"/>' for yy in range(-250, 0, 16))
         + f'<path d="M-140 -260 L0 -340 L140 -260 Z" fill="#F1ECE2" stroke="{INK}" stroke-width="{LW2}"/>'
         + ''.join(f'<rect x="{cx - 14}" y="-260" width="28" height="230" fill="#F1ECE2" stroke="{INK}" stroke-width="3"/>' for cx in (-110, -40, 40, 110))
         + f'<rect x="-150" y="-30" width="300" height="30" fill="#D8D2C4" stroke="{INK}" stroke-width="3"/>'
         + f'<rect x="-30" y="-420" width="60" height="80" fill="#F1ECE2" stroke="{INK}" stroke-width="3"/><path d="M-40 -420 L0 -470 L40 -420 Z" fill="#5E6670" stroke="{INK}" stroke-width="3"/>'
         + f'<circle cx="0" cy="-384" r="18" fill="#FFFFFF" stroke="{INK}" stroke-width="2.4"/><path d="M0 -384 V-396 M0 -384 H9" stroke="{INK}" stroke-width="2"/>'
         + ''.join(f'<rect x="{wx}" y="-200" width="40" height="70" fill="#7E95A6" stroke="{INK}" stroke-width="3"/>' for wx in (-240, -200, 160, 200)))
    return g(x, y, s, o)


def town(dusk=False):
    hz = Y(.8) if WIDE else Y(.7)
    o = mountains(dusk=dusk, hz=hz - 60) + f'<rect x="-200" y="{hz - 60}" width="{W() + 400}" height="{H()}" fill="#B9AE9B"/>'
    o += courthouse(X(.5), hz, .95 if WIDE else .8)
    return o + f'<path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'


def gravestone(x, y, s=1, t='', col='#A6A8AA'):
    return g(x, y, s, f'<path d="M-60 0 V-130 Q0 -190 60 -130 V0 Z" fill="{col}" stroke="{INK}" stroke-width="4"/>' + (caps(0, -86, t, 20) if t else ''))


def hill_cemetery(snow=True, grey=False):
    hz = Y(.74) if WIDE else Y(.64)
    o = mountains(snow=snow, hz=hz)
    o += f'<path d="M-200 {hz + 40} Q{X(.5)} {hz - 120} {W() + 200} {hz + 40} V{H() + 200} H-200 Z" fill="{"#F4F7F9" if snow else "#7DA05E"}" stroke="{INK}" stroke-width="3"/>'
    for i, (fx_, fy, k) in enumerate(((.3, .0, .5), (.42, -.06, .55), (.6, -.05, .5), (.72, .0, .45))):
        o += gravestone(X(fx_), hz + Y(fy) - 10, k, col='#9A9C9E')
    o += f'<path d="M{X(.08)} {hz + 30} V{hz - 60} M{X(.08) - 26} {hz - 34} H{X(.08) + 26}" stroke="{WOOD_D}" stroke-width="10"/>'
    if grey: o += overlay_dark(.12)
    return o


def prison(rain=False):
    hz = Y(.8) if WIDE else Y(.7)
    o = [fill_bg('#7C8590'), f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#5A5E58"/>']
    o.append(f'<rect x="{X(.05)}" y="{hz - 300}" width="{X(.9)}" height="300" fill="#9A938A" stroke="{INK}" stroke-width="{LW2}"/>')
    o.append(''.join(f'<rect x="{x}" y="{hz - 330}" width="40" height="34" fill="#9A938A" stroke="{INK}" stroke-width="3"/>' for x in range(int(X(.05)), int(X(.95)) - 30, 70)))
    for tx in (X(.2), X(.8)):
        o.append(f'<rect x="{tx - 60}" y="{hz - 460}" width="120" height="460" fill="#8C857C" stroke="{INK}" stroke-width="{LW2}"/>' + ''.join(f'<rect x="{tx - 66 + k * 30}" y="{hz - 490}" width="20" height="34" fill="#8C857C" stroke="{INK}" stroke-width="3"/>' for k in range(5)))
        o.append(f'<path d="M{tx - 12} {hz - 380} V{hz - 320} Q{tx} {hz - 340} {tx + 12} {hz - 320} V{hz - 380} Z" fill="#2A2A30" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<path d="M{X(.5) - 70} {hz} V{hz - 150} Q{X(.5)} {hz - 230} {X(.5) + 70} {hz - 150} V{hz} Z" fill="#3A3030" stroke="{INK}" stroke-width="{LW2}"/>')
    o.append(''.join(f'<path d="M{X(.5) - 50 + k * 25} {hz} V{hz - 170}" stroke="#55555C" stroke-width="5"/>' for k in range(5)))
    o.append(''.join(f'<path d="M{x} {y} L{x - 10} {y + 26}" stroke="#DDE6EE" stroke-width="2" opacity=".6"/>' for x in range(-20, int(W()) + 40, 46) for y in range(0, int(H()), 90)) if rain else '')
    return ''.join(o)


def jail_night():
    hz = Y(.8) if WIDE else Y(.7)
    o = mountains(night=True, hz=hz)
    o += f'<rect x="{X(.5) - 200}" y="{hz - 220}" width="400" height="220" fill="#8C857C" stroke="{INK}" stroke-width="{LW2}"/>'
    o += ''.join(f'<rect x="{X(.5) + dx}" y="{hz - 170}" width="56" height="70" fill="#F2D98B" stroke="{INK}" stroke-width="3"/>' + ''.join(f'<path d="M{X(.5) + dx + k} {hz - 170} V{hz - 100}" stroke="{INK}" stroke-width="4"/>' for k in (14, 28, 42)) for dx in (-150, 94))
    o += sign(X(.5), hz - 250, 'JAIL', size=34, fill='#D8D2C4') + door(X(.5) - 40, hz - 130, 80, 130, '#4A3A30')
    return o


def witness_chair(x, y, s=1):
    return g(x, y, s, f'<rect x="-70" y="-140" width="140" height="140" fill="{WOOD}" stroke="{INK}" stroke-width="3"/><rect x="-80" y="-150" width="160" height="16" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>'
                      f'<rect x="-40" y="-230" width="80" height="90" rx="10" fill="#6E2A2A" stroke="{INK}" stroke-width="3"/>')


def court97(judge=True, jex='neutral'):
    return courtroom([dict(JUDGE, expr=jex)] if judge else None)


def jurybox(x, y, n=6, s=.75, expr='neutral'):
    o = ''.join(person(x + i * 70 * s * 1.4, y, s, skin='white', suit=['black', 'brown', 'grey', 'navy', 'olive', 'brown'][i % 6], hair=['side', 'bald', 'swoop', 'curly', 'side', 'bald'][i % 6],
                       hair_col=['dark', 'grey', 'brown', 'black', 'grey', 'white'][i % 6], moustache=('grey' if i % 3 == 1 else None), expr=expr, tie=None) for i in range(n))
    return o + f'<rect x="{x - 60}" y="{y - 120 * s}" width="{n * 70 * s * 1.4 + 60}" height="{140 * s}" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'


def folded_sheet(x, y, s=1, col='#F8F6F0'):
    return g(x, y, s, f'<path d="M-60 0 L-50 -40 H60 L50 0 Z" fill="{col}" stroke="{INK}" stroke-width="3"/><path d="M-54 -20 H54" stroke="#D8D4C8" stroke-width="3"/>')


def tub(x, y, s=1, water='#BFD9E6'):
    return g(x, y, s, f'<path d="M-110 -80 H110 L94 0 H-94 Z" fill="#8C8F96" stroke="{INK}" stroke-width="4"/><ellipse cx="0" cy="-80" rx="110" ry="20" fill="{water}" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M-100 -50 H100 M-96 -24 H96" stroke="#6E7178" stroke-width="3"/>')


def notebook(cx, cy, t, w=420, h=300, rot=-3, struck=False, kf_strike=None):
    o = (f'<g transform="rotate({rot} {cx} {cy})"><rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="#F7F1DE" stroke="{INK}" stroke-width="{LW2}"/>'
         + ''.join(f'<path d="M{cx - w / 2 + 20} {cy - h / 2 + yy} H{cx + w / 2 - 20}" stroke="#B9CBE0" stroke-width="2"/>' for yy in range(50, int(h), 34))
         + f'<path d="M{cx - w / 2 + 50} {cy - h / 2} V{cy + h / 2}" stroke="#E0A0A0" stroke-width="2"/>'
         + text(cx + 20, cy, t, 46 if WIDE else 40, SCRIPT, '#2A2A40'))
    if struck:
        line_ = f'<path d="M{cx - w / 2 + 50} {cy} H{cx + w / 2 - 30}" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>'
        o += G(line_, kf_strike) if kf_strike else line_
    return o + '</g>'


def frame_pic(x, y, w, h, inner, col='#6B4A31'):
    return portrait(x - w / 2, y - h / 2, w, h, inner)


def stamp(x, y, t, col=RED, size=72, w=None, rot=-12):
    w = w or tw(t, size, 'caps') + 60
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x - w / 2}" y="{y - size * .75}" width="{w}" height="{size * 1.5}" rx="8" fill="none" stroke="{col}" stroke-width="8"/>'
            + caps(x, y, t, size, col) + '</g>')


def slam_stamp(sh, x, y, t, tt, **k):
    fx('thud', sh, tt + .12, .9)
    return G(stamp(x, y, t, **k), slam(tt, 2.0), (x, y))


def boxpop(sh, x, y, t, word=None, tt=None, fill='#5E6B78', size=44):
    tt = tt if tt is not None else (wt(sh, word) if word else .3)
    fx('pop', sh, tt, .5)
    return popin(price_box(x, y, t, fill=fill, size=size), tt, (x, y))


def host_say(sh, expr='talk', arms='down', s=None):
    ln = line(sh)
    return host_wall() + host(X(.42) if WIDE else X(.5), H() * 1.3, s or (3.0 if WIDE else 3.4), expr=expr, arms=arms, talk=(ln['t0'], ln['t1']))


def close(sh, who, bg, side=1, s=None, voiced=True):
    return t_close(sh, who, wrap(ltext(sh), 30 if WIDE else 16), voiced, bg, s=s, side=side)


FYC = FY + 20


def news(sh, head, sub, word, mast='GREENBRIER INDEPENDENT'):
    st, en, d = span(sh)
    cx, cy = W() / 2, H() / 2
    nw, nh = (min(900, W() - 60), 560) if WIDE else (W() - 120, 760)
    sy = cy - nh / 2 + 140 + 48 * head.count('\n')
    o = fill_bg('#4A3324') + newspaper(cx, cy, nw, nh, head, sub, '', rot=-2, masthead=mast)
    o += G(f'<g transform="rotate(-2 {cx} {cy})"><rect x="{cx - tw(sub, 22) / 2 - 14}" y="{sy - 17}" width="{tw(sub, 22) + 28}" height="34" fill="#6FA8E0" opacity=".55"/></g>', wipe(wt(sh, word) - .3, .5))
    fx('paper', sh, 0, .8)
    return scene(st, en, frame_svg(o, head), cam=push(d, 1.12), cam_o=(cx, sy))


# ================================================================= builders
@b
def _o01(sh):
    fx('whoosh', sh)
    return S(sh, road_scene() + marker(X(.78) if WIDE else X(.7), FY + 30, 1.1) + sign(X(.22) if WIDE else X(.3), FY - 150, 'US 60', size=40, fill='#FFFFFF'), 'pull')
@b
def _o02(sh):
    t2 = wt(sh, 'bridge')
    can = g(0, 0, 1, f'<rect x="-50" y="-26" width="110" height="26" rx="12" fill="#3A3E45" stroke="{INK}" stroke-width="3"/><circle cx="-26" cy="0" r="22" fill="{WOOD}" stroke="{INK}" stroke-width="3"/><circle cx="34" cy="0" r="22" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>')
    brd = f'<path d="M-120 0 Q0 -80 120 0" fill="none" stroke="{INK}" stroke-width="10"/><path d="M-130 0 H130" stroke="{INK}" stroke-width="8"/>' + ''.join(f'<path d="M{x} 0 V{-80 + abs(x) * .6}" stroke="{INK}" stroke-width="4"/>' for x in range(-90, 100, 30))
    a = popin(g(X(.3), Y(.55), 1, marker(0, 120, .8, False) + g(0, -60, .7, can)), .2, (X(.3), Y(.5)))
    b_ = popin(g(X(.7), Y(.55), 1, marker(0, 120, .8, False) + g(0, -60, .6, brd)), t2, (X(.7), Y(.5)))
    if not WIDE:
        a = popin(g(X(.5), Y(.32), .9, marker(0, 120, .8, False) + g(0, -60, .7, can)), .2, (X(.5), Y(.3)))
        b_ = popin(g(X(.5), Y(.62), .9, marker(0, 120, .8, False) + g(0, -60, .6, brd)), t2, (X(.5), Y(.6)))
    fx('pop', sh, .2); fx('pop', sh, t2)
    return S(sh, info_bg() + a + b_)
@b
def _o03(sh): return S(sh, road_scene(dusk=True) + marker(X(.6) if WIDE else X(.5), FY + 30, 1.3), cam=push(span(sh)[2], 1.35), o=(X(.6) if WIDE else X(.5), FY - 300))
@b
def _o05(sh):
    t = wt(sh, 'four')
    o = mary_bedroom() + person(X(.36) if WIDE else X(.5), FYC + 60, P, expr='shocked', **MARY) + G(gzona(X(.62) if WIDE else X(.72), FYC, P), fade(.4, .8))
    return S(sh, o + boxpop(sh, X(.5), Y(.12), '4 NIGHTS', tt=t))
@b
def _o05b(sh):
    o = court97(False) + witness_chair(X(.5), FY + 10, 1.2 if WIDE else 1.4) + person(X(.5), FY - 40, P, expr='determined', arms='hold', **MARY)
    o += document(X(.5) + 70, FY - 160, 60, 80, '', 0, rot=10)
    return S(sh, o, 'push', 1.08)
@b
def _o06(sh):
    t = wt(sh, 'guilty')
    o = court97(False) + jurybox(X(.18) if WIDE else X(.1), FY + 40, 6 if WIDE else 4, .8 if WIDE else .9, 'determined')
    return S(sh, o + slam_stamp(sh, X(.5), Y(.3), 'GUILTY', t, size=90), cam=shake(t + .12, 8, .3))
@b
def _o07(sh):
    ln = line(sh)
    return S(sh, host_wall() + host(X(.5), H() * 1.3, 3.2 if WIDE else 3.4, expr='surprised', arms='shrug', talk=(ln['t0'], ln['t1'])), 'push', 1.06)
@b
def _o08(sh):
    t = wt(sh, 'circumstances')
    o = court97(False) + witness_chair(X(.5), FY + 10, 1.3) + boxpop(sh, X(.5), Y(.14), 'NO WITNESS', 'witness', fill='#5E6B78')
    return S(sh, o + slam_stamp(sh, X(.5), Y(.5), 'CIRCUMSTANTIAL', t, size=56 if WIDE else 44), 'push', 1.05)
@b
def _o09(sh): return S(sh, road_scene(dusk=True) + marker(X(.5), FY + 30, 1.2) + G(gzona(X(.5) + 160, FY - 20, .6, 'neutral', op=.5), fade(.6, .8)), 'push', 1.08)
@b
def _o10(sh):
    st, en, d = span(sh)
    sp = ''.join(G(f'<circle cx="{X(.5) + dx}" cy="{Y(.55)}" r="5" fill="#F7D35C"/>', [[0, {'tx': 0, 'ty': 0, 'o': 0}], [.2 + i * .15, {'o': 1}], [.8 + i * .15, {'tx': dx * 2, 'ty': -80, 'o': 0}, 'o']]) for i, dx in enumerate((-40, -10, 20, 50, -60)))
    o = forge() + anvil(X(.5), FY, 1.6) + sp + person(X(.32) if WIDE else X(.25), FY, P * 1.1, expr='neutral', arms='hold', **SHUE).replace('<g transform', '<g opacity=".95" transform', 1)
    fx('ding', sh, .3, .4)
    return S(sh, o + overlay_dark(.3), 'push', 1.06)
# ---- CH1
@b
def _c1_01(sh): return t_place(sh, mountains() + fence(FY + 30) + farmhouse(X(.7), FY - 10, .7), 'Greenbrier County, 1896.')
@b
def _c1_02(sh): return spot(sh, dict(ZONA, expr='happy'), 'Zona')
@b
def _c1_03(sh):
    hz = Y(.74) if WIDE else Y(.64)
    o = mountains(hz=hz) + farmhouse(X(.62), FY, .9, smoke=True) + person(X(.3), FYC, P, expr='neutral', arms='hips', **MARY)
    o += post_sign(X(.9) if WIDE else X(.85), FY + 20, 'BIG SEWELL\nMTN', 22) + label(sh, X(.3), Y(.12), 'Mary Jane Heaster', (X(.3), FYC - 290 * P), wt(sh, 'Mary'))
    return S(sh, o, 'pan')
@b
def _c1_03b(sh):
    st, en, d = span(sh)
    basket = '<path d="M40 -100 Q60 -60 80 -100 Z" fill="#B88A4A" stroke="#161616" stroke-width="2.4"/>'
    z = G(person(X(.5), FYC, P, expr='happy', walk=(0, d), arms='hold', **dict(ZONA, extras=collar() + basket)), [[0, {'tx': -X(.3)}], [d, {'tx': X(.15)}, 'l']])
    return S(sh, mountains() + fence(FY + 10) + z, 'push', 1.04)
@b
def _c1_04(sh):
    t = wt(sh, 'blacksmith')
    o = forge() + anvil(X(.62) if WIDE else X(.6), FY, 1.4) + person(X(.38) if WIDE else X(.32), FYC, P * 1.05, expr='smug', arms='hold', **SHUE)
    o += G(label_arrow(X(.62) if WIDE else X(.5), Y(.14), 'Erasmus Stribbling\nTrout Shue', (X(.4), FYC - 300 * P), 34 if WIDE else 40), fade(t, .3))
    fx('ding', sh, t + .3, .4)
    o += boxpop(sh, X(.84) if WIDE else X(.5), Y(.86) if WIDE else Y(.62), 'OCTOBER 1896', 'October', size=34)
    return S(sh, o, 'push', 1.05)
@b
def _c1_05(sh):
    hx, hy = X(.5), FYC - 200 * P * 1.3
    o = forge() + person(X(.5), FYC, P * 1.3, expr='smug', **SHUE)
    for i, (t, w, dx, dy) in enumerate((('ERASMUS', 'Most', -260, -60), ('EDWARD', 'Edward', 260, -60), ('TROUT', 'Trout', 0, -200))):
        dx_ = dx if WIDE else dx * .55
        o += popin(sign(hx + dx_, hy + dy, t, size=34, fill='#F2EBD0'), wt(sh, w) + (.0 if i else .1), (hx + dx_, hy + dy)); fx('pop', sh, wt(sh, w))
    return S(sh, o, 'push', 1.05)
@b
def _c1_07(sh):
    t = wt(sh, 'October')
    hz = Y(.8) if WIDE else Y(.7)
    chapel = g(X(.5), hz, .9, f'<rect x="-120" y="-200" width="240" height="200" fill="#F1ECE2" stroke="{INK}" stroke-width="3"/><path d="M-140 -200 L0 -290 L140 -200 Z" fill="#6B4A3A" stroke="{INK}" stroke-width="3"/><path d="M0 -290 V-350 M-18 -330 H18" stroke="{INK}" stroke-width="6"/>' + door(-30, -110, 60, 110))
    o = mountains(hz=hz) + chapel + person(X(.36), hz + 10, P, expr='happy', look=4, **ZONA) + person(X(.64), hz + 10, P, expr='grin', look=-4, **SHUE_SUIT)
    o += popin(calendar(X(.84) if WIDE else X(.5), Y(.22) if WIDE else Y(.14), 'OCTOBER 1896', circle=20, w=230 if WIDE else 260), t, (X(.84), Y(.22))); fx('ding', sh, t)
    return S(sh, o)
@b
def _c1_08(sh):
    hz = Y(.74) if WIDE else Y(.64)
    shop = g(X(.25), FY, .8, f'<rect x="-120" y="-160" width="240" height="160" fill="#7A5A44" stroke="{INK}" stroke-width="3"/><path d="M-140 -160 L0 -220 L140 -160 Z" fill="#4E3121" stroke="{INK}" stroke-width="3"/><rect x="-60" y="-110" width="120" height="110" fill="#2A2320" stroke="{INK}" stroke-width="3"/><ellipse cx="0" cy="-30" rx="40" ry="14" fill="#E8772E"/>') + sign(X(.25), FY - 210, 'SMITHY', size=24)
    return S(sh, mountains(hz=hz) + farmhouse(X(.68), FY, .8, glow=False) + shop, 'pull')
@b
def _c1_09(sh):
    o = forge() + person(X(.5), FYC, P, expr='smug', **SHUE) + crowd(-40, X(.3), FY + 30, 1, .9, seed=7) + crowd(X(.7), W() + 40, FY + 30, 1, .9, seed=8)
    for i, x in enumerate((.15, .85)):
        o += thought(X(x), Y(.24), 170, 120, t='???', trail=(X(x), Y(.5)), kf=pop(.4 + i * .3, .3)); fx('pop', sh, .4 + i * .3)
    return S(sh, o, 'push', 1.05)
# ---- CH2
@b
def _c2_01(sh):
    t = wt(sh, 'January')
    o = mountains(snow=True) + farmhouse(X(.5), FY, .95, snow=True) + boxpop(sh, X(.82) if WIDE else X(.5), Y(.14), 'JANUARY 1897', tt=t, size=40) + boxpop(sh, X(.82) if WIDE else X(.5), Y(.28), '3 MONTHS', 'three', fill=RED, size=36)
    o += ''.join(f'<circle cx="{(i * 97) % int(W())}" cy="{(i * 53) % int(H())}" r="3" fill="#FFFFFF" opacity=".8"/>' for i in range(60))
    return S(sh, o, 'pull')
@b
def _c2_02(sh):
    hz = Y(.74) if WIDE else Y(.64)
    o = mountains(snow=True, hz=hz) + farmhouse(X(.72), FY, .8, snow=True) + person(X(.22), FYC, P, expr='neutral', arms='point_r', **SHUE) + person(X(.48), FYC, P * .95, expr='neutral', flip=True, **NEIGHBOUR) + person(X(.58), FYC, P * .7, expr='happy', flip=True, **ANDY)
    return S(sh, o, 'pan')
@b
def _c2_03(sh): return spot(sh, dict(ANDY, expr='neutral'), 'Andy Jones')
@b
def _c2_04(sh):
    hz = Y(.74) if WIDE else Y(.64)
    o = mountains(snow=True, hz=hz) + farmhouse(X(.55), FY, 1.15, snow=True, smoke=False) + f'<rect x="{X(.55) - 30}" y="{FY - 126}" width="60" height="126" fill="#141218"/>'
    o += person(X(.32) if WIDE else X(.28), FYC + 40, P * .9, expr='shocked', look=5, **ANDY)
    return S(sh, o, cam=push(span(sh)[2], 1.12), o=(X(.45), FY - 150))
@b
def _c2_05(sh):
    st, en, d = span(sh)
    a = G(person(X(.5), FYC + 20, P * .85, expr='worried', walk=(0, d), **ANDY), [[0, {'tx': X(.3)}], [d, {'tx': -X(.35)}, 'l']])
    return S(sh, mountains(snow=True) + fence(FY) + a, 'push', 1.03)
@b
def _c2_06(sh):
    bag = '<path d="M44 -84 h50 v36 h-50 Z" fill="#2B2B2E" stroke="#161616" stroke-width="3"/><path d="M58 -84 q11 -14 22 0" fill="none" stroke="#161616" stroke-width="3"/>'
    o = mountains(snow=True) + farmhouse(X(.72), FY, .8, snow=True) + person(X(.35), FYC, P, expr='neutral', arms='hold', **dict(KNAPP, extras=bag))
    return S(sh, o + label(sh, X(.14) if WIDE else X(.3), Y(.12), 'Dr. Knapp', (X(.35), FYC - 300 * P), wt(sh, 'Dr')), 'push')
@b
def _c2_07(sh):
    t = wt(sh, 'everlasting')
    o = fill_bg('#4A3324') + popin(notebook(X(.5), Y(.5), 'Everlasting\nfaint.', 520 if WIDE else 560, 360), max(0, t - .2), (X(.5), Y(.5)))
    fx('paper', sh, t, .6)
    return S(sh, o, 'push', 1.08)
@b
def _c2_08(sh):
    t = wt(sh, 'never')
    a = boxpop(sh, X(.3) if WIDE else X(.5), Y(.5) if WIDE else Y(.3), 'FAINTED', 'fainted', fill='#5E6B78')
    b_ = boxpop(sh, X(.72) if WIDE else X(.5), Y(.5) if WIDE else Y(.62), 'NEVER WOKE UP', tt=t, fill=RED)
    arr = arrow(X(.42), Y(.5), X(.55), Y(.5), RED, 34) if WIDE else arrow(X(.5), Y(.36), X(.5), Y(.55), RED, 34)
    return S(sh, info_bg() + a + G(arr, wipe(t - .3, .3)) + b_)
@b
def _c2_09(sh):
    t = wt(sh, 'Childbirth')
    o = fill_bg('#4A3324') + document(X(.5), Y(.5), 480 if WIDE else 560, 600 if WIDE else 760, 'RECORD OF DEATH', 8)
    o += G(caps(X(.5), Y(.62), 'CAUSE: CHILDBIRTH', 40, RED), fade(t, .2))
    return S(sh, o, cam=punch(t, 1.4, .5), o=(X(.5), Y(.62)))
@b
def _c2_09b(sh):
    hz = Y(.8) if WIDE else Y(.72)
    o = plank_room(True, hz) + candle(X(.5), hz - 40, 1.4)
    o += person(X(.26), FYC, P, expr='worried', look=5, **NEIGHBOUR) + person(X(.74), FYC, P, skin='white', suit='brown', hair='side', hair_col='grey', moustache='grey', expr='worried', look=-5, flip=True, tie=None)
    o += gbub(sh, X(.5), Y(.16), 'basically:\nDid you see\nher neck?', (X(.3), Y(.4)), size=34 if WIDE else 42)
    return S(sh, o, 'push')
@b
def _c2_11(sh):
    hz = Y(.8) if WIDE else Y(.72)
    o = plank_room(True, hz) + candle(X(.2), hz - 30, 1.2) + f'<ellipse cx="{X(.62)}" cy="{hz - 40}" rx="140" ry="40" fill="#F5F1E6" stroke="{INK}" stroke-width="3"/>'
    o += person(X(.42), FYC, P * 1.1, expr='worried', arms='point_r', look=5, **SHUE) + crowd(X(.72), W() + 60, FY + 30, 1, .8, seed=3)
    return S(sh, o, 'push', 1.06)
@b
def _c2_12(sh):
    t2 = wt(sh, 'clothing')
    o = fill_bg('#3A3448') + f'<ellipse cx="{X(.5)}" cy="{Y(.56)}" rx="{X(.3) if WIDE else X(.42)}" ry="120" fill="#F5F1E6" stroke="{INK}" stroke-width="4"/>'
    o += popin(folded_sheet(X(.34) if WIDE else X(.26), Y(.58), 1.3), wt(sh, 'folded'), (X(.34), Y(.56)))
    o += popin(g(X(.66) if WIDE else X(.74), Y(.58), 1.2, f'<path d="M-60 0 Q-70 -40 -40 -44 H40 Q70 -40 60 0 Z" fill="#6E4C36" stroke="{INK}" stroke-width="3"/>'), t2, (X(.66), Y(.56)))
    fx('paper', sh, wt(sh, 'folded'), .5)
    return S(sh, o + overlay_dark(.15) + candle(X(.5), Y(.92), 1.1), 'push', 1.08)
@b
def _c2_13(sh):
    hz = Y(.8) if WIDE else Y(.72)
    o = plank_room(True, hz) + candle(X(.2), hz - 30, 1.2) + person(X(.45), FYC, P * 1.1, expr='happy', arms='present', **SHUE)
    return S(sh, o + gbub(sh, X(.7) if WIDE else X(.5), Y(.2), 'basically:\nShe\'ll rest easier.', (X(.5), Y(.4))), 'push')
@b
def _c2_14(sh): return S(sh, hill_cemetery() + crowd(X(.25), X(.75), FY + 40, 2, .8, seed=14), 'pull')
@b
def _c2_15(sh):
    o = hill_cemetery() + person(X(.3), FYC, P, expr='smug', arms='present', **SHUE_SUIT) + person(X(.68), FYC, P, expr='sad', arms='hold', flip=True, **MARY)
    o += folded_sheet(X(.47), FYC - 120, .8)
    return S(sh, o + gbub(sh, X(.32) if WIDE else X(.4), Y(.16), 'Mother, you keep it.', (X(.3), Y(.38))), 'push')
@b
def _c2_16(sh):
    hz = Y(.8) if WIDE else Y(.72)
    o = plank_room(False, hz) + person(X(.36), FYC, P, expr='sad', arms='hold', **MARY) + tub(X(.62), hz + 20, 1.3)
    return S(sh, o + G(f'<path d="M{X(.56)} {hz - 90} q10 -20 20 0 q10 -20 20 0" stroke="#FFFFFF" stroke-width="4" fill="none"/>', bob(0, 4, 6, .5)), 'push')
@b
def _c2_17(sh):
    st, en, d = span(sh)
    o = fill_bg('#3A3448') + tub(X(.5), Y(.8), 2.6 if WIDE else 2.4) + G(tub(X(.5), Y(.8), 2.6 if WIDE else 2.4, '#B03A3A'), [[0, {'o': 0}], [.4, {'o': 0}], [1.8, {'o': 1}, 'io']])
    fx('boom', sh, .4, .4)
    return S(sh, o, cam=push(d, 1.15), o=(X(.5), Y(.6)))
# ---- CH3
@b
def _c3_01(sh):
    o = mary_bedroom() + person(X(.8) if WIDE else X(.5), FYC + 30, P, expr='closed', arms='hold', stance='sit', **MARY)
    return S(sh, o, 'push', 1.06)
@b
def _c3_02(sh):
    o = mary_bedroom() + person(X(.8) if WIDE else X(.5), FYC + 30, P, expr='closed', arms='hold', stance='sit', **MARY)
    inner = person(X(.32) if WIDE else X(.5), Y(.3) + 60, .45, expr='happy', **ZONA)
    return S(sh, o + thought(X(.32) if WIDE else X(.5), Y(.24) if WIDE else Y(.18), 300, 220, inner, trail=(X(.74), Y(.4)), kf=pop(.3, .3)), 'push')
@b
def _c3_03(sh):
    o = mary_bedroom() + person(X(.36) if WIDE else X(.32), FYC + 30, P, expr='surprised', look=5, stance='sit', **MARY)
    return S(sh, o + G(gzona(X(.66) if WIDE else X(.7), FYC, P), fade(.3, 1.2)), 'push', 1.05)
@b
def _c3_04(sh):
    st, en, d = span(sh)
    o = mary_bedroom() + f'<rect x="-200" y="-200" width="{W() + 400}" height="{H() + 400}" fill="#5A8CC8" opacity=".15"/>' + gzona(X(.5), FYC + 140, P * 1.6, 'sad', op=.75)
    return S(sh, o, cam=push(d, 1.1), o=(X(.5), Y(.35)))
@b
def _c3_05(sh):
    o = fill_bg('#1E2A44') + stars(80, 6)
    xs = [.2, .4, .6, .8] if WIDE else [.2, .4, .6, .8]
    for i, x in enumerate(xs):
        tt = .2 + i * .45 if i < 2 else wt(sh, 'Four') + (i - 2) * .35
        o += popin(moon(X(x), Y(.4), 46) + caps(X(x), Y(.6), f'NIGHT {i + 1}', 30, '#FFFFFF'), tt, (X(x), Y(.45))); fx('ding', sh, tt, .35)
    return S(sh, o, 'push', 1.04)
@b
def _c3_06(sh):
    o = mary_bedroom() + person(X(.3) if WIDE else X(.28), FYC + 30, P, expr='shocked', look=5, stance='sit', **MARY) + gzona(X(.66) if WIDE else X(.7), FYC, P, 'sad', 'point_l', .7)
    return S(sh, o, 'push', 1.06)
@b
def _c3_07(sh):
    hz = Y(.7)
    o = plank_room(False, hz) + f'<rect x="{X(.08)}" y="{Y(.62)}" width="{X(.84)}" height="40" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'
    items = [('bread', .2, '<ellipse cx="0" cy="-20" rx="50" ry="28" fill="#D9A45E" stroke="#161616" stroke-width="3"/>'),
             ('butter', .36, '<rect x="-34" y="-34" width="68" height="34" fill="#F7E07A" stroke="#161616" stroke-width="3"/>'),
             ('jelly', .52, '<rect x="-24" y="-60" width="48" height="60" rx="8" fill="#B03A5A" stroke="#161616" stroke-width="3"/>'),
             ('preserves', .68, '<rect x="-24" y="-60" width="48" height="60" rx="8" fill="#D9772E" stroke="#161616" stroke-width="3"/>')]
    for w, x, svg in items:
        o += popin(g(X(x), Y(.62), 1.1, svg), wt(sh, w), (X(x), Y(.6))); fx('pop', sh, wt(sh, w), .4)
    t = wt(sh, 'meat')
    o += popin(g(X(.84), Y(.62), 1, '<ellipse cx="0" cy="-8" rx="56" ry="14" fill="#FFFFFF" stroke="#161616" stroke-width="3"/>') + caps(X(.84), Y(.5), 'NO MEAT', 30, RED), t, (X(.84), Y(.58)))
    return S(sh, o + caption(sh, 'The story goes...', .1), 'push')
@b
def _c3_08(sh):
    st, en, d = span(sh)
    hz = Y(.8) if WIDE else Y(.72)
    shadow = f'<g opacity=".55">{person(0, 0, 1, skin=("#1A1820", "#1A1820"), suit=("#1A1820", "#1A1820"), hair="side", hair_col="#1A1820", tie=None, lapels=False, arms="up", expr="angry")}</g>'
    o = plank_room(False, hz) + overlay_dark(.35) + G(g(X(.5), hz, P * 1.6, shadow), [[0, {'s': .9, 'o': 0}], [.3, {'o': 1}], [d, {'s': 1.05}, 'l']], (X(.5), hz))
    t = wt(sh, 'broke')
    o += G(g(X(.75), hz - 10, 1, '<ellipse cx="0" cy="-8" rx="56" ry="14" fill="#FFFFFF" stroke="#161616" stroke-width="3"/>'), [[0, {'ty': -100}], [t, {'ty': -100}], [t + .3, {'ty': 0, 'r': 30}, 'i']], (X(.75), hz))
    fx('thud', sh, t + .3, .7)
    return S(sh, o, 'push', 1.04)
@b
def _c3_08b(sh):
    o = plank_room(False) + person(X(.3) if WIDE else X(.3), FYC, P, expr='surprised', look=5, **MARY) + gzona(X(.66), FYC, P * .9, 'neutral', 'present', .35)
    return S(sh, o, 'pan')
@b
def _c3_09(sh):
    o = info_bg()
    for i, (t, w) in enumerate((('GHOST?', 'ghost'), ('DREAM?', 'dream'), ('GRIEF?', 'Grief'))):
        x, y = (X(.22 + i * .28), Y(.3)) if WIDE else (X(.5), Y(.16 + i * .1))
        o += boxpop(sh, x, y, t, w, fill='#5E6B78', size=40)
    o += person(X(.5), FY + 40, P, expr='determined', arms='cross', **MARY)
    o += G(stamp(X(.5) + (230 if WIDE else 0), Y(.62) if WIDE else Y(.48), 'NO DREAM', size=50), slam(wt(sh, 'always'), 1.8), (X(.7), Y(.62)))
    return S(sh, o)
@b
def _c3_10(sh):
    o = town() + person(X(.2), FYC + 40, P * .9, expr='determined', walk=(0, 1.2), **MARY) + label(sh, X(.8) if WIDE else X(.5), Y(.12), 'John Alfred Preston', (X(.62), Y(.5)), wt(sh, 'John'))
    return S(sh, o, 'pull')
@b
def _c3_11(sh):
    return t_two(sh, dict(MARY, expr='worried', arms='present'), dict(PRESTON, expr='neutral', arms='chin'), bg=office(night=False))
@b
def _c3_12(sh):
    o = town() + crowd(-40, W() + 40, FY + 30, 2, .9, seed=22)
    o += gbub(sh, X(.3), Y(.2), 'basically: He wouldn\'t\nlet anyone near her.', (X(.32), Y(.55)), size=32 if WIDE else 40)
    return S(sh, o, 'pan')
@b
def _c3_13(sh):
    o = fill_bg('#4A3324') + notebook(X(.5), Y(.5), 'Everlasting\nfaint.', 520 if WIDE else 560, 360)
    o += popin(text(X(.78) if WIDE else X(.75), Y(.3), '?', 160, SCRIPT_B, RED), wt(sh, 'examined'), (X(.78), Y(.3)))
    return S(sh, o, 'push', 1.08)
# ---- CH4
@b
def _c4_01(sh):
    o = hill_cemetery(snow=False, grey=True)
    o += ''.join(person(X(x), FYC + 10, P * .85, skin='white', suit=c, hair='none', hat='cap', hat_col='#4A3A30', tie=None, lapels=False, arms='hold', expr='neutral') for x, c in ((.4, 'brown'), (.58, 'olive')))
    o += ''.join(f'<path d="M{X(x) + 30} {FYC - 140} L{X(x) + 60} {FYC + 10}" stroke="{WOOD}" stroke-width="8"/>' for x in (.4, .58))
    return S(sh, o, 'push', 1.05)
@b
def _c4_02(sh):
    hz = Y(.74) if WIDE else Y(.64)
    o = mountains(snow=True, hz=hz) + schoolhouse(X(.5), FY, 1.0 if WIDE else .9)
    return S(sh, o + label(sh, X(.18) if WIDE else X(.3), Y(.14), 'one-room schoolhouse', (X(.38), FY - 150), wt(sh, 'one')), 'pull')
@b
def _c4_03(sh):
    o = schoolhouse(X(.5), Y(.4), .5) if False else info_bg()
    for i, (who, n, w) in enumerate(((KNAPP, 'KNAPP', 'Knapp'), (DOC2, 'RUPERT', 'Rupert'), (DOC3, 'McCLUNG', 'McClung'))):
        x = X(.22 + i * .28) if WIDE else X(.2 + i * .3)
        tt = wt(sh, w)
        o += popin(person(x, FY, P * (1 if WIDE else .8), expr='determined', **who) + plaque(x, FY + 40, n, size=22), tt, (x, FY - 150)); fx('pop', sh, tt, .5)
    return S(sh, o)
@b
def _c4_04(sh):
    hz = Y(.74) if WIDE else Y(.64)
    o = mountains(snow=True, night=True, hz=hz) + schoolhouse(X(.5), FY, 1.2 if WIDE else 1.0, glow=True)
    return S(sh, o, cam=push(span(sh)[2], 1.18), o=(X(.5), FY - 120))
@b
def _c4_05(sh):
    t = wt(sh, 'broken')
    o = fill_bg('#4A3324') + document(X(.5), Y(.5), 520 if WIDE else 580, 620 if WIDE else 800, 'POST-MORTEM FINDINGS', 0)
    o += text(X(.5), Y(.46), 'The neck\nwas broken.', 54 if WIDE else 56, SCRIPT, INK)
    o += G(f'<path d="M{X(.5) - 140} {Y(.56)} Q{X(.5)} {Y(.58)} {X(.5) + 150} {Y(.555)}" stroke="{RED}" stroke-width="8" fill="none" stroke-linecap="round"/>', draw(t, .4))
    fx('thud', sh, t, .6)
    return S(sh, o, 'push', 1.1)
@b
def _c4_06(sh):
    t1, t2 = wt(sh, 'faint'), wt(sh, 'childbirth')
    o = info_bg() + notebook(X(.3) if WIDE else X(.5), Y(.5) if WIDE else Y(.3), 'Everlasting\nfaint.', 380, 260, struck=True, kf_strike=draw(t1, .3))
    o += notebook(X(.72) if WIDE else X(.5), Y(.5) if WIDE else Y(.62), 'Childbirth.', 380, 200, rot=3, struck=True, kf_strike=draw(t2, .3))
    fx('click', sh, t1); fx('click', sh, t2)
    return S(sh, o)
@b
def _c4_07(sh):
    st, en, d = span(sh)
    pair = G(person(X(.42), FYC, P, expr='angry', arms='cross', walk=(0, d), **SHUE_SUIT) + person(X(.58), FYC, P, expr='determined', walk=(0, d), **DEPUTY), [[0, {'tx': -X(.25)}], [d, {'tx': X(.1)}, 'l']])
    return S(sh, town() + pair, 'push', 1.04)
@b
def _c4_08(sh):
    o = fill_bg('#4A3324')
    for i, (x, y, r) in enumerate(((.3, .45, -8), (.5, .5, 4), (.7, .44, -3))):
        xx, yy = (X(x), Y(y)) if WIDE else (X(.5), Y(.25 + i * .22))
        o += G(document(xx, yy, 260, 320, '', 7, rot=r), slide(.2 + i * .35, dx=-500 if WIDE else 0, dy=0 if WIDE else 300)); fx('paper', sh, .2 + i * .35, .5)
    return S(sh, o, 'push', 1.06)
@b
def _c4_09(sh):
    o = plank_room(False)
    for i, x in enumerate((.22, .5, .78) if WIDE else (.2, .5, .8)):
        inner = f'<rect width="2000" height="2000" x="-1000" y="-1000" fill="#CFC4AE"/>' + (person(X(x), Y(.4) + 90, .38, **ZONA) if i == 2 else person(X(x), Y(.4) + 90, .38, skin='grey', suit='grey', hair='bun', hair_col='#777777', tie=None, lapels=False))
        o += popin(portrait(X(x) - 80, Y(.4) - 100, 160, 200, inner) + caps(X(x), Y(.4) + 130, str(i + 1), 44, '#FFFFFF'), .2 + i * .4 if i < 2 else wt(sh, 'third'), (X(x), Y(.4)))
    return S(sh, o, 'push', 1.04)
@b
def _c4_10(sh):
    inner = '<rect width="2000" height="2000" x="-1000" y="-1000" fill="#CFC4AE"/>' + person(X(.5), Y(.42) + 170, .7, skin='grey', suit='grey', hair='bun', hair_col='#777777', tie=None, lapels=False, expr='angry')
    o = plank_room(False) + portrait(X(.5) - 150, Y(.42) - 180, 300, 360, inner) + caps(X(.5), Y(.86), 'WIFE NO. 1', 34, '#FFFFFF')
    o += slam_stamp(sh, X(.5), Y(.45), 'DIVORCED', wt(sh, 'divorce'), size=60)
    o += popin(price_box(X(.5), Y(.12), 'GREAT CRUELTY', fill=RED, size=36), wt(sh, 'cruelty'), (X(.5), Y(.12)))
    return S(sh, o)
@b
def _c4_11(sh):
    inner = '<rect width="2000" height="2000" x="-1000" y="-1000" fill="#CFC4AE"/>' + person(X(.5), Y(.42) + 170, .7, skin='grey', suit='grey', hair='long', hair_col='#777777', tie=None, lapels=False, expr='neutral')
    o = plank_room(False) + portrait(X(.5) - 150, Y(.42) - 180, 300, 360, inner) + caps(X(.5), Y(.86), 'WIFE NO. 2', 34, '#FFFFFF')
    o += popin(text(X(.5) + 210 if WIDE else X(.82), Y(.3), '?', 150, SCRIPT_B, RED), wt(sh, 'Nothing'), (X(.7), Y(.3)))
    o += popin(price_box(X(.5), Y(.12), 'LESS THAN 1 YEAR', fill='#5E6B78', size=34), wt(sh, 'less'), (X(.5), Y(.12)))
    return S(sh, o, 'push', 1.05)
@b
def _c4_12(sh):
    o = prison() + popin(sign(X(.5), Y(.2), 'SERVED TIME', size=50, fill='#F2EBD0', col=RED), wt(sh, 'serving'), (X(.5), Y(.2)))
    return S(sh, o, 'push', 1.05)
@b
def _c4_13(sh):
    hz = Y(.8) if WIDE else Y(.72)
    bars = ''.join(f'<path d="M{x} -200 V{H() + 200}" stroke="#3A3E45" stroke-width="14"/>' for x in range(int(X(.08)), int(W()), 110))
    o = fill_bg('#6E6A66') + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#55524E"/>' + person(X(.5), FYC, P * 1.1, expr='smug', arms='shrug', **SHUE_SUIT) + bars
    o += boxpop(sh, X(.8) if WIDE else X(.5), Y(.18), '7 WIVES?', 'seven', fill=RED, size=50)
    return S(sh, o, 'push', 1.06)
# ---- CH5
@b
def _c5_01(sh): return t_place(sh, town(), 'Lewisburg, June 1897.')
@b
def _c5_01b(sh):
    t = wt(sh, 'Twelve')
    o = court97(True, 'determined') + G(jurybox(X(.08) if WIDE else X(.06), FY + 60, 6 if WIDE else 4, .7 if WIDE else .85), fade(t, .3))
    o += label(sh, X(.8) if WIDE else X(.5), Y(.1), 'Judge McWhorter', (X(.53), Y(.42)), wt(sh, 'Judge'))
    o += boxpop(sh, X(.82) if WIDE else X(.5), Y(.86) if WIDE else Y(.62), '12 JURORS', tt=t + .2, fill='#5E6B78', size=34)
    return S(sh, o)
@b
def _c5_02(sh):
    o = court97(False) + person(X(.2), FYC, P, expr='determined', **PRESTON) + person(X(.64), FYC, P, expr='smug', look=-4, flip=True, **RUCKER) + person(X(.82), FYC, P, expr='smug', look=-4, flip=True, **GARDNER)
    o += label(sh, X(.2), Y(.12), 'Preston', (X(.2), FYC - 290 * P), .2) + label(sh, X(.58), Y(.12), 'Dr. Rucker', (X(.64), FYC - 290 * P), wt(sh, 'Rucker'))
    o += label(sh, X(.86) if WIDE else X(.78), Y(.26), 'Gardner', (X(.82), FYC - 290 * P), wt(sh, 'Gardner'))
    return S(sh, o, 'pan')
@b
def _c5_03(sh):
    o = court97(False) + witness_chair(X(.5), FY + 10, 1.3) + G(caps(X(.5), Y(.2), 'NO EYEWITNESS', 48, '#FFFFFF'), fade(.2))
    return S(sh, o + boxpop(sh, X(.5), Y(.36), 'CIRCUMSTANCES', 'circumstances', fill=RED, size=40), 'push', 1.06)
@b
def _c5_04(sh):
    o = info_bg()
    for i, (t, w) in enumerate((('THE AUTOPSY', 'autopsy'), ('STRANGE BEHAVIOUR', 'strange'), ('HIS PAST', 'past'))):
        o += boxpop(sh, X(.5), Y(.25 + i * .22), t, w, fill=['#5E6B78', '#7C2F35', '#3E7C7A'][i], size=44 if WIDE else 38)
    return S(sh, o)
@b
def _c5_05(sh):
    st, en, d = span(sh)
    m = G(person(X(.5), FYC, P, expr='determined', walk=(0, min(d, 2.2)), **MARY), [[0, {'tx': -X(.35)}], [min(d, 2.2), {'tx': 0}, 'o']])
    return S(sh, court97(True, 'neutral') + witness_chair(X(.62), FY + 10, 1.0) + m, 'push', 1.04)
@b
def _c5_05b(sh): return news(sh, 'SEES HER DAUGHTER\nIN VISIONS', 'Mrs. Mary J. Heaster, the Mother of Mrs. Shue', 'Mrs')
@b
def _c5_06(sh):
    t = wt(sh, 'own')
    o = fill_bg('#4A3324') + newspaper(X(.5), Y(.5), 860 if WIDE else 600, 560 if WIDE else 760, 'THE SHUE TRIAL', 'brought out by counsel for the accused', rot=-2, masthead='THE LOCAL PAPER, 1897')
    fx('paper', sh, 0, .7)
    return S(sh, o, cam=punch(t, 1.5, .6), o=(X(.5), Y(.5)))
@b
def _c5_07(sh):
    o = court97(False) + jurybox(X(.06), FY + 60, 5 if WIDE else 3, .7, 'surprised') + person(X(.7), FYC, P * 1.05, expr='smug', arms='point_l', flip=True, **GARDNER)
    return S(sh, o + gbub(sh, X(.72), Y(.14), 'basically: Ghosts,\ngentlemen!', (X(.68), Y(.36))), 'push')
@b
def _c5_07b(sh):
    ln = line(sh)
    o = host_wall() + G(gzona(X(.78) if WIDE else X(.8), H() * .95, 1.4, 'smug', op=.55), fade(wt(sh, 'defense'), .4))
    o += host(X(.42) if WIDE else X(.45), H() * 1.3, 3.0 if WIDE else 3.4, expr='talk', arms='point_r', talk=(ln['t0'], ln['t1']))
    return S(sh, o, 'push', 1.04)
@b
def _c5_08(sh): return t_two(sh, dict(GARDNER, expr='smug', arms='point_r'), dict(MARY, expr='determined'), 'a', 'basically: Just\na dream, surely?', False, bg=court97(False))
@b
def _c5_09(sh): return close(sh, dict(MARY, expr='determined'), court97(False))
@b
def _c5_10(sh):
    o = court97(False) + person(X(.5), FYC, P * 1.2, expr='smug', arms='up', **GARDNER)
    return S(sh, o + boxpop(sh, X(.5), Y(.12), '4 DREAMS?', 'four', fill='#5E6B78'), 'push')
@b
def _c5_11(sh): return close(sh, dict(MARY, expr='angry'), court97(False), side=-1)
@b
def _c5_12(sh): return t_close(sh, dict(GARDNER, expr='smug', arms='chin'), None, True, court97(False))
@b
def _c5_13(sh): return close(sh, dict(MARY, expr='determined', arms='cross'), court97(False))
@b
def _c5_15(sh):
    t = wt(sh, 'one')
    clock = (f'<circle cx="{X(.5)}" cy="{Y(.45)}" r="150" fill="#F4F1EA" stroke="{INK}" stroke-width="6"/>'
             + ''.join(f'<path d="M{X(.5) + 130 * math.cos(a):.0f} {Y(.45) + 130 * math.sin(a):.0f} L{X(.5) + 145 * math.cos(a):.0f} {Y(.45) + 145 * math.sin(a):.0f}" stroke="{INK}" stroke-width="4"/>' for a in [i * math.pi / 6 for i in range(12)]))
    hand = G(f'<path d="M{X(.5)} {Y(.45)} V{Y(.45) - 110}" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>', [[0, {'r': 0}], [span(sh)[2], {'r': 420}, 'l']], (X(.5), Y(.45)))
    o = info_bg() + clock + hand + f'<path d="M{X(.5)} {Y(.45)} L{X(.5) + 70} {Y(.45)}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
    return S(sh, o + boxpop(sh, X(.5), Y(.85) if WIDE else Y(.72), '1 HR 10 MIN', tt=t, fill=RED, size=46))
@b
def _c5_16(sh):
    t = wt(sh, 'Guilty')
    o = court97(True, 'determined') + person(X(.2), FYC, P, skin='white', suit='brown', hair='bald', hair_col='grey', moustache='grey', expr='determined', arms='hold', tie=None)
    o += slam_stamp(sh, X(.76), Y(.2), 'GUILTY', t, size=80)
    o += boxpop(sh, X(.76), Y(.4), 'FIRST DEGREE', 'first', fill='#5E6B78', size=36)
    return S(sh, o, cam=shake(t + .12, 8, .3))
@b
def _c5_17(sh):
    t = wt(sh, 'life')
    o = fill_bg('#4A3324') + document(X(.5), Y(.5), 480 if WIDE else 560, 600 if WIDE else 760, 'SENTENCE', 6, sig=True)
    return S(sh, o + slam_stamp(sh, X(.5), Y(.55), 'LIFE', t, size=96), 'push', 1.06)
@b
def _c5_17b(sh):
    o = town() + crowd(-40, W() + 40, FY + 60, 1, 1.0, seed=4) + newspaper(X(.5), Y(.42), 420 if WIDE else 460, 300, 'THE VERDICT', 'meets general approval', rot=-3, masthead='THE LOCAL PAPER')
    return S(sh, o, 'push', 1.06)
@b
def _c5_18(sh):
    st, en, d = span(sh)
    torches = ''.join(G(f'<path d="M{X(x)} {FY - 20} V{FY - 150}" stroke="{WOOD}" stroke-width="8"/><path d="M{X(x) - 14} {FY - 150} Q{X(x)} {FY - 200} {X(x) + 14} {FY - 150} Z" fill="#F7B13C" stroke="{INK}" stroke-width="2"/>', bob(0, d, 6, .4 + i * .05)) for i, x in enumerate((.12, .3, .7, .88)))
    o = jail_night() + crowd(-40, W() + 40, FY + 40, 2, 1.0, seed=9) + torches
    fx('crowd', sh, 0, .5)
    return S(sh, o, 'push', 1.05)
@b
def _c5_19(sh):
    o = jail_night() + G(crowd(-40, W() + 40, FY + 40, 2, 1.0, seed=9), [[0, {'ty': 0}], [1.2, {'ty': 80, 'o': .5}, 'o']])
    o += person(X(.5), FYC + 20, P * 1.1, expr='angry', arms='up', **DEPUTY)
    return S(sh, o + label(sh, X(.26), Y(.14), 'deputy sheriff', (X(.46), Y(.42)), wt(sh, 'deputy')), 'push')
# ---- EPILOGUE
@b
def _e01(sh): return t_place(sh, prison(), 'Moundsville, West Virginia.')
@b
def _e02(sh):
    o = prison(rain=True) + overlay_dark(.2) + boxpop(sh, X(.5), Y(.18), 'SPRING 1900', 'spring', fill='#5E6B78')
    return S(sh, o, 'push', 1.06)
@b
def _e03(sh):
    hz = Y(.74) if WIDE else Y(.64)
    o = mountains(dusk=True, hz=hz) + farmhouse(X(.7), FY, .9) + person(X(.36), FYC, P, expr='closed', arms='hold', **dict(MARY, hair_col='white'))
    return S(sh, o + boxpop(sh, X(.36), Y(.14), 'UNTIL 1916', '1916', fill='#5E6B78', size=40), 'push')
@b
def _e04(sh):
    o = hill_cemetery(snow=False) + gravestone(X(.5), FY + 60, 2.6 if WIDE else 2.4, '', '#B4B6B8')
    o += caps(X(.5), FY - 200, 'ZONA HEASTER SHUE', 30) + caps(X(.5), FY - 140, 'GREENBRIER GHOST', 36, '#2F4A6B')
    return S(sh, o, cam=push(span(sh)[2], 1.12), o=(X(.5), FY - 170))
@b
def _e04b(sh):
    o = fill_bg('#232326') + curtain(-20, -20, X(.3), H() + 40) + curtain(X(.72), -20, X(.3), H() + 40, side='l') + stage(X(.5), FY)
    o += person(X(.5), FY, P * 1.1, expr='happy', arms='up', **dict(ZONA, suit=('#F4F4F2', '#D9D9D4')))
    return S(sh, o + popin(sign(X(.5), Y(.12), 'EVERLASTING FAINT', size=40, fill='#F2EBD0'), wt(sh, 'Everlasting'), (X(.5), Y(.12))), 'push')
@b
def _e05(sh):
    return S(sh, road_scene() + marker(X(.62) if WIDE else X(.5), FY + 30, 1.2) + boxpop(sh, X(.2) if WIDE else X(.5), Y(.16), '1991', '1991', fill='#5E6B78', size=50), 'push')
@b
def _e06(sh): return news(sh, 'THE SHUE CASE', 'the evidence was entirely circumstantial', 'entirely', 'THE LOCAL PAPER, 1897')
@b
def _e06b(sh):
    o = info_bg() + f'<rect x="{X(.5) - 4}" y="0" width="8" height="{H()}" fill="{INK}"/>' if WIDE else info_bg()
    book = g(X(.25) if WIDE else X(.5), Y(.5) if WIDE else Y(.28), 1.4, f'<rect x="-80" y="-100" width="160" height="200" fill="#7C2F35" stroke="{INK}" stroke-width="4"/>' + caps(0, -40, 'LAW', 30, '#F2EBD0'))
    o += book + popin(gzona(X(.25) + 90 if WIDE else X(.5) + 90, Y(.5) + 120 if WIDE else Y(.28) + 120, .5, 'happy', op=.7), .4, (X(.25), Y(.5)))
    o += popin(person(X(.75) if WIDE else X(.5), FY + (0 if WIDE else 40), P, skin='white', suit='teal', hair='swoop', hair_col='black', glasses=True, expr='smug', arms='shrug'), wt(sh, 'Others'), (X(.75), Y(.6)))
    return S(sh, o)
@b
def _e06c(sh):
    o = road_scene(dusk=True) + marker(X(.5), FY + 30, 1.3) + gzona(X(.5), FY - 390, .9, 'smug', 'shrug', .7)
    return S(sh, o, 'push', 1.06)
@b
def _e07(sh):
    st, en, d = span(sh)
    o = mary_bedroom() + person(X(.32), FYC + 30, P, expr='sad', look=5, stance='sit', **MARY) + G(gzona(X(.66), FYC, P), [[0, {'o': 1}], [d * .4, {'o': 1}], [d - .2, {'o': 0}]])
    return S(sh, o, 'push', 1.04)
@b
def _e08(sh):
    st, en, d = span(sh)
    bits = [fill_bg('#3A3448') + folded_sheet(X(.5), Y(.6), 2.4), fill_bg('#3A3448') + tub(X(.5), Y(.8), 2.4, '#B03A3A'),
            mary_bedroom() + gzona(X(.6), FYC, P), mountains(snow=True, night=True) + schoolhouse(X(.5), FY, 1.1, glow=True),
            court97(False) + witness_chair(X(.5), FY + 10, 1.3)]
    lay = ''
    for i, b_ in enumerate(bits):
        t0, t1 = i * d / len(bits), (i + 1) * d / len(bits)
        lay += G(b_ + f'<rect x="-200" y="-200" width="{W() + 400}" height="{H() + 400}" fill="#C9B26A" opacity=".18"/>', [[t0 - .001, {'o': 0}], [t0, {'o': 1}, 'h'], [t1 - .001, {'o': 1}], [t1, {'o': 0}, 'h']] if i else [[0, {'o': 1}], [t1 - .001, {'o': 1}], [t1, {'o': 0}, 'h']])
        fx('whoosh', sh, t0, .3)
    return S(sh, lay, 'push', 1.05)
@b
def _e09(sh):
    o = court97(False) + f'<path d="M{X(.5) - 60} -40 L{X(.5) + 60} -40 L{X(.5) + 200} {FY + 20} L{X(.5) - 200} {FY + 20} Z" fill="#F7E6A8" opacity=".25"/>'
    o += witness_chair(X(.5), FY + 10, 1.2) + person(X(.5), FY - 30, P, expr='determined', arms='hold', **MARY)
    for i, (t, w) in enumerate((('THE SHEET', 'sheet'), ('THE QUESTIONS', 'asking'), ('NO LIES', 'lie'))):
        x, y = (X(.16), Y(.2 + i * .14)) if WIDE else (X(.5), Y(.1 + i * .07))
        o += boxpop(sh, x, y, t, w, fill=['#5E6B78', '#3E7C7A', GREEN][i], size=30)
    return S(sh, o, 'push', 1.05)
@b
def _e10(sh):
    ln = line(sh)
    o = host_wall() + host(X(.38) if WIDE else X(.5), H() * 1.3, 3.0 if WIDE else 3.4, expr='grin', arms='point_r', talk=(ln['t0'], ln['t1']))
    thumb = portrait(X(.62), Y(.2), 360, 230, f'<rect x="{X(.62)}" y="{Y(.2)}" width="360" height="230" fill="#1E2A44"/>' + g(X(.62) + 180, Y(.2) + 220, .32, victorian(0, 0, 1, True)))
    o += popin(thumb + caps(X(.62) + 180, Y(.2) + 260, 'THE LEGALLY HAUNTED HOUSE', 22, '#FFFFFF'), wt(sh, 'Nyack'), (X(.75), Y(.35))) if WIDE else popin(thumb.replace(str(X(.62)), str(X(.2))), wt(sh, 'Nyack'), (X(.5), Y(.3)))
    o += popin(sign(X(.62) + 180 if WIDE else X(.5), Y(.12), 'SUBSCRIBE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'subscribe'), (X(.75), Y(.12)))
    return S(sh, o)
@b
def _end(sh): return scene(sh['start'], sh['end'], end_card(), xin=.4)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
