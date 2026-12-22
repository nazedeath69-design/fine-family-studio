// "Inside the Toaster": Nib is stuck in the slot with a slice of the loaf he fell from. Cutaway, y grows downwards; the kitchen is above.
const BT = 60 / 128, DROP = 2.4, bar = n => DROP + n * 4 * BT;           // 16 bars = 30 s, bar 0 at 2.4 s
const O = { bread: 1.55, down: bar(0), mom: bar(1), hot: bar(2.5), brown: bar(4), smoke: bar(6), stuck: bar(8), charge: bar(10), pop: bar(11), hand: bar(12.75), grab: bar(13.25), taken: bar(13.75), fall: bar(14.25), land: 29.95 };
const CX = 156, FL = 336, SLOT = 62, UP = 104, RISE = 590, TOP = -620, WH = 1140;   // slot floor, slot rim, lifter travel, flight height, world top and height
Object.assign(PAL, { toast: R('#140b0a #35190f #6b3517 #a8622a #d99a50 #f3cd8c #ffeec8'), glow: R('#120d10 #26141a #4f1c1c #8f2c1a #d2521d #f8943a #ffd773'), wire: R('#33282c #6a1f1a #c42f1a #ff6a22 #ffc04a #fff6c8'), body: R('#0c3a40 #14626a #1f9298 #56c4bd #a9efe0'),
  steel: R('#141a22 #2b3540 #52606e #8796a3 #bccad3 #f0f7fa'), wall: R('#1b1530 #2a2046 #3b2d5e #503d77'), sky: R('#ff7a4a #ff9f5a #ffc475 #ffe3a1'), wood: R('#2b150d #472414 #6a3a1f #8d5430 #b0733f'), skin: R('#7d3b26 #b0613c #d98a5a #f3b184 #ffd4ae #ffe9d2') });
const heat01 = t => t < O.down || t >= O.fall ? 0 : t < O.pop ? .12 * ramp(t, O.down, O.down + .5) + .33 * ramp(t, O.mom, O.hot + 1) + .3 * ramp(t, O.brown, O.smoke) + .25 * ramp(t, O.stuck, O.pop) : 1 - ramp(t, O.pop, O.taken);
const brown = t => t < O.mom ? 0 : .3 * ramp(t, O.mom, O.brown) + .3 * ramp(t, O.brown, O.smoke) + .22 * ramp(t, O.smoke, O.charge);
const powerK = t => t < O.charge ? 0 : t < O.pop ? ramp(t, O.charge, O.pop - .1) : 1 - ramp(t, O.hand, O.grab);
const lifter = t => {   // 0 pressed down .. 1 up: slams down on the first beat, strains while jammed, springs up on the drop
  if (t >= O.fall) return 1; if (t < O.down) return t < O.down - .16 ? 1 : 1 - ((t - O.down + .16) / .16) ** 2; if (t < O.stuck) return 0;
  if (t < O.pop) { const k = t < O.charge ? .035 : .035 + .05 * ramp(t, O.charge, O.pop); return k * (.5 + .5 * Math.sin(t * TAU * 11)); } const u = t - O.pop; return u < .06 ? u / .06 : 1 + .1 * Math.exp(-u * 7) * Math.sin(u * 48); };
