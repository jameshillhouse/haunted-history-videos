"""Short: The Perron farmhouse (Legend), Harrisville / Burrillville, Rhode Island. Facts fetched 2026-12-25, see sources.md.
The film and its characters are never named or shown. Ed and Lorraine Warren, Roger and Carolyn Perron are generic cast with labels.
Roger's and Carolyn's voiced lines are their published quotes (Bustle via Providence Journal 2013; Visit Rhode Island)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "roger": 11, "carolyn": 3}, [
 ("p01", "vo", [N("This farmhouse inspired a hit horror movie. The woman blamed for it may have done nothing wrong.")], "Farmhouse at night, film reel, ? over a gravestone.", {"mood": "mystery"}),
 ("p02", "vo", [N("It started in Harrisville, Rhode Island, in a farmhouse built around 1736.", "It started in Harrisville, Rhode Island, in a farmhouse built around seventeen thirty six.")], "Farmhouse reveal, caption, 1736.", {"min": 2.4}),
 ("p03", "vo", [N("In the 1970s, Roger and Carolyn Perron lived here with five daughters, for about ten years.", "In the nineteen seventies, Roger and Carolyn Perron lived here with five daughters, for about ten years.")], "Family in front of the house, labels, 5 DAUGHTERS."),
 ("p04", "vo", [N("The family said a broom moved on its own, and dirt piled up on clean floors.")], "Kitchen, broom sliding, dirt piles."),
 ("p05", "vo", [N("They said beds lifted at night, with a smell like rotting flesh.")], "Bedroom at night, bed tilting, stink lines.", {"mood": "tense"}),
 ("p06", "vo", [N("Ghost hunters Ed and Lorraine Warren came, and held a seance.")], "Table, candles, Warrens labels."),
 ("p07", "vo", [N("Roger later said it lasted several hours.")], "Clock spinning, Roger arms crossed."),
 ("p08", "voiced", [("roger", "And then I threw them out.")], "Roger close-up, voiced."),
 ("p09", "vo", [N("The Warrens said the spirit was Bathsheba Sherman, a supposed witch.")], "Shadowy witch silhouette, BATHSHEBA? tag."),
 ("p10", "vo", [N("But records show she was an ordinary local woman, who died in 1885.", "But records show she was an ordinary local woman, who died in eighteen eighty five.")], "Plain woman in bonnet, 1885 box.", {"mood": "warm"}),
 ("p11", "vo", [N("Local historians found no evidence she was a witch. Since the movie, vandals have damaged her headstone.")], "Cemetery, cracked headstone."),
 ("p12", "vo", [N("In 2019, paranormal investigators bought it for just under $440,000.", "In twenty nineteen, paranormal investigators bought it for just under four hundred forty thousand dollars.")], "SOLD sign, $440,000 box.", {"mood": "mystery"}),
 ("p13", "vo", [N("They ran tours and overnight stays, and said they saw shadow figures.")], "Tour group with flashlights, shadow in a doorway."),
 ("p14", "vo", [N("In 2022, it sold again, for over $1.5 million.", "In twenty twenty two, it sold again, for over one point five million dollars.")], "Price box $1.5 MILLION."),
 ("p15", "voiced", [("carolyn", "We left the farm, but the farm never left us.")], "Carolyn close-up, house behind, voiced."),
 ("p16", "mascot", [N("Follow for more haunted history. Mind the broom.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
