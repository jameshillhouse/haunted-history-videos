"""Chapter Short: Lizzie Borden, part 2: The Dress (9:16). Reuses the long video's cast and props.
Violence never shown: no bodies, no injuries, no weapon in use."""
import sys, os
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, '..', '..', 'lib')); sys.path.insert(0, os.path.join(_D, '..', 'greenbrier-ghost')); sys.path.insert(0, os.path.join(_D, '..', 'lizzie-borden'))
from lizzie_shots import *
B.clear()

LIGHT_BLUE = '#9DBBDD'


def dress_lb(x, y, s=1):
    """The light blue dress with a dark navy diamond figure."""
    dm = ''.join(f'<path d="M{dx} {dy - 8} l7 8 l-7 8 l-7 -8 Z" fill="#23305A"/>' for dx in (-36, 0, 36) for dy in (-120, -80, -40))
    return g(x, y, s, dress(0, 0, 1, LIGHT_BLUE) + dm)


def burn_scene(sh, tt, lizzie=True):
    o = kitchen() + stove(X(.64), FY + 10, 1.25, True, kf_fire=fade(max(0, tt - .2), .4))
    o += G(dress_lb(X(.5), FY - 200, .55), [[0, {'o': 1}], [tt, {'o': 1, 'tx': 0, 's': 1}], [tt + .7, {'o': 0, 'tx': 70, 's': .6}, 'i']], (X(.5), FY - 260))
    if lizzie: o += person(X(.24), FY + 40, P * .95, expr='neutral', arms='present', look=5, **LIZZIE)
    fx('whoosh', sh, tt, .4)
    return o


@b
def _h01(sh):
    tt = wt(sh, 'burn')
    o = burn_scene(sh, tt) + slam_stamp(sh, X(.5), Y(.2), 'NOT GUILTY', wt(sh, 'still'), size=64, col=GREEN)
    return S(sh, o, 'push', 1.06)
@b
def _h02(sh): return t_place(sh, second_street(), 'Fall River, August 1892.')
@b
def _h03(sh):
    o = parlor() + person(X(.26), FY + 30, P * .95, expr='determined', arms='hold', look=5, **dict(OFFICER, extras=badge2() + '<rect x="16" y="-118" width="30" height="40" fill="#FBF8F0" stroke="#161616" stroke-width="2"/>'))
    o += person(X(.74), FY + 30, P * .95, expr='neutral', look=-4, flip=True, **LIZZIE)
    o += gbub(sh, X(.4), Y(.22), 'Where were you?', tail=(X(.28), Y(.4)), t0=wt(sh, 'Police'))
    return S(sh, o, 'push')
@b
def _h04(sh):
    o = yard() + barn(X(.5), Y(.8) + 4, 1.05) + person(X(.5), FY + 70, P, expr='neutral', look=-3, **LIZZIE)
    o += gbub(sh, X(.5), Y(.16), 'basically:\nLooking for sinkers.', tail=(X(.5), Y(.38)), t0=wt(sh, 'First'), size=40)
    o += gbub(sh, X(.5), Y(.32), 'No wait. Eating pears.', tail=(X(.52), Y(.42)), t0=wt(sh, 'Then'), size=40)
    return S(sh, o, 'push')
@b
def _h05(sh):
    o = cellar() + lantern_glow(X(.5), Y(.4), 320) + hatchet_head(X(.52), Y(.4), 2.0)
    o += person(X(.24), FY + 60, P * .85, expr='surprised', arms='hold', look=6, **OFFICER) + lantern(X(.24) + 54, FY - 90, 1)
    o += boxpop(sh, X(.5), Y(.18), 'BROKEN HANDLE', 'broken', fill=RED, size=44)
    return S(sh, o, 'push', 1.06, o=(X(.5), Y(.4)))
@b
def _h06(sh):
    o = cellar() + lantern_glow(X(.5), Y(.44), 380) + hatchet_head(X(.5), Y(.46), 2.8)
    o += boxpop(sh, X(.5), Y(.2), 'TO HIDE BLOODSTAINS?', 'hide', fill='#5E6B78', size=36)
    return S(sh, o + slam_stamp(sh, X(.5), Y(.64), 'NEVER PROVEN', wt(sh, 'never'), size=56), 'push', 1.06)
