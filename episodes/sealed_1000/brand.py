# The look that is ours: "broken, and mended with gold". 1 gold seams: the last blow of a film cracks the picture itself, gold runs in and closes it. ONCE per film (director, 28 Dec: too many); every other great blow gets another picture, see hit(). 2 a matte block print: light in flat steps, indigo blacks, paper whites, no gloss (director, 28 Dec). 3 names on seal paper with the red stamp of the seven branches. Curled clouds are in battle_fx.puffs.
import numpy as np, skia, anime as AN
from anime import C4, v2, A
from battle_fx import sm, plus, out3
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
    S = AN.surface(); c = S.getCanvas(); im = skia.Image.fromarray(np.dstack([o, np.full(o.shape[:2], 255, np.uint8)]), colorType=skia.kRGBA_8888_ColorType); c.drawImage(im, 0, 0); j = np.random.default_rng(seed); n = 6; an = [360 * (i + j.uniform(-.32, .32)) / n for i in range(n)]; P0 = v2(x, y); R = (0, 70, 190, 360, 620, 1000, 2300); ray = []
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

# ---- a different picture for every great blow, laid over the finished print
LONG = dict(focus=.42, press=.42, ink=.55, cubes=.95, echo=.34, cut=.60, crack=.85)
def hit(o, kind, age, x, y, k=1., seed=1):   # age in seconds since the blow; x, y in full HD pixels
    if not 0 <= age < LONG[kind]: return o
    return seam(o, age, x, y, 1, k, seed) if kind == 'crack' else globals()['h_' + kind](o, age / LONG[kind], x, y, k, np.random.default_rng(seed * 7 + 1))
def _over(o, draw):
    S = AN.surface(); c = S.getCanvas(); c.drawImage(_im(o), 0, 0); draw(c, AN.Pen(c, -1, 1.)); return np.asarray(S.toarray())[..., 2::-1].copy()
def _im(o): return skia.Image.fromarray(np.dstack([o, np.full(o.shape[:2], 255, np.uint8)]), colorType=skia.kRGBA_8888_ColorType)
def _wedge(p, x, y, a, r0, r1, w, col, al=1.): d = A(a); n = v2(-d[1], d[0]) * w; m = v2(x, y); p.fill(p.path([m + d * r0, m + d * r1 + n, m + d * r1 - n], 0), col, al)
def h_focus(o, u, x, y, k, j):   # manga focus lines: ink from every edge points at the one thing that matters
    j = np.random.default_rng(int(u * 5)); out = 560 + 900 * sm((u - .45) / .55)
    return _over(o, lambda c, p: [_wedge(p, x, y, a + j.uniform(-2, 2), out * j.uniform(.95, 1.7), 2400, j.uniform(16, 62), INK if i % 5 else (232, 176, 70)) for i, a in enumerate(np.arange(0, 360, 5.5))])
def h_press(o, u, x, y, k, j):   # the air itself is pushed away: a ring that bends the picture, nothing is drawn on it
    from scipy.ndimage import map_coordinates as M
    H, W = o.shape[:2]; X, Y = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); dx, dy = X - x, Y - y; d = np.hypot(dx, dy) + 1; R = 120 + 1150 * out3(u); w = 70 + 90 * u; z = (d - R) / w; g = np.exp(-z * z); s = -78 * k * (1 - u) ** 1.2 * g * z / d; q = np.stack([M(o[..., i], (Y + dy * s, X + dx * s), order=1, mode='nearest', prefilter=False) for i in range(3)], -1).astype(np.float32)
    e = (np.abs(z - .5) < .10 * (1 - u))[..., None]; return np.clip(np.where(e, q * .35 + np.array((250, 240, 216)) * .65, q), 0, 255).astype(np.uint8)
