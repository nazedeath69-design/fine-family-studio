import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../07_quiet', '../06_pole_41', '../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# What Part 2 and Part 3 are built from: a wet road with street lamps, a yellow umbrella, people who are only seen where the rain runs off them. The shots of Part 2 are in side.py
import wren, face as F, woods as G, shadow as S, wall as A
from functools import lru_cache
from face import P_, E_, D_, lid, mood, breath, flick, go, bump
from two import paste
from engine import light as V
# ---------------------------------------------------------------- the road in depth: x in metres to the right, z in metres away from us; eye 1.6 m up
FO = 300.; SIDE = 2.9; LZ = (4.6, 9.2, 14.6, 21., 30.)            # half the road; the lamps, all on the left side
class Cam:
    def __init__(s, hor=165, eye=1.6, x=0.): s.hor, s.eye, s.x = hor, eye, x
    def at(s, x, z, up=0.): return 135 + (x - s.x) * FO / z, s.hor + (s.eye - up) * FO / z   # metres -> screen
    def key(s): return s.hor, s.eye, s.x
C0 = Cam()
@lru_cache(8)
def ground(hor, eye, cx): z = np.where(YY > hor + 1, eye * FO / np.maximum(YY - hor, 1), 1e3).astype(np.float32); return (XX - 135) * z / FO + cx, z
def _hash(a, b, n=0): v = np.sin(a * 127.1 + b * 311.7 + n * 74.7) * 43758.5453; return v - np.floor(v)
def _base(hor, eye, cx):   # colour of everything under full light, and how wet it is
    X, Z = ground(hor, eye, cx); o = np.zeros((H, W, 3), np.float32); wet = np.zeros((H, W), np.float32); g = YY > hor + 1; r = g & (np.abs(X) < SIDE); n = _hash(np.floor(X * 14), np.floor(Z * 5)); q = np.sin(X * 2.1 + 1) * np.sin(Z * 1.3) + .6 * np.sin(X * 4.7 + Z * 1.9)
    o[r] = (np.array((74, 88, 108)) * (.80 + .22 * n + .10 * q)[..., None])[r]; wet[r] = np.clip(.45 + .5 * q, .15, 1)[r]; k = r & (np.abs(X) < .07) & ((Z % 2.4) < 1.3); o[k] = (176, 168, 140); e = g & (np.abs(np.abs(X) - SIDE) < .09); o[e] = (112, 120, 128)
    v = g & (np.abs(X) > SIDE + .09); o[v] = (np.array((44, 66, 58)) * (.6 + .7 * _hash(np.floor(X * 9), np.floor(Z * 3), 2))[..., None])[v]; return o, wet
base = lru_cache(8)(_base)
def lampx(z): return -SIDE - .45
def sky(t, hor):
    img = G.night(150, 300).copy(); G.slide(img, 0, 30, 1., 150); img = G.fog(img, t, .5, -20, 200, 5); G.slide(img, 1, 90, .8, 150); img = img[np.clip(np.arange(H) - (hor - 141), 0, 146)]; d = np.clip(np.abs(XX - 135) / 105, 0, 1)[..., None] ** .7; far = np.array((26, 44, 62)); return np.where((YY < hor + 2)[..., None], img * (.25 + .75 * d) + far * (1 - d) * .8, 0).astype(np.uint8)   # the road runs into fog
@lru_cache(8)
def _sky(q, hor): return sky(q / 6, hor)
def gmap(cam, m, x0, z0, s):   # a picture lying on the road: m[row = z, col = x], s px a metre, first cell at (x0, z0) -> mask on the screen
    X, Z = ground(*cam.key()); i, j = np.floor((Z - z0) * s).astype(int), np.floor((X - x0) * s).astype(int); k = (i >= 0) & (j >= 0) & (i < m.shape[0]) & (j < m.shape[1]) & (YY > cam.hor + 1); o = np.zeros((H, W), bool); o[k] = m[i[k], j[k]]; return o
