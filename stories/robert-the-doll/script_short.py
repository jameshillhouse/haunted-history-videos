"""Short: Robert the Doll (legend, Key West). Doll drawn as an original cartoon toy, not a reproduction. Sources in sources.md."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "tourist": 3}, [
 ("r01", "vo", [N("In a museum in Key West, there's a doll in a glass case. People write him letters, mostly apologies.")], "Doll in glass case, letters pinned around.", {"mood": "mystery"}),
 ("r02", "vo", [N("It started in Key West, in the early 1900s.")], "Key West street, palms, caption.", {"min": 2.4, "mood": "warm"}),
 ("r03", "vo", [N("A boy named Robert Eugene Otto, called Gene, got a doll in a sailor suit, named Robert.")], "Gene and the doll, labels."),
 ("r04", "vo", [N("Where it came from depends who you ask. Maybe a grandfather's trip to Germany.")], "Thought cloud: grandfather with a parcel."),
 ("r05", "vo", [N("Or, the legend goes, a servant with a grudge gave it to him.")], "Shadowy figure handing a box, LEGEND tag.", {"mood": "mystery"}),
 ("r06", "vo", [N("The museum later traced him to a German toy maker, Steiff.")], "Workshop, STEIFF sign."),
 ("r07", "vo", [N("Gene grew up to be an artist. Robert stayed with him for life.")], "Grown Gene at an easel, doll on a chair."),
 ("r08", "vo", [N("Neighbors claimed they saw the doll move from window to window.")], "House with turret, doll in one window then the next."),
 ("r09", "vo", [N("Gene died in 1974. A woman named Myrtle Reuter bought the house, and Robert came with it.")], "Myrtle at the attic, doll, 1974."),
 ("r10", "vo", [N("In 1994, she gave him to a museum. She said he moved around her house on his own.")], "Myrtle hands box to museum, 1994.", {"mood": "tense"}),
 ("r11", "vo", [N("Today he sits at Fort East Martello in Key West. And there is one rule.")], "Brick fort, glass case."),
 ("r12", "voiced", [("tourist", "Robert, may I take your picture?")], "Tourist with camera, polite."),
 ("r13", "vo", [N("Some who didn't ask say their cameras broke, or their photos were ruined.")], "Camera sparks, ruined photo."),
 ("r14", "vo", [N("So the letters keep coming. Sorry, Robert.")], "Pile of letters 'SORRY ROBERT'."),
 ("r15", "vo", [N("He's over a hundred years old, and he gets more mail than you.")], "Doll in case, mail pile, grin."),
 ("r16", "mascot", [N("Follow for more haunted history. And maybe ask first.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.05; _j.dump(_d, open('script_short.json','w'), indent=1)
