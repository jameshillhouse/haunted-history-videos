"""Short: Hotel del Coronado and Kate Morgan (Legend). Facts fetched 2026-12-24, see sources.md.
Her death is stated once, gently: no method, no body shown. Ghost reports framed as what guests say."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "guest": 10}, [
 ("k01", "vo", [N("In 1892, a woman checked into this hotel alone. Some say she never left.")], "Hotel del at dusk, woman with a suitcase, 1892.", {"mood": "mystery"}),
 ("k02", "vo", [N("It started at the Hotel del Coronado, near San Diego, on Thanksgiving.")], "Beach resort reveal, caption.", {"min": 2.4}),
 ("k03", "vo", [N("She signed in as Lottie A. Bernard, of Detroit, and took Room 302.", "She signed in as Lottie A. Bernard, of Detroit, and took Room three oh two.")], "Front desk, register, ROOM 302."),
 ("k04", "vo", [N("The story goes, she was waiting for a man who never came.")], "Lobby, she waits by the window, clock."),
 ("k05", "vo", [N("Five days later, she was found dead on an outside staircase down to the beach.")], "Empty staircase at dawn, 5 DAYS. Nothing shown.", {"mood": "tense"}),
 ("k06", "vo", [N("Nobody knew who she was. So she became the Beautiful Stranger.")], "Newspaper: THE BEAUTIFUL STRANGER."),
 ("k07", "vo", [N("She was finally identified as Kate Morgan, a married woman born in Iowa.")], "Spotlight, Kate Morgan label, IOWA."),
 ("k08", "vo", [N("The official verdict: she took her own life. But in the 1980s, a lawyer named Alan May argued it may have been murder.")], "Document VERDICT vs lawyer, 1980s.", {"mood": "mystery"}),
 ("k09", "vo", [N("Her old room is now Room 3327.", "Her old room is now Room thirty-three twenty-seven.")], "302 struck out, 3327 on a door."),
 ("k10", "vo", [N("Guests say the lights flicker, the TV turns itself on, and cold breezes come from nowhere.")], "Dark hotel room, lights flicker, TV on, breeze."),
 ("k11", "vo", [N("Some say her initials keep showing up on the ceiling.")], "Ceiling, faint KM."),
 ("k12", "vo", [N("And on the beach, people report a woman in black.")], "Night beach, faint woman in black."),
 ("k13", "vo", [N("In 2021, a writer spent a night in 3327. Nothing happened.", "In twenty twenty-one, a writer spent a night in thirty-three twenty-seven. Nothing happened.")], "Writer in bed, bored, 2021.", {"mood": "warm"}),
 ("k14", "vo", [N("Then, as he was leaving, the ceiling fan started spinning on its own.")], "Fan spinning, writer at the door, shocked."),
 ("k15", "card", [N("She checked in for a few days. She's been booked ever since.")], "Black card."),
 ("k16", "mascot", [N("Follow for more haunted history.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
