"""Short: The ghosts of Flight 401 (Legend, with a documented crash). Sources fetched 2027-01-01 in sources.md.
No crash shown: night swamp and a sky only. Generic plane, no airline logo or livery. Ghost claims framed as claims."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "repo": 11, "rep": 13}, [
 ("f01", "vo", [N("After a 1972 crash, airline crews said two of the dead kept showing up for work.")], "Plane cabin, two pale figures in uniform.", {"mood": "mystery"}),
 ("f02", "vo", [N("It started on December 29, 1972, on Flight 401 from New York to Miami.")], "Night sky, plane, route line, caption."),
 ("f03", "vo", [N("Near Miami, a landing gear light went wrong, and the crew focused on it.")], "Cockpit, three crew staring at a small light."),
 ("f04", "vo", [N("The autopilot was knocked off, and nobody noticed the plane going down.")], "Altimeter needle dropping, AUTOPILOT OFF.", {"mood": "tense"}),
 ("f05", "vo", [N("It came down in the Everglades before midnight. 101 of the 176 aboard died.")], "Dark swamp under the moon, numbers card."),
 ("f06", "vo", [N("Among them, Captain Bob Loft and flight engineer Don Repo.")], "Two crew on spotlight, name labels."),
 ("f07", "vo", [N("Then the stories began: parts saved from the wreck supposedly went into other planes. Like a galley oven.")], "Crate of parts, oven installed in a galley."),
 ("f08", "vo", [N("A flight attendant said she saw Repo's face in the oven window, saying:")], "Galley, attendant shocked, pale face in oven glass."),
 ("f09", "voiced", [("repo", "Watch out for fire on this airplane.")], "Ghost face close, voiced (claimed line from Fuller's book)."),
 ("f10", "vo", [N("Another tale: a captain saw Loft, watched him vanish, and cancelled the flight.")], "Captain and two attendants, pale figure fades, CANCELLED."),
 ("f11", "vo", [N("A 1976 book, The Ghost of Flight 401, made the sightings famous.")], "Book cover, generic, 1976."),
 ("f12", "vo", [N("The airline's boss called the stories garbage.")], "CEO at desk, bubble GARBAGE.", {"mood": "warm"}),
 ("f13", "voiced", [("rep", "We spent weeks trying to locate anyone who claimed to have seen a ghost and couldn't find one person.")], "Airline official, voiced (real quote via Serling)."),
 ("f14", "vo", [N("The real legacy? The crash changed how cockpit crews work together.")], "Crew checklist, teamwork, check marks."),
 ("f15", "card", [N("It all started with one small light.")], "Black card."),
 ("f16", "mascot", [N("Keep your eyes on the instruments. And follow for more haunted history.")], "Host CTA, FOLLOW sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
