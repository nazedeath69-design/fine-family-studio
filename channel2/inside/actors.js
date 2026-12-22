// Everything that moves over the tooth cross-section: sugar, bacteria, acid, sparks, dentist's tools. Public: drawActors(g, t), ACTOR_TARGETS.
// Painted on a private world-pixel layer (1 px = 1 world px) and stamped once, so no zoom can open seams between pixels.
const ACTORS_OY = 20, ACTORS_H = 640, ACTORS_CACHE = new Map(), ACTORS_R = 4;
const ACTORS_BAYER = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
const actors_dith = (x, y, k) => k * 16 > ACTORS_BAYER[(y & 3) * 4 + (x & 3)] + .5;
const ACTORS_PAL = [   // outline, then dark to light
  ['#1d0a3a', '#4a1f86', '#7a35c4', '#a95cec', '#d294ff', '#f7deff'],   // purple
  ['#03262e', '#0a5560', '#12858a', '#25b9ae', '#6ae8d2', '#dcfff4'],   // teal
  ['#0f2c0c', '#27601a', '#459626', '#74c83c', '#b2ee68', '#f2ffcc'],   // green
  ['#1b1a1c', '#3d3a3c', '#5f5a58', '#837b74', '#a89f94', '#cfc8ba'],   // dead
];
const ACTORS_AMBER = ['#5b2606', '#a34f0c', '#d97c18', '#f5ad38', '#ffd978', '#fffbe2'], ACTORS_WHITE = ['#4a6480', '#7fa3bd', '#aecfdf', '#d5ecf3', '#f1fbff', '#ffffff'];
const ACTORS_RED = ['#5a0a1c', '#a3152f', '#d92c45', '#f25a68', '#ff9a9a', '#ffe9e4'], ACTORS_IVORY = ['#54493c', '#a08d70', '#cdbb98', '#e8dabb', '#f8f0da', '#fffdf4'];
const ACTORS_BROWN = ['#1f0e06', '#4a2410', '#74401c', '#9c6230', '#c48a4c', '#e6bb80'], ACTORS_ACID = ['#2f520a', '#6fa512', '#b4e01e', '#e2fa4a', '#fbffb4', '#ffffff'];
const ACTORS_STEEL = ['#0e1820', '#2a3b49', '#516879', '#8299a8', '#b9cbd4', '#eaf4f6', '#ffffff'], ACTORS_DARK = ['#07090d', '#141a22', '#232d38', '#37444f', '#52626d', '#7d8f98', '#b4c4ca'];
const ACTORS_BLUE = ['#071a3c', '#0c3576', '#155cb4', '#2b8ae0', '#62bbf8', '#b4e6ff', '#ffffff'], ACTORS_RUBBER = ['#082a30', '#0e4c52', '#17767a', '#2aa39c', '#5fd0bf', '#aef2e0', '#ffffff'];

function actors_spr(key, w, h, f) {   // cached sprite from a per-pixel colour function; origin = its centre
  let c = ACTORS_CACHE.get(key); if (c) return c;
  c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d');
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const col = f(x - (w - 1) / 2, y - (h - 1) / 2, x, y); if (col) { g.fillStyle = col; g.fillRect(x, y, 1, 1); } }
  ACTORS_CACHE.set(key, c); return c;
}
const actors_put = (g, s, x, y) => g.drawImage(s, Math.round(x - s.width / 2), Math.round(y - s.height / 2));
const actors_tone = (pal, k, x, y) => { const n = pal.length - 1, v = 1 + clamp(k, 0, .999) * (n - 1), i = Math.floor(v); return pal[Math.min(n, i + (actors_dith(x, y, (v - i - .5) * 5 + .5) ? 1 : 0))]; };   // hard steps with a hairline of dither

// ---- sprites ----
function actors_coccus(g, x, y, w, h, p) {   // w, h = full size in px
  actors_put(g, actors_spr('c' + w + ',' + h + ',' + p, w, h, (dx, dy, ix, iy) => {
    const u = dx / (w / 2), v = dy / (h / 2), d = Math.hypot(u, v), P = ACTORS_PAL[p]; if (d > 1.02) return null;
    if (d > 1 - 1.7 / w) return u + v > .55 ? P[1] : P[0];
    if (Math.hypot(u + .32, v + .38) < .2) return P[5];
    if (Math.hypot(u - .2, v - .18) < .2) return P[1];   // nucleoid
    return actors_tone(P.slice(0, 5), .62 - (u * .55 + v * .7) * .62, ix, iy);
  }), x, y);
}
function actors_rod(g, x, y, ang, len, r, p) {
  const q = ((Math.round(ang / Math.PI * 16) % 16) + 16) % 16, a = q * Math.PI / 16, S = Math.ceil(len + r * 2) + 3;
  actors_put(g, actors_spr('r' + q + ',' + len + ',' + r + ',' + p, S, S, (dx, dy, ix, iy) => {
    const c = Math.cos(a), s = Math.sin(a), l = dx * c + dy * s, k = clamp(l, -len / 2, len / 2), ex = dx - k * c, ey = dy - k * s, d = Math.hypot(ex, ey) / r, P = ACTORS_PAL[p];
    if (d > 1.05) return null; if (d > .72) return ex + ey > r * .7 ? P[1] : P[0];
    if (Math.hypot(ex + r * .3, ey + r * .38) < r * .3 && l < len * .3) return P[5];
    if (Math.abs(((l + 20) % 4) - 2) < .6 && ex + ey > 0) return P[1];
    return actors_tone(P.slice(0, 5), .6 - (ex * .55 + ey * .7) / r * .7, ix, iy);
  }), x, y);
}
function actors_crystal(g, x, y, s, ang, pal, id) {   // glossy faceted sugar crystal, s = half width
  s = Math.round(s * 2) / 2; if (s < 1) return;
  const q = ((Math.round(ang / TAU * 24) % 24) + 24) % 24, a = q * TAU / 24, S = Math.ceil(s * 2.6) + 1, hh = s * .8;
  actors_put(g, actors_spr('x' + s + ',' + q + ',' + id, S, S, (dx, dy, ix, iy) => {
    const c = Math.cos(a), n = Math.sin(a), lx = dx * c + dy * n, ly = -dx * n + dy * c, A = Math.abs(lx) / s, B = Math.abs(ly) / hh, C = (A + B) / 1.5, d = Math.max(A, B, C);
    if (d > 1) return null; if (d > 1 - 1.15 / s) return pal[0];
    if (d < .6) return Math.abs(lx + ly * .6 + s * .18) < s * .13 ? pal[5] : pal[ly + lx * .4 > s * .25 ? 3 : 4];
    let nx = 0, ny = 0; if (C >= A && C >= B) { nx = Math.sign(lx) * .7; ny = Math.sign(ly) * .7; } else if (A > B) nx = Math.sign(lx); else ny = Math.sign(ly);
    const L = -(nx * c - ny * n) * .5 - (nx * n + ny * c) * .85; return actors_tone(pal, .5 + L * .5, ix, iy);
  }), x, y);
}
function actors_chunk(g, x, y, s, ang, pal, id) {   // broken angular crumb
  s = Math.round(s * 2) / 2; if (s < 1) return px(g, x, y, 1, 1, pal[3]);
  const q = ((Math.round(ang / TAU * 12) % 12) + 12) % 12, a = q * TAU / 12, S = Math.ceil(s * 2) + 2; id = id % 5;
  actors_put(g, actors_spr('k' + s + ',' + q + ',' + id + pal[2], S, S, (dx, dy, ix, iy) => {
    const c = Math.cos(a), n = Math.sin(a), lx = dx * c + dy * n, ly = -dx * n + dy * c; let d = 0;
    for (let k = 0; k < 6; k++) { const f = k * TAU / 6 + hash(k, id) * .7; d = Math.max(d, (lx * Math.cos(f) + ly * Math.sin(f)) / (s * (.72 + .28 * hash(id, k)))); }
    if (d > 1) return null; if (d > 1 - 1 / s) return dx + dy > 0 ? pal[0] : pal[1];
    return actors_tone(pal, .6 - (dx * .5 + dy * .8) / s * .55 + (hash(ix, iy + id) - .5) * .25, ix, iy);
  }), x, y);
}
function actors_bubble(g, x, y, r, c = '#d8f58a', hi = '#ffffff') {
  r = Math.round(r); if (r < 1) return px(g, x, y, 1, 1, c); if (r < 2) { px(g, x - 1, y - 1, 2, 2, c); return px(g, x - 1, y - 1, 1, 1, hi); }
  actors_put(g, actors_spr('b' + r + c, r * 2 + 3, r * 2 + 3, (dx, dy) => { const d = Math.hypot(dx, dy); return d > r + 1.3 ? null : d > r + .4 ? '#0c1a10' : dx + dy < -r * .6 && d > r - .9 ? hi : c; }), x, y);   // solid bead, dark outline
}
function actors_star(g, x, y, r, c = '#fff', c2 = '#8fe9ff') {   // four-point pixel sparkle
  r = Math.round(r); if (r < 0) return; x = Math.round(x); y = Math.round(y);
  px(g, x - r, y, r * 2 + 1, 1, c2); px(g, x, y - r, 1, r * 2 + 1, c2);
  const q = Math.floor(r / 2); px(g, x - q, y, q * 2 + 1, 1, c); px(g, x, y - q, 1, q * 2 + 1, c); if (r > 3) px(g, x - 1, y - 1, 3, 3, c);
}
function actors_drop(g, x, y, s) {   // glowing acid tear, s 0..1
  const r = s > .7 ? 2 : 1; x = Math.round(x); y = Math.round(y);
  if (s < .35) return px(g, x, y, 2, 2, ACTORS_ACID[2]);
  for (const [a, b] of [[-r - 2, 0], [r + 2, 0], [0, r + 2], [-r - 1, -r - 1], [r + 1, r + 1]]) px(g, x + a, y + b, 1, 1, ACTORS_ACID[1]);
  disc(g, x, y, r + .5, ACTORS_ACID[1]); disc(g, x, y, r, ACTORS_ACID[3]); px(g, x, y - r - 2, 1, 3, ACTORS_ACID[2]); px(g, x - 1, y - 1, 1, 2, ACTORS_ACID[5]);
}

