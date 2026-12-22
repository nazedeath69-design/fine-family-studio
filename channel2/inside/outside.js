// OUTSIDE shots: mouth hook (0-1.4), chewing-surface macro (1.4-2.4), healthy smile (26.5-29), loop back into the hook (29-30).
// Art is baked once as id / material / brightness maps; each frame samples them through the camera and only then picks palette tones,
// dither and 1 px outlines, so pixels stay crisp at every zoom.
const drawOutside = (() => {
  // ---- palettes: [outline, dark .. light] ----
  const rgb = h => { const n = parseInt(h.slice(1), 16); return (255 << 24 | (n & 255) << 16 | (n & 0xff00) | n >> 16) >>> 0; };
  const HEX = {
    skin: ['#4a1a16', '#8a3b2a', '#b4553a', '#d6764c', '#ec9764', '#f8b681', '#ffd2a0', '#ffe6bf'],
    blush: ['#4a1a16', '#8c3430', '#bc4c42', '#dc6c56', '#f08a6c', '#f9a886', '#ffc8a0', '#ffe0ba'],
    lip: ['#470f1a', '#74182a', '#9c2438', '#c23b4a', '#dc5a60', '#ef8080', '#ffaea4', '#ffe4d8'],
    cave: ['#120308', '#120308', '#1e060e', '#300a16', '#4a1020', '#66182a', '#842438', '#a83848'],
    gum: ['#4c0f22', '#7a1c34', '#a63048', '#c84a5e', '#e06c78', '#f09294', '#ffbcb4', '#ffe8e0'],
    tongue: ['#4a0c20', '#7c1a30', '#a82a40', '#cc4050', '#e25c64', '#f28082', '#ffaaa2', '#ffe2d8'],
    tooth: ['#3c2838', '#6e5668', '#a08a94', '#c8b6b0', '#e4d8c4', '#f4ecd8', '#fffaec', '#ffffff'],
    back: ['#2c1824', '#4e3444', '#7a5f68', '#a48c88', '#c8b6a4', '#e0d4be', '#f2ead6', '#ffffff'],
    fill: ['#7d92a8', '#8ea6b8', '#b4c8d2', '#d2e2e6', '#e8f4f4', '#f8ffff', '#ffffff', '#ffffff'],
    hair: ['#12080c', '#1e0e12', '#32161a', '#4a2222', '#66322a', '#884a34', '#ae6a42', '#d89458'],
    shirt: ['#3c1c08', '#7a3c0c', '#a85c10', '#d08218', '#eca828', '#fcca48', '#ffe27c', '#fff2b8'],
    tile: ['#0e3c44', '#1a5c62', '#237076', '#2f868a', '#3f9c9c', '#58b2ae', '#7cc8c0', '#b4e4d8'],
    sky: ['#2a6a94', '#4a9cc0', '#64b4d2', '#80c8de', '#9cd8e8', '#bce8f0', '#dcf6f6', '#ffffff'],
    leaf: ['#0c2c20', '#14442c', '#1e6038', '#2e7e42', '#48a04c', '#70be5a', '#a4d870', '#d8f09c'],
    wood: ['#2c140c', '#542a16', '#783e1e', '#9c562a', '#bc7038', '#d8904c', '#eeb46c', '#ffd89c'],
    white: ['#28404c', '#587884', '#7c9ca4', '#a4bec0', '#c6dad8', '#e2f0ea', '#f8fcf6', '#ffffff'],
    red: ['#4a1018', '#7c1c24', '#a82c30', '#d04440', '#ec6654', '#fc8c70', '#ffb89c', '#ffe4d0'],
    cara: ['#2e1004', '#62260a', '#8e3e0e', '#b85c14', '#dc8020', '#f6a636', '#ffcc66', '#fff2c0'],
    cream: ['#4a2412', '#94603c', '#bc8656', '#dcae78', '#f2cf9c', '#fde6bc', '#fff4d8', '#ffffff'],
    decay: ['#0a0403', '#120604', '#220d07', '#3a180b', '#582811', '#7c3e1a', '#a4602c', '#cc8c4c'],
  };
  const MAT = Object.keys(HEX), M = {}, PAL = new Uint32Array(MAT.length * 8);
  MAT.forEach((k, i) => { M[k] = i; HEX[k].forEach((h, j) => { PAL[i * 8 + j] = rgb(h); }); });
  const BAY = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5].map(v => (v + .5) / 16 - .5);
  const DARK = rgb('#04100f');
  const tone = (m, l, b) => { let i = 1 + Math.floor((l + b * .055) * 7); return PAL[m * 8 + (i < 1 ? 1 : i > 7 ? 7 : i)]; };
  const vnoise = (x, y, s = 0) => { const a = Math.floor(x), b = Math.floor(y), u = smooth(x - a), v = smooth(y - b); return lerp(lerp(hash(a + s, b), hash(a + 1 + s, b), u), lerp(hash(a + s, b + 1), hash(a + 1 + s, b + 1), u), v); };
  const ell = (x, y, cx, cy, rx, ry) => ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2;
  const LX = -.46, LY = -.6, LZ = .655;

  // ---- baking ----
  const makeBuf = (x0, y0, w, h) => ({ x0, y0, w, h, id: new Uint8Array(w * h), mat: new Uint8Array(w * h), lum: new Float32Array(w * h), fill: new Uint8Array(w * h), n: 0 });
  function blur(a, w, h, r) {   // separable box blur
    if (r < 1) return a; const b = new Float32Array(w * h), c = new Float32Array(w * h), k = 1 / (2 * r + 1);
    for (let y = 0; y < h; y++) { let s = 0; for (let i = -r; i <= r; i++) s += a[y * w + clamp(i, 0, w - 1)]; for (let x = 0; x < w; x++) { b[y * w + x] = s * k; s += a[y * w + Math.min(w - 1, x + r + 1)] - a[y * w + Math.max(0, x - r)]; } }
    for (let x = 0; x < w; x++) { let s = 0; for (let i = -r; i <= r; i++) s += b[clamp(i, 0, h - 1) * w + x]; for (let y = 0; y < h; y++) { c[y * w + x] = s * k; s += b[Math.min(h - 1, y + r + 1) * w + x] - b[Math.max(0, y - r) * w + x]; } }
    return c;
  }
  function dist(mask, w, h) {   // distance to the nearest pixel outside the mask (two-pass 8SSED)
    const X = new Int16Array(w * h), Y = new Int16Array(w * h), F = 9999;
    for (let i = 0; i < w * h; i++) if (mask[i]) X[i] = Y[i] = F;
    const t = (i, j, dx, dy) => { const a = X[j] + dx, b = Y[j] + dy; if (a * a + b * b < X[i] * X[i] + Y[i] * Y[i]) { X[i] = a; Y[i] = b; } };
    for (let y = 1; y < h; y++) { for (let x = 1; x < w - 1; x++) { const i = y * w + x; t(i, i - 1, 1, 0); t(i, i - w, 0, 1); t(i, i - w - 1, 1, 1); t(i, i - w + 1, -1, 1); } for (let x = w - 2; x >= 0; x--) t(y * w + x, y * w + x + 1, -1, 0); }
    for (let y = h - 2; y >= 0; y--) { for (let x = w - 2; x > 0; x--) { const i = y * w + x; t(i, i + 1, -1, 0); t(i, i + w, 0, -1); t(i, i + w + 1, -1, -1); t(i, i + w - 1, 1, -1); } for (let x = 1; x < w; x++) t(y * w + x, y * w + x - 1, 1, 0); }
    const d = new Float32Array(w * h); for (let i = 0; i < w * h; i++) d[i] = Math.min(999, Math.hypot(X[i], Y[i])); return d;
  }
  // One inflated shape: inside() mask, R = bevel radius, soft = blur, bump = extra height, paint = adjust brightness, mat may be a function
  function layer(B, [bx, by, bw, bh], mat, inside, { R = 12, soft = 2, bump, paint, amb = .16, gain = .72, spec = .5, shadow = 0, clip } = {}) {
    const w = bw + 4, h = bh + 4, ox = bx - 2, oy = by - 2, m = new Uint8Array(w * h), id = ++B.n;
    for (let y = 2; y < h - 2; y++) for (let x = 2; x < w - 2; x++) m[y * w + x] = inside(x + ox, y + oy) ? 1 : 0;
    const d = dist(m, w, h); let H = new Float32Array(w * h);
    for (let i = 0; i < w * h; i++) { const k = Math.min(1, d[i] / R); H[i] = R * Math.sqrt(1 - (1 - k) * (1 - k)); }
    H = blur(blur(H, w, h, soft), w, h, soft);
    if (bump) for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) H[y * w + x] += bump(x + ox, y + oy, d[y * w + x]);
    const at = (X, Y) => X < B.x0 || Y < B.y0 || X >= B.x0 + B.w || Y >= B.y0 + B.h ? -1 : (Y - B.y0) * B.w + X - B.x0;
    if (shadow) { const s = blur(blur(Float32Array.from(m), w, h, 3), w, h, 3); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const X = x + ox + 4, Y = y + oy + 6, j = at(X, Y); if (j >= 0 && (!clip || clip(X, Y))) B.lum[j] *= 1 - shadow * s[y * w + x]; } }
    for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) {
      const i = y * w + x; if (!m[i]) continue; const X = x + ox, Y = y + oy, j = at(X, Y); if (j < 0 || (clip && !clip(X, Y))) continue;
      const nx = (H[i - 1] - H[i + 1]) / 2, ny = (H[i - w] - H[i + w]) / 2, q = 1 / Math.sqrt(nx * nx + ny * ny + 1), nl = (nx * LX + ny * LY + LZ) * q;
      const hz = Math.max(0, (nx * -.27 + ny * -.35 + .9) * q); let l = amb + gain * Math.max(0, nl) + spec * Math.pow(hz, 60) * (nl > .8 ? 1 : 0) * .4;
      if (paint) l = paint(X, Y, l, d[i]);
      B.id[j] = id; B.mat[j] = typeof mat === 'function' ? mat(X, Y) : mat; B.lum[j] = l;
    }
  }

  // ---- the mouth and face (world px = hook frame px) ----
  const MX = 135, mu = x => (x - MX) / 131;
  const topE = x => { const u = mu(x); return 127 - 25 * u * u + 3 * Math.exp(-u * u * 60); };
  const botE = x => { const u = Math.min(1, Math.abs(mu(x))); return 102 + 292 * Math.pow(1 - Math.pow(u, 2.7), .68); };
  const inMouth = (x, y) => Math.abs(mu(x)) < 1 && y > topE(x) && y < botE(x);
  const HIT = { x: 128, y: 268 };   // where the candy lands
  const TC = { x: 126, y: 284 };    // middle of the molar's chewing surface
  const molarIn = (x, y) => {
    const dx = x - 126; if (y < 284) { let top = 999; for (const [cx, cy, r, k] of [[92, 268, 21, 1.2], [122, 263, 21, 1.1], [154, 267, 23, 1.15]]) if (Math.abs(x - cx) < r) top = Math.min(top, cy - Math.sqrt(1 - ((x - cx) / r) ** 2) * r / k); return y > top && Math.abs(dx) < 55; }
    const w = 56 + 3 * Math.sin((y - 284) / 22) - Math.max(0, y - 318) * .2; return Math.abs(dx) < w && y < 376 - 5 * Math.cos(dx / 9);
  };
  const occ = (x, y) => ell(x, y, TC.x, TC.y + 2, 47, 21);
  function toothBump(cx, w, seed) { return (x, y, d) => 1.2 * Math.sin((x - cx) / w * 9 + seed) * smooth(d / 10) + (vnoise(x / 3, y / 14, seed) - .5) * .9; }

  function bakeFace() {
    const B = makeBuf(-185, -440, 640, 1240);
    const hd = (x, y) => y < 60 ? ell(x, y, MX, 60, 212, 268) < 1 : Math.pow(Math.abs(x - MX) / 212, 2.5) + Math.pow((y - 60) / 456, 2.9) < 1;
    const pore = (x, y) => (hash(x >> 1, y >> 1) > .975 ? -.05 : 0) + (vnoise(x / 26, y / 26, 3) - .5) * .05;
    // neck, shirt
    layer(B, [30, 420, 210, 260], M.skin, (x, y) => Math.abs(x - MX) < 74 + Math.max(0, y - 560) * .25, { R: 40, soft: 5, paint: (x, y, l) => l * .72 + pore(x, y) });
    layer(B, [-185, 550, 640, 250], M.shirt, (x, y) => y > 580 + ((x - MX) / 90) ** 2 * 6 - (Math.abs(x - MX) < 84 ? 0 : 16) && y > 566 + Math.max(0, Math.abs(x - MX) - 190) * .4 && ell(x, y, MX, 556, 84, 46) > 1, { R: 24, soft: 5, shadow: .3, bump: (x, y) => 3 * Math.sin(x / 19 + Math.sin(y / 23) * 2), paint: (x, y, l) => l + ((x + y) % 4 === 0 ? -.05 : 0) - (ell(x, y, MX, 556, 95, 57) < 1 ? .16 : 0) });
    const strand = (x, y) => { const q = (x - MX - 40 * Math.sin(y / 130)) / (1 + (y + 260) / 500); return 9 * vnoise(q / 9 + 40, y / 80) + 4 * vnoise(q / 3.2 + 90, y / 50); };
    // hair behind the head, ears
    layer(B, [-140, -300, 550, 500], M.hair, (x, y) => ell(x, y, MX, -20, 232, 214) < 1 && y < 96 + 14 * Math.sin(x / 6), { R: 50, soft: 4, bump: strand });
    for (const s of [-1, 1]) layer(B, [MX + s * 218 - 38, 20, 76, 110], M.blush, (x, y) => ell(x, y, MX + s * 212, 72, 30, 46) < 1, { R: 14, bump: (x, y) => -9 * Math.exp(-ell(x, y, MX + s * 214, 74, 12, 26) * 1.4) });
    // head
    const nose = (x, y) => 15 * Math.exp(-ell(x, y, MX, 14, 27, 21) * 1.1) + 8 * (Math.exp(-ell(x, y, MX - 30, 24, 13, 11)) + Math.exp(-ell(x, y, MX + 30, 24, 13, 11))) + 7 * Math.exp(-ell(x, y, MX, -45, 13, 60));
    const cheek = (x, y) => Math.max(...[-1, 1].map(s => Math.exp(-ell(x, y, MX + s * 150, 78, 56, 50))));
    layer(B, [-85, -215, 440, 750], (x, y) => cheek(x, y) + (BAY[(y & 3) * 4 + (x & 3)]) * .3 > .5 ? M.blush : M.skin, hd, {
      R: 105, soft: 9, shadow: .45, gain: .7, amb: .13, spec: .25,
      bump: (x, y) => nose(x, y) + 20 * cheek(x, y) - 2.5 * Math.exp(-ell(x, y, MX, 56, 8, 16)) + 14 * Math.exp(-ell(x, y, MX, 492, 46, 26)) - 7 * Math.exp(-ell(x, y, MX, 446, 90, 10)),
      paint: (x, y, l) => { l += pore(x, y); for (const s of [-1, 1]) if (ell(x, y, MX + s * 15, 34 - Math.abs(x - MX - s * 15) * .2, 8, 3.6) < 1) l = y < 33 ? .04 : .16; for (let i = 0; i < 16; i++) { const s = i & 1 ? 1 : -1; if (ell(x, y, MX + s * (104 + hash(i, 1) * 80), 28 + hash(i, 2) * 34, 2.6, 2.1) < 1) l -= .2; } return l; }
    });
    // fringe
    layer(B, [-125, -290, 520, 310], M.hair, (x, y) => ell(x, y, MX, -20, 238, 220) < 1 + (() => { const q = Math.atan2(x - MX, -20 - y) / .27 + 9.3, f = q - Math.floor(q); return .13 * Math.pow(f, 1.4) * (f < .9 ? 1 : (1 - f) / .1); })() && y < (() => { const q = (x + 108) / 61, f = q - Math.floor(q); return -166 + 46 * Math.pow(f, 1.5) * (f < .86 ? 1 : (1 - f) / .14) + Math.max(0, Math.abs(x - MX) - 128) ** 2 * .024; })(), { R: 34, soft: 3, shadow: .4, bump: strand, paint: (x, y, l) => l + .2 * Math.exp(-(((y + 214 - ((x - MX) / 60) ** 2 * 8 - 5 * Math.sin(x / 5)) / 9) ** 2)) });
    // happy closed eyes, brows
    for (const s of [-1, 1]) {
      const ex = MX + s * 88, arc = (x, y, cy, ry, th) => Math.abs(y - (cy - ry * Math.sqrt(Math.max(0, 1 - ((x - ex) / 44) ** 2)))) < th * (1.15 - Math.abs(x - ex) / 60);
      layer(B, [ex - 60, -100, 120, 70], M.hair, (x, y) => (Math.abs(x - ex) < 42 && arc(x, y, -42, 28, 6.5)) || (() => { for (const q of [30, 38, 45]) { const lx = ex + s * q, k = (x - lx) * s; if (k >= -2 && k < 12 && Math.abs(y - (-52 + (q - 30) * .9 - k * .55)) < 2.4 - k * .1) return true; } return false; })(), { R: 5, soft: 1, amb: .02, gain: .45 });
      layer(B, [ex - 50, -138, 100, 40], M.hair, (x, y) => { const k = (x - ex) * s / 44; return Math.abs(k) < 1 && Math.abs(y - (-124 + 14 * k * k + 3 * k)) < 7 * Math.sqrt(1 - k * k) + 1; }, { R: 7, soft: 1, bump: (x, y) => Math.sin(x * .8 + y * s) * .5 });
    }
    // lips: ring around the opening
    const outT = x => { const u = mu(x) * .925; return 127 - 27 * u * u - 45 * Math.pow(Math.max(0, 1 - u * u), .8) + 9 * Math.exp(-u * u * 40); };
    const outB = x => { const u = Math.min(1, Math.abs(mu(x)) * .925); return 102 + 336 * Math.pow(1 - Math.pow(u, 2.9), .62); };
    layer(B, [-10, 60, 290, 400], M.lip, (x, y) => Math.abs(mu(x)) * .925 < 1 && y > outT(x) && y < outB(x) && !inMouth(x, y), {
      R: 19, soft: 3, shadow: .35, amb: .1, gain: .76, spec: 1,
      bump: (x, y) => { const a = Math.atan2(y - 230, (x - MX) * 1.3); return .9 * Math.sin(a * 62 + 2 * vnoise(x / 9, y / 9)) + 1.5 * vnoise(a * 24, 0, 5); },
      paint: (x, y, l) => { return l + (y > 300 ? .22 * Math.exp(-ell(x, y, MX - 38, 408, 52, 9)) : 0); }
    });
    // ---- inside of the mouth ----
    const ins = { clip: inMouth };
    layer(B, [2, 100, 268, 310], M.cave, inMouth, { R: 1, amb: 0, gain: 0, spec: 0, paint: (x, y) => { const e = Math.sqrt(ell(x, y, MX, 215, 128, 120)); const arch = Math.sqrt(ell(x, y, MX, 222, 62, 66)); return .13 + .55 * clamp(e - .45) + (arch > .92 && arch < 1.12 ? .16 : 0) + (arch > 1.3 && arch < 1.42 ? .09 : 0) + (vnoise(x / 6, y / 6) - .5) * .1 - (arch < .92 ? .1 : 0); } });
    layer(B, [115, 150, 40, 80], M.gum, (x, y) => { const k = (y - 160) / 50; return k > 0 && k < 1 && Math.abs(x - MX) < (k < .62 ? 4.5 : 4.5 + 5 * Math.sin((k - .62) / .38 * 2.6)) && ell(x, Math.max(y, 203), MX, 203, 11, 9) < 1; }, { ...ins, R: 8, amb: .02, gain: .6 });
    // upper gum and teeth
    layer(B, [2, 95, 268, 70], M.gum, (x, y) => y < topE(x) + 13 + 8 * mu(x) ** 2 + 3 * Math.abs(Math.sin((x - MX) / 30 * Math.PI / 1.13)), { ...ins, R: 9, shadow: .3, amb: .06, bump: (x, y) => vnoise(x / 3, y / 3) });
    for (const [cx, w, h] of [[-121, 16, 25], [121, 16, 25], [-103, 24, 32], [103, 24, 32], [-78, 29, 38], [78, 29, 38], [-49, 30, 43], [49, 30, 43], [-17.5, 35, 49], [17.5, 35, 49]]) {
      const x0 = MX + cx, y0 = topE(x0) + 6 + 5 * mu(x0) ** 2;
      layer(B, [Math.floor(x0 - w / 2 - 1), Math.floor(y0), w + 3, h + 4], M.tooth, (x, y) => { const k = (y - y0) / h, u = Math.abs(x - x0) / (w / 2 * (.9 + .1 * Math.sin(k * 2.4))); return k > 0 && k < 1 && Math.pow(u, 4) + Math.pow(Math.max(0, (k - .62) / .38), 3.2) < 1 && u ** 2 * .1 < k; },
        { ...ins, R: 9, soft: 2, shadow: .42, amb: .17, gain: .72, bump: toothBump(x0, w, cx), paint: (x, y, l) => { const k = (y - y0) / h; return l - .24 * Math.max(0, .4 - k) - .1 * smooth((Math.abs(cx) - 30) / 80) - (k > .88 ? .06 : 0); } });
    }
    // tongue
    layer(B, [10, 212, 250, 190], M.tongue, (x, y) => { const u = (x - 142) / 98; return Math.abs(u) < 1 && y > 312 - 88 * Math.sqrt(1 - Math.pow(Math.abs(u), 2.6)) + 7 * Math.exp(-u * u * 60); }, {
      ...ins, R: 46, soft: 6, shadow: .5, amb: .08, gain: .78, spec: .7, bump: (x, y, d) => -9 * Math.exp(-(((x - 142 - 4 * Math.sin(y / 18)) / 6) ** 2)) * smooth(d / 14),
      paint: (x, y, l, d) => { const r = y >> 2, c = (x + (r & 1) * 3) / 6, fx = c - Math.floor(c), n = hash(Math.floor(c), r); return l + (d > 5 && n > .25 ? (y & 3) === 0 && fx < .5 ? .09 : (y & 3) === 2 && fx < .6 ? -.08 : 0 : 0); }
    });
    // lower gum, neighbours, molar
    const gumT = x => 344 - 46 * Math.pow(Math.abs(mu(x)), 2) - 5 * Math.cos((x - 126) / 9);
    const gumP = (x, y, l) => l + (hash(x >> 1, y >> 1) > .9 ? .09 : 0) - (hash(x >> 1, y >> 1) < .07 ? .08 : 0) - (Math.abs(Math.sin(x / 11 + 2.4 * vnoise(x / 8, y / 8, 7))) < .06 && y > 372 ? .1 : 0);
    layer(B, [2, 280, 268, 130], M.gum, (x, y) => y > gumT(x), { ...ins, R: 16, soft: 2, shadow: .45, amb: .08, bump: (x, y) => 5 * Math.cos((x - 126) / 9) * .5 + vnoise(x / 4, y / 4), paint: gumP });
    for (const [cx, w, y0, y1] of [[14, 32, 250, 330], [254, 30, 250, 330], [46, 48, 268, 352], [218, 58, 266, 354]])
      layer(B, [cx - w / 2 - 3 | 0, y0 - 6, w + 7, y1 - y0 + 10], M.tooth, (x, y) => { const u = (x - cx) / (w / 2), k = (y - y0) / (y1 - y0); return Math.abs(u) < 1 - .16 * Math.max(0, k - .4) && y > y0 + 9 * Math.pow(Math.abs(u), 6) - 4 * Math.abs(Math.sin(u * 2.6)) && y < y1 - 5 * Math.cos(u * 3); }, {
        ...ins, R: 14, soft: 2, shadow: .5, amb: .1, gain: .68, bump: (x, y, d) => toothBump(cx, w, cx)(x, y, d) - 6 * Math.exp(-ell(x, y, cx, y0 + 12, w * .36, 7) * 1.1), paint: (x, y, l, d) => { const e = ell(x, y, cx, y0 + 12, w * .36, 7); return l - (e < 1.6 ? .1 : 0) - (Math.abs(y - y0 - 12 - 2 * Math.sin(x / 4)) < .8 && e < 1 ? .28 : 0) - .1 * smooth((y - y1 + 22) / 22); }
      });
    const cusps = [[90, 277, 20, 11], [122, 271, 19, 9], [158, 276, 21, 11], [99, 301, 25, 12], [151, 301, 26, 12]];
    layer(B, [66, 238, 122, 144], M.tooth, molarIn, {
      ...ins, R: 24, soft: 3, shadow: .6, amb: .12, gain: .74, spec: .9,
      bump: (x, y, d) => { let c = 0; for (const [cx, cy, rx, ry] of cusps) c = Math.max(c, 1 - ell(x, y, cx, cy, rx, ry)); const o = occ(x, y); return (o < 1.5 ? 13 * smooth(c * 1.25) * smooth((1.5 - o) * 2) - 7 * smooth((1.35 - o) * 1.5) : 0) + toothBump(126, 110, 2)(x, y, d) - 4 * Math.exp(-(((x - 127 - (y - 320) * .05) / 6) ** 2)) * smooth((y - 305) / 14) * smooth((362 - y) / 30); },
      paint: (x, y, l) => {
        const o = occ(x, y); let c = 0; for (const [cx, cy, rx, ry] of cusps) c = Math.max(c, 1 - ell(x, y, cx, cy, rx, ry));
        if (o < 1 && c < .12) l -= .3 * (1 - c / .12);                                                                      // fissures
        if (y > 312) l -= .16 * smooth((y - 344) / 24); if (x > 160) l -= .1 * smooth((x - 160) / 20);
        if (y > 314 && y < 350 && Math.abs(x - 87 - (y - 314) * .06) < 4 - Math.abs(y - 332) / 7) l = 1;                       // window highlight
        if (y > 316 && y < 334 && Math.abs(x - 96) < 1) l = 1; return l;
      }
    });
    const nm = B.n;   // filling: a neat inlay following the fissures
    for (let y = 268; y < 308; y++) for (let x = 78; x < 176; x++) { const i = (y - B.y0) * B.w + x - B.x0; if (B.id[i] !== nm) continue; const wob = 1.6 * Math.sin(x / 5); const s = Math.abs(y - 288 - wob) < 6.5 * Math.sqrt(Math.max(0, 1 - ((x - 126) / 31) ** 2)) + 1.5 && Math.abs(x - 126) < 31 || Math.abs(x - 126 - Math.sin(y / 3)) < 7 && Math.abs(y - 288) < 13; if (s) B.fill[i] = 1; }
    for (let y = 269; y < 307; y++) for (let x = 79; x < 175; x++) { const i = (y - B.y0) * B.w + x - B.x0; if (B.fill[i] && !(B.fill[i - 1] && B.fill[i + 1] && B.fill[i - B.w] && B.fill[i + B.w])) B.fill[i] = 2; }
    const collar = x => { for (const [c, w, y] of [[126, 60, 364], [46, 27, 343], [218, 31, 345]]) if (Math.abs(x - c) < w) return y - 20 * Math.pow(Math.abs(x - c) / w, 3); return 340 - 6 * Math.abs(Math.sin(x / 9)); };
    layer(B, [2, 300, 268, 110], M.gum, (x, y) => y > collar(x), { ...ins, R: 11, soft: 2, shadow: .3, amb: .1, gain: .74, bump: (x, y) => 1.4 * vnoise(x / 4, y / 4), paint: gumP });
    // shade the mouth towards the back and under the upper lip
    for (let y = 100; y < 410; y++) for (let x = 2; x < 270; x++) if (inMouth(x, y)) { const i = (y - B.y0) * B.w + x - B.x0; B.lum[i] *= (1 - .45 * Math.exp(-(y - topE(x)) / 7)) * (1 - .3 * Math.exp(-(botE(x) - y) / 7)) * (1 - .4 * smooth((Math.abs(mu(x)) - .72) / .3)); }
    return B;
  }

  function bakeRoom() {   // a sunny bathroom, seen past the face
    const B = makeBuf(-200, -260, 670, 1000);
    layer(B, [-200, -260, 670, 1000], M.tile, () => true, { R: 1, amb: .5, gain: 0, spec: 0, paint: (x, y) => { const tx = Math.floor((x + 200) / 34), ty = Math.floor((y + 260) / 34), u = (x + 200) % 34, v = (y + 260) % 34; const s = .36 + hash(tx, ty) * .1 + .16 * (1 - (y + 260) / 900) + .12 * Math.exp(-(((x - 20 + y * .35) / 90) ** 2)); return u < 2 || v < 2 ? s - .22 : u === 2 || v === 2 ? s + .16 : u > 31 || v > 31 ? s - .07 : s + (u > 5 && u < 9 && v > 5 && v < 13 ? .13 : 0); } });
    const box = (x0, y0, w, h) => [[x0, y0, w, h], (x, y) => x >= x0 && x < x0 + w && y >= y0 && y < y0 + h];
    let q = box(-150, -60, 152, 190); layer(B, q[0], M.white, q[1], { R: 7, soft: 1, shadow: .4 });
    q = box(-138, -48, 128, 166); layer(B, q[0], M.sky, q[1], { R: 2, amb: .35, gain: .3, spec: 0, paint: (x, y, l) => { const c = vnoise(x / 22, y / 9, 4); return (c > .6 ? .95 : l - .1 + (y + 60) / 420); } });
    layer(B, [-138, 40, 128, 78], M.leaf, (x, y) => y > 78 - 22 * Math.abs(Math.sin(x / 21)) - 6 * vnoise(x / 4, y / 4), { R: 14, soft: 2, bump: (x, y) => 5 * vnoise(x / 5, y / 5), clip: (x, y) => q[1](x, y) });
    let z = box(-77, -48, 6, 166); layer(B, z[0], M.white, z[1], { R: 3, soft: 1, shadow: .2 }); z = box(-138, 26, 128, 6); layer(B, z[0], M.white, z[1], { R: 3, soft: 1, shadow: .2 });
    // shelf with cup, brushes and a plant
    z = box(268, 178, 190, 13); layer(B, z[0], M.wood, z[1], { R: 5, soft: 1, shadow: .5, bump: (x, y) => Math.sin(y * 1.7 + Math.sin(x / 17)) * .5 });
    for (const [bx, k, m] of [[326, -.16, M.red], [346, .14, M.sky]]) {
      layer(B, [bx - 30, 52, 70, 90], m, (x, y) => y > 74 && y < 140 && Math.abs(x - bx - (y - 140) * -k) < 4, { R: 4, soft: 1, shadow: .25 });
      layer(B, [bx - 30, 40, 70, 40], M.white, (x, y) => { const c = bx + (140 - y) * k; return y > 48 && y < 74 && x > c - 6 && x < c + 12; }, { R: 4, soft: 1, bump: (x, y) => (y & 3) < 2 ? .8 : 0 });
    }
    layer(B, [306, 118, 60, 61], M.shirt, (x, y) => y > 122 && y < 178 && Math.abs(x - 336) < 25 - (y - 122) * .08, { R: 20, soft: 2, shadow: .4, paint: (x, y, l) => l - (y > 140 && y < 146 || y > 150 && y < 153 ? .25 : 0) });
    layer(B, [378, 142, 60, 37], M.red, (x, y) => y > 146 && y < 178 && Math.abs(x - 407) < 24 - (y - 146) * .3, { R: 16, soft: 2, shadow: .4 });
    for (let i = 0; i < 11; i++) { const a = -Math.PI * (.08 + .84 * i / 10), r = 34 + hash(i, 4) * 26, tx = 407 + Math.cos(a) * r, ty = 146 + Math.sin(a) * r * 1.2; layer(B, [355, 60, 110, 90], M.leaf, (x, y) => { const k = ((x - 407) * (tx - 407) + (y - 146) * (ty - 146)) / ((tx - 407) ** 2 + (ty - 146) ** 2); if (k < 0 || k > 1) return false; return Math.hypot(x - 407 - (tx - 407) * k, y - 146 - (ty - 146) * k) < 1 + 8 * Math.sin(Math.PI * k ** 1.4); }, { R: 6, soft: 1, shadow: .15, amb: .08 + hash(i, 8) * .1 }); }
    // towel on a rail
    z = box(268, 290, 190, 7); layer(B, z[0], M.white, z[1], { R: 4, soft: 1, shadow: .3 });
    layer(B, [300, 284, 120, 200], M.red, (x, y) => x > 306 && x < 412 && y > 286 && y < 460 + (x & 4 ? 6 : 0), { R: 10, soft: 2, shadow: .45, bump: (x, y) => 4 * Math.sin(x / 9 + Math.sin(y / 40)), paint: (x, y, l) => l - ((x + (y & 2)) % 4 === 0 ? .06 : 0) + (y > 420 && y < 428 || y > 434 && y < 438 ? .28 : 0) });
    return B;
  }

  // ---- screen output ----
  let cv, cx2, img, out, sid, face, room;
  const setup = () => { if (cv) return; cv = document.createElement('canvas'); cv.width = PW; cv.height = PH; cx2 = cv.getContext('2d'); img = cx2.createImageData(PW, PH); out = new Uint32Array(img.data.buffer); sid = new Uint8Array(PW * PH); };
  const flush = g => { cx2.putImageData(img, 0, 0); g.drawImage(cv, 0, 0); };
  function sample(B, cx, cy, z, smile, jaw, jig, fillOn, over) {   // jaw = how far the mouth has relaxed from wide open; draw buffer B through the camera; over = keep what is there where B is empty
    const X = new Int32Array(PW), S = new Float32Array(PW), J = new Float32Array(PW), avg = z < .8, o1 = Math.max(1, Math.round(.5 / z));
    for (let x = 0; x < PW; x++) { const w = cx + (x - 135) / z; X[x] = Math.floor(w + 1e-6) - B.x0; const u = (w - MX) / 131; S[x] = smile * Math.min(1.5, u * u) - smile * .25; J[x] = jig * Math.sin((w - HIT.x) / 26) * Math.exp(-(((w - HIT.x) / 90) ** 2)); }
    for (let y = 0; y < PH; y++) {
      const wy = cy + (y - 240) / z, wj = wy + jaw * clamp(wy - JAW, 0, 390 / (1 + jaw)), fs = Math.exp(-(((wy - 190) / 230) ** 2)), fj = Math.exp(-(((wy - 300) / 80) ** 2));
      for (let x = 0; x < PW; x++) {
        const p = y * PW + x, bx = X[x], by = Math.floor(wj + S[x] * fs + J[x] * fj + 1e-6) - B.y0;
        if (bx < 0 || by < 0 || bx >= B.w || by >= B.h) { sid[p] = 0; if (!over) out[p] = DARK; continue; }
        const i = by * B.w + bx, id = B.id[i]; sid[p] = id; if (!id) continue;
        let l = B.lum[i], m = B.mat[i], b = BAY[(y & 3) * 4 + (x & 3)];
        if (avg && bx + o1 < B.w && by + o1 < B.h) l = (l + B.lum[i + o1] + B.lum[i + o1 * B.w] + B.lum[i + o1 * B.w + o1]) / 4;
        const f = B.fill[i]; if (f && b + .5 < fillOn) { m = M.fill; l = f === 2 ? .02 : l * .5 + .42; }
        out[p] = tone(m, l, b);
      }
    }
    for (let y = 0; y < PH - 1; y++) for (let x = 0; x < PW - 1; x++) {   // 1 px outline on the upper of two touching shapes
      const p = y * PW + x, a = sid[p], r = sid[p + 1], d = sid[p + PW];
      if (a !== r) mark(B, a > r ? p : p + 1); if (a !== d) mark(B, a > d ? p : p + PW);
    }
  }
  const JAW = 112;   // everything below this height folds up when the jaw relaxes
  const idMat = new WeakMap();
  function mark(B, p) { let t = idMat.get(B); if (!t) { t = new Uint8Array(256); for (let i = 0; i < B.id.length; i++) t[B.id[i]] = B.mat[i]; idMat.set(B, t); } if (sid[p]) out[p] = PAL[t[sid[p]] * 8]; }
  const put = (x, y, c) => { if (x >= 0 && y >= 0 && x < PW && y < PH) out[y * PW + x] = c; };

  // ---- the candy: butterscotch swirl, pixel-shaded ----
  const SEED = [[0, .55], [-.62, .1], [.6, .15], [-.25, -.5], [.4, -.6], [.02, -.02]];   // break pattern
  const PC = new Uint8Array(129 * 129), PE = new Float32Array(129 * 129);   // which piece each candy point breaks into, and how near its crack is
  for (let y = 0; y < 129; y++) for (let x = 0; x < 129; x++) { const a = x / 64 - 1, b = y / 64 - 1; let b1 = 9, b2 = 9; SEED.forEach((q, i) => { const d = Math.hypot(a - q[0] + .06 * Math.sin(b * 14 + i), b - q[1] + .06 * Math.sin(a * 13 + i)); if (d < b1) { b2 = b1; b1 = d; PC[y * 129 + x] = i; } else if (d < b2) b2 = d; }); PE[y * 129 + x] = b2 - b1; }
  function candyPix(a, b, sa, ca, x, y, piece) {   // a,b = candy coords -1..1 (unrotated look-up), returns colour
    const r = Math.hypot(a, b); let edge = 0;
    if (piece >= 0) { const q = ((b + 1) * 64 | 0) * 129 + ((a + 1) * 64 | 0); if (PC[q] !== piece) return 0; edge = PE[q]; }
    const th = Math.atan2(b, a) + r * 1.7, arm = ((th / TAU * 7) % 1 + 1) % 1, cream = arm < .42 && r > .13;
    const lineE = cream ? Math.min(arm, .42 - arm) : 1, nx = a * ca - b * sa, ny = a * sa + b * ca, nz = Math.sqrt(Math.max(0, 1 - r * r));   // back to screen space for the light
    let l = -.04 + .92 * Math.max(0, nx * LX + ny * LY + (nz * .8 + .2) * LZ) + (cream ? .06 : -.06);
    l += .3 * Math.exp(-(((r - .84) / .07) ** 2)) * Math.max(0, nx * .6 + ny * .75);                                              // light coming through the far rim
    if (r > .74 && r < .78) l -= .12;
    if (lineE < .035 && r > .2) l -= .16;
    if (piece < 0 && (ell(nx + ny * .3, ny - nx * .3, -.42, -.4, .24, .12) < 1 || ell(nx, ny, -.66, 0, .06, .13) < 1)) return W1;
    if (piece >= 0 && edge < .13) return PAL[M.cara * 8 + (edge < .05 ? 0 : 6)];
    return tone(cream ? M.cream : M.cara, l, BAY[(y & 3) * 4 + (x & 3)]);
  }
  function candy(cx, cy, r, ang, sqx = 1, sqy = 1, piece = -1) {
    const ca = Math.cos(ang), sa = Math.sin(ang), Rx = Math.ceil(r * sqx) + 1, Ry = Math.ceil(r * sqy) + 1, X0 = Math.round(cx), Y0 = Math.round(cy);
    for (let y = -Ry; y <= Ry; y++) for (let x = -Rx; x <= Rx; x++) {
      const X = X0 + x, Y = Y0 + y; if (X < 0 || Y < 0 || X >= PW || Y >= PH) continue; const u = x / (r * sqx), v = y / (r * sqy), q = u * u + v * v; if (q > 1) continue;
      const c = q > (1 - 2.2 / r) ** 2 && piece < 0 ? PAL[M.cara * 8] : candyPix(u * ca + v * sa, -u * sa + v * ca, sa, ca, X, Y, piece); if (c) out[Y * PW + X] = c;
    }
  }
  const W1 = rgb('#ffffff'), W2 = rgb('#ffe9a8'), W3 = rgb('#ffb84a'), WX = rgb('#bfe8ee'), W4 = rgb('#7fa8c0');
  function crystal(x, y, s, k) {   // sugar cube grain: bright top, mid left, shaded right, dark outline
    x = Math.round(x); y = Math.round(y); s = Math.max(1, Math.round(s)); if (s < 2) { put(x, y, W1); return; }
    if (s > 2) for (let j = -1; j <= s; j++) for (let i = -1; i <= s; i++) if ((i < 0 || j < 0 || i === s || j === s) && !((i < 0 || i === s) && (j < 0 || j === s))) put(x + i, y + j, rgbCr);
    for (let j = 0; j < s; j++) for (let i = 0; i < s; i++) put(x + i, y + j, j < s * .34 ? W1 : i < s * .5 ? (k > .5 ? W2 : WX) : (k > .5 ? W3 : W4)); if (s > 4) put(x + 1, y + 1 + (s >> 1), W1);
  }
  const rgbCr = rgb('#3a2030');
  const seg = (x0, y0, x1, y1, c, w = 1) => { const n = Math.ceil(Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1)); for (let i = 0; i <= n; i++) for (let a = 0; a < w; a++) for (let b = 0; b < w; b++) put(Math.round(lerp(x0, x1, i / n)) + a, Math.round(lerp(y0, y1, i / n)) + b, c); };
  function star(x, y, r, c = W1) { x = Math.round(x); y = Math.round(y); for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) { const a = Math.abs(i), b = Math.abs(j); if ((a + 1) * (b + 1) <= r * 1.3 + 1 && a + b <= r) put(x + i, y + j, a + b < r * .6 ? W1 : c); } }
  function goo(balls, x0, y0, x1, y1) {   // glossy caramel: merged balls [x, y, r], or drips when a 4th value gives the lower end
    x0 = Math.max(1, x0 | 0); y0 = Math.max(1, y0 | 0); const w = Math.min(PW - 1, x1 | 0) - x0 + 2, h = Math.min(PH - 1, y1 | 0) - y0 + 2, F = new Float32Array(w * h);
    for (const [bx, by, r, b2 = by] of balls) for (let y = 0; y < h; y++) for (let x = 0, Y = y + y0 - 1, q = (Y - clamp(Y, by, b2)) ** 2 + 1; x < w; x++) F[y * w + x] += r * r / (q + (x + x0 - 1 - bx) ** 2);
    for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) {
      const i = y * w + x, v = F[i]; if (v < 1) continue; const X = x + x0 - 1, Y = y + y0 - 1, dx = F[i + 1] - F[i - 1], dy = F[i + w] - F[i - w], c = v * v * .14, q = 1 / Math.hypot(dx, dy, c), nl = (-dx * LX - dy * LY + LZ * c) * q;
      out[Y * PW + X] = v < 1.12 ? PAL[M.cara * 8] : nl > .95 ? PAL[M.cream * 8 + 7] : tone(M.cara, .12 + .7 * Math.max(0, nl), BAY[(Y & 3) * 4 + (X & 3)]);
    }
  }

  // u = seconds from the start of the loop: -1..0 is the end of the video, 0..1.4 the hook. Same code path, so the ends meet exactly.
  const U_HIT = .45;
  function candyAt(u) { const k = u / U_HIT, f = k < 0 ? .5 * k - 1.3 * k * k : .5 * k + .5 * k * k; return { x: lerp(188, HIT.x, f), y: lerp(150, HIT.y - 38, f), r: lerp(74, 48, f), a: u * 5 + .4, f }; }
  function hook(g, u, cam, fillOn, smile, jaw, sparkT) {
    const s = u - U_HIT, sh = s >= 0 && s < .45 ? Math.exp(-s * 8) : 0, sx = Math.round(sh * 6 * Math.sin(s * 95)), sy = Math.round(sh * 7 * Math.cos(s * 80));
    const jig = s > 0 ? 7 * Math.exp(-s * 5) * Math.sin(s * 34) : 0;
    const cx = cam.x - sx / cam.z, cy = cam.y - sy / cam.z, z = cam.z;
    sample(room || (room = bakeRoom()), 135, 135 + (cy - 92) * .2, .62 + (z - .45) * .6, 0, 0, 0, 0, false);
    sample(face || (face = bakeFace()), cx, cy, z, smile, jaw, jig, fillOn, true);
    const S = (wx, wy) => [135 + (wx - cx) * z, 240 + (wy - cy) * z];
    if (sparkT >= 0) sparkles(sparkT, S, smile, jaw);
    if (u < -.62) return;
    const c = candyAt(u);
    if (s < 0) {
      const dx = .43, dy = -.9;                                                          // travel lines behind the candy
      for (let i = 0; i < 46; i++) { const w = (hash(i, 1) - .5) * 2.5 * c.r, l = 30 + hash(i, 2) * 90, o = c.r * (.75 + hash(i, 3) * 1.6) + ((hash(i, 4) * 90 + (u + 1) * 420) % 60), x = c.x + dx * o - dy * w, y = c.y + dy * o + dx * w; seg(x, y, x + dx * l, y + dy * l, i % 4 ? (i % 3 ? W1 : W2) : W3, i % 5 === 0 ? 3 : i % 2 ? 2 : 1); }
      for (let i = 0; i < 14; i++) { const o = c.r * 1.05 + hash(i, 6) * 70, w = (hash(i, 7) - .5) * 1.8 * c.r; crystal(c.x + dx * o - dy * w, c.y + dy * o + dx * w, 2 + hash(i, 8) * 4, hash(i, 9)); }
      candy(c.x, c.y, c.r, c.a);
    } else {
      const [hx, hy] = S(HIT.x, HIT.y), e = Math.min(1, s / .3);
      // sticky caramel spreading over the molar and running down
      const gr = 1 - Math.exp(-s * 9), dr = (x, l, r, d) => { const L = l * smooth((s - d) / .7); balls.push([hx + x * z, hy + 8 * z, r * .5 * z, hy + (12 + L) * z], [hx + x * z, hy + (12 + L) * z, r * .72 * z]); };
      const balls = [[hx - 26 * gr * z, hy + 8 * z, 9 * gr * z], [hx - 8 * z, hy + 7 * z, 17 * gr * z], [hx + 8 * z, hy + 12 * z, 15 * gr * z], [hx + 18 * gr * z, hy + 9 * z, 11 * gr * z], [hx + 34 * gr * z, hy + 5 * z, 6 * gr * z]];
      dr(-30, 46, 8, .05); dr(0, 64, 10, .1); dr(30, 32, 8, .02); goo(balls, hx - 62 * z, hy - 18 * z, hx + 62 * z, hy + 98 * z);
      const sq = s < .1 ? Math.sin(s / .1 * Math.PI / 2) : 1;
      if (s < .07) candy(c.x + sx, hy - 34, 48, c.a, 1 + .22 * sq, 1 - .24 * sq);
      else {
        const p = s - .07, V = [[0, 0, 0], [-330, -190, -5], [340, -170, 5], [-190, -420, -7], [230, -440, 6], [-30, -520, 3]], a0 = U_HIT * 5 + .4, ca = Math.cos(a0), sa = Math.sin(a0);
        V.forEach((v, i) => {
          // a piece turns about its own middle, so carry that point along and offset the candy centre around it
          const drag = (1 - Math.exp(-p * 2.6)) / 2.6, mx = SEED[i][0] * 48, my = SEED[i][1] * 48, ox = mx * ca - my * sa, oy = mx * sa + my * ca, a = a0 + v[2] * drag * (i ? 1 : 0), cc = Math.cos(a), ss = Math.sin(a);
          const stuck = i === 0, k = stuck ? smooth(p / .25) : 0, px0 = hx + (stuck ? lerp(ox, 2, k) : ox) * z + v[0] * drag * z, py0 = hy - 34 * z + (stuck ? lerp(oy, 26, k) : oy) * z + (v[1] * drag + 170 * p * p) * z;
          if (i && i < 5 && p < .5) { const n = 14; for (let q = 0; q <= n; q++) { const w = q / n; const lx = lerp(hx + (i - 3) * 9 * z, px0, w), ly = lerp(hy + 4, py0, w) + Math.sin(w * Math.PI) * p * 60; const lx2 = lerp(hx + (i - 3) * 9 * z, px0, w + 1 / n), ly2 = lerp(hy + 4, py0, w + 1 / n) + Math.sin((w + 1 / n) * Math.PI) * p * 60; if (q < n && !(p > .3 && Math.abs(w - .5) < (p - .3) * 2.5)) { seg(lx, ly, lx2, ly2, PAL[M.cara * 8 + 2], p < .22 ? 3 : 2); seg(lx, ly, lx2, ly2, PAL[M.cara * 8 + 6]); } } }
          candy(px0 - (mx * cc - my * ss) * z, py0 - (mx * ss + my * cc) * z, 48 * z, a, 1, 1, i);
        });
      }
      if (s > .02) for (let i = 0; i < 80; i++) {                                                     // crumbs and sugar grains
        const a = -Math.PI * (.02 + .96 * hash(i, 11)), v = 90 + hash(i, 12) * 330, dg = (1 - Math.exp(-s * 2.4)) / 2.4, x = hx + Math.cos(a) * (14 + v * dg) * z, y = hy + (Math.sin(a) * v * dg + 230 * s * s) * z - 6, k = 2 + hash(i, 13) * 5;
        if (i % 3) crystal(x, y, k, hash(i, 14)); else { const q = Math.round(k); for (let m = 0; m < q; m++) seg(x - (m & 1), y + m, x + q - m * .4, y + m, PAL[M.cara * 8 + (m === 0 ? 7 : m < q / 2 ? 5 : 3)]); }
      }
      if (s < .34) { for (let i = 0; i < 44; i++) { const a = i / 44 * TAU + hash(i, 21) * .12, r0 = (44 + e * 120 + hash(i, 24) * 34), l = (26 + hash(i, 25) * 60) * (1 - s / .34); if (l > 2) seg(hx + Math.cos(a) * r0, hy - 12 + Math.sin(a) * r0, hx + Math.cos(a) * (r0 + l), hy - 12 + Math.sin(a) * (r0 + l), i % 3 ? W1 : i % 2 ? W3 : W2, i % 4 === 0 ? 3 : l > 34 ? 2 : 1); } }
      if (s < .09) for (let y = -110; y <= 110; y++) for (let x = -130; x <= 130; x++) {                   // flash: a jagged star that hollows out
        const d = Math.hypot(x, y / .9), q = (Math.atan2(y, x) / TAU + 1) * 24, n = Math.floor(q) % 24, R = lerp(50, 86 + hash(n, 31) * 40, 1 - Math.abs(q % 1 - .5) * 2);
        if (d < R && d > (s < .035 ? 50 : R * .86)) put(Math.round(hx) + x, Math.round(hy) - 14 + y, d > R - 5 ? W3 : d > R - 14 ? W2 : W1);
      }
    }
  }
  function sparkles(t, S, smile, jaw) {
    for (const [wx, wy, d, r] of [[88, 262, .25, 13], [166, 300, .8, 9], [119, 162, 1.1, 8], [214, 272, .55, 8], [126, 286, 1.5, 12], [182, 150, 1.75, 9], [70, 150, .1, 8], [48, 276, 2, 9], [96, 330, 1.95, 9]]) {
      const k = Math.sin(clamp((t - d) / .55) * Math.PI), u = (wx - MX) / 131, w = wy - (smile * u * u - smile * .25) * .9, [x, y] = S(wx, JAW + (w - JAW) / (1 + jaw)); if (k > .08) star(x, y, Math.round(r * k * 1.7), W2);
    }
  }

  // ---- macro: straight down on the chewing surface ----
  const NT = Float32Array.from({ length: 16384 }, (_, i) => hash(i & 127, i >> 7));
  const RAG = Float32Array.from({ length: 2048 }, (_, i) => { const th = i / 2048 * TAU; return 1 + .13 * Math.sin(th * 3 + 1) + .07 * Math.sin(th * 7) + .04 * Math.sin(th * 17 + 2) + .03 * Math.sin(th * 41); });   // ragged pit edge by angle
  const PIT = { x: 135, y: 236, r: 12 }; let mac;
  function bakeMacro() {
    const pad = 12, w = PW + pad * 2, h = PH + pad * 2, H = new Float32Array(w * h), L = new Float32Array(w * h), C = new Float32Array(w * h), LC = new Float32Array(w * h), E = new Float32Array(w * h);
    const cus = [[50, 118, 1], [212, 96, 1], [38, 330, 1], [150, 398, .9], [240, 300, 1]];
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const X = x - pad, Y = y - pad, wx = X + (vnoise(X / 34, Y / 34, 1) - .5) * 30, wy = Y + (vnoise(X / 34, Y / 34, 9) - .5) * 30; let a = 1e9, b = 1e9, ci = 0;
      cus.forEach((c, i) => { const d = Math.hypot(wx - c[0], wy - c[1]) * c[2]; if (d < a) { b = a; a = d; ci = i; } else if (d < b) b = d; });
      const gr = b - a, c = cus[ci], th = Math.atan2(wy - c[1], wx - c[0]), i = y * w + x;
      const rim = E[i] = 1 - (Math.pow(Math.abs(X - 135) / 143, 3.2) + Math.pow(Math.abs(Y - 240) / 236, 3.2));                // >0 on the tooth
      const rib = Math.abs(Math.sin(th * 3.5 + ci * 1.3 + (vnoise(X / 18, Y / 18, 4) - .5) * 1.4));
      H[i] = 30 * (1 - Math.exp(-gr / 26)) + 16 * Math.exp(-((a / 48) ** 2)) - 3.5 * Math.pow(1 - rib, 2) * smooth(gr / 24) * smooth((a - 20) / 45) + (vnoise(X / 6, Y / 6, 6) - .5) * .5 + 18 * Math.sqrt(clamp(rim * 2.2)) - 9 * Math.exp(-ell(X, Y, PIT.x, PIT.y, 26, 26));
      L[i] = (gr < 9 ? -.3 * (1 - gr / 9) : 0) - (gr < 3 ? .2 : 0) - (rib < .06 && a > 28 && gr > 8 ? .1 * (1 - rib / .06) : 0);
    }
    // caramel: ropes from cusp to cusp and pools in the grooves, as a signed field so its edge stays smooth when zoomed
    const ropes = [[-10, 60, 118, 176, 7], [118, 176, 280, 40, 5], [-10, 268, 96, 214, 4], [280, 190, 176, 262, 8], [176, 262, 168, 340, 5], [168, 340, 60, 500, 8], [96, 214, 118, 176, 5], [176, 262, 280, 372, 4], [18, 410, 168, 340, 3], [118, 176, 146, -10, 4], [94, 215, 168, 340, 3], [214, 214, 280, 40, 3], [98, 442, 280, 430, 4], [52, 96, 118, 176, 3], [214, 214, 118, 176, 3]], pools = [[118, 176, 17], [176, 262, 17], [168, 340, 13], [94, 215, 10], [214, 214, 11], [98, 442, 14], [52, 96, 9]];
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const X = x - pad, Y = y - pad; let f = -99;
      for (const [x0, y0, x1, y1, r] of ropes) { const k = clamp(((X - x0) * (x1 - x0) + (Y - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2)), sag = Math.sin(k * Math.PI) * 9, ln = Math.hypot(x1 - x0, y1 - y0), side = ((X - x0) * (y1 - y0) - (Y - y0) * (x1 - x0)) / ln * (x1 > x0 ? 1 : -1), d = k > 0 && k < 1 ? Math.abs(side + sag) : Math.hypot(X - lerp(x0, x1, k), Y - lerp(y0, y1, k)); f = Math.max(f, r * (.62 + 2.4 * (k - .5) ** 2) + 1 - d + (vnoise(k * 14, r) - .5) * 1.5); }
      for (const [a, b, r] of pools) f = Math.max(f, (f > -8 ? 4 * Math.exp(-Math.abs(f - r + Math.hypot(X - a, Y - b)) / 5) : 0) + r - Math.hypot(X - a, (Y - b) * 1.1) + (vnoise(X / 7, Y / 7, 2) - .5) * 5);
      C[y * w + x] = f;
    }
    const HB = blur(H, w, h, 2), CB = blur(C, w, h, 1);
    for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) {
      const i = y * w + x; let nx = (HB[i - 1] - HB[i + 1]) * .62, ny = (HB[i - w] - HB[i + w]) * .62, q = 1 / Math.hypot(nx, ny, 1), nl = (nx * LX + ny * LY + LZ) * q;
      L[i] += .16 + .74 * Math.max(0, nl); if (C[i - 3 * w - 2 > 0 ? i - 3 * w - 2 : i] > 0) L[i] *= .72;
      const hh = j => { const k = clamp(CB[j] / 7); return 7 * Math.sqrt(1 - (1 - k) ** 2); }; nx = (hh(i - 1) - hh(i + 1)) / 2; ny = (hh(i - w) - hh(i + w)) / 2; q = 1 / Math.hypot(nx, ny, 1); nl = (nx * LX + ny * LY + LZ) * q; LC[i] = nl > .955 ? 1.2 : .08 + .74 * Math.max(0, nl);
    }
    return { pad, w, h, L, C: CB, LC, E };
  }
  function macro(g, t) {
    mac = mac || bakeMacro(); const { pad, w, h, L, C, LC, E } = mac, k = clamp((t - T.macro) / (T.teaser - T.macro)), z = 1.04 * Math.exp(Math.log(21) * (.12 * k + .88 * Math.pow(k, 2.1)));
    const cx = lerp(135, PIT.x, smooth(k * 2)), cy = lerp(240, PIT.y, smooth(k * 2)), pr = PIT.r * (1 + .15 * k), oct = Math.pow(2, Math.floor(Math.log2(z)));
    for (let y = 0; y < PH; y++) for (let x = 0; x < PW; x++) {
      const X = cx + (x - 135) / z, Y = cy + (y - 240) / z, fx = clamp(X + pad, 0, w - 2), fy = clamp(Y + pad, 0, h - 2), a = fx | 0, b = fy | 0, u = fx - a, v = fy - b, i = b * w + a, k0 = (1 - u) * (1 - v), k1 = u * (1 - v), k2 = (1 - u) * v, k3 = u * v;
      const bay = BAY[(y & 3) * 4 + (x & 3)], p = y * PW + x, c = C[i] * k0 + C[i + 1] * k1 + C[i + w] * k2 + C[i + w + 1] * k3; let col;
      const dx = X - PIT.x, dy = Y - PIT.y;
      const near = dx * dx + dy * dy < 1600; let r = 99;
      if (near) { r = Math.sqrt(dx * dx + dy * dy * .85) / pr * RAG[(Math.atan2(dy, dx) / TAU + 1) * 2048 & 2047]; }
      const gx = Math.floor(X * oct * .5), gy = Math.floor(Y * oct * .5), gh = NT[(gy & 127) << 7 | gx & 127], gn = gh - .5;
      if (c > 0) col = c * z < 1.1 ? PAL[M.cara * 8] : tone(M.cara, (LC[i] * k0 + LC[i + 1] * k1 + LC[i + w] * k2 + LC[i + w + 1] * k3) + (gh > .97 ? .2 : 0), bay);
      else if (r < 1) { const lit = near ? (dx * .55 + dy * .7) / pr : 0; const step = r > .86 ? .52 : r > .7 ? .36 : r > .52 ? .2 : r > .4 ? .08 : -.1; col = r > 1 - 1.3 / (z * pr) ? PAL[M.decay * 8 + 2] : tone(M.decay, step + lit * .3 + gn * .16 * (r > .4 ? 1 : 0), bay); }
      else { const e = (E[i] * k0 + E[i + 1] * k1 + E[i + w] * k2 + E[i + w + 1] * k3) ; let l = (L[i] * k0 + L[i + 1] * k1 + L[i + w] * k2 + L[i + w + 1] * k3) + gn * .06;
        if (e < 0) { col = e > -.02 ? PAL[M.gum * 8] : tone(M.gum, .34 + (gh > .85 ? .14 : 0) + clamp(-e) * .3, bay); }
        else { const st = r < 2.2 ? (2.2 - r) / 1.2 : 0; col = st > .12 && st + bay * .5 + gn * .25 > .55 ? tone(M.decay, .62 + (l - .5) * .7, bay) : tone(M.tooth, l - st * .16, bay); } }
      out[p] = col;
    }
    for (let i = 0; i < 190; i++) {   // sugar grains lie on the caramel and in the grooves
      const n = i % 5, X = hash(i, 41) * 280 - 5, Y = hash(i, 42) * 480; const f = C[(clamp(Y + pad, 0, h - 1) | 0) * w + (clamp(X + pad, 0, w - 1) | 0)]; if ((f < -9 && i % 4) || Math.hypot(X - PIT.x, Y - PIT.y) < 30) continue;
      const s = (5 + hash(i, 43) ** 2 * 10) * z, x = 135 + (X - cx) * z, y = 240 + (Y - cy) * z; if (x < -s || y < -s || x > PW || y > PH || n > 4) continue; grain(x, y, s, hash(i, 44));
    }
    const tw = Math.floor(t * 12); for (let i = 0; i < 4; i++) { const x = 135 + (hash(i, tw >> 1) * 270 - cx) * z, y = 240 + (hash(i, 9 + (tw >> 1)) * 480 - cy) * z; if (k < .5) star(x, y, 3 + (tw & 1) * 2, W2); }
  }
  function grain(x, y, s, k) {   // isometric sugar cube, any size
    const r = s / 2, hues = k > .55 ? [W1, W2, W3] : [W1, WX, W4], R = Math.ceil(r); x = Math.round(x + r); y = Math.round(y + r);
    for (let j = -R; j <= R; j++) for (let i = -R; i <= R; i++) { const a = Math.abs(i) / r, b = j / r; if (Math.abs(b) + a * .5 > 1 || a > .92) continue; const edge = Math.abs(b) + a * .5 > 1 - 1.4 / r || a > .92 - 1.2 / r; put(x + i, y + j, edge && r > 2 ? rgbCr : b < a * -.5 + .02 ? hues[0] : i < 0 ? hues[1] : hues[2]); }
  }

  return function drawOutside(g, t) {
    setup();
    if (t >= T.macro && t < T.teaser) { macro(g, t); flush(g); return; }
    const u = t >= T.out ? t - DUR : t; let cam, fillOn = 0, smile = 0, jaw = 0, sp = -1;
    if (u < 0) {
      const back = ramp(t, T.out, T.loop - .1), push = ramp(t, T.loop + .02, DUR - .06), z = Math.exp(lerp(lerp(Math.log(.95), Math.log(.45), back), 0, push)), q = clamp((1 / z - 1) / (1 / .45 - 1), -1, 1);
      cam = { x: 135, y: lerp(240, 92, q), z }; fillOn = 1 - clamp((t - 29.45) / .4); smile = 26 * ramp(t, T.out, T.out + .8) * (1 - push); jaw = .34 * ramp(t, T.out, T.out + .9) * (1 - ramp(t, T.loop, DUR - .25)); if (t < T.loop + .1) sp = t - T.out;
    } else { const k = ramp(u, .55, T.macro + .25); cam = { x: lerp(135, 129, k), y: lerp(240, 268, k), z: 1 + .3 * k }; }
    hook(g, u, cam, fillOn, smile, jaw, sp); flush(g);
  };
})();
