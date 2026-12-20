"""Chapter Short: Greenbrier Ghost, part 6 (cut from the Epilogue). Reuses the long video's cast and sets. No injury is shown."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost'))
from greenbrier_shots import *


@b
def _h01(sh):
    o = road_scene(dusk=True) + marker(X(.5), FY + 30, 1.25) + G(gzona(X(.5) + 150, FY - 40, .7, 'smug', op=.55), fade(.5, .6))
    o += boxpop(sh, X(.5), Y(.12), 'A GHOST HELPED CONVICT?', 'ghost', fill=RED, size=40)
    return S(sh, o, 'push', 1.06)
@b
def _h02(sh): return t_place(sh, mountains() + fence(FY + 30) + farmhouse(X(.5), FY - 10, .7), 'Greenbrier County, 1897.')
@b
def _h03(sh):
    o = plank_room(night=False) + staircase(X(.2), FY + 40, 7, 60, 50) + boxpop(sh, X(.72), Y(.14), 'ZONA HEASTER SHUE', 'Zona', fill='#5E6B78', size=34)
    return S(sh, o, 'push', 1.08)
@b
def _h04(sh):
    t = wt(sh, 'four')
    o = mary_bedroom() + person(X(.3), FYC + 60, P, expr='shocked', look=4, **MARY) + G(gzona(X(.76), FYC + 20, P * .85), fade(.4, .8))
    o += label(sh, X(.26), Y(.12), 'Mary Jane', (X(.3), FYC + 60 - 290 * P), wt(sh, 'Mary'))
    return S(sh, o + boxpop(sh, X(.72), Y(.12), '4 NIGHTS', tt=t, fill=RED))
@b
def _h05(sh):
    o = mary_bedroom() + person(X(.34), FYC + 60, P, expr='shocked', look=4, **MARY) + gzona(X(.7), FYC, P, 'sad', 'point_l')
    return S(sh, o, 'push', 1.06)
@b
def _h06(sh):
    o = mountains(snow=True, night=True) + schoolhouse(X(.5), FY - 60, .9, glow=True)
    o += popin(notebook(X(.5), Y(.66), 'NECK BROKEN', 480, 200, rot=-3), wt(sh, 'second'), (X(.5), Y(.66))); fx('paper', sh, wt(sh, 'second'))
    o += boxpop(sh, X(.5), Y(.12), 'EXHUMED', 'exhumed', fill='#5E6B78', size=40)
    return S(sh, o, 'push')
@b
def _h07(sh):
    o = court97(False)
    o += boxpop(sh, X(.5), Y(.24), '1 HR 10 MIN', 'hour', fill='#5E6B78', size=60) + jurybox(X(.1), FY + 40, 4, .9, 'neutral')
    return S(sh, o, 'push', 1.05)
@b
def _h08(sh):
    tt = wt(sh, 'Guilty')
    o = court97(True, 'determined') + jurybox(X(.1), FY + 40, 4, .9, 'determined')
    o += boxpop(sh, X(.5), Y(.66), 'LIFE IN PRISON', 'Life', fill='#2F4A6B', size=40)
    return S(sh, o + slam_stamp(sh, X(.5), Y(.22), 'GUILTY', tt, size=90), cam=shake(tt + .12, 8, .3))
@b
def _h09(sh):
    o = mountains(dusk=True) + farmhouse(X(.5), FY - 20, .7) + person(X(.5), FYC + 40, P, expr='determined', arms='cross', **dict(MARY, hair_col='white'))
    return S(sh, o + boxpop(sh, X(.5), Y(.12), 'NEVER RECANTED', 'never', fill=GREEN, size=40) + boxpop(sh, X(.5), Y(.22), 'DIED 1916', '1916', size=34), 'push')
@b
def _h10(sh):
    tt = wt(sh, '1991')
    o = road_scene() + G(marker(X(.5), FY + 30, 1.2), pop(wt(sh, 'marker'), .35), (X(.5), FY)) + boxpop(sh, X(.5), Y(.12), '1991', tt=tt, size=50)
    o += post_sign(X(.84), FY - 40, 'SMOOT', 28)
    return S(sh, o, 'push')
@b
def _h12(sh):
    o = court97(False) + witness_chair(X(.5), FY + 10, 1.1)
    for i, (t, w) in enumerate((('AUTOPSY', 'wasn'), ('HIS PAST', 'only'), ('HIS BEHAVIOUR', 'evidence'))):
        o += boxpop(sh, X(.5), Y(.12 + i * .1), t, tt=.3 + i * .45, fill=['#5E6B78', '#3E7C7A', '#7C2F35'][i], size=36)
    return S(sh, o, 'push')
@b
def _h13(sh):
    o = court97(False) + witness_chair(X(.62), FY + 10, 1.1) + person(X(.62), FY - 40, P * .9, expr='worried', **MARY)
    o += person(X(.28), FYC + 50, P, expr='smug', arms='point_r', look=5, **GARDNER)
    o += label(sh, X(.2), Y(.12), 'the defense', (X(.28), FYC + 50 - 290 * P), wt(sh, 'defense'))
    return S(sh, o, 'push')
@b
def _h14(sh): return t_close(sh, dict(MARY, expr='determined'), None, True, court97(False))
@b
def _h15(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='point_r', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)
