// Rend chaque HTML en PDF + capture PNG de contrôle
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
const dir = __dirname, out = path.join(dir, '..', 'build'); fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  for (const f of fs.readdirSync(dir).filter(x => x.endsWith('.html'))) {
    const a4 = f.includes('_A4'); const w = a4 ? 794 : 559, h = a4 ? 1123 : 794;
    await p.setViewportSize({ width: w, height: h });
    await p.goto('file://' + path.join(dir, f)); await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: path.join(out, f.replace('.html', '.pdf')), printBackground: true, preferCSSPageSize: true });
    await p.screenshot({ path: path.join(out, f.replace('.html', '.png')) });
  }
  await b.close();
})();
