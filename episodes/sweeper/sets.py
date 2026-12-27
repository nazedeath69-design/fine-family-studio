# The places: temple courtyard in snow (night, lanterns), the training peak. World X in units, s px a unit, ground line GY.
from cast import *
GY = 236; HZ = 176                                     # row the soles stand on; far edge of the courtyard
def cap(L, k, h, seed=1):   # snow lying on the top edge of a shape
    n = blobs(L.m.shape, seed, 9, 2); o = np.zeros_like(k)
    for i in range(1, h + 1): o |= k & ~sh(k, 0, i) & (n > -1 + 1.6 * (i - 1) / h)
    L.put(o | sh(k & ~sh(k, 0, 1), 0, -1), 'bus', .80); L.add(o & sh(o, 0, -1) & ~sh(o, 0, 1), .1)
@lru_cache(4)
def sky():   # night sky, two ranges of peaks; the big one is separate, because it will be cut
    A_, B_ = Layer(W + 120, H), Layer(W + 120, H); n = blobs(A_.m.shape, 5, 60, 3); A_.put(A_.yy > -99, 'sky', np.clip(.10 + .0024 * A_.yy + .07 * n, 0, 1)); r = np.random.default_rng(2)
    for _ in range(70): x, y = r.integers(0, W + 120), r.integers(0, 110); A_.put(A_.rect(x, y, 1, 1), 'white', .6, r.uniform(.3, .75))
    def peak(L, pts, mat, b, seed):
        k = L.poly([*pts, (pts[-1][0], 300), (pts[0][0], 300)]); g = blobs(L.m.shape, seed, 14, 3); L.put(k, mat, np.clip(b + .10 * g - .0006 * L.yy, .05, .95)); top = np.interp(L.xx[0], *zip(*pts)); d = L.yy - top[None]; sn = k & (d < 34 + 26 * g) ; lit_ = np.gradient(top)[None] < 0; L.put(sn, 'bus', np.where(lit_, .46, .60) + .05 * g); L.put(k & ~sn & (np.abs(g) < .06), mat, b - .14)
    peak(A_, [(-30, 150), (30, 118), (70, 134), (130, 92), (180, 126), (250, 100), (330, 128), (400, 96), (450, 122), (520, 88), (640, 140)], 'fog1', .30, 8)
    peak(B_, [(120, 190), (190, 128), (222, 112), (262, 58), (292, 22), (306, 30), (330, 66), (366, 84), (402, 128), (480, 186)], 'fog2', .34, 11); return A_, B_
def view(par=0., cut=0., t=0., li=1., moon=(92, 46)):   # cut 0..1: the top of the mountain slides off along one clean line, and the clouds open behind it
    A_, B_ = sky(); dx = -60 - par; up_ = B_.copy(); lo = B_.copy(); ln = 96 + .30 * (B_.xx - 290); up_.m[B_.yy > ln] = 0; lo.m[(B_.yy <= ln) if cut > 0 else B_.yy < -99] = 0; img = compose([(A_, dx * .6, 0, li), (lo, dx, 0, li)] + ([(up_, dx + 62 * cut, 19 * cut + 26 * cut ** 3, li)] if cut > 0 else []))
    mx, my = moon; d = np.hypot(XX - mx, YY - my); img = V.air(img, .5 * np.clip(1 - d / 120, 0, 1) ** 2, np.array((.45, .72, .9), np.float32)); img[d < 15] = (238, 236, 214); img[(d < 15) & (np.hypot(XX - mx - 5, YY - my + 3) > 14)] = (200, 210, 204); return img
