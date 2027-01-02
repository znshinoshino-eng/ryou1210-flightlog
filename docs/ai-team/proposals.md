# Proposals (Agent 2)

## 2026-10-25
Baseline QA (before changes): 8 errors. Spanish and Thai pages are wider than a 390px phone (es 442px, th 393px);
the language button is pushed off the dark header (axe color-contrast fails on it).
axe: scrollable-region-focusable on 33 pages; landmark-unique on 71 pages; empty-table-header on 4 pages.

| # | Pri | Problem (fact) | Plan | Files | Acceptance | Risk / rollback |
|---|---|---|---|---|---|---|
| 1 | P1 | es/th header overflows on phones; language button cut off | ≤480px: hide the first menu link ("Articles"); the logo links to the same page and the guide bar covers sections | style.css | 0 overflow at 390/1280 on all 71 pages; language button visible and menu opens | Articles link gone on small phones (logo still goes there). Revert commit |
| 2 | P2 | wide tables can't be scrolled by keyboard | site.js gives overflowing tables `tabindex=0` (+ re-check on resize/font load); visible focus outline | site.js, style.css | axe scrollable-region-focusable = 0; Tab reaches table; arrows scroll it | extra Tab stop per wide table only. Revert commit |
| 3 | P2 | two menus share the name "Guide sections"; main menu unnamed | site.js sets translated aria-label on nav.site-nav and nav.hero-links | site.js | axe landmark-unique = 0 | none visible. Revert commit |

On hold: empty-table-header (4 articles) — needs article HTML change, out of scope.

## 2026-10-28
Baseline QA: 80 pages, 0 errors, axe only empty-table-header ×4 (same as 10-25; no regressions).

| # | Pri | Problem (fact) | Plan | Files | Acceptance | Risk / rollback |
|---|---|---|---|---|---|---|
| 1 | P2 | Desktop top page: 400px-tall photo pushes all guides below the first screen (first section h2 at y≈945 @1280×800) | ≥721px: `.hero-pic img` aspect-ratio 3/1 (photo 333px) | style.css | h2 ≥60px higher; filter chips visible on first screen @1280×800; phones unchanged (16:9); caption/plane icon not overlapping; QA 0 errors | photo cropped a little more (object-fit: cover). Revert commit |
| 2 | P2 | "Why we link to Klook" toggle only 23px tall (66 pages) | summary padding 11px 0 (container padding-top 0) + 3px focus outline like tables | style.css | summary ≥44px; opens by click and Enter; focus ring visible; QA 0 errors | affiliate box ~14px taller. Revert commit |

## 2026-11-01
Baseline QA: 89 pages, 0 errors, 0 overflow; axe empty-table-header ×5 (new article added one; known pattern).

| # | Pri | Problem (fact) | Plan | Files | Acceptance | Risk / rollback |
|---|---|---|---|---|---|---|
| 1 | P2 | 5 guides have an empty top-left header cell; axe empty-table-header, and screen readers announce a blank column/row header. Previously parked as "needs article HTML", but the article task keeps adding it | site.js: in article tables, if the first cell of the first row is an empty `<th>`, replace it with `<td class="corner">` (attributes kept). style.css: `td.corner` keeps the dark header background and bottom rule | site.js, style.css | axe empty-table-header 5 → 0; QA 0 errors; corner cell looks the same as before at 390/1280 (dark, border); sticky first column on phones still works | without JS the old markup stays (harmless). Revert commit |

Only one change this run: no other fact-based problem found.

## 2026-11-04
Baseline QA: 96 pages, 0 errors, 0 overflow, 0 axe rules (no regressions).

| # | Pri | Problem (fact) | Plan | Files | Acceptance | Risk / rollback |
|---|---|---|---|---|---|---|
| 1 | P2 | No way to skip the header: 7–8 Tab presses on EN pages (4–5 translated) before reaching the guide, on every page | site.js inserts a translated "Skip to content" link as the first element of `<body>`, gives `<main>` id="main" + tabindex="-1"; style.css hides it off-screen until focused (yellow box, top-left) | site.js, style.css | first Tab shows the link; Enter → focus in main, next Tab inside main; nothing visible for mouse users; header layout unchanged; QA 0 errors, axe 0 | none for mouse users; without JS nothing changes. Revert commit |

Only one change this run: no other fact-based problem found (tables/swipe hints all correct).

## 2026-11-08
Baseline QA: 97 pages, 0 errors, 0 overflow, 0 axe rules (no regressions).

