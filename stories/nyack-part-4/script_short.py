import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "ghost": 13}, [
 ("p01", "vo", [N("Most people keep a haunted house quiet.")], "Neighbour drawing curtains on a creepy house.", {"mood": "mystery"}),
 ("p02", "vo", [N("Helen Ackley told the whole country about hers.")], "Helen with megaphone in front of the Victorian."),
 ("p03", "vo", [N("It started in Nyack, New York.")], "Victorian on the Hudson reveal, caption.", {"min": 2.2}),
 ("p04", "vo", [N("Helen believed her old Victorian came with ghosts.")], "Helen spotlight, label, ghosts behind.", {"mood": "warm"}),
 ("p05", "vo", [N("In 1977, she wrote about them for Reader's Digest.")], "Helen at typewriter, magazine MAY 1977 pops."),
 ("p06", "vo", [N("In 1982, she wrote about them again, in the local paper.")], "Local paper on porch, 1982 box."),
 ("p07", "voiced", [("ghost", "Finally. Some good press.")], "Ghost reading the paper, pleased."),
 ("p08", "vo", [N("In 1989, the house joined a five-home walking tour of Nyack.")], "Tour group at the gate, 1989 / 5 HOMES."),
 ("p09", "vo", [N("A newspaper called it a riverfront Victorian, with ghost.")], "Newspaper close-up, marker swipe."),
 ("p10", "vo", [N("With ghost. In brackets. Like a parking space.")], "Listing card: 5 BR, river view, (with ghost)."),
 ("p11", "vo", [N("In Nyack, people knew about this house.")], "Grey crowd all turning to look at the house.", {"mood": "tense"}),
 ("p12", "vo", [N("The buyer from New York City did not.")], "Jeff spotlight, label."),
 ("p13", "vo", [N("He agreed to pay $650,000 and put down $32,500.")], "Contract, two price boxes."),
 ("p14", "card", [N("Then he heard the stories.")], "Black card."),
 ("p15", "vo", [N("In 1991, a New York appeals court ruled that, as a matter of law, the house is haunted.")], "Judges, HAUNTED stamp.", {"mood": "triumph"}),
 ("p16", "vo", [N("Because Helen had already told everyone.")], "Callback: Helen and the magazine, ghost waves."),
 ("p17", "mascot", [N("Follow for more from the Nyack files.")], "Host CTA.", {"tail": 0.8}),
])
