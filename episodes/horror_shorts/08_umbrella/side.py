import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../07_quiet', '../06_pole_41', '../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# Whistler Part 2 from the side: an open wet road, the lamps stand BEHIND him, so every shadow falls towards us over the asphalt. Wren and the people of rain all move on the skeleton (cast/body.py).
import road as R, wall as A, shadow as S, body as B, woods as G
from engine import light as V
from functools import lru_cache
from face import flick, go
from two import paste
Z = A.Z; spring = A.spring
HOR, EYE, Z0 = 195, 1.6, 1.6 * R.FO / 145; M = R.FO / Z0           # horizon; he walks Z0 metres away from us, there a metre is M = 90.6 px and the ground is row 340
ZL, HL, GAP = 5.4, 4.6, 6.2                                        # the lamps: how far away, how high, metres from one to the next
ZR = 4.75                                                          # the crash barrier between him and the lamps
row = lambda z, up=0.: HOR + (EYE - up) * R.FO / z                 # metres -> row on the screen
@lru_cache(1)
def _plane(): X, Zg = R.ground(HOR, EYE, 0.); return X, Zg, YY >= round(row(ZR - .10))
def _road(cx): X, Zg, g = _plane(); return asphalt(X + cx, Zg)
def asphalt(X, Zg):   # metres -> colour, water 0..1, which way it leans (twice)
    a = np.floor(X * 26); b = np.floor(Zg * 26); n = R._hash(a, b); o = np.array((66, 76, 92)) * (.84 + .17 * n)[..., None]
    q = np.sin(X * 1.7 + .6 * np.sin(Zg * 3.1)) * np.sin(Zg * 2.3 + .5 * np.sin(X * .9)) + .45 * np.sin(X * 4.3 + Zg * 5.) + .25 * np.sin(X * 9.1 - Zg * 7.); wet = np.clip((q - .42) * 2.6, 0, 1)   # water stands in the hollows
    patch = (np.sin(X * .83 + 2) > .82) & (Zg < 3.9); o[patch] *= .74; e = patch & ~(sh(patch, 1, 0) & sh(patch, 0, 1)); o[e] *= .6                                                   # tar where the road was mended
    crack = np.abs(Zg - 2.7 - .35 * np.sin(X * 1.1) - .14 * np.sin(X * 3.7) - .05 * np.sin(X * 11)) < .012 + .02 * R._hash(np.floor(X * 9), 3); crack |= (np.abs(X - np.round(X / 3.4) * 3.4 - .3 * np.sin(Zg * 3) - .1 * np.sin(Zg * 9)) < .011 * Zg / 2) & (Zg < 3.6); o[crack] *= .42
    line = (np.abs(Zg - 4.32) < .075) & (R._hash(np.floor(X * 11), np.floor(Zg * 34), 5) > .22); o[line] = np.array((150, 146, 128)); grit = (n > .965); o[grit] *= 1.15; return o, wet, (n - .5) * .8 * (1 - wet), (R._hash(a, b, 9) - .5) * .8 * (1 - wet)   # quiet speckles: they all move when he runs
@cached
def _rail():   # crash barrier: a bent steel band on posts, rust from the bolts, dents. One round = 4 posts
    P = 4 * 2 * 63; L = Layer(P, 90); y = 14
    for i in range(4): x = i * 126 + 60; L.put(L.rect(x, y - 4, 7, 70), 'metal', .42); L.add(L.rect(x, y - 4, 2, 70), .14); L.add(L.rect(x + 5, y - 4, 2, 70), -.16)
    c = L.xx * 2 * np.pi / P; d = 1.4 * np.sin(3 * c + 1) * (np.sin(c) > .3); v = (L.yy - y - d) / 19.; k = (v >= 0) & (v < 1); L.put(k, 'metal', np.clip(.60 + .20 * np.cos(v * 4 * np.pi) - .10 * v + .05 * streaks(L.m.shape, 7, 6, 30), 0, 1)); L.add(k & (v < .07), .16); L.add(k & (v > .93), -.25)
    for i in range(4): x = i * 126 + 63; q = L.ell(x, y + 9, 2, 2); L.add(q, .2); L.add(sh(q, 1, 1) & ~q, -.3); q = k & (np.abs(L.xx - x) < 3 + 2 * blobs(L.m.shape, 5 + i, 4)) & (L.yy > y + 10); L.put(q, 'roof', .58)   # rust
    q = k & (blobs(L.m.shape, 3, 7) > .72); L.add(q, -.13); return L
@lru_cache(1)
def _railc(): L = _rail(); c = np.s_[PAD:PAD + 90, PAD:L.m.shape[1] - PAD]; m, s = L.m[c], L.s[c]; return np.hstack([m, m]), np.hstack([s, s]), m.shape[1]
def cast(P, lx, off=200):   # P = everything that stands on his line, as one silhouette; its column off = left edge of the screen. The lamp at screen column lx (measured on his line) throws it towards us
    X, Zg, g = _plane(); t = np.maximum((ZL - Zg) / (ZL - Z0), 1e-3); r = np.round(341 - HL * (1 - 1 / np.maximum(t, 1.)) * M).astype(int); x = 135 + X * M; c = np.round(lx + (x - lx) / np.maximum(t, 1.) + off).astype(int)
    k = g & (t >= 1) & (r >= 0) & (r < P.shape[0]) & (c >= 0) & (c < P.shape[1]); o = np.zeros((H, W), bool); o[k] = P[r[k], c[k]]; return o
