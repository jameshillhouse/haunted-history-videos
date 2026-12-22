"""Chapter Short: Lizzie Borden, part 3: The Trial (9:16). Reuses the long video's cast and props. No violence shown."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost')); sys.path.insert(0, os.path.join(_D, '..', 'lizzie-borden'))
from lizzie_shots import *
B.clear()


def evidence_table(sh, slide_at=None):
    o = court_scene(False) + table(X(.5), FY - 60, 680)
    for i, it in enumerate((document(0, -60, 80, 100, '', 3), poison(0, 0, .8), hatchet_head(0, -20, .8))):
        x = X(.26 + i * .24)
        if slide_at is None: o += g(x, FY - 64, 1, it)
        else:
            t = slide_at + i * .45
            o += G(g(x, FY - 64, 1, it), [[0, {'ty': 0, 'o': 1}], [t, {'ty': 0}], [t + .5, {'ty': 220, 'o': 0}, 'i']]); fx('whoosh', sh, t, .3)
    return o


@b
def _t01(sh):
    o = evidence_table(sh, wt(sh, 'never')) + jurybox(X(.5), Y(.4), 4, .55)
    o += boxpop(sh, X(.5), Y(.14), '12 MEN', 'Twelve', size=48)
    return S(sh, o, 'push', 1.06)
@b
def _t02(sh):
    hz = Y(.7)
    o = fill_bg('#C9D3DA') + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#9A938A"/>' + courthouse_nb(X(.5), hz, .8)
    o += crowd(-40, X(.4), hz + 70, 2, .6, seed=4) + crowd(X(.6), W() + 40, hz + 70, 2, .6, seed=5)
    o += popin(calendar(X(.5), Y(.16), 'JUNE 1893', circle=4, w=230), wt(sh, 'June'), (X(.5), Y(.16)))
    return t_place(sh, o, 'New Bedford, 1893.')
@b
def _t03(sh):
    o = court_scene(False) + person(X(.5), feet_for(Y(.46), 1.8), 1.8, expr='neutral', **LIZZIE_BLACK)
    o += label(sh, X(.26), Y(.24), 'Lizzie Borden', (X(.42), Y(.32)), .2)
    return S(sh, o, 'push', 1.05, o=(X(.5), Y(.46)))
@b
def _t04(sh):
    o = court_scene(False) + jurybox(X(.3), FY + 30, 6, .8)
    o += boxpop(sh, X(.5), Y(.14), '12 MEN', 'twelve', size=48)
    o += boxpop(sh, X(.5), Y(.26), 'NOBODY FROM FALL RIVER', 'Nobody', fill=RED, size=34)
    return S(sh, o, 'push')
@b
def _t05(sh):
    o = court_scene(False) + person(X(.36), FY + 40, P, expr='smug', **GOVERNOR) + person(X(.72), FY + 40, P * .9, expr='neutral', look=-4, **LIZZIE_BLACK) + table(X(.5), FY - 40, 640)
    o += label(sh, X(.3), Y(.24), 'a former governor', (X(.34), Y(.4)), wt(sh, 'former'))
    return S(sh, o, 'push')
@b
def _t06(sh):
    o = fill_bg('#4A3324') + document(X(.5), Y(.42), 460, 600, 'INQUEST TESTIMONY', 10, rot=-2)
    o += boxpop(sh, X(.5), Y(.12), 'NO LAWYER PRESENT', 'lawyer', size=38)
    return S(sh, o + slam_stamp(sh, X(.5), Y(.48), 'RULED OUT', wt(sh, 'Ruled'), size=72), 'push', 1.05)
@b
def _t07(sh):
    o = fill_bg('#4A3324') + poison(X(.5), Y(.62), 2.6)
    o += boxpop(sh, X(.5), Y(.14), 'THE DRUGGIST', 'druggist', size=42)
    return S(sh, o + slam_stamp(sh, X(.5), Y(.42), 'RULED OUT', wt(sh, 'Ruled'), size=72), 'push', 1.04)
@b
def _t08(sh):
    o = wall_paper('#DCE3E6', '#C9D3DA') + table(X(.5), FY - 60, 680) + person(X(.22), FY + 30, P * .9, expr='neutral', arms='hold', **OFFICER)
    for i, (x, r) in enumerate(((.42, 0), (.56, 8), (.7, -6), (.84, 12))):
        o += popin(hatchet_head(X(x), FY - 80, .7, rot=r), .2 + i * .25, (X(x), FY - 80))
    o += boxpop(sh, X(.5), Y(.14), '4 AXES AND HATCHETS', 'four', size=36)
    o += boxpop(sh, X(.5), Y(.26), 'NO BLOODSTAINS', 'None', fill=GREEN, size=44)
    return S(sh, o, 'push')
@b
def _t09(sh): return S(sh, court_scene(False) + witness_chair(X(.5), FY + 40, 1.4) + boxpop(sh, X(.5), Y(.14), 'NEVER TESTIFIED', 'never', fill='#5E6B78', size=42), 'push', 1.08)
@b
def _t10(sh): return close(sh, dict(LIZZIE_BLACK, expr='determined'), court_scene(False), s=2.4)
@b
def _t11(sh):
    ln = line(sh)
    o = court_scene(False) + person(X(.5), FY + 40, P * 1.15, expr='talk', arms='present', talk=(ln['t0'], ln['t1']), **JUDGE) + table(X(.5), FY - 20, 560)
    o += label(sh, X(.24), Y(.2), 'the judge', (X(.42), Y(.4)), .2)
    o += gbub(sh, X(.58), Y(.3), 'basically:\nPresumed innocent!\nVery innocent!', tail=(X(.52), Y(.4)), t0=wt(sh, 'innocence'), size=42)
    o += boxpop(sh, X(.5), Y(.12), 'ANOTHER DEFENSE LAWYER?', 'defense', fill=RED, size=32)
    return S(sh, o, 'push')
@b
def _t12(sh):
    o = wall_paper('#C9C2B0') + door(X(.3), FY - 330, 190, 330, '#5A3A28') + sign(X(.3) + 95, FY - 370, 'JURY ROOM', size=26, fill='#F2EBD0')
    o += clock(X(.74), Y(.3), 100, 3, 30, kf_hand=[[0, {'r': 0}], [span(sh)[2], {'r': 300}, 'l']]) + boxpop(sh, X(.5), Y(.12), 'UNDER 2 HOURS', 'less', fill='#5E6B78', size=42)
    return S(sh, o, 'push')
@b
def _t13(sh):
    tt = wt(sh, 'Not')
    o = court_scene(False) + jurybox(X(.5), Y(.42), 4, .55) + person(X(.5), feet_for(Y(.5), 1.5), 1.5, expr='surprised', **LIZZIE_BLACK)
    o += popin(calendar(X(.5), Y(.15), 'JUNE 1893', circle=19, w=230), .1, (X(.5), Y(.15)))
    return S(sh, o + slam_stamp(sh, X(.5), Y(.62), 'NOT GUILTY', tt, size=72, col=GREEN), cam=shake(tt + .12, 8, .3))
@b
def _t15(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='shrug', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
