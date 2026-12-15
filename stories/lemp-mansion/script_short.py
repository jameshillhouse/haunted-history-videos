"""Short: The Lemp Mansion (legend, St. Louis). Deaths stated once, gently, with no method or depiction. Sources in sources.md."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "worker": 12}, [
 ("l01", "vo", [N("This family brewed one of America's biggest beers. Now people book dinner in their house, hoping to meet them.")], "Mansion at night, lit dining window, guests.", {"mood": "mystery"}),
 ("l02", "vo", [N("It started in St. Louis, in the 1840s.", "It started in Saint Louis, in the eighteen forties.")], "Riverfront town reveal, caption.", {"min": 2.4, "mood": "warm"}),
 ("l03", "vo", [N("A German grocer named Adam Lemp started making beer.")], "Adam at a grocery counter, barrel, label."),
 ("l04", "vo", [N("His son William kept it cold in caves under the city.")], "Cave with barrels, William with lantern, label."),
 ("l05", "voiced", [("worker", "Boss, the cave is full again.")], "Worker squeezed between barrels."),
 ("l06", "vo", [N("It became the biggest brewery in St. Louis. Its best-known beer? Falstaff.", "It became the biggest brewery in Saint Louis. Its best-known beer? Falstaff.")], "Brick brewery, BIGGEST IN ST. LOUIS, FALSTAFF sign."),
 ("l07", "vo", [N("In 1876, William moved his family into this mansion.")], "Mansion pull-out, 1876 box."),
 ("l08", "card", [N("Then the luck ran out.")], "Black card.", {"mood": "tense"}),
 ("l09", "vo", [N("In 1901, his son Frederick died of heart failure.")], "Portrait with black ribbon, 1901."),
 ("l10", "vo", [N("Over the next decades, three members of the family took their own lives in this house.")], "Three portraits on a wall, candles dim. Nothing shown."),
 ("l11", "vo", [N("Prohibition finished the brewery. In 1922 it sold at auction for $588,000. To a shoe company.")], "Auction, SOLD $588,000, shoe sign."),
 ("l12", "vo", [N("The mansion became a boarding house. Then, in 1975, a restaurant and inn.")], "Mansion with OPEN sign, 1975.", {"mood": "mystery"}),
 ("l13", "vo", [N("Staff and guests say the piano plays with nobody near it.")], "Piano, keys moving, notes, waiter staring."),
 ("l14", "vo", [N("Some smell lavender, for Lillian Lemp. The Lavender Lady, as the story goes.")], "Portrait of a lady in lavender, scent swirl."),
 ("l15", "vo", [N("And the room that was once Billy Lemp's office? It's the dining room now.")], "Dining room, diners, plaque OFFICE -> DINING ROOM."),
 ("l16", "mascot", [N("Would you stay for dessert? Follow for more haunted history.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.05; _j.dump(_d, open('script_short.json','w'), indent=1)
