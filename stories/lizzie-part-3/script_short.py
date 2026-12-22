"""Chapter Short: Lizzie Borden, part 3: The Trial (cut from the long video's Chapter 4). Sources fetched 2026-12-22 in sources.md.
No violence shown or described."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "lizzie": 3}, [
 ("t01", "vo", [N("Twelve men decided Lizzie Borden's fate. But some of the strongest evidence never reached them.")], "Jury box, evidence sliding away.", {"mood": "mystery"}),
 ("t02", "vo", [N("It started in New Bedford, Massachusetts. June 5, 1893.")], "Courthouse, crowd, caption.", {"min": 2.4}),
 ("t03", "vo", [N("Lizzie was on trial for the murders of her father and stepmother.")], "Lizzie in black in court."),
 ("t04", "vo", [N("The jury: twelve men. Nobody from Fall River.")], "Jury box, 12 MEN, NO ONE FROM FALL RIVER."),
 ("t05", "vo", [N("Her lawyer? A former governor of Massachusetts.")], "Governor at the defense table, label."),
 ("t06", "vo", [N("First to go: her muddled inquest testimony. She'd had no lawyer there. Ruled out.")], "Transcript, RULED OUT stamp."),
 ("t07", "vo", [N("Then the druggist who said she tried to buy poison. Ruled out too.")], "Poison bottle, RULED OUT stamp."),
 ("t08", "vo", [N("Police had brought in four axes and hatchets from the house. None had bloodstains.")], "Table with tools, 4, NO BLOODSTAINS."),
 ("t09", "vo", [N("Lizzie never took the stand. She said just one thing to the jury.")], "Empty witness chair."),
 ("t10", "voiced", [("lizzie", "I am innocent. I leave it to my counsel to speak for me.")], "Lizzie close, voiced (her real words)."),
 ("t11", "vo", [N("The judge's instructions leaned so hard on innocence, critics said he sounded like another defense lawyer.")], "Judge, bubble basically: Presumed innocent!"),
 ("t12", "vo", [N("The jury was out for less than two hours.")], "Jury room door, clock, UNDER 2 HOURS."),
 ("t13", "vo", [N("June 20, 1893. Not guilty.")], "NOT GUILTY slam."),
 ("t14", "card", [N("The evidence left the room before the jury did.")], "Black card."),
 ("t15", "mascot", [N("The full story is on the channel. Follow for more haunted history.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.1; _d['gap']=[0.3, 0.6]; _j.dump(_d, open('script_short.json','w'), indent=1)
