# Bus 13 from outside, 68 years apart. era 'then': polished red and cream, warm light, Tobias at the wheel. era 'dead': the Shorts' bus, a hat in every window, nobody driving.
#   outside(era, door, riders)  the side on its OWN canvas (482x222): x 0 = nose (it drives LEFT), y 0 = 11 px above the roof, TYRE = where the tyres stand. Without wheels.
#   side(era, nx, base, ...)    -> screen Layer, body + turning wheels, ready for compose() or stop.scene(before=[(side(...), 0, 0)])
#   front(era, size, cx, base)  -> screen Layer, the bus from the front, size = its width in pixels (24..220); LAMPS(size, cx, base) = the two headlights
#   small(era, nx, base, roll)  -> screen Layer, the side view painted at 0.46 of the size, for wide landscapes
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from engine.wpx import *
from functools import lru_cache
def _short():   # the Shorts' bus.py has the same name as this file: load it with this folder out of the way
    me = sys.modules.pop('bus', None); keep = sys.path[:]; sys.path[:] = [p for p in keep if os.path.abspath(p or '.') != D]
    try: return tall('bus')
    finally: sys.path[:] = keep; sys.modules.pop('bus', None); sys.modules.update({'bus': me} if me else {})
B = _short()
import engine.wpx as _w; sys.modules.setdefault('engine.px', _w._TALL['engine.px'])   # the Shorts' disk cache holds engine.px Layers: without this name they cannot be read back
def __getattr__(n): return getattr(B, n)   # so tall('bus') from another module, which finds this file, still has bus_layer and the rest
rr, rust = B.rr, B.rust
Y0 = 182; BL, TYRE, WHEELS, DOOR, WINS = B.BL, B.TYRE - Y0, B.WHEELS, B.DOOR, B.WINS   # door 40..82, windows 96 + 50 i, 44 wide
EMPTY = 3                                              # the window behind which the one free purple seat is
_c = {}
def got(k, fn):
    if k not in _c: _c[k] = fn()
    return _c[k]
def stamp(o, L, x, y=0):   # paste a layer of any size on a screen layer, whole pixels, clipped
    x, y = int(round(x)), int(round(y)); h, w = L.m.shape; hh, ww = o.m.shape; a, b, c, d = max(0, x), min(ww, x + w), max(0, y), min(hh, y + h)
    if a < b and c < d:
        q, p = (slice(c, d), slice(a, b)), (slice(c - y, d - y), slice(a - x, b - x)); k = L.m[p] > 0
        for n in 'mse': getattr(o, n)[q][k] = getattr(L, n)[p][k]
    return o
def crop(L, y0, h):   # rows y0 .. y0 + h of a tall canvas as a new small Layer
    o = Layer(w=L.m.shape[1] - 2 * PAD, h=h)
    for n in 'mse': getattr(o, n)[:] = getattr(L, n)[y0:y0 + h + 2 * PAD]
    return o
def S(n): return (n + .5) / 8   # middle of ramp step n
def num(L, t, cx, cy, size, mat, shade, glow=0):   # text centred on (cx, cy)
    im = Image.new('L', (90, 40)); d = ImageDraw.Draw(im); d.fontmode = '1'; d.text((4, 4), t, fill=255, font=fnt(size, True)); a = np.array(im) > 127; y, x = np.where(a); a = a[y.min():y.max() + 1, x.min():x.max() + 1]
    k = np.zeros(L.m.shape, bool); h, w = a.shape; X, Y = int(round(cx - w / 2)) + PAD, int(round(cy - h / 2)) + PAD; k[Y:Y + h, X:X + w] = a; L.put(k, mat, shade, glow); return k

def hat_rider(L, k, x, y, back=0):   # one of the twenty-three: hat, collar, wet shoulders, no face. k = the glass he sits behind
    for q in (rr(L, x - 6, y - 9, 12, 11, 3), rr(L, x - 5, y + 1, 10, 13, 3), L.poly([(x - 15, 292), (x - 13, y + 22), (x - 5, y + 13), (x + 5, y + 13), (x + 13, y + 22), (x + 15, 292)])): L.put(q & k, 'void', .55, .42)
    L.put(L.rect(x - 11, y, 22, 2) & k, 'void', .4, .3); L.put(L.rect(x - 6, y - 2, 12, 2) & k, 'red', .4, .36)
    e = L.line([(x - 4, y + 13), (x - 12, y + 22), (x - 13, 292)], 1) & k; L.put(e, 'plum', .5, .6); L.put((L.line([(x - 5, y - 9), (x + 4, y - 9)], 1) | L.rect(x - 10, y, 20, 1)) & k, 'wood', S(5), .68)                    # lamp light along the wet shoulder
