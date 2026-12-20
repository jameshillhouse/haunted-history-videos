"""Short: The Enfield poltergeist (1977-1979). Framed as claims. The children are small background figures, never harmed, never named or aged."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost'))
from greenbrier_shots import *
B.clear()

PEGGY = dict(skin='peach', suit=('#B8704A', '#9A5A38'), hair='curly', hair_col='brown', tie=None, lapels=False)
GIRL1 = dict(skin='white', suit='pink', hair='long', hair_col='brown', tie=None, lapels=False)
GIRL2 = dict(skin='white', suit='teal', hair='long', hair_col='dark', tie=None, lapels=False)
GROSSE = dict(skin='peach', suit='grey', hair='bald', hair_col='grey', glasses=True, tie='#7C2F35')
PLAYFAIR = dict(skin='white', suit='brown', hair='side', hair_col='dark', moustache='dark', tie='#2F3D5C')
SKEPTIC = dict(skin='white', suit='teal', hair='swoop', hair_col='black', glasses=True, tie=None)


def terrace(x, y, s=1, num=None, night=False, col='#B9725A'):
    """1970s London brick semi: brick front, white bay window, front door, low wall."""
    win = '#F2D98B' if night else '#8FA6B6'
    o = (f'<rect x="-170" y="-360" width="340" height="360" fill="{col}" stroke="{INK}" stroke-width="{LW2}"/>'
         + ''.join(f'<path d="M-170 {yy} H170" stroke="#9A5A44" stroke-width="2"/>' for yy in range(-350, 0, 16))
         + f'<path d="M-186 -360 L0 -440 L186 -360 Z" fill="#4A4A50" stroke="{INK}" stroke-width="{LW2}"/>'
         + f'<rect x="-140" y="-170" width="140" height="120" fill="{win}" stroke="#F4F1EA" stroke-width="8"/><rect x="-140" y="-300" width="120" height="90" fill="{win}" stroke="#F4F1EA" stroke-width="8"/><rect x="40" y="-300" width="100" height="90" fill="{win}" stroke="#F4F1EA" stroke-width="8"/>'
         + door(40, -150, 80, 150, '#2F4A6B'))
    if num: o += f'<rect x="56" y="-196" width="50" height="30" fill="#F4F1EA" stroke="{INK}" stroke-width="2"/>' + caps(81, -181, num, 20)
    o += f'<rect x="-190" y="-40" width="380" height="40" fill="#9A5A44" stroke="{INK}" stroke-width="3"/>'
    return g(x, y, s, o)


def green_street(night=False):
    hz = Y(.64)
    o = [fill_bg(NIGHT_SKY if night else '#B9C9D6')]
    if night: o += [stars(40), moon(X(.8), Y(.12), 36)]
    o.append(terrace(X(.1), hz, .8, None, night, '#A8664E') + terrace(X(.9), hz, .8, None, night, '#B9725A'))
    o.append(terrace(X(.5), hz + 10, 1.25, '284', night))
    o.append(f'<rect x="-200" y="{hz + 10}" width="{W() + 400}" height="{H()}" fill="{"#3B3F47" if night else "#8E8A84"}"/><path d="M-200 {hz + 10} H{W() + 200}" stroke="{INK}" stroke-width="3"/>')
    if night: o.append(overlay_dark(.2))
    return ''.join(o)


def room70(night=True):
    hz = Y(.7)
    o = [fill_bg('#6E5A7A' if night else '#D9B87A') + ''.join(f'<circle cx="{x}" cy="{y}" r="22" fill="none" stroke="{"#5E4A6A" if night else "#C9A060"}" stroke-width="6"/>' for x in range(0, int(W()) + 60, 90) for y in range(40, int(hz), 90))]
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#7A5A44"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>')
    if night: o.append(overlay_dark(.25))
    return ''.join(o)


def drawers(x, y, s=1):
    return g(x, y, s, f'<rect x="-90" y="-170" width="180" height="170" fill="{WOOD}" stroke="{INK}" stroke-width="{LW2}"/>' + ''.join(f'<rect x="-76" y="{-160 + k * 54}" width="152" height="44" fill="{WOOD_D}" stroke="{INK}" stroke-width="2.4"/><circle cx="0" cy="{-138 + k * 54}" r="5" fill="{GOLD}"/>' for k in range(3)))


def chair(x, y, s=1, col='#C9A04A'):
    return g(x, y, s, f'<rect x="-40" y="-150" width="16" height="150" fill="{col}" stroke="{INK}" stroke-width="3"/><rect x="-40" y="-80" width="90" height="16" fill="{col}" stroke="{INK}" stroke-width="3"/><rect x="34" y="-80" width="16" height="80" fill="{col}" stroke="{INK}" stroke-width="3"/><rect x="-40" y="-150" width="16" height="40" fill="{col}"/>')


def recorder(x, y, s=1, rec=True):
    o = (f'<rect x="-90" y="-60" width="180" height="60" rx="6" fill="#3A3C42" stroke="{INK}" stroke-width="3"/>'
         f'<circle cx="-40" cy="-30" r="18" fill="#E9E1CF" stroke="{INK}" stroke-width="2.4"/><circle cx="40" cy="-30" r="18" fill="#E9E1CF" stroke="{INK}" stroke-width="2.4"/>'
         f'<circle cx="-40" cy="-30" r="5" fill="{INK}"/><circle cx="40" cy="-30" r="5" fill="{INK}"/>')
    if rec: o += f'<circle cx="74" cy="-48" r="7" fill="#E23B2E" stroke="{INK}" stroke-width="1.6"/>'
    return g(x, y, s, o)


def floaty(svg, t0, amp=14, o=(0, 0)): return G(svg, bob(t0, t0 + 12, amp, 1.2), o)


@b
def _h01(sh):
    o = green_street(night=True) + floaty(chair(X(.36), Y(.3), 1.4), 0) + recorder(X(.5), Y(.62), 1.8)
    o += boxpop(sh, X(.5), Y(.14), 'FAKED?', 'faked', fill=RED, size=56)
    return S(sh, o, 'push', 1.06)
@b
def _h02(sh): return t_place(sh, green_street(), 'Enfield, North London, 1977.')
@b
def _h03(sh):
    o = green_street() + person(X(.26), FY + 20, P * .9, expr='neutral', arms='hips', **PEGGY) + person(X(.74), FY + 30, P * .6, expr='neutral', **GIRL1) + person(X(.86), FY + 30, P * .6, expr='neutral', **GIRL2)
    o += label(sh, X(.3), Y(.12), 'Peggy Hodgson', (X(.26), FY + 20 - 280 * P * .9), wt(sh, 'Peggy'))
    return S(sh, o, cam=push(span(sh)[2], 1.1), o=(X(.5), Y(.5)))
@b
def _h04(sh):
    st, en, d = span(sh)
    tt = wt(sh, 'chest')
    o = room70() + G(drawers(X(.66), Y(.7), 1.3), [[0, {'tx': 0}], [tt, {'tx': 0}], [tt + 1.2, {'tx': -X(.3)}, 'io']])
    o += ''.join(popin(text(X(.2) + i * 90, Y(.18) + i * 60, 'KNOCK', 52, CAPS, '#F2EBD0'), .2 + i * .3, (X(.2), Y(.2))) for i in range(3))
    for i in range(3): fx('thud', sh, .2 + i * .3, .4)
    o += person(X(.24), FY + 20, P * .6, expr='shocked', **GIRL1) + person(X(.38), FY + 20, P * .6, expr='shocked', **GIRL2)
    fx('whoosh', sh, tt, .3)
    return S(sh, o, 'push')
@b
def _h05(sh):
    o = room70() + floaty(chair(X(.28), Y(.42), 1.7), .1) + floaty(g(X(.74), Y(.4), 1.6, lamp(0, 0, True)), .4, 18) + floaty(drawers(X(.5), Y(.66), 1.1), .2, 10)
    o += boxpop(sh, X(.5), Y(.12), 'CLAIMS', 'claims', fill='#5E6B78', size=48)
    return S(sh, o, 'push', 1.06)
@b
def _h06(sh):
    o = fill_bg('#4A3324')
    for i, (y, r, h) in enumerate(((.3, -6, 'HOUSE OF\nHORRORS?'), (.5, 4, 'THE ENFIELD\nGHOST'))):
        o += popin(newspaper(X(.5), Y(y), 600, 440, h, '', '', rot=r, masthead='THE DAILY PAPER'), .2 + i * .5, (X(.5), Y(y))); fx('paper', sh, .2 + i * .5)
    return S(sh, o, 'push', 1.05)
@b
def _h07(sh):
    o = room70(False) + person(X(.28), FY + 20, P * .85, expr='neutral', arms='hold', **GROSSE) + person(X(.72), FY + 20, P * .85, expr='neutral', **PLAYFAIR)
    o += label(sh, X(.26), Y(.14), 'Maurice Grosse', (X(.28), FY + 20 - 280 * P * .85), wt(sh, 'Maurice'))
    o += label(sh, X(.72), Y(.26), 'Guy Lyon Playfair', (X(.72), FY + 20 - 280 * P * .85), wt(sh, 'Guy'))
    o += recorder(X(.5), Y(.72), .9)
    return S(sh, o, 'push')
@b
def _h08(sh):
    o = info_bg()
    for i in range(6):
        x, y, r = X(.2 + (i % 3) * .3), Y(.3 + (i // 3) * .2), [-8, 4, -3, 6, -5, 2][i]
        o += popin(document(x, y, 180, 220, 'LOG', 5, rot=r), .2 + i * .2, (x, y)); fx('paper', sh, .2 + i * .2, .3)
    return S(sh, o + boxpop(sh, X(.5), Y(.66), 'HUNDREDS OF INCIDENTS', 'hundreds', fill=RED, size=36), 'push')
@b
def _h09(sh):
    ln = line(sh)
    waves = ''.join(G(f'<path d="M{X(.5) - 40 - k * 50} {Y(.42) - 30 - k * 20} Q{X(.5) - 70 - k * 50} {Y(.42)} {X(.5) - 40 - k * 50} {Y(.42) + 30 + k * 20} M{X(.5) + 40 + k * 50} {Y(.42) - 30 - k * 20} Q{X(.5) + 70 + k * 50} {Y(.42)} {X(.5) + 40 + k * 50} {Y(.42) + 30 + k * 20}" stroke="#BFE6FF" stroke-width="6" fill="none"/>',
                      flicker(ln['t0'], ln['t1'], .5 + k * .1)) for k in range(3))
    mic = f'<rect x="{X(.5) - 26}" y="{Y(.36)}" width="52" height="90" rx="26" fill="#3A3C42" stroke="{INK}" stroke-width="3"/><path d="M{X(.5)} {Y(.36) + 90} V{Y(.58)} M{X(.5) - 50} {Y(.58)} H{X(.5) + 50}" stroke="{INK}" stroke-width="6"/>'
    o = room70() + g(X(.5), Y(.46), 2.2, f'<g transform="translate({-X(.5)} {-Y(.46)})">{mic}{waves}</g>') + boxpop(sh, X(.5), Y(.14), 'A DEEP, GRUFF VOICE', 'deep', fill='#5B4A7A', size=34)
    return S(sh, o, 'push', 1.05)
@b
def _h10(sh):
    o = info_bg() + person(X(.5), FY + 20, P, expr='smug', arms='cross', **SKEPTIC) + boxpop(sh, X(.5), Y(.12), 'SKEPTICS', tt=.3, fill='#3E7C7A', size=44)
    return S(sh, o + gbub(sh, X(.5), Y(.26), 'Pranks?', tail=(X(.5), Y(.36))), 'push')
@b
def _h11(sh):
    tt = wt(sh, 'faking')
    o = room70(False) + recorder(X(.5), Y(.3), 2.2) + person(X(.24), FY + 20, P * .85, expr='surprised', **GROSSE)
    return S(sh, o + slam_stamp(sh, X(.6), Y(.48), 'SOME FAKED', tt, size=60), 'push')
@b
def _h13(sh):
    tt = wt(sh, 'Playfair')
    book = g(X(.6), Y(.44), 1, f'<rect x="-150" y="-200" width="300" height="400" fill="#2B2C30" stroke="{INK}" stroke-width="5"/>' + caps(0, -120, 'THIS HOUSE\nIS HAUNTED', 34, '#F2D35C') + g(0, 160, .55, terrace(0, 0, 1, None, True)))
    o = info_bg() + person(X(.2), FY + 20, P * .8, expr='happy', **GROSSE) + popin(book, tt, (X(.6), Y(.44))) + boxpop(sh, X(.6), Y(.66), '1980', '1980', size=48)
    return S(sh, o, 'push')
@b
def _h14(sh):
    o = green_street() + popin(g(X(.26), FY - 20, 1.4, f'<rect x="-6" y="-150" width="12" height="150" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>' + sign(0, -170, 'PRIVATE HOME\nNO TOURS', size=28, fill='#F2EBD0')), wt(sh, 'private'), (X(.24), Y(.6)))
    return S(sh, o, 'push')
@b
def _h15(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='shrug', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'follow'), (X(.5), Y(.14)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
