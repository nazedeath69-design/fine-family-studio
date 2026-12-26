import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../07_quiet', '../06_pole_41', '../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# All shots of Whistler Part 2: a wet road with street lamps, a yellow umbrella, people who are only seen where the rain runs off them. The Whistler is only ever a shadow on the road.
import wren, face as F, woods as G, shadow as S, wall as A
from functools import lru_cache
from face import P_, E_, D_, lid, mood, breath, flick, go, bump
from two import paste
# shares of T
SHUT = .34                 # blink: his eyes close; when they open it is one lamp nearer
LEGS = .55                 # shade: somebody stands in it all the same
LIFT = .30                 # point: the arm comes up
GRAB = .50                 # reach: the long fingers have the umbrella's shadow
VANISH = .22               # gone: the umbrella isn't there any more
TAKEN = .60                # still: the long fingers reach his shadow
HARD = .30                 # many: it rains harder and all of them can be seen
PAST = .42                 # past: his eyes go from the hand to what is behind him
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
def umbrella(img, x, y, r, li=1., tilt=0., stick=True, a=1.):   # x, y = top of the dome, r = half its width in px
    X, Y = (XX - x), (YY - y); X, Y = X + tilt * Y, Y - tilt * X * .6; h = r * .62; u = X / r; low = h - r * .11 * np.abs(np.sin(np.pi * (u * 2.5 + .5))); top = h * (1 - np.sqrt(np.clip(1 - u ** 2, 0, 1))); k = (np.abs(u) <= 1) & (Y >= top) & (Y <= low); rib = np.zeros_like(k); img = img.copy()
    if stick: s = (np.abs(X) < max(.6, r * .022)) & (Y > h * .4) & (Y < r * 1.75); img[s] = (img[s] * (1 - a) + np.array((36, 40, 50)) * a).astype(np.uint8); c = np.hypot(X - r * .10, Y - r * 1.75); s = (np.abs(c - r * .10) < max(.7, r * .028)) & (Y >= r * 1.75); img[s] = (img[s] * (1 - a) + np.array((112, 66, 40)) * a).astype(np.uint8)
    for q in (-.62, -.21, .21, .62): rib |= np.abs(X - q * r * np.sqrt(np.clip((Y + 1) / h, 0, 1)) * 1.02) < max(.5, r * .014)
    v = (.74 - .34 * (Y / h) - .24 * u * 1. + .10 * np.cos(np.pi * (u * 2.5))) * li; v = np.where(rib, v - .20, v); v = np.where(Y > low - max(1, r * .05), v - .12, v); v = np.where(Y < top + max(1, r * .05), v + .18, v)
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
def drops(img, t, cam_n=260, seed=3, block=None, a=1., v=520., slant=.06):   # falling rain in front of us, none inside block
    r = np.random.default_rng(seed); n = cam_n; x0, y0, sp, ln, br = r.uniform(-20, W + 30, n), r.uniform(0, H, n), r.uniform(.75, 1.25, n), r.integers(6, 17, n), r.uniform(.25, 1, n); y = (y0 + v * sp * t) % (H + 40) - 20; x = x0 - slant * y; img = img.copy()
    for j in range(17):
        yy, xx = (y - j).astype(int), (x + slant * j).astype(int); k = (ln > j) & (yy >= 0) & (yy < H) & (xx >= 0) & (xx < W)
        if block is not None: k[k] &= ~block[yy[k], xx[k]]
        al = (.62 * a * br[k] * (1 - j / 18))[:, None]; img[yy[k], xx[k]] = (img[yy[k], xx[k]] * (1 - al) + np.array((176, 204, 226)) * al).astype(np.uint8)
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
@lru_cache(64)
def ushade(grab=0.):   # the umbrella's shadow as it lies on the road: a dome, a stick, nobody. 80 px a metre, 3 x 5 m, the point of the stick at (60, 10)
    im = Image.new('L', (120 * 4, 200 * 4)); d = ImageDraw.Draw(im); X, Y = 60, 96; P = [(X + 38 * np.cos(a) * (1 - .05 * abs(np.sin(4 * a))), Y + 40 * np.sin(a)) for a in np.linspace(0, np.pi, 40)] + [(X + 38 * u, Y + 5 * abs(np.sin(np.pi * (u * 2.5 + .5)))) for u in np.linspace(-1, 1, 41)]
    d.polygon([(x * 4, y * 4) for x, y in P], fill=255); d.line([(X * 4, 16 * 4), (X * 4, 100 * 4)], fill=255, width=11); d.arc([X * 4 - 5, 8 * 4, (X + 12) * 4 - 5, 24 * 4], 180, 360, fill=255, width=11); return np.array(im.resize((240, 400), Image.BOX)) > 110
