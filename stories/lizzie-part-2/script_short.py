"""Chapter Short: Lizzie Borden, part 2: The Dress (cut from the long video's Chapter 3). Sources fetched 2026-12-21 in sources.md.
Violence is never shown or described: no bodies, no injuries, no weapon in use."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16}, [
 ("h01", "vo", [N("Days after the Borden murders, a neighbor watched Lizzie burn a dress. She still walked free.")], "Kitchen stove glowing, dress going in, NOT GUILTY stamp.", {"mood": "mystery"}),
 ("h02", "vo", [N("It started in Fall River, Massachusetts. August 1892.")], "The green house on Second Street, caption.", {"min": 2.4}),
 ("h03", "vo", [N("Her father and stepmother had been killed at home. Police asked where she'd been.")], "Officers in the parlour with notebooks, Lizzie."),
 ("h04", "bubble", [N("First: the barn, looking for fishing sinkers. Then: the barn, eating pears.")], "Barn, Lizzie, bubble basically: Sinkers. No, pears."),
 ("h05", "vo", [N("In the basement, police found a hatchet with a broken handle.")], "Cellar, lantern, hatchet head on a shelf, BROKEN HANDLE box."),
 ("h06", "vo", [N("Prosecutors suggested it was broken to hide bloodstains. It was never proven.")], "Hatchet head, question mark, NOT PROVEN."),
 ("h07", "vo", [N("The day before, a druggist said, she'd tried to buy prussic acid. A poison. For moths, she said.")], "Drugstore counter, clerk shaking head, poison bottle, bubble basically: For the moths."),
 ("h08", "vo", [N("A week later, on August 11, she was arrested.")], "Officer walking Lizzie out, AUGUST 11 calendar."),
 ("h09", "vo", [N("Then her neighbor, Alice Russell, told the grand jury a new story.")], "Alice spotlight, label."),
 ("h10", "vo", [N("The Sunday after the murders, Lizzie burned a dress in the kitchen stove.")], "Kitchen, stove fire, dress, SUNDAY box."),
 ("h11", "bubble", [N("A light blue dress. Ruined with paint, Lizzie said.")], "Lizzie holding the dress, bubble basically: Paint. Old paint."),
 ("h12", "vo", [N("In December 1892, she was indicted.")], "INDICTED stamp on a document, DEC 1892."),
 ("h13", "vo", [N("At trial, her sister Emma backed her up. Just an old, paint-covered dress.")], "Courtroom, Emma on the stand, label."),
 ("h14", "vo", [N("The weapon was never found. June 20, 1893. Not guilty.")], "NOT GUILTY slam, Lizzie in black."),
 ("h15", "card", [N("The dress went up in smoke. So did the case.")], "Black card."),
 ("h16", "mascot", [N("The full story is on the channel. Follow for more haunted history.")], "Host CTA, FOLLOW sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
