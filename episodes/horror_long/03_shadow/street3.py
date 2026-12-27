# Scene 3, "Nobody": the first dark side street. Also the light, hands and street in perspective that petrol.py, chase.py and cold.py use.
# python3 film.py strip c3_feel out.png
from kit import *
import contextlib
COLD = np.array((.45, .78, 1.), np.float32)
@contextlib.contextmanager
def cold():   # lamps in this block shine blue-white instead of warm
    a = V.WARM, V.HAZE; V.WARM, V.HAZE = COLD, np.array((.55, .85, 1.), np.float32)
    try: yield
    finally: V.WARM, V.HAZE = a
tint = lambda img, col: V.to_srgb(V.to_lin(img) * np.array(col, np.float32))
def flat(L, amp=1.1): c = np.s_[PAD:-PAD, PAD:-PAD]; m, s = L.m[c], L.s[c]; return m, s, *V.normals(s, amp)   # a painted set, ready for lit()
def lit(F, lamps, night=.2, shade=None, cam=0, li=1., top=1.3):   # lamps [(x, y, rx, ry, strength)] on a set from flat(); shade = mask of what falls on it -> picture, light field (for figures)
    c = int(round(cam)); m, s, nx, ny = (q[:H, c:c + W] for q in F); l = np.zeros((H, W), np.float32)
    for x, y, rx, ry, a in lamps:
        if a > .01: l += a * np.clip(1.12 - np.hypot((XX - x) / rx, (YY - y) / ry), 0, 1) ** 1.2 * V.facing((nx, ny), x, y)
    d = l * (1 - .88 * (V.soft(shade, 1.4) if shade is not None and shade.dtype == bool else 0 if shade is None else shade)); q = np.clip(np.floor(s * (night * 2 + 1.05 * np.minimum(d, top)) * li * 8 + (BAYER - .5) * .3), 0, 7).astype(np.uint8); return RAMP[m, q], l
def fig(img, L, l, night=.2, k=.95, under=0.): return lay(img, L, np.clip(night * 1.9 + k * l, 0, 1.15), under)   # figures in the light of lit()
def mv(L, dx, dy): o = L.copy(); h, w = L.m.shape; dx, dy = np.clip(dx, 1 - w, w - 1), np.clip(dy, 1 - h, h - 1); o.m, o.s, o.e = (sh(q, int(round(dx)), int(round(dy))) for q in (L.m, L.s, L.e)); return o
def affine(L, deg=0., sx=1., sy=1., cx=240, cy=236):   # a figure's layer turned (degrees, anticlockwise) and stretched round one point, pixel by pixel
    a = np.radians(deg); c, s = np.cos(a), np.sin(a); u, v = L.xx - cx, L.yy - cy; x = np.round((u * c - v * s) / sx + cx + PAD).astype(int); y = np.round((u * s + v * c) / sy + cy + PAD).astype(int); h, w = L.m.shape; k = (x >= 0) & (x < w) & (y >= 0) & (y < h); o = Layer()
    for n in 'mse': getattr(o, n)[k] = getattr(L, n)[y[k], x[k]]
    return o
def near(img, r): return np.asarray(Image.fromarray(img).filter(ImageFilter.GaussianBlur(r)))   # out of focus
from PIL import ImageFilter
FIST = dict(t=[(6, 14, 12), (24, 30, 10.6), (44, 34, 9), (60, 24, 7)], i=[(46, 19, 9), (62, 24, 8.4), (68, 14, 8), (58, 8, 7)], m=[(50, 6, 9), (68, 8, 8.4), (73, -2, 8), (62, -6, 7)], r=[(46, -8, 9), (62, -9, 8.4), (66, -17, 8), (56, -20, 7)], p=[(38, -21, 8.4), (52, -26, 7.6), (55, -32, 7), (46, -34, 6)])
FM = lambda A, B_, k: {n: [tuple(np.array(a) * (1 - k) + np.array(b) * k) for a, b in zip(A[n], B_[n])] for n in 'imrpt'}   # fingers between two poses
SETS = dict(flat=wren.FLAT, pinch=wren.PINCH, fist=FIST)
@lru_cache(160)
def hand(a=0, s=.8, F=('flat', 'pinch', 0), arm=((-40, 0), (-90, 20), (-220, 60)), side=-1, at=(240, 135)):
    """Wren's hand big in the picture, wrist at `at` (move the layer with mv), fingers to a degrees; F = (from, to, 0..1); arm = where the sleeve runs, seen from the wrist; side -1 = right hand"""
    L = Layer(); x, y = at; wren._hand(L, (x, y), a, s, side, FM(SETS[F[0]], SETS[F[1]], F[2]), [(x + p, y + q, r * s) for (p, q), r in zip(arm, (28, 34, 42))], wren.CUFF, 85); return L
@lru_cache(20)
def muffled(a):   # his hand from below with the sleeve pulled over it: only the fingertips look out of the fur. Tips round (240, 100), a = degrees it is turned
    L = Layer(); c, z = np.cos(np.radians(a)), np.sin(np.radians(a)); P = lambda u, v, *r: (240 + v * c + u * z, 118 + u * c - v * z, *r)   # u down the arm, v to the right
    for v, u, r in ((-27, -14, 8), (-13, -24, 8.6), (3, -25, 8.6), (18, -17, 8.2)): wren.tube(L, [P(12, v * .9, r + 1), P(u * .4, v, r), P(u, v * .86, r - 1.6)], 'skin', 5, 2.1); q = L.ell(*P(u + 1, v * .84), 4, 3.4); wren.step(L, wren.grow(q) & ~q & (L.m == MATS['skin']), -1); L.put(q & (L.m == MATS['skin']), 'skin', .82)
    wren._sleeve(L, [P(10, 0, 36), P(56, 6, 38), P(110, 26, 38), P(230, 80, 46)], [P(6, -38), P(0, -20), P(-3, 0), P(0, 20), P(6, 36)], [([P(26, -26)[:2], P(40, -6)[:2], P(34, 14)[:2]], 9), ([P(58, 26)[:2], P(70, 6)[:2], P(62, -14)[:2]], 9), ([P(96, -10)[:2], P(104, 14)[:2], P(94, 34)[:2]], 10)], 61, 4, 4.8); return L
