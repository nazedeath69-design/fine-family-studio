import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../08_umbrella', '../07_quiet', '../06_pole_41', '../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# Whistler Part 3, the world: the same road, dry now and without any lamp. All the light comes from one empty car. along = looking down the road, view = from the side; front / side = the car itself.
import road as R, side as E, wall as A, shadow as S, body as B, woods as G
from engine import light as V
from functools import lru_cache
from face import go, breath
from road import Cam, C0
FO, M, Z0 = R.FO, E.M, E.Z0; Z = A.Z; HL = .64                     # his size; how high the headlights sit, in metres
# ---------------------------------------------------------------- the road
def grit(X, Zg): return E.asphalt(X, np.where(np.abs(Zg - 4.32) < .09, Zg + .2, Zg))   # Part 2's asphalt without the line along its edge: here it would lie across the road
def _tar(cam, off):
    X, Zg = R.ground(*cam.key()); o, wet, nx, ny = grit(X * .9 + 3, (Zg + off) * .55 + 1.1); r = np.abs(X) < R.SIDE; e = np.abs(np.abs(X) - R.SIDE + .2) < .07; o[e] = (150, 146, 128); k = (np.abs(X) < .07) & ((Zg + off) % 2.4 < 1.3); o[k] = (168, 160, 134); worn = R._hash(np.floor(X * 26), np.floor((Zg + off) * 14), 6) > .80; o[(e | k) & worn] *= .55
    v = np.abs(X) > R.SIDE; o[v] = (np.array((34, 54, 48)) * (.6 + .7 * R._hash(np.floor(X * 9), np.floor((Zg + off) * 3), 2))[..., None])[v]; return X, Zg, o, ny * r
_still = lru_cache(4)(lambda hor, eye, cx: _tar(Cam(hor, eye, cx), 0.))
def beams(cam, cars):   # headlights that shine towards us: cars = [(x, z, strength)]
    X, Zg = R.ground(*cam.key()); o = np.zeros((H, W), np.float32)
    for x, z, a in cars:
        for sd in (-.58, .58): d = np.maximum(z - Zg, 0); w = .30 + .30 * d; o = np.maximum(o, a * np.where(z > Zg, np.clip(1.25 - (np.abs(X - x - sd) / w) ** 2, 0, 1) / (1 + .10 * d), 0))
    return o
def along(t, cam=C0, light=None, shade=None, back=0., off=0., moon=.17, sky=1.):   # light = how bright each point of the road is; back = headlights behind us; off = metres we have come
    X, Zg, o, ny = _still(*cam.key()) if not off else _tar(cam, off); lit = np.zeros((H, W), np.float32) if light is None else light.copy(); g = YY > cam.hor + 1
    if back: lit = np.maximum(lit, back * np.clip(1.3 - (np.abs(X) / (1.5 + .16 * Zg)) ** 2, 0, 1) / (1 + .035 * Zg))
    m = 0. if shade is None else V.soft(shade, .9); L = np.floor(np.clip(lit * np.clip(1 + .45 * ny, .5, 1.5) * (1 - .94 * m), 0, 1) * 10 + (BAYER - .5) * .9) / 10; h = np.exp(-np.maximum(Zg - 14, 0) / 16)[..., None]
    q = (o * (moon + 1.12 * L)[..., None] * np.array((1.06, 1., .84)) + np.array((5, 9, 17))) * h + np.array((20, 34, 50)) * (1 - h) * .8; img = R._sky(int(t * 6), cam.hor).astype(np.float32) * sky * (.62 + .5 * back * np.clip(1.15 - np.abs(YY - cam.hor) / 170, 0, 1) * np.clip(1.2 - np.abs(XX - 135) / 150, .2, 1))[..., None]; img[g] = q[g]; return np.clip(img, 0, 255).astype(np.uint8)
# ---------------------------------------------------------------- the car
PAINT = 'roof'                                                    # faded green
def _wear(L, k, n, s=1.):   # years outside: rust from below and round the holes, scratches down to the metal, dirt
    q = k & (blobs(L.m.shape, n, max(3, round(9 * s)), 2) + .012 / s * (L.yy - L.yy[k].mean()) > .62); L.put(q, 'paper', np.clip(.36 + .10 * blobs(L.m.shape, n + 1, 3), 0, 1)); L.add(q & ~sh(q, 0, 1), -.16); L.add(sh(q, 0, 1) & k & ~q, .08)
    q = k & (streaks(L.m.shape, n + 2, 4, 14, keep=.985) > 0); L.add(q, .20); L.add(k, .05 * streaks(L.m.shape, n + 3, 5, 18))
