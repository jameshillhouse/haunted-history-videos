import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from mkscript import make
N = lambda t, s=None: ('N', t, s) if s else ('N', t)
make('script_short.json', {"N": 16}, [
 ("d01", "vo", [N("The world's most famous cursed diamond was mailed to a museum.")], "Hook: brown paper parcel, glowing.", {"mood": "mystery"}),
 ("d02", "vo", [N("Shipping and insurance: $145.29.", "Shipping and insurance: a hundred forty five dollars and twenty nine cents.")], "Price box $145.29."),
 ("d03", "vo", [N("It started in India, in the 1600s.")], "Place caption reveal.", {"min": 1.8}),
 ("d04", "vo", [N("A French gem dealer named Tavernier buys a huge blue diamond.")], "Spotlight Tavernier with the gem, label."),
 ("d05", "vo", [N("In 1668, he sells it to King Louis the 14th.", "In sixteen sixty eight, he sells it to King Louis the fourteenth.")], "King with the gem, 1668 box."),
 ("d06", "vo", [N("Legend says Tavernier stole it from a statue's eye, and the curse got him.")], "Statue with one empty eye, ghostly.", {"mood": "tense"}),
 ("d07", "vo", [N("Really, he died peacefully in Russia.")], "Tavernier happy in snow. Stamp MYTH."),
 ("d08", "vo", [N("In 1792, thieves loot the French crown jewels. The diamond vanishes.", "In seventeen ninety two, thieves loot the French crown jewels. The diamond vanishes.")], "Masked thieves run off, 1792."),
 ("d09", "vo", [N("By 1839, a smaller cut of it belongs to Henry Philip Hope. Hence the name.", "By eighteen thirty nine, a smaller cut of it belongs to Henry Philip Hope. Hence the name.")], "Hope with a catalogue, label, 1839."),
 ("d11", "bubble", [N("In 1910, Pierre Cartier shows it to Evalyn Walsh McLean.", "In nineteen ten, Pierre Cartier shows it to Evalyn Walsh McLean.")], "Cartier presents, McLean frowns, bubble: basically: Ugly setting.", {"mood": "warm"}),
 ("d12", "vo", [N("So Cartier resets it and leaves it with her for a weekend.")], "Calendar weekend, diamond on a pillow."),
 ("d13", "vo", [N("She buys it in 1911 for $180,000.", "She buys it in nineteen eleven for a hundred eighty thousand dollars.")], "Price box $180,000."),
 ("d14", "vo", [N("And the curse? Some historians think the sellers helped spread it.")], "Cartier winking, CURSE sign."),
 ("d15", "vo", [N("She believed in it. She wore it anyway.")], "McLean wearing it, grinning."),
 ("d16", "vo", [N("In 1958, Harry Winston donates it to the Smithsonian.", "In nineteen fifty eight, Harry Winston donates it to the Smithsonian.")], "Winston hands parcel to postman, 1958.", {"mood": "mystery"}),
 ("d17", "vo", [N("By registered mail. $145.29, mostly insurance.", "By registered mail. A hundred forty five dollars and twenty nine cents, mostly insurance.")], "Callback: parcel arrives at museum, price box."),
 ("d18", "mascot", [N("Follow for more cursed history.")], "Host CTA.", {"tail": 0.5}),
])
