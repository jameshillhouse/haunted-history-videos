"""Short: Eastern State Penitentiary (legend). Sources fetched 2026-12-16 in sources.md."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16}, [
 ("e01", "vo", [N("This prison was built on total silence. Now people say it's never quiet.")], "Night castle wall, SHHH, ghost glow in a window.", {"mood": "mystery"}),
 ("e02", "vo", [N("It started in Philadelphia, 1829.")], "Prison gate reveal, caption.", {"min": 2.4}),
 ("e03", "vo", [N("Seven cellblocks spread out from one hub, like a wagon wheel.")], "Top-down wagon wheel plan, 7 CELLBLOCKS."),
 ("e04", "vo", [N("Each man lived alone. One cell, one skylight, one Bible.")], "Cell with skylight beam, inmate with Bible, 1 1 1."),
 ("e05", "vo", [N("Outside his cell, he wore a hood, so he'd never see another prisoner.")], "Hooded inmate walked by a guard."),
 ("e06", "vo", [N("It cost nearly $780,000, one of the priciest buildings in America.")], "Stat card $780,000.", {"mood": "warm"}),
 ("e07", "vo", [N("In 1842, Charles Dickens visited. He called its solitude worse than any torture of the body.")], "Dickens generic with label, notebook.", {"mood": "tense"}),
 ("e08", "vo", [N("Al Capone did eight months here, in a cell with rugs, paintings and a radio.")], "Capone generic in fancy cell, 8 MONTHS."),
 ("e09", "vo", [N("Then the prison closed, and sat empty for years.")], "Crumbling cellblock, ivy."),
 ("e10", "vo", [N("In the early 1990s, a locksmith in Cellblock 4 said a force gripped him, and faces appeared on the walls.")], "Locksmith frozen at cell door, faint faces.", {"mood": "mystery"}),
 ("e11", "vo", [N("Visitors tell of shadows darting along Cellblock 6, and laughter in Cellblock 12.")], "Hall with shadows, CELLBLOCK 6 / 12 signs."),
 ("e12", "vo", [N("Some even say Capone begged a ghost to leave him alone.")], "Capone in cell, bubble basically:."),
 ("e13", "vo", [N("The twist? The museum doesn't claim it's haunted. Most of the staff are skeptics.")], "Guide shrugging, tour group.", {"mood": "warm"}),
 ("e14", "card", [N("It was built for silence.")], "Black card."),
 ("e15", "mascot", [N("Listen closely on your next visit. Follow for more haunted history.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.05; _j.dump(_d, open('script_short.json','w'), indent=1)
