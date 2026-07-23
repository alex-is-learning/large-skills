---
name: decks
description: Build a slide deck as a self-contained HTML file in a fixed 16:9 "GOV.UK x Tufte" house style, with a paged browser view and a PDF export. Use when asked to make a deck, slides, a presentation, or a pitch/board deck, or to restyle an existing deck to this look.
---

# Decks — GOV.UK x Tufte house style

A slide deck is one HTML file: `<section class="slide">` per slide, `theme.css` linked alongside it (same folder, see `theme.css` in this skill). Copy `template.html` as the starting point. Read `render/README.md` before exporting.

## The visual rules

- Pure white ground, `#0b0c0c` near-black text, Helvetica/Arial only.
- Heavy bold **sentence-case** slide titles with a 4px black rule beneath. Titles are **action titles** — the takeaway, not a label ("Retention beats acquisition below £2k CAC", not "Retention"). Reading only the titles in order should tell the whole story.
- **One accent, no others**: GOV.UK blue `#1d70b8`. It means "look here" and nothing else, deck-wide. Secondary text `#505a5f`. Never introduce a second colour, however tempting for a chart series or a status badge.
- Highlight at most ~10% of any slide. Bold first, colour second, ideally combined. Never underline, never italic for emphasis.
- Everything left-aligned; the most important thing sits top-left. No centred text blocks, no rotated or diagonal text, no centred titles (title slides are vertically centred as a block, but the text inside stays left-aligned).
- Group by whitespace, never boxes: gap between unrelated groups is at least 2x the gap within a group. Callouts use a 6% blue tint (`--accent-tint`), never a stroked border.
- Charts: no borders, no gridlines, no legends. Grey data (`--grey-data`) plus at most one blue series. Direct labels, colour-matched to what they label, placed horizontally next to the data. Bars are always zero-baselined. Never pie, donut, or 3D — if the data doesn't fit a bar, line, or small table, the slide needs rethinking, not a fancier chart.
- Tables: no vertical rules. 2px black rule under the header, light grey (`--rule-light`) between rows, or no rule at all if whitespace already separates rows. The verdict/key-number column is bold blue; everything else is near-black or grey.
- Quotes: 34px with a 4px blue left rule, no quotation marks needed.
- Footer: small grey, deck title left, page number right.

These rules exist to enforce Tufte's data-ink ratio and Knaflic's "Storytelling with Data" affordances: nothing on a slide competes with the one thing it's there to say.

## The hard layout rules

- **Fixed 16:9 canvas**, 1600x900px per slide (see `--width`/`--height` conventions in `theme.css`'s `.slide` rule). Never a fluid/responsive slide — design to the canvas, then scale the whole canvas to fit the viewer's window:
  ```css
  .deck-stage { transform-origin: top left; }
  ```
  ```js
  const s = Math.min(window.innerWidth / 1600, window.innerHeight / 900);
  stage.style.transform = `scale(${s})`;
  ```
- **The browser view must page one slide at a time — never continuous scroll.** Build this with three conventions the bundled renderer already knows about, so PDF export stays correct without extra work:
  - `.slide--hidden { display: none; }` — toggled by JS so exactly one `.slide` is visible.
  - a `.deck-chrome` element (fixed nav bar: prev/next buttons + a slide counter, e.g. "3 / 12").
  - the `.deck-stage` wrapper carrying the scale transform above.
  Wire up: `ArrowRight`/`ArrowLeft` (and click-anywhere-to-advance) to move between slides, and keep the counter in sync. `render/html2pdf.mjs --mode slides` resets all three (un-hides every slide, removes `.deck-chrome`, clears the `.deck-stage` transform) before measuring, so the PDF always has one full-size page per slide regardless of which slide was on screen when you exported.
- **No slide may have more than ~30% contiguous dead space.** If a slide looks empty on one side, either the content is too thin for its own slide (merge it with a neighbour) or it's missing a chart/table/second data point that belongs there.
- **QC every deck by headless-screenshotting each slide and actually looking at it** — don't just trust the HTML. Rendering as a PDF via `--mode slides` and opening the PDF is the simplest way to do this: one page per slide, at true size, so overflow and dead space are visible immediately. Check page count equals slide count.

## Building a deck

1. Copy `template.html` and `theme.css` into the deck's working folder.
2. Write the content slide by slide. Draft the action titles first, in order, and read them back to back — that's the whole-deck story check, before any body copy.
3. Add the paging viewer (the three conventions above) so the deck is navigable, not a scroll.
4. Render and QC:
   ```
   cd <path-to-this-skill>/render && npm install   # once
   node <path-to-this-skill>/render/html2pdf.mjs deck.html deck.pdf --mode slides --width 1600
   ```
   Open the PDF. Confirm page count = slide count, then eyeball every page for overflow, dead space, and any colour other than ink/grey/blue.
5. Only once the deck is right, hand over the PDF (and/or the HTML if it needs to stay editable).

## Common mistakes to avoid

- Second accent colour "just for this one chart" — no, recolour it grey or drop it.
- Slide titles that describe a topic ("Q3 results") instead of stating the point ("Q3 revenue grew 40%, mostly from renewals").
- A box or border to "group" related items — use whitespace instead.
- Letting body copy run past ~2/3 width of the slide; unbounded line length is not left-aligned reading.
- Skipping the QC render because the HTML "looks fine" in an editor — it never tells you about overflow.
