// "The Forgotten Sandwich": a cutaway sandwich in a closed lunchbox, day 1 to day 60, with Nib the crumb. Uses ../core.js helpers.
// World = 270x480 pixels. Everything is a pure function of t; dayAt(t) drives all growth and decay.
const S = { rewind: 1.5, d1: 2.4, d3: 6, d5: 9, d10: 12.5, d20: 16.5, d30: 20.5, d45: 24.5, d60: 28 };
const DAYS = [[0, 60], [1.5, 60], [2.4, 1], [6, 1.6], [6.6, 3], [9, 3.7], [9.6, 5], [12.5, 6], [13.2, 10], [16.5, 12], [17.2, 20], [20.5, 22], [21.2, 30], [24.5, 33], [25.2, 45], [27.4, 48], [28, 60], [30, 60]];
function dayAt(t) { let i = 0; while (i < DAYS.length - 2 && DAYS[i + 1][0] <= t) i++; const a = DAYS[i], b = DAYS[i + 1]; return lerp(a[1], b[1], clamp((t - a[0]) / (b[0] - a[0]))); }
const SCAM = [[0, 135, 215, 1.2], [1.5, 135, 205, 1.35], [2.4, 135, 256, 1], [3.6, 135, 256, 1], [4.6, 118, 190, 1.7], [6, 118, 195, 1.75], [6.9, 125, 235, 1.6], [9, 125, 230, 1.7], [9.8, 135, 190, 1.45], [12.5, 135, 180, 1.55], [13.4, 135, 165, 1.3], [16.5, 135, 160, 1.2], [17.4, 135, 268, 1.6], [20.5, 135, 274, 1.7], [21.2, 135, 165, 1.35], [22.9, 135, 180, 2], [23.08, 135, 198, 1.12], [24.5, 135, 198, 1.12], [25.3, 135, 240, 1.04], [27.6, 135, 240, 1.04], [28.6, 135, 215, 1.18], [30, 135, 215, 1.2]];
function scamAt(t) { let i = 0; while (i < SCAM.length - 2 && SCAM[i + 1][0] <= t) i++; const a = SCAM[i], b = SCAM[i + 1], k = smooth((t - a[0]) / (b[0] - a[0])); const z = lerp(a[3], b[3], k); return { x: lerp(a[1], b[1], k), y: Math.max(lerp(a[2], b[2], k), 240 / z - 17), z }; }   // never looks past the top of the painted world