def empty(): return np.zeros((H, W + 400), bool)                   # stamp into it at screen x + 200, ground row 341
def view(t, cam, z=Z, me=None, him=None, people=(), dim=1., li=1., on=lambda n: 1., lamp0=0., rain=1., own=True, fx=None, air=None, mist=(110, 140)):
    """cam = px he has come; me = (screen x, zoom, body.key(...), pose); him = silhouette (see empty()) of shadows whose owners nobody sees; people = [dict(k=key, x=, a=how well the rain shows them, kind=, umb=0..1, tilt=)], drawn from the back;
    lamps stand at lamp0 + n * GAP; air = shadows on the lit mist between the trees (mask), mist = its middle; fx(img) paints what lies between the figures and the falling rain"""
    cx = cam / M; img = G.night(150, 300).copy(); G.slide(img, 0, cam * .10, 1., 48); img = G.fog(img, t, .6, 60, 260, 5); G.slide(img, 1, cam * .26 + 60, .95, 40); img = G.fog(img, t, .35, 150, 300, 8); f = flick(t) * li * dim
    if air is not None: d = np.floor(np.clip(1.2 - np.hypot((XX - mist[0]) / 230, (YY - mist[1]) / 210), 0, 1) * 9 + BAYER * .9)[..., None] / 9; img = img * (1 - .62 * d) + np.array((104, 138, 158)) * .62 * d; q = V.soft(air, 1.)[..., None]; img = (img * (1 - .88 * q) + np.array((5, 9, 16)) * .88 * q).astype(np.uint8)
    X, Zg, g = _plane(); o, wet, nx, ny = _road(cx); v = (YY >= 268) & ~g; u = np.floor((XX + cam * .62) / 2); img[v] = (np.array((20, 34, 34)) * (.6 + .8 * R._hash(u, np.floor(YY / 3), 2))[..., None])[v]; tuft = (YY < 268) & (YY > 268 - 9 * R._hash(u, 1, 4)); img[tuft] = (14, 24, 26)
    P = empty() if him is None else him.copy(); Pu = np.zeros((H, W), bool)
    if me and own: S.stamp(P, plain(*me[1:]), me[0] + 200, 341)
    for p in people:   # they have no shadow; what they carry has one
        if p.get('umb', 0) > .5 and p.get('shade', True): S.stamp(P, ushape(p.get('r', 46)), handle(p)[0] + 200, handle(p)[1])
    lit = np.zeros((H, W), np.float32); shade = np.zeros((H, W), np.float32); spec = np.zeros((H, W), np.float32); best = (0., 135.); n0 = round((cx - lamp0) / GAP)
    for n in (n0 - 1, n0, n0 + 1):
        xl = lamp0 + n * GAP - cx; a = float(on(n)); sx = 135 + xl * R.FO / ZL
        if not -330 < sx < W + 330 or a < .01: continue
        lx = 135 + xl * M; d = np.hypot(X - xl, (Zg - 4.0) * .72); pool = a * np.clip(1.16 - d / 3.6, 0, 1) ** .9 * np.clip(1 + .30 * (ny * .8 + nx * np.clip(X - xl, -1, 1) * -.5), .6, 1.4); q = cast(P, lx); m = V.soft(q, .7) * np.clip((420 - YY) / 80, 0, 1) + V.soft(q, 2.) * np.clip((YY - 340) / 80, 0, 1); w = float(np.clip(1.25 - abs(xl) / 4.2, 0, 1)); shade = np.maximum(shade, m * w); lit = np.maximum(lit, pool)
        jit = np.round(2.2 * np.sin(YY * .7 + t * 6 + 2 * np.sin(YY * .23))); s = np.exp(-np.abs(XX - sx - jit) / (5 + 10 * (1 - wet) + .05 * np.maximum(YY - 290, 0))) * np.clip((YY - 292) / 12, 0, 1) * np.exp(-np.maximum(YY - 300, 0) / 130); spec += a * s * (.16 + .62 * wet) * (.55 + .9 * R._hash(np.floor(XX / 2), np.floor(YY / 2) + np.floor(t * 12)))
        if a * w > best[0]: best = (a * w, lx)
    L = np.floor(np.clip(lit * (1 - .93 * shade), 0, 1) * 10 + (BAYER - .5) * .9) / 10; ao = 1 - .5 * np.exp(-np.maximum(YY - row(ZR), 0) / 7); c = o * (.17 + 1.12 * L * f)[..., None] * np.array((1.12, .98, .78)) * (ao * (1 - .42 * wet))[..., None] + np.array((5, 10, 18)); img[g] = np.clip(c, 0, 255).astype(np.uint8)[g]
    for n in (n0 - 1, n0, n0 + 1): img = post(img, 135 + (lamp0 + n * GAP - cx) * R.FO / ZL, float(on(n)) * f, t)
    m, s, Pw = _railc(); i = int(cam * R.FO / ZR / M) % Pw; y0 = round(row(ZR, .78)) - 14; m, s = m[:, i:i + W], s[:, i:i + W]; k = m > 0; q = np.zeros((90, W), np.float32)
    for n in (n0 - 1, n0, n0 + 1): sx = 135 + (lamp0 + n * GAP - cx) * R.FO / ZL; q = np.maximum(q, float(on(n)) * np.exp(-np.abs(np.arange(W) - sx) / 70)[None])
    top = k & ~sh(k, 0, 1); img[y0:y0 + 90][k] = RAMP[m, np.clip(np.floor((s * (.46 + .42 * q * f) + .30 * top * q * f) * 8 + (BAYER[:90] - .5) * .3), 0, 7).astype(np.uint8)][k]
    img = V.mirror(img, round(row(ZR)), wet * g * (1 - .5 * shade), 1.05, .5); img = V.air(img, spec * f * (1 - .85 * shade) * g)
    ring = _rings(t, cam) * g; img = V.air(img, ring * (.10 + .5 * lit) * .5, np.array((.6, .8, 1.), np.float32)); block = np.zeros((H, W), bool)
    for p in people:
        if p.get('front'): continue
        img, b = ghost_at(img, p, t, best[1]); block |= b
    if me: img = A.wren_at(img, me, best[1], .35 + .65 * best[0] * f, .96 * dim, 1., 1.5); k = np.zeros((H, W), bool); S.stamp(k, plain(*me[1:]), me[0], 341); e = k & ~sh(k, 0, 1); w = e & (R._hash(XX, np.floor(t * 14), 4) > .62); img[sh(w, 0, -1 - int(t * 14) % 3)] = (190, 212, 226); block |= k   # rain jumps off hat and shoulders
    for p in people:
        if p.get('front'): img, b = ghost_at(img, p, t, best[1]); block |= b
    if fx: img = fx(img)
    beam = sum((V.beam(135 + (lamp0 + n * GAP - cx) * R.FO / ZL, 28, float(on(n)) * f, t, .50, 260.) for n in (n0 - 1, n0, n0 + 1)), np.zeros((H, W), np.float32)); return R.drops(img, t, round(250 * rain), 3, block, .85, glow=beam)
