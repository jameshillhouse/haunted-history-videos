"""One builder per shot. Import AFTER animlib.set_format(). Builders take sh (the shot's entry in vo_*.json)."""
import sys, textwrap
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib')); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'kit'))
from cc_shots import *
from cast import *

WIDE = W() > H()
FY = H() * (.88 if WIDE else .74)        # floor line for full figures
P = 1.15 if WIDE else 1.45               # default figure scale
TS = 40 if WIDE else 52                  # voiced line size


def X(f): return W() * f
def Y(f): return H() * f
def wrap(t, n=None): return '\n'.join(textwrap.wrap(t, n or (34 if WIDE else 18)))
def ltext(sh, i=0): return sh['lines'][i]['text'] if sh.get('lines') else ''
def fx(name, sh, t=0, gain=.6): cue(name, sh['start'] + t, gain)


def t_card(sh, text_, title=False, z=1):
    """Bigger cards than the kit default: titles 72, narration 62 (16:9)."""
    st, en, d = span(sh)
    if title: return scene(st, en, card(text_, 72 if WIDE else 66), z=z)
    ln = line(sh)
    return scene(st, en, card(text_, 62 if WIDE else 64, kf=typewrite(ln['t0'], max(ln['t0'] + .3, ln['t1'] - .1))), z=z, xout=sh.get('xout', 0))


def sleeper(bx, by, w=380, expr='closed'):
    """Bed with Cynthia asleep: head on the pillow, blanket over her body."""
    px, py = bx - w / 2 + 50, by - 104
    body = f'<g transform="translate({px + 108 * .55:.0f} {py + 6}) rotate(-90) translate(0 {-0:.0f})">{person(0, 0, .55, expr=expr, **CYNTHIA)}</g>'
    blanket = f'<path d="M{bx - w / 2 + 90} {by - 120} Q{bx} {by - 150} {bx + w / 2} {by - 112} V{by - 46} H{bx - w / 2 + 90} Z" fill="#C66B86" stroke="{INK}" stroke-width="{LW2}"/>'
    return bed(bx, by, w) + body + blanket


def S(sh, svg, cam='push', k=1.06, o=None, **kw):
    st, en, d = span(sh)
    if sh.get('xout') and 'xout' not in kw: kw['xout'] = sh['xout']
    if isinstance(cam, str):
        cam = {'push': push(d, k), 'pull': pull(d, 1.45, dur=min(2.6, d)), 'pan': pan(d, 60 if WIDE else 30, s=1.08),
               'none': None, 'punch': punch(min(.4, d * .2), 1.7, .6)}[cam]
    return scene(st, en, frame_svg(svg, sh['id']), cam=cam, cam_o=o, **kw)


def overlay_dark(a=.25): return f'<rect x="-200" y="-200" width="{W() + 400}" height="{H() + 400}" fill="#0E1630" opacity="{a}"/>'


def caption(sh, t, t0=.25): return place_caption(t, 40 if WIDE else 52, kf=type_cps(t0, t, 16))


def label(sh, x, y, t, to, t0=.3): return label_arrow(x, y, t, to, 34 if WIDE else 44, kf=type_cps(t0, t, 18))


def gbub(sh, x, y, t, tail=None, t0=None, size=None):
    t0 = line(sh)['t0'] if t0 is None else t0
    fx('pop', sh, t0)
    return bubble(x, y, t, tail=tail, size=size or (34 if WIDE else 44), kf=pop(t0))


def popin(svg, t, o): return G(svg, pop(t), o)


def lying(x, y, s, who, expr='closed'):
    return f'<g transform="translate({x} {y}) rotate(-90)">{person(0, 0, s, expr=expr, **who)}</g>'


def footsteps(sh, n=6, y=None):
    y = y or Y(.18)
    o = ''
    for i in range(n):
        x = X(.15) + i * (X(.7) / n)
        t = .2 + i * .3
        o += G(f'<ellipse cx="{x}" cy="{y + (14 if i % 2 else -14)}" rx="16" ry="26" fill="#2A2320" opacity=".7"/>', pop(t, .2), (x, y))
        cue('thud', sh['start'] + t, .25)
    return o


def ceiling_room(night=True):
    return (fill_bg('#3D4A63' if night else '#E9D7A8') + f'<rect x="-200" y="-200" width="{W() + 400}" height="{Y(.36) + 200}" fill="#D9D2C2"/>'
            + f'<path d="M-200 {Y(.36)} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>'
            + ''.join(f'<path d="M{x} -200 V{Y(.36)}" stroke="#BDB4A2" stroke-width="3"/>' for x in range(0, int(W()) + 100, 90))
            + (overlay_dark(.35) if night else ''))


def gift_box(x, y, s=1, col='#C0392F'):
    return g(x, y, s, f'<rect x="-40" y="-60" width="80" height="60" fill="{col}" stroke="{INK}" stroke-width="3"/><rect x="-46" y="-74" width="92" height="18" fill="{col}" stroke="{INK}" stroke-width="3"/>'
                      f'<path d="M0 -74 V0" stroke="{GOLD}" stroke-width="8"/><path d="M0 -74 C-30 -110 -40 -76 0 -74 C40 -76 30 -110 0 -74" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/>')


def tongs(x, y, s=1):
    return g(x, y, s, '<path d="M-60 0 L40 -16 M-60 0 L40 16" stroke="#D8DDE2" stroke-width="10" stroke-linecap="round"/>'
                      '<path d="M-60 0 L40 -16 M-60 0 L40 16" stroke="#161616" stroke-width="2" fill="none" opacity=".5"/>'
                      '<circle cx="44" cy="-17" r="11" fill="#D8DDE2" stroke="#161616" stroke-width="2.4"/><circle cx="44" cy="17" r="11" fill="#D8DDE2" stroke="#161616" stroke-width="2.4"/>')


def ring(x, y, s=1): return g(x, y, s, f'<circle r="20" fill="none" stroke="{GOLD}" stroke-width="8"/><circle r="20" fill="none" stroke="{INK}" stroke-width="1.6"/><circle cx="0" cy="-24" r="8" fill="#BFE6FF" stroke="{INK}" stroke-width="2"/>')


def coin(x, y, s=1): return g(x, y, s, f'<circle r="22" fill="{GOLD}" stroke="{INK}" stroke-width="3"/><circle r="14" fill="none" stroke="#9C7420" stroke-width="2"/>')


def magazine(cx, cy, w=300, h=400, rot=0):
    return (f'<g transform="rotate({rot} {cx} {cy})"><rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="#F4EFE2" stroke="{INK}" stroke-width="{LW2}"/>'
            f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h * .16}" fill="#B23A3A" stroke="{INK}" stroke-width="{LW2}"/>'
            + caps(cx, cy - h / 2 + h * .08, 'MAY 1977', w * .1, '#FFFFFF')
            + g(cx, cy + h * .22, .34, victorian(0, 0, 1, False))
            + caps(cx, cy - h * .2, 'OUR HAUNTED HOUSE\nON THE HUDSON', w * .075) + '</g>')


def judge_close(sh, who, text, side=1):
    return t_close(sh, who, wrap(text, 30 if WIDE else 16), True, courtroom(), side=side)


def spot(sh, who, lab, **k): return t_spot(sh, who, label=lab, **k)


# =============================================================== LONG FORM
B = {}


def b(fn): B[fn.__name__.split('_', 1)[1]] = fn; return fn


@b
def _o01(sh):
    fx('whoosh', sh)
    return S(sh, house_scene(night=True), 'pull')
@b
def _o02(sh):
    return S(sh, house_scene(night=True) + post_sign(X(.12), FY + 10, 'NYACK, NY', 26 if WIDE else 30), 'pan')
@b
def _o03(sh):
    st, en, d = span(sh)
    gav = G(g(X(.7), Y(.6), 1.4 if WIDE else 1.6, f'<rect x="-70" y="-20" width="140" height="40" rx="10" fill="{WOOD}" stroke="{INK}" stroke-width="4"/><rect x="-8" y="-6" width="16" height="130" fill="{WOOD_D}" stroke="{INK}" stroke-width="3"/>'),
            [[0, {'r': -30}], [d * .5, {'r': -30}], [d * .5 + .15, {'r': 6}, 'i'], [d * .5 + .3, {'r': 0}, 'o']], (X(.7), Y(.75)))
    fx('thud', sh, d * .5 + .15, .8)
    return S(sh, courtroom() + gav, cam=push(d, 1.12), o=(X(.7), Y(.6)))
@b
def _o04(sh): return t_card(sh, 'As a matter of law,\nthe house is haunted.')
@b
def _o05(sh): return S(sh, info_bg() + crowd(-40, W() + 40, FY, 3, 1.0 if WIDE else 1.3, seed=3) + popin(bubble(X(.5), Y(.25), 'Proof?', size=46), .3, (X(.5), Y(.25))))
@b
def _o06(sh): return S(sh, courtroom([RUBIN], ['smug']), 'push', 1.1, o=(X(.5), Y(.5)))
@b
def _o07(sh):
    worlds = [fill_bg('#B23A3A') + magazine(X(.5), Y(.5), 320, 420), fill_bg('#4A3324') + newspaper(X(.5), Y(.5), min(800, W() - 60), 480 if WIDE else 700, 'NYACK WALKING TOUR', 'a riverfront Victorian (with ghost)'),
              house_scene(), fill_bg('#8DA1B1') + crowd(-40, W() + 40, FY, 3, 1.2, seed=8)]
    return t_logo(sh, ' ', icon='none', montage=worlds)
