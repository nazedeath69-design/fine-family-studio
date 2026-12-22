// "How a Speaker Works": the song you hear moves the cone, the cone throws Nib. One tall world: speaker below, air in the middle, an ear on top.
const BT = 60 / 160, bar = n => 2.2 + n * 4 * BT;   // 160 BPM: 20 bars = 30 s, bar 0 at 2.2 s
const E = { sig: bar(0), coil: bar(2), mag: bar(4), cone: bar(8), up: bar(12), max: bar(13), wave: bar(14.5), ear: bar(16), back: bar(17), land: bar(18.5) };
const CX = 156, REST = 212, DRUM = -755, HANG = DRUM + 36, WS = (REST - HANG) / (E.ear - E.wave), Y0 = -1040;   // cap top at rest, eardrum, where Nib's feet hang below it, speed of a wave (px/s), top of the world
Object.assign(PAL, { steel: R('#141a22 #2b3540 #52606e #8796a3 #bccad3 #f0f7fa'), wood: R('#24100c #4a2216 #7a3b20 #a85a2c #cf8242 #efb06c'), paper: R('#15131f #262437 #3d3a55 #5f5b7c #8d88aa #c4c0da'), copper: R('#3a1408 #7a3212 #bd5c1c #ee9434 #ffc768 #fff0bb'), cold: R('#0a1c3c #12407a #1f74c4 #4bb0f2 #a0e0ff #effbff'),
  north: R('#4a0c18 #8c1626 #cf2a34 #f25a4c #ff9d80'), south: R('#0c1c4a #17358c #2a5cd0 #4f8df5 #9cc6ff'), night: R('#0b0820 #161038 #261a55 #3c2674 #5a3796'), skin: R('#4a1524 #7d2c38 #b35048 #dc8166 #f4b08c #ffd8b6'), nerve: R('#2a1248 #4e2282 #7d3fc0 #b070ec #dcb0ff') });
