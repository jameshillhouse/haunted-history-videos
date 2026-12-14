import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16}, [
 ("a01", "vo", [N("The last prisoners left Alcatraz in 1963. So who keeps making all that noise?")], "Island prison at night, CLOSED 1963 box, a cell door swings.", {"mood": "mystery"}),
 ("a02", "vo", [N("It started on a rock in San Francisco Bay, in 1934.")], "Island reveal, caption.", {"min": 2.4}),
 ("a03", "vo", [N("That year, Alcatraz became a federal penitentiary. 336 cells.")], "Cell block rows, 336 CELLS box."),
 ("a04", "vo", [N("Over 29 years, fewer than 1,600 men did time here. Al Capone was one of them.")], "Counter 1,600, Capone in stripes, label."),
 ("a05", "bubble", [N("Capone played the banjo, in the shower room.")], "Capone with banjo, bubble: basically: Request a song?"),
 ("a06", "vo", [N("The cell people talk about most is 14-D, one of the isolation cells.")], "Dark cell door 14-D, push in."),
 ("a07", "vo", [N("Visitors say it's colder than the rest. Some say almost 20 degrees colder.")], "Visitor shivering, thermometer, 20 DEGREES box.", {"mood": "tense"}),
 ("a08", "vo", [N("Legend has it even Warden Johnston, who didn't believe in ghosts, once heard a woman sobbing inside the walls.")], "Warden by a wall, sound waves, label."),
 ("a09", "vo", [N("In 1992, park staff told a TV show about running footsteps, crashing, and cell doors closing on their own.")], "Ranger with flashlight, CRASH, doors sliding, 1992 box."),
 ("a10", "vo", [N("And some say banjo music still drifts out of the empty shower room.")], "Empty shower room, floating music notes."),
 ("a11", "vo", [N("Here's the twist. D Block faced the Golden Gate, and the cold wind off the bay.")], "Cell window, wind lines, bridge outside.", {"mood": "mystery"}),
 ("a12", "bubble", [N("When a skeptic podcast checked 14-D, nobody sensed a thing.")], "Two skeptics in the cell, bubble: basically: Just drafty."),
 ("a13", "vo", [N("Still, long before the prison, some called it an evil island.")], "Island at dusk, fog rolls in."),
 ("a14", "mascot", [N("Follow for more haunted history. Bring a jacket.")], "Host CTA in a scarf.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.05; _j.dump(_d, open('script_short.json','w'), indent=1)