@b
def _o08(sh):
    st, en, d = span(sh)
    return S(sh, house_scene(night=True) + G(ghost(X(.62), Y(.42), .35, 'lady', opacity=.0), [[0, {'o': 0}], [d * .6, {'o': 0}], [d * .6 + .3, {'o': 1}]]), cam=push(d, 1.5), o=(X(.6), Y(.45)))
@b
def _o09(sh): return S(sh, house_scene(shabby=True) + post_sign(X(.82), FY + 20, 'FOR SALE', 26), 'push')

TITLES = {}


def title(sh): return t_card(sh, sh.get('_title', ''), title=True)


# ---------------- CH1
@b
def _c1_01(sh): return t_place(sh, house_scene(shabby=True), 'Nyack, 1960s.')
@b
def _c1_01b(sh):
    st, en, d = span(sh)
    horse = g(X(.25), Y(.5), .5, f'<path d="M-60 0 Q-50 -50 0 -50 Q40 -60 60 -40 L70 -20 L50 -24 Q40 0 40 30 L30 30 L26 0 L-30 0 L-36 30 L-46 30 Z" fill="#161616"/><rect x="-14" y="-110" width="26" height="70" fill="#161616"/>')
    return S(sh, house_scene(night=True) + horse, cam=pan(d, -120 if WIDE else -60, s=1.15))
@b
def _c1_02(sh):
    o = house_scene(shabby=True) + person(X(.3), FY, P, expr='happy', arms='hold', **HELEN) + person(X(.42), FY, P, expr='neutral', arms='hold', **GEORGE)
    o += label(sh, X(.14), Y(.2), 'Helen', (X(.28), FY - 300 * P)) + label(sh, X(.56) if WIDE else X(.7), Y(.14), 'George', (X(.44), FY - 300 * P), .9)
    return S(sh, o)
@b
def _c1_03(sh):
    st, en, d = span(sh)
    sg = G(sign(X(.5), Y(.3), 'BOARDING HOUSE', size=34 if WIDE else 30, fill='#C9B98A'), [[0, {'r': 0}], [d * .5, {'r': 0}], [d * .5 + .4, {'r': 24, 'ty': 40}, 'i']], (X(.5) - 140, Y(.3)))
    return S(sh, ackley_hall() + sg)
@b
def _c1_04(sh):
    kids = ''.join(G(person(X(.15 + i * .14), FY, P * .7, skin='peach', suit=['green', 'blue', 'orange', 'pink', 'teal'][i], hair=['spiky', 'swoop', 'curly', 'long', 'bun'][i], hair_col=['brown', 'blonde', 'auburn', 'dark', 'blonde'][i], tie=None, lapels=False, expr='grin'),
                       slide(.2 + i * .15, dx=-80), (X(.15 + i * .14), FY)) for i in range(5))
    return S(sh, house_scene(shabby=True) + kids + person(X(.86), FY, P, expr='worried', **GEORGE))
@b
def _c1_05(sh):
    fence = ''.join(f'<rect x="{x}" y="{FY - 110}" width="22" height="110" fill="#F2EEE4" stroke="{INK}" stroke-width="3"/>' for x in range(-20, int(W()) + 40, 46)) + f'<rect x="-40" y="{FY - 80}" width="{W() + 80}" height="14" fill="#F2EEE4" stroke="{INK}" stroke-width="3"/>'
    return S(sh, house_scene(shabby=True) + person(X(.35), FY + 20, P * .75, **KID, expr='smug') + person(X(.6), FY + 20, P * .72, skin='white', suit='blue', hair='curly', hair_col='blonde', tie=None, lapels=False, expr='grin') + fence)
@b
def _c1_06(sh): return t_close(sh, dict(KID, expr='smug'), wrap(ltext(sh), 26 if WIDE else 16), True, house_scene(shabby=True), s=1.9 if WIDE else 2.4)
@b
def _c1_07(sh): return t_two(sh, dict(HELEN, expr='shocked', arms='hold'), dict(GEORGE, expr='shocked'), bg=ackley_hall())
@b
def _c1_08(sh): return t_card(sh, 'They found out anyway.')
@b
def _c1_09(sh): return S(sh, ceiling_room() + footsteps(sh, 7) + person(X(.5), FY, P, expr='worried', look=-3, **HELEN), 'push')
@b
def _c1_10(sh):
    st, en, d = span(sh)
    dr = G(door(X(.5) - 90, FY - 360, 180, 360, '#6B4A31'), [[0, {'sx': .35}], [d * .4, {'sx': .35}], [d * .4 + .25, {'sx': 1}, 'i']], (X(.5) - 90, FY))
    fx('thud', sh, d * .4 + .25, .9)
    return S(sh, ackley_hall(night=True) + f'<rect x="{X(.5) - 90}" y="{FY - 360}" width="180" height="360" fill="#0A0A10"/>' + dr, cam=push(d, 1.1), o=(X(.5), Y(.5)))
@b
def _c1_11(sh):
    st, en, d = span(sh)
    return S(sh, ackley_hall(night=True) + G(ghost(X(.62), FY, P * .9, 'soldier', 'neutral', .55), [[0, {'o': 0}], [.6, {'o': 0}], [1.4, {'o': 1}]]))
@b
def _c1_12(sh):
    st, en, d = span(sh)
    bx = X(.32) if WIDE else X(.5)
    by = Y(.8) if WIDE else Y(.72)
    keys = []
    for k in range(int(d / .9)): keys += shake(.4 + k * .9, 7, .5)
    keys.sort(key=lambda x: x[0])
    for k in range(int(d / .9)): cue('thud', st + .4 + k * .9, .25)
    o = bedroom() + G(sleeper(bx, by + 10, 380 if WIDE else 420), keys, (bx, by))
    o += label(sh, X(.66) if WIDE else X(.5), Y(.3) if WIDE else Y(.2), 'Cynthia', (bx - 120, by - 120), d * .5)
    return S(sh, o)
@b
def _c1_13(sh):
    st, en, d = span(sh)
    clk = (f'<circle cx="{X(.5)}" cy="{Y(.5)}" r="120" fill="#F2EEE4" stroke="{INK}" stroke-width="6"/><circle cx="{X(.5) - 90}" cy="{Y(.5) - 110}" r="36" fill="{GOLD}" stroke="{INK}" stroke-width="4"/><circle cx="{X(.5) + 90}" cy="{Y(.5) - 110}" r="36" fill="{GOLD}" stroke="{INK}" stroke-width="4"/>'
           f'<path d="M{X(.5)} {Y(.5)} V{Y(.5) - 80} M{X(.5)} {Y(.5)} L{X(.5) + 50} {Y(.5) + 20}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
           + g(X(.5), Y(.5) - 120, .45, f'<path d="M-60 0 Q-60 -120 0 -120 Q60 -120 60 0 L40 -16 L20 0 L0 -16 L-20 0 L-40 -16 Z" fill="#EEF5F9" stroke="{INK}" stroke-width="5"/><circle cx="-18" cy="-70" r="8" fill="{INK}"/><circle cx="18" cy="-70" r="8" fill="{INK}"/>'))
    return S(sh, info_bg() + G(clk, wiggle(.2, d - .3, 4, .12), (X(.5), Y(.5))) + gbub(sh, X(.78) if WIDE else X(.5), Y(.25) if WIDE else Y(.2), 'BRRRING!', None, .3), 'push')
@b
def _c1_14(sh): return S(sh, info_bg() + G(calendar(X(.5), Y(.5), 'APRIL', w=420 if WIDE else 480), [], None) + G(f'<ellipse cx="{X(.5)}" cy="{Y(.5) + 38}" rx="{190 if WIDE else 220}" ry="34" fill="none" stroke="{RED}" stroke-width="7"/>', draw(.5, .6)), 'push', 1.1)
@b
def _c1_15(sh): return S(sh, bedroom() + bed(X(.32) if WIDE else X(.5), FY + 10) + person(X(.36) if WIDE else X(.55), FY - 60, P * .9, expr='determined', arms='up', **CYNTHIA))
@b
def _c1_16(sh): return t_close(sh, dict(CYNTHIA, expr='determined'), wrap(ltext(sh), 22 if WIDE else 14), True, bedroom(), s=2.1 if WIDE else 2.6)
@b
def _c1_17(sh):
    bx = X(.32) if WIDE else X(.5); by = Y(.8) if WIDE else Y(.72)
    clk = g(X(.62) if WIDE else X(.8), Y(.62), .8, f'<rect x="-60" y="-40" width="120" height="70" rx="10" fill="#2B2B2E" stroke="{INK}" stroke-width="4"/>' + text(0, -5, '10:42', 40, CAPS, '#E05A4A'))
    return S(sh, bedroom(night=False) + sleeper(bx, by + 10, 380 if WIDE else 420, 'smug_closed') + popin(clk, .6, (X(.62), Y(.62))))
@b
def _c1_18(sh): return t_card(sh, wrap('A ghost that respects the school calendar.', 26))
@b
def _c1_19(sh):
    st, en, d = span(sh)
    tb = desk(X(.5), FY - 90, 640, 120)
    return S(sh, ackley_hall() + person(X(.2), FY, P, expr='surprised', **HELEN) + tb + popin(gift_box(X(.55), FY - 90, 1.3), d * .35, (X(.55), FY - 120)))
