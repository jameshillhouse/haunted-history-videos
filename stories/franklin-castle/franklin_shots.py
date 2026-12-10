"""Franklin Castle (Short). Cast + locations for this story, then one builder per shot."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from shotlib import *

# ---------------- cast
TIEDEMANN = dict(skin='peach', suit='black', hair='side', hair_col='grey', beard='grey', tie='#7C2F35', shirt='#F4F1EA')   # grey beard = his trait
MEDIUM = dict(skin='white', suit='pink', hair='long', hair_col='grey', tie=None, lapels=False,
              extras='<path d="M-46 -232 Q0 -262 46 -232 L40 -214 Q0 -236 -40 -214 Z" fill="#6B4A7A" stroke="#161616" stroke-width="3"/>')
OWNER = dict(skin='white', suit='brown', hair='swoop', hair_col='dark', tie='#E3B53A', moustache='dark')
KREJCI = dict(skin='white', suit='grey', hair='side', hair_col='dark', glasses=True, tie='#2F3D5C')
MOM = dict(skin='white', suit='teal', hair='bun', hair_col='brown', tie=None, lapels=False)
DAD = dict(skin='white', suit='navy', hair='side', hair_col='dark', tie=None)
NEIGHBOR = dict(skin='grey', suit='black', hair='none', hat='fedora', hat_col='#3A3A3A', tie=None)

# ---------------- locations
STONE, STONE_D, SLATE = '#8E8A80', '#74706A', '#3E4656'
def castle(x, y, s=1, night=False, glow=False):
    """Generic four-storey dark stone mansion with a round turret and pointed roofs. (x, y) = centre of the base."""
    win = '#F2D98B' if night else '#5E6E7A'
    o = [f'<rect x="-190" y="-420" width="380" height="420" fill="{STONE}" stroke="{INK}" stroke-width="{LW2}"/>',
         f'<rect x="100" y="-420" width="90" height="420" fill="{STONE_D}"/>']
    for yy in range(-400, 0, 34):
        for xx in range(-180 + (yy // 34 % 2) * 30, 180, 60):
            o.append(f'<path d="M{xx} {yy} h52" stroke="{STONE_D}" stroke-width="2"/>')
    o.append(f'<path d="M-210 -420 L-120 -520 L40 -520 L210 -420 Z" fill="{SLATE}" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>')
    o.append(f'<rect x="-290" y="-500" width="110" height="500" fill="{STONE}" stroke="{INK}" stroke-width="{LW2}"/>')
    o.append(f'<path d="M-302 -500 L-235 -640 L-168 -500 Z" fill="{SLATE}" stroke="{INK}" stroke-width="{LW2}" stroke-linejoin="round"/>')
    def w(wx, wy, ww=40, wh=64, arch=True):
        top = f'M{wx} {wy + 16} Q{wx + ww / 2} {wy - 10} {wx + ww} {wy + 16}' if arch else ''
        return (f'<path d="M{wx} {wy + 16} V{wy + wh} H{wx + ww} V{wy + 16} Q{wx + ww / 2} {wy - 10} {wx} {wy + 16} Z" fill="{win}" stroke="{INK}" stroke-width="3"/>'
                f'<path d="M{wx + ww / 2} {wy + 4} V{wy + wh}" stroke="{INK}" stroke-width="2"/>')
    for fl in range(4):
        for wx in (-150, -60, 30, 120):
            o.append(w(wx, -400 + fl * 100))
    for fl in range(4):
        o.append(w(-255, -470 + fl * 110))
    o.append(f'<path d="M-40 0 V-80 Q0 -120 40 -80 V0 Z" fill="#3A2618" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<rect x="-70" y="-10" width="140" height="14" fill="{STONE_D}" stroke="{INK}" stroke-width="2"/>')
    if glow: o.append(f'<circle cx="-235" cy="-436" r="44" fill="#F2D98B" opacity=".3"/>')
    return g(x, y, s, ''.join(o))
def castle_scene(night=True, s=None, glow=False):
    hz = Y(.74)
    o = fill_bg('#1E2A44' if night else '#B9C9CF')
    o += (stars() + moon(X(.82), Y(.1))) if night else cloud(X(.2), Y(.1), .9)
    o += f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{"#2C3A3A" if night else "#7D8A6A"}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += tree(X(.08), hz + 10, 1.0, night=night) + castle(X(.56), hz + 4, s or .95, night, glow)
    o += ''.join(f'<rect x="{x}" y="{hz - 60}" width="10" height="70" fill="#1A1A1A"/>' for x in range(-20, int(W()) + 40, 34)) + f'<rect x="-40" y="{hz - 56}" width="{W() + 80}" height="8" fill="#1A1A1A"/>'
    if night: o += overlay_dark(.15)
    return o
def crystal_ball(x, y, s=1):
    return g(x, y, s, f'<path d="M-50 0 L-36 -26 H36 L50 0 Z" fill="#6B452E" stroke="{INK}" stroke-width="3"/><circle cx="0" cy="-74" r="52" fill="#BFE6FF" stroke="{INK}" stroke-width="4" opacity=".9"/><path d="M-24 -96 Q-14 -110 2 -112" stroke="#FFF" stroke-width="6" fill="none"/>')
def seance():
    return fill_bg('#3A2D4A') + f'<rect x="-200" y="{Y(.7)}" width="{W() + 400}" height="{H()}" fill="#5A3E5E"/>' + f'<path d="M-200 {Y(.7)} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
def hallway(night=True):
    hz = Y(.74)
    return wallpaper('#4A3E3A' if night else '#C9B48E', '#3A302C' if night else '#A8926A') + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="{WOOD_D}"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="{LW2}"/>' + (overlay_dark(.25) if night else '')
def candle(x, y, s=1):
    return g(x, y, s, f'<rect x="-10" y="-60" width="20" height="60" fill="#F4EFE2" stroke="{INK}" stroke-width="3"/><path d="M0 -62 Q-10 -80 0 -96 Q10 -80 0 -62 Z" fill="#F7C64A" stroke="{INK}" stroke-width="2"/><circle cx="0" cy="-78" r="40" fill="#F7E07A" opacity=".2"/>')
def bone(x, y, s=1, rot=0):
    return g(x, y, s, f'<path d="M-40 -6 H40 V6 H-40 Z" fill="#EDE6D3" stroke="{INK}" stroke-width="3"/><circle cx="-44" cy="-8" r="9" fill="#EDE6D3" stroke="{INK}" stroke-width="3"/><circle cx="-44" cy="8" r="9" fill="#EDE6D3" stroke="{INK}" stroke-width="3"/><circle cx="44" cy="-8" r="9" fill="#EDE6D3" stroke="{INK}" stroke-width="3"/><circle cx="44" cy="8" r="9" fill="#EDE6D3" stroke="{INK}" stroke-width="3"/>', rot=rot)


# ---------------- shots
@b
def _f01(sh):
    st, en, d = span(sh)
    flash = G(f'<rect x="-200" y="-200" width="{W() + 400}" height="{H() + 400}" fill="#FFFFFF"/>', [[0, {'o': 0}], [.6, {'o': 0}], [.65, {'o': .7}, 'h'], [.8, {'o': 0}], [.9, {'o': .5}, 'h'], [1.05, {'o': 0}]])
    bolt = G(f'<path d="M{X(.2)} -10 L{X(.26)} {Y(.12)} L{X(.22)} {Y(.12)} L{X(.3)} {Y(.26)}" stroke="#FFF7C0" stroke-width="8" fill="none"/>', [[0, {'o': 0}], [.6, {'o': 0}], [.62, {'o': 1}, 'h'], [1.0, {'o': 0}, 'h']])
    fx('boom', sh, .6, .6)
    o = castle_scene(True) + bolt + flash + popin(sign(X(.5), Y(.17), 'MOST HAUNTED IN OHIO?', size=42, fill='#F2EEE4', col=RED), wt(sh, 'most'), (X(.5), Y(.17)))
    return S(sh, o, 'pull')
@b
def _f02(sh):
    t = wt(sh, 'psychic')
    o = seance() + person(X(.38), Y(.86), 1.5, expr='closed', arms='hold', **MEDIUM) + crystal_ball(X(.72), Y(.72), 1.4)
    o += popin(price_box(X(.5), Y(.24), 'SCARIEST STORY', fill='#6B4A7A', size=50), .2, (X(.5), Y(.24)))
    o += popin(caps(X(.5), Y(.34), 'SOURCE: A PSYCHIC', 40, '#FFFFFF'), t, (X(.5), Y(.34)))
    return S(sh, o, 'push', 1.06)
@b
def _f03(sh):
    o = castle_scene(False, .9)
    return t_place(sh, o, 'Cleveland, 1881.')
@b
def _f04(sh):
    cx, fy, s = X(.5), Y(.66), 1.9
    o = stage(cx, fy) + G(person(cx, fy, s, expr='smug', arms='hold', **TIEDEMANN), fade(0, .35)); fx('boom', sh, 0, .45)
    o += label(sh, cx, Y(.13), 'Hannes Tiedemann', (cx + 40, fy - 196 * s - 60), .3)
    t1, t2 = wt(sh, 'grocer'), wt(sh, 'banker')
    o += popin(price_box(X(.28), Y(.73), 'GROCER', fill='#5E6B78', size=44), t1, (X(.28), Y(.73)))
    o += popin(price_box(X(.72), Y(.73), 'BANKER', fill=GREEN, size=44), t2, (X(.72), Y(.73)))
    o += G(arrow(X(.42), Y(.73), X(.56), Y(.73), RED, 26), wipe(t2 - .2, .3)); fx('coins', sh, t2, .4)
    return S(sh, o, 'push', 1.06)
@b
def _f05(sh):
    t1, t2 = wt(sh, 'Four'), wt(sh, '20')
    o = castle_scene(False, .9)
    o += popin(price_box(X(.5), Y(.13), '4 STORIES', fill='#5E6B78', size=54), t1, (X(.5), Y(.13)))
    o += popin(price_box(X(.5), Y(.23), '20+ ROOMS', fill=RED, size=54), t2, (X(.5), Y(.23))); fx('pop', sh, t1); fx('pop', sh, t2)
    return S(sh, o, 'push', 1.05)
@b
def _f06(sh):
    t = wt(sh, 'Emma')
    o = hallway(True) + person(X(.36), FY + 30, P * 1.1, expr='sad', look=4, **TIEDEMANN) + candle(X(.86), Y(.64), 1.4)
    o += f'<rect x="{X(.84) - 50}" y="{Y(.64)}" width="100" height="{Y(.1)}" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'
    o += popin(portrait(X(.56), Y(.14), 240, 270, f'<rect x="{X(.56)}" y="{Y(.14)}" width="300" height="300" fill="#DCCFB8"/>' + person(X(.56) + 120, Y(.14) + 330, .8, skin='white', suit='blue', hair='long', hair_col='dark', tie=None, lapels=False, expr='happy')), t, (X(.56) + 120, Y(.25)))
    o += popin(caps(X(.56) + 120, Y(.37), 'EMMA, 15', 44, '#F2EEE4'), t + .3, (X(.56) + 120, Y(.37)))
    return S(sh, o, 'push', 1.05)
@b
def _f07(sh):
    st, en, d = span(sh)
    o = castle_scene(True, glow=True)
    return S(sh, o, cam=push(d, 1.25), o=(X(.56) - 235 * .95, Y(.74) - 430 * .95))
@b
def _f08(sh):
    t = wt(sh, 'warned')
    o = hallway(False) + person(X(.22), FY + 30, P, expr='worried', look=5, **MOM) + person(X(.48), FY + 30, P, expr='shocked', look=5, **DAD)
    o += person(X(.82), FY + 30, P, expr='angry', flip=True, look=-5, **NEIGHBOR)
    o += gbub(sh, X(.55), Y(.2), 'basically:\nthis house is evil.\nMove out!', (X(.8), Y(.48)), t, 44)
    o += popin(price_box(X(.18), Y(.12), '1968', fill='#5E6B78', size=44), wt(sh, '1968'), (X(.18), Y(.12)))
    return S(sh, o)
@b
def _f09(sh):
    st, en, d = span(sh)
    t2 = wt(sh, 'baby')
    cx, cy = X(.5), Y(.38)
    win = (f'<path d="M{cx - 150} {cy + 220} V{cy - 120} Q{cx} {cy - 300} {cx + 150} {cy - 120} V{cy + 220} Z" fill="#F2D98B" stroke="{INK}" stroke-width="8"/>')
    lady = G(f'<g opacity=".85">' + person(cx, cy + 240, 1.6, skin=('#2A2A2E', '#1A1A1E'), suit=('#1A1A1E', '#101012'), hair='long', hair_col='#101012', tie=None, lapels=False, expr='closed') + '</g>',
             [[0, {'o': 0}], [.4, {'o': 0}], [1.2, {'o': 1}]])
    o = fill_bg(STONE) + ''.join(f'<path d="M{xx} {yy} h52" stroke="{STONE_D}" stroke-width="3"/>' for yy in range(0, int(H()), 40) for xx in range(-20 + (yy // 40 % 2) * 30, int(W()), 60))
    o += win + lady + f'<path d="M{cx} {cy - 200} V{cy + 220} M{cx - 150} {cy + 40} H{cx + 150}" stroke="{INK}" stroke-width="6"/>'
    o += popin(bubble(X(.5), Y(.7), 'waaah...', None, 52, kf=[]), t2, (X(.5), Y(.7))); fx('pop', sh, t2)
    o += popin(sign(X(.5), Y(.12), 'LOCALS SAY...', size=44, fill='#F2EEE4', col='#6B4A7A'), .1, (X(.5), Y(.12)))
    return S(sh, o, 'push', 1.06)
@b
def _f10(sh):
    st, en, d = span(sh)
    t = wt(sh, 'bones')
    o = hallway(True)
    o += f'<rect x="{X(.5) - 170}" y="{Y(.26)}" width="340" height="{Y(.48)}" fill="#141014" stroke="{INK}" stroke-width="5"/>'
    o += popin(bone(X(.44), Y(.66), 1.3, -20) + bone(X(.58), Y(.62), 1.2, 30) + bone(X(.5), Y(.7), 1.1, 5), t, (X(.5), Y(.66)))
    o += G(door(X(.5) - 170, Y(.26), 340, Y(.48), '#6B4A31'), [[0, {'sx': 1}], [t - .4, {'sx': 1}], [t, {'sx': .12}, 'o']], (X(.5) - 170, Y(.5)))
    o += popin(price_box(X(.5), Y(.15), '1975', fill='#5E6B78', size=56), wt(sh, '1975'), (X(.5), Y(.15))); fx('thud', sh, t, .6)
    return S(sh, o, 'push', 1.08)
@b
def _f11(sh):
    t = wt(sh, 'planted')
    o = castle_scene(False, .8) + person(X(.3), FY + 60, P * 1.05, expr='smug', arms='present', **OWNER)
    o += sign(X(.3), Y(.3) if False else Y(.3), 'GHOST TOURS $', size=44, fill=GOLD)
    o += popin(price_box(X(.66), Y(.16), 'PLANTED?', fill=RED, size=56), t, (X(.66), Y(.16))); fx('thud', sh, t, .5)
    return S(sh, o)
@b
def _f12(sh):
    t = wt(sh, 'confessed')
    o = seance() + person(X(.38), Y(.86), 1.5, expr='surprised', arms='up', **MEDIUM) + crystal_ball(X(.72), Y(.72), 1.4)
    o += G(f'<g opacity=".55">' + person(X(.72), Y(.5), .7, expr='sad', **TIEDEMANN) + '</g>', [[0, {'o': 0}], [.5, {'o': 1}]])
    o += newspaper(X(.5), Y(.22), 460, 300, 'MEDIUM: GHOST\nCONFESSED', '1980', rot=-3, masthead='THE EVENING PAPER')
    o += gbub(sh, X(.36), Y(.46), 'basically:\nhe confessed!', (X(.38), Y(.6)), t, 44)
    fx('paper', sh, .1)
    return S(sh, o)
@b
def _f13(sh):
    st, en, d = span(sh)
    ln = line(sh)
    hx, hy, s = X(.5), Y(.62), 2.2
    o = info_bg() + person(hx, feet_for(hy, s), s, expr='smug', talk=(ln['t0'], ln['t1']), **KREJCI)
    o += say(X(.5), Y(.36), 'The servant girl\nand niece never\nexisted.', 54, to=(hx, hy - 44 * s - 6), kf=appear(ln['t0']))
    o += popin(sign(X(.5), Y(.15), 'HISTORIAN\nWILLIAM KREJCI', size=36, fill='#F2EEE4'), .1, (X(.5), Y(.15)))
    return S(sh, o, cam=push(d, 1.05), o=(hx, hy))
@b
def _f14(sh):
    t1, t2 = wt(sh, 'secret'), wt(sh, 'small')
    o = hallway(False) + staircase(X(.3), Y(.74), 5, 44, 40)
    o += popin(price_box(X(.5), Y(.22), 'SECRET PASSAGES?', fill='#5E6B78', size=48), t1, (X(.5), Y(.22)))
    o += G(f'<path d="M{X(.5) - 230} {Y(.22)} H{X(.5) + 230}" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>', draw(t2, .3))
    o += popin(price_box(X(.5), Y(.36), "SERVANTS' STAIRS", fill=GREEN, size=48), t2 + .3, (X(.5), Y(.36))); fx('pop', sh, t2 + .3)
    return S(sh, o)
@b
def _f16(sh):
    o = castle_scene(True) + crowd(X(.05), X(.95), Y(.92), 2, 1.0, seed=7)
    o += popin(sign(X(.5), Y(.14), 'TOURS + OVERNIGHT STAYS', size=36, fill=GOLD), wt(sh, 'tours'), (X(.5), Y(.14))); fx('crowd', sh, .1, .4)
    return S(sh, o, 'pull')
@b
def _f17(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.05, 2.6, expr='grin', arms='up', talk=(ln['t0'], ln['t1']))
    o += popin(sign(X(.5), Y(.14), 'FOLLOW', size=56, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.14)))
    return S(sh, o)
