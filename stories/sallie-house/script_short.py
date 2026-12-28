"""Short: The Sallie House (9:16). Sources fetched 2026-12-28 in sources.md. The child ghost is legend only:
one plain sentence, no illness, surgery or death shown. No blood: Tony's claims are told, not shown."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "lucia": 10}, [
 ("h01", "vo", [N("A Kansas house is famous for the ghost of a little girl. Nobody can prove she ever lived.")], "House at night, glowing window, question mark.", {"mood": "mystery"}),
 ("h02", "vo", [N("It started in Atchison, Kansas. A house on North 2nd Street, built between 1867 and 1871.", "It started in Atchison, Kansas. A house on North Second Street, built between eighteen sixty seven and eighteen seventy one.")], "Small house, caption, years box.", {"min": 2.4}),
 ("h03", "vo", [N("Locals say a doctor, Charles Finney, saw patients downstairs.")], "Doctor at a desk, label."),
 ("h04", "vo", [N("The story goes, a little girl named Sallie was brought to him very sick, and never left.")], "Window light fades, only a toy on the step. Legend sign."),
 ("h05", "vo", [N("In 1993, a young couple rented the house. Tony and Debra Pickman.")], "Couple with boxes, labels, 1993."),
 ("h06", "vo", [N("Tony said something scratched him, and shoved him on the stairs.")], "Tony worried on the stairs, bubble basically: Who pushed me?"),
 ("h07", "vo", [N("Then the TV show Sightings came to film. Again and again.")], "TV camera in the living room, ON AIR."),
 ("h08", "vo", [N("More shows followed. A Haunting in 2006. Ghost Adventures in 2015.")], "TV set flipping, 2006 and 2015 boxes."),
 ("h09", "vo", [N("In 2016, the house went up for sale for $1 million.")], "FOR SALE sign, $1 MILLION."),
 ("h10", "vo", [N("By August, $499,000.")], "Price struck through, $499,000."),
 ("h11", "vo", [N("But there's no physical evidence a Sallie ever lived or died there.")], "Records desk, files, NO RECORD stamp."),
 ("h12", "voiced", [N("One researcher wrote it plainly."), ("lucia", "There's no historical evidence that any of them actually occurred.")], "Writer at a laptop, label, voiced."),
 ("h13", "card", [N("On paper, she never existed.")], "Black card."),
 ("h14", "vo", [N("And yet people still knock, hoping she answers.")], "Visitors on the porch at night, flashlights."),
 ("h15", "mascot", [N("Follow for more haunted history.")], "Host CTA, FOLLOW sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
