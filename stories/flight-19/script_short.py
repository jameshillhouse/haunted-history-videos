"""Short: Flight 19 and the Bermuda Triangle (Documented). Sources fetched 2026-12-29 in sources.md.
Radio lines are verbatim fragments from the NHHC transcript. No crash shown: planes fly into the dark, the ship sees a glow far off."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "taylor": 12, "student": 13}, [
 ("f01", "vo", [N("Five Navy bombers vanished off Florida. Then the plane sent to find them vanished too.")], "Five planes into cloud, 5 + 1.", {"mood": "mystery"}),
 ("f02", "vo", [N("It started on December 5, 1945, at Naval Air Station Fort Lauderdale.")], "Airfield, caption.", {"min": 2.4}),
 ("f03", "vo", [N("Five Avenger torpedo bombers. 14 men. A routine training flight.")], "Five planes on the line, 5 PLANES / 14 MEN."),
 ("f04", "vo", [N("The leader was Lieutenant Charles Taylor.")], "Spotlight Taylor, label."),
 ("f05", "vo", [N("After bombing practice, the radio crackled.")], "Planes over the sea, radio waves."),
 ("f06", "voiced", [("taylor", "Both my compasses are out.")], "Cockpit close, compass spinning."),
 ("f07", "voiced", [("taylor", "I am sure I'm in the Keys.")], "Taylor close, map thought bubble with Keys."),
 ("f08", "vo", [N("He thought they were south of Florida. He turned them again and again.")], "Map, zigzag course line."),
 ("f09", "voiced", [("student", "If we could just fly west, we could get home.")], "Student pilot close, voiced."),
 ("f10", "vo", [N("The sun went down. The fuel ran low.")], "Sunset to dusk, fuel gauge falling."),
 ("f11", "voiced", [("taylor", "When the first plane drops below ten gallons, we all go down together.")], "Taylor close at night, 10 GALLONS."),
 ("f12", "card", [N("Then, nothing.")], "Black card."),
 ("f13", "vo", [N("That evening a Mariner flying boat went out to search, with 13 men aboard.")], "Flying boat takes off, 13 MEN.", {"mood": "tense"}),
 ("f14", "vo", [N("It vanished from radar. A passing ship saw flames on the sea.")], "Radar blip gone; ship crew sees a glow far off."),
 ("f15", "vo", [N("27 men were lost. No wreckage or bodies were ever found.")], "Empty sea, 27 MEN / NO WRECKAGE."),
 ("f16", "vo", [N("The Navy blamed Taylor. His mother fought it, and the cause became unknown.")], "Report stamp swap: CAUSES UNKNOWN."),
 ("f17", "vo", [N("In 1964, a magazine writer gave the sea a name. The Bermuda Triangle.")], "Magazine with a triangle on the map, 1964."),
 ("f18", "mascot", [N("Follow for more haunted history. And check your compass.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
