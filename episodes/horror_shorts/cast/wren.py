# Wren, the teller. Rust parka with a cream fur-lined hood worn down, navy beanie with a moon pin, messy black hair, striped scarf, headphones.
# Close-ups are painted at their own size as separate layers (back, head, eyes, brows, mouth, fringe, body), so a face can act with whole-pixel moves.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import numpy as np
from functools import lru_cache
from engine.px import *

S = lambda n: (n + .5) / 8   # shade in the middle of ramp step n: stays one clean flat colour under a flickering lamp
def crv(pts, closed=True, n=7):   # smooth curve through hand-placed points (Catmull-Rom)
    p = np.array(pts, float); N = len(p); o = []
    q = (lambda i: p[i % N]) if closed else (lambda i: p[min(max(i, 0), N - 1)])
    for i in range(N if closed else N - 1):
        a, b, c, d = q(i - 1), q(i), q(i + 1), q(i + 2)
        for t in np.arange(n) / n: o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    if not closed: o.append(p[-1])
    return [tuple(v) for v in o]
def grow(k): return k | sh(k, 1, 0) | sh(k, -1, 0) | sh(k, 0, 1) | sh(k, 0, -1)
def shape(L, pts): return L.poly(crv(pts))
def part(L, k, mat, n, ink=True):   # one piece of the figure: flat tone with a dark contour, also against its neighbours
    if ink: L.put(grow(k) & ~k, 'void', S(2))
    L.put(k, mat, S(n)); return k
def tone(L, k, n, mat=None):   # repaint a cluster to ramp step n
    if mat: L.put(k, mat, S(n))
    else: L.s[k] = S(n)
def step(L, k, d): L.s[k] = np.clip(L.s[k] + d / 8, .06, .94)   # move a cluster d ramp steps
def lock(L, pts, w, tip=0., root=1.):   # tapered stroke: a hair lock, a brow, a cloth fold
    c = np.array(crv(pts, False)); d = np.gradient(c, axis=0); n = np.stack([-d[:, 1], d[:, 0]], 1) / (np.hypot(*d.T)[:, None] + 1e-6)
    f = np.linspace(0, 1, len(c)); r = w / 2 * (tip + (1 - tip) * (1 - f) ** .75) * (root + (1 - root) * np.minimum(1, f / .35))
    return L.poly([*(c + n * r[:, None]), *(c - n * r[:, None])[::-1]]) | L.line([tuple(v) for v in c], 1)
def strand(L, pts): return L.line(crv(pts, False), 1)
def bmp(L, x, y, rows, key):   # small hand-placed bitmap; key: char -> (material, ramp step) or (material, step, glow)
    for j, r in enumerate(rows):
        for i, c in enumerate(r):
            if c in key:
                q = key[c]; L.m[y + j + PAD, x + i + PAD] = MATS[q[0]]; L.s[y + j + PAD, x + i + PAD] = S(q[1]); L.e[y + j + PAD, x + i + PAD] = q[2] if len(q) > 2 else 0
def merge(*Ls):   # Layers, or (Layer, dx, dy), flattened into one
    o = Layer()
    for q in Ls:
        l, dx, dy = q if isinstance(q, tuple) else (q, 0, 0); m = sh(l.m, dx, dy); k = m > 0
        o.m[k] = m[k]; o.s[k] = sh(l.s, dx, dy)[k]; o.e[k] = sh(l.e, dx, dy)[k]
    return o
def knit(p, q):   # stitches of a chunky knit: p = column, q = row (both running numbers) -> -1 groove, 0, +1 raised yarn
    u = (p % 1) * 2 - 1; v = (q - np.abs(u) * .6) % 1
    return np.where((np.abs(u) > .84) | (v < .2), -1, np.where((np.abs(np.abs(u) - .45) < .28) & (v > .42) & (v < .8), 1, 0))
def fur(L, path, w, seed, lit=lambda x, y: 5., ln=7, dens=1.6):   # fluffy trim: tufts from the outside in, tips brighter
    r = np.random.default_rng(seed); c = np.array(crv(path, False, 24)); d = np.gradient(c, axis=0); d /= np.hypot(*d.T)[:, None] + 1e-6
    k = np.zeros(L.m.shape, bool)
    for x, y in c: k |= L.ell(x, y, w * .36, w * .36)
    L.put(k, 'white', S(2)); tufts_ = []; cl = blobs(L.m.shape, seed + 500, max(4, int(w * .3)), 1)
    for i in (0, len(c) - 1):   # round off both ends
        for a in np.linspace(-1, 1, int(w * 1.5)): tufts_.append((1 - abs(a) * .5 + r.normal(0, .3), i, a))
    for _ in range(int(len(c) * dens * w / 6)):
        i = r.integers(len(c)); a = r.uniform(-1, 1); tufts_.append((abs(a) + r.normal(0, .15), i, a))
    for _, i, a in sorted(tufts_, reverse=True):
        (x, y), (tx, ty) = c[i], d[i]; nx, ny = -ty, tx; x0, y0 = x + nx * a * w * .42, y + ny * a * w * .42
        e = (i == len(c) - 1) * 1. - (i == 0); g = np.array([nx * a * 1.1 + tx * e * (1 - a * a) * 1.5 + r.normal(0, .18), ny * a * 1.1 + ty * e * (1 - a * a) * 1.5 + .45 + r.normal(0, .15)]); x0 += tx * e * r.uniform(0, w * .3) * (1 - a * a); y0 += ty * e * r.uniform(0, w * .3) * (1 - a * a); g /= np.hypot(*g) + 1e-6
        side = g[0] * .75 - g[1] * .55; b = lit(x0, y0) + side * 1.1 + .9 * cl[int(np.clip(y0 + PAD, 0, L.m.shape[0] - 1)), int(np.clip(x0 + PAD, 0, L.m.shape[1] - 1))]; n = int(r.integers(ln - 3, ln + 2))
        for j in range(n):
            X, Y = x0 + g[0] * j + .12 * j * j * .2, y0 + g[1] * j + .03 * j * j; X, Y = int(round(X)) + PAD, int(round(Y)) + PAD
            for o in ((0, 1) if j < n * .55 else (0,)):
                if 0 <= X + o < L.m.shape[1] and 0 <= Y < L.m.shape[0]: L.m[Y, X + o] = MATS['white']; L.s[Y, X + o] = S(np.clip(round(b - .9 + 1.5 * j / n), 1, 7)); L.e[Y, X + o] = 0
def edge_light(L, k, x):   # moon-blue edge on the left of x, lamp-warm edge on the right (second pixel in: the contour stays dark)
    M = L.m > 0; q = k & M; L.put(q & sh(M, 1, 0) & ~sh(M, 2, 0) & (L.xx < x), 'sky', S(5)); L.put(q & sh(M, -1, 0) & ~sh(M, -2, 0) & (L.xx > x), 'wood', S(6))
def coat_detail(L, k, folds, seams, seed):   # folds as a dark crease with a lit ridge beside it, double-stitched seams, rubbed spots
    b = blobs(L.m.shape, seed, 22, 2); g = streaks(L.m.shape, seed, 3, 9, axis=0, keep=.4); step(L, k & (b > .72) & (g > 0), 1); step(L, k & (b < -.72) & (g < 0), -1)
    for p, w in folds:
        q = [(x + w * .8, y + 1) for x, y in p]; step(L, k & lock(L, q, w * .8, 0, .3), 1); step(L, k & lock(L, p, w, 0, .3), -1); step(L, k & lock(L, p, w * .4, 0, .3), -1)
    for p in seams: a = strand(L, p); step(L, k & a, -2); step(L, k & sh(a, 0, 3) & (L.xx.astype(int) % 5 < 3), 1); step(L, k & sh(a, 0, 1), -1)
def cord(L, pts, n):   # hood drawstring with a toggle
    a = strand(L, pts); a |= sh(a, 1, 0); L.put(grow(a) & ~a, 'void', S(2)); L.put(a, 'white', S(n)); step(L, a & ((L.yy.astype(int) + L.xx.astype(int)) % 4 == 0), -2); x, y = pts[-1]
    q = part(L, L.poly([(x - 3, y - 2), (x + 4, y - 2), (x + 4, y + 10), (x - 3, y + 10)]), 'wood', n); tone(L, q & (L.xx > x + 2), n + 1); tone(L, L.rect(x - 3, y + 3, 8, 2), 2)
def ink(L):   # contour round everything painted so far
    k = L.m > 0; L.put(grow(k) & ~k, 'void', S(2)); return L

# ------------------------------------------------------------------ the front close-up (glance, expression sheet)
CX, EY = 131, 174   # middle of the face, eye line
@cached
def f_back():   # what is behind the head: the hood's collar and the headphone band
    L = Layer(); fur(L, [(34, 292), (44, 256), (66, 232), (100, 222), (164, 222), (198, 232), (220, 256), (230, 292)], 34, 3, lambda x, y: 2.6 + 2.2 * (x > 150)); return ink(L)
@cached
def f_head():
    L = Layer(); c = CX
    k = part(L, shape(L, [(c - 24, 226), (c + 26, 226), (c + 30, 272), (c - 28, 272)]), 'skin', 3); tone(L, k & (L.xx > c + 8), 4)
    for sd in (-1, 1):   # ears
        k = part(L, shape(L, [(c + sd * 54, 172), (c + sd * 62, 166), (c + sd * 69, 172), (c + sd * 67, 188), (c + sd * 60, 200), (c + sd * 53, 196)]), 'skin', 4 if sd < 0 else 6)
        tone(L, k & shape(L, [(c + sd * 56, 176), (c + sd * 62, 172), (c + sd * 64, 180), (c + sd * 59, 192)]), 3 if sd < 0 else 4)
    F = [(c - 56, 128), (c - 59, 160), (c - 57, 188), (c - 49, 212), (c - 34, 233), (c - 14, 248), (c + 1, 251), (c + 16, 248), (c + 35, 233), (c + 49, 212), (c + 57, 188), (c + 59, 160), (c + 56, 128), (c, 104)]
    f = part(L, shape(L, F), 'skin', 6)
    # planes of the face: the lamp is on the right, the left third turns away
    tone(L, f & shape(L, [(c - 70, 120), (c - 40, 128), (c - 44, 156), (c - 49, 178), (c - 38, 196), (c - 34, 214), (c - 20, 232), (c - 4, 243), (c + 4, 256), (c - 40, 262), (c - 76, 200)]), 5)
    tone(L, f & shape(L, [(c - 70, 140), (c - 54, 150), (c - 54, 186), (c - 44, 210), (c - 28, 232), (c - 8, 248), (c - 30, 262), (c - 80, 210)]), 4)
    tone(L, f & shape(L, [(c - 60, 110), (c + 60, 110), (c + 58, 140), (c + 30, 147), (c + 2, 142), (c - 28, 148), (c - 58, 152)]), 5)       # shadow of hat and fringe
    tone(L, f & shape(L, [(c + 20, 199), (c + 36, 196), (c + 54, 180), (c + 52, 194), (c + 44, 207), (c + 33, 208)]), 7)                       # lit cheek
    tone(L, f & shape(L, [(c - 7, 238), (c + 6, 236), (c + 15, 239), (c + 6, 243), (c - 4, 243)]), 7)
    tone(L, f & L.line(crv([(c + 57, 186), (c + 48, 211), (c + 34, 232), (c + 15, 247), (c + 1, 250)], False), 2), 5)                          # bounce along the jaw
    # nose
    tone(L, shape(L, [(c - 2, 178), (c - 6, 192), (c - 9, 199), (c - 5, 203), (c + 1, 202), (c - 2, 194)]), 5)
    tone(L, strand(L, [(c - 8, 201), (c - 4, 204), (c + 1, 203), (c + 5, 204), (c + 8, 201)]), 4)
    for x in (c - 5, c + 4): tone(L, L.rect(x, 202, 3, 2), 2)
    tone(L, L.rect(c + 2, 192, 3, 6) | L.rect(c + 3, 191, 2, 8), 7); tone(L, L.rect(c + 2, 176, 1, 11), 7)
    for x, y in ((-41, 200), (-36, 205), (-31, 200), (-25, 206), (-19, 201), (18, 203), (24, 199), (29, 205), (35, 200), (41, 204), (-4, 195)): tone(L, L.rect(c + x, y, 2 - (x % 2), 1), 4 if x < 0 else 5)   # freckles
    return L
LID = dict(calm=(11, 11), wide=(14, 12), low=(7, 11), half=(3, 11), shut=(0, 11))
@lru_cache(None)
def f_eyes(lid='calm', dx=0, dy=0, iris=1.):   # both eyes: lid state, iris moved by whole pixels
    L = Layer()
    for sd in (-1, 1):
        x, y = CX + sd * 34, EY; up, dn = LID[lid]; P = lambda u, v: (x + sd * u * 16, y + v); lit = sd > 0
        if lid == 'shut':
            a = [P(-1, 4), P(-.5, 7), P(.1, 9), P(.6, 7), P(1.05, 3)]; k = lock(L, a, 3, .5, .5); L.put(shape(L, [P(-1, 4), P(-.6, -9), P(0, -12), P(.6, -10), P(1.05, 2), P(.1, 9)]), 'skin', S(5))
            L.put(k | sh(k, 0, 1), 'void', S(2)); L.put(strand(L, [P(-.7, -8), P(0, -11), P(.8, -7)]), 'skin', S(4)); continue
        op = shape(L, [P(-1, 4), P(-.72, -up * .55), P(-.2, -up), P(.4, -up * .92), P(.85, -up * .4), P(1.02, 1), P(.66, dn * .8), P(0, dn), P(-.62, dn * .85)])
        L.put(op, 'white', S(6 if lit else 5)); L.put(op & ((L.xx - x) * 1 > 7) & (L.yy < y + 6), 'white', S(7 if lit else 6)); L.put(op & ~sh(op, 0, 4), 'white', S(4 if lit else 3))
        ix, iy = x + dx, y + dy - (0 if lid == 'wide' else 1); rx, ry = 9.6 * iris, 11.6 * iris; I = op & L.ell(ix, iy, rx, ry)
        L.put(I, 'void', S(2)); J = I & L.ell(ix, iy, rx - 1.4, ry - 1.4); L.put(J, 'wood', S(3))
        L.put(J & L.ell(ix, iy + 4, rx - 2, ry - 4), 'wood', S(4)); L.put(J & L.ell(ix, iy + 6, rx - 3, ry - 6) , 'wood', S(5)); L.put(J & L.ell(ix + 1, iy + 8 * iris, rx - 5, 2.2), 'wood', S(6))
        L.put(op & L.ell(ix, iy, 4.6 * iris, 5.8 * iris), 'void', S(1)); L.put(I & (L.yy < iy - ry * .55), 'void', S(2))
        g = op & (L.rect(ix + 2, iy - 7, 4, 5) | L.rect(ix + 1, iy - 6, 6, 3)); L.put(g, 'white', S(7), .85); L.put(op & L.rect(ix - 5, iy + 4, 2, 2), 'white', S(5))
        # upper lid: heavy dark line, thicker to the outside; crease; soft lower lid
        k = (sh(op, 0, -1) | sh(op, 0, -2) | sh(op, sd, -1) | (sh(op, sd, -3) & (sd * (L.xx - x) > -4)) | (sh(op, sd * 2, -2) & (sd * (L.xx - x) > 6))) & ~op & (L.yy < y + 3); L.put(k, 'void', S(2))
        if up > 8: j = sh(op, 0, -6) & ~sh(op, 0, -5) & (L.yy < y - 5); L.put(j, 'skin', S(4))
        else: L.put(sh(op, 0, -4) & ~sh(op, 0, -2) & (L.yy < y - 1) & ~k & ~op, 'skin', S(5)); L.put(strand(L, [P(-.7, -9), P(0, -12), P(.8, -8)]), 'skin', S(4))
        j = sh(op, 0, 1) & ~op & (L.yy > y + 4); L.put(j, 'skin', S(4)); L.put(j & (sd * (L.xx - x) > 4), 'skin', S(2))
        L.put(sh(j, 0, 3) & (np.abs(L.xx - x) < 9), 'skin', S(5 if lit else 4)); L.put(L.rect(x - sd * 15 - (sd < 0), y + 3, 2, 2), 'plum', S(6))
    return L
BROW = dict(calm=((1, 1), (1, 1)), uneasy=((-4, 3), (-3, 2)), terrified=((-8, 2), (-8, 1)))   # (inner, outer) lift per brow
@lru_cache(None)
def f_brows(mood='calm'):
    L = Layer()
    for i, sd in enumerate((-1, 1)):
        a, b = BROW[mood][i]; x, y = CX + sd * 34, EY - 25
        k = lock(L, [(x - sd * 15, y + 2 + a), (x - sd * 4, y - 2 + a * .7 + b * .3), (x + sd * 9, y - 1 + b), (x + sd * 19, y + 5 + b)], 6, .15, .7); L.put(k, 'coat', S(3)); tone(L, k & ~sh(k, 0, 1), 5 if sd < 0 else 6)
    return L
@lru_cache(None)
def f_mouth(m='calm'):
    L = Layer(); c, y = CX, 223; D = ('skin', 1)
    if m in ('calm', 'uneasy', 'press'):
        w = dict(calm=13, uneasy=11, press=9)[m]; e = dict(calm=0, uneasy=2, press=1)[m]
        L.put(strand(L, [(c - w, y + e), (c - 4, y), (c + 1, y + (m != 'press')), (c + 5, y), (c + w, y + e)]), 'skin', S(2)); L.put(L.rect(c - w - 1, y + e, 2, 2) | L.rect(c + w, y + e, 2, 2), 'skin', S(3))
        L.put(strand(L, [(c - 5, y + 6), (c, y + 7), (c + 5, y + 6)]), 'skin', S(4)); L.put(L.rect(c - 3, y + 3, 8, 2), 'skin', S(7 if m != 'press' else 5))
        if m == 'press': L.put(strand(L, [(c - 7, y + 3), (c, y + 4), (c + 7, y + 3)]), 'skin', S(4))
    else:
        w, h = 11, 9; k = shape(L, [(c - 5, y - 3), (c + 1, y - 2), (c + 7, y - 3), (c + w, y + 4), (c + w + 1, y + h + 1), (c + 5, y + h - 1), (c, y + h), (c - 5, y + h - 1), (c - w, y + h + 1), (c - w + 1, y + 4)])   # fear pulls the corners down
        L.put(grow(k) & ~k, 'skin', S(2)); L.put(k, 'red', S(1)); L.put(k & (L.yy < y), 'white', S(6)); L.put(k & L.ell(c, y + h, 6, 3), 'plum', S(4)); L.put(k & sh(~k, 0, -2) & (np.abs(L.xx - c) < 6), 'white', S(4)); L.put(strand(L, [(c - 6, y + h + 6), (c, y + h + 7), (c + 6, y + h + 6)]), 'skin', S(4))
    return L
