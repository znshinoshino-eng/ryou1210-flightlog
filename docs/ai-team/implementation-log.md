# Implementation log (Agent 3)

## 2026-10-25
- style.css: phones ≤480px hide `nav.site-nav > a:first-child`; `article.post table:focus-visible` outline.
- site.js: table check sets/removes `tabindex="0"` when a table scrolls sideways; ResizeObserver re-check
  (fonts can change width after load); translated aria-labels for `nav.site-nav` and `nav.hero-links`.
- docs/ai-team/ created (this folder) + tools/qa_check.py.
- Commands: `node --check site.js` (OK); `python3 docs/ai-team/tools/qa_check.py --axe …` (see qa-results.md).
- Fix rounds: 2 (QA found 2 pages where a table overflowed by ≤2px but got no tabindex → made the tabindex check strict).

## 2026-10-28
- style.css (appended block "2026-10-28"): `@media (min-width:721px) .hero-pic img { aspect-ratio: 3/1 }`;
  `.why-klook { padding-top:0 }`, `.why-klook summary { padding: 11px 0 }`, `.why-klook summary:focus-visible` 3px outline.
- No site.js / HTML change (node --check not needed). `?v=` asset hashes are updated by the sitemap workflow (scripts/asset_versions.py).
- Commands: qa_check.py before/after; playwright measurements (hero height, first h2 top, summary size); screenshots read.
- Fix rounds: 1 (QA sub-agent: summary was 43.25px with 10px padding → 11px = 45.25px; added custom focus outline).

## 2026-11-01
- site.js (wide-table block): before adding swipe hints, an empty `<th>` that is the first cell of a table's first row is replaced
  by `<td class="corner">` (attributes copied). Affects 5 pages (nara, night-bus, tax-free-refund, welcome-suica en/zh).
- style.css (appended block "2026-11-01"): `article.post table td.corner { background: var(--sign); border-bottom: 1px solid var(--rule); }`.
- Commands: `node --check site.js` (OK); qa_check.py before/after; Playwright measurements and screenshots by the QA sub-agent.
- Fix rounds: 0.

## 2026-11-04
- site.js (after the menu-name block): skip-link block — translated text (en/fr/de/es/th/zh), `main.id="main"` and `tabindex="-1"` if missing,
  `<a class="skip-link" href="#main">` inserted first in `<body>`; returns early when there is no `<main>` or a skip link already exists.
- style.css (appended block "2026-11-04"): `.skip-link` fixed top-left, `transform: translateY(-200%)` until `:focus`; yellow box, dark bold text,
  white 3px focus ring; `main[tabindex="-1"]:focus { outline: none }`; `main#main { scroll-margin-top: 128px }`.
- Commands: `node --check site.js` (OK); qa_check.py before/after; Playwright Tab/Enter test on 5 pages × 2 widths; screenshots read.
- Fix rounds: 1 (QA P2: the focus ring was near-black and invisible on the dark header → changed to white; re-tested).

## 2026-11-08
- style.css (appended block "2026-11-08"): `@media (max-width:720px)` — `article.post table:has(tr > :nth-child(3)):not(:has(tr > :nth-child(4)))` th/td `min-width: 96px`.
  No site.js / HTML change (node --check not needed).
- Commands: qa_check.py before/after; Playwright measurement of all 3-column tables at 360/390 with the CSS injected (before committing); screenshots read.
- Fix rounds: 0.

## 2026-11-08 (2) — owner asked "直して" (fix the Sources link text); scripts/ change approved by the owner for this task
- scripts/sources_box.py: link text is the page's readable name only when the address reads like words; code-like addresses
  ("20", "001291790.pdf", "page01_000001_00027") now show "page 1", "page 2" … (translated: Seite, página, หน้าเว็บ, 網頁); PDFs get "(PDF)".
  Sub-sites are grouped under their operator (faq.westjr.co.jp → JR West); 15 more operator names (police, Japan Post, Keio, Tokyu …).
  PER_ORG 4 → 5 so grouping never drops a link (net: no link removed, ~20 official links from the existing comments now shown).
- Regenerated: 57 article pages (only lines inside the sources box changed; checked with git diff). Re-run is idempotent (0 pages updated).
- QA: qa_check.py 99 pages × 390/1280: exit 0, 0 errors, axe 0 rules; sources box screenshot at 390 read.

## 2026-11-11
- style.css (appended block "2026-11-11"): `@media (max-width:380px)` — `article.post p, article.post li { overflow-wrap: break-word }`;
  `header.site-header .wrap { gap: 8px }`. No site.js / HTML change (node --check not needed).
