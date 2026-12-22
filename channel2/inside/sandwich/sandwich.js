// "The Forgotten Sandwich": a cutaway sandwich in a closed lunchbox, day 1 to day 60, with Nib the crumb. Uses ../core.js helpers.
// World = 270x480 pixels. Everything is a pure function of t; dayAt(t) drives all growth and decay.
const S = { rewind: 1.5, d1: 2.4, d3: 6, d5: 9, d10: 12.5, d20: 16.5, d30: 20.5, d45: 24.5, d60: 28 };
const DAYS = [[0, 60], [1.5, 60], [2.4, 1], [6, 1.6], [6.6, 3], [9, 3.7], [9.6, 5], [12.5, 6], [13.2, 10], [16.5, 12], [17.2, 20], [20.5, 22], [21.2, 30], [24.5, 33], [25.2, 45], [27.4, 48], [28, 60], [30, 60]];
function dayAt(t) { let i = 0; while (i < DAYS.length - 2 && DAYS[i + 1][0] <= t) i++; const a = DAYS[i], b = DAYS[i + 1]; return lerp(a[1], b[1], clamp((t - a[0]) / (b[0] - a[0]))); }
const SCAM = [[0, 135, 215, 1.2], [1.5, 135, 205, 1.35], [2.4, 135, 262, 1], [3.6, 135, 262, 1], [4.6, 118, 190, 1.7], [6, 118, 195, 1.75], [6.9, 125, 235, 1.6], [9, 125, 230, 1.7], [9.8, 135, 190, 1.45], [12.5, 135, 180, 1.55], [13.4, 135, 165, 1.3], [16.5, 135, 160, 1.2], [17.4, 135, 285, 1.6], [20.5, 135, 290, 1.7], [21.2, 135, 165, 1.35], [22.9, 135, 180, 2], [23.08, 135, 198, 1.12], [24.5, 135, 198, 1.12], [25.3, 135, 250, 1], [27.6, 135, 250, 1], [28.6, 135, 215, 1.18], [30, 135, 215, 1.2]];
function scamAt(t) { let i = 0; while (i < SCAM.length - 2 && SCAM[i + 1][0] <= t) i++; const a = SCAM[i], b = SCAM[i + 1], k = smooth((t - a[0]) / (b[0] - a[0])); return { x: lerp(a[1], b[1], k), y: lerp(a[2], b[2], k), z: lerp(a[3], b[3], k) }; }

// ---- beat grid: 128 BPM, 16 bars = 30 s, drop at 2.4 s. warp() turns real time into story time so every day jump lands on a beat ----
const BEAT = 60 / 128, DROP = 2.4, MARKS = [[0, 0], [2.4, 2.4], ...[[6, 8], [9, 14], [12.5, 22], [16.5, 30], [20.5, 39], [24.5, 47], [28, 55]].map(([s, b]) => [s, DROP + b * BEAT]), [30, 30]];
function warp(t) { let i = 0; while (i < MARKS.length - 2 && MARKS[i + 1][1] <= t) i++; const a = MARKS[i], b = MARKS[i + 1]; return lerp(a[0], b[0], (t - a[1]) / (b[1] - a[1])); }
const KICKS = [0, .75, 2.5];   // beats in a bar, same as the drums in sound.py
function thump(t) { const all = ((t - DROP) / BEAT + 64) % 64, bar = Math.floor(all / 4), b = all % 4; if (bar === 7 || bar === 10 || bar === 15) return 0; return Math.max(...KICKS.map(k => b >= k ? Math.exp(-(b - k) * 5) : 0)); }
const rgb = h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
const R = o => o.split(' ').map(rgb);
const PAL = {   // dark -> light ramps
  bread: R('#6b3f22 #a86f3a #d29c5b #e8bf80 #f6dba6 #fff0cb'), crust: R('#3e1d10 #6b3318 #96501f #bf722c #e09a46'), stale: R('#3a2c22 #5d4a36 #857052 #a8946f #c7b48c #ddcfaa'),
  lettuce: R('#0f3a1e #1d6a2c #3a9a3a #73c74a #b4e877'), tomato: R('#5a0f12 #961b1c #cc332a #ee5a3e #ff9470'), cheese: R('#9a5210 #cf7d14 #f2a922 #ffcb45 #ffe789'),
  ham: R('#7a2b40 #ad4a5c #d87480 #f09da0 #ffc9c0'), slime: R('#1d1a10 #38301a #5b4a22 #82692e #a98d45'), void: R('#030b0d #061317 #0a1d21 #0f282b'),
  green: R('#0c3430 #17594a #2b8566 #5cb388 #a5dfb4'), white: R('#5e6f78 #8fa3a6 #bccbc8 #e2ebe2 #ffffff'), black: R('#0b0a14 #1c1a2c #37334d #625d7c #a29dbb'), blue: R('#142a4a #22508a #3f82bd #7dbbe0 #c8ecff'),
};
const BAY = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
const tone = (ramp, v, x, y) => ramp[Math.max(0, Math.min(ramp.length - 1, Math.floor(clamp(v, 0, .999) * (ramp.length - 1) + (BAY[(y & 3) * 4 + (x & 3)] + .5) / 16)))];   // ordered dither
const css = c => `rgb(${c[0]},${c[1]},${c[2]})`;

