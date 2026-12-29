"""Short: Flight 19 (9:16). Generic 1940s Navy-style planes with no insignia. No crash is shown:
planes fly into dusk, the flying boat is a blip that goes off radar, the ship's crew sees a far-off glow."""
import sys, os, math
_D = os.path.dirname(os.path.abspath(__file__))
for p in ('../../lib', '../flannan-isles', '../lizzie-borden', '../greenbrier-ghost'): sys.path.insert(0, os.path.join(_D, p))
from flannan_shots import *
B.clear()

# ---------------------------------------------------------------- cast
FLIGHT = ('#5A6B4E', '#46553C')   # olive-drab flight suit
def goggles(): return '<path d="M-40 -232 Q0 -250 40 -232" stroke="#6B452E" stroke-width="7" fill="none"/><circle cx="-16" cy="-238" r="10" fill="#9FC3D8" stroke="#161616" stroke-width="2.6"/><circle cx="16" cy="-238" r="10" fill="#9FC3D8" stroke="#161616" stroke-width="2.6"/>'
TAYLOR = dict(skin='peach', suit=FLIGHT, hair='side', hair_col='brown', hat='cap', hat_col='#6B452E', tie=None, lapels=False, moustache='brown', extras=goggles())
STUDENT = dict(skin='white', suit=FLIGHT, hair='none', hat='cap', hat_col='#6B452E', tie=None, lapels=False, extras=goggles())
MOTHER = dict(skin='white', suit=('#4A4458', '#3A3546'), hair='bun', hair_col='grey', tie=None, lapels=False, glasses=True)
WRITER = dict(skin='white', suit='grey', hair='side', hair_col='grey', glasses=True, tie='#C0392F')
DECK = dict(skin='white', suit='navy', hair='none', hat='cap', hat_col='#2B2C30', tie=None, lapels=False)

PLANE = ('#4E6378', '#3C4E60')


def plane(x, y, s=1, flip=False, col=PLANE, prop_t=None):
    """Generic single-engine 1940s torpedo bomber, side view, no insignia. (x, y) = centre."""
    c, d = col
    body = (f'<path d="M-150 0 Q-150 -26 -110 -30 L90 -34 Q130 -34 140 -16 L150 0 Q140 18 100 20 L-110 18 Q-150 16 -150 0 Z" fill="{c}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-40 -32 Q-20 -64 40 -64 Q70 -60 80 -34 Z" fill="#9FC3D8" stroke="{INK}" stroke-width="3.4"/>'
            f'<path d="M-10 -62 V-34 M30 -64 V-34" stroke="{INK}" stroke-width="2.4"/>'
            f'<path d="M-140 -10 L-170 -78 L-128 -78 L-100 -20 Z" fill="{d}" stroke="{INK}" stroke-width="3.4"/>'
            f'<path d="M-60 6 L60 6 L40 30 L-40 30 Z" fill="{d}" stroke="{INK}" stroke-width="3.4"/>'
            f'<path d="M-10 -32 Q-60 -40 -100 -30" stroke="#FFFFFF" stroke-width="4" opacity=".25" fill="none"/>'
            f'<rect x="146" y="-14" width="12" height="28" rx="4" fill="#2B2C30" stroke="{INK}" stroke-width="2.4"/>')
    blade = f'<ellipse cx="160" cy="0" rx="5" ry="44" fill="#8E9196" stroke="{INK}" stroke-width="2"/>'
    if prop_t: blade = G(blade, [[0, {'sy': 1}]] + [[i * .06, {'sy': (-1 if i % 2 else 1)}, 'l'] for i in range(1, int(prop_t / .06))], (160, 0))
    return g(x, y, s, body + blade, flip)