// ---- sugar ----
// [x, half size, landing time, colour, resting height above the enamel]. The gap round x=135 stays open for the acid.
const ACTORS_SUGAR = [[108, 10, 3.85, 1, 0], [166, 9, 4.0, 0, 0], [84, 8, 4.15, 0, 0], [187, 8, 4.3, 1, 0], [40, 9, 4.4, 1, 0], [226, 9, 4.5, 0, 0], [96, 7, 4.62, 0, 13], [177, 7, 4.75, 0, 13], [62, 7, 4.85, 0, 0], [207, 7, 4.95, 1, 0], [18, 7, 5.05, 0, 0], [250, 8, 5.15, 1, 0]]
  .map((a, i) => ({ x: a[0], s: a[1], tl: a[2], pal: a[3] ? ACTORS_WHITE : ACTORS_AMBER, up: a[4], i, eat: [6.9 + hash(i, 3) * .5, 9 + hash(i, 4) * .9 + (a[4] ? -.8 : 0)] }));
const ACTORS_CRUMBS = Array.from({ length: 16 }, (_, i) => ({ x: 12 + i * 16.4 + (hash(i, 8) - .5) * 9, s: 2.6 + hash(i, 9) * 1.6, tl: 3.75 + hash(i, 10) * 1.6, i }));
function actors_fall(t, tl, dir, up) {   // height above rest, sideways offset, spin: free fall, then three shrinking bounces
  const G0 = 620, u = t - tl; if (u < 0) return { h: .5 * G0 * u * u - 90 * u, dx: dir * u * 22, a: dir * u * 6 };
  let v = up ? 55 : 95, s = 0; for (let k = 0; k < 3; k++) { const d = 2 * v / G0; if (u < s + d) { const w = u - s; return { h: v * w - .5 * G0 * w * w, dx: 0, a: 0, hop: (3 - k) * Math.sin(Math.PI * w / d) * .12 * dir }; } s += d; v *= .5; }
  return { h: 0, dx: 0, a: 0 };
}
const actors_sugarSize = (c, t) => c.s * Math.sqrt(1 - ramp(t, c.eat[0], c.eat[1]));
function actors_sugarPos(c, t) {
  const f = actors_fall(t, c.tl, c.i % 2 ? 1 : -1, c.up), s = actors_sugarSize(c, t), sink = c.up * (1 - ramp(t, 7.2, c.eat[1] - .1));
  return [c.x + f.dx, G.enamel - s * .8 - sink - f.h, s, f.a + (f.hop || 0) + (c.up ? .35 * (c.i % 2 ? 1 : -1) : 0)];
}
function actors_drawSugar(g, t) {
  if (t < T.sugar || t > 10.2) return;
  for (const c of ACTORS_CRUMBS) { const f = actors_fall(t, c.tl, c.i % 2 ? 1 : -1), s = c.s * (1 - ramp(t, 6.8 + hash(c.i, 1), 8 + hash(c.i, 1))); if (s > .4) actors_chunk(g, c.x + f.dx, G.enamel - s * .8 - f.h * 1.3, s, f.a + c.i, c.i % 3 ? ACTORS_RED : ACTORS_WHITE, c.i); }
  for (const c of ACTORS_SUGAR) {
    const [x, y, s, a] = actors_sugarPos(c, t); if (y > -30) actors_crystal(g, x, y, s, a, c.pal, c.pal === ACTORS_AMBER ? 'a' : 'w');
    const u = t - c.tl; if (u > 0 && u < .3) for (let k = 0; k < 6; k++) { const d = (k - 2.5); px(g, c.x + d * (4 + u * 26), G.enamel - c.up - 2 - u * 60 * hash(k, c.i) + 170 * u * u, u < .2 ? 2 : 1, u < .2 ? 2 : 1, c.pal[4]); }
    const tw = (t * .8 + hash(c.i, 77)) % 1; if (u > .5 && s > 5 && tw < .16) actors_star(g, x - s * .4, y - s * .5, 3 * Math.sin(tw / .16 * Math.PI), '#fff', c.pal[5]);
  }
}

// ---- plaque film ----
const ACTORS_FILM = [['#d8fff0', '#8fd0bd', '#4c8f86'], ['#fff6c4', '#d9c679', '#8c7838']];
function actors_film(g, t) {
  if (t >= 19.4 || t < T.teaser) return;
  const h = hole(t), open = t < T.sugar || t > T.enamel ? holeHalf(G.enamel + 1, h) + 1 : 0, age = t < T.sugar ? 1 : ramp(t, 4.5, 11), wash = t > 18.4 ? (t - 18.4) * 160 : 0;
  for (let x = 0; x < PW; x++) {
    const d = Math.abs(x - G.cx); if (d < open || d < wash) continue;
    const n = Math.sin(x * .13 + t * .5) + Math.sin(x * .31 - t * .35) * .6 + Math.sin(x * .047 + 2), H = Math.round(4 + age * 2 + n * (.9 + age * .5)); if (H < 1) continue;
    const [hi, mid, lo] = ACTORS_FILM[age > .3 + .4 * hash(x >> 3, 31) ? 1 : 0], y = G.enamel - H, foot = tooth_top(x);   // it yellows patch by patch
    px(g, x, y, 1, foot - y, mid); px(g, x, y, 1, 1, hi); px(g, x, foot - 1, 1, 1, lo);
    if (x % 23 < 4 && H > 4) px(g, x, y + 2, 1, 1, hi);
  }
}

