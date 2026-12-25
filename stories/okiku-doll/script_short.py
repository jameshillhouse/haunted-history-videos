"""Short: The Okiku doll (Legend), Mannenji temple, Iwamizawa, Hokkaido. Facts fetched 2026-12-25, see sources.md.
Kikuko was a small child: never shown ill, only the doll on a shelf with a flower. The monk's line is an invented comic beat."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "monk": 12}, [
 ("k01", "vo", [N("This doll came with a short bob haircut. Today, people say, her hair hangs past her waist.")], "Doll in a glass case, hair grows down, ? card.", {"mood": "mystery"}),
 ("k02", "vo", [N("It started in Sapporo, Japan, around 1918.", "It started in Sapporo, Japan, around nineteen eighteen.")], "Old Sapporo shopping street, caption.", {"min": 2.4}),
 ("k03", "vo", [N("A teenager named Eikichi Suzuki bought the doll on a shopping street, for his little sister, Kikuko.", "A teenager named Eikichi Suzuki bought the doll on a shopping street, for his little sister, Kikuko.")], "Brother with the doll, labels."),
 ("k04", "vo", [N("Not long after, Kikuko fell ill and died.", "Not long after, Kikuko fell ill and died.")], "Doll alone on a shelf, flower, candle."),
 ("k05", "vo", [N("The family kept the doll. It came to be called Okiku.", "The family kept the doll. It came to be called Okiku.")], "Doll on the family shelf, name tag OKIKU."),
 ("k06", "vo", [N("And then, the story goes, its hair began to grow.")], "Close on the doll, hair creeping down.", {"mood": "tense"}),
 ("k07", "vo", [N("In 1938, the family moved away, and left the doll with Kikuko's ashes at Mannenji temple.", "In nineteen thirty eight, the family moved away, and left the doll with Kikuko's ashes at Mannenji temple.")], "Snowy temple in Hokkaido, 1938."),
 ("k08", "vo", [N("Her hair had been cut straight, just below the ears.")], "Before: bob cut, ruler line."),
 ("k09", "vo", [N("Now, visitors say, it reaches past her waist.")], "After: long hair, WAIST arrow."),
 ("k10", "vo", [N("The monks trim it, the story goes. It grows back.")], "Monk with scissors, snip."),
 ("k11", "voiced", [("monk", "Again? I just did this.")], "Monk close-up, voiced, comic."),
 ("k12", "vo", [N("Skeptics say old dolls often had long hair folded in half and glued at the fold.")], "Diagram: folded hair, glue dot.", {"mood": "mystery"}),
 ("k13", "vo", [N("As the glue fails, strands slip loose, and the hair looks longer.")], "Strand slipping down, arrow."),
 ("k14", "vo", [N("Believers say that can't explain hair three or four times longer.")], "3-4x LONGER card."),
 ("k15", "vo", [N("You can still visit Okiku at Mannenji. Just don't take her picture. Photos aren't allowed.", "You can still visit Okiku at Mannenji. Just don't take her picture. Photos aren't allowed.")], "Visitor with phone, NO PHOTOS sign."),
 ("k16", "vo", [N("A souvenir from a shopping street, still getting haircuts a century later.")], "Doll with tiny bangs, scissors."),
 ("k17", "mascot", [N("Follow for more haunted history. And maybe book a trim.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
