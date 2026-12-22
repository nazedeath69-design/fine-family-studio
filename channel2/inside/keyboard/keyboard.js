// "Inside the Keyboard": Nib lives under the H key. Cutaway of a mechanical keyboard; keys slam on the kick drum (KICKS from beats.js).
const BT = 60 / 128, DROP = 2.4, bar = n => DROP + n * 4 * BT;           // 16 bars = 30 s, bar 0 at the drop
const K = { run: bar(2), old: bar(4), coffee: bar(6), short: bar(8), charge: bar(10), blast: bar(11), win: bar(13), refit: bar(13.75), slam: 29.95 };
const PIT = 84, KEYS = 'ASDFGHJKL;', HOME = 5, kx = n => 60 + n * PIT;     // key pitch, letters, centre x
const PLATE = 262, CAPT = 146, CAPH = 60, TRAVEL = 24, INK = '#0a0c14';
Object.assign(PAL, { cap: R('#161a26 #323a52 #4c5775 #6f7c9e #a3b0cf #e2eafb'), capA: R('#4a150d #9a3216 #d4531f #f5822e #ffb04e #ffe3a4'), pcb: R('#062318 #0b3a26 #146342 #23905a #58c987'), steel: R('#161b26 #333d50 #5f6d84 #9aa9bd #e3edf7'), wood: R('#23110c #44231a #603524 #774530 #935b3e'),
  coffee: R('#1c0a05 #3a180c #5e2d15 #8a4a22 #c98a4c #f3d3a0'), skin: R('#4a1d16 #a9583c #d98a5a #f3b184 #ffd0a6 #ffecd6'), stem: R('#3d0b14 #8c1a2c #d8323e #ff7468 #ffc4b4'), smoke: R('#171c2b #333b52 #566180 #8b97b5') });
const mix = (a, b, k) => a.map((v, i) => Math.round(lerp(v, b[i], k)));
const LEDS = ['#ff3d6e', '#ff7a3d', '#ffd23d', '#8dff4a', '#2dffa8', '#35c6ff', '#6b7dff', '#d05cff'].map(rgb).map(c => [mix(c, [8, 10, 24], .82), mix(c, [8, 10, 24], .62), mix(c, [8, 10, 24], .3), c, mix(c, [255, 255, 255], .6)].map(css));   // 8 hues: 64 beats bring the wave back to its start
const DEADLED = ['#0c101c', '#10141f', '#1b2130', '#39425a', '#8a94ab'];

// ---- sprites, each painted once ----
const CACHE = {}; function sprite(key, w, h, paint) { if (!CACHE[key]) { const c = document.createElement('canvas'); c.width = w; c.height = h; paint(c.getContext('2d', { willReadFrequently: true })); CACHE[key] = c; } return CACHE[key]; }
const ROTS = 24; function turned(key, src, step) {   // hard-pixel rotation in 15 degree steps
  step = ((step % ROTS) + ROTS) % ROTS; const S = Math.ceil(Math.hypot(src.width, src.height)) | 1;
  return sprite(key + '@' + step, S, S, g => { const a = -step / ROTS * TAU, A = src.getContext('2d').getImageData(0, 0, src.width, src.height), im = g.createImageData(S, S), m = (S - 1) / 2;
    for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) { const u = Math.round((x - m) * Math.cos(a) - (y - m) * Math.sin(a) + (src.width - 1) / 2), v = Math.round((x - m) * Math.sin(a) + (y - m) * Math.cos(a) + (src.height - 1) / 2); if (u < 0 || v < 0 || u >= src.width || v >= src.height) continue; const p = (v * src.width + u) * 4, q = (y * S + x) * 4; for (let k = 0; k < 4; k++) im.data[q + k] = A.data[p + k]; }
    g.putImageData(im, 0, 0); });
}
const stamp = (g, c, x, y) => g.drawImage(c, Math.round(x - c.width / 2), Math.round(y - c.height / 2));
const GLYPH = { A: [14, 17, 31, 17, 17], S: [15, 16, 14, 1, 30], D: [30, 17, 17, 17, 30], F: [31, 16, 30, 16, 16], G: [15, 16, 19, 17, 15], H: [17, 17, 31, 17, 17], J: [7, 2, 2, 18, 12], K: [17, 18, 28, 18, 17], L: [16, 16, 16, 16, 31], ';': [0, 4, 0, 4, 8], Q: [14, 17, 21, 18, 13], W: [17, 17, 21, 21, 10], E: [31, 16, 30, 16, 31], R: [30, 17, 30, 18, 17], T: [31, 4, 4, 4, 4], Y: [17, 10, 4, 4, 4], P: [30, 17, 30, 16, 16], X: [17, 10, 4, 10, 17], Z: [31, 2, 4, 8, 31], '?': [14, 17, 6, 0, 4] };
function capSprite(letter, hot, led, li, small) {   // keycap: dished top, front face in clean bands, legend that lets the LED through
  const w = small ? 46 : 79, h = small ? 36 : CAPH, m = w >> 1, P = hot ? PAL.capA : PAL.cap, T0 = small ? 7 : 12, q = small ? 3 : 4;
  return sprite(`cap${letter}${hot ? 1 : 0}${li}${small ? 's' : ''}`, w, h, g => {
    for (let j = 0; j < h; j++) { const hw = Math.min(m, Math.round(lerp(w * .375, w * .5, j / h * 1.12))) - (j === 0 ? 3 : j === 1 ? 1 : 0); for (let i = -hw; i <= hw; i++) {
      const e = hw - Math.abs(i), dish = ((i / (hw - 5)) ** 2 + ((j - T0 * .55) / (T0 * .38)) ** 2) < 1; let c;
      if (e < 1 || j < 1 || j > h - 2) c = P[0]; else if (j < T0) c = dish ? (j < T0 * .5 ? P[3] : P[4]) : P[5]; else if (j === T0) c = P[5];
      else { const lo = h - j; c = i < 0 && e < 4 ? P[4] : i > 0 && e < 7 ? P[2] : lo < 13 ? P[2] : P[3]; if (lo === 13 && i & 1 && e > 6) c = P[2]; if (i > 0 && e === 7 && j & 1) c = P[2]; if (lo < 6) c = P[1]; }
      px(g, m + i, j, 1, 1, h - j === 3 && li >= 0 && e > 2 ? led[2] : h - j === 2 && li >= 0 && e > 0 ? led[3] : css(c)); } }   // LED light on the lower lip
    const G5 = GLYPH[letter], X0 = m - Math.floor(q * 2.5), Y0 = T0 + (small ? 4 : 8); if (G5) for (const [o, c] of [[1, css(P[0])], [0, li >= 0 ? '#fffdf2' : '#c9cfdd']]) for (let r = 0; r < 5; r++) for (let k = 0; k < 5; k++) if (G5[r] >> (4 - k) & 1) px(g, X0 + k * q + o, Y0 + r * q + o, q, q, c);
  });
}
const FH = 290; function fingerSprite(kind) {   // giant fingertip, nail towards us: 'up', 'hit' (squashed pad) or 'burnt'
  return sprite('finger' + kind, 61, FH, g => { const S = PAL.skin, sq = kind === 'hit' ? 1 : 0;
    for (let d = 0; d < FH; d++) { const r = 17 - sq * 3, w0 = d < 34 ? 19 + sq * 3 * (1 - d / 34) : d < 80 ? lerp(19, 23, smooth((d - 34) / 40)) : d < 120 ? lerp(23, 21, smooth((d - 80) / 40)) : lerp(21, 27, clamp((d - 120) / 120)), hw = Math.round(d < r ? Math.sqrt(1 - (1 - (d + .5) / r) ** 2) * w0 : w0);
      for (let i = -hw; i <= hw; i++) { const e = hw - Math.abs(i), u = i / hw; let c = u < -.72 ? 3 : u < .1 ? 4 : u < .55 ? 3 : 2; if (d < 5 && c > 2) c--;
        if (u >= .1 && u < .16 && d & 1) c = 4; if (d > 66 && d < 94 && u > -.5 && u < -.05 && Math.abs(d - 80) < 11 - Math.abs(u + .28) * 26) c = 5;   // light on the knuckle
        for (const [cd, cw] of [[42, 12], [46, 9], [74, 13], [80, 15], [86, 12]]) { const dd = d - cd + i * i / 70 * (cd > 60 && cd < 80 ? -1 : 1); if (Math.abs(i) < cw && Math.abs(dd) < .55) c = 1; }
        const nx = (i + 1) / 11.6, nq = nx ** 4 + ((d - 18) / 13.5) ** 4; let col = css(S[c]);
        if (nq < 1) col = nq > .72 ? css(S[1]) : d < 9 ? '#fffdf4' : d > 25 && nx * nx + ((d - 32) / 8) ** 2 < 1 ? '#ffece6' : i > -8 && i < -4 && d > 12 && d < 25 ? '#ffffff' : nx > .5 ? '#eda596' : sq && d < 14 ? '#fff0ea' : '#ffc6b6';
        if (kind === 'burnt') { const b = d + Math.sin(i * .7) * 5 + Math.sin(i * .31) * 4; if (b < 34) col = nq < 1 && nq <= .72 ? (d < 9 ? '#5d6276' : '#463c4a') : ['#171420', '#2a2230', '#3d3140'][u < -.3 ? 2 : u < .3 ? 1 : 0]; else if (b < 40) col = css(S[1]); }
        if (e < 1 || d < 1) col = css(S[0]); px(g, 30 + i, FH - 1 - d, 1, 1, col); } } });
}
const finger = (g, x, tip, kind = 'up') => g.drawImage(fingerSprite(kind), Math.round(x) - 30, Math.round(tip) - FH + 1);
function coil(g, x, top, bot, turns, w) {   // steel spring: dark back strands, bright front strands
  const p = (bot - top) / turns; for (const front of [0, 1]) for (let k = 0; k < turns; k++) for (let i = -w; i <= w; i++) { const v = Math.acos(clamp((front ? -i : i) / w, -1, 1)) / Math.PI, y = Math.round(top + (k + v / 2 + (front ? 0 : .5)) * p); if (y > bot) continue;
    if (front) { px(g, x + i, y - 1, 1, 4, INK); px(g, x + i, y, 1, 2, css(PAL.steel[i < -w * .1 ? 4 : i < w * .6 ? 3 : 2])); } else px(g, x + i, y, 1, 2, css(PAL.steel[2])); }
}
function blob(g, x, y, r, s, P) {   // one crumb: lumpy outline, light from the upper left
  const R0 = Math.ceil(r + 1); for (let j = -R0; j <= R0; j++) for (let i = -R0; i <= R0; i++) { const a = (Math.atan2(j, i) / TAU + 1) * 6, k = Math.floor(a), rr = r * lerp(.78 + hash(s, k % 6) * .34, .78 + hash(s, (k + 1) % 6) * .34, a - k), q = Math.hypot(i, j * 1.15); if (q > rr + .6) continue; const l = (i + j * 1.3) / r; px(g, x + i, y + j, 1, 1, css(q > rr - .5 ? P[0] : l < -.55 ? P[Math.min(5, P.length - 1)] : l < .35 ? P[3] : P[1])); }
}
function chip(g, x, y, w, s = 0) {   // tortilla chip
  for (let j = 0; j < w * .7; j++) { const hw = Math.round((w / 2) * (1 - j / (w * .72))); for (let i = -hw; i <= hw; i++) { const e = hw - Math.abs(i); px(g, x + i, y - j, 1, 1, e < 1 || j < 1 ? '#6b3a0c' : hash(i + s * 9, j) < .06 ? '#c9731a' : i < -hw * .2 ? '#ffe08a' : '#f2b53a'); } }
}

