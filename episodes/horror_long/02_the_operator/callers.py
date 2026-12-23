# Everybody on the other end of the line: Elsie in the new phone box, old Mister Hale, the man who was lost. One function per shot.
# Elsie herself is people.py of The Passenger, unchanged; here she only gets hands, sleeves, a receiver and her boots seen close, painted with the same tools.
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from functools import lru_cache
from engine.wpx import *
sys.path.append(os.path.join(D, '..', '01_the_passenger'))
import people as P, stop as St, pbox as Bx
from people import S, crv, grow, shape, part, tone, step, lock, strand, ink, edge_light, lay, onto, blink, br, C
from stop import rain, bloom
wren = tall('wren'); tube = wren.tube
at = lambda t, a, b=.5: float(ease((t - a) / b))   # 0 before a, 1 after a + b
A2 = lambda *q: np.array(q, float)
@lru_cache(24)
def P_place(L, dx, dy=0): return St.place(L, dx, dy)
def over(img, parts): return St.over(img, [(P_place(L, dx, dy), 0, 0, li) if max(abs(dx), abs(dy)) > PAD else (L, dx, dy, li) for L, dx, dy, li in parts])   # figures in front of a finished picture, moved by any distance

# ------------------------------------------------------------------ the heavy black receiver and the hands round it, drawn at any angle and size
def frame_(E, M, out): E, M = A2(*E), A2(*M); n_ = np.hypot(*(M - E)); u = (M - E) / n_; return E, M, u, out * A2(-u[1], u[0]), n_
def handset(L, E, M, out=1, s=1.):   # E, M = middle of ear and mouth piece; out = side on which the handle bows; s = thickness
    E, M, u, n, d = frame_(E, M, out); Q = lambda p, a, b: tuple(p + n * a * s + u * b * s)
    k = tube(L, [(*Q(E, 8, 0), 8 * s), (*Q(E, 21, 9), 8 * s), (*((E + M) / 2 + n * 27 * s), 7.2 * s), (*Q(M, 21, -9), 8 * s), (*Q(M, 8, 0), 8 * s)], 'metal', 1, 1.5)
    f = 1 if n[0] * .62 - n[1] * .78 > 0 else -1; a = strand(L, [tuple(E + (M - E) * v + n * (w + f * 3.5) * s) for v, w in ((.16, 22), (.32, 26), (.5, 27.5))]); L.put(a & k, 'metal', S(5)); L.put(sh(a, 1, 1) & a & k, 'white', S(5))
    for p in (E, M):   # the two cups open towards the face
        k = part(L, shape(L, [Q(p, 17, 0), Q(p, 14, 9), Q(p, 4, 12.5), Q(p, -2, 17), Q(p, -11, 17.5), Q(p, -14, 0), Q(p, -11, -17.5), Q(p, -2, -17), Q(p, 4, -12.5), Q(p, 14, -9)]), 'metal', 1)
        j = ((L.xx - p[0]) * .62 - (L.yy - p[1]) * .78) / s; tone(L, k & (j > 5), 2); tone(L, k & (j > 10), 3); e = L.line([Q(p, -2, -16), Q(p, -2, 16)], 1) & k; L.put(e, 'metal', S(4)); L.put(L.line([Q(p, 1, -14), Q(p, 1, 14)], 1) & k, 'metal', S(0)); L.put(e & (j > 6), 'metal', S(6))
    return L
def grip(L, E, M, f, out=1, s=1., r=5.6, side=1, n0=6, thumb=False, over_=.0):
    """Four fingers closed round the handle at f (0 ear .. 1 mouth). side 1: the hand comes from the outer side of the handle, -1: from the side of the face. Returns the middle of the back of the hand."""
    E, M, u, n, d = frame_(E, M, out); p = E + (M - E) * f + n * (24 - 9 * abs(f - .5)) * s; o = n * side
    for i in range(4):
        q = p + u * (i - 1.5) * r * 1.86; b = [0, 1.2, .6, -1.4][i] * s
        k = tube(L, [(*(q + o * (11 * s + b)), r * 1.04), (*(q + o * 2 * s + u * .4), r * 1.02), (*(q - o * (8 * s + b * .5) + u * 1.2), r * .9)], 'skin', n0 - 1, 1.5)
        if s > .6: step(L, k & strand(L, [tuple(q + o * 2 * s - u * r * .7), tuple(q + o * 3 * s), tuple(q + o * 2 * s + u * r * .7)]), -1); j = L.ell(*(q - o * (10 * s + b * .5) + u * 1.2 - A2(0, .6)), r * .5, r * .42) & k; L.put(j, 'skin', S(7))
    return p + o * 16 * s
def palm(L, E, M, f, wrist, out=1, s=1., r=5.6, side=1, n0=5):   # back of that hand and wrist: goes behind the receiver
    E, M, u, n, d = frame_(E, M, out); p = E + (M - E) * f + n * (24 - 9 * abs(f - .5)) * s; o = n * side; w = A2(*wrist); q = p + o * 14 * s
    return tube(L, [(*q, r * 3.1), (*(q + (w - q) * .45), r * 2.8), (*w, r * 2.2)], 'skin', n0, 1.3)
def sleeve(L, pts, mat='glow', n=3, seed=0, cuff=True):   # wet raincoat arm from off screen to the wrist: a tube with a turned cuff and two creases
    (x1, y1, r1), (x0, y0, r0) = pts[-1], pts[-2]; v = A2(x1 - x0, y1 - y0); v /= np.hypot(*v); w = A2(-v[1], v[0]); o = Layer(); k = tube(o, pts, mat, n, 1.4)
    far = ((L.xx - x1) * v[0] + (L.yy - y1) * v[1] > 2) & (np.hypot(L.xx - x1, L.yy - y1) < r1 * 2.2); k &= ~far; q = (o.m > 0) & ~far; L.m[q] = o.m[q]; L.s[q] = o.s[q]; L.e[q] = 0   # the round end of the tube stays inside the cuff
    for a in (.28, .62): q = A2(x0, y0) + (A2(x1, y1) - A2(x0, y0)) * a; k2 = lock(L, [tuple(q - w * r0 * .9 + v * 4), tuple(q), tuple(q + w * r0 * .4 - v * 3)], max(2, r0 * .3), 0, .4) & k; step(L, k2, -1); step(L, sh(k2, 1, 2) & k & ~k2, 1)
    if cuff:
        c = part(L, L.poly([tuple(A2(x1, y1) + v * a + w * b * r1) for a, b in ((-5, -1.12), (5, -1.08), (5, 1.08), (-5, 1.12))]), mat, n + 1); j = (L.xx - x1) * .62 - (L.yy - y1) * .78; tone(L, c & (j > r1 * .4), min(7, n + 2)); tone(L, c & (j < -r1 * .5), n - 1); step(L, c & L.line([tuple(A2(x1, y1) + v * 2 - w * r1 * 1.1), tuple(A2(x1, y1) + v * 2 + w * r1 * 1.1)], 1), -1)
    return k

# ------------------------------------------------------------------ inside the new box, close: red bars, black panes, rain, the lamp of the bus stop far away
PX, PY = (74, 206, 338), (-18, 60, 138, 216)   # left edges of the bars
@cached
def night_out():   # what stands outside: rain clouds, the edge of the woods, the road, one far lamp
    L = Layer(); L.put(L.m == 0, 'sky', np.clip(.30 + .0009 * L.yy + .07 * blobs(L.m.shape, 5, 46, 3), 0, 1)); r = np.random.default_rng(8)
    for mat, n, h, y in (('fog2', 15, 74, 176), ('fog3', 13, 118, 206)):
        for i in range(n): x = -20 + 520 * (i + r.random()) / n; q = P.spruce(mat, int(h * r.uniform(.7, 1.15)), int(h * .4), int(r.integers(1e6)), .34); P.stamp(L, q, x, y - q.m.shape[0] + 2 * PAD)
        L.put(L.yy > y - 4, mat, .30)
    k = L.yy > 196 + 3 * np.sin(L.xx / 60); L.put(k, 'road', np.clip(.40 + .05 * streaks(L.m.shape, 6, 5, 22), 0, 1)); return L
@cached
def cage(dx=0):   # the glazing bars from inside, new red gloss, lamplight from above
    L = Layer(); lit = lambda y: .70 - .0016 * np.abs(L.yy - 20)
    for y in PY: k = L.rect(-PAD, y, W + 2 * PAD, 9); L.put(k, 'red', np.clip(lit(0) - .04, 0, 1)); L.add(L.rect(-PAD, y, W + 2 * PAD, 1), .20); L.add(L.rect(-PAD, y + 7, W + 2 * PAD, 2), -.22); L.put(L.rect(-PAD, y + 9, W + 2 * PAD, 1), 'void', .3)
    for x in PX: k = L.rect(x + dx, -PAD, 11, H + 2 * PAD); L.put(L.rect(x + dx - 1, -PAD, 13, H + 2 * PAD), 'void', .3); L.put(k, 'red', np.clip(lit(0), 0, 1)); L.add(L.rect(x + dx + 2, -PAD, 2, H + 2 * PAD), .16); L.add(L.rect(x + dx + 8, -PAD, 3, H + 2 * PAD), -.24)
    for x in PX:
        for y in PY: L.add(L.rect(x + dx + 1, y + 1, 9, 6), .06)
    return L
FAR = (420, 116)   # the lamp of the bus stop, a long way down the road
@lru_cache(None)
def glass_mask(): return lay(cage).m[PAD:PAD + H, PAD:PAD + W] == 0
@lru_cache(None)
def _bead(seed, n): r = np.random.default_rng(seed); return r.integers(2, W - 3, n), r.integers(2, H - 3, n), r.integers(1, 3, n), r.uniform(12, 34, n), np.arange(n)
def beads(img, t, mask, seed=3, n=130, a=1.):   # rain on the outside of the glass: beads that sit, every seventh one runs
    x, y, w, v, i = _bead(seed, n); q = img.copy(); run = i % 7 == 0; y = np.where(run, (y + v * t + 5 * np.sin(t * 1.6 + i)) % (H + 20) - 10, y); j = np.arange(2, 18)[None]
    St._px(q, np.repeat(x[run], 16), (y[run][:, None] - j).ravel(), (150, 178, 192), a * .30 * (1 - np.broadcast_to(j, (run.sum(), 16)).ravel() / 18))
    for u, d, c, k in ((x, 0, (190, 212, 216), .62), (x + w - 1, 0, (190, 212, 216), .62), (x, 1, (18, 30, 46), .6), (x + 1, 1, (18, 30, 46), .6)): St._px(q, u, y + d, c, k * a)
    return q if mask is None else np.where(mask[..., None], q, img)
TX, TY = 374, 152   # her tally on the misty pane: eight fives and one, forty-one hundreds
@lru_cache(None)
def _tally(n, part_=9):   # masks: the mist on the pane, and what a small finger has drawn into it. n strokes, of the last one part_ / 9
    L = Layer(); o = np.zeros(L.m.shape, bool); r = np.random.default_rng(6)
    for i in range(n):
        g, k = divmod(i, 5); x, y = TX + 25 * (g % 4) + r.integers(0, 2), TY + 23 * (g // 4) + r.integers(-1, 2); f = part_ / 9 if i == n - 1 else 1
        if g == 8: x, y = TX - 15, TY + 23
        a, b = ((x + 4 * k, y), (x + 4 * k - 1, y + 14)) if k < 4 else ((x - 3, y + 11), (x + 15, y + 2)); o |= L.line([a, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)], 2)
    m = L.rect(349, 147, 140, 69); d = np.clip(1.25 - np.hypot((L.xx - 412) / 86, (L.yy - 180) / 48), 0, 1); q = slice(PAD, PAD + H), slice(PAD, PAD + W); return (d * m)[q], (o & m)[q]