def _rings(t, cam, n=70):   # drops hit the puddles: flat rings that widen
    o = np.zeros((H, W), np.float32); r = np.random.default_rng(4); x0, y0, p, s = r.uniform(0, 700, n), 300 + 170 * r.random(n) ** .8, r.random(n), r.uniform(1.6, 2.6, n)
    for a, y, q, v in zip(x0, y0, p, s):
        u = (t * v + q) % 1; k = (y - HOR) / 145; x = (a * 1.7 + 311 * int(t * v + q) - cam * k) % (W + 60) - 30; R0 = (3 + 9 * u) * k; yi, h = int(y), int(R0 * .4) + 2
        if not -20 < x < W + 20: continue
        c = np.s_[max(0, yi - h):min(H, yi + h + 1), max(0, int(x - R0) - 2):min(W, int(x + R0) + 3)]; d = np.hypot(XX[c] - x, (YY[c] - y) * 2.6); o[c] = np.maximum(o[c], (np.abs(d - R0) < .9) * (1 - u))
    return o
def post(img, sx, a, t):   # a lamp behind the barrier
    if not -90 < sx < W + 90: return img
    x, y = int(round(sx)), 28; img = img.copy(); img[y - 4:round(row(ZL)) - 4, max(0, x + 13):max(0, x + 17)] = (12, 19, 28); img[y - 4:round(row(ZL)) - 4, max(0, x + 13):max(0, x + 14)] = (44, 56, 62); img[y - 6:y - 3, max(0, x - 9):max(0, x + 17)] = (14, 22, 31); img[y - 3:y, max(0, x - 9):max(0, x + 8)] = np.array((30, 38, 48)) + (np.array((225, 198, 128)) * min(1, a)).astype(int); return V.lamp(img, x, y - 1, 70, .55 * a, 8, t, cone=.10, end=372)
@lru_cache(400)
def plain(z, q, pose):   # his silhouette in his own size, ground point (0, 0)
    m = A._spr(z, q, pose)[0] > 0; ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0)); return m[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1], xs[0] - 135, ys[0] - 340
@lru_cache(8)
def ushape(r):   # an umbrella as a shadow; (0, 0) = the hand that holds the stick
    m = np.zeros((2 * r + 20, 2 * r + 8), bool); y, x = np.ogrid[:m.shape[0], :m.shape[1]]; c = r + 4; h = r * .62; u = (x - c) / r; m |= (np.abs(u) <= 1) & (y >= h * (1 - np.sqrt(np.clip(1 - u ** 2, 0, 1)))) & (y <= h - r * .11 * np.abs(np.sin(np.pi * (u * 2.5 + .5)))); m |= (np.abs(x - c) < 2.2) & (y > h * .4) & (y < r * 1.75); return m, -c, -round(1.5 * r)