@b
def _c1_20(sh):
    st, en, d = span(sh)
    return S(sh, info_bg() + popin(tongs(X(.5), Y(.5), 2.6), .15, (X(.5), Y(.5))), cam=punch(.3, 1.4, .8), o=(X(.5), Y(.5)))
@b
def _c1_21(sh):
    o = info_bg()
    items = [ring(X(.22), Y(.48), 2), ring(X(.4), Y(.48), 2), coin(X(.6), Y(.48), 2), coin(X(.78), Y(.48), 2)] if WIDE else [ring(X(.3), Y(.4), 2), ring(X(.7), Y(.4), 2), coin(X(.3), Y(.58), 2), coin(X(.7), Y(.58), 2)]
    for i, it in enumerate(items):
        o += popin(it, .2 + i * .35, (X(.5), Y(.5))); fx('ding' if i < 2 else 'coins', sh, .2 + i * .35, .3)
    return S(sh, o)
@b
def _c1_22(sh):
    st, en, d = span(sh)
    return S(sh, info_bg() + G(tongs(X(.5), Y(.5), 2.6), [[0, {'o': 1, 's': 1}], [d * .45, {'o': 1, 's': 1}], [d * .45 + .3, {'o': 0, 's': 1.3}, 'o']], (X(.5), Y(.5))) + popin(text(X(.5), Y(.5), 'poof', 110, SCRIPT, '#FFFFFF'), d * .5, (X(.5), Y(.5))))
@b
def _c1_23(sh):
    st, en, d = span(sh)
    lad = f'<path d="M{X(.3) - 50} {FY} L{X(.3) - 30} {FY - 260} M{X(.3) + 50} {FY} L{X(.3) + 30} {FY - 260}" stroke="#A87A4A" stroke-width="10"/>' + ''.join(f'<path d="M{X(.3) - 46 + k * 3} {FY - 40 - k * 50} H{X(.3) + 46 - k * 3}" stroke="#A87A4A" stroke-width="8"/>' for k in range(5))
    o = ackley_hall() + lad + person(X(.3), FY - 180, P * .85, expr='happy', arms='up', **HELEN)
    o += G(ghost(X(.7), FY, P, 'soldier', 'happy', .6), [[0, {'o': 0}], [d * .4, {'o': 0}], [d * .4 + .8, {'o': 1}]])
    return S(sh, o)
@b
def _c1_24(sh):
    st, en, d = span(sh)
    gh = G(ghost(X(.5), FY + Y(.25), P * 1.8, 'soldier', 'happy', .62), [[0, {'o': 1, 'ty': 0}], [.5, {'ty': 10}], [.8, {'ty': 0}], [d * .7, {'o': 1}], [d * .7 + .5, {'o': 0}]], (X(.5), Y(.5)))
    return S(sh, ackley_hall() + gh)
@b
def _c1_25(sh): return t_close(sh, dict(HELEN, expr='happy', arms='hold'), None, bg=ackley_hall())
@b
def _c1_26(sh):
    tb = desk(X(.5), FY - 110, 700 if WIDE else 600, 160)
    fam = person(X(.25), FY - 20, P * .9, expr='happy', **HELEN) + person(X(.4), FY - 20, P * .9, expr='grin', **GEORGE) + person(X(.75), FY - 20, P * .8, expr='happy', **CYNTHIA)
    chair = G(chair_back(X(.58), FY - 110, w=110, h=170), [[0, {'tx': 0}], [1.2, {'tx': 0}], [1.6, {'tx': 30}, 'o']])
    return S(sh, ackley_hall() + fam + chair + tb)
@b
def _c1_27(sh): return t_card(sh, 'Friendly ghosts\nare still ghosts.')


# ---------------- CH2
@b
def _c2_01(sh):
    st, en, d = span(sh)
    cur = G(f'<rect x="{X(.42)}" y="{Y(.2)}" width="{X(.16)}" height="{Y(.35)}" fill="#7C2F35" stroke="{INK}" stroke-width="3"/>', [[0, {'sx': 0}], [d * .5, {'sx': 0}], [d * .5 + .4, {'sx': 1}, 'o']], (X(.42), Y(.3)))
    return S(sh, street('#B9AE9B', '#9FB0BC', seed=4) + f'<rect x="{X(.42)}" y="{Y(.2)}" width="{X(.16)}" height="{Y(.35)}" fill="#F2D98B" stroke="{INK}" stroke-width="3"/>' + cur)
@b
def _c2_02(sh):
    st, en, d = span(sh)
    tw_ = g(X(.55), FY - 110, 1.2, f'<rect x="-90" y="-40" width="180" height="50" rx="8" fill="#3E4656" stroke="{INK}" stroke-width="4"/><rect x="-60" y="-100" width="120" height="70" fill="#F7F5EE" stroke="{INK}" stroke-width="3"/>')
    return S(sh, ackley_hall() + person(X(.42), FY, P, expr='grin', arms='hold', **HELEN) + desk(X(.5), FY - 110, 420, 120) + tw_ + G(document(X(.55), FY - 210, 110, 90, 'GHOSTS', 2), typewrite(0, 1) and [[.3, {'ty': 30}], [d, {'ty': -10}, 'l']], (X(.55), Y(.5))))
@b
def _c2_03(sh): return S(sh, fill_bg('#B23A3A') + rays_bg('#B23A3A', '#C9504A') + popin(magazine(X(.5), Y(.5), 360 if WIDE else 460, 480 if WIDE else 620), .2, (X(.5), Y(.5))), 'push', 1.08)
@b
def _c2_04(sh): return t_news(sh, 'OUR HAUNTED HOUSE ON THE HUDSON', 'by Helen Ackley, May 1977', word='Haunted')
@b
def _c2_05(sh):
    st, en, d = span(sh)
    o = globe(X(.5), Y(.5), min(W(), H()) * .36)
    import random
    r = random.Random(3)
    for i in range(14):
        x, y = X(.5) + r.uniform(-1, 1) * min(W(), H()) * .26, Y(.5) + r.uniform(-1, 1) * min(W(), H()) * .2
        o += popin(f'<rect x="{x - 14}" y="{y - 18}" width="28" height="36" fill="#F4EFE2" stroke="{INK}" stroke-width="2"/><rect x="{x - 14}" y="{y - 18}" width="28" height="8" fill="#B23A3A"/>', .3 + i * .15, (x, y))
    return S(sh, o, 'push', 1.06)
@b
def _c2_05b(sh):
    o = fill_bg('#B23A3A') + magazine(X(.5), Y(.5), 360 if WIDE else 460, 480 if WIDE else 620, -4)
    ic = [(lying(0, 0, .3, CYNTHIA), 'bed'), (gift_box(0, 0, .8), 'gift'), (ghost(0, 0, .4, 'soldier'), 'soldier')]
    for i, (svg, _) in enumerate(ic):
        x, y = (X(.2 + i * .3), Y(.78)) if WIDE else (X(.5), Y(.22 + i * .0))
        if not WIDE: x, y = X(.2 + i * .3), Y(.88)
        o += popin(f'<circle cx="{x}" cy="{y - 40}" r="70" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/>' + g(x, y, 1, svg), line(sh)['words'][[0, 5, 11][i] if len(line(sh)['words']) > 11 else 0][1], (x, y - 40))
    return S(sh, o)
@b
def _c2_06(sh): return S(sh, ackley_hall(night=True) + ghost(X(.5), FY, P * 1.2, 'soldier', 'grin', .7, arms='present') + magazine(X(.5) + 150 * P, FY - 130 * P * 1.2, 110, 150, 8), 'push', 1.1, o=(X(.5), Y(.5)))
@b
def _c2_07(sh): return S(sh, house_scene() + newspaper(X(.5), FY - 20, 300 if WIDE else 360, 180, 'GHOSTS OF NYACK', rot=-8), 'pull')
@b
def _c2_08(sh):
    flag = f'<path d="M{X(.2)} {FY - 280} V{FY - 60}" stroke="{INK}" stroke-width="5"/><path d="M{X(.2)} {FY - 280} L{X(.2) + 90} {FY - 255} L{X(.2)} {FY - 230} Z" fill="{RED}" stroke="{INK}" stroke-width="3"/>'
    return S(sh, house_scene() + crowd(X(.25), X(.95), FY + 30, 2, .9 if WIDE else 1.1, seed=9) + person(X(.14), FY + 10, P, skin='white', suit='green', hair='side', hair_col='brown', expr='grin', arms='point_r') + flag, 'pan')
@b
def _c2_09(sh): return t_news(sh, 'NYACK HOMES WALKING TOUR', 'a riverfront Victorian (with ghost)', word='riverfront')
@b
def _c2_10(sh):
    card_ = (f'<rect x="{X(.5) - 260}" y="{Y(.5) - 200}" width="520" height="400" rx="16" fill="#FFFFFF" stroke="{INK}" stroke-width="4"/>'
             + caps(X(.5), Y(.5) - 150, 'FOR THE TOUR', 40) + caps(X(.5), Y(.5) - 70, 'RIVERFRONT VICTORIAN', 34)
             + caps(X(.5), Y(.5) - 10, 'BIG PORCH', 30, '#555') + caps(X(.5), Y(.5) + 40, 'RIVER VIEW', 30, '#555'))
    gh = popin(caps(X(.5), Y(.5) + 110, '(WITH GHOST)', 48, RED), wt(sh, 'brackets') if True else 1, (X(.5), Y(.5) + 110))
    return S(sh, info_bg() + card_ + gh + popin(ghost(X(.5) + 230, Y(.5) + 210, .5, 'lady', 'grin', .8), wt(sh, 'parking'), (X(.5) + 230, Y(.5) + 150)), cam=punch(wt(sh, 'brackets'), 1.4, .6), o=(X(.5), Y(.5) + 110))