// ---- static noise fields ----
const W = 310, H = 520, OX = 20, OY = 20, PORE = new Float32Array(W * H), GRAIN = new Float32Array(W * H);
(() => {   // cellular pores for the crumb of the bread; smooth value noise for stains and folds
  const cell = 11;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const gx = Math.floor(x / cell), gy = Math.floor(y / cell); let best = 9, ang = 0;
    for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) {
      const a = gx + i, b = gy + j, qx = (a + hash(a, b)) * cell, qy = (b + hash(a, b + 91)) * cell, r = 1.5 + 5.2 * Math.pow(hash(a + 47, b), 2), dx = (x - qx) / (1.35 * r), dy = (y - qy) / r, q = Math.hypot(dx, dy);
      if (q < best) { best = q; ang = dy; }
    }
    PORE[y * W + x] = best < 1 ? -1 + ang * .5 : best < 1.4 ? (ang < 0 ? .35 : .9) : .6;   // hole (shadowed top, lit floor) | rim | crumb
    const n = (s, o) => { const u = x / s, v = y / s, iu = Math.floor(u), iv = Math.floor(v), fu = smooth(u - iu), fv = smooth(v - iv); return lerp(lerp(hash(iu, iv + o), hash(iu + 1, iv + o), fu), lerp(hash(iu, iv + 1 + o), hash(iu + 1, iv + 1 + o), fu), fv); };
    GRAIN[y * W + x] = .6 * n(22, 0) + .4 * n(7, 50);
  }
})();

// ---- layer geometry (y of each boundary at x, on day d) ----
function layers(x, d) {
  const dry = ramp(d, 25, 60), rot = ramp(d, 9, 22), sag = rot * 11 * Math.sin((x + 20) / 310 * Math.PI) - dry * 7 * Math.sin((x + 20) / 310 * Math.PI);
  const w = Math.sin(x * .045) * 2.5 + Math.sin(x * .13 + 1) * 1.2, top = 196 + sag + w * .7;
  const b1 = top + 78 - dry * 8, lt = 20 - rot * 11, tm = 34 - rot * 20 - dry * 4, ch = 15 - dry * 2, hm = 26 - dry * 7;
  const y1 = b1 + w, y2 = y1 + lt + Math.sin(x * .21) * 3 * (1 - rot), y3 = y2 + tm, y4 = y3 + ch + Math.max(0, Math.sin(x * .05 + 2)) * 5, y5 = y4 + hm, y6 = 438;
  return [top, y1, y2, y3, y4, y5, y6];
}
// ---- mould colonies on the top crust: [x, birth day, colour] ----
const COL = [[96, 1.7, 'green'], [196, 3.2, 'green'], [30, 4, 'blue'], [248, 5.5, 'black'], [146, 7, 'black']];
const colonyR = (c, d) => d < c[1] ? 0 : 74 * (1 - Math.exp(-(d - c[1]) / 9));
// ---- hyphae: threads that grow down through the crumb; every pixel knows the day it appeared ----
const HYPH = [];
(() => {
  let n = 0;
  COL.forEach(([cx, born], ci) => {
    const tips = []; for (let k = 0; k < 9; k++) tips.push([cx, 0, Math.PI * (k + .5) / 9, born + .15, 0]);
    while (tips.length && n < 9000) {
      let [x, y, a, day, len] = tips.shift(); const max = 34 + hash(n, 3) * 50;
      for (; len < max; len++) {
        a += (hash(++n, ci) - .5) * .55; if (Math.sin(a) < -.1) a = Math.PI / 2 + (hash(n, 9) - .5); x += Math.cos(a); y += Math.sin(a) * .8; day += .055 + .02 * (ci > 0);
        if (y > 74 || x < -18 || x > 288) break; HYPH.push([x, y, day, len]);
        if (hash(n, 21) < .045 && tips.length < 46) tips.push([x, y, a + (hash(n, 5) < .5 ? .8 : -.8), day, len * .6]);
      }
    }
  });
})();
// ---- spore towers: the mould city ----
const TOWER = [];
for (let i = 0; i < 46; i++) { const x = -14 + i * 6.6 + (hash(i, 1) - .5) * 6, near = COL.reduce((a, c) => Math.abs(c[0] - x) < Math.abs(a[0] - x) ? c : a), big = hash(i, 2);
  if (Math.abs(x - 135) < 17) continue;   // Nib's plaza stays clear
  TOWER.push({ x, h: 20 + big * big * 78, r: 3 + big * 6.5, born: Math.max(5.5, near[1] + 2 + hash(i, 4) * (big > .6 ? 2 : 9) + (near[2] === 'black' ? 11 : 0)), kind: near[2], lean: (hash(i, 6) - .5) * 14, z: hash(i, 8) }); }
TOWER.sort((a, b) => a.z - b.z);