// ---- the swarm: one small deterministic physics run (3.4-21 s), stored at 30 fps on first use ----
const ACTORS_T0 = 4.4, ACTORS_T1 = 20.9; let ACTORS_SIM = null;
const actors_hero = t => [lerp(88, 113, ramp(t, 6.2, 8.8)) + 3 * Math.sin(t * 1.7), lerp(112, 140, ramp(t, 6, 7.2)) + 2.5 * Math.sin(t * 2.3)];
const actors_dripper = t => [137 + 1.5 * Math.sin(t * 1.3), lerp(52, 139, ramp(t, 5.9, 6.95)) + 1.5 * Math.sin(t * 2.6)];
function actors_floor(h, ragged) {   // per distance from the centre line: lowest and highest open y of the hole
  const lo = new Float32Array(80).fill(-1), hi = new Float32Array(80).fill(9999);
  for (let y = G.enamel; y < h.depth; y++) { const w = Math.min(79, Math.floor(holeHalf(y, h, ragged))); for (let d = 0; d <= w; d++) { lo[d] = y; if (hi[d] === 9999) hi[d] = y; } }
  return { lo, hi };
}
function actors_burr(t) {
  const h = hole(t), k = h.clean, bot = lerp(173, h.depth - 7, k), y = t < 18.5 ? lerp(-30, 173, ramp(t, 18, 18.5)) : t < 20.6 ? bot : lerp(bot, -60, Math.pow(clamp((t - 20.6) / .4), 1.6));
  const amp = clamp(Math.min(holeHalf(Math.min(y, h.depth - 14), h) - 8, h.wTop - 12 + Math.max(0, y - 205) * .8), 0, 42) * ramp(t, 18.5, 18.8) * (1 - ramp(t, 20.25, 20.6));
  return [G.cx + Math.sin((t - 18.5) * TAU * 1.7) * amp, y];
}
const ACTORS_MOUTH = [74, 154];   // suction opening
function actors_sim() {
  if (ACTORS_SIM) return ACTORS_SIM;
  const P = [], L = [], N = Math.round((ACTORS_T1 - ACTORS_T0) * 60), frames = [], H = (i, k) => hash(i + .5, k + 60);
  const add = (x, y, o) => { const i = P.length, p = { x, y, ox: x, oy: y, r: ACTORS_R - .2 + H(i, 1) * .6, i, born: 0, dead: 99, pal: 0, hx: 70 + H(i, 2) * 130, rod: 0, ...o }; if (Math.abs(p.hx - 135) < 15) p.hx += p.hx < 135 ? -18 : 18; P.push(p); return p; };
  const link = (a, b, rest, t0 = -9, end = 99) => L.push({ a, b, rest, t0, end });
  const chain = (t, x, y, n, pal, o = {}) => { let q = null; for (let k = 0; k < n; k++) { const p = add(x + k * 6 * (x < 135 ? -1 : 1), y - k * 3, { pal, born: t, ...o }); if (q) { link(q, p, q.r + p.r - .6); p.hx = q.hx; } if (!k && o.pin) p.pin = o.pin; else p.pin = 0; q = p; } };
  const rod = (t, x, y, pal, o = {}) => { const a = add(x, y, { pal, born: t, r: 3.6, rod: 1, ...o }), b = add(x + 7, y, { pal, born: t, r: 3.6, rod: 2, ...o }); a.mate = b; b.mate = a; b.hx = a.hx; link(a, b, 7.5); };
  const spawns = [   // [time, x, y, count (0 = rod), colour, floats?]
    [4.5, -8, 96, 4, 0, 1, actors_hero], [4.9, 280, 90, 3, 1, 0], [5.3, 281, 60, 0, 2, 1], [5.5, 137, -14, 3, 2, 1, actors_dripper], [5.7, -8, 60, 0, 1, 0], [6.0, -9, 120, 4, 2, 0], [6.1, 282, 112, 5, 0, 0],
    [6.3, 281, 70, 4, 2, 1], [6.4, -10, 80, 0, 0, 1], [6.5, 60, -10, 4, 1, 1], [6.6, 210, -10, 3, 0, 1], [6.7, -10, 130, 5, 1, 0], [6.8, 281, 130, 4, 1, 0], [6.9, 100, -8, 0, 2, 0], [7.0, 180, -8, 3, 2, 0], [7.2, 281, 100, 0, 1, 0], [7.4, -10, 100, 3, 0, 0], [7.7, 281, 140, 4, 0, 0]].slice();
  let nextBirth = 7.5, rec = 0; const drops = [];
  for (let s = 0; s <= N; s++) {
    const t = ACTORS_T0 + s / 60, h = hole(t), f = actors_floor(h, 0), inside = t > T.enamel && h.depth > 176, top = inside ? holeHalf(171, h, 0) : 0;
    while (spawns.length && spawns[0][0] <= t) { const [, x, y, n, pal, fl, pin] = spawns.shift(), o = { fl: fl ? 1 : 0, hy: 118 + H(spawns.length, 9) * 26, pin }; if (n) chain(t, x, y, n, pal, o); else rod(t, x, y, pal, o); if (pin === actors_hero) for (const p of P) p.hero = 1; }
    if (t > nextBirth && t < 17 && P.length < 150) {   // divide in two
      nextBirth += t > 12 ? .085 : .13; const k = P.length; let c = P.filter(p => !p.rod && !p.pin && t - p.born > .7 && (t < 11 || p.y > 180)); if (!c.length) c = P.filter(p => !p.pin && !p.rod);
      const cnt = [0, 1, 2].map(q => P.filter(p => p.pal === q).length), rare = [0, 1, 2].filter(q => c.some(p => p.pal === q)).sort((a, b) => cnt[a] - cnt[b])[0]; c = c.filter(p => p.pal === rare);   // keep the colours balanced
      const m = c[Math.floor(H(k, 4) * c.length)], n = add(m.x + H(k, 5) - .5, m.y - .5, { pal: m.pal, born: t, fl: m.fl, hy: m.hy }); n.ox = m.ox; n.oy = m.oy; n.hx = clamp(m.hx + (H(k, 6) - .5) * 20, 66, 204); link(m, n, m.r + n.r - .4, t, t + (H(k, 7) < .5 ? 1.2 : 6)); n.pin = 0;
    }
    const burr = t > 18.3 ? actors_burr(t) : null;
    for (const p of P) {
      if (p.dead <= t) continue;
      let ax = Math.sin(t * (2 + H(p.i, 11)) + p.i * 1.7) * 38, ay = Math.cos(t * (2.3 + H(p.i, 12)) + p.i * 2.1) * 26, fall = T.enamel + .2 + H(p.i, 13) * 2.6;
      if (p.y > G.enamel + 1) { ay += 170; if (p.y > G.dentin - 4) ax += (H(p.i, 14) < .5 ? -1 : 1) * 110 * H(p.i, 15); }
      else if (p.fl && t < fall) { ax += clamp((p.hx - p.x) * 4, -210, 210); ay += clamp((p.hy - p.y) * 5, -170, 170); }
      else if (t > T.enamel + .3) { const d = Math.abs(p.x - G.cx); ax += clamp((G.cx - p.x) * 6, -230, 230) * (H(p.i, 16) < .16 && t < 19 ? .0 : 1); ay += d < top ? 220 : 110; }
      else { ax += clamp((p.hx - p.x) * 4, -230, 230); ay += p.y > 135 ? 170 : 90; }
      if (t < 6.4) { ax *= .45; ay *= .7; }   // the first arrivals drift, they do not rush
      const vx = (p.x - p.ox) * .955, vy = (p.y - p.oy) * .955; p.ox = p.x; p.oy = p.y; p.x += vx + ax / 3600; p.y += vy + ay / 3600;
      if (p.pin) { const q = p.pin(t), k = t > 9.6 ? 0 : ramp(t, p.born, 7.2); p.x = lerp(p.x, q[0], k * k * .25); p.y = lerp(p.y, q[1], k * k * .25); }
    }
    for (let it = 0; it < 3; it++) {
      for (const l of L) { if (t > l.end || l.a.dead <= t || l.b.dead <= t) continue; const dx = l.b.x - l.a.x, dy = l.b.y - l.a.y, d = Math.hypot(dx, dy) || .01, R = Math.max(.5, l.rest * clamp((t - l.t0) / .7)), k = (d - R) / d * .4; l.a.x += dx * k; l.a.y += dy * k; l.b.x -= dx * k; l.b.y -= dy * k; }
      for (let i = 0; i < P.length; i++) {
        const a = P[i]; if (a.dead <= t) continue;
        for (let j = i + 1; j < P.length; j++) { const b = P[j], dx = b.x - a.x, dy = b.y - a.y, R = a.r + b.r + .4; if (Math.abs(dx) > R || Math.abs(dy) > R || b.dead <= t) continue; const d2 = dx * dx + dy * dy; if (d2 >= R * R || t - b.born < .7 && Math.min(t - b.born, 1) < .7) continue; const d = Math.sqrt(d2) || .01, k = (R - d) / d * .32; a.x -= dx * k; a.y -= dy * k; b.x += dx * k; b.y += dy * k; }
        if (t < 10) for (const c of ACTORS_SUGAR) { const q = actors_sugarPos(c, t), dx = a.x - q[0], dy = a.y - q[1], R = q[2] * .9 + a.r; if (q[2] > 1 && Math.abs(dx) < R && Math.abs(dy) < R) { const d = Math.hypot(dx, dy) || .01; if (d < R) { a.x += dx / d * (R - d) * .5; a.y += dy / d * (R - d) * .5; } } }
        if (t < 9.5 && a.y > 146 && Math.abs(a.x - 135.5) < 13) a.x += a.x < 135 ? -.4 : .4;   // leave the drip lane open
        const D = Math.abs(a.x - G.cx), sd = a.x < G.cx ? -1 : 1;
        if (a.y > G.enamel - a.r) {
          if (inside && (a.y > G.enamel + 1 || D < top - a.r * .5)) {
            const fl = f.lo[Math.min(79, Math.floor(D))]; if (fl > 0 && a.y > fl - a.r + 1) a.y += (fl - a.r + 1 - a.y) * .7; else if (fl < 0) a.y = Math.min(a.y, h.depth - a.r);
            const w = Math.max(0, holeHalf(clamp(a.y, 171, h.depth - 3), h, 0) - a.r - 1); if (D > w) a.x = G.cx + sd * (w + (D - w) * .3);
            if (D > top && a.y < G.dentin + 6 && a.y > G.dentin - 8) a.y += .3;
          } else a.y = G.enamel - a.r;
        }
      }
    }
    if (burr) for (const p of P) if (p.dead > t) {   // hit by the burr's wash, or (stragglers) swept by the spray
      const d = Math.hypot(p.x - burr[0], p.y - burr[1]), late = p.y < G.enamel ? 18.55 + H(p.i, 17) * .7 : 18.9 + (p.y - 170) / 160 * 1.2 + H(p.i, 17) * .2;
      if (t > 18.45 && (d < 15 && H(s, p.i) < .3 || t > late)) p.dead = t;
    }
    if (s % 2 === 0) { const a = new Float32Array(P.length * 2); P.forEach((p, i) => { a[i * 2] = p.x; a[i * 2 + 1] = p.y; }); frames.push(a); }
  }
  for (const p of P) if (p.mate && p.rod === 1) p.mate.dead = p.dead;
  ACTORS_SIM = { P, frames, links: L };
  // acid: a steady main drip (label target), side drips from the swimmers, then drips down the open hole
  for (let te = 6.95; te < 9.4; te += .4) drops.push({ te, x: null, main: 1 });
  for (let k = 0; k < 9; k++) drops.push({ te: 7.2 + k * .27, x: 0 });
  for (let k = 0; k < 26; k++) drops.push({ te: 9.7 + k * .3, x: 0, hole: 1 });
  ACTORS_SIM.drops = drops.flatMap((d, k) => {
    if (d.main) { const q = actors_dripper(d.te + .22); d.x = q[0]; d.y = q[1] + 6; }
    else {
      const c = P.map(p => ({ p, q: actors_at(p, d.te + .22) })).filter(o => o.p.born < d.te - .3 && (d.hole ? o.q[1] < G.enamel + 12 && o.q[1] > 100 && Math.abs(o.q[0] - G.cx) < Math.max(5, holeHalf(173, hole(d.te), 0) - 3) : o.q[1] < 152 && o.q[1] > 112 && Math.abs(o.q[0] - 135) > 20 && Math.abs(o.q[0] - 135) < 66 && !o.p.pin));
      if (!c.length) return []; const o = c[Math.floor(H(k, 21) * c.length)]; d.x = o.q[0]; d.y = o.q[1] + 5; d.p = o.p;
    }
    d.src = d.te + .22; const h = hole(d.te + .6), w = Math.abs(d.x - G.cx); let gy = G.enamel; if (d.te > T.enamel && h.depth > 176) { d.x = G.cx + clamp(d.x - G.cx, -holeHalf(172, h, 0) + 3, holeHalf(172, h, 0) - 3); gy = Math.max(G.enamel, actors_floor(h, 0).lo[Math.min(79, Math.floor(w))]); }
    d.gy = gy; d.tl = d.src + Math.sqrt(2 * Math.max(1, gy - d.y) / 520); return [d];
  });
  return ACTORS_SIM;
}
function actors_at(p, t) {
  const F = ACTORS_SIM.frames, u = clamp((t - ACTORS_T0) * 30, 0, F.length - 1), i = Math.floor(u), a = F[i], b = F[Math.min(F.length - 1, i + 1)], k = p.i * 2;
  if (k >= b.length) return null; if (k >= a.length) return [b[k], b[k + 1]]; return [lerp(a[k], b[k], u - i), lerp(a[k + 1], b[k + 1], u - i)];
}
function actors_toMouth(x, y, k, i) {   // washed out: into the middle of the hole, up through the opening, into the suction tip
  const e = k * k * (1.6 - .6 * k), m = 1 - e, X1 = G.cx + (x - G.cx) * .25 + (hash(i, 40) - .5) * 24, Y1 = y - 14, X2 = 104 + (hash(i, 41) - .5) * 26, Y2 = 118 - hash(i, 42) * 26;
  return [m * m * m * x + 3 * m * m * e * X1 + 3 * m * e * e * X2 + e * e * e * ACTORS_MOUTH[0], m * m * m * y + 3 * m * m * e * Y1 + 3 * m * e * e * Y2 + e * e * e * ACTORS_MOUTH[1]];
}
function actors_swarm(g, t) {
  if (!(t >= T.teaser && t < T.sugar || t >= ACTORS_T0 && t < 21)) return;
  const S = actors_sim(), st = t < T.sugar ? t + 14.55 : t, h = hole(t);
  for (const l of S.links) if (st < l.end && st > l.t0 + .5 && l.a.dead > st && l.b.dead > st && !l.a.rod) { const a = actors_at(l.a, st), b = actors_at(l.b, st); if (a && b) line(g, a[0], a[1], b[0], b[1], ACTORS_PAL[l.a.pal][0], 3); }
  for (let n = S.P.length - 1; n >= 0; n--) {
    const p = S.P[n]; if (p.born > st) continue;
    if (p.dead <= st) {
      const k = (st - p.dead) / (.62 + hash(p.i, 43) * .2); if (k >= 1 || p.rod === 2) continue;
      const o = actors_at(p, p.dead), q = actors_toMouth(o[0], o[1], k, p.i), sz = k > .75 ? lerp(p.r * 2, 2, (k - .75) * 4) : p.r * 2, w = Math.max(2, Math.round(sz));
      if (q[1] > G.enamel) { const m = Math.max(0, holeHalf(q[1], h) - 4); q[0] = clamp(q[0], G.cx - m, G.cx + m); }
      if (p.rod && w > 5) actors_rod(g, q[0], q[1], k * 9 + p.i, 6, 3.6, k < .12 ? p.pal : 3); else actors_coccus(g, q[0], q[1], w, w, k < .12 ? p.pal : 3); continue;
    }
    const q = actors_at(p, st); if (!q) continue; const o = actors_at(p, st - .067) || q, sp = Math.hypot(q[0] - o[0], q[1] - o[1]);
    if (p.rod === 2) continue;
    if (p.rod) {
      const m = actors_at(p.mate, st); if (!m) continue; const a = Math.atan2(m[1] - q[1], m[0] - q[0]);
      for (let k = 1; k < 9; k++) { const w = Math.sin(st * 16 - k * .9 + p.i) * Math.min(2, k * .4), x = q[0] - Math.cos(a) * (3 + k) - Math.sin(a) * w, y = q[1] - Math.sin(a) * (3 + k) + Math.cos(a) * w; if (y < G.enamel ? true : Math.abs(x - G.cx) < holeHalf(y, h)) px(g, x, y, 1, 1, ACTORS_PAL[p.pal][k > 5 ? 2 : 3]); }   // swimming tail
      actors_rod(g, (q[0] + m[0]) / 2, (q[1] + m[1]) / 2, a, 8, 3.8, p.pal); continue;
    }
    const D = Math.round((p.pin === actors_hero ? 5 : p.r) * 2), pulse = Math.sin(st * (5 + hash(p.i, 50) * 2) + p.i), sq = pulse > .6 ? 1 : pulse < -.6 ? -1 : 0, up = sp > 3.2 && Math.abs(q[1] - o[1]) > Math.abs(q[0] - o[0]) ? -1 : 0;
    actors_coccus(g, q[0], q[1] - (sq < 0 ? .5 : 0), D + 1 + (up || Math.max(0, sq)), D + 1 - (up || -Math.min(0, sq)), p.pal);
  }
}

