"""Shared shot helpers for the channel. A story file does: from shotlib import *, defines B = {} builders with @b, and build(sh, meta)."""
import sys, textwrap
import os; _H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_H, '..', 'kit')); sys.path.insert(0, _H)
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




B = {}


def b(fn):
    B[fn.__name__.split('_', 1)[1]] = fn
    return fn


def build(sh, meta):
    """Default dispatcher: chapter titles and black cards are automatic; every other shot id needs a builder in B."""
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
