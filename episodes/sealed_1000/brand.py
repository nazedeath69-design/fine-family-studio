# The look that is ours: "broken, and mended with gold". 1 gold seams: a great blow cracks the picture itself, gold runs into the cracks and closes them. 2 a matte block print: light in flat steps, indigo blacks, paper whites, no gloss (director, 28 Dec). 3 names on seal paper with the red stamp of the seven branches. Curled clouds are in battle_fx.puffs.
import numpy as np, skia, anime as AN
from anime import C4, v2, A
from battle_fx import sm, plus
W_, H_ = 1920, 1080; INK = (16, 8, 26); PAPER = (244, 232, 206); RED = (196, 34, 40)
def _maps():   # paper: fine tooth and a few long fibres, nothing that shines or waves
    from scipy.ndimage import gaussian_filter as g; r = np.random.default_rng(4); n = r.normal(0, 1, (H_, W_)); p = .5 * g(n, (.7, 3)) * 2.4 + .6 * g(n[::-1], .8) * 2.6
    return (np.clip(1 + .022 * p, .93, 1.05) * 256).astype(np.int32)
_M = []; STEP = 21.
def _flat():   # light in flat steps, like colours printed from cut blocks: a glow becomes rings, a sky becomes bands. Blacks go indigo, whites go paper
    l = np.arange(256.); k = l / STEP; f = k % 1; e = np.clip((f - .42) / .16, 0, 1); q = (np.floor(k) + e * e * (3 - 2 * e)) * STEP; q = 14 + q * (236 - 14) / 252; t = l / 255; lo = np.clip(1 - t / .40, 0, 1); hi = np.clip((t - .62) / .38, 0, 1)
    return ((q - l)[:, None] + lo[:, None] * (3, -4, 16) + hi[:, None] * (9, 1, -20)).astype(np.int32)
TONE = _flat()
def print_(o):   # the finished picture as our print: matte, flat, on paper
    _M or _M.append(_maps()); i = o.astype(np.int32); l = (i[..., 0] * 77 + i[..., 1] * 150 + i[..., 2] * 29) >> 8; return np.clip(((i + TONE[l]) * _M[0][..., None]) >> 8, 0, 255).astype(np.uint8)
def mark(p, x, y, r, col):   # the seven branches: one stem, three pairs, the crown of the stem is the seventh
    p.stroke([(x, y + r), (x, y - r)], r * .17, col, 1, 0)
    for i in range(3):
        for s in (-1, 1): Y = y + r * (.62 - .44 * i); p.stroke([(x, Y + r * .16), (x + s * r * .40, Y + r * .02), (x + s * r * .60, Y - r * .44)], r * .15, col)
    p.dot(x, y - r * 1.02, r * .15, col)
def stamp(c, x, y, r, q, a=1.):   # pressed on: big, then there
    if q <= 0: return
    k = 1 + 1.6 * max(0, 1 - q / .09) ** 2; c.save(); c.translate(x, y); c.rotate(7); c.scale(k, k); c.saveLayerAlpha(None, int(255 * a * min(1, q / .05))); p = AN.Pen(c, -1, 1.); j = np.random.default_rng(3); E_ = [(-1, -1), (0, -1.03), (1, -.98), (1.02, 0), (.98, 1), (0, 1.02), (-1, .98), (-1.03, 0)]; p.fill(p.path([(u * r * 1.32, v * r * 1.32) for u, v in E_], 0), RED); p.stroke([(u * r * 1.16, v * r * 1.16) for u, v in E_] + [(-r * 1.16, -r * 1.16)], r * .06, PAPER, 1, 0); mark(p, 0, r * .05, r * .82, PAPER); [p.dot(u * r * 1.3, v * r * 1.3, 1 + 2.4 * z * z, PAPER, .8) for u, v, z in j.uniform(-1, 1, (26, 3))]; c.restore(); c.restore()