def fingers(x, z, curl, w=2.4):   # the shadow of his arm along the road, from behind us to (x, z): 80 px a metre, 8 x 14 m from (-4, 0)
    s = 80; im = Image.new('L', (8 * s, 14 * s)); d0 = ImageDraw.Draw(im)
    class D:
        def polygon(_, P, fill): d0.polygon([((px + 4) * s, pz * s) for px, pz in [np.array(p) / 40 for p in P]], fill=fill)
        def ellipse(_, b, fill): b = np.array(b) / 40; d0.ellipse([(b[0] + 4) * s, b[1] * s, (b[2] + 4) * s, b[3] * s], fill=fill)
    h = np.array((x, z)) * 40; e = np.array((x - .55, z - 2.1)) * 40; S._limb(D(), [np.array((-2.3, -2.6)) * 40, e, h], (13, 9, 5.5)); v = h - e; S._hand(D(), h, np.degrees(np.arctan2(v[1], v[0])), curl, 1.25, 62); return np.array(im) > 110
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
# ================================================================ the shots
def lamp(t, T):   # an umbrella under a lamp, and nobody holds it; and it turns to look at him
    img = scene(t); img, b = holder(img, t, -1.35 + .25 * go(t / T, .50, .72), 9.2, li=1.1, sc=1.45, a=.6 * go(t / T, .62, 1.), tilt=.30 * go(t / T, .50, .64) - .16 * go(t / T, .70, .86)); img, m = self_(img, t); return shot(img, t, b | m)
CR = Cam(150, 1.6)
def runs(t, T):   # close: the rain runs off a shoulder, then an arm
    u = t / T; cam = Cam(205, 1.35, -1.0); img = scene(t, cam, lamps=(7.5, 13., 20.), back=.4); a = go(u, .10, .40); z = 3.1; sx, sy = cam.at(-.85, z); h = int(1.72 * FO / z); M = put_(person(h, .06 + .05 * np.sin(t), 1, 1, True), sx, sy); r = .62 * FO / z; uy = 92 + round(1.5 * np.sin(t * 2)); k = M & (YY > uy + r * .55); show = k & ((XX - sx) * .35 + (YY - uy) < 60 + 330 * a)
    img = body(img, show, t, 1., 1, 2); img = curtain(umbrella(img, sx - 7, uy, r, 1.05, .02 * np.sin(t * 1.7)), sx - 7, uy, r, t); return shot(img, t, k | dome(sx - 7, uy, r), cam)
def blink(t, T):   # his eyes close and open, and it is one lamp nearer
    u = t / T; near = u > SHUT; img = scene(t); img, b = holder(img, t, -1.1, 4.8 if near else 9.2, li=1.1, sc=1.1 if near else 1.45, a=.7, tilt=.14); img, m = self_(img, t); img = shot(img, t, b | m); c = np.clip(1 - abs(u - SHUT) / .13, 0, 1) ** .6 * 1.12
    y = np.where(YY < 240, YY, H - YY); e = 246 * c + 22 * np.cos((XX - 135) / 135 * 1.3) * (c > 0) - 22; img = img.copy(); img[y < e] = (6, 7, 12); return img
def hear(t, T): u = t / T; a = go(u, .10, .18); b = go(u, .55, .66); return _face(t, T, -7 * a + 14 * b, .55 + .45 * b, 1.2, bg=A.blur(scene(t)), zy=-10, turn=-6 * a + 13 * b)   # the rule of the whistle
CS = Cam(-10, 2.6, 0.)
def shade(t, T):   # on the road: the shadow of an umbrella, and nobody in it
    u = t / T; s = ushade(); k = gmap(CS, s, -2.02 + .05 * np.sin(t * 1.9), 1.95 + .06 * np.sin(t * 1.3), 80 * .62); img = scene(t, CS, k, lamps=(6.6,), back=.75); q = put_(person(330, 0, 1, 1, True), 126, 296 - 6 * u); b = body(img, q, t, .9, 1); a = np.clip((YY - 165) / 75, 0, 1)[..., None] * go(u, LEGS, LEGS + .12); img = (img * (1 - a) + b * a).astype(np.uint8); return shot(img, t, q & (YY > 200) if u > LEGS else None, CS)
