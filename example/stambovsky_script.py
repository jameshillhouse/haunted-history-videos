"""Builds script_long.json, script_reel.json and script.md from one shot list.
Shot tuple: (id, kind, lines, visual_note, extra)
  kind: vo (narration), voiced (character says it), bubble (silent gag box, narrator keeps talking),
        card (black narration card), title (chapter card), silent (no VO), mascot (host aside)
  lines: list of (who, text) or (who, text, say)"""
import json

VOICES = {"N": 16, "helen": 3, "jeff": 13, "cyn": 10, "kid": 9, "rubin": 17, "smith": 12}
NAMES = {"N": "Narrator", "helen": "Helen", "jeff": "Jeffrey", "cyn": "Cynthia", "kid": "Neighbour kid",
         "rubin": "Justice Rubin", "smith": "Justice Smith"}
LAVETA = "One LaVeta Place"
STAM = "Stambovsky"


def n(t, say=None): return ("N", t, say) if say else ("N", t)


LONG = [
    # ---------------- COLD OPEN
    ("o01", "vo", [n("This is 1 LaVeta Place.", "This is " + LAVETA + ".")], "Night. Pull-out reveal of the blue Victorian at the end of the road, river behind, one lit window.", {}),
    ("o02", "vo", [n("An old Victorian at the end of a dead-end street in Nyack, New York.")], "Pan along the street to the house. Post sign: NYACK.", {}),
    ("o03", "vo", [n("In 1991, a New York court looked at this house and wrote one of the strangest sentences in American law.")], "Courthouse exterior, then a gavel close-up punch.", {}),
    ("o04", "card", [n("As a matter of law, the house is haunted.")], "Black card, types on with the voice.", {}),
    ("o05", "vo", [n("Nobody proved a ghost was real.")], "Grey crowd shrugging.", {}),
    ("o06", "vo", [n("The court didn't need to.")], "Judge silhouette at the bench, smug.", {}),
    ("o07", "vo", [n("The owner had already spent years telling the whole country it was.")], "Strobe montage: magazine, newspaper, tour group, the house.", {}),
    ("o08", "vo", [n("So how does a house end up haunted by court order?")], "Push-in on the lit window.", {}),
    ("o09", "vo", [n("Well. It starts with a family who moved into a house nobody else wanted.")], "Daytime. The house looks shabby, a FOR SALE sign leaning.", {}),
    ("ch1", "title", [], "Chapter 1: The House at the End of the Road", {"min": 2.0}),
    # ---------------- CH1
    ("c1_01", "vo", [n("Nyack. The 1960s.")], "Establishing pull-out on the village street. Place caption types: Nyack, 1960s.", {"min": 2.4}),
    ("c1_01b", "vo", [n("Just across the river sits Sleepy Hollow. Yes, the headless horseman one.")], "Pan across the Hudson to a spooky far bank, a tiny horseman silhouette.", {}),
    ("c1_02", "vo", [n("Helen and George Ackley buy an old Victorian right on the Hudson.")], "Helen and George on the front path with boxes. Name labels with arrows.", {}),
    ("c1_03", "vo", [n("It was built around 1900, and at one point it had been a boarding house.")], "Old sign BOARDING HOUSE swings off its hook.", {}),
    ("c1_04", "vo", [n("It needed work. It had room for a big family, and the Ackleys had one.")], "Kids pour out of the station wagon.", {}),
    ("c1_05", "vo", [n("Then the neighbourhood kids came over to say hello.")], "Two grey-faced kids at the fence.", {}),
    ("c1_06", "voiced", [("kid", "You know your house is haunted, right?")], "Close-up of the neighbour kid, white handwriting line.", {}),
    ("c1_07", "vo", [n("The Ackleys did not know that.")], "Helen and George, blank faces, holding a lamp.", {}),
    ("c1_08", "card", [n("They found out anyway.")], "Black card.", {}),
    ("c1_09", "vo", [n("Helen said there were footsteps upstairs when nobody was up there.")], "Night interior. Ceiling, footstep marks pop across it.", {}),
    ("c1_10", "vo", [n("Doors closed on their own.")], "Door close-up, it swings shut. Thud.", {}),
    ("c1_11", "vo", [n("And one ghost seemed to have a very specific job.")], "Faint white outline of a figure in the hallway.", {}),
    ("c1_12", "vo", [n("Every school morning, something shook her daughter Cynthia's bed to wake her up.")], "Cynthia asleep, bed rattling (shake keyframes). Name label.", {}),
    ("c1_13", "vo", [n("Like an alarm clock, except dead.")], "Alarm clock with tiny ghost sheet on it. Silent bubble from clock: BRRRING.", {}),
    ("c1_14", "vo", [n("Then spring break came around.")], "Calendar, a week circled in red.", {}),
    ("c1_15", "vo", [n("So before bed, Cynthia made an announcement to the empty room.")], "Cynthia standing on her bed, addressing the ceiling.", {}),
    ("c1_16", "voiced", [("cyn", "No school tomorrow. I'm sleeping in.")], "Close-up Cynthia, line in white handwriting.", {}),
    ("c1_17", "vo", [n("The next morning, the bed didn't move.")], "Morning light, Cynthia asleep, bed still. Clock reads 10:42.", {}),
    ("c1_18", "card", [n("A ghost that respects the school calendar.")], "Black card.", {}),
    ("c1_19", "vo", [n("According to Helen, the ghosts also left presents.")], "Wrapped box appears on the kitchen table with a pop.", {}),
    ("c1_20", "vo", [n("A pair of tiny silver sugar tongs.")], "Detail punch on the tongs.", {}),
    ("c1_21", "vo", [n("Baby rings for the grandkids. Coins.")], "Rings and coins pop in a row.", {}),
    ("c1_22", "vo", [n("Some of those gifts later disappeared the same way they showed up.")], "The tongs blink out.", {}),
    ("c1_23", "vo", [n("Once, while Helen was painting, she said a man dressed like a Revolutionary War soldier stood and watched her.")], "Helen on a ladder with a roller. Pale figure in a tricorn hat behind her.", {}),
    ("c1_24", "vo", [n("He smiled. He nodded. Then he was gone.")], "The figure nods, then fades out.", {}),
    ("c1_25", "vo", [n("Helen wasn't scared. She thought it was sort of lovely.")], "Helen smiling, paint roller in hand.", {}),
    ("c1_26", "vo", [n("As far as the Ackleys were concerned, the ghosts were friendly.")], "Family dinner, one empty chair pulled out slightly.", {}),
    ("c1_27", "card", [n("Friendly ghosts are still ghosts.")], "Black card.", {"xout": .4}),
    ("ch2", "title", [], "Chapter 2: Ghost, Published", {"min": 2.0}),
    # ---------------- CH2
    ("c2_01", "vo", [n("Most people with a haunted house keep it quiet.")], "Neighbour drawing curtains on a creepy house.", {}),
    ("c2_02", "vo", [n("Helen mailed hers to Reader's Digest.")], "Helen at a typewriter, then dropping an envelope in a mailbox.", {}),
    ("c2_03", "vo", [n("In May 1977 the magazine printed her story.")], "Magazine close-up on a newsstand (generic masthead, no real logo).", {}),
    ("c2_04", "vo", [n("The title was Our Haunted House on the Hudson.")], "Newspaper-style headline shot with the title.", {}),
    ("c2_05", "vo", [n("Back then that magazine landed in millions of homes.")], "Globe, little magazines popping onto the US.", {}),
    ("c2_05b", "vo", [n("It had the shaking bed. It had the gifts. It had the man who watched her paint.")], "Magazine pages flip, little drawings of each story.", {}),
    ("c2_06", "vo", [n("So now the ghosts were national news. Sort of.")], "The ghost in the hallway, holding the magazine, pleased.", {}),
    ("c2_07", "vo", [n("In 1982 she wrote about them again, this time for a local paper.")], "Local newspaper on a porch step.", {}),
    ("c2_08", "vo", [n("Later the house made it onto a walking tour of Nyack.")], "Tour group (grey crowd) at the gate, guide with a flag.", {}),
    ("c2_09", "vo", [n("One newspaper described it as a riverfront Victorian, with ghost.")], "Newspaper close-up. Marker swipe on: a riverfront Victorian (with ghost).", {}),
    ("c2_10", "vo", [n("With ghost. In brackets. Like it was a parking space.")], "Listing card: 5 BR, river view, (with ghost).", {}),
    ("c2_11", "vo", [n("In Nyack, people knew about this house.")], "Street of neighbours all turning to look at the house.", {}),
    ("c2_12", "mascot", [n("Okay, quick pause.")], "Hard cut: host mascot huge in frame on a plain wall.", {}),
    ("c2_13", "mascot", [n("Helen told the town. She told a national magazine.")], "Mascot counting on stick fingers.", {}),
    ("c2_14", "mascot", [n("There's one person she didn't tell.")], "Mascot leans in, tired eyes.", {}),
    ("c2_15", "mascot", [n("And he's about to sign a contract.")], "Mascot points off-frame. Hard cut back.", {"xout": .4}),
    ("ch3", "title", [], "Chapter 3: The Buyer from the City", {"min": 2.0}),
    # ---------------- CH3
    ("c3_01", "vo", [n("1989. Helen decides to sell.")], "FOR SALE sign hammered into the lawn.", {}),
    ("c3_02", "vo", [n("Meet Jeffrey Stambovsky.", "Meet Jeffrey " + STAM + ".")], "Spotlight intro, name label types: Jeffrey Stambovsky.", {}),
    ("c3_03", "vo", [n("He lives in New York City, and he's shopping for a house up the river.")], "Jeffrey on a city street, skyline behind, holding listings.", {}),
    ("c3_04", "vo", [n("He has never heard a single Nyack ghost story.")], "Thought cloud over Jeffrey: a sunny house, a dog. No ghosts.", {}),
    ("c3_05", "vo", [n("He and his wife Patrice go see 1 LaVeta Place.", "He and his wife Patrice go see " + LAVETA + ".")], "Jeffrey and Patrice walk up the path. Labels.", {}),
    ("c3_06", "bubble", [n("The tour goes great.")], "Seller's agent (generic, plaque SELLER'S AGENT) in the hall. Silent bubble: Great light! Very quiet!", {}),
    ("c3_07", "vo", [n("Nobody brings up the ghosts.")], "Ghost peeking from behind a doorframe, finger to lips.", {}),
    ("c3_08", "vo", [n("He agrees to pay $650,000.")], "Price box pops: $650,000.", {}),
    ("c3_09", "vo", [n("He puts down $32,500.")], "Cash stack slides across a desk. Price box: $32,500.", {}),
    ("c3_10", "vo", [n("Closing is set for October 2, 1989.", "Closing is set for October second, nineteen eighty nine.")], "Desk calendar, Oct 2 circled red.", {}),
    ("c3_11", "vo", [n("He does this properly. He gets an inspection.")], "Inspector with a clipboard and flashlight.", {}),
    ("c3_12", "bubble", [n("The roof is fine. The pipes are fine.")], "Inspector's bubble: Roof OK! Pipes OK! Ghost waving behind him.", {}),
    ("c3_13", "vo", [n("He has the title checked too.")], "Document close-up stamped CLEAR.", {}),
    ("c3_14", "vo", [n("Neither report says anything about ghosts.")], "Two reports side by side, green checks.", {}),
    ("c3_15", "vo", [n("Because there isn't a box for that.")], "Checklist close-up: ROOF, PLUMBING, WIRING... no GHOSTS line.", {}),
    ("c3_16", "vo", [n("Then he hears what half of Nyack already knew.")], "Jeffrey at a cafe counter, locals whispering.", {}),
    ("c3_17", "vo", [n("One version of the story says a local architect broke the news.")], "Man in glasses and bow tie leaning in. Plaque: LOCAL ARCHITECT.", {}),
    ("c3_18", "voiced", [("jeff", "I'm sorry. The house is what?")], "Close-up Jeffrey, shocked.", {}),
    ("c3_19", "vo", [n("Now the paperwork had a ghost in it.")], "Contract close-up, a little ghost doodle appears in the margin.", {}),
    ("c3_20", "vo", [n("Jeffrey wanted out of the deal, and he wanted his deposit back.")], "Jeffrey reaching for the cash stack, it slides away.", {}),
    ("c3_20b", "vo", [n("A reputation like that doesn't wash off. Whoever owns the house next has to sell it to somebody too.")], "Jeffrey imagining himself old, holding a FOR SALE sign, ghost on his shoulder.", {}),
    ("c3_21", "bubble", [n("Helen's side saw it differently. Basically, a deal is a deal.")], "Helen with arms crossed. Bubble: basically: A deal's a deal!", {}),
    ("c3_22", "vo", [n("She also said her broker had warned him about the ghosts before closing.")], "Split screen with jagged divider: agent on phone / Jeffrey.", {}),
    ("c3_23", "vo", [n("Jeffrey said nobody told him until it was too late.")], "Jeffrey alone, shaking his head.", {}),
    ("c3_24", "card", [n("So he sued.")], "Black card.", {"xout": .4}),
    ("ch4", "title", [], "Chapter 4: Buyer Beware", {"min": 2.0}),
    # ---------------- CH4
    ("c4_01", "vo", [n("Here's the problem. New York already had a rule for this.")], "Info backdrop. Big law book.", {}),
    ("c4_02", "vo", [n("Caveat emptor. Latin for buyer beware.")], "Sign pops: CAVEAT EMPTOR, subtitle: buyer beware.", {}),
    ("c4_03", "vo", [n("In simple terms, when you buy a house, finding its problems is your job.")], "Infographic: magnifying glass on BUYER, seller shrugging.", {}),
    ("c4_04", "vo", [n("The seller doesn't have to point them out.")], "Seller whistling, hands behind back.", {}),
    ("c4_05", "vo", [n("Cracked foundation? You should have looked.")], "Crack zips across a basement wall.", {}),
    ("c4_06", "vo", [n("A ghost?")], "Ghost pops up, waves.", {}),
    ("c4_07", "vo", [n("Well. You should have asked the neighbourhood kids, apparently.")], "Callback: the neighbour kids at the fence, nodding.", {}),
    ("c4_08", "vo", [n("In April 1990, the trial court threw out his case.")], "Courtroom. Gavel slam. Document stamped DISMISSED.", {}),
    ("c4_08b", "vo", [n("His complaint was basically asking a judge to take ghosts seriously.")], "Judge peering over glasses at a complaint with a ghost doodle.", {}),
    ("c4_09", "vo", [n("Justice Edward Lehner said the buyer had no remedy, and he sounded reluctant about it.")], "Judge at the bench, sad face. Name plaque: JUSTICE LEHNER.", {}),
    ("c4_10", "vo", [n("Meanwhile Helen's side wanted Jeffrey to go ahead and buy the house anyway.")], "Helen pushing the contract and a pen toward Jeffrey.", {}),
    ("c4_11", "vo", [n("So he appealed.")], "Jeffrey marching up courthouse steps.", {}),
    ("c4_12", "card", [n("Five judges were about to rule on a ghost.")], "Black card.", {"xout": .4}),
    ("ch5", "title", [], "Chapter 5: Legally Haunted", {"min": 2.0}),
    # ---------------- CH5
    ("c5_01", "vo", [n("The Appellate Division, First Department. Manhattan, 1991.")], "Pull-out reveal of the courthouse. Place caption: Manhattan, 1991.", {}),
    ("c5_02", "vo", [n("Justice Israel Rubin wrote for the majority.")], "Spotlight intro on Rubin in robes. Label types.", {}),
    ("c5_03", "vo", [n("And you can tell he had fun with it.")], "Rubin at his desk, grin, quill pen.", {}),
    ("c5_04", "vo", [n("His logic went like this.")], "Info backdrop.", {}),
    ("c5_05", "vo", [n("Helen told Reader's Digest the house was haunted.")], "Box 1 pops: MAGAZINE.", {}),
    ("c5_06", "vo", [n("She told the local paper. She put it on a walking tour.")], "Boxes 2 and 3 pop: NEWSPAPER, WALKING TOUR.", {}),
    ("c5_07", "vo", [n("So she couldn't turn around in court and say it wasn't.")], "Arrow wipes to a red box: CAN'T TAKE IT BACK.", {}),
    ("c5_07b", "vo", [n("He added that a buyer from New York City couldn't be expected to know Nyack folklore.")], "Jeffrey with a city map, Nyack a blank spot labelled ???.", {}),
    ("c5_08", "voiced", [("rubin", "As a matter of law, the house is haunted.")], "Close-up Rubin reading from the opinion. Big set piece.", {}),
    ("c5_09", "silent", [], "Detail punch: rubber stamp slams HAUNTED onto the deed. Thud.", {"min": 1.8}),
    ("c5_10", "vo", [n("Then he pointed at the contract.")], "Contract close-up.", {}),
    ("c5_11", "vo", [n("Helen had promised to hand over the house vacant.")], "Marker swipe on the word VACANT.", {}),
    ("c5_12", "vo", [n("By her own published account, it was not.")], "Pull out: three ghosts waving from the windows.", {}),
    ("c5_13", "vo", [n("He also took on the buyer beware rule.")], "CAVEAT EMPTOR sign from chapter 4.", {}),
    ("c5_14", "vo", [n("A careful buyer can find a leaky roof.")], "Inspector on the roof, thumbs up.", {}),
    ("c5_15", "vo", [n("But no inspection on earth finds a ghost.")], "Inspector checks under a bed. Silent bubble: All clear! Ghost on the bed behind him.", {}),
    ("c5_16", "vo", [n("Expecting the buyer to catch one was, in his words,")], "Rubin writing.", {}),
    ("c5_17", "voiced", [("rubin", "a hobgoblin which should be exorcised.")], "Close-up Rubin, smug.", {}),
    ("c5_18", "vo", [n("In plain English, the old rule didn't fit this case, so it didn't apply.")], "CAVEAT EMPTOR sign cracks in half.", {}),
    ("c5_18b", "vo", [n("The broker got off the hook, though. The court said the seller's agent had no duty to bring it up.")], "Agent exhaling, wiping sweat.", {}),
    ("c5_18c", "vo", [n("That duty landed on Helen, the person who had been doing all the talking.")], "Spotlight swings onto Helen holding her magazine.", {}),
    ("c5_19", "vo", [n("Not everybody on the bench agreed.")], "Five judges in a row; two frowning.", {}),
    ("c5_20", "vo", [n("Justice Smith wrote the dissent.")], "Spotlight on Smith. Label types.", {}),
    ("c5_21", "vo", [n("Two adults with lawyers signed a contract. If a court is going to undo it, he wrote,")], "Smith tapping the contract.", {}),
    ("c5_22", "voiced", [("smith", "it should be for a reason more substantive than a poltergeist.")], "Close-up Smith, unimpressed.", {}),
    ("c5_23", "card", [n("Fair point. Also very funny.")], "Black card.", {}),
    ("c5_24", "vo", [n("The vote was three to two.")], "Stat card: 3 TO 2.", {}),
    ("c5_25", "vo", [n("On July 18, 1991, Jeffrey got the right to fight to undo the sale.", "On July eighteenth, nineteen ninety one, Jeffrey got the right to fight to undo the sale.")], "Jeffrey on the courthouse steps, fist pump. Calendar flips to July 18.", {}),
    ("c5_26", "vo", [n("Lawyers still call it the Ghostbusters ruling, because the opinion actually references the movie.")], "Law students in a lecture hall laughing. Board: STAMBOVSKY v. ACKLEY.", {}),
    ("c5_27", "vo", [n("And the $32,500? Honestly, the accounts don't agree on what happened to it.")], "The cash stack floats, question marks pop.", {"xout": .4}),
    ("ch6", "title", [], "Epilogue: Who Keeps the Ghosts?", {"min": 2.0}),
    # ---------------- EPILOGUE / BOOKEND
    ("e01", "vo", [n("Helen sold the house to somebody else.")], "SOLD sticker slaps on the sign.", {}),
    ("e02", "vo", [n("At one point the Amazing Kreskin, the famous mentalist, had been interested in buying it.")], "Kreskin (generic cast, plaque MENTALIST) at the gate, hand to temple.", {}),
    ("e02b", "vo", [n("He reportedly wanted a place to keep his collection of paranormal memorabilia.")], "Crystal ball, tarot cards and a ouija-free spirit board pop onto shelves.", {}),
    ("e03", "vo", [n("In 1991 Helen moved to Florida.")], "Helen with suitcases under a palm tree. Place caption: Florida, 1991.", {}),
    ("e04", "vo", [n("She was reportedly heard saying she was taking the ghosts with her.")], "Close-up of her suitcase. It wiggles.", {}),
    ("e05", "vo", [n("Maybe she did.")], "Suitcase lid lifts a crack, two glowing eyes.", {}),
    ("e06", "vo", [n("Later owners say they've never seen a thing.")], "New family in the living room, calm.", {}),
    ("e06b", "vo", [n("No shaking beds. No sugar tongs.")], "Still bed. Empty kitchen table.", {}),
    ("e07", "silent", [], "Flashback montage, 0.8 s each: shaking bed, sugar tongs, magazine, Rubin's stamp, Smith's frown.", {"min": 4.0}),
    ("e08", "vo", [n("Which makes sense, if you think about it.")], "Empty hallway, daylight.", {}),
    ("e09", "vo", [n("These ghosts always did know when to take a break.")], "Callback: Cynthia's still bed, spring-break calendar.", {}),
    ("e10", "vo", [n("Legally, that ruling only counted against Helen. The nickname stuck anyway.")], "The house at dusk, tour group back at the gate.", {}),
    ("e11", "mascot", [n("So if you ever buy an old house, ask the neighbours first. Especially the kids.")], "Host mascot, then cut to the neighbour kids at the fence waving.", {"tail": .8}),
    ("end", "silent", [], "End card: Subscribe (brush script on black), outro music.", {"min": 12.0}),
]

