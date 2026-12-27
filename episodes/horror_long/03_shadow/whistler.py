# The Whistler in the flesh (film 1 is the first time anybody sees him). Same proportions as his shadow in the Shorts (07_quiet/shadow.py), now with cloth, straw and skin.
# walk(L, x, y, s, ...) bent under his sack; crawl(L, x, y, s, ...) without it, on all fours. 1 unit = s pixels, upright he would be 330 units. (x, y) = the ground under him. d = 1 looks right.
# python3 whistler.py out.png = sheet and joint check
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(_d), os.path.join(_d, '../../horror_shorts/07_quiet')]
from engine.wpx import *
from PIL import ImageFilter
from shadow import A, _bend
LX, LY = -.55, -.8                                  # where the light on him comes from, unless told otherwise
class Pen:   # units, y up, looking right -> pixels of a Layer
    def __init__(p, L, x, y, s, d=1, light=(LX, LY), li=1.): p.L, p.x, p.y, p.s, p.d, p.l, p.li = L, x, y, s, d, light, li
    def at(p, q): return p.x + p.d * q[0] * p.s, p.y - q[1] * p.s
    def mask(p, polys=(), dots=()):   # drawn 3 x as big, so thin fingers stay smooth
        h, w = p.L.m.shape; im = Image.new('L', (w * 3, h * 3)); g = ImageDraw.Draw(im); f = lambda q: tuple((v + PAD) * 3 for v in p.at(q))
        for P in polys: g.polygon([f(q) for q in P], fill=255)
        for c, r in dots: x, y = f(c); r = max(r * p.s * 3, 1.3); g.ellipse([x - r, y - r, x + r, y + r], fill=255)
        return np.asarray(im.resize((w, h), Image.BOX)) > 96
    def limb(p, P, w):
        P = [np.array(q, float) for q in P]; po = []; do = []
        for a, b, u, v in zip(P, P[1:], w, w[1:]):
            n = b - a; n = np.array((-n[1], n[0])) / max(1e-6, np.hypot(*n)); po.append([a + n * u, b + n * v, b - n * v, a - n * u]); do += [(a, u), (b, v)]
        return p.mask(po, do)
    def paint(p, k, mat, base, round_=5., amp=.22, grain=None, ink=True):   # a part seen as round: lit from p.l, thin dark line where it lies over the rest
        if not k.any(): return k
        r = max(1.2, round_ * p.s); b = np.asarray(Image.fromarray((k * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255; gy, gx = np.gradient(b)
        v = base - amp * np.clip((gx * p.l[0] + gy * p.l[1]) * r * 2.6, -1, 1)
        if grain is not None: v = v + grain
        if ink: e = (sh(k, 1, 0) | sh(k, -1, 0) | sh(k, 0, 1) | sh(k, 0, -1)) & ~k & (p.L.m > 0); p.L.add(e, -.16)
        p.L.put(k, mat, np.clip(v * p.li, .02, .98)); return k
    def hand(p, w, ang, curl=0., spread=1., n=46, base=.52, up=False):   # bony back of the hand, five fingers with knuckles, dark nails. up = knuckles raised, walking on his fingertips
        w = np.array(w, float); p.paint(p.limb([w, w + A(ang) * 11], (4.4, 6.2)), 'pale', base, 4); r = w + A(ang) * 10; tips = []
        for i, (o, l) in enumerate(((-52, .62), (-17, .95), (-5, 1.08), (7, 1.), (20, .82))):
            a = ang + o * spread + (34 if up else 0); q = [r + A(ang + o * .7) * 3]
            for f in (.42, .33, .3): q.append(q[-1] + A(a) * n * l * f); a -= (curl * 62 + (44 if up else 0)) * (1 if i else -1 if not up else 1)
            p.paint(p.limb(q, (2.5, 2.3, 1.7, .6)), 'pale', base - .06 + .03 * (i % 2), 2.5); p.L.put(p.limb([q[-1] - (q[-1] - q[-2]) * .35, q[-1]], (1., .5)), 'coat', .2); tips.append(q[-1])
            for c in q[1:3]: k = p.mask((), [(c + (0, 1.2), 1.)]); p.L.add(k & (p.L.m == MATS['pale']), .12)
        return tips
def _tex(L, seed, a=.05, axis=0): return a * _streak(L.m.shape, seed, axis)
from functools import lru_cache
@lru_cache(64)
def _streak(shape, seed, axis): return streaks(shape, seed, 3, 12, axis=axis, keep=.4) + .8 * blobs(shape, seed, 9)
def hat(p, c, tilt, eye=0.):   # torn pale straw, far too wide; whatever is under it stays dark. eye 0..1 = two wet points in there
    a = 90 - tilt; t = np.array(c, float) + A(a) * 9; br = A(a - 96); n = A(a - 6); q = lambda x, y: t + br * x + n * (y - (x / 60) ** 2 * 15); L = p.L
    f = p.limb([t - A(a) * 5, t - A(a) * 21 + br * 3, t - A(a) * 36 + br * 8], (13, 11, 3.5)); p.paint(f, 'void', .30, 4, .2); p.paint(p.limb([t - A(a) * 14 + br * 9, t - A(a) * 21 + br * 18], (5, 1.5)), 'void', .42, 2)
    if eye:
        for x in (4, 12): L.put(p.mask((), [(t - A(a) * 13 + br * x, 1.5)]), 'white', .75 * eye, .75 * eye)
    crown = p.mask([[q(x, y) for x, y in ((-24, 2), (-20, 24), (-9, 33), (2, 29), (13, 34), (20, 22), (24, 2))]]); g = _tex(L, 5, .10, 1); p.paint(crown, 'paper', .46, 9, .3, g)
    p.L.add(p.limb([q(-23, 5), q(0, 3), q(23, 5)], (3, 3.4, 3)) & crown, -.22)                              # a dark band
    top = [q(x, 5) for x in (-62, -48, -30, 0, 30, 48, 66)]; low = [q(x, y) for x, y in ((66, 0), (60, -7), (54, 0), (45, -9), (37, 0), (20, -2), (-20, -2), (-34, -1), (-40, -10), (-47, 0), (-54, -5), (-62, 1))]
    b = p.mask([top + low]); p.paint(b, 'paper', .56, 4, .24, g)
    for x, l in ((-58, 13), (-36, 9), (41, 11), (57, 15), (64, 8)): p.L.put(p.limb([q(x, 0), q(x, 0) + br * np.sign(x) * l * .8 - n * l], (1., .4)), 'paper', .5 * p.li)
def walk(L, x, y, s=.6, k=0., lean=34., reach=None, head=0., curl=0., still=0., sack=0., d=1, light=(LX, LY), li=1., load=True, spread=1., eye=0.):
    """k = stride 0..8 (one round = 150 units); still 0..1 feet together; lean = his back; reach = (x, y) units of the free hand's wrist; load = he still carries the sack"""
    p = Pen(L, x, y, s, d, light, li); ph = k / 8 * 2 * np.pi; hip = np.array((0, 158 - 3 * abs(np.sin(ph)) * (1 - still))); up = A(90 - lean); S_ = hip + up * 104; side = np.array((-up[1], up[0])); tr = _tex(L, 11, .05)
    def leg(o, b):
        c, u = np.cos(ph + o), np.sin(ph + o); f = np.array((38 * c * (1 - still) + 9 * still * (1 if o else -1), 7 + 17 * max(0, -u) * (1 - still))); kn, f = _bend(hip, f, 80, 80, 1); t = 26 * max(0, -u) * (1 - still)
        p.paint(p.limb([f - A(-t) * 5 - (0, 2), f + A(-t) * 24 - (0, 3.5)], (4.6, 2.6)), 'pale', b + .05, 3); p.paint(p.limb([hip, kn, f + (kn - f) * .12], (11, 8, 5.5)), 'coat', b, 6, .2, tr)
    leg(np.pi, .34)
    b = S_ + side * 44 - up * 22; r = np.radians(sack); P = []; g = S_ + up * 13 - side * 2
    el, _ = _bend(S_, g - side * 12, 42, 40, 1)
    if load:   # the sack: heavy, stitched, and something in it pushes against the cloth
        for i in range(48): a = i / 48 * 2 * np.pi; R = 1 + .07 * np.sin(3 * a + 1 + .12 * sack) + .05 * np.sin(5 * a + sack * .3) + .03 * np.sin(9 * a); v = np.array((np.cos(a) * 50, np.sin(a) * 60)) * R; e = up * v[1] + side * v[0]; P.append(b + (e[0] * np.cos(r) - e[1] * np.sin(r), e[0] * np.sin(r) + e[1] * np.cos(r)))
        K = p.mask([P]); p.paint(K, 'wood2', .52, 20, .34, _tex(L, 8, .07) + .05 * ((L.xx.astype(int) + L.yy.astype(int)) % 3 == 0)); c = np.array(p.at(b))
        for i, (u, v, a) in enumerate(((-10, 14, 70), (20, -18, 110), (-22, -22, 40))):   # a palm, a face, an elbow from the inside
            m = b + side * u + up * v; w = 1.5 * np.sin(sack * .5 + i * 2); h = p.mask((), [(m + (w, 0), 11 - 2 * i)]) & K; L.add(h & ~sh(h, 1, 2), .14); L.add(h & ~sh(h, -1, -2), -.16)
        for q in range(-3, 4): m = b + side * (12 + 3 * q) + up * (q * 9); L.put(p.limb([m - side * 4, m + side * 4 + up * 2], (.8, .8)) & K, 'coat', .3)   # stitches
        p.paint(p.limb([b + up * 40, g], (17, 6)), 'wood2', .50, 7, .3, _tex(L, 8, .07)); p.paint(p.limb([g, g + up * 12 - side * 7], (6, 9)), 'wood2', .42, 4)
    leg(0, .42)
    coat = p.mask([(S_ + side * 20, S_ - side * 13 + up * 3, hip - side * 15 + up * 20, hip + (17, -20), hip + (12, -44 - 3 * np.sin(ph)), hip + (7, -26), hip + (1, -52), hip + (-5, -30), hip + (-12, -58 + 3 * np.sin(ph)), hip + (-17, -30), hip + (-24, -40), hip + side * 19)]); p.paint(coat, 'coat', .50, 12, .30, _tex(L, 21, .08))
    for i in range(5): c0 = S_ - up * (14 + 15 * i) + side * 12; L.add(p.limb([c0, c0 - side * 13 - up * 5], (1.2, .6)) & coat, .10)   # ribs through thin cloth
    a = 90 - lean - 30 + head * .5; nk = S_ + up * 4 - side * 6; c = nk + A(a) * 42; p.paint(p.limb([nk, c], (9, 6)), 'pale', .34, 5); a = 90 - 14 - max(0, lean - 34) * .55 + head; c = c + A(a) * 10; hat(p, c, 90 - a, eye)
    if load: p.paint(p.limb([S_ - side * 6, S_ - side * 40 - up * 22, g - side * 6], (8.5, 6.5, 4.5)), 'coat', .52, 6, .25, tr); p.hand(g - side * 9, np.degrees(np.arctan2(*(up + side * .7)[::-1])), .9, .7, 26, .5)
    s0 = S_ - side * 6 - up * 6; W_ = np.array(reach, float) if reach is not None else s0 + (12 + 20 * np.cos(ph) * (1 - still), -118); el, W_ = _bend(s0, W_, 68, 66, -1 if reach is not None else 1); v = W_ - el
    p.paint(p.limb([s0, el, el + v * .78], (9.5, 6.5, 5.5)), 'coat', .56, 6, .25, tr); p.paint(p.limb([el + v * .72, W_], (4, 3.6)), 'pale', .5, 3); return p.hand(W_, np.degrees(np.arctan2(v[1], v[0])), curl, spread)
STRIDE = 520.                                       # units of way in one round of the gallop
def _foot(k, off, home, still):   # one limb: forward of its home, lift, and whether it carries. k in rounds
    u = (k + off) % 1; st = .30
    if u < st: x, h = STRIDE * st * (.5 - u / st), 0.
    else: q = (u - st) / (1 - st); x, h = STRIDE * st * (-.5 + q * q * (3 - 2 * q)), 46 * np.sin(np.pi * q) ** .8
    return home + x * (1 - still), h * (1 - still)
def crawl(L, x, y, s=.6, k=0., still=0., low=0., head=0., look=0., d=1, light=(LX, LY), li=1., eye=1., feet=None, reach=None):
    """on all fours: every limb has one joint more than it should, elbows and knees stand higher than his back. k = rounds of the gallop (1 round = STRIDE units), still 1 = he stands and listens; low = belly to the ground; reach = wrist of the near forehand"""
    p = Pen(L, x, y, s, d, light, li); w = 2 * np.pi * k; g = 1 - still; flex = np.sin(w + 2.2) * g; tr = _tex(L, 11, .05)
    H_ = np.array((-78 - 10 * flex, 92 + 13 * np.sin(w + .6) * g - 26 * low)); S_ = np.array((62 + 14 * flex, 96 - 13 * np.sin(w + .2) * g - 30 * low)); M_ = (H_ + S_) / 2 + (0, 20 + 20 * -flex)
    def three(a, f, l, b0, side):   # hip or shoulder -> joint high above the back -> second joint -> wrist or ankle
        a, f = np.array(a, float), np.array(f, float); D = f - a; top = a + np.array((side * 34, l[0] * .82)); r = np.hypot(*(f - top)); m = l[1] + l[2] - 2
        if r > m: top = f + (top - f) * m / r
        j, _ = _bend(top, f, l[1], l[2], -side); p.paint(p.limb([a, top, j], (12, 8, 5.5)), 'coat', b0, 6, .26, tr); p.paint(p.limb([top + (j - top) * .8, j, f], (5, 4.2, 3.6)), 'pale', b0 + .02, 3); J.append((top, j, f)); return j
    J = []; F = feet or [_foot(k, o, h, still) for o, h in ((.02, 128), (.14, 96), (.52, -96), (.62, -128))]   # far fore, near fore, near hind, far hind
    def limb4(i, b0):
        fx, fh = F[i]; fore = i < 2; a = S_ if fore else H_
        if i == 1 and reach is not None: f = np.array(reach, float); j = three(a, f, (70, 64, 62), b0, 1); return p.hand(f, np.degrees(np.arctan2(*(f - j)[::-1])), .1, 1.1, 50, b0 + .1)
        j = three(a, (fx, 19 + fh), (62, 62, 60), b0, 1 if fore else -1); drop = -8 - 60 * min(1, fh / 40); p.hand((fx, 19 + fh), drop if fore else drop - 4, .15, .8, 44 if fore else 34, b0 + .1, up=fh < 3)
    limb4(0, .36); limb4(3, .34)
    n = np.array((-(S_ - H_)[1], (S_ - H_)[0])); n = n / np.hypot(*n); u = np.linspace(0, 1, 15); q = np.array([(1 - t) ** 2 * H_ + 2 * t * (1 - t) * (M_ + (0, 14)) + t * t * S_ for t in u]); th = 11 + 8 * np.sin(u * np.pi * .9 + .9)
    rag = [q[i] - n * (th[i] + (14 if i % 2 else 3) + 6 * np.sin(w + i)) for i in range(15)]; K = p.mask([[*(q[i] + n * th[i] for i in range(15)), *rag[::-1]]], [(H_, 14), (S_, 16)]); p.paint(K, 'coat', .50, 12, .34, _tex(L, 21, .08))
    for i in range(1, 14): k_ = p.mask((), [(q[i] + n * (th[i] - 1.5), 1.9 + .8 * (i % 2))]); L.put(k_, 'coat', .66 * li); L.add(k_ & ~sh(k_, 1, 1), .12)   # his backbone
    for i in range(5, 13): L.add(p.limb([q[i] + n * th[i] * .5, q[i] - n * th[i] * .7 + (-5, 0)], (1.2, .6)) & K, .11)                           # ribs
    limb4(2, .46)
    a = -8 + head; nk = S_ + (6, 4); c = nk + A(a) * 62 + (0, 5 * np.sin(w) * g); p.paint(p.limb([nk, c], (9.5, 6)), 'pale', .36, 5); hat(p, c + (6, 2), 14 + look, eye)
    limb4(1, .50); return J
REACH = 184.                                        # units an arm or leg can stretch
def grips(d, s, Q=215., seed=3):   # where the four hands hold the wall, for a body that has crawled d px along it. -> [(px along, units aside, lift 0..1)]. A hand that holds never moves: it only depends on which step it is
    o = []
    for i, (off, home, side) in enumerate(((0., 96, 1), (.5, 104, -1), (.55, -100, 1), (.05, -92, -1))):
        v = d / (Q * s) + off; n = np.floor(v); f = v - n; at = lambda m: ((m - off + .35) * Q * s + home * s, side * (88 + 16 * np.sin((m * 7.3 + i) * seed))); a, b = at(n), at(n + 1); e = 0. if f < .70 else (lambda q: q * q * (3 - 2 * q))((f - .70) / .30); o.append((a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e, np.sin(np.pi * e)))
    return o
def cling(L, x, y, s, d, head=(1, 0), li=1., look=0., eye=1., reach=None, light=(LX, LY), Q=215.):
    """flat on a wall like a spider, his back to us. (x, y) = his middle on the screen, d = px he has crawled along the wall towards head (unit vector on the screen); reach = (screen x, y) one hand stretches for"""
    p = Pen(L, x, y, s, 1, light, li); e = np.array((head[0], -head[1]), float); n = np.array((-e[1], e[0])); w = 2 * np.pi * d / (Q * s); tr = _tex(L, 11, .05); U = lambda a, b: e * a + n * b; tip = []
    H_, S_ = U(-66, 5 * np.sin(w)), U(62, -5 * np.sin(w)); G = [(U((a - d) / s, b), l) for a, b, l in grips(d, s, Q)]
    if reach is not None: G[1 if n[1] > 0 else 0] = (np.array(((reach[0] - x) / s, (y - reach[1]) / s)), .6)
    for i, (f, up) in enumerate(G):
        fore, side = i < 2, 1 if i in (0, 2) else -1; a = (S_ if fore else H_) + n * side * 13; D = f - a; r = np.hypot(*D)
        if r > REACH - 4: f = a + D * (REACH - 4) / r; D = f - a; r = REACH - 4
        q = np.array((-D[1], D[0])) / r; q = q if q @ (n * side) * 1. + q @ e * (-.5 if fore else .5) > 0 else -q; h = .44 * np.sqrt(REACH ** 2 - r * r) * .8 + 8 * up; j1, j2 = a + D * .30 + q * h, a + D * .70 + q * h * .72
        p.paint(p.limb([a, j1, j2], (13, 8.5, 5.5)), 'coat', .40, 6, .26, tr); p.paint(p.limb([j1 + (j2 - j1) * .85, j2, f], (5, 4.2, 3.6)), 'pale', .44, 3); v = f - j2; p.hand(f, np.degrees(np.arctan2(v[1], v[0])), .1 + .25 * up, 1.1, 44 if fore else 36, .54); tip.append(p.at(f))
    u = np.linspace(0, 1, 15); M = (H_ + S_) / 2 + n * 9 * np.sin(w); c = np.array([(1 - t) ** 2 * H_ + 2 * t * (1 - t) * M + t * t * S_ for t in u]); th = 14 + 9 * np.sin(u * np.pi * .9 + .5); rag = lambda sg: [c[i] + n * sg * (th[i] + (9 if (i + (sg > 0)) % 2 else 1)) for i in range(15)]
    K = p.mask([[*rag(1), *rag(-1)[::-1]]], [(H_, 15), (S_, 18)]); p.paint(K, 'coat', .50, 12, .34, _tex(L, 21, .08))
    for i in range(1, 14): k_ = p.mask((), [(c[i], 2.4 + .8 * (i % 2))]); L.put(k_, 'coat', .70 * li); L.add(k_ & ~sh(k_, 1, 1), .14)
    for i in range(4, 13): [L.add(p.limb([c[i] + n * 3 * g, c[i] + n * g * th[i] * .8 - e * 6], (1.3, .6)) & K, .12) for g in (1, -1)]
    nk = S_ + e * 8; hc = nk + e * 44; p.paint(p.limb([nk, hc], (9.5, 6)), 'pale', .36, 5); hat(p, hc + e * 6, 8 + look, eye); return tip
def picture(L, bg=None): return compose([(L, 0, 0, 1.)]) if bg is None else np.where((L.m[PAD:-PAD, PAD:-PAD] > 0)[..., None], compose([(L, 0, 0, 1.)]), bg)
if __name__ == '__main__':
    bg = np.full((H, W, 3), (40, 62, 80), np.uint8); bg[232:] = (24, 34, 44); T = []
    def tile(f): L = Layer(); f(L); outline(L); T.append(picture(L, bg))
    tile(lambda L: (walk(L, 110, 238, .72, 0.), walk(L, 330, 238, .72, 2.5, sack=6)))
    tile(lambda L: (walk(L, 120, 238, .72, still=1, lean=70, reach=(130, 60)), walk(L, 340, 238, .72, still=1., lean=20, load=False, head=8, d=-1, eye=1.)))
    tile(lambda L: crawl(L, 240, 238, .95, 0., still=1.)); tile(lambda L: crawl(L, 240, 238, .95, .0))
    tile(lambda L: crawl(L, 240, 238, .95, .30)); tile(lambda L: crawl(L, 240, 238, .95, .62))
    Image.fromarray(up(np.vstack([np.hstack(T[i:i + 2]) for i in (0, 2, 4)]), 2)).save(sys.argv[1])
    for k in np.arange(0, 1, .02):   # both extra joints always stand above the wrist, and a carrying hand stays on the ground
        L = Layer(); J = crawl(L, 240, 238, .5, k); assert all(t[1] > f[1] and j[1] > f[1] - 1 for t, j, f in J), k
    for i in range(4):   # on the wall: while a hand holds, it holds one spot
        g = np.array([grips(d, .66)[i] for d in np.arange(0, 600, 2.)]); q = (g[1:, 2] == 0) & (g[:-1, 2] == 0); assert (np.abs(np.diff(g[:, 0]))[q] < 1e-6).all() and q.mean() > .6
    print('ok')