@cached
def _front(s):   # an old saloon from the front, s px a metre; its ground point: bottom, middle. Nobody in it, but the belt is fastened
    w, h = round(2.1 * s), round(1.55 * s); L = Layer(w, h); u = s / 100; X = lambda v: w / 2 + v * u; Y = lambda v: h - v * u; P = lambda *p: L.poly([(X(a), Y(b)) for a, b in p]); T = lambda a, b, e, f: L.rect(round(X(a)), round(Y(f)), max(1, round((e - a) * u)), max(1, round((f - b) * u))); el = lambda x, y, r, q=None: L.ell(X(x), Y(y), r * u, (q or r) * u)
    for q in (-1, 1): k = T(min(q * 76, q * 54), 0, max(q * 76, q * 54), 32); L.put(k, 'coat', .42); L.add(k & (np.floor(L.yy) % 3 < 1), -.12)
    k = P((-58, 86), (58, 86), (49, 142), (-49, 142)); L.put(k, PAINT, .58); L.add(k & (L.yy < Y(139)), .2); g = P((-51, 88), (51, 88), (44, 135), (-44, 135)); L.put(g, 'void', .55)
    for x in (-26, 24):   # empty seats
        k = P((x - 17, 88), (x + 17, 88), (x + 14, 112), (x - 14, 112)) | P((x - 8, 113), (x + 8, 113), (x + 7, 126), (x - 7, 126)); L.put(k & g, 'plum', .50); L.add(k & ~sh(k, 1, 1), .16)
    k = L.line([(X(38), Y(120)), (X(12), Y(89))], max(1, round(4 * u))) & g; L.put(k, 'white', .62); k = el(24, 90, 17, 12) & ~el(24, 90, 14, 9.5) & g; L.put(k, 'metal', .55); L.add(P((-46, 90), (-30, 90), (-14, 134), (-26, 134)) & g, .10)   # belt, wheel, a reflection
    k = P((-86, 28), (86, 28), (87, 74), (72, 91), (-72, 91), (-87, 74)); L.put(k, PAINT, np.clip(.50 + .18 * np.clip((Y(60) - L.yy) / (30 * u), -1, 1), 0, 1)); _wear(L, k, 7, u); top = P((-78, 80), (78, 80), (70, 92), (-70, 92)); L.put(top, PAINT, .66); L.add(top & (np.abs(L.xx - X(0)) < 1), -.2); L.add(top & ~sh(top, 0, 1), .2)
    k = T(-40, 48, 40, 73); L.put(k, 'coat', .40); [L.put(T(-39, 50 + 4 * i, 39, 52 + 4 * i), 'metal', .60 - .04 * (i % 2)) for i in range(5)]; k = T(-90, 31, 90, 42); L.put(k, 'metal', np.clip(.80 - .035 * (L.yy - Y(42)) / u, 0, 1)); L.add(k & (blobs(L.m.shape, 5, 4) > .7), -.25); k = T(-20, 22, 20, 32); L.put(k, 'paper', .60); L.add(k & (L.yy > Y(24)), -.2)
    for q in (-1, 1): L.put(el(q * 60, 62, 15), 'metal', .74); L.put(el(q * 60, 62, 12), 'pale', .42); L.add(el(q * 60 - 3, 65, 6), .15)
    return L