def h_ink(o, u, x, y, k, j):   # a loaded brush thrown at the picture: drops fly up and away, never over the people below, then it dries up
    def draw(c, p):
        g = out3(u * 1.7); dry = 1 - sm((u - .45) / .55); up = A(90)[1] < 0
        for i in range(15):
            a, l, w = (1 if up else -1) * (2 + i * 176 / 14 + j.uniform(-7, 7)), j.uniform(.35, 1.2), j.uniform(4, 17) * dry * k; d = A(a); m = v2(x, y); r0, r1 = 170 + 150 * g, 170 + (190 + 330 * l) * g; n = v2(-d[1], d[0]); col = INK if i % 6 else RED
            w > .6 and p.fill(p.path([m + d * r0, m + d * (r0 + .30 * (r1 - r0)) + n * w * 1.5, m + d * r1 + n * w * .35, m + d * (r1 + 10), m + d * r1 - n * w * .35, m + d * (r0 + .30 * (r1 - r0)) - n * w], 1), col)
            for b in range(2): t = m + d * (r1 + 40 + 90 * b + 120 * g * j.uniform()) + n * j.uniform(-26, 26); e = max(.1, w * .55 / (1 + b)); p.fill(p.path([t + A(f) * e for f in range(0, 360, 60)], 1), col)
    return _over(o, draw)
def h_cubes(o, u, x, y, k, j):   # the ground comes up as blocks, some of them past the lens
    def draw(c, p):
        for i in range(13):
            s, a, z, sp = j.uniform(16, 40), (j.uniform(-172, -118) if i % 2 else j.uniform(-62, -8)), j.uniform(.3, 1.) ** 2 * 3.4, j.uniform(-1, 1); t = u * LONG['cubes']; f = 1 + z * out3(u); m = v2(x, y) + A(-a) * (1, 1) * 0 + v2(np.cos(np.radians(a)), np.sin(np.radians(a))) * (260 + 900 * j.uniform()) * out3(u * 1.1) * (.5 + .45 * f) + (0, 1500 * t * t * .75); r = s * f * min(1, u * 9); w = 60 * sp + 260 * sp * t
            P = [m + A(w + 60 * h) * r for h in range(6)]; T_, L_, D_ = ((236, 196, 160), (166, 112, 108), (92, 56, 78)); cols = sorted(((P[h][1] + P[h + 1][1] + P[(h + 2) % 6][1], h) for h in (0, 2, 4))); p.fill(p.path([m + (P[h] - m) * 1.06 for h in range(6)], 0), INK); [p.fill(p.path([m, P[h], P[h + 1], P[(h + 2) % 6]], 0), q) for (_, h), q in zip(cols, (T_, L_, D_))]
    return _over(o, draw)
def h_echo(o, u, x, y, k, j):   # the picture jumps at us and leaves two ghosts of itself behind
    def draw(c, p):
        for z, al in ((1 + .20 * k * out3(u), .42), (1 + .10 * k * out3(u), .55)): c.save(); c.translate(x, y); c.scale(z, z); c.translate(-x, -y); c.drawImage(_im(o), 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=float(al * (1 - u)))); c.restore()
    return _over(o, draw)
def h_cut(o, u, x, y, k, j, ang=-24.):   # the blade goes through the picture: two halves slide along the cut and come home
    d = A(-ang) if A(90)[1] < 0 else A(ang); n = v2(-d[1], d[0]); m = v2(x, y); g = 46 * k * sm(u / .12) * (1 - sm((u - .35) / .45)); far = 2600
    def draw(c, p):
        im = _im(o); c.drawImage(im, 0, 0)
        for s in (-1, 1): c.save(); e = n * s * g * .32; c.translate(*map(float, d * s * g + e)); c.clipPath(p.path([m - d * far, m + d * far, m + d * far + n * s * far, m - d * far + n * s * far], 0), True); c.drawImage(im, 0, 0); c.restore()
        w = 15 * (1 - sm(u / .8)); w > .3 and [p.fill(p.path([m - d * far * .8, m + n * w * f, m + d * far * .8, m - n * w * f], 0), q) for f, q in ((1.7, (120, 190, 255)), (.8, (255, 255, 246)))]
    return _over(o, draw)
