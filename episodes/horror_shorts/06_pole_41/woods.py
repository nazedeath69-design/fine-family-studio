import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# The woods of Part 3: walk (pole 38), prints, search (39), follow (40), gone (the drained hollow, 40 and 42), feet. All painted for 270x480; she comes out of the film through film_art, Wren out of the cast, drawn anew at our size.
import hashlib, inspect, pickle, tempfile
from functools import lru_cache
import wren, face as F, box as B
from wren import S, crv, ease, grow, tone, step
import film_art
from film_art import art
# shares of T
PSHOE, PBARE = .40, .68                   # prints: the words "shoe" and "bare"
STOP = .68                                # follow: both stand still
FSHOE, FBARE = .42, .72                   # feet: the shoe is down / the bare foot is down
Z1, Z2 = 1.6, 1.4                         # how big he is in walk and in follow (1 = 122 px high)
MOON, FOGC, AMBER = (108, 156, 174), (92, 130, 150), (246, 176, 84)

# ---------------------------------------------------------------- tools: pictures with a mask, cut out and laid on by whole pixels
def go(t, a, b): return float(ease((t - a) / (b - a)))
def colour(L, li=1., dither=.3):   # compose() for a layer of any size
    h, w = L.m.shape; b = np.tile(BAYER[:4, :4], (h // 4 + 1, w // 4 + 1))[:h, :w]; return RAMP[L.m, np.clip(np.floor(np.maximum(L.s * li, L.e) * 8 + (b - .5) * dither), 0, 7).astype(np.uint8)]
def spr(L, li=1., rim=None, side=1):   # -> (picture, mask, x, y); rim = colour of the moonlight on its edges, side 1 = from the left
    c, m = colour(L, li), L.m > 0
    if rim: c = c.copy(); g = L.m != MATS['grass']; e = m & g & ~sh(m, side, 0); c[e] = np.array(rim) * .9; e = m & g & ~sh(m, 0, 1); c[e] = rim
    ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0)); q = np.s_[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]; return c[q].copy(), m[q].copy(), xs[0] - PAD, ys[0] - PAD
def blit(img, s, dx=0, dy=0, a=1., keep=None):   # in place; keep = screen mask where it may show
    c, m, x, y = s; x, y = int(round(x + dx)), int(round(y + dy)); h, w = m.shape; y0, y1, x0, x1 = max(0, y), min(H, y + h), max(0, x), min(W, x + w)
    if y1 <= y0 or x1 <= x0: return img
    q = np.s_[y0 - y:y1 - y, x0 - x:x1 - x]; k = m[q] if keep is None else m[q] & keep[y0:y1, x0:x1]; d = img[y0:y1, x0:x1]; d[k] = c[q][k] if a == 1 else (d[k] + (c[q][k].astype(np.float32) - d[k]) * a).astype(np.uint8); return img
def dots(img, x, y, c, a=1.):
    x, y = np.asarray(x).astype(int), np.asarray(y).astype(int); k = (x >= 0) & (x < W) & (y >= 0) & (y < H); img[y[k], x[k]] = (img[y[k], x[k]] * (1 - a) + np.array(c) * a).astype(np.uint8)
def paste(L, Q, x, wrap=0):   # a painted layer into a wide one, moved by x; wrap = its period
    h, w = L.m.shape; k = Q.m > 0; yy, xx = np.nonzero(k); X = xx + int(x)
    for o in ((-wrap, 0, wrap) if wrap else (0,)):
        g = (X + o >= 0) & (X + o < w); q = yy[g], X[g] + o
        for n in 'mse': getattr(L, n)[q] = getattr(Q, n)[yy[g], xx[g]]
def _c(z, k, eyes):   # his walk at any size and any moment of the stride. The small eyes and the moon pin are hand-placed pixels: placed again for this size
    old = wren.bmp, wren._stride
    def bmp(L, x, y, rows, key):
        X, Y = round(x * L.z + L.ox), round(y * L.z + L.oy); far = len(rows[0]) == 3
        if 'M' in key: rows = ('.MM.', 'MGKM', 'MGGM', '.MM.')
        else: rows = [r[:4] if far else r for r in EYES[eyes]]
        old[0](L, X, Y, rows, key)
    try: wren.bmp = bmp; return F.closer(z, 135 - 118 * z, 346 - 363 * z, '_phone_walk_low', k)
    finally: wren.bmp = old[0]
EYES = dict(look=('KKKKKK', 'KWWDDK', 'WWWDLD', 'WWWDDD', 'WWWDBD', '.WWDB.', '..AAA.'), ground=('......', 'KKKKKK', 'SKKKKK', 'WWWDDD', '.WWDDD', '..SDD.', '......'), back=('KKKKKK', 'DDWWWK', 'DLDWWW', 'DDDWWW', 'DBDWWW', '.BWWW.', '.AAA..'))
_mem = {}
def him(z, px, eyes='ground'):   # after px pixels of way (one round = 52 z px): his middle x 135, soles y 346. Kept on disk until the cast or this painter changes
    n = round(52 * z); i = int(px) % n; k = (z, i, eyes)
    if k not in _mem:
        f = os.path.expanduser('~/.cache/ff_px/w_') + hashlib.sha1((F.WREN + inspect.getsource(_c) + inspect.getsource(spr) + repr(MOON) + inspect.getsource(F.closer) + repr((k, EYES[eyes]))).encode()).hexdigest()
        if not os.path.exists(f): L = _c(z, 8 * i / n, eyes); q = spr(L, 1., MOON); os.makedirs(os.path.dirname(f), exist_ok=True); g = f'{f}.{os.getpid()}'; pickle.dump(q, open(g, 'wb')); os.replace(g, f)
        _mem[k] = pickle.load(open(f, 'rb'))
    return _mem[k]
def small(key, fn):   # a cut-out picture (some 30 KB) on disk, instead of whole layers of 2 to 9 MB
    f = os.path.expanduser('~/.cache/ff_px/w_') + hashlib.sha1((inspect.getsource(spr) + open(film_art.__file__).read() + key).encode()).hexdigest()
    if not os.path.exists(f): q = fn(); os.makedirs(os.path.dirname(f), exist_ok=True); g = f'{f}.{os.getpid()}'; pickle.dump(q, open(g, 'wb')); os.replace(g, f)
    return pickle.load(open(f, 'rb'))
def film(*a, **k):   # art() without its big files and without its memory: for the many poses of a walk
    old = film_art.HOME
    with tempfile.TemporaryDirectory() as d:
        try: film_art.HOME = d; n = set(film_art._mem); return art(*a, **k)
        finally: film_art.HOME = old; [film_art._mem.pop(q) for q in set(film_art._mem) - n]
