"""Short: Gettysburg's Devil's Den, Legend. Sources fetched 2026-12-21 in sources.md. No dead soldiers are drawn: rocks, camera, an empty outline."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "ghost": 12}, [
 ("h01", "vo", [N("At Gettysburg, people say cameras die at one pile of rocks. The story goes, a ghost hates photographers.")], "Boulders at dusk, camera with a dead battery icon, faint ghost.", {"mood": "mystery"}),
 ("h02", "vo", [N("It started in Gettysburg, Pennsylvania. July 1863.")], "Fields and fences, caption.", {"min": 2.4}),
 ("h03", "vo", [N("Three days. About 51,000 men killed, wounded or missing.")], "Stat card 51,000."),
 ("h04", "vo", [N("On day two, the fighting reached a tangle of boulders called Devil's Den.")], "Boulders, sign DEVIL'S DEN, DAY 2 box."),
 ("h05", "vo", [N("Days later, Alexander Gardner's photographers arrived.")], "Two photographers with a big box camera on a tripod, label."),
 ("h06", "vo", [N("One became famous: a rebel sharpshooter, fallen at his post.")], "Old photo frame of the rocks and a rifle, caption plate. No body."),
 ("h07", "vo", [N("Except it was staged. A historian showed the same body appears in six photos.")], "Six frames pop in, STAGED stamp."),
 ("h08", "vo", [N("It was moved about 40 yards. The rifle was likely a prop.")], "Top-down rocks, dashed arrow 40 YARDS, rifle PROP tag."),
 ("h09", "vo", [N("Now visitors say cameras and phones die at Devil's Den, then work again once they leave.")], "Tourist with dead phone, battery icon empty then full."),
 ("h10", "bubble", [N("One ghost tour founder says if any spirit there hates photographers, it's that soldier.")], "Nesbitt label, faint ghost glaring at a camera, bubble basically:"),
 ("h11", "vo", [N("And a woman told rangers a barefoot man in a floppy hat pointed into the distance.")], "Rocks, tourist, pale barefoot man in a floppy hat pointing."),
 ("h12", "voiced", [("ghost", "What you're looking for is over there.")], "Ghost close, voiced line."),
 ("h13", "vo", [N("Then he vanished.")], "Same rocks, empty, dust puff."),
 ("h14", "vo", [N("But the American Battlefield Trust says these stories only began in the 1990s, to sell tours.")], "Ticket booth with GHOST TOURS sign, books, 1990s box."),
 ("h15", "card", [N("A staged photo, and a ghost with a grudge. Only one is documented.")], "Black card."),
 ("h16", "mascot", [N("Phone ever die somewhere spooky? Tell me, and follow for more haunted history.")], "Host CTA, FOLLOW sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
