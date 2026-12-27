"""Short: The Bodie Curse (9:16). Sources fetched 2026-12-27 in sources.md. Legend framing for the curse.
No deaths mentioned; the 1932 fire shown as flames on empty buildings only."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "warr": 11, "linda": 3, "carissa": 10}, [
 ("h01", "vo", [N("Every year, people mail rocks back to a California ghost town. With apologies.")], "Mailbag spilling rocks and letters onto a ranger's desk.", {"mood": "mystery"}),
 ("h02", "vo", [N("It started with gold. Bodie, California, 1859.")], "Hills, a lone miner panning, caption.", {"min": 2.4}),
 ("h03", "vo", [N("Its finder, W. S. Bodey, died in a snowstorm that winter.", "Its finder, W. S. Bodie, died in a snowstorm that winter.")], "Snowy hills, a lone hat in the snow, label."),
 ("h04", "vo", [N("Still, the town boomed. By 1879, about 10,000 people. And 65 saloons.")], "Busy main street, crowd, 10,000 and 65 SALOONS boxes."),
 ("h05", "voiced", [N("A preacher called it"), ("warr", "a sea of sin, lashed by the tempests of lust and passion.")], "Preacher at a pulpit, label Rev. F. M. Warrington, 1881."),
 ("h06", "vo", [N("The gold ran out. In 1932, fire destroyed 95% of the buildings.")], "Empty street with flames, 95% box."),
 ("h07", "vo", [N("By the late 1940s, Bodie was a ghost town.")], "Empty weathered street, tumbleweed."),
 ("h08", "vo", [N("In 1962, it became a state historic park, kept in arrested decay.")], "Park sign, 1962, ARRESTED DECAY plaque."),
 ("h09", "vo", [N("The legend says: take anything, even a pebble, and bad luck follows until it goes back.")], "Tourist pocketing a pebble, storm cloud over him."),
 ("h10", "voiced", [N("One visitor wrote that her knee, a tooth and her bridgework all broke."), ("linda", "I now believe in the Bodie curse.")], "Visitor with an ice pack and a gap tooth, letter, label."),
 ("h11", "voiced", [("carissa", "I told my husband, see, you should not have taken that glass.")], "Visitor pointing at husband holding glass, label."),
 ("h12", "vo", [N("Nails, bottles, glass. They come back, and the letters end up in the museum.")], "Museum case with letters and returned items."),
 ("h13", "vo", [N("Some believe the rangers keep the curse alive, so the town doesn't leave one pocket at a time.")], "Ranger winking beside a CURSE sign."),
 ("h14", "card", [N("If so, it's working.")], "Black card."),
 ("h15", "mascot", [N("Follow for more haunted history. And leave the rocks.")], "Host CTA holding a rock, FOLLOW sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.12; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