def dust(img, t, x, y, age, r=26, n=26, seed=0, col=(120, 140, 160), a=.5):   # a low puff that opens and settles
    if not 0 <= age < 1.4: return img
    q = np.random.default_rng(seed + 7); o = np.zeros((H, W), np.float32); g = 1 - (1 - min(1, age / .8)) ** 2
    for i in range(n): u, v, w = q.uniform(-1, 1), q.uniform(0, 1), q.uniform(3, 7); o = np.maximum(o, np.clip(1 - np.hypot((XX - x - u * r * (.4 + 1.3 * g)) / (w * (1 + g)), (YY - y + v * r * .5 * g * (1.3 - .7 * age)) / (w * .7 * (1 + g))), 0, 1))
    k = np.floor(o * (1 - age / 1.4) * 4 + BAYER * .9) / 4 * a; return (img * (1 - k[..., None]) + np.array(col) * k[..., None]).astype(np.uint8)
def motes(img, t, l, n=26, seed=3, col=(210, 200, 170), fall=3.):   # dust hanging in whatever light there is
    r = np.random.default_rng(seed); o = img.copy()
    for i in range(n):
        x, y, v, p = r.uniform(0, W), r.uniform(0, H), r.uniform(.5, 1.5), r.uniform(0, 9); X, Y = int((x + 9 * np.sin(t * .6 * v + p) + 3 * t * v) % W), int((y + fall * t * v) % H); k = min(.8, float(l[Y, X] if isinstance(l, np.ndarray) else l) * .8) * (.6 + .4 * np.sin(t * 2 + p)); o[Y, X] = o[Y, X] * (1 - k) + np.array(col) * k
    return o
