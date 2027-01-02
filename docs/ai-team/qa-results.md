# QA results (Agent 4)

## 2026-10-25 — verdict: PASS (合格)
Checks run (71 pages × 390px and 1280px, headless Chromium, external requests blocked):
- Horizontal overflow: before 8 pages (es ×4, th ×4) → after 0.
- JS errors: 0. Broken internal links: 0. Images without alt: 0. `node --check site.js`: OK.
- axe-core 4.10.2: color-contrast 4 → 0; scrollable-region-focusable 33 → 2 (round 1) → 0 (round 2); landmark-unique 71 → 0;
  empty-table-header 4 (known, out of scope).
- Manual: es/th/en phone headers show logo, About and language button; Spanish language menu opens inside the screen;
  desktop header unchanged (Articles link visible); Tab reaches the locker-fee table after 13 Tabs, blue outline shows,
  arrow keys scroll it (scrollLeft 80).
Round 1 issue: tables overflowing by 1–2px got the swipe-hint tolerance and no tabindex (P2) → fixed in round 2.
Limits: the QA sub-agent could not run (usage limit), so QA was run in the same session. No Lighthouse/performance measurement; no real devices.

## 2026-10-28 — verdict: PASS (合格)
QA run by an independent sub-agent (round 1: CONDITIONAL PASS), re-test after fix in the main session.
- qa_check.py, 80 pages × 390/1280: 0 errors, 0 warnings, 0 overflow, 0 JS errors, 0 broken links; axe: empty-table-header ×4 only (unchanged).
- Hero @1280: photo 1000×333 (ratio 3.000); first section h2 945 → 878px, first card 1028 → 962px; filter chips now on the first screen.
  @390: unchanged (16:9, h2 at 746). Caption and plane icon do not overlap. Translated top pages have no photo hero (unaffected).
- Klook toggle: 23.25 → 45.25px tall at 390 and 1280; click opens; Tab (12 presses) + Enter opens/closes; 3px blue focus ring seen in screenshot.
- Round-1 issues (P2): height 43.25px < 44 target; default thin focus ring → both fixed, re-tested.
Limits: no real devices, no Lighthouse; photos blocked so crop of the real image not seen (object-position 50% 55% kept).

## 2026-11-01 — verdict: PASS (合格)
QA run by an independent sub-agent (PASS in round 1); screenshots also checked in the main session.
- qa_check.py, 89 pages × 390/1280: exit 0, 0 errors, 0 warnings, 0 overflow, 0 JS errors, 0 broken links. axe: empty-table-header 5 → 0; no rules left.
- `node --check site.js`: OK.
- All 5 corner cells are `TD.corner`; background rgb(27,29,32) = neighbouring header; 1px bottom rule = neighbour; header row height equal to
  neighbours at 390 and 1280; on phones the corner stays pinned (sticky, left 0) while the welcome-suica tables scroll 112px.
  Before/after measurements identical apart from tag/class. Screenshots: dark header row, no white gap.
- Tables without an empty corner (taxis-in-japan, japan-rail-passes-worth-it, others) unchanged.
Limits: no real devices or screen reader; photos/fonts blocked; no Lighthouse.

## 2026-11-04 — verdict: PASS (合格)
QA run by an independent sub-agent (PASS, one P2 note), fix and re-test in the main session.
- qa_check.py, 96 pages × 390/1280: exit 0, 0 errors, 0 warnings, 0 overflow, 0 JS errors, 0 broken links, axe 0 rules (before and after; re-run after the fix too).
- `node --check site.js`: OK.
- Skip link (10 pages incl. en/fr/de/es/th/zh index, article, about, contact, privacy × 390/1280): exactly one skip link and one `#main` per page;
  hidden above the viewport before any key press (bottom −41/−43px); header box, main top, page width/height identical to HEAD;
  first Tab shows it fully at (8,8), ~157×49px (widest de 208px), yellow/dark text; Enter → focus on MAIN (no outline), next Tab lands inside main
  (breadcrumb / "All" filter / back link), never in the header. From mid-page the jump ends with main just below the sticky header.
  Contents box, swipe hints and "Keep reading" still present; no JS page errors.