// ---- static world ----
const RW = 720, SX = 200, SY = 40, SWID = 1300, SHEI = 560; let ROOM, STATIC, PILE;
function buildRoom() {   // far layers: night room with a monitor, a shelf, a window, then the next row of keys
  ROOM = document.createElement('canvas'); ROOM.width = RW; ROOM.height = 310; const g = ROOM.getContext('2d'); px(g, 0, 0, RW, 310, '#060a16'); g.translate(0, SY);
  [[330, 185, '#081022'], [262, 150, '#0a152c'], [212, 122, '#0d1b37']].forEach(([rx, ry, c]) => { for (let j = -ry; j <= ry; j++) { const w = Math.round(rx * Math.sqrt(1 - (j / ry) ** 2)); px(g, 290 - w, 30 + j, w * 2, 1, c); } });
  px(g, 142, -40, 296, 132, '#04060e'); px(g, 146, -40, 288, 126, '#0f2342'); px(g, 146, 84, 288, 2, '#1f4270'); px(g, 146, -40, 8, 124, '#122a4e'); px(g, 142, 91, 296, 1, '#1a2742'); px(g, 268, 92, 44, 40, '#04060e'); px(g, 268, 92, 2, 40, '#1a2742'); px(g, 226, 128, 128, 6, '#04060e'); px(g, 226, 128, 128, 1, '#1a2742');   // monitor and stand
  for (const [x, y, w, h] of [[162, 60, 44, 16], [212, 60, 20, 16], [374, 60, 48, 16], [340, 60, 28, 16]]) { px(g, x, y, w, h, '#132c52'); px(g, x, y, w, 1, '#1c3c69'); }
  px(g, 470, -40, 90, 104, '#0c1731'); px(g, 474, -40, 82, 100, '#0f2040'); px(g, 513, -40, 4, 100, '#0c1731'); disc(g, 540, 20, 11, '#d7dfcf'); disc(g, 535, 17, 9, '#0f2040'); for (const [x, h] of [[474, 18], [486, 30], [497, 12], [520, 24], [531, 16], [544, 34]]) { px(g, x, 60 - h, 11, h, '#0a142b'); px(g, x + 3, 63 - h, 2, 2, '#e8b85a'); px(g, x + 7, 69 - h, 2, 2, '#7d6a4a'); }   // window, moon, city
  px(g, 30, 86, 96, 4, '#101c36'); [[36, 40, '#152344'], [46, 34, '#1b2a4c'], [55, 44, '#122040'], [66, 30, '#22304f']].forEach(([x, h, c]) => { px(g, x, 86 - h, 8, h, c); px(g, x, 86 - h, 8, 2, '#2c3d63'); }); px(g, 96, 72, 16, 14, '#3a2130'); for (let i = 0; i < 7; i++) line(g, 104, 72, 104 + (i - 3) * 6, 46 + Math.abs(i - 3) * 5, i & 1 ? '#17493f' : '#1f6350', 2);   // shelf, books, plant
  px(g, 0, 152, RW, 110, '#070a14'); px(g, 0, 238, RW, 24, '#0b1020');                                  // the hollow between plate and caps
  for (let n = 0; n < 11; n++) { const x = 6 + n * 68; px(g, x - 12, 204, 24, 58, '#121930'); px(g, x - 12, 204, 24, 2, '#26304d'); px(g, x - 12, 204, 1, 58, '#1d2740'); px(g, x - 4, 184, 8, 22, '#35142a'); px(g, x - 4, 184, 1, 22, '#5c2238');
    for (let j = 0; j < 58; j++) { const hw = Math.round(lerp(24, 31, j / 58)) - (j < 1 ? 2 : 0); px(g, x - hw, 130 + j, hw * 2, 1, j < 1 ? '#5d6c94' : j < 9 ? '#303b5a' : j < 10 ? '#46547a' : '#1c2439'); px(g, x - hw, 130 + j, 1, 1, '#0a0e1a'); px(g, x + hw - 1, 130 + j, 1, 1, '#0a0e1a'); if (j > 9) { px(g, x - hw + 1, 130 + j, 2, 1, '#303b5a'); px(g, x + hw - 6, 130 + j, 5, 1, '#141a2c'); } } }
}
function buildStatic() {   // plate, circuit board, foam, case, desk
  STATIC = document.createElement('canvas'); STATIC.width = SWID; STATIC.height = SHEI; const g = STATIC.getContext('2d'), S = PAL.steel.map(css), P = PAL.pcb.map(css), W = PAL.wood.map(css); g.translate(SX, SY); const L = -SX;
  const row = (y, h, c) => px(g, L, y, SWID, h, c);
  row(PLATE, 1, S[4]); row(PLATE + 1, 3, S[3]); row(PLATE + 4, 2, S[2]); row(PLATE + 6, 1, S[0]);
  row(269, 15, '#090c16'); row(280, 4, '#0d1220'); row(284, 1, P[4]); row(285, 3, P[3]); row(288, 7, P[2]); row(295, 3, P[1]); row(298, 28, '#1a1f2e'); row(298, 2, '#0a0d16'); row(324, 2, '#10141f'); row(326, 1, '#aab6d2'); row(327, 3, '#5d6884'); row(330, 11, '#39425a'); row(341, 5, '#252c40'); row(346, 6, W[0]);
  for (let n = -4; n < 15; n++) { const x = kx(n), T = (a, b, w, h) => px(g, x + a, b, w, h, '#ffcb45');   // copper traces
    T(14, 288, 16, 1); T(30, 288, 1, 4); T(30, 292, 22, 1); T(-32, 292, 16, 1); T(52, 290, 1, 3); T(52, 290, 6, 1); disc(g, x + 58, 290, 1, '#ffe789');
    for (let k = 0; k < 7; k++) for (const o of [0, 1]) disc(g, x + k * 12 + o * 6, 306 + o * 9, 2.3, '#0b0e18'), px(g, x + k * 12 + o * 6 - 1, 309 + o * 9, 3, 1, '#2b3246');   // foam with a clean row of holes
    for (const o of [-11, 9]) { px(g, x + o - 1, PLATE + 7, 5, 30, '#090c16'); px(g, x + o, PLATE + 7, 3, 30, S[2]); px(g, x + o, PLATE + 7, 1, 30, S[4]); disc(g, x + o + 1, 298, 4, S[0]); disc(g, x + o + 1, 298, 3, S[2]); px(g, x + o, 296, 2, 1, S[4]); }   // pins and solder
    px(g, x + 27, 275, 26, 9, '#04060c'); px(g, x + 28, 276, 24, 7, '#20273a'); px(g, x + 28, 276, 24, 1, '#5b6788'); px(g, x + 31, 279, 2, 2, '#8a94ab'); for (let i = 0; i < 6; i++) px(g, x + 29 + i * 4, 283, 2, 2, S[3]);
    px(g, x + 36, PLATE + 1, 12, 4, S[1]); px(g, x + 37, PLATE + 1, 10, 3, S[2]); px(g, x + 37, PLATE + 1, 10, 1, S[4]); px(g, x + 41, PLATE + 1, 2, 3, S[0]); }   // plate screws
  for (const x of [-60, 300, 660, 1020]) { px(g, x, 344, 52, 8, '#10141f'); px(g, x, 344, 52, 1, '#39425a'); }   // rubber feet
  for (let p = 0; p < 4; p++) { const y0 = 352 + p * 44, base = p & 1 ? 2 : 3; row(y0, 44, W[base]); row(y0, 1, W[base + 1]); row(y0 + 42, 2, W[0]);
    for (let i = 0; i < 74; i++) { const x = L + hash(i, p + 70) * SWID, y = y0 + 4 + Math.floor(hash(i, p + 80) * 35), w = 20 + hash(i, p + 90) * 90, c = W[hash(i, p) < .72 ? base - 1 : base + 1]; px(g, x, y, w, 1, c); if (w > 60) px(g, x + 12, y + 1, w - 34, 1, c); }
    for (let i = 0; i < 4; i++) { const x = Math.round(L + hash(i, p + 40) * SWID); px(g, x, y0, 2, 42, W[0]); px(g, x + 2, y0, 1, 42, W[base + 1]); } }
  row(352, 6, W[0]);   // the keyboard's shadow
}
function buildPile() {   // years of lunch: a heap under J K L, a few bites elsewhere
  PILE = document.createElement('canvas'); PILE.width = SWID; PILE.height = SHEI; const g = PILE.getContext('2d'); g.translate(SX, SY); const top = x => 22 * Math.max(0, 1 - (Math.abs(x - kx(7.5)) / 150) ** 2) * (.7 + .3 * Math.sin(x * .09)), P = [PAL.bread, PAL.crust, PAL.bread, PAL.stale];
  for (let q = 0; q < 5; q++) for (let i = 0; i < 34; i++) { const x = kx(7.5) - 160 + i * 9.6 + hash(i, q) * 8, h = top(x) * (1 - q / 4.5); if (h < 2 && q) continue; const r = 3 + hash(i, q + 9) * 3.4; if (h < 1 && hash(i, 44) < .5) continue; blob(g, x, PLATE - h - r * .5 + 1, r, i + q * 50, P[Math.floor(hash(i, q + 30) * 4)]); }
  for (const [n, u, w] of [[6.32, 10, 20], [7.42, 21, 24], [8.44, 13, 19], [6.9, 6, 15]]) chip(g, kx(n), PLATE - u + 6, w, n);
  for (const [n, u] of [[6.6, 14], [7.62, 24], [8.5, 5], [7.2, 9], [8.7, 9], [4.63, 1], [5.42, 1], [6.1, 3], [7.85, 6]]) { const x = kx(n), y = PLATE - u - 3; px(g, x - 3, y, 7, 3, '#7a5520'); px(g, x - 2, y - 1, 5, 5, '#7a5520'); px(g, x - 2, y, 5, 3, '#ffeebc'); px(g, x - 1, y, 2, 1, '#ffffff'); px(g, x + 1, y + 2, 2, 1, '#d9b468'); }   // sesame seeds
  for (const [n, h] of [[7.3, 26], [8.35, 21], [6.45, 17]]) { let x = kx(n), y = PLATE - h, a = -.7; for (let s = 0; s < 46; s++) { a += .075; x += Math.cos(a); y += Math.sin(a) * .8; if (y > PLATE - 2) break; px(g, x, y, 1, 1, n < 7 ? '#c06a34' : '#dfe6f2'); } }   // hairs
  for (const [n, r, s] of [[4.42, 4, 1], [4.55, 2.6, 2], [5.58, 3.5, 3], [5.5, 2, 4], [3.5, 4, 5], [9.6, 4, 6]]) blob(g, kx(n), PLATE - r + 1, r, s, P[s & 3]);
}

