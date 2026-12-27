"""Short: The Haunted Toys R Us of Sunnyvale (9:16). Legend framing throughout.
No real logo or mascot: the shop sign only says TOYS. The ghost's death is never shown: an empty orchard only."""
import sys, os, random
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost'))
from greenbrier_shots import *
B.clear()

# ---------------------------------------------------------------- cast
def name_badge(): return '<rect x="12" y="-132" width="26" height="14" rx="2" fill="#FFFFFF" stroke="#161616" stroke-width="1.6"/>'
def vest(col='#3E6FA8'): return f'<path d="M-30 -146 L-8 -146 L-6 -60 L-34 -62 Z M30 -146 L8 -146 L6 -60 L34 -62 Z" fill="{col}" stroke="#161616" stroke-width="2.4"/>'
def collar_w(): return '<rect x="-8" y="-154" width="16" height="8" fill="#FFFFFF" stroke="#161616" stroke-width="1.6"/>'

LEWIS = dict(skin='white', suit='navy', hair='bun', hair_col='brown', tie=None, lapels=True, shirt='#F4F1EA', extras=name_badge())
WORKER = dict(skin='white', suit='grey', hair='swoop', hair_col='dark', tie=None, lapels=False, extras=vest() + name_badge())
WORKER2 = dict(skin='white', suit='grey', hair='long', hair_col='blonde', tie=None, lapels=False, extras=vest() + name_badge())
BROWNE = dict(skin='white', suit='maroon', hair='long', hair_col='blonde', tie=None, lapels=False, extras=pearls())
ELIZA = dict(skin='white', suit='pink', hair='bun', hair_col='dark', tie=None, lapels=False)
LAWYER = dict(skin='white', suit='black', hair='side', hair_col='dark', hat='top', tie='#2B2C30')


def johnny(x, y, s=1, expr='neutral', arms='down', op=.62, flip=False, look=0):
    """Johnny Johnson as the psychic described him: ranch hand and preacher. Pale and see-through, wide hat, white collar."""
    p = person(0, 0, 1, skin=GHOST_SKIN, suit=('#B8C8D8', '#9AAEC2'), hair='side', hair_col='#E4ECF0', hat='fedora', hat_col='#C9D6DE',
               tie=None, lapels=False, expr=expr, arms=arms, look=look, extras=collar_w())
    glow = '<ellipse cx="0" cy="-130" rx="95" ry="165" fill="#BFE6FF" opacity=".2"/>'
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})" opacity="{op}">{glow}{p}</g>'


# ---------------------------------------------------------------- props and places
def doll(x, y, s=1, col='#C66B86', rot=0):
    return g(x, y, s, f'<path d="M-16 0 L-12 -40 H12 L16 0 Z" fill="{col}" stroke="{INK}" stroke-width="2.4"/>'
                      f'<circle cx="0" cy="-54" r="15" fill="#F3CDA1" stroke="{INK}" stroke-width="2.4"/>'
                      f'<path d="M-16 -58 Q0 -78 16 -58 Q10 -68 0 -68 Q-10 -68 -16 -58 Z" fill="#8A3F2A" stroke="{INK}" stroke-width="1.6"/>'
                      f'<circle cx="-5" cy="-54" r="2" fill="{INK}"/><circle cx="5" cy="-54" r="2" fill="{INK}"/>', rot=rot)


def ball(x, y, r=26, col='#C0392F'):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x - r} {y} Q{x} {y - r * .5} {x + r} {y}" fill="none" stroke="#FFFFFF" stroke-width="4"/>')


def toybox(x, y, w=70, h=60, col='#3E6FA8'):
    return f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="2.6"/><rect x="{x - w / 2 + 10}" y="{y - h + 10}" width="{w - 20}" height="{h * .45}" fill="#DCE6F0" stroke="{INK}" stroke-width="1.6"/>'


