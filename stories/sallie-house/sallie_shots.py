"""Short: The Sallie House (9:16). The child ghost is legend: one plain sentence, she is never drawn as hurt or ill,
only a toy on the step and a soft window glow. Tony's claims are told, not shown: no marks, no blood."""
import sys, os, random
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost'))
from greenbrier_shots import *
B.clear()

# ---------------------------------------------------------------- cast
FINNEY = dict(skin='white', suit='black', hair='side', hair_col='dark', moustache='dark', tie='#2B2C30', glasses=True)
TONY = dict(skin='peach', suit='blue', hair='swoop', hair_col='dark', tie=None, lapels=False)
DEBRA = dict(skin='peach', suit='pink', hair='long', hair_col='auburn', tie=None, lapels=False)
WRITER = dict(skin='white', suit='teal', hair='bun', hair_col='brown', glasses=True, tie=None, lapels=False)
CREWS = [dict(skin='white', suit='hoodie', hair='buzz', hair_col='dark', tie=None, lapels=False),
         dict(skin='white', suit='navy', hair='swoop', hair_col='blonde', tie=None, lapels=False)]
VISIT = [dict(skin='white', suit=k, hair=h, hair_col=c, tie=None, lapels=False) for k, h, c in (('orange', 'curly', 'brown'), ('green', 'long', 'blonde'), ('grey', 'side', 'black'))]


# ---------------------------------------------------------------- places and props
def cottage(x, y, s=1, night=False, glow=False, sale=None):
    """A small two-storey brick-red house with a gable and a porch. (x, y) = base centre."""
    win = '#F2D98B' if night else '#8FA6B6'
    o = [f'<rect x="-170" y="-300" width="340" height="300" fill="#B46A4E" stroke="{INK}" stroke-width="{LW2}"/>',
         ''.join(f'<path d="M-170 {yy} H170" stroke="#9A5A42" stroke-width="2"/>' for yy in range(-290, 0, 16)),
         f'<path d="M-192 -300 L0 -420 L192 -300 Z" fill="#4A4A52" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>',
         f'<rect x="-190" y="-130" width="380" height="16" fill="#E9E1CF" stroke="{INK}" stroke-width="3"/>',
         ''.join(f'<rect x="{px}" y="-114" width="12" height="114" fill="#E9E1CF" stroke="{INK}" stroke-width="2"/>' for px in (-180, -60, 48, 168)),
         door(-30, -110, 60, 110, '#5A3A2A')]
    for wx, wy in ((-130, -260), (70, -260), (-130, -100), (80, -100)):
        lit = '#FFF1C2' if (glow and (wx, wy) == (70, -260)) else win
        o.append(f'<rect x="{wx}" y="{wy}" width="60" height="70" fill="{lit}" stroke="{INK}" stroke-width="3"/><path d="M{wx + 30} {wy} V{wy + 70} M{wx} {wy + 35} H{wx + 60}" stroke="#F4F1EA" stroke-width="4"/>')
    if glow: o.insert(0, '<ellipse cx="100" cy="-225" rx="110" ry="90" fill="#FFF1C2" opacity=".25"/>')
    o.append(f'<rect x="-60" y="-344" width="120" height="30" rx="4" fill="#F4F1EA" stroke="{INK}" stroke-width="2"/>' + caps(0, -329, '508', 22))
    if sale:
        o.append(f'<rect x="196" y="-130" width="10" height="130" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="150" y="-190" width="140" height="70" fill="#FFFFFF" stroke="{RED}" stroke-width="5"/>' + caps(220, -155, 'FOR SALE', 24, RED))
    return g(x, y, s, ''.join(o))


def street_scene(night=False, glow=False, sale=None, s=1.05):
    hz = Y(.68)
    o = fill_bg(NIGHT_SKY if night else '#A9D3EA')
    if night: o += stars() + moon(X(.84), Y(.1), 30)
    else: o += cloud(X(.2), Y(.1), .8)
    o += tree(X(.06), hz, 1.2, night=night) + tree(X(.96), hz, 1.1, night=night)
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#2C3A3A" if night else "#7DA05E"}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += cottage(X(.5), hz + 4, s, night, glow, sale)
    return o + (overlay_dark(.15) if night else '')


