"""The Flannan Isles lighthouse keepers (December 1900). One builder per shot id.
Nobody is shown in the water or hurt: empty rooms, the landing, the sea, objects and faces.
Reuses the Lizzie Borden / Greenbrier helper props (clock, kitchen, stove, stamps, boxes, host)."""
import sys, os, math, random
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'lizzie-borden')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost'))
from lizzie_shots import *
B.clear()

# ---------------------------------------------------------------- cast (model sheet)
def brass(): return ''.join(f'<circle cx="0" cy="{y}" r="3.4" fill="{GOLD}" stroke="#161616" stroke-width="1.2"/>' for y in (-132, -112, -92, -72))
NAVY = ('#26324A', '#1B2436')
DUCAT = dict(skin='peach', suit=NAVY, hair='side', hair_col='dark', beard='dark', hat='cap', hat_col='#1B2436', tie=None, lapels=False, extras=brass())
MARSHALL = dict(skin='peach', suit=NAVY, hair='swoop', hair_col='brown', hat='cap', hat_col='#1B2436', tie=None, lapels=False, extras=brass())
MCARTHUR = dict(skin='tan', suit=NAVY, hair='curly', hair_col='black', moustache='black', tie=None, lapels=False, extras=brass())
MCA_SHIRT = dict(skin='tan', suit=('#EDE6D6', '#D3CAB6'), hair='curly', hair_col='black', moustache='black', tie=None, lapels=False)
MOORE = dict(skin='peach', suit=NAVY, hair='side', hair_col='auburn', moustache='auburn', hat='cap', hat_col='#1B2436', tie=None, lapels=False, extras=brass())
OIL = ('#E3B53A', '#C99A24')
DUCAT_OIL = dict(DUCAT, suit=('#3A4A3E', '#2C3A30'), extras='')       # sea boots and a waterproof
MARSH_OIL = dict(MARSHALL, suit=OIL, extras='')                        # sea boots and oilskins
HARVIE = dict(skin='white', suit='navy', hair='side', hair_col='grey', beard='grey', hat='cap', hat_col='#F4F1EA', tie=None, lapels=False, extras=brass())
HOLMAN = dict(skin='white', suit='black', hair='bald', hair_col='grey', moustache='grey', hat='cap', hat_col='#2B2C30', tie=None, lapels=False)
MUIRHEAD = dict(skin='white', suit='black', hair='bald', hair_col='white', moustache='white', hat='bowler', hat_col='#2B2C30', glasses=True, tie='#2B2C30')
STEVENSON = dict(skin='white', suit='grey', hair='side', hair_col='brown', moustache='brown', tie='#2F3D5C')
LAWSON = dict(skin='white', suit='brown', hair='bald', hair_col='brown', beard='brown', tie=None, lapels=False)
GIBSON = dict(skin='white', suit='olive', hair='swoop', hair_col='dark', tie='#7C2F35', glasses=True)
GADDIS = dict(skin='white', suit='grey', hair='side', hair_col='grey', glasses=True, tie='#C0392F')
DASH = dict(skin='white', suit='hoodie', hair='swoop', hair_col='brown', glasses=True, tie=None, lapels=False)
SAILOR = dict(skin='white', suit='navy', hair='none', hat='cap', hat_col='#F4F1EA', tie=None, lapels=False)
WIDOW = dict(skin='white', suit=('#26262B', '#18181C'), hair='bun', hair_col='dark', tie=None, lapels=False)
KIDW = dict(skin='white', suit=('#26262B', '#18181C'), hair='swoop', hair_col='dark', tie=None, lapels=False)

SEA, SEA_D, ROCK, ROCK_D, TURF = '#3F6E8C', '#2F566E', '#7A7368', '#5E584F', '#6F9A5A'
NSEA, NSKY = '#1C2B45', '#121A2E'


# ---------------------------------------------------------------- locations and props
def waves(y0, col='#FFFFFF', n=4, seed=3, op=.5):
    r = random.Random(seed)
    o = ''
    for k in range(n):
        y = y0 + k * (H() - y0) / n + 20
        for x in range(-60, int(W()) + 80, 150):
            xx = x + r.uniform(-30, 30)
            o += f'<path d="M{xx:.0f} {y:.0f} q18 -12 36 0 q18 12 36 0" fill="none" stroke="{col}" stroke-width="3" opacity="{op}"/>'
    return o


def seascape(night=False, storm=False, hz=None):
    hz = hz if hz is not None else Y(.56)
    skyc = NSKY if night else ('#7E8A96' if storm else '#B9CFDB')
    o = fill_bg(skyc)
    if night: o += stars(50) + moon(X(.84), Y(.14), 34)
    elif storm: o += ''.join(g(X(fx_), Y(fy), k, blob_cloud('#5E6670')) for fx_, fy, k in ((.2, .12, 1.4), (.55, .08, 1.7), (.85, .16, 1.3)))
    else: o += cloud(X(.18), Y(.12), .8) + cloud(X(.74), Y(.18), .6)
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H() + 200}" fill="{NSEA if night else (SEA_D if storm else SEA)}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += waves(hz, '#FFFFFF', 4, op=.35 if night else .55)
    return o


def blob_cloud(col):
    return f'<path d="{blob(0, 0, 110, 46, seed=5)}" fill="{col}" stroke="{INK}" stroke-width="3"/>'


def tower(x, y, s=1, lit=True, beam=None, night=False):
    """White lighthouse tower with a black lantern. (x, y) = base. beam: None | 'r' | 'l' | 'sweep' (animated)."""
    o = [f'<path d="M-34 0 L-26 -210 H26 L34 0 Z" fill="#F4F1EA" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<path d="M12 0 L14 -210 H26 L34 0 Z" fill="#D9D4C8"/>',
         f'<rect x="-40" y="-224" width="80" height="16" fill="#2B2C30" stroke="{INK}" stroke-width="3"/>',
         f'<rect x="-24" y="-270" width="48" height="46" fill="{"#F7D35C" if lit else "#3A4150"}" stroke="{INK}" stroke-width="3"/>',
         f'<path d="M-24 -258 H24 M-8 -270 V-224 M8 -270 V-224" stroke="#2B2C30" stroke-width="3"/>',
         f'<path d="M-30 -270 Q0 -300 30 -270 Z" fill="#2B2C30" stroke="{INK}" stroke-width="3"/><path d="M0 -292 V-304" stroke="{INK}" stroke-width="4"/>',
         f'<rect x="-10" y="-40" width="20" height="40" fill="#5A4A44" stroke="{INK}" stroke-width="2.4"/>']
    for wy in (-160, -110): o.append(f'<rect x="-6" y="{wy}" width="12" height="18" fill="#2E3A52" stroke="{INK}" stroke-width="2"/>')
    if lit and beam:
        bm = f'<path d="M0 -247 L900 -330 L900 -164 Z" fill="#FFF3B0" opacity="{.35 if night else .22}"/>'
        if beam == 'l': bm = f'<g transform="scale(-1 1)">{bm}</g>'
        o.insert(0, bm)
    if lit: o.append(f'<circle cx="0" cy="-247" r="34" fill="#FFF3B0" opacity=".35"/>')
    return g(x, y, s, ''.join(o))


def quarters(x, y, s=1, night=False):
    win = '#F2D98B' if night else '#8FA6B6'
    return g(x, y, s, f'<rect x="-120" y="-70" width="240" height="70" fill="#E9E1CF" stroke="{INK}" stroke-width="{LW2}"/>'
                      f'<path d="M-130 -70 H130 L118 -90 H-118 Z" fill="#5A5A60" stroke="{INK}" stroke-width="3"/>'
                      + ''.join(f'<rect x="{wx}" y="-52" width="28" height="26" fill="{win}" stroke="{INK}" stroke-width="2"/>' for wx in (-100, -50, 30, 80))
                      + f'<rect x="-210" y="-26" width="420" height="26" fill="none" stroke="#C9C2B4" stroke-width="5"/>')


def chapel(x, y, s=1):
    return g(x, y, s, f'<path d="M-40 0 V-46 L0 -76 L40 -46 V0 Z" fill="#9A938A" stroke="{INK}" stroke-width="3"/>'
                      + ''.join(f'<path d="M-40 {yy} H40" stroke="#7E776E" stroke-width="2"/>' for yy in (-12, -24, -36))
                      + f'<rect x="-10" y="-30" width="20" height="30" fill="#2A2320" stroke="{INK}" stroke-width="2.4"/>')


def island(x, y, s=1, night=False, lit=True, beam=None, chapel_=True, ghostly=False):
    """Eilean Mor: steep rock with a green top, the tower and keepers' quarters. (x, y) = waterline centre."""
    o = [f'<path d="M-340 0 L-310 -120 L-250 -170 L-120 -196 L60 -200 L220 -184 L300 -140 L340 0 Z" fill="{ROCK}" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>',
         f'<path d="M120 0 L220 -184 L300 -140 L340 0 Z" fill="{ROCK_D}"/>',
         f'<path d="M-250 -170 L-120 -196 L60 -200 L220 -184 L240 -170 Q0 -160 -240 -160 Z" fill="{"#2F4A30" if night else TURF}" stroke="{INK}" stroke-width="3"/>',
         ''.join(f'<path d="M{xx} -150 L{xx + 14} -40" stroke="{ROCK_D}" stroke-width="3"/>' for xx in (-260, -170, -60, 40, 150, 250))]
    o.append(quarters(-30, -186, .9, night))
    o.append(tower(60, -188, 1, lit, beam, night))
    if chapel_: o.append(chapel(-210, -170, .8))
    o.append(f'<path d="M-360 6 H360" stroke="#FFFFFF" stroke-width="5" opacity=".6"/>')
    return g(x, y, s, ''.join(o))