FILM = hashlib.sha1(open(f'{film_art.LONG}/02_the_operator/dialop.py', 'rb').read() + open(f'{film_art.LONG}/02_the_operator/hunt.py', 'rb').read()).hexdigest()
@lru_cache(None)
def her(q, h, d): return small(FILM + inspect.getsource(_her) + repr((q % 64, h, d, MOON)), lambda: _her(q % 64, h, d))
def _her(q, h, d):   # the film's own walk, a black shape: middle x 135, ground y 236. q = her stride in 64ths, one round = h / 2 px of way
    L = film('dialop', '_walk', q, h, d, 0, 1); k = L.m == MATS['void']; L.m[k] = MATS['near']; L.s[k] = np.clip(L.s[k] * .8, .05, .5); return spr(L, 1., tuple(int(c * .62) for c in MOON))
def fog(img, t, a, y0, y1, seed=5, v=(9, 5)): return B.drift(img, t, FOGC, a, y0, y1, seed, v, 60, 50)
def cord(img, P, a=1.):   # the wire: black, with the moon on it
    L = Layer(); k = L.line(crv(P, False), 1)[PAD:PAD + H, PAD:PAD + W]; img[sh(k, 0, 1) & ~k] = (4, 9, 15); img[k] = (128, 168, 182); return img
