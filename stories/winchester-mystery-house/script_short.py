import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "tour": 9, "carp": 11}, [
 ("w01", "vo", [N("One woman kept building the same house for 36 years.")], "Hook: house growing, 36 YEARS.", {"mood": "mystery"}),
 ("w02", "vo", [N("Legend says the ghosts made her do it.")], "Pale ghosts around the house."),
 ("w03", "vo", [N("It started in San Jose, California, in 1886.")], "Orchard farmhouse reveal, caption.", {"min": 2.4}),
 ("w04", "vo", [N("Sarah Winchester buys an eight-room farmhouse.")], "Sarah spotlight, 8 ROOMS, label.", {"mood": "warm"}),
 ("w05", "vo", [N("She had lost her baby daughter. Then her husband, of the Winchester rifle family.")], "Sarah sad, portraits on wall."),
 ("w06", "vo", [N("She inherited about $20 million.")], "Stat card $20 MILLION."),
 ("w07", "vo", [N("So she started building. And she didn't stop.")], "Carpenters, house adding wings."),
 ("w08", "vo", [N("Stairs that end at the ceiling.")], "Staircase into ceiling."),
 ("w09", "voiced", [("tour", "Where does this staircase go?"), ("carp", "Up. Then nowhere.")], "Tourist and carpenter skit."),
 ("w10", "vo", [N("Doors that open onto walls. Windows inside the house.")], "Door onto bricks, interior window."),
 ("w11", "bubble", [N("The story goes, a medium told her the ghosts of people killed by Winchester rifles would haunt her, unless she kept building.")], "Medium with crystal ball, bubble: basically: never stop building.", {"mood": "tense"}),
 ("w12", "vo", [N("Historians call that part a legend.")], "Historian shrugs, LEGEND stamp."),
 ("w13", "vo", [N("What's real is the house. 160 rooms. 10,000 windows. 2,000 doors.")], "Numbers pop one by one.", {"mood": "warm"}),
 ("w14", "vo", [N("She built until she died on September 5, 1922.")], "Calendar date, hammer set down."),
 ("w15", "card", [N("Then the hammering stopped.")], "Black card."),
 ("w16", "vo", [N("The next year, it opened to tourists as the Winchester Mystery House.")], "Tour group at gate, sign.", {"mood": "mystery"}),
 ("w17", "vo", [N("And the stairs still go nowhere.")], "Callback: staircase to ceiling, ghost sitting on top step."),
 ("w18", "mascot", [N("Follow for more haunted history.")], "Host CTA.", {"tail": 0.8}),
])
