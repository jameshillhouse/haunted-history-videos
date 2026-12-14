import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16}, [
 ("g01", "vo", [N("The doctor said she fainted and never woke up. Her mother says a bed sheet told her otherwise.")], "Notebook EVERLASTING FAINT vs folded sheet turning red.", {"mood": "mystery"}),
 ("g02", "vo", [N("It started in Greenbrier County, West Virginia. January 1897.")], "Snowy farmhouse reveal, caption.", {"min": 2.4}),
 ("g03", "vo", [N("Zona Shue had been married only a few months, to a blacksmith named Erasmus Shue.")], "Zona and Shue at the forge, labels."),
 ("g04", "vo", [N("One day, Shue sent a neighbour's boy, Andy Jones, to the house on an errand.")], "Shue pointing, Andy nodding, label."),
 ("g05", "vo", [N("Andy found Zona dead.")], "Andy at the dark doorway, shocked. Nothing shown inside.", {"mood": "tense"}),
 ("g06", "vo", [N("By the time Dr. Knapp arrived, about an hour later, she had already been dressed. A high, stiff collar. A veil.")], "Knapp with bag, 1 HOUR LATER box, label."),
 ("g07", "vo", [N("His verdict? An everlasting faint.")], "Notebook: Everlasting faint."),
 ("g08", "vo", [N("At the wake, Shue never left her head.")], "Candlelit room, Shue hovering by the pillow."),
 ("g09", "vo", [N("He propped a folded sheet on one side of it, and some clothing on the other.")], "Close: sheet and rolled shirt by the pillow."),
 ("g10", "bubble", [N("He said it would help her rest easier.")], "Shue, bubble basically: She'll rest easier."),
 ("g11", "bubble", [N("After the burial, the story goes, he handed her mother that sheet.")], "Hilltop graves, Shue hands sheet to Mary Jane. Bubble: Mother, you keep it.", {"mood": "mystery"}),
 ("g12", "vo", [N("Weeks later, Mary Jane washed it. The water turned red.")], "Tub, water turns red. Sting."),
 ("g13", "vo", [N("She boiled it. She hung it out. She froze it. It stayed reddish.")], "Sheet: pot, line, frost; still pink-red."),
 ("g14", "card", [N("Mary Jane decided her daughter had not just fainted.")], "Black card."),
 ("g15", "vo", [N("So she started praying for Zona to come back and tell her what happened.")], "Mary Jane kneeling, candle, ghost glow begins."),
 ("g16", "mascot", [N("What she said came next ended up in a courtroom. Follow for part 3.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.05; _j.dump(_d, open('script_short.json','w'), indent=1)
