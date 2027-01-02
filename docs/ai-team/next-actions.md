# Next actions

1. P2 (owner's call, article text): on zh/ic-cards-suica-pasmo-icoca and zh/welcome-suica-guide the list "¥1,000、¥2,000、…¥10,000" can
   split inside a price at 360px ("¥5 / ,000"). Adding `<wbr>` after each 、 before ¥ in those articles would wrap between whole prices.
   Not done: article text is outside the AI team's scope.
2. P2 site.js table check: tabindex uses 0px tolerance, the hint 2px → a 1–2px overflow is focusable with no hint. Parked: making tabindex
   2px could trigger axe scrollable-region-focusable; no user-visible gain measured.
3. P2 Try a Lighthouse run (npm lighthouse + local Chromium) to get real performance/accessibility numbers before claiming any speed change.
4. P2 Desktop top page: the yellow sign's four jump buttons repeat the section bar right above. Consider hiding on desktop only if a measurement shows a clear gain.
5. P2 Floating "↑ Contents" button sits over the last line of text while scrolling on phones (seen 11-11, narita-or-haneda @390); it moves
   with scroll, so text is readable — check only if a page shows it covering something that never scrolls clear (e.g. footer links).
6. Done 12-02: forced colours (Windows High Contrast) show the selected filter chip and current section. Done 11-28: no sideways scroll at 320px (es header, long h1 word); qa_check.py tests 320px. Done 11-25: right-edge fade on tables with hidden columns. Done 11-11: no sideways scroll at 360px; qa_check.py tests 360px. Done 11-08: 3-column tables fit. Done 11-04: skip link. Done 11-01: empty table corner cells.
7. Note: the full qa_check.py run takes ~5–6 min (103 pages × 3 widths); use a long timeout (≥600 s).
8. P2 (idea, needs measurement): on phones some 4-column tables hide the "Best for" column; consider whether the hint line could name the
   hidden column(s). Only if it stays short in all 6 languages.
9. P2 (owner's call, article text): where-to-stay-kyoto-first-trip h1 breaks "Shijo/Kawaramac / hi" at ≤~330px; a `<wbr>` after "/" would
   break as "Shijo/ / Kawaramachi". Also tokyo-disney-resort-by-train: tag "Sightseeing" vs meta line "Transit guide" (pick one).
10. P2 (optional): wrapped header link uses body line-height 1.7 (header 62→67px at <360 on es). A line-height only for wrapped links
   would need JS or a per-language rule; not worth it unless it looks wrong on a real phone.
11. Note: qa_check.py now takes ~7–8 min (140 pages × 4 widths); use timeout 600 s or run in the background.
12. Done 12-05: JR-pass calculator selected pass length is marked in forced colours (needed `:root` to beat the inline page style).
14. Done 12-09 (checked): only the JR-pass calculator has an inline <style> widget; handled 12-05. Was: look for other article-local inline <style> widgets that mark state only by colour/background (check new
   interactive articles in forced colours). Also: calculator verdict box uses only a coloured left border, but its text states the result, so this is OK.
13. P2 (minor): section-bar hover is background-only in forced colours (hover only; current item is now underlined). Low value.
15. Done 12-09: printing / Save as PDF — skip link no longer prints over text, header black without menus, booking-button text black.
16. Done 12-12: printed table header rows black text + rule; rows not split; header kept with first row. Still open (low value): top-page yellow jump buttons/"All" chip print yellow on white (low value: top page is rarely printed).
17. P2 (print, minor): since 12-12, de contactless and fr rail-passes print one extra page holding only the footer; could shrink/hide footer nav in print if it matters.
   Mid-table group-header rows (th colspan, contactless guide ×3 languages) are not kept with the next row (not seen happening).
18. Owner's call (scripts/): scripts/author_box.py writes `<aside class="author-box">`; changing it to `<div>` (or `<section>`) is the clean fix for axe
   landmark-complementary-is-top-level. Since 12-16 site.js adds role="note" as a stopgap. Translated author boxes, if added later, are covered by the same selector.
19. P2 Text spacing (WCAG 1.4.12) at 360px: zh language button 1px off-screen (48 pages), es 10px (12 pages); en Kyoto guide 1px wider at 390. Fixed for ≥390 on 12-16.
   Possible next step: slightly smaller header gap/padding only when needed — measure first.
20. Done 12-19: keyboard focus no longer scrolls under the sticky header / "↑ Contents" button (scroll-margin on focusable elements). P2 open: tall featured
   top-page card @1280×800 still 7–40px under the header on Shift+Tab; could lower `.post-card` scroll-margin if it matters. Watch: anchor jumps still land at 128px.
21. Done 12-23: sunrise-seto-izumo-sleeper-train had a 4-link header (language button off-screen on phones); fixed + style.css hides header links after the 2nd at ≤480px.
   Owner's call (scripts/ or article generator): new articles should use the standard 2-link header (Articles, About); Privacy/Contact belong in the footer. Watch new articles for non-standard headers (desktop would still show 4 links).
22. Done 12-26: language menu closes with Escape (focus back on the EN/ZH… button) and when Tab leaves it. Watch: menu still opens/navigates by mouse and touch; P2 idea (low value): arrow-key movement inside the menu is not offered (Tab works).
23. Done 12-30: phones held sideways — header no longer sticky when the screen is ≤500px tall (was 28% of the view). Watch: portrait/desktop still sticky.
24. Closed 01-02 (re-measured: 0 content stops under the header; the earlier count included header links). Was: a quick 60-Tab loop on the Kaiyukan article at 390×844 and 1280×800 counted 1 focus stop fully under the sticky header (same before 12-30's change). Identify which element (may be a measurement artefact, e.g. element inside a collapsed box) before changing anything.
25. Done 01-02: Thai "Updated" date in Gregorian years (matches article text). Owner's call (article text): th contactless h1 breaks "คอนแทคเล / สบ้าง" @1280; a `<wbr>`-free fix would be keeping the loanword together (e.g. word-joiner) in the article.
26. P2 (needs real fonts): Thai headings use line-height 1.08; with Thonburi/Noto Sans Thai stacked marks may touch the line above. Check on a real device/font before changing (e.g. `:lang(th)` h1 line-height 1.25).