const fly = t => RISE * (1 - (1 - clamp((t - O.pop) / 2.6)) ** 3);        // height above the slot floor
function breadAt(t) {   // {x, y of the bottom edge, a}
  if (t < O.bread) return null; if (t < O.down) { const u = clamp((t - O.bread) / .3); return { x: CX, y: FL - lifter(t) * UP - (1 - u * u) * 330, a: 0 }; } if (t < O.pop) return { x: CX, y: FL - lifter(t) * UP, a: 0 };
  const f = fly(t), k = ramp(t, O.pop, O.pop + 1.6), h = Math.sin((t - O.pop) * TAU / (BT * 8)) * 5 * k; if (t < O.grab) return { x: CX, y: FL - f + h, a: k * TAU + Math.sin((t - O.pop) * TAU / (BT * 8)) * .1 * k }; const u = clamp((t - O.grab) / (O.taken - O.grab)); return u < 1 ? { x: CX + 330 * u * u, y: FL - f + h * (1 - u) - 40 * u * u, a: TAU + Math.sin((O.grab - O.pop) * TAU / (BT * 8)) * .1 + u * .5 } : null;
}
const sinceKick = t => KICKS.reduce((m, k) => Math.min(m, (t - k + DUR) % DUR), 9);
function nibAt(t) {
  if (t < O.pop) { const u = sinceKick(t), h = t > O.hot && t < O.charge ? 13 * Math.sin(Math.PI * clamp(u / .3)) : 0, side = t < O.down ? 0 : t < O.mom ? 0 : t < O.hot ? -34 : t < O.stuck ? -34 + 68 * smooth(Math.sin((t - O.hot) / (BT * 16) * TAU) * -.5 + .5) : t < O.charge ? lerp(-34 + 68 * smooth(Math.sin((O.stuck - O.hot) / (BT * 16) * TAU) * -.5 + .5), 78 + (Math.floor(t * 12) & 1) * 3, ramp(t, O.stuck, O.stuck + .8)) : 78 * (1 - ramp(t, O.charge, O.charge + .5)); return { x: CX + side * (t < O.hot ? ramp(t, O.mom - .4, O.mom) : 1), y: FL - h - lifter(t) * (t > O.stuck ? UP : 0) }; }
  const f = fly(t) + 126 * ramp(t, O.pop + .1, O.pop + .6); if (t < O.fall) { const h = Math.sin((t - O.pop) * TAU / (BT * 8)) * 5 * ramp(t, O.pop, O.pop + 1.6); return { x: CX, y: FL - f + (t < O.grab ? h : lerp(h, 6, ramp(t, O.grab, O.grab + .2))) }; }
  const u = clamp((t - O.fall) / (O.land - O.fall)); return { x: CX, y: lerp(FL - RISE - 120, FL, u * u) };
}

