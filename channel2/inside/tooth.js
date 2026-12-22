// Cross-section set: enamel, dentin, pulp, the hole and its filling. Public: drawTooth(g, t), TOOTH_NERVE.
const tooth_X = -20, tooth_Y = -20, tooth_W = 310, tooth_H = 640;               // cached world window
const tooth_RX = 46, tooth_RY = 164, tooth_RW = 179, tooth_RH = 182;            // window the hole can ever touch
const tooth_rgb = h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
const tooth_ramp = s => s.split(' ').map(tooth_rgb);
const tooth_MOUTH = tooth_ramp('#020a0a #04100f #061514 #091b1a #0d2322');
const tooth_FAR = tooth_ramp('#020a0a #061615 #0a1f1e #0d2927 #123431 #1d4a45');
const tooth_ENAMEL = tooth_ramp('#4a6886 #6f90aa #97b5c7 #bbd1d8 #d8e4e2 #edf0e6 #fbf9ee #ffffff');
const tooth_DENTIN = tooth_ramp('#6a3512 #96531a #bd7424 #da9434 #edb04a #f8c968 #ffe293 #fff3c0');
const tooth_PULP = tooth_ramp('#4a0a1c #6d1228 #8e1c35 #ae2c45 #c94259 #dd6072 #ee8590');
const tooth_DECAY = tooth_ramp('#120806 #24100a #3b1c0f #573015 #784819 #9c6824 #c08c3c');
const tooth_RESIN = tooth_ramp('#86745c #bfa985 #dcc8a2 #ecdcbc #f7edd4 #fffaea #ffffff');
// stains keep the shading of the material under them: its brightness picks the tone
const tooth_CHALK = tooth_ramp('#b9a878 #d3c598 #e9dfba #f7f1d6 #fffdf0'), tooth_DEMIN = tooth_ramp('#80571f #a87a34 #c99c52 #e2bf7c #f2dba6'), tooth_ROT = [tooth_ramp('#341808 #4a240c #653410 #7e4416 #98581e'), tooth_ramp('#54290c #723b10 #925016 #b0671e #c88030')];
const tooth_top = x => G.enamel + Math.round((.9 + Math.sin(x / 13) * .9) * ramp(Math.abs(x - 135), 54, 84));   // first enamel row in column x
const tooth_BAYER = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
const tooth_bay = (x, y) => (tooth_BAYER[(x & 3) + (y & 3) * 4] + .5) / 16;
const tooth_pick = (r, v, x, y, d = .2) => r[clamp(Math.floor(clamp(v) * (r.length - 1) + .5 + (tooth_bay(x, y) - .5) * d), 0, r.length - 1)];
function tooth_noise(x, y) {                                                     // smooth value noise, 0..1
  const i = Math.floor(x), j = Math.floor(y), u = smooth(x - i), v = smooth(y - j);
  return lerp(lerp(hash(i, j), hash(i + 1, j), u), lerp(hash(i, j + 1), hash(i + 1, j + 1), u), v);
}
function tooth_canvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
function tooth_spline(pts, step = 1) {                                           // Catmull-Rom, resampled to even steps
  const raw = [], out = [pts[0]];
  for (let i = 0; i < pts.length - 1; i++) {
    const a = pts[Math.max(0, i - 1)], b = pts[i], c = pts[i + 1], d = pts[Math.min(pts.length - 1, i + 2)];
    for (let k = 0; k < 40; k++) {
      const u = k / 40, f = n => .5 * (2 * b[n] + (c[n] - a[n]) * u + (2 * a[n] - 5 * b[n] + 4 * c[n] - d[n]) * u * u + (3 * b[n] - a[n] - 3 * c[n] + d[n]) * u * u * u);
      raw.push([f(0), f(1)]);
    }
  }
  raw.push(pts[pts.length - 1]);
  let acc = 0;
  for (let i = 1; i < raw.length; i++) { acc += Math.hypot(raw[i][0] - raw[i - 1][0], raw[i][1] - raw[i - 1][1]); if (acc >= step) { out.push(raw[i]); acc -= step; } }
  return out;
}
// main nerve fibre, deep end first; the last point sits under the hole
const TOOTH_NERVE = tooth_spline([[118, 562], [126, 530], [139, 500], [135, 474], [126, 448], [130, 424], [139, 402], [135, 380], [135, 352]], 2);
const tooth_TWIGS = [                                                            // [width, points]
  [2, [[128, 440], [112, 424], [104, 404], [109, 386], [104, 368]]],
  [2, [[134, 412], [150, 400], [158, 388], [168, 380], [170, 366]]],
  [2, [[137, 486], [160, 470], [172, 448], [170, 428], [184, 410], [186, 392]]],
  [2, [[131, 520], [104, 500], [88, 470], [90, 452]]],
  [1, [[105, 408], [90, 398], [84, 384], [87, 370]]],
  [1, [[138, 392], [124, 384], [121, 368]]],
  [1, [[137, 384], [148, 376], [151, 366]]],
  [1, [[171, 436], [158, 424], [152, 414]]],
  [1, [[184, 408], [200, 398], [203, 376]]],
  [2, [[-20, 412], [2, 420], [18, 410], [34, 416], [52, 402], [58, 384], [54, 370]]],
  [2, [[290, 424], [268, 414], [254, 420], [238, 404], [232, 386], [236, 370]]],
  [1, [[18, 410], [24, 394], [20, 374]]], [1, [[254, 420], [262, 396], [260, 374]]],
];
// each vessel runs up red, turns at the cell layer, and comes back down blue: [lumen radius, points]
const tooth_VESSELS = [
  [4.6, [[96, 620], [92, 560], [76, 520], [82, 486], [74, 456], [80, 428], [72, 404], [62, 397], [50, 406], [48, 430], [54, 456], [44, 488], [50, 526], [40, 570], [44, 620]]],
  [4.6, [[182, 620], [178, 570], [196, 530], [190, 498], [200, 468], [196, 440], [206, 414], [216, 408], [226, 418], [226, 442], [218, 470], [228, 500], [220, 540], [230, 580], [226, 620]]],
  [3, [[14, 620], [8, 560], [18, 510], [10, 470], [16, 440], [6, 428], [-6, 436], [-10, 470], [-4, 520], [-12, 620]]],
  [3, [[258, 620], [262, 560], [252, 516], [258, 476], [254, 446], [264, 432], [276, 440], [280, 480], [274, 530], [282, 620]]],
  [1.5, [[80, 430], [92, 418], [94, 396], [98, 383], [104, 396], [102, 420], [110, 446], [104, 480], [112, 520], [106, 560]]],
  [1.5, [[196, 446], [184, 432], [178, 404], [172, 392], [164, 402], [166, 426], [152, 446], [156, 478], [148, 520], [156, 560]]],
  [1.5, [[72, 404], [70, 386], [64, 382], [38, 384], [32, 396], [36, 424], [28, 446], [34, 480], [26, 520]]],
  [1.5, [[206, 414], [212, 392], [220, 385], [242, 387], [248, 398], [242, 430], [240, 460], [246, 500]]],
].map(([r, p]) => [r, tooth_spline(p)]);
let tooth_c = null;

