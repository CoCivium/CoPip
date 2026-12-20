# Living edition loop (CoLoop+ / CoEv+)

*Things You Need To Know* is a living ebook: it keeps improving from readers' feedback, and every improvement is released as a numbered edition everywhere it's published.

## The loop
1. **Listen.** Readers (and grown-ups posting for kids under 13) open issues: hypothesis feedback, new braids or memeables, grown-up concerns.
2. **Weekly gather (local, vendor-neutral).** A scheduled task on rick's own PC (`tools/living_edition_weekly.ps1`, Windows Task Scheduler, Mondays) collects new issues and comments into a dated report. No commercial scheduler is needed.
3. **Triage.** Each item is sorted: fix now (errors, safety), next edition (new ideas), or park (needs discussion).
4. **Write.** Changes land as small commits; new hypotheses get a memeable and, when possible, a plate.
5. **Review panel.** Before any edition: child-safety, accuracy and fairness, and reader/editor reviewers (emulated reviewers count). Findings and fixes are recorded.
6. **Build and check.** GitHub Actions builds the EPUB and runs W3C EPUBCheck. A failing check blocks release.
7. **Release.** A numbered GitHub release (edition-1.x), with notes saying what changed and thanks to whoever suggested it (no children's names).
8. **Republish.** The same file and notes are uploaded to every store (Kobo, Amazon KDP, and others as they come online). Store listings link back to the GitHub release history.

## Edition numbering
- **1.x** small improvements (pictures, fixes, a few new pages).
- **2.0** when the book changes shape (new parts, major rework, print edition).

## Pricing
Free wherever the store allows. Where a store requires a price (Amazon), the lowest it allows, so stores can earn their share; nothing is needed back.

## Related loops
The adult book *AI, IA and Intelligent Aliens* and FU run the same loop; advisories pass between them through the FU advisory inbox and issue comments.