def flying_boat(x, y, s=1):
    c, d = ('#7E8A96', '#646F7A')
    b = (f'<path d="M-170 0 Q-160 30 -100 34 L120 30 Q170 20 180 -4 L160 -20 L-150 -14 Z" fill="{c}" stroke="{INK}" stroke-width="4"/>'
         f'<path d="M-170 -10 L-200 -80 L-160 -80 L-130 -16 Z" fill="{d}" stroke="{INK}" stroke-width="3.4"/>'
         f'<path d="M-240 -64 Q20 -90 240 -64 L240 -54 Q20 -80 -240 -54 Z" fill="{d}" stroke="{INK}" stroke-width="3.4"/>'
         + ''.join(f'<ellipse cx="{ex}" cy="-58" rx="26" ry="14" fill="{c}" stroke="{INK}" stroke-width="3"/>' for ex in (-70, 70))
         + ''.join(f'<circle cx="{wx}" cy="-2" r="6" fill="#9FC3D8" stroke="{INK}" stroke-width="2"/>' for wx in range(-90, 110, 34)))
    return g(x, y, s, b)


def sky(top='#A9C9DE', dusk=False, night=False):
    col = '#1C2440' if night else ('#D98C6A' if dusk else top)
    o = fill_bg(col)
    if night: o += stars(50)
    else: o += cloud(X(.2), Y(.12), .9) + cloud(X(.78), Y(.2), .7)
    return o


def sea_below(y, night=False):
    return f'<rect x="-200" y="{y}" width="{W() + 400}" height="{H()}" fill="{NSEA if night else SEA}"/><path d="M-200 {y} H{W() + 200}" stroke="{INK}" stroke-width="3"/>' + waves(y, '#FFFFFF', 3, op=.35 if night else .5)


def airfield():
    hz = Y(.62)
    o = sky() + f'<rect x="-200" y="{hz}" width="{W() + 400}" height="{H()}" fill="#9AA28A"/><path d="M-200 {hz} H{W() + 200}" stroke="{INK}" stroke-width="3"/>'
    o += f'<rect x="-200" y="{hz + 120}" width="{W() + 400}" height="140" fill="#6E6E70" stroke="{INK}" stroke-width="3"/>'
    o += f'<path d="M{X(.05)} {hz} V{hz - 260} H{X(.6)} V{hz}" fill="#B9B2A2" stroke="{INK}" stroke-width="4"/><path d="M{X(.05)} {hz - 260} Q{X(.325)} {hz - 380} {X(.6)} {hz - 260}" fill="#8E9196" stroke="{INK}" stroke-width="4"/>'
    o += f'<rect x="{X(.12)}" y="{hz - 180}" width="{X(.41)}" height="180" fill="#3A3D44" stroke="{INK}" stroke-width="3"/>'
    o += g(X(.82), hz, 1, f'<rect x="-14" y="-300" width="28" height="300" fill="#C9C2B2" stroke="{INK}" stroke-width="3"/><rect x="-50" y="-360" width="100" height="70" fill="#9FC3D8" stroke="{INK}" stroke-width="4"/><path d="M-60 -360 H60" stroke="{INK}" stroke-width="6"/>')
    return o


def compass(cx, cy, r, kf=None):
    face = (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#F4F1E8" stroke="{INK}" stroke-width="6"/><circle cx="{cx}" cy="{cy}" r="{r + 14}" fill="none" stroke="#2B2C30" stroke-width="14"/>'
            + ''.join(caps(cx + (r * .72) * math.sin(a), cy - (r * .72) * math.cos(a), t, r * .22) for a, t in ((0, 'N'), (math.pi / 2, 'E'), (math.pi, 'S'), (-math.pi / 2, 'W'))))
    needle = f'<path d="M{cx} {cy - r * .6} L{cx + 12} {cy} L{cx} {cy + r * .6} L{cx - 12} {cy} Z" fill="{RED}" stroke="{INK}" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="8" fill="{INK}"/>'
    return face + (G(needle, kf, (cx, cy)) if kf else needle)