def shelf_unit(x0, x1, y_top, rows=4, gap=150, seed=2, empty_row=None):
    rnd = random.Random(seed)
    cols = ['#C0392F', '#3E6FA8', '#3F9A50', '#D8A43A', '#6B4A7A', '#D9772E']
    o = [f'<rect x="{x0}" y="{y_top}" width="{x1 - x0}" height="{rows * gap + 20}" fill="#E9E4DA" stroke="{INK}" stroke-width="{LW2}"/>']
    for r in range(rows):
        sy = y_top + (r + 1) * gap
        if r != empty_row:
            x = x0 + 22
            while x < x1 - 60:
                k = rnd.random()
                if k < .4: o.append(doll(x + 18, sy - 2, 1.1, rnd.choice(cols)))
                elif k < .7: o.append(toybox(x + 34, sy - 2, 62, rnd.uniform(60, 100), rnd.choice(cols)))
                else: o.append(ball(x + 26, sy - 28, 24, rnd.choice(cols)))
                x += rnd.uniform(70, 90)
        o.append(f'<rect x="{x0}" y="{sy}" width="{x1 - x0}" height="14" fill="#B9B2A4" stroke="{INK}" stroke-width="2.4"/>')
    return ''.join(o)


def aisle(night=False):
    wall = '#6E7A8A' if night else '#D8DCE2'
    o = fill_bg(wall) + f'<rect x="-200" y="{Y(.78)}" width="{W() + 400}" height="{H()}" fill="{"#4A505A" if night else "#C9C2B4"}"/><path d="M-200 {Y(.78)} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += ''.join(f'<rect x="{x}" y="{Y(.04)}" width="120" height="14" rx="4" fill="#FFFFFF" stroke="{INK}" stroke-width="2" opacity="{.4 if night else 1}"/>' for x in (60, 300, 540))
    o += shelf_unit(-30, X(.36), Y(.14), 4, 150, 3) + shelf_unit(X(.64), W() + 30, Y(.14), 4, 150, 7)
    o += sign(X(.5), Y(.12), 'AISLE 15', size=26, fill='#F2C230')
    if night: o += overlay_dark(.35)
    return o


def store_front(night=False, label='TOYS', col='#C0392F', sub=None):
    hz = Y(.66)
    o = [fill_bg(NIGHT_SKY if night else '#A9D3EA')]
    if night: o += [stars(40), moon(X(.84), Y(.12), 30)]
    else: o += [cloud(X(.2), Y(.12), .8), cloud(X(.74), Y(.18), .6)]
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#8E8A84"/>')
    o += [f'<path d="M{x} {Y(.76)} h60" stroke="#F4F1EA" stroke-width="6"/>' for x in range(-20, int(W()), 130)]
    o.append(f'<rect x="{X(.04)}" y="{hz - 300}" width="{X(.92)}" height="300" fill="#E2DACB" stroke="{INK}" stroke-width="{LW2}"/>')
    o.append(f'<rect x="{X(.04)}" y="{hz - 300}" width="{X(.92)}" height="40" fill="#B9C3C9" stroke="{INK}" stroke-width="{LW2}"/>')
    o.append(f'<rect x="{X(.36)}" y="{hz - 140}" width="{X(.28)}" height="140" fill="#8FA6B6" stroke="{INK}" stroke-width="{LW2}"/><path d="M{X(.5)} {hz - 140} V{hz}" stroke="{INK}" stroke-width="3"/>')
    for wx in (X(.1), X(.72)):
        o.append(f'<rect x="{wx}" y="{hz - 150}" width="{X(.18)}" height="90" fill="{"#F2D98B" if night else "#8FA6B6"}" stroke="{INK}" stroke-width="3"/>')
    o.append(sign(X(.5), hz - 210, label, size=64, fill=col, col='#FFFFFF'))
    if sub: o.append(caps(X(.5), hz - 160, sub, 24))
    o.append(f'<path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>')
    if night: o.append(overlay_dark(.2))
    return ''.join(o)


