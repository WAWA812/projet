// Relève la position (en mm) des zones .vide pour y placer les champs PDF.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1123, height: 794 } });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => { const k = 297 / document.documentElement.clientWidth;
    return [...document.querySelectorAll('.vide')].map(e => { const b = e.getBoundingClientRect();
      return { cls: e.className.split(' ')[0], x: b.left * k, y: b.top * k, w: b.width * k, h: b.height * k }; }); });
  console.log(JSON.stringify(r)); await b.close(); })();
