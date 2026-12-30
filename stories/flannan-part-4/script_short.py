"""Chapter Short: The Flannan Isles, part 4: The Legend Grows (cut from the long video's Chapter 5). Sources fetched 2026-12-30 in sources.md.
Dropped (not confirmed today): 'giant seabird' theory. Poem phrases are Gibson's 1912 text (public domain). Log lines are quoted as the fake text Gaddis printed."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "gibson": 11}, [
 ("q01", "vo", [N("Three lighthouse keepers vanished in 1900. A poem and a fake logbook made them famous.")], "Island, 3 KEEPERS, POEM + FAKE LOG.", {"mood": "mystery"}),
 ("q02", "vo", [N("It started on Eilean Mor, in December 1900. Three men gone, and no trace of them.")], "Island at dusk, caption, NO TRACE."),
 ("q03", "vo", [N("The theories piled up. A sea serpent. Foreign spies. Pirates.")], "Three panels pop.", {"mood": "tense"}),
 ("q04", "vo", [N("Locals spoke of a ghost, the Phantom of the Seven Hunters.")], "Ghost over the rocks."),
 ("q05", "vo", [N("In 1912, the poet Wilfrid Wilson Gibson published a ballad called Flannan Isle.")], "Gibson, label, 1912 box."),
 ("q06", "voiced", [("gibson", "But a door ajar, and an untouched meal,")], "Gibson close, voiced poem line."),
 ("q07", "vo", [N("And an overtoppled chair. None of it was in the keeper's report.", "And an over toppled chair. None of it was in the keeper's report.")], "Poem page, NOT IN THE REPORT stamp."),
 ("q08", "vo", [N("In 1965, paranormal author Vincent Gaddis printed the keepers' final log.")], "Gaddis, book 1965."),
 ("q09", "vo", [N("Gales. McArthur crying. All three men praying.", "Gales. MacArthur crying. All three men praying.")], "Fake log, three bubbles."),
 ("q10", "vo", [N("And the last line. Storm ended, sea calm. God is over all.")], "Log line typed."),
 ("q11", "vo", [N("He said it came from a 1929 story by an Ernest Fallon. Almost certainly a fake name.")], "Magazine 1929, FAKE NAME? stamp."),
 ("q12", "vo", [N("Researcher Mike Dash showed the log entries were fiction.")], "Dash, FICTION stamp."),
 ("q13", "vo", [N("The real slate said: The lamp was cleaned. The fountain full. Blinds on the windows.")], "Slate, chalk lines.", {"mood": "warm"}),
 ("q14", "mascot", [N("Next: what the real records say. Follow for more haunted history.")], "Host CTA, PART 5 sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
