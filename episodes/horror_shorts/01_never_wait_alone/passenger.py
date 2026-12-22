# The Passenger: too tall, too still, very polite. Lit from the LEFT (the lamp), cold on the right.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import numpy as np
from engine.px import *

# ---- mouth timing of "Good. Now there are two of us.": (start second, mouth shape). Retime here when the voice is final.
TALK = [(0, 'rest'), (.22, 'g'), (.31, 'oo'), (.50, 'd'), (.64, 'rest'), (1.18, 'd'), (1.26, 'ah'), (1.36, 'oo'), (1.43, 'th'), (1.52, 'eh'), (1.70, 'ah'),   # Whisper word times of voice/line07.wav + .22 s
        (1.98, 'd'), (2.08, 'oo'), (2.38, 'uh'), (2.50, 'f'), (2.60, 'uh'), (2.74, 's'), (2.96, 'rest')]
# shape: half width, opening, roundness 0..1, upper teeth rows, lower teeth rows, jaw drop, corner lift, tongue
MOUTH = {'rest': (18, 0, 0, 0, 0, 0, 1, 0), 'g': (15, 2, .1, 0, 0, 1, 0, 0), 'oo': (9, 4, 1, 0, 0, 2, 0, 0), 'd': (16, 2, 0, 0, 0, 1, 0, 0), 'th': (15, 3, 0, 0, 0, 1, 0, 1),
         'ah': (15, 8, .3, 1, 0, 5, 0, 1), 'eh': (17, 5, .1, 1, 0, 3, 1, 0), 'uh': (14, 5, .3, 0, 0, 3, 0, 0), 'f': (15, 1, 0, 0, 0, 0, 0, 0), 's': (18, 2, 0, 0, 0, 1, 1, 0),
         'grin': (21, 1, 0, 0, 0, 0, 3, 0), 'smile': (24, 0, 0, 0, 0, 0, 5, 0)}

# ---- helpers
def q(s): return (np.clip(np.floor(np.asarray(s, np.float32) * 8), 0, 7) + .5) / 8   # snap to the middle of a ramp step: clean clusters, no dither mush
def grow(k): return k | sh(k, 1, 0) | sh(k, -1, 0) | sh(k, 0, 1) | sh(k, 0, -1)
def part(L, k, mat, shade, glow=0): L.put(grow(k) & ~k, 'void', .3); L.put(k, mat, shade, glow)   # a piece with its own dark contour
def bits(L, x, y, rows, mat):   # hand-placed pixels: digit = ramp step, '.' = leave
    for j, r in enumerate(rows):
        for i, c in enumerate(r):
            if c != '.': L.put(L.rect(x + i, y + j, 1, 1), mat, (int(c) + .5) / 8)
