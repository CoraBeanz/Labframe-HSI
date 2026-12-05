// Print an HTML file to a letter-size PDF with headless Chromium, with a footer and page numbers.
// usage: node print.js <in.html> <out.pdf> "<footer text>" [landscape]
const { chromium } = require('playwright');
(async () => {
  const [inp, out, footer, orient] = process.argv.slice(2);
  const landscape = orient === 'landscape';
  const side = landscape ? '15mm' : '18mm';
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + inp, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const broken = await page.evaluate(() => [...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src));
  if (broken.length) { console.log('BROKEN IMAGES', broken); process.exit(1); }
  await page.pdf({
    path: out, format: 'Letter', landscape, printBackground: true, displayHeaderFooter: true,
    margin: landscape ? { top: '13mm', bottom: '15mm', left: side, right: side } : { top: '19mm', bottom: '20mm', left: side, right: side },
    headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%; font-family: Inter, sans-serif; font-size:7.5pt; color:#6b7280; padding:0 ' + side + '; display:flex; justify-content:space-between;"><span>' + (footer || '') + '</span><span>page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>',
  });
  await browser.close();
  console.log('wrote', out);
})();
