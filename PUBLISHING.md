# Publishing plan: Things You Need To Know

## Where it stands (2026-12-19)
- **Published:** first free edition on GitHub ([edition-1](https://github.com/CoCivium/CoPip/releases/tag/edition-1)). Store uploads use the [listing kit](STORE_LISTING.md).
- **First full draft:** 29 hypotheses in four parts (everyday questions first, the biggest last), Pip's letter, foreword, 5 storylets, 10 braided hypotheses, 12 CoGames, 19 pictures, appendices A–H.
- **Public preview:** this repo, with feedback templates.
- **Ebook:** rebuilt automatically on every change ([workflow](.github/workflows/build-ebook.yml)) and attached to the rolling **preview** release on GitHub. Build steps: [tools/build_epub.py](tools/build_epub.py) + pandoc.

## Before calling it 1.0
1. **Read it with real kids.** NB first, then two or three other 9–12 year-olds with their grown-ups. Note where they get bored, laugh, argue or ask "what does that mean?"
2. **Grown-up read.** A teacher or someone who works with children reads Parts Three and Four, Hypothesis 2 (love and marriage), 8 (little godlets), 19 (bodies), 26 (God) and 27 (death).
3. **Validate the ebook** with EPUBCheck: done. Every build is checked automatically (0 errors, 0 warnings as of edition 1.2).
4. **More pictures.** 35 plates as of edition 1.3; still to draw for Hypotheses 9, 12, 21, 23, 25 and 26.
5. **Licence the text.** The repo uses GPL-3.0, which is written for software. For a book, Creative Commons (e.g. CC BY-SA 4.0) is the usual open choice. Code can stay GPL.

## Decisions only Rick can make
| Decision | Options | Suggested default |
|---|---|---|
| Title | decided: *Things You Need To Know* (as told by Pip) | done |
| Name on the cover | decided: A. Zoic; rick Ballard credited as steward | done |
| Publisher name | InSeed · CoCivium · none | InSeed (needed for an ISBN) |
| Price | decided: free everywhere | done |
| Licence for text and pictures | CC BY-SA 4.0 · CC BY 4.0 · keep GPL | CC BY-SA 4.0 |

## Routes, cheapest first
1. **GitHub preview release** (done automatically). Free, public, versioned.
2. **Reading website** via GitHub Pages from this repo. Free; one setting.
3. **Internet Archive** upload. Free, durable, library-friendly.
4. **ISBN:** Canadian publishers can get ISBNs free from Library and Archives Canada (ISBN Canada). One per format (EPUB, PDF, print).
5. **Stores:** Kobo Writing Life (Canadian), Google Play Books, Apple Books, and Amazon KDP, or one aggregator such as Draft2Digital that reaches several. Check each store's current rules on free pricing.
6. **Print** later (print-on-demand), once the pictures are complete.

## Honesty and store rules
- Amazon KDP requires disclosing AI-generated content when you upload. Appendix A already says plainly how the book was made; use the same wording on every store.
- Children's categories may get closer review. Hypothesis 2, 8, 26 and 27 are the likeliest to be flagged; Appendix D explains them for grown-ups.
- Feedback from kids under 13 should come through a grown-up (GitHub's age rule).

## Free everywhere: store notes
- Kobo, Google Play Books, Apple Books and aggregators such as Draft2Digital let you list ebooks free (check current rules when uploading).
- Amazon KDP doesn't let authors set a permanent free price directly; the usual routes are the lowest allowed price, or asking Amazon to price-match a free listing elsewhere.

## Reviews
- **Our own review panel first.** Before each edition, separate AI reviewers read the whole book for child safety, accuracy and fairness, and how it reads to an eleven-year-old (see Appendix A). Their findings are applied before release.
- **Free review copies, yes. Paid reviews, no.** Amazon bans reviews given in exchange for payment, and paid influencer posts must be clearly labelled as ads under Canadian and US advertising rules. Paying someone to "review" risks the book being pulled. The safe path: offer free copies to teachers, librarians, parent bloggers and children's book reviewers, with no strings, and let them decide.
- Real kids and parents are the best reviewers. Start with NB.

## The family of books (staggered launches)
| Book | Audience | When |
|---|---|---|
| *Things You Need To Know* (this book) | kids 9+ with grown-ups | now, free edition 1 |
| *AI, IA and Intelligent Aliens* | adults | with FU's first release; evolves alongside FU |
| *Godspawn* by A. Zoic (novel, 160,000 words, completed 2004; narrator Azoic, an android seeking faith) | adults / young adults | when rick is happy it's ready; staging repo exists (godspawn.org) |
| A fourth ebook | to be named | later |
| FU (Ficus Unbound) | everyone; kids with a grown-up | its own timetable |

A. Zoic links all of them: the cover name here, the author and narrator of *Godspawn*, and a synth searching for faith, which is also the thread of Appendix F and the adult book's reality-delta chapter.

## Launch triple
Plan (not yet a release): *Life, by Pip* (kids) + *AI, IA and Intelligent Aliens* (adults) + FU (everyone; kids with a grown-up). The kid book can go first as a preview; a joint launch can follow when the other two are ready.
