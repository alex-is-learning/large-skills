# render — html2pdf

Render an HTML file to a PDF that matches **exactly what Chrome shows on screen** — not the
reflowed `Cmd-P` print layout that mangles visually designed pages. This works by driving headless
Chrome via Puppeteer with `emulateMediaType('screen')` + `printBackground`, and measuring the real
content box so nothing reflows.

## Install

```
cd render
npm install
```

Uses your system Chrome (or Chromium). It looks for, in order:

- `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`
- `/Applications/Chromium.app/Contents/MacOS/Chromium`
- the `CHROME_PATH` environment variable

Set `CHROME_PATH` if your browser lives somewhere else (e.g. on Linux or Windows).

## Use

```
node html2pdf.mjs <input.html> [output.pdf] [--mode fit|slides|jsdeck|a4] [--width 1600]
```

- `slides` — one PDF page per slide element (the mode for decks built with the `decks` skill).
  Selector via `--slide-selector` (default `.slide, section.slide, .page, .slide-page`). If the
  deck uses the paging-viewer convention (a `.slide--hidden` class, a `.deck-chrome` nav bar, a
  `.deck-stage` transform-scale wrapper), this mode resets all three before measuring, so every
  slide exports at full size regardless of which one happened to be on screen.

  ```
  node html2pdf.mjs deck.html deck.pdf --mode slides --width 1600
  ```

- `fit` (default) — one page sized to the full content. Best for visual notes, org charts,
  one-pagers, diagrams — anything meant to read as one continuous page, not a paginated deck.

  ```
  node html2pdf.mjs notes.html notes.pdf --mode fit --width 1280
  ```

- `jsdeck` — one page per slide for JS decks that show a single slide at a time via
  `position:absolute` + `display:none` rather than the `decks` skill's own convention
  (`--slide-height`, default 800).
- `a4` — normal paginated A4 with screen styles, for text-heavy docs (`--margin`, default 0).

After rendering, check the page count matches the slide count, then open the PDF and eyeball every
page for overflow or clipped content.
