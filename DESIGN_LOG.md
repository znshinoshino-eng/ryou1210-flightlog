# Design log

Small, safe design improvements to Flightlog Japan (style.css / site.js / shared HTML only).

## Earlier (from git history)
- 2026-10-09: airport-wayfinding redesign; photos; reading aids (breadcrumbs, reading time, contents box, related guides, topic/area filters); language switcher; Klook explanation; top-page photo hero and reader sections.
- 2026-10-10: guide-section bar under the header.

## 2026-10-10
- Phones: top-page filter chips no longer make the whole page scroll sideways (chips now scroll inside their own row).
- Phones: wide tables show a "swipe sideways" hint (only when they overflow), and the first column stays fixed while swiping.

## 2026-10-14
- Phones: top-page guide cards (except the featured one) show a small square photo beside the title, so the page is about a third shorter and more guides fit on screen.
- Booking buttons placed mid-sentence are slimmer and centred on the line, so the surrounding text keeps even line spacing.

## 2026-10-18
- Tapping a heading in "In this guide" (or a top-page section button) now lands with the heading fully visible, instead of half hidden under the sticky header.
- Long guides show a floating "↑ Contents" button once you scroll past the contents box, to jump back to the section list.
- Phones: table text and cell padding slightly smaller, so fare tables have shorter rows.
- (re-run for 10/17) Phones: two-column tables use the full width (left column no longer pinned and squeezed), so their rows are much shorter.

## 2026-10-21
- The floating "↑ Contents" button now hides at the end of a guide, so it no longer covers the "Keep reading" links or the footer.
- Desktop: the top photo of each guide is a little shorter (2:1), so the short answer starts sooner.
- Phones: footer links have finger-sized tap areas.

## 2026-10-24
- The short answer at the top of each guide now sits in a pale-yellow box, so the key facts (prices, time limits) stand out.
- Phones: the yellow top sign no longer repeats the four section buttons already in the bar above, so the guides start higher on the first screen.

## 2026-10-25
- Phones: Spanish and Thai pages no longer scroll sideways; the language button is fully visible (the "Articles" link hides on small screens — the logo goes to the same page).
- Wide tables can be scrolled with the keyboard; menus have distinct names for screen readers.
- From now on the full records are in docs/ai-team/ (research, proposals, QA, monitoring, next actions).

## 2026-10-28
- Desktop: the top-page photo is a little shorter (3:1), so the guide filters and first section appear sooner.
- The "Why we link to Klook" toggle has a finger-sized tap area and a clear keyboard focus outline.

## 2026-11-01
- Comparison tables with an empty top-left cell no longer have a blank "header" read out by screen readers (looks the same as before).

## 2026-11-04
- Keyboard users get a "Skip to content" link (first Tab press, in each language) that jumps past the menus straight to the guide; invisible for mouse and touch users.

## 2026-11-08
- Phones: three-column tables (e.g. airport knife rules, hotel areas) now fit the screen, so there is no swipe needed and no cut-off right edge.
- Sources lists: links read "page 1", "page 2 (PDF)" instead of address codes like "001291790.pdf", and show the organisation's name (e.g. Tokyo Metropolitan Police Department).

## 2026-11-11
- Small phones (360px wide): no page scrolls sideways any more (two Chinese Suica guides with a long price list, and the Spanish header that was 1px too wide).

## 2026-11-25
- Phones: tables with more columns than fit the screen now fade out at the right edge, so it is clear there is more to swipe to (e.g. the "Best for" column).

## 2026-11-28
- Very narrow screens (320px, or a desktop zoomed to 400%): no page scrolls sideways any more. The Spanish "Sobre nosotros" menu link wraps onto two lines so the language button stays visible, and very long words in headings wrap.

## 2026-12-02
- Windows High Contrast mode: the selected guide filter (e.g. "Tokyo") and the current section in the menu bar are now marked (filled chip / underline). No change for everyone else.

## 2026-12-05
- Windows High Contrast mode: the JR Pass calculator now shows which pass length (7, 14 or 21 days) is selected. Nothing changes for everyone else.

## 2026-12-09
- Printing a guide or saving it as a PDF: the hidden "Skip to content" link no longer prints over the text at the bottom of each page, the logo prints in black without the menus, and booking buttons print with readable text. Nothing changes on screen.

## 2026-12-12
- Printing a guide or saving it as a PDF: table header rows now print in black with a firm line (they were pale grey), and a table's header row is no longer left alone at the bottom of a page. Nothing changes on screen.

## 2026-12-16
- People who enlarge letter and line spacing in their browser (WCAG text spacing) can now always reach the language button on phones; Spanish "Sobre nosotros" wraps onto two lines when it doesn't fit.
- Screen readers: the "About the author" box in English guides is announced as a note inside the guide, not as a separate page area.

## 2026-12-19
- Keyboard users: when Tab or Shift+Tab moves to a link, the page now scrolls so the link is not hidden under the black header bar or the "↑ Contents" button. Nothing changes for mouse and touch users.

## 2026-12-23
- Phones: the Sunrise sleeper-train guide no longer scrolls sideways and its language button is visible again (its header had two extra links). If a future page has extra header links, phones now hide them; they stay in the footer.

## 2026-12-26
- Keyboard users: the language menu (EN ▾) now closes with the Esc key, and closes by itself when you Tab past it, so it no longer stays open over the page. Mouse and touch work as before.

## 2026-12-30
- Phones held sideways: the black header bar no longer stays fixed at the top (it used more than a quarter of the screen); it scrolls away with the page. The "↑ Contents" button still takes you back. Upright phones and computers are unchanged.

## 2027-01-02
- Thai pages: the "Updated" date now uses the same year style as the article text (2027, not the Buddhist-era 2570), so dates on one page no longer disagree.
