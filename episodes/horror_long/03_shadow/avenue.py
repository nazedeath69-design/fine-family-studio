# The main street of the town in depth: we stand in it. Every pixel looks out along a ray and meets a house front, the cobbles or the sky; lamps and lit windows light what they really reach.
# view(cam, ...) with cam = (x, height, z in metres, horizon row, focal length). python3 avenue.py out.png
from kit import *
from fronts import _fronts, HT
M_ = 44.; HALF = 4.3; LEN_ = P / M_                 # px of texture per metre, half the width of the street, metres of one round
WIN = []                                                      # (x0, y0, w, h) of every window in the texture
def people_in(k, w=36, h=58):   # who stands behind window k: a dark figure with one arm up at the light switch; -> mask
    im = Image.new('L', (w * 4, h * 4)); g = ImageDraw.Draw(im); q = 4; r = np.random.default_rng(k * 7 + 1); x = w / 2 + r.uniform(-4, 4); s = r.uniform(.86, 1.12); y = h - 25 * s - (7 if k % 5 == 3 else 0) * -1; sd = 1 if k % 2 else -1
    g.ellipse([(x - 6 * s) * q, (y - 15 * s) * q, (x + 6 * s) * q, y * q], fill=255); g.polygon([(a * q, b * q) for a, b in ((x - 12 * s, y + 6), (x - 5, y - 1), (x + 5, y - 1), (x + 12 * s, y + 6), (x + 14 * s, h), (x - 14 * s, h))], fill=255); g.line([(a * q, b * q) for a, b in ((x + sd * 10 * s, y + 7), (x + sd * 16, y + 1), (x + sd * 16, y - 13))], fill=255, width=round(4.4 * q))
    if k % 6 == 1: g.rectangle([(x - 9) * q, (y - 14 * s) * q, (x + 9) * q, (y - 11 * s) * q], fill=255); g.rectangle([(x - 6) * q, (y - 19 * s) * q, (x + 6) * q, (y - 12 * s) * q], fill=255)   # a postman's cap
    return np.asarray(im.resize((w, h), Image.BOX)) > 110
@lru_cache(1)
def tex():   # -> mip levels of (colour, window index, light through the window), roof line
    L, wins, roof = _fronts(); c = np.s_[PAD:PAD + HT, PAD:PAD + P]; m, s = L.m[c], L.s[c]; alb = V.to_lin(RAMP[m, np.clip((s * 1.45 * 8).astype(int), 0, 7)]); alb = .62 * alb + .38 * alb.mean(2, keepdims=True) * np.array((1.05, 1., .92)); sky = np.arange(HT)[:, None] < roof[None]; idx = np.full((HT, P), -1, np.int16); glow = np.zeros((HT, P, 3), np.float32); WIN[:] = wins
    for k, (x, y, w, h) in enumerate(wins):
        a = np.s_[y:y + h, x:x + w]; idx[a] = k; f = people_in(k, w, h); yy, xx = np.mgrid[0:h, 0:w]; q = np.clip(1.15 - np.hypot((xx - w / 2) / 26, (yy - 12) / 50), .25, 1); g = np.array((1., .66, .28)) * q[..., None] * 1.3; g[f] = (.020, .016, .026); bar = m[y:y + h, x:x + w] == MATS['wood2']; g[bar] = (.05, .03, .02); glow[a] = g
    lv = [(alb, idx, glow, sky)]
    for _ in range(4):
        a, i, g, k = lv[-1]; f = lambda q: (q[::2, ::2] + q[1::2, ::2] + q[::2, 1::2] + q[1::2, 1::2]) / 4; lv.append((f(a), i[::2, ::2], f(g), k[::2, ::2]))
    return lv
def stones(X, Z):   # cobbles in metres, rounded and uneven -> brightness, how they lean, damp
    v = Z / .21 + .10 * np.sin(X * 2.1) + .05 * np.sin(X * 5.3 + 1); row = np.floor(v); h1 = lambda a, b: np.modf(np.abs(np.sin(a * 12.9898 + b * 78.233) * 43758.5453))[0]; u = X / .27 + .5 * (row % 2) + .5 * h1(row, 3.); c = np.floor(u); f, g = u - c, v - row; h_ = h1(c, row); w = 1.0 + .16 * (h1(c, row + 9) - .5)
    e = (np.abs(2 * f - 1) / w) ** 3.2 + (np.abs(2 * g - 1) / w) ** 3.2; wet = np.clip((np.sin(X * 1.3 + 1) + np.sin(Z * .9 + X * .6) + np.sin(Z * .37) - .7) * 1.2, 0, 1); return np.where(e > .80, .16, (.84 + .5 * (h_ - .5)) * (1 - .30 * np.clip(e, 0, 1))), (f - .5) * 1.5, (g - .5) * 1.5, wet
