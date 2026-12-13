import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "kate": 3}, [
 ("w01", "vo", [N("America's most famous ghost story wasn't written down until decades after it happened.")], "Dusty book slams open, ghostly wisp rises.", {"mood": "mystery"}),
 ("w02", "vo", [N("It started in Adams, Tennessee, in 1817.")], "Log farmhouse reveal, caption.", {"min": 2.4}),
 ("w03", "vo", [N("John Bell saw a strange, dog-like creature in his fields. He fired. It vanished.")], "John Bell with rifle, dog shape fades."),
 ("w04", "vo", [N("Then the knocking started. On the doors. On the walls.")], "Cabin at night, KNOCK KNOCK pops.", {"mood": "tense"}),
 ("w05", "vo", [N("Then, the legend says, a voice.")], "Family in bed, eyes wide."),
 ("w06", "voiced", [("kate", "I am a spirit. I was once very happy, but have been disturbed.")], "Pale glow in the rafters, white handwriting."),
 ("w07", "vo", [N("His daughter Betsy got the worst of it. The story says she was slapped and pinched.")], "Betsy in bed, startled, label."),
 ("w08", "vo", [N("The spirit was tied to a neighbour, Kate Batts. Tennessee's state archives say she likely had nothing to do with it.")], "Neighbour woman shrugging, NOT GUILTY box."),
 ("w09", "vo", [N("Legend has it even Andrew Jackson came to investigate.")], "Officer on horseback with a wagon, label."),
 ("w10", "bubble", [N("Some versions say his men got scared off.")], "Soldiers running. Bubble: basically: Nope!"),
 ("w11", "vo", [N("December 20, 1820. John Bell died. The legend blames the witch.")], "Rocking chair empty, date box."),
 ("w12", "vo", [N("In 1821, the spirit left, promising to return in seven years.")], "Glow drifts out of the window, 7 YEARS box.", {"mood": "mystery"}),
 ("w13", "vo", [N("Here's the twist. There are no records of any of it from the time.")], "Empty archive shelf."),
 ("w14", "vo", [N("Most versions trace back to one book from 1894.")], "Book: 1894, a newspaper editor at a desk."),
 ("w15", "vo", [N("Skeptics point out that by then, everyone who'd been there was dead.")], "Book closes, dust."),
 ("w16", "vo", [N("People still visit the Bell Witch Cave. Just in case.")], "Cave mouth with flashlights.", {"mood": "warm"}),
 ("w17", "mascot", [N("Follow for more haunted history.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.05; _j.dump(_d, open('script_short.json','w'), indent=1)
