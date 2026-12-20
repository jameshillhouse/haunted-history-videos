"""Short: The Enfield poltergeist (1977-1979), Legend. Sources fetched 2026-12-20 in sources.md. The children are shown small and are never harmed."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16}, [
 ("h01", "vo", [N("Britain's most famous poltergeist has a twist. The lead investigator caught some of it being faked.")], "House at night, a chair hovering, tape recorder with a red light.", {"mood": "mystery"}),
 ("h02", "vo", [N("It started in Enfield, North London. 1977.")], "Street of terraced houses, caption.", {"min": 2.4}),
 ("h03", "vo", [N("284 Green Street. The home of Peggy Hodgson and her daughters.")], "House front, number plate 284, Peggy label."),
 ("h04", "vo", [N("The girls said they heard knocking, and saw a chest of drawers slide across the floor.")], "Bedroom, knock marks, drawers sliding."),
 ("h05", "vo", [N("Then came claims of furniture moving, and even levitations.")], "Chair and lamp floating."),
 ("h06", "vo", [N("The story was all over the papers.")], "Newspaper stack, HAUNTED HOUSE headline."),
 ("h07", "vo", [N("The Society for Psychical Research sent Maurice Grosse, and the author Guy Lyon Playfair.")], "Two investigators with labels, tape recorder."),
 ("h08", "vo", [N("Investigators logged hundreds of incidents.")], "Notebook pages flying, HUNDREDS box."),
 ("h09", "vo", [N("And one of the girls began speaking in a deep, gruff voice. The spirit's voice, people said.")], "Microphone, sound waves in a dark room."),
 ("h10", "vo", [N("Skeptics had another explanation.")], "Skeptic with arms crossed."),
 ("h11", "vo", [N("And Grosse himself caught the sisters faking some events, when they didn't know they were being recorded.")], "Tape recorder, red light, FAKED stamp."),
 ("h12", "card", [N("Some events. Not all, Grosse said.")], "Black card."),
 ("h13", "vo", [N("He still believed the rest was real. Playfair wrote a whole book about it in 1980.")], "Book cover THIS HOUSE IS HAUNTED, 1980 box."),
 ("h14", "vo", [N("Eventually, the activity faded. Today the house is a private home, and it's not open for tours.")], "House by day, NO TOURS sign."),
 ("h15", "mascot", [N("Real poltergeist, or the world's best prank? Tell me below. And follow for more haunted history.")], "Host CTA, FOLLOW sign.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.05; _j.dump(_d, open('script_short.json','w'), indent=1)
