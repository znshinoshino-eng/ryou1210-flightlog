# Research log (Agent 1)

## 2026-10-25 (first run)
**Looked at**
- japan-guide.com, shinkansen page (https://www.japan-guide.com/e/e2018.html), checked 2026-10-25 via a summarising fetch tool.
  Good: breadcrumb, "on this page" contents near the top, question-style subheadings, related-page sub-navigation.
  Compared with us: we already have breadcrumb, contents box, short answer box (added 10-24) and related guides. Nothing new to copy this time.
- axe-core rule *scrollable-region-focusable* (https://dequeuniversity.com/rules/axe/4.10/scrollable-region-focusable), checked 2026-10-25.
  Scrollable areas must be reachable by keyboard (WCAG 2.1.1). Fix: `tabindex="0"` on the scrolling element.

**Applicable ideas** → keyboard-reachable wide tables (done); unique names for menus (done).
Later candidates: question-style subheadings are article content (out of our scope).

**Limits**: the fetch tool summarises pages with a small model, so its suggestions are hints, not facts.
No Lighthouse/real-device run this time.

## 2026-10-28
**Looked at (own site, local headless Chromium, photos blocked)**
- Top page and 2 guides (nikko-day-trip-from-tokyo, taxis-in-japan) at 390px and 1280px.
  - Desktop 1280×800: the top-page photo is 1000×400 (5:2); the first guide section heading starts at y≈945, so no guide,
    filter or section heading is on the first screen. Guide pages already use a shorter 2:1 photo (10-21).
  - Tap-target sweep of all 80 pages at 390px (links/buttons/summary, inline text links excluded): the "Why we link to Klook"
    toggle is 23px tall on 66 pages; photo-credit links are 16px tall but are inline caption text (exempt); breadcrumb 24px (OK).
  - Nikko 4-column table overflows (468 vs 356px) and the swipe hint shows — works as designed.
- W3C technique C42 (https://www.w3.org/WAI/WCAG22/Techniques/css/C42.html), checked 2026-10-28: SC 2.5.8 asks for 24×24 CSS px
  targets (or enough spacing); padding/min-height on the target is the usual fix. The W3C Understanding page for 2.5.8 could not
  be fetched this run (permission prompt timed out) — summary came from the technique page via a summarising fetch tool.
**Limits**: the 23px toggle likely already passes 2.5.8 through its spacing exception; the fix is for comfort on phones (~44px), not a compliance failure.

## 2026-11-01
**Looked at (own site, local headless Chromium, photos blocked)**
- Top page, tax-free-refund-japan-airport (new 10-31) and welcome-suica-guide at 390×844 and 1280×800. No new layout problem seen:
  header fits, short-answer box and filters as before.
- QA baseline: 89 pages (+9 since 10-28), 0 errors. axe empty-table-header went 4 → 5 pages: the new tax-free guide also has an
  empty top-left `<th>` (same pattern as nara, night-bus, welcome-suica en/zh). All 5 are the first cell of the first row.
- W3C WAI tables tutorial, "Tables with two headers" (https://www.w3.org/WAI/tutorials/tables/two-headers/), checked 2026-11-01
  via a summarising fetch tool: its example marks the empty corner cell as `<td></td>`, not `<th>`.
**Applicable idea** → turn an empty corner `<th>` into `<td>` with site.js (no article HTML change), keep the dark look with CSS.
**Limits**: fetch tool summary only; no screen-reader test on a real device.

## 2026-11-04
**Looked at (own site, local headless Chromium, photos blocked)**
- Top page, finding-your-platform-japan-stations (new 11-03) and onsen-towns-by-train-from-tokyo at 390×844 and 1280×800.
  No layout problem: header fits, short-answer box, contents, tables with swipe hint, "Keep reading", footer as before.
- QA baseline: 96 pages (+7 since 11-01), 0 errors, 0 axe rules.
- Wide-table sweep at 390px: 25 tables on 24 guides show the swipe hint; all really overflow (most 468 vs 356px).
  contactless-credit-card-trains (366/356) and hiroshima-miyajima (368/356) overflow only 10–12px — hint is correct but borderline (not acted on).
- Keyboard: no "skip to content" link on any page. Keyboard users press Tab 7–8 times (EN, logo + menu + 4 section links)
  before reaching anything inside `<main>` on every page (4–5 times on translated pages). Every page has exactly one `<main class="wrap">`.
- W3C technique G1 (skip link, WCAG 2.4.1 Bypass Blocks; https://www.w3.org/WAI/WCAG22/Techniques/general/G1): fetch was not
  approved in time (unattended run), so not re-read this run. The site already passes 2.4.1 through the `<main>` landmark; a visible-on-focus
  skip link is the common extra for sighted keyboard users (from general knowledge, not a fetched source).
**Applicable idea** → add a skip link with site.js (no HTML change to 96 pages).
**Limits**: no external source fetched this run; no real devices or screen reader.

## 2026-11-08
**Looked at (own site, local headless Chromium, photos blocked)**
- Top page, japanese-kitchen-knife-take-home (new 11-06) and tokyo-rush-hour-guide at 390×844 and 1280×800. Header, short-answer box,
  contents, sources box, "Keep reading" and footer as before; no layout problem.
- QA baseline: 97 pages (+1 since 11-04), 0 errors, 0 axe rules.
- Wide-table sweep at 390px (watch item from 11-04): 3-column tables that overflow by only a few px grew from 2 to 6
  (knife 5px, zh/shinjuku-station 7, contactless 10, hiroshima 12, kyoto-osaka-getting-around 1, where-to-stay-kyoto 1).
  The knife table shows the swipe hint while its right edge is cut by 5px. Cause: phone cells have min-width 120px (first column 108–132px),
  so 3 columns need ≥348px + content in a 356px box. At 360px (small Android) 59 of 59 three-column tables overflowed (mostly 22px).
- Experiment (CSS injected, not committed): min-width 96px for cells of 3-column tables only → 390px: 0 overflow; 360px: 56 of 59 fit.
- Sources boxes (generated by scripts/) use URL fragments as link text ("20", "001291790.pdf", "page01 000001 00027") — unclear link purpose
  (WCAG 2.4.4). Out of our scope (scripts/ and article HTML) → noted for the owner in next-actions.md.
**Limits**: no external source fetched this run (findings are measurements of our own pages); no real devices.

## 2026-11-11
**Looked at (own site, local headless Chromium, photos blocked)**
- Top page and the new guide narita-or-haneda-which-airport (added 11-11) at 390×844 and 1280×800, plus zh/welcome-suica-guide.
  Header, short-answer box, contents button, tables as before; no layout problem at 390/1280.
- QA baseline: 103 pages (+6 since 11-08), 0 errors, 0 axe rules.
- 360px sweep (open item from 11-08): 6 pages scroll sideways. Causes measured element by element:
  zh ic-cards (+24px) and zh welcome-suica (+20px): the run "¥1,000、¥2,000、¥3,000、¥4,000、¥5,000 或 ¥10,000" has no line-break
  opportunity in Chromium (、 followed by ¥), so the list item / paragraph is wider than the column (not a table problem).
  4 es pages (+1px): logo + 12px gap + "Sobre nosotros" + ES button = 361px.
- Tested options (CSS injected, not committed): `line-break: loose` → no effect; `line-break: anywhere` → fixes but breaks inside every
  number; `overflow-wrap: break-word` on p/li → fixes, only acts on the overlong run (can split one price, e.g. "¥5 / ,000", at 360px).
  On table cells it also moved a comma onto its own line (narita table) → excluded cells. Inserting `<wbr>` in the article text would
  wrap between whole prices but is an article-text change (out of scope).
**Limits**: no external source fetched this run (findings are measurements of our own pages); no real devices.

## 2026-11-25
**Looked at (own site, local headless Chromium, photos blocked)**
- Top page, kansai-passes-compared (new 11-25) and big-suitcase-shinkansen-160cm-rule (new 11-24) at 390×844 and 1280×800.
  Header, short answer, contents, Klook disclosure, buttons, footer as before; no layout problem.
- QA baseline: 133 pages (+30 since 11-11, mostly translations), 0 errors, 0 overflow at 360/390/1280, 0 axe rules.
- Table sweep at 390px: 63 tables with 4–5 columns on 57 pages scroll sideways (e.g. 468px wide in a 356px box; 0 at 1280px).
  On these the hidden column is cut off exactly at a column border, and the table still shows a closed right border with a rounded
  corner, so it looks complete. The only cue is the grey "Swipe the table…" line above. The hidden column is often the
  recommendation itself ("Best for" on kansai-passes-compared and shinkansen-how-to-ride), so a reader can miss the answer.
- Common pattern for scrollable tables: show that content continues past the edge (fade/shadow at the cut edge) in addition to text.
**Limits**: no external source fetched this run (finding is a measurement of our own pages); no real devices.

## 2026-11-28
**Looked at (own site, local headless Chromium, photos blocked)**
- Top page, shirakawa-go-bus-takayama-kanazawa and tokyo-disney-resort-by-train (both new since 11-25) at 390×844 and 1280×800.
  Header, short answer, tables (4-column table shows hint + right-edge fade as designed), sources, Keep reading, footer: no layout problem.
- axe with WCAG 2.2 AA + best-practice tags (wider than the default run) on 5 pages: 0 violations.
- New angle: WCAG 2.1 SC 1.4.10 Reflow uses 320 CSS px (= 1280px screen at 400% zoom); we only tested 360+. Sweep of 140 pages at 320px:
  9 pages scroll sideways. 8 Spanish pages (es/index + 7 es guides): logo + "Sobre nosotros" + ES button = 357px, so the language button
  is 37px off-screen (also true at 341–359px). articles/where-to-stay-kyoto-first-trip: h1 word "Shijo/Kawaramachi" 6px too wide.
- Noted (article content, out of scope): tokyo-disney-resort-by-train has category tag "Sightseeing" but the meta line says "Transit guide".
**Source**: WCAG 2.1 Understanding 1.4.10 Reflow (w3.org/WAI/WCAG21/Understanding/reflow), known criterion, not re-fetched this run (checked 2026-11-28 from prior knowledge).
**Limits**: no real devices; headless Chromium fonts differ from Google Fonts (blocked), so widths can differ by a few px on real phones.

## 2026-12-02
**Looked at (own site, local headless Chromium, photos blocked)**
- Top page, himeji-castle-day-trip-from-osaka-kyoto and arriving-in-japan-immigration-customs-visit-japan-web (both new since 11-28)
  at 390×844 and 1280×800. Header, short answer, tables (3-column, fit), Klook box, sources: no layout problem.
- Target size (WCAG 2.2 SC 2.5.8, 24×24 CSS px) on 6 pages × 390/1280, excluding inline links in text: all controls ≥24px
  (smallest: breadcrumb "Articles" 50×24). No action.
- Reduced motion: already handled (style.css `prefers-reduced-motion` rules). No action.
- New angle: Windows High Contrast / forced colours (Playwright `forcedColors: 'active'`). Forced colours drop author background
  colours and box-shadows. Result: (1) on the top page the selected filter chip ("All" or e.g. "Hakone & Fuji", `aria-pressed="true"`)
  looks exactly like the unselected ones — the selection is shown only by a black background; (2) the current section in the dark
  bar ("Sightseeing" on a Sightseeing guide, `aria-current="true"`) is shown only by colour + inset box-shadow, so it is not marked.
  Everything else stays readable (borders on cards/short answer, link underlines, ✓ in the language menu).
**Source**: WCAG 2.1 SC 1.4.11 Non-text Contrast / 1.4.1 Use of Color and MDN "forced-colors" media feature (system colours Highlight /
  HighlightText; `forced-color-adjust: none`) — known references, not fetched this run (WebFetch not available in this session; checked 2026-12-02 from prior knowledge).
**Limits**: emulated in headless Chromium, not a real Windows machine; no real devices.

## 2026-12-05
**Looked at (own site, local headless Chromium, photos blocked)**: top page and contactless-credit-card-trains-japan at 390/1280 (qa_check
screenshots). There were no layout problems. Followed up next-actions #12: JR Pass calculator (6 languages) in forced colours (Playwright `forcedColors:'active'`,
light + dark). Confirmed: once focus leaves, the selected pass length ("14 days", `aria-pressed="true"`) looks identical to 7/21 days, because
the page's inline `<style>` marks it only by background. It's the same pattern as the 12-02 filter chips.
**Source**: WCAG 2.1 SC 1.4.1 Use of Color / MDN forced-colors (system colours Highlight/HighlightText). These are known references and were not fetched this run (checked 2026-12-05).
**Limits**: emulated in headless Chromium, not a real Windows machine.

## 2026-12-09
**Looked at (own site, local headless Chromium, photos blocked)**: top page, ghibli-museum-tickets-mitaka (new) and japan-rail-passes-worth-it at
390/1280: no layout problem. Baseline qa_check: 172 pages, 0 errors, axe 0. Followed up next-actions #14: the only article-local inline
`<style>` widget is the JR Pass calculator (6 languages), already handled 12-05 → closed.
- New angle: printing / "Save as PDF" (travellers keep guides offline). Chromium print to A4 with backgrounds off (browser default):
  (1) the hidden "Skip to content" link (position: fixed) printed at the bottom of EVERY page, on top of a line of article text
  (pdftotext: "SkipClosed"; index printed it 11 times); (2) header logo/menus printed as pale grey (white text, background dropped) and the
  menus are useless on paper; (3) Klook booking buttons printed as near-invisible white text with a shadow.
- Also seen (not fixed): dark table header rows print as pale grey text without backgrounds; top-page yellow jump buttons/chips are yellow on white.
**Source**: browser behaviour measured with Playwright page.pdf; MDN @media print / CSS paged media and the browser "Background graphics"
  default (off) — known references, not fetched this run (checked 2026-12-09 from prior knowledge).
**Limits**: headless Chromium only (Safari/Firefox print engines not tested); fonts differ from Google Fonts (blocked).

## 2026-12-12
**Looked at (own site, local headless Chromium, photos blocked)**: top page and contactless-credit-card-trains-japan (qa_check shots) and
the new where-to-stay-nagoya-first-trip at 390/1280: no layout problem. Baseline qa_check: 179 pages, 0 errors, axe 0.
- Followed up next-actions #16 (print): Playwright page.pdf A4, backgrounds off. Table header cells compute white text on rgb(27,29,32);
  printed they come out pale grey (rasterized japan-rail-passes-worth-it p.2). Also the header row of that table was printed alone at the
  bottom of page 2 with its rows on page 3. 144 of 163 table pages have no `<thead>`, so the header row is not repeated on the next page.
**Source**: measured browser behaviour; CSS Fragmentation (break-inside / break-after) and MDN @media print — known references, not fetched
  this run (checked 2026-12-12 from prior knowledge).
**Limits**: headless Chromium A4 only; no Safari/Firefox/Letter; photos blocked so real page breaks differ.

## 2026-12-16
**Looked at (own site, local headless Chromium, photos blocked)**: top page and coin-lockers-luggage-storage-japan (qa_check shots, 390/1280), es ekiben guide at 360/390/1280: no layout problem in normal mode.
- Baseline qa_check: 192 pages, 0 errors, but axe shows a NEW rule: landmark-complementary-is-top-level on 88 pages = every English article. Cause: the
  "About the author" `<aside class="author-box">` added by the owner's commit ab13327 (2026-12-13, scripts/author_box.py, rewritten on every run) sits inside the article.
- New angle: WCAG 2.1 SC 1.4.12 Text Spacing. Injected the standard override (line-height 1.5, letter-spacing .12em, word-spacing .16em, paragraph spacing 2em)
  on all 192 pages at 390/1280: no clipped text (no overflow:hidden boxes cut), but 15 pages scroll sideways at 390px: 12 Spanish pages (language button pushed
  to 434px, i.e. off-screen = menu unreachable), 2 zh guides (known unbreakable yen list in article text, next-actions #1), 1 en Kyoto guide (+1px).
**Source**: WCAG 2.1 SC 1.4.12 Text Spacing (the four override values are the SC's own numbers) and axe-core rule docs — known references, not fetched this run (checked 2026-12-16 from prior knowledge).
**Limits**: headless Chromium; fonts are fallbacks (Google Fonts blocked), so real widths differ by a few px.

## 2026-12-19
**Looked at (own site, local headless Chromium, photos blocked)**: top page and big-suitcase-shinkansen-160cm-rule (qa_check shots, 390/1280): no new layout problem. Baseline qa_check: 199 pages, 0 errors, axe 0.
- New angle: WCAG 2.2 SC 2.4.11 Focus Not Obscured (Minimum, AA) with the sticky header (~106–108px EN incl. section bar, 62–67px other languages).
  Shift+Tab from page end: focused links scrolled into view end up under the header — fully hidden: coin-lockers 1 @390 / 3 @1280, rail-passes 2 / 2;
  partly hidden: index 47 @390 / 61 @1280. Tab forward: 13 top-page cards partly under the header @1280, and 1–2 links under the floating "↑ Contents" button @390 on articles.
  The existing `scroll-margin-top: 128px` only covers headings/sections (anchor jumps), not focusable elements.
**Source**: measured with Playwright keyboard loops. W3C Understanding SC 2.4.11 fetch failed (permission not answered); SC text and the CSS scroll-margin/scroll-padding technique
  cited from prior knowledge (checked 2026-12-19).
**Limits**: headless Chromium only (Safari/Firefox focus-scroll alignment may differ); fallback fonts.

## 2026-12-23
**Looked at (own site, local headless Chromium, photos blocked)**: top page, big-suitcase-shinkansen-160cm-rule (qa_check shots), sunrise-seto-izumo-sleeper-train and the new shinkansen-green-car-vs-ordinary at 390/1280.
- Baseline qa_check: 213 pages, **3 errors** (new regression): sunrise-seto-izumo-sleeper-train scrolls sideways at 320/360/390 (page 456–460px), plus axe color-contrast 1 on its language button (button rendered off-screen).
- Cause: that article (owner's article commit 59a85b8, 2026-12-22) has a 4-link header (Articles, About, Privacy & Disclosure, Contact); the other 217 HTML pages have the standard 2 links. Screenshot @390: "Contact" cut off, language button not visible = language menu unreachable on phones. Privacy/Contact are already in the page footer.
- shinkansen-green-car-vs-ordinary @390: no layout problem.
**Source**: measured only (own site); no external page fetched this run (checked 2026-12-23).
**Limits**: headless Chromium; fallback fonts (Google Fonts blocked).

## 2026-12-26
**Looked at (own site, local headless Chromium, photos blocked)**: top page, big-suitcase-shinkansen-160cm-rule (qa_check shots), new limited-express-tickets-japan and zh/index at 390/1280.
Baseline qa_check: 220 pages, 0 errors, axe 0. New articles since 12-23 all have the standard 2-link header.
- New angle: keyboard behaviour of the header language menu (`<details class="lang-switch">`, built by site.js). Measured with Playwright on 2 pages × 390/1280:
  Escape did NOT close the open menu; after Tab moved focus past the menu (8 Tabs) it stayed open (150×275px, absolute) over the section bar and article top,
  covering the links that receive focus next (screenshot limited-390: menu over "Sightseeing"/h1 while focus is on the section bar). Only a mouse click outside closed it.
**Source**: WAI-ARIA Authoring Practices disclosure/menu-button patterns (Escape closes and returns focus) and WCAG 2.2 SC 2.4.11 Focus Not Obscured — known references,
  not fetched this run (checked 2026-12-26 from prior knowledge).
**Limits**: headless Chromium only; Safari does not focus links on click (relatedTarget null), so the fix ignores null relatedTarget.

## 2026-12-30
**Looked at (own site, local headless Chromium, photos blocked)**: top page, big-suitcase-shinkansen-160cm-rule (qa_check shots), new kaiyukan-umeda-sky-building-osaka-amazing-pass and sagano-train-hozugawa-boat-arashiyama-day at 390/1280. Baseline qa_check: 234 pages, 0 errors, axe 0. No new layout problem; new articles use the standard 2-link header.
- New angle 1: phone held sideways (landscape). Sticky header (logo bar + section bar) measured after scrolling: 108px of 390px at 844×390 and 106px of 375px at 667×375 = **28% of the view** on EN pages (zh 62px = 16–17%); portrait 390×844 only 13%. Real phones also lose height to browser bars, so the share is higher there. Screenshot 844×390: only ~6 lines of text visible below the header.
- New angle 2: WCAG 2.2 SC 2.5.8 target size on 3 pages × 390/1280: no non-inline target under 24×24px (only an inline "More about how we choose links" link, 19px tall, isolated → spacing exception). Nothing to fix.
- Already handled (checked, not repeated): prefers-reduced-motion (style.css 322, 654).
**Source**: measured only; common practice of un-sticking headers on short viewports and WCAG 1.4.10 Reflow note on sticky content — from prior knowledge, not fetched this run (checked 2026-12-30).
**Limits**: headless Chromium; fallback fonts; real phone browser bars not simulated.

## 2027-01-02
**Looked at (own site, local headless Chromium, photos blocked)**: top page, new naoshima-by-ferry-uno-takamatsu, th/index and the new th/articles/contactless-credit-card-trains-japan at 390/1280. Baseline qa_check: 238 pages, 0 errors, axe 0.
- New angle: Thai pages. The "Updated …" line that site.js adds used the Thai default calendar (Buddhist era): "อัปเดตเมื่อ 2 ม.ค. 2570", right under the article's own "ตรวจสอบเมื่อตุลาคม 2026" (Gregorian). All 15 Thai articles write years as 2026 (grep), so the same screen showed two calendars, 543 years apart.
  `toLocaleDateString("th")` → "2 ม.ค. 2570"; `"th-TH-u-ca-gregory"` → "2 ม.ค. 2027" (Node/Chromium, measured).
- Thai line breaking: th h1 @1280 breaks the loanword "คอนแทคเลส" as "คอนแทคเล / สบ้าง" (browser dictionary). Article text → owner's call, not changed.
- next-actions #24 re-measured (70-Tab loop, Kaiyukan article, 390×844 and 1280×800, excluding header/section-bar items themselves): 0 focus stops under the sticky header → earlier "1 stop" was a measurement artefact. Closed.
**Source**: measured only; Unicode CLDR calendar extension "-u-ca-gregory" (BCP 47) from prior knowledge, not fetched this run (checked 2027-01-02).
**Limits**: headless Chromium with fallback Thai font (Loma); real phones use Thonburi / Noto Sans Thai.
