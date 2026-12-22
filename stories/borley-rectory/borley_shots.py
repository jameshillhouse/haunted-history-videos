"""Short: Borley Rectory (9:16). Legend framed as legend; the monk/nun story is never shown as violence.
Harry Price reuses the Brown Lady Short's look (generic cast + label). The SPR report is a generic document, no logos."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost')); sys.path.insert(0, os.path.join(_D, '..', 'lizzie-borden'))
from lizzie_shots import *
B.clear()

PRICE = dict(skin='white', suit='brown', hair='bald', hair_col='grey', glasses=True, tie='#2B2C30')   # same as the Brown Lady Short
MARIANNE = dict(skin='peach', suit=('#6E8A5A', '#587048'), hair='curly', hair_col='dark', tie=None, lapels=False, extras=pearls())
DAUGHTER = dict(skin='white', suit='cream', hair='bun', hair_col='brown', tie=None, lapels=False, extras=hicollar())
RESEARCHER = [dict(skin='white', suit='grey', hair='bald', hair_col='white', glasses=True, tie='#2F3D5C'),
              dict(skin='white', suit='navy', hair='bun', hair_col='grey', tie=None, lapels=False, extras=pearls()),
              dict(skin='white', suit='olive', hair='side', hair_col='dark', moustache='dark', tie='#C0392F')]
BRICK, BRICK_D = '#A8513C', '#8C3F2E'


def rectory(x, y, s=1, night=False, fire=False, kf_fire=None):
    win = '#F2D98B' if night else '#7E95A6'
    if fire: win = '#F59A3A'
    o = [f'<rect x="-230" y="-300" width="460" height="300" fill="{BRICK}" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<rect x="130" y="-300" width="100" height="300" fill="{BRICK_D}"/>',
         f'<path d="M-250 -300 L-120 -420 L10 -300 Z" fill="#4A3A36" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>',
         f'<path d="M-10 -300 L120 -420 L250 -300 Z" fill="#4A3A36" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>',
         f'<rect x="-160" y="-470" width="34" height="80" fill="{BRICK_D}" stroke="{INK}" stroke-width="3"/><rect x="150" y="-470" width="34" height="80" fill="{BRICK_D}" stroke="{INK}" stroke-width="3"/>']
    for yy in range(-286, -10, 20):
        o.append(f'<path d="M-230 {yy} H230" stroke="{BRICK_D}" stroke-width="1.4" opacity=".6"/>')
    for wx in (-190, -100, 60, 150):
        for wy in (-260, -150):
            o.append(f'<rect x="{wx}" y="{wy}" width="50" height="74" fill="{win}" stroke="#F2EEE4" stroke-width="6"/><rect x="{wx - 3}" y="{wy - 3}" width="56" height="80" fill="none" stroke="{INK}" stroke-width="2.4"/>')
    o.append(door(-30, -120, 60, 120, '#3E2A1D'))
    if fire:
        fl = ''.join(f'<path d="{blob(dx, -330 + dy, 70, 110, seed=i + 2, n=7, jit=.4)}" fill="{c}" opacity=".9"/>'
                     for i, (dx, dy, c) in enumerate(((-150, 0, '#E8632C'), (0, -40, '#F2A93B'), (140, 10, '#E8632C'), (-60, 40, '#F7D35C'), (80, 60, '#F7D35C'))))
        o.append(G(fl, kf_fire) if kf_fire else fl)
    return g(x, y, s, ''.join(o))


def countryside(night=False, dusk=False, hz=None):
    hz = hz or Y(.7)
    sky_c = '#1E2A44' if night else ('#E9A47E' if dusk else '#A9C9DA')
    o = fill_bg(sky_c) + (stars() + moon(X(.8), Y(.12)) if night else cloud(X(.25), Y(.12), .8))
    o += f'<path d="M-200 {hz - 60} Q{X(.4)} {hz - 120} {X(.7)} {hz - 70} T{W() + 200} {hz - 60} V{hz} H-200 Z" fill="{"#2A3550" if night else "#8FAE8C"}"/>'
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#2C3A3A" if night else "#7DA05E"}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    return o


def nun(x, y, s=1, op=.55):
    body = (f'<path d="M-44 0 C-50 -90 -40 -160 -30 -196 C-20 -246 20 -246 30 -196 C40 -160 50 -90 44 0 Z" fill="#3A3A44" stroke="#8E92A0" stroke-width="3"/>'
            f'<ellipse cx="0" cy="-200" rx="24" ry="28" fill="#EEF5F9" stroke="#8E92A0" stroke-width="2"/>')
    return f'<g transform="translate({x} {y}) scale({s})" opacity="{op}"><ellipse cx="0" cy="-110" rx="90" ry="160" fill="#BFE6FF" opacity=".2"/>{body}</g>'


def monk(x, y, s=1):
    return g(x, y, s, f'<path d="M-44 0 C-50 -90 -40 -160 -34 -190 C-24 -250 24 -250 34 -190 C40 -160 50 -90 44 0 Z" fill="#6B4A31" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M-18 -200 C-18 -236 18 -236 18 -200 Z" fill="#2A1E16"/>')


def scrawl(x, y, t, size=34, rot=-6):
    return text(x, y, t, size, "font-family:'Caveat',cursive;font-weight:400", '#3A3A3A', rot=rot)


def plaster_wall(night=False):
    o = fill_bg('#D9CFB8' if not night else '#8C8676') + f'<rect x="-200" y="{Y(.76)}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/><path d="M-200 {Y(.76)} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
    o += f'<path d="M{X(.1)} {Y(.2)} l30 40 l-10 30 M{X(.8)} {Y(.5)} l-20 30" stroke="#A89E86" stroke-width="2" fill="none"/>'
    return o


def book(x, y, s=1, t='THE MOST\nHAUNTED HOUSE\nIN ENGLAND'):
    return g(x, y, s, f'<rect x="-150" y="-210" width="300" height="420" rx="6" fill="#2F4A3A" stroke="{INK}" stroke-width="{LW2}"/>'
                      f'<rect x="-150" y="-210" width="22" height="420" fill="#243A2D" stroke="{INK}" stroke-width="2"/>'
                      + caps(10, -110, t, 30, GOLD) + g(10, 160, .28, rectory(0, 0, 1, True)) + caps(10, 186, 'H. PRICE, 1940', 20, '#F2EBD0'))


@b
def _b01(sh):
    t2 = wt(sh, 'Then')
    o = countryside(True) + rectory(X(.5), Y(.7) + 10, .72, True)
    o += popin(person(X(.5), FY + 120, P * 1.1, expr='surprised', look=-3, **PRICE), t2, (X(.5), FY))
    lens = f'<circle r="70" fill="#DCEFF7" stroke="{INK}" stroke-width="8" opacity=".85"/><path d="M50 50 L120 120" stroke="{INK}" stroke-width="18" stroke-linecap="round"/>'
    o += G(g(X(.66), Y(.52), 1, lens), [[0, {'o': 0}], [t2 + .4, {'o': 0, 'tx': 80}], [t2 + .8, {'o': 1, 'tx': 0}, 'o']])
    o += boxpop(sh, X(.5), Y(.14), 'MOST HAUNTED HOUSE\nIN ENGLAND?', 'most', fill=RED, size=36)
    return S(sh, o, 'push', 1.06)
@b
def _b02(sh): return t_place(sh, countryside() + rectory(X(.5), Y(.7) + 10, .75) + tree(X(.06), Y(.72), .9) + tree(X(.95), Y(.72), 1.0), 'Borley, Essex.')
@b
def _b03(sh):
    st, en, d = span(sh)
    o = countryside(True) + f'<rect x="-200" y="-200" width="{W() + 400}" height="{H() + 400}" fill="#0E1630" opacity=".25"/>'
    o += G(monk(X(.4), FY + 40, P * .9) + nun(X(.6), FY + 40, P * .9, op=.95), [[0, {'tx': -60}], [d, {'tx': 80}, 'l']])
    o += boxpop(sh, X(.5), Y(.14), 'THE LEGEND', 'Locals', fill='#6B4A7A', size=44)
    o += boxpop(sh, X(.5), Y(.26), 'IT ENDED BADLY', 'badly', fill='#5E6B78', size=36)
    return S(sh, o)
@b
def _b04(sh):
    o = countryside(dusk=True) + rectory(X(.85), Y(.7) + 10, .5)
    for i, x in enumerate((.12, .26, .4)):
        o += person(X(x), FY + 40, P * .75, expr='shocked', look=5, **dict(DAUGHTER, suit=['cream', 'pink', 'blue'][i]))
    o += G(nun(X(.7), FY + 30, P * .85), [[0, {'o': 0, 'tx': 40}], [.6, {'o': 1}], [span(sh)[2], {'tx': -40}, 'l']])
    o += popin(calendar(X(.5), Y(.16), '1900', w=220), wt(sh, '1900'), (X(.5), Y(.16))); fx('ding', sh, wt(sh, '1900'))
    return S(sh, o)
@b
def _b05(sh):
    o = stage(X(.5), Y(.62)) + G(person(X(.5), Y(.62), 1.8, expr='smug', arms='hold', **PRICE), fade(0, .35))
    o += popin(newspaper(X(.5), Y(.2), 400, 260, 'GHOST AT\nTHE RECTORY', '', '', rot=-3, masthead='A DAILY PAPER'), .2, (X(.5), Y(.2))); fx('paper', sh, .2)
    o += boxpop(sh, X(.26), Y(.38), '1929', '1929', size=44)
    o += label(sh, X(.7), Y(.4), 'Harry Price', (X(.56), Y(.44)), wt(sh, 'Harry'))
    return S(sh, o, 'push', 1.05)
@b
def _b06(sh):
    o = plaster_wall() + person(X(.72), FY + 40, P, expr='worried', look=-4, **MARIANNE)
    tw0 = wt(sh, 'Writing')
    for i, (x, y, r) in enumerate(((.12, .36, -8), (.2, .5, 5), (.1, .62, -3))):
        sc = f'<path d="M0 0 c20 -30 30 20 50 -6 s30 24 50 -4 s24 18 44 -10 s30 20 50 0" fill="none" stroke="#2A2A2A" stroke-width="5" stroke-linecap="round"/>'
        o += G(g(X(x), Y(y), 1.3, sc, rot=r), [[0, {'wipe': 0}], [tw0 + i * .4, {'wipe': 0}], [tw0 + i * .4 + .5, {'wipe': 1}, 'o']])
    o += label(sh, X(.5), Y(.2), 'Marianne Foyster', (X(.68), Y(.4)), wt(sh, 'Marianne'))
    o += boxpop(sh, X(.5), Y(.1), "1930s", 'thirties', size=40)
    return S(sh, o, 'push')
@b
def _b07(sh): return t_stat(sh, '2,000+', 'STRANGE EVENTS (PRICE)', countryside(True) + rectory(X(.5), Y(.7) + 10, .7, True), word='two', col=RED)
@b
def _b08(sh):
    tt = wt(sh, 'tipped')
    o = countryside(True) + rectory(X(.5), Y(.7) + 10, .75, True, fire=True, kf_fire=fade(tt + .2, .6))
    o += popin(lamp(X(.18), FY + 30), .1, (X(.18), FY - 60)); fx('boom', sh, tt + .2, .5)
    o += popin(calendar(X(.5), Y(.14), 'FEBRUARY 1939', w=240), wt(sh, 'February'), (X(.5), Y(.14)))
    return S(sh, o, 'push', 1.06)
@b
def _b09(sh):
    o = fill_bg('#4A3324') + popin(book(X(.5), Y(.44), 1.4), .15, (X(.5), Y(.44)))
    fx('paper', sh, .15)
    return S(sh, o, 'push', 1.05)
@b
def _b10(sh):
    o = wall_paper('#C9C2B0') + table(X(.5), FY - 40, 640)
    for i, x in enumerate((.24, .5, .76)):
        o += person(X(x), FY + 40, P * .85, expr='determined', arms='hold', **RESEARCHER[i])
    o += popin(document(X(.5), Y(.2), 320, 220, 'THE HAUNTING OF\nBORLEY RECTORY', 3, rot=-3), wt(sh, 'Society'), (X(.5), Y(.2)))
    o += boxpop(sh, X(.5), Y(.36), '1956', '1956', size=40)
    return S(sh, o, 'push')
@b
def _b11(sh):
    tt = wt(sh, 'deliberately')
    cx, cy = X(.5), Y(.42)
    o = fill_bg('#4A3324') + f'<g transform="rotate(-2 {cx} {cy})"><rect x="{cx - 260}" y="{cy - 330}" width="520" height="660" fill="#FBFAF6" stroke="{INK}" stroke-width="{LW2}"/>'
    o += caps(cx, cy - 280, 'THE REPORT, 1956', 34)
    o += G(f'<rect x="{cx - 230}" y="{cy - 70}" width="460" height="130" fill="#F7D35C" opacity=".6"/>', wipe(tt, .5))
    o += text(cx, cy - 150, 'Price presented a', 44, SCRIPT, INK) + text(cx, cy - 5, 'deliberately\ndistorted account', 54, SCRIPT, INK)
    o += text(cx, cy + 130, 'of the Borley affair\nin his books.', 44, SCRIPT, INK) + '</g>'
    return S(sh, o + slam_stamp(sh, X(.5), Y(.68), 'DISTORTED', tt + .6, size=60), 'push', 1.05, o=(cx, cy))
@b
def _b12(sh):
    o = plaster_wall() + person(X(.5), FY + 40, P * 1.15, expr='smug', look=-2, **MARIANNE)
    o += gbub(sh, X(.5), Y(.24), 'basically:\nThe wind. The guests.\nAnd, well... me.', tail=(X(.5), Y(.36)), t0=wt(sh, 'wind'), size=40)
    return S(sh, o, 'push')
@b
def _b14(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='shrug', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