def tally(img, n, part_=9, dx=0, a=.42):
    m, o = _tally(n, part_); m, o = sh(m, dx, 0), sh(o, dx, 0); d = np.floor(m * 4 + BAYER * .9) / 4 * a; e = o & ~sh(o, 1, 1) | sh(o, 0, 1) & ~o & (XX % 5 < 2); d = np.where(o, 0, d)
    img = img + (np.array((150, 172, 184)) - img) * d[..., None]; img[e & ~o] = img[e & ~o] * .7 + np.array((190, 206, 210)) * .3; img[o] *= .72; return np.clip(img, 0, 255).astype(np.uint8)
def BOXIN(t, dx=0, car=None, marks=None):   # background for faces inside the new box
    img = compose([(lay(night_out), dx // 2, 0, .95)]); img = bloom(img, FAR[0] + dx // 2, FAR[1], 34, a=.6); St._px(img, FAR[0] + dx // 2 + A2(-1, 0, 1, 0, 0), FAR[1] + A2(0, 0, 0, 1, -1), (255, 214, 130))
    if car is not None: img = bloom(img, *car, 46, a=.8, col=(255, 226, 170))
    img = rain(img, t * .9, False, .7); img = beads(img, t, glass_mask())
    if marks: img = tally(img, *marks, dx)
    fl = .97 + .02 * np.sin(t * 7.3)
    img = over(img, [(lay(cage), dx, 0, fl)]); return bloom(img, 250 + dx, -26, 170, a=.30 * fl)

# ------------------------------------------------------------------ Elsie, big, with the receiver
EA, MO = (C - 65, 93), (C - 21, 202)
@lru_cache(None)
@cached
def e_hold(two=True):   # receiver, both hands, sleeves: over elsie_bust, moves with her head
    L = Layer(); palm(L, EA, MO, .30, (C - 112, 182)); sleeve(L, [(C - 168, 330, 40), (C - 142, 252, 33), (C - 113, 184, 21)], n=2)
    if two: palm(L, EA, MO, .72, (C + 30, 213), side=-1); sleeve(L, [(C + 92, 340, 38), (C + 70, 272, 29), (C + 31, 215, 18)], n=3)
    a = strand(L, [(C - 26, 206), (C - 32, 228), (C - 22, 252), (C - 28, 300)]); a |= sh(a, 1, 0); L.put(grow(a) & ~a, 'void', S(1)); L.put(a, 'metal', S(3))
    handset(L, EA, MO, 1); grip(L, EA, MO, .30)
    if two: grip(L, EA, MO, .72, side=-1)
    return L
@lru_cache(96)
def e_phone(mood, mouth, look, lid, hx, hy, two=True):
    return merge((P.elsie_bust(mood, mouth, look, lid, (hx, hy)), 0, 0), (e_hold(two), hx, hy))
@lru_cache(None)
@cached
def e_point():   # her free hand, one finger out, back of the hand to us; finger tip at (400, 160), arm from below
    L = Layer(); x, y = 400, 160; sleeve(L, [(x - 34, 350, 38), (x + 4, 284, 30), (x + 19, 226, 19)], n=3); tube(L, [(x + 19, y + 58, 9.5), (x + 16, y + 38, 12.5)], 'skin', 5, 1.2)
    tube(L, [(x + 8, y + 46, 5.6), (x + 1, y + 34, 5), (x + 6, y + 26, 4.4)], 'skin', 5, 1.3)   # thumb
    for i, (a, b, r_) in enumerate(((27, 34, 4.8), (21, 30, 5.2), (15, 27, 5.4))): k = tube(L, [(x + a, y + b + 4, r_), (x + a - 3, y + b - 5, r_), (x + a - 8, y + b + 1, r_ * .9)], 'skin', 5, 1.5); step(L, k & L.line([(x + a - 6, y + b - 6), (x + a + 2, y + b - 7)], 1), -1)   # three curled away
    k = tube(L, [(x + 9, y + 30, 5.4), (x + 5, y + 15, 5), (x + 1, y + 4, 4.2)], 'skin', 6, 1.2); step(L, k & L.line([(x + 1, y + 16), (x + 9, y + 14)], 1), -1); L.put(L.ell(x + .5, y + 3, 2.2, 2.8) & k, 'skin', S(7)); return L
def talk(c, t, *lines): return next((m for m in (c.mouth(i, t) for i in lines) if m), 0)
def c7_call(t, T, c):   # she says it all in the right order, as she was taught; at the end she is afraid she did it wrong
    w = c.word; m = talk(c, t, 46, 47); lamp_ = w(47, 3) - .35 < t < w(47, 5) - .1 or w(47, 13) - .2 < t < w(47, 15) + .3
    if t < c.on(46) - .1: mood, look = 'calm', (2, -4)
    elif t < w(46, 5): mood, look = 'smile', (0, -1)
    elif t < c.off(46) - .2: mood, look = 'calm', (1, 2)
    elif t < c.on(47) - .3: mood, look = 'calm', (-4, -1) if t < c.off(46) + 1.1 else (0, 0)   # listening
    elif lamp_: mood, look = 'calm', (6, -1)
    elif w(47, 16) - .25 < t < c.off(47) + .25: mood, look = 'quiet', (1, 5)
    else: mood, look = 'calm', (0, 0)
    hy = int(c.off(46) + .3 < t < c.off(46) + .5 or w(47, 11) < t < w(47, 11) + .25 or w(47, 16) - .2 < t < c.off(47) + .3) * 2; toes = -10 + (t > w(47, 5)) + (t > w(47, 16)) + br(t, 1.7)   # she stands on tiptoe, and slowly comes down
    dr = round(9 - 18 * float(ease(t / T))); bx = round(dr * .45); dy = toes + hy
    # she keeps count on the misty pane beside her: eight fives stand there already, and while she explains it she adds one
    go, st = c.off(46) + .35, w(47, 8) - .1; en = w(47, 11) + .3; f = float(np.clip((t - st) / (en - st), 0, 1)); down, up_ = at(t, go, .4), at(t, go + .5, .6); out = at(t, w(47, 20), .7)
    if st - .5 < t < en + .2: look = (6, 3)
    parts = [(P.elsie_bust(mood, m, look, blink(t, 3.3, .4), (0, hy)), dr, toes, 1), (half_hold('left'), dr, dy, 1)]
    if down < 1: parts.append((half_hold('right'), dr + 26 * down, dy + 110 * down, 1))
    if up_ > 0 and out < 1: tx, ty = (TX - 15 - f, TY + 23 + 14 * f); q = (1 - up_) + out; near = 5 * (1 - at(t, st - .25, .2)) + 5 * at(t, en, .2); parts.append((e_point(), round(tx - 400 + bx + near + 8 * q), round(ty - 160 + near + 130 * q), 1))
    k = 41 if f > 0 else 40; return over(BOXIN(t, bx, None, (k, max(1, int(9 * f)) if k == 41 else 9)), [(P_place(L, round(x), round(y)), 0, 0, li) for L, x, y, li in parts])
CAR = lambda t: (212 - 60 * t, 152 + 2 * t)   # one car goes by on the road and does not stop
def c7_driver(t, T, c):   # she is not angry. She has only noticed that it is the same sentence
    p = CAR(t); back = c.word(55, 3); look = (-6, 1) if .15 < t < back else (0, 0); end = t > c.off(55) + .15
    img = BOXIN(t, 6, (p[0], p[1])) if p[0] > -60 else BOXIN(t, 6)
    return over(img, [(P_place(e_phone('smile' if end else 'calm', c.mouth(55, t), look, blink(t, 2.6, .9), 0, 2 * int(c.off(55) + .25 < t < c.off(55) + .5)), 66), 0, -9 + br(t, 1.7), 1)])

# ------------------------------------------------------------------ the same box seen from outside, through the wet glass
@cached
def cage_out(xs, ys, b=11):   # door frame close to us, from outside: rain on red paint
    L = Layer(); w = b
    for y in ys: L.put(L.rect(-PAD, y - 1, W + 2 * PAD, w + 2), 'void', S(2)); k = L.rect(-PAD, y, W + 2 * PAD, w); L.put(k, 'red', S(4)); L.put(k & (L.yy < y + 2), 'red', S(6)); L.put(k & (L.yy >= y + w - 3), 'red', S(2))
    for x in xs:
        L.put(L.rect(x - 1, -PAD, w + 2, H + 2 * PAD), 'void', S(2)); k = L.rect(x, -PAD, w, H + 2 * PAD); L.put(k, 'red', S(4)); L.put(k & (L.xx < x + 2), 'red', S(3)); L.put(k & (L.xx >= x + w - 3), 'red', S(5)); L.put(k & (L.xx == x + w - 2), 'red', S(6))
    k = (L.m == MATS['red']); g = streaks(L.m.shape, 31, 3, 9, axis=0, keep=.7); step(L, k & (g > .8), 1); r = np.random.default_rng(4)
    for _ in range(150): x, y = r.integers(-PAD, W + PAD, 2); q = L.rect(x, y, 1, 2) & k; L.put(q, 'fog1', S(7))
    return L
def glow_on_glass(img, a=.10): return np.clip(img * (1 - a * .5) + np.array((96, 74, 50)) * a, 0, 255).astype(np.uint8)
@lru_cache(None)
@cached
def hand_glass(press):   # her left hand open on the glass, palm to us, thumb towards her face; press 0 not yet touching, 1 flat. Wrist about (C + 104, 200)
    L = Layer(); x, y = C + 102, 172; n = 6; sleeve(L, [(C + 146, 340, 40), (C + 132, 272, 31), (C + 110, 218, 20)])
    o = Layer(); tube(o, [(x + 6, y + 32, 11), (x + 2, y + 14, 14)], 'skin', 5, 1.2); L = merge(o, L)
    F = (((-13, -10), (-19, -30), (-21, -44), 5.3), ((-4, -13), (-6, -36), (-7, -52), 5.5), ((6, -12), (8, -34), (9, -49), 5.3), ((15, -7), (20, -24), (23, -37), 4.7))
    for a, b, d, r in F: k = tube(L, [(x + a[0], y + a[1], r + .6), (x + b[0], y + b[1], r), (x + d[0], y + d[1], r * .92)], 'skin', n, .9); step(L, k & (L.line([(x + (a[0] + b[0]) / 2 - 5, y + (a[1] + b[1]) / 2 - 1), (x + (a[0] + b[0]) / 2 + 5, y + (a[1] + b[1]) / 2 - 1)], 1)), -1); step(L, k & L.line([(x + b[0] - 5, y + b[1] - 1), (x + b[0] + 5, y + b[1] - 1)], 1), -1); press and L.put(L.ell(x + d[0], y + d[1] + 1, r * .62, r * .85), 'skin', S(7))
    k = tube(L, [(x - 11, y + 12, 7.5), (x - 24, y + 3, 6.2), (x - 33, y - 9, 5.2)], 'skin', n, .9); step(L, k & L.line([(x - 29, y + 1), (x - 22, y - 5)], 1), -1); press and L.put(L.ell(x - 32, y - 7, 3, 4), 'skin', S(7))
    k = shape(L, [(x - 19, y - 8), (x - 16, y - 17), (x, y - 20), (x + 16, y - 15), (x + 20, y - 4), (x + 17, y + 14), (x + 8, y + 24), (x - 4, y + 23), (x - 15, y + 14)]); L.put(grow(k) & ~k & (L.yy > y - 9), 'void', S(2)); L.put(k, 'skin', S(6)); tone(L, k & shape(L, [(x - 6, y - 8), (x + 8, y - 8), (x + 8, y + 10), (x - 2, y + 12)]), 5)
    for q in ([(x - 14, y - 3), (x - 4, y - 2), (x + 3, y + 6), (x + 3, y + 18)], [(x - 14, y - 4), (x - 2, y - 7), (x + 12, y - 1)], [(x - 6, y - 14), (x + 6, y - 9), (x + 17, y - 9)]): L.put(strand(L, q) & k, 'skin', S(4))
    if press: [L.put(L.ell(x + a, y + b, c_, d) & k, 'skin', S(7)) for a, b, c_, d in ((-9, 9, 5, 7), (12, 7, 4, 8), (-10, -12, 4, 2.6), (1, -15, 4, 2.4), (11, -13, 3.6, 2.4))]
    return L
@lru_cache(None)
@cached
def half_hold(part_):   # e_hold in two pieces, so the lower hand can let go: 'left' = receiver and the hand at her ear, 'right' = the other hand and sleeve
    if part_ == 'left': return e_hold(False)
    L = Layer(); palm(L, EA, MO, .72, (C + 30, 213), side=-1); sleeve(L, [(C + 92, 340, 38), (C + 70, 272, 29), (C + 31, 215, 18)]); grip(L, EA, MO, .72, side=-1); return L
OUT_ = ((78, 392), (-3, 208))
def c7_rude(t, T, c):   # she explains the rule, kindly. Then her hand comes to rest on the glass, low, and she waits
    a, b = c.off(57) + .15, c.on(58) - .55; m = talk(c, t, 57, 58); up_ = at(t, a + .45, .55); down = at(t, a, .4); pr = up_ >= 1
    mood = 'smile' if t > c.off(58) + .05 or c.on(57) > t > .5 or a < t < b + .3 else 'calm'; look = (5, 3) if a + .5 < t < a + 1.05 else (3, -2) if c.word(57, 0) - .1 < t < c.word(57, 2) else (0, 0); dy = -9 + br(t, 1.5)
    parts = [(P.elsie_bust(mood, m, look, blink(t, 3.1, 1.), (0, 0)), 0, dy, 1), (half_hold('left'), 0, dy, 1)]
    if down < 1: parts.append((P_place(half_hold('right'), round(26 * down), round(100 * down) + dy), 0, 0, 1))
    if up_ > 0: parts.append((P_place(hand_glass(int(pr)), 0, round(120 * (1 - up_)) + 10), 0, 0, 1))
    img = over(BOXIN(t, -20, None, (41, 9)), parts); img = glow_on_glass(img)
    if pr: img = breath(img, C + 100, 168, 44 * at(t, a + 1., 1.2) + 14, .62 * at(t, a + 1., .8), over_=P_place(hand_glass(1), 0, 10))
    img = beads(img, t, None, 9, 120, .8); return over(img, [(lay(cage_out, *OUT_), 0, 0, .92 + .02 * np.sin(t * 7.3))])
def breath(img, x, y, r, a, over_=None):   # mist on the cold glass, in hard steps; keeps clear of a layer that touches the glass
    d = np.clip(1.25 - np.hypot((XX - x) / r, (YY - y) / (r * .9)), 0, 1); d = np.floor(d * 4 + BAYER * .9) / 4 * a
    if over_ is not None: d = np.where(over_.m[PAD:PAD + H, PAD:PAD + W] > 0, 0, d)
    return (img + (np.array((176, 196, 200)) - img) * d[..., None]).astype(np.uint8)

# ------------------------------------------------------------------ Elsie at middle size, on the phone (people.m_top is her own head; the coat is that of m_figure without the hanging arms)
@lru_cache(None)
@cached
def m_coat(toes=0):
    L = Layer(); x = 240; lo = 224
    for sd in (-1, 1): kx = x + sd * 9; k = part(L, L.rect(kx - 5, 214, 11, 24), 'skin', 5); tone(L, k & (L.xx < kx - 2), 4); tone(L, k & (L.yy < 226), 3); k = part(L, L.rect(kx - 6, 229, 13, 9), 'white', 5); tone(L, k & (L.xx > kx), 6); step(L, k & (L.xx.astype(int) % 3 == 0), -1); P.m_welly(L, kx, 262, 26, sd)
    k = part(L, shape(L, [(x - 14, 144), (x - 24, 156), (x - 27, 190), (x - 33, 222), (x - 12, 227), (x + 12, 227), (x + 33, 222), (x + 27, 190), (x + 24, 156), (x + 14, 144)]), 'glow', 3); tone(L, k & (L.xx < x - 12), 2); tone(L, k & (L.xx > x + 12), 4); tone(L, k & ~sh(k, -2, 1) & (L.xx > x + 8), 5)
    for p in ([(x - 15, 168), (x - 11, 188), (x - 17, lo - 4)], [(x + 11, 166), (x + 15, 188), (x + 12, lo - 4)], [(x - 5, 180), (x - 7, lo - 6)]): step(L, k & lock(L, p, 5, 0, .3), -1); step(L, k & lock(L, [(a + 4, b) for a, b in p], 3, 0, .3), 1)
    step(L, k & (L.yy > lo + 1), -1); q = L.rect(x - 4, 148, 9, lo - 146) & k; L.put(q, 'glow', S(3)); L.put(q & (L.xx == x + 4), 'glow', S(5)); L.put(q & (L.xx == x - 4), 'glow', S(1)); L.put(q & (L.xx == x - 2) & (L.yy % 4 < 2), 'glow', S(1))
    for y in (162, 178, 194): part(L, L.ell(x + .5, y, 2.2, 2.2), 'wood', 3); L.put(L.rect(x + 1, y - 2, 1, 1), 'wood', S(6))
    for sd in (-1, 1): q = part(L, shape(L, [(x + sd * 1, 154), (x + sd * 8, 146), (x + sd * 17, 143), (x + sd * 20, 149), (x + sd * 9, 158)]), 'glow', 4 if sd > 0 else 2); tone(L, q & ~sh(q, 0, 1), 5 if sd > 0 else 3)
    return L
MX = lambda x, y: (240 + (x - C) * .4, 147 + (y - 175) * .4)
@lru_cache(None)
@cached
def m_hold():
    L = Layer(); E, M = MX(*EA), MX(*MO); q = lambda x, y, r: (*MX(x, y), r)
    palm(L, E, M, .30, MX(C - 112, 182), s=.4, r=2.4); sleeve(L, [q(C - 44, 206, 8.5), q(C - 112, 262, 9), q(C - 113, 190, 7.5)], n=2)
    palm(L, E, M, .74, MX(C + 26, 216), s=.4, r=2.4, side=-1); sleeve(L, [q(C + 58, 226, 9), q(C + 76, 286, 9.5), q(C + 26, 222, 7)], n=4)
    a = strand(L, [MX(C - 26, 212), MX(C - 34, 250), MX(C - 10, 300), MX(C + 40, 330), MX(C + 110, 300), MX(C + 140, 200)]); L.put(sh(a, 0, 1), 'void', S(1)); L.put(a, 'metal', S(3))
    handset(L, E, M, 1, .42); grip(L, E, M, .28, s=.42, r=2.4); grip(L, E, M, .74, s=.42, r=2.4, side=-1); return L
@lru_cache(None)
def m_phone(mouth=0, look=(0, 0), lid='calm', mood='calm', hy=0): return merge(m_coat(), (P.m_top(mouth, look, lid, mood), 0, hy), (m_hold(), 0, hy))
@cached
def back_wall():   # the back of the new box as pbox draws it, small: board, card, the phone far too high for her, the floor
    L = Layer(); g = streaks(L.m.shape, 61, 5, 22, axis=0); k = L.rect(166, -PAD, 172, 300); L.put(k, 'wood2', np.clip(.60 - .0014 * L.yy + .05 * g + .05 * blobs(L.m.shape, 62, 24, 2), .05, .85))
    for x in (160, 338): q = L.rect(x, -PAD, 6, 300); L.put(grow(q) & ~q, 'void', S(2)); L.put(q, 'red', S(4)); L.put(q & (L.xx < x + 2), 'red', S(6))
    q = part(L, L.rect(274, -6, 44, 15), 'paper', 6); L.put(L.rect(280, 0, 32, 1) | L.rect(284, 4, 24, 1), 'void', S(2))
    k = part(L, shape(L, [(276, 18), (280, 14), (316, 14), (320, 18), (320, 80), (316, 84), (280, 84), (276, 80)]), 'coat', 3); tone(L, k & (L.yy < 17), 6); L.put(k & (L.xx == 278), 'metal', S(4)); L.put(k & (L.xx == 317), 'sky', S(4)); L.put(L.rect(280, 37, 37, 1), 'metal', S(3))
    L.put(L.ell(289, 26, 6, 6), 'metal', S(4)); L.put(L.ell(289, 26, 5, 5), 'paper', S(6)); L.put(L.rect(289, 26, 3, 1) | L.rect(289, 26, 1, 2), 'void', S(1)); L.put(L.rect(303, 20, 12, 13), 'metal', S(5)); L.put(L.rect(308, 22, 1, 9), 'void', S(0)); L.put(L.rect(309, 24, 2, 4), 'wood', S(7))
    L.put(L.ell(298, 60, 16, 16), 'metal', S(4)); L.put(L.ell(298, 60, 14.6, 14.6), 'metal', S(5)); L.put(L.ell(298, 60, 5, 5), 'paper', S(5))
    for i in range(10): a = np.radians(-60 + i * 30); L.put(L.ell(298 + 10.3 * np.cos(a), 60 - 10.3 * np.sin(a), 2.1, 2.1), 'void', S(1))
    L.put(L.line([(266, 58), (276, 60)], 2), 'metal', S(5)); L.put(L.rect(264, 54, 2, 5), 'metal', S(6))
    k = L.yy > 226; L.put(k, 'pale', np.clip(.40 - .003 * (L.yy - 226) + .04 * streaks(L.m.shape, 17, 5, 22), 0, 1)); L.put(L.rect(-PAD, 225, W + 48, 2), 'void', S(2)); L.put(L.ell(244, 238, 44, 5), 'void', S(4)); return L
def c7_forty(t, T, c):   # she is rather proud of it
    up_ = -26 + br(t, 1.7) + int(t > c.off(49) + .1); m = min(2, c.mouth(49, t)); li = .62 + lamp(248, -20, 330, .55)
    img = compose([(lay(night_out), 10, 10, .95)]); img = rain(img, t, False, .6); img = over(img, [(lay(cage_out, (96, 380), (30, 100, 170, 240), 6), 0, 0, .55), (lay(back_wall), 0, 0, li), (m_phone(m, (0, -1) if t < c.on(49) + .1 else (0, 0), 'calm' if blink(t, 2., .35) is None else 'shut', 'smile' if t > c.off(49) else 'calm'), 0, up_, np.minimum(1.05, li + .16))])
    img = bloom(img, 246, -20, 150, a=.35); img = glow_on_glass(img, .08); img = beads(img, t, None, 21, 150, .8); return over(img, [(lay(cage_out, (120, 352), (32, 156), 9), 0, 0, .8)])

# ------------------------------------------------------------------ the wet boots
@lru_cache(None)
@cached
def boot(sd):   # one wellington, big, from the front; sole at y 116, middle x 240; the shaft is its own piece, so she can stand on her toes
    A, B = Layer(), Layer(); x, y = 240, 116; k = part(B, shape(B, [(x - 20, y - 26), (x, y - 33), (x + 19, y - 26), (x + 22 + 3 * (sd > 0), y - 10), (x + 21 + 3 * (sd > 0), y), (x - 22 - 3 * (sd < 0), y), (x - 23 - 3 * (sd < 0), y - 10)]), 'leaf', 4)
    tone(B, k & (B.xx > x + 4), 5); tone(B, k & (B.xx < x - 16), 3); tone(B, k & shape(B, [(x + 6, y - 25), (x + 16, y - 22), (x + 20, y - 12), (x + 12, y - 14)]), 6); L_ = k & (B.yy > y - 7); tone(B, L_, 2); tone(B, k & (np.abs(B.yy - (y - 7)) < .6), 6); step(B, L_ & (B.xx.astype(int) % 6 < 2), -1); B.put(B.rect(x + 11, y - 21, 4, 2), 'white', S(6))
    k = part(A, shape(A, [(x - 19, y - 74), (x + 18, y - 74), (x + 19, y - 44), (x + 19, y - 22), (x + 10, y - 16), (x - 10, y - 16), (x - 20, y - 22), (x - 19, y - 44)]), 'leaf', 4); tone(A, k & (A.xx > x + 2), 5); tone(A, k & (A.xx < x - 12), 3)
    q = k & (A.yy < y - 63); tone(A, q, 5); tone(A, q & (A.xx > x + 4), 6); tone(A, q & (A.yy > y - 65), 2); A.put(A.line([(x + 11, y - 58), (x + 12, y - 30)], 2) & k, 'leaf', S(7)); A.put(A.rect(x + 11, y - 56, 1, 14), 'white', S(6))
    for p in ([(x - 18, y - 32), (x - 4, y - 27), (x + 14, y - 33)], [(x - 17, y - 24), (x, y - 21), (x + 16, y - 26)]): step(A, k & lock(A, p, 4, 0, .5), -1); step(A, k & sh(lock(A, p, 3, 0, .5), 0, 2), 1)
    r = np.random.default_rng(5 + sd)
    for o in (A, B):
        for _ in range(16): a, b = r.integers(x - 22, x + 22), r.integers(y - 60, y - 9); q = o.rect(a, b, 1, 2) & (o.m == MATS['leaf']); o.put(q, 'white', S(6)); o.put(sh(q, 0, 2) & (o.m == MATS['leaf']), 'leaf', S(2))
    return A, B
@cached
def hem():   # edge of the raincoat, bare knees, socks
    L = Layer(); x = 240
    for sd in (-1, 1): kx = x + sd * 30; k = part(L, L.rect(kx - 13, 0, 27, 44), 'skin', 5); tone(L, k & (L.xx < kx - 6), 4); tone(L, k & (L.xx > kx + 5), 6); tone(L, k & (L.yy < 22), 3); k = part(L, L.rect(kx - 15, 34, 31, 24), 'white', 5); tone(L, k & (L.xx > kx + 3), 6); step(L, k & (L.xx.astype(int) % 4 == 0), -1); tone(L, k & (L.yy < 38), 6)
    k = part(L, shape(L, [(x - 84, -60), (x + 84, -60), (x + 92, 12), (x + 50, 19), (x, 16), (x - 50, 19), (x - 92, 12)]), 'glow', 3); tone(L, k & (L.xx > x + 26), 4); tone(L, k & (L.xx < x - 40), 2); step(L, k & sh(~k, 0, -4), -1); tone(L, k & (L.xx > x - 8) & (L.xx < x - 5), 1)
    for a in (-62, -28, 34, 66): p = [(x + a, -30), (x + a + 5, -8), (x + a + 2, 14)]; step(L, k & lock(L, p, 8, .3, .4), -1); step(L, k & lock(L, [(u + 6, v) for u, v in p], 5, .3, .4), 1)
    return L
@cached
def box_floor():   # low in the box: the bottom panes, the red sill, a concrete floor that shines
    L = Layer(); L.put(L.yy < 74, 'fog3', np.clip(.34 + .06 * blobs(L.m.shape, 4, 30, 2), 0, 1)); g = streaks(L.m.shape, 17, 5, 22)
    for x in (52, 178, 292, 418): k = L.rect(x, -PAD, 10, 100); L.put(grow(k), 'void', S(2)); L.put(k, 'red', S(4)); tone(L, k & (L.xx < x + 2), 5); tone(L, k & (L.xx > x + 6), 2)
    k = L.rect(-PAD, 26, W + 2 * PAD, 8); L.put(grow(k), 'void', S(2)); L.put(k, 'red', S(4)); tone(L, k & (L.yy < 28), 6); tone(L, k & (L.yy > 31), 2)
    k = L.rect(-PAD, 72, W + 2 * PAD, 16); L.put(grow(k), 'void', S(2)); L.put(k, 'red', S(4)); tone(L, k & (L.yy < 75), 6); tone(L, k & (L.yy > 83), 2)
    k = L.yy >= 89; L.put(k, 'pale', np.clip(.42 - .0011 * (L.yy - 89) + .035 * g + .04 * blobs(L.m.shape, 8, 26, 2), 0, 1)); L.put(L.rect(-PAD, 89, W + 2 * PAD, 2), 'void', S(3)); L.put(k & (L.xx < 30 + (L.yy - 89) * -.5) | k & (L.xx > 450 + (L.yy - 89) * .5), 'pale', S(1)); return L
@lru_cache(None)
def puddle(): L = Layer(); return shape(L, [(82, 148), (132, 140), (168, 121), (238, 117), (322, 121), (352, 137), (408, 146), (420, 166), (388, 180), (380, 200), (330, 206), (296, 224), (206, 226), (168, 210), (112, 208), (92, 188), (104, 170)])
@lru_cache(None)
def mirrored(*a):   # she herself upside down in the puddle, from the shoulders to the hood
    L = m_phone(*a); o = Layer(); y0 = 262; n = 170   # row y0 of the figure lies under the boots; the boots' own length is cut out
    for f in 'mse': q = getattr(L, f); getattr(o, f)[PAD + 118:PAD + 118 + 92] = q[PAD + 176 - 91:PAD + 177][::-1]
    return o
def c7_boots(t, T, c):   # she thinks about it honestly, and looks down at her boots; in the wet floor her own face looks back
    sink = at(t, .5, .5); m = c.mouth(51, t); turn = at(t, c.off(51) - .9, .4) * (1 - at(t, c.off(51) + .3, .4)); li = .74 + lamp(262, 40, 260, .32)
    img = compose([(lay(box_floor), 0, 0, li)]); glass = rain(img, t, False, .5); glass = beads(glass, t, None, 6, 90, .8); k = (lay(box_floor).m[PAD:PAD + H, PAD:PAD + W] == MATS['fog3']); img = np.where(k[..., None], glass, img)
    pm = puddle()[PAD:PAD + H, PAD:PAD + W]; bl = 'shut' if blink(t, 2.9, .2) else 'calm'; look = (0, 3) if t > .45 else (0, 0); R_ = compose([(mirrored(m, look, bl, 'calm', 0), 0, 0, .80)]); rk = mirrored(m, look, bl, 'calm', 0).m[PAD:PAD + H, PAD:PAD + W] > 0
    wat = np.where(rk[..., None], R_ * .86 + np.array((8, 14, 24)), img * .34 + np.array((14, 26, 42))).astype(np.uint8)
    drops_ = [(x, y, p, o) for x, y, p, o in ((150, 160, 1.9, .3), (334, 150, 2.3, 1.2), (208, 196, 2.9, 2.0), (300, 190, 3.4, .9))]; off = np.zeros((H, W), np.float32)
    for x, y, p, o in drops_: a = (t + o) % p; d = np.hypot(XX - x, (YY - y) * 2.2); off += np.where(np.abs(d - 34 * a) < 5, np.sin((d - 34 * a) * 1.2) * 2.2 * max(0, 1 - a / 1.5), 0)
    off += .7 * np.sin(YY * .5 + t * 2.2) * (np.sin(YY * .11 - t) > .3); xi = np.clip(XX + np.round(off), 0, W - 1).astype(int); wat = wat[YY.astype(int), xi]; img = np.where(pm[..., None], wat, img)
    e = pm & ~sh(pm, 0, -1); img[pm & ~sh(pm, 0, 1)] = (24, 30, 36); img[e] = (64, 78, 84); img[e & ((XX > 250) & (XX < 372) | (XX > 120) & (XX < 160))] = (150, 158, 146)
    for x, y, p, o in drops_:
        a = (t + o) % p
        if a < 1.1: d = np.hypot(XX - x, (YY - y) * 2.2); q = pm & (np.abs(d - 34 * a) < .8); img[q] = (img[q] * .5 + np.array((190, 208, 206)) * .5).astype(np.uint8)
    up_ = round(-6 * (1 - sink)); parts = []
    parts.append((lay(hem), 0, up_ + br(t, 1.7), li))
    for sd in (-1, 1): A, B = boot(sd); tx = round(-5 * turn) if sd > 0 else 0; parts += [(P_place(A, sd * 30 + tx // 2), 0, up_, li), (P_place(B, sd * 30 + tx), 0, 0, li)]
    img = over(img, parts); return P.drip(img, [(168, 14, 1.9, .3 + 1.9 - .45, 142), (318, 14, 2.3, 1.2 + 2.3 - .45, 132)], t)

# ------------------------------------------------------------------ c2_rain: the picture Wren has of her. Eight drawn sizes, each further down the road
def girl_(arm):
    def go(L, X_, Y_, z):   # her with the suitcase: arm 1 up, 0 half way, -1 hanging
        x, y, u = X_(262), Y_(250), z; Q = lambda P_: L.poly([(x + a * u, y + b * u) for a, b in P_]); w = max(1, round(6 * u)); E_ = np.zeros(L.m.shape, bool); ha = ((17, -64), (24, -88)) if arm > 0 else ((20, -50), (26, -66)) if arm == 0 else ((18, -48), (19, -33))
        S_ = [(Q([(-10, -16), (-1.5, -16), (-1.5, 0), (-11, 0)]), 'leaf', S(4)), (Q([(1.5, -16), (10, -16), (11, 0), (1.5, 0)]), 'leaf', S(4)), (Q([(-11, -62), (11, -62), (18, -18), (-18, -18)]), 'glow', S(3)), (L.line([(x - 11 * u, y - 58 * u), (x - 18 * u, y - 44 * u), (x - 19 * u, y - 32 * u)], w), 'glow', S(2)), (L.line([(x + 10 * u, y - 57 * u), *[(x + a * u, y + b * u) for a, b in ha]], w), 'glow', S(4)), (Q([(-14, -64), (-16, -76), (-12, -90), (0, -97), (12, -90), (16, -76), (14, -64)]), 'glow', S(3))]
        for k, *_ in S_: E_ |= k
        L.put(grow(E_) & ~E_, 'void', S(2))
        for k, m, v in S_: L.put(k, m, v); u > .2 and L.add(k & ~sh(k, -1, 1) & (m == 'glow'), .14)
        k = L.ell(x + ha[1][0] * u, y + (ha[1][1] + (-4 if arm >= 0 else 4)) * u, max(.8, 3.6 * u), max(.8, 3.8 * u)); L.put(k, 'skin', S(6))
        if u > .12: L.put(Q([(-10, -66), (-11, -78), (-6, -86), (6, -86), (11, -78), (10, -66)]), 'wood', S(1))
        L.put(L.ell(x, y - 72 * u, max(1.1, 8 * u), max(1.1, 8.6 * u)), 'skin', S(6))
        if u > .3:
            L.put(Q([(-9, -86), (9, -86), (9, -77), (-9, -77)]), 'wood', S(2)); L.put(L.line([(x + 4 * u, y - 82 * u), (x + 9 * u, y - 79 * u)], 1), 'red', S(5)); h = 2 if u > .4 else 1
            for a in (-4, 4): L.put(L.rect(round(x + a * u), round(y - 73 * u), h, h + (u > .6)), 'void', S(1))
            if u > .6: L.put(L.rect(round(x - 1), round(y - 67 * u), 3, 1), 'red', S(2)); L.put(L.rect(round(x), round(y - 60 * u), 1, round(42 * u)), 'glow', S(1)); [L.put(L.rect(round(x - 6 * u) + i * round(11 * u), round(y - 73 * u), 1, 1), 'white', S(7)) for i in range(1)]
        k = Q([(24, -24), (50, -24), (50, 0), (24, 0)]); L.put(grow(k) & ~k, 'void', S(2)); L.put(k, 'wood', S(4)); L.add(k & ~sh(k, 0, 1), .16); u > .3 and L.put((L.rect(round(x + 30 * u), round(y - 24 * u), 1, round(24 * u)) | L.rect(round(x + 43 * u), round(y - 24 * u), 1, round(24 * u))), 'wood', S(1))
    return go
GIRL = {a: girl_(a) for a in (-1, 0, 1)}
AWAY8 = [(.90, 336, 226, 1), (.68, 322, 203, 1), (.50, 308, 184, 0), (.37, 295, 169, -1), (.27, 284, 158, -1), (.195, 275, 149.6, -1), (.14, 268, 143.6, -1), (.10, 262, 139, -1)]
def c2_rain(t, T, c):   # rain, a lamp, a small yellow raincoat, getting smaller
    n = len(AWAY8); u = min(n - 1.001, (t / T) ** .86 * n); i = int(u); f = at(u - i, .84, .16) if i < n - 1 else 0.
    def one(j):
        z, cx, gy, arm = AWAY8[j]; lx, ly = cx + 8 * z, gy - 160 * z; p = lamp(lx, ly + 40 * z, 175 * z, 1.1, 1, 1.05) + lamp(lx, gy, 160 * z, .7, 1.4, .5); z0 = max(.40, .70 - .05 * j)
        im = compose([(lay(St.away_woods), 0, 0, z0 + .5 * p), (St.mini(z, cx, gy, 'then', GIRL[arm]), 0, 0, .34 + 1.2 * p)]); return bloom(im, lx, ly, max(6, 48 * z), a=.42)
    img = one(i) if f <= 0 else dissolve(one(i), one(i + 1), f)
    img = St.fog(img, t, .5 + .5 * t / T, 90); img = rain(img, t * .9, False, .8); d = np.floor(np.clip((YY - 170) / 110, 0, 1) * np.clip(1 - np.abs(XX - 200) / 200, 0, 1) * 5 + BAYER * .9) / 5 * .30 * (1 - .5 * t / T)
    return np.clip(img + np.array((180, 30, 20)) * d[..., None], 0, 255).astype(np.uint8)   # the bus is where we are: its tail lights on the wet road

# ------------------------------------------------------------------ old Mister Hale, two in the morning
@cached
def hall():   # his dark hall: papered wall, long clock, a photograph, the telephone table
    L = Layer(); k = L.yy < 176; L.put(k, 'plum', np.clip(.30 + .05 * ((L.xx.astype(int) // 12) % 2) + .02 * blobs(L.m.shape, 6, 30, 2), 0, 1)); r = np.random.default_rng(3)
    for i, x in enumerate(range(-18, W + 24, 24)):   # small leaves on the paper
        for y in range(-12 + 14 * (i % 2), 176, 28):
            for a, b in ((0, 0), (0, 1), (0, 2), (-2, 0), (-1, 1), (2, 0), (1, 1), (0, 4), (0, 5)): L.put(L.rect(x + a, y + b, 1, 1), 'plum', S(4))
    k = L.yy >= 176; L.put(k, 'wood', S(2)); [step(L, k & (L.xx.astype(int) % 46 == a), d) for a, d in ((0, -1), (1, 1))]; q = L.rect(-PAD, 174, W + 48, 6); L.put(q, 'wood', S(3)); tone(L, q & (L.yy < 176), 5); L.put(L.rect(-PAD, 180, W + 48, 1), 'void', S(2))
    x = 84; k = part(L, L.poly([(x - 33, 300), (x - 33, 196), (x - 27, 190), (x - 27, 100), (x + 27, 100), (x + 27, 190), (x + 33, 196), (x + 33, 300)]), 'wood', 3); g = streaks(L.m.shape, 9, 4, 16, axis=0); step(L, k & (g > .7), 1); tone(L, k & (L.xx > x + 23), 5); tone(L, k & (L.xx < x - 23), 2)
    k = part(L, L.poly([(x - 35, 104), (x - 35, 28), (x - 28, 14), (x, 4), (x + 28, 14), (x + 35, 28), (x + 35, 104)]), 'wood', 3); step(L, k & (g > .7), 1); tone(L, k & (L.xx > x + 31), 5); tone(L, k & (L.yy > 98), 5); tone(L, k & (L.yy > 101), 2); tone(L, k & ~sh(k, 0, 2), 5)
    L.put(L.ell(x, 60, 30, 30), 'void', S(2)); L.put(L.ell(x, 60, 29, 29), 'glow', S(2)); L.put(L.ell(x, 60, 26.5, 26.5), 'paper', S(6)); d = L.ell(x, 60, 26.5, 26.5); tone(L, d & (L.xx + L.yy < x + 40), 5)
    for i in range(12): a = np.radians(30 * i); n = 2 if i % 3 == 0 else 1; L.put(L.line([(x + 23 * np.sin(a), 60 - 23 * np.cos(a)), (x + (23 - 3 * n) * np.sin(a), 60 - (23 - 3 * n) * np.cos(a))], n), 'void', S(2))
    a = np.radians(60); L.put(L.line([(x, 60), (x + 12 * np.sin(a), 60 - 12 * np.cos(a))], 3), 'void', S(2)); L.put(L.line([(x, 60), (x, 42)], 2), 'void', S(2)); L.put(L.ell(x + .5, 60, 2.5, 2.5), 'glow', S(3))   # two o'clock
    q = L.rect(x - 15, 112, 30, 74); L.put(grow(q), 'void', S(2)); L.put(q, 'void', S(5)); L.put(q & ((L.xx - L.yy * .4 + 200).astype(int) % 34 < 3), 'fog2', S(3))
    k = part(L, L.rect(396, 60, 46, 56), 'wood', 4); tone(L, k & ~sh(k, 0, 1), 6); q = L.rect(401, 65, 36, 46); L.put(q, 'paper', S(4)); L.put(L.ell(419, 84, 8, 10), 'wood', S(3)); L.put(L.ell(419, 86, 5.5, 7), 'paper', S(6)); L.put(q & L.ell(419, 112, 15, 16), 'paper', S(2)); L.put(L.rect(416, 85, 1, 1) | L.rect(421, 85, 1, 1), 'wood', S(1)); L.put(L.rect(417, 90, 4, 1), 'red', S(3)); step(L, q & ((L.xx - L.yy + 100).astype(int) % 40 < 3), 1)   # somebody he used to say goodnight to
    return L
@cached
def pendulum(i):   # five drawn places behind the glass
    L = Layer(); x = 84 + (-7, -4, 0, 4, 7)[i]; L.put(L.line([(84, 112), (x, 158)], 1), 'glow', S(3)); L.put(L.ell(x, 162, 6, 6), 'glow', S(3)); L.put(L.ell(x + 1, 161, 3.5, 3.5), 'glow', S(5)); return L
@cached
def hale_phone():   # table and telephone, near us at the right
    L = Layer(); k = part(L, L.poly([(286, 206), (474, 206), (520, 222), (520, 300), (270, 300), (270, 222)]), 'wood', 4); g = streaks(L.m.shape, 19, 6, 22); step(L, k & (g > .6), 1); tone(L, k & (L.yy < 208), 6); tone(L, k & (L.yy > 222), 2); tone(L, k & (np.abs(L.yy - 222) < 1), 5); L.put(k & L.ell(378, 210, 66, 6), 'wood', S(1))
    x = 378; k = part(L, shape(L, [(x - 48, 212), (x - 44, 196), (x - 30, 182), (x - 24, 170), (x + 24, 170), (x + 30, 182), (x + 44, 196), (x + 48, 212)]), 'metal', 1); tone(L, k & shape(L, [(x + 10, 171), (x + 24, 171), (x + 42, 196), (x + 34, 204), (x + 26, 186)]), 3); tone(L, k & (L.yy > 208), 3); L.put(k & lock(L, [(x + 24, 176), (x + 36, 194), (x + 42, 205)], 3, .2), 'metal', S(6))
    L.put(L.ell(x, 192, 17, 13), 'metal', S(4)); L.put(L.ell(x, 192, 15.5, 11.5), 'paper', S(5)); [L.put(L.ell(x + 10.6 * np.cos(.6 * i - .7), 192 + 7.8 * np.sin(.6 * i - .7), 2.3, 1.9), 'void', S(2)) for i in range(10)]; L.put(L.ell(x, 192, 5, 4), 'metal', S(1))
    for sd in (-1, 1): q = part(L, L.poly([(x + sd * 14, 172), (x + sd * 26, 172), (x + sd * 28, 160), (x + sd * 24, 160), (x + sd * 21, 167), (x + sd * 14, 167)]), 'metal', 2); tone(L, q & ~sh(q, 0, 1), 5)
    return L
@cached
def h_back():
    L = Layer(); k = part(L, shape(L, [(C - 44, 96), (C - 45, 74), (C - 30, 54), (C, 46), (C + 30, 54), (C + 45, 74), (C + 44, 96)]), 'skin', 5); tone(L, k & (L.xx > C + 8), 6)
    for sd in (-1, 1): k = part(L, shape(L, [(C + sd * 40, 66), (C + sd * 54, 82), (C + sd * 60, 100), (C + sd * 56, 118), (C + sd * 46, 126), (C + sd * 40, 110)]), 'white', 4 + (sd > 0)); [tone(L, k & lock(L, [(C + sd * (44 + a), 72), (C + sd * (52 + a), 96), (C + sd * (47 + a), 120)], 3, .2), n + (sd > 0)) for a, n in ((-3, 5), (4, 3))]
    return L
@cached
def h_front():   # what the years added: creases, a few combed white hairs, brows, spectacles, a soft white moustache
    L = Layer(); ln = lambda P_, n=4: L.put(strand(L, [(C + a, b) for a, b in P_]), 'skin', S(n))
    for y, w_ in ((76, 22), (83, 27)): ln([(-w_, y + 2), (-w_ / 2, y), (0, y + 1), (w_ / 2, y - 1), (w_, y + 1)])
    for sd in (-1, 1):
        ln([(sd * 12, 141), (sd * 22, 147), (sd * 27, 157), (sd * 26, 165)], 3 if sd < 0 else 4); ln([(sd * 13, 131), (sd * 22, 135), (sd * 33, 132)]); ln([(sd * 38, 116), (sd * 43, 113)]); ln([(sd * 38, 120), (sd * 43, 122)]); ln([(sd * 34, 145), (sd * 37, 155)])
        k = lock(L, [(C + sd * 8, 99), (C + sd * 22, 93), (C + sd * 36, 97), (C + sd * 41, 103)], 8, .3, .8); L.put(grow(k) & ~k, 'skin', S(3)); L.put(k, 'white', S(5 + (sd > 0))); tone(L, k & ~sh(k, 0, -2), 4)
        for a in (12, 20, 28, 35): L.put(L.line([(C + sd * a, 99), (C + sd * (a + 3), 95)], 1) & k, 'white', S(7))
        e = L.ell(C + sd * 23, 118, 19, 15.5); i = L.ell(C + sd * 23, 118, 17.6, 14.1); L.put(e & ~i, 'glow', S(2)); L.put(e & ~i & (L.xx + 112 - L.yy > C + sd * 23), 'glow', S(4)); L.put(i & L.line([(C + sd * 23 + 5, 107), (C + sd * 23 + 12, 114)], 2), 'white', S(7)); L.put(L.line([(C + sd * 42, 116), (C + sd * 47, 113)], 2), 'glow', S(3))
    L.put(lock(L, [(C - 5, 117), (C, 114), (C + 5, 117)], 2.5, 1), 'glow', S(3))
    k = shape(L, [(C - 1, 146), (C + 12, 146), (C + 24, 153), (C + 29, 160), (C + 18, 160), (C + 8, 156), (C, 155), (C - 8, 156), (C - 18, 160), (C - 29, 160), (C - 24, 153), (C - 12, 146)]); L.put(grow(k) & ~k, 'skin', S(3)); L.put(k, 'white', S(5)); tone(L, k & (L.xx > C + 3), 6); [L.put(L.line([(C + a, 148 + abs(a) * .2), (C + a * 1.35, 156 + abs(a) * .12)], 1) & k, 'white', S(4 if a % 2 else 7)) for a in (-20, -15, -10, -5, 5, 10, 15, 20)]; L.put(L.rect(C, 147, 1, 8), 'white', S(3))
    for q, w_, n in (([(C + 34, 70), (C + 12, 54), (C - 18, 53), (C - 42, 70)], 7, 5), ([(C + 36, 74), (C + 14, 60), (C - 14, 59), (C - 40, 74)], 4, 6), ([(C + 30, 66), (C + 6, 50), (C - 20, 50), (C - 38, 62)], 4, 6)): k = lock(L, q, w_, .3, .7); L.put(grow(k) & ~k, 'skin', S(4)); L.put(k, 'white', S(n)); tone(L, k & ~sh(k, 0, -1), n - 2)
    return L
@cached
def h_body():   # striped pyjamas under a wine-red dressing gown with gold cord
    L = Layer(); k = part(L, shape(L, [(C - 32, 188), (C - 72, 202), (C - 100, 224), (C - 112, 330), (C + 112, 330), (C + 100, 224), (C + 72, 202), (C + 32, 188)]), 'red', 3); tone(L, k & (L.xx > C + 40), 4); tone(L, k & (L.xx < C - 60), 2)
    for p, w_ in (([(C - 78, 216), (C - 68, 246), (C - 76, 290)], 9), ([(C + 74, 214), (C + 64, 246), (C + 76, 290)], 9)): step(L, k & lock(L, p, w_, 0, .3), -1); step(L, k & lock(L, [(a + 7, b) for a, b in p], 5, 0, .3), 1)
    q = part(L, shape(L, [(C - 27, 192), (C, 204), (C + 28, 192), (C + 18, 330), (C - 17, 330)]), 'white', 5); tone(L, q & (L.xx > C + 8), 6); L.put(q & (L.xx.astype(int) % 7 < 2), 'sky', S(6))
    for sd in (-1, 1):
        k = part(L, L.poly([(C + sd * 3, 206), (C + sd * 22, 186), (C + sd * 31, 194), (C + sd * 20, 216)]), 'white', 5 + (sd > 0)); L.put(k & ((L.xx + sd * L.yy).astype(int) % 7 < 2), 'sky', S(6))
        k = part(L, shape(L, [(C + sd * 12, 240), (C + sd * 28, 196), (C + sd * 40, 184), (C + sd * 56, 192), (C + sd * 52, 222), (C + sd * 26, 330), (C + sd * 6, 330)]), 'red', 4 + (sd > 0)); tone(L, k & (sh(~k, sd * 3, 0)) & ~(sh(~k, sd * 2, 0)), 2); q2 = k & ~sh(k, sd, 0); L.put(q2 | (k & sh(q2, sd, 0)), 'glow', S(3 + (sd > 0)))
    edge_light(L, L.yy > 188, C); return L
@lru_cache(None)
def h_eyes(lid, dx, dy):
    L = Layer(); [P.eye(L, C + sd * 23, 118, sd, 11, 7.6, lid, dx, dy, ('sky', 3, 5, 6), 6 if sd > 0 else 5) for sd in (-1, 1)]; k = (np.abs(np.abs(L.xx - C) - 23) > 12) & (L.m == MATS['void']); L.m[k] = 0; return L   # no long lashes
@lru_cache(None)
def h_mouth(m, o):
    L = Layer()
    if o: P.lips(L, 'calm', o, C, 163, 10, 5, False)
    else: P.lips(L, m, 0, C, 164, 11, 5)
    return L
@lru_cache(None)
@cached
def h_arms(k):   # 0 both hands hold it to his ear; 1, 2 on the way down; 3 it lies on the hook, his hand still on it
    L = Layer()
    if k == 0:
        E, M = (C - 62, 104), (C - 14, 206); palm(L, E, M, .28, (C - 112, 196), r=6.4); sleeve(L, [(C - 158, 330, 40), (C - 136, 262, 34), (C - 114, 198, 23)], 'red', 2); palm(L, E, M, .74, (C + 34, 218), r=6.4, side=-1); sleeve(L, [(C + 96, 340, 40), (C + 74, 278, 31), (C + 36, 221, 21)], 'red', 3); handset(L, E, M, 1, 1.05); grip(L, E, M, .28, r=6.2); grip(L, E, M, .74, r=6.2, side=-1)
    else:
        E, M = {1: ((C - 22, 146), (C + 48, 214)), 2: ((C + 48, 146), (C + 124, 172)), 3: ((C + 86, 161), (C + 166, 161))}[k]
        sleeve(L, [(C - 120, 340, 36), (C - 104, 280, 34), (C - 78, 252, 25)], 'red', 2); o = -1; w_ = {1: (C + 62, 236), 2: (C + 60, 210), 3: (C + 84, 190)}[k]
        el = {1: (C + 104, 300, 31), 2: (C + 96, 276, 30), 3: (C + 76, 260, 30)}[k]; palm(L, E, M, .45, w_, o, r=6.4, side=1 if k == 3 else -1)
        sleeve(L, [(C + 80, 345, 40), el, (*w_, 21)], 'red', 3); handset(L, E, M, o, 1.05 if k < 3 else 1.); grip(L, E, M, .45, o, r=6.2, side=1 if k == 3 else -1)
    return L
HX = -14
@lru_cache(96)
def hale(m, o, look, lid, hy, k, raise_=0): return merge(lay(h_body), *[(q, 0, hy) for q in (lay(h_back), lay(P.a_head, 6, 2), h_eyes(lid or 'calm', *look), h_mouth(m, o))], (lay(h_front), 0, hy))
def babble(t, n=0): return (1, 2, 0, 1, 2, 1, 0, 2, 1, 1, 0, 0)[int(t * 8 + n) % 12]   # lips of somebody we do not hear
def c6_hale(t, T, c):   # he asks for the time; the clock is right behind him
    w = lambda n: c.word(40, n); off = c.off(40) + .1; k = 0 if t < off + .45 else 1 if t < off + .62 else 2 if t < off + .80 else 3; asks = w(9) - .3 < t < w(13) + .2; night = w(23) < t < w(24) + .45; clk = w(15) - .1 < t < w(17) + .5
    o = babble(t) if asks or night else 0; happy = t > w(24) + .5; look = (-6, -2) if clk else (5, 4) if k else (0, 0); lid = blink(t, 3.4, .5) or ('happy' if happy and k == 0 else 'low' if k else None)
    li = .52 + lamp(300, 60, 300, .62); hy = 2 if w(24) + .5 < t < off + .3 or k else 0; p = int(np.clip(round(2 - 2.4 * np.cos(t * np.pi)), 0, 4))
    img = compose([(lay(hall), 0, 0, li), (lay(pendulum, p), 0, 0, .8)]); img = bloom(img, 84, 60, 62, a=.22)
    img = over(img, [(hale('smile' if happy or clk or t < w(9) - .3 else 'calm', o, look, lid, hy, k), HX + 22, br(t, 1.6), li + .28), (lay(hale_phone), 0, 0, li + .12), (h_arms(k), HX + 22, (hy if k == 0 else 0) + (br(t, 1.6) if k == 0 else 0), li + .28)])
    img = bloom(img, 330, -14, 190, a=.26); return wren_motes(img, t)
def wren_motes(img, t, n=12):   # dust in the lamplight
    img = img.copy(); r = np.random.default_rng(11)
    for i in range(n): x, y = r.uniform(180, 440), r.uniform(20, 190); a = .5 + .5 * np.sin(t * .9 + i * 2); St._px(img, [x + 7 * np.sin(t * .4 + i)], [(y - 3.5 * t) % 200], (226, 190, 130), .5 * a)
    return img

# ------------------------------------------------------------------ the man who was lost: side view to the right, big. (x, y) of everything = pixels from the corner of his eye socket line; HM puts that point on the screen
HM = (176, 112)
@lru_cache(None)
@cached
def man_head(o=0, eye_='calm', brow=0):   # o = lips 0 shut, 1, 2 open; eye_ calm, down, wide, shut; brow lifts by whole pixels
    L = Layer(); X, Y = HM; Z = lambda P_: [(X + a, Y + b) for a, b in P_]; j = (0, 5, 12)[o]
    k = part(L, shape(L, Z([(-46, 30), (-52, 74), (-66, 110), (30, 112), (14, 78), (12, 48)])), 'skin', 4); tone(L, k & (L.xx > X - 8) & (L.yy < Y + 72), 3); tone(L, k & lock(L, Z([(-30, 40), (-18, 66), (0, 92)]), 7, .4), 5)   # neck
    f = part(L, L.poly(Z(crv([(34, -62), (41, -46), (43, -33)], False) + crv([(41, -26), (40, -21), (46, -10), (54, 1), (56, 6), (52, 11), (45, 12), (44, 15)], False) + crv([(48, 20), (50, 24), (45, 26 + j * .2)], False) + crv([(40 - (o > 0) * 6, 26 + j * .4), (44, 28 + j), (46, 32 + j), (41, 37 + j), (42, 43 + j), (45, 50 + j), (41, 59 + j), (30, 62 + j), (8, 56 + j * .7), (-16, 42), (-24, 20), (-26, -10), (-20, -50)], False))), 'skin', 5)
    F = lambda P_: f & shape(L, Z(P_)); tone(L, F([(20, -62), (44, -56), (48, -34), (40, -26), (30, -34)]), 6); tone(L, F([(18, 2), (34, -4), (44, 2), (40, 14), (30, 22), (18, 16)]), 6); tone(L, F([(44, -20), (58, 2), (54, 9), (46, 4)]), 7); tone(L, F([(34, 44 + j), (50, 42 + j), (48, 58 + j), (36, 60 + j)]), 6); tone(L, F([(-30, 26), (-10, 34), (10, 48 + j * .7), (32, 57 + j), (28, 68 + j), (-30, 60)]), 4); tone(L, F([(-30, -20), (-18, -10), (-16, 24), (-30, 40)]), 4)
    q = f & (L.yy > Y + 16) & (L.xx < X + 44) & (L.xx > X - 14) & (((L.xx + 2 * L.yy).astype(int) % 3) == 0) & F([(-14, 14), (10, 22), (30, 24), (46, 34 + j), (46, 62 + j), (20, 62 + j), (-14, 46)]); step(L, q, -1)   # two days of stubble
    for P_, n in (([(44, 13), (38, 14), (35, 9), (38, 5)], 3), ([(34, 10), (29, 18), (27, 24 + j * .7)], 3 + (o > 0)), ([(41, 37 + j), (36, 38 + j)], 3), ([(2, -14), (-4, -17)], 3), ([(2, -10), (-5, -10)], 3), ([(22, -46), (40, -44)], 4), ([(20, -39), (41, -38)], 4), ([(20, 3), (30, 2)], 4)): L.put(strand(L, Z(P_)) & f, 'skin', S(n))
    L.put(L.rect(X + 43, Y + 9, 4, 2), 'skin', S(1))
    if o: k = L.poly(Z([(50, 23), (45, 29 + j), (38, 28 + j), (33, 26 + j * .75), (32, 27), (37, 23)])); L.put(k & (sh(f, 1, 0) | f | sh(f, 3, 0)), 'red', S(0)); L.put(L.line(Z([(39, 24), (47, 24)]), 1), 'white', S(4)); L.put(L.line(Z([(37, 29 + j), (43, 30 + j)]), 2), 'plum', S(5)); L.put(L.line(Z([(37, 21), (49, 21)]), 2), 'plum', S(4))
    else: L.put(L.line(crv(Z([(49, 25), (40, 26), (30, 25), (27, 27)]), False), 1), 'red', S(0)); L.put(L.line(Z([(38, 23), (48, 22)]), 1), 'plum', S(4)); L.put(L.line(Z([(36, 28), (45, 29)]), 1), 'plum', S(5))
    a = {'calm': 0, 'down': 3, 'wide': -3, 'shut': 9}[eye_]   # the eye from the side
    if eye_ == 'shut': k = shape(L, Z([(16, -14), (24, -20), (34, -17), (35, -10), (24, -8)])); L.put(k, 'skin', S(5)); L.put(lock(L, Z([(15, -12), (25, -8), (35, -10)]), 2.5, .5), 'void', S(2))
    else:
        k = shape(L, Z([(15, -13), (23, -19 + a), (31, -20 + a), (35, -15), (33, -9), (24, -7)])); L.put(k, 'white', S(5)); L.put(k & (L.xx > X + 24), 'white', S(6)); i = k & L.ell(X + 31, Y - 14 + max(0, a), 4.6, 6.4); L.put(i, 'wood', S(1)); L.put(i & L.ell(X + 31.5, Y - 12 + max(0, a), 2.6, 3.6), 'wood', S(4)); L.put(i & L.ell(X + 32, Y - 14 + max(0, a), 1.8, 3), 'void', S(1)); L.put(L.rect(X + 31, Y - 18 + max(0, a), 2, 2) & k, 'white', S(7), .8)
        L.put((sh(k, 0, -1) | sh(k, 0, -2)) & ~k & (L.yy < Y - 10), 'void', S(2)); L.put(sh(k, 0, 1) & ~k & (L.yy > Y - 12), 'skin', S(3)); L.put(strand(L, Z([(14, -18), (23, -25 + a * .5), (33, -25 + a * .5)])), 'skin', S(3)); L.put(strand(L, Z([(17, -3), (24, -1), (31, -3)])), 'skin', S(4))
    k = lock(L, Z([(10, -29 - brow), (22, -35 - brow), (34, -33 - brow), (43, -29 - brow)]), 7, .6, .6); L.put(grow(k) & ~k, 'skin', S(3)); L.put(k, 'wood', S(1)); tone(L, k & ~sh(k, 0, 2), 3)
    h = part(L, shape(L, Z([(30, -52), (26, -44), (4, -44), (-2, -30), (-4, -8), (-6, 10), (-13, 14), (-16, 4), (-22, -12), (-30, 8), (-36, 30), (-48, 36), (-60, 16), (-66, -16), (-60, -52), (-38, -78), (-6, -88), (24, -82), (40, -68), (41, -56)])), 'wood', 2)   # short back and sides, combed over, grey at the temple
    for P_, w_, n in (([(28, -76), (0, -80), (-32, -68), (-52, -42)], 7, 3), ([(34, -66), (6, -70), (-24, -60), (-44, -36), (-50, -8)], 6, 4), ([(34, -58), (10, -61), (-14, -52), (-32, -30)], 6, 3), ([(20, -52), (0, -52), (-18, -38), (-34, -12)], 4, 4), ([(-34, 24), (-46, 4), (-54, -24)], 6, 1), ([(-10, -84), (-40, -70), (-60, -40)], 4, 1)): tone(L, h & lock(L, Z(P_), w_, .2, .5), n)
    q = h & shape(L, Z([(-4, -34), (4, -30), (-3, 12), (-14, 14), (-14, -16)])); L.put(q & ((L.xx * 2 + L.yy).astype(int) % 4 > 0), 'white', S(3)); L.put(h & L.line(Z([(36, -68), (14, -78)]), 1), 'wood', S(6))
    k = part(L, shape(L, Z([(-10, -14), (-20, -18), (-30, -12), (-31, 2), (-25, 15), (-17, 20), (-12, 12), (-12, 2)])), 'skin', 5); tone(L, k & shape(L, Z([(-14, -10), (-24, -11), (-26, 2), (-20, 12), (-16, 6), (-20, -2)])), 3); tone(L, k & strand(L, Z([(-15, -14), (-26, -12), (-28, 2)])), 6); return L
@cached
def man_coat():   # sheepskin coat from the side, thick pale collar turned up
    L = Layer(); X, Y = HM; Z = lambda P_: [(X + a, Y + b) for a, b in P_]
    k = part(L, shape(L, Z([(-52, 60), (-86, 76), (-118, 104), (-136, 150), (-150, 260), (64, 260), (52, 170), (44, 120), (28, 92), (6, 76)])), 'wood', 3); g = blobs(L.m.shape, 44, 14, 2); tone(L, k & shape(L, Z([(16, 80), (32, 96), (50, 130), (62, 200), (70, 270), (40, 270), (34, 170), (22, 120)])), 4); tone(L, k & shape(L, Z([(-160, 260), (-140, 140), (-112, 104), (-104, 140), (-116, 270)])), 2); step(L, k & (g > .9), 1)
    for P_, w_ in (([(-70, 98), (-56, 140), (-64, 200)], 10), ([(-20, 110), (-8, 150), (-16, 210)], 9), ([(22, 120), (28, 160), (22, 220)], 8)): step(L, k & lock(L, Z(P_), w_, 0, .3), -1); step(L, k & lock(L, Z([(a + 8, b) for a, b in P_]), 5, 0, .3), 1)
    L.put(k & sh(~k, -6, 0) & (L.xx > X) & (L.yy.astype(int) % 5 < 3), 'paper', S(3))
    o = Layer(); wren.fur(o, Z([(-58, 40), (-62, 62), (-44, 78), (-16, 84), (10, 86), (28, 100), (34, 124)]), 30, 41, lambda x, y: 4.2 + .022 * (x - X + 40), 7, 2.); o.m[o.m == MATS['white']] = MATS['paper']; ink(o); return merge(L, o)
def flat_receiver(L, E, M, s=1.):   # the receiver from behind: we see the back of both cups and the handle
    k = tube(L, [(*E, 8 * s), ((E[0] + M[0]) / 2, (E[1] + M[1]) / 2, 7 * s), (*M, 8 * s)], 'metal', 1, 1.5)
    for p in (E, M): q = part(L, L.ell(*p, 14 * s, 14 * s), 'metal', 1); tone(L, q & L.ell(p[0] + 2, p[1] - 3, 10 * s, 9 * s), 2); tone(L, q & lock(L, crv([(p[0] - 4, p[1] - 11 * s), (p[0] + 6 * s, p[1] - 9 * s), (p[0] + 11 * s, p[1])], False), 2.5, .4), 5)
    L.put(L.line([(E[0] + 6, E[1] + 12), (M[0] + 1, M[1] - 14)], 1), 'metal', S(4)); return L
@lru_cache(None)
@cached
def man_arm(k):   # 0 at his ear, 1 half way, 2 in front of his face, 3 on the hook
    L = Layer(); X, Y = HM; Z = lambda *P_: [(X + a, Y + b, *r) for a, b, *r in P_]; sl = lambda *q: sleeve(L, Z(*q), 'wood', 3)
    if k == 0:
        E, M = (X - 20, Y - 2), (X + 17, Y + 66); p = palm(L, E, M, .52, (X - 34, Y + 84), 1, r=6.6, n0=5); sl((-66, 200, 40), (-62, 128, 34), (-36, 88, 24)); flat_receiver(L, E, M); grip(L, E, M, .5, 1, .62, 6.4)
    elif k < 3:
        E, M = ((X + 44, Y + 4), (X + 70, Y + 76)) if k == 1 else ((X + 92, Y - 34), (X + 98, Y + 56)); w_ = (X + 40, Y + 84) if k == 1 else (X + 112, Y + 84); n = -1
        sl((-60, 200, 40), (w_[0] - X - 34, 176, 34), (w_[0] - X - 3, w_[1] - Y + 6, 23)); palm(L, E, M, .55, w_, -1, r=6.6, n0=5); handset(L, E, M, -1, 1.02); grip(L, E, M, .55, -1, 1., 6.4)
    else:   # screen coordinates: the hand lies on pbox's own receiver, hung up
        E, M = (Bx.HOOK[0] + 24 + 1, 139), (Bx.HOOK[0] + 24 + 1, 193); g = LOST; w_ = (E[0] - 52 - g, 206)
        sleeve(L, [(X - 60, 330, 44), (X + 30, 292, 36), (w_[0] - 4, w_[1] + 6, 23)], 'wood', 3); palm(L, (E[0] - g, E[1]), (M[0] - g, M[1]), .5, w_, 1, .62, 6.4); grip(L, (E[0] - g, E[1]), (M[0] - g, M[1]), .5, 1, .62, 6.2)
    return L
@lru_cache(None)
@cached
def road_map():   # a folded road map in his other hand, held up under the lamp; it is no use at all
    L = Layer(); A = [(128, 176), (162, 168), (196, 177), (230, 169)]
    for i in range(3):
        (x0, y0), (x1, y1) = A[i], A[i + 1]; k = part(L, L.poly([(x0, y0), (x1, y1), (x1 + 6, y1 + 58), (x0 + 6, y0 + 58)]), 'paper', 6 - i % 2); b = blobs(L.m.shape, 7, 16, 2); L.put(k & (b > .55), 'leaf', S(6)); L.put(k & (b < -.95), 'sky', S(6)); L.put(k & (L.xx < x0 + 1.5), 'paper', S(4))
    k = L.m > 0
    for p, m, n in (([(130, 214), (160, 196), (188, 206), (236, 182)], 'red', 5), ([(150, 170), (164, 200), (160, 236)], 'red', 4), ([(196, 176), (204, 206), (228, 226)], 'wood', 4), ([(134, 190), (176, 186), (214, 200), (240, 212)], 'wood', 5)): L.put(k & strand(L, p) & (L.m > 0), m, S(n))
    tube(L, [(150, 262, 13), (146, 240, 12)], 'skin', 4, 1.3); [tube(L, [(136 + 7 * i, 238 - 2 * i, 4.6), (135 + 7 * i, 224 - 2 * i, 4.4)], 'skin', 5, 1.4) for i in range(4)]; sleeve(L, [(120, 350, 34), (146, 268, 20)], 'wood', 3, cuff=True); return L
LOST = -72   # he stands at the left edge of c8_lost
@lru_cache(64)
def man(o=0, eye_='calm', brow=0, hy=0): return merge((man_head(o, eye_, brow), 0, hy), lay(man_coat))
def c8_lost(t, T, c):
    w = lambda n: c.word(66, n); slam = min(c.off(66) + .02, T - .4); look_ = w(19) - .1; k = 0 if t < look_ - .15 else 1 if t < look_ else 2 if t < slam - .14 else 3
    asks = w(8) - .2 < t < w(12) + .3; o = babble(t) if asks else 0; e_ = 'shut' if blink(t, 3.2, .3) == 'shut' and k < 2 else 'wide' if k == 2 and t > look_ + .5 or k == 3 else 'calm'; hit = 0 <= t - slam < .07; read_ = .3 < t < w(8) - .3 and not w(3) - .2 < t < w(5); low = at(t, w(13) - .1, .5)   # his eyes are on the map until he asks; when she asks, it sinks
    if read_ and e_ == 'calm': e_ = 'down'
    img = Bx.inside_pic(t, 'now', 1., int(k < 3), None, 0., 1, '', (), 24)
    img = over(img, [(man(o, e_, 3 if k == 2 else int(asks), int(asks and o == 2)), LOST, br(t, 1.6), 1), (man_arm(k), LOST + int(hit), (0 if k == 3 else br(t, 1.6)), 1), *([(road_map(), 0, round(110 * low) - 6 + br(t + 1, 1.3), 1)] if low < 1 else [])]); return bloom(img, 250, -20, 170, a=.16)
@lru_cache(None)
def red_box(): return Bx.outside('now', .5, 1.)
@lru_cache(None)
@cached
def throat():   # his hand has gone to his throat
    L = Layer(); X, Y = HM; E, M = (X - 26, Y + 78), (X + 16, Y + 98); p = palm(L, E, M, .5, (X + 38, Y + 134), -1, .6, 6.6); sleeve(L, [(X - 30, Y + 240, 42), (X + 62, Y + 190, 36), (X + 41, Y + 138, 24)], 'wood', 3); grip(L, E, M, .5, -1, .7, 6.6); return L
@cached
def wife(pose):   # by the car, 62 px high, middle x 240, soles y 236: 0 waits, 1 hand behind her ear, 2 and 3 waves back
    L = Layer(); x, y = 240, 236; Q = lambda P_: L.poly([(x + a, y + b) for a, b in P_])
    for sd in (-1, 1): part(L, Q([(sd * 5 - 2, -16), (sd * 5 + 2, -16), (sd * 5 + 2, -2), (sd * 5 + 3, 0), (sd * 5 - 4, 0), (sd * 5 - 2, -2)]), 'coat', 5)
    k = part(L, Q([(-7, -46), (6, -46), (10, -34), (12, -13), (-12, -13), (-10, -34)]), 'sky', 4); tone(L, k & (L.xx > x + 4), 6); tone(L, k & (L.xx < x - 6), 3); L.put(L.rect(x, y - 42, 1, 28) & k, 'sky', S(2))
    arm = {0: [(-7, -44), (-10, -34), (-2, -30)], 1: [(-7, -44), (-15, -46), (-9, -54)], 2: [(-7, -44), (-15, -54), (-14, -66)], 3: [(-7, -44), (-15, -54), (-19, -65)]}[pose]; part(L, L.line([(x + a, y + b) for a, b in arm], 5), 'sky', 4); a, b = arm[-1]; part(L, L.ell(x + a, y + b - 2, 2.4, 2.8), 'skin', 6); k = part(L, L.line([(x + 6, y - 44), (x + 9, y - 34), (x + 3, y - 29)], 5), 'sky', 5)
    k = part(L, L.ell(x - 1, y - 55, 7, 8), 'red', 4); tone(L, k & (L.xx > x + 1), 5); f = L.ell(x - 2.5, y - 54, 4.6, 5.6); L.put(f, 'skin', S(5)); tone(L, f & (L.xx > x - 2), 6); L.put(L.rect(x - 5, y - 55, 1, 1) | L.rect(x - 1, y - 55, 1, 1), 'void', S(1)); L.put(L.rect(x - 4, y - 51, 3, 1), 'red', S(2)); L.put(Q([(-3, -47), (1, -47), (0, -43)]), 'red', S(3)); return ink(L)
@cached
def saloon():   # their car on the verge, from the front, lamps on; middle x 240, tyres y 236
    L = Layer(); x, y = 240, 236; Q = lambda P_: L.poly([(x + a, y + b) for a, b in P_]); 
    for sd in (-1, 1): part(L, L.rect(x + sd * 30 - 5, y - 12, 11, 13), 'coat', 3)
    k = part(L, Q([(-26, -52), (26, -52), (34, -34), (-34, -34)]), 'jean', 3); q = Q([(-23, -49), (23, -49), (29, -35), (-29, -35)]); L.put(q, 'fog3', S(4)); L.put(q & ((L.xx + L.yy).astype(int) % 26 < 4), 'fog2', S(6)); k = part(L, Q([(-38, -34), (38, -34), (41, -24), (41, -8), (-41, -8), (-41, -24)]), 'jean', 4); tone(L, k & (L.yy < y - 31), 6); tone(L, k & (L.yy > y - 12), 2)
    part(L, L.rect(x - 22, y - 26, 45, 9), 'metal', 3); [L.put(L.rect(x - 21, y - 25 + 2 * i, 43, 1), 'metal', S(6)) for i in range(4)]; k = part(L, L.rect(x - 42, y - 12, 85, 4), 'metal', 5); tone(L, k & (L.yy < y - 11), 7)
    for sd in (-1, 1): part(L, L.ell(x + sd * 31, y - 22, 6, 6), 'metal', 6); L.put(L.ell(x + sd * 31, y - 22, 4.6, 4.6), 'glow', S(7), .98)
    return ink(L)
def c8_mute(t, T, c):   # he calls her name. She does not hear anything. She thinks he is only far away, and waves
    a, b = .5, 2.0; a2, b2 = 2.45, 3.3; u = t / T * 4.9; o = 0
    if a < u < b: o = (1, 2, 2, 1, 0, 1, 2, 2, 2, 1, 0, 0)[int((u - a) * 8) % 12]
    if a2 < u < b2: o = (1, 2, 2, 2, 2, 1, 1)[min(6, int((u - a2) * 8.5))]
    e_ = 'shut' if .2 < u < .3 or 3.62 < u < 3.72 else 'wide' if u > 2.1 else 'calm'; brow = 3 if u > a2 - .1 else 1 if u > a else 0; hold = u > 3.75
    wv = 0 if u < 1.3 else 1 if u < 2.5 else 2 + int((u - 2.5) * 3) % 2 if u < 4.3 else 0
    img = compose([(lay(St.away_woods), 6, 24, .62)]); img = St.fog(img, t, 1.5, 40, (84, 112, 132)); img = over(img, [(lay(saloon), 172, -40, .8)])
    img = over(img, [(red_box(), -204, 6, .9)]); img = bloom(img, 38, 96, 70, (255, 150, 90), .4)
    for sd in (-1, 1): img = bloom(img, 412 + sd * 31, 174, 52, (236, 226, 186), .75)
    img = over(img, [(wife(wv), 96, -30, .95)]); img = St.fog(img, t + 40, .8, 120, (104, 130, 146))
    img = over(img, [(man(o, e_, brow, int(o == 2)), -30, 0, .82)] + ([(throat(), -30, 0, .82)] if hold else []))
    for s0 in (.62, 1.3, 2.6, 3.0): img = puff(img, u - s0, 206, 142)
    return img
def puff(img, a, x, y):   # breath in the cold: the words come out, only not the sound
    if not 0 < a < 1.2: return img
    f = a / 1.2; d = np.zeros((H, W), np.float32)
    for i in range(3): d = np.maximum(d, np.clip(1.3 - np.hypot(XX - x - (14 + 13 * i) * f - 4 * i, (YY - y + (5 + 5 * i) * f) * 1.4) / (3 + 9 * f), 0, 1))
    d = np.floor(d * 3 + BAYER * .8) / 3 * .5 * (1 - f); return (img + (np.array((186, 204, 208)) - img) * d[..., None]).astype(np.uint8)

# ------------------------------------------------------------------ c7_coin: from behind, on tiptoe, one coin
SLOT = (278, 84)
@lru_cache(None)
def bare_slot():   # pbox's coin plate as it was before: nothing in it
    q = Bx.inside('then', 1)[4][0]; L = Layer(); k = L.ell(278, 84, 5, 7); L.put(k, 'metal', S(5)); L.put(L.rect(Bx.PX + 20, 77, 3, 18), 'void', S(0)); return L
@cached
def e_behind():   # the yellow hood and her shoulders from behind; top of the hood y 146
    L = Layer(); x = 204; k = part(L, shape(L, [(x - 30, 236), (x - 58, 246), (x - 76, 268), (x - 84, 330), (x + 84, 330), (x + 76, 268), (x + 58, 246), (x + 30, 236)]), 'glow', 3); tone(L, k & (L.xx > x + 22), 4); tone(L, k & (L.xx < x - 36), 2)
    k = part(L, shape(L, [(x - 34, 250), (x - 52, 232), (x - 57, 204), (x - 51, 174), (x - 32, 153), (x - 4, 145), (x + 24, 149), (x + 46, 168), (x + 56, 198), (x + 54, 228), (x + 36, 250), (x, 257)]), 'glow', 3)
    tone(L, k & shape(L, [(x + 2, 144), (x + 30, 150), (x + 50, 172), (x + 60, 206), (x + 52, 240), (x + 36, 252), (x + 42, 216), (x + 34, 180), (x + 16, 160)]), 4); tone(L, k & shape(L, [(x - 14, 147), (x + 20, 149), (x + 40, 166), (x + 48, 186), (x + 30, 172), (x + 8, 160)]), 5); tone(L, k & shape(L, [(x - 64, 180), (x - 44, 186), (x - 42, 226), (x - 26, 250), (x - 60, 252)]), 2)
    a = strand(L, [(x - 2, 145), (x + 3, 176), (x + 2, 214), (x - 1, 256)]); step(L, k & a, -2); step(L, k & sh(a, 1, 0), 1); [step(L, k & sh(a, d, 0) & (L.yy.astype(int) % 4 < 2), -1) for d in (-3, 4)]   # the seam down the middle
    for p, w_ in (([(x - 34, 170), (x - 28, 196), (x - 34, 226)], 7), ([(x + 26, 176), (x + 32, 202), (x + 26, 232)], 7), ([(x - 40, 240), (x - 14, 246), (x + 4, 243)], 6), ([(x + 40, 236), (x + 20, 244), (x + 4, 243)], 6)): step(L, k & lock(L, p, w_, 0, .3), -1); step(L, k & lock(L, [(u + 5, v + 1) for u, v in p], w_ * .6, 0, .3), 1)
    r = np.random.default_rng(6)
    for _ in range(46): u, v = r.integers(x - 54, x + 56), r.integers(150, 262); q = L.rect(u, v, 1, 2) & (L.m == MATS['glow']); L.put(q, 'white', S(7)); step(L, sh(q, 0, 2) & (L.m == MATS['glow']), -1)   # rain still on it
    return L
@lru_cache(None)
@cached
def e_ear():   # the receiver against the side of her hood, her left hand round it, the cord up to the phone's foot
    L = Layer(); E, M = (146, 184), (164, 256); a = strand(L, [(160, 262), (178, 268), (206, 240), (222, 200)]); sleeve(L, [(116, 340, 34), (104, 290, 27), (118, 244, 18)], n=2); palm(L, E, M, .5, (118, 240), 1, .8, 5.); handset(L, E, M, 1, .85); grip(L, E, M, .5, 1, .85, 5.); return L
@lru_cache(None)
@cached
def cord_():
    L = Layer(); a = strand(L, [(162, 262), (140, 262), (150, 214), (186, 205), (216, 190)]); L.put(grow(a), 'void', S(1)); L.put(a, 'metal', S(4)); return L
@lru_cache(None)
@cached
def e_reach(coin):   # her right arm stretched up as far as it goes; the finger tips are at SLOT
    L = Layer(); x, y = SLOT; x += 4; sleeve(L, [(250, 330, 30), (276, 262, 25), (296, 178, 17)], n=3); tube(L, [(300, 170, 9), (300, 146, 10.5), (297, 128, 12)], 'skin', 5, 1.3)
    tube(L, [(292, 134, 5.4), (281, 118, 5), (x - 1, y + 13, 4.6)], 'skin', 5, 1.4)   # thumb
    if coin: L.put(L.ell(x - 3, y + 1, 5, 7), 'void', S(2)); L.put(L.ell(x - 3, y + 1, 4, 6), 'wood', S(6)); L.put(L.rect(x - 1, y - 3, 1, 6), 'wood', S(7))
    for i, (a, b, r_) in enumerate((((307, 118), (302, 108), 5.2), ((302, 113), (296, 103), 5.4), ((296, 110), (289, 101), 5.4))): k = tube(L, [(*a, r_), ((a[0] + b[0]) / 2 - 1, (a[1] + b[1]) / 2 - 3, r_), (*b, r_ * .92)], 'skin', 5, 1.5); step(L, k & L.line([(a[0] - 6, a[1] - 5), (a[0] + 3, a[1] - 7)], 1), -1)
    k = tube(L, [(290, 118, 5.4), (285, 104, 5), (x + 2, y + 9, 4.4)], 'skin', 6, 1.2); step(L, k & L.line([(281, 106), (289, 102)], 1), -1); L.put(L.ell(x + 1.5, y + 7, 2.2, 2.6) & k, 'skin', S(7)); return L
def c7_coin(t, T, c):   # one coin. She pushes, it sticks; she pushes once more, politely, and leaves it
    u = t / T * 4.6; up_ = at(u, .15, .7); in_ = at(u, 1.25, .25); push = max(0, np.sin((u - 1.6) * 9)) * (1.6 < u < 2.3) + max(0, np.sin((u - 2.75) * 7)) * (2.75 < u < 3.2); away = at(u, 3.45, .7); toes = round(16 * (1 - up_)) + int(np.sin(u * 5.2) > .75) * (u < 3.3) + round(9 * at(u, 3.4, .5))
    stuck = in_ >= 1; hx, hy = (round(-2 * push) + 4 * (1 - in_)), round(24 * (1 - up_)) + round(3 * (1 - in_)) + round(200 * away)
    parts = [] if stuck else [(bare_slot(), 0, 0)]; img = Bx.inside_pic(t, 'then', 1., 1, None, 0., 0, 'rain', parts); li = .93 + lamp(250, -10, 300, .10)
    img = over(img, [(cord_(), 0, toes // 2, .9), (e_reach(not stuck), round(hx) + round(14 * away), hy, li), (lay(e_behind), 0, toes, li), (e_ear(), 0, toes, li)])
    g = .5 + .5 * np.sin(u * 3.1)
    if stuck and u > 3.5 and g > .3: St._px(img, np.array((280, 279, 281, 280, 280)), np.array((81, 81, 81, 80, 82)), (255, 246, 214), .8 * g)   # it catches the light
    return img
