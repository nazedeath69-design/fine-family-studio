# The town with the black windows, from the side: a street of old houses, cobbles, wall lamps. street(cam, t, ...) lights it; people(...) puts Wren and the Whistler into it.
# python3 town.py folder 0 1 2 = frames of the chase
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d, os.path.dirname(_d)]
from engine.wpx import *
from engine import wlight as V
import whistler as Wh
from functools import lru_cache
B = tall('body'); wren = tall('wren')
P, KERB, LINE = 1920, 196, 236                       # width of one round of houses; foot of the walls; row Wren's soles stand on
ZW = .92                                             # his size here
def _door(L, r, x, y, w, h, i):
    m = ('wood', 'roof', 'plum', 'wood2')[i % 4]; L.put(L.rect(x - 4, y - h - 5, w + 8, h + 5), 'white', .30); L.rim(L.rect(x - 4, y - h - 5, w + 8, h + 5), -1, -1, .12, -.12)
    for q in range(4): plank(L, x + q * w // 4, y - h, w // 4, h, m, .34, int(r.integers(1e6)), vert=True)
    for q in (.2, .7): L.put(L.rect(x, y - h + h * q, w, 3), 'metal', .34)
    L.put(L.rect(x - 6, y - 4, w + 12, 4), 'white', .42); hx, hy = x + w - 7, y - h * .48; L.put(L.ell(hx, hy, 2, 2), 'metal', .8)
    k = L.ell(hx, hy + 8, 5, 7) & ~L.ell(hx, hy + 8, 3.4, 5.4); L.put(k, ('red', 'jean', 'wood')[i % 3], .55); L.put(L.rect(hx - 1, hy + 15, 3, 3), 'glow', .55)   # a dog's collar over the handle, with its tag
def _window(L, r, x, y, w, h, i):
    L.put(L.rect(x - 4, y - 4, w + 8, h + 8), 'wood2', .44); L.rim(L.rect(x - 4, y - 4, w + 8, h + 8), -1, -1, .16, -.2); k = L.rect(x, y, w, h); L.put(k, 'void', .34)
    g = streaks(L.m.shape, 50 + i, 8, 26, keep=.3); u = (L.yy + (3 * np.sin(L.xx * .3 + i)).astype(int)) % 7 < 2; L.add(k & (g > .3), .22); L.add(k & u, .10)   # black paint, put on in a hurry: brush marks
    for q in range(3): a = x + int(r.integers(2, w - 2)); L.put(L.rect(a, y + h, 1, int(r.integers(4, 15))), 'void', .3)                                  # and it ran
    L.put(L.rect(x + w // 2 - 1, y, 2, h), 'wood2', .40); L.put(L.rect(x, y + h // 2 - 1, w, 2), 'wood2', .40); L.put(L.rect(x - 7, y + h + 4, w + 14, 4), 'white', .46); L.add(L.rect(x - 7, y + h + 7, w + 14, 1), -.2)
@cached
def _houses():
    L = Layer(P, 260); r = np.random.default_rng(12); x = 0; i = 0; big = blobs(L.m.shape, 2, 40, 3); fine = blobs(L.m.shape, 3, 5, 2)
    while x < P:
        w = min(int(r.integers(170, 250)), P - x); w = P - x if P - x - w < 150 else w; mat = ('white', 'pale', 'wood2', 'paper', 'plum')[i % 5]; b = (.42, .46, .44, .34, .46)[i % 5]; k = L.rect(x, -PAD, w, KERB + PAD)
        L.put(k, mat, np.clip(b + .07 * big + .05 * fine, 0, 1))
        if i % 2 == 0:   # plaster fallen off: bricks
            hole = k & (big + .5 * fine > .78); br = ((L.yy.astype(int) % 6 == 0) | ((L.xx.astype(int) + (L.yy.astype(int) // 6 % 2) * 6) % 12 == 0)); L.put(hole, 'wood', np.where(br, .16, .36 + .05 * fine)); e = hole & ~sh(hole, 1, 1); L.add(e, -.18)
        L.add(L.rect(x, -PAD, 2, 300) & k, -.24); L.add(L.rect(x + 2, -PAD, 1, 300) & k, .12)
        st = L.rect(x, KERB - 26, w, 26); L.put(st, 'white', np.clip(.30 + .06 * fine, 0, 1)); q = st & (((L.xx.astype(int) + (L.yy.astype(int) // 13 % 2) * 11) % 24 == 0) | (L.yy.astype(int) % 13 == 1)); L.add(q, -.14); L.add(L.rect(x, KERB - 26, w, 1), .16)
        d = x + int(r.integers(22, 40)); 
        for wx in range(d + 66, x + w - 44, 62): _window(L, r, wx, 74, 36, 58, i * 7 + wx)
        for wx in range(x + 24, x + w - 40, 66): _window(L, r, wx, -30, 34, 52, i * 5 + wx)
        _door(L, r, d, KERB, 38, 92, i); L.add(k & (L.yy > KERB - 40), np.clip(-(L.yy - KERB + 40) / 260, -.2, 0)); L.put(L.rect(x + w - 9, -PAD, 4, KERB), 'metal', .36); L.add(L.rect(x + w - 9, -PAD, 1, KERB), .14); x += w; i += 1
    return L
@lru_cache(1)
def houses(): L = _houses(); c = np.s_[PAD:PAD + H, PAD:PAD + P]; m, s = L.m[c], L.s[c]; n = V.normals(s, 1.1); return [np.hstack([q, q[:, :W]]) for q in (m, s, *n)]
@lru_cache(1)
def _cobble():   # road in perspective, one round of P px at the wall; a stone, its height, damp
    y = np.arange(KERB, H)[:, None]; z = 1 / (y - KERB + 46.) * 46; return y, z
def ground(cam):
    y, z = _cobble(); x = (np.arange(W)[None] - 240) * z + 240 + cam; v = z * 260; row = np.floor(v / 5.2); u = x / 11 + .5 * (row % 2); c = np.floor(u); f, g = u - c, v / 5.2 - row
    h_ = np.modf(np.abs(np.sin(c * 12.9898 + row * 78.233) * 43758.5453))[0]; e = np.minimum(np.minimum(f, 1 - f) * 11, np.minimum(g, 1 - g) * 5.2 * 1.3); s = np.where(e < .9, .10, .34 + .13 * (h_ - .5) + .05 * np.clip(3 - e, 0, 3)); wet = np.clip((np.sin(x * .021) + np.sin(x * .013 + v * .06) - .7) * 1.4, 0, 1)
    return s, wet, np.where(e < 1.6, np.sign(f - .5) * .5, 0) + (h_ - .5) * .5
def lampx(cam, gap=330, off=150): n0 = int((cam + 240 - off) // gap); return [(n, off + n * gap - cam) for n in range(n0 - 1, n0 + 3)]
def wallshadow(sprites):   # [(mask HxW, dx, dy, zoom)]: silhouettes thrown onto the house fronts by a light behind the camera
    o = np.zeros((H, W), bool)
    for k, dx, dy, z in sprites:
        ys, xs = np.nonzero(k)
        if not len(ys): continue
        cx, cy = (xs.min() + xs.max()) / 2, ys.max(); a = np.round((YY - cy - dy) / z + cy).astype(int); b = np.round((XX - cx - dx) / z + cx).astype(int); g = (a >= 0) & (a < H) & (b >= 0) & (b < W); o[g] |= k[a[g], b[g]]
    return o
def sprite(L): return compose([(L, 0, 0, 1.)]), L.m[PAD:PAD + H, PAD:PAD + W] > 0
@lru_cache(300)
def _wren(k, pose, z):   # Wren on his skeleton, z times his size -> materials, shades, ground point (0, 0)
    L = B.figure(*k, face=pose); ys, xs = np.flatnonzero((L.m > 0).any(1)), np.flatnonzero((L.m > 0).any(0)); c = np.s_[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]; m, s = L.m[c], L.s[c]; h, w = m.shape
    a, b = np.minimum((np.arange(round(h * z)) / z).astype(int), h - 1), np.minimum((np.arange(round(w * z)) / z).astype(int), w - 1); return m[a][:, b], s[a][:, b], round((xs[0] - PAD - 118) * z), round((ys[0] - PAD - 363) * z)
def put_wren(L, x, y, k, pose='look', z=ZW, li=1.):
    m, s, dx, dy = _wren(k, pose, z); x, y = int(round(x + dx)) + PAD, int(round(y + dy)) + PAD; hh, ww = L.m.shape; y0, y1, x0, x1 = max(0, y), min(hh, y + m.shape[0]), max(0, x), min(ww, x + m.shape[1])
    if y1 > y0 and x1 > x0: c = np.s_[y0 - y:y1 - y, x0 - x:x1 - x]; q = m[c] > 0; L.m[y0:y1, x0:x1][q] = m[c][q]; L.s[y0:y1, x0:x1][q] = np.clip(s[c][q] * li, 0, 1); L.e[y0:y1, x0:x1][q] = 0
    return L
def street(cam, t, back=None, front=None, shade=None, li=1., on=lambda n: 1., night=.20, blur=0):
    """back, front = Layers of the figures (Whistler, Wren); shade = mask of what falls on the house fronts; on(n) = lamp n burns"""
    V.begin(); m, s, nx, ny = houses(); c = int(cam) % P; m, s, nx, ny = (q[:, c:c + W] for q in (m, s, nx, ny)); img = np.zeros((H, W, 3), np.uint8); lit = np.zeros((H, W), np.float32)
    f = lambda n: float(on(n)) * (1 - .05 * (np.sin(t * 23 + n * 4) > .93))
    for n, x in lampx(cam): a = f(n); d = np.hypot((XX - x) / 175, (YY - 70) / 150); lit += a * np.clip(1.12 - d, 0, 1) ** 1.2 * V.facing((nx, ny), x, 60)
    dark = V.soft(shade, 1.6) if shade is not None else 0.; l = lit * (1 - .86 * dark); k = YY < KERB; v = s * (night * 2.0 + 1.05 * np.minimum(l, 1.25)) * li; ao = 1 - .45 * np.clip((YY - KERB + 16) / 16, 0, 1); q = np.clip(np.floor(v * ao * 8 + (BAYER - .5) * .3), 0, 7).astype(np.uint8); img[k] = RAMP[m, q][k]
    g, wet, e = ground(cam); lg = np.zeros((H - KERB, W), np.float32); y = np.arange(KERB, H)[:, None]; st = np.zeros_like(lg)
    for n, x in lampx(cam):
        a = f(n); px = 240 + (x - 240) * 1.12; d = np.hypot((np.arange(W)[None] - px) / 190, (y - 222) / 62); lg += a * np.clip(1.15 - d, 0, 1) ** 1.1 * np.clip(1 + e * .5 * np.sign(px - np.arange(W)[None]), .5, 1.4); st += a * np.exp(-np.abs(np.arange(W)[None] - px - 2 * np.sin(y * .9 + 3 * np.sin(y * .23))) / (7 + .1 * (y - KERB))) * np.exp(-(y - KERB) / 60.)
    for L in (back, front):   # the dark under them
        if L is not None:
            K = L.m[PAD:PAD + H, PAD:PAD + W] > 0; b = K[LINE - 16:LINE + 6].any(0) if K.any() else np.zeros(W, bool); w = np.convolve(b, np.ones(9) / 9, 'same')[None]; lg *= 1 - .6 * w * np.exp(-((y - LINE - 1) / 6.) ** 2)
    v = g * (night * 1.7 + 1.35 * np.minimum(lg, 1.2)) * li; q = np.clip(np.floor(v * 8 + (BAYER[KERB:] - .5) * .3), 0, 7).astype(np.uint8); img[KERB:] = RAMP[MATS['road'], q]; img = V.mirror(img, KERB + 3, np.vstack([np.zeros((KERB, W), np.float32), wet.astype(np.float32)]), 1.3, .42)
    a = np.zeros((H, W), np.float32); a[KERB:] = st * (.10 + .5 * wet) * li; img = V.air(img, a)
    for n, x in lampx(cam):   # iron arms on the walls with a glass lamp
        if -80 < x < W + 80: X = int(x); c = (10, 14, 22); img[34:38, max(0, X - 16):max(0, X + 3)] = c; img[24:50, max(0, X - 18):max(0, X - 15)] = c; img[38:41, max(0, X - 7):max(0, X + 8)] = c; img[41:52, max(0, X - 5):max(0, X + 6)] = (250, 214, 130) if f(n) > .1 else (40, 48, 56); img = V.lamp(img, X, 48, 60, .55 * f(n) * li, 5, t, cone=0, h=8); img = V.air(img, V.beam(X, 48, .09 * f(n) * li, t, end=LINE + 10))
    if blur: k = np.arange(-blur, blur + 1); img = np.mean([img[:, np.clip(np.arange(W) + q, 0, W - 1)] for q in k[::2]], 0).astype(np.uint8)
    for L in (back, front):
        if L is not None:
            near = max([f(n) * np.clip(1.15 - abs(x - 240) / 330, 0, 1) for n, x in lampx(cam)] + [0]); lm = night * 1.9 + .95 * sum(f(n) * np.clip(1.1 - np.hypot((XX - x) / 210, (YY - 60) / 230), 0, 1) for n, x in lampx(cam)); i = compose([(L, 0, 0, np.clip(lm, 0, 1.15) * li)]); q = L.m[PAD:PAD + H, PAD:PAD + W] > 0; img[q] = i[q]
    return V.grade(img)
def fore(img, cam, seed=0):   # posts that tear past right in front of the lens
    for i in range(-1, 3):
        x = (i * 610 + 260 - cam * 1.9) % 1830 - 200; u = np.abs(XX - x) / 17
        if x < W + 40: k = (u < 1) | (BAYER > (u - 1) * 2.2) & (u < 1.45); img[k] = (4, 7, 13)
    return img
def chase(t, T, x0=330, gap0=255, gap1=150, speed=250):   # both of them, flat out, from left to right
    cam = 400 + speed * t; F, W_ = Layer(), Layer(); k = speed * t / 11.5 / ZW % 8; wx = x0 + 6 * np.sin(t * 2); gx = wx - (gap0 + (gap1 - gap0) * ease(t / T)) + 7 * np.sin(t * 5)
    Wh.crawl(W_, gx, LINE - 3, .66, speed * t / (Wh.STRIDE * .66) * 1.0, look=-10, light=(-.2, -.95), li=1.05); outline(W_); put_wren(F, wx, LINE + 3, B.key(1, B.run(k, 19)), 'scared' if int(t * 10) % 14 < 6 else 'look')
    K = lambda L: L.m[PAD:PAD + H, PAD:PAD + W] > 0; s = wallshadow([(K(F), 26, -26, 1.12), (K(W_), 34, -30, 1.25)]); return fore(street(cam, t, W_, F, s), cam)
if __name__ == '__main__': [Image.fromarray(up(chase(int(i) / FPS, 5.), 2)).save(f'{sys.argv[1]}/{int(i):04d}.png') for i in sys.argv[2:]]
