// "Inside the Washing Machine": Nib is trapped in a jeans pocket. Front cutaway; the drum swings on the beat, the spin cycle is the drop.
const BT = 60 / 128, DROP = 2.4, bar = n => DROP + n * 4 * BT;           // 16 bars = 30 s, bar 0 at 2.4 s
const W = { fill: bar(0), wash: bar(2), tissue: bar(4), drain: bar(7), rinse: bar(8), empty: bar(9.5), spin: bar(10), full: bar(11), boom: bar(12), win: bar(13), jeans: 29.62, land: 29.95 };
const CX = 156, CY = 226, RD = 118, RT = 131;                            // drum centre, drum and tub radius
Object.assign(PAL, { steel: R('#141a22 #2b3540 #52606e #8796a3 #bccad3 #f0f7fa'), cab: R('#8b95a3 #aeb8c4 #cfd7df #e9eef2 #ffffff'), dark: R('#07090f #0e121b #171d2a #232c3d'), denim: R('#101b3d #1b2f63 #2c4b8f #4670b8 #78a0da #b4d0f2'),
  sock: R('#5c0f24 #99203a #dc3f52 #ff7f7c #ffc0b0'), tile: R('#12333a #1b4b52 #2a6a6e #3f8d8c'), lining: R('#5b5348 #8d8371 #c0b69e #e6ddc6'), copper: R('#4a1f10 #8e4a20 #d18a3c #ffcf7a') });
const sprite = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d')); return c; };
function spin(g, s, x, y, a, ox = s.width / 2, oy = s.height / 2) { g.save(); g.imageSmoothingEnabled = false; g.translate(Math.round(x), Math.round(y)); g.rotate(a); g.drawImage(s, -ox, -oy); g.restore(); }   // turned with hard pixels

// ---- motion ----
const swingK = t => ramp(t, W.fill + 1, W.wash) * (1 - ramp(t, W.spin - .5, W.spin));
const swing = (t, lag = 0) => 1.05 * swingK(t) * Math.sin((t - DROP - lag) / (8 * BT) * TAU);     // one swing each way per bar
function turns(t) {   // whole turns: speeds up for a bar, flat out for a bar, brakes for a bar; 14 in all, so the drum ends where it began
  const u = clamp((t - W.spin) / (4 * BT), 0, 3), p = u < 1 ? u * u / 2 : u < 2 ? u - .5 : 1.5 + (u - 2) - (u - 2) ** 2 / 2; return 14 * p / 2;
}
const drumA = t => swing(t) + turns(t) * TAU, speed = t => t < W.spin || t > W.win ? 0 : Math.min(1, (t - W.spin) / (4 * BT), (W.win - t) / (4 * BT));
function jeansAt(t) {   // centre and angle of the jeans
  if (t >= W.jeans) { const u = (t - W.jeans) / (W.land - W.jeans); return u < 1 ? { x: CX, y: lerp(CY - 330, CY + 56, u * u), a: (1 - u) * .5 } : { x: CX, y: CY + 56, a: 0 }; }
  if (t >= W.boom) { const u = t - W.boom; return { x: CX + u * 60, y: CY - u * 620, a: turns(W.boom) * TAU + u * 9, gone: u > 1 }; }
  const k = ramp(t, W.spin, W.full), a = swing(t, .16) * 1.05 + turns(t) * TAU, r = lerp(56, 62, k), lift = Math.abs(swing(t, .16)) * 6;
  return { x: CX - Math.sin(a) * r, y: CY + Math.cos(a) * r - lift + (swingK(t) > 0 ? Math.sin(t * TAU / BT / 4) * 2 * swingK(t) : 0), a };
}
const water = t => {   // surface height, 999 = none
  const full = CY + 14, none = CY + RT + 4; if (t < W.fill + .4) return 999; if (t < W.drain) return lerp(none, full, ramp(t, W.fill + .4, W.wash)); if (t < W.rinse) return lerp(full, none, ramp(t, W.drain, W.rinse - .4));
  if (t < W.empty) return lerp(none, full + 14, ramp(t, W.rinse, W.rinse + 1.3)); if (t < W.spin + .6) return lerp(full + 14, none, ramp(t, W.empty, W.spin + .5)); return 999; };
