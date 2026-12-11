import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "ramey": 9}, [
 ("r01", "vo", [N("This prison was built to look like a castle.")], "Castle prison at dusk, pull.", {"mood": "mystery"}),
 ("r02", "vo", [N("Now people spend the night inside, hunting ghosts.")], "Ghost hunters with flashlights at the gate."),
 ("r03", "vo", [N("It started in Mansfield, Ohio, in 1886.")], "Construction site, caption.", {"min": 2.4}),
 ("r04", "vo", [N("Architect Levi Scofield designed it to help inmates turn their lives around.")], "Architect with blueprint, label."),
 ("r05", "vo", [N("In 1896, the first 150 inmates arrived, all first-time offenders.")], "Line of inmates, 1896 / 150.", {"mood": "warm"}),
 ("r06", "vo", [N("Inside: the world's largest free-standing steel cell block.")], "Cell block tiers, 6 TIERS."),
 ("r07", "vo", [N("It was meant for 1,900 men.")], "1,900 box."),
 ("r08", "voiced", [("ramey", "At our worst, we were closer to 3,500, which is a crazy number.")], "Ramey quote, 3,500 box.", {"mood": "tense"}),
 ("r09", "vo", [N("In 1990, a federal court order shut it down.")], "Gavel, CLOSED stamp, 1990."),
 ("r10", "vo", [N("Then Hollywood filmed The Shawshank Redemption here.")], "Film crew, clapboard.", {"mood": "warm"}),
 ("r12", "vo", [N("The best known is about Helen, the warden's wife.")], "Helen spotlight, label.", {"mood": "mystery"}),
 ("r13", "vo", [N("In 1950, a gun fell from a closet shelf and went off. She died days later.")], "Closet shelf, calendar 1950, gentle."),
 ("r14", "bubble", [N("Staff say they still smell roses near her old rooms.")], "Hallway, rose scent swirl, bubble: roses?"),
 ("r15", "vo", [N("Her husband Arthur died in his office in 1959. Some say his pipe smoke lingers.")], "Office, pipe smoke curl, 1959."),
 ("r16", "card", [N("Built to change the men inside.")], "Black card."),
 ("r17", "vo", [N("The legend says some of them never left.")], "Callback: castle at night, ghost in a window."),
 ("r18", "mascot", [N("Follow for more haunted history.")], "Host CTA.", {"tail": 0.8}),
])