def tobias(L, k):   # the driver in the cab window, in profile to the left: cap, kind face, dark blue uniform, a hand on the wheel
    q = L.poly([(17, 290), (18, 274), (22, 267), (30, 266), (36, 270), (37, 290)]) & k; L.put(q, 'jean', S(2), .32); L.put(L.line([(18, 274), (22, 267), (30, 266)], 1) & k, 'jean', S(4), .5); L.put(L.rect(21, 276, 2, 2) & k, 'glow', S(4), .5)
    q = L.poly([(20, 252), (31, 252), (32, 262), (28, 268), (22, 267), (20, 263), (18, 259)]) & k; L.put(q, 'skin', S(5), .66); L.put(L.rect(28, 256, 4, 8) & k, 'wood', S(3), .4); L.put(L.rect(21, 256, 2, 2) & k, 'void', .4, .2); L.put(L.rect(21, 264, 3, 1) & k, 'skin', S(3), .4); L.put(L.rect(23, 266, 7, 2) & k, 'white', S(6), .72)
    q = L.poly([(19, 251), (20, 246), (25, 243), (32, 245), (33, 252)]) & k; L.put(q, 'jean', S(2), .32); L.put(L.rect(15, 251, 17, 2) & k, 'void', .5, .3); L.put(L.rect(21, 247, 3, 3) & k, 'glow', S(5), .7); L.put(L.line([(20, 246), (25, 243), (32, 245)], 1) & k, 'jean', S(4), .5)
    L.put(L.line([(22, 278), (13, 276)], 3) & k, 'jean', S(3), .4); L.put(L.ell(12, 276, 2, 2) & k, 'skin', S(6), .75)
def cab(L): return L.poly([(17, 236), (25, 228), (35, 228), (35, 288), (8, 288), (10, 262)])

