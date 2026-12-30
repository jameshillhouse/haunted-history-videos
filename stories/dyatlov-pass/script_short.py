"""Short: The Dyatlov Pass incident (documented). Sources fetched 2026-12-30 in sources.md. Non-graphic: no injuries, no bodies shown."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "puzrin": 12, "gaume": 13}, [
 ("d01", "vo", [N("Nine hikers cut their way out of their own tent at night, in minus 30. For decades, nobody knew why.")], "Tent at night, slit, -30 C.", {"mood": "mystery"}),
 ("d02", "vo", [N("It started in the northern Ural Mountains, in 1959.")], "Snowy mountains, caption."),
 ("d03", "vo", [N("A ski group from the Ural Polytechnic Institute, led by Igor Dyatlov, 23.")], "Spot Dyatlov, label, 23."),
 ("d04", "vo", [N("One member, Yuri Yudin, turned back. He never saw his classmates again.")], "Yudin skiing away, label."),
 ("d05", "vo", [N("On February 1, the other nine camped on a mountain locally known as Dead Mountain.")], "Tent on the slope, FEB 1, sign."),
 ("d06", "vo", [N("That night, the tent was cut open from the inside.")], "Tent close, slit from inside.", {"mood": "tense"}),
 ("d07", "vo", [N("They fled toward the trees, a mile or so downhill. Some in just their socks.")], "Footprints downhill, socks, 1 MILE."),
 ("d08", "vo", [N("Searchers found the tent on February 26. None of the nine survived.")], "Search party at tent, FEB 26."),
 ("d09", "vo", [N("The Soviet verdict? A compelling natural force.")], "Document stamp."),
 ("d10", "vo", [N("Theories followed. A yeti. Military tests. Aliens.")], "Three panels."),
 ("d11", "vo", [N("In 2020, Russian prosecutors said it was an avalanche.")], "Prosecutor, AVALANCHE, 2020."),
 ("d12", "vo", [N("In 2021, scientists Johan Gaume and Alexander Puzrin showed how.")], "Two scientists, labels, 2021."),
 ("d13", "vo", [N("The group had cut into the slope to pitch the tent. Hours later, a slab of snow broke loose.")], "Cross-section: cut, slab slides."),
 ("d14", "voiced", [("puzrin", "If they hadn't made a cut in the slope, nothing would have happened.")], "Puzrin close, voiced.", {"mood": "warm"}),
 ("d15", "voiced", [("gaume", "We do not claim to have solved the Dyatlov Pass mystery,")], "Gaume close, voiced."),
 ("d16", "mascot", [N("The pass is now named after Dyatlov. Follow for more haunted history.")], "Host CTA, DYATLOV PASS sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
