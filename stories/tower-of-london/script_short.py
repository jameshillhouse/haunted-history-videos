import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16}, [
 ("a01", "vo", [N("Anne Boleyn was queen for less than three years.")], "Anne crowned, spotlight, 3 YEARS box.", {"mood": "mystery"}),
 ("a02", "vo", [N("The story goes, she's haunted the Tower of London for almost five hundred.")], "Tower at night, pale figure on the wall, 500 YEARS box."),
 ("a03", "vo", [N("It started in London, 1536.")], "Tower reveal by day, caption.", {"min": 2.2}),
 ("a04", "vo", [N("Anne was King Henry the Eighth's second wife.")], "Henry and Anne two-shot, labels.", {"mood": "warm"}),
 ("a05", "vo", [N("She gave him a daughter, Elizabeth. He wanted a son.")], "Anne with baby; Henry's thought cloud of a boy."),
 ("a06", "vo", [N("In May 1536, she was charged with adultery, incest and plotting against the king.")], "Charge sheet, MAY 1536.", {"mood": "tense"}),
 ("a07", "vo", [N("Most historians think the charges were made up.")], "Historians with magnifying glass, stamp MADE UP."),
 ("a08", "vo", [N("On May 19, she was executed on Tower Green.")], "Tower Green, empty scaffold at dawn, MAY 19 box, crowd from behind."),
 ("a09", "vo", [N("Not with an axe. Henry had a swordsman brought over from Calais.")], "Axe crossed out, plaque SWORDSMAN FROM CALAIS."),
 ("a10", "vo", [N("She was buried in the Tower's chapel.")], "Chapel at dusk, label."),
 ("a11", "vo", [N("Some say she still leads a silent procession to that chapel.")], "Ghost procession, Anne in front.", {"mood": "mystery"}),
 ("a12", "vo", [N("The strangest is from 1864.")], "1864 box over the Tower at night."),
 ("a13", "vo", [N("A soldier was found collapsed outside the King's House.")], "Soldier on the ground, lamp, label."),
 ("a14", "vo", [N("He said a white figure approached. He challenged it three times.")], "Soldier facing glowing figure, bubble, 3X."),
 ("a15", "vo", [N("He charged with his bayonet, and went straight through it.")], "Soldier charges through the figure."),
 ("a16", "vo", [N("He was court-martialled for neglecting his duty.")], "Court martial, officers frowning.", {"mood": "tense"}),
 ("a17", "vo", [N("But two witnesses in the Bloody Tower backed him up. He was acquitted.")], "Two faces at a window, 2 WITNESSES, ACQUITTED stamp.", {"mood": "triumph"}),
 ("a18", "mascot", [N("Follow for more haunted history. Mind the Tower after dark.")], "Host CTA.", {"tail": 0.8}),
])
