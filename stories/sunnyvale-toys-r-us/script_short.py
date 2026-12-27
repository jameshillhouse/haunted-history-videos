"""Short: The Haunted Toys R Us of Sunnyvale (9:16). Sources fetched 2026-12-27 in sources.md. Legend framing.
No brand logo or mascot: the shop sign only says TOYS. The ghost's death is never shown (empty orchard only)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "lewis": 9}, [
 ("h01", "vo", [N("Workers at a California toy store swore a ghost was on staff. Then someone checked the records.")], "Toy store aisle, ghost behind a shelf, a census book.", {"mood": "mystery"}),
 ("h02", "vo", [N("It started in Sunnyvale, California. 1970.")], "Store exterior with TOYS sign, caption.", {"min": 2.4}),
 ("h03", "vo", [N("A toy store opened at 130 El Camino Real, on old Murphy ranch land.", "A toy store opened at one thirty El Camino Real, on old Murphy ranch land.")], "Ranch fades to store, 130 box."),
 ("h04", "vo", [N("Staff said dolls flew off shelves and balls bounced down empty aisles.")], "Aisle, dolls flying, balls bouncing."),
 ("h05", "vo", [N("Some heard their names whispered in empty rooms.")], "Stockroom, worker turning, whisper lines."),
 ("h06", "voiced", [("lewis", "I have employees who will not go into the women's bathroom alone.")], "Store director close-up, label."),
 ("h07", "vo", [N("In 1978, psychic Sylvia Browne held a seance there.")], "Seance circle in the aisle at night, label, 1978."),
 ("h08", "vo", [N("She said the ghost was Johnny Johnson, an 1880s ranch hand and preacher.")], "Ghost of a farmhand in a preacher's hat, label, 1880s."),
 ("h09", "bubble", [N("The story goes, he loved Elizabeth. She chose someone else.")], "Ghost and a sweetheart, bubble basically: She picked the lawyer."),
 ("h10", "vo", [N("He died after an accident, chopping trees alone.")], "Empty orchard at dusk, nothing shown.", {"min": 2.6}),
 ("h11", "vo", [N("Browne called him stubborn, ornery and argumentative.")], "Quote card with the three words, ghost arms crossed."),
 ("h12", "vo", [N("An infrared photo showed a shadowy figure. Film from the same moment showed nothing.")], "Two photos side by side: figure / empty."),
 ("h13", "vo", [N("And the census? No record of a Johnny Johnson.")], "Census ledger, NO RECORD stamp."),
 ("h14", "voiced", [("lewis", "It's very good publicity for us.")], "Store director, grin."),
 ("h15", "vo", [N("The store closed in 2018. It sells outdoor gear now, and the reports have almost stopped.")], "Store with a new OUTDOOR sign, 2018 box."),
 ("h16", "card", [N("Maybe Johnny finally clocked out.")], "Black card."),
 ("h17", "mascot", [N("Follow for more haunted history.")], "Host CTA, FOLLOW sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
