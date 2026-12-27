"""Short: The Bodie Curse (9:16). The curse is legend; letters are quoted from visitors as published.
No deaths shown or mentioned; the 1932 fire is flames on empty buildings only."""
import sys, os, random
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost'))
from greenbrier_shots import *
B.clear()

# ---------------------------------------------------------------- cast
def ranger_hat():
    return ('<path d="M-60 -226 Q0 -238 60 -226 L50 -214 H-50 Z" fill="#8A6A3A" stroke="#161616" stroke-width="3"/>'
            '<path d="M-30 -226 L-16 -268 Q0 -276 16 -268 L30 -226 Z" fill="#8A6A3A" stroke="#161616" stroke-width="3"/><path d="M-12 -264 L0 -240 L12 -264" fill="none" stroke="#161616" stroke-width="2"/>')
def ranger_badge(): return f'<circle cx="20" cy="-126" r="8" fill="{GOLD}" stroke="#161616" stroke-width="1.6"/>'
def preacher_collar(): return '<rect x="-8" y="-154" width="16" height="8" fill="#FFFFFF" stroke="#161616" stroke-width="1.6"/>'
def backpack(): return '<rect x="34" y="-150" width="22" height="70" rx="8" fill="#D9772E" stroke="#161616" stroke-width="2.4"/>'

RANGER = dict(skin='white', suit=('#6E7A4A', '#58623A'), hair='side', hair_col='brown', tie=None, lapels=False, extras=ranger_badge() + ranger_hat())
MINER = dict(skin='white', suit='brown', hair='none', hat='fedora', hat_col='#6B4A2E', beard='brown', tie=None, lapels=False)
PREACHER = dict(skin='white', suit='black', hair='side', hair_col='grey', moustache='grey', tie=None, lapels=False, extras=preacher_collar())
TOURIST = dict(skin='white', suit='teal', hair='swoop', hair_col='brown', hat='cap', hat_col='#C0392F', tie=None, lapels=False, extras=backpack())
LINDA = dict(skin='white', suit='pink', hair='curly', hair_col='grey', glasses=True, tie=None, lapels=False)
CARISSA = dict(skin='white', suit='blue', hair='long', hair_col='blonde', tie=None, lapels=False)
HUSBAND = dict(skin='white', suit='green', hair='buzz', hair_col='dark', beard='dark', tie=None, lapels=False)
TOWNS = [dict(skin='white', suit=k, hat=h, hair='none', tie=None) for k, h in (('brown', 'bowler'), ('black', 'top'), ('olive', 'fedora'), ('maroon', None))]


# ---------------------------------------------------------------- places and props
def facade(x, y, w, h, col, label=None, burnt=False, weathered=False):
    c = '#6B5A4A' if weathered else col
    o = (f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="{LW2}"/>'
         f'<rect x="{x - w / 2 - 6}" y="{y - h - 50}" width="{w + 12}" height="54" fill="{c}" stroke="{INK}" stroke-width="{LW2}"/>'
         + ''.join(f'<path d="M{x - w / 2} {yy} H{x + w / 2}" stroke="#00000022" stroke-width="2"/>' for yy in range(int(y - h + 14), int(y), 16))
         + f'<rect x="{x - 26}" y="{y - 100}" width="52" height="100" fill="#3A2A20" stroke="{INK}" stroke-width="3"/>'
         + f'<rect x="{x - w / 2 + 14}" y="{y - h + 30}" width="{w * .28}" height="60" fill="{"#2E2A26" if weathered else "#8FA6B6"}" stroke="{INK}" stroke-width="3"/>'
         + f'<rect x="{x + w / 2 - 14 - w * .28}" y="{y - h + 30}" width="{w * .28}" height="60" fill="{"#2E2A26" if weathered else "#8FA6B6"}" stroke="{INK}" stroke-width="3"/>')
    if weathered: o += f'<path d="M{x + w * .2} {y - h + 30} l{w * .28} 60 M{x - w / 2 + 14} {y - h + 30} l{w * .28} 60" stroke="#2E2A26" stroke-width="4"/>'
    if label: o += caps(x, y - h - 22, label, 26, '#F2EBDD' if not weathered else '#CFC6B6')
    return o


