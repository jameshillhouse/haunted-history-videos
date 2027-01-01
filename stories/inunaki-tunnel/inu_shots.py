"""Short: The Inunaki Tunnel and the Inunaki Village legend (9:16). Legend framed as legend; no crime, no film imagery,
no one hurt. The villagers are only eyes in the trees. Generic car, no brand."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
for p in ('../../lib', '../flannan-isles', '../lizzie-borden', '../greenbrier-ghost'): sys.path.insert(0, os.path.join(_D, p))
from flannan_shots import *
B.clear()

DRIVER = dict(skin='tan', suit=('#4D6FA3', '#3C5986'), hair='spiky', hair_col='black', tie=None, lapels=False)
ROCK, ROCK_D = '#6F6A62', '#57534C'


def hillside(night=True, hz=None):
    hz = hz or Y(.66)
    return mountains(night=night, hz=hz) + ''.join(tree(X(f), hz + 6, s, night=night) for f, s in ((.06, 1.1), (.9, 1.2), (.78, .8), (.2, .8)))


def tunnel(x, y, s=1, sealed=False, night=True, blocks=1.0):
    """Arched tunnel portal in a rock face; y = road level. blocks = how much of the arch is walled (0..1)."""
    w, h = 260, 230
    inner = '#0C0C10'
    o = [f'<path d="M{-w * .95} 0 L{-w * .8} {-h * 1.5} Q0 {-h * 1.9} {w * .8} {-h * 1.5} L{w * .95} 0 Z" fill="{ROCK if not night else "#4A4A52"}" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<path d="M{-w / 2 - 22} 0 V{-h * .55} A{w / 2 + 22} {w / 2 + 22} 0 0 1 {w / 2 + 22} {-h * .55} V0 Z" fill="#8C877E" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<path d="M{-w / 2} 0 V{-h * .55} A{w / 2} {w / 2} 0 0 1 {w / 2} {-h * .55} V0 Z" fill="{inner}" stroke="{INK}" stroke-width="{LW2}"/>']
    if sealed:
        cid = uid('tn')
        o.append(f'<clipPath id="{cid}"><path d="M{-w / 2} 0 V{-h * .55} A{w / 2} {w / 2} 0 0 1 {w / 2} {-h * .55} V0 Z"/></clipPath><g clip-path="url(#{cid})">')
        top = -(h * .55 + w / 2) * blocks
        for r in range(8):
            yy = -(r + 1) * 44
            if yy < top - 44: break
            for c in range(-4, 4):
                xx = c * 80 + (40 if r % 2 else 0)
                o.append(f'<rect x="{xx}" y="{yy}" width="78" height="42" fill="#A8A49A" stroke="{INK}" stroke-width="2.4"/>')
        o.append('</g>')
    return g(x, y, s, ''.join(o))


def road(hz, night=True):
    return (f'<path d="M{X(.38)} {hz} L{X(.62)} {hz} L{W() + 80} {H() + 40} L-80 {H() + 40} Z" fill="{"#2E2E34" if night else "#6B6B70"}" stroke="{INK}" stroke-width="3"/>'
            + ''.join(f'<path d="M{X(.5)} {hz + 30 + k * 90} V{hz + 70 + k * 90}" stroke="#E9D36A" stroke-width="{6 + k * 2}"/>' for k in range(6)))


def hand_sign(x, y, s=1, t='The Japanese\nconstitution is\nnot in effect\npast here.'):
    """Rough handwritten board on a post (the legend's sign, in English)."""
    return g(x, y, s, f'<rect x="-8" y="-40" width="16" height="190" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M-150 -250 L148 -240 L156 -30 L-146 -38 Z" fill="#D9C9A3" stroke="{INK}" stroke-width="{LW2}"/>'
                      + text(0, -140, t, 34, SCRIPT, '#3A1E14', lh=1.0, rot=-2))


def car(x, y, s=1, lights=True, col='#C0392F'):
    """Small generic hatchback seen from the side, facing right."""
    o = (f'<path d="M-130 -20 L-130 -60 Q-126 -74 -106 -76 L-70 -78 L-40 -118 Q-34 -126 -20 -126 L60 -126 Q74 -126 82 -114 L110 -80 Q132 -76 134 -58 L134 -20 Z" fill="{col}" stroke="{INK}" stroke-width="{LW2}"/>'
         f'<path d="M-30 -112 L-6 -112 L-6 -80 L-58 -80 Z M6 -112 L56 -112 Q64 -112 70 -104 L88 -80 L6 -80 Z" fill="#AFC6D6" stroke="{INK}" stroke-width="2.4"/>'
         f'<circle cx="-78" cy="-18" r="26" fill="#2B2B2E" stroke="{INK}" stroke-width="3"/><circle cx="-78" cy="-18" r="10" fill="#9A9A9A"/>'
         f'<circle cx="84" cy="-18" r="26" fill="#2B2B2E" stroke="{INK}" stroke-width="3"/><circle cx="84" cy="-18" r="10" fill="#9A9A9A"/>')
    if lights: o += f'<path d="M134 -56 L330 -100 L330 10 L134 -40 Z" fill="#F7E7A0" opacity=".25"/>'
    return g(x, y, s, o)


def eyes(x, y, n=3, seed=2):
    import random
    r = random.Random(seed)
    return ''.join(f'<ellipse cx="{x + r.uniform(-140, 140):.0f}" cy="{y + r.uniform(-60, 60):.0f}" rx="7" ry="4" fill="#F2D94A"/>'
                   f'<ellipse cx="{x + 0:.0f}" cy="0" rx="0" ry="0"/>' for _ in range(n))


def eye_pair(x, y, s=1): return g(x, y, s, '<ellipse cx="-12" cy="0" rx="7" ry="4.5" fill="#F2D94A"/><ellipse cx="12" cy="0" rx="7" ry="4.5" fill="#F2D94A"/>')


def phone(cx, cy, label_='NO SIGNAL'):
    inner = f'<rect width="130" height="242" fill="#1E2230"/>' + caps(65, 110, label_, 24, '#F26B5B') + f'<path d="M40 150 h10 v-8 h10 v-10 h10 v-12 h10 v-14" fill="none" stroke="#5A5E6A" stroke-width="5"/>' + mark(65, 190, False, .8)
    return smartphone(cx, cy, 150, 290, inner, rot=-6)


def thatch(x, y, s=1, col='#B9905A'):
    return g(x, y, s, f'<rect x="-70" y="-70" width="140" height="70" fill="#E2D2B0" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M-96 -64 L0 -150 L96 -64 Z" fill="{col}" stroke="{INK}" stroke-width="3"/>'
                      f'<rect x="-18" y="-44" width="36" height="44" fill="#6B452E" stroke="{INK}" stroke-width="2.4"/>')


def village(hz, water=0.0):
    o = mountains(dusk=True, hz=hz) + ''.join(thatch(X(f), hz + d, s) for f, d, s in ((.2, 20, 1.0), (.5, 40, 1.2), (.8, 20, 1.0), (.35, 120, 1.1), (.68, 130, 1.1)))
    if water:
        o += f'<rect x="-200" y="{hz + 160 - water * 420:.0f}" width="{W() + 400}" height="{H()}" fill="#3E6F8E" opacity=".86"/>'
    return o


# ================================================================= builders
@b
def _i01(sh):
    hz = Y(.64)
    o = hillside(True, hz) + road(hz) + tunnel(X(.5), hz, 1.0, sealed=True)
    o += G(f'<ellipse cx="{X(.5)}" cy="{hz - 310}" rx="130" ry="40" fill="#F7D35C" opacity=".25"/>', fade(wt(sh, 'village'), .6))
    o += popin(caps(X(.5), Y(.14), 'SEALED', 64, '#FFFFFF', stroke=INK, sw=7), wt(sh, 'sealed'), (X(.5), Y(.14)))
    o += popin(sign(X(.5), Y(.26), 'NO CONSTITUTION?', size=42, fill='#D9C9A3'), wt(sh, 'constitution'), (X(.5), Y(.26)))
    fx('boom', sh, wt(sh, 'sealed'), .4)
    return S(sh, o, 'push', 1.08, o=(X(.5), Y(.45)))
@b
def _i02(sh):
    hz = Y(.64)
    o = hillside(False, hz) + road(hz, False) + tunnel(X(.5), hz, 1.0, night=False)
    o += boxpop(sh, X(.5), Y(.14), 'OPENED 1949', '1949', fill='#5E6B78', size=48)
    return S(sh, o + caption(sh, 'Fukuoka, 1949.', .3), 'pull')
@b
def _i03(sh):
    hz = Y(.62)
    o = mountains(dusk=True, hz=hz) + moon(X(.78), Y(.16), 40)
    dog = ('<ellipse cx="0" cy="-50" rx="62" ry="30" fill="#2B2B2E"/>'
           '<path d="M-50 -40 L-58 0 M-30 -36 L-34 0 M34 -36 L36 0 M50 -40 L56 0" stroke="#2B2B2E" stroke-width="12" stroke-linecap="round"/>'
           '<path d="M-58 -60 Q-96 -70 -104 -40" stroke="#2B2B2E" stroke-width="12" fill="none" stroke-linecap="round"/>'
           '<path d="M40 -66 L58 -120 Q64 -134 76 -128 L96 -160 L102 -150 L84 -118 Q82 -100 70 -86 Z" fill="#2B2B2E"/>'
           '<path d="M58 -120 L50 -146 L66 -128 Z" fill="#2B2B2E"/>')
    o += g(X(.5), hz - 60, 1.4, dog)
    o += G(caps(X(.38), hz - 250, 'OOOWW', 40, '#FFFFFF', stroke=INK, sw=5, rot=-12), pop(.5), (X(.4), hz - 250))
    o += popin(sign(X(.5), Y(.16), 'INUNAKI DANI', size=44, fill=GOLD), wt(sh, 'Inunaki'), (X(.5), Y(.16)))
    o += label(sh, X(.5), Y(.7), '"Howling Dog Valley"', (X(.5), hz - 40), wt(sh, 'Howling'))
    return S(sh, o, 'push', 1.06)
@b
def _i04(sh):
    hz = Y(.62)
    t = wt(sh, 'walled')
    o = hillside(False, hz) + tunnel(X(.26), hz, .62, night=False)
    o += G(tunnel(X(.26), hz, .62, sealed=True, night=False), fade(t, .5))
    o += G(tunnel(X(.74), hz, .62, night=False) + caps(X(.74), hz - 280, 'NEW', 40, '#FFFFFF', stroke=INK, sw=5), pop(wt(sh, 'new')), (X(.74), hz))
    o += caps(X(.26), hz - 280, 'OLD', 40, '#FFFFFF', stroke=INK, sw=5)
    o += boxpop(sh, X(.5), Y(.14), '1975', '1975', fill=RED, size=56)
    fx('thud', sh, t + .2, .7)
    return S(sh, o, 'push', 1.05)
@b
def _i05(sh):
    o = fill_bg('#4A3324') + f'<rect x="{X(.1)}" y="{Y(.16)}" width="{X(.8)}" height="{Y(.5)}" fill="#E9E1C8" stroke="{INK}" stroke-width="{LW2}"/>'
    o += f'<path d="M{X(.1)} {Y(.52)} C{X(.3)} {Y(.44)} {X(.4)} {Y(.5)} {X(.55)} {Y(.4)} S{X(.8)} {Y(.3)} {X(.9)} {Y(.28)}" stroke="#C0392F" stroke-width="8" fill="none"/>'
    o += ''.join(f'<path d="{blob(X(f), Y(yy), 50, 34, seed=i)}" fill="#A9C79A" stroke="{INK}" stroke-width="2"/>' for i, (f, yy) in enumerate(((.25, .26), (.7, .5), (.3, .6), (.78, .2))))
    o += g(X(.42), Y(.47), .3, tunnel(0, 0, 1, sealed=True))
    t = wt(sh, 'map')
    o += G(f'<path d="M{X(.55)} {Y(.4)} Q{X(.6)} {Y(.34)} {X(.6)} {Y(.3)}" stroke="#C0392F" stroke-width="5" stroke-dasharray="8 8" fill="none"/>', draw(wt(sh, 'side'), .6))
    o += G(f'<circle cx="{X(.62)}" cy="{Y(.27)}" r="48" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/>' + caps(X(.62), Y(.27) + 2, '?', 64, RED), pop(t), (X(.62), Y(.27)))
    o += popin(caps(X(.5), Y(.72) - 20, 'NOT ON ANY MAP', 52, '#FFFFFF', stroke=INK, sw=6), t, (X(.5), Y(.7)))
    fx('paper', sh, 0, .6)
    return S(sh, o, 'push', 1.06, o=(X(.6), Y(.3)))
@b
def _i06(sh):
    hz = Y(.7)
    o = fill_bg('#141A24') + stars(40) + ''.join(tree(X(f), hz, 1.6, night=True) for f in (.04, .96, .2, .8))
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#1F2A24"/>'
    o += G(hand_sign(X(.5), hz - 40, 1.6), fade(0, .3)) + lantern_glow(X(.5), Y(.42), 300)
    fx('boom', sh, wt(sh, 'Japanese'), .35)
    return S(sh, o, 'push', 1.08, o=(X(.5), Y(.42)))
@b
def _i07(sh):
    ln = line(sh)
    hx, hy = X(.44), Y(.5)
    o = fill_bg('#141A24') + stars(30) + f'<rect x="-200" y="{Y(.78)}" width="{W() + 400}" height="{H()}" fill="#1F2A24"/>'
    o += person(hx, feet_for(hy, 2.5), 2.5, expr='worried', look=4, arms='hold', talk=(ln['t0'], ln['t1']), **DRIVER)
    o += f'<rect x="-40" y="{Y(.62)}" width="{W() + 80}" height="{Y(.5)}" fill="#C0392F" stroke="{INK}" stroke-width="{LW2}"/>'
    o += f'<circle cx="{X(.62)}" cy="{Y(.74)}" r="70" fill="none" stroke="#2B2B2E" stroke-width="14"/>'
    o += g(X(.86), Y(.5), .5, hand_sign(0, 0, 1))
    o += say(X(.5), Y(.15), 'Cool. Cool cool cool.\nI\'ll turn around.', 50, to=(hx + 30, hy - 120), kf=appear(ln['t0']))
    return S(sh, o, 'push', 1.05, o=(hx, hy))
@b
def _i08(sh):
    hz = Y(.66)
    o = fill_bg('#141A24') + stars(40) + ''.join(tree(X(f), hz, 1.4, night=True) for f in (.08, .3, .7, .94))
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#1F2A24"/>' + car(X(.34), hz + 40, 1.1, lights=False)
    o += G(caps(X(.3), hz - 130, 'STALLED', 44, '#FFFFFF', stroke=INK, sw=5, rot=-6), pop(wt(sh, 'stalls')), (X(.3), hz - 130))
    o += G(phone(X(.72), Y(.38)), pop(wt(sh, 'phone')), (X(.72), Y(.38)))
    t = wt(sh, 'villagers')
    for i, (xx, yy) in enumerate(((.12, .5), (.55, .56), (.9, .48), (.66, .2), (.22, .24))):
        o += G(eye_pair(X(xx), Y(yy), 1.2), fade(t + i * .15, .2))
    fx('click', sh, wt(sh, 'phone'), .5)
    return S(sh, o, 'push', 1.05)
@b
def _i09(sh):
    inner = f'<rect width="420" height="300" fill="#EDEDE6"/>' + caps(210, 40, 'NEW LETTER', 26, '#2F3D5C') + text(210, 150, 'The Village in Japan\nThat Isn\'t Part\nof Japan', 38, SCRIPT, INK)
    o = fill_bg('#3A3F48') + f'<rect x="-200" y="{Y(.62)}" width="{W() + 400}" height="{H()}" fill="{WOOD}"/>' + monitor(X(.5), Y(.4), 420, 300, inner, bez='#D9D4C4')
    o += boxpop(sh, X(.5), Y(.12), '1999', '1999', fill=RED, size=60)
    fx('click', sh, .3, .4)
    return S(sh, o, 'push', 1.06, o=(X(.5), Y(.4)))
@b
def _i10(sh):
    hz = Y(.56)
    o = village(hz)
    o += popin(sign(X(.5), Y(.13), 'INUNAKIDANI', size=44, fill=GOLD), wt(sh, 'Inunakidani'), (X(.5), Y(.13)))
    o += boxpop(sh, X(.5), Y(.23), 'FOUNDED 1691', '1691', fill=GREEN, size=48)
    o += popin(caps(X(.5), Y(.7) - 10, 'REAL', 60, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'really'), (X(.5), Y(.68)))
    return S(sh, o, 'pull')
@b
def _i11(sh):
    st, en, d = span(sh)
    hz = Y(.56)
    t = wt(sh, 'dam')
    o = village(hz)
    o += G(f'<rect x="-200" y="{hz + 160}" width="{W() + 400}" height="{H()}" fill="#3E6F8E" opacity=".88"/>' + waves(hz + 190, '#FFFFFF', 3, 5, .35),
           [[0, {'ty': 0}], [t, {'ty': 0}], [min(d, t + 1.6), {'ty': -430}, 'io']])
    o += boxpop(sh, X(.5), Y(.13), 'MERGED 1889', '1889', fill='#5E6B78', size=48)
    o += popin(sign(X(.5), Y(.24), 'DAM RESERVOIR', size=40, fill='#DCE6F0'), t, (X(.5), Y(.24)))
    fx('whoosh', sh, t, .4)
    return S(sh, o, 'push', 1.04)
@b
def _i12(sh):
    hz = Y(.4)
    o = mountains(hz=hz) + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#3E6F8E"/>' + waves(hz + 30, '#FFFFFF', 4, 7, .4)
    o += ''.join(f'<path d="M{X(f) - 40} {Y(.56)} L{X(f)} {Y(.52)} L{X(f) + 40} {Y(.56)}" fill="none" stroke="#2A4E66" stroke-width="6"/>' for f in (.3, .55, .75))
    o += popin(caps(X(.5), Y(.14), 'REAL VILLAGE', 52, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'real'), (X(.5), Y(.14)))
    o += popin(stamp(X(.5), Y(.66), 'NO ROAD', RED, 56), wt(sh, 'drive'), (X(.5), Y(.66)))
    return S(sh, o, 'push', 1.06)
@b
def _i14(sh):
    ln = line(sh)
    o = host_wall() + g(X(.2), Y(.42), .45, tunnel(0, 0, 1, sealed=True, night=False)) + host(X(.58), H() * 1.2, 3.4, expr='talk', arms='point_l', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'follow'), (X(.5), Y(.14)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