@cached
def _hall():
    L = Layer(1000, H); n = blobs(L.m.shape, 3, 7, 2); w = L.rect(-PAD, 120, 1100, 60); L.put(w, 'white', np.clip(.36 + .05 * n, 0, 1)); L.put(L.rect(-PAD, 164, 1100, 14), 'metal', .30 + .04 * n); k = L.rect(-PAD, 108, 1100, 12); L.put(k, 'roof', .40 + .1 * ((L.xx.astype(int) % 7) < 2)); cap(L, k, 5, 4)
    L.put(L.rect(270, 92, 420, 86), 'wood', .30 + .03 * n)                                              # the great hall
    for x in range(290, 680, 65):
        q = L.rect(x + 8, 112, 46, 50); L.put(q, 'glow', .30 + .03 * n, .30); 
        for a in range(0, 47, 9): L.put(L.rect(x + 8 + a, 112, 1, 50), 'wood', .2)
        for a in range(0, 51, 10): L.put(L.rect(x + 8, 112 + a, 46, 1), 'wood', .2)
    for x in range(272, 700, 65): c = L.rect(x, 92, 11, 86); L.put(c, 'red', .46); L.add(L.rect(x, 92, 3, 86), -.14); L.add(L.rect(x + 7, 92, 2, 86), .12); L.put(L.rect(x - 2, 170, 15, 8), 'metal', .42)
    def roof(x0, x1, y0, y1, seed): k = shape(L, [(x0 - 26, y1 - 9), (x0 + 14, y1 - 6), (x0 + 60, y0 + 6), (x0 + 74, y0), (x1 - 74, y0), (x1 - 60, y0 + 6), (x1 - 14, y1 - 6), (x1 + 26, y1 - 9), (x1 + 6, y1 + 3), ((x0 + x1) / 2, y1 + 5), (x0 - 6, y1 + 3)]); L.put(k, 'roof', np.clip(.40 + .10 * np.sin(L.xx * .9) + .03 * n, 0, 1)); L.put(k & ~sh(k, 0, -3), 'wood', .40); cap(L, k, 16, seed)
    roof(262, 698, 50, 94, 6); L.put(L.rect(380, 38, 200, 14), 'wood', .30); roof(352, 608, 8, 40, 7)
    for x in (60, 170, 780, 890):   # stone lanterns before the wall
        L.put(L.rect(x - 4, 150, 8, 32), 'metal', .46); L.put(L.rect(x - 10, 134, 20, 16), 'metal', .40); L.put(L.rect(x - 6, 137, 12, 11), 'glow', .8, .85); k = L.poly([(x - 15, 134), (x, 124), (x + 15, 134)]); L.put(k, 'metal', .42); cap(L, k, 3, x)
    return L
hall = lru_cache(1)(_hall); LANT = [60, 170, 272, 402, 562, 692, 780, 890]
def snowground(cx, s, prints=(), swept=None, seed=0):   # snow in perspective -> shade field below HZ; prints [(X, row, half length, depth)], swept = (X0, X1, k): blown bare
    y = np.arange(HZ, H)[:, None].astype(np.float32); z = (GY - HZ + 34) / (y - HZ + 34.); x = (np.arange(W)[None] - 240) / s * z + cx; v = z * 90
    g = .60 + .045 * np.sin(x * .09 + 2 * np.sin(v * .07)) + .04 * np.sin(x * .23 + v * .3) + .03 * np.sin(v * .6 + 3 * np.sin(x * .05)); g = np.broadcast_to(g, (H - HZ, W)).copy()
    if swept: X0, X1, k = swept; e = (x > X0) & (x < X1) & (np.abs(y - GY - 1) < 3 + 13 * k * np.clip((x - X0) / 40, 0, 1)); st = .30 + .06 * ((np.floor(x / 14 + .5 * np.floor(v / 14)) % 2)); g = np.where(e, st, g); g[sh(e, 0, 2) & ~e] = .92
    for X, row, a, dp in prints: zz = (GY - HZ + 34) / (row - HZ + 34.); c = (X - cx) * s / zz + 240; q = ((np.arange(W)[None] - c) / a) ** 2 + ((y - row) / max(1., a * .28)) ** 2; g[(q < 1.9) & (y > row)] += .10; g[q < 1] = .34 - .06 * dp
    return g