def point(t, T):   # nearer still: the arm comes up
    u = t / T; img = scene(t, C0, lamps=(4.6, 9.2, 14.6, 21.)); li = go(u, LIFT - .22, LIFT + .10); img, b = holder(img, t, -.42, 4.1, lift=.6 * li, li=1.15, a=1.); img, m = self_(img, t, 1.3, 214); return shot(img, t, b | m)
def _face(t, T, look, fear, z=1.42, bg=None, zy=-62, wet=True, turn=0):   # look = where the eyes are, -8..8
    img = paste(bg, A.scared(t, (z, round(135 - 135 * z), zy), look, fear, turn=turn)); return drops(img, t, 110, 5, None, .8) if wet else img
def past(t, T):   # his face: first at the hand, then at what it points to
    u = t / T; a = go(u, PAST, PAST + .10); return _face(t, T, -7 * (1 - a) + 8 * a, .5 + .5 * a, bg=A.blur(scene(t)), turn=-6 * (1 - a) + 14 * a)   # and his head goes round with them
def note(t, T):   # he listens: and behind him, on the lit fog, the hat is already there
    u = t / T; k = round(go(u, .30, .85) * 24) / 24; d = np.clip(1.1 - np.hypot((XX - 40) / 200, (YY - 190) / 260), 0, 1); fog = np.floor(d * 9 + BAYER * .8) / 9; bg = np.array((10, 17, 27)) + fog[..., None] * np.array((70, 84, 92)); m = np.zeros((H, W), bool); S.stamp(m, S.whistler(1.5, 0., still=1., lean=34 + 6 * k, head=round(14 * k), reach=(20, 60)), -190 + 84 * k, A.BASE + 300); bg[m] = bg[m] * (1 - .82 * min(1, 3 * k)); bg = drops(G.fog(bg.astype(np.uint8), t, .3, 40, 480, 5), t, 160, 9)
    b = go(u, .60, .68); return drops(paste(bg, A.scared(t, (1.0, 56, 44), 5 * go(u, .06, .12) * (1 - b) - 8 * b, .5 + .5 * b, 150, 230, turn=6 * (1 - b) - 5 * b)), t, 110, 5, None, .8)
UX, UZ = -.5, 5.
def reach(t, T):   # a shadow arm past him along the road, to the umbrella's shadow; and it drags it away, out of the picture
    u = t / T; g = go(u, .06, GRAB - .06); c = go(u, GRAB - .06, GRAB + .04); p = go(u, GRAB + .08, .97) ** 1.4; cam = CR; hz = .9 + 2.65 * g - 4.7 * p; hx = -1.2 + .7 * g - .9 * p
    k = gmap(cam, ushade(), -1.5 + UX - .9 * p, 2.85 - 4.7 * p, 80) | gmap(cam, fingers(hx, hz, round(.05 + .8 * c, 2)), -4., 0., 80) | mine(cam, .5, lean=.55, t=t); img = scene(t, cam, k, lamps=(7.4, 12., 18., 26.), back=.95); img, b = holder(img, t, UX, UZ, cam, lift=.6, li=1.1, a=.9, brel=1.); img, m = self_(img, t, 1.3, 220); return shot(img, t, b | m, cam)
def gone(t, T):   # and the umbrella isn't there any more. The rain falls on whoever is left
    u = t / T; cam = CR; f = 1. if u < VANISH else 0.; img = scene(t, cam, mine(cam, .5, lean=.55, t=t), lamps=(7.4, 12., 18., 26.), back=.95); img, b = holder(img, t, UX, UZ, cam, lift=.6 - .4 * go(u, VANISH, .8), li=1.1, a=.95, brel=f); d = go(u, VANISH, VANISH + .30)
    if f == 0 and d < 1:   # the water that lay on it drops to the ground
        r = np.random.default_rng(2); img = img.copy(); sx, sy = cam.at(UX, UZ); n = 90; x = sx - 4 + r.uniform(-38, 38, n); y = sy - 1.42 * 103 + 6 + r.uniform(0, 18, n) + 210 * d ** 2 * r.uniform(.7, 1.1, n); q = (y < sy + 4); G.dots(img, x[q].astype(int), y[q].astype(int), np.array((206, 228, 240))); G.dots(img, x[q].astype(int), y[q].astype(int) + 1, np.array((150, 184, 208)))
    img, m = self_(img, t, 1.3, 220); return shot(img, t, b | m, cam)