function tooth_tube(g, pts, r, col) { for (const [x, y] of pts) disc(g, x, y, r, col); }
function tooth_mix(a, b, k) { return `rgb(${Math.round(lerp(a[0], b[0], k))},${Math.round(lerp(a[1], b[1], k))},${Math.round(lerp(a[2], b[2], k))})`; }

function tooth_far(x, y) {                                                       // the far side of the mouth, dim and cool: palate ridges, a row of upper molars, cheek
  const n = Math.floor((x + 40) / 46), u = ((x + 40) % 46 + 46) % 46 / 23 - 1, gum = 47 + 5 * Math.cos(u * Math.PI), end = 104 + hash(n, 4) * 5 - 3 * Math.cos(u * 9), w = .93 - .14 * smooth((y - gum) / 60);
  if (y < gum) return tooth_FAR[Math.abs(y - 8 - 9 * Math.sin(x / 40) - 18 * Math.round((y - 8 - 9 * Math.sin(x / 40)) / 18)) < 2 ? 2 : 1];
  if (Math.abs(u) < w && y < end - 16 * Math.pow(Math.abs(u) / w, 5)) return tooth_FAR[y < gum + 2 ? 0 : u < -w + .1 || y > end - 3 ? 5 : u < -.1 ? 4 : u > w - .25 ? 2 : 3];
  return tooth_MOUTH[y > 146 + 4 * Math.sin(x / 24) ? 3 : y > 122 + 5 * Math.sin(x / 31 + 2) ? 2 : 1];
}
function tooth_hard() {                                                          // mouth, enamel, dentin
  const cv = tooth_canvas(tooth_W, tooth_H), g = cv.getContext('2d'), im = g.createImageData(tooth_W, tooth_H), d = im.data;
  for (let j = 0; j < tooth_H; j++) for (let i = 0; i < tooth_W; i++) {
    const x = i + tooth_X, y = j + tooth_Y, o = (j * tooth_W + i) * 4;
    const top = tooth_top(x);
    const sc = ((x + 3 * Math.sin(x / 31) + 700) % 15) / 15, dej = G.dentin - 4 + Math.round(5.4 * Math.sin(Math.PI * sc));
    let c;
    if (y < top) c = tooth_far(x, y);
    else if (y < dej) {
      const k = (y - G.enamel) / 80, u = x + 6 * Math.sin(y / 19 + x / 60) + 600, n = Math.floor(u / 7), f = Math.floor(u - n * 7);
      const len = 30 + Math.floor(hash(n, 3) * 14), v = y + Math.floor(hash(n, 9) * len), s = v % len, seg = Math.floor(v / len);
      let q = .7 - .17 * k + [.06, .2, .1, .02, .02, -.1, -.3][f];              // glassy rods: lit from the left, dark seam on the right
      if (s === 0 && f < 6) q -= .16; else if (s === 1 && f < 5) q += .1;         // where one rod ends and the next begins
      q += (hash(n, seg + 40) - .5) * .1 + .07 * Math.sin((y + x * .32 + 7 * Math.sin(x / 34)) / 9);       // rod tone + growth bands
      q -= .18 * smooth((y - dej + 9) / 9);
      if (y - top < 9) q += .26 * (1 - (y - top) / 9);
      c = tooth_pick(tooth_ENAMEL, q, x, y, .12);
      if (y === top) c = tooth_ENAMEL[5]; else if (y - top < 4) c = tooth_ENAMEL[7]; else if (y - top === 4) c = tooth_ENAMEL[f === 6 ? 3 : 5];
      if (dej - y <= 2) c = dej - y === 2 ? tooth_ENAMEL[2] : tooth_ENAMEL[7];     // bright junction line
    } else {
      const k = (y - G.dentin) / 95, u = x + 7 * Math.sin(k * 5.2 + x / 60) + 700;
      const n = Math.floor(u / 7), f = Math.floor(u - n * 7), inc = (y + 4 * Math.sin(x / 22) + 2 * Math.sin(x / 9)) / 17, lay = inc - Math.floor(inc);
      let q = .66 - .2 * k + (.5 - lay) * .1 - (lay < .06 ? .1 : 0);   // incremental layers
      q += [-.34, -.06, .15, .1, .02, .02, -.08][f];
      const pore = (y + Math.floor(hash(n, 6) * 23)) % 23; if (pore < 5 && f > 2 && f < 5) q += pore < 1 || pore > 3 ? -.12 : f === 3 ? -.34 : -.2;   // an oval pore here and there
      if (k < .22 && Math.abs(f - 3.5 - (y - dej) * .16) < .5) q -= .24;           // tubules fork near the junction
      if (y - dej < 2) q = y === dej ? .04 : .2; else if (y - dej < 6) q -= .08;
      if (y > 335) q = .9 + (f === 0 ? -.2 : 0) - (y > 341 ? .16 : 0);              // pale predentin
      c = tooth_pick(tooth_DENTIN, q, x, y, .12);
    }
    d[o] = c[0]; d[o + 1] = c[1]; d[o + 2] = c[2]; d[o + 3] = 255;
  }
  g.putImageData(im, 0, 0);
  return [cv, g.getImageData(tooth_RX - tooth_X, tooth_RY - tooth_Y, tooth_RW, tooth_RH).data];
}

