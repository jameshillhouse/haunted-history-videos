"""Short: The SS Ourang Medan (legend). Facts fetched 2026-12-26, see sources.md.
Angle: the ship may never have existed. Deaths non-graphic: no bodies shown, only reactions."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "radio": 12}, [
 ("o01", "vo", [N("The most famous ghost ship of the 1940s has one problem. Nobody can prove it ever existed.")], "Ship in fog, question mark, NO RECORD.", {"mood": "mystery"}),
 ("o02", "vo", [N("The story goes, it started in the Straits of Malacca, in the late 1940s.")], "Sea and coast reveal, caption.", {"min": 2.4}),
 ("o03", "vo", [N("Two ships picked up a distress call from a freighter called the Ourang Medan.")], "Two ships with radio waves, name plate."),
 ("o04", "voiced", [("radio", "All officers, including the captain, dead in chartroom and on the bridge.")], "Radio operator at the key (wording from the 1952 Coast Guard version)."),
 ("o05", "vo", [N("Then two last words. I die.")], "Telegraph tape: I DIE. Silence.", {"mood": "tense"}),
 ("o06", "vo", [N("A boarding party from a ship called the Silver Star found the whole crew dead. No wounds. Even the ship's dog.")], "Sailors on an empty deck, shocked faces; nobody lying shown."),
 ("o07", "vo", [N("Then smoke came from the cargo hold. The rescuers got off, and the ship exploded and sank.")], "Rowing boat away, ship bursts, BOOM."),
 ("o08", "vo", [N("The theories piled up. Smuggled nerve gas. Leaking chemicals. A boiler fire.")], "Three crates pop in with labels.", {"mood": "warm"}),
 ("o09", "vo", [N("But researchers checked Lloyd's Register and the Dutch shipping lists. No ship by that name.")], "Researcher with big register book, NOT FOUND stamp.", {"mood": "mystery"}),
 ("o10", "vo", [N("The Silver Star was a real ship. Its logs show no rescue at all.")], "Logbook open, blank page, NO RESCUE."),
 ("o11", "vo", [N("The oldest version anyone has found is a 1940 Italian newspaper story, by a writer named Silvio Scherli.")], "Writer at typewriter, label, 1940 paper."),
 ("o12", "vo", [N("And in that version, it happened somewhere else entirely, near the Solomon Islands.")], "Map: pin jumps from Malacca to the Pacific."),
 ("o13", "card", [N("A ghost ship with no papers. Maybe it was a ghost from the start.")], "Black card."),
 ("o14", "mascot", [N("Follow for more haunted history. Check the registers first.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