@lru_cache(64)
def _fr(s): L = _front(s); a = np.s_[PAD:-PAD, PAD:-PAD]; return L.m[a], L.s[a], V.normals(V.soft(L.m[a] > 0, 5) + .10 * L.s[a], 4.)
def front(img, x, z, cam, on=0., dim=.62, t=0., him=None, bob=0.):   # facing us; him = silhouette on the screen that is only seen behind the windscreen
    s = round(FO / z); m, sh_, _ = _fr(s); sx, sy = cam.at(x, z); h, w = m.shape; x0, y0 = int(round(sx - w / 2)), int(round(sy - h + bob)); img = V.contact(img, sx, sy - 2, .95 * s, .10 * s, .7); a = np.zeros((H + 2 * h, W + 2 * w), np.uint8); b = np.zeros(a.shape, np.float32)
    if -w < x0 < W and -h < y0 < H: a[y0 + h:y0 + 2 * h, x0 + w:x0 + 2 * w] = m; b[y0 + h:y0 + 2 * h, x0 + w:x0 + 2 * w] = sh_
    a, b = a[h:h + H, w:w + W], b[h:h + H, w:w + W]; k = a > 0; near = np.exp(-np.abs(YY - sy + .62 * s) / (.42 * s)); b = b * (dim + .30 * on * near) + V.gloss(a, b, 6, sx - 60, 20) * .8; img = img.copy(); img[k] = RAMP[a, np.clip(np.floor(b * 8 + (BAYER - .5) * .3), 0, 7).astype(np.uint8)][k]; rim = k & ~sh(k, 0, 1); img[rim] = np.maximum(img[rim], (62, 84, 104))
    if him is not None: q = him & (YY < sy - .90 * s) & (YY > sy - 1.34 * s) & (np.abs(XX - sx) < .50 * s - .15 * (sy - .88 * s - YY)); gl = k & (a == MATS['void']) | (k & (a == MATS['plum'])); gl &= YY < sy - .88 * s; img[gl] = (img[gl] * .35 + np.array((74, 98, 104)) * .65).astype(np.uint8); q0 = q; img[q] = (3, 4, 8)
    if on > .02:
        for q in (-.60, .60):
            lx, ly = sx + q * s, sy - HL * .97 * s + bob; e = np.hypot(XX - lx, YY - ly); d = e < .115 * s; img[d] = (img[d] * (1 - on) + np.array((255, 246, 214)) * on).astype(np.uint8); img = V.lamp(img, int(lx), int(ly), 60, .16 * on * (s / 84) * (1. if him is None else .45), max(2, int(.05 * s)), t, cone=0, h=max(3, int(.09 * s)))
            img = V.air(img, on * (.50 * np.exp(-e / (.20 * s)) + (.10 if him is None else .04) * np.exp(-e / (.8 * s)) + .30 * np.exp(-np.abs(YY - ly) / (.018 * s)) * np.exp(-np.abs(XX - lx) / (.55 * s))))
        if him is not None: img[q0] = (3, 4, 8)   # nothing shines through him
    return img
NOSE = 268                                                        # side: columns of the painting left of the front lamp
@cached
def _side():   # the same car from the side, driving to the right, as big as he is (M px a metre); column NOSE = the lamp, row 150 = the road
    L = Layer(NOSE + 30, 152); X = lambda v: NOSE + v; Y = lambda v: 150 - v; P = lambda *p: L.poly([(X(a), Y(b)) for a, b in p]); T = lambda a, b, e, f: L.rect(X(a), Y(f), e - a, f - b)
    k = P((-268, 22), (2, 22), (8, 40), (6, 70), (-6, 78), (-112, 88), (-152, 130), (-172, 134), (-268, 134)); L.put(k, PAINT, np.clip(.60 - .26 * np.clip((L.yy - Y(74)) / 52, -.4, 1), 0, 1)); _wear(L, k, 17); L.add(k & ~sh(k, 0, 1), .22)
    g = P((-120, 88), (-155, 126), (-222, 126), (-222, 88)); L.put(g, 'void', .60); r = P((-228, 88), (-268, 88), (-268, 126), (-228, 126)); L.put(r, 'void', .5); k = P((-212, 88), (-190, 88), (-196, 114), (-212, 114)) | P((-210, 115), (-198, 115), (-199, 125), (-209, 125)); L.put(k & g, 'plum', .48); L.add(k & g & ~sh(k, -1, 1), .15); L.put(L.line([(X(-206), Y(116)), (X(-184), Y(89))], 3) & g, 'white', .60); k = L.line([(X(-152), Y(104)), (X(-142), Y(88))], 3) & g; L.put(k, 'metal', .56); L.add(P((-140, 90), (-150, 90), (-176, 124), (-168, 124)) & g, .10)
    for a in (g, r): q = (sh(a, 1, 0) | sh(a, -1, 0) | sh(a, 0, 1) | sh(a, 0, -1)) & ~a; L.put(q, 'metal', .62)
    for x in (-122, -226): L.add(L.line([(X(x), Y(86)), (X(x), Y(27))], 1), -.32); L.add(L.line([(X(x + 1), Y(86)), (X(x + 1), Y(27))], 1), .08)
    L.put(T(-216, 74, -200, 77), 'metal', .78); L.add(T(-268, 60, 4, 61), .16); L.add(T(-268, 59, 4, 60), -.2); L.add(L.line([(X(-8), Y(77)), (X(-112), Y(86))], 1), .12); k = T(-22, 32, 16, 42); L.put(k, 'metal', np.clip(.82 - .05 * (L.yy - Y(42)), 0, 1)); L.add(k & (blobs(L.m.shape, 9, 4) > .6), -.22)
    a = L.ell(X(-66), Y(28), 35, 35) & (L.yy < Y(20)); L.put(a, 'coat', .16); k = P((-2, 46), (9, 47), (9, 69), (-2, 71)); L.put(k, 'metal', .74); L.add(k & (L.xx > X(5)), .2); return L