def isle_scene(night=False, storm=False, lit=True, beam='r', s=None):
    hz = Y(.62)
    return seascape(night, storm, hz) + island(X(.5), hz + 20, s or (1.25 if WIDE else 1.0), night, lit, beam) + (overlay_dark(.15) if night else '')


def steamer(x, y, s=1, name='HESPERUS', hull='#2B2C30', funnel='#C0392F', night=False, flip=False):
    o = (f'<path d="M-200 -40 H200 L170 20 H-180 Z" fill="{hull}" stroke="{INK}" stroke-width="{LW2}"/>'
         f'<rect x="-120" y="-86" width="190" height="46" fill="#E9E1CF" stroke="{INK}" stroke-width="3"/>'
         + ''.join(f'<circle cx="{cx}" cy="-62" r="8" fill="{"#F2D98B" if night else "#8FA6B6"}" stroke="{INK}" stroke-width="2"/>' for cx in (-90, -50, -10, 30))
         + f'<rect x="-20" y="-150" width="36" height="64" fill="{funnel}" stroke="{INK}" stroke-width="3"/><rect x="-20" y="-150" width="36" height="12" fill="#2B2C30"/>'
         f'<path d="M120 -40 V-170 M-160 -40 V-140" stroke="{INK}" stroke-width="5"/>')
    if name: o += f'<rect x="-150" y="-24" width="{tw(name, 22, "caps") + 20}" height="26" fill="#F4F1EA" stroke="{INK}" stroke-width="2"/>' + caps(-140 + tw(name, 22, 'caps') / 2, -11, name, 22)
    return g(x, y, s, o, flip)


def smoke(x, y, s=1):
    return g(x, y, s, ''.join(f'<circle cx="{i * -30}" cy="{-i * 26}" r="{14 + i * 6}" fill="#B9B9B9" stroke="{INK}" stroke-width="2" opacity=".8"/>' for i in range(4)))