def g2(L, cx, cy, sx, sy): return np.exp(-((L.xx - cx) / sx) ** 2 - ((L.yy - cy) / sy) ** 2)
def limb(L, pts, rad, mat, base, amp=.3, light=(-.6, -.8), edge=True, tex=None, join=None):   # tapered round limb along a polyline, shaded like a cylinder
    P = np.array(pts, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; t = np.linspace(0, d[-1], max(2, int(d[-1] / 1.5)))
    X, Y, R = np.interp(t, d, P[:, 0]), np.interp(t, d, P[:, 1]), np.interp(t, d, rad); m = max(rad) + 2
    y0, y1 = [int(np.clip(v + PAD, 0, L.m.shape[0])) for v in (Y.min() - m, Y.max() + m)]; x0, x1 = [int(np.clip(v + PAD, 0, L.m.shape[1])) for v in (X.min() - m, X.max() + m)]
    dx, dy = L.xx[y0:y1, x0:x1, None] - X, L.yy[y0:y1, x0:x1, None] - Y; e = np.hypot(dx, dy) / R; i = e.argmin(-1)[..., None]
    f = lambda a: np.take_along_axis(a, i, -1)[..., 0]; r = R[i[..., 0]]; n = (f(dx) * light[0] + f(dy) * light[1]) / r
    k = np.zeros(L.m.shape, bool); s = np.zeros(L.m.shape, np.float32); k[y0:y1, x0:x1] = f(e) <= 1; s[y0:y1, x0:x1] = base + amp * n
    s = q(s + (tex if tex is not None else 0))
    if edge: c = grow(k) & ~k; L.put(c & ~L.ell(*join) if join else c, 'void', .3)   # join = (x, y, rx, ry): no contour where the limb grows out of the body
    L.put(k, mat, s); return k

# ---- head
def face(L, cx, my, s, mouth='rest'):
    """Gaunt old face, mouth centre at (cx, my), s = size (1 = close-up, brim to chin 145 px). The form is a height field lit from the upper left."""
    hw, op, rnd, tu, tl, jaw, lift, tng = MOUTH[mouth] if isinstance(mouth, str) else mouth
    x, y = (L.xx - cx) / s, (L.yy - my) / s; y = np.where(y > 0, y * 49 / (49 + jaw), y)   # the jaw drops, the head never moves
    w = np.interp(y, [-104, -70, -45, -28, -8, 10, 24, 34, 41, 46, 49], [38, 42, 43, 41, 38, 36, 32, 26, 20, 13, 5]); u = np.clip(x / w, -1, 1); k = (np.abs(x) <= w) & (y > -104) & (y < 49)
    z = 36 * np.sqrt(np.maximum(0, 1 - np.abs(u) ** 2.4))
    for a, b, sx, sy, h in ((0, -50, 5, 18, 7), (28, -34, 13, 10, 4), (25, -6, 9, 15, -7), (0, 35, 12, 7, 6), (0, 18, 12, 4, -4), (0, -2, 24, 13, 2), (0, -13, 2.4, 5, -.5), (30, 16, 6, 9, 3)):
        for sg in ((-1, 1) if a else (1,)): z = z + h * np.exp(-((x - sg * a) / sx) ** 2 - ((y - b) / sy) ** 2)
    zy, zx = np.gradient(z * s); n = np.sqrt(zx ** 2 + zy ** 2 + 1); lit = np.clip((zx * .66 + zy * .42 + .62) / n, 0, 1)
    v = .16 + .66 * lit + .03 * blobs(L.m.shape, 61, 7, 2)
    v -= .20 * ((x > 6) & (x < 15) & (y > -36) & (y < -15 - (x - 6) * .8))                                                                      # the nose throws its shadow to the right
    ys = -38 + .13 * x - 3 * np.exp(-(x / 9) ** 2); g = lambda a, b, sx, sy: np.exp(-((np.abs(x) - a) / sx) ** 2 - ((y - b) / sy) ** 2)            # shadow of the brim: only a hint of sockets, brow, nose
    dim = .235 - .0006 * x - .20 * np.clip((-50 - y + 7 * g(0, -56, 9, 40)) / 18, 0, 1) - .10 * g(18, -58, 12, 9) + .07 * g(0, -50, 3, 13) + .06 * g(28, -43, 9, 4) + .02 * blobs(L.m.shape, 62, 6, 2); v = np.maximum(v, .15); v = np.where(y < ys, dim, v); v = np.where((y >= ys) & (y < ys + 3), np.maximum(v * .70, .15), v)
    if s > .4:
        for ex in (-1, 1): e = L.ell(cx + ex * 44 * s, my - 46 * s, 5 * s, 13 * s); part(L, e, 'pale', q(np.where(y < -44, .14, .40 if ex < 0 else .16))); L.add(L.ell(cx + ex * 45 * s, my - 44 * s, 2.5 * s, 9 * s), -.12)
    part(L, k, 'pale', q(v))
    ln = lambda pts, d, w=1: L.add(L.line([(cx + a * s, my + (b * (49 + jaw) / 49 if b > 0 else b) * s) for a, b in pts], w) & k, d)
    if s > .4:
        for sg, d in ((-1, -.14), (1, -.12)):
            ln([(sg * 10, -25), (sg * 17, -16), (sg * 22, -5), (sg * 23, 6)], d); ln([(sg * 22, 8), (sg * 20, 18)], d)          # folds round the mouth
            ln([(sg * 30, -22), (sg * 27, -8), (sg * 28, 4)], -.12);        # hollow cheek
        for a, b, rx, ry, h in ((9, -27.5, 4.5, 4.5, .50), (-9, -27.5, 4.5, 4.5, .66), (0, -29.5, 7.5, 7.5, .72)):                                 # nose: two wings, then the ball of the tip
            e = L.ell(cx + a * s, my + b * s, rx * s, ry * s) & (y > ys - 1); L.add((grow(e) & ~e) & (y > -29) & k, -.16); L.put(e, 'pale', q(h - .22 * (x - a) / rx - .24 * np.clip((y - b) / ry, 0, 1) - .3 * (y < ys + 2)))
        for sg in (-1, 1): e = L.ell(cx + sg * 5.2 * s, my - 23.6 * s, 2.7 * s, 1.3 * s); L.put(e, 'pale', .08)
        ln([(-8, 19), (0, 17), (8, 19)], -.12)
    if s > .8:   # pores, age spots, upper lip wrinkles
        r = np.random.default_rng(3)
        for _ in range(46):
            a, b = r.uniform(-34, 30), r.uniform(-24, 44)
            if abs(b) > 9 or abs(a) > 24: L.add(L.rect(round(cx + a * s), round(my + b * s), int(r.integers(1, 3)), 1) & k, r.choice([-.125, -.125, .125]))
        for a in (-13, -8, -3, 4, 9, 14): ln([(a, -10), (a * 1.05, -6)], -.12)
    # mouth: thin lips, small even teeth
    mx = (L.xx - cx) / s; my_ = (L.yy - my) / s; a = np.clip(np.abs(mx) / hw, 0, 1); base = -lift * a ** 2.2 + 1.2 * (1 - a) * (op == 0)
    top = base - op * .32 * np.sqrt(1 - a ** 2) - (.8 * (1 - a) - 1.6 * np.exp(-(mx / 2.4) ** 2)) * (1 - rnd); bot = base + op * .68 * np.sqrt(1 - a ** 2); inw = np.abs(mx) <= hw
    tu_, tl_ = 2.4 + 1.4 * rnd, 3 + 2.4 * rnd
    lu = inw & (my_ < top) & (my_ >= top - tu_ * (1 - a ** 3)); ll = inw & (my_ > bot) & (my_ <= bot + tl_ * (1 - a ** 2.5))
    L.put(lu, 'pale', q(.40 - .10 * mx / hw)); L.put(ll, 'pale', q(.60 - .16 * mx / hw)); L.add(inw & (my_ > bot + tl_ * (1 - a ** 2.5)) & (my_ <= bot + tl_ * (1 - a ** 2.5) + 1.2) & (a < .7), -.2)
    cav = inw & (my_ >= top) & (my_ <= bot + .5); L.put(cav, 'void', .5)
    if tng: L.put(cav & (my_ > bot - 1.2 * tng - 1) & (a < .6), 'plum', .42)
    tooth = np.where((np.floor(mx + 40) % 4) == 0, .30, .48 - .008 * mx) if s > .4 else .4
    if tu: L.put(cav & (my_ < top + tu + .6) & (a < .86), 'pale', q(tooth))
    if tl: L.put(cav & (my_ > bot - tl + .4) & (a < .8), 'pale', q(np.asarray(tooth) - .12))
    if not op or lift > 2:
        for sg in (-1, 1): L.put(L.rect(round(cx + sg * hw * s) - (sg < 0), round(my - lift * s), 2 if s > .4 else 1, 1), 'pale', .12)
    return L
def ticket(L, x, y, w, h, lean):   # old bus ticket, sheared by whole pixels; bottom hides behind the band
    c = lambda i: round((w - i) * lean)
    k = np.zeros(L.m.shape, bool)
    for i in range(w): k |= L.rect(x + i, y + c(i) + (i % 5 == 2), 1, h - c(i))
    g = blobs(L.m.shape, 88, 6, 2); part(L, k, 'paper', q(.72 + .09 * g - .012 * (L.xx - x))); L.add(k & ~sh(k, 1, 0), .1); L.add(k & ~sh(k, -1, 0), -.15)
    if w > 20:
        for i in range(2, w - 2):
            for b in (4, 21): L.put(L.rect(x + i, y + c(i) + b, 1, 1), 'red', .45)
        for i, ch, b, z in ((5, '1', 3, 16), (12, '3', 3, 16), (5, 'O', 22, 8), (11, 'N', 22, 8), (18, 'E', 22, 8), (4, 'W', 30, 8), (12, 'A', 30, 8), (19, 'Y', 30, 8)): L.text(x + i, y + c(i) + b, ch, 'paper' if z > 8 else 'red', .12 if z > 8 else .36, z)
        L.put(L.rect(x + w - 5, y + c(w - 5) + 8, 2, 2), 'void', .5); f = L.line([(x + 1, y + 42), (x + w - 2, y + 39)], 1) & k; L.add(f, -.13); L.add(sh(f, 0, 1) & k, .1)
    else:
        for i in range(1, w - 1): L.put(L.rect(x + i, y + c(i) + 2, 1, 1), 'red', .45)
        bits(L, x + 2, y + 6, ('0.000', '0...0', '0..00', '0...0', '0.000'), 'paper')
def hat(L, cx, by, s):
    """Wide felt hat; by = y of the crown's foot, brim reaches 115*s to each side."""
    x, y = (L.xx - cx) / s, (L.yy - by) / s; u = np.clip(x / 116, -1, 1); c = 8 * (1 - np.clip(x / 51, -1, 1) ** 2); big = s > .8
    felt = .05 * blobs(L.m.shape, 41, max(3, int(9 * s)), 2) + .045 * streaks(L.m.shape, 42, 2, 7, keep=.6)
    p = [(-52, 10), (-50, -20), (-47, -52), (-44, -72), (-36, -88), (-24, -94), (-10, -92), (0, -87), (12, -91), (24, -96), (36, -91), (44, -75), (47, -50), (50, -20), (52, 10)]
    k = L.poly([(cx + a * s, by + b * s) for a, b in p]) & (y < c + 3)
    v = .64 - .26 * (x / 50) * (x / 50 > 0) - .16 * (x / 50 < -.82) + .16 * np.exp(-((x + 30) / 13) ** 2) + .10 * np.clip((-y - 60) / 30, 0, 1)
    for a, b, sx, sy, h in ((-15, -78, 8, 20, -.20), (17, -76, 7, 22, -.13), (0, -80, 5, 16, .08), (-34, -40, 5, 16, .05), (10, -48, 16, 4, -.07)): v = v + h * np.exp(-((x - a) / sx) ** 2 - ((y - b) / sy) ** 2)
    part(L, k, 'coat', q(v + felt)); L.add(k & ~sh(k, 1, 1), .13)
    b = k & (y > c - 25) & (y < c - 5); rib = streaks(L.m.shape, 43, 3, 12, keep=.5)
    if s > .4: ticket(L, round(cx - 41 * s), round(by - 62 * s), round(23 * s), round(50 * s), .12)
    L.put(b, 'red', q(.40 - .22 * (x / 50) * (x > 0) + .10 * np.exp(-((x + 32) / 10) ** 2) + .06 * rib)); L.put(b & ~sh(b, 0, 1), 'red', .56 if big else .5); L.put(k & (y >= c - 5), 'void', .5); L.put(grow(b) & ~b & (y < c - 20) & k, 'void', .4)
    if big:   # ribbon bow on the dark side, loose thread
        for pts in ([(34, -20), (48, -26), (48, -6), (34, -8)],): z = L.poly([(cx + a, by + b_) for a, b_ in pts]) & k; part(L, z, 'red', q(.26 + .05 * rib)); L.add(z & ~sh(z, 1, 1), .1)
        L.put(L.line([(cx - 14, by - 1), (cx - 12, by - 6), (cx - 13, by - 10)], 1), 'red', .62)
    # brim: top surface, rolled edge, underside
    up_, lo = -13 + 9 * (1 - u ** 2), -11 + 29 * (1 - np.abs(u) ** 2.3); wav = 1.2 * np.sin(x / 17 + 1); f = (np.abs(x) < 115) & (y >= np.where(np.abs(x) < 51, c, up_ + wav)) & (y <= lo + wav)
    if big: f &= ~L.ell(cx + 74, by + 13, 4, 3)
    v = .64 - .16 * u + .12 * np.exp(-((x + 62) / 26) ** 2) - .15 * (np.abs(x) < 54) * (y < c + 5) + felt
    und = sh(f, 0, max(2, round(4 * s))) & ~f; L.put(grow(und | f) & ~f, 'void', .3); L.put(und, 'coat', .12); L.put(f, 'coat', q(v))
    e = f & ~sh(f, 0, -1); L.add(e, .14 - .16 * (x > 40)); L.add(sh(e, 0, -1) & f, -.12)
    if big:
        for i in range(-108, 110, 5): j = int(round(by + (-11 + 29 * (1 - abs(i / 116) ** 2.3) + 1.2 * np.sin(i / 17 + 1)))) - 4; L.add(L.rect(cx + i, j, 3, 1) & f, -.14 if i % 3 else .1)
        for a, b_, n in ((-88, 0, 5), (-70, 6, 7), (-50, 11, 4), (30, 13, 5)): L.add(L.rect(cx + a, by + b_, n, 1) & f, .13)
    return L

# ---- shoulders, collar, shirt
def bust(L, cx, my, s):
    P = lambda pts: L.poly([(cx + a * s, my + b * s) for a, b in pts]); x, y = (L.xx - cx) / s, (L.yy - my) / s; big = s > .8
    tw = .045 * streaks(L.m.shape, 51, 2, 8, keep=.5) + .05 * blobs(L.m.shape, 52, max(4, int(13 * s)), 3)
    k = P([(-46, 20), (46, 20), (50, 92), (-50, 92)]); part(L, k, 'coat', .13)                                      # inside of the raised collar
    k = P([(-22, 20), (22, 20), (21, 72), (-21, 72)]); part(L, k, 'pale', q(np.clip(.27 - .007 * (x + 8) - .10 * (y < 55), .06, .9)))   # neck
    k = P([(-30, 52), (-14, 66), (0, 72), (14, 66), (30, 52), (44, 230), (-20, 230)]); part(L, k, 'white', q(.40 - .10 * (x > 4) + tw)); 
    for sg in (-1, 1): z = P([(sg * 25, 45), (sg * 2, 65), (sg * 13, 84), (sg * 28, 68)]); part(L, z, 'white', q(.54 - .2 * (sg > 0) + tw)); L.add(z & ~sh(z, 1, 1), .1)
    k = P([(-7, 66), (6, 66), (8, 78), (4, 82), (11, 200), (-12, 200), (-5, 82), (-8, 78)]); part(L, k, 'plum', q(.36 - .02 * x + tw)); L.add(P([(-5, 81), (4, 81), (4, 83), (-5, 83)]), -.2)
    # shoulders
    k = P([(-40, 62), (-66, 84), (-88, 98), (-99, 120), (-106, 180), (-114, 620), (-6, 620), (-9, 190), (-22, 110)]); r = P([(40, 62), (66, 84), (86, 98), (97, 120), (104, 180), (112, 620), (-6, 620), (-9, 190), (22, 110)])
    fold = sum(h * np.exp(-((x - a - (y - 110) * m) / w) ** 2) for a, m, w, h in ((-80, -.10, 5, -.12), (-73, -.10, 4, .08), (-52, .12, 6, -.10), (-46, .12, 4, .07), (62, -.08, 6, -.10), (80, .1, 5, -.08), (72, .1, 3, .07)))
    v = .60 - .0014 * x + 1.15 * fold + tw - .0005 * np.clip(y - 90, 0, 200) + .10 * np.exp(-((y - 95 - .5 * (np.abs(x) - 80)) / 9) ** 2) * (x < 0)
    part(L, r, 'coat', q(v - .06)); L.add(r & ~sh(r, -1, 0), .14); part(L, k, 'coat', q(v)); L.add(k & ~sh(k, 1, 1), .14)
    for sg in (-1, 1):   # sleeve seam
        for i in range(0, 330, 6 if big else 8): L.add(L.rect(cx + sg * (84 + 10 * np.sin(i / 60)) * s, my + (104 + i) * s, 1, max(1, round(3 * s))), -.13)
    # lapels and turned-up collar
    for sg in (1, -1):
        z = P([(sg * 46, 74), (sg * 60, 118), (sg * 44, 124), (sg * 50, 134), (sg * 8, 236), (sg * -6, 230), (sg * 14, 96)]); part(L, z, 'coat', q(.66 - .10 * (sg > 0) + tw)); L.add(z & ~sh(z, 1, 1), .13); L.add(z & ~sh(z, -1, -1), -.13)
        z = P([(sg * 55, 14), (sg * 45, 18), (sg * 33, 42), (sg * 9, 84), (sg * 28, 116), (sg * 62, 96), (sg * 64, 60)]); part(L, z, 'coat', q(.70 - .15 * (sg > 0) + tw - .10 * np.exp(-((np.abs(x) - 50 + .2 * (y - 60)) / 4) ** 2))); L.add(z & ~sh(z, 1, 1), .16); L.add(z & ~sh(z, -1, -1), -.12)
        if big:
            for i in range(0, 20): a = i / 19; L.add(L.rect(round(cx + sg * (31 + 27 * a)), round(my + 111 - 18 * a), 1 + (i % 3 > 0), 1), -.14 if i % 3 else .1)
    if big:   # worn threads
        r = np.random.default_rng(9)
        for a, b, n, d in ((-55, 15, 13, -1), (-41, 26, 9, 1), (-22, 64, 14, 1), (-63, 93, 16, -1), (-30, 116, 12, 1), (54, 15, 9, 1), (27, 116, 13, -1), (-50, 134, 10, -1)):
            L.put(L.line([(cx + a * s + d * (i * .45 + 2 * np.sin(i / 3)), my + b * s + i * (.9 if b > 60 else -.35)) for i in range(n)], 1), 'coat', .94 if a < 0 else .82)
    # mismatched buttons
    for (a, b, mat, v) in ((-14, 170, 'glow', .45), (-12, 200, 'red', .55), (-14, 228, 'paper', .7)):
        z = L.ell(cx + a * s, my + b * s, 5.4 * s + .2, 5.4 * s + .2); part(L, z, mat, v); L.rim(z, -1, -1, .15, -.25)
        if big:
            for i, j in ((-2, -1), (1, -1), (-2, 1), (1, 1)): L.put(L.rect(round(cx + a * s) + i, round(my + b * s) + j, 1, 1), 'void', .4)
    return L

@cached
def _glass():
    L = Layer(); bust(L, 135, 214, .5); face(L, 135, 214, .5, 'smile'); hat(L, 135, 164, .5); return L
def behind_glass():
    """Bust seen through the bus door window: centred x 135, hat top y 116, face y 172..238 (mouth y 214), brim x 78..192, shoulders x 80..190, coat runs past the bottom edge.
    No glass and no door: transparent surround. Reads at light 1. Ember glint position: (127, 184)."""
    return _glass()

# ---- hand: a real 3-D finger chain seen from the palm side; curling fingers fold toward the viewer
def finger(L, F, u0, v0, bend, ln, rad, base, tip_nail, light=(-.55, -.85), wob=None):
    a = np.cumsum(np.radians(bend)); u, z, pts = u0, 0., [(u0, v0)]
    for i, l in enumerate(ln): u += l * np.cos(a[i]); z += l * np.sin(a[i]); pts.append((u, v0 + z * .22 + (wob[i + 1] * max(0, np.cos(a[i])) if wob else 0)))
    c = np.cos(a) >= 0; i = 0
    while i < len(ln):   # straight runs are one limb; a run folded back over the last one gets its own contour
        j = i
        while j + 1 < len(ln) and c[j + 1] == c[i]: j += 1
        P, R = [], []
        for n in range(i, j + 2):
            P.append(pts[n]); R.append(rad[n] * 1.0)
            if n <= j: P.append(tuple((np.array(pts[n]) * .5 + np.array(pts[n + 1]) * .5))); R.append((rad[n] + rad[n + 1]) / 2 * .74)   # bony: thinner between the joints
        limb(L, [F(*p) for p in P], R, 'pale', base + (.05 if not c[i] else 0), .27, light, join=(*F(*pts[0]), rad[0] * 1.25, rad[0] * 1.25) if wob and i == 0 else None); i = j + 1
    for n in range(1, len(ln)):   # creases at the joints
        d = np.array(pts[n + 1]) - pts[n]; d = d / (np.hypot(*d) + 1e-6); w = rad[n] * .62
        for o in (-1.4, 1.4): L.add(L.line([F(pts[n][0] + d[0] * o - d[1] * e, pts[n][1] + d[1] * o + d[0] * e) for e in (-w, w * .5)], 1), -.13)
    p, d = np.array(pts[-1]), np.array(pts[-1]) - pts[-2]; d = d / (np.hypot(*d) + 1e-6)
    if tip_nail == 'front':   # folded finger: the nail faces us
        q0 = p - d * rad[-1] * .2; k = limb(L, [F(*(q0 - d * 2.5)), F(*(q0 + d * 3))], [rad[-1] * .62, rad[-1] * .5], 'pale', .88, .08, light, edge=False); L.add(k & ~sh(k, 1, 1), .12)
    else: limb(L, [F(*(p + d * rad[-1] * .7 + (0, -1))), F(*(p + d * (rad[-1] + 7) + (0, -.6)))], [2.7, .9], 'pale', .86, .1, light)
    return pts
AIM = np.radians(40)
def hand(L, wx, wy, s, op, base=.52):
    """Pointing hand, wrist at (wx, wy). op 0 = index curled in with the others, 1 = unfolded (one joint too many)."""
    F = lambda u, v: (wx + s * (u * np.cos(AIM) + v * np.sin(AIM)), wy + s * (-u * np.sin(AIM) + v * np.cos(AIM)))
    sk = lambda *a: [r * s for r in a]
    limb(L, [F(-34, 1), F(-8, 0), F(8, 0)], sk(13, 12.5, 15), 'pale', base - .04, .28)
    k = L.poly([F(*p) for p in ((-2, -13), (14, -20), (36, -22), (56, -21), (60, -10), (60, 14), (54, 27), (34, 28), (12, 20), (-2, 13))]); u = (L.xx - wx) * np.cos(AIM) - (L.yy - wy) * np.sin(AIM); v = (L.xx - wx) * np.sin(AIM) + (L.yy - wy) * np.cos(AIM); u, v = u / s, v / s
    lump = .13 * np.exp(-((u - 20) / 15) ** 2 - ((v + 11) / 9) ** 2) + .08 * np.exp(-((u - 24) / 16) ** 2 - ((v - 17) / 8) ** 2) - .12 * np.exp(-((v - 3 - u * .05) / 4) ** 2) * (u > 4)
    part(L, k, 'pale', q(base - .006 * v + lump)); L.put(limb_join(L, F, s) , 'pale', q(base - .02 - .006 * v))
    for pts in ([(10, 4), (22, -2), (34, -4), (44, -12)], [(30, 12), (40, 4), (52, 0)]): L.add(L.line([F(*p) for p in pts], 1), -.14)
    for v0, l, r0 in ((24, .80, 5.6), (13.5, .95, 6.4), (1.5, 1.0, 6.8)): finger(L, F, 52, v0, (22, 104, 62), [27 * l, 25 * l, 17 * l], sk(r0, r0 * .98, r0 * .92, r0 * .72), base - .05 - .003 * v0, 'front')
    f = lambda i: 1 - np.clip(op * 1.75 - i * .25, -.12, 1.06); b = (16 * f(0) - 1, 100 * f(1) + 3, 72 * f(2) - 4, 34 * f(3) + 5); w = (0, 2.5, -1.5, 3, 1)
    finger(L, F, 53, -12, b, [36, 34, 30, 25], sk(7.4, 7.0, 6.2, 5.2, 3.6), base + .03, 'side' if op > .6 else 'front', wob=w)
    limb(L, [F(6, -13), F(26, -24), F(44, -29), F(61, -27)], sk(9.5, 8.6, 7.2, 4.8), 'pale', base + .06, .26, join=(*F(6, -12), 13 * s, 13 * s))   # thumb laid along the top
    for o in (0, 3): L.add(L.line([F(42 + o, -34), F(43 + o, -26)], 1), -.13)
    limb(L, [F(56, -31.5), F(64, -30)], sk(2.6, 1.4), 'pale', .90, .05, edge=False)
    return F
def limb_join(L, F, s): return L.poly([F(*p) for p in ((-6, -10), (6, -13), (6, 13), (-6, 10))])   # hides the contour between wrist and palm

NP = 14   # steps of the unfolding finger
@cached
def _reach(i):   # sleeve + hand, one pose
    L = Layer(); wx, wy = 88, 262; hand(L, wx, wy, 1, i / NP)
    F = lambda u, v: (wx + u * np.cos(AIM) + v * np.sin(AIM), wy - u * np.sin(AIM) + v * np.cos(AIM)); u = (L.xx - wx) * np.cos(AIM) - (L.yy - wy) * np.sin(AIM); v = (L.xx - wx) * np.sin(AIM) + (L.yy - wy) * np.cos(AIM)
    tw = .05 * streaks(L.m.shape, 71, 2, 9, keep=.45) + .05 * blobs(L.m.shape, 72, 14, 3)
    k = L.poly([F(-60, -20), F(-15, -18), F(-13, 0), F(-15, 19), F(-60, 22)]); part(L, k, 'white', q(.52 - .008 * v + tw)); L.add(k & (np.abs(u + 18) < .6), -.14)            # yellowed shirt cuff
    k = L.poly([F(-230, -62), F(-120, -42), F(-60, -34), F(-24, -31), F(-21, -12), F(-23, 6), F(-20, 18), F(-24, 32), F(-60, 36), F(-120, 50), F(-230, 74)])
    fold = sum(h * np.exp(-((u - a - m * v) / w) ** 2) * np.clip((v * sg + 46) / 40, 0, 1) for a, m, w, h, sg in ((-52, .5, 5, -.16, 1), (-45, .5, 4, .10, 1), (-84, -.45, 6, -.15, -1), (-76, -.45, 4, .10, -1), (-112, .6, 7, -.16, 1), (-103, .6, 5, .09, 1), (-150, -.4, 8, -.14, -1)))
    part(L, k, 'coat', q(.62 - .0050 * v + fold + tw)); L.add(k & ~sh(k, 1, 1), .16)
    c = k & (u > -40); L.add(c, .04); L.add(k & (np.abs(u + 40) < .8), -.2); L.add(k & (np.abs(u + 42) < .8), .1); 
    for i_ in range(-28, 32, 5): L.add(L.line([F(-27, i_), F(-27, i_ + 2)], 1) & k, .16)                                                                             # cuff stitches
    for (a, b, mat, sh_) in ((-33, 14, 'metal', .75), (-33, 24, 'paper', .6)): z = L.ell(*F(a, b), 4, 4); part(L, z, mat, sh_); L.rim(z, -1, -1, .15, -.25); L.put(L.rect(*[round(p) for p in F(a, b)], 1, 1), 'void', .4)
    r = np.random.default_rng(6)
    for b in (-29, -22, -9, -2, 9, 17, 25, 30): n = r.integers(5, 13); L.put(L.line([F(-23 + i_ , b + 2.2 * np.sin(i_ / 2.3 + b)) for i_ in range(int(n))], 1), 'coat', .92 - .004 * b)       # frayed threads
    z = L.poly([F(-100, -14), F(-76, -16), F(-74, 6), F(-98, 9)]); L.add(z, .07); L.rim(z, -1, -1, .12, -.15)                                                         # patch
    for i_ in range(0, 24, 4): L.put(L.line([F(-99 + i_, -17), F(-99 + i_, -12)], 1), 'paper', .3); L.put(L.line([F(-97 + i_, 5), F(-97 + i_, 11)], 1), 'paper', .3)
    return L

# ---- small sprites
def suitcase(L, x, y, w, h):   # worn brown case, two straps, paper tags; (x,y) = top left
    g = .06 * streaks(L.m.shape, 81, 3, 9) + .07 * blobs(L.m.shape, 82, 6, 2); k = L.rect(x, y, w, h) & ~(L.rect(x, y, 1, 1) | L.rect(x + w - 1, y, 1, 1) | L.rect(x, y + h - 1, 1, 1) | L.rect(x + w - 1, y + h - 1, 1, 1))
    a = x + w // 2; part(L, L.rect(a - 4, y - 4, 8, 2) | L.rect(a - 4, y - 3, 2, 3) | L.rect(a + 2, y - 3, 2, 3), 'wood', .42)
    part(L, k, 'wood', q(.52 - .006 * (L.xx - x) + g)); L.rim(k, -1, -1, .16, -.2); L.add(L.rect(x, y + h // 3, w, 1), -.2)
    for sx in (x + 3, x + w - 6): L.put(L.rect(sx, y, 3, h), 'wood', .28); L.put(L.rect(sx, y + h // 3 - 1, 3, 3), 'metal', .7); L.put(L.rect(sx + 1, y + h // 3, 1, 1), 'void', .3)
    for cx, cy in ((x, y), (x + w - 2, y), (x, y + h - 2), (x + w - 2, y + h - 2)): L.put(L.rect(cx, cy, 2, 2) & k, 'metal', .5)
    k = L.rect(a - 4, y + h - 9, 7, 5); L.put(k, 'paper', .62); L.put(L.rect(a - 3, y + h - 7, 5, 1), 'red', .4)
    L.put(L.line([(a + 3, y - 1), (a + 5, y + 2)], 1), 'paper', .4); k = L.rect(a + 3, y + 3, 5, 4) | L.rect(a + 4, y + 7, 5, 3); part(L, k, 'paper', .72); L.put(L.rect(a + 5, y + 5, 2, 1), 'paper', .3); return L
def small_hat(L, x, y, hw, cw, ch):   # y = brim line, hw = brim half width, cw/ch = crown half width/height
    u = (L.xx - x) / cw; f = .05 * streaks(L.m.shape, 44, 2, 5)
    k = L.poly([(x - cw, y), (x - cw + 1, y - ch + 5), (x - cw + 4, y - ch), (x - 1, y - ch + 2), (x + 3, y - ch - 1), (x + cw - 3, y - ch), (x + cw - 1, y - ch + 5), (x + cw, y)]); part(L, k, 'coat', q(.60 - .14 * u + f)); L.add(k & ~sh(k, 1, 1), .14); L.add(L.line([(x - 1, y - ch + 3), (x, y - ch + 9)], 1), -.13)
    L.put(L.rect(x - cw, y - 5, 2 * cw + 1, 4), 'red', q(.44 - .14 * u)); L.put(L.rect(x - cw, y - 1, 2 * cw + 1, 1), 'void', .5)
    k = L.rect(x - cw + 2, y - 11, 5, 7); part(L, k, 'paper', .62); L.put(L.rect(x - cw + 3, y - 9, 3, 1), 'red', .4)
    n = hw // 3; k = L.poly([(x - hw, y - 1), (x - n, y), (x + n, y), (x + hw, y - 1), (x + hw - 5, y + 2), (x + n, y + 4), (x - n, y + 4), (x - hw + 5, y + 2)]); part(L, k, 'coat', q(.62 - .10 * (L.xx - x) / hw + f)); L.add(k & ~sh(k, 0, 1), .1); L.add(k & ~sh(k, 0, -1), -.14)
FACE_S = ['.1112222111000', '.1112222111000', '.1100221001000', '.1100221001000', '.1122321111000', '.4433442221100', '.5566643332110', '.5665541443210', '.5655444443210', '.4566655443210', '..566555443210', '..511111111310', '..56655544310.', '...566554431..', '...455654431..', '....5665431...', '.....45432....']
def small_face(L, x, y, rows=FACE_S): z = Layer(); bits(z, x, y, rows, 'pale'); k = z.m > 0; part(L, k, 'pale', z.s)

@cached
def _seated(pose):
    L = Layer(); x = 178; tw = .05 * streaks(L.m.shape, 91, 2, 6, axis=0) + .04 * blobs(L.m.shape, 92, 7, 2)
    suitcase(L, 199, 342, 22, 20)
    for sg in (1, -1):   # shins and shoes: knees too high
        kx = x + sg * 9; limb(L, [(kx, 326), (kx + sg, 344), (kx, 358)], [5, 4.4, 4], 'coat', .40, .2, (-1, -.2)); k = L.poly([(kx - 5, 357), (kx + 4, 357), (kx + 7 * (1 if sg > 0 else .6), 363), (kx - 8 * (1 if sg < 0 else .6), 363)]); part(L, k, 'void', .8); L.add(k & ~sh(k, 0, 1), .19); L.put(L.rect(kx - 7, 363, 14, 1), 'void', .2)
    k = L.poly([(x - 14, 284), (x - 5, 277), (x + 5, 277), (x + 14, 284), (x + 16, 322), (x + 18, 340), (x + 15, 351), (x + 11, 348), (x + 7, 353), (x + 2, 347), (x - 3, 352), (x - 8, 348), (x - 12, 353), (x - 17, 347), (x - 18, 336), (x - 16, 320)])
    fold = sum(h * np.exp(-((L.xx - x - a - (L.yy - 300) * m) / 1.4) ** 2) * (L.yy > y0) for a, m, h, y0 in ((-10, -.05, -.12, 296), (-7, -.05, .08, 296), (9, .07, -.12, 300), (12, .07, .06, 304), (-3, -.02, -.1, 325), (5, .03, -.1, 328)))
    k0 = k; part(L, k, 'coat', q(.54 - .008 * (L.xx - x) + tw + fold)); L.add(k & ~sh(k, 1, 0), .13); L.add(L.line([(x + 1, 292), (x, 348)], 1), -.2)
    for y, m, v in ((296, 'glow', .40), (304, 'red', .5), (312, 'paper', .65)): L.put(L.rect(x + 3, y, 2, 2), m, v); L.put(L.rect(x + 3, y + 2, 2, 1), 'void', .4)
    k = L.poly([(x - 3, 277), (x + 3, 277), (x + 1, 292)]); L.put(k, 'white', .45); L.put(L.line([(x, 280), (x + 1, 290)], 1), 'plum', .3)
    for sg in (1, -1): k = L.poly([(x + sg * 8, 270), (x + sg * 10, 277), (x + sg * 9, 284), (x + sg, 295), (x + sg * 4, 281)]); part(L, k, 'coat', q(.62 - .10 * (sg > 0) + tw)); L.add(k & ~sh(k, 1, 1), .14)
    z = L.rect(x - 16, 320, 32, 9) & k0; L.add(z, .08); L.add(L.rect(x - 14, 319, 28, 1) & k0, -.2)
    for sg in (1, -1): e = L.ell(x + sg * 9, 331, 7.6, 6.5); part(L, e & (L.yy > 326), 'coat', q(.66 - .10 * (sg > 0) - .035 * (L.yy - 327) + tw)); L.put(e & (L.yy <= 326), 'coat', q(.62 - .10 * (sg > 0) + tw)); L.add(L.rect(x + sg * 9 - 4, 326, 8, 1), .12)
    L.put(L.poly([(x - 2, 332), (x + 2, 332), (x + 3, 350), (x - 3, 350)]), 'coat', .12)
    arms = [-1] + [1] * (pose != 'point')
    for sg in arms:
        limb(L, [(x + sg * 13, 286), (x + sg * 17, 306), (x + sg * 11, 323)], [3.4, 4.3, 4.2], 'coat', .55 - .06 * (sg > 0), .20, (-1, -.3), tex=tw)
        hx = x + sg * 9
        for i in range(4): f = hx - 5 + i * 3; n = (12, 15, 14, 11)[i if sg < 0 else 3 - i]; part(L, L.rect(f, 326, 2, n), 'pale', q(.66 - .05 * i - .1 * (sg > 0) - .012 * (L.yy - 326))); L.add(L.rect(f, 332, 2, 1), -.13); L.put(L.rect(f + (i > 1), 325 + n, 1, 1), 'void', .3)
        k = L.poly([(hx - 5, 326), (hx - 3, 322), (hx + 3, 322), (hx + 5, 326), (hx + 5, 328), (hx - 5, 328)]); L.put(k, 'pale', q(.62 - .1 * (sg > 0))); L.put(L.rect(hx - 4, 321, 8, 1), 'white', .4)
    if pose == 'point':
        limb(L, [(x + 12, 285), (x + 27, 295), (x + 40, 277)], [3.6, 4.6, 4.2], 'coat', .54, .22, (-.8, -.6), tex=tw); L.put(L.line([(x + 38, 272), (x + 45, 278)], 1), 'white', .5)
        limb(L, [(x + 43, 273), (x + 47, 266)], [3.2, 3.6], 'pale', .62, .2); 
        for a in ((x + 49, 270), (x + 50, 267)): limb(L, [a, (a[0] - 2, a[1] + 2)], [1.6, 1.4], 'pale', .5, .15)
        part(L, L.line([(x + 47, 264), (x + 51, 254), (x + 55, 249), (x + 57, 240)], 2), 'pale', .75); limb(L, [(x + 43, 266), (x + 44, 260)], [1.3, 1], 'pale', .75, .1); L.put(L.rect(x + 57, 238, 1, 2), 'pale', .95); L.add(L.rect(x + 51, 252, 3, 1), -.25)
    L.put(L.rect(x - 7, 268, 15, 9) & (L.m == 0), 'coat', .15); small_face(L, x - 7, 256); small_hat(L, x, 253, 21, 10, 19)
    L.put(L.line([(x - 18, 347), (x - 19, 352)], 1), 'coat', .5); return L
def seated(pose='still'): return _seated(pose)

@cached
def _standing():
    L = Layer(); x = 135; tw = .05 * streaks(L.m.shape, 95, 2, 8, axis=0) + .05 * blobs(L.m.shape, 96, 9, 2)
    for sg in (1, -1):
        kx = x + sg * 8; limb(L, [(kx, 370), (kx, 393)], [5, 4.2], 'coat', .42, .2, (-1, -.2)); k = L.poly([(kx - 5, 391), (kx + 4, 391), (kx + 8 * (1 if sg > 0 else .6), 398), (kx + 8 * (1 if sg > 0 else .6), 400), (kx - 8 * (1 if sg < 0 else .6), 400), (kx - 8 * (1 if sg < 0 else .6), 397)]); part(L, k, 'void', q(.75 + .02 * (kx - L.xx))); L.add(k & ~sh(k, 1, 1), .2); L.put(L.rect(kx - 8, 400, 17, 1), 'void', .1)
    k = L.poly([(x - 22, 276), (x - 8, 266), (x + 8, 266), (x + 22, 276), (x + 21, 317), (x + 23, 362), (x + 24, 384), (x + 21, 381), (x + 19, 388), (x + 15, 383), (x + 12, 389), (x + 6, 384), (x + 1, 388), (x - 5, 383), (x - 10, 389), (x - 14, 384), (x - 18, 389), (x - 21, 382), (x - 25, 387), (x - 23, 360), (x - 21, 317)])
    fold = sum(h * np.exp(-((L.xx - x - a - (L.yy - 330) * m) / w) ** 2) * np.clip((L.yy - y0) / 12, 0, 1) for a, m, w, h, y0 in ((-13, -.14, 2, -.13, 325), (-9, -.14, 1.6, .10, 325), (-3, -.04, 1.6, -.12, 345), (8, .07, 2, -.12, 330), (12, .10, 1.6, .09, 330), (17, .14, 2, -.12, 340)))
    part(L, k, 'coat', q(.62 - .006 * (L.xx - x) + tw + fold)); L.add(k & ~sh(k, 1, 0), .13); L.add(L.line([(x + 1, 307), (x + 2, 386)], 1), -.22); L.add(L.line([(x - 20, 324), (x + 20, 324)], 1), -.08)
    k = L.poly([(x - 6, 264), (x + 6, 264), (x + 1, 304)]); part(L, k, 'white', q(.48 - .02 * (L.xx - x))); L.put(L.poly([(x - 1, 270), (x + 2, 270), (x + 2, 296), (x, 300)]), 'plum', .38)
    for sg in (1, -1):
        k = L.poly([(x + sg * 9, 273), (x + sg * 14, 284), (x + sg * 11, 286), (x + sg * 2, 310), (x + sg * 0, 307), (x + sg * 5, 278)]); part(L, k, 'coat', q(.68 - .1 * (sg > 0) + tw)); L.add(k & ~sh(k, 1, 1), .13)
        k = L.poly([(x + sg * 11, 257), (x + sg * 14, 267), (x + sg * 13, 275), (x + sg * 7, 280), (x + sg * 4, 274), (x + sg * 8, 265)]); part(L, k, 'coat', q(.72 - .12 * (sg > 0) + tw)); L.add(k & ~sh(k, 1, 1), .15)
    for y, m, v in ((314, 'glow', .45), (331, 'red', .52), (348, 'paper', .7), (365, 'metal', .5)): z = L.rect(x + 4, y, 3, 3); part(L, z, m, v); L.add(L.rect(x + 6, y + 2, 1, 1), -.25); L.put(L.rect(x + 5, y + 1, 1, 1), 'void', .4)
    for sg in (-1, 1): z = L.poly([(x + sg * 9, 339), (x + sg * 19, 336), (x + sg * 20, 343), (x + sg * 9, 346)]); part(L, z, 'coat', q(.68 - .1 * (sg > 0) + tw))
    z = L.rect(x - 20, 362, 8, 8); L.add(z, .08); L.rim(z, -1, -1, .1, -.12); [L.put(L.rect(x - 21 + 3 * i, 361, 1, 2), 'paper', .35) for i in range(4)]
    suitcase(L, 153, 362, 36, 27)
    for sg in (-1, 1):
        limb(L, [(x + sg * 19, 278), (x + sg * 25, 313), (x + sg * 28, 346)], [3.6, 5, 4.8], 'coat', .64 - .08 * (sg > 0), .20, (-1, -.35), tex=tw); hx = x + sg * 29
        for y in (306, 312): L.add(L.line([(x + sg * 20, y), (x + sg * 28, y - 3)], 1), -.12)
        L.put(L.rect(hx - 5, 349, 10, 2), 'white', .5 - .1 * (sg > 0)); L.put(L.rect(hx - 5, 348, 10, 1), 'coat', .15)
        if sg < 0:
            for i in range(4): n = (17, 22, 21, 16)[i]; part(L, L.rect(hx - 5 + i * 3, 357, 2, n), 'pale', q(.70 - .05 * i - .010 * (L.yy - 357))); L.add(L.rect(hx - 5 + i * 3, 365, 2, 1), -.14)
            limb(L, [(hx + 5, 354), (hx + 7, 364)], [1.6, 1.2], 'pale', .5, .1)
        k = L.poly([(hx - 4, 351), (hx + 4, 351), (hx + 6, 358), (hx - 6, 358)]); L.put(k, 'pale', q(.64 - .12 * (sg > 0) - .02 * (L.xx - hx)))
        if sg > 0:
            for i in range(4): part(L, L.rect(hx - 6 + i * 3, 357, 2, 6), 'pale', q(.52 - .05 * i))
    L.put(L.rect(x - 9, 257, 19, 10) & (L.m == 0), 'coat', .15); small_face(L, x - 7, 246); small_hat(L, x, 242, 28, 13, 25); return L
def standing(): return _standing()

# ---- shots
_c = {}
@cached
def _hat_layer(): return hat(Layer(), 135, 109, 1.25)
@cached
def _bust_layer(): return bust(Layer(), 135, 234, 1.25)
@cached
def _post():   # the shelter up close: right post, beam, bench back
    L = Layer(); plank(L, -PAD, 398, W + 2 * PAD, 26, 'wood', .40, 201); plank(L, -PAD, 440, W + 2 * PAD, 30, 'wood', .34, 202); plank(L, 238, -PAD, 34, H + 2 * PAD, 'wood', .40, 203, vert=True); plank(L, -PAD, -PAD, W + 2 * PAD, 36, 'wood', .34, 204); L.add(L.rect(238, 12, 34, 6), -.2); return L
def _mouths():   # every shape plus the in-between before it
    if 'mouths' not in _c:
        seq = [n for _, n in TALK] + ['grin', 'smile']; mid = lambda a, b: tuple((np.array(MOUTH[a], float) + MOUTH[b]) / 2)
        pairs = set(zip(seq, seq[1:])) | {(n, 'grin') for n in MOUTH}; _c['mouths'] = {n: face(Layer(), 135, 234, 1.25, n) for n in set(seq)}
        _c['mouths'] |= {p: face(Layer(), 135, 234, 1.25, mid(*p)) for p in pairs}
    return _c['mouths']
def _mist(t, y0, y1, seed=7, sp=5):   # drifting fog as a light on the woods, moves by whole pixels
    k = ('mist', seed)
    if k not in _c: _c[k] = blobs((H, W * 2), seed, 60, 3); _c[k] = np.minimum(_c[k], _c[k][:, ::-1])
    return np.clip(np.roll(_c[k], int(t * sp), 1)[:, :W] + .25, 0, 1) * np.clip(1 - np.abs(YY - (y0 + y1) / 2) / ((y1 - y0) / 2), 0, 1)
def _motes(img, t, n, seed, x0, x1, y0, y1, lit):   # dust in the lamplight
    r = np.random.default_rng(seed)
    for _ in range(n):
        a, b, p, v = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(0, 6.3), r.uniform(1, 4); x, y = int(a + 6 * np.sin(t * .5 + p)), int(y0 + (b - y0 - v * t) % (y1 - y0))
        if 0 <= x < W and 0 <= y < H and lit[y, x] > .5: img[y, x] = RAMP[MATS['paper'], 5 if np.sin(t * 1.3 + p) > 0 else 4]
def _moth(img, t, cx, cy):
    x, y = int(cx + 15 * np.sin(t * 1.7) + 5 * np.sin(t * 4.1)), int(cy + 9 * np.sin(t * 2.3 + 1)); w = int(t * 15) % 3
    for i in range(-3 + w, 4 - w):
        for j in range(2 if abs(i) > 1 else 3):
            if 0 <= x + i < W and 0 <= y + j - abs(i) // 2 < H: img[y + j - abs(i) // 2, x + i] = RAMP[MATS['paper'], 6 if i < 0 else 4]
GLINT = ['.121.', '24642', '.232.']
def shot_talk(t, T):
    import wide
    if 'body' not in _c: _c.update(body=_bust_layer(), hat=_hat_layer(), post=_post(), w=[wide.sky()] + [wide.woods(i) for i in range(3)])
    M = _mouths(); i = max(j for j, (s, _) in enumerate(TALK) if s <= max(t, 0)); s0, m = TALK[i]; f = M[(TALK[i - 1][1], m)] if i and t - s0 < 1 / 15 else M[m]
    if t > T - .5: f = M[(m, 'grin')] if t < T - .43 else M['grin'] if t < T - .28 else M['grin', 'smile'] if t < T - .2 else M['smile']   # the last s stretches into the smile
    sw = np.sin(t * 1.1); fl = 1 + .03 * np.sin(t * 9) + .02 * np.sin(t * 23); L0 = lamp(10 + 4 * sw, 150, 330, fl, 1, 1.15); li = .52 + .92 * L0; mi = _mist(t, 120, 430); p = t / T - .5; w = _c['w']; dn = np.clip(1 - (YY - 330) / 90, .3, 1)   # the ground mist sinks into the dark behind the bench
    img = compose([(w[0], -14 * p, 0, .8), (w[1], -11 * p, 0, (.8 + .35 * mi) * dn), (w[2], -8 * p, 0, (.72 + .30 * mi) * dn), (w[3], -5 * p, 0, (.62 + .30 * mi + .2 * L0) * dn), (_c['post'], -1 * p, 0, li * .7), (_c['body'], 0, 0, li), (f, 0, 0, li), (_c['hat'], 0, 0, li)])
    g = np.clip((t - (T - .38)) / .25, 0, 1)
    if g > 0:   # one ember under the brim
        for j, r in enumerate(GLINT):
            for k, c in enumerate(r):
                if c != '.': img[158 + j, 110 + k] = RAMP[MATS['eye'], min(6, int(int(c) * g + .5))]
        img = bloom(img, 112, 159, 9, (200, 60, 20), .35 * g, 3)
    img = bloom(img, -6 + 4 * sw, 96, 74, a=.30 * fl); _motes(img, t, 22, 5, 0, 110, 60, 290, L0); _moth(img, t, 26, 84); return img
def _openness(t, T):   # curl in a little, unfold, one step too far, settle, hold
    return np.interp(t, [0, .05, .10, .42, .50, .62], [.06, 0, 0, 1, 1, .95])
@cached
def _brush(i):   # misty undergrowth at the foot of the trees: 0 behind, 1 close to us
    L = Layer(); r = np.random.default_rng(12 + i); mat, y = (('fog3', 386), ('near', 440))[i]
    L.put(L.yy > y + 8 + 6 * np.sin(L.xx / 31 + i), mat, q((.34, .26)[i] + .06 * blobs(L.m.shape, 14 + i, 18, 3)))
    if i == 0: [trunk(L, x, -PAD, y + 34, w, mat, 60 + x, .27, -1, 5) for x, w in ((8, 20), (218, 34))]
    foliage(L, [(x, y + r.integers(-20, 12), r.integers(13, 27), r.integers(9, 20)) for x in range(-20, W + 24, 9)], mat, 15 + i, base=(.36, .40)[i], amp=(.30, .34)[i], dens=.55)
    for _ in range((12, 9)[i]):   # ferns
        x, b = int(r.integers(-10, W + 10)), y + int(r.integers(0, 22))
        for a in (-1.15, -.75, -.3, .2, .65, 1.1):
            n = int(r.integers(16, 27) * (1 + .3 * i))
            for k in range(n):
                f = k / n; X, Y = x + n * f * np.sin(a), b - n * f * np.cos(a) + 9 * f * f * abs(a) * 1.4; h = round(3.2 * (1 - f)) if k % 2 else 0
                L.put(L.rect(round(X), round(Y) - h // 2, 1, h + 1), mat, float(q((.58, .62)[i] + .30 * f)))
    tufts(L, -PAD, W + PAD, lambda x: y + 36 + 5 * np.sin(x / 13), mat, 17 + i, 10, 30, (.40, .50)[i]); return L
def shot_point(t, T):
    import wide
    if 'brush' not in _c: _c.update(reach=[_reach(i) for i in range(NP + 1)], w=[wide.sky()] + [wide.woods(i) for i in range(3)], brush=[_brush(0), _brush(1)])
    w = _c['w']; p = t / T - .5; fl = 1 + .03 * np.sin(t * 9) + .02 * np.sin(t * 23); L0 = lamp(20, 190, 270, fl); li = .52 + .75 * L0; mi = _mist(t, 150, 460, 8, 7); dk = (.56 + .25 * L0) * (1 - .45 * lamp(262, 150, 150, 1, 1, 1.5))   # he points into the darkest part
    img = compose([(w[0], -10 * p, 0, .6), (w[1], -8 * p, 0, dk + .35 * mi), (w[2], -6 * p, 0, dk + .28 * mi), (w[3], -4 * p, 0, dk + .2 * mi), (_c['brush'][0], -3 * p, 0, dk + .05 + .45 * mi), (_c['brush'][1], -1 * p, 0, .8 + .35 * mi), (_c['reach'][int(round(_openness(t, T) * NP))], 0, 0, li)])
    img = bloom(img, -20, 170, 90, a=.28 * fl); _motes(img, t, 20, 6, 0, 130, 90, 300, L0); return img

if __name__ == '__main__':
    import time; out = '/tmp/claude-0/s/087405508710/scratchpad/passenger/'; os.makedirs(out, exist_ok=True)
    for fn, T in ((shot_talk, 3.4), (shot_point, 1.2)):
        a = time.time(); fn(0, T); b = time.time(); ms = []
        for n, t in enumerate((0, T / 2, T - 1 / 30)):
            a2 = time.time(); i = fn(t, T); ms.append(time.time() - a2); assert i.shape == (H, W, 3) and i.dtype == np.uint8; assert (i == fn(t, T)).all(); save(i, f'{out}{fn.__name__}_{n}.png', 3)
        print(fn.__name__, f'build {b - a:.2f} s, frame {max(ms):.3f} s'); assert max(ms) < .12
        Image.fromarray(np.hstack([fn(t, T) for t in np.linspace(0, T - 1 / 30, 8)])).save(f'{out}{fn.__name__}_strip.png')
    bg = Layer(); bg.put(bg.m == 0, 'fog2', .45)
    for n, L in (('behind_glass', behind_glass()), ('standing', standing()), ('seated_still', seated('still')), ('seated_point', seated('point'))): assert isinstance(L, Layer) and L.m.any(); assert n != 'behind_glass' or L.m[PAD + 479, PAD + 135]; save(compose([(bg, 0, 0, 1), (L, 0, 0, 1)]), f'{out}{n}.png', 3)
    ys = np.where(standing().m.any(1))[0] - PAD; assert 212 <= ys[0] <= 218 and 399 <= ys[-1] <= 402, (ys[0], ys[-1])
    import wide; keep = dict(wide.parts())
    for p in ('still', 'point'): wide._c['him'] = seated(p); save(wide.wide(him=True), f'{out}wide_{p}.png', 3)
    wide._c.update(keep)