- docs/ai-team/tools/qa_check.py: also loads every page at 360px (overflow + JS errors; no axe/screenshots there); overflow threshold `sw > width`.
- Commands: qa_check.py before/after; Playwright sweep of 103 pages at 360 (6 → 0 overflowing); before/after size comparison of every
  table, article p/li and header at 360/390/1280 (only the 2 zh pages change, at 360 only); screenshots read.
- Fix rounds: 1 (QA round 1: first version applied break-word to all of article.post at every width → changed wrapping at 390 and a
  table cell; narrowed to p/li at ≤380px).

## 2026-11-25
- site.js (wide-table block): new `edge(t)` toggles class `more-right` when `scrollLeft + clientWidth < scrollWidth - 2`; called from
  `check()` (load/resize/ResizeObserver) and on each table's `scroll` (passive listener).
- style.css (appended block "2026-11-25"): `article.post table.more-right { mask-image: linear-gradient(to right, #000 calc(100% - 44px), rgba(0,0,0,.12)) }`
  (+ -webkit- prefix); `:focus-visible` removes the mask so the focus outline stays visible.
- Commands: `node --check site.js` → ok. Screenshots shinkansen-how-to-ride table @390 at scroll 0 (fade) and scrolled to end (no fade).
  `?v=` hashes are updated by the sitemap workflow (scripts/asset_versions.py), not by hand.
- After QA: added `@media print` rule removing the mask (QA P2 note: printed tables could keep the fade). Print-only, no screen change.

## 2026-11-28
- style.css (appended block "2026-11-28"): `@media (max-width:380px) { article.post h1,h2,h3 { overflow-wrap: break-word } }`;
  `@media (max-width:359px) { nav.site-nav > a { white-space: normal; word-break: keep-all; text-align: center } }`. No site.js / HTML change.
- docs/ai-team/tools/qa_check.py: widths (320, 360, 390, 1280); 320 = overflow + JS errors only (no axe/screenshots).
- Commands: Playwright 320px sweep of 140 pages with CSS injected (9 → 0 overflowing; only those 9 pages changed size); qa_check.py (sub-agent).
- Fix rounds: 1. QA round 1 (first version ≤340px, `nav.site-nav a`, line-height 1.15) found: zh 關於我們 broke mid-word; rule also centred
  the language-menu links; one-line links lost height (38→30px). I also measured es still overflowing at 341–359px.
  → child selector, keep-all, no line-height, breakpoint 359px. Round 2 passed.

## 2026-12-02
- style.css (appended block "2026-12-02"): `@media (forced-colors: active)` — `.filters button[aria-pressed="true"]` gets
  `forced-color-adjust: none; background: Highlight; color: HighlightText; border-color: Highlight`, and its `:focus-visible` outline
  `CanvasText`; `.section-nav a[aria-current="true"]` gets `text-decoration: underline 3px; text-underline-offset: 6px`. No site.js / HTML change.
- Commands: Playwright forced-colours screenshots (index after clicking a chip; himeji guide) before/after; focus check on selected chip
  (light: outline rgb(0,0,0), dark: rgb(255,255,255)); qa_check.py before/after.
- Fix rounds: 1. QA round 1 (sub-agent): `forced-color-adjust: none` also froze the focus outline at #f5c400 (1.64:1 on a white HC theme)
  → added `outline-color: CanvasText` for the selected chip's focus.

## 2026-12-05
- style.css (appended block "2026-12-05"): `@media (forced-colors: active)` — `:root .calc .seg button[aria-pressed="true"]` gets
  `forced-color-adjust: none; background: Highlight; color: HighlightText; border-color: Highlight`, and its `:focus-visible` gets `outline-color: CanvasText`.
  There is no site.js or HTML change.
- Commands: Playwright forced-colours measurement + screenshots (light/dark × 390/1280) before/after; qa_check.py before/after (sub-agent).
- Fix rounds: 1. The first version without `:root` lost to the page's inline `<style>` (same specificity, later in source). The selected button showed
  dark/yellow, which is nearly invisible on a black HC background. I added `:root` and re-measured: Highlight applied.

## 2026-12-09
- style.css: appended `@media print` block (13 lines): `.skip-link {display:none}`; header `position: static; background: none; color: #000`;
  `.brand, .brand span {color:#000}`; `nav.site-nav, .section-nav {display:none}`; `article.post a[rel~="sponsored"]` black text, no
  text-shadow/box-shadow, `::before` gloss hidden. No HTML, site.js or article change.