def flames(x, y, s=1, kf=None):
    f = (f'<path d="M-60 0 Q-70 -80 -30 -120 Q-30 -70 0 -160 Q20 -90 40 -130 Q70 -70 60 0 Z" fill="#E8772E" stroke="{INK}" stroke-width="3"/>'
         f'<path d="M-30 0 Q-36 -50 -10 -80 Q0 -50 16 -96 Q40 -50 30 0 Z" fill="#F7D35C"/>')
    return G(g(x, y, s, f), kf or wiggle(0, 6, 3, .25, 'r'), (x, y))


def main_street(night=False, weathered=False, crowd_=False, fire=None):
    hz = Y(.62)
    o = [fill_bg(NIGHT_SKY if night else ('#C9D3DA' if weathered else '#A9D3EA'))]
    o.append(f'<path d="M-200 {hz - 200} L{X(.2)} {hz - 300} L{X(.5)} {hz - 220} L{X(.8)} {hz - 310} L{W() + 200} {hz - 210} V{hz} H-200 Z" fill="#B7A68A" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#B9A27E"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>')
    cols = ['#9C5A3A', '#C9A24A', '#7A8A99', '#A8343A', '#6E8A5A']
    labs = ['SALOON', 'BANK', 'HOTEL', 'SALOON', 'GENERAL STORE'] if not weathered else [None] * 5
    for i, x in enumerate((X(.06), X(.3), X(.54), X(.78), X(1.02))):
        o.append(facade(x, hz + 4, 170, 230 + (i % 2) * 40, cols[i], labs[i] if i != 4 else None, weathered=weathered))
    if fire:
        o += [flames(x, hz + 4 - 90, 1.6, fire) for x in (X(.06), X(.3), X(.54), X(.78))]
    if crowd_: o.append(crowd(-40, W() + 40, Y(.8), 3, 1.0, seed=4, hats=.6))
    if night: o.append(overlay_dark(.2))
    return ''.join(o)


def rock(x, y, s=1, col='#9A9088'):
    return g(x, y, s, f'<path d="{blob(0, 0, 22, 16, seed=int(x) % 31 + 1, n=8, jit=.2)}" fill="{col}" stroke="{INK}" stroke-width="2.6"/>')


def nail(x, y, s=1, rot=0): return g(x, y, s, f'<rect x="-4" y="-34" width="8" height="40" fill="#7A5A3A" stroke="{INK}" stroke-width="2"/><rect x="-10" y="-40" width="20" height="8" fill="#7A5A3A" stroke="{INK}" stroke-width="2"/>', rot=rot)
def bottle(x, y, s=1, col='#6B4A2E'): return g(x, y, s, f'<path d="M-16 0 V-50 Q-16 -62 -6 -66 V-84 H6 V-66 Q16 -62 16 -50 V0 Z" fill="{col}" stroke="{INK}" stroke-width="2.6" opacity=".9"/>')
def glass(x, y, s=1, col='#6BA87A'): return g(x, y, s, f'<path d="M-20 0 L-8 -26 L18 -18 L12 6 Z" fill="{col}" stroke="{INK}" stroke-width="2.4" opacity=".85"/>')


def letter(cx, cy, w=300, h=200, rot=0, txt=None, size=26):
    o = f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="#FBFAF6" stroke="{INK}" stroke-width="3"/>'
    if txt: o += text(cx - w / 2 + 18, cy - h / 2 + 40, txt, size, SCRIPT, INK, 'start', lh=1.2)
    else: o += ''.join(f'<path d="M{cx - w / 2 + 20} {cy - h / 2 + 34 + i * 26} H{cx + w / 2 - 20 - (50 if i % 3 == 2 else 0)}" stroke="#777" stroke-width="2.4"/>' for i in range(int((h - 40) / 26)))
    return f'<g transform="rotate({rot} {cx} {cy})">{o}</g>'


def envelope(cx, cy, s=1, rot=0):
    return g(cx, cy, s, f'<rect x="-70" y="-44" width="140" height="88" fill="#F2E6C4" stroke="{INK}" stroke-width="3"/><path d="M-70 -44 L0 8 L70 -44" fill="none" stroke="{INK}" stroke-width="2.6"/>'
                        f'<rect x="38" y="-36" width="22" height="26" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>', rot=rot)