- Only page without `<main>`: google verification stub (script not loaded there; code returns early anyway).
- Round-1 issue (P2): 3px focus ring was `--sign` (near-black) → invisible on the dark header → now white; screenshot re-checked.
Limits: no real devices, no screen reader, photos/fonts blocked; no Lighthouse.

## 2026-11-08 — verdict: PASS (合格)
QA run by an independent sub-agent (PASS in round 1, three P2 notes); screenshot also checked in the main session.
- qa_check.py, 97 pages × 390/1280: exit 0, 0 errors, 0 warnings, 0 overflow, 0 JS errors, 0 broken links, axe 0 rules (same as before).
- Baseline copy (HEAD style.css) vs change, 140 tables on 85 pages at 360/390/1280: 390px — the 6 overflowing 3-column tables now fit
  (e.g. knife 361→356, hiroshima 368→356), hints hidden, tabindex removed; 360px — 3-column overflow 59 → 3 (contactless 12px with hint;
  kyoto-station, zh/shinjuku 1px). All 40 tables with 4+ columns, 41 with ≤2 columns and all tables at 1280px: identical size.
- Screenshots (knife @390, where-to-stay-kyoto @390, zh/shinjuku @390, kyoto-station @360): nothing clipped, wraps at spaces/hyphens, dark header row and borders correct.
- P2 notes (not blocking): (a) at 360px a 1px overflow gets tabindex but no hint (site.js uses 0px vs 2px tolerance; existed before);
  (b) contactless table still 12px too wide at 360px (hint shown); (c) pre-existing page-level overflow at 360px on zh ic-cards (24px), zh welcome-suica (20px), 3 es pages (1px) — QA only checks 390px.
Limits: no real devices, photos/fonts blocked; no Lighthouse.

## 2026-11-11 — verdict: PASS (合格) after 1 fix round
QA round 1 by an independent sub-agent: CONDITIONAL PASS with 3 P2 notes, all handled in the main session:
- P2-1 first version (`article.post { overflow-wrap: break-word }` at all widths) also changed wrapping at 390 (2 zh paragraphs, and a comma
  alone on a line in the narita-or-haneda table cell "Hamamatsucho, Tokyo Monorail"). Fix: only p/li, only ≤380px. Re-test: element sizes of
  all tables, article p/li and header identical to HEAD at 390 and 1280 on 103 pages; at 360 only the 2 zh pages change.
- P2-2 the new 360 check used `> width+1` and would miss the 1px es header case. Fix: `> width`.
- P2-3 `__pycache__` created by py_compile — deleted, not committed.
Round 2 (main session): qa_check.py 103 pages × 360/390/1280: exit 0, 0 errors, 0 warnings, axe 0 rules. 360px sweep: 6 → 0 pages overflow.
Screenshots read: zh/welcome-suica @360 (wraps, nothing clipped; "¥5 / ,000" splits across a line — accepted trade-off), es header @360
(logo, "Sobre nosotros", ES on one row). Sub-agent keyboard check es @360: Tab reaches ES menu, Enter opens/closes it.
Limits: no real devices, photos/fonts blocked; no Lighthouse.

## 2026-11-25 — verdict: PASS (合格), 0 fix rounds
QA by an independent sub-agent (Agent tool):
- qa_check.py 133 pages × 360/390/1280: exit 0, 0 errors, 0 warnings, 0 overflow, 0 JS errors, 0 broken links, axe 0 rules (same as baseline). `node --check site.js` ok.
- Playwright, 124 article pages / 191 tables: 390px — 63 scrolling tables, all get `more-right` at scroll 0, lose it at the end, regain it at 0
  (0 mismatches); tables that fit: no class, no mask. 1280px: 0 tables with the class.
- Screenshots read: kansai-passes-compared table @390 (right edge fades, "Best for" hidden) / scrolled to end (no fade, crisp);
  keyboard focus (Tab ×14) → mask none, 3px outline on all sides; where-to-stay-kyoto 3-column table: no fade.
- P2 notes: (a) pre-existing tabindex 0px vs hint 2px tolerance (already in next-actions); (b) no print rule → added `@media print` mask none (print only).
Limits: no real devices, photos/fonts blocked; no Lighthouse.

