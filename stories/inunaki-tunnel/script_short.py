"""Short: The Inunaki Tunnel and the Inunaki Village legend (Legend). Sources fetched 2027-01-01 in sources.md.
The 1988 crime is left out on purpose. No film imagery. The village is framed as legend; the real Inunakidani history as fact."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "driver": 12}, [
 ("i01", "vo", [N("In Japan, a tunnel is sealed with concrete. The story goes, past it is a village where the constitution doesn't apply.")], "Sealed tunnel mouth at night, glowing sign beyond.", {"mood": "mystery"}),
 ("i02", "vo", [N("It started in Fukuoka, in 1949, when the old Inunaki Tunnel opened.")], "Mountain road, tunnel, caption Fukuoka, 1949."),
 ("i03", "vo", [N("The valley was called Inunaki Dani. Howling Dog Valley.")], "Valley at dusk, dog silhouette howling, label."),
 ("i04", "vo", [N("In 1975, a new tunnel opened nearby, and the old one was walled off.")], "Two tunnels, blocks stack up, 1975."),
 ("i05", "vo", [N("Then the legend moved in: a side road past the old tunnel, to a village that isn't on any map.")], "Map with a blank spot and a question mark.", {"mood": "tense"}),
 ("i06", "vo", [N("At its edge, a handwritten sign. The Japanese constitution is not in effect past here.")], "Handwritten wooden sign close-up."),
 ("i07", "voiced", [("driver", "Cool. Cool cool cool. I'll turn around.")], "Driver in car reading the sign, voiced (comic)."),
 ("i08", "vo", [N("The story goes, your car stalls, your phone dies, and the villagers don't like visitors.")], "Car stalled, phone NO SIGNAL, eyes in the trees."),
 ("i09", "vo", [N("The tale spread online in 1999, in a letter titled The Village in Japan That Isn't Part of Japan.")], "Old computer monitor, letter, 1999."),
 ("i10", "vo", [N("But there really was a village here. Inunakidani, founded in 1691.")], "Old village of thatched houses, 1691.", {"mood": "warm"}),
 ("i11", "vo", [N("In 1889 it merged into a neighbouring village. Later, a dam reservoir covered the site.")], "Merge arrow 1889, then water rises over the valley."),
 ("i12", "vo", [N("So the village is real. You just can't drive to it.")], "Reservoir surface, roof tips under water."),
 ("i13", "card", [N("It's underwater.")], "Black card."),
 ("i14", "mascot", [N("Leave the concrete alone. And follow for more haunted history.")], "Host CTA, FOLLOW sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