const powerK = t => t < W.spin + .8 ? 0 : t < W.full ? .5 * ramp(t, W.spin + .8, W.full) : t < W.boom ? lerp(.5, 1, ramp(t, W.full, W.boom - .1)) : 1 - ramp(t, W.win + .1, W.win + 1);
const shake = t => { const f = Math.floor(t * 30), s = speed(t); return [(hash(f, 1) - .5) * 9 * s + swing(t) * 3, (hash(f, 2) - .5) * 9 * s + thump(t) * 2]; };

// ---- things that are painted once ----
let ART;
function buildArt() {
  const A = {}; A.back = sprite(312, 560, g => {
    g.translate(0, 40);
    for (let y = -40; y < 520; y++) for (let x = 0; x < 312; x++) { let c;
      if (y > 432) { const v = (y - 432) / 88, u = (x - 156) / (1 + v * .9) + 400; c = tone(PAL.tile, .85 - v * .3 - (Math.floor(u / 30) + Math.floor(Math.sqrt(v) * 5) & 1) * .4, x, y); }
      else c = tone(PAL.tile, x % 40 < 2 || (y + 40) % 40 < 2 ? .1 : .42 + (x % 40 < 5 ? .2 : 0) + ((y + 40) % 40 < 4 ? .15 : 0), x, y);
      px(g, x, y, 1, 1, css(c)); }
    px(g, 8, 24, 296, 412, '#10141d'); px(g, 10, 26, 292, 408, css(PAL.cab[2])); px(g, 10, 26, 292, 3, '#fff'); px(g, 10, 26, 3, 408, '#fff'); px(g, 297, 28, 5, 406, css(PAL.cab[0]));   // cabinet, front cut away
    px(g, 20, 76, 272, 346, '#10141d'); for (let y = 78; y < 420; y++) for (let x = 22; x < 290; x++) px(g, x, y, 1, 1, css(tone(PAL.dark, .75 - Math.hypot(x - CX, y - CY) / 420 - (y % 24 < 2 ? .2 : 0), x, y)));
    px(g, 22, 34, 268, 34, css(PAL.cab[1])); px(g, 22, 34, 268, 1, css(PAL.cab[0])); disc(g, 268, 51, 13, '#10141d'); disc(g, 268, 51, 12, css(PAL.cab[3])); disc(g, 268, 51, 9, css(PAL.cab[1])); px(g, 267, 41, 3, 8, '#e4483c');   // panel and dial
    for (const [i, c] of [[0, '#3f8ddd'], [1, '#5cc27a'], [2, '#e4483c']]) { px(g, 32 + i * 18, 44, 13, 13, '#10141d'); px(g, 33 + i * 18, 45, 11, 11, c); px(g, 33 + i * 18, 45, 11, 2, '#ffffff'); }
    for (const x of [30, 262]) { px(g, x, 432, 22, 8, '#10141d'); px(g, x + 1, 432, 20, 6, css(PAL.steel[2])); }
    px(g, 120, 384, 72, 30, '#07090f'); for (let j = 0; j < 28; j++) px(g, 121, 385 + j, 70, 1, css(tone(PAL.steel, .85 - Math.abs(j - 9) / 22, 0, j))); for (let i = 0; i < 9; i++) px(g, 128 + i * 7, 388, 2, 22, css(PAL.copper[1 + i % 2]));   // motor
    px(g, 206, 386, 62, 28, '#07090f'); px(g, 207, 387, 60, 26, '#2c5f9e'); px(g, 207, 387, 60, 3, '#7dbbe0'); disc(g, 226, 400, 9, '#0e2440'); });
  A.jeans = sprite(150, 116, g => { const cx = 75, cy = 58;
    for (let y = 0; y < 116; y++) for (let x = 0; x < 150; x++) { const i = x - cx, j = y - cy, an = Math.atan2(j, i), rr = 1 + .07 * Math.sin(an * 3 + 1) + .05 * Math.sin(an * 7), q = Math.hypot(i / 70, j / 52) / rr; if (q > 1) continue;
      const fold = Math.sin(i * .11 + Math.sin(j * .09) * 2.2 + j * .05), c = q > .965 ? PAL.denim[0] : tone(PAL.denim, .56 - j / 200 - i / 380 + fold * .15 - (fold < -.93 ? .3 : 0) - (q > .85 ? .15 : 0), x, y); px(g, x, y, 1, 1, css(c)); }
    for (let i = -58; i < 60; i += 5) px(g, cx + i, 23 - Math.round(Math.cos(i / 40) * 9), 3, 1, css(PAL.copper[3]));   // waistband stitching
    for (let j = -32; j <= 38; j++) { const hw = Math.round(j < 20 ? 33 : 33 - (j - 20) ** 1.25 * .62); for (let i = -hw; i <= hw; i++) { const e = Math.min(hw - Math.abs(i), 38 - j, j + 32); let c = e < 1 ? PAL.denim[0] : e < 4 ? tone(PAL.denim, .85 - j / 150, i + 99, j + 99) : e < 5 ? PAL.denim[0] : e < 7 ? PAL.lining[1] : tone(PAL.dark, .95 - j / 90 - Math.abs(i) / 90, i + 99, j + 99); if (e === 2 && (i + j & 7) < 4) c = PAL.copper[3]; px(g, cx + i, cy + j, 1, 1, css(c)); } }
    for (const s of [-31, 31]) { disc(g, cx + s, cy - 30, 4, css(PAL.copper[0])); disc(g, cx + s, cy - 30, 3, css(PAL.copper[2])); px(g, cx + s - 1, cy - 32, 2, 2, css(PAL.copper[3])); } });
  A.sock = sprite(40, 54, g => { const b = (x, y, w, h, o) => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) px(g, x + i, y + j, 1, 1, o ? css(PAL.sock[0]) : css(Math.floor((y + j) / 6) & 1 ? tone(PAL.sock, .72 - i / 60, x + i, y + j) : PAL.lining[3])); }; b(9, 1, 18, 38, 1); b(10, 28, 27, 20, 1); b(10, 2, 16, 36); b(11, 29, 25, 18); px(g, 9, 9, 18, 1, css(PAL.sock[0])); px(g, 30, 33, 6, 13, css(PAL.sock[1])); });
  A.tissue = sprite(34, 28, g => { for (let j = 0; j < 28; j++) for (let i = 0; i < 34; i++) { const q = Math.hypot((i - 17) / 16, (j - 14) / 13) + Math.sin(Math.atan2(j - 14, i - 17) * 7) * .09; if (q < 1) px(g, i, j, 1, 1, q > .9 ? '#8b9aa8' : (i + j * 2) % 13 < 2 ? '#c3d0da' : '#ffffff'); } });
  A.coin = sprite(20, 20, g => { disc(g, 10, 10, 9, css(PAL.copper[0])); disc(g, 10, 10, 8, css(PAL.copper[2])); disc(g, 10, 10, 5, css(PAL.copper[1])); disc(g, 9, 9, 4, css(PAL.copper[2])); px(g, 5, 5, 4, 2, css(PAL.copper[3])); });
  ART = A;
}
const nibC = sprite(120, 90, () => { });
function nibTurned(g, x, y, a, t, o) { const n = nibC.getContext('2d'); n.clearRect(0, 0, 120, 90); nib(n, 60, 70, t, { lamp: 0, ...o }); spin(g, nibC, x, y, a, 60, 56); }   // turns around his middle

