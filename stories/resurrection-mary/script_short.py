"""Short: Resurrection Mary (Legend). Sources fetched 2026-12-29 in sources.md. Every sighting is framed as a story or a claim.
No crash or death shown; the candidates are named only as 'a girl in 1927' and 'a young woman in 1934'."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16}, [
 ("r01", "vo", [N("A girl in a white dress gets a ride home from a dance. Then she vanishes at a cemetery gate.")], "Car at night, girl in back seat, gate.", {"mood": "mystery"}),
 ("r02", "vo", [N("It started in the 1930s, on Archer Avenue, just southwest of Chicago.")], "Road at night, caption.", {"min": 2.4}),
 ("r03", "vo", [N("The story goes like this. A blonde in a white party dress and dancing shoes.")], "Spotlight on Mary (ghostly), label."),
 ("r04", "vo", [N("She dances all night at a ballroom on Archer.")], "Ballroom, dancers, sign."),
 ("r05", "vo", [N("Then she asks a young man for a ride.")], "Car door, bubble."),
 ("r06", "vo", [N("In 1939, a man named Jerry Palus said he drove her. He said her hands were as cold as ice.")], "Palus driving, label, ICE COLD."),
 ("r07", "vo", [N("Near Resurrection Cemetery, she asks to get out.")], "Car stops at the gates."),
 ("r08", "card", [N("And she's gone.")], "Black card."),
 ("r09", "vo", [N("Drivers have told versions of this for decades.")], "Panels of drivers, shocked."),
 ("r10", "vo", [N("In August 1976, two bars of the cemetery gate were found bent apart.")], "Gate close, bent bars, AUG 1976."),
 ("r11", "vo", [N("Locals said Mary did it. The cemetery said a truck hit the fence.")], "Bubble MARY? vs truck."),
 ("r12", "vo", [N("So who was she? A girl killed in 1927? A young woman in 1934?")], "Two question cards."),
 ("r13", "vo", [N("No one has ever proved it.")], "Stamp UNPROVEN."),
 ("r14", "vo", [N("Folklorists call it the vanishing hitchhiker, a story centuries old.")], "Book of folklore, label."),
 ("r15", "vo", [N("Still, a bar across the road sets out a Bloody Mary for her.")], "Bar counter, glass waiting."),
 ("r16", "mascot", [N("If you see a girl in white on Archer Avenue, maybe keep driving. Follow for more haunted history.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]
for s in _d['shots']:
    for l in s.get('vo', []): l.pop('say', None) if l.get('say') is None else None
_j.dump(_d, open('script_short.json','w'), indent=1)