# ---------------------------------------------------------------- sets
def wood_door(L, x, y, w, h, mat, seed):   # a house door seen close: boards, iron bands, frame
    k = L.rect(x - 10, y - h - 12, w + 20, h + 12); L.put(k, 'white', .36 + .04 * blobs(L.m.shape, seed, 7)); L.rim(k, -1, -1, .14, -.16); L.put(L.rect(x - 2, y - h - 2, w + 4, h + 2), 'void', .3); n = max(4, w // 26)
    for q in range(n): plank(L, x + q * w // n, y - h, (q + 1) * w // n - q * w // n, h, mat, .44, seed + q, vert=True)
    for q in (.16, .74): b = L.rect(x, y - h + h * q, w, 9); L.put(b, 'metal', .42 + .05 * blobs(L.m.shape, seed + 3, 5)); L.rim(b, 0, -1, .2, -.2); [L.put(L.ell(x + 8 + i * w / 5, y - h + h * q + 4, 1.8, 1.8), 'metal', .66) for i in range(5)]
def paint_window(L, x, y, w, h, seed):   # its glass painted black from the inside, in a hurry
    k = L.rect(x - 9, y - 9, w + 18, h + 18); L.put(k, 'wood2', .5 + .05 * streaks(L.m.shape, seed)); L.rim(k, -1, -1, .16, -.2); g = L.rect(x, y, w, h); L.put(g, 'void', .5); b = blobs(L.m.shape, seed, 16); u = (L.yy + 5 * np.sin(L.xx * .11 + seed) + 8 * b) % 13
    L.add(g & (u < 4), .28); L.add(g & (u < 1.5), .16); L.add(g & (streaks(L.m.shape, seed + 1, 14, 50, keep=.4) > .3), .14); L.put(g & (b > .93), 'jean', .5)   # strokes, and one place he missed
    for i in range(5): q = np.random.default_rng(seed + i); L.put(L.rect(x + q.integers(4, w - 4), y + h, 2, q.integers(8, 34)), 'void', .5)
    L.put(L.rect(x + w // 2 - 3, y, 6, h), 'wood2', .5); L.put(L.rect(x, y + h // 2 - 3, w, 6), 'wood2', .5); L.add(L.rect(x + w // 2 - 3, y, 1, h) | L.rect(x, y + h // 2 - 3, w, 1), .16); s = L.rect(x - 16, y + h + 9, w + 32, 9); L.put(s, 'white', .56); L.rim(s, 0, -1, .16, -.25)
def plaster(L, y1, mat='white', base=.44, seed=2):   # old wall with bricks showing through
    b, f = blobs(L.m.shape, seed, 44, 3), blobs(L.m.shape, seed + 1, 6, 2); k = L.yy < y1; L.put(k, mat, np.clip(base + .08 * b + .06 * f, 0, 1)); hole = k & (b + .4 * f > .82); r = (L.yy // 9).astype(int); e = (L.yy.astype(int) % 9 == 0) | ((L.xx.astype(int) + r % 2 * 10) % 20 == 0); L.put(hole, 'wood', np.where(e, .18, .42 + .08 * f)); L.add(hole & ~sh(hole, 1, 2), -.2); L.add(sh(hole, 1, 1) & k & ~hole, .1)
def handle(L, x, y):   # iron door handle, big
    k = L.rect(x - 7, y - 22, 14, 52); L.put(k, 'metal', .36); L.rim(k, -1, -1, .2, -.2); L.put(L.ell(x, y + 20, 3, 4), 'void', .3); k = L.line([(x, y), (x - 34, y + 1)], 8) | L.ell(x, y, 7, 7) | L.ell(x - 35, y + 2, 5, 5); L.put(k, 'metal', .60); L.rim(k, 0, -1, .24, -.26)
COL = 330   # doors stand this far apart in c3_collar
@cached
def _collars():
    L = Layer(W + 2 * COL + 60, H); plaster(L, 400, 'paper', .36, 6)
    for i, m in enumerate(('wood', 'roof', 'plum')): x = 40 + i * COL; wood_door(L, x, 330, 210, 430, m, 11 + i * 9); handle(L, x + 176, 96); paint_window(L, x + 254, -40, 70, 170, 5 + i)
    return L
@lru_cache(8)
def collars(): return flat(_collars())
def collar(L, x, y, deg, r, mat, tag=True, t=0.):   # a dog's collar over a handle: strap, buckle, brass tag. (x, y) = where it hangs, r = its size
    a = np.radians(deg); c = (x + np.sin(a) * r * 1.1, y + np.cos(a) * r * 1.1); u, v = L.xx - c[0], L.yy - c[1]; p, q = u * np.cos(a) - v * np.sin(a), u * np.sin(a) + v * np.cos(a); e = np.hypot(p / .78, q); k = (e < r * 1.12) & (np.hypot((p + 1) / .78, q + r * .05) > r * .82)
    L.put(k, mat, np.clip(.56 - .016 * p * 26 / r - .1 * (q > 0) * (e < r * .95), .1, .9)); L.add(k & (np.abs(e - r * .97) < .9) & ((np.degrees(np.arctan2(q, p)) % 14) < 8), .2); L.rim(k, -1, -1, .16, -.2)
    R = lambda s_, w: (c[0] + s_ * np.cos(a) + w * np.sin(a), c[1] - s_ * np.sin(a) + w * np.cos(a)); b = R(-r * .72, r * .1); L.put(L.rect(b[0] - r * .2, b[1] - r * .22, r * .4, r * .44) & ~L.rect(b[0] - r * .1, b[1] - r * .12, r * .2, r * .24), 'glow', .5)
    if tag: g = R(np.sin(t * 5) * 1.5, r * 1.35); k = L.ell(*g, r * .3, r * .3); L.put(k, 'glow', .56); L.rim(k, -1, -1, .3, -.25); L.put(L.ell(g[0], g[1] - r * .33, 2.4, 3), 'metal', .7)
HITS = {}
HITS['c3_street'] = [('step', .06), ('step', .13), ('step', .20), ('step', .27), ('step', .34), ('step', .42), ('step', .52), ('cloth', .60)]
def c3_street(t, T, c):   # out of the light, into the first side street; he stops with his hands on his knees
    d = 330.; T1 = .60 * T; u = min(1, t / T1); go_ = d * (1.6 * u - .6 * u * u) if u < 1 else d; x = 40 + go_ * .62; cam = 465 + go_ * .38; k = go_ / 11.5 / ZW % 8; end = B.knee(B.knee(B.PANT, 'n'), 'f'); r = B.run(k, 17); q = go(t, T1 - .12, T1 + .25)
    p = B.mix(r, end, q); p[B.I['lean']] += 1.5 * np.sin(t * 6) * q; hd = go(t, .80 * T, .90 * T); p = B.mix(p, B.add(B.STAND, lean=2 + np.sin(t * 5), nhx=2), hd)
    F = put_wren(Layer(), x, LINE + 2, B.key(1, p), 'scared' if u < 1 or hd > .5 else 'look', 1.); L0 = {1}
    sh_ = np.zeros((H, W), bool); f = max(0, 1 - (x - (lampx(cam)[1][1])) / 330); S.stamp(sh_, sil(B.key(1, p), 1, 1.45), x + 60 + 55 * u, KERB + 26); sh_ &= YY < KERB
    return street(cam, t, None, F, sh_ if f > .1 else None, on=lambda n: 1. if n == 1 else 0., night=.40)
HITS['c3_collar'] = [('collar', .02), ('tag', .10), ('collar', .43), ('collar', .76)]
def c3_collar(t, T, c):
    a, b = c.word(8, 3) - .1, c.word(8, 5) - .1; cam = COL * (go(t, a - .5, a + .75) + go(t, b - .1, b + 1.15)) + 4 * t; V.begin(); img, l = lit(collars(), [(150 - cam * .2, -10, 420, 330, .62)], .30, None, cam); L = Layer()
    for i, (r, m) in enumerate(((31, 'red'), (25, 'jean'), (15, 'plum'))): x = 40 + i * COL + 176 - 20 - cam; -70 < x < W + 70 and collar(L, x, 98, (9 * np.exp(-.5 * t) + 3) * np.sin(t * 2.6 + i * 2), r, m, t=t + i)
    k = seen(L); img = darken(img, sh(k, 7, 8), .55, 2.4); img = lay(img, L, .74 + .3 * np.minimum(l, 1)); hx = go(t, .05, .5) - go(t, a - .75, a - .25)
    if hx > 0: img = lay(img, mv(hand(8, .62, ('flat', 'pinch', .5 + .5 * round(4 * go(t, .3, .7)) / 4)), 104 - 240 - 190 * (1 - hx) - cam, 172 - 135 + 3 * np.sin(t * 2.1)), .80)
    return V.grade(motes(img, t, .5))
@cached
def _porch():
    L = Layer(); plaster(L, 216, 'white', .50, 12); wood_door(L, 14, 216, 74, 150, 'wood', 31); handle(L, 76, 146); paint_window(L, 396, 66, 60, 84, 9); f = L.yy >= 216; L.put(f, 'wood2', .42)
    for i in range(9): y = 216 + round(i * i * .75 + i * 1.6); L.put(L.rect(-PAD, y, 600, 60), 'wood2', np.clip(.40 + .02 * i + .07 * streaks(L.m.shape, 60 + i, 10, 60), 0, 1)); L.add(L.rect(-PAD, y, 600, 1), -.22); L.add(L.rect(-PAD, y + 1, 600, 1), .12)
    L.add(L.rect(-PAD, 206, 600, 10), -.12); b = L.rect(-PAD, -PAD, 600, PAD + 20); L.put(b, 'wood', .34 + .06 * streaks(L.m.shape, 5)); L.add(L.rect(-PAD, 19, 600, 1), -.3); L.add(L.rect(-PAD, 20, 600, 5), -.22); return L
@lru_cache(1)
def porch(): return flat(_porch())
def bulb(img, x, y, a, s=1., t=0., top=20):   # a bare bulb on its wire, burning a 0..1
    L = Layer(); L.put(L.line([(x, top), (x, y - 14 * s)], max(1, round(s))), 'void', .5); L.put(L.rect(x - 4 * s, y - 17 * s, 8 * s, 10 * s), 'metal', .5); k = L.ell(x, y, 7.5 * s, 8.5 * s) | L.rect(x - 4 * s, y - 9 * s, 8 * s, 6 * s); g = .3 + .6 * a; L.put(k, 'glow' if a > .05 else 'pale', g if a > .05 else .42, g if a > .05 else 0); img = lay(img, L, .8)
    return V.lamp(img, int(x), int(y), 60, .8 * a, max(1, int(4 * s)), t, cone=0, h=max(2, int(7 * s))) if a > .02 else img
HITS['c3_bulb'] = [('step', .06), ('step', .16), ('click', .26), ('buzz', .27)]
def c3_bulb(t, T, c):   # click: his shadow jumps onto the wall
    on = .26 * T; d = t - on; a = 0. if d < 0 else (1., .2, .9, 1.)[min(3, int(d * 14))] * (1 - .06 * (np.sin(t * 31) > .9)); sw = 5 * np.exp(-max(0, d) * .25) * np.sin(max(0, d) * 2.4); bx = 118 + sw; V.begin()
    w = B.walk(min(1, t / (on * .9)) * 7., 6); x = 142 + 46 * min(1, t / (on * .9)); p = w if d < 0 else B.mix(w, B.P(-5, 11, 17, -1, 3, (-8, 0, 0), (9, 0, 0), (8, 12), (17, -10), 4, open=1), go(d, 0, .13)); p = B.mix(p, B.P(-1, 1, -3, 1, -1, (-8, 0, 0), (9, 0, 0), (-4, 24), (20, 2), 1, open=1), go(d, .9, 1.7))
    la = 28 + 62 * go(d, .05, .2) - 38 * go(d, .9, 1.7) + 5 * np.sin(t * 1.3); M = lampshadow(front(1, round(la + 14), round(la * .5), 11, round(-3 * go(d, .9, 1.6)), 1., 1., -1), 330 - sw * 2.2, 262, 1.62) & (YY > 24) if d > 0 else None
    img, l = lit(porch(), [(bx, 64, 330, 250, 1.12 * a)], .27, M); img = bulb(img, bx, 62, a, 1., t); F = put_wren(Layer(), x, 250, B.key(1, p), 'look' if d < 0 or d > 1.2 else 'scared', 1.); img = fig(V.contact(img, x + 2, 251, 24, 5), F, np.minimum(l * .66, .62), .29); img = V.air(img, .16 * a * np.exp(-np.hypot(XX - bx, YY - 64) / 80)); return V.grade(motes(img, t, l * .7))
HITS['c3_spin'] = [('cloth', lambda T, c: c.on(10) + .16), ('cloth', lambda T, c: c.word(10, 3) + .1)]
def c3_spin(t, T, c):   # her voice is right beside his ear. He turns, turns again: nobody
    a, b = c.on(10) + .1, c.word(10, 3) + .05; tu = 16 - 33 * go(t, a, a + .22) + 31 * go(t, b, b + .2) - 24 * go(t, b + 1.1, b + 1.45); lk = 7 - 15 * go(t, a - .12, a + .02) + 15 * go(t, b - .1, b + .03) - 14 * go(t, b + .95, b + 1.05); V.begin(); x = 6 * t; fl = 1 - .05 * (np.sin(t * 29) > .9)
    M = lampshadow(front(1, 45, 40), 366 - tu * .8, 330, 1.95); img, l = lit(porch(), [(66, 34, 420, 330, 1.05 * fl)], .24, M); img = near(img, 1.6); img = bulb(img, 62 + 2 * np.sin(t * 2.4), 44, fl, 1.7, t, -30)
    L = fear(t, lk, .82, turn=tu, x=-26 + tu * .5, y=6, shut=b + .9); li = np.clip(1.10 - (XX - 90) / 640, .55, 1.08); img = lay(img, L, li); return V.grade(motes(img, t, .7, 30))
HITS['c3_unscrew'] = [('cloth', .04), ('squeak', .20), ('squeak', .36), ('squeak', .52), ('click', .64), ('tick', .74)]
def c3_unscrew(t, T, c):   # sleeve over his fingers, three turns, dark
    off = .64 * T; f = [i for i in (.20, .36, .52) if t / T >= i]; q = (t / T - f[-1]) / .16 if f else 0; tw = 0 if not f or t > off else 15 * (go(q, 0, .45) - go(q, .6, 1)); loose = len(f); a = 0. if t > off else 1. - (.55 * (np.sin(t * 47) > .4) if loose > 1 and q < .5 else 0); come = 1 - go(t, 0, .17 * T); V.begin(); x, y = 226, 116
    img, l = lit(porch(), [(x, y, 330, 260, 1.15 * a)], .33); img = near(img, 2.2); L = Layer(); k = L.rect(x - 90, -30, 180, 44); L.put(k, 'wood', .44 + .06 * streaks(L.m.shape, 3)); L.rim(k, 0, 1, -.1, .1); k = L.poly([(x - 30, 12), (x + 30, 12), (x + 22, 58), (x - 22, 58)]); L.put(k, 'metal', np.clip(.46 - (L.xx - x) * .006, .2, .8)); [L.add(k & (np.abs(L.yy - z) < 1), -.2) for z in (30, 40, 50)]
    z = min(loose, 3) * 2; k = L.rect(x - 13, 56, 26, 14 + z); L.put(k, 'glow', np.clip(.34 - (L.xx - x) * .012, .1, .7)); [L.add(k & (np.abs(L.yy - 60 - j * 5 - z) < 1), -.16) for j in range(3)]; Y = y + z; k = L.ell(x, Y, 34, 36) | L.poly([(x - 14, 68 + z), (x + 14, 68 + z), (x + 25, Y - 18), (x - 25, Y - 18)])
    L.put(k, 'glow' if a else 'pale', np.clip(.95 - np.hypot(L.xx - x, L.yy - Y) / 90, 0, 1) * (.55 + .45 * a) if a else np.clip(.34 + .3 * ((np.hypot(L.xx - x + 13, L.yy - Y + 13) < 7)), 0, 1), (.62 + .3 * a) if a else 0); L.put(L.line([(x - 9, Y - 20), (x - 6, Y + 2), (x, Y - 6), (x + 6, Y + 2), (x + 9, Y - 20)], 1), 'eye', .8 if a else .35, .9 * a if a else max(0, .8 - (t - off) * 1.1)); img = lay(img, L, .55 + .4 * a)
    if a: img = V.lamp(img, x, Y, 60, .7 * a, 16, t, cone=0, h=26)
    dn = go(t, off + .5, T); h = muffled(round(tw / 3) * 3 * 1.4); img = lay(img, mv(h, x - 240 + 60 * come + 30 * dn, Y + 40 - 118 + 170 * come + 70 * dn), np.clip(.45 + .75 * a * np.clip(1.25 - np.hypot(XX - x, YY - Y) / 210, 0, 1), 0, 1.1) if a else .62); return V.grade(motes(img, t, .5 * a + .2))
# ---------------------------------------------------------------- somebody is there
@lru_cache(1)
def _night_street(): return near(tint(street(150, 0., on=lambda n: .45 if n == 1 else 0., night=.42), (.85, 1., 1.15)), 2.6)
def sleeve_field(cx, cy, press, pull=0.):   # height of a sleeve nobody can see: it hangs from a shoulder above the picture to a ribbed cuff, dented by the fingers that hold it at (cx, cy)
    y = YY - cy; ax = cx + 30 - y * .30 + pull + 2 * np.sin(y * .05); w = 39 - (y - 70) * .10 - press * 7 * np.exp(-(y / 26) ** 2); u = (XX - ax) / w; h = 30 * np.sqrt(np.clip(1 - u * u, 0, 1)); end = 88 + 6 * np.sqrt(np.clip(1 - u * u, 0, 1)); ins = np.clip((1 - np.abs(u)) * w / 2, 0, 1) * (y < end)
    cuff_ = np.clip((y - 68) / 2, 0, 1); h += cuff_ * (4 + 2.2 * np.sin((XX - ax) * 1.05))
    for x0, y0, a, n, f in ((24, -24, 62, 88, 1.), (30, -14, 38, 62, .8), (34, 0, -4, 44, .9), (32, 12, -40, 52, 1.), (22, 20, -66, 60, .9), (28, -20, 82, 110, .7), (14, 18, -92, 52, .6)):   # folds pulled tight from where the fingers press
        c, z = np.cos(np.radians(a)), -np.sin(np.radians(a)); p, q = (XX - cx - x0 - pull) * c + (y - y0) * z, -(XX - cx - x0 - pull) * z + (y - y0) * c; q = q + 3.5 * np.sin(p * .06 + a); h += press * f * 9 * np.exp(-(q / (2.6 + p.clip(0) * .035)) ** 2) * np.clip(p / 6, 0, 1) * np.clip((n - p) / n, 0, 1) ** .7
    for x0, y0 in ((20, -26), (28, -12), (28, 4), (20, 18), (-4, -20)): h -= press * 14 * np.exp(-(((XX - cx - x0) / 12) ** 2 + ((y - y0) / 7) ** 2))
    h += 1.6 * np.sin(y * .13 + XX * .06) * (1 - press * .5); return h, ins, u
def unseen(img, h, ins, u, r, k, R, t, col=(178, 214, 245)):   # the air bends round it and moonlight catches its edges; k = strength, R = how far from the hand it shows
    a = k * ins * np.clip(1.35 - r / R, 0, 1); gy, gx = np.gradient(h); q = np.clip(np.round(YY - gy * 7 * k), 0, H - 1).astype(int), np.clip(np.round(XX - gx * 7 * k), 0, W - 1).astype(int); o = img[q].astype(np.float32); li = (-gx * .6 - gy * .8); weave = .05 * ((XX + YY) % 4 < 2) + .04 * ((XX - YY) % 4 < 2)
    v = np.clip(.10 + weave + .34 * np.clip(li, 0, 2.2) + .34 * np.clip((np.abs(u) - .86) / .14, 0, 1), 0, 1); lo = np.clip(-li * .42, 0, .7); g = np.floor(np.clip(v * a, 0, 1) * 9 + BAYER * .9) / 9
    o = img + (o - img) * np.clip(a * 1.5, 0, 1)[..., None]; o = o * (1 - (lo * a)[..., None]); return np.clip(o + (np.array(col) - o) * g[..., None], 0, 255).astype(np.uint8)
HITS['c3_feel'] = [('step', .07), ('step', .16), ('cloth', lambda T, c: c.on(11) - 1.15), ('grip', lambda T, c: c.on(11) - .3), ('rip', lambda T, c: T - .95), ('run', lambda T, c: T - .6)]
def c3_feel(t, T, c):   # his hand goes out into nothing, and stops
    cut_, hit, grip = 1.95, c.on(11) - 1.15, c.on(11) - .3; away = T - .95
    if t < cut_:   # him, whole, in front of nobody
        V.begin(); q = go(t, .2, 1.8); k = 3.6 * min(1, t / 1.5); x = 168 + 24 * k / 3.6; p = B.mix(B.walk(k, 4), B.P(1, 2, 5, 3, 0, (-9, 0, 0), (9, 0, 0), (-4, 24), (25, -2), 1, open=1), q); img, l = lit(porch(), [(560, -40, 640, 330, .40)], .30); img = tint(img, (.82, 1., 1.22)); F = put_wren(Layer(), x, 250, B.key(1, p), 'scared', 1.); return V.grade(motes(fig(V.contact(img, x + 2, 251, 24, 5), F, l * 0 + .45, .33), t, .4))
    img = _night_street().copy(); V.begin(); hx = 96 + 132 * go(t, cut_ - .5, hit) ** .8 - 5 * np.exp(-max(0, t - hit) * 9) * (t > hit) + 7 * go(t, grip, grip + .3); hx += 1.4 * np.sin(t * 2.3); hy = 138 + 2 * np.sin(t * 1.7); pr = go(t, hit, hit + .12) * .45 + .55 * go(t, grip, grip + .35); g = go(t, away, away + .22); pull = 260 * go(t, away + .05, away + .40) ** 2
    if t > hit - .05: h, ins, u = sleeve_field(hx + 62, hy, pr * (1 - .6 * g), pull); img = unseen(img, h, ins, u, np.hypot(XX - hx - 92 - pull, (YY - hy) * .8), min(1, .35 + pr) * (1 - .5 * g) * (.92 + .08 * np.sin(t * 2.6)), 24 + 92 * pr, t)
    cu = round(6 * (.10 + .75 * pr) * (1 - .8 * g)) / 6; hd = hand(round(4 * np.sin(t * .9) + 6 * g), .86, ('flat', 'pinch', cu), ((-34, 6), (-90, 26), (-250, 100))); D_ = mv(hd, hx - 240 + 26 * g * np.exp(-(t - away) * 3), hy - 135); img = darken(img, sh(seen(D_), 5, 6) & (XX > hx + 30), .34 * pr * (1 - g), 2.); img = lay(img, D_, np.clip(.84 - (XX - 300) / 900, .7, .92)); return V.grade(motes(img, t, .45, 34, col=(180, 205, 230)))
# ---------------------------------------------------------------- prints in the dust
def _foot(u, v, side):   # bare left foot, u across (big toe towards +), v along, in cm -> depth 0..1
    u = u * side; e = lambda x, y, a, b: np.clip(1.35 - np.hypot((u - x) / a, (v - y) / b), 0, .35) / .35; o = np.maximum(e(0, -8, 3.1, 3.9), e(1, 5, 4.6, 3.8)); o = np.maximum(o, e(-1.7, -1.5, 2., 5.5) * .75)
    for x, y, r in ((3.4, 12, 1.9), (.6, 12.6, 1.35), (-1.6, 11.8, 1.25), (-3.4, 10.4, 1.15), (-4.9, 8.6, 1.1)): o = np.maximum(o, e(x, y, r, r * 1.2))
    return o
def _boot(u, v, side):   # a small, chunky boot sole with bars
    u = u * side; w = 4.6 + .9 * np.exp(-((v - 6) / 5.) ** 2) - 1.1 * np.exp(-((v + 2) / 3.) ** 2); d = np.minimum(w - np.abs(u - .5 * np.exp(-((v - 6) / 5.) ** 2)), 13 - np.abs(v)); k = np.clip(d * 1.2, 0, 1); k[np.hypot(u / 1.0, (np.abs(v) - 8.) / 1.05) > 5.2] *= (np.abs(v) < 8)[np.hypot(u / 1.0, (np.abs(v) - 8.) / 1.05) > 5.2]; bars = ((v + .16 * np.abs(u) * 2) % 3.2 < 1.5) & (d > .9) & ~((np.abs(v + 2) < 2.2)); return k * np.where(bars, .35, 1.)
GH = -46.   # horizon row of the ground seen from above
def _gmap(cx, cz, f): z = 27000. / (YY - GH); return (XX - 240) * z / f + cx, z - 85 + cz   # centimetres
BZ = 34.   # how far away the two boots stand
PATH = [(-26 + 11 * i + (7 if i % 2 else -7), 46 + 27 * i, 1 if i % 2 else -1) for i in range(9)]
@lru_cache(1)
def _dirt(): return blobs((700, 1200), 31, 40, 3), blobs((700, 1200), 32, 7, 2)
HITS['c3_prints'] = [('print', .04 + .055 * i) for i in range(9)] + [('chime', .72)]
def c3_prints(t, T, c):   # bare prints run off with nobody in them; beside them two small boots that stay
    q = go(t, .56 * T, .78 * T); cx, cz, f = 8 + 22 * q, (56 + 7 * t) * (1 - q) + 5 * q, 200 + 70 * q; X, Z = _gmap(cx, cz, f); big, fine = _dirt(); i, j = np.clip(Z * 1.6 + 200, 0, 699).astype(int), np.clip(X * 1.6 + 500, 0, 1199).astype(int); fa = np.clip((YY + 30) / 170, 0, 1); h = 1.1 * big[i, j] + .30 * fine[i, j] * fa; s = .50 + .06 * big[i, j] + .04 * fine[i, j] * fa
    st = (np.abs((X + 40 * (np.floor(Z / 62) % 2)) % 80 - 40) > 38.8) | (np.abs(Z % 62 - 31) > 30); s = s - .10 * V.soft(st, 1.)   # joints of the flagstones under the dust
    n = (t / T - .04) / .055; img_d = None
    for a, (x, y, sd) in enumerate(PATH):
        k = np.clip((n - a) * 3, 0, 1)
        if k > 0: an = .22; u, v = X - x, Z - y; m = np.hypot(u, v) < 17; d = np.zeros_like(h); d[m] = _foot((u * np.cos(an) - v * np.sin(an))[m], (u * np.sin(an) + v * np.cos(an))[m], sd); h -= 3.4 * k * d; s -= .20 * k * d; e = np.clip(np.hypot(u / 7.5, v / 15), 0, 2); h += .9 * k * np.exp(-((e - 1) / .14) ** 2)
    for x, sd in ((40, -1), (55, 1)): an = .10 * sd; u, v = X - x, Z - BZ; m = np.hypot(u, v) < 17; d = np.zeros_like(h); d[m] = _boot((u * np.cos(an) - v * np.sin(an))[m], (u * np.sin(an) + v * np.cos(an))[m], sd); h -= 4.2 * d; s -= .23 * d
    gy, gx = np.gradient(h); V.begin(); lp = np.clip(1.25 - np.hypot((XX - 240) / 330, (YY - 130) / 215), .25, 1); v = np.clip(s * (.62 + .42 * lp) + np.clip((-gx * .7 + gy * .75) * .17, -.24, .30), .04, .95); img = tint(RAMP[MATS['white'], np.clip(np.floor(v * 8 + (BAYER - .5) * .5), 0, 7).astype(np.uint8)], (.62, .82, 1.12))
    for a, (x, y, sd) in enumerate(PATH):   # a breath of dust from every new one
        if 0 < (n - a) * .055 * T < .7: zz = y + 85 - cz; px, py = 240 + (x - cx) * f / zz, GH + 27000 / zz; img = dust(img, t, px, py, (n - a) * .055 * T * 1.6, 2600 / zz, 14, a, (150, 172, 190), .45)
    P_ = lambda x, y: (240 + (x - cx) * f / (y + 85 - cz), GH + 27000 / (y + 85 - cz)); L = Layer(); fl = np.sin(t * 3.1) * .8; pts = [(33, BZ - 6), (37, BZ - 3), (42, BZ - 5), (46, BZ), (43, BZ + 5 + fl * .3), (47, BZ + 9 + fl), (52, BZ + 7 + fl * 1.6), (56, BZ + 11 + 2 * fl)]; q_ = [P_(*p) for p in wren.crv(pts, False)]; k = L.line(q_, 3); L.put(sh(k, 2, 2), 'void', .4); L.put(k, 'glow', .55); L.put(k & ~sh(k, 0, 1), 'glow', .78); img = lay(img, L, 1.); return V.grade(img)
# ---------------------------------------------------------------- a street seen down its whole length
PM, LF, LHY, HALF = 45., 300., 112, 3.   # painted px a metre, lens, horizon row, half its width (m)
@cached
def _strip(seed):   # one row of house fronts, 1440 px = 32 m round, a door every 160 px
    L = Layer(1440, 260); r = np.random.default_rng(seed); big, fine = blobs(L.m.shape, seed, 40, 3), blobs(L.m.shape, seed + 1, 5, 2)
    for i in range(9):
        x = i * 160; k = L.rect(x, -PAD, 160, KERB + PAD); L.put(k, ('white', 'pale', 'paper', 'wood2', 'plum')[(i * 3 + seed) % 5], np.clip((.46, .50, .38, .48, .5)[(i * 3 + seed) % 5] + .08 * big + .05 * fine, 0, 1)); hole = k & (big + .5 * fine > .8); L.put(hole, 'wood', np.where(L.yy.astype(int) % 6 == 0, .18, .36)); L.add(L.rect(x, -PAD, 2, 300) & k, -.24); q = L.rect(x, KERB - 22, 160, 22); L.put(q, 'white', .34 + .06 * fine); L.add(L.rect(x, KERB - 22, 160, 1), .16)
        town_window(L, r, x + 88, 80, 40, 58, i * 7 + seed); town_window(L, r, x + 88, -14, 36, 48, i * 5 + seed); town_window(L, r, x + 26, -14, 36, 48, i * 3 + seed); town_door(L, r, x + 24, KERB, 42, 96, i + seed); L.put(L.rect(x + 150, -PAD, 4, KERB + PAD), 'metal', .36)
    return L
from town import _window as town_window, _door as town_door
@lru_cache(4)
def strip(seed): return flat(_strip(seed))
@lru_cache(1)
def _eaves(): r = np.random.default_rng(4); return [r.uniform(3.5, 4.9, 9) for _ in 'ab']
def lane(cz=0., doors=None, lamps=(), night=.34, haze=(46, 74, 100), t=0., cx=0., pitch=0, sky=1.):
    """down the middle of a street. cz = metres walked; doors(side 0/1, i) -> how far door i stands open 0..1; lamps [(z metres from us, x metres, height, strength)]; pitch = rows the horizon moves down. -> picture, light field, z of every ground row"""
    hy = LHY + pitch; img = np.zeros((H, W, 3), np.float32); f = np.clip((YY + 40) / (hy + 40), 0, 1)[..., None]; img[:] = (np.array((11, 20, 38)) * (1 - f) + np.array((44, 70, 98)) * f) * sky; cl = blobs((H, W), 9, 70, 3); img *= (1 + .16 * np.floor(cl * 4 + BAYER) / 4)[..., None]; r = np.random.default_rng(8)
    for _ in range(46): x, y = int(r.integers(0, W)), int(r.integers(0, max(8, hy - 10))); img[y, x] = np.array((150, 175, 200)) * r.uniform(.4, 1) * sky
    out = img.astype(np.uint8); lf = np.zeros((H, W), np.float32); u = XX - 240 + .5
    def light(X, Y, Z):   # lamps on a point of the world (metres)
        l = np.zeros_like(Z)
        for z, x, h, a in lamps: l += a * np.clip(1.15 - np.sqrt(((Z - z) / 5.) ** 2 + ((X - x) / 4.5) ** 2 + ((Y - h) / 4.2) ** 2), 0, 1) ** 1.2
        return l
    for sd, seed in ((0, 3), (1, 8)):
        m, s, nx, ny = strip(seed); k = u < 0 if sd == 0 else u >= 0; hw = HALF + (cx if sd == 0 else -cx); z = hw * LF / np.maximum(np.abs(u), 1.); yM = 1.6 - (YY - hy) * z / LF; x = (z + cz + sd * 1.7) * PM; col = np.floor(x).astype(int); hi = _eaves()[sd][(col // 160) % 9]; k = k & (yM > 0) & (yM < hi) & (z < 60)
        if doors:
            m, s = m.copy(), s.copy()
            for i in range(9):
                o = doors(sd, i)
                if o > .02: a = i * 160 + 24; w = max(3, round(42 * (1 - .88 * o))); q = np.s_[KERB - 96:KERB - 4]; src = a + (np.arange(w) * 42 // w); M, S_ = m[q, src].copy() if False else m[KERB - 96:KERB - 4][:, src].copy(), s[KERB - 96:KERB - 4][:, src].copy(); m[q[0] if isinstance(q, tuple) else q, a:a + 42] = MATS['void']; s[q, a:a + 42] = .22; m[q, a:a + w] = M; s[q, a:a + w] = S_ * (1 - .35 * o)
        c_ = col[k] % 1440; r_ = np.clip((KERB - yM[k] * PM).astype(int), 0, H - 11); Z = z[k]; l = light(np.full_like(Z, -HALF if sd == 0 else HALF), yM[k], Z); v = s[r_, c_] * (night * 2 + 1.05 * np.minimum(l, 1.3)); g = np.clip(1 - .35 * np.exp(-yM[k] * 3), 0, 1); q = np.clip(np.floor(v * g * 8 + (BAYER[k] - .5) * .3), 0, 7).astype(np.uint8); fg = np.clip((Z - 7) / 40, 0, .82)[:, None]; out[k] = RAMP[m[r_, c_], q] * (1 - fg) + np.array(haze) * fg; lf[k] = l
        e = k & ~np.roll(k, 1, 0) & (YY > 1); out[e] = (out[e] * .4).astype(np.uint8)
    d = np.maximum(YY - hy, .5); z = 1.6 * LF / d; X = (XX - 240) * z / LF + cx; gk = (YY > hy) & (X < HALF) & (X > -HALF) & (z < 60); Z = z[gk]; X_ = X[gk]; v = (Z + cz) * 5.; row = np.floor(v); uu = X_ * 5.2 + .5 * (row % 2); cc = np.floor(uu); h_ = np.modf(np.abs(np.sin(cc * 12.9898 + row * 78.233) * 43758.5453))[0]; fa, fb = uu - cc, v - row; e = np.minimum(np.minimum(fa, 1 - fa), np.minimum(fb, 1 - fb)); aa = np.clip(Z / 9, 0, 1); s = np.where(e < .09, .12 + .22 * aa, .40 + .16 * (h_ - .5) * (1 - aa * .6)); wet = np.clip((np.sin(X_ * 2.1 + .4 * v) + np.sin(X_ * .9 - v * .21) - .5) * 1.2, 0, 1); l = light(X_, 0 * Z, Z); q = np.clip(np.floor(s * (night * 1.9 + 1.3 * np.minimum(l, 1.3)) * 8 + (BAYER[gk] - .5) * .3), 0, 7).astype(np.uint8); fg = np.clip((Z - 7) / 40, 0, .82)[:, None]; g = RAMP[MATS['road'], q] * (1 - fg) + np.array(haze) * fg; g += (np.array(haze) * .34)[None] * (wet * np.clip(Z / 9, .25, 1))[:, None]; out[gk] = np.clip(g, 0, 255); lf[gk] = l
    for z, x, h, a in sorted(lamps, reverse=True):
        if z > .6: X, Y = 240 + (x - cx) * LF / z, hy - (h - 1.6) * LF / z; q = max(1, 34 / z); L = Layer(); L.put(L.rect(X - q * .4, Y - q * 1.6, q * .8, q * .9), 'metal', .4); L.put(L.rect(X - q * .5, Y - q * .7, q, q * 1.5), 'glow' if a > .1 else 'pale', .8 if a > .1 else .3, .9 * (a > .1)); out = lay(out, L, .6); out = V.lamp(out, int(X), int(Y), 60, .55 * a, max(1, int(q * .5)), t, cone=0, h=max(2, int(q)))
    return out, lf
at = lambda x, z, cx=0., pitch=0: (240 + (x - cx) * LF / z, LHY + pitch + 1.6 * LF / z, LF / z / 122 * 1.52)   # a spot on that street -> screen x, y and Wren's size there
@cached
def _bigdoor():
    L = Layer(); plaster(L, 226, 'pale', .46, 21); wood_door(L, 150, 226, 128, 196, 'wood2', 41); handle(L, 256, 128); paint_window(L, 336, 56, 84, 100, 13); f = L.yy >= 226; L.put(f, 'white', np.clip(.36 + .07 * blobs(L.m.shape, 8, 9), 0, 1)); L.add(L.rect(-PAD, 226, 600, 2), .2); L.add(L.rect(-PAD, 218, 600, 8), -.14); return L
@lru_cache(1)
def bigdoor(): return flat(_bigdoor())
SLAM = [(0, 3, .30), (1, 3, .335), (0, 4, .372), (1, 4, .40), (0, 5, .43), (1, 5, .45), (0, 6, .472), (1, 6, .49), (0, 7, .505), (1, 7, .52), (0, 8, .535), (1, 8, .548)]   # (side, door, share of T): down the whole street
HITS['c3_doors'] = [('creak', .03), ('door', .115)] + [('door', x) for _, _, x in SLAM] + [('door', .72), ('door', .86)]
def c3_doors(t, T, c):   # one door shuts by itself. Then another. Then the whole street
    A_, B_ = .19 * T, .60 * T; V.begin()
    if t < A_:
        d = .115 * T; o = 1 - .30 * go(t, .02 * T, .08 * T) - .70 * np.clip((t - .08 * T) / (d - .08 * T), 0, 1) ** 2; m, s, nx, ny = bigdoor(); m, s = m.copy(), s.copy(); w = max(4, round(128 * (1 - .86 * o))); src = 150 + np.arange(w) * 128 // w; M, S_ = m[30:226][:, src].copy(), s[30:226][:, src].copy()
        if o > .01: m[30:226, 150:278] = MATS['void']; s[30:226, 150:278] = .30; m[30:226, 150:150 + w] = M; s[30:226, 150:150 + w] = S_ * (1 - .3 * o)
        img, l = lit((m, s, nx, ny), [(420, -30, 520, 330, .42)], .33); img = tint(img, (.84, 1., 1.2)); a = t - d; L = Layer(); collar(L, 150 + (106 - 16) * w / 128, 130, 26 * np.exp(-max(0, a) * 2.2) * np.sin(a * 11) if a > 0 else -10 * (1 - o), 12, 'red', t=t); img = lay(img, L, .8); img = dust(img, t, 214, 226, a, 74, 26, 1, (120, 146, 170), .5) if a > 0 else img; return V.grade(motes(img, t, .4))
    op = {(a, b): 1 - np.clip((t / T - x + .016) / .016, 0, 1) ** 2 for a, b, x in SLAM}; last = max([x for _, _, x in SLAM if x <= t / T] + [0]); jolt = np.exp(-(t / T - last) * T * 7) if last else 0
    if t < B_:
        q = go(t, A_, B_); cz = 8.4 + .8 * q; img, l = lane(cz, lambda sd, i: op.get((sd, i), 0.), night=.42, t=t); n = sum(x <= t / T for *_, x in SLAM); d = 1 if n % 2 else -1; p = B.mix(B.STAND, B.P(-3, 6, 9, 0, 1, (-8, 0, 0), (9, 0, 0), (2, 20), (10, 18), 3), min(1, .35 + jolt * .8)) if n else B.add(B.STAND, lean=np.sin(t * 2))
        x, y, z = at(-.1, 3.9); F = put_wren(Layer(), x, y, B.key(d, p), 'scared', round(z, 2)); img = fig(V.contact(img, x, y, 22, 5), F, l * 0 + .48, .36)
        for a, b, w in SLAM:   # the bang shakes dust out of the frame
            g = (t / T - w) * T; zz = (b * 160 + 45) / PM - cz - a * 1.7
            if 0 < g < .9 and 1.2 < zz: X, Y = 240 + (-1 if a == 0 else 1) * HALF * LF / zz, LHY + 1.6 * LF / zz; img = dust(img, t, X, Y - 40 / zz, g * 1.5, 90 / zz, 10, a + b, (120, 146, 170), .5)
        return V.grade(motes(img, t, .4))
    img, l = lane(9.2, None, night=.38, t=t); img = near(img, 1.5); g = [t - x * T for x in (.72, .86)]; j = max([np.exp(-q * 6) for q in g if q > 0] + [0]); lk = -7 * go(t, .72 * T, .72 * T + .1) + 14 * go(t, .86 * T, .86 * T + .1); L = fear(t, lk, .48, turn=-9 * go(t, .72 * T + .05, .72 * T + .3) + 17 * go(t, .86 * T + .05, .86 * T + .3), y=5 + 4 * j, shut=.78 * T); return V.grade(motes(lay(img, L, np.clip(.72 + (240 - XX) / 1100, .55, .9)), t, .4))
