// Usage : node rendre_video.js <html> <largeur> <hauteur> <durée s> <dossier images> <bande son wav> <sortie mp4>
const { chromium } = require('playwright');
const fs = require('fs'), { execSync } = require('child_process');
const [html, W, H, DUR, frames, audio, out] = process.argv.slice(2); const FPS = 30;
fs.rmSync(frames, { recursive: true, force: true }); fs.mkdirSync(frames, { recursive: true });
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: +W, height: +H } });
  await p.goto('file://' + html); await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => document.getAnimations().forEach(a => a.pause()));
  const N = Math.round(FPS * DUR);
  for (let i = 0; i < N; i++) {
    await p.evaluate(t => document.getAnimations().forEach(a => { a.currentTime = t; }), i * 1000 / FPS);
    await p.screenshot({ path: `${frames}/${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 92 });
  }
  await b.close();
  execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i ${frames}/%05d.jpg -i "${audio}" -c:v libx264 -pix_fmt yuv420p -crf 20 -preset medium -c:a aac -b:a 160k -ar 44100 -ac 2 -shortest -movflags +faststart -vf "fade=t=out:st=${DUR - 0.8}:d=0.8" "${out}"`);
  console.log(out);
})();
