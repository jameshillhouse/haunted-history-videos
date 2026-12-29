"""Chapter Short: The Flannan Isles, part 3: The West Landing (cut from the long video's Chapter 4). Sources fetched 2026-12-29 in sources.md.
Wikipedia was not reachable this run, so Muirhead's verdict is quoted from his 8 Jan 1901 report as given by Scotia (BK), not W1's wording.
Dropped (not re-confirmed today): 'recruited all three', the five-shilling fine, the run-to-warn theory. Nobody shown in the water."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "muirhead": 17}, [
 ("p01", "vo", [N("Three lighthouse keepers vanished. The best clue was 110 feet above the sea.")], "Island, 3 KEEPERS, 110 FT.", {"mood": "mystery"}),
 ("p02", "vo", [N("It started on December 29, 1900, when Superintendent Robert Muirhead reached Eilean Mor.")], "Muirhead at the landing, DEC 29, label.", {"mood": "tense"}),
 ("p03", "vo", [N("The keepers' log stopped at December 13.")], "Logbook, LAST ENTRY DEC 13."),
 ("p04", "vo", [N("A slate ran on to 9 a.m. on the 15th.")], "Slate, 9 A.M., DEC 15."),
 ("p07", "vo", [N("At the west landing, the crane platform sits 70 feet above the sea.")], "70 FT measure."),
 ("p08", "vo", [N("Its iron railings were twisted.")], "Twisted railings punch."),
 ("p09", "vo", [N("A stone of over a ton had been knocked loose.")], "Stone on the path, OVER A TON."),
 ("p10", "vo", [N("A rope box in a crevice 110 feet up was gone.")], "110 FT, GONE."),
 ("p11", "vo", [N("At that height, the sea had torn off a life buoy.")], "Buoy hook, torn ropes."),
 ("p12", "vo", [N("Ducat and Marshall had gone out in sea boots and waterproofs.")], "Two keepers walk down, SAT DEC 15."),
 ("p13", "vo", [N("McArthur went out in his shirt sleeves.", "MacArthur went out in his shirt sleeves.")], "McArthur in shirt sleeves at the door."),
 ("p14", "voiced", [("muirhead", "An unexpectedly large roller had come up on the island,")], "Muirhead close, voiced."),
 ("p15", "voiced", [("muirhead", "and a large body of water going up higher than where they were and coming down upon them had swept them away with resistless force.")], "Wave over the empty landing; nobody shown."),
 ("p16", "vo", [N("No trace of them was ever found.")], "Calm sea, island."),
 ("p18", "mascot", [N("Next: how a poem and a fake logbook made the legend. Follow for more haunted history.")], "Host CTA, PART 4 sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