const KS = [...KICKS].sort((a, b) => a - b), since = t => Math.min(...KS.map(k => ((t - k) % DUR + DUR) % DUR)), until = t => Math.min(...KS.map(k => { const u = ((k - t) % DUR + DUR) % DUR; return u < 1e-6 ? DUR : u; }));
const slow = t => t >= E.sig && t < E.cone, wob = t => (t - E.sig) / (4 * BT);          // slow motion: one push and one pull per bar
function sig(t) { if (slow(t)) return Math.sin(wob(t) * TAU); const u = since(t); return clamp(u / .035) * Math.exp(-u * 6) * Math.cos(u * TAU * 4.5); }   // the current, -1..1: the same shape moves coil, cone, air and eardrum
const vol = t => t < E.sig || t >= E.land ? 2 : t < E.cone ? 3 : t < E.up ? 4 + 3 * (t - E.cone) / (E.up - E.cone) : t < E.max ? 7 + 4 * (t - E.up) / (E.max - E.up) : t < E.back ? 11 : lerp(11, 2, (t - E.back) / (E.land - E.back));
const amp = t => slow(t) ? 10 : 3 + vol(t) * 1.1; var cap = t => REST - sig(t) * amp(t);   // var: thumbs.js poses it
const power = t => ramp(t, E.up, E.max - .1) * (1 - ramp(t, E.back, E.back + .5));
function hop(t, h) { const u = since(t), g = Math.min(u + until(t), .6), s = clamp(u / g); return [4 * h * (g / .375) * s * (1 - s), s]; }   // thrown by one kick, lands on the next
function nibAt(t) {   // feet height, and how squashed he is (1 = not)
  if (t >= E.wave && t < E.ear) return [REST - WS * (t - E.wave), 1]; if (t >= E.ear && t < E.back) { const [h, s] = hop(t, 20); return [HANG + h, lerp(.6, 1, clamp(Math.min(s, 1 - s) * 5))]; }
  if (t >= E.back && t < E.land) return [lerp(HANG, REST, ((t - E.back) / (E.land - E.back)) ** 1.7), 1]; if (slow(t)) return [cap(t), 1];
  const [h, s] = hop(t, t < E.sig || t >= E.land ? 6 : t < E.up ? lerp(24, 44, (t - E.cone) / (E.up - E.cone)) : t < E.max ? 30 : 84); return [cap(t) - h, lerp(t < E.sig || t >= E.land ? .85 : .7, 1, clamp(s * 6))];
}
const coneY = r => lerp(226, 152, (r - 34) / 78);
// ---- painted once ----
const canal = y => y > -600 ? 44 + ((y + 600) / 9) ** 2 : 44;   // half width of the ear canal
let BACK;
function buildBack() {
  BACK = sprite(312, 1620, g => { g.translate(0, -Y0);
    const what = (x, y) => { const d = Math.abs(x - CX);
      if (y < -520) { if (((x - CX) / 92) ** 2 + ((y + 818) / 56) ** 2 < 1 && y < DRUM) return 'middle'; return y > DRUM && d < canal(y) ? 'air' : 'skin'; }
      if (y < 150) return 'air'; if (y < 166 && d > 134) return 'baffle'; if (y >= 432) return y < 450 ? 'wood' : 'floor'; if (d > 143) return 'wood';
      if (y >= 292 && y < 312 && d > 42 && d < 122) return 'plate'; if (y >= 312 && y < 366 && d > 50 && d < 118) return y < 339 ? 'north' : 'south'; if ((y >= 366 && y < 390 && d < 122) || (y >= 268 && y < 390 && d < 27)) return 'plate';
      const b = lerp(137, 116, (y - 158) / 134); if (y >= 158 && y < 292 && Math.abs(d - b) < 4) return 'basket'; return 'box'; };
    for (let y = Y0; y < 580; y++) for (let x = 0; x < 312; x++) { const p = what(x, y), edge = p !== 'air' && p !== 'box' && [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([i, j]) => what(x + i, y + j) !== p), lit = what(x, y - 1) !== p || what(x - 1, y) !== p; let c;
      if (p === 'air') c = tone(PAL.night, y < -500 ? .12 : .16 + .5 * Math.exp(-(((y - 120) / 200) ** 2)) + .12 * Math.sin(y / 70), x, y - Y0);
      else if (p === 'skin') { const e = y > DRUM ? Math.abs(x - CX) - canal(y) : 60; c = edge ? PAL.skin[0] : e < 7 ? PAL.skin[5] : e < 14 ? PAL.skin[4] : tone(PAL.skin, .52 + (y + 700) / 1300 + (hash(Math.floor(x / 5), Math.floor(y / 5)) < .1 ? -.16 : 0), x, y - Y0); }
      else if (p === 'middle') c = edge ? PAL.skin[4] : tone(PAL.nerve, .1 + (y + 870) / 900, x, y - Y0); else if (p === 'box') c = tone(PAL.black, .12 + .1 * Math.max(0, 1 - Math.hypot(x - CX, y - 300) / 190), x, y);
      else if (p === 'wood' || p === 'baffle') c = edge ? PAL.wood[lit ? 5 : 0] : tone(PAL.wood, .5 + .12 * Math.sin((p === 'wood' && y < 432 ? x * 9 + y / 9 : y * 1.6 + x / 16)), x, y); else if (p === 'floor') c = tone(PAL.black, .2 - (y - 450) / 600, x, y);
      else { const R0 = p === 'north' ? PAL.north : p === 'south' ? PAL.south : PAL.steel; c = edge ? (lit ? R0[R0.length - 1] : PAL.void[0]) : tone(R0, .66 - (x - 40) / 640, x, y); }
      px(g, x, y, 1, 1, css(c)); }
    const letter = (x, y, rows) => rows.forEach((r, j) => [...r].forEach((q, i) => q === '#' && px(g, x + i * 3, y + j * 3, 3, 3, '#fff'))); for (const x of [CX - 66, CX + 55]) { letter(x, 318, ['#  #', '## #', '# ##', '#  #', '#  #']); letter(x, 345, ['####', '#   ', '####', '   #', '####']); }   // N and S
    for (let i = 0; i < 260; i++) { const a = i / 260 * TAU * 2.4, r = 30 * (1 - i / 300); disc(g, 250 + Math.cos(a) * r, -846 + Math.sin(a) * r, 5 - i / 90, '#2a1248'); } for (let i = 0; i < 260; i++) { const a = i / 260 * TAU * 2.4, r = 30 * (1 - i / 300); disc(g, 250 + Math.cos(a) * r, -847 + Math.sin(a) * r, 3.4 - i / 100, css(PAL.nerve[i % 26 < 3 ? 4 : 3])); }   // the snail-shaped inner ear
    for (let i = 0; i < 9; i++) line(g, 270, -866 + i, 312, -900 + i * 1.5, css(PAL.copper[i < 2 || i > 7 ? 1 : 4]), 1);   // nerve to the brain
  });
}
// ---- the moving parts ----
const warm = v => v > 0 ? PAL.copper : PAL.cold;
function drawAir(g, t, oy) {
  for (let i = 0; i < 13; i++) { const x = 12 + i * 23, h = 14 + 60 * hash(i, 3) + thump(t) * (20 + 50 * hash(i, 4)) * vol(t) / 9; for (let y = 0; y < h; y += 7) px(g, x, 143 - y, 17, 5, y > h - 8 ? '#6d45b4' : '#301f63'); }   // a level meter on the wall
  for (let i = 0; i < 230; i++) { const x = hash(i, 21) * 312, y = -754 + hash(i, 22) * 890; if (Math.abs(x - CX) > canal(y) - 3 && y < -520 || y < oy - 4 || y > oy + 564) continue; px(g, x, y + Math.sin(t * TAU * (1 + i % 3) / 3 + i) * 3, 2, 2, '#5d6fb0'); }
  for (const k of KS) { const u = ((t - k) % DUR + DUR) % DUR, y = 196 - WS * u; if (u > 2.4 || y > 150 || y < DRUM || y > oy + 620 || y < oy - 60 || slow(((t - u) % DUR + DUR) % DUR)) continue;   // squeezed air: one front per kick
    const loud = clamp(vol(k) / 9, .3, 1), w = y < -520 ? canal(y) - 3 : Math.min(150, 70 + u * 160), n = Math.floor(90 * loud); for (let i = 0; i < n; i++) { const q = hash(i, k) * 2 - 1, s = (hash(i, k + 3) + hash(i, k + 5) - 1) * 15, px0 = CX + q * w, yy = y + q * q * (y < -520 ? 6 : 30) + s; if (yy > 146) continue; px(g, px0, yy, 2 + (i & 1), 2 + (i & 1), Math.abs(s) < 5 ? '#e9f6ff' : Math.abs(s) < 9 ? '#8fd0ff' : '#5b86dd'); } }
}
function drawSpeakerParts(g, t) {
  const v = sig(t), d = cap(t) - REST, hotK = Math.abs(v), ramp0 = warm(v);
  for (let i = -112; i <= 112; i++) { const r = Math.abs(i), a = Math.round(152 + d - 11 * Math.sqrt(1 - (i / 113) ** 2)), b = Math.round((r < 34 ? 226 : coneY(r)) + d); for (let y = a; y < b; y++) { const q = Math.hypot(i / 112, (y - 226 - d) / 84); px(g, CX + i, y, 1, 1, css(y === a ? PAL.paper[4] : tone(PAL.paper, .26 + q * .42 - i / 900 + (Math.floor(q * 40) % 6 === 0 ? -.09 : 0), CX + i, y + 1100))); } }   // far side of the cone
  for (const s of [-1, 1]) {
    for (let r = 36; r < 116; r++) { const y = lerp(250 + d, 250, (r - 36) / 80) + Math.sin(r * .55) * 4; px(g, CX + s * r, y - 1, 1, 5, '#0b0a14'); px(g, CX + s * r, y, 1, 3, r % 11 < 6 ? '#e0a24a' : '#a8672a'); }   // spider: the springy cloth ring
    for (let r = 34; r <= 113; r++) { const y = Math.round(coneY(r) + d); px(g, CX + s * r, y - 1, 1, 9, '#0b0a14'); px(g, CX + s * r, y, 1, 7, css(PAL.paper[4])); px(g, CX + s * r, y, 1, 2, css(PAL.paper[5])); }
    for (let r = 112; r <= 137; r++) { const k = (r - 112) / 25, y = Math.round(lerp(152 + d, 154, k) - 12 * Math.sin(k * Math.PI)); px(g, CX + s * r, y - 1, 1, 8, '#07060d'); px(g, CX + s * r, y, 1, 6, k > .25 && k < .55 ? '#565170' : '#2c2940'); }   // rubber edge
    px(g, CX + s * 34 - 2, 226 + d, 4, 100, '#0b0a14'); px(g, CX + s * 34 - 1, 226 + d, 2, 99, '#e8dcc0');
    for (let j = 0; j < 7; j++) { const y = 286 + j * 6 + d; if (hotK > .15) disc(g, CX + s * 34, y, 6.5, css(ramp0[1])); disc(g, CX + s * 34, y, 4.4, '#0b0a14'); disc(g, CX + s * 34, y, 3.4, css(hotK > .12 ? ramp0[Math.min(4, 2 + Math.floor(hotK * 3))] : PAL.copper[2])); px(g, CX + s * 34 - 1, y - 2, 2, 1, '#fff'); }   // coil, cut through
    if (t >= E.mag && t < E.cone + .4 && hotK > .18) { const x = CX + s * 86, up = v > 0 ? -1 : 1, l = 9 + 12 * hotK, y0 = 339 - up * l; for (const [e, c] of [[2, '#07060d'], [0, '#ffffff']]) { px(g, x - 4 - e, Math.min(y0, 339 + up * 4) - e, 9 + e * 2, Math.abs(339 + up * 4 - y0) + e * 2, c); for (let j = -e; j < 11 + e; j++) px(g, x - 11 + j - e, 339 + up * (4 + j), Math.max(1, 23 - j * 2 + e * 2), 1, c); } }   // which way it is shoved
  }
  for (let i = -34; i <= 34; i++) { const y = Math.round(226 + d - 14 * Math.sqrt(1 - (i / 35) ** 2)); px(g, CX + i, y - 1, 1, 7, '#0b0a14'); px(g, CX + i, y, 1, 5, css(PAL.paper[i < -6 ? 5 : i < 16 ? 4 : 3])); }   // dust cap
  const P = [[300, 330], [284, 330], [284, 236], [262, 222 + d * .4], [236, 206 + d], [210, 212 + d], [CX + 38, 232 + d], [CX + 37, 284 + d]]; for (const [w, c] of [[5, '#0b0a14'], [3, '#c23b3b']]) for (let i = 0; i < P.length - 1; i++) line(g, P[i][0] - (w >> 1), P[i][1] - (w >> 1), P[i + 1][0] - (w >> 1), P[i + 1][1] - (w >> 1), c, w);   // the wire
  const L = []; for (let i = 0; i < P.length - 1; i++) { const n = Math.ceil(Math.hypot(P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1])); for (let q = 0; q < n; q++) L.push([lerp(P[i][0], P[i + 1][0], q / n), lerp(P[i][1], P[i + 1][1], q / n)]); }
  const off = slow(t) ? 26 * (1 - Math.cos(wob(t) * TAU)) : 26 * v; if (hotK > .08) for (let i = 0; i < 14; i++) { const [x, y] = L[Math.floor(((i * L.length / 14 + off) % L.length + L.length) % L.length)]; disc(g, x, y, 3, css(ramp0[1])); disc(g, x, y, 2, css(ramp0[4])); px(g, x, y, 1, 1, '#fff'); }   // current sloshes both ways
}
function drawEar(g, t) {
  const v = sig(t) * 9, W = '#fff6e0', S = '#c9b08c'; for (let i = -46; i <= 46; i++) { const y = Math.round(DRUM - 5 * (1 - (i / 46) ** 2) - v * (1 - (i / 46) ** 2)); px(g, CX + i, y - 3, 1, 8, '#4a1524'); px(g, CX + i, y - 2, 1, 6, '#ff9d8a'); px(g, CX + i, y - 2, 1, 2, '#ffd8c8'); }   // eardrum
  const bone = (a, b, r) => { for (const [e, c, o] of [[2, '#3a1820', 0], [0, S, 0], [-1, W, -1]]) { const n = Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1])); for (let i = 0; i <= n; i += 2) disc(g, lerp(a[0], b[0], i / n) + o, lerp(a[1], b[1], i / n) + o, r + e * .8, c); } };
  const y = DRUM - 9 - v; bone([CX, y], [CX - 14, y - 52], 3.5); bone([CX - 14, y - 54], [CX - 10, y - 60], 8); bone([CX + 2, y - 60], [CX + 14, y - 56], 7); bone([CX + 14, y - 56], [CX + 34, y - 48 - v * .3], 3.5); const x = CX + 46 + v * .5, yy = y - 58; bone([CX + 34, y - 48 - v * .3], [x - 6, yy], 3); bone([x - 4, yy], [x + 12, yy - 9], 2); bone([x - 4, yy], [x + 12, yy + 8], 2); bone([x + 13, yy - 10], [x + 13, yy + 9], 2.5);   // hammer, anvil, stirrup
  if (Math.abs(v) > 1.5) for (let i = 0; i < 16; i++) { const u = (i / 16 + (((t * 2) % 1) + 1)) % 1, a = u * TAU * 2.2, r = 30 * (1 - u * .85); disc(g, 250 + Math.cos(a) * r, -847 + Math.sin(a) * r, 2, '#fff'); }   // ripples in the inner ear
}
const squashC = sprite(120, 90, () => { });
function drawNib(g, t) {
  let [y, k] = nibAt(t); const p = power(t), fly = t >= E.wave && t < E.ear, fall = t >= E.back + .1 && t < E.land, calm = t < E.sig || t >= E.land;
  if (fly) { for (let i = -34; i <= 34; i++) { const yy = y + 2 + (i / 34) ** 2 * 9; px(g, CX + i, yy, 1, 5, '#e9f6ff'); px(g, CX + i, yy + 5, 1, 4, '#8fd0ff'); } for (let i = 0; i < 26; i++) { const u = (t * 3 + hash(i, 61)) % 1; px(g, CX + (hash(i, 62) - .5) * 60, y + 12 + u * 70, 3, 8 * (1 - u) + 1, i % 2 ? '#8fd0ff' : '#5b86dd'); } }   // surfing the front
  const v = slow(t) ? sig(t) : 0, o = calm ? { mood: 'ok', dir: 1, look: [0, 0] } : slow(t) ? { mood: t >= E.mag && Math.abs(v) > .3 ? 'yuck' : 'ok', dir: 1, look: t < E.coil ? [1, 1] : [0, 1] } : t < E.up ? { mood: 'wow', dir: 1, look: [0, 0] } : { mood: 'wow', dir: 1, look: fall ? [0, 1] : [0, -1], power: p };
  aura(g, CX, y, t, p * (fly ? .6 : 1)); if (fall) { const u = (t - E.back) / (E.land - E.back); nibTurned(g, CX, y - 14, smooth(clamp((u - .05) / .85)) * TAU * 3, t, o); for (let i = 0; i < 12; i++) line(g, CX + (hash(i, 63) - .5) * 90, y - 40 - hash(i, 64) * 60 * u, CX + (hash(i, 63) - .5) * 90, y - 60 - hash(i, 64) * 110 * u, '#8f9ce0', 1); }
  else if (k < .98) { const n = squashC.getContext('2d'); n.clearRect(0, 0, 120, 90); nib(n, 60, 70, t, { ...o, lamp: 0 }); const w = 1 + (1 - k) * .7; g.drawImage(squashC, 0, 0, 120, 90, Math.round(CX - 60 * w), Math.round(y + 1 - 70 * k), Math.round(120 * w), Math.round(90 * k)); } else nib(g, CX, y + 1, t, { lamp: 0, ...o });
  const b = ((t - E.land + DUR) % DUR) / .5; if (b < 1) for (let i = 0; i < 14; i++) disc(g, CX + (i & 1 ? 1 : -1) * (14 + b * 34 + hash(i, 51) * 10), y - hash(i, 52) * 24 * b, 4 * (1 - b), i % 2 ? '#8d88aa' : '#c4c0da');
}
const SCAM = [[0, 188, 1.6, 0], [E.sig - .3, 192, 1.55, 0], [E.sig + .3, 262, 1.4, 34], [E.coil - .2, 266, 1.45, 34], [E.coil + .3, 264, 1.5, 0], [E.mag - .1, 264, 1.5, 0], [E.mag + .2, 264, 1.25, 0], [E.cone - .3, 262, 1.25, 0], [E.cone + .3, 128, 1.05, 0], [E.up - .1, 116, 1.0, 0], [E.max - .15, 176, 1.8, 0], [E.max, 140, 1.02, 0], [E.wave, 132, 1.08, 0]];
function scamAt(t) {   // y, zoom, x offset
  const nibc = nibAt(t)[0] - 30; if (t >= E.wave && t < E.ear) { const k = ramp(t, E.wave, E.wave + .4), z = ramp(t, E.ear - .35, E.ear); return { y: lerp(lerp(132, nibc, k), -742, z), z: lerp(1.08, 1.2, k), x: CX }; }
  if (t >= E.ear && t < E.back) return { y: -742, z: 1.2, x: CX }; if (t >= E.back) { const k = ramp(t, E.back, E.back + .4), e = ramp(t, E.land - .4, E.land); return { y: lerp(lerp(-742, nibc, k), 188, e), z: lerp(1.2, 1.6, ramp(t, E.back + .8, E.land)), x: CX }; }
  let i = 0; while (i < SCAM.length - 2 && SCAM[i + 1][0] <= t) i++; const a = SCAM[i], b = SCAM[i + 1], k = smooth((t - a[0]) / (b[0] - a[0])); return { y: lerp(a[1], b[1], k), z: lerp(a[2], b[2], k), x: CX + lerp(a[3], b[3], k) };
}
function drawSpeaker(g, t, oy) {   // oy: world y of the canvas top
  if (!BACK) buildBack(); g.setTransform(1, 0, 0, 1, 0, 0); g.imageSmoothingEnabled = false; g.drawImage(BACK, 0, Y0 - oy); g.setTransform(1, 0, 0, 1, 0, -oy);
  drawAir(g, t, oy); if (oy > -560) drawSpeakerParts(g, t); if (oy < -700) drawEar(g, t); drawNib(g, t);
}