@cached
def outside(era='then', door=0, riders='hats'):   # door 0 shut, 1 half, 2 open; riders 'hats' or None (era 'then' only)
    if era == 'dead':
        L = crop(B.bus_layer(door), 0, 480)
        for i, (x, w) in enumerate(WINS):
            k = rr(L, x, 228, w, 60, 6)
            for j, cx in enumerate((x + 11, x + 33)):
                if (i, j) != (EMPTY, 1): hat_rider(L, k, cx, 246 + (cx + i) % 3)
        low = (L.m == MATS['red']) | (L.m == MATS['white'])                                                            # sixty-eight years of rain: the paint gives up along the seams
        for i, (x, y, rx, ry) in enumerate(((66, 200, 22, 6), (120, 296, 20, 5), (196, 340, 9, 26), (296, 330, 8, 30), (370, 298, 24, 7), (402, 330, 8, 26), (330, 214, 26, 5), (458, 280, 9, 26), (16, 300, 12, 12), (440, 380, 30, 8))): rust(L, low & L.ell(x, y, rx, ry), 60 + 2 * i, .46)
        return crop(L, Y0, 222)
    L = Layer(w=BL + 12, h=480); sp = L.m.shape; R, SK, TY = B.ROOF, B.SKIRT, B.TYRE; g = streaks(sp, 1, 14, 50, keep=.8)
    body = [(0, 344), (-1, 318), (3, 284), (10, 248), (20, 219), (34, 203), (54, 195), (80, R), (424, R), (446, 197), (460, 207), (467, 226), (470, 262), (470, SK - 4), (466, SK), (6, SK), (0, 376)]; b = L.poly(body)
    L.put(L.rect(10, SK - 6, BL - 22, TY - SK + 3), 'void', .5)
    for x in range(150, 340, 38): L.put(L.rect(x, SK, 24, 6), 'metal', .22); L.add(L.rect(x, SK, 24, 1), .1)
    # cream above, red below, each with one long clean reflection
    L.put(b, 'white', np.clip(.90 - .0022 * (L.yy - 214) + .02 * g, 0, .86)); L.add(b & L.rect(0, 288, 480, 3), .08)
    low = b & (L.yy > 300) & ~L.poly([(-9, 290), (60, 290), (56, 306), (40, 322), (18, 336), (-9, 342)]); v = np.where(L.yy < 308, S(5), np.where(L.yy < 312, S(6), np.where(L.yy < 340, S(5), np.where(L.yy < 366, S(4), S(3)))))
    L.put(low, 'red', v); L.add(low & (np.abs(L.yy - 340) < 2) & (g > .4), -.1); L.add(low & (np.abs(L.yy - 366) < 2) & (g < -.4), .1)
    q = low & (np.abs((L.xx - 60) % 150 - (L.yy - 300) * .5 - 30) < 5) & (L.yy > 314) & (L.yy < 338); L.s[q] = S(6)                          # sky glints that lean over the paint
    top = b & (L.yy < 217); L.put(top, 'red', np.where(L.yy < 197, S(5), np.where(L.yy < 202, S(6), np.where(L.yy < 210, S(5), S(4)))))
    for x in range(64, 460, 50): L.add(top & L.rect(x, R, 1, 24), -.12)
    k = L.rect(24, 217, 446, 3) & b; L.put(k, 'metal', S(6)); L.s[k & (L.yy == 217)] = S(7); L.s[k & (L.yy == 219)] = S(3)
    for x in (88, 146, 246, 344, 402, 442): L.add(low & L.rect(x, 306, 1, 78), -.14)
    for x in range(92, 466, 10): L.add(L.rect(x, 293, 1, 1), -.12)
    k = L.line([(468, 300), (60, 300), (50, 310), (36, 324), (18, 336), (-1, 342)], 4) & b; L.put(k, 'metal', S(6)); L.s[k & ~sh(k, 0, 1)] = S(7); L.s[k & ~sh(k, 0, -1)] = S(3)     # chrome belt, swooping over the nose
    k = (L.rect(152, 350, 186, 3) | L.rect(410, 350, 60, 3)) & b; L.put(k, 'metal', S(6)); L.s[k & (L.yy == 352)] = S(3)
    # windows: clean glass, warm lamps, little tied curtains
    for i, (x, w) in enumerate(WINS + [(9, 26)]):
        c = i == 7; y, h = 228, 60; k = cab(L) if c else rr(L, x, y, w, h, 6); o = k | sh(k, 1, 0) | sh(k, -1, 0) | sh(k, 0, 1) | sh(k, 0, -1); oo = o | sh(o, 1, 0) | sh(o, -1, 0) | sh(o, 0, 1) | sh(o, 0, -1)
        L.put(oo, 'metal', S(5)); L.s[oo & ~sh(oo, 0, 1)] = S(7); L.s[oo & ~sh(oo, 0, -1)] = S(3); L.put(o, 'void', .4)
        v = np.where(L.yy < y + 26, S(5), np.where(L.yy < y + 44, S(4), S(3))); L.put(k, 'glow', v, v); q = k & (L.yy < y + 7); L.put(q, 'paper', S(6), .8); L.put(k & (L.yy == y + 7), 'wood', .5, .4)
        if not c:
            far = k & rr(L, x + 11, y + 14, 22, 22, 3); L.put(far, 'fog3', S(4), .5); L.put(far & ~sh(far, 0, 1), 'fog3', S(1), .2)
            for a in (x + 1, x + w - 6): q = k & L.rect(a, y + 8, 5, 34); L.put(q, 'paper', S(6), np.where((L.xx - a) % 2 > 0, .80, .92)); L.put(k & L.rect(a, y + 28, 5, 2), 'red', S(5), .66)
            q = k & rr(L, x + 15, y + 2, 14, 4, 2); L.put(q, 'glow', S(7), .97)
            for sx in (2, 24):
                q = k & rr(L, x + sx, y + 38, 18, 30, 5); L.put(q, 'plum', S(5), .60); L.put(q & ~sh(q, 0, 2), 'plum', S(6), .78); L.put(q & L.rect(x + sx + 8, y + 42, 1, 24), 'plum', S(4), .5)
            if riders == 'hats':
                for j, cx in enumerate((x + 11, x + 33)):
                    if (i, j) != (EMPTY, 1): hat_rider(L, k, cx, 246 + (cx + i) % 3)
            q = k & ((L.xx - x) + (L.yy - y) * .6 > 32) & ((L.xx - x) + (L.yy - y) * .6 < 37); L.e[q] = np.clip(L.e[q] + .12, 0, 1); q = sh(q, -7, 0) & k & (L.xx - x + (L.yy - y) * .6 < 28); L.e[q] = np.clip(L.e[q] + .10, 0, 1)
            L.put(L.rect(x, y + 11, w, 1), 'metal', S(5))
        else: L.put(k & L.line([(9, 281), (15, 268)], 2), 'void', .5, .3); L.put(k & rr(L, 29, 262, 9, 40, 3), 'plum', S(4), .5); tobias(L, k)
    num(L, 'COUNTY', 238, 330, 16, 'glow', S(5)); k = L.m == MATS['glow']; k &= L.rect(196, 318, 90, 24); L.put(sh(k, 1, 1) & ~k & low, 'red', S(2)); num(L, '13', 318, 330, 24, 'white', S(6)); k = (L.m == MATS['white']) & L.rect(300, 314, 36, 30); L.put(sh(k, 1, 1) & ~k & low, 'red', S(2))
    q = L.rect(408, 314, 28, 26); L.rim(q, -1, -1, .12, -.2)
    for a in range(318, 338, 4): L.s[L.rect(411, a, 22, 1)] = S(2); L.s[L.rect(411, a + 1, 22, 1)] = S(6)
    q = L.ell(268, 362, 5, 5); L.put(q, 'metal', S(5)); L.rim(q, -1, -1); L.put(L.rect(266, 362, 5, 1), 'metal', .2)
    for x in (92, 236, 392): L.put(rr(L, x, 344, 6, 4, 1), 'eye', S(5), .6)
    q = rr(L, 38, 201, 46, 20, 3); L.put(q, 'metal', S(6)); L.rim(q, 0, -1); q = L.rect(41, 204, 40, 14); L.put(q, 'void', .5); num(L, '13', 61, 211, 16, 'glow', S(6), .86)
    for x in WHEELS:   # arches with a chrome lip
        u = (L.yy < SK + 1) & (L.xx > 0); q = L.ell(x, 375, 33, 33) & u; L.put(q, 'metal', S(6)); L.s[q & ~sh(q, 0, 2)] = S(7); L.put(L.ell(x, 376, 30, 31) & u, 'void', .35)
    q = L.ell(8, 354, 9, 10); L.put(q, 'metal', S(6)); L.rim(q, -1, -1, .25, -.4); L.put(L.ell(5, 354, 6, 7), 'glow', S(7), .97); L.put(L.ell(13, 337, 3, 3), 'glow', S(5), .7)
    for a, e in ((-7, 60), (430, BL + 5)): q = rr(L, a, 370, e - a, 9, 4); L.put(q, 'metal', S(5)); L.s[q & (L.yy < 373)] = S(7); L.s[q & (L.yy > 375)] = S(3); L.s[q & (L.yy == 375)] = S(4)
    L.put(L.line([(14, 238), (3, 232)], 2), 'metal', S(5)); q = rr(L, -6, 230, 7, 17, 2); L.put(q, 'metal', S(5)); L.rim(q, -1, -1)
    for x in (46, 66, 426, 444): L.put(rr(L, x, 190, 6, 4, 1), 'eye' if x > 200 else 'glow', S(5), .7)
    for y in (314, 326): L.put(L.ell(465, y, 4, 5), 'metal', S(6)); L.put(L.ell(465, y, 3, 4), 'eye', S(4), .56)
    L.put(L.rect(130, 190, 60, 3) | L.rect(280, 190, 60, 3), 'metal', S(5)); L.s[L.rect(130, 190, 60, 1) | L.rect(280, 190, 60, 1)] = S(7)
    a, e = DOOR; w = e - a; q = L.rect(a - 2, 224, w + 4, SK - 224); L.put(q, 'metal', S(5)); L.rim(q, -1, -1, .2, -.3)     # the door
    q = L.rect(a, 226, w, 154); v = np.where(L.yy < 252, S(6), np.where(L.yy < 300, S(5), S(4))); L.put(q, 'glow', v, v); L.put(L.rect(a, 226, w, 5), 'paper', S(6), .85); far = rr(L, a + 5, 240, 20, 38, 2); L.put(far, 'fog3', S(4), .5)
    s = rr(L, a + 5, 288, 15, 30, 4); L.put(s, 'plum', S(5), .6); L.add(s & ~sh(s, 0, 1), .15); L.put(L.rect(a + 3, 316, 20, 7), 'plum', S(5), .62); L.put(L.rect(a + 10, 323, 5, 24), 'metal', .3, .3); L.put(L.rect(a + 28, 231, 2, 118), 'metal', S(7), .85)
    for j, y in enumerate((346, 358, 370)): L.put(L.rect(a + 2, y, w - 4, 12), 'wood', S(4) - .07 * j, .56 - .07 * j); L.put(L.rect(a + 1, y, w - 2, 2), 'metal', S(7), .82)
    lw = (21, 12, 5)[door]
    for x in (a, e - lw):
        q = L.rect(x, 226, lw, 154); gl = L.rect(x + 3, 231, lw - 6, 92) if lw > 8 else q & False; f = q & ~gl; L.put(f, 'red', S(5)); L.add(q & ~sh(q, 1, 0), .13); L.add(q & ~sh(q, -1, 0), -.26)
        if lw > 8: L.put(L.rect(x + 3, 328, lw - 6, 2), 'metal', S(7)); L.add(L.rect(x + 3, 336, lw - 6, 36), -.12)
    L.put(L.rect(a + 2, 379, w - 4, 3), 'metal', S(6), .5); L.put(rr(L, e + 4, 262, 3, 50, 1), 'metal', S(7))
    k = b & ~sh(b, 0, 1) & (L.yy < 230); L.s[k] = S(7)
    return crop(outline(L), Y0, 222)

