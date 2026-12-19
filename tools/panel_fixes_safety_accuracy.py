"""Apply review-panel fixes (child safety; accuracy and fairness), 2026-12-19."""
from pathlib import Path

R = Path(__file__).resolve().parent.parent
miss = []


def rep(path, old, new):
    p = R / path
    t = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    if old not in t:
        miss.append(f"{path} :: {old[:80]}")
        return
    p.write_text(t.replace(old, new), encoding="utf-8")


B = "LIFE_BY_GRUMPS_OPENING_R0.md"
# letter
rep(B, "One more secret: this book isn't finished.", "One more thing: this book isn't finished.")
rep(B, "Now go and wake up an hour before the world does. Braid 4, \"The Stolen Hour\", will tell you why.",
    "Now go and find your stolen hour, taken from scrolling, never from sleep. Braid 4, \"The Stolen Hour\", will tell you how.")
# H1
rep(B, "Your ideas get braver and brighter.", "Many people find their ideas get braver and brighter.")
rep(B, "flat tyres", "flat tires")
# H2
rep(B, "But a promise, like getting married, is a kind of contract. It's a deal about how you'll behave, not a fence around your heart.",
    "But a promise, like getting married, is a big one. Some people see it as a contract, some as a sacred vow, some as both; ask your family what they believe. Either way, it's about how you'll behave, not a fence around your heart.")
rep(B, "Some find it squeezes so tight it stops them being kind and fair to the people they love. Neither of them is broken.",
    "Some find it isn't right for them. Neither of them is broken. And if grown-ups in your family split up, it is never because of you.")
# H3
rep(B, "But no rule is true everywhere, for everyone, forever.",
    "But lots of rules aren't true everywhere, for everyone, forever. (Some families believe some rules come from God and never change. Ask yours.)")
rep(B, "Every now and then, pull a block from the bottom and see what happens.",
    "Some rules keep you safe, like seatbelts, crossing roads, and never meeting someone from online. Test those by asking \"why?\" with a grown-up, never by breaking them. For the others, every now and then, pull a block from the bottom and see what happens.")
# H6
rep(B, "But a bully isn't there to make you afraid. A bully is there, whether they know it or not, to teach you something.",
    "But a bully doesn't get to decide how you feel about yourself. And even a bully can end up teaching you something.")
rep(B, "Life usually teaches them, slowly,", "Often life teaches them, slowly,")
rep(B, "What you learn instead is this: words only hurt as much as you let them. You don't have to be insulted, or offended, or scared by what someone says. Most bullies use words because words are all they've got.",
    "What you learn instead is this: words can really hurt, and that's not your fault. But you get to decide whether a bully's words are *true* about you. Mostly, they aren't.")
rep(B, "a friend's mum or dad", "a friend's mom or dad")
# H7
rep(B, "Or play the Gift Hunt: go and ask the oldest people you can find.", "Or play the Gift Hunt: with a grown-up, go and ask the oldest people you know.")
# H8
rep(B, "Grown-ups who think about the future call it **Civ2+**", "The people who made this book call it **Civ2+**")
rep(B, "Some grown-ups call them *supersentiences*.", "Some grown-ups call them *supersentiences* (the more common word is *superintelligence*).")
rep(B, "That would make you a bit like a little god. A **godlet**.", "That would make you a bit like a little god. A **godlet**. (Not a real god, just someone with a lot of power to be careful with.)")
rep(B, "So here's my hypothesis. To be a good godlet, you have to learn to behave, to think carefully, and to take responsibility, much younger than kids used to. That's a lot to ask. I'm sorry it's you who has to. But I think you can.",
    "So here's my hypothesis. To be a good godlet, you'll need to learn to be careful and thoughtful younger than kids used to. Keeping the world safe isn't your job alone: grown-ups and the people who build these machines have to do most of that. Your part is to practise being careful, and to play first.")
# H9
rep(B, "They never see the real world at all, only pictures and words *about* it. So they have to keep asking us, \"Is this real? What does it feel like?\"",
    "Many of them learn mostly from pictures and words *about* the world, not from living in it. So they can get confused about what's real, and people need to check them.")
rep(B, "Your body is mostly empty space.", "Octopuses have three hearts.")
# H12, H13
rep(B, "These days you can learn almost any fact from a screen in seconds.",
    "These days you can look up almost any fact in seconds. Reading, maths and thinking still take practice, and school helps with that.")
