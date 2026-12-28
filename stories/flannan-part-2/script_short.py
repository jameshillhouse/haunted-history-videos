"""Chapter Short: The Flannan Isles, part 2: The Empty Lighthouse (cut from the long video's Chapters 2-3). Sources fetched 2026-12-28 in sources.md.
Only facts re-checked this run: no 'noon', no cold fire, no Moore quote, no named coat. Nobody shown in the water."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "harvie": 11}, [
 ("h01", "vo", [N("Three lighthouse keepers vanished from a rock in the Atlantic. And left their lamps ready for the night.")], "Tower at dusk, 3 KEEPERS box, lamp sparkle.", {"mood": "mystery"}),
 ("h02", "vo", [N("It started on Boxing Day, 1900. Eilean Mor, off the west coast of Scotland.")], "Island, caption, DEC 26.", {"min": 2.4}),
 ("h03", "vo", [N("The relief ship Hesperus arrived, bringing keeper Joseph Moore.")], "Hesperus steaming to the rock, label."),
 ("h04", "vo", [N("There was no sign of life on the island.")], "Empty landing, NO SIGN OF LIFE."),
 ("h05", "vo", [N("Captain Harvie sounded the horn and fired a rocket.")], "Captain on deck, rocket, label."),
 ("h06", "vo", [N("Nothing.")], "Rocket fades, silent tower.", {"min": 1.4}),
 ("h07", "vo", [N("Moore went up alone. The gate and the main door were closed.")], "Gate and door, CLOSED ticks."),
 ("h08", "vo", [N("Inside, the lamps were trimmed and ready. The lens and machinery, cleaned.")], "Lamp room, sparkles."),
 ("h09", "vo", [N("The clock had stopped.")], "Wall clock, STOPPED."),
 ("h10", "vo", [N("The beds were unmade.")], "Bunk room, nobody."),
 ("h11", "vo", [N("Two sets of outdoor clothing were gone. One set of oilskins was still there.")], "Pegs: two empty, one coat, 2 GONE box."),
 ("h12", "card", [N("Someone had gone out without his coat.")], "Black card."),
 ("h13", "vo", [N("The crew searched the island. No trace of the men.")], "Sailors searching, NO TRACE."),
 ("h14", "voiced", [("harvie", "A dreadful accident has happened at Flannans.")], "Harvie close, voiced."),
 ("h15", "voiced", [("harvie", "The three Keepers, Ducat, Marshall and the occasional have disappeared from the island.", "The three Keepers, Ducat, Marshall and the occasional, have disappeared from the island.")], "Telegram types on."),
 ("h16", "vo", [N("Moore stayed on the rock with a buoymaster and two seamen, to keep the light burning.")], "Four men at the lit tower at night, 4 MEN box."),
 ("h17", "mascot", [N("Next time: what they found at the west landing. Follow for more haunted history.")], "Host CTA, PART 3 sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