// ---- acid ----
function actors_acid(g, t) {
  const tea = t >= T.teaser && t < T.sugar, h = hole(t); if (!tea && (t < 6.9 || t > 20)) return;
  const S = actors_sim(), acidX = 137, etch = ramp(t, 7.2, 8.8) * (1 - ramp(t, 9.6, 10.1));
  if (etch > 0) {   // glowing burn on the enamel
    const W = Math.round(3 + etch * 9); for (let d = -W; d <= W; d++) { const e = 1 - Math.abs(d) / (W + 1), w = Math.sin(d * .9 + t * 7) * .6; px(g, acidX + d, G.enamel - Math.round(e * 2 * etch + w * .5), 1, Math.round(1 + e * 2), ACTORS_ACID[e > .5 ? 3 : 2]); for (let y = 1; y < 6 * e * etch; y++) if (actors_dith(acidX + d, y, e * .9 - y * .1)) px(g, acidX + d, G.enamel + y, 1, 1, ACTORS_ACID[y < 3 ? 3 : 1]); }
  }
  const pool = tea ? 1 : ramp(t, 9.8, 11.5) * (1 - ramp(t, 18.6, 19.4));
  if (pool > 0 && h.depth > 176) {
    const f = actors_floor(h, 1); for (let d = -70; d <= 70; d++) { const fy = f.lo[Math.abs(d)]; if (fy < h.depth - 16 || fy < 0) continue; const n = Math.round((1.8 + Math.sin(d * .35 + t * 3) + Math.sin(d * .8 - t * 5) * .5) * pool); if (n > 0) { px(g, G.cx + d, fy - n + 1, 1, n, ACTORS_ACID[2]); px(g, G.cx + d, fy - n + 1, 1, 1, ACTORS_ACID[(d + Math.floor(t * 6)) % 5 ? 3 : 4]); } }
  }
  const tick = t * 9 | 0;   // sizzle bubbles: a slot is born every 1/9 s and lives .8 s
  if (tea || t < 18.7) for (let k = tick - 7; k <= tick; k++) for (let j = 0; j < 2; j++) {
    const b = k / 9, u = (t - b) / .8; if (!tea && b < 7.3 || u >= 1 || u < 0) continue; const deep = tea || b > 10, hb = hole(b), w = deep ? hb.wMid * .8 : 9, bx = (deep ? G.cx : acidX) + (hash(k, j) - .5) * 2 * w;
    let by = G.enamel; if (deep) by = actors_floor_y(hb, Math.abs(bx - G.cx)); if (by < 0) continue;
    actors_bubble(g, bx + Math.sin(u * 9 + k) * 1.5, by - 2 - u * 17, (1 + hash(k, j + 5) * 2) * Math.sin(Math.PI * Math.min(1, u + .15)), ACTORS_ACID[3]);
  }
  if (!tea) for (const d of S.drops) {
    if (t < d.te || t > d.tl + .35) continue;
    if (t < d.src) { const p = d.main ? actors_dripper(t) : actors_at(d.p, t); actors_drop(g, p[0], p[1] + (d.main ? 6 : 5), (t - d.te) / .22 * .8); }
    else if (t < d.tl) { const u = t - d.src; actors_drop(g, d.x, Math.min(d.gy - 2, d.y + 260 * u * u), 1); }
    else { const u = t - d.tl; for (let k = 0; k < 7; k++) { const a = (k - 3) * 11; let x = d.x + a * u * 2.2, y = d.gy - 1 - (50 + 40 * hash(k, d.te)) * u + 260 * u * u; if (y > d.gy) y = d.gy; px(g, x, y, u < .2 ? 2 : 1, u < .2 ? 2 : 1, ACTORS_ACID[u < .12 ? 4 : 3]); } }
  }
}
function actors_floor_y(h, d) { for (let y = Math.floor(h.depth) - 1; y > G.enamel; y--) if (holeHalf(y, h) >= d + 1) return y; return -1; }