## 2026-11-28 — QA by independent sub-agent (Agent tool), 2 rounds
| Check | Result |
|---|---|
| qa_check.py (now 320/360/390/1280), 140 pages | exit 0, 0 errors, axe 0 rules (same as baseline) |
| 360/390/481/381/720/1280 before vs after, all pages (header, h1–h3, nav links, lang button, body height, lang-menu style) | 840 comparisons, 0 differences |
| 320/340/350/359 overflow, all pages | 25 page×width cases before → 0 |
| One-line header links height | 37.5px unchanged everywhere; only wrapped links grow (header 62→67px: es <360, de/fr/th at 320) |
| Language menu at 320 (es) | fully on screen (160–310px), Enter opens, Tab moves in, focus outline visible, alignment unchanged |
| Screenshots 320 (es, zh, th, fr, de, en, Kyoto guide) read | readable, no overlap |

Round 1 problems (P2, fixed): zh "關於我 / 們" mid-word break (repro zh/index @320); lang-menu links centred (es @320, open ES); one-line link
height 38→30px (line-height 1.15). Cause: too-broad selector and line-height. Re-test round 2: all fixed.
Remaining (P2, out of scope): where-to-stay-kyoto h1 wraps "Shijo/Kawaramac / hi" at 320 — needs `<wbr>` after "/" in article HTML (owner).
**Verdict: 合格 (pass).**

## 2026-12-02 — verdict: PASS (合格) after 1 fix round
QA round 1 by an independent sub-agent (Agent tool): 条件付き合格.
| Check | Result |
|---|---|
| qa_check.py (320/360/390/1280), 154 pages | exit 0, 0 errors, 0 warnings, axe 0 rules (same as baseline) |
| Forced colours (light + dark, 390 + 1280): index chips | selected chip filled with Highlight; after clicking "Tokyo" it fills and "All" returns to normal |
| Forced colours: himeji guide section bar | only "Sightseeing" (aria-current) underlined 3px |
| Normal mode: 19 computed properties on every chip / section link vs HEAD style.css (4 pages, 2 themes, 390/1280, before/after click) | 16 combinations, 0 differences |

Round 1 problem (P2, fixed): in forced colours the focus outline of the *selected* chip became fixed yellow #f5c400 (1.64:1 on a white
high-contrast theme; HEAD used the system colour). Repro: index, forcedColors active + light, click "Tokyo", Shift+Tab, Tab.
Cause: `forced-color-adjust: none` also stops the outline being re-coloured. Fix: `outline-color: CanvasText` on that chip's focus.
Re-test (main session): outline rgb(0,0,0) light / rgb(255,255,255) dark, screenshot read (clear black ring); qa_check.py re-run: exit 0, 0 errors, axe 0.
Not caused by this change (notes): section-bar hover is background-only in forced colours; `.calc .seg button[aria-pressed]` on the
JR-pass calculator has the same background-only selected state → next-actions.
Limits: emulated forced colours in headless Chromium, not real Windows; no real devices; no Lighthouse.

## 2026-12-05 — verdict: PASS (independent QA sub-agent)
- qa_check.py: 160 pages, 0 overflow at 320/360/390/1280, 0 JS errors, 0 broken links, axe 0 rules, exit 0 (same as before the change).
- Calculator (EN/DE/TH, 390/1280, keyboard Tab + Enter/Space): normal mode unchanged (dark bg + yellow text). In forced colours light, the
  pressed button is Highlight navy with white text and a 3px black focus ring; in dark it is cyan with black text and a white ring. Other buttons are unchanged.
  aria-pressed moves correctly, and the result updates (7→21 days with 2 trips). There were no page errors.
- Problems: none. Note: headless Chromium reports Highlight with alpha 0.8 (emulation detail).

