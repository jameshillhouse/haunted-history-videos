"""Short: The Stanley Hotel. Legend; ghost stories framed as what guides and guests say. Stephen King is a generic cast member
with a name label; his voiced line is from his own published note (Mental Floss, Westword). No film or novel characters or imagery.
Sources fetched 2026-12-23 in sources.md."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "king": 13}, [
 ("h01", "vo", [N("America's most famous haunted hotel got that way on a night it was almost empty.")], "Grand white hotel at night, one lit window.", {"mood": "mystery"}),
 ("h02", "vo", [N("It started in Estes Park, Colorado. 1903.")], "Mountains, caption.", {"min": 2.4}),
 ("h03", "vo", [N("Steam car maker F.O. Stanley came here for his health.", "Steam car maker F. O. Stanley came here for his health.")], "Stanley in a steam car, label, mountains."),
 ("h04", "vo", [N("In 1909, he opened a grand hotel.")], "Hotel rises, 1909 box."),
 ("h05", "vo", [N("The story goes, in 1911, a maid was hurt in a gas explosion in room 217. She survived.")], "Door 217, lantern, puff of smoke, maid label, SURVIVED box."),
 ("h06", "bubble", [N("Guests say she packs the bags of guests she dislikes.")], "Suitcase packing itself, bubble basically: Check out."),
 ("h07", "vo", [N("Flora Stanley's piano, some say, still plays itself.")], "Piano alone, notes floating."),
 ("h08", "vo", [N("In late September 1974, a young writer checked in with his wife.")], "Couple at the front desk, label Stephen King, calendar SEPT 1974."),
 ("h09", "voiced", [("king", "We were the only guests.")], "King close-up, empty lobby, voiced (his real words)."),
 ("h10", "vo", [N("The hotel closed for winter the next day. They had room 217.")], "Key 217, CLOSING FOR WINTER sign."),
 ("h11", "vo", [N("That night, he dreamed of his little son, chased down the halls by a fire hose.")], "Thought cloud: hose snaking down a corridor."),
 ("h12", "vo", [N("By morning, he had the bones of a book. It came out in 1977.")], "Typewriter, book with 1977."),
 ("h13", "vo", [N("The famous 1980 movie? Not filmed here. King loathed it.")], "Film reel struck through, NOT FILMED HERE, King grumpy."),
 ("h14", "vo", [N("Today, 217 is the Stephen King Suite, and guests pay extra for it.")], "Door 217 with plaque, line of guests, $$$."),
 ("h15", "card", [N("That night, they were the only guests.")], "Black card."),
 ("h16", "mascot", [N("Follow for more haunted history. Skip 217.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
