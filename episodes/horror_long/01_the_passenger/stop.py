# The bus stop in the woods, wide: scene() for everybody, CLOSE() behind big portraits, flakes() and rain(), and the shots of the stop itself.
# Coordinates: the Shorts' bus stop moved by STOP. Ground line GY 252, lamp bulb (248, 94), bench seat y 214, pavement y 251, roof eaves y 59.
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
import engine.wpx as X
from engine.wpx import *
GY, LAMP, EX = 252, (248, 94), 84   # EX: layers are this much taller than the screen, so the camera may look lower (cam)
def untangle(m):   # the Shorts' disk cache cannot load its Layers next to our engine: call their painters directly
    for n, f in list(vars(m).items()):
        if getattr(f, '__name__', '') == 'run' and f.__closure__: setattr(m, n, next(c.cell_contents for c in f.__closure__ if callable(c.cell_contents)))
    return m
def shorts(name):   # a Shorts module whose name also exists in this folder (bus)
    ours = sys.modules.pop(name, None); keep = sys.path[:]; sys.path[:] = [p for p in keep if os.path.abspath(p or '.') != D]
    try: return untangle(tall(name))
    finally: sys.path[:] = keep; sys.modules.pop(name, None); ours and sys.modules.update({name: ours})
wren = tall('wren'); TW = untangle(tall('wide')); crv, grow, tilt = wren.crv, wren.grow, wren.tilt
_c = {}
def once(fn, *a):   # painted layers stay in memory
    k = (fn,) + a
    if k not in _c: _c[k] = fn(*a)
    return _c[k]
def BIG(): return Layer(W, H + EX)
def TALL(): return Layer(270, 480)   # the Shorts' canvas, for things painted in their coordinates
def place(L, dx, dy):   # any layer moved by any number of pixels, cut to the screen (compose() alone only slides by PAD)
    o = Layer(); hh, ww = o.m.shape; h, w = L.m.shape; y0, y1, x0, x1 = max(0, dy), min(hh, h + dy), max(0, dx), min(ww, w + dx)
    if y1 > y0 and x1 > x0:
        for a in 'mse': getattr(o, a)[y0:y1, x0:x1] = getattr(L, a)[y0 - dy:y1 - dy, x0 - dx:x1 - dx]
    return o
def wlift(L, dx=STOP[0], dy=STOP[1]):   # lift() onto the roomy canvas
    o = BIG(); h, w = L.m.shape; H2, W2 = o.m.shape; ys = np.arange(max(0, -dy), min(h, H2 - dy)); xs = np.arange(max(0, -dx), min(w, W2 - dx)); s = np.s_[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]; d = np.s_[ys[0] + dy:ys[-1] + dy + 1, xs[0] + dx:xs[-1] + dx + 1]
    for a in 'mse': getattr(o, a)[d] = getattr(L, a)[s]
    return o

# ---------------------------------------------------------------- painted layers
def slot(L, x, r):   # a narrow window on the same layer: trees paint ten times faster
    a, b = max(0, int(x - r) + PAD), min(L.m.shape[1], int(x + r) + PAD); V = Layer.__new__(Layer)
    for n in ('m', 's', 'e', 'xx', 'yy'): setattr(V, n, getattr(L, n)[:, a:b])
    return V
_conifer, _trunk = conifer, trunk
def conifer(L, x, y, h, w, *a, **k): _conifer(slot(L, x, w + 6), x, y, h, w, *a, **k)
def trunk(L, x, y0, y1, w, mat, seed, shade=.3, light=-1, lean=0, roots=True): _trunk(slot(L, x, w * 2 + abs(lean) + 6), x, y0, y1, w, mat, seed, shade, light, lean, roots)
@cached
def sky(kind='moon'):   # moon, stars (clear frost), cloud (rain, grey)
    L = BIG(); L.put(L.m == 0, 'sky', np.clip(.16 + .0030 * (L.yy + 10) + (.14 if kind == 'cloud' else .08) * blobs(L.m.shape, 3, 60, 3), 0, .8)); r = np.random.default_rng(5)
    if kind != 'cloud':
        for _ in range(90 if kind == 'moon' else 330):
            x, y = r.integers(-PAD, W + PAD), int(-PAD + 190 * r.random() ** 1.3); L.put(L.rect(x, y, 1, 1), 'white', r.choice([.35, .5, .8], p=[.6, .3, .1]))
    if kind == 'stars':
        b = np.clip(1 - np.abs(L.yy - 60 + .34 * (L.xx - 240)) / 46, 0, 1); L.add(L.m == MATS['sky'], .13 * b * (1 + blobs(L.m.shape, 17, 22, 3)))
        for x, y in ((58, 22), (404, 30), (446, 74), (96, 70), (28, 96), (372, 12)): L.put(L.rect(x - 1, y, 3, 1) | L.rect(x, y - 1, 1, 3), 'white', .6); L.put(L.rect(x, y, 1, 1), 'white', .97)
    if kind == 'moon':
        k = L.ell(380, 88, 11, 11); L.put(k, 'white', np.clip(.86 - .02 * (L.xx - 376) + .10 * blobs(L.m.shape, 8, 7, 2), .55, .99)); L.rim(k, -1, -1, .06, -.12)
    return L
T1 = (-14, 8, 47, 86, 104, 236, 262, 291, 322, 366, 391, 437, 468, 494); T2 = ((26, 17), (100, 13), (258, 13), (346, 18), (402, 15), (474, 20))
@cached
def woods(i):   # three depths of misty forest, far to near
    L = BIG(); mat = ('fog1', 'fog2', 'fog3')[i]; r = np.random.default_rng(20 + i)
    if i == 0:
        L.put(L.yy > 176 + 7 * np.sin(L.xx / 27) + 4 * np.sin(L.xx / 11), mat, .45)
        for _ in range(34): conifer(L, int(r.integers(-20, W + 20)), 226, int(r.integers(90, 200)), int(r.integers(28, 52)), mat, int(r.integers(1e6)), .33)
    if i == 1:
        for x in T1: trunk(L, x + r.integers(-6, 6), -PAD, GY - 4, int(r.integers(7, 13)), mat, int(r.integers(1e6)), .36, -1, r.integers(-9, 9))
        for _ in range(19): conifer(L, int(r.integers(-20, W + 20)), 240, int(r.integers(60, 150)), int(r.integers(30, 52)), mat, int(r.integers(1e6)), .27)
        for x, y, a in ((8, 40, 28), (47, 20, 150), (86, 60, 145), (291, 80, 30), (366, 30, 35), (391, 62, 150), (437, 84, 25), (468, 44, 155)): branch(L, x, y, a, 34, 3, mat, x, .3, 3)
    if i == 2:
        for x, w in T2: trunk(L, x, -PAD, GY + 2, w, mat, 40 + x, .34, -1, r.integers(-10, 10))
        for x, y, a in ((26, 84, 30), (26, 38, 150), (100, 52, 148), (346, 40, 28), (402, 92, 24), (402, 30, 150), (474, 66, 160), (474, 20, 140)): branch(L, x, y, a, 42, 4, mat, x + y, .26, 4)
        L.put(L.yy > 238 + 3 * np.sin(L.xx / 19) + 2 * np.sin(L.xx / 7), mat, np.clip(.34 + .05 * streaks(L.m.shape, 8, 5, 20), 0, 1))
        foliage(L, [(x, GY - r.integers(2, 17), r.integers(12, 25), r.integers(8, 19)) for x in range(-20, W + 24, 12)], mat, 77, base=.36, amp=.3, dens=.55)
    L.add(L.m > 0, np.clip((L.yy - 105) / 130, 0, 1) * (.26, .2, .1)[i]); return L
def snowy(i):   # snow on every twig that faces the sky, the far ones only a shade lighter
    L = once(woods, i).copy(); k = L.m > 0; b = blobs(k.shape, 40 + i, 6, 2); top = k & ~sh(k, 0, 1) & (b > -.35); q = top | sh(top, 0, 1) & k & (b > .15); L.add(q, (.16, .26, .40)[i])
    z = L.yy > (190, 212, 240)[i] + 3 * np.sin(L.xx / 17) + 2 * np.sin(L.xx / 5); L.add(z & k, (.05, .10, .24)[i]); return L
@cached
def shelter(era='now', rule=True, hole=False):   # the Shorts' shelter without its board (own layer: it can swing); 'then' = freshly painted
    new = era == 'then'; L = TALL(); g0 = 364
    for j, x in enumerate(range(46, 122, 11)): plank(L, x, 183, 11 - (j in (2, 5) and not new), g0 - 186 + (0 if new else j * 7 % 5), 'wood' if new else 'wood2', (.50 if new else .60) - .05 * (j % 3), 100 + j, vert=True)
    L.add(L.rect(46, 183, 77, 16), -.28 + .12 * new); L.add(L.rect(46, 199, 77, 7), -.12)
    for y in (250, 338): plank(L, 46, y, 76, 6, 'wood' if new else 'wood2', .5, y)
    for y in (300, 330): plank(L, 121, y, 102, 6, 'wood', .42, y)
    k = L.poly([(51, 262), (84, 261), (85, 293), (75, 297), (69, 293), (52, 296)]) if not new else L.rect(52, 262, 33, 35); L.put(k, 'paper', .66 if new else .60); L.rim(k, -1, -1, .1, -.2)
    for y in range(266, 291, 4):
        for x in (54, 64, 74): L.put(L.rect(x, y, 6 + (x * y) % 3, 1), 'paper', .30)
    for x in (38, 222): plank(L, x, 176, 11, g0 - 174, 'wood', .50 + .06 * new, x, vert=True); q = L.rect(x - 2, g0 - 9, 15, 11); L.put(q, 'road', .55); L.rim(q, 0, -1)
    for x, d in ((49, 1), (222, -1)): L.put(L.poly([(x, 206), (x + 22 * d, 184), (x + 28 * d, 184), (x, 214)]), 'wood', .36)
    plank(L, 28, 173, 214, 11, 'wood', .47 + .06 * new, 9)
    for x in range(34, 240, 19): L.put(L.rect(x, 168, 6, 10), 'wood', .30); L.add(L.rect(x, 168, 1, 10), .15)
    top, bot = 112, 171; r = np.random.default_rng(4); moss = blobs(L.m.shape, 31, 17, 3)
    for n, y in enumerate(range(top, bot, 7)):
        f = (y - top) / (bot - top); xl, xr = 47 - 32 * f, 223 + 32 * f; x = xl - (n % 2) * 5
        while x < xr:
            w = 10 if new else int(r.integers(8, 13)); sag = 0 if new else 2.5 * np.sin((x - xl) / (xr - xl) * 3.14); a, b = max(x, xl), min(x + w - 1, xr); mt = 'leaf' if new else 'roof'
            if b > a:
                k = L.rect(round(a), round(y + sag), round(b - a), 8 if new or r.random() > .05 else 5); v = (.52 if new else .44) + .10 * (1 - f) + r.normal(0, .03 if new else .055)
                L.put(k, mt, np.clip(v + .12 * (moss > .25) * (not new), 0, 1)); L.add(L.rect(round(a), round(y + sag), round(b - a), 1), .12); L.add(L.rect(round(a), round(y + sag) + 6, round(b - a), 1), -.2); L.put(L.rect(round(b), round(y + sag), 1, 7), mt, .06)
            x += w
    if not new: foliage(L, [(70, 113, 16, 4), (190, 112, 20, 4), (30, 167, 10, 4), (128, 114, 9, 3)], 'leaf', 6, base=.4)
    k = L.rect(13, 170, 244, 4); L.put(k, 'wood', .34); L.add(L.rect(13, 170, 244, 1), .15)
    if not new:
        for x in range(20, 252, 9): L.put(L.rect(x, 174, 1, 1 + (x * 7) % 5), 'leaf', .28)
    if hole:   # behind the board: two broken slats, dark, a bundle in oilcloth
        k = L.poly([(68, 213), (77, 210), (84, 213), (92, 211), (96, 216), (95, 228), (97, 236), (86, 239), (78, 236), (69, 239), (67, 227)]); L.put(grow(k) & ~k, 'wood2', .72); L.put(k, 'void', .3); L.put(L.rect(76, 211, 1, 7) | L.rect(89, 212, 1, 5), 'wood2', .5)
        if hole == 'full': k = L.poly([(72, 222), (90, 219), (93, 233), (74, 236)]); L.put(grow(k) & ~k, 'void', .05); L.put(k, 'coat', .74); L.rim(k, 1, -1, .2, -.25); L.put(L.line([(81, 221), (84, 234)], 1) | L.line([(73, 229), (92, 226)], 1), 'paper', .62)
    L.put(L.rect(143, 184, 1, 11), 'void', .5); k = L.poly([(139, 194), (147, 194), (153, 202), (133, 202)]); L.put(k, 'metal', .5); L.rim(k, -1, -1)
    if rule and not new: b = _board(0); k = b.m > 0; L.m[k], L.s[k] = b.m[k], b.s[k]
    return wlift(L)
