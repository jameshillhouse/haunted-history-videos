"""Chapter Short: The Flannan Isles, part 5: The Real Records (cut from the long video's Epilogue). Sources fetched 2026-12-31 in sources.md.
Changed from the long video: the 2014 NLB log-book quote (Skeptoid did not load today) is replaced by the NRS research guide's own line;
the chapel and the coat are dropped (not re-confirmed today). Pensions are the Board of Trade's March 1901 letters (NRS guide)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16}, [
 ("p01", "vo", [N("Three lighthouse keepers vanished in 1900. The legends shout. The paperwork whispers.")], "Island at dusk, 3 KEEPERS, legends vs ledger.", {"mood": "mystery"}),
 ("p02", "vo", [N("It started on Eilean Mor. On December 26, 1900, the relief boat found nobody.")], "Island, steamer, caption, DEC 26 1900."),
 ("p03", "vo", [N("James Ducat, Thomas Marshall and Donald McArthur were gone.", "James Ducat, Thomas Marshall and Donald MacArthur were gone.")], "Three keepers fade out, name labels."),
 ("p04", "vo", [N("No bodies were ever found.")], "Empty landing, waves.", {"mood": "tense"}),
 ("p05", "vo", [N("So the register says, in red ink: Disappeared, on or about 15 December 1900.")], "Register page, red line."),
 ("p06", "vo", [N("The death records for Ducat and Marshall give one cause. Probably drowning.")], "Death register, PROBABLY DROWNING stamp."),
 ("p07", "vo", [N("Ducat left a wife and four children. McArthur, a wife and two. Marshall was unmarried.", "Ducat left a wife and four children. MacArthur, a wife and two. Marshall was unmarried.")], "Families on the shore.", {"mood": "warm"}),
 ("p08", "vo", [N("In March 1901, the Board of Trade approved pensions for the Ducats, and gratuities for both families.")], "Letter, MARCH 1901 stamp."),
 ("p09", "vo", [N("And that spooky logbook? The National Records of Scotland say this.")], "Archive desk, NRS sign."),
 ("p10", "vo", [N("We do not hold the log book for the Flannan Islands Lighthouse.")], "Typed quote on a document."),
 ("p11", "vo", [N("On September 28, 1971, the light went automatic. No keepers live on the rock now.")], "Lamp room machine, date card."),
 ("p12", "vo", [N("Locals once blamed the Phantom of the Seven Hunters.")], "Ghost faint over the rocks."),
 ("p13", "silent", [], "Flashback montage: gate, clock, slate, landing.", {"min": 3.0}),
 ("p14", "card", [N("The mystery ends in a ledger, not a legend.")], "Black card."),
 ("p15", "mascot", [N("That's the whole Flannan Isles story. Follow for more haunted history.")], "Host CTA, THE END sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