def strip(p, w, e, a, col=RED):   # a torn paper seal, w half its length, e 0..1 = how far it has unrolled
    j = np.random.default_rng(4); n = 26; x0 = -w - 70; x1 = x0 + (2 * w + 290) * max(.05, e); X = np.linspace(x0, x1, n); T_ = [(x, -112 + 5 * z) for x, z in zip(X, j.normal(0, 1, n))]; B = [(x, 96 + 5 * z) for x, z in zip(X[::-1], j.normal(0, 1, n))]; R_ = [(x1 + 16 * (-1) ** i + 8, -112 + 208 * i / 9) for i in range(1, 9)]; L_ = [(x0 - 16 * (-1) ** i - 8, 96 - 208 * i / 9) for i in range(1, 9)]; q = p.path(T_ + R_ + B + L_, 0); s = p.path([(x + 10, y + 14) for x, y in T_ + R_ + B + L_], 0); p.fill(s, INK, .5 * a); p.fill(q, (150, 120, 96), a); c = p.c; c.save(); c.clipPath(q, True); p.fill(AN.moved(q, -3, -4), PAPER, a); [p.stroke([(x, y), (x + l, y + 3 * z)], 1.4, (196, 170, 130), .5 * a, 0) for x, y, l, z in zip(j.uniform(x0, x1, 60), j.uniform(-110, 96, 60), j.uniform(10, 60, 60), j.normal(0, 1, 60))]
    for y, t in ((-92, 6), (-80, 2.4), (76, 6), (64, 2.4)): p.stroke([(x0 + 14, y), (x1 - 14, y)], t, col, a, 0)
    c.restore()
def seam(o, age, x, y, gold=1., k=1., seed=1):   # age in seconds since the blow; x, y = where, in full HD pixels
    L = .85
    if not 0 <= age < L: return o
    S = AN.surface(); c = S.getCanvas(); im = skia.Image.fromarray(np.dstack([o, np.full(o.shape[:2], 255, np.uint8)]), colorType=skia.kRGBA_8888_ColorType); c.drawImage(im, 0, 0); j = np.random.default_rng(seed); n = 9; an = [360 * (i + j.uniform(-.32, .32)) / n for i in range(n)]; P0 = v2(x, y); R = (0, 70, 190, 360, 620, 1000, 2300); ray = []
    for a in an: q = [P0]; [q.append(P0 + A(a + j.uniform(-7, 7) * (1 if i < 6 else .3)) * r) for i, r in enumerate(R) if i]; ray.append(q)
    open_ = k * (sm(age / .045) * (1 - sm((age - .16) / .5))); heal = 1 - sm((age - .30) / .5); p = AN.Pen(c, -1, 1.)
    for i in range(n):   # every shard slips a little, each its own way
        q, z = ray[i], ray[(i + 1) % n]; d = A(an[i] + 20) * (9 + 11 * j.uniform()) * open_; c.save(); c.clipPath(p.path(q + z[:0:-1], 0), True); c.drawColor(C4(INK)); c.translate(float(d[0]), float(d[1])); c.rotate(float(j.uniform(-.5, .5) * open_), float(x), float(y)); c.drawImage(im, 0, 0); c.restore()
    lines = [(q, 1.) for q in ray]
    for i in range(n): m = 2 + int(j.integers(0, 3)); q, z = ray[i], ray[(i + 1) % n]; b = (q[m] + z[m + (i % 2)]) / 2 + j.normal(0, 26, 2); lines.append(([q[m], b, z[m + (i % 2)]], .55))
    run = sm((age - .05) / .22) * 1500   # the gold runs outwards from the wound
    for q, w in lines:
        path = p.path(q, 0, False); wd = (13 * w * k) * (heal if gold else 1 - sm((age - .5) / .35)) + .01; st = lambda col, f, al=1., bl=0, md=skia.BlendMode.kSrcOver: c.drawPath(path, skia.Paint(AntiAlias=True, Color=C4(col, al), Style=skia.Paint.kStroke_Style, StrokeWidth=wd * f, StrokeJoin=skia.Paint.kMiter_Join, BlendMode=md, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, bl) if bl else None)); st(INK, 1.35)
        if gold: c.save(); c.clipPath(p.path([P0 + A(a) * run for a in range(0, 360, 15)], 1), True); st((255, 170, 50), 2.2, .55, 9, skia.BlendMode.kPlus); st((170, 96, 20), 1.1); st((240, 176, 60), .78); st((255, 238, 160), .34); c.restore()
    return np.asarray(S.toarray())[..., 2::-1].copy()
