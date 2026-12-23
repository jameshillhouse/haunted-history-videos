"""Chapter Short: Lizzie Borden, part 4: Lizbeth (cut from the long video's Chapter 5). Facts fetched 2026-12-23, see sources.md.
Gentle, non-graphic. Cause of death, ages and the burial details are left out (sources conflict)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "emma": 9}, [
 ("l01", "vo", [N("Lizzie Borden was found not guilty. Then she tried to become someone else.")], "Lizzie leaving court, NOT GUILTY, then her name tag flickers.", {"mood": "mystery"}),
 ("l02", "vo", [N("It started in Fall River, in 1893.")], "Hill street, Maplecroft, caption.", {"min": 2.4}),
 ("l03", "vo", [N("She and Emma bought a 14-room house, with a name etched into the front steps. Maplecroft.")], "Maplecroft, 14 ROOMS box, steps with MAPLECROFT."),
 ("l04", "vo", [N("She even started calling herself Lizbeth.")], "LIZZIE struck out, LIZBETH."),
 ("l05", "vo", [N("It didn't help. At church, she sat alone, surrounded by empty pews.")], "Church, Lizzie alone, empty pews."),
 ("l06", "vo", [N("Kids rang her doorbell at night, and pelted it with gravel and eggs.")], "Night, Maplecroft, eggs flying."),
 ("l08", "vo", [N("The sisters spent more than $2,000 on a monument for their father and stepmother.")], "Monument, MORE THAN $2,000.", {"mood": "warm"}),
 ("l09", "vo", [N("Then Lizzie grew close to an actress, Nance O'Neil.")], "Stage, actress label, party, Emma frowning."),
 ("l10", "vo", [N("In 1905, Emma moved out.")], "Emma walking off with a suitcase, 1905.", {"mood": "mystery"}),
 ("l11", "voiced", [("emma", "I did not go until conditions became absolutely unbearable.")], "Emma close-up, voiced (her real words)."),
 ("l12", "vo", [N("The sisters never saw each other again.")], "Two houses at night, a line between."),
 ("l13", "vo", [N("Lizzie died on June 1, 1927. Emma died nine days later.")], "Calendar JUNE 1927, 9 DAYS LATER, candles."),
 ("l14", "vo", [N("Her will left Emma nothing. About $30,000 went to the Animal Rescue League.")], "Will document, $30,000, dog and cat.", {"mood": "warm"}),
 ("l15", "vo", [N("She'd been fond of animals, she wrote, and their need is great.")], "Lizzie with a dog and cat, the will line."),
 ("l16", "card", [N("Nobody would sit with Lizbeth. So she remembered the animals.")], "Black card."),
 ("l17", "mascot", [N("The full story is on the channel. Follow for more haunted history.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
