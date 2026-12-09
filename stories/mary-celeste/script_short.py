import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "dev": 12}, [
 ("m01", "vo", [N("Ten people sailed out of New York on this ship.")], "Hook: ship at sea, night-ish blue.", {"mood": "mystery"}),
 ("m02", "vo", [N("The ship turned up. The people never did.")], "Empty deck, wheel turning by itself."),
 ("m03", "vo", [N("It started in New York, November 7, 1872.")], "Harbour, place caption.", {"min": 2.4}),
 ("m04", "vo", [N("The Mary Celeste sets off for Genoa, Italy.")], "Ship sails out, name sign."),
 ("m05", "vo", [N("In the hold, about 1,700 barrels of alcohol.", "In the hold, about seventeen hundred barrels of alcohol.")], "Barrels stack, number card 1,700."),
 ("m06", "vo", [N("On board: Captain Benjamin Briggs, his wife Sarah, their two-year-old daughter, and seven crew.")], "Spotlight on the Briggs family, label."),
 ("m07", "vo", [N("December 4. Near the Azores, a ship called the Dei Gratia spots her drifting.")], "Dei Gratia sailor with telescope, caption.", {"mood": "tense"}),
 ("m08", "bubble", [N("A few sailors row over and climb aboard.")], "Rowboat, bubble: Ahoy?"),
 ("m09", "card", [N("Nobody.")], "Black card."),
 ("m10", "vo", [N("The lifeboat is gone.")], "Empty spot on deck where boat sat."),
 ("m11", "vo", [N("But the crew's things are still there, and six months of food and water.")], "Cabin: belongings, 6 MONTHS stat."),
 ("m12", "vo", [N("The last log entry is November 25.")], "Log slate close-up NOV 25."),
 ("m13", "vo", [N("In Gibraltar, the attorney general was convinced it was foul play.")], "Official at desk, label, GIBRALTAR."),
 ("m14", "vo", [N("No one ever proved it.")], "Question marks."),
 ("m15", "vo", [N("In 1884, a writer named Arthur Conan Doyle wrote a story about it, and got the name wrong.")], "Doyle at desk, MARIE CELESTE struck through.", {"mood": "warm"}),
 ("m16", "vo", [N("Maybe alcohol fumes scared them into the lifeboat. Maybe it was a clogged pump and rough seas.")], "Fumes from barrels, pump."),
 ("m17", "vo", [N("The ship sailed on for years. The ten people were never seen again.")], "Ship sailing at dusk, empty boat on horizon.", {"mood": "mystery"}),
 ("m18", "mascot", [N("Follow for more haunted history.")], "Host CTA.", {"tail": 0.8}),
])
