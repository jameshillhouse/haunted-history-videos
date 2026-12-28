"""Short: Bobby Mackey's Music World (9:16). Hauntings are legend; the sign's words are quoted as published (WCPO).
The 1896 murder is named only: no victim, body or execution shown. Real people are generic cast with name labels."""
import sys, os, random
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost'))
from greenbrier_shots import *
B.clear()

# ---------------------------------------------------------------- cast
def cowboy_hat(col='#E9DCC0'):
    return (f'<path d="M-70 -226 Q-60 -214 0 -216 Q60 -214 70 -226 Q50 -206 0 -206 Q-50 -206 -70 -226 Z" fill="{col}" stroke="#161616" stroke-width="3"/>'
            f'<path d="M-36 -220 Q-40 -266 -14 -270 Q0 -258 14 -270 Q40 -266 36 -220 Z" fill="{col}" stroke="#161616" stroke-width="3"/>')
def bolo(): return f'<path d="M-6 -150 L0 -120 L6 -150" fill="none" stroke="#161616" stroke-width="2"/><circle cx="0" cy="-122" r="5" fill="{GOLD}" stroke="#161616" stroke-width="1.4"/>'

MACKEY = dict(skin='white', suit=('#2B2C30', '#1D1E21'), hair='side', hair_col='brown', tie=None, lapels=False, shirt='#F4F1EA', extras=bolo() + cowboy_hat())
JENSEN = dict(skin='white', suit='teal', hair='bun', hair_col='grey', glasses=True, tie=None, lapels=False)
GANG = [dict(skin='white', suit=k, hair='none', hat='fedora', hat_col=h, tie='#C0392F') for k, h in (('black', '#2B2C30'), ('grey', '#4A4E56'), ('brown', '#3A2A20'))]
CREW = dict(skin='white', suit='hoodie', hair='buzz', hair_col='dark', tie=None, lapels=False)
CREW2 = dict(skin='white', suit='navy', hair='swoop', hair_col='blonde', beard='blonde', tie=None, lapels=False)


def gdancer(x, y, s=1, op=.55):
    p = person(0, 0, 1, skin=GHOST_SKIN, suit=('#E6D2E0', '#CDB4C6'), hair='long', hair_col='#DDE6EA', tie=None, lapels=False, expr='sad', arms='wave')
    return f'<g transform="translate({x} {y}) scale({s})" opacity="{op}"><ellipse cx="0" cy="-130" rx="95" ry="165" fill="#F2C6DA" opacity=".25"/>{p}</g>'


def rose(x, y, s=1):
    return g(x, y, s, f'<path d="M0 0 V40" stroke="#3F7A3A" stroke-width="4"/><circle r="13" fill="#C0392F" stroke="{INK}" stroke-width="2"/><path d="M-6 -2 Q0 -10 6 -2" fill="none" stroke="#7C1F1F" stroke-width="2"/>')


# ---------------------------------------------------------------- places and props
def club(x, y, s=1, night=True, sign_on=True, ghost_win=False):
    """A long low brick roadhouse with a marquee sign. (x, y) = base centre."""
    win = '#F2D98B' if night else '#7E95A6'
    o = [f'<rect x="-300" y="-200" width="600" height="200" fill="#8E4A3A" stroke="{INK}" stroke-width="{LW2}"/>',
         ''.join(f'<path d="M-300 {yy} H300" stroke="#74392C" stroke-width="2"/>' for yy in range(-190, 0, 16)),
         f'<rect x="-316" y="-216" width="632" height="20" fill="#5A3A30" stroke="{INK}" stroke-width="3"/>',
         door(-40, -120, 80, 120, '#3A2A20')]
    for wx in (-250, -160, 90, 180):
        o.append(f'<rect x="{wx}" y="-150" width="60" height="70" fill="{win}" stroke="{INK}" stroke-width="3"/>')
    if ghost_win: o.append(f'<ellipse cx="210" cy="-115" rx="22" ry="30" fill="#E6F4FA" opacity=".85"/><circle cx="203" cy="-122" r="3" fill="{INK}"/><circle cx="217" cy="-122" r="3" fill="{INK}"/>')
    o.append(f'<rect x="-190" y="-320" width="380" height="96" rx="10" fill="#2B2C30" stroke="{INK}" stroke-width="{LW2}"/>')
    o.append(caps(0, -286, "BOBBY MACKEY'S", 34, '#F7D35C' if sign_on else '#7A7A70') + caps(0, -248, 'MUSIC WORLD', 30, '#F2A6C8' if sign_on else '#7A7A70'))
    o.append(f'<path d="M-120 -224 V-210 M120 -224 V-210" stroke="{INK}" stroke-width="5"/>')
    if night and sign_on: o.insert(0, f'<ellipse cx="0" cy="-272" rx="260" ry="90" fill="#F7D35C" opacity=".14"/>')
    return g(x, y, s, ''.join(o))