def nobody(t, T):   # close to one of them; when the rain thins there is nothing at all
    u = t / T; cam = Cam(205, 1.35, -1.0); a = 1 - .92 * go(u, .50, .88); img = scene(t, cam, lamps=(7.5, 13., 20.)); sx, sy = cam.at(-.95, 2.7); M = put_(person(int(1.72 * FO / 2.7), .06, 1, 1), sx, sy); return shot(body(img, M, t, a, 1, 2), t, M if a > .4 else None, cam, round(60 + 200 * a), .3 + .7 * a)
CROWD = [(-2.0, 9.6, 1, 3), (2.3, 9.2, -1, 0), (.45, 8.6, -1, 1), (-.9, 5.3, 1, 2), (1.0, 5.4, -1, 3), (-1.12, 3.3, 1, 1), (1.2, 3.3, -1, 0)]
ORDER = (2, 0, 1, 3, 4, 5, 6)                                    # far to near: this is how they appear
def crowd(img, t, a, lift, cam=C0):   # a = one number for each of them: 0 not there, 1 there; just above 0 = the rain bursts on them
    b = np.zeros((H, W), bool)
    for i, (x, z, s, k) in enumerate(CROWD):
        q = float(a[i]) if np.ndim(a) else float(a)
        if q <= 0: continue
        sx, sy = cam.at(x, z); h = int((1.72 if k != 2 else 1.15) * FO / z); M = put_(person(h, round((lift + .03 * np.sin(t * 1.3 + i)) * 24) / 24, s, k), sx, sy); img = body(img, M, t + i * .3, min(1, 3 * q) * min(1, .7 + 2 / z), i, 2, max(0., 1 - q) * .9); b |= M if q > .4 else False
    return img, b
def when(i): return HARD + .055 * i                              # many: share of T at which number i of ORDER stands there
def many(t, T):   # harder rain, and there is one, and another, and another
    u = t / T; a = go(u, HARD - .12, HARD + .30); n = [0.] * 7
    for i, k in enumerate(ORDER): n[k] = float(np.clip((u - when(i)) * T / .35, 0, 1))
    img = scene(t, C0, mine(C0, 0., t=t), back=.95); img, b = crowd(img, t, n, .04); img, m = self_(img, t, 1.3, 135, drop=26); return shot(img, t, b | m, n=round(150 + 330 * a), a=.8 + .2 * a)
def warn(t, T): u = t / T; a = go(u, .55, .68); d = go(u, .10, .16) - 2 * go(u, .30, .36); return _face(t, T, 7 * d * (1 - a) + 0 * a, .6 + .4 * a, 1.2, bg=A.blur(scene(t)), zy=-10, turn=8 * d * (1 - a))   # left, right; then he understands, and looks at us
def still(t, T, end=.52):   # all of them point past him; over the road, from behind, comes a hat; and the long fingers go to HIS shadow
    u = t / T * end; k = go(u, .22, .62); g = go(u, .34, TAKEN); c = go(u, TAKEN - .04, TAKEN + .14); q = gmap(C0, _hatmap(), -3.2, -7.6 + 4.7 * k, 80) | gmap(C0, fingers(-1.7 + 1.22 * g, 1. + 2.0 * g, round(.05 + .75 * c, 2)), -4., 0., 80) | mine(C0, 0., t=t)
    img = scene(t, C0, q, back=.95); img, b = crowd(img, t, 1., .55); img, mm = self_(img, t, 1.3, 135, dim=.78 - .22 * k, drop=26); return shot(img, t, b | mm, n=430)
@cached
def _hatmap():   # his shadow along the road: feet behind us, hat far in front. 80 px a metre
    m, a, b = S.whistler(2.0, 0., still=1., lean=20., head=8, reach=(70, 120)); return np.array(Image.fromarray(m[::-1].astype(np.uint8) * 255).resize((round(m.shape[1] * .62), round(m.shape[0] * 1.0)), Image.BOX)) > 110
if __name__ == '__main__':   # python3 road.py <out.png> name,name,...  one row a shot
    import time; n = sys.argv[2].split(','); o = []
    for s in n: a = time.time(); o.append(np.hstack([globals()[s](q * 3, 3.) for q in (.02, .3, .5, .65, .8, .97)])); print(s, round((time.time() - a) / 6 * 1000), 'ms')
    Image.fromarray(np.vstack(o)).save(sys.argv[1])