// ---- beat grid: 128 BPM, 16 bars = 30 s, drop at 2.4 s. warp() turns real time into story time so every day jump lands on a beat ----
const BEAT = 60 / 128, DROP = 2.4, MARKS = [[0, 0], [2.4, 2.4], ...[[6, 8], [9, 14], [12.5, 22], [16.5, 30], [20.5, 39], [24.5, 47], [28, 55]].map(([s, b]) => [s, DROP + b * BEAT]), [30, 30]];
function warp(t) { let i = 0; while (i < MARKS.length - 2 && MARKS[i + 1][1] <= t) i++; const a = MARKS[i], b = MARKS[i + 1]; return lerp(a[0], b[0], (t - a[1]) / (b[1] - a[1])); }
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
// ---- hyphae: branching threads that grow down through the crumb; every pixel knows the day it appeared ----
// Threads keep their distance (a tip dies when it runs into another thread), so bread stays visible between them.
const HYPH = [];
(() => {
  const occ = new Map(), key = (x, y) => Math.round(x) * 1000 + Math.round(y), tips = []; let id = 0;
  COL.forEach(([cx, born], ci) => { const n = ci ? 3 : 5; for (let k = 0; k < n; k++) { const a = Math.PI * (k + .5) / n; tips.push({ id: ++id, dad: 0, x: cx + (n / 2 - k - .5) * 3, y: 1, a, a0: a, day: born + .15, len: 0, own: 0, max: 62 + hash(id, 3) * 24, w: ci ? 2 : 3, side: k & 1 ? 1 : -1, next: 9 + hash(id, 4) * 5 }); } });
  for (let d = 1.7; d < 30; d += .06) for (let q = 0, m = tips.length; q < m; q++) {
    const p = tips[q]; if (p.dead || p.day > d) continue;
    p.a += (hash(p.id * 13 + p.own, 5) - .5) * .5 + (p.a0 - p.a) * .16; const nx = p.x + Math.cos(p.a), ny = p.y + Math.sin(p.a) * .85;
    const R0 = p.own > 12 ? 5 : 3; if (p.own > 7) for (const da of [-.6, 0, .6]) { const o = occ.get(key(nx + Math.cos(p.a + da) * R0, ny + Math.sin(p.a + da) * R0)); if (o && o !== p.id) p.dead = 1; }
    if (p.dead || p.own > p.max || ny > 74 || ny < 1 || nx < -18 || nx > 288) { p.dead = 1; continue; }
    p.x = nx; p.y = ny; p.len++; p.own++; occ.set(key(nx, ny), p.id); HYPH.push({ x: nx, y: ny, day: d, len: p.len, id: p.id, w: Math.max(1, p.w - (p.own > p.max * .5 ? 1 : 0) - (p.own > p.max * .8 ? 1 : 0)) });
    if (p.w > 1 && p.own > p.next) { p.side *= -1; p.next = p.own + 11 + hash(p.id, p.own) * 9; const a = p.a + p.side * (.65 + hash(p.own, p.id) * .4); tips.push({ id: ++id, dad: p.id, x: nx, y: ny, a, a0: a, day: d, len: p.len, own: 0, max: p.w === 3 ? 20 + hash(id, 7) * 22 : 8 + hash(id, 7) * 10, w: p.w - 1, side: p.side, next: 6 + hash(id, 8) * 4 }); }
  }
  HYPH.sort((a, b) => a.w - b.w);   // thin tips first, trunks on top
})();
const hyphAt = (d, len) => HYPH.filter(h => h.id === 3 && h.day < d && h.len <= len).reduce((a, h) => !a || h.len > a.len ? h : a, null);   // a spot on the middle trunk, for the labels
function hyphae(g, t, d) {
  const on = []; for (const h of HYPH) if (h.day < d) { const L = LAY[Math.round(h.x) + OX], Y = Math.round(L[0]) + Math.round(h.y); if (Y < L[1] - 3) on.push([Math.round(h.x), Y, Math.min(h.w, 1 + Math.floor((d - h.day) / .7)), h]); }
  g.fillStyle = '#43324a'; for (const [x, y, w] of on) if (w > 1) g.fillRect(x - 1, y - 1, w + 2, w + 2); else g.fillRect(x, y, 2, 2);
  g.fillStyle = css(PAL.white[1]); for (const [x, y, w] of on) if (w > 1) g.fillRect(x, y, w, w);
  for (const [x, y, w, h] of on) { const pulse = ((h.len - t * 24) % 36 + 36) % 36 < 3; g.fillStyle = d - h.day < .25 || pulse ? '#ffffff' : css(PAL.white[w > 1 ? 3 : 2]); g.fillRect(x, y, Math.max(1, w - 1), Math.max(1, w - 1)); }   // food pulses run along the threads
}
// ---- spore towers: the mould city ----
const TOWER = [];
for (let i = 0; i < 46; i++) { const x = -14 + i * 6.6 + (hash(i, 1) - .5) * 6, near = COL.reduce((a, c) => Math.abs(c[0] - x) < Math.abs(a[0] - x) ? c : a), big = hash(i, 2);
  if (Math.abs(x - 135) < 17) continue;   // Nib's plaza stays clear
  TOWER.push({ x, h: 20 + big * big * 78, r: 3 + big * 6.5, born: Math.max(5.5, near[1] + 2 + hash(i, 4) * (big > .6 ? 2 : 9) + (near[2] === 'black' ? 11 : 0)), kind: near[2], lean: (hash(i, 6) - .5) * 14, z: hash(i, 8) }); }
TOWER.sort((a, b) => a.z - b.z);

function ball(g, x, y, r, ramp, seed, spk = 1) {   // shaded, speckled spore head
  const Rr = Math.ceil(r); x = Math.round(x); y = Math.round(y);
  for (let j = -Rr - 1; j <= Rr + 1; j++) for (let i = -Rr - 1; i <= Rr + 1; i++) { const q = Math.hypot(i, j) / r; if (q > 1.16) continue;
    const c = q > .98 ? ramp[0] : tone(ramp, .62 - (i * .32 + j * .5) / r - q * q * .22 + (spk ? (hash(Math.floor(i / 2) + seed * 7, Math.floor(j / 2)) - .5) * .2 : 0), x + i, y + j); g.fillStyle = c.s ||= css(c); g.fillRect(x + i, y + j, 1, 1); }
}
const towerK = (w, d) => clamp((d - w.born) / 5) * (1 - .93 * burnt(w.x, NOW));
const FAR = Object.fromEntries(Object.entries(PAL).map(([k, r]) => [k, r.map(c => c.map((v, i) => Math.round(lerp(v, [6, 26, 34][i], .48))))]));   // the back row sits in the dark
function stalk(g, t, w, base, d) {
  const k = towerK(w, d); if (k <= 0) return; const h = w.h * smooth(k), sway = Math.sin(t * TAU / 5 + w.x) * 1.5 * k, P = w.z < .55 ? FAR : PAL, ramp = P[w.kind], st = w.kind === 'black' ? P.white : P.green;
  const pt = u => [w.x + w.lean * u * u * k + sway * u, base - h * u];
  for (let u = 0; u <= 1; u += 1 / Math.max(6, h)) { const [x, y] = pt(u), th = w.r > 6 ? 3 : 2; px(g, x - 1, y, th + 2, 1, css(st[0])); px(g, x, y, th, 1, css(st[2])); px(g, x, y, 1, 1, css(st[3])); }
  const [hx, hy] = pt(1), ripe = clamp((d - w.born - 2) / 4), rr = Math.max(1.3, w.r * smooth(clamp(k * 1.4 - .4)));
  if (w.kind === 'green' && w.r > 3.8) {   // brush head: chains of beads fanning out
    const n = 5; for (let a = 0; a < n; a++) { const an = -Math.PI / 2 + (a - 2) * .42; for (let b = 0; b < 4; b++) { const q = rr * (.4 + b * .5); ball(g, hx + Math.cos(an) * q, hy + Math.sin(an) * q, Math.max(1.4, rr * .34), ripe > b / 4 ? ramp : P.white, a * 9 + b, 0); } }
  } else ball(g, hx, hy - rr, rr, ripe > .3 ? ramp : P.white, w.x);
}