@b
def _c2_11(sh):
    ppl = ''.join(person(X(x), FY + 30, P * .8, skin='white', suit=c, hair=hh, hair_col='brown', expr='surprised', look=4, back=False) for x, c, hh in ((.1, 'navy', 'side'), (.26, 'brown', 'curly'), (.84, 'green', 'bun')))
    return S(sh, house_scene() + ppl + crowd(X(.36), X(.74), FY + 60, 1, .8, seed=12), 'push', 1.04)
@b
def _c2_12(sh): return S(sh, host_wall() + host(X(.42) if WIDE else X(.5), H() * 1.3, 3.0 if WIDE else 3.4, expr='talk', talk=None) + say(X(.75) if WIDE else X(.5), Y(.18), ltext(sh), TS + 6, kf=appear(line(sh)['t0'])), cam=push(span(sh)[2], 1.04))
@b
def _c2_13(sh):
    ln = line(sh)
    return S(sh, host_wall() + host(X(.42) if WIDE else X(.5), H() * 1.3, 3.0 if WIDE else 3.4, expr='talk', arms='shrug', talk=(ln['t0'], ln['t1'])) +
             popin(price_box(X(.78) if WIDE else X(.25), Y(.25), 'THE TOWN', fill=GREEN, size=34), wt(sh, 'town'), (X(.78), Y(.25))) +
             popin(price_box(X(.78) if WIDE else X(.75), Y(.4) if WIDE else Y(.25), 'A NATIONAL MAGAZINE', fill=GREEN, size=30 if WIDE else 24), wt(sh, 'national'), (X(.78), Y(.4))))
@b
def _c2_14(sh):
    ln = line(sh)
    return S(sh, host_wall() + host(X(.5), H() * 1.35, 3.6 if WIDE else 4.0, expr='worried', talk=(ln['t0'], ln['t1'])), 'push', 1.1, o=(X(.5), Y(.4)))
@b
def _c2_15(sh):
    ln = line(sh)
    return S(sh, host_wall() + host(X(.35) if WIDE else X(.45), H() * 1.3, 3.0 if WIDE else 3.4, expr='smug', arms='point_r', talk=(ln['t0'], ln['t1'])) + popin(document(X(.8), Y(.45), 220, 280, 'CONTRACT', 6, rot=6), wt(sh, 'contract'), (X(.8), Y(.45))), xout=sh.get('xout', 0))


# ---------------- CH3
@b
def _c3_01(sh):
    st, en, d = span(sh)
    sg = G(post_sign(X(.2), FY + 20, 'FOR SALE', 28), [[0, {'ty': -400}], [.25, {'ty': -400}], [.55, {'ty': 0}, 'b']], (X(.2), FY))
    fx('thud', sh, .55, .7)
    return S(sh, house_scene() + sg + person(X(.82), FY, P, expr='neutral', **HELEN) + caption(sh, '1989.'))
@b
def _c3_02(sh): return spot(sh, dict(JEFF, expr='neutral', extras=briefcase()), 'Jeffrey Stambovsky')
@b
def _c3_03(sh): return t_place(sh, manhattan() + G(person(X(.5), FY, P, expr='happy', arms='hold', walk=(0, span(sh)[2]), **JEFF), [[0, {'tx': -200}], [span(sh)[2], {'tx': 120}, 'l']]), None, reveal=False)
@b
def _c3_04(sh):
    inner = g(X(.66) if WIDE else X(.5), Y(.34) if WIDE else Y(.25), .3, victorian(0, 0, 1)) + f'<circle cx="{(X(.66) if WIDE else X(.5)) + 120}" cy="{Y(.3)}" r="30" fill="#F7E07A" stroke="{INK}" stroke-width="3"/>'
    return S(sh, manhattan() + person(X(.32) if WIDE else X(.4), FY, P, expr='happy', look=4, **JEFF) + thought(X(.66) if WIDE else X(.5), Y(.28) if WIDE else Y(.22), 400 if WIDE else 440, 260, inner, trail=(X(.36), Y(.5)), kf=pop(.3, .3)))
@b
def _c3_05(sh):
    o = house_scene() + G(person(X(.3), FY, P, expr='happy', walk=(0, 2), **JEFF) + person(X(.42), FY, P, expr='grin', walk=(0, 2), **PATRICE), [[0, {'tx': -150}], [2, {'tx': 0}, 'o']])
    o += label(sh, X(.14), Y(.18), 'Patrice', (X(.4), FY - 300 * P), 1.0)
    return S(sh, o)
@b
def _c3_06(sh): return S(sh, ackley_hall() + person(X(.62), FY, P, expr='grin', arms='present', **AGENT) + person(X(.3), FY, P, expr='happy', **JEFF) + plaque(X(.62), FY + 30, "SELLER'S AGENT", size=20) + gbub(sh, X(.68) if WIDE else X(.55), Y(.2), 'Great light!\nVery quiet!', (X(.64), FY - 300 * P), .4))
@b
def _c3_07(sh):
    st, en, d = span(sh)
    o = ackley_hall() + door(X(.42), FY - 300, 130, 300, '#6B4A31')
    o += G(ghost(X(.39), FY, P, 'soldier', 'smug', .65, arms='chin'), [[0, {'tx': 60, 'o': 0}], [.5, {'tx': 0, 'o': 1}, 'o']])
    return S(sh, o, 'push', 1.1, o=(X(.42), Y(.45)))
@b
def _c3_08(sh): return S(sh, info_bg() + popin(price_box(X(.5), Y(.5), '$650,000', fill=GREEN, size=96 if WIDE else 80), wt(sh, '$650') if True else .3, (X(.5), Y(.5))), 'push', 1.08)
@b
def _c3_09(sh):
    st, en, d = span(sh)
    stack = G(money_pile(X(.5), Y(.62), 260, 5), [[0, {'tx': -X(.6)}], [.3, {'tx': -X(.6)}], [.8, {'tx': 0}, 'o']])
    fx('coins', sh, .8, .5)
    return S(sh, room('#E9D7A8', WOOD, Y(.66)) + desk(X(.5), Y(.66), W() * .9, 200) + stack + popin(price_box(X(.5), Y(.28), '$32,500 DOWN', fill=RED, size=64), wt(sh, '$32'), (X(.5), Y(.28))))
@b
def _c3_10(sh):
    return S(sh, info_bg() + calendar(X(.5), Y(.5), 'OCTOBER 1989', w=440 if WIDE else 520) + G(f'<ellipse cx="{X(.5) - (440 if WIDE else 520) / 2 + 34 + (440 if WIDE else 520 - 68) / 6 + 0}" cy="{Y(.5) - (396 if WIDE else 468) / 2 + (396 if WIDE else 468) * .32}" rx="34" ry="28" fill="none" stroke="{RED}" stroke-width="7"/>', draw(wt(sh, 'October'), .5)), cam=punch(wt(sh, 'October'), 1.5, .6), o=(X(.4), Y(.45)))
@b
def _c3_11(sh): return S(sh, house_scene() + person(X(.4), FY, P, expr='determined', arms='hold', **INSPECTOR) + person(X(.6), FY, P, expr='happy', **JEFF), 'pan')
@b
def _c3_12(sh):
    o = ackley_hall() + person(X(.35), FY, P, expr='happy', arms='hold', **INSPECTOR)
    o += G(ghost(X(.72), FY, P, 'lady', 'grin', .55, arms='wave'), fade(.8, .4)) + gbub(sh, X(.38), Y(.2), 'Roof OK!\nPipes OK!', (X(.36), FY - 300 * P), .2)
    return S(sh, o)
@b
def _c3_13(sh):
    st, en, d = span(sh)
    stamp = G(f'<g transform="rotate(-14 {X(.5)} {Y(.6)})"><rect x="{X(.5) - 140}" y="{Y(.6) - 45}" width="280" height="90" rx="8" fill="none" stroke="{GREEN}" stroke-width="8"/>' + caps(X(.5), Y(.6), 'CLEAR', 64, GREEN) + '</g>', slam(d * .5), (X(.5), Y(.6)))
    fx('thud', sh, d * .5 + .12, .6)
    return S(sh, fill_bg('#4A3324') + document(X(.5), Y(.5), 420 if WIDE else 520, 560 if WIDE else 720, 'TITLE REPORT', 12, rot=-2) + stamp, 'push', 1.06)
@b
def _c3_14(sh):
    o = fill_bg('#4A3324')
    for i, t in enumerate(('INSPECTION', 'TITLE')):
        x = X(.3 + i * .4) if WIDE else X(.5); y = Y(.5) if WIDE else Y(.3 + i * .4)
        o += document(x, y, 300, 380 if WIDE else 420, t, 8, rot=(-3 if i else 3)) + popin(mark(x + 80, y + 120, True, 2.5), .4 + i * .5, (x, y))
    return S(sh, o)