def leaves(img, t, seed, n=5):   # a few still come down
    r = np.random.default_rng(seed)
    for i in range(n):
        x0, y0, v, p = r.uniform(0, W), r.uniform(0, 420), r.uniform(34, 52), r.uniform(0, 6); y = (y0 + v * t) % 440; x = x0 + 13 * np.sin(t * 2.1 + p) - 6 * t; w = 2 + int(2.6 * abs(np.sin(t * 4 + p)))
        for j in range(w): dots(img, [x + j, x + j], [y - (j == w // 2), y + 1 - (j == w // 2)], ((150, 66, 74), (176, 104, 58), (110, 104, 62))[i % 3])
    return img

# ---------------------------------------------------------------- number plates and poles
NUM = {'0': ([(.5, 0), (.08, .22), (.06, .5), (.08, .78), (.5, 1), (.92, .78), (.94, .5), (.92, .22), (.5, 0)],), '2': ([(.08, .24), (.28, .03), (.62, .02), (.88, .20), (.84, .44), (.48, .68), (.08, 1)], [(.08, 1), (.94, 1)]), '4': ([(.74, 1), (.74, 0)], [(.74, 0), (.02, .70)], [(.02, .70), (1, .70)]),
       '3': ([(.08, .16), (.28, .02), (.56, 0), (.86, .12), (.86, .34), (.66, .46), (.42, .48)], [(.42, .48), (.78, .54), (.94, .74), (.78, .95), (.48, 1), (.2, .96), (.05, .82)]), '8': ([(.5, .47), (.16, .36), (.12, .14), (.5, 0), (.88, .14), (.84, .36), (.5, .47), (.10, .62), (.06, .84), (.5, 1), (.94, .84), (.90, .62), (.5, .47)],),
       '9': ([(.92, .34), (.78, .05), (.48, 0), (.14, .08), (.06, .32), (.16, .55), (.48, .63), (.80, .54), (.92, .34)], [(.92, .30), (.9, .62), (.7, .88), (.34, 1)])}
def tin(L, x, y, w, h, txt, li=.76):   # tin plate, its middle at (x, y), two black numerals, a little rust, two nails
    a, b = np.abs(L.xx - x), np.abs(L.yy - y); k = (a <= w / 2) & (b <= h / 2) & (w / 2 - a + h / 2 - b > 2); L.put((sh(k, 2, 3) | grow(k)) & ~k, 'void', .3); g = blobs(L.m.shape, ord(txt[1]), 9, 3); L.put(k, 'pale', np.clip(li + .05 * g, 0, 1)); L.rim(k, 0, -1, .16, -.24); L.rim(k, -1, 0, .1, -.16)
    L.put(k & (g > .30) & (np.hypot(a / w, b / h) > .44), 'wood', .58); nh = round(h * .62); nw = nh * .56; st = max(3, round(nh * .20)); q = L.m < 0
    for i, ch in enumerate(txt):
        for p in NUM[ch]: p = [(x + (i - .5) * (nw + st + nh * .16) - nw / 2 + u * nw, y - nh / 2 + v * nh) for u, v in p]; q |= L.line(crv(p, False) if len(p) > 2 else p, st)
    L.put(q, 'coat', .16)
    for sd in (-1, 1): L.put(L.rect(x + sd * (w // 2 - 4) - 1, y - 1, 2, 2), 'metal', .2)
def pole(x, top, foot, w, txt, py, pw, ph, mat='wood2', li=.34):   # an old telephone pole: arms, glass caps, brackets, its number
    L = Layer(); g = streaks(L.m.shape, 900 + int(txt), 5, 26, axis=0); k = L.rect(x - w // 2, top, w, foot - top); u = (L.xx - x) / (w / 2); L.put(k, mat, np.clip(li - .13 * u + .07 * g, .03, 1)); L.put(k & (g < -.9), mat, .12)
    for d, a in ((w * .9, w * 2.5), (w * 2.1, w * 2.)):
        y, n = round(top + d), max(3, w // 4); q = L.rect(x - a, y, 2 * a, n); L.put(q, mat, li); L.rim(q, 0, -1, .2, -.1)
        for s_ in (-.92, -.55, .55, .92): L.put(L.rect(round(x + s_ * a) - 1, y - max(3, w // 4), max(2, w // 7), max(3, w // 4)), 'fog1', .8)
        for s_ in (-1, 1): L.put(L.line([(x + s_ * a * .55, y + n), (x + s_ * w * .5, y + n + a * .4)], max(1, w // 10)), mat, li - .06)
    tin(L, x, py, pw, ph, txt); tufts(L, x - w, x + w, foot + 3, 'grass', int(txt), 5, 14, .40, 2); return L

# ---------------------------------------------------------------- the wood: strips without an end, far to near. (row where it stands, how fast it slides)
def _tree(x, foot, w, mat, seed, sh_, arms=3, top=150):
    L = Layer(); trunk(L, 135, -PAD, foot, w, mat, seed, sh_, -1, int(seed % 9) - 4); r = np.random.default_rng(seed)
    for i in range(arms): branch(L, 135, int(r.integers(30, top)), 90 + (-1) ** i * r.uniform(34, 66), w * r.uniform(2.4, 4.4), max(1, w * .24), mat, seed + i, sh_ - .02, 3)
    tufts(L, 135 - w * 1.7, 135 + w * 1.7, foot + 1, mat, seed, 3, 6 + w // 3, sh_ + .08, 2); return L
@cached
def _strip(i):
    P = (432, 540, 630)[i]; L = Layer(P, H); r = np.random.default_rng(70 + i); mat = ('fog1', 'fog2', 'fog3')[i]; foot = (300, 314, 328)[i]
    if i < 2:
        for x in range(0, P, (22, 44)[i]): Q = Layer(); n = int(r.integers(*((90, 190), (60, 130))[i])); conifer(Q, 135, foot, n, n // 3, mat, int(r.integers(1e6)), (.36, .30)[i]); paste(L, Q, x - 135 + r.integers(-7, 8), P)
    for j, x in enumerate(((18, 71, 109, 171, 228, 262, 330, 391), (26, 118, 196, 322, 404, 488), (54, 236, 372, 540))[i]): paste(L, _tree(0, foot, ((8, 11, 7), (15, 11, 18), (25, 19, 30))[i][j % 3], mat, 31 * i + j * 7 + 3, (.34, .34, .34)[i]), x - 135, P)
    b = L.yy > foot - 2 + 2 * np.sin(L.xx * 2 * np.pi * 9 / P); L.put(b, mat, (.40, .36, .34)[i]); return L
@cached
def _floor():   # what he walks on: trodden strip, roots, leaves; dark and calm below, where the words stand
    P = 720; L = Layer(P, H); per = lambda n: L.xx * 2 * np.pi * n / P; g = streaks(L.m.shape, 61, 4, 17); b = np.sin(per(5)) * np.sin(per(13) + L.yy / 9)
    L.put(L.yy > 328 + 2.5 * np.sin(per(5)) + 1.5 * np.sin(per(17)), 'fog3', np.clip(.36 + .06 * g + .05 * b, 0, 1)); L.put((L.yy > 338 + 2 * np.sin(per(7))) & (L.yy < 356 + 3 * np.sin(per(11))), 'grass', np.clip(.44 + .07 * g, 0, 1)); L.put(L.yy > 356 + 3 * np.sin(per(11)), 'grass', np.clip(.42 - .0010 * (L.yy - 356) + .035 * g + .03 * b, 0, 1)); r = np.random.default_rng(8)
    for x, y, a in ((60, 418, 46), (250, 432, 62), (420, 414, 40), (590, 428, 54)):   # rain water that keeps a little sky
        Q = Layer(); n = np.hypot((Q.xx - 135) / a, (Q.yy - y) / (5 + a * .09)) + .22 * np.sin(Q.xx / 7. + x) * np.sin(Q.yy / 3. + 1) + .12 * np.sin(Q.xx / 17.); k = n < 1; Q.put((n < 1.22) & ~k, 'near', .62); Q.put(k, 'fog2', np.clip(.56 + .02 * (Q.yy - y), 0, 1)); Q.put(k & (np.sin(Q.xx / 5. + x) * np.sin(Q.xx / 13.) > .4), 'fog2', .88); Q.put(k & (Q.yy.astype(int) % 5 == 0) & (np.sin(Q.xx / 9. + Q.yy) > 0), 'fog3', .6); Q.put(k & ~sh(k, 0, 2), 'near', .5); Q.put(k & ~sh(k, 0, -1) & (np.sin(Q.xx / 6.) > -.3), 'fog1', .72); paste(L, Q, x - 135, P)
    for x in range(12, P, 90): Q = Layer(); k = Q.line(crv([(110, 351), (124, 343), (140, 341), (158, 350)], False), 5); Q.put(k, 'near', .6); Q.rim(k, -1, -1, .22, -.1); paste(L, Q, x - 135 + r.integers(-20, 20), P)
    for x in range(0, P, 24): Q = Layer(); tufts(Q, 120, 150, 337, 'fog3', x, 3, 11, .42); paste(L, Q, x - 135, P)
    for _ in range(300): x, y = r.integers(0, P), int(340 + 130 * r.random() ** 1.5); L.put(L.rect(x, y, int(r.integers(2, 5)), 1 + (y > 390)), ('plum', 'wood', 'grass')[r.integers(3)], r.uniform(.34, .56) * (1 if y < 354 or y > 402 else .72))
    return L
@cached
def _front():   # at the lens: ferns, and once in a while a black trunk
    P = 1000; L = Layer(P, H)
    for x in range(0, P, 25): Q = Layer(); foliage(Q, [(135, 474 - int(9 * np.sin(x * 2 * np.pi * 3 / P)), 24, 17)], 'near', x, base=.50, amp=.44, dens=.6); [Q.put(Q.line(crv([(135, 490), (135 + a * .4, 462), (135 + a, 438 + abs(a))], False), 2 - (abs(a) > 9)), 'fog3', .55) for a in (-14, -5, 7, 15)] if x % 50 == 0 else None; paste(L, Q, x - 135, P)
    Q = Layer(); trunk(Q, 135, -PAD, H + PAD, 58, 'near', 77, .32, -1, 5, roots=False); paste(L, Q, 640 - 135, P); return L
@lru_cache(None)
def strip(name, li):   # coloured, twice side by side
    L = _strip(name) if isinstance(name, int) else globals()[name](); c = np.s_[PAD:PAD + H, PAD:L.m.shape[1] - PAD]; p, m = colour(L, li)[c], L.m[c] > 0; return np.hstack([p, p[:, :W]]), np.hstack([m, m[:, :W]]), m.shape[1]
def slide(img, name, x, li=1., up=0):   # up = the strip stands so many rows higher
    p, m, P = strip(name, li); x = int(x) % P; p, m = p[up:, x:x + W], m[up:, x:x + W]; d = img[:H - up]; d[m] = p[m]; return img
@lru_cache(None)
def night(vx, hz): return compose([(B.sky(vx, hz), 0, 0, 1)])
def wood(t, cam, vx=135, up=0, mid=None, a=1.):   # sky, three depths with fog between them; mid(img) paints between the second and the third
    img = night(vx, 262 - up).copy(); slide(img, 0, cam * .18, 1.12, up); img = fog(img, t, .55 * a, 90 - up, 360, 5); slide(img, 1, cam * .42 + 60, 1.05, up)
    if mid: img = mid(img)
    img = fog(img, t + 20, .50 * a, 150 - up, 380, 6, (12, 6)); return slide(img, 2, cam * .72, 1., up)

# ================================================================ walk: he follows the wire; the trees slide past, one of them doesn't
V1 = 94.                                  # px a second
@lru_cache(None)
def _p38(): return spr(pole(135, 22, 344, 28, '38', 122, 66, 44), 1., MOON)
def phone_cord(img, x, k, z, dy=0):   # from the receiver down behind him, and then along the ground
    hx, hy = x + (112 - 118) * z - 6, 346 + dy + (283 + (k % 4 < 2) - 363) * z + 6; s_ = 4 * np.sin(k * np.pi / 4); return cord(img, [(hx, hy), (hx - 10 + s_, hy + 40), (hx - 16 + s_, hy + 88), (x - 62, 346 + dy), (x - 110, 349 + dy), (-20, 347 + dy)])
def wire(img, x0, cam): xs = np.arange(max(0, int(x0)), W); y = np.round(349 + 2 * np.sin((xs + cam) / 23.) + 1.4 * np.sin((xs + cam) / 9.)).astype(int); dots(img, xs, y + 1, (4, 9, 15)); dots(img, xs, y, (128, 168, 182)); return img
@lru_cache(None)
def _many(): L = art('dialop', 'sil', 168); k = L.m > 0; L.m[k] = MATS['near']; L.s[k] = .42 + .06 * streaks(L.m.shape, 3, 3, 14, axis=0)[k]; return spr(L, 1., (54, 92, 112))
def walk(t, T):
    cam = round(150 + V1 * t); x = 118; img = wood(t, cam, 150, mid=lambda i: blit(i, _many(), 42 - 135 + round(2 * np.sin(t * .9)), 318 - 236))
    slide(img, '_floor', cam); blit(img, _p38(), 262 + round(.12 * V1 * T) - round(V1 * t) - 135); wire(img, x + 30, cam); s = him(Z1, cam); phone_cord(img, x, cam % round(52 * Z1) * 8 / round(52 * Z1), Z1); blit(img, s, x - 135)
    img = fog(img, t + 40, .34, 300, 420, 6, (16, 8)); return slide(leaves(img, t, 3), '_front', cam * 1.9 + 330, .9)

# ================================================================ search: far off, somebody walks from tree to tree and looks behind each of them
V2, H2 = 50., 236                         # her way in px a second, her height
@lru_cache(None)
def _p39(): return spr(pole(62, 34, 340, 24, '39', 136, 60, 40), 1., MOON)
@lru_cache(None)
def _slim(): return spr(_tree(0, 338, 19, 'fog3', 45, .22, 3, 120), 1., (58, 98, 118))
def search(t, T):
    cam = 980 + round(5 * t); x = 218 - V2 * t; q = int(round(64 * (V2 - 5) * t / (H2 / 2))) + 8; a = -1.25 + .5 * np.sin(1.1 + t * 2.7) + 1.25 * go(t, .15 * T, .42 * T) - 1.1 * go(t, .60 * T, .85 * T)   # where she looks: 0 = to us, -1.57 = ahead, to the left
    hx, hy, R = x - 10, 330 - H2 + 21, 16; c, s_ = max(0., np.cos(a)), np.sin(a); lx, ly = hx + R * .7 * s_, hy
    def mid(img):
        d = np.hypot((XX - lx) / 1.15, YY - ly); img = B.mix(img, AMBER, B.hard(np.clip(1 - d / 92, 0, 1) ** 1.7, 8) * (.30 + .16 * c))   # the fog round her head glows
        if s_ < -.3: e = lx - XX; img = B.mix(img, AMBER, B.hard(np.clip(1 - np.abs(YY - ly - .10 * e) / (6 + .34 * np.maximum(e, 0)), 0, 1) * np.clip(1 - e / 150, 0, 1) * (e > 0), 6) * .34 * min(1, -s_ - .3))
        blit(img, her(q, H2, -1), x - 135, 330 - 236)
        for i in range(10):   # the ring of lit holes, seen as it turns
            f = i * np.pi / 5 + .3; X, Y = lx + 9.5 * np.cos(f) * max(c, .12), ly + 10 * np.sin(f)
            for u in range(1 + (c > .45)): dots(img, [X + u, X + u], [Y, Y + 1], (255, 200, 104) if c > .2 else (214, 132, 58))
        return img
    img = wood(t, cam, 150, a=.85); img = B.mix(img, (128, 164, 180), B.hard(np.clip(1.15 - np.hypot((XX - 150) / 110, (YY - 190) / 160), 0, 1), 8) * .40); img = mid(img); img = fog(img, t + 9, .42, 250, 400, 6, (14, 7)); blit(img, _slim(), 168 - 135 - round(3 * t), 0); slide(img, '_floor', cam)
    near_ = float(np.clip(1 - abs(x - 62 - 60) / 80, 0, 1)) * max(0., -s_); before = img.copy(); blit(img, _p39(), -round(3 * t)); k = (np.abs(img.astype(int) - before).sum(2) > 0); d = np.clip(1 - np.hypot(XX - 74, (YY - 140) / 1.2) / 74, 0, 1) * near_; img = np.where(k[..., None], B.mix(img, AMBER, B.hard(d, 6) * .42), img)
    wire(img, 0, cam); img = fog(img, t + 40, .32, 300, 420, 6, (16, 8)); return slide(leaves(img, t, 9), '_front', cam * 1.9 + 60, .9)

# ================================================================ follow: his step and hers. Then neither
V3, H3 = 62., 256
@lru_cache(None)
def _p40(): return spr(pole(135, 16, 344, 26, '40', 108, 64, 42), 1., MOON)
def follow(t, T):
    s0 = STOP * T; w = V3 * (min(t, s0) - s0); cam = round(2000 + w); px = cam - 2000; n = round(52 * Z2); x = 178; lag = V3 * (min(t - .07, s0) - s0); y = 340   # both have both feet on the ground when they stop: way 0 is a footfall
    img = wood(t, cam, 90); img = B.mix(img, (128, 164, 180), B.hard(np.clip(1.1 - np.hypot((XX - 66) / 92, (YY - 190) / 150), 0, 1), 8) * .42)   # the fog is light where she comes from
    slide(img, '_floor', cam); blit(img, _p40(), 214 - 135 - px); wire(img, x + 26, cam)
    hr = 84 + round((H3 / 2 / n - 1) * lag + (lag - w)); blit(img, her(int(round(64 * lag / n)), H3, 1), hr - 135, y - 236)
    still = t - s0; s = him(Z2, px, 'ground' if still < .25 else 'look' if not .55 < still < 1.05 else 'back'); phone_cord(img, x, px % n * 8 / n, Z2); blit(img, s, x - 135)
    for b in (s0 + .30, s0 + 1.1): img = wren.mist(img, x + 24, 346 - 78 * Z2, t - b, 1.2, .40)   # his breath
    img = fog(img, t + 40, .34, 300, 420, 6, (16, 8)); return slide(leaves(img, t, 5), '_front', cam * 1.9 + 420, .9)

# ================================================================ prints: wet ground from straight above
SOLE = [(0, -.04), (0, .05), (.06, .085), (.20, .088), (.31, .058), (.43, .055), (.58, .10), (.74, .115), (.88, .085), (.97, .03), (1, -.012), (.97, -.052), (.86, -.10), (.72, -.118), (.55, -.10), (.4, -.066), (.25, -.074), (.08, -.085)]
FOOT = [(0, 0), (.03, .058), (.12, .078), (.24, .056), (.38, .030), (.52, .054), (.64, .10), (.74, .115), (.80, .088), (.81, .02), (.78, -.05), (.72, -.10), (.6, -.108), (.44, -.094), (.26, -.08), (.1, -.072), (.03, -.05)]
TOES = ((.912, .084, .066, .029), (.928, .024, .060, .021), (.906, -.024, .055, .019), (.868, -.066, .049, .017), (.816, -.102, .042, .016))
XL, XR, PL, GAP = 66, 132, 196, 232       # her left foot, her right one, how long, from one to the next
def _ptrail(): return [(XL + 4 * (-1) ** (i // 2) if i % 2 else XR + 3 * (-1) ** (i // 2), 1000 - GAP * i - 40, 'shoe' if i % 2 else 'bare') for i in range(5)]   # from the bottom up: bare 960, shoe 728, bare 496, shoe 264, bare 32
@lru_cache(None)
def _mud():
    L = Layer(W, 1160)
    for i in range(3):   # three pieces of the film's forest floor, joined along a ragged line
        a = art('pwoods', 'mud', (5, 7, 12)[i], 300, 11, (), .50); y = 430 * i; h = min(528, L.m.shape[0] - y); k = np.ones((h, a.m.shape[1]), bool)
        if i: k = np.mgrid[0:h, 0:a.m.shape[1]][0] > 46 + 40 * blobs(k.shape, 90 + i, 24, 3)
        for q in 'mse': getattr(L, q)[y:y + h][k] = getattr(a, q)[:h][k]
    k = L.line(crv([(20 + 7 * np.sin(y / 70.) + 4 * np.sin(y / 23.), y) for y in range(-30, 1200, 14)], False), 2); L.put(sh(k, 2, 1) & ~k, 'void', .3); L.put(k, 'metal', .12); L.put(k & ~sh(k, 1, 0), 'fog1', .9)   # the wire he follows
    out = []; r = np.random.default_rng(3)
    for x, y, kind in _ptrail():   # pressed into the mud: a soft raised rim, dark wall, lit wall
        dg = 4 if kind == 'shoe' else -4; c, s_ = np.cos(np.radians(dg)), np.sin(np.radians(dg)); m = 1 if kind == 'shoe' else -1; P_ = lambda u, v: (x + (v * m * c + (u - .5) * s_) * PL, y - ((u - .5) * c - v * m * s_) * PL); u = -((L.xx - x) * -s_ + (L.yy - y) * c) / PL + .5
        if kind == 'shoe': k = L.poly(crv([P_(p, v) for p, v in SOLE])) & ((u < .25) | (u > .30))
        else:
            k = L.poly(crv([P_(p, v) for p, v in FOOT]))
            for a_, b_, l_, w_ in TOES: X, Y = P_(a_, b_); k |= L.ell(X, Y, w_ * PL, l_ * PL)
        o, q = np.zeros(k.shape, np.int16), k.copy()
        while q.any(): o += q; q = q & sh(q, 1, 0) & sh(q, -1, 0) & sh(q, 0, 1) & sh(q, 0, -1)
        big = k.copy()
        for _ in range(5): big = grow(big)
        L.m[big & (L.m != MATS['road'])] = MATS['road']; L.s[big] = .42; L.add(big & ~sh(big, 1, 1), .06); rim_ = sh(k, 3, 4) & ~k; L.add(rim_, .11); L.put(k, 'road', .12); L.add(k & ~sh(k, 4, 4), -.08); L.add(k & ~sh(k, -2, -2), .26); out.append((k[PAD:-PAD, PAD:-PAD], o[PAD:-PAD, PAD:-PAD], y))
    return colour(L, 1.28)[PAD:-PAD, PAD:-PAD], out
@lru_cache(None)
def _palm():   # his left hand from above, fingertips at about (189, 118) when it lies there
    h = wren.hand_flat_ground(); m = h.m > 0; return spr(h, 1.)
def prints(t, T):
    a, b = PSHOE * T, PBARE * T; pic, W_ = _mud(); k2 = go(t, a + .42, b - .06)
    y = round(622 - 40 * go(t, 0, a) - (582 - 344) * k2) ; img = pic[y:y + H].copy(); yy = np.arange(y, y + H)[:, None]; x_ = np.arange(W)[None]
    for i, (k, o, yc) in enumerate(W_):
        k, o = k[y:y + H], o[y:y + H]
        if not k.any(): continue
        on = {1: a, 2: b}.get(i); q = 0 if on is None else go(t, on - .10, on + .22); lvl = .42 + .06 * np.sin(t * 1.2 + i) + .52 * q; fl = 0 if on is None else np.exp(-((t - on - .14) / .30) ** 2) if t > on - .5 else 0   # how high the water stands; how bright it is right now
        toe = (yy < yc - .295 * PL) & (i % 2 == 0); w = k & (o > np.where(toe, 4.2 - 3.6 * lvl, (1 - lvl) * o.max()) + 1.3 * np.sin(x_ / 5 + i + yy / 11) * ~toe); e = w & ~(sh(w, 0, 1) & (sh(w, 1, 0) | toe)); g = np.sin((x_ + 2 * yy) / 13 + t * 1.7 + i) * np.sin(yy / 7 - t * 1.3); n = np.clip(np.floor(2.4 + 1.3 * g + 1.6 * q + 2.0 * fl), 0, 7).astype(int)
        img[w] = RAMP[MATS['fog1']][n][w]; img[e] = np.array((120, 170, 186)) + 60 * max(q * .6, fl) if q or fl else (99, 153, 168)
        if fl > .05: s_ = w & (np.abs((x_ - 40 + (yy - y) * .5) - 420 * (t - on + .12) / .5 + 60) < 13); img[s_] = (222, 240, 238)   # one band of light runs through it
        for j in range(2):   # rings
            if on is not None and 0 < t - on - .2 * j < 1.: r = 10 + 74 * (t - on - .2 * j) ** .8; d = np.hypot((x_ - (XL if i == 1 else XR)) * 1.6, yy - yc); R = k & (np.abs(d - r) < 1.6); img[R] = (190, 218, 222)
    c = _palm(); h0 = b + .14; q = go(t, h0, h0 + .42); s0 = 5 + round(12 * (1 - q))
    if q > 0:   # his hand comes down next to the bare one and feels the ground
        dx, dy = 236 - 300 + round(150 * (1 - q)) , 222 - 148 + round(120 * (1 - q)); m = c[1]; shd = np.zeros_like(c[0]); blit(img, (shd, m, c[2], c[3]), dx + s0, dy + s0, .45); blit(img, c, dx, dy)
    img = B.mix(img, FOGC, B.hard(np.clip(B.banks(5)[:, 540 - int(t * 14) % 540:][:, :W] * 1.2 - .1, 0, 1)[:H], 5) * .16); d = np.clip(np.hypot((XX - 120) / 210, (YY - 190) / 330), 0, 1); return (img * (1.12 - .42 * d)[..., None]).clip(0, 255).astype(np.uint8)

# ================================================================ gone: the hollow of pole 41, without its water
@lru_cache(None)
def _hollow():
    L = Layer(); g, b, f = streaks(L.m.shape, 61, 4, 17), blobs(L.m.shape, 9, 30, 3), blobs(L.m.shape, 19, 8, 2); X, Y = L.xx, L.yy; r = np.random.default_rng(41)
    el = lambda y: 100 - 34 * np.clip((y - 218) / 110, 0, 1) ** .7 + 5 * np.sin(y / 9.); er = lambda y: 196 + 60 * np.clip((y - 206) / 90, 0, 1) ** .8 - 4 * np.sin(y / 8.)   # where the banks end
    k = Y > 226 + 2 * np.sin(X / 15); n_ = np.hypot((X - 146) / 1.9, (Y - 338) / (.5 + .0011 * np.maximum(0, Y - 338))) + 9 * b; L.put(k, 'road', np.clip(.58 + .0004 * (Y - 240) + .09 * b + .04 * f - .10 * np.clip(1 - n_ / 60, 0, 1), .2, .72)); L.put(k & (b * .8 + .4 * f > .45), 'wood2', .60)   # the bottom: blue-brown mud
    for i, n in enumerate((44, 58, 76, 98, 126, 160, 200)): q = k & (np.abs(n_ - n - 2 * f) < 1.3); L.add(q & (f > -.5), -.13); L.add(sh(q, 0, 2) & k & (f > -.2), .09)   # the lines the sinking water left, one inside the other
    for _ in range(46):   # lumps with a wet shine
        x, y = int(r.integers(-20, 290)), int(250 + 220 * r.random() ** .8); z = 1 + (y - 240) / 90; q = k & L.ell(x, y, 3.4 * z, 1.5 * z); L.add(sh(q, 1, 1) & k, -.10); L.add(q, .05); L.put(q & ~sh(q, 0, 1) & (X < x + z), 'fog1', .62)
    for sd, e, top in ((1, er, 204), (-1, el, 214)):
        lip = top + 2 * np.sin(X / 11) + 1.4 * np.sin(X / 4.7); d = (e(Y) - X) * -sd; land = (d > 0) & (Y > lip) & (Y < (322 if sd < 0 else 300) + 5 * np.sin(X / 7) + 3 * f); L.add(sh(land, -sd * -5, 6) & ~land & k, -.16); face = land & (Y > lip + 9) & (d < 200); L.put(land, 'road', np.clip(.46 + .10 * f + .05 * g - .0016 * (Y - top), .1, .7)); q = face & (Y < top + 58 + 5 * np.sin(X / 13)); L.put(q, 'wood2', np.clip(.44 + .10 * f + .06 * g - .0016 * (Y - top), .1, .8)); L.add(face & (np.abs(Y - top - 58 - 5 * np.sin(X / 13)) < 1.5), .22)   # above this line the earth was dry
        L.add(land & (d < 2), .16); L.put(land & (Y < lip + 9 + 3 * np.sin(X / 6)), 'grass', np.clip(.52 + .10 * g, 0, 1)); L.put(land & (Y < lip + 1.5), 'grass', .74)
        for x in range(-20, 292, 5):
            if (x < 92) if sd < 0 else (x > 204): tufts(L, x, x + 5, top + 1 + (x * 7) % 4, 'grass', x + 999, 3, 10, .50)
        Q = Layer()
        for i, (o, a, n, w) in enumerate(((4, 62, 40, 5), (15, 30, 26, 3), (30, 74, 34, 4), (44, 50, 20, 3), (24, 84, 60, 3), (58, 66, 18, 3))): branch(Q, float(e(np.float32(top + 8 + o))) + sd * 8, top + 8 + o, -90 + -sd * (90 - a) * -1 if sd < 0 else -90 - (90 - a), n, w, 'wood2', 300 + i * 7 + sd, .54, 3)   # roots, bare to the air
        q = Q.m > 0; L.put(sh(q, 2, 2) & ~q & (L.m > 0), 'near', .35); L.put(q, 'wood2', .56); L.rim(q, 0, -1, .22, -.16)
    q = L.poly([(66, 322), (74, 316), (258, 226), (276, 232), (276, 244), (84, 334), (76, 330), (70, 336)]); u = (Y - 330 + .49 * (X - 74)); L.put(sh(q, 3, 8) & ~q & (L.m > 0), 'near', .4); L.put(grow(q) & ~q, 'void', .3); L.put(q, 'wood2', np.clip(.46 - .020 * u + .10 * g, .08, .9)); L.put(q & ~sh(q, 0, 1), 'fog1', .86); L.put(q & (f > .45), 'grass', .46)   # pole 41
    for x, a in ((224, 26),): y = 330 - .49 * (x - 74); p = [(x - a * .7, y - a), (x + a * .7, y + a)]; w = L.line(p, 6); L.put(sh(w, 3, 4) & ~w, 'near', .3); L.put(grow(w) & ~w, 'void', .3); L.put(w, 'wood2', .56); L.rim(w, 1, -1, .24, -.1); [L.put(L.rect(x + u * a * .7 + 2, y + u * a - 5, 4, 5), 'fog1', .88) for u in (-.95, -.6, .6, .95)]   # its arm
    for a, y, h in ((68, 318, 9), (73, 315, 14), (78, 313, 8)): L.put(L.line([(a, y + 8), (a - 3, y - h)], 2), 'wood', .72)   # where it broke
    return L
@lru_cache(None)
def _pool(): q = np.hypot((XX - 146) / 62, (YY - 338) / 11) + .10 * np.sin(XX / 9) + .07 * np.sin(XX / 4.3 + YY); return (q < 1) | (np.hypot((XX - 206) / 20, (YY - 348) / 4) < 1), (q < 1.16)
@lru_cache(None)
def _gone_things(): return spr(_hollow(), 1.), spr(pole(33, -30, 216, 17, '40', 72, 46, 32), 1.05, MOON), spr(pole(222, 34, 208, 12, '42', 92, 38, 26), 1.05, MOON), spr(place_(wren.phone_stand('right'), 78 - 118, 215 - 363), 1., MOON)
def place_(L, dx, dy): o = Layer(); [setattr(o, n, sh(getattr(L, n), dx, dy)) for n in 'mse']; return o
def gone(t, T):   # nothing but the hole where it stood. Earth crumbles under his toes and falls into what is left of the water
    H_, P0, P2, me = _gone_things(); dx = round(6 - 11 * t / T); img = wood(t, 1500 + 6 * t, 150, 104, a=1.1); img = B.mix(img, (128, 164, 180), B.hard(np.clip(1.05 - np.hypot((XX - 150) / 80, (YY - 170) / 95), 0, 1), 8) * .40)
    d2 = round(dx * .6); blit(img, P2, d2); blit(img, H_, dx); blit(img, P0, dx); pool, edge_ = (sh(q, dx, 0) for q in _pool()); r0 = .42 * T
    img[edge_ & ~pool] = (img[edge_ & ~pool] * .55).astype(np.uint8); ys = np.arange(H)[:, None]; hit = t - r0 - .52; rip = np.zeros((H, W)); d = np.hypot(XX - 128 - dx, (YY - 337) / .22)
    for j in range(3): a = hit - .24 * j; rip += ((np.abs(d - 6 - 46 * max(a, 0) ** .8) < 2.4) * (0 < a < 1.3)) * (1 - max(a, 0) / 1.3)
    wob = np.round(1.5 * np.sin(YY * 1.1 + t * 2.2) + 3 * rip).astype(int); src = img[np.clip(150 - (ys - 338) * 5, 0, H - 1), np.clip(XX.astype(int) + wob, 0, W - 1)]; col = src * .72 + np.array((26, 44, 52)); s_ = np.sin(XX * .09 + YY * 2.1 + t * 1.6) > .72; col[s_] += 26; col[rip > .25] = (176, 206, 212); img[pool] = np.clip(col[pool], 0, 255); e = pool & ~sh(pool, 0, 1); img[e] = (142, 178, 188)
    hx, hy = 78 - 7 + dx, 215 - 79 + 1; img = cord(img, [(hx, hy), (hx - 8, hy + 34), (hx - 10, hy + 62), (hx + 6, hy + 78), (92 + dx, 219), (106 + dx, 250), (112 + dx, 292), (122 + dx, 322), (134 + dx, 330)])   # the wire goes down into the mud
    blit(img, me, dx)
    for i in range(9):   # crumbs
        a = t - r0 - .05 * i; x0 = 88 + (i * 5) % 11; r = np.random.default_rng(i)
        if a > 0:
            y = 219 + 230 * a * a + 14 * a; x = x0 + dx + a * r.uniform(24, 74); end = 335 if i < 5 else 312 + 4 * i
            if y < end: w = 2 + i % 3; [dots(img, np.arange(x, x + w), np.full(w + 1, y + j)[:len(np.arange(x, x + w))], (104, 84, 74) if j == 0 else (44, 40, 48)) for j in range(1 + i % 2 + (i == 0))]
    if 0 < hit < .5: [dots(img, [128 + dx + v * hit * 60], [335 - 60 * hit + 150 * hit * hit * (1 + .3 * abs(v))], (190, 216, 220)) for v in (-1.2, -.6, .1, .7, 1.3)]
    img = fog(img, t + 11, .46, 196, 330, 6, (15, 9)); return leaves(img, t, 21, 4)

# ================================================================ feet: his, and behind them hers
HG, NG, HB = 263, 281, 850                # ground lines of her far (left) and her near (right) foot; how tall she is when her foot is that long
XS, XB = 14, 98                          # her ankles when they are down
@lru_cache(None)
def _foot(shoe):   # cut out of the film's own walk: the moment when this foot is flat and the other one is hidden
    L = art('dialop', '_walk', 52 if shoe else 20, HB, 1, 1, 0); M = Layer(); k = (L.m > 0) & (L.xx > 95) & (L.xx < 230) & (L.yy > np.where(np.abs(L.xx - 125) < 14, 196, 202))
    if shoe: k &= ~((L.m == MATS['pale']))
    for n in 'mse':
        q = getattr(M, n); q[k] = getattr(L, n)[k]; c = np.s_[PAD + 150:PAD + 203, PAD + 100:PAD + 150]; q[c] = q[PAD + 203, PAD + 100:PAD + 150]   # the leg goes on up under the skirt
    if shoe: q = (M.yy < 204) & (M.m > 0) & (np.abs(M.xx - 125) < 24); e = q & sh(q, 1, 0) & sh(q, -1, 0); M.m[e] = MATS['pale']; M.s[e] = np.where(M.xx > 130, .42, .30)[e]   # a grey stocking
    return M
@lru_cache(None)
def _ground():
    L = Layer(); g, b = streaks(L.m.shape, 21, 8, 40), blobs(L.m.shape, 22, 26, 3); L.put(L.m == 0, 'fog1', np.clip(.62 - .0010 * np.abs(L.yy - 190) + .09 * b, 0, 1))
    for x, w, m, s_ in ((214, 13, 'fog1', .40), (30, 16, 'fog1', .40), (148, 20, 'fog1', .36), (262, 30, 'fog2', .42), (96, 26, 'fog2', .42), (-6, 40, 'fog3', .40)): trunk(L, x, -PAD, 246, w, m, x + 7, s_, -1, 3)
    for x in range(-20, 300, 13): foliage(L, [(x, 236 + (x * 7) % 9, 17, 10)], 'fog2' if x % 2 else 'fog3', x + 60, base=.36, amp=.3, dens=.6)
    L.put(L.yy > 244 + 2.5 * np.sin(L.xx / 23) + 1.5 * np.sin(L.xx / 7), 'fog3', np.clip(.44 + .10 * g + .08 * b, 0, 1)); L.put(L.yy > 256 + 2 * np.sin(L.xx / 31), 'grass', np.clip(.48 + .08 * g + .08 * b - .0010 * (L.yy - 256), 0, 1)); L.put(L.yy > 300 + 4 * np.sin(L.xx / 40), 'road', np.clip(.44 + .05 * g + .07 * b, 0, 1)); r = np.random.default_rng(12)
    for i in range(84):
        y = 250 + 220 * r.random() ** 1.1; z = (y - 200) / 110; x = r.integers(-20, 290); n = 3 + 3.4 * z * r.uniform(.6, 1.1)
        if 290 < y < 352 and 30 < x < 240: continue
        k = L.poly([(x - n, y), (x - n * .3, y - z * 1.6), (x + n, y - .4 * z), (x + n * .3, y + z * 1.4)]); L.put(k, ('plum', 'leaf', 'wood')[i % 3], r.uniform(.36, .56)); L.rim(k, 0, -1, .16, -.1)
    return L
@lru_cache(None)
def _hem(sw): return small(FILM + inspect.getsource(_hem_) + repr(sw), lambda: _hem_(sw))
def _hem_(sw):   # the film's long skirt, in its grey wool. Middle x 135, hem on y 224
    L = film('hunt', 'skirt', 240, (182, 292), sw, put=dict(GF=round(224 + .055 * 104 / .118 - 2))); k = L.m == MATS['near']; u = (L.xx - 135) / 90; n = blobs(L.m.shape, 61, 20, 2); L.s[k] = (np.minimum(L.s, .70) * (.80 + .14 * u + .05 * np.sin(L.xx / 11.)) * np.clip(.62 + (L.yy + 60) / 420, 0, 1) - .10 * (L.yy > 206 - 8 * n))[k]; L.m[k] = MATS['pale']; return spr(L, 1., (150, 176, 180), -1)   # wet at the hem
@lru_cache(None)
def _his(k, far): return spr(F.closer(1.3, 135 - 240 * 1.3, 288 - 200 * 1.3, '_run_feet_low', k, far), 1., (150, 186, 200), -1)
@lru_cache(None)
def _blades():
    L = Layer(); r = np.random.default_rng(3)
    for x in range(-20, 294, 6): n = int(r.integers(18, 60)) + (46 if x < 34 or x > 232 else 0); L.put(L.line(crv([(x, 494), (x + r.integers(-5, 6), 478 - n * .5), (x + r.integers(-16, 17), 478 - n)], False), 3 if n > 60 else 2), 'near', r.uniform(.4, .7))
    return spr(L, 1.)
def ring(img, t, x, y, r0=16, v=84):   # water runs away from a foot
    for j in range(3):
        a = t - .15 * j
        if 0 < a < 1.2: r = r0 + v * a ** .75; d = np.hypot(XX - x, (YY - y) / .16); k = (np.abs(d - r) < 2.6) & (BAYER < 1.25 * (1 - a / 1.2)); img[k] = (166, 200, 208)
    return img
@lru_cache(None)
def _step(shoe, deg):   # one foot, leaned round its heel; its light
    L = _foot(shoe); L = wren.tilt(L, deg, 135, 236) if deg else L; return spr(L, 1.28 if shoe else 1.0, (138, 176, 190) if shoe else None)
def feet(t, T):
    a, b = FSHOE * T, FBARE * T; img = compose([(_ground(), 0, 0, 1.)]); img = fog(img, t, .5, 90, 270)
    def down(on, x0, x1, lift):   # a foot: far off to the left and high, slowly over the ground, then its whole weight. -> x, height, lean
        u = float(np.clip((t - on + 1.05) / 1.05, 0, 1)); return x0 + (x1 - x0) * float(ease(u * 1.02)), lift * np.sin(np.pi * u) ** .8 + (1 - u) * 6, (-9 if .55 < u < .97 else 0)
    sx, sl, sd = down(a, -150, XS, 26); bx, bl, bd = down(b, -110, XB, 24); body = -92 + 118 * go(t, -.25 * T, a) + 42 * go(t, a + .1, b + .1); sw = round(6 * np.sin(2 * np.pi * (t / 1.5)) * (1 - go(t, b, b + .7)))
    low = round(46 * (1 - go(t, a - 1.0, a)) - 4 * np.sin(np.pi * np.clip((t - b + .8) / .8, 0, 1))); wet_ = np.zeros((H, W), bool)
    for on, x, y in ((a, XS + 32, HG), (b, XB + 34, NG)): img = ring(img, t - on, x, y + 1, 44)
    blit(img, _step(1, sd), sx - 120, HG - 226 - sl); blit(img, _step(0, bd), bx - 120, NG - 236 - bl); blit(img, _hem(sw), body - 135, -low)
    blit(img, _his(1, 1), 106, -4); blit(img, _his(1, 0), 75, 4)
    img = B.wet(img, 294, WETG, t, .62, 470)
    for on, x, y in ((a, XS + 30, HG), (b, XB + 30, NG)):   # what splashes up
        s_ = t - on
        if 0 < s_ < .5:
            r = np.random.default_rng(int(x)); n = 16; vx, vy = r.uniform(-90, 90, n), r.uniform(50, 130, n); X, Y = x + r.uniform(-40, 50, n) + vx * s_, y - vy * s_ + 320 * s_ * s_; k = Y < y + 5; dots(img, X[k], Y[k], (170, 204, 212)); dots(img, X[k], Y[k] + 1, (120, 164, 178))
    img = fog(img, t + 30, .30, 200, 330, 6, (18, 10)); return blit(leaves(img, t, 33, 3), _blades(), round(1.5 * np.sin(t * 1.3)))
WETG = (YY > 300 + 4 * np.sin(XX / 40)) & (blobs((H, W), 91, 40, 3) + .5 * streaks((H, W), 92, 8, 30) > -.75)

if __name__ == '__main__':   # python3 woods.py [shots]: contact sheets, one picture of each at full size, checks, time
    import time; O = '/tmp/claude-0/s/087405508710/scratchpad/p9/woods/'; os.makedirs(O, exist_ok=True)
    TT = dict(walk=3.4, prints=3.7, search=2.1, follow=3.8, gone=2.4, feet=3.6); BEST = dict(walk=.55, prints=.97, search=.80, follow=.80, gone=.85, feet=.90)
    for n in sys.argv[1:] or TT:
        f, T = globals()[n], TT[n]; N = round(T * FPS); q = time.time(); [f(i / FPS, T) for i in range(N)]; build = time.time() - q; a, c = [], []   # first round builds
        for i in range(N): q = time.time(); a.append(f(i / FPS, T)); c.append(time.time() - q)
        for i in (0, N // 2, N - 1): assert a[i].shape == (H, W, 3) and a[i].dtype == np.uint8 and np.array_equal(a[i], f(i / FPS, T)), (n, i)
        assert all((p != z).any() for p, z in zip(a, a[3:])), n   # something always moves
        for k in (.7, 1.6): f(0, T * k), f(T * k - .01, T * k)   # any T
        m = [p.mean() for p in a]; print(f'{n}: first round {build:.1f} s, then {1000 * np.mean(c):.0f} ms a frame (max {1000 * max(c):.0f}), light {min(m):.0f} to {max(m):.0f}, biggest step {max(abs(x - y) for x, y in zip(m, m[1:])):.1f}')
        w = np.linspace(0, N - 1, 12).round().astype(int); save(np.vstack([np.hstack([a[i] for i in w[:6]]), np.hstack([a[i] for i in w[6:]])]), f'{O}{n}.png', 1); save(a[int(BEST[n] * N)], f'{O}{n}_big.png', 2)