// ---- the power-up (story time): charge for one bar, blast right, then left; the mould grows back by day 45 ----
const PW0 = 21, BR = 23, BL = 23.75, BE = 24.45;
const powerAt = t => t < 1.5 || t >= 28 ? .45 : t < 2.2 ? .45 * (1 - ramp(t, 1.5, 2.1)) : t < BR ? ramp(t, PW0, 22.8) * .9 : t < 24.9 ? 1 - ramp(t, 24.45, 24.9) : 0;
const beamDir = t => t >= BR && t < BL - .04 ? 1 : t >= BL && t < BE ? -1 : 0;
const hitTime = x => (x > 135 ? BR : BL) + .03 + Math.abs(x - 135) / 900;   // when the beam front reaches x
const burnt = (x, t) => t < BR || t > 27 ? 0 : ramp(t, hitTime(x), hitTime(x) + .12) * (1 - ramp(t, 24.7, 25.9));
let NOW = 0;
const muzzle = (t, d) => [135 + beamDir(t) * 13, groundAt(135, d) - 33];
function beam(g, x, y, t) {   // headlamp beam: hard pixel bands with running streaks, a shock ring and a star at the muzzle
  const s = beamDir(t); if (!s) return; const t0 = s > 0 ? BR : BL, u = t - t0, len = Math.min(190, u * 1400 + 20), f = Math.floor(t * 30), wob = Math.sin(f * 2.1) * 2, end = (s > 0 ? BL - .04 : BE) - t, sq = clamp(end / .12) * (1 + .55 * Math.exp(-u * 14));
  const wd = i => (5 + Math.min(17, i * .3) + wob + Math.round(Math.sin(i * .3 - f * 2) * 2) + (hash(Math.floor((i - f * 9) / 5), 3) < .25 ? 3 : 0)) * sq;
  for (const [q, c] of [[1.5, '#4a0f16'], [1.38, '#c22f16'], [1.2, '#f9741f'], [1, '#ffb93a'], [.78, '#fff0a8'], [.5, '#ffffff']]) for (let i = 0; i < len; i++) { const h = Math.round(wd(i) * q); px(g, x + s * i, y - h, 1, h * 2 + 1, c); }
  for (let i = 0; i < 16; i++) { const p = ((hash(i, 70) * 190 + f * (13 + i % 4 * 3)) % 190), v = (hash(i, 71) - .5) * 1.7; if (p < len) px(g, x + s * p - 5, y + v * wd(p), 11, i % 3 ? 1 : 2, Math.abs(v) < .5 ? '#ffd45a' : '#ffffff'); }   // speed streaks
  const R1 = 14 + u * 330; if (u < .22) for (let a = 0; a < 360; a += .25) { const c = Math.cos(a * TAU / 360), n = Math.sin(a * TAU / 360), w = Math.ceil(7 * (1 - u / .22)); if (y + n * R1 < groundAt(135, dayAt(t))) { if (hash(Math.floor(a / 9), 97) > (u - .06) * 6) px(g, x + c * R1, y + n * R1, w, w, u < .1 ? '#ffffff' : '#ffb93a'); } }   // shock ring
  const r = (8 + wob * .6) * sq, k = f & 1 ? 1 : .72; for (const [e, c] of [[3, '#f9741f'], [0, '#ffffff']]) { for (let i = -20; i <= 20; i++) { const h = Math.max(0, (1 - Math.abs(i) / (20 * k)) * 3 + e * .5); if (Math.abs(i) < 20 * k + e) { px(g, x + i, y - h, 1, h * 2 + 1, c); px(g, x - h, y + i, h * 2 + 1, 1, c); } } disc(g, x, y, r + e, c); }
}
function chunk(g, x, y, z, r) { x = Math.round(x); y = Math.round(y); if (z < 4) { px(g, x, y, z, z, css(r[3])); return; } ball(g, x + z / 2, y + z / 2, z / 2 + .6, r, 1, 0); }
const HOT = R('#8f2f1c #f9741f #ffb93a #fff0a8 #ffffff');
function debris(g, t, d, front) { if (t < BR || t > 25.6) return;   // whole spore heads and lumps are thrown clear, bounce once and roll to a stop; most fly behind the beam
  if (!front) for (const ps of [0, 1, 2]) for (let n = 0; n < TOWER.length; n += 3) { const w = TOWER[n], u = t - hitTime(w.x), s = w.x > 135 ? 1 : -1; for (let q = 0; q < 3; q++) {   // smoke: one outline round the whole puff, then body, then light
    const pu = u / 1.1 - q * .12; if (pu < 0 || pu > 1) continue; const R0 = Math.sin(pu * Math.PI) * (4 + hash(n, q + 96) * 5), sx = w.x + s * (u * 26 + q * 6), sy = groundAt(w.x, d) - 3 - hash(n, 95) * 22 - pu * 52 - q * 5; if (R0 < 1) continue;
    if (ps < 2) disc(g, sx, sy, R0 + 1 - ps, ps ? '#37334d' : '#120f18'); else disc(g, sx - R0 * .25, sy - R0 * .3, R0 * .5, '#625d7c'); } }
  for (const [n, w] of TOWER.entries()) { const u = t - hitTime(w.x); if (u < 0 || u > 1.3) continue; const s = w.x > 135 ? 1 : -1, r = PAL[w.kind], hot = u < .07, G1 = 360, fl = groundAt(w.x, d) + 1;
    for (let i = 0; i < 6; i++) { if ((i > 0 && i < 3 || (i === 0 && w.r > 5)) !== !!front) continue; const vx = s * (25 + hash(n, i) * 130), vy = (i ? 70 : 120) + hash(n, i + 40) * 120, y0 = fl - 7 - (i ? hash(n, i + 20) : 1) * w.h, gx = p => w.x + vx * p, gy = p => y0 - vy * p + G1 * p * p, land = (vy + Math.sqrt(vy * vy + 4 * G1 * (fl - y0))) / (2 * G1), z = Math.ceil((i ? 2 + hash(n, i + 60) * 5 : w.r * 1.7) * clamp((1.3 - u) / .4));
      if (z < 1) continue; const b = u - land, X0 = u < land ? gx(u) : gx(land) + vx * .3 * (1 - Math.exp(-b * 4)), Y0 = u < land ? gy(u) : fl - Math.sin(Math.min(1, b / .28) * Math.PI) * 9;
      if (u < land) for (let q = 1; q < 5; q++) if (u > q * .025) { const c = Math.max(1, Math.round(z * (1 - q / 5) * .8)); px(g, gx(u - q * .025) + 1, gy(u - q * .025) - z / 2, c, c, q < 2 ? '#fff0a8' : q < 3 ? '#ffb93a' : '#f9741f'); }   // burning trail
      chunk(g, X0, Y0 - z, z, hot ? HOT : r); } } }