// ---- crumbs of tooth breaking off ----
const ACTORS_BREAK = [...Array.from({ length: 20 }, (_, i) => ({ t: 9.75 + i * .14, i, pal: ACTORS_IVORY })), ...Array.from({ length: 24 }, (_, i) => ({ t: 12.6 + i * .2, i: i + 40, pal: ACTORS_BROWN }))];
function actors_break(g, t) {
  for (const c of ACTORS_BREAK) {
    const life = c.i < 40 ? 2.1 : 1.5, u = t - c.t; if (u < 0 || u > life || t > 19) continue;
    const h0 = hole(c.t), sd = hash(c.i, 2) < .5 ? -1 : 1, top = c.i < 40 ? G.enamel : G.dentin, y0 = top + 3 + hash(c.i, 3) * Math.max(1, h0.depth - top - 8), w0 = holeHalf(y0, h0), h = hole(t);
    const s = (2.4 + hash(c.i, 4) * 2.2) * Math.min(1, .4 + u * 5) * (1 - ramp(u, life - .5, life)), y = y0 + 9 * u - (c.i < 40 ? 62 : 38) * u * u * (c.i < 40 ? 1 : .8), dx = sd * w0 * (1 - .75 * ramp(u, 0, .8)) + Math.sin(u * 3 + c.i) * 4 * Math.min(1, u) + (y < 165 ? (hash(c.i, 5) - .5) * (165 - y) * .9 : 0), m = y > G.enamel ? Math.max(0, holeHalf(y, h) - s) : 999;
    actors_chunk(g, G.cx + clamp(dx, -m, m), y, s, u * (2 + hash(c.i, 6) * 3) * sd, c.pal, c.i);
  }
}

