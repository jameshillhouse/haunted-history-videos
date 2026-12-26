"""Short: The Edinburgh (South Bridge) Vaults (legend + documented). Facts fetched 2026-12-26, see sources.md.
Bodysnatcher link and ghost names framed as rumour/legend (Wikipedia: no proof). Wiseman study from Historic Mysteries' citation."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "crier": 13}, [
 ("v01", "vo", [N("Under a busy Edinburgh street are about 120 hidden rooms. For over a century, almost nobody knew.")], "Street above, cutaway of dark rooms below, 120 ROOMS.", {"mood": "mystery"}),
 ("v02", "vo", [N("It started in Edinburgh, 1788, when the South Bridge opened.")], "Bridge reveal, caption.", {"min": 2.4}),
 ("v03", "vo", [N("Nineteen stone arches held up the road. Inside them, builders made rooms.")], "Arches cutaway, 19 ARCHES.", {"mood": "warm"}),
 ("v04", "vo", [N("Taverns, cobblers and storerooms moved in.")], "Cobbler and tavern keeper in a vault."),
 ("v05", "vo", [N("One problem. The bridge was never waterproofed.")], "Drip from the ceiling onto the cobbler, NOT WATERPROOFED."),
 ("v06", "vo", [N("The vaults leaked. By 1795, businesses were leaving.")], "Puddles, traders carrying boxes out, 1795.", {"mood": "tense"}),
 ("v07", "vo", [N("The city's poorest moved in instead. Whole families in one room.")], "Crowded family by a fish-oil lamp."),
 ("v08", "vo", [N("Then came gambling dens, and an illegal whisky still, reported in 1815.")], "Dice table, copper still, 1815 newspaper."),
 ("v09", "voiced", [("crier", "A private distillery, of considerable extent, under the arch of the South Bridge!")], "Newspaper crier (real 1815 Courant wording)."),
 ("v11", "vo", [N("Sometime in the 1800s, the rooms were filled with rubble and sealed.")], "Rubble pours in, bricks seal the door.", {"mood": "mystery"}),
 ("v12", "vo", [N("In the 1980s, former rugby player Norrie Rowan found a way in, and dug the rubble out by hand.")], "Rowan with a torch and shovel, label."),
 ("v13", "vo", [N("Today it's a ghost tour stop, with tales of a boy who grabs hands, and a spirit called Mr Boots.")], "Tour group with candles, small ghost boy, boots."),
 ("v14", "vo", [N("In a 2003 study, visitors felt more strange things in the rooms with a haunted name, without being told which.")], "Scientist with clipboard, volunteers, more ticks in HAUNTED room.", {"mood": "warm"}),
 ("v15", "card", [N("Built to hold up a road. Now, people pay to be scared there.")], "Black card."),
 ("v16", "mascot", [N("Follow for more haunted history. Bring a torch.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