def toy_bear(x, y, s=1):
    return g(x, y, s, f'<circle cx="0" cy="-30" r="24" fill="#B9865A" stroke="{INK}" stroke-width="3"/><circle cx="-18" cy="-50" r="9" fill="#B9865A" stroke="{INK}" stroke-width="2.4"/><circle cx="18" cy="-50" r="9" fill="#B9865A" stroke="{INK}" stroke-width="2.4"/>'
                      f'<ellipse cx="0" cy="8" rx="28" ry="24" fill="#B9865A" stroke="{INK}" stroke-width="3"/><circle cx="-8" cy="-32" r="3" fill="{INK}"/><circle cx="8" cy="-32" r="3" fill="{INK}"/><circle cx="0" cy="-24" r="4" fill="{INK}"/>')


def office97():
    hz = Y(.72)
    return (room('#D9CBA8', WOOD, hz, wainscot=Y(.5)) + bookshelf(X(.62), Y(.14), 230, Y(.5), 3)
            + f'<rect x="{X(.06)}" y="{Y(.2)}" width="160" height="120" fill="#F4F1EA" stroke="{INK}" stroke-width="3"/>' + caps(X(.06) + 80, Y(.2) + 60, 'DOCTOR', 28))


def stairs_hall(night=True):
    hz = Y(.74)
    o = fill_bg('#4A4458' if night else '#C9B89A') + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD_D}"/>'
    for i in range(8):
        x0, y0 = X(.1) + i * 70, hz - i * 56
        o += f'<rect x="{x0}" y="{y0 - 56}" width="{W()}" height="56" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'
    o += f'<path d="M{X(.1)} {hz - 120} L{X(.1) + 560} {hz - 120 - 448}" stroke="{WOOD_D}" stroke-width="12"/>'
    o += ''.join(f'<path d="M{X(.1) + i * 70 + 20} {hz - i * 56 - 56} V{hz - i * 56 - 140}" stroke="{WOOD_D}" stroke-width="5"/>' for i in range(8))
    return o + (overlay_dark(.2) if night else '')


def living(night=False):
    hz = Y(.74)
    return room('#C9B79A', WOOD, hz) + window(X(.6), Y(.16), 220, 200, 'night' if night else 'sky') + (overlay_dark(.2) if night else '')


def tv_cam(x, y, s=1):
    return g(x, y, s, f'<rect x="-60" y="-50" width="120" height="70" rx="10" fill="#2B2C30" stroke="{INK}" stroke-width="3"/><circle cx="74" cy="-15" r="26" fill="#4A4E56" stroke="{INK}" stroke-width="3"/>'
                      f'<circle cx="74" cy="-15" r="12" fill="#8FD0F0"/><circle cx="-46" cy="-36" r="6" fill="{RED}"/><path d="M-20 20 L-50 120 M0 20 V120 M20 20 L50 120" stroke="{INK}" stroke-width="5"/>')


def tv_set(cx, cy, w=420, h=320, inner=''):
    return (f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="24" fill="#6B452E" stroke="{INK}" stroke-width="{LW2}"/>'
            f'<rect x="{cx - w / 2 + 30}" y="{cy - h / 2 + 30}" width="{w - 120}" height="{h - 60}" rx="20" fill="#2E3A52" stroke="{INK}" stroke-width="3"/>{inner}'
            f'<circle cx="{cx + w / 2 - 45}" cy="{cy - 40}" r="14" fill="#C9C2B4" stroke="{INK}" stroke-width="2"/><circle cx="{cx + w / 2 - 45}" cy="{cy + 10}" r="14" fill="#C9C2B4" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M{cx - 60} {cy - h / 2} L{cx - 120} {cy - h / 2 - 90} M{cx + 20} {cy - h / 2} L{cx + 80} {cy - h / 2 - 90}" stroke="{INK}" stroke-width="4"/>')


def file_box(x, y, s=1):
    return g(x, y, s, f'<rect x="-80" y="-90" width="160" height="90" fill="#C9A77E" stroke="{INK}" stroke-width="3"/>'
                      + ''.join(f'<rect x="{-70 + k * 22}" y="{-110 + (k % 2) * 6}" width="18" height="40" fill="#F4F1EA" stroke="{INK}" stroke-width="1.6"/>' for k in range(7)))


def table(x, y, w=360):
    return f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="18" fill="{WOOD}" stroke="{INK}" stroke-width="3"/><rect x="{x - w / 2 + 14}" y="{y + 18}" width="{w - 28}" height="100" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>'


def laptop_front(cx, y, s=1): return laptop(cx, y, s, '#DCE6F0')