function tooth_soft() {                                                          // living pulp, transparent above its top edge
  const cv = tooth_canvas(tooth_W, tooth_H), g = cv.getContext('2d'), im = g.createImageData(tooth_W, tooth_H), d = im.data;
  for (let j = G.pulp - tooth_Y; j < tooth_H; j++) for (let i = 0; i < tooth_W; i++) {
    const x = i + tooth_X, y = j + tooth_Y, o = (j * tooth_W + i) * 4, deep = clamp((y - 370) / 200);
    const wx = x + 10 * tooth_noise(x / 30, y / 30), fib = Math.sin((y * 1.0 + 9 * Math.sin(wx / 19) + 20 * tooth_noise(x / 38, y / 26)) / 3.1);
    const q = .46 - .24 * deep + .26 * (tooth_noise(x / 17, y / 13) - .5) + (fib > .9 ? .1 : 0);
    const c = tooth_pick(tooth_PULP, q, x, y, .1);
    d[o] = c[0]; d[o + 1] = c[1]; d[o + 2] = c[2]; d[o + 3] = 255;
  }
  g.putImageData(im, 0, 0); g.translate(-tooth_X, -tooth_Y);
  // star-shaped tissue cells on a jittered grid
  for (let r = 0; r < 15; r++) for (let q = 0; q < 17; q++) {
    if (hash(q + 9, r + 3) < .4) continue;
    const x = Math.round(q * 19 - 16 + (r & 1) * 9 + (hash(q, r) - .5) * 9), y = Math.round(391 + r * 15 + (hash(r, q + 30) - .5) * 8), n = 3 + Math.floor(hash(q, r + 60) * 3), a0 = hash(q + 5, r) * TAU;
    for (let p = 0; p < n; p++) { const a = a0 + p * TAU / n, l = 6 + hash(p, q + r) * 4; line(g, x, y + 1, x + Math.cos(a) * l, y + 1 + Math.sin(a) * l * .7, '#6d1228'); line(g, x, y, x + Math.cos(a) * l, y + Math.sin(a) * l * .7, '#c9506a'); }
    disc(g, x, y + 1, 4, '#6d1228'); disc(g, x, y, 3.4, '#e67585'); px(g, x - 2, y - 3, 3, 1, '#ffc0c0'); px(g, x - 3, y - 2, 1, 2, '#ffc0c0');
    disc(g, x + 1, y, 1.5, '#5c1440'); px(g, x, y - 1, 1, 1, '#a04a78');
  }
  // vessels: outline, wall, lit side, lumen
  for (const [r, pts] of tooth_VESSELS) {
    const L = pts.length, blue = i => clamp((i / L - .4) / .2), at = (off, rr, a, b) => pts.forEach(([x, y], i) => disc(g, x + off, y + off, rr, tooth_mix(a, b, Math.round(blue(i) * 4) / 4)));
    const w = r > 2 ? 2 : 1, R = tooth_rgb;
    at(0, r + w + 1, R('#3a0614'), R('#160f38'));
    at(0, r + w, R('#c4243a'), R('#3a58ae'));
    if (r > 2) { at(-1, r + w - 1, R('#ff7a78'), R('#7fb0f0')); at(.6, r + w - 1, R('#e03c4c'), R('#4f79cc')); }
    at(0, r, R('#5a0a18'), R('#251a52'));
    if (r > 2) pts.forEach(([x, y], i) => { if (i % 9 < 2) { const q = pts[Math.min(L - 1, i + 2)], p = pts[Math.max(0, i - 2)], m = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1; px(g, x - (q[1] - p[1]) / m * (r + w), y + (q[0] - p[0]) / m * (r + w), 1, 1, blue(i) > .5 ? '#1d2a66' : '#7a1024'); } });
  }
  // cell-rich zone: small round cells under the top row
  for (let i = 0; i < 52; i++) { const x = Math.round(-18 + i * 6), y = 380 + Math.floor(hash(i, 71) * 9); disc(g, x, y + 1, 2.5, '#7a1730'); disc(g, x, y, 2.3, i % 3 ? '#e07c8c' : '#f2a4a6'); px(g, x - 1, y - 2, 2, 1, '#ffd0c8'); px(g, x, y, 2, 1, '#5c1848'); }
  // odontoblasts: tall cells side by side, each with a nucleus and a process reaching into its tubule
  for (let i = 0; i < 40; i++) {
    const x = -20 + i * 8 + (hash(i, 1) < .3 ? 1 : 0), h = 25 + Math.floor(hash(i, 2) * 8), y = 345 + Math.round(Math.sin(i * .9)), n = y + h - 9 - Math.floor(hash(i, 3) * 6);
    px(g, x - 1, y - 1, 9, h + 1, '#5a1030'); px(g, x + 1, y + h, 5, 2, '#5a1030');
    px(g, x, y, 7, h - 1, ['#e8788c', '#dc6a82', '#ee8794'][Math.floor(hash(i, 5) * 3)]); px(g, x + 1, y + h - 1, 5, 2, '#e8788c');
    px(g, x, y + 1, 2, h - 3, '#ffb4b8'); px(g, x + 1, y, 4, 2, '#ffd9d2'); px(g, x + 5, y + 2, 2, h - 3, '#c44c6a'); px(g, x + 2, y + h - 1, 4, 1, '#c44c6a');
    for (let k = 0; k < 3; k++) px(g, x + 2 + Math.floor(hash(i, k + 10) * 3), y + 4 + Math.floor(hash(k, i) * (h - 18)), 1, k ? 1 : 2, k ? '#ffd9d2' : '#b43c60');
    px(g, x, y, 1, 1, '#5a1030'); px(g, x + 6, y, 1, 1, '#5a1030'); disc(g, x + 3, n, 2.6, '#6a1c56'); disc(g, x + 3, n, 1.6, '#93357a'); px(g, x + 2, n - 1, 1, 1, '#e09ac8');
    px(g, x + 3, y - 5 - hash(i, 4) * 4, 1, 9, '#f2929c'); px(g, x + 4, y - 5, 1, 5, '#a85a2c');
  }
  return cv;
}