def road_night(night=True):
    hz = Y(.66)
    o = fill_bg(NIGHT_SKY if night else '#A9D3EA')
    if night: o += stars() + moon(X(.84), Y(.1), 30)
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#4A4A4E"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += ''.join(f'<path d="M{x} {Y(.82)} h60" stroke="#F2D35C" stroke-width="6"/>' for x in range(-40, int(W()) + 60, 140))
    return o


def club_scene(night=True, sign_on=True, ghost_win=False):
    return road_night(night) + club(X(.5), Y(.66), 1.08, night, sign_on, ghost_win) + (overlay_dark(.12) if night else '')


def haunted_sign(cx, cy, w=560, h=300, lines_=None, size=34, rot=-2):
    lines_ = lines_ or 'THIS ESTABLISHMENT\nIS PROPORTED (SIC)\nTO BE HAUNTED.'
    return (f'<g transform="rotate({rot} {cx} {cy})"><rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="10" fill="#F4F1EA" stroke="{INK}" stroke-width="{LW2}"/>'
            f'<rect x="{cx - w / 2 + 12}" y="{cy - h / 2 + 12}" width="{w - 24}" height="{h - 24}" rx="6" fill="none" stroke="{RED}" stroke-width="4"/>'
            + caps(cx, cy, lines_, size, INK) + '</g>')


def stage_room(night=True):
    hz = Y(.72)
    o = fill_bg('#3A2A3A') + ''.join(f'<path d="M{x} -200 V{hz}" stroke="#2E2230" stroke-width="5"/>' for x in range(0, int(W()) + 80, 60))
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD_D}"/><rect x="{X(.06)}" y="{hz - 40}" width="{X(.88)}" height="40" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'
    o += curtain(-20, Y(.08), 200, hz - Y(.08) - 40, '#7C2F35', 'l') + curtain(W() - 180, Y(.08), 200, hz - Y(.08) - 40, '#7C2F35', 'r')
    o += f'<path d="M{X(.5) - 40} -40 L{X(.5) + 40} -40 L{X(.5) + 200} {hz} L{X(.5) - 200} {hz} Z" fill="#F2E6C4" opacity=".14"/>'
    return o


def basement():
    hz = Y(.74)
    o = fill_bg('#3A3A40') + ''.join(f'<rect x="{x + (40 if (y // 50) % 2 else 0)}" y="{y}" width="78" height="46" fill="#4A4A50" stroke="#2A2A30" stroke-width="3"/>' for x in range(-80, int(W()) + 80, 80) for y in range(0, int(hz), 50))
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#2A2826"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    return o


def well(x, y, s=1, glow=True):
    o = (f'<ellipse cx="0" cy="-90" rx="140" ry="120" fill="#E8472E" opacity=".22"/>' if glow else '') + \
        (f'<rect x="-110" y="-80" width="220" height="80" fill="#7A746A" stroke="{INK}" stroke-width="{LW2}"/>'
         + ''.join(f'<path d="M{xx} -80 V0" stroke="#5E584E" stroke-width="2"/>' for xx in range(-80, 110, 40))
         + f'<ellipse cx="0" cy="-80" rx="110" ry="26" fill="{"#E8472E" if glow else "#111"}" stroke="{INK}" stroke-width="3"/>'
         + (f'<ellipse cx="0" cy="-80" rx="70" ry="14" fill="#F7B13C"/>' if glow else ''))
    return g(x, y, s, o)


