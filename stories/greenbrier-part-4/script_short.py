"""Chapter Short: Greenbrier Ghost, part 4 (cut from Chapter 4 'The Schoolhouse' of the long video). Sources fetched 2026-12-16 in sources.md."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16}, [
 ("h01", "vo", [N("A mother's ghost story got a grave opened. What three doctors found put her son-in-law in jail.")], "Grave on a grey hill, three doctor silhouettes, JAIL sign.", {"mood": "tense"}),
 ("h02", "vo", [N("It started in Greenbrier County, West Virginia. Early 1897.")], "Snowy farmhouse reveal, caption.", {"min": 2.4}),
 ("c4_01", "vo", [N("Over her husband's objections, Zona Shue's body was brought back up.")], "Hilltop cemetery, men with shovels."),
 ("h04", "vo", [N("He kept telling people they could never prove he did it.")], "Shue smug, bubble basically: They can't prove a thing."),
 ("c4_02", "vo", [N("The examination was done in a one-room schoolhouse.")], "Schoolhouse, label."),
 ("c4_03", "vo", [N("Three doctors. Knapp, Rupert, and McClung.")], "Three doctors with plaques."),
 ("h07", "vo", [N("Their finding: her neck was dislocated, and her windpipe crushed.")], "Document close-up, red underline. Nothing shown.", {"min": 2.4}),
 ("h08", "vo", [N("So much for the everlasting faint.")], "Notebook EVERLASTING FAINT struck out."),
 ("c4_07", "vo", [N("About four weeks later, Shue was arrested and charged with murder.")], "Deputy walks Shue, 4 WEEKS box."),
 ("c4_08", "vo", [N("Then his past started coming out.")], "Old papers slide in.", {"mood": "mystery"}),
 ("c4_09", "vo", [N("Zona wasn't his first wife. She was his third.")], "Three frames 1, 2, 3."),
 ("c4_10", "vo", [N("His first marriage ended in divorce. She accused him of great cruelty.")], "Frame 1 DIVORCED stamp."),
 ("c4_11", "vo", [N("His second wife died less than a year after the wedding. Nothing was ever proved.")], "Frame 2 question mark."),
 ("c4_12", "vo", [N("He admitted he had served a term in the pen.")], "Prison, SERVED A TERM sign."),
 ("c4_13", "vo", [N("And in jail, he reportedly talked about marrying seven women.")], "Shue in cell, 7 WOMEN? box."),
 ("h14", "card", [N("Zona was number three.")], "Black card."),
 ("h15", "mascot", [N("Next, the ghost story goes to court. Follow for part 5.")], "Host CTA, FOLLOW FOR PART 5.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.05; _j.dump(_d, open('script_short.json','w'), indent=1)