def mini_map(cx, cy, w, h, keys_dot=True):
    """Florida + Keys + Bahamas as simple shapes on blue."""
    o = f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="10" fill="#4F86A8" stroke="{INK}" stroke-width="4"/>'
    fl = f'M{cx - w * .42} {cy - h * .5} H{cx - w * .05} L{cx - w * .02} {cy - h * .2} Q{cx + w * .02} {cy + h * .1} {cx - w * .08} {cy + h * .22} Q{cx - w * .16} {cy + h * .1} {cx - w * .22} {cy - h * .12} L{cx - w * .42} {cy - h * .26} Z'
    o += f'<path d="{fl}" fill="#D9C68E" stroke="{INK}" stroke-width="3"/>'
    if keys_dot: o += ''.join(f'<circle cx="{cx - w * .1 - i * w * .05}" cy="{cy + h * .28 + i * h * .02}" r="7" fill="#D9C68E" stroke="{INK}" stroke-width="2"/>' for i in range(5))
    o += ''.join(f'<ellipse cx="{cx + w * dx}" cy="{cy + h * dy}" rx="{w * .05}" ry="{h * .03}" fill="#D9C68E" stroke="{INK}" stroke-width="2.4"/>' for dx, dy in ((.2, -.1), (.28, .02), (.34, .16), (.22, .24)))
    o += caps(cx - w * .26, cy - h * .32, 'FLORIDA', w * .06, INK) + caps(cx - w * .26, cy + h * .4, 'THE KEYS', w * .05, '#FFFFFF') + caps(cx + w * .3, cy - h * .25, 'BAHAMAS', w * .05, '#FFFFFF')
    return o


def cockpit_bg(night=False):
    o = sky(night=night, dusk=not night) + sea_below(Y(.7), night)
    o += f'<path d="M{X(.02)} {Y(.8)} L{X(.1)} {Y(.04)} M{X(.98)} {Y(.8)} L{X(.9)} {Y(.04)}" stroke="#2B2C30" stroke-width="18"/>'
    return o


def dash(night=False):
    o = f'<path d="M-200 {Y(.78)} Q{X(.5)} {Y(.74)} {W() + 200} {Y(.78)} V{H() + 200} H-200 Z" fill="#3A3D44" stroke="{INK}" stroke-width="5"/>'
    o += ''.join(f'<circle cx="{X(k)}" cy="{Y(.86)}" r="34" fill="#F4F1E8" stroke="{INK}" stroke-width="4"/><path d="M{X(k)} {Y(.86)} l18 -18" stroke="{INK}" stroke-width="4"/>' for k in (.18, .82))
    return o + (overlay_dark(.1) if night else '')


def pilot(x, s, who, **k): return person(x, feet_for(Y(.5), s), s, **dict(who, **k))


def magazine64(cx, cy, w=420, h=560, rot=-3):
    tri = f'<path d="M{cx - w * .22} {cy + h * .02} L{cx + w * .2} {cy - h * .1} L{cx + w * .1} {cy + h * .26} Z" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="14 8"/>'
    return (f'<g transform="rotate({rot} {cx} {cy})"><rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="#F4EFE2" stroke="{INK}" stroke-width="{LW2}"/>'
            f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h * .16}" fill="#2F3D5C" stroke="{INK}" stroke-width="{LW2}"/>'
            + caps(cx, cy - h / 2 + h * .08, 'ADVENTURE MONTHLY', w * .07, '#FFFFFF')
            + f'<rect x="{cx - w * .4}" y="{cy - h * .22}" width="{w * .8}" height="{h * .56}" fill="#4F86A8" stroke="{INK}" stroke-width="3"/>' + tri
            + caps(cx, cy + h * .42, 'THE DEADLY TRIANGLE', w * .07, INK) + '</g>')


def tbox(sh, x, y, t, word, fill='#5E6B78', size=46): return boxpop(sh, x, y, t, word, fill=fill, size=size)


# ---------------------------------------------------------------- shots
@b
def _f01(sh):
    st, en, d = span(sh)
    o = sky('#8E9BA8') + ''.join(g(X(fx_), Y(fy), k, blob_cloud('#6E7884')) for fx_, fy, k in ((.2, .44, 1.6), (.7, .38, 1.9), (.5, .52, 1.5)))
    o += sea_below(Y(.7))
    for i in range(5):
        x0, y0 = X(.1) + i * 40, Y(.3) + (i % 2) * 70 + i * 18
        o += G(plane(x0, y0, .42, prop_t=d), [[0, {'tx': 0, 'o': 1}], [d * .7, {'tx': X(.6)}, 'l'], [d * .85, {'o': 0}]])
    o += tbox(sh, X(.5), Y(.12), '5 BOMBERS: GONE', 'Five', RED, 44)
    o += tbox(sh, X(.5), Y(.21), '+ 1 RESCUE PLANE', 'Then', '#5E6B78', 44)
    return S(sh, o, 'push', 1.05)
