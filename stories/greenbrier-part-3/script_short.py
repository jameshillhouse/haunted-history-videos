"""Chapter Short: Greenbrier Ghost, part 3 (cut from Chapter 3 'Four Nights' of the long video). Sources fetched 2026-12-15 in sources.md."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "mary": 9}, [
 ("h01", "vo", [N("A mother said her murdered daughter came back four nights in a row, and named her killer.")], "Mary Jane in bed, ghost Zona glows in.", {"mood": "mystery"}),
 ("h02", "vo", [N("It started in Greenbrier County, West Virginia. Early 1897.")], "Snowy farmhouse reveal, caption.", {"min": 2.4}),
 ("h03", "vo", [N("After Zona was buried, her mother, Mary Jane Heaster, started praying.")], "Mary Jane kneeling by bed, label."),
 ("c3_02", "vo", [N("She prayed Zona would come back and tell her what happened.")], "Thought cloud with Zona."),
 ("c3_05", "vo", [N("According to Mary Jane, she did. Four times. Four nights.")], "Four moons, NIGHT 1-4."),
 ("h06", "voiced", [("mary", "It was no dream, for I was as wide awake as I ever was.")], "Close on Mary Jane, her 1897 testimony."),
 ("h07", "vo", [N("The ghost talked about supper. Butter, apple butter, jellies. No meat.")], "Supper table items pop, NO MEAT."),
 ("c3_08", "vo", [N("Shue was angry, the ghost said. And he broke her neck.")], "Shadow on wall, plate falls. No violence shown.", {"mood": "tense"}),
 ("c3_08b", "vo", [N("Mary Jane had never seen their house, she said. Yet she found it just as Zona described.")], "Mary Jane in the house, faint ghost outline."),
 ("c3_10", "vo", [N("She took her story to the county prosecutor, John Alfred Preston.")], "Town, Preston label.", {"mood": "mystery"}),
 ("h11", "vo", [N("Did he believe in ghosts? Nobody knows.")], "Preston at desk, chin, big question mark."),
 ("c3_12", "vo", [N("But people were already talking about how strangely Shue had acted at the wake.")], "Town crowd whispering bubble."),
 ("h13", "vo", [N("Weeks later, Zona was dug up and examined in a one-room schoolhouse.")], "Schoolhouse with lit windows, label."),
 ("h14", "vo", [N("One 1897 paper said the exam was ordered over Shue's own suspicious talk.")], "Newspaper MONROE WATCHMAN, highlight."),
 ("h15", "card", [N("No ghost in that version.")], "Black card."),
 ("h16", "mascot", [N("What the doctors found is part 4. Follow so you don't miss it.")], "Host CTA, FOLLOW FOR PART 4.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.05; _j.dump(_d, open('script_short.json','w'), indent=1)
