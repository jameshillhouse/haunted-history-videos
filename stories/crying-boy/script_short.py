"""Short: The Crying Boy painting (Legend, with a documented tabloid story). Sources fetched 2026-12-31 in sources.md.
The painting on screen is our own generic cartoon of a crying child, not the Bragolin artwork. No one is shown hurt in a fire."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "mrsw": 9, "owner": 12}, [
 ("b01", "vo", [N("In 1985, a tabloid said a cheap painting was burning down homes. So the paper burned the paintings.")], "Crying boy print over flames icon, 1985, bonfire.", {"mood": "mystery"}),
 ("b02", "vo", [N("It started in Rotherham, in September 1985.")], "Terraced street, caption Rotherham, 1985."),
 ("b03", "vo", [N("A fire wrecked Ron and May Hall's house. The story goes, one thing came out untouched.")], "Smoky living room, print on the wall intact."),
 ("b04", "vo", [N("A mass-produced print of a crying boy, signed G. Bragolin.", "A mass produced print of a crying boy, signed G. Bragolin.")], "Print close, signature label."),
 ("b05", "vo", [N("Ron's brother Peter, a firefighter, said crews kept finding these prints in burned houses.")], "Firefighter, label, three burned rooms each with a print.", {"mood": "tense"}),
 ("b06", "vo", [N("The Sun ran it: Blazing Curse of the Crying Boy.")], "Newspaper headline."),
 ("b07", "vo", [N("The paper said 50,000 copies had been sold in British stores.")], "Shop shelf of prints, 50,000 card."),
 ("b08", "voiced", [("owner", "Right. That's going in the bin.")], "Owner holding print at arm's length, voiced (comic)."),
 ("b09", "vo", [N("By Halloween, The Sun had about 2,500 prints. It burned them on a bonfire near Reading.")], "Bonfire of frames, 2,500, HALLOWEEN."),
 ("b10", "vo", [N("But fire officer Alan Wilkinson had logged fifty Crying Boy fires since 1973. He blamed carelessness.")], "Wilkinson, label, 50 FIRES, cigarette + chip pan icons.", {"mood": "warm"}),
 ("b11", "voiced", [("mrsw", "I always say it's the tears that put the fire out.")], "Mrs Wilkinson close, voiced (real quote)."),
 ("b12", "vo", [N("Another fire chief said the prints were on high density hardboard, which barely burns.")], "Board cross-section, HARDBOARD."),
 ("b13", "vo", [N("In 2010, a BBC radio show tested one. The string burned first.")], "Lab test, 2010, string snaps."),
 ("b14", "vo", [N("The print fell face down, and its fire-retardant varnish did the rest.", "The print fell face down, and its fire retardant varnish did the rest.")], "Print face down on the floor, VARNISH label."),
 ("b15", "card", [N("The curse was mostly hardboard.")], "Black card."),
 ("b16", "mascot", [N("Check your walls tonight. And follow for more haunted history.")], "Host CTA with a framed print, FOLLOW sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
