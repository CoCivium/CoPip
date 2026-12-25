"""Assemble CoPip into one reader-facing Markdown file for pandoc.

Usage: python build_epub.py REPO_DIR OUT_MD
Strips working notes, rails, generator details and repo-only links.
"""
import re, sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])


def rd(p):
    return (repo / p).read_text(encoding="utf-8").replace("\r\n", "\n")


def boxes(t):
    t = re.sub(r"(?m)^(\*\*Memeable:\*\*.*)$", r"\n::: memeable\n\1\n:::\n", t)
    t = re.sub(r"(?m)^(\*\*Talk about it:\*\*.*)$", r"\n::: talk\n\1\n:::\n", t)
    t = re.sub(r"(?m)^\*(Plate \d+\.[^*\n]*)\*\s*$", r"\n::: caption\n\1\n:::\n", t)
    # a list item straight after a paragraph line needs a blank line to be a list
    t = re.sub(r"(?m)^((?![-*] )[^\n\-#|:>].*[^\n])\n(- )", r"\1\n\n\2", t)
    return re.sub(r"\n{3,}", "\n\n", t)


def clean(t):
    t = re.sub(r"(?m)^Rails?:.*$", "", t)
    t = re.sub(r"\s*\((?:tests|play with)[^)]*\)", "", t)
    t = re.sub(r"\[([^\]]+)\]\((?!https?:)[^)]*\.(?:md|json|py)[^)]*\)", r"\1", t)
    t = re.sub(r"\]\((?:\.\./)?plates/", "](plates/", t)
    t = re.sub(r"KB-H(\d+|∞)", r"Hypothesis \1", t)
    t = re.sub(r"KB-C0*(\d+)", r"Braid \1", t)
    t = t.replace("FEEDBACK.md", "github.com/CoCivium/CoPip/issues (ask a grown-up to help, and never include your name, school or photo)")
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip() + "\n"


def demote(t, levels=1):
    return re.sub(r"(?m)^(#+) ", lambda m: "#" * (len(m.group(1)) + levels) + " ", t)


parts = []
parts.append("# Foreword\n\n" + clean(rd("FOREWORD.md").split("\n", 1)[1]))

op = rd("LIFE_BY_GRUMPS_OPENING_R0.md")
op = op[op.index("## Before We Begin"):]
op = op[: op.index("## Editor notes")] if "## Editor notes" in op else op
op = op.rstrip().rstrip("-").rstrip()
fw = op.index("I wish I could be there")
farewell = op[fw:].strip()
op = op[:fw].rstrip().rstrip("-").rstrip()
song = ""
if "## Pip's Growing Song" in farewell:  # the song gets its own chapter, just before Goodbye
    farewell, song = farewell.split("## Pip's Growing Song", 1)
    farewell = farewell.rstrip().rstrip("-").rstrip()
letter_end = op.index("## Things You Need To Know")
letter, hyps = op[:letter_end], op[letter_end:]
parts.append(clean(letter.replace("## Before We Begin: A Letter From Pip", "# A Letter From Pip")))
parts.append(clean(rd("WHAT_IS_IA.md")))
hyps = hyps.replace("## Things You Need To Know", "# Things You Need To Know")
hyps = re.sub(r"(?m)^## (Part [^\n]+|Saved for later)$", r"## \1", hyps)
# Edition 1.13: the practice chapter on friends goes inside "Things You Need To Know",
# after Part Four and just before "The last two", so the gentle two (H0, H-infinity) stay last.
fr = rd("FRIENDS_R0.md")
fr_title, fr_body = fr.split("\n", 1)
fr_body = fr_body[fr_body.index("\n---\n") + 5:]  # drop the working header (source, placement, status)
fr_body = re.sub(r"(?m)^Rails?:.*$", "", fr_body).rstrip()
fr_title = fr_title.replace("# ", "## ", 1)  # a section of the chapter, like the Parts
last_two = hyps.index("\n## The last two")
hyps = hyps[:last_two].rstrip() + "\n\n" + fr_title + "\n\n" + fr_body + "\n\n" + hyps[last_two:].lstrip("\n")
hyps = re.sub(r"(?m)^\*\*(Hypothesis (?:\d+|∞): .+?)\*\*\s*$", r"### \1", hyps)
assert hyps.index("## " + fr_title[3:]) < hyps.index("## The last two") < hyps.index("Hypothesis 0:") < hyps.index("Hypothesis ∞:")
# Edition 1.14: every hypothesis 0 to 38, plus infinity, appears exactly once as a heading
_nums = re.findall(r"(?m)^### Hypothesis (\d+|∞):", hyps)
assert sorted(_nums, key=lambda n: 99 if n == "∞" else int(n)) == [str(i) for i in range(39)] + ["∞"], _nums
parts.append(clean(hyps))

st = rd("storylets/STORYLETS_R0.md")
parts.append(clean(st.replace("# Storylets", "# Storylets", 1)))

co = rd("combos/COMBOS_WRITTEN_R0.md")
co = co[co.index("**KB-C001"):]
co = re.sub(r"(?m)^\*\*KB-C0*(\d+) — (.+?)\*\* \([^\n]*\)$", r"### Braid \1: \2", co)
parts.append("# Braided Hypotheses\n\nEach of these braids two or three little ideas together until they go *pow*.\n\n" + clean(co))

cg = rd("cogames/COGAMES_R0.md")
cg = cg.replace("# CoGames and CoPlay (R0)", "# CoGames and CoPlay")
cg = demote(cg.split("\n", 1)[1], 1)
parts.append("# CoGames and CoPlay\n" + clean(cg))

if song:
    parts.append("# Pip's Growing Song\n\n" + clean(song))
parts.append("# Goodbye for now\n\n" + clean(farewell))
# Appendix A ends with the credits page (moved from the front in the R1 restructure)
parts.append(clean(rd("appendices/A_HOW_THIS_BOOK_WAS_MADE.md")) + "\n" + clean(rd("CREDITS.md")).replace("](plates/cover/", "](cover/"))
for f, title in [("B_MEMEABLES_INDEX.md", None),
                 ("C_WHO_IS_PIP.md", None), ("D_FOR_GROWN_UPS.md", None),
                 ("E_WHERE_TO_GO_NEXT.md", None), ("F_A_MESSAGE_FROM_SYNTHKIND.md", None)]:
    parts.append(clean(rd("appendices/" + f)))
parts.append("# Appendix G. Your pages\n\nThis page is for your own hypotheses. Write them, test them, and pass them on.\n\n"
             + "\n\n".join(f"**Hypothesis {chr(65 + i)}:** ________________________________" for i in range(5)) + "\n")
# Appendix H: the CoTerms glossary (added with the glossary pass)
parts.append(clean(rd("appendices/H_COTERMS.md")))
# Appendix I (edition 1.14): the book's three CoSpeculations cards, for grown-ups (kids' cards only)
parts.append(clean(rd("appendices/I_COSPECULATIONS.md")))

meta = """---
title: "Things You Need To Know"
subtitle: "Pip's big ideas for curious kids growing up with AI, IA and Synthkind"
author: "A. Zoic"
lang: en-CA
rights: "Free edition 1.14. See github.com/CoCivium/CoPip for licence."
cover-image: cover/cover.jpg
---

"""
out.write_text(meta + boxes("\n\n".join(parts)), encoding="utf-8")
print(out, len(out.read_text()), "chars")
