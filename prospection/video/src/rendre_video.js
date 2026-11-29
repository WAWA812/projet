// Rend video.html image par image (animations CSS pilotées dans le temps), puis encode en MP4.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs'), { execSync } = require('child_process');
const FPS = 30, DUR = 33, frames = process.argv[2] || '/tmp/frames';
fs.rmSync(frames, { recursive: true, force: true }); fs.mkdirSync(frames, { recursive: true });
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(__dirname, 'video.html')); await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => document.getAnimations().forEach(a => a.pause()));
  for (let i = 0; i < FPS * DUR; i++) {
    await p.evaluate(t => document.getAnimations().forEach(a => { a.currentTime = t; }), i * 1000 / FPS);
    await p.screenshot({ path: path.join(frames, String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 92 });
  }
  await b.close();
  const out = path.join(__dirname, '..', 'Video_Expressions_Digitales_1080x1920.mp4');
  execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i ${frames}/%05d.jpg -c:v libx264 -pix_fmt yuv420p -crf 20 -preset medium -movflags +faststart -vf "fade=t=out:st=${DUR-0.8}:d=0.8" "${out}"`);
  console.log(out);
})();
