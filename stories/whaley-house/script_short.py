"""Short: The Whaley House. Legend; no hanging shown, Violet Whaley's death left out. Sources fetched 2026-12-22 in sources.md."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16}, [
 ("w01", "vo", [N("A man built his dream house on the spot where another man was hanged. Then he heard footsteps.")], "Whaley house at night, footsteps upstairs.", {"mood": "mystery"}),
 ("w02", "vo", [N("It started in Old Town San Diego. 1852.")], "Old Town street, caption.", {"min": 2.4}),
 ("w03", "vo", [N("A drifter called Yankee Jim Robinson was convicted of stealing a boat. He was hanged right here.")], "Jim with a rowboat, GRAND LARCENY, empty field with X."),
 ("w04", "vo", [N("Three years later, Thomas Whaley bought the land. Some say he'd watched the hanging.")], "Whaley spotlight, label, deed 1855."),
 ("w05", "vo", [N("He built a two story brick house on it.")], "House building, bricks."),
 ("w06", "bubble", [N("Soon the family heard heavy footsteps upstairs. Whaley blamed Yankee Jim.")], "Family looking up, bubble basically: That's Jim."),
 ("w07", "vo", [N("The house was also a store, a theater, and from 1869 to 1871, the county courthouse.")], "Three panels: STORE, THEATER, COURTHOUSE 1869-1871."),
 ("w08", "vo", [N("By 1956, it was set to be torn down for a gas station.")], "Bulldozer, gas pump sign."),
 ("w09", "vo", [N("People fought back. The county bought it, and in 1960 it opened as a museum.")], "Crowd with signs, MUSEUM 1960."),
 ("w10", "vo", [N("In 1964, TV host Regis Philbin said he saw a ghostly woman there.")], "Host-type man, label, pale lady."),
 ("w11", "vo", [N("Today, people call it America's most haunted house. Some say it's even officially certified.")], "Certificate with a seal."),
 ("w12", "vo", [N("One travel guide calls that part an urban legend.")], "URBAN LEGEND stamp on the certificate."),
 ("w13", "card", [N("No certificate. Still the footsteps.")], "Black card."),
 ("w14", "mascot", [N("Follow for more haunted history. Mind the stairs.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
