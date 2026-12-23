"""Short: The Queen Mary. Legend framed as legend; Curacoa and Door 13 deaths stated gently, nothing shown. Sources fetched 2026-12-23 in sources.md."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "guest": 9}, [
 ("q01", "vo", [N("This ship set a passenger record. Yet its most famous guests may never have been aboard.")], "Liner at night, ghostly figures on deck.", {"mood": "mystery"}),
 ("q02", "vo", [N("It started in Southampton, England. May 27, 1936. Her first voyage.")], "Dock, liner, caption.", {"min": 2.4}),
 ("q03", "vo", [N("In World War Two she was painted gray to carry troops. The Grey Ghost.")], "Gray liner, GREY GHOST sign."),
 ("q04", "vo", [N("In 1943, she carried 16,683 people on one voyage.")], "Number card over packed deck."),
 ("q05", "vo", [N("After 1,001 crossings, she sailed to Long Beach in 1967. Price: $3.45 million.")], "Liner at palm dock, price box."),
 ("q06", "vo", [N("In the 1970s, she became a hotel. Then guests started talking.")], "Hotel sign, guests whispering."),
 ("q07", "vo", [N("They say women in 1930s swimsuits drift by the old, drained pool.")], "Empty pool, pale swimmers."),
 ("q08", "voiced", [("guest", "Why are there wet footprints? There's no water!")], "Guest close, footprints. Invented comic line."),
 ("q09", "vo", [N("The story goes a girl the tours call Jackie plays there. Cunard's records show no drowning.")], "Small pale shape, RECORDS: NO DROWNING."),
 ("q10", "vo", [N("In 1966, a young crewman died in an accident at watertight Door 13.")], "Door 13, 1966, dim engine room."),
 ("q11", "vo", [N("Guests say a man in blue overalls appears there.")], "Faint man in overalls."),
 ("q12", "vo", [N("The twist? The ghost stories mostly took off after Cunard sold the ship.")], "SOLD stamp, then ghost tour signs.", {"mood": "tense"}),
 ("q13", "vo", [N("Now more than half the tours on board are haunted.")], "Tour signs, MORE THAN HALF box."),
 ("q14", "card", [N("The Grey Ghost earned its name twice.")], "Black card."),
 ("q15", "mascot", [N("Follow for more haunted history. Bring a towel.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