function tooth_nerve() {                                                         // twigs first, then the beaded trunk; own layer so inflammation never dulls the gold
  const cv = tooth_canvas(tooth_W, tooth_H), g = cv.getContext('2d'); g.translate(-tooth_X, -tooth_Y);
  const gold = ['#3a1a08', '#a5640f', '#e6a322', '#ffd84e', '#fff6b0'];
  const fibre = (p, w0) => {
    const wide = (i, a) => Math.max(.6, w0 * Math.min(1, .35 + (p.length - i) / 26) + (w0 > 1 && i % 14 < 9 ? .5 : 0)) + a;   // tapers to the tip, swells between nodes
    [[1, 0], [0, 1], [-.9, 2]].forEach(([a, c]) => p.forEach(([x, y], i) => { const r = wide(i, a); if (r > 0) disc(g, x, y, r, gold[c]); }));
    p.forEach(([x, y], i) => { const w = wide(i, 0); if (i % 14 === 11 && w0 > 1) px(g, x - w, y, 2 * w, 1, gold[1]); if (w > 1.6) { px(g, x - 1, y - 1, w > 2 ? 2 : 1, 1, i % 12 < 8 ? gold[3] : gold[2]); if (i % 12 === 3) px(g, x - 1, y - 1, 2, 2, gold[4]); } else px(g, x, y, 1, 1, i % 7 < 4 ? gold[3] : gold[2]); });
  };
  for (const [w, p] of tooth_TWIGS) { const s = tooth_spline(p); fibre(s, w); const e = p[p.length - 1]; for (const a of [-3, 0, 3]) { line(g, e[0], e[1], e[0] + a, e[1] - 4 - (a ? 0 : 2), gold[2]); px(g, e[0] + a, e[1] - 5 - (a ? 0 : 2), 1, 1, gold[4]); } }
  const main = tooth_spline(TOOTH_NERVE);
  fibre(main, 3);
  for (const [a, b] of [[-6, 354], [6, 355], [-3, 350], [3, 350], [0, 348]]) { line(g, 135, 356, 135 + a, b, gold[2]); px(g, 135 + a, b, 1, 2, gold[3]); px(g, 135 + a, b - 1, 1, 1, gold[4]); }   // free endings under the hole
  return cv;
}