# ---------------------------------------------------------------- the people of rain, on the same skeleton
GZ = 1.42                                                          # grown-ups are taller than he is
KIND = {0: (1., 0), 1: (1., 1), 2: (.70, 0), 3: (.94, 0)}          # size, with a long coat
@lru_cache(600)
def person(k, kind=1, z=1.):   # body.key(...) -> silhouette with its ground point at (0, 0)
    sc, coat = KIND[kind]; sc *= GZ * z; q = 3; w, h = round(260 * z), round(230 * z); im = Image.new('L', (w * q, h * q)); d0 = ImageDraw.Draw(im); T = lambda p: ((130 * z + (p[0] - 118) * sc) * q, (210 * z - (B.GROUND + 7 - p[1]) * sc) * q)
    class D:
        def polygon(_, P, fill): d0.polygon([T(p) for p in P], fill=fill)
        def ellipse(_, b, fill): (x0, y0), (x1, y1) = T(b[:2]), T(b[2:]); d0.ellipse([x0, y0, x1, y1], fill=fill)
    d = D(); J = B.joints(*k); f = k[0]; L = lambda P, r: S._limb(d, P, r); g = dict(zip(B.N, k[1:]))
    for s in 'fn':
        a, b = J[s + 'h'], J[s + 'f']; kn, b = B.two(a, b, 19.9, 19.9, -f); L([a, kn, b], (6, 4.4, 3)); t = np.radians(g[s + 'fp']); L([b + (0, 3), b + np.array((f * 8.5 * np.cos(t), 3 + 8.5 * np.sin(t)))], (3, 2.2))
    hip, nk = np.array(J['hip']), np.array(J['neck']); L([nk + (0, 6), hip], (9, 8)); L([J['ns'], J['fs']], (5, 5))
    if coat: k0 = [B.two(J[s + 'h'], J[s + 'f'], 19.9, 19.9, -f)[0] for s in 'nf']; lo, hi = sorted((k0[0], k0[1]), key=lambda p: p[0]); d.polygon([tuple(p) for p in (nk + (-7, 12), nk + (7, 12), hip + (9, 0), hi + (6, 3), lo + (-6, 4), hip + (-9, 0))], 255)
    c = np.array(J['chin']) + (f * 1.5, -11); L([nk + (0, 2), c], (3.6, 3.6)); d.ellipse([*(c - (8, 10)), *(c + (8, 10))], 255)
    if coat: L([c + (-f * 4, -3), c + (-f * 7.5, 8)], (6.5, 4))       # her hair
    for s in 'fn': v = J[s + 'w'] - J[s + 'e']; v = v / max(1e-6, np.hypot(*v)); L([J[s + 's'], J[s + 'e'], J[s + 'w']], (4.6, 3.7, 2.8)); L([J[s + 'w'], J[s + 'w'] + v * 4], (3.2, 2.8)); L([J[s + 'w'] + v * 4, J[s + 'w'] + v * (11 if g['open'] * (1 if s == 'f' else -1) > .5 else 7)], (1.8, 1.1))
    return np.array(im.resize((w, h), Image.BOX)) > 110, -round(130 * z), -round(210 * z)
def hand(k, x, s='f', kind=1, z=1., y=341):   # where the hand of one of them is on the screen
    a, b = B.tip(k, s); q = GZ * z * KIND[kind][0]; return np.array((x + a * q, y - b * q))
def handle(p): return hand(p['k'], p['x'], 'n', p.get('kind', 1), p.get('z', 1.), p.get('y', 341))
def ghost_at(img, p, t, lx):
    y = p.get('y', 341); b = R.put_(person(p['k'], p.get('kind', 1), p.get('z', 1.)), p['x'], y); was = img; a = p.get('a', 1.); u = p.get('umb', 0); img = R.body(img, b, t, a, p.get('seed', 1), 2, p.get('pop', 0.)); e = b & ~sh(b, 0, 1) & ~sh(b, 0, 2); img[e] = np.clip(img[e] + np.array((70, 48, 16)) * a, 0, 255).astype(np.uint8)
    if 'show' in p: img = np.where(p['show'][..., None], img, was); b = b & p['show']
    if a > .3 and y == 341: img = V.contact(img, p['x'], 341, 24, 5, .22 * a)     # hardly anything: they have no shadow
    if u > 0:
        r = p.get('r', 46); hx, hy = handle(p); ti = p.get('tilt', 0.) + .03 * np.sin(t * 5); img = R.umbrella(img, hx, hy - 1.5 * r, r, 1.05, ti, a=u, lx=lx); img = R.curtain(img, hx, hy - 1.5 * r, r, t) if u > .5 else img; b = b | (R.dome(hx, hy - 1.5 * r, r) & (YY < 341) if u > .5 else b)
    return img, b
def spray(img, t, t0, x, y=341, n=26, side=1, seed=3, up=1., wide=1.):   # water thrown up: by a foot (side = where to), or falling apart
    r = np.random.default_rng(seed); u = t - t0
    for i in range(n):
        a, s = r.uniform(.15, 1.3), r.uniform(50, 170) * up; q = u - r.uniform(0, .10); px, py = x + side * np.cos(a) * s * q * wide + r.uniform(-4, 4), y - np.sin(a) * s * 1.5 * q + 330 * q * q
        if q > 0 and py < y + 6 and u < .7: G.dots(img, np.array([0, 0, 1])[:1 + i % 3] + int(px), np.array([0, 1, 0])[:1 + i % 3] + int(py), (206, 226, 238), .85)
    return img