@b
def _c3_15(sh):
    items = ['ROOF', 'PLUMBING', 'WIRING', 'FOUNDATION', 'TERMITES']
    o = fill_bg('#4A3324') + f'<rect x="{X(.5) - 260}" y="{Y(.08)}" width="520" height="{Y(.84)}" fill="#FBFAF6" stroke="{INK}" stroke-width="{LW2}"/>' + caps(X(.5), Y(.15), 'CHECKLIST', 44)
    for i, it in enumerate(items):
        y = Y(.27) + i * Y(.1)
        o += f'<rect x="{X(.5) - 210}" y="{y - 20}" width="40" height="40" fill="#FFF" stroke="{INK}" stroke-width="3"/>' + mark(X(.5) - 190, y, True, 1.1) + caps(X(.5) - 140, y, it, 34, INK, 'start')
    y = Y(.27) + 5 * Y(.1)
    o += G(caps(X(.5) - 140, y, 'GHOSTS?', 34, RED, 'start') + f'<rect x="{X(.5) - 210}" y="{y - 20}" width="40" height="40" fill="#FFF" stroke="{RED}" stroke-width="3" stroke-dasharray="6 5"/>', pop(span(sh)[2] * .5))
    return S(sh, o, cam=punch(span(sh)[2] * .45, 1.5, .6), o=(X(.5), Y(.27) + 5 * Y(.1)))
@b
def _c3_16(sh):
    ctr = f'<rect x="-40" y="{FY - 130}" width="{W() + 80}" height="130" fill="{WOOD}" stroke="{INK}" stroke-width="{LW2}"/>'
    return S(sh, room('#D8C7A8', WOOD_D, FY, wainscot=None) + window(X(.6), Y(.08), 300, 200, 'city') + person(X(.2), FY + 60, P, expr='neutral', **JEFF)
             + person(X(.62), FY + 60, P * .9, skin='white', suit='brown', hair='bald', hair_col='grey', expr='smug', look=-5) + person(X(.8), FY + 60, P * .9, skin='white', suit='blue', hair='bun', hair_col='grey', expr='smug', look=-5)
             + ctr + gbub(sh, X(.72), Y(.22), 'psst... the ghost house', (X(.66), FY - 240 * P), .4, 30 if WIDE else 36))
@b
def _c3_17(sh): return S(sh, room('#D8C7A8', WOOD_D, FY) + person(X(.3), FY + 20, P, expr='neutral', look=4, **JEFF) + person(X(.62), FY + 20, P, expr='talk', arms='point_l', look=-4, **ARCHITECT) + plaque(X(.62), FY + 50, 'LOCAL ARCHITECT', size=20), 'pan')
@b
def _c3_18(sh): return t_close(sh, dict(JEFF, expr='shocked'), wrap(ltext(sh), 22 if WIDE else 14), True, room('#D8C7A8', WOOD_D, FY), s=2.3 if WIDE else 2.8)
@b
def _c3_19(sh):
    st, en, d = span(sh)
    doodle = g(X(.5) + 140, Y(.5) + 120, .35, f'<path d="M-60 0 Q-60 -120 0 -120 Q60 -120 60 0 L40 -16 L20 0 L0 -16 L-20 0 L-40 -16 Z" fill="#FFF" stroke="{INK}" stroke-width="6"/><circle cx="-18" cy="-70" r="8" fill="{INK}"/><circle cx="18" cy="-70" r="8" fill="{INK}"/>')
    return S(sh, fill_bg('#4A3324') + document(X(.5), Y(.5), 440 if WIDE else 540, 580 if WIDE else 760, 'PURCHASE CONTRACT', 12, sig=True) + G(doodle, draw(d * .4, .8)), cam=push(d, 1.15), o=(X(.5) + 140, Y(.5) + 100))
@b
def _c3_20(sh):
    st, en, d = span(sh)
    stack = G(money_pile(X(.65), FY - 140, 180, 6), [[0, {'tx': 0}], [d * .45, {'tx': 0}], [d * .45 + .5, {'tx': X(.4)}, 'i']])
    return S(sh, room('#E9D7A8', WOOD, FY - 140) + person(X(.3), FY, P, expr='determined', arms='point_r', **JEFF) + desk(X(.55), FY - 140, W() * .7, 200) + stack)
@b
def _c3_20b(sh):
    old = dict(JEFF, hair_col='grey')
    th = g(X(.66) if WIDE else X(.5), Y(.38) if WIDE else Y(.28), .55, person(0, 120, 1, expr='sad', arms='hold', **old) + post_sign(70, 120, 'FOR SALE', 20) + ghost(-30, -60, .4, 'soldier', 'grin'))
    return S(sh, manhattan() + person(X(.28) if WIDE else X(.35), FY, P, expr='worried', arms='chin', **JEFF) + thought(X(.66) if WIDE else X(.5), Y(.32) if WIDE else Y(.24), 460 if WIDE else 480, 320, th, trail=(X(.32), Y(.5)), kf=pop(.3, .3)))
@b
def _c3_21(sh): return S(sh, ackley_hall() + person(X(.4) if WIDE else X(.5), FY, P * 1.1, expr='smug', arms='cross', **HELEN) + gbub(sh, X(.68) if WIDE else X(.5), Y(.2), "basically:\nA deal's a deal!", (X(.43), FY - 300 * P), wt(sh, 'Basically')))
@b
def _c3_22(sh):
    if WIDE:
        L = panel(0, 0, W() / 2, H(), ackley_hall() + person(X(.25), FY + 40, P * 1.2, expr='talk', arms='phone', **AGENT), '#E9D7A8')
        R = panel(W() / 2, 0, W() / 2, H(), manhattan() + person(X(.75), FY + 40, P * 1.2, expr='neutral', arms='phone', flip=True, **JEFF), '#C9D6DF')
    else:
        L = panel(0, 0, W(), H() / 2, ackley_hall() + person(X(.5), H() * .5, 1.1, expr='talk', arms='phone', **AGENT), '#E9D7A8')
        R = panel(0, H() / 2, W(), H() / 2, manhattan() + person(X(.5), H() * .98, 1.1, expr='neutral', arms='phone', flip=True, **JEFF), '#C9D6DF')
    fx('phone', sh, .1, .3)
    return S(sh, L + R + (jag_split(W() / 2) if WIDE else ''), 'none')
@b
def _c3_23(sh): return t_close(sh, dict(JEFF, expr='angry', arms='shrug'), None, bg=manhattan())
@b
def _c3_24(sh): return t_card(sh, 'So he sued.')


# ---------------- CH4
@b
def _c4_01(sh):
    book = f'<rect x="{X(.5) - 180}" y="{Y(.5) - 220}" width="360" height="440" rx="10" fill="#7C2F35" stroke="{INK}" stroke-width="5"/><rect x="{X(.5) - 150}" y="{Y(.5) - 120}" width="300" height="90" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>' + caps(X(.5), Y(.5) - 75, 'NEW YORK LAW', 36)
    return S(sh, info_bg() + popin(book, .2, (X(.5), Y(.5))), 'push', 1.08)
@b
def _c4_02(sh):
    return S(sh, info_bg() + popin(sign(X(.5), Y(.42), 'CAVEAT EMPTOR', size=72 if WIDE else 54), .1, (X(.5), Y(.42))) + G(wtext(X(.5), Y(.62), 'Latin for: buyer beware', 46 if WIDE else 44), type_cps(wt(sh, 'Latin'), 'Latin for: buyer beware', 20)), 'push')
@b
def _c4_03(sh):
    mag = g(X(.36), FY - 230 * P, 1.2, f'<circle r="60" fill="#DDEEF6" fill-opacity=".6" stroke="{INK}" stroke-width="7"/><path d="M42 42 L100 100" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>')
    o = info_bg() + person(X(.3), FY, P, expr='worried', arms='hold', **JEFF) + mag + person(X(.72), FY, P, expr='smug', arms='shrug', **HELEN)
    o += popin(caps(X(.3), Y(.12), 'BUYER: YOUR JOB', 40, RED), wt(sh, 'job'), (X(.3), Y(.12)))
    return S(sh, o)
@b
def _c4_04(sh): return S(sh, info_bg() + person(X(.5), FY, P * 1.2, expr='smug_closed', arms='cross', **HELEN) + gbub(sh, X(.72) if WIDE else X(.5), Y(.2), '♪ whistling ♪', (X(.52), FY - 300 * P), .3), 'push', 1.08)
@b
def _c4_05(sh):
    st, en, d = span(sh)
    crack = G(f'<path d="M{X(.15)} {Y(.2)} L{X(.3)} {Y(.36)} L{X(.26)} {Y(.48)} L{X(.45)} {Y(.62)} L{X(.42)} {Y(.74)} L{X(.62)} {Y(.86)}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>', draw(.2, .5))
    fx('thud', sh, .2, .6)
    wall = fill_bg('#A9A59C') + ''.join(f'<rect x="{x + (60 if (y // 70) % 2 else 0)}" y="{y}" width="118" height="66" fill="none" stroke="#8E8A80" stroke-width="3"/>' for x in range(-120, int(W()) + 120, 120) for y in range(0, int(H()), 70))
    return S(sh, wall + crack + popin(text(X(.7), Y(.3), 'You should\nhave looked.', 54, SCRIPT, '#FFFFFF', stroke='#161616', sw=5), wt(sh, 'should'), (X(.7), Y(.3))), 'push')