// ---- who gets pressed: each kick slams one key ----
const NX = [[0, HOME], [K.run, HOME], [K.old - .3, 8], [K.coffee + .5, 8], [K.short - .2, HOME], [30, HOME]];   // Nib's place, in key units
function nibKey(t) { let i = 0; while (i < NX.length - 2 && NX[i + 1][0] <= t) i++; const a = NX[i], b = NX[i + 1], k = (t - a[0]) / (b[0] - a[0]); return lerp(a[1], b[1], i === 1 ? k : smooth(k)); }
function target(k, i) { const n = nibKey(k); if (k < DROP + .1) return HOME; if (k < K.run) return i % 2 ? HOME : HOME + (k < DROP + 2.05 ? -1 : 1); if (k < K.old) return Math.floor(n - .35); if (k < K.coffee) return Math.round(n) + [-1, 1][i & 1]; return Math.round(n) + [-1, 1, 2, -2][i % 4]; }
const EV = [...KICKS.filter(k => k > .1 && k < K.charge - .1).map((k, i) => ({ t: k, n: target(k, i) })), { t: 0, n: HOME }];   // the loop point is always the H going in, whatever the beat list says
const since = (t, k) => (t - k + 45) % 30 - 15;                                // seconds since a kick, negative before it, wrapped over the loop
function press(n, t) {   // 0 up .. 1 bottomed out, bottom exactly on the kick
  let m = 0; for (const e of EV) { if (e.n !== n) continue; const u = since(t, e.t); if (u > -.045 && u < .3) m = Math.max(m, u < 0 ? 1 + u / .045 : u < .1 ? 1 : 1 - smooth((u - .1) / .2)); } return m;
}
function fingerLift(n, t) {   // how high the fingertip is above the cap; it touches just before the key goes down
  let L = 260; for (const e of EV) { if (e.n !== n) continue; const u = since(t, e.t); if (u > -.17 && u < .5) L = Math.min(L, u < -.045 ? (e.t ? 260 * ((-u - .045) / .125) ** 1.6 : 0) : u < .1 ? 0 : 260 * ((u - .1) / .27) ** 1.5); }
  if (n === HOME && t < DROP) L = Math.min(L, 42 + Math.sin((t - .4) * 5) * 7 + 26 * ramp(t, DROP - .5, DROP - .16));   // hook: it hovers over the H, winds up, slams
  return L;
}
const backT = n => n === HOME ? K.slam : K.refit + .3 + Math.abs(n - HOME) * .3 - (n < HOME ? .15 : 0);   // when each new cap lands
const popT = n => K.blast + (n === HOME ? 0 : .12 + Math.abs(n - HOME) * BT / 2 + (n > HOME ? BT / 4 : 0));
function capPose(n, t) {   // [y offset, x offset, turn] or null while the key is gone
  const u = t - popT(n), d = t - backT(n), s = n < HOME ? -1 : 1;
  if (u < 0) return [n === HOME && t > K.charge ? (Math.floor(t * 30) & 1) - Math.round(3 * ramp(t, K.charge, K.blast)) : 0, 0, 0];
  if (d < -.28) return u > 2.8 ? null : [n === HOME ? -900 * u : -(350 + hash(n, 3) * 60) * u + 215 * u * u, s * (14 + hash(n, 4) * 22) * u, Math.round(u * s * (10 + hash(n, 5) * 8))];
  return [d < 0 ? -(((d / .28) ** 2) * 260) : n === HOME ? 0 : Math.round(5 * Math.exp(-d * 9) * Math.sin(d * 32)), 0, 0];
}
const coffeeLv = t => t < K.coffee || t > K.blast + .9 ? 999 : lerp(PLATE + 1, 241, ramp(t, K.coffee + .3, K.short)) + Math.max(0, t - K.blast) * 70;
function surf(x, t) { const c = ramp(t, K.coffee + .4, K.coffee + .8) * (1 - ramp(t, K.short - .5, K.short)); return coffeeLv(t) + Math.sin(x * .07 + t * 6) * 1.8 + Math.sin(x * .17 - t * 9) * .8 - c * 9 * Math.exp(-(((x - kx(nibKey(t)) - 8) / 34) ** 2)); }   // the crest travels with Nib
const powerK = t => t < K.short ? 0 : t < K.charge ? .25 * ramp(t, K.short, K.short + .5) : t < K.blast ? lerp(.25, 1, ramp(t, K.charge, K.blast - .15)) : 1 - ramp(t, K.win + .8, K.win + 1.5);
function led(n, t) {   // [colour set, id or -1]: dark after the short, back when the new caps arrive
  const i = ((n + Math.floor(t / BT / 2 + 1e-6)) % 8 + 8) % 8, f = Math.floor(t * 15), flick = t < K.charge && thump(t) > .45 && hash(f, n) < .5, dead = t > K.short && t < Math.min(29.6, backT(n)) && (t < K.short + .5 ? f & 1 : !flick); return dead ? [DEADLED, -1] : [LEDS[i], i];
}