@b
def _f02(sh):
    o = airfield() + calendar_card(sh, 'DEC 5, 1945', wt(sh, 'December'), X(.5), Y(.2))
    return t_place(sh, o, 'Fort Lauderdale, 1945.')
@b
def _f03(sh):
    hz = Y(.62)
    o = airfield() + ''.join(plane(X(.5) - 140 + i * 70, hz + 110 - i * 30 + 60, .55 - i * .04) for i in range(5)[::-1])
    o += tbox(sh, X(.5), Y(.12), '5 PLANES', 'Five', '#5E6B78', 50) + tbox(sh, X(.5), Y(.21), '14 MEN', '14', RED, 50)
    return S(sh, o, 'pull')
@b
def _f04(sh): return t_spot(sh, dict(TAYLOR, expr='determined', arms='hips'), label='Lt. Charles Taylor')
@b
def _f05(sh):
    st, en, d = span(sh)
    o = sky() + sea_below(Y(.6)) + ''.join(plane(X(.25) + i * 80, Y(.36) + i * 40, .45, prop_t=d) for i in range(5))
    o += ''.join(G(f'<path d="M{X(.5) - r} {Y(.18)} Q{X(.5)} {Y(.18) - r * .7} {X(.5) + r} {Y(.18)}" fill="none" stroke="#FFFFFF" stroke-width="6"/>', [[0, {'o': 0}], [.3 + k * .25, {'o': 0}], [.4 + k * .25, {'o': 1}]]) for k, r in enumerate((40, 80, 120)))
    fx('click', sh, .3, .6)
    return S(sh, o, 'pan')
@b
def _f06(sh):
    ln = line(sh)
    st, en, d = span(sh)
    spin = [[0, {'r': 0}], [d, {'r': 900}, 'l']]
    o = cockpit_bg() + pilot(X(.5), 2.3, TAYLOR, expr='worried', talk=(ln['t0'], ln['t1'])) + dash()
    o += compass(X(.5), Y(.84), 90, spin)
    o += say(X(.5), Y(.16), 'Both my compasses\nare out.', TS, to=(X(.5), Y(.3)), kf=appear(ln['t0']))
    return S(sh, o, 'push', 1.05)
@b
def _f07(sh):
    ln = line(sh)
    o = cockpit_bg() + pilot(X(.3), 2.1, TAYLOR, expr='determined', talk=(ln['t0'], ln['t1'])) + dash()
    o += thought(X(.68), Y(.3), 360, 300, mini_map(X(.68), Y(.3), 230, 180), trail=(X(.42), Y(.42)), kf=pop(.2))
    o += say(X(.5), Y(.1), "I am sure I'm\nin the Keys.", TS, to=(X(.3), Y(.3)), kf=appear(ln['t0']))
    return S(sh, o, 'push', 1.04)
@b
def _f08(sh):
    st, en, d = span(sh)
    o = fill_bg('#2B3A4A') + mini_map(X(.5), Y(.42), 640, 640, True)
    zig = f'M{X(.5) + 40} {Y(.5)} L{X(.5) + 110} {Y(.56)} L{X(.5) + 60} {Y(.6)} L{X(.5) + 150} {Y(.62)} L{X(.5) + 90} {Y(.54)} L{X(.5) + 170} {Y(.5)}'
    o += G(f'<path d="{zig}" fill="none" stroke="{RED}" stroke-width="7" stroke-dasharray="16 10" stroke-linecap="round"/>', draw(wt(sh, 'turned'), max(.6, d - wt(sh, 'turned') - .3)))
    o += popin(caps(X(.5) + 210, Y(.6), '?', 70, '#F7D35C', stroke=INK, sw=6), wt(sh, 'again'), (X(.5) + 210, Y(.6)))
    o += popin(caps(X(.5), Y(.12), 'WHERE HE THOUGHT: THE KEYS', 34, '#FFFFFF'), wt(sh, 'south'), (X(.5), Y(.12)))
    o += popin(f'<circle cx="{X(.5) - 64}" cy="{Y(.42) + 190}" r="56" fill="none" stroke="#F7D35C" stroke-width="6"/>', wt(sh, 'south'), (X(.5) - 64, Y(.42) + 190))
    return S(sh, o, 'push', 1.04)
