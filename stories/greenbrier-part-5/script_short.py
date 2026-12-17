"""Chapter Short: Greenbrier Ghost, part 5 (cut from Chapter 5 'The Witness' of the long video). Sources fetched 2026-12-17 in sources.md."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
M = lambda t: ('mary', t)
make('script_short.json', {"N": 16, "mary": 9}, [
 ("h01", "vo", [N("At this murder trial, the ghost story came from the killer's own lawyers.")], "Courtroom, ghost glow behind the witness chair, defense lawyers smug.", {"mood": "tense"}),
 ("c5_01", "vo", [N("It started in Lewisburg, West Virginia. June 1897.")], "Town reveal, caption.", {"min": 2.4}),
 ("p03", "vo", [N("Judge J. M. McWhorter presided. Trout Shue was on trial for murdering his wife, Zona.")], "Judge label, Shue at the table, label."),
 ("c5_02", "vo", [N("Preston led the prosecution. Shue's lawyers were Dr. Rucker and James P. D. Gardner.")], "Lawyers with labels."),
 ("c5_03", "vo", [N("Nobody saw the crime. The state's case rested on circumstances.")], "Empty witness chair, CIRCUMSTANCES box."),
 ("c5_05", "vo", [N("Then Zona's mother, Mary Jane Heaster, took the stand.")], "Mary walks to the chair."),
 ("c5_06", "vo", [N("The local paper said her ghost story was brought out by Shue's own lawyers.")], "Newspaper punch on 'brought out by counsel for the accused'."),

 ("c5_08", "vo", [N("They pushed her to call it a dream.")], "Two-shot, bubble basically: Just a dream, surely?"),
 ("c5_09", "voiced", [M("It was no dream, for I was as wide awake as I ever was.")], "Mary close-up, voiced."),
 ("c5_11", "voiced", [M("I am not going to say that, for I am not going to lie.")], "Mary close-up angry, voiced."),
 ("c5_13", "voiced", [M("No, sir, I'm not. I was never that way before, and am not now.")], "Mary arms crossed, voiced (answer about superstition)."),
 ("h13", "card", [N("She did not budge.")], "Black card."),
 ("c5_15", "vo", [N("The jury was out one hour and ten minutes.")], "Clock, 1 HR 10 MIN."),
 ("c5_16", "vo", [N("Guilty. Murder in the first degree.")], "GUILTY stamp."),
 ("c5_17", "vo", [N("With the jury's recommendation, that meant prison for life.")], "LIFE stamp."),
 ("h17", "vo", [N("The paper admitted the evidence was entirely circumstantial.")], "Newspaper, highlighted line."),
 ("h18", "mascot", [N("So the ghost got her day in court, thanks to the defense. Follow for the final part.")], "Host CTA, FOLLOW FOR THE FINAL PART.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.05; _j.dump(_d, open('script_short.json','w'), indent=1)
