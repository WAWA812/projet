// node rendre.js <html> <pdf> [png]
const { chromium } = require('playwright'); const path = require('path');
(async () => { const [h, pdf, png] = process.argv.slice(2); const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1123, height: 794 } });
  await p.goto('file://' + path.resolve(h)); await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: pdf, printBackground: true, preferCSSPageSize: true });
  if (png) await p.screenshot({ path: png });
  await b.close(); })();