## 2026-12-09 — verdict: PASS (合格, independent QA sub-agent)
| Check | Result |
|---|---|
| qa_check.py (320/360/390/1280), 172 pages | exit 0, 0 errors, 0 warnings, axe 0 rules (same as baseline) |
| Print A4, backgrounds off and on: ghibli, rail passes, zh jr-pass-calculator, index | "Skip to content" text 1/2/3/11 → 0; page counts unchanged (7/6/4/24); no covered text; logo black; booking text black |
| PDF text diff old vs new | only menu words (Articles, About, EN, section names) and skip-link text removed; article, tables, sources, footer kept |
| Screen 390/1280, 4 pages | full-page screenshots byte-identical; computed styles of header/logo/nav/section bar/booking button/skip link identical; Tab shows skip link as before |
Problems found: none caused by the change. Pre-existing P2 (print, backgrounds off): dark table header rows print pale grey; top-page yellow
jump buttons/"All" chip yellow on white; booking-button arrow icon (background image) disappears → next-actions.
Limits: headless Chromium print only; no real printers, Safari/Firefox not tested.

## 2026-12-12 — verdict: CONDITIONAL PASS (条件付き合格, independent QA sub-agent)
| Check | Result |
|---|---|
| qa_check.py (320/360/390/1280), 179 pages | exit 0, 0 errors, 0 warnings, axe 0 rules (same as baseline) |
| Screen 390/1280: index, en rail passes, en kansai, zh+de contactless | 10/10 full-page screenshots byte-identical; computed th styles identical |
| Print A4, backgrounds off and on (6 pages incl. de, zh) | header text dark with 2px rule; sorted words identical in all 12 PDFs; no cut rows, no overlap/clipping; rail-passes header no longer alone at page bottom |
| Page counts, all 163 table pages | 161 unchanged; 2 grew by one page (de contactless 8→9, fr rail passes 6→7) |
Problem: P2 cosmetic — on those 2 pages the extra last page holds only the footer links and ©, because unsplit rows leave white space.
Accepted (expected side effect). Notes: with backgrounds on, the dark header bar is also replaced by black text + rule (intended);
mid-table group-header rows (th colspan) are not kept with the next row (pre-existing, not seen in tests).
Limits: Chromium page.pdf only, A4 only, photos blocked.