function tooth_build() {
  const [hard, base] = tooth_hard(), work = tooth_canvas(tooth_W, tooth_H), patch = tooth_canvas(tooth_RW, tooth_RH), tint = tooth_canvas(tooth_W, tooth_H);
  const tg = tint.getContext('2d');
  for (let y = 336; y < 470; y++) for (let x = 20; x < 250; x++) {                // stepped, dithered glow around the pulp horn
    const v = 1 - Math.hypot((x - 135) / 104, (y - 348) / 112), q = Math.floor(clamp(v * 1.3) * 5 + .5 + (tooth_bay(x, y) - .5) * .3) / 5;
    if (q > 0) px(tg, x - tooth_X, y - tooth_Y, 1, 1, `rgba(${y < 380 ? 255 : 226},${y < 380 ? 26 : 8},24,${(q * .62).toFixed(2)})`);
  }
  // blood cell sprites: [big, small] x 4 steps from oxygen-rich red to dark
  const cells = [2.5, 1.2].map(r => [0, 1, 2, 3].map(k => { const c = tooth_canvas(7, 7), g = c.getContext('2d'), m = (a, b) => tooth_mix(tooth_rgb(a), tooth_rgb(b), k / 3); disc(g, 3, 3, r, m('#8e0f1c', '#4a1240')); if (r > 2) { px(g, 1, 2, 4, 2, m('#e8343a', '#96285a')); px(g, 2, 1, 3, 4, m('#e8343a', '#96285a')); px(g, 2, 1, 2, 1, m('#ff8a78', '#cc6c9c')); px(g, 1, 2, 1, 1, m('#ff8a78', '#cc6c9c')); px(g, 3, 3, 1, 1, m('#a01624', '#5c1642')); } else { px(g, 2, 3, 2, 1, m('#f04a48', '#a23466')); px(g, 3, 2, 1, 1, m('#ff9a88', '#cc6c9c')); } return c; }));
  const N = tooth_RW * tooth_RH, low = new Float32Array(N), dark = new Float32Array(N), ws = new Float32Array(N);
  for (let j = 0, p = 0; j < tooth_RH; j++) for (let i = 0; i < tooth_RW; i++, p++) {
    const x = i + tooth_RX, y = j + tooth_RY;
    low[p] = tooth_noise(x / 7, y / 7); dark[p] = .36 + .3 * tooth_noise(x / 46, y / 34) - .3 * clamp((y - 170) / 130);
    ws[p] = Math.sqrt(((x - 135) / 34) ** 2 + ((y - 170) / 25) ** 2) + (low[p] - .5) * .35 + (tooth_bay(x, y) - .5) * .06;   // white-spot order: smaller turns chalky first
  }
  tooth_c = { hard, base, soft: tooth_soft(), nerve: tooth_nerve(), tint, work, patch, cells, low, dark, ws, key: '' };
}

