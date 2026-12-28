# What makes the wide shots deep, and everything seen through Dain's own eyes.
#   depth: z units behind (+) or in front (-) of the fighting line; light: the sun is low on the left, so left edges glow and shadows fall long to the right
from party import *
from cast import _bend
from sets import FL
HOT, HAZE = np.array((255, 214, 140)), np.array((214, 132, 88)); kz = lambda z: 1 / (1 + z / 300)
class View:   # the camera: world (x, height, z) -> screen
    def __init__(v, cx, cy, s): v.cx, v.cy, v.s = float(cx), float(cy), float(s)
    def at(v, q, z=0.): k = kz(z); return 240 + (q[0] - v.cx) * v.s * k, HZ + v.cy * v.s + (GY - HZ) * k - q[1] * v.s * k
def rim(img, m, a=.62):   # one warm line inside the outline, on the sun's side
    i = m & sh(m, 1, 0) & sh(m, -1, 0); r = i & ~sh(i, 1, 1); img[r] = (img[r] * (1 - a) + HOT * a).astype(np.uint8); return img
def cast(img, m, yf, slope=.85, flat=.22):   # the shape itself, laid on the ground towards us
    yf = int(round(yf))
    if not 0 <= yf < H - 1: return img
    h = (YY[yf:] - yf) / flat; sy, sx = (yf - h).astype(int), (XX[yf:] - h * slope).astype(int); k = (sy >= 0) & (sx >= 0) & (sx < W); q = k & m[np.clip(sy, 0, H - 1), np.clip(sx, 0, W - 1)] & (BAYER[yf:] < 1.02 - h / 330); g = img[yf:]; g[q] = (g[q] * np.array((.50, .46, .58))).astype(np.uint8); return img
def lay(img, L, li, yf=None, z=0., glow_=.62):   # a finished figure into the picture: shadow, body, haze if far, rim
    m = seen(L); img = img.copy()
    if yf is not None: img = cast(img, m, yf)
    img = put(img, L, li)
    if z > 0: k = min(.4, z / 420); img[m] = (img[m] * (1 - k) + HAZE * k).astype(np.uint8)
    return rim(img, m, glow_)
def stand(img, V_, who, x, z, d, p, li, air=0.):
    k = kz(z); X, Y = V_.at((x, 0), z)
    if not -110 * V_.s * k < X < W + 110 * V_.s * k: return img
    L = Layer(); fig(L, X, Y, V_.s * k, who, p, d); return lay(img, L, li, Y if air < 20 else None, z)
blink = lambda T, seed=0: (T * .37 + seed * .317) % 1 < .045
def alive(p, T, seed=0, fear=0.):   # nobody is ever a statue: breath, weight from foot to foot; fear 0..1 = leans away, eyes wide
    p = dict(p); b = np.sin(T * 2.6 + seed); p['hip'] = (p['hip'][0], p['hip'][1] - .7 - .6 * b - 4 * fear); p['lean'] = p['lean'] + .9 * np.sin(T * 1.3 + seed * 2) - 13 * fear; p['nh'] = (p['nh'][0] - 2 * fear, p['nh'][1] + .8 * b); p['fh'] = (p['fh'][0] + 6 * fear, p['fh'][1] + .8 * b + 12 * fear); p['eye'] = 2 if fear > .25 else p['eye']; p['blink'] = blink(T, seed)
    if fear > .3: p['mood'] = 'fear'
    return p
def walk(f, who, pace=1.):   # f = steps walked; the foot on the ground does not slide: 50 units of ground for one whole cycle
    def foot(q): q %= 1; return (15 - 30 * q / .6, 0.) if q < .6 else (lambda u: (-15 + 30 * u * u * (3 - 2 * u), 8 * np.sin(np.pi * u)))((q - .6) / .4)
    a, sw = foot(f), np.sin(2 * np.pi * (f + .05)); return P(hip=(0, 45.2 - 1.3 * np.cos(4 * np.pi * (f + .02))), lean=5, head=-1.5 + 1.2 * np.cos(4 * np.pi * f), nf=a, ff=foot(f + .5), nh=(15 + 1.5 * sw, 54 + np.cos(4 * np.pi * f)), fh=(-1 - 12 * sw, 41 + 3 * abs(sw)), ang=dict(aldric=66, voss=92, kaen=90).get(who, 88) + 2 * sw)