# ---------------------------------------------------------------- the same road, looking along it
@lru_cache(4)
def _ahead(hor, eye, cx): X, Z_ = R.ground(hor, eye, cx); o, wet, nx, ny = asphalt(X * .9 + 3, Z_ * .55 + 1.1); r = np.abs(X) < R.SIDE; e = np.abs(np.abs(X) - R.SIDE + .2) < .07; o[e] = (150, 146, 128); k = (np.abs(X) < .07) & (Z_ % 2.4 < 1.3); o[k] = (168, 160, 134); v = np.abs(X) > R.SIDE; o[v] = (np.array((34, 54, 48)) * (.6 + .7 * R._hash(np.floor(X * 9), np.floor(Z_ * 3), 2))[..., None])[v]; return X, Z_, o, wet * r, ny * r
def ahead(t, cam, shade=None, lamps=R.LZ, back=0., dim=1.):   # -> picture. shade = mask on the road, back = how much the lamp behind us gives
    X, Zg, o, wet, ny = _ahead(*cam.key()); img = R._sky(int(t * 6), cam.hor).copy(); g = YY > cam.hor + 1; f = flick(t) * dim; lit = np.zeros((H, W), np.float32); spec = np.zeros((H, W), np.float32); m = np.zeros((H, W), np.float32) if shade is None else V.soft(shade, .9)
    for i, z in enumerate(lamps): lx = R.lampx(z); lit = np.maximum(lit, np.clip(1.12 - np.hypot(X - lx - 1.1, (Zg - z) * .8) / 3.7, 0, 1) ** .9); sx, sy = cam.at(lx + .75, z); jit = np.round(2 * np.sin(YY * .6 + t * 6)); spec += np.exp(-np.abs(XX - sx - jit) / (3 + 46 / z)) * np.clip((YY - sy) / 14, 0, 1) * np.exp(-np.maximum(YY - sy, 0) / (420 / z + 60)) * (.12 + .7 * wet) * (.5 + .9 * R._hash(np.floor(XX / 2), np.floor(YY / 2) + np.floor(t * 12)))
    lit = np.maximum(lit, back * np.clip(1.12 - np.hypot(X + .4, (Zg - 1.6) * .42) / 3.4, 0, 1)) * np.clip(1 + .3 * ny, .6, 1.4); L = np.floor(np.clip(lit * (1 - .92 * m), 0, 1) * 10 + (BAYER - .5) * .9) / 10; h = np.exp(-np.maximum(Zg - 7, 0) / 8)[..., None]
    q = (o * (.16 + 1.10 * L * f)[..., None] * np.array((1.12, .98, .78)) * (1 - .42 * wet)[..., None] + np.array((5, 10, 18))) * h + np.array((34, 58, 78)) * (1 - h); img[g] = np.clip(q, 0, 255).astype(np.uint8)[g]; img = V.air(img, spec * f * (1 - .85 * m) * g); ring = _rings(t, 0.) * g; img = V.air(img, ring * (.10 + .5 * lit) * .5, np.array((.6, .8, 1.), np.float32))
    d = np.exp(-((YY - cam.hor) / 26.) ** 2); img = (img * (1 - .62 * d[..., None]) + np.array((34, 58, 78)) * .62 * d[..., None]).astype(np.uint8)
    for z in lamps[::-1]:
        x, y = cam.at(R.lampx(z), z); y1 = cam.at(0, z, 4.6)[1]; w = max(1, round(18 / z)); c = tuple(int(v) for v in np.array((12, 18, 27)) * min(1, 8 / z) + np.array((26, 44, 62)) * max(0, 1 - 8 / z) * .6); xi, a, arm = int(x), int(max(0, y1)), int(.75 * R.FO / z); img[a:int(min(H, y)), max(0, xi - w):max(0, xi + w)] = c
        if y1 > -2: yi = int(y1); img[max(0, yi):max(0, yi + max(1, w)), max(0, xi):max(0, xi + arm)] = c; p, q_ = xi + int(arm * .55), xi + arm + 1; img = V.lamp(img, (p + q_) // 2, yi + w + 1, int(300 / z + 12), .5 * f * min(1, 7 / z), max(1, (q_ - p) // 2), t, cone=.10 * min(1, 6 / z), h=max(1, w), end=min(H, y + 20))
    return img
# ================================================================ the shots
def hold(p): return B.add(p, nhx=12 - p[B.I['nhx']], nhy=2 - p[B.I['nhy']])                                       # a hand on the stick
def points(p, k): p = hold(p); q = p.copy(); q[B.I['fhx']], q[B.I['fhy']], q[B.I['open']] = 25.5, -5, 1; return B.mix(p, q, k)
def sketch(fn, q=2):   # limbs in screen pixels -> silhouette for view(him=)
    im = Image.new('L', ((W + 400) * q, H * q)); d0 = ImageDraw.Draw(im)
    class D:
        def polygon(_, P, fill): d0.polygon([((x + 200) * q, y * q) for x, y in P], fill=fill)
        def ellipse(_, b, fill): d0.ellipse([(v + (200, 0)[i % 2]) * q for i, v in enumerate(b)], fill=fill)
    fn(D()); return np.array(im.resize((W + 400, H), Image.BOX)) > 110
def soft_bg(t, cam=300, lamp0=1.2, air=None, mist=(150, 170)): return np.clip(A.blur(view(t, cam, lamp0=lamp0, rain=.4, air=empty()[:, :W] if air is None else air, mist=mist)) * 1.25, 0, 255).astype(np.uint8)
def face_and_it(t, a, look, fear, hatx, k=1., tilt=0., turn=4, sh_=(0, 0)):   # the first picture, and the last: his face; beside him the umbrella; a = how well the rain shows who holds it. hatx = px the hat behind him is away from its place
    m = np.zeros((H, W), bool); S.stamp(m, S.whistler(1.0, 0., still=1., lean=54, head=22, reach=(20, 60)), -58 + hatx, 332 + round(2 * np.sin(t * 2))); bg = view(t, 262, lamp0=5.1, rain=.7, own=False, air=m, mist=(60, 120))
    p = dict(k=B.key(-1, points(B.add(B.STAND, shrug=.6 * np.sin(t * 2)), k)), x=214, y=412, z=1.25, a=a, umb=1., r=62, tilt=tilt, seed=1); bg, b = ghost_at(bg, p, t, 150)
    return R.drops(paste(bg, A.act(A.scared(t, (1.0, -54, 60), look, fear, 60, 236, .97, turn=turn), sh_, (0, -.5 * sh_[1]))), t, 120, 5, None, .8)
def open_(t, T):   # somebody made of rain points at him, and before he can blink there is only the umbrella; it turns to him
    u = t / T; j = go(u, .44, .56); return face_and_it(t, 1. - .86 * go(t, .30, .62), 4 + 2 * j, .85 + .15 * j, -26 * go(u, .05, .8), 1., .16 * go(u, .30, .48) - .05 * go(u, .55, .75), sh_=(-5 * j + 2 * spring(t, .44 * T), 2 * j))
def somebody(t, T):   # close: the rain runs off a head, a shoulder, an arm; and the arm moves
    u = t / T; a = go(u, .02, .55); p = dict(k=B.key(-1, points(B.add(B.STAND, shrug=.6 * np.sin(t * 3)), .55 * go(u, .60, .92))), x=140, y=590, z=2.15, a=1., umb=1., r=112, tilt=.05 * np.sin(t * 1.6), kind=1, seed=2, show=YY < 150 + 340 * a, pop=.5 * (1 - a)); img, b = ghost_at(soft_bg(t), p, t, 60); return R.drops(img, t, 190, 9, b, .9)
def run_way(t): g = max(0., t - A.PUSH); return 300. * (g - .11 * (1 - np.exp(-g / .11)))
def follow(t, x, k0, a=.9, reach=0.): p = hold(B.run(k0, 12)); p = B.add(p, fhx=reach * (24 - p[B.I['fhx']]), fhy=reach * (-2 - p[B.I['fhy']]), open=1); return dict(k=B.key(1, p), x=x, a=a, umb=1., tilt=-.10, kind=1)
def dash(t, T):   # he starts back, sinks over the rear foot, and is off; it comes after him
    w = run_way(t); dn = go(t, 0, .11); fw = go(t, A.PUSH, A.PUSH + .10); p = B.mix(B.mix(A.startled(B.STAND, 9, 0), B.COIL, dn), B.run(A.K0 + w / (11.5 * Z), 27 - 10 * go(t, A.PUSH + .1, A.PUSH + .8)), fw); s = go(t, .22, .60); g = dict(k=B.key(1, points(B.STAND, 1.)), x=52 - w, a=.9, umb=1.) if s <= 0 else follow(t, 52 - w + 250 * (t - .22) * s, w / 15., .9)
    return view(t, w + 60, me=(178, Z, B.key(1, p), 'scared' if t < A.PUSH - .03 else 'alone'), people=[g], lamp0=1.0, fx=lambda i: spray(i, t, A.PUSH + .03, 160, side=-1, n=22))
LOOK = (.30, .56, .80)                                            # flee: he looks back, and it is nearer
def flee(t, T):
    u = t / T; w = 300 * t + 200; x = -14 + sum(d * go(u, l - .07, l + .05) for l, d in zip(LOOK, (22, 26, 28))) + 3 * np.sin(t * 7); back = any(l - .05 < u < l + .09 for l in LOOK); k = w / (11.5 * Z); n = int(k // 4); f0 = (k - n * 4) * 11.5 * Z / 300
    return view(t, w, me=(192, Z, B.key(1, B.run(k, 17 + 3 * go(u, .8, .9))), 'look' if not back else 'scared'), people=[follow(t, x, w / 15. + 2, .95, go(u, .50, .86))], lamp0=2.0, fx=lambda i: spray(i, t, t - f0, 176, side=-1, n=14, seed=n, up=.75))
STOP = 28 / 30                                                    # front: two beats of running from nobody, then it is there
def front(t, T):   # he looks back once more: an empty road. And then it stands before him: heel down, he leans back over it, water flies
    v = 230.; t1 = STOP; pan = 58 * (1 - go(t, t1 - .42, t1 + .06)); g = float(np.clip(t - t1, 0, A.BRAKE)); w = v * (min(t, t1) + g - g * g / (2 * A.BRAKE)); W1 = v * (t1 + A.BRAKE / 2); p = A.stopping(t, t1, v, w); te = t1 + A.BRAKE
    if t >= t1:
        q = B.add(B.STAND, lean=-8, hx=-5, hy=5, shrug=4, nod=1); q[B.I['nfx']], q[B.I['ffx']] = 23.5 - v * A.BRAKE / 2 / Z, 9; q[B.I['nhx']:B.I['fhy'] + 1] = (6, 14, 18, 2); q[B.I['open']] = 1; p = B.mix(p, B.add(q, shrug=np.sin(t * 9)), go(t, te - .08, te + .16))
    return view(t, w + 500 - pan, me=(84 + pan, Z, B.key(1, p), 'alone' if t1 - .30 < t < t1 - .05 else 'scared'), people=[dict(k=B.key(-1, points(B.STAND, .0)), x=206 + pan + W1 - w, a=1., umb=1., tilt=.04 * np.sin(t * 2), pop=.4 * (1 - go(t, t1, te + .2)))], lamp0=6.9, fx=lambda i: spray(i, t, t1 + .03, 118 + pan, side=1, n=34, up=1.1))
UP = .42                                                          # point: the arm is up
def point(t, T):   # close, at eye level: a hand of rain comes up
    u = t / T; k = go(u, .06, UP) + .05 * spring(t, UP * T); h = go(u, UP + .1, .95); p = dict(k=B.key(-1, points(B.add(B.STAND, lean=5 * k), min(k, 1.03))), x=208, y=560 + 6 * h, z=1.95 + round(.15 * h, 2), a=1., umb=1., r=100, tilt=.05 * k, kind=1, seed=2); img, b = ghost_at(soft_bg(t, 520, 6.4), p, t, 60); return R.drops(img, t, 190, 9, b, .9)
TURN = .50                                                        # past: his eyes go where the finger goes
def past(t, T):   # his face, big: at the finger, and then at what is behind him
    u = t / T; a = go(u, TURN - .06, TURN + .06); h = go(u, TURN + .08, .98); zz = (1.3, round(172 - 135 * 1.3), -30); m = np.zeros((H, W), bool); S.stamp(m, S.whistler(1.25, 0., still=1., lean=50 + 4 * round(h * 12) / 12, head=round(22 * h), reach=(30, 60)), -222 + 104 * round(h * 24) / 24, 424); bg = soft_bg(t, 520, 9., m, (70, 120))
    return R.drops(paste(bg, A.act(A.scared(t, zz, 7 * (1 - a) - 8 * a, .6 + .4 * a, 150, 230, turn=5 * (1 - a) - 8 * a), (3 * spring(t, TURN * T, 1.6, 6), 3 * a), (0, -5 * a))), t, 110, 5, None, .8)
TAKE = .60                                                        # quiet: the long hand has the umbrella's shadow
def quiet(t, T):   # nobody whistles, and nobody is there. Then, from behind, the shadow of a hat; a long arm goes past him, stops short of the umbrella's shadow, draws back, and snatches it
    u = t / T; tn = .16 * T; c = go(u, .13, .36); g = .74 * go(u, .33, .45) - .16 * go(u, .48, .55) + .42 * go(u, TAKE - .03, TAKE); got = go(u, TAKE - .02, TAKE + .05); pull = go(u, TAKE + .08, 1.) ** 1.5; x = 136; gx = 222
    if t < tn: k = B.key(1, B.add(B.STAND, lean=-6, hx=-3, hy=4, shrug=4)); f = 'scared'
    else: h = np.clip((t - .36 * T) / .30, 0, 1); a = np.sin(np.pi * h); p = B.mix(B.add(B.STAND, lean=-4, shrug=4, hy=4), B.COWER, go(t, tn, tn + .25)); p = B.add(p, nfl=9 * a, ffl=9 * a, hy=-9 * a + 7 * np.sin(np.pi * np.clip((t - .36 * T - .30) / .22, 0, 1)), hx=1.1 * np.sin(t * 33)); k = B.key(-1, p); x += 12 * go(h, 0, 1); f = 'scared'
    q = dict(k=B.key(-1, points(B.STAND, 1.)), x=gx, a=1., umb=1., tilt=.05 * np.sin(t * 2) - .24 * got * (1 - .4 * pull), shade=pull < .04); m = empty(); ux, uy = 212 - 170 * pull, 178 - 14 * pull; S.stamp(m, ushape(54), ux + 200, uy); S.stamp(m, S.whistler(.84, 0., still=1., lean=round(40 + 14 * c), head=round(22 * c), reach=(20, 90)), -190 + 188 * c - 26 * pull + 200, 292)
    w = np.array((ux - 46, uy - 44)); e = np.array((-10. - 26 * pull, 176)); h2 = e + (w - e) * g
    if g > 0: m |= sketch(lambda d: (S._limb(d, [e - (40, 10), (e + h2) / 2 + (0, 20), h2], (10, 7, 5.5)), S._hand(d, h2, -10 - 5 * np.sin(t * 9) * (1 - got), .05 - .75 * round(got, 1), -1.1, 44)))
    return view(t, 500, me=(x, Z, k, f), people=[q], air=m[:, 200:200 + W], lamp0=6.35, li=1.15)
VANISH = .30                                                      # gone
def gone(t, T):   # and the umbrella isn't there any more; the water that lay on it falls, and the rain hits whoever is left
    u = t / T; tv = VANISH * T; f = u < VANISH; d = t - tv; p = dict(k=B.key(-1, B.add(points(B.STAND, 1 - .75 * go(u, VANISH, .75)), nod=5 * go(u, VANISH + .05, .8), shrug=5 * go(u, VANISH, VANISH + .1))), x=150, y=500, z=1.62, a=1. if f else .95, umb=float(f), r=84, tilt=-.20 * go(u, .05, VANISH), kind=1, seed=2, pop=0. if f else .8 * np.exp(-d * 3)); img, b = ghost_at(soft_bg(t, 520, 6.4), p, t, 60)
    if d > 0:
        r = np.random.default_rng(2); hx, hy = handle(dict(p, k=B.key(-1, points(B.STAND, 1.)))); n = 170; a = r.uniform(-1, 1, n); x = hx + a * 84 * (1 + .25 * d); y = hy - 1.5 * 84 + 52 * (1 - np.sqrt(1 - a * a)) + r.uniform(0, 12, n) + r.uniform(.7, 1.1, n) * 420 * d * d; q = y < H - 2
        for j in range(4): G.dots(img, x[q].astype(int), np.minimum(H - 1, y[q].astype(int) + j), (214, 232, 242) if j else (170, 200, 220), .85)
    return R.drops(img, t, 200, 9, b, .9)
FADE = .50                                                        # nobody: he puts it in his sack; and then she can't be seen
def nobody(t, T):
    u = t / T; k = go(u, .02, .40); b = go(u, .50, .98); a = 1 - .94 * go(u, FADE, FADE + .30); m = empty(); S.stamp(m, S.whistler(.86, 0., still=1., lean=round(48 - 12 * k + 26 * b, 1), head=round(20 * b), reach=(90 - round(150 * k) + round(200 * b), 150 + round(70 * k) - round(80 * b)), curl=round(.8 - .7 * b, 1), sack=round(10 * spring(t, .38 * T, 1.2, 2.5))), 30 + 200, 296)
    if k < 1: S.stamp(m, ushape(max(7, round(50 * (1 - .85 * k)))), 104 - 100 * k + 200, 172 - 30 * k)
    g = dict(k=B.key(-1, B.add(B.STAND, nod=4 * go(u, .3, .5), nhx=1, fhx=3 * go(u, .4, .6))), x=226, a=a, kind=1, seed=2)
    return view(t, 560, me=(150, Z, B.key(1 if u > .42 else -1, B.add(B.mix(B.COWER, B.add(B.STAND, lean=-5, hy=5, shrug=4), go(u, .36, .52)), hx=.8 * np.sin(t * 31))), 'scared'), people=[g], air=m[:, 200:200 + W], lamp0=6.95, li=1.1, rain=.35 + .65 * a)
HARD, ALL = .06, .60                                              # many: it pours, there they are; and all of them point
WHO = [(-1.25, 9.2, 1, 1, 0), (1.35, 8.8, -1, 0, 1), (1.9, 7.6, -1, 3, 0), (-1.1, 6.2, 1, 2, 0), (.05, 5.6, -1, 1, 1), (-1.16, 3.5, 1, 1, 1), (1.12, 3.3, -1, 0, 0)]   # x, z, side, kind, umbrella
when = lambda i: HARD + .062 * i
def many(t, T):
    u = t / T; cam = R.C0; img = ahead(t, cam, R.mine(cam, 0., t=t), back=.95); b = np.zeros((H, W), bool)
    for i, (x, z, s, kd, um) in enumerate(WHO):
        q = float(np.clip((u - when(i)) * T / .30, 0, 1))
        if q <= 0: continue
        lift = round((.04 + .56 * go(u, ALL + .015 * i, ALL + .12 + .015 * i) + .02 * np.sin(t * 1.3 + i)) * 24) / 24
        if um: img, m = R.holder(img, t + i * .3, x, z, cam, lift, min(1, 3 * q), 1. if q > .3 else 0., 1.05, s, kd)
        else: sx, sy = cam.at(x, z); h = int((1.72 if kd != 2 else 1.2) * R.FO / z); m = R.put_(R.person(h, lift, s, kd), sx, sy); img = R.body(img, m, t + i * .3, min(1, 3 * q), i, 2, (1 - q) * .9)
        b |= m
    img, m = R.self_(img, t, 1.3, 135, drop=26); return R.shot(img, t, b | m, cam, 380, 1.)
def again(t, T):   # the first picture. She was there all the time, and her finger; and so was he
    u = t / T; j = go(u, .30, .44); return face_and_it(t, 1., 7 * (1 - j) - 8 * j + 12 * go(u, .80, .94), 1. - .15 * go(u, .8, .97), -150 * (1 - go(u, .16, .72)), 1., 0., turn=4 * (1 - j) - 5 * j + 9 * go(u, .80, .94), sh_=(3 * j * (1 - go(u, .8, .95)), 0))