REEL = [
    ("r01", "vo", [n("A New York court once ruled this house is haunted.")], "HOOK. House at night, text on screen: LEGALLY HAUNTED.", {}),
    ("r02", "vo", [n("Not a rumour. A ruling.")], "Gavel slam over the house.", {}),
    ("r03", "vo", [n("Nyack, New York. 1989.")], "Place caption reveal.", {"min": 1.6}),
    ("r04", "vo", [n("Jeffrey Stambovsky puts $32,500 down on an old Victorian.", "Jeffrey " + STAM + " puts thirty two thousand five hundred dollars down on an old Victorian.")], "Jeffrey + price box $32,500.", {}),
    ("r05", "vo", [n("Then he learns the whole town thinks it's haunted.")], "Locals whispering, Jeffrey shocked.", {}),
    ("r06", "vo", [n("Because the owner, Helen Ackley, told them. She also told Reader's Digest.")], "Helen with magazine, label.", {}),
    ("r07", "vo", [n("He sues to get out of the deal.")], "Jeffrey on courthouse steps.", {}),
    ("r08", "card", [n("He loses.")], "Black card, under 1 s.", {}),
    ("r09", "vo", [n("So he appeals.")], "Jeffrey marching back up the steps.", {}),
    ("r10", "vo", [n("1991. Justice Israel Rubin writes the opinion.")], "Rubin spotlight, label.", {}),
    ("r11", "vo", [n("She told the world the house was haunted, so she can't deny it now.")], "Three boxes stack vertically with a downward arrow.", {}),
    ("r12", "voiced", [("rubin", "As a matter of law, the house is haunted.")], "Rubin close-up, then HAUNTED stamp.", {}),
    ("r13", "vo", [n("One judge wasn't having it.")], "Smith frowning.", {}),
    ("r14", "voiced", [("smith", "It should be for a reason more substantive than a poltergeist.")], "Smith close-up.", {}),
    ("r15", "vo", [n("Three to two. The buyer gets his shot at undoing the sale.")], "Stat card 3 TO 2.", {}),
    ("r16", "vo", [n("Helen moved to Florida and reportedly said she was taking the ghosts with her.")], "Suitcase wiggles under a palm tree.", {}),
    ("r17", "vo", [n("The next owners? Never saw a thing.")], "Calm new family, ghost-free.", {}),
    ("r18", "mascot", [n("Follow for more horror stories that ended up in court.")], "CTA: host mascot points up at the follow button area.", {"tail": .8}),
]