@cached
def wheel(era, i):   # one of 24 positions
    if era == 'dead': return crop(B.wheel(i), 0, 56)
    L = Layer(w=56, h=56); c = 28; r = np.hypot(L.xx - c, L.yy - c); an = np.arctan2(L.yy - c, L.xx - c); a0 = -i * np.pi / 12; up_ = c - L.yy
    L.put(r <= 23, 'road', np.clip(.30 + .012 * up_, 0, 1)); L.add((r > 21) & (r <= 23) & (np.sin((an - a0) * 24) > .2), -.15)
    L.put((r > 13.5) & (r <= 18), 'white', np.where(up_ > -4, S(6), S(5))); k = r <= 13.5; L.put(k, 'red', np.clip(.58 + .014 * up_, 0, 1)); L.s[(r > 12.5) & k] = S(2)                       # whitewall tyre, red rim, chrome cap
    for j in range(8): a = a0 + j * np.pi / 4; L.put(L.ell(c + 9.6 * np.cos(a), c + 9.6 * np.sin(a), 1.6, 1.6), 'void', .4)
    k = r <= 6.5; L.put(k, 'metal', np.clip(.72 + .035 * up_ - .02 * (L.xx - c), 0, .99)); L.s[(r > 5.5) & k] = S(3); L.put(L.ell(c - 2, c - 3, 1.6, 1.2), 'glow', S(6))
    L.put(L.rect(round(c + 11 * np.cos(a0 + .4)), round(c + 11 * np.sin(a0 + .4)), 2, 2), 'metal', S(6))          # the valve shows the turning
    return outline(L)
