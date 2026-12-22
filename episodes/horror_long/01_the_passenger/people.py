# Elsie, the boy with the guitar and the other people of The Passenger. Built from the same small tools as Wren (cast/wren.py): flat ramp steps, 1 px contours, hand-placed curves.
# Placement: elsie('stand'|'wave') stands at x 240 with her soles at y 251, elsie('seated') sits in the Counter's place (x 283, seat y 214); suitcase() stands at x 240, y 251;
# guitar_boy() sits in Wren's place (x 205). Small sprites are lit from the lamp in the middle of the stop. Busts are centred on x 240 and lit from the right.
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from functools import lru_cache
import engine.wpx as _wpx
from engine.wpx import *
_w = tall('wren'); sys.modules.setdefault('engine.px', _wpx._TALL['engine.px'])   # layers the Shorts keep on disk ask for this name when they are loaded again
S, crv, grow, shape, part, tone, step, lock, strand, bmp, ink, coat_detail, edge_light = (getattr(_w, n) for n in 'S crv grow shape part tone step lock strand bmp ink coat_detail edge_light'.split())
_m = {}
def lay(fn, *a):   # painted layers stay in memory after the first frame
    k = (fn, a)
    if k not in _m: _m[k] = fn(*a)
    return _m[k]

# ------------------------------------------------------------------ Elsie, small: raincoat 'glow' (yellow), wellies 'leaf', bob 'wood', slide 'red'
GREY = dict(K=('void', 2), W=('white', 6), G=('white', 3), D=('void', 1), L=('white', 7, .8), l=('white', 5), S=('skin', 4))
E_EYE = dict(front=('.KK.', 'KDLK', 'WDDW', '.Gl.'), up=('.KK.', 'KDLK', 'WDDW', '.SS.'), down=('....', 'SSSS', 'KKKK', '.SS.'))
def e_head(L, x, y, look='front', smile=1):   # x middle of the face, y chin
    P = lambda pts: L.poly([(x + a, y + b) for a, b in pts]); u = -1 if look == 'up' else 0
    k = part(L, P([(-13, -2), (-15, -11), (-14, -20), (-9, -28), (-3, -32), (2, -32), (9, -28), (14, -20), (15, -11), (13, -2), (8, 3), (-8, 3)]), 'glow', 3)
    tone(L, k & (L.xx < x - 6) & (L.yy < y - 8), 4); tone(L, k & P([(-11, -21), (-7, -27), (-2, -30), (-1, -28), (-6, -24), (-9, -18)]), 5); tone(L, k & (L.xx > x + 9), 2)
    step(L, k & (L.line([(x - 1, y - 31), (x + 1, y - 25)], 1) | L.line([(x + 11, y - 18), (x + 12, y - 6)], 1)), -1)
    k = L.poly([(x + a, y + b) for a, b in ((-11, -3), (-12, -12), (-9, -20), (-4, -24), (4, -24), (9, -20), (12, -12), (11, -3), (6, 1), (-6, 1))]); L.put(k, 'wood', S(1)); L.put(k & ~sh(k, 0, 1), 'glow', S(1))
    f = P([(-8, -17), (-9, -8), (-7, -3), (-3, 0), (3, 0), (7, -3), (9, -8), (8, -17)]); L.put(f, 'skin', S(6)); tone(L, f & (L.xx > x + 4), 5); tone(L, f & (L.xx > x + 7), 4); tone(L, f & (L.yy < y - 13), 5)
    for sd in (-1, 1): k = P([(sd * 7, -19), (sd * 11, -14), (sd * 11, -2), (sd * 7, -2), (sd * 8, -8)]); L.put(k, 'wood', S(2)); tone(L, k & (L.xx == x + sd * 9), 3 if sd < 0 else 2)
    for a, b, c, d in ((-6, -8, -12, 5), (-2, -3, -13, 5), (3, 2, -13, 5), (7, 8, -11, 4)): k = P([(a - d / 2, -22), (a + d / 2, -22), (b, c)]); L.put(k, 'wood', S(2)); L.put(k & ~sh(k, 1, 0), 'wood', S(3))
    L.put(P([(-8, -23), (8, -23), (9, -18), (-9, -18)]), 'wood', S(2)); L.put(L.line([(x - 6, y - 21), (x - 1, y - 22)], 1), 'wood', S(4))
    L.put(L.line([(x + 4, y - 17), (x + 8, y - 15)], 2), 'red', S(5)); L.put(L.rect(x + 4, y - 17, 2, 1), 'red', S(7))   # the hair slide
    E = E_EYE[look]
    for X in (x - 6, x + 2): bmp(L, X, y - 11 + u, E, GREY)
    for sd in (-1, 1): L.put(L.rect(x + sd * 6 - 1, y - 6 + u, 2, 1), 'plum', S(6))
    L.put(L.rect(x - 1, y - 6 + u, 2, 1), 'skin', S(4))
    if smile: L.put(L.rect(x - 2, y - 3 + u, 4, 1), 'skin', S(2)); L.put(L.rect(x - 3, y - 4 + u, 1, 1) | L.rect(x + 2, y - 4 + u, 1, 1), 'skin', S(2))
    else: L.put(L.rect(x - 1, y - 3 + u, 3, 1), 'skin', S(2))
def welly(L, x, y, h, sd):   # rubber boot, sole at y
    k = part(L, L.poly([(x - 4, y - h), (x + 3, y - h), (x + 3, y - 5), (x + 4 + (sd > 0), y - 3), (x + 4 + (sd > 0), y), (x - 5 - (sd < 0), y), (x - 5 - (sd < 0), y - 3), (x - 4, y - 5)]), 'leaf', 4)
    tone(L, k & (L.xx < x - 1), 5); tone(L, k & (L.xx > x + 2), 3); tone(L, k & (L.yy >= y - 1), 2); L.put(L.rect(x - 4, y - h, 8, 2) & k, 'leaf', S(6)); L.put(L.rect(x - 3, y - h + 4, 1, 4), 'white', S(5))
def e_coat(L, k, x, lo):   # cloth of the raincoat: lit left, a dark right side, wet glints
    tone(L, k & (L.xx < x - 3), 4); tone(L, k & (L.xx > x + 6), 2); tone(L, k & ~sh(k, 1, 0) & (L.yy < lo - 4), 5); L.put(k & (L.xx == x), 'glow', S(1)); L.put(k & (L.xx == x - 2) & (L.yy.astype(int) % 3 > 0), 'glow', S(5))
@lru_cache(None)
def _elsie(pose):
    L = Layer()
    if pose == 'seated':
        x, y = 283, 184   # chin; the seat is y 214, her soles hang clear of the ground
        for sd in (-1, 1):   # knees together, shins hanging, feet side by side
            kx = x + sd * 5; k = part(L, L.rect(kx - 3, 219, 6, 14), 'skin', 5); tone(L, k & (L.xx > kx + 1), 4); tone(L, k & (L.yy < 222), 4); k = part(L, L.rect(kx - 3, 228, 6, 5), 'white', 6); tone(L, k & (L.xx > kx), 5); welly(L, kx, 246, 14, sd)
        k = part(L, L.poly([(x - 9, 187), (x + 9, 187), (x + 12, 194), (x + 13, 208), (x + 13, 216), (x + 11, 221), (x - 11, 221), (x - 13, 216), (x - 13, 208), (x - 12, 194)]), 'glow', 3); e_coat(L, k, x, 214)
        step(L, k & (L.yy == 209) & (np.abs(L.xx - x) > 5), 1); step(L, k & (L.yy > 218), -1); tone(L, k & L.rect(x - 9, 211, 8, 1), 5); L.put(L.line([(x, 211), (x, 220)], 1), 'glow', S(1))
        for yy in (194, 201): L.put(L.rect(x - 4, yy, 2, 2), 'wood', S(3))
        for sd in (1, -1):   # sleeves run down to the lap
            k = part(L, L.poly([(x + sd * 8, 188), (x + sd * 13, 192), (x + sd * 15, 202), (x + sd * 13, 209), (x + sd * 5, 213), (x + sd * 4, 208), (x + sd * 9, 203), (x + sd * 9, 196)]), 'glow', 4 if sd < 0 else 2); tone(L, k & ~sh(k, 1, 0), 5 if sd < 0 else 3); step(L, k & L.line([(x + sd * 9, 204), (x + sd * 13, 206)], 1), -1)
        k = part(L, L.poly([(x - 5, 208), (x, 207), (x + 5, 208), (x + 5, 212), (x + 1, 214), (x - 4, 213)]), 'skin', 6); tone(L, k & (L.xx > x + 1), 5)
        for a in (-3, -1, 2): L.put(L.rect(x + a, 210, 1, 3), 'skin', S(4))
        e_head(L, x, y, 'front', 0); return ink(L)
    x, y = 240, 188; wave = pose == 'wave'
    for sd in (-1, 1):
        kx = x + sd * 5; k = part(L, L.rect(kx - 3, 226, 6, 12), 'skin', 5); tone(L, k & (L.xx > kx + 1), 4); tone(L, k & (L.yy < 230), 3); k = part(L, L.rect(kx - 3, 233, 6, 5), 'white', 6); tone(L, k & (L.xx > kx), 5); welly(L, kx, 250, 14, sd)
    if wave:   # one hand up, the sleeve slips down to the elbow
        k = part(L, L.poly([(x + 19, 160), (x + 22, 156), (x + 27, 157), (x + 28, 163), (x + 25, 168), (x + 20, 167)]), 'skin', 6); tone(L, k & (L.xx > x + 25), 5)
        for a, b in ((20, 153), (23, 152), (26, 153)): part(L, L.rect(x + a, b, 2, 6), 'skin', 6)
        part(L, L.line([(x + 19, 163), (x + 17, 160)], 2), 'skin', 6); tone(L, L.rect(x + 20, 158, 7, 8), 6); part(L, L.poly([(x + 20, 167), (x + 25, 167), (x + 24, 174), (x + 19, 173)]), 'skin', 5)
        k = part(L, L.poly([(x + 7, 192), (x + 12, 191), (x + 18, 173), (x + 26, 175), (x + 23, 190), (x + 17, 201), (x + 9, 203)]), 'glow', 3); tone(L, k & ~sh(k, 1, 0), 4); step(L, k & (L.line([(x + 14, 190), (x + 20, 194)], 1) | L.line([(x + 17, 182), (x + 23, 184)], 1)), -1)
    k = part(L, L.poly([(x - 9, 191), (x + 9, 191), (x + 12, 197), (x + 14, 214), (x + 16, 228), (x + 6, 230), (x - 6, 230), (x - 16, 228), (x - 14, 214), (x - 12, 197)]), 'glow', 3); e_coat(L, k, x, 229); step(L, k & (L.yy > 226), -1)
    for p in ([(x - 7, 210), (x - 10, 226)], [(x + 7, 208), (x + 9, 226)]): step(L, k & L.line(p, 1), -1); step(L, k & L.line([(a - 1, b) for a, b in p], 1), 1)
    for yy in (199, 208, 217): L.put(L.rect(x - 4, yy, 2, 2), 'wood', S(3))
    for sd in ((-1,) if wave else (1, -1)):
        k = part(L, L.poly([(x + sd * 13, 218), (x + sd * 18, 218), (x + sd * 18, 223), (x + sd * 16, 226), (x + sd * 13, 224)]), 'skin', 6 if sd < 0 else 5); L.put(L.rect(x + sd * 15, 222, 1, 3), 'skin', S(4))
        k = part(L, L.poly([(x + sd * 8, 191), (x + sd * 13, 195), (x + sd * 17, 208), (x + sd * 19, 218), (x + sd * 12, 219), (x + sd * 10, 208)]), 'glow', 4 if sd < 0 else 2); tone(L, k & ~sh(k, 1, 0), 5 if sd < 0 else 3)
        for yy in (205, 211): step(L, k & L.line([(x + sd * 12, yy + 1), (x + sd * 17, yy)], 1), -1)
    e_head(L, x, y, 'up' if wave else 'front', 1); return ink(L)
def elsie(pose='stand'): return _elsie(pose).copy()   # 'stand', 'wave' (one hand up, looks up the road), 'seated' (knees together, hands in lap: the pose the Counter keeps)

# ------------------------------------------------------------------ the brown suitcase with many tags
@lru_cache(None)
def _case():
    L = Layer(); x, y, w, h = 224, 227, 33, 24; g = streaks(L.m.shape, 81, 3, 9)
    part(L, L.rect(235, 221, 11, 2) | L.rect(235, 221, 2, 6) | L.rect(244, 221, 2, 6), 'wood', 3); L.put(L.rect(237, 221, 6, 1), 'wood', S(5))
    k = part(L, L.poly([(x + 1, y), (x + w - 2, y), (x + w - 1, y + 1), (x + w - 1, y + h - 2), (x + w - 2, y + h - 1), (x + 1, y + h - 1), (x, y + h - 2), (x, y + 1)]), 'wood', 4)
    tone(L, k & (L.xx < x + 12), 5); tone(L, k & (L.xx > x + 27), 3); step(L, k & (g > .7), 1); step(L, k & (g < -.7), -1); tone(L, k & (L.yy == y), 6); tone(L, k & (L.yy == y + h - 1), 2); tone(L, k & (L.yy == y + 7), 2); tone(L, k & (L.yy == y + 8), 5)
    for sx in (x + 5, x + w - 9): L.put(L.rect(sx, y, 4, h), 'wood', S(2)); L.put(L.rect(sx, y, 1, h), 'wood', S(3)); L.put(L.rect(sx, y + 6, 4, 4), 'metal', S(6)); L.put(L.rect(sx + 1, y + 7, 2, 2), 'wood', S(1))
    for cx, cy in ((x, y), (x + w - 3, y), (x, y + h - 3), (x + w - 3, y + h - 3)): L.put(L.rect(cx, cy, 3, 3) & k, 'metal', S(5))
    for q, m, n in (((x + 11, y + 11, 6, 5), 'paper', 6), ((x + 17, y + 14, 5, 6), 'sky', 6), ((x + 12, y + 17, 4, 4), 'red', 5)): L.put(L.rect(*q), m, S(n)); L.put(L.rect(q[0] + 1, q[1] + 2, q[2] - 2, 1), 'wood', S(2))   # labels stuck on
    for (a, b), (c, d), m in (((237, 223), (233, 229), 'paper'), ((244, 224), (247, 228), 'paper'), ((241, 223), (240, 230), 'white')):   # paper tags on strings
        L.put(L.line([(a, b), (c + 1, d)], 1), 'paper', S(3)); part(L, L.rect(c, d, 4, 6), m, 6); L.put(L.rect(c + 1, d + 2, 2, 1) | L.rect(c + 1, d + 4, 2, 1), 'wood', S(2))
    return ink(L)
def suitcase(): return _case().copy()

# ------------------------------------------------------------------ faces, big
C, EY = 240, 126   # middle of the face, eye line
LIDS = dict(calm=.92, wide=1.08, low=.62, half=.34)
def eye(L, x, y, sd, w, h, lid, dx, dy, iris, sk, ring=None):   # one eye. sd = side of the outer corner; iris = (material, dark, mid, light); sk = skin step around it
    P = lambda u, v: (x + sd * u * w, y + v)
    if lid == 'shut':
        L.put(shape(L, [P(-1, 3), P(-.6, -h * .8), P(0, -h), P(.6, -h * .85), P(1.05, 2), P(.1, h * .8)]), 'skin', S(sk - 1)); k = lock(L, [P(-1, 3), P(-.5, h * .5), P(.1, h * .68), P(.6, h * .5), P(1.08, 1)], 3, .5, .5); L.put(k, 'void', S(2)); L.put(L.line([P(.9, 3), P(1.25, 4)], 1), 'void', S(2)); L.put(strand(L, [P(-.7, -h * .7), P(0, -h), P(.8, -h * .6)]), 'skin', S(sk - 2)); return
    if lid == 'happy':
        k = lock(L, [P(-1, 5), P(-.6, -1), P(0, -4), P(.6, -1), P(1.08, 5)], 4, .5, .5); L.put(k, 'void', S(2)); L.put(L.line([P(.95, 2), P(1.3, 0)], 1), 'void', S(2)); L.put(strand(L, [P(-.6, 10), P(0, 8), P(.6, 10)]), 'skin', S(sk - 1)); return
    up, dn = h * LIDS[lid], h * .88
    op = shape(L, [P(-1, 4), P(-.72, -up * .55), P(-.2, -up), P(.4, -up * .93), P(.85, -up * .42), P(1.02, 1), P(.66, dn * .8), P(0, dn), P(-.62, dn * .85)])
    L.put(op, 'white', S(6)); L.put(op & ~sh(op, 0, 2), 'white', S(4)); L.put(op & (L.xx > x + w * .45) & sh(op, 0, 3), 'white', S(7 if sk > 5 else 6))
    ix, iy = x + dx, y + dy; rx, ry = w * .70, h * .90; m, a, b, c = iris
    I = op & L.ell(ix, iy, rx, ry); L.put(I, 'void', S(2)); J = I & L.ell(ix, iy, rx - 1.3, ry - 1.3); L.put(J, m, S(a)); L.put(J & L.ell(ix, iy + 3, rx - 1.8, ry - 3.4), m, S(b)); L.put(J & L.ell(ix, iy + 5, rx * .66, ry * .45), m, S(c))
    L.put(op & L.ell(ix, iy, rx * .5, ry * .52), 'void', S(1)); L.put(I & (L.yy < iy - ry * .58), 'void', S(2)); L.put(op & (L.rect(ix + 1, iy - 6, 4, 4) | L.rect(ix + 2, iy - 7, 2, 6)), 'white', S(7), .85); L.put(op & L.rect(ix - 4, iy + 3, 2, 2), 'white', S(6))
    k = (sh(op, 0, -1) | sh(op, 0, -2) | sh(op, sd, -1) | (sh(op, 2 * sd, -2) & (sd * (L.xx - x) > w * .4))) & ~op & (L.yy < y + 3); L.put(k, 'void', S(2)); L.put(L.line([P(.95, -2), P(1.28, -5)], 1), 'void', S(2))
    j = strand(L, [P(-.7, -h * .9 - 1), P(0, -h * 1.12 - 3), P(.8, -h * .75 - 1)]) & ~k & ~op; L.put(j, 'skin', S(sk - 2))
    j = sh(op, 0, 1) & ~op & (L.yy > y + 3); L.put(j, 'skin', S(sk - 2)); L.put(sh(j, 0, 3) & (np.abs(L.xx - x) < w * .5), 'skin', S(sk - 1)); L.put(L.rect(x - sd * (w - 1) - (sd < 0), y + 3, 2, 2), 'plum', S(6))
def blush(L, f, x, y, rx, n): L.put(L.ell(x, y, rx, rx * .45) & f & (((L.xx + L.yy).astype(int) % 2) == 0), 'plum', S(n))

# ------------------------------------------------------------------ Elsie, big: raincoat with the hood up, dark bob, red slide, grey eyes
def b_hood():   # the hood from behind and its lining
    L = Layer(); k = part(L, shape(L, [(C - 50, 188), (C - 72, 168), (C - 80, 132), (C - 74, 88), (C - 52, 50), (C - 20, 28), (C + 8, 25), (C + 42, 38), (C + 68, 72), (C + 79, 116), (C + 76, 160), (C + 54, 188)]), 'glow', 3)
    tone(L, k & shape(L, [(C + 20, 24), (C + 54, 44), (C + 84, 110), (C + 82, 170), (C + 50, 194), (C + 62, 150), (C + 62, 104), (C + 44, 64)]), 4); tone(L, k & shape(L, [(C + 34, 40), (C + 56, 62), (C + 70, 100), (C + 74, 132), (C + 66, 118), (C + 54, 82)]), 5)
    tone(L, k & shape(L, [(C - 84, 100), (C - 62, 90), (C - 62, 150), (C - 44, 192), (C - 84, 190)]), 2)
    for p, w in (([(C - 6, 28), (C - 2, 42), (C + 4, 54)], 5), ([(C - 40, 44), (C - 48, 66), (C - 52, 88)], 7), ([(C - 74, 120), (C - 66, 140), (C - 64, 164)], 7), ([(C + 58, 62), (C + 60, 90), (C + 58, 110)], 6), ([(C + 74, 142), (C + 66, 156), (C + 58, 170)], 6)): step(L, k & lock(L, p, w, 0, .4), -1); step(L, k & lock(L, [(a + w * .7, b + 1) for a, b in p], w * .6, 0, .4), 1)
    i = shape(L, [(C - 42, 186), (C - 60, 164), (C - 65, 130), (C - 60, 94), (C - 42, 64), (C - 14, 47), (C + 10, 46), (C + 40, 60), (C + 58, 90), (C + 64, 128), (C + 60, 164), (C + 44, 186)]); e = grow(grow(i)) & ~i & k
    L.put(e, 'glow', S(4)); L.put(e & (L.xx > C + 10), 'glow', S(6)); L.put(e & (L.xx < C - 40), 'glow', S(3)); L.put(i, 'glow', S(1)); L.put(i & (L.xx > C + 44), 'glow', S(2)); L.put(grow(i) & ~i, 'void', S(3))
    s = grow(grow(grow(grow(grow(grow(i)))))); s = s & ~sh(s, 0, 0) | (grow(s) & ~s); step(L, s & k & ((L.xx + 2 * L.yy).astype(int) % 5 < 3), -1)   # stitched hem
    edge_light(L, k & ~i, C); return L