def orchard(dusk=True):
    hz = Y(.6)
    o = [fill_bg('#E7A97E' if dusk else '#A9D3EA'), f'<circle cx="{X(.7)}" cy="{Y(.36)}" r="60" fill="#F7D35C" opacity=".8"/>',
         f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#9A8A5A"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>']
    for r, (yy, s) in enumerate(((hz + 10, .55), (hz + 90, .8), (hz + 220, 1.15))):
        for i in range(5):
            o.append(tree(X(-.05 + i * .27 + (.13 if r % 2 else 0)), yy, s, col='#6F7F3E'))
    o.append(overlay_dark(.18))
    return ''.join(o)


def ledger(cx, cy, w=520, h=640):
    o = [f'<rect x="{cx - w / 2 - 14}" y="{cy - h / 2 - 10}" width="{w + 28}" height="{h + 20}" rx="8" fill="#5A3C29" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="#F4ECD8" stroke="{INK}" stroke-width="2.4"/>',
         caps(cx, cy - h / 2 + 40, 'CENSUS: SANTA CLARA CO.', 28)]
    names = ['Murphy', 'Anderson', 'Nelson', 'Larsen', 'Olsen', 'Peterson', 'Carlson', 'Hansen', 'Swanson', 'Lund']
    for i, n in enumerate(names):
        yy = cy - h / 2 + 100 + i * 50
        o.append(text(cx - w / 2 + 30, yy, n, 30, SCRIPT, '#3A3A3A', 'start') + f'<path d="M{cx} {yy + 14} H{cx + w / 2 - 30}" stroke="#9A9A9A" stroke-width="2"/>')
    return ''.join(o)


def photo(cx, cy, w, h, figure=True, lab=''):
    inner = f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="#2E2A3A"/>'
    inner += f'<rect x="{cx - w / 2}" y="{cy + h * .15}" width="{w}" height="{h * .35}" fill="#3E3A4A"/>'
    inner += ''.join(f'<rect x="{cx - w / 2 + 14 + i * 46}" y="{cy - h / 2 + 30}" width="30" height="{h * .5}" fill="#4A4658"/>' for i in range(int(w / 46)))
    if figure: inner += f'<g opacity=".55"><ellipse cx="{cx + w * .1}" cy="{cy - h * .02}" rx="{w * .1}" ry="{h * .3}" fill="#D8E4EE"/><circle cx="{cx + w * .1}" cy="{cy - h * .34}" r="{w * .08}" fill="#D8E4EE"/></g>'
    return portrait(cx - w / 2 - 16, cy - h / 2 - 16, w + 32, h + 32, inner) + (caps(cx, cy + h / 2 + 50, lab, 30, '#FFFFFF') if lab else '')


# ================================================================= builders
@b
def _h01(sh):
    t2 = wt(sh, 'Then')
    o = aisle(night=True) + G(johnny(X(.5), FY + 10, P * .95, expr='smug', arms='hips', op=.6), fade(.3, .5))
    o += popin(doll(X(.24), Y(.5), 1.6, rot=-30), .2, (X(.24), Y(.5))) + popin(ball(X(.78), Y(.66), 34), .5, (X(.78), Y(.66)))
    o += G(f'<rect x="-200" y="-200" width="{W() + 400}" height="{H() + 400}" fill="#000" opacity=".45"/>' + ledger(X(.5), Y(.42), 440, 560)
           + stamp(X(.5), Y(.46), 'NO RECORD', size=64), fade(t2, .3))
    fx('whoosh', sh, 0, .4)
    return S(sh, o, 'push', 1.06)
@b
def _h02(sh): return t_place(sh, store_front(), 'Sunnyvale, California. 1970.')
@b
def _h03(sh):
    st, en, d = span(sh)
    tt = wt(sh, 'old')
    ranch = mountains(hz=Y(.64)) + fence(Y(.7)) + farmhouse(X(.5), Y(.62), .75)
    o = store_front() + G(ranch, [[0, {'o': 0}], [tt - .2, {'o': 0}], [tt + .3, {'o': .92}]])
    o += boxpop(sh, X(.5), Y(.16), '130 EL CAMINO REAL', 'one', fill='#5E6B78', size=40)
    o += G(caps(X(.5), Y(.26), 'MURPHY RANCH', 40, '#FFFFFF'), pop(tt + .3), (X(.5), Y(.26)))
    return S(sh, o, 'push', 1.05)
@b
def _h04(sh):
    t1, t2 = wt(sh, 'dolls'), wt(sh, 'balls')
    o = aisle()
    for i, (x, y, r) in enumerate(((X(.2), Y(.32), -40), (X(.8), Y(.28), 35), (X(.3), Y(.5), 60))):
        o += G(doll(x, y, 1.7, ['#C66B86', '#3E6FA8', '#3F9A50'][i], r), [[0, {'o': 0}], [t1 + i * .15, {'o': 0, 'tx': (-80 if x < X(.5) else 80), 'ty': -40}], [t1 + i * .15 + .5, {'o': 1, 'tx': 0, 'ty': 0}, 'o']])
        fx('whoosh', sh, t1 + i * .15, .3)
    for i in range(3):
        k = [[0, {'tx': -400, 'ty': 0}], [t2 + i * .2, {'tx': -400, 'ty': 0}]] + [[t2 + i * .2 + j * .25, {'tx': -400 + j * 130, 'ty': (-90 if j % 2 else 0)}, 'o'] for j in range(1, 8)]
        o += G(ball(X(.2), Y(.75) - 30 - i * 10, 30, ['#C0392F', '#D8A43A', '#3E6FA8'][i]), k)
        fx('thud', sh, t2 + i * .2 + .3, .25)
    return S(sh, o, 'push', 1.05)
@b
def _h05(sh):
    tt = wt(sh, 'whispered')
    o = fill_bg('#8E9196') + shelf_unit(-30, W() + 30, Y(.12), 4, 150, 11, empty_row=1) + f'<rect x="-200" y="{Y(.78)}" width="{W() + 400}" height="{H()}" fill="#6E6A64"/>'
    o += person(X(.5), FY + 60, P * 1.1, expr='surprised', look=-6, arms='hold', **WORKER2) + toybox(X(.5) + 4, FY - 10, 150, 100, '#D9772E')
    o += G(''.join(f'<path d="M{X(.12) + i * 22} {Y(.36) - i * 30} q30 -20 60 0" fill="none" stroke="#FFFFFF" stroke-width="4" opacity=".8"/>' for i in range(3))
           + wtext(X(.3), Y(.24), '...psst...', 60), fade(tt, .4))
    return S(sh, o, 'push', 1.07)
@b
def _h06(sh):
    o = t_close(sh, dict(LEWIS, expr='neutral'), wrap(ltext(sh), 16), True, aisle(), side=1)
    lab = label_arrow(X(.3), Y(.67), 'Stephanie Lewis,\nstore director', (X(.4), Y(.585)), 38, kf=type_cps(.2, 'Stephanie Lewis, store director', 20))
    return _with(o, lab)
def _with(scene_html, extra_svg):
    """Insert an extra full-frame SVG layer into a built scene (on top, outside the camera)."""
    i = scene_html.rfind('</div></div>')
    return scene_html[:i] + '</div>' + frame_svg(extra_svg) + '</div>'
@b
def _h07(sh):
    o = aisle(night=True) + f'<ellipse cx="{X(.5)}" cy="{FY + 10}" rx="300" ry="70" fill="#000" opacity=".25"/>'
    for i, (x, fl) in enumerate(((X(.18), False), (X(.82), True))):
        o += person(x, FY + 40, P * .85, expr='worried', flip=fl, **(WORKER if i else WORKER2))
    o += candle(X(.5), FY + 20, 1.6) + person(X(.5), FY - 40, P * .95, expr='closed', arms='up', **BROWNE)
    o += label(sh, X(.5), Y(.16), 'Sylvia Browne, psychic', (X(.5), Y(.33)), wt(sh, 'Sylvia'))
    o += boxpop(sh, X(.5), Y(.86), '1978', '1978', fill='#6B4A7A', size=56)
    return S(sh, o, 'push', 1.06)
@b
def _h08(sh):
    o = orchard(dusk=False) + G(johnny(X(.5), FY + 30, P * 1.2, expr='neutral', arms='hips', op=.7), fade(.1, .5))
    o += label(sh, X(.5), Y(.14), 'Johnny Johnson (she said)', (X(.5), Y(.36)), wt(sh, 'Johnny'))
    o += boxpop(sh, X(.5), Y(.82), '1880s', '1880s', fill='#5E6B78', size=56)
    return S(sh, o, 'push', 1.06)
@b
def _h09(sh):
    o = orchard(dusk=False) + johnny(X(.26), FY + 40, P, expr='sad', look=6, op=.7)
    o += person(X(.62), FY + 40, P * .92, expr='happy', flip=True, look=-4, **ELIZA) + person(X(.84), FY + 40, P * .95, expr='smug', flip=True, **LAWYER)
    o += label(sh, X(.62), Y(.82), 'Elizabeth', (X(.62), Y(.68)), wt(sh, 'Elizabeth'))
    o += gbub(sh, X(.5), Y(.18), 'basically:\nShe picked the lawyer.', tail=(X(.3), Y(.36)), t0=wt(sh, 'She'), size=42)
    return S(sh, o, 'push')
@b
def _h10(sh): return S(sh, orchard(dusk=True), 'push', 1.08)
@b
def _h11(sh):
    o = fill_bg('#1E2230') + johnny(X(.5), FY + 60, P * 1.15, expr='angry', arms='cross', op=.7)
    for i, wd in enumerate(('STUBBORN', 'ORNERY', 'ARGUMENTATIVE')):
        o += boxpop(sh, X(.5), Y(.12 + i * .1), wd, wd.lower(), fill=['#5E6B78', '#6B4A7A', RED][i], size=44)
    o += G(text(X(.5), Y(.43), '(her words)', 34, SCRIPT, '#FFFFFF'), fade(wt(sh, 'argumentative') + .3, .3))
    return S(sh, o, 'push', 1.05)
@b
def _h12(sh):
    t1, t2 = wt(sh, 'infrared'), wt(sh, 'Film')
    o = fill_bg('#4A3324')
    o += popin(photo(X(.5), Y(.26), 440, 300, True, 'INFRARED'), t1, (X(.5), Y(.26)))
    o += popin(photo(X(.5), Y(.6), 440, 300, False, 'SAME MOMENT'), t2, (X(.5), Y(.6)))
    fx('paper', sh, t1, .5); fx('paper', sh, t2, .5)
    return S(sh, o, 'push', 1.04)
@b
def _h13(sh):
    o = fill_bg('#4A3324') + ledger(X(.5), Y(.42), 520, 640) + slam_stamp(sh, X(.5), Y(.46), 'NO RECORD', wt(sh, 'No'), size=68)
    o += boxpop(sh, X(.5), Y(.1), 'JOHNNY JOHNSON?', 'census', fill='#5E6B78', size=40)
    return S(sh, o, 'push', 1.06, o=(X(.5), Y(.42)))
@b
def _h14(sh): return t_close(sh, dict(LEWIS, expr='grin'), wrap(ltext(sh), 16), True, aisle(), side=1)
@b
def _h15(sh):
    st, en, d = span(sh)
    tt = wt(sh, 'outdoor')
    o = store_front() + G(store_front(label='OUTDOOR GEAR', col='#3F9A50'), [[0, {'o': 0}], [tt - .05, {'o': 0}], [tt, {'o': 1}, 'h']])
    o += boxpop(sh, X(.5), Y(.84), 'CLOSED 2018', '2018', fill=RED, size=50)
    return S(sh, o, 'push', 1.05)
@b
def _h17(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='shrug', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
