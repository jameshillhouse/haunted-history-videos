"""Chapter Short: Lizzie Borden, part 5: The Guest Room (cut from the long video's Epilogue). Facts fetched 2026-12-24, see sources.md.
Nothing graphic: the murders are named once, no bodies or weapons. Ghost reports framed as claims; the skeptic gets the last word."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "zaal": 12, "guest": 3}, [
 ("z01", "vo", [N("Abby Borden was killed in this guest room in 1892. Today, you can book it for $300 a night.")], "Guest room, BOOKED card, $300.", {"mood": "mystery"}),
 ("z02", "vo", [N("It started as the Borden family home, on Second Street in Fall River.")], "Second Street reveal, caption.", {"min": 2.4}),
 ("z03", "vo", [N("Now it's a museum, and a bed and breakfast.")], "House with B&B · MUSEUM sign, guests arrive."),
 ("z04", "vo", [N("In 2021, it sold for about $2 million, to the owner of a ghost tour company.")], "SOLD sign, 2021, $2 MILLION.", {"mood": "warm"}),
 ("z05", "vo", [N("His name is Lance Zaal. He spent a night alone in the house, and says he heard footsteps and a man's voice.")], "Owner alone at night, footsteps, label."),
 ("z06", "voiced", [("zaal", "I did sense a presence in the house, but not in the barn.")], "Owner close-up, voiced (his real words)."),
 ("z07", "vo", [N("Guests have reported flickering lights, doors that open on their own, and children giggling in empty rooms.")], "Upstairs, lights flicker, door swings, hee hee.", {"mood": "mystery"}),
 ("z08", "vo", [N("Two rooms upstairs are named for Lizzie's lawyer and her prosecutor. A guide says ghosts tug guests' toes in the prosecutor's room.")], "Door plaques, bed, toes under a blanket."),
 ("z09", "voiced", [("guest", "They'd better!")], "Guest in bed, arms crossed (her real words)."),
 ("z10", "vo", [N("The house rules? No outside alcohol. And no Ouija boards.")], "Rules sign."),
 ("z11", "vo", [N("The nightly ghost hunt is $40. A reporter on one thought the light-up ghost gadgets looked a lot like cat toys.")], "Ghost hunt, glowing balls, cat.", {"mood": "warm"}),
 ("z12", "vo", [N("Skeptic Joe Nickell says the claims rest on unverifiable personal feelings.")], "Skeptic with a magnifier, quote.", {"mood": "mystery"}),
 ("z13", "card", [N("The jury said not guilty. The house still sells the mystery.")], "Black card."),
 ("z14", "mascot", [N("The full story is on the channel. Follow for more haunted history.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
