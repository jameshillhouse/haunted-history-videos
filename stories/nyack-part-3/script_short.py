import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "helen": 3}, [
 ("n01", "vo", [N("This ghost woke a girl up for school every morning.")], "Hook: Cynthia asleep, bed shaking.", {"mood": "mystery"}),
 ("n02", "vo", [N("Then it took spring break off.")], "Calendar, spring break circled."),
 ("n03", "vo", [N("It started in Nyack, New York, in the 1960s.")], "House reveal, place caption.", {"min": 2.4}),
 ("n04", "vo", [N("Helen Ackley's family moves into an old Victorian on the Hudson.")], "Helen and George, name label."),
 ("n05", "bubble", [N("The neighbor kids had a warning for them.")], "Kid close-up, bubble: basically: it's haunted."),
 ("n06", "vo", [N("Helen said there were footsteps upstairs when nobody was up there.")], "Ceiling footsteps."),
 ("n08", "vo", [N("On school mornings, the story goes, something shook her daughter Cynthia's bed.")], "Cynthia bed shaking, label.", {"mood": "tense"}),
 ("n09", "vo", [N("Like an alarm clock, except dead.")], "Alarm clock with sheet ghost."),
 ("n10", "bubble", [N("Over spring break, Cynthia told the empty room she wanted to sleep in.")], "Cynthia on bed, bubble: basically: no school, let me sleep!"),
 ("n11", "vo", [N("The next morning, her bed did not shake.")], "Morning, bed still."),
 ("n12", "card", [N("Polite ghost.")], "Black card."),
 ("n13", "vo", [N("Helen said the house had 3 ghosts, all from the Revolutionary War era.")], "Three ghosts pop in, 3 GHOSTS.", {"mood": "warm"}),
 ("n14", "vo", [N("One watched her paint the ceiling, rocking in a chair that wasn't there.")], "Helen on ladder, ghost rocking in midair."),
 ("n15", "vo", [N("They left gifts, she said. Silver sugar tongs. Baby rings.")], "Tongs and rings pop."),
 ("n16", "voiced", [("helen", "I feel comforted by their presence. I feel protected.")], "Helen close-up, real quote."),
 ("n17", "vo", [N("In 1977 she told the whole story to Reader's Digest.")], "Magazine MAY 1977."),
 ("n18", "vo", [N("Years later, that story came back to haunt her in court.")], "Courtroom, gavel.", {"mood": "mystery"}),
 ("n19", "mascot", [N("Follow for more haunted history. The court case is on the channel.")], "Host CTA.", {"tail": 0.8}),
])