STRIDE = 50.
def pack(n, hip, up, sd, w):   # he carries it all: sack, blanket roll, the pot
    T = hip + up * 27; n.paint(n.mask([[T - sd * 5 + up * 8, T - sd * 22 + up * 10, T - sd * 28 - up * 8, T - sd * 24 - up * 26, T - sd * 5 - up * 25]]), 'wood', .46, 9, .3); n.paint(n.limb([T - sd * 24 + up * 14, T - sd * 6 + up * 13], (5.6, 5.6)), 'red', .44, 4); [n.paint(n.limb([T - sd * a + up * 8.5, T - sd * a + up * 19], (1., 1.)), 'wood2', .5, 1) for a in (10, 20)]
    c = T - sd * 27 - up * (18 + 1.5 * w); n.paint(n.mask([Wp.circ(c, 6.5)]), 'metal', .46, 4); n.paint(n.limb([c + up * 6 - sd * 6, c + up * 6 + sd * 6], (1.5, 1.5)), 'metal', .62, 1)
STONES = [(x, z, r) for x, z, r in zip(np.random.default_rng(4).uniform(-420, 620, 34), np.random.default_rng(5).uniform(60, 330, 34), np.random.default_rng(6).uniform(5, 19, 34))]
def boulders(img, V_):   # small rocks lying about, far ones slower: they give the ground its depth
    im = Image.fromarray(img); d = ImageDraw.Draw(im)
    for i, (x, z, r) in enumerate(sorted(STONES, key=lambda q: -q[1])):
        j = np.random.default_rng(i).uniform(.7, 1.1, 7); a = [V_.at((x + r * j[n] * np.cos(np.pi * n / 6), r * .8 * j[n] * np.sin(np.pi * n / 6)), z) for n in range(7)]
        if -40 < a[0][0] < W + 80: k = min(.55, z / 420); c = tuple(int(u) for u in np.array((74, 44, 72)) * (1 - k) + HAZE * k); X, Y = V_.at((x + r * 1.3, 0), z); d.ellipse([X - r * V_.s * 1.2, Y - 1, X + r * V_.s * 1.2, Y + 2], fill=(110, 74, 92)); d.polygon(a, fill=c); d.line(a[3:], fill=tuple(int(u) for u in HOT * .8 + np.array(c) * .2), width=1)
    return np.array(im)
def near_rocks(img, V_, k=2.6, at=None):   # dark shapes right in front of the lens; at = world x of each, else a row of them to walk past
    im = Image.new('L', (W, H)); d = ImageDraw.Draw(im)
    for n, x in enumerate(at if at is not None else [-72 + 172 * n for n in range(-6, 9)]):
        X = 240 + (x - V_.cx) * V_.s * k; w, h = 74 * V_.s, (34 + 13 * (n % 3)) * V_.s
        if -200 < X < W + 200: d.polygon([(X - w, H + 4), (X - w * .7, H - h * .5), (X - w * .2, H - h), (X + w * .3, H - h * .8), (X + w * .8, H - h * .35), (X + w * 1.1, H + 4)], fill=255)
    a = np.asarray(im.filter(ImageFilter.GaussianBlur(3)), np.float32) / 255; img = img.copy(); img[a > .25 + .5 * BAYER] = (30, 16, 34); return img
