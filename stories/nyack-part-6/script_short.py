import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "rubin": 17, "smith": 12}, [
 ("p01", "vo", [N("In 1991, a New York appeals court wrote that a house was haunted.")], "Night house, LEGALLY HAUNTED sign slams.", {"mood": "mystery"}),
 ("p02", "vo", [N("As a matter of law.")], "HAUNTED stamp on the deed.", {"min": 1.4}),
 ("p03", "vo", [N("It started in Nyack, New York.")], "Victorian reveal, caption.", {"min": 2.2}),
 ("p04", "vo", [N("Helen Ackley had told Reader's Digest and the local paper that her house had ghosts.")], "Helen with magazine and newspaper.", {"mood": "warm"}),
 ("p05", "vo", [N("Then she agreed to sell it to Jeffrey Stambovsky for $650,000.")], "Jeff and Helen, $650,000 box."),
 ("p06", "vo", [N("He was from New York City. He had never heard the local ghost stories.")], "Jeff with city map, NYACK ???."),
 ("p07", "vo", [N("When he found out, he sued to get out of the deal. The first judge said no.")], "DISMISSED stamp.", {"mood": "tense"}),
 ("p08", "vo", [N("So he appealed. Justice Rubin wrote for the majority.")], "Rubin spotlight, label."),
 ("p09", "vo", [N("Helen had reported the ghosts in print. So she couldn't deny them now.")], "Boxes: MAGAZINE, NEWSPAPER -> CAN'T TAKE IT BACK."),
 ("p10", "voiced", [("rubin", "As a matter of law, the house is haunted.")], "Rubin close-up."),
 ("p11", "vo", [N("The contract also promised the house would be handed over vacant.")], "VACANT highlighted."),
 ("p12", "vo", [N("And the old buyer beware rule? He called it")], "CAVEAT EMPTOR sign."),
 ("p13", "voiced", [("rubin", "a hobgoblin which should be exorcised.")], "Rubin close-up, smug."),
 ("p14", "vo", [N("Justice Smith dissented.")], "Smith spotlight, label."),
 ("p15", "voiced", [("smith", "It should be for a reason more substantive than a poltergeist.")], "Smith close-up."),
 ("p16", "vo", [N("The vote was three to two. Jeffrey could try to undo the sale.")], "3 TO 2 stat card.", {"mood": "triumph"}),
 ("p17", "mascot", [N("And that closes the Nyack files. Follow for the next haunted case.")], "Host CTA.", {"tail": 0.8}),
])