def _board(deg=0, wear=0.):   # the rule board in the Shorts' coordinates, hanging on its left nail, turned by deg; at 0 it is exactly the Shorts' board
    L = TALL(); c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg)); px, py = 53, 209; Q = lambda P: [(px + (x - px) * c - (y - py) * s, py + (x - px) * s + (y - py) * c) for x, y in P]
    L.put(L.poly(Q([(50, 206), (113, 206), (113, 245), (50, 245)])), 'wood', .2); k = L.poly(Q([(51, 207), (112, 207), (112, 244), (51, 244)])); L.put(k, 'paper', np.clip(.68 + .04 * blobs(L.m.shape, 12, 9), 0, 1)); L.rim(k, -1, -1, .1, -.18)
    if deg == 0:
        for i, w in enumerate(('NEVER', 'WAIT', 'ALONE')): L.text((62, 65, 62)[i], 209 + 11 * i, w, 'red', .42, 8, True)
    else:   # every pixel asks the upright board (8 times finer) whether it is under a letter
        im = Image.new('L', (63 * 8, 39 * 8)); q = ImageDraw.Draw(im); [q.text(((62, 65, 62)[i] * 8 - 408, 16 + 88 * i), w, fill=255, font=fnt(64, True)) for i, w in enumerate(('NEVER', 'WAIT', 'ALONE'))]; T_ = np.array(im) > 127; n = 0
        for a in (-.33, 0, .33):
            for b in (-.33, 0, .33): x, y = L.xx + a - px, L.yy + b - py; u, v = ((x * c + y * s + px - 51 + .5) * 8).astype(int), ((-x * s + y * c + py - 207 + .5) * 8).astype(int); n = n + (T_[np.clip(v, 0, 311), np.clip(u, 0, 503)] & (u >= 0) & (u < 504) & (v >= 0) & (v < 312))
        z = n >= 5
        L.put(z & k, 'red', .42)
    if wear: L.put(k & (L.m == MATS['red']) & (blobs(L.m.shape, 66, 5, 2) > 1 - 1.4 * wear), 'paper', .58)
    for p in Q([(53, 209), (110, 209), (53, 242), (110, 242)])[:4 if deg == 0 else 1]: L.put(L.rect(round(p[0]), round(p[1]), 1, 1), 'metal', .2)
    return L
def board(deg=0, wear=0.): return wlift(_board(deg, wear))
def shade():   # lamp cord and tin shade again: in front of antlers and tall hats
    L = once(shelter).copy(); L.m[~(L.rect(238, 72, 21, 19) & ((L.m == MATS['metal']) | (L.m == MATS['void'])))] = 0; return L
@cached
def bench(): return wlift(TW.bench())
@cached
def pole(era='now'): return wlift(TW.stop_pole())
def bulb(on): return wlift(TW.bulb(on))
@cached
def ground(snow=False, era='now'):
    L = BIG(); k = L.yy >= GY - 3; g = streaks(L.m.shape, 50, 4, 16); st = blobs(L.m.shape, 51, 20, 3); L.put(k, 'grass', np.clip(.36 + .06 * g + .08 * st, 0, 1)); r = np.random.default_rng(8); x = 118
    while x < 362:
        w = int(r.integers(15, 27)); q = L.rect(x, GY - 3, w - 1, 11); L.put(q, 'road', np.clip(.70 + .05 * g + r.normal(0, .03), 0, 1)); L.rim(q, 0, -1, .1, -.22); L.put(L.rect(x + w - 1, GY - 3, 1, 11), 'road', .08); x += w
    q = L.rect(-PAD, GY + 8, W + 2 * PAD, 7); L.put(q, 'road', np.clip(.60 + .06 * g, 0, 1)); L.rim(q, 0, -1, .2, -.35)
    for x in range(-PAD, W + PAD, 37): L.put(L.rect(x, GY + 8, 1, 7), 'road', .1)
    q = L.yy >= GY + 15; L.put(q, 'road', np.clip(.40 + .07 * g + .09 * st - .0006 * (L.yy - GY), 0, 1))
    for x0 in range(-30, W, 92): L.put(L.poly([(x0, 318), (x0 + 50, 318), (x0 + 46, 324), (x0 - 7, 324)]), 'white', np.clip(.46 + .1 * g, 0, 1))
    tufts(L, -PAD, 122, GY, 'grass', 2, 5, 14, .40); tufts(L, 358, W + PAD, GY, 'grass', 3, 5, 15, .40); tufts(L, 120, 360, GY - 2, 'grass', 4, 2, 6, .42, 5); tufts(L, -PAD, W + PAD, GY + 8, 'grass', 9, 1, 4, .36, 9)
    if snow:
        lump = 2 * np.sin(L.xx / 11) + 1.5 * np.sin(L.xx / 4.7); side = np.clip(np.maximum(126 - L.xx, L.xx - 354) / 40, 0, 1)
        k = (L.yy > GY - 4 - 5 * side + lump * (.35 + .5 * side)) & (L.yy < GY + 9 + lump * .3); L.put(k, 'white', np.clip(.44 - .05 * side + .05 * blobs(L.m.shape, 5, 22, 2), 0, 1)); L.put(k & ~sh(k, 0, 1), 'white', .54); L.put(k & ~sh(k, 0, -1), 'white', .26)
        k = (L.yy > GY + 14) & (blobs(L.m.shape, 58, 26, 3) + .5 * streaks(L.m.shape, 59, 8, 30) > .1 + (L.yy - GY - 15) / 60); L.put(k, 'white', .30); L.put(k & ~sh(k, 0, 1), 'white', .40)
    return L