def scene(t, cam=C0, shade=None, dim=1., lamps=LZ, back=0.):   # shade: mask on the road; back = light of the lamp behind us
    X, Z = ground(*cam.key()); o, wet = base(*cam.key()); img = _sky(int(t * 6), cam.hor).astype(np.float32); f = flick(t) * dim; lit = np.zeros((H, W), np.float32); shine = np.zeros((H, W), np.float32)
    for i, z in enumerate(lamps):
        lx = lampx(z); d = np.hypot(X - lx - 1.1, (Z - z) * .85); lit = np.maximum(lit, np.clip(1.12 - d / (3.7 if i < 2 else 3.2), 0, 1) ** .9 * (1. if i < 3 else .7)); sx, sy = cam.at(lx + .75, z); w = max(1.5, 60 / z); shine = np.maximum(shine, np.exp(-((XX - sx - np.round(1.6 * np.sin(YY / 3. + t * 5))) / w) ** 2) * np.clip((YY - sy) / 14, 0, 1) * np.clip(1.15 - (YY - sy) / (640 / z + 60), 0, 1))
    lit = np.maximum(lit, back * np.clip(1.1 - np.hypot(X + .4, (Z - 1.6) * .42) / 3.4, 0, 1)); g = YY > cam.hor + 1; L = np.floor((np.where(shade, .10, 1.) if shade is not None else 1.) * lit * 9 + (BAYER - .5) * .9) / 9
    q = o * (.13 + 1.02 * np.clip(L, 0, 1) * f)[..., None] * np.array((1.08, .98, .80)) + np.array((5, 10, 19)); q += (np.floor(shine * wet * f * (1. if shade is None else np.where(shade, .25, 1.)) * 6 + BAYER * .7) / 6)[..., None] * np.array((150, 112, 58)); h = np.exp(-np.maximum(Z - 9, 0) / 11)[..., None]; q = q * h + np.array((26, 44, 62)) * (1 - h) * .8
    img[g] = q[g]; img = np.clip(img, 0, 255).astype(np.uint8)
    for z in lamps[::-1]:   # the posts, far to near
        x, y = cam.at(lampx(z), z); _, y1 = cam.at(0, z, 4.6); w = max(1, round(18 / z)); c = tuple(int(v) for v in np.array((12, 18, 27)) * min(1, 8 / z) + np.array((26, 44, 62)) * max(0, 1 - 8 / z) * .6); xi, a = int(x), int(max(0, y1)); img[a:int(min(H, y)), max(0, xi - w):max(0, xi + w)] = c
        arm = int(.75 * FO / z)
        if y1 > -2: yi = int(y1); img[max(0, yi):max(0, yi + max(1, w)), max(0, xi):max(0, xi + arm)] = c; a, b = xi + int(arm * .55), xi + arm + 1; img[yi + max(1, w):yi + max(1, w) + max(1, w), max(0, a):max(0, b)] = (255, 238, 184); img = bloom(img, (a + b) // 2, yi + w, int(300 / z + 12), (255, 190, 96), .55 * min(1, f))
    return img
# ---------------------------------------------------------------- the umbrella and the people under it
YEL = np.array(((58, 34, 26), (120, 70, 30), (186, 118, 34), (236, 170, 48), (255, 214, 92), (255, 240, 164)), np.float32)
def umbrella(img, x, y, r, li=1., tilt=0., stick=True, a=1., lx=None):   # x, y = top of the dome, r = half its width in px; lx = where the lamp is
    X, Y = (XX - x), (YY - y); X, Y = X + tilt * Y, Y - tilt * X * .6; h = r * .62; u = X / r; low = h - r * .11 * np.abs(np.sin(np.pi * (u * 2.5 + .5))); top = h * (1 - np.sqrt(np.clip(1 - u ** 2, 0, 1))); k = (np.abs(u) <= 1) & (Y >= top) & (Y <= low); rib = np.zeros_like(k); img = img.copy()
    if stick: s = (np.abs(X) < max(.6, r * .022)) & (Y > h * .4) & (Y < r * 1.75); img[s] = (img[s] * (1 - a) + (np.array((36, 40, 50)) if lx is None else np.where((X < 0)[s][:, None], (150, 158, 160), (58, 64, 74))) * a).astype(np.uint8); c = np.hypot(X - r * .10, Y - r * 1.75); s = (np.abs(c - r * .10) < max(.7, r * .028)) & (Y >= r * 1.75); img[s] = (img[s] * (1 - a) + np.array((112, 66, 40)) * a).astype(np.uint8)
    for q in (-.62, -.21, .21, .62): rib |= np.abs(X - q * r * np.sqrt(np.clip((Y + 1) / h, 0, 1)) * 1.02) < max(.5, r * .014)
    v = (.74 - .34 * (Y / h) - .24 * u * 1. + .10 * np.cos(np.pi * (u * 2.5))) * li; v = np.where(rib, v - .20, v); v = np.where(Y > low - max(1, r * .05), v - .12, v); v = np.where(Y < top + max(1, r * .05), v + .18, v)
    if r > 16:   # wet nylon: every panel is a small pillow, light falls through it, beads of water, a worn seam
        w = np.sin(np.pi * (u * 2.5 + .5)); nx, ny = 1.1 * u + .55 * np.cos(np.pi * (u * 2.5 + .5)) * np.sign(w), .9 * (Y / h) - .75; q = V.shine((-nx, -ny), x + (.5 * r if lx is None else np.clip(lx - x, -1.6 * r, 1.6 * r)), y - r, .30, .10, 1.4 * r); v = v + np.minimum(.34, .26 * q) * li + .10 * np.exp(-((Y - .5 * h) / (.4 * h)) ** 2)
        v = np.where(_hash(np.floor(X / 2), np.floor(Y / 2), 7) > .955, v + .22, v); v = np.where((np.abs(X - .42 * r - .1 * Y) < .9) & (Y > .35 * h), v - .16, v)
    c = YEL[np.clip(np.floor(v * 6 + (BAYER - .5) * .5), 0, 5).astype(int)]; img[k] = (img[k] * (1 - a) + c[k] * a).astype(np.uint8); s = (np.abs(X) < max(.6, r * .02)) & (Y < 0) & (Y > -r * .13); img[s] = YEL[2]; return img
def dome(x, y, r): return (np.abs(XX - x) < r) & (YY >= y + r * .3)   # where no rain falls: below it
@lru_cache(4000)
def person(h, lift=0., side=1, kind=0, hold=False):   # h px tall. lift 0..1 = the arm that points. kind 0 man, 1 woman in a coat, 2 child, 3 old man, bent
    q = 4; w = int(h * 1.7); im = Image.new('L', (w * q, int(h * 1.1) * q)); d0 = ImageDraw.Draw(im); u = h / 100
    class D:
        def polygon(_, P, fill): d0.polygon([((w / 2 + x * u) * q, (h * 1.05 - y * u) * q) for x, y in P], fill=fill)
        def ellipse(_, b, fill): (x0, y0, x1, y1) = b; d0.ellipse([(w / 2 + x0 * u) * q, (h * 1.05 - y1 * u) * q, (w / 2 + x1 * u) * q, (h * 1.05 - y0 * u) * q], fill=fill)
    d = D(); L = lambda P, r: S._limb(d, P, r); b = 9 if kind == 3 else 0
    if kind == 1: d.polygon([(-9, 80), (9, 80), (13, 52), (19, 26), (-19, 26), (-13, 52)], 255); L([(-7, 28), (-7, 2)], (4.5, 3)); L([(7, 28), (7, 2)], (4.5, 3)); L([(-8, 88), (-10, 74)], (6, 4)); L([(8, 88), (10, 74)], (6, 4))
    else: d.polygon([(-13 + b, 80), (13 + b, 80), (13, 44), (-13, 44)], 255); L([(-7, 48), (-8, 2)], (7.5, 4.5)); L([(7, 48), (8, 2)], (7.5, 4.5))
    L([(-8, 2), (-13, 1.5)], (3.2, 2.6)); L([(8, 2), (13, 1.5)], (3.2, 2.6)); L([(-10 + b, 78), (10 + b, 78)], (5, 5)); L([(b, 80), (b * 1.5, 90)], (4.5, 4.5)); r = 9 if kind != 2 else 11; d.ellipse((b * 1.5 - r * .88, 91 - r * 1.05, b * 1.5 + r * .88, 91 + r * 1.05), 255)
    if kind == 3: L([(b * 1.5 - 14, 95), (b * 1.5 + 14, 95)], (1.8, 1.8)); d.polygon([(b * 1.5 - 9, 95), (b * 1.5 + 9, 95), (b * 1.5 + 7, 104), (b * 1.5 - 7, 104)], 255)
    a = np.radians(-84 + 72 * lift); s = np.array((12 + b, 77.)); e = s + 21 * np.array((np.cos(a), np.sin(a))); a2 = np.radians(-80 + 72 * lift); hd = e + 20 * np.array((np.cos(a2), np.sin(a2))); L([s, e, hd], (5.2, 4.2, 3)); v = (hd - e) / 20; L([hd, hd + v * 5], (3.8, 3.2)); L([hd + v * 4, hd + v * (13 if lift > .4 else 8)], (1.7, 1.2))
    if hold: L([(-12 + b, 77), (-15, 60), (-3, 66)], (5.2, 4.4, 3.4))
    else: L([(-12 + b, 77), (-17 + b, 58), (-16, 40)], (5.2, 4.2, 3.2))
    m = np.array(im.resize((w, int(h * 1.1)), Image.BOX)) > 110; m = m if side > 0 else m[:, ::-1]; return m, -(w // 2), -int(h * 1.05)
def drops(img, t, cam_n=260, seed=3, block=None, a=1., v=520., slant=.06, glow=None):   # falling rain in front of us, none inside block
    r = np.random.default_rng(seed); n = cam_n; x0, y0, sp, ln, br = r.uniform(-20, W + 30, n), r.uniform(0, H, n), r.uniform(.75, 1.25, n), r.integers(6, 17, n), r.uniform(.25, 1, n); y = (y0 + v * sp * t) % (H + 40) - 20; x = x0 - slant * y; img = img.copy()
    for j in range(17):
        yy, xx = (y - j).astype(int), (x + slant * j).astype(int); k = (ln > j) & (yy >= 0) & (yy < H) & (xx >= 0) & (xx < W)
        if block is not None: k[k] &= ~block[yy[k], xx[k]]
        g = np.minimum(1, glow[yy[k], xx[k]] * 1.6) if glow is not None else 0.; al = np.minimum(1, .62 * a * br[k] * (1 - j / 18) * (.72 + .9 * g if glow is not None else 1))[:, None]; img[yy[k], xx[k]] = (img[yy[k], xx[k]] * (1 - al) + (np.array((176, 204, 226)) + np.multiply.outer(g, (70, 24, -40)) if glow is not None else np.array((176, 204, 226))).clip(0, 255) * al).astype(np.uint8)
    return img
def splashes(img, t, cam=C0, block=None, n=170, a=1., seed=8):   # little crowns where the rain hits the road
    r = np.random.default_rng(seed + int(t * 10)); z = r.uniform(1.9, 16, n) ; z = 1.9 + (z - 1.9) * r.uniform(.2, 1, n); x = r.uniform(-SIDE, SIDE, n); sx, sy = cam.at(x, z); img = img.copy()
    for u, v, q in zip(sx.astype(int), sy.astype(int), z):
        if not (3 <= u < W - 3 and 3 <= v < H - 2) or (block is not None and block[v, u]): continue
        c = np.array((150, 180, 204)) * a; w = 2 if q < 4 else 1; img[v, u - w:u + w + 1] = np.maximum(img[v, u - w:u + w + 1], c * .8); img[v - 1, [u - w - 1, u + w + 1]] = np.maximum(img[v - 1, [u - w - 1, u + w + 1]], c)
    return img
def body(img, M, t, a=1., seed=0, thick=1, pop=0.):   # nobody there: the air is a little darker and bent, water beads along the edge, drips run down and splash off head and shoulders
    if a <= 0 or not M.any(): return img
    r = np.random.default_rng(seed + 50); src = np.roll(img, (2, 3), (0, 1)); o = img.copy(); o[M] = (img[M] * (1 - .8 * a) + src[M] * .72 * .8 * a).astype(np.uint8); up_ = M & ~sh(M, 0, 1); ed = M & ~(sh(M, 1, 0) & sh(M, -1, 0) & sh(M, 0, 1) & sh(M, 0, -1)); n = _hash(XX, np.floor(YY / 3) + np.floor(YY / 3 - t * 16) * 7, seed)
    if thick > 1: ed |= (sh(ed, 1, 0) | sh(ed, 0, 1)) & M; up_ |= sh(up_, 0, 1) & M; halo = (sh(M, 2, 0) | sh(M, -2, 0) | sh(M, 0, -2)) & ~M; o[halo] = (o[halo] * .62 + np.array((120, 164, 196)) * .38 * a + o[halo] * .38 * (1 - a)).astype(np.uint8)   # wet air shining round them
    k = ed & (n > (.34 if thick == 1 else .12)); al = np.clip(a * (np.where(up_, .95, (.30 if thick == 1 else .55) + (.55 if thick == 1 else .40) * _hash(XX, np.floor(YY / 7 - t * 9), seed + 1)) + pop), 0, 1)[k][:, None]; o[k] = (o[k] * (1 - al) + np.array((206, 228, 240)) * al).astype(np.uint8)
    run = sh(M, 0, 2) & M & (_hash(XX, 3, seed) > .80) & (np.floor(YY / 5 - t * 11 - 9 * _hash(XX, 5, seed)) % 6 < 1.); o[run] = (o[run] * (1 - .55 * a) + np.array((150, 186, 210)) * .55 * a).astype(np.uint8)   # streams down the back
    ys, xs = np.nonzero(up_); j = np.random.default_rng(seed + int(t * 15)).random(len(xs)) < .30 + .5 * pop
    for x, y in zip(xs[j], ys[j]):   # spray jumping off
        d = int(r.integers(1, 6 + round(10 * pop))); e = int(r.integers(-3, 4))
        if 0 <= y - d < H and 0 <= x + e < W: o[y - d, x + e] = (o[y - d, x + e] * (1 - .8 * a) + np.array((214, 234, 244)) * .8 * a).astype(np.uint8)
    return o
def put_(sprite, x, y): return S.stamp(np.zeros((H, W), bool), sprite, x, y)
def holder(img, t, x, z, cam=C0, lift=0., a=1., brel=1., li=1., side=1, kind=1, sc=1., tilt=0.):   # the umbrella at (x, z) on the road with whoever carries it -> picture, where no rain falls
    sx, sy = cam.at(x, z); h = int(1.72 * sc * FO / z); M = put_(person(h, round(lift * 24) / 24, side, kind, True), sx, sy); r = .66 * sc * FO / z; ux, uy = sx - side * .05 * h, sy - 1.42 * h + round(1.2 * np.sin(t * 2.2)); img = body(img, M & (YY > uy + r * .5), t, a, 1, 1 + (h > 80)); img = umbrella(img, ux, uy, r, li, tilt + .02 * np.sin(t * 1.7), a=brel) if brel > 0 else img
    if brel > .5: img = curtain(img, ux, uy, r, t)
    return img, M | (dome(ux, uy, r) & (YY < sy)) if brel > .5 else M
def curtain(img, x, y, r, t):   # water off the points of the umbrella
    img = img.copy(); h = r * .62
    for i, u in enumerate((-1., -.6, -.2, .2, .6, 1.)):
        for j in range(3): d = ((t * 1.9 + i * .37 + j / 3) % 1) ** 1.6 * r * 1.9; xx, yy = int(x + u * r * .97), int(y + h * .96 + d); ln = 1 + int(r * .05); img[max(0, yi) if (yi := yy) < H else H - 1:min(H, yy + ln + 1), max(0, min(W - 1, xx))] = (186, 212, 230)
    return img
def self_(img, t, z=1.3, x=196, dim=.78, drop=0):   # Wren from behind, close to us
    L = F.got(('bk', z), lambda: F.closer(z, 118 - 50 * z, 470 - 412 * z, 'back')); dx, dy = round(x - 109), breath(t) + drop; c = compose([(L, dx, dy, dim)]); m = sh(L.m, dx, dy)[PAD:PAD + H, PAD:PAD + W] > 0; img = img.copy(); img[m] = c[m]; e = m & ~sh(m, 1, 2); img[e] = (img[e] * .4 + np.array((206, 170, 112)) * .6).astype(np.uint8)
    up_ = m & ~sh(m, 0, 1); k = up_ & (_hash(XX, np.floor(t * 14), 4) > .66); img[sh(k, 0, -1 - int(t * 14) % 3)] = (196, 218, 232); return img, m
@lru_cache(1)
def _mine():   # his outline: wool hat, fur collar, coat, legs; row 0 = feet, top row = hat
    q = 3; im = Image.new('L', (120 * q, 300 * q)); d = ImageDraw.Draw(im); P = lambda *p, f=255: d.polygon([(x * q, (300 - y) * q) for x, y in p], fill=f); E = lambda x, y, a, b: d.ellipse([(x - a) * q, (300 - y - b) * q, (x + a) * q, (300 - y + b) * q], fill=255)
    P((36, 0), (54, 0), (57, 100), (36, 100)); P((66, 0), (84, 0), (84, 100), (63, 100)); P((26, 84), (94, 84), (84, 196), (36, 196)); E(60, 196, 34, 17); P((38, 196), (22, 190), (12, 108), (26, 102)); P((82, 196), (98, 190), (108, 108), (94, 102)); E(19, 103, 8, 9); E(101, 103, 8, 9); E(60, 236, 27, 30); E(60, 256, 26, 40)
    return np.array(im.resize((120, 300), Image.BOX))[::-1] > 110
def mine(cam, x, z0=1.35, zl=3.7, lean=.0, t=0.):   # Wren's own shadow: from his feet, away from the lamp behind us. x, z in metres
    m = _mine(); X, Z = ground(*cam.key()); k = (Z - z0) / zl; i = np.floor(np.clip(k, 0, 2) ** 1.7 * m.shape[0]).astype(int); j = np.floor((X - x - lean * k) / .92 * m.shape[1] + m.shape[1] / 2 + .012 * m.shape[1] * np.sin(t * 1.3) * k).astype(int); q = (k >= 0) & (i < m.shape[0]) & (j >= 0) & (j < m.shape[1]) & (YY > cam.hor + 1); o = np.zeros((H, W), bool); o[q] = m[i[q], j[q]]; return o
def shot(img, t, block=None, cam=C0, n=230, a=1.): return drops(splashes(img, t, cam, block, a=.9 * a), t, n, 3, block, a)
def _face(t, T, look, fear, z=1.42, bg=None, zy=-62, wet=True, turn=0):   # look = where the eyes are, -8..8
    img = paste(bg, A.scared(t, (z, round(135 - 135 * z), zy), look, fear, turn=turn)); return drops(img, t, 110, 5, None, .8) if wet else img
