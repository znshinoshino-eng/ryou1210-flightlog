# Monitoring (Agent 4)

Re-run tools/qa_check.py every run and compare with the last row. Any new error = regression → fix before other work.

| Date | Pages | Overflow | JS errors | Broken links | axe rules (pages) |
|---|---|---|---|---|---|
| 2026-10-25 before | 71 | 8 | 0 | 0 | landmark-unique 71, scrollable-region-focusable 33, color-contrast 4, empty-table-header 4 |
| 2026-10-25 after | 71 | 0 | 0 | 0 | empty-table-header 4 |
| 2026-10-28 before | 80 | 0 | 0 | 0 | empty-table-header 4 |
| 2026-10-28 after | 80 | 0 | 0 | 0 | empty-table-header 4 |
| 2026-11-01 before | 89 | 0 | 0 | 0 | empty-table-header 5 |
| 2026-11-01 after | 89 | 0 | 0 | 0 | none |
| 2026-11-04 before | 96 | 0 | 0 | 0 | none |
| 2026-11-04 after | 96 | 0 | 0 | 0 | none |
| 2026-11-08 before | 97 | 0 | 0 | 0 | none |
| 2026-11-08 after | 97 | 0 | 0 | 0 | none |
| 2026-11-11 before | 103 | 0 (360px: 6) | 0 | 0 | none |
| 2026-11-11 after | 103 | 0 (360px: 0) | 0 | 0 | none |
| 2026-11-25 before | 133 | 0 (360px: 0) | 0 | 0 | none |
| 2026-11-25 after | 133 | 0 (360px: 0) | 0 | 0 | none |
| 2026-11-28 before | 140 | 0 (360px: 0; 320px: 9) | 0 | 0 | none |
| 2026-11-28 after | 140 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |
| 2026-12-02 before | 154 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |
| 2026-12-02 after | 154 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |
| 2026-12-05 before | 160 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |
| 2026-12-05 after | 160 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |
| 2026-12-09 before | 172 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |
| 2026-12-09 after | 172 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |
| 2026-12-12 before | 179 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |
| 2026-12-12 after | 179 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |

Watch items: new Spanish/long-word headings at 320px; axe should stay at 0 rules — any new rule is a regression; new translated pages (long menu words) for header overflow; new articles with wide tables;
the "↑ Contents" button not covering content; forced colours (since 12-02): selected filter chip filled, current section underlined; (since 12-05) calculator selected pass length filled; the deploy run after each push (gh run list); (since 12-09) print/PDF: no "Skip to content" text in a printed guide (pdftotext); the skip link stays hidden until Tab and is the first Tab stop; (since 12-12) printed table headers black with a rule, header row not alone at a page bottom;
scrolling tables (63 at 390px on 11-25) carry the right-edge fade until scrolled to the end, and never at 1280px.
Overflow is checked at 360px too since 11-11 and at 320px (WCAG reflow) since 11-28 (counts before that are 390/1280 only). 3-column tables at 390px should all fit (0 overflowing since 11-08).
Not monitored continuously — checks only run on the Wed/Sat schedule.
| 2026-12-16 before | 192 | 0 (360px: 0; 320px: 0) | 0 | 0 | landmark-complementary-is-top-level 88 (new: author box, owner commit 12-13) |
| 2026-12-16 after | 192 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |
| 2026-12-19 before | 199 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |
| 2026-12-19 after | 199 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |
| 2026-12-23 before | 213 | 3 (sunrise article @320/360/390) | 0 | 0 | color-contrast 1 (off-screen language button, same page) |
| 2026-12-23 after | 213 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |
| 2026-12-26 before | 220 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |
| 2026-12-26 after | 220 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |
| 2026-12-30 before | 234 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |
| 2026-12-30 after | 234 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |
Watch (since 12-30): landscape phones (≤500px tall) — header scrolls away (not sticky); portrait and desktop must stay sticky.
| 2027-01-02 before | 238 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |
| 2027-01-02 after | 238 | 0 (360px: 0; 320px: 0) | 0 | 0 | none |
Watch (since 01-02): Thai "Updated" date shows a 20xx year (Gregorian), other languages unchanged.