def wetmask(): b = blobs((H + EX, W), 91, 26, 3); s = streaks((H + EX, W), 92, 6, 26); yy = np.arange(H + EX)[:, None]; return (yy > GY + 15) & (b + .5 * s > .05 + (yy - GY - 15) / 190)
@cached
def lying():   # snow on roof, eaves, bench and pole
    L = TALL(); R = lift_back(once(shelter)); lump = 2 * np.sin(L.xx / 11) + 1.5 * np.sin(L.xx / 4.7)
    k = (R.m == MATS['roof']) & (L.yy < 171) & (blobs(L.m.shape, 9, 13, 2) > -1.05 + .009 * (L.yy - 112)); L.put(k, 'white', np.clip(.70 + .9 * (R.s - .46) + .06 * blobs(L.m.shape, 3, 24, 2), .3, .92))
    k = (L.xx > 45) & (L.xx < 225) & (L.yy > 107 + lump * .6 + np.abs(L.xx - 135) ** 4 / 2e7) & (L.yy < 116 + lump); L.put(k, 'white', .84); L.put(k & ~sh(k, 0, -1), 'white', .60)
    k = (L.xx > 12) & (L.xx < 258) & (L.yy > 166) & (L.yy < 172 + lump * .5); L.put(k, 'white', .80); L.put(k & ~sh(k, 0, -1), 'white', .52)
    for x in range(18, 254, 7):
        n = (x * 5) % 9
        if n > 2: L.put(L.rect(x, 172, 1, n) | L.rect(x - 1, 172, 2, n // 2), 'white', .62)
    for a, b, y in ((60, 72, 296), (188, 221, 296)): k = (L.xx > a) & (L.xx < b) & (L.yy > y - 2 + lump * .3) & (L.yy <= y); L.put(k, 'white', .6)
    k = L.ell(25, 192, 11, 4) & (L.yy < 193); L.put(k, 'white', .6); L.put(k & ~sh(k, 0, -1), 'white', .42); k = L.rect(16, 242, 19, 2); L.put(k, 'white', .56); return wlift(L)
def lift_back(L): o = TALL(); h, w = o.m.shape; y, x = -STOP[1], STOP[0]; q = L.m.shape[0]; n = min(h - y, q); o.m[y:y + n] = L.m[:n, x:x + w]; o.s[y:y + n] = L.s[:n, x:x + w]; return o   # wide -> the Shorts' coordinates
@cached
def snowsign(): L = TALL(); lump = 2 * np.sin(L.xx / 11) + 1.5 * np.sin(L.xx / 4.7); k = (L.xx > 49) & (L.xx < 115) & (L.yy > 203 + lump * .3) & (L.yy < 207); L.put(k, 'white', .62); return wlift(L)
@cached
def front(snow=False):   # nearest frame: black trunks at both edges, hanging branches in the upper corners
    L = BIG(); trunk(L, -8, -PAD, H + EX + PAD, 30, 'near', 71, .42, 1, 5); trunk(L, W + 10, -PAD, H + EX + PAD, 24, 'near', 72, .40, -1, -6)
    branch(L, 0, 64, 30, 84, 7, 'near', 12, .4, 4); branch(L, W + 6, 44, 158, 74, 6, 'near', 15, .4, 4)
    foliage(L, [(x, y, a, b) for x, y, a, b in ((20, -6, 46, 20), (74, -12, 40, 16), (4, 22, 30, 20), (118, -16, 32, 12), (468, -8, 44, 22), (424, -14, 36, 15), (486, 24, 24, 22), (376, -18, 30, 11))], 'leaf', 13, base=.3, amp=.34, dens=.6)
    if snow: k = L.m == MATS['near']; t = k & ~sh(k, 0, 1) & (blobs(k.shape, 44, 5, 2) > -.3); L.put(t, 'white', .34); k = L.m == MATS['leaf']; L.put(k & ~sh(k, 0, 1) & (blobs(k.shape, 45, 7, 2) > .1), 'white', .30)
    return L

# ---------------------------------------------------------------- colour of the hour: the same layers through other ramps
def _tint(sky_, fogs, gain, add, sat=1.):
    R = RAMP.astype(np.float32).copy(); g = R.mean(2, keepdims=True); R = (g + (R - g) * sat) * gain + np.array(add)
    for n, v in (('sky', sky_), *zip(('fog1', 'fog2', 'fog3', 'near'), fogs)): c = np.array([[int(v.split()[j][q:q + 2], 16) for q in (0, 2, 4)] for j in (0, 1)], np.float32); R[MATS[n]] = c[0] + (c[1] - c[0]) * np.linspace(0, 1, 8)[:, None]
    return np.clip(R, 0, 255).astype(np.uint8)
HOUR = dict(grey=(.70, _tint('55656f a9b4b4', ('6d7f86 9fadae', '4f636c 87979b', '334750 6b7d80', '182329 3f4d50'), 1.0, (14, 18, 20), .72)),
            dawn=(.52, _tint('5a5f86 f3c49a', ('6e7390 d9ac98', '4a5677 a98c90', '2a3b58 74707f', '101a2b 3a4358'), 1.04, (16, 11, 14), .95)),
            spring=(.46, _tint('24405a 8fb4a8', ('3a6468 8db49a', '29504c 6f9c70', '17382f 4f8048', '0a1a1c 2a4a34'), 1.05, (4, 8, 4), 1.12)),
            summer=(.42, _tint('151c42 5f6a9a', ('26436a 5f8f9c', '1a3658 4a7c80', '10273f 356457', '060d17 1f3b3a'), 1.04, (4, 4, 6), 1.1)))
def paint(pr, light=None, mirror=None):   # compose() through the ramps of the hour
    if light is None: return compose(pr, mirror=mirror)
    keep = X.RAMP; X.RAMP = HOUR[light][1]
    try: return compose(pr, mirror=mirror)
    finally: X.RAMP = keep

# ---------------------------------------------------------------- weather on the finished picture
def _px(img, x, y, c, a=1.):
    x, y = np.asarray(x).astype(int), np.asarray(y).astype(int); k = (x >= 0) & (x < W) & (y >= 0) & (y < H); a = np.broadcast_to(a, x.shape)[k][:, None]; img[y[k], x[k]] = (img[y[k], x[k]] * (1 - a) + np.array(c) * a).astype(np.uint8)
def _under(x, y, roof): return ((x > 128) & (x < 352) & (y > 58) & (y < 250)) if roof else np.zeros(np.shape(x), bool)
def flakes(img, t, roof=True, wind=0.):
    """Falling snow, three depths. roof: only few flakes under the shelter's roof (False for close-ups). wind 0..1 = drives to the right."""
    img = img.copy(); r = np.random.default_rng(6)
    for n, vy, sw, c, big in ((130, 17, 3, (96, 122, 142), 0), (90, 25, 5, (170, 184, 190), 0), (34, 36, 7, (226, 230, 226), 1)):
        x0, y0, p, q, u = r.uniform(0, W, n), r.uniform(0, H, n), r.uniform(0, 6.28, n), r.uniform(.75, 1.25, n), r.random(n)
        y = (y0 + vy * q * t) % (H + 4) - 2; x = (x0 + sw * np.sin(t * 1.5 * q + p) + (wind * 95 - 5) * q * t + wind * .5 * y) % W; k = ~(_under(x, y, roof) & (u < .82)); x, y = x[k], y[k]
        for a, b in ((0, 0), (1, 0), (0, 1), (1, 1))[:4 if big else 1]: _px(img, x + a, y + b, c, .9)
        if wind > .3: _px(img, x - 1, y, c, .5 * wind)
    return img
def rain(img, t, roof=True, a=1.):
    """Falling rain, drips from the eaves, rings on the kerb. roof as in flakes(); a = strength."""
    img = img.copy(); r = np.random.default_rng(12); n = 300; x, y0, v = r.uniform(-10, W + 40, n), r.uniform(0, H, n), r.uniform(300, 420, n); y = (y0 + v * t) % (H + 24) - 12
    for j in range(11): x1, y1 = x - j * .22, y + j; _px(img, x1, y1, (140, 172, 190), a * np.where(_under(x1, y1, roof), .10, .50) * (y1 < 262))
    if roof:
        for i in range(34):
            f = (t * 2.2 + r.random()); p = np.random.default_rng([i, int(f)]); f %= 1; x1, y1, q = p.integers(4, W - 4), p.integers(250, 268), 1 + int(f * 4)
            if 128 < x1 < 352 and y1 < 260: continue
            _px(img, [x1 - q, x1 + q, x1 - q + 1, x1 + q - 1], [y1, y1, y1 + 1, y1 + 1], (120, 150, 172), a * .7 * (1 - f))
        for i, x1 in enumerate(range(121, 361, 12)):
            y1 = 62 + ((t * (150 + 13 * (i % 5)) + i * 77) % 190)
            for j in range(3): _px(img, [x1], [y1 + j], (170, 196, 204), a * .6)
    return img
def fog(img, t, a=1., y0=120, col=(92, 126, 146)):   # slow banks of ground fog, in hard bands
    b = once(_bank); s = int(t * 5) % 480; s2 = int(t * 3) % 480; d = np.maximum(b[0][:, 480 - s:960 - s], b[1][:, s2:s2 + 480]) * np.clip((YY - y0) / 90, 0, 1) * a; d = np.floor(d * 5 + BAYER * .95) / 5 * .55
    return (img + (np.array(col) - img) * d[..., None]).astype(np.uint8)
def _bank():   # two seamless 480 px wide fog strips, doubled
    o = []
    for s in (5, 6): b = np.clip(blobs((H * 4, 580), s, 110, 3)[::4] * .8 + .35, 0, 1); f = np.linspace(0, 1, 100)[None]; b[:, :100] = b[:, :100] * f + b[:, 480:] * (1 - f); o.append(np.hstack([b[:, :480]] * 2))
    return o
def moth(img, t, x, y):   # one moth round the lamp
    a = t * 2.1; X1, Y1 = round(x + 17 * np.cos(a) + 5 * np.sin(a * 2.7)), round(y + 2 + 9 * np.sin(a * 1.3) + 3 * np.cos(a * 3.1)); w = int(t * 11) % 2
    img = img.copy(); _px(img, [X1], [Y1], (236, 214, 160)); _px(img, [X1 - 1, X1 + 1], [Y1 - w, Y1 - w], (180, 150, 110)); return img

# ---------------------------------------------------------------- the picture everybody uses
def shift(push): return round(12 * push)   # how far the stop itself has slid at this push (add it to glows you place by hand)
_bloom = bloom
def bloom(img, cx, cy, r, col=(255, 200, 110), a=.5, steps=5):   # the engine's bloom, worked out only where it shines: same pixels, a tenth of the time
    x0, x1, y0, y1 = max(0, int(cx - r)), min(W, int(cx + r) + 2), max(0, int(cy - r)), min(H, int(cy + r) + 2)
    if x1 <= x0 or y1 <= y0: return img
    b = np.s_[y0:y1, x0:x1]; img = img.copy(); q = img[b]; d = np.clip(1 - np.hypot(XX[b] - cx, YY[b] - cy) / r, 0, 1) ** 1.6; d = np.floor(d * steps + BAYER[b] * .9) / steps * a
    img[b] = np.clip(q + (np.array(col) - q * .4) * d[..., None], 0, 255).astype(np.uint8); return img
def flame(t): return 1 + .03 * np.sin(t * 9) + .02 * np.sin(t * 23)
def swing(t): return np.sin(t * 1.1) * 2
def scene(t, on=1., parts=(), before=(), weather='', snow=False, era='now', push=0., light=None, cam=0, behind=(), trees=(), rule=0, bench_on=True, extra=None, hole=False, wind=0., dim=1.):
    """The wide bus stop. push -1..1: slow drift, 0 = exactly the STOP offset. weather 'rain' 'snow' 'fog' ''; snow with weather '' = clear starry frost.
    More: cam = look so many px lower (0..80, more road); behind / trees = [(Layer, dx, dy)] behind the bench / among the trees; rule = angle of the board (None: no board, or a Layer);
    Every (Layer, dx, dy) may move by any distance and may have a 4th value: its own brightness. wind 0..1 for the snow; dim < 1 = darker night.
    extra = HxW light added to everything (headlights); hole = the gap in the wall ('full': with the bundle)."""
    G = shift(push); d = lambda k: round(k * push); cam = int(cam); amb = (HOUR[light][0] if light else .36) * dim; then = era == 'then'; day = light in ('grey', 'dawn')
    fl = on * flame(t) * (.35 if day else 1); sw = swing(t) * (on > 0); lx, ly = LAMP[0] + G + sw, LAMP[1] - cam; wet = weather == 'rain' or not snow
    pool = lamp(lx, ly + 40, 165, fl, 1, 1.05); cone = lamp(lx + sw * 2, GY + 10 - cam, 130, .62 * fl, 1.25, .5); xl = 0 if extra is None else extra; base = (1 + (amb / dim - .36) * 1.1) * dim
    li = amb + pool * 1.25 + cone * 1.2 + xl; near = amb + pool * .8 + cone * 1.7 + xl; far = base + np.maximum(xl, 0) * .8
    sk = 'cloud' if weather in ('rain', 'snow', 'fog') or day else 'stars' if snow else 'moon'; P = []; wd = snowy if snow else woods
    def A(q, k, li, dx=0, dy=0):
        x, y = d(k) + round(dx), round(dy) - cam; h, w = q.m.shape; ok = abs(x) <= PAD and y <= PAD and PAD - y + H <= h
        P.append((q, x, y, li) if ok else (place(q, x, y), 0, 0, li))
    A(once(sky, sk), 1, base); A(once(wd, 0), 3, far); A(once(wd, 1), 6, far)
    for q, dx, dy, *z in trees: A(q, 6, far * (z[0] if z else 1), dx, dy)
    A(once(wd, 2), 9, (.92 + pool * .35) * base + xl); A(once(ground, snow), 12, near); A(once(shelter, era, rule == 0 and not hole, hole), 12, li)
    if snow: A(once(lying), 12, li)
    if rule is not None and (not then or isinstance(rule, Layer)):
        if not isinstance(rule, (int, float)): A(rule, 12, li)
        elif rule or hole: A(once(board, round(rule)), 12, li)
        if snow and rule == 0: A(once(snowsign), 12, li)
    for q, dx, dy, *z in behind: A(q, 12, li * (z[0] if z else 1), dx, dy)
    if bench_on: A(once(bench), 12, li)
    for q, dx, dy, *z in parts: A(q, 12, li * (z[0] if z else 1), dx, dy)
    A(once(shade), 12, li); A(once(bulb, int(on > .3)), 12, 1 if on > .3 else .4 * base, round(sw * .5)); A(once(pole), 12, amb + .14 + pool * .7 + xl)
    for q, dx, dy, *z in before: A(q, 12, (amb + pool * 1.1 + cone * 1.1 + xl) * (z[0] if z else 1), dx, dy)
    A(once(front, snow), 20, (.9 + pool * .3) * base)
    img = paint(P, light, (GY + 15 - cam, H, once(wetmask)[cam:cam + H], .62 if wet else .3) if cam > 2 else None)
    if on > .3 and not day: img = bloom(img, lx - sw * .5, ly - 2, 46, a=.34 * fl); img = bloom(img, lx - sw * .5, ly - 1, 12, (255, 240, 190), .6 * fl, 3)
    if on > .3 and not day and weather == '' and not snow: img = moth(img, t, lx, ly)
    if weather == 'rain': img = rain(img, t, cam == 0)
    if weather == 'snow': img = flakes(img, t, cam < 30, wind)
    if weather == 'fog': img = fog(img, t, **(dict(col=(168, 182, 184)) if light == 'grey' else dict(col=(214, 178, 164)) if light == 'dawn' else {}))
    if snow and weather == '': img = glitter(img, t, on)
    if light == 'summer' and weather == '': img = fireflies(img, t)
    return img
def glitter(img, t, on=1.):   # frost: a few points on snow and roof that catch the light, one after the other
    img = img.copy(); r = np.random.default_rng(31); dark = RAMP[MATS['sky'], 1:4].astype(int)
    for i in range(420):   # stars, only where the sky really shows between the branches
        x, y, p, v, b = r.integers(2, W - 2), int(170 * r.random() ** 1.2), r.uniform(0, 6.28), r.uniform(.6, 1.6), r.random()
        if (np.abs(dark - img[y, x]).sum(1) < 4).any(): a = (.45 + .55 * b) * (.8 + .2 * np.sin(t * v + p)); _px(img, [x], [y], (236, 240, 226), a); b > .86 and _px(img, [x - 1, x + 1, x, x], [y, y, y - 1, y + 1], (150, 180, 196), a * .5)
    for i in range(70):
        x, y = r.integers(2, W - 2), r.choice([r.integers(0, 58), r.integers(248, 262)]); p, v = r.uniform(0, 6.28), r.uniform(.5, 1.1); a = max(0, np.sin(t * v + p)) ** 14
        if a > .15 and img[y, x].sum() > 200: _px(img, [x], [y], (255, 250, 230), a)
    return img
def fireflies(img, t):
    img = img.copy(); r = np.random.default_rng(8)
    for i in range(16):
        x, y, p, q = r.uniform(10, W - 10), r.uniform(150, 246), r.uniform(0, 6.28), r.uniform(.6, 1.2); a = max(0, np.sin(t * 1.1 * q + p * 3)) ** 2
        X1, Y1 = x + 14 * np.sin(t * .5 * q + p), y + 8 * np.sin(t * .8 * q + 2 * p)
        if a > .1: _px(img, [X1], [Y1], (232, 236, 140), a); _px(img, [X1 - 1, X1 + 1, X1, X1], [Y1, Y1, Y1 - 1, Y1 + 1], (150, 170, 80), a * .4)
    return img

# ---------------------------------------------------------------- behind big portraits
@cached
def close_wall():
    L = Layer(); r = np.random.default_rng(3); x = -PAD; j = 0
    while x < 262:
        w = int(r.integers(29, 37)); plank(L, x, -PAD, w - (j == 5), H + 2 * PAD, 'wood2', .52 - .05 * (j % 3), 200 + j, vert=True); g = streaks(L.m.shape, 230 + j, 10, 40, axis=0, keep=.6); L.add(L.rect(x + 1, -PAD, w - 2, H + 2 * PAD), .05 * g); L.put(L.rect(x + w - 1, -PAD, 1, H + 2 * PAD), 'void', .5)
        a, b = x + int(r.integers(8, 20)), int(r.integers(20, 200)); k = L.ell(a, b, 3, 5); L.add(k, -.16); L.rim(k, 1, 1, .1, -.1); x += w; j += 1
    for y in (26, 238): plank(L, -PAD, y, 276, 15, 'wood2', .46, y); L.put(L.rect(-PAD, y + 15, 276, 2), 'void', .6)
    L.add(L.rect(-PAD, -PAD, 280, 40), -.16); return L
@cached
def close_woods():
    L = Layer(); L.put(L.m == 0, 'fog1', np.clip(.52 + .0012 * L.yy + .10 * blobs(L.m.shape, 5, 60, 3), 0, .9)); r = np.random.default_rng(9)
    for x, w in ((268, 16), (322, 20), (352, 13), (398, 18), (452, 22), (486, 14)): trunk(L, x, -PAD, H + PAD, w, 'fog1', 300 + x, .30, -1, r.integers(-8, 8), roots=False)
    for x, w in ((296, 30), (420, 36)): trunk(L, x, -PAD, H + PAD, w, 'fog2', 320 + x, .34, -1, r.integers(-10, 10), roots=False)
    branch(L, 420, 70, 150, 60, 6, 'fog2', 4, .28, 3); branch(L, 296, 40, 30, 52, 5, 'fog2', 6, .28, 3); foliage(L, [(x, 262 - int(r.integers(0, 14)), 30, 26) for x in range(262, W + 40, 24)], 'fog2', 21, base=.34, amp=.24, dens=.5); return L
@cached
def close_post():   # the post beside the wall, and the backrest of the bench
    L = Layer()
    for j, y in enumerate((196, 222)): plank(L, -PAD, y, W + 2 * PAD, 19, 'wood', .46 - .05 * j, 260 + j); L.put(L.rect(-PAD, y + 19, W + 2 * PAD, 1), 'void', .5)
    plank(L, 247, -PAD, 25, H + 2 * PAD, 'wood', .44, 270, vert=True); L.put(L.rect(246, -PAD, 1, 400) | L.rect(272, -PAD, 1, 400), 'void', .5); return L
def CLOSE(t, on=1., weather='', push=0., light=None):
    """Background for people seen from the waist up on the bench: boards on the left (x < 246), one post (247 to 272), misty woods on the right, backrest y 196 to 241. Lamp above the middle (250, -12), out of the picture."""
    fl = on * flame(t); amb = HOUR[light][0] if light else .34; p = lamp(250 + swing(t) * 4 + shift(push), 10, 360, 1.15 * fl, 1.15, 1.); d = lambda k: round(k * push); base = 1 + (amb - .34)
    img = paint([(once(close_woods), d(5), 0, .80 * base + p * .22), (once(close_wall), d(12), 0, amb + p), (once(close_post), d(12), 0, amb + p)], light)
    k = XX > 272 + shift(push)
    if weather == 'snow': f = flakes(img, t, False); img = np.where((k & (YY < 196))[..., None], f, img)
    if weather == 'rain': f = rain(img, t, False); img = np.where((k & (YY < 196))[..., None], f, img)
    return img

# ================================================================== the shots
def art(m, fn, *a): return once(_art, m, fn, *a)   # a figure from another artist's module, painted once
def _art(m, fn, *a): o = getattr(__import__(m), fn)(*a); return o.copy() if isinstance(o, Layer) else o
def tall_art(fn, *a): return once(_tall_art, fn, *a)
def _tall_art(fn, *a): return lift(getattr(wren, fn)(*a))
def newcomer(): return lift(untangle(tall('newcomer')).seated('phone'))
def newcomer_stand():   # on her feet at the seated size: her own seated sprite raised by 14 px, her boots, longer legs between; middle x 283
    N = untangle(tall('newcomer')); q = N.seated('phone'); L = N.Layer(); up = (q.m > 0) & (q.yy <= 341) & (q.xx < 198); low = (q.m > 0) & ((q.yy > 341) | (q.xx >= 198))
    for sd in (1, -1): kx = 178 + sd * 8; k = N.part(L, L.poly([(kx - 5, 320), (kx + 5, 320), (kx + 4, 350), (kx - 4, 350)]), 'coat', 5); N.tone(L, k & (L.xx > kx), 4); N.tone(L, k & (L.yy < 331), 3)
    for k, dy in ((low, 0), (up, -14)):
        for a in 'mse': v = sh(getattr(q, a) * k, 0, dy); getattr(L, a)[sh(k, 0, dy)] = v[sh(k, 0, dy)]
    return lift(L)
def me(pose='calm'): return [(tall_art('bag'), 0, 0), (tall_art('seated', pose), 0, 0)]
def thing(turn=0., marks=2, tilt=0., snow=True, br=0, lit=1.):   # the Counter on the bench; br = the head breathes one pixel
    b, h = art('counter_w', 'seated', round(turn * 6) / 6, marks, round(tilt), snow); return [(b, 0, 0, lit), (h, 0, br, lit)]
def puff(img, t, x, y, every=3.1, sx=1, a=.5):   # breath in the cold, hard steps, drifting to the lamp
    f = (t % every) / 1.6
    if f >= 1: return img
    q = np.zeros((H, W), np.float32)
    for i in range(3): q = np.maximum(q, np.clip(1.3 - np.hypot(XX - x - sx * ((5 + 6 * i) * f + 3 * i), (YY - y + (5 + 4 * i) * f) * 1.4) / (2.5 + 5 * f), 0, 1))
    q = np.floor(q * 3 + BAYER * .8) / 3 * a * min(1, f * 6) * (1 - f); return (img + (np.array((186, 206, 208)) - img) * q[..., None]).astype(np.uint8)
def drift(t, T, a=-.35, b=.35): return a + (b - a) * float(ease(t / T))
def right_dark(k): return -k * np.clip((XX - 262) / 46, 0, 1) * np.clip((392 - XX) / 40, 0, 1) * (YY > 62)

def c2_wide(t, T, c):   # he waits; on his right something fills the shadow, two thin marks glow in it
    p = drift(t, T); w = 'up' if c.word(4, 6) - .5 < t < c.word(4, 8) else 'calm'
    img = scene(t, 1, me(w) + thing(lit=.42), snow=True, weather='snow', push=p, extra=right_dark(.38)); return puff(img, t, 209 + shift(p), 166)

# ---- the rule, near
@cached
def rule_big():   # the board of Part 1's first picture, on our upright boards
    L = untangle(tall('counter')).hook_wall(); k = (L.xx >= 6) & (L.xx <= 174) & (L.yy >= 70) & (L.yy <= 296) & (L.m != MATS['wood2']); o = lift(L, 34, -50, k); q = o.m > 0; L2 = Layer(); L2.put((sh(q, 4, 5) | sh(q, 2, 3)) & ~q, 'void', .3); return merge(L2, o)
def wren_face(lid='open', dx=0, dy=0, brow='calm', mouth='calm'): return once(_wren_face, lid, dx, dy, brow, mouth)
def _wren_face(*a): lid, dx, dy, brow, mouth = a; return lift(wren.merge(wren.f_back(), wren.f_head(), wren.f_eyes(lid, dx, dy), wren.f_brows(brow), wren.f_mouth(mouth), wren.f_hat(), wren.f_body()), 212, -14)
def c2_rule(t, T, c):   # the board fills the wall; his eyes go up to it on the word, and come back to us
    p = drift(t, T, .3, -.3); up = c.word(4, 13) - .5; back = c.off(4) + .15; br = round(.5 + .5 * np.sin(t * 1.8)); look = (-5, -2) if up < t < back else (0, 0)
    bl = any(a < t < a + .13 for a in (.7, up - .06, back - .06)); fl = flame(t); li = .40 + lamp(262 + 4 * swing(t), -10, 380, 1.05 * fl, 1.1, 1.); g = shift(p)
    img = CLOSE(t, 1, 'snow', p); img = over(img, [(once(rule_big), g, 0, li), (wren_face('shut' if bl else 'calm', *(look if not bl else (0, 0))), round(16 * p), br, .52 + .5 * li)])
    return puff(img, t + 1.2, 356, 212, 3.4, a=.35)
def over(img, parts):   # compose() in front of a finished picture
    k = np.zeros((H, W), bool)
    for L, dx, dy, _ in parts: k |= L.m[PAD - dy:PAD - dy + H, PAD - dx:PAD - dx + W] > 0
    return np.where(k[..., None], compose(parts), img)

# ---- the wind, the nail
DROP = .55   # seconds after line 7 ends: the nail lets go
REST = 63    # degrees at which the board hangs still
def hang(t):   # angle of the board, t seconds after the nail lets go: falls, swings past, settles
    return 0 if t <= 0 else REST * (1 - np.cos(4.6 * t) * np.exp(-1.15 * t))
def gust(t, c):   # the wind of c2_wind and c2_hole: one clock, so the cut between them does not jump
    a, t0 = c.word(7, 5), c.off(7) + DROP; return .15 + .85 * float(ease((t - a + 1) / 1.6)) * (1 - .55 * float(ease((t - t0 - .4) / 1.3)))
def c2_wind(t, T, c):
    t0 = c.off(7) + DROP; a = c.word(7, 5); g = gust(t, c); ang = hang(t - t0); p = drift(t, T, .3, -.2)
    if t < t0 and g > .57: ang = (0, 1, 2, 1)[int(t * 7) % 4] if int(t * 1.3) % 2 else 0   # it lifts and claps against the wall
    w = 'calm' if t < a + .3 else 'up' if t < t0 + .25 else 'scared' if t < t0 + 1.2 else 'up'
    img = scene(t, 1, me(w) + thing(float(ease((t - t0 - .3) / .5)) * .67), snow=True, weather='snow', push=p, wind=g, rule=round(ang / 2) * 2 if ang > 3 else ang, hole='full' if t > t0 else False); return puff(img, t, 209 + shift(p), 166)

# ---- the hole behind the board
@cached
def hole_wall():   # grey boards, close; a gap where two of them were cut short; dark behind it
    L = Layer(); r = np.random.default_rng(12); x = -PAD - 9; j = 0
    while x < W + PAD: w = int(r.integers(44, 54)); plank(L, x, -PAD, w, H + 2 * PAD, 'wood2', .60 - .05 * (j % 3), 400 + j, vert=True); g = streaks(L.m.shape, 430 + j, 12, 50, axis=0, keep=.55); L.add(L.rect(x + 1, -PAD, w - 2, H + 2 * PAD), .06 * g); L.put(L.rect(x + w - 1, -PAD, 1, H + 2 * PAD), 'void', .5); x += w; j += 1
    q = L.poly([(116, 34), (404, 26), (410, 238), (122, 246)]); L.add(q, .09); L.rim(q, 1, 1, .08, -.12)          # paler wood where the board hung for years
    for a, b in ((104, 60), (440, 190), (70, 214)): k = L.ell(a, b, 5, 8); L.add(k, -.2); L.rim(k, 1, 1, .14, -.14); L.add(L.ell(a, b, 2, 4), -.12)
    h = L.poly([(178, 74), (196, 62), (214, 70), (232, 58), (262, 66), (290, 60), (306, 72), (330, 64), (344, 80), (340, 118), (348, 150), (338, 184), (314, 196), (292, 188), (264, 198), (236, 190), (214, 198), (190, 186), (182, 150), (174, 112)])
    for d in range(3, 0, -1):
        o = h.copy()
        for _ in range(d * 2): o = grow(o)
        L.put(o & ~h, 'wood2', (.0, .86, .72, .5)[d] - .1 * (d == 1))
    L.put(h, 'void', np.clip(.34 + .10 * streaks(L.m.shape, 9, 10, 40, axis=0), 0, 1)); s1 = h & ~sh(h, 0, 7); L.put(s1, 'wood2', .16); s2 = h & ~sh(h, -7, 0); L.put(s2, 'wood2', .24); s3 = h & ~sh(h, 0, -9); L.put(s3, 'wood2', .42); L.rim(s3, 0, -1, .16, 0)
    for a, b, n in ((206, 66, 34), (272, 62, 20), (320, 66, 26), (226, 192, -22), (300, 190, -16)): k = L.poly([(a - 4, b), (a + 4, b), (a, b + n)]); L.put(k, 'wood2', .62); L.rim(k, 1, 0, .16, -.2)   # splinters
    k = L.rect(150, 40, 3, 3); L.put(k, 'metal', .3); L.put(L.line([(151, 43), (150, 60), (152, 84)], 1), 'wood', .35)   # empty nail hole with its rust run
    return L
@cached
def bundle():   # the notebook in its oilcloth, tied with string, leaning in the gap
    L = Layer(); k = L.poly([(214, 104), (298, 92), (304, 96), (312, 172), (306, 180), (224, 190), (216, 184), (210, 110)]); st = blobs(L.m.shape, 5, 16, 3); L.put(k, 'coat', np.clip(.72 + .10 * st - .0016 * (L.xx - 262), 0, 1)); L.rim(k, 1, -1, .16, -.25)
    f = L.poly([(210, 110), (250, 128), (304, 96), (298, 92), (214, 104)]); L.put(f, 'coat', np.clip(.84 + .08 * st, 0, 1)); L.rim(f, 0, 1, -.3, .1)     # the folded flap
    for a in ([(222, 130), (228, 180)], [(296, 118), (300, 172)], [(236, 126), (230, 150)], [(284, 112), (290, 140)], [(240, 176), (262, 172)]): q = L.line(a, 1); L.add(q, -.2); L.add(sh(q, 1, 0), .14)
    for a in ([(256, 98), (268, 184)], [(211, 152), (310, 138)]): q = L.line(a, 3); L.put(q, 'paper', .66); L.add(q & ((L.xx + L.yy).astype(int) % 4 < 2), -.22); L.add(sh(q, 1, 2) & k & ~q, -.2)   # string
    for a in ([(262, 144), (250, 134), (244, 140), (260, 146)], [(262, 144), (274, 131), (282, 136), (264, 146)], [(262, 145), (254, 162)], [(262, 145), (274, 158)]): L.put(L.line(a, 2), 'paper', .74)
    L.put(L.ell(262, 145, 3, 3), 'paper', .60); return outline(L)
@cached
def board_near():   # the edge of the hanging board at the left, close
    L = Layer(); k = L.poly([(-40, -30), (42, -30), (96, 118), (70, 300), (-40, 300)]); st = blobs(L.m.shape, 12, 24, 3); L.put(sh(k, 5, 6), 'void', .3); L.put(k, 'wood', .22); k = L.poly([(-40, -30), (37, -30), (90, 118), (64, 300), (-40, 300)]); L.put(k, 'paper', np.clip(.62 + .10 * st, 0, 1)); L.rim(k, 1, -1, .12, -.2)
    e = k & ~sh(k, -9, 0); L.put(e & (blobs(L.m.shape, 19, 12, 2) > .25), 'wood', .34); L.add(k & (streaks(L.m.shape, 20, 6, 26) > .6), -.08)
    for a in ([(-20, 30), (30, 60), (-10, 92), (44, 116)], [(-20, 168), (52, 150), (30, 214)], [(-10, 250), (46, 240)]): q = L.line(a, 13) & k; L.put(q, 'red', np.clip(.52 + .14 * st, 0, 1)); L.rim(q, 1, -1, .14, -.18)
    return L
def grab(k): return once(_grab, round(k * 8))
def _grab(n):   # his left hand from the right, close: (fingers, which go behind the bundle; thumb, palm and sleeve in front of it). n 0 open .. 8 closed round the edge
    B = shorts('bus'); lt = (.3, -.9); q = n / 8; F, T_ = B.Layer(620, 330), B.Layer(620, 330); m = lambda a, b: a + (b - a) * q; limb = lambda L, P, mat, v, amp=.18: B.limb(L, P, mat, v, lt, amp)
    for y0, y1, x1, r in ((166, 178, 284, 5), (157, 166, 272, 5.8), (147, 153, 266, 6.2), (137, 139, 270, 6)): limb(F, [(334, y0, r + 1.2), (m(306, 304), m(y1 - 4, y0 + 1), r + .4), (m(x1, x1 + 8), m(y1, y0 + 3), r - 1)], 'skin', .54); F.put(F.ell(m(x1, x1 + 8), m(y1, y0 + 3) - 2, 3, 2), 'skin', .82)
    limb(T_, [(430, 172, 25), (500, 186, 29), (660, 222, 36)], 'red', .52, .22)
    for a in ([(440, 152), (450, 172), (444, 192)], [(478, 158), (486, 180), (482, 206)], [(524, 168), (532, 192)]): T_.add(T_.line(a, 2), -.13); T_.add(sh(T_.line(a, 1), 2, 0), .09)
    limb(T_, [(400, 165, 20), (420, 169, 23)], 'paper', .60, .24); T_.add(T_.m == MATS['paper'], .09 * streaks(T_.m.shape, 8, 2, 5, axis=0, keep=.3))
    limb(T_, [(386, 161, 13), (362, 155, 16), (342, 151, 17)], 'skin', .56); tx, ty = m(300, 281), m(112, 146); mx, my = m(318, 306), m(120, 131)
    limb(T_, [(352, 140, 10), (332, m(129, 133), 8.4), (mx, my, 7.2), (tx, ty, 5.6)], 'skin', .60); T_.put(T_.ell(tx + 1, ty - 1.5, 3.6, 2.6), 'skin', .88); T_.add(T_.line([(mx + 2, my - 4), (mx + 1, my + 2)], 1), -.14); T_.add(T_.line([(340, 160), (352, 166), (366, 166)], 1), -.12)
    return lift(F, 0, 0), lift(T_, 0, 0)
def raised(n): return once(_raised, n)
def _raised(n):   # Wren on his feet, his arm on the left of the picture going up to the hole; n 0 .. 5. Made of the locked figure and its own tools
    L = wren.standing_wide('reach'); k = (L.xx < 102) & (L.yy > 268) & (L.yy < 298); L.m[k] = 0; q = n / 5; S = wren.S; x = 118; wx, wy = x - 27 + 1 * q, 296 - 46 * q; k = wren.part(L, L.poly([(x - 7, 281), (x - 13, 279), (wx - 4, wy - 1), (wx + 3, wy + 5), (x - 13, 294), (x - 8, 296)]), 'red', 4)
    wren.tone(L, k & ~sh(k, 2, 1), 5); wren.tone(L, k & ~sh(k, -2, -1), 3)
    for f in (.35, .6, .82): a, b = x - 11 + (wx - x + 11) * f, 286 + (wy - 286) * f; wren.step(L, k & L.line([(a - 2, b - 2), (a + 2, b + 2)], 1), -2)
    hx, hy = wx - 3, wy - 6; h = wren.part(L, L.ell(hx, hy, 4, 4.6) | L.poly([(hx - 4, hy - 1), (hx - 5, hy - 8), (hx + 1, hy - 9), (hx + 3, hy - 2)]) | L.line([(hx + 3, hy), (hx + 5, hy - 4)], 2), 'skin', 6); wren.tone(L, h & (L.xx < hx - 2), 5); wren.tone(L, h & ((L.xx == round(hx - 2)) | (L.xx == round(hx))) & (L.yy < hy - 3), 4); wren.cuff(L, wx, wy, 5, 4, 5)
    return lift(wren.ink(L))
def c2_hole(t, T, c):
    a = c.word(8, 5) - .7; k = float(ease((t - a) / .5)); img = None   # wide: he gets up and reaches for the gap; then the gap itself
    if k < 1:
        s0 = min(.9, a * .3); s1 = min(1.5, a * .5); up = t > s0; w = [(tall_art('bag'), 0, 0), (raised(min(5, int((t - s1) * 11))) if t > s1 else tall_art('standing_wide', 'alone'), -6, 0)] if up else me('up'); ang = hang(t - c.off(7) - DROP)
        img = scene(t, 1, w + thing(.67), snow=True, weather='snow', push=-.2, wind=gust(t, c), rule=round(ang / 2) * 2, hole='full')
    if k > 0:
        u = t - a; q = np.clip(u / max(.1, T - a), 0, 1); r = float(ease((q - .10) / .34)); shut = float(ease((q - .36) / .18)); out = float(ease((q - .62) / .38)); bx, by = round(44 * out), round(8 * out); d = round(6 * q)
        hx, hy = round(170 * (1 - r)) + bx, round(26 * (1 - r)) + by; fl = flame(t); li = .30 + lamp(330 + 5 * swing(t), 20, 400, 1.15 * fl, 1.2, 1.); fin, thumb = grab(shut)
        b = place(once(bundle), bx, by); b2 = b.copy(); b2.m[~once(_mouth)] = 0 if out < .1 else b2.m[~once(_mouth)]
        z = compose([(once(hole_wall), -d, 0, li), (once(board_near), -2 * d, 0, .1 + .9 * li), (place(fin, hx, hy), -d, 0, .10 + .8 * li), (b2, -d, 0, .24 + .72 * li), (place(thumb, hx, hy), -d, 0, .14 + .86 * li)]); z = dustfall(z, t, 262)
        img = z if img is None else dissolve(img, z, k)
    return img
def _mouth(): L = once(hole_wall); return L.poly([(174, 60), (348, 58), (352, 190), (176, 200)])
def dustfall(img, t, x):   # wood dust and a few flakes sail through the lamp light
    img = img.copy(); r = np.random.default_rng(5); n = 34; x0, y0, v, p = r.uniform(0, W, n), r.uniform(0, H, n), r.uniform(5, 16, n), r.uniform(0, 6.28, n)
    _px(img, (x0 + 9 * np.sin(t * .7 + p) + 4 * t) % W, (y0 + v * t) % H, (226, 204, 160), .55 * (np.sin(t * 1.3 + p) > -.2)); return img

# ---- rain, 68 years ago
def beam(x, y, d=1, ln=300, a=1.): u = (XX - x) * d; return a * np.clip(u / 26, 0, 1) * np.clip(1 - u / ln, 0, 1) * np.clip(1.15 - np.abs(YY - y - u * .02) / (12 + u * .34), 0, 1)   # headlight cone from (x, y)
def c4_lights(t, T, c):   # dark stop, one lamp; Bus 13 always comes from the right: its light comes up the road and finds her; her hand goes up
    cam = 34; a = c.on(22); f = float(ease((t - .2) / (a + 1.9))); x = W + 330 - 300 * f; b = beam(x, 214 - cam, -1, 330 + 120 * f, .75 * f) + .34 * f * np.exp(-((XX - 236) / 120) ** 2) * np.clip((YY - 40) / 120, 0, 1)
    seen = t > c.word(22, 3) - .2; el = art('people', 'elsie', 'wave' if seen else 'stand'); dy = -1 if seen and int((t - a) * 2.6) % 5 == 0 else 0
    img = scene(t, .82, [(art('people', 'suitcase'), 56, 0), (el, 14, dy, 1 - .24 * f)], era='then', weather='rain', cam=cam, push=drift(t, T, -.3, .3), extra=b)
    d = np.floor(np.clip(beam(x, 214 - cam, -1, 520, 1.) * f, 0, 1) * 5 + BAYER * .9) / 5 * .34; return np.clip(img + np.array((255, 226, 160)) * d[..., None] * (1 - img / 340), 0, 255).astype(np.uint8)

# ---- the stop, small: drawn anew at every size
def mini(s_, cx, gy, era='now', fig=None): return once(_mini, s_, cx, gy, era, fig)
def _mini(z, cx, gy, era, fig):   # shelter at z times its size, ground line gy
    L = Layer(); X_ = lambda x: round(cx + (x - 240) * z); Y_ = lambda y: round(gy + (y - 252) * z); n = lambda v: max(1, round(v * z)); new = era == 'then'; r = np.random.default_rng(7)
    B = lambda x, y, w, h: L.rect(X_(x), Y_(y), max(1, X_(x + w) - X_(x)), max(1, Y_(y + h) - Y_(y)))
    k = L.poly([(X_(100), Y_(250)), (X_(380), Y_(250)), (X_(392), Y_(266)), (X_(88), Y_(266))]); L.put(k, 'road', np.clip(.62 + .06 * streaks(L.m.shape, 3, 3, 9), 0, 1)); L.rim(k, 0, -1, .16, -.3)
    k = B(151, 66, 78, 184); L.put(k, 'wood' if new else 'wood2', .46)
    for j in range(7 if z > .3 else 4): q = L.rect(X_(151 + (11 if z > .3 else 20) * j), Y_(66), 1, Y_(250) - Y_(66)) & k; L.add(q, -.18); L.add(sh(q, 1, 0) & k, .10)
    if z > .3: q = B(156, 150, 34, 34); L.put(q, 'paper', .58); [L.put(L.rect(X_(158), Y_(154 + 7 * j), n(28), 1), 'paper', .32) for j in range(4)]
    if not new: q = B(156, 95, 62, 38); L.put(q, 'paper', .70); L.rim(q, -1, -1, .1, -.16); [L.put(L.rect(X_(165 + 3 * (j == 1)) + i * max(2, n(8)), Y_(99 + 11 * j), max(1, n(5)), max(1, n(6))), 'red', .44) for j, m in enumerate((5, 4, 5)) for i in range(m)]
    for y in (188, 218): L.put(B(226, y, 102, 5), 'wood', .42)
    for x in (143, 327): k = B(x, 62, 11, 189); L.put(k, 'wood', .5); L.rim(k, -1 if x > 240 else 1, 0, .16, -.2); L.put(B(x - 2, 243, 15, 10), 'road', .5)
    L.put(B(133, 61, 214, 11), 'wood', .46); L.rim(B(133, 61, 214, 11), 0, 1, .1, -.1)
    st = max(3, 7 * z); y = 0.; h = Y_(59) - Y_(0)
    while y < h:   # shingles, as many as fit at this size
        f = y / h; xl, xr = X_(152 - 32 * f), X_(328 + 32 * f); x = xl - r.integers(0, 4); yy = Y_(0) + y
        while x < xr:
            w = int(r.integers(max(3, 7 * z), max(5, 13 * z))); q = L.rect(max(x, xl), round(yy), min(x + w, xr) - max(x, xl) - 1, round(st)); v = .46 + .1 * (1 - f) + r.normal(0, .05); L.put(q, 'leaf' if new else 'roof', float(np.clip(v, 0, 1))); L.add(q & (L.yy >= round(yy + st) - 1), -.2); x += w
        y += st
    L.put(B(118, 58, 244, 4), 'wood', .34); L.put(L.rect(X_(118), Y_(58), X_(362) - X_(118), 1), 'wood', .52)
    for x in (173, 313): L.put(B(x, 188, 6, 64), 'wood', .3)
    for y, h, v in ((185, 8, .56), (195, 8, .5), (214, 6, .72), (220, 4, .36)): L.put(B(167, y, 158, h), 'wood', v); L.put(L.rect(X_(167), Y_(y), X_(325) - X_(167), 1), 'wood', min(.95, v + .16))
    if fig: fig(L, X_, Y_, z)
    L.put(L.rect(X_(248), Y_(72), 1, n(11)), 'void', .4); k = L.poly([(X_(244), Y_(82)), (X_(252), Y_(82)), (X_(258), Y_(90)), (X_(238), Y_(90))]); L.put(k, 'metal', .55); k = L.ell(X_(248), Y_(92), max(1, 4 * z), max(1, 3.4 * z)); L.put(k, 'glow', .95, .95)
    L.put(L.rect(X_(130), Y_(94), max(1, n(3)), Y_(252) - Y_(94)), 'metal', .5); k = L.ell(X_(130), Y_(94), max(2, 14 * z), max(2, 14 * z)); L.put(grow(k) & ~k, 'void', .4); L.put(k, 'red', .55); L.put(k & (np.abs(L.yy - Y_(94)) <= max(0, 4 * z)), 'white', .62)
    return L
def girl(L, X_, Y_, z, arm=0):   # the yellow raincoat at any size; arm = which way the raised hand leans
    x, y = X_(262), Y_(250); u = z; Q = lambda P: L.poly([(x + a * u, y + b * u) for a, b in P]); w = max(1, round(5 * u)); E_ = np.zeros(L.m.shape, bool)
    S_ = [(Q([(-9, -14), (-2, -14), (-2, 0), (-9, 0)]), 'wood', .34), (Q([(2, -14), (9, -14), (9, 0), (2, 0)]), 'wood', .30), (Q([(-10, -46), (10, -46), (16, -13), (-16, -13)]), 'glow', .42), (L.ell(x, y - 54 * u, max(1.6, 11 * u), max(1.6, 12 * u)), 'glow', .47), (L.line([(x + 9 * u, y - 42 * u), (x + (17 + 2 * arm) * u, y - 58 * u), (x + (17 + 8 * arm) * u, y - 76 * u)], w), 'glow', .48)]
    for k, *_ in S_: E_ |= k
    L.put(grow(E_) & ~E_, 'void', .35)
    for k, m, v in S_: L.put(k, m, v); u > .3 and L.rim(k, 1, -1, .10, -.16)
    k = L.ell(x + (17 + 8 * arm) * u, y - 78 * u, max(.8, 3 * u), max(.8, 3.4 * u)); L.put(k, 'skin', .72)
    k = L.ell(x + u, y - 52 * u, max(1.1, 7 * u), max(1.1, 7.6 * u)); L.put(k, 'skin', .66)
    if u > .3: L.put(k & (L.yy < y - 55 * u), 'coat', .5); [L.put(L.rect(round(x + a * u), round(y - 52 * u), 1, 2 if u > .5 else 1), 'void', .3) for a in (-3, 5)]
    k = Q([(19, -22), (44, -22), (44, 0), (19, 0)]); L.put(grow(k) & ~k, 'void', .3); L.put(k, 'wood', .60); L.rim(k, 1, -1, .14, -.2)   # her suitcase
    if u > .3: L.put(L.rect(round(x + 25 * u), round(y - 22 * u), 1, round(22 * u)) | L.rect(round(x + 38 * u), round(y - 22 * u), 1, round(22 * u)), 'wood', .28); L.put(L.rect(round(x + 30 * u), round(y - 15 * u), 2, 2), 'paper', .8)
def girl0(*a): girl(*a, 0)
def girl1(*a): girl(*a, 1)
@cached
def away_woods():   # the road back, between two walls of trees
    L = Layer(); L.put(L.m == 0, 'sky', np.clip(.42 - .0011 * np.hypot(L.xx - 246, (L.yy - 120) * 1.6) + .10 * blobs(L.m.shape, 3, 44, 3), 0, 1)); r = np.random.default_rng(4)
    for d, mat, n in ((0, 'fog1', 26), (1, 'fog2', 20), (2, 'fog3', 16)):
        for i in range(n):
            u = (i + r.random()) / n; sd = r.choice([-1, 1]); x = 246 + sd * ((14, 40, 96)[d] + 250 * u ** 1.1); by = 128 + (abs(x - 246) * (.16, .26, .34)[d]); h = (54, 86, 130)[d] + abs(x - 246) * (.45, .6, .8)[d]; conifer(L, x, by + 14, h, h * .34, mat, int(r.integers(1e6)), (.30, .27, .24)[d])
        k = L.yy > 126 + np.abs(L.xx - 246) * (.16, .26, .34)[d]; L.put(k, mat, .3)
    g = streaks(L.m.shape, 6, 5, 22); k = L.poly([(243, 128), (249, 128), (560, 320), (-90, 320)]); L.put(k, 'road', np.clip(.52 - .0006 * (L.yy - 128) + .07 * g, 0, 1))
    for sd in (-1, 1): q = L.poly([(246 + sd * 3, 128), (246 + sd * 4, 128), (246 + sd * 330, 320), (246 + sd * 306, 320)]); L.put(q, 'grass', np.clip(.50 + .1 * g, 0, 1))
    y = 134.
    while y < 300: h = (y - 126) * .16; w = (y - 126) * .02; L.put(L.poly([(246 - w, y), (246 + w, y), (246 + w * 1.2, y + h), (246 - w * 1.2, y + h)]), 'white', .52); y += h * 2.4
    return L
@cached
def rear():   # the back window from inside: rubber, metal, dark wall, two hats that do not turn round
    L = Layer(); r_ = lambda a: ((L.xx < 240 - 196 + a) | (L.xx > 240 + 196 - a) | (L.yy < 22 + a) | (L.yy > 222 - a)) | np.logical_and.reduce([np.abs(L.xx - 240) > 196 - a - 34, np.abs(L.yy - 122) > 100 - a - 34, np.hypot(np.abs(L.xx - 240) - (162 - a), np.abs(L.yy - 122) - (66 - a)) > 34])
    k = r_(0); L.put(r_(9), 'void', .5); L.put(r_(6), 'metal', .40); L.put(r_(4), 'metal', .56); L.put(r_(1), 'void', .3); L.put(k, 'plum', np.clip(.40 + .04 * blobs(L.m.shape, 2, 30, 2) - .0008 * np.abs(L.yy - 120), 0, 1)); q = r_(6) & ~r_(4); L.add(q & (L.yy < 60), .16)
    for y in (8, 240): L.put(L.rect(-PAD, y, W + 2 * PAD, 2), 'metal', .5); L.put(L.rect(-PAD, y + 2, W + 2 * PAD, 1), 'void', .4)
    for x in (24, 456): [L.put(L.rect(x, y, 2, 2), 'metal', .62) for y in range(20, 240, 24)]
    k = L.rect(-PAD, 246, W + 2 * PAD, 60); L.put(k, 'plum', np.clip(.50 + .06 * ((L.xx.astype(int) // 6) % 2), 0, 1)); L.rim(k, 0, -1, .2, 0)
    for x, w in ((92, 1.), (168, .92)):   # seen from behind: hat, collar, wet shoulders
        k = L.poly([(x - 40 * w, 300), (x - 36 * w, 250), (x - 14 * w, 234), (x + 14 * w, 234), (x + 36 * w, 250), (x + 40 * w, 300)]); L.put(grow(k), 'void', .4); L.put(k, 'coat', np.clip(.56 - .004 * np.abs(L.xx - x), 0, 1)); L.rim(k, 1, -1, .16, -.2)
        k = L.ell(x, 226, 11 * w, 13 * w); L.put(k, 'coat', .3); k = L.poly([(x - 13 * w, 214), (x - 11 * w, 198), (x - 3, 194), (x + 9 * w, 196), (x + 13 * w, 214)]); L.put(grow(k), 'void', .4); L.put(k, 'coat', .66); L.rim(k, 1, -1, .2, -.2); L.put(L.rect(x - 13 * w, 210, 26 * w, 4), 'red', .30)
        k = L.ell(x, 215, 25 * w, 4); L.put(grow(k), 'void', .4); L.put(k, 'coat', .7); L.rim(k, 0, -1, .2, -.25)
    return L
AWAY = [(.62, 330, 196), (.40, 304, 172), (.26, 284, 156), (.17, 272, 147), (.11, 264, 140)]
def c4_away(t, T, c):   # five sizes, each its own drawing; she waves in every one
    n = len(AWAY); u = min(n - 1.001, (t / T) ** .8 * n); i = int(u); f = float(ease((u - i - .78) / .22)) if i < n - 1 else 0.
    def one(j):
        z, cx, gy = AWAY[j]; lx, ly = cx + 8 * z, gy - 160 * z; g = girl1 if int(t * 2.4) % 2 else girl0; p = lamp(lx, ly + 40 * z, 165 * z, 1.1, 1, 1.05) + lamp(lx, gy, 150 * z, .7, 1.4, .5); z0 = (.80, .64, .52, .44, .38)[j]
        im = compose([(once(away_woods), 0, 0, z0 + .5 * p), (mini(z, cx, gy, 'then', g), 0, 0, .34 + 1.25 * p)]); return bloom(im, lx, ly, max(5, 46 * z), a=.42)
    img = one(i)
    if f > 0: img = dissolve(img, one(i + 1), f)
    img = rain(img, t * .9, False, .7); d = np.floor(np.clip((YY - 176) / 120, 0, 1) * np.clip(1 - np.abs(XX - 240) / 190, 0, 1) * 5 + BAYER * .9) / 5 * .34 * flame(t); img = np.clip(img + np.array((190, 34, 24)) * d[..., None] * .8, 0, 255).astype(np.uint8)   # tail lights on the wet road
    img = drops(img, t); return over(img, [(once(rear), 0, round(.6 * np.sin(t * 2.1) + .4 * np.sin(t * 5.3)), .95)])
def drops(img, t):   # rain on the glass: beads that sit, a few that run
    img = img.copy(); r = np.random.default_rng(77)
    for i in range(110):
        x, y, s_ = r.integers(46, 434), r.integers(26, 220), r.integers(1, 3)
        if i % 6 == 0: v = r.uniform(16, 44); y = 24 + (y + v * t + 6 * np.sin(t * 1.7 + i)) % 196; [_px(img, [x], [y - q], (150, 176, 188), .34 * (1 - q / 16)) for q in range(2, 16)]
        _px(img, [x, x + s_ - 1], [y, y], (196, 214, 214), .7); _px(img, [x, x + 1], [y + 1, y + 1], (22, 36, 54), .6)
    return img

# ---- the grey morning
def c5_morning(t, T, c):   # nobody. The case stands under the bench, dry
    p = drift(t, T, .5, -.5); img = scene(t, 0, behind=[(art('people', 'suitcase'), -6, -1, 1.35)], era='then', light='grey', push=p, weather='fog'); r = np.random.default_rng(3); g = shift(p)
    for i, x in enumerate(range(127, 361, 26)):   # last drops from the eaves
        f = (t * .7 + r.random()) % 1; y = 63 + max(0, f - .35) ** 2 * 460
        if y < 250: _px(img, [x + g] * 3, [y, y + 1, y + 2], (206, 218, 218), .8)
    return leaffall(img, t, 5, 3)
def leaffall(img, t, n, seed):
    img = img.copy(); r = np.random.default_rng(seed); cols = [(185, 113, 58), (162, 75, 60), (133, 74, 48), (185, 163, 80)]
    for i in range(n):
        x0, y0, p, q = r.uniform(0, W), r.uniform(0, 260), r.uniform(0, 6.28), r.uniform(.7, 1.3); y = (y0 + 24 * q * t) % 262; x = (x0 + 11 * np.sin(t * 1.5 * q + p) - 7 * t) % W; f = LEAF[(int(t * 4 * q + i)) % 4]
        if _under(np.array([x]), np.array([y]), True)[0] and i % 3: continue
        _px(img, [x + a for a, b in f] + [x + 1, x + 2], [y + b for a, b in f] + [y + 1, y + 1], cols[i % 4], .92)
    return img

# ---- Tobias comes back
def step_art(kind, k, age): return once(_step_art, kind, k, age)   # k = quarter poses, so the foot stays where it is put
def _step_art(kind, k, age): m = __import__('tobias'); return m._side(kind, k / 4, age) if hasattr(m, '_side') else m.standing(f'{kind}{k // 4}', age)
def c6_walk(t, T, c):   # up the road with her suitcase, slowly; he stops at the bench and looks at the empty place
    cam = 40; end = 304; stop_ = T - max(.9, .12 * T); v = 37.; d = v * (stop_ - t); p = drift(t, T, -.4, .4)
    if d > 0: k = -int(np.ceil(d / 1.5)); fig = (step_art('walk', k % 32, 'coat'), end - 240 + k * 1.5, 13)
    else: fig = (art('tobias', 'standing', 'case', 'coat'), end - 240, 13)
    img = scene(t, 1, before=[fig], era='then', cam=cam, push=p, weather='fog'); return puff(img, t, end + 14 + shift(p) - max(0, d), 150 - cam, 2.6) if d < 330 else img

# ---- 3:13
def tob(pose, dx=0): return (art('tobias', 'seated', pose, 'coat'), dx, 0)
def c6_dark(t, T, c):
    out = c.word(38, 7); back = out + max(3., .42 * (c.on(39) - out)); buzz = out - .5 < t < out and int((t - out + .5) * 5) % 2; on = 0. if out <= t < back else .5 if buzz else float(np.clip((t - back) / .3, .4, 1)) if t > back else 1.
    p = drift(t, T, .3, -.3); dm = 1. if on else .42 + .12 * float(ease((t - out) / 2.5)); case = (art('people', 'suitcase'), 14, 0); see = back + 1.6; here = t > (out + back) / 2; look = 'still' if t < out else 'look' if t < see else 'right'
    u = max(0, t - see); sway = round(1.5 * np.sin(u * .7)); tr = [(art('counter_w', 'standing', 1), 128 + sway, 6, .88)] if here and on else []
    img = scene(t, on, [case, tob(look, -70)], trees=tr, era='then', push=p, dim=dm)
    if tr: img = bloom(img, 439 + sway + round(6 * p), 126, 13, (240, 100, 36), .34 * (.8 + .2 * np.sin(t * 1.7)), 4)
    return puff(img, t, 217 + shift(p), 166, 2.4 if t < see else 1.7)
def c6_gone(t, T, c):   # so close that its hand lies on the post; the lamp dips; only the post is there
    a = c.word(44, 3); b = a + .5; on = 0. if a <= t < b else .5 if a - .12 < t < b + .12 else 1.; p = drift(t, T, -.2, .2); g = shift(p); see = b + min(1.1, .3 * (T - b)); lap = t < (a + b) / 2   # he puts the case down while it is dark
    th = [(once(post), 0, 0)] if t < (a + b) / 2 and on else []; img = scene(t, on, [(art('tobias', 'seated', 'grip' if lap else 'down' if t < see else 'right', 'coat'), -70, 0)] + ([] if lap else [(art('people', 'suitcase'), 14, 0)]) + th, era='then', push=p, dim=1 if on else .6)
    if th: img = bloom(img, 330 + g, 118, 13, (240, 100, 36), .34, 4)
    return puff(img, t, 217 + g, 166, 2.2)
def post():   # Part 2's Counter at the post, as it was 68 years ago: nothing scratched into its plate yet but the two marks of this night
    CW = untangle(tall('counter_wide')); C = tall('counter'); old, pose = C.OLD, CW._pose
    try: C.OLD = []; CW._pose = lambda J, **k: pose(J, **{**k, 'marks': 2}); return lift(CW._post())
    finally: C.OLD, CW._pose = old, pose

# ---- the road that only goes here
PER = 672   # the same stop every PER pixels
def loop(paint_, w):   # a seamless strip w pixels wide: whatever is drawn near an edge is drawn again at the other
    L = Layer(w, H + EX); paint_(L, lambda x, f: [f(x + q) for q in (-w, 0, w) if -90 < x + q < w + 90]); return L
@cached
def strip_(i):
    w = (600, 560, 504)[i]; mat = ('fog1', 'fog2', 'fog3')[i]; r = np.random.default_rng(90 + i)
    def go(L, rep):
        if i == 0:
            L.put(L.yy > 186 + 6 * np.sin(L.xx * 2 * np.pi * 9 / w) + 4 * np.sin(L.xx * 2 * np.pi * 23 / w), mat, .45)
            for k in range(44): a = 0, int(r.integers(90, 200)), int(r.integers(30, 56)), int(r.integers(1e6)); rep(int(k * w / 44 + r.integers(-8, 8)), lambda q: conifer(L, q, 226, a[1], a[2], mat, a[3], .33))
        if i == 1:
            for x in range(0, w, 40): a = x + int(r.integers(-9, 9)), int(r.integers(7, 13)), int(r.integers(1e6)), int(r.integers(-9, 9)); rep(a[0], lambda q: trunk(L, q, -PAD, GY - 4, a[1], mat, a[2], .36, -1, a[3]))
            for _ in range(16): a = int(r.integers(0, w)), int(r.integers(60, 150)), int(r.integers(30, 52)), int(r.integers(1e6)); rep(a[0], lambda q: conifer(L, q, 240, a[1], a[2], mat, a[3], .27))
        if i == 2:
            for x in (40, 128, 190, 300, 372, 456): a = x, int(r.integers(13, 20)), int(r.integers(1e6)), int(r.integers(-10, 10)); rep(a[0], lambda q: trunk(L, q, -PAD, GY + 2, a[1], mat, a[2], .34, -1, a[3]))
            for x, y, an in ((40, 84, 30), (190, 52, 148), (300, 40, 28), (456, 66, 150)): rep(x, lambda q: branch(L, q, y, an, 42, 4, mat, x + y, .26, 4))
            L.put(L.yy > 240, mat, .34)
            for x in range(0, w, 12): a = int(r.integers(2, 17)), int(r.integers(12, 25)), int(r.integers(8, 19)); rep(x, lambda q: foliage(L, [(q, GY - a[0], a[1], a[2])], mat, 77 + x, base=.36, amp=.3, dens=.55))
        L.add(L.m > 0, np.clip((L.yy - 105) / 130, 0, 1) * (.26, .2, .1)[i])
    return loop(go, w)
@cached
def road_(): 
    def go(L, rep):
        G = once(ground, False); g = streaks(L.m.shape, 50, 4, 16); k = L.yy >= GY - 3; L.put(k, 'grass', np.clip(.40 + .06 * g, 0, 1))
        q = L.yy >= GY + 8; L.put(q, 'road', np.clip(.60 + .06 * g, 0, 1)); L.rim(q, 0, -1, .2, 0); [L.put(L.rect(x, GY + 8, 1, 7), 'road', .1) for x in range(0, PER, 42)]; q = L.yy >= GY + 15; L.put(q, 'road', np.clip(.40 + .07 * g + .06 * blobs(L.m.shape, 4, 20, 2), 0, 1)); L.put(L.rect(-PAD, GY + 14, PER + 99, 1), 'road', .1)
        for x0 in range(0, PER, 96): L.put(L.poly([(x0, 318), (x0 + 50, 318), (x0 + 46, 324), (x0 - 7, 324)]), 'white', np.clip(.46 + .1 * g, 0, 1))
        tufts(L, -PAD, 122, GY, 'grass', 2, 5, 14, .42); tufts(L, 360, PER + PAD, GY, 'grass', 3, 5, 14, .42); a, b = PAD + 116, PAD + 366; L.m[:, a:b], L.s[:, a:b] = G.m[:, a:b], G.s[:, a:b]
    return loop(go, PER)
@cached
def near_():
    def go(L, rep):
        for x, w, s_ in ((560, 34, 6), (640, 20, 7), (1000, 26, 5)): rep(x, lambda q: trunk(L, q, -PAD, H + EX + PAD, w, 'near', s_, .42, 1, 5))
        tufts(L, -PAD, 1100 + PAD, 322, 'near', 14, 8, 34, .4)
    return loop(go, 1100)
def strip_view(L, x, per, cam):   # the part of a looping strip that is on screen when the camera has moved x pixels
    o = Layer.__new__(Layer); cols = (np.arange(-PAD, W + PAD) + x) % per + PAD; rows = slice(cam, cam + H + 2 * PAD)
    for a in 'mse': setattr(o, a, getattr(L, a)[rows][:, cols])
    return o
@cached
def stop_all(): return merge2(once(shelter, 'then'), once(bench), once(pole), once(shade))
def merge2(*Ls):
    o = BIG()
    for L in Ls: k = L.m > 0; o.m[k], o.s[k], o.e[k] = L.m[k], L.s[k], L.e[k]
    return o
def dash(t, T):   # how far he has run after t seconds: starts, runs, runs out of breath; always exactly to the same bench
    g = lambda u: (u * u / .2 if u < .1 else u - .05) - (max(0, u - .8) ** 2 / .4); q = min(1, t / (T - .7)); return 2 * PER * g(q) / g(1.)
def c6_run(t, T, c):
    cam = 34; S_ = dash(t, T); x = int(S_ // 3) * 3; v = dash(min(T, t + .05), T) - S_; P = []; P.append((once(sky, 'cloud'), 0, 0, 1)); extra = 0; fl = flame(t); li = .30; near = .30; LX = []
    for n in range(3):
        lx = 248 + n * PER - x
        if -260 < lx < W + 260: LX.append(lx); q = lamp(lx + swing(t), LAMP[1] - cam + 40, 165, fl, 1, 1.05); k = lamp(lx, GY + 10 - cam, 130, .62 * fl, 1.25, .5); li = li + q * 1.25 + k * 1.2; near = near + q * .8 + k * 1.7
    for i, k in enumerate((.2, .45, .75)): P.append((strip_view(once(strip_, i), int(x * k), (600, 560, 504)[i], cam), 0, 0, .86 if i < 2 else .66 + .35 * (li - .3)))
    P.append((strip_view(once(road_), x, PER, cam), 0, 0, near))
    for lx in LX: P += [(place(once(stop_all), lx - 248, -cam), 0, 0, li), (place(once(bulb, 1), lx - 248, -cam), 0, 0, 1), (place(art('people', 'suitcase'), lx - 248 - 14, -cam), 0, 0, li)]
    sx = 300 + round(-46 * np.sin(np.pi * S_ / (2 * PER))); rest = t > T - .75
    man = art('tobias', 'standing', 'down', 'coat') if rest else step_art('run', (x // 3) % 32, 'coat'); P.append((place(man, sx - 240, 13 - cam), 0, 0, near * .9 + .06))
    img = compose(P, mirror=(GY + 15 - cam, H, once(wetmask)[cam:cam + H], .6))
    for lx in LX: img = bloom(img, lx, LAMP[1] - cam - 2, 46, a=.34 * fl); img = bloom(img, lx, LAMP[1] - cam - 1, 12, (255, 240, 190), .6 * fl, 3)
    return over(puff(img, t, sx + 14 * (1 if rest else -1), 150 - cam, 1.7, 1 if rest else -1, .5), [(strip_view(once(near_), int(x * 1.5) + 40, 1100, cam), 0, 0, .9)])

# ---- twenty-four thousand nights
def car(kind): return once(_car, kind)
def _car(kind):   # side view, driving to the right, tyres on y 268, middle x 240. 0 = round fifties, 1 = long seventies, 2 = small modern
    L = Layer(); g = 268; body, roof, mat, wins, wh = [([(140, 250), (143, 232), (166, 222), (190, 218), (290, 218), (322, 224), (338, 236), (341, 252), (336, 260), (146, 260)], [(182, 222), (196, 202), (216, 194), (254, 194), (274, 204), (288, 222)], 'plum', [(200, 220, 232), (236, 272, 238)], (176, 304)),
        ([(128, 246), (130, 228), (150, 224), (330, 226), (352, 232), (354, 252), (346, 258), (132, 258)], [(170, 226), (190, 204), (202, 200), (262, 200), (272, 204), (296, 226)], 'wood', [(194, 232), (236, 282)], (166, 314)), ([(150, 250), (152, 230), (162, 220), (282, 220), (318, 226), (332, 238), (332, 254), (326, 260), (156, 260)], [(158, 224), (170, 202), (184, 194), (246, 194), (262, 200), (292, 224)], 'metal', [(176, 220), (225, 280)], (182, 302))][kind]
    L.put(L.rect(146, 262, 190, 6), 'void', .3); R_ = shape_(L, roof); B = shape_(L, body) if kind != 1 else L.poly(body); L.put(grow(R_ | B), 'void', .4); L.put(R_, mat, .52); L.put(R_ & ~sh(R_, 0, 2), mat, .74); in_ = shape_(L, [(x + (230 - x) * .13, y + 4) for x, y in roof]) & (L.yy < 221); L.put(in_, 'glow', np.where(L.yy < 208, .30, .20), .26); L.put(L.rect(232, 190, 4, 40) & R_, mat, .5)
    for x in ((214, 254), (216, 252), (210, 250))[kind][1:]: k = (L.ell(x, 211, 6, 7) | L.ell(x, 226, 12, 10)) & in_; L.put(k, 'void', .4)
    L.put(B, mat, np.clip(.56 - .010 * (L.yy - 232), 0, 1)); L.put(B & ~sh(B, 0, 1), mat, .84); L.put(B & (np.abs(L.yy - 238) < 1), 'metal' if kind < 2 else mat, .74 if kind < 2 else .3); L.put(B & (L.xx == 234), 'void', .4); L.put(L.rect(222, 234, 7, 2), 'metal', .7)
    x0, x1 = np.where(B.any(0))[0][[0, -1]] - PAD; L.put(L.ell(x1 - 6, 238, 4, 5) if kind == 0 else L.rect(x1 - 5, 234, 5, 6), 'glow', .95, .95); L.put(L.rect(x0 + 1, 234, 4, 7), 'eye', .55, .6); L.put(L.rect(x0 - 2, 254, 12, 4) | L.rect(x1 - 10, 254, 13, 4), 'metal', .66 if kind < 2 else .3)
    for x in wh: L.put(L.ell(x, 256, 13, 13), 'void', .4); L.put(L.ell(x, 257, 11, 11), 'road', .30); L.put(L.ell(x, 257, 6, 6), 'metal', .60); L.put(L.ell(x, 257, 3, 3), 'metal', .36)
    return L
def shape_(L, P): return L.poly(crv(P))
def litter(): return lift(untangle(tall('counter_wide'))._litter('back'))
@cached
def flowers():   # spring in the grass
    L = Layer(); r = np.random.default_rng(6)
    for _ in range(90):
        x = int(r.integers(-10, W + 10))
        if 122 < x < 358 and r.random() < .8: continue
        y = int(r.integers(240, 257)); m, v = [('white', .85), ('glow', .55), ('plum', .85)][r.integers(3)]; L.put(L.rect(x, y, 2, 1) | L.rect(x, y - 1, 1, 1), m, v)
    return L
YEARS = [dict(age='coat', wear=0, weather='', leaves=1), dict(age='coat', wear=0, weather='snow', snow=True, car=0), dict(age='coat', wear=.08, light='spring', weather='', bloom_=1), dict(age='mid', wear=.13, light='summer', weather='', car=1), dict(age='long', wear=.18, weather='rain', leaves=1), dict(age='long', wear=.22, weather='snow', snow=True, car=2)]
def new_board(wear): return once(board, 0, wear)
def year(n, t, u, L_):   # n-th season, u = seconds since it began, L_ = its length
    Y = YEARS[n]; k = {a: Y[a] for a in ('weather', 'light', 'snow') if a in Y}; sit = lambda a: (art('tobias', 'seated', 'still' if a == 'long' else 'down' if n == 1 else 'still', a), 0, 0); f = u / L_; bef, ex = [], None
    if 'car' in Y: q = (f + .05) / .95; x = -470 + 960 * q; bef = [(car(Y['car']), x, 0)]; ex = beam(x + 240 + 88, 224, 1, 300, .55)
    bh = [(once(litter), 0, 0)] if 'leaves' in Y else [(once(flowers), 0, 0)] if 'bloom_' in Y else []; go = lambda a: scene(t, 1, [sit(a)] + ([(art('people', 'suitcase'), 72, 0)] if a == 'coat' else []), bef, behind=bh, rule=new_board(Y['wear']), era='then' if n < 2 else 'now', extra=ex, cam=14, **k)
    img = go('long') if Y['age'] == 'long' else go('coat')
    if Y['age'] == 'mid': z = float(ease((f - .15) / .75)); img = dissolve(img, go('long'), z) if z > 0 else img
    return leaffall(img, t, 22, 5 + n) if 'leaves' in Y else img
def c7_seasons(t, T, c):
    n = len(YEARS); L_ = T / n; i = min(n - 1, int(t / L_)); u = t - i * L_; img = year(i, t, u, L_); fa = .22 * L_
    return dissolve(img, year(i + 1, t, u - L_ + 0., L_), float(ease((u - L_ + fa) / fa))) if i < n - 1 and u > L_ - fa else img

# ---- night forty-one
@cached
def rime():   # frost: a pale edge on everything that faces the sky
    L = BIG(); 
    for q, a in ((once(shelter), .5), (once(bench), .62), (once(pole), .5)): k = q.m > 0; top = k & ~sh(k, 0, 1) & (blobs(k.shape, 3, 4, 2) > -.5); L.put(top, 'white', a); m = k & (L.yy > 180) & (blobs(k.shape, 13, 9, 2) > .5) & (q.m == MATS['wood']); L.add(m, 0)
    b = once(bench); top = (b.m > 0) & (blobs(b.m.shape, 23, 7, 2) > .25) & (streaks(b.m.shape, 5, 2, 7) >= 0); L.put(top, 'white', np.clip(b.s * .6 + .12, 0, 1)); k = (L.yy < 62); L.m[k] = 0; return L
def openbook():   # the notebook on his knee, small
    L = Layer(); x, y = 205, 214; k = L.poly([(x - 12, y - 2), (x, y + 2), (x + 12, y - 2), (x + 13, y + 7), (x, y + 11), (x - 13, y + 7)]); L.put(grow(k) & ~k, 'void', .3); L.put(k, 'wood', .55); k = L.poly([(x - 11, y - 3), (x, y + 1), (x + 11, y - 3), (x + 11, y + 5), (x, y + 9), (x - 11, y + 5)]); L.put(k, 'paper', np.where(L.xx < x, .70, .82)); L.put(L.rect(x, y + 1, 1, 8), 'paper', .4)
    for sd in (-1, 1): [L.put(L.line([(x + sd * 2, y + 2 + j * 2), (x + sd * 9, y - 1 + j * 2)], 1) & k, 'paper', .5) for j in range(3)]; L.put(L.ell(x + sd * 12, y + 4, 2.4, 2.6), 'skin', .62)
    return L
def c10_night(t, T, c):
    p = drift(t, T, -.4, .4); g = shift(p); turn = float(ease((t - .45 * T) / .8)) * float(ease((.92 * T - t) / .8)); w = 'look' if .5 * T < t < .62 * T else 'calm'
    img = scene(t, 1, me(w) + [(once(openbook), 0, 0)] + thing(turn * .83, br=round(.5 + .5 * np.sin(t * 1.3))), snow=True, push=p, behind=[(once(rime), 0, 0)]); img = sparkle(img, t, g); return puff(img, t, 209 + g, 166)
def sparkle(img, t, g):   # the frosted marks of the bench wink one after the other
    img = img.copy(); r = np.random.default_rng(9)
    for i in range(26):
        x, y, p, v = r.integers(170, 322), r.choice([186, 196, 215]), r.uniform(0, 6.28), r.uniform(.5, 1.); a = max(0, np.sin(t * v + p)) ** 10
        if a > .2 and not (185 < x < 226): _px(img, [x + g], [y], (255, 250, 230), a); a > .8 and _px(img, [x + g - 1, x + g + 1], [y, y], (200, 210, 214), .5)
    return img

# ---- alone, and counting
def small_thing(turn, tilt): return once(_small_thing, round(turn * 4) / 4, round(tilt))
def _small_thing(turn, tilt):   # the Counter at half size on the small bench, painted at that size: knees together, hands in its lap
    CW = untangle(tall('counter_wide')); SIT = __import__('counter_w').SIT; z = .5; f = lambda x, y: (150 + (x - 135) * z, 200 + (y - 364) * z); L = TALL(); L = CW.Layer(); J = [f(*p) for p in SIT]; CW.body(L, J, s=z, lap=1., hands='thin', toes=False); x, y = J[3]
    Z = CW.Layer(); X0 = round(x); CW.head(Z, X0, y - (2 if tilt else 0), hw=9, hh=12, turn=turn, tilt=tilt, marks=2, lit=.80, roof=0)
    for a in 'mse': setattr(Z, a, getattr(Z, a)[:, np.clip(2 * (X0 + PAD) - np.arange(Z.m.shape[1]), 0, Z.m.shape[1] - 1)])   # mirrored: turn 1 looks to the right, where the bus comes from
    k = Z.m > 0
    for a in 'mse': getattr(L, a)[k] = getattr(Z, a)[k]
    return lift(L, 0, 0)
@cached
def dark_trunks():   # we stand behind these
    L = Layer()
    for x, w, s_, ln in ((-2, 60, 1, 6), (76, 26, 2, -5), (404, 34, 3, 6), (476, 54, 4, -8)): trunk(L, x, -PAD, H + PAD, w, 'near', 500 + s_, .40, 1 if x < 240 else -1, ln, roots=False)
    branch(L, 76, 60, 20, 60, 6, 'near', 5, .36, 3); branch(L, 404, 30, 160, 70, 6, 'near', 8, .36, 3); foliage(L, [(x, 276 - int(8 * np.sin(x / 40.)), 30, 22) for x in range(-20, W + 30, 22)], 'near', 9, base=.32, amp=.3, dens=.5); foliage(L, [(20, -6, 60, 22), (452, -4, 54, 24), (120, -14, 40, 16)], 'near', 10, base=.34, amp=.3, dens=.5); return L
@cached
def clearing():   # the far side: road, stop, more woods
    L = Layer(); r = np.random.default_rng(21); L.put(L.m == 0, 'sky', np.clip(.20 + .0022 * L.yy + .10 * blobs(L.m.shape, 3, 50, 3), 0, 1)); L.put(L.yy > 160, 'fog1', .4)
    for d, mat in enumerate(('fog1', 'fog2')):
        for i in range((30, 26)[d]): x = -20 + i * (17.6, 20.4)[d] + r.integers(-7, 7); h = int(r.integers(90, 190)); conifer(L, x, (178, 190)[d], h, h * .3, mat, int(r.integers(1e6)), (.32, .27)[d])
    L.add(L.m > 0, np.clip((L.yy - 90) / 110, 0, 1) * .14); g = streaks(L.m.shape, 50, 4, 16); L.put(L.yy >= 192, 'grass', np.clip(.38 + .07 * g, 0, 1)); tufts(L, -PAD, W + PAD, 197, 'grass', 5, 3, 8, .42); L.put(L.yy >= 205, 'road', np.clip(.46 + .08 * g - .002 * (L.yy - 205), 0, 1)); L.put(L.rect(-PAD, 205, W + 2 * PAD, 1), 'road', .7)
    [L.put(L.poly([(x, 220), (x + 30, 220), (x + 27, 223), (x - 4, 223)]), 'white', .46) for x in range(-20, W, 62)]; L.put(L.yy >= 240, 'fog3', np.clip(.26 + .06 * g, 0, 1)); tufts(L, -PAD, W + PAD, 243, 'fog3', 7, 5, 13, .34); return L
def c10_count(t, T, c):   # she counts to a hundred; the head comes up, looks up the road to the right; nobody; it goes down again
    a = c.off(71) + .5; b = c.on(72) - 1.2; u = float(ease((t - a) / .9)) * (1 - float(ease((t - b) / 1.4))); far = float(ease((t - a - .3 * (b - a)) / 1.2)); turn = u * (.6 + .4 * far); p = round(8 * drift(t, T, -.5, .5))
    cx = 250; z = .5; lx, ly = cx + 4 + swing(t) * .5 + p, 200 - 79; fl = flame(t) * .95; pool = lamp(lx, ly + 20, 84, fl, 1, 1.05) + lamp(lx, 206, 80, .6 * fl, 1.5, .5)
    nod = 0 if u > .5 else 1; img = compose([(once(clearing), p, 0, .62 + .9 * pool), (mini(z, cx, 200, 'now'), p, 0, .28 + 1.2 * pool), (place(small_thing(turn, 0), p + 105 + 2, nod), 0, 0, .30 + .62 * pool)], mirror=(212, 240, np.ones((H, W)), .5))
    img = bloom(img, lx, ly, 30, a=.4 * fl); img = bloom(img, lx, ly, 8, (255, 240, 190), .6, 3); img = fog(img, t, .55, 150); return over(img, [(once(dark_trunks), round(-1.4 * p), 0, .84 + .06 * np.sin(t * .8))])

# ---- three of them
@cached
def doorframe():   # we look out of the open bus: folded door leaves at both sides, the top step in front
    L = Layer(); g = streaks(L.m.shape, 14, 8, 40, axis=0)
    for sd in (0, 1):
        F = lambda x, w, y=-PAD, h=H + 2 * PAD: L.rect(x if sd == 0 else W - x - w, y, w, h); L.put(F(-PAD, 60), 'red', np.clip(.44 + .05 * g, 0, 1))
        for x, w in ((2, 9), (18, 9)): k = F(x, w, 26, 132); L.put(grow(grow(k)) & ~k, 'void', .4); L.put(k, 'glow', np.clip(.40 - .0016 * (L.yy - 26), .1, 1), .22); L.add(k & (((L.xx * 2 + L.yy) // 9).astype(int) % 7 == 0), .10); q = F(x, w, 172, 66); L.rim(q, 1 - 2 * sd, 1, .12, -.18)
        for x, w, m, v in ((14, 1, 'void', .4), (15, 1, 'metal', .62), (30, 1, 'void', .4), (31, 3, 'coat', .5), (34, 1, 'metal', .74), (35, 1, 'void', .4)): L.put(F(x, w), m, v)
        [L.put(F(24, 2, y, 2), 'metal', .8) for y in (14, 164, 246)]
    L.put(L.rect(-PAD, -PAD, W + 2 * PAD, PAD + 6), 'red', .34); L.put(L.rect(-PAD, 6, W + 2 * PAD, 1), 'metal', .7); L.put(L.rect(-PAD, 7, W + 2 * PAD, 1), 'void', .4)
    k = L.line([(40, 60), (40, 200), (34, 232)], 4); L.put(grow(k) & ~k, 'void', .4); L.put(k, 'glow', .52); L.rim(k, 1, 0, .24, -.2); return L   # the grab rail
def c11_three(t, T, c):
    f = float(ease(t / (.28 * T))); p = drift(t, T, -.25, .25); g = shift(p); warm = f * (.26 * np.clip((YY - 60) / 190, 0, 1) * np.clip(1.25 - np.abs(XX - 285) / 190, 0, 1) * (1 + .03 * np.sin(t * 7)))
    tl = float(ease((t - .25 * T) / .9)); look = 'alone'; br = round(.5 + .5 * np.sin(t * 1.6)); b, h = art('counter_w', 'seated', round(tl * 5) / 6, 2, round(-7 * tl), True)
    img = scene(t, 1, [(b, 8, 0), (h, 8, br), (tall_art('standing_wide', look), 7, 0, .86), (once(newcomer_stand), 72, 0, 1.45)], snow=True, weather='snow', push=p, extra=warm); w = np.floor(np.clip((YY - 150) / 120, 0, 1) * np.clip(1.2 - np.abs(XX - 240) / 200, 0, 1) * f * 5 + BAYER * .9) / 5 * .13
    img = np.clip(img + np.array((255, 190, 96)) * w[..., None], 0, 255).astype(np.uint8); img = puff(img, t, 242 + g, 146, 2.9); return over(img, [(once(doorframe), 0, 0, .55 + .3 * f)])

if __name__ == '__main__':
    import time; O = '/tmp/claude-0/s/391580751063/scratchpad/long/stop/'
    a = time.time(); i = scene(0., parts=[(lift(wren.seated('calm')), 0, 0), (lift(wren.bag()), 0, 0)], weather='snow', snow=True); print('build', time.time() - a)
    a = time.time(); [scene(j / 30, weather='snow', snow=True) for j in range(10)]; print('frame', (time.time() - a) / 10)
    k = [i, scene(1., era='then', weather='rain'), scene(1., light='grey'), scene(1., light='dawn'), scene(1., light='summer', weather='fog'), scene(2., snow=True), CLOSE(1., 1.), scene(1., cam=60, hole='full', rule=62)]
    Image.fromarray(np.vstack([np.hstack(k[j:j + 2]) for j in range(0, 8, 2)])).save(O + 'base.png')