def wrecking(x, y, s=1):
    return g(x, y, s, f'<path d="M0 -600 V-60" stroke="{INK}" stroke-width="6"/><circle cx="0" cy="0" r="62" fill="#3A3C42" stroke="{INK}" stroke-width="{LW2}"/><path d="M-30 -30 Q0 -50 30 -30" fill="none" stroke="#6A6C72" stroke-width="6"/>')


def tv_cam(x, y, s=1):
    return g(x, y, s, f'<rect x="-60" y="-50" width="120" height="70" rx="10" fill="#2B2C30" stroke="{INK}" stroke-width="3"/><circle cx="74" cy="-15" r="26" fill="#4A4E56" stroke="{INK}" stroke-width="3"/>'
                      f'<circle cx="74" cy="-15" r="12" fill="#8FD0F0"/><rect x="-40" y="-70" width="40" height="20" fill="#2B2C30" stroke="{INK}" stroke-width="2"/><circle cx="-46" cy="-36" r="6" fill="{RED}"/>')


def flashbeam(x, y, ang=-20, L=360):
    return f'<path d="M{x} {y} l{L} {L * math.tan(math.radians(ang)) - 60} v120 Z" fill="#FFF3B0" opacity=".22"/>'


import math


# ================================================================= builders
@b
def _h01(sh):
    t1, t2 = wt(sh, 'warned'), wt(sh, 'torn')
    o = club_scene(True, True, True)
    o += G(haunted_sign(X(.5), Y(.2), 520, 220, None, 34), pop(t1), (X(.5), Y(.2)))
    o += G(wrecking(X(.5), Y(.44), .9), [[0, {'o': 0, 'tx': -600, 'r': -30}], [t2, {'o': 0, 'tx': -600, 'r': -30}], [t2 + .05, {'o': 1}], [t2 + .7, {'tx': 0, 'r': 0}, 'o']], (X(.5), -100))
    fx('pop', sh, t1, .6); fx('whoosh', sh, t2, .5); fx('boom', sh, t2 + .7, .6)
    return S(sh, o, 'push', 1.06)
@b
def _h02(sh):
    o = mountains(hz=Y(.64)) + f'<path d="M-200 {Y(.7)} Q{X(.5)} {Y(.66)} {W() + 200} {Y(.72)} V{H() + 200} H-200 Z" fill="#6FA8C0" stroke="{INK}" stroke-width="3"/>'
    o += g(X(.5), Y(.66), 1, f'<rect x="-220" y="-180" width="440" height="180" fill="#9A5A44" stroke="{INK}" stroke-width="{LW2}"/>'
                              + ''.join(f'<path d="M-220 {yy} H220" stroke="#7E4836" stroke-width="2"/>' for yy in range(-170, 0, 16))
                              + f'<path d="M-236 -180 H236 L200 -230 H-200 Z" fill="#5A4A44" stroke="{INK}" stroke-width="3"/>' + door(-40, -110, 80, 110, '#5A3A2A')
                              + f'<rect x="120" y="-280" width="30" height="80" fill="#7A4A3A" stroke="{INK}" stroke-width="3"/>' + caps(0, -150, 'SLAUGHTERHOUSE', 30, '#F2EBDD'))
    o += boxpop(sh, X(.5), Y(.16), '1850s', '1850s', fill='#6B4A7A', size=50)
    return t_place(sh, o, 'Wilder, Kentucky.')
@b
def _h03(sh):
    o = basement().replace('#3A3A40', '#4A3A30') + door(X(.38), Y(.3), 180, Y(.44), '#3A2A20')
    o += f'<rect x="{X(.5) - 30}" y="{Y(.38)}" width="60" height="22" fill="#111" stroke="{INK}" stroke-width="2"/>'
    o += ''.join(person(X(.18) + i * X(.32), FY + 30, P * .85, expr=['smug', 'neutral', 'smug'][i], flip=i == 2, look=4 if i < 2 else -4, **GANG[i]) for i in range(3))
    o += boxpop(sh, X(.5), Y(.12), '1920s: SPEAKEASY', 'speakeasy', fill='#6B4A7A', size=40)
    o += boxpop(sh, X(.5), Y(.22), 'LATER: GANGSTERS', 'gangsters', fill=RED, size=40)
    return S(sh, o, 'pan')
