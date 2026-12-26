# REVIEW_S1: CoPip / Things You Need To Know (cold editor, 2026-12-25)

**Majors: 0. Verdict: SHIP** (with the steward-decision edits below applied).

## Checks
- (a) Integrity: in a paragraph diff of the built book against the source, every story, hypothesis, storylet, braid, game and song paragraph is intact. The only removal is the duplicate hypothesis-numbering note, which repeated the "shirt numbers" note just above it with the same meaning. The credits moved to the end of Appendix A.
- (b) Cross-references: Appendices A–G, the 31 Hypothesis headings, the 10 Braids and "App. F" all resolve. The Plate 16 "again" now sits on its second appearance. Plate numbers run out of reading order, but that was already in the source and the book explains its numbering.
- (c)/(d) The Foreword is the unchanged kid foreword followed by a grown-up note. The note says children engage with AIs and IAs, FU included, only with a parent's or guardian's knowledge, and points to Appendix D. That matches D and the four rules in "Before We Start". The new text (the note and the Thanks bullet) is age-appropriate and has no safety issues. The front matter is about one and a half phone screens.
- (e) The built book has no emails apart from the existing contact image, no /home or /mnt paths, and no personal names (checked by grep after the edits below). Neutrality is fine.
- (f) The build passes. nav: Foreword | Letter | Before We Start | Things You Need To Know | Storylets | Braided Hypotheses | CoGames | Pip's Growing Song | Goodbye | Appendices A–G. Renders of the Foreword and Pip's Growing Song show verse with no indent and no orphans.

## Steward's decision: CoPip credited to A. Zoic only (applied)
- CREDITS.md: the pen-name sentence now reads "the pen name behind the novel *Godspawn*". The steward's personal name and biography are replaced by "**Stewarded by CoCivium.**"
- Appendix A: "come from A. Zoic, who began this book years ago for any child who might need a grown-up's honest advice. A. Zoic dictated…". The personal-name phrasing of "shaping his ideas" is now "A. Zoic's words: shaping those ideas", and the personal-name phrasing of the pen name's first use is now "The name was first used for the novel *Godspawn*". This wording avoids "A. Zoic first used [A. Zoic]". No family is mentioned.
- Appendix E: the adult twin is now "A living nonfiction book for adults, from CoCivium". The talks line is now "CoCivium offers free talks for schools and parent groups."
- A grep of the source files and the built book for the steward's personal name and for family words finds no reader-facing hits. *(Names redacted in edition 1.15, so the pen name stays unlinked.)* The story's own "a friend's mom or dad" and "grandpa" are generic.

## Minor fixed
- Appendix E said "the address shown as a picture on the credits page", but there is no longer a credits page. It now reads "under *Who made this book*, at the end of Appendix A".

## Minors (for the steward)
1. The contact image (a company address shown as a picture) is still under "Who made this book". With the personal credits removed, the steward may want to confirm it should stay.
2. The grown-up note comes after "Now, skip ahead. The good stuff starts with a letter." It could sit above that line so the kid's handoff to the letter is the Foreword's last line.
