# Our own character sheets, painted by code in the style of the director's references (28 Dec 2026: "copy the exact style but make them your own character"). Nothing here is cut from those pictures; what was learned from them is written down here.
#   Style: a person is about 200 px tall on the sheet and is shown smaller, so every piece is richer than its size. Muted colours. One main tone, one soft lighter patch up left, a darker rim low right. Thin lines in a dark shade of the piece's own colour, never black.
#   Small quiet eyes. Big hands, big boots, a big head. Folds are short strokes that start at a joint. Gold or tan piping on every hem.   python3 paint.py out.png = all pieces
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf
hx = lambda s: np.array([[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in s.split()], float)
COL = dict(   # line, dark, shade, main, lit, highlight
 blue='171b33 28365a 3a5078 506c94 6e8aac 9cb4c8', navy='14152a 1f2440 2a3252 384268 4c5a80 7482a0', red='2c0f1a 561c26 7e2a30 a03c38 bc5c4c d88c70', hair='0f1022 191c36 252b4e 36406a 4c5a88 7484ac', skin='4a2424 9a5a44 cf8f6c edb88c f8cfa2 ffe6c4', tan='33211c 6a4a38 957052 b8936c d2b48c ecd8b4',
 leather='2c1a1a 4a2e28 6a4434 866044 a47e58 c6a47c', gold='3c2618 7a5026 ae7c34 d6a848 efcd74 fff0b4', steel='1e2230 485064 78828f a4aeb6 ccd4d6 f2f6f4', blond='4a2f1c 8a5a2c b98440 dcae5c f0cc82 fdeab4', plum='201a38 382a58 4e3c74 66508e 826ca6 a894c2', wine='2a0f22 521a34 7a2840 a03e4c c05e5c dc8e7c', copper='38161a 74281e a84420 cc6428 e48a44 f6ba78',
 green='18241e 28402e 3e5a3c 58744a 78905e a2b484', moss='1a2414 304420 4a662c 66843c 86a04e b0c274', fur='242834 4c5668 76828e a0acb2 c6d0d0 eaf0ea', white='34364c 6c7490 9aa4b8 c6ccd4 e4e6e2 fbf8ee', sky='16243e 294468 3f6892 5c8cb4 88b2cc bcd8e2', wood='2a1a18 4a3026 6a4632 8a6242 a88058 caa67c', brown='2a1c1c 48322c 64483a 80604a 9c7c5e bc9e7c',
 stone='241f1c 46443a 66634f 85816a a29c80 c2bb9a', dstone='201c1a 38362f 504d40 66634f 7c7862 948f74', lava='4a1c10 8c3c14 c86a1c f0a034 ffcc5c fff2b0', iron='141c28 24344a 34506a 4c7084 7098a0 a4c4c0', pants='15162a 22253c 31354f 434962 585f76 767e90', ember='6a2010 b04814 e88420 ffb83c ffe07c fffbd4', nut='2c1c18 4a3226 6a4a34 8a6646 aa865e ccac82')
COL = {k: hx(v) for k, v in COL.items()}
A = lambda a: np.array((np.cos(np.radians(a)), np.sin(np.radians(a))))
def cr(P, m=6, closed=True):   # Catmull-Rom: a soft curve through the points
    P = np.array(P, float); n = len(P); t = np.linspace(0, 1, m, endpoint=False)[:, None]; o = []
    for i in range(n if closed else n - 1): a, b, c, d = (P[j % n] if closed else P[min(max(j, 0), n - 1)] for j in (i - 1, i, i + 1, i + 2)); o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(o if closed else o + [P[-1:]])
_n = gf(np.random.default_rng(5).normal(size=(400, 400)), 5, mode='wrap'); NOISE = _n / _n.std()
class Art:   # a little sheet of its own; y runs down, the origin is where you put it
    S = 4
    def __init__(s, x0, y0, x1, y1, seed=0): s.x, s.y, s.w, s.h = x0, y0, int(x1 - x0), int(y1 - y0); s.rgb = np.zeros((s.h, s.w, 3)); s.al = np.zeros((s.h, s.w)); s.last = None; s.e = np.zeros((s.h, s.w)); s.r = np.random.default_rng(seed); s.nz = np.roll(NOISE, (seed * 37, seed * 91), (0, 1))[:s.h, :s.w]
    def mask(s, f): im = Image.new('L', (s.w * s.S, s.h * s.S)); f(ImageDraw.Draw(im), lambda q: [((a - s.x) * s.S, (b - s.y) * s.S) for a, b in q]); return np.asarray(im.resize((s.w, s.h), Image.BOX)) / 255.
    def poly(s, P, m=6): P = cr(P, m) if m else P; return s.mask(lambda d, t: d.polygon(t(P), fill=255))
    def limb(s, P, r):   # a tapering tube
        P = np.array(P, float)
        def f(d, t):
            for i in range(len(P) - 1):
                for u in np.linspace(0, 1, 6 + int(np.hypot(*(P[i + 1] - P[i])) * 1.6)): c = P[i] * (1 - u) + P[i + 1] * u; q = r[i] * (1 - u) + r[i + 1] * u; d.ellipse([*t([c - q])[0], *t([c + q])[0]], fill=255)
        return s.mask(f)
    def paint(s, k, c, b=3., r=7., line=1., amp=1., clip=None, nz=.30, lit=(-.55, -.8), glow=0):   # one piece: k = coverage 0..1, b = tone (0 line .. 5 highlight)
        if clip is not None: k = np.minimum(k, clip)
        C = COL[c]; q = k > .5
        if line: o = np.clip(gf((edt(~q) <= 1.3 * line).astype(float), .35), 0, 1) * (1 if clip is None else clip); s._mix(C[0], o); s.al = np.maximum(s.al, o)
        D = edt(q); h = np.sqrt(np.clip(1 - (1 - np.minimum(D / r, 1)) ** 2, 0, 1)) * r; h = gf(h, 1.1); gy, gx = np.gradient(h); l = -(gx * lit[0] * -1 + gy * lit[1] * -1) * -1; l = np.clip(l, -1.3, 1.3)
        Y, X = np.mgrid[:s.h, :s.w]; ys, xs = np.nonzero(q)
        if not len(xs): return k
        cx, cy, sx, sy = xs.mean() - .22 * np.ptp(xs), ys.mean() - .20 * np.ptp(ys), max(3, .30 * np.ptp(xs)), max(3, .30 * np.ptp(ys)); patch = 1 / (1 + np.exp((np.hypot((X - cx) / sx, (Y - cy) / sy) + .22 * s.nz - 1) * 7))
        t = b + amp * (.85 * l * (l < 0) + .55 * l * (l > 0) + .72 * patch - .25) + nz * .5 * s.nz * amp; f = np.floor(t); u = t - f; t = f + np.clip((u - .32) / .36, 0, 1); t = np.where(q & (D < 1.6), t - .55 * (line > 0), t); s._mix(s.tone(C, t), k); s.al = np.maximum(s.al, k); s.last = k; s.e = np.where(k > .5, glow, s.e); return k
    def tone(s, C, t): t = np.clip(t, .6, 5); i = np.minimum(t.astype(int), 4); u = (t - i)[..., None]; return C[i] * (1 - u) + C[i + 1] * u
    def _mix(s, c, a): s.rgb = s.rgb * (1 - a[..., None]) + c * a[..., None]
    def ink(s, k, c, t, a=1., clip=None, glow=None):   # a flat stroke on what is there
        k = np.minimum(k, s.al if clip is None else clip) * a; s._mix(s.tone(COL[c], np.full((s.h, s.w), float(t))), k); s.e = s.e if glow is None else np.where(k > .5, glow, s.e)
    def fold(s, P, c, t=1., w=1., clip=None): n = len(P); s.ink(s.limb(P, [w * (1 - .75 * i / (n - 1)) for i in range(n)]), c, t, .9, s.last if clip is None else clip)
    def hem(s, k, c, w=2.6, b=3.4, up=0):   # piping along the lower (or upper) edge of a piece
        q = k > .5; m = q & ~np.roll(q, -int(np.ceil(w + 1)) if not up else int(np.ceil(w + 1)), 0); m2 = gf(m.astype(float), .4); s.ink(m2, c, b, 1., k); e = m & ~np.roll(m, -1 if up else 1, 0); s.ink(np.roll(e, 1 if up else -1, 0) * 1., c, 0, .75, k)
def shade_over(s, k, a=.35): s.rgb *= 1 - a * np.minimum(k, s.al)[..., None]
def boots(c, top, b=3., cap=None):   # chunky, with a turned-down top; heel at x -7, toe at +13, sole y 0, ankle y -24
    s = Art(-14, -34, 20, 4, 3); k = s.paint(s.poly([(-7, -24), (7, -24), (6.6, -12), (12, -8), (16, -3), (15.4, .4), (-7.4, .4), (-8, -8)], 4), c, b, 7); s.paint(s.mask(lambda d, t: d.polygon(t([(-8, -1.8), (16, -1.8), (15.6, 1), (-7.8, 1)]), fill=255)), c, 1.4, 2, 0, .2); s.fold([(6, -12), (1, -10), (-3, -11)], c, 1.2, 1., k); s.fold([(5, -17), (0, -16)], c, 1.4, .8, k); s.paint(s.poly([(-9, -30), (8.6, -30), (9, -22), (0, -20.6), (-9, -22)], 3), top, 3.2, 4)
    if cap: s.paint(s.poly([(7, -9.6), (12.4, -8), (16, -3), (15.4, .4), (5.6, .4), (5, -5)], 4), cap, 3.4, 5)
    return s
def leg(c, b=2.6): s = Art(-12, -6, 12, 34); s.paint(s.limb([(0, 0), (0, 14), (0, 28)], (9, 8, 7)), c, b, 8); s.fold([(5, 6), (0, 9), (-3, 8)], c, 1., 1.); s.fold([(-5, 17), (0, 19)], c, 1., .9); return s
def upper(c, b=3., w=8.5): s = Art(-14, -14, 44, 14, 5); s.paint(s.poly([(-8, -w), (6, -w - .6), (22, -w + 1.4), (35, -w + 1.4), (37, 0), (35, w - 1), (18, w), (-4, w + .5), (-10, 2)], 4), c, b, 9); s.fold([(33, 5), (24, 3), (18, 5)], c, 1.2, 1.1); s.fold([(34, -3), (27, -1)], c, 1.4, .8); s.fold([(-2, 6), (6, 4)], c, 1.4, .9); return s
def hand(s, x, y, c='skin', z=1.):   # a closed fist seen from the thumb side
    k = s.paint(s.poly([(x - 7 * z, y - 6 * z), (x + 3 * z, y - 7.4 * z), (x + 8 * z, y - 4 * z), (x + 8.4 * z, y + 3 * z), (x + 4 * z, y + 7 * z), (x - 6 * z, y + 6 * z)], 4), c, 3.4, 6); s.fold([(x + 8 * z, y - 1), (x + 2 * z, y - .4)], c, 1.2, .9, k); s.fold([(x + 7.6 * z, y + 3), (x + 2.6 * z, y + 3)], c, 1.2, .8, k); s.fold([(x - 1, y - 5 * z), (x + 3 * z, y - 2.4 * z), (x + 2 * z, y + 1)], c, 1.4, .9, k)
def lower(c, trim=None, b=3., flare=0., skin='skin', cuff=None, glove=None):   # elbow at 0, wrist at 26, knuckles at 36
    s = Art(-12, -18, 50, 26, 7); hand(s, 35, 0, glove or skin)
    if flare: k = s.paint(s.poly([(-7, -8), (10, -8.4), (28, -9), (31, 0), (30, 9 + flare), (22, 11 + flare), (8, 9.6), (-7, 8)], 4), c, b, 9); s.ink(s.poly([(28, -8.4), (31, 0), (30, 8 + flare), (26.4, 8 + flare), (27.6, 0), (25, -8.4)], 4), trim, 3.4, 1, k); s.fold([(3, 6), (12, 4), (20, 8)], c, 1.2, 1.1, k)
    else:
        k = s.paint(s.poly([(-7, -8), (12, -8), (28, -6.6), (29, 0), (28, 6.8), (12, 8), (-7, 8), (-9, 0)], 4), c, b, 8); s.fold([(-4, 4), (4, 2), (10, 4)], c, 1.2, 1., k)
        if cuff: k = s.paint(s.poly([(8, -8.6), (28, -7.4), (29.4, 0), (28, 7.6), (8, 8.8), (7, 0)], 3), cuff[0], cuff[1], 7); [s.ink(s.limb([(a, -8), (a + 3, 8)], (.8, .8)), cuff[2], cuff[3], .9, k) for a in cuff[4]]
        elif trim: s.ink(s.limb([(26.6, -7), (27.6, 0), (26.6, 7)], (1.6, 1.6, 1.6)), trim, 3.4, 1, k)
    return s
def coat(c, trim, b=3., w=17, h=60, wide=31, inside='pants', gap=1.):   # hangs from the belt (y 0), open in front (x +4), hem at y h
    s = Art(-40, -6, 44, h + 8, 11); s.paint(s.poly([(-w * .5, 4), (w * .8, 4), (wide * .7, h - 6), (4, h - 3), (-wide * .6, h - 6)], 3), inside, 1.7, 14)
    f = s.poly([(2, -3), (w + 1, -3), (w + 5, h * .4), (wide, h - 7), (wide - 8, h - 1), (15 * gap, h - .5), (9 * gap, h * .5)], 3); s.paint(f, c, b - .15, 14); s.fold([(w, 4), (w + 1, h * .4), (wide - 9, h * .75)], c, 1.4, 1.3, f); s.hem(f, trim)
    g = s.poly([(-w - 1, -3), (4, -3), (2, h * .4), (-3 * gap, h + 1), (-16, h), (-wide, h - 7), (-w - 7, h * .4)], 3); s.paint(g, c, b + .1, 15); s.fold([(-w + 3, 3), (-w - 1, h * .4), (-wide + 9, h * .8)], c, 1.5, 1.3, g); s.fold([(-5, 5), (-7, h * .35), (-10, h * .6)], c, 1.7, 1.1, g); s.hem(g, trim)
    for P, k in (([(3, -2), (1.6, h * .4), (-3.4 * gap, h)], g), ([(3.4, -2), (9.4 * gap, h * .5), (15.4 * gap, h)], f)): s.ink(s.limb(P, (1.5, 1.6, 1.7)), trim, 3.5, 1, k)
    return s
def chest(c, trim, b=3., w=17, h=48, belt='leather', buckle='gold', placket=1):   # belt at y 0, neck at y -h
    s = Art(-28, -h - 6, 28, 8, 13); k = s.paint(s.poly([(-9, -h), (9, -h), (w, -h + 7), (w + 1.4, -h * .5), (w - 1, 2), (-w + 1, 2), (-w - 1.6, -h * .5), (-w, -h + 7)], 4), c, b, 12)
    if placket: s.ink(s.limb([(5, -h), (4.4, -h * .5), (3.4, 0)], (1.5, 1.5, 1.5)), trim, 3.4, 1, k); s.fold([(8, -h * .5), (7, -6)], c, 1.6, 1., k)
    s.fold([(-w + 4, -7), (-w + 9, -14), (-w + 8, -22)], c, 1.6, 1.2, k); s.fold([(w - 3, -8), (w - 7, -14)], c, 1.6, 1.1, k)
    if belt: s.paint(s.poly([(-w, -5.4), (w, -5.4), (w, 1.4), (0, 2.4), (-w, 1.4)], 2), belt, 3, 3); s.paint(s.poly([(.4, -6.4), (8, -6.4), (8, 2.6), (.4, 2.6)], 0), buckle, 3.6, 2.4); s.ink(s.mask(lambda d, t: d.rectangle([*t([(3, -3.6)])[0], *t([(5.6, 0)])[0]], fill=255)), belt, 1.2)
    return s
def strap(s, a, b, h): k = s.al.copy(); s.paint(s.limb([a, b], (2.1, 2.1)), 'leather', 3.2, 2, .8, clip=k)
def pouch(c='leather', mark=None):
    s = Art(-16, -6, 16, 30, 17); s.paint(s.poly([(-11, 2), (10, 1), (12, 14), (9, 24), (-9, 25), (-12.6, 14)], 4), c, 2.7, 9); k = s.paint(s.poly([(-12, 0), (11, -1), (12, 9), (0, 14.6), (-12.6, 10)], 4), c, 3.4, 6); s.paint(s.limb([(0, 12), (0, 12.4)], (2.2, 2.2)), 'gold', 3.8, 2, .8)
    if mark: s.ink(s.limb([(-5, 4), (3, 4)], (1.2, 1.2)) + s.limb([(-1, .4), (-1, 8)], (1.2, 1.2)), mark, 5, 1, k)
    return s
def cloak(c, lining, trim, b=2.8, l=104, spots=None):   # shoulder at 0,0: hangs down and back; laid along y so the skeleton can bend it. Rows of (outer, inner): see CLOAK
    s = Art(-58, -8, 30, l + 8, 19); k = s.paint(s.poly([(-10, -4), (16, -4), (22, l * .4), (24, l - 6), (10, l - 2), (-6, l - 6), (-20, l + 1), (-40, l - 6), (-34, l * .55), (-20, l * .2)], 5), lining, 1.9, 16); g = s.paint(s.poly([(-10, -5), (4, -5), (-4, l * .3), (-14, l * .6), (-19, l + 2), (-32, l - 2), (-47, l - 3), (-38, l * .55), (-24, l * .22)], 5), c, b, 13)
    [s.fold([(a, 10), (a - 9, l * .45), (a - 16, l * .85)], c, 1.4, 1.5, g) for a in (-5, -11)]; s.hem(g, trim); s.hem(np.clip(k - g, 0, 1), trim, 2, 2.6)
    if spots: [s.ink(s.limb([p, p], (z, z)), spots, 5, 1, np.maximum(k, g)) for p, z in (((-24, 48), .9), ((-33, 78), 1.3), ((-18, 66), .8), ((8, 60), .8), ((-5, 84), 1.2), ((14, 82), 1.), ((-28, 92), .8))]
    return s
CLOAK = lambda l: [((-14, -8), (18, -8)), ((-30, l * .25), (24, l * .25)), ((-42, l * .5), (28, l * .5)), ((-50, l * .75), (29, l * .75)), ((-55, l + 7), (29, l + 7))]
# ---- heads: neck at 0,0, crown up. The face looks three quarters to the right
def face(s, mood='calm', eye='hair', brow='hair', skin='skin', y=0, blush=1, long=0):   # eyes are two short dark strokes: that is where the quiet comes from
    k = s.paint(s.poly([(-13, -30 + y), (-13.4, -16 + y), (-9, -6 + y), (1, -1.4 + y), (9.6, -3 + y), (14.4, -10 + y), (15.4, -20 + y), (14, -32 + y), (0, -38 + y)], 5), skin, 3.5, 11, 1., .55); s.ink(s.poly([(-14, -36 + y), (16, -36 + y), (15.6, -25.6 + y), (0, -24.4 + y), (-14, -26 + y)], 3), skin, 2.3, .55, k)
    ey = -18.4 + y; sq = lambda x0, y0, x1, y1: s.mask(lambda d, t: d.rectangle([*t([(x0, y0)])[0], *t([(x1, y1)])[0]], fill=255)); d = dict(calm=0, cold=.7, smile=0, angry=1.9, shout=1.9, fear=-1.6, pain=1.2, aim=1.2).get(mood, 0); H_ = dict(cold=4.6, angry=4.4, shout=4.6, aim=4.2, fear=6.6).get(mood, 5.6)
    for x, w, i in ((.4, 3.5, 0), (10.2, 3., 1)):
        if mood in ('pain', 'shut'): s.ink(s.limb([(x - 1, ey + 2), (x + 1.4, ey + 3.4), (x + w + .6, ey + 2.2)], (.9, 1., .9)), 'hair', 0, 1, k)
        else: s.ink(sq(x - .6, ey - .6, x + w + .4, ey + H_ + .4), skin, 4.6, .8, k); s.ink(sq(x + .3, ey, x + w, ey + H_), eye, 1.4, 1, k); s.ink(sq(x + .3, ey, x + w, ey + 2.1), eye, 0, 1, k); s.ink(sq(x + .7, ey + .9, x + 1.8, ey + 2.1), 'white', 5, 1, k)
        a, b = (x - 2.4, ey - 4.4 - d * .5), (x + w + 1.6, ey - 4.6 + d); a, b = (a, b) if i == 0 else ((a[0] + .6, ey - 4.4 + d), (b[0] - .6, ey - 4.4 - d * .4)); s.ink(s.limb([a, b], (1.25, 1.)), brow, .8, 1, k)
    s.ink(s.limb([(9, ey + 6), (9.6, ey + 7.6)], (.9, .9)), skin, 1.8, .8, k); m = ey + 11.6
    if mood == 'shout': s.ink(s.poly([(3, m - 1.4), (10, m - 1.6), (9.4, m + 2.8), (4.4, m + 3)], 3), 'wine', .8, 1, k); s.ink(s.limb([(4.4, m - .8), (8.8, m - .9)], (.7, .7)), 'white', 4.6, 1, k)
    else: s.ink(s.limb(dict(smile=[(3, m - 1), (6, m + .5), (10, m - 1.4)], fear=[(4.4, m + .8), (6.6, m), (9, m + .8)], pain=[(3.6, m), (6.6, m - .6), (9.6, m)]).get(mood, [(4, m), (6.6, m + .1), (9, m)]), (.7, .9, .7)), skin, .9, .9, k)
    if blush: s.ink(gf(s.limb([(-3, ey + 9)], (3, 3)) if 0 else s.limb([(-3, ey + 8.6), (-1, ey + 8.6)], (2.4, 2.4)), 1.), 'red', 4, .22, k)
    return k
def ear(s, x=-11, y=-15, skin='skin'): s.paint(s.poly([(x - 3, y - 5), (x + 2, y - 6), (x + 3, y + 1), (x, y + 6), (x - 3, y + 3)], 3), skin, 3.2, 4); s.fold([(x, y - 3), (x + .6, y + 2)], skin, 1.4, .9)
def neck(s, skin='skin'): s.paint(s.limb([(0, 6), (1, -6)], (7, 6.4)), skin, 2., 6)
def head_dain(mood):
    s = Art(-26, -78, 26, 12, 23); neck(s); s.paint(s.poly([(-14, -36), (-16.6, -22), (-14, -9), (-8, -7), (2, -20), (6, -44), (-6, -46)], 4), 'hair', 1.6, 9); face(s, mood, 'gold' if mood in ('angry', 'shout') else 'leather'); ear(s); o = s.al.copy()
    k = s.paint(s.poly([(16.4, -25), (13.6, -25.6), (11.8, -31), (8.6, -23.6), (5.6, -31), (.8, -22.4), (-3, -30), (-6.6, -21), (-8.6, -16), (-10, -7), (-13.4, -13), (-16.6, -22), (-16.4, -36), (-8, -45.4), (4, -47), (13.4, -42), (17.6, -33)], 4), 'hair', 2.4, 10); [s.fold(P, 'hair', t, w, k) for P, t, w in (([(-9, -41), (-2, -44), (6, -43)], 4.4, 1.5), ([(9, -40), (13, -35)], 4.2, 1.2), ([(-4, -40), (-4, -32)], .8, 1.), ([(5, -41), (7, -33)], .8, 1.), ([(-12, -34), (-12, -22)], 4., 1.), ([(-8, -36), (-9.4, -24)], .8, 1.))]
    s.paint(s.poly([(-9, -44), (-12, -53), (-8, -61), (0, -61.6), (4, -54), (1, -45)], 4), 'hair', 2.4, 7); s.fold([(-8, -56), (-4, -58.6), (0, -57)], 'hair', 4.4, 1.3); s.paint(s.limb([(-9.6, -45.6), (2, -46.4)], (2.4, 2.4)), 'red', 3.2, 2.4); s.paint(s.limb([(-9, -46), (-15, -50), (-21, -48)], (1.6, 2.4, 1.6)), 'red', 2.8, 2.4); s.paint(s.limb([(-9, -46), (-14, -55), (-19, -58)], (1.4, 2., 1.2)), 'red', 3.3, 2.); return s
def head_aldric(mood):   # an open helmet with a rising sun on the brow; swept blond hair, a plume like a flame
    s = Art(-46, -88, 30, 12, 29); neck(s)
    p = s.paint(s.poly([(0, -52), (-6, -66), (-18, -74), (-30, -70), (-38, -58), (-42, -44), (-38, -40), (-33, -48), (-25, -54), (-16, -53), (-8, -48)], 5), 'red', 3., 8); [s.fold(P, 'red', t, 1.3, p) for P, t in (([(-4, -58), (-16, -66), (-28, -62)], 4.4), ([(-6, -53), (-18, -59), (-30, -53)], 1.3), ([(-26, -66), (-34, -56), (-39, -46)], 1.6))]
    s.paint(s.poly([(-12, -30), (-17, -18), (-20, -6), (-14, -2), (-7, -8), (-6, -24)], 4), 'blond', 2.2, 6); face(s, mood, 'sky', 'blond', y=0)
    b = s.paint(s.poly([(14.4, -27), (10, -28), (7, -23), (3, -28), (-1, -22), (-5, -28), (-9, -20), (-13, -26), (-10, -38), (12, -38)], 4), 'blond', 3.3, 6); s.fold([(4, -34), (1, -27)], 'blond', 1.6, 1., b); s.fold([(-4, -34), (-7, -26)], 'blond', 1.6, 1., b)
    h = s.paint(s.poly([(18, -30), (17, -40), (9, -49), (-3, -51), (-14, -45), (-19, -33), (-18.6, -14), (-13, -3), (-9, -5), (-10.6, -16), (-9.6, -29), (0, -33.6), (11, -33)], 4), 'steel', 3., 10); s.fold([(-14, -36), (-14, -20)], 'steel', 1.6, 1.1, h); s.ink(gf(s.limb([(-8, -44), (-2, -46)], (3, 2.4)), .7), 'steel', 5, .9, h)
    s.ink(s.limb([(17.6, -31), (10.6, -33.6), (0, -34), (-9.6, -29.6), (-11, -16), (-10, -5.4)], (1.8,) * 6), 'gold', 3.6, 1, h); [s.paint(s.poly([(5 + a - 2.2, -35), (5 + a * 1.5, -35 - l), (5 + a + 2.2, -35)], 0), 'gold', 3.8, 2.4, .8) for a, l in ((-9, 8), (9, 8), (-4.6, 12), (4.8, 12), (0, 15))]; s.paint(s.limb([(5, -35.6), (5.4, -35.6)], (4.4, 4.4)), 'gold', 3.8, 4); s.paint(s.limb([(5, -35.6), (5.2, -35.6)], (1.9, 1.9)), 'red', 3.6, 2, .6); s.paint(s.limb([(-15.4, -21), (-15, -21)], (3, 3)), 'gold', 3.4, 3, .8); return s
def head_seris(mood):
    s = Art(-46, -98, 46, 22, 31); k = s.paint(s.limb([(-10, -14), (-17, -2), (-16, 12), (-12, 19)], (7, 7, 5.4, 2)), 'copper', 2.6, 6); [s.fold([(-16 + a, -10), (-19 + a, 0), (-15 + a, 12)], 'copper', t, 1.1, k) for a, t in ((-1, 4.2), (4, 1.2))]; s.paint(s.limb([(-20, 8), (-11, 9)], (1.8, 1.8)), 'gold', 3.6, 2); neck(s); face(s, mood, 'green', 'copper'); ear(s)
    h = s.paint(s.poly([(15.8, -26), (12.6, -27), (10, -21.4), (6, -29), (1, -21), (-3, -28), (-6.4, -18), (-8, -6), (-13, -4), (-15.6, -18), (-14, -34), (14, -34)], 4), 'copper', 3.1, 6); s.fold([(-10, -30), (-12, -12)], 'copper', 1.4, 1.1, h); s.fold([(4, -31), (2, -25)], 'copper', 1.6, 1., h)
    s.paint(s.poly([(-40, -20), (-24, -27), (0, -31), (24, -30), (41, -24), (24, -23), (8, -25), (-8, -23), (-24, -18), (-36, -15)], 5), 'plum', 1.4, 6)
    c = s.paint(s.poly([(-19, -32), (-17, -48), (-13, -64), (-9, -76), (-16, -82), (-27, -80), (-33, -72), (-32, -84), (-20, -93), (-4, -92), (6, -80), (12, -62), (18, -46), (21, -33), (0, -30)], 5), 'plum', 3., 14); [s.fold(P, 'plum', t, w, c) for P, t, w in (([(-10, -72), (-3, -70), (3, -74)], 1.3, 1.5), ([(-13, -58), (-4, -55), (0, -58)], 1.4, 1.3), ([(-22, -88), (-12, -86), (-8, -79)], 1.4, 1.3), ([(-3, -84), (2, -72)], 4.4, 1.6))]
    s.paint(s.poly([(-20, -34), (-18.4, -43), (0, -46), (18, -43.6), (21, -34.6), (0, -38)], 4), 'wine', 3., 4); s.paint(s.poly([(5, -45.6), (13, -45), (13.6, -36), (5.6, -36.6)], 0), 'gold', 3.6, 3)
    b = s.paint(s.poly([(-43, -20), (-28, -30), (-12, -36), (6, -37.6), (24, -35), (43, -26), (44, -23.6), (26, -29), (8, -30.6), (-8, -28.6), (-26, -23), (-38, -16.6)], 5), 'plum', 3.4, 5); s.hem(b, 'gold', 1.4, 3.2); e = s.paint(s.poly([(-33, -73), (-30, -67), (-33, -60), (-36.4, -67)], 4), 'ember', 3.8, 4, .8, glow=.8); return s
def head_voss(mood):
    s = Art(-38, -72, 28, 14, 37); neck(s); s.paint(s.poly([(13, -36), (17.4, -22), (12, -6), (0, 2), (-14, 0), (-18, -20), (-10, -44), (4, -48)], 4), 'green', 1., 12); face(s, mood, 'gold', 'nut'); s.ink(s.limb([(-2, -9.4), (2.4, -5.6)], (.8, .6)), 'skin', 5, .8); h = s.paint(s.poly([(15.4, -27), (11.6, -28), (7.4, -22.4), (4, -29.6), (-1.4, -21), (-6.6, -27), (-9.4, -17), (-12.6, -20), (-11, -38), (12, -38)], 4), 'nut', 2.4, 6); s.fold([(3, -33), (0, -26)], 'nut', 1., 1., h)
    [(s.paint(s.poly([(x - 7 * z, -40), (x - 8 * z, -60 * z - 4), (x + 8 * z, -44)], 0), 'green', 2.8, 6), s.ink(s.poly([(x - 4 * z, -42), (x - 5.4 * z, -54 * z - 4), (x + 4 * z, -44)], 0), 'nut', 2.4, 1)) for x, z in ((-13, 1.), (8, .88))]
    k = s.paint(s.poly([(18, -28), (17, -40), (6, -48.6), (-8, -48), (-20, -36), (-23, -20), (-19, -3), (-9, 3), (-7.6, -3), (-13, -14), (-12.6, -27), (-5, -35.6), (6, -37.6), (13, -33.6)], 5), 'green', 3., 10); s.fold([(-14, -40), (-18, -26), (-15, -10)], 'green', 1.6, 1.4, k); s.fold([(-2, -46), (-9, -41)], 'green', 1.5, 1.1, k); s.ink(s.limb([(16.6, -29), (12.6, -34.4), (5.4, -38), (-5.4, -36.6), (-13.4, -27), (-13.8, -14), (-8.4, -3)], (1.2,) * 7), 'tan', 3.2, .9, k)
    for a, l, c in ((-10, 26, 'white'), (2, 20, 'wine')): v = A(202 + a); g = np.array((-19., -25. + a * .3)); s.paint(s.limb([g, g + v * l * .55, g + v * l], (1.2, 3.6, .5)), c, 3.2, 3); s.ink(s.limb([g, g + v * l], (.6, .4)), c, 1)
    return s
def head_mirelle(mood):
    s = Art(-34, -64, 28, 30, 41); s.paint(s.poly([(-10, -50), (-20, -36), (-23, -14), (-28, 8), (-24, 24), (-10, 26), (-4, 8), (4, 0), (14, -10), (14, -40)], 4), 'white', 1.8, 12); neck(s); face(s, mood, 'sky', 'nut'); h = s.paint(s.poly([(15, -26), (11, -27), (6, -31), (0, -25), (-6, -16), (-10, -6), (-14, -12), (-12, -34), (12, -38)], 4), 'nut', 3., 6); s.fold([(4, -34), (-4, -26), (-8, -16)], 'nut', 1.5, 1.1, h)
    k = s.paint(s.poly([(18, -27), (17, -40), (7, -50), (-7, -50.6), (-18, -41), (-22, -26), (-23, -8), (-29, 10), (-25, 25), (-13, 27), (-6, 14), (-9.6, 0), (-13.4, -14), (-12, -28), (-3, -37), (8, -38), (14, -33)], 5), 'white', 3.3, 11); s.fold([(-16, -30), (-18, -10), (-21, 10)], 'white', 1.8, 1.5, k); s.fold([(-6, -45), (-13, -36)], 'white', 2., 1.2, k); s.fold([(-13, 0), (-16, 14)], 'white', 1.8, 1.2, k)
    s.ink(s.limb([(17, -28.6), (13.4, -34.4), (7.6, -38.8), (-3.4, -38), (-13, -28.6), (-14.4, -14), (-10.4, 0), (-7, 13)], (1.5,) * 8), 'sky', 3., 1, k); s.paint(np.clip(s.limb([(5, -42.4), (5.2, -42.4)], (4.4, 4.4)) - s.limb([(6.4, -44.6), (6.6, -44.6)], (3.6, 3.6)), 0, 1), 'gold', 4., 2.4, .8); return s
# ---- what lies round the shoulders: y 0 at the collar bone
def scarf_():
    s = Art(-28, -18, 28, 26, 43); a = s.paint(s.poly([(-20, 4), (-14, -9), (2, -5), (15, -9), (19, 2), (12, 13), (-2, 17), (-15, 13)], 5), 'red', 2.4, 8); s.paint(s.poly([(-19, -1), (-12, -11), (3, -4), (14, -11), (17, -3), (6, 6), (-6, 6)], 5), 'red', 3.2, 6); s.fold([(-13, -4), (0, 2), (12, -4)], 'red', 1.3, 1.3); s.fold([(-12, 9), (0, 12), (10, 8)], 'red', 1.2, 1.2, a); return s
def caplet(c, trim, rag=0, b=3.1, pin='gold'):
    s = Art(-36, -20, 36, 34, 47); E = [(31, 12), (22, 19), (14, 18), (6, 23), (-4, 22), (-12, 25), (-20, 21), (-31, 16)]; E = [(x, y + rag * (5 if i % 2 else -2)) for i, (x, y) in enumerate(E)]; k = s.paint(s.poly([(9, -9), (20, -5), (28, 3)] + E + [(-29, 2), (-20, -8), (-10, -11), (0, -6)], 4 if not rag else 2), c, b, 11)
    [s.fold(P, c, 1.5, 1.4, k) for P in ([(-12, -5), (-19, 6), (-20, 17)], [(-4, 2), (-7, 14)], [(12, -2), (18, 6), (20, 14)])]
    if rag != 2: s.hem(k, trim, 2.2)
    if rag == 2: [s.fold([(x, y), (x - 1, y + 5)], c, t, 1., k) for x, y, t in ((-22, 4, 4.4), (-14, 10, 1.6), (-6, 6, 4.6), (2, 13, 1.6), (12, 8, 4.5), (20, 8, 1.7), (-10, 0, 1.7), (16, 0, 4.4))]
    s.paint(s.poly([(-9, -12), (4, -5), (14, -12), (17, -5), (5, 4), (-12, -2)], 4), c, b + .2, 4); s.paint(s.limb([(5, 1), (5.2, 1)], (3.8, 3.8)), pin, 3.8, 3.6); return s
def pad_():   # Aldric's shoulder: a steel shell, gold rim, a red stone
    s = Art(-24, -22, 24, 24, 53); s.paint(s.poly([(-15, 10), (-18, -2), (-11, -13), (2, -16), (13, -10), (16, 2), (12, 13), (0, 15)], 5), 'steel', 3.1, 11); k = s.last; s.ink(gf(s.limb([(-7, -8), (-2, -10)], (3.4, 3)), .7), 'steel', 5, .9, k); s.ink(np.clip(k - s.poly([(-12, 7), (-14, -2), (-8, -10), (2, -12), (10, -7), (12.4, 2), (9, 9), (0, 11)], 5), 0, 1), 'gold', 3.6, 1, k); s.paint(s.limb([(2, 1), (2.2, 1)], (3.4, 3.4)), 'red', 3.4, 3); return s
def plate_():   # breastplate with a sunrise, over a white tunic
    s = chest('white', 'gold', 3.2, 18, 48, 'leather'); k = s.paint(s.poly([(-10, -46), (3, -41), (14, -46), (20, -38), (20.6, -22), (13, -9), (0, -7), (-14, -9), (-21, -22), (-20, -38)], 5), 'steel', 3.1, 14); s.ink(s.limb([(5, -40), (5.4, -8)], (.8, .8)), 'steel', 4.8, .9, k); c = np.array((5., -19.)); [s.ink(s.limb([c + A(a) * 7, c + A(a) * (16 if i % 2 else 12)], (1.7, .5)), 'gold', 3.8, 1, k) for i, a in enumerate(range(195, 350, 22))]; s.paint(s.poly([(-2, -18), (0, -23), (5, -25.4), (10, -23), (12, -18)], 3), 'gold', 3.8, 4, .8, clip=k); s.ink(s.limb([(-20, -37), (-9, -44), (3, -39.6), (14, -44), (20, -37)], (1.7,) * 5), 'gold', 3.5, 1, k); return s
def tabard_():
    s = coat('white', 'gold', 3.1, 17, 54, 29, 'pants', 1.); [s.paint(s.poly([(x - 9, -4), (x + 9, -4), (x + 10, 12), (x, 20), (x - 10, 12)], 3), 'steel', 3.1, 7) for x in (15, -15)]; k = s.paint(s.poly([(-8, -4), (12, -4), (13, 40), (2, 49), (-9, 40)], 2), 'red', 3., 10); s.fold([(-3, 2), (-4, 34)], 'red', 1.7, 1.2, k); s.ink(np.clip(k - s.poly([(-5.4, -8), (9.4, -8), (10.2, 38.4), (2, 45), (-6.2, 38.4)], 2), 0, 1), 'gold', 3.5, 1, k); c = np.array((2., 24.)); [s.ink(s.limb([c, c + A(a) * (7 if a % 90 else 8.6)], (1.8, .4)), 'gold', 3.9, 1, k) for a in range(0, 360, 45)]; return s
def greave_():
    s = Art(-14, -58, 22, 4, 59); s.paint(s.poly([(-9, -46), (7, -46), (7, -24), (6.4, -10), (-7.4, -10), (-9, -26)], 4), 'steel', 3., 8); s.ink(s.limb([(-2, -42), (-1, -14)], (1.4, .8)), 'steel', 4.9, .9); s.paint(s.poly([(-7.6, -13), (6.6, -13), (12, -8), (17, -2), (16, .6), (-8, .6), (-8.6, -6)], 4), 'steel', 2.8, 6); s.fold([(6, -11), (0, -8), (-6, -9)], 'steel', 1.2, 1.1); s.paint(s.poly([(-9.6, -50), (0, -55), (9, -49), (8.6, -40), (0, -37), (-9, -41)], 5), 'steel', 3.4, 7); s.ink(s.limb([(-9, -42), (0, -38.6), (8.6, -41.6)], (1.7,) * 3), 'gold', 3.5, 1, s.last); return s
def sheet_(who):
    M = ('calm', 'cold', 'smile', 'angry', 'shout', 'fear', 'pain', 'aim', 'shut')
    if who == 'dain': q = chest('blue', 'tan'); strap(q, (13, -44), (-14, -6), 0); d = dict(torso=q, skirt=coat('blue', 'tan'), bag=pouch(), up=upper('blue'), fore=lower('blue', cuff=('tan', 3.2, 'leather', 2.4, (11, 17, 23))), leg=leg('pants'), boot=boots('leather', 'tan'), collar=scarf_(), cape=cloak('blue', 'navy', 'tan', 2.7)); h = head_dain
    if who == 'aldric': d = dict(torso=plate_(), skirt=tabard_(), bag=None, up=upper('white', 3.1, 8), fore=lower('steel', cuff=('steel', 3.3, 'gold', 3.5, (9, 26)), glove='leather'), leg=leg('white', 2.8), boot=greave_(), pad=pad_(), collar=None, cape=cloak('red', 'wine', 'gold', 3., 110)); h = head_aldric
    if who == 'seris': d = dict(torso=chest('plum', 'gold', 3., 16), skirt=coat('plum', 'gold', 3., 16, 70, 32), bag=None, up=upper('plum'), fore=lower('plum', 'gold', flare=7), leg=leg('pants'), boot=boots('pants', 'navy', 3.2), collar=caplet('wine', 'gold', 1), cape=cloak('plum', 'wine', 'gold', 2.8, 108)); h = head_seris
    if who == 'voss': q = chest('green', 'tan', 3., 16, 48); strap(q, (12, -44), (-14, -8), 0); d = dict(torso=q, skirt=coat('green', 'tan', 3., 16, 46, 27, 'nut'), bag=None, up=upper('green'), fore=lower('green', cuff=('leather', 3.1, 'tan', 3., (9, 15, 21, 26))), leg=leg('brown', 2.4), boot=boots('leather', 'brown', 2.8), collar=caplet('fur', 'fur', 2), cape=cloak('moss', 'green', 'tan', 2.4, 90)); h = head_voss
    if who == 'mirelle': q = chest('white', 'sky', 3.3, 16, belt='sky'); strap(q, (12, -44), (-14, -6), 0); d = dict(torso=q, skirt=coat('white', 'sky', 3.3, 16, 68, 30, 'sky'), bag=pouch('leather', 'white'), up=upper('white', 3.3), fore=lower('white', 'sky', 3.3, flare=6), leg=leg('sky', 2.2), boot=boots('leather', 'tan'), collar=caplet('white', 'sky', 0, 3.4), cape=cloak('white', 'navy', 'sky', 3., 106, 'white')); h = head_mirelle
    d.update({'head_' + m: h(m) for m in M}); return d
def show(d, cols=9):
    ims = []
    for k, a in d.items():
        if a is None or k[5:] in ('calm', 'cold', 'smile', 'aim', 'pain', 'fear'): continue
        g = np.full((a.h, a.w, 3), 216.); ims.append((g * (1 - a.al[..., None]) + a.rgb * a.al[..., None]).astype(np.uint8))
    w = max(i.shape[1] for i in ims) + 6; h = max(i.shape[0] for i in ims) + 6; n = -(-len(ims) // cols); o = np.full((h * n, w * cols, 3), 216, np.uint8)
    for i, m in enumerate(ims): o[i // cols * h:i // cols * h + m.shape[0], i % cols * w:i % cols * w + m.shape[1]] = m
    return o
if __name__ == '__main__':
    import sys; S = [show(sheet_(w), 10) for w in ('dain', 'aldric', 'seris', 'voss', 'mirelle')]; w = max(s.shape[1] for s in S); o = np.vstack([np.pad(s, ((0, 0), (0, w - s.shape[1]), (0, 0)), constant_values=216) for s in S]); Image.fromarray(o).resize((o.shape[1] * 2, o.shape[0] * 2), 0).save(sys.argv[1])