FIX = {}


def fix(t):
    import re
    return re.sub(r"[A-Za-z]+", lambda m: FIX.get(m.group(0), m.group(0)), t)


def to_json(rows):
    shots = []
    for sid, kind, lines, note, ex in rows:
        s = {"id": sid, "kind": kind, "note": note}
        vo = []
        for ln in lines:
            d = {"text": ln[1]}
            if ln[0] != "N": d["who"] = ln[0]
            if len(ln) > 2: d["say"] = ln[2]
            elif fix(ln[1]) != ln[1]: d["say"] = fix(ln[1])
            vo.append(d)
        if vo: s["vo"] = vo
        s.update(ex)
        shots.append(s)
    return {"voices": VOICES, "gap": [0.35, 0.75], "shots": shots}


def words(rows): return sum(len(ln[1].split()) for _, _, lines, _, _ in rows for ln in lines)


def md(rows, title):
    out, ch = [f"## {title}\n"], None
    for sid, kind, lines, note, ex in rows:
        if kind == "title":
            out.append(f"\n### {note}\n"); continue
        txt = " ".join(ln[1] for ln in lines)
        who = NAMES[lines[0][0]] if lines else ""
        tag = {"vo": "", "card": "[black card] ", "voiced": f"[{who}, voiced] ", "bubble": "[narration + silent gag box] ",
               "silent": "[no voice] ", "mascot": "[host mascot] "}[kind]
        out.append(f"{sid}. {tag}{txt}  \n    _Picture: {note}_\n")
    return "\n".join(out)


if __name__ == "__main__":
    json.dump(to_json(LONG), open("script_long.json", "w"), indent=1)
    json.dump(to_json(REEL), open("script_reel.json", "w"), indent=1)
    wl, wr = words(LONG), words(REEL)
    silent = sum(ex.get("min", 0) for _, k, _, _, ex in LONG if k in ("title", "silent"))
    print(f"long: {len(LONG)} shots, {wl} words ~ {wl / 145 * 60 / 60:.1f} min VO + {silent:.0f}s silent")
    print(f"reel: {len(REEL)} shots, {wr} words ~ {wr / 145 * 60:.0f}s")
    open("script.md", "w").write(
        "# The Legally Haunted House (Stambovsky v. Ackley)\n\n"
        + md(LONG, "YouTube long-form (16:9)") + "\n\n" + md(REEL, "Reel cut (9:16), from Chapters 3 to 5"))
