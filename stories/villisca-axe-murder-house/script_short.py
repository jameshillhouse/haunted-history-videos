import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "guest": 12}, [
 ("v01", "vo", [N("For more than a century, no one has solved what happened in this house.")], "Small white house at night, push.", {"mood": "mystery"}),
 ("v02", "vo", [N("And you can book a night inside it.")], "Calendar / booking, sleeping bag."),
 ("v03", "vo", [N("It started in Villisca, Iowa, on June 9, 1912.")], "Small town street, caption.", {"min": 2.4}),
 ("v04", "vo", [N("The Moore family spent the evening at their church's Children's Day program.")], "Church with CHILDREN'S DAY sign.", {"mood": "warm"}),
 ("v05", "vo", [N("Two young family friends, Lena and Ina Stillinger, came home with them to stay the night.")], "House at dusk, lamps in windows."),
 ("v06", "vo", [N("By morning, eight people in the house had been killed.")], "Lamps go out one by one, 8 box.", {"mood": "tense"}),
 ("v07", "vo", [N("Investigators chased suspects for years.")], "Detective with magnifier, suspect boards."),
 ("v08", "vo", [N("In 1917, a man named Kelly confessed, then took it back at trial.")], "Courtroom, confession torn."),
 ("v09", "vo", [N("One jury couldn't agree. A second found him not guilty.")], "Two jury boxes, HUNG / NOT GUILTY."),
 ("v10", "card", [N("No one was ever convicted.")], "Black card."),
 ("v11", "vo", [N("In 1994, Darwin and Martha Linn bought the house and restored it to how it looked in 1912.")], "Couple with paint and tools, 1994.", {"mood": "mystery"}),
 ("v12", "vo", [N("No running water. No electric outlets.")], "Interior, crossed-out tap and outlet."),
 ("v13", "vo", [N("Today, visitors tour it by day, and some stay the night in sleeping bags.")], "Guests with sleeping bags on the floor."),
 ("v14", "voiced", [("guest", "So. Who's taking first watch?")], "Nervous guest, flashlight."),
 ("v15", "vo", [N("Many come looking for ghosts.")], "Ghost hunters with gadgets."),
 ("v16", "vo", [N("The house looks like 1912 again. The answer still hasn't been found.")], "Callback: house at night, question mark."),
 ("v17", "mascot", [N("Follow for more true haunted history.")], "Host CTA.", {"tail": 0.8}),
])
