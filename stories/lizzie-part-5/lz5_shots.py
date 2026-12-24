"""Chapter Short: Lizzie Borden, part 5: The Guest Room (9:16). Reuses the long video's cast, house and props.
Nothing graphic: the guest room is an ordinary bedroom with a booking card. Lance Zaal, the guide, the reporter and Joe Nickell are
generic cast with labels. Ghost reports are framed as claims."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost')); sys.path.insert(0, os.path.join(_D, '..', 'lizzie-borden'))
from lizzie_shots import *
B.clear()

GUEST_W = dict(skin='white', suit='teal', hair='curly', hair_col='auburn', tie=None, lapels=False)
REPORTER = dict(skin='white', suit='brown', hair='side', hair_col='dark', glasses=True, tie='#2F3D5C')
NICKELL = dict(skin='white', suit='grey', hair='bald', hair_col='grey', moustache='grey', glasses=True, tie='#2B2C30')
HUNTER = dict(skin='white', suit='hoodie', hair='buzz', hair_col='brown', tie=None, lapels=False)


def guest_room(night=False):
    """Abby's spare bedroom as a B&B room: wallpaper, a made bed, a window, a small table."""
    hz = Y(.72)
    o = [wall_paper('#C9B89A' if not night else '#4A4458', '#A8966E' if not night else '#3A3448'),
         f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>',
         window(X(.58), Y(.2), 220, 230, 'night' if night else 'sky'), bed(X(.42), hz + 30, 440, '#7C5A8A'),
         f'<rect x="{X(.82)}" y="{hz - 100}" width="90" height="100" fill="{WOOD_D}" stroke="{INK}" stroke-width="{LW2}"/>', lamp(X(.82) + 45, hz - 100, on=not night)]
    if night: o.append(overlay_dark(.3))
    return ''.join(o)


def glow_ball(x, y, on_t=None, col='#7CF0B0'):
    base = f'<circle cx="{x}" cy="{y}" r="22" fill="#D9DDE2" stroke="{INK}" stroke-width="3"/>'
    if on_t is None: return base
    lit = G(f'<circle cx="{x}" cy="{y}" r="44" fill="{col}" opacity=".35"/><circle cx="{x}" cy="{y}" r="22" fill="{col}" stroke="{INK}" stroke-width="3"/>', appear(on_t))
    return base + lit


def rule_sign(x, y, lines, t0):
    o = f'<rect x="{x - 260}" y="{y - 40}" width="520" height="{90 + 70 * len(lines)}" rx="12" fill="#FBF8F0" stroke="{INK}" stroke-width="{LW2}"/>' + caps(x, y + 4, 'HOUSE RULES', 44, '#2F4A6B')
    for i, (t, tt) in enumerate(zip(lines, t0)):
        o += G(caps(x, y + 80 + i * 70, t, 38, RED), pop(tt))
    return o


@b
def _z01(sh):
    o = guest_room() + popin(booking_card(X(.5), Y(.2), 'GUEST ROOM\nBOOKED', 1.5), wt(sh, 'Today'), (X(.5), Y(.2)))
    o += boxpop(sh, X(.2), Y(.62), '1892', '1892', fill='#5E6B78', size=46) + boxpop(sh, X(.78), Y(.62), '$300 / NIGHT', '$300', fill=GREEN, size=40)
    fx('ding', sh, wt(sh, '$300'), .5)
    return S(sh, o, 'push', 1.07)
@b
def _z02(sh): return t_place(sh, second_street(s=1.2), 'Fall River, Massachusetts.')
@b
def _z03(sh):
    st, en, d = span(sh)
    o = second_street(s=1.15) + popin(sign(X(.5), Y(.16), 'MUSEUM · BED & BREAKFAST', size=30, fill='#F2EBD0'), wt(sh, 'museum'), (X(.5), Y(.16)))
    guest = G(person(X(.16), FY + 70, P * .85, expr='happy', walk=(0, d), **dict(GUEST_W, extras='<rect x="40" y="-90" width="60" height="44" rx="6" fill="#8A3F2A" stroke="#161616" stroke-width="3"/>')),
              [[0, {'tx': -120}], [d, {'tx': 80}, 'l']])
    return S(sh, o + guest, 'push', 1.05)