// core's hole jumps from a cone to a full-width slot when it reaches the dentin; ease that over the next 20 px of depth
function tooth_half(y, h) {
  const w = holeHalf(y, h), e = smooth((h.depth - G.dentin) / 20);
  if (h.depth < G.dentin || e >= 1 || w <= 0) return w;
  const flat = holeHalf(y, h, 0);
  return w - flat + flat * lerp(Math.sqrt(Math.max(0, 1 - (y - G.enamel) / (h.depth - G.enamel))), 1, e);
}

function tooth_walls(h) {                                                        // left and right edge of the hole on every patch row (-1 = no hole)
  const E = [[], []];
  for (let j = 0; j < tooth_RH; j++) {
    const y = j + tooth_RY, w = tooth_half(y, h);
    for (const s of [0, 1]) E[s][j] = w > 0 ? Math.max(0, Math.round(w) + Math.round((hash(Math.floor((y + s * 2) / 4), 20 + s) - .5) * 3.4 * (1 - h.clean) * Math.min(1, w / 6))) : -1;
  }
  return E;
}
function tooth_dist(E, i, j, reach) {                                            // distance from a patch pixel to the hole, 999 = far
  const dx = i + tooth_RX - G.cx, W = E[dx < 0 ? 0 : 1], ax = Math.abs(dx); let D = 1e6;
  for (let q = -reach; q <= reach; q++) { const w = W[j + q]; if (w === undefined || w < 0) continue; const a = Math.max(0, ax - w), s = a * a + q * q; if (s < D) D = s; }
  return Math.sqrt(D);
}

