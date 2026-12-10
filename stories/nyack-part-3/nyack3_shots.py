"""Chapter Short 'Nyack, part 3: the ghost that woke Cynthia'. Reuses the long video's builders; new ones where the Short differs."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'stambovsky-v-ackley'))
import stambovsky_shots as L
from stambovsky_shots import *

B3 = {}
def b3(fn): B3[fn.__name__.split('_', 1)[1]] = fn; return fn


def shaking_bed(sh, label_t=None):
    st, en, d = span(sh)
    bx, by = X(.5), Y(.72)
    keys = []
    for k in range(int(d / .9)): keys += shake(.3 + k * .9, 7, .5)
    keys.sort(key=lambda x: x[0])
    for k in range(int(d / .9)): cue('thud', st + .3 + k * .9, .25)
    o = bedroom() + G(sleeper(bx, by + 10, 420), keys, (bx, by))
    if label_t is not None: o += label(sh, X(.5), Y(.2), 'Cynthia', (bx - 120, by - 120), label_t)
    return o


@b3
def _n01(sh):
    t = wt(sh, 'school')
    return S(sh, shaking_bed(sh) + popin(sign(X(.5), Y(.42), 'SCHOOL DAY', size=56, fill='#F2EEE4', col=RED), t, (X(.5), Y(.42))), 'push', 1.08)
@b3
def _n02(sh):
    t = wt(sh, 'spring')
    o = info_bg() + calendar(X(.5), Y(.42), 'APRIL', w=480) + G(f'<ellipse cx="{X(.5)}" cy="{Y(.42) + 38}" rx="220" ry="34" fill="none" stroke="{RED}" stroke-width="7"/>', draw(t, .5))
    o += popin(price_box(X(.5), Y(.66), 'SPRING BREAK', fill=GREEN, size=50), t + .3, (X(.5), Y(.66))); fx('ding', sh, t + .3)
    return S(sh, o, 'push', 1.06)
@b3
def _n03(sh): return t_place(sh, house_scene(), 'Nyack, 1960s.')
@b3
def _n05(sh):
    return t_close(sh, dict(KID, expr='smug'), 'basically:\nyour house\nis haunted.', False, house_scene(), s=2.4)
@b3
def _n10(sh):
    o = bedroom() + bed(X(.5), FY + 10) + person(X(.55), FY - 60, P * .9, expr='determined', arms='up', **CYNTHIA)
    o += gbub(sh, X(.5), Y(.18), 'basically:\nNo school!\nLet me sleep!', (X(.55), Y(.4)), wt(sh, 'Cynthia'), 46)
    return S(sh, o)
@b3
def _n11(sh):
    bx, by = X(.5), Y(.72)
    sun = popin(f'<circle cx="{X(.82)}" cy="{Y(.2)}" r="60" fill="#F7E07A" stroke="{INK}" stroke-width="4"/>', .3, (X(.82), Y(.2)))
    still = popin(price_box(X(.5), Y(.36), 'NO SHAKE', fill='#5E6B78', size=50), wt(sh, 'not'), (X(.5), Y(.36)))
    return S(sh, bedroom(night=False) + sun + sleeper(bx, by + 10, 420, 'smug_closed') + still)
@b3
def _n13(sh):
    t = wt(sh, '3')
    o = ackley_hall(night=True)
    for i, (x, k) in enumerate(((.22, 'soldier'), (.5, 'lady'), (.78, 'soldier'))):
        o += G(ghost(X(x), FY + 10, P * .95, k, 'happy', .62, flip=i == 2), pop(.2 + i * .35), (X(x), FY - 150))
    o += popin(price_box(X(.5), Y(.2), '3 GHOSTS', fill='#3E6FA8', size=64), t, (X(.5), Y(.2))); fx('ding', sh, t)
    t2 = wt(sh, 'Revolutionary')
    o += popin(price_box(X(.5), Y(.33), 'REVOLUTIONARY WAR ERA', fill='#5E6B78', size=34), t2, (X(.5), Y(.33)))
    return S(sh, o)
@b3
def _n14(sh):
    st, en, d = span(sh)
    lad = f'<path d="M{X(.3) - 50} {FY} L{X(.3) - 30} {FY - 260} M{X(.3) + 50} {FY} L{X(.3) + 30} {FY - 260}" stroke="#A87A4A" stroke-width="10"/>' + ''.join(f'<path d="M{X(.3) - 46 + k * 3} {FY - 40 - k * 50} H{X(.3) + 46 - k * 3}" stroke="#A87A4A" stroke-width="8"/>' for k in range(5))
    o = ackley_hall() + lad + person(X(.3), FY - 180, P * .85, expr='surprised', arms='up', look=4, **HELEN)
    gh = f'<g opacity=".62">' + person(0, 0, 1, skin=GHOST_SKIN, suit=('#B8C8D8', '#9AAEC2'), hair='side', hair_col='#E4ECF0', tie=None, shirt='#FFFFFF', expr='happy', stance='sit', look=-5, extras=coat_buttons() + tricorn()) + '</g>'
    o += G(g(X(.7), FY - 80, P * .9, gh), [[0, {'o': 0}], [.5, {'o': 1}]] + wiggle(.6, d, 6, .9), (X(.7), FY - 60))
    o += popin(bubble(X(.7), Y(.3), 'no chair!', None, 48, kf=[]), wt(sh, 'chair'), (X(.7), Y(.2)))
    return S(sh, o)
@b3
def _n15(sh):
    o = info_bg()
    t1, t2 = wt(sh, 'Silver'), wt(sh, 'Baby')
    o += popin(tongs(X(.5), Y(.3), 2.4), t1, (X(.5), Y(.3))) + popin(caps(X(.5), Y(.4), 'SUGAR TONGS', 40, '#FFFFFF'), t1 + .2, (X(.5), Y(.4)))
    o += popin(ring(X(.38), Y(.56), 2.2), t2, (X(.38), Y(.56))) + popin(ring(X(.62), Y(.56), 2.2), t2 + .2, (X(.62), Y(.56))) + popin(caps(X(.5), Y(.66), 'BABY RINGS', 40, '#FFFFFF'), t2 + .3, (X(.5), Y(.66)))
    fx('ding', sh, t1, .4); fx('ding', sh, t2, .4)
    o += popin(gift_box(X(.5), Y(.16), 1.2), .1, (X(.5), Y(.14)))
    return S(sh, o)
@b3
def _n16(sh):
    return t_close(sh, dict(HELEN, expr='happy'), 'I feel comforted\nby their presence.\nI feel protected.', True, ackley_hall(), s=2.1)
@b3
def _n17(sh):
    t = wt(sh, '1977')
    w, h, cx, cy = 440, 580, X(.5), Y(.42)
    mag = (f'<g transform="rotate(-3 {cx} {cy})"><rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="#F4EFE2" stroke="{INK}" stroke-width="{LW2}"/>'
           f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h * .16}" fill="#B23A3A" stroke="{INK}" stroke-width="{LW2}"/>'
           + caps(cx, cy - h / 2 + h * .08, 'MAY 1977', 44, '#FFFFFF') + caps(cx, cy - h * .2, 'A FAMILY AND\nITS GHOSTS', 40)
           + g(cx, cy + h * .3, .42, victorian(0, 0, 1, False)) + '</g>')
    o = rays_bg('#B23A3A', '#C9504A') + popin(mag, .15, (cx, cy)) + popin(price_box(X(.5), Y(.84), '1977', fill='#5E6B78', size=44), t, (X(.5), Y(.84)))
    fx('paper', sh, .15)
    return S(sh, o, 'push', 1.08)
@b3
def _n18(sh):
    st, en, d = span(sh)
    t = wt(sh, 'court')
    gav = G(g(X(.72), Y(.62), 1.3, f'<rect x="-70" y="-24" width="140" height="48" rx="10" fill="#6B452E" stroke="{INK}" stroke-width="4"/><rect x="-8" y="20" width="16" height="110" fill="#6B452E" stroke="{INK}" stroke-width="3"/>'),
            [[0, {'r': -40}], [t, {'r': -40}], [t + .18, {'r': 0}, 'i']], (X(.72), Y(.66)))
    fx('thud', sh, t + .18, .9)
    return S(sh, courtroom([RUBIN, SMITH, LEHNER], ['neutral', 'neutral', 'neutral']) + gav + G(person(X(.2), Y(.98), 1.3, expr='worried', **HELEN), [], None), 'push', 1.08)
@b3
def _n19(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.05, 2.6, expr='grin', arms='up', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), .2, (X(.5), Y(.14)))
    o += popin(sign(X(.5), Y(.32), 'COURT CASE:\nON THE CHANNEL', size=40, fill='#F2EEE4'), wt(sh, 'court'), (X(.5), Y(.32)))
    return S(sh, o)


MAP = {'n04': 'c1_02', 'n06': 'c1_09', 'n08': 'c1_12', 'n09': 'c1_13'}


def build(sh, meta):
    k = meta.get('kind')
    if k == 'card': return t_card(sh, wrap(ltext(sh), 16))
    sid = sh['id']
    return B3[sid](sh) if sid in B3 else L.B[MAP[sid]](sh)
