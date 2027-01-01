"""Short: The Paris Catacombs (Documented). Sources fetched 2027-01-01 in sources.md. Cartoon bones only, no gore."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "neigh": 9}, [
 ("p01", "vo", [N("Paris fixed a cemetery problem by putting more than 6 million people under its own streets.")], "Street above, tunnel of skulls below, 6 MILLION.", {"mood": "mystery"}),
 ("p02", "vo", [N("It started in 1774, when the Rue de l'Enfer caved in. Road to Hell. 300 meters, swallowed.", "It started in 1774, when the roo duh lawn fair caved in. Road to Hell. 300 meters, swallowed.")], "Street collapsing, sign RUE DE L'ENFER, 300 M.", {"mood": "tense"}),
 ("p03", "vo", [N("Under it were old limestone quarries. In 1777, King Louis the Sixteenth ordered them shored up.")], "Cross-section quarries; inspector with lamp, 1777."),
 ("p04", "vo", [N("Meanwhile, the Holy Innocents cemetery had been used for nearly ten centuries.")], "Packed churchyard, 10 CENTURIES."),
 ("p05", "vo", [N("In spring 1780, neighbours got sick. Gas from the graves had burst through their cellar walls.")], "Cellar wall crack, green gas, neighbours."),
 ("p06", "voiced", [("neigh", "Does anyone else smell that?")], "Neighbour holding nose, voiced (comic)."),
 ("p07", "vo", [N("It was shut. From December 1785, the dead were dug up at night, by torchlight.")], "Night, torches, carts, 1785."),
 ("p08", "vo", [N("On April 7, 1786, the old quarries were blessed as the city's ossuary.")], "Tunnel entrance, priest blessing, date card."),
 ("p09", "vo", [N("More than 6 million people ended up here.")], "Stat card 6 MILLION over stacked bones."),
 ("p10", "vo", [N("From 1810, an inspector stacked them into neat walls of skulls and bones.")], "Inspector arranging cartoon skull wall, label."),
 ("p11", "vo", [N("But only 1.5 kilometers of the 300 kilometers of tunnels hold bones.")], "Map of tunnels: 1.5 KM vs 300 KM.", {"mood": "tense"}),
 ("p12", "vo", [N("A black line on the ceiling guides anyone who gets separated.")], "Tunnel ceiling, black line, lost tourist."),
 ("p13", "vo", [N("Going off route has been illegal since 1955. In 2004, police found a secret cinema down there.")], "Police torch finds a screen and chairs, 1955, 2004."),
 ("p14", "card", [N("The dead have had visitors since 1809.")], "Black card."),
 ("p15", "mascot", [N("Stay on the black line, and follow for more haunted history.")], "Host CTA, FOLLOW sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
