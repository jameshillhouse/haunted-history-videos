"""Short: The Dybbuk Box (9:16). Legend and a confessed hoax. Real people are generic cast with labels; Post Malone is never drawn.
No real logos or site UIs: the auction page and magazine are generic."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost'))
sys.path.insert(0, os.path.join(_D, '..', 'lizzie-borden'))
from lizzie_shots import *
B.clear()

MANNIS = dict(skin='peach', suit=('#4E6B45', '#3E5636'), hair='swoop', hair_col='brown', beard='brown', tie=None, lapels=False)
HAXTON = dict(skin='white', suit='grey', hair='side', hair_col='grey', glasses=True, tie='#2F3D5C')
BAGANS = dict(skin='white', suit='black', hair='spiky', hair_col='black', tie=None, lapels=False)
ATTORNEY = dict(skin='white', suit='navy', hair='bald', hair_col='grey', moustache='grey', tie='#C0392F', extras=briefcase())
HAG = dict(skin=('#8A8F96', '#6E737A'), suit=('#4A4E56', '#3A3E46'), hair='long', hair_col='#C9CED4', tie=None, lapels=False)


def cabinet(x, y, s=1, glow=False, open_=False):
    o = ''
    if glow: o += '<ellipse cx="0" cy="-110" rx="150" ry="150" fill="#9BE07A" opacity=".2"/>'
    o += (f'<path d="M-70 0 V-14 M70 0 V-14" stroke="{INK}" stroke-width="8"/>'
          f'<rect x="-80" y="-220" width="160" height="206" rx="6" fill="#7A5236" stroke="{INK}" stroke-width="{LW2}"/>'
          f'<rect x="-90" y="-236" width="180" height="22" rx="4" fill="#5E3C29" stroke="{INK}" stroke-width="3"/>')
    if open_:
        o += (f'<rect x="-66" y="-204" width="132" height="176" fill="#2A1E16" stroke="{INK}" stroke-width="2.4"/>'
              f'<path d="M-66 -204 L-120 -190 V-40 L-66 -28 Z" fill="#8A6240" stroke="{INK}" stroke-width="3"/><path d="M66 -204 L120 -190 V-40 L66 -28 Z" fill="#8A6240" stroke="{INK}" stroke-width="3"/>'
              f'<path d="M-66 -116 H66" stroke="#5E3C29" stroke-width="6"/>')
    else:
        o += (f'<rect x="-66" y="-204" width="64" height="176" fill="#8A6240" stroke="{INK}" stroke-width="2.4"/><rect x="2" y="-204" width="64" height="176" fill="#8A6240" stroke="{INK}" stroke-width="2.4"/>'
              f'<circle cx="-12" cy="-116" r="5" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><circle cx="12" cy="-116" r="5" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>'
              + text(0, -250, '', 10))
    return g(x, y, s, o)


def listing_page(w, h, help_me=False):
    o = (f'<rect width="{w}" height="{h}" fill="#F6F5F2"/><rect width="{w}" height="{h * .1:.0f}" fill="#C9D6E2"/>' + caps(w * .5, h * .05, 'ONLINE AUCTION', h * .045, '#2F3D5C')
         + f'<rect x="{w * .06:.0f}" y="{h * .14:.0f}" width="{w * .4:.0f}" height="{h * .3:.0f}" fill="#E9E1CF" stroke="{INK}" stroke-width="2"/>'
         + g(w * .26, h * .42, h * .0011, cabinet(0, 0, 1))
         + caps(w * .72, h * .2, 'HAUNTED\nWINE CABINET', h * .04, INK)
         + ''.join(f'<rect x="{w * .06:.0f}" y="{h * (.5 + i * .05):.0f}" width="{w * (.86 - (i % 3) * .1):.0f}" height="{h * .018:.0f}" rx="3" fill="#C9C6BF"/>' for i in range(7)))
    if help_me: o += text(w * .5, h * .9, 'Help me.', h * .07, SCRIPT, RED)
    return o


def wisp(x, y, s=1):
    return g(x, y, s, f'<path d="M-60 80 Q-90 0 -40 -60 Q0 -110 40 -60 Q90 0 60 80 Q40 50 20 90 Q0 50 -20 90 Q-40 50 -60 80 Z" fill="#DCEBF2" stroke="{INK}" stroke-width="3" opacity=".85"/>'
                      f'<ellipse cx="-16" cy="-30" rx="7" ry="10" fill="{INK}"/><ellipse cx="16" cy="-30" rx="7" ry="10" fill="{INK}"/>')


def penny(x, y, s=1): return g(x, y, s, f'<circle r="22" fill="#B8733A" stroke="{INK}" stroke-width="3"/><circle r="14" fill="none" stroke="#8A5226" stroke-width="2"/>')
def hairlock(x, y, s=1, col='#D9B062'): return g(x, y, s, f'<path d="M0 -40 Q30 -20 0 0 Q-30 20 0 40" stroke="{col}" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M0 -40 Q30 -20 0 0 Q-30 20 0 40" stroke="{INK}" stroke-width="2" fill="none"/>')
def rosebud(x, y, s=1): return g(x, y, s, f'<path d="M0 0 V60" stroke="#5E6440" stroke-width="6"/><path d="M-16 0 Q0 -40 16 0 Q0 14 -16 0 Z" fill="#8A3F4A" stroke="{INK}" stroke-width="3"/>')
def cup(x, y, s=1): return g(x, y, s, f'<path d="M-30 -60 H30 Q30 -10 0 -6 Q-30 -10 -30 -60 Z" fill="{GOLD}" stroke="{INK}" stroke-width="3"/><path d="M0 -6 V20 M-20 22 H20" stroke="{INK}" stroke-width="6"/>')
def candlestick(x, y, s=1): return g(x, y, s, f'<path d="M-6 -80 V0 M-40 10 L0 0 L40 10 M-30 18 L0 0 L30 18" stroke="#2B2C30" stroke-width="8" stroke-linecap="round"/><rect x="-14" y="-92" width="28" height="14" fill="#2B2C30" stroke="{INK}" stroke-width="2"/>')


def jet(x, y, s=1, rot=0):
    return g(x, y, s, f'<path d="M-160 0 Q-150 -30 -100 -30 H120 Q170 -24 180 0 Q170 24 120 24 H-100 Q-150 24 -160 0 Z" fill="#F4F4F2" stroke="{INK}" stroke-width="{LW2}"/>'
                      f'<path d="M-10 0 L-60 90 H-20 L50 0 Z M-120 -26 L-150 -90 H-120 L-80 -26 Z" fill="#C9CED4" stroke="{INK}" stroke-width="3"/>'
                      + ''.join(f'<circle cx="{-60 + i * 36}" cy="-6" r="8" fill="#8FA6B6" stroke="{INK}" stroke-width="2"/>' for i in range(6)), rot=rot)


def museum(dark=True):
    hz = Y(.8)
    return (fill_bg('#2E2A36' if dark else '#5E5A6E') + ''.join(f'<rect x="{x}" y="{Y(.14)}" width="120" height="150" fill="#3E3A46" stroke="{INK}" stroke-width="3"/>' for x in range(-30, int(W()) + 60, 170))
            + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#1E1A24"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>')


def glass_case(x, y, s=1):
    return g(x, y, s, f'<rect x="-120" y="-80" width="240" height="80" fill="#4A3A30" stroke="{INK}" stroke-width="3"/>'
                      + cabinet(0, -80, .9, glow=True)
                      + f'<rect x="-130" y="-380" width="260" height="300" fill="#BFE6FF" opacity=".18" stroke="#DDEEFF" stroke-width="4"/>'
                      f'<path d="M-90 -360 L-40 -100 M-40 -360 L0 -160" stroke="#FFFFFF" stroke-width="8" opacity=".3"/>')


@b
def _h01(sh):
    o = fill_bg('#232326') + stage(X(.5), Y(.62)) + G(cabinet(X(.5), Y(.62), 1.6, glow=True), fade(0, .4))
    o += boxpop(sh, X(.5), Y(.14), "WORLD'S MOST\nHAUNTED OBJECT", 'haunted', fill='#5B4A7A', size=40)
    o += slam_stamp(sh, X(.5), Y(.7), 'MADE UP?', wt(sh, 'made'), size=60)
    fx('boom', sh, .05, .4)
    return S(sh, o, 'push', 1.06)
@b
def _h02(sh):
    o = wall_paper('#B9A98A') + monitor(X(.5), Y(.4), 560, 420, listing_page(560, 420))
    return t_place(sh, o, 'Online, 2003.')
@b
def _h03(sh):
    o = wall_paper('#C9B89A') + table(X(.5), FY - 60, 600) + cabinet(X(.66), FY - 60, .9) + person(X(.28), FY + 30, P, expr='smug', look=4, arms='present', **MANNIS)
    scroll = f'<rect x="{X(.3)}" y="{Y(.12)}" width="{X(.4)}" height="{Y(.3)}" fill="#F7F1DE" stroke="{INK}" stroke-width="3"/>' + ''.join(f'<path d="M{X(.33)} {Y(.15) + k * 22} H{X(.67)}" stroke="#9A9488" stroke-width="3"/>' for k in range(int(Y(.26) / 22)))
    o += G(scroll, [[0, {'sy': 0}], [wt(sh, 'long'), {'sy': 0}], [wt(sh, 'long') + .6, {'sy': 1}, 'o']], (X(.5), Y(.12)))
    o += label(sh, X(.24), Y(.46), 'Kevin Mannis', (X(.28), Y(.53)), wt(sh, 'Kevin'))
    return S(sh, o, 'push')
@b
def _h04(sh):
    o = wall_paper('#C9B89A') + person(X(.3), FY + 30, P, expr='talk', arms='present', look=5, **MANNIS)
    o += thought(X(.6), Y(.28), 380, 300, cabinet(X(.6), Y(.36), .7, glow=True), trail=(X(.36), Y(.44)))
    o += boxpop(sh, X(.72), Y(.52), 'LIVED TO 103', '103', fill='#5E6B78', size=36)
    o += popin(sign(X(.5), Y(.1), 'HE SAID', size=36, fill='#F2EBD0'), .2, (X(.5), Y(.1)))
    return S(sh, o, 'push')
@b
def _h05(sh):
    o = info_bg() + G(wisp(X(.5), Y(.42), 2.2), bob(0, 8, 14, 1.4)) + popin(sign(X(.5), Y(.14), 'DYBBUK', size=56, fill='#F2EBD0'), .1, (X(.5), Y(.14)))
    o += boxpop(sh, X(.5), Y(.66), 'A SPIRIT THAT CLINGS', 'clings', fill='#5B4A7A', size=36)
    return S(sh, o, 'push', 1.05)
@b
def _h06(sh):
    o = wall_paper('#3D4A63') + cabinet(X(.5), Y(.74), 1.6, open_=True)
    items = [(penny, X(.2), Y(.2), 'pennies'), (hairlock, X(.5), Y(.2), 'hair'), (rosebud, X(.8), Y(.18), 'rosebud'), (cup, X(.3), Y(.4), 'cup'), (candlestick, X(.72), Y(.4), 'candlestick')]
    for f_, x, y, w_ in items:
        o += popin(f_(x, y, 2.0), wt(sh, w_), (x, y)); fx('pop', sh, wt(sh, w_), .4)
    return S(sh, o, 'push')
@b
def _h07(sh):
    o = bedroom(True) + thought(X(.5), Y(.24), 460, 360, g(X(.5), Y(.36), .85, person(0, 0, 1, expr='angry', **HAG)), trail=(X(.5), Y(.48)))
    stink = ''.join(f'<path d="M{X(.2) + k * 40} {Y(.66)} q14 -24 0 -48 q-14 -24 0 -48" stroke="#9BC45A" stroke-width="6" fill="none"/>' for k in range(3))
    o += G(stink, fade(wt(sh, 'smell'), .4)) + boxpop(sh, X(.74), Y(.5), 'CAT URINE?', 'cat', fill='#6B7A3A', size=34)
    return S(sh, o, 'push')
@b
def _h08(sh):
    o = wall_paper('#B9A98A') + monitor(X(.5), Y(.4), 560, 480, listing_page(560, 480, True))
    return S(sh, o + gbub(sh, X(.5), Y(.68), 'Help me.', t0=wt(sh, 'two'), size=56), cam=push(span(sh)[2], 1.2), o=(X(.5), Y(.55)))
@b
def _h09(sh):
    o = t_compare(sh, ('$140', '#5E6B78', '140'), ('$280', GREEN, '280'), 'TO JASON HAXTON')
    return o
@b
def _h10(sh):
    hz = Y(.74)
    o = fill_bg('#1E2A44') + stars(40) + f'<rect x="{X(.1)}" y="{Y(.28)}" width="{X(.8)}" height="{hz - Y(.28)}" fill="#7C2F35" stroke="{INK}" stroke-width="{LW2}"/>'
    o += f'<rect x="{X(.06)}" y="{Y(.3)}" width="{X(.88)}" height="{Y(.14)}" fill="#F2EBD0" stroke="{INK}" stroke-width="{LW2}"/>' + caps(X(.5), Y(.37), 'HORROR MOVIE\nBASED ON A BOX', 36)
    o += ''.join(f'<circle cx="{X(.08) + k * 44}" cy="{Y(.3) - 10}" r="8" fill="#F7D35C" stroke="{INK}" stroke-width="2"/>' for k in range(14))
    o += door(X(.38), hz - 180, 160, 180, '#3A2A20') + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#3B3F47"/>'
    o += boxpop(sh, X(.5), Y(.14), '2012', '2012', fill=RED, size=60)
    return S(sh, o, 'pull')
@b
def _h11(sh):
    o = museum() + glass_case(X(.6), Y(.74), 1.15) + person(X(.22), FY + 50, P * .95, expr='grin', arms='present', look=5, **BAGANS)
    o += popin(sign(X(.5), Y(.12), "WORLD'S MOST\nHAUNTED OBJECT", size=34, fill='#F2EBD0'), wt(sh, 'world'), (X(.5), Y(.12)))
    o += label(sh, X(.26), Y(.38), 'Zak Bagans', (X(.22), Y(.48)), wt(sh, 'Zak'))
    o += boxpop(sh, X(.7), Y(.26), 'LAS VEGAS', 'Las', fill='#5B4A7A', size=32)
    return S(sh, o, 'push')
@b
def _h12(sh):
    o = fill_bg('#A9C9DA') + cloud(X(.2), Y(.12), .8) + G(jet(X(.5), Y(.38), 1.4, 12), shake(.3, 10, .6))
    o += ''.join(G(f'<path d="M{X(.3) + k * 30} {Y(.44)} l-30 26" stroke="#F7A23C" stroke-width="6" stroke-linecap="round"/>', flicker(0, 9, .3 + k * .05)) for k in range(3))
    o += boxpop(sh, X(.5), Y(.14), '2018', '2018', fill=RED, size=56) + crowd(-40, W() + 40, Y(.82), rows=2, s=1.1, seed=5)
    o += gbub(sh, X(.5), Y(.58), "basically: It's the box!", tail=(X(.4), Y(.7)), t0=wt(sh, 'blamed'), size=40)
    return S(sh, o, 'push')
@b
def _h13(sh):
    o = wall_paper('#C9C2B0') + document(X(.6), Y(.42), 300, 400, 'INPUT MAGAZINE', 8, rot=4) + person(X(.24), FY + 30, P * .95, expr='neutral', look=5, **MANNIS)
    o += boxpop(sh, X(.6), Y(.14), '2021', '2021', fill=RED, size=56) + label(sh, X(.24), Y(.38), 'Kevin Mannis', (X(.24), Y(.49)), .2)
    return S(sh, o, 'push')
@b
def _h14(sh): return close(sh, dict(MANNIS, expr='smug'), wall_paper('#C9C2B0'))
@b
def _h15(sh):
    o = yard() + table(X(.5), FY - 40, 560) + cabinet(X(.62), FY - 40, .8) + person(X(.86), FY + 60, P * .8, expr='neutral', flip=True, look=-4, **ATTORNEY)
    o += person(X(.2), FY + 60, P * .85, expr='smug', arms='hold', look=5, **MANNIS)
    o += post_sign(X(.42), Y(.52), 'YARD SALE', size=30) + label(sh, X(.76), Y(.34), 'an attorney', (X(.84), Y(.48)), wt(sh, 'yard'))
    o += boxpop(sh, X(.5), Y(.14), 'HE PUT THE ITEMS IN', 'put', fill=RED, size=34)
    return S(sh, o, 'push')
@b
def _h17(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='shrug', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'follow'), (X(.5), Y(.14)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