@b
def _c4_06(sh):
    return S(sh, info_bg() + G(ghost(X(.5), FY, P * 1.4, 'soldier', 'grin', .8, arms='wave'), slam(.1, 1.4), (X(.5), Y(.5))), 'push', 1.1)
@b
def _c4_07(sh):
    fence = ''.join(f'<rect x="{x}" y="{FY - 110}" width="22" height="110" fill="#F2EEE4" stroke="{INK}" stroke-width="3"/>' for x in range(-20, int(W()) + 40, 46))
    kids = G(person(X(.35), FY + 20, P * .75, **KID, expr='smug') + person(X(.6), FY + 20, P * .72, skin='white', suit='blue', hair='curly', hair_col='blonde', tie=None, lapels=False, expr='grin'), bob(.2, span(sh)[2], 6, .5))
    return S(sh, house_scene(shabby=True) + kids + fence + popin(bubble(X(.5), Y(.2), 'We told you.', size=40 if WIDE else 46), wt(sh, 'kids'), (X(.5), Y(.2))))
@b
def _c4_08(sh):
    st, en, d = span(sh)
    o = courtroom([LEHNER], ['sad']) + G(document(X(.5), Y(.72), 300, 200, 'COMPLAINT', 3, rot=-4, stamp='DISMISSED'), slam(wt(sh, 'threw')))
    fx('thud', sh, wt(sh, 'threw') + .12, .9)
    return S(sh, o + caption(sh, 'April 1990.'))
@b
def _c4_08b(sh):
    doodle = g(X(.5) + 100, Y(.7), .3, f'<path d="M-60 0 Q-60 -120 0 -120 Q60 -120 60 0 L40 -16 L20 0 L0 -16 L-20 0 L-40 -16 Z" fill="#FFF" stroke="{INK}" stroke-width="6"/><circle cx="-18" cy="-70" r="8" fill="{INK}"/><circle cx="18" cy="-70" r="8" fill="{INK}"/>')
    return S(sh, courtroom([LEHNER], ['surprised']) + document(X(.5), Y(.72), 300, 200, 'COMPLAINT', 3, rot=-4) + doodle, 'push', 1.12, o=(X(.5), Y(.4)))
@b
def _c4_09(sh): return S(sh, courtroom([LEHNER], ['sad']) + G(label(sh, X(.78) if WIDE else X(.5), Y(.14), 'Justice Edward Lehner', (X(.53), Y(.34)), .3), []), 'push', 1.1, o=(X(.5), Y(.4)))
@b
def _c4_10(sh):
    st, en, d = span(sh)
    doc = G(document(X(.5), FY - 160, 160, 200, 'CONTRACT', 3), [[0, {'tx': 120}], [d * .3, {'tx': 120}], [d * .7, {'tx': -40}, 'io']])
    return S(sh, room('#E9D7A8', WOOD, FY - 120) + person(X(.25), FY, P, expr='worried', **JEFF) + person(X(.78), FY, P, expr='grin', arms='present', flip=True, **HELEN) + desk(X(.5), FY - 120, W() * .6, 180) + doc)
@b
def _c4_11(sh):
    st, en, d = span(sh)
    steps = ''.join(f'<rect x="{X(.1) + i * 20}" y="{FY - i * 30}" width="{W() - X(.2) - i * 40}" height="30" fill="#D8D2C4" stroke="{INK}" stroke-width="3"/>' for i in range(8))
    cols = ''.join(f'<rect x="{X(.2) + i * X(.15)}" y="{Y(.08)}" width="{X(.06)}" height="{FY - 240 - Y(.08)}" fill="#E8E2D4" stroke="{INK}" stroke-width="3"/>' for i in range(5))
    j = G(person(X(.5), FY - 120, P, expr='determined', walk=(0, d), **JEFF), [[0, {'tx': -X(.3), 'ty': 120}], [d, {'tx': 0, 'ty': -60}, 'l']])
    return S(sh, sky('#A9C3D6') + f'<path d="M{X(.15)} {Y(.08)} L{X(.5)} -40 L{X(.85)} {Y(.08)} Z" fill="#E8E2D4" stroke="{INK}" stroke-width="3"/>' + cols + steps + j, 'push')
@b
def _c4_12(sh): return t_card(sh, wrap('Five judges were about to rule on a ghost.', 24))


# ---------------- CH5
@b
def _c5_01(sh):
    steps = ''.join(f'<rect x="{X(.1) + i * 20}" y="{FY - i * 30}" width="{W() - X(.2) - i * 40}" height="30" fill="#D8D2C4" stroke="{INK}" stroke-width="3"/>' for i in range(6))
    cols = ''.join(f'<rect x="{X(.2) + i * X(.15)}" y="{Y(.2)}" width="{X(.06)}" height="{FY - 180 - Y(.2)}" fill="#E8E2D4" stroke="{INK}" stroke-width="3"/>' for i in range(5))
    pedi = f'<path d="M{X(.12)} {Y(.2)} L{X(.5)} {Y(.04)} L{X(.88)} {Y(.2)} Z" fill="#E8E2D4" stroke="{INK}" stroke-width="3"/>' + caps(X(.5), Y(.15), 'APPELLATE DIVISION', 28 if WIDE else 22)
    return t_place(sh, skyline(FY, '#9FB3C2', 7) + f'<rect x="-200" y="-200" width="1" height="1"/>' if False else sky('#C9D6DF') + skyline(FY - 100, '#B5C5D0', 7) + pedi + cols + steps, 'Manhattan, 1991.')
@b
def _c5_02(sh): return spot(sh, dict(RUBIN, expr='smug'), 'Justice Israel Rubin')
@b
def _c5_03(sh):
    quill = g(X(.62), FY - 150, 1.2, f'<path d="M0 0 Q40 -80 90 -130 Q60 -60 6 4 Z" fill="#F4F1EA" stroke="{INK}" stroke-width="3"/>')
    return t_desk(sh, dict(RUBIN, expr='grin', arms='hold'), courtroom(), plaque_txt='MAJORITY', props=quill)
@b
def _c5_04(sh): return S(sh, info_bg() + popin(caps(X(.5), Y(.5), "RUBIN'S LOGIC", 80 if WIDE else 64), .2, (X(.5), Y(.5))), 'push')


def logic_boxes(sh, upto):
    o = info_bg()
    lab = ['READER\'S DIGEST', 'LOCAL PAPER', 'WALKING TOUR']
    for i in range(upto):
        x, y = (X(.2 + i * .3), Y(.32)) if WIDE else (X(.5), Y(.18 + i * .13))
        o += price_box(x, y, lab[i], fill='#5E6B78', size=34 if WIDE else 30)
    return o


@b
def _c5_05(sh): return S(sh, logic_boxes(sh, 0) + popin(price_box(*((X(.2), Y(.32)) if WIDE else (X(.5), Y(.18))), "READER'S DIGEST", fill='#5E6B78', size=34 if WIDE else 30), wt(sh, "Reader"), (X(.2), Y(.32))))
@b
def _c5_06(sh):
    o = logic_boxes(sh, 1)
    for i, (w_, lab) in enumerate((('local', 'LOCAL PAPER'), ('walking', 'WALKING TOUR'))):
        x, y = (X(.5 + i * .3), Y(.32)) if WIDE else (X(.5), Y(.31 + i * .13))
        o += popin(price_box(x, y, lab, fill='#5E6B78', size=34 if WIDE else 30), wt(sh, w_), (x, y)); fx('pop', sh, wt(sh, w_))
    return S(sh, o)
@b
def _c5_07(sh):
    o = logic_boxes(sh, 3)
    a = arrow(X(.5), Y(.42), X(.5), Y(.6), RED, 40) if WIDE else arrow(X(.5), Y(.5), X(.5), Y(.62), RED, 40)
    o += G(a, wipe(.3, .4)) + popin(price_box(X(.5), Y(.74) if WIDE else Y(.7), "CAN'T TAKE IT BACK", fill=RED, size=50 if WIDE else 36), wt(sh, 'turn'), (X(.5), Y(.74)))
    fx('ding', sh, wt(sh, 'turn'))
    return S(sh, o)
@b
def _c5_07b(sh):
    mp = (f'<rect x="{X(.5)}" y="{Y(.2)}" width="{X(.4)}" height="{Y(.5)}" fill="#F2EBD6" stroke="{INK}" stroke-width="4"/>'
          + ''.join(f'<path d="M{X(.5)} {Y(.2) + k * 40} H{X(.9)}" stroke="#C9BFA2" stroke-width="2"/>' for k in range(1, 9))
          + caps(X(.6), Y(.3), 'NYC', 36) + caps(X(.8), Y(.55), 'NYACK ???', 30, RED)) if WIDE else (
          f'<rect x="{X(.1)}" y="{Y(.12)}" width="{X(.8)}" height="{Y(.3)}" fill="#F2EBD6" stroke="{INK}" stroke-width="4"/>' + caps(X(.3), Y(.2), 'NYC', 36) + caps(X(.65), Y(.34), 'NYACK ???', 30, RED))
    return S(sh, info_bg() + person(X(.25) if WIDE else X(.5), FY, P, expr='worried', arms='hold', **JEFF) + popin(mp, .3, (X(.7), Y(.45))))