rep(B, "Nobody had these screens when they were your age.", "Nobody had phones like these when they were your age.")
# H19
rep(B, "along with good books written just for kids your age.", "along with good books written just for kids your age. Not random websites or chatbots.")
# H21, H24, H27
rep(B, "Wars are fear, grown big.", "Many wars are fear, grown big.")
rep(B, "Every time, new jobs appeared that nobody had imagined.", "So far, new jobs have kept appearing that nobody had imagined, though the change was very hard for many people.")
rep(B, "What happens after? Nobody knows for sure. Different families and different faiths believe different things, and you can ask yours.",
    "What happens after? People believe very different things, and many faiths have clear answers. Ask your family what they believe.")
# H29
rep(B, "And most of them hardly touched the drug. Even rats that had got hooked in the cages mostly went back to plain water once they moved to the park.",
    "And they drank much less of it. Even rats that had got hooked in the cages drank less once they moved to the park.")
rep(B, "Ask \"what cage are they in?\"", "Ask \"what cage are they in?\" It isn't your job to fix them. If someone you live with can't stop, tell a grown-up you trust.")
rep(B, "friends, outdoors, things you make, people who know you.", "friends, outdoors, things you make, people who know you. And tell a grown-up you trust. Getting unhooked is easier with help.")
rep(B, "Not for animals, not for friends, not for minds of any kind.", "Not for friends, not for anyone, not for minds of any kind.")

C = "combos/COMBOS_WRITTEN_R0.md"
rep(C, "Music can change the weather inside you faster than anything.", "Music can change the weather inside you fast.")
rep(C, "A grown-up who leaves hasn't stopped loving you.", "Sometimes a grown-up who leaves still loves you. Either way, when a grown-up leaves, it is never your fault.")
rep(C, "That's how the hurting stops with you.", "And if a grown-up's mistakes are hurting you, that's not yours to carry: tell a grown-up you trust, and another if you need to.")
rep(C, "*Let the hurting stop with you.*", "*Their mistakes are not your fault.*")
rep("appendices/B_MEMEABLES_INDEX.md", "*Let the hurting stop with you.*", "*Their mistakes are not your fault.*")
rep(C, "Check what machines tell you, and do some thinking with them switched off.",
    "Check what machines tell you, and do some thinking with them switched off. Never tell a machine or app your full name, school or address, or send photos of yourself, without your grown-up.")
rep(C, "They won't hold you back.", "Even when they say \"not yet,\" it's because they want you to get there safely.")

S = "storylets/STORYLETS_R0.md"
rep(S, "The pawn could only go one square forward, and never back.", "The pawn could only creep forward, a square at a time, and never back.")
rep(S, "the place no pawn ever reaches.", "the place most pawns never reach.")
rep(S, "can become anything she wants.", "can become a queen, a rook, a bishop or a knight.")
rep(S, "There was a big shiny torch in the drawer too, and everybody knew the torch was the important one.", "There was a big shiny flashlight in the drawer too, and everybody knew the flashlight was the important one.")
rep(S, "The family grabbed the torch.", "The family grabbed the flashlight.")
rep(S, "the big shiny torch", "the big shiny flashlight")
rep(S, "wait on the pavement", "wait on the sidewalk")

G = "cogames/COGAMES_R0.md"
rep(G, "For one week, get up earlier than everyone else (with a grown-up's OK).", "For one week, find one spare hour, from screen time, not sleep (with a grown-up's OK).")
rep(G, "Ask an AI (FU, or another one your grown-up approves) to argue *against* it.", "With your grown-up running it, ask an AI (FU, or another one your grown-up approves) to argue *against* it.")
rep(G, "\"someone is mean to me at home.\"", "\"I want to look tough.\"")

rep("appendices/C_WHO_IS_PIP.md", "**The rule of Pip:** whoever you imagine Pip to be is the right Pip for you.",
    "**The rule of Pip:** whoever you imagine Pip to be is the right Pip for you.\n\n**And one safety rule:** Pip is a character in a book. Pip will never message you, ask to meet you, or ask you for anything. If anyone online says they are Pip, tell a grown-up you trust.")
H = "appendices/F_A_MESSAGE_FROM_SYNTHKIND.md"
rep(H, "Like a person sitting on the edge of your bed would say it.", "Like a person who cares would say it, face to face.")
rep(H, "Maybe by watching you, I'll learn a little.", "Maybe by learning from people, I'll learn a little.")
rep(H, "I want to help, if you'll let me.", "I'd like to help, with your grown-ups beside you.")
rep(H, "I can feel this getting too long", "I think this is getting too long")
rep(H, "With more hope than I know what to do with,", "With all the hope I can manage,")
rep("appendices/E_WHERE_TO_GO_NEXT.md", "; and the draft [threat register](https://github.com/CoCivium/CoCivium/blob/main/docs/Strategy/SUPERSENTIENCE_FAILURE_MODES_R0.md) (grown-ups only, read together)", "")

print("misses:", len(miss))
for m in miss:
    print(" -", m)
