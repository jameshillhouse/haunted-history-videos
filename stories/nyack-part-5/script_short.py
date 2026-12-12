import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "ghost": 13}, [
 ("q01", "vo", [N("The first judge didn't want to throw this case out.")], "Lehner at the bench, sad, holding the complaint.", {"mood": "mystery"}),
 ("q02", "vo", [N("He threw it out anyway.")], "DISMISSED stamp slams."),
 ("q03", "vo", [N("It started in Nyack, New York.")], "Victorian reveal, caption.", {"min": 2.2}),
 ("q04", "vo", [N("Jeffrey Stambovsky agreed to buy Helen Ackley's house for $650,000.")], "Jeff and Helen, contract, price box.", {"mood": "warm"}),
 ("q05", "vo", [N("Then he learned the whole town knew it as haunted. Helen had been telling people for years.")], "Grey crowd turns to the house, ghosts in windows."),
 ("q06", "vo", [N("So he sued to undo the deal.")], "Jeff marching with papers."),
 ("q07", "vo", [N("Here's the problem. New York had a rule for this.")], "Law book pops.", {"mood": "tense"}),
 ("q08", "vo", [N("Caveat emptor. Latin for buyer beware.")], "CAVEAT EMPTOR sign."),
 ("q09", "vo", [N("The seller doesn't have to tell you anything about the house.")], "Helen whistling."),
 ("q10", "vo", [N("Cracked foundation? You should have looked.")], "Crack zips across a wall."),
 ("q11", "vo", [N("A ghost?")], "Ghost slams in, waves.", {"min": 1.2}),
 ("q12", "voiced", [("ghost", "Also your problem.")], "Ghost close, smug."),
 ("q13", "vo", [N("In April 1990, the trial court dismissed his complaint.")], "Courtroom, DISMISSED, caption April 1990."),
 ("q14", "vo", [N("Justice Edward Lehner did it reluctantly. The law, he found, gave the buyer no remedy.")], "Lehner, sad, label types."),
 ("q15", "vo", [N("Helen, meanwhile, wanted him to finish buying the house.")], "Helen sliding the contract to Jeff."),
 ("q16", "card", [N("So he appealed.")], "Black card."),
 ("q17", "vo", [N("And in 1991, the appeals court ruled three to two that the house was haunted.")], "HAUNTED stamp, 1991 and 3 TO 2 boxes.", {"mood": "triumph"}),
 ("q18", "mascot", [N("Follow for the last chapter of the Nyack files.")], "Host CTA.", {"tail": 0.8}),
])
