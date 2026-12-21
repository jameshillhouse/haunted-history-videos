"""Short: The Dybbuk Box, Legend (and a confessed hoax). Sources fetched 2026-12-21 in sources.md. Post Malone is mentioned, never drawn."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "mannis": 11}, [
 ("h01", "vo", [N("The world's most haunted object is a wine cabinet. Its seller says he made it all up.")], "Small wooden cabinet on a pedestal under a spotlight, sign.", {"mood": "mystery"}),
 ("h02", "vo", [N("It started on eBay. 2003.")], "Laptop with a generic auction listing, caption.", {"min": 2.4}),
 ("h03", "vo", [N("Kevin Mannis listed a small wine cabinet, with a long, spooky story.")], "Mannis at a desk with the cabinet, label, long scroll."),
 ("h04", "vo", [N("He said it came from a Holocaust survivor who lived to 103, and held a dybbuk.")], "Mannis telling the story, 103 box, thought cloud with the cabinet glowing."),
 ("h05", "vo", [N("In Jewish folklore, a restless spirit that clings to the living.")], "Info backdrop, a wispy shape, DYBBUK sign."),
 ("h06", "vo", [N("Inside: pennies, two locks of hair, a dried rosebud, a wine cup and a candlestick.")], "Cabinet doors open, items pop in one by one."),
 ("h07", "vo", [N("He wrote of nightmares about an old hag, and a smell like cat urine.")], "Bedroom at night, thought cloud with a hag silhouette, stink lines."),
 ("h08", "bubble", [N("The listing ended with two words.")], "Listing close, bubble HELP ME."),
 ("h09", "vo", [N("It sold for $140, then again for $280, to museum director Jason Haxton.")], "Price boxes $140 -> $280, Haxton label."),
 ("h10", "vo", [N("In 2012, it inspired a horror movie.")], "Cinema marquee with a box shape, 2012."),
 ("h11", "vo", [N("Ghost hunter Zak Bagans put it in his Las Vegas museum, as the world's most haunted object.")], "Museum hall, cabinet in a glass case, sign, Bagans label."),
 ("h12", "vo", [N("In 2018, Post Malone fans even blamed it for his bad luck.")], "Private jet with sparks landing, 2018, fan bubble."),
 ("h13", "vo", [N("Then in 2021, Mannis told Input magazine:")], "Magazine, 2021 box, Mannis."),
 ("h14", "voiced", [("mannis", "I am a creative writer. The Dybbuk Box is a story that I created.")], "Mannis close, voiced."),
 ("h15", "vo", [N("He'd bought it at a yard sale, and put the items in it himself.")], "Yard sale table, attorney, cabinet with MINIBAR tag."),
 ("h16", "card", [N("Help me, said the listing. I made it up, said the author.")], "Black card."),
 ("h17", "mascot", [N("Would you keep it at home? Tell me, and follow for more haunted history.")], "Host CTA, FOLLOW sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