def hair(L, locks, warm):   # locks: (points, width); each gets a contour, a mid strand and a lit strand; warm(x) = ramp step of the lamp side
    for p, w in locks:
        k = part(L, lock(L, p, w), 'coat', 4); x = p[len(p) // 2][0]; q = np.array(p, float)
        if w > 4:
            tone(L, k & strand(L, [tuple(v) for v in q + (-w * .14, 0)]), 3); tone(L, k & ~sh(k, -1, 0), 5)
            j = k & lock(L, [tuple(v) for v in q + (w * .2, 1)], w * .3); n = warm(x)
            if n: L.put(j, *n)
@cached
def f_hat():
    L = Layer(); c = CX
    warm = lambda x: ('wood', S(5)) if x > c + 40 else ('coat', S(6)) if x > c - 20 else ('coat', S(5))
    hair(L, [([(c - 58, 116), (c - 70, 150), (c - 68, 184), (c - 74, 214)], 20), ([(c - 54, 116), (c - 62, 156), (c - 60, 190), (c - 52, 222)], 17), ([(c - 60, 130), (c - 76, 168), (c - 84, 190)], 10),
             ([(c + 58, 116), (c + 70, 150), (c + 67, 184), (c + 75, 210)], 19), ([(c + 55, 116), (c + 62, 154), (c + 61, 184), (c + 53, 214)], 15), ([(c + 60, 130), (c + 77, 164), (c + 86, 182)], 9)], warm)
    hair(L, [([(c - 42, 112), (c - 53, 132), (c - 58, 158)], 19), ([(c + 46, 112), (c + 55, 132), (c + 57, 160)], 17), ([(c - 26, 112), (c - 38, 126), (c - 49, 138)], 19), ([(c + 32, 112), (c + 42, 126), (c + 48, 137)], 16),
             ([(c + 16, 112), (c + 27, 126), (c + 31, 140)], 17), ([(c - 8, 112), (c - 21, 128), (c - 33, 137)], 18), ([(c + 6, 112), (c + 3, 132), (c - 9, 151)], 19), ([(c + 18, 112), (c + 16, 128), (c + 10, 142)], 13), ([(c - 46, 118), (c - 50, 128), (c - 46, 141)], 6)], warm)
    # beanie: dome of knit columns running to the crown, folded rib brim, slouch
    d = part(L, shape(L, [(c - 66, 104), (c - 64, 78), (c - 50, 54), (c - 24, 40), (c + 6, 35), (c + 36, 42), (c + 56, 60), (c + 66, 82), (c + 67, 106)]), 'jean', 4)
    hw = 68 * np.sqrt(np.clip(1 - ((108 - L.yy) / 76) ** 2, .02, 1)); ph = np.arcsin(np.clip((L.xx - c - (108 - L.yy) * .06) / hw, -.99, .99))
    n = np.where(ph > 1.05, 6, np.where(ph > .3, 5, np.where(ph > -.55, 4, 3))); q = (L.yy + 7 * np.sin(ph) ** 2) / 8; t = knit(ph / np.pi * 24, q); L.s[d] = S(np.clip(n + t * np.where(t > 0, ph > -.2, 1), 1, 7))[d]
    for p, w in (([(c - 58, 92), (c - 40, 78), (c - 22, 76)], 5), ([(c + 60, 96), (c + 44, 84), (c + 30, 85)], 5), ([(c - 30, 46), (c - 14, 56), (c + 6, 54)], 4)): step(L, d & lock(L, p, w), -1)
    b = part(L, shape(L, [(c - 70, 100), (c - 40, 91), (c, 88), (c + 40, 92), (c + 70, 102), (c + 72, 116), (c + 68, 130), (c + 40, 121), (c, 117), (c - 40, 120), (c - 68, 129), (c - 73, 116)]), 'jean', 4)
    ph = np.arcsin(np.clip((L.xx - c) / 74, -.99, .99)); u = (ph / np.pi * 34) % 1; n = np.where(ph > .95, 6, np.where(ph > .25, 5, np.where(ph > -.6, 4, 3))); yb = L.yy - 12 * np.sin(ph) ** 2
    n = n + np.where(u < .3, -2, np.where((u > .55) & (u < .8), 1, 0)) - (yb > 111) - ((yb.astype(int) % 5 == 0) & (u > .3)) * 1; L.s[b] = S(np.clip(n, 1, 7))[b]
    px, py = c - 38, 107   # enamel pin: a small moon
    k = part(L, L.ell(px, py, 7, 7), 'metal', 6); L.put(L.ell(px, py, 5.4, 5.4), 'sky', S(2)); L.put(L.ell(px, py, 4.2, 4.2) & ~L.ell(px + 2.2, py - 1.4, 3.6, 3.6), 'glow', S(4)); L.put(L.rect(px + 2, py - 2, 1, 1), 'glow', S(6)); tone(L, k & L.rect(px + 3, py - 6, 3, 2), 7)
    edge_light(L, L.yy < 200, c); return L
@cached
def f_body():
    L = Layer(); c = CX
    k = part(L, shape(L, [(c - 40, 270), (c - 84, 288), (c - 124, 312), (c - 150, 350), (c - 170, 520), (c + 170, 520), (c + 150, 350), (c + 126, 312), (c + 86, 288), (c + 40, 270)]), 'red', 4)
    tone(L, k & (L.xx < c - 58), 3); tone(L, k & shape(L, [(c + 60, 282), (c + 100, 296), (c + 134, 322), (c + 150, 420), (c + 120, 372), (c + 100, 330), (c + 66, 306)]), 5)
    coat_detail(L, k, [([(c - 104, 312), (c - 92, 352), (c - 100, 410)], 11), ([(c - 74, 352), (c - 52, 372), (c - 34, 376)], 9), ([(c - 30, 330), (c - 44, 372), (c - 40, 430)], 8), ([(c - 72, 400), (c - 50, 424), (c - 22, 432)], 10), ([(c + 28, 332), (c + 44, 372), (c + 36, 440)], 9), ([(c + 76, 352), (c + 54, 380), (c + 26, 392)], 9),
                       ([(c + 74, 408), (c + 50, 436), (c + 20, 446)], 10), ([(c + 104, 326), (c + 98, 366), (c + 112, 420)], 10), ([(c + 122, 350), (c + 108, 392), (c + 124, 440)], 9), ([(c - 122, 356), (c - 106, 396), (c - 118, 450)], 10)],
                [[(c - 96, 330), (c - 50, 344), (c - 12, 347)], [(c + 12, 347), (c + 50, 344), (c + 98, 330)]], 41)
    for sd in (-1, 1): a = lock(L, [(c + sd * 80, 334), (c + sd * 74, 400), (c + sd * 82, 520)], 4, 1); step(L, k & a, -2); step(L, k & sh(a, 3, 0) & ~a, 1)   # armholes
    edge_light(L, k, c)
    k2 = L.rect(c - 11, 290, 22, 220); L.add(L.rect(c - 12, 290, 1, 220) | L.rect(c + 11, 290, 1, 220), -.3); L.add(L.rect(c + 9, 290, 1, 220) & (L.yy % 5 < 3), .13); L.add(L.rect(c - 9, 290, 1, 220) & (L.yy % 5 < 3), .13)
    for y in (344, 392, 440): part(L, L.ell(c, y, 5, 5), 'metal', 5); tone(L, L.rect(c + 1, y - 3, 2, 2), 7); tone(L, L.rect(c - 1, y, 2, 2), 1)
    for sd in (-1, 1): cord(L, [(c + sd * 34, 306), (c + sd * 36, 330), (c + sd * 33, 352 + 8 * sd)], 4 + (sd > 0)); fur(L, [(c + sd * 92, 250), (c + sd * 88, 280), (c + sd * 66, 300), (c + sd * 40, 312)], 27, 9 + sd, lambda x, y: 3.4 + 1.7 * (x > c))
    # scarf: a lower drape and the wrap under the chin
    def wrap(pts, y0, y1, seed, bend, dim=0):
        k = part(L, shape(L, pts), 'white', 5); ph = np.arcsin(np.clip((L.xx - c) / 88, -.98, .98)); yc = L.yy + bend * np.sin(ph) ** 2; h = (yc - y0) / (y1 - y0)
        s = ph * 4.6 + h * .55 + seed; blue = (np.floor(s) % 2) == 0; t = knit(h * 4, s * 3.4)
        n = 5 + (ph > .15) - (ph < -.7) - (h > .62) - (h > .86) - (h < .05) - dim; n = np.clip(n + np.where(t < 0, -1, t * (ph > -.3)), 1, 7)
        L.s[k] = S(n)[k]; q = k & blue; L.m[q] = MATS['sky']; L.s[q] = S(np.clip(n, 1, 6))[q]; return k
    wrap([(c - 76, 254), (c - 40, 268), (c, 274), (c + 40, 268), (c + 78, 254), (c + 82, 272), (c + 58, 292), (c + 22, 302), (c - 20, 302), (c - 58, 292), (c - 82, 272)], 268, 302, .4, 24, 1)
    wrap([(c - 70, 226), (c - 48, 238), (c - 22, 247), (c, 250), (c + 24, 247), (c + 48, 238), (c + 70, 226), (c + 82, 242), (c + 74, 260), (c + 44, 274), (c, 280), (c - 44, 274), (c - 74, 260), (c - 82, 242)], 250, 280, 0, 26)
    for sd in (-1, 1):   # headphones resting on the collar
        x, y = c + sd * 74, 276; k = part(L, L.ell(x, y, 14, 18), 'metal', 1); tone(L, L.ell(x - sd * 2, y, 9, 13), 2)
        k = part(L, L.ell(x + sd * 4, y + 1, 11, 15), 'metal', 4 if sd > 0 else 3); L.rim(k, 1, -1, .25, -.2); k = L.ell(x + sd * 4, y + 1, 7, 10); L.put(k, 'metal', S(3 if sd > 0 else 2)); L.put(k & ~L.ell(x + sd * 4, y + 1, 5.6, 8.6), 'red', S(5 if sd > 0 else 4))
    return L
EXPR = dict(CALM=('calm', 0, 0, 1., 'calm', 'calm'), UNEASY=('calm', 5, 0, .95, 'uneasy', 'uneasy'), TERRIFIED=('wide', 0, 0, .74, 'terrified', 'wide'))
def sheet_faces(): return [(k, merge(f_back(), f_head(), f_eyes(*e[:4]), f_brows(e[4]), f_mouth(e[5]), f_hat(), f_body())) for k, e in EXPR.items()]

# ------------------------------------------------------------------ backgrounds of the close-ups
@cached
def bg_boards():   # the shelter's back wall, close: warm grey boards, then the gap to the woods
    L = Layer(); r = np.random.default_rng(6); xs = [-24, 12, 47, 85, 120, 158, 192]
    for j, x in enumerate(xs[:-1]):
        plank(L, x, -PAD, xs[j + 1] - x - 1, H + 2 * PAD, 'wood2', .50 - .05 * (j % 3) + .03 * j, 300 + j, vert=True); L.put(L.rect(xs[j + 1] - 1, -PAD, 1, H + 2 * PAD), 'void', S(2))
        for _ in range(2):   # knots with the grain bending round them
            a, b = x + r.integers(9, 24), r.integers(0, H)
            for q in (9, 6): k = L.ell(a, b, q * .55, q); L.add(k & ~L.ell(a, b, q * .55 - 1, q - 1), -.12)
            L.add(L.ell(a, b, 2, 3), -.3)
        for y in (58, 372): L.put(L.ell(x + 8, y, 1.6, 1.6), 'metal', S(2)); L.put(L.ell(xs[j + 1] - 9, y + 1, 1.6, 1.6), 'metal', S(2)); L.add(L.rect(x + 8, y + 2, 1, 9) | L.rect(xs[j + 1] - 9, y + 3, 1, 7), -.12)
    plank(L, 192, -PAD, 26, H + 2 * PAD, 'wood', .52, 71, vert=True); L.put(L.rect(217, -PAD, 2, H + 2 * PAD), 'void', S(2)); return L
@cached
def bg_woods(seed, dark=0.):   # big misty trunks out of focus
    L = Layer(); r = np.random.default_rng(seed); L.put(L.rect(-PAD, -PAD, W + 2 * PAD, H + 2 * PAD), 'fog1', np.clip(.30 + .0009 * L.yy + .12 * blobs(L.m.shape, seed, 60, 2) - dark, 0, 1))
    for m, n, w0, w1, v in (('fog1', 6, 10, 18, .30), ('fog2', 5, 18, 30, .36), ('fog3', 3, 34, 52, .36)):
        for i in range(n):
            x = -10 + (i + r.uniform(.2, .8)) * 290 / n; trunk(L, x, -PAD, H + PAD, int(r.integers(w0, w1)), m, int(r.integers(1e6)), v - dark, 1, r.integers(-10, 10), False)
            if m != 'fog3': branch(L, x, r.integers(40, 200), r.choice([25, 40, 145, 160]), 60, 5, m, int(r.integers(1e6)), v - .05 - dark, 3)
    foliage(L, [(x, 440 - r.integers(0, 40), r.integers(24, 40), r.integers(18, 34)) for x in range(-20, W + 24, 22)], 'fog3', seed + 5, base=.34 - dark, amp=.26, dens=.4); return L

# ------------------------------------------------------------------ the three-quarter close-up (ask): Wren turned to the right
@cached
def q_back():
    L = Layer(); fur(L, [(14, 312), (20, 268), (44, 240), (84, 232), (140, 240), (186, 254), (212, 288)], 38, 23, lambda x, y: 2.8 + 2 * (x > 130)); return ink(L)
@cached
def q_head():
    L = Layer(); k = part(L, shape(L, [(74, 206), (140, 240), (148, 292), (62, 292)]), 'skin', 3)
    f = part(L, shape(L, [(184, 112), (187, 138), (184, 156), (181, 168), (185, 184), (184, 204), (178, 224), (169, 242), (157, 256), (143, 261), (126, 257), (104, 243), (85, 224), (76, 200), (72, 176), (70, 130), (110, 104)]), 'skin', 6)
    tone(L, f & shape(L, [(60, 110), (104, 120), (101, 160), (106, 190), (103, 212), (112, 232), (132, 250), (146, 266), (90, 266), (56, 200)]), 5)
    tone(L, f & shape(L, [(60, 110), (88, 124), (86, 170), (90, 200), (98, 224), (118, 244), (140, 260), (90, 266), (56, 200)]), 4)
    tone(L, f & shape(L, [(60, 100), (194, 100), (190, 134), (170, 141), (146, 136), (120, 146), (92, 156), (62, 168)]), 5)
    tone(L, f & shape(L, [(118, 209), (134, 201), (149, 197), (147, 209), (138, 219), (127, 219)]), 7)
    tone(L, f & shape(L, [(174, 190), (184, 186), (184, 206), (177, 218), (172, 206)]), 7)
    tone(L, f & shape(L, [(140, 247), (150, 244), (160, 247), (152, 253), (142, 253)]), 7)
    # nose: bridge, tip, wing, cast shadow to the left
    tone(L, shape(L, [(155, 172), (154, 186), (154, 198), (150, 206), (156, 211), (163, 209), (161, 196), (158, 182)]), 5)
    tone(L, shape(L, [(158, 178), (164, 192), (171, 202), (168, 208), (161, 206), (159, 194)]), 7)
    tone(L, strand(L, [(161, 176), (166, 190), (172, 201), (171, 207), (164, 210)]), 4); tone(L, strand(L, [(151, 203), (150, 208), (155, 211), (163, 211)]), 4); tone(L, L.rect(155, 209, 4, 2) | L.rect(165, 208, 3, 2), 2)
    for x, y in ((110, 206), (115, 211), (121, 206), (127, 212), (133, 207), (139, 211), (177, 205), (180, 199), (157, 201)): tone(L, L.rect(x, y, 2 - y % 2, 1), 4 if x < 122 else 5)
    e = part(L, shape(L, [(80, 182), (74, 174), (64, 176), (61, 188), (66, 204), (76, 212), (83, 204)]), 'skin', 4); tone(L, e & shape(L, [(77, 184), (68, 182), (66, 192), (74, 204)]), 3); tone(L, strand(L, [(66, 184), (70, 190), (74, 196)]), 2)
    return L
@lru_cache(None)
def q_eyes(lid='calm', dx=0, dy=0, iris=1.):
    L = Layer()
    for near, x, y, w in ((1, 122, 179, 18), (0, 169, 177, 10)):
        up, dn = LID[lid]; g = 1. if near else .62; P = lambda u, v: (x + u * w, y + v * (1 if near else .94)); o = -1 if near else 1   # o: side of the outer corner
        if lid == 'shut':
            L.put(shape(L, [P(-1, 4), P(-.6, -9), P(0, -12), P(.6, -10), P(1, 3), P(0, 9)]), 'skin', S(5)); k = strand(L, [P(-1, 4), P(-.4, 8), P(.3, 9), P(1, 4)]); L.put(k | sh(k, 0, 1) | sh(k, 0, -1) & (L.xx * o > x * o), 'void', S(2)); L.put(strand(L, [P(-.8, -8), P(0, -12), P(.8, -8)]), 'skin', S(4)); continue
        a = [(1, 4), (.72, -up * .55), (.2, -up), (-.4, -up * .92), (-.85, -up * .4), (-1.02, 1), (-.66, dn * .8), (0, dn), (.62, dn * .85)]
        op = shape(L, [P(u * (1 if near else -1), v) for u, v in a]); ht = lambda d: sh(op, 0, d)
        L.put(op, 'white', S(6)); L.put(op & (L.xx < x - w * .5), 'white', S(5 if near else 6)); L.put(op & (L.xx > x + w * .45), 'white', S(7)); L.put(op & ~ht(4), 'white', S(4))
        ix, iy = x + dx * (1 if near else .6), y + dy - 1; rx, ry = 10.4 * iris * (g + .06), 12 * iris
        I = op & L.ell(ix, iy, rx, ry); L.put(I, 'void', S(2)); J = I & L.ell(ix, iy, rx - 1.3, ry - 1.4); L.put(J, 'wood', S(3))
        L.put(J & L.ell(ix, iy + 4, rx - 1.8, ry - 4), 'wood', S(4)); L.put(J & L.ell(ix, iy + 6, rx * .74, ry - 6), 'wood', S(5)); L.put(J & L.ell(ix + 1, iy + 8 * iris, rx * .5, 2.2), 'wood', S(6))
        L.put(op & L.ell(ix, iy, rx * .48, 6 * iris), 'void', S(1)); L.put(I & (L.yy < iy - ry * .55), 'void', S(2))
        q = op & ((L.rect(ix + 2, iy - 7, 5, 5) | L.rect(ix + 3, iy - 8, 3, 7)) if near else (L.rect(ix + 1, iy - 7, 3, 5) | L.rect(ix + 0, iy - 6, 5, 3))); L.put(q, 'white', S(7), .85); L.put(op & L.rect(ix - (5 if near else 3), iy + 4, 2, 2), 'white', S(5))
        out = o * (L.xx - x); k = (ht(-1) | ht(-2) | sh(op, o, -1) | (sh(op, o, -3) & (out > -w * .3)) | (sh(op, 2 * o, -2) & (out > w * .4))) & ~op & (L.yy < y + 3); L.put(k, 'void', S(2))
        if up > 8: j = ht(-6) & ~ht(-5) & (L.yy < y - 5); L.put(j, 'skin', S(4))
        else: L.put(strand(L, [P(-.8, -9), P(0, -12), P(.8, -8)]), 'skin', S(4))
        j = ht(1) & ~op & (L.yy > y + 4); L.put(j, 'skin', S(4)); L.put(j & (out > w * .25), 'skin', S(2)); L.put(sh(j, 0, 3) & (np.abs(L.xx - x) < w * .55), 'skin', S(5)); L.put(L.rect(x + (w - 2 if near else -w), y + 3, 2, 2), 'plum', S(6))
    return L
@lru_cache(None)
def q_brows(raise_=0, knit_=0):   # near brow climbs by raise_, inner ends lift by knit_ (fear)
    L = Layer()
    for near, p in ((1, [(142, 158 - knit_ - raise_ // 2), (128, 154 - raise_), (112, 153 - raise_), (99, 162 - raise_ // 2)]), (0, [(158, 153 - knit_), (167, 149 - knit_ // 2), (176, 150), (184, 155)])):
        k = lock(L, p, 7 if near else 6, .15, .7); L.put(k, 'coat', S(3)); tone(L, k & ~sh(k, 0, 1), 6 if near else 7)
    return L
@lru_cache(None)
def q_mouth(m='shut'):
    L = Layer(); x, y = 157, 229
    if m in ('shut', 'press'):
        L.put(strand(L, [(x - 13, y + 2), (x - 5, y), (x + 1, y + 1), (x + 5, y), (x + 11, y + 1 + (m == 'press'))]), 'skin', S(2)); L.put(L.rect(x - 15, y + 2, 2, 2), 'skin', S(3)); L.put(L.rect(x - 4, y + 3, 9, 2), 'skin', S(7)); L.put(strand(L, [(x - 6, y + 7), (x, y + 8), (x + 6, y + 7)]), 'skin', S(4))
    else:
        w0, w1, h = dict(small=(10, 8, 4), mid=(10, 8, 8), round=(6, 5, 7))[m]; k = L.ell(x, y + 3, 5.5, 4.6) if m == 'round' else shape(L, [(x - w0, y + 1), (x - 4, y - 2), (x + 1, y - 1), (x + 4, y - 2), (x + w1, y + 1), (x + w1 * .7, y + h - 1), (x, y + h), (x - w0 * .7, y + h - 1)])
        L.put(grow(k) & ~k, 'skin', S(3)); L.put(sh(k, 0, -1) & ~k, 'skin', S(2)); L.put(k, 'red', S(1))
        if m != 'round': L.put(k & (L.yy < y + 1 + (h > 5)), 'white', S(6))
        if h > 5: L.put(k & L.ell(x, y + h + 1, 6, 3.4), 'plum', S(5))
        L.put(L.rect(x - 4, y + h + 2, 9, 2), 'skin', S(7)); L.put(strand(L, [(x - 6, y + h + 6), (x, y + h + 7), (x + 6, y + h + 6)]), 'skin', S(4))
    return L
@cached
def q_hat():
    L = Layer(); warm = lambda x: ('wood', S(5)) if x > 172 else ('coat', S(6)) if x > 120 else ('coat', S(5)) if x > 70 else None
    hair(L, [([(50, 128), (36, 168), (40, 206), (28, 240)], 24), ([(62, 128), (50, 176), (56, 212), (46, 252)], 22), ([(76, 126), (66, 160), (70, 190), (60, 222)], 20), ([(88, 122), (84, 158), (90, 190), (84, 226)], 17),
             ([(184, 108), (190, 130), (187, 150), (194, 170)], 11)], warm)
    hair(L, [([(96, 118), (91, 142), (93, 172)], 17), ([(112, 114), (102, 130), (92, 148)], 19), ([(178, 106), (183, 122), (186, 140)], 13), ([(162, 106), (171, 122), (175, 134)], 15),
             ([(128, 110), (119, 126), (107, 136)], 18), ([(146, 108), (153, 130), (150, 152)], 18), ([(136, 110), (137, 125), (130, 136)], 14)], warm)
    d = part(L, shape(L, [(36, 126), (34, 96), (46, 62), (74, 38), (108, 28), (144, 34), (172, 56), (188, 82), (192, 108)]), 'jean', 4)
    cx = 116; hw = 82 * np.sqrt(np.clip(1 - ((116 - L.yy) / 92) ** 2, .02, 1)); ph = np.arcsin(np.clip((L.xx - cx + (116 - L.yy) * .05) / hw, -.99, .99)); sl = (L.xx - cx) * .14
    n = np.where(ph > .85, 6, np.where(ph > .05, 5, np.where(ph > -.7, 4, 3))); q = (L.yy + sl + 8 * np.sin(ph) ** 2) / 9; t = knit(ph / np.pi * 25, q); L.s[d] = S(np.clip(n + t * np.where(t > 0, ph > -.4, 1), 1, 7))[d]
    for p, w in (([(42, 104), (62, 86), (84, 84)], 6), ([(56, 60), (76, 66), (98, 58)], 5), ([(182, 92), (164, 80), (148, 82)], 5), ([(50, 80), (66, 74), (78, 76)], 4)): step(L, d & lock(L, p, w), -1)
    b = part(L, shape(L, [(30, 118), (60, 102), (100, 90), (146, 84), (180, 88), (196, 97), (199, 111), (192, 122), (168, 116), (134, 116), (96, 123), (62, 136), (38, 151), (29, 138)]), 'jean', 4)
    ph = np.arcsin(np.clip((L.xx - 114) / 88, -.99, .99)); u = (ph / np.pi * 36) % 1; n = np.where(ph > .7, 6, np.where(ph > 0, 5, np.where(ph > -.75, 4, 3))); yb = (L.yy + sl - 12 * np.sin(ph) ** 2).astype(int)
    n = n + np.where(u < .3, -2, np.where((u > .55) & (u < .8), 1, 0)) - (yb > 112) - ((yb % 5 == 0) & (u > .3)); L.s[b] = S(np.clip(n, 1, 7))[b]
    px, py = 92, 109; k = part(L, L.ell(px, py, 7, 8), 'metal', 6); L.put(L.ell(px, py, 5.4, 6.4), 'sky', S(2)); L.put(L.ell(px, py, 4.2, 5) & ~L.ell(px + 2.2, py - 1.4, 3.6, 4.2), 'glow', S(4)); tone(L, L.rect(px + 3, py - 6, 2, 2), 7)
    edge_light(L, L.yy < 230, 120); return L
@cached
def q_body():
    L = Layer(); k = part(L, shape(L, [(70, 280), (28, 296), (-14, 326), (-40, 380), (-40, 520), (250, 520), (246, 420), (232, 352), (206, 312), (160, 284)]), 'red', 4)
    tone(L, k & shape(L, [(-60, 280), (40, 280), (66, 330), (56, 400), (74, 530), (-60, 530)]), 3); tone(L, k & shape(L, [(186, 292), (214, 312), (240, 360), (256, 440), (250, 530), (226, 530), (224, 420), (206, 350)]), 5)
    coat_detail(L, k, [([(22, 320), (40, 366), (28, 440)], 12), ([(60, 360), (90, 380), (116, 382)], 10), ([(100, 336), (88, 380), (96, 450)], 9), ([(64, 418), (96, 440), (130, 446)], 11), ([(186, 336), (194, 380), (186, 440)], 8), ([(222, 350), (204, 384), (182, 398)], 9), ([(228, 410), (206, 438), (180, 450)], 9), ([(4, 350), (18, 400), (4, 460)], 10)],
                [[(14, 340), (80, 356), (150, 352)], [(176, 350), (206, 346), (228, 336)]], 43)
    a = lock(L, [(56, 336), (64, 410), (54, 520)], 5, 1); step(L, k & a, -2); step(L, k & sh(a, 4, 0) & ~a, 1); edge_light(L, k, 100)
    z = [(150, 300), (156, 360), (152, 520)]; a = strand(L, z); step(L, k & (a | sh(a, 21, 0)), -2); step(L, k & (sh(a, 3, 0) | sh(a, 18, 0)) & (L.yy % 5 < 3), 1)
    for x, y in ((164, 346), (165, 394), (164, 442)): part(L, L.ell(x, y, 5, 5), 'metal', 5); tone(L, L.rect(x + 1, y - 3, 2, 2), 7); tone(L, L.rect(x - 1, y, 2, 2), 1)
    cord(L, [(112, 318), (116, 340), (112, 362)], 4); cord(L, [(188, 314), (191, 334), (188, 350)], 5)
    fur(L, [(26, 262), (34, 292), (62, 314), (104, 328)], 28, 31, lambda x, y: 3.4); fur(L, [(216, 272), (214, 296), (200, 314), (180, 326)], 26, 32, lambda x, y: 5.2)
    def wrap(pts, y0, y1, seed, bend, dim=0):
        k = part(L, shape(L, pts), 'white', 5); ph = np.arcsin(np.clip((L.xx - 128) / 94, -.98, .98)); yc = L.yy - (L.xx - 128) * .10 + bend * np.sin(ph) ** 2; h = (yc - y0) / (y1 - y0)
        s = ph * 4.4 + h * .6 + seed; blue = (np.floor(s) % 2) == 0; t = knit(h * 4, s * 3.4); n = 5 + (ph > .05) - (ph < -.6) - (h > .62) - (h > .86) - (h < .05) - dim; n = np.clip(n + np.where(t < 0, -1, t * (ph > -.4)), 1, 7)
        L.s[k] = S(n)[k]; q = k & blue; L.m[q] = MATS['sky']; L.s[q] = S(np.clip(n, 1, 6))[q]
    wrap([(44, 268), (84, 280), (128, 288), (170, 286), (206, 274), (212, 290), (190, 308), (156, 318), (110, 316), (68, 304), (42, 286)], 282, 317, .3, 26, 1)
    wrap([(50, 230), (76, 246), (104, 258), (136, 266), (168, 262), (198, 250), (210, 264), (202, 282), (170, 294), (130, 296), (86, 288), (52, 272), (38, 250)], 264, 296, 0, 30)
    for x, y, rx, n in ((56, 292, 13, 3), (204, 296, 9, 5)):
        part(L, L.ell(x, y, rx + 3, 19), 'metal', 1); tone(L, L.ell(x - 2, y, rx - 2, 14), 2); k = part(L, L.ell(x + 4, y + 1, rx, 16), 'metal', n); L.rim(k, 1, -1, .25, -.2); L.put(L.ell(x + 4, y + 1, rx - 4, 11), 'metal', S(n - 1)); L.put(L.ell(x + 4, y + 1, rx - 4, 11) & ~L.ell(x + 4, y + 1, rx - 5.4, 9.6), 'red', S(n + 1 - (n > 4)))
    return L

# ------------------------------------------------------------------ acting
def ease(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def skin_at(L, dx, dy): return sh(L.m, int(dx), int(dy))[PAD:PAD + H, PAD:PAD + W] > 0
def mist(img, x, y, age, life=1.5, a=.46, skip=False):   # one breath: a few soft puffs that drift up and to the lamp, in hard steps
    if not 0 <= age < life: return img
    f = age / life; d = np.zeros((H, W), np.float32)
    for i in range(5):
        r = 6 + (11 + 3 * (i % 3)) * f ** .6; cx, cy = x + (10 + 9 * i) * f ** .7 + 3 * np.sin(i * 2.4 + 3 * f), y - (6 + 5 * i) * f - 3 * np.cos(i * 1.7)
        d = np.maximum(d, np.clip(1.25 - np.hypot(XX - cx, (YY - cy) * 1.35) / r, 0, 1))
    d = np.floor(d * 3 + BAYER * .8) / 3 * a * min(1, f * 6) * (1 - f) ** .8
    d = d * ~np.asarray(skip)   # breath is seen beside the face: across the skin it looks like a stain
    return (img + (np.array((186, 206, 208)) - img) * np.clip(d, 0, 1)[..., None]).astype(np.uint8)
def motes(img, t, n=9, seed=4):   # dust in the lamp light
    r = np.random.default_rng(seed); p = r.random((n, 4))
    for a, b, c, e in p:
        x, y = int((a * W + 6 * np.sin(t * (.4 + c) + 9 * e) + 4 * t) % W), int((b * 300 + 30 - 5 * t * (c + .3)) % 330); img[y, x] = np.minimum(255, img[y, x] * .5 + np.array((120, 96, 58)) * (.6 + .4 * np.sin(t * 1.3 + 7 * e)))
    return img
_m = {}
def lay(fn, *a):   # painted layers stay in memory after the first frame
    k = (fn, a)
    if k not in _m: _m[k] = fn(*a)
    return _m[k]
FALL = np.where(((XX - 178) / 205) ** 2 + ((YY - 230) / 178) ** 2 < 1, 1, .81).astype(np.float32)   # edge of the lamp pool on the coat, one clean step: the face stays the brightest thing
def shot_glance(t, T):   # stiff; only the eyes go over to the stranger, then a swallow
    p = t / T; fl = 1 + .02 * np.sin(t * 9) + .012 * np.sin(t * 23)
    go = ease((p - .30) / .13); dx = round(-1 * ease((p - .20) / .06) * (1 - go) + 9 * go - 1 * ease((p - .47) / .06)); fear = p > .47
    lid = 'half' if .245 < p < .275 or .285 < p < .30 else 'shut' if .275 <= p <= .285 else 'calm'
    sw = np.interp(p, [.60, .66, .71, .76, .82], [0, -1, 2, 1, 0]); br = round(.5 + .5 * np.sin(t * 2.6))
    pool = lamp(262, 70, 330, 1.05 * fl); li = .50 + pool * .75; d = 5 * (p - .5)
    hy = round(max(0, sw)); G = 19; img = compose([(lay(bg_woods, 11), d * .4, 0, .75), (lay(bg_boards), d, 0, li), (lay(f_back), 0, G + br, fl), (lay(f_head), 0, G + hy, fl), (f_eyes(lid, dx, 0, .9 if fear else 1.), 0, G + hy, fl), (f_brows('uneasy' if fear else 'calm'), 0, G + hy, fl),
                                          (f_mouth('press' if .6 < p < .78 else 'uneasy' if fear else 'calm'), 0, G + hy, fl), (lay(f_hat), 0, G + hy, fl), (lay(f_body), 0, G + br - round(sw * .6), fl * FALL)])
    for b0 in (-.7, .95, 2.6, 4.2): img = mist(img, CX + 48, 226 + G, t - b0, a=.75, skip=skin_at(lay(f_head), 0, G + hy))
    return motes(img, t)
TALK = ((.80, 'small'), (.98, 'shut'), (1.08, 'small'), (1.20, 'mid'), (1.34, 'press'), (1.44, 'small'), (1.62, 'shut'), (1.74, 'small'), (1.92, 'shut'), (2.02, 'round'), (2.14, 'small'), (2.24, 'round'), (2.36, 'small'), (2.54, 'shut'), (2.72, 'small'))   # "what happens when there's only one", barely voiced (3.10 s version)
def shot_ask(t, T):   # turned to the stranger: the question, one brow up, then the fear arrives with the words "only one"
    q = t * 3.1 / T; fl = 1 + .02 * np.sin(t * 9) + .012 * np.sin(t * 23); fear = ease((q - 2.0) / .45); m = ([k for a, k in TALK if a <= q] or ['shut'])[-1]
    lid = 'shut' if .36 < q < .43 else 'half' if .30 < q < .50 else 'wide' if fear > .5 else 'calm'
    rs = round(np.interp(q, [.62, .72, .92, 1.06], [0, -1, 7, 6])); br = round(.5 + .5 * np.sin(t * 2.8)); dx = 5 + (q > 1.7) + (2.6 < q < 2.8); lean = round(np.interp(q, [2.0, 2.12, 2.6, 2.8], [0, 1, -2, -2]))   # a small pull back
    pool = lamp(276, 60, 330, 1.05 * fl); d = 6 * (t / T - .5); G = 12
    img = compose([(lay(bg_woods, 23, .02), -d, 0, .72 + pool * .5), (lay(q_back), 0, G + br, fl), (lay(q_head), lean, G, fl), (q_eyes(lid, dx, 0, round(1 - .2 * fear, 2)), lean, G, fl), (q_brows(rs, round(5 * fear)), lean, G, fl), (q_mouth(m), lean, G, fl), (lay(q_hat), lean, G, fl), (lay(q_body), 0, G + br, fl * FALL)])
    for b0 in (-.6, .86, 1.8, 2.72, 3.8): img = mist(img, 172 + lean, 234 + G, t - b0, 1.3, skip=skin_at(lay(q_head), lean, G))
    return motes(img, t, seed=8)

# ------------------------------------------------------------------ whole figures
EYE_S = dict(calm=('KKKK', 'WDLW', 'WDDW', 'WDDW', '.AA.'), scared=('KKKKK', 'WWWWW', 'WDLWW', 'WDDWW', 'WWWWW', '.SSS.'), look=('KKKK', 'WWDL', 'WWDD', 'WWDD', '..AA'), up=('KKKK', 'WDLW', 'WDDW', 'WWWW', '.SS.'),
             reach=('KKKK', 'WWWW', 'LDWW', 'DDWW', 'WWWW', '.SS.'), alone=('KKKK', 'WWDL', 'WWDD', 'WWWW', 'WWWW', '.SS.'))
TURN, FEAR = dict(look=5, reach=-5, alone=4), ('scared', 'reach', 'alone')   # head turn in pixels; frightened faces
EYE_L = dict(calm=('.KKKK.', 'KKKKKK', 'WDDLLW', 'WDDLLW', 'WDDDDW', 'WDBBDW', '.BAAB.'))
EK = dict(K=('void', 2), W=('white', 6), D=('wood', 1), L=('white', 7, .8), B=('wood', 4), A=('wood', 5), S=('skin', 4))
def head(L, x, y, s, pose='calm'):   # x middle of the skull, y chin; s = 1 seated size (face 20 px wide), 1.3 standing size
    tr = TURN.get(pose, 0); u = -3 if pose == 'up' else 0; q = lambda pts: L.poly([(x + a * s, y + b * s) for a, b in pts]); fx = x + tr
    k = part(L, q([(-5, -6), (6, -6), (7, 5), (-6, 5)]), 'skin', 3)
    for sd in (-1, 1):   # hair hanging beside and behind the face
        k = part(L, q([(sd * 6, -22), (sd * 13, -20), (sd * 14, -10), (sd * 12, -2), (sd * 14, 3), (sd * 9, 1), (sd * 7, -8)]), 'coat', 4); tone(L, k & ~sh(k, -1, 0), 5 if sd < 0 else 6)
        if sd > 0: L.put(k & ~sh(k, -1, 0) & ((L.yy.astype(int) % 7) < 5), 'wood', S(5))
    if tr > 0: L.put(q([(8, -21), (16, -21), (16, 4), (8, 4)]) & (L.m == MATS['coat']), 'coat', S(3))
    f = part(L, q([(-10 + tr * .3, -20), (-10 + tr * .3, -8 + u), (-7 + tr * .6, -2 + u), (-2 + tr, 0 + u), (3 + tr * .8, 0 + u), (7 + tr * .7, -3 + u), (10 + tr * .3, -8 + u), (10 + tr * .3, -20)]), 'skin', 6)
    tone(L, f & (L.xx < x - 5 * s + tr), 5); tone(L, f & (L.xx < x - 8 * s + tr), 4); tone(L, f & (L.yy < y - 14 * s + u), 5); tone(L, f & L.rect(fx + 4 * s, y - 8 * s + u, 4 * s, 3 * s), 7)
    E, big = (EYE_L['calm'], 1) if s > 1.1 else (EYE_S[pose], 0); ey = round(y - 13 * s + u - (pose in FEAR)); w = len(E[0]); gap = 7 if big else 5 if pose != 'scared' else 4
    ex = [round(fx + .5 - gap / 2 - w), round(fx + .5 + gap / 2)]
    for i, X in enumerate(ex):
        far = tr and i == (tr > 0); X += (tr < 0) * (i == 0)
        bmp(L, X, ey, ([a[:3] for a in E] if tr > 0 else [a[1:] for a in E]) if far else E, EK); b = ey - (3 if big else 2)   # turned head: the far eye is narrower
        L.put(L.rect(X, b, 3 if far else w, 1), 'coat', S(3))
        if big: L.put(L.rect(X + 1, b - 1, w - 2, 1), 'coat', S(4))
        if pose in FEAR or tr: c = X + (w - 2 if i == 0 else 0); L.put(L.rect(c, b, 2, 1), 'skin', S(5)); L.put(L.rect(c, b - 1, 2, 1), 'coat', S(3))   # inner ends up
    if tr: o = 1 if tr > 0 else -1; e = part(L, L.poly([(x - 10 * o, y - 13), (x - 7 * o, y - 13), (x - 7 * o, y - 7), (x - 9 * o, y - 7)]), 'skin', 4 if o > 0 else 6); L.put(L.rect(x - 9 * o, y - 11, 1, 3), 'skin', S(3 if o > 0 else 4))
    L.put(L.rect(fx + (tr > 0) * 2 - (tr < 0) * 2, y - 7 * s + u, 2, 1), 'skin', S(4)); my = round(y - 4 * s + u)
    if pose in FEAR: L.put(L.rect(fx - 1, my - 1, 4, 3 - (pose == 'alone')), 'red', S(1)); L.put(L.rect(fx - 1, my - 1, 4, 1), 'skin', S(2))
    else: L.put(L.rect(fx - 2 * s + 1, my, 3 * s + 1, 1), 'skin', S(2))
    for sd in (-1, 1): L.put(L.rect(fx + sd * 7 * s - 1, y - 7 * s + u, 2, 1), 'plum', S(6 + (sd > 0)))
    hb = tr * .5; hu = u * .3
    for a, b, c, d in ((-9, -10, -11, 5), (-5, -7, -15, 5), (-1, -1, -13, 5), (4, 6, -16, 5), (9, 10, -11, 4)):   # fringe
        k = q([(a - d / 2 + hb, -20 + hu), (a + d / 2 + hb, -20 + hu), (b + hb, c + hu)]); L.put(k, 'coat', S(3 if a < 3 else 4)); tone(L, k & ~sh(k, -1, 0), 5 if a < 3 else 6)
    bk = -2 if pose == 'up' else 0; d = part(L, q([(-13 + bk, -22), (-12 + bk, -29 - bk), (-8 + bk, -34 - 2 * bk), (-2 + bk, -36 - 2 * bk), (5 + bk, -35 - 2 * bk), (10 + bk, -31 - bk), (13, -22)]), 'jean', 4)
    ph = (L.xx - x) / (13 * s); n = np.where(ph > .55, 6, np.where(ph > 0, 5, np.where(ph > -.6, 4, 3))); t = np.where((L.xx.astype(int) + 60) % 3 == 0, -1, 0) + np.where(((L.yy.astype(int) + (L.xx.astype(int) + 60) % 3) % 4 == 0), -1, 0); L.s[d] = S(np.clip(n + t, 1, 7))[d]
    v = bk; b = part(L, q([(-14, -24 + v), (-6, -26 + v * 1.5), (6, -26 + v * 1.5), (14, -24 + v), (14, -19 + v), (6, -20 + v * 1.5), (-6, -20 + v * 1.5), (-14, -18 + v)]), 'jean', 4); L.s[b] = S(np.clip(n + np.where((L.xx.astype(int) + 60) % 3 == 0, -2, 0), 1, 7))[b]
    a, c = round(x - 7 * s + tr), round(y - 23 * s); bmp(L, a, c, ('.M.', 'MGM', '.M.') if not big else ('.MM.', 'MGKM', 'MGGM', '.MM.'), dict(M=('metal', 6), G=('glow', 5), K=('sky', 1)))
def cuff(L, x, y, rx, ry, n):   # small fur cuff: a round clump with a lit top and a ragged lower edge
    k = part(L, L.ell(x, y, rx, ry), 'white', n); tone(L, k & ~L.ell(x + 1.5, y - 1.5, rx, ry), n - 1); tone(L, k & L.ell(x + 1.5, y - 1.5, rx * .5, ry * .45), n + 1)
    for i in range(-int(rx) + 1, int(rx), 2): L.put(L.rect(x + i, y + ry - abs(i) * .25, 1, 2), 'white', S(n - (i < 0)))
def scarf_s(L, x, y, w, h):   # small scarf: two rolls with slanted stripes
    for j, (yy, ww) in enumerate(((y + h * .45, w * .96), (y, w))):
        k = part(L, L.poly([(x - ww, yy), (x - ww * .5, yy + h * .22), (x + ww * .5, yy + h * .22), (x + ww, yy), (x + ww * 1.05, yy + h * .4), (x + ww * .5, yy + h * .72), (x - ww * .5, yy + h * .72), (x - ww * 1.05, yy + h * .4)]), 'white', 5)
        tone(L, k & (L.xx > x + 2), 6); tone(L, k & (L.xx < x - ww * .6), 4); q = k & (((L.xx + L.yy * .5 + j * 3 + 200) % (w * .62)) < w * .3); L.m[q] = MATS['sky']; step(L, k & ~sh(k, 0, -1), -2); step(L, k & (((L.xx + 2 * L.yy + 200).astype(int) % 4) == 0), -1)
@lru_cache(None)
def _seated(pose):
    L = Layer(); x = 100; up = 2 if pose == 'scared' else 0
    for sd in (-1, 1):   # shins, cuffs, sneakers, then thighs coming towards us
        kx = x + sd * 10; k = part(L, L.poly([(kx - 4, 334), (kx + 4, 334), (kx + 5, 355), (kx - 5, 355)]), 'jean', 4); tone(L, k & (L.xx > kx + 1), 5); tone(L, k & (L.xx < kx - 3), 3); step(L, k & (L.yy < 344), -1)
        for y in (347, 351): step(L, k & L.line([(kx - 3, y), (kx + 1, y + 2)], 1), -1)
        k = part(L, L.poly([(kx - 5, 352), (kx + 5, 352), (kx + 5, 355), (kx - 5, 355)]), 'jean', 6)
        k = part(L, L.poly([(kx - 5, 356), (kx + 4, 356), (kx + 5 + (sd > 0) * 2, 359), (kx + 5 + (sd > 0) * 2, 362), (kx - 6 - (sd < 0) * 1, 362), (kx - 6 - (sd < 0), 359)]), 'white', 5); tone(L, k & (L.xx > kx), 6); tone(L, k & (L.yy >= 361), 7); L.put(L.rect(kx - 6, 360, 12, 1), 'red', S(4)); L.put(L.rect(kx - 1, 357, 3, 1) | L.rect(kx - 2, 359, 4, 1), 'white', S(2))
        k = part(L, L.poly([(x + sd * 1, 321), (x + sd * 13, 321), (x + sd * 18, 332), (x + sd * 17, 339), (x + sd * 13, 341), (x + sd * 6, 341), (x + sd * 3, 337)]), 'jean', 5); tone(L, k & (L.xx < kx - 2), 4); tone(L, k & (L.yy > 336), 4); tone(L, k & (L.yy > 338), 3)   # thighs come at us: lit top, dark under the knee
        tone(L, k & (L.yy == 334) & (np.abs(L.xx - kx) < 5), 6); tone(L, k & (L.yy < 327), 3)
    k = L.rect(107, 331, 7, 6); L.put(k, 'red', S(5)); tone(L, k & (L.xx < 110), 4)   # patched knee
    for a, b in ((106, 331), (106, 334), (114, 332), (114, 335), (108, 337), (111, 337), (109, 330), (112, 330)): L.put(L.rect(a, b, 1, 1), 'paper', S(6))
    k = part(L, L.poly([(x - 13, 290 - up), (x - 7, 285 - up), (x + 7, 285 - up), (x + 13, 290 - up), (x + 15, 318), (x + 16, 326), (x + 4, 328), (x - 4, 328), (x - 16, 326), (x - 15, 318)]), 'red', 4)
    tone(L, k & (L.xx < x - 7), 3); tone(L, k & (L.xx > x + 6), 5); L.put(L.rect(x, 296, 1, 34), 'red', S(1)); L.put(L.rect(x + 2, 296, 1, 34) & (L.yy % 3 < 2), 'red', S(6))
    for p in ([(x - 6, 306), (x - 9, 316), (x - 7, 326)], [(x + 6, 304), (x + 9, 316), (x + 6, 327)]): step(L, k & L.line(p, 1), -2)
    for y in (302, 312): L.put(L.rect(x - 2, y, 2, 2), 'metal', S(6))
    for sd in (-1, 1):   # sleeves folded to the lap
        k = part(L, L.poly([(x + sd * 10, 289 - up), (x + sd * 15, 292 - up), (x + sd * 18, 304), (x + sd * 17, 313), (x + sd * 8, 323), (x + sd * 4, 318), (x + sd * 10, 309), (x + sd * 10, 300)]), 'red', 5 if sd > 0 else 3)
        tone(L, k & ~sh(k, -1, 1), 6 if sd > 0 else 4); step(L, k & (L.line([(x + sd * 16, 306), (x + sd * 11, 309)], 1) | L.line([(x + sd * 16, 311), (x + sd * 12, 312)], 1)), -2)
        cuff(L, x + sd * 8, 320, 4, 4, 5 if sd > 0 else 4)
    k = part(L, L.poly([(x - 5, 320), (x + 4, 319), (x + 6, 324), (x + 2, 329), (x - 3, 329), (x - 6, 325)]), 'skin', 6); tone(L, k & (L.xx < x - 1), 5)
    for a in ((x - 3, 323), (x, 324), (x + 3, 323)): L.put(L.rect(a[0], a[1], 1, 4), 'skin', S(4))
    fur(L, [(x - 16, 293 - up), (x - 13, 287 - up), (x - 6, 283 - up), (x + 6, 283 - up), (x + 13, 287 - up), (x + 16, 293 - up)], 10, 5, lambda a, b: 3.5 + .9 * (a > x), 5, 2.2)
    k = part(L, L.poly([(x - 9, 296 - up), (x - 3, 296 - up), (x - 3, 313 - up), (x - 9, 312 - up)]), 'white', 5); q = k & (((L.yy + up).astype(int) - 296) % 8 >= 4); L.m[q] = MATS['sky']; tone(L, k & (L.xx < x - 7), 4)   # scarf tail
    for a in (x - 9, x - 7, x - 5, x - 3): L.put(L.rect(a, 313 - up, 1, 3), 'white', S(5))
    head(L, x, 287 - (1 if pose == 'scared' else 0), 1, pose); scarf_s(L, x, 284 - up, 12, 11)
    for sd in (-1, 1): k = part(L, L.ell(x + sd * 12, 293 - up, 2.6, 3.6), 'metal', 5 if sd > 0 else 3); L.put(L.rect(x + sd * 12, 292 - up, 1, 3), 'red', S(5))
    return ink(L)
def seated(pose='calm'): return _seated(pose).copy()
@lru_cache(None)
def _bag():
    L = Layer(); k = part(L, L.poly([(70, 344), (73, 336), (78, 333), (85, 333), (89, 337), (91, 345), (91, 363), (69, 363)]), 'leaf', 4); tone(L, k & (L.xx > 84), 5); tone(L, k & (L.xx < 73), 3); tone(L, k & (L.yy > 359), 3)
    k = part(L, L.poly([(71, 337), (79, 334), (89, 337), (90, 345), (80, 348), (70, 345)]), 'leaf', 5); tone(L, k & (L.xx > 82), 6); tone(L, k & (L.yy > 344), 4)
    q = part(L, L.rect(74, 351, 13, 9), 'leaf', 5); tone(L, q & (L.yy < 353), 6); tone(L, q & (L.xx < 77), 4)
    for x in (76, 84): L.put(L.rect(x, 342, 2, 9), 'wood', S(4)); L.put(L.rect(x, 347, 2, 2), 'metal', S(7))
    L.put(strand(L, [(77, 334), (80, 330), (83, 334)]), 'leaf', S(3)); L.put(L.rect(81, 355, 3, 3), 'red', S(5)); L.put(L.rect(82, 356, 1, 1), 'white', S(7)); return ink(L)
def bag(): return _bag().copy()
@lru_cache(None)
def _standing():
    L = Layer(); x = 135; g = part(L, L.poly([(x - 24, 292), (x - 14, 284), (x + 14, 284), (x + 24, 292), (x + 26, 334), (x - 26, 334)]), 'leaf', 3); tone(L, g & (L.xx > x + 18), 5)   # backpack behind
    for sd in (-1, 1):
        kx = x + sd * 9; k = part(L, L.poly([(x + sd * 1, 334), (x + sd * 17, 334), (x + sd * 17, 362), (kx + sd * 7, 386), (kx - sd * 7, 386), (x + sd * 2, 362)]), 'jean', 4); tone(L, k & (L.xx > kx + 2), 5); tone(L, k & (L.xx < kx - 4), 3)
        for p in ([(kx - 5, 350), (kx + 3, 353)], [(kx - 4, 364), (kx + 4, 361)], [(kx - 5, 374), (kx + 2, 377)], [(kx - 3, 380), (kx + 5, 378)]): step(L, k & L.line(p, 1), -1); step(L, k & L.line([(a, b + 1) for a, b in p], 1), 1)
        k = part(L, L.rect(kx - 8, 382, 16, 5), 'jean', 6); tone(L, k & (L.xx < kx - 3), 5); step(L, k & (L.xx.astype(int) % 4 == 0), -1)
        k = part(L, L.poly([(kx - 7, 388), (kx + 6, 388), (kx + 7 + 3 * (sd > 0), 394), (kx + 7 + 3 * (sd > 0), 399), (kx - 8 - 3 * (sd < 0), 399), (kx - 8 - 3 * (sd < 0), 394)]), 'white', 5); tone(L, k & (L.xx > kx), 6); tone(L, k & (L.yy >= 397), 7); L.put(k & (L.yy == 396), 'red', S(4))
        for y in (389, 391, 393): L.put(L.rect(kx - 3, y, 6, 1), 'white', S(3)); L.put(L.rect(kx - 1, y, 2, 1), 'white', S(7))
    k = L.rect(x + 5, 352, 10, 9); L.put(k, 'red', S(5)); tone(L, k & (L.xx < x + 9), 4); L.put((grow(k) & ~k) & ((L.xx + L.yy).astype(int) % 3 > 0), 'paper', S(6))
    k = part(L, L.poly([(x - 18, 291), (x - 9, 284), (x + 9, 284), (x + 18, 291), (x + 20, 318), (x + 22, 343), (x + 2, 345), (x - 22, 343), (x - 20, 318)]), 'red', 4); tone(L, k & (L.xx < x - 10), 3); tone(L, k & (L.xx > x + 9), 5)
    L.put(L.rect(x + 1, 298, 1, 48), 'red', S(1)); L.put(L.rect(x + 4, 298, 1, 48) & (L.yy % 4 < 3), 'red', S(6)); step(L, k & (L.yy > 340), -1)
    for y in (304, 316, 328): L.put(L.rect(x - 2, y, 3, 3), 'metal', S(6)); L.put(L.rect(x - 1, y + 1, 1, 1), 'metal', S(1))
    for sd in (-1, 1):
        q = part(L, L.poly([(x + sd * 6, 322), (x + sd * 17, 322), (x + sd * 18, 336), (x + sd * 6, 336)]), 'red', 5 if sd > 0 else 4); step(L, q & (L.yy < 326), 1); step(L, q & (L.yy.astype(int) == 326), -2)
        L.put(L.poly([(x + sd * 11, 288), (x + sd * 15, 290), (x + sd * 15, 322), (x + sd * 11, 322)]), 'leaf', S(5 if sd > 0 else 4)); L.put(L.rect(x + sd * 13 - 2, 308, 5, 3), 'metal', S(6))
        k = part(L, L.poly([(x + sd * 15, 289), (x + sd * 21, 293), (x + sd * 27, 312), (x + sd * 28, 330), (x + sd * 20, 331), (x + sd * 18, 312)]), 'red', 5 if sd > 0 else 3); tone(L, k & ~sh(k, -2, 1), 6 if sd > 0 else 4)
        for y in (308, 315, 322): step(L, k & L.line([(x + sd * 19, y + 2), (x + sd * 26, y)], 1), -2)
        h = part(L, L.poly([(x + sd * 20, 334), (x + sd * 28, 334), (x + sd * 29, 340), (x + sd * 28, 346), (x + sd * 25, 348), (x + sd * 21, 347), (x + sd * 19, 341)]), 'skin', 6 if sd > 0 else 5); tone(L, h & (L.yy < 337), 4)
        for a, b in ((22, 6), (25, 7)): step(L, h & L.rect(x + sd * a, 341, 1, b), -2)   # fingers
        cuff(L, x + sd * 24, 332, 6, 4, 5 if sd > 0 else 4)
    fur(L, [(x - 21, 297), (x - 17, 288), (x - 8, 283), (x + 8, 283), (x + 17, 288), (x + 21, 297)], 13, 6, lambda a, b: 3.6 + 1.1 * (a > x), 6, 2.2)
    k = part(L, L.poly([(x - 14, 296), (x - 5, 297), (x - 5, 325), (x - 14, 324)]), 'white', 5); q = k & ((L.yy.astype(int) - 296) % 12 >= 6); L.m[q] = MATS['sky']; tone(L, k & (L.xx < x - 11), 4); step(L, k & (((L.xx + 2 * L.yy).astype(int) % 4) == 0), -1)
    for a in range(x - 14, x - 4, 2): L.put(L.rect(a, 325, 1, 4), 'white', S(5))
    head(L, x, 283, 1.3); scarf_s(L, x, 279, 16, 15)
    for sd in (-1, 1): part(L, L.ell(x + sd * 16, 291, 3.4, 5), 'metal', 5 if sd > 0 else 3); L.put(L.rect(x + sd * 16, 289, 1, 5), 'red', S(5))
    return ink(L)
def standing(): return _standing().copy()
@lru_cache(None)
def _standing_wide(pose):   # the seated Wren on their feet, same scale: feet y 363, centred x 118
    L = Layer(); x = 118; reach = pose == 'reach'
    for sd in (-1, 1):
        kx = x + sd * 7 - 3 * (reach and sd < 0); k = part(L, L.poly([(x + sd * 1, 314), (x + sd * 13, 314), (kx + sd * 6, 336), (kx + sd * 5, 356), (kx - sd * 5, 356), (kx - sd * 5, 336)]), 'jean', 4); tone(L, k & (L.xx > kx + 1), 5); tone(L, k & (L.xx < kx - 3), 3); tone(L, k & (L.yy < 324), 3)
        for p in ([(kx - 4, 332), (kx + 2, 334)], [(kx - 3, 343), (kx + 3, 341)], [(kx - 4, 349), (kx + 1, 351)]): step(L, k & L.line(p, 1), -1); step(L, k & L.line([(a, b + 1) for a, b in p], 1), 1)
        part(L, L.rect(kx - 5, 353, 11, 3), 'jean', 6); l, m = (sd < 0), (sd > 0) * 2
        k = part(L, L.poly([(kx - 5, 356), (kx + 4, 356), (kx + 5 + m, 359), (kx + 5 + m, 362), (kx - 6 - l, 362), (kx - 6 - l, 359)]), 'white', 5); tone(L, k & (L.xx > kx), 6); tone(L, k & (L.yy >= 361), 7); L.put(L.rect(kx - 6, 360, 12, 1), 'red', S(4)); L.put(L.rect(kx - 1, 357, 3, 1) | L.rect(kx - 2, 359, 4, 1), 'white', S(2))
    k = L.rect(x + 5, 329, 7, 6); L.put(k, 'red', S(5)); tone(L, k & (L.xx < x + 8), 4)   # patched knee
    for a, b in ((4, 329), (4, 332), (12, 330), (12, 333), (6, 335), (9, 335), (7, 328), (10, 328)): L.put(L.rect(x + a, b, 1, 1), 'paper', S(6))
    k = part(L, L.poly([(x - 13, 281), (x - 7, 276), (x + 7, 276), (x + 13, 281), (x + 14, 306), (x + 16, 322), (x + 2, 324), (x - 16, 322), (x - 14, 306)]), 'red', 4)
    tone(L, k & (L.xx < x - 7), 3); tone(L, k & (L.xx > x + 6), 5); L.put(L.rect(x, 287, 1, 37), 'red', S(1)); L.put(L.rect(x + 2, 287, 1, 37) & (L.yy % 3 < 2), 'red', S(6)); step(L, k & (L.yy > 320), -1)
    for p in ([(x - 5, 298), (x - 8, 308), (x - 6, 318)], [(x + 5, 296), (x + 8, 308), (x + 6, 318)]): step(L, k & L.line(p, 1), -2)
    for y in (293, 303, 313): L.put(L.rect(x - 2, y, 2, 2), 'metal', S(6))
    for sd in (-1, 1):
        if sd < 0 and reach:   # arm stretched out after the bus, fingers spread
            h = L.poly([(x - 36, 278), (x - 44, 278), (x - 44, 287), (x - 36, 287)]) | L.rect(x - 50, 278, 8, 3) | L.rect(x - 52, 281, 9, 3) | L.rect(x - 49, 284, 7, 3) | L.line([(x - 40, 278), (x - 43, 274)], 2)
            part(L, h, 'skin', 6); tone(L, h & (L.yy > 285), 5); tone(L, h & (L.xx > x - 40), 5)   # one solid hand: the gaps between fingers are skin shadow, not contour
            for y, a in ((280, 50), (283, 49)): tone(L, L.rect(x - a, y, 6, 1), 4)
            k = part(L, L.poly([(x - 8, 279), (x - 14, 278), (x - 34, 277), (x - 35, 287), (x - 16, 292), (x - 9, 294)]), 'red', 4); tone(L, k & ~sh(k, 0, 2), 5); tone(L, k & ~sh(k, 0, -3), 3)
            for a in (18, 24, 30): step(L, k & L.line([(x - a, 281), (x - a + 2, 288)], 1), -2)
            cuff(L, x - 35, 282, 4, 5, 5); continue
        k = part(L, L.poly([(x + sd * 9, 280), (x + sd * 14, 283), (x + sd * 18, 297), (x + sd * 18, 312), (x + sd * 12, 313), (x + sd * 11, 298)]), 'red', 5 if sd > 0 else 3); tone(L, k & ~sh(k, -1, 1), 6 if sd > 0 else 4)
        for y in (296, 302, 308): step(L, k & L.line([(x + sd * 12, y + 1), (x + sd * 17, y)], 1), -2)
        h = part(L, L.poly([(x + sd * 13, 314), (x + sd * 18, 314), (x + sd * 19, 319), (x + sd * 17, 323), (x + sd * 13, 322)]), 'skin', 6 if sd > 0 else 5); step(L, h & L.rect(x + sd * 16, 319, 1, 4), -2); cuff(L, x + sd * 15, 313, 4, 3, 5 if sd > 0 else 4)
    fur(L, [(x - 16, 284), (x - 13, 278), (x - 6, 274), (x + 6, 274), (x + 13, 278), (x + 16, 284)], 10, 5, lambda a, b: 3.5 + .9 * (a > x), 5, 2.2)
    k = part(L, L.poly([(x - 9, 287), (x - 3, 287), (x - 3, 304), (x - 9, 303)]), 'white', 5); q = k & ((L.yy.astype(int) - 287) % 8 >= 4); L.m[q] = MATS['sky']; tone(L, k & (L.xx < x - 7), 4)
    for a in (x - 9, x - 7, x - 5, x - 3): L.put(L.rect(a, 304, 1, 3), 'white', S(5))
    head(L, x, 277, 1, pose); step(L, (L.m == MATS['skin']) & (L.yy < 280) & (L.xx > x - 14), -1); scarf_s(L, x, 275, 12, 11)   # nearer to the lamp than the seat: one step down keeps the face planes
    for sd in (-1, 1): part(L, L.ell(x + sd * 12, 284, 2.6, 3.6), 'metal', 5 if sd > 0 else 3); L.put(L.rect(x + sd * 12, 283, 1, 3), 'red', S(5))
    return ink(L)
def standing_wide(pose='alone'): return _standing_wide(pose).copy()   # 'reach' or 'alone'

@cached
def back():   # from behind, on his feet, arms stiff at his sides: x 50, waist-high behind a bench at y 400
    L = Layer(); x = 50; g = streaks(L.m.shape, 3, 4, 12, 0)
    for d in (-1, 1): k = L.poly([(x + d, 400), (x + d * 17, 400), (x + d * 15, 500), (x + d * 3, 500)]); L.put(k, 'jean', .5); L.rim(k, 1, -1, .16, -.2)
    k = L.poly([(x - 12, 351), (x + 12, 351), (x + 21, 357), (x + 22, 374), (x + 20, 390), (x + 23, 412), (x - 23, 412), (x - 20, 390), (x - 22, 374), (x - 21, 357)]); L.put(k, 'red', np.clip(.56 + .008 * (L.xx - x) + .05 * g, 0, 1)); L.rim(k, 1, -1, .2, -.22)
    for a in ([(x, 378), (x + 1, 412)], [(x - 13, 372), (x - 11, 385)], [(x + 12, 370), (x + 10, 384)], [(x - 9, 393), (x - 12, 408)], [(x + 8, 394), (x + 12, 406)]): L.add(L.line(a, 1), -.18)
    k = L.rect(x - 20, 388, 41, 3); L.add(k, -.16); L.add(L.rect(x - 20, 391, 41, 1), .14)                       # waist cord
    for d in (-1, 1):
        k = L.poly([(x + d * 17, 354), (x + d * 25, 359), (x + d * 29, 376), (x + d * 29, 393), (x + d * 20, 393), (x + d * 20, 376)]); L.put(k, 'red', np.clip((.62 if d > 0 else .46) + .05 * g, 0, 1)); L.rim(k, 1, -1, .2, -.28)
        for y in (371, 380): L.add(L.line([(x + d * 21, y), (x + d * 27, y + 3)], 1), -.16)
        k = L.rect(x + d * 25 - 5, 390, 10, 4); L.put(k, 'red', .36 if d < 0 else .48); k = L.ell(x + d * 24, 398, 4, 5); L.put(k, 'skin', .56 + .06 * d); L.rim(k, 1, -1, .14, -.24)
        for q in (-1, 1): L.add(L.rect(x + d * 24 + q, 399, 1, 4), -.16)                                           # fists
    k = L.poly([(x - 17, 355), (x + 17, 355), (x + 13, 370), (x + 4, 378), (x - 4, 378), (x - 13, 370)]); L.put(k, 'red', np.clip(.60 + .008 * (L.xx - x), 0, 1)); L.rim(k, 1, 1, .12, -.24); L.add(L.line([(x, 362), (x, 377)], 1), -.16)   # hood hanging down
    for i in range(-19, 20):                                                                                        # its fur edge, seen from outside: a thin rim
        y = round(356 - 5 * (i / 19) ** 2); L.put(L.rect(x + i, y, 1, 3 + (i // 2) % 2), 'white', float(np.clip(.66 + .008 * i, 0, 1)))
    for i in range(-13, 14): L.put(L.rect(x + i, 343 + (i * i) // 70, 1, 12), 'white' if (i + 16) // 5 % 2 else 'jean', .66 + .01 * i)   # striped scarf
    L.add(L.rect(x - 14, 344, 29, 4), -.2); k = L.poly([(x + 3, 352), (x + 11, 352), (x + 12, 381), (x + 4, 381)]); L.put(k, 'white', .68); L.put(k & (((L.yy - 352) // 5) % 2 == 1), 'jean', .66); L.rim(k, 1, 0, .14, -.2)   # its end hangs down the back
    for i in range(4, 12, 2): L.put(L.rect(x + i, 382, 1, 3), 'white', .6)
    for d in (-1, 1): k = L.ell(x + d * 17, 348, 4, 6); L.put(k, 'metal', .60 + .08 * d); L.rim(k, 1, -1, .24, -.25)   # headphones round the neck
    k = L.poly([(x - 14, 322), (x + 14, 322), (x + 16, 332), (x + 14, 341), (x + 9, 345), (x + 1, 347), (x - 8, 345), (x - 14, 341), (x - 16, 332)]) | L.line([(x + 14, 338), (x + 17, 343)], 1) | L.line([(x - 14, 338), (x - 17, 342)], 1)
    L.put(k, 'coat', np.clip(.56 + .014 * (L.xx - x) + .14 * g, 0, 1)); L.rim(k, 1, 0, .24, -.2)
    for a in ([(x - 7, 328), (x - 9, 341)], [(x, 328), (x - 1, 344)], [(x + 6, 328), (x + 8, 342)]): L.add(L.line(a, 1), .2)   # hair down to the nape
    k = L.ell(x, 323, 15, 17) & (L.yy <= 324); L.put(k, 'jean', np.clip(.60 + .013 * (L.xx - x) + .04 * g, 0, 1)); L.rim(k, 1, -1, .2, -.2); L.add(L.line([(x - 6, 309), (x - 9, 318)], 1) | L.line([(x + 4, 308), (x + 6, 318)], 1), -.12)
    k = L.rect(x - 16, 319, 33, 8); L.put(k, 'jean', np.clip(.68 + .01 * (L.xx - x), 0, 1)); L.rim(k, 1, -1, .14, -.2)
    for i in range(-14, 16, 3): L.add(L.rect(x + i, 320, 1, 6), -.16)
    return outline(L)

# ------------------------------------------------------------------ Part 2: "Now there are two"
def tilt(L, deg, px, py):   # lean a painted layer back round (px, py): three whole-pixel shears, so every pixel stays the pixel that was painted
    a = np.radians(deg); o = L.copy()
    def go(f, ax):   # move each row (ax 1) or column (ax 0) by a whole number of pixels
        for n in 'mse':
            g = getattr(o, n); r = np.zeros_like(g)
            for i in range(g.shape[1 - ax]):
                d = int(round(f(i - PAD)))
                if ax: r[i] = sh(g[i:i + 1], d, 0)[0]
                else: r[:, i] = sh(g[:, i:i + 1], 0, d)[:, 0]
            setattr(o, n, r)
    go(lambda y: np.tan(a / 2) * (y - py), 1); go(lambda x: -np.sin(a) * (x - px), 0); go(lambda y: np.tan(a / 2) * (y - py), 1); return o
UP = (8, 108, 252)   # his head leans back this far, round the top of the neck, when he looks up at something tall
@lru_cache(None)
def up_q(fn, *a): return tilt(fn(*a), *UP)
@lru_cache(None)
def q_smile(n=1):   # the terrible polite smile: closed lips, only the corners climb (n pixels), the cheeks bunch
    L = Layer(); x, y = 157, 229; L.put(strand(L, [(x - 13, y + 1 - n), (x - 9, y + 1), (x - 3, y + 2), (x + 3, y + 2), (x + 8, y + 1), (x + 11, y - n)]), 'skin', S(2))
    L.put(L.rect(x - 15, y - n, 2, 2) | L.rect(x + 11, y - 1 - n, 2, 2), 'skin', S(2)); L.put(L.rect(x - 4, y + 4, 9, 2), 'skin', S(7)); L.put(strand(L, [(x - 6, y + 8), (x, y + 9), (x + 6, y + 8)]), 'skin', S(4))
    if n > 1: L.put(strand(L, [(x - 17, y - 8), (x - 19, y - 3), (x - 18, y + 2)]) | strand(L, [(x + 14, y - 7), (x + 16, y - 3)]), 'skin', S(4))
    return L
@lru_cache(None)
def ember_edge(w, *fns):   # the red light of the thing on every edge that faces it (screen right), w pixels deep: same shades, other ramp, so stitches and fur stay
    s = merge(*[lay(f) if f is q_body else up_q(f) for f in fns]); L = Layer(); M = s.m > 0; ok = M & (s.m != MATS['void']) & (L.xx > (190 if q_body in fns else 112)); n = (w + 2.6 * blobs(L.m.shape, 12, 13, 1)).round()
    deep = lambda q: np.select([n >= i for i in range(w + 3, 0, -1)], [~sh(M, -i, i // 3) for i in range(w + 3, 0, -1)], False)
    k = ok & deep(0); f = ok & ~k & sh(k, -3, 1) & ((L.xx + L.yy).astype(int) % 2 == 0); j = ok & ~sh(M, -3, 1) & (s.s > .3)
    L.put(k | f, 'red', np.clip(s.s, S(3), S(7))); L.put(j, 'eye', S(4)); return L
def ember_hat():   # the part of that light which falls on the hat and the fringe
    e = ember_edge(6, q_head, q_hat).copy(); e.m[(up_q(q_hat).m == 0)] = 0; return e
# word times from 02_now_there_are_two/voice/words.json, line07 (+ .22 s, where the voice starts): Good .22-.48, now .84-.92, there .92-1.12, are 1.12-1.24, two 1.24-1.42, of 1.42-1.62, us 1.62-1.84; the sound of "now" already opens at .72
SAY = ((.25, 'small'), (.32, 'round'), (.44, 'small'), (.50, 'shut'), (.72, 'mid'), (.84, 'round'), (.92, 'small'), (1.10, 'mid'), (1.20, 'small'), (1.27, 'round'), (1.42, 'small'), (1.54, 'press'), (1.62, 'mid'), (1.74, 'small'), (1.94, 'shut'))
def shot_say(t, T):   # "Good. Now there are two of us.", said up to something far taller than him, then a smile nobody means
    fl = 1 + .02 * np.sin(t * 9) + .012 * np.sin(t * 23); em = .92 + .08 * np.sin(t * 3.3); m = ([k for a, k in SAY if a <= t] or ['shut'])[-1]; end = t - SAY[-1][0]
    n = int(np.clip(1 + (end - .06) // .09, 1, 3)); mouth = (q_smile, n) if end > .06 else (q_mouth, m)
    lid = 'shut' if .60 < t < .67 else 'half' if .55 < t < .72 else 'wide'; br = round(.5 + .5 * np.sin(t * 2.8)); nod = round(2.4 * np.sin(np.pi * np.clip((end - .10) / .30, 0, 1)))   # a small polite nod; G + nod must stay within PAD
    G = 22; d = 6 * (t / T - .5); li = fl; g = G + nod; face = lambda f, *a: (up_q(f, *a), 0, g, li)
    img = compose([(lay(bg_woods, 23, .02), -d, 0, .66), (lay(q_back), 0, G - 10 + br, li), face(q_head), (lay(ember_edge, 10, q_head, q_hat), 0, g, 1), face(q_eyes, lid, 5, -4, .8), face(q_brows, 2 + (end < 0) * (t > .74), 9), face(*mouth), face(q_hat),
                   (lay(ember_hat), 0, g, 1), (lay(q_body), 0, G - 10 + br, li * FALL), (lay(ember_edge, 7, q_body), 0, G - 10 + br, li * FALL)])
    img = bloom(img, 290, 120, 120, (255, 104, 36), .5 * em, 5)
    for b0 in (.30, 1.0, 1.9): img = mist(img, 150, 224 + G, t - b0, 1.2, a=.6, skip=skin_at(up_q(q_head), 0, g))
    for i in range(7):   # sparks drifting off the thing
        a = (t * .35 + i * .37) % 1; x, y = int(262 - 46 * a - 9 * (i % 3) + 4 * np.sin(5 * a + i)), int(210 - 40 * i % 170 - 30 * a); img[y, x:x + 1 + (i % 2)] = RAMP[MATS['eye'], 5 - int(a * 4)]
    return motes(img, t, seed=8)
def shot_know(t, T):   # the newcomer, then down, then us: he has understood what he is
    p = t / T; fl = 1 + .02 * np.sin(t * 9); a, b = ease((p - .20) / .10), ease((p - .46) / .10); dx, dy = round(9 * (1 - a)), round(6 * a * (1 - b))
    lid = 'shut' if .445 < p < .48 else 'half' if .23 < p < .52 else 'low' if p >= .52 else 'calm'; dim = 1 - .4 * ease((p - .45) / .45); sink = round(4 * ease((p - .30) / .40)); br = round(.5 + .5 * np.sin(t * 2.6)) if p < .5 else 0
    pool = lamp(262, 70, 330, 1.05 * fl); li = .50 + pool * .75; d = 4 * (p - .5); G = 19; hy = round(2 * a - b)
    img = compose([(lay(bg_woods, 11), d * .4, 0, .75 * dim), (lay(bg_boards), d, 0, li * dim), (lay(f_back), 0, G + br, fl), (lay(f_head), 0, G + hy, fl), (f_eyes(lid, dx, dy, .95), 0, G + hy, fl), (f_brows('uneasy'), 0, G + hy + sink, fl), (f_mouth('press' if p > .56 else 'uneasy'), 0, G + hy, fl),
                   (lay(f_hat), 0, G + hy, fl), (lay(f_body), 0, G + br, fl * FALL)])
    img = mist(img, CX + 48, 226 + G, t + .5, 1.4, a=.75, skip=skin_at(lay(f_head), 0, G + hy)); return motes(img, t)
def tube(L, pts, mat, n, amp=1.5, light=(.62, -.78), ink=True):   # smooth round limb through [(x, y, r)], shaded in clean ramp steps, with a dark contour. -> its mask
    c = np.array(crv(pts, False, 24)); best = np.full(L.m.shape, 9., np.float32); v = np.zeros(L.m.shape, np.float32)
    for x, y, r in c:
        ox, oy = (L.xx - x) / r, (L.yy - y) / r; q = np.hypot(ox, oy); k = q < best; best[k] = q[k]; v[k] = (ox * light[0] + oy * light[1])[k]
    k = best <= 1
    if ink: L.put(grow(k) & ~k, 'void', S(2))
    L.put(k, mat, S(np.clip(np.round(n + amp * v), 1, 7))); return k
@cached
def hand_bench():   # his right hand from above on the wood: first two fingers reach forward (fingertips near 157,205 and 156,220), the others curl, the thumb rests beside
    L = Layer(); a = np.radians(33); c, z = np.cos(a), np.sin(a); P = lambda u, v, *r: (60 + u * c - v * z, 262 - u * z - v * c, *r)   # u along the hand, v towards the thumb
    T = lambda *q: [P(*p) for p in q]; ln = lambda k, *q: k & strand(L, T(*q))
    k = tube(L, [(-60, 352, 34), (-14, 316, 30), (24, 286, 25)], 'red', 4, 1.3)   # sleeve
    coat_detail(L, k, [([(-14, 292), (-4, 312), (-6, 338)], 8), ([(6, 276), (16, 292), (12, 312)], 7), ([(-24, 312), (-14, 326), (-18, 350)], 8)], [[(-60, 336), (-14, 304), (22, 276)]], 77)
    # fingers from the far side to the near one, then the back of the hand over their roots
    f = {}
    f['thumb'] = tube(L, T((2, 12, 12), (20, 27, 11), (37, 36, 8.5), (52, 37, 7.6), (66, 33, 5.6)), 'skin', 5, 2.1)
    f['pinky'] = tube(L, T((40, -21, 8), (56, -26, 7), (66, -26, 6.6), (69, -24, 5.6)), 'skin', 5, 2.1)
    f['ring'] = tube(L, T((46, -8, 8.4), (68, -13, 7.6), (81, -13, 7.2), (86, -11, 6)), 'skin', 5, 2.1)
    f['mid'] = tube(L, T((50, 6, 8.6), (74, 3, 7.5), (84, 3, 7.7), (98, 4, 6.6), (113, 6, 5.4)), 'skin', 5, 2.1)
    f['idx'] = tube(L, T((46, 20, 8.6), (68, 22, 7.4), (78, 22, 7.6), (92, 21, 6.4), (106, 19, 5.2)), 'skin', 5, 2.1)
    b = shape(L, T((-16, 15), (0, 17), (18, 24), (36, 28), (52, 28), (60, 20), (62, 8), (58, -6), (52, -20), (42, -29), (24, -27), (6, -19), (-16, -15)))
    w = shape(L, T((-16, 15), (0, 17), (18, 24), (36, 28), (44, 26), (44, -27), (24, -27), (6, -19), (-16, -15))); L.put(grow(w) & ~w & ~f['thumb'] & ~f['idx'] & ~f['pinky'], 'void', S(2))
    L.put(b, 'skin', S(5)); u, v = (L.xx - 60) * c - (L.yy - 262) * z, -(L.xx - 60) * z - (L.yy - 262) * c
    tone(L, b & (v + .25 * (u - 30) > 14), 6); tone(L, b & (v < -14 + .1 * u), 4); tone(L, b & (v < -21 + .02 * u), 3); tone(L, b & (u < 2 + .2 * v), 4)
    for (ku, kv), n in zip(((55, 20), (58, 6), (53, -8), (44, -20)), (7, 6, 6, 5)):   # knuckles: a lit bump, a crease behind, the tendon that runs to the wrist
        q = lock(L, T((ku - 6, kv * .92), (ku - 22, kv * .72), (ku - 38, kv * .5)), 4, 0, .4) & b; step(L, sh(q, -1, 2) & b, -1); step(L, q, 1)
        e = L.ell(*P(ku, kv), 6, 5) & b; tone(L, e & ~L.ell(*P(ku + 1.5, kv + 2), 6.5, 5.5), n - 2); tone(L, e & L.ell(*P(ku + 2, kv + 2.5), 3.6, 2.6), n)
        ln_ = strand(L, T((ku - 5, kv - 4), (ku - 7, kv), (ku - 5, kv + 4))) & b; step(L, ln_, -1)
    for p, q in (((61, 13), (54, 13)), ((61, -1), (53, 0)), ((54, -14), (46, -13))): tone(L, lock(L, T(p, q), 4, 0, 1), 2)   # webs between the fingers
    for n, u0, v0, r in (('mid', 82, 3, 7), ('idx', 76, 22, 7), ('ring', 76, -13, 6), ('pinky', 62, -26, 5)):   # skin folds over the middle joint
        for d in (-3, 0, 3): step(L, ln(f[n], (u0 + d, v0 - r * .7), (u0 + d + (d or 1) * .5, v0), (u0 + d, v0 + r * .7)), -1)
        tone(L, f[n] & L.ell(*P(u0 + 5, v0 + 2), 2.6, 2), 6)
    for n, u0, v0, r in (('mid', 97, 4, 5), ('idx', 91, 21, 5), ('thumb', 50, 37, 6)): step(L, ln(f[n], (u0, v0 - r * .7), (u0 + 1, v0), (u0, v0 + r * .7)), -1)
    for n, u0, v0, s, t in (('mid', 107, 5.5, 4.6, 3.4), ('idx', 100.5, 20, 4.4, 3.3), ('thumb', 60, 35.5, 4.8, 3.6)):   # nails
        q = shape(L, T((u0 - s, v0 - t * .7), (u0 - s - .8, v0), (u0 - s, v0 + t * .7), (u0 + s * .5, v0 + t), (u0 + s, v0), (u0 + s * .5, v0 - t))) & f[n]
        step(L, grow(q) & f[n] & ~q, -1); L.put(q, 'skin', S(6)); L.put(q & sh(q, -1, 1), 'plum', S(7)); L.put(q & sh(q, 1, -1) & sh(q, -1, 1), 'skin', S(6)); L.put(q & ~sh(q, -2, 1), 'skin', S(7)); L.put(q & ~sh(q, -1, 0) & ~sh(q, 0, 1), 'white', S(7))
    for p in ((20, 8), (30, -6), (12, -4)): step(L, L.rect(*[round(i) for i in P(*p)], 2, 1), -1)
    # cream cuff over the wrist
    o = Layer(); fur(o, T((-21, 25), (-17, 12), (-16, 0), (-18, -12), (-23, -24)), 27, 14, lambda x, y: 4.9 + .055 * (x - 48) - .035 * (y - 272), 7, 2.2); ink(o); o.m[o.m == MATS['white']] = MATS['paper']
    k = sh(o.m > 0, 2, 2) & (L.m == MATS['skin']) & (u > -12); step(L, k, -2); k = o.m > 0; L.m[k] = o.m[k]; L.s[k] = o.s[k]
    return L

# ------------------------------------------------------------------ The Operator: Wren on the phone. Tall layers without a cord; every docstring says where the cord leaves
BROW.update(sad=((-6, 3), (-6, 2)), firm=((3, 0), (3, -1)), up=((-4, -3), (-4, -3)))   # more brows for the front face
TURN['left'] = -5; EYE_S['left'] = ('KKKK', 'LDWW', 'DDWW', 'DDWW', 'AA..')   # small face turned to screen left, not frightened
@lru_cache(None)
def f_talk(m='calm'):   # f_mouth, plus speaking lips: 'half' and 'open' (or 0 / 1 / 2)
    m = {0: 'calm', 1: 'half', 2: 'open'}.get(m, m)
    if m not in ('half', 'open'): return f_mouth(m)
    L = Layer(); c, y = CX, 223; w, h = (10, 4) if m == 'half' else (11, 8)
    k = shape(L, [(c - w, y + 1), (c - 4, y - 2), (c + 1, y - 1), (c + 5, y - 2), (c + w, y + 1), (c + w * .7, y + h - 1), (c, y + h), (c - w * .7, y + h - 1)])
    L.put(grow(k) & ~k, 'skin', S(3)); L.put(sh(k, 0, -1) & ~k, 'skin', S(2)); L.put(k, 'red', S(1)); L.put(k & (L.yy < y + (h > 5)), 'white', S(6))
    if h > 5: L.put(k & L.ell(c, y + h + 1, 6, 3.4), 'plum', S(5))
    L.put(L.rect(c - 4, y + h + 2, 9, 2), 'skin', S(7)); L.put(strand(L, [(c - 6, y + h + 6), (c, y + h + 7), (c + 6, y + h + 6)]), 'skin', S(4)); return L
def _frame(A, B):   # u runs along the receiver from ear to mouth, v from the handle towards his face
    d = np.subtract(B, A) / np.hypot(*np.subtract(B, A)); return lambda u, v, *r: (A[0] + u * d[0] + v * d[1], A[1] + u * d[1] - v * d[0], *r)
def _handset(L, A, B, open_=0):   # heavy black receiver, cups at A and B
    P = _frame(A, B); n = float(np.hypot(*np.subtract(B, A)))
    k = tube(L, [P(2, 0, 8), P(n * .2, -8, 7.5), P(n * .5, -11, 7.4), P(n * .8, -8, 7.5), P(n - 2, 0, 8)], 'metal', 2, 1.6); step(L, k & lock(L, [P(n * .16, -10), P(n * .5, -14), P(n * .84, -10)], 2.4, .4, .4), 2)
    for u, s in ((0, -1), (n, 1)):
        c = part(L, shape(L, [P(u - 9, -5), P(u - 5, -9), P(u + 5, -9), P(u + 9, -5), P(u + 12, 5), P(u - 12, 5)]), 'metal', 2); step(L, c & (L.xx > P(u + 3, 0)[0]), 1); step(L, c & L.poly([P(u - 7, -4), P(u - 4, -4), P(u - 7, 5), P(u - 10, 5)]), 2)
        r = part(L, L.poly([P(u - 13, 4), P(u + 13, 4), P(u + 13, 9), P(u - 13, 9)]), 'metal', 1); tone(L, r & L.poly([P(u - 13, 4), P(u + 13, 4), P(u + 13, 5.5), P(u - 13, 5.5)]), 4)
        if open_:   # the cup turned a little to us: a dark plate with holes
            disc = lambda a, b, v: L.poly([P(u + a * np.cos(t), v + b * np.sin(t)) for t in np.linspace(0, 6.283, 40)]); part(L, disc(13, 6, 9), 'metal', 3); L.put(disc(10, 4, 9.6), 'metal', S(1))
            for a, b in ((-6, 9), (-2, 7.5), (-2, 11), (2, 9.4), (5, 7.8), (6, 11)): x, y = P(u + a, b)[:2]; L.put(L.rect(round(x), round(y), 1, 1), 'void', S(0)); L.put(L.rect(round(x), round(y) + 1, 1, 1), 'metal', S(4))
def _sleeve(L, pts, cuff_, folds, seed, n=4, lit=4.2):   # rust sleeve with a cream fur cuff at the end nearest the hand
    k = tube(L, pts, 'red', n, 1.3); coat_detail(L, k, folds, [], seed); o = Layer(L.m.shape[1] - 2 * PAD, L.m.shape[0] - 2 * PAD); fur(o, cuff_, 22, seed, lambda x, y: lit + .05 * (x - cuff_[1][0]), 6, 2.2); ink(o); k = o.m > 0; step(L, sh(k, 1, 2) & (L.m == MATS['skin']) & ~k, -1); L.m[k] = o.m[k]; L.s[k] = o.s[k]
def _fingers(L, P, us):   # four fingers over the handle, tips towards his face
    for i, u in enumerate(us):
        r = (6.2, 6.4, 6.1, 5.4)[i]; k = tube(L, [P(u, -30, r), P(u - 1, -21, r), P(u - .5, -11, r - .3), P(u + 1, -2 - (i == 3) * 2, r - 1.4)], 'skin', 5, 2.)
        for v in (-19, -9): step(L, strand(L, [P(u - 3, v)[:2], P(u, v - 1)[:2], P(u + 3, v)[:2]]) & k, -1)
        q = L.ell(*P(u + .8, -3.6 - (i == 3) * 2)[:2], 2.9, 2.4) & k; step(L, grow(q) & k & ~q, -1); L.put(q, 'skin', S(7)); L.put(q & ~sh(q, 1, 0), 'plum', S(7))
def _grip(L, A, B, open_=0):   # receiver in his right hand: thumb up behind the ear cup, fingers across the handle
    P = _frame(A, B); m = float(np.hypot(*np.subtract(B, A))) / 2
    k = part(L, shape(L, [P(m - 19, -27), P(m - 14, -36), P(m + 6, -40), P(m + 26, -40), P(m + 34, -26), P(m + 22, -18), P(m - 14, -18)]), 'skin', 5); tone(L, k & shape(L, [P(m - 22, -40), P(m + 38, -50), P(m + 36, -34), P(m - 10, -32)]), 4)
    _handset(L, A, B, open_); tube(L, [P(m - 12, -30, 7), P(m - 21, -24, 6.4), P(m - 30, -15, 5.2)], 'skin', 5, 2.); _fingers(L, P, [m - 14, m - 3, m + 8, m + 18])
@lru_cache(None)
def phone_arm():
    """Receiver, hand and sleeve alone, in f_ coordinates. Cord leaves at (84, 262)."""
    L = Layer(); tube(L, [(36, 226, 14), (28, 246, 13), (22, 264, 14)], 'skin', 4, 1.4)
    _grip(L, (64, 180), (78, 250)); _sleeve(L, [(24, 266, 19), (8, 306, 25), (-22, 366, 30)], [(8, 250), (26, 257), (44, 260)], [([(14, 276), (6, 296), (12, 312)], 8), ([(28, 282), (20, 304), (26, 326)], 7), ([(-6, 306), (4, 322), (-2, 344)], 8)], 71)
    part(L, L.poly([(80, 257), (88, 255), (88, 261), (81, 262)]), 'metal', 3); return L
@lru_cache(None)
def phone_arm_q():
    """The same in q_ coordinates (turned face). Cord leaves at (118, 264)."""
    L = Layer(); tube(L, [(72, 238, 14), (62, 254, 13), (54, 270, 14)], 'skin', 4, 1.4)
    _grip(L, (68, 190), (118, 248)); _sleeve(L, [(54, 276, 20), (36, 316, 26), (8, 376, 32)], [(38, 260), (56, 268), (74, 272)], [([(44, 286), (34, 308), (40, 326)], 8), ([(58, 292), (48, 316), (54, 340)], 7), ([(22, 316), (30, 336), (24, 356)], 8)], 72)
    part(L, L.poly([(113, 258), (121, 256), (122, 263), (115, 264)]), 'metal', 3); return L
def _band(L, pts, w=5):   # steel band of the headset with a lit middle
    k = part(L, lock(L, pts, w, 1), 'metal', 4); tone(L, k & lock(L, pts, w * .4, 1), 6); tone(L, k & ~sh(k, 0, -1), 2)
def _boom(L, pts): b = part(L, lock(L, pts, 3, 1), 'metal', 4); step(L, b & ~sh(b, 0, 1), 2)
def _horn(L, x, y):   # speaking horn of the headset, open to the left
    k = part(L, shape(L, [(x + 12, y - 4), (x + 3, y - 7), (x - 2, y), (x + 3, y + 7), (x + 12, y + 4)]), 'metal', 2); tone(L, k & (L.yy < y - 2), 4); k = part(L, L.ell(x, y, 3.4, 7), 'metal', 1); L.put(k & ~sh(k, 1, 0), 'wood', S(6))
@lru_cache(None)
def headset():
    """The operator's old headset on the other ear, f_ coordinates: goes over f_hat, moves with the head."""
    L = Layer(); c = CX; _band(L, [(c - 71, 116), (c - 69, 86), (c - 54, 54), (c - 26, 37), (c + 6, 32), (c + 38, 39), (c + 60, 59), (c + 71, 88), (c + 74, 128), (c + 73, 172)])
    k = part(L, L.ell(c - 71, 119, 5, 8), 'wood', 3); tone(L, k & (L.xx > c - 71), 4); _boom(L, [(c + 74, 196), (c + 70, 216), (c + 56, 232), (c + 40, 236)]); _horn(L, c + 30, 236)
    k = part(L, L.ell(c + 71, 186, 13, 17), 'metal', 1); tone(L, L.ell(c + 73, 186, 12, 16) & k, 2); L.rim(k, 1, -1, .3, -.1); L.put(L.ell(c + 74, 186, 8, 11), 'wood', S(6)); L.put(L.ell(c + 74, 186.5, 6.6, 9.4), 'metal', S(2)); L.put(L.ell(c + 74, 186, 2, 2.6), 'wood', S(6)); L.put(L.rect(c + 77, 179, 2, 4), 'metal', S(5)); return L
@lru_cache(None)
def headset_q():
    """The same in q_ coordinates (the ear piece is on the far side: only its edge, the band and the horn are seen)."""
    L = Layer(); _band(L, [(58, 128), (56, 96), (70, 60), (96, 36), (126, 26), (152, 34), (172, 53)]); k = part(L, L.ell(58, 131, 7, 9), 'wood', 3); tone(L, k & (L.xx > 58), 4)
    o = Layer(); k = part(o, o.ell(189, 184, 9, 17), 'metal', 1); tone(o, k & (o.xx > 190), 2); o.put(o.ell(191, 184, 6, 13) & ~o.ell(190, 184, 5, 12), 'wood', S(6)); _boom(o, [(192, 198), (194, 216), (190, 230), (184, 237)])
    k = (o.m > 0) & ~grow(q_head().m > 0) & ~(q_hat().m > 0); L.m[k] = o.m[k]; L.s[k] = o.s[k]; _horn(L, 176, 238); return L
@lru_cache(None)
def phone_hold(two=0):
    """Receiver held in front of his chest on screen left, f_ coordinates (also fits q_body), the cups half turned to us; two=1: both hands. Goes over f_body; may be moved up to 60 px up. Earpiece near (62, 256), cord leaves at (108, 324)."""
    L = Layer(); tube(L, [(60, 306, 14), (50, 322, 13), (44, 338, 14)], 'skin', 4, 1.4)
    _grip(L, (58, 256), (108, 308), 1); _sleeve(L, [(42, 344, 20), (26, 390, 26), (10, 500, 32)], [(26, 330), (44, 337), (62, 340)], [([(32, 354), (24, 376), (30, 394)], 8), ([(46, 360), (38, 386), (44, 410)], 7), ([(12, 390), (20, 410), (14, 440)], 8)], 73)
    part(L, L.poly([(103, 317), (111, 315), (112, 322), (105, 324)]), 'metal', 3)
    if two:   # the left hand closes round the lower end from the right
        tube(L, [(140, 316, 14), (156, 330, 13), (170, 344, 14)], 'skin', 5, 1.4); k = part(L, shape(L, [(120, 296), (134, 292), (148, 304), (152, 322), (136, 330), (120, 322)]), 'skin', 5); tone(L, k & (L.xx > 142), 6)
        for i, (a, b) in enumerate(((284, 296), (293, 304), (302, 312), (311, 319))): r = (6.2, 6.4, 6.1, 5.4)[i]; k = tube(L, [(138 - i, b, r), (122, b - 5, r), (108 - i, a + 2, r - .4), (97 + i, a + 3, r - 1.6)], 'skin', 5, 2.); step(L, k & strand(L, [(119, a - 3), (117, a + 3), (119, a + 9)]), -1)
        _sleeve(L, [(174, 350, 20), (200, 394, 26), (214, 500, 32)], [(158, 348), (174, 340), (188, 330)], [([(182, 358), (190, 380), (186, 398)], 8), ([(170, 362), (178, 390), (174, 414)], 7), ([(206, 392), (196, 414), (204, 444)], 8)], 74, 5)
    return L
@lru_cache(256)
def phone_front(lid='calm', dx=0, dy=0, brows='calm', mouth='calm', ear=2, br=0, nod=0, away=0, iris=1.):
    """Big front face, receiver at his ear on screen left, one merged tall Layer. Cord leaves at (84, 262). lid, dx, dy, iris as f_eyes; brows as f_brows, also 'sad', 'firm', 'up'; mouth as f_mouth, also 'half', 'open' or 0 / 1 / 2 from c.mouth().
    ear 1 = receiver only, 2 = also the headset. br 0 / 1 = breath (body moves), nod = pixels the head goes down, away 0..1 = receiver taken from the ear (cord then leaves at (84 - 26 * away, 262 + 14 * away)).
    On the wide screen: lift(phone_front(...), 109, -42) puts his chin at y 209."""
    P = [(f_back(), 0, br), (f_head(), 0, nod), (f_eyes(lid, dx, dy, iris), 0, nod), (f_brows(brows), 0, nod), (f_talk(mouth), 0, nod), (f_hat(), 0, nod), (f_body(), 0, br)]
    return merge(*P, *[(headset(), 0, nod)] * (ear == 2), (phone_arm(), round(-26 * away), nod + round(14 * away)))
@lru_cache(256)
def phone_turn(lid='calm', dx=0, dy=0, raise_=0, knit_=0, mouth='shut', ear=2, br=0, nod=0, away=0, iris=1.):
    """The same, turned three quarters to the right (q_ parts). Cord leaves at (118, 264). raise_, knit_ as q_brows; mouth as q_mouth or 0 / 1 / 2. On the wide screen: lift(phone_turn(...), 109, -52)."""
    m = {0: 'shut', 1: 'small', 2: 'mid'}.get(mouth, mouth); P = [(q_back(), 0, br), (q_head(), 0, nod), (q_eyes(lid, dx, dy, iris), 0, nod), (q_brows(raise_, knit_), 0, nod), (q_mouth(m), 0, nod), (q_hat(), 0, nod), (q_body(), 0, br)]
    return merge(*P, *[(headset_q(), 0, nod)] * (ear == 2), (phone_arm_q(), round(-26 * away), nod + round(14 * away)))

# small figures, scale of standing_wide
def _rcv(L, x0, y0, x1, y1, out=-1):   # little black receiver from ear cup to mouth cup; out = side the handle bows to
    mx, my = (x0 + x1) / 2 + out * 3, (y0 + y1) / 2; k = L.line([(x0, y0), (mx, my - 3), (mx, my + 3), (x1, y1)], 3) | L.rect(round(x0) - 2, round(y0) - 2, 5, 5) | L.rect(round(x1) - 2, round(y1) - 2, 5, 5)
    part(L, k, 'metal', 1); tone(L, k & ~sh(k, 1, 1), 4); tone(L, k & ~sh(k, 1, 0) & ~sh(k, 0, 1), 6)
def _fist(L, x, y, n=6):   # hand closed round something, seen from the front: 7 x 8 px with finger lines
    k = part(L, L.poly([(x - 3, y - 4), (x + 2, y - 4), (x + 3, y - 2), (x + 3, y + 3), (x + 1, y + 4), (x - 3, y + 4), (x - 4, y + 2), (x - 4, y - 2)]), 'skin', n); tone(L, k & (L.xx < x - 1), n - 1)
    for d in (-2, 0, 2): tone(L, L.rect(x - 1, y + d, 4, 1), n - 2)
def _limb(L, pts, w0, w1, mat, n):   # bent sleeve or trouser leg: joints pts, width w0 at the root, w1 at the end
    p = np.array(pts, float); k = np.zeros(L.m.shape, bool); N = len(p) - 1
    for i in range(N):
        a, b = p[i], p[i + 1]; r0, r1 = (w0 + (w1 - w0) * i / N) / 2, (w0 + (w1 - w0) * (i + 1) / N) / 2; d = (b - a) / (np.hypot(*(b - a)) + 1e-6); q = np.array((-d[1], d[0])); k |= L.poly([a + q * r0, b + q * r1, b - q * r1, a - q * r0]) | L.ell(*b, r1, r1) | L.ell(*a, r0, r0)
    part(L, k, mat, n); tone(L, k & ~sh(k, -2, 1), n + 1); tone(L, k & ~sh(k, 2, -1), n - 1); return k
def _no_arm(L, x=118):   # takes the hanging arm on screen left off standing_wide and closes the parka behind it
    k = L.poly([(x - 8, 282), (x - 15, 281), (x - 22, 296), (x - 22, 326), (x - 10, 326), (x - 9, 300)]) & (L.m != MATS['white']) & (L.m != MATS['sky']) & (L.m != MATS['metal']) | L.rect(x - 24, 306, 14, 20) & (L.m != MATS['jean']); t = L.poly([(x - 12, 280), (x - 6, 280), (x - 6, 322), (x - 16, 322), (x - 14, 306), (x - 14, 288)])
    L.m[k & ~t] = 0; L.put(k & t, 'red', S(3)); L.put((k & t) & (L.yy > 320), 'red', S(2)); step(L, L.line([(x - 9, 300), (x - 11, 310), (x - 9, 318)], 1) & k, -1); L.put(grow(grow(t)) & (L.m == 0) & (L.yy > 284), 'void', S(2)); return L
def _ear_arm(L, x, s=0, g=0):   # his right arm folded up, receiver at the ear on screen left; s = whole-pixel swing of the elbow, g = hand and receiver further left
    a = x - g; _limb(L, [(x - 12, 285), (x - 21 - s, 298)], 9, 9, 'red', 3); _rcv(L, a - 11, 262, a - 7, 280); k = _limb(L, [(x - 21 - s, 298), (a - 17, 281)], 9, 8, 'red', 4); step(L, k & (L.line([(x - 24 - s, 294), (x - 18 - s, 296)], 1) | L.line([(a - 23, 288), (a - 16, 290)], 1)), -2)
    cuff(L, a - 17, 280, 5, 3, 4); _fist(L, a - 15, 272); k = part(L, L.poly([(a - 11, 278), (a - 7, 277), (a - 5, 281), (a - 10, 283)]), 'metal', 1); tone(L, k & ~sh(k, 1, 1), 5)
@lru_cache(None)
def _phone_stand(pose):
    x = 118
    if pose == 'reach':
        L = standing_wide('reach'); L.m[L.xx < x - 38] = 0; _rcv(L, 67, 273, 67, 293, 1); part(L, L.rect(74, 279, 7, 7), 'skin', 5); _fist(L, 72, 283); cuff(L, x - 35, 282, 4, 5, 5); return L
    L = _no_arm(standing_wide(dict(look='left', right='look', up='up').get(pose, 'calm')))
    if pose == 'down': k = _limb(L, [(x - 12, 285), (x - 17, 299), (x - 16, 311)], 9, 8, 'red', 3); [step(L, k & L.line([(x - 21, y + 1), (x - 13, y)], 1), -2) for y in (296, 302, 307)]; _rcv(L, x - 17, 309, x - 15, 329); _fist(L, x - 16, 319); cuff(L, x - 16, 312, 5, 3, 4)
    else: _ear_arm(L, x, 0, 4 * (pose == 'look'))
    return L
def phone_stand(pose='ear'):
    """Small, scale and place of standing_wide: middle x 118, soles y 363. 'ear'; 'look' = head turned to screen LEFT, 'right' = to the right, 'up' = looks up; cord leaves at (111, 284), for 'look' at (107, 284). 'down' = receiver hangs in his hand (103, 332), 'reach' = held out to the left (67, 297)."""
    return _phone_stand(pose).copy()
def _shoe(L, x, y, a, d, n=0):   # sneaker with the ankle at (x, y), 7 px high, toe to side d, pitched by a degrees (toe down is positive)
    c, s_ = np.cos(np.radians(a)), np.sin(np.radians(a)); P = lambda pts: L.poly([(x + d * (u * c - v * s_), y + u * s_ + v * c) for u, v in pts])
    k = part(L, P([(-5, 0), (3, 0), (8, 3), (9, 6), (-6, 6), (-6, 2)]), 'white', 5 - n); tone(L, k & P([(-7, 5), (10, 5), (10, 8), (-7, 8)]), 7 - n); L.put(k & P([(-6, 4), (9, 4), (9, 4.4), (-6, 4.4)]), 'red', S(4)); L.put(k & P([(1, 1), (4, 1.6), (3, 2.6), (0, 2)]), 'white', S(2))
def _leg(L, hip, foot, d, a=0, far=0, patch=0):   # side leg: hip and ankle, knee towards d
    h, f = np.array(hip, float), np.array(foot, float); v = f - h; q = min(np.hypot(*v), 39.4); e = v / np.hypot(*v); b = np.sqrt(max(0, 19.9 ** 2 - (q / 2) ** 2)); n = np.array((e[1], -e[0])); kn = h + e * q / 2 + n * b * (1 if n[0] * d > 0 else -1); f = h + e * q
    _shoe(L, f[0], f[1], a, d, far); k = _limb(L, [h, kn, f - (0, 1)], 13, 9, 'jean', 4 - far); step(L, k & (L.yy < h[1] + 6), -1); e = (f - kn) / np.hypot(*(f - kn)); w = np.array((-e[1], e[0])); part(L, L.poly([f + w * 5.4 - e * 3, f - w * 5.4 - e * 3, f - w * 5.4, f + w * 5.4]), 'jean', 6 - far)
    step(L, k & L.line([tuple(kn + (-4, 3)), tuple(kn + (3, 1))], 1), -1); step(L, k & L.line([tuple((kn + f) / 2 + (-4, 1)), tuple((kn + f) / 2 + (3, 3))], 1), -1)
    if patch: x, y = np.round(kn + (d - 3, -3)); q = L.rect(x, y, 6, 6) & k; L.put(q, 'red', S(5 - far)); L.put((grow(q) & ~q) & k & ((L.xx + L.yy).astype(int) % 2 == 0), 'paper', S(6 - far))
def _stride(p, half, up_):   # foot of a walk cycle at phase p 0..1: on the ground first, then through the air -> x, lift, pitch
    p %= 1
    if p < .5: q = p * 2; return half - 2 * half * q, 0 if q < .8 else (q - .8) * 8, -10 * (q < .1) + 80 * max(0, q - .75)
    q = p * 2 - 1; return -half + 2 * half * ease(q), up_ * np.sin(np.pi * q) ** .8 + 1.5 * (1 - q), 34 * (1 - q) ** 1.5 - 14 * q
def _trunk(L, cx, top, hip, d):   # parka seen three quarters from the side: collar middle (cx, top), hem middle hip, front towards d
    a, b = np.array((cx, top), float), np.array(hip, float); P = lambda u, v: tuple(a + (b - a) * v + np.array((d * u, 0))); k = part(L, L.poly([P(-11, .06), P(-6, -.03), P(7, -.03), P(12, .08), P(13, .6), P(14, 1.05), P(-14, 1.05), P(-13, .6)]), 'red', 4)
    lo = L.poly([P(d * u, v) for u, v in ((-20, -.1), (-6, -.1), (-7, .6), (-8, 1.2), (-20, 1.2))]); hi = L.poly([P(d * u, v) for u, v in ((6, -.1), (22, -.1), (22, 1.2), (7, 1.2))]); tone(L, k & lo, 3); tone(L, k & hi, 5)
    z = L.line([P(5, .1), P(5, 1.05)], 1); L.put(k & z, 'red', S(1)); L.put(k & sh(z, -2 * d, 0) & (L.yy % 3 < 2), 'red', S(6)); step(L, k & L.poly([P(-15, .97), P(15, .97), P(15, 1.2), P(-15, 1.2)]), -1)
    for v in (.3, .55, .8): x, y = P(5, v); L.put(L.rect(round(x) - 1, round(y), 2, 2), 'metal', S(6))
    for q in ([P(-3, .45), P(-6, .7), P(-4, .95)], [P(9, .4), P(11, .65), P(9, .9)]): step(L, k & L.line(q, 1), -2)
def _collar(L, x, y, pose):   # hood, head, scarf and headphones for a head with its chin at (x, y)
    fur(L, [(x - 16, y + 7), (x - 13, y + 1), (x - 6, y - 3), (x + 6, y - 3), (x + 13, y + 1), (x + 16, y + 7)], 10, 5, lambda a, b: 3.5 + .9 * (a > x), 5, 2.2); head(L, x, y, 1, pose); step(L, (L.m == MATS['skin']) & (L.yy < y + 3) & (L.yy > y - 24) & (np.abs(L.xx - x) < 14), -1); scarf_s(L, x, y - 2, 12, 11)
    for sd in (-1, 1): part(L, L.ell(x + sd * 12, y + 7, 2.6, 3.6), 'metal', 5 if sd > 0 else 3); L.put(L.rect(x + sd * 12, y + 6, 1, 3), 'red', S(5))
def _tail(L, x, y, dx, n=16):   # loose end of the scarf, swinging by dx at its tip
    k = part(L, L.poly([(x - 3, y), (x + 3, y), (x + 3 + dx, y + n), (x - 3 + dx, y + n)]), 'white', 5); q = k & ((L.yy.astype(int) - int(y)) % 8 >= 4); L.m[q] = MATS['sky']; tone(L, k & ~sh(k, 2, 0), 4)
    for a in (-3, -1, 1, 3): L.put(L.rect(x + a + dx, y + n, 1, 3), 'white', S(5))
@lru_cache(None)
def _phone_walk(k):
    L = Layer(); x = 118; bob = (1, 1, 0, 0)[k % 4]; hy = 318 + bob; far, near = _stride(k / 8 + .5, 13, 6), _stride(k / 8, 13, 6); sw = np.cos(k / 8 * 2 * np.pi)
    _leg(L, (x + 2, hy), (x + 2 + far[0], 356 - far[1]), 1, far[2], 1, 1)
    hx, up_ = x + 13 + round(6 * sw), bob - max(0, round(2 * sw)); _limb(L, [(x + 11, 285 + bob), (x + 15 + round(2 * sw), 298 + bob), (hx + 2, 309 + up_)], 9, 8, 'red', 4); part(L, L.ell(hx + 3, 315 + up_, 3.4, 4.4), 'skin', 5); cuff(L, hx + 2, 310 + up_, 4, 3, 5)
    _leg(L, (x - 1, hy), (x - 1 + near[0], 356 - near[1]), 1, near[2]); o = Layer(); _trunk(o, x + 1, 278, (x, 321), 1); _tail(o, x + 1, 288, -round(sw)); _collar(o, x + 2, 277, 'look'); _ear_arm(o, x + 1, round(.5 - .5 * sw)); return ink(merge(L, (o, 0, bob)))
def phone_walk(k=0):
    """Walks to the RIGHT, frame k of 8 (one step = 4 frames, 26 px a step, so 6.5 px a frame), receiver at his ear. Middle x 118, soles y 363. Cord leaves at (112, 283 + (k % 4 < 2))."""
    return _phone_walk(k % 8).copy()
@lru_cache(None)
def _phone_stumble(k):
    L = Layer(); x = 118; bob = (2, 0, 1)[k % 3]; hy = 320 + bob; far, near = _stride(k / 6 + .5, 15, 9), _stride(k / 6, 15, 9); h = 292
    _limb(L, [(x - 12, 288 + bob), (x - 28, 291), (x - 39, h - 1)], 9, 8, 'red', 3); cuff(L, x - 38, h - 1, 3, 5, 4)
    _leg(L, (x + 3, hy), (x + 3 - far[0], 356 - far[1]), -1, far[2], 1); _leg(L, (x + 5, hy), (x + 5 - near[0], 356 - near[1]), -1, near[2], 0, 1)
    o = Layer(); _trunk(o, x - 6, 280, (x + 4, 322), -1); _tail(o, x - 5, 290, (5, 7, 5)[k % 3], 15); _collar(o, x - 8, 278, 'reach'); L = merge(L, (o, 0, bob))
    _rcv(L, x - 45, h - 9, x - 45, h + 10, 1); _fist(L, x - 42, h - 3, 5); q = _limb(L, [(x + 1, 291 + bob), (x - 16, 299 + bob // 2), (x - 32, h + 5)], 10, 8, 'red', 4); [step(L, q & L.line([(x - a, 292), (x - a + 2, 303)], 1), -2) for a in (6, 13, 21, 27)]; cuff(L, x - 33, h + 4, 4, 5, 5); _fist(L, x - 41, h + 4); return ink(L)
def phone_stumble(k=0):
    """Dragged to the LEFT, frame k of 6 (3 frames = one step of 30 px, so 10 px a frame), both hands on the receiver, stretched ahead on the tight cord. Middle x 118, soles y 363. Cord leaves to the left at (70, 292)."""
    return _phone_stumble(k % 6).copy()
@lru_cache(None)
def _phone_fallen():
    L = Layer(); _limb(L, [(92, 326), (80, 332), (73, 334)], 9, 8, 'red', 3); cuff(L, 74, 334, 3, 5, 4)
    for far, o in ((1, -5), (0, 0)):   # shins flat on the ground, toes behind him
        k = part(L, L.poly([(151 + o, 351), (156 + o, 352), (156 + o, 362), (152 + o, 363), (149 + o, 358)]), 'white', 5 - far); tone(L, k & (L.xx > 153 + o), 7 - far); L.put(k & (L.xx == 153 + o), 'red', S(4)); k = _limb(L, [(128 + o, 338), (121 + o, 357), (147 + o, 357)], 13, 8, 'jean', 4 - far); tone(L, k & (L.yy > 359), 3 - far)
        part(L, L.rect(144 + o, 352, 4, 10), 'jean', 6 - far)
        if not far: q = L.rect(115 + o, 352, 6, 6) & k; L.put(q, 'red', S(5)); L.put(grow(q) & ~q & k & ((L.xx + L.yy).astype(int) % 2 == 0), 'paper', S(6))
    k = part(L, L.poly([(93, 318), (104, 311), (118, 315), (134, 325), (142, 334), (143, 345), (136, 351), (116, 347), (102, 338), (92, 332)]), 'red', 4); tone(L, k & L.poly([(88, 330), (104, 336), (118, 344), (136, 348), (130, 356), (90, 344)]), 3); tone(L, k & ~sh(k, -2, 3), 5)
    for q in ([(112, 322), (118, 330), (116, 338)], [(124, 328), (129, 337), (126, 344)]): step(L, k & L.line(q, 1), -2)
    _tail(L, 97, 326, -2, 15); _collar(L, 94, 314, 'reach')
    k = _limb(L, [(108, 324), (103, 340), (95, 353)], 10, 8, 'red', 4); [step(L, k & L.line([(a - 6, b), (a + 4, b + 2)], 1), -2) for a, b in ((107, 332), (103, 339), (99, 346))]; part(L, L.poly([(91, 355), (97, 355), (97, 361), (95, 363), (83, 363), (83, 361), (88, 359)]), 'skin', 6); [tone(L, L.rect(a, 361, 1, 2), 4) for a in (86, 89, 92)]; cuff(L, 95, 353, 5, 3, 5)
    _rcv(L, 66, 324, 66, 344, 1); _fist(L, 70, 334); return ink(L)
def phone_fallen():
    """On his knees, one hand on the ground, the receiver still held out to the LEFT. Middle x 118, ground y 363. Cord leaves to the left at (62, 334)."""
    return _phone_fallen().copy()
@lru_cache(None)
def _phone_back():
    L = back(); x = 50; k = L.rect(x + 18, 353, 14, 54); t = L.poly([(x + 10, 352), (x + 20, 357), (x + 22, 374), (x + 20, 390), (x + 23, 412), (x + 10, 412)]); L.m[k & ~t] = 0; L.put(k & t, 'red', S(5)); L.put(k & t & L.rect(x, 388, 30, 3), 'red', S(3)); outline(L)
    _limb(L, [(x + 17, 360), (x + 31, 377)], 12, 12, 'red', 4); _rcv(L, x + 17, 329, x + 19, 352, 1); part(L, L.poly([(x + 17, 336), (x + 22, 334), (x + 25, 338), (x + 25, 348), (x + 19, 350), (x + 16, 344)]), 'skin', 5); [tone(L, L.rect(x + 16, y, 6, 1), 3) for y in (338, 341, 344)]; tone(L, L.rect(x + 23, 337, 2, 9), 6)
    k = _limb(L, [(x + 31, 377), (x + 23, 353)], 12, 10, 'red', 5); [step(L, k & L.line([(a, b), (a + 9, b - 2)], 1), -2) for a, b in ((x + 24, 371), (x + 21, 363))]; cuff(L, x + 23, 351, 6, 4, 5); return L
def phone_back():
    """From behind, waist up, place of back(): middle x 50, cut at y 412. The receiver is at his right ear, which from behind is screen RIGHT. Cord leaves at (69, 356)."""
    return _phone_back().copy()
@lru_cache(None)
def hand_hook():
    """His free (left) hand, big, hovering palm down above the hook, sleeve coming in from the right. A WIDE layer: already in screen coordinates, use lift(hand_hook(), dx, dy) with 0, 0. Fingertips hang at about (200, 138)."""
    L = Layer(480, 270); T = lambda *p, n=5: tube(L, list(p), 'skin', n, 2.)
    tube(L, [(330, 106, 27), (362, 114, 23), (396, 122, 24)], 'skin', 5, 1.5); T((322, 118, 13), (296, 134, 11), (274, 143, 9.6), (256, 146, 7), n=4)
    F = dict(i=T((292, 90, 12), (254, 78, 10.4), (226, 84, 9.6), (207, 101, 7), n=4), m=T((290, 98, 12.4), (247, 88, 11), (215, 99, 10), (196, 120, 7)), r=T((290, 108, 12), (253, 100, 10.6), (224, 113, 9.6), (208, 134, 6.8)), p=T((294, 119, 11), (264, 115, 9.4), (242, 127, 8.4), (229, 144, 6)))
    b = shape(L, [(276, 88), (300, 80), (336, 80), (356, 92), (360, 116), (352, 132), (326, 134), (298, 131), (280, 122), (284, 110), (278, 100)]); L.put(b, 'skin', S(5)); L.put(grow(b) & ~b & (L.xx > 286) & (L.m != MATS['skin']), 'void', S(2)); tone(L, b & shape(L, [(286, 84), (306, 79), (340, 80), (356, 90), (330, 92), (300, 92)]), 6); tone(L, b & shape(L, [(290, 126), (320, 122), (356, 120), (356, 136), (320, 138)]), 4); tone(L, b & shape(L, [(306, 131), (330, 129), (354, 129), (350, 138), (320, 138)]), 3)
    for x, y in ((290, 90), (287, 98), (288, 108), (293, 119)): e = L.ell(x, y, 6, 5); tone(L, e & ~L.ell(x + 1.5, y - 1.5, 6, 5), 4); tone(L, L.ell(x + 1, y - 1.5, 3.6, 2.4), 6)
    for q in ([(296, 92), (318, 94), (344, 100)], [(296, 101), (318, 103), (344, 108)], [(300, 111), (320, 112), (344, 115)]): step(L, sh(lock(L, q, 3, 0, .4), 0, 2) & b, -1)
    for n, *J in (('i', (246, 78), (229, 84)), ('m', (239, 88), (218, 98)), ('r', (246, 101), (228, 112)), ('p', (259, 115), (246, 124))):
        for a, c in J: [step(L, F[n] & strand(L, [(a + j - 3, c - 7), (a + j, c), (a + j + 1, c + 7)]), -1) for j in (-2, 2)]
    for n, x, y in (('i', 203, 101), ('m', 191, 120), ('r', 203, 134), ('p', 224, 144)): q = L.ell(x, y, 3.2, 5) & F[n]; step(L, grow(q) & F[n] & ~q, -1); L.put(q, 'skin', S(7)); L.put(q & ~sh(q, 0, 1), 'plum', S(6))
    _sleeve(L, [(406, 126, 34), (440, 136, 40), (520, 156, 48)], [(374, 92), (378, 118), (372, 148)], [([(404, 104), (420, 124), (412, 146)], 9), ([(432, 100), (446, 126), (436, 156)], 10), ([(462, 112), (474, 140), (464, 176)], 10)], 75, 4, 5.2); return L

# ------------------------------------------------------------------ The Operator, the hunt: Wren runs, hides, crawls, mends. Small figures: scale and place of phone_stand (middle x 118, soles y 363). Never mirror them
def _lay(L, A, dx=0, dy=0):   # paint layer A over L, in place
    m = sh(A.m, dx, dy); k = m > 0; L.m[k] = m[k]; L.s[k] = sh(A.s, dx, dy)[k]; L.e[k] = sh(A.e, dx, dy)[k]
def _arm_at(L, x, y, s=0, g=0): a = Layer(); _ear_arm(a, x, s, g); _lay(L, a, 0, y - 277)   # _ear_arm for a head with its chin at (x, y): cord leaves at (x - 7 - g, y + 7)
def _wisps(L, x, y, dx, dy):   # hair behind the head, blown to screen left by dx
    for i, (a, b) in enumerate(((-11, -17), (-12, -11), (-12, -5))): k = part(L, lock(L, [(x + a + 4, y + b), (x + a - dx * .5, y + b + 1 + dy * .4), (x + a - dx * (1, .7, .9)[i], y + b + 4 + dy)], 7 - i, 0, 1), 'coat', 4); tone(L, k & ~sh(k, 0, 1), 6)
def _stream(L, x, y, dx, dy, n=32):   # scarf end blown out behind him, to screen left
    k = part(L, lock(L, [(x, y), (x - n * .45, y + dy * .2 - 2), (x - n - dx, y + dy)], 8, .9, 1), 'white', 5); q = k & ((L.xx.astype(int) + 400) % 9 >= 5); L.m[q] = MATS['sky']; tone(L, k & ~sh(k, 0, -2), 4)
    for a in (-3, -1, 1, 3): L.put(L.rect(round(x - n - dx) - 3, round(y + dy) + a, 3, 1), 'white', S(5))
def _palm(L, x, y, d=1, n=6):   # small open hand laid flat against something upright on side d, fingers up
    k = part(L, L.poly([(x - 2 * d, y - 2), (x, y - 8), (x + 3 * d, y - 9), (x + 3 * d, y + 4), (x - 1 * d, y + 4)]), 'skin', n); tone(L, k & (L.yy > y + 2), n - 1); [L.put(L.rect(x + 1, y - a, 2, 1), 'skin', S(n - 2)) for a in (2, 5)]
def _flat(L, x, y, d=1):   # small hand flat on the ground, fingertips towards side d
    k = part(L, L.poly([(x - 3 * d, y - 6), (x + 3 * d, y - 6), (x + 5 * d, y - 3), (x + 10 * d, y - 2), (x + 10 * d, y), (x - 3 * d, y)]), 'skin', 6); [tone(L, L.rect(x + a * d, y - 2, 1, 2), 4) for a in (4, 7)]
RUN = ((15, 0, -14), (4, 0, 0), (-8, 0, 12), (-19, 8, 48), (-23, 17, 72), (-12, 20, 66), (5, 13, 26), (17, 7, -6))   # one leg through 8 frames: ankle ahead of the hip, lift, pitch
@lru_cache(None)
def _phone_run(k, pose):
    L = Layer(); x = 118; j = k % 4; bob = (1, 3, 0, -3)[j]; hy = 318 + bob; near, far = RUN[k], RUN[(k + 4) % 8]; sw = np.cos(k / 8 * 2 * np.pi); X, T = x + 11, 279 + bob
    _wisps(L, X - 1, T - 3, (8, 6, 7, 10)[j], (-4, 1, 4, 0)[j]); _stream(L, X - 8, T + 8, (2, 0, 1, 4)[j], (6, 1, -2, 3)[j])
    e = (X + 7 + 6 * sw, T + 25 - 2 * abs(sw)); h = (e[0] + 9 + 4 * sw, e[1] - 4 - 4 * sw); _limb(L, [(X + 7, T + 8), e, h], 9, 8, 'red', 4); part(L, L.ell(h[0] + 3, h[1] - 4, 3.6, 4.2), 'skin', 5); cuff(L, *h, 4, 3, 5)
    _leg(L, (x + 2, hy), (x + 2 + far[0], 356 - far[1]), 1, far[2], 1, 1); _leg(L, (x - 2, hy), (x - 2 + near[0], 356 - near[1]), 1, near[2])
    f = (0, -1, 1, 3)[j]; part(L, L.poly([(x - 9, T + 22), (x + 6, T + 34), (x + 4, T + 45), (x - 18 - f, T + 43 - f)]), 'red', 3); _trunk(L, x + 7, T + 3, (x - 1, T + 41), 1); _collar(L, X, T, pose); _arm_at(L, X - 1, T, round(2 - 2 * sw)); return ink(L)
def phone_run(k=0, pose='alone'):
    """Runs to the RIGHT, frame k of 8, receiver at his ear. One step = 4 frames = 46 px (11.5 px a frame): 0 contact, 1 down, 2 passing, 3 up (both feet off the ground), then the other leg. Middle x 118, soles y 363. Cord leaves at (121, 286 + (1, 3, 0, -3)[k % 4]). pose = face: 'alone' frightened, 'look' calm."""
    return _phone_run(k % 8, pose).copy()
def _coat_front(L, x, y, h=45):   # the parka from the front, chin at (x, y)
    k = part(L, L.poly([(x - 13, y + 4), (x - 7, y - 1), (x + 7, y - 1), (x + 13, y + 4), (x + 14, y + h * .64), (x + 16, y + h), (x + 2, y + h + 2), (x - 16, y + h), (x - 14, y + h * .64)]), 'red', 4); tone(L, k & (L.xx < x - 7), 3); tone(L, k & (L.xx > x + 6), 5)
    L.put(k & (L.xx == round(x)) & (L.yy > y + 8), 'red', S(1)); L.put(k & (L.xx == round(x) + 2) & (L.yy % 3 < 2), 'red', S(6)); step(L, k & (L.yy > y + h - 3), -1)
    for a in range(15, int(h) - 4, 10): L.put(L.rect(round(x) - 2, y + a, 2, 2), 'metal', S(6))
    for p in ([(x - 5, y + h * .45), (x - 8, y + h * .68), (x - 6, y + h * .92)], [(x + 5, y + h * .42), (x + 8, y + h * .68), (x + 6, y + h * .92)]): step(L, k & L.line(p, 1), -2)
def _shoe_front(L, x, y, n=0):   # sneaker towards us, sole at y
    k = part(L, L.poly([(x - 5, y - 7), (x + 5, y - 7), (x + 7, y - 3), (x + 7, y), (x - 7, y), (x - 7, y - 3)]), 'white', 5 - n); tone(L, k & (L.xx > x), 6 - n); tone(L, k & (L.yy >= y - 1), 7 - n); L.put(k & (L.yy == round(y - 3)), 'red', S(4)); L.put(L.rect(round(x) - 1, round(y) - 6, 3, 1) | L.rect(round(x) - 2, round(y) - 4, 4, 1), 'white', S(2))
def _patch(L, k, x, y, far=0):   # the red patch on his left knee
    q = L.rect(round(x) - 3, round(y) - 3, 7, 6) & k; L.put(q, 'red', S(5 - far)); L.put((grow(q) & ~q) & k & ((L.xx + L.yy).astype(int) % 2 == 0), 'paper', S(6))
@lru_cache(None)
def _phone_run_front(k, pose):
    L = Layer(); x = 118; j = k % 3; sd = 1 if k < 3 else -1; bob = (2, 0, -3)[j]; T = 279 + bob; lean = (1, 0, -1)[j] * sd; X = x + lean; _wisps(L, X + 3, T - 1, 3 + j, (-3, 2, 0)[j])
    def back_leg(s, lift):   # shin folded up behind the knee: only the knee, and the sole below it
        kx = x + s * 7; lift < 10 and _limb(L, [(kx + s, 340), (kx + s, 355 - lift)], 11, 9, 'jean', 2); _shoe_front(L, kx + s * 2 * (lift > 10), 363 - lift, 2); k_ = _limb(L, [(x + s * 7, 320 + bob), (kx + s, 341 + bob - lift * .2)], 14, 13, 'jean', 3); s > 0 and _patch(L, k_, kx + 1, 339 + bob - lift * .2, 1)
    def fore_leg(s, lift, ky):   # knee comes up towards us, foot under it
        kx = x + s * 8; k_ = _limb(L, [(kx, ky + 3), (x + s * 6, 354 - lift)], 13, 10, 'jean', 4); part(L, L.rect(round(x + s * 6) - 5, 352 - lift, 11, 3), 'jean', 6); _shoe_front(L, x + s * 6, 363 - lift); k_ = _limb(L, [(x + s * 7, 321 + bob), (kx, ky)], 15, 15, 'jean', 4); step(L, k_ & (L.yy < 328 + bob), -1); s > 0 and _patch(L, k_, kx, ky)
    if j == 0: back_leg(-sd, 15); fore_leg(sd, 0, 339)
    elif j == 1: fore_leg(sd, 0, 341); fore_leg(-sd, 17, 330)
    else: back_leg(sd, 7); fore_leg(-sd, 9, 333)
    e = (X + 21, T + 22); h = (X + 20 - 7 * (sd < 0), T + 11 + 9 * (sd > 0)); _coat_front(L, X, T); _tail(L, X - 6, T + 10, (3, 1, -3)[j], 14 - j); _collar(L, X, T, pose)
    q = _limb(L, [(X + 12, T + 8), e, h], 10, 9, 'red', 5); step(L, q & L.line([(e[0] - 4, e[1] - 6), (e[0] + 4, e[1] - 5)], 1), -2); cuff(L, *h, 5, 3, 5); _fist(L, h[0] - 1, h[1] - 7); _arm_at(L, X, T, j == 0); return ink(L)
def phone_run_front(k=0, pose='scared'):
    """Runs TOWARDS us, frame k of 6 (3 frames = one step: contact, passing, both feet off the ground). Middle x 118, soles y 363. Cord leaves at about (111 + (1, 0, -1)[k % 3] * (1 if k < 3 else -1), 286 + (2, 0, -3)[k % 3])."""
    return _phone_run_front(k % 6, pose).copy()
@lru_cache(None)
def _phone_crouch(pose):
    L = Layer(); x = 118; k = _limb(L, [(x + 9, 338), (x + 28, 337), (x + 25, 354)], 13, 9, 'jean', 3); _patch(L, k, x + 27, 337, 1); part(L, L.rect(x + 20, 352, 10, 3), 'jean', 5); _shoe(L, x + 24, 356, 0, 1, 1)
    q = _limb(L, [(x + 17, 317), (x + 30, 331), (x + 37, 350)], 9, 8, 'red', 4); _flat(L, x + 39, 363); cuff(L, x + 38, 354, 4, 4, 5)
    k = part(L, L.poly([(x - 33, 350), (x - 28, 351), (x - 28, 361), (x - 32, 362), (x - 35, 357)]), 'white', 5); L.put(k & (L.xx == x - 31), 'red', S(4)); k = _limb(L, [(x - 6, 340), (x - 2, 357), (x - 25, 357)], 14, 9, 'jean', 4); part(L, L.rect(x - 28, 352, 4, 10), 'jean', 6)
    _trunk(L, x + 6, 312, (x - 5, 346), 1); _collar(L, x + 11, 308, pose); _arm_at(L, x + 10, 308, 1); return ink(L)
def phone_crouch(pose='look'):
    """Down on one knee, facing RIGHT, free hand flat on the ground at (163, 363), receiver at his ear. Middle x 118, ground y 363, hat top y 271. Cord leaves at (121, 315). pose = face: 'look', 'alone' (frightened), 'left' (looks back)."""
    return _phone_crouch(pose).copy()
@lru_cache(None)
def _phone_push(to, k):
    L = Layer(); x = 118; d = 1 if to == 'right' else -1; b = (0, 1)[k % 2]; T = 284 + b; X = x + d * 11
    if d > 0:
        _limb(L, [(X + 8, T + 10), (X + 17, T + 23), (x + 39, T + 14)], 9, 8, 'red', 5); cuff(L, x + 39, T + 12, 4, 4, 5); _palm(L, x + 43, T + 9)
        _leg(L, (x - 4, 322 + b), (x + 13, 356), 1, 0, 1, 1); _leg(L, (x - 8, 322 + b), (x - 34, 354), 1, 22)
    else: _leg(L, (x + 4, 322 + b), (x - 13, 356), -1, 0, 1); _leg(L, (x + 8, 322 + b), (x + 34, 354), -1, 22, 0, 1)
    _trunk(L, X - d * 4, T + 3, (x - d * 5, T + 40), d); _collar(L, X, T, 'alone' if d > 0 else 'reach'); _arm_at(L, X, T, 0)
    if d < 0: q = _limb(L, [(X + 9, T + 10), (X - 4, T + 23), (x - 38, T + 21)], 10, 8, 'red', 5); step(L, q & L.line([(X - 8, T + 18), (X - 6, T + 28)], 1), -2); cuff(L, x - 38, T + 20, 4, 5, 5); _palm(L, x - 43, T + 18, -1)
    return ink(L)
def phone_push(to='right', k=0):
    """Braced against a door on side `to`: 'right' door face at x 164, 'left' door face at x 72 (free arm crosses in front). k 0 / 1 = push harder, body 1 px lower. Receiver at his ear. Middle x 118, soles y 363. Cord leaves at (122, 291 + k) for 'right', (100, 291 + k) for 'left'."""
    return _phone_push(to, k % 2).copy()
@lru_cache(None)
def _phone_crawl(k):
    L = Layer(); x = 118; a = (0, 7, 14, 7)[k]; b = (14, 7, 0, 7)[k]; T = 346 - (k % 2)   # a, b: reach of the far and the near arm
    kn = _limb(L, [(x - 12, 351), (x - 34 + b, 353 - b * .6), (x - 56 + b * .6, 356)], 13, 9, 'jean', 3); _patch(L, kn, x - 33 + b, 350 - b * .6, 1); part(L, L.poly([(x - 64 + b * .6, 351), (x - 58 + b * .6, 351), (x - 58 + b * .6, 361), (x - 66 + b * .6, 363)]), 'white', 4)
    _limb(L, [(x + 26, 350), (x + 38 + a, 358), (x + 48 + a, 357)], 9, 8, 'red', 3); _flat(L, x + 52 + a, 363); cuff(L, x + 49 + a, 357, 4, 4, 4)
    k_ = part(L, L.poly([(x - 72 + a * .6, 351), (x - 66 + a * .6, 350), (x - 65 + a * .6, 361), (x - 72 + a * .6, 362), (x - 74 + a * .6, 357)]), 'white', 5); L.put(k_ & (L.xx == round(x - 70 + a * .6)), 'red', S(4)); _limb(L, [(x - 12, 353), (x - 36 + a * .6, 357 - a * .2), (x - 62 + a * .6, 357)], 14, 9, 'jean', 4); part(L, L.rect(x - 66 + a * .6, 352, 4, 10), 'jean', 6)
    k_ = part(L, L.poly([(x + 20, 341), (x + 27, 349), (x + 24, 362), (x - 4, 363), (x - 19, 362), (x - 20, 349), (x - 8, 342), (x + 8, 338)]), 'red', 4); tone(L, k_ & ~sh(k_, 0, 4), 5); tone(L, k_ & (L.yy > 356), 3); [step(L, k_ & L.line([(x + q, 344), (x + q - 3, 352), (x + q + 1, 360)], 1), -2) for q in (-8, 4)]
    X = x + 28; _collar(L, X, T, 'look'); _rcv(L, X - 15, T - 16, X - 11, T + 2)
    q = _limb(L, [(x + 14, 349), (x + 20 + b, 359), (x + 35 + b, 358)], 10, 8, 'red', 5); step(L, q & L.line([(x + 18 + b, 353), (x + 24 + b, 351)], 1), -2); _flat(L, x + 39 + b, 363); cuff(L, x + 36 + b, 357, 4, 4, 5); return ink(L)
def phone_crawl(k=0):
    """On his stomach, crawls to the RIGHT, frame k of 4 (7 px a frame), receiver clamped between ear and shoulder, both arms on the ground. x 44 to 180, ground y 363, hat top y 309: fits under 56 px. Cord leaves at (137, 350)."""
    return _phone_crawl(k % 4).copy()
@lru_cache(None)
def _phone_balance(k):
    o = Layer(); x = 118; deg = (-5, 0, 5, 0)[k]; hy = 318 + k % 2; L = Layer(); near, far = _stride(k / 4 + .06, 9, 7), _stride(k / 4 + .56, 9, 7)
    _leg(L, (x + 1, hy), (x + 1 + far[0], 356 - far[1]), 1, far[2] * .4, 1, 1); _leg(L, (x, hy), (x + near[0], 356 - near[1]), 1, near[2] * .4)
    up_ = (-7, -2, 5, -2)[k]; _limb(o, [(x + 11, 285), (x + 26, 283 + up_ * .5), (x + 38, 280 + up_)], 9, 8, 'red', 5); k_ = part(o, o.rect(x + 41, 276 + up_, 7, 9) | o.rect(x + 47, 275 + up_, 8, 3) | o.rect(x + 47, 278 + up_, 9, 3) | o.rect(x + 47, 281 + up_, 7, 3) | o.line([(x + 43, 276 + up_), (x + 46, 272 + up_)], 2), 'skin', 6); [tone(o, o.rect(x + 48, y + up_, 6, 1), 4) for y in (277, 280)]; cuff(o, x + 39, 280 + up_, 4, 5, 5)
    _trunk(o, x + 1, 278, (x, 321), 1); _tail(o, x + 1, 288, (3, 1, -3, -1)[k]); _collar(o, x + 2, 277, 'look'); _ear_arm(o, x + 1, (3, 1, 0, 1)[k]); _lay(L, tilt(o, deg, x, 320), 0, k % 2); return ink(L)
def phone_balance(k=0):
    """Walks a narrow trunk to the RIGHT, frame k of 4 (4 frames = two short steps of 18 px, 9 px a frame), receiver at his ear, free arm stretched out to the right, the body leaning right (0), upright, left (2), upright. Middle x 118, soles y 363. Cord leaves near (112 + (3, 0, -3, 0)[k], 285)."""
    return _phone_balance(k % 4).copy()
@lru_cache(None)
def _phone_hide(pose, b):
    L = Layer(); x = 118; T = 321 + b; _coat_front(L, x, T, 40); _collar(L, x, T, pose)
    for sd in (-1, 1):   # shins straight up in front of him, knees at the scarf
        k = _limb(L, [(x + sd * 8, 339), (x + sd * 7, 354)], 15, 11, 'jean', 4 + (sd > 0)); tone(L, k & (L.yy < 334), 5 + (sd > 0)); sd > 0 and _patch(L, k, x + 8, 338); part(L, L.rect(x + sd * 7 - 5, 352, 11, 3), 'jean', 6); _shoe_front(L, x + sd * 7, 363)
    q = _limb(L, [(x + 13, T + 9), (x + 20, 345), (x + 2, 348)], 10, 8, 'red', 5); step(L, q & L.line([(x + 15, 339), (x + 23, 337)], 1), -2); cuff(L, x + 1, 348, 3, 5, 5); part(L, L.ell(x - 5, 348, 4, 3.6), 'skin', 6); [tone(L, L.rect(x - 8, y, 5, 1), 4) for y in (347, 349)]; _arm_at(L, x, T, 0); return ink(L)
def phone_hide(pose='look', b=0):
    """Sits small on the floor, facing us, knees up, one arm round them, receiver at his ear. Middle x 118, soles y 363, hat top y 284: fits under 80 px. Cord leaves at (111, 328). pose = face as in head(): 'look', 'left', 'calm', 'scared', 'up'; b 0 / 1 = breath."""
    return _phone_hide(pose, b).copy()
@lru_cache(None)
def _hug():   # both arms round the receiver, f_ coordinates
    L = Layer(); _handset(L, (112, 262), (150, 330))
    _sleeve(L, [(166, 318, 19), (212, 340, 26), (262, 372, 34)], [(154, 300), (160, 318), (158, 336)], [([(186, 306), (194, 326), (188, 346)], 8), ([(214, 316), (224, 342), (216, 366)], 9)], 81, 5, 4.6); tube(L, [(156, 316, 15), (140, 312, 15)], 'skin', 5, 1.5)
    for i in range(4): r = (6.4, 6.6, 6.3, 5.6)[i]; y = 292 + i * 10; k = tube(L, [(140, y + 4, r), (124, y + 1, r), (108, y + 3, r - .4), (97 + i * 2, y + 7, r - 1.4)], 'skin', 5, 2.); step(L, k & strand(L, [(121, y - 6), (119, y + 1), (121, y + 8)]), -1); q = L.ell(100 + i * 2, y + 6, 2.6, 3) & k; step(L, grow(q) & k & ~q, -1); L.put(q, 'skin', S(7))
    _sleeve(L, [(92, 350, 19), (46, 362, 26), (-6, 390, 34)], [(102, 335), (101, 352), (105, 370)], [([(74, 332), (64, 352), (72, 372)], 8), ([(40, 336), (30, 360), (40, 386)], 9)], 82, 4, 4.); tube(L, [(106, 350, 15), (122, 346, 15)], 'skin', 5, 1.5)
    for i in range(4): r = (6.4, 6.6, 6.3, 5.6)[i]; y = 330 + i * 10.5; k = tube(L, [(122, y + 6, r), (140, y + 2, r), (156, y + 3, r - .4), (167 - i * 3, y + 6, r - 1.4)], 'skin', 5, 2.); step(L, k & strand(L, [(143, y - 5), (145, y + 2), (143, y + 9)]), -1); q = L.ell(164 - i * 3, y + 5, 2.6, 3) & k; step(L, grow(q) & k & ~q, -1); L.put(q, 'skin', S(7))
    return L
@lru_cache(None)
def _pinch():   # eyes pressed shut: lines at the outer corners, pushed-up cheeks, a crease between the brows
    L = Layer(); y = EY + 9
    for sd in (-1, 1):
        x = CX + sd * 35; L.put(strand(L, [(x - 14, y + 9), (x, y + 12), (x + 13, y + 8)]), 'skin', S(4)); L.put(strand(L, [(x - 9, y - 9), (x, y - 11), (x + 9, y - 8)]), 'skin', S(4))
        for d in (-3, 2): L.put(strand(L, [(x + sd * 17, y + d), (x + sd * 21, y + d * 2)]), 'skin', S(3))
        L.put(strand(L, [(CX + sd * 4, y - 31), (CX + sd * 3, y - 24)]), 'skin', S(4))
    return L
@lru_cache(256)
def phone_smother(lid='shut', dx=0, dy=0, brows='terrified', mouth='press', ear=1, br=0, nod=12, squeeze=0, iris=1.):
    """Big front face and shoulders, both arms round the receiver, pressed against his chest under the scarf. f_ coordinates and arguments like phone_front; ear 1 = no headset, 2 = headset; nod = chin sunk into the scarf; squeeze = pixels the arms press up. On the wide screen: lift(phone_smother(...), 109, -104) (pin y 11, eyes y 78, chin y 155, hands y 186 to 232). No cord is seen: it is under his arms; if you need one it leaves at (150, 345)."""
    P = [(f_back(), 0, br), (f_head(), 0, nod), (f_eyes(lid, dx, dy, iris), 0, nod), (f_brows(brows), 0, nod), (f_talk(mouth), 0, nod), *[(_pinch(), 0, nod)] * (lid == 'shut'), (f_hat(), 0, nod), (f_body(), 0, br)]
    return merge(*P, *[(headset(), 0, nod)] * (ear == 2), (_hug(), 0, br - squeeze))

# big hands on the WIDE canvas, already in screen coordinates: lift(layer, dx, dy) with 0, 0
NAILS = dict(i=1, m=1, r=1, p=1, t=1)
def _hand(L, o, a, s, side, F, arm, cuff_, seed, nails='imrpt', over='', palm=0):   # a hand seen from its back. o wrist, a = where the fingers point (degrees, 90 up), s size, side 1 = his LEFT hand (free), -1 = right. F: finger -> [(u along, v to the thumb, r)]
    c, z = np.cos(np.radians(a)), np.sin(np.radians(a)); P = lambda u, v, *r: (o[0] + s * (u * c + side * v * z), o[1] - s * (u * z - side * v * c), *[q * s for q in r]); T = lambda q: [P(*p) for p in q]; f = {}; dxy = L.xx - o[0], o[1] - L.yy; u, v = (dxy[0] * c + dxy[1] * z) / s, side * (dxy[0] * z - dxy[1] * c) / s
    def finger(n):
        k = f[n] = tube(L, T(F[n]), 'skin', 5, 2.1); p = np.array([q[:2] for q in F[n]], float); r = [q[2] for q in F[n]]; d = p[-1] - p[-2]; d /= np.hypot(*d); w = np.array((-d[1], d[0]))
        for i in range(1, len(p) - 1):   # skin folds over the joints
            e = p[i + 1] - p[i - 1]; e /= np.hypot(*e); g = np.array((-e[1], e[0]))
            for j in (-2.5, 0, 2.5) if i == 1 and n != 't' else (0,): step(L, k & strand(L, [P(*(p[i] + e * j + g * r[i] * h - e * abs(h) * .8)) for h in (-.7, 0, .7)]), -1)
        if n in nails:
            m = p[-1] - d * .5; q = shape(L, [P(*(m + d * h + w * t * r[-1] * .62)) for h, t in ((-5, -.8), (-6, 0), (-5, .8), (1.5, 1), (4, 0), (1.5, -1))]) & k; step(L, grow(q) & k & ~q, -1); L.put(q, 'skin', S(6)); L.put(q & sh(q, -1, 1), 'plum', S(7)); L.put(q & sh(q, 1, -1) & sh(q, -1, 1), 'skin', S(6)); L.put(q & ~sh(q, 0, 1), 'skin', S(7))
    for n in 'tprmi':
        if n not in over: finger(n)
    b = shape(L, T([(-16, 14), (0, 16), (16, 22), (34, 27), (50, 27), (58, 20), (61, 7), (57, -7), (50, -20), (40, -29), (24, -27), (6, -19), (-16, -15)])); hands_ = np.any([*f.values(), b], 0)
    L.put(grow(b) & ~b & ~hands_, 'void', S(2)); L.put(b, 'skin', S(5)); lit = (.6 * (o[1] - L.yy) + .25 * (L.xx - o[0])) / s; m = float(np.median(lit[b])); tone(L, b & (lit > m + 13), 6); tone(L, b & (lit < m - 14), 4); tone(L, b & (lit < m - 23), 3)
    for n, ku, kv in () if palm else (('i', 54, 20), ('m', 57, 6), ('r', 52, -8), ('p', 43, -20)):   # tendon, knuckle
        q = lock(L, T([(ku - 6, kv * .92), (ku - 22, kv * .72), (ku - 38, kv * .5)]), 4 * s, 0, .4) & b; step(L, sh(q, -1, 2) & b, -1); step(L, q, 1); x, y = P(ku, kv); e = L.ell(x, y, 6 * s, 5 * s) & b; step(L, e & ~L.ell(x + 1.5, y - 1.5, 6 * s, 5 * s), -1); tone(L, e & L.ell(x + 1, y - 1.5, 3.4 * s, 2.4 * s), 6)
    for p, q in (((61, 13), (54, 13)), ((60, -1), (52, 0)), ((53, -14), (45, -13))): tone(L, lock(L, T([p, q]), 3.4 * s, 0, 1), 2)
    for n in over: finger(n); q = b & (L.m == MATS['void']) & (u < F[n][0][0] + 3); L.put(q, 'skin', S(5))   # its root melts into the hand
    if palm: [step(L, b & strand(L, T(q)), -1) for q in ([(48, 22), (34, 8), (10, 4)], [(50, 10), (40, -6), (38, -24)])]
    q = np.array(crv([p[:2] for p in arm], False), float); fo = []
    for i, w in ((3, 7), (6, 8), (9, 9), (12, 9)): d = q[i + 1] - q[i - 1]; d /= np.hypot(*d); g = np.array((-d[1], d[0])); g *= np.sign(g[0]) or 1; e = arm[0][2] * (.55 + .03 * i); fo.append(([tuple(q[i] - g * e), tuple(q[i] + d * 7), tuple(q[i] + g * e * (.2 + i % 2 * .5))], w))
    _sleeve(L, arm, [P(*p) for p in cuff_], fo, seed, 4, 4.8)
FLAT = dict(t=[(4, 14, 12), (22, 31, 10.6), (40, 45, 8.6), (56, 54, 6.4)], i=[(48, 19, 8.8), (74, 27, 7.8), (94, 33, 7), (110, 37, 5.6)], m=[(52, 6, 8.8), (80, 7, 7.8), (102, 8, 7), (120, 9, 5.6)], r=[(48, -8, 8.6), (74, -13, 7.6), (95, -17, 6.8), (111, -20, 5.4)], p=[(40, -21, 8), (60, -32, 7), (75, -40, 6.2), (88, -46, 5)])
CUFF = [(-20, 24), (-16, 10), (-15, 0), (-17, -12), (-21, -24)]
@lru_cache(None)
def hand_flat_ground():
    """His free (left) hand flat on the ground from above, fingers spread and pointing up and left, sleeve from below right. WIDE layer. Middle finger tip at about (228, 62), thumb tip (300, 74), wrist (300, 148): hand 110 px long, so a print 190 to 210 px long is almost twice as big."""
    L = Layer(480, 270); _hand(L, (302, 150), 135, .92, 1, FLAT, [(330, 178, 27), (376, 222, 32), (450, 300, 40)], CUFF, 83); return L
PINCH = dict(t=[(10, 14, 11), (34, 30, 10), (60, 34, 8.4), (80, 25, 6.4)], i=[(50, 19, 8.8), (74, 30, 7.8), (88, 25, 7), (97, 15, 5.6)], m=[(54, 6, 8.8), (80, 9, 7.8), (95, 3, 7), (102, -6, 5.6)], r=[(48, -8, 8.4), (72, -7, 7.6), (84, -13, 7), (88, -21, 5.6)], p=[(40, -21, 8), (58, -24, 7), (68, -29, 6.2), (71, -35, 5)])
@lru_cache(None)
def hand_strip(which=None):
    """His free hand holds a strip of card by its right end, sleeve from the right. WIDE layer. The card's right end is at x 340, y 114 to 162 (place of pbox.cardtop(): x 140 to 340). which None = with a blank strip; for the real card: hand_strip('under'), then cardtop(), then hand_strip('over') (the thumb)."""
    L = Layer(480, 270)
    if which != 'over': _hand(L, (404, 150), 172, .92, 1, dict(t=[(6, 12, 11), (20, 20, 9)], i=[(48, 19, 8.8), (72, 20, 7.8), (90, 17, 7), (102, 14, 5.6)], m=[(52, 6, 8.8), (76, 5, 7.8), (95, 3, 7), (108, 0, 5.6)], r=[(48, -8, 8.6), (72, -11, 7.6), (88, -14, 6.8), (100, -17, 5.4)], p=[(40, -21, 8), (58, -27, 7), (70, -31, 6.2), (80, -34, 5)]), [(438, 156, 26), (480, 172, 31), (540, 200, 38)], CUFF, 84, '', '', 1)
    if which is None: k = part(L, L.poly([(140, 118), (180, 115), (220, 118), (262, 114), (300, 117), (340, 114), (340, 162), (140, 162)]), 'paper', 5); tone(L, k & (L.yy > 159), 4)
    if which != 'under':
        k = tube(L, [(396, 134, 12), (372, 124, 11), (346, 126, 9.6), (326, 134, 8.2), (314, 139, 6.4)], 'skin', 5, 2.1); which or L.put((L.m == MATS['void']) & grow(k) & (L.xx > 386) & (L.yy > 128), 'skin', S(5))
        for x in (346, 350, 328): step(L, k & strand(L, [(x - 1, 114), (x - 2, 128), (x + 3, 144)]), -1)
        q = shape(L, [(322, 131), (314, 134), (309, 140), (314, 143), (322, 139)]) & k; step(L, grow(q) & k & ~q, -1); L.put(q, 'skin', S(7)); L.put(q & ~sh(q, 1, 0), 'plum', S(7))
    return L
PAGE = (((352, 176), 150, FLAT, (289, 105)), ((352, 168), 158, PINCH, (283, 127)), ((292, 148), 152, PINCH, (228, 100)), ((222, 158), 140, PINCH, (169, 97)))
@lru_cache(None)
def _hand_page(k):
    L = Layer(480, 270); o, a, F, _ = PAGE[k]; c, z = np.cos(np.radians(a)), np.sin(np.radians(a)); q = (o[0] - 34 * c, o[1] + 34 * z); _hand(L, o, a, .82, 1, F, [(*q, 23), ((q[0] + 500) / 2 - 20, (q[1] + 262) / 2, 29), (500, 285, 38)], CUFF, 85); return L
def hand_page(k=0):
    """Free hand turns a page from right to left, step k of 4: 0 lies on the right page, 1 pinches its edge, 2 lifts it over the middle, 3 lays it over on the left. Sleeve from below right. WIDE layer. The page is pinched at PAGE[k][3]."""
    return _hand_page(k % 4).copy()
@lru_cache(None)
def hand_point():
    """Free hand from the right, first finger stretched out to the left, the others curled. WIDE layer. Fingertip at (201, 114)."""
    L = Layer(480, 270); _hand(L, (302, 142), 172, .9, 1, dict(t=[(8, 14, 11), (28, 26, 10), (48, 28, 8.4), (62, 20, 6.4)], i=[(48, 19, 8.8), (74, 20, 7.8), (94, 19, 7), (112, 16, 5.4)], m=[(50, 6, 8.8), (72, 4, 8.4), (76, 1, 7.6)], r=[(46, -8, 8.6), (67, -10, 8), (70, -12, 7.2)], p=[(38, -21, 8), (55, -24, 7.2), (58, -25, 6.4)]), [(338, 150, 25), (390, 170, 31), (500, 214, 40)], CUFF, 86, 'it', 'i'); return L
WIRE = ((50, 0), (38, 6), (34, -6), (33, 6), (33, -4))   # hands_wire: half the gap between the hands, roll of the hands in degrees
WPINCH = PINCH | dict(m=[(54, 6, 8.8), (78, 5, 7.8), (86, -4, 7), (84, -12, 5.6)], r=[(48, -8, 8.4), (68, -10, 7.6), (74, -17, 7), (71, -24, 5.6)], p=[(40, -21, 8), (55, -25, 7), (60, -31, 6.2), (57, -37, 5)])
@lru_cache(None)
def _hands_wire(k):
    L = Layer(480, 270); g, r = WIRE[k]; y = 104; g_ = lambda sd: 240 + sd * (g - 8)
    for sd in (-1, 1): w = lock(L, [(240 + sd * 280, 76), (240 + sd * 150, 94), (g_(sd), y)], 9, 1); part(L, w, 'metal', 2); tone(L, w & ~sh(w, 0, 2), 5)
    if k == 0:   # bare ends, a little frayed
        for sd in (-1, 1):
            for d in (-4, 0, 4): q = part(L, lock(L, [(g_(sd), y + d * .4), (g_(sd) - sd * 14, y + d * .7), (g_(sd) - sd * (27 - abs(d)), y + d * 1.3)], 3, .6, 1), 'wood', 6); tone(L, q & ~sh(q, 0, 1), 7)
    else:   # two strands wound round each other: half, one, two, three turns
        X = np.linspace(g_(-1), g_(1), 60); n = (.5, 1, 2, 3)[k - 1]; A = (9, 7, 6, 5)[k - 1]; f = (X - X[0]) / (X[-1] - X[0]); w = A * np.sin(np.pi * f) ** .4
        for i in range(12):   # short pieces, the one that lies in front painted last
            for ph in sorted((0, np.pi), key=lambda p: np.cos(2 * np.pi * n * f[i * 5 + 2] + p)):
                a = slice(i * 5, i * 5 + 6); q = part(L, L.line(list(zip(X[a], (y + w * np.sin(2 * np.pi * n * f + ph))[a])), 5), 'wood', 6 if ph else 5); tone(L, q & ~sh(q, 0, 1), 7 if ph else 6)
    for sd in (-1, 1):
        a = 90 + sd * (38 + r * sd); c, z = np.cos(np.radians(a)), np.sin(np.radians(a)); u, v = 90, 19; o = (240 + sd * g - (u * c + sd * v * z), y + 5 + (u * z - sd * v * c))
        _hand(L, o, a, 1., sd, WPINCH, [(o[0] - 34 * c, o[1] + 34 * z, 27), (o[0] - 90 * c + sd * 8, o[1] + 100 * z, 33), (o[0] - 200 * c + sd * 10, o[1] + 240 * z, 42)], CUFF, 88 + sd, 'imrpt', 'i')
    return L
def hands_wire(k=0):
    """Both hands twist two bare copper wire ends together, held step k of 5: 0 ends apart, 1 crossed, 2, 3, 4 more and more twisted (repeat 3, 4 to go on twisting). Sleeves from below. WIDE layer. The joint is at (240, 104); the wires leave the picture left and right at y 78."""
    return _hands_wire(k % 5).copy()
@lru_cache(None)
def sneakers_low():
    """His two sneakers from the side at floor level, pulled in close, toes to the RIGHT, shins and knees up and out of the picture at the left, red patch on the far (left) knee. WIDE layer. Soles y 250, near shoe x 30 to 120, far shoe x 102 to 192."""
    L = Layer(480, 270)
    for far, x, kn, hip in ((1, 102, (84, 92), (-50, 128)), (0, 30, (16, 98), (-60, 140))):
        k = tube(L, [(*hip, 34), ((hip[0] + kn[0]) / 2, (hip[1] + kn[1]) / 2 - 4, 31), (*kn, 25)], 'jean', 4 - far, 1.2) | tube(L, [(*kn, 25), ((kn[0] + x + 26) / 2 + 1, 146, 23), (x + 26, 200, 20)], 'jean', 4 - far, 1.2)
        for p, w in (([(kn[0] - 12, 104), (kn[0] + 4, 112), (kn[0] + 20, 108)], 6), ([(x + 6, 158), (x + 20, 166), (x + 38, 160)], 6), ([(x + 10, 182), (x + 26, 176), (x + 40, 180)], 5)): step(L, k & lock(L, p, w, 0, .3), -1); step(L, k & lock(L, [(a, b + 3) for a, b in p], w * .6, 0, .3), 1)
        if far: q = k & L.poly([(kn[0] - 6, 78), (kn[0] + 18, 82), (kn[0] + 15, 106), (kn[0] - 9, 102)]); L.put(q, 'red', S(4)); tone(L, q & (L.xx > kn[0] + 6), 5); e = grow(grow(q)) & ~q & k; L.put(e & (((L.xx + L.yy).astype(int) // 3) % 2 == 0), 'paper', S(6))
        w = part(L, shape(L, [(x + 12, 206), (x + 24, 202), (x + 46, 206), (x + 48, 220), (x + 10, 220)]), 'white', 3)   # sock
        u = part(L, shape(L, [(x + 3, 216), (x + 10, 209), (x + 18, 215), (x + 34, 217), (x + 46, 209), (x + 54, 217), (x + 68, 226), (x + 82, 230), (x + 89, 238), (x + 88, 246), (x + 2, 246), (x + 1, 230)]) & (L.xx > x) & (L.xx < x + 89), 'white', 5 - far)   # upper
        tone(L, u & (L.yy > 236), 4 - far); tone(L, u & shape(L, [(x + 48, 212), (x + 66, 225), (x + 80, 230), (x + 70, 231), (x + 50, 220)]), 6 - far); t = u & (L.xx > x + 71 + (L.yy - 238) * .3); tone(L, t, 6 - far); step(L, t & ~sh(t, 1, 0), -3); q = u & (L.xx < x + 13); tone(L, q, 4 - far); step(L, q & ~sh(q, -1, 0), -2)
        for i in range(4): a, b = x + 50 + i * 6, 216 + i * 4; q = part(L, L.line([(a - 7, b + 7), (a + 3, b)], 3), 'white', 6 - far); L.put(L.rect(a - 8, b + 8, 2, 2), 'metal', S(2))   # laces
        q = part(L, L.poly([(x, 241), (x + 90, 241), (x + 90, 246), (x + 86, 250), (x + 3, 250), (x, 247)]), 'white', 7 - far); L.put(q & (L.yy >= 243) & (L.yy < 245), 'red', S(4 - far)); step(L, q & (L.yy > 248), -2)
        c = part(L, L.poly([(x + 3, 190), (x + 48, 186), (x + 50, 205), (x + 5, 209)]), 'jean', 6 - far); tone(L, c & (L.xx < x + 14), 5 - far); step(L, c & (L.yy > 203) & (L.xx.astype(int) % 5 < 3), -1)   # turned-up cuff
    return L
@lru_cache(None)
def _run_feet_low(k, far):
    L = Layer(480, 270); z = .66; a = np.radians((-16, 0, 36)[k]); c, n = np.cos(a), np.sin(a); X, Y = 240, 200
    P = lambda *q: [(X + z * ((u - 26) * c - (v - 250) * n), Y + z * ((u - 26) * n + (v - 250) * c)) for u, v in q]   # measured like sneakers_low() (heel u 0, toe u 90, sole v 250), drawn a third smaller, turned round the sole under the ankle
    U, V = ((L.xx - X) * c + (L.yy - Y) * n) / z + 26, (-(L.xx - X) * n + (L.yy - Y) * c) / z + 250
    (ax, ay), = P((26, 200)); kx, ky = ax + (-16, 13, 44)[k], ay - (66, 67, 52)[k]; hx, hy = kx + (-34, -8, 24)[k], ky - 130
    j = tube(L, [(hx, hy, 23), ((kx + hx) / 2, (ky + hy) / 2, 21), (kx, ky, 16.5)], 'jean', 4 - far, 1.2) | tube(L, [(kx, ky, 16.5), ((kx + ax) / 2 + 1, (ky + ay) / 2, 15), (ax, ay, 13)], 'jean', 4 - far, 1.2)
    for p, w in (([(kx - 9, ky + 5), (kx + 2, ky + 9), (kx + 12, ky + 6)], 4), ([((kx + ax) / 2 - 10, (ky + ay) / 2 + 2), ((kx + ax) / 2, (ky + ay) / 2 + 7), ((kx + ax) / 2 + 11, (ky + ay) / 2 + 3)], 4), ([(ax - 10, ay - 10), (ax, ay - 14), (ax + 10, ay - 11)], 3)): step(L, j & lock(L, p, w, 0, .3), -1); step(L, j & lock(L, [(x, y + 2) for x, y in p], w * .6, 0, .3), 1)
    if far: q = j & L.poly([(kx - 5, ky - 9), (kx + 11, ky - 7), (kx + 9, ky + 9), (kx - 7, ky + 7)]); L.put(q, 'red', S(4)); tone(L, q & (L.xx > kx + 4), 5); e = grow(grow(q)) & ~q & j; L.put(e & (((L.xx + L.yy).astype(int) // 2) % 2 == 0), 'paper', S(6))
    part(L, shape(L, P((12, 206), (24, 202), (46, 206), (48, 220), (10, 220))), 'white', 3)   # sock
    u = part(L, shape(L, P((3, 216), (10, 209), (18, 215), (34, 217), (46, 209), (54, 217), (68, 226), (82, 230), (89, 238), (88, 246), (2, 246), (1, 230))) & (U > 0) & (U < 89), 'white', 5 - far)   # upper
    tone(L, u & (V > 236), 4 - far); tone(L, u & shape(L, P((48, 212), (66, 225), (80, 230), (70, 231), (50, 220))), 6 - far); t = u & (U > 71 + (V - 238) * .3); tone(L, t, 6 - far); step(L, t & ~sh(t, 1, 0), -3); q = u & (U < 13); tone(L, q, 4 - far); step(L, q & ~sh(q, -1, 0), -2)
    for i in range(4): x, y = 50 + i * 6, 216 + i * 4; part(L, L.line(P((x - 7, y + 7), (x + 3, y)), 2), 'white', 6 - far); (ex, ey), = P((x - 8, y + 8)); L.put(L.rect(round(ex), round(ey), 1, 1), 'metal', S(2))   # laces
    q = part(L, L.poly(P((0, 240), (90, 240), (90, 246), (86, 250), (3, 250), (0, 247))), 'white', 7 - far); L.put(q & (V >= 242.6) & (V < 245.4), 'red', S(4 - far)); step(L, q & (V > 248.2), -2)
    w = part(L, L.poly(P((3, 188), (48, 184), (50, 205), (5, 209))), 'jean', 6 - far); tone(L, w & (U < 14), 5 - far); step(L, w & (V > 203) & (L.xx.astype(int) % 4 < 2), -1)   # turned-up cuff
    return L
def run_feet_low(k=0, far=0):
    """ONE of his running legs, large, from floor level, toes to the RIGHT: k 0 reaches forward (heel first), 1 flat on the ground, 2 pushes off (toe down). far 0 = his right leg, near us; 1 = his left leg, a step darker, with the red patch. WIDE layer. Sole y 200 under the ankle (x 240), shoe 60 px long, the thigh leaves the picture at the top (shift it by at most 30 px down). Same shoe as sneakers_low(), a third smaller."""
    return _run_feet_low(k, far).copy()

# ---- eyes on the ground
TURN['ground'] = 5; EYE_S['ground'] = ('....', 'KKKK', 'SKKK', 'WWDD', '.SDD')   # turned like 'look', the lids low, the pupils down
@lru_cache(64)
def _phone_walk_low(k):
    L = Layer(); x = 118; i = int(k); bob = (1, 1, 0, 0)[i % 4]; hy = 318 + bob; far, near = _stride(k / 8 + .5, 13, 6), _stride(k / 8, 13, 6); sw = np.cos(i / 8 * 2 * np.pi)
    _leg(L, (x + 2, hy), (x + 2 + far[0], 356 - far[1]), 1, far[2], 1, 1)
    hx, up_ = x + 13 + round(6 * sw), bob - max(0, round(2 * sw)); _limb(L, [(x + 11, 285 + bob), (x + 15 + round(2 * sw), 298 + bob), (hx + 2, 309 + up_)], 9, 8, 'red', 4); part(L, L.ell(hx + 3, 315 + up_, 3.4, 4.4), 'skin', 5); cuff(L, hx + 2, 310 + up_, 4, 3, 5)
    _leg(L, (x - 1, hy), (x - 1 + near[0], 356 - near[1]), 1, near[2]); o = Layer(); _trunk(o, x + 1, 278, (x, 321), 1); _tail(o, x + 1, 288, -round(sw)); _collar(o, x + 2, 277, 'ground'); _ear_arm(o, x + 1, round(.5 - .5 * sw)); return ink(merge(L, (o, 0, bob)))
def phone_walk_low(k=0):
    """phone_walk with his eyes on the ground. k 0..8 may be a fraction: between two drawn poses only the legs go on. Same place and cord as phone_walk."""
    return _phone_walk_low(k % 8).copy()

# ---- Stay: his finger on the bell
@lru_cache(None)
def hand_bell():
    """His free (left) hand from the right, first finger stretched out to press something, the others curled. Normal layer, not a wide one. Fingertip at (105, 203), cuff at x 212, the sleeve leaves the picture on the right at y 235 to 300. Shift it only to the right."""
    L = Layer(); _hand(L, (204, 240), 167, .93, 1, dict(t=[(8, 14, 11), (28, 26, 10), (46, 24, 8.4), (58, 14, 6.4)], i=[(48, 19, 8.8), (74, 21, 7.8), (94, 19, 7), (110, 15, 5.8)], m=[(50, 6, 8.8), (72, 4, 8.4), (76, 1, 7.6)], r=[(46, -8, 8.6), (67, -10, 8), (70, -12, 7.2)], p=[(38, -21, 8), (55, -24, 7.2), (58, -25, 6.4)]), [(236, 248, 24), (268, 260, 28), (340, 292, 33)], CUFF, 87, 'it', 'i'); return L

# ---- walking away from us (Part 3): a leg cycle on planted feet, drawn new for every size
BW, BH, BX, BY = 90, 176, 45, 142   # small canvas of back_walk; the point on the ground under him is (BX, BY)
@lru_cache(256)
def _back_walk(s, left, right, sw, fy, bob, d):
    L = Layer(w=BW, h=BH); big = d > .62; mid = d > .46; X = lambda a: BX + a * s; Y = lambda b: BY + fy + b * s + bob; P = lambda *q: L.poly([(X(a), Y(b)) for a, b in q]); R = lambda x, y, w, h: L.rect(round(X(x)), round(Y(y)), max(1, round(w * s)), max(1, round(h * s))); pt = lambda k, m, n: part(L, k, m, n, big)
    def leg(sd, f):   # f = (screen y of the sole from the ground point, height in the air, how far the heel is up 0..1)
        dy, up_, heel = f; dark = dy < 0; gx, gy = BX + sd * 6.6 * s, BY + fy + dy; ay = gy - up_ * s - 6 * s - 5 * s * heel; hx, hy = X(sd * 6.5), Y(-46); kn = min(1, up_ / 9 + heel * .6); kx, ky = (hx + gx) / 2 + sd * 1.5 * s * kn, hy + (ay - hy) * .5 + 5 * s * kn
        k = np.zeros(L.m.shape, bool)
        for (ax, y0, r0), (bx, y1, r1) in (((hx, hy, 6.6), (kx, ky, 5.6)), ((kx, ky, 5.6), (gx, ay, 4.6))): k |= L.poly([(ax - r0 * s, y0), (ax + r0 * s, y0), (bx + r1 * s, y1), (bx - r1 * s, y1)]) | L.ell(bx, y1, r1 * s, max(1, 2 * s))
        n = 4 - dark; pt(k, 'jean', n); tone(L, k & (L.xx < gx - 2 * s), n - 1); tone(L, k & (L.xx > gx + 2 * s), n + 1); step(L, k & (L.yy < hy + 9 * s), -1)
        if d > .70: [step(L, k & L.line([(kx - 4 * s, ky + o), (kx + 3 * s, ky + o + 2)], 1), -1) for o in (-2, 2)]; step(L, k & L.line([(gx - 3 * s, ay - 7 * s), (gx + 3 * s, ay - 5 * s)], 1), -1)
        b = gy - up_ * s; q = pt(L.poly([(gx - 5 * s, b - 6 * s), (gx + 5 * s, b - 6 * s), (gx + (5.6 - heel) * s, b), (gx - (5.6 - heel) * s, b)]) if heel < .3 else L.poly([(gx - 4.6 * s, b - (7 + 6 * heel) * s), (gx + 4.6 * s, b - (7 + 6 * heel) * s), (gx + 5 * s, b - 4 * s), (gx + 4 * s, b), (gx - 4 * s, b), (gx - 5 * s, b - 4 * s)]), 'white', 5 - dark)   # heel, or the whole sole when the foot is up
        if heel < .3: L.put(q & (L.yy > b - 2.4 * s - .5) & (L.yy <= b - 1.4 * s), 'red', S(4)); tone(L, q & (L.yy > b - 1.2 * s), 6)
        else: tone(L, q & (L.xx < gx + 3 * s) & (L.yy > b - (5 + 6 * heel) * s), 4); mid and L.put(q & (np.abs(L.xx - gx) < 3 * s) & (L.yy.astype(int) % 2 == 0), 'red', S(3))
        c = pt(L.poly([(gx - 5.6 * s, ay - 2 * s), (gx + 5.6 * s, ay - 2 * s), (gx + 5.6 * s, ay + 1.4 * s), (gx - 5.6 * s, ay + 1.4 * s)]), 'jean', 6 - dark); tone(L, c & (L.xx < gx - 2 * s), 5 - dark)
    for sd, f in sorted(((-1, left), (1, right)), key=lambda q: q[1][0]): leg(sd, f)
    def arm(sd, a):   # a = -1 swung away from us .. 1 swung back towards us
        n = 5 if sd > 0 else 3; hx, hy = sd * (18 - .8 * (a < 0)), -49 + (3.5 if a > 0 else 6) * a
        k = pt(P((sd * 9, -84), (sd * 14, -82), (sd * 19, -68), (hx + sd * 3.5, hy), (hx - sd * 3.5, hy), (sd * 12, -66)), 'red', n); tone(L, k & ~sh(k, -1, 1), n + 1)
        if d > .58: [step(L, k & L.line([(X(sd * 11), Y(y + 1)), (X(sd * 20), Y(y))], 1), -2) for y in (-69, -63, -57)]
        h = pt(L.ell(X(hx), Y(hy + 5.5), 3.3 * s, 4.4 * s), 'skin', 5 + (sd > 0)); step(L, h & (L.yy > Y(hy + 7)), -1); c = pt(L.ell(X(hx), Y(hy + .5), 4.4 * s, 2.7 * s), 'white', 5 - (sd < 0)); tone(L, c & (L.yy < Y(hy)), 6)
    for sd, a in ((-1, sw), (1, -sw)):
        if a < 0: arm(sd, a)
    k = pt(P((-13, -82), (-7, -88), (7, -88), (13, -82), (14.5, -58), (16, -42), (6, -40), (-6, -40), (-16, -42), (-14.5, -58)), 'red', 4); tone(L, k & (L.xx < X(-8)), 3); tone(L, k & (L.xx > X(8)), 5); step(L, k & (L.yy > Y(-43)), -1)
    if big: L.put(k & (np.abs(L.xx - BX) < .6) & (L.yy > Y(-49)), 'red', S(2)); [step(L, k & L.line([(X(a), Y(-49)), (X(a * 1.15), Y(-42))], 1), -1) for a in (-11, 10)]
    for sd, a in ((-1, sw), (1, -sw)):
        if a >= 0: arm(sd, a)
    # the green backpack: lid, pocket with the red tag, two straps with buckles
    k = pt(P((-11, -77), (11, -77), (13, -70), (13, -50), (11, -46), (-11, -46), (-13, -50), (-13, -70)), 'leaf', 5); tone(L, k & (L.xx < X(-7)), 4); tone(L, k & (L.xx > X(8)), 6); tone(L, k & (L.yy > Y(-49)), 3)
    if mid: q = pt(P((-9, -61), (9, -61), (9, -49), (-9, -49)), 'leaf', 5); tone(L, q & (L.yy < Y(-59.5)), 6); tone(L, q & (L.xx < X(-6)), 4)
    q = pt(P((-11, -78), (11, -78), (13.5, -67), (0, -64), (-13.5, -67)), 'leaf', 6); tone(L, q & (L.xx < X(-6)), 5); tone(L, q & (L.yy > Y(-68)) , 5); tone(L, q & (L.xx > X(5)) & (L.yy < Y(-73)), 7)
    if mid:
        for a in (-6, 5): L.put(R(a, -71, 2, 13), 'wood', S(4)); L.put(R(a, -63, 2, 2), 'metal', S(7))
        L.put(R(-1.5, -56, 4, 4), 'red', S(5)); big and L.put(R(-.5, -55, 1, 1), 'white', S(7))
    # the hood worn down over it, its fur, scarf, headphones
    k = pt(P((-14, -85), (14, -85), (11, -75), (4, -70), (-4, -70), (-11, -75)), 'red', 4); tone(L, k & (L.xx > X(4)), 5); tone(L, k & (L.xx < X(-6)), 3)
    for i in range(round(-15 * s), round(15 * s) + 1): y = Y(-85 + 4 * (i / (15 * s)) ** 2); L.put(L.rect(BX + i, round(y - 1.5 * s), 1, max(2, round((4 + (i // 2) % 2) * s))), 'white', S(5 + (i > 5 * s) - (i < -6 * s)))
    k = pt(P((-11, -93), (11, -93), (12, -88), (0, -86.5), (-12, -88)), 'white', 6); L.put(k & (((L.xx - BX) / s + 40).astype(int) % 8 < 4), 'jean', S(5)) if mid else None
    if mid: k = pt(P((3, -88), (9, -88), (10 + sw, -68), (4 + sw, -68)), 'white', 6); L.put(k & (((L.yy - Y(-88)) / s).astype(int) % 8 >= 4), 'jean', S(5))
    for sd in (-1, 1): k = pt(L.ell(X(sd * 12.5), Y(-88), 2.9 * s, 4 * s), 'metal', 5 if sd > 0 else 4); mid and L.put(R(sd * 12.5 - .5, -89, 1, 3), 'red', S(5))
    # hair to the nape, the blue knit hat
    k = pt(P((-12, -106), (12, -106), (14, -97), (13, -89), (9, -91), (7, -87), (2, -90), (-3, -87), (-7, -91), (-11, -88), (-14, -93), (-13.5, -100)), 'coat', 4); tone(L, k & (L.xx < X(-7)), 3); tone(L, k & (L.xx > X(9)), 5)
    if d > .66: [L.put(k & L.line([(X(a), Y(-104)), (X(a + b), Y(-91))], 1), 'coat', S(6)) for a, b in ((-9, -1), (-4, 0), (2, -1), (7, 1), (10, 1))]
    k = pt(P((-13, -108), (-12, -115), (-8, -120), (-2, -122), (4, -121.5), (9, -118), (12, -114), (13, -108)), 'jean', 5); u = (L.xx - BX) / (13 * s); n = np.where(u > .5, 6, np.where(u > -.45, 5, 4)); L.s[k] = S(n)[k]
    if d > .54: step(L, k & (((L.xx - BX).astype(int) + 60) % 3 == 0), -1)
    k = pt(P((-14, -110), (0, -111), (14, -110), (14, -103), (0, -102), (-14, -103)), 'jean', 6); L.s[k] = S(n + 1)[k]
    if mid: step(L, k & (((L.xx - BX).astype(int) + 60) % 3 == 0), -2)
    M = L.m > 0; e = M & ~sh(M, 1, 0) & (L.yy < Y(-44)); L.put(e, 'fog1', S(6 if d > .74 else 5 if d > .64 else 4 if d > .55 else 3)) if mid else step(L, e, -1); return ink(L)   # the cold edge fades with the distance, never in one frame
def back_walk(s=1., left=(0, 0, 0), right=(0, 0, 0), swing=0., fy=0., bob=0, detail=None):
    """From behind, walking AWAY from us, with his backpack. s = size (1: 122 px high, as standing_wide; made for 1 .. .3, every size is drawn, never scaled). left, right = foot: (screen y of its sole from the ground point, height in the air 0..9, heel up 0..1). swing -1..1: his left arm towards us at 1. fy = fraction of a pixel of the ground point, bob = whole pixels.
    -> a SMALL Layer; the ground point under him is (BX, BY) = (45, 142): stamp it there. Keep the planted foot on one row of the screen and he does not slide. detail = how much is drawn (default s); fade between two of them, a switch shows."""
    return _back_walk(s, left, right, swing, fy, bob, detail or s).copy()

# ---- Never Hang Up First: his thumb on a coin
THUMB = (130, 170)   # hand_thumb: where the tip of the thumb touches
@cached
def _hand_thumb(press, turn):
    L = Layer(420, 480); a, s = 182 + 3.5 * turn, .90; c, z = np.cos(np.radians(a)), np.sin(np.radians(a)); u, v = 91, 27 + 2.5 * press; o = (THUMB[0] + 14 - s * (u * c + v * z), THUMB[1] + s * (u * z - v * c))
    _hand(L, o, a, s, 1, dict(t=[(-4, 2, 15), (30, 26, 14.6), (62, 31 - 1.5 * press, 12.2), (u - 3, v, 13.2)], i=[(48, 15, 11), (70, 12, 11), (86, 6, 10.4), (90, -2, 9.4)], m=[(50, 2, 11), (72, -4, 11), (85, -11, 10.4), (86, -17, 9)], r=[(47, -11, 10.6), (67, -19, 10.6), (77, -26, 9.8), (76, -31, 8.6)], p=[(41, -22, 9.6), (57, -33, 9.4), (64, -39, 8.8), (62, -43, 7.6)]),
          [(o[0] + 30, o[1] - 2 * turn + 2, 24), (o[0] + 62, o[1] + 5 - 3 * turn, 29), (460, o[1] + 30 - 6 * turn, 37)], CUFF, 88, 't', 't')
    k = L.ell(THUMB[0] + 14, THUMB[1] - 1, 9, 8) & (L.m == MATS['plum'])
    if press: L.put(k, 'skin', S(7))   # the blood is pressed out of the nail
    return L
@lru_cache(None)
def hand_thumb(press=0, turn=0):
    """His free (left) hand from the right, a loose fist with the thumb stretched out to push something. press 0..2: the last joint gives way under the force and the nail turns pale; turn 0..6: the hand tips down round the thumb's tip, 3.5 degrees a step, to rub along something low. Tip of the thumb at THUMB. The layer is 420 wide, so the sleeve still reaches the picture's edge when the hand goes far to the left; cuff about 100 px right of the tip."""
    return _hand_thumb(press, turn)

if __name__ == '__main__':
    import time
    O = '/tmp/claude-0/s/087405508710/scratchpad/wren/'; os.makedirs(O, exist_ok=True)
    for f, T in ((shot_glance, 2.3), (shot_ask, 3.1)):
        for i, t in enumerate((0, T / 2, T - 1 / 30)):
            im = f(t, T); assert im.shape == (H, W, 3) and im.dtype == np.uint8 and np.array_equal(im, f(t, T)), f.__name__
            save(im, f'{O}{f.__name__}_{i}.png', 3)
        a = time.time(); fr = [f(k * T / 20, T) for k in range(20)]; b = (time.time() - a) / 20; assert b < .12, b; print(f.__name__, 'ms per frame', round(b * 1000))
        Image.fromarray(up(np.concatenate(fr[1::5] + fr[3::5], 1), 1)).save(f'{O}{f.__name__}_strip.png')
        for q in (1.2, 4.0): f(q * .7, q)
    bg = Layer(); bg.put(bg.rect(-PAD, -PAD, W + 2 * PAD, H + 2 * PAD), 'sky', S(1)); one = lambda l: compose([(bg, 0, 0, 1), (l, 0, 0, 1)])
    save(np.concatenate([one(l)[30:350] for _, l in sheet_faces()], 1), O + 'sheet_faces.png', 2)
    save(np.concatenate([one(merge(bag(), seated(p)))[240:370, 60:140] for p in ('calm', 'scared', 'look', 'up')], 1), O + 'seated.png', 5)
    sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../01_never_wait_alone')); import wide; P = wide.parts(); P['bag'] = bag(); fr = []
    for p in ('calm', 'scared', 'look', 'up'): P['me'] = seated(p); fr.append(wide.wide(1., him=p in ('scared', 'look')))
    save(fr[2], O + 'wide_look.png', 3); save(np.concatenate([f[240:372, 55:145 + 60 * (i in (1, 2))] for i, f in enumerate(fr)], 1), O + 'seated_wide.png', 4)
    for i, p in enumerate(('reach', 'alone')): P['me'] = standing_wide(p); fr[i] = wide.wide(1., him=False)[232:372, 45:165]
    save(np.concatenate(fr[:2] + [one(standing_wide(p))[232:372, 45:165] for p in ('reach', 'alone')], 1), O + 'standing_wide.png', 4)
    save(one(standing())[225:405, 85:185], O + 'standing.png', 5)

# ---- The Whistler: walking with empty hands
@lru_cache(None)
def _phone_walk_free(k, pose):   # _phone_walk_low with his right arm hanging and swinging instead of at the ear
    L = Layer(); x = 118; i = int(k); bob = (1, 1, 0, 0)[i % 4]; hy = 318 + bob; far, near = _stride(k / 8 + .5, 13, 6), _stride(k / 8, 13, 6); sw = np.cos(i / 8 * 2 * np.pi)
    _leg(L, (x + 2, hy), (x + 2 + far[0], 356 - far[1]), 1, far[2], 1, 1)
    hx, up_ = x + 13 + round(6 * sw), bob - max(0, round(2 * sw)); _limb(L, [(x + 11, 285 + bob), (x + 15 + round(2 * sw), 298 + bob), (hx + 2, 309 + up_)], 9, 8, 'red', 4); part(L, L.ell(hx + 3, 315 + up_, 3.4, 4.4), 'skin', 5); cuff(L, hx + 2, 310 + up_, 4, 3, 5)
    _leg(L, (x - 1, hy), (x - 1 + near[0], 356 - near[1]), 1, near[2]); o = Layer(); _trunk(o, x + 1, 278, (x, 321), 1); _tail(o, x + 1, 288, -round(sw)); _collar(o, x + 2, 277, pose)
    hx, up_ = x - 14 - round(7 * sw), -max(0, round(-2 * sw)); q = _limb(o, [(x - 11, 285), (x - 15 - round(3 * sw), 298), (hx, 309 + up_)], 9, 8, 'red', 3); step(o, q & ~sh(q, -1, 1), 1); part(o, o.ell(hx, 316 + up_, 3.4, 4.4), 'skin', 5); cuff(o, hx, 310 + up_, 4, 3, 4)
    return ink(merge(L, (o, 0, bob)))
def phone_walk_free(k=0, pose='look'):
    """phone_walk_low without the phone: both arms swing. Walks to the RIGHT, k 0..8 may be a fraction; pose as in head(). Middle x 118, soles y 363."""
    return _phone_walk_free(k % 8, pose).copy()
@lru_cache(None)
def _phone_run_free(k, pose):   # _phone_run without the phone: the near arm swings bent, against the far one
    L = Layer(); x = 118; j = k % 4; bob = (1, 3, 0, -3)[j]; hy = 318 + bob; near, far = RUN[k], RUN[(k + 4) % 8]; sw = np.cos(k / 8 * 2 * np.pi); X, T = x + 11, 279 + bob
    _wisps(L, X - 1, T - 3, (8, 6, 7, 10)[j], (-4, 1, 4, 0)[j]); _stream(L, X - 8, T + 8, (2, 0, 1, 4)[j], (6, 1, -2, 3)[j])
    e = (X + 7 + 6 * sw, T + 25 - 2 * abs(sw)); h = (e[0] + 9 + 4 * sw, e[1] - 4 - 4 * sw); _limb(L, [(X + 7, T + 8), e, h], 9, 8, 'red', 4); part(L, L.ell(h[0] + 3, h[1] - 4, 3.6, 4.2), 'skin', 5); cuff(L, *h, 4, 3, 5)
    _leg(L, (x + 2, hy), (x + 2 + far[0], 356 - far[1]), 1, far[2], 1, 1); _leg(L, (x - 2, hy), (x - 2 + near[0], 356 - near[1]), 1, near[2])
    f = (0, -1, 1, 3)[j]; part(L, L.poly([(x - 9, T + 22), (x + 6, T + 34), (x + 4, T + 45), (x - 18 - f, T + 43 - f)]), 'red', 3); _trunk(L, x + 7, T + 3, (x - 1, T + 41), 1); _collar(L, X, T, pose); e = (X - 16 - 5 * sw, T + 23 - 3 * abs(sw)); h = (e[0] + 6 - 13 * sw, e[1] + 7 - 12 * max(0, -sw)); q = _limb(L, [(X - 11, T + 8), e, h], 10, 8, 'red', 4); step(L, q & ~sh(q, -1, 1), 1); part(L, L.ell(h[0] + 2, h[1] + 4, 3.8, 4.2), 'skin', 6); cuff(L, *h, 4, 3, 5); return ink(L)
def phone_run_free(k=0, pose='alone'):
    """phone_run without the phone. Runs to the RIGHT, frame k of 8, 11.5 px of way a frame. Middle x 118, soles y 363."""
    return _phone_run_free(k % 8, pose).copy()
@lru_cache(None)
def _phone_run_front_free(k, pose):   # _phone_run_front without the phone: both arms pump
    L = Layer(); x = 118; j = k % 3; sd = 1 if k < 3 else -1; bob = (2, 0, -3)[j]; T = 279 + bob; lean = (1, 0, -1)[j] * sd; X = x + lean; _wisps(L, X + 3, T - 1, 3 + j, (-3, 2, 0)[j])
    def back_leg(s, lift):   # shin folded up behind the knee: only the knee, and the sole below it
        kx = x + s * 7; lift < 10 and _limb(L, [(kx + s, 340), (kx + s, 355 - lift)], 11, 9, 'jean', 2); _shoe_front(L, kx + s * 2 * (lift > 10), 363 - lift, 2); k_ = _limb(L, [(x + s * 7, 320 + bob), (kx + s, 341 + bob - lift * .2)], 14, 13, 'jean', 3); s > 0 and _patch(L, k_, kx + 1, 339 + bob - lift * .2, 1)
    def fore_leg(s, lift, ky):   # knee comes up towards us, foot under it
        kx = x + s * 8; k_ = _limb(L, [(kx, ky + 3), (x + s * 6, 354 - lift)], 13, 10, 'jean', 4); part(L, L.rect(round(x + s * 6) - 5, 352 - lift, 11, 3), 'jean', 6); _shoe_front(L, x + s * 6, 363 - lift); k_ = _limb(L, [(x + s * 7, 321 + bob), (kx, ky)], 15, 15, 'jean', 4); step(L, k_ & (L.yy < 328 + bob), -1); s > 0 and _patch(L, k_, kx, ky)
    if j == 0: back_leg(-sd, 15); fore_leg(sd, 0, 339)
    elif j == 1: fore_leg(sd, 0, 341); fore_leg(-sd, 17, 330)
    else: back_leg(sd, 7); fore_leg(-sd, 9, 333)
    e = (X + 21, T + 22); h = (X + 20 - 7 * (sd < 0), T + 11 + 9 * (sd > 0)); _coat_front(L, X, T); _tail(L, X - 6, T + 10, (3, 1, -3)[j], 14 - j); _collar(L, X, T, pose)
    q = _limb(L, [(X + 12, T + 8), e, h], 10, 9, 'red', 5); step(L, q & L.line([(e[0] - 4, e[1] - 6), (e[0] + 4, e[1] - 5)], 1), -2); cuff(L, *h, 5, 3, 5); _fist(L, h[0] - 1, h[1] - 7); e = (X - 21, T + 22); h = (X - 20 + 7 * (sd > 0), T + 11 + 9 * (sd < 0)); q = _limb(L, [(X - 12, T + 8), e, h], 10, 9, 'red', 4); cuff(L, *h, 5, 3, 5); _fist(L, h[0] - 4, h[1] - 7); return ink(L)
def phone_run_front_free(k=0, pose='scared'):
    """phone_run_front without the phone. Runs TOWARDS us, frame k of 6."""
    return _phone_run_front_free(k % 6, pose).copy()
