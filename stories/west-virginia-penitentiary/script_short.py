import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16}, [
 ("m01", "vo", [N("People pay up to $1,099 to spend a night inside this prison. On purpose.")], "Gothic prison at night, $1,099 box, flashlights.", {"mood": "mystery"}),
 ("m02", "vo", [N("It started in Moundsville, West Virginia, in 1866.")], "Prison reveal, caption.", {"min": 2.4}),
 ("m03", "vo", [N("Prisoners built it themselves, out of hand-cut sandstone.")], "Inmates carrying stone blocks."),
 ("m04", "vo", [N("It opened in 1876, a Gothic castle modeled on the prison in Joliet, Illinois, at half the size.")], "Castle prison, 1876 box, JOLIET x 1/2."),
 ("m05", "vo", [N("The cells were tiny. Five feet by seven.")], "Inmate in a cell with arms touching both walls, 5 x 7 FT.", {"mood": "tense"}),
 ("m07", "vo", [N("94 men were executed here between 1899 and 1959.")], "Empty yard at dusk, 94 box, years."),
 ("m08", "vo", [N("In 1986, the state Supreme Court ruled those cells cruel and unusual. The prison closed in 1995.")], "Judge, gavel, CLOSED 1995 stamp."),
 ("m09", "vo", [N("One inmate here was Trout Shue, convicted in the Greenbrier Ghost case. He died inside these walls.")], "Shue in a cell, label, ghost-Zona faint at window.", {"mood": "mystery"}),
 ("m10", "vo", [N("Former guards and tour guides tell of cold spots, voices, and a shadow man who wanders the halls.")], "Long cell hall, shadow figure slides past."),
 ("m11", "vo", [N("Across the street is the Grave Creek Mound, the largest prehistoric burial mound in eastern North America.")], "Grassy mound opposite the prison, label."),
 ("m12", "vo", [N("Now the lights go out for flashlight tours and ghost hunts.")], "Visitors with flashlights in the dark hall."),
 ("m13", "vo", [N("A simple group tour starts at $15. A private ghost hunt? Up to $1,099.")], "Two price tags, $15 and $1,099."),
 ("m14", "mascot", [N("Follow for more haunted history. Lights out.")], "Host CTA with flashlight.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.05; _j.dump(_d, open('script_short.json','w'), indent=1)
