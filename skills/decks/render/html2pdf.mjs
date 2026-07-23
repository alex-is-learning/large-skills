#!/usr/bin/env node
// Render an HTML file to PDF exactly as Chrome shows it ON SCREEN — not the
// reflowed Cmd-P "print" layout. The fix is emulateMediaType('screen') +
// printBackground, plus measuring the real content box so nothing reflows.
//
// Usage:
//   node html2pdf.mjs <input.html> [output.pdf] [options]
// Options:
//   --mode fit|slides|jsdeck|a4   default: fit
//     fit    : one page sized to the full content (visual notes, org charts, one-pagers)
//     slides : one page per slide element (decks). Selector via --slide-selector.
//              If the deck uses the paging-viewer convention from the decks
//              skill (a `.slide--hidden` class, a `.deck-chrome` nav bar, and
//              a `.deck-stage` transform-scale wrapper), this mode resets all
//              three before measuring so every slide exports at full size
//              regardless of which one was on screen.
//     jsdeck : one page per slide for JS decks that show one slide at a time
//              (slides are position:absolute + display:none except .active). Forces
//              every slide visible in normal flow with a page break between each.
//     a4     : normal paginated A4, screen styles (text-heavy docs)
//   --width <px>           viewport/render width. default 1280
//   --slide-selector <css> default ".slide, section.slide, .page, .slide-page"
//   --slide-height <px>    jsdeck slide (page) height. default 800
//   --scale <n>            css scale passed to Chrome pdf(). default 1
//   --margin <css>        a4 margin, e.g. "12mm". default "0"

import puppeteer from 'puppeteer-core';
import { pathToFileURL } from 'node:url';
import { resolve, extname } from 'node:path';
import { existsSync } from 'node:fs';

function findChrome() {
  const candidates = [
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
    process.env.CHROME_PATH,
  ].filter(Boolean);
  for (const c of candidates) if (existsSync(c)) return c;
  console.error('No Chrome/Chromium found. Set CHROME_PATH to your browser binary.');
  process.exit(1);
}

function parseArgs(argv) {
  const a = { _: [], mode: 'fit', width: 1280, scale: 1, margin: '0', slideHeight: 800,
    slideSelector: '.slide, section.slide, .page, .slide-page' };
  for (let i = 0; i < argv.length; i++) {
    const t = argv[i];
    if (t === '--mode') a.mode = argv[++i];
    else if (t === '--width') a.width = parseInt(argv[++i], 10);
    else if (t === '--scale') a.scale = parseFloat(argv[++i]);
    else if (t === '--margin') a.margin = argv[++i];
    else if (t === '--slide-height') a.slideHeight = parseInt(argv[++i], 10);
    else if (t === '--slide-selector') a.slideSelector = argv[++i];
    else a._.push(t);
  }
  return a;
}

const args = parseArgs(process.argv.slice(2));
const input = args._[0];
if (!input) { console.error('need an input .html file'); process.exit(1); }
const inPath = resolve(input);
if (!existsSync(inPath)) { console.error('not found: ' + inPath); process.exit(1); }
const outPath = args._[1] ? resolve(args._[1]) : inPath.replace(/\.html?$/i, '') + '.pdf';

const browser = await puppeteer.launch({
  executablePath: findChrome(),
  headless: 'new',
  args: ['--no-sandbox', '--font-render-hinting=none'],
});

