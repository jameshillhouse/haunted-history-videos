"""Chapter Short: Greenbrier Ghost, part 3 (cut from Chapter 3 of the long video). Reuses the long video's cast, sets and Ch3 builders.
No body or injury is ever shown. Ghost claims are Mary Jane's account; her voiced line is her printed 1897 testimony."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost'))
from greenbrier_shots import *


def lab(sh, x, y, t, to, t0): return G(label(sh, x, y, t, to, t0), appear(max(0.01, t0)))
def snow(n=60): return ''.join(f'<circle cx="{(i * 97) % int(W())}" cy="{(i * 53) % int(H())}" r="3" fill="#FFFFFF" opacity=".8"/>' for i in range(n))


@b
def _h01(sh):
    st, en, d = span(sh)
    o = mary_bedroom() + person(X(.3), FYC + 30, P, expr='shocked', look=5, stance='sit', **MARY)
    o += G(gzona(X(.7), FYC, P, 'sad', 'point_l', .7), fade(.4, 1.0))
    o += popin(price_box(X(.5), Y(.16), '4 NIGHTS', fill='#3E4A6A', size=56), wt(sh, 'four'), (X(.5), Y(.16)))
    fx('boom', sh, .4, .4)
    return S(sh, o, 'push', 1.08)


@b
def _h02(sh): return t_place(sh, mountains(snow=True) + farmhouse(X(.5), FY, .95, snow=True) + snow(), 'Greenbrier County, 1897.')


@b
def _h03(sh):
    o = mary_bedroom() + person(X(.5), FYC + 30, P, expr='closed', arms='hold', stance='sit', **MARY)
    o += lab(sh, X(.5), Y(.14), 'Mary Jane Heaster', (X(.5), FYC + 30 - 290 * P), wt(sh, 'Mary'))
    return S(sh, o, 'push', 1.06)


@b
def _h06(sh): return close(sh, dict(MARY, expr='determined'), mary_bedroom())


@b
def _h07(sh):
    hz = Y(.7)
    o = plank_room(False, hz) + f'<rect x="{X(.06)}" y="{Y(.52)}" width="{X(.88)}" height="40" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'
    items = [('butter', .18, '<rect x="-34" y="-34" width="68" height="34" fill="#F7E07A" stroke="#161616" stroke-width="3"/>', 'BUTTER'),
             ('apple', .42, '<rect x="-26" y="-64" width="52" height="64" rx="8" fill="#8A4A2A" stroke="#161616" stroke-width="3"/>', 'APPLE\nBUTTER'),
             ('jellies', .66, '<rect x="-24" y="-60" width="48" height="60" rx="8" fill="#B03A5A" stroke="#161616" stroke-width="3"/>', 'JELLIES')]
    for w, x, svg, lab_ in items:
        o += popin(g(X(x), Y(.52), 1.2, svg) + caps(X(x), Y(.62), lab_, 38, '#FFFFFF', stroke=INK, sw=5), wt(sh, w), (X(x), Y(.5))); fx('pop', sh, wt(sh, w), .4)
    t = wt(sh, 'meat')
    o += popin(g(X(.86), Y(.52), .9, '<ellipse cx="0" cy="-8" rx="56" ry="14" fill="#FFFFFF" stroke="#161616" stroke-width="3"/>') + caps(X(.84), Y(.38), 'NO MEAT', 40, RED, stroke='#FFFFFF', sw=6), t, (X(.84), Y(.45)))
    o += caption(sh, 'Her account, 1897.', .1)
    return S(sh, o, 'push')


@b
def _h11(sh):
    o = office(night=False) + person(X(.5), FYC, P * 1.1, expr='neutral', arms='chin', **PRESTON)
    o += popin(text(X(.78), Y(.22), '?', 190, SCRIPT_B, RED), wt(sh, 'Nobody'), (X(.78), Y(.22)))
    o += popin(thought(X(.32), Y(.18), 240, 170, '', t='ghosts?', size=40), wt(sh, 'ghosts'), (X(.32), Y(.18)))
    return S(sh, o, 'push', 1.06)


@b
def _h13(sh):
    o = mountains(snow=True, dusk=True) + schoolhouse(X(.5), FY, 1.3, glow=True) + snow(30)
    o += lab(sh, X(.5), Y(.14), 'one-room schoolhouse', (X(.5), FY - 420), wt(sh, 'one'))
    return S(sh, o, 'pull')


@b
def _h14(sh): return news(sh, 'POST MORTEM\nORDERED', '"suspicious conduct and conversations"', 'suspicious', mast='MONROE WATCHMAN, 1897')


@b
def _h16(sh):
    o = host_say(sh, expr='talk', arms='point_r')
    o += popin(sign(X(.5), Y(.13), 'FOLLOW FOR PART 4', size=46, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.13)))
    return S(sh, o)


# ---- QA fixes (storyboard 2026-12-15)
def host_up(sh, expr='talk', arms='point_r'):
    ln = line(sh)
    return host_wall() + host(X(.5), H() * 1.2, 3.4, expr=expr, arms=arms, talk=(ln['t0'], ln['t1']))


@b
def _c3_02(sh):
    o = mary_bedroom() + person(X(.5), FYC + 30, P, expr='closed', arms='hold', stance='sit', **MARY)
    inner = gzona(X(.5), Y(.3), .55, 'happy', op=.9)
    return S(sh, o + thought(X(.5), Y(.22), 420, 330, inner, trail=(X(.5), Y(.42)), kf=pop(.3, .3)), 'push')


@b
def _c3_05(sh):
    o = fill_bg('#1E2A44') + stars(80, 6)
    for i, x in enumerate([.2, .4, .6, .8]):
        tt = wt(sh, 'Four') + i * .3
        o += popin(moon(X(x), Y(.36), 50) + caps(X(x), Y(.47), f'NIGHT\n{i + 1}', 40, '#FFFFFF'), tt, (X(x), Y(.4))); fx('ding', sh, tt, .35)
    o += boxpop(sh, X(.5), Y(.62), '4 VISITS', 'times', fill='#3E4A6A', size=60)
    return S(sh, o, 'push', 1.04)


@b
def _c3_10(sh):
    o = town() + person(X(.24), FYC + 40, P * .9, expr='determined', **MARY) + person(X(.7), FYC + 40, P * .9, expr='neutral', flip=True, look=-5, **PRESTON)
    o += lab(sh, X(.6), Y(.13), 'John Alfred\nPreston', (X(.7), FYC + 40 - 300 * P * .9), wt(sh, 'John'))
    o += popin(sign(X(.5), Y(.26), 'PROSECUTOR', size=40), wt(sh, 'prosecutor'), (X(.5), Y(.26)))
    return S(sh, o, 'pull')


@b
def _h14(sh):
    base = news(sh, 'POST MORTEM\nORDERED', '"suspicious conduct and conversations"', 'suspicious', mast='MONROE WATCHMAN, 1897')
    over = frame_svg(boxpop(sh, X(.5), Y(.64), 'SUSPICIOUS CONDUCT', 'suspicious', fill=RED, size=46) + boxpop(sh, X(.5), Y(.18), '1897', '1897', fill='#5E6B78', size=48), 'overlay')
    st, en, d = span(sh)
    return base + scene(st, en, over, bg='transparent', z=2)


@b
def _h16(sh):
    o = host_up(sh)
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR PART 4', size=48, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)