// ---- painted once ----
let ART;
const inShell = (x, y, m) => { const x0 = 22 + m, x1 = 290 - m, y0 = 44 + m, r = 46 - m; if (x < x0 || x > x1 || y < y0 || y > 392 - m) return false; const dx = x < x0 + r ? x0 + r - x : x > x1 - r ? x - x1 + r : 0, dy = y < y0 + r ? y0 + r - y : 0; return dx * dx + dy * dy <= r * r; };
function buildArt() {
  const A = {}; A.back = sprite(312, WH, g => {
    g.translate(0, -TOP);
    for (let y = TOP; y < 520; y++) for (let x = 0; x < 312; x++) { let c;
      if (y > 404) c = y < 412 ? tone(PAL.wood, .98 - (y - 404) * .02, x, y) : tone(PAL.wood, .62 - (y - 412) / 260 + Math.sin(y * .5 + Math.sin(x * .02) * 4) * .13 - ((y - 412) % 46 < 2 ? .5 : 0), x + 400, y);
      else { const row = Math.floor((y + 900) / 22), bx = (x + (row & 1) * 22) % 44; c = bx < 2 || (y + 900) % 22 < 2 ? PAL.wall[0] : tone(PAL.wall, .5 + hash(row, Math.floor((x + (row & 1) * 22) / 44)) * .22 + (bx < 4 || (y + 900) % 22 < 4 ? .22 : 0) + (y < 0 ? .12 : 0), x, y + 900); }   // brick tiles
      px(g, x, y, 1, 1, css(c)); }
    const wy = -470, wh = 300; px(g, 34, wy - 10, 244, wh + 20, '#0c0918'); px(g, 36, wy - 8, 240, wh + 16, css(PAL.wood[3])); px(g, 36, wy - 8, 240, 2, css(PAL.wood[4]));   // window: a second sunrise
    for (let y = wy; y < wy + wh; y++) for (let x = 44; x < 268; x++) { const d = Math.hypot(x - CX, y - wy - 236), hill = y > wy + 236 + Math.sin(x * .05) * 8; px(g, x, y, 1, 1, hill ? css(tone(PAL.lettuce, .5 - (y - wy - 236) / 160, x, y + 900)) : d < 34 ? '#fff6d0' : css(tone(PAL.sky, .95 - Math.floor(d / 26) * .13, x, y + 900))); }
    for (const [cx0, cy0, s] of [[90, wy + 60, 1], [214, wy + 96, .8]]) for (const [a, b, r] of [[0, 0, 13], [-15, 5, 9], [15, 4, 10], [28, 8, 6]]) { disc(g, cx0 + a * s, cy0 + b * s, r * s, '#ffe9d0'); disc(g, cx0 + a * s, cy0 + b * s - 2, r * s - 2, '#ffffff'); }
    px(g, 153, wy, 6, wh, css(PAL.wood[3])); px(g, 44, wy + 146, 224, 6, css(PAL.wood[3])); px(g, 153, wy, 1, wh, css(PAL.wood[4])); px(g, 26, wy + wh + 8, 260, 12, '#0c0918'); px(g, 28, wy + wh + 9, 256, 9, css(PAL.wood[2])); px(g, 28, wy + wh + 9, 256, 2, css(PAL.wood[4]));
    px(g, 0, -70, 312, 10, '#0c0918'); px(g, 0, -69, 312, 7, css(PAL.wood[2])); px(g, 0, -69, 312, 2, css(PAL.wood[4]));   // shelf with jars, left and right of the flight path
    for (const [x, w, h, c, d] of [[8, 34, 46, '#e4483c', '#8e1f1a'], [48, 26, 34, '#ffcb45', '#b06a10'], [236, 30, 52, '#5cb388', '#17594a'], [272, 32, 38, '#f09da0', '#7a2b40']]) { px(g, x - 1, -71 - h, w + 2, h + 1, '#0c0918'); px(g, x, -70 - h, w, h, c); px(g, x + w - 7, -70 - h, 7, h, d); px(g, x + 3, -66 - h, 3, h - 10, '#ffffff'); px(g, x - 2, -78 - h, w + 4, 9, '#0c0918'); px(g, x - 1, -77 - h, w + 2, 7, css(PAL.wood[3])); px(g, x + 8, -52 - h * .7, w - 18, 14, '#fff6e0'); }
    for (let y = 44; y < 393; y++) for (let x = 22; x < 291; x++) if (inShell(x, y, 0)) {   // enamel shell, front cut away
      if (inShell(x, y, 13) && !(y < 70)) continue; const edge = !inShell(x, y, 2) || (inShell(x, y, 11) && y >= 70); px(g, x, y, 1, 1, css(edge ? PAL.void[0] : tone(PAL.body, .8 - (x - 22) / 420 - (y - 44) / 700 + (!inShell(x, y, 5) ? .22 : 0), x, y))); }
    px(g, 40, 392, 26, 12, '#0c0918'); px(g, 246, 392, 26, 12, '#0c0918');
    for (let y = 57; y < 380; y++) for (let x = 35; x < 278; x++) if (y >= 70 || (x > 58 && x < 254)) if (inShell(x, y, 13) || y < 70) px(g, x, y, 1, 1, css(tone(PAL.steel, .3 - (y - 57) / 1400 + (x % 30 < 2 ? .14 : 0), x, y)));   // hollow of the machine
    px(g, 58, 42, 196, 30, '#0c0918');
    for (const x of [48, 254]) { px(g, x, 40, 10, 34, '#0c0918'); px(g, x + 1, 41, 8, 32, css(PAL.steel[4])); px(g, x + 1, 41, 3, 32, '#fff'); }   // chrome slot rim
  });
  A.bread = [...Array(25).keys()].map(q => sprite(140, 132, g => {   // 25 shades from fresh to burnt
    const b = q / 24, inside = (i, j, m) => { const y = j + 66; if (y < m || y > 131 - m) return false; const lobe = y < 44, w = lobe ? 68 : 60; if (Math.abs(i) > w - m) return false; if (lobe) { const cx = 37, cy = 30, dx = Math.max(0, Math.abs(i) - cx), dy = Math.max(0, cy - y); return dx * dx / ((w - cx - m) ** 2) + dy * dy / ((cy - m) ** 2) <= 1 && !(y > 34 && Math.abs(i) > w - m - (y - 34) * .8); } return !(y > 124 && Math.abs(i) > 58 - m); };
    for (let y = 0; y < 132; y++) for (let x = 0; x < 140; x++) { const i = x - 70, j = y - 66; if (!inside(i, j, 0)) continue; const patch = Math.sin(i * .09 + 2) * Math.sin(j * .11 + 1) * .09, rim = !inside(i, j, 20) ? .12 : 0, big = Math.hypot((x % 23) - 11 - hash(Math.floor(x / 23), Math.floor(y / 19)) * 6, (y % 19) - 9) < 1.3 + hash(Math.floor(x / 23), Math.floor(y / 19) + 40) * 3.4;
      let c = !inside(i, j, 1.5) ? PAL.toast[0] : !inside(i, j, 9) ? tone(PAL.crust, .8 - b * .72 - (i + j) / 520, x, y) : tone(PAL.toast, .99 - b * (.86 + rim + patch) - (big ? .17 : 0) - (i + j) / 1500, x, y); px(g, x, y, 1, 1, css(c)); } }));
  A.hand = sprite(230, 120, g => {   // reaches in from the right, thumb below, fingers on top
    const part = (x0, y0, x1, y1, r) => { for (const [e, m] of [[1.5, 0], [0, 1]]) { const n = Math.ceil(Math.hypot(x1 - x0, y1 - y0)); for (let i = 0; i <= n; i++) { const x = lerp(x0, x1, i / n), y = lerp(y0, y1, i / n); if (!m) disc(g, x, y, r + e, css(PAL.skin[0])); else { disc(g, x, y, r, css(PAL.skin[2])); } } if (m) for (let i = 0; i <= n; i++) { const x = lerp(x0, x1, i / n), y = lerp(y0, y1, i / n); disc(g, x, y - r * .22, r * .74, css(PAL.skin[3])); } if (m) for (let i = 0; i <= n; i++) { const x = lerp(x0, x1, i / n), y = lerp(y0, y1, i / n); disc(g, x, y - r * .5, r * .32, css(PAL.skin[4])); } } };
    part(120, 62, 200, 66, 34); part(26, 96, 110, 84, 12); for (const [y, l] of [[72, 40], [54, 22], [36, 12]]) part(l, y - 6, 108, y, 11); px(g, 18, 26, 9, 9, css(PAL.skin[5])); for (const y of [30, 48, 66]) px(g, 74, y, 2, 9, css(PAL.skin[1]));
    px(g, 176, 14, 54, 104, '#0c0918'); px(g, 178, 16, 52, 100, '#4b6fd0'); px(g, 178, 16, 14, 100, '#8fb0ff'); px(g, 192, 16, 2, 100, '#26408c'); for (let y = 22; y < 116; y += 16) px(g, 198, y, 32, 5, '#3856b0'); });
  ART = A;
}
// ---- hot parts ----
function oven(g, t) {   // back wall lit by the coils: a sun coming up behind the bread
  const h = heat01(t), k = thump(t); if (h <= 0) { for (let y = 72; y < 344; y += 1) px(g, 58, y, 196, 1, css(tone(PAL.glow, .1 + (y % 24 < 2 ? .06 : 0), 0, y))); }
  else for (let y = 72; y < 344; y++) for (let x = 58; x < 254; x++) { const dx = x - CX, dy = y - (FL + 30 - 150 * h), d = Math.hypot(dx, dy), ray = Math.sin(Math.atan2(dy, dx) * 14 + t * TAU / BT / 16) > .25 ? .07 * h : 0; g.fillStyle = css(tone(PAL.glow, h * (1.12 + .1 * k) - d / 330 + ray + .06, x, y)); g.fillRect(x, y, 1, 1); }
  const w = css(tone(PAL.wire, clamp(h * 1.15 + k * .12 * (h > .05 ? 1 : 0)), 2, 2)), hi = css(tone(PAL.wire, clamp(h * 1.15 + .25), 2, 2)), glow = h > .3;
  for (let r = 0; r < 14; r++) { const y = 84 + r * 19; for (let x = 60; x < 252; x += 2) { const yy = y + Math.round(Math.sin(x * .42 + r) * 2); px(g, x, yy + 2, 2, 1, '#120d10'); px(g, x, yy, 2, 2, w); if (glow && x % 12 < 4) px(g, x, yy, 2, 1, hi); } }   // back coils
  for (const x of [58, 247]) for (let y = 74; y < 342; y++) px(g, x, y, 7, 1, css(tone(PAL.steel, (y % 19 < 3 ? .8 : .45) , x, y)));   // ceramic posts
}
function frontCoils(g, t) { const h = heat01(t), w = css(tone(PAL.wire, clamp(h * 1.15 + thump(t) * .1), 2, 2)); for (const s of [-1, 1]) { const x = CX + s * 86; for (let y = 78; y < 330; y++) { const a = Math.sin(y * .5) * 5; px(g, x + a - 2, y, 5, 1, '#120d10'); px(g, x + a - 1, y, 3, 1, w); if (h > .3 && a < 0) px(g, x + a - 1, y, 1, 1, '#fff6c8'); } } }
function tray(g, t) {   // years of crumbs, and later they catch fire
  px(g, 36, 341, 240, 5, '#0c0918'); for (let x = 38; x < 274; x += 6) px(g, x, 341, 4, 3, css(PAL.steel[4])); px(g, 36, 346, 240, 33, '#0d0a10');
  for (let i = 0; i < 150; i++) { const x = 40 + hash(i, 1) * 230, y = 377 - hash(i, 2) * (8 + 14 * Math.sin((x - 36) / 240 * Math.PI)), r = 1.5 + hash(i, 3) * 3; disc(g, x, y, r, css(PAL.toast[1])); disc(g, x - .5, y - .5, r - 1, css(PAL.toast[2 + i % 4])); }
  const f = clamp((heat01(t) - .72) / .2), q = Math.floor(t * 15) % 450; if (f > 0) for (let i = 0; i < 24; i++) { const x = 44 + i * 9.6, h = f * (9 + 20 * hash(i, q)); for (let j = 0; j < h; j++) { const w = (1 - j / h) * 5; px(g, x - w, 374 - j, w * 2, 1, j / h < .35 ? '#fff0a8' : j / h < .7 ? '#ffb02e' : '#f0561d'); } }
}
function lever(g, t) {   // rail, spring, latch and magnet on the right
  const p = lifter(t), y = FL - 4 - p * UP; px(g, 259, 214, 5, 128, '#0c0918'); px(g, 260, 214, 3, 128, css(PAL.steel[4]));
  for (let i = 0; i < 11; i++) { const yy = lerp(212, y - 5, i / 10); px(g, 255, yy, 13, 2, css(PAL.steel[i & 1 ? 5 : 3])); }
  px(g, 252, 326, 20, 14, '#0c0918'); px(g, 253, 327, 18, 12, '#b8322a'); px(g, 253, 327, 18, 3, '#ff7a66');
  px(g, 92, y + 5, 184, 5, '#0c0918'); px(g, 93, y + 6, 182, 3, css(PAL.steel[4])); px(g, 93, y + 6, 182, 1, '#fff'); px(g, 256, y - 5, 48, 12, '#0c0918'); px(g, 257, y - 4, 30, 10, css(PAL.steel[3])); px(g, 284, y - 9, 22, 20, '#0c0918'); px(g, 285, y - 8, 20, 18, '#ff9a3d'); px(g, 285, y - 8, 20, 4, '#ffd98a');
  if (t > O.stuck && t < O.pop && Math.floor(t * 12) % 3 === 0) for (let i = 0; i < 6; i++) { const a = i / 6 * TAU + 1; line(g, 262 + Math.cos(a) * 14, 330 + Math.sin(a) * 12, 262 + Math.cos(a) * 21, 330 + Math.sin(a) * 18, '#fff6c8', 2); }
}
function bread(g, t) {
  const b = breadAt(t); if (!b) return; const s = ART.bread[Math.round(brown(t) * 24)], cy = b.y - 66; const n = faceC.getContext('2d'); n.clearRect(0, 0, 140, 132); n.drawImage(s, 0, 0);
  const ink = brown(t) > .55 ? '#fff0cb' : '#3e1d10', up = t > O.charge && t < O.grab + .1, by = 62;   // a kind, sleepy face that Nib may be imagining
  for (const e of [-1, 1]) { const ex = 70 + e * 20; if (up) { disc(n, ex, by, 8, '#140b0a'); disc(n, ex, by, 7, '#fff'); disc(n, ex, by - 2, 4, '#2a130c'); px(n, ex - 2, by - 5, 3, 3, '#fff'); } else { px(n, ex - 6, by, 2, 2, ink); px(n, ex - 4, by + 2, 8, 2, ink); px(n, ex + 4, by, 2, 2, ink); } px(n, 70 + e * 34 - 5, by + 10, 10, 4, '#f59a86'); }
  if (up) { px(n, 60, by + 13, 20, 12, '#140b0a'); px(n, 62, by + 14, 16, 3, '#fff'); px(n, 64, by + 20, 12, 4, '#ff7d86'); } else { px(n, 62, by + 12, 2, 2, ink); px(n, 64, by + 14, 12, 2, ink); px(n, 76, by + 12, 2, 2, ink); }
  spin(g, faceC, b.x, cy, b.a);
}
const faceC = sprite(140, 132, () => { });
function smoke(g, t) {
  const k = ramp(t, O.smoke - .5, O.stuck) * (1 - ramp(t, O.taken, O.fall)); if (k <= 0) return;
  for (let i = 0; i < 26 * k; i++) { const u = (t / (BT * [6, 8, 10][i % 3]) + hash(i, 21)) % 1, x = CX + (hash(i, 22) - .5) * 170 + Math.sin(u * 7 + i) * 9, y = lerp(210, -60, u), r = 3 + u * 11; disc(g, x, y, r, '#2a2430'); disc(g, x - 1, y - 1, r - 1.5, i % 2 ? '#5d5566' : '#7b7284'); if (r > 7) disc(g, x - r * .3, y - r * .3, r * .35, '#a79db0'); }
}
function embers(g, t) { const h = heat01(t); if (t < O.down || t > O.pop + 1.5) return; for (let i = 0; i < 34 * h; i++) { const u = (t / (BT * [4, 6, 5][i % 3]) + hash(i, 25)) % 1; px(g, 64 + hash(i, 26) * 184 + Math.sin(u * 9 + i) * 5, lerp(338, 90, u), 2 + i % 2, 2 + i % 2, u < .5 ? '#fff0a8' : '#ff8a2e'); } }
function jet(g, t) {   // rocket flame from the toast back to the slot
  const u = t - O.pop; if (u < 0 || t > O.hand + .5) return; const k = 1 - ramp(t, O.hand - .2, O.hand + .5), b = breadAt(t), y0 = Math.round(b.y - 40), y1 = Math.round(lerp(FL, 60, clamp(u * 4))), f = Math.floor(t * 30) % 900;
  for (let y = y0; y < y1; y++) { const d = y - y0, w = (15 + Math.min(16, d * .11) + Math.sin(d * .24 - f * 1.9) * 3 + 6 * thump(t)) * k * (d < 420 ? 1 : Math.max(.35, 1 - (d - 420) / 220)); for (const [q, c] of [[1.35, '#d9401c'], [1.08, '#ff8a2e'], [.78, '#ffd45a'], [.42, '#fffbe6']]) px(g, CX - w * q, y, w * q * 2, 1, c); }
  if (u < .5) { const r = 20 + u * 420; for (let i = 0; i < 16; i++) { const a = i / 16 * TAU, l = 40 * (1 - u / .5); for (let q = 0; q < l; q += 2) px(g, CX + Math.cos(a) * (r + q) - 3, 52 + Math.sin(a) * (r + q) * .6 - 3, 6 * (1 - q / l), 6 * (1 - q / l), '#fff6c8'); } }
  for (let i = 0; i < 60; i++) { const v = u - hash(i, 31) * .25; if (v < 0 || v > 1.6) continue; const x = CX + (hash(i, 32) - .5) * 330 * v, y = 50 - (180 + hash(i, 33) * 420) * v + 330 * v * v, r = 2 + hash(i, 34) * 3; disc(g, x, y, r, css(PAL.toast[0])); disc(g, x - .5, y - .5, r - 1, css(PAL.toast[2 + i % 4])); }   // crumbs from the tray
}
function drawToaster(g, t, y0) {   // paints a 312x560 window whose top edge is world y0
  if (!ART) buildArt(); g.setTransform(1, 0, 0, 1, 0, 0); g.imageSmoothingEnabled = false; g.drawImage(ART.back, 0, TOP - y0); g.setTransform(1, 0, 0, 1, 0, -y0);
  const pw = powerK(t), N = nibAt(t), out = t >= O.pop, low = y0 < 400 && y0 + 560 > 60;
  if (low) { oven(g, t); tray(g, t); lever(g, t); } if (!out) { bread(g, t); if (low) frontCoils(g, t); embers(g, t); } smoke(g, t); if (out) { jet(g, t); bread(g, t); }
  if (t > O.hand && t < O.taken + .1) { const u = t < O.grab ? 1 - ramp(t, O.hand, O.grab) : 0, b = breadAt(Math.min(t, O.taken - .001)); g.drawImage(ART.hand, Math.round(b.x + 22 + u * 210), Math.round(b.y - 118)); }   // breakfast
  let o = { mood: 'ok', dir: 1, look: [0, -1] }, hot = t > O.hot && t < O.charge;
  if (t < O.bread - .7) o = { mood: 'ok', dir: t < .45 ? 1 : -1, look: [t < .45 ? 0 : -1, 0] }; else if (t < O.down) o = { mood: t < O.bread ? 'ok' : 'wow', dir: 1, look: [0, -1] }; else if (t < O.mom) o = { mood: 'yuck', dir: 1, look: [0, -1] };
  else if (t < O.hot) o = { mood: 'ok', dir: 1, look: [1, -1], wave: t > O.mom + .5 && t < O.mom + 1.9 ? 1 : 0 }; else if (hot) o = { mood: t > O.brown ? 'wow' : 'yuck', dir: Math.floor((t - O.hot) / BT / 4) & 1 ? -1 : 1, look: t > O.stuck ? [1, .4] : [0, sinceKick(t) < .3 ? -1 : 1] };
  else if (t < O.hand) o = { mood: 'wow', dir: 1, look: [0, out ? 0 : -1], power: pw }; else if (t < O.grab) o = { mood: 'yuck', dir: 1, look: [1, 0], power: pw }; else if (t < O.taken) o = { mood: 'wow', dir: 1, look: [1, 0] }; else if (t < O.fall) o = { mood: t < O.fall - .5 ? 'ok' : 'yuck', dir: 1, look: t < O.fall - .5 ? [0, 0] : [0, 1] }; else o = { mood: 'wow', dir: 1, look: [0, -1] };
  if (t >= O.land) o = { mood: 'ok', dir: 1, look: [0, 0] };
  aura(g, N.x, N.y, t, pw * (out ? .8 : 1)); const tumble = t > O.fall && t < O.land ? Math.sin((t - O.fall) * 16) * .35 : 0;
  if (tumble) nibTurned(g, N.x, N.y - 14, tumble, t, o); else nib(g, N.x, N.y, t, { lamp: heat01(t) < .1 && (!out || t >= O.land) ? 1 : 0, ...o });
  if (hot && sinceKick(t) < .3) for (const s of [-1, 1]) for (let i = 0; i < 2; i++) { const u = sinceKick(t) / .3; px(g, N.x + s * (18 + u * 12 + i * 5), N.y - 22 - u * 10 + i * 9, 3, 4, '#8fdcff'); px(g, N.x + s * (18 + u * 12 + i * 5), N.y - 22 - u * 10 + i * 9, 1, 2, '#fff'); }   // sweat flies off
  if (t > O.fall) for (let i = 0; i < 9; i++) { const x = CX - 30 + i * 7.5, l = 20 + hash(i, 41) * 40; if (t < O.land) px(g, x, N.y - 50 - l - hash(i, 42) * 30, 1, l, '#d8f0ff'); }   // falling fast
  const v = ((t - O.land + DUR) % DUR) / .55; if (v < 1) for (let i = 0; i < 16; i++) disc(g, CX + (i & 1 ? 1 : -1) * (14 + v * 44 + hash(i, 51) * 16), FL - hash(i, 52) * 26 * v, 5 * (1 - v), i % 3 ? '#8d7f78' : css(PAL.toast[4]));   // crumb dust
  const e = ((t - O.down + DUR) % DUR) / .3; if (e < 1) for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { const x = CX + s * (74 + e * 14), y = FL - 6 - i * 13; line(g, x, y, x + s * 12 * (1 - e), y - 4 * i, '#fff', 2); }   // the lever slams home
}
const TCAM = [[0, 296, 1.75], [O.bread - .3, 262, 1.6], [O.bread + .3, 230, 1.12], [O.down, 232, 1.12], [O.mom - .3, 232, 1.15], [O.mom + .3, 262, 1.5], [O.hot, 268, 1.5], [O.hot + .8, 232, 1.18], [O.brown, 236, 1.2], [O.smoke, 270, 1.5], [O.smoke + .7, 226, 1.12], [O.stuck, 230, 1.15], [O.stuck + .5, 250, 1.16], [O.charge, 262, 1.25], [O.pop - .12, 288, 1.9], [O.pop + .05, 150, 1.02]];   // before the flight: time, y, zoom
function tcamAt(t) {
  if (t < O.pop + .05) { let i = 0; while (i < TCAM.length - 2 && TCAM[i + 1][0] <= t) i++; const a = TCAM[i], b = TCAM[i + 1], k = smooth((t - a[0]) / (b[0] - a[0])); return { x: CX, y: lerp(a[1], b[1], k), z: lerp(a[2], b[2], k) }; }
  const N = nibAt(t).y; if (t < O.fall) return { x: CX, y: lerp(150, N + 62 - 58 * ramp(t, O.taken - .3, O.taken + .4), ramp(t, O.pop + .05, O.pop + .9)), z: 1.02 + .3 * ramp(t, O.pop + 1, O.hand) + .3 * ramp(t, O.taken, O.taken + .4) };
  const k = ramp(t, O.fall, O.land); return { x: CX, y: N + lerp(4, -40, k), z: lerp(1.62, 1.75, k) };
}
