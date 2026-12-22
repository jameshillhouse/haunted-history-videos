"""Short: The Whaley House (9:16). Legend framed as legend. No hanging shown (an empty patch of ground and a date only);
Violet Whaley's death and the child-ghost story are left out. Real people are generic cast with labels; no TV show logos."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost')); sys.path.insert(0, os.path.join(_D, '..', 'lizzie-borden'))
from lizzie_shots import *
B.clear()

WHALEY = dict(skin='peach', suit='black', hair='side', hair_col='dark', beard='dark', tie='#2B2C30', hat='top', hat_col='#2B2C30')   # top hat + beard
JIM = dict(skin='white', suit=('#8A6A4A', '#6E5238'), hair='curly', hair_col='brown', tie=None, lapels=False, hat='fedora', hat_col='#6B4A2E')
ANNA = dict(skin='white', suit='maroon', hair='bun', hair_col='dark', tie=None, lapels=False, extras=hicollar())
REGIS = dict(skin='white', suit='navy', hair='swoop', hair_col='dark', tie='#C0392F', shirt='#DDE8F4')
LADY = dict(skin=GHOST_SKIN, suit=GHOST_SUIT, hair='bun', hair_col='#E4ECF0', tie=None, lapels=False)
BRICK, BRICK_D = '#B5654A', '#97503A'


def whaley_house(x, y, s=1, night=False):
    win = '#F2D98B' if night else '#7E95A6'
    o = [f'<rect x="-220" y="-320" width="440" height="320" fill="{BRICK}" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<rect x="120" y="-320" width="100" height="320" fill="{BRICK_D}"/>',
         f'<path d="M-240 -320 L0 -400 L240 -320 Z" fill="#5A4A44" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>',
         f'<rect x="-240" y="-170" width="480" height="14" fill="#F2EEE4" stroke="{INK}" stroke-width="3"/>']
    for yy in range(-306, -10, 18): o.append(f'<path d="M-220 {yy} H220" stroke="{BRICK_D}" stroke-width="1.4" opacity=".6"/>')
    for wx in (-180, -80, 40, 140):
        for wy in (-290, -130):
            if wy == -130 and wx == 40: continue
            o.append(f'<rect x="{wx}" y="{wy}" width="44" height="80" fill="{win}" stroke="#F2EEE4" stroke-width="6"/><rect x="{wx - 3}" y="{wy - 3}" width="50" height="86" fill="none" stroke="{INK}" stroke-width="2.4"/>'
                     f'<rect x="{wx - 18}" y="{wy}" width="12" height="80" fill="#3E5A48" stroke="{INK}" stroke-width="2"/><rect x="{wx + 50}" y="{wy}" width="12" height="80" fill="#3E5A48" stroke="{INK}" stroke-width="2"/>')
    o.append(door(36, -130, 56, 130, '#3E2A1D'))
    return g(x, y, s, ''.join(o))


def oldtown(night=False, hz=None):
    hz = hz or Y(.72)
    o = fill_bg('#1E2A44' if night else '#F2D3A0') + (stars() + moon(X(.8), Y(.1)) if night else '')
    o += f'<path d="M-200 {hz - 80} Q{X(.3)} {hz - 160} {X(.6)} {hz - 90} T{W() + 200} {hz - 100} V{hz} H-200 Z" fill="{"#2A3550" if night else "#C9A77A"}"/>'
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#3A3A3A" if night else "#D9BE8E"}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    return o


def adobe(x, y, w=220, h=140, col='#E8D2AE'):
    return (f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="{LW2}"/>'
            f'<rect x="{x - w / 2 - 10}" y="{y - h - 14}" width="{w + 20}" height="16" fill="#9C5A3C" stroke="{INK}" stroke-width="3"/>'
            + door(x - 25, y - 90, 50, 90, '#6B4A31') + ''.join(f'<rect x="{x + dx}" y="{y - h + 30}" width="10" height="10" fill="#6B4A31"/>' for dx in (-w / 2 + 10, w / 2 - 20)))


def rowboat(x, y, s=1):
    return g(x, y, s, f'<path d="M-120 -40 H120 L90 10 H-90 Z" fill="#8A6240" stroke="{INK}" stroke-width="{LW2}"/><path d="M-110 -28 H110" stroke="#5E3C29" stroke-width="4"/>'
                      f'<path d="M-60 -40 L-140 -110" stroke="#6B4A2E" stroke-width="8" stroke-linecap="round"/>')


def footprint_row(sh, y, t0):
    o = ''
    for i in range(6):
        x = X(.16) + i * X(.13); t = t0 + i * .28
        o += G(f'<ellipse cx="{x}" cy="{y + (12 if i % 2 else -12)}" rx="14" ry="24" fill="#2A2320" opacity=".75"/>', pop(t, .2), (x, y)); cue('thud', sh['start'] + t, .35)
    return o


def certificate(x, y, s=1):
    return g(x, y, s, f'<rect x="-230" y="-160" width="460" height="320" fill="#FBF4DC" stroke="{INK}" stroke-width="{LW2}"/><rect x="-212" y="-142" width="424" height="284" fill="none" stroke="{GOLD}" stroke-width="5"/>'
                      + caps(0, -96, 'OFFICIALLY', 34) + caps(0, -52, 'HAUNTED', 54, RED)
                      + f'<circle cx="140" cy="80" r="40" fill="{GOLD}" stroke="{INK}" stroke-width="3"/><path d="M120 116 l-10 40 l24 -14 l12 20 l6 -40" fill="{RED}" stroke="{INK}" stroke-width="2"/>'
                      + '<path d="M-170 60 c20 -20 40 10 60 -6 s30 14 50 -4" stroke="#333" stroke-width="3" fill="none"/>')


@b
def _w01(sh):
    o = oldtown(True) + whaley_house(X(.5), Y(.72), .8, night=True) + footprint_row(sh, Y(.2), wt(sh, 'footsteps'))
    o += boxpop(sh, X(.5), Y(.32), 'HANGED HERE, 1852', 'hanged', fill=RED, size=36)
    return S(sh, o, 'push', 1.06)
@b
def _w02(sh):
    o = oldtown() + adobe(X(.2), Y(.72)) + adobe(X(.75), Y(.72), 260, 160, '#F0DDBC') + cloud(X(.3), Y(.1), .8)
    o += popin(calendar(X(.5), Y(.18), '1852', w=220), wt(sh, '1852'), (X(.5), Y(.18)))
    return t_place(sh, o, 'Old Town San Diego.')
@b
def _w03(sh):
    t2 = wt(sh, 'hanged')
    o = oldtown() + rowboat(X(.66), FY + 40, 1.0) + G(person(X(.32), FY + 40, P, expr='smug', look=4, **JIM), [[0, {'o': 1}], [t2, {'o': 1}], [t2 + .3, {'o': 0}]])
    o += label(sh, X(.36), Y(.24), 'Yankee Jim Robinson', (X(.32), Y(.38)), wt(sh, 'Yankee'))
    o += boxpop(sh, X(.5), Y(.12), 'STOLE A BOAT', 'stealing', size=42)
    o += G(f'<path d="M{X(.5) - 40} {FY - 10} l80 40 M{X(.5) + 40} {FY - 10} l-80 40" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>', pop(t2 + .3), (X(.5), FY))
    return S(sh, o, 'push')
@b
def _w04(sh):
    o = stage(X(.5), Y(.62)) + G(person(X(.5), Y(.62), 1.8, expr='neutral', arms='hold', **WHALEY), fade(0, .35))
    o += label(sh, X(.5), Y(.13), 'Thomas Whaley', (X(.42), Y(.24)), wt(sh, 'Thomas'))
    o += boxpop(sh, X(.24), Y(.4), '1855', 'Three', size=44)
    o += gbub(sh, X(.72), Y(.36), 'some say:\nhe was there', tail=(X(.58), Y(.42)), t0=wt(sh, 'Some'), size=36)
    return S(sh, o, 'push', 1.05)
@b
def _w05(sh):
    o = oldtown() + G(whaley_house(X(.5), Y(.72), .8), [[0, {'sy': 0}], [.1, {'sy': 0}], [1.2, {'sy': 1}, 'b']], (X(.5), Y(.72)))
    o += person(X(.14), FY + 40, P * .7, expr='happy', arms='hold', **WHALEY)
    o += boxpop(sh, X(.5), Y(.12), '2 STORIES, BRICK', 'two', fill=BRICK_D, size=40)
    return S(sh, o, 'push')
@b
def _w06(sh):
    o = wall_paper('#E9D7A8', '#C9A96E') + f'<rect x="-200" y="{Y(.3)}" width="{W() + 400}" height="16" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>'
    o += footprint_row(sh, Y(.22), wt(sh, 'heavy'))
    o += person(X(.3), FY + 40, P, expr='shocked', look=0, **WHALEY) + person(X(.66), FY + 40, P * .95, expr='worried', **ANNA)
    o += gbub(sh, X(.5), Y(.4), "basically:\nThat's Yankee Jim.", tail=(X(.34), Y(.5)), t0=wt(sh, 'Whaley'), size=40)
    return S(sh, o, 'push')
@b
def _w07(sh):
    o = fill_bg('#000')
    rows = (('STORE', 'store', '#C9A77A'), ('THEATER', 'theater', '#7C3A3A'), ('COURTHOUSE\n1869-1871', '1869', '#5E6B78'))
    for i, (t, w, col) in enumerate(rows):
        y0 = Y(.1) + i * Y(.22); tt = wt(sh, w)
        inner = fill_bg(col) + caps(X(.5), y0 + Y(.1), t, 48 if '\n' not in t else 40, '#FFFFFF')
        o += G(panel(X(.08), y0, X(.84), Y(.2), inner, col), [[0, {'o': 0, 'tx': 60}], [tt - .05, {'o': 0, 'tx': 60}], [tt + .25, {'o': 1, 'tx': 0}, 'o']]); cue('whoosh', sh['start'] + tt, .35)
    return S(sh, o, 'none')
@b
def _w08(sh):
    o = oldtown() + whaley_house(X(.62), Y(.72), .62)
    pump = f'<rect x="-40" y="-180" width="80" height="180" rx="8" fill="{RED}" stroke="{INK}" stroke-width="3"/><rect x="-26" y="-160" width="52" height="40" fill="#F4F1EA" stroke="{INK}" stroke-width="2"/><path d="M40 -120 q30 0 30 40 v40" stroke="{INK}" stroke-width="6" fill="none"/>'
    o += popin(g(X(.18), FY + 30, 1.1, pump), wt(sh, 'gas'), (X(.18), FY))
    o += boxpop(sh, X(.5), Y(.12), '1956', '1956', size=44) + boxpop(sh, X(.5), Y(.24), 'GAS STATION?', 'gas', fill=RED, size=40)
    return S(sh, o, 'push')
@b
def _w09(sh):
    o = oldtown() + whaley_house(X(.5), Y(.6), .55)
    for i, x in enumerate((.16, .38, .62, .84)):
        o += person(X(x), FY + 90, P * .75, expr='determined', arms='up' if i % 2 else 'hold', skin='white', suit=['maroon', 'navy', 'olive', 'teal'][i], hair=['bun', 'side', 'curly', 'swoop'][i], hair_col=['brown', 'black', 'auburn', 'grey'][i], tie=None, lapels=False)
    o += popin(sign(X(.5), Y(.12), 'MUSEUM, 1960', size=44, fill=GREEN, col='#FFFFFF'), wt(sh, '1960'), (X(.5), Y(.12))); fx('ding', sh, wt(sh, '1960'))
    return S(sh, o, 'pan')
@b
def _w10(sh):
    o = wall_paper('#3D4A63', '#2E3A52') + person(X(.34), FY + 40, P * 1.05, expr='shocked', look=6, **REGIS)
    o += G(person(X(.74), FY + 30, P, expr='neutral', flip=True, **LADY), [[0, {'o': 0}], [wt(sh, 'ghostly'), {'o': 0}], [wt(sh, 'ghostly') + .5, {'o': .55}]])
    o += label(sh, X(.36), Y(.2), 'Regis Philbin, TV host', (X(.34), Y(.36)), wt(sh, 'Regis'))
    o += boxpop(sh, X(.5), Y(.1), '1964', '1964', size=40)
    return S(sh, o, 'push')
@b
def _w11(sh):
    o = oldtown(True) + whaley_house(X(.5), Y(.72), .8, night=True) + popin(certificate(X(.5), Y(.44), 1.2), wt(sh, 'officially'), (X(.5), Y(.44)))
    o += boxpop(sh, X(.5), Y(.12), "AMERICA'S MOST HAUNTED?", 'America', fill='#6B4A7A', size=34)
    return S(sh, o, 'push', 1.05)
@b
def _w12(sh):
    o = fill_bg('#4A3324') + certificate(X(.5), Y(.44), 1.2)
    return S(sh, o + slam_stamp(sh, X(.5), Y(.46), 'URBAN LEGEND', wt(sh, 'urban'), size=58), 'push', 1.05)
@b
def _w14(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='shrug', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