function tooth_patch(t) {                                                        // decay, hole and filling, as one pixel patch
  const C = tooth_c, h = hole(t), k = fillK(t), white = t < T.sugar ? 1 : ramp(t, T.acid + .2, T.enamel - .5), key = [h.depth, h.wTop, h.wMid, h.clean, k, white].join();
  if (key === C.key) return;
  C.key = key;
  const g = C.patch.getContext('2d'), im = g.createImageData(tooth_RW, tooth_RH), d = im.data, base = C.base, dirt = 1 - h.clean, E = tooth_walls(h), drilling = t >= T.drill && h.clean > 0, open = h.depth > G.enamel + 1;
  if (drilling && !C.old) C.old = tooth_walls(hole(T.drill));                    // decay stays put in the world while the drill eats it: no shimmer
  const E0 = drilling ? C.old : E, h0 = drilling ? hole(T.drill) : h;
  if (drilling) for (const s of [0, 1]) E[s] = E[s].map((w, j) => Math.max(w, E0[s][j]));
  const kk = k * 3, li = Math.min(2, Math.floor(kk)), lk = k >= 1 ? 1 : smooth(kk - li), tops = [h.depth, 278, 224, G.enamel], level = lerp(tops[li], tops[li + 1], lk);
  const put = (o, c, a = 1) => { if (a >= 1) { d[o] = c[0]; d[o + 1] = c[1]; d[o + 2] = c[2]; } else for (let q = 0; q < 3; q++) d[o + q] = lerp(d[o + q] || base[o + q], c[q], a); d[o + 3] = 255; };
  const stain = (o, r, k = 0) => put(o, r[clamp(Math.round((base[o] + base[o + 1] + base[o + 2]) / 765 * 7 - 2.4 + k), 0, 4)]);
  for (let j = 0, p = 0; j < tooth_RH; j++) for (let i = 0; i < tooth_RW; i++, p++) {
    const x = i + tooth_RX, y = j + tooth_RY, o = p * 4, dx = x - G.cx, side = dx < 0 ? 0 : 1, W = E[side], ax = Math.abs(dx);
    if (y < G.enamel) {
      if (k >= .97 && y >= 168) { const half = h.wTop - (y === 169 ? 3 : 11); if (ax <= half) put(o, tooth_RESIN[y === 168 || dx < -half * .3 ? 5 : ax > half - 3 ? 2 : 4]); }   // polished dome
      continue;
    }
    if (W[j] >= 0 && ax <= W[j]) {                                                // inside
      const e = Math.min(W[j] - ax, h.depth - y), men = y - level - (k < 1 ? (dx / h.wMid) ** 2 * -4 : 0);
      if (k > 0 && men >= 0) {
        const s = y >= 278 ? 0 : y >= 224 ? 1 : 2, seam = (y === 278 && li > 0) || (y === 224 && li > 1);
        const up = (y - tops[s + 1]) / (tops[s] - tops[s + 1]);                     // each layer is lighter on top, denser at its base
        const gl = (dx + (y - tops[s + 1]) * .55 + 200) % 200;                       // smooth paste: one soft slab of light per layer, from the upper left
        let q = .74 - up * .16 - Math.max(0, dx / h.wMid) * .14 + (gl > 166 && gl < 180 || gl > 184 && gl < 188 ? .17 : 0);
        if (seam) q = .2; else if (y === 279 || y === 225) q = .97;
        if (e < 1) q = .02; else if (e < 6) q -= .2 * (1 - e / 6) * (dx < 0 ? .5 : 1.3);
        if (men < 2 && k < 1) q = .95; else if (men < 4 && k < 1) q += .12;
        if (k >= 1 && y < 174) q = .97;
        put(o, tooth_pick(tooth_RESIN, q, x, y, .1));
      } else {                                                                   // open to the dark mouth, with loose crumbs and a shadowed wall
        const c = tooth_pick(tooth_MOUTH, C.dark[p], x, y, .1);
        put(o, c);
        const e0 = drilling ? Math.min(E0[side][j] - ax, h0.depth - y) : e;
        if (e0 >= 0 && e0 < (1 + 5 * C.low[p]) * dirt) put(o, tooth_DECAY[e0 < 1.5 || C.low[p] < .5 ? 1 : 2]);
        else if (e < 4 + 4 * C.low[p]) put(o, [20, 13, 9]);
      }
      continue;
    }
    if (white > 0 && C.ws[p] < white && y < 200) {                                // chalky white spot
      stain(o, tooth_CHALK, C.ws[p] > white - .08 ? -1 : C.low[p] > .74 ? -2 : 0);
    }
    if (!open || y > 344) continue;
    const D = tooth_dist(E0, i, j, 18), size = Math.min(1, (h.depth - G.enamel) / 30), rim0 = (3.5 + 6 * C.low[p]) * size, rim = rim0 * dirt, col = C.low[Math.min(j, 60) * tooth_RW + i];
    const halo0 = rim0 + (y >= G.dentin ? 5 + 8 * col : 4 + 3 * C.low[p]) * size, halo = halo0 * dirt;
    if (D <= rim) {
      const u = D / rim0; const n = C.low[(p + 7 * tooth_RW + 3) % C.low.length]; put(o, tooth_DECAY[D < 1.5 ? 1 : rim0 - D < 1 ? 2 : n > .7 ? 5 : n > .55 || u > .6 ? 4 : 3]);   // crumbly clusters, lit in places
    } else if (D <= halo) {
      const f = 1 - Math.max(0, D - rim0) / (halo0 - rim0), e = f + (C.low[p] - .5) * .5;
      if (e > .12) { if (y >= G.dentin - 2) stain(o, tooth_ROT[e > .55 ? 0 : 1]); else stain(o, tooth_DEMIN, e > .55 ? -1 : 0); }
    } else if (h.clean > .55 && tooth_dist(E, i, j, 4) < 3.2) {
      const D = tooth_dist(E, i, j, 4), en = y < G.dentin; put(o, D < 1.5 ? (en ? tooth_ENAMEL[7] : tooth_DENTIN[7]) : (en ? tooth_ENAMEL[6] : tooth_DENTIN[6]), D < 1.5 || Math.abs(y - 247) < 5 ? 1 : .7);
    }
  }
  g.putImageData(im, 0, 0);
}