def ray(cam):
    cx, ch, cz, hor, F = cam; dx = (XX - 240) / F; dy = -(YY - hor) / F; with_ = np.errstate(divide='ignore', invalid='ignore')
    with with_: tw = np.where(np.abs(dx) > 1e-4, (np.sign(dx) * HALF - cx) / dx, 1e6); tg = np.where(dy < -1e-4, -ch / dy, 1e6)
    g = tg < tw; t = np.where(g, tg, tw); return dx, dy, t, g, cx + dx * t, ch + dy * t, cz + t
def night(YY_, hor): q = np.clip((YY_ - hor + 170) / 170, 0, 1)[..., None]; return V.to_lin(np.array((9, 17, 36), np.uint8)) * (1 - q) + V.to_lin(np.array((40, 66, 92), np.uint8)) * q
def view(cam, t=0., lamps=(), wins=None, shade=None, li=1., amb=.20, fog=42., stars=True):
    """lamps = [(x, height, z, strength)] metres; wins = {side: {window number + round * 1000: 0..1}} lit windows (side -1 left, 1 right); shade(X, Z) -> 0..1 darkness on the road from lamp 0 (somebody's shadow)"""
    lv = tex(); dx, dy, T, g, X, Y, Z = ray(cam); side = np.where(dx < 0, -1, 1); u = np.where(side < 0, Z, Z + 17.3) * M_; r = (HT - 6 - Y * M_); wall = ~g & (r < HT); d = np.clip(T, .1, 400)
    lod = np.clip(np.floor(np.log2(np.maximum(d * M_ / cam[4] * 1.0, 1))), 0, 4).astype(int); col = np.zeros((H, W, 3), np.float32); em = np.zeros((H, W, 3), np.float32); sky = ~g & (r < 0)
    for q in range(5):
        k = wall & (lod == q) & (r >= 0)
        if not k.any(): continue
        a, i, gl, s_ = lv[q]; y = np.clip(r[k] / 2 ** q, 0, a.shape[0] - 1).astype(int); x = (np.floor(u[k] / 2 ** q).astype(int)) % a.shape[1]; col[k] = a[y, x]; s2 = s_[y, x]; sk = sky[k]; sk[s2] = True; sky[k] = sk
        if wins:
            idx = i[y, x]; rd = np.floor(u[k] / P).astype(int); sd = side[k]; on = np.zeros(len(idx), np.float32)
            for s3, w_ in wins.items():
                for n, v in w_.items():
                    if v > 0: on[(idx == n % 1000) & (rd == n // 1000) & (sd == s3)] = v
            em[k] = gl[y, x] * on[:, None]; col[k] *= (1 - on)[:, None]
    b, ex, ez, wet = stones(X, Z); far = np.clip(d / 22, 0, 1); b = b * (1 - far) + .74 * far; col[g] = (V.to_lin(np.array((126, 118, 112), np.uint8))[None] * (b * (1 - .35 * wet))[..., None])[g]
    LT = np.zeros((H, W, 3), np.float32); sp = np.zeros((H, W), np.float32); warm = np.array((1., .70, .36)); L_ = [(x, y, z, a, warm, 0) for x, y, z, a in lamps]
    for s3, w_ in (wins or {}).items():
        for n, v in w_.items():
            z = n // 1000 * LEN_ + (WIN[n % 1000][0] + 18) / M_ - (17.3 if s3 > 0 else 0)
            if v > 0 and -3 < z - cam[2] < 60: L_.append((s3 * (HALF - 1.1), max(1., (HT - 6 - WIN[n % 1000][1] - 40) / M_), z, .42 * v, np.array((1., .74, .42)), s3))
    for j, (x, y, z, a, c, own) in enumerate(L_):
        ax, ay, az = x - X, y - Y, z - Z; q = ax * ax + ay * ay + az * az + .5; n = np.where(g, ay + 1.1 * (ex * ax + ez * az) * (1 - far), -side * ax + .8) / np.sqrt(q); k = a * np.clip(n, .0, 2) * 7. / q if own or shade is None or j else a * np.clip(np.where(g, .16 + n, n), 0, 2) * 5.5 / q ** .62   # the lamp that throws the shadow reaches far
        if own: k = np.where(g, k, np.where(side == own, 0, k))   # a window lights the road and the houses opposite, not its own wall
        if j == 0 and shade is not None: k = k * (1 - np.where(g, shade(X, Z), 0))
        LT += k[..., None] * c
        if j < 14: h_ = np.exp(-((X - x * cam[1] / (cam[1] + y) - cam[0] * y / (cam[1] + y)) / .30) ** 2) * np.exp(-np.maximum(Z - cam[2] - (z - cam[2]) * cam[1] / (cam[1] + y), -9) ** 2 / 14) * g; sp += a * h_ * (.12 + .7 * wet) * (.5 + b) * (1 - (shade(X, Z) if j == 0 and shade is not None else 0))   # the lamp in the wet stones
    ao = np.where(g, 1 - .55 * np.exp(-np.maximum(HALF - np.abs(X), 0) / .35), 1 - .4 * np.exp(-np.maximum(Y, 0) / .4)); x = col * (LT * li + amb * np.array((.50, .78, 1.25))) * ao[..., None] + em * li + np.minimum(sp, 1.4)[..., None] * warm * .30 * li
    f = (1 - np.exp(-np.maximum(d - 4, 0) / fog))[..., None]; x = x * (1 - f) + f * V.to_lin(np.array((26, 44, 66), np.uint8)) * (.8 + .5 * LT.mean(2, keepdims=True)); n_ = night(YY, cam[3])
    if stars: q = np.random.default_rng(4); sx, sy = q.integers(0, W, 90), q.integers(0, 150, 90); n_ = n_.copy(); n_[sy, sx] = .10 + .12 * (np.sin(t * 2 + sx) > 0)[:, None]
    x[sky] = n_[sky]; lum = np.maximum(x.max(2), 1e-5); s = np.sqrt(lum); n = 15; st = np.floor(s * n + BAYER * .9 + .05) / n; return V.to_srgb(x * (st * st / lum)[..., None])   # dithered steps like everywhere else
def proj(cam, X, Y, Z): z = max(.05, Z - cam[2]); return 240 + (X - cam[0]) / z * cam[4], cam[3] - (Y - cam[1]) / z * cam[4], cam[4] / z   # metres -> screen x, y, px per metre
def bulb(img, cam, X, Y, Z, a, t=0., r=5, cone=0.):   # the lamp itself where it is in the picture
    if Z - cam[2] < .3 or a < .02: return img
    x, y, k = proj(cam, X, Y, Z); r = max(1, round(k * .10)); return V.lamp(img, int(x), int(y), 60, a, r, t, cone=cone, h=2 * r) if -60 < x < W + 60 and -60 < y < H else img
def flat(sprite, x, z, ln, wd, spread=0., lean=0.):   # somebody's shadow lying on the road, away from the lamp: feet at (x, z) metres, ln metres long, wd = metres of the sprite's own height in width; spread = wider with distance, lean = sideways per metre -> shade(X, Z)
    m, a, b = sprite; h, w = m.shape; sf = V.soft
    def f(X, Z):
        v = (Z - z) / ln; q = np.round(h - 1 - v * h).astype(int); u = (X - x - lean * (Z - z)) / (1 + spread * np.maximum(Z - z, 0)) / wd * h; c = np.round(u - a).astype(int); k = (v >= 0) & (q >= 0) & (q < h) & (c >= 0) & (c < w); o = np.zeros(X.shape, np.float32); o[k] = m[q[k], c[k]]; return o * .92
    return f
if __name__ == '__main__':
    import time; f = flat(front(0, 168, 40, z=3.), 0, 3.4, 26., 3.4, .055); T_ = time.time(); V.begin(); C = (.0, 2.1, 0., 92, 300.); a = V.grade(view(C, 0., [(0., 1.3, 1.6, 1.8)], shade=f)); print(round(time.time() - T_, 2)); T_ = time.time()
    V.begin(); on = {-1: {k: 1. for k in range(0, 30)}, 1: {k + 1000 * j: 1. for k in range(0, 30) for j in (0, 1)}}; b = V.grade(view((0., 1.7, 0., 150, 260.), 0., [], on)); print(round(time.time() - T_, 2), len(WIN)); Image.fromarray(up(np.vstack([a, b]), 2)).save(sys.argv[1])
