"""Short: The Cock Lane ghost (9:16), London 1762. Documented. Elizabeth (about 11) is only a small sleeping figure in bed and a hand-sized
board; nothing happens to her on screen. Fanny's death is a portrait and a candle. Richard Parsons, William Kent, Horace Walpole and
Samuel Johnson are generic cast with labels (tricorns and powdered hair as the period cue). The pillory crowd is friendly."""
import sys, os, math
_D = os.path.dirname(os.path.abspath(__file__))
for p in ('greenbrier-ghost', 'lizzie-borden'): sys.path.insert(0, os.path.join(_D, '..', p))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib'))
from lizzie_shots import *
B.clear()

PARSONS = dict(skin='peach', suit='brown', hair='side', hair_col='dark', tie=None, shirt='#F4F1EA', extras=tricorn('#3A2C24'))
PARSONS_BARE = dict(skin='peach', suit='brown', hair='side', hair_col='dark', tie=None, shirt='#F4F1EA')
KENT = dict(skin='white', suit='navy', hair='side', hair_col='white', tie='#F4F1EA', shirt='#F4F1EA')
WALPOLE = dict(skin='white', suit='maroon', hair='swoop', hair_col='white', tie='#F4F1EA', shirt='#F4F1EA')
JOHNSON = dict(skin='white', suit=('#6E5A3A', '#56462C'), hair='curly', hair_col='grey', tie=None, shirt='#F4F1EA')
ASKER = dict(skin='white', suit='olive', hair='side', hair_col='white', tie='#F4F1EA', shirt='#F4F1EA', extras=tricorn('#2B2C30'))
FANNY = dict(skin='peach', suit=('#7C5A8A', '#644870'), hair='bun', hair_col='brown', tie=None, lapels=False, extras=hicollar())
GIRL = dict(skin='peach', suit=('#EDE6D6', '#D3CAB6'), hair='bun', hair_col='brown', tie=None, lapels=False)
BRICK = ('#9C5A44', '#8A4E3A', '#B06A50', '#7E4A3A', '#A8806A')


def georgian(x, y, w, h, col, night=False, seed=0):
    """Narrow 1700s London house: brick front, pitched roof with a chimney, 3 rows of sash windows, a door."""
    o = (f'<path d="M{x - 8} {y - h} L{x + w / 2} {y - h - 70} L{x + w + 8} {y - h} Z" fill="#5A4A44" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>'
         f'<rect x="{x + w * .62}" y="{y - h - 90}" width="26" height="60" fill="#7E4A3A" stroke="{INK}" stroke-width="3"/>'
         f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="{LW2}"/>')
    lit = '#F2D98B'; off = '#2E3C5A' if night else '#7E95A6'
    for r in range(3):
        for c in range(2):
            wx, wy = x + w * (.18 + c * .44), y - h + 30 + r * (h - 120) / 3
            on = night and (r + c + seed) % 3 == 0
            o += f'<rect x="{wx:.0f}" y="{wy:.0f}" width="{w * .22:.0f}" height="{(h - 140) / 3:.0f}" fill="{lit if on else off}" stroke="#F4F1EA" stroke-width="4"/>'
    o += door(x + w * .34, y - 90, w * .32, 90, '#2B2C30')
    return o


def lane(night=False):
    hz = Y(.74)
    o = fill_bg(NIGHT_SKY if night else '#B9C3C9') + (stars(30) + moon(X(.8), Y(.08), 30) if night else '')
    widths = [150, 170, 140, 160, 150]
    x = -30
    for i, w in enumerate(widths):
        h = [470, 520, 450, 500, 480][i]
        o += georgian(x, hz, w, h, BRICK[i % len(BRICK)], night, i)
        x += w
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#6E6A62"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
    o += ''.join(f'<ellipse cx="{x + (30 if r % 2 else 0)}" cy="{hz + 24 + r * 34}" rx="24" ry="10" fill="#5A564F" stroke="{INK}" stroke-width="1.4"/>' for r in range(8) for x in range(-20, int(W()) + 60, 64))
    o += post_sign(X(.86), hz + 30, 'COCK LANE', 26)
    if night: o += overlay_dark(.25)
    return o


def knock(sh, x, y, t, word='KNOCK', size=60, rot=-8):
    fx('thud', sh, t, .9)
    return G(caps(x, y, word, size, '#F2D35C', rot=rot), pop(t, .2), (x, y))


def girl_in_bed(cx, y, w=420):
    px, py = cx - w / 2 + 50, y - 104
    body = f'<g transform="translate({px + 60:.0f} {py + 6}) rotate(-90)">{person(0, 0, .5, expr="closed", **GIRL)}</g>'
    blanket = f'<path d="M{cx - w / 2 + 84} {y - 116} Q{cx} {y - 146} {cx + w / 2} {y - 110} V{y - 46} H{cx - w / 2 + 84} Z" fill="#5C6E8A" stroke="{INK}" stroke-width="{LW2}"/>'
    return bed(cx, y, w, '#5C6E8A') + body + blanket


def bedroom62(night=True):
    hz = Y(.72)
    o = [wall_paper('#4A4458' if night else '#C9B89A', '#3A3448' if night else '#A8966E'),
         f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD_D}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>',
         window(X(.62), Y(.18), 200, 220, 'night'), candle(X(.86), hz - 4, 1.3)]
    if night: o.append(overlay_dark(.2))
    return ''.join(o)


