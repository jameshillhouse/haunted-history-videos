"""Short: Bachelor's Grove Cemetery and the 1991 'Madonna' photo (legend). The photo is described and redrawn as a cartoon, never reproduced."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from shotlib import *
import random

TEAM = [dict(skin='white', suit='navy', hair='side', hair_col='brown', tie=None, lapels=False),
        dict(skin='white', suit='olive', hair='long', hair_col='dark', tie=None, lapels=False),
        dict(skin='white', suit='brown', hair='curly', hair_col='blonde', glasses=True, tie=None, lapels=False),
        dict(skin='white', suit='grey', hair='bald', hair_col='grey', moustache='grey', tie=None, lapels=False)]
SKEPTIC = dict(skin='white', suit='teal', hair='swoop', hair_col='black', glasses=True, tie='#C0392F')
LADY = dict(skin=GHOST_SKIN, suit=('#F4FAFF', '#D6E6F0'), hair='long', hair_col='#E4ECF0', tie=None, lapels=False)


def headstone(x, y, s=1, rot=0, kind='round', col='#9A9C9E'):
    shape = {'round': '<path d="M-30 0 V-60 Q0 -96 30 -60 V0 Z"/>', 'flat': '<rect x="-34" y="-50" width="68" height="50"/>',
             'cross': '<path d="M-8 0 V-60 H-26 V-76 H-8 V-96 H8 V-76 H26 V-60 H8 V0 Z"/>'}[kind]
    shape = shape.replace('/>', f' fill="{col}" stroke="{INK}" stroke-width="3"/>')
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{shape}</g>'


def checker_stone(x, y, s=1):
    """A low square block with a checkered pattern carved in (the stone in the 1991 photo)."""
    sq = ''.join(f'<rect x="{-60 + i * 20}" y="{-70 + j * 20}" width="20" height="20" fill="{"#8E9092" if (i + j) % 2 else "#B4B6B8"}"/>' for i in range(6) for j in range(3))
    return g(x, y, s, f'<rect x="-66" y="-76" width="132" height="76" fill="#A6A8AA" stroke="{INK}" stroke-width="4"/>{sq}<rect x="-60" y="-70" width="120" height="60" fill="none" stroke="{INK}" stroke-width="2"/>')


def woods(night=False, hz=None):
    hz = hz or Y(.6)
    o = [fill_bg(NIGHT_SKY if night else '#BFD7C8')]
    if night: o += [stars(40), moon(X(.8), Y(.12))]
    rnd = random.Random(5)
    for i in range(9):
        o.append(tree(X(-.05 + i * .13) + rnd.uniform(-20, 20), hz + rnd.uniform(-10, 10), rnd.uniform(1.1, 1.5), '#3F6A3E', night))
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#26392C" if night else "#6E8F52"}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>')
    return ''.join(o)


def cemetery(night=False, toppled=False, vandal=False):
    hz = Y(.6)
    o = [woods(night, hz)]
    rnd = random.Random(11)
    for i in range(7):
        x = X(.08 + i * .14) + rnd.uniform(-14, 14); y = hz + 70 + (i % 2) * 70
        rot = rnd.choice((-70, 80, -85, 0)) if toppled and i % 2 == 0 else rnd.uniform(-6, 6)
        o.append(headstone(x, y + (20 if abs(rot) > 40 else 0), 1.1, rot, rnd.choice(('round', 'flat', 'cross'))))
    fence = ''.join(f'<path d="M{x} {hz + 230} V{hz + 150}" stroke="#2A2A2A" stroke-width="5"/>' for x in range(-20, int(W()) + 40, 34))
    o.append(fence + f'<path d="M-20 {hz + 165} H{W() + 20}" stroke="#2A2A2A" stroke-width="5"/>')
    if vandal:
        for i, (cx, cy) in enumerate(((X(.2), hz + 250), (X(.55), hz + 270), (X(.8), hz + 240))):
            o.append(g(cx, cy, 1, f'<rect x="-10" y="-24" width="20" height="30" rx="4" fill="{("#C0392F", "#3F9A50", "#D8A43A")[i]}" stroke="{INK}" stroke-width="2.4" transform="rotate(70)"/>'))
        o.append(f'<path d="M{X(.36)} {hz + 20} q20 -30 40 0 t40 0 t40 0" fill="none" stroke="#D0388A" stroke-width="7" stroke-linecap="round"/>')
    if night: o.append(overlay_dark(.2))
    return ''.join(o)


def camera(x, y, s=1):
    return g(x, y, s, f'<path d="M0 0 L-40 160 M0 0 L40 160 M0 0 V170" stroke="{INK}" stroke-width="6"/>'
                      f'<rect x="-60" y="-70" width="120" height="70" rx="8" fill="#2B2C30" stroke="{INK}" stroke-width="4"/>'
                      f'<circle cx="30" cy="-35" r="24" fill="#4A4D55" stroke="{INK}" stroke-width="4"/><circle cx="30" cy="-35" r="12" fill="#7FA6C9"/>'
                      f'<rect x="-50" y="-84" width="30" height="16" fill="#2B2C30" stroke="{INK}" stroke-width="3"/>')


def lady(x, y, s=1, op=.6, baby=False):
    ex = ('<ellipse cx="0" cy="-112" rx="30" ry="20" fill="#F4FAFF" stroke="#9FB8C8" stroke-width="3"/>' if baby else '')
    p = person(0, 0, 1, expr='neutral', look=4, stance='sit' if not baby else 'stand', arms='hold', extras=ex, **LADY)
    glow = '<ellipse cx="0" cy="-130" rx="95" ry="170" fill="#DFF3FF" opacity=".25"/>'
    return f'<g transform="translate({x} {y}) scale({s})" opacity="{op}">{glow}{p}</g>'


def boxw(sh, x, y, t, word, fill='#5E6B78', size=48):
    tt = wt(sh, word); fx('pop', sh, tt)
    return popin(price_box(x, y, t, fill=fill, size=size), tt, (x, y))


@b
def _g01(sh):
    o = woods() + checker_stone(X(.68), Y(.66), 1.4) + camera(X(.22), Y(.56), 1.1)
    o += boxw(sh, X(.5), Y(.14), '1991', '1991', '#5E6B78', 56)
    fx('click', sh, line(sh)['t1'] - .2, .8)
    return S(sh, o, 'push', 1.06, o=(X(.6), Y(.6)))


@b
def _g02(sh):
    t = wt(sh, 'woman')
    o = woods() + checker_stone(X(.5), Y(.66), 1.6) + G(lady(X(.5), Y(.66) - 22, 1.35, .7), fade(t, .6), (X(.5), Y(.5)))
    fx('ding', sh, t, .4)
    return S(sh, o, 'push', 1.1, o=(X(.5), Y(.5)))


@b
def _g03(sh): return t_place(sh, cemetery(), "Bachelor's Grove,\nnear Chicago.")


@b
def _g04(sh):
    o = cemetery() + person(X(.32), FY + 30, P * .9, skin='white', suit='brown', hair='side', hair_col='brown', beard='brown', hat='bowler', hat_col='#3A2A22', expr='sad', tie=None)
    o += person(X(.6), FY + 30, P * .85, skin='white', suit=('#5E4A6E', '#4A3A58'), hair='bun', hair_col='dark', expr='sad', tie=None, lapels=False)
    o += f'<rect x="-200" y="-200" width="{W() + 400}" height="{H() + 400}" fill="#C9A66B" opacity=".22"/>'
    o += boxw(sh, X(.5), Y(.14), '1800s', '1800s', '#7A5A3A', 56)
    return S(sh, o, 'push', 1.05)


@b
def _g05(sh):
    hz = Y(.6)
    o = woods() + f'<path d="M{X(.5) - 60} {hz} L{X(.5) - 260} {H() + 20} H{X(.5) + 260} L{X(.5) + 60} {hz} Z" fill="#8E8A82" stroke="{INK}" stroke-width="3"/>'
    o += f'<rect x="{X(.12)}" y="{Y(.62)}" width="16" height="120" fill="#5A5E66" stroke="{INK}" stroke-width="3"/><rect x="{X(.86)}" y="{Y(.62)}" width="16" height="120" fill="#5A5E66" stroke="{INK}" stroke-width="3"/>'
    chain = G(f'<path d="M{X(.12) + 8} {Y(.65)} Q{X(.5)} {Y(.71)} {X(.86) + 8} {Y(.65)}" fill="none" stroke="#3A3A3A" stroke-width="9" stroke-dasharray="14 6"/>', draw(wt(sh, 'chained'), .5))
    o += chain + popin(post_sign(X(.5), Y(.68), 'ROAD CLOSED', 30), wt(sh, 'chained') + .4, (X(.5), Y(.55)))
    fx('click', sh, wt(sh, 'chained'), .6)
    return S(sh, o, 'pull')


@b
def _g06(sh): return S(sh, cemetery(vandal=True), 'punch', o=(X(.5), Y(.7)))


@b
def _g07(sh):
    o = cemetery(toppled=True) + boxw(sh, X(.5), Y(.14), '1960s-70s', '1960s', RED, 54)
    fx('thud', sh, .3, .6)
    return S(sh, o, 'push', 1.06)


@b
def _g08(sh):
    st, en, d = span(sh)
    t = wt(sh, 'farmhouse')
    house = g(X(.5), Y(.6), .9, f'<rect x="-160" y="-180" width="320" height="180" fill="#E8E0CC" stroke="{INK}" stroke-width="4"/><path d="M-180 -180 L0 -290 L180 -180 Z" fill="#8A3A30" stroke="{INK}" stroke-width="4"/>'
                              f'<rect x="-30" y="-90" width="60" height="90" fill="#5A3A28" stroke="{INK}" stroke-width="3"/>'
                              + ''.join(f'<rect x="{wx}" y="-150" width="46" height="46" fill="#F2D98B" stroke="{INK}" stroke-width="3"/>' for wx in (-130, 84)))
    keys = [[0, {'o': 0}], [t, {'o': 0}], [t + .5, {'o': .85}], [t + 1.4, {'o': .85}], [min(d - .2, t + 2.1), {'o': 0}]]
    o = woods(night=True) + G(house, keys) + G(wtext(X(.5), Y(.14), 'locals say...', 52), type_cps(.2, 'locals say...', 16))
    return S(sh, o, 'push', 1.05)


@b
def _g09(sh):
    o = cemetery(night=True) + G(lady(X(.5), FY + 30, P * 1.15, .7, baby=True), fade(.2, .6), (X(.5), Y(.5)))
    return S(sh, o, 'push', 1.06)


@b
def _g10(sh):
    t = wt(sh, 'Ghost')
    o = cemetery()
    for i, (x, w) in enumerate(zip((.16, .38, .62, .84), TEAM)):
        o += person(X(x), FY + 40, P * .82, expr='determined', look=3, arms='hold', **w)
    o += boxw(sh, X(.5), Y(.12), 'AUG 10, 1991', 'August', '#5E6B78', 50)
    o += popin(sign(X(.5), Y(.24), 'GHOST RESEARCH\nSOCIETY', size=34, fill='#F2EEE4'), t, (X(.5), Y(.24)))
    return S(sh, o, 'pan')


@b
def _g11(sh):
    o = info_bg() + camera(X(.5), Y(.42), 3.0) + boxw(sh, X(.5), Y(.66), 'B&W INFRARED FILM', 'infrared', RED, 44)
    fx('click', sh, .4, .8)
    return S(sh, o, 'push', 1.06, o=(X(.5), Y(.4)))


@b
def _g12(sh):
    o = woods() + checker_stone(X(.5), Y(.48), 1.5)
    o += person(X(.24), FY + 40, P * .9, expr='neutral', look=4, arms='shrug', **TEAM[0]) + person(X(.76), FY + 40, P * .9, expr='neutral', look=-4, arms='shrug', flip=True, **TEAM[1])
    o += popin(caps(X(.5), Y(.18), 'NOBODY THERE', 56, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'nobody'), (X(.5), Y(.18)))
    return S(sh, o, 'push', 1.05)


def print_photo(cx, cy, w=500, h=600, rot=-3):
    cid = 'ph1'
    inner = (fill_bg('#BFC4BE') + ''.join(tree(cx + dx, cy + 40, 1.2, '#E9EEE8') for dx in (-200, -60, 90, 220))
             + f'<rect x="{cx - 300}" y="{cy + 40}" width="600" height="400" fill="#9EA69C"/>'
             + checker_stone(cx, cy + 210, 1.6) + lady(cx, cy + 178, 1.25, .55))
    return (f'<g transform="rotate({rot} {cx} {cy})"><rect x="{cx - w / 2 - 22}" y="{cy - h / 2 - 22}" width="{w + 44}" height="{h + 90}" fill="#FBFAF4" stroke="{INK}" stroke-width="4"/>'
            f'<clipPath id="{cid}"><rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{cid})">{inner}</g>'
            f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="2"/></g>')


@b
def _g13(sh):
    t = wt(sh, 'see-through')
    o = fill_bg('#4A3324') + G(print_photo(X(.5), Y(.4), 500, 560), slide(.1, 0, 300, .4), (X(.5), Y(.4)))
    o += popin(caps(X(.5), Y(.68), 'SEE-THROUGH?', 52, '#FFFFFF', stroke=INK, sw=6), t, (X(.5), Y(.68)))
    fx('paper', sh, .1, .8)
    return S(sh, o, 'push', 1.06, o=(X(.5), Y(.4)))


@b
def _g14(sh):
    o = room('#5E5A6E', WOOD, FY - 40) + person(X(.3), FY + 30, P, expr='shocked', look=4, arms='hold', **TEAM[2]) + person(X(.7), FY + 30, P, expr='shocked', look=-4, **TEAM[3])
    o += print_photo(X(.3) + 10, FY + 30 - 95 * P, 110, 130, -6).replace('ph1', 'ph2')
    o += gbub(sh, X(.5), Y(.2), 'basically:\nWho invited her?', (X(.68), FY + 30 - 250 * P), .2)
    return S(sh, o, 'push', 1.05)


@b
def _g15(sh): return t_news(sh, 'GHOST ON A GRAVE?', 'photo from Bachelor\'s Grove', word='printed')


@b
def _g16(sh):
    t = wt(sh, 'group')
    left = woods() + person(X(.25), FY, P * .8, expr='smug', look=4, arms='shrug', **SKEPTIC) + caps(X(.25), Y(.13), 'SKEPTICS', 34, '#FFFFFF', stroke=INK, sw=5)
    right = woods() + person(X(.75), FY, P * .8, expr='angry', look=-4, arms='cross', **TEAM[2]) + caps(X(.75), Y(.13), 'THE GROUP', 34, '#FFFFFF', stroke=INK, sw=5)
    o = panel(0, 0, W() / 2, H(), left) + panel(W() / 2, 0, W() / 2, H(), right) + jag_split(W() / 2)
    o += popin(bubble(X(.25), Y(.27), 'A real\nperson.', size=40), wt(sh, 'real'), (X(.25), Y(.27)))
    o += popin(bubble(X(.75), Y(.27), 'Nobody\ndressed\nlike that.', size=38), t + .3, (X(.75), Y(.27)))
    fx('whoosh', sh, t, .4)
    return S(sh, o, 'none')


@b
def _g17(sh):
    o = cemetery(night=True)
    for i, x in enumerate((.2, .45, .7)):
        beam = f'<path d="M{X(x) + 40} {FY - 80} L{X(x) + 260} {FY - 180} L{X(x) + 260} {FY - 20} Z" fill="#F7E6A0" opacity=".35"/>'
        o += beam + person(X(x), FY + 40, P * .8, expr='happy', look=4, arms='present', **TEAM[i])
    return S(sh, o, 'pan')


@b
def _g18(sh):
    o = host_wall() + host(X(.5), H() * 1.15, 2.6, expr='grin', arms='up', talk=(line(sh)['t0'], line(sh)['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)


def build(sh, meta):
    if meta.get('kind') == 'card': return t_card(sh, wrap(ltext(sh), 16))
    return B[sh['id']](sh)
