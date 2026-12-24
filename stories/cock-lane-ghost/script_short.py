"""Short: The Cock Lane ghost (Documented). Facts fetched 2026-12-24, see sources.md. Elizabeth is a child: shown only as a small
figure in bed, never blamed on screen beyond the hidden board; no punishment of her shown. The pillory is shown with a friendly crowd."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "asker": 13}, [
 ("q01", "vo", [N("In 1762, a London ghost accused a man of murder. Then its makers went on trial.")], "Dark room, knocking, KENT? then a courtroom gavel.", {"mood": "mystery"}),
 ("q02", "vo", [N("It started on a narrow street called Cock Lane.")], "Old London lane reveal, caption.", {"min": 2.4}),
 ("q03", "vo", [N("Richard Parsons, a parish clerk, borrowed 12 guineas from his lodger, William Kent. He fell behind, and Kent sued.")], "Parsons and Kent, coins, 12 GUINEAS, label."),
 ("q04", "vo", [N("Kent's partner, Fanny, had died of smallpox.")], "Portrait of Fanny, candle."),
 ("q05", "vo", [N("Then knocks and scratches started around his daughter Elizabeth, about 11 years old.")], "Bedroom at night, small figure in bed, KNOCK, ABOUT 11."),
 ("q06", "vo", [N("One knock meant yes. Two meant no.")], "1 = YES, 2 = NO."),
 ("q07", "voiced", [("asker", "Did you die naturally?")], "Questioner by the bed, voiced; two knocks."),
 ("q08", "voiced", [("asker", "By poison?")], "Questioner, one knock."),
 ("q09", "vo", [N("The ghost, people said, was Fanny, and Kent had poisoned her with arsenic.")], "Ghost Fanny, ARSENIC?, Kent shocked.", {"mood": "tense"}),
 ("q10", "vo", [N("Crowds jammed the lane, and Parsons charged admission. Horace Walpole came, with the Duke of York.")], "Crowd, ticket box, Walpole label."),
 ("q11", "vo", [N("A committee with Samuel Johnson went down to Fanny's coffin, where the ghost had promised to knock.")], "Vault, lantern, Johnson label."),
 ("q12", "card", [N("Johnson wrote: nothing more than silence ensued.")], "Black card."),
 ("q13", "vo", [N("Then Elizabeth's maids saw her hide a small piece of wood, about six inches by four.")], "Board under the blanket, 6 x 4 INCHES.", {"mood": "mystery"}),
 ("q14", "vo", [N("That July, Parsons, his wife and three others were convicted of conspiracy. The jury took 15 minutes.")], "Courtroom, GUILTY, 15 MINUTES."),
 ("q15", "vo", [N("Parsons got two years in prison, and three turns in the pillory.")], "Pillory, 2 YEARS."),
 ("q16", "vo", [N("But the crowd didn't pelt him. They collected money for him.")], "Friendly crowd with a hat of coins.", {"mood": "warm"}),
 ("q17", "mascot", [N("Knock once for more. Follow for more haunted history.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
