// node cap.js outdir            every frame (f_00001.png ...), split over 4 pages
// node cap.js outdir 1.5,9,22   only those times (still_1.5.png ...)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const [out, stills] = process.argv.slice(2), PAGE = process.env.PAGE || 'inside.html'; fs.mkdirSync(out, { recursive: true });
  const times = stills ? stills.split(',').map(Number) : [...Array(900).keys()].map(i => i / 30), b = await chromium.launch();
  await Promise.all([0, 1, 2, 3].map(async w => {
    const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
    pg.on('pageerror', e => { console.error('page error:', e.message); process.exit(1); });
    await pg.goto('file://' + path.join(__dirname, PAGE)); await pg.evaluate(() => document.fonts.load('60px Silk'));
    for (let i = w; i < times.length; i += 4) {
      const url = await pg.evaluate(t => { render(t); return document.getElementById('c').toDataURL('image/png'); }, times[i]);
      fs.writeFileSync(path.join(out, stills ? `still_${times[i]}.png` : `f_${String(i + 1).padStart(5, '0')}.png`), Buffer.from(url.split(',')[1], 'base64'));
    }
  }));
  await b.close();
})();
