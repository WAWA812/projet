// Exporte chaque SVG en PNG transparent (x4) et la planche en PDF.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const S = path.join(__dirname, '..', 'svg'), P = path.join(__dirname, '..', 'png'); fs.mkdirSync(P, { recursive: true });
(async () => {
  const b = await chromium.launch();
  for (const f of fs.readdirSync(S).filter(x => x.endsWith('.svg'))) {
    const svg = fs.readFileSync(path.join(S, f), 'utf8'); const [, w, h] = svg.match(/width="(\d+)" height="(\d+)"/);
    const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 4 });
    await p.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`);
    await p.screenshot({ path: path.join(P, f.replace('.svg', '.png')), omitBackground: true, clip: { x: 0, y: 0, width: +w, height: +h } });
    await p.close();
  }
  const p = await b.newPage({ viewport: { width: 794, height: 1123 } });
  await p.goto('file://' + path.join(__dirname, 'planche_logos.html')); await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(__dirname, '..', 'Planche_5_logos_Expressions_Digitales.pdf'), printBackground: true, preferCSSPageSize: true });
  await p.screenshot({ path: process.argv[2] + '/logos1.png' });
  await b.close();
})();