// ---- pain ----
const ACTORS_PULSES = [15.6, 16.15, 16.6, 16.97, 17.27, 17.52, 17.73], ACTORS_TEASE = [2.2, 2.42, 2.64, 2.86, 3.08], ACTORS_RUN = .36;
function actors_nerveAt(k) {
  const N = typeof TOOTH_NERVE !== 'undefined' ? TOOTH_NERVE : [[150, 560], [146, 500], [138, 450], [141, 400], [135, 352]]; if (!actors_nerveAt.len) { actors_nerveAt.cum = [0]; for (let i = 1; i < N.length; i++) actors_nerveAt.cum.push(actors_nerveAt.cum[i - 1] + Math.hypot(N[i][0] - N[i - 1][0], N[i][1] - N[i - 1][1])); actors_nerveAt.len = actors_nerveAt.cum[N.length - 1]; }
  const C = actors_nerveAt.cum, d = clamp(k) * actors_nerveAt.len; let i = 1; while (i < N.length - 1 && C[i] < d) i++; const u = (d - C[i - 1]) / Math.max(.001, C[i] - C[i - 1]); return [lerp(N[i - 1][0], N[i][0], u), lerp(N[i - 1][1], N[i][1], u)];
}
function actors_bolt(g, x, y, a, len, seed) {
  const pts = [[x, y]], n = 5; for (let k = 1; k <= n; k++) { const o = (k % 2 ? 1 : -1) * (2 + hash(seed, k) * 3) * Math.min(1, len / 26) * (k < n ? 1 : 0), d = len * k / n; pts.push([x + Math.cos(a) * d - Math.sin(a) * o, y + Math.sin(a) * d + Math.cos(a) * o]); }
  for (const [c, w, o] of [['#b0420c', 5, -2], ['#ffb21e', 3, -1], ['#fffbd8', 1, 0]]) for (let k = 0; k < n; k++) { const W = k > n - 2 ? Math.max(1, w - 2) : w; line(g, pts[k][0] + (W < w ? o + 1 : o), pts[k][1] + (W < w ? o + 1 : o), pts[k + 1][0] + (W < w ? o + 1 : o), pts[k + 1][1] + (W < w ? o + 1 : o), c, W); }
}
function actors_pain(g, t) {
  const tea = t >= T.teaser && t < T.sugar; if (!tea && (t < 15.6 || t > 18.4)) return;
  const [ex, ey] = actors_nerveAt(1);
  (tea ? ACTORS_TEASE : ACTORS_PULSES).forEach((p, n) => {
    const u = (t - p) / ACTORS_RUN; if (u < 0) return;
    for (let j = 30; j >= 0; j--) {   // white-hot front with a crackling gold tail
      const k = u - j * .012; if (k < 0 || k > 1) continue; const q = actors_nerveAt(k), f = Math.floor(t * 30), r = j < 4 ? 4 : j < 14 ? 3 : 2;
      disc(g, q[0], q[1], r + 1, j < 14 ? '#ff9a12' : '#e8780c'); disc(g, q[0], q[1], r - 1, j < 14 ? '#fffbe0' : '#ffe56a');
      if (j % 3 === 0) px(g, q[0] + (hash(j, f) < .5 ? -1 : 1) * (6 + hash(j, f + 9) * 7), q[1] + hash(j, f + 5) * 6, j < 12 ? 2 : 1, j < 12 ? 2 : 1, '#ffd84a');
    }
    if (u < 1) { const q = actors_nerveAt(u); actors_star(g, q[0], q[1], 6 + (Math.floor(t * 30) % 2), '#ffffff', '#ffe25a'); }
    const v = (t - p - ACTORS_RUN) / .26; if (v < 0 || v > 1) return;   // arrival: bolts burst from the pulp top, then shorten
    const f = Math.floor((t - p) * 15), L = 40 * Math.min(1, .5 + v * 3);
    if (v < .8) for (const [k, a] of [[0, 2.95], [1, -2.1], [2, -1.0], [3, .2]]) if ((k + n) % 2 || n > 3 && v < .4) actors_bolt(g, ex + Math.cos(a) * 7, ey + Math.sin(a) * 5, a + (hash(n, k) - .5) * .3, L * (k === 1 || k === 2 ? .62 : 1), f + k * 9 + n * 31);
    actors_star(g, ex, ey, 9 * (1 - v), '#ffffff', '#ffe25a');
  });
}

// ---- dentist's tools: turned parts drawn from the tip up, leaned by shifting whole rows ----
const ACTORS_LUM = [[-1, .08], [-.8, .45], [-.5, 1], [-.25, .72], [.1, .42], [.45, .16], [.75, .5], [1, .1]];
function actors_tool(key, H, parts) {   // parts: [v0, v1, centre0, centre1, half0, half1, ramp, pattern]; v = px above the tip
  return actors_spr(key, 64, H, (dx, dy, ix, iy) => {
    const v = H - 1 - iy; let col = null;
    for (const [a, b, c0, c1, h0, h1, pal, pat] of parts) {
      if (v < a || v >= b) continue; const k = (v - a) / Math.max(1, b - a - 1), c = lerp(c0, c1, k), hw = lerp(h0, h1, k), x = ix - 32 - c; if (Math.abs(x) > hw + .3) continue;
      if (Math.abs(x) > hw - .7 && hw > 1.6) { col = pal[0]; continue; }
      const u = x / Math.max(1, hw); let i = 1; while (i < ACTORS_LUM.length - 1 && ACTORS_LUM[i][0] < u) i++; const A = ACTORS_LUM[i - 1], B = ACTORS_LUM[i]; let l = lerp(A[1], B[1], (u - A[0]) / (B[0] - A[0]));
      if ((v === a || v === b - 1) && b - a > 3) l *= .35;
      if (pat === 'knurl') l *= ((ix + v) % 4 < 2) === ((ix - v + 400) % 4 < 2) ? 1.15 : .45; if (pat === 'rib') l *= v % 4 < 2 ? 1 : .4;
      col = actors_tone(pal, l, ix, iy);
    }
    return col;
  });
}
function actors_lean(g, s, x, y, lean, top = -ACTORS_OY) {   // tip of the sprite at (x, y)
  const H = s.height; x = Math.round(x); y = Math.round(y);
  for (let v = 0; v < H; v += 1) { if (y - v < top) break; g.drawImage(s, 0, H - 1 - v, 64, 1, x - 32 + Math.round(lean * v), y - v, 64, 1); }
}
const actors_drillTex = () => actors_tool('drill', 380, [[10, 30, 0, 0, 1.6, 1.6, ACTORS_STEEL], [24, 30, 0, 0, 3, 3, ACTORS_STEEL], [30, 33, 0, 0, 7, 8.5, ACTORS_DARK], [44, 74, 6, 15, 6.5, 6.5, ACTORS_STEEL], [33, 58, 0, 0, 10, 10, ACTORS_STEEL], [37, 39, 0, 0, 10, 10, ACTORS_DARK], [52, 54, 0, 0, 10, 10, ACTORS_BLUE], [58, 62, 0, 0, 9, 6.5, ACTORS_STEEL],
  [74, 90, 15, 16, 6.5, 9, ACTORS_STEEL], [90, 94, 16, 16, 9.5, 9.5, ACTORS_BLUE], [94, 150, 16, 16, 10, 11, ACTORS_STEEL, 'knurl'], [150, 154, 16, 16, 11.5, 11.5, ACTORS_DARK], [154, 215, 16, 16, 11, 11, ACTORS_STEEL], [178, 181, 16, 16, 11, 11, ACTORS_BLUE], [215, 232, 16, 16, 12, 12, ACTORS_DARK, 'rib'], [232, 380, 16, 16, 7, 7, ACTORS_DARK, 'rib']]);
