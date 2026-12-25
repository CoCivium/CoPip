# MOVES: CoPip (Things You Need To Know), restructure R1

The story order is kept: Foreword → A Letter From Pip → Before We Start → Things You Need To Know → Storylets → Braids → CoGames → Song → Goodbye → Appendices A–G. The metadata author stays `A. Zoic`, so Draft2Digital needs no author change.

## Files
- `tools/build_epub.py`: the credits page ("Who made this book") no longer opens the book. It is now the closing section of Appendix A. The Appendix G heading uses "Appendix G." The rest of the assembly is unchanged.
- `FOREWORD.md`: the kid's foreword is unchanged, followed by a short italic note for grown-ups. The note has the edition-note sentence and the **CoStarChild+ guard rail** (children talk with AIs and IAs, FU included, only with a parent's or guardian's knowledge, and with a trusted grown-up nearby for new ones; see Appendix D), plus pointers to Appendix A and to the licence. Front matter is now one 278-word page.
- `CREDITS.md`: heading demoted to `## Who made this book` (it sits inside Appendix A). "at the back" → "Appendix C, *Who is Pip?*". "told plainly in Appendix A" → "told plainly above".
- `appendices/A_…`: heading "Appendix A." It adds a **Thanks, and an open credit.** bullet with the broad gratitude only (frontier and open-source models, FU, future contributors, past contributors and 26.5+ years, "We owe it all to all."). No names were added.
- `appendices/B–F`: headings "Appendix X: …" → "Appendix X. …". In E, "Rick Ballard" → "rick Ballard" (case only). In F, "Plate 16." → "Plate 16, again." (this is its second appearance).
- `WHAT_IS_IA.md`: "Plate 16, again." → "Plate 16." (this is its first appearance in the book).
- `LIFE_BY_GRUMPS_OPENING_R0.md`: removed the second italic note on hypothesis numbering. It repeated the "shirt numbers" note just above it.
- Verses (Pip's Growing Song) are pandoc line blocks with no indentation, and are unchanged.

## Needs the steward's decision (not changed)
The brief says CoPip is credited to A. Zoic only, with no personal names. The reviewed source already names rick Ballard in five places: the credits page (twice), Appendix A (twice, including "a father who began this book years ago for his own son"), and Appendix E's link to the adult twin and its talks line. The "own son" phrase refers to his family. These were left as they are because removing reviewed credits is the steward's call. If the steward wants A. Zoic only, those five passages need rewording.

## Verification
Words +0.95%. No headings or verse lines lost. All Appendix, Hypothesis, Braid and CoGame references resolve. The test build works. nav: Foreword | Letter | Before We Start | Things You Need To Know | Storylets | Braided Hypotheses | CoGames | Pip's Growing Song | Goodbye for now | Appendices A–G.