def side(era, nx, base=268, door=0, riders='hats', dip=0, roll=None, below=84):   # nose at screen x nx, tyres on row base; roll = pixels driven (default: from nx); below = rows under the screen, for stop.scene(cam=)
    p = int((-nx if roll is None else roll) / 23 * 12 / np.pi) % 24; nx = int(round(nx)); y = int(base) - TYRE; o = got('tall', lambda: Layer(W, H + below)).copy()
    stamp(o, got(('o', era, door, riders), lambda: outside(era, door, riders)), nx, y + dip); w = got(('w', era, p), lambda: wheel(era, p))
    for x in WHEELS: stamp(o, w, nx + x - 28, int(base) - 51)
    return o

# ---- from the front. Every size is PAINTED at that size, from the same drawing
def LAMPS(size, cx=240, base=262): u = size / 190; return [(round(cx + s * 64 * u), round(base - 56 * u)) for s in (-1, 1)]
def front(era='then', size=190, cx=240, base=262, wheel_turn=0): return stamp(got('blank', Layer).copy(), _front(era, int(size), int(wheel_turn)), cx - _mid(size)[0], base - _mid(size)[1])
def _mid(size): u = size / 190; return int(114 * u) + 8, int(212 * u) + 8   # middle and ground line on its own small canvas
@lru_cache(24)
def _front(era, size, turn=0):
    u = size / 190; cx, by = _mid(size); L = Layer(w=2 * cx, h=by + 8); dead = era == 'dead'; fine = size > 70; sp = L.m.shape; st = blobs(sp, 3, max(3, int(20 * u)), 2)
    X = lambda x: cx + x * u; Y = lambda y: by - y * u; P = lambda pts: L.poly([(X(x), Y(y)) for x, y in pts]); sym = lambda pts: P(pts + [(-x, y) for x, y in pts[::-1]]); box = lambda x, y, w, h, r=0: rr(L, round(X(x)), round(Y(y)), max(1, round(w * u)), max(1, round(h * u)), r * u); E = lambda x, y, a, b: L.ell(X(x), Y(y), max(1, a * u), max(1, b * u)); yy = (by - L.yy) / u; xx = (L.xx - cx) / u
    R = lambda n: S(n - 1) if dead else S(n)
    for x in (-80, 54): L.put(box(x, 30, 26, 30, 4), 'road', .22); L.put(box(x + 4, 30, 3, 29), 'road', .36)
    L.put(box(-70, 24, 140, 12), 'void', .5)
    b = sym([(86, 14), (90, 40), (90, 108), (84, 158), (74, 190), (52, 203), (24, 207)]); L.put(b, 'white', np.clip((.62 if dead else .84) - .0013 * np.abs(xx) - .0009 * (170 - yy) + .06 * st * dead, 0, 1))
    k = b & (yy > 164); L.put(k, 'red', np.where(yy > 196, R(6), np.where(yy > 180, R(5), R(4))))
    low = sym([(92, 12), (92, 104), (56, 96), (22, 74), (8, 40), (8, 12)]) & b; L.put(low, 'red', np.where(yy > 88, R(6), np.where(yy > 50, R(5), R(4)))); L.add(low & (np.abs(xx) > 80), -.12)
    e = L.line([(X(-92), Y(104)), (X(-56), Y(96)), (X(-22), Y(74)), (X(-8), Y(40)), (X(-8), Y(14))], max(1, round(3 * u))) | L.line([(X(92), Y(104)), (X(56), Y(96)), (X(22), Y(74)), (X(8), Y(40)), (X(8), Y(14))], max(1, round(3 * u))); L.put(e & b, 'metal', R(6)); L.s[e & b & ~sh(e, 0, 1)] = R(7)   # the chrome V
    # windscreen in two panes; behind it the lamps of the aisle, the hats, and at the wheel somebody or nobody
    g = sym([(80, 110), (76, 158), (40, 164), (4, 165)]); o = g | sh(g, 1, 0) | sh(g, -1, 0) | sh(g, 0, 1) | sh(g, 0, -1); o2 = o | sh(o, 1, 0) | sh(o, -1, 0) | sh(o, 0, 1) | sh(o, 0, -1); L.put(o2 if fine else o, 'metal', R(5)); L.put(o, 'void', .4)
    v = np.where(yy > 150, S(5), np.where(yy > 132, S(4), S(3))) * (.88 if dead else 1); L.put(g, 'glow', v, v * (.86 if dead else 1)); L.put(g & (yy > 158), 'paper', S(5), .66)
    for y, r, x0 in ((146, 2.4, 0), (150, 3.6, 0), (155, 5.4, 0)): L.put(g & E(x0, y, r * 2, r), 'glow', S(7), .95)
    a = box(-13, 150, 26, 42); L.put(g & a, 'glow', S(6), .82 if not dead else .66)                                  # the lit aisle
    for i, (x, y, r) in enumerate(((-24, 138, 5), (22, 139, 5), (-38, 134, 7), (60, 133, 7), (-58, 134, 7), (30, 131, 8))):   # rows of hats
        for q in (E(x, y - 6, r * .62, r * .9), P([(x - r * 1.7, 104), (x - r * 1.4, y - r * 1.6), (x, y - r * 1.1), (x + r * 1.4, y - r * 1.6), (x + r * 1.7, 104)]), box(x - r * .75, y + r, r * 1.5, r * 1.1, 1)): L.put(q & g, 'void', .5, .40 - .02 * i)
        L.put(box(x - r * 1.35, y, r * 2.7, 2) & g, 'void', .4, .3)
    if fine:
        q = box(26, 138, 30, 32, 5) & g; L.put(q, 'plum', S(4), .5); L.put(q & ~sh(q, 0, 1), 'plum', S(6), .7)       # the driver's seat
        if not dead:
            L.put(P([(24, 104), (26, 124), (34, 130), (48, 130), (56, 124), (58, 104)]) & g, 'jean', S(2), .3); q = E(41, 139, 8, 10) & g; L.put(q, 'skin', S(5), .66); L.put(q & (xx > 45), 'skin', S(4), .52); L.put(box(39, 131, 4, 6) & g, 'white', S(6), .7)
            for x in (37, 43): L.put(box(x, 141, 2, 2) & g, 'void', .4, .2)
            L.put(box(32, 146, 18, 3) & g, 'void', .5, .3); L.put(P([(32, 146), (31, 153), (41, 157), (51, 153), (50, 146)]) & g, 'jean', S(2), .34); L.put(E(41, 151, 2, 2) & g, 'glow', S(5), .75)
        w = E(41, 112, 16, 13) & ~E(41, 112, 13, 10); L.put(w & g, 'void', .5, .2); t = turn * .5236
        for j in range(3): L.put(L.line([(X(41), Y(112)), (X(41 + 14 * np.cos(t + j * 2.094)), Y(112 + 11 * np.sin(t + j * 2.094)))], max(1, round(2 * u))) & g, 'void', .5, .2)
        if not dead: [L.put(E(x, 118, 3.2, 3), 'skin', S(5), .62) for x in (27, 55)]
    q = g & (np.abs(xx + 46 - (yy - 137) * .5) < 4); L.e[q] = np.clip(L.e[q] + .13, 0, 1); q = g & (np.abs(xx - 62 - (yy - 137) * .5) < 2); L.e[q] = np.clip(L.e[q] + .13, 0, 1)
    L.put(box(-2, 166, 4, 58), 'metal', R(6)); L.put(L.line([(X(-40), Y(110)), (X(-22), Y(140))], 1) | L.line([(X(44), Y(110)), (X(62), Y(140))], 1), 'void', .5)
    if dead and fine: L.put(L.line([(X(-74), Y(150)), (X(-62), Y(140)), (X(-66), Y(130)), (X(-54), Y(122))], 1) | L.line([(X(-62), Y(140)), (X(-50), Y(144))], 1), 'pale', .7, .7)
    # sign, lamps on the roof, grille, headlights, bumper, mirrors
    q = box(-32, 192, 64, 24, 4); L.put(q, 'metal', R(6)); L.rim(q, 0, -1); q = box(-28, 189, 56, 18); L.put(q, 'void', .5)
    if size >= 40: num(L, '13', cx, Y(180), 24 if size > 180 else 16 if size > 100 else 8, 'glow', S(6), .84 if not dead else .74)
    else: L.put(box(-14, 184, 28, 8), 'glow', S(5), .7)
    for x in (-62, -44, 44, 62): L.put(E(x, 200 if abs(x) < 50 else 196, 3, 2.4), 'glow', S(5), .7)
    if fine:
        for y in range(16, 70, 7): w = 4 + (y - 12) * .28; q = box(-w - 6, y + 5, 2 * w + 12, 3) & sym([(8, 12), (8, 40), (22, 72), (1, 72)]); L.put(q, 'metal', R(6)); L.s[q & ~sh(q, 0, 1)] = R(7)
        num(L, 'COUNTY', cx, Y(96), 16 if size > 150 else 8, 'red', S(3)) if size > 100 else 0
    for i, s in enumerate((-1, 1)):
        q = E(s * 64, 56, 17, 17); L.put(q, 'metal', R(5)); L.rim(q, 0, -1, .25, -.3); a = .97 if not (dead and i == 0) else .86; L.put(E(s * 64, 56, 13, 13), 'glow', S(6), a - .1); L.put(E(s * 64, 56, 9, 9), 'glow', S(7), a); L.put(E(s * 64, 82, 5, 4), 'glow', S(5), .7)
        L.put(L.line([(X(s * 86), Y(150)), (X(s * 98), Y(146))], max(1, round(3 * u))), 'metal', R(5)); q = box(s * 101 - 5, 150, 10, 24, 3); L.put(q, 'metal', R(4)); L.rim(q, -s, -1)
    q = box(-94, 32, 188, 13, 5); L.put(q, 'metal', R(5)); L.s[q & (yy > 28)] = R(7); L.s[q & (yy < 22)] = S(2)
    for x in (-34, 28): L.put(box(x, 36, 6, 20, 2), 'metal', R(6))
    if dead:
        k0 = (L.m == MATS['red']) | (L.m == MATS['white']) | (L.m == MATS['metal']); z = max(3, int(11 * u))
        r = blobs(sp, 21, z, 3) + .3 * streaks(sp, 22, 2, 6, axis=0) + .5 * (yy < 44) + .35 * (np.abs(xx) > 78); q = k0 & (r > .74); L.put(q, 'wood', np.where(r > 1.05, S(4), S(5))); L.add(q & ~sh(q, 0, 1), .1); L.add(q & ~sh(q, 0, -1), -.14)
        for x, y, n in ((-70, 106, 40), (-30, 100, 22), (52, 104, 34), (76, 150, 44), (-82, 140, 30), (12, 108, 26), (30, 196, 16)): q = box(x, y, 2, n) & b & ~g; L.put(q, 'wood', S(4))
    k = b & ~sh(b, 0, 1) & (yy > 190); L.s[k] = R(7)
    return outline(L)

