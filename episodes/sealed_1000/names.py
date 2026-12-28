# The name of an attack, made of the attack itself: brush letters that come in one by one, stand in the picture BEHIND the fighters, throw their light on everything and burn away. No strip, no box.
#   art(kind, q, l) -> skia image (what the letters look like q seconds after the call); NOW[0] = that image: put(c) lays it behind the people; light(o, kind, q, l) = its light on the finished picture; front(o, ...) = laid on top, for a face that fills the frame
import os, numpy as np, skia, cv2
from functools import lru_cache
D = os.path.dirname(os.path.abspath(__file__)); NOW = [None]
FACE = lru_cache(None)(lambda: skia.Typeface.MakeFromFile(f'{D}/fonts/ProtestRevolution-Regular.ttf'))
# where each name stands: rows and where each row's middle is (full HD), size, angle; front = before the people, low on the ground, when the sky is full
PLACE = {'SUNFALL!': dict(cx=900, cy=330, size=430), 'EMBER ROSE!': dict(cy=860, size=265, ang=-4., front=1), 'STILLWIND': dict(rows=['STILL', 'WIND'], at=[(-640, 10), (590, -90)], cy=350, size=270), 'FIRST STAR': dict(rows=['FIRST', 'STAR'], at=[(-605, -70), (640, 70)], cy=560, size=285, ang=0.)}
LOW = dict(cy=840, size=330, ang=-4., front=1)
# colours from the heart outwards: core, body, edge, deep; and how it comes in
LOOK = dict(sun=((255, 253, 226), (255, 208, 74), (246, 118, 26), (120, 22, 26)), ember=((255, 240, 190), (255, 142, 52), (226, 34, 60), (84, 8, 46)), wind=((250, 255, 240), (170, 240, 160), (34, 158, 112), (6, 54, 52)), star=((255, 255, 255), (168, 214, 255), (58, 104, 240), (16, 20, 92)))
KIND = {'SUNFALL!': 'sun', 'EMBER ROSE!': 'ember', 'STILLWIND': 'wind', 'FIRST STAR': 'star'}
@lru_cache(8)
def field(h, w, a, b, seed): n = np.random.default_rng(seed).random((h // b + 2, w // a + 2)).astype(np.float32); n = cv2.resize(n, (w, h), interpolation=cv2.INTER_CUBIC); return (n - n.min()) / (n.max() - n.min())
def flow(h, w, a, b, seed, dx, dy): return np.roll(field(h, w, a, b, seed), (int(dy) % h, int(dx) % w), (0, 1))
def letters(rows, q, kind, W, H, cx, cy, size, ang, at=None, gap=.86):   # -> how much of each pixel is letter (0..1), and when the last one lands
    S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0); n = 0; total = sum(len(r.replace(' ', '')) for r in rows); j = np.random.default_rng(5); step = min(.045, .32 / total)
    c.translate(cx, cy); c.rotate(ang); g = 1 + .05 * q; c.scale(g, g); c.skew(-.10, 0)
    for k, r in enumerate(rows):
        f = skia.Font(FACE(), size); w = [f.measureText(x) * .97 if x != ' ' else size * .26 for x in r]; ox, oy = at[k] if at else (0, (k - (len(rows) - 1) / 2) * size * gap); X = ox - sum(w) / 2; y = oy + size * .34
        for i, (x, d) in enumerate(zip(r, w)):
            if x != ' ':
                z = q - n * step; n += 1; big = 1.16 if i == 0 else 1.10 if i == len(r) - 1 else 1. - .05 * (i % 2); rot, dy = j.uniform(-5, 5), j.uniform(-.05, .05) * size
                if z > 0:
                    e = max(0, 1 - z / .085) ** 2; ov = .16 * np.exp(-max(0, z - .085) * 16) * np.sin(max(0, z - .085) * 46); off = dict(sun=(120 * e, -900 * e), ember=(0, 420 * e), wind=(-1300 * e, 60 * e), star=(0, 0))[kind]; sc = big * (1 + ov + (3.2 if kind == 'star' else .7) * e)
                    c.save(); c.translate(X + d / 2 + off[0], y + dy + off[1] - size * .34); c.rotate(rot + (24 if i % 2 else -24) * e); c.scale(sc, sc); b = skia.TextBlob.MakeFromString(x, f); A = min(1, z / .03)
                    for st in (1, 0): c.drawTextBlob(b, -d / 2, size * .34, skia.Paint(AntiAlias=True, Alphaf=A, Color=skia.Color4f(1, 1, 1, A), Style=skia.Paint.kStroke_Style if st else skia.Paint.kFill_Style, StrokeWidth=size * .026, StrokeJoin=skia.Paint.kRound_Join))
                    c.restore()
            X += d
    return np.asarray(S.toarray())[..., 3].astype(np.float32) / 255, n * step + .085
def art(s, q, l, W=1920, H=1080, rows=None, cx=960, cy=330, size=430, ang=-7., at=None, front=0):
    kind = KIND[s]; core, body, edge, deep = (np.array(x, np.float32) for x in LOOK[kind]); m, end = letters(rows or [s.rstrip('!')], q, kind, W, H, cx, cy, size, ang, at); blur = lambda a, r: cv2.GaussianBlur(a, (0, 0), r); T = q * 24 // 1 / 24
    h2, w2 = H // 2, W // 2; small = cv2.resize(m, (w2, h2), interpolation=cv2.INTER_AREA); Y, X = np.mgrid[0:h2, 0:w2].astype(np.float32); hot = np.zeros_like(small)   # hot: what leaves the letters: fire up, wind sideways, starlight straight out
    if kind in ('sun', 'ember'):
        for i in range(1, 29): u = i / 28; wob = (flow(h2, w2, 34, 46, 1, 0, -560 * T) - .5) * 64 * u; hot = np.maximum(hot, cv2.remap(small, X + wob, Y + (66 if kind == 'sun' else 96) * u * (.35 + 1.3 * flow(h2, w2, 26, 900, 2, 40 * T, 0)), cv2.INTER_LINEAR) * (1 - .85 * u))
        hot = np.clip(hot * (.62 + .75 * flow(h2, w2, 20, 34, 3, 0, -700 * T)), 0, 1)
    elif kind == 'wind':
        for i in range(1, 15): u = i / 14; hot = np.maximum(hot, cv2.remap(small, X + 190 * u * (.2 + 1.2 * flow(h2, w2, 900, 9, 4, 0, 0)), Y + 7 * np.sin(X / 60 + T * 9) * u, cv2.INTER_LINEAR) * (1 - .9 * u))
        hot *= .35 + .8 * flow(h2, w2, 420, 7, 5, 900 * T, 0)
    else:
        r = blur(small, 9); hot = np.clip(r * 1.25, 0, 1) * .75
        for a, L in ((0, 95), (90, 95)): v = np.zeros((2 * L + 1,) * 2, np.float32); v[L, :] if a else None; t = np.exp(-np.abs(np.arange(-L, L + 1)) / 26.).astype(np.float32); v[L, :] = t if a == 0 else 0; v = v if a == 0 else np.zeros_like(v); a and v.__setitem__((slice(None), L), t); pts = (small > .5) & (flow(h2, w2, 26, 26, 6, 0, 0) > .80) & (flow(h2, w2, 9, 9, 8, 0, 0) > .62); hot = np.maximum(hot, np.clip(cv2.filter2D(pts.astype(np.float32), -1, v) * .20, 0, 1))
    hot = cv2.resize(hot, (W, H), interpolation=cv2.INTER_LINEAR); fat = lambda r: cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1,) * 2)); st = lambda a, x, w=.03: np.clip((a - x) / w + .5, 0, 1)
    out, al = np.zeros((H, W, 3), np.float32), np.zeros((H, W), np.float32)
    def lay(col, a): nonlocal out, al; a = a[..., None]; out = out * (1 - a) + col * a; al = al * (1 - a[..., 0]) + a[..., 0]
    lay(deep * .55, .62 * np.clip(blur(fat(16), 16), 0, 1)); lay(deep, st(hot, .16)); lay(edge, st(hot, .34)); lay(body, st(hot, .56)); lay(deep * .45, fat(11)); lay(edge, fat(4))   # three flat steps, like everything we print
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]; mm = m > .5; ys = np.where(mm.any(1))[0]; a, b = (ys[0], ys[-1]) if len(ys) else (0, H); g = np.clip((yy * H - a) / max(1, b - a), 0, 1); dry = field(H, W, 300, 5, 9); grain = st(dry, .80, .05)
    heart = np.where((g + .35 * (field(H, W, 60, 40, 7) - .5) < (.46 if kind != 'ember' else .34))[..., None], core, body); lay(heart * (1 - .0) , m); lay(edge, m * grain * .85); inner = np.clip(m - np.roll(m, (-7, -5), (0, 1)), 0, 1); lay(edge, inner * .9)
    if q < end + .06: lay(np.full(3, 255, np.float32), m * np.clip(1 - (q - end + .10) / .14, 0, 1) * .9)   # white hot when it lands
    x = np.clip((q - (l - .30)) / .30, 0, 1)
    if x > 0:   # it is eaten away from one side by its own fire, never faded
        n = .55 * flow(H, W, 40, 34, 11, 0, 0) + .45 * (np.linspace(0, 1, W, dtype=np.float32)[None] if kind != 'sun' else 1 - g); k = x * 1.25 - .1; keep = st(n, k, .02); rim = np.clip(keep - st(n, k + .07, .02), 0, 1) * (al > .5); lay(core, rim); out *= keep[..., None]; al *= keep
    j = np.random.default_rng(3); S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0)   # what flies off it
    for i in range(46):
        t0 = j.uniform(0, l * .8); t = q - t0; X0, Y0 = cx + j.uniform(-.5, .5) * size * 3.4 * min(1, W / 1700), cy + j.uniform(-.35, .4) * size; vx, vy, r = j.uniform(-90, 90), j.uniform(-420, -140), j.uniform(3, 11); L = .55
        if 0 < t < L:
            f = t / L; col = (core, body, edge)[i % 3] / 255
            if kind == 'wind': vx, vy = j.uniform(500, 1100), j.uniform(-60, 60)
            if kind == 'star': vx, vy = vx * 3, vy * .4 + 60
            P = skia.Paint(AntiAlias=True, Color=skia.Color4f(*map(float, col), 1)); c.save(); c.translate(X0 + vx * t, Y0 + vy * t); c.rotate(i * 40 + 300 * t * (1 if i % 2 else -1) if kind != 'wind' else 0); e = r * (1 - f)
            p = skia.Path(); [(p.moveTo if h == 0 else p.lineTo)(*v) for h, v in enumerate({'sun': [(0, -2 * e), (e, 0), (0, 2 * e), (-e, 0)], 'ember': [(0, -1.9 * e), (1.5 * e, -.5 * e), (.9 * e, 1.5 * e), (-.9 * e, 1.5 * e), (-1.5 * e, -.5 * e)], 'wind': [(-9 * e, 0), (0, -.55 * e), (5 * e, 0), (0, .55 * e)], 'star': [(0, -3 * e), (.5 * e, -.5 * e), (3 * e, 0), (.5 * e, .5 * e), (0, 3 * e), (-.5 * e, .5 * e), (-3 * e, 0), (-.5 * e, -.5 * e)]}[kind])]; p.close(); c.drawPath(p, P); c.restore()
    z = np.asarray(S.toarray(colorType=skia.kRGBA_8888_ColorType)).astype(np.float32); a = z[..., 3:] / 255; out = out * (1 - a) + z[..., :3] * a; al = al * (1 - a[..., 0]) + a[..., 0]   # S.toarray gives colours not yet multiplied
    return np.dstack([np.clip(out, 0, 255), al * 255]).astype(np.uint8)