function ball(g, x, y, r, ramp, seed, spk = 1) {   // shaded, speckled spore head
  const Rr = Math.ceil(r); x = Math.round(x); y = Math.round(y);
  for (let j = -Rr - 1; j <= Rr + 1; j++) for (let i = -Rr - 1; i <= Rr + 1; i++) { const q = Math.hypot(i, j) / r; if (q > 1.16) continue;
    const c = q > .98 ? ramp[0] : tone(ramp, .62 - (i * .32 + j * .5) / r - q * q * .22 + (spk ? (hash(i + seed * 7, j) - .5) * .34 : 0), x + i, y + j); g.fillStyle = css(c); g.fillRect(x + i, y + j, 1, 1); }
}
const towerK = (w, d) => clamp((d - w.born) / 5) * (1 - .93 * burnt(w.x, NOW));
function stalk(g, t, w, base, d) {
  const k = towerK(w, d); if (k <= 0) return; const h = w.h * smooth(k), sway = Math.sin(t * TAU / 5 + w.x) * 1.5 * k, ramp = PAL[w.kind], st = w.kind === 'black' ? PAL.white : PAL.green;
  const pt = u => [w.x + w.lean * u * u * k + sway * u, base - h * u];
  for (let u = 0; u <= 1; u += 1 / Math.max(6, h)) { const [x, y] = pt(u), th = w.r > 6 ? 3 : 2; px(g, x - 1, y, th + 2, 1, css(st[0])); px(g, x, y, th, 1, css(st[2])); px(g, x, y, 1, 1, css(st[3])); }
  const [hx, hy] = pt(1), ripe = clamp((d - w.born - 2) / 4), rr = Math.max(1.3, w.r * smooth(clamp(k * 1.4 - .4)));
  if (w.kind === 'green' && w.r > 3.8) {   // brush head: chains of beads fanning out
    const n = 5; for (let a = 0; a < n; a++) { const an = -Math.PI / 2 + (a - 2) * .42; for (let b = 0; b < 4; b++) { const q = rr * (.4 + b * .5); ball(g, hx + Math.cos(an) * q, hy + Math.sin(an) * q, Math.max(1.4, rr * .34), ripe > b / 4 ? ramp : PAL.white, a * 9 + b, 0); } }
  } else ball(g, hx, hy - rr, rr, ripe > .3 ? ramp : PAL.white, w.x);
}

// ---- the power-up (story time): charge for one bar, blast right, then left; the mould grows back by day 45 ----
const PW0 = 21, BR = 23, BL = 23.75, BE = 24.45;
const powerAt = t => t < 1.5 || t >= 28 ? .45 : t < 2.2 ? .45 * (1 - ramp(t, 1.5, 2.1)) : t < BR ? ramp(t, PW0, 22.8) * .9 : t < 24.9 ? 1 - ramp(t, 24.45, 24.9) : 0;
const beamDir = t => t >= BR && t < BL - .04 ? 1 : t >= BL && t < BE ? -1 : 0;
const hitTime = x => (x > 135 ? BR : BL) + .03 + Math.abs(x - 135) / 900;   // when the beam front reaches x
const burnt = (x, t) => t < BR || t > 27 ? 0 : ramp(t, hitTime(x), hitTime(x) + .12) * (1 - ramp(t, 24.7, 25.9));
let NOW = 0;
function aura(g, x, y, t, k) {   // jagged flame tongues, floating crumbs, glowing cracks in the crust
  if (k <= .02) return; const f = Math.floor(t * 20) % 600;
  for (let i = -30; i <= 30; i++) { const edge = 1 - (i / 31) ** 2, h = k * edge * (44 + 16 * Math.sin(i * .9 + f * 1.7) + 26 * hash(Math.floor((i + 40) / 3), f)); if (h < 2) continue;
    for (let j = 0; j < h; j++) { const u = j / h; if (u > .55 && (x + i + j + f & 1)) continue; px(g, x + i, y - j, 1, 1, u + Math.abs(i) / 60 < .42 ? '#fff0a8' : u + Math.abs(i) / 90 < .75 ? '#ffb02e' : '#f0561d'); } }
  for (let i = 0; i < 14 * k; i++) { const u = (t * (1 + (i % 2)) + hash(i, 5)) % 1, X0 = x + (hash(i, 6) - .5) * 100; px(g, X0, y - u * 62, 3, 3, '#3e1d10'); px(g, X0, y - u * 62, 2, 2, '#e8bf80'); }
  for (let i = 0; i < 5; i++) { let cx = x + (i - 2) * 7, cy = y; for (let s = 0; s < 26 * k; s++) { cx += (i - 2) * .35 + (hash(i * 40 + s, 9) - .5) * 2.4; cy += .75; px(g, cx - 1, cy, 3, 1, '#3e1d10'); px(g, cx, cy, 1, 1, s < 16 ? '#ffd45a' : '#f0561d'); } }
  if (f % 4 < 2) for (const s of [-1, 1]) { let bx = x + s * 17, by = y - 6; for (let i = 0; i < 9 * k; i++) { const nx = bx + (hash(f, i + s * 20) - .4) * 7 * s, ny = by - 5; line(g, bx, by, nx, ny, '#c9fff0', 1); bx = nx; by = ny; } }   // crackle
}
function beam(g, x, y, t) {   // headlamp beam: hard pixel bands, a bright muzzle, chunks of blown-up mould
  const s = beamDir(t); if (!s) return; const t0 = s > 0 ? BR : BL, len = Math.min(190, (t - t0) * 1400 + 20), f = Math.floor(t * 30), wob = Math.sin(f * 2.1) * 2, end = (s > 0 ? BL : BE) - t, sq = clamp(end / .12);
  for (let i = 0; i < len; i++) { const w = (9 + Math.min(12, i * .16) + wob + Math.sin(i * .35 - f * 2) * 1.6) * sq, X0 = x + s * i; for (const [q, c] of [[1.35, '#f0561d'], [1.1, '#ffb02e'], [.8, '#fff0a8'], [.45, '#ffffff']]) px(g, X0, y - w * q, 1, w * q * 2, c); }
  disc(g, x, y, (12 + wob) * sq, '#ffb02e'); disc(g, x, y, (8 + wob) * sq, '#ffffff');
}
function debris(g, t) { if (t < BR || t > 25) return;
  for (const [n, w] of TOWER.entries()) { const u = t - hitTime(w.x); if (u < 0 || u > .9) continue; const s = w.x > 135 ? 1 : -1, r = PAL[w.kind];
    for (let i = 0; i < 9; i++) { const X0 = w.x + s * u * (30 + hash(n, i) * 120), Y0 = 190 - hash(n, i + 20) * w.h - u * (90 + hash(n, i + 40) * 90) + u * u * 260, z = Math.ceil((1 - u) * (2 + hash(n, i + 60) * 4)); if (Y0 > 205) continue; px(g, X0 - 1, Y0 - 1, z + 2, z + 2, css(r[0])); px(g, X0, Y0, z, z, css(r[2 + i % 3])); } } }