@lru_cache(1)
def _sd(): L = _side(); a = np.s_[PAD:-PAD, PAD:-PAD]; return L.m[a], L.s[a]
def side(img, hx, roll, on=1., dim=.82, t=0., y=341, tilt=0.):   # the lamp at screen column hx, the road at row y; roll = px it has come: the wheel turns
    m, s = _sd(); h, w = m.shape; x0, y0 = int(round(hx)) - NOSE, y - 150 + round(1.1 * np.sin(roll * .11)); img = V.contact(img, hx - 96, y + 1, 96, 9, .8); a = np.zeros((H, W + 2 * w), np.uint8); b = np.zeros(a.shape, np.float32)
    if -w < x0 < W + w: a[y0:y0 + h, x0 + w:x0 + 2 * w] = m; b[y0:y0 + h, x0 + w:x0 + 2 * w] = s
    a, b = a[:, w:w + W], b[:, w:w + W]; k = a > 0; b = b * (dim + .26 * on * np.exp(-np.maximum(hx - XX, 0) / 34)) + V.gloss(a, b, 7, hx + 40, 200) * on + V.gloss(a, b, 7, hx - 120, 20) * .5; img = img.copy(); img[k] = RAMP[a, np.clip(np.floor(b * 8 + (BAYER - .5) * .3), 0, 7).astype(np.uint8)][k]; e = k & ~sh(k, 0, 1); img[e] = np.maximum(img[e], (66, 90, 110))
    cx, cy = hx - 66, y - 28; d = np.hypot(XX - cx, YY - cy); an = np.arctan2(YY - cy, XX - cx) - roll / 28; k = d < 28; v = np.where(d > 17, .34 + .10 * (np.sin(an * 22) > 0) * (d > 25) + .16 * (YY < cy - 20), np.where(d > 15, .74, .52 + .16 * (np.cos(an * 5) > .3) + .20 * (d < 5))); mt = np.where(d > 17, MATS['coat'], MATS['metal']); img[k] = RAMP[mt, np.clip(np.floor(v * (.7 + .3 * on) * 8 + (BAYER - .5) * .3), 0, 7).astype(np.uint8)][k]
    if on > .02: ly = y - round(HL * M); q = (np.abs(XX - hx - 5) < 3) & (np.abs(YY - ly) < 11); img[q] = (img[q] * (1 - on) + np.array((255, 248, 218)) * on).astype(np.uint8); img = V.lamp(img, round(hx + 5), ly, 50, .24 * on, 3, t, cone=0, h=16)
    return img
