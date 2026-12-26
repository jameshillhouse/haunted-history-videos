"""Short: Hampton Court's Haunted Gallery and Catherine Howard (legend). Facts fetched 2026-12-26, see sources.md.
The run down the gallery is framed as legend (HRP: 'legend has it'; Historic Mysteries: unverified). Execution not shown."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "wood": 9}, [
 ("h01", "vo", [N("A queen ran screaming down this corridor in 1541. The trouble is, nobody wrote it down.")], "Dark gallery, running ghost, 1541 box, blank page.", {"mood": "mystery"}),
 ("h02", "vo", [N("It started at Hampton Court Palace, in November 1541.")], "Palace reveal, caption.", {"min": 2.4}),
 ("h03", "vo", [N("Catherine Howard was King Henry the Eighth's fifth wife.")], "Henry and Catherine two-shot, labels, 5TH WIFE.", {"mood": "warm"}),
 ("h04", "vo", [N("She was accused of affairs, and confined to her rooms.")], "Catherine in a room, guards at the door, CONFINED.", {"mood": "tense"}),
 ("h05", "vo", [N("The story goes, she broke free, and ran down the gallery to the chapel, where Henry was at prayer.")], "Catherine running down a long gallery, chapel door at the end."),
 ("h06", "vo", [N("The guards caught her just before the door.")], "Guards grab her arms by the chapel door; basically: bubble."),
 ("h07", "vo", [N("In February 1542, she was executed at the Tower of London.")], "Tower at dusk, FEB 13, 1542 box. Nothing shown."),
 ("h08", "vo", [N("Since then, visitors say they hear a scream in that corridor. It cuts off after a few seconds.")], "Tourists in the gallery, AAAH text cut off.", {"mood": "mystery"}),
 ("h09", "vo", [N("They call it the Haunted Gallery.")], "Sign HAUNTED GALLERY, pale figure behind."),
 ("h10", "vo", [N("In 1999, two women on separate tours fainted in exactly the same spot.")], "Two tourists keel over, X on the floor, 1999, 2 FAINTED."),
 ("h11", "vo", [N("In 2003, a security camera filmed a figure in a long robe, closing a fire door.")], "CCTV monitor, robed figure closes a door, 2003."),
 ("h12", "voiced", [("wood", "We're baffled too.")], "Palace spokeswoman close-up (her real words, AP 2003)."),
 ("h13", "vo", [N("But one researcher read the Tudor letters about her arrest. Not one describes a run down a gallery.")], "Researcher with letters and magnifier, NO RUN stamp."),
 ("h14", "card", [N("The run may be a legend. The scream keeps getting reported.")], "Black card."),
 ("h15", "mascot", [N("Follow for more haunted history. And please, walk in the gallery.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