# ---- the side again, small: 216 px long, for the wide roads
SW, SWH = 216, (54, 171)
@cached
def _small(era, riders):
    L = Layer(w=SW + 8, h=100); dead = era == 'dead'; R = lambda n: S(n - 1) if dead else S(n); TYR = 95; sk = 88
    b = L.poly([(0, 70), (0, 58), (3, 40), (7, 20), (13, 9), (22, 4), (34, 2), (196, 2), (207, 4), (213, 10), (215, 30), (216, 60), (215, sk), (2, sk)])
    L.put(L.rect(6, sk - 2, SW - 14, 5), 'void', .4); L.put(b, 'white', np.where(L.yy < 14, R(7) - .02, np.where(L.yy < 44, R(6), R(5)))); L.put(b & (L.yy < 13), 'red', np.where(L.yy < 5, R(6), np.where(L.yy < 9, R(5), R(4)))); k = b & L.rect(8, 13, 220, 1); L.put(k, 'metal', R(7))
    low = b & (L.yy > 50) & ~L.poly([(-4, 46), (28, 46), (24, 54), (10, 66), (-4, 70)]); L.put(low, 'red', np.where(L.yy < 54, R(5), np.where(L.yy < 57, R(6), np.where(L.yy < 71, R(5), np.where(L.yy < 82, R(4), R(3))))))
    k = L.line([(216, 50), (28, 50), (22, 56), (10, 66), (0, 69)], 2) & b; L.put(k, 'metal', R(6)); L.s[k & ~sh(k, 0, 1)] = R(7)
    for i in range(7):
        x = 44 + 23 * i; k = rr(L, x, 18, 20, 27, 3); o = k | sh(k, 1, 0) | sh(k, -1, 0) | sh(k, 0, 1) | sh(k, 0, -1); L.put(o, 'metal', S(2)); v = np.where(L.yy < 30, S(5), np.where(L.yy < 38, S(4), S(3))); L.put(k, 'glow', v, v); L.put(k & (L.yy < 21), 'paper', S(6), .8); L.put(k & L.rect(x + 7, 19, 6, 1), 'glow', S(7), .97)
        L.put(k & (L.rect(x, 21, 2, 10) | L.rect(x + 18, 21, 2, 10)), 'paper', S(5), .66)
        for sx in (1, 11): q = k & rr(L, x + sx, 35, 8, 14, 2); L.put(q, 'plum', S(5), .58); L.put(q & (L.yy == 35), 'plum', S(6), .75)
        if riders:
            for j, cx in enumerate((x + 5, x + 15)):
                if (i, j) == (EMPTY, 1) or riders == 'few' and (i * 2 + j) not in (0, 3, 8, 9, 12): continue
                y = 27 + (i + j) % 2; [L.put(q & k, 'void', .5, .4) for q in (L.rect(cx - 2, y - 4, 5, 9), L.rect(cx - 4, y, 9, 1), rr(L, cx - 5, y + 6, 11, 16, 3))]; L.put(L.rect(cx - 2, y - 1, 5, 1) & k, 'red', .4, .38)
        L.put(L.rect(x, 23, 20, 1), 'metal', S(4))
    c = L.poly([(8, 22), (12, 18), (16, 18), (16, 45), (4, 45), (5, 34)]); o = c | sh(c, 1, 0) | sh(c, -1, 0) | sh(c, 0, 1) | sh(c, 0, -1); L.put(o, 'metal', S(2)); v = np.where(L.yy < 30, S(5), S(4)); L.put(c, 'glow', v, v)
    if dead: L.put(c & rr(L, 11, 32, 9, 20, 3), 'plum', S(3), .4); L.put(c & L.line([(7, 43), (10, 36)], 1), 'void', .5, .2)
    if not dead: [L.put(q & c, m, S(n), S(n)) for q, m, n in ((L.poly([(7, 46), (8, 39), (12, 36), (17, 37), (17, 46)]), 'jean', 2), (rr(L, 9, 29, 6, 8, 2), 'skin', 5), (L.rect(9, 27, 7, 3), 'jean', 2), (L.rect(7, 30, 7, 1), 'void', 4), (L.rect(9, 32, 1, 1), 'void', 3), (L.rect(4, 40, 4, 1), 'skin', 6))]
    L.put(L.rect(18, 17, 20, 71), 'metal', S(3)); L.put(L.rect(19, 18, 18, 69), 'red', R(5))                         # door
    for x in (20, 29): L.put(L.rect(x, 20, 7, 42), 'glow', S(5), .7); L.put(L.rect(x, 34, 7, 28), 'glow', S(4), .56); L.put(L.rect(x, 66, 7, 18), 'red', R(4))
    L.put(L.rect(28, 18, 1, 69), 'void', .4); q = rr(L, 17, 5, 22, 10, 1); L.put(q, 'metal', R(5)); L.put(L.rect(19, 6, 18, 8), 'void', .4); num(L, '13', 28, 10, 8, 'glow', S(6), .85)
    num(L, 'COUNTY', 108, 63, 8, 'white' if dead else 'glow', S(3) if dead else S(5)); num(L, '13', 142, 63, 8, 'white', R(6))
    for x in SWH: q = L.ell(x, 85, 15, 15) & (L.yy < sk + 1); L.put(q, 'metal', R(6)); L.put(L.ell(x, 85, 13.5, 13.5) & (L.yy < sk + 1), 'void', .3)
    L.put(L.ell(3, 74, 4, 5), 'metal', R(6)); L.put(L.ell(2, 74, 3, 3), 'glow', S(7), .97); L.put(L.ell(5, 67, 1, 1), 'glow', S(5), .7)
    for a, w in ((-3, 28), (196, 22)): L.put(rr(L, a, 82, w, 4, 1), 'metal', R(5)); L.put(L.rect(a + 1, 82, w - 2, 1), 'metal', R(7))
    for y in (56, 62): L.put(L.rect(213, y, 3, 4), 'eye', S(4), .58)
    L.put(L.rect(-3, 19, 3, 8) | L.rect(0, 20, 6, 1), 'metal', R(4)); L.put(L.rect(60, 0, 28, 2) | L.rect(130, 0, 28, 2), 'metal', R(5)); [L.put(L.rect(x, 1, 3, 2), 'eye' if x > 99 else 'glow', S(5), .7) for x in (20, 30, 196, 206)]
    if dead:
        for i, (x, y, rx, ry) in enumerate(((70, 82, 14, 6), (150, 80, 12, 8), (208, 74, 8, 12), (96, 52, 10, 4), (30, 84, 10, 6), (120, 6, 14, 4), (190, 50, 12, 5))): rust(L, b & (L.e == 0) & L.ell(x, y, rx, ry), 90 + 2 * i, .5)
    return outline(L)
