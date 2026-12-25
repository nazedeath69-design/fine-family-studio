import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# Two pictures from outside. box: the red box in the fog, him in it, and a trunk too many. alone: the same box from further away, from behind the one who watches it.
from functools import lru_cache
import wren
from wren import S, part, tone, step, ease, crv, merge, grow
from film_art import art

# shares of T
COVER, SWAP, CLEAR = .18, .58, .92     # box: the fog bank begins to come over the far trees; stands thickest in front of the thing (it is taken away there); has gone by
LEAN, LEANT = .24, .60                 # alone: its head and shoulder begin to come out from before the trunk (a creature by .45); it has stopped
FOG, MIST, WARM = (84, 116, 138), (112, 146, 164), (214, 130, 78)

# ---------------------------------------------------------------- tools
def at(L): return L.m[PAD:PAD + H, PAD:PAD + W]
def hard(a, n=6): return np.floor(np.clip(a, 0, 1) * n + BAYER * .95) / n   # soft shape -> n dithered steps
def mix(img, col, a): return np.clip(img + (np.array(col, np.float32) - img) * a[..., None], 0, 255).astype(np.uint8)
def lay(img, pic): f, m = pic; return np.where(m[..., None], f, img)
def flat(*parts): k = np.zeros((H, W), bool); [np.logical_or(k, sh(at(q[0]), int(q[1]), int(q[2])) > 0, out=k) for q in parts]; return compose(list(parts)), k   # layers -> (picture, mask)
def slid(pic, dx, dy=0): return (pic if not dx and not dy else tuple(sh(q, dx, dy) for q in pic))
@lru_cache(None)
def banks(seed, size=80):   # a fog strip 540 wide without a seam, twice
    q = np.repeat(blobs((H // 3, 700), seed, size, 3), 3, 0); f = np.clip(np.arange(540) / 160, 0, 1)[None]; b = q[:, :540] * f; b[:, :160] += q[:, 540:700] * (1 - f[:, :160]); return np.hstack([b, b])
def drift(img, t, col, a, y0, y1, seed=5, v=(7, 4), top=30, low=40):   # slow banks between the rows y0 and y1, moved by whole pixels
    b = banks(seed); x, x2 = int(t * v[0]) % 540, int(t * v[1] + 200) % 540; m = np.maximum(b[:, 540 - x:540 - x + W], b[:, x2:x2 + W]) * 1.1 + .15
    return mix(img, col, hard(np.clip(m, 0, 1) * np.clip((YY - y0) / top, 0, 1) * np.clip((y1 - YY) / low, 0, 1)) * a)
def glow(img, x, y, r, a, sy=1.): return mix(img, WARM, hard(np.clip(1 - np.hypot(XX - x, (YY - y) / sy) / r, 0, 1) ** 1.5, 8) * a)

# ---------------------------------------------------------------- the woods of that night
def bare(L, x, y0, w, mat, seed, shade, arms, light):   # a bare trunk that leaves the picture at the top; arms = [(row, angle, length)]
    M = Layer(); trunk(M, x, -PAD, y0, w, mat, seed, shade, light, int(np.random.default_rng(seed).integers(-6, 7)))
    for j, (y, a, n) in enumerate(arms): branch(M, x, y, a, n, max(1, w * .26), mat, seed + j, shade - .03, 4 if w > 9 else 3)
    k = M.m > 0; L.m[k], L.s[k] = M.m[k], M.s[k]
def sky(vx, hz): L = Layer(); d = np.hypot((L.xx - vx) / 1.2, L.yy - hz); L.put(L.m == 0, 'sky', np.clip(.74 - .0026 * d + .08 * blobs(L.m.shape, 3, 46, 3), .08, .85)); return L
def spruces(vx, hz, gap, seed):   # the farthest row, on both sides of the road's end
    L = Layer(); r = np.random.default_rng(seed); L.put(L.yy > hz - 1, 'fog1', .50)
    for q in np.linspace(4, 26, 30):
        for sd in (-1, 1): x = vx + sd * (gap + q * .8 + r.uniform(0, 250)); h = q * 3 + r.uniform(18, 56); conifer(L, int(x), int(hz + q * .5), int(h), int(h * .34), 'fog1', int(r.integers(1e6)), .44 - .006 * q)
    return L
def arms(r, x, w, top, vx, n=3): sd = 1 if x < vx else -1; return [(int(r.integers(top - 90, top + 30)) if i else top, 90 - (sd if i % 2 == 0 else -sd) * r.uniform(30, 64), w * r.uniform(2.6, 4.2)) for i in range(n)]
def stand(L, row, mat, shade, vx, seed):   # row = [(x, foot, width, row of the lowest branch)]
    r = np.random.default_rng(seed)
    for x, f, w, top in row:
        bare(L, x, f, w, mat, int(r.integers(1e6)), shade, arms(r, x, w, top, vx), 1 if x < vx else -1)
        tufts(L, x - w * 1.6, x + w * 1.6, f + 1, mat, int(r.integers(1e6)), 2, 4 + int(w * .4), shade + .06, 1)
    return L
def _haze(img, hz, a, up_=80, dn=60): return mix(img, FOG, hard(np.clip(1 - np.abs(YY - hz) / np.where(YY < hz, up_, dn), 0, 1), 8) * a)

# ---------------------------------------------------------------- the box and the one in it
def noprint(F, z):   # the film's box carries a small print on its side glass; not here
    x, y = 135 + int(np.floor(24 * z + .5)), 236 - int(np.floor(41 * z + .5)); k = F.rect(x - 2, y - 1, 9, 9) & (F.m == MATS['glow']); F.m[k] = 0; F.s[k] = 0; F.e[k] = 0; return F
def flip(L): o = L.copy(); [setattr(o, n, np.roll(getattr(L, n)[:, ::-1], 1, 1)) for n in 'mse']; return o   # x -> 270 - x: the middle 135 stays the middle
def inhale(L, y, n=1):   # everything above row y goes up by one pixel
    o = L.copy(); k = L.yy < y
    for a in 'mse': q = getattr(o, a); q[k] = sh(getattr(L, a), 0, -n)[k]
    return o
def kiosk(z, fig, dx, dy, x, foot, mir=0):   # -> (picture, mask) of the lit box with somebody in it, its middle at x, its foot on row foot
    B, F = art('pbox', 'outside_parts', 'now', 0, 1., z); F = noprint(F, z)
    if mir:
        B, F = flip(B), flip(F); X = lambda a: 135 - a * z; Y = lambda b: 236 - b * z; k = F.rect(X(10), Y(136), 38 * z, 7 * z); F.put(k, 'glow', .70)   # the lettering on the other side: too small to read
        for i in range(9): F.put(F.rect(X(10) + 3 + i * 3, Y(136) + 2, 2, 2 + (i % 3 == 1)), 'wood', S(1))
        for y, n, x0, x1 in ((174, 11, 126, 160), (174, 21, 126, 160), (174, 32, 126, 160), (217, -11, 104, 121)):   # at this size some of its bars fall between the pixels: put back
            a, b = np.s_[y + PAD:y + 3 + PAD, x0 + PAD:x1 + PAD], np.s_[y + n + PAD:y + n + 3 + PAD, x0 + PAD:x1 + PAD]; k = F.m[b] == 0; F.m[b][k] = F.m[a][k]; F.s[b][k] = F.s[a][k]
    return flat((B, x - 135, foot - 236, 1.04), (fig, x - 135 + dx, foot - 236 + dy, .98), (F, x - 135, foot - 236, 1.06))
def wet(img, y0, mask, t, a=.62, y1=H):   # the wet road shows what stands above row y0, row by row, a little torn
    ys = np.arange(y0, y1); n = ys - y0; src = np.clip(y0 - 1 - (n * 1.32).astype(int), 0, H - 1); o = img.copy(); dx = np.round((.4 + n / 60) * np.sin(n * .55 + 7 * np.sin(n * .13) + t * 1.7)).astype(int); xs = np.clip(np.arange(W)[None] + dx[:, None], 0, W - 1)
    r = img[src[:, None], xs].astype(np.float32) * a * np.clip(1.15 - n / 190, .3, 1)[:, None, None]; k = mask[y0:y1] & (r.max(2) > o[y0:y1].max(2) + 8); o[y0:y1][k] = r[k]; return o

# ================================================================ box
BX, BF, BZ, VX, HZ = 122, 350, 1.29, 40, 228     # the box: middle, foot, size; the road's end and the horizon
TX, TF = 206, 290                                # the trunk that isn't one
@cached
def b_ground():
    L = Layer(); q = np.maximum(L.yy - HZ, 1); g = streaks(L.m.shape, 6, 4, 18); b = blobs(L.m.shape, 4, 24, 2); L.put(L.yy > HZ, 'grass', np.clip(.34 + .05 * g + .07 * b - .0006 * q, 0, 1)); r = np.random.default_rng(3)
    for y in range(HZ + 5, 350, 4): tufts(L, -PAD, W + PAD, y, 'grass', y, 1, 3 + (y - HZ) // 11, .36 - .0008 * (y - HZ), 4)
    c = L.poly(crv([(VX - 4, HZ + 1), (VX - 26, HZ + 14), (-46, 292), (-190, 350)], False) + [(-190, 540), (330, 540), (330, 362)] + crv([(330, 360), (236, 357), (170, 350), (116, 336), (84, 304), (62, 262), (VX + 9, HZ + 10), (VX + 3, HZ + 1)], False))
    L.put(c, 'road', np.clip(.56 - .0010 * q + .05 * g + .07 * b, .1, 1)); e = c & ~sh(c, 0, 2); L.put(e, 'road', S(5)); L.put(c & sh(e, 0, 2) & ~e, 'road', S(1))
    for x in range(-PAD, W + PAD, 2):
        k = np.where(c[:, x + PAD])[0]
        if len(k) and k[0] - PAD > HZ + 8 and r.random() < .8: tufts(L, x, x + 2, k[0] - PAD + 1, 'grass', x + 99, 1, 3 + (k[0] - PAD - HZ) // 14, .34, 2)
    y = HZ + 8.
    while y < H + 20: h = (y - HZ) * .17; f = lambda y: VX - 2 - (y - HZ) * .10; w = lambda y: .4 + (y - HZ) * .020; L.put(L.poly([(f(y) - w(y), y), (f(y) + w(y), y), (f(y + h) + w(y + h), y + h), (f(y + h) - w(y + h), y + h)]) & (g + b * .6 > -.7), 'white', np.clip(.46 + .08 * g, 0, 1)); y += h * 2.5
    for _ in range(46):   # wet leaves
        x, y = r.uniform(0, W), 356 + 120 * r.random(); n = 1 + (y > 410); L.put(L.rect(round(x), round(y), n + 1, n), 'wood', r.uniform(.30, .52))
    return L
@cached
def b_far(): return spruces(VX, HZ, 8, 31)
@cached
def b_mid(): return stand(Layer(), [(88, 254, 5, 90), (104, 262, 6, 60), (-4, 262, 7, 80), (142, 256, 5, 110), (168, 260, 6, 70), (222, 262, 6, 100), (252, 256, 5, 60)], 'fog2', .40, VX, 5)
@cached
def b_near(): return stand(Layer(), [(6, 304, 13, 120), (66, 276, 9, 88), (174, 284, 9, 70), (232, 292, 11, 96)], 'fog3', .28, VX, 8)
@cached
def b_front(sd):   # the two huge ones we look out between
    L = Layer(); x, w, a = ((-4, 46, [(150, 34, 64), (74, 42, 86), (20, 24, 92)]), (268, 58, [(128, 150, 70), (60, 140, 96), (8, 158, 100)]))[sd]
    bare(L, x, 446 if sd == 0 else 470, w, 'near', 71 + sd, .30, a, 1 - 2 * sd); f = 444 if sd == 0 else 468
    for i in range(9): tufts(L, -PAD if sd == 0 else x - w * (1.1 + .07 * i), x + w * (1.1 + .07 * i) if sd == 0 else W + PAD, lambda q, i=i: f + 3 + i * 6 + 3 * np.sin(q * .3 + i), 'near', 14 + i + sd * 9, 5, 14, .40 - .03 * i, 1)
    return L
@lru_cache(None)
def b_back():
    img = _haze(compose([(sky(VX + 40, HZ), 0, 0, 1), (b_far(), 0, 0, 1)]), HZ, .84); g = compose([(b_ground(), 0, 0, .66 + lamp(BX + 8, BF + 6, 170, .95, 1.3, .55))]); low = YY > HZ; img[low] = g[low]; img = _haze(img, HZ, .92, 1, 74)
    img = _haze(lay(img, flat((b_mid(), 0, 0, 1))), HZ + 6, .40, 90, 50); return _haze(lay(img, flat((b_near(), 0, 0, .9 + lamp(BX, BF - 80, 170, .5)))), HZ + 40, .30, 110, 50)
@lru_cache(None)
def b_wet(): b, s = blobs((H, W), 91, 26, 3), streaks((H, W), 92, 8, 30); return (at(b_ground()) != MATS['grass']) & (YY > BF + 2) & (b * .8 + .5 * s > -.55 + (YY - BF) / 230)
@lru_cache(None)
def b_kiosk(k): f = wren.phone_stand('ear'); return kiosk(BZ, inhale(f, 322) if k else f, 135 - 7 - 118, 236 - 3 - 363, BX, BF)
@lru_cache(None)
def b_thing():
    L = Layer(); x, y = TX, TF - 122; k = L.ell(x, y + 9, 5, 9) | L.poly(crv([(x - 3, y + 13), (x - 4, y + 21), (x - 9, y + 30), (x - 10, y + 50), (x - 9, y + 84), (x - 12, TF)], False) + crv([(x + 12, TF), (x + 9, y + 84), (x + 9, y + 50), (x + 8, y + 30), (x + 4, y + 21), (x + 3, y + 13)], False))
    L.put(k, 'fog3', np.clip(.28 + .07 * streaks(L.m.shape, 8, 3, 14, axis=0, keep=.35) - .012 * (L.xx - x), 0, 1)); tufts(L, x - 17, x + 17, TF + 1, 'fog3', 4, 2, 9, .34, 1); f, m = flat((L, 0, 0, 1)); return _haze(f, HZ + 30, .50, 210, 90), m
@lru_cache(None)
def b_trunk(sd): return flat((b_front(sd), 0, 0, .95 + lamp(BX, BF - 90, 210, .5)))
def bank(img, x, y, rx, ry, a):   # one thick bank; solid in its middle, torn at its edge, in hard steps
    if a <= 0: return img
    n = np.roll(banks(77, 50)[:, :540], int(x), 1)[:, :W]; d = np.clip((1.45 - np.hypot((XX - x) / rx, (YY - y) / np.where(YY < y, ry, ry * .8)) + .60 * n) * 1.25 * a, 0, 1); col = np.array(FOG) * .78 + (hard(.5 + .5 * n, 4) * 14 + 12 * hard((YY - 150) / 130, 5))[..., None]
    return np.clip(img + (col - img) * hard(d, 8)[..., None], 0, 255).astype(np.uint8)
def _bank(u):   # where the bank is, and how thick
    q = (u - COVER) / (CLEAR - COVER); s = (SWAP - COVER) / (CLEAR - COVER); return (128 + 78 * q / s, TF - 58, 74, 100, 1.8 * float(ease(q / (s * .95))) * float(ease((1 - q) / ((1 - s) * .85)))) if 0 < q < 1 else (0, 0, 1, 1, 0.)
def box(t, T, thing=None):
    u = t / T; img = b_back().copy(); thing = u < SWAP if thing is None else thing
    if thing: img = lay(img, b_thing())
    img = drift(img, t + 5, MIST, .46, HZ - 90, BF - 12, 5, (14, 8)); img = bank(img, *_bank(u)); f = 1 + .03 * np.sin(t * 2.3)
    img = glow(img, BX, BF - 100, 150, .46 * f, 1.1); img = lay(img, b_kiosk(int(np.sin(t * 2.4 - .6) > 0))); img = glow(img, BX - 12, BF - 168, 34, .34 * f)
    img = wet(img, BF + 4, b_wet(), t); img = drift(img, t * 1.5 + 40, FOG, .36, BF - 30, BF + 62, 6, (12, 7))
    k = int(5 * u); img = lay(img, slid(b_trunk(0), -k)); return lay(img, slid(b_trunk(1), k))

# ================================================================ alone
AX, AF, AZ, WX, WZ = 96, 316, .74, 176, 192       # the box, smaller; the road's end and the horizon
@cached
def a_ground():
    L = Layer(); q = np.maximum(L.yy - WZ, 1); g = streaks(L.m.shape, 16, 4, 18); b = blobs(L.m.shape, 14, 24, 2); L.put(L.yy > WZ, 'grass', np.clip(.36 + .05 * g + .07 * b - .0010 * q, 0, 1)); r = np.random.default_rng(3)
    for y in range(WZ + 5, 330, 4): tufts(L, -PAD, W + PAD, y, 'grass', y, 1, 3 + (y - WZ) // 14, .36 - .0008 * (y - WZ), 4)
    c = L.poly(crv([(WX - 3, WZ + 1), (WX - 18, WZ + 10), (112, 236), (40, 270), (-60, 300)], False) + crv([(-60, 372), (20, 366), (96, 358), (156, 338), (186, 300), (190, 250), (WX + 8, WZ + 14), (WX + 3, WZ + 1)], False))
    L.put(c, 'road', np.clip(.56 - .0008 * q + .05 * g + .07 * b, .1, 1)); e = c & ~sh(c, 0, 2); L.put(e, 'road', S(5)); L.put(c & sh(e, 0, 2) & ~e, 'road', S(1))
    for x in range(-PAD, W + PAD, 2):
        k = np.where(c[:, x + PAD])[0]
        if len(k) and k[0] - PAD > WZ + 8 and r.random() < .8: tufts(L, x, x + 2, k[0] - PAD + 1, 'grass', x + 99, 1, 3 + (k[0] - PAD - WZ) // 14, .34, 2)
    for i in range(16): tufts(L, -PAD, W + PAD, lambda x, i=i: 372 + i * 9 - 34 * np.clip((x - 90) / 110, 0, 1) + 5 * np.sin(x * .07 + i * 2), 'grass' if i < 7 else 'near', 40 + i, 6 + i // 2, 14 + int(i * 1.3), .32 - .013 * i if i < 7 else .42 - .012 * i, 1)   # the bank we stand on: grass, nearer and blacker
    return L
@cached
def a_far(): return spruces(WX, WZ, 8, 57)
@cached
def a_mid(): return stand(Layer(), [(14, 226, 6, 70), (44, 222, 5, 100), (66, 230, 7, 60), (118, 220, 5, 90), (136, 216, 4, 80), (206, 222, 6, 90)], 'fog2', .40, WX, 15)
@cached
def a_near(): return stand(Layer(), [(30, 262, 11, 84), (146, 246, 8, 40)], 'fog3', .28, WX, 19)
@cached
def a_front(): L = Layer(); bare(L, -6, 452, 40, 'near', 81, .28, [(140, 40, 60), (70, 48, 80), (16, 30, 84)], 1); return L
@lru_cache(None)
def a_back():
    img = _haze(compose([(sky(WX, WZ), 0, 0, 1), (a_far(), 0, 0, 1)]), WZ, .84, 110); g = compose([(a_ground(), 0, 0, .66 + lamp(AX, AF + 6, 140, .95, 1.3, .55))]); low = YY > WZ; img[low] = g[low]; img = _haze(img, WZ, .92, 1, 70)
    img = _haze(lay(img, flat((a_mid(), 0, 0, 1))), WZ + 6, .44, 110, 50); return _haze(lay(img, flat((a_near(), 0, 0, .9 + lamp(AX, AF - 60, 130, .5)))), WZ + 30, .30, 110, 50)
@lru_cache(None)
def a_wet(): b, s = blobs((H, W), 91, 26, 3), streaks((H, W), 92, 8, 30); return (at(a_ground()) == MATS['road']) & (YY > AF + 2) & (b * .8 + .5 * s > -.7)
@lru_cache(None)
def a_wren(k):   # from behind, the receiver at his right ear, a bit of cheek; drawn for this size
    s = .60; q = wren.back_walk(s); L = Layer(); h, w = q.m.shape; y0, x0 = 236 - wren.BY + PAD - PAD, 135 - wren.BX + PAD - PAD
    for a in 'mse': getattr(L, a)[y0:y0 + h, x0:x0 + w] = getattr(q, a)
    L.m[L.m == MATS['fog1']] = MATS['wood']   # the cold edge of the road picture turns warm: here he stands in lamp light
    X = lambda a: 135 + a * s; Y = lambda b: 236 + b * s; k_ = (L.xx > X(14)) & (L.yy > Y(-82)) & (L.yy < Y(-34)); L.m[k_] = 0; L.put(L.poly([(X(12), Y(-82)), (X(16), Y(-78)), (X(15.4), Y(-42)), (X(12), Y(-42))]), 'red', S(4)); L.put(L.rect(round(X(15.4)) + 1, Y(-78), 1, 36 * s), 'void', S(2))
    L.put(L.rect(X(9), Y(-101), 4, 7), 'skin', S(5)); L.put(L.line([(X(16), Y(-104)), (X(18), Y(-98)), (X(18), Y(-93)), (X(16), Y(-88))], 2), 'metal', S(1)); L.put(L.rect(X(18), Y(-101), 1, 6), 'metal', S(5))
    part(L, L.line([(X(14), Y(-78)), (X(24), Y(-68))], 5), 'red', 4); part(L, L.line([(X(24), Y(-68)), (X(19), Y(-86))], 5), 'red', 5); part(L, L.rect(X(16), Y(-90), 5, 3), 'white', 6); part(L, L.rect(X(16), Y(-98), 4, 5), 'skin', 6)
    return inhale(L, 236 - 40 * s) if k else L
@lru_cache(None)
def a_kiosk(k): return kiosk(AZ, a_wren(k), 4, -2, AX, AF, 1)
# ---- the one who watches: a real trunk, and before it somebody as black and as broad as it
NX, NY = 244, 160                                 # the root of its neck
@lru_cache(None)
def grain(shape, seed): return streaks(shape, seed, 4, 18, axis=0, keep=.35)
def bark(L, k, seed): g = grain(L.m.shape, seed); L.put(k, 'near', np.clip(.13 + .08 * g, .03, 1))
@cached
def a_tree():   # its foot spreads slowly to the left: what stands before it begins inside that line
    L = Layer(); bare(L, 250, H + PAD, 45, 'near', 90, .22, [(14, 158, 56), (-8, 140, 60), (-20, 60, 60)], -1); g = streaks(L.m.shape, 90, 3, 14, axis=0, keep=.35)
    k = L.poly(crv([(233, 20), (229, 80), (226, 128), (222, 156), (216, 184), (212, 216), (209, 262), (208, 320), (203, 400), (193, 520)], False) + [(330, 520), (330, 20)]) & (L.xx < 240 - 2 * g); k |= L.rect(230, 80, 80, 460); L.put(k, 'near', np.clip(.24 + .07 * g - .0010 * (L.xx - 200), 0, 1)); return L
@cached
def a_body(): L = Layer(); bark(L, L.poly(crv([(NX - 5, 146), (NX - 12, 155), (NX - 22, 161), (NX - 30, 171), (NX - 32, 192), (NX - 28, 246), (NX - 32, 320), (NX - 40, 400), (NX - 52, 520)], False) + [(330, 520), (330, 190), (NX + 32, 173), (NX + 22, 161), (NX + 12, 155), (NX + 5, 146)]), 91); return L
def a_head(deg):   # long and narrow, on a long neck; leaned by deg round the root of the neck
    L = Layer(); a = np.radians(deg); X, Y = (L.xx - NX) * np.cos(a) - (L.yy - NY) * np.sin(a), (L.xx - NX) * np.sin(a) + (L.yy - NY) * np.cos(a)
    bark(L, np.abs(X) < np.interp(Y, (-83, -81, -77, -70, -60, -47, -38, -32, -28, -25, -22, -12, -4, 8), (0, 5, 9, 12, 13, 12.6, 11.6, 10.2, 8.2, 6, 5, 5, 7, 14)), 92); return L
once = lru_cache(None)(lambda f: f())
OUT = 42                                          # px its shoulder comes out
@lru_cache(None)
def a_thing(d, s):   # d = quarters of a degree its head has leaned, s = pixels its shoulder has come out from before the trunk; the coat leans from the ground
    li = 1.75 - .75 * min(1, s / 8); b, c, n = once(a_body).copy(), a_head(d / 4), np.arange(H + 2 * PAD) - PAD
    i = np.clip(np.arange(W + 2 * PAD)[None] + np.round(s * np.clip(470 - n, 0, None) / 310).astype(int)[:, None], 0, W + 2 * PAD - 1); b.m, b.s, b.e = (np.take_along_axis(q, i, 1) for q in (b.m, b.s, b.e))
    f, m = flat((once(a_tree), 0, 0, 1), (b, 10, 0, li), (c, 10 - s, round(s / 6), li)); k = ((sh(at(b), 10, 0) > 0) | (sh(at(c), 10 - s, round(s / 6)) > 0))[..., None]; w = np.clip(1.6 - np.abs(YY - 170) / 150, 0, 1) * min(1, .45 + s / 12)   # the edge that looks to the lamp
    e = m & ~sh(m, 1, 0); col = np.where(k, (214., 134., 84.), (104., 70., 58.)).astype(np.float32); f[e] = (f + (col - f) * (hard(w, 5) * np.where(k[..., 0], .9, .8))[..., None])[e]; return f, m
def a_pale(): return hard(np.clip(1.15 - np.hypot((XX - 196) / 70, (YY - 120) / 90), 0, 1), 8) * .52   # lighter fog behind its head
def alone(t, T):
    u = t / T; img = a_back().copy(); img = drift(img, t + 50, MIST, .46, WZ - 110, AF - 10, 5, (13, 8)); img = bank(img, 20 + 34 * t, WZ + 34, 52, 60, .5); img = bank(img, 214 - 16 * t, WZ - 20, 44, 40, .34); f = 1 + .03 * np.sin(t * 2.3)
    img = glow(img, AX, AF - 62, 104, .46 * f, 1.1); img = lay(img, a_kiosk(int(np.sin(t * 2.2) > 0))); img = glow(img, AX + 8, AF - 106, 24, .34 * f)
    img = wet(img, AF + 3, a_wet(), t); img = drift(img, t * 1.5 + 20, FOG, .40, AF - 26, AF + 60, 6, (11, 6)); img = mix(img, (132, 164, 178), once(a_pale)); img = lay(img, flat_front())
    q = float(ease((u - LEAN) / (LEANT - LEAN))); return lay(img, a_thing(round(4 * (13 * q + 4 * ease((u - LEANT) / (1 - LEANT)))), round(OUT * q)))   # then the head sinks on, very slowly
@lru_cache(None)
def flat_front(): return flat((a_front(), 0, 0, 1))

if __name__ == '__main__':
    import time; O = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/087405508710/scratchpad/p4/box'; SHOTS = dict(box=2.4, alone=3.2)
    for n, T in SHOTS.items():
        f = globals()[n]; b = time.time(); f(0, T); b = time.time() - b; c = []
        for t in np.arange(0, T, 1 / FPS): a = time.time(); i = f(t, T); c.append(time.time() - a)
        for t in (0, T / 2, T - 1 / FPS): i = f(t, T); assert i.shape == (H, W, 3) and i.dtype == np.uint8 and np.array_equal(i, f(t, T))
        print(n, 'first %.1f s, frame mean %.3f max %.3f' % (b, np.mean(c), max(c))); save(np.hstack([f(t, T) for t in (0, T / 4, T / 2, T * 3 / 4, T - 1 / FPS)]), f'{O}/{n}_sheet.png', 1)
    for T in (1.9, 2.4, 3.1):   # nobody can see it being taken away
        for t in (SWAP * T - 1 / FPS, SWAP * T, SWAP * T + 1 / FPS): assert np.array_equal(box(t, T, True), box(t, T, False)), (t, T)