// ---- Nib: a toasted crumb with a hard hat and headlamp. (x, y) = ground point ----
const heat = (c, k, j) => { k *= clamp((8 - j) / 14); return [c[0], lerp(c[1], 58, k), lerp(c[2], 40, k)]; };   // anger flushes him red from the top
function nib(g, x, y, t, o = {}) {
  const { dir = 1, walk = 0, look = [0, 0], mood = 'ok', wave = 0, fuzz = 0, tilt = 0, lamp = 1, power = 0 } = o; x = Math.round(x);   // he is always angry: 'ok' grumpy, 'yuck' gritted teeth, 'wow' full rage
  const rage = mood === 'wow', ph = t * 13, bob = walk ? Math.round(Math.abs(Math.sin(ph)) * 3) : rage ? Math.floor(t * 30) & 1 : Math.round((Math.sin(t * TAU / 2.5 + .4) + 1) * .5), by = Math.round(y) - 14 - bob, c = PAL.bread, ink = '#2a130c';
  if (lamp) for (let i = 12; i < 74; i += 1) for (let j = -i * .3; j <= i * .3; j++) if (((x + i * dir) + Math.round(by + j) * 2 & 3) === 0) { g.fillStyle = `rgba(255,236,150,${(.55 * (1 - i / 74)).toFixed(2)})`; g.fillRect(x + dir * i, Math.round(by - 10 + j + i * .12), 1, 1); }   // dithered headlamp beam
  for (const s of [-1, 1]) { const st = walk ? Math.round(Math.sin(ph) * 3 * s) : 0, up = walk ? Math.max(0, Math.round(Math.cos(ph) * 2 * s)) : 0; px(g, x + s * 5 - 1 + st * .5, by + 8, 3, 6 + bob - up, ink); px(g, x + s * 5 - 2 + st + (dir > 0 ? 0 : -1), by + 12 + bob - up, 6, 3, '#7a2f22'); px(g, x + s * 5 - 2 + st + (dir > 0 ? 0 : -1), by + 14 + bob - up, 6, 1, ink); }
  px(g, x - dir * 14 - 3, by - 5, 7, 12, ink); px(g, x - dir * 14 - 2, by - 4, 5, 10, '#2f8f86'); px(g, x - dir * 14 - 2, by - 4, 5, 3, '#5fc9b8');   // little backpack
  for (let j = -12; j <= 11; j++) for (let i = -13; i <= 13; i++) {   // lumpy toasted body
    const an = Math.atan2(j, i), rad = 10.6 + Math.sin(an * 5 + 1) * .9 + Math.sin(an * 3) * .9, q = Math.hypot(i / 1.08, j) / rad; if (q > 1.09) continue;
    const pore = hash(Math.round(i / 2) + 60, Math.round(j / 2) + 8) < .12 && q < .8;
    g.fillStyle = q > .94 ? ink : css(q > .82 && j > -3 ? PAL.crust[3] : pore ? c[2] : heat(tone(c, .8 - i * .018 - j * .03, i + 40, j + 40), rage ? .62 : .22, j)); g.fillRect(x + i, by + j, 1, 1);
  }
  const arm = (s, a) => { const p = k => [Math.round(x + s * (11 + Math.cos(a) * k)), Math.round(by + 3 - Math.sin(a) * k)]; for (const [e, col] of [[1, ink], [0, '#e09a46']]) for (let k = 0; k < 8; k++) { const [u, v] = p(k); px(g, u - 1 - e, v - 1 - e, 2 + 2 * e, 2 + 2 * e, col); } const [u, v] = p(8); px(g, u - 3, v - 3, 6, 6, ink); px(g, u - 2, v - 2, 4, 4, '#fff0cb'); };
  arm(-1, rage ? .9 + Math.sin(t * 30) * .2 : -.7); arm(1, wave ? 1 + Math.sin(t * TAU * 128 / 30) * .4 : mood === 'wow' ? 1 : -.7);
  if (rage) for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { const u = (t * 2 + i / 3) % 1, r = 1 + u * 3; disc(g, x + s * (15 + u * 12), by - 11 - u * 9, r, u < .5 ? '#ffffff' : '#bccbc8'); }   // steam from both ears
  const blink = (t + .7) % 3 < .1, big = 0;
  for (const s of [-1, 1]) { const ex = x + s * 5 + dir; if (blink) { px(g, ex - 2, by, 5, 1, ink); continue; }
    px(g, ex - 3, by - 3 - big, 7, 7 + big * 2, ink); px(g, ex - 2, by - 3 - big, 5, 7 + big * 2, '#fff'); px(g, ex - 1 + Math.round(look[0] * 1.4), by - 1 + Math.round(look[1] * 2), 3, 3, ink); px(g, ex - 1 + Math.round(look[0] * 1.4), by - 1 + Math.round(look[1] * 2), 1, 1, '#fff'); }
  for (const s of [-1, 1]) for (let i = 0; i < 9; i++) { const q = s * (1 + i) + dir, h = by - 1 - Math.round(i * .55); px(g, x + q, h - 3, 1, 3, ink); px(g, x + q, h - 5, 1, 2, i ? '#8a3a1c' : ink); }   // heavy V brows cut across the eyes
  if (rage) { px(g, x - 5 + dir, by + 4, 11, 6, ink); px(g, x - 4 + dir, by + 5, 9, 1, '#fff'); px(g, x - 3 + dir, by + 7, 7, 2, '#e4576a'); }   // shouting
  else if (mood === 'yuck' || wave) { px(g, x - 5 + dir, by + 4, 11, 5, ink); px(g, x - 4 + dir, by + 5, 9, 3, '#fff'); for (const q of [-2, 1]) px(g, x + q + dir, by + 5, 1, 3, ink); px(g, x - 4 + dir, by + 6, 9, 1, '#9c8a7c'); }   // gritted teeth
  else { px(g, x - 3 + dir, by + 5, 7, 1, ink); px(g, x - 4 + dir, by + 6, 2, 2, ink); px(g, x + 3 + dir, by + 6, 2, 2, ink); }   // scowl
  for (let j = 0; j < 8; j++) { const w = [5, 8, 10, 11, 12, 12, 12, 14][j]; px(g, x - w - 1, by - 15 + j, w * 2 + 3, 1, ink); px(g, x - w, by - 15 + j, w * 2 + 1, 1, j === 7 ? '#c8551a' : j < 2 ? '#ffc94d' : '#f58a26'); if (j > 0 && j < 7) px(g, x - w + 1, by - 15 + j, 4, 1, '#ffd98a'); }   // hard hat
  px(g, x - 1, by - 16, 3, 7, '#c8551a'); px(g, x + dir * 6 - 3, by - 14, 7, 7, ink); px(g, x + dir * 6 - 2, by - 13, 5, 5, lamp ? '#fff7c0' : '#8a8f94'); px(g, x + dir * 6 - 1, by - 12, 2, 2, '#fff');
  if (power > .05) for (const [a, l] of [[-1.25, 15], [-.85, 21], [-.45, 26], [0, 31], [.4, 25], [.8, 22], [1.2, 14]]) {   // the mould on his hat flares into tall spikes
    const L2 = l * power * (.92 + .08 * Math.sin(t * TAU * 4 + a * 5)), bx = x + a * 9, y0 = by - 11 + Math.abs(a) * 3; for (const [e, c] of [[2, ink], [1, css(PAL.green[3])], [0, '#e6fff0']]) for (let j = -e; j < L2 + e; j++) { const w = (1 - j / (L2 + e)) * 4.2 * (e === 0 ? .4 : 1) + (e === 2 ? 1 : 0); px(g, bx + Math.sin(a) * j - w, y0 - Math.cos(a) * j, Math.max(1, w * 2), 1, c); } }
  for (let i = 0; i < fuzz * 26 * (power > .05 ? 0 : 1); i++) { const a = -Math.PI * hash(i, 77), hx = x + Math.cos(a) * 13, hy = by - 9 + Math.sin(a) * 7; line(g, hx, hy, hx + Math.cos(a) * 3, hy - 3 - hash(i, 3) * 3, i % 3 ? css(PAL.white[3]) : css(PAL.green[3])); }   // he goes mouldy too
}