def coffin(x, y, s=1):
    return g(x, y, s, f'<path d="M-170 -40 L-120 -80 H150 L180 -40 L150 0 H-120 Z" fill="#5E3C29" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>'
                      f'<path d="M-150 -40 H160" stroke="#3E2719" stroke-width="3"/>')


def vault():
    o = fill_bg('#2A2A30')
    for r in range(14):
        for c in range(8):
            o += f'<rect x="{-40 + c * 110 + (55 if r % 2 else 0)}" y="{r * 70}" width="106" height="66" fill="#3A3A42" stroke="#232328" stroke-width="3"/>'
    o += f'<path d="M{X(.1)} {Y(.72)} V{Y(.3)} Q{X(.5)} {Y(.02)} {X(.9)} {Y(.3)} V{Y(.72)}" fill="none" stroke="#55555E" stroke-width="22"/>'
    o += f'<rect x="-200" y="{Y(.72)}" width="{W() + 400}" height="{H()}" fill="#4A4642"/><path d="M-200 {Y(.72)} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
    return o


def pillory(x, y, s=1, who=PARSONS_BARE, expr='happy'):
    p = person(0, 0, 1, expr=expr, **who)
    post = f'<rect x="-14" y="-330" width="28" height="330" fill="{WOOD}" stroke="{INK}" stroke-width="{LW2}"/>'
    board = (f'<rect x="-160" y="-150" width="320" height="44" rx="6" fill="#8A6240" stroke="{INK}" stroke-width="{LW2}"/>'
             f'<circle cx="-110" cy="-128" r="10" fill="#F3CDA1" stroke="{INK}" stroke-width="2.4"/><circle cx="110" cy="-128" r="10" fill="#F3CDA1" stroke="{INK}" stroke-width="2.4"/>')
    return g(x, y, s, post + p + board)


def hat_coins(x, y, s=1):
    return g(x, y, s, f'<path d="M-60 0 Q-64 -50 0 -52 Q64 -50 60 0 Z" fill="#2B2C30" stroke="{INK}" stroke-width="3"/><ellipse cx="0" cy="0" rx="86" ry="16" fill="#2B2C30" stroke="{INK}" stroke-width="3"/>'
                      + ''.join(f'<circle cx="{-30 + i * 20}" cy="{-50 - (i % 2) * 10}" r="13" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>' for i in range(4)))


# ================================================================= shots
@b
def _q01(sh):
    t1, t2 = wt(sh, 'accused'), wt(sh, 'trial')
    o = bedroom62(True) + knock(sh, X(.3), Y(.3), .3) + knock(sh, X(.7), Y(.24), .8)
    o += boxpop(sh, X(.5), Y(.13), '1762', '1762', fill='#5E6B78', size=50)
    o += popin(sign(X(.5), Y(.46), 'MURDER?', size=56, fill=RED, col='#FFFFFF'), t1, (X(.5), Y(.46)))
    o += slam_stamp(sh, X(.5), Y(.62), 'ON TRIAL', t2, size=64, col='#F2D35C')
    return S(sh, o, 'push', 1.06)
@b
def _q02(sh): return t_place(sh, lane(False), 'London, 1762.')
@b
def _q03(sh):
    t1, t2 = wt(sh, '12'), wt(sh, 'sued')
    o = lane(False) + person(X(.27), FY + 50, P, expr='worried', look=5, **PARSONS) + person(X(.73), FY + 50, P, expr='angry', look=-5, arms='point_l', **KENT)
    o += label(sh, X(.24), Y(.17), 'Richard Parsons,\nparish clerk', (X(.27), FY + 50 - 300 * P), .2)
    o += G(label(sh, X(.76), Y(.17), 'William Kent', (X(.73), FY + 50 - 290 * P), wt(sh, 'William')), appear(wt(sh, 'William')))
    o += boxpop(sh, X(.5), Y(.33), '12 GUINEAS', tt=t1, fill=GOLD, size=44) + ''.join(popin(coin(X(.42 + i * .08), Y(.42), 1.2), t1 + .1 * i, (X(.42 + i * .08), Y(.42))) for i in range(3))
    o += slam_stamp(sh, X(.5), Y(.52), 'SUED', t2, size=56)
    return S(sh, o, 'push')