def b_head():
    L = Layer(); k = part(L, shape(L, [(C - 17, 160), (C + 18, 160), (C + 20, 200), (C - 20, 200)]), 'skin', 3); tone(L, k & (L.xx > C + 6), 4)
    h = part(L, shape(L, [(C - 50, 74), (C - 57, 110), (C - 57, 150), (C - 50, 168), (C - 36, 170), (C - 30, 140), (C + 30, 140), (C + 36, 170), (C + 50, 168), (C + 57, 150), (C + 57, 110), (C + 50, 74), (C + 20, 54), (C - 20, 54)]), 'wood', 2)   # the bob
    for a, n in ((-54, 1), (-50, 3), (-45, 1), (47, 1), (51, 4), (54, 3)): q = h & lock(L, [(C + a * .92, 90), (C + a, 122), (C + a, 150), (C + a * .93, 167)], 3, .3); tone(L, q, n)
    f = part(L, shape(L, [(C - 43, 92), (C - 47, 116), (C - 47, 137), (C - 42, 152), (C - 30, 165), (C - 13, 173), (C, 175), (C + 13, 173), (C + 30, 165), (C + 42, 152), (C + 47, 137), (C + 47, 116), (C + 43, 92), (C, 72)]), 'skin', 6)
    tone(L, f & shape(L, [(C - 60, 80), (C - 34, 90), (C - 37, 116), (C - 40, 138), (C - 32, 152), (C - 20, 164), (C - 2, 171), (C + 4, 180), (C - 40, 182), (C - 62, 130)]), 5); tone(L, f & shape(L, [(C - 60, 100), (C - 44, 108), (C - 44, 142), (C - 36, 156), (C - 20, 168), (C - 6, 174), (C - 40, 184), (C - 66, 140)]), 4)
    tone(L, f & shape(L, [(C - 52, 70), (C + 52, 70), (C + 48, 101), (C + 24, 107), (C, 104), (C - 24, 108), (C - 48, 106)]), 5)
    tone(L, f & shape(L, [(C + 18, 147), (C + 32, 143), (C + 44, 134), (C + 42, 146), (C + 34, 154), (C + 23, 154)]), 7); tone(L, f & shape(L, [(C - 5, 167), (C + 5, 165), (C + 11, 167), (C + 4, 170), (C - 3, 170)]), 7); tone(L, f & L.line(crv([(C + 46, 138), (C + 41, 152), (C + 29, 164), (C + 12, 172)], False), 2), 5)
    blush(L, f, C - 30, 147, 9, 6); blush(L, f, C + 31, 148, 9, 7)
    tone(L, L.rect(C - 3, 146, 2, 3) | L.rect(C - 5, 149, 3, 2), 5); tone(L, strand(L, [(C - 6, 151), (C - 2, 153), (C + 2, 153), (C + 6, 151)]), 4); tone(L, L.rect(C - 4, 152, 2, 1) | L.rect(C + 3, 152, 2, 1), 2); tone(L, L.rect(C + 1, 146, 3, 4), 7)
    for x, y in ((-22, 142), (-17, 145), (-12, 142), (13, 143), (18, 141), (23, 144)): tone(L, L.rect(C + x, y, 1 + x % 2, 1), 4 if x < 0 else 5)
    return L
MOOD = dict(smile=('smile', 0, 0, 'calm'), calm=('calm', 0, 0, 'calm'), hope=('hope', 3, 1, 'wide'), quiet=('quiet', -1, 3, 'calm'), scared=('quiet', 2, 4, 'wide'))   # mouth, brow lift (whole), inner ends up, lids
@lru_cache(None)
def b_eyes(lid='calm', dx=0, dy=0):
    L = Layer()
    for sd in (-1, 1): eye(L, C + sd * 23, EY, sd, 13, 11.5, lid, dx, dy, ('white', 2, 3, 4), 6 if sd > 0 else 5)
    return L
