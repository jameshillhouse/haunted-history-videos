import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "hist": 12}, [
 ("f01", "vo", [N("They call it the most haunted house in Ohio.")], "Hook: stone castle at night, lightning.", {"mood": "mystery"}),
 ("f02", "vo", [N("Its scariest story came from a psychic.")], "Medium with crystal ball."),
 ("f03", "vo", [N("It started in Cleveland, Ohio, in 1881.")], "Street reveal, caption.", {"min": 2.4}),
 ("f04", "vo", [N("Hannes Tiedemann, a German grocer turned banker, builds a stone mansion.")], "Tiedemann spotlight, label.", {"mood": "warm"}),
 ("f05", "vo", [N("Four stories. More than 20 rooms.")], "Castle with 4 FLOORS, 20+ ROOMS."),
 ("f06", "vo", [N("But the family had real grief. His daughter Emma died of diabetes at 15.")], "Tiedemann sad by a portrait, candle.", {"mood": "mystery"}),
 ("f07", "vo", [N("Decades later, the ghost stories began.")], "House at night, window glows."),
 ("f08", "vo", [N("Around 1968, the family living there said someone warned them the house was evil.")], "Family in hallway, bubble: basically: it's evil. Move out."),
 ("f09", "vo", [N("Locals tell of a woman in black at a window. A baby crying when no baby was there.")], "Woman in black silhouette in tower window.", {"mood": "tense"}),
 ("f10", "vo", [N("In 1975, old human bones turned up in a closet.")], "Closet door, bones (cartoon, non-graphic), 1975."),
 ("f11", "vo", [N("The owner was selling ghost tours. Many believe he planted them.")], "Owner with TOURS sign, smug."),
 ("f12", "bubble", [N("Then in 1980, a medium said Tiedemann's ghost had confessed to killing a niece and a servant.")], "Medium, bubble: basically: he confessed!"),
 ("f13", "voiced", [("hist", "The servant girl and niece never existed.")], "Historian close-up, label William Krejci."),
 ("f14", "vo", [N("And the secret passages? A small servants' staircase.")], "Cutaway: tiny staircase."),
 ("f15", "card", [N("The murders were made up. The grief was real.")], "Black card."),
 ("f16", "vo", [N("Today the castle hosts tours, and people pay to spend the night.")], "Tour group at castle door, moon.", {"mood": "mystery"}),
 ("f17", "mascot", [N("Follow for more haunted history.")], "Host CTA.", {"tail": 0.8}),
])
