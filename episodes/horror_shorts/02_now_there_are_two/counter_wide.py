# The Counter in the wide shot: comes closer, sits down beside Wren, waits with him, stands behind the newcomer.
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('..', '../cast', '../01_never_wait_alone')]
import numpy as np
from engine.px import *
import wide, wren, newcomer
from wide import GY, LAMP
from counter import ease, mix, limbs, plate, tf, grain, FACE, CROWN
from wren import grow
_c = {}
def once(key, fn, *a):   # painted layers stay in memory; not @cached, because they call other modules' painters
    k = (key,) + a
    if k not in _c: _c[k] = fn(*a)
    return _c[k]

# ---- the body. Joints: hip chest neck head | shL elL wrL | shR elR wrR | kneeL footL kneeR footR
SEAT = [(179, 321), (179, 281), (179, 266), (179, 238), (157, 268), (135, 292), (150, 277), (201, 268), (223, 292), (208, 277), (151, 284), (158, 360), (207, 284), (200, 360)]
STOOP = [(182, 262), (182, 226), (180, 214), (174, 229), (160, 215), (145, 256), (149, 296), (204, 215), (219, 256), (213, 296), (165, 310), (161, 360), (199, 310), (200, 360)]
POST = [(251, 262), (250, 226), (241, 213), (225, 230), (230, 218), (203, 243), (222, 262), (268, 217), (272, 256), (264, 298), (240, 310), (243, 361), (262, 310), (263, 361)]
BEHIND = [(172, 318), (172, 250), (171, 222), (167, 236), (143, 228), (124, 262), (130, 291), (194, 224), (212, 260), (203, 291), (165, 338), (163, 360), (179, 338), (181, 360)]
OVER = [(142, 318), (142, 250), (145, 222), (155, 235), (118, 226), (114, 262), (124, 291), (167, 224), (194, 256), (209, 291), (135, 338), (133, 360), (149, 338), (151, 360)]
TREE = [(206, 296), (206, 254), (206, 245), (206, 232), (196, 249), (189, 274), (191, 302), (217, 249), (224, 274), (220, 302), (201, 326), (203, 354), (211, 326), (210, 354)]
def bit(L, items, base=.45, mat='void', cold=.5, warm=.6, own=False):   # own: its light edges also show against its own body; one limb: dark bark, moon-blue edge on the left, lamp-warm edge on top, a gap of black where it crosses another
    k = limbs(L, items) if isinstance(items, list) else items; o = L.m > 0; L.put(grow(k) & ~k & o, 'void', .06); o |= k
    L.put(k, mat, np.clip(base + .22 * grain(L), 0, 1)); L.put(k & ~sh(k, -1, 0), 'void', .08)
    if cold: L.put(k & ~sh(k if own else o, 1, 0), 'fog1', cold)
    if warm: L.put(k & ~sh(o if mat == 'void' and not own else k, 0, 1), 'wood', warm)
    return k
