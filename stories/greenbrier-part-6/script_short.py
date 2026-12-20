"""Chapter Short: Greenbrier Ghost, part 6 (cut from the long video's Epilogue). Sources fetched 2026-12-20 in sources.md."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16}, [
 ("h01", "vo", [N("In West Virginia, a state road sign says a ghost helped convict a murderer.")], "Roadside marker, ghost peeking from behind it.", {"mood": "mystery"}),
 ("h02", "vo", [N("It started in Greenbrier County. 1897.")], "Mountains reveal, caption.", {"min": 2.4}),
 ("h03", "vo", [N("A young bride, Zona Heaster Shue, was found dead at the foot of her stairs.")], "Empty farmhouse stairs, snow outside. Nothing shown."),
 ("h04", "vo", [N("Her mother, Mary Jane, said Zona's ghost came to her four nights in a row.")], "Mary Jane's bedroom, ghost Zona, 4 NIGHTS box."),
 ("h05", "vo", [N("And told her that her husband had broken her neck.")], "Ghost Zona pointing, Mary Jane shocked."),
 ("h06", "vo", [N("The body was exhumed. A second exam found the neck was broken.")], "Schoolhouse at night, doctors' notebook."),
 ("h07", "vo", [N("The jury was out an hour and ten minutes.")], "Clock 1 HR 10 MIN."),
 ("h08", "vo", [N("Guilty. Life in prison.")], "GUILTY stamp."),
 ("h09", "vo", [N("Mary Jane never took back her story. She died in 1916.")], "Mary Jane on her porch, old."),
 ("h10", "vo", [N("Then, in 1991, the state put up a marker near the town of Smoot.")], "Road scene, marker pops up, 1991 box."),
 ("h11", "card", [N("The only known case in which testimony from a ghost helped convict a murderer.")], "Black card typed with the voice."),
 ("h12", "vo", [N("But the ghost wasn't the only evidence.")], "Courtroom, three evidence boxes."),
 ("h13", "vo", [N("And it was the defense lawyer who questioned her about the ghost, at length.")], "Lawyer leaning on the witness rail, smug."),
 ("h14", "vo", [N("She never wavered.")], "Mary Jane close, determined."),
 ("h15", "mascot", [N("That's the last Greenbrier file. The full story is on the channel. Follow for more haunted history.")], "Host CTA, FOLLOW sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.05; _j.dump(_d, open('script_short.json','w'), indent=1)