const actors_suckTex = () => actors_tool('suck', 260, [[0, 5, 0, 0, 7, 7, ACTORS_BLUE], [5, 60, 0, 0, 6, 6, ACTORS_STEEL], [60, 66, 0, 0, 8, 8, ACTORS_DARK], [66, 130, 0, 0, 8, 8.5, ACTORS_STEEL, 'rib'], [130, 260, 0, 0, 9, 9, ACTORS_DARK, 'rib']]);
const actors_syrTex = () => actors_tool('syr', 380, [[0, 22, 0, 2, 1.7, 2, ACTORS_STEEL], [22, 46, 2, 5, 2.2, 3.4, ACTORS_STEEL], [46, 60, 5, 6, 4.5, 6, ACTORS_DARK], [60, 64, 6, 6, 8, 8, ACTORS_STEEL], [64, 140, 6, 6, 9, 9, ACTORS_STEEL], [74, 128, 6, 6, 6, 6, ACTORS_IVORY.concat('#ffffff')], [92, 94, 6, 6, 6, 6, ACTORS_BROWN.concat('#fff')], [110, 112, 6, 6, 6, 6, ACTORS_BROWN.concat('#fff')], [140, 147, 6, 6, 15, 15, ACTORS_STEEL], [147, 210, 6, 6, 3.5, 3.5, ACTORS_STEEL], [210, 380, 6, 6, 9, 9, ACTORS_BLUE, 'rib']]);
const actors_lightTex = on => actors_tool('light' + on, 380, [[0, 4, 0, 0, 6, 6, on ? ['#9fe4ff', '#c8f2ff', '#e4faff', '#fff', '#fff', '#fff', '#fff'] : ACTORS_BLUE], [4, 34, 0, -2, 5.5, 5.5, on ? ACTORS_BLUE : ACTORS_DARK], [34, 58, -2, -7, 5.5, 8, ACTORS_DARK], [58, 64, -7, -7, 10, 10, ACTORS_STEEL], [64, 160, -7, -7, 11, 11, ACTORS_STEEL], [84, 100, -7, -7, 4, 4, ACTORS_BLUE], [118, 146, -7, -7, 11, 11, ACTORS_DARK, 'knurl'], [160, 380, -7, -7, 9, 9, ACTORS_DARK, 'rib']]);
const actors_cupTex = f => actors_tool('cup' + f, 330, [[0, 9, 0, 0, 9, 6, ACTORS_RUBBER], [2, 8, -5 + f * 3, -4 + f * 3, 1, 1, ACTORS_BLUE], [9, 14, 0, 0, 5, 5, ACTORS_STEEL], [14, 22, 0, 0, 2, 2, ACTORS_STEEL], [22, 42, 0, 0, 9, 9, ACTORS_STEEL], [27, 29, 0, 0, 9, 9, ACTORS_BLUE], [36, 60, 5, 13, 6, 6, ACTORS_STEEL], [60, 74, 13, 14, 6, 9, ACTORS_STEEL], [74, 78, 14, 14, 10, 10, ACTORS_RUBBER], [78, 140, 14, 14, 10, 10, ACTORS_STEEL, 'knurl'], [140, 330, 14, 14, 11, 11, ACTORS_STEEL]]);

function actors_drill(g, t) {
  if (t < 18 || t >= 21.4) return;
  const [bx, by] = actors_burr(t), h = hole(t), cut = t > 18.5 && t < 20.6;
  for (let k = Math.floor((t - .75) * 26); k <= t * 26; k++) {   // tooth debris and spray droplets, sucked up
    const b = k / 26, u = (t - b) / (.55 + hash(k, 70) * .2); if (b < 18.52 || b > 20.5 || u < 0 || u >= 1) continue;
    const o = actors_burr(b), sx = hash(k, 71) < .5 ? -1 : 1, q = actors_toMouth(o[0] + sx * 6, o[1], u, k + 900); if (q[1] > G.enamel) { const m = Math.max(0, holeHalf(q[1], h) - 3); q[0] = clamp(q[0], G.cx - m, G.cx + m); }
    if (k % 3) actors_chunk(g, q[0], q[1], (1.8 + hash(k, 72) * 1.8) * (1 - ramp(u, .8, 1)) + .3, u * 8 + k, o[1] < 215 && k % 4 ? ACTORS_IVORY : ACTORS_BROWN, k); else actors_bubble(g, q[0], q[1], 2 * (1 - u * .6), '#7cc8ea');
  }
  const lean = clamp((130 - bx) / Math.max(60, by - 140), -.32, .32), jit = cut ? Math.floor(t * 60) % 2 : 0;
  const sk = ramp(t, 18.15, 18.55) * (1 - ramp(t, 20.95, 21.35)); actors_lean(g, actors_suckTex(), lerp(20, ACTORS_MOUTH[0], sk), lerp(-30, ACTORS_MOUTH[1], sk), -.22);
  actors_lean(g, actors_drillTex(), bx + jit, by + 6, lean);
  for (let k = Math.floor((t - .3) * 200); k <= t * 200; k++) {   // water jet: from the head to the burr, bursting into mist
    const b = k / 200, u = (t - b) / .28; if (b < 18.42 || b > 20.58 || u < 0 || u >= 1) continue; const o = actors_burr(b), sd = k % 2 ? 1 : -1; let x, y;
    if (u < .4) { const w = u / .4; x = bx + sd * lerp(8, 3, w) + lean * 28; y = by - 24 + w * 26; } else { const w = (u - .4) / .6, a = hash(k, 73) * Math.PI; x = lerp(bx, o[0], .3) + Math.cos(a) * w * 34; y = by + 2 - Math.sin(a) * w * 26 + w * w * 14; }
    if (y > G.enamel) { const m = holeHalf(y, h) - 1; if (Math.abs(x - G.cx) > m) continue; } px(g, x, y, u < .75 ? 2 : 1, u < .4 ? 3 : u < .75 ? 2 : 1, ['#e8fbff', '#9adcf4', '#58b4dc'][k % 3]);
  }
  const turn = t > 18.2 ? Math.floor(t * 30) % 6 : 0;
  actors_put(g, actors_spr('burr' + turn, 17, 17, (dx, dy, ix, iy) => {   // fluted steel ball: bright cutting edges wind round it
    const d = Math.hypot(dx, dy); if (d > 8.2) return null; if (d > 7.1) return '#0e1820';
    const f = ((Math.asin(clamp(dx / Math.sqrt(Math.max(1, 62 - dy * dy)), -1, 1)) * 5.4 + dy * .55 + turn) % 6 + 6) % 6, l = .62 - (dx * .5 + dy * .75) / 8 * .5;
    return Math.hypot(dx + 3, dy + 3.5) < 1.5 ? '#ffffff' : actors_tone(ACTORS_STEEL, f < 1.6 ? l - .45 : f < 3 ? l + .3 : l, ix, iy);
  }), bx + jit, by);
}
const actors_fillY = t => typeof tooth_fillY === 'function' ? tooth_fillY(t) : lerp(hole(t).depth, G.enamel, fillK(t));
const ACTORS_CURE = [22.0, 22.8, 23.6], ACTORS_CURELEN = .35;
function actors_lightPos(t) { const k = ramp(t, 21.45, 21.9) * (1 - ramp(t, 23.96, 24.36)); return [lerp(62, 111, k) + Math.sin(t * 2) * 2, lerp(-30, actors_fillY(t) - 34, k)]; }
function actors_fill(g, t) {
  if (t < 21 || t > 24.4) return;
  const fy = actors_fillY(t), h = hole(t), on = ACTORS_CURE.reduce((m, c) => Math.max(m, Math.min(clamp((t - c) * 15 + .4), clamp((c + ACTORS_CURELEN - t) * 15)) * (t >= c)), 0);
  const [lx, ly] = actors_lightPos(t), L = [Math.round(lx), Math.round(ly)];
  const sk = ramp(t, 21, 21.25) * (1 - ramp(t, 23.6, 23.95)), near = ACTORS_CURE.reduce((m, c) => Math.max(m, ramp(t, c - .22, c) * (1 - ramp(t, c + .3, c + .5))), 0) * (t > 21.5);
  const w = Math.max(6, holeHalf(clamp(fy - 4, 172, h.depth - 10), h, 0) - 9), left = lerp(-w, Math.min(w, 14), Math.max(near, ramp(t, 21.5, 21.8) * .45)), sx = G.cx + lerp(left, w, .5 + .5 * Math.sin((t - 21.2) * TAU / .8 - 1.2)), sy = lerp(-30, fy - 2, sk);
  if (on > 0) for (let y = L[1] + 1; y <= fy + 7; y++) for (let x = -44; x <= 44; x++) {   // blocky blue cone
    const X = L[0] + x, d = y - L[1], hw = (6 + Math.floor(d / 4) * 3) * on; if (Math.abs(x) > hw || y > G.enamel && Math.abs(X - G.cx) >= holeHalf(y, h)) continue;
    const e = 1 - Math.abs(x) / (hw + 2); if (y <= fy + 1) px(g, X, y, 1, 1, e > .72 ? '#c8f2ff' : e > .4 ? '#4fb0f6' : '#1c62cc'); else if (e > (y - fy) * .12) px(g, X, y, 1, 1, '#a9e2fb');   // three hard bands of light, soaking into the resin
  }
  if (sk > .98 && t < 23.6) { const m = Math.max(4, w); for (let d = -7; d <= 7; d++) { const x = sx + d, H = Math.round(Math.sqrt(49 - d * d) * .6); if (Math.abs(x - G.cx) < m + 6) px(g, x, fy - H, 1, H + 1, H > 2 && d < 0 ? '#fff6dc' : '#ecd9ae'); } }   // fresh bead of resin
  actors_lean(g, actors_syrTex(), sx, sy, clamp((150 - sx) / Math.max(60, sy - 120), -.1, .3));
  actors_lean(g, actors_lightTex(on > .5 ? 1 : 0), L[0], L[1], -.13);
  if (on > .5) { px(g, L[0] - 8, L[1] - 1, 17, 1, '#bff0ff'); actors_star(g, L[0], L[1], 9, '#ffffff', '#8fdcff'); }
}

