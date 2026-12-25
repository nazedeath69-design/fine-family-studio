# Shot 10, turn: his look over his shoulder. The back wall of the box from inside, nobody; then the look goes down, and low on the glass is a small handprint.
# Everything is painted on tall pages (what is outside / the wall with its panes), coloured once, and cut out by whole pixels: so the dither slides with the picture and never crawls.
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
from functools import lru_cache
from wren import S, crv, grow, step
GO, SEEN = .10, .60   # shares of T: the look begins to go down / it comes to rest, the whole print in the frame
CATCH = .26           # share of T: the lamp light begins to catch the print; full at SEEN
TRAVEL = 350          # px of the wall page; at T = 3.7 never more than 11 px a frame
FAR = .86             # the night outside slides less: the print is on the glass, not out there
HT = H + TRAVEL
PX, PY, PH = 131, 547, 69   # the print on the wall page: middle, height
XB, YB = (40, 220), (20, 136, 252, 368, 484)   # bars, 10 wide / 12 high; the lowest pane ends at SILL
SILL = 600
once = lru_cache(None)(lambda f, *a: f(*a))
page = lambda: Layer(W, HT)
CUT = np.s_[PAD:-PAD, PAD:-PAD]
BT = np.tile(BAYER[:4, :4], (HT // 4 + 1, W // 4 + 1))[:HT, :W]
YT, XT = np.mgrid[0:HT, 0:W].astype(np.float32)
bands = lambda g, n: np.floor(np.clip(g, 0, 1) * n + BT * .95) / n
def ink(L): return RAMP[L.m[CUT], np.clip(np.floor(L.s[CUT] * 8 + (BT - .5) * .3), 0, 7).astype(np.uint8)].astype(np.float32)   # px.compose for one tall page

# ---------------------------------------------------------------- outside
FOGC = np.array((92, 124, 142), np.float32)
@cached
def _woods():   # night fog, bare pale trunks in two depths, then the wet road that runs past the box
    L = page(); g = streaks(L.m.shape, 26, 6, 26); b = blobs(L.m.shape, 23, 60, 3); edge = lambda x: 398 + .012 * x; X = lambda x, w: np.abs(L.xx - x + 2 * g) < w / 2
    L.put(L.m == 0, 'fog3', np.clip(.20 + .0011 * L.yy + .09 * b, .1, .62)); far = ((21, 7, 366), (64, 6, 358), (90, 9, 371), (168, 6, 360), (199, 10, 374), (236, 7, 362)); near = ((8, 19, 394), (112, 14, 388), (253, 22, 397))
    for i, (x, w, y) in enumerate(((44, 5, 0), (77, 4, 0), (134, 5, 0), (151, 4, 0), (184, 5, 0), (222, 4, 0))): trunk(L, x, -PAD, 372, w, 'fog3', 90 + i, .30 + .04 * (i % 2), -1, x % 5 - 2, False)   # the farthest: hardly there
    k = L.yy > 350 + 4 * np.sin(L.xx / 37) + 3 * np.sin(L.xx / 13); L.put(k, 'fog3', np.clip(.56 + .05 * g + .08 * b - .0065 * (L.yy - 350), .2, 1)); tufts(L, -PAD, W + PAD, lambda x: 353 + 4 * np.sin(x / 37) + 3 * np.sin(x / 13), 'fog3', 24, 1, 5, .52, 3)
    for i, (x, w, y) in enumerate(far):
        trunk(L, x, -PAD, y, w, 'fog2', 70 + i, .60, -1, x % 7 - 3); tufts(L, x - w * 1.5, x + w * 1.5, y + 2, 'fog3', i, 3, 11, .44, 1)
        for y1, a1 in ((30 + 57 * i % 190, 38 if i % 2 else 142), (120 + 43 * i % 120, 150 if i % 2 else 32)): branch(L, x, y1, a1, 30, 2, 'fog2', 80 + i + y1, .50, 2)
    for i, (x, w, y) in enumerate(near):
        trunk(L, x, -PAD, y, w, 'fog3', 40 + i, .22, -1, x % 9 - 4); tufts(L, x - w * 1.3, x + w * 1.3, y + 3, 'fog3', 9 + i, 4, 13, .27, 1)
        for y1, a1 in ((60 + 40 * i, 140 if i == 2 else 42), (178 - 30 * i, 136 if i else 40)): branch(L, x, y1, a1, 52, 4, 'fog3', 60 + i + y1, .18, 3)
    tufts(L, -PAD, W + PAD, lambda x: edge(x) + 1, 'fog3', 27, 3, 10, .26, 2)
    d = L.yy - edge(L.xx); r = d > 0; wet = r & (blobs((L.m.shape[0] * 4, L.m.shape[1]), 93, 74, 2)[::4] * .9 + .14 * streaks(L.m.shape, 92, 8, 30) > .24)
    L.put(r, 'road', np.clip(.40 + .05 * g + .05 * b - .0006 * d, .15, .5)); L.put(wet, 'fog3', np.clip(.50 + .05 * g - .0012 * d, .2, 1)); L.add(sh(wet, 0, 1) & ~wet & r, -.12)
    for x, w, _ in near: L.add(wet & X(x, w), -.20)   # the trunks again, upside down in the wet
    for x, w, _ in far: L.add(wet & X(x, w) & (d < 90), .12)
    L.put(r & (d < 2), 'road', S(4)); L.put(r & (d >= 5) & (d < 7), 'white', S(3)); L.put(r & (d >= 26) & (d < 31) & ((L.xx + 1.4 * d + 34) % 118 < 66), 'white', np.where(blobs(L.m.shape, 94, 6, 2) > .45, S(2), S(3)))   # painted edge, middle line
    tufts(L, -PAD, W + PAD, 556, 'fog3', 29, 6, 17, .20, 3); tufts(L, -PAD, W + PAD, 560, 'near', 30, 6, 17, .40, 2); L.put(L.yy > 558, 'near', .2)   # grass at the foot of the box
    return L
def _night():   # the woods, coloured; low mist takes the feet of the trees
    q = ink(_woods()); return q + (np.array((62, 96, 116)) - q) * bands(np.clip(1.15 - np.abs(YT - 366) / np.where(YT < 366, 52, 34) + .12 * blobs((HT, W), 95, 40, 2), 0, 1), 7)[..., None] * .92
def _banks():   # two strips of long low fog banks as high as the page, seamless over 540 px, doubled
    f = np.clip(np.arange(540) / 120, 0, 1)[None]; o = []
    for s in (5, 6): q = blobs((HT * 2, 660), s, 76, 3)[::2]; q = np.hstack([q[:, :540] * f + np.pad(q[:, 540:], ((0, 0), (0, 420))) * (1 - f)] * 2); o.append(q)
    return o
def _thick(): return np.interp(YT[:, :1], (0, 120, 330, 400, 470, 560), (.26, .46, .95, .90, .44, .24))   # most of it over the ground between the trees, little behind the print
def outside(t, y0):   # what the panes show when the look has come y0 px down the wall
    y = round(y0 * FAR); s = np.s_[y:y + H]; a, b = once(_banks); u, v = int(t * 30 + 60) % 540, int(t * 20 + 200) % 540
    m = np.clip(np.maximum(a[s][:, 540 - u:540 - u + W], b[s][:, v:v + W]) * 1.25 + .02, 0, 1) * once(_thick)[s]; m = np.floor(m * 6 + BT[s] * .95) / 6 * .66; img = once(_night)[s]
    return img + (FOGC - img) * m[..., None]

# ---------------------------------------------------------------- the wall
def lampfall(L): return np.clip(1.06 - np.hypot((L.xx - 135) / 1.5, L.yy + 60) / 900, .3, 1)   # the lamp in the roof: strong up here, little left at the floor
def panes(L): return [L.rect(x, y, w, 104) for y in (-84, 32, 148, 264, 380, 496) for x, w in ((8, 32), (50, 170), (230, 32))]
@cached
def _wall():
    L = page(); sp = L.m.shape; g = np.logical_or.reduce(panes(L)); lf = lampfall(L); b, st = blobs(sp, 51, 20, 2), streaks(sp, 52, 4, 15, axis=0); r = np.random.default_rng(12)
    k = ~g & (L.yy < 652); L.put(k, 'red', S(4)); step(L, k & (b > .74), 1); step(L, k & (b < -.76), -1); step(L, k & (st < -.9) & (L.yy > SILL), -1)
    q = k & (blobs(sp, 53, 13, 2) > .84); L.m[q] = MATS['wood2']; step(L, q, -1); L.add(q & ~sh(q, 0, -1), -.12); q = sh(q, 0, 1) & ~q & k; L.add(q, .14)   # paint gone down to the iron, a lit lip under it
    k &= L.m > 0
    hb = np.zeros(sp, bool)   # bars that lie across: bright upper edge, dark belly
    for y in YB: hb |= L.rect(-PAD, y, 400, 12) & (L.xx >= 8) & (L.xx < 262)
    vb = L.rect(XB[0], -PAD, 10, SILL + PAD) | L.rect(XB[1], -PAD, 10, SILL + PAD); post = k & ((L.xx < 8) | (L.xx >= 262)) & (L.yy < SILL)
    for y in YB: z = lambda a, h: L.rect(8, y + a, 254, h) & hb & ~vb; L.add(z(0, 1), .30); L.add(z(1, 2), .14); L.add(z(8, 3), -.13); L.put(z(11, 1), 'void', S(3))
    for x, sd in ((XB[0], 1), (XB[1], -1)):   # upright bars: the side towards the lamp is the lighter one
        z = lambda a, w: L.rect(x + a if sd > 0 else x + 10 - a - w, -PAD, w, SILL + PAD); L.add(z(9, 1), .22); L.add(z(7, 2), .12); L.add(z(1, 2), -.13); L.put(z(0, 1), 'void', S(3))
    for x in XB:
        for y in YB: c = L.ell(x + 4.5, y + 5.5, 2.6, 2.6); L.put(grow(c) & ~c, 'red', S(2)); L.put(c, 'metal', S(4)); L.add(L.rect(x + 3, y + 3, 2, 1), .25); L.put(L.rect(x + 3, y + 5 + (x + y) % 2, 4, 1), 'void', S(2))
    L.add(post, -.10); L.add(L.rect(7, -PAD, 1, SILL + PAD) | L.rect(262, -PAD, 1, SILL + PAD), .22); L.put(L.rect(3, -PAD, 1, 700) | L.rect(266, -PAD, 1, 700), 'void', S(3)); L.add(L.rect(-PAD, -PAD, PAD + 3, 700) | L.rect(267, -PAD, 60, 700), -.12)
    # the sill and the panel under the last pane
    L.add(L.rect(4, SILL, 262, 1), .34); L.add(L.rect(4, SILL + 1, 262, 3), .15); L.put(L.rect(4, SILL + 9, 262, 1), 'void', S(3)); L.add(L.rect(4, SILL + 6, 262, 3), -.12); L.add(L.rect(4, SILL + 10, 262, 1), .10)
    p = L.rect(22, SILL + 17, 226, 27); L.add(p, -.09); L.put(L.rect(21, SILL + 16, 228, 1) | L.rect(21, SILL + 16, 1, 29), 'void', S(4)); L.add(L.rect(22, SILL + 44, 226, 1) | L.rect(248, SILL + 17, 1, 28), .20)
    for x in (13, 256): c = L.ell(x, SILL + 30, 2.6, 2.6); L.put(grow(c) & ~c, 'void', S(3)); L.put(c, 'metal', S(4)); L.put(L.rect(x - 1, SILL + 30, 3, 1), 'void', S(1))
    for _ in range(26):   # scratches of keys and shoes: short, dark with one lit pixel row
        x, y, w, d = r.integers(26, 226), r.integers(SILL + 19, SILL + 41), int(r.integers(5, 20)), int(r.integers(-4, 5)); q = L.line([(x, y), (x + w, y + d)], 1) & p; L.add(sh(q, 0, 1) & p, -.13); L.put(q, 'wood2', S(4)) if r.random() < .55 else L.add(q, .13)
    for x, y, h in ((58, SILL + 10, 22), (142, SILL + 10, 31), (145, SILL + 10, 15), (203, SILL + 45, 7), (31, SILL + 45, 7)): L.put(L.rect(x, y, 1, h), 'wood', S(4)); L.add(L.rect(x + 1, y, 1, h - 6), -.10)   # rust that ran down
    # iron skirting, floor boards that run towards the wall, dirt in the corner, dead leaves
    q = L.rect(-PAD, 652, 400, 15); L.put(q, 'coat', np.clip(.52 + .04 * st, 0, 1)); L.put(L.rect(-PAD, 651, 400, 1), 'void', S(1)); L.add(L.rect(-PAD, 652, 400, 1), .2); L.put(L.rect(-PAD, 666, 400, 2), 'void', S(1))
    q = L.yy >= 668; u = (L.xx - 135) / (1 + np.maximum(0, L.yy - 668) / 300) / 34; j = np.floor(u + 40).astype(int); grain = streaks(sp, 55, 7, 30, axis=0); tone_ = np.random.default_rng(4).uniform(-.05, .05, 90)[np.clip(j, 0, 89)]
    pool = np.clip(1 - np.hypot((L.xx - 135) / 150, (L.yy - 800) / 150), 0, 1); L.put(q, 'wood', np.clip(.31 + tone_ + .045 * grain + .05 * blobs(sp, 56, 18, 2) + .24 * np.floor(pool * 5) / 5, 0, 1))
    gap = q & (j != sh(j, 1, 0)); L.put(gap, 'void', S(2)); L.add(sh(gap, 1, 0) & q & ~gap, .08)
    for x, y in ((62, 716), (139, 745), (207, 709), (94, 790), (181, 779)): L.put(L.ell(x, y, 1.3, 1.3), 'void', S(2))
    L.add(L.rect(-PAD, 668, 400, 7), -.13); L.add(L.rect(-PAD, 675, 400, 5) & (b > -.2), -.07)
    for x, y, a, w in ((33, 676, -14, 7), (47, 681, 24, 6), (226, 679, 160, 8), (214, 687, 30, 5), (171, 700, 200, 6), (19, 706, 60, 6)):   # leaves the wind brought in
        c, s_ = np.cos(np.radians(a)), np.sin(np.radians(a)); P = lambda *o: [(x + (m * c - h * s_) * w / 7, y + (m * s_ + h * c) * w / 11) for m, h in o]; f = L.poly(P((-7, 0), (-3, -4), (2, -5), (7, -1), (9, 0), (3, 4), (-3, 4)))
        L.put(sh(f, 1, 2) & ~f, 'void', S(1)); L.put(f, 'wood', S(4)); L.add(f & ~sh(f, 0, 1), .14); L.put(L.line(P((-10, 1), (7, -1)), 1) & grow(f), 'wood', S(2))
    red = (L.m == MATS['red']) | (L.m == MATS['wood2']); L.s = np.where(red & (L.yy < 668), np.clip(L.s * (.56 + .62 * lf), .04, .93), L.s); L.m[g] = 0; return L
@cached
def _sheen():   # what lies on the glass, as (colour * a, a): the warm light of his lamp, old streaks, dirt that thickens in the corners
    c, a = np.zeros((HT, W, 3), np.float32), np.zeros((HT, W), np.float32); Q = page(); b, n = (blobs((HT, W), s, z, 2) for s, z in ((61, 26), (62, 7)))
    def on(k, col): c[:] = c * (1 - k[..., None]) + np.array(col) * k[..., None]; a[:] = a * (1 - k) + k
    on(bands(np.clip(1 - np.hypot((XT - 150) / 170, (YT - 60) / 330), 0, 1) * (.85 + .25 * b), 6) * .19, (214, 128, 66))
    for i, q in enumerate(panes(Q)):
        q = q[CUT]; yy, xx = np.where(q)
        if not len(yy): continue
        x0, x1, y0, y1 = xx.min(), xx.max(), yy.min(), yy.max(); wide = x1 - x0 > 60; low = max(0, y0) / 496
        if i in (1, 4, 6, 8, 10):   # light sliding down the pane: one broad streak and a thin one; none on the last pane
            u = XT - x0 - (y1 - YT) * .55 - ({1: 60, 4: 14, 10: 74}.get(i, -18)); k = ((u > 0) & (u < 13) | (u > 17) & (u < 20)) & q; on(k * bands(.75 - .5 * np.abs(YT - (y0 + y1) / 2) / 52, 4) * .26, (196, 158, 122) if i < 9 else (120, 146, 156))
        cx, cy = np.minimum(XT - x0, x1 - XT), y1 - YT; d = np.clip(1 - np.hypot(np.maximum(cx, 0), cy * 1.3) / (17 + 17 * low), 0, 1) + np.clip(1 - cy / (3 + 5 * low), 0, 1) * .6 + np.clip(1 - np.hypot(cx, YT - y0) / 13, 0, 1) * .5
        on(bands(d * 1.15 + .22 * n * (d > .02), 4) * (.44 if low > .9 else .66) * q, (96, 82, 66) if low > .9 else (38, 36, 38))   # on the dark road the dirt is the lighter one
    return np.dstack([c, a])
def _front():   # wall over sheen, ready to lay on: colour * a, and what is left of the night
    L = _wall(); q = _sheen(); k = L.m[CUT] > 0; c, a = q[..., :3].copy(), q[..., 3].copy(); c[k] = ink(L)[k]; a[k] = 1; return c, 1 - a[..., None]

# ---------------------------------------------------------------- the print
def _print():   # a small hand pressed flat: 0..1 how much grease, on the wall page. Same hand as in the film: thumb on the right
    L = page(); z = PH / 32.5; X = (L.xx - PX) / z; Y = (L.yy - PY) / z - 3.6; f = np.zeros(L.m.shape, np.float32)
    def pad(x, y, rx, ry, a=0., v=1.):   # one soft cushion, turned by a degrees
        c, s_ = np.cos(np.radians(a)), np.sin(np.radians(a)); u, w = (X - x) * c + (Y - y) * s_, -(X - x) * s_ + (Y - y) * c; d = np.hypot(u / rx, w / ry); f[:] = np.maximum(f, np.clip((1.12 - d) * 3.2, 0, 1) * v)
    for x, a, n in ((-6.8, -20, 7.9), (-2.4, -6, 10.3), (2.2, 5, 9.9), (6.5, 20, 7.5)):   # four short fingers, thicker at the tip; the grease is thin where the joints fold
        s_, c = np.sin(np.radians(a)), np.cos(np.radians(a)); p = ((X - x) * s_ - (Y + 5.) * c) / n; o = np.abs((X - x) * c + (Y + 5.) * s_); q = np.clip(p, 0, 1); fold = np.exp(-((p - .36) / .055) ** 2) + np.exp(-((p - .68) / .05) ** 2)
        d = np.hypot(o, (p - q) * n) / (1.95 + .42 * q - .16 * fold); f[:] = np.maximum(f, np.clip((1.1 - d) * 3.2, 0, 1) * (.86 + .14 * q - .22 * fold))
    pad(0, 3.2, 7.6, 7.2, 0, .44); pad(-3.4, -1.2, 4.9, 3.3, -8, .92); pad(3.4, -1.4, 5.0, 3.1, 8, .92); pad(-5.0, 5.2, 3.2, 5.6, 8, .95); pad(4.6, 6., 3.9, 5.2, 24, 1.); pad(-.2, 10.1, 4.8, 2.0, 0, .80)   # palm: roots of the fingers, both balls, heel; hollow in the middle
    pad(8.6, 3.0, 2.3, 4.2, 48, .80); pad(11.9, -.6, 2.15, 3.7, 36, 1.)   # thumb
    n, m = blobs(L.m.shape, 71, 5, 2), blobs(L.m.shape, 72, 11, 2); f *= np.clip(.92 + .24 * n + .22 * m, 0, 1.1); rid = (np.hypot(X, Y - 26) * z).astype(int) % 4 == 0; f = np.where(rid & (f > .5), f - .20, f)   # fine lines of the skin
    lines = np.zeros(L.m.shape, bool)
    for q in ([(-7.2, 1.0), (-2, 1.6), (3, .4), (6, -2.2)], [(-6.4, 4.6), (-1, 4.0), (4, 1.4), (7.4, .4)], [(-.6, 9.2), (.6, 5.4), (3.4, 2.4), (6.6, .8)]): lines |= L.line([(PX + x * z, PY + (y + 3.6) * z) for x, y in crv(q, False)], 1)
    f[lines] *= .45; return bands(f[CUT], 5) * (f[CUT] > .12)
def _tint(): return np.array((150, 180, 180)) + np.array((72, 26, -28)) * np.clip((PY + 26 - YT) / 62, 0, 1)[..., None]   # cold grease; the upper parts take the lamp

# ---------------------------------------------------------------- the shot
def slide(u):   # 0..1 -> 0..1: soft start, even way down, soft stop
    r = .25; g = lambda x: x / 2 - r / 6.2831853 * np.sin(np.pi * x / r)   # way covered in a cosine ramp of length r
    u = float(np.clip(u, 0, 1)); return (g(u) if u < r else 1 - r - g(1 - u) if u > 1 - r else u - r / 2) / (1 - r)
def look(t, T): return round(TRAVEL * slide((t / T - GO) / (SEEN - GO)))
def turn(t, T):
    y0 = look(t, T); s = np.s_[y0:y0 + H]; c, a = once(_front); img = outside(t, y0) * a[s] + c[s]; k = float(np.clip((t / T - CATCH) / (SEEN - CATCH), 0, 1)); k = k * k * (3 - 2 * k)
    p = once(_print)[s] * (.34 + .60 * k); img += (once(_tint)[s] + 40 * k - img) * p[..., None]; return np.clip(img, 0, 255).astype(np.uint8)

if __name__ == '__main__':   # python3 glass.py [out dir]: contact sheet, neighbours, self-check
    import time; out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/087405508710/scratchpad/p4/glass'; os.makedirs(out, exist_ok=True)
    for T in (3.7, 3.3, 4.5):
        n = round(T * FPS); y = [look(i / FPS, T) for i in range(n)]; d = np.diff(y); assert (d >= 0).all() and y[0] == 0 and y[-1] == TRAVEL and (T < 3.7 or d.max() <= 11) and abs(np.diff(d)).max() <= 2, d
        for t in (0, T / 2, T - 1 / FPS): i = turn(t, T); assert i.shape == (H, W, 3) and i.dtype == np.uint8 and (i == turn(t, T)).all()
    T = 3.7; g = once(_print) > 0; ry, rx = np.where(g); assert ry.min() > H and 60 < ry.min() - TRAVEL and ry.max() - TRAVEL < 290 and rx.max() < 230; print('print at rest: x', rx.min(), rx.max(), 'y', ry.min() - TRAVEL, ry.max() - TRAVEL)
    c = []; ring = np.zeros_like(g); ring[PY - 40:PY + 40, PX - 38:PX + 40] = True; ring &= ~g; lum = []
    for i in range(round(T * FPS)):
        a = time.time(); f = turn(i / FPS, T); c.append(time.time() - a)
        if i / FPS >= SEEN * T: q = f.mean(2); lum.append(q[(once(_print) > .7)[TRAVEL:]].mean() - q[ring[TRAVEL:]].mean())
    assert min(lum) > 80, min(lum); print('frame %.3f, first %.1f s, slowest later %.3f; print lighter than the glass by %.0f..%.0f; peak %d px' % (np.median(c), c[0], max(c[1:]), min(lum), max(lum), max(np.diff([look(i / FPS, T) for i in range(round(T * FPS))]))))
    save(np.hstack([turn(t, T) for t in (0, .25 * T, .5 * T, .75 * T, T - 1 / FPS)]), f'{out}/turn.png', 1); save(turn(T - 1 / FPS, T), f'{out}/rest.png', 3); save(turn(.2 * T, T), f'{out}/top.png', 3)
    for n, u in (('start', GO), ('fast', .5), ('stop', SEEN)): save(np.hstack([turn(u * T + (i - 4) / FPS, T) for i in range(8)]), f'{out}/{n}.png', 1)