@b
def _h04(sh):
    o = stage_room() + person(X(.5), FY - 20, P * 1.2, expr='grin', arms='hold', **MACKEY)
    o += g(X(.5) + 10, FY - 140, 1.2, f'<ellipse cx="0" cy="0" rx="40" ry="34" fill="#C9883A" stroke="{INK}" stroke-width="3"/><circle cx="0" cy="-4" r="10" fill="#3A2A20"/><rect x="30" y="-70" width="100" height="14" fill="#6B452E" stroke="{INK}" stroke-width="2.4" transform="rotate(-24)"/>')
    o += label(sh, X(.5), Y(.12), 'Bobby Mackey', (X(.5), Y(.3)), wt(sh, 'Bobby'))
    o += boxpop(sh, X(.8), Y(.24), '1978', '1978', fill='#6B4A7A', size=50)
    o += ''.join(G(caps(X(.18) + k * 60, Y(.3) - k * 40, '♪', 54, '#F7D35C'), pop(wt(sh, 'music') + k * .15), (X(.18), Y(.3))) for k in range(3))
    return S(sh, o, 'push', 1.06)
@b
def _h05(sh): return S(sh, club_scene(True, True, True), cam=push(span(sh)[2], 1.3), o=(X(.5) + 225, Y(.66) - 120))
@b
def _h06(sh):
    o = stage_room() + G(gdancer(X(.5), FY - 20, P * 1.15), fade(.2, .6))
    o += ''.join(popin(rose(X(.2) + i * X(.3), FY + 60 - (i % 2) * 30, 1.4), wt(sh, 'roses') + i * .12, (X(.2) + i * X(.3), FY + 40)) for i in range(3))
    o += label(sh, X(.5), Y(.12), '"Johanna"', (X(.5), Y(.3)), wt(sh, 'Johanna'))
    return S(sh, o, 'push', 1.05)
@b
def _h07(sh):
    o = basement() + well(X(.5), Y(.74), 1.6)
    o += G(sign(X(.5), Y(.2), 'PORTAL TO HELL?', size=44, fill='#F2EBD0', rot=-3), pop(wt(sh, 'portal')), (X(.5), Y(.2)))
    fx('boom', sh, wt(sh, 'portal'), .4)
    return S(sh, o, 'push', 1.07)
@b
def _h08(sh):
    st, en, d = span(sh)
    o = fill_bg('#4A3324') + newspaper(X(.5), Y(.5), W() - 120, 760, 'MURDER OF\nPEARL BRYAN', '', '', rot=-2, masthead='KENTUCKY, 1896')
    o += boxpop(sh, X(.5), Y(.16), '1896', '1896', fill='#6B4A7A', size=60)
    fx('paper', sh, 0, .8)
    return S(sh, o, 'push', 1.08)
@b
def _h09(sh):
    o = town() + boxpop(sh, X(.5), Y(.14), '2 MEN CONVICTED', 'Two', fill='#5E6B78', size=44)
    o += boxpop(sh, X(.5), Y(.25), '1897', '1897', fill='#6B4A7A', size=50)
    return S(sh, o, 'push', 1.05)
@b
def _h10(sh):
    l0, l1 = sh['lines'][0], sh['lines'][1]
    hx, hy, s_ = X(.5), Y(.5), 2.6
    o = fill_bg('#5A3C2A') + bookshelf(-20, Y(.1), 260, Y(.7), 6) + bookshelf(W() - 240, Y(.1), 260, Y(.7), 8)
    o += person(hx, feet_for(hy, s_), s_, expr='smug', talk=(l1['t0'], l1['t1']), **JENSEN)
    o += boxpop(sh, X(.5), Y(.12), 'NO LINK FOUND', 'link', fill=RED, size=44)
    o += G(say(X(.5), Y(.24), 'Highly unlikely.', 60, to=(X(.5), Y(.34))), appear(l1['t0']))
    o += label(sh, X(.5), Y(.69), 'Shirlene Jensen,\nlocal historian', (X(.5), Y(.6)), wt(sh, 'historian'))
    return S(sh, o, 'push', 1.05, o=(hx, hy))