im_ = lambda a: skia.Image.fromarray(a, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
def put(c, k=1.):   # k: pixels per unit of this canvas
    if NOW[0] is not None: c.save(); c.scale(1 / k, 1 / k); c.drawImage(im_(NOW[0]), 0, 0); c.restore()
def call(s, q, l, **k):   # before the picture is drawn. Gives what `light` has to lay on top, if the name stands in front
    NOW[0] = None
    if 0 <= q < l: p = dict(PLACE[s], **k); a = art(s, q, l, **p); NOW[0] = None if p.get('front') else a; return a if p.get('front') else None
def light(o, s, q, l, a=None):   # the picture darkens round the letters and takes their colour
    kind = KIND[s]; p = np.exp(-max(0, q - .30) * 5.) if q > .30 else q / .30; k = min(1, (l - q) / .3); col = np.array(LOOK[kind][1], np.float32) / 255; g = o.astype(np.float32); y = np.linspace(1, .35, o.shape[0], dtype=np.float32)[:, None, None]
    g = g * (1 - .16 * k) + (255 - g) * col * (.05 * k + .22 * p) * y; g = np.clip(g, 0, 255)
    if a is not None: g = g * (1 - a[..., 3:] / 255.) + a[..., :3]
    j = 9 * np.exp(-abs(q - .36) * 22); n = int(j); g = np.roll(g, (n if int(q * 24) % 2 else -n), 0) if n else g
    return np.clip(g, 0, 255).astype(np.uint8)
