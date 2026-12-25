"""Short: The Okiku doll (9:16), Mannenji temple, Iwamizawa, Hokkaido. Legend framing throughout. The doll is a simple cartoon toy in a
red kimono (no photo likeness). Kikuko is never shown ill or dying: the doll on a shelf with a flower and candle stands in for her.
Eikichi and the monk are generic cast. The monk's line is an invented comic beat."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
for p in ('greenbrier-ghost', 'lizzie-borden'): sys.path.insert(0, os.path.join(_D, '..', p))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib'))
from lizzie_shots import *
B.clear()

EIKICHI = dict(skin='tan', suit=('#3E4A5E', '#2F3A4C'), hair='side', hair_col='black', tie=None, lapels=False, hat='cap', hat_col='#2B2C30')
SISTER = dict(skin='tan', suit=('#D97A8A', '#B9606F'), hair='bun', hair_col='black', tie=None, lapels=False)
def kesa(): return '<path d="M-30 -150 L34 -60 L20 -56 L-40 -140 Z" fill="#B8862E" stroke="#161616" stroke-width="2.4"/>'
MONK = dict(skin='tan', suit=('#2B2C30', '#1D1E21'), hair='none', tie=None, lapels=False, extras=kesa())
VISITOR = dict(skin='peach', suit='orange', hair='long', hair_col='brown', tie=None, lapels=False)
HAIR_C = '#16161A'
KIMONO = ('#B8323A', '#962830')


def okiku(x, y, s=1, hair=0, look=0, grow=None):
    """The doll: white porcelain face, black bob with straight bangs, red kimono with a gold obi. (x, y) = feet.
    hair = extra length (px, local) of the side locks below the bob. grow=(t0, t1, max) adds segments that appear over time."""
    k, ks = KIMONO
    o = [f'<ellipse cx="0" cy="2" rx="40" ry="7" fill="#000" opacity=".16"/>',
         f'<path d="M-30 -112 L-46 0 H46 L30 -112 Z" fill="{k}" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"/>',
         f'<path d="M10 -112 L30 -112 L46 0 H22 Z" fill="{ks}"/>',
         f'<path d="M-30 -112 L-46 0 H46 L30 -112 Z" fill="none" stroke="{INK}" stroke-width="3.4" stroke-linejoin="round"/>',
         ''.join(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#F2D35C" stroke="{INK}" stroke-width="1.2"/>' for cx, cy in ((-22, -30), (16, -18), (-6, -10), (26, -44), (-30, -60))),
         f'<rect x="-36" y="-80" width="72" height="16" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/>',
         f'<path d="M-14 -112 L0 -88 L14 -112" fill="#F4F1EA" stroke="{INK}" stroke-width="2.4"/>',
         f'<path d="M-30 -104 L-52 -64 M30 -104 L52 -64" stroke="{k}" stroke-width="20" stroke-linecap="round"/>',
         f'<circle cx="0" cy="-146" r="32" fill="#F6EEE4" stroke="{INK}" stroke-width="3.4"/>',
         f'<path d="M-36 -122 C-40 -170 -26 -186 0 -186 C26 -186 40 -170 36 -122 L26 -122 L24 -152 H-24 L-26 -122 Z" fill="{HAIR_C}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>',
         f'<circle cx="{-10 + look}" cy="-138" r="4" fill="{INK}"/><circle cx="{10 + look}" cy="-138" r="4" fill="{INK}"/>',
         f'<path d="M{-4 + look * .5} -126 Q{look * .5} -122 {4 + look * .5} -126" stroke="#C0392F" stroke-width="3" fill="none"/>',
         f'<ellipse cx="-18" cy="-130" rx="5" ry="3" fill="#F2A6A6" opacity=".7"/><ellipse cx="18" cy="-130" rx="5" ry="3" fill="#F2A6A6" opacity=".7"/>']
    if hair:
        o.append(f'<path d="M-36 -124 H-24 V{-124 + hair} Q-30 {-118 + hair} -36 {-124 + hair} Z M24 -124 H36 V{-124 + hair} Q30 {-118 + hair} 24 {-124 + hair} Z" fill="{HAIR_C}" stroke="{INK}" stroke-width="2"/>')
    if grow:
        t0, t1, mx = grow
        n = max(1, int(mx / 14))
        for i in range(n):
            yy = -124 + hair + i * 14
            seg = f'<rect x="-36" y="{yy}" width="12" height="15" fill="{HAIR_C}"/><rect x="24" y="{yy}" width="12" height="15" fill="{HAIR_C}"/>'
            o.append(G(seg, fade(t0 + (t1 - t0) * i / n, .12)))
    return g(x, y, s, ''.join(o))


def shelf_room(night=False):
    hz = Y(.72)
    o = [wall_paper('#D9C9A6' if not night else '#4A4458', '#BFAE88' if not night else '#3A3448'),
         f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<rect x="{X(.12)}" y="{Y(.56)}" width="{X(.76)}" height="26" fill="{WOOD_D}" stroke="{INK}" stroke-width="{LW2}"/>']
    if night: o.append(overlay_dark(.2))
    return ''.join(o)


def flower(x, y, s=1):
    return g(x, y, s, f'<rect x="-14" y="-40" width="28" height="40" rx="6" fill="#5C78A8" stroke="{INK}" stroke-width="2.4"/>'
                      f'<path d="M0 -40 Q-6 -80 -2 -110" stroke="#3F8A4A" stroke-width="4" fill="none"/>'
                      + ''.join(f'<circle cx="{-2 + 12 * math.cos(a)}" cy="{-116 + 12 * math.sin(a)}" r="8" fill="#F2D35C" stroke="{INK}" stroke-width="1.6"/>' for a in [i * 1.047 for i in range(6)])
                      + f'<circle cx="-2" cy="-116" r="7" fill="#D9772E" stroke="{INK}" stroke-width="1.6"/>')


def sapporo(signed=True):
    o = sky('#BFD3DE') + buildings(Y(.74), seed=31, palette=('#C9B79A', '#A9AFA8', '#D8CDB8', '#9C8A7A'), hmin=.3, hmax=.55)
    for i, xx in enumerate((.1, .34, .58, .82)):
        o += f'<path d="M{X(xx) - 50} {Y(.42)} H{X(xx) + 50}" stroke="#4E3121" stroke-width="4"/>' + f'<ellipse cx="{X(xx)}" cy="{Y(.42) + 34}" rx="20" ry="28" fill="#C0392F" stroke="{INK}" stroke-width="2.4"/>'
    o += f'<rect x="-200" y="{Y(.74)}" width="{W() + 400}" height="{H()}" fill="#B9AE9B"/><path d="M-200 {Y(.74)} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
    if signed: o += sign(X(.5), Y(.2), 'SHOPPING STREET', size=34, fill='#F2EBD0')
    return o


def temple(x, y, s=1, glow=False):
    win = '#F2D98B' if glow else '#5A4636'
    o = (f'<rect x="-230" y="-40" width="460" height="40" fill="#8E8A84" stroke="{INK}" stroke-width="{LW2}"/>'
         f'<rect x="-190" y="-230" width="380" height="190" fill="#7A3A2A" stroke="{INK}" stroke-width="{LW2}"/>'
         + ''.join(f'<rect x="{px - 10}" y="-230" width="20" height="190" fill="#5A2A1E" stroke="{INK}" stroke-width="2.4"/>' for px in (-170, -60, 60, 170))
         + f'<rect x="-50" y="-170" width="100" height="130" fill="{win}" stroke="{INK}" stroke-width="3"/>'
         f'<path d="M-280 -230 Q-200 -250 -150 -300 L-110 -360 H110 L150 -300 Q200 -250 280 -230 Q240 -244 210 -242 H-210 Q-240 -244 -280 -230 Z" fill="#3A3D44" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>'
         f'<path d="M-110 -360 Q0 -380 110 -360" fill="none" stroke="{INK}" stroke-width="4"/>'
         f'<path d="M-260 -236 Q-200 -250 -150 -300 L-110 -360 H110 L150 -300 Q200 -250 260 -236" fill="none" stroke="#F4F7F9" stroke-width="7" opacity=".9"/>')
    return g(x, y, s, o)


def snow_scene(night=False):
    o = fill_bg(NIGHT_SKY if night else '#C9D3DA')
    if night: o += stars(40)
    o += ''.join(f'<circle cx="{(i * 97) % W()}" cy="{(i * 173) % (H() * .7)}" r="{3 + i % 3}" fill="#FFFFFF" opacity=".8"/>' for i in range(40))
    o += f'<rect x="-200" y="{Y(.7)}" width="{W() + 400}" height="{H()}" fill="#F4F7F9"/><path d="M-200 {Y(.7)} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
    return o


def scissors(x, y, s=1, rot=0, kf=None):
    o = (f'<path d="M0 0 L90 -14 M0 0 L90 14" stroke="#D8DDE2" stroke-width="9" stroke-linecap="round"/>'
         f'<path d="M0 0 L90 -14 M0 0 L90 14" stroke="{INK}" stroke-width="2" opacity=".5"/>'
         f'<circle cx="-18" cy="-14" r="14" fill="none" stroke="{RED}" stroke-width="7"/><circle cx="-18" cy="14" r="14" fill="none" stroke="{RED}" stroke-width="7"/>')
    inner = g(x, y, s, o, rot=rot)
    return G(inner, kf, (x, y)) if kf else inner


def case(x, y, s=1):
    return (f'<rect x="{x - 130 * s}" y="{y - 330 * s}" width="{260 * s}" height="{330 * s}" fill="#CFE6EE" opacity=".3" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="{x - 150 * s}" y="{y}" width="{300 * s}" height="{60 * s}" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x - 100 * s} {y - 300 * s} L{x - 40 * s} {y - 40 * s} M{x - 50 * s} {y - 310 * s} L{x + 10 * s} {y - 80 * s}" stroke="#FFFFFF" stroke-width="8" opacity=".4"/>')


def shrine_bg():
    hz = Y(.72)
    return (fill_bg('#5A2A1E') + ''.join(f'<rect x="{x}" y="-200" width="26" height="{hz + 200}" fill="#4A2218" stroke="{INK}" stroke-width="2"/>' for x in range(-20, int(W()) + 60, 150))
            + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#C9B38A"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
            + candle(X(.14), hz - 4, 1.4) + candle(X(.86), hz - 4, 1.4))


# ================================================================= shots
@b
def _k01(sh):
    t2 = wt(sh, 'Today')
    o = shrine_bg() + case(X(.5), Y(.66), 1.3) + okiku(X(.5), Y(.66), 1.8, 0, grow=(t2, t2 + 2.2, 150))
    o += boxpop(sh, X(.5), Y(.15), 'SHORT BOB', 'short', fill='#5E6B78', size=44)
    o += popin(sign(X(.5), Y(.27), 'PAST HER WAIST?', size=40, fill=RED, col='#FFFFFF'), wt(sh, 'waist'), (X(.5), Y(.27)))
    return S(sh, o, cam=push(span(sh)[2], 1.1), o=(X(.5), Y(.48)))
@b
def _k02(sh): return t_place(sh, sapporo(), 'Sapporo, about 1918.')
@b
def _k03(sh):
    t = wt(sh, 'Kikuko')
    o = sapporo() + person(X(.34), FY + 40, P * 1.05, expr='happy', look=5, arms='hold', **EIKICHI)
    o += okiku(X(.34) + 4, FY + 40 - 82 * P * 1.05, .62)
    o += G(person(X(.76), FY + 40, P * .7, expr='grin', look=-5, arms='up', **SISTER), fade(t - .1, .3))
    o += label(sh, X(.3), Y(.33), 'Eikichi Suzuki', (X(.34), FY + 40 - 300 * P * 1.05), wt(sh, 'Eikichi'))
    o += G(label(sh, X(.72), Y(.42), 'Kikuko', (X(.76), FY + 40 - 270 * P * .7), t), appear(t))
    return S(sh, o, 'push')
@b
def _k04(sh):
    o = shelf_room(True) + okiku(X(.4), Y(.56), 1.5, 0) + flower(X(.64), Y(.56), 1.2) + candle(X(.78), Y(.56), 1.1)
    return S(sh, o, 'push', 1.06)
@b
def _k05(sh):
    t = wt(sh, 'Okiku')
    o = shelf_room(False) + okiku(X(.5), Y(.56), 1.6, 0) + flower(X(.78), Y(.56), 1.0)
    o += popin(sign(X(.5), Y(.18), 'OKIKU', size=60, fill='#F2EBD0'), t, (X(.5), Y(.18)))
    return S(sh, o, 'push')
@b
def _k06(sh):
    t = wt(sh, 'grow')
    o = shelf_room(True) + okiku(X(.5), Y(.66), 2.6, 0, look=3, grow=(t, span(sh)[2] - .2, 90))
    o += G(caps(X(.5), Y(.14), 'creep...', 56, '#DDEBF4'), pop(t), (X(.5), Y(.14)))
    return S(sh, o, cam=push(span(sh)[2], 1.12), o=(X(.5), Y(.4)))
@b
def _k07(sh):
    t = wt(sh, 'Mannenji')
    o = snow_scene() + temple(X(.5), Y(.7), 1.15, glow=True)
    o += boxpop(sh, X(.5), Y(.14), '1938', '1938', fill='#5E6B78', size=56)
    o += popin(sign(X(.5), Y(.24), 'MANNENJI TEMPLE', size=36, fill='#F2EBD0'), t, (X(.5), Y(.24)))
    return S(sh, o, 'pull')
@b
def _k08(sh):
    o = info_bg() + okiku(X(.5), Y(.66), 2.6, 0)
    o += f'<path d="M{X(.18)} {Y(.66) - 122 * 2.6} H{X(.82)}" stroke="{RED}" stroke-width="5" stroke-dasharray="14 10"/>'
    o += boxpop(sh, X(.5), Y(.14), 'BELOW THE EARS', 'ears', fill='#5E6B78', size=44)
    return S(sh, o, 'push', 1.05)
@b
def _k09(sh):
    t = wt(sh, 'waist')
    o = info_bg() + okiku(X(.5), Y(.66), 2.6, 60, grow=(.1, t, 30))
    o += f'<path d="M{X(.18)} {Y(.66) - 74 * 2.6} H{X(.82)}" stroke="{GREEN}" stroke-width="5" stroke-dasharray="14 10"/>'
    o += boxpop(sh, X(.5), Y(.14), 'PAST THE WAIST', tt=t, fill=GREEN, size=44)
    o += G(caps(X(.5), Y(.24), 'visitors say', 34, INK), pop(.2), (X(.5), Y(.24)))
    return S(sh, o, 'push', 1.05)
@b
def _k10(sh):
    t = wt(sh, 'trim')
    o = shrine_bg() + okiku(X(.66), Y(.66), 1.7, 70) + person(X(.27), FY + 40, P, expr='determined', look=6, arms='present', **MONK)
    o += scissors(X(.48), Y(.48), 1.0, -15, kf=pop(t))
    o += G(caps(X(.58), Y(.36), 'snip', 50, '#F2D35C', rot=-8), pop(t + .3, .2), (X(.58), Y(.36))); fx('click', sh, t + .3, .8)
    o += G(caps(X(.5), Y(.16), 'it grows back', 46, '#F2EBD0'), pop(wt(sh, 'grows')), (X(.5), Y(.16)))
    return S(sh, o, 'push')
@b
def _k11(sh): return close(sh, dict(MONK, expr='worried'), shrine_bg())
@b
def _k12(sh):
    t1, t2 = wt(sh, 'folded'), wt(sh, 'glued')
    cx, cy = X(.5), Y(.42)
    strands = ''.join(f'<path d="M{cx - 120 + i * 30} {cy} V{cy + 200} M{cx - 120 + i * 30} {cy} V{cy - 140}" stroke="{HAIR_C}" stroke-width="10" stroke-linecap="round"/>' for i in range(9))
    o = info_bg() + G(strands, fade(.1, .3))
    o += G(f'<rect x="{cx - 150}" y="{cy - 16}" width="300" height="32" rx="10" fill="#F2D35C" stroke="{INK}" stroke-width="3"/>', pop(t2), (cx, cy))
    o += G(caps(cx, cy + 4, 'GLUE', 30, INK), pop(t2 + .1), (cx, cy))
    o += boxpop(sh, cx, Y(.14), 'FOLDED IN HALF', 'folded', fill='#5E6B78', size=44)
    o += G(caps(cx, Y(.66), 'skeptics say', 40, INK), pop(.2), (cx, Y(.66)))
    return S(sh, o, 'push', 1.05)
@b
def _k13(sh):
    t = wt(sh, 'slip')
    cx, cy = X(.5), Y(.42)
    strands = ''.join(f'<path d="M{cx - 120 + i * 30} {cy - 140} V{cy + 200}" stroke="{HAIR_C}" stroke-width="10" stroke-linecap="round"/>' for i in range(9) if i != 4)
    slip = G(f'<path d="M{cx} {cy - 140} V{cy + 200}" stroke="{HAIR_C}" stroke-width="10" stroke-linecap="round"/>', [[0, {'ty': 0}], [t, {'ty': 0}], [t + 1.2, {'ty': 110}, 'o']])
    o = info_bg() + strands + slip + f'<rect x="{cx - 150}" y="{cy - 16}" width="300" height="32" rx="10" fill="#C9B26A" stroke="{INK}" stroke-width="3" opacity=".8"/>'
    o += G(arrow(cx + 70, cy + 200, cx + 70, cy + 320, RED, 30), wipe(t + .2, .4))
    o += boxpop(sh, cx, Y(.14), 'LOOKS LONGER', 'longer', fill=RED, size=44)
    return S(sh, o, 'push', 1.05)
@b
def _k14(sh):
    o = info_bg() + okiku(X(.3), Y(.66), 1.8, 0) + okiku(X(.7), Y(.66), 1.8, 110)
    o += popin(stat_card(X(.5), Y(.22), '3 TO 4 x LONGER', 'THAN THE THEORY ALLOWS, BELIEVERS SAY', RED, size=52), wt(sh, 'three'), (X(.5), Y(.22)))
    fx('ding', sh, wt(sh, 'three'), .6)
    return S(sh, o, 'push', 1.04)
@b
def _k15(sh):
    t = wt(sh, 'Photos')
    o = shrine_bg() + case(X(.62), Y(.66), 1.0) + okiku(X(.62), Y(.66), 1.4, 90)
    o += person(X(.22), FY + 40, P, expr='surprised', look=6, arms='point_r', **VISITOR)
    o += smartphone(X(.22) + 104 * P, FY + 40 - 150 * P, 50, 90, rot=10)
    o += slam_stamp(sh, X(.5), Y(.2), 'NO PHOTOS', t, size=60)
    return S(sh, o, 'push')
@b
def _k16(sh):
    t = wt(sh, 'haircuts')
    o = sapporo(False) + overlay_dark(.15) + okiku(X(.5), Y(.66), 2.0, 140) + scissors(X(.72), Y(.4), .9, 200, kf=pop(t))
    o += boxpop(sh, X(.5), Y(.14), 'A CENTURY LATER', 'century', fill='#5E6B78', size=44)
    return S(sh, o, 'push', 1.06)
@b
def _k17(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='shrug', talk=(ln['t0'], ln['t1']))
    o += scissors(X(.5), Y(.14), 1.0, 0, kf=pop(wt(sh, 'trim')))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
