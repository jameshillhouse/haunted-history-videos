"""Chapter Short 'Nyack, part 2: the buyer's side' (cut from Chapter 3-4 of the long video). python3 script_ch3.py -> script_ch3.json"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_ch3.json', {"N": 16, "jeff": 13}, [
 ("p01", "vo", [N("He checked the roof, the pipes and the title.")], "Hook: inspection checklist all green.", {"mood": "mystery"}),
 ("p02", "vo", [N("Nobody checked for ghosts.")], "GHOSTS? line pops on the checklist."),
 ("p03", "vo", [N("Nyack, New York. 1989.")], "Place caption reveal of the house.", {"min": 1.8}),
 ("p04", "vo", [N("Jeffrey Stambovsky lives in New York City.")], "Spotlight intro, name label."),
 ("p05", "vo", [N("He's never heard a single Nyack ghost story.")], "Thought cloud: sunny house."),
 ("p06", "vo", [N("He agrees to pay $650,000 for an old Victorian on the Hudson.", "He agrees to pay six hundred fifty thousand dollars for an old Victorian on the Hudson.")], "Price box $650,000."),
 ("p07", "vo", [N("And he puts $32,500 down.", "And he puts thirty two thousand five hundred dollars down.")], "Cash slides across the desk, $32,500 DOWN."),
 ("p08", "bubble", [N("The inspection comes back fine.")], "Inspector bubble: Roof OK! Pipes OK! Ghost waves behind."),
 ("p09", "vo", [N("The title comes back clear.")], "Title report stamped CLEAR."),
 ("p10", "vo", [N("Then he learns the seller had been telling people for years that the house is haunted.")], "Cafe counter, locals whisper.", {"mood": "tense"}),
 ("p11", "vo", [N("Reader's Digest. The local paper. A walking tour.")], "Three boxes pop on each word."),
 ("p12", "voiced", [("jeff", "I'm sorry. The house is what?")], "Jeffrey close-up, shocked."),
 ("p13", "vo", [N("Her side said the broker had warned him, and he joked about calling the Ghostbusters.")], "Split screen phone call: agent / Jeffrey."),
 ("p14", "vo", [N("Jeffrey said nobody told him.")], "Jeffrey close-up, shrugging."),
 ("p15", "vo", [N("He wanted out, and he wanted his $32,500 back.", "He wanted out, and he wanted his thirty two thousand five hundred dollars back.")], "Cash stack slides away."),
 ("p16", "card", [N("So he sued.")], "Black card, under 1 s."),
 ("p17", "vo", [N("In April 1990, the trial court threw out his case.")], "Courtroom, DISMISSED stamp, caption April 1990."),
 ("p18", "mascot", [N("Part 3: a court has to rule on a ghost. Follow so you don't miss it.")], "Host CTA, FOLLOW sign.", {"tail": 0.8, "mood": "warm"}),
])
