# Publishing plan: Life, by Pip

## Where it stands (2026-12-19)
- **First full draft:** 29 hypotheses in four parts (everyday questions first, the biggest last), Pip's letter, foreword, 5 storylets, 10 braided hypotheses, 12 CoGames, 19 pictures, appendices A–H.
- **Public preview:** this repo, with feedback templates.
- **Ebook:** rebuilt automatically on every change ([workflow](.github/workflows/build-ebook.yml)) and attached to the rolling **preview** release on GitHub. Build steps: [tools/build_epub.py](tools/build_epub.py) + pandoc.

## Before calling it 1.0
1. **Read it with real kids.** NB first, then two or three other 9–12 year-olds with their grown-ups. Note where they get bored, laugh, argue or ask "what does that mean?"
2. **Grown-up read.** A teacher or someone who works with children reads Parts Three and Four, Hypothesis 2 (love and marriage), 8 (little godlets), 19 (bodies), 26 (God) and 27 (death).
3. **Validate the ebook** with EPUBCheck (the W3C checker) before any store upload.
4. **More pictures.** 19 plates today; aim for one beside most hypotheses.
5. **Licence the text.** The repo uses GPL-3.0, which is written for software. For a book, Creative Commons (e.g. CC BY-SA 4.0) is the usual open choice. Code can stay GPL.

## Decisions only Rick can make
| Decision | Options | Suggested default |
|---|---|---|
| Title | *Life, by Pip* · *Life By Grumps* · other | *Life, by Pip* |
| Name on the cover | CoPip (pen name) · Rick Ballard · both | "by CoPip", with Rick named in Appendix A |
| Publisher name | InSeed · CoCivium · none | InSeed (needed for an ISBN) |
| Price | free · pay-what-you-want · small price | free ebook |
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

## Launch triple
Plan (not yet a release): *Life, by Pip* (kids) + *AI, IA and Intelligent Aliens* (adults) + FU (everyone; kids with a grown-up). The kid book can go first as a preview; a joint launch can follow when the other two are ready.