def fingers(L, x, y, n, sd, warm=.72, base=.60):   # a long bark hand laid flat, fingers together and hanging down: very well behaved
    bit(L, [([(x, y - 5), (x, y + 3)], (8, 13))], base, 'wood2', 0, warm)
    for i in range(4):
        X = round(x) - 7 + i * 4; q = round(n * (.84, 1, .96, .80)[i if sd > 0 else 3 - i]); k = L.rect(X, round(y) + 2, 3, q) & ~(L.rect(X, round(y) + q, 1, 3) | L.rect(X + 2, round(y) + q, 1, 3)); L.put(grow(k) & ~k & (L.yy > y + 4), 'void', .06)
        L.put(k, 'wood2', np.clip(base + .10 + .12 * grain(L), 0, 1)); L.put(k & (L.xx == X + 2), 'wood2', base - .16); L.put(k & (np.abs(L.yy - round(y) - 2 - q // 2) < 1), 'wood2', base - .2); L.put(k & (L.yy > y + q - 1), 'void', .5)   # knuckle line, black nail
def antlers(L, x, y, roof, s=1.):   # dead twigs that grow up, meet the roof beam and have to bend along it
    r = y - roof; it = [([(x - 8, y), (x - 13, y - r * .45), (x - 11, y - r * .8), (x - 18, y - r), (x - 27, y - r + 1)], (5, 4, 3, 2, 1)), ([(x - 13, y - r * .45), (x - 21, y - r * .62), (x - 23, y - r * .78)], (3, 2, 1)),
        ([(x + 1, y - 2), (x - 1, y - r * .5), (x + 4, y - r + 2), (x + 13, y - r + 1)], (5, 4, 3, 1)), ([(x - 1, y - r * .5), (x - 5, y - r * .85)], (2, 1)),
        ([(x + 9, y), (x + 14, y - r * .4), (x + 21, y - r * .7), (x + 24, y - r), (x + 36, y - r + 1)], (5, 4, 3, 2, 1)), ([(x + 21, y - r * .7), (x + 30, y - r * .66), (x + 34, y - r * .5)], (3, 2, 1))]
    bit(L, it, .5, warm=.56)
def head(L, x, y, hw=16, hh=24, turn=0., tilt=0., marks=1, lit=.74, roof=187):   # turn 0 faces us, 1 = turned to Wren on the left
    if roof: antlers(L, x, y - hh + 3, roof)
    else: bit(L, [(tf(p, x, y, hw, hh, tilt), ((3, 2, 1, 1), (1, 1, 1))[k]) for p, k in CROWN], .5, warm=0)
    e = 3 if roof else 1; bit(L, L.poly(tf(FACE, x + 2 * turn, y - 1, hw + e, hh + e + 1, tilt)), .5, warm=.5 if roof else 0)
    cx, w = x - 5 * turn, hw * (1 - .24 * turn); plate(L, cx, y, w, hh, tilt, lit) if roof else L.put(L.poly(tf(FACE, x, y, hw, hh, tilt)), 'pale', lit)
    for i in range(marks):
        a = 0 if marks == 1 else (-.16, .18)[i]; q = L.line(tf([(a, -.44), (a + .03, 0), (a - .02, .46)], cx, y, w, hh, tilt), 1); roof and L.put(grow(q), 'eye', .32, .32); L.put(q, 'eye', .57, .57); L.put(q & (np.abs(L.yy - y + 2) < hh * .2), 'eye', .70, .70)
def body(L, J, s=1., lap=0., hands=True, toes=True, warm=.6, cold=.5, face=None):   # everything below the head; s = limb thickness
    hip, ch, ne, hd, sl, el, wl, sr, er, wr, kl, fl, kr, fr = J; w = lambda *a: tuple(max(1, q * s) for q in a); B = lambda it, b=.45, c=cold, h=warm, own=False: bit(L, it, b, 'void', c, h, own)
    m = lambda f, o: (hip[0] + (ch[0] - hip[0]) * f + o * s, hip[1] + (ch[1] - hip[1]) * f)
    B([([m(1.05, -7), m(.7, -8), m(.4, -4), hip], w(15 - 3 * lap, 11 - 3 * lap, 8 - 2 * lap, 12)), ([m(1.05, 8), m(.7, 8), m(.4, 5), hip], w(15 - 3 * lap, 10 - 2 * lap, 8 - 2 * lap, 12)), ([ch, m(.35, 0)], w(16, 8)), ([sl, (ch[0], ch[1] + 4 * s), sr], w(12, 24, 12)), ([(ne[0], ne[1] - 2), (ch[0], ch[1] + 4 * s)], w(30, 32 - 6 * lap)),
       ([sl, (ne[0] - 11 * s, ne[1] - 1), (ne[0], ne[1] - 5 * s), (ne[0] + 12 * s, ne[1] - 1), sr], w(9, 14, 15, 14, 9)), ([ne, hd], w(13, 10))])
    for a, d in ((sl, -1), (sr, 1)): B([([(a[0] - 2 * d, a[1] + 2), (a[0] + 4 * d * s, a[1] - 9 * s), (a[0] + 3 * d * s, a[1] - 18 * s)], w(7, 4, 1)), ([(a[0] + 4 * d * s, a[1] - 9 * s), (a[0] + 11 * d * s, a[1] - 13 * s)], w(3, 1))])   # broken twigs on the shoulders
    for k, f, d in ((kl, fl, -1), (kr, fr, 1)):
        B([([(hip[0] - 7 * s, hip[1] + s), (hip[0] + 7 * s, hip[1] + s)], w(11, 11))]); B([([(hip[0] + 5 * d * s, hip[1]), k], w(9, 11) if lap else w(11, 13))], .5, cold * .8, warm * .8, own=lap > .3); B([([k, (k[0] + (f[0] - k[0]) * .5 + d * s, (k[1] + f[1]) / 2), f], w(15, 9, 7))], .55, cold, warm, own=lap > .3); B([([(k[0] + 2 * d, k[1] + 26 * s), (k[0] + 8 * d * s, k[1] + 20 * s), (k[0] + 9 * d * s, k[1] + 13 * s)], w(4, 2, 1))])
        if toes: B([([(f[0], f[1] - 4), (f[0] + a, f[1] + 1), (f[0] + a * 1.9, f[1] + 3)], (5, 4, 1)) for a in (-6, -2, 2, 6)], .5)
    for a, e, h, d in ((sl, el, wl, -1), (sr, er, wr, 1)):
        B([([a, e], w(9, 8)), ([e, (e[0] + 5 * d * s, e[1] - 3 * s), (e[0] + 8 * d * s, e[1] - 8 * s)], w(4, 2, 1))], .5); B([([e, h], w(8, 7))], .5)
        if hands is True or hands == 'right' and d > 0: fingers(L, h[0], h[1], 26 - 5 * lap, -d, warm)
        elif hands == 'thin': B([([h, (h[0] + a, h[1] + 9), (h[0] + a * 1.6, h[1] + 17)], (2, 2, 1)) for a in (-3, 0, 3)], h=0)
def counter_seated(turn=0., marks=2):   # -> (body, head): two Layers, so the plate can move alone
    return once('sb', _seat_body), once('sh', _seat_head, round(turn * 6) / 6, marks)
def _seat_body(): L = Layer(); body(L, SEAT, lap=1.); return L
def _seat_head(turn, marks): L = Layer(); x, y = SEAT[3]; head(L, x - 3 * turn, y, turn=turn, tilt=-9 * turn, marks=marks); return L
def _pose(J, **k):   # body and head in one layer
    L = Layer(); hk = {a: k.pop(a) for a in ('hw', 'hh', 'turn', 'tilt', 'marks', 'lit', 'roof') if a in k}; body(L, J, **k); head(L, *J[3], **hk); return L
def _fold(i, n=14):   # step i of n between stooping in front of the bench and sitting on it
    f = i / n; hip, arm = ease(f, 0, .85), ease(f, .35, 1); J = mix(STOOP, SEAT, hip); J[4:10] = [mix([a], [b], g)[0] for a, b, g in zip(STOOP[4:10], SEAT[4:10], (hip, arm, arm) * 2)]
    return _pose(J, lap=arm, marks=2, tilt=6 * (1 - hip))
def _tree(): return _pose(TREE, s=.5, hands='thin', toes=False, warm=0, cold=.62, hw=8, hh=11, lit=.80, roof=0)
def _post():
    L = _pose(POST, tilt=10, turn=.6, lit=.95, hands='right')
    bit(L, [([(222, 258), (222, 274)], (8, 9))], .55, 'wood2')
    for i in range(4): bit(L, [([(220, 263 + i * 5), (228, 260 + i * 6), (235, 263 + i * 6), (237, 269 + i * 6)], (4, 4, 4, 1))], .70, 'wood2', 0, .74)   # four fingers round the post
    return L
def _behind(J, turn, tilt, marks): L = _pose(J, hands=False, lit=.68, turn=turn, tilt=tilt, marks=marks); return L
def _grip(J):   # its hands lie over the backrest, in front of the bench layer
    L = Layer()
    for h, d in ((J[6], 1), (J[9], -1)): fingers(L, h[0], h[1] + 1, 21, d)
    return L

def _shade():   # the lamp's cord and tin shade again: they hang in front of the antlers
    L = wide.parts()['shelter'].copy(); L.m[~(L.rect(133, 184, 21, 19) & ((L.m == MATS['metal']) | (L.m == MATS['void'])))] = 0; return L

# ---- the picture: wide.wide's part list, with places for things between the layers; never touches wide.parts()
def scene(t, wren_, on=1., push=.5, tree=(), behind=(), seat=(), over=(), bench_dy=0, hop=0, sky=None, dim=1., embers=()):
    """tree, behind, seat, over: Layers in the tree line / between shelter and bench / on the bench / over everything seated. embers: (x, y, size) glows."""
    P = wide.parts(); fl = on * (1 + .03 * np.sin(t * 9) + .02 * np.sin(t * 23)); sway = np.sin(t * 1.1) * 2 * (on > 0); d = lambda k: (push - .5) * k; g = d(20)
    pool = lamp(LAMP[0] + sway, LAMP[1] + 40, 165, 1.0 * fl, 1, 1.05); cone = lamp(LAMP[0] + sway * 3, GY + 10, 130, .62 * fl, 1.25, .5); li = .36 + pool * 1.25 + cone * 1.2; near = .36 + pool * .8 + cone * 1.7
    pr = [(sky or P['sky'], d(2), 0, 1), (P['w0'], d(5), 0, 1), (P['w1'], d(9), 0, 1), *[(L, d(9), 0, 1) for L in tree], (P['w2'], d(14), 0, .92 + pool * .35), (P['ground'], g, 0, near), (P['shelter'], g, 0, li), *[(L, g, dy, li) for L, dy in behind], (P['bench'], g, bench_dy, li),
          *([(once('bag', wren.bag), g, 0, li), (once('w', getattr(wren, wren_[0]), wren_[1]), g, hop, li)] if wren_ else []), *[(L, g, dy, li) for L, dy in seat], (once('shade', _shade), g, 0, li), (P['on' if on > .3 else 'off'], g + sway * .5, 0, 1 if on > .3 else .4), (P['pole'], g, 0, .5 + pool * .7), *[(L, g, dy, li) for L, dy in over], (P['front'], d(36), 0, .9 + pool * .3)]
    img = compose(pr, mirror=(GY + 15, H, P['wet'], .62))
    if on > .3: img = bloom(img, LAMP[0] + g + sway * .5, 206, 46, a=.34 * fl); img = bloom(img, LAMP[0] + g + sway * .5, 205, 12, (255, 240, 190), .6 * fl, 3)
    if dim < 1: img = (img * dim).astype(np.uint8)
    for x, y, r in embers: img = bloom(img, x + g, y, r, (240, 100, 36), .34, 4)
    return img

# ---- shot: the lamp goes out three times
DARK, DIP = .38, .07   # seconds of full dark, and of the half-lit step before and after it
def closer_dark(T): s = max(1.02, .28 * T); return [(.45 + i * s, .45 + i * s + DARK) for i in range(3)]   # (start, end) of each full dark, for the sound mix and for level(); 1.02 s apart keeps it under 3 changes a second
def level(t, T): return min([1.] + [0. if a <= t < b else .45 if a - DIP <= t < b + DIP else 1. for a, b in closer_dark(T)])
def wide_closer(t, T):
    n = sum(t >= (a + b) / 2 for a, b in closer_dark(T)); on = level(t, T); push = .42 + .16 * t / T; me = ('standing_wide', 'alone') if n < 2 else ('seated', 'scared')
    kw = [dict(), dict(tree=[once('tree', _tree)], embers=[(206, 232, 7)]), dict(seat=[(once('post', _post), 0)], embers=[(222, 230, 13)]), dict(behind=[(once('beh', _behind, B3, .7, -10, 1), 0)], seat=[(once('grip', _grip, B3), 0)], embers=[(163, 236, 13)])][n]
    return scene(t, me, on, push, dim=.13 + .87 * on, **kw)
B3, O3 = tuple(BEHIND), tuple(OVER)

# ---- shot: it sits down
def breath(img, t, x=113, y=278, every=2.3):   # small mist from Wren's mouth, drifting to the lamp
    a = (t % every) / 1.3; d = np.zeros((H, W))
    if a >= 1: return img
    for i in range(3): d = np.maximum(d, np.clip(1.3 - np.hypot(XX - x - (5 + 6 * i) * a - 3 * i, (YY - y + (5 + 4 * i) * a) * 1.4) / (2.5 + 5 * a), 0, 1))
    d = np.floor(d * 3 + BAYER * .8) / 3 * .5 * min(1, a * 6) * (1 - a); return (img + (np.array((186, 206, 208)) - img) * d[..., None]).astype(np.uint8)
def crumbs(img, t):   # its antlers scrape the beam: a little dirt comes down
    r = np.random.default_rng(3)
    for _ in range(16):
        x, t0 = r.uniform(156, 214), r.uniform(0, .35); y = 185 + 90 * max(0, t - t0) ** 2 + 14 * max(0, t - t0)
        if t0 < t and y < 262: _px(img, [x, x + 1], [y, y], RAMP[MATS['wood'], 5 + int(r.integers(2))])
    return img
def wide_sit(t, T):
    p = t / T; n = 14; i = round(n * ease(p, .05, .40)); down = p >= .29; push = .5
    c = t - .29 * T; hop = -round(3 * np.sin(np.pi * c / .22)) if 0 < c < .22 else 0; turn = ease(p, .58, .80); br = round(.5 + .5 * np.sin(t * 1.7))
    fig = [(once('fold', _fold, i), 0)] if i < n else [(L, b) for L, b in zip(counter_seated(turn), (0, br))]
    img = scene(t, ('seated', 'scared' if down else 'look'), 1., push, seat=fig, bench_dy=int(down), hop=hop); crumbs(img, t - .30 * T); return breath(img, t - .29 * T - .3) if c > .3 else img

# ---- shot: forty-one nights
MOON = (214, 52, 18)
def _sky(n):   # half moon, rain clouds, crescent, full moon
    L = wide.parts()['sky'].copy(); x, y, r = MOON; k = L.ell(x, y, r, r)
    dark = {0: k & (L.xx < x + 2 * np.sin((L.yy - y) / 6)), 1: k, 2: k & L.ell(x - 9, y - 4, r, r), 3: np.zeros_like(k)}[n]
    L.put(dark, 'sky', .30 if n != 1 else .24); L.e[:] = 0
    if n == 1: c = blobs(L.m.shape, 64, 52, 3); L.put(L.yy < 260, 'sky', np.clip(.30 + .16 * c + .0008 * L.yy, 0, 1))
    return L
def _cap(name, n=2, x0=-PAD, x1=W + PAD, y0=-PAD, y1=H, sh_=.66):   # snow on everything that faces the sky
    src = {'me': lambda: wren.seated('calm'), 'body': _seat_body, 'head': lambda: _seat_head(.5, 2), 'pole': lambda: wide.parts()['pole'], 'bench': lambda: wide.parts()['bench']}[name](); L = Layer(); k = src.m > 0; b = blobs(k.shape, 7, 5, 1)
    top = k & ~sh(k, 0, 1) & (L.xx >= x0) & (L.xx < x1) & (L.yy >= y0) & (L.yy < y1); q = top | sh(top, 0, -1)
    for j in range(2, n + 1): q |= sh(top, 0, -j) & sh(top, 1, -j) & sh(top, -1, -j) & (b > -.9 + .3 * j)
    L.put(q, 'white', sh_); L.put(q & ~sh(q, 0, -1), 'white', sh_ - .2); return L
def _snow():   # the roof, the eaves and the ground
    L = Layer(); R = wide.parts()['shelter']; k = (R.m == MATS['roof']) & (L.yy < 171) & (blobs(L.m.shape, 9, 13, 2) > -1.05 + .009 * (L.yy - 112)); L.put(k, 'white', np.clip(.74 + .9 * (R.s - .46) + .06 * blobs(L.m.shape, 3, 24, 2), .3, .95))
    lump = 2 * np.sin(L.xx / 11) + 1.5 * np.sin(L.xx / 4.7)
    k = (L.xx > 45) & (L.xx < 225) & (L.yy > 107 + lump * .6 + np.abs(L.xx - 135) ** 4 / 2e7) & (L.yy < 116 + lump); L.put(k, 'white', .86); L.put(k & ~sh(k, 0, -1), 'white', .60)
    k = (L.xx > 12) & (L.xx < 258) & (L.yy > 166) & (L.yy < 172 + lump * .5); L.put(k, 'white', .80); L.put(k & ~sh(k, 0, -1), 'white', .52)
    for x in range(18, 254, 7):
        n = (x * 5) % 9
        if n > 2: L.put(L.rect(x, 172, 1, n) | L.rect(x - 1, 172, 2, n // 2), 'white', .62)
    k = (L.xx > 49) & (L.xx < 115) & (L.yy > 203 + lump * .3) & (L.yy < 207); L.put(k, 'white', .62)
    k = (L.yy > 360 + lump * .35) & (L.yy < 373 + lump * .3); L.put(k, 'white', np.clip(.40 + .05 * blobs(L.m.shape, 5, 22, 2), 0, 1)); L.put(k & ~sh(k, 0, 1), 'white', .50); L.put(k & ~sh(k, 0, -1), 'white', .26); return L
def _mounds(P=((100, 252, 10, 5), (178, 216, 11, 5), (150, 274, 7, 4), (208, 274, 7, 4), (88, 286, 5, 3), (112, 286, 5, 3))):   # and a small hat of snow each
    L = Layer()
    for x, y, a, b in P: k = L.ell(x, y, a, b) & (L.yy <= y - b * .2 + np.abs(L.xx - x) * .25); L.put(k, 'white', .66); L.put(k & ~sh(k, 0, -1) | k & ~sh(k, 1, 0), 'white', .46)
    return L
def _litter(where):   # fallen leaves: one kind on the roof and ground, one on the two who do not move
    L = Layer(); r = np.random.default_rng(41); P = []
    if where == 'back': P = [(int(r.integers(24, 244)), int(166 - 46 * r.random() ** 2)) for _ in range(60)] + [(int(r.integers(2, 266)), int(r.integers(358, 363))) for _ in range(110)] + [(int(r.integers(124, 140)), 324), (214, 324), (219, 295)]
    else: P = [(99, 236), (113, 281), (108, 330), (171, 212), (151, 192), (206, 186), (158, 262), (200, 276), (88, 334), (218, 291)]
    for x, y in P:
        m, s_ = [('wood', .92), ('wood', .78), ('plum', .90), ('leaf', .92)][r.integers(4)]
        for a, b in LEAF[r.integers(4)] + [(1, 1), (2, 1), (1, 2), (3, 1)]: L.put(L.rect(x + a, y + b, 1, 1), m, s_)
        L.add(L.rect(x, y + 1, 4, 1) & (L.m > 0), -.14)
    return L
def _scarf():   # Wren's scarf end, passed on: from his neck, sagging, once round the thing's neck
    L = Layer(); pts = [(110, 288), (118, 296), (130, 299), (143, 293), (155, 279), (166, 267)]; k = limbs(L, [(pts, (7, 7, 7, 7, 7, 8)), ([(164, 266), (179, 270), (195, 265)], (8, 9, 8)), ([(191, 268), (194, 280), (193, 293)], (7, 8, 8))])
    L.put(grow(k), 'void', .1); u = np.where(L.xx < 190, L.xx + .35 * L.yy, L.yy * 1.); L.put(k, 'white', .66); L.m[k & (u % 11 < 5)] = MATS['sky']; L.add(k & ~sh(k, 0, 1), .10); L.add(k & ~sh(k, 0, -1), -.22); L.add(k & ((L.xx + 2 * L.yy).astype(int) % 4 == 0), -.08)
    for x in range(190, 198, 2): L.put(L.rect(x, 297, 1, 3), 'white', .6)
    return L
def _px(img, x, y, c, a=1.):   # blend loose pixels (rain, flakes, leaves) into the finished frame
    x, y = np.asarray(x).astype(int), np.asarray(y).astype(int); k = (x >= 0) & (x < W) & (y >= 0) & (y < H); a = (np.broadcast_to(a, x.shape)[k])[:, None]; img[y[k], x[k]] = (img[y[k], x[k]] * (1 - a) + np.array(c) * a).astype(np.uint8)
def _rain(img, t):
    r = np.random.default_rng(12); n = 230; x, y0, v = r.uniform(-10, W + 40, n), r.uniform(0, H, n), r.uniform(300, 420, n); y = (y0 + v * t) % (H + 20) - 10
    for j in range(11):
        X, Y = x - j * .22, y + j; dry = (X > 36) & (X < 234) & (Y > 172); calm = Y > 362; _px(img, X, Y, (140, 172, 190), np.where(calm, 0, np.where(dry, .14, .60)))
    for i in range(26):   # rings on the wet road, below the caption band
        a = (t * 2.2 + r.random()) % 1; X, Y = r.integers(4, 266), r.integers(394, 470); q = 1 + int(a * 5); _px(img, [X - q, X + q, X - q + 1, X + q - 1], [Y, Y, Y + 1, Y + 1], (120, 150, 172), .7 * (1 - a))
    for i, X in enumerate(range(16, 256, 12)):   # the eaves drip
        Y = 174 + ((t * (150 + 13 * (i % 5)) + i * 77) % 190)
        for j in range(3): _px(img, [X], [Y + j], (170, 196, 204), .6)
def _fall(img, t, n, seed, vy, sway, cols, size):   # slow things coming down: leaves, snow. They stay in front of the woods, thin out under the roof
    r = np.random.default_rng(seed)
    for i in range(n):
        x0, y0, p, q = r.uniform(0, W), r.uniform(0, 366), r.uniform(0, 6.28), r.uniform(.7, 1.3); y = (y0 + vy * q * t) % 366; x = x0 + sway * np.sin(t * 1.6 * q + p) - 5 * t; c = cols[i % len(cols)]
        if 40 < x < 228 and y > 172 and i % 4: continue
        pts = size[int(t * 4 + i) % len(size)] if len(size) > 1 and i % 2 else size[0]; _px(img, [x + a for a, b in pts], [y + b for a, b in pts], c, .9)
NIGHTS = [dict(w='calm', turn=1.), dict(w='up', turn=0., on=.9), dict(w='look', turn=1.), dict(w='calm', turn=.5)]
def _night(n, t):
    N = NIGHTS[n]; b, h = counter_seated(N['turn']); behind, seat, over = [], [(b, 0), (h, 0)], []; o = lambda *a: (once(*a), 0)
    if n == 2: behind, over = [o('leaves', _litter, 'back')], [o('leaves', _litter, 'on')]
    if n == 3: behind = [o('snow', _snow)]; seat += [o('scarf', _scarf)]; over = [o('mounds', _mounds), o('cap', _cap, 'me', 1, 84, 118, 328, 345), o('cap', _cap, 'body', 4, 130, 225, 240, 300), o('cap', _cap, 'head', 3, 140, 225, 180, 225), o('cap', _cap, 'pole', 3, 0, 60, 180, 206)]
    img = scene(t, ('seated', N['w']), N.get('on', 1.), .5, behind=behind, seat=seat, over=over, bench_dy=1, sky=once('sky', _sky, n))
    if n == 1: _rain(img, t)
    if n == 2: _fall(img, t, 26, 5, 26, 9, [(185, 113, 58), (162, 75, 80), (133, 74, 48), (185, 173, 80)], [LEAF[0] + [(1, 2), (2, 2)], LEAF[3] + [(1, 2), (0, 2)], LEAF[2] + [(1, 2)]])
    if n == 3: _flakes(img, t)
    return img
def _flakes(img, t): _fall(img, t, 90, 6, 22, 4, [(207, 214, 214), (156, 172, 182), (113, 135, 150)], [[(0, 0)]]); _fall(img, t, 22, 8, 30, 6, [(226, 230, 226)], [[(0, 0), (1, 0), (0, 1), (1, 1)]])
FADE = .30   # seconds of one dissolve
def wide_nights(t, T):
    q = T / 4; n = min(3, int(t / q)); a = _night(n, t); f = (t - (n + 1) * q + FADE) / FADE
    if n == 3 or f <= 0: return a
    return np.where((BAYER < ease(f) * 1.01)[..., None], _night(n + 1, t), a)

# ---- shot: she has no idea
def _pole(): return _cap('pole', 3, 0, 60, 180, 206)
def wide_three(t, T):   # night 41: the snow lies; the thing stands behind her
    her = once('her', newcomer.seated); img = scene(t, ('seated', 'scared'), 1., .5, behind=[(once('beh', _behind, O3, 0, 10, 2), 0), (once('snow', _snow), 0)], seat=[(once('grip', _grip, O3), 0), (her, 0)],
        over=[(once('hat', _mounds, ((100, 252, 10, 5), (88, 286, 5, 3))), 0), (once('cap', _pole), 0)], embers=[(155, 235, 13)]); _flakes(img, t); return breath(img, t)
def wide_alone(t, T):   # "she waits with it": what he sees if he gets on. No Wren, no backpack: she sits in his place and it has sat down beside her
    b, h = counter_seated(ease(t / T / .7)); her = once('her2', lambda: wren.merge((newcomer.seated(), 100 - 178, 0))); img = scene(t, None, 1 - .18 * (np.sin(t * 21) > .93), .5, behind=[(once('snow', _snow), 0)],
        seat=[(b, 0), (h, 0), (her, 0)], over=[(once('capb', _cap, 'body', 4, 130, 225, 240, 300), 0), (once('cap', _pole), 0)], bench_dy=1); _flakes(img, t); return img

SHOTS = dict(wide_closer=3.6, wide_sit=4.4, wide_nights=2.9, wide_three=2.0, wide_alone=1.8)
if __name__ == '__main__':
    import time; out = '/tmp/claude-0/s/087405508710/scratchpad/p2/counter_wide'; os.makedirs(out, exist_ok=True)
    state = {k: id(v) for k, v in wide.parts().items()}
    for n in sys.argv[1:] or SHOTS:
        f, T = globals()[n], SHOTS[n]; a = time.time(); ts = [min(T * j / 7, T - 1 / FPS) for j in range(8)]; [f(t, T) for t in np.arange(0, T, 1 / FPS)[::3]]; b = time.time() - a; ims, c = [], []
        for t in sorted({*ts, T / 2, *(T * q for q in (.12, .2, .26, .5, .76))}): a = time.time(); i = f(t, T); c.append(time.time() - a); assert i.shape == (H, W, 3) and i.dtype == np.uint8; (t in ts) and ims.append(i)
        assert (f(T / 2, T) == f(T / 2, T)).all() and f(1, T * 1.4).shape == (H, W, 3) and max(c) < .15, (n, max(c)); assert state == {k: id(v) for k, v in wide.parts().items()}
        save(np.vstack([np.hstack(ims[:4]), np.hstack(ims[4:])]), f'{out}/{n}_strip.png', 2); print(n, 'warm-up %.1f s, frame max %.3f' % (b, max(c)))
    assert all(b - a >= .35 for a, b in closer_dark(3.6)) and level(sum(closer_dark(3.6)[1]) / 2, 3.6) == 0