@b
def _f09(sh):
    ln = line(sh)
    o = cockpit_bg() + pilot(X(.5), 2.3, STUDENT, expr='worried', talk=(ln['t0'], ln['t1'])) + dash()
    o += say(X(.5), Y(.14), 'If we could just fly west,\nwe could get home.', TS, to=(X(.5), Y(.3)), kf=appear(ln['t0']))
    return S(sh, o, 'push', 1.05)
@b
def _f10(sh):
    st, en, d = span(sh)
    o = sky(dusk=True) + f'<circle cx="{X(.5)}" cy="{Y(.58)}" r="90" fill="#F2A65A" stroke="{INK}" stroke-width="3"/>'
    o = G(o, [[0, {'ty': 0}], [d, {'ty': 0}]]) + G(fill_bg('#1C2440'), [[0, {'o': 0}], [d * .9, {'o': .75}]]) + sea_below(Y(.62))
    o += ''.join(plane(X(.25) + i * 80, Y(.36) + i * 36, .42, prop_t=d) for i in range(5))
    gx, gy = X(.5), Y(.3)
    o += f'<path d="M{gx - 120} {gy} A120 120 0 0 1 {gx + 120} {gy}" fill="#F4F1E8" stroke="{INK}" stroke-width="6"/>' + caps(gx - 96, gy - 18, 'E', 30, RED) + caps(gx + 96, gy - 18, 'F', 30)
    o += G(f'<path d="M{gx} {gy} L{gx} {gy - 104}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>', [[0, {'r': 50}], [wt(sh, 'fuel'), {'r': 50}], [d, {'r': -72}, 'io']], (gx, gy))
    o += popin(caps(X(.5), Y(.1), 'FUEL', 56, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'fuel'), (X(.5), Y(.12)))
    return S(sh, o, 'push', 1.04)
@b
def _f11(sh):
    ln = line(sh)
    o = cockpit_bg(night=True) + pilot(X(.5), 2.3, TAYLOR, expr='sad', talk=(ln['t0'], ln['t1'])) + dash(True)
    o += say(X(.5), Y(.14), 'When the first plane\ndrops below ten gallons,\nwe all go down together.', 46, to=(X(.5), Y(.3)), kf=appear(ln['t0']))
    o += tbox(sh, X(.5), Y(.7), '10 GALLONS', 'ten', RED, 50)
    return S(sh, o, 'push', 1.06)
@b
def _f13(sh):
    st, en, d = span(sh)
    o = sky(night=True) + sea_below(Y(.64), True) + G(flying_boat(X(.4), Y(.5), .8), [[0, {'tx': -60, 'ty': 40}], [d, {'tx': 120, 'ty': -80}, 'l']])
    o += label(sh, X(.5), Y(.13), 'Mariner flying boat', (X(.42), Y(.4)), .3)
    o += tbox(sh, X(.5), Y(.66), '13 MEN ABOARD', '13', RED, 48)
    fx('whoosh', sh, .2, .5)
    return S(sh, o, 'push', 1.04)
@b
def _f14(sh):
    st, en, d = span(sh)
    t = wt(sh, 'flames')
    cx, cy, r = X(.5), Y(.24), 170
    radar = (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0E2A1E" stroke="{INK}" stroke-width="6"/>' + ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r * k}" fill="none" stroke="#3FBF6A" stroke-width="2" opacity=".6"/>' for k in (.33, .66))
             + f'<path d="M{cx - r} {cy} H{cx + r} M{cx} {cy - r} V{cy + r}" stroke="#3FBF6A" stroke-width="2" opacity=".6"/>')
    blip = G(f'<circle cx="{cx + 60}" cy="{cy - 50}" r="12" fill="#7CF08A"/>', [[0, {'o': 1}], [wt(sh, 'radar') - .1, {'o': 1}], [wt(sh, 'radar'), {'o': 0}, 'h']])
    o = sky(night=True) + sea_below(Y(.66), True)
    o += G(f'<ellipse cx="{X(.82)}" cy="{Y(.66)}" rx="60" ry="26" fill="#F2A65A" opacity=".8"/><path d="M{X(.8)} {Y(.66)} q8 -40 18 -10 q10 -30 14 6" fill="#F7D35C"/>', [[0, {'o': 0}], [t, {'o': 0}], [t + .4, {'o': 1}]])
    o += f'<path d="M-200 {Y(.84)} H{X(.6)} L{X(.5)} {Y(.94)} H-200 Z" fill="#3A3D44" stroke="{INK}" stroke-width="4"/>'
    o += person(X(.2), Y(.86), P * .9, expr='shocked', arms='point_r', **DECK) + person(X(.42), Y(.86), P * .8, expr='surprised', **DECK)
    o += radar + blip + popin(caps(cx, cy + r + 40, 'OFF RADAR', 44, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'radar'), (cx, cy + r + 40))
    fx('ding', sh, wt(sh, 'radar'), .4)
    return S(sh, o, 'push', 1.04)