// ---- moving parts ----
const dome = (g, x, y, rx, ry, c) => { for (let j = 0; j < ry; j++) { const w = Math.round(rx * Math.sqrt(1 - (j / ry) ** 2)); px(g, x - w, y - j, w * 2 + 1, 1, c); } };
function keySwitch(g, n, t, p) {   // clear housing lit from below, coil spring, red stem
  const x = kx(n), [C, on] = led(n, t), b = Math.round(thump(t) * 3), S = PAL.steel.map(css), Q = PAL.stem.map(css), dy = Math.round(p * TRAVEL);
  if (on >= 0) { dome(g, x, PLATE - 1, 40 + b, 44 + b, C[0]); dome(g, x, PLATE - 1, 33 + b, 30 + b, C[1]); }
  px(g, x - 21, 214, 43, 48, INK); px(g, x - 20, 215, 41, 47, on >= 0 ? C[0] : '#121727');
  if (on >= 0) { g.save(); g.beginPath(); g.rect(x - 18, 215, 37, 47); g.clip(); dome(g, x, PLATE - 1, 22 + b, 36 + b, C[1]); dome(g, x, PLATE - 1, 15 + b, 22 + b, C[2]); dome(g, x, PLATE - 1, 9, 9 + b, C[3]); dome(g, x, PLATE - 1, 5, 4 + b, C[4]); g.restore(); }
  coil(g, x, 223 + dy, 258, 5, 10);
  px(g, x - 9, 190 + dy, 19, 32, Q[0]); px(g, x - 8, 190 + dy, 17, 31, Q[2]); px(g, x - 8, 190 + dy, 3, 31, Q[3]); px(g, x + 5, 190 + dy, 4, 31, Q[1]); px(g, x - 1, 194 + dy, 2, 23, Q[1]); px(g, x - 11, 219 + dy, 23, 4, Q[0]); px(g, x - 10, 219 + dy, 21, 2, Q[3]);
  for (const u of [x - 21, x + 12]) { px(g, u, 212, 10, 7, INK); px(g, u + 1, 213, 8, 5, S[2]); px(g, u + 1, 213, 8, 1, S[4]); }   // top rim
  px(g, x - 21, 219, 3, 43, S[1]); px(g, x - 21, 219, 1, 43, S[3]); px(g, x + 19, 219, 3, 43, S[0]); px(g, x + 19, 219, 1, 43, S[2]); px(g, x - 16, 222, 2, 20, on >= 0 ? C[3] : S[1]); px(g, x - 16, 245, 2, 5, on >= 0 ? C[3] : S[1]);   // glass shine
  if (on >= 0) { px(g, x - 38 - b, PLATE, 77 + b * 2, 1, C[3]); px(g, x - 22 - b, PLATE, 45 + b * 2, 1, C[4]); px(g, x - 34, PLATE + 1, 69, 1, C[2]); px(g, x - 20, PLATE + 2, 41, 1, C[2]); }   // pool on the plate
}
function puff(g, x, y, r, c = PAL.smoke) { if (r < 1) return; disc(g, x, y, r, css(c[0])); if (r > 2) { disc(g, x, y, r - 1, css(c[1])); disc(g, x - r * .2, y - r * .25, r * .62, css(c[2])); if (r > 5) disc(g, x - r * .35, y - r * .4, r * .25, css(c[3])); } }
const DUST = R('#4a3b34 #8a7360 #c9b08e #f2e2c0'), FIRE = R('#8e1f14 #f0561d #ffb02e #fff0a8');
function slams(g, t) {   // dust and shock lines on every hit, bigger right above Nib
  for (const e of EV) { const u = since(t, e.t); if (u < 0 || u > .42) continue; const x = kx(e.n), big = Math.abs(e.n - nibKey(e.t)) < .6 ? 1.5 : 1;
    if (u < .11) for (let i = 0; i < 6; i++) { const s = i < 3 ? -1 : 1, a = [.12, .5, .9][i % 3], r0 = 31 + u * 160, r1 = r0 + (10 - u * 60) * big; line(g, x + s * Math.cos(a) * r0, CAPT + TRAVEL - 2 - Math.sin(a) * r0 * .8, x + s * Math.cos(a) * r1, CAPT + TRAVEL - 2 - Math.sin(a) * r1 * .8, '#ffffff', 2); }
    for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { const v = u / .42, d = 34 + (8 + i * 9) * Math.sqrt(v) * big; puff(g, x + s * d, 231 - i * 4 - v * 10 * (i + 1) * .6, (4.4 - i * .8) * big * (1 - v), DUST); } }
}
function looseCrumbs(g, t, x0) {   // bits on the plate that jump with every kick
  const h = thump(t); for (let i = 0; i < 26; i++) { const x = kx(2) + i * 31 + hash(i, 51) * 22, j = Math.round(4 * h * (1 - h) * (8 + hash(i, 52) * 16)); if (x < x0 - 4 || x > x0 + 316) continue; px(g, x - 1, PLATE - 4 - j, 4, 4, '#3e1d10'); px(g, x - 1, PLATE - 4 - j, 3, 3, i % 3 ? '#e8bf80' : '#bf722c'); px(g, x - 1, PLATE - 4 - j, 1, 1, '#fff0cb'); }
}
function dustBunny(g, t) {   // grey fluff that lives in the heap, blinks and hops
  if (t > K.short || t < K.run) return; const wet = t > K.coffee + .5, x = kx(6.72) - (wet ? (t - K.coffee - .5) * 60 : 0), y = wet ? surf(x, t) - 2 : PLATE - 22 - Math.round(thump(t) * 5);
  for (let i = 0; i < 9; i++) { const a = i / 9 * TAU; line(g, x, y, x + Math.cos(a) * 11, y + Math.sin(a) * 8, '#3a4258', 2); } disc(g, x, y, 8, '#3a4258'); disc(g, x, y, 7, '#8d97ad'); disc(g, x - 2, y - 2, 4, '#c2cad9');
  for (const s of [-3, 2]) if ((t + .2) % 1.9 > .12) { px(g, x + s, y - 2, 2, 4, INK); px(g, x + s, y - 2, 1, 1, '#fff'); } else px(g, x + s, y, 2, 1, INK);
}
function mug(g, t, cx) {   // the culprit tips in from the right
  const a = ramp(t, K.coffee - .35, K.coffee - .02) * (1 - ramp(t, K.short - .75, K.short - .4)); if (a <= 0) return;
  const m = sprite('mug', 64, 56, q => { for (let j = 0; j < 22; j++) for (let i = 0; i < 18; i++) { const r = Math.hypot((i - 4) / 13, (j - 11) / 11); if (r < 1 && r > .5) px(q, 46 + i, 14 + j, 1, 1, r > .9 || r < .6 ? '#0b2a2c' : '#2aa79a'); }
    px(q, 4, 0, 46, 54, '#0b2a2c'); px(q, 5, 1, 44, 51, '#38c4b0'); px(q, 5, 1, 10, 51, '#8ff0dc'); px(q, 38, 1, 11, 51, '#1f8580'); px(q, 5, 1, 44, 3, '#c9fff2'); px(q, 5, 48, 44, 4, '#1f8580'); px(q, 22, 20, 5, 5, INK); px(q, 32, 20, 5, 5, INK); px(q, 22, 20, 2, 2, '#fff'); px(q, 32, 20, 2, 2, '#fff'); px(q, 26, 29, 7, 2, INK); px(q, 27, 31, 5, 1, INK); });
  stamp(g, turned('mug', m, -Math.round(8 * smooth((a - .35) / .65))), cx + 34 + (1 - a) * 130, 92 - (1 - a) * 120 + Math.round(Math.sin(t * 9)));
}
function coffee(g, t, x0) {   // stream, body of the liquid, foam, crown splash, drips on the board
  const pour = clamp((t - K.coffee) / .12) * (1 - ramp(t, K.short - .8, K.short - .55)), cx = kx(8.5), C = PAL.coffee.map(css), y0 = 108; mug(g, t, cx);
  const lv = coffeeLv(t); if (pour > 0) for (let y = y0; y < Math.min(lv, PLATE) && y < y0 + (t - K.coffee) * 900; y++) { const w = Math.round((6 + Math.sin(y * .09 - t * 16) * 1.6) * pour), sx = cx + Math.round(Math.sin(y * .03 - t * 5) * 2); px(g, sx - w - 1, y, w * 2 + 3, 1, C[0]); px(g, sx - w, y, w * 2 + 1, 1, C[3]); px(g, sx - w + 1, y, 3, 1, C[4]); px(g, sx - w + 2, y, 1, 1, C[5]); px(g, sx + w - 3, y, 3, 1, C[2]); }
  const wetAt = x => t - K.coffee - .2 > Math.abs(x - cx) / 640;   // the front of the spill runs out both ways
  if (lv <= PLATE + 1) for (let x = x0; x < x0 + 312; x++) { if (!wetAt(x)) continue; const top = Math.round(surf(x, t)); if (top >= PLATE) continue; const d = PLATE - top; g.fillStyle = 'rgba(94,45,21,.72)'; g.fillRect(x, top, 1, d); if (d > 9) { g.fillStyle = 'rgba(40,16,8,.45)'; g.fillRect(x, top + 9, 1, d - 9); }
    const b = ((x * 5 + 7) % 13) < 6 ? 1 : 0; px(g, x, top - 1 - b, 1, 1, C[1]); px(g, x, top - b, 1, 2 + b, C[5]); px(g, x, top + 2, 1, 1, C[4]); }
  if (lv <= PLATE) for (let i = 0; i < 16; i++) { const u = (t * (.7 + hash(i, 61)) + hash(i, 62)) % 1, x = Math.floor(x0 / 40) * 40 + i * 20 + hash(i, 63) * 14, s = surf(x, t); if (PLATE - s < 8 || !wetAt(x)) continue; const y = lerp(PLATE - 2, s + 3, u); disc(g, x, y, 1.5, C[4]); px(g, x, y - 1, 1, 1, C[5]); }   // bubbles
  if (t > K.coffee + .2 && t < K.short) for (let i = 0; i < 34; i++) { const u = i < 22 ? t - K.coffee - .2 - hash(i, 71) * .06 : ((t * 2.2 + hash(i, 70)) % 1) * .5, k = i < 22 ? 1 : .5; if (u < 0 || (i >= 22 && pour < .5)) continue; const X0 = cx + (hash(i, 72) - .5) * 330 * k * u, Y0 = lv - (120 + hash(i, 73) * 190) * k * u + 430 * u * u; if (Y0 > Math.min(lv, PLATE)) continue; const r = (i % 3) + 1; disc(g, X0, Y0, r + 1, C[1]); disc(g, X0, Y0, r, C[3]); px(g, X0 - 1, Y0 - 1, 1, 1, C[5]); }   // crown splash
  if (t > K.coffee + .6 && t < K.blast + .4) for (let n = 3; n < 11; n++) for (const o of [-24, 20]) { const u = (t * 1.6 + hash(n, o + 81)) % 1, x = kx(n) + o; if (u < .9) { const y = PLATE + 7 + (u < .5 ? 0 : ((u - .5) / .4) ** 2 * 11); px(g, x - 1, y, 3, 3 + u * 2, C[1]); px(g, x, y, 1, 2 + u * 2, C[4]); } else { px(g, x - 4, 281, 2, 2, C[3]); px(g, x + 4, 281, 2, 2, C[3]); } }
}
function raft(g, x, y) { for (let j = 0; j < 7; j++) { const w = [17, 19, 20, 19, 16, 11, 5][j]; px(g, x - w, y + j, w * 2 + 1, 1, '#6b3a0c'); if (j < 6) px(g, x - w + 1, y + j, w * 2 - 1, 1, ['#6b3a0c', '#ffe08a', '#f2b53a', '#f2b53a', '#c9731a', '#c9731a'][j]); } px(g, x - 11, y + 2, 2, 1, '#c9731a'); px(g, x + 8, y + 3, 2, 1, '#c9731a'); }   // a tortilla chip makes a fine surfboard
function bolt(g, x0, y0, x1, y1, s, w = 3) { const n = 7, P = [[x0, y0]]; for (let i = 1; i <= n; i++) P.push([lerp(x0, x1, i / n) + (i < n ? (hash(s, i) - .5) * 16 : 0), lerp(y0, y1, i / n) + (i < n ? (hash(s, i + 9) - .5) * 12 : 0)]); for (const [c, q] of [['#1d6fd1', w + 2], ['#7ff0ff', w], ['#ffffff', 1]]) for (let i = 0; i < n; i++) line(g, P[i][0] - (q >> 1), P[i][1] - (q >> 1), P[i + 1][0] - (q >> 1), P[i + 1][1] - (q >> 1), c, q); }
function shortCircuit(g, t, x0) {   // arcs on the kicks light the whole scene
  if (t < K.short || t > K.blast) return; const h = thump(t), f = Math.floor(t * 20), hot = t > K.charge, lv = h > .66 ? 2 : h > .3 ? 1 : 0;
  if (lv) { g.globalCompositeOperation = 'lighter'; const x = kx(HOME); px(g, x0, -40, 312, 560, lv > 1 ? '#0b2c40' : '#061828'); for (const [r, c] of [[150, '#06202e'], [95, '#0a3040']]) for (let j = -r; j <= r; j++) { const w = Math.round(Math.sqrt(r * r - j * j)); px(g, x - w, 280 + j, w * 2, 1, c); } g.globalCompositeOperation = 'source-over'; }
  for (let i = 0; i < 5; i++) px(g, x0 + (t * 1.4 + i / 5) % 1 * 312, 288 + (i & 1) * 4, 12, 1, '#c9fbff');   // current runs along the traces
  for (let i = 0; i < 2 + lv + (hot ? 1 : 0); i++) { const n = HOME - 2 + Math.floor(hash(i + 3, f >> 1) * 4), a = kx(n) + 10, k = hash(i, f >> 1); bolt(g, a, 297, k < .4 ? a + 64 : kx(n) + (k - .5) * 30, k < .4 ? 297 : 268, f * 7 + i, lv ? 3 : 1); for (const [r, c] of [[6, '#1d6fd1'], [4, '#7ff0ff'], [2, '#ffffff']]) disc(g, a, 297, r + (f & 1), c); }
  if (lv && f % 3) for (const s of [-1, 1]) bolt(g, kx(HOME) + s * 74, 280, kx(HOME) + s * 17, 226 + (f % 2) * 6, f * 3 + s, 3);
  for (const s of [-1, 1]) for (let i = 0; i < 4; i++) { const u = (t * .9 + i / 4) % 1; puff(g, kx(HOME) + s * 46 + Math.sin(u * 5 + i) * 5, 272 - u * 96, 2 + Math.sin(u * Math.PI) * 6 * ramp(t, K.short, K.short + 1)); }
}
const springSprite = () => sprite('spring', 19, 34, g => coil(g, 9, 2, 30, 5, 8));
const screwSprite = () => sprite('screw', 13, 18, g => { px(g, 1, 0, 11, 6, INK); px(g, 2, 1, 9, 4, '#9aa9bd'); px(g, 2, 1, 9, 1, '#ffffff'); px(g, 6, 1, 1, 3, INK); px(g, 4, 6, 5, 12, INK); for (let j = 0; j < 11; j++) px(g, 5, 6 + j, 3, 1, j & 1 ? '#5f6d84' : '#e3edf7'); });
function debris(g, t, front) {   // every kick of the blast throws up more keyboard
  let n = 0; for (const k of KICKS) { if (k < K.blast - .02 || k > K.win - .5) continue; n++; for (let j = 0; j < 7; j++) { const s = n * 10 + j, u = t - k - hash(s, 1) * .1; if (u < 0 || (j % 3 === 0) !== front) continue;
    const side = j & 1 ? 1 : -1, x = kx(HOME) + side * (30 + hash(s, 2) * 100 + (20 + hash(s, 3) * 40) * u), y = 236 - (330 + hash(s, 4) * 200) * u + 235 * u * u; if (y > 530 || y < -80) continue; const r = Math.round(side * u * (9 + hash(s, 5) * 16) + hash(s, 6) * 24);
    if (j > 4) stamp(g, turned('screw', screwSprite(), r), x, y); else if (j === 2 || j === 3) stamp(g, turned('spring', springSprite(), r), x, y); else { const L = 'QWERTYPXZ?ASDFGJKL'[Math.floor(hash(s, 7) * 18)]; stamp(g, turned('fly' + L, capSprite(L, false, DEADLED, -1, true), r), x, y); } } }
}
function blast(g, t, x) {   // a column of fire straight up: takes the H key with it
  const u = t - K.blast; if (u < 0 || t > K.win) return; const sq = clamp((K.win - t) / .15), f = Math.floor(t * 30), top = 212 - Math.min(300, u * 1700 + 20), h = thump(t);
  for (let y = 212; y > top; y--) { const d = 212 - y, w = (11 + Math.min(13, d * .16) + Math.round(Math.sin(d * .22 + f * 1.9) * 1.4) * 2 + 7 * h) * sq; for (const [q, c] of [[1.5, '#8e1f14'], [1.32, '#f0561d'], [1.05, '#ffb02e'], [.75, '#fff0a8'], [.42, '#ffffff']]) px(g, x - w * q, y, w * q * 2, 1, c); }
  for (let i = 0; i < 9; i++) { const v = (t * 3 + i / 9) % 1, s = i & 1 ? 1 : -1; puff(g, x + s * (30 + v * 16 + h * 5), 200 - v * 260, 9 * Math.sin(v * Math.PI) * sq, i % 3 ? PAL.smoke : FIRE); }
  for (const [r, c] of [[17, '#f0561d'], [13, '#ffb02e'], [9, '#fff0a8'], [6, '#ffffff']]) disc(g, x, 212, (r + h * 3) * sq, c);
}
function ring(g, x, y, r, w, c) { for (let a = 0; a < 900; a++) { const k = a / 900 * TAU; px(g, x + Math.cos(k) * r - w / 2, y + Math.sin(k) * r * .8 - w / 2, w, w, c); } }

