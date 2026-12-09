"""Chapter Short 'Nyack, part 2: the buyer's side'. Reuses the long video's builders; new ones for the hook and CTA."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stambovsky_shots as L
from stambovsky_shots import *

B2 = {}
def b2(fn): B2[fn.__name__.split('_', 1)[1]] = fn; return fn

def checklist(sh, ghost_t=None):
    items = ['ROOF', 'PLUMBING', 'TITLE']
    o = fill_bg('#4A3324') + f'<rect x="{X(.5) - 280}" y="{Y(.14)}" width="560" height="{Y(.56)}" fill="#FBFAF6" stroke="{INK}" stroke-width="{LW2}"/>' + caps(X(.5), Y(.2), 'CHECKLIST', 48)
    for i, it in enumerate(items):
        y = Y(.3) + i * Y(.09)
        t = .15 + i * .35 if ghost_t is None else -1
        o += f'<rect x="{X(.5) - 220}" y="{y - 22}" width="44" height="44" fill="#FFF" stroke="{INK}" stroke-width="3"/>' + caps(X(.5) - 150, y, it, 42, INK, 'start')
        o += popin(mark(X(.5) - 198, y, True, 1.3), t, (X(.5) - 198, y)) if ghost_t is None else mark(X(.5) - 198, y, True, 1.3)
    y = Y(.3) + 3 * Y(.09)
    if ghost_t is not None:
        o += G(caps(X(.5) - 150, y, 'GHOSTS?', 42, RED, 'start') + f'<rect x="{X(.5) - 220}" y="{y - 22}" width="44" height="44" fill="#FFF" stroke="{RED}" stroke-width="4" stroke-dasharray="7 5"/>', pop(ghost_t), (X(.5), y))
    return o

@b2
def _p01(sh): return S(sh, checklist(sh), 'push', 1.05)
@b2
def _p02(sh):
    t = wt(sh, 'ghosts'); fx('pop', sh, t)
    return S(sh, checklist(sh, t), cam=punch(t, 1.35, .5), o=(X(.5), Y(.57)))
@b2
def _p03(sh): return t_place(sh, house_scene(), 'Nyack, 1989.')
@b2
def _p11(sh):
    o = info_bg()
    for i, (w_, lab) in enumerate((("Reader", "READER'S DIGEST"), ('local', 'LOCAL PAPER'), ('walking', 'WALKING TOUR'))):
        x, y = X(.5), Y(.2 + i * .16)
        t = wt(sh, w_); o += popin(price_box(x, y, lab, fill='#5E6B78', size=44), t, (x, y)); fx('pop', sh, t)
    o += person(X(.5), Y(.9), 1.35, expr='smug', arms='present', **HELEN)
    return S(sh, o)
@b2
def _p17(sh):
    st, en, d = span(sh); t = wt(sh, 'threw')
    o = courtroom([LEHNER], ['sad']) + G(document(X(.5), Y(.56), 420, 280, 'COMPLAINT', 3, rot=-4, stamp='DISMISSED'), slam(t), (X(.5), Y(.56)))
    fx('thud', sh, t + .12, .9)
    return S(sh, o + caption(sh, 'April 1990.'))
@b2
def _p18(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.05, 2.6, expr='grin', arms='up', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'PART 3 NEXT', size=48, fill='#F2EEE4', col=RED), .2, (X(.5), Y(.14)))
    o += popin(sign(X(.5), Y(.26), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.26)))
    return S(sh, o)

@b2
def _p10(sh):
    ctr = f'<rect x="-40" y="{Y(.62)}" width="{W() + 80}" height="{Y(.4)}" fill="{WOOD}" stroke="{INK}" stroke-width="{LW2}"/>'
    o = room('#D8C7A8', WOOD_D, Y(.62)) + window(X(.15), Y(.12), 260, 180, 'city')
    o += person(X(.24), Y(.62) + 150, 1.4, expr='neutral', look=4, **JEFF)
    o += person(X(.62), Y(.62) + 140, 1.3, skin='white', suit='brown', hair='bald', hair_col='grey', expr='smug', look=-5)
    o += person(X(.84), Y(.62) + 140, 1.3, skin='white', suit='blue', hair='bun', hair_col='grey', expr='smug', look=-5)
    o += ctr + gbub(sh, X(.62), Y(.3), 'psst...\nthe ghost house!', (X(.66), Y(.4)), .4, 46)
    return S(sh, o)
@b2
def _p13(sh):
    Lp = panel(0, 0, W() / 2, H(), ackley_hall() + person(X(.25), Y(.66), 1.15, expr='talk', arms='phone', **AGENT) + plaque(X(.25), Y(.72), 'BROKER', size=26), '#E9D7A8')
    Rp = panel(W() / 2, 0, W() / 2, H(), manhattan() + person(X(.75), Y(.66), 1.15, expr='grin', arms='phone', flip=True, **JEFF), '#C9D6DF')
    fx('phone', sh, .1, .3)
    gb = gbub(sh, X(.72), Y(.22), 'basically:\nHa! Ghosts?', (X(.74), Y(.36)), wt(sh, 'joked'), 40)
    return S(sh, Lp + Rp + jag_split(W() / 2) + gb, 'none')
MAP = {'p04': 'c3_02', 'p05': 'c3_04', 'p06': 'c3_08', 'p07': 'c3_09', 'p08': 'c3_12', 'p09': 'c3_13', 'p10': 'c3_16',
       'p12': 'c3_18', 'p14': 'c3_23', 'p15': 'c3_20'}

def build(sh, meta):
    k = meta.get('kind')
    if k == 'card': return t_card(sh, wrap(ltext(sh), 16))
    sid = sh['id']
    return B2[sid](sh) if sid in B2 else L.B[MAP[sid]](sh)
