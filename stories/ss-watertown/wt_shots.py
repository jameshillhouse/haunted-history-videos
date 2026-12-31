"""Short: The SS Watertown faces (9:16). The famous photo is never reproduced: the faces are our own foam-shape cartoon.
The deaths are stated, not shown. Real people are generic cast with name labels."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
for p in ('../../lib', '../flannan-isles', '../lizzie-borden', '../greenbrier-ghost'): sys.path.insert(0, os.path.join(_D, p))
from flannan_shots import *
B.clear()

SAILOR = lambda **k: dict(dict(skin='white', suit=('#2F3D5C', '#232E47'), hair='none', hat='cap', hat_col='#F4F1EA', tie=None, lapels=False), **k)
COURTNEY = SAILOR(moustache='dark')
MEEHAN = SAILOR(hair='curly', hair_col='auburn', hat=None)
DECKHAND = dict(skin='peach', suit=('#5E6440', '#4A4F31'), hair='spiky', hair_col='brown', tie=None, lapels=False)
TRACY = dict(skin='white', suit='navy', hair='side', hair_col='grey', beard='grey', hat='cap', hat_col='#1B2436', tie='#C9A233')
BLAKE = dict(skin='white', suit='teal', hair='side', hair_col='dark', beard='dark', tie=None, lapels=False)
NICKELL = dict(skin='white', suit='brown', hair='bald', hair_col='grey', moustache='grey', glasses=True, tie='#2F3D5C')


def tanker(x, y, s=1, night=False, half=False):
    o = (f'<path d="M-300 -40 H280 L250 26 H-270 Z" fill="#3A3C42" stroke="{INK}" stroke-width="{LW2}"/>'
         f'<rect x="-300" y="-46" width="580" height="10" fill="#C0392F" stroke="{INK}" stroke-width="2"/>'
         f'<rect x="150" y="-110" width="110" height="64" fill="#E9E1CF" stroke="{INK}" stroke-width="3"/>'
         + ''.join(f'<circle cx="{cx}" cy="-80" r="7" fill="{"#F2D98B" if night else "#8FA6B6"}" stroke="{INK}" stroke-width="2"/>' for cx in (175, 205, 235))
         + f'<rect x="190" y="-160" width="30" height="50" fill="#C9A233" stroke="{INK}" stroke-width="3"/>'
         + ''.join(f'<rect x="{-260 + k * 90}" y="-58" width="70" height="12" fill="#5E6168" stroke="{INK}" stroke-width="2"/>' for k in range(4))
         + f'<path d="M-280 -46 V-170" stroke="{INK}" stroke-width="5"/>'
         + f'<rect x="-230" y="-20" width="{tw("WATERTOWN", 22, "caps") + 20}" height="26" fill="#F4F1EA" stroke="{INK}" stroke-width="2"/>' + caps(-220 + tw('WATERTOWN', 22, 'caps') / 2, -7, 'WATERTOWN', 22))
    fy = -110 if half else -168
    o += f'<path d="M-280 {fy} l46 10 l-46 12 Z" fill="#F4F1EA" stroke="{INK}" stroke-width="2"/>'
    return g(x, y, s, o)


def foam_face(x, y, s=1, op=.6):
    return g(x, y, s, f'<g opacity="{op}"><path d="{blob(0, 0, 70, 88, seed=int(x) % 13 + 2, jit=.18)}" fill="#E9F3F8" stroke="#BFD9E6" stroke-width="4"/>'
                      f'<ellipse cx="-24" cy="-14" rx="11" ry="15" fill="#3F6E8C"/><ellipse cx="24" cy="-14" rx="11" ry="15" fill="#3F6E8C"/>'
                      f'<ellipse cx="0" cy="34" rx="16" ry="10" fill="#3F6E8C"/></g>')


def wake_scene(night=False, faces=True, t=.3):
    o = seascape(night=night, hz=Y(.2)) + f'<path d="M{X(.3)} {Y(.2)} L{X(.7)} {Y(.2)} L{X(1.1)} {H()} L{X(-.1)} {H()} Z" fill="#BFD9E6" opacity=".35"/>'
    o += waves(Y(.3), '#FFFFFF', 8, op=.4)
    if faces: o += G(foam_face(X(.34), Y(.48), 1.3, .65) + foam_face(X(.68), Y(.52), 1.2, .6), fade(t, 1.0))
    rail = f'<rect x="-40" y="{Y(.84)}" width="{W() + 80}" height="14" fill="#8C9199" stroke="{INK}" stroke-width="3"/>' + ''.join(f'<path d="M{x} {Y(.84)} V{H() + 20}" stroke="#8C9199" stroke-width="8"/>' for x in range(0, int(W()) + 60, 80))
    return o + rail


def photo(cx, cy, w, h, faces=False, rot=0):
    cid = uid('ph')
    inner = f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="#8A9AA4"/>' + ''.join(f'<path d="M{cx - w / 2} {cy - h / 2 + k * h / 6} q{w / 8} -10 {w / 4} 0 t{w / 4} 0 t{w / 4} 0 t{w / 4} 0" fill="none" stroke="#C9D3D8" stroke-width="3"/>' for k in range(1, 6))
    if faces: inner += foam_face(cx - w * .2, cy, w / 420, .8) + foam_face(cx + w * .2, cy + h * .05, w / 440, .8)
    return (f'<g transform="rotate({rot} {cx} {cy})"><rect x="{cx - w / 2 - 12}" y="{cy - h / 2 - 12}" width="{w + 24}" height="{h + 24}" fill="#F4F1EA" stroke="{INK}" stroke-width="3"/>'
            f'<clipPath id="{cid}"><rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{cid})">{inner}</g></g>')


def box_camera(x, y, s=1):
    return g(x, y, s, f'<rect x="-40" y="-34" width="80" height="62" rx="6" fill="#2B2C30" stroke="{INK}" stroke-width="3"/><circle cx="0" cy="0" r="18" fill="#5E6B78" stroke="{INK}" stroke-width="3"/><circle cx="0" cy="0" r="8" fill="#8FA6B6"/>')


@b
def _w01(sh):
    o = seascape(hz=Y(.5)).replace('#B9CFDB', '#E9A47E') + tanker(X(.5), Y(.52), .85) + overlay_dark(.15)
    o += G(foam_face(X(.34), Y(.64), .9, .6) + foam_face(X(.62), Y(.66), .85, .55), fade(wt(sh, 'faces'), .8))
    o += boxpop(sh, X(.5), Y(.1), '2 SAILORS, BURIED AT SEA', 'Two', fill='#5E6B78', size=38)
    o += G(box_camera(X(.5), Y(.25), 1.4), pop(wt(sh, 'camera')), (X(.5), Y(.25))); fx('click', sh, wt(sh, 'camera') + .3, .6)
    return S(sh, o, 'push', 1.06)
@b
def _w02(sh):
    st, en, d = span(sh)
    o = seascape(hz=Y(.5)) + G(tanker(X(.5), Y(.55), .9), [[0, {'tx': -40}], [d, {'tx': 40}, 'l']]) + cloud(X(.2), Y(.16)) + cloud(X(.8), Y(.26), .8)
    o += popin(sign(X(.5), Y(.12), 'CITIES SERVICE\nCOMPANY', size=34, fill='#F2EBD0'), wt(sh, 'Cities'), (X(.5), Y(.12)))
    o += popin(caps(X(.5), Y(.25), 'OIL TANKER', 48, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'oil'), (X(.5), Y(.25)))
    return t_place(sh, o, 'At sea, 1924.')
@b
def _w03(sh):
    t = wt(sh, 'gas')
    o = fill_bg('#8E9196') + f'<rect x="-200" y="{Y(.66)}" width="{W() + 400}" height="{H()}" fill="#6E7178" stroke="{INK}" stroke-width="3"/>'
    o += f'<ellipse cx="{X(.5)}" cy="{Y(.68)}" rx="120" ry="30" fill="#2B2C30" stroke="{INK}" stroke-width="4"/>'
    o += G(''.join(f'<path d="{blob(X(.5) + dx, Y(.6) - k * 60, 60, 36, seed=k + 3)}" fill="#A8C27A" opacity=".45"/>' for k, dx in enumerate((-30, 20, -10, 30))), fade(t, .6))
    o += person(X(.2), Y(.7), 1.15, expr='neutral', **COURTNEY) + person(X(.8), Y(.7), 1.15, expr='neutral', flip=True, **MEEHAN)
    o += label(sh, X(.26), Y(.14), 'James\nCourtney', (X(.2), Y(.38)), wt(sh, 'James')) + label(sh, X(.74), Y(.14), 'Michael\nMeehan', (X(.8), Y(.38)), wt(sh, 'Michael'))
    o += popin(caps(X(.5), Y(.4), 'GAS FUMES', 46, '#FFFFFF', stroke=INK, sw=6), t, (X(.5), Y(.4)))
    return S(sh, o, 'push', 1.05)
@b
def _w04(sh):
    o = seascape(hz=Y(.5)).replace('#B9CFDB', '#C4A88E') + tanker(X(.5), Y(.55), .9, half=True) + overlay_dark(.25)
    o += popin(caps(X(.5), Y(.18), 'BURIED AT SEA', 56, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'buried'), (X(.5), Y(.18)))
    o += popin(caps(X(.5), Y(.68), 'FLAG AT HALF-MAST', 34, '#FFFFFF', stroke=INK, sw=5), .4, (X(.5), Y(.68)))
    return S(sh, o, 'push', 1.04)
@b
def _w05(sh):
    o = wake_scene(faces=True, t=wt(sh, 'faces'))
    o += popin(caps(X(.5), Y(.12), 'THE STORY GOES...', 44, '#FFFFFF', stroke=INK, sw=6), .2, (X(.5), Y(.12)))
    o += popin(caps(X(.5), Y(.7), 'DAY AFTER DAY', 50, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'Day'), (X(.5), Y(.7)))
    return S(sh, o, 'push', 1.06)
@b
def _w06(sh):
    ln = line(sh)
    hx, hy = X(.5), Y(.48)
    o = wake_scene(faces=True, t=0) + person(hx, feet_for(hy, 2.4), 2.4, expr='worried', arms='cross', talk=(ln['t0'], ln['t1']), look=-6, **DECKHAND)
    o += say(X(.5), Y(.14), 'Nope. I am not\nlooking at that.', 52, to=(hx - 20, hy - 120), kf=appear(ln['t0']))
    return S(sh, o, 'push', 1.05, o=(hx, hy))
@b
def _w07(sh):
    o = stage(X(.5), Y(.66)) + G(person(X(.5), Y(.66), 1.7, expr='determined', arms='hold', **TRACY) + box_camera(X(.5), Y(.66) - 180, 1.0), fade(0, .35))
    o += popin(caps(X(.5), Y(.08) + 10, 'THE LEGEND SAYS', 38, '#F7D35C'), .1, (X(.5), Y(.08)))
    o += label(sh, X(.5), Y(.17), 'Captain Keith Tracy', (X(.46), Y(.33)), wt(sh, 'Captain'))
    o += boxpop(sh, X(.5), Y(.7), '6 PHOTOS', 'six', fill=RED, size=50)
    return S(sh, o, 'push', 1.05)
@b
def _w08(sh):
    t5, t6 = wt(sh, 'Five'), wt(sh, 'sixth')
    o = fill_bg('#4A3324')
    for i in range(6):
        r, c = divmod(i, 2)
        x, y = X(.29) + c * X(.42), Y(.16) + r * Y(.19)
        tt = t5 + i * .2 if i < 5 else t6
        o += G(photo(x, y, 230, 170, faces=(i == 5), rot=(-4 + i * 3)), pop(tt), (x, y)); fx('paper', sh, tt, .3)
    o += popin(caps(X(.5), Y(.7), '5 x WATER, 1 x FACES', 44, '#FFFFFF', stroke=INK, sw=6), t6 + .3, (X(.5), Y(.7)))
    return S(sh, o, 'push', 1.04)
@b
def _w09(sh):
    mx, my, mw, mh = X(.5), Y(.42), 420, 560
    o = fill_bg('#5E5A6E') + (f'<g transform="rotate(-3 {mx} {my})"><rect x="{mx - mw / 2}" y="{my - mh / 2}" width="{mw}" height="{mh}" fill="#F4EFE2" stroke="{INK}" stroke-width="{LW2}"/>'
        f'<rect x="{mx - mw / 2}" y="{my - mh / 2}" width="{mw}" height="{mh * .16}" fill="#2F5A8A" stroke="{INK}" stroke-width="{LW2}"/>' + caps(mx, my - mh / 2 + mh * .08, 'COMPANY MAGAZINE', 34, '#FFFFFF')
        + photo(mx, my + 40, 300, 220, faces=True) + '</g>')
    o += boxpop(sh, X(.5), Y(.1), '~10 YEARS LATER', 'ten', fill=RED, size=48)
    return S(sh, o, 'push', 1.05)
@b
def _w10(sh):
    o = info_bg() + person(X(.28), FY, P * .9, expr='determined', arms='hold', **BLAKE) + person(X(.72), FY, P * .9, expr='smug', arms='chin', **NICKELL)
    o += label(sh, X(.26), Y(.24), 'Blake\nSmith', (X(.28), Y(.42)), wt(sh, 'Blake')) + label(sh, X(.74), Y(.24), 'Joe\nNickell', (X(.72), Y(.42)), wt(sh, 'Joe'))
    o += popin(caps(X(.5), Y(.1), 'RESEARCHERS', 50, '#FFFFFF', stroke=INK, sw=6), .2, (X(.5), Y(.1)))
    return S(sh, o, 'push', 1.05)
@b
def _w11(sh):
    t = wt(sh, 'seven')
    o = seascape(hz=Y(.3)) + foam_face(X(.4), Y(.5), 2.6, .75)
    o += f'<path d="M{X(.82)} {Y(.31)} V{Y(.69)}" stroke="{RED}" stroke-width="8"/>' + ''.join(f'<path d="M{X(.79)} {Y(.31) + k * (Y(.38) / 7)} H{X(.85)}" stroke="{RED}" stroke-width="5"/>' for k in range(8))
    o += G(stat_card(X(.5), Y(.14), '7 FEET TALL', 'EACH FACE, BY HIS MATH', RED, size=60), pop(t), (X(.5), Y(.14))); fx('ding', sh, t, .6)
    return S(sh, o, 'push', 1.05)
@b
def _w12(sh):
    o = fill_bg('#3A3430') + f'<rect x="-200" y="{Y(.62)}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>'
    o += f'<path d="M{X(.22)} {Y(.4)} H{X(.78)} L{X(.74)} {Y(.64)} H{X(.26)} Z" fill="#C9A96E" stroke="{INK}" stroke-width="{LW2}"/>' + caps(X(.5), Y(.52), 'DECK LOGS', 40, INK)
    o += slam_stamp(sh, X(.5), Y(.26), 'DESTROYED', wt(sh, 'Destroyed'), size=64)
    return S(sh, o, 'push', 1.06)
@b
def _w13(sh):
    o = fill_bg('#4A3324') + photo(X(.5), Y(.4), 520, 380, faces=True, rot=-2)
    o += g(X(.74), Y(.5), 1.2, f'<path d="M0 0 L80 90" stroke="#B8862E" stroke-width="14" stroke-linecap="round"/><path d="M-14 -16 L8 8" stroke="#2B2C30" stroke-width="20" stroke-linecap="round"/>', rot=0)
    return S(sh, o + slam_stamp(sh, X(.5), Y(.64), 'RETOUCHED', wt(sh, 'retouched'), size=64), 'push', 1.05)
@b
def _w15(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='point_r', talk=(ln['t0'], ln['t1']))
    o += popin(caps(X(.5), Y(.32), 'JAMES COURTNEY\nMICHAEL MEEHAN', 40, '#FFFFFF', stroke=INK, sw=5), wt(sh, 'Two'), (X(.5), Y(.32)))
    o += popin(sign(X(.5), Y(.13), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.13)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