## 2026-12-16 — verdict: CONDITIONAL PASS (条件付き合格, independent QA sub-agent + qa_check)
| Check | Result |
|---|---|
| qa_check.py (320/360/390/1280), 192 pages | before: exit 0 but axe landmark-complementary-is-top-level 88 pages; after: exit 0, 0 errors, 0 warnings, axe 0 rules |
| Header before/after, no text spacing (sub-agent: 22 pages × 5 widths + 5px sweep 320–420 on 6 language index pages) | identical except es at 360–370px |
| Text spacing (1.4.12) at 390/768/1280, 22 pages | brand, menu links, language button fully on screen; no overlap; no sideways scroll (before: es button at 377–434px) |
| Keyboard | first 9 Tab stops unchanged (en, es, th, en article; 390/1280); Enter opens language menu, all 6 links visible |
| axe on 3 en articles | landmark rule gone; author box role=note; no aria-allowed-role |
Problem: P2 cosmetic — es at 360–374px without text spacing: "Sobre nosotros" wraps to two lines, header 62→67px, link hover box touches header edge.
Repro: es/index.html at 360px. Cause: before, the ES button already stuck 13px into the side margin (didn't really fit). Accepted (same as the existing <360 layout).
Still open: with text spacing at 360px, zh (48 pages) language button 1px off-screen and es (12) 10px off; 320px with text spacing overflows on all pages (combined case, not required by 1.4.12 alone).
Limits: headless Chromium, fallback fonts.

## 2026-12-19 — verdict: PASS (合格, independent QA sub-agent + qa_check)
| Check | Result |
|---|---|
| qa_check.py (320/360/390/1280), 199 pages | before and after: exit 0, 0 errors, 0 warnings, axe 0 rules |
| Full-page screenshots before/after, 6 pages × 390/1280 (sub-agent) | 22/24 byte-identical; 2 (zh, fr @1280) also differ between two loads of the same CSS = normal variation |
| Anchor jumps ("In this guide", top-page buttons, toc-jump, #hash load) | heading top 128px before and after, 36/36 clicks identical |
| Shift+Tab, focused items under header or Contents button (sum of 12 runs) | 215 → 3 |
| Tab forward, same count | 4 → 0 |
| Mouse click on a link partly under header; focus in scrolling table | no scroll, unchanged; ArrowRight table scroll still works |
Problem: P2 limitation — featured .post-card on index/es/zh @1280×800 is 530–699px tall, taller than the space left (800−128−80), so its top stays 7–40px under the header on Shift+Tab.
Repro: es/index.html @1280×800, Shift+Tab up to the "Acceso y transporte" card. Accepted (card text still visible; was worse before).
Limits: headless Chromium only.

## 2026-12-23
- Before: qa_check 213 pages, 3 errors (sunrise-seto-izumo-sleeper-train overflow @320/360/390), axe color-contrast 1 (same page, language button). Severity P1 (language menu unreachable on phones). Reproduce: open the page at 390px wide.
- Cause: 4-link header on that one page (others have 2).
- After (independent QA sub-agent, Agent tool): qa_check 213 pages, 0 errors, 0 warnings, axe 0, exit 0. Playwright @390: EN button x 325–374 on screen, menu opens fully on screen, Tab order skip link → logo → About → EN; also on screen @320/360. es ekiben and zh sunrise pages: nothing extra hidden. Injected 4-link header: guard hides the extra links, page stays 390px. @1280: Articles, About, EN shown, no overflow.
- Screenshots read by the lead: sunrise @390 after fix; old 4-link HTML @1280 still shows all 4 links (desktop unchanged).
- **Verdict: PASS.**

## 2026-12-26 — verdict: PASS (合格, independent QA sub-agent + qa_check)
| Check | Result |
|---|---|
| qa_check.py (320/360/390/1280), 220 pages | before and after: exit 0, 0 errors, 0 warnings, axe 0 rules |
| Sub-agent, 5 pages (index, zh, es, limited-express article, de jr-pass-calculator) × 390/1280 + touch @390, 225 checks | all pass: Enter/Space open; Escape closes, focus on button (also from a menu link, after mouse open); Tab through 6 links keeps open, Tab past last closes; Shift+Tab to button keeps open, out of button closes; Enter/click/tap on a link navigates; click/tap outside closes; Escape with menu closed does nothing; no page/console errors |
| Screenshots read by lead | limited-express @390 before: menu left open over section bar/h1 during Tab; @1280 after: closed, focus ring visible on "Getting around" |
Problems: none. Note: translated-page menu links are absolute live URLs (hreflang), so navigation was checked by href only.
Limits: headless Chromium only (Safari behaviour reasoned from code: null relatedTarget is ignored).

## 2026-12-30
QA run by an independent sub-agent (Agent tool) plus my own checks.
- qa_check.py after the change: 234 pages, 0 errors, 0 warnings, axe 0 rules (same as baseline).
- Header position on index, zh/index, sagano article × 844×390, 667×375 (static) and 390×844, 1280×800, 1024×768 (sticky): 15/15 correct; no horizontal overflow anywhere.
- 844×390: language menu opens by click; "↑ Contents" appears after scrolling and jumps to the contents box at 16px from the top; screenshots read — content fills the screen, nothing clipped.
- Keyboard: 60 Tab stops on the Kaiyukan article at 844×390: 0 focused links hidden. Pre-existing (not caused by this change, same before): 1 stop counted as under the header at 390×844 and 1280×800 by my rough measure — see next-actions.
- Nits from the sub-agent (non-blocking): `main#main` scroll-margin 128px not lowered (harmless, measured no effect); query also matches short desktop windows (accepted).
- Verdict: **PASS**.

## 2027-01-02 — verdict: PASS (合格, independent QA sub-agent + qa_check)
| Check | Result |
|---|---|
| qa_check.py (320/360/390/1280), 238 pages | before and after: exit 0, 0 errors, 0 warnings, axe 0 rules |
| Sub-agent: th contactless + jr-pass-calculator @320/360/390/1280 | readinfo "อัปเดตเมื่อ 2 ม.ค. 2027" (was 2570); no 25xx; no JS errors (only blocked external requests); no overflow |
| Sub-agent: before/after readinfo text en, fr, de, es, zh (original site.js served via route) | identical; th differs only in the year |
| Screenshots (th contactless @390/1280) read by sub-agent and lead | line looks normal; box height unchanged (1 line; 2 lines @320 as before) |
Problems: none. Repro of the old issue: open any th/articles page → "Updated" line showed 25xx.
Limits: headless Chromium, fallback Thai font.