# ================================================================= builders
@b
def _h01(sh):
    o = street_scene(True, True)
    o += G(text(X(.5), Y(.16), '?', 180, SCRIPT_B, '#FFFFFF', stroke=INK, sw=8), pop(wt(sh, 'Nobody')), (X(.5), Y(.16)))
    fx('pop', sh, wt(sh, 'Nobody'), .5)
    return S(sh, o, cam=push(span(sh)[2], 1.12), o=(X(.5) + 100, Y(.4)))
@b
def _h02(sh):
    o = street_scene(False, False) + boxpop(sh, X(.5), Y(.12), 'BUILT 1867 - 1871', 'built', fill='#6B4A7A', size=44)
    return t_place(sh, o, 'Atchison, Kansas.')
@b
def _h03(sh):
    o = office97() + person(X(.42), FY + 10, P * 1.1, expr='neutral', arms='hold', look=4, **FINNEY) + desk(X(.42), FY - 90, 560, 400)
    o += label(sh, X(.5), Y(.12), 'Dr. Charles Finney', (X(.42), Y(.34)), wt(sh, 'Charles'))
    o += popin(sign(X(.78), Y(.6), 'LOCALS SAY', size=30, fill='#F2EBD0', rot=4), .3, (X(.78), Y(.6)))
    return S(sh, o, 'push', 1.05)
@b
def _h04(sh):
    st, en, d = span(sh)
    o = street_scene(True, False) + G(f'<rect x="{X(.5) + 74}" y="{Y(.68) - 255}" width="60" height="70" fill="#FFF1C2"/>', [[0, {'o': 1}], [d * .55, {'o': 1}], [d * .85, {'o': 0}]])
    o += toy_bear(X(.5) + 5, Y(.68) - 4, 1.0)
    o += popin(sign(X(.5), Y(.14), 'THE LEGEND', size=40, fill='#F2EBD0'), .2, (X(.5), Y(.14)))
    o += G(wtext(X(.5), Y(.22), 'Sallie', 56), pop(wt(sh, 'Sallie')), (X(.5), Y(.22)))
    return S(sh, o, cam=push(d, 1.15), o=(X(.5), Y(.6)))
@b
def _h05(sh):
    o = street_scene(False) + person(X(.3), Y(.74), P * .95, expr='happy', arms='hold', look=5, **TONY) + person(X(.72), Y(.74), P * .95, expr='happy', arms='hold', look=-5, flip=True, **DEBRA)
    o += g(X(.3), Y(.74) - 150, 1, f'<rect x="-50" y="-40" width="100" height="70" fill="#C9A77E" stroke="{INK}" stroke-width="3"/>') + g(X(.72), Y(.74) - 150, 1, f'<rect x="-50" y="-40" width="100" height="70" fill="#C9A77E" stroke="{INK}" stroke-width="3"/>')
    o += boxpop(sh, X(.5), Y(.12), '1993', '1993', fill='#6B4A7A', size=50)
    o += G(wtext(X(.26), Y(.26), 'Tony', 46) + wtext(X(.76), Y(.26), 'Debra', 46), pop(wt(sh, 'Tony')), (X(.5), Y(.26)))
    return S(sh, o, 'push', 1.05)
@b
def _h06(sh):
    o = stairs_hall() + person(X(.42), Y(.74) - 112, P * 1.1, expr='shocked', arms='shrug', **TONY)
    o += gbub(sh, X(.5), Y(.18), 'basically:\nWho pushed me?!', tail=(X(.42), Y(.36)), t0=wt(sh, 'shoved'), size=44)
    o += popin(sign(X(.24), Y(.66), 'HE SAID', size=32, fill='#F2EBD0', rot=-4), .2, (X(.24), Y(.66)))
    return S(sh, o, cam=shake(wt(sh, 'shoved'), 8, .3))
@b
def _h07(sh):
    o = living() + person(X(.28), FY + 20, P * .9, expr='determined', arms='hold', look=5, **CREWS[0]) + tv_cam(X(.28) + 120, FY - 80, 1.0)
    o += person(X(.74), FY + 20, P * .9, expr='surprised', flip=True, **CREWS[1])
    o += G(sign(X(.5), Y(.12), 'ON AIR', size=48, fill=RED, col='#FFFFFF'), [[0, {'o': 1}]] + [[.3 + k * .3, {'o': k % 2}, 'h'] for k in range(12)])
    o += G(wtext(X(.5), Y(.22), 'Sightings, 1990s', 46), pop(wt(sh, 'Sightings')), (X(.5), Y(.22)))
    return S(sh, o, 'pan')
