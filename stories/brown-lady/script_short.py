"""Short: The Brown Lady of Raynham Hall (1936 photo). The photo is redrawn as a cartoon, never reproduced. Sources fetched 2026-12-17 in sources.md."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16, "shira": 12, "provand": 13}, [
 ("b01", "vo", [N("The most famous ghost photo ever taken happened by accident. Two men were just there to shoot a staircase.")], "Staircase, camera on tripod, faint figure, FAMOUS GHOST PHOTO?", {"mood": "mystery"}),
 ("b02", "vo", [N("It started at Raynham Hall, in Norfolk, England. September 1936.")], "Country house reveal, caption.", {"min": 2.4}),
 ("b03", "vo", [N("Hubert Provand and Indre Shira were shooting for Country Life magazine.")], "Two photographers with labels, COUNTRY LIFE sign."),
 ("b05", "vo", [N("Shira said he saw a veiled form coming slowly down the stairs.")], "Shira looks up, pale glow on stairs.", {"mood": "tense"}),
 ("b06", "voiced", [("shira", "Quick, quick, there's something.")], "Shira close, voiced, pointing."),
 ("b07", "vo", [N("Flash.")], "White flash.", {"min": 1.2}),
 ("b08", "voiced", [("provand", "What's all the excitement about?")], "Provand from under the camera cloth, voiced."),
 ("b09", "vo", [N("But when the negative was developed, there was a pale figure on the stairs.")], "Darkroom print, figure on stairs."),
 ("b10", "vo", [N("The story goes it's the Brown Lady. Dorothy Walpole, sister of Robert Walpole.")], "Portrait of a lady in brown, label.", {"mood": "mystery"}),
 ("b11", "vo", [N("Legend says her husband, Lord Townshend, locked her away in this house.")], "Locked door, Townshend generic with label."),
 ("b12", "vo", [N("Guests claimed to see her as early as 1835. In 1836, one was said to fire a pistol at her.")], "1835 box, guest with pistol, ghost on landing."),
 ("b14", "vo", [N("Skeptics weren't sold. Some point to signs of a double exposure.")], "Photo with two overlapping staircases, DOUBLE EXPOSURE?"),
 ("b15", "vo", [N("In 1986, a magician restaged it with a man in a bedsheet.")], "Man in sheet on stairs, 1986."),
 ("b16", "vo", [N("But ghost hunter Harry Price called the negative entirely innocent of any faking.")], "Price with label holding negative, quote."),
 ("b17", "card", [N("90 years later, nobody agrees.")], "Black card."),
 ("b18", "mascot", [N("Real or fake? Tell me in the comments, and follow for more haunted history.")], "Host CTA.", {"tail": 0.8}),
])
import json as _j; _d=_j.load(open('script_short.json')); _d['speed']=1.05; _j.dump(_d, open('script_short.json','w'), indent=1)