@cached
def _swheel(era, i):
    L = Layer(w=26, h=26); c = 13; r = np.hypot(L.xx - c, L.yy - c); a = -i * np.pi / 6; L.put(r <= 10.4, 'road', np.clip(.32 - .02 * (L.yy - c), 0, 1))
    if era == 'then': L.put((r > 6) & (r <= 8), 'white', S(6))
    L.put(r <= 6, 'red', S(4 if era == 'then' else 3)); [L.put(L.rect(round(c + 4.2 * np.cos(a + j * 1.5708)), round(c + 4.2 * np.sin(a + j * 1.5708)), 1, 1), 'void', .4) for j in range(4)]; L.put(r <= 2.4, 'metal', S(6 if era == 'then' else 4)); return outline(L)
def small(era, nx, base, roll=0, riders='hats', dip=0):
    o = got('blank', Layer).copy(); stamp(o, got(('s', era, riders), lambda: _small(era, riders)), nx, base - 95 + dip); p = int(roll / 10.4 * 6 / np.pi) % 12; w = got(('sw', era, p), lambda: _swheel(era, p))
    for x in SWH: stamp(o, w, nx + x - 13, base - 23)
    return o
if __name__ == '__main__':   # model sheet
    O = sys.argv[1]; bg = Layer(); bg.put(bg.yy > -99, 'fog2', np.clip(.35 + .001 * bg.yy, 0, 1)); im = [compose([(bg, 0, 0, 1), (L, 0, 0, 1)]) for L in (side('then', 4, 250, 2, None), side('then', 4, 250), side('dead', 4, 250, 2), side('dead', -120, 250))]
    m = [compose([(bg, 0, 0, 1), (front(e, 190, 110), 0, 0, 1), (front(e, 100, 290), 0, 0, 1), (front(e, 56, 380), 0, 0, 1), (front(e, 30, 440), 0, 0, 1)]) for e in ('then', 'dead')]; m += [compose([(bg, 0, 0, 1), (small('then', 10, 120, 0, 'few'), 0, 0, 1), (small('dead', 240, 120), 0, 0, 1), (small('then', 100, 240), 0, 0, 1)])]
    for i, x in enumerate(im + m): save(x, f'{O}/bus_{i}.png', 3)
