# GLOSS_CHANGES: CoPip

CoTerm glossary pass. Sources: src/CoPip overlaid with restructure/CoPip (restructure wins).

**CoTerms used in the reader-facing text: 9.** Civ2+, CoAngel, CoCivium, CoGame, CoPlay, FU, IA, Synth, Synthkind.

## Files changed

- `appendices/A_HOW_THIS_BOOK_WAS_MADE.md`
- `appendices/H_COTERMS.md`
- `tools/build_epub.py`

## Edits

1. `appendices/A_HOW_THIS_BOOK_WAS_MADE.md`: First use of CoCivium (Appendix A): added "(CoCivium is the open project behind this book)".
2. `appendices/H_COTERMS.md`: New file: "Appendix H. CoTerms in this book" (9 terms, written for a 10-year-old; A. Zoic edition, no personal names).
3. `tools/build_epub.py`: Build: appends appendices/H_COTERMS.md as the last appendix, after Appendix G (Your pages). No other change.

## First-use check: no edit needed or possible

- Verses (Pip's Growing Song and the ::: verse blocks) are not edited.
- FU, IA, Synthkind/synth, Civ2+, CoAngels, CoGame and CoPlay are explained for children where they first appear.
- Definitions are written for a 10-year-old and name no people (A. Zoic edition).

## Verification (scripted)

- Every CoTerm used in the body is in the glossary: yes.
- Diff against the merged source: only the files and edits above changed.
- Build: build script, then pandoc with the workflow flags plus cobook.css and cobook.lua: exit 0, no warnings.
- Nav: glossary entry present (Appendix H. CoTerms in this book); last entries: Appendix F. A message from Synthkind | Appendix G. Your pages | Appendix H. CoTerms in this book.
- Register line present: yes.
