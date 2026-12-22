# Inside Bus 13: the aisle with its 23 passengers and one free seat, the driver's mirror, the doors, the cab.
# One projection for the aisle: screen x = 240 + X*s, y = HY + Y*s, s = 1/z. A camera is only a step forward (dz): people are painted anew at every size, never scaled.
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from engine.wpx import *
from functools import lru_cache
import stop, tobias as tb, people as pe, bus as BO; tbus = BO.B; ps = tall('passenger')
sys.modules['bus'] = tbus; tseat = tall('seat'); sys.modules['bus'] = BO   # the Shorts' seat.py wants the Shorts' bus.py, not ours
rr, part, q8, bits, grow, bands = tbus.rr, ps.part, ps.q, ps.bits, ps.grow, lambda g, n=6: np.floor(np.clip(g, 0, 1) * n + BAYER * .95) / n
_c = {}
def got(k, fn, *a):
    if k not in _c: _c[k] = fn(*a)
    return _c[k]
def tex(sh_, seed, lo, hi, axis=0): return got(('tex', sh_, seed % 5, lo, hi, axis), streaks, sh_, seed % 5 + 60, lo, hi, axis)   # shared grain: painting it is the slow part
def blank(): o = Layer.__new__(Layer); o.m = np.zeros((H + 2 * PAD, W + 2 * PAD), np.uint8); o.s = np.zeros(o.m.shape, np.float32); o.e = np.zeros(o.m.shape, np.float32); return o
def paint(parts, img=None):   # compose(), but each layer only inside its own box, and on top of a finished picture if one is given
    m = np.zeros((H, W), np.uint8); v = np.zeros((H, W), np.float32)
    for L, dx, dy, li in parts:
        if 'bb' not in L.__dict__: r, c = np.flatnonzero(L.m.any(1)), np.flatnonzero(L.m.any(0)); L.bb = (r[0], r[-1] + 1, c[0], c[-1] + 1) if len(r) else (0, 0, 0, 0)
        dx, dy = int(round(dx)) - PAD, int(round(dy)) - PAD; y0, y1, x0, x1 = max(0, L.bb[0] + dy), min(H, L.bb[1] + dy), max(0, L.bb[2] + dx), min(W, L.bb[3] + dx)
        if y0 >= y1 or x0 >= x1: continue
        a, b = (slice(y0 - dy, y1 - dy), slice(x0 - dx, x1 - dx)), (slice(y0, y1), slice(x0, x1)); k = L.m[a] > 0; np.copyto(m[b], L.m[a], where=k); np.copyto(v[b], np.maximum(L.s[a] * (li[b] if np.ndim(li) else li), L.e[a]), where=k)
    o = RAMP[m, np.clip(np.floor(v * 8 + (BAYER - .5) * .3), 0, 7).astype(np.uint8)]; return o if img is None else np.where((m > 0)[..., None], o, img)
_lamp = lamp
@lru_cache(96)
def _lp(*a): return _lamp(*a).astype(np.float32)
def lamp(cx, cy, r, power=1, sx=1, sy=1): return _lp(round(cx), round(cy), round(r, 1), 1, sx, sy) * power   # lamps sway by whole pixels: keep the pools
def bloom(img, cx, cy, r, col=(255, 200, 110), a=.5, steps=5):   # px.bloom, only where the halo is
    y0, y1, x0, x1 = max(0, int(cy - r)), min(H, int(cy + r) + 1), max(0, int(cx - r)), min(W, int(cx + r) + 1)
    if y0 >= y1 or x0 >= x1: return img
    b = slice(y0, y1), slice(x0, x1); d = np.clip(1 - np.hypot(XX[b] - cx, YY[b] - cy) / r, 0, 1) ** 1.6; d = (np.floor(d * steps + BAYER[b] * .9) / steps * a)[..., None]; img = img.copy(); img[b] = np.clip(img[b] + (np.array(col) - img[b] * .4) * d, 0, 255); return img
def stamp(o, L, x, y=0):   # paste a small sprite; x, y = where its own (0, 0) lands on the screen
    x, y = int(round(x)), int(round(y)); h, w = L.m.shape; hh, ww = o.m.shape; a, b, c, d = max(0, x), min(ww, x + w), max(0, y), min(hh, y + h)
    if a < b and c < d:
        q, p = (slice(c, d), slice(a, b)), (slice(c - y, d - y), slice(a - x, b - x)); k = L.m[p] > 0
        for n in 'mse': getattr(o, n)[q][k] = getattr(L, n)[p][k]
    return o

# ================================================================== the aisle
HY, WALL, FLOOR, CEIL, ZB = 48, 192, 232, 66, 3.35          # eye level on the screen, half width, floor, ceiling, depth of the back wall
ROWZ = [1., 1.28, 1.60, 2.0, 2.45, 2.95]; SEATZ = 1.44     # five rows of 2 + 2, the back bench with 3, and the free seat in the aisle, in the middle of the bus
BRIM = 95                                                  # height of a sitting person's hat brim under our eyes
CAMS = {'wide': 0., 'mid': .20, 'near': .44}
SW, SC, SB = 121, 60, 44                                   # people sprites: width, middle, brim line
COATS = [('jean', .50), ('wood2', .52), ('coat', .74), ('roof', .46), ('wood', .40), ('metal', .42), ('plum', .44), ('coat', .66), ('wood2', .60)]
def _people():   # 23 of them: (row, X, coat, hat, pose, prop). side = the window they look at
    r = np.random.default_rng(13); o = []; hats = 'fedora fedora scarf bowler fedora cap wide fedora fedora cloche fedora cap fedora bowler fedora fedora scarf fedora wide fedora cap fedora fedora'.split()
    poses = 'away down away away away away paper away down away away away away down away away away away away away away down away'.split()
    slots = [(z, X) for z in range(5) for X in (-75, 75, -146, 146)] + [(5, X) for X in (-74, 0, 74)]
    for i, (z, X) in enumerate(slots): o.append((z, X + int(r.integers(-3, 4)), (i * 4 + z) % len(COATS), hats[i], poses[i], ('bag', '', 'umbrella', '', '')[(i * 3 + z) % 5]))
    assert len(o) == 23; return o
PEOPLE = _people()

def room(era, dz):
    L = Layer(); sp = L.m.shape; st, g = blobs(sp, 301, 26, 3), streaks(sp, 302, 4, 18); X, Y = L.xx - 240 + .5, L.yy - HY; back_s = 1 / (ZB - dz); old = era == 'dead'
    S = np.stack([np.abs(X) / WALL, Y / FLOOR, -Y / CEIL, np.full(sp, back_s)]); k, s = S.argmax(0), S.max(0); z = 1 / s; wz = z + dz; wx, wy = X / s, Y / s; far = np.clip((wz - .8) / 2.4, 0, 1)
    wall, floor, ceil, back = (k == i for i in range(4)); wb = wall | back
    L.put(wb, 'glow' if old else 'paper', np.clip((.13 + .15 * far if old else .44 + .16 * far) + .03 * st, 0, 1)); low = wb & (wy > 86)
    L.put(low, 'wood' if old else 'red', np.clip((.34 + .14 * far if old else .34 + .16 * far) + .04 * g, 0, 1)); L.add(low & (wall & (wz % .25 < .012 / s) | back & (np.abs(wx) % 24 < 1.2)), -.14)
    L.put(wb & (np.abs(wy - 84) < 3), 'metal', .70 if not old else .56)
    f = wz % .5; win = wall & (wy > -46) & (wy < 74); L.put(win, 'metal', .60 if not old else .5); L.rim(win, 0, -1, .15, -.2); gl = win & (f > .06) & (f < .44) & (wy > -40) & (wy < 68); L.put(gl, 'fog3', np.clip(.36 + .06 * st - .0012 * wy, 0, 1)); L.add(gl & ~sh(gl, 0, 1), -.2); L.add(gl & (np.abs(wy + 12) < .8 / s), .2)
    L.put(ceil, 'wood' if old else 'paper', np.clip((.38 if old else .42) + .20 * far + .03 * g, 0, 1)); L.add(ceil & (wz % .5 < .05), -.16); L.put(ceil & (np.abs(np.abs(wx) - 104) < 5), 'metal', .66); L.put(ceil & (np.abs(wx) < 40) & (np.abs(wx) > 37), 'wood', .42)
    q = back & (np.abs(wx) < 128) & (wy > -40) & (wy < 62); L.put(q, 'metal', .56); q = back & (np.abs(wx) < 118) & (wy > -32) & (wy < 54); L.put(q, 'fog3', np.clip(.30 + .05 * st, 0, 1)); L.put(q & (np.abs(wx) < 5), 'metal', .5); gl |= q
    L.put(floor, 'wood', np.clip(.30 + .16 * far + .05 * g, 0, 1)); L.add(floor & (np.abs(wx) % 26 < 1.6 / s), -.12); L.add(floor & (np.abs(wz % .5 - .1) < .012), -.08)
    r = floor & (np.abs(wx) < 42); L.put(r, 'red', np.clip(.28 + .20 * far + .03 * st, 0, 1)); L.add(floor & (np.abs(np.abs(wx) - 38) < 1.2 / s), .14)
    for sg in (-1, 1): L.put(L.line([(240 + sg * 150 * a, HY - 52 * a) for a in (1.3, back_s)], 1), 'wood', .78 if not old else .5)      # the bell cord
    if old: tbus.rust(L, wb & ~gl, 77, .30)
    v = slice(PAD, PAD + H), slice(PAD, PAD + W); return dict(L=L, gl=gl[v], z=wz[v], wy=wy[v], wall=wb[v])
def ceiling_lamp(s, era):   # frosted globe on a short stem, painted for its distance
    L = Layer(w=80, h=60); r = max(2, 9 * s); q = L.rect(40 - 1, 8, 2, 6 * s + 2); L.put(q, 'metal', .7); k = L.ell(40, 12 + 6 * s + r * .5, r, r * .8); part(L, k, 'glow', .8, .92 if era == 'then' or s > 1.1 else .10); z = L.ell(40, 10 + 6 * s, r * .8, max(1, 2 * s)); L.put(z, 'metal', .74); return L
LAMPZ = (1.22, 1.75, 2.35, 3.0)

def free_seat(q, old):   # purple leather, one worn patch; foot of the pedestal on the floor. (SC, 0) = the point (X 0, Y 60) of the aisle
    L = Layer(w=SW, h=int(190 * q) + 10); sp = L.m.shape; X, Y = (L.xx - SC) / q, L.yy / q + 60; st = blobs(sp, 311, max(3, int(9 * q)), 3); B = lambda x, y, w, h, r: rr(L, round(SC + x * q), round((y - 60) * q), round(w * q), max(1, round(h * q)), r * q)
    k = B(-6, 170, 12, 58, 1); part(L, k, 'metal', q8(.46 - .03 * X)); k = B(-22, 226, 44, 7, 3); part(L, k, 'metal', .44); L.rim(k, 0, -1, .2, -.1)
    for x in (-33, 29): k = B(x, 92, 4, 70, 2); part(L, k, 'metal', .7); L.rim(k, -1, -1, .2, -.2)
    b = B(-29, 82, 58, 82, 11); part(L, b, 'plum', np.clip(.82 - .00036 * X ** 2 - .0012 * (Y - 82) + .06 * st, 0, 1)); L.rim(b, 0, -1, .16, -.2)
    for x in (-15, -1, 14): L.add(b & L.rect(SC + round(x * q), 6 * q, 1, 76 * q + 16), -.20); L.add(b & L.rect(SC + round(x * q) + 1, 6 * q, 1, 76 * q + 16), .08)
    if q > .8:
        for y in (98, 116): [L.put(L.rect(SC + x, round((y - 60) * q), 2, 2), 'plum', .34) or L.add(L.rect(SC + x, round((y - 60) * q) - 1, 2, 1), .12) for x in (-23, -9, 6, 21)]
    if old: k = b & (blobs(sp, 314, 5, 2) > .62) & (np.abs(X) > 19); L.put(k, 'skin', .6); L.add(k & ~sh(k, 0, 1), .1)
    c = B(-34, 154, 68, 24, 8); part(L, c, 'plum', np.clip(.92 - .022 * np.clip(Y - 162, 0, 99) + .05 * st, 0, 1)); L.rim(c, 0, -1, .1, -.25); L.add(c & (np.abs(Y - 167) < .5 / q), -.22)
    L.add(b & (Y > 146), -.18); return outline(L)