@b
def _f15(sh):
    o = seascape(hz=Y(.5)) + tbox(sh, X(.5), Y(.2), '27 MEN LOST', '27', RED, 56) + tbox(sh, X(.5), Y(.32), 'NO WRECKAGE', 'wreckage', '#5E6B78', 48) + tbox(sh, X(.5), Y(.42), 'NO BODIES', 'bodies', '#5E6B78', 48)
    return S(sh, o, 'push', 1.05)
@b
def _f16(sh):
    t1, t2 = wt(sh, 'mother'), wt(sh, 'unknown')
    o = office('#C9B89A') + person(X(.24), Y(.74), P * .9, expr='angry', arms='point_r', **MOTHER) + label(sh, X(.3), Y(.12), "Taylor's mother", (X(.24), Y(.4)), t1)
    o += document(X(.64), Y(.48), 380, 480, 'NAVY BOARD', 5, rot=3)
    o += G(f'<g transform="rotate(-14 {X(.64)} {Y(.52)})"><rect x="{X(.64) - 160}" y="{Y(.52) - 30}" width="320" height="60" rx="6" fill="none" stroke="{RED}" stroke-width="5"/>' + caps(X(.64), Y(.52), 'PILOT ERROR?', 34, RED) + '</g>', [[0, {'o': 1}], [t2 - .3, {'o': 1}], [t2 - .2, {'o': 0}, 'h']])
    o += G(f'<g transform="rotate(-10 {X(.64)} {Y(.56)})"><rect x="{X(.64) - 170}" y="{Y(.56) - 32}" width="340" height="64" rx="6" fill="#FBFAF6" stroke="{GREEN}" stroke-width="5"/>' + caps(X(.64), Y(.56), 'CAUSE UNKNOWN', 36, GREEN) + '</g>', slam(t2 - .2))
    fx('thud', sh, t2 - .1, .7)
    return S(sh, o, 'push', 1.04)
@b
def _f17(sh):
    o = fill_bg('#4A3324') + magazine64(X(.5), Y(.42)) + tbox(sh, X(.5), Y(.68), '1964', '1964', '#5E6B78', 52)
    o += popin(caps(X(.5), Y(.12), 'THE BERMUDA TRIANGLE', 46, '#FFFFFF', stroke=INK, sw=6), wt(sh, 'Bermuda'), (X(.5), Y(.12)))
    return S(sh, o, cam=punch(wt(sh, 'Bermuda'), 1.15, .6), o=(X(.5), Y(.42)))
@b
def _f18(sh):
    ln = line(sh)
    o = host_wall() + host(X(.5), H() * 1.2, 3.4, expr='talk', arms='point_r', talk=(ln['t0'], ln['t1'])) + compass(X(.8), Y(.44), 70, [[0, {'r': 0}], [span(sh)[2], {'r': 540}, 'l']])
    o += popin(sign(X(.5), Y(.18), 'FOLLOW FOR MORE', size=44, fill=RED, col='#FFFFFF'), wt(sh, 'Follow'), (X(.5), Y(.18)))
    return S(sh, o)


def build(sh, meta):
    k = meta.get('kind')
    if k == 'title': return t_card(sh, meta['note'], title=True)
    if k == 'card': return t_card(sh, wrap(ltext(sh), 16))
    return B[sh['id']](sh)