@lru_cache(None)
def b_brows(up=0, inner=0):
    L = Layer()
    for sd in (-1, 1): x, y = C + sd * 23, EY - 20 - up; k = lock(L, [(x - sd * 11, y + 2 - inner), (x - sd * 3, y - 1 - inner // 2), (x + sd * 6, y), (x + sd * 13, y + 4)], 4, .2, .7); L.put(k, 'wood', S(1)); tone(L, k & ~sh(k, 0, 1), 3)
    return L
def lips(L, m, o, c, y, w0, sk=6, teeth=True):   # m = closed shape, o = 0 shut, 1 half, 2 open. w0 = half width
    if o == 0:
        e, w = dict(smile=(-4, w0 + 3), calm=(-1, w0), hope=(-2, w0 + 1), quiet=(1, w0 - 2))[m]
        L.put(strand(L, [(c - w, y + e), (c - w * .5, y + (e < 0) * .8), (c, y + (1 if e < 0 else 0)), (c + w * .5, y + (e < 0) * .8), (c + w, y + e)]), 'red', S(1)); L.put(L.rect(c - w - 1, y + e - (e < 0), 2, 2) | L.rect(c + w, y + e - (e < 0), 2, 2), 'skin', S(sk - 3)); L.put(L.rect(c - 3, y + 3, 7, 1), 'skin', S(min(7, sk + 1))); L.put(strand(L, [(c - 4, y + 5), (c, y + 6), (c + 4, y + 5)]), 'skin', S(sk - 2)); return
    big = m == 'smile'; w, h = ((w0 - 1, 4), (w0 + (2 if big else 0), 9))[o - 1]; u = 2 if big else 0
    k = shape(L, [(c - w, y - u), (c - w * .4, y - 1), (c, y), (c + w * .4, y - 1), (c + w, y - u), (c + w * .7, y + h * .7), (c, y + h), (c - w * .7, y + h * .7)]); L.put(grow(k) & ~k, 'skin', S(sk - 3)); L.put(k, 'red', S(1)); 
    if o == 2: L.put(k & L.ell(c, y + h, w * .6, h * .4), 'plum', S(5))
    if teeth: q = k & (L.yy < y + 1 + o); L.put(q, 'white', S(6)); L.put(q & (L.xx == c + 1), 'white', S(3))
    L.put(strand(L, [(c - 5, y + h + 4), (c, y + h + 5), (c + 5, y + h + 4)]), 'skin', S(sk - 2)); L.put(L.rect(c - 3, y + h + 2, 7, 1), 'skin', S(min(7, sk + 1)))
@lru_cache(None)
def b_mouth(m='calm', o=0): L = Layer(); lips(L, m, o, C, 160, 9); return L
def b_fringe():
    L = Layer(); f = shape(L, [(C - 48, 104), (C - 46, 78), (C - 26, 58), (C, 53), (C + 26, 58), (C + 46, 78), (C + 48, 104), (C + 40, 92), (C, 88), (C - 40, 92)]); part(L, f, 'wood', 2)
    for x0, x1, y1, w in ((-40, -47, 122, 14), (40, 47, 122, 14), (-31, -38, 110, 17), (31, 36, 108, 17), (-20, -24, 107, 17), (21, 23, 110, 17), (-9, -13, 111, 17), (11, 12, 106, 17), (1, -1, 109, 15)):
        k = lock(L, [(C + x0 * .6, 62), (C + x0, 84), (C + x1, y1)], w, 0, .9); L.put(grow(k) & ~k & (L.yy > 84), 'void', S(2)); L.put(k, 'wood', S(2)); tone(L, k & ~sh(k, -1, 0), 3 if x0 < 10 else 4); tone(L, k & lock(L, [(C + x0 * .6 + 2, 64), (C + x0 + 1, 82), (C + x1, y1 - 6)], 2, 0), 3); tone(L, k & strand(L, [(C + x0 * .6 - 2, 64), (C + x0 - 3, 84), (C + x1 - 1, y1 - 3)]), 1)
    g = lock(L, [(C - 32, 80), (C - 14, 73), (C + 10, 72), (C + 32, 79)], 5, .3, .3) & ((L.xx.astype(int) * 7 % 5) > 1); tone(L, g, 4); tone(L, g & (L.xx > C) & (L.yy < 76), 5)
    k = part(L, lock(L, [(C + 24, 79), (C + 33, 84), (C + 42, 92)], 7, .9, .9), 'red', 5); tone(L, k & ~sh(k, 0, 2), 6); L.put(L.line([(C + 28, 81), (C + 32, 83)], 1), 'white', S(7)); tone(L, k & ~sh(k, 0, -1), 3)   # the hair slide
    return L
def b_body():
    L = Layer(); k = part(L, shape(L, [(C - 34, 182), (C - 62, 194), (C - 90, 212), (C - 106, 246), (C - 116, 330), (C + 116, 330), (C + 106, 246), (C + 90, 212), (C + 62, 194), (C + 34, 182)]), 'glow', 3)
    tone(L, k & shape(L, [(C - 130, 180), (C - 56, 190), (C - 50, 230), (C - 58, 340), (C - 130, 340)]), 2); tone(L, k & shape(L, [(C + 46, 188), (C + 78, 200), (C + 100, 228), (C + 112, 300), (C + 90, 260), (C + 74, 222)]), 4); tone(L, k & shape(L, [(C + 62, 196), (C + 84, 208), (C + 98, 230), (C + 80, 216)]), 5)
    for p, w in (([(C - 74, 210), (C - 66, 236), (C - 72, 280)], 9), ([(C - 40, 214), (C - 32, 244), (C - 40, 290)], 8), ([(C + 26, 220), (C + 36, 246), (C + 30, 290)], 8), ([(C + 70, 214), (C + 62, 244), (C + 72, 290)], 9), ([(C - 98, 236), (C - 84, 258), (C - 92, 290)], 8), ([(C + 98, 240), (C + 86, 262), (C + 96, 290)], 8), ([(C - 58, 252), (C - 40, 268), (C - 16, 272)], 7)):
        step(L, k & lock(L, p, w, 0, .3), -1); step(L, k & lock(L, [(a + w * .7, b + 1) for a, b in p], w * .5, 0, .3), 1)
    for sd in (-1, 1): a = lock(L, [(C + sd * 64, 214), (C + sd * 60, 250), (C + sd * 66, 330)], 3, 1); step(L, k & a, -2); step(L, k & sh(a, 2, 0) & ~a, 1)
    q = L.rect(C - 8, 196, 17, 140) & k; L.put(q, 'glow', S(3)); L.put(q & (L.xx > C + 5), 'glow', S(4)); L.put((sh(q, 1, 0) | sh(q, -1, 0)) & ~q, 'glow', S(0)); L.put(q & ((L.xx == C - 6) | (L.xx == C + 6)) & (L.yy % 5 < 3), 'glow', S(1))
    for y in (226, 256): part(L, L.ell(C, y, 4.5, 4.5), 'wood', 3); tone(L, L.rect(C + 1, y - 3, 2, 2), 6); L.put(L.rect(C - 1, y, 1, 1) | L.rect(C + 1, y, 1, 1), 'void', S(1))
    for sd in (-1, 1):   # collar
        k = part(L, shape(L, [(C + sd * 2, 206), (C + sd * 22, 184), (C + sd * 40, 176), (C + sd * 54, 186), (C + sd * 46, 204), (C + sd * 20, 218)]), 'glow', 4 if sd > 0 else 2); tone(L, k & ~sh(k, 0, 2), 5 if sd > 0 else 3); step(L, k & ~sh(k, 0, -2), -1); step(L, k & sh(k, 0, 4) & ~sh(k, 0, 5) & (L.xx.astype(int) % 5 < 3), -1)
    edge_light(L, k | (L.yy > 200), C); return L
@lru_cache(64)
def _bust(mood, mouth, look, lid, hx, hy):   # head parts move together by (hx, hy) against the body
    m, up, inner, l = MOOD[mood]; l = lid or l
    return merge((lay(b_hood), hx, hy), (lay(b_head), hx, hy), (b_eyes(l, *look), hx, hy), (b_mouth(m, mouth), hx, hy), (lay(b_fringe), hx, hy), (b_brows(up, inner), hx, hy), lay(b_body))
def elsie_bust(mood='calm', mouth=0, look=(0, 0), lid=None, head=(0, 0)):   # moods smile, calm, hope, quiet; mouth 0-2; look = iris offset (about -6..6, -4..5); lid 'shut', 'half', 'low', 'happy' for blinks; head = whole-pixel nod
    return _bust(mood, int(mouth), tuple(int(v) for v in look), lid, int(head[0]), int(head[1])).copy()

# ------------------------------------------------------------------ the suitcase, close
TAGS = ((262, 96, -8), (284, 92, 10), (238, 98, 4))
def big_tag(L, x, y, lean, new=False, w=22, h=36):   # paper tag on a string; (x, y) = its eyelet
    P = lambda u, v: (x + u + lean * v / h, y + v); k = part(L, L.poly([P(-5, -4), P(5, -4), P(w / 2, 4), P(w / 2, h), P(-w / 2, h), P(-w / 2, 4)]), 'paper', 6 if new else 5)
    tone(L, k & ~sh(k, 2, 0), 5 if new else 4); tone(L, k & ~sh(k, 0, -2), 4 if new else 3)
    if not new: b = blobs(L.m.shape, int(x), 9, 2); step(L, k & (b > .5), -1)
    L.put(L.ell(*P(0, 1), 2.6, 2.6), 'red', S(4)); L.put(L.rect(round(x), round(y) + 1, 1, 1), 'void', S(1))
    for j, (a, b) in enumerate(((10, 7), (15, 5), (20, 7), (26, 3))): L.put(L.line([P(-b, a), P(-b + b * .7, a - 1), P(b * .4, a + 1), P(b, a)], 1), 'sky' if new else 'wood', S(2))
    return k
def suitcase_big(tags=True):   # x 130-350, y 88-228; handle on top; tags may be left out and hung with tag() so they can swing
    return lay(_case_big, tags).copy()
def _case_big(tags):
    L = Layer(); x, y, w, h = 130, 100, 220, 130; g = streaks(L.m.shape, 71, 6, 22); b = blobs(L.m.shape, 72, 26, 3)
    a = part(L, shape(L, [(206, 104), (208, 86), (222, 78), (258, 78), (272, 86), (274, 104), (264, 104), (262, 92), (252, 88), (228, 88), (218, 92), (216, 104)]), 'wood', 3); tone(L, a & ~sh(a, 0, 2), 5); tone(L, a & ~sh(a, 0, -2), 2)
    for q in range(222, 260, 5): step(L, a & L.line([(q, 76), (q + 2, 90)], 1), -1)
    k = L.rect(x, y, w, h) & ~(L.rect(x, y, 4, 4) & ~L.ell(x + 4, y + 4, 4.5, 4.5)) & ~(L.rect(x + w - 4, y, 4, 4) & ~L.ell(x + w - 5, y + 4, 4.5, 4.5)); k = part(L, k, 'wood', 4)
    tone(L, k & (L.xx + .3 * L.yy < x + 90), 5); tone(L, k & (L.xx - .2 * L.yy > x + 160), 3); step(L, k & (g > .7) & (b > -.2), 1); step(L, k & (g < -.7) & (b < .3), -1); step(L, k & (b > .85), 1); step(L, k & (b < -.8), -1)
    for q in (0, 1): tone(L, k & (L.yy == y + q), 7 - q)
    step(L, k & (L.yy > y + h - 5), -1); tone(L, k & ((L.yy == y + 34) | (L.yy == y + 35)), 1); tone(L, k & (L.yy == y + 36), 6); step(L, k & (L.yy < y + 34) & (L.yy > y + 28), -1)   # the lid
    z = k & (np.minimum(np.minimum(L.xx - x, x + w - 1 - L.xx), np.minimum(L.yy - y, y + h - 1 - L.yy)) == 6) & ((L.xx + L.yy).astype(int) % 5 < 3); tone(L, z, 6)
    for r in ([(x + 60, y + 60), (x + 74, y + 56), (x + 90, y + 58)], [(x + 150, y + 110), (x + 172, y + 104)], [(x + 96, y + 118), (x + 110, y + 121)]): tone(L, k & strand(L, r), 6); step(L, k & sh(strand(L, r), 0, 1), -1)   # scratches
    for sx in (x + 34, x + w - 50):   # straps and buckles
        q = part(L, L.rect(sx, y, 16, h), 'wood', 2); tone(L, q & (L.xx < sx + 3), 4); tone(L, q & (L.xx > sx + 12), 1); step(L, q & ((L.xx == sx + 2) | (L.xx == sx + 13)) & (L.yy % 5 < 3), 1)
        q = part(L, L.rect(sx - 3, y + 26, 22, 18), 'metal', 6); L.rim(q, -1, -1, .14, -.2); part(L, L.rect(sx + 1, y + 30, 14, 10), 'wood', 2); part(L, L.rect(sx + 7, y + 28, 2, 12), 'metal', 7)
        for v in (56, 68, 80): L.put(L.ell(sx + 8, y + v, 1.5, 1.5), 'void', S(1))
    for cx, cy, u, v in ((x, y, 1, 1), (x + w - 1, y, -1, 1), (x, y + h - 1, 1, -1), (x + w - 1, y + h - 1, -1, -1)): q = part(L, L.poly([(cx, cy), (cx + u * 18, cy), (cx + u * 15, cy + v * 8), (cx + u * 8, cy + v * 15), (cx, cy + v * 18)]) & k, 'metal', 4); L.rim(q, -1, -1, .16, -.16); L.put(L.ell(cx + u * 6, cy + v * 6, 1.6, 1.6), 'metal', S(7))
    # labels from a life of travelling: a sun over water, a tree, a star, a number
    q = part(L, L.rect(196, 146, 40, 28), 'sky', 6); L.put(q & (L.yy > 162), 'sky', S(4)); L.put(q & L.ell(216, 162, 8, 8) & (L.yy < 162), 'glow', S(4)); L.put(q & (L.yy > 164) & (L.yy.astype(int) % 4 == 0) & (np.abs(L.xx - 216) < 12), 'glow', S(4)); L.put(q & (grow(~q)), 'paper', S(6))
    q = part(L, L.ell(258, 192, 18, 18), 'paper', 5); L.put(L.ell(258, 192, 15, 15), 'leaf', S(4)); L.put(L.poly([(258, 179), (266, 198), (250, 198)]) | L.rect(256, 198, 4, 5), 'paper', S(6))
    q = part(L, L.poly([(196, 184), (228, 180), (230, 202), (198, 206)]), 'red', 5); L.put(L.poly([(213, 184), (216, 191), (223, 191), (217, 195), (220, 202), (213, 198), (206, 202), (209, 195), (203, 191), (210, 191)]), 'paper', S(6)); step(L, q & (b < -.3), -1)
    q = part(L, L.rect(312, 176, 33, 20), 'paper', 5); L.text(315, 177, 'HOME', 'wood', S(2), 8); L.put(L.rect(315, 190, 26, 1), 'red', S(5))
    if tags:
        for i, (a, b_, l) in enumerate(TAGS): L.put(L.line([(a - 8 + 4 * i, 90), (a, b_ + 8)], 1), 'paper', S(4)); big_tag(L, a, b_ + 10, l, i == 0)
    return ink(L)

# ------------------------------------------------------------------ the people on the bench, small (drop-in for Wren's place: x 205, seat y 214, soles y 250)
def sitter(L, x, top, legs, coat, n=3, lit=1, lap=True, hands=True, y0=175, boots=('wood', 2)):   # legs, torso, sleeves; lit = side of the lamp
    for sd in (-1, 1):
        kx = x + sd * 9; k = part(L, L.poly([(kx - 4, 222), (kx + 4, 222), (kx + 4, 242), (kx - 4, 242)]), legs, n + 1); tone(L, k & (lit * (L.xx - kx) < -1), n); step(L, k & (L.yy < 231), -1); step(L, k & L.line([(kx - 3, 236), (kx + 2, 238)], 1), -1)
        k = part(L, L.poly([(kx - 5, 243), (kx + 4, 243), (kx + 5 + (sd > 0) * 2, 247), (kx + 5 + (sd > 0) * 2, 250), (kx - 6 - (sd < 0), 250), (kx - 6 - (sd < 0), 247)]), *boots); tone(L, k & (lit * (L.xx - kx) > 1), boots[1] + 1); tone(L, k & (L.yy >= 249), max(1, boots[1] - 1))
        k = part(L, L.poly([(x + sd, 209), (x + sd * 12, 209), (x + sd * 16, 219), (x + sd * 15, 226), (x + sd * 12, 228), (x + sd * 5, 228), (x + sd * 2, 224)]), legs, n + 2); tone(L, k & (lit * (L.xx - kx) < -2), n + 1); tone(L, k & (L.yy > 223), n + 1); tone(L, k & (L.yy > 225), n)
    k = part(L, L.poly([(x - 13, y0 + 4), (x - 7, y0 - 1), (x + 7, y0 - 1), (x + 13, y0 + 4), (x + 14, 204), (x + 15, 213), (x + 4, 215), (x - 4, 215), (x - 15, 213), (x - 14, 204)]), coat, n + 1); tone(L, k & (lit * (L.xx - x) < -6), n); tone(L, k & (lit * (L.xx - x) > 6), n + 2)
    if hands:
        for sd in (-1, 1):
            k = part(L, L.poly([(x + sd * 10, y0 + 3), (x + sd * 15, y0 + 6), (x + sd * 18, y0 + 18), (x + sd * 16, 202), (x + sd * 7, 212), (x + sd * 4, 206), (x + sd * 10, 198), (x + sd * 10, y0 + 14)]), coat, n + 1 + lit * sd); tone(L, k & ~sh(k, -lit, 1), min(7, n + 2 + lit * sd)); step(L, k & L.line([(x + sd * 16, y0 + 20), (x + sd * 11, y0 + 23)], 1), -1)
        k = part(L, L.poly([(x - 5, 207), (x + 4, 206), (x + 6, 211), (x + 2, 215), (x - 4, 215), (x - 6, 211)]), 'skin', 5); tone(L, k & (lit * (L.xx - x) < -1), 4)
        for a in (-3, 0, 3): L.put(L.rect(x + a, 210, 1, 4), 'skin', S(3))
def face_s(L, x, y, n, lit=1, turn=0, eyes='open', smile=1, brow='wood', iris=('wood', 2)):   # adult or teenage face, 18 px wide, chin at y
    P = lambda pts: L.poly([(x + a, y + b) for a, b in pts]); fx = x + turn
    k = part(L, P([(-5, -5), (5, -5), (6, 5), (-6, 5)]), 'skin', n - 2)
    f = part(L, P([(-9, -20), (-9, -8), (-7 + turn * .5, -3), (-3 + turn, 0), (3 + turn, 0), (7 + turn * .5, -3), (9, -8), (9, -20)]), 'skin', n); tone(L, f & (lit * (L.xx - fx) < -4), n - 1); tone(L, f & (lit * (L.xx - fx) < -7), n - 2); tone(L, f & (L.yy < y - 14), n - 1); tone(L, f & L.rect(fx + (3 if lit > 0 else -6), y - 8, 3, 3), n + 1)
    for X in (fx - 6, fx + 3):
        if eyes == 'shut': L.put(L.rect(X, y - 10, 4, 1), 'void', S(2)); L.put(L.rect(X, y - 11, 1, 1) | L.rect(X + 3, y - 11, 1, 1), 'skin', S(n - 2))
        else: bmp(L, X, y - 12, ('KKKK', 'WDLW', 'WDDW') if turn >= 0 else ('KKKK', 'DLWW', 'DDWW'), dict(GREY, D=iris))
        L.put(L.rect(X, y - 14 - (eyes == 'shut'), 4, 1), brow, S(1))
    L.put(L.rect(fx - 1, y - 7, 2 + (n > 5), 1), 'skin', S(n - 2)); L.put(L.rect(fx - 2 - (smile > 0), y - 4, 5 + (smile > 0), 1), 'skin', S(1))
    if smile: L.put(L.rect(fx - 4, y - 5, 1, 1) | L.rect(fx + 4, y - 5, 1, 1), 'skin', S(1))
def curls_s(L, C_, n=2):   # wet curls: one contour round the mass, a lit crescent and a cold drop of light on some of them
    U = np.zeros(L.m.shape, bool)
    for x, y, r in C_: U |= L.ell(x, y, r, r)
    L.put(grow(U) & ~U, 'void', S(2))
    for i, (x, y, r) in enumerate(C_):
        k = L.ell(x, y, r, r); L.put(k, 'wood', S(n)); tone(L, k & ~L.ell(x + 1, y - 1, r, r), max(1, n - 1)); tone(L, k & L.ell(x + r * .4, y - r * .4, r * .45, r * .3), n + 2)
        if i % 3 == 0: L.put(L.rect(round(x), round(y - r * .5), 1, 1), 'fog1', S(7))
def guitar_s(L, x, y, play):   # small guitar across his lap: neck to our right and up
    k = part(L, L.poly([(x + 8, y - 5), (x + 37, y - 19), (x + 38, y - 16), (x + 9, y - 1)]), 'wood', 2); L.put(L.line([(x + 9, y - 4), (x + 37, y - 18)], 1), 'white', S(6)); k = part(L, L.poly([(x + 37, y - 22), (x + 44, y - 25), (x + 45, y - 19), (x + 39, y - 16)]), 'wood', 4)
    for a, b in ((39, -24), (42, -25), (40, -15), (43, -17)): L.put(L.rect(x + a, y + b, 1, 1), 'white', S(6))
    q = L.ell(x - 10, y + 3, 11, 10) | L.ell(x + 4, y - 2, 9, 8) | L.rect(x - 6, y - 7, 8, 15); k = part(L, q, 'wood', 6); tone(L, k & ~sh(k, 0, -2), 4); tone(L, k & (L.xx < x - 14), 5); tone(L, k & ~sh(k, 0, 1), 7); L.put(k & (grow(~k)), 'wood', S(3))
    L.put(L.ell(x + 2, y - 1, 3.4, 3.4), 'wood', S(1)); L.put(L.rect(x - 13, y + 3, 5, 2), 'wood', S(2)); L.put(L.line([(x - 10, y + 3), (x + 9, y - 3)], 1), 'white', S(6))
@lru_cache(None)
def _boy(pose):
    L = Layer(); x = 205; y = 175 if pose != 'play' else 176; sitter(L, x, 0, 'jean', 'jean', 2, hands=pose not in ('play',))
    L.put(L.poly([(x - 4, 174), (x + 4, 174), (x + 3, 206), (x - 3, 206)]), 'white', S(5)); L.put(L.poly([(x - 4, 174), (x - 1, 174), (x - 2, 206), (x - 3, 206)]), 'white', S(4))   # white shirt, open jacket
    for sd in (-1, 1):
        L.put(L.line([(x + sd * 4, 178), (x + sd * 4, 212)], 1), 'jean', S(1)); L.put(L.line([(x + sd * 6, 180), (x + sd * 6, 210)], 1) & (L.yy % 3 < 2), 'wood', S(6)); part(L, L.poly([(x + sd * 3, 173), (x + sd * 9, 174), (x + sd * 11, 179), (x + sd * 5, 182)]), 'jean', 4 + (sd > 0)); L.put(L.rect(x + sd * 9 - 2, 188, 4, 1), 'jean', S(1)); L.put(L.rect(x + sd * 9, 190, 1, 1), 'metal', S(7))
    if pose == 'play':
        guitar_s(L, x, 205, True)
        for sd, P in ((1, [(x + 10, 178), (x + 15, 181), (x + 21, 194), (x + 27, 193), (x + 28, 199), (x + 19, 202), (x + 11, 192)]), (-1, [(x - 10, 178), (x - 15, 181), (x - 21, 196), (x - 17, 203), (x - 6, 204), (x - 6, 198), (x - 13, 196), (x - 10, 188)])):
            k = part(L, L.poly(P), 'jean', 4 if sd > 0 else 3); tone(L, k & ~sh(k, -1, 1), 5 if sd > 0 else 4)
        part(L, L.poly([(x + 27, 191), (x + 32, 189), (x + 33, 195), (x + 28, 198)]), 'skin', 5); L.put(L.rect(x + 29, 191, 1, 4) | L.rect(x + 31, 190, 1, 4), 'skin', S(3)); k = part(L, L.poly([(x - 6, 199), (x - 1, 200), (x + 1, 204), (x - 2, 207), (x - 6, 205)]), 'skin', 5); L.put(L.rect(x - 3, 203, 3, 1), 'skin', S(3))
    face_s(L, x, y, 5, 1, dict(look=3).get(pose, 1), 'shut' if pose == 'play' else 'open', 0 if pose == 'look' else 1)
    curls_s(L, [(x + a, y + b, r) for a, b, r in ((-10, -10, 3), (12, -11, 3), (-11, -15, 3.4), (12, -16, 3.4), (-9, -21, 4), (9, -22, 4), (-4, -25, 4), (4, -26, 4), (0, -22, 4), (-6, -18, 3), (6, -18, 3), (-2, -18, 2.6), (2, -17, 2.4), (-11, -7, 2.2))]); return ink(L)
def guitar_boy(pose='sit'): return _boy(pose).copy()   # 'sit', 'play' (eyes shut, guitar across his lap), 'look' (looks past us, not smiling)

# ------------------------------------------------------------------ Elsie at middle size (about 175 px tall): climbing in, sitting in the first seat. x 240, soles y 262
def m_eyes(L, x, y, dx=0, dy=0, lid='calm'):
    for sd in (-1, 1):
        X = x + sd * 9
        if lid in ('shut', 'happy'): q = [(X - 5, y + 1), (X - 2, y + (3 if lid == 'shut' else -2)), (X + 2, y + (3 if lid == 'shut' else -2)), (X + 5, y + 1)]; L.put(L.line(q, 2), 'void', S(2)); continue
        op = L.ell(X, y, 5, 4.8); L.put(op, 'white', S(6)); L.put(op & (L.yy < y - 3), 'white', S(4)); I = op & L.ell(X + dx, y + dy, 3.5, 4.2); L.put(I, 'white', S(2)); L.put(I & (L.yy > y + dy), 'white', S(3)); L.put(op & L.ell(X + dx, y + dy, 1.7, 2.2), 'void', S(1)); L.put(op & L.rect(X + dx, y + dy - 3, 2, 2), 'white', S(7), .85)
        k = (sh(op, 0, -1) | sh(op, sd, -1)) & ~op & (L.yy < y + 1); L.put(k, 'void', S(2)); L.put(L.rect(X + (5 if sd > 0 else -6), y - 2, 2, 1), 'void', S(2)); L.put(sh(op, 0, 1) & ~op & (L.yy > y + 3), 'skin', S(4))
def m_head(L, x, y, mouth=0, look=(0, 0), lid='calm', mood='smile'):   # chin at y; the outlines are those of the big bust, at 0.4
    Z = lambda pts: shape(L, [(x + a * .4, y + (b - 175) * .4) for a, b in pts])
    k = part(L, Z([(-50, 188), (-72, 168), (-80, 132), (-74, 88), (-52, 50), (-20, 26), (8, 22), (42, 38), (68, 72), (79, 116), (76, 160), (54, 188)]), 'glow', 3)
    tone(L, k & Z([(20, 20), (54, 44), (84, 110), (82, 170), (50, 194), (62, 150), (62, 104), (44, 64)]), 4); tone(L, k & Z([(34, 40), (56, 62), (72, 100), (74, 132), (62, 104)]), 5); tone(L, k & Z([(-84, 100), (-62, 90), (-62, 150), (-44, 192), (-84, 190)]), 2)
    for a, b in (((-2, 24), (2, 46)), ((-40, 42), (-50, 78)), ((58, 60), (62, 96)), ((-74, 126), (-64, 160))): step(L, k & L.line([(x + a[0] * .4, y + (a[1] - 175) * .4), (x + b[0] * .4, y + (b[1] - 175) * .4)], 2), -1)
    i = Z([(-42, 186), (-60, 164), (-65, 130), (-60, 94), (-42, 64), (-14, 47), (10, 46), (40, 60), (58, 90), (64, 128), (60, 164), (44, 186)]); L.put(grow(i) & ~i, 'glow', S(5)); L.put(grow(i) & ~i & (L.xx < x), 'glow', S(4)); L.put(i, 'glow', S(1))
    h = Z([(-52, 74), (-58, 110), (-58, 150), (-50, 170), (-34, 170), (34, 170), (50, 170), (58, 150), (58, 110), (52, 74), (20, 52), (-20, 52)]); L.put(grow(h) & ~h, 'void', S(2)); L.put(h, 'wood', S(2)); tone(L, h & (np.abs(L.xx - x + 20) < 1), 3); tone(L, h & (np.abs(L.xx - x - 20) < 1), 4)
    f = part(L, Z([(-43, 92), (-47, 116), (-47, 137), (-42, 152), (-30, 165), (-13, 173), (0, 175), (13, 173), (30, 165), (42, 152), (47, 137), (47, 116), (43, 92), (0, 72)]), 'skin', 6); tone(L, f & Z([(-60, 80), (-34, 90), (-38, 138), (-30, 154), (-4, 172), (-40, 184), (-66, 140)]), 5); tone(L, f & Z([(-60, 100), (-44, 108), (-44, 142), (-30, 160), (-12, 172), (-40, 184), (-66, 140)]), 4); tone(L, f & (L.yy < y - 27), 5)
    tone(L, f & L.ell(x + 13, y - 10, 5, 3), 7); blush(L, f, x - 12, y - 11, 4, 6); blush(L, f, x + 13, y - 10, 4, 7)
    m_eyes(L, x, y - 19, *look, lid); L.put(L.rect(x - 1, y - 11, 2, 1), 'skin', S(4)); L.put(L.rect(x + 1, y - 13, 1, 2), 'skin', S(7))
    if mouth == 0:
        if mood == 'smile': L.put(L.line([(x - 5, y - 8), (x - 3, y - 6), (x + 3, y - 6), (x + 5, y - 8)], 1), 'red', S(1))
        else: L.put(L.rect(x - 3, y - 6, 6, 1), 'red', S(1))
        L.put(L.rect(x - 1, y - 4, 3, 1), 'skin', S(7))
    else: k = L.poly([(x - 4, y - 8), (x + 4, y - 8), (x + 3, y - 6 + mouth), (x + 1, y - 5 + mouth), (x - 1, y - 5 + mouth), (x - 3, y - 6 + mouth)]); L.put(grow(k) & ~k, 'skin', S(4)); L.put(k, 'red', S(1)); L.put(k & (L.yy == y - 8), 'white', S(6)); L.put(k & (L.yy >= y - 5), 'plum', S(5))
    k = Z([(-48, 100), (-46, 78), (-26, 56), (0, 51), (26, 56), (46, 78), (48, 100), (30, 94), (-30, 94)]); L.put(k, 'wood', S(2))
    for a, b, c in ((-15, -18, -23), (-10, -12, -26), (-4, -6, -26), (2, 0, -25), (8, 8, -27), (14, 15, -26), (17, 18, -23)): q = L.poly([(x + a - 3.5, y - 34), (x + a + 3, y - 34), (x + b, y + c)]); L.put(sh(q, 0, 1) & ~q & f, 'skin', S(4)); L.put(q, 'wood', S(2)); tone(L, q & L.line([(x + a, y - 34), (x + b, y + c)], 1), 3 if a < 6 else 4)
    L.put(L.line([(x - 12, y - 40), (x - 2, y - 43), (x + 6, y - 42)], 1) & (L.xx.astype(int) % 4 > 0), 'wood', S(4)); k = part(L, L.line([(x + 9, y - 38), (x + 16, y - 33)], 3), 'red', 5); tone(L, k & ~sh(k, 0, 1), 7)
def m_welly(L, x, y, h, sd):
    k = part(L, shape(L, [(x - 8, y - h), (x + 6, y - h), (x + 7, y - 11), (x + 8 + 2 * (sd > 0), y - 6), (x + 9 + 2 * (sd > 0), y), (x - 9 - 2 * (sd < 0), y), (x - 9 - 2 * (sd < 0), y - 6), (x - 8, y - 11)]), 'leaf', 4); tone(L, k & (L.xx > x + 1), 5); tone(L, k & (L.xx < x - 5), 3); tone(L, k & (L.yy > y - 4), 2); L.put(k & (L.yy == y - 4), 'leaf', S(6)); L.put(k & (L.yy < y - h + 5), 'leaf', S(6)); L.put(k & (L.yy == y - h + 5), 'void', S(3)); L.put(L.line([(x + 4, y - h + 9), (x + 4, y - 12)], 1), 'leaf', S(7)); step(L, k & L.line([(x - 6, y - 9), (x + 4, y - 12)], 1), -1)
def m_hand(L, x, y, up=0):   # her raised left hand, palm to us, wrist at (x, y); up = fingers stretched (1 index .. 4 little, 5 thumb), the rest folded into the palm
    X = lambda i: x - 6 + 4 * i; tip = (-27, -29, -27, -23)
    for i in range(4):
        if up > i: q = part(L, L.poly([(X(i) - 1, y - 10), (X(i) - 1 + (i > 2), y + tip[i] + 1), (X(i) + (i > 2), y + tip[i]), (X(i) + 1 + (i > 2), y + tip[i] + 1), (X(i) + 1, y - 10)]), 'skin', 6); tone(L, q & (L.xx == X(i) - 1), 5); step(L, q & (L.yy == y - 17), -1)
    if up > 4: q = part(L, lock(L, [(x - 5, y - 5), (x - 11, y - 10), (x - 14, y - 16)], 5, .7, 1), 'skin', 6); tone(L, q & ~sh(q, 1, 0), 5)
    k = part(L, shape(L, [(x - 5, y + 2), (x - 8, y - 5), (x - 8, y - 13), (x, y - 15), (x + 7, y - 13), (x + 8, y - 6), (x + 5, y + 2)]), 'skin', 6); tone(L, k & (L.xx < x - 4), 5); step(L, k & (L.line([(x - 5, y - 9), (x + 1, y - 7), (x + 6, y - 9)], 1)), -1)
    for i in range(4):
        if up <= i: q = part(L, L.poly([(X(i) - 1, y - 14), (X(i) + 1, y - 14), (X(i) + 2, y - 8), (X(i) + 1, y - 6), (X(i) - 1, y - 6)]), 'skin', 5); tone(L, q & (L.yy < y - 11), 6)
    if up < 5: q = part(L, lock(L, [(x - 6, y - 2), (x - 3, y - 5), (x + (5 if up < 3 else 8), y - 6)], 5, .7, 1), 'skin', 6); tone(L, q & ~sh(q, 0, -1), 5)
@lru_cache(None)
def m_figure(pose, count=0, legs=0):   # everything of her but the head. 'stand' (hands on the case handle), 'seated' (one hand counts); legs = small swing
    L = Layer(); x = 240; n = 0
    if pose == 'stand':
        for sd in (-1, 1): kx = x + sd * 9; k = part(L, L.rect(kx - 5, 214, 11, 24), 'skin', 5); tone(L, k & (L.xx < kx - 2), 4); tone(L, k & (L.yy < 226), 3); k = part(L, L.rect(kx - 6, 229, 13, 9), 'white', 5); tone(L, k & (L.xx > kx), 6); step(L, k & (L.xx.astype(int) % 3 == 0), -1); m_welly(L, kx, 262, 26, sd)
        k = part(L, shape(L, [(x - 14, 144), (x - 24, 156), (x - 27, 190), (x - 33, 222), (x - 12, 227), (x + 12, 227), (x + 33, 222), (x + 27, 190), (x + 24, 156), (x + 14, 144)]), 'glow', 3); lo = 224
    else:
        for sd in (-1, 1):
            kx = x + sd * 10 + legs * sd * (sd > 0); dy = legs * (1 if sd > 0 else -1); k = part(L, L.rect(kx - 5, 205, 11, 24 + dy), 'skin', 5); tone(L, k & (L.xx < kx - 2), 4); tone(L, k & (L.yy < 213), 3); k = part(L, L.rect(kx - 6, 220 + dy, 13, 9), 'white', 5); tone(L, k & (L.xx > kx), 6); step(L, k & (L.xx.astype(int) % 3 == 0), -1); m_welly(L, kx, 253 + dy, 26, sd)
        k = part(L, shape(L, [(x - 14, 144), (x - 23, 154), (x - 25, 180), (x - 28, 200), (x - 26, 211), (x - 4, 213), (x, 210), (x + 4, 213), (x + 26, 211), (x + 28, 200), (x + 25, 180), (x + 23, 154), (x + 14, 144)]), 'glow', 3); lo = 206
    tone(L, k & (L.xx < x - 12), 2); tone(L, k & (L.xx > x + 12), 4); tone(L, k & ~sh(k, -2, 1) & (L.xx > x + 8), 5)
    for p in ([(x - 15, 168), (x - 11, 188), (x - 17, lo - 4)], [(x + 11, 166), (x + 15, 188), (x + 12, lo - 4)], [(x - 5, 180), (x - 7, lo - 6)]): step(L, k & lock(L, p, 5, 0, .3), -1); step(L, k & lock(L, [(a + 4, b) for a, b in p], 3, 0, .3), 1)
    if pose == 'seated': step(L, k & L.line([(x - 26, 194), (x - 8, 197), (x + 8, 197), (x + 26, 194)], 1), -1); tone(L, k & (L.yy > 198) & (L.yy < 202) & (np.abs(L.xx - x) > 3), 4); step(L, k & (L.yy > 207), -1)
    step(L, k & (L.yy > lo + 1) & (pose == 'stand'), -1); q = L.rect(x - 4, 148, 9, lo - 146) & k; L.put(q, 'glow', S(3)); L.put(q & (L.xx == x + 4), 'glow', S(5)); L.put(q & (L.xx == x - 4), 'glow', S(1)); L.put(q & (L.xx == x - 2) & (L.yy % 4 < 2), 'glow', S(1))
    for y in (162, 178, 194): part(L, L.ell(x + .5, y, 2.2, 2.2), 'wood', 3); L.put(L.rect(x + 1, y - 2, 1, 1), 'wood', S(6))
    for sd in (-1, 1): q = part(L, shape(L, [(x + sd * 1, 154), (x + sd * 8, 146), (x + sd * 17, 143), (x + sd * 20, 149), (x + sd * 9, 158)]), 'glow', 4 if sd > 0 else 2); tone(L, q & ~sh(q, 0, 1), 5 if sd > 0 else 3)
    def sleeve(pts, sd):
        k = part(L, shape(L, pts), 'glow', 4 if sd > 0 else 2); tone(L, k & ~sh(k, -2, 1), 5 if sd > 0 else 3); return k
    if pose == 'stand':
        for sd in (-1, 1):
            k = sleeve([(x + sd * 17, 149), (x + sd * 26, 154), (x + sd * 33, 174), (x + sd * 36, 194), (x + sd * 34, 203), (x + sd * 25, 203), (x + sd * 24, 188), (x + sd * 19, 170)], sd)
            for y in (174, 186): step(L, k & L.line([(x + sd * 22, y + 3), (x + sd * 34, y)], 1), -1)
            h = part(L, shape(L, [(x + sd * 25, 205), (x + sd * 34, 205), (x + sd * 36, 212), (x + sd * 33, 219), (x + sd * 27, 219), (x + sd * 24, 212)]), 'skin', 6 if sd > 0 else 5)
            for a in (28, 31): step(L, h & L.rect(x + sd * a, 212, 1, 7), -1)
    else:
        k = sleeve([(x - 16, 149), (x - 25, 154), (x - 32, 174), (x - 29, 188), (x - 12, 199), (x - 7, 191), (x - 20, 180), (x - 18, 166)], -1); step(L, k & L.line([(x - 30, 182), (x - 21, 178)], 1), -1); h = part(L, shape(L, [(x - 11, 190), (x - 2, 193), (x + 2, 199), (x - 3, 203), (x - 12, 200)]), 'skin', 5); step(L, h & L.line([(x - 8, 198), (x, 200)], 1), -1)
        sleeve([(x + 16, 149), (x + 25, 154), (x + 31, 168), (x + 36, 184), (x + 30, 193), (x + 20, 186), (x + 17, 170)], 1); m_hand(L, x + 41, 157, count)
        k = sleeve([(x + 33, 158), (x + 48, 157), (x + 49, 172), (x + 44, 188), (x + 35, 195), (x + 26, 190), (x + 30, 176)], 1); L.put(k & (L.yy == 162), 'glow', S(2)); step(L, k & lock(L, [(x + 31, 186), (x + 38, 180), (x + 40, 172)], 3, 0), -1)
    return L
@lru_cache(None)
def m_top(mouth=0, look=(0, 0), lid='calm', mood='smile'): L = Layer(); m_head(L, 240, 147, mouth, look, lid, mood); return L
@lru_cache(None)
def m_case(sw=0):   # her suitcase beside her at the middle size: x 206-274, bottom y 262; sw -3..3 = swing of the tags
    L = Layer(); x, y, w, h = 206, 211, 68, 51; g = streaks(L.m.shape, 73, 4, 14); a = part(L, shape(L, [(228, 212), (229, 203), (235, 200), (246, 200), (252, 203), (253, 212), (248, 212), (246, 206), (235, 206), (233, 212)]), 'wood', 3); tone(L, a & ~sh(a, 0, 1), 5)
    k = part(L, L.poly([(x + 2, y), (x + w - 3, y), (x + w - 1, y + 2), (x + w - 1, y + h - 3), (x + w - 3, y + h - 1), (x + 2, y + h - 1), (x, y + h - 3), (x, y + 2)]), 'wood', 4); tone(L, k & (L.xx + .4 * L.yy > x + 142), 5); tone(L, k & (L.xx + .4 * L.yy < x + 104), 3); step(L, k & (g > .7), 1); step(L, k & (g < -.7), -1); tone(L, k & (L.yy < y + 1), 6); tone(L, k & (L.yy > y + h - 3), 2); tone(L, k & (L.yy == y + 14), 1); tone(L, k & (L.yy == y + 15), 6); tone(L, k & (L.yy == y + 3) & (L.xx.astype(int) % 4 < 2), 6)
    for sx in (x + 11, x + w - 18): q = part(L, L.rect(sx, y, 7, h), 'wood', 2); tone(L, q & (L.xx == sx + 6), 4); q = part(L, L.rect(sx - 1, y + 11, 9, 8), 'metal', 6); L.put(L.rect(sx + 1, y + 13, 5, 4), 'wood', S(2)); L.put(L.rect(sx + 3, y + 12, 1, 5), 'metal', S(7))
    for cx, cy, u, v in ((x, y, 1, 1), (x + w - 1, y, -1, 1), (x, y + h - 1, 1, -1), (x + w - 1, y + h - 1, -1, -1)): q = L.poly([(cx, cy), (cx + u * 7, cy), (cx, cy + v * 7)]) & k; L.put(q, 'metal', S(4)); L.put(L.rect(cx + u * 2 - (u < 0), cy + v * 2 - (v < 0), 2, 2), 'metal', S(6))
    q = part(L, L.rect(228, 230, 14, 10), 'sky', 6); L.put(q & (L.yy > 236), 'sky', S(4)); L.put(q & L.ell(235, 236, 3, 3) & (L.yy < 237), 'glow', S(4)); part(L, L.ell(248, 246, 6, 6), 'paper', 5); L.put(L.ell(248, 246, 4.6, 4.6), 'leaf', S(4)); L.put(L.poly([(248, 242), (251, 248), (245, 248)]), 'paper', S(6)); q = part(L, L.poly([(227, 245), (238, 243), (239, 252), (228, 254)]), 'red', 5); L.put(L.rect(231, 248, 4, 1) | L.rect(232, 247, 2, 4), 'paper', S(6))
    for i, (a, n) in enumerate(((233, 5), (240, 6), (248, 5))): lean = sw * (1 + .4 * (i % 2)) + (i - 1) * 2; P = lambda u, v: (a + u + lean * v / 14, 208 + v); L.put(L.line([(a, 206), P(0, 6)], 1), 'paper', S(4)); q = part(L, L.poly([P(-2, 5), P(2, 5), P(4, 8), P(4, 20), P(-4, 20), P(-4, 8)]), 'paper', n); tone(L, q & ~sh(q, 1, 0), n - 1); L.put(L.rect(*[round(v) for v in P(0, 7)], 1, 1), 'red', S(3)); [L.put(L.line([P(-2, v), P(2, v)], 1), 'wood', S(2)) for v in (11, 14, 17)]
    return ink(L)

# ------------------------------------------------------------------ grown-up and nearly grown-up faces, big: the boy with the guitar and the young woman in the bus. Same frame as Elsie: middle x 240, eyes y 118, chin y 180
AY = 118
def a_head(sk, jaw=0):   # neck, ears, face. sk = skin step; jaw = broader chin
    L = Layer(); k = part(L, shape(L, [(C - 20, 160), (C + 21, 160), (C + 25, 210), (C - 24, 210)]), 'skin', sk - 3); tone(L, k & (L.xx > C + 8), sk - 2)
    for sd in (-1, 1): k = part(L, shape(L, [(C + sd * 42, 114), (C + sd * 50, 109), (C + sd * 55, 116), (C + sd * 52, 131), (C + sd * 46, 139), (C + sd * 41, 136)]), 'skin', sk - 1 + (sd > 0)); tone(L, k & shape(L, [(C + sd * 45, 117), (C + sd * 50, 115), (C + sd * 50, 125), (C + sd * 46, 131)]), sk - 2)
    f = part(L, shape(L, [(C - 44, 84), (C - 46, 108), (C - 44, 132), (C - 38 - jaw * .5, 152), (C - 25 - jaw, 170), (C - 10 - jaw * .6, 179), (C, 181), (C + 11 + jaw * .6, 179), (C + 26 + jaw, 170), (C + 38 + jaw * .5, 152), (C + 45, 132), (C + 46, 108), (C + 44, 84), (C, 62)]), 'skin', sk)
    tone(L, f & shape(L, [(C - 60, 80), (C - 31, 88), (C - 35, 114), (C - 38, 132), (C - 28, 150), (C - 20, 166), (C - 4, 177), (C + 3, 188), (C - 40, 190), (C - 62, 130)]), sk - 1); tone(L, f & shape(L, [(C - 60, 100), (C - 42, 104), (C - 42, 136), (C - 32, 157), (C - 18, 172), (C - 4, 180), (C - 40, 192), (C - 66, 140)]), sk - 2)
    tone(L, f & shape(L, [(C - 52, 60), (C + 52, 60), (C + 47, 92), (C + 24, 97), (C, 94), (C - 24, 98), (C - 48, 97)]), sk - 1); tone(L, f & shape(L, [(C + 17, 143), (C + 30, 139), (C + 42, 128), (C + 40, 141), (C + 33, 149), (C + 23, 150)]), sk + 1); tone(L, f & shape(L, [(C - 5, 172), (C + 4, 170), (C + 11, 172), (C + 4, 176)]), sk + 1); tone(L, f & L.line(crv([(C + 45, 130), (C + 38, 152), (C + 26, 168), (C + 11, 178)], False), 2), sk - 1)
    tone(L, shape(L, [(C - 2, 122), (C - 4, 132), (C - 8, 139), (C - 6, 143), (C, 143), (C - 1, 134)]), sk - 1); tone(L, strand(L, [(C - 8, 141), (C - 4, 144), (C + 1, 143), (C + 5, 144), (C + 8, 141)]), sk - 2); tone(L, L.rect(C - 5, 142, 3, 2) | L.rect(C + 3, 142, 3, 2), 1); tone(L, L.rect(C + 2, 133, 3, 5) | L.rect(C + 2, 122, 1, 11), sk + 1); return L
@lru_cache(None)
def a_eyes(who, lid='calm', dx=0, dy=0):
    L = Layer(); iris, sk, h = dict(boy=(('wood', 2, 3, 5), 5, 9.5), woman=(('leaf', 3, 5, 6), 6, 10))[who]
    for sd in (-1, 1): eye(L, C + sd * 23, AY, sd, 12.5, h, lid, dx, dy, iris, sk if sd > 0 else sk - 1)
    return L
@lru_cache(None)
def a_brows(who, up=0, inner=0):
    L = Layer(); th, n, m = dict(boy=(6.5, 1, 'wood'), woman=(3.5, 3, 'wood'))[who]
    for sd in (-1, 1): x, y = C + sd * 23, AY - 19 - up; k = lock(L, [(x - sd * 13, y + 3 - inner), (x - sd * 3, y - 1 - inner // 2), (x + sd * 7, y), (x + sd * 15, y + 5)], th, .15, .8); L.put(k, m, S(n)); tone(L, k & ~sh(k, 0, 1), n + 1)
    return L
@lru_cache(None)
def a_mouth(who, m='calm', o=0):
    L = Layer(); lips(L, m, o, C, 157, 12, 5 if who == 'boy' else 6)
    if who == 'woman' and o == 0: k = L.m == MATS['red']; L.put((sh(k, 0, -1) | sh(k, 0, 1) | sh(k, 0, 2)) & ~k & (np.abs(L.xx - C) < 9), 'plum', S(6)); L.put(k, 'red', S(2))
    if m == 'smile' and who == 'boy': [L.put(strand(L, [(C + sd * 18, 143), (C + sd * 21, 149), (C + sd * 19, 155)]), 'skin', S(3 if who == 'boy' else 4)) for sd in (-1, 1)]
    return L
_n = tall('newcomer')
def big_curls(L, Q, n0=2, seed=1):   # wet curls, back to front: (x, y, r) from the middle; drops of cold light sit on some
    r = np.random.default_rng(seed); U = np.zeros(L.m.shape, bool)
    for x, y, q in Q: U |= L.ell(C + x, y, q, q * .92)
    L.put(grow(U) & ~U, 'void', S(2)); L.put(U, 'wood', S(1))
    for i, (x, y, q) in enumerate(Q):
        _n.coil(L, C + x, y, q, n0 + (x > 12), r.uniform(0, 6.28), r.choice([-1, 1]))
        if i % 2: a = L.rect(round(C + x + q * .2), round(y - q * .55), 2, 1); L.put(a & U, 'fog1', S(7))
def y_back(): L = Layer(); big_curls(L, [(-47, 132, 7), (48, 130, 7), (-52, 118, 9), (52, 116, 9), (-55, 101, 10), (55, 100, 10), (-51, 84, 11), (52, 83, 11), (-44, 66, 12), (45, 65, 12), (-30, 52, 12), (31, 51, 12), (-12, 45, 12), (12, 44, 12)], 2, 4); return L
def y_front():
    L = Layer(); big_curls(L, [(-24, 60, 11), (25, 59, 11), (0, 55, 12), (-40, 76, 10), (41, 75, 10), (-14, 68, 11), (15, 67, 11), (-44, 92, 8), (45, 91, 7), (-29, 78, 10), (30, 77, 10), (0, 72, 10), (-13, 82, 9), (16, 81, 9), (-35, 90, 6), (3, 86, 8), (-22, 90, 6), (29, 89, 6)], 2, 9)
    for p in ([(C + 4, 90), (C + 9, 97), (C + 5, 103), (C + 1, 99)], [(C - 24, 92), (C - 29, 99), (C - 25, 105)]): k = strand(L, p); L.put(grow(k) & ~k & (L.m == 0), 'void', S(2)); L.put(k, 'wood', S(3))
    return L
def y_body():   # wet denim jacket over a pale shirt, collar half up
    L = Layer(); k = part(L, shape(L, [(C - 34, 186), (C - 72, 200), (C - 104, 220), (C - 120, 256), (C - 128, 330), (C + 128, 330), (C + 120, 256), (C + 104, 220), (C + 72, 200), (C + 34, 186)]), 'jean', 3); g = streaks(L.m.shape, 61, 2, 6, axis=0, keep=.5)
    tone(L, k & shape(L, [(C + 40, 190), (C + 76, 202), (C + 106, 222), (C + 130, 300), (C + 104, 268), (C + 84, 232)]), 4); tone(L, k & shape(L, [(C - 140, 200), (C - 70, 202), (C - 62, 240), (C - 74, 330), (C - 140, 330)]), 2); step(L, k & (g > .7) & (L.xx > C - 60), 1)
    for p, w in (([(C - 88, 216), (C - 78, 244), (C - 86, 290)], 9), ([(C - 52, 224), (C - 42, 250), (C - 50, 290)], 8), ([(C + 44, 222), (C + 54, 250), (C + 46, 290)], 8), ([(C + 90, 218), (C + 80, 246), (C + 92, 290)], 9)): step(L, k & lock(L, p, w, 0, .3), -1); step(L, k & lock(L, [(a + w * .7, b + 1) for a, b in p], w * .5, 0, .3), 1)
    for sd in (-1, 1):   # yoke seam, chest pocket, armhole, all in orange thread
        a = strand(L, [(C + sd * 96, 236), (C + sd * 60, 233), (C + sd * 22, 236)]); step(L, k & a, -2); L.put(k & sh(a, 0, 2) & (L.xx.astype(int) % 4 < 2), 'wood', S(5)); a = lock(L, [(C + sd * 84, 208), (C + sd * 80, 250), (C + sd * 86, 330)], 3, 1); step(L, k & a, -2); L.put(k & sh(a, -sd * 3, 0) & ~sh(a, -sd * 2, 0) & (L.yy.astype(int) % 4 < 2), 'wood', S(5))
        q = part(L, L.poly([(C + sd * 34, 244), (C + sd * 66, 243), (C + sd * 66, 254), (C + sd * 50, 261), (C + sd * 34, 255)]), 'jean', 4 if sd > 0 else 3); L.put(q & sh(~q, 0, -2), 'wood', S(4)); part(L, L.ell(C + sd * 50, 253, 2.5, 2.5), 'metal', 6)
    q = part(L, shape(L, [(C - 26, 196), (C, 206), (C + 27, 196), (C + 18, 330), (C - 17, 330)]), 'white', 5); tone(L, q & (L.xx < C - 7), 4); tone(L, q & (L.xx > C + 8), 6)
    for p in ([(C - 8, 212), (C - 3, 236), (C - 10, 268)], [(C + 9, 210), (C + 5, 240), (C + 10, 270)]): step(L, q & lock(L, p, 5, 0, .4), -1)
    L.put(q & (L.yy < 210 - np.abs(L.xx - C) * .35), 'white', S(6)); L.put(q & L.line(crv([(C - 24, 203), (C, 213), (C + 24, 203)], False), 1), 'white', S(3))
    for sd in (-1, 1):
        a = L.line([(C + sd * 22, 206), (C + sd * 18, 330)], 2); L.put(a, 'void', S(2)); L.put(sh(a, sd * 5, 0) & (L.yy % 5 < 3), 'wood', S(5))
        L.m[(L.yy < 206) & (np.abs(L.xx - C) < 26) & (L.m == MATS['jean'])] = 0   # the neck shows between the collars
        k = part(L, shape(L, [(C + sd * 18, 214), (C + sd * 22, 194), (C + sd * 30, 178), (C + sd * 46, 180), (C + sd * 58, 194), (C + sd * 50, 212), (C + sd * 34, 226)]), 'jean', 5 if sd > 0 else 3); tone(L, k & ~sh(k, 0, 2), 6 if sd > 0 else 4); L.put(k & sh(~k, 0, -3) & sh(k, 0, -2) & (L.xx.astype(int) % 4 < 2), 'wood', S(5)); step(L, k & lock(L, [(C + sd * 30, 184), (C + sd * 34, 200), (C + sd * 32, 218)], 4, 0), -1)
    edge_light(L, L.yy > 186, C); return L
@lru_cache(64)
def boy_bust(mood='calm', mouth=0, look=(0, 0), lid=None, hx=0, hy=0):   # moods smile, calm, ask
    m, up, inner, l = dict(smile=('smile', 1, 0, 'calm'), calm=('calm', 0, 0, 'calm'), ask=('quiet', 2, 3, 'wide'))[mood]
    return merge(*[(q, hx, hy) for q in (lay(y_back), lay(a_head, 5, 1), a_eyes('boy', lid or l, *look), a_brows('boy', up, inner), a_mouth('boy', m, mouth), lay(y_front))], lay(y_body))
def w_back():
    L = Layer(); k = part(L, shape(L, [(C - 46, 60), (C - 60, 90), (C - 62, 126), (C - 68, 152), (C - 58, 172), (C - 40, 176), (C + 40, 176), (C + 59, 172), (C + 69, 152), (C + 62, 126), (C + 60, 90), (C + 46, 60), (C, 40)]), 'wood', 4)
    for a, n in ((-60, 2), (-54, 5), (-48, 2), (50, 3), (56, 6), (62, 4)): tone(L, k & lock(L, [(C + a * .86, 80), (C + a, 118), (C + a * 1.04, 148), (C + a * .84, 172)], 5, .3), n)
    return L
def w_front():   # auburn waves parted at the side, a green beret
    L = Layer()
    for p, w, n in (([(C + 14, 62), (C + 36, 74), (C + 50, 100), (C + 53, 128)], 17, 5), ([(C + 14, 62), (C + 28, 80), (C + 42, 92), (C + 47, 108)], 13, 6), ([(C + 12, 62), (C - 14, 72), (C - 38, 88), (C - 50, 112), (C - 52, 132)], 19, 4), ([(C + 10, 64), (C - 12, 80), (C - 32, 88), (C - 46, 100)], 13, 5), ([(C + 10, 66), (C - 2, 80), (C - 20, 86)], 9, 4)):
        k = part(L, lock(L, p, w, .1, .8), 'wood', n); tone(L, k & lock(L, [(a - 1, b + 3) for a, b in p], w * .25, 0), n - 2); tone(L, k & lock(L, [(a + 1, b - 2) for a, b in p], w * .25, 0), min(7, n + 1))
    k = part(L, shape(L, [(C - 56, 74), (C - 62, 56), (C - 46, 36), (C - 10, 27), (C + 32, 32), (C + 58, 48), (C + 58, 64), (C + 42, 66), (C + 10, 60), (C - 24, 66), (C - 46, 80)]), 'leaf', 4); tone(L, k & shape(L, [(C + 4, 26), (C + 36, 32), (C + 62, 52), (C + 44, 54), (C + 20, 42)]), 5); tone(L, k & shape(L, [(C - 66, 60), (C - 50, 50), (C - 38, 66), (C - 44, 84), (C - 66, 80)]), 3); step(L, k & lock(L, [(C - 30, 40), (C - 6, 48), (C + 20, 48)], 6, 0, .3), -1)
    k = part(L, lock(L, [(C - 2, 30), (C, 25), (C + 4, 21)], 4, .8, .9), 'leaf', 5); return L
def w_body():
    L = Layer(); k = part(L, shape(L, [(C - 30, 190), (C - 66, 204), (C - 94, 226), (C - 106, 330), (C + 106, 330), (C + 94, 226), (C + 66, 204), (C + 30, 190)]), 'leaf', 3); tone(L, k & (L.xx > C + 30), 4); tone(L, k & (L.xx < C - 56), 2)
    q = part(L, shape(L, [(C - 24, 190), (C + 25, 190), (C, 240)]), 'paper', 5); tone(L, q & (L.xx > C), 6)
    for sd in (-1, 1): k = part(L, shape(L, [(C + sd * 20, 182), (C + sd * 40, 190), (C + sd * 54, 210), (C + sd * 30, 232), (C + sd * 4, 256), (C + sd * 2, 240), (C + sd * 22, 212)]), 'leaf', 5 if sd > 0 else 3); tone(L, k & ~sh(k, 0, 2), 6 if sd > 0 else 4)
    edge_light(L, L.yy > 190, C); return L
@lru_cache(None)
def woman_bust(mood='smile', look=(0, 0), lid=None, hy=0): return merge(*[(q, 0, hy) for q in (lay(w_back), lay(a_head, 6, -4), a_eyes('woman', lid or 'calm', *look), a_brows('woman', 1, 0), a_mouth('woman', mood, 0), lay(w_front))], lay(w_body))

# ------------------------------------------------------------------ his guitar, big: lies in front of boy_bust, neck to our right
GA = np.radians(-24); GP = lambda u, v, *r: (205 + u * np.cos(GA) - v * np.sin(GA), 258 + u * np.sin(GA) + v * np.cos(GA), *r)   # u along the strings to the head, v across, downwards
def g_guitar():
    L = Layer(); T = lambda *q: [GP(*p) for p in q]; u = (L.xx - 205) * np.cos(GA) + (L.yy - 258) * np.sin(GA); v = -(L.xx - 205) * np.sin(GA) + (L.yy - 258) * np.cos(GA); g = streaks(L.m.shape, 88, 8, 26)
    k = part(L, L.poly(T((118, -7), (232, -5), (232, 5), (118, 7))), 'wood', 2); tone(L, k & (v < -3), 4)
    for i in range(11): a = 130 + 100 * (1 - .9 ** i) / .69 * .9; L.put(L.line(T((a, -5), (a, 5)), 1) & k, 'metal', S(7))
    for a in (150, 176, 198): L.put(L.ell(*GP(a, 0), 1.4, 1.4), 'white', S(6))
    k = part(L, L.poly(T((232, -8), (268, -10), (272, 0), (268, 10), (232, 8))), 'wood', 4); tone(L, k & (v < -5), 5)
    for a in (240, 250, 260):
        for sd in (-1, 1): part(L, L.ell(*GP(a, sd * 14), 3, 2.5), 'white', 6); L.put(L.ell(*GP(a, sd * 4), 1.5, 1.5), 'metal', S(7))
    k = shape(L, T((-58, 0), (-49, -38), (-10, -56), (30, -45), (55, -37), (86, -43), (114, -30), (122, 0), (114, 30), (86, 43), (55, 37), (30, 45), (-10, 56), (-49, 38))); d = sh(k, -4, 5); part(L, d, 'wood', 2); part(L, k, 'wood', 5)
    tone(L, k & (v < -14 + 8 * np.sin(u / 22)) & (u > 20), 6); tone(L, k & (u < -22), 4); step(L, k & (g > .7), 1); step(L, k & (g < -.7), -1); e = k; [e := e & sh(e, a, b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) * 2]; L.put(k & ~e, 'paper', S(5)); L.put(e & ~(sh(e, 1, 0) & sh(e, -1, 0) & sh(e, 0, 1) & sh(e, 0, -1)), 'wood', S(2))
    k = L.ell(*GP(70, 0), 18, 18); L.put(k, 'wood', S(4)); L.put(k & ((L.xx + L.yy).astype(int) % 4 < 2), 'paper', S(5)); L.put(L.ell(*GP(70, 0), 14, 14), 'void', S(4)); part(L, L.poly(T((4, -16), (12, -16), (12, 16), (4, 16))), 'wood', 2)
    L.put(shape(L, T((52, 14), (76, 20), (88, 30), (66, 36), (48, 26))) & ~k, 'wood', S(2))   # pick guard
    for i, a in enumerate((-4, -1.3, 1.3, 4)): L.put(L.line(T((8, a * 1.6), (232, a * .8)), 1), 'white', S(6 if i < 2 else 5))
    for p in ((-30, -20), (-22, -26)): L.put(L.ell(*GP(*p), 6, 6), 'red' if p[0] < -25 else 'sky', S(5)); L.put(L.ell(*GP(*p), 2, 2), 'paper', S(6))   # stickers
    return L
@lru_cache(None)
def g_left(i):   # fretting hand and sleeve; i = 0, 1 two chords
    L = Layer(); a = 168 + 9 * i; w = GP(a - 4, 22); k = _w.tube(L, [(C + 92, 222, 22), (C + 134, 262, 23), (C + 150, 256, 20), (w[0] + 8, w[1] + 24, 14)], 'jean', 3, 1.4); step(L, k & lock(L, [(C + 128, 236), (C + 138, 254), (C + 132, 276)], 7, 0), -1); part(L, lock(L, [(w[0] - 6, w[1] + 13), (w[0] + 6, w[1] + 18), (w[0] + 20, w[1] + 17)], 9, .8, .9), 'jean', 5)
    part(L, shape(L, [GP(a - 15, 6), GP(a + 14, 6), GP(a + 16, 18), GP(a + 8, 30), GP(a - 10, 30), GP(a - 17, 18)]), 'skin', 5)
    for j in range(4): b = a - 12 + 8 * j; q = part(L, lock(L, [GP(b + 1, 11), GP(b - 1, 4), GP(b - (2 if (j + i) % 2 else 0), -5 + 2 * ((j + i) % 3))], 7, .75, .95), 'skin', 5); tone(L, q & ~sh(q, -1, 1), 6); tone(L, q & ~sh(q, 1, 0), 4)
    return L
@lru_cache(None)
def g_right(d):   # strumming arm; d = pixels along the stroke
    L = Layer(); k = _w.tube(L, [(C - 96, 224, 23), (C - 132, 254, 23), (C - 104, 262, 20), (C - 48, 242 + d // 2, 14)], 'jean', 3, 1.4); tone(L, k & lock(L, [(C - 118, 246), (C - 84, 244), (C - 50, 233)], 6, 0), 4); step(L, k & lock(L, [(C - 128, 232), (C - 116, 250), (C - 120, 268)], 7, 0), -1)
    part(L, L.poly([(C - 52, 227 + d // 2), (C - 42, 226 + d // 2), (C - 39, 252 + d // 2), (C - 49, 255 + d // 2)]), 'jean', 5); y = 238 + d
    k = part(L, shape(L, [(C - 42, y - 9), (C - 22, y - 12), (C - 4, y - 6), (C + 2, y + 5), (C - 8, y + 13), (C - 28, y + 13), (C - 42, y + 9)]), 'skin', 5); tone(L, k & (L.yy < y - 5), 6); tone(L, k & (L.yy > y + 8), 4)
    for j, (a, b) in enumerate(((8, 14), (3, 19), (-4, 21), (-12, 20))): q = part(L, lock(L, [(C - 4 - 5 * j, y + 1 + j), (C + a * .8 - 1, y + 7), (C + a, y + b)], 7, .65, .95), 'skin', 5); tone(L, q & ~sh(q, -1, 1), 6)
    q = part(L, lock(L, [(C - 12, y - 7), (C + 4, y - 3), (C + 14, y + 5)], 8, .6, .95), 'skin', 6); return L

# ================================================================== the shots
from stop import HOUR, paint, rain, CLOSE, scene
import stop as St, tobias as To, counter_w as Cw
br = lambda t, w=2.4: round(.5 + .5 * np.sin(t * w))   # breath: one pixel up and down
def onto(img, parts, light=None):   # figures in front of a finished picture
    a = paint([(L, dx, dy, li) for L, dx, dy, li in parts], light); k = np.zeros((H, W), bool)
    for L, dx, dy, li in parts: k |= sh(L.m, int(dx), int(dy))[PAD:PAD + H, PAD:PAD + W] > 0
    return np.where(k[..., None], a, img)
def grade(img, mul, add=(0, 0, 0)): return np.clip(img * np.array(mul, np.float32) + np.array(add, np.float32), 0, 255).astype(np.uint8)
def blink(t, every=3.7, off=0.): q = (t + off) % every; return 'shut' if q < .1 else 'half' if q < .17 else None
def stamp(o, L, x, y=0):   # paste a small layer: its own (0, 0) lands on (x, y); clipped at the edges
    x, y = int(x), int(y); h, w = L.m.shape; H2, W2 = o.m.shape; ys = np.s_[max(0, y):min(H2, y + h)]; xs = np.s_[max(0, x):min(W2, x + w)]; q = np.s_[ys.start - y:ys.stop - y, xs.start - x:xs.stop - x]
    if ys.stop <= ys.start or xs.stop <= xs.start: return o
    k = L.m[q] > 0; o.m[ys, xs][k] = L.m[q][k]; o.s[ys, xs][k] = L.s[q][k]; o.e[ys, xs][k] = L.e[q][k]; return o
def spruce(mat, h, w, seed, shade): L = Layer(w=w + 8, h=h + 6); conifer(L, w // 2 + 4, h, h, w, mat, seed, shade); return L   # small canvases: painting trees one by one on a wide layer takes minutes
def pole_(mat, h, w, seed, shade, light=1): L = Layer(w=w * 3, h=h); trunk(L, w * 1.5, -PAD, h, w, mat, seed, shade, light, seed % 9 - 4); return L
def looped(L, reps=2):   # a strip that repeats: columns PAD.. of L, L.w wide
    o = Layer.__new__(Layer); c = np.s_[:, PAD:-PAD]
    for a in 'mse': q = getattr(L, a)[c]; setattr(o, a, np.hstack([q[:, -PAD:]] + [q] * reps + [q[:, :PAD]]))
    o.yy, o.xx = np.mgrid[-PAD:o.m.shape[0] - PAD, -PAD:o.m.shape[1] - PAD].astype(np.float32); return o
@cached
def evening(i):   # warm world outside the bus, repeats every 600 px: 0 sky, 1 far trees, 2 near trees and verge
    L = Layer(w=600); r = np.random.default_rng(40 + i)
    if i == 0:
        b = np.repeat(blobs((L.m.shape[0], L.m.shape[1] // 8 + 1), 57, 15, 3), 8, 1)[:, :L.m.shape[1]] + .25 * blobs(L.m.shape, 52, 9, 2); L.put(L.m == 0, 'glow', np.clip(.44 + .0017 * L.yy, 0, .74))
        k = b > .35 + .0035 * L.yy; L.put(k, 'plum', S(6)); L.put(k & ~sh(k, 0, -2), 'plum', S(7)); L.put(k & sh(k, 0, 5) & (b > .7), 'plum', S(5)); L.put(L.ell(330, 118, 19, 19), 'glow', S(6)); L.put(L.ell(330, 118, 16, 16), 'glow', S(7)); return looped(L)
    if i == 1:
        for x in range(0, 600, 16): h, w = int(r.integers(44, 84)), int(r.integers(20, 34)); q = spruce('plum', h, w, int(r.integers(1e6)), .40); x += int(r.integers(-6, 6)); [stamp(L, q, x - w // 2 - 4 + d, 190 - h) for d in (0, 600, -600)]
        L.put(L.yy >= 186, 'plum', S(2)); return looped(L)
    for x in range(44, 600, 118): w = int(r.integers(13, 22)); q = pole_('wood', 214, w, int(r.integers(1e6)), .30); stamp(L, q, x + int(r.integers(-22, 22)) - w * 1.5, 0)
    foliage(L, [(x + d, 196 + (x * 7) % 13 - 6, 26, 18) for x in range(0, 600, 34) for d in ((0, 600) if x < 30 else (0,))], 'wood', 60, light=(.5, -1), base=.30, amp=.30, dens=.5)
    L.put(L.yy >= 212, 'leaf', np.clip(.56 + .1 * streaks(L.m.shape, 9, 3, 12), 0, 1)); tufts(L, -PAD, 624, 214, 'leaf', 77, 4, 12, .6); L.put(L.yy >= 232, 'road', np.clip(.5 + .06 * streaks(L.m.shape, 10, 8, 30), 0, 1)); return looped(L)
def raised(i, up): L = lay(evening, i).copy(); L.m, L.s, L.e = (sh(q, 0, -up) for q in (L.m, L.s, L.e)); return L
def world(x, up=0): return [(lay(raised, 0, up // 2) if up else lay(evening, 0), -(x // 40), 0, 1), (lay(raised, 1, up) if up else lay(evening, 1), -(x // 6 % 600), 0, 1), (lay(raised, 2, up) if up else lay(evening, 2), -(x % 600), 0, 1)]
def swing_(t, t0, a=3.4): d = t - t0; return 0 if d < 0 else a * np.exp(-d * .9) * np.cos(d * 6.5)
@lru_cache(None)
def m_hold(sd):   # one of her hands closed round something: the fist of the standing figure with its fingers on our side
    L = Layer(); x = 240 + sd * 29; k = part(L, shape(L, [(x - 6, 203), (x + 6, 203), (x + 6, 214), (x + 3, 218), (x - 4, 218), (x - 7, 213)]), 'skin', 6 if sd > 0 else 5); tone(L, k & (L.yy > 214), 4); [step(L, k & L.rect(x - 5, y, 10, 1), -1) for y in (207, 211, 215)]; return L
@lru_cache(None)
def m_lead(up):   # her left leg lifted to the step, up = 0..4 quarters: goes behind the coat
    L = Layer(); u = up / 4; kx, y = 249 + 37 * u, 262 - 28 * u - 5 * np.sin(np.pi * u); part(L, L.line([(249, 214), (kx, y - 40 + 4 * u), (kx, y - 24)], 11), 'skin', 4); k = part(L, L.rect(kx - 6, y - 33, 13, 9), 'white', 5); tone(L, k & (L.xx > kx), 6); m_welly(L, round(kx), round(y), 26, 1); return L
def _mstep(up):   # the standing figure with that leg on the step
    L = m_figure('stand').copy(); k = (L.xx > 239) & (L.yy >= 228); L.m[k] = 0; k = (L.xx > 239) & (L.yy >= 222) & ((L.m == MATS['skin']) | (L.m == MATS['white'])) & (L.xx < 260); L.m[k] = 0; return merge(m_lead(up), L)
@cached
def bus_flank():   # the Friday bus from the roadside, close: nose at x 118, folding door x 262-404 with the steps inside, next window at the right. Skirt y 238
    L = Layer(); g, st = streaks(L.m.shape, 141, 5, 40), blobs(L.m.shape, 142, 40, 3); X, Y = L.xx, L.yy; nose = 118 + 26 * np.clip((60 - Y) / 90, 0, 1) ** 1.5 + 12 * np.clip((Y - 214) / 24, 0, 1) ** 2; b = (X > nose) & (Y < 238); far = np.clip((X - nose) / 60, 0, 1)
    L.put((X > 134) & (Y >= 236) & (Y < 247), 'void', S(2)); L.put(b, 'paper', np.clip(.62 + .16 * far + .02 * g, 0, 1)); L.put(b & (Y > 104), 'red', np.clip(.44 + .16 * far + .03 * g + .03 * st - .0010 * (Y - 104), 0, 1)); L.put(b & (np.abs(Y - 104) < 4), 'metal', S(5)); L.put(b & (Y == 101), 'metal', S(7)); L.put(b & (Y == 108), 'red', S(2)); L.put(b & (Y > 224), 'red', S(2)); L.put(b & (np.abs(Y - 223) < 2), 'metal', S(5)); L.put(b & (Y == 222), 'metal', S(7)); L.put(grow(b) & ~b & (Y < 238), 'void', S(2)); L.put(b & ~sh(b, 2, 0) & (Y > 108), 'red', S(6)); L.put(b & ~sh(b, 2, 0) & (Y < 100), 'paper', S(7))
    R = lambda x0, y0, x1, y1, r, a=0: np.hypot(np.maximum(0, np.abs(X - (x0 + x1) / 2) - (x1 - x0) / 2 + r), np.maximum(0, np.abs(Y - (y0 + y1) / 2) - (y1 - y0) / 2 + r)) <= r + a
    for x0, x1 in ((156, 236), (426, 560)):   # cab window; first passenger window, both full of evening sky
        L.put(R(x0, -60, x1, 86, 10, 5), 'metal', S(5)); L.put(R(x0, -60, x1, 86, 10, 5) & ~sh(R(x0, -60, x1, 86, 10, 5), 0, -1), 'metal', S(7)); L.put(R(x0, -60, x1, 86, 10, 2), 'void', S(2)); w = R(x0, -60, x1, 86, 10); L.put(w, 'glow', np.clip(.44 + .0022 * Y, 0, 1)); L.put(w & (Y > 66 + 7 * blobs(L.m.shape, 143, 9, 2)), 'plum', S(3)); L.put(w & ((X * 2 + Y).astype(int) % 74 < 14), 'glow', S(6))
    k = b & R(134, 150, 162, 178, 14); part(L, k, 'metal', 6); q = R(138, 154, 158, 174, 10); part(L, q, 'glow', 5); L.put(q & (X + Y < 308), 'glow', S(7)); L.put(q & (np.abs(X - 148) < .6), 'glow', S(4)); k = part(L, R(136, 188, 158, 196, 3), 'eye', 5); L.put(k & (Y < 190), 'eye', S(7))   # headlamp, indicator
    for x in (196, 244, 420): L.put(b & (X == x) & (Y > 108) & (Y < 222), 'red', S(2)); L.put(b & (X == x + 1) & (Y > 108) & (Y < 222), 'red', S(6))
    # the door: warm inside, three steps up to the gangway
    L.put(R(258, -60, 408, 300, 8) & (Y < 236), 'metal', S(4)); L.put(R(259, -60, 407, 300, 8) & ~R(261, -60, 408, 300, 8) & (Y < 236), 'metal', S(7)); d = (X >= 263) & (X < 403) & (Y < 236); L.put(d, 'paper', np.clip(.70 - .0018 * np.abs(X - 334) + .02 * g, 0, 1)); L.put(d & (Y > 92), 'red', np.clip(.50 + .03 * g, 0, 1)); L.put(d & (np.abs(Y - 92) < 2), 'metal', S(6))
    w = R(292, -50, 376, 60, 8) & d; L.put(R(292, -50, 376, 60, 8, 3) & d, 'metal', S(5)); L.put(w, 'glow', S(4)); L.put(w & (Y > 38 + 6 * blobs(L.m.shape, 144, 8, 2)), 'plum', S(4)); q = part(L, shape(L, [(304, 172), (304, 96), (312, 84), (352, 84), (360, 96), (360, 172)]), 'plum', 5); tone(L, q & (X > 350), 6); step(L, q & (X.astype(int) % 14 == 4), -1)   # far window, the seat behind the driver
    for i, (x0, x1, y) in enumerate(((272, 394, 172), (268, 398, 200), (258, 408, 228))):   # treads: worn wood with a metal edge
        q = L.rect(x0, y - 9, x1 - x0, 9); part(L, q, 'wood2', 4 + (i > 0)); step(L, q & (X.astype(int) % 6 < 2), -1); q = L.rect(x0, y, x1 - x0, 4); part(L, q, 'metal', 6); L.put(L.rect(x0, y, x1 - x0, 1), 'metal', S(7)); L.put(L.rect(x0, y + 4, x1 - x0, 16 if i < 2 else 10) & (Y < 240), 'red', np.clip(.30 + .03 * g, 0, 1))
    k = part(L, L.rect(382, -PAD, 5, 196), 'metal', 6); tone(L, k & (X == 383), 7); tone(L, k & (X > 385), 4)
    for sd in (-1, 1):   # leaves folded against both sides
        for j in (0, 1): x = (263 + 11 * j) if sd < 0 else (392 - 11 * j); k = part(L, L.rect(x, -PAD, 11, 246), 'red', 5 - j); q = part(L, L.rect(x + 3, -PAD, 5, 156), 'glow', 4 - j); L.put(q & ((X * 2 + Y).astype(int) % 70 < 12), 'glow', S(6))
    L.text(428, 130, '13', 'glow', S(5), 32); return L
def leaf_fall(img, t):   # a few yellow leaves sail past the bus
    img = img.copy()
    for i in range(7): q = (t * (13 + 2 * (i % 3)) + 53 * i) % 300 - 20; x = int((71 * i + 18 * np.sin(q * .05 + i) + 9 * t) % 520) - 20; y = int(q); w = 2 + (int(t * 5 + i) % 3 > 0); img[max(0, y):max(0, y + 2), max(0, x):max(0, x + w)] = ((236, 158, 52), (206, 104, 44), (250, 200, 84))[i % 3]
    return img
def c3_elsie(t, T, c):   # outside, evening: she waits at the open door with the big suitcase, lifts it with both arms, and at the end one boot goes on the first step
    case, big, name = c.word(13, 18) - .2, c.word(13, 21) - .15, c.word(13, 27); go = min(max(name + .9, T - 1.7), T - 1.15); f = t / T; dr = round(8 * (f - .5)); wind = 1.5 * np.sin(t * 2.1) + .8 * np.sin(t * 3.7 + 1)
    up = float(ease((t - big) / .75)); dip = round(4 * np.sin(np.pi * np.clip((t - big + .25) / .7, 0, 1))); leg = round(4 * float(ease((t - go) / .5))); lean = round(9 * float(ease((t - go) / .6))); b = br(t, 1.6)
    look = (3, -2) if t < c.word(13, 8) or c.word(13, 11) < t < c.word(13, 13) else (0, 0) if t < c.word(13, 11) else (-3, 0) if t < case else (-2, 3) if t < big + .3 else (0, 0) if t < name + .5 else (3, -1); lid = 'happy' if name + .15 < t < name + .85 else blink(t, 3.3, 1.); tg = int(np.clip(round(wind + swing_(t, big + .3, 3) + swing_(t, go + .3, 2)), -3, 3))
    img = compose([(lay(evening, 0), -262 + dr // 3, 0, 1), (lay(evening, 1), -300 + dr // 2, 0, 1), (lay(evening, 2), -190 + dr, 0, 1)]); img = bloom(img, 68 + dr // 3, 118, 80, (255, 214, 130), .5)
    fl = 1 + .02 * np.sin(t * 5); li = (.90 + .16 * np.clip(1 - np.hypot(XX - 334, YY - 90) / 150, 0, 1) * fl).astype(np.float32); img = onto(img, [(lay(bus_flank), dr, 0, li)]); img = bloom(img, 334 + dr, 60, 90, (255, 206, 120), .22 * fl)
    img[250:262, 170 + dr:262 + dr] = (img[250:262, 170 + dr:262 + dr] * (1 - .45 * np.clip(1 - np.hypot((XX - 212 - dr) / 44, (YY - 257) / 6), 0, 1)[250:262, 170 + dr:262 + dr, None])).astype(np.uint8)
    dx = dr - 24 + lean; cx = dr - 58 + round(34 * up) + round(lean * up); cy = -5 - round(23 * up); X = lambda L, x, y: (L, x, y, 1)
    img = onto(img, [X(lay(_far, 'fig', leg, dx), 0, -5 + dip), X(lay(_far, 'head', look, lid, dx), 0, -5 + dip + b + (up > .5))] + ([X(lay(_far, 'case', tg, cy, cx), 0, 0)]) + [X(lay(_far, 'hand', sd, dx), 0, -5 + dip) for sd in ((-1, 1) if up > .35 else (-1,))])
    return grade(leaf_fall(img, t), (1.05, 1., .94), (2, 1, 0))
def _mc(sw, cx): return merge((m_case(sw), cx, 0))
def _far(k, *a):   # sprites moved by any distance (compose() alone slides 24 px)
    *q, dx = a; return merge((dict(fig=lambda n: _mstep(n) if n else m_figure('stand'), head=lambda l, d: m_top(0, l, d or 'calm', 'smile'), case=lambda s, y: merge((m_case(s), 0, y)), hand=m_hold)[k](*q), dx, 0))

@cached
def seatside():   # the first seat, from the side of the aisle: big window (x 96-384, y 16-104), purple bench, partition of the driver's cab on the right. The glass is open: the world shows through
    L = Layer(); st = blobs(L.m.shape, 33, 40, 3); g = streaks(L.m.shape, 34, 10, 40, axis=0, keep=.7); d = np.abs(L.xx - 240) / 264; L.put(L.m == 0, 'paper', np.clip(.68 - .16 * d + .02 * g, 0, 1)); L.put(L.yy > 116, 'red', np.clip(.58 - .16 * d + .03 * g, 0, 1)); L.put(np.abs(L.yy - 115) < 3, 'metal', S(6)); L.put(L.yy == 113, 'metal', S(7))
    for x in (40, 88, 392): L.add((L.xx == x) & (L.yy < 113) | (L.xx == x) & (L.yy > 118), -.16)
    L.put(L.yy < 4, 'wood', S(3)); L.put((L.yy >= 4) & (L.yy < 6), 'glow', S(3))
    w = shape(L, [(96, 24), (104, 14), (376, 14), (384, 24), (384, 96), (376, 106), (104, 106), (96, 96)]); o = shape(L, [(90, 20), (100, 8), (380, 8), (390, 20), (390, 100), (380, 112), (100, 112), (90, 100)]); L.put(grow(o) & ~o, 'void', S(2)); L.put(o & ~w, 'metal', S(5)); L.put(o & ~sh(o, 0, 1), 'metal', S(7)); L.put(grow(w) & ~w, 'metal', S(2)); q = L.rect(236, 10, 7, 100); L.put(q & o, 'metal', S(5)); L.put(q & (L.xx == 236) & o, 'metal', S(7)); L.put(q & (L.xx == 242) & o, 'metal', S(3)); hole = w & ~q
    for sd in (-1, 1):   # little tied curtains
        k = shape(L, [(240 + sd * 146, 12), (240 + sd * 112, 12), (240 + sd * 122, 40), (240 + sd * 134, 62), (240 + sd * 130, 104), (240 + sd * 146, 104)]) & o; part(L, k, 'red', 5); hole &= ~grow(k); step(L, k & ((L.xx + sd * (L.yy // 9)).astype(int) % 6 < 2), -2); L.put(k & (np.abs(L.yy - 62) < 3), 'glow', S(4))
    L.m[hole] = 0
    L.put(L.yy > 264, 'wood', np.clip(.44 + .05 * streaks(L.m.shape, 35, 12, 40), 0, 1)); L.put((L.yy > 262) & (L.yy < 266), 'metal', S(4)); L.add(L.ell(240, 270, 30, 3), -.2)
    for x in (152, 328): part(L, L.rect(x - 4, 214, 8, 54), 'metal', 4); tone(L, L.rect(x + 1, 214, 2, 54), 6); part(L, L.rect(x - 9, 266, 18, 4), 'metal', 5)
    k = part(L, shape(L, [(134, 122), (142, 110), (170, 106), (310, 106), (338, 110), (346, 122), (346, 200), (134, 200)]), 'plum', 5); L.s[k] = np.clip(S(5) + np.where((L.xx.astype(int) - 134) % 26 < 2, -.25, np.where((L.xx.astype(int) - 134) % 26 < 5, -.12, np.where((L.xx.astype(int) - 134) % 26 > 18, .12, 0))) - .10 * (L.yy > 180), 0, 1)[k]; tone(L, k & ~sh(k, 0, 2), 7)
    for x in range(147, 340, 26): L.put(L.ell(x + 1, 134, 1.6, 1.6), 'plum', S(2)); L.put(L.ell(x + 1, 160, 1.6, 1.6), 'plum', S(2))
    k = part(L, shape(L, [(126, 204), (132, 196), (240, 194), (348, 196), (354, 204), (354, 216), (346, 222), (134, 222), (126, 216)]), 'plum', 6); tone(L, k & (L.yy < 200), 7); tone(L, k & (L.yy > 212), 4); tone(L, k & (L.yy == 210), 3)
    k = part(L, L.rect(398, 30, 90, 214), 'red', 4); L.rim(k, -1, -1, .14, 0); part(L, L.rect(394, -PAD, 5, 270), 'metal', 6); tone(L, L.rect(394, -PAD, 1, 270), 7); q = part(L, L.rect(412, 44, 80, 66), 'sky', 4); L.put(q & ((L.xx + L.yy).astype(int) % 70 < 14), 'sky', S(6)); return L
def driver_shoulder():   # Mister Marsh at the wheel, seen through the pane of the partition, from behind: cap, collar
    L = Layer(); k = part(L, shape(L, [(430, 112), (436, 98), (452, 92), (474, 92), (490, 100), (500, 112)]), 'jean', 3); tone(L, k & (L.xx < 446), 4); part(L, L.rect(454, 82, 18, 14), 'skin', 4); k = part(L, shape(L, [(448, 72), (450, 60), (464, 54), (478, 58), (481, 72), (476, 86), (454, 86)]), 'wood', 3); tone(L, k & (L.xx < 456), 4)
    k = part(L, shape(L, [(440, 62), (444, 48), (464, 42), (484, 48), (488, 62), (478, 66), (450, 66)]), 'jean', 4); tone(L, k & (L.yy < 50), 5); part(L, L.rect(446, 62, 37, 5), 'jean', 2); L.m[~L.rect(413, 45, 79, 64)] = 0; return L
def c3_count(t, T, c):   # she tells him her mother's rule; a finger goes up at a time, the boots swing clear of the floor
    n = sum(t > c.word(16, k) - .1 for k in (2, 5, 6, 10)); done = c.word(16, 14) - .15; n = 5 if t > done else n; m = c.mouth(16, t); x = int(26 * t); bump = round(.6 * np.sin(t * 7) + .5 * np.sin(t * 4.3))
    img = compose(world(150 + x, 96)); img = bloom(img, 330 - (150 + x) // 40, 72, 44, (255, 214, 130), .3); sw = round(2.4 * np.sin(t * 2.6)); look = (3, -1) if t < c.word(16, 4) or t > done else (3, 1) if t < c.word(16, 8) else (1, -1); hy = round(1.4 * np.sin(np.pi * np.clip((t - done) / .6, 0, 1))) + (m > 1)
    glow_ = .92 + .06 * np.sin(t * 1.3) + .10 * np.clip(np.cos((XX + x * 4) / 95), 0, 1)
    img = onto(img, [(lay(seatside), 0, bump - 6, glow_), (lay(driver_shoulder), 0, bump * 2, .9), (lay(_mc, round(1.5 * np.sin(t * 2.2)), -88), 0, bump + 1, 1), (m_figure('seated', n, sw), 0, bump - 6, 1), (m_top(m, look, blink(t, 3.1, 2.), 'smile' if t > done else 'calm'), 0, bump + hy + br(t) - 7, 1)]); return grade(img, (1.05, 1., .94), (2, 1, 0))

def drip(img, pts, t, col=(190, 212, 220)):   # drops that gather at a point, let go and fall: (x, y, period, offset, length of the fall)
    img = img.copy()
    for x, y, p, o, ln in pts:
        q = ((t + o) % p) / p; yy = y if q < .6 else y + int(((q - .6) / .4) ** 2 * ln)
        if 0 <= yy < H - 2 and 0 <= x < W: img[yy:yy + (1 if q < .3 else 2 if q < .6 else 4), x] = col
    return img
def c4_nod(t, T, c):   # the empty seat; him; and then she nods, because she has been told to be polite
    a, b = c.word(27, 9) + .1, c.off(27) - .5; a = min(max(a, .9), b - 1); n0 = b + .30 * (T - b); q = t - n0; d = round(8 * t / T)
    nod = round(np.interp(q, [0, .35, .8, 1.1, 1.45, 1.9], [0, 5, 0, 0, 3, 0])); look = (5, -1) if t < a else (0, -3) if t < a + .5 else (-3, -2); mood = 'calm' if q > 1.7 else 'quiet'   # the small polite smile comes last, for his sake
    import bus_in as bi   # here, not above: bus_in imports this file
    lid = 'half' if .12 < q < .55 else blink(t, 2.9, .4); fl = bi.flick(t); img = rain(bi.night_stop(t), t + 7, False, .8)
    img = onto(img, [(bi.got(('lf', .16), bi.leaves, .16), 0, 0, .90 * fl), (bi.got('nod_fr', bi.doorway, 'then'), 0, 0, ((.55 + lamp(240, 20, 330, .36)) * fl).astype(np.float32)), (_bust(mood, 0, look, lid, 0, nod), 0, 6 + br(t, 2.), 1)])
    return drip(img, [(196, 80 + nod, 2.3, 0, 150), (292, 100 + nod, 3.1, 1.2, 130), (174, 118 + nod, 2.7, 2., 110)], t)
def c5_case(t, T, c):   # under the bench, first light: neat, dry on top, wet at the corners; one new tag
    d = round(8 * (t / T - .5)); sw = 2.2 * np.sin(t * .9) * (1 - .4 * t / T)
    img = paint([(lay(under), d, 0, .95), (lay(_dewcase), round(d * 1.4), 0, .98), (lay(_newtag, round(sw)), round(d * 1.4), 0, 1), (lay(bench_edge), round(d * 1.8), 0, .95)], 'grey')
    G = round(d * 1.4); r = np.random.default_rng(5)
    for i in range(5):   # drops that run down the leather, one at a time
        q = (t + i * 2.3) % 7.; x = int(r.integers(140, 340)); y0 = 116 + int(r.integers(0, 30)); k = np.clip((q - 1) / 3.2, 0, 1); y = int(y0 + (212 - y0) * (k ** 1.6))
        if 0 < q < 6 and not 186 < x < 296: img[max(y - 5, y0):y, x + G] = (img[max(y - 5, y0):y, x + G] * .5 + np.array((86, 98, 100))).astype(np.uint8); img[y:y + 2, x + G] = (214, 226, 224)
    img = drip(img, [(x + round(d * 1.8), 46, 1.7 + .37 * (i % 4), i * .9, 200) for i, x in enumerate((38, 92, 171, 246, 333, 401, 446))], t, (196, 208, 208))
    for i, x in enumerate((38, 92, 171, 246, 333, 401, 446)):   # rings where they land
        p = 1.7 + .37 * (i % 4); q = ((t + i * .9) % p) / p
        if q < .35: a = int(2 + q * 26); X = x + round(d * 1.8); y = 247; [img.__setitem__((yy, xx), (np.array(img[yy, xx]) * .5 + np.array((92, 102, 104))).astype(np.uint8)) for xx, yy in ((X - a, y), (X + a, y), (X - a + 2, y - 1), (X + a - 2, y - 1), (X - a + 2, y + 1), (X + a - 2, y + 1), (X, y + 2), (X, y - 2)) if 0 <= xx < W and yy < H]
    return img
@cached
def under():   # boards behind the bench, its legs, wet slabs
    L = Layer()
    for j, x in enumerate(range(-24, 504, 44)): plank(L, x, -PAD, 43, 256, 'wood2', .42 + .04 * (j % 3), 400 + j, vert=True); L.put(L.rect(x + 43, -PAD, 1, 256), 'void', S(3))
    L.add(L.yy < 226, np.clip(-.20 + .0011 * L.yy, -.2, 0)); g = streaks(L.m.shape, 45, 8, 34); L.put(L.yy >= 216, 'road', np.clip(.62 + .06 * g + .0016 * (L.yy - 216), 0, 1)); L.put((L.yy >= 216) & (L.yy < 219), 'void', S(3))
    for x in range(-60, 540, 74): L.put(L.line([(x, 216), (x - 18 + (x - 240) * .12, 296)], 1), 'void', S(5))
    b = blobs(L.m.shape, 46, 34, 2); p = (L.yy > 232) & (b + .4 * g > .3); L.put(p, 'sky', np.clip(.62 + .1 * g, 0, 1)); L.put(p & ~sh(p, 0, 1), 'sky', S(3))
    for i, (x, y) in enumerate(((48, 236), (104, 252), (392, 240), (436, 230), (24, 262))): k = L.poly([(x, y), (x + 6, y - 5), (x + 14, y - 4), (x + 19, y + 1), (x + 11, y + 4), (x + 3, y + 4)]); part(L, k, 'wood', 5 + i % 2); step(L, k & L.line([(x + 1, y + 1), (x + 18, y)], 1), -2)   # leaves blown in
    return L
@cached
def bench_edge():   # the seat above: its front board and the dark under it
    L = Layer(); plank(L, -PAD, -PAD, W + 2 * PAD, 32, 'wood', .60, 501); plank(L, -PAD, 8, W + 2 * PAD, 34, 'wood', .66, 502); L.put(L.rect(-PAD, 42, 600, 3), 'void', S(2)); g = blobs(L.m.shape, 47, 12, 2); k = L.rect(-PAD, 8, 600, 2); L.put(k & (g > -.2), 'white', S(6))
    for x in range(0, 480, 9):
        if (x * 7) % 5 < 2: L.put(L.rect(x, 42, 2, 2), 'white', S(5))
    for x in (58, 420): k = part(L, L.rect(x, 45, 20, 186), 'wood', 3); tone(L, k & (L.xx < x + 5), 5); tone(L, k & (L.xx > x + 15), 2); step(L, k & (streaks(L.m.shape, 48, 6, 30, axis=0) > .7), 1); part(L, L.rect(x - 4, 226, 28, 7), 'wood2', 4)
    return L
def _dewcase():   # the case stands on the slabs, beaded with rain; its shadow
    L = Layer(); k = L.ell(240, 236, 128, 8); L.put(k, 'void', S(4)); L = merge(L, (lay(_case_big, False), 0, 4)); r = np.random.default_rng(14); s = lay(_case_big, False).m > 0; s = sh(s, 0, 4)
    big_tag(L, 0, 0, 0) if 0 else [L.put(L.line([(a - 8 + 4 * i, 94), (a, b + 12)], 1), 'paper', S(4)) or big_tag(L, a, b + 14, l) for i, (a, b, l) in enumerate(TAGS) if i]
    for _ in range(95):
        x, y = int(r.integers(132, 348)), int(104 + 128 * r.random() ** 1.7)
        if s[y + PAD, x + PAD] and L.m[y + PAD, x + PAD] in (MATS['wood'], MATS['metal']): n = int(r.random() < .5); L.put(L.rect(x, y, 2 + n, 3 + n), 'wood', S(1)); L.put(L.rect(x, y, 1 + n, 1 + n), 'fog1', S(5)); L.put(L.rect(x, y, 1, 1), 'white', S(7)); L.put(L.rect(x + 1, y + 1 + n, 1 + n, 1), 'fog1', S(7))
    return L
def _newtag(sw):   # white and new, her name in careful capitals
    L = Layer(); P = lambda u, v: (246 + u + (sw + 1) * v / 26, 116 + v); L.put(L.line([(240, 95), P(0, 0)], 1), 'white', S(6)); k = part(L, L.poly([P(-6, -3), P(6, -3), P(17, 6), P(17, 44), P(-17, 44), P(-17, 6)]), 'white', 6); tone(L, k & ~sh(k, 1, 0), 7); tone(L, k & ~sh(k, 0, -2), 5); L.put(L.ell(*P(0, 2), 2.6, 2.6), 'red', S(5)); L.put(L.rect(*[round(q) for q in P(0, 2)], 1, 1), 'void', S(1))
    x, y = P(-14, 10); L.text(round(x), round(y), 'ELSIE', 'sky', S(2), 8); [L.put(L.line([P(-13, v), P(w, v)], 1), 'paper', S(4)) for v, w in ((25, 13), (31, 13), (37, 6))]; return L

# ------------------------------------------------------------------ c5_search: men with lanterns between the trees, eleven days in a few seconds
@cached
def searcher(kind, i):   # a man in the woods, about 78 px tall, walking to the right; i = 0..7 of the step; the lantern hangs from his left hand. x 40, soles y 90
    L = Layer(w=80, h=96); a = 2 * np.pi * i / 8; x = 38; bob = round(-.8 * abs(np.cos(a))); coat = dict(cap=('jean', 3), hat=('coat', 5), hood=('leaf', 3), old=('wood', 2))[kind]
    for sd, n in ((-1, 1), (1, 2)):   # far leg, near leg: hip, knee, foot
        p = a + (sd > 0) * np.pi; fx = x + 11 * np.cos(p); lift_ = max(0, -np.sin(p)) * 6; kx = x + 5.5 * np.cos(p) + 3.5 * max(0, -np.sin(p)) + 1; k = part(L, L.line([(x, 54 + bob), (kx, 70 - lift_ * .4), (fx, 86 - lift_)], 6), 'coat', 3 + n); part(L, L.poly([(fx - 4, 84 - lift_), (fx + 4, 84 - lift_), (fx + 8, 90 - lift_), (fx - 4, 90 - lift_)]), 'wood', n)
    k = part(L, shape(L, [(x - 7, 26 + bob), (x + 5, 25 + bob), (x + 9, 40 + bob), (x + 10, 62 + bob), (x - 10, 62 + bob), (x - 9, 40 + bob)]), *coat); tone(L, k & (L.xx > x + 4), coat[1] + 2); tone(L, k & (L.xx < x - 5), coat[1] - 1); step(L, k & L.line([(x - 1, 32 + bob), (x - 2, 60 + bob)], 1), -1)
    part(L, L.rect(x - 3, 19 + bob, 7, 7), 'skin', 3); k = part(L, L.poly([(x - 6, 6 + bob), (x + 5, 6 + bob), (x + 7, 13 + bob), (x + 5, 20 + bob), (x - 3, 21 + bob), (x - 7, 15 + bob)]), 'skin', 4); tone(L, k & (L.xx > x + 2), 6); tone(L, k & (L.xx < x - 2), 3); L.put(L.rect(x + 4, 12 + bob, 1, 2), 'void', S(2))
    if kind == 'cap': k = part(L, L.poly([(x - 8, 9 + bob), (x - 6, 3 + bob), (x + 4, 2 + bob), (x + 7, 7 + bob), (x + 12, 9 + bob), (x + 11, 11 + bob), (x - 8, 11 + bob)]), 'wood2', 4)
    elif kind == 'hood': k = part(L, L.poly([(x - 9, 24 + bob), (x - 10, 10 + bob), (x - 5, 2 + bob), (x + 4, 2 + bob), (x + 7, 8 + bob), (x + 2, 10 + bob), (x + 1, 24 + bob)]), 'leaf', 4)
    else: k = part(L, L.poly([(x - 7, 8 + bob), (x - 5, 1 + bob), (x + 5, 1 + bob), (x + 6, 8 + bob)]), 'coat' if kind == 'hat' else 'wood', 4); part(L, L.rect(x - 12, 8 + bob, 25, 3), 'coat' if kind == 'hat' else 'wood', 5)
    hx = x + 17 + round(1.4 * np.cos(a)); k = part(L, L.line([(x + 3, 30 + bob), (x + 10, 41 + bob), (hx, 40 + bob)], 5), coat[0], coat[1] + 1); part(L, L.rect(hx - 1, 38 + bob, 4, 4), 'skin', 6); return L
@cached
def lantern():   # hurricane lamp, hangs from (8, 0)
    L = Layer(w=17, h=24); L.put(L.line([(8, 0), (4, 6), (4, 9)], 1) | L.line([(8, 0), (12, 6), (12, 9)], 1), 'metal', S(5)); part(L, L.rect(5, 6, 7, 3), 'metal', 5); k = part(L, L.poly([(5, 9), (11, 9), (13, 14), (11, 18), (5, 18), (3, 14)]), 'glow', 5); k = L.poly([(5, 9), (11, 9), (13, 14), (11, 18), (5, 18), (3, 14)]); L.put(k, 'glow', S(5), .7); L.put(L.poly([(8, 10), (10, 15), (8, 18), (6, 15)]), 'glow', S(7), .95); part(L, L.rect(4, 19, 9, 3), 'metal', 4); return L
MEN = (('hat', -70, 17, 172, 0, 1.), ('cap', 90, 15, 164, .4, .8), ('hood', 250, 18, 176, .2, .9), ('old', 400, 14, 166, .7, .7))   # kind, start x, px a second, ground - 90, phase, light
def c5_search(t, T, c):
    f = t / T; day = np.clip(1.5 * np.cos(2 * np.pi * (f * 2.5 + .02)), -1, 1) * .5 + .5; day = float(ease(day)); d = round(12 * (f - .5)); P = []; pools = np.zeros((H, W), np.float32); hal = []   # grey day, lantern night, day, night, day
    wd = lambda i: lay(St.woods, i); men = blank_()
    for j, (kind, x0, v, y0, ph, li) in enumerate(MEN):
        x = round((x0 + v * t + 60) % (W + 140)) - 100 + 40; st = (x / 44 * 8 + ph * 8); i = int(st) % 8; sw = np.sin(t * 2.6 + j); q = lay(searcher, kind, i); stamp(men, q, x - 38, y0 - 8); bob = round(-.8 * abs(np.cos(2 * np.pi * i / 8)))
        lx, ly = x + 18 + round(1.4 * np.cos(2 * np.pi * i / 8)), y0 - 8 + 42 + bob; stamp(men, lay(lantern), lx - 8 + round(sw), ly); hal.append((lx + round(sw), ly + 14, .8 + .2 * li)); pools += lamp(lx, ly + 14, 118, .85, 1, .9)
    fl = 1 + .05 * np.sin(t * 7) + .03 * np.sin(t * 17); pools = np.clip(pools, 0, 1.1) * fl; night = lambda amb, k: amb + pools * k; out = []
    parts = lambda n: [(lay(St.sky, 'cloud'), d // 6, 0, .9 if n else 1), (wd(0), d // 3, 0, .85 + pools * .3 if n else 1.), (wd(1), d // 2, 0, .75 + pools * .7 if n else 1.), (men, d, 0, .30 + pools * .8 if n else .74), (wd_front(), round(d * 1.6), 0, .5 + pools * .75 if n else .95)]
    tree = (sh(wd_front().m, round(d * 1.6), 0)[PAD:PAD + H, PAD:PAD + W] > 0)[..., None]
    if day < 1: a = a0 = compose(parts(1)); [a := bloom(a, x, y, 40, (255, 190, 96), .5 * fl * g) for x, y, g in hal]; out.append(np.where(tree, a0, a))
    if day > 0: b = paint(parts(0), 'grey'); b = grade(b, (1.05, 1.05, 1.03)); b0 = b; [b := bloom(b, x, y, 16, (255, 214, 150), .35) for x, y, g in hal]; out.append(np.where(tree, b0, b))
    img = out[0] if len(out) == 1 else (out[0] * (1 - day) + out[1] * day).astype(np.uint8); return St.fog(img, t, .55, 90)
def blank_(): return Layer()
def wd_front(): return lay(_front)
@cached
def _front():   # near trunks and the forest floor; the men walk behind the trunks
    L = Layer(); r = np.random.default_rng(71)
    for x, w in ((36, 26), (188, 19), (322, 30), (452, 22)): q = pole_('fog3', 260, w, 700 + x, .40, 1); stamp(L, q, x - w * 1.5, 0)
    L.put(L.yy >= 252, 'grass', .34); foliage(L, [(x, 256 + int(r.integers(-6, 8)), 24, 13) for x in range(-20, 510, 22)], 'grass', 72, base=.36, amp=.30, dens=.7); tufts(L, -PAD, W + PAD, 254, 'grass', 73, 5, 15, .42); return L

# ------------------------------------------------------------------ chapter 7: the people he sat with
@lru_cache(None)
def soldier(nod=0):
    L = Layer(); x = 205; y = 176 + nod; k = part(L, shape(L, [(163, 250), (160, 236), (166, 224), (176, 221), (185, 226), (188, 240), (186, 250)]), 'leaf', 4); tone(L, k & (L.xx > 179), 5); tone(L, k & (L.xx < 166), 3); part(L, L.line([(168, 225), (182, 225)], 2), 'paper', 5); L.put(L.line([(173, 229), (175, 246)], 1), 'leaf', S(2))   # kit bag
    sitter(L, x, 0, 'paper', 'paper', 2, boots=('wood', 3)); L.put(L.rect(x - 14, 203, 29, 4) & (L.m == MATS['paper']), 'wood', S(4)); L.put(L.rect(x - 2, 203, 4, 4), 'glow', S(4))
    for a in (182, 190, 198): L.put(L.rect(x, a, 2, 2), 'glow', S(4))
    for sd in (-1, 1): q = part(L, L.rect(x + sd * 8 - 3, 185, 6, 5), 'paper', 4); L.put(q & (L.yy == 187), 'paper', S(1)); part(L, L.poly([(x + sd * 1, 178), (x + sd * 8, 173), (x + sd * 10, 178), (x + sd * 3, 184)]), 'paper', 4)
    L.put(L.rect(x + 6, 181, 3, 2), 'red', S(5)); L.put(L.rect(x + 9, 181, 2, 2), 'glow', S(5))
    face_s(L, x, y, 6, 1, 1, 'shut' if nod else 'open', 0, 'wood', ('sky', 3))
    for sd in (-1, 1): L.put(L.poly([(x + sd * 7, y - 20), (x + sd * 10, y - 20), (x + sd * 10, y - 11), (x + sd * 8, y - 11)]), 'wood', S(3))
    k = part(L, L.poly([(x - 11, y - 18), (x - 10, y - 25), (x + 3, y - 30), (x + 12, y - 25), (x + 11, y - 18)]), 'paper', 3); tone(L, k & (L.xx > x + 3), 4); L.put(L.line([(x - 10, y - 20), (x + 10, y - 20)], 1), 'paper', S(1)); L.put(L.rect(x + 5, y - 25, 2, 3), 'glow', S(5)); return ink(L)
@lru_cache(None)
def nurse(sip=0):
    L = Layer(); x = 205; y = 175; sitter(L, x, 0, 'white', 'white', 3, hands=False, boots=('coat', 4))
    k = part(L, L.poly([(x - 14, 208), (x + 14, 208), (x + 17, 222), (x + 14, 229), (x - 14, 229), (x - 17, 222)]), 'white', 5); tone(L, k & (L.xx > x + 4), 6); [step(L, k & L.line([(x + a, 212), (x + a * 1.2, 228)], 1), -1) for a in (-8, 0, 8)]
    for sd in (-1, 1):   # blue cape with a red lining
        k = part(L, L.poly([(x + sd * 3, 173), (x + sd * 12, 177), (x + sd * 18, 194), (x + sd * 20, 216), (x + sd * 11, 217), (x + sd * 8, 196)]), 'jean', 4 if sd > 0 else 2); tone(L, k & ~sh(k, -1, 1), 5 if sd > 0 else 3); L.put(L.line([(x + sd * 4, 178), (x + sd * 8, 196), (x + sd * 11, 216)], 1), 'red', S(5 if sd > 0 else 4))
    L.put(L.line([(x - 6, 178), (x + 6, 190)], 1) | L.line([(x + 6, 178), (x - 6, 190)], 1), 'red', S(4)); L.put(L.rect(x + 5, 193, 2, 5), 'metal', S(6))
    yc = 196 - 13 * sip; k = part(L, L.poly([(x - 6, yc + 3), (x + 6, yc + 3), (x + 9, yc + 10), (x - 9, yc + 10)]), 'skin', 6); tone(L, k & (L.xx < x), 5); part(L, L.poly([(x - 4, yc - 3), (x + 4, yc - 3), (x + 3, yc + 6), (x - 3, yc + 6)]), 'red', 5); L.put(L.rect(x - 4, yc - 3, 9, 1), 'white', S(6))   # the cup of her flask
    for sd in (-1, 1): k = part(L, L.poly([(x + sd * 8, yc + 2), (x + sd * 14, yc + 8), (x + sd * 11, yc + 14), (x + sd * 6, yc + 10)]), 'white', 5 + (sd > 0))
    face_s(L, x, y, 6, 1, 1, 'shut' if sip else 'open', 1, 'wood', ('leaf', 3))
    for sd in (-1, 1): k = part(L, L.poly([(x + sd * 6, y - 21), (x + sd * 11, y - 17), (x + sd * 12, y - 7), (x + sd * 8, y - 7), (x + sd * 9, y - 14)]), 'wood', 4 + (sd > 0)); tone(L, k & ~sh(k, -1, 0), 6)
    L.put(L.poly([(x - 9, y - 21), (x + 9, y - 21), (x + 8, y - 16), (x - 1, y - 18), (x - 8, y - 15)]), 'wood', S(5)); k = part(L, L.poly([(x - 10, y - 19), (x - 12, y - 28), (x, y - 30), (x + 12, y - 28), (x + 10, y - 19), (x, y - 22)]), 'white', 6); tone(L, k & (L.xx > x + 2), 7); tone(L, k & (L.xx < x - 7), 5); return ink(L)
@lru_cache(None)
def guitar_case():   # leaning against the bench: its owner is getting his money out for the bus
    L = Layer(); k = part(L, shape(L, [(192, 250), (183, 240), (184, 226), (191, 217), (188, 207), (192, 197), (198, 193), (200, 172), (199, 163), (204, 159), (210, 160), (212, 164), (209, 173), (208, 194), (214, 199), (216, 209), (212, 219), (218, 229), (217, 243), (208, 250)]), 'coat', 5); tone(L, k & (L.xx > 206), 6); tone(L, k & (L.xx < 190), 4); step(L, k & lock(L, [(200, 196), (201, 220), (200, 244)], 4, 0), 1); L.put(k & (grow(grow(~k))) & ~grow(~k), 'coat', S(3))
    for x, y in ((184, 232), (215, 233), (190, 208), (213, 207)): part(L, L.rect(x, y, 3, 4), 'metal', 6)
    L.put(L.line([(203, 212), (203, 208), (207, 208), (207, 212)], 2), 'wood', S(3)); part(L, L.ell(196, 234, 5, 5), 'red', 5); L.put(L.ell(196, 234, 2, 2), 'glow', S(4)); part(L, L.poly([(202, 224), (212, 221), (213, 228), (203, 230)]), 'glow', 3); part(L, L.rect(203, 238, 8, 6), 'sky', 6); return ink(L)
def c7_people(t, T, c):   # three nights out of ten thousand: somebody waits, he waits with them, a light comes up the road
    a, b = c.word(48, 10) - .4, c.off(48) - 3.1; a, b = np.clip(a, T * .28, T * .42), np.clip(b, T * .60, T * .74); him = (To.seated('still', 'long'), 0, 0); pu = lambda u: -.3 + .6 * u
    def one(j):
        t0, t1 = ((0, a), (a, b), (b, T))[j]; u = t - t0; L_ = t1 - t0; go = ease((u - L_ + 1.5) / 1.2) * (j < 2); ex = (.34 * go * np.clip((330 - XX) / 330, 0, 1) * (YY > 96)).astype(np.float32); p = pu(t / T)
        if j == 0:   # first the empty place, then he is there
            A = lambda *who: scene(t, parts=[him, *who], weather='snow', snow=True, push=p, extra=ex); k = ease((t - .5) / .8); q = (soldier(1 if 1.7 < u < 2.7 else 0), 0, 0)
            return A() if k <= 0 else A(q) if k >= 1 else dissolve(A(), A(q), k)
        if j == 1: s = 1 if .9 < u % 3.4 < 1.8 else 0; im = scene(t, parts=[him, (nurse(s), 0, 0)], weather='fog', push=p, extra=ex); return im if s else steam(im, t, 205 + St.shift(p), 190)
        return scene(t, parts=[him, (guitar_case(), 0, 0)], light='summer', push=p)
    for j, k in ((0, a), (1, b)):
        if t < k - .45: return one(j)
        if t < k + .45: return dissolve(one(j), one(j + 1), ease((t - k + .45) / .9))
    return one(2)
def steam(img, t, x, y, a=.5):   # a thread of warm air
    img = img.copy()
    for i in range(16): q = (i / 16 + t * .35) % 1; X, Y = int(x + 3 * np.sin(q * 7 + t * 1.4)), int(y - 20 * q); img[Y, X:X + 2] = (img[Y, X:X + 2] * (1 - a * (1 - q)) + np.array((214, 222, 214)) * a * (1 - q)).astype(np.uint8)
    return img
def wave_hand():   # her gloved hand at the glass, x 240, wrist y 210
    L = Layer(); k = part(L, lock(L, [(238, 262), (240, 232), (240, 208)], 17, .9, 1), 'leaf', 4); tone(L, k & (L.xx > 243), 5); part(L, L.poly([(230, 206), (250, 206), (251, 213), (229, 213)]), 'paper', 5)
    for i, (a, b) in enumerate(((-10, 176), (-4, 171), (3, 171), (9, 176))): q = part(L, lock(L, [(240 + a * .8, 196), (240 + a, 186), (240 + a * 1.15, b)], 7, .8, .95), 'red', 5); tone(L, q & (L.xx < 240 + a), 4)
    part(L, lock(L, [(248, 202), (256, 194), (259, 187)], 7, .8, .95), 'red', 5); k = part(L, shape(L, [(231, 206), (229, 192), (234, 186), (246, 186), (251, 193), (249, 206)]), 'red', 5); tone(L, k & (L.xx < 235), 4); return L
BW = 1700   # the bus ends at 1100; the empty rest lets it leave the picture
@cached
def bus_wall():   # the side of the bus passing a yard away: windows 196 wide every 224 px, the first at x 196; the tail at 1100
    L = Layer(w=BW); st = blobs(L.m.shape, 91, 40, 3); g = streaks(L.m.shape, 92, 20, 90); k = (L.xx < 1100) & (L.yy > 8); L.put(k, 'paper', np.clip(.52 + .02 * st, 0, 1)); L.put(k & (L.yy > 212), 'red', np.clip(.50 + .02 * g, 0, 1)); L.put(k & (np.abs(L.yy - 211) < 4), 'metal', S(5)); L.put(k & (L.yy == 208), 'metal', S(7)); L.put(k & (L.yy == 215), 'red', S(2)); L.put(k & (L.yy > 230) & (L.yy < 234), 'red', S(6)); L.put((L.xx < 1100) & (L.yy <= 8), 'red', S(3)); L.put((L.xx < 1100) & (np.abs(L.yy - 9) < 2), 'metal', S(6)); hole = np.zeros(L.m.shape, bool)
    for i in range(-1, 4):
        x = 196 + 224 * i; L.put(k & (L.xx == x - 14) & (L.yy < 206), 'paper', S(2)); L.put(k & (L.xx == x - 14) & (L.yy > 216), 'red', S(2)); L.put(k & (L.xx == x - 13) & (L.yy > 216), 'red', S(5)); R = lambda a: np.hypot(np.maximum(0, np.abs(L.xx - x - 98) - 86), np.maximum(0, np.abs(L.yy - 114) - 72)) <= 12 + a   # rounded corners
        L.put(R(8), 'void', S(2)); L.put(R(7), 'metal', S(4)); L.put(R(7) & ~sh(R(7), 0, 2), 'metal', S(7)); L.put(R(3), 'void', S(3)); hole |= R(0); [L.put(L.ell(x + b, 224, 1.6, 1.6), 'metal', S(6)) for b in (-10, 60, 130)]
    L.put((L.xx >= 1096) & (L.xx < 1100), 'metal', S(5)); part(L, L.rect(1086, 214, 10, 16), 'red', 6); L.put(L.rect(1088, 217, 6, 10), 'red', S(6), .9); L.m[hole] = 0; return L
@cached
def bus_room():   # what the windows show: warm wall, lamps, luggage net, curtains; people who are going home
    L = Layer(w=BW); g = streaks(L.m.shape, 93, 8, 30); k = L.xx < 1096; L.put(k, 'glow', np.clip(.52 - .0010 * np.abs(L.yy - 60) + .02 * g, 0, 1)); L.put(k & (L.yy > 150), 'plum', S(4)); L.put(k & (np.abs(L.yy - 150) < 2), 'metal', S(6)); L.put(k & (L.yy > 40) & (L.yy < 58) & (((L.xx + L.yy).astype(int) % 6 == 0) | ((L.xx - L.yy).astype(int) % 6 == 0)), 'wood', S(3)); L.put(k & (np.abs(L.yy - 59) < 2), 'metal', S(5))
    for i in range(-1, 4):
        x = 196 + 224 * i; L.put(L.ell(x + 98, 34, 12, 6), 'glow', S(7), .95)
        for sd in (0, 1): q = shape(L, [(x + sd * 196, 20), (x + (30 if sd == 0 else 166), 20), (x + (24 if sd == 0 else 172), 70), (x + (10 if sd == 0 else 186), 110), (x + (14 if sd == 0 else 182), 196), (x + sd * 196, 196)]); part(L, q, 'red', 4); step(L, q & ((L.xx.astype(int) + (L.yy // 14).astype(int)) % 8 < 2), -1); L.put(q & (np.abs(L.yy - 112) < 3), 'glow', S(4))
        if i in (1, 2, 3):   # other travellers: a reader, a sleeper, a child-sized cap; backs of heads, warm
            for a, w_, m in ((70, 20, 'wood'), (126, 17, 'coat'))[: 1 + i % 2]: X = x + a; part(L, shape(L, [(X - 34, 200), (X - 26, 160), (X, 150), (X + 26, 160), (X + 34, 200)]), 'jean' if i % 2 else 'leaf', 3); q = part(L, L.ell(X, 128, w_, w_ + 5), m, 3); tone(L, q & (L.yy < 116), 4); part(L, L.rect(X - w_ - 5, 116, 2 * w_ + 10, 4), m, 4) if i % 2 else 0
    return L
@lru_cache(None)
def bus_view(st, wave):   # the whole passing side with her in its first window
    L = lay(bus_room).copy(); a = woman_bust(*st); dx, dy = 54, 6; q = Layer(w=BW); stamp(q, a, dx, dy); wave is None or stamp(q, merge((lay(wave_hand), 60 + wave, 0)), dx, -16); k = (q.m > 0) & (q.xx > 190) & (q.xx < 398); L.m[k], L.s[k], L.e[k] = q.m[k], q.s[k], q.e[k]
    return stamp(L, lay(bus_wall), 0, 0)
def f_back_():   # he stands with his back to us, close, at the left: collar, long shoulders, hair
    L = Layer(); g = streaks(L.m.shape, 95, 3, 10, axis=0, keep=.5); k = part(L, shape(L, [(-30, 300), (-28, 214), (0, 188), (40, 172), (86, 170), (122, 184), (146, 210), (158, 300)]), 'coat', 4); tone(L, k & (L.xx > 104), 5); step(L, k & (g > .7), 1); tone(L, k & ~sh(k, -3, 2) & (L.xx > 80), 7); step(L, k & lock(L, [(66, 190), (64, 230), (66, 290)], 5, .5), -2)
    k = part(L, L.poly([(46, 150), (86, 150), (88, 182), (44, 182)]), 'pale', 3); tone(L, k & (L.xx > 74), 5); k = part(L, shape(L, [(38, 84), (30, 110), (34, 138), (46, 154), (84, 154), (96, 138), (100, 110), (92, 84), (66, 74)]), 'coat', 4); [tone(L, k & lock(L, [(66 + a * .5, 80), (66 + a, 112), (66 + a * .8, 152)], 4, .4), 3 if a < 10 else 6) for a in (-28, -16, -4, 8, 20, 28)]; tone(L, k & ~sh(k, -2, 0) & (L.xx > 80), 7)
    e = part(L, shape(L, [(97, 112), (105, 110), (106, 124), (100, 132), (96, 130)]), 'pale', 5); k = part(L, shape(L, [(36, 172), (60, 164), (92, 165), (108, 176), (104, 194), (66, 188), (34, 192)]), 'coat', 5); tone(L, k & ~sh(k, 0, 2), 7); return L
def f_hat_():   # the wide hat from behind, red band, and the long hand that lifts it
    L = Layer(); g = streaks(L.m.shape, 96, 4, 12); k = part(L, shape(L, [(28, 84), (30, 54), (38, 34), (58, 30), (68, 35), (82, 29), (98, 38), (104, 58), (106, 84)]), 'coat', 5); tone(L, k & (L.xx > 80), 6); tone(L, k & (L.xx < 42), 4); step(L, k & lock(L, [(64, 34), (68, 48), (66, 62)], 8, 0), -1); k = part(L, shape(L, [(27, 72), (66, 78), (106, 72), (107, 86), (66, 92), (27, 86)]), 'red', 4); tone(L, k & (L.xx > 84), 5)
    k = part(L, shape(L, [(-22, 88), (16, 82), (66, 86), (116, 82), (156, 86), (142, 98), (104, 104), (66, 106), (28, 104), (-6, 100)]), 'coat', 6); tone(L, k & (L.yy > 96), 4); tone(L, k & ~sh(k, 0, 1) & (L.xx > 60), 7); return L
def f_arm_():
    L = Layer(); k = _w.tube(L, [(132, 204, 20), (168, 176, 18), (166, 138, 14), (158, 112, 12)], 'coat', 4, 1.6); step(L, k & lock(L, [(150, 190), (164, 176), (172, 160)], 6, 0), -1); part(L, L.poly([(144, 112), (170, 106), (172, 116), (147, 122)]), 'white', 5); k = part(L, shape(L, [(146, 108), (142, 94), (150, 86), (164, 88), (170, 98), (168, 108)]), 'pale', 6)
    for i in range(4): q = part(L, lock(L, [(158 - 3 * i, 92 + 3 * i), (142 - 3 * i, 84 + 4 * i), (122 - 2 * i, 86 + 4 * i)], 6, .6, .95), 'pale', 6 - (i > 1)); step(L, q & (np.abs(L.xx - 142 + 3 * i) < 1.5), -1)
    return L
def c7_bye(t, T, c):   # she smiles at the strange man who waited with her; he lifts his hat; her window slides away
    go = max(T * .5, c.on(49) + .56 * (c.off(49) - c.on(49))); u = max(0, t - go); x = int(26 * u ** 2.15 + 6 * min(u, 1.)); lift_ = round(24 * ease((t - T * .26) / .8) * (1 - ease((t - T * .82) / .8))); bow = round(3 * ease((t - T * .26) / .8) * (1 - ease((t - T * .82) / .8)))
    hi = T * .24 < t < go + 1.6; wave = round(3 * np.sin(t * 6)) if hi and t > T * .33 else 3 if hi and t > T * .3 else None; lid = 'happy' if T * .40 < t < T * .50 else blink(t, 3.2, 1.5); st = ('smile' if t > .7 else 'calm', (0, 1) if t < .7 else (-4, 1), lid, br(t))
    glow_ = float(np.clip((1130 - x - 100) / 300, 0, 1)); bg = paint([(lay(St.sky, 'moon'), 0, 0, .8), (lay(St.woods, 0), 0, 0, .8), (lay(St.woods, 1), 0, 0, .8), (lay(St.woods, 2), 0, 0, .8)])
    img = onto(bg, [(bus_view(st, wave), -x, round(.7 * np.sin(t * 9)) if t < go + 2 else 0, 1)]) if x < 1110 else bg; X = 294 - x
    for i in range(5):
        if -120 < X + 224 * i < 600 and i < 4: img = bloom(img, X + 224 * i, 70, 120, (255, 200, 110), .20)
    warm_ = np.clip(.62 + .30 * glow_ * np.clip((XX - 10) / 120, 0, 1), 0, .97)
    return grade(onto(img, [(lay(f_back_), 0, bow, warm_), (lay(f_hat_), 0, 10 - lift_ + bow, warm_), (lay(f_arm_), 0, 10 - lift_ + bow, warm_)]), (1.02, 1., .97))

# ------------------------------------------------------------------ chapter 8: the boy with the guitar
@lru_cache(None)
def boy_walk(i):   # in from the rain, guitar case on his back, side view to the right; middle x 205, soles y 250; i = 0..7
    L = Layer(); x = 205; a = 2 * np.pi * i / 8; b = round(-1.6 * abs(np.cos(a)))
    k = part(L, shape(L, [(x - 34, 226 + b), (x - 30, 206 + b), (x - 26, 196 + b), (x - 19, 182 + b), (x - 5, 143 + b), (x, 138 + b), (x + 5, 143 + b), (x - 8, 186 + b), (x - 10, 200 + b), (x - 12, 216 + b), (x - 20, 230 + b)]), 'coat', 5); tone(L, k & (L.xx > x - 14), 6); tone(L, k & (L.xx < x - 26), 4)
    for sd in (-1, 1):
        p = a + (sd > 0) * np.pi; fx = x + 14 * np.cos(p); up = max(0, -np.sin(p)) * 8; kx = x + 7 * np.cos(p) + 5 * max(0, -np.sin(p)) + 2; n = 3 + (sd > 0); k = part(L, L.poly([(x - 6, 206 + b), (x + 7, 206 + b), (kx + 5, 226 - up * .5), (kx - 5, 227 - up * .5)]) | L.poly([(kx - 5, 224 - up * .5), (kx + 5, 224 - up * .5), (fx + 4, 244 - up), (fx - 4, 244 - up)]), 'jean', n); tone(L, k & (L.xx > kx + 1), n + 1)
        part(L, L.poly([(fx - 5, 243 - up), (fx + 4, 243 - up), (fx + 10, 247 - up), (fx + 10, 250 - up), (fx - 5, 250 - up)]), 'wood', 2 + (sd > 0))
    k = part(L, shape(L, [(x - 10, 180 + b), (x - 2, 173 + b), (x + 8, 176 + b), (x + 11, 192 + b), (x + 10, 212 + b), (x - 11, 212 + b)]), 'jean', 3); tone(L, k & (L.xx > x + 5), 5); step(L, k & (L.yy > 208 + b), -1); L.put(L.line([(x + 7, 177 + b), (x - 7, 196 + b)], 1), 'wood', S(3))
    s = np.sin(a) * 6; k = part(L, lock(L, [(x, 180 + b), (x + 1 + s * .3, 194 + b), (x + 6 + s, 206 + b)], 10, .75, 1), 'jean', 4); tone(L, k & ~sh(k, -1, 0), 5); part(L, L.ell(x + 6 + s, 209 + b, 3, 3.4), 'skin', 5)
    part(L, L.rect(x - 3, 166 + b, 8, 9), 'skin', 3); f = part(L, L.poly([(x - 7, 150 + b), (x + 7, 150 + b), (x + 9, 157 + b), (x + 12, 161 + b), (x + 9, 164 + b), (x + 8, 169 + b), (x + 3, 172 + b), (x - 5, 169 + b)]), 'skin', 5); tone(L, f & (L.xx < x + 1), 4); bmp(L, x + 5, 157 + b, ('KKK', '.WD', '.WD'), GREY); L.put(L.rect(x + 6, 167 + b, 3, 1), 'skin', S(1)); curls_s(L, [(x + u, 175 + v + b, r) for u, v, r in ((-9, -9, 3), (-11, -14, 3.6), (-9, -21, 4), (-3, -26, 4), (4, -27, 4), (9, -23, 3.6), (0, -21, 4), (-5, -16, 4), (6, -20, 2.6))]); return ink(L)
def c8_boy(t, T, c):   # out of the rain and onto the bench, as if it were nothing
    a = T * .30; p = -.3 + .6 * t / T; him = (To.seated('still', 'long'), 0, 0); k = ease((t - a) / .35); x = -152 * (1 - min(1, t / a)); st = int(-x / 5.5) % 8
    A = scene(t, parts=[him, (merge((boy_walk(st), round(x) - 6, 0)), 0, 0)], light='summer', weather='rain', push=p) if k < 1 else None
    if k <= 0: return A
    q = (t - a) / (T - a); pose = 'sit' if q < .45 else 'look' if q < .52 else 'play'; B = scene(t, parts=[him, (lay(guitar_boy, 'sit' if pose == 'look' else pose), 0, 1 if .02 < t - a - .35 < .15 else 0)] + ([(lay(_case_side), 0, 0)] if q < .52 else [(lay(_case_side), 0, 0)]), light='summer', weather='rain', push=p)
    return dissolve(A, B, k) if k < 1 else B
def _case_side(): return merge((guitar_case(), -46, 0))
@lru_cache(None)
def b_two(mood, m, look, lid, hx, hy): return merge((boy_bust(mood, m, look, lid, hx, hy), -78, 8))
def _tob(eyes, lid, hy=0): b, h = To.bust_parts('calm', 'long', 0, eyes, lid); return merge((b, 112, 0), (h, 112, hy))
_tob = lru_cache(64)(_tob)
def face_drops(img, t, x0, w): return drip(img, [(x0 + int(w * u), y, p, o, 90) for u, y, p, o in ((.08, 92, 2.6, .3), (.9, 96, 3.3, 1.4), (.35, 70, 4.1, 2.2))], t)
def c8_boyclose(t, T, c):   # he talks with his whole face; the other one has forgotten how. At "nobody had asked me anything" the old eyes come round to him
    ask, nob = c.word(55, 13), c.word(55, 21); run = t < ask; talk = c.mouth(55, t) if False else (0, 1, 2, 1, 0, 2, 1, 1)[int(t * 7.3) % 8] if .5 < t < ask - .5 or ask + .1 < t < ask + 2.3 else 0
    near = ease((t - nob) / .3); mood = 'smile'; look = (0, 0) if t % 4.6 < 1.3 and run else (5, 0) if t > ask - .3 else (-2, 1) if t % 4.6 > 3.4 else (3, 0); lid = 'happy' if nob + 1.4 < t < nob + 2.6 else blink(t, 3.4, .5); hx, hy = round(1.4 * np.sin(t * 1.7)), round(1.2 * np.sin(t * 2.9)) * (talk > 0)
    img = CLOSE(t, 1., 'rain', -.3 + .6 * t / T, 'summer'); e = (-4 if t > nob + .2 else 0, 0 if t > nob else 1); him = _tob(e, blink(t, 6.1, 2.), 0)
    img = onto(img, [(him, 0, br(t, 1.1), .96), (b_two(mood, talk, look, lid, hx, hy), 0, br(t), 1)]); return grade(face_drops(img, t, 112, 90), (1., 1., 1.))
@lru_cache(None)
def swayed(s, lo=196):   # the Counter at the tree line leans by s pixels at the top, its feet stay; rows from lo down are hidden (bench, undergrowth)
    L = Cw.standing(1).copy(); o = Layer()
    for n in 'mse':
        a, b = getattr(L, n), getattr(o, n)
        for y in range(a.shape[0]): v = (242 - (y - PAD)) / 122; b[y] = sh(a[y:y + 1], 8 + round(s * max(0, v) ** 1.5), 0)[0]
    o.m[o.yy >= lo] = 0; return o
def notes(img, t, x, y):   # moths drawn by the music? no: a few sparks of rain on the strings
    img = img.copy()
    for i in range(5): q = (t * 1.7 + i * .37) % 1; X, Y = int(x + 34 * i + 10 * q), int(y - 15 * i - 12 * q); img[Y, X] = (img[Y, X] * q + np.array((230, 226, 200)) * (1 - q)).astype(np.uint8)
    return img
def c8_play(t, T, c):   # eyes shut, slow notes. At the edge of the trees somebody has come out to listen, and sways with him
    dark = ease((t - c.word(56, 6) + .1) / .35); on = 1 - dark; beat = 1.25; ph = 2 * np.pi * t / beat / 2; st = round(5 * np.sin(2 * np.pi * t / beat)); sway = round(4 * np.sin(ph)); hx, hy = round(2 * np.sin(ph - .4)), round(1 + np.cos(2 * ph)); come = ease((t - T * .10) / (T * .22))
    img = CLOSE(t, max(.02, on), 'rain', -.3 + .6 * t / T, 'summer'); L = swayed(sway if come >= 1 else 0); d = round(12 * (-.3 + .6 * t / T)); img = onto(img, [(L, round(24 * (1 - come)) + d // 2, 0, float(.25 + .62 * come) * (1 - .3 * dark))]) if come > .05 else img
    li = float(1 - .52 * dark); lid = 'shut' if t < c.word(56, 6) + .5 else 'wide'; X = lambda f, *a: (lay(_left, f, *a), 0, br(t), li)
    look = (-4, 0) if t % 5.2 < 3.6 or dark > 0 else (-2, 2); img = onto(img, [(lay(_edge, look, 'low' if dark == 0 and not blink(t, 4.7, 2.2) else blink(t, 4.7, 2.2), round(1.2 * np.sin(ph - .9))), 0, br(t, 1.1), .96 * li)])   # the other one, listening
    img = onto(img, [X('boy', 'smile' if lid == 'shut' else 'calm', 0, (0, 0) if lid == 'shut' else (3, -2), lid, hx, hy), X('g'), X('l', int(t / beat / 2) % 2), X('r', st)]); img = notes(img, t, 164, 232) if dark < .5 else img; return face_drops(img, t, 114, 90)
def _edge(eyes, lid, hy): b, h = To.bust_parts('calm', 'long', 0, eyes, lid); return merge((b, 196, 0), (h, 196, hy))
def _left(f, *a): return merge((dict(boy=boy_bust, g=lambda: lay(g_guitar), l=g_left, r=g_right)[f](*a), -78, 6))
def _still(): return merge((lay(g_guitar), 0, 14), (g_left(0), 0, 14), (g_right(0), 0, 14))   # the guitar at rest in his arms
def c8_ask(t, T, c):   # he has stopped playing; he looks past us, at the trees
    a, b = c.word(58, 3) - .1, c.off(58); m = c.mouth(58, t) if t > a else 0; seen = t > .7; look = (3, 0) if not seen else (round(np.interp(t, [.7, 1.1, b, b + .5], [3, -2, -2, -2])), -1); lid = 'half' if .55 < t < .7 else blink(t, 4.3, 3.1); hy = round(-2 * ease((t - .7) / .5)); gold = .10 + .03 * np.sin(t * 1.3)
    img = CLOSE(t, .55, 'rain', .3 - .6 * t / T, 'summer'); img = onto(img, [(boy_bust('ask' if seen else 'calm', m, look, lid, round(-1 * ease((t - .7) / .5)), hy), 0, 10 + br(t, 3.), 1), (lay(_still), 0, 10 + br(t, 3.), 1)])
    g = np.clip(1 - np.hypot(XX + 40, YY - 190) / 330, 0, 1); g = np.floor(g * 6 + BAYER * .9) / 6 * gold * 2.4; img = np.clip(img + np.array((255, 176, 78)) * g[..., None] * .55, 0, 255).astype(np.uint8); return face_drops(img, t, 196, 90)   # the open bus beside them, waiting
NB = 56
def dawn_at(j): z = .955 ** j; return z, 246 + 54 * z, 128 + 134 * z   # size, middle, tyres on the road for step j: always on its own lane
@lru_cache(None)
def blue_bus(j, wv=0):   # an ordinary blue bus from behind, painted for its distance; in the back window a boy holds up a guitar
    z, cx, gy = dawn_at(j); L = Layer(); X = lambda a: cx + a * z; Y = lambda b: gy - b * z; R = lambda a, b, w, h: L.rect(round(X(a)), round(Y(b)), max(1, round(w * z)), max(1, round(h * z))); big = z > .3; pt = part if big else (lambda L, k, m, n, ink=True: L.put(k, m, S(n)))
    for sd in (-1, 1): pt(L, R(sd * 44 - 11, 17, 22, 17), 'void', 4)
    r = 12 * z; hw, hh = 68 * z, 63 * z; my = gy - 74 * z; k = np.hypot(np.maximum(0, np.abs(L.xx - cx) - hw + r), np.maximum(0, np.abs(L.yy - my) - hh + r)) <= r; part(L, k, 'sky', 5); tone(L, k & (L.xx > X(38)), 6); tone(L, k & (L.xx < X(-46)), 4); L.put(k & (L.yy > Y(66)) & (L.yy < Y(60)), 'white', S(6)); L.put(k & (L.yy < Y(128)), 'white', S(6)); tone(L, k & (L.yy > Y(20)), 3)
    pt(L, R(-54, 122, 108, 46), 'metal', 3); w = R(-50, 118, 100, 38); L.put(w, 'glow', S(3)); L.put(w & (L.yy < Y(106)), 'glow', S(4)); L.put(w & (L.yy > Y(88)), 'plum', S(4))
    if big:   # shoulders, curls, the guitar over his head
        o = Layer(); part(o, o.poly([(X(-14), Y(78)), (X(-11), Y(92)), (X(11), Y(92)), (X(14), Y(78))]), 'jean', 5); part(o, o.ell(X(0), Y(98), 6.5 * z, 7 * z), 'skin', 5); curls_s(o, [(X(a), Y(b), max(1.5, r_ * z)) for a, b, r_ in ((-6.5, 104, 3.4), (6.5, 104, 3.4), (-3, 108, 3.6), (3, 108, 3.6), (0, 106, 3.4))])
        if z > .6: o.put(o.rect(X(-3), Y(98), 1, 2) | o.rect(X(3), Y(98), 1, 2), 'void', S(1)); o.put(o.rect(X(-2), Y(95), max(2, 4 * z), 1), 'red', S(1))
        ty = 112 + wv; part(o, o.line([(X(-24), Y(ty)), (X(16), Y(ty + 1))], max(2, round(4 * z))), 'wood', 3); part(o, o.ell(X(20), Y(ty), 7 * z, 6 * z) | o.ell(X(31), Y(ty), 9 * z, 7.5 * z), 'wood', 6); o.put(o.ell(X(24), Y(ty), 2.4 * z, 2.4 * z), 'wood', S(1))
        for sd in (-1, 1): part(o, o.line([(X(sd * 11), Y(88)), (X(sd * 14), Y(ty - 3))], max(2, round(5 * z))), 'jean', 5)
        q = (o.m > 0) & w & ((L.xx * 7 + L.yy * 13) % 11 < 11 * (z - .3) / .14); L.m[q], L.s[q], L.e[q] = o.m[q], o.s[q], 0
    L.put(w & (np.abs(L.xx - X(0)) < .6), 'metal', S(4)) if z < .3 else None
    for sd in (-1, 1): pt(L, R(sd * 56 - 5, 50, 10, 16), 'red', 6); L.put(R(sd * 56 - 4, 49, 8, 7), 'eye', S(5), .85)
    pt(L, R(-34, 52, 68, 28), 'sky', 4); [L.put(R(-30, 48 - 6 * i, 60, 2), 'sky', S(2)) for i in range(4)] if z > .45 else None; pt(L, R(-62, 22, 124, 7), 'metal', 6); pt(L, R(-15, 34, 30, 9), 'white', 6)
    if z > .75: L.text(round(X(-12)), round(Y(35)), '7 TOWN'[:1] + ' KM', 'wood', S(2), 8) if 0 else L.put(R(-10, 31, 5, 3) | R(-2, 31, 5, 3) | R(6, 31, 5, 3), 'wood', S(2))
    return L
def c8_dawn(t, T, c):   # an ordinary bus takes him home; the guitar goes up in the back window; he stands and watches until there is nothing left to watch
    j = round((NB - 1) * float(np.clip((t - .6) / (T - 1.), 0, 1)) ** 1.15); z, cx, gy = dawn_at(j); wv = 2 * (int(t * 2.2) % 2) if t > .8 else 0; r = .75 + .55 * t / T
    b = bloom(paint([(lay(St.away_woods), 0, 0, 1.12)], 'dawn'), 247, 118, round(150 * r), (255, 206, 146), .62, 7); b = onto(b, [(blue_bus(j, wv), 0, round(.7 * np.sin(t * 8)) if t > .6 and z > .3 else 0, 1.02)])
    for sd in (-1, 1): b = bloom(b, round(cx + sd * 56 * z), round(gy - 45 * z), max(5, round(20 * z)), (255, 70, 40), .55, 4)
    img = onto(b, [(lay(_watch, br(t, 1.1)), 0, 0, 1.02)], 'dawn'); return St.fog(img, t, .5, 130)
def _watch(b): L = merge((To.standing('back', 'long'), -132, 2)); k = L.m > 0; q = k & ~sh(k, -1, 0) & (L.xx < 200); L.put(sh(q, -1, 0) & k & (L.m != MATS['void']), 'wood', S(6)); return L   # dawn on his edge

# ------------------------------------------------------------------ chapter 10 and 11
def c10_girl(t, T, c):   # three seconds: where the thing sits, she sits, in the same pose; the lamp sways, and it is the thing again
    a = max(1.6, c.on(73) - .5); b = a + 3.4; k = ease((t - a) / .55) * (1 - ease((t - b) / .55)); dip = np.exp(-((t - a - .27) / .30) ** 2) + np.exp(-((t - b - .27) / .30) ** 2); p = -.35 + .7 * t / T; on = float(1 - .42 * dip)
    im = lambda parts: scene(t, on=on, parts=parts, push=p); A = lambda: im([(q, 0, 0) for q in Cw.seated(0., 2, 0., False)]); B = lambda: im([(lay(_sit, blink(t - a, 1.7, .5) is not None and .3 < t - a < 3), 1, 0)])
    img = A() if k <= 0 else B() if k >= 1 else dissolve(A(), B(), k)
    if k > 0: img = bloom(img, 284 + St.shift(p), 196, 46, (255, 206, 120), .16 * float(k), 5)
    return img
def _sit(shut):
    L = elsie('seated')
    if shut: k = (L.yy >= 173) & (L.yy <= 176) & (L.m != MATS['wood']) & (((L.xx >= 277) & (L.xx <= 280)) | ((L.xx >= 285) & (L.xx <= 288))); L.put(k, 'skin', S(5)); L.put(k & (L.yy == 175), 'void', S(2))
    return L
@lru_cache(None)
def nc(f, *a): fn = getattr(_n, f); return lift(fn(*a), 222, -80)   # she stands at the right end of the shelter; the newcomer's close-up from Part 2, moved into our picture
def c11_laugh(t, T, c):   # she reads the rule by the light of her phone, and laughs. A real one
    a = max(.5, min(T * .20, c.on(84) - 1.9)); e = a + 2.6; fl = 1 + .02 * np.sin(t * 9); la = float(ease((t - a) / .15) * (1 - .8 * ease((t - e + .9) / .9))) * (t < e); s1, s2 = np.sin(2 * np.pi * 3.4 * (t - a)), np.sin(2 * np.pi * 3.4 * (t - a) - .9)
    by = round(-1.6 * ease((t - a + .35) / .3) * (t < a) + 2.2 * la * s1) + (br(t) if t < a - .4 or t > e else 0); hy = round(1.8 * la * s2) ; hx = round(1.2 * la * np.sin(2 * np.pi * 1.7 * (t - a)))
    if t < a: ey, m, bw = ('open', round(np.interp(t / a, [0, .3, .4, .75, 1], [-6, -3, -6, -4, -5])), -4), 'smirk' if t > a * .6 else 'smile', (3, 0)
    elif t < e: ey, m, bw = ('laugh', 0, 0), 'laugh' if s1 > -.2 and la > .35 else 'grin', (3, 1)
    else: d = t > e + .9; ey, m, bw = ('half' if blink(t, 2.9, 1.) else 'open', -3 if d else -5, 5 if d else -3), 'smile', (1, 0)
    p = -.3 + .6 * t / T; img = CLOSE(t, 1., 'snow', p); d = St.shift(p); img = onto(img, [(lay(_sign), d, 0, float(.98 * fl))]); f = lambda n, *q: (nc(n, *q), hx, hy, 1)
    img = onto(img, [f('c_back'), f('c_head'), f('c_eyes', *ey), f('c_glasses'), f('c_mouth', m), f('c_hair'), f('c_brows', *bw), (nc('c_body'), 0, by, 1), (nc('c_phone'), 0, round(by * .5), 1)])
    return bloom(img, 278, 166 + round(by * .5), 44, (120, 190, 230), .30 + .03 * np.sin(t * 2.3), 4)
def _sign(): return lift(_n.c_board(), -6, -14)

if __name__ == '__main__':   # every sprite and every shot once at the start, the middle and the end
    import time, film
    for p in ('stand', 'wave', 'seated'): assert (elsie(p).m > 0).sum() > 1500
    assert suitcase().m.any() and suitcase_big().m.any() and all((guitar_boy(p).m > 0).sum() > 2500 for p in ('sit', 'play', 'look'))
    for n, m, a, b in film.cut:
        if m == 'people':
            T = (b - a) / FPS; c = film.Ctx(a / FPS); s0 = time.process_time(); [globals()[n](q, T, c) for q in (0, T / 2, T - 1 / FPS)]; s1 = time.process_time(); F = [globals()[n](T * i / 12, T, c) for i in range(12)]; assert all(f.shape == (H, W, 3) and f.dtype == np.uint8 for f in F); print(f'{n:12s} build {s1 - s0:5.1f} s, {(time.process_time() - s1) / 12 * 1000:4.0f} ms a frame')