@b
def _h08(sh):
    t1, t2 = wt(sh, '2006'), wt(sh, '2015')
    scr = (G(caps(X(.44), Y(.44), 'A HAUNTING', 34, '#FFFFFF'), [[0, {'o': 0}], [t1, {'o': 1}, 'h'], [t2, {'o': 0}, 'h']])
           + G(caps(X(.44), Y(.44), 'GHOST\nADVENTURES', 30, '#FFFFFF'), [[0, {'o': 0}], [t2, {'o': 1}, 'h']]))
    o = living(True) + tv_set(X(.5), Y(.44), 460, 340, scr) + boxpop(sh, X(.3), Y(.14), '2006', '2006', fill='#6B4A7A', size=48) + boxpop(sh, X(.7), Y(.14), '2015', '2015', fill='#6B4A7A', size=48)
    return S(sh, o, 'push', 1.06)
@b
def _h09(sh):
    o = street_scene(False, False, True) + boxpop(sh, X(.5), Y(.14), '$1 MILLION', 'million', fill=GREEN, size=56) + boxpop(sh, X(.5), Y(.25), '2016', '2016', fill='#6B4A7A', size=44)
    fx('coins', sh, wt(sh, 'million'), .5)
    return S(sh, o, 'push', 1.05)
@b
def _h10(sh):
    t = wt(sh, '499')
    o = street_scene(False, False, True) + price_box(X(.5), Y(.14), '$1 MILLION', fill='#5E6B78', size=56)
    o += G(f'<path d="M{X(.2)} {Y(.16)} L{X(.8)} {Y(.12)}" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>', draw(.1, .3))
    o += boxpop(sh, X(.5), Y(.26), '$499,000', None, tt=t, fill=RED, size=56) + boxpop(sh, X(.5), Y(.36), 'AUGUST 2016', 'August', fill='#6B4A7A', size=36)
    return S(sh, o, 'push', 1.05)
@b
def _h11(sh):
    o = fill_bg('#D9CBA8') + bookshelf(-20, Y(.04), 240, Y(.5), 9) + bookshelf(W() - 220, Y(.04), 240, Y(.5), 4) + table(X(.5), Y(.6), 600) + file_box(X(.3), Y(.6), 1.4) + file_box(X(.7), Y(.6), 1.2)
    o += slam_stamp(sh, X(.5), Y(.34), 'NO RECORD', wt(sh, 'evidence'), size=64)
    return S(sh, o, 'push', 1.05)
@b
def _h12(sh):
    l1 = sh['lines'][1]
    hx, hy, s_ = X(.5), Y(.54), 2.6
    o = room('#B9C3C9', WOOD, Y(.82)) + person(hx, feet_for(hy, s_), s_, expr='determined', talk=(l1['t0'], l1['t1']), **WRITER)
    o += G(say(X(.5), Y(.2), "There's no historical\nevidence that any of\nthem actually occurred.", 48, to=(X(.5), Y(.34))), appear(l1['t0']))
    o += label(sh, X(.5), Y(.72), 'The Ghost in My Machine blog, 2016', (X(.5), Y(.64)), .3)
    return S(sh, o, 'push', 1.05, o=(hx, hy))
@b
def _h14(sh):
    st, en, d = span(sh)
    o = street_scene(True, True, None, 1.2)
    o += ''.join(person(X(.22) + i * X(.28), Y(.74), P * .8, expr=['worried', 'surprised', 'worried'][i], back=True, **VISIT[i]) for i in range(3))
    o += ''.join(f'<path d="M{X(.22) + i * X(.28) + 30} {Y(.6)} L{X(.5) + (i - 1) * 60} {Y(.36)} L{X(.5) + (i - 1) * 60 + 50} {Y(.38)} Z" fill="#FFF3B0" opacity=".3"/>' for i in range(3))
    o += G(caps(X(.5), Y(.14), 'KNOCK KNOCK', 46, '#FFFFFF', stroke=INK, sw=6), pop(wt(sh, 'knock')), (X(.5), Y(.14)))
    fx('thud', sh, wt(sh, 'knock'), .5); fx('thud', sh, wt(sh, 'knock') + .3, .5)
    return S(sh, o, 'push', 1.06)
@b
def _h15(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='point_r', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
