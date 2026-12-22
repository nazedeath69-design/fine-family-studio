// Nib, the angry toast crumb, plus the palettes and power-up aura every episode shares. Needs core.js.
const rgb = h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
const R = o => o.split(' ').map(rgb);
const PAL = {   // dark -> light ramps
  bread: R('#6b3f22 #a86f3a #d29c5b #e8bf80 #f6dba6 #fff0cb'), crust: R('#3e1d10 #6b3318 #96501f #bf722c #e09a46'), stale: R('#3a2c22 #5d4a36 #857052 #a8946f #c7b48c #ddcfaa'),
  lettuce: R('#0f3a1e #1d6a2c #3a9a3a #73c74a #b4e877'), tomato: R('#5a0f12 #961b1c #cc332a #ee5a3e #ff9470'), cheese: R('#9a5210 #cf7d14 #f2a922 #ffcb45 #ffe789'),
  ham: R('#7a2b40 #ad4a5c #d87480 #f09da0 #ffc9c0'), slime: R('#1d1a10 #38301a #5b4a22 #82692e #a98d45'), void: R('#030b0d #061317 #0a1d21 #0f282b'),
  green: R('#0c3430 #17594a #2b8566 #5cb388 #a5dfb4'), white: R('#5e6f78 #8fa3a6 #bccbc8 #e2ebe2 #ffffff'), black: R('#0b0a14 #1c1a2c #37334d #625d7c #a29dbb'), blue: R('#142a4a #22508a #3f82bd #7dbbe0 #c8ecff'),
};
const BAY = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
const tone = (ramp, v, x, y) => ramp[Math.max(0, Math.min(ramp.length - 1, Math.floor(clamp(v, 0, .999) * (ramp.length - 1) + .5 + ((BAY[(y & 3) * 4 + (x & 3)] + .5) / 16 - .5) * .42)))];   // ordered dither, kept to a narrow band so shapes stay crisp
const css = c => `rgb(${c[0]},${c[1]},${c[2]})`;

function aura(g, x, y, t, k) {   // jagged flame tongues, floating crumbs, glowing cracks in the crust
  if (k <= .02) return; const f = Math.floor(t * 20) % 600;
  for (let i = -30; i <= 30; i++) { const edge = 1 - (i / 31) ** 2, h = k * edge * (44 + 16 * Math.sin(i * .9 + f * 1.7) + 26 * hash(Math.floor((i + 40) / 3), f)); if (h < 2) continue;
    for (let j = 0; j < h; j++) { const u = j / h; if (u > .55 && (x + i + j + f & 1)) continue; px(g, x + i, y - j, 1, 1, u + Math.abs(i) / 60 < .42 ? '#fff0a8' : u + Math.abs(i) / 90 < .75 ? '#ffb02e' : '#f0561d'); } }
  for (let i = 0; i < 14 * k; i++) { const u = (t * (1 + (i % 2)) + hash(i, 5)) % 1, X0 = x + (hash(i, 6) - .5) * 100; px(g, X0, y - u * 62, 3, 3, '#3e1d10'); px(g, X0, y - u * 62, 2, 2, '#e8bf80'); }
  for (let i = 0; i < 5; i++) { let cx = x + (i - 2) * 7, cy = y; for (let s = 0; s < 26 * k; s++) { cx += (i - 2) * .35 + (hash(i * 40 + s, 9) - .5) * 2.4; cy += .75; px(g, cx - 1, cy, 3, 1, '#3e1d10'); px(g, cx, cy, 1, 1, s < 16 ? '#ffd45a' : '#f0561d'); } }
  if (f % 4 < 2) for (const s of [-1, 1]) { let bx = x + s * 17, by = y - 6; for (let i = 0; i < 9 * k; i++) { const nx = bx + (hash(f, i + s * 20) - .4) * 7 * s, ny = by - 5; line(g, bx, by, nx, ny, '#c9fff0', 1); bx = nx; by = ny; } }   // crackle
}