- Commands: Playwright page.pdf (A4, backgrounds off) before/after + pdftoppm, screen screenshots before/after (cmp: identical).
- Result: JR passes guide PDF no longer has the skip link over text; header black; Klook button text black.

## 2026-12-12
- style.css: new `@media print` block at the end — `article.post th, article.post th:first-child { background:none; color:#000; border-bottom:2px solid #000 }`,
  `article.post tr { break-inside: avoid }`, `article.post tr:first-child { break-after: avoid }`. No HTML, JS or article text changed.
- Commands: qa_check.py (baseline, exit 0); Playwright page.pdf before/after on japan-rail-passes-worth-it, kansai-passes-compared, index
  → th computed rgb(255,255,255)/rgb(27,29,32) → rgb(0,0,0)/transparent; page counts 6/8/25 unchanged; sorted words identical;
  rail-passes table header moved from bottom of p.2 to p.3 with its rows.

## 2026-12-16
- site.js (menu-names block): `aside.author-box:not([role])` gets `role="note"` (2 lines incl. comment). `node --check site.js` → OK.
- style.css: new block before the author-box rules: `nav.site-nav > a { white-space: normal; word-break: keep-all; text-align: center; }` at all widths.
- Commands: scratch textspacing.py (1.4.12 override, 192 pages × 390/1280) before; hdr.py header geometry for all 192 pages × 320/340/360/390/480/720/1280,
  old (git worktree of origin/main) vs new, normal spacing and with text spacing.
- Result: normal spacing — 12 of 1344 page/width combinations differ (es at 360: link wraps, header 62→67px); all others identical.
  Text spacing after: page overflow at 390 15→3 (2 zh article-text, 1 en Kyoto +1px); language button on screen at ≥390 on all pages.

## 2026-12-19
- style.css: new block before "Author box": `a[href], button, summary, [tabindex="0"] { scroll-margin-top: 128px; scroll-margin-bottom: 80px; }` (+4 lines). No HTML/JS change.
- Commands: qa_check.py before/after (both exit 0); Playwright focus loops (scratch focus.js / fwd.js), injected-CSS trial first, then real file.
- Result: Shift+Tab hidden/partly-hidden stops → only the off-screen skip link (by design) and 1 tall featured card @1280; Tab forward 0 under header / Contents button.

## 2026-12-23
- articles/sunrise-seto-izumo-sleeper-train.html: removed "Privacy & Disclosure" and "Contact" from the header nav (2 lines) so it matches the standard header; footer unchanged.
- style.css: appended `@media (max-width:480px){ nav.site-nav > a:nth-of-type(n+3){display:none} }` with comment.
- Commands: Playwright overflow probe (scratch ov.js) on the old HTML + new CSS → header no longer overflows (scrollWidth 320/360 = viewport); screenshots 390/1280. site.js not changed (no node --check needed).

## 2026-12-26
- site.js (language switcher IIFE): added `keydown` (Escape/Esc → close, `sum.focus()`) and `focusout` (relatedTarget outside box → close) listeners on `details.lang-switch`. 8 lines incl. comment. No CSS/HTML change.
- Commands: `node --check site.js` → OK; Playwright script (lang.js, scratch): before Esc → open:true, after 8 Tabs open:true; after Esc → open:false focus on summary, after 8 Tabs open:false.

## 2026-12-30
- style.css: new block at the end — `@media (max-height: 500px) and (orientation: landscape)` sets `header.site-header { position: static }` and `scroll-margin-top: 16px` for the same heading/section/toc and focusable selectors that use 128px elsewhere. +9 lines, no other file changed (site.js untouched, no node --check needed).
- Commands: python3 tools/qa_check.py (before/after), Playwright scripts in scratch (sticky height at 844×390, 667×375, 390×844; hash jump position; 60-Tab focus loop; screenshot compare 390/1280).
- Results: sticky header after scroll 108→0px (844×390), 106→0px (667×375), portrait 106px unchanged; hash jump 128→16px in landscape, 128px elsewhere; 390/1280 screenshots of 2 articles byte-identical.

## 2027-01-02
- site.js (readinfo "Updated" date): locale map gains `lang === "th" ? "th-TH-u-ca-gregory"`; +1 comment line. No CSS/HTML change.
- Commands: `node --check site.js` → OK; node Intl probe ("th" → 2570, "th-TH-u-ca-gregory" → 2027); qa_check.py before/after; Playwright screenshots (scratch shot.py) and Tab loop (tab.py).