// ---- the drum, painted per pixel each frame ----
const DW = RD * 2 + 1; let DIMG;
function drum(g, t) {
  const c = DIMG || (DIMG = sprite(DW, DW, () => { })), k = c.getContext('2d'), im = k.createImageData(DW, DW), D = im.data, a = drumA(t), fast = speed(t) > .55;
  for (let j = 0; j < DW; j++) for (let i = 0; i < DW; i++) {
    const x = i - RD, y = j - RD, r = Math.hypot(x, y); if (r > RD) continue; const lit = (-x - y) / (RD * 1.41) * .22; let c, th = Math.atan2(y, x) - a;
    if (r > RD - 5) c = tone(PAL.steel, .75 + lit - (r > RD - 1.5 ? .6 : 0), i, j);
    else if (fast) { const ring = Math.floor(r / 5), s = hash(ring, Math.floor((((th * 1.0) % TAU + TAU) % TAU) / TAU * 6)); c = tone(PAL.steel, .2 + s * .32 + lit + r / RD * .12, i, j); }   // smeared into streaks at full speed
    else {
      c = tone(PAL.steel, .34 + lit + r / RD * .12, i, j); const ring = Math.round((r - 14) / 18), rr = 14 + ring * 18, n = Math.max(6, Math.round(rr * TAU / 20)), h = ((th / TAU * n) % 1 + 1.5 + (ring & 1) * .5) % 1 - .5, dx = h * rr * TAU / n, dy = r - rr;
      if (r > 8 && r < RD - 12 && dx * dx + dy * dy < 9) c = PAL.steel[0]; else if (r > 8 && r < RD - 12 && dx * dx + dy * dy < 16 && dy > 0) c = PAL.steel[3];
      const p = ((th / TAU * 3) % 1 + 1.5) % 1 - .5, w = Math.abs(p) * r * TAU / 3, rise = RD - 5 - r; if (rise < 26 && w < 13 - rise * .33) c = w > 11.6 - rise * .33 || rise > 25 ? PAL.steel[0] : tone(PAL.steel, .78 + lit - w * .02, i, j);   // three paddles
    }
    const q = (j * DW + i) * 4; D[q] = c[0]; D[q + 1] = c[1]; D[q + 2] = c[2]; D[q + 3] = 255;
  }
  k.putImageData(im, 0, 0); g.drawImage(c, CX - RD, CY - RD);
}
const chord = (y, r = RD - 4) => { const d = r * r - (y - CY) * (y - CY); return d > 0 ? Math.floor(Math.sqrt(d)) : 0; };
function wave(x, t) { return water(t) + Math.sin(x * .05 + t * TAU / BT / 4) * 3 * (.4 + swingK(t)) + Math.sin(x * .13 - t * TAU / BT / 2) * 1.5 - (x - CX) * swing(t) * .16; }
function waterBack(g, t, front) {
  const lv = water(t); if (lv > CY + RT) return; const clear = t > W.rinse;
  for (let x = CX - RD + 5; x < CX + RD - 4; x++) { const top = Math.round(wave(x, t)), bot = CY + chord2(x); if (top >= bot) continue; const y0 = Math.max(top, CY - chord2(x));
    if (!front) { px(g, x, y0, 1, bot - y0, clear ? '#2a7fa8' : '#2f6f93'); px(g, x, y0 + 26, 1, Math.max(0, bot - y0 - 26), clear ? '#1f6389' : '#245674'); px(g, x, y0 + 60, 1, Math.max(0, bot - y0 - 60), clear ? '#184b6d' : '#1b415c'); }
    else { g.fillStyle = clear ? 'rgba(70,180,220,.14)' : 'rgba(70,150,190,.18)'; g.fillRect(x, y0, 1, bot - y0); px(g, x, y0, 1, 2, '#d8f7ff'); px(g, x, y0 + 2, 1, 2, '#7dcfe8'); } }
}
const chord2 = x => { const d = (RD - 4) ** 2 - (x - CX) ** 2; return d > 0 ? Math.floor(Math.sqrt(d)) : 0; };
function bubble(g, x, y, r) { if (Math.hypot(x - CX, y - CY) > RD - 5 - r) return; disc(g, x, y, r, '#7fa9c4'); disc(g, x, y, r - 1, '#e6f5fb'); disc(g, x + 1, y + 1, r - 2.5, '#c2dfec'); if (r > 2) px(g, x - r * .5, y - r * .5, 2, 2, '#fff'); }
function suds(g, t) {
  const soap = ramp(t, W.wash - .8, W.wash + 2) * (1 - ramp(t, W.drain + .6, W.rinse + .4)), few = t > W.rinse && t < W.empty ? .25 : 0, n = Math.round(72 * Math.max(soap, few)), lv = water(t); if (lv > CY + RD) return;
  for (let i = 0; i < n; i++) { const x = CX + (hash(i, 1) * 2 - 1) * 104, r = 3 + hash(i, 2) * 6, hump = soap * 12 * hash(i, 3); bubble(g, x + Math.sin(t * TAU / BT / 8 + i) * 4, wave(x, t) - hump + Math.sin(t * TAU / BT / 4 + i * 2) * 1.5, r); }   // foam raft
  for (let i = 0; i < 16; i++) { const u = (t / (BT * [6, 8, 10][i % 3]) + hash(i, 5)) % 1, y0 = CY + RD - 14, y = lerp(y0, wave(CX, t), u); if (y > lv) bubble(g, CX + (hash(i, 6) - .5) * 150 + Math.sin(u * 9 + i) * 5, y, 1.5 + hash(i, 7) * 2.5); }   // rising bubbles
}
function drift(t, i, r) {   // loose laundry tumbling around the drum
  const a = swing(t, .3 + i * .12) * 1.3 + turns(t) * TAU + i * 2.1, lv = clamp((CY + RD - water(t)) / 90), s = speed(t); let x = CX + Math.sin(a) * r, y = CY - Math.cos(a) * r; const rest = [CX + [-62, 66, -30][i], CY + [76, 72, 96][i]];
  const k = s > 0 ? ramp(t, W.spin, W.spin + 1) : 0, fl = [CX + [-70, 72, -46][i] + Math.sin(t * TAU / BT / 8 + i * 2) * 13, CY + [38, 50, 70][i] - swing(t) * [-22, 22, -10][i]]; const tis = i === 1 && t > W.tissue && t < W.drain ? ramp(t, W.tissue, W.tissue + .4) : 0; if (tis) { fl[0] = lerp(fl[0], CX + 58 - swing(t) * 20, tis); fl[1] = lerp(fl[1], water(t) - 14 - Math.abs(swing(t)) * 8, tis); } return [lerp(lerp(rest[0], fl[0], lv), x, k), lerp(lerp(rest[1], fl[1], lv), y, k), a * .8 + i];
}
function props(g, t) {
  if (t < W.fill + .6 || t > W.boom) return; const u = clamp((t - W.fill - .6) / .35), drop = (1 - u) * -190;
  { const [x, y, a] = drift(t, 0, 78); spin(g, ART.sock, x, y + drop, a); }
  { const [x, y, a] = drift(t, 2, 92); spin(g, ART.coin, x, y + drop, a * 2); }
}
function tissue(g, t) {
  if (t < W.fill + .6 || t > W.boom) return; const drop = (1 - clamp((t - W.fill - .6) / .35)) * -190;
  { const [x, y, a] = drift(t, 1, 84), k = ramp(t, W.tissue + 1.6, W.drain - .8); if (k < .85) { spin(g, ART.tissue, x, y + drop, a); }   // the forgotten tissue comes apart
    if (k > 0) for (let i = 0; i < 70 * k; i++) { const b = hash(i, 31) * TAU + swing(t, .2) * .9 + turns(t) * TAU, r = 22 + hash(i, 32) * 84 * ramp(t, W.tissue + 1.6, W.tissue + 4), X0 = CX + Math.cos(b) * r, Y0 = CY + Math.sin(b) * r; if (Y0 > water(t) + 3 || t > W.spin) { px(g, X0, Y0, 5 + i % 3, 4 + i % 2, '#8b9aa8'); px(g, X0, Y0, 4 + i % 3, 3 + i % 2, '#fff'); } } }
}
function tub(g, t) {   // fixed tub, springs, belt
  const [mx, my] = shake(t).map(Math.round);
  for (const s of [-1, 1]) for (let i = 0; i < 26; i++) { const u = i / 26, x = lerp(CX + s * 122, CX + s * 96, u), y = lerp(80, CY - 92 + my, u); px(g, x - 4, y, 9, 2, i & 1 ? css(PAL.steel[4]) : css(PAL.steel[1])); }
  for (const s of [-1, 1]) { line(g, CX + s * 70, CY + 108 + my, CX + s * 104, 418, css(PAL.steel[1]), 8); line(g, CX + s * 71, CY + 108 + my, CX + s * 105, 418, css(PAL.steel[4]), 2); }
  g.save(); g.translate(mx, my); disc(g, CX, CY, RT + 1, '#07090f'); disc(g, CX, CY, RT, css(PAL.steel[2])); disc(g, CX - 1, CY - 1, RT - 2, css(PAL.steel[3])); disc(g, CX, CY, RT - 4, '#0b1420');
  const lv = water(t); if (lv < CY + RT) for (let y = Math.round(lv); y < CY + RT - 4; y++) { const w = chord(y, RT - 4); px(g, CX - w, y, w * 2 + 1, 1, '#2a6f94'); }
  drum(g, t);
}
function pourIn(g, t) {   // jet from the top while filling
  for (const [a, b, soap] of [[W.fill, W.wash - .4, 1], [W.rinse - .2, W.rinse + 1.2, 0]]) if (t > a && t < b) { const x = CX + 46, end = Math.min(wave(x, t), CY + chord2(x)), y1 = Math.min(end, CY - 106 + (t - a) * 900), k = Math.min(1, (b - t) / .2);
    for (let y = CY - 106; y < y1; y++) { const w = Math.round((8 + Math.sin(y * .13 - t * 26) * 2) * k); px(g, x - w, y, w * 2, 1, '#4fb0d8'); px(g, x - w + 2, y, 3, 1, '#e4fbff'); px(g, x + w - 3, y, 2, 1, soap ? '#ff9fd0' : '#2a7fa8'); }
    if (y1 >= end) for (let i = 0; i < 14; i++) { const u = (t * 3 + hash(i, 8)) % 1; px(g, x + (hash(i, 9) - .5) * 60 * u, end - Math.sin(u * Math.PI) * 18 * hash(i, 10), 3, 3, '#e4fbff'); } }
}
function boom(g, t) {   // he bursts out: ring, foam, scraps of denim
  const u = t - W.boom; if (u < 0 || u > 1.8) return;
  if (u < .45) {   // hard shock ring and star rays
    const r = 24 + u * 430, w = 13 * (1 - u / .45); for (let y = -Math.ceil(r); y <= r; y++) for (const q of [-1, 1]) { const a = Math.sqrt(r * r - y * y), b = Math.sqrt(Math.max(0, (r - w) ** 2 - y * y)), n = Math.max(1, a - b); px(g, q < 0 ? CX - a : CX + b, CY + 20 + y, n, 1, '#ffb02e'); px(g, q < 0 ? CX - a + n * .3 : CX + b + n * .2, CY + 20 + y, n * .5, 1, '#fff6cf'); }
    for (let i = 0; i < 14; i++) { const a = (i + .5) / 14 * TAU, l0 = 34 + u * 260, l1 = l0 + 46 * (1 - u / .45); for (let l = l0; l < l1; l += 2) { const ww = 6 * (1 - (l - l0) / (l1 - l0)); px(g, CX + Math.cos(a) * l - ww / 2, CY + 20 + Math.sin(a) * l - ww / 2, ww, ww, '#fff'); } } }
  for (let i = 0; i < 90; i++) { const a = hash(i, 41) * TAU, v = 90 + hash(i, 42) * 260, x = CX + Math.cos(a) * v * u, y = CY + 20 + Math.sin(a) * v * u + 210 * u * u, s = 2 + hash(i, 43) * 5; if (i % 3) { disc(g, x, y, s * (1 - u / 2.4), '#7fa9c4'); disc(g, x, y, s * (1 - u / 2.4) - 1, '#f2fbff'); } else { px(g, x, y, s + 3, s + 1, css(PAL.denim[0])); px(g, x + 1, y + 1, s + 1, s - 1, css(PAL.denim[2 + i % 3])); } }
}
const stand = CY + RD - 7;   // drum floor
function drawWasher(g, t) {
  if (!ART) buildArt(); g.setTransform(1, 0, 0, 1, 0, 0); g.imageSmoothingEnabled = false; g.drawImage(ART.back, 0, 0); g.setTransform(1, 0, 0, 1, 0, 40);
  tub(g, t); waterBack(g, t, false); pourIn(g, t); props(g, t);
  const J = jeansAt(t), pw = powerK(t), out = t >= W.boom, sw = swing(t);
  if (out) {   // free
    const u = t - W.boom, y = t < W.win ? lerp(CY + 34, CY + 26, Math.sin(clamp(u / .6) * Math.PI / 2)) : lerp(CY + 26, stand, clamp((t - W.win) / .18) ** 2), hit = t >= W.land;
    aura(g, CX, y, t, pw); let o = t < W.win + .3 ? { mood: 'wow', dir: 1, look: [0, 0], power: pw } : t < W.win + 1.9 ? { mood: 'yuck', dir: 1, look: [0, 0], wave: 1, power: pw } : { mood: t > W.jeans - .5 ? 'wow' : 'ok', dir: t < W.jeans - .5 ? -1 : 1, look: [t < W.jeans - .5 ? -1 : 0, t > W.jeans - .5 ? -1 : .3] };
    if (!hit) nib(g, CX, y, t, { lamp: 0, ...o });
    if (t > W.win + .3 && t < W.jeans) for (let i = 0; i < 6; i++) { const v = (t * 1.3 + i / 6) % 1, sx = CX + [-24, 22, -14, 27, 4, -29][i], sy = y - [30, 34, 8, 14, 40, 18][i], l = Math.round(Math.sin(v * Math.PI) * 5); px(g, sx - l, sy, l * 2 + 1, 1, '#fff'); px(g, sx, sy - l, 1, l * 2 + 1, '#fff'); }   // squeaky clean
    if (t > W.boom + .5) { const v = clamp((t - W.boom - .5) / 1.9), sy = lerp(CY - 150, stand - 16, v < 1 ? v : 1); if (sy > CY - RD + 20 && t < W.land) spin(g, ART.sock, CX - 54 + Math.sin(v * 9) * 16 * (1 - v), sy, Math.sin(v * 9) * .6 * (1 - v) + 1.5 * v); }   // the sock comes down last
  }
  if (!J.gone) {
    spin(g, ART.jeans, J.x, J.y, J.a);
    if (!out || t >= W.land) { const bob = Math.round(Math.sin(t * TAU / BT / 2) * 1.2 * swingK(t)); let o = { mood: 'ok', dir: 1, look: [0, -.4] };
      if (t < DROP) o = { mood: t < 1.1 ? 'ok' : 'yuck', dir: 1, look: [t < 1.1 ? (t < .5 ? 0 : t < .8 ? -1 : 1) : .5, t < 1.1 ? 0 : -1] }; else if (t < W.wash) o = { mood: 'wow', look: [.6, -1] }; else if (t < W.tissue) o = { mood: Math.abs(sw) > .75 ? 'wow' : 'yuck', dir: sw > 0 ? 1 : -1, look: [sw > 0 ? 1 : -1, 0] }; else if (t < W.drain) o = { mood: 'yuck', dir: 1, look: [1, -.3] }; else if (t < W.rinse) o = { mood: 'ok', dir: 1, look: [0, 1] }; else if (t < W.spin) o = { mood: 'wow', dir: sw > 0 ? 1 : -1, look: [0, -1] }; else o = { mood: t < W.spin + .8 ? 'yuck' : 'wow', look: [0, 0] };
      if (t > 29.8) o = { mood: 'ok', dir: 1, look: [0, 0] };
      if (pw > .02) { aura(g, J.x, J.y + 20, t, pw); }
      nibTurned(g, J.x + Math.sin(J.a) * -9, J.y + Math.cos(J.a) * 9 + bob, J.a, t, { ...o, power: pw }); }
  }
  waterBack(g, t, true); suds(g, t); tissue(g, t);
  const s = speed(t); if (s > .4 && t < W.boom) for (let i = 0; i < 26; i++) { const a = hash(i, 51) * TAU + t * 31, r = 80 + hash(i, 52) * 34; for (let q = 0; q < 9; q++) px(g, CX + Math.cos(a - q * .035) * r, CY + Math.sin(a - q * .035) * r, 2, 2, q < 3 ? '#e4fbff' : '#7dcfe8'); }   // water flung to the wall
  if (t >= W.land || t < .5) { const u = (t - W.land + 30) % 30; for (let i = 0; i < 14; i++) { const v = u / .5, d = 24 + v * 52; if (v < 1) disc(g, CX + (i % 2 ? 1 : -1) * (d + hash(i, 61) * 20), stand - hash(i, 62) * 18 * v * 2, 4 * (1 - v), '#a9b8c6'); } }   // lint puffs on landing
  boom(g, t); g.restore();
}
const WCAM = [[0, 0, 40, 1.75], [2.2, 0, 34, 1.95], [DROP + .1, 0, 0, 1.02], [W.fill + 1.7, 0, 0, 1.05], [W.wash, 0, 0, 1.05], [W.wash + .5, .8, 10, 1.45], [W.tissue - .3, .8, 10, 1.45], [W.tissue + .4, .25, 22, 1.22], [W.drain - .2, .3, 26, 1.4], [W.drain + .3, 0, 20, 1.15], [W.rinse, 0, 10, 1.2], [W.rinse + .5, .3, 16, 1.3], [W.empty, .5, 16, 1.45], [W.spin, 0, 0, 1.15], [W.full, 0, 0, 1.2], [W.boom - .15, 0, 0, 1.4], [W.boom + .08, 0, 0, .98], [W.win, 0, 10, 1.05], [W.win + .6, 0, 78, 1.75], [W.jeans - .5, 0, 78, 1.75], [W.jeans + .1, 0, 30, 1.3], [30, 0, 40, 1.75]];   // time, how much to follow the jeans, y offset, zoom
function wcamAt(t) { let i = 0; while (i < WCAM.length - 2 && WCAM[i + 1][0] <= t) i++; const a = WCAM[i], b = WCAM[i + 1], k = smooth((t - a[0]) / (b[0] - a[0])), f = lerp(a[1], b[1], k), J = jeansAt(t); return { x: lerp(CX, J.x, f * .7), y: CY + lerp(a[2], b[2], k) + (f ? (J.y - CY - 50) * f * .5 : 0), z: lerp(a[3], b[3], k) }; }
