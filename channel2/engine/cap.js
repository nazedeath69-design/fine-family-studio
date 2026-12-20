// Capture frames of bean.html for a timeline.
//   node cap.js timeline.json outdir              every frame (f_00001.png ...)
//   node cap.js timeline.json outdir 1.5,9,22     only those times (still_1.5.png ...)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const [tlPath, out, stills] = process.argv.slice(2);
  const TL = JSON.parse(fs.readFileSync(tlPath, 'utf8')); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  pg.on('pageerror', e => { console.error('page error:', e.message); process.exit(1); });
  await pg.goto('file://' + path.join(__dirname, 'bean.html'));
  await pg.evaluate(async tl => { window.TL = tl; await document.fonts.load('80px Luckiest'); await document.fonts.ready; }, TL);
  const times = stills ? stills.split(',').map(Number) : [...Array(Math.round(TL.dur * TL.fps)).keys()].map(i => i / TL.fps);
  for (const [i, t] of times.entries()) {
    const url = await pg.evaluate(t => { render(t); return document.getElementById('c').toDataURL('image/png'); }, t);
    fs.writeFileSync(path.join(out, stills ? `still_${t}.png` : `f_${String(i + 1).padStart(5, '0')}.png`), Buffer.from(url.split(',')[1], 'base64'));
    if (!stills && i % 150 === 0) console.log(`frame ${i}/${times.length}`);
  }
  await b.close();
})();