# ---- one passenger: seat back, head with hat (it can turn by whole pixels), coat with raised collar over it
def _spr(q): return Layer(w=SW, h=int(150 * q) + SB + 8)
def p_seat(q):
    L = _spr(q); sp = L.m.shape; st = blobs(sp, 321, max(3, int(9 * q)), 2); B = lambda x, y, w, h, r: rr(L, round(SC + x * q), round(SB + y * q), round(w * q) + 1, max(2, round(h * q)), r * q)
    k = B(-4, 80, 8, 50, 1); part(L, k, 'metal', .42); k = B(-14, 129, 28, 6, 2); part(L, k, 'metal', .40)
    k = B(-27, 6, 54, 66, 9); part(L, k, 'plum', q8(.60 + .06 * st)); L.rim(k, 0, -1, .2, -.1); L.rim(k, -1, 0, .12, -.1)
    k = B(-30, 58, 60, 23, 7); part(L, k, 'plum', q8(.66 + .05 * st)); L.rim(k, 0, -1, .2, -.2); return outline(L)
def p_coat(q, mat, base, prop, lady, seed):
    L = _spr(q); sp = L.m.shape; P = lambda pts: L.poly([(SC + a * q, SB + b * q) for a, b in pts]); x, y = (L.xx - SC) / q, (L.yy - SB) / q; st = blobs(sp, seed, max(3, int(9 * q)), 2); g = tex(sp, seed, 2, 8)
    B = lambda x0, y0, w, h, r: rr(L, round(SC + x0 * q), round(SB + y0 * q), round(w * q) + 1, max(2, round(h * q)), r * q); lit = lambda k, d=.16: L.add(k & ~sh(k, 1, 1), d)
    w = 22 if lady else 25
    for sg in (-1, 1):   # shins, shoes
        k = P([(sg * 5, 76), (sg * 16, 76), (sg * 14, 126), (sg * 7, 126)]); part(L, k, 'skin' if lady else 'coat', q8(.30 if lady else .46)); lit(k, .12); k = P([(sg * 4, 125), (sg * 15, 125), (sg * 17, 135), (sg * 4, 135)]); part(L, k, 'wood', .22); L.add(k & ~sh(k, 0, 1), .3)
    k = P([(-9, 16), (9, 16), (14, 26), (w - 2, 32), (w, 44), (w - 1, 66), (1 - w, 66), (-w, 44), (2 - w, 32), (-14, 26)])
    v = base - .006 * x + .16 * np.exp(-((x + 9 + .06 * y) / 2.5) ** 2) - .14 * np.exp(-((x + 4 + .05 * y) / 2) ** 2) - .12 * np.exp(-((x - 13 + .10 * y) / 2) ** 2) + .05 * st + .05 * g - .010 * np.clip(y - 48, 0, 99)
    part(L, k, mat, q8(v)); lit(k, .20); L.add(k & ~sh(k, -1, 0), -.1)
    for sg in (-1, 1):   # skirt of the coat over the thighs, knees towards us
        k = B(sg * 11 - 10, 54, 20, 30, 7); part(L, k, mat, q8(base + .08 - .017 * np.clip(y - 60, 0, 99) - .010 * (x - sg * 11) + .05 * st)); lit(k, .14)
        k = P([(sg * w, 34), (sg * (w + 3), 44), (sg * (w + 1), 60), (sg * 8, 66), (sg * 7, 57), (sg * (w - 7), 50)]); part(L, k, mat, q8(base + .04 - .06 * (sg > 0) + .04 * g)); lit(k, .16)      # arm folded to the lap
    if q > .55:
        L.add(L.line([(SC, SB + 40 * q), (SC, SB + 56 * q)], 1), -.2)
        for b in (42, 50): L.put(L.rect(SC + 2, round(SB + b * q), max(1, round(2 * q)), max(1, round(2 * q))), 'glow', .5)
    for sg in (-1, 1): k = P([(sg * 13, 13), (sg * 16, 19), (sg * 14, 28), (sg * 1, 38), (sg * 3, 27), (sg * 8, 20)]); part(L, k, mat, q8(base + .14 - .1 * (sg > 0))); lit(k, .16)          # collar up against the cold
    k = P([(-8, 57), (8, 57), (9, 64), (2, 67), (-8, 65)]); part(L, k, 'wood' if seed % 2 else 'coat', q8(.52 - .02 * x)); lit(k, .16)                                                      # gloved hands in the lap
    if q > .55: [L.add(L.rect(SC + round(a * q), SB + round(59 * q), 1, round(5 * q)), -.2) for a in (-4, -1, 3, 6)]
    if prop == 'bag': k = B(-13, 52, 26, 19, 3); part(L, k, 'wood', q8(.44 + .05 * g)); lit(k); L.put(L.rect(SC - 1, round(SB + 53 * q), 2, max(1, round(3 * q))), 'glow', .6)
    if prop == 'umbrella': k = P([(17, 50), (20, 50), (24, 132), (22, 134)]); part(L, k, 'coat', .62); lit(k, .2); k = P([(15, 44), (21, 44), (21, 51), (18, 51)]); part(L, k, 'wood', .62)
    r = np.random.default_rng(seed)
    for _ in range(int(26 * q)):   # rain still sitting on the shoulders
        a = r.uniform(-24, 24); b = 27 + abs(a) * .35 + r.uniform(0, 9); k = L.rect(round(SC + a * q), round(SB + b * q), 1, 1) & (L.m == MATS[mat]); L.put(k, 'white', .62)
    return outline(L)
def p_paper(q):   # a newspaper held up in front of the whole face
    L = _spr(q); P = lambda pts: L.poly([(SC + a * q, SB + b * q) for a, b in pts]); g = tex(L.m.shape, 9, 2, 5, 1)
    for sg in (-1, 1):
        k = P([(0, 6), (sg * 24, 2), (sg * 25, 40), (0, 45)]); part(L, k, 'white', q8(.60 if sg < 0 else .50)); z = P([(sg * 3, 12), (sg * 21, 9), (sg * 22, 37), (sg * 3, 41)]) & (L.yy.astype(int) % 2 == 0) & (g < .3); L.add(z, -.16); k = P([(sg * 4, 9), (sg * 20, 6), (sg * 20, 10), (sg * 4, 13)]); L.add(k, -.28)
        k = P([(sg * 22, 24), (sg * 27, 24), (sg * 28, 34), (sg * 22, 35)]); part(L, k, 'wood', .5); L.add(k & ~sh(k, 0, 1), .2)
    return outline(L)
def p_hat(L, q, kind, d, dy, mat, base, front):   # hat on a head that faces d (-1 left, 1 right); front = we look at the bowed crown
    P = lambda pts: L.poly([(SC + d * a * q, SB + (b + dy) * q) for a, b in pts]); x = (L.xx - SC) / q; f = .05 * tex(L.m.shape, 44, 2, 5, 1); lit = lambda k, v=.18: L.add(k & ~sh(k, 1, 1), v); s = lambda v: q8(v - .010 * x + f)
    if kind == 'scarf':
        k = P([(-12, 14), (-13, 2), (-11, -9), (-4, -15), (4, -14), (10, -7), (10, -2), (5, 0), (4, 12), (6, 17), (-2, 21), (-9, 20)]); part(L, k, 'red', s(.52)); lit(k); [L.add(L.rect(round(SC + d * a * q), round(SB + (b + dy) * q), 1, 1), .25) for a, b in ((-8, -6), (-3, -10), (2, -6), (-7, 1), (-2, -2), (0, 5), (-6, 8), (-4, 14))]; return
    if kind == 'cloche':
        k = P([(-13, 7), (-13, -6), (-7, -15), (3, -16), (10, -9), (13, 1), (15, 4), (6, 4), (-4, 8)]); part(L, k, 'plum', s(.60)); lit(k); k = P([(-13, 0), (12, -4), (13, 0), (-13, 4)]); L.put(k, 'paper', s(.62)); return
    if kind == 'bow':   # the head scarf from the front, face down
        k = P([(-12, 12), (-13, 0), (-10, -10), (0, -14), (10, -10), (13, 0), (12, 12), (5, 19), (-5, 19)]); part(L, k, 'red', s(.52)); lit(k); [L.add(L.rect(round(SC + a * q), round(SB + (b + dy) * q), 1, 1), .25) for a, b in ((-6, -7), (0, -10), (6, -6), (-9, 0), (-3, -2), (3, 0), (8, 3), (-6, 6), (1, 6), (5, 11), (-3, 12))]; return
    if kind == 'cap':
        k = P([(-13, 2), (-14, -5), (-8, -11), (3, -12), (11, -8), (13, -2), (19, 1), (18, 4), (8, 3), (-4, 3)]); part(L, k, 'wood2', s(.62)); lit(k); L.add(P([(6, 0), (18, 1), (18, 4), (8, 3)]), -.24); return
    if kind == 'bowler': c = [(-11, 0), (-12, -8), (-8, -16), (0, -19), (8, -16), (12, -8), (11, 0)]; bw = 17
    elif kind == 'wide': c = [(-11, 0), (-11, -9), (-6, -13), (4, -13), (11, -9), (11, 0)]; bw = 26
    else: c = [(-11, 0), (-11, -13), (-8, -18), (-1, -17 if q > .7 else -19), (6, -20), (10, -15), (11, 0)]; bw = 21
    k = P(c); part(L, k, mat, s(base)); lit(k); L.add(P([(-2, -16), (1, -16), (1, -8), (-1, -8)]) & k, -.12); k = k & (L.yy >= SB + (dy - 5) * q) & (L.yy < SB + (dy - .5) * q); L.put(k, 'red' if kind == 'fedora' and int(base * 100) % 2 else 'coat', .5 if kind == 'fedora' else .3)
    t = 0 if front else 1.6; y0 = SB + (dy + (1.5 if front else 0)) * q; cx = SC + (0 if front else d * 2 * q); u = np.clip((L.xx - cx) / (bw * q), -1, 1); mid = y0 + t * d * u * q * 1.2; hh = (5.2 if front else 3.4) * q * np.sqrt(1 - u ** 2) + .5
    k = (np.abs(L.xx - cx) <= bw * q) & (np.abs(L.yy - mid) <= hh) & ~(P(c) & (L.yy < y0 - .3 * q)); part(L, k, mat, s(base + .06)); L.add(k & ~sh(k, 0, 1), .16); L.add(k & ~sh(k, 0, -1), -.22)
def p_head(q, kind, d, pose, i):   # never a face: a dark profile turned to the window with the brim pulled low, or only the crown of a bowed hat
    L = _spr(q); P = lambda pts, dy=0: L.poly([(SC + d * a * q, SB + (b + dy) * q) for a, b in pts]); mat, base = [('coat', .74), ('wood2', .56), ('coat', .82), ('metal', .40), ('wood', .37), ('jean', .47)][i % 6]
    if pose == 'away':
        k = P([(-9, 10), (5, 10), (5, 28), (-9, 28)]); L.put(k, 'skin', .22)
        k = P([(-9, -4), (11, -4), (12, 4), (19, 11), (13, 12), (14, 14), (12, 16), (11, 20), (3, 21), (-4, 17), (-9, 12)]); y = (L.yy - SB) / q; part(L, k, 'skin', q8(np.where(y < 3, .32, np.where(y < 7, .50, .64)) - .012 * d * (L.xx - SC) / q - .10 * (y > 16))); L.add(k & ~sh(k, 0, -1), -.12)
        if kind != 'scarf': k = P([(-13, -5), (0, -5), (0, 5), (-3, 6), (-4, 16), (-9, 19), (-14, 10)]); part(L, k, ('wood', 'coat', 'white')[i % 3], q8((.20, .42, .46)[i % 3] + .06 * tex(L.m.shape, i, 2, 4))); k = L.ell(SC - d * 2.5 * q, SB + 9 * q, 2.6 * q, 3.6 * q); L.put(k, 'skin', .56); L.put(L.ell(SC - d * 2.5 * q, SB + 9 * q, 1 * q, 2 * q), 'skin', .25)
        p_hat(L, q, kind, d, -2, mat, base, False)
    else:
        k = P([(-9, 2), (9, 2), (7, 17), (-7, 17)]); part(L, k, 'coat', .16); p_hat(L, q, kind if kind != 'scarf' else 'bow', d, 7 if pose == 'down' else 1, mat, base, True)
    return outline(L)