def motes(img, T, cam=0.):   # warm dust in the last light, not snow
    img = img.copy()
    for i, (x, y, k, f) in enumerate(FL[:60]):
        a, b = int((x * .9 - cam * (.6 + .9 * (i % 3)) + T * (16 + 12 * k) + 6 * np.sin(T * 1.1 + f)) % (W + 40) - 20), int((y - T * 9 * k + 5 * np.sin(T * .9 * k + f)) % H); w = 2 if i % 9 == 0 else 1
        if 0 <= a < W - 2 and 0 <= b < H - 2: g = img[b:b + w, a:a + w]; g[:] = np.maximum(g, (g * .45 + HOT * .55 * (.6 + .4 * np.sin(T * 3 + f))).astype(np.uint8))
    return img
def lines(img, x, y, T, a=1., r0=120, col=(255, 236, 196)):   # speed, towards or away from us
    r = np.random.default_rng(int(T * 15)); im = Image.fromarray(img); d = ImageDraw.Draw(im)
    for q, u, v in r.uniform(0, 1, (int(34 * a), 3)): c, s_ = np.cos(q * 6.283), np.sin(q * 6.283); R0 = r0 + 90 * u; R1 = R0 + 40 + 120 * v; d.line([(x + c * R0 * 1.5, y + s_ * R0), (x + c * R1 * 1.5, y + s_ * R1)], fill=col, width=1 + (v > .7))
    return np.array(im)
def strike(img):   # one drawing in two colours: the blow itself
    g = img.astype(float).mean(2); return np.where((g > 92 + 40 * (BAYER - .5))[..., None], (252, 226, 176), (34, 14, 30)).astype(np.uint8)
def dust(img, V_, T, x, u, seed=1, n=26, wide=230, high=46, z=0., left=False):   # a wave of it, rolling away from x
    r = np.random.default_rng(seed); img = img.copy()
    if not 0 < u < 1: return img
    for a, b, c in r.uniform(0, 1, (n, 3)): e = 1 - (1 - u) ** 2.2; s_ = V_.s * kz(z); X, Y = V_.at((x + (-(a if left else 2 * a - 1)) * wide * e, 3 + (6 + high * b) * e), z); R = (7 + 19 * c) * s_ * (.35 + .9 * e); m = (np.hypot((XX - X) / 1.3, YY - Y) + .30 * R * blobs((H, W), 41, 9, 2) < R) & (BAYER < 1.05 - u * 1.05); img[m] = ((150, 100, 104), (186, 134, 118), (222, 172, 142))[int(c * 2.99)]; img[m & (YY < Y - R * .35)] = (240, 198, 156)
    return img
# ---- the giant, from the front
def fist_(n, b=.46):   # coming at you: four blocks of fingers, the thumb across them
    rock, blob = rocks(n); blob((0, -1), 29, b - .14)
    for i in range(4): x = -26 + 13 * i; rock([(x, 1), (x + 1, 21 - abs(i - 1.5) * 2), (x + 12, 21 - abs(i - 1.5) * 2), (x + 13, 1)], b=b + .08, rd=6); rock([(x + 1, -18 + abs(i - 1.5)), (x, 0), (x + 13, 0), (x + 12, -18 + abs(i - 1.5))], b=b, rd=6)
    rock([(-27, -8), (-12, -13), (12, -12), (17, -19), (8, -26), (-18, -25), (-29, -17)], b=b + .04, rd=6)
