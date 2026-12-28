"""Short: Bobby Mackey's Music World (9:16). Sources fetched 2026-12-28 in sources.md. Hauntings framed as legend.
The 1896 murder is named only, never shown or described; no hanging shown."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "mackey": 12, "jensen": 3}, [
 ("h01", "vo", [N("A Kentucky bar warned customers about its ghosts. Then it was torn down.")], "Bar at night, HAUNTED sign pops, wrecking ball swings in.", {"mood": "mystery"}),
 ("h02", "vo", [N("It started in Wilder, Kentucky, in the 1850s. As a slaughterhouse.")], "Riverside brick building, caption.", {"min": 2.4}),
 ("h03", "vo", [N("In the 1920s, it became a speakeasy. Later, a club for gangsters.")], "Speakeasy door, men in fedoras, 1920s box."),
 ("h04", "vo", [N("In 1978, Bobby Mackey bought it and filled it with country music.")], "Mackey on stage with guitar, label, 1978 box."),
 ("h05", "vo", [N("Then came the ghost stories.")], "Bar at night, ghost glow in a window."),
 ("h06", "vo", [N("The story goes, a dancer called Johanna lingers, smelling of roses.")], "Ghost dancer on stage, roses, label."),
 ("h07", "vo", [N("And a well in the basement? Some call it a portal to hell.")], "Basement well glowing red, PORTAL? sign."),
 ("h08", "vo", [N("Some tie it to the 1896 murder of Pearl Bryan.")], "Old newspaper 1896, no images."),
 ("h09", "vo", [N("Two men were convicted, and executed in 1897.")], "Courthouse, GUILTY stamp, 1897."),
 ("h10", "voiced", [N("No link to the building was ever established. A historian called the haunting"), ("jensen", "Highly unlikely.")], "Historian with books, label, voiced."),
 ("h11", "vo", [N("The club put up a sign anyway: this establishment is purported to be haunted.")], "The sign close-up, words exact."),
 ("h12", "vo", [N("Management cannot be held liable for any actions of any ghosts.")], "Sign second line, ghost shrugging."),
 ("h13", "vo", [N("Ghost hunting shows came again and again.")], "TV camera crew with flashlights, ON AIR."),
 ("h14", "voiced", [N("Mackey himself wasn't sold."), ("mackey", "When I say I don't believe in it, I think they're a little disappointed.")], "Mackey close, voiced, label 2008."),
 ("h15", "vo", [N("In March 2024, it closed. That December, it was demolished.")], "Wrecking ball, dust, MARCH 2024 and DEC 2024."),
 ("h16", "card", [N("Whatever haunted it is homeless now.")], "Black card."),
 ("h17", "mascot", [N("Last call. Follow for more haunted history.")], "Host CTA, FOLLOW sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
