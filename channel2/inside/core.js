// "Inside" shorts: pixel-art cross-sections with time stamps and pointer labels. Shared clock, geometry and helpers.
// World = 270 px wide pixel art, shown 4x on a 1080x1920 frame. Everything is a pure function of t (seconds).
const PW = 270, PH = 480, DUR = 30, FPS = 30;
const TAU = Math.PI * 2, clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), lerp = (a, b, k) => a + (b - a) * k;
const smooth = k => { k = clamp(k); return k * k * (3 - 2 * k); };
const ramp = (t, a, b) => smooth((t - a) / (b - a));            // 0 before a, 1 after b, eased
const hash = (a, b = 0) => { const s = Math.sin(a * 127.1 + b * 311.7 + 17.3) * 43758.5453; return s - Math.floor(s); };   // seeded noise, 0..1
function px(g, x, y, w = 1, h = 1, c) { if (c) g.fillStyle = c; g.fillRect(Math.round(x), Math.round(y), Math.round(w), Math.round(h)); }
function disc(g, x, y, r, c) { g.fillStyle = c; const R = Math.ceil(r); for (let j = -R; j <= R; j++) { const w = Math.floor(Math.sqrt(Math.max(0, r * r - j * j))); if (Math.abs(j) <= r) g.fillRect(Math.round(x) - w, Math.round(y) + j, w * 2 + 1, 1); } }   // hard-edged circle
function line(g, x0, y0, x1, y1, c, w = 1) { g.fillStyle = c; const n = Math.max(1, Math.ceil(Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)))); for (let i = 0; i <= n; i++) g.fillRect(Math.round(lerp(x0, x1, i / n)), Math.round(lerp(y0, y1, i / n)), w, w); }

// ---- the story clock (seconds) ----
const T = {
  hook: 0, macro: 1.4, teaser: 2.4,          // outside: candy hits the molar | macro of the chewing surface | flash-forward: deep cavity, nerve firing
  sugar: 3.4, acid: 6.5, enamel: 9.5,        // healthy tooth, sugar lands | bacteria feed, drip acid | enamel gives way
  dentin: 12.5, nerve: 15.5,                 // decay spreads wide in dentin | decay almost at the pulp, nerve fires
  drill: 18, fill: 21, sealed: 24.5,         // dentist drills it clean | filling in 3 layers, blue light cures | polished, sparkles
  out: 26.5, loop: 29,                       // outside again: healthy smile | candy comes back in (matches frame 0)
};
// ---- cross-section geometry (world px) ----
const G = { enamel: 170, dentin: 250, pulp: 345, bottom: 600, cx: 135 };   // y of each layer's top; above enamel = dark mouth
// The hole at time t: {depth: y of its floor, wTop: half width at the surface, wMid: half width just under the enamel, clean: 0 ragged brown .. 1 drilled smooth}
function hole(t) {
  if (t < T.sugar) return { depth: 326, wTop: 26, wMid: 58, clean: 0 };                 // teaser
  if (t >= T.drill) { const k = ramp(t, T.drill + .5, T.drill + 2.6); return { depth: lerp(326, 332, k), wTop: lerp(26, 50, k), wMid: lerp(58, 62, k), clean: k }; }
  const a = ramp(t, T.enamel, T.dentin), b = ramp(t, T.dentin, T.nerve), c = ramp(t, T.nerve, T.drill - .8);
  return { depth: G.enamel + a * 82 + b * 50 + c * 24, wTop: 4 * Math.min(1, a * 4) + a * 12 + b * 6 + c * 4, wMid: a * 8 + b * 38 + c * 12, clean: 0 };
}
function holeHalf(y, h, ragged = 1) {   // half width of the hole at height y (0 = no hole there)
  if (y < G.enamel || y >= h.depth || h.depth <= G.enamel + 1) return 0;
  let w; if (y < G.dentin) w = lerp(h.wTop, lerp(h.wTop, h.wMid, .35), (y - G.enamel) / 80) * (h.depth < G.dentin ? Math.sqrt(1 - (y - G.enamel) / (h.depth - G.enamel)) : 1);
  else { const u = (y - G.dentin) / Math.max(1, h.depth - G.dentin); w = Math.max(h.wTop * (1 - u), h.wMid) * Math.sqrt(1 - Math.pow(u, 2.4)); }
  return Math.max(0, w + ragged * (1 - h.clean) * (hash(Math.floor(y / 3), 5) - .5) * 5);
}
const fillK = t => clamp((t - T.fill - .2) / 2.4);     // 0..1: how much of the drilled hole is filled, bottom to top (three layers)
// camera for the cross-section: [t, centre x, centre y, zoom] (zoom 1 = whole 270x480 world window)
const CAM = [[2.4, 135, 300, 1.25], [3.39, 135, 305, 1.35], [3.4, 135, 250, 1], [6.5, 135, 235, 1.1], [7.3, 135, 185, 1.9], [9.5, 135, 190, 1.9], [10.2, 135, 215, 1.5], [12.5, 135, 235, 1.4], [15.5, 135, 270, 1.25], [16.3, 135, 330, 1.6], [18, 135, 325, 1.6], [18.5, 135, 240, 1], [21, 135, 240, 1.05], [21.6, 135, 250, 1.2], [24.5, 135, 240, 1.15], [25, 135, 205, 1.25], [26.5, 135, 235, 1]];
function camAt(t) { let i = 0; while (i < CAM.length - 2 && CAM[i + 1][0] <= t) i++; const a = CAM[i], b = CAM[i + 1], k = smooth((t - a[0]) / (b[0] - a[0])); return { x: lerp(a[1], b[1], k), y: lerp(a[2], b[2], k), z: lerp(a[3], b[3], k) }; }
let VIG; function vignette(X) {   // soft darkening at the edges: depth, and the eye goes to the middle
  if (!VIG) { VIG = X.createRadialGradient(540, 960, 520, 540, 960, 1180); VIG.addColorStop(0, 'rgba(0,4,10,0)'); VIG.addColorStop(1, 'rgba(0,4,10,.5)'); } X.fillStyle = VIG; X.fillRect(0, 0, 1080, 1920);
}
const thump = t => typeof KICKS === 'undefined' ? 0 : KICKS.reduce((m, k) => { const u = (t - k + DUR) % DUR; return Math.max(m, u < .5 ? Math.exp(-u * 11) : 0); }, 0);   // 1 on a kick, fading; KICKS comes from beats.js
// "Inside a cavity" on a 128 BPM grid: beat 0 is the candy impact. Real time -> story time, so every chapter starts on a beat.
const GRID = [[0, 0], [.45, .45], ...[[2.4, 4], [3.4, 6], [6.5, 13], [9.5, 19], [12.5, 26], [15.5, 32], [18, 38], [21, 44], [24.5, 51], [26.5, 56], [29, 61]].map(([s, b]) => [s, .45 + b * 60 / 128]), [30, 30]];
function storyTime(t) { let i = 0; while (i < GRID.length - 2 && GRID[i + 1][1] <= t) i++; const a = GRID[i], b = GRID[i + 1]; return lerp(a[0], b[0], (t - a[1]) / (b[1] - a[1])); }