def court(cx, s, t, prints=(), swept=None, cut=0., li=1., blur=0., par=.42, dy=0):   # the whole empty courtyard. -> picture (lamps still to be graded), light field for the figures
    V.begin(); img = view(cx * s * .10, cut, t, li, (34, 26)); z = max(1, s / 1.3); L = hall(); x0 = 480 + cx * par * 1.3; m, ss, e = (q[PAD:PAD + H, PAD:PAD + 1000] for q in (L.m, L.s, L.e)); ix = np.clip(((np.arange(W) - 240) / z + x0).astype(int), 0, 999); iy = np.clip(((np.arange(H) - HZ) / z + HZ + 2).astype(int), 0, H - 1); m, ss, e = (q[iy][:, ix] for q in (m, ss, e))
    lx = [(240 + (u - x0) * z, HZ + 2 + (142 - HZ) * z) for u in LANT]; fl = lambda i: 1 - .06 * (np.sin(t * 11 + i * 5) > .8); wm = sum(fl(i) * np.clip(1 - np.hypot(XX - a, YY - b) / (95 * z), 0, 1) ** 1.4 for i, (a, b) in enumerate(lx)); v = np.maximum(ss * (.62 + .75 * np.minimum(wm, 1.2)) * li, e * li); q = np.clip(np.floor(v * 8 + (BAYER - .5) * .3), 0, 7).astype(int); k = (m > 0) & (YY < HZ + 4); img[k] = RAMP[m, q][k]
    g = snowground(cx, s, prints, swept); y = np.arange(HZ, H)[:, None]; lg = sum(fl(i) * np.clip(1 - np.hypot((np.arange(W)[None] - a) / (120 * z), (y - HZ - 8) / 54), 0, 1) for i, (a, b) in enumerate(lx)); v = g * (.62 + .52 * np.minimum(lg, 1)) * li; q = np.clip(np.floor(v * 8 + (BAYER[HZ:] - .5) * .35), 0, 7).astype(int); img[HZ:] = RAMP[MATS['bus'], q]
    for i, (a, b) in enumerate(lx):
        if LANT[i] in (60, 170, 780, 890) and -60 < a < W + 60: img = V.lamp(img, int(a), int(b), 50, .42 * fl(i) * li, 5, t, cone=0, h=8)
    if blur: img = np.asarray(Image.fromarray(img).filter(ImageFilter.GaussianBlur(blur))).copy()
    return img, np.clip(.86 + .28 * np.minimum(sum(np.clip(1 - np.abs(XX - a) / 170, 0, 1) for a, b in lx), 1), 0, 1.12) * li
from PIL import ImageFilter
_r = np.random.default_rng(8); FL = [(_r.uniform(0, 900), _r.uniform(0, 300), _r.uniform(.75, 1.25), _r.uniform(0, 6.3)) for _ in range(130)]
def snow(img, t, cam=0., wind=8., lift_=0.):   # three depths; lift_ > 0: the flakes hang and rise
    o = img.copy()
    for i, (x, y, k, f) in enumerate(FL):
        d = 0 if i < 70 else 1 if i < 120 else 2; n = (1, 2, 4)[d]; a = int((x - cam * (.5, 1.2, 2.2)[d] - t * wind * (1, 1.6, 3)[d] * k + (2, 4, 7)[d] * np.sin(t * 1.3 * k + f)) % 560 - 40); b = int((y + t * (20, 38, 84)[d] * k * (1 - 1.5 * lift_)) % 300 - 15)
        if a < 0 or b < 0 or a + n > W or b + n > H: continue
        c = np.array((178, 200, 204)) * (.62, .95, .8)[d]; g = o[b:b + n, a:a + n]; g[:] = g * .55 + c * .45 if d == 2 else np.maximum(g, c.astype(np.uint8))
    return o
def put(img, L, li=1., under=None):   # figures onto the picture; under = (x, y, rx): the dark where they stand
    for x, y, rx in under or (): img = V.contact(img, x, y, rx, 5, .5)
    q = seen(L); img = img.copy(); i = compose([(L, 0, 0, li)]); img[q] = i[q]; e = q & ~sh(q, 1, 1); img[e] = np.maximum(img[e], np.minimum(255, img[e] * .8 + np.array((26, 46, 56))).astype(np.uint8)); return img
def peakset(t, s=1.3, tone=0.):   # ledge high above the clouds, one boulder's worth of space
    V.begin(); img = view(20, 0, t, 1.); y = 150 + 10 * np.sin(XX * .02 + t * .15) + 5 * np.sin(XX * .06 - t * .3); c = np.clip((YY - y) / 40, 0, 1); f = np.floor(c * 5 + BAYER * .9) / 5; img = (img * (1 - .8 * f[..., None]) + np.array((98, 134, 150)) * .8 * f[..., None]).astype(np.uint8); L = Layer(); n = blobs(L.m.shape, 6, 12, 3)
    k = L.poly([(-30, 226), (60, 222), (180, 230), (330, 228), (420, 236), (452, 252), (470, 300), (-30, 300)]); L.put(k, 'metal', np.clip(.32 + .10 * n, 0, 1)); cap(L, k, 9, 3); return put(img, L)
