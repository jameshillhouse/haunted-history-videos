import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16}, [
 ("g01", "vo", [N("In 1991, ghost hunters photographed an empty headstone.")], "Camera on tripod aimed at an empty checkered stone.", {"mood": "mystery"}),
 ("g02", "vo", [N("When it came back, a woman was sitting on it.")], "Same stone, a pale woman fades in."),
 ("g03", "vo", [N("It started in Bachelor's Grove, a tiny cemetery near Chicago.")], "Woods, small cemetery reveal, caption.", {"min": 2.4}),
 ("g04", "vo", [N("Settlers buried their families here in the 1800s.")], "Pioneer family at a grave, sepia.", {"mood": "warm"}),
 ("g05", "vo", [N("Then the old road was chained off, and the place was left alone.")], "Old road with chain and DEAD END sign."),
 ("g06", "vo", [N("Mostly.")], "Beer cans and spray paint appear.", {"min": 1.2}),
 ("g07", "vo", [N("In the 1960s and 70s, vandals toppled headstones and dug up graves.")], "Toppled stones, 1960s-70s box.", {"mood": "tense"}),
 ("g08", "vo", [N("Then came the stories. Locals tell of a farmhouse that appears, then vanishes.")], "Phantom house fades in and out."),
 ("g09", "vo", [N("And a woman in white, holding a baby, on moonlit nights.")], "Moonlit lady with infant.", {"mood": "mystery"}),
 ("g10", "vo", [N("On August 10, 1991, the Ghost Research Society came to investigate.")], "Team arrives, AUG 10 1991 box, label."),
 ("g11", "vo", [N("One member was shooting black and white infrared film.")], "Camera close-up, INFRARED label."),
 ("g12", "vo", [N("The group says nobody was on that stone.")], "Team shrugging at the empty stone."),
 ("g13", "vo", [N("The print showed a woman in an old-fashioned white dress. Parts of her looked see-through.")], "Photo print in hand: pale lady on stone, trees through her."),
 ("g14", "bubble", [N("You can imagine the conversation.")], "Two members staring at the print. Bubble: basically: Who invited her?"),
 ("g15", "vo", [N("The Chicago Sun-Times printed it.")], "Newspaper close-up."),
 ("g16", "vo", [N("Skeptics say it's a real person. The group says nobody there dressed like that.")], "Split: skeptic shrugging / team shaking heads."),
 ("g17", "vo", [N("Either way, people still come looking for her.")], "Visitors with flashlights at the gate.", {"mood": "warm"}),
 ("g18", "mascot", [N("Follow for more haunted history. And don't sit on the headstones.")], "Host CTA.", {"tail": 0.8}),
])
