"""Short: The Fox sisters (Documented), Hydesville NY 1848 to New York 1888. Facts fetched 2026-12-25, see sources.md.
Maggie's lines are real: "do as I do" (Psi Encyclopedia) and "We were very mischievous children" (1888 confession, Psi Encyclopedia).
The girls are shown as small cartoon kids having fun; Leah's ticket bubble is marked basically:."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "maggie": 9, "maggie_old": 3}, [
 ("f01", "vo", [N("Two sisters started a way to talk to the dead. Forty years later, one of them showed how she faked it.")], "Spirit table, raps, 40 YEARS, toe.", {"mood": "mystery"}),
 ("f02", "vo", [N("It started in Hydesville, New York, in March 1848.", "It started in Hydesville, New York, in March eighteen forty eight.")], "Small farmhouse at night, caption.", {"min": 2.4}),
 ("f03", "vo", [N("Maggie Fox was 14. Her sister Kate was about 11.", "Maggie Fox was fourteen. Her sister Kate was about eleven.")], "Two girls, labels, 14 and 11."),
 ("f04", "vo", [N("At night the house filled with raps. Kate snapped her fingers, and the raps snapped back.")], "Bedroom, RAP RAP, snap."),
 ("f05", "voiced", [("maggie", "Do as I do.")], "Maggie in bed, voiced."),
 ("f06", "vo", [N("Soon there was a code. Raps for yes and no, and for letters.")], "1 RAP = YES, alphabet."),
 ("f07", "vo", [N("The spirit said it was a peddler, murdered and buried in the cellar. No such missing man was ever identified.")], "Ghost peddler with pack, cellar, NO RECORD stamp.", {"mood": "tense"}),
 ("f08", "vo", [N("Their older sister Leah saw a business.")], "Leah with ticket roll, bubble basically: tickets."),
 ("f09", "vo", [N("In November 1849, nearly 400 people paid to hear them in Rochester.", "In November eighteen forty nine, nearly four hundred people paid to hear them in Rochester.")], "Hall, crowd, 400 box."),
 ("f10", "vo", [N("Committees searched the girls, and found no trick.")], "Committee men, magnifying glass, NO TRICK FOUND."),
 ("f11", "vo", [N("Spiritualism took off. By the 1880s, one estimate counted 8 million believers.", "Spiritualism took off. By the eighteen eighties, one estimate counted eight million believers.")], "Seance circles everywhere, 8 MILLION.", {"mood": "warm"}),
 ("f12", "vo", [N("Then, in October 1888, Maggie walked onstage in New York, in front of 2,000 people.", "Then, in October eighteen eighty eight, Maggie walked onstage in New York, in front of two thousand people.")], "Theatre stage, adult Maggie, 2,000.", {"mood": "tense"}),
 ("f13", "vo", [N("A newspaper had offered her $1,500 for the story.", "A newspaper had offered her fifteen hundred dollars for the story.")], "Newspaper, $1,500."),
 ("f14", "vo", [N("She put her foot on a stool, and cracked her toe joints. Rap. Rap.")], "Foot on stool close-up, RAP."),
 ("f15", "voiced", [("maggie_old", "We were very mischievous children.")], "Adult Maggie close, voiced."),
 ("f16", "vo", [N("A year later, she took it all back. Both sisters died poor.")], "Newspaper RETRACTED, two gravestones.", {"mood": "mystery"}),
 ("f17", "mascot", [N("Rap twice for more. Follow for more haunted history.")], "Host CTA, RAP RAP.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