@b
def _z04(sh):
    o = second_street(s=1.15) + popin(g(X(.2), FY + 60, 1, f'<rect x="-6" y="-160" width="12" height="160" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>' + sign(0, -170, 'SOLD', size=40, fill=RED, col='#FFFFFF')), .2, (X(.2), Y(.6)))
    o += boxpop(sh, X(.78), Y(.14), '2021', '2021', size=46) + boxpop(sh, X(.5), Y(.27), 'ABOUT $2 MILLION', '$2', fill=GREEN, size=40)
    o += boxpop(sh, X(.5), Y(.4), 'GHOST TOUR COMPANY', 'ghost', fill='#5B4A7A', size=30)
    return S(sh, o, 'push')
@b
def _z05(sh):
    o = upstairs(dark=True) + person(X(.3), FY + 60, P, expr='worried', look=6, **OWNER)
    o += label(sh, X(.3), Y(.14), 'Lance Zaal, owner', (X(.3), FY + 60 - 290 * P), .15)
    t = wt(sh, 'footsteps')
    for i in range(4):
        x = X(.56 + i * .1); y = Y(.66) + (12 if i % 2 else -12)
        o += G(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="22" fill="#DDEBF4" opacity=".7"/>', pop(t + i * .28, .2), (x, y)); fx('thud', sh, t + i * .28, .25)
    o += popin(ghost_marks(X(.7), Y(.3), '"...hello?"', 46), wt(sh, 'voice'), (X(.7), Y(.3)))
    return S(sh, o, 'push')
@b
def _z06(sh): return close(sh, dict(OWNER, expr='neutral'), host_wall(), side=1)
@b
def _z07(sh):
    t1, t2, t3 = wt(sh, 'flickering'), wt(sh, 'doors'), wt(sh, 'giggling')
    o = upstairs(door_open=True, dark=True) + G(overlay_dark(.5), [[t1, {'o': 0}]] + [[t1 + k * .12, {'o': (k % 2) * 1.0}, 'h'] for k in range(1, 7)] + [[t1 + .9, {'o': 0}, 'h']])
    o += G(f'<path d="M{X(.5) - 90} {Y(.84) - 380} L{X(.5) - 50} {Y(.84) - 360} V{Y(.84) - 10} L{X(.5) - 90} {Y(.84)} Z" fill="#6B4A31" stroke="{INK}" stroke-width="3"/>', [[t2, {'sx': 1}], [t2 + .6, {'sx': -.3}, 'o']], (X(.5) - 90, Y(.6)))
    o += popin(ghost_marks(X(.24), Y(.3), 'hee hee', 48), t3, (X(.24), Y(.3))) + popin(ghost_marks(X(.78), Y(.22), 'hee', 44), t3 + .3, (X(.78), Y(.22)))
    fx('click', sh, t1, .4); fx('whoosh', sh, t2, .3)
    return S(sh, o, 'push')
@b
def _z08(sh):
    t1, t2 = wt(sh, 'lawyer'), wt(sh, 'tug')
    o = fill_bg('#4A4458') + f'<rect x="-200" y="{Y(.5)}" width="{W() + 400}" height="{H()}" fill="{WOOD_D}"/>'
    o += popin(sign(X(.28), Y(.14), 'JENNINGS\nROOM', size=30, fill=GOLD), t1, (X(.28), Y(.14))) + popin(sign(X(.72), Y(.14), 'KNOWLTON\nROOM', size=30, fill=GOLD), t1 + .3, (X(.72), Y(.14)))
    o += popin(caps(X(.28), Y(.25), 'HER LAWYER', 34, '#F2EBD0'), t1 + .1, (X(.28), Y(.25))) + popin(caps(X(.72), Y(.25), 'PROSECUTOR', 34, '#F2EBD0'), t1 + .4, (X(.72), Y(.25)))
    o += bed(X(.44), Y(.64), 480, '#5C6E8A')
    toes = ''.join(f'<circle cx="{X(.44) + 230 + i * 4}" cy="{Y(.64) - 78 + i * 14}" r="9" fill="#F3CDA1" stroke="{INK}" stroke-width="2"/>' for i in range(4))
    o += G(toes, [[0, {'tx': 0}], [t2, {'tx': 0}], [t2 + .25, {'tx': 22}, 'o'], [t2 + .5, {'tx': 0}, 'o'], [t2 + .75, {'tx': 22}, 'o'], [t2 + 1, {'tx': 0}, 'o']])
    o += G(f'<ellipse cx="{X(.44) + 280}" cy="{Y(.58)}" rx="40" ry="60" fill="#DDEBF4" opacity=".45"/>', fade(t2 - .2, .3))
    o += label(sh, X(.24), Y(.4), 'a guide says...', (X(.44) + 230, Y(.58)), t2 - .3)
    return S(sh, o, 'push')
@b
def _z09(sh):
    ln = line(sh)
    o = fill_bg('#4A4458') + f'<rect x="-200" y="{Y(.5)}" width="{W() + 400}" height="{H()}" fill="{WOOD_D}"/>'
    o += person(X(.5), feet_for(Y(.42), 2.2), 2.2, expr='smug', arms='cross', talk=(ln['t0'], ln['t1']), **GUEST_W)
    o += bed(X(.5), Y(.78), 600, '#5C6E8A')
    o += say(X(.5), Y(.14), "They'd better!", 64, to=(X(.5), Y(.3)), kf=appear(ln['t0']))
    o += label(sh, X(.18), Y(.6), 'a guest', (X(.36), Y(.44)), .1)
    return S(sh, o, 'push', 1.06, o=(X(.5), Y(.4)))
@b
def _z10(sh):
    o = wall_paper() + f'<rect x="-200" y="{Y(.83)}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>'
    o += rule_sign(X(.5), Y(.24), ['NO OUTSIDE ALCOHOL', 'NO OUIJA BOARDS'], [wt(sh, 'alcohol'), wt(sh, 'Ouija')])
    fx('pop', sh, wt(sh, 'alcohol')); fx('pop', sh, wt(sh, 'Ouija'))
    o += person(X(.5), FY + 60, P * .9, expr='surprised', **HUNTER)
    return S(sh, o, 'push', 1.05)
@b
def _z11(sh):
    t1, t2 = wt(sh, 'light-up'), wt(sh, 'cat')
    o = upstairs(dark=True) + boxpop(sh, X(.5), Y(.13), 'GHOST HUNT: $40', '$40', fill='#5B4A7A', size=40)
    o += person(X(.24), FY + 60, P * .9, expr='surprised', look=6, **HUNTER) + person(X(.78), FY + 60, P * .9, expr='smug', look=-6, **REPORTER)
    o += glow_ball(X(.44), Y(.78), t1) + glow_ball(X(.58), Y(.8))
    o += label(sh, X(.78), Y(.26), 'a reporter', (X(.78), FY + 60 - 290 * P * .9), .1)
    o += gbub(sh, X(.62), Y(.38), 'basically:\ncat toys?', tail=(X(.74), Y(.44)), t0=t2)
    return S(sh, o, 'push')
@b
def _z12(sh):
    o = info_bg() + person(X(.5), FY + 50, P * 1.05, expr='determined', arms='hold', **NICKELL)
    o += label(sh, X(.26), Y(.33), 'Joe Nickell,\nskeptic', (X(.42), Y(.4)), .15)
    o += G(wtext(X(.5), Y(.17), '"unverifiable\npersonal feelings"', 50), appear(wt(sh, 'unverifiable')))
    return S(sh, o, 'push')
@b
def _z14(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='shrug', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FULL STORY ON THE CHANNEL', size=34, fill=RED, col='#FFFFFF'), wt(sh, 'full'), (X(.5), Y(.14)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