// ---- sealed ----
const ACTORS_BUMPS = [25.8, 25.93];
function actors_sealed(g, t) {
  if (t < 24.4 || t >= T.out) return;
  if (t < 25.75) {
    const k = ramp(t, 24.62, 25.38), a = ramp(t, 24.4, 24.62), b = ramp(t, 25.4, 25.72), x = lerp(G.cx - 50, G.cx + 50, k), y = lerp(-40, G.enamel, a * (1 - b));
    actors_lean(g, actors_cupTex(Math.floor(t * 24) % 4), x, y - 1, -.06);
    if (a === 1 && b === 0) for (let i = 0; i < 9; i++) { const u = (t * 5 + i / 9) % 1, s = i % 2 ? 1 : -1; px(g, x + s * (9 + u * 14), G.enamel - 1 - Math.sin(u * Math.PI) * (4 + hash(i, 3) * 8), 2, 1, i % 3 ? '#d8fff6' : '#7fe6d6'); }
  }
  for (let i = 0; i < 16; i++) { const x = 84 + hash(i, 90) * 102, b = Math.max(24.75 + (x - 84) / 102 * .65, 24.8 + i * .09), u = (t - b) / .5; if (u > 0 && u < 1) actors_star(g, x, G.enamel - 1 - (i % 3 ? hash(i, 91) * 26 : 0), (3 + hash(i, 92) * 6) * Math.sin(u * Math.PI), '#ffffff', i % 2 ? '#8fe9ff' : '#ffeaa0'); }
  ACTORS_BUMPS.forEach((c, i) => {   // drop in, squash on the glassy surface, skid off sideways
    const u = t - c, sd = i ? 1 : -1, x0 = G.cx + sd * 13; if (u < -1) return;
    const hop = u < 0 ? 0 : Math.max(0, 80 * u - 420 * u * u), x = u < 0 ? x0 - sd * u * 26 : x0 + sd * (30 * u + 330 * u * u), y = G.enamel - 5 - (u < 0 ? u * u * 175 - u * 30 : hop), sq = Math.abs(u) < .05 ? 4 : u > .19 ? 1 : 0;
    actors_coccus(g, x - sd * 7, y - (u < 0 ? 4 : 0) + sq / 2, 9 + sq / 2, 9 - sq, i ? 2 : 0); actors_coccus(g, x, y + sq / 2, 10 + sq, 10 - sq, i ? 2 : 0);
    if (u > 0 && u < .25) for (let k = 0; k < 5; k++) px(g, x0 + (k - 2) * (3 + u * 40), G.enamel - 2 - u * 30 * (1 + k % 2), 2, 1, '#d8fbff');
  });
}

const ACTOR_TARGETS = {
  sugar: t => actors_sugarPos(ACTORS_SUGAR[0], t).slice(0, 2),
  bacteria: t => { if (t > 9.6) { const S = actors_sim(); return actors_at(S.P[0], t); } const q = actors_hero(t); if (t >= ACTORS_T0 + .2) { actors_sim(); return actors_at(ACTORS_SIM.P[0], t) || q; } return q; },
  acid: t => [lerp(137, G.cx, ramp(t, 9.5, 10)), Math.max(G.enamel, hole(t).depth - 2)],
  drill: t => { const [x, y] = actors_burr(t); return [x - 6, y - 36]; },   // the head: the dot must not cover the burr
  light: t => { const [x, y] = actors_lightPos(t); return [x - 4, y - 18]; },   // the barrel: keeps the glowing tip free
};
let ACTORS_LAYER = null;
function drawActors(g, t) {
  if (t < T.teaser || t >= T.out) return;
  if (!ACTORS_LAYER) { ACTORS_LAYER = document.createElement('canvas'); ACTORS_LAYER.width = PW; ACTORS_LAYER.height = ACTORS_H; }
  const c = ACTORS_LAYER.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, PW, ACTORS_H); c.translate(0, ACTORS_OY); c.imageSmoothingEnabled = false;
  actors_film(c, t); actors_drawSugar(c, t); actors_break(c, t); actors_swarm(c, t); actors_acid(c, t); actors_pain(c, t); actors_drill(c, t); actors_fill(c, t); actors_sealed(c, t);
  const s = g.imageSmoothingEnabled; g.imageSmoothingEnabled = false; g.drawImage(ACTORS_LAYER, 0, -ACTORS_OY); g.imageSmoothingEnabled = s;
}