def view(t, cam, me=None, hx=-60., on=1., dim=1., fx=None, sit=0., back=True):
    """the road from the side. cam = px he has come; me = (screen x, zoom, body.key(...), pose); hx = screen column of the headlight, it shines to the right; fx(img) paints dust and the like behind him"""
    cx = cam / M; img = G.night(150, 300).copy(); G.slide(img, 0, cam * .10, 1., 48); img = G.fog(img, t, .6, 60, 260, 5); G.slide(img, 1, cam * .26 + 60, .95, 40); img = G.fog(img, t, .35, 150, 300, 8); X, Zg, g = E._plane(); o, _, nx, ny = E._road(cx); v = (YY >= 268) & ~g; u = np.floor((XX + cam * .62) / 2); img[v] = (np.array((20, 34, 34)) * (.6 + .8 * R._hash(u, np.floor(YY / 3), 2))[..., None])[v]; tuft = (YY < 268) & (YY > 268 - 9 * R._hash(u, 1, 4)); img[tuft] = (14, 24, 26)
    ly = 341 - HL * M; xl = (hx - 135) / M; d = np.maximum(X - xl, 0); beam = on * np.where(X > xl, np.clip(1.25 - ((Zg - Z0) / (.30 + .34 * d)) ** 2, 0, 1) * np.clip(d / .5, 0, 1) / (1 + .13 * d), 0); far = on * np.exp(-np.maximum(np.arange(W) - hx, 0) / 190) * np.clip((np.arange(W) - hx) / 30, 0, 1); sil = None; m = 0.
    if me:
        xw = (me[0] - 135) / M; sil = np.zeros((H, W), bool); S.stamp(sil, E.plain(*me[1:]), me[0], 341); f = np.clip((xw - xl) / np.maximum(X - xl, 1e-3), 0, 1); m = V.soft((X > xw - .05) & (np.abs(Zg - Z0) * f < .15) & g, 1.) * (hx < me[0])
    L = np.floor(np.clip(beam * np.clip(1 - .75 * nx, .35, 1.7) * (1 - .93 * m), 0, 1) * 10 + (BAYER - .5) * .9) / 10; ao = 1 - .5 * np.exp(-np.maximum(YY - E.row(E.ZR), 0) / 7); img[g] = np.clip(o * (.20 + .14 * (1 - on) + 1.15 * L)[..., None] * np.array((1.10, .99, .80)) * ao[..., None] + np.array((5, 10, 18)), 0, 255).astype(np.uint8)[g]   # low light rakes over the grit
    r, s, Pw = E._railc(); i = int(cam * FO / E.ZR / M) % Pw; y0 = round(E.row(E.ZR, .78)) - 14; r, s = r[:, i:i + W], s[:, i:i + W]; k = r > 0; top = k & ~sh(k, 0, 1); img[y0:y0 + 90][k] = RAMP[r, np.clip(np.floor((s * (.46 + .50 * far) + .30 * top * far) * 8 + (BAYER[:90] - .5) * .3), 0, 7).astype(np.uint8)][k]
    dx = XX - hx; c = np.abs(YY - ly) / (7 + .20 * np.maximum(dx, 0)); a = on * (dx > 0) * np.clip(1.15 - c, 0, 1) * np.exp(-np.maximum(dx, 0) / 175) * (.62 + .38 * np.sin(XX * .05 - t * 1.3 + YY * .03) * np.sin(YY * .06 + t * .8))
    if me and hx < me[0] - 8:   # his body cuts the light in the air: the dark runs on behind him
        rows = sil.any(1); y = np.clip(np.round(ly + (YY - ly) * (me[0] - hx) / np.maximum(XX - hx, 1)), 0, H - 1).astype(int); a = a * (1 - .92 * V.soft((XX > me[0]) & rows[y], 1.2))
    img = V.air(img, .42 * a * (YY < 372)); q = np.random.default_rng(6); p = q.uniform(0, 1, (90, 3)); px = ((p[:, 0] * 420 - cam * .9 + 30 * t * (p[:, 2] - .3)) % 420 - 60).astype(int); py = (ly - 60 + 130 * p[:, 1] + 6 * np.sin(t * 2 + 9 * p[:, 2])).astype(int); k = (px >= 0) & (px < W); w = a[np.clip(py[k], 0, H - 1), px[k]]; img[py[k], px[k]] = np.clip(img[py[k], px[k]] + 190 * w[:, None] * p[k][:, 2:], 0, 255).astype(np.uint8)   # dust in the beam
    if fx: img = fx(img)
    if back: img = side(img, hx, cam + hx, on, t=t)
    if me: img = A.wren_at(img, me, hx, float(np.clip(on * (1.15 - (me[0] - hx) / 420), 0, 1)), .80 * dim + .16 * on, 1., .8)
    return img
def leaf(img, t, n=9, seed=4, a=1., v=1.):   # dry leaves over the road
    r = np.random.default_rng(seed); img = img.copy()
    for i in range(n): z = r.uniform(2.2, 9); w = r.uniform(.5, 1.3) * v; x = ((r.uniform(0, 8) + w * t) % 8) - 4; q = abs(np.sin(t * 2.2 * w + i)) * .35; sx, sy = C0.at(x, z, q); k = max(1, int(9 / z)); y, x = int(sy), int(sx); img[max(0, y):max(0, y + max(1, k // 2)), max(0, x):max(0, x + k)] = np.array((168, 96, 44)) * a * (.6 + .4 * r.random())
    return img
def back_(img, t, z=1.3, x=196, dim=.8, drop=0, rim=1.): out, m = R.self_(img, 0., z, x, dim, drop + breath(t)); k = m & ~sh(m, 0, 1); out[k] = (np.array((60, 50, 40)) + np.array((180, 150, 100)) * rim * .8).astype(np.uint8); return np.where(m[..., None], out, img)   # self_ adds rain drops: not here
