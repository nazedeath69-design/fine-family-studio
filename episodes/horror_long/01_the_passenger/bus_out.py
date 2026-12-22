# Bus 13 from outside: c3_road, c4_rain (the forest road, small bus), c7_bus (out of the fog, from the front), c7_windows (the windows pass him), c8_bus, c8_off (seen from the bench), c11_bus (night 41)
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from engine.wpx import *
import bus, stop, tobias
S, rr, got, stamp = bus.S, bus.rr, bus.got, bus.stamp
wr = stop.wren; part, shape, tone = wr.part, wr.shape, wr.tone
WS = 960                                               # the road scenery repeats after this many pixels

# ---------------------------------------------------------------- colours of the hour, composing
def ramps(**k):   # hand-picked ramps for one hour of the day; the other materials keep theirs
    R = RAMP.copy()
    for n, v in k.items(): R[MATS[n]] = [[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in v.split()]
    return R
EVE = ramps(sky='6d5a7e 8f6677 b87468 d68a5c eca75e f8c678 fde0a0 fff4cc', fog1='a07066 b07e68 c08e6c d0a074 deb27e eac68e f3daa6 fbecc4', fog2='584a56 6e5856 84685a 9a7c5e b09264 c4a86e d8c080 ead69a', fog3='242a38 2e363c 3a4540 4a5642 5e6a46 78804c 989a56 bcb868',
            near='0e111c 141a22 1c2428 26302e 344034 4a523a 6a6c42 908a50', grass='1a2630 243430 324632 465c34 62763a 88903e b6ac4c e4cc66', leaf='1c2a2e 2a3c30 3e5432 587036 7c883a a69c40 cfae4a f4cc68', wood='17131c 2a1c24 44282a 653a30 8c5236 b47242 d89a56 f6c878', road='2c2a38 3a343c 4c4244 60524a 7a6652 98805e b69c70 d2ba88')
def view(L, off): o = L.__class__.__new__(L.__class__); a = int(round(off)) % WS; o.m, o.s, o.e = L.m[:, a:a + W + 2 * PAD], L.s[:, a:a + W + 2 * PAD], L.e[:, a:a + W + 2 * PAD]; return o   # the 480 px of an endless strip that are on screen
def comp(parts, R=RAMP, mirror=None):   # compose() with its own ramps; mirror = (y0, wet mask, strength, t): still water below row y0, every row slips a little
    m = np.zeros((H, W), np.uint8); v = np.zeros((H, W), np.float32)
    for q in parts:
        L, dx, dy, li = q; dx, dy = int(round(dx)), int(round(dy)); a = slice(PAD - dy, PAD - dy + H), slice(PAD - dx, PAD - dx + W); lm = L.m[a]; k = lm > 0
        if mirror and L is mirror[4]:   # everything behind this layer is mirrored in the road, the layer itself is not
            y0, wet, st, t, _ = mirror; ys = np.arange(y0, H); src = np.clip(2 * y0 - ys - 1 - ((ys - y0) * .5).astype(int), 0, H - 1); xs = np.clip(np.arange(W)[None] + np.round(1.4 * np.sin(ys * .9 + t * 2.4)).astype(int)[:, None], 0, W - 1)
            rm, rv = m[src[:, None], xs], v[src[:, None], xs] * st; z = wet[y0:] & (rm > 0) & (rv > .06); m[y0:][z] = rm[z]; v[y0:][z] = rv[z]
        m[k] = lm[k]; v[k] = np.maximum(L.s[a] * li, L.e[a])[k]
    return R[m, np.clip(np.floor(v * 8 + (BAYER - .5) * .3), 0, 7).astype(np.uint8)]
def over(img, L, dx, dy, li, R=RAMP):   # one layer in front of a finished picture, any whole-pixel offset; paints into img
    dx, dy = int(round(dx)), int(round(dy)); y0, y1, x0, x1 = max(0, dy - PAD), min(H, dy + L.m.shape[0] - PAD), max(0, dx - PAD), min(W, dx + L.m.shape[1] - PAD); a = slice(y0 - dy + PAD, y1 - dy + PAD), slice(x0 - dx + PAD, x1 - dx + PAD); b = slice(y0, y1), slice(x0, x1)
    m = L.m[a]; k = m > 0; v = np.maximum(L.s[a] * (li[b] if isinstance(li, np.ndarray) else li), L.e[a])[k]; img[b][k] = R[m[k], np.clip(np.floor(v * 8 + (BAYER[b][k] - .5) * .3), 0, 7).astype(np.uint8)]; return img
def bands(g, n=6): return np.floor(np.clip(g, 0, 1) * n + BAYER * .95) / n
def tint(img, g, add, n=7, mul=0.):
    q = bands(g, n).astype(np.float32)[..., None]; add = np.asarray(add, np.float32); return np.clip(img * (1 + q * mul) + q * np.array(add), 0, 255).astype(np.uint8)   # light in hard bands
def beam(img, x, y, a, ln=230, spread=.30, half0=5, pool=None):   # a headlight cone to the left of (x, y), its pool on the road
    d = np.maximum(x - XX, 0); g = np.clip(1 - np.abs(YY - y - d * .06) / (half0 + d * spread), 0, 1) ** .7 * np.clip(1 - d / ln, 0, 1) ** 1.2 * (d > 0)
    if pool: g = np.maximum(g, np.clip(1 - np.hypot((XX - x + pool[1]) / pool[1], (YY - pool[0]) / pool[2]), 0, 1) ** .8 * (XX < x + 3))
    return tint(img, a * g, (64, 48, 22), 8, 1.1)
def puffs(img, ps, col):   # soft balls of spray, steam or smoke [(x, y, r, a)]
    g = np.zeros((H, W), np.float32)
    for x, y, r, a in ps:
        if a > .02 and -r < x < W + r: g = np.maximum(g, a * np.clip(1 - np.hypot(XX - x, (YY - y) * 1.5) / r, 0, 1))
    if not g.any(): return img
    q = bands(g + .12 * got('pf', lambda: blobs((H, W), 77, 12, 3)) * (g > .03), 5)[..., None]; return np.clip(img * (1 - q) + np.array(col) * q, 0, 255).astype(np.uint8)
def bloom(img, cx, cy, r, col=(255, 200, 110), a=.5, steps=5):   # the engine's bloom, computed only where it shines
    y0, y1, x0, x1 = max(0, int(cy - r)), min(H, int(cy + r) + 2), max(0, int(cx - r)), min(W, int(cx + r) + 2)
    if y0 >= y1 or x0 >= x1: return img
    b = slice(y0, y1), slice(x0, x1); d = np.clip(1 - np.hypot(XX[b] - cx, YY[b] - cy) / r, 0, 1) ** 1.6; d = np.floor(d * steps + BAYER[b] * .9) / steps * a; p = img[b]; img[b] = np.clip(p + (np.array(col, np.float32) - p * .4) * d[..., None], 0, 255); return img
def px(img, x, y, c, a=1.):
    x, y = int(x), int(y)
    if 0 <= x < W and 0 <= y < H: img[y, x] = (img[y, x] * (1 - a) + np.array(c) * a).astype(np.uint8)

# ---------------------------------------------------------------- the forest road from the side: endless strips
def endless(L):
    i = np.arange(-PAD, WS + W + PAD) % WS + PAD
    for n in 'mse': setattr(L, n, getattr(L, n)[:, i])
    return L
def spruce(h, w, mat, seed, shade):   # (sprite, foot x, foot y)
    def f(): L = Layer(w=w + 26, h=h + 8); conifer(L, w // 2 + 13, h + 2, h, w, mat, seed, shade); return L
    return got(('spruce', h, w, mat, seed), f), w // 2 + 13, h + 2
def oak(h, r, mat, bark, seed, shade, light=(-.6, -.8)):   # a broad crown on a trunk
    def f():
        q = np.random.default_rng(seed); L = Layer(w=2 * r + 40, h=h + 8); c = r + 20; trunk(L, c, h * .35, h + 2, max(4, r // 5), bark, seed, shade - .02, -1, 3)
        foliage(L, [(c + q.uniform(-.5, .5) * r, h * q.uniform(.22, .52), r * q.uniform(.4, .62), h * q.uniform(.12, .2)) for _ in range(9)] + [(c - r * .2, h * .26, r * .55, h * .18)], mat, seed, light, shade, .44, .62); return L
    return got(('oak', h, r, mat, seed), f), r + 20, h + 2
def forest(i, eve): return got(('forest', i, eve), lambda: _forest(i, eve))
@cached
def _forest(i, eve):   # i = 0 far .. 2 near; a wall of trees with gaps
    def f():
        L = Layer(w=WS, h=H); r = np.random.default_rng(40 + i); y = (158, 176, 192)[i]; mat = ('fog1', 'fog2', 'fog3')[i]; x = 0
        h, w, st, sh_ = ((66, 30, 13, .36), (104, 46, 26, .36), (150, 62, 64, .34))[i]
        if i < 2: L.put(L.yy > y - (30, 26)[i] + 6 * np.sin(L.xx * 2 * np.pi / WS * 5) + 5 * np.sin(L.xx * 2 * np.pi / WS * 13), mat, sh_ - .04)
        while x < WS - st * .6:
            v = int(r.integers(5)); q = .72 + .12 * v
            z = oak(int(h * .86 * q), int(w * .8 * q), 'leaf' if i == 2 and eve else mat, 'wood' if i == 2 and eve else mat, 60 + v, sh_ + .06 * eve) if r.random() < (.42 if eve else .16) else spruce(int(h * q), int(w * q), mat, 50 + v, sh_)
            yy0 = int(y + r.integers(-3, 4)); [stamp(L, z[0], x + a - z[1], yy0 - z[2]) for a in (-WS, 0, WS)]; x += int(st * r.uniform(.6, 1.5))
        return endless(L)
    return f()
def verge(eve):   # bank, road and the grass between
    def f():
        L = Layer(w=WS, h=H); g = streaks(L.m.shape, 5, 6, 26); st = blobs(L.m.shape, 6, 26, 3); wave = 3 * np.sin(L.xx * 2 * np.pi / WS * 7) + 2 * np.sin(L.xx * 2 * np.pi / WS * 17)
        k = L.yy > 188 + wave; L.put(k, 'grass', np.clip(.52 - .012 * (L.yy - 188) + .10 * st + .05 * g, 0, 1)); tufts(L, 0, WS, lambda x: 192 + 3 * np.sin(x * 2 * np.pi / WS * 7) + 2 * np.sin(x * 2 * np.pi / WS * 17), 'grass', 7, 3, 9, .50, 3)
        tufts(L, 0, WS, 207, 'grass', 8, 2, 7, .40, 4); k = L.yy >= 207; L.put(k, 'road', np.clip(.60 + .05 * g + .05 * st - .004 * (L.yy - 207), 0, 1)); L.s[k & (L.yy < 209)] = .34
        for x in range(0, WS, 48): L.put(L.poly([(x + 8, 217), (x + 30, 217), (x + 29, 219), (x + 6, 219)]), 'white', .66)
        for x in range(20, WS, 120):   # white posts along the road, with a red cap
            q = L.rect(x, 188, 4, 17); L.put(q, 'white', .72); L.rim(q, -1, 0, .1, -.2); L.put(L.rect(x, 191, 4, 3), 'red', .62)
        return endless(L)
    return got(('verge', eve), f)
def near_grass():
    def f():
        L = Layer(w=WS, h=H); g = streaks(L.m.shape, 9, 4, 16); r = np.random.default_rng(3); k = L.yy > 247 + 2 * np.sin(L.xx * 2 * np.pi / WS * 9); L.put(k, 'grass', np.clip(.34 - .008 * (L.yy - 246) + .06 * g, 0, 1)); tufts(L, 0, WS, 250, 'grass', 11, 4, 13, .40, 2); tufts(L, 0, WS, 262, 'near', 12, 6, 16, .34, 2)
        for _ in range(46):   # umbels and ears that catch the light
            x, h = int(r.integers(4, WS - 4)), int(r.integers(6, 12)); L.put(L.rect(x, 252 - h, 1, h), 'grass', .3); [L.put(L.rect(x + a, 252 - h + b, 1, 1), 'paper', .78) for a, b in ((-2, 0), (0, -1), (2, 0), (-1, -1), (1, -1), (0, 0))]
        return endless(L)
    return got('near', f)
def trunks():   # the nearest thing: dark trunks and twigs that slide past the camera
    def f():
        L = Layer(w=WS, h=H); r = np.random.default_rng(17)
        for x, w in ((130, 22), (660, 30)):
            z = Layer(w=150, h=H); trunk(z, 75, -PAD, H + PAD, w, 'near', x, .30, -1, 4, roots=False); branch(z, 75 + w // 2, 60, 28, 46, 4, 'near', x + 1, .26, 3); branch(z, 75 - w // 2, 34, 150, 44, 4, 'near', x + 2, .26, 3); foliage(z, [(70, -8, 60, 16), (104, 8, 26, 12), (34, 4, 26, 11)], 'near', x, base=.36, amp=.3, dens=.5)
            k = (z.m > 0) & ~sh(z.m > 0, 2, 0) & (z.yy > 14); z.s[k] = np.clip(z.s[k] + .26, 0, 1); [stamp(L, z, x + a - 75) for a in (-WS, 0, WS)]
        return endless(L)
    return got('trunks', f)
def eve_sky():
    def f():
        L = Layer(); c = blobs(L.m.shape, 4, 60, 3) * .5 + .5 * streaks(L.m.shape, 5, 40, 120, keep=.2); d = np.hypot(L.xx - 120, (L.yy - 140) * 1.3); L.put(L.yy > -99, 'sky', np.clip(.30 + .0034 * L.yy + .34 * np.clip(1 - d / 230, 0, 1), 0, .95))
        for y, a in ((22, .20), (44, .16), (70, .14)): k = (np.abs(L.yy - y - 5 * np.sin(L.xx / 60 + y)) < 5 + 4 * c) & (c > .02); L.add(k, a); L.add(k & ~sh(k, 0, -1), -.1)
        L.put(L.ell(120, 122, 17, 17), 'sky', S(7), .97); return L
    return got('esky', f)
def rain_sky():
    def f(): L = Layer(); c = blobs(L.m.shape, 14, 70, 3); L.put(L.yy > -99, 'sky', np.clip(.16 + .0016 * L.yy + .10 * c, 0, 1)); return L
    return got('rsky', f)

def c3_road(t, T, c):   # a warm evening. The bus comes along the forest road and we travel with it for a while
    v = 96; roll = v * t; nx = 148 + 400 * (1 - ease(min(1, (t + .9) / 4.2))) - 44 * ease((t - 3.2) / max(1., T - 3.2)); world = -roll                       # the bus drives left, so the woods slide right
    dip = int(np.sin(t * 5.3) * np.sin(t * 1.7) > .55); b = bus.small('then', nx, 228, roll + 548 - nx, 'few', dip); warm = 1 + .05 * np.sin(t * .8)
    im = comp([(eve_sky(), 0, 0, 1), (view(forest(0, 1), world * .10), 0, 0, 1), (view(forest(1, 1), world * .26), 0, 0, 1), (view(forest(2, 1), world * .55), 0, 0, 1), (view(verge(1), world), 0, 0, 1)], EVE)
    q = np.clip(1 - np.abs((YY - 229) / 4), 0, 1) * (XX > nx - 4) * (XX < nx + 224); im = np.clip(im * (1 - .5 * bands(q, 4)[..., None]), 0, 255).astype(np.uint8)          # its shadow
    over(im, b, 0, 0, 1.04 * warm, EVE)
    s = np.clip(np.sin((XX + YY * .62 - t * 11) / 43) * 1.5 + np.sin((XX + YY * .62 - t * 11) / 17 + 2) * .6 - .55, 0, 1) * np.clip(1 - np.hypot((XX - 150) / 330, (YY - 120) / 190), 0, 1); im = tint(im, s * .5, (74, 48, 12), 5)      # sunbeams through the crowns
    im = bloom(im, 120, 122, 92, (255, 214, 130), .55, 7); im = bloom(im, nx + 2, 206, 15, (255, 236, 170), .6, 4)
    for i in range(16):   # seeds and dust in the low sun, golden leaves whirling up behind the bus
        x = (i * 71 + 40 * np.sin(i) + t * (14 + 9 * (i % 3))) % W; y = 70 + (i * 37 % 140) + 6 * np.sin(t * .9 + i); px(im, x, y, (255, 232, 160), .75 * (.5 + .5 * np.sin(t * 1.3 + i * 2)))
    for i in range(9):
        a = (t * 1.1 + i * .37) % 1.6; x = nx + 214 + a * (60 + 9 * i % 40); y = 228 - 26 * np.sin(min(1, a / 1.6) * np.pi) * (.4 + .1 * (i % 5)); [px(im, x + j, y + (j + int(t * 8) + i) % 2, (226, 142, 58) if i % 2 else (248, 190, 88)) for j in range(2)]
    over(im, view(near_grass(), world * 1.25), 0, 0, 1, EVE); return over(im, view(trunks(), world * 2.1), 0, 0, .95, EVE)

def flood():
    def f(): r = streaks((H, W), 93, 10, 40, keep=.4); return (YY > 209) & (r > -.8)
    return got('flood', f)
def c4_rain(t, T, c):   # the same road in November: night, flood, glowing windows
    v = 62; roll = v * t; nx = 470 - 240 * ease(min(1, (t + 1.) / 3.6)) - 128 * min(1, max(0, (t - .5) / T)); world = -roll; b = bus.small('then', nx, 230, roll - nx, 'hats', int(np.sin(t * 7) > .7)); ng = view(near_grass(), world * 1.25)
    d = np.clip(1 - np.hypot((XX - nx - 110) / 190, (YY - 214) / 60), 0, 1); glow = .62 + .55 * d
    im = comp([(rain_sky(), 0, 0, 1), (view(forest(0, 0), world * .10), 0, 0, .62), (view(forest(1, 0), world * .26), 0, 0, .66), (view(forest(2, 0), world * .55), 0, 0, .70), (view(verge(0), world), 0, 0, glow * .8), (b, 0, 0, .74), (ng, 0, 0, .7)], RAMP, (231, flood(), .72, t, ng))
    a = np.clip((560 - nx) / 120, 0, 1); im = beam(im, nx + 2, 208, .85 * a, 235, .26, 4, (232, 96, 13)); im = bloom(im, nx + 2, 209, 26, (255, 230, 160), .8 * a, 5)
    if nx < W: im = tint(im, np.clip(1 - np.hypot((XX - nx - 122) / 150, (YY - 168) / 60), 0, 1) ** 1.5 * .5, (70, 44, 14), 6)                                             # the windows light the rain
    for wx, k in ((54, 1.), (171, .7)):   # water thrown up by the wheels
        im = puffs(im, [(nx + wx + 9 + 13 * j + 3 * np.sin(t * 9 + j), 227 - (5 + 7 * j) * k * (.8 + .2 * np.sin(t * 11 + j * 2)), 7 + 4 * j, .62 * k * (1 - .2 * j)) for j in range(4)] + [(nx + wx - 10, 229, 8, .5 * k)], (150, 170, 178))
    for i in range(70):   # rings on the flood
        q = (t * 2.2 + i * .377) % 1; x = (i * 97 + int(t * 2.2 + i * .377) * 53 + roll) % W; y = 212 + (i * 31 + int(t * 2.2 + i * .377) * 17) % 50; w = int(1 + 4 * q); [px(im, x + s * w, y, (150, 176, 190), .55 * (1 - q)) for s in (-1, 1)]
    im = stop.rain(im, t, False, .9); return over(im, view(trunks(), world * 2.1), 0, 0, .8)

# ---------------------------------------------------------------- the Passenger from behind, big (hat, collar, shoulders); middle x 86, brim y 128
def him_back():
    def f():
        L = Layer(); x = 86; k = part(L, shape(L, [(x - 66, 330), (x - 66, 236), (x - 58, 204), (x - 36, 188), (x - 14, 180), (x + 14, 180), (x + 36, 188), (x + 58, 204), (x + 66, 236), (x + 66, 330)]), 'coat', 3); g = streaks(L.m.shape, 5, 14, 60, axis=0, keep=.62)
        L.s[k] = np.clip(np.where(L.xx > x + 44, S(5), np.where(L.xx > x + 8, S(4), S(3)))[k] + .05 * g[k], 0, 1)
        for a in ([(x, 186), (x + 1, 330)], [(x - 44, 208), (x - 38, 250), (x - 42, 330)], [(x + 44, 208), (x + 40, 250), (x + 43, 330)], [(x - 20, 226), (x - 24, 330)], [(x + 24, 236), (x + 21, 330)]): z = wr.strand(L, a) & k; L.s[z] = S(1); q = sh(z, 1, 0) & k; L.s[q] = S(5)
        for a in ([(x + 30, 194), (x + 46, 206), (x + 55, 224)], [(x - 30, 194), (x - 46, 206), (x - 54, 222)]): z = wr.strand(L, a) & k; L.s[z] = S(2)
        q = part(L, L.rect(x - 15, 150, 30, 26), 'pale', 3); tone(L, q & (L.xx > x + 4), 4); tone(L, q & (L.yy < 156), 1); L.put(L.poly([(x - 16, 140), (x + 16, 140), (x + 15, 158), (x + 8, 154), (x, 159), (x - 8, 154), (x - 15, 158)]), 'void', S(5))      # neck, short dark hair
        for sd in (-1, 1): q = part(L, shape(L, [(x + sd * 17, 141), (x + sd * 21, 142), (x + sd * 21, 151), (x + sd * 17, 154)]), 'pale', 4 if sd > 0 else 3)
        q = part(L, shape(L, [(x - 26, 190), (x - 23, 168), (x - 12, 163), (x + 12, 163), (x + 23, 168), (x + 26, 190), (x, 196)]), 'coat', 4); tone(L, q & (L.xx > x + 6), 5); tone(L, q & (L.yy > 188), 2); L.s[q & (L.yy < 166)] = S(6)      # collar turned up
        q = part(L, shape(L, [(x - 32, 128), (x - 30, 92), (x - 20, 80), (x, 86), (x + 20, 79), (x + 30, 92), (x + 32, 128)]), 'coat', 4); tone(L, q & (L.xx > x + 10), 5); tone(L, q & (L.xx < x - 18), 3); L.add(q, .05 * g)
        z = shape(L, [(x - 14, 84), (x, 90), (x + 14, 83), (x + 6, 104), (x - 4, 104)]) & q; tone(L, z, 2)
        z = q & (L.yy > 113); L.put(z, 'red', S(3)); L.s[z & (L.xx > x + 10)] = S(4); L.s[z & (L.yy < 115)] = S(2)
        q = part(L, shape(L, [(x - 62, 128), (x - 40, 124), (x, 126), (x + 40, 123), (x + 62, 126), (x + 58, 134), (x + 30, 139), (x, 140), (x - 32, 140), (x - 58, 136)]), 'coat', 4); tone(L, q & (L.yy > 134), 2); L.s[q & ~sh(q, 0, 1)] = S(6)
        for i in range(17): X, Y = x - 56 + (i * 41) % 112, 142 + (i * 29) % 90; L.add(L.rect(X, 189 + (i * 23) % 70, 1, 3) & k, .14)      # drops on the cloth
        return outline(L)
    return got('him', f)
def rimlight(img, L, dx, dy, a, col, side=1, w=2):   # warm light on the edges of a dark figure that face it
    m = L.m > 0; e = got(('rim', id(L), side, w), lambda: m & ~sh(m, -side * w, w // 2)); m = sh(e, int(dx), int(dy))[PAD:PAD + H, PAD:PAD + W]; img[m] = np.clip(img[m] * (1 - a * .75) + np.array(col) * a * .75, 0, 255).astype(np.uint8); return img

# ---------------------------------------------------------------- the road into the fog, seen from the stop
VX, VY = 262, 104   # vanishing point
def fog_road(): return got('fogroad', _fog_road)
@cached
def _fog_road():   # -> list of (depth, Layer) back to front
    a = Layer(); d = np.hypot((a.xx - VX) / 1.5, a.yy - VY); n = blobs(a.m.shape, 3, 60, 3); a.put(a.yy > -99, 'fog1', np.clip(.66 - d / 330 + .07 * n, .04, 1)); out = [(0, a)]; r = np.random.default_rng(5)
    g = Layer(); p = np.maximum(g.yy - VY, .1) / 158; u = (g.xx - VX) / p; st = streaks(g.m.shape, 6, 8, 40); b = g.yy > VY + 2; road = b & (u > -165) & (u < 175)
    g.put(b, 'fog3', np.clip(.70 - .34 * p + .06 * st, 0, 1)); g.put(road, 'road', np.clip(.72 - .20 * p + .06 * st + .05 * n, 0, 1)); g.put(road & (np.abs(u - 5) < 4) & ((np.log(np.maximum(p, .01)) * 5) % 1 > .45), 'white', np.clip(.66 - .1 * p, 0, 1)); [g.add(road & (np.abs(u - q) < 14), -.06) for q in (-70, 78)]
    z = road & ((np.abs(u + 162) < 5) | (np.abs(u - 172) < 5)); g.put(z, 'grass', .4); out.append((.02, g))
    for i, k in enumerate((.10, .16, .25, .38, .56, .84)):
        L = Layer(); mat = ('fog1', 'fog1', 'fog2', 'fog2', 'fog3', 'near')[i]; v = (.44, .36, .50, .36, .34, .26)[i]
        for sd in (-1, 1):
            for j in range(9 - i):
                x = VX + sd * k * (210 + 62 * j + r.uniform(0, 34)); w = max(2, k * r.uniform(20, 32)); y = VY + 158 * k * r.uniform(.94, 1.04)
                if -30 < x < W + 30:
                    hw = int(w * 1.1 + 8 * k + (70 * k + 24) * (i > 0)) + 2; z = Layer(w=2 * hw, h=H); trunk(z, hw, -PAD, y, w, mat, int(r.integers(999)), v, -sd, r.uniform(-8, 8) * k)      # on a narrow canvas: much faster
                    if i > 0: branch(z, hw, y - 90 * k - 60, 90 - sd * 60, 60 * k + 14, max(1, 6 * k), mat, int(r.integers(999)), v - .04, 3)
                    stamp(L, z, round(x) - hw)
            if i > 1: tufts(L, *((-PAD, int(VX - 172 * k)) if sd < 0 else (int(VX + 182 * k), W + PAD)), VY + 158 * k + 3, mat if i > 3 else 'fog2', 70 + i, 3, int(5 + 14 * k), v + .05, 2)
        out.append((k, L))
    return out
FOG = np.array((92, 124, 136), np.float32)
def c7_bus(t, T, c):   # two lights in the fog, then the bus, then its empty windscreen. He gets up
    P = fog_road(); u = min(1, max(0, (t - .3) / (T * .80))); z = 1 + 9.5 * (1 - u) ** 1.9; k = 1 / z; size = int(round(190 * k / 2)) * 2 if k > .3 else int(190 * k); base = int(VY + 158 * k); bx = int(round(VX + 16 * k)); sway = 5 * (t / T - .5)
    far = [q for q in P if q[0] <= k + .02]; near = [q for q in P if q[0] > k + .02]; li = lambda d: 1 + .30 * np.clip(1 - np.abs(np.hypot((XX - bx) / 1.2, YY - base + 50 * k) / 200), 0, 1) * min(1, k * 2.2)
    im = comp([(L, sway * d * 2, 0, li(d)) for d, L in far]); q = bands(np.clip(1 - np.hypot((XX - bx) / (105 * k + 4), (YY - base) / (13 * k + 1)), 0, 1), 5)[..., None]; im = np.clip(im * (1 - .6 * q), 0, 255).astype(np.uint8)
    a = np.clip((k - .10) / .42, 0, 1) ** .8; still = u >= 1; turn = int(max(0, t - T * .84) * 2.2) % 4 if still else int(t * 1.6) % 4; L = bus.front('dead', max(24, size), bx, base - (still and int(t * 7) % 4 == 0), turn); m = L.m[PAD:PAD + H, PAD:PAD + W] > 0; r = comp([(L, 0, 0, .86)])
    im[m] = (r[m] * a + (FOG * .5 + im[m] * .5) * (1 - a)).astype(np.uint8)
    low = got('fogbank', lambda: blobs((H, WS + W), 31, 70, 3))[:, int(t * 5) + 200:int(t * 5) + 200 + W]; q = bands(np.clip(.75 + .6 * low, 0, 1) * np.clip(1.15 - np.abs(YY - 146) / 84, 0, 1) * np.clip(1.25 - .8 * k, 0, 1) * .86, 7)[..., None] * (~m if a > .3 else m | True)[..., None]; im = np.clip(im * (1 - q) + FOG * q, 0, 255).astype(np.uint8)
    drift = got('fogbank', lambda: blobs((H, WS + W), 31, 70, 3)); o = int(t * 9); g = np.clip(.55 + .8 * drift[:, o:o + W], 0, 1) * np.clip(1 - np.abs(YY - base + 22 * k) / (30 + 60 * k), 0, 1); q = bands(g * (.75 - .42 * k), 6)[..., None]; im = np.clip(im * (1 - q) + FOG * q, 0, 255).astype(np.uint8)     # fog bank between it and us
    for i, (x, y) in enumerate(bus.LAMPS(max(24, size), bx, base)):
        on = min(1, t / 1.2) * (1 if i else .9 + .1 * np.sin(t * 5)); im = bloom(im, x, y, 26 + 74 * k ** .6, (255, 226, 150), .62 * on, 7); im = bloom(im, x, y, 5 + 14 * k, (255, 246, 214), .8 * on, 3)
        gl = np.clip(1 - np.abs(XX - x - (x - bx) * (YY - y) / 260) / (6 + 22 * k), 0, 1) * np.clip((YY - base) / 4, 0, 1) * np.clip(1 - (YY - base) / (30 + 80 * k), 0, 1); im = tint(im, .6 * gl * on, (110, 82, 34), 6)            # long lights on the wet road
    for d, L in near: over(im, L, sway * d * 2, 0, .95)
    up_ = ease((t - .16 * T) / (.42 * T)); dy = round(74 * (1 - up_)) + round(.5 + .5 * np.sin(t * 1.5)); dx = -round(sway * 1.5); h = him_back(); over(im, h, dx, dy, .62 + .3 * k)
    return rimlight(im, h, dx, dy, min(1, .2 + 1.0 * k) * min(1, t), (250, 206, 128))

# ---------------------------------------------------------------- the windows, close
TW_, KIND = 124, 'abcdeacbedacebdaecbdacE'   # one window every 124 px; E = the empty seat, always the last one that comes
def pane(kind): return got(('pane', kind), lambda: _pane(kind))
@cached
def _pane(kind):   # one length of the bus side with its window: glass x 12..112, y 46..182
    i = 'abcdeE'.index(kind); L = Layer(w=TW_, h=H); sp = L.m.shape; st, g, gv = blobs(sp, 100 + i, 26, 3), streaks(sp, 110 + i, 6, 24), streaks(sp, 120 + i, 8, 34, axis=0); A = L.yy > -99
    L.put(A, 'white', np.clip(.60 + .05 * st + .03 * g - .0009 * (L.yy - 20), 0, 1)); L.put(A & (L.yy < 20), 'red', np.clip(.52 + .05 * st, 0, 1)); low = A & (L.yy > 212); L.put(low, 'red', np.clip(.54 + .05 * st + .03 * g - .003 * (L.yy - 212), 0, 1))
    for y in (18, 208): L.put(L.rect(-PAD, y, 200, 5), 'metal', S(4)); L.s[L.rect(-PAD, y, 200, 1)] = S(6); L.s[L.rect(-PAD, y + 4, 200, 1)] = S(2)
    L.add(L.rect(0, 23, 1, 260), -.25); L.add(L.rect(1, 23, 1, 260), .10); [L.add(L.rect(5, y, 2, 2), -.16) or L.add(L.rect(5, y, 1, 1), .3) for y in range(30, 268, 11)]; [L.add(L.rect(x, y, 2, 2), -.16) or L.add(L.rect(x, y, 1, 1), .3) for x in range(10, 124, 9) for y in (13, 27, 203, 217)]
    L.add(A & (gv < -.4) & (L.yy > 180), -.08); L.add(A & (gv > .8) & (L.yy > 186), -.1)
    o = rr(L, 6, 40, 112, 148, 16); L.put(o, 'metal', S(4)); L.rim(o, 0, -1, .25, -.25); L.rim(o, -1, 0, .15, -.15); o = rr(L, 9, 43, 106, 142, 14); L.put(o, 'void', .5); k = rr(L, 12, 46, 100, 136, 11)
    v = np.where(L.yy < 84, S(4), np.where(L.yy < 132, S(3), S(2))) + .03 * st; L.put(k, 'glow', v, v * .92); L.put(k & (L.yy < 58), 'paper', S(4), .56); L.put(k & (L.yy == 58), 'wood', .4, .3)
    q = k & rr(L, 74, 70, 60, 58, 6); L.put(q, 'metal', S(3), .42); q = k & rr(L, 77, 73, 60, 52, 5); L.put(q, 'fog3', S(3), .36); [L.put(q & L.rect(x, 70, 5, 60), 'fog3', S(2), .25) for x in (84, 99)]      # the window on the far side, trees behind it
    L.put(k & L.rect(-9, 66, 200, 2), 'metal', S(5), .6)
    q = k & rr(L, *((66, 88, 38, 110, 13) if kind == 'E' else (72, 118, 34, 90, 12))); L.put(q, 'plum', S(4), .52); L.put(q & ~sh(q, 0, 2), 'plum', S(6), .76); L.put(q & ~sh(q, -2, 0), 'plum', S(3), .4); [L.put(q & L.rect(x, 126 if kind != 'E' else 98, 1, 90), 'plum', S(3), .42) for x in ((81, 89, 97) if kind != 'E' else (76, 85, 94))]      # seat back
    if kind == 'E':
        q = k & rr(L, 20, 146, 66, 50, 9); L.put(q, 'plum', S(5), .62); L.put(q & ~sh(q, 0, 2), 'plum', S(7), .86); [L.put(q & L.rect(x, 152, 1, 40), 'plum', S(4), .5) for x in (36, 52, 68)]
        z = k & L.poly([(46, 58), (66, 58), (96, 182), (18, 182)]); L.e[z] = np.clip(L.e[z] + .14, 0, 1); L.s[z] = np.clip(L.s[z] + .1, 0, 1)      # one warm lamp just for this seat
    else:   # in profile, facing where the bus goes. The collar hides the face
        x, y, br, cw, ch = dict(a=(56, 100, 31, 15, 20), b=(54, 106, 25, 14, 15), c=(58, 97, 34, 16, 23), d=(55, 108, 21, 15, 17), e=(57, 102, 29, 14, 18))[kind]; V = lambda q, s, e: L.put(q & k, 'void', s, e)
        for q, m, s, e in ((shape(L, [(x - 34, 230), (x - 27, 160), (x - 18, y + 40), (x - 6, y + 30), (x + 14, y + 30), (x + 27, y + 44), (x + 33, 170), (x + 36, 230)]), 'coat', S(1), .10), (shape(L, [(x - 13, y), (x + 13, y), (x + 14, y + 20), (x + 9, y + 32), (x - 8, y + 32), (x - 13, y + 22), (x - 16, y + 14)]), 'void', S(4), .08),
                           (shape(L, [(x - 16, y + 18), (x - 6, y + 22), (x + 12, y + 20), (x + 19, y + 24), (x + 22, y + 44), (x - 4, y + 48), (x - 17, y + 38)]), 'coat', S(2), .2), (shape(L, [(x - cw, y + 1), (x - cw + 1, y - ch + 4), (x - 4, y - ch - 2), (x + 2, y - ch + 2), (x + cw - 3, y - ch - 1), (x + cw, y + 1)]), 'coat', S(2), .16)): q &= k; L.put(q, m, s, e); z = q & ~sh(q, 0, 1); L.put(z, 'wood', S(5), .62); z = q & ~sh(q, 1, 0) & ~z & (L.yy < y + 60); L.put(z, 'wood', S(3), .42)
        q = L.rect(x - cw, y - 5, 2 * cw, 5) & k; L.put(q, 'red', S(3), .40); q = shape(L, [(x - br, y + 2), (x - br * .5, y - 1), (x + br * .5, y - 1), (x + br, y + 1), (x + br * .6, y + 5), (x - br * .6, y + 6)]) & k; L.put(q, 'coat', S(1), .12); L.put(q & ~sh(q, 0, 1), 'wood', S(6), .74)
        z = wr.strand(L, [(x + 12, y + 44), (x + 4, 160), (x + 6, 184)]) & k; L.put(z, 'coat', S(4), .4)
    for a, w, d in ((30, 5, .13), (39, 2, .13), (92, 7, .10)): q = k & (np.abs(L.xx + (L.yy - 110) * .45 - a) < w); L.e[q] = np.clip(L.e[q] + d, 0, 1)      # shine
    d = blobs(sp, 130 + i, 15, 3) + np.clip((L.yy - 152) / 30, 0, 1) * .9 + .35 * gv; q = k & (d > .95); L.e[q] *= .6; L.s[q] *= .6; q = k & (d > 1.4); L.put(q, 'wood', S(2), .2)
    for j, (x, y, rx, ry) in enumerate(((8, 206, 18, 12), (100, 196, 20, 12), (60, 262, 30, 18), (120, 40, 10, 14), (30, 14, 20, 6))): bus.rust(L, A & ~k & L.ell(x + 7 * i, y, rx, ry), 140 + 10 * i + 2 * j, .46)
    return L
def c7_windows(t, T, c):   # they pass him one by one; the last window that comes is the one with the empty seat
    t1 = c.word(52, 14) + .25; n = len(KIND); s1 = 128.; D0 = s1 / TW_; tt = min(t, t1); x0 = 236 - TW_ // 2 - (n - 1) * TW_   # steady, then braking for 1.6 s until the empty seat stands in front of him
    br = 1.7; dist = lambda q: s1 * (min(q, t1 - br) + (br - max(0, t1 - q) ** 2 / br) / 2 * (q > t1 - br)); go = dist(t1) - dist(tt); X = x0 + go + (0 if t < t1 else 0)
    o = got('blank', Layer).copy(); bob = int(np.sin(t * 6.1) > .8) * (t < t1); first = int(np.floor((-PAD - X) / TW_)); cells = [(j, X + j * TW_) for j in range(first, first + 6)]
    for j, x in cells:
        P = pane(KIND[j % n]); x, y = int(round(x)), bob; a, b = max(-PAD, x), min(W + PAD, x + TW_)
        if a < b:
            for q in 'mse': getattr(o, q)[max(0, y):, a + PAD:b + PAD] = getattr(P, q)[:P.m.shape[0] - y, a - x + PAD:b - x + PAD]
    im = comp([(o, 0, 0, .72)]); lampsway = np.sin(t * 1.7)
    for j, x in cells:   # hanging straps inside swing together, a drop falls from a brim now and then
        x = int(round(x))
        for q in (30, 48): dx = int(round(1.6 * lampsway)); [px(im, x + q + int(dx * i / 9), 68 + i + bob, (38, 24, 26)) for i in range(9)]; [px(im, x + q + dx + a, 77 + b + bob, (38, 24, 26)) for a, b in ((-1, 0), (1, 0), (-2, 1), (2, 1), (-2, 2), (2, 2), (-1, 3), (0, 3), (1, 3))]
        p = (t * .55 + j * .37) % 1
        if KIND[j % n] != 'E' and p < .3: px(im, x + 30, 104 + 190 * p * p * 4 + bob, (255, 226, 160), .8)
    f = max(0, 1 - abs((X + (n - 1) * TW_ + TW_ / 2) - 236) / 420) * min(1, max(0, (t - t1 + .8) / .8)); im = tint(im, f * .55 * np.clip(1 - np.hypot((XX - 236) / 100, (YY - 112) / 92), 0, 1), (64, 40, 10), 6)
    glow = sum(np.clip(1 - np.abs(XX - x - TW_ / 2) / 78, 0, 1) for _, x in cells) * np.clip((YY - 196) / 60, 0, 1); im = tint(im, .25 * glow, (60, 36, 10), 5); g = got('wfog', lambda: blobs((H, WS + W), 33, 46, 3)); q = bands(np.clip(.4 + g[:, int(t * 15):int(t * 15) + W], 0, 1) * np.clip((YY - 176) / 110, 0, 1) * .7, 5)[..., None]; im = np.clip(im * (1 - q) + FOG * .55 * q, 0, 255).astype(np.uint8)
    h = him_back(); dx = -14 - round(8 * t / T); dy = 20 + round(.5 + .5 * np.sin(t * 1.5)); over(im, h, dx, dy, .55); lit = .55 + .25 * np.cos((X % TW_) / TW_ * 6.283); return rimlight(im, h, dx, dy, lit, (246, 190, 104))

# ---------------------------------------------------------------- seen from the bench: the road, the open door
BASE = 248
def road_front():   # far bank, wet road, kerb, pavement
    def f():
        L = Layer(); g = streaks(L.m.shape, 25, 6, 26); st = blobs(L.m.shape, 26, 26, 3); L.put(L.yy > 208 + 2 * np.sin(L.xx / 23), 'grass', np.clip(.42 + .08 * st + .04 * g, 0, 1)); tufts(L, -PAD, W + PAD, lambda x: 211 + 2 * np.sin(x / 23), 'grass', 27, 4, 14, .42, 2)
        k = L.yy >= 219; L.put(k, 'road', np.clip(.42 + .07 * g + .08 * st, 0, 1)); L.s[k & (L.yy < 221)] = .24; [L.put(L.poly([(x, 230), (x + 40, 230), (x + 37, 233), (x - 5, 233)]), 'white', np.clip(.5 + .1 * g, 0, 1)) for x in range(-20, 480, 92)]
        k = L.yy >= 251; L.put(k, 'road', np.clip(.62 + .06 * g + .05 * st - .004 * (L.yy - 251), 0, 1)); L.s[k & (L.yy < 252)] = .86; L.s[k & (L.yy == 256)] = .22
        for x in range(-PAD, W + PAD, 41): L.add(L.line([(x, 257), (240 + (x - 240) * 1.18, 296)], 1), -.3); L.add(L.rect(x + 9, 252, 1, 4), -.3)
        L.s[(L.yy == 264) & (g < .4)] = .3; return L
    return got('front', f)
def frame_():   # our own shelter round the picture: the eaves above, a post at the right
    def f():
        L = Layer(); plank(L, -PAD, -PAD, W + 2 * PAD, PAD + 9, 'wood', .30, 7); plank(L, -PAD, 9, W + 2 * PAD, 5, 'wood', .40, 8); plank(L, 452, 14, 15, H + PAD, 'wood', .34, 9, True); k = L.poly([(452, 48), (420, 14), (432, 14), (452, 34)]); L.put(k, 'wood', .32); L.rim(k, -1, 1, .15, -.15); return outline(L)
    return got('frame', f)
def foot_back(up_):   # the Passenger from behind, one foot (right) lifted by up_ px onto the step
    def f():
        a = tobias.standing('back', 'long')
        if not up_: return a
        o = a.copy(); r = (a.xx >= 241) & (a.yy > 214 - up_); z = (a.xx >= 241) & (a.yy > 214); low = sh(np.where(z, a.m, 0), 0, -up_); ls = sh(np.where(z, a.s, 0), 0, -up_); le = sh(np.where(z, a.e, 0), 0, -up_); o.m[z] = 0; q = low > 0; o.m[q] = low[q]; o.s[q] = ls[q]; o.e[q] = le[q]
        f_ = q & (np.abs(a.yy - (214 - up_)) < 2); o.s[f_] = np.clip(o.s[f_] + .1, 0, 1); return outline(o)
    return got(('foot', up_), f)
def yard(t, T, nx, door, him=(), gold=1., dawn=0., drift=0., red=0.):   # him: [(Layer, dx, dy)]; gold = strength of the light out of the door
    R = stop.HOUR['summer'][1].astype(np.float32); R = (R + (stop.HOUR['dawn'][1] - R) * dawn).astype(np.uint8) if dawn > 0 else stop.HOUR['summer'][1]; o = stop.once; dx = nx + 61; seen = nx < W and nx > -490; gold *= seen
    door_light = gold * np.clip(1 - np.hypot((XX - dx + (YY - 240) * .1) / (34 + np.clip(YY - 226, 0, 60) * 1.7), (YY - 246) / 44), 0, 1) ** .7 * (YY > 226); win = seen * np.clip(1 - np.abs(YY - 262) / 30, 0, 1) * (XX > nx + 80) * (XX < nx + 460) * .22
    amb = .52 + .26 * dawn; fl = 1 + .03 * np.sin(t * 9); lampo = .5 * lamp(300, 262, 260, fl, 1.4, .6) * (1 - .7 * dawn); li = amb + lampo + door_light * .7 + win; fr = road_front(); P = [(o(stop.sky, 'cloud'), drift * .2, -20, 1), (o(stop.woods, 0), drift * .4, -32, 1), (o(stop.woods, 1), drift * .6, -32, 1), (o(stop.woods, 2), drift * .8, -32, .96)]
    b = None
    if seen: b = bus.side('dead', nx, BASE, door, dip=int(np.sin(t * 13) > .86)); P.append((fr, drift, 0, li)); P.append((b, 0, 0, .66 + .12 * dawn))
    else: P.append((fr, drift, 0, li))
    img = comp(P, R); wet = got('wetroad', lambda: (streaks((H, W), 28, 8, 34, keep=.4) > -.2) & (YY > 220) & (YY < 251))
    if seen: ys = np.arange(BASE + 1, 262); src = BASE - 14 - (ys - BASE) * 3; m = b.m[PAD + src][:, PAD:PAD + W] > 0; z = m & got('wr', lambda: streaks((H, W), 29, 8, 34, keep=.4) > .1)[ys]; q = img[src]; img[ys] = np.where(z[..., None], np.maximum(img[ys], (q * .4).astype(np.uint8)), img[ys])
    img = tint(img, door_light, (96, 60, 14), 8, .3)
    if seen and gold > .1: img = tint(img, .5 * gold * np.clip(1 - np.hypot((XX - dx) / 74, (YY - 150) / 112), 0, 1), (84, 54, 14), 7)
    if red > 0: g = red * np.clip(1 - np.hypot((XX - nx - 468) / np.where(XX > nx + 468, 150, 60), (YY - 214) / 74), 0, 1) ** 1.2; g = np.where(b.m[PAD:PAD + H, PAD:PAD + W] > 0, 0, g) if b is not None else g; img = tint(img, g, (110, 14, 6), 8)
    for L, x, y in him:
        over(img, L, x, y, .62 + .2 * dawn + .5 * lampo, R)
        for s in (-1, 1): img = rimlight(img, L, x, y, .8 * gold * float(np.clip(1.15 - abs(x + 240 - dx) / 130, 0, 1)), (255, 206, 116), s, 1)
    img = stop.rain(img, t, False, .42 * (1 - dawn)); img = stop.fireflies(img, t) if dawn < .5 else img
    over(img, frame_(), drift * 1.4, 0, .55 + .5 * lamp(300, 0, 240, fl) + .2 * dawn, R)
    for i in range(14): x = 14 + i * 33 + (i * 17) % 13; q = (t * .9 + i * .618) % 1; [px(img, x, 15 + 250 * q * q + j, (190, 206, 204), .75) for j in range(1 + int(4 * q))] if x < 450 and dawn < .8 else None      # drips off our own roof
    return img
def walk_back(i): return got(('wb', i), lambda: _step(i))
def _step(i):   # from behind, walking away: 0 stands, 1 left boot lifted, 2 right boot lifted
    a = tobias.standing('back', 'long')
    if i == 0: return a
    o = a.copy(); z = (a.yy > 236) & ((a.xx < 240) if i == 1 else (a.xx >= 240))
    for n in 'mse': q = getattr(a, n); r = sh(np.where(z, q, 0), 0, -3); d = getattr(o, n); d[z] = 0; k = sh(z & (a.m > 0), 0, -3); d[k] = r[k]
    return outline(o)
def c8_bus(t, T, c):   # it stands there in the warm rain. The door folds open, all the way, and he takes four steps
    a, b = max(.6, c.word(56, 18) - .35), max(1.2, c.word(56, 21)); door = 0 if t < a else 1 if t < b else 2; gold = .28 + .30 * ease((t - a) / .35) + .42 * ease((t - b) / .45); s = np.clip((t - b - .5) / max(1., T - b - .7), 0, 1); st = s * 5; i = 0 if s in (0, 1) else 1 + int(st) % 2 if st % 1 < .7 else 0; u = (int(st) + ease((st % 1) / .7)) / 5
    nx = 118; x, y = round(262 + (182 - 262) * u), round(268 + (256 - 268) * u); img = yard(t, T, nx, door, [(walk_back(i), x - 240, y - 251 + (0 if s else round(.5 + .5 * np.sin(t * 1.5))) - (i > 0))], gold, 0, 4 * (t / T - .5))
    for j in range(3): p = t * (1.3 + .3 * j) + j * 2; img = stop.moth(img, t + j * 3.1, 182 + 26 * np.sin(p) + 6 * j, 128 + 22 * np.sin(p * 1.7 + j)) if gold > .5 else img
    e = np.clip((t - a) / 2.2, 0, 1); img = puffs(img, [(nx + 60 + 16 * np.sin(j * 2.1 + t * .6), 222 - 30 * ((t * .35 + j * .33) % 1), 15, .30 * e * np.sin(3.14 * ((t * .35 + j * .33) % 1))) for j in range(3)], (222, 176, 104))      # warm air out of the door
    k = np.floor(ease((t - .2) / max(.6, c.word(56, 12) - .2)) * 5 + BAYER * .95) / 5; return (img * (.13 + .87 * np.clip(k, 0, 1))[..., None]).astype(np.uint8)          # the lamp comes back, and there it is
def c8_off(t, T, c):   # the foot comes down, the doors shut, the bus goes, he stays; morning
    a = min(1.6, c.on(60) * .55); up_ = round(21 * (1 - ease((t - a * .55) / .55))); sh_ = a + .9; door = 2 if t < sh_ else 1 if t < sh_ + .28 else 0; go = max(sh_ + .9, c.on(60) + .5); q = max(0, t - go); nx = round(118 - 21 * q * q - 6 * q); tail = nx + 470
    gold = (1. if door == 2 else .5 if door == 1 else .26); back = ease((t - a - .3) / .6); x = 182 + round(26 * back); y = 256 + round(6 * back); turn = max(go + 5.6, c.word(60, 9) - .2); f = foot_back(up_) if t < a + .5 else walk_back(0) if t < turn else tobias.standing('down' if t < turn + 1.3 else 'stand', 'long')
    dawn = ease((t - turn + .4) / max(1.5, T - turn - .2)); img = yard(t, T, nx, door, [(f, x - 240, y - 251 + round(.5 + .5 * np.sin(t * 1.5)) * (up_ == 0))], gold, .85 * dawn, 4 * (t / T - .5), min(1, q * 1.2) * float(np.clip((tail + 130) / 200, 0, 1)))
    if 0 < q and tail > -60: img = puffs(img, [(tail + 8 + 24 * j + 5 * np.sin(t * 3 + j), 240 - 5 * j, 9 + 6 * j, .5 * min(1, q) * (1 - .18 * j)) for j in range(5)], (92, 88, 104))
    return img

# ---------------------------------------------------------------- night forty-one
def c11_bus(t, T, c):   # lights up the road, then rust red and cream, and the number. It stops for them
    import counter_w
    stop_t = c.word(86, 4); u = np.clip((t - .3) / (stop_t - .3), 0, 1); STAND = 386; p = .5 * (t / T - .5); g = stop.shift(p)      # nose just right of the newcomer: Wren, the Counter, her, the bus
    nx = STAND + 460 * (1 - u) ** 2.1; dip = round(1.6 * np.sin(np.clip((t - stop_t + .25) / .5, 0, 1) * np.pi)); a = min(1, t / 1.6); hx, hy = nx + 4 + g, 242 - 30; op = min(stop_t + .9, T - .9); warm = float(ease((t - op) / .5))
    d = np.maximum(hx - XX, 0)
    cone = np.clip(1 - np.abs(YY - hy + d * .12) / (22 + d * .5), 0, 1) ** .8 * np.clip(1 - d / 520, 0, 1) * (XX < hx + 2); ex = (.55 * a * cone + .42 * np.clip((XX - nx - g - 2) / 16, 0, 1)).astype(np.float32)      # and light on the bus itself, so that red and cream can be seen
    body = counter_w.seated(-round(5 * ease((t - .8) / 1.4) * (1 - ease((t - op - .3) / .9))) / 6, 2, 0, True); door = int(t >= op)      # it looks at the bus; the door gives a hand's breadth, and it looks away again
    b = [(bus.side('dead', nx, 286, door, dip=dip), 0, 0)] if nx < W + 20 else []
    img = stop.scene(t, parts=[(body[0], 8, 0), (body[1], 8, round(.5 + .5 * np.sin(t * 1.6))), (stop.tall_art('standing_wide', 'alone'), 7, 0, .86), (stop.once(stop.newcomer_stand), 72, 0, 1.4)], before=b, weather='snow', snow=True, push=p, cam=30, extra=ex)
    img = tint(img, .55 * a * cone, (58, 46, 24), 8)
    if warm: img = tint(img, warm * .6 * np.maximum(np.clip(1 - np.hypot((XX - nx - 61 - g) / 62, (YY - 238) / 16), 0, 1), .5 * np.clip(1 - np.hypot((XX - nx - 61 - g) / 44, (YY - 150) / 100), 0, 1)), (96, 60, 14), 7)
    if hx < W + 40: img = bloom(img, hx, hy, 40, (255, 228, 156), .75 * a, 6)
    q = np.clip((t - stop_t + .5) / 1.6, 0, 1); return puffs(img, [(nx + 70 - 26 * q - 14 * i, 250 - 8 * q * (1 + i % 3 * .5), 12 + 18 * q + 3 * i, .5 * np.sin(3.14 * q)) for i in range(4)], (120, 140, 152)) if q > 0 else img