// ---- Nib, with a one-pixel rim of LED light and a clean headlamp beam ----
const NW = 200, NH = 170, nc = [0, 1].map(() => { const c = document.createElement('canvas'); c.width = NW; c.height = NH; return c; }), ng = nc.map(c => c.getContext('2d'));
function drawNib(g, x, y, t, o, rim) {
  for (const q of [0, 1]) { ng[q].globalCompositeOperation = 'source-over'; ng[q].clearRect(0, 0, NW, NH); nib(ng[q], 100, 130, t, { ...o, lamp: q }); }
  ng[1].globalCompositeOperation = 'destination-in'; ng[1].drawImage(nc[0], 0, 0);                           // lit lamp, without the dotted beam
  ng[0].globalCompositeOperation = 'source-in'; px(ng[0], 0, 0, NW, NH, rim); const X0 = Math.round(x) - 100, Y0 = Math.round(y) - 130, d = o.dir || 1;
  if (!o.power) for (const [a, c] of [[.3, 'rgba(255,236,150,.16)'], [.17, 'rgba(255,240,170,.2)']]) { g.fillStyle = c; for (let i = 15; i < 66; i++) { const w = Math.round(3 + (i - 12) * a); g.fillRect(X0 + 100 + d * i, Y0 + 106 + Math.round(i * .1) - w, 1, w * 2); } }
  for (const [a, b] of [[-1, 0], [1, 0], [0, -1]]) g.drawImage(nc[0], X0 + a, Y0 + b); g.drawImage(nc[1], X0, Y0);
}
function acting(t, nk) {   // his pose, moment by moment
  const slam = press(Math.round(nk), t), beat = Math.floor((t + 1e-6) / BT), near = Math.max(...[-1, 1].map(s => press(Math.round(nk) + s, t))), side = beat >> 1 & 1 ? 1 : -1;
  if (t < .75 || t >= K.slam - .3) return { mood: 'wow', dir: 1, look: [0, -1], y: Math.round(slam * 1.5) };
  if (t < 1.45) return { mood: 'yuck', dir: t < 1.1 ? 1 : -1, look: [t < 1.1 ? 1 : -1, .6] };                  // looks at the mess
  if (t < DROP) return { mood: t < 2 ? 'ok' : 'wow', dir: 1, look: [0, -1] };                                   // it is still up there
  if (t < K.run) return { mood: slam > .3 ? 'wow' : 'yuck', dir: side, look: [side, -.7], y: Math.round(slam * 2) };
  if (t < K.old - .3) return { mood: 'wow', dir: 1, walk: 1, look: [1, 0], y: -Math.round(Math.abs(Math.sin(nk * TAU)) * 7) };
  if (t < K.coffee) return { mood: near > .5 ? 'wow' : t < K.old + 1.6 ? 'yuck' : 'ok', dir: t < K.old + 1.4 ? 1 : -1, look: [t < K.old + 1.4 ? 1 : -1, t > K.coffee - .5 ? -1 : .8], y: -Math.round(near * 3) };
  if (t < K.charge) return { mood: 'wow', dir: -1, look: [t < K.coffee + .6 ? 1 : -1, t < K.coffee + .6 ? -1 : 0] };
  if (t < K.win) return { mood: t < K.blast ? 'wow' : 'yuck', dir: 1, look: [0, -.4] };
  const u = t - K.win; if (t < K.refit) return u < .5 ? { mood: 'yuck', dir: 1, look: [1, -1], wave: 1 } : u < .8 ? { mood: 'ok', dir: 1, look: [1, -1] } : { mood: 'wow', dir: 1, look: [1, -1], wave: 1, y: -Math.round(Math.abs(Math.sin((u - .8) / (K.refit - K.win - .8) * TAU)) * 13) };   // sees the finger, takes a breath, roars and hops
  const flinch = [1, -1, 2, -2, 3, -3].some(s => Math.abs(t - backT(HOME + s)) < .1), s = beat & 1 ? 1 : -1; return { mood: flinch ? 'wow' : 'ok', dir: s, look: [s, -1], y: flinch ? -3 : 0 };
}
function drawKeyboard(g, t, x0) {   // g: 312 px wide window starting at world x0, y from -40
  if (!STATIC) { buildRoom(); buildStatic(); buildPile(); } g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(ROOM, -Math.round(x0 * .4), 0); g.drawImage(STATIC, -(x0 + SX), 0); g.setTransform(1, 0, 0, 1, -x0, SY);
  const lo = Math.floor((x0 - 60) / PIT) - 1, ns = [0, 1, 2, 3, 4, 5, 6].map(i => lo + i), nk = nibKey(t), nx = Math.round(kx(nk)), pw = powerK(t), f = Math.floor(t * 30), bu = t - K.blast, fire = bu > 0 && t < K.win, flying = [];
  if (fire) for (const [r, c] of [[150, '#1c1426'], [112, '#33182a'], [76, '#5a2028']]) { const q = r + Math.round(thump(t) * 14); for (let j = -q; j <= 53; j++) { const w = Math.round(Math.sqrt(q * q - j * j)); px(g, nx - w, 208 + j, w * 2, 1, c); } }   // firelight on the back wall
  for (const n of ns) keySwitch(g, n, t, press(n, t));
  g.drawImage(PILE, -SX, -SY); looseCrumbs(g, t, x0); dustBunny(g, t);
  if (bu > 0) debris(g, t, false);
  if (t > K.win && t < K.refit + .6) for (const n of ns) for (let i = 0; i < 3; i++) { const u = (t * .8 + i / 3 + hash(n, 9)) % 1; puff(g, kx(n) + Math.sin(u * 6 + n) * 4, 186 - u * 70, 5 * Math.sin(u * Math.PI) * (1 - ramp(t, K.refit, K.refit + .6))); }   // smoking stems
  for (const n of ns) { const P = capPose(n, t); if (!P) continue; const [C, li] = led(n, t), L = KEYS[(n + 10) % 10], s = capSprite(L, n === HOME, C, li), y = CAPT + Math.round(press(n, t) * TRAVEL + P[0]); if (P[2]) flying.push([turned('c' + L + li, s, P[2]), kx(n) + P[1], y + 30]); else g.drawImage(s, kx(n) - 39, y); }
  for (const n of ns) { const u = t - backT(n); if (n !== HOME && u > 0 && u < .35) for (const s of [-1, 1]) for (let i = 0; i < 2; i++) puff(g, kx(n) + s * (30 + u * 60 + i * 8), 206 - u * 20 - i * 5, 5 * (1 - u / .35), DUST); }
  slams(g, t);
  for (const n of ns) { const L = fingerLift(n, t), p = press(n, t), fall = n === HOME && t > K.slam - .28 ? capPose(HOME, t)[0] : 0; if (L < 200 || fall) finger(g, kx(n) + 2, CAPT + 2 + p * TRAVEL + (fall || -L), L < 1 && p > .9 ? 'hit' : 'up'); }
  if (t > K.charge + .3 && bu < .5) { const away = Math.max(0, bu), L = bu > 0 ? 0 : bu > -.1 ? -260 * bu : 210 - ramp(t, K.charge + .3, K.charge + 1.1) * 184 + Math.sin(t * 20) * 2; finger(g, nx + 2 + away * 130, CAPT + 2 - L - away * 620, bu > 0 ? 'burnt' : 'up'); }   // one curious poke, and it goes off
  shortCircuit(g, t, x0);
  const o = { ...acting(t, nk), power: pw }, wet = t > K.coffee + .3 && t < K.blast; let y = PLATE + 1 + (o.y || 0);
  coffee(g, t, x0); if (wet) { const s = Math.min(PLATE - 4, Math.round(surf(nx, t)) - 3); y = s + 1; raft(g, nx, s); } if (t > K.charge && t < K.blast) y -= Math.round(ramp(t, K.charge, K.blast) * 4);
  aura(g, nx, y, t, pw);
  const zap = t > K.short && t < K.charge && thump(t) > .5; if (zap) { o.look = [0, 0]; for (let i = 0; i < 10; i++) { const a = i / 10 * TAU + (f & 1) * .3; line(g, nx + Math.cos(a) * 25, y - 16 + Math.sin(a) * 22, nx + Math.cos(a) * 33, y - 16 + Math.sin(a) * 30, '#fff', 2); } }
  const C = led(Math.round(nk), t); drawNib(g, nx + (t > K.charge && t < K.win ? f & 1 : 0), y, t, o, zap ? '#c9fbff' : pw > .2 ? '#ffd45a' : C[1] < 0 ? '#7f8cab' : C[0][4]);
  if (wet) for (let i = -21; i <= 21; i++) { const s = Math.round(surf(nx + i, t)); if (s >= PLATE - 1) continue; px(g, nx + i, s + 1, 1, 1, css(PAL.coffee[5])); px(g, nx + i, s + 2, 1, 1, css(PAL.coffee[4])); px(g, nx + i, s + 3, 1, Math.min(4, Math.max(0, PLATE - s - 3)), css(PAL.coffee[2])); }   // the raft sits in the liquid
  if (wet && t > K.coffee + .6 && t < K.short - .2) for (let i = 0; i < 8; i++) { const u = (t * 2.6 + i / 8) % 1, X0 = nx + 18 + u * 26; disc(g, X0, surf(X0, t) - 26 * u * (1 - u) * (2 + hash(i, 3)), 1.5, css(PAL.coffee[5])); }   // spray behind the surfer
  blast(g, t, nx); for (const c of flying) stamp(g, ...c);
  if (bu > 0 && bu < .45) for (const k of [0, .07]) if (bu > k) ring(g, nx, 225, (bu - k) * 520, bu < .2 ? 4 : 2, k ? '#ffb02e' : '#fff8dc');
  if (bu > 0) debris(g, t, true);
  if (bu > 0 && bu < 1.8) for (let i = 0; i < 44; i++) { const u = bu - hash(i, 3) * .3; if (u < 0) continue; const X0 = nx + (hash(i, 1) - .5) * 330 * u, Y0 = 240 - hash(i, 2) * 420 * u + u * u * 300, r = 1 + i % 3; disc(g, X0, Y0, r + 1, css(PAL.coffee[0])); disc(g, X0, Y0, r, css(PAL.coffee[3])); px(g, X0 - 1, Y0 - 1, 1, 1, css(PAL.coffee[5])); }
  const v = t - K.win; if (v > .05 && v < 1.3) { const yy = lerp(-30, 128, ramp(v, .05, .5)) + (v > .5 ? Math.sin(v * 70) * 1.5 : 0) - ramp(v, .86, 1.12) * 260; finger(g, nx + 74, yy, 'burnt'); for (let i = 0; i < 4; i++) { const u = (t * 1.3 + i / 4) % 1; puff(g, nx + 74 + Math.sin(u * 7 + i) * 7, yy - 8 - u * 50, 5 * Math.sin(u * Math.PI)); }   // the finger comes back for a look
    if (v > .82) for (let i = 0; i < 4; i++) { const a = -.95 + i * .22, r = 34 + (v - .82) * 130; if (r < 90) line(g, nx + Math.cos(a) * r, y - 14 + Math.sin(a) * r, nx + Math.cos(a) * (r + 9), y - 14 + Math.sin(a) * (r + 9), '#ffffff', 2); } }
}
const KCAM = [[0, 0, 208, 1.5], [1.2, 0, 212, 1.625], [DROP - .1, 0, 206, 1.5], [DROP + .1, 0, 216, 1.125], [DROP + 2, 0, 214, 1.25], [K.run, 0, 212, 1.375], [K.run + .5, .3, 212, 1.375], [K.old - .5, .3, 212, 1.375], [K.old + .5, -.12, 212, 1.75], [K.coffee - .3, -.12, 212, 1.75], [K.coffee + .1, .1, 190, 1], [K.short - .9, 0, 200, 1.125], [K.short - .2, 0, 218, 1.375], [K.charge, 0, 220, 1.5], [K.blast - .1, 0, 214, 1.875], [K.blast + .06, 0, 190, 1], [K.win, 0, 190, 1], [K.win + .4, 0, 204, 1.25], [K.refit, 0, 206, 1.375], [K.slam - .4, 0, 206, 1.375], [30, 0, 208, 1.5]];
function kcamAt(t) { let i = 0; while (i < KCAM.length - 2 && KCAM[i + 1][0] <= t) i++; const a = KCAM[i], b = KCAM[i + 1], k = smooth((t - a[0]) / (b[0] - a[0])); return { x: kx(nibKey(t)) + lerp(a[1], b[1], k) * PIT, y: lerp(a[2], b[2], k), z: lerp(a[3], b[3], k) }; }