try {
  const page = await browser.newPage();
  await page.setViewport({ width: args.width, height: 1000, deviceScaleFactor: 2 });
  await page.goto(pathToFileURL(inPath).href, { waitUntil: 'networkidle0', timeout: 60000 });
  await page.emulateMediaType('screen');
  // let webfonts + any late layout settle
  await page.evaluate(async () => { if (document.fonts?.ready) await document.fonts.ready; });
  await new Promise(r => setTimeout(r, 400));

  if (args.mode === 'a4') {
    await page.pdf({ path: outPath, printBackground: true, format: 'A4',
      scale: args.scale, margin: { top: args.margin, bottom: args.margin, left: args.margin, right: args.margin } });
  } else if (args.mode === 'slides') {
    // Reset the decks-skill paging-viewer convention (if present) so every
    // slide exports full-size, not just whichever one was on screen.
    await page.evaluate(() => {
      document.querySelectorAll('.slide--hidden').forEach(el => el.classList.remove('slide--hidden'));
      document.querySelectorAll('.deck-chrome').forEach(el => el.remove());
      document.querySelectorAll('.deck-stage').forEach(el => {
        el.style.transform = 'none'; el.style.left = '0'; el.style.top = '0';
      });
    });
    const sizes = await page.$$eval(args.slideSelector, els =>
      els.map(el => { const r = el.getBoundingClientRect();
        return { w: Math.ceil(r.width), h: Math.ceil(r.height), top: Math.round(r.top + window.scrollY) }; }));
    if (!sizes.length) { console.error('no slides matched: ' + args.slideSelector); process.exit(2); }
    // Render each slide as its own page by clipping the viewport via CSS page size.
    // Simplest faithful approach: print the whole doc with explicit @page size = slide size.
    const w = sizes[0].w, h = sizes[0].h;
    await page.addStyleTag({ content: `@page { size: ${w}px ${h}px; margin: 0; }
      ${args.slideSelector.split(',').map(s => s.trim() + '{ break-after: page; }').join('\n')}` });
    await page.pdf({ path: outPath, printBackground: true, width: `${w}px`, height: `${h}px`,
      scale: args.scale, pageRanges: '' });
  } else if (args.mode === 'jsdeck') {
    const H = args.slideHeight;
    const n = await page.evaluate((sel, H) => {
      const slides = document.querySelectorAll(sel);
      if (!slides.length) return 0;
      const s = document.createElement('style');
      s.textContent = `
        html,body,.deck { height:auto !important; overflow:visible !important; }
        .counter,.hint,.progress { display:none !important; }
        ${sel} { position:relative !important; inset:auto !important; display:flex !important;
                 opacity:1 !important; height:${H}px !important; min-height:${H}px !important;
                 break-after:page !important; page-break-after:always !important;
                 break-inside:avoid; margin:0 auto !important; }
        ${sel.split(',').map(x => x.trim() + ':last-child').join(',')} {
                 break-after:auto !important; page-break-after:auto !important; }`;
      document.head.appendChild(s);
      return slides.length;
    }, args.slideSelector, H);
    if (!n) { console.error('no slides matched: ' + args.slideSelector); process.exit(2); }
    await page.pdf({ path: outPath, printBackground: true, width: `${args.width}px`, height: `${H}px`,
      scale: args.scale, margin: { top: '0', bottom: '0', left: '0', right: '0' } });
  } else { // fit
    const dim = await page.evaluate(() => {
      // Neutralise viewport-based min-heights so we measure REAL content, not
      // an empty 100vh filler that would leave trailing whitespace in the PDF.
      const undo = document.createElement('style');
      undo.textContent = 'html,body{min-height:0 !important;height:auto !important}';
      document.head.appendChild(undo);
      const d = document.documentElement, b = document.body;
      const w = Math.max(d.scrollWidth, b.scrollWidth, d.offsetWidth, b.offsetWidth);
      let h = Math.max(b.scrollHeight, d.scrollHeight);
      // Tighten to the lowest visible element edge.
      let maxBottom = 0;
      for (const el of document.body.querySelectorAll('*')) {
        const r = el.getBoundingClientRect();
        if (r.width && r.height) maxBottom = Math.max(maxBottom, r.bottom + window.scrollY);
      }
      if (maxBottom > 0) h = Math.min(h, Math.ceil(maxBottom));
      return { w, h };
    });
    await page.pdf({ path: outPath, printBackground: true,
      width: `${dim.w}px`, height: `${dim.h}px`, scale: args.scale,
      margin: { top: '0', bottom: '0', left: '0', right: '0' }, pageRanges: '1' });
  }
  console.log('wrote ' + outPath);
} finally {
  await browser.close();
}