def dead(q):   # the same 23 as the Shorts paint them: black coats, wide hats with a red band, looking straight ahead
    c = min(tseat.CHIN, key=lambda k: abs(k - q)); o = {}
    L = _spr(q); b = tseat.body(1. if q > .84 else q); stamp(L, b, 0 + SC - tseat.SC, SB - tseat.SB); o['body'] = L
    L = _spr(q); r = tseat.CHIN[c]; bits(L, SC - len(r[0]) // 2, SB + 1, r, 'pale'); L.s *= .78 if q > .8 else 1; o['head'] = outline(L)
    L = _spr(q); ps.hat(L, SC, SB, .23 * q); L.add(L.m == MATS['red'], .10); k = L.m == MATS['coat']; L.add(k & ~sh(k, 0, 1), .16); o['hat'] = outline(L); return o

def rows(cam): dz = CAMS[cam]; return [(i, 1 / (z - dz)) for i, z in enumerate(ROWZ) if .3 < 1 / (z - dz) < 1.5]
def _sprites(era, cam):
    o = {}
    for r, q in rows(cam):
        if era == 'dead': o[r] = dead(q); continue
        o[r, 'seat'] = p_seat(q)
        for i, (z, X, co, hat, pose, prop) in enumerate(PEOPLE):
            if z == r: o[i, 'coat'] = p_coat(q, *COATS[co], prop, hat in ('scarf', 'cloche', 'wide'), 40 + i); o[i, 'away'] = p_head(q, hat, 1 if X > 0 else -1, 'away', i); o[i, 'down'] = p_head(q, hat, 1 if X > 0 else -1, 'down', i); o[i, 'paper'] = p_paper(q) if pose == 'paper' else None
    return o
def crowd(era, cam, t=0., turn=1., bow=0., move=1.):
    """-> (everybody behind the free seat, everybody in front of it). turn 0..1: how many have turned away (the rest sit with bowed hats); bow: the dead bow their hats by px; move: sway of the bus."""
    F = got(('spr', era, cam), _sprites, era, cam); out = blank(), blank()
    for r, q in rows(cam)[::-1]:
        o = out[ROWZ[r] < SEATZ]; Y = HY + BRIM * q
        for i, (z, X, co, hat, pose, prop) in sorted(((i, p) for i, p in enumerate(PEOPLE) if p[0] == r), key=lambda a: -abs(a[1][1])):
            x0, y0 = round(240 + X * q + 1.1 * q * move * np.sin(t * 1.9 - z * .6) * (era == 'then')) - SC, round(Y) - SB; sw = np.sin(t * 2.1 + i * 2.4 + z) * move
            if era == 'dead':
                b = round(bow * q); f = F[r]; stamp(o, f['body'], x0, y0); stamp(o, f['head'], x0, y0 + b // 2); stamp(o, f['hat'], x0, y0 + b); continue
            hx = int(round(.9 * sw * q)); br = int(np.sin(t * 1.5 + i) > .4) * (q > .7); d = 1 if X > 0 else -1; u = turn * 1.35 - ((i * 7) % 23) / 23 * .35 - .0
            p = pose if pose != 'away' else ('away' if u >= 1 or (i * 7) % 23 / 23 < turn - .001 else 'down')
            stamp(o, F[r, 'seat'], x0, y0); stamp(o, F[i, 'away' if p == 'paper' else p], x0 + hx, y0); stamp(o, F[i, 'coat'], x0, y0 - br)
            if p == 'paper': stamp(o, F[i, 'paper'], x0 + int(np.sin(t * 1.1) > .7), y0)
    return out
def seat_at(cam, old, hat=False):
    q = 1 / (SEATZ - CAMS[cam]); L = blank(); stamp(L, free_seat(q, old), 240 - SC, HY + 60 * q)
    if hat: h = tseat.seat_hat(); L = merge(L, lift(h, 105, round(HY + 162 * q) - 261))
    return L

def inside(era='then', people=True, seat=True, cam='wide', t=0., hat=False, **kw):
    """The interior looking down the aisle, as compose() parts [(Layer, dx, dy, 1.)] back to front. seat = the free purple seat."""
    L = [(got(('room', era, cam), room, era, CAMS[cam])['L'], 0, 0, 1.)]; rs = crowd(era, cam, t, **kw) if people else ()
    return L + [(o, 0, 0, 1.) for o in (*rs[:1], *([got(('seat', era, cam, hat), seat_at, cam, era == 'dead', hat)] if seat else []), *rs[1:])]

def aisle(t, cam='wide', era='then', sway=1., turn=1., bow=0., light=1., spot=0., dx=0, hat=False, go=1., seat=1.):
    """Finished picture of the aisle. sway = lamps and people moving with the bus, spot 0..1 = everything sinks into the dark but the free seat, go = the night passing outside, seat = light on the free seat."""
    P = got(('room', era, cam), room, era, CAMS[cam]); sc = 1 / (SEATZ - CAMS[cam]); G = got(('gl', era, cam), lambda: dict(st=streaks((H, W), 5, 3, 9, axis=0, keep=.5)))
    a = np.sin(t * 1.9) * sway; fl = 1 + .02 * np.sin(t * 5.1) + .015 * np.sin(t * 13); lz = [z for z in LAMPZ if .3 < 1 / (z - CAMS[cam]) < 1.6]; pool = np.zeros((H, W), np.float32); lamps = []
    for i, z in enumerate(lz):
        s = 1 / (z - CAMS[cam]); x = 240 + 3 * s * np.sin(t * 1.9 - i * .5) * sway; lamps.append((s, x)); pool += lamp(x + 6 * s * a, HY + 90 * s, 190 * s, (.44, .30, .16, .08)[i] if era == 'then' else .16 * (i < 1), sx=1.5)
    base = (.66 if era == 'then' else .80) * light * (1 - .45 * spot); li = (base + pool * light * (1 - .72 * spot)) * fl; ss = lamp(240, HY + 140 * sc, 95 * sc, 1., sy=1.15)
    passing = np.exp(-((P['z'] - (4.2 - (t * .9 * go) % 5.2)) / .16) ** 2) * .5 * go                                     # a light outside goes by, from the back window to us
    rl = li + spot * .5 * ss + np.where(P['gl'], .26 * (np.roll(G['st'], int(t * 14) * 2, 0) > .3) + passing, passing * .3)
    parts = [(P['L'], dx // 2, 0, rl)]; S_ = got(('seat', era, cam, hat), seat_at, cam, era == 'dead', hat)
    far, near = crowd(era, cam, t, turn, bow, sway); lp = blank(); parts += [(far, dx, 0, li * .96 + .10 * ss * spot), (S_, dx, 0, li * (.86 if era == 'then' else 1.) * seat + ((.12 if era == 'then' else .3) + .75 * spot) * ss * seat), (near, dx, 0, li * 1.10 + .10 * ss * spot)]
    for s, x in lamps[::-1]: stamp(lp, got(('lamp', era, round(s, 2)), ceiling_lamp, s, era), round(x) - 40, HY - 66 * s - 9)
    lp.e *= max(0, 1 - .75 * spot) * light; parts.append((lp, dx // 2, 0, .8 * light))
    img = paint(parts)
    if era == 'dead':   # the one lamp that still burns throws a cone on the seat
        s, x = lamps[0]; y0, y1 = 12, HY + 168 * sc; h = 16 + (YY - y0) * .30; q = np.clip((h - np.abs(XX - 240 - dx)) / 16, 0, 1) * np.clip((YY - y0) / 14, 0, 1) * np.clip((y1 + 26 - YY) / 40, 0, 1); img = np.clip(img + np.array((255, 190, 100)) * bands(q * (.35 + .65 * spot), 4)[..., None] * .17 * fl, 0, 255).astype(np.uint8)
    for s, x in lamps[:1] if era == 'dead' else lamps: img = bloom(img, x + dx // 2, HY - 66 * s + 12 * s + 6, 34 * s, (255, 200, 110), (.42 if era == 'then' else .10) * fl * light * (1 - .8 * spot), 5)
    return img


# ================================================================== small tools for the shots
S = lambda n: (n + .5) / 8
def over(img, parts): return paint(parts, img)
def tube(L, pts, rad, mat, base, amp=.26, light=(-.6, -.8)): return ps.limb(L, pts, rad, mat, base, amp, light)
def flick(t): return 1 + .02 * np.sin(t * 5.1) + .015 * np.sin(t * 13)
def glow(img, a, col): a = (np.floor(np.clip(a, 0, 1) * 5 + BAYER * .9) / 5 if np.ndim(a) else a); return np.clip(img + (np.array(col) - img * .4) * (a[..., None] if np.ndim(a) else a), 0, 255).astype(np.uint8)
def cap_back():   # Tobias from behind: crown of the cap, red band, cropped hair, collar, shoulders with straps. Middle x 240, band y 74; light from the right. -> body, head
    B = Layer(); P = lambda L, pts: L.poly([(240 + a, b) for a, b in pts]); x = B.xx - 240; f = blobs(B.m.shape, 7, 16, 2)
    k = P(B, [(-24, 118), (24, 118), (30, 172), (-30, 172)]); part(B, k, 'skin', q8(.34 + .006 * x))
    k = P(B, [(-34, 148), (-70, 160), (-104, 176), (-122, 206), (-132, 320), (132, 320), (122, 206), (104, 176), (70, 160), (34, 148)]); part(B, k, 'jean', q8(.46 + .0018 * x - .0012 * np.clip(B.yy - 160, 0, 200)))
    for p, d in (([(0, 172), (1, 320)], -.14), ([(-78, 172), (-86, 214), (-84, 320)], -.12), ([(78, 172), (86, 214), (84, 320)], -.12), ([(-40, 196), (-30, 240), (-36, 300)], -.08), ([(46, 192), (36, 236), (44, 300)], -.08)): z = B.line([(240 + a, b) for a, b in p], 2); B.add(z & k, d); B.add(sh(z, 2, 0) & k, .09)
    B.add(k & ~sh(k, -1, 1), .30); B.add(k & ~sh(k, -2, 2), .12)
    for sg in (-1, 1): z = P(B, [(sg * 40, 152), (sg * 96, 172), (sg * 92, 182), (sg * 38, 163)]); part(B, z, 'jean', S(3 + (sg > 0))); L_ = B.ell(240 + sg * 50, 160, 3, 3); part(B, L_, 'glow', .5 + .2 * (sg > 0))
    k = P(B, [(-33, 136), (33, 136), (37, 158), (0, 166), (-37, 158)]); part(B, k, 'jean', q8(.50 + .003 * x)); B.add(k & ~sh(k, 0, 1), .16); k = P(B, [(-28, 130), (28, 130), (32, 137), (-32, 137)]); part(B, k, 'white', q8(.52 + .005 * x))
    A = Layer(); k = P(A, [(-44, 74), (-46, 96), (-40, 116), (-26, 128), (26, 128), (40, 116), (46, 96), (44, 74)]); part(A, k, 'wood', q8(.30 + .0035 * x + .07 * streaks(A.m.shape, 8, 3, 9, axis=0))); z = k & (A.yy > 112); A.put(z, 'skin', q8(.36 + .006 * x)); A.add(k & ~sh(k, -1, 0), .2)
    for sg in (-1, 1): z = A.ell(240 + sg * 47, 98, 6, 11); part(A, z, 'skin', .42 + .16 * (sg > 0)); A.add(A.ell(240 + sg * 48, 98, 3, 7), -.14)
    k = P(A, [(-46, 64), (-62, 48), (-60, 32), (-40, 20), (-8, 14), (24, 16), (50, 26), (62, 42), (58, 54), (46, 64)]); part(A, k, 'jean', q8(.50 + .0030 * x)); A.add(k & ~sh(k, -1, 1), .24)
    for p in ([(-52, 58), (-44, 42), (-30, 32)], [(-14, 60), (-12, 44), (-2, 34)], [(24, 60), (22, 44), (10, 34)], [(48, 58), (44, 42), (32, 32)]): z = A.line([(240 + a, b) for a, b in p], 2); A.add(z & k, -.12); A.add(sh(z, -2, 0) & k, .08)
    k = P(A, [(-47, 58), (0, 66), (47, 58), (47, 78), (0, 86), (-47, 78)]); part(A, k, 'red', q8(.44 + .004 * x)); [A.put(A.line([(240 - 46, 60 + o), (240, 68 + o), (240 + 46, 60 + o)], 1), 'glow', .30 + .1 * (o > 0)) for o in (0, 15)]
    return B, A

# ---- the door, seen from the driver's seat
DX0, DX1, DY0, DY1 = 126, 354, 6, 232
def doorway(era):   # the inside wall round the opening: cream above, red below, chrome poles, ticket machine, step edge
    L = Layer(); sp = L.m.shape; st, g = blobs(sp, 21, 26, 3), streaks(sp, 22, 5, 20); old = era == 'dead'; A = L.m == 0; hole = rr(L, DX0, DY0, DX1 - DX0, DY1 - DY0 + 60, 8)
    L.put(A, 'wood2' if old else 'paper', np.clip((.56 if old else .80) + (.05 * st if old else 0) + .02 * g, 0, 1)); L.add(A & (np.abs(L.xx % 62 - 31) < .6), -.12); k = L.yy > 128; L.put(k, 'wood' if old else 'red', np.clip((.30 if old else .40) + .05 * g + .04 * st, 0, 1)); L.put(L.rect(-PAD, 124, 600, 5), 'metal', .66); L.add(L.rect(-PAD, 128, 600, 1), -.3); L.add(L.rect(-PAD, 124, 600, 1), .18)
    for x in range(-14, 500, 19): L.add(L.rect(x, 130, 1, 110), -.14); L.add(L.rect(x + 1, 130, 1, 110), .07)
    r = rr(L, DX0 - 7, DY0 - 7, DX1 - DX0 + 14, DY1 - DY0 + 80, 11); L.put(r, 'metal', .56); L.rim(r, 0, -1, .2, -.2); L.rim(r, 1, 0, .15, -.2); L.put(rr(L, DX0 - 2, DY0 - 2, DX1 - DX0 + 4, DY1 - DY0 + 60, 9), 'void', .5)
    # left: the side of the dashboard with the ticket machine; right: notice, a seat end and an umbrella left to drip
    k = L.poly([(-PAD, 96), (60, 104), (78, 118), (84, 270), (-PAD, 270)]); part(L, k, 'metal', q8(.46 - .0008 * (L.yy - 100) + .05 * st * old)); L.add(k & ~sh(k, 0, 1), .2); L.add(k & ~sh(k, -1, 0), -.14); k = rr(L, 14, 62, 40, 46, 5); part(L, k, 'wood', q8(.52 + .05 * g)); L.rim(k, -1, -1, .16, -.16)
    for i in range(3): k = rr(L, 19 + 11 * i, 68, 8, 14, 2); part(L, k, 'white', .62); L.put(L.rect(21 + 11 * i, 72, 4, 1), 'red', .5); L.put(L.rect(21 + 11 * i, 75, 3, 1), 'void', .5)
    k = L.rect(18, 88, 32, 5); part(L, k, 'void', .4); k = L.rect(26, 89, 14, 12); part(L, k, 'paper', .82); L.put(L.rect(29, 93, 8, 1), 'red', .4); k = L.ell(62, 82, 5, 5); part(L, k, 'glow', .55); L.put(L.line([(54, 82), (62, 82), (62, 72)], 2), 'metal', .7)
    k = rr(L, 386, 36, 62, 44, 3); part(L, k, 'white', .66 if not old else .30); L.rim(k, -1, -1, .15, -.2); old or L.text(399, 44, 'ROUTE', 'red', .5); old or L.text(405, 54, '13', 'red', .55, 16)
    k = rr(L, 408, 140, 90, 90, 14); part(L, k, 'plum', q8(.56 + .06 * st)); L.rim(k, -1, -1, .2, -.1); k = rr(L, 398, 212, 110, 30, 9); part(L, k, 'plum', q8(.66 + .05 * st)); L.rim(k, 0, -1, .2, -.2)
    for x in (104, 372): k = L.rect(x, -PAD, 6, 280); part(L, k, 'metal', .60); L.add(L.rect(x + 1, -PAD, 2, 280), .2); L.add(L.rect(x + 5, -PAD, 1, 280), -.2); k = L.rect(x - 2, 126, 10, 6); part(L, k, 'metal', .5); L.add(k & ~sh(k, 0, 1), .2)
    if old: tbus.rust(L, L.m > 0, 78, .20)
    L.put(L.rect(-PAD, DY1 + 8, 600, 70), 'wood', np.clip(.30 + .06 * g, 0, 1)); k = L.rect(DX0 - 30, DY1, DX1 - DX0 + 60, 9); part(L, k, 'metal', .62); L.add(L.rect(DX0 - 30, DY1, 300, 1), .22); [L.add(L.rect(x, DY1 + 4, 4, 2), -.3) for x in range(DX0 - 26, DX1 + 28, 9)]
    k = L.poly([(DX0 + 10, DY1 + 10), (DX1 - 10, DY1 + 10), (DX1 + 14, 300), (DX0 - 14, 300)]); L.put(k, 'red', np.clip(.40 + .03 * g, 0, 1)); L.put(L.line([(DX0 + 14, DY1 + 10), (DX0 - 8, 300)], 2) | L.line([(DX1 - 14, DY1 + 10), (DX1 + 8, 300)], 2), 'glow', .30)
    hole &= L.yy < DY1
    for f in 'mse': getattr(L, f)[hole] = 0
    return L
def leaves(c, era='then', x0=DX0, x1=DX1, y0=DY0, y1=DY1, gy=150):   # two folding leaves of two panels each; c 1 shut .. .15 folded back. Glass stays open
    L = blank(); mat = 'red'; n = (x1 - x0) / 4; box = lambda x, y, w, h, m, s_: tbus.leaf_box(L, round(x), y, round(w), h, m, s_, TX); TX = got(('tx', era), lambda: (.07 if era == 'then' else .10) * blobs(L.m.shape, 5, 20, 3) + .03 * streaks(L.m.shape, 6, 5, 20, axis=0)); fold = (1 - c) * .16; b0 = .52 if era == 'then' else .40
    for sd in (0, 1):
        for j in (0, 1):
            w = max(7, round(n * c) + (1 if j else 0)); x = x0 + j * round(n * c) if sd == 0 else x1 - w - j * round(n * c); b = b0 + (fold if j == sd else -fold); e = max(2, min(6, w // 5)); box(x, y0, w, y1 - y0, mat, b); box(x, y0, 1, y1 - y0, mat, b + .18); box(x + w - 1, y0, 1, y1 - y0, mat, b - .26)
            if w - 2 * e > 1:
                box(x + e - 1, y0 + 9, w - 2 * e + 2, gy - y0, 'void', .5); s_ = slice(y0 + 10 + PAD, gy + 8 + PAD), slice(round(x + e) + PAD, round(x + w - e) + PAD)
                for f in 'mse': getattr(L, f)[s_] = 0
                box(x + e, gy + 8, w - 2 * e, 2, 'metal', .7); box(x + e, gy + 20, w - 2 * e, y1 - gy - 34, mat, b - .10); box(x + e, gy + 20, w - 2 * e, 1, mat, .18); box(x + e, y1 - 14, w - 2 * e, 1, mat, b + .16)
            if j: r = x + w - 3 if sd == 0 else x; box(r, y0, 3, y1 - y0, 'void', .7)
            else: h = x + w - 1 if sd == 0 else x; [box(h - 1, y, 3, 9, 'metal', .7) for y in (y0 + 14, (y0 + gy) // 2, gy + 14, y1 - 20)]
    return L
def shine(img, c, x0=DX0, x1=DX1, y0=DY0, gy=150, a=.10, tint=(150, 180, 190)):   # the glass of the leaves: a slanting reflection and a little dirt
    w = (x1 - x0) / 2 * c; k = ((XX > x0) & (XX < x0 + w) | (XX < x1) & (XX > x1 - w)) & (YY > y0 + 10) & (YY < gy + 8); q = a * (.5 + 1.0 * (np.abs((XX + YY * .5) % 74 - 30) < 9)) * k; return (img + (np.array(tint) - img) * q[..., None]).astype(np.uint8)
def rain_in(img, t, a=1.):   # drops blown in over the step
    r = np.random.default_rng(3); n = 46; x0, y0, v = r.uniform(DX0, DX1, n), r.uniform(0, 1, n), r.uniform(1.1, 1.7, n); f = (y0 + t * v) % 1; x, y = x0 + (x0 - 240) * .30 * f + 10 * f, 120 + 150 * f ** 1.5
    for j in range(5): X, Y = np.clip(x - j * .5, 0, W - 1).astype(int), np.clip(y - j, 0, H - 1).astype(int); k = r.random(n) < a; img[Y[k], X[k]] = (img[Y[k], X[k]] * .45 + np.array((176, 200, 208)) * .55).astype(np.uint8)
    return img

# ================================================================== chapter 3: warm evening
def _trees(i):   # one evening strip, 480 px period, drawn twice: far hills, wood, near trunks
    L = Layer(w=960); r = np.random.default_rng(40 + i)
    if i == 0:
        L.put(L.yy > -99, 'glow', np.clip(.86 - .0040 * np.abs(L.yy - 120) - .10 * (L.yy < 40) + .05 * blobs(L.m.shape, 3, 50, 2), 0, .99), .55); k = L.yy > 118 + 9 * np.sin(L.xx * 2 * np.pi / 240) + 5 * np.sin(L.xx * 2 * np.pi / 96); L.put(k, 'plum', .62); return L
    y = (150, 176, 210)[i]
    L.put(L.yy > y - 8 + 4 * np.sin(L.xx * 2 * np.pi / 120), ('', 'leaf', 'leaf')[i], (0, .44, .24)[i])
    for _ in range((0, 26, 5)[i]):
        x = int(r.uniform(0, 480)); h = int(r.uniform(60, 100) if i == 1 else 230); C_ = Layer(w=130, h=250); (conifer(C_, 65, 240, h, h * .42, 'leaf', int(r.integers(999)), .50) if i == 1 else trunk(C_, 65, 0, 246, r.integers(12, 20), 'wood', int(r.integers(999)), .30, -1))
        for o in (-480, 0, 480): stamp(L, C_, x + o - 65, y - 236)
    return L
def _cab():   # behind Tobias: the big side window, cream frame, red panel, the pole and the first passengers' seat
    L = Layer(); sp = L.m.shape; st, g = blobs(sp, 51, 26, 3), streaks(sp, 52, 5, 20); L.put(L.m == 0, 'paper', np.clip(.80 + .02 * g - .0005 * L.xx, 0, 1)); k = L.yy > 176; L.put(k, 'red', np.clip(.50 + .05 * g - .0006 * L.xx, 0, 1)); L.put(L.rect(-PAD, 172, 600, 5), 'metal', .74); L.add(L.rect(-PAD, 176, 600, 2), -.3)
    hole = np.zeros(sp, bool)
    for x, w in ((-40, 176), (150, 172), (336, 92)): k = rr(L, x - 5, 13, w + 10, 150, 12); L.put(k, 'metal', .70); L.rim(k, 0, -1, .18, -.25); L.rim(k, -1, 0, .1, -.2); hole |= rr(L, x, 18, w, 140, 9)
    for f in 'mse': getattr(L, f)[hole] = 0
    k = L.rect(-PAD, 84, 600, 2) & hole; L.put(k, 'metal', .6)
    k = rr(L, 372, 128, 130, 170, 16); part(L, k, 'plum', q8(.70 - .0008 * (L.yy - 128))); L.rim(k, -1, -1, .2, -.1); [L.add(L.rect(x, 136, 1, 160) & k, -.16) or L.add(L.rect(x + 1, 136, 1, 160) & k, .08) for x in (398, 424, 450)]
    k = L.rect(352, -PAD, 7, 330); part(L, k, 'metal', .66); L.add(L.rect(353, -PAD, 2, 330), .2); L.add(L.rect(358, -PAD, 1, 330), -.2); return L
def _front_wheel():   # the steering wheel between him and us
    L = Layer(); x, y = L.xx - 200, L.yy - 306; r = np.hypot(x / 122, y / 88); k = (r < 1.045) & (r > .955); part(L, k, 'coat', q8(np.where(r > 1.0, .70, .52) + .10 * (x < -40))); L.add(k & ~sh(k, 0, 1), .22)
    for sg in (-1, 1): k = L.poly([(200 + sg * 30, 290), (200 + sg * 108, 262), (200 + sg * 112, 270), (200 + sg * 34, 304)]); part(L, k, 'metal', .55); L.add(k & ~sh(k, 0, 1), .2)
    k = L.ell(200, 300, 40, 28); part(L, k, 'coat', .55); L.rim(k, 0, -1, .2, 0); return outline(L)
def _front_hand(sg):   # sleeve from below, fingers folded over the rim towards us
    L = Layer(w=120, h=120); tube(L, [(60 + sg * 30, 140), (60 + sg * 12, 92), (60 + sg * 4, 70)], [20, 17, 14], 'jean', .46); k = L.poly([(60 - 13, 62), (60 + 14, 60), (60 + 18, 74), (60 - 12, 77)]); part(L, k, 'jean', .54); L.put(L.line([(47, 66), (75, 64)], 2), 'glow', .62)
    k = L.ell(60, 50, 15, 14); part(L, k, 'skin', q8(.66 - .008 * (L.xx - 60)))
    for i in range(4): x = 47 + i * 8; k = rr(L, x, 36 + abs(i - 1.5) * 1.4, 8, 21, 4); part(L, k, 'skin', q8(.80 - .02 * i - .012 * np.clip(L.yy - 44, 0, 20))); L.add(L.rect(x + 2, 47, 4, 1), -.14); L.put(L.rect(x + 2, 52, 4, 4), 'skin', .86)
    return outline(L)
def c3_driver(t, T, c):
    P = got('c3d', lambda: dict(tr=[_trees(i) for i in range(3)], cab=_cab(), wh=_front_wheel(), ha=[_front_hand(-1), _front_hand(1)]))
    s = [int(t * v) for v in (3, 26, 92)]; shade = .5 + .5 * np.sin(XX * .021 + t * 2.1); fl = 1 - .15 * bands(shade, 4)                       # shadows of trees slide over cab and man
    img = paint([(L, -(v % 480), 0, 1.) for L, v in zip(P['tr'], s)] + [(P['cab'], 0, round(np.sin(t * 7.1) * .6), .92 * fl)])
    on = lambda n: t > c.word(12, n); proud = t > c.word(12, 28); mir = c.word(12, 21) < t < c.word(12, 25); bl = t % 3.4 > 3.27; look = (4, 0) if mir else (-3, 0) if int(t * .55) % 2 else (-1, 0)
    b, h = tb.bust_parts('smile' if proud else 'calm', 'driver', 0, look, 'shut' if bl else None); j = int(np.sin(t * 7.1) > .55); n = 1 if proud and t < c.word(12, 28) + .5 else 0
    turn = .10 * np.sin(t * .8) + .04 * np.sin(t * 2.3); hy = round(9 * np.sin(turn))
    o = blank()
    for i, sg in enumerate((-1, 1)): a = np.radians(90 + sg * 46 * -1) + turn; stamp(o, P['ha'][i], 200 + 122 * np.cos(a) - 60, 306 - 88 * np.sin(a) - 50)
    li = 1.06 * fl; img = over(img, [(b, -40, j + 22, li), (h, -40, j + n + 22 - 0, li), (P['wh'], 0, 0, li), (o, 0, 0, li)]); return glow(img, .16 * np.clip(1 - np.hypot(XX - 90, YY - 60) / 260, 0, 1), (255, 180, 90))

def _dusk():   # what is behind the open door on a Friday evening: low sun between the trees, the road, warm grass
    P = got('c3t', lambda: [_trees(i) for i in range(2)]); L = merge(_wide(P[0]), _wide(P[1])); g = streaks(L.m.shape, 9, 4, 14); k = L.yy > 178; L.put(k, 'road', np.clip(.70 - .002 * (L.yy - 178) + .05 * g, 0, 1)); L.put(L.rect(-PAD, 174, 600, 5), 'grass', .8); return L
def _wide(L): o = Layer(); h, w = o.m.shape; [getattr(o, a).__setitem__(slice(None), getattr(L, a)[:h, :w]) for a in 'mse']; return o
def _wheel_edge():   # near us, dark: part of the steering wheel and his sleeve
    L = Layer(); x, y = L.xx - 40, L.yy - 300; r = np.hypot(x, y * 1.15); k = (r < 118) & (r > 107); part(L, k, 'void', .8); L.add(k & (r > 115), .16); tube(L, [(-30, 300), (30, 262), (72, 218)], [30, 24, 17], 'jean', .24); tube(L, [(70, 220), (88, 202)], [13, 12], 'skin', .34)
    for i in range(4): tube(L, [(82 + i * 6, 198 + i * 5), (92 + i * 6, 190 + i * 6), (96 + i * 5, 200 + i * 6)], [5, 5, 4], 'skin', .38)
    return L
def c3_steps(t, T, c):
    P = got('c3s', lambda: dict(bg=_dusk(), fr=doorway('then'), lf=leaves(.16), wh=_wheel_edge())); up = [ease((t - c.word(14, i) + .22) / .38) for i in range(3)]; hello = t > c.word(14, 3) - .1; pop = [np.sin(np.clip((t - c.word(14, i) - .1) / .3, 0, 1) * 3.14) for i in range(3)]
    dy = 206 - 50 * up[0] - 62 * up[1] - 62 * up[2] - 3 * sum(pop) - (round(.5 + .5 * np.sin(t * 2)) if hello else 0); m = c.mouth(14, t); bl = t % 2.7 > 2.58
    e = pe.elsie_bust('smile', m, (-3, -2) if up[2] > .5 else (0, 3), 'shut' if bl else None, (int(round(2 * np.sin(t * 5))) if .02 < up[0] < 1 or .02 < up[1] < .98 else 0, 0)); sun = 1 + .05 * np.sin(t * .7)
    img = paint([(P['bg'], 0, 0, sun)]); img = glow(img, .30 * np.clip(1 - np.hypot(XX - 292, YY - 96) / 120, 0, 1), (255, 220, 130)); img = over(img, [(e, 0, round(dy), .98), (P['lf'], 0, 0, .95), (P['fr'], 0, 0, .74 + lamp(240, 210, 260, .42)), (P['wh'], round(np.sin(t * .8)), 0, 1.)])
    r = np.random.default_rng(5)
    for _ in range(16): a, b, p, v = r.uniform(130, 350), r.uniform(20, 220), r.uniform(0, 6.3), r.uniform(3, 7); y, x = int(20 + (b - v * t) % 210), int(a + 6 * np.sin(t * .5 + p)); img[y, x] = RAMP[MATS['glow'], 6 if np.sin(t + p) > 0 else 4]
    return img

# ================================================================== chapter 4: full up
def _dash():   # dashboard, windscreen frame, two dials
    L = Layer(); sp = L.m.shape; st, g = blobs(sp, 81, 24, 3), streaks(sp, 82, 6, 24); top = 150 - 6 * np.cos((L.xx - 240) / 150); k = L.yy > top; part(L, k, 'wood', q8(.36 + .05 * g + .04 * st - .0009 * (L.yy - 150))); L.add(k & ~sh(k, 0, 1), .3); L.add(k & (L.yy < top + 4), .1)
    k = L.yy < 9; L.put(k, 'metal', .34); L.rim(k, 0, 1, .16, 0)
    for x, w in ((-PAD, 34), (236, 8), (470, 40)): k = L.rect(x, -PAD, w, 176) & (L.yy < top + 1); part(L, k, 'metal', .36); L.add(k & ~sh(k, -1, 0), .16)
    for x in (150, 330):
        k = L.ell(x, 182, 21, 19); part(L, k, 'metal', .64); L.rim(k, 0, -1, .2, -.2); k = L.ell(x, 182, 17, 15); L.put(k, 'glow', .30, .34)
        for a in range(-140, 141, 28): L.put(L.rect(round(x + 13 * np.sin(np.radians(a))), round(182 - 11.5 * np.cos(np.radians(a))), 1 + (a % 56 == 0), 1), 'glow', .75, .7)
        L.put(L.line([(x, 182), (x + (9 if x < 240 else -5), 174)], 1), 'red', .75, .6)
    for i in range(5): k = L.ell(212 + i * 14, 204, 3, 3); part(L, k, 'white' if i != 2 else 'red', .5)
    return L
def _road():   # what the headlights show
    L = Layer(); d = L.yy - 84; s = np.maximum(d, .1); X = (L.xx - 240) / s; g = streaks(L.m.shape, 91, 5, 22); st = blobs(L.m.shape, 92, 40, 3); L.put(d <= 0, 'fog3', np.clip(.40 + .05 * st + .002 * L.yy, 0, 1)); u = np.random.default_rng(4).uniform(0, 1, L.m.shape[1]).repeat(3)[:L.m.shape[1]]; L.put(L.yy > 60 + 14 * u + 5 * np.sin(L.xx / 27), 'fog3', .22); L.put(d > 0, 'near', np.clip(.5 + .05 * st, 0, 1)); k = (d > 0) & (np.abs(X) < 3.4); L.put(k, 'road', np.clip(.62 + .08 * g, 0, 1)); L.put((d > 0) & (np.abs(np.abs(X) - 3.1) < .10), 'white', .6); L.put((d > 0) & (np.abs(X) > 3.4) & (np.abs(X) < 6), 'grass', np.clip(.5 + .1 * g, 0, 1)); return L
def _watch():   # the pocket watch, open, leaning on the dashboard; minute marks by hand
    L = Layer(w=80, h=90); k = L.ell(40, 40, 27, 27); part(L, k, 'glow', q8(.42 - .010 * (L.xx - 40) - .010 * (L.yy - 40))); L.rim(k, -1, -1, .2, -.2); k = L.ell(40, 40, 22, 22); part(L, k, 'white', q8(.84 - .006 * (L.xx - 40 + L.yy - 40)), .55); L.put(L.rect(37, 7, 6, 6), 'glow', .5); k = L.ell(40, 5, 6, 5) & ~L.ell(40, 5, 3.5, 2.5); part(L, k, 'glow', .55)
    for a in range(12): x, y = 40 + 18 * np.sin(a * np.pi / 6), 40 - 18 * np.cos(a * np.pi / 6); L.put(L.rect(round(x) - (a % 3 == 0), round(y) - (a % 3 == 0), 1 + (a % 3 == 0), 1 + (a % 3 == 0)), 'void', .4)
    return outline(L)
def _pov(k, tap):   # wheel and both hands from behind, turned k * .007 rad together: backs of the hands, fingers over the rim and away, thumbs along its inside. tap = right forefinger lifted
    L = Layer(); a0 = k * .007; C, Sn = np.cos(a0), np.sin(a0); O = lambda pts: [(240 + a * C + b * Sn, 322 - a * Sn + b * C) for a, b in pts]
    x, y = L.xx - 240, L.yy - 322; r = np.hypot(x, y); k = (r < 153) & (r > 141); part(L, k, 'coat', q8(np.where(r > 147, .72, .50) + .04 * np.cos((np.arctan2(y, x) + a0) * 40))); L.add(k & ~sh(k, 0, 1), .16)
    for sg in (-1, 1): k = L.poly(O([(sg * 34, -22), (sg * 132, -52), (sg * 136, -42), (sg * 38, -4)])); part(L, k, 'metal', .5)
    k = L.ell(240, 322, 52, 50); part(L, k, 'coat', .56); L.rim(k, 0, -1, .2, 0); (hx, hy), = O([(0, -22)]); k = L.ell(hx, hy, 15, 12); part(L, k, 'glow', .42); L.text(round(hx) - 7, round(hy) - 7, '13', 'red', .4)
    for sg in (-1, 1):
        an = np.radians(90 - sg * 45) + a0; n, u_ = (np.cos(an), -np.sin(an)), (-sg * np.sin(an), -sg * np.cos(an)); F = lambda pts: [(240 + (147 + v) * n[0] + u * u_[0], 322 + (147 + v) * n[1] + u * u_[1]) for u, v in pts]   # u along the rim towards its top, v away from the hub
        w = F([(-34, 22)])[0]; tube(L, [(240 + sg * 262, 330), (240 + sg * 196, 264), w], [40, 27, 18], 'jean', .44, .22, (-.4, -.9)); L.add(L.line([(240 + sg * 190, 244), (240 + sg * 178, 256), (240 + sg * 174, 268)], 1), -.12)
        k = L.poly(F([(-44, 3), (-31, 4), (-30, 39), (-43, 41)])); part(L, k, 'jean', .56); [L.put(L.line(F([(e, 5), (e, 38)]), 1), 'glow', .66) for e in (-34, -38)]
        for e in (-47, -57): (bx, by), = F([(e, 31)]); k = L.ell(bx, by, 3.2, 3.2); part(L, k, 'glow', .56); L.put(L.rect(round(bx) - 1, round(by) - 2, 2, 1), 'glow', .92)
        part(L, L.poly(F([(-31, 6), (-27, 7), (-26, 34), (-30, 36)])), 'white', .66)
        for i in range(3, -1, -1):                                                                                      # each finger: first joint towards us, then over the rim and down behind it
            u = 15 - i * 9.6; up = 4 * (tap and sg > 0 and i == 0); k = tube(L, F([(u - 1, 8), (u + 1, 19 + up), (u + 2, 26 - abs(i - 1) + up)]), [5.6, 5.4, 4.6], 'skin', .62, .18); v = (L.xx - 240) * n[0] + (L.yy - 322) * n[1] - 147; L.add(k & (v > 22 + up), -.12); L.add(k & (v > 27 + up), -.12)
        k = L.poly(F([(-29, 9), (-28, 33), (-20, 27), (-10, 18), (4, 14), (17, 13), (21, 7), (18, -2), (6, -6), (-10, -7), (-18, -2)])); part(L, k, 'skin', q8(.66 - .007 * (L.yy - 214) - .004 * (L.xx - 240 - sg * 106)))
        for i in range(4): (a, b), = F([(15.5 - i * 9.6, 11)]); L.add(L.ell(a, b, 3.4, 2.8), .14); L.add(L.line(F([(12 - i * 8.6, 5), (3 - i * 6, -2)]), 1), -.08)
        tube(L, F([(-12, -1), (0, -6), (11, -7), (20, -5)]), [6.5, 5.6, 4.8, 4], 'skin', .62, .2); (a, b), = F([(21, -5)]); L.put(L.ell(a, b, 2.2, 2), 'skin', .84); L.add(L.line(F([(8, -11), (9, -5)]), 1), -.12)
    return outline(L)
def c4_wheel(t, T, c):
    P = got('c4w', lambda: dict(rd=_road(), da=_dash(), wa=_watch(), tr=[(lambda L: (trunk(L, 30, 0, 200, 8 * s + 2, 'fog1', 7 + i, .5, 1 if i % 2 else -1), L)[1])(Layer(w=60, h=210)) for i, s in enumerate((.5, 1, 1.8, 3, 5))]))
    beam = lamp(240, 128, 200, .85, sx=1.5, sy=.5) + .10; o = blank()
    for i in range(12):   # trunks come out of the dark and go by
        z = 1 - ((i / 12 + t * .16) % 1); s = .22 / (z + .035); x = 240 + (1 if i % 2 else -1) * (62 + 20 * (i % 3)) * s; j = int(np.clip(np.searchsorted((.5, 1, 1.8, 3.2), s), 0, 4))
        if z > .02: stamp(o, P['tr'][j], round(x) - 30, 84 + min(66, 16 * s) - 200)
    fl = flick(t); img = paint([(P['rd'], 0, 0, .35 + beam), (o, 0, 0, .16 + beam * .8)]); th = np.pi * (.50 + .36 * np.sin(t * 3.0)); side = np.cos(t * 3.0) > 0
    r = np.random.default_rng(17); n = 130; a, v = r.uniform(0, 6.28, n), r.uniform(.9, 1.6, n); f = (r.random(n) + t * v) % 1; R0 = 14 + 260 * f ** 2                            # rain driving at us out of the headlights
    for k in range(16): X, Y = (240 + (R0 + k * (.5 + 1.1 * f)) * np.cos(a)).astype(int), (84 + (R0 + k * (.5 + 1.1 * f)) * np.sin(a) * .8).astype(int); q = (X >= 0) & (X < W) & (Y >= 9) & (Y < 150); img[Y[q], X[q]] = (img[Y[q], X[q]] * .55 + np.array((160, 188, 200)) * .55).astype(np.uint8)
    wip = blank(); n = 170; dx, dy = r.uniform(24, 470, n), r.uniform(10, 146, n)                                                                                                    # drops on the glass; the blades clear them
    for px in (118, 350):
        L_ = got(('wip', int(round(np.degrees(th))), px), lambda: _wiper(px, np.radians(round(np.degrees(th))))); wip = L_ if px == 118 else merge(wip, L_)
    for x, y, u in zip(dx, dy, r.random(n)):
        px = 118 if x < 236 else 350; rr_, an = np.hypot(x - px, 152 - y), np.arctan2(152 - y, x - px); d = (th - an) if side else (an - th); wet = rr_ > 122 or (d < 0) or d > .5 + u * 1.2
        if wet: x, y = int(x), int(y + (t * 5 * u) % 4); g_ = (y * 7 + x) % 3; img[y:y + 2 + g_, x] = (img[y:y + 2 + g_, x] * .5 + np.array((74, 104, 122)) * .5).astype(np.uint8); img[min(149, y + 1 + g_), x] = (142, 170, 180)
    tap = int(0 < t - c.word(20, 17) < 1.7 and np.sin((t - c.word(20, 17)) * 11) > 0); k = round((.075 * np.sin(t * .9) + .028 * np.sin(t * 2.7)) / .007); hs = got(('pov', k, tap), _pov, k, tap)
    wl = blank(); stamp(wl, P['wa'], 200, 104); m, h_ = np.radians((t / 60 + 19) * 6), np.radians(9 * 30 + 9.5); cx, cy = 240, 144
    for an, ln, w_ in ((h_, 10, 2), (m, 16, 1)): k = got('blk', Layer).line([(cx, cy), (cx + ln * np.sin(an), cy - ln * np.cos(an))], w_); wl.m[k] = MATS['void']; wl.s[k] = .3; wl.e[k] = 0
    an = np.radians(int(t) * 6 + 40); k = got('blk', Layer).line([(cx, cy), (cx + 17 * np.sin(an), cy - 17 * np.cos(an))], 1); wl.m[k] = MATS['red']; wl.s[k] = .6; wl.e[k] = .5
    li = (.56 + lamp(240, 178, 210, .62, sx=1.5)) * fl; img = over(img, [(wip, 0, 0, .7), (P['da'], 0, 0, li), (wl, 0, 0, li), (hs, 0, 0, li * 1.08)]); return bloom(img, 240, 144, 46, (255, 210, 130), .20 * fl, 4)
def _wiper(px, th):
    L = Layer(); x, y = px + 122 * np.cos(th), 152 - 122 * np.sin(th); L.put(L.line([(px, 152), (x, y)], 2), 'metal', .5); L.put(L.line([(px + 52 * np.cos(th - .02), 152 - 52 * np.sin(th - .02)), (px + 126 * np.cos(th + .02), 152 - 126 * np.sin(th + .02))], 3), 'metal', .74); return L

def c4_crowd(t, T, c): return aisle(t, 'wide', 'then', 1., turn=.15 + .5 * ease((t - c.word(21, 12)) / max(.5, c.off(21) - c.word(21, 12))), dx=round(4 - 8 * t / T), seat=.72)

def night_stop(t, sprite=None, dx=0, dy=0, on=1.): return stop.scene(t, on, weather='rain', era='then', parts=[(sprite, dx, dy)] if sprite is not None else [])
def c4_door(t, T, c):
    P = got('c4d', lambda: dict(fr=doorway('then'))); o = ease((t - .35) / 1.1); k = 1 - .84 * o + .03 * np.sin(np.clip((t - 1.4) / .3, 0, 1) * 3.14); up = ease((t - 1.1) / .8); m = c.mouth(23, t); done = t > c.off(23); mine = t > c.word(23, 4) - .1
    bl = t % 2.9 > 2.78; e = pe.elsie_bust('hope' if mine else 'smile', m, (-2, -1 - round(3 * up)), 'shut' if bl else None, (0, round(3 - 5 * up) - int(np.sin(t * 2.1) > .6))); fl = flick(t)
    img = night_stop(t); img = over(img, [(e, 0, round(34 - 4 * up), (.60 + .36 * o) * fl)]); img = stop.rain(img, t + 7, False, .8); img = shine(img, k); img = over(img, [(got(('lf', round(k, 2)), leaves, round(k, 2)), 0, 0, (.80 + .1 * o) * fl), (P['fr'], 0, 0, (.62 + lamp(240, 20, 330, .40)) * fl)])
    return rain_in(glow(img, .10 * o * np.clip(1 - np.abs(XX - 240) / 110, 0, 1) * (YY < DY1), (255, 190, 110)), t, o)

# ---- the driver's mirror
def _mirror_frame(big):   # chrome frame on its bracket, the dark front of the cab round it. big = nearer
    x, y, w, h = MIR[big]; L = Layer(); sp = L.m.shape; st, g = blobs(sp, 61, 26, 3), streaks(sp, 62, 6, 22); L.put(L.m == 0, 'wood', np.clip(.24 + .04 * st + .04 * g, 0, 1)); k = L.yy > y + h + 14; L.put(k, 'fog3', np.clip(.30 + .06 * st, 0, 1)); L.put(L.rect(-PAD, y + h + 12, 600, 4), 'metal', .5); L.put(L.rect(236, y + h + 12, 7, 99), 'metal', .4)
    k = L.rect(226, -PAD, 28, y + PAD); part(L, k, 'metal', .42); L.add(L.rect(228, -PAD, 3, y + PAD), .2)
    k = rr(L, x - 9, y - 9, w + 18, h + 18, 22); part(L, k, 'metal', q8(.62 - .0010 * (L.yy - y))); L.rim(k, 0, -1, .22, -.25); L.rim(k, -1, 0, .15, -.2); k = rr(L, x - 5, y - 5, w + 10, h + 10, 18); L.add(k & ~sh(k, 0, 1), -.25); L.put(rr(L, x - 2, y - 2, w + 4, h + 4, 16), 'void', .5); hole = rr(L, x, y, w, h, 14)
    for f in 'mse': getattr(L, f)[hole] = 0
    return L
MIR = {0: (40, 26, 400, 178), 1: (14, 14, 452, 226)}
def mirror(what='crowd', t=0., big=0, li=1., **kw):
    """The driver's mirror, finished picture. what: 'crowd' (all looking away), 'seat' (nearer, the free seat in light), 'boy' (the lit stop getting smaller; far=0..1), or any picture to show in the glass."""
    x, y, w, h = MIR[big]; pic = what if not isinstance(what, str) else aisle(t, 'wide', **kw) if what == 'crowd' else aisle(t, 'near', spot=.8, **kw) if what == 'seat' else boy_far(t, **kw); fr = got(('mf', big), _mirror_frame, big); fl = flick(t)
    img = np.zeros((H, W, 3), np.uint8); s = 22 - y if big == 0 else 2; img[max(0, -s):H - max(0, s)] = pic[max(0, s):H - max(0, -s)] if s else pic; k = np.abs((XX - x) + (YY - y) * .55 - 96) < 13; k |= np.abs((XX - x) + (YY - y) * .55 - 122) < 4
    img = (img * .94 + np.array((10, 16, 22)) * .06 + np.array((16, 20, 22)) * (k & (YY < y + h))[..., None]).clip(0, 255).astype(np.uint8); img = over(img, [(fr, 0, 0, (.62 + lamp(240, 120, 300, .5)) * fl * li)])
    r = np.random.default_rng(8)
    for _ in range(26): X, v, p = int(r.integers(4, W - 4)), r.uniform(10, 40), r.uniform(0, 50); Y = int(y + h + 17 + (p + v * t) % 40); Y < H and X not in range(234, 246) and img.__setitem__((Y, X), (104, 140, 158))
    return img
def c4_mirror(t, T, c):
    B, A = got('cb', cap_back); u = t / T; turn = .62 + .38 * ease((t - c.on(24)) / max(1, c.word(24, 11) - c.on(24))); img = mirror('crowd', t, turn=turn, sway=.35, go=.0, seat=.72, dx=round(2 - 4 * u)); n = round(4 * ease((t - .3) / .6) - 5 * ease((t - c.off(24)) / .7)); fl = flick(t)
    return over(img, [(A, -112, 196 - n, (.50 + lamp(240, 190, 260, .5)) * fl)])
def c4_seat(t, T, c):
    w = c.on(27); k = ease((t - w + .35) / .8); a = mirror('crowd', t, 1, sway=.25, go=0., seat=.72 + .28 * ease(t / 1.3), spot=.55 * ease(t / 1.5)) if k < 1 else None; b = mirror(aisle(t, 'near', sway=.25, go=0., spot=.55 + .35 * ease((t - w) / 1.5)), t, 1) if k > 0 else None
    return a if b is None else b if a is None else dissolve(a, b, k)
def c4_tell(t, T, c):
    P = got('c4t', lambda: dict(fr=doorway('then'), lf=leaves(.16), st=_step(), e=_quiet(pe.elsie('stand')), w=_waves(pe.elsie('wave')), case=pe.suitcase())); B, A = got('cb', cap_back); fl = flick(t); go = ease((t - c.word(28, 10)) / .5); br = int(np.sin(t * 2) > .3)
    wave = t > c.word(28, 17); down = ease((t - c.off(28) + .3) / 1.0); e = merge((P['case'], 27, 0), P['w'][int(np.sin(t * 6) > 0)] if wave else P['e'])
    k = round((.16 + .60 * ease((t - T + 1.2) / 1.6)) * 40) / 40; lf = P['lf'] if k < .17 else got(('lf', k), leaves, k)
    img = night_stop(t); img = over(img, [(P['st'], 0, 0, .72 * fl), (e, 6, -25, .97 * fl)]); img = stop.rain(img, t + 7, False, .6); img = over(img, [(lf, 0, 0, .9 * fl), (P['fr'], 0, 0, (.56 + lamp(300, 60, 300, .42)) * fl)])
    tone = (.34 + .0022 * XX) * fl; return rain_in(over(img, [(B, -148, 24 - br, tone), (A, -148 + round(3 * go - 5 * down), 24 - br + round(5 * down), tone)]), t, .5)
def _quiet(L):   # the same small girl without the smile
    for x in (237, 242): L.put(L.rect(x, 184, 1, 1), 'skin', .8)
    return L
def _waves(L):   # two poses: the raised hand goes over by a pixel or two
    o = L.copy(); k = (L.yy < 172) & (L.xx > 252) & (L.m > 0)
    for f in 'mse': a = getattr(L, f) * k; getattr(o, f)[k] = 0; b = sh(a, 2, 0); q = sh(k, 2, 0); getattr(o, f)[q] = b[q]
    return L, o
def _step():   # the lowest step outside the threshold, wet
    L = Layer(); g = streaks(L.m.shape, 33, 5, 18); k = L.poly([(DX0 + 30, 215), (DX1 - 30, 215), (DX1 - 12, 240), (DX0 + 12, 240)]); part(L, k, 'wood', np.clip(.50 + .07 * g, 0, 1)); L.add(k & (L.yy.astype(int) % 6 == 0), -.14); z = k & (L.yy < 218); L.put(z, 'metal', .74); L.put(sh(z, 0, 3) & k, 'void', .5); return L
def _cord():   # near us: the bell cord over the windows, its loop with a red wooden handle, the brass bell
    L = Layer(); k = L.line([(-30, 20), (150, 26), (372, 23), (510, 14)], 3); part(L, k, 'wood', .66); L.add(k & ((L.xx + L.yy).astype(int) % 5 < 2), -.18); L.add(k & ~sh(k, 0, 1), .14)
    for x in (92, 300): z = L.ell(x, 23, 6, 6) & ~L.ell(x, 24, 3, 3) | L.rect(x - 1, -PAD, 3, 42); part(L, z, 'metal', .66); L.rim(z, -1, 0, .14, -.14)
    k = L.line([(386, 24), (387, 62)], 3); part(L, k, 'wood', .66); L.add(k & (L.yy.astype(int) % 5 < 2), -.18); k = rr(L, 379, 60, 17, 30, 7); part(L, k, 'red', q8(.66 - .022 * (L.xx - 380))); L.rim(k, -1, -1, .2, -.15); L.add(L.rect(380, 70, 15, 1) | L.rect(380, 80, 15, 1), -.18); k = L.ell(387, 93, 4, 4); part(L, k, 'glow', .6)
    k = L.rect(430, -PAD, 10, 40); part(L, k, 'metal', .5); k = (L.ell(435, 36, 17, 20) & (L.yy < 40)) | (L.rect(413, 39, 45, 5) & ~L.rect(413, 39, 1, 1)); part(L, L.ell(435, 45, 5, 6), 'metal', .4); part(L, k, 'glow', q8(.46 - .012 * (L.xx - 435))); L.add(k & ~sh(k, 1, 1), .2); L.add(k & (L.yy == 39), -.2); L.put(L.poly([(424, 24), (427, 21), (425, 34), (422, 36)]), 'glow', .86); return L
def c4_nobody(t, T, c):
    a = ease((t - c.word(30, 11)) / 3.0); s = ease((t - c.word(30, 14)) / max(1.5, c.off(30) - c.word(30, 14))); cd = got('cord', _cord)
    img = aisle(t, 'wide', sway=.5 * (1 - a), go=1 - a, turn=1., spot=.15 + .75 * s, dx=round(5 - 10 * t / T)); return over(img, [(cd, round(8 - 14 * t / T), 0, (.80 + lamp(300, 20, 260, .35)) * flick(t) * (1 - .35 * s))])

# ================================================================== the dead bus
def _grip(p):   # his long pale fingers round the edge of the door, sleeve from outside. p 0 laid on, 1 pulling
    L = Layer(w=150, h=130); tube(L, [(150, 118), (112, 92), (88, 76)], [22, 18, 14], 'coat', .60, .2); k = L.poly([(84, 60), (98, 68), (88, 90), (76, 82)]); part(L, k, 'white', .45); k = L.ell(72, 66, 15, 15); part(L, k, 'pale', q8(.60 - .010 * (L.xx - 72)))
    for i in range(4): y = 47 + i * 11; tube(L, [(72, y + 4), (54 - p * 2, y - 3 + i), (40, y + 1 + i), (30 - abs(i - 1.5) * 2, y + 6 + i)], [5, 4.6, 4, 2.8], 'pale', .72, .18); k = L.ell(31 - abs(i - 1.5) * 2, y + 7 + i, 2.6, 2); L.put(k, 'white', .55); L.add(L.rect(53, y - 4 + i, 3, 4), -.12)
    return outline(L)
def c7_door(t, T, c):
    P = got('c7d', lambda: dict(fr=doorway('dead'), g=[_grip(0), _grip(1)], ht=None)); w = lambda n: c.word(53, n)
    k = np.interp(t, np.maximum.accumulate([w(1), w(2) + .9, w(14), w(15) + .5, w(15) + 1.2, w(18), w(25) + .4, T - .4]), [1, .54, .54, .47, .56, .56, 1, 1]); k += .015 * np.sin(np.clip((t - w(2) - .9) / .35, 0, 1) * 6.28); hand = ease((t - w(8)) / .6) * (1 - ease((t - w(20)) / .8)); pull = w(14) - .1 < t < w(15) + 1.; near = ease((t - w(3)) / 1.2) * (1 - ease((t - w(22)) / 1.6)); fl = 1 + .03 * np.sin(t * 5)
    img = stop.scene(t, 1., weather='fog', era='now'); b, h = tb.bust_parts('sad' if t < w(19) else 'down', 'long', 0, (0, 0), 'shut' if t % 4.1 > 3.95 else None); br = int(np.sin(t * 1.6) > .3)
    img = over(img, [(b, 0, round(40 - 8 * near) - br, .62 + .12 * near), (h, 0, round(40 - 8 * near) - br + (t > w(19)) * 2, .66 + .16 * near)]); img = stop.fog(img, t + 5, .8, 60); img = shine(img, k, a=.16); lf = got(('lf7', round(k, 2)), leaves, round(k, 2), 'dead'); edge = DX1 - (DX1 - DX0) / 2 * k
    img = over(img, [(lf, 0, 0, .66 * fl), (P['fr'], 0, 0, (.42 + lamp(240, 40, 300, .30)) * fl)])
    if hand > 0: o = blank(); stamp(o, P['g'][int(pull)], round(edge - 36 + 60 * (1 - hand)), round(84 + 24 * (1 - hand))); q = o.m[PAD:PAD + H, PAD:PAD + W] > 0; img2 = over(img, [(o, 0, 0, .95)]); img = np.where((q & (XX > DX0) & (XX < edge + 60))[..., None], img2, img)
    return img

G35 = dict(N='110101101101101', E='111100110100111', V='101101101101010', R='110101110101101', W='101101111111101', A='010101111101101', I='111010010010111', T='111010010010010', L='100100100100111', O='111101101101111')   # 3 x 5 letters
def tiny(q, who):   # the stop in the mirror, painted at its own size: roof, post, board, bench, lamp, one waiting child. Feet at y 220, middle x 130
    L = Layer(w=260, h=240); P = lambda pts: L.poly([(130 + a * q, 220 + b * q) for a, b in pts]); B = lambda x, y, w, h: L.rect(round(130 + x * q), round(220 + y * q), max(1, round(w * q)), max(1, round(h * q)))
    L.put(P([(-60, 0), (60, 0), (90, 10), (-90, 10)]), 'road', .8); k = P([(-54, -110), (-8, -110), (-8, 0), (-54, 0)]); L.put(k, 'wood', .46); [L.add(B(x, -110, 1, 110), -.12) for x in (-44, -33, -21)]
    for x in (-56, 50): L.put(B(x, -112, 6, 112), 'wood', .56)
    k = P([(-70, -110), (-54, -146), (54, -146), (70, -110)]); part(L, k, 'roof', .55); L.add(k & (L.yy.astype(int) % 3 == 0), -.1); L.put(B(-70, -110, 140, 4), 'wood', .62); L.put(B(-46, -27, 92, 5), 'wood', .78); L.put(B(-46, -42, 92, 4), 'wood', .66); L.put(B(-46, -49, 92, 4), 'wood', .62); L.put(B(-40, -23, 4, 23), 'wood', .4); L.put(B(36, -23, 4, 23), 'wood', .4)
    L.put(B(-4, -104, 8, 6), 'glow', .95, .95); L.put(B(-72, -88, 2, 88), 'metal', .4); k = L.ell(130 - 71 * q, 220 - 92 * q, 9 * q, 9 * q); part(L, k, 'red', .5); L.put(k & B(-80, -94, 18, 5), 'white', .5)
    k = B(-51, -103, 38, 27); L.put(k, 'paper', .72); L.add(k & ~sh(k, -1, -1), -.2); mx, my = round(130 - 32 * q), round(220 - 89.5 * q)          # NEVER WAIT ALONE: letters while there is room, then words as blocks, then lines
    for n, wd in enumerate(('NEVER', 'WAIT', 'ALONE')):
        if q > 1.1: L.text(mx - (len(wd) * 7 - 2) // 2, my + (n - 1) * 10 - 6, wd, 'red', .42)
        elif q > .8: gap = 7; [L.put(L.rect(mx - (len(wd) * 4 - 1) // 2 + 4 * a + g % 3, my + (n - 1) * gap - 2 + g // 3, 1, 1), 'red', .42) for a, ch in enumerate(wd) for g in range(15) if G35[ch][g] == '1']
        elif q > .55: [L.put(L.rect(mx - (len(wd) * 3 - 1) // 2 + 3 * a, my + (n - 1) * 4 - 1, 2, 2), 'red', .42) for a in range(len(wd))]
        else: L.put(L.rect(mx - len(wd) // 2 - 1, my + (n - 1) * 2, len(wd) + 2, 1), 'red', .5)
    if who == 'boy': _boy_small(L, 130 - 22 * q, 220, q / 1.62); return L
    z = .64 * q; X0 = 130; P = lambda pts: L.poly([(X0 + a * z, 220 + b * z) for a, b in pts]); B = lambda x, y, w, h: L.rect(round(X0 + x * z), round(220 + y * z), max(1, round(w * z)), max(1, round(h * z)))
    for x in (-8, 2): L.put(B(x, -12, 6, 12), 'grass', .7)
    k = P([(-10, -46), (10, -46), (17, -12), (-17, -12)]); part(L, k, 'glow', .50); k = L.ell(X0, 220 - 61 * z, 13 * z, 14 * z); part(L, k, 'glow', .60); L.put(L.ell(X0, 220 - 58 * z, 7.5 * z, 8 * z), 'skin', .8); L.put(B(-6, -66, 12, 4), 'wood', .3); L.put(L.line([(X0 + 9 * z, 220 - 40 * z), (X0 + 27 * z, 220 - 58 * z), (X0 + 29 * z, 220 - 68 * z)], max(1, round(5 * z))), 'glow', .62)
    if z > .3: [L.put(L.rect(round(X0 + e * 3.4 * z), round(220 - 57 * z), 1, max(1, round(3 * z))), 'void', .3) for e in (-1, 1)]
    return L
def _boy_small(L, X, Y, z):   # people.guitar_boy again, painted small: x from his middle, y from his soles, in that sprite's pixels, times z
    P = lambda pts: L.poly([(X + a * z, Y + b * z) for a, b in pts]); E = lambda a, b, r, w=None: L.ell(X + a * z, Y + b * z, max(.6, r * z), max(.6, (w or r) * z)); one = lambda a, b, w, h, m, v: L.put(L.rect(round(X + a * z), round(Y + b * z), max(1, round(w * z)), max(1, round(h * z))), m, v)
    for sd in (-1, 1): part(L, P([(sd * 2, -42), (sd * 16, -42), (sd * 17, -26), (sd * 14, -4), (sd * 4, -4), (sd * 3, -26)]), 'jean', .46 + .06 * sd); L.put(E(sd * 10, -2, 7, 3), 'white', .5)
    part(L, P([(-11, -78), (11, -78), (18, -68), (19, -44), (15, -36), (-15, -36), (-19, -44), (-18, -68)]), 'jean', q8(.62 + .010 * (L.xx - X) / z)); L.put(P([(-4, -76), (4, -76), (3, -44), (-3, -44)]), 'white', .66)
    for r_, b, a, m, v in ((12, 9, 0, 'wood', .56), (9, 8, 13, 'wood', .60)): part(L, E(-6 + a, -44 - a * .35, r_, b + 1), m, v)
    k = E(-6, -44, 10, 8) | E(7, -48.5, 7.5, 7); L.put(k, 'wood', .84); L.add(k & (L.yy > Y - 44 * z), -.12); L.put(E(4, -47, 3.4), 'void', .3); k = L.line([(X + 12 * z, Y - 51 * z), (X + 34 * z, Y - 62 * z)], max(1, round(4 * z))); part(L, k, 'wood', .40); L.put(E(36, -63, 4, 3), 'wood', .5)
    L.put(E(-4, -52, 4.2), 'skin', .74); L.put(E(24, -57, 4.2), 'skin', .80)
    k = E(1, -86, 11.5, 12.5); part(L, k, 'skin', q8(.76 + .012 * (L.xx - X) / z)); [part(L, E(a, b, r), 'wood', .30) for a, b, r in ((-12, -86, 5), (13, -88, 4.6), (-12, -95, 6), (13, -97, 6))]; k = np.zeros(L.m.shape, bool)
    for a, b, r in ((-10, -102, 7), (10, -103, 7), (0, -106, 7.6), (-5, -97, 5), (4, -97, 4.6), (10, -96, 4), (-12, -92, 5)): k |= E(a, b, r)
    part(L, k, 'wood', .30); r = np.random.default_rng(6); [L.put(k & L.rect(round(X + r.uniform(-14, 15) * z), round(Y + r.uniform(-110, -94) * z), max(1, round(3 * z)), 1), 'wood', .56) for _ in range(9)]
    for a in (-4, 6): one(a - 1, -88, 2.6, 4, 'void', .25)
    if z > .45: one(-1, -79, 4, 1, 'red', .4); one(-6, -91.5, 5, 1, 'wood', .3); one(4, -91.5, 5, 1, 'wood', .3)
FAR = (0,) + tuple(1.6 * .86 ** i for i in range(12))
def boy_far(t, far=0., who='boy'):   # the lit stop through the back window: first the real one, then painted smaller and smaller, each size a seventh less, softly cross-faded
    bg = got('bf', _far_night); f = far * (len(FAR) + 1); f = f / 3 if f < 3 else f - 2; i = min(int(f), len(FAR) - 1); u = np.clip((f - i) / .9, 0, 1) if i == 0 else ease((f - i - .25) / .75)   # the first change takes three times as long
    def pic(i):
        if i == 0: L = got('bf0', _boy_guitar); s = stop.scene(t, 1., weather='rain', light='summer', parts=[(L, 0, 0)]); return np.concatenate([s[34:], s[:34] * 0])   # the real stop, as near as it is
        q = FAR[i]; o = blank(); y = 104 + 74 * q; stamp(o, got(('tiny', i, who), tiny, q, who), 240 - 130, round(y) - 220); im = paint([(bg, 0, 0, .55 + lamp(240, y - 40 * q, 210 * q + 20, .62)), (o, 0, 0, .52 + lamp(240, y - 70 * q, 130 * q + 6, .85))]); return bloom(im, 240, y - 101 * q, 60 * q + 5, (255, 205, 120), .5, 5)
    img = pic(i); img = dissolve(img, pic(i + 1), u) if u > 0 and i + 1 < len(FAR) else img; return stop.rain(img, t, False, .5) if i else img
def _boy_guitar(): L = pe.guitar_boy('look'); pe.guitar_s(L, 205, 205, True); return L
def _far_night():   # road and woods running back into the dark
    L = Layer(); T_ = Layer(w=60, h=240); st = blobs(L.m.shape, 71, 40, 3); L.put(L.m == 0, 'fog2', np.clip(.36 + .08 * st, 0, 1)); r = np.random.default_rng(3)
    for m, n, v in (('fog2', 26, .26), ('fog3', 22, .30)):
        for _ in range(n): x = r.uniform(0, W); s = .25 + abs(x - 240) / 240; T_.m[:] = 0; trunk(T_, 30, 0, 124 + 60 * s, 3 + 9 * s, m, int(r.integers(999)), v, 1 if x < 240 else -1, roots=False); stamp(L, T_, x - 30, -PAD)
    k = L.yy > 103 + 6 * np.sin(L.xx / 23); L.put(k & (np.abs(L.xx - 240) > (L.yy - 100) * 1.1), 'grass', np.clip(.36 + .08 * st, 0, 1)); k = (L.yy > 103) & (np.abs(L.xx - 240) <= (L.yy - 100) * 1.1); L.put(k, 'road', np.clip(.56 + .06 * streaks(L.m.shape, 5, 4, 18), 0, 1)); return L
def c8_mirror(t, T, c):
    P = got('c8m', lambda: dict(h=_hat_back())); same = t > c.word(59, 7) - .15; go = np.clip((t - .25 * T) / (.72 * T), 0, 1); img = mirror('boy', t, far=go, who='girl' if same else 'boy', li=1.05)
    pr = c.word(59, 7) - .15
    if 0 < t - pr < .5: img = dissolve(mirror('boy', t, far=go, li=1.05), img, (t - pr) / .5)
    n = round(3 * ease((t - .4) / .8)); return over(img, [(P['h'], 0, 6 - n - int(np.sin(t * 1.4) > .4), .62 + lamp(420, 230, 260, .5))])
def _hat_back(): L = Layer(); ps.hat(L, 118, 262, .82); k = L.m == MATS['paper']; L.put(grow(grow(k)) & (L.m != MATS['red']), 'coat', q8(.56 - .004 * (L.xx - 118))); return L

def c11_seat(t, T, c):
    o = ease((t - .5) / 1.5); k = round(1 - .87 * o + .02 * np.sin(np.clip((t - 1.9) / .35, 0, 1) * 3.14), 2); sp = .20 + .60 * ease((t - 1.4) / 2.6); bow = 6 * ease((t - c.word(87, 8)) / 1.6)
    img = aisle(t, 'near', 'dead', sway=.25, bow=bow, spot=sp, hat=True, go=0., light=1.05); fl = flick(t); s = (1 - o) * .5
    img = (img * (1 - s) + np.array((60, 42, 26)) * s).astype(np.uint8) if s > .01 else img; r = np.random.default_rng(5)
    for _ in range(18): a, b, p, v = r.uniform(196, 284), r.uniform(0, 200), r.uniform(0, 6.3), r.uniform(2, 6); y, x = int(40 + (b + v * t) % 200), int(a + 5 * np.sin(t * .5 + p)); img[y, x] = np.maximum(img[y, x], RAMP[MATS['glow'], 5 if np.sin(t * 1.3 + p) > 0 else 3])
    img = shine(img, k, 20, 460, -14, 190, .12); return over(img, [(got(('l11', k), leaves, k, 'dead', 20, 460, -14, 290, 190), 0, 0, .74 * fl), (got('jamb', _jamb), 0, 0, .7 * fl)])
def _jamb(): L = Layer(); k = (L.xx < 20) | (L.xx > 459); L.put(k, 'red', q8(.50 + .03 * streaks(L.m.shape, 4, 8, 30, axis=0))); L.put(L.rect(17, -PAD, 3, 400) | L.rect(460, -PAD, 3, 400), 'void', .5); tbus.rust(L, k, 79, .2); return L

if __name__ == '__main__':   # python3 bus_in.py [shots]: strips, seconds per frame, self-check
    import time, film; out = '/tmp/claude-0/s/391580751063/scratchpad/long/bus_in/'; os.makedirs(out, exist_ok=True); me = sys.modules['bus_in'] = sys.modules['__main__']
    for n, m, a, b in film.cut:
        if m != 'bus_in' or len(sys.argv) > 1 and n not in sys.argv[1].split(','): continue
        T = (b - a) / FPS; c = film.Ctx(a / FPS); f = globals()[n]; w0 = time.time(); f(0., T, c); w0 = time.time() - w0; s, d = [], []
        for i in range(8): t = min(T * i / 7, T - 1 / FPS); f(t, T, c); q = time.time(); s.append(f(t, T, c)); d.append(time.time() - q); assert s[-1].shape == (H, W, 3) and s[-1].dtype == np.uint8
        f(T, T * 1.3, c); Image.fromarray(np.vstack([np.hstack(s[i:i + 2]) for i in range(0, 8, 2)])).save(f'{out}{n}.png'); print(n, 'T %.1f build %.1f frame %.3f max %.3f' % (T, w0, np.median(d), max(d)), flush=True)
