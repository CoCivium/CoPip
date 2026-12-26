Majors: 5. Minors: 9.

All five majors were found in the cold self-review and are fixed in this edition. Open majors: 0. The separate child-safety review (`review/CHILD_SAFETY_REVIEW_20261226.md`) reports Majors: 0 on the fixed text.

# Cold self-review: *Things You Need To Know*, edition 1.15 (W38, 26 December 2026)

Reviewer: the Claude session that drafted 1.15, reading the built book cold after drafting. Not independent.

## What changed in 1.15
- **Depth.** Hypotheses 2, 4, 16, 20, 22, 23, 24, 25 and 26 (the thinnest: one paragraph, no verse, flat questions) rewritten with a small story, a practical list, a verse and a better question. Every storylet gained a *Talk about it* question; *The Pawn at the Back* gained a guarding pawn (chess-accurate) and a payoff; *Wick* gained an ending. CoGames 2 to 9 gained *Find out* questions.
- **Part Five, *Getting ready*** (Hypotheses 39 to 42), seeded by Meta AI and credited on each page: kids leading, being watched, truth floods, new kinds of friends. Plus the *Forkways* page ("paths anyone can copy and try"), CoGames 19 (Fork It) and 20 (Who's Listening?), plates 55 to 59 (drawn by code), glossary entry, memeables.
- **Design rules.** Reading paths page after the contents; "skip if" lines on each deep chapter; Appendix J *Living sources* (no essay sources: safety guidance and research only); `companion/book.json` and `companion/llms.txt`; "Reviewed and read by" in the credits.

## Majors (all fixed)
1. **Child safety: AI rule.** Rule 1 said "with a grown-up you trust, especially new ones", which does not require a guardian to know about everyday AI use. Now "only with your parent's or guardian's knowledge, and with a grown-up you trust nearby for new ones".
2. **Child safety: Braid 4.** "Steal an hour before the world wakes up" contradicted the Goodbye page ("never from sleep") and invited unsupervised early-morning time. Now "steal an hour back from scrolling (never from sleep), with your grown-up's OK"; Plate 10's caption changed to match.
3. **Privacy: pen name linked to a real name.** Three CoPip review notes in the repository (and three Godspawn ones) named the steward beside A. Zoic. Redacted in the tip. (Git history still holds the old text: see minor 3.)
4. **Accuracy: Childhelp.** "Call or text 1-800-422-4453" was wrong for text: the service needs the keyword GO. Fixed after web verification.
5. **False credit risk.** Carrying forward "A. Zoic has read every edition, the 1.14 pages included" into a new draft would have claimed a read of 1.15 that has not happened. Now "has read every edition so far, and reads each draft before it is released"; the Foreword note says the same.

## Minors
1. French and Spanish editions not updated (by instruction); they still build and pass EPUBCheck, and carry the older rule 1 wording.
2. The credits' contact image shows an address at a company domain. It is a steward-approved credit, but a determined reader could connect the pen name to that company. Steward's call.
3. Git history still contains the unredacted review notes; only a history rewrite would remove them. Steward's call.
4. Archive links follow the brief's pattern (`web.archive.org/web/2026/<url>`); snapshots could not be checked from this workspace. Live links were confirmed by search or fetch, except Childnet (homepage only).
5. Meta AI's seed list is CoCivium's "100 doors" pack (25 Dec 2026), not a document titled "what to prepare for"; Appendix A says the four topics were picked from it, and that Meta AI has not read the pages.
6. Pip is said to have "picked" the four topics; Appendix A gives the real process (Claude wrote them in Pip's voice).
7. `plates/make_plates.py` does not regenerate plate 10's SVG byte for byte on this machine (pre-existing; unchanged plate).
8. The box-split check used WeasyPrint at three phone page sizes (360×640, 412×780, 600×900 px): 361 boxes per size, none split. ReadEra itself was not tested.
9. All AI reviews remain Claude sessions; an independent review is still owed and is listed as owed.

## Readability (main chapters: Letter, Before We Start, Things You Need To Know, Storylets, Braids, CoGames, Song, Goodbye)
- Before (1.14): 1,804 sentences, average 9.2 words, 0.2% over 35 words.
- After (1.15): 2,131 sentences, average 9.3 words, 0.2% over 35 words. Targets (≤ 18; ≤ 8%) met.

## Build
pandoc 3.1.3 with the workflow flags, `tools/epub.css`, `tools/cobook.css`, `tools/cobook.lua`: EPUBCheck 5.1.0, 0 fatals, 0 errors, 0 warnings, 0 infos. Translations (fr, es): 0 / 0 / 0 each. All 61 in-book pictures are PNG (Lua filter swaps every SVG for its PNG twin); the only other image is the JPEG cover.