// ---- the set, painted per pixel ----
let SBUF, SIMG;
function drawSet(g, t, d) {
  SIMG = SIMG || g.createImageData(W, H); const D = SIMG.data, stale = ramp(d, 8, 45) * .85, rot = ramp(d, 9, 22), dry = ramp(d, 28, 60), green = ramp(d, 12, 40);
  const cols = COL.map(c => [c[0], colonyR(c, d), PAL[c[2]], c[1]]);
  for (let xi = 0; xi < W; xi++) {
    const x = xi - OX, L = layers(x, d);
    for (let yi = 0; yi < H; yi++) {
      const y = yi - OY, i = yi * W + xi, gr = GRAIN[i]; let c;
      if (y < L[0]) { const st = Math.abs(((x + 400) % 90) - 45) < 1; c = tone(PAL.void, .18 + (y / 260) * .5 + (gr - .5) * .25 + (st ? .15 : 0), x + 40, y + 40); }   // closed lunchbox: dark teal ribs
      else if (y < L[1]) c = bread(x, y, i, y - L[0], L[1] - y, 1);
      else if (y < L[2]) { const v = .5 + Math.sin(x * .21 + y * .5) * .3 + (gr - .5) * .5 - (y > L[2] - 2 ? .4 : 0); c = mix(tone(PAL.lettuce, v, x + 40, y), tone(PAL.slime, v * .9, x + 40, y), rot); if ((x + Math.floor(y * 1.5) + 400) % 23 === 0) c = mix(PAL.lettuce[4], PAL.slime[3], rot); }
      else if (y < L[3]) {   // tomato: skin, flesh, seed pockets of jelly
        const e = Math.min(y - L[2], L[3] - y), u = ((x + 460) % 58) - 29, vv = (y - (L[2] + L[3]) / 2) / Math.max(4, (L[3] - L[2]) / 2), pk = Math.hypot(u / 20, vv / .62);
        let v = .62 + (gr - .5) * .5 - (e < 2 ? .5 : 0); c = pk < 1 && e > 2 ? tone(PAL.tomato, .92 - pk * .3, x + 40, y) : tone(PAL.tomato, v, x + 40, y); if (pk < .75 && hash(Math.floor((x + 40) / 4), Math.floor(y / 5)) < .3 && ((x + 40) % 4) < 2 && y % 5 < 3) c = PAL.cheese[4]; c = mix(c, tone(PAL.slime, .35 + gr * .6, x + 40, y), rot * .8);
      } else if (y < L[4]) { const e = y - L[3], hole = Math.hypot(((x + 430) % 47) - 20, (e - 8) * 1.4) < 5; c = tone(hole ? PAL.crust : PAL.cheese, hole ? .7 : .85 - e * .035 + (gr - .5) * .3 - (L[4] - y < 2 ? .4 : 0), x + 40, y); c = mix(c, tone(gr > .55 ? PAL.blue : PAL.stale, .3 + gr * .6, x + 40, y), ramp(d, 14, 40) * (gr > .5 ? .9 : .35)); }
      else if (y < L[5]) { const f = Math.sin((y - L[4]) * .75 + Math.sin(x * .06) * 2.5) * .28; c = tone(PAL.ham, .6 + f + (gr - .5) * .4 - (L[5] - y < 2 ? .4 : 0), x + 40, y); if (f > .2 && gr > .55) c = PAL.ham[4]; c = mix(c, tone(gr > .52 ? PAL.green : PAL.slime, .3 + gr * .6, x + 40, y), green * .75); }
      else if (y < L[6]) c = bread(x, y, i, y - L[5], L[6] - y, 0);
      else c = tone(PAL.void, .9 - (y - L[6]) * .02 + (y - L[6] < 2 ? .5 : 0) + (gr - .5) * .3, x + 40, y);
      if (y >= L[0]) for (let k = 1; k < 6; k++) if (Math.abs(y - L[k]) < 1) c = mix(c, [40, 18, 14], .75);
      const q = i * 4; D[q] = c[0]; D[q + 1] = c[1]; D[q + 2] = c[2]; D[q + 3] = 255;
    }
  }
  g.putImageData(SIMG, 0, 0);
  function mix(a, b, k) { return k <= 0 ? a : k >= 1 ? b : [lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)]; }
  function bread(x, y, i, up, dn, isTop) {
    const crust = isTop ? up : dn, gr = GRAIN[i]; let c;
    if (crust < 9 + gr * 5) c = mix(tone(PAL.crust, .8 - crust * .035 + (gr - .5) * .5 + (crust < 2 ? .2 : 0), x + 40, y), PAL.stale[1], stale * .4);
    else { const p = PORE[i], v = p < 0 ? .22 + (p + 1) * .35 : p * .85 + (gr - .5) * .35 + .12; c = mix(tone(PAL.bread, v, x + 40, y), tone(PAL.stale, v * .9, x + 40, y), stale); }
    if (isTop) for (const [cx, r, ramp, born] of cols) if (r > 0) {   // colony stain: coloured heart, white growing edge
      const q = Math.hypot(x - cx, up * 1.25) + (gr - .5) * 22; if (q < r) { const inner = r - q, ripe = clamp((d - born - 4) / 5); const m = tone(inner > 13 && ripe > .2 ? ramp : PAL.white, .28 + gr * .6 + (PORE[i] < 0 ? -.2 : .08), x + 40, y); c = mix(c, m, clamp(inner / 14) * (.35 + .5 * ripe)); }
    } else { const q = gr * 60 + dn * .2; if (q < green * 34) c = mix(c, tone(PAL.green, .3 + gr, x + 40, y), .7); }
    return c;
  }
}
function groundAt(x, d) { return Math.round(layers(x, d)[0]); }
const HSH = Array.from({ length: 1024 }, (_, i) => css(PAL.white[[0, 1, 2, 2, 3, 4][Math.floor(hash(i, 88) * 6)]]));
function drawWorld(g, t) {   // g: 310x520 context, world origin at (20,20)
  const d = dayAt(t); NOW = t; g.setTransform(1, 0, 0, 1, 0, 0); drawSet(g, t, d); g.setTransform(1, 0, 0, 1, OX, OY);
  for (const [x, y, day, len] of HYPH) if (d > day) { const fresh = d - day < .35, Y = groundAt(x, d) + y; px(g, x, Y, 1, 1, fresh ? '#fff' : HSH[(len * 7 + Math.round(x) * 3 & 1023)]); if (len < 14) px(g, x + 1, Y, 1, 1, css(PAL.white[1])); }
  const back = TOWER.filter(w => w.z < .55), front = TOWER.filter(w => w.z >= .55);
  for (const w of back) stalk(g, t, w, groundAt(w.x, d), d);
  fuzz(g, t, d, 0);
  scene(g, t, d);
  for (const w of front) stalk(g, t, w, groundAt(w.x, d) + 3, d);
  fuzz(g, t, d, 1); debris(g, t); beam(g, 135 + beamDir(t) * 7, groundAt(135, d) - 26, t); slime(g, t, d); spores(g, t, d);
}
function fuzz(g, t, d, front) {   // soft white lawn along the crust
  for (let i = 0; i < 520; i++) { const x = -18 + (i * .588) + hash(i, front + 11) * 2, c = COL.find(c => Math.abs(c[0] - x) < colonyR(c, d) * 1.02); if (!c) continue;
    const k = clamp((colonyR(c, d) - Math.abs(c[0] - x)) / 16) * ramp(d, 2.5, 6), h = k * (4 + hash(i, 31) * (front ? 7 : 15)) * (front && Math.abs(x - 135) < 18 ? .5 : 1), y = groundAt(x, d) + (front ? 4 : 1), sw = Math.sin(t * TAU / 3 + x * .1) * h * .1;
    if (h < 1) continue; const col = d - c[1] > 7 && hash(i, 5) < .45 ? PAL[c[2]] : PAL.white; line(g, x, y, x + (hash(i, 8) - .5) * 5 + sw, y - h, css(col[1 + Math.floor(hash(i, 2) * 3)])); px(g, x + (hash(i, 8) - .5) * 5 + sw, y - h, 1, 1, css(col[4])); }
}
function slime(g, t, d) {   // rotten juice: drips down the cut face, with bacteria rods swimming in it
  const k = ramp(d, 11, 20) * (1 - ramp(d, 30, 44)); if (k <= 0) return;
  for (let i = 0; i < 11; i++) { const x = -8 + i * 27 + hash(i, 4) * 9, y0 = layers(x, d)[2], len = k * (24 + hash(i, 6) * 62) + Math.sin(t * 1.3 + i) * 3 * k, w = 2 + Math.round(hash(i, 7) * 3);
    for (let y = 0; y < len; y++) { const u = y / len, q = Math.max(1, Math.round((w + 3) * (1 - u) * (1 - u) + 1 + Math.sin(y * .22 + i * 2) * .8 + (u > .85 ? w * .6 : 0))); px(g, x - q - 1, y0 + y, q * 2 + 3, 1, css(PAL.slime[1])); px(g, x - q, y0 + y, q * 2 + 1, 1, css(PAL.slime[y > len - 5 ? 3 : 2])); px(g, x - q + 1, y0 + y, 1, 1, css(PAL.slime[4])); } disc(g, x, y0 + len, w + 2, css(PAL.slime[3])); px(g, x - 1, y0 + len - 2, 2, 2, '#f1dc93'); }
  for (let i = 0; i < 34; i++) { const x = ((hash(i, 40) * 300 + t * (4 + hash(i, 41) * 7) * (i & 1 ? 1 : -1)) % 300 + 300) % 300 - 15, L = layers(x, d), y = L[2] + 3 + hash(i, 42) * (L[3] - L[2] + 26) + Math.sin(t * 5 + i) * 1.5, n = Math.round(6 * k); if (n < 2) continue;
    const c = i % 3 ? ['#23104a', '#8a5be0', '#d4b4ff'] : ['#0b3a3a', '#36c0a4', '#b5ffe2']; px(g, x - 1, y - 1, n + 2, 5, c[0]); px(g, x, y, n, 3, c[1]); px(g, x + 1, y, n - 2, 1, c[2]); px(g, x + (i & 1 ? -3 : n + 1), y + 1 + Math.round(Math.sin(t * 12 + i)), 2, 1, c[1]); }
}
function spores(g, t, d) {   // drifting spores, more each week; periods divide 30 s so the loop joins
  const n = Math.round(ramp(d, 9, 45) * 90); for (let i = 0; i < n; i++) { const per = [7.5, 10, 15][i % 3], u = (t / per + hash(i, 60)) % 1, x = hash(i, 61) * 290 - 10 + Math.sin((t / per * 2 + hash(i, 62)) * TAU) * 9, y = 200 - u * 230, c = i % 4 ? PAL.green[3] : PAL.blue[3]; if (y > groundAt(x, d)) continue; px(g, x, y, i % 5 ? 1 : 2, i % 5 ? 1 : 2, css(c)); }
}
const HERO = t => { const k = clamp((t - 3.1) / 1.6); return [96 + Math.sin(k * 9) * 10 * (1 - k), lerp(30, groundAt(96, 1) - 3, k)]; };   // the first spore floats down
function scene(g, t, d) {   // what Nib does
  const gy = x => groundAt(x, d) + 1;
  if (t >= 3.1 && t < 7.2) { const [x, y] = HERO(t); ball(g, x, y, 3.2 + ramp(t, 5.4, 6.6) * 1.6, PAL.green, 3); }
  if (t < S.rewind || t >= S.d60) { nibHome(g, t, d, gy); aura(g, 135, gy(135), t, powerAt(t)); nib(g, 135, gy(135), t, { wave: 1, fuzz: 1, power: powerAt(t) * 1.4, look: [0, 0] }); }
  else if (t < S.d1) { aura(g, 135, gy(135), t, powerAt(t)); nib(g, 135, gy(135), t, { mood: 'wow', fuzz: 1 - ramp(t, 1.5, 2.2), power: powerAt(t) * 1.4, lamp: 0 }); }
  else if (t < S.d3) { const x = lerp(230, 135, ramp(t, 2.4, 4.2)); nib(g, x, gy(x), t, { dir: -1, walk: t < 4.2, look: [-1, t < 4.6 ? -.6 : .6], mood: t > 4.7 ? 'wow' : 'ok' }); }
  else if (t < S.d5) nib(g, 135 + ramp(t, 6.2, 6.8) * 14, gy(140) - Math.round(Math.abs(Math.sin(clamp((t - 6.2) / .6) * Math.PI)) * 12), t, { dir: -1, look: [-1, 1], mood: 'wow' });
  else if (t < S.d10) { const x = 149 - ramp(t, 9.2, 11.6) * 14; nib(g, x, gy(x) + 2, t, { dir: -1, walk: t > 9.2 && t < 11.6, look: [-1, 0], mood: t > 11.4 ? 'wow' : 'yuck' }); }
  else if (t < S.d20) nib(g, 135, gy(135), t, { dir: t < 14.6 ? -1 : 1, look: [t < 14.6 ? -1 : 1, -1], mood: 'wow' });
  else if (t < S.d30) { const x = 205 - (t - S.d20) * 26, L = layers(x, d), y = L[3] - 4 + Math.round(Math.sin(t * 2.6) * 2); for (let i = -20; i <= 20; i++) { const q = Math.round(i * i / 90 + Math.sin(i * .9)); px(g, x + i, y - q, 1, 5, css(PAL.lettuce[0])); px(g, x + i, y - q, 1, 3, css(PAL.lettuce[i % 5 ? 3 : 4])); } nib(g, x, y, t, { dir: -1, look: [-1, 0], mood: 'yuck', fuzz: .15 }); }   // surfing the juice on a lettuce scrap
  else if (t < S.d45) { const k = powerAt(t), r = t >= BL - .04 ? -1 : 1, lift = Math.round(ramp(t, 21.4, 22.8) * 7 * k); aura(g, 135, gy(135), t, k); nib(g, 135 - beamDir(t) * 2 + (t > 22.2 && t < BE ? (Math.floor(t * 30) & 1) : 0), gy(135) - lift, t, { dir: r, look: [r, t < PW0 ? -1 : 0], mood: 'wow', fuzz: ramp(t, 20.6, 21) * .5, power: k }); }
  else { nibHome(g, t, d, gy, ramp(t, 25.4, 27)); nib(g, 135, gy(135), t, { dir: 1, look: [1, 0], mood: 'yuck', fuzz: .7 + ramp(t, 25, 28) * .3 }); }
}
function nibHome(g, t, d, gy, k = 1) {   // toothpick flag and a string of glowing spore lanterns
  const y = gy(118), h = Math.round(62 * k); if (h < 3) return; for (let j = 0; j < h; j++) { px(g, 115, y - j, 4, 1, '#2a130c'); px(g, 116, y - j, 2, 1, j % 9 ? '#d9a55e' : '#b98343'); }
  for (let i = 0; i < 24 * k; i++) { const wv = Math.round(Math.sin(t * TAU / 1.5 - i * .3) * 2 * i / 24); px(g, 119 + i, y - h + wv, 1, 15, '#2a130c'); px(g, 119 + i, y - h + 1 + wv, 1, 13, i % 8 < 4 ? '#f58a26' : '#ffd98a'); }
}