function drawTooth(g, t) {
  if (!tooth_c) tooth_build();
  const C = tooth_c;
  tooth_patch(t);
  // pulp: static tissue + drifting blood + inflammation
  const w = C.work.getContext('2d'); w.setTransform(1, 0, 0, 1, 0, 0); w.globalAlpha = 1; w.globalCompositeOperation = 'copy'; w.drawImage(C.soft, 0, 0); w.globalCompositeOperation = 'source-over';
  const sick = t < T.sugar ? 1 : ramp(t, T.nerve - .2, T.nerve + 1) * (1 - ramp(t, T.fill, T.fill + 2.6)), beat = Math.pow(.5 + .5 * Math.sin(t * TAU * 1.4), 2);
  tooth_VESSELS.forEach(([r, pts], v) => {
    const big = r > 2, gap = big ? 5.2 : 6, L = pts.length, n = Math.floor(L / gap), sp = big ? 13 : 9;
    for (let i = 0; i < n; i++) {
      const s = Math.floor((i * L / n + t * sp) % L), p = pts[s], q = pts[Math.min(L - 1, s + 2)], a = pts[Math.max(0, s - 2)], m = Math.hypot(q[0] - a[0], q[1] - a[1]) || 1, off = big ? (hash(i, v) - .5) * (r * 2 - 2.4) : 0;
      w.drawImage(C.cells[big ? 0 : 1][Math.round(clamp((s / L - .4) / .2) * 3)], Math.round(p[0] - (q[1] - a[1]) / m * off) - 3 - tooth_X, Math.round(p[1] + (q[0] - a[0]) / m * off) - 3 - tooth_Y);
    }
  });
  if (sick > 0) { w.globalCompositeOperation = 'source-atop'; w.globalAlpha = sick * (.72 + .28 * beat); w.drawImage(C.tint, 0, 0); }
  w.globalAlpha = 1; w.globalCompositeOperation = 'source-over'; w.drawImage(C.nerve, 0, 0);
  g.save(); g.imageSmoothingEnabled = false;
  g.drawImage(C.hard, tooth_X, tooth_Y);
  g.drawImage(C.patch, tooth_RX, tooth_RY);
  g.drawImage(C.work, 0, 330 - tooth_Y, tooth_W, 290, tooth_X, 330, tooth_W, 290);
  if (sick > .1) for (let x = 78; x < 193; x++) {                                 // swelling: stretch the top tissue upward, column by column
    const up = Math.round(sick * (3.6 + 1.4 * beat) * Math.pow(Math.cos((x - 135) / 58 * Math.PI / 2), .8));
    if (up > 0) g.drawImage(C.work, x - tooth_X, 330 - tooth_Y, 1, 66, x, 330 - up, 1, 66 + up);
  }
  // the finished tooth gleams: a glint runs along the polished edge
  if (t >= T.sealed || t >= T.sugar && t < 7) {   // 7: the last healthy glint has left the frame
    const u = (t < 7 ? t - T.sugar : t - T.sealed) % 1.3 / .9, sx = lerp(10, 262, u);
    for (let q = -9; q <= 9; q++) { const x = Math.round(sx + q), y = t < 7 || Math.abs(x - 135) > 46 ? tooth_top(x) : Math.abs(x - 135) < 38 ? 168 : 169; if (u < 1) { px(g, x, y, 1, 2, '#ffffff'); } }
    if (u < 1) for (let j = 6; j < 74; j++) { px(g, sx - j * .5, G.enamel + j, j < 60 ? 4 : 3, 1, '#ffffff'); px(g, sx + 7 - j * .5, G.enamel + j, 1, 1, '#ffffff'); }   // and slides down the glassy face
    if (t >= T.sealed) { px(g, 104, 172, 24, 1, '#ffffff'); px(g, 100, 174, 9, 1, '#ffffff'); }
  }
  g.restore();
}
