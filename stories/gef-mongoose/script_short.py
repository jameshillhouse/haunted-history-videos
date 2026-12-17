"""Short: Gef the talking mongoose (Isle of Man). Gef is never shown clearly, only eyes in a gap in the wall. Sources fetched 2026-12-17 in sources.md."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "gef": 9}, [
 ("g01", "vo", [N("A man was called crazy for believing in a talking mongoose. So he sued, and he won.")], "Lambert vs Levita, mongoose eyes, WON stamp.", {"mood": "mystery"}),
 ("g02", "vo", [N("It started on a lonely farm near Dalby, on the Isle of Man. 1931.")], "Hill farm reveal, caption.", {"min": 2.4}),
 ("g03", "vo", [N("The Irving family, James, Margaret and their daughter Voirrey, said a creature started talking to them.")], "Family in kitchen, labels, eyes in wall gap."),
 ("g04", "vo", [N("It called itself Gef. An extra extra clever mongoose, born, he said, in New Delhi in 1852.")], "Eyes in gap, bubble, 1852 box."),
 ("g05", "voiced", [("gef", "I am the eighth wonder of the world!")], "Gef's voice from the wall, voiced line, family stares."),
 ("g06", "vo", [N("The family said he killed rabbits for them and brought home the village gossip.")], "Rabbits on the doorstep, gossip bubble.", {"mood": "warm"}),
 ("g07", "vo", [N("Investigators came. In 1935, Harry Price and Richard Lambert, a BBC editor, paid a visit.")], "Two men with labels at the farm, 1935."),
 ("g08", "vo", [N("Gef stayed quiet. And hair said to be his turned out to be dog hair.")], "Microscope, DOG HAIR stamp, sheepdog."),
 ("g09", "vo", [N("Then Sir Cecil Levita said Lambert was off his head for believing in it.")], "Levita with label, bubble basically: Off his head!", {"mood": "tense"}),
 ("g10", "vo", [N("Lambert sued for slander, and won 7,600 pounds in damages.")], "Courtroom, WON, £7,600 box."),
 ("g12", "vo", [N("Skeptics think Gef was Voirrey, throwing her voice.")], "Silhouette girl, ventriloquism question, VENTRILOQUISM?", {"mood": "mystery"}),
 ("g13", "vo", [N("In 1946, the farm's new owner said he shot Gef. Voirrey said it wasn't him.")], "Farm, 1946, question mark."),
 ("g14", "card", [N("She never changed her story.")], "Black card."),
 ("g15", "mascot", [N("A mongoose, a ghost, or a girl with a gift? Follow for more haunted history.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.05; _j.dump(_d, open('script_short.json','w'), indent=1)