def landing_scene(storm=False, twisted=False, box=True, stone_moved=False, heights=False, ropes=False, buoy=True):
    """The west landing: cliff face, crane platform with railings, path, crevice with the rope box higher up."""
    hz = Y(.86)
    o = [fill_bg('#7E8A96' if storm else '#AFC2CE')]
    o.append(f'<path d="M{X(.18)} -200 L{X(.22)} {Y(.2)} L{X(.3)} {Y(.46)} L{X(.34)} {Y(.62)} L{X(.42)} {hz} H{W() + 200} V-200 Z" fill="{ROCK}" stroke="{INK}" stroke-width="{LW2}"/>')
    o.append(''.join(f'<path d="M{X(a)} {Y(b)} l{X(.08)} {Y(.03)}" stroke="{ROCK_D}" stroke-width="3"/>' for a, b in ((.5, .2), (.7, .3), (.6, .5), (.82, .64), (.9, .18))))
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{SEA_D if storm else SEA}"/>' + waves(hz, '#FFFFFF', 2))
    py = Y(.62)                                               # crane platform (70 ft)
    o.append(f'<rect x="{X(.34)}" y="{py}" width="{X(.3)}" height="18" fill="#9A938A" stroke="{INK}" stroke-width="3"/>')
    if twisted:
        o.append(f'<path d="M{X(.35)} {py} V{py - 40} Q{X(.4)} {py - 70} {X(.45)} {py - 30} T{X(.55)} {py - 60} L{X(.63)} {py - 10}" fill="none" stroke="#3A3C42" stroke-width="7" stroke-linecap="round"/>')
    else:
        o.append(f'<path d="M{X(.35)} {py - 44} H{X(.63)}" stroke="#3A3C42" stroke-width="6"/>' + ''.join(f'<path d="M{x} {py} V{py - 44}" stroke="#3A3C42" stroke-width="5"/>' for x in range(int(X(.35)), int(X(.64)), 40)))
    o.append(f'<path d="M{X(.4)} {py} V{py - 160} L{X(.3)} {py - 120}" fill="none" stroke="#3A3C42" stroke-width="9"/><path d="M{X(.3)} {py - 120} V{py - 70}" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<path d="M{X(.64)} {py + 4} Q{X(.78)} {py - 60} {X(.86)} {Y(.2)}" fill="none" stroke="#B9AE9B" stroke-width="14"/>')   # path up
    cy = Y(.26)                                                # crevice (110 ft)
    o.append(f'<path d="M{X(.7)} {cy - 50} L{X(.76)} {cy - 60} L{X(.8)} {cy + 30} L{X(.72)} {cy + 34} Z" fill="#3A342E" stroke="{INK}" stroke-width="3"/>')
    if box: o.append(f'<rect x="{X(.72)}" y="{cy - 20}" width="64" height="44" fill="{WOOD}" stroke="{INK}" stroke-width="3"/><path d="M{X(.72)} {cy} H{X(.72) + 64}" stroke="{INK}" stroke-width="2"/>')
    if buoy: o.append(f'<circle cx="{X(.9)}" cy="{cy}" r="26" fill="none" stroke="#E2563C" stroke-width="12"/><circle cx="{X(.9)}" cy="{cy}" r="26" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    sx = X(.54) if stone_moved else X(.88)
    sy = py - 4 if stone_moved else Y(.46)
    o.append(f'<path d="{blob(sx, sy - 34, 52, 36, seed=9, jit=.2)}" fill="#8C857A" stroke="{INK}" stroke-width="3"/>')
    if ropes:
        o.append(''.join(f'<path d="M{X(a)} {Y(b)} q30 -20 50 6 q20 26 46 -4" fill="none" stroke="#C9A26A" stroke-width="6"/>' for a, b in ((.66, .4), (.74, .5), (.56, .54), (.82, .36))))
    if heights:
        o.append(f'<path d="M{X(.08)} {hz} V{py}" stroke="#FFFFFF" stroke-width="4" stroke-dasharray="10 8"/>')
    if storm: o.append(overlay_dark(.12))
    return ''.join(o)


def measure(x, y0, y1, t, t0, sh, side='l'):
    fx('pop', sh, t0, .5)
    ln = f'<path d="M{x} {y0} V{y1} M{x - 14} {y0} H{x + 14} M{x - 14} {y1} H{x + 14}" stroke="#FFFFFF" stroke-width="5"/>'
    lab = price_box(x + (-110 if side == 'l' else 110), (y0 + y1) / 2, t, fill=RED, size=34)
    return G(ln, draw(t0, .5)) + popin(lab, t0 + .3, (x, (y0 + y1) / 2))


def lamp_room(lit=True):
    o = fill_bg('#2A3142') + ''.join(f'<path d="M{x} -200 V{H() + 200}" stroke="#1E2433" stroke-width="10"/>' for x in range(0, int(W()) + 100, 160))
    cx, cy = X(.5), Y(.48)
    o += f'<rect x="-200" y="{Y(.82)}" width="{W() + 400}" height="{H()}" fill="#4A4642"/><path d="M-200 {Y(.82)} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += f'<rect x="{cx - 40}" y="{cy + 150}" width="80" height="{Y(.82) - cy - 150}" fill="#3A3C42" stroke="{INK}" stroke-width="3"/>'
    o += f'<path d="M{cx} {cy - 170} L{cx + 120} {cy - 60} L{cx + 120} {cy + 60} L{cx} {cy + 160} L{cx - 120} {cy + 60} L{cx - 120} {cy - 60} Z" fill="#BFE6FF" stroke="{INK}" stroke-width="{LW2}" opacity=".9"/>'
    o += ''.join(f'<path d="M{cx - 120} {cy + k} H{cx + 120}" stroke="#7FA9C9" stroke-width="3"/>' for k in range(-50, 60, 22))
    if lit: o += f'<circle cx="{cx}" cy="{cy}" r="60" fill="#FFF3B0" stroke="{INK}" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="160" fill="#FFF3B0" opacity=".18"/>'
    else: o += f'<circle cx="{cx}" cy="{cy}" r="40" fill="#8A8A80" stroke="{INK}" stroke-width="2"/>'
    return o


def bunk_room():
    hz = Y(.84)
    o = [fill_bg('#D8CFB8'), f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>']
    for i, bx in enumerate((.2, .5, .8) if WIDE else (.5,)):
        for k, by in enumerate((hz - 20, hz - 200) if not WIDE else (hz - 20,)):
            o.append(bed(X(bx), by, 300 if WIDE else 360, ['#5C6E8A', '#7C5A8A', '#6E8A5C'][(i + k) % 3]))
    o.append(window(X(.5) - 80 if WIDE else X(.2), Y(.12), 160, 140, '#9FB2C2'))
    return ''.join(o)


def pegs(coats=(False, False, True), name=None):
    o = fill_bg('#CFC6B0') + f'<rect x="{X(.15)}" y="{Y(.2)}" width="{X(.7)}" height="22" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'
    for i, on in enumerate(coats):
        px = X(.28) + i * X(.22)
        o += f'<circle cx="{px}" cy="{Y(.2) + 11}" r="9" fill="{WOOD_D}" stroke="{INK}" stroke-width="2"/>'
        if on:
            o += (f'<path d="M{px} {Y(.24)} L{px - 80} {Y(.3)} L{px - 90} {Y(.72)} H{px + 90} L{px + 80} {Y(.3)} Z" fill="#2F3A2E" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>'
                  f'<path d="M{px} {Y(.24)} V{Y(.72)}" stroke="{INK}" stroke-width="2.4"/>' + ''.join(f'<circle cx="{px + 12}" cy="{Y(.36) + k * 60}" r="5" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>' for k in range(4)))
            if name: o += sign(px, Y(.8), name, size=30, fill='#F4F1EA')
    o += f'<rect x="-200" y="{Y(.86)}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>'
    return o


def slate(cx, cy, w, h, lines_=(), size=30, kf=None):
    o = (f'<rect x="{cx - w / 2 - 14}" y="{cy - h / 2 - 14}" width="{w + 28}" height="{h + 28}" rx="6" fill="{WOOD}" stroke="{INK}" stroke-width="{LW2}"/>'
         f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="#2E3438" stroke="{INK}" stroke-width="2"/>')
    if lines_:
        tx = '\n'.join(lines_)
        o += text(cx - w / 2 + 30, cy, tx, size, SCRIPT, '#EDEDE6', 'start', lh=1.3, kf=kf)
    return o


def logbook(cx, cy, w, h, left='', right='', size=26, kf=None):
    o = (f'<rect x="{cx - w / 2 - 10}" y="{cy - h / 2 - 10}" width="{w + 20}" height="{h + 20}" rx="8" fill="#5A2E2E" stroke="{INK}" stroke-width="{LW2}"/>'
         f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w / 2}" height="{h}" fill="#F4EDD9" stroke="{INK}" stroke-width="2"/>'
         f'<rect x="{cx}" y="{cy - h / 2}" width="{w / 2}" height="{h}" fill="#F4EDD9" stroke="{INK}" stroke-width="2"/>')
    for k in range(int(h / 34) - 1):
        yy = cy - h / 2 + 40 + k * 34
        o += f'<path d="M{cx - w / 2 + 16} {yy} H{cx - 16} M{cx + 16} {yy} H{cx + w / 2 - 16}" stroke="#C9C0A8" stroke-width="1.6"/>'
    if left: o += text(cx - w / 2 + 24, cy, left, size, SCRIPT, '#2B2C30', 'start', lh=1.3)
    if right: o += text(cx + 24, cy, right, size, SCRIPT, '#2B2C30', 'start', lh=1.3, kf=kf)
    return o


def calendar_card(sh, t, tt=.2, x=None, y=None):
    x, y = x or X(.82), y or Y(.18)
    fx('paper', sh, tt, .5)
    o = (f'<rect x="{x - 110}" y="{y - 70}" width="220" height="150" rx="8" fill="#F4F1EA" stroke="{INK}" stroke-width="3"/>'
         f'<rect x="{x - 110}" y="{y - 70}" width="220" height="40" rx="8" fill="{RED}" stroke="{INK}" stroke-width="3"/>' + caps(x, y + 26, t, 40))
    return popin(o, tt, (x, y))


def map_scot(dot=True):
    o = fill_bg('#3F6E8C') + waves(Y(.1), '#FFFFFF', 6, op=.25)
    o += f'<path d="M{X(.5)} {Y(.08)} L{X(.62)} {Y(.12)} L{X(.6)} {Y(.3)} L{X(.7)} {Y(.46)} L{X(.66)} {Y(.62)} L{X(.74)} {Y(.86)} L{X(.56)} {Y(.92)} L{X(.5)} {Y(.7)} L{X(.44)} {Y(.52)} L{X(.48)} {Y(.36)} L{X(.42)} {Y(.2)} Z" fill="#8FAE7C" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>'
    o += f'<path d="{blob(X(.34), Y(.2), 34, 60, seed=4)}" fill="#8FAE7C" stroke="{INK}" stroke-width="3"/>' + caps(X(.34), Y(.36), 'LEWIS', 24, '#FFFFFF')
    o += caps(X(.58), Y(.5), 'SCOTLAND', 34)
    if dot: o += f'<circle cx="{X(.2)}" cy="{Y(.17)}" r="12" fill="{RED}" stroke="{INK}" stroke-width="3"/>' + caps(X(.2), Y(.1), 'FLANNAN ISLES', 26, '#FFFFFF')
    return o


def wave_big(x, y, s=1):
    return g(x, y, s, f'<path d="M-300 0 Q-260 -260 -40 -330 Q140 -360 220 -240 Q140 -270 80 -220 Q160 -180 150 -110 Q60 -170 0 -100 Q-60 0 -300 0 Z" fill="#E9F3F8" stroke="{INK}" stroke-width="{LW2}"/>'
                      f'<path d="M-260 0 Q-200 -200 -40 -280 Q60 -300 120 -250" fill="none" stroke="#7FA9C9" stroke-width="6"/>')


def door_gate():
    o = fill_bg('#AFC2CE') + f'<rect x="-200" y="{Y(.84)}" width="{W() + 400}" height="{H()}" fill="#9A938A"/>'
    o += f'<rect x="{X(.1)}" y="{Y(.2)}" width="{X(.8)}" height="{Y(.64)}" fill="#E9E1CF" stroke="{INK}" stroke-width="{LW2}"/>'
    o += door(X(.56), Y(.34), 160, Y(.5), '#3A4A5E')
    o += f'<path d="M-40 {Y(.6)} H{X(.4)}" stroke="#3A3C42" stroke-width="8"/>' + ''.join(f'<path d="M{x} {Y(.84)} V{Y(.56)}" stroke="#3A3C42" stroke-width="7"/>' for x in range(0, int(X(.4)), 34))
    o += f'<rect x="{X(.36)}" y="{Y(.56)}" width="30" height="{Y(.28)}" fill="#3A3C42" stroke="{INK}" stroke-width="2"/>'
    return o


def fill_ghost(x, y, s=1, op=.5):
    return ghost(x, y, s, 'soldier', 'neutral', op).replace(tricorn(), '')


# ================================================================= builders
# ---- COLD OPEN
@b
def _o01(sh):
    fx('whoosh', sh)
    return S(sh, isle_scene(beam='r') + caption(sh, 'Flannan Isles, Scotland.'), 'pull')
@b
def _o02(sh):
    t = wt(sh, 'three')
    o = seascape(storm=False, hz=Y(.72)) + overlay_dark(.35) + island(X(.5), Y(.74), 1.9 if WIDE else 1.4, True, True, 'r')
    o += popin(caps(X(.5), Y(.12), '1900', 60, '#FFFFFF'), wt(sh, 'December'), (X(.5), Y(.12)))
    o += ''.join(popin(person(X(.36) + i * 46, Y(.74) - 330 * (1.9 if WIDE else 1.4) / 1.9, .3, **k), t + i * .15, (X(.36), Y(.4))) for i, k in enumerate((DUCAT, MARSHALL, MCARTHUR)))
    return S(sh, o, 'push', 1.06)
@b
def _o03(sh):
    st, en, d = span(sh)
    o = seascape() + island(X(.82), Y(.6), .6, lit=False) + G(steamer(X(.25), Y(.68), .9 if WIDE else .7) + smoke(X(.25), Y(.68) - 140, .8), [[0, {'tx': -60}], [d, {'tx': 80}, 'l']])
    return S(sh, o + calendar_card(sh, 'DEC 26', wt(sh, 'Boxing'), X(.18), Y(.18)), 'push', 1.04)
@b
def _o05(sh):
    o = landing_scene() + popin(text(X(.5), Y(.44), '?', 200, SCRIPT_B, '#FFFFFF', stroke=INK, sw=8), wt(sh, 'bodies'), (X(.5), Y(.44)))
    return S(sh, o, 'push', 1.08)
@b
def _o06(sh):
    t1, t2, t3 = wt(sh, 'meal'), wt(sh, 'chair'), wt(sh, 'logbook')
    o = kitchen() + overlay_dark(.2)
    o += f'<rect x="{X(.12)}" y="{Y(.6)}" width="{X(.4)}" height="20" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/><path d="M{X(.15)} {Y(.62)} V{Y(.84)} M{X(.49)} {Y(.62)} V{Y(.84)}" stroke="{WOOD_D}" stroke-width="10"/>'
    plates = ''.join(f'<ellipse cx="{X(.18) + k * 90}" cy="{Y(.59)}" rx="36" ry="10" fill="#F4F4F2" stroke="{INK}" stroke-width="2.4"/>' for k in range(3))
    chair = g(X(.62), Y(.84), 1.1, f'<g transform="rotate(-78)"><rect x="-40" y="-150" width="12" height="150" fill="{WOOD}" stroke="{INK}" stroke-width="3"/><rect x="-40" y="-70" width="90" height="12" fill="{WOOD}" stroke="{INK}" stroke-width="3"/><path d="M40 -60 V0" stroke="{WOOD}" stroke-width="10"/></g>')
    o += popin(plates, t1, (X(.3), Y(.59))) + popin(chair, t2, (X(.62), Y(.8))) + popin(logbook(X(.8), Y(.36), 300, 190, '', ''), t3, (X(.8), Y(.36)))
    for t in (t1, t2, t3): fx('pop', sh, t, .5)
    return S(sh, o, 'push', 1.05)
@b
def _o08(sh): return S(sh, host_say(sh, 'surprised', 'shrug'), 'push', 1.06)
@b
def _o09(sh): return S(sh, map_scot(), cam=punch(.6, 1.5, 1.0), o=(X(.2), Y(.17)))
# ---- CH1
@b
def _c1_01(sh):
    hz = Y(.62)
    o = seascape(hz=hz)
    for i, (fx_, sc) in enumerate(((.12, .25), (.26, .35), (.42, .5), (.58, .3), (.72, .22), (.85, .28), (.95, .18))):
        o += g(X(fx_), hz + 14, sc * (1.3 if WIDE else .9), f'<path d="{blob(0, -80, 180, 90, seed=i + 2, jit=.25)}" fill="{ROCK}" stroke="{INK}" stroke-width="5"/><path d="M-170 -110 Q0 -190 170 -110 Q0 -140 -170 -110 Z" fill="{TURF}"/>')
    return t_place(sh, o, 'Outer Hebrides, Scotland.')
@b
def _c1_02(sh):
    o = seascape(hz=Y(.8)) + f'<path d="M-200 {Y(.66)} Q{X(.5)} {Y(.56)} {W() + 200} {Y(.64)} V{H() + 200} H-200 Z" fill="{TURF}" stroke="{INK}" stroke-width="3"/>'
    o += chapel(X(.5), Y(.68), 3.0 if WIDE else 2.6) + label(sh, X(.78) if WIDE else X(.5), Y(.18), 'Chapel of St Flannan', (X(.56), Y(.42)), wt(sh, 'chapel'))
    o += popin(price_box(X(.24) if WIDE else X(.5), Y(.86) if WIDE else Y(.3), 'ONE SMALL STONE ROOM', fill='#5E6B78', size=30), wt(sh, 'Little'), (X(.24), Y(.86)))
    return S(sh, o, 'push', 1.06)
@b
def _c1_03(sh):
    t = wt(sh, 'approved')
    o = fill_bg('#4A3324') + document(X(.5), Y(.5), 420 if WIDE else 500, 520 if WIDE else 640, 'FLANNAN ISLES LIGHT', 8, rot=-3) + caps(X(.5), Y(.86), '1896', 56, '#FFFFFF')
    return S(sh, o + slam_stamp(sh, X(.5), Y(.56), 'APPROVED', t, col=GREEN, size=60), 'push', 1.05)
@b
def _c1_04(sh):
    t2 = wt(sh, 'built')
    o = info_bg() + document(X(.3), Y(.62), 240, 180, 'PLANS', 3, rot=-6)
    o += person(X(.3), FY, P, expr='determined', arms='hold', **STEVENSON) + label(sh, X(.3), Y(.12), 'David Alan Stevenson', (X(.3), Y(.3)), wt(sh, 'David'))
    o += G(person(X(.72), FY, P, expr='happy', arms='up', **LAWSON) + label(sh, X(.72), Y(.12) + (0 if WIDE else 60), 'George Lawson', (X(.72), Y(.3)), t2 + .2), fade(t2, .3))
    if not WIDE: o = o.replace('', '')
    return S(sh, o, 'push', 1.05)
@b
def _c1_05(sh):
    hz = Y(.86)
    o = seascape(hz=hz)
    o += f'<path d="M{X(.25)} {hz} L{X(.3)} {Y(.52)} H{X(.8)} L{X(.84)} {hz} Z" fill="{ROCK}" stroke="{INK}" stroke-width="{LW2}"/><path d="M{X(.3)} {Y(.52)} H{X(.8)} V{Y(.56)} H{X(.3)} Z" fill="{TURF}" stroke="{INK}" stroke-width="3"/>'
    ts = 1.2 if WIDE else 1.0
    o += tower(X(.56), Y(.52), ts, True, None)
    o += measure(X(.7), Y(.52), Y(.52) - 300 * ts, '75 FT', wt(sh, '75'), sh, 'r') + measure(X(.2), hz, Y(.52), '200 FT', wt(sh, '200'), sh, 'l')
    return S(sh, o, 'push', 1.04)
@b
def _c1_06(sh):
    st, en, d = span(sh)
    o = landing_scene(box=False, buoy=False) + G(f'<rect x="{X(.3) - 30}" y="{Y(.62) - 70}" width="60" height="44" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>', [[0, {'ty': 140}], [d, {'ty': 0}, 'l']])
    o += steamer(X(.14), Y(.9), .5, None)
    return S(sh, o, 'push', 1.05)
@b
def _c1_07(sh):
    t = wt(sh, 'first')
    o = lamp_room(False) + G(lamp_room(True), fade(t, .3)) + calendar_card(sh, 'DEC 7, 1899', wt(sh, 'December'), X(.78) if WIDE else X(.5), Y(.16))
    fx('ding', sh, t, .5)
    return S(sh, o, 'push', 1.06)
@b
def _c1_08(sh):
    t = wt(sh, 'fourth')
    o = isle_scene(beam=None, s=.9 if WIDE else .7)
    o += ''.join(person(X(.38) + i * 90, Y(.6), .55, **k) for i, k in enumerate((DUCAT, MARSHALL, MCARTHUR)))
    inset = panel(X(.66), Y(.06), X(.3), Y(.36) if WIDE else Y(.24), small_house(X(.76), Y(.06) + (Y(.36) if WIDE else Y(.24)) - 20, .45) + person(X(.88), Y(.06) + (Y(.36) if WIDE else Y(.24)) - 20, .5, **MOORE) + caps(X(.81), Y(.1), 'BRESCLETE, LEWIS'.replace('BRESCLETE', 'BREASCLETE'), 20), '#B9CFDB')
    return S(sh, o + G(inset, slide(t, 0, -40)), 'push', 1.04)
@b
def _c1_09(sh):
    st, en, d = span(sh)
    o = seascape() + G(steamer(X(.5), Y(.66), 1.4 if WIDE else 1.0) + smoke(X(.5), Y(.66) - 200, 1.1), [[0, {'tx': -80}], [d, {'tx': 60}, 'l']]) + caption(sh, 'The Hesperus.')
    o += popin(price_box(X(.5), Y(.14), 'EVERY 2 WEEKS OR SO', fill='#5E6B78', size=34), wt(sh, 'every'), (X(.5), Y(.14)))
    return S(sh, o, 'push', 1.04)
def _spot_age(sh, who, lab, age, word):
    t = wt(sh, word)
    st, en, d = span(sh)
    sc, cx, fy = 1.5, W() / 2, H() * .8
    o = stage(cx, fy) + G(person(cx, fy, sc, **who), fade(0, .35))
    o += label_arrow(cx + 300, H() * .2, lab, (cx + 60, head_y(fy, sc) - 20), 36, kf=type_cps(.4, lab, 18))
    o += boxpop(sh, X(.2), Y(.3), age, tt=t, fill=RED, size=60)
    fx('boom', sh, 0, .45)
    return scene(st, en, frame_svg(o, 'spotlight'), cam=push(d, 1.06))
@b
def _c1_10(sh): return _spot_age(sh, dict(DUCAT, expr='determined'), 'James Ducat, principal keeper', '43', '43')
@b
def _c1_11(sh): return _spot_age(sh, dict(MARSHALL, expr='happy'), 'Thomas Marshall', '28', '28')
@b
def _c1_12(sh): return _spot_age(sh, dict(MCARTHUR, expr='neutral'), 'Donald McArthur, occasional keeper', '40', '40')
@b
def _c1_13(sh):
    o = small_house(X(.5), FY + 20, 1.6 if WIDE else 1.3) + ''
    o = fill_bg('#B9CFDB') + f'<rect x="-200" y="{FY}" width="{W() + 400}" height="{H()}" fill="#8FAE7C"/>' + o
    o += person(X(.24) if WIDE else X(.3), FY + 20, P, expr='neutral', arms='hold', **MOORE) + label(sh, X(.24) if WIDE else X(.36), Y(.12), 'Joseph Moore', (X(.24) if WIDE else X(.3), Y(.4)), .3)
    return S(sh, o, 'push', 1.05)
@b
def _c1_14(sh):
    o = t_desk.__wrapped__ if False else None
    bg = fill_bg('#D8CFB8') + window(X(.62), Y(.12), 260, 200, 'sky') + f'<rect x="-200" y="{Y(.78)}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>'
    hx = X(.4) if WIDE else X(.5)
    o = bg + person(hx, FY + 10, P * 1.3, expr='determined', arms='hold', **DUCAT) + desk(hx, Y(.8), 560, 200) + logbook(hx, Y(.79), 200, 40)
    o += gbub(sh, X(.68) if WIDE else X(.5), Y(.2), 'basically:\nLamp lit. Log written.\nRepeat.', tail=(hx + 30, Y(.32)))
    return S(sh, o, 'push', 1.05)
@b
def _c1_15(sh):
    t = wt(sh, 'five')
    o = info_bg() + person(X(.3) if WIDE else X(.5), FY, P, expr='worried', **MARSHALL) + document(X(.68) if WIDE else X(.5), Y(.42) if WIDE else Y(.3), 300, 340, 'FINE', 5, rot=4)
    return S(sh, o + slam_stamp(sh, X(.68) if WIDE else X(.5), Y(.48) if WIDE else Y(.34), '5 SHILLINGS', t, size=48), 'push', 1.05)
# ---- CH2
@b
def _c2_01(sh):
    return S(sh, seascape(night=True, hz=Y(.66)) + island(X(.6), Y(.68), .8 if WIDE else .6, True, False) + calendar_card(sh, 'DEC 15', .3, X(.2), Y(.2)) + caption(sh, 'Around midnight.', 1.0), 'push', 1.05)
@b
def _c2_02(sh):
    st, en, d = span(sh)
    o = seascape(night=True, hz=Y(.6)) + G(steamer(X(.4), Y(.7), 1.3 if WIDE else 1.0, 'ARCHTOR', '#3A2A22', '#D8A43A', True), [[0, {'tx': -40}], [d, {'tx': 40}, 'l']])
    o += person(X(.66), Y(.92), P * .9, expr='neutral', arms='chin', **HOLMAN) + label(sh, X(.8), Y(.14), 'Captain Holman, Archtor', (X(.66), Y(.48)), wt(sh, 'captain'))
    return S(sh, o + overlay_dark(.1), 'push', 1.05)
@b
def _c2_03(sh):
    return S(sh, seascape(night=True, hz=Y(.66)) + island(X(.5), Y(.68), 1.4 if WIDE else 1.0, True, False) + overlay_dark(.3), cam=push(span(sh)[2], 1.25), o=(X(.5), Y(.4)))
@b
def _c2_04(sh):
    t = wt(sh, 'never')
    o = office('#9AA6B2') + desk(X(.5), Y(.68), 640, 200) + papers(X(.42), Y(.68), 8, 140) + G(document(X(.62), Y(.6), 160, 110, 'ARCHTOR', 2, rot=8), slide(.2, 0, -200, .5))
    o += popin(text(X(.5), Y(.22), 'never passed on', 54, SCRIPT, RED, stroke='#FFFFFF', sw=6), t, (X(.5), Y(.22)))
    return S(sh, o, 'push', 1.05)
@b
def _c2_05(sh):
    hz = Y(.7)
    o = seascape(night=True, hz=hz) + f'<path d="M-200 {hz + 40} Q{X(.2)} {Y(.5)} {X(.42)} {hz + 60} V{H() + 200} H-200 Z" fill="#2F4A30" stroke="{INK}" stroke-width="3"/>'
    o += person(X(.14), Y(.66), .9, expr='worried', arms='chin', back=True, skin='white', suit='brown', hair='side', hair_col='grey') + island(X(.84), hz + 6, .3, True, False)
    o += boxpop(sh, X(.6), Y(.2), '16 MILES', '16', fill=RED) + boxpop(sh, X(.6), Y(.38), '10 DAYS', '10', fill='#5E6B78')
    return S(sh, o + overlay_dark(.1), 'push', 1.05)
@b
def _c2_06(sh):
    t = wt(sh, 'weather')
    o = seascape(storm=True, hz=Y(.7)) + f'<rect x="{X(.05)}" y="{Y(.74)}" width="{X(.45)}" height="30" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>' + steamer(X(.6), Y(.82), .9 if WIDE else .7)
    o += calendar_card(sh, 'DEC 20', .3, X(.2), Y(.2))
    o += G(''.join(f'<path d="M{x} {y} l-20 50" stroke="#CFE0EA" stroke-width="3"/>' for x in range(0, int(W()) + 60, 50) for y in range(0, int(H()), 120)), fade(t - .2, .3))
    o += gbub(sh, X(.72), Y(.2), 'NO.', t0=t, size=60)
    return S(sh, o, cam=shake(t, 6, .4))
@b
def _c2_07(sh):
    o = seascape(storm=False, hz=Y(.66)) + island(X(.7), Y(.7), 1.0 if WIDE else .7, False, False, chapel_=False) + steamer(X(.22), Y(.78), .7 if WIDE else .5)
    o = o.replace('#B9CFDB', '#C4C9CE')
    return S(sh, o + calendar_card(sh, 'DEC 26', wt(sh, 'December'), X(.2) if WIDE else X(.5), Y(.18)) + popin(caps(X(.2) if WIDE else X(.5), Y(.36), 'ABOUT NOON', 34, '#FFFFFF'), wt(sh, 'noon'), (X(.2), Y(.36))), 'push', 1.05)
@b
def _c2_08(sh):
    o = landing_scene() + G(caps(X(.5), Y(.12), 'NO SIGN OF LIFE', 48, '#FFFFFF'), fade(.5, .4))
    return S(sh, o, 'pan')
@b
def _c2_09(sh):
    t = wt(sh, 'rocket')
    o = seascape(hz=Y(.8)) + f'<rect x="-200" y="{Y(.74)}" width="{W() + 400}" height="60" fill="#2B2C30" stroke="{INK}" stroke-width="3"/>'
    o += person(X(.3), Y(.76), P * 1.1, expr='worried', arms='up', **HARVIE) + label(sh, X(.14) if WIDE else X(.3), Y(.14), 'Captain Jim Harvie', (X(.3), Y(.38)), .3)
    rk = f'<path d="M{X(.42)} {Y(.7)} Q{X(.6)} {Y(.0)} {X(.78)} {Y(.16)}" fill="none" stroke="#F7D35C" stroke-width="5" stroke-dasharray="14 10"/>'
    o += G(rk, draw(t, .8)) + G(burst(X(.78), Y(.16), 60, '#F7D35C'), pop(t + .8))
    fx('whoosh', sh, t, .5); fx('boom', sh, t + .8, .3)
    return S(sh, o, 'push', 1.05)
@b
def _c2_10(sh): return S(sh, seascape(hz=Y(.66)) + island(X(.5), Y(.7), 1.3 if WIDE else 1.0, False, False) + G(burst(X(.7), Y(.1), 50, '#F7D35C'), fout(.0, .8)), 'push', 1.04)
@b
def _c2_11(sh):
    st, en, d = span(sh)
    o = landing_scene() + f'<path d="M{X(.22)} {Y(.88)} Q{X(.3)} {Y(.94)} {X(.4)} {Y(.88)} L{X(.38)} {Y(.92)} H{X(.24)} Z" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'
    o += G(person(X(.38), Y(.86), .8, expr='worried', walk=(0, d), **MOORE), [[0, {'tx': 0}], [d, {'tx': 90}, 'l']])
    return S(sh, o, 'push', 1.05)
@b
def _c2_12(sh):
    st, en, d = span(sh)
    o = fill_bg('#C4C9CE') + f'<path d="M-200 {H() + 100} L{X(.6)} {Y(.4)} H{W() + 200} V{H() + 200} Z" fill="{ROCK}" stroke="{INK}" stroke-width="3"/>'
    o += ''.join(f'<path d="M{X(.2) + i * X(.04)} {Y(1.0) - i * Y(.06)} h{X(.06)}" stroke="#E9E1CF" stroke-width="8"/>' for i in range(10))
    o += tower(X(.78), Y(.42), 1.2 if WIDE else 1.0, False) + G(person(X(.3), Y(.98), .9, expr='worried', back=True, walk=(0, d), **MOORE), [[0, {'tx': 0, 'ty': 0}], [d, {'tx': 140, 'ty': -80}, 'l']])
    return S(sh, o, 'push', 1.05)
# ---- CH3
@b
def _c3_01(sh):
    t = wt(sh, 'main')
    o = door_gate() + popin(mark(X(.24), Y(.46), True, 1.6), .3, (X(.24), Y(.46))) + popin(mark(X(.64), Y(.28), True, 1.6), t, (X(.64), Y(.28)))
    o += popin(caps(X(.24), Y(.38), 'CLOSED', 34, INK), .3, (X(.24), Y(.38))) + popin(caps(X(.64), Y(.2), 'CLOSED', 34, INK), t, (X(.64), Y(.2)))
    fx('click', sh, .3, .6); fx('click', sh, t, .6)
    return S(sh, o, 'push', 1.05)
@b
def _c3_02(sh):
    o = lamp_room(True) + G(burst(X(.62), Y(.32), 30, '#FFFFFF', 8), pop(wt(sh, 'clean'))) + G(burst(X(.4), Y(.6), 24, '#FFFFFF', 8), pop(wt(sh, 'clean') + .2))
    o += popin(price_box(X(.5), Y(.9), 'TRIMMED AND READY', fill=GREEN, size=34), wt(sh, 'trimmed'), (X(.5), Y(.9)))
    fx('ding', sh, wt(sh, 'clean'), .4)
    return S(sh, o, 'push', 1.06)
@b
def _c3_03(sh):
    o = kitchen() + stove(X(.66), Y(.84), 1.3 if WIDE else 1.1, fire=False) + popin(caps(X(.66), Y(.26), 'COLD', 54, '#3E6FA8'), wt(sh, 'fire'), (X(.66), Y(.26)))
    o += ''.join(f'<ellipse cx="{X(.18) + k * 70}" cy="{Y(.18)}" rx="26" ry="26" fill="#9AA0A8" stroke="{INK}" stroke-width="3"/>' for k in range(3))
    return S(sh, o, 'push', 1.05)
@b
def _c3_04(sh):
    o = fill_bg('#CFC6B0') + clock(X(.5), Y(.42), 140 if WIDE else 160, 2, 20) + f'<path d="M{X(.5)} {Y(.42) + 150} V{Y(.84)}" stroke="{INK}" stroke-width="4"/><circle cx="{X(.5)}" cy="{Y(.86)}" r="26" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>'
    o += popin(caps(X(.5), Y(.08) if WIDE else Y(.14), 'STOPPED', 50, RED), wt(sh, 'stopped'), (X(.5), Y(.1)))
    return S(sh, o, cam=push(span(sh)[2], 1.15), o=(X(.5), Y(.42)))
@b
def _c3_05(sh): return S(sh, bunk_room(), 'pan')
@b
def _c3_06(sh): return close(sh, dict(MOORE, expr='worried'), kitchen(), side=1)
@b
def _c3_07(sh):
    o = pegs((False, False, True)) + popin(mark(X(.28), Y(.5), False, 1.4), wt(sh, 'gone'), (X(.28), Y(.5))) + popin(mark(X(.5), Y(.5), False, 1.4), wt(sh, 'gone') + .2, (X(.5), Y(.5)))
    return S(sh, o, 'push', 1.05)
@b
def _c3_08(sh):
    return S(sh, pegs((False, False, True), 'McARTHUR'), cam=push(span(sh)[2], 1.3), o=(X(.72), Y(.5)))
@b
def _c3_10(sh):
    st, en, d = span(sh)
    o = fill_bg('#C4C9CE') + f'<path d="M-200 {Y(.6)} Q{X(.5)} {Y(.5)} {W() + 200} {Y(.62)} V{H() + 200} H-200 Z" fill="{TURF}" stroke="{INK}" stroke-width="3"/>'
    o += ''.join(G(person(X(k), Y(.86) - j * 30, .75, expr='worried', arms='chin' if j else 'down', flip=bool(j), walk=(0, d), **SAILOR), [[0, {'tx': 0}], [d, {'tx': 60 if j else -60}, 'l']]) for j, k in enumerate((.2, .5, .78)))
    o += popin(caps(X(.5), Y(.14), 'NO TRACE', 54, '#FFFFFF'), wt(sh, 'No'), (X(.5), Y(.14)))
    return S(sh, o, 'pan')
@b
def _c3_11(sh):
    o = fill_bg('#4A3324') + document(X(.5), Y(.5), 520 if WIDE else 560, 360 if WIDE else 480, 'TELEGRAM', 6, rot=-2)
    fx('paper', sh, .1, .6)
    return S(sh, o, 'push', 1.08)
@b
def _c3_12(sh): return close(sh, dict(HARVIE, expr='sad'), seascape(hz=Y(.7)).replace('#B9CFDB', '#C4C9CE'), side=1)
@b
def _c3_13(sh):
    ln = line(sh)
    o = fill_bg('#4A3324') + document(X(.5), Y(.5), 760 if WIDE else 620, 420 if WIDE else 640, 'TELEGRAM', 0, rot=-1)
    o += text(X(.5), Y(.56), wrap(ln['text'], 30 if WIDE else 20), 46 if WIDE else 40, SCRIPT, INK, kf=typewrite(ln['t0'], ln['t1']))
    return S(sh, o, 'push', 1.05)
@b
def _c3_14(sh):
    o = landing_scene(storm=True) + G(''.join(f'<path d="M{x} {y} l60 -10" stroke="#FFFFFF" stroke-width="3" opacity=".6"/>' for x in range(0, int(W()), 120) for y in range(40, int(Y(.6)), 90)), wiggle(0, span(sh)[2], 6, .5, 'tx'))
    return S(sh, o, 'push', 1.05)
@b
def _c3_15(sh):
    o = seascape(night=True, hz=Y(.8)) + f'<rect x="-200" y="{Y(.78)}" width="{W() + 400}" height="{H()}" fill="#2F4A30"/>' + tower(X(.7), Y(.8), 1.6 if WIDE else 1.3, True, 'l', True)
    o += ''.join(person(X(.22) + i * 70, Y(.86), .6, expr='determined', **k) for i, k in enumerate((MOORE, SAILOR, SAILOR, dict(SAILOR, hat_col='#2B2C30'))))
    return S(sh, o + overlay_dark(.1), 'push', 1.04)
# ---- CH4
@b
def _c4_01(sh):
    o = landing_scene() + person(X(.5), Y(.62), P * .9, expr='determined', **MUIRHEAD) + label(sh, X(.22) if WIDE else X(.5), Y(.14), 'Superintendent Robert Muirhead', (X(.46), Y(.36)), .4)
    return S(sh, o + calendar_card(sh, 'DEC 29', .2, X(.84), Y(.16)), 'push', 1.05)
@b
def _c4_02(sh):
    o = office('#C9B89A') + ''.join(frame_pic(X(.25) + i * X(.25), Y(.32), 170, 200, f'<rect x="-500" y="-500" width="2000" height="2000" fill="#CFC4AE"/>' + person(X(.25) + i * X(.25), Y(.32) + 160, .55, **k)) for i, k in enumerate((DUCAT, MARSHALL, MCARTHUR)))
    o += person(X(.5), H() * 1.25, 2.4, back=True, **MUIRHEAD)
    return S(sh, o, 'push', 1.05)
@b
def _c4_03(sh):
    t = wt(sh, '13')
    o = fill_bg('#4A3324') + logbook(X(.5), Y(.5), 900 if WIDE else 640, 520 if WIDE else 460, 'Dec 11  ~~~~~~\nDec 12  ~~~~~~', 'Dec 13  ~~~~~~\n', size=44)
    o += G(f'<rect x="{X(.5) + 10}" y="{Y(.5) - 70}" width="220" height="40" fill="#6FA8E0" opacity=".5"/>', wipe(t - .2, .5)) + popin(caps(X(.5), Y(.9), 'LAST ENTRY: DEC 13', 40, '#FFFFFF'), t, (X(.5), Y(.9)))
    return S(sh, o, 'push', 1.06)
@b
def _c4_04(sh):
    t = wt(sh, '9')
    o = fill_bg('#4A3324') + slate(X(.5), Y(.48), 760 if WIDE else 600, 440 if WIDE else 560, ('Dec 14  ~~~~~~~~', 'Dec 15  9 a.m.  ~~~~', 'barometer, thermometer, wind'), 40)
    o += popin(price_box(X(.5), Y(.9), '9 A.M., DEC 15', fill=RED, size=40), t, (X(.5), Y(.9)))
    return S(sh, o, 'push', 1.05)
@b
def _c4_05(sh):
    ln = line(sh)
    t0 = ln['words'][4][1]
    o = fill_bg('#4A3324') + slate(X(.5), Y(.5), 860 if WIDE else 640, 440 if WIDE else 640, ('The lamp was cleaned.', 'The fountain full.', 'Blinds on the windows etc.'), 50 if WIDE else 44, kf=typewrite(t0, ln['t1']))
    return S(sh, o, cam=push(span(sh)[2], 1.12))
@b
def _c4_07(sh):
    st, en, d = span(sh)
    o = landing_scene() + G(person(X(.84), Y(.3), .7, expr='determined', walk=(0, d), **MUIRHEAD), [[0, {'tx': 0, 'ty': 0}], [d, {'tx': -X(.16), 'ty': Y(.28)}, 'l']]) + caption(sh, 'The west landing.')
    return S(sh, o, 'push', 1.04)
@b
def _c4_08(sh): return S(sh, landing_scene() + measure(X(.12), Y(.86), Y(.62), '70 FT', wt(sh, '70'), sh, 'r'), 'push', 1.05)
@b
def _c4_09(sh):
    return S(sh, landing_scene(twisted=True), cam=punch(.3, 1.8, .7), o=(X(.48), Y(.56)))
@b
def _c4_10(sh):
    o = landing_scene(twisted=True, stone_moved=True) + boxpop(sh, X(.54), Y(.36), 'OVER A TON', 'ton', fill=RED)
    fx('thud', sh, .2, .8)
    return S(sh, o, cam=punch(.2, 1.5, .7), o=(X(.54), Y(.5)))
@b
def _c4_11(sh):
    t = wt(sh, 'gone')
    o = landing_scene(twisted=True, stone_moved=True, box=False) + measure(X(.62), Y(.86), Y(.26), '110 FT', wt(sh, '110'), sh, 'l')
    o += G(f'<rect x="{X(.72)}" y="{Y(.26) - 20}" width="64" height="44" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-dasharray="8 6"/>', pop(t)) + popin(caps(X(.76), Y(.14), 'GONE', 44, RED), t, (X(.76), Y(.14)))
    return S(sh, o, 'push', 1.06)
@b
def _c4_12(sh): return S(sh, landing_scene(twisted=True, stone_moved=True, box=False, ropes=True), cam=push(span(sh)[2], 1.25), o=(X(.7), Y(.44)))
@b
def _c4_13(sh):
    o = landing_scene(twisted=True, stone_moved=True, box=False, ropes=True, buoy=False)
    o += f'<path d="M{X(.9)} {Y(.2)} V{Y(.26)} M{X(.88)} {Y(.26)} q-6 20 4 30 M{X(.92)} {Y(.26)} q8 18 -2 26" stroke="#C9A26A" stroke-width="5" fill="none"/>' + popin(caps(X(.76), Y(.42), 'LIFE BUOY: TORN AWAY', 30, '#FFFFFF'), wt(sh, 'torn'), (X(.76), Y(.42)))
    return S(sh, o, cam=push(span(sh)[2], 1.3), o=(X(.84), Y(.3)))
@b
def _c4_14(sh):
    st, en, d = span(sh)
    o = landing_scene(storm=True)
    o += G(person(X(.8), Y(.36), .75, expr='determined', walk=(0, d), **DUCAT_OIL) + person(X(.88), Y(.3), .75, expr='worried', walk=(0, d), **MARSH_OIL), [[0, {'tx': 0, 'ty': 0}], [d, {'tx': -X(.12), 'ty': Y(.2)}, 'l']])
    o += calendar_card(sh, 'SAT DEC 15', wt(sh, 'Saturday'), X(.2), Y(.18))
    return S(sh, o, 'push', 1.04)
@b
def _c4_15(sh):
    o = landing_scene(storm=True) + person(X(.46), Y(.62), .8, expr='worried', arms='point_r', **DUCAT_OIL) + person(X(.56), Y(.62), .8, expr='neutral', flip=True, **MARSH_OIL)
    o += gbub(sh, X(.4), Y(.2), 'Secure the gear?', tail=(X(.46), Y(.44)), t0=.2) + gbub(sh, X(.7), Y(.42) if WIDE else Y(.48), 'Check the damage?', tail=(X(.56), Y(.48)), t0=wt(sh, 'see'))
    return S(sh, o, 'push', 1.05)
@b
def _c4_16(sh):
    pic = frame_pic(X(.14), Y(.3), 300, 220, f'<rect x="-500" y="-500" width="2000" height="2000" fill="#7E8A96"/>' + wave_big(X(.14), Y(.3) + 100, .4))
    return close(sh, dict(MUIRHEAD, expr='sad'), office('#C9B89A') + pic, side=1)
@b
def _c4_17(sh):
    ln = line(sh)
    st, en, d = span(sh)
    w = G(wave_big(X(.3), Y(.86), 1.6 if WIDE else 1.2), [[0, {'tx': -400, 'o': 0}], [.3, {'o': 1}], [d * .6, {'tx': 200}, 'o'], [d, {'tx': 600, 'o': 0}]])
    o = landing_scene(storm=True, box=False) + w + say(X(.5), Y(.12), wrap(ln['text'], 40 if WIDE else 18), TS, kf=appear(ln['t0']))
    fx('boom', sh, d * .3, .5); fx('whoosh', sh, .2, .6)
    return S(sh, o, cam=shake(d * .3, 10, .5))
@b
def _c4_18(sh):
    o = door_gate() + G(''.join(f'<path d="M{x} {y} l-16 44" stroke="#7FA9C9" stroke-width="3"/>' for x in range(0, int(W()) + 60, 46) for y in range(0, int(H()), 110)), [[0, {'ty': 0}], [span(sh)[2], {'ty': 60}, 'l']])
    o += person(X(.6), Y(.86), P, expr='worried', arms='hold', **MCA_SHIRT) + popin(caps(X(.3), Y(.14), 'SHIRT SLEEVES', 44, '#FFFFFF'), wt(sh, 'shirt'), (X(.3), Y(.14)))
    return S(sh, o, 'push', 1.05)
@b
def _c4_19(sh):
    o = landing_scene(storm=True, box=False) + G(person(X(.82), Y(.3), .7, expr='shocked', arms='up', walk=(0, 2), **MCA_SHIRT), [[0, {'tx': 0, 'ty': 0}], [1.6, {'tx': -X(.1), 'ty': Y(.14)}, 'l'], [2.2, {'o': 1}], [2.6, {'o': 0}]])
    return S(sh, o, 'push', 1.05)
@b
def _c4_21(sh): return S(sh, seascape(hz=Y(.6)) + island(X(.5), Y(.64), 1.1 if WIDE else .8, False, True, None), 'push', 1.04)
# ---- CH5
@b
def _c5_01(sh):
    o = fill_bg('#5E5A6E') + ''.join(newspaper(X(.3) + i * X(.2), Y(.48) - i * 20, 340, 440, h, '', rot=r, masthead='THE DAILY LEDGER') for i, (h, r) in enumerate((('LIGHTHOUSE\nMYSTERY', -8), ('THREE MEN\nVANISH', 4), ('FLANNAN\nRIDDLE', -3))))
    o += crowd(-40, W() + 40, H() + 30, 1, 1.1, seed=4)
    return S(sh, o, 'push', 1.06)
@b
def _c5_02(sh):
    words = ('serpent', 'seabird', 'spies', 'Pirates')
    labs = ('SEA SERPENT', 'GIANT SEABIRD', 'FOREIGN SPIES', 'PIRATES')
    pics = (lambda x, y: f'<path d="M{x - 90} {y + 40} q30 -80 60 0 q30 80 60 0 q30 -80 60 -20" fill="none" stroke="#3F9A50" stroke-width="22" stroke-linecap="round"/><circle cx="{x + 92}" cy="{y + 18}" r="20" fill="#3F9A50" stroke="{INK}" stroke-width="3"/>',
            lambda x, y: f'<path d="M{x - 100} {y} Q{x - 40} {y - 60} {x} {y} Q{x + 40} {y - 60} {x + 100} {y}" fill="#5E5A6E" stroke="{INK}" stroke-width="4"/><circle cx="{x}" cy="{y + 6}" r="16" fill="#5E5A6E" stroke="{INK}" stroke-width="3"/>',
            lambda x, y: person(x, y + 110, .5, expr='smug', hat='fedora', hat_col='#2B2C30', suit='black', skin='white', hair='none', tie=None),
            lambda x, y: person(x, y + 110, .5, expr='grin', skin='white', suit='maroon', hair='none', hat='top', hat_col='#2B2C30', beard='black', tie=None))
    o = fill_bg('#000')
    for i, (w_, lab, pf) in enumerate(zip(words, labs, pics)):
        if WIDE: x0, y0, pw, ph = i * W() / 4, 0, W() / 4, H()
        else: x0, y0, pw, ph = (i % 2) * W() / 2, (i // 2) * H() / 2, W() / 2, H() / 2
        t = wt(sh, w_)
        inner = pf(x0 + pw / 2, y0 + ph * .45) + caps(x0 + pw / 2, y0 + ph * .82, lab, 26, '#FFFFFF')
        t = 0 if i == 0 else t
        o += G(panel(x0, y0, pw, ph, inner, ['#3F6E8C', '#7E8A96', '#4A4458', '#5A3C2A'][i]), slide(t, 0, 40) if i else fade(0, .2)); fx('whoosh', sh, t, .3)
    return S(sh, o)
@b
def _c5_03(sh):
    o = seascape(night=True, hz=Y(.7)) + island(X(.5), Y(.74), 1.2 if WIDE else .9, True, True, 'l') + G(fill_ghost(X(.3), Y(.6), 1.1, .5), fade(.4, 1.0)) + overlay_dark(.15)
    o += popin(caps(X(.5), Y(.12), 'THE PHANTOM OF THE SEVEN HUNTERS', 34 if WIDE else 26, '#FFFFFF'), wt(sh, 'Phantom'), (X(.5), Y(.12)))
    return S(sh, o, 'push', 1.06)
@b
def _c5_04(sh):
    o = bookshelf(-20, -20, W() + 40, H() + 40, 6) + overlay_dark(.3) + person(X(.36) if WIDE else X(.5), FY + 20, P * 1.1, expr='smug', arms='hold', **GIBSON)
    o += label(sh, X(.7) if WIDE else X(.5), Y(.14), 'Wilfrid Wilson Gibson, poet', (X(.4), Y(.36)), .3) + boxpop(sh, X(.72) if WIDE else X(.5), Y(.38) if WIDE else Y(.86), '1912: "FLANNAN ISLE"', '1912', fill='#5E6B78', size=36)
    return S(sh, o, 'push', 1.05)
@b
def _c5_05(sh):
    t1, t2, t3 = wt(sh, 'door'), wt(sh, 'untouched'), wt(sh, 'overtoppled')
    o = fill_bg('#4A3324') + f'<rect x="{X(.12)}" y="{Y(.1)}" width="{X(.76)}" height="{Y(.8)}" fill="#F4EDD9" stroke="{INK}" stroke-width="{LW2}"/><path d="M{X(.5)} {Y(.1)} V{Y(.9)}" stroke="#C9C0A8" stroke-width="3"/>'
    for i, (t, s_) in enumerate(((t1, 'a door ajar,'), (t2, 'an untouched meal,'), (t3, 'an overtoppled chair.'))):
        o += G(text(X(.5), Y(.3) + i * Y(.18), s_, 54 if WIDE else 44, SCRIPT, INK), fade(t, .2))
    return S(sh, o, 'push', 1.06)
@b
def _c5_07(sh):
    o = info_bg() + person(X(.3) if WIDE else X(.5), FY, P, expr='grin', arms='present', **GADDIS) + label(sh, X(.3) if WIDE else X(.5), Y(.12), 'Vincent Gaddis', (X(.3) if WIDE else X(.5), Y(.32)), .3)
    bk = f'<rect x="{X(.62)}" y="{Y(.22)}" width="260" height="360" fill="#3A2A5E" stroke="{INK}" stroke-width="{LW2}"/>' + caps(X(.62) + 130, Y(.22) + 110, 'INVISIBLE\nHORIZONS', 34, '#F7D35C') + caps(X(.62) + 130, Y(.22) + 300, '1965', 40, '#FFFFFF')
    if not WIDE: bk = bk.replace(f'x="{X(.62)}"', f'x="{X(.2)}"')
    return S(sh, o + popin(bk, wt(sh, '1965'), (X(.72), Y(.4))), 'push', 1.05)
@b
def _c5_08(sh):
    o = fill_bg('#4A3324') + logbook(X(.5), Y(.54), 900 if WIDE else 660, 560, '', '')
    for i, (w_, t_) in enumerate((('Storms', 'Storms!'), ('Prayers', 'Prayers!'), ('crying', 'A man crying!'))):
        o += gbub(sh, X(.24) + i * X(.26) if WIDE else X(.5), Y(.26) + (0 if WIDE else i * Y(.2)), t_, t0=wt(sh, w_))
    o += stamp(X(.5), Y(.88), 'AS PRINTED IN 1965', '#6B4A31', 30, rot=-3)
    return S(sh, o, 'push', 1.05)
@b
def _c5_09(sh):
    ln = line(sh)
    t0 = wt(sh, 'Storm')
    o = fill_bg('#4A3324') + logbook(X(.5), Y(.5), 1000 if WIDE else 680, 460, '', '')
    o += text(X(.5), Y(.5), 'Storm ended, sea calm.\nGod is over all.', 60 if WIDE else 46, SCRIPT, '#2B2C30', kf=typewrite(t0, ln['t1']))
    return S(sh, o, cam=push(span(sh)[2], 1.1))
@b
def _c5_10(sh):
    t = wt(sh, 'fake')
    mx, my, mw, mh = X(.5), Y(.48), 380, 500
    o = fill_bg('#5E5A6E') + (f'<g transform="rotate(-4 {mx} {my})"><rect x="{mx - mw / 2}" y="{my - mh / 2}" width="{mw}" height="{mh}" fill="#F4EFE2" stroke="{INK}" stroke-width="{LW2}"/>'
         f'<rect x="{mx - mw / 2}" y="{my - mh / 2}" width="{mw}" height="{mh * .16}" fill="#B23A3A" stroke="{INK}" stroke-width="{LW2}"/>' + caps(mx, my - mh / 2 + mh * .08, '1929', 40, '#FFFFFF')
         + caps(mx, my - mh * .18, 'TRUE STRANGE\nSTORIES', 40) + g(mx, my + mh * .38, .45, tower(0, 0, 1, False)) + '</g>')
    o += popin(caps(X(.5), Y(.88), 'BY "ERNEST FALLON" ?', 40, '#FFFFFF'), wt(sh, 'Ernest'), (X(.5), Y(.88)))
    return S(sh, o + slam_stamp(sh, X(.5), Y(.5), 'FAKE NAME?', t, size=56), 'push', 1.05)
@b
def _c5_11(sh):
    t = wt(sh, 'fiction')
    o = info_bg() + person(X(.3) if WIDE else X(.5), FY, P, expr='determined', arms='point_r', **DASH) + label(sh, X(.3) if WIDE else X(.5), Y(.12), 'Mike Dash, researcher', (X(.3) if WIDE else X(.5), Y(.32)), .3)
    o += logbook(X(.7) if WIDE else X(.5), Y(.5) if WIDE else Y(.3), 360, 240, '', '')
    return S(sh, o + slam_stamp(sh, X(.7) if WIDE else X(.5), Y(.5) if WIDE else Y(.3), 'FICTION', t, size=64), 'push', 1.05)
# ---- EPILOGUE
@b
def _e01(sh): return S(sh, bookshelf(-20, -20, W() + 40, H() + 40, 11) + overlay_dark(.35) + lantern_glow(X(.5), Y(.6)) + lantern(X(.5), Y(.8), 1.6), 'push', 1.05)
@b
def _e02(sh):
    t = wt(sh, 'disappeared')
    o = fill_bg('#4A3324') + document(X(.5), Y(.5), 860 if WIDE else 640, 520 if WIDE else 700, 'REGISTER OF LIGHTKEEPERS', 0, rot=-1)
    o += text(X(.5), Y(.48), 'Ducat, James\nMarshall, Thomas\n"Disappeared, on or about\n15 December 1900"', 40, SCRIPT, INK)
    o += G(f'<rect x="{X(.5) - 260}" y="{Y(.52)}" width="520" height="90" fill="#6FA8E0" opacity=".4"/>', wipe(t - .2, .6))
    return S(sh, o, 'push', 1.06)
@b
def _e03(sh):
    t1, t2, t3 = wt(sh, 'Ducat'), wt(sh, 'McArthur'), wt(sh, 'Marshall')
    o = seascape(hz=Y(.6)).replace('#B9CFDB', '#C4C9CE') + f'<rect x="-200" y="{Y(.8)}" width="{W() + 400}" height="{H()}" fill="#C9B79A"/>'
    fam1 = person(X(.16), Y(.92), .8, expr='sad', **WIDOW) + ''.join(person(X(.24) + k * 46, Y(.92), .5, expr='sad', **KIDW) for k in range(4))
    fam2 = person(X(.58), Y(.92), .8, expr='sad', **WIDOW) + ''.join(person(X(.66) + k * 46, Y(.92), .5, expr='sad', **KIDW) for k in range(2))
    o += G(fam1, fade(t1, .3)) + G(fam2, fade(t2, .3)) + popin(caps(X(.86), Y(.5), 'MARSHALL:\nUNMARRIED', 30, INK), t3, (X(.86), Y(.5)))
    o += popin(caps(X(.26), Y(.5), 'WIFE + 4 CHILDREN', 28, INK), t1 + .3, (X(.26), Y(.5))) + popin(caps(X(.62), Y(.5), 'WIFE + 2 CHILDREN', 28, INK), t2 + .3, (X(.62), Y(.5)))
    if not WIDE: o = o.replace('', '')
    return S(sh, o, 'pan')
@b
def _e04(sh):
    o = fill_bg('#4A3324') + document(X(.5), Y(.5), 480 if WIDE else 560, 560 if WIDE else 660, 'PENSIONS AND GRATUITIES', 8, rot=2)
    return S(sh, o + slam_stamp(sh, X(.5), Y(.62), '1901', wt(sh, '1901'), col='#3E6FA8', size=70), 'push', 1.05)
@b
def _e05(sh): return S(sh, office('#9AA6B2') + desk(X(.5), Y(.7), 640, 200) + document(X(.5), Y(.6), 300, 120, '', 3, rot=-4) + calendar_card(sh, '2014', wt(sh, '2014'), X(.84), Y(.16)), 'push', 1.05)
@b
def _e06(sh):
    ln = line(sh)
    o = fill_bg('#4A3324') + document(X(.5), Y(.5), 860 if WIDE else 640, 480 if WIDE else 700, 'NORTHERN LIGHTHOUSE BOARD', 0, rot=-1)
    o += text(X(.5), Y(.55), wrap('"' + ln['text'] + '"', 34 if WIDE else 20), 42 if WIDE else 40, SCRIPT, INK, kf=typewrite(ln['t0'], ln['t1']))
    return S(sh, o, 'push', 1.06)
@b
def _e07(sh):
    o = lamp_room(True) + f'<rect x="{X(.12)}" y="{Y(.56)}" width="160" height="200" rx="10" fill="#8C9199" stroke="{INK}" stroke-width="3"/>' + ''.join(f'<circle cx="{X(.12) + 40 + k * 40}" cy="{Y(.62)}" r="8" fill="{["#7CF08A", "#F7D35C", "#47E2F0"][k]}"/>' for k in range(3))
    return S(sh, o + calendar_card(sh, 'SEPT 28, 1971', wt(sh, 'September'), X(.78) if WIDE else X(.5), Y(.14)) + popin(caps(X(.5), Y(.94), 'AUTOMATIC', 40, '#FFFFFF'), wt(sh, 'automatic'), (X(.5), Y(.94))), 'push', 1.05)
@b
def _e08(sh):
    o = seascape(hz=Y(.62)).replace('#B9CFDB', '#E9A47E') + island(X(.5), Y(.66), 1.25 if WIDE else 1.0, False, True, 'r') + overlay_dark(.12)
    return S(sh, o, 'pull')
@b
def _e09(sh): return S(sh, isle_scene(night=True, beam='l') + G(fill_ghost(X(.2), Y(.56), .9, .4), fade(.3, 1.2)), 'push', 1.06)
@b
def _e10(sh):
    st, en, d = span(sh)
    bits = [door_gate(), fill_bg('#CFC6B0') + clock(X(.5), Y(.45), 150, 2, 20), pegs((False, False, True)),
            fill_bg('#4A3324') + slate(X(.5), Y(.5), 760 if WIDE else 600, 440, ('The lamp was cleaned.', 'The fountain full.'), 44), landing_scene(twisted=True, box=False)]
    lay = ''
    for i, b_ in enumerate(bits):
        t0, t1 = i * d / len(bits), (i + 1) * d / len(bits)
        lay += G(b_ + f'<rect x="-200" y="-200" width="{W() + 400}" height="{H() + 400}" fill="#C9B26A" opacity=".18"/>', [[t0 - .001, {'o': 0}], [t0, {'o': 1}, 'h'], [t1 - .001, {'o': 1}], [t1, {'o': 0}, 'h']] if i else [[0, {'o': 1}], [t1 - .001, {'o': 1}], [t1, {'o': 0}, 'h']])
        fx('whoosh', sh, t0, .3)
    return S(sh, lay, 'push', 1.05)
@b
def _e11(sh):
    st, en, d = span(sh)
    o = seascape(hz=Y(.8)) + f'<rect x="-200" y="{Y(.78)}" width="{W() + 400}" height="{H()}" fill="{TURF}"/>' + tower(X(.72), Y(.8), 1.6 if WIDE else 1.3, True, None) + quarters(X(.4), Y(.8), 1.4)
    o += G(''.join(person(X(.3) + i * 90, Y(.9), .7, expr='happy', **k) for i, k in enumerate((DUCAT, MARSHALL, MCARTHUR))), [[0, {'o': 1}], [d * .6, {'o': 1}], [d * .9, {'o': 0}]])
    return S(sh, o, 'push', 1.05)
@b
def _e13(sh):
    ln = line(sh)
    o = host_wall() + host(X(.38), H() * 1.3, 3.0, expr='grin', arms='point_r', talk=(ln['t0'], ln['t1']))
    thumb = portrait(X(.62), Y(.2), 360, 230, f'<rect x="{X(.62)}" y="{Y(.2)}" width="360" height="230" fill="#8FAE9C"/>' + g(X(.62) + 180, Y(.2) + 215, .55, bhouse(0, 0, 1)))
    o += popin(thumb + caps(X(.62) + 180, Y(.2) + 260, 'LIZZIE BORDEN', 26, '#FFFFFF'), wt(sh, 'Lizzie'), (X(.75), Y(.35)))
    o += popin(sign(X(.62) + 180, Y(.12), 'SUBSCRIBE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'subscribe'), (X(.75), Y(.12)))
    return S(sh, o)
@b
def _end(sh): return scene(sh['start'], sh['end'], end_card(), xin=.4)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
