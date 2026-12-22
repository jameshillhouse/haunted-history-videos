"""Short: Borley Rectory. Legend framed as legend; the 1956 SPR report is the twist. Sources fetched 2026-12-22 in sources.md."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16}, [
 ("b01", "vo", [N("It was called the most haunted house in England. Then someone investigated the ghost hunter.")], "Rectory at night, Price with magnifier, then a magnifier on him.", {"mood": "mystery"}),
 ("b02", "vo", [N("It started in Borley, Essex, with a red brick rectory built in the 1860s.")], "Rectory reveal, caption.", {"min": 2.4}),
 ("b03", "vo", [N("Locals told of a monk and a nun who ran off together. The story goes, it ended badly.")], "Monk and nun silhouettes running, legend."),
 ("b04", "vo", [N("In 1900, the rector's daughters said they saw a nun gliding across the garden.")], "Garden at dusk, sisters, pale nun."),
 ("b05", "vo", [N("In 1929, a newspaper got involved. Then came ghost hunter Harry Price.")], "Price spotlight, label."),
 ("b06", "vo", [N("In the 1930s, the new rector's wife, Marianne Foyster, moved in. Writing appeared on the walls.")], "Wall with scrawls, Marianne label."),
 ("b07", "vo", [N("Price claimed at least two thousand strange events.")], "Stat 2,000."),
 ("b08", "vo", [N("In February 1939, an oil lamp tipped over, and the rectory burned.")], "Rectory on fire, FEB 1939."),
 ("b09", "vo", [N("A year later, Price's book came out: The Most Haunted House in England.")], "Book cover with the title, 1940."),
 ("b10", "vo", [N("In 1956, three researchers from the Society for Psychical Research checked his work.")], "Three researchers, report document."),
 ("b11", "vo", [N("They said Price gave a deliberately distorted account in his books.")], "Report page, DELIBERATELY DISTORTED highlighted."),
 ("b12", "bubble", [N("Marianne later blamed the wind, guests, and her own practical jokes.")], "Marianne, bubble basically: Mostly the wind. And me."),
 ("b13", "card", [N("The ghost was hard to find. The ghost hunter wasn't.")], "Black card."),
 ("b14", "mascot", [N("Follow for more haunted history. Bring your own oil lamp.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