@b
def _h07(sh):
    o = drugstore() + person(X(.72), FY - 30, P * .9, expr='angry', flip=True, **CLERK) + person(X(.28), FY - 30, P * .9, expr='neutral', look=5, **LIZZIE)
    o += f'<rect x="-200" y="{Y(.72)}" width="{W() + 400}" height="{Y(.3)}" fill="{WOOD_D}" stroke="{INK}" stroke-width="{LW2}"/><rect x="-200" y="{Y(.72) - 14}" width="{W() + 400}" height="18" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'
    o += poison(X(.5), Y(.72) - 14, 1.2) + boxpop(sh, X(.5), Y(.14), 'PRUSSIC ACID', 'prussic', fill='#5A7A9A', size=40)
    o += gbub(sh, X(.36), Y(.28), "basically:\nIt's for moths.", tail=(X(.3), Y(.4)), t0=wt(sh, 'moths'), size=40)
    return S(sh, o, 'push')
@b
def _h08(sh):
    st, en, d = span(sh)
    o = second_street(s=.9, house_x=X(.78))
    o += G(person(X(.62), FY + 60, P * .9, expr='determined', walk=(0, d), **OFFICER) + person(X(.42), FY + 60, P * .9, expr='sad', walk=(0, d), **LIZZIE), [[0, {'tx': X(.1)}], [d, {'tx': -X(.2)}, 'l']])
    o += popin(calendar(X(.5), Y(.2), 'AUGUST 1892', circle=10, w=280), wt(sh, 'August'), (X(.5), Y(.2))); fx('ding', sh, wt(sh, 'August'))
    return S(sh, o)
@b
def _h09(sh): return spot(sh, dict(ALICE, expr='worried', arms='hold'), 'Alice Russell')
@b
def _h10(sh):
    o = burn_scene(sh, wt(sh, 'burned')) + boxpop(sh, X(.5), Y(.14), 'THE SUNDAY AFTER', 'Sunday', size=40)
    return S(sh, o, 'push')
@b
def _h11(sh):
    o = kitchen() + person(X(.32), FY + 40, P * 1.05, expr='neutral', arms='hold', look=4, **LIZZIE) + dress_lb(X(.7), FY - 30, .8)
    o += gbub(sh, X(.5), Y(.2), 'basically:\nRuined. Old paint.', tail=(X(.36), Y(.38)), t0=wt(sh, 'Ruined'), size=42)
    o += boxpop(sh, X(.7), Y(.42), 'LIGHT BLUE', 'light', fill='#4D6FA3', size=32)
    return S(sh, o, 'push')
@b
def _h12(sh):
    o = fill_bg('#4A3324') + document(X(.5), Y(.44), 460, 600, 'INDICTMENT', 10, rot=-3, sig=True)
    o += boxpop(sh, X(.5), Y(.14), 'DECEMBER 1892', 'December', size=44)
    return S(sh, o + slam_stamp(sh, X(.5), Y(.5), 'INDICTED', wt(sh, 'indicted'), size=70), 'push', 1.05)
@b
def _h13(sh):
    o = court_scene(False) + witness_chair(X(.5), FY + 30, 1.3) + sitting(X(.5), FY - 40, P, EMMA, expr='determined')
    o += label(sh, X(.26), Y(.34), 'Emma', (X(.42), Y(.44)), wt(sh, 'Emma'))
    o += gbub(sh, X(.5), Y(.18), 'basically:\nAn old, paint-covered dress.', tail=(X(.52), Y(.38)), t0=wt(sh, 'Just'), size=38)
    return S(sh, o, 'push')
@b
def _h14(sh):
    tt = wt(sh, 'Not')
    o = court_scene(False) + jurybox(X(.08), FY + 60, 4, .7) + person(X(.76), feet_for(Y(.48), 1.5), 1.5, expr='surprised', **LIZZIE_BLACK)
    o += boxpop(sh, X(.5), Y(.12), 'WEAPON NEVER FOUND', 'weapon', size=36)
    o += popin(calendar(X(.24), Y(.3), 'JUNE 1893', circle=19, w=220), wt(sh, 'June'), (X(.24), Y(.3)))
    return S(sh, o + slam_stamp(sh, X(.4), Y(.67), 'NOT GUILTY', tt, size=64, col=GREEN), cam=shake(tt + .12, 8, .3))
@b
def _h16(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='shrug', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 24 if WIDE else 16))
    return B[sh['id']](sh)