@b
def _h11(sh):
    o = fill_bg('#3A2A20') + ''.join(f'<path d="M0 {y} H{W()}" stroke="#2E2018" stroke-width="4"/>' for y in range(20, int(H()), 60))
    o += haunted_sign(X(.5), Y(.42), 600, 360, None, 44)
    return S(sh, o, cam=push(span(sh)[2], 1.1), o=(X(.5), Y(.42)))
@b
def _h12(sh):
    o = fill_bg('#3A2A20') + haunted_sign(X(.5), Y(.34), 640, 420, 'MANAGEMENT IS NOT\nRESPONSIBLE AND CANNOT\nBE HELD LIABLE FOR\nANY ACTIONS OF ANY\nGHOSTS/SPIRITS ON\nTHE PREMISES.', 34, 1)
    o += G(ghost(X(.5), FY + 60, P * .9, 'soldier', 'smug', .6, 'shrug').replace(tricorn(), ''), fade(wt(sh, 'ghosts'), .4))
    return S(sh, o, 'push', 1.05)
@b
def _h13(sh):
    o = stage_room() + overlay_dark(.35) + person(X(.3), FY + 30, P * .95, expr='worried', arms='hold', look=5, **CREW) + tv_cam(X(.3) + 120, FY - 100, 1.0)
    o += person(X(.72), FY + 30, P * .95, expr='shocked', arms='point_l', flip=True, **CREW2)
    o += G(sign(X(.5), Y(.14), 'ON AIR', size=48, fill=RED, col='#FFFFFF'), [[0, {'o': 1}]] + [[.3 + k * .3, {'o': k % 2}, 'h'] for k in range(10)])
    return S(sh, o, 'pan')
@b
def _h14(sh):
    l1 = sh['lines'][1]
    hx, hy, s_ = X(.5), Y(.52), 2.8
    o = stage_room() + person(hx, feet_for(hy, s_), s_, expr='smug', talk=(l1['t0'], l1['t1']), **MACKEY)
    o += G(say(X(.5), Y(.2), "When I say I don't\nbelieve in it, I think\nthey're a little\ndisappointed.", 50, to=(X(.5), Y(.33))), appear(l1['t0']))
    o += label(sh, X(.5), Y(.72), 'Bobby Mackey, 2008', (X(.5), Y(.64)), .3)
    return S(sh, o, 'push', 1.05, o=(hx, hy))
@b
def _h15(sh):
    t1, t2 = wt(sh, 'March'), wt(sh, 'demolished')
    o = road_night(False) + G(club(X(.5), Y(.66), 1.08, False, False), [[0, {'o': 1}], [t2 + .5, {'o': 1}], [t2 + 1.2, {'o': .15}]])
    o += G(f'<path d="{blob(X(.5), Y(.56), 300, 120, seed=3)}" fill="#C9BFB0" stroke="{INK}" stroke-width="3" opacity=".9"/>', [[0, {'o': 0}], [t2 + .4, {'o': 0}], [t2 + .7, {'o': 1}]])
    o += G(wrecking(X(.5), Y(.46), .9), [[0, {'tx': -500, 'r': -30}], [t2, {'tx': -500, 'r': -30}], [t2 + .5, {'tx': 0, 'r': 0}, 'i']], (X(.5), -100))
    o += boxpop(sh, X(.5), Y(.12), 'CLOSED: MARCH 2024', 'March', fill='#5E6B78', size=40)
    o += boxpop(sh, X(.5), Y(.22), 'DEMOLISHED: DEC 2024', 'December', fill=RED, size=40)
    fx('boom', sh, t2 + .5, .7)
    return S(sh, o, cam=shake(t2 + .5, 10, .4))
@b
def _h17(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='smug', arms='shrug', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'LAST CALL', size=44, fill='#F2EBD0'), wt(sh, 'Last'), (X(.5), Y(.14)))
    o += popin(sign(X(.5), Y(.25), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.25)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
