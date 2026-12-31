"""Short: The SS Watertown faces (Legend, with documented deaths). Sources fetched 2026-12-31 in sources.md.
The photo is described and redrawn as our own cartoon, never reproduced. The deaths are stated plainly, not shown."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "sailor": 13}, [
 ("w01", "vo", [N("Two sailors were buried at sea. The story goes, their faces followed the ship. And a camera caught them.")], "Ship at sea, two faint faces in the wake, camera.", {"mood": "mystery"}),
 ("w02", "vo", [N("It started on the oil tanker SS Watertown, run by the Cities Service Company, in late 1924.")], "Tanker at sea, caption, company sign."),
 ("w03", "vo", [N("Two crewmen, James Courtney and Michael Meehan, were overcome by gas fumes in one of the ship's tanks.", "Two crewmen, James Courtney and Michael Meehan, were overcome by gas fumes in one of the ship's tanks.")], "Two sailors, labels, tank hatch with fumes."),
 ("w04", "vo", [N("Neither man survived. They were buried at sea.")], "Ship at dusk, flag at half-mast.", {"mood": "tense"}),
 ("w05", "vo", [N("Then, the story goes, the crew saw two faces in the waves. Following the ship. Day after day.")], "Wake with two foam faces."),
 ("w06", "voiced", [("sailor", "Nope. I am not looking at that.")], "Sailor at the rail, turns away (comic)."),
 ("w07", "vo", [N("The legend says Captain Keith Tracy took six photographs.")], "Captain with box camera, label, 6 PHOTOS."),
 ("w08", "vo", [N("Five showed only water. The sixth showed two faces.")], "Six prints pop, last has faces."),
 ("w09", "vo", [N("But the photo first appeared about ten years later, in the oil company's own magazine.")], "Company magazine, 10 YEARS LATER.", {"mood": "warm"}),
 ("w10", "vo", [N("Researcher Blake Smith dug in, with help from Joe Nickell.")], "Two researchers, labels, magnifier."),
 ("w11", "vo", [N("By his measurements, those faces would be about seven feet tall.")], "Ship side with a 7 FT face ruler."),
 ("w12", "vo", [N("The ship's deck logs? Destroyed.")], "Empty archive box, DESTROYED."),
 ("w13", "vo", [N("His verdict: the photo was almost certainly retouched.", "His verdict: the photo was almost certainly re touched.")], "Photo with brush, RETOUCHED stamp."),
 ("w14", "card", [N("The sailors were real. The faces, probably paint.")], "Black card."),
 ("w15", "mascot", [N("Two men really died out there. Remember them, not the photo. Follow for more haunted history.")], "Host CTA, FOLLOW sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