@b
def _q04(sh):
    o = fill_bg('#2E2A36') + portrait(X(.2), Y(.16), 430, 520, '<rect width="2000" height="2000" fill="#B9A98A"/>' + person(X(.5), Y(.16) + 600, 1.6, expr='neutral', **FANNY))
    o += candle(X(.5), Y(.7), 1.8)
    o += G(caps(X(.5), Y(.12), 'FANNY', 44, '#F2EBD0'), pop(.2), (X(.5), Y(.12)))
    o += boxpop(sh, X(.5), Y(.6), 'SMALLPOX', 'smallpox', fill='#5E6B78', size=40)
    return S(sh, o, 'push', 1.05)
@b
def _q05(sh):
    t1, t2 = wt(sh, 'knocks'), wt(sh, 'scratches')
    o = bedroom62(True) + girl_in_bed(X(.42), Y(.72) + 20)
    o += knock(sh, X(.26), Y(.3), t1) + knock(sh, X(.7), Y(.36), t1 + .45, 'KNOCK', 54, 8)
    o += G(caps(X(.5), Y(.2), 'scratch scratch', 44, '#DDEBF4'), pop(t2), (X(.5), Y(.2))); fx('paper', sh, t2, .6)
    o += G(label(sh, X(.2), Y(.48), 'Elizabeth', (X(.2), Y(.58)), wt(sh, 'Elizabeth')), appear(wt(sh, 'Elizabeth')))
    o += boxpop(sh, X(.72), Y(.5), 'ABOUT 11', 'about', fill='#5E6B78', size=40)
    return S(sh, o, 'push')
@b
def _q06(sh):
    t1, t2 = wt(sh, 'One'), wt(sh, 'Two')
    o = fill_bg('#1E2230') + popin(stat_card(X(.5), Y(.3), '1 KNOCK = YES', '', GREEN, size=56), t1, (X(.5), Y(.3)))
    o += popin(stat_card(X(.5), Y(.52), '2 KNOCKS = NO', '', RED, size=56), t2, (X(.5), Y(.52)))
    fx('thud', sh, t1, .8); fx('thud', sh, t2, .8); fx('thud', sh, t2 + .3, .8)
    return S(sh, o, 'push', 1.04)


def ask(sh, knocks):
    ln = line(sh)
    o = bedroom62(True) + girl_in_bed(X(.6), Y(.72) + 20, 380)
    o += person(X(.24), FY + 50, P * 1.05, expr='talk', look=5, talk=(ln['t0'], ln['t1']), **ASKER)
    o += say(X(.5), Y(.15), ltext(sh), 56, to=(X(.3), Y(.4)), kf=appear(ln['t0']))
    t = ln['t1'] + .1
    o += ''.join(knock(sh, X(.56 + i * .2), Y(.34), t + i * .3) for i in range(knocks))
    return S(sh, o, 'push', 1.05)
@b
def _q07(sh): return ask(sh, 2)
@b
def _q08(sh): return ask(sh, 1)
@b
def _q09(sh):
    t1, t2 = wt(sh, 'Fanny'), wt(sh, 'arsenic')
    o = bedroom62(True) + G(ghost(X(.34), FY + 40, P, 'lady', 'sad', .6), fade(.1, .6))
    o += label(sh, X(.3), Y(.14), '"Fanny"?', (X(.34), FY + 40 - 300 * P), t1)
    o += popin(sign(X(.7), Y(.24), 'ARSENIC?', size=48, fill='#3F9A50', col='#FFFFFF'), t2, (X(.7), Y(.24)))
    o += G(person(X(.76), FY + 50, P * .9, expr='shocked', look=-6, **KENT), fade(t2 - .2, .3))
    return S(sh, o, 'push')