def giant_front(L, x, y, s, eye=1., lean=0., fists=((-86, 56), (86, 56)), show=(1, 1), heart=0):
    n = Pen(L, x, y, float(s), 1, (-.5, -.8)); rock, blob = rocks(n)
    for e in (-1, 1): rock([(e * 10, 84), (e * 48, 88), (e * 46, 44), (e * 52, 12), (e * 14, 12), (e * 16, 46)], b=.38, rd=10); rock([(e * 10, 0), (e * 12, 17), (e * 52, 17), (e * 60, 0)], b=.34, rd=8)
    for i, e in enumerate((-1, 1)):
        T, F = np.array((e * 70., 168.)), np.array(fists[i], float); el, F = _bend(T, F, 74, 74, e)
        if show[i]: m = lambda a, z, u, v: (lambda c: rock([a + c * u, a - c * u, z - c * v, z + c * v], b=.38, rd=9))((lambda w: np.array((-w[1], w[0])) / max(1, np.hypot(*w)))(z - a)); m(T, el, 14, 11); m(el, F, 12, 17); blob(el, 14, .36); blob(F, 27, .46, 8)
    rock([(-40, 76), (-70, 128), (-76, 178), (-34, 196), (34, 196), (76, 178), (70, 128), (40, 76)], b=.40, rd=26); r = np.random.default_rng(3)
    for i in range(14): a = np.array((r.uniform(-54, 54), r.uniform(88, 184))); b = a + r.uniform(-14, 14, 2); c = b + r.uniform(-11, 11, 2); L.put(n.limb([a, b, c], (.9, .8, .4)), 'coat', .2)
    n.paint(n.mask([[(-78, 178), (-34, 199), (34, 199), (78, 178), (60, 166), (30, 178), (4, 168), (-26, 180), (-52, 165)]]), 'leaf', .36, 5, .3); [blob((e * 72, 170), 25, .42) for e in (-1, 1)]
    core(n, (0, 134), 16, heart); sapling(n, (58, 188)); [vine(n, a, l, 0, i) for i, (a, l) in enumerate((((-64, 128), 44), ((66, 126), 52), ((-34, 80), 30), ((30, 80), 24), ((-84, 158), 40)))]
    h = np.array((0., 208. - lean)); blob(h, 27, .45, 8); rock([h + (-27, 8), h + (-25, 17), h + (25, 17), h + (27, 8)], b=.36, rd=4); L.put(n.limb([h + (-15, -1), h + (15, -1)], (5, 5)), 'void', .2)
    if eye: L.put(n.limb([h + (-7 * eye, -1), h + (7 * eye, -1)], (3.4 * eye, 3.4 * eye)), 'red', .72, .85); L.put(n.limb([h + (-2.5, -1), h + (2.5, -1)], (1.8 * eye, 1.8 * eye)), 'glow', .95, .95)
    if s > .3: outline(L)
    return n.at(h + (0, -1))
# ---- his own hands
def reach_(L, x, y, k, spread=1., tilt=0.):   # arm from below, open hand, back of it to us
    n = Pen(L, x, y, float(k), 1, (-.2, -1.)); R = lambda a, r: A(90 + tilt + a) * r; w = np.array((0., 0.)); n.paint(n.limb([R(180, 130) + (34, 0), R(180, 60) + (14, 0), R(180, 14)], (31, 25, 19)), 'jean', .52, 14, .3); n.paint(n.limb([R(150, 19), R(180, 15), R(210, 19)], (4.5, 4.5, 4.5)), 'wood2', .60, 3)
    n.paint(n.limb([R(180, 12), w], (10, 11)), 'skin', .58, 7); fin = ((-27, 47, 4.6), (-10, 56, 5.1), (6, 58, 5.2), (21, 52, 4.8))
    for a, l, r in fin: a *= .55 + .55 * spread; b = R(a * .9, 26); n.paint(n.limb([b, b + R(a, l * .30), b + R(a * 1.05, l * .55), b + R(a * 1.12, l * .75)], (r + .8, r, r - .5, r - 1.3)), 'skin', .66, 4, .26); q = b + R(a * 1.1, l * .74); L.put(n.limb([q - R(a, 2.5), q + R(a, 1.)], (2.2, 2.)), 'skin', .88)
    n.paint(n.limb([R(62, 9), R(66, 24), R(52, 39), R(46, 50)], (8, 6.6, 5.4, 4.2)), 'skin', .64, 5, .26); n.paint(n.mask([[R(118, 12), R(64, 15), R(36, 29), R(10, 32), R(-16, 31), R(-34, 26), R(-90, 12), R(180, 9)]]), 'skin', .64, 11, .26); [L.add(n.limb([R(a * .8, 14), R(a * .9, 25)], (.6, 1.1)), -.10) for a, _, _ in fin]
