"""Short: Waverly Hills Sanatorium (legend). Sources fetched 2026-12-16 in sources.md."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16}, [
 ("w01", "vo", [N("Legend says 60,000 people died in this hospital. Historians say that number is a ghost story too.")], "Big brick sanatorium at night, 60,000 box.", {"mood": "mystery"}),
 ("w02", "vo", [N("It started in Louisville, Kentucky, 1910.")], "Hilltop reveal, caption.", {"min": 2.4}),
 ("w03", "vo", [N("Waverly Hills opened to fight tuberculosis, a deadly lung disease.")], "Small wooden pavilion, nurse, label."),
 ("w04", "vo", [N("The name came from an old schoolhouse. Its teacher loved Walter Scott's Waverley novels.")], "Schoolhouse, teacher with book WAVERLEY."),
 ("w05", "vo", [N("In 1926, a giant new building opened, with long open porches.")], "Big building pull-out, 1926."),
 ("w06", "vo", [N("The treatment was fresh air, sunlight, good food and rest.")], "Patients in beds on a porch, sun."),
 ("w07", "vo", [N("Not everyone made it. So a tunnel ran down the hill.")], "Cutaway hill with tunnel.", {"mood": "tense"}),
 ("w08", "vo", [N("It carried supplies up, and the dead down, out of sight, so patients wouldn't lose hope.")], "Tunnel interior, covered gurney silhouette, crates."),
 ("w09", "vo", [N("People still call it the body chute.")], "Tunnel mouth, sign BODY CHUTE."),
 ("w10", "vo", [N("New drugs made places like this obsolete, and by the early 1960s it closed.")], "Pill bottle, CLOSED sign."),
 ("w11", "vo", [N("In 2001, Tina and Charlie Mattingly bought it. Now people pay to spend the night.")], "Owners with labels, flashlights tour.", {"mood": "mystery"}),
 ("w12", "vo", [N("Ghost hunters talk about shadow figures, and something they call the Creeper, crawling up the walls.")], "Dark hall, shadow shapes, CREEPER on wall."),
 ("w13", "vo", [N("But that 60,000? Historians put it closer to 8,000.")], "60,000 struck, 8,000 box.", {"mood": "warm"}),
 ("w14", "card", [N("Still 8,000 people.")], "Black card."),
 ("w15", "mascot", [N("Would you stay the night? Follow for more haunted history.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.05; _j.dump(_d, open('script_short.json','w'), indent=1)