function scorch(g, t, d) { if (t < BR || t > 27) return;   // charred crust with embers that cool down, until the mould grows back over it
  for (let x = -18; x < 288; x++) { const b = burnt(x, t); if (b < .1 || Math.abs(x - 135) < 13) continue; const y = groundAt(x, d), age = t - hitTime(x), h = Math.round(b * (4 + GRAIN[260 * W + x + OX] * 6)); px(g, x, y - 1, 1, h + 1, '#170d12'); px(g, x, y + h, 1, 1, '#3e1d10');
    const e = hash(Math.floor(x / 3), 91), heat = 1.25 - age - e * .7; if (heat > 0) px(g, x, y - 1 + Math.floor(e * 3), 1, heat > .7 ? 3 : heat > .3 ? 2 : 1, heat > .8 ? '#fff0a8' : heat > .45 ? '#ffb93a' : '#f9741f'); }
  for (let i = 0; i < 40; i++) { const x = hash(i, 93) * 290 - 15, b = burnt(x, t); if (b < .3) continue; const u = (t * 1.2 + hash(i, 94)) % 1; px(g, x + Math.sin(u * 7 + i) * 4, groundAt(x, d) - u * 60, u < .5 ? 2 : 1, u < .5 ? 2 : 1, u < .4 ? '#ffb93a' : '#c22f16'); } }   // rising embers