| # | Pri | Problem (fact) | Plan | Files | Acceptance | Risk / rollback |
|---|---|---|---|---|---|---|
| 1 | P2 | 6 three-column tables overflow by 1–12px at 390px (4 show "Swipe" hint for a few px; right edge cut); at 360px all 59 three-column tables overflow | ≤720px: cells of tables with exactly 3 columns get min-width 96px (2-col and 4+-col tables untouched) | style.css | 390px: 0 three-column tables overflow, hints hidden; 4+/2-col tables and 1280px identical; text not clipped; QA 0 errors, axe 0 | narrower columns → some tables a little taller (≈20–100px). Revert commit |

Only one change this run. Sources-box link text parked (needs scripts/ change, owner's call).

## 2026-11-11
Baseline QA: 103 pages, 0 errors, 0 overflow at 390/1280, 0 axe rules (no regressions).

| # | Pri | Problem (fact) | Plan | Files | Acceptance | Risk / rollback |
|---|---|---|---|---|---|---|
| 1 | P2 | At 360px (small Android) 6 pages scroll sideways: 2 zh guides (+24/+20px, unbreakable yen list), 4 es pages (+1px, header) | ≤380px only: `overflow-wrap: break-word` on article p/li; header gap 12→8px | style.css | 360px: 0 pages overflow; 390/1280: no element size change; tables unchanged; header on one row; QA 0 errors, axe 0 | one price may split across lines at 360px on the 2 zh pages (better than sideways scroll). Revert commit |
| 2 | P2 | qa_check.py only tested 390/1280, so 360px overflow went unnoticed | add 360px (overflow + JS errors only); overflow threshold `> width` (was `> width+1`, missed the 1px es case) | docs/ai-team/tools/qa_check.py | old CSS → 6 pages flagged at 360; new → 0 | longer run (~+1.5 min). Revert commit |

Parked: site.js tabindex/hint tolerance alignment (a 2px tolerance for tabindex could trigger axe scrollable-region-focusable on 1–2px overflow; no user-visible gain shown).

## 2026-11-25
Baseline QA: 133 pages, 0 errors, 0 overflow at 360/390/1280, 0 axe rules (no regressions).

| # | Pri | Problem (fact) | Plan | Files | Acceptance | Risk / rollback |
|---|---|---|---|---|---|---|
| 1 | P2 | On phones 63 tables (4–5 columns, 57 pages) are cut exactly at a column border and look complete; the hidden column is often "Best for" (the recommendation) | site.js adds class `more-right` while columns remain to the right (updated on scroll/resize); style.css fades the right 44px with a mask (to 12% opacity). Keyboard focus shows the table unfaded (mask would hide the focus outline) | site.js, style.css | fade shows only on tables that scroll and disappears at the end of the scroll; no change on tables that fit / at 1280px; focus outline visible; QA 0 errors, axe 0 | last ~44px of the visible column is faded until the reader swipes (content still reachable). Without JS nothing changes. Revert commit |

Only one change this run. Parked items unchanged (see next-actions.md).

## 2026-11-28
Baseline QA: 140 pages, 0 errors, 0 overflow at 360/390/1280, 0 axe rules (no regressions).

| # | Pri | Problem (fact) | Plan | Files | Acceptance | Risk / rollback |
|---|---|---|---|---|---|---|
| 1 | P2 | At 320px (WCAG reflow width / 400% zoom) 9 of 140 pages scroll sideways: 8 Spanish pages push the ES language button 37px off-screen (also at 341–359px); 1 EN h1 has a 6px-too-long word | style.css: ≤359px header links may wrap (`white-space: normal; word-break: keep-all`, child selector so the language list is untouched); ≤380px `overflow-wrap: break-word` on article h1–h3 | style.css | 320/340/350/359: 0 pages overflow; 360/390/720/1280: 0 measured differences; one-line links keep their height; QA 0 errors, axe 0 | es header 62→67px at <360 (two-line link); Kyoto h1 breaks mid-word at 320 (better than sideways scroll). Revert commit |
| 2 | P2 | qa_check.py never tested 320px, so this went unnoticed | add 320px (overflow + JS errors only) | docs/ai-team/tools/qa_check.py | old CSS → flagged; new → 0 | run ~1.5 min longer. Revert commit |

## 2026-12-02
Baseline QA: see monitoring.md (no regressions expected; article-only commits since 11-28).

| # | Pri | Problem (fact) | Plan | Files | Acceptance | Risk / rollback |
|---|---|---|---|---|---|---|
| 1 | P2 | In Windows High Contrast (forced colours) the selected filter chip and the current section link look unselected (state shown only by background / box-shadow, which forced colours remove) | `@media (forced-colors: active)`: selected chip `forced-color-adjust: none` + Highlight/HighlightText; current section link 3px underline | style.css | forced colours: selected chip filled, current section underlined (screenshots); normal mode: no change at all (media query does not match), QA 0 errors, axe 0 | only affects users with forced colours on. Revert commit |

Only one change this run: no other fact-based problem found.

## 2026-12-05
**P2 (chosen, 1 item): JR Pass calculator selected pass length invisible in forced colours**
- Fact: in forced colours the selected 7/14/21-day button had the same colours as the others (measured: all rgb(255,255,255)/black, light HC).
- Files: style.css (new `@media (forced-colors: active)` block). The inline style in the article pages was not touched.
- Expected effect: Windows High Contrast users see which pass length the calculator uses. No change in normal mode.
- Risk: the inline page style has equal specificity and comes later, so the rule needs `:root` in front to win (forced colours only).
- Pass: only the pressed button uses Highlight/HighlightText in light and dark HC, the focus outline stays visible, and the calculator still works. qa_check shows 0 errors and axe 0 rules.
- Rollback: `git revert <commit>`.

## 2026-12-09
Baseline QA: 172 pages, 0 errors, 0 overflow at 320/360/390/1280, axe 0 rules (no regressions).

| # | Pri | Problem (fact) | Plan | Files | Acceptance | Risk / rollback |
|---|---|---|---|---|---|---|
| 1 | P2 | Printed / saved-as-PDF guides: "Skip to content" prints over article text at the bottom of every page; header prints pale grey with useless menus; booking-button text near invisible | one `@media print` block: hide .skip-link, nav.site-nav, .section-nav; header static, logo black; sponsored buttons black text, no shadow/gloss | style.css | no "Skip to content" text in PDFs (EN/zh/index); no text covered; nothing but menu words removed; screen screenshots byte-identical; QA 0 errors, axe 0 | print only (menus not printed). Revert commit |

Parked: dark table header rows printing pale without backgrounds (next-actions).

## 2026-12-12
Baseline QA: 179 pages, 0 errors, 0 overflow at 320/360/390/1280, axe 0 rules (no regressions).

| # | Pri | Problem (fact) | Plan | Files | Acceptance | Risk / rollback |
|---|---|---|---|---|---|---|
| 1 | P2 | Printed / PDF guides: table header row prints pale grey (white text, background dropped); a header row can be left alone at the bottom of a page | `@media print`: th black text, no background, 2px black bottom border; tr `break-inside: avoid`; first row `break-after: avoid` | style.css | header text dark in PDFs; header kept with first row; words in PDFs unchanged; screen screenshots byte-identical; QA 0 errors, axe 0 | prints may gain a page where rows no longer split; dark header bar also gone with backgrounds on. Revert commit |

Only one change: no other fact-based problem found. Parked: top-page yellow buttons printing yellow on white (low value).

## 2026-12-16
Baseline QA: 192 pages, 0 errors, 0 overflow; axe NEW rule landmark-complementary-is-top-level on 88 pages (regression since 12-12).

| # | Pri | Problem (fact) | Plan | Files | Acceptance | Risk / rollback |
|---|---|---|---|---|---|---|
| 1 | P2 | New axe rule on 88 English articles: the "About the author" `<aside>` is a page-level landmark nested inside the guide (screen readers list an extra "complementary" landmark). The HTML is rewritten by scripts/author_box.py (outside AI-team scope) | site.js sets `role="note"` on `aside.author-box` without a role (note is an allowed role for aside) | site.js | axe 0 rules on all pages, no aria-allowed-role; node --check OK | none visible. Proper fix = owner changes `<aside>` to `<div>` in scripts/author_box.py (then the JS line does nothing). Revert commit |
| 2 | P2 | With WCAG 1.4.12 text spacing, Spanish "Sobre nosotros" pushes the language button off a 390px screen (12 pages, page 434px wide) | menu links may wrap at any width (`nav.site-nav > a { white-space: normal; word-break: keep-all }`, was ≤359px only) — they only wrap when they don't fit | style.css | text spacing @390/768/1280: language button on screen on all pages; normal spacing: header identical except where it didn't fit before; QA 0 errors, axe 0 | es at 360–374px: "Sobre nosotros" now on two lines, header 62→67px (as at <360). Revert commit |

## 2026-12-19
Baseline QA: 199 pages, 0 errors, 0 overflow at 320/360/390/1280, axe 0 rules (no regressions).

| # | Pri | Problem (fact) | Plan | Files | Acceptance | Risk / rollback |
|---|---|---|---|---|---|---|
| 1 | P2 | Keyboard users: links focused with Tab/Shift+Tab are scrolled under the sticky header (fully hidden on articles, partly on 47–61 top-page stops) or under the floating "↑ Contents" button (WCAG 2.2 SC 2.4.11) | `a[href], button, summary, [tabindex="0"] { scroll-margin-top: 128px; scroll-margin-bottom: 80px }` (same 128px already used for headings) | style.css | focus loops: 0 fully hidden, partly hidden ≈0; screenshots unchanged; anchor/hash jumps land at the same place; mouse clicks don't scroll; QA 0 errors, axe 0 | only changes where the browser scrolls when focus moves by keyboard. Revert commit |

Only one change: no other fact-based problem found this run.

## 2026-12-23
### P1-a: restore the standard header on sunrise-seto-izumo-sleeper-train (shared-header HTML fix)
- Fact: 4 header links → page 456–460px wide at 320–390px, language button off-screen; qa_check 3 errors + axe color-contrast 1.
- Files: articles/sunrise-seto-izumo-sleeper-train.html (header `<nav class="site-nav">` only; article text, links, credits unchanged).
- Effect: header matches all other pages; language menu reachable on phones. Risk: none (Privacy/Contact stay in footer).
- Pass: qa_check 0 errors, axe 0; EN button on screen @320/360/390. Rollback: git revert.
### P1-b: safety net in style.css — at ≤480px hide header links after the 2nd (`nav.site-nav > a:nth-of-type(n+3)`)
- Fact: the same 4-link header could be produced again by a future article; nothing currently stops the overflow.
- Effect: phones never lose the language button to extra header links; desktop unchanged; 2-link pages unaffected.
- Risk: those links hidden from the phone header only (still in footer). Pass: injected 4-link header stays 390px wide. Rollback: git revert.

## 2026-12-26
| # | Priority | Fact found | Plan | Files | Acceptance | Risk / rollback |
|---|---|---|---|---|---|---|
| 1 | P2 | Header language menu stays open on Escape and after Tab leaves it; the 275px menu then covers the next focused links (390 and 1280, all pages) | site.js: Escape on the switcher closes it and puts focus back on the button; `focusout` to an element outside the switcher closes it (null relatedTarget ignored → existing click-outside handler stays in charge, so Safari link clicks still work) | site.js | Escape closes + focus on button; Tab past last link closes; Shift+Tab inside keeps open; mouse/touch open, navigate, click-outside unchanged; qa_check 0 errors, axe 0; node --check OK | Low: keyboard-only change. Revert commit |

## 2026-12-30
Baseline QA: 234 pages, 0 errors, 0 overflow at 320/360/390/1280, axe 0 rules (no regressions).

| # | Pri | Problem (fact) | Plan | Files | Acceptance | Risk / rollback |
|---|---|---|---|---|---|---|
| 1 | P2 | Phones held sideways: the sticky header uses 106–108px of a 375–390px tall view (28%) on EN pages, leaving ~6 lines of text | `@media (max-height: 500px) and (orientation: landscape)`: header `position: static`; heading/focus `scroll-margin-top` 128px → 16px there (no header to clear) | style.css | landscape 844×390/667×375: header static, anchor jump lands at 16px, no focused link hidden; portrait/desktop: header sticky, screenshots byte-identical, jumps still at 128px; language menu and "↑ Contents" work; QA 0 errors, axe 0 | landscape phones must scroll up (or use "↑ Contents") to reach the menu; short desktop windows (<500px tall) also get a non-sticky header. Revert commit |

Only one change: target-size check found nothing to fix.

## 2027-01-02
Baseline QA: 238 pages, 0 errors, axe 0 rules (no regressions).

| # | Pri | Problem (fact) | Plan | Files | Acceptance | Risk / rollback |
|---|---|---|---|---|---|---|
| 1 | P2 | Thai articles show "Updated 2 ม.ค. 2570" (Buddhist year) next to "checked October 2026" in the article text: two calendars on one screen | site.js readinfo: locale `th-TH-u-ca-gregory` for th only | site.js | th readinfo shows 20xx, no 25xx; en/fr/de/es/zh text identical before/after; no overflow 320/360/390; qa_check 0 errors, axe 0; node --check OK | Very low; browsers that ignore the calendar tag fall back to the old output. Revert commit |
Held: Thai h1 mid-word break (article text, owner's call); Thai heading line-height 1.08 (needs real Thai fonts to judge).