def shield_in(L, x, y, k):   # the back of his own shield: planks, two straps, his arm through them, the other palm against the wood
    n = Pen(L, x, y, float(k), 1, (-.4, -.8)); d = n.mask([Wp.circ((0, 0), 100, k=60)]); r = np.random.default_rng(12); n.paint(d, 'wood', .40, 20, .18)
    for i in range(-4, 5): x_ = i * 23.; q = n.mask([[(x_ - 11, -110), (x_ + 11, -110), (x_ + 11, 110), (x_ - 11, 110)]]) & d; L.add(q, float(r.uniform(-.06, .06))); L.put(n.limb([(x_ + 11.5, -100), (x_ + 11.5, 100)], (.8, .8)) & d, 'wood', .14); [L.add(n.limb([(x_ + a, b), (x_ + a + 1.5, b + c)], (.4, .4)) & d, -.09) for a, b, c in zip(r.uniform(-9, 9, 5), r.uniform(-90, 60, 5), r.uniform(14, 40, 5))]
    e = d & ~n.mask([Wp.circ((0, 0), 90, k=60)]); n.paint(e, 'metal', .50, 5, .3)
    for a in range(0, 360, 30): n.paint(n.mask([Wp.circ(A(a) * 95, 2.3, k=8)]), 'metal', .72, 2)
    n.paint(n.limb([(-86, 40), (86, 40)], (6, 6)) & d, 'wood', .30, 3); n.paint(n.limb([(-34, -40), (-34, 34)], (4.5, 4.5)), 'wood2', .42, 3)   # cross bar, grip
    n.paint(n.limb([(150, -122), (84, -52), (8, -14)], (36, 29, 22)), 'jean', .50, 14, .3); n.paint(n.limb([(16, -32), (3, 7)], (4.5, 4.5)), 'wood2', .60, 3); n.paint(n.limb([(4, -12), (-22, -4)], (13, 14)), 'skin', .58, 8); n.paint(n.limb([(58, -76), (36, 4)], (6.5, 6.5)), 'wood2', .40, 3)
    n.paint(n.mask([[(-14, 16), (-32, 20), (-43, 10), (-42, -20), (-22, -20), (-10, -8)]]), 'skin', .64, 8)
    for i in range(4): y_ = 15 - 10.5 * i; n.paint(n.limb([(-24, y_), (-41, y_ + 1), (-46, y_ - 2)], (5.6, 5.4, 4.4)), 'skin', .68 - .02 * i, 3.5, .28)
    n.paint(n.limb([(-20, 20), (-34, 26), (-44, 24)], (5.6, 5, 4)), 'skin', .72, 3.5)
if __name__ == '__main__':   # python3 staging.py out.png
    a = np.full((H, W, 3), (150, 96, 88), np.uint8); L = Layer(); giant_front(L, 130, 262, .95); b = Layer(); fist_(Pen(b, 360, 130, 2.6, 1, (-.5, -.8))); a = lay(lay(a, L, 1., 262), b, 1.); c = np.full((H, W, 3), (150, 96, 88), np.uint8); L = Layer(); shield_in(L, 150, 130, 1.15); c = put(c, L); L = Layer(); reach_(L, 370, 180, 1.5); c = put(c, L)
    d = np.full((H, W, 3), (150, 96, 88), np.uint8); V_ = View(0, 0, 1.); 
    for i, w_ in enumerate(('kaen', 'mirelle', 'voss', 'seris', 'aldric')): d = stand(d, V_, w_, -180 + 90 * i, 0, 1, dict(walk(i / 5, w_), **{**KIT[w_], **(dict(behind=pack) if w_ == 'kaen' else {})}, wind=.3), 1.)
    Image.fromarray(np.vstack([np.hstack([a, c]), np.hstack([d, d * 0])])).resize((1440, 810), 0).save(sys.argv[1])