// ---- Nib: a toasted crumb with a hard hat and headlamp. (x, y) = ground point ----
const heat = (c, k, j) => { k *= clamp((8 - j) / 14); return [c[0], lerp(c[1], 58, k), lerp(c[2], 40, k)]; };   // anger flushes him red from the top
function nib(g, x, y, t, o = {}) {
  const { dir = 1, walk = 0, look = [0, 0], mood = 'ok', wave = 0, fuzz = 0, tilt = 0, lamp = 1, power = 0 } = o; x = Math.round(x);   // he is always angry: 'ok' grumpy, 'yuck' gritted teeth, 'wow' full rage
  const rage = mood === 'wow', ph = t * 13, bob = walk ? Math.round(Math.abs(Math.sin(ph)) * 3) : rage ? Math.floor(t * 30) & 1 : Math.round((Math.sin(t * TAU / 2.5 + .4) + 1) * .5), by = Math.round(y) - 14 - bob, c = PAL.bread, ink = '#2a130c';
  if (lamp) for (let i = 12; i < 74; i += 1) for (let j = -i * .3; j <= i * .3; j++) if (((x + i * dir) + Math.round(by + j) * 2 & 3) === 0) { g.fillStyle = `rgba(255,236,150,${(.55 * (1 - i / 74)).toFixed(2)})`; g.fillRect(x + dir * i, Math.round(by - 10 + j + i * .12), 1, 1); }   // dithered headlamp beam
  if (!power) for (let i = -13; i <= 13; i++) px(g, x + i, y + (Math.abs(i) > 9 ? 0 : 1) - 1, 1, Math.abs(i) > 9 ? 1 : 2, 'rgba(10,5,12,.45)');   // contact shadow
  for (const s of [-1, 1]) { const st = walk ? Math.round(Math.sin(ph) * 3 * s) : 0, up = walk ? Math.max(0, Math.round(Math.cos(ph) * 2 * s)) : 0; px(g, x + s * 5 - 1 + st * .5, by + 8, 3, 6 + bob - up, ink); px(g, x + s * 5 - 2 + st + (dir > 0 ? 0 : -1), by + 12 + bob - up, 6, 3, '#7a2f22'); px(g, x + s * 5 - 2 + st + (dir > 0 ? 0 : -1), by + 14 + bob - up, 6, 1, ink); }
  px(g, x - dir * 14 - 3, by - 5, 7, 12, ink); px(g, x - dir * 14 - 2, by - 4, 5, 10, '#2f8f86'); px(g, x - dir * 14 - 2, by - 4, 5, 3, '#5fc9b8');   // little backpack
  for (let j = -12; j <= 11; j++) for (let i = -15; i <= 15; i++) {   // round toasted body
    const an = Math.atan2(j, i), rad = 11.3 + Math.sin(an * 5 + 1) * .45, q = Math.hypot(i / 1.17, j > 0 ? j * .98 : j) / rad; if (q > 1.09) continue;
    const pore = hash(Math.round(i / 2) + 60, Math.round(j / 2) + 8) < .07 && q < .85 && j > 7;
    g.fillStyle = q > .94 ? ink : css(q > .82 && j > -3 ? PAL.crust[3] : pore ? c[2] : heat(tone(c, .8 - i * .018 - j * .03, i + 40, j + 40), rage ? .5 : .12, j)); g.fillRect(x + i, by + j, 1, 1);
  }
  const arm = (s, a) => { const p = k => [Math.round(x + s * (13 + Math.cos(a) * k)), Math.round(by + 3 - Math.sin(a) * k)]; for (const [e, col] of [[1, ink], [0, '#e09a46']]) for (let k = 0; k < 5; k++) { const [u, v] = p(k); px(g, u - 1 - e, v - 1 - e, 2 + 2 * e, 2 + 2 * e, col); } const [u, v] = p(5); px(g, u - 3, v - 3, 6, 6, ink); px(g, u - 2, v - 2, 4, 4, '#fff0cb'); };
  arm(-1, rage ? .9 + Math.sin(t * 30) * .2 : -.7); arm(1, wave ? 1 + Math.sin(t * TAU * 128 / 30) * .4 : mood === 'wow' ? 1 : -.7);
  if (rage) for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { const u = (t * 2 + i / 3) % 1, r = 1 + u * 2; disc(g, x + s * (17 + u * 10), by - 11 - u * 9, r, u < .5 ? '#ffffff' : '#bccbc8'); }   // steam from both ears
  const blink = (t + .7) % 3 < .1, lx = Math.round(look[0] * 1.2), ly = Math.round(look[1]);
  for (const s of [-1, 1]) {
    const ex = x + s * 6 + dir + lx, ey = by + 1 + ly;
    px(g, x + s * 11 + dir - 2, by + 5, 4, 2, '#ff8f86'); px(g, x + s * 11 + dir - 1, by + 5, 2, 1, '#ffb3a6');   // rosy cheeks
    if (blink) { px(g, ex - 3, ey, 6, 2, ink); px(g, ex - 3, ey - 1, 1, 1, ink); px(g, ex + 2, ey - 1, 1, 1, ink); }
    else { px(g, ex - 3, ey - 3, 6, 7, ink); px(g, ex - 2, ey - 4, 4, 9, ink); px(g, ex - 2, ey + 2, 4, 2, '#8a4a1c'); px(g, ex - 1, ey + 3, 2, 1, '#e09a46'); px(g, ex - 2, ey - 3, 3, 3, '#fff'); px(g, ex + 1, ey + 1, 1, 1, '#fff'); }   // big glossy eyes
    for (let i = 0; i < 6; i++) px(g, ex + s * (i - 2) - (s < 0 ? 1 : 0), by - 5 + ly - Math.round(i * .6) + (rage ? 1 : 0), 1, 2, '#5a2714');   // short cross little brows
  }
  if (rage) { px(g, x - 3 + dir + lx, by + 5, 6, 5, ink); px(g, x - 2 + dir + lx, by + 4, 4, 1, ink); px(g, x - 2 + dir + lx, by + 7, 4, 2, '#ff7d86'); px(g, x - 2 + dir + lx, by + 5, 1, 1, '#fff'); px(g, x + 1 + dir + lx, by + 5, 1, 1, '#fff'); }   // tiny shout with two baby fangs
  else if (mood === 'yuck' || wave) { px(g, x - 4 + dir + lx, by + 5, 8, 4, ink); px(g, x - 3 + dir + lx, by + 6, 6, 2, '#fff'); px(g, x - 1 + dir + lx, by + 6, 1, 2, '#c9b8a8'); px(g, x + 1 + dir + lx, by + 6, 1, 2, '#c9b8a8'); }   // small gritted teeth
  else { px(g, x - 1 + dir + lx, by + 5, 3, 1, ink); px(g, x - 2 + dir + lx, by + 6, 1, 1, ink); px(g, x + 2 + dir + lx, by + 6, 1, 1, ink); }   // pout
  for (let j = 0; j < 8; j++) { const w = [4, 7, 9, 10, 11, 12, 12, 14][j]; px(g, x - w - 1, by - 15 + j, w * 2 + 3, 1, ink); px(g, x - w, by - 15 + j, w * 2 + 1, 1, j === 7 ? '#c8551a' : j < 2 ? '#ffc94d' : '#f58a26'); if (j > 0 && j < 7) px(g, x - w + 1, by - 15 + j, 4, 1, '#ffd98a'); }   // hard hat
  px(g, x - 1, by - 16, 3, 7, '#c8551a'); px(g, x + dir * 6 - 3, by - 14, 7, 7, ink); px(g, x + dir * 6 - 2, by - 13, 5, 5, lamp ? '#fff7c0' : '#8a8f94'); px(g, x + dir * 6 - 1, by - 12, 2, 2, '#fff');
  if (power > .05) for (const [a, l] of [[-1.25, 15], [-.85, 21], [-.45, 26], [0, 31], [.4, 25], [.8, 22], [1.2, 14]]) {   // the mould on his hat flares into tall spikes
    const L2 = l * power * (.92 + .08 * Math.sin(t * TAU * 4 + a * 5)), bx = x + a * 9, y0 = by - 11 + Math.abs(a) * 3; for (const [e, c] of [[2, ink], [1, css(PAL.green[3])], [0, '#e6fff0']]) for (let j = -e; j < L2 + e; j++) { const w = (1 - j / (L2 + e)) * 4.2 * (e === 0 ? .4 : 1) + (e === 2 ? 1 : 0); px(g, bx + Math.sin(a) * j - w, y0 - Math.cos(a) * j, Math.max(1, w * 2), 1, c); } }
  for (let i = 0; i < fuzz * 26 * (power > .05 ? 0 : 1); i++) { const a = -Math.PI * hash(i, 77), hx = x + Math.cos(a) * 13, hy = by - 9 + Math.sin(a) * 7; line(g, hx, hy, hx + Math.cos(a) * 3, hy - 3 - hash(i, 3) * 3, i % 3 ? css(PAL.white[3]) : css(PAL.green[3])); }   // he goes mouldy too
}

// ---- painted-once sprites, turned with hard pixels ----
const sprite = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d')); return c; };
function spin(g, s, x, y, a, ox = s.width / 2, oy = s.height / 2) { g.save(); g.imageSmoothingEnabled = false; g.translate(Math.round(x), Math.round(y)); g.rotate(a); g.drawImage(s, -ox, -oy); g.restore(); }   // turned with hard pixels
const nibC = sprite(120, 90, () => { });
function nibTurned(g, x, y, a, t, o) { const n = nibC.getContext('2d'); n.clearRect(0, 0, 120, 90); nib(n, 60, 70, t, { lamp: 0, ...o }); spin(g, nibC, x, y, a, 60, 56); }   // turns around his middle