@b
def _c5_08(sh): return judge_close(sh, dict(RUBIN, expr='determined'), ltext(sh))
@b
def _c5_09(sh):
    st, en, d = span(sh)
    o = fill_bg('#4A3324') + document(X(.5), Y(.5), 460 if WIDE else 560, 600 if WIDE else 760, 'DEED: 1 LAVETA PLACE', 10)
    o += G(f'<g transform="rotate(-14 {X(.5)} {Y(.55)})"><rect x="{X(.5) - 190}" y="{Y(.55) - 55}" width="380" height="110" rx="8" fill="none" stroke="{RED}" stroke-width="9"/>' + caps(X(.5), Y(.55), 'HAUNTED', 80, RED) + '</g>', slam(.2, 2.2), (X(.5), Y(.55)))
    fx('thud', sh, .32, 1.0); fx('boom', sh, .32, .5)
    return S(sh, o, cam=shake(.32, 10, .3))
@b
def _c5_10(sh): return S(sh, fill_bg('#4A3324') + document(X(.5), Y(.5), 460 if WIDE else 560, 600 if WIDE else 760, 'PURCHASE CONTRACT', 12, sig=True), 'push', 1.08)
@b
def _c5_11(sh):
    t = wt(sh, 'vacant')
    o = fill_bg('#4A3324') + document(X(.5), Y(.5), 520 if WIDE else 600, 640 if WIDE else 820, 'PURCHASE CONTRACT', 0)
    o += text(X(.5), Y(.36), 'Seller shall deliver\nthe premises', 40, SCRIPT, INK)
    o += G(f'<rect x="{X(.5) - 150}" y="{Y(.5) - 38}" width="300" height="76" fill="#F7E07A" opacity=".7"/>', wipe(t - .2, .4))
    o += caps(X(.5), Y(.5), 'VACANT', 72) + text(X(.5), Y(.62), 'at closing.', 40, SCRIPT, INK)
    return S(sh, o, cam=punch(t - .2, 1.35, .5), o=(X(.5), Y(.5)))
@b
def _c5_12(sh):
    st, en, d = span(sh)
    o = house_scene(night=True)
    for i, (x, y) in enumerate(((.47, .37), (.6, .37), (.67, .37))):
        o += G(ghost(X(x), Y(y) + 30, .28, 'soldier' if i % 2 else 'lady', 'grin', .85, arms='wave'), fade(.3 + i * .3))
    return S(sh, o, cam=pull(d, 1.8, dur=min(2.4, d), tx0=-X(.07), ty0=Y(.1)))
@b
def _c5_13(sh): return S(sh, info_bg() + sign(X(.5), Y(.45), 'CAVEAT EMPTOR', size=72 if WIDE else 54) + person(X(.85) if WIDE else X(.8), FY, P, expr='angry', arms='point_l', flip=True, **RUBIN), 'push')
@b
def _c5_14(sh): return S(sh, house_scene() + person(X(.42), Y(.42), .55, expr='grin', arms='up', **INSPECTOR), 'push', 1.25, o=(X(.45), Y(.35)))
@b
def _c5_15(sh):
    bx = X(.32) if WIDE else X(.5); by = Y(.8) if WIDE else Y(.72)
    o = bedroom(night=False) + bed(bx, by + 10, 380 if WIDE else 420) + ghost(bx + 30, by - 60, .7, 'lady', 'smug', .7)
    o += lying(bx + 260, by - 10, .8, dict(INSPECTOR), 'determined') + gbub(sh, X(.72) if WIDE else X(.5), Y(.25), 'All clear!', (bx + 230, by - 60), wt(sh, 'inspection'))
    return S(sh, o)
@b
def _c5_16(sh):
    quill = g(X(.62), FY - 150, 1.2, f'<path d="M0 0 Q40 -80 90 -130 Q60 -60 6 4 Z" fill="#F4F1EA" stroke="{INK}" stroke-width="3"/>')
    return t_desk(sh, dict(RUBIN, expr='smug', arms='hold'), courtroom(), props=quill)
@b
def _c5_17(sh): return judge_close(sh, dict(RUBIN, expr='smug'), ltext(sh))
@b
def _c5_18(sh):
    st, en, d = span(sh)
    sz = 72 if WIDE else 54
    L = G(sign(X(.5), Y(.45), "CAVEAT EMPTOR", size=sz), [[0, {'r': 0, 'tx': 0}], [d * .5, {'r': 0, 'tx': 0}], [d * .5 + .5, {'r': -16, 'tx': -60, 'ty': 80}, 'i']], (X(.3), Y(.45)))
    fx('thud', sh, d * .5, .7)
    crack = G(f'<path d="M{X(.5)} {Y(.3)} L{X(.48)} {Y(.42)} L{X(.53)} {Y(.5)} L{X(.5)} {Y(.62)}" stroke="{INK}" stroke-width="8" fill="none"/>', draw(d * .35, .3))
    return S(sh, info_bg() + L + crack)
@b
def _c5_18b(sh):
    sweat = G(f'<path d="M{X(.5) + 60} {FY - 300 * P} q-10 20 0 30 q10 -10 0 -30" fill="#8FD0F0" stroke="{INK}" stroke-width="2"/>', [[0, {'ty': 0}], [1.2, {'ty': 40}]])
    return S(sh, ackley_hall() + person(X(.5), FY, P * 1.2, expr='closed', arms='hips', **AGENT) + sweat + plaque(X(.5), FY + 30, "SELLER'S AGENT", size=20) + popin(mark(X(.72), Y(.3), True, 3), wt(sh, 'hook'), (X(.72), Y(.3))))
@b
def _c5_18c(sh):
    st, en, d = span(sh)
    return S(sh, stage(X(.5), FY) + G(person(X(.5), FY, P * 1.2, expr='worried', arms='present', **HELEN) + magazine(X(.5) + 150 * P, FY - 130 * P * 1.2, 110, 150, 8), fade(.3, .3)), 'push', 1.08)
@b
def _c5_19(sh): return S(sh, courtroom([RUBIN | {'glasses': False, 'hair': 'side'}, RUBIN, SMITH, RUBIN | {'glasses': False, 'beard': 'white'}, LEHNER | {'hair': 'curly'}], ['happy', 'smug', 'angry', 'grin', 'angry']), 'pan')
@b
def _c5_20(sh): return spot(sh, dict(SMITH, expr='angry', arms='cross'), 'Justice Smith')
@b
def _c5_21(sh):
    ln = line(sh)
    return t_desk(sh, dict(SMITH, expr='talk', arms='point_r'), courtroom(), plaque_txt='DISSENT', props=document(X(.6), FY - 120, 140, 90, 'CONTRACT', 2))
@b
def _c5_22(sh): return judge_close(sh, dict(SMITH, expr='angry'), ltext(sh), side=-1)
@b
def _c5_23(sh): return t_card(sh, 'Fair point.\nAlso very funny.')
@b
def _c5_24(sh): return t_stat(sh, '3 TO 2', 'THE VOTE', word='three')
@b
def _c5_25(sh):
    st, en, d = span(sh)
    steps = ''.join(f'<rect x="{X(.1) + i * 20}" y="{FY - i * 30}" width="{W() - X(.2) - i * 40}" height="30" fill="#D8D2C4" stroke="{INK}" stroke-width="3"/>' for i in range(5))
    o = sky('#A9C3D6') + skyline(FY - 60, '#B5C5D0', 3) + steps + G(person(X(.4), FY - 150, P, expr='grin', arms='up', **JEFF), bob(.3, d, 10, .5))
    o += popin(calendar(X(.78) if WIDE else X(.5), Y(.28) if WIDE else Y(.2), 'JULY 1991', circle=17, w=260 if WIDE else 300), wt(sh, 'July'), (X(.78), Y(.28)))
    return S(sh, o)
@b
def _c5_26(sh):
    board = chart(X(.2), Y(.06), X(.6), Y(.32), [.1, .3, .2, .6, .9], col=GREEN, title='')
    o = room('#D8D2C4', WOOD, FY) + f'<rect x="{X(.2)}" y="{Y(.06)}" width="{X(.6)}" height="{Y(.32)}" fill="#2E4A3A" stroke="{INK}" stroke-width="{LW2}"/>' + text(X(.5), Y(.22), 'Stambovsky v. Ackley\n"the Ghostbusters ruling"', 40 if WIDE else 32, SCRIPT, '#FFFFFF')
    o += crowd(-40, W() + 40, FY + 60, 2, .9 if WIDE else 1.1, seed=31) + popin(text(X(.5), Y(.48), 'ha ha ha', 52, SCRIPT, '#FFFFFF', stroke=INK, sw=5), .6, (X(.5), Y(.48)))
    fx('crowd', sh, .5, .5)
    return S(sh, o)
@b
def _c5_27(sh):
    st, en, d = span(sh)
    o = info_bg() + G(money_pile(X(.5), Y(.6), 240, 7), bob(0, d, 8, 1.0)) + popin(price_box(X(.5), Y(.25), '$32,500', fill=RED, size=60), .2, (X(.5), Y(.25)))
    for i, (x, y) in enumerate(((.28, .5), (.72, .45), (.5, .82) if WIDE else (.5, .78))):
        o += popin(text(X(x), Y(y), '?', 110, CAPS, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'accounts') + i * .3, (X(x), Y(y)))
    return S(sh, o, xout=.4)


# ---------------- EPILOGUE
@b
def _e01(sh):
    st, en, d = span(sh)
    sold = G(f'<g transform="rotate(-12 {X(.2)} {FY - 150})"><rect x="{X(.2) - 70}" y="{FY - 175}" width="140" height="50" fill="{RED}" stroke="{INK}" stroke-width="3"/>' + caps(X(.2), FY - 150, 'SOLD', 34, '#FFFFFF') + '</g>', slam(.5))
    fx('thud', sh, .62, .6)
    return S(sh, house_scene() + post_sign(X(.2), FY + 20, 'FOR SALE', 28) + sold)