// ---- the set, painted per pixel ----
const tn = (r, v, x, y) => r[Math.floor(clamp(v, 0, .999) * (r.length - 1) + .5 + ((BAY[(y & 3) * 4 + (x & 3)] + .5) / 16 - .5) * .16)];   // like tone(), with a thinner dither band: clean clusters
const WALL = R('#040d11 #07171c #0a2026 #0e2c33 #143c43'), GLOW = R('#1a0a10 #33101a #5c1a1c #8f2f1c'), TRAY = R('#07232a #0f4048 #1c6a70 #3fa09c #8fe0cc');
let SIMG; const LAY = [];
function drawSet(g, t, d) {
  SIMG = SIMG || g.createImageData(W, H); const D = SIMG.data, stale = ramp(d, 8, 45) * .85, rot = ramp(d, 9, 22), green = ramp(d, 12, 40);
  const cols = COL.map((c, k) => [c[0], colonyR(c, d), PAL[c[2]], clamp((d - c[1] - 3) / 5), k * 40 * W]), glow = t < BR ? 0 : 1 - ramp(t, BE - .05, BE + .4), my = groundAt(135, d) - 33;
  for (let xi = 0; xi < W; xi++) {
    const x = xi - OX, L = LAY[xi] = layers(x, d);
    for (let yi = 0; yi < H; yi++) {
      const y = yi - OY, i = yi * W + xi, gr = GRAIN[i]; let c;
      if (y < L[0]) { const rib = (x + 400) % 45, gl = Math.abs(y - my) + gr * 14; c = gl < 74 * glow ? GLOW[gl < 34 * glow ? 3 : gl < 46 * glow ? 2 : gl < 60 * glow ? 1 : 0] : tn(WALL, .06 + clamp(y / 200) * .72 + (gr - .5) * .1 + (rib < 2 ? .16 : rib === 2 ? -.2 : 0), x + 40, y + 40); }   // closed lunchbox: ribbed teal wall, lighter near the horizon so the cast stands out; it glows behind the beam
      else if (y < L[1]) c = bread(x, y, i, y - L[0], L[1] - y, 1);
      else if (y < L[2]) { const v = .5 + Math.sin(x * .21 + y * .5) * .3 + (gr - .5) * .5 - (y > L[2] - 2 ? .4 : 0); c = mix(tn(PAL.lettuce, v, x + 40, y), tn(PAL.slime, v * .9, x + 40, y), rot); if ((x + Math.floor(y * 1.5) + 400) % 23 === 0) c = mix(PAL.lettuce[4], PAL.slime[3], rot); }
      else if (y < L[3]) {   // tomato: skin, flesh, seed pockets of jelly
        const e = Math.min(y - L[2], L[3] - y), u = ((x + 460) % 58) - 29, vv = (y - (L[2] + L[3]) / 2) / Math.max(4, (L[3] - L[2]) / 2), pk = Math.hypot(u / 20, vv / .62);
        let v = .62 + (gr - .5) * .5 - (e < 2 ? .5 : 0); c = pk < 1 && e > 2 ? tn(PAL.tomato, .92 - pk * .3, x + 40, y) : tn(PAL.tomato, v, x + 40, y); if (pk < .75 && hash(Math.floor((x + 40) / 4), Math.floor(y / 5)) < .3 && ((x + 40) % 4) < 2 && y % 5 < 3) c = PAL.cheese[4]; c = mix(c, tn(PAL.slime, .35 + gr * .6, x + 40, y), rot * .8);
      } else if (y < L[4]) { const e = y - L[3], hole = Math.hypot(((x + 430) % 47) - 20, (e - 8) * 1.4) < 5; c = tn(hole ? PAL.crust : PAL.cheese, hole ? .7 : .85 - e * .035 + (gr - .5) * .3 - (L[4] - y < 2 ? .4 : 0), x + 40, y); c = mix(c, tn(gr > .55 ? PAL.blue : PAL.stale, .3 + gr * .6, x + 40, y), ramp(d, 14, 40) * (gr > .5 ? .9 : .35)); }
      else if (y < L[5]) { const f = Math.sin((y - L[4]) * .75 + Math.sin(x * .06) * 2.5) * .28; c = tn(PAL.ham, .6 + f + (gr - .5) * .4 - (L[5] - y < 2 ? .4 : 0), x + 40, y); if (f > .2 && gr > .55) c = PAL.ham[4]; c = mix(c, tn(gr > .52 ? PAL.green : PAL.slime, .3 + gr * .6, x + 40, y), green * .75); }
      else if (y < L[6]) c = bread(x, y, i, y - L[5], L[6] - y, 0);
      else { const e = y - L[6], u = (x + 400) % 30; c = TRAY[e < 3 ? 0 : e < 5 ? 4 : e < 8 ? 3 : e < 11 ? 2 : u < 2 ? 0 : u < 4 ? 2 : 1]; }   // the lunchbox tray
      if (y >= L[0]) for (let k = 1; k < 6; k++) if (Math.abs(y - L[k]) < 1) c = mix(c, [40, 18, 14], .75);
      const q = i * 4; D[q] = c[0]; D[q + 1] = c[1]; D[q + 2] = c[2]; D[q + 3] = 255;
    }
  }
  g.putImageData(SIMG, 0, 0);
  function mix(a, b, k) { return k <= 0 ? a : k >= 1 ? b : [lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)]; }
  function bread(x, y, i, up, dn, isTop) {
    const crust = isTop ? up : dn, gr = GRAIN[i]; let c;
    if (crust < 9 + gr * 5) c = mix(tn(PAL.crust, .8 - crust * .035 + (gr - .5) * .5 + (crust < 2 ? .2 : 0), x + 40, y), PAL.stale[1], stale * .4);
    else { const p = PORE[i], v = p < 0 ? .22 + (p + 1) * .35 : p * .85 + (gr - .5) * .35 + .12; c = mix(tn(PAL.bread, v, x + 40, y), tn(PAL.stale, v * .9, x + 40, y), stale); }
    if (isTop) {   // colonies: coloured heart, then hard steps out to a pale growing rim; neighbours meet at a pale seam
      let a = -99, b2 = -99, m; for (const o of cols) if (o[1] > 0) { const q = o[1] - Math.hypot(x - o[0], up * 1.7) + (GRAIN[i + o[4]] - .5) * 26; if (q > a) { b2 = a; a = q; m = o; } else if (q > b2) b2 = q; }
      const e = Math.min(a, 2 + a - b2), p = PORE[i], sh = (p < 0 ? -.3 + (p + 1) * .25 : .06) - (crust > 6 && crust < 9 ? .12 : 0);
      if (a > 0) c = e < 2.5 ? PAL.white[4] : e < 5 ? PAL.white[2] : e < 7.5 && m[3] > .3 ? m[2][4] : a > 7.5 + (1 - m[3]) * m[1] ? tn(m[2], .52 + (gr - .5) * .5 + sh + (up < 2 ? .25 : 0), x + 40, y) : tn(PAL.white, .62 + (gr - .5) * .4 + sh, x + 40, y); else if (a > -1.5) c = PAL.crust[1];
    } else { const q = gr * 60 + dn * .2; if (q < green * 34) c = q > green * 34 - 2 ? PAL.green[4] : tn(PAL.green, .25 + gr * .8 + (PORE[i] < 0 ? -.2 : 0), x + 40, y); }
    return c;
  }
}
function groundAt(x, d) { return Math.round(layers(x, d)[0]); }
function drawWorld(g, t) {   // g: 310x520 context, world origin at (20,20)
  const d = dayAt(t); NOW = t; g.setTransform(1, 0, 0, 1, 0, 0); drawSet(g, t, d); g.setTransform(1, 0, 0, 1, OX, OY);
  const dry = ramp(d, 40, 48); if (dry > 0) for (const [cx, n] of [[22, 34], [83, 46], [172, 58], [236, 40]]) { let x = cx, y = Math.round(LAY[cx + OX][5]) + 2; for (let i = 0; i < n * dry; i++) { const w = i < n * .35 ? 3 : i < n * .7 ? 2 : 1; px(g, x, y + i, w, 1, '#2a1710'); px(g, x + w, y + i, 1, 1, css(PAL.stale[5])); if (hash(i, cx) < .55) x += hash(Math.floor(i / 6), cx + 1) < .5 ? -1 : 1; } }   // the bottom slice cracks
  hyphae(g, t, d); scorch(g, t, d);
  const back = TOWER.filter(w => w.z < .55), front = TOWER.filter(w => w.z >= .55);
  for (const w of back) stalk(g, t, w, groundAt(w.x, d), d);
  fuzz(g, t, d, 0);
  const dim = ramp(t, 16.5, 17.1) * (1 - ramp(t, 20.4, 20.9)), city = () => { if (dim > 0) { g.fillStyle = `rgba(4,16,21,${(dim * .72).toFixed(2)})`; for (let x = -OX; x < W - OX; x++) g.fillRect(x, -OY, 1, OY + Math.round(LAY[x + OX][0])); } };   // during the dive the city above turns to silhouettes
  slime(g, t, d); scene(g, t, d);
  for (const w of front) stalk(g, t, w, groundAt(w.x, d) + 3, d);
  fuzz(g, t, d, 1); city(); debris(g, t, d, 0); beam(g, ...muzzle(t, d), t); debris(g, t, d, 1); spores(g, t, d);
}
function fuzz(g, t, d, front) {   // soft lawn along the crust: a dark back row, bright tapered blades in front
  const n = front ? 150 : 210; for (let i = 0; i < n; i++) { const x = -18 + i * 306 / n + hash(i, front + 11) * 1.5, c = COL.reduce((a, c) => colonyR(c, d) - Math.abs(c[0] - x) > colonyR(a, d) - Math.abs(a[0] - x) ? c : a), edge = colonyR(c, d) - Math.abs(c[0] - x); if (edge < 0) continue;
    const h = clamp(edge / 16) * ramp(d, 2.5, 6) * (front ? 3 + hash(i, 31) * 8 : 6 + hash(i, 31) * 13) * (front && Math.abs(x - 135) < 18 ? .5 : 1) * (1 - .9 * burnt(x, t)), y = groundAt(x, d) + (front ? 3 : 1), sw = (hash(i, 8) - .5) * 5 + Math.sin(t * TAU / 3 + x * .1) * h * .13;
    if (h < 1.5) continue; const col = (front ? PAL : FAR)[d - c[1] > 7 && hash(Math.floor(i / 3), 5) < .6 ? c[2] : 'white'];
    line(g, x + 1, y, x + 1 + sw * .5, y - h * .55, css(col[1])); line(g, x, y, x + sw, y - h, css(col[front ? 3 : 2])); px(g, x + sw, y - h, 1, 2, css(col[4])); }
}
const JUICE = R('#16210c #34471a #5c7a22 #8fae34 #cbe05e #f8ffc4');
const rod = (i, t, d) => { const x = i ? ((hash(i, 40) * 300 + t * (4 + hash(i, 41) * 7) * (i & 1 ? 1 : -1)) % 300 + 300) % 300 - 15 : 70 + Math.sin(t * 1.2) * 5, L = layers(x, d); return [x, i ? L[2] + 7 + (i * .618 % 1) * (L[5] - L[2] - 12) + Math.sin(t * 3 + i) * 2 : (L[3] + L[4]) / 2 + 1]; };
function slime(g, t, d) {   // rotten juice: a film under the lettuce that drips down the cut face, with bacteria rods swimming in it
  const k = ramp(d, 11, 20) * (1 - ramp(d, 30, 44)); if (k <= 0) return;
  const film = body => { for (let x = -OX; x < W - OX; x++) { const h = Math.round(k * (4 + Math.sin(x * .31) * 1.5 + Math.sin(x * .13 + t * 1.5))), y = Math.round(LAY[x + OX][2]) - 1; if (h < 1) continue; if (!body) px(g, x, y, 1, h + 1, css(JUICE[0])); else { px(g, x, y, 1, h, css(JUICE[2])); px(g, x, y, 1, 1, css(JUICE[4])); } } };
  film(0);
  for (let i = 0; i < 11; i++) { const x = Math.round(-8 + i * 27 + hash(i, 4) * 9), y0 = Math.round(layers(x, d)[2]) - 1, len = Math.round(k * (24 + hash(i, 6) * 50) + Math.sin(t * 1.9 + i * 2) * 4 * k), sz = clamp(k * 2.5), w = Math.round((2 + Math.round(hash(i, 7) * 2)) * sz), R0 = Math.round(w + 3 * sz); if (R0 < 1) continue;
    const hw = y => Math.max(1, Math.round((w + 7 * sz) * Math.pow(1 - clamp(y / 18), 2) + w * .6 + (y > len - 9 ? (y - len + 9) * .22 : 0)));
    const u = (t * .8 + hash(i, 9)) % 1, fy = y0 + len + 3 + u * u * 70; if (k > .5 && fy < layers(x, d)[6]) { px(g, x - 2, fy - 2, 5, 6, css(JUICE[0])); px(g, x - 1, fy - 3, 3, 8, css(JUICE[0])); px(g, x - 1, fy - 2, 3, 6, css(JUICE[3])); px(g, x - 1, fy, 1, 2, css(JUICE[5])); }   // a drop lets go
    disc(g, x, y0 + len, R0 + 1, css(JUICE[0])); for (let y = 0; y < len; y++) { const q = hw(y); px(g, x - q - 1, y0 + y, q * 2 + 3, 1, css(JUICE[0])); }
    for (let j = -R0; j <= R0; j++) for (let a = -R0; a <= R0; a++) if (Math.hypot(a, j) <= R0) { const v = .55 - (a * .3 + j * .4) / R0; px(g, x + a, y0 + len + j, 1, 1, css(tn(JUICE, v, x + a + 40, y0 + len + j))); }
    for (let y = 0; y < len; y++) { const q = hw(y); px(g, x - q, y0 + y, q * 2 + 1, 1, css(JUICE[2])); px(g, x + q - (q > 2 ? 1 : 0), y0 + y, q > 2 ? 2 : 1, 1, css(JUICE[1])); px(g, x - q, y0 + y, Math.max(1, Math.floor(q * .7)), 1, css(JUICE[3])); if (y > 3 && (y - Math.floor(t * 14) + i * 9 + 900) % 26 < 7) px(g, x - q, y0 + y, 1, 1, css(JUICE[5])); }   // a glint slides down
    px(g, x - w, y0 + len - w, 2, 2, css(JUICE[5])); }
  film(1);
  for (let i = 25; i >= 0; i--) { const [x, y] = rod(i, t, d), n = Math.round((i ? 8 + i % 3 : 13) * k), hh = i ? 3 : 5; if (n < 5) continue; const c = i % 3 ? ['#0a2f3a', '#1b8f86', '#45d8b8', '#d2fff0'] : ['#23104a', '#6a3cc4', '#a57bf2', '#eadcff'], face = i & 1 || !i ? 1 : -1, bend = a => Math.round(Math.sin(a * .34 - t * 9 + i) * .95);
    for (const ps of [0, 1]) { for (let a = 0; a < n; a++) { const e = a === 0 || a === n - 1 ? 1 : 0, X1 = x + face * (a - n / 2), Y1 = Math.round(y) + bend(a) + e, h = hh - e * 2; if (!ps) px(g, X1 - 1, Y1 - 1, 3, h + 2, c[0]); else { px(g, X1, Y1, 1, h, c[2]); px(g, X1, Y1 + h - 1, 1, 1, c[1]); if (!e && a % 5 !== 3) px(g, X1, Y1, 1, 1, c[3]); } } }   // capsule that wriggles
    for (let a = 0; a < (i ? 6 : 9); a++) px(g, x - face * (n / 2 + 1 + a), Math.round(y) + 1 + Math.round(Math.sin(a * .55 + t * 16 + i) * 1.2), 1, 1, a < 4 ? c[2] : c[1]); }   // whip tail
}
function spores(g, t, d) {   // drifting spores, more each week; periods divide 30 s so the loop joins
  const n = Math.round(ramp(d, 9, 45) * 54); for (let i = 0; i < n; i++) { const per = [7.5, 10, 15][i % 3], u = (t / per + hash(i, 60)) % 1, x = hash(i, 61) * 290 - 10 + Math.sin((t / per * 2 + hash(i, 62)) * TAU) * 9, y = 200 - u * 230, c = i % 4 ? PAL.green[3] : PAL.blue[3]; if (y > groundAt(x, d)) continue; px(g, x, y, i % 5 ? 1 : 2, i % 5 ? 1 : 2, css(c)); }
}
const HERO = t => { const k = clamp((t - 3.1) / 1.6); return [96 + Math.sin(k * 9) * 10 * (1 - k), lerp(30, groundAt(96, 1) - 3, k)]; };   // the first spore floats down
function scene(g, t, d) {   // what Nib does
  const gy = x => groundAt(x, d) + 1;
  if (t >= 3.1 && t < 7.2) { const [x, y] = HERO(t); ball(g, x, y, 4.2 + ramp(t, 5.4, 6.6) * .8, PAL.green, 3); }
  if (t < S.rewind || t >= S.d60) { nibHome(g, t, d, gy); aura(g, 135, gy(135), t, powerAt(t)); nib(g, 135, gy(135), t, { wave: 1, fuzz: 1, power: powerAt(t) * 1.4, look: [0, 0] }); }
  else if (t < S.d1) { aura(g, 135, gy(135), t, powerAt(t)); nib(g, 135, gy(135), t, { mood: 'wow', fuzz: 1 - ramp(t, 1.5, 2.2), power: powerAt(t) * 1.4, lamp: 0 }); }
  else if (t < S.d3) { const x = lerp(230, 135, ramp(t, 2.4, 4.2)); nib(g, x, gy(x), t, { dir: -1, walk: t < 4.2, look: [-1, t < 4.6 ? -.6 : .6], mood: t > 4.7 ? 'wow' : 'ok' }); }
  else if (t < S.d5) nib(g, 135 + ramp(t, 6.2, 6.8) * 14, gy(140) - Math.round(Math.abs(Math.sin(clamp((t - 6.2) / .6) * Math.PI)) * 12), t, { dir: -1, look: [-1, 1], mood: 'wow' });
  else if (t < S.d10) { const x = 149 - ramp(t, 9.2, 11.6) * 14; nib(g, x, gy(x) + 2, t, { dir: -1, walk: t > 9.2 && t < 11.6, look: [-1, 0], mood: t > 11.4 ? 'wow' : 'yuck' }); }
  else if (t < S.d20) nib(g, 135, gy(135), t, { dir: t < 14.6 ? -1 : 1, look: [t < 14.6 ? -1 : 1, -1], mood: 'wow' });
  else if (t < S.d30) { const x = 205 - (t - S.d20) * 26, L = layers(x, d), y = L[3] - 4 + Math.round(Math.sin(t * 2.6) * 2); for (let i = -20; i <= 20; i++) { const q = Math.round(i * i / 90 + Math.sin(i * .9)); px(g, x + i, y - q, 1, 5, css(PAL.lettuce[0])); px(g, x + i, y - q, 1, 3, css(PAL.lettuce[i % 5 ? 3 : 4])); } for (let i = 0; i < 12; i++) { const u = (t * 2.2 + hash(i, 33)) % 1, z = u < .5 ? 3 : 2, X1 = x + 16 + u * (16 + hash(i, 34) * 22), Y1 = y + 3 - Math.sin(u * Math.PI) * (6 + hash(i, 35) * 14); px(g, X1 - 1, Y1 - 1, z + 2, z + 2, css(JUICE[0])); px(g, X1, Y1, z, z, css(JUICE[4])); } nib(g, x, y, t, { dir: -1, look: [-1, 0], mood: 'yuck', fuzz: .15 }); }   // surfing the juice on a lettuce scrap
  else if (t < 24.9) { const k = powerAt(t), r = t >= BL - .04 ? -1 : 1, lift = Math.round(ramp(t, 21.4, 22.8) * 7 * k); const rec = beamDir(t) * (2 + 9 * Math.exp(-(t - (r > 0 ? BR : BL)) * 9)); aura(g, 135, gy(135), t, k); nib(g, 135 - rec + (t > 22.2 && t < BE ? (Math.floor(t * 30) & 1) : 0), gy(135) - lift, t, { dir: r, look: [r, t < PW0 ? -1 : 0], mood: 'wow', fuzz: ramp(t, 20.6, 21) * .5 + ramp(t, 24.5, 24.9) * .2, power: k }); }
  else { nibHome(g, t, d, gy, ramp(t, 25.4, 27)); nib(g, 135, gy(135), t, { dir: 1, look: [1, 0], mood: 'yuck', fuzz: .7 + ramp(t, 25, 28) * .3 }); }
}
function nibHome(g, t, d, gy, k = 1) {   // toothpick flag and a string of glowing spore lanterns
  const y = gy(118), h = Math.round(62 * k); if (h < 3) return; for (let j = 0; j < h; j++) { px(g, 115, y - j, 4, 1, '#2a130c'); px(g, 116, y - j, 2, 1, j % 9 ? '#d9a55e' : '#b98343'); }
  for (let i = 0; i < 24 * k; i++) { const wv = Math.round(Math.sin(t * TAU / 1.5 - i * .3) * 2 * i / 24); px(g, 119 + i, y - h + wv, 1, 15, '#2a130c'); px(g, 119 + i, y - h + 1 + wv, 1, 13, i % 8 < 4 ? '#f58a26' : '#ffd98a'); }
}
