// node thumbs.js outdir [cavity washer sandwich keyboard toaster engine speaker]   -> <name>_thumbnail.png (1080x1920): the episode's own art, one bold moment, a few big words
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const EPS = {   // page, time, what to draw, camera [x, y, zoom], words (yellow line last)
  cavity: { page: 'inside.html', size: [310, 640, 20, 20], cam: [135, 306, 1.42], words: ['IT REACHED', 'THE NERVE'], draw: g => { g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, 310, 640); g.setTransform(1, 0, 0, 1, 20, 20); drawTooth(g, 16.9); drawActors(g, 16.9); } },
  washer: { page: 'washer/washer.html', size: [312, 560, 0, 40], cam: [156, 246, 2.15], words: ['TRAPPED IN', 'YOUR JEANS'], draw: g => { jeansAt = () => ({ x: 156, y: 262, a: -.12 }); water = () => 274; nib = (n => (g, x, y, t, o) => n(g, x, y, t, { ...o, mood: 'wow', look: [0, -1] }))(nib); drawWasher(g, 6.4); } },
  sandwich: { page: 'sandwich/sandwich.html', size: [310, 520, 20, 20], follow: 'const c = scamAt(warp(22.8)); return [c.x, c.y - 26, 1.75]', words: ['DAY 32', 'OF MOLD'], draw: g => drawWorld(g, warp(22.8)) },
  keyboard: { page: 'keyboard/keyboard.html', size: [312, 560, -324, 40], cam: [480, 208, 1.9], words: ['HE LIVES', 'UNDER H'], draw: g => drawKeyboard(g, 0, 324) },
  toaster: { page: 'toaster/toaster.html', size: [312, 560, 0, 600], cam: [156, -366, 1.32], words: ['THEY TOASTED', 'HIS MOM'], draw: g => drawToaster(g, 25.8, -600) },
  speaker: { page: 'speaker/speaker.html', size: [312, 560, 0, 60], cam: [156, 172, 1.5], words: ['INSIDE', 'THE BASS'], draw: g => { nibAt = () => [186, 1]; cap = () => 200; drawSpeaker(g, E.max + .06, -60); } },
  engine: { page: 'engine/engine.html', size: [312, 560, 0, 40], cam: [156, 158, 1.95], words: ['200 BANGS', 'A SECOND'], draw: g => drawOne(g, E.power + .475) },
};
(async () => {
  const [out, ...names] = process.argv.slice(2), b = await chromium.launch(); fs.mkdirSync(out, { recursive: true });
  for (const n of names.length ? names : Object.keys(EPS)) {
    const e = EPS[n], pg = await b.newPage(); pg.on('pageerror', x => { console.error(n, x.message); process.exit(1); });
    await pg.goto('file://' + path.join(__dirname, e.page)); await pg.evaluate(() => document.fonts.load('60px Silk'));
    const url = await pg.evaluate(`(() => {
      const e = ${JSON.stringify({ ...e, draw: 0 })}, c = document.createElement('canvas'); c.width = 1080; c.height = 1920; const Y = c.getContext('2d'); Y.imageSmoothingEnabled = false;
      e.cam = e.cam || (() => { ${e.follow || ''} })(); { const w = document.createElement('canvas'); [w.width, w.height] = e.size; const g = w.getContext('2d'); { const d = ${String(e.draw).replace(/\b(jeansAt|water|nib|nibAt|cap) = /g, 'window.$1 = ')}; d(g); } const s = 4 * e.cam[2]; Y.drawImage(w, 540 - (e.cam[0] + e.size[2]) * s, 960 - (e.cam[1] + e.size[3]) * s, w.width * s, w.height * s); }
      vignette(Y); let y = 270;
      e.words.forEach((s, i) => { let z = 208; do { z -= 8; Y.font = z + 'px Silk'; } while (Y.measureText(s).width > 940); const x = Math.round((1080 - Y.measureText(s).width) / 2); Y.textBaseline = 'top'; const o = 16;
        Y.fillStyle = '#04070f'; for (let a = -o; a <= o; a += 8) for (let q = -o; q <= o + 16; q += 8) Y.fillText(s, x + a, y + q); Y.fillStyle = i ? '#ffd23f' : '#ffffff'; Y.fillText(s, x, y); y += Math.round(z * .98); });
      return c.toDataURL('image/png'); })()`);
    fs.writeFileSync(path.join(out, n + '_thumbnail.png'), Buffer.from(url.split(',')[1], 'base64')); await pg.close();
  }
  await b.close();
})();