@b
def _e02(sh): return S(sh, house_scene(night=True) + person(X(.3), FY, P, expr='closed', **KRESKIN) + plaque(X(.3), FY + 30, 'MENTALIST', size=20) + label(sh, X(.55) if WIDE else X(.6), Y(.14), 'The Amazing Kreskin', (X(.34), FY - 300 * P)))
@b
def _e02b(sh):
    o = fill_bg('#3A2A40') + bookshelf(X(.1), Y(.1), X(.8), Y(.7), 13)
    ball = f'<circle cx="{X(.3)}" cy="{Y(.58)}" r="60" fill="#9FD6F0" stroke="{INK}" stroke-width="4"/><rect x="{X(.3) - 40}" y="{Y(.58) + 50}" width="80" height="24" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'
    cards = ''.join(f'<rect x="{X(.6) + i * 40}" y="{Y(.5) - i * 6}" width="70" height="110" rx="6" fill="#F4EFE2" stroke="{INK}" stroke-width="3" transform="rotate({-10 + i * 10} {X(.6) + i * 40} {Y(.5)})"/>' for i in range(3))
    return S(sh, o + popin(ball, .3, (X(.3), Y(.58))) + popin(cards, .8, (X(.65), Y(.55))))
@b
def _e03(sh): return t_place(sh, florida() + person(X(.45), FY, P, expr='happy', arms='hold', **HELEN) + g(X(.6), FY, 1, f'<rect x="-50" y="-90" width="100" height="90" rx="10" fill="#7C5A3A" stroke="{INK}" stroke-width="4"/>'), 'Florida, 1991.')
@b
def _e04(sh):
    st, en, d = span(sh)
    case = G(g(X(.5), Y(.7), 2.2 if WIDE else 2.4, f'<rect x="-90" y="-140" width="180" height="140" rx="16" fill="#7C5A3A" stroke="{INK}" stroke-width="4"/><path d="M-30 -140 v-20 h60 v20" fill="none" stroke="{INK}" stroke-width="5"/><path d="M-90 -80 H90" stroke="#5A3C29" stroke-width="4"/>'),
             wiggle(d * .3, d, 4, .2), (X(.5), Y(.7)))
    return S(sh, florida() + case, 'push', 1.1, o=(X(.5), Y(.55)))
@b
def _e05(sh):
    st, en, d = span(sh)
    base = f'<rect x="{X(.5) - 200}" y="{Y(.7) - 300}" width="400" height="300" rx="30" fill="#7C5A3A" stroke="{INK}" stroke-width="6"/>'
    lid = G(f'<rect x="{X(.5) - 210}" y="{Y(.7) - 330}" width="420" height="50" rx="16" fill="#8A6440" stroke="{INK}" stroke-width="6"/>', [[0, {'r': 0}], [.4, {'r': 0}], [.9, {'r': -12}, 'o']], (X(.5) - 210, Y(.7) - 300))
    eyes = G(f'<rect x="{X(.5) - 220}" y="{Y(.7) - 300}" width="440" height="30" fill="#0A0A10"/><ellipse cx="{X(.5) - 30}" cy="{Y(.7) - 290}" rx="10" ry="6" fill="#BFF0FF"/><ellipse cx="{X(.5) + 30}" cy="{Y(.7) - 290}" rx="10" ry="6" fill="#BFF0FF"/>', fade(.9, .3))
    return S(sh, fill_bg('#1E2A44') + eyes + base + lid, 'push', 1.12, o=(X(.5), Y(.4)))
@b
def _e06(sh): return S(sh, ackley_hall() + person(X(.3), FY, P, skin='brown', suit='blue', hair='curly', hair_col='black', expr='happy') + person(X(.45), FY, P, skin='brown', suit='orange', hair='long', hair_col='black', tie=None, lapels=False, expr='happy') + person(X(.62), FY, P * .7, skin='brown', suit='green', hair='buzz', hair_col='black', tie=None, lapels=False, expr='grin'), 'pan')
@b
def _e06b(sh):
    bx = X(.25) if WIDE else X(.5); by = Y(.8) if WIDE else Y(.5)
    L = bedroom(night=False) + bed(bx, by + 10, 360)
    return S(sh, L + (desk(X(.72), FY - 100, 320, 120) if WIDE else ''), 'push')
@b
def _e07(sh):
    """Flashback montage of earlier set-pieces, ~0.8 s each."""
    st, en, d = span(sh)
    bits = [bedroom() + bed(X(.4), FY + 10), info_bg() + tongs(X(.5), Y(.5), 2.6), fill_bg('#B23A3A') + magazine(X(.5), Y(.5), 360, 480),
            fill_bg('#4A3324') + caps(X(.5), Y(.5), 'HAUNTED', 120, RED), courtroom([SMITH], ['angry'])]
    lay = ''
    n = len(bits)
    for i, b_ in enumerate(bits):
        t0, t1 = i * d / n, (i + 1) * d / n
        lay += G(b_ + f'<rect x="-200" y="-200" width="{W() + 400}" height="{H() + 400}" fill="#C9B26A" opacity=".18"/>', [[t0 - .001, {'o': 0}], [t0, {'o': 1}, 'h'], [t1 - .001, {'o': 1}], [t1, {'o': 0}, 'h']] if i else [[0, {'o': 1}], [t1 - .001, {'o': 1}], [t1, {'o': 0}, 'h']])
        fx('whoosh', sh, t0, .3)
    return S(sh, lay, 'push', 1.05)
@b
def _e08(sh): return S(sh, ackley_hall(), 'push', 1.05)
@b
def _e09(sh):
    bx = X(.32) if WIDE else X(.5); by = Y(.8) if WIDE else Y(.72)
    return S(sh, bedroom(night=False) + bed(bx, by + 10, 380 if WIDE else 420) + popin(calendar(X(.78) if WIDE else X(.5), Y(.3) if WIDE else Y(.22), 'SPRING BREAK', w=240 if WIDE else 280), .3, (X(.78), Y(.3))) + G(ghost(X(.55), FY, P * .7, 'soldier', 'closed', .5), fade(1.0, .5)))
@b
def _e10(sh):
    flag = f'<path d="M{X(.2)} {FY - 280} V{FY - 60}" stroke="{INK}" stroke-width="5"/><path d="M{X(.2)} {FY - 280} L{X(.2) + 90} {FY - 255} L{X(.2)} {FY - 230} Z" fill="{RED}" stroke="{INK}" stroke-width="3"/>'
    sky_ = house_scene().replace('#A9D3EA', '#E9A47E')
    return S(sh, sky_ + crowd(X(.25), X(.95), FY + 30, 2, .9, seed=14) + flag + popin(sign(X(.5), Y(.12), 'THE LEGALLY HAUNTED HOUSE', size=30 if WIDE else 24, fill='#F2EEE4'), wt(sh, 'nickname'), (X(.5), Y(.12))), 'pull')
@b
def _e11(sh):
    st, en, d = span(sh)
    ln = line(sh)
    kids_t = wt(sh, 'Especially')
    host_l = G(host_wall() + host(X(.42) if WIDE else X(.5), H() * 1.3, 3.0 if WIDE else 3.4, expr='talk', arms='point_r', talk=(ln['t0'], kids_t)), [[kids_t - .001, {'o': 1}], [kids_t, {'o': 0}, 'h']])
    fence = ''.join(f'<rect x="{x}" y="{FY - 110}" width="22" height="110" fill="#F2EEE4" stroke="{INK}" stroke-width="3"/>' for x in range(-20, int(W()) + 40, 46))
    kids = house_scene(shabby=True) + person(X(.35), FY + 20, P * .75, **KID | {'arms': 'wave'}, expr='grin') + person(X(.6), FY + 20, P * .72, skin='white', suit='blue', hair='curly', hair_col='blonde', tie=None, lapels=False, expr='grin', arms='wave') + fence
    return S(sh, kids + host_l)
@b
def _end(sh): return scene(sh['start'], sh['end'], end_card(), xin=.4)


@b
def _r01(sh):
    return S(sh, house_scene(night=True) + G(sign(X(.5), Y(.14), 'LEGALLY HAUNTED', size=56, fill='#F2EEE4', col=RED), slam(.15)), 'pull')
@b
def _r03(sh): return t_place(sh, house_scene(), 'Nyack, 1989.')
@b
def _r18(sh):
    ln = line(sh)
    return S(sh, host_wall() + host(X(.5), H() * 1.15, 2.6, expr='grin', arms='up', talk=(ln['t0'], ln['t1'])) + popin(sign(X(.5), Y(.14), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), .3, (X(.5), Y(.14))))
REEL_MAP = {'r02': 'o03', 'r04': 'c3_09', 'r05': 'c3_16', 'r06': 'c5_18c', 'r07': 'c3_19', 'r09': 'c4_11', 'r10': 'c5_02', 'r11': 'c5_07',
            'r12': 'c5_08', 'r13': 'c5_20', 'r14': 'c5_22', 'r15': 'c5_24', 'r16': 'e04', 'r17': 'e06'}


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    sid = sh['id']
    return B[REEL_MAP.get(sid, sid)](sh)