def ranger_office():
    return (room('#D9CBA8', WOOD, Y(.74), wainscot=Y(.5)) + window(X(.08), Y(.14), 260, 200, 'sky')
            + sign(X(.74), Y(.2), 'BODIE\nSTATE HISTORIC PARK', size=26, fill='#6E7A4A', col='#F2EBDD'))


def museum_case(cx, cy, w=560, h=420, t=None):
    o = [f'<rect x="{cx - w / 2 - 16}" y="{cy - h / 2 - 16}" width="{w + 32}" height="{h + 32}" fill="{WOOD_D}" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="#3A3E45"/>']
    items = [letter(cx - 150, cy - 90, 200, 140, -4), letter(cx + 120, cy - 100, 200, 140, 5), letter(cx - 20, cy + 30, 220, 150, -2),
             rock(cx - 200, cy + 150, 1.6), nail(cx - 90, cy + 170, 1.6, 70), bottle(cx + 120, cy + 180, 1.4), glass(cx + 210, cy + 160, 1.6), glass(cx + 40, cy + 170, 1.3, '#6B7FC0')]
    o.append(''.join(items) if t is None else ''.join(popin(it, t + i * .15, (cx, cy)) for i, it in enumerate(items)))
    o.append(f'<path d="M{cx - w / 2 + 40} {cy + h / 2} L{cx - w / 2 + 200} {cy - h / 2} M{cx} {cy + h / 2} L{cx + 160} {cy - h / 2}" stroke="#FFFFFF" stroke-width="14" opacity=".14"/>')
    o.append(f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="3"/>')
    return ''.join(o)


def storm_cloud(cx, cy, s=1):
    return g(cx, cy, s, f'<path d="M-90 20 Q-100 -20 -56 -24 Q-48 -64 -6 -54 Q20 -80 54 -50 Q100 -50 96 -6 Q106 22 70 24 H-70 Q-96 24 -90 20 Z" fill="#5E6470" stroke="{INK}" stroke-width="3"/>'
                        f'<path d="M-20 26 L-34 62 L-14 60 L-26 96" fill="none" stroke="#F7D35C" stroke-width="6" stroke-linejoin="round"/>')


# ================================================================= builders
@b
def _h01(sh):
    tt = wt(sh, 'apologies')
    o = ranger_office() + person(X(.5), FY + 30, P, expr='surprised', arms='hold', **RANGER) + desk(X(.5), FY - 70, 640, 400)
    for i in range(9):
        it = [rock, nail, glass, rock, bottle, rock, glass, nail, rock][i]
        o += G(it(X(.2) + i * 55, FY - 72, 1.2), [[0, {'o': 0, 'ty': -300}], [.15 + i * .12, {'o': 0, 'ty': -300}], [.2 + i * .12, {'o': 1}], [.55 + i * .12, {'ty': 0}, 'b']])
        fx('thud', sh, .5 + i * .12, .2)
    for i in range(3): o += popin(envelope(X(.22) + i * 200, Y(.16), 1.1, (-8, 4, 10)[i]), tt + i * .15, (X(.22) + i * 200, Y(.16)))
    return S(sh, o, 'push', 1.06)
@b
def _h02(sh):
    o = mountains(hz=Y(.64)) + f'<path d="M-200 {Y(.68)} Q{X(.5)} {Y(.66)} {W() + 200} {Y(.7)}" stroke="#6FA8E0" stroke-width="30" fill="none"/>'
    o += person(X(.5), FY + 30, P, expr='happy', arms='hold', **MINER) + g(X(.5), FY - 150, 1, f'<ellipse cx="0" cy="0" rx="70" ry="18" fill="#7A7A7A" stroke="{INK}" stroke-width="3"/>' + ''.join(f'<circle cx="{dx}" cy="-4" r="5" fill="{GOLD}"/>' for dx in (-20, 0, 18)))
    return t_place(sh, o, 'Bodie, California. 1859.')
@b
def _h03(sh):
    o = mountains(snow=True, hz=Y(.64)) + ''.join(f'<circle cx="{random.Random(i).uniform(0, W()):.0f}" cy="{random.Random(i + 99).uniform(0, H() * .7):.0f}" r="5" fill="#FFF"/>' for i in range(60))
    o += g(X(.5), Y(.72), 1.4, _hat_only())
    o += label(sh, X(.5), Y(.42), 'W. S. Bodey', (X(.5), Y(.64)), wt(sh, 'Bodey'))
    return S(sh, o, 'push', 1.08, o=(X(.5), Y(.7)))
def _hat_only():
    return (f'<path d="M-34 -10 C-36 -46 -20 -52 0 -42 C20 -52 36 -46 34 -10 Z" fill="#6B4A2E" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="0" cy="-10" rx="60" ry="12" fill="#6B4A2E" stroke="{INK}" stroke-width="3"/><path d="M-90 4 Q0 -14 90 4" stroke="#FFFFFF" stroke-width="12" fill="none"/>')
@b
def _h04(sh):
    o = main_street(crowd_=True)
    o += boxpop(sh, X(.5), Y(.14), 'ABOUT 10,000 PEOPLE', '10', fill='#5E6B78', size=44)
    o += boxpop(sh, X(.5), Y(.24), '65 SALOONS', '65', fill=RED, size=50)
    o += boxpop(sh, X(.8), Y(.34), '1879', '1879', fill='#6B4A7A', size=40)
    return S(sh, o, 'pan')
@b
def _h05(sh):
    ln = sh['lines'][1]
    hx, hy, s_ = X(.5), Y(.52), 3.0
    o = fill_bg('#5A3C2A') + bookshelf(-20, Y(.1), 220, Y(.6), 4) + person(hx, feet_for(hy, s_), s_, expr='angry', talk=(ln['t0'], ln['t1']), **PREACHER)
    o += f'<rect x="{X(.12)}" y="{Y(.7)}" width="{X(.76)}" height="{Y(.3)}" fill="{WOOD}" stroke="{INK}" stroke-width="{LW2}"/>'
    o += G(say(X(.5), Y(.2), 'A sea of sin, lashed\nby the tempests of\nlust and passion.', 52, to=(X(.5), Y(.34))), appear(ln['t0']))
    o += label(sh, X(.5), Y(.71), 'Rev. F. M. Warrington, 1881', (X(.62), Y(.64)), .3)
    return S(sh, o, 'push', 1.05, o=(hx, hy))
@b
def _h06(sh):
    tt = wt(sh, 'fire')
    o = main_street(weathered=True, fire=[[0, {'o': 0}], [tt, {'o': 0}], [tt + .3, {'o': 1}]] + [[tt + .3 + k * .12, {'r': (3 if k % 2 else -3)}, 'io'] for k in range(1, 30)])
    o += boxpop(sh, X(.5), Y(.14), '1932', '1932', fill='#6B4A7A', size=50) + boxpop(sh, X(.5), Y(.26), '95% OF BUILDINGS', '95', fill=RED, size=46)
    fx('whoosh', sh, tt, .5)
    return S(sh, o, 'push', 1.05)
@b
def _h07(sh):
    st, en, d = span(sh)
    tw_ = G(g(X(.1), Y(.74), 1, f'<circle r="40" fill="none" stroke="#8A6A3A" stroke-width="5"/><circle r="26" fill="none" stroke="#8A6A3A" stroke-width="4"/><path d="M-36 -10 L30 20 M-20 30 L24 -30" stroke="#8A6A3A" stroke-width="4"/>'),
            [[0, {'tx': -100, 'r': 0}], [d, {'tx': X(.9), 'r': 720}, 'l']], (X(.1), Y(.74)))
    o = main_street(weathered=True) + tw_ + boxpop(sh, X(.5), Y(.16), 'LATE 1940s', 'late', fill='#5E6B78', size=46)
    return S(sh, o, 'pan')
@b
def _h08(sh):
    o = main_street(weathered=True) + post_sign(X(.5), Y(.74), 'BODIE\nSTATE HISTORIC PARK', 30)
    o += boxpop(sh, X(.5), Y(.14), '1962', '1962', fill='#6E7A4A', size=50)
    o += G(caps(X(.5), Y(.24), 'ARRESTED DECAY', 54, '#FFFFFF'), pop(wt(sh, 'arrested')), (X(.5), Y(.24)))
    return S(sh, o, 'push', 1.06)
@b
def _h09(sh):
    t1, t2 = wt(sh, 'pebble'), wt(sh, 'bad')
    o = main_street(weathered=True) + person(X(.5), FY + 30, P * 1.1, expr='smug', arms='hold', **TOURIST)
    o += popin(rock(X(.5), FY - 130, 1.3), t1, (X(.5), FY - 130))
    o += G(storm_cloud(X(.5), Y(.2), 1.3), slide(t2, dy=-200, d=.5))
    fx('boom', sh, t2 + .4, .4)
    return S(sh, o, 'push', 1.06)
@b
def _h10(sh):
    ln = sh['lines'][1]
    o = room('#C9B89A', WOOD, Y(.74)) + person(X(.5), FY + 40, P * 1.3, expr='worried', talk=(ln['t0'], ln['t1']), arms='hold', **LINDA)
    o += g(X(.36), FY - 40, 1, f'<ellipse rx="44" ry="26" fill="#BFE6FF" stroke="{INK}" stroke-width="3"/>')
    o += boxpop(sh, X(.24), Y(.12), 'KNEE', 'knee', fill=RED, size=40) + boxpop(sh, X(.5), Y(.12), 'TOOTH', 'tooth', fill=RED, size=40) + boxpop(sh, X(.78), Y(.12), 'BRIDGEWORK', 'bridgework', fill=RED, size=36)
    o += G(say(X(.5), Y(.24), 'I now believe in\nthe Bodie curse.', 52, to=(X(.5), Y(.36))), appear(ln['t0']))
    o += label(sh, X(.5), Y(.68), 'Linda Reed, 2014', (X(.5), Y(.6)), .4)
    return S(sh, o, 'push', 1.05)
@b
def _h11(sh):
    ln = line(sh)
    o = room('#B9C3C9', WOOD, Y(.74)) + person(X(.3), FY + 40, P * 1.05, expr='angry', arms='point_r', look=6, talk=(ln['t0'], ln['t1']), **CARISSA)
    o += person(X(.74), FY + 40, P * 1.05, expr='worried', arms='hold', flip=True, **HUSBAND) + glass(X(.74), FY - 120, 1.6) + glass(X(.68), FY - 128, 1.3, '#6B7FC0')
    o += G(say(X(.5), Y(.2), 'I told my husband,\nsee, you should not\nhave taken that glass.', 50, to=(X(.32), Y(.4))), appear(ln['t0']))
    o += label(sh, X(.3), Y(.69), 'Carissa Gardner, 2013', (X(.3), Y(.6)), .3)
    return S(sh, o, 'push', 1.05)
@b
def _h12(sh):
    o = fill_bg('#5E4A3A') + museum_case(X(.5), Y(.42), 600, 460, t=.1) + sign(X(.5), Y(.14), 'RETURNED', size=40, fill='#F2EBD0')
    fx('pop', sh, .1, .4)
    return S(sh, o, 'push', 1.06)
@b
def _h13(sh):
    o = main_street(weathered=True) + person(X(.36), FY + 30, P * 1.15, expr='smug_closed', arms='point_r', **RANGER)
    o += post_sign(X(.76), Y(.74), "DON'T TAKE\nANYTHING", 28)
    o += gbub(sh, X(.5), Y(.18), 'basically:\nThe curse protects\nthe town.', tail=(X(.38), Y(.4)), t0=wt(sh, 'curse'), size=42)
    return S(sh, o, 'push', 1.06)
@b
def _h15(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='smug', arms='hold', talk=(ln['t0'], ln['t1'])) + rock(X(.5), H() * 1.2 - 300, 2.2)
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    o += popin(sign(X(.5), Y(.26), 'LEAVE THE ROCKS', size=36, fill='#F2EBD0'), wt(sh, 'leave'), (X(.5), Y(.26)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