@b
def _q10(sh):
    t1, t2 = wt(sh, 'admission'), wt(sh, 'Horace')
    o = lane(True) + crowd(-60, W() + 60, H() + 20, 3, 1.0, seed=5, hats=.4)
    o += person(X(.2), FY + 10, P * .9, expr='grin', arms='present', **PARSONS) + popin(sign(X(.2), Y(.36), 'ENTRY: PAY HERE', size=26, fill='#F2EBD0'), t1, (X(.2), Y(.36)))
    o += G(person(X(.7), FY + 10, P * .95, expr='happy', look=-4, **WALPOLE), fade(t2 - .1, .3))
    o += G(label(sh, X(.56), Y(.14), 'Horace Walpole,\nwriter', (X(.7), FY + 10 - 290 * P * .95), t2), appear(t2))
    o += G(caps(X(.72), Y(.3), '+ THE DUKE OF YORK', 28, '#F2EBD0'), pop(wt(sh, 'Duke')), (X(.72), Y(.3)))
    return S(sh, o, 'push')
@b
def _q11(sh):
    t1, t2 = wt(sh, 'Johnson'), wt(sh, 'knock')
    o = vault() + coffin(X(.5), Y(.72) - 6, 1.3) + lantern_glow(X(.5), Y(.55), 300)
    o += person(X(.2), FY + 40, P * .9, expr='determined', look=6, **JOHNSON) + person(X(.82), FY + 40, P * .85, expr='worried', look=-6, **ASKER)
    o += lantern(X(.82) - 60, FY - 110)
    o += G(label(sh, X(.26), Y(.14), 'Samuel Johnson', (X(.2), FY + 40 - 290 * P * .9), t1), appear(t1))
    o += gbub(sh, X(.56), Y(.3), 'basically:\nwell? knock.', tail=(X(.3), Y(.44)), t0=t2)
    return S(sh, o, 'push')
@b
def _q13(sh):
    t = wt(sh, 'wood')
    o = bedroom62(False) + girl_in_bed(X(.42), Y(.72) + 20)
    board = f'<rect x="{X(.6)}" y="{Y(.48)}" width="150" height="100" rx="4" fill="#A8805A" stroke="{INK}" stroke-width="{LW2}"/><path d="M{X(.6) + 12} {Y(.48) + 30} H{X(.6) + 138} M{X(.6) + 12} {Y(.48) + 64} H{X(.6) + 130}" stroke="#7E5A3A" stroke-width="3"/>'
    o += G(board, [[0, {'o': 0, 'ty': 40}], [t, {'o': 0, 'ty': 40}], [t + .1, {'o': 1}], [t + .5, {'ty': 0}, 'o']])
    o += boxpop(sh, X(.5), Y(.3), '6 x 4 INCHES', 'six', fill='#5E6B78', size=44)
    o += label(sh, X(.18), Y(.16), 'her maids saw', (X(.6), Y(.5)), .3)
    return S(sh, o, cam=push(span(sh)[2], 1.1), o=(X(.6), Y(.5)))
@b
def _q14(sh):
    t1, t2 = wt(sh, 'convicted'), wt(sh, '15')
    o = courtroom() + slam_stamp(sh, X(.5), Y(.46), 'GUILTY', t1, size=72, col='#F2D35C')
    o += boxpop(sh, X(.5), Y(.13), 'JULY 1762', 'July', fill='#5E6B78', size=44)
    o += boxpop(sh, X(.5), Y(.6), 'JURY: 15 MINUTES', tt=t2, fill='#2F4A6B', size=40)
    o += boxpop(sh, X(.5), Y(.32), '5 CONVICTED', 'three', fill=RED, size=40)
    return S(sh, o, 'push')
@b
def _q15(sh):
    o = lane(False) + pillory(X(.5), FY + 30, P * .95, PARSONS_BARE, 'worried')
    o += boxpop(sh, X(.26), Y(.14), '2 YEARS', 'two', fill='#5E6B78', size=44) + boxpop(sh, X(.74), Y(.14), '3 x PILLORY', 'three', fill=RED, size=40)
    return S(sh, o, 'push')
@b
def _q16(sh):
    t = wt(sh, 'collected')
    o = lane(False) + pillory(X(.5), FY - 40, P * .9, PARSONS_BARE, 'happy') + crowd(-60, W() + 60, H() + 40, 2, 1.0, seed=8, hats=.4)
    o += popin(hat_coins(X(.5), Y(.7), 1.3), t, (X(.5), Y(.68))); fx('coins', sh, t, .7)
    o += popin(sign(X(.5), Y(.14), 'NO PELTING', size=40, fill='#F2EBD0'), wt(sh, 'pelt'), (X(.5), Y(.14)))
    return S(sh, o, 'push')
@b
def _q17(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='shrug', talk=(ln['t0'], ln['t1']))
    o += knock(sh, X(.5), Y(.14), wt(sh, 'Knock') + .5, 'KNOCK', 64)
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
