"""Apply review-panel (reader/editor) fixes, 2026-12-19. Idempotent-ish: warns on misses."""
import re
from pathlib import Path

R = Path(__file__).resolve().parent.parent


def rep(path, old, new, count=1):
    p = R / path
    t = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    if old not in t:
        print("MISS", path, "::", old[:70])
        return
    p.write_text(t.replace(old, new, count if count else -1), encoding="utf-8")


B = "LIFE_BY_GRUMPS_OPENING_R0.md"
rep(B, "[A small bare cage on one side; on the other, an open garden", "![A small bare cage on one side; on the other, an open garden")
rep(B, "Chapter 1 will tell you why.", "Braid 4, \"The Stolen Hour\", will tell you why.")
rep(B, "And be your own boss when you use them (Hypothesis 9).", "And be your own boss when you use them (Braid 8).")
rep(B, "Remember the Gift Hunt, where you ask old people what your gift is?", "There's a game at the back of this book called the Gift Hunt, where you ask old people what your gift is.")
rep(B, "Games are sandboxes (remember Hypothesis 8?).", "Games are sandboxes (more on that in Hypothesis 8).")
rep(B, "Remember Hypothesis 7: some gifts look odd until they're unwrapped.", "You'll see in Hypothesis 7: some gifts look odd until they're unwrapped.")
rep(B, "Just remember Hypothesis 8.", "You'll meet Hypothesis 8 later.")
rep(B, "(remember, that's where the best ideas hide)", "(that's where the best ideas hide)")
rep(B, "*Hypotheses are numbered in the order they were first written, so their numbers never change. The book puts them in the order kids tend to ask them: everyday questions first, the biggest ones last.*",
    "*The numbers are like shirt numbers on a team: they show the order Pip thought of each idea, not the order to read them. This book starts with everyday questions and saves the biggest for last. Read them in any order you like.*")
# memeables for H1-H6
mems = {
    "**Hypothesis 1: Your best thoughts ride in on music.**": "*Find the song that moves you. Then think.*",
    "**Hypothesis 2: Love is big. Promises should fit.**": "*Love has no limit. Promises should fit.*",
    "**Hypothesis 3: Every rule has a back door.**": "*Test the rule before you trust it.*",
    "**Hypothesis 4: Rising together.**": "*Rise together. Nobody above anybody.*",
    "**Hypothesis 5: Find your mission.**": "*Nobody hands you a mission. Go and find one.*",
    "**Hypothesis 6: Bullies are teachers who don't know it yet.**": "*Bullies are teachers who don't know it yet.*",
}
t = (R / B).read_text(encoding="utf-8")
blocks = re.split(r"(?m)^(?=\*\*Hypothesis \d+:)", t)
out = []
for b in blocks:
    for head, m in mems.items():
        if b.startswith(head) and "**Memeable:**" not in b:
            b = b.rstrip("\n") + f"\n\n**Memeable:** {m}\n\n"
    out.append(b)
t = "".join(out)
# paragraph spacing inside the hypotheses section: blank line between consecutive text lines
a, z = t.index("## Things You Need To Know"), t.index("## Saved for later")
sec = t[a:z].split("\n")
fixed = []
for i, line in enumerate(sec):
    fixed.append(line)
    nxt = sec[i + 1] if i + 1 < len(sec) else ""
    if line.strip() and nxt.strip() and not re.match(r"\s*([-*] |\d+\. |\|)", nxt) and not re.match(r"\s*([-*] |\d+\. |\|)", line):
        fixed.append("")
t = t[:a] + "\n".join(fixed) + t[z:]
(R / B).write_text(t, encoding="utf-8")

# storylets / cogames privacy, draft leftovers, quotes
rep("storylets/STORYLETS_R0.md", "*(Idea from a real eleven-year-old, via his dad: \"Put in little stories. Kids like a little character with a huge challenge, big eyes and a sad face, and at the end a big smile.\")*", "*(Idea from a real kid who loves games.)*")
rep("cogames/COGAMES_R0.md", "*the author's original.*\n", "")
rep("cogames/COGAMES_R0.md", "(e.g. *kids should go to bed at 8*, *homework helps you learn*)", "(like *kids should go to bed at 8*, or *homework helps you learn*)")
rep("cogames/COGAMES_R0.md", "![A sandcastle in a sandbox, with a little gate in the fence beside it](../plates/plate17-the-sandbox.svg)\n*Plate 17. Everything big starts in a sandbox.*\n\n", "")
rep("combos/COMBOS_WRITTEN_R0.md", "When I was small, I thought being wrong was the worst thing in the world. So I never admitted it. I'd dig in, argue louder, and stay wrong for years, just to avoid one embarrassing minute. Meanwhile, the kids who said 'oops, I was wrong' got better at everything, faster.",
    "When I was small, I thought being wrong was the worst thing in the world. So I never admitted it. I'd dig in, argue louder, and stay wrong for years, just to avoid one embarrassing minute. Meanwhile, the kids who said \"oops, I was wrong\" got better at everything, faster.")
rep("combos/COMBOS_WRITTEN_R0.md", "Every time you say 'I was wrong, I think differently now,' you aren't losing.", "Every time you say \"I was wrong, I think differently now,\" you aren't losing.")
rep("appendices/D_FOR_GROWN_UPS.md", " In CoCivium terms this is soft quarantine with release gates.", "")
rep("appendices/D_FOR_GROWN_UPS.md", "Ask your child which memeable they agree with", "Ask your child which memeable (the short line at the end of each idea) they agree with")
rep("appendices/B_MEMEABLES_INDEX.md", "lead back to its combo", "lead back to the idea it came from")
rep("appendices/B_MEMEABLES_INDEX.md", "| ID | Combo | Memeable |", "| Where | Idea | Memeable |")
rep("appendices/D_FOR_GROWN_UPS.md", "Each hypothesis and combo works", "Each hypothesis and braid works")
rep("appendices/E_WHERE_TO_GO_NEXT.md", "(candidate chapters, matched by title; not yet verified by reading)", "(related chapters)")
rep("appendices/E_WHERE_TO_GO_NEXT.md", "FU is CoCivium's open, local-first IA: an intelligent agent people can run on their own machine, read, correct, carry away and fork. It keeps receipts, says what it hasn't checked, and only makes proposals; a human decides.",
    "FU is a helper program anyone can run on their own computer. You can read how it works, correct it, and take it with you. It writes down everything it does, says what it hasn't checked, and only makes suggestions; a person always decides.")
print("done")
