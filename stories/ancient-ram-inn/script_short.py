"""Short: The Ancient Ram Inn (legend). Sources fetched 2026-12-30 in sources.md. Ghost claims are the Humphries family's claims;
the 1145 date is the owners' claim; dendro date 1495-96 and 'no pagan cemetery in the records' from Triskele (James Wright)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "caroline": 3}, [
 ("r01", "vo", [N("Its owner said this house had about twenty ghosts. Even he knocked before entering one room.")], "Inn at night, ~20 GHOSTS, knock.", {"mood": "mystery"}),
 ("r02", "vo", [N("It started in Wotton-under-Edge, in Gloucestershire, England.")], "Town street, caption."),
 ("r03", "vo", [N("The Ancient Ram Inn. The story goes it was built in 1145.")], "Inn exterior, sign, 1145?"),
 ("r04", "vo", [N("By about 1820 it was a pub. It closed in the 1960s.")], "Pub, c.1820, CLOSED 1960s."),
 ("r05", "vo", [N("In 1968, John Humphries bought it from a brewery.", "In 1968, John Humphreys bought it from a brewery.")], "Humphries with keys, label, 1968."),
 ("r06", "vo", [N("The family called it the most haunted building in England.")], "Sign MOST HAUNTED, ghosts pop."),
 ("r07", "vo", [N("The story goes it was built over a pagan burial ground.")], "Inn over dark ground, legend.", {"mood": "tense"}),
 ("r08", "vo", [N("The worst, they said, was the Bishop's Room. He would not spend a night in there.")], "Bishop's Room door, Humphries knocking."),
 ("r09", "vo", [N("In 2016, at 87, he broke his leg and needed carers.")], "Humphries in chair, cast, 2016, 87."),
 ("r10", "vo", [N("They agreed to come, but only in pairs.")], "Two carers at the door, holding hands."),
 ("r11", "voiced", [("caroline", "People get a strong presence on their chest and can't get out of bed.")], "Caroline close, voiced, label."),
 ("r12", "vo", [N("Then a buildings archaeologist looked at the tree-ring dating.")], "Archaeologist with timber rings.", {"mood": "warm"}),
 ("r13", "vo", [N("Its timbers were cut in the winter of 1495.")], "1145 -> 1495 compare."),
 ("r14", "vo", [N("And no pagan cemetery shows up in the archaeological records.")], "Record book, NO CEMETERY."),
 ("r15", "vo", [N("So maybe twenty ghosts. Just in a house 350 years younger than its legend.")], "Inn, ghosts, 350 YEARS YOUNGER."),
 ("r16", "mascot", [N("Follow for more haunted history.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
