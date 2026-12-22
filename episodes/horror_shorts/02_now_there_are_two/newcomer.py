# The Newcomer: she is on her way home from a night shift and afraid of nothing. Copper curls, big round glasses, teal puffer jacket, plum hoodie, phone.
# seated() and standing() are lit from the LEFT (the lamp hangs left of her seat); in shot_laugh the lamp is on the right, as in Wren's close-ups.
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('..', '../cast', '../01_never_wait_alone')]
import numpy as np
from functools import lru_cache
from engine.px import *
from wren import S, crv, grow, shape, part, tone, step, lock, strand, bmp, ink, ease, skin_at, mist, motes, lay, bg_boards, bg_woods

# ------------------------------------------------------------------ small sprites
def curls(L, C, sd=-1):   # a mass of curls: one contour round all of them, then per curl [x, y, r, step] a lit crescent towards the lamp (sd) and a dark one away from it
    U = np.zeros(L.m.shape, bool)
    for x, y, r, _ in C: U |= L.ell(x, y, r, r)
    L.put(grow(U) & ~U, 'void', S(2))
    for x, y, r, n in C:
        k = L.ell(x, y, r, r); L.put(k, 'wood', S(n)); tone(L, k & ~L.ell(x + sd * 1.1, y - 1.1, r, r), max(2, n - 2)); L.put(sh(k, 0, 1) & ~k & U, 'wood', S(2)); tone(L, k & L.ell(x + sd * r * .4, y - r * .45, r * .5, r * .32), min(6, n + 1))
RING = dict(phone=('..OOOO..', '.OSSSSO.', 'OSSSSSSO', 'OKKKKKKO', 'OSKKKKSO', 'OSbbbbSO', '.OBBBBO.', '..OOOO..'),
            look=('..OOOO..', '.OKKKKO.', 'OKWWDLKO', 'OSWDDDSO', 'OSWDDDSO', 'OSWWDWSO', '.OSSSSO.', '..OOOO..'))
BIG = dict(front=('...OOOO...', '.OOSSSSOO.', '.OSKKKKSO.', 'OSKDDLLKSO', 'OSWDDLLWSO', 'OSWDDDDWSO', 'OSWDEEDWSO', '.OSWEEWSO.', '.OOSSSSOO.', '...OOOO...'))
GK = dict(O=('white', 6), S=('skin', 4), K=('void', 2), W=('white', 6), D=('wood', 1), L=('white', 7, .8), E=('wood', 5), B=('sky', 7, .95), b=('sky', 6, .8))
def head(L, x, y, s, pose):   # x middle of the face, y chin; s = 1 seated, 1.3 standing
    tr = 2 if pose == 'look' else 0; dn = 1 if pose == 'phone' else 0; big = s > 1.1; q = lambda pts: L.poly([(x + a * s, y + b * s) for a, b in pts]); fx = x + tr; r = 4.3 * s
    curls(L, [(x + a * s, y + b * s, c * s, n) for a, b, c, n in ((12, -3, 3.6, 3), (-12, -4, 3.8, 4), (14, -9, 4, 3), (-14, -10, 4.2, 4), (13, -16, 4.2, 3), (-12, -17, 4, 4), (9, -21, 4, 3), (-9, -22, 4.2, 4), (4, -25, 3.6, 4), (-3, -24, 4.6, 4), (-15, -5, 2.4, 4), (15, -20, 2.4, 3))])
    k = part(L, q([(-4, -4), (4, -4), (5, 4), (-5, 4)]), 'skin', 2)
    f = part(L, q([(-10, -19), (-10, -8), (-8, -3), (-3 + tr, 0), (3 + tr, 0), (8, -3), (10, -8), (10, -19)]), 'skin', 4)
    tone(L, f & (L.xx < fx - 5 * s) & (L.yy > y - 9 * s), 5); tone(L, f & (L.xx > fx + 6 * s), 3); tone(L, f & (L.yy < y - 15 * s), 3)
    E = BIG['front'] if big else RING[pose]; w = len(E[0]); ey = round(y - (15 if not big else 14) * s) + dn; ex = (fx - w, fx + 1) if not big else (fx - w - 1, fx + 1)
    for i, X in enumerate(ex): bmp(L, X, ey, E, GK)
    L.put(L.rect(fx - 1, ey + 3, 2, 1), 'white', S(5))
    for i, X in enumerate(ex):   # the ring turns away from the lamp
        z = L.rect(X + w // 2 + 1, ey + w // 2, w // 2, w // 2) & (L.m == MATS['white']) & (L.e == 0); L.s[z & ((L.xx >= X + w - 2) | (L.yy >= ey + w - 1))] = S(4)
    ny = ey + w; L.put(L.rect(fx - 1, ny - 1, 2 + big, 1), 'skin', S(3)); my = round(y - 4 * s) + (1 if not big else 0)
    if pose == 'look': L.put(L.rect(fx - 1, my, 4, 2), 'red', S(2)); L.put(L.rect(fx - 1, my, 4, 1), 'white', S(6)); L.put(L.rect(fx - 2, my - 1, 1, 2) | L.rect(fx + 3, my - 1, 1, 2), 'skin', S(1))   # delighted
    else: n = 2 + big; L.put(L.rect(fx - n, my + 1, 2 * n, 1), 'skin', S(1)); L.put(L.rect(fx - n - 1, my, 1, 1) | L.rect(fx + n, my, 1, 1), 'skin', S(1))   # small smile
    for sd in (-1, 1): L.put(L.rect(fx + sd * 7 * s - 1, my - 1, 2, 1), 'plum', S(6))
    if pose == 'phone': z = f & ~sh(f, 0, -1) & (L.yy > y - 6); L.put(z, 'pale', S(5), .7)   # the screen lights her chin from below
    curls(L, [(x + a * s + tr * .5, y + b * s, c * s, n) for a, b, c, n in ((9, -18, 3.2, 3), (4, -21, 3.6, 4), (-8, -18, 3.4, 4), (-3, -20, 3.2, 4), (1, -18, 2.4, 4), (-6, -23, 3, 4))])
def puffer(L, k, x, n0, y0, dy, bow=1.):   # quilting: soft baffles, each lit on top and dark at the stitch line
    v = ((L.yy - y0 + bow * ((L.xx - x) / 10) ** 2) % dy) / dy; s = np.where(v < .16, -2, np.where(v < .45, 1, np.where(v > .8, -1, 0))); L.s[k] = S(np.clip(n0 + s, 1, 5))[k]; p = k & (v >= .16) & (v < .4) & ((L.xx.astype(int) + 3 * ((L.yy - y0) // dy).astype(int)) % 5 == 0); step(L, p, -1)   # puckers at the stitches
def boot(L, x, y, w, h, d):   # chunky lace-up boot, sole at y; d = which way the toe turns
    k = part(L, L.poly([(x - w * .45, y - h), (x + w * .45, y - h), (x + w * .5 + (d > 0) * 2, y - h * .4), (x + w * .55 + (d > 0) * 2, y), (x - w * .55 - (d < 0) * 2, y), (x - w * .5 - (d < 0) * 2, y - h * .4)]), 'wood2', 3)
    tone(L, k & (L.xx < x), 4); tone(L, k & (L.xx < x - w * .3), 5); L.put(k & (L.yy > y - 3), 'void', S(6)); L.put(k & (L.yy == round(y - 3)), 'paper', S(5))
    for j in range(round(y - h + 2), round(y - 4), 2): L.put(L.rect(x - 1, j, 3, 1), 'paper', S(5))
def tote(L, x, y, w, h, loop=True):   # canvas tote on the ground; (x, y) = top left
    if loop: L.put(L.line(crv([(x + w * .28, y + 2), (x + w * .34, y - 6), (x + w * .66, y - 6), (x + w * .74, y + 2)], False), 1), 'paper', S(4))
    k = part(L, L.poly([(x + 1, y), (x + w - 2, y + 1), (x + w, y + h), (x - 1, y + h)]), 'paper', 5); tone(L, k & (L.xx > x + w * .7), 4); tone(L, k & (L.xx < x + 3), 6); step(L, k & (L.yy < y + 2), -2); step(L, k & (L.yy > y + h - 2), -2)
    step(L, k & L.line([(x + w * .8, y + 3), (x + w * .72, y + h * .5), (x + w * .82, y + h - 2)], 1), -1); c, d = round(x + w * .42), round(y + h * .55); L.put(L.ell(c, d, 2.2, 2.2), 'wood', S(5))   # printed sun
    for a, b in ((0, -4), (0, 4), (-4, 0), (4, 0), (-3, -3), (3, -3), (-3, 3), (3, 3)): L.put(L.rect(c + a, d + b, 1, 1), 'wood', S(5))
@lru_cache(None)
def _seated(pose):
    L = Layer(); x = 178; ph = pose == 'phone'; tote(L, 201, 343, 17, 19)
    for sd in (1, -1):
        kx = x + sd * 8; k = part(L, L.poly([(kx - 4, 334), (kx + 4, 334), (kx + 4, 350), (kx - 4, 350)]), 'coat', 5); tone(L, k & (L.xx > kx), 4); tone(L, k & (L.yy < 341), 3)
        boot(L, kx, 362, 10, 14, sd); k = part(L, L.rect(kx - 5, 346, 10, 3), 'glow', 2); tone(L, k & (L.xx < kx), 3)   # mustard sock cuff
    k = part(L, L.poly([(x - 14, 322), (x + 14, 322), (x + 17, 332), (x + 16, 340), (x + 6, 341), (x, 339), (x - 6, 341), (x - 16, 340), (x - 17, 332)]), 'jean', 3); tone(L, k & (L.xx < x - 2), 4); tone(L, k & (L.yy < 333) & (L.yy > 328), 4); tone(L, k & (L.yy > 337), 2)
    for a in (-11, -5, 4, 10): step(L, k & L.line([(x + a, 330), (x + a * 1.2, 340)], 1), -1)
    k = part(L, L.poly([(x - 13, 296), (x - 7, 291), (x + 7, 291), (x + 13, 296), (x + 16, 312), (x + 16, 326), (x + 4, 328), (x - 4, 328), (x - 16, 326), (x - 16, 312)]), 'metal', 4)
    puffer(L, k, x, np.where(L.xx < x - 5, 4, 3), 293, 7); L.put(L.rect(x, 296, 1, 31), 'void', S(2)); L.put(L.rect(x - 1, 297, 1, 30) & (L.yy % 3 < 2), 'white', S(5))
    k = part(L, L.poly([(x - 12, 289), (x - 7, 288), (x - 3, 293), (x + 3, 293), (x + 7, 288), (x + 12, 289), (x + 9, 298), (x, 303), (x - 9, 298)]), 'plum', 4); tone(L, k & (L.xx < x - 3), 5); tone(L, k & (L.xx > x + 5), 3); L.put(L.rect(x - 3, 297, 1, 7) | L.rect(x + 3, 297, 1, 6), 'white', S(5))   # hoodie
    for sd in (1, -1):   # sleeves come together at the phone, or rest on the lap
        q = [(10, 295), (15, 297), (19, 308), (17, 318), (7, 319), (5, 313), (11, 309)] if ph or sd > 0 else [(10, 295), (15, 297), (19, 310), (17, 322), (7, 327), (5, 321), (11, 314)]
        k = part(L, L.poly([(x + sd * a, b) for a, b in q]), 'metal', 4); puffer(L, k, x + sd * 14, 4 if sd < 0 else 3, 295, 6, .5)
    if ph:
        k = part(L, L.poly([(x - 4, 306), (x + 3, 306), (x + 4, 319), (x - 3, 319)]), 'plum', 2); L.put(k & (L.yy == 306), 'white', S(7), .95); L.put(L.rect(x + 1, 309, 1, 2), 'white', S(6))
        for sd in (-1, 1): h = part(L, L.poly([(x + sd * 3, 312), (x + sd * 7, 311), (x + sd * 8, 317), (x + sd * 4, 319)]), 'skin', 5 if sd < 0 else 4); tone(L, h & (L.yy == 314), 3); L.put(h & (L.yy == 311), 'pale', S(6), .7)
        for a, b in ((-1, 303), (2, 301), (-3, 300)): L.put(L.rect(x + a, b, 1, 1), 'plum', S(6))
    else:
        k = part(L, L.poly([(x + 1, 306), (x + 8, 305), (x + 9, 318), (x + 2, 319)]), 'plum', 2); L.put(k & (L.xx < x + 3), 'white', S(6), .8)
        h = part(L, L.poly([(x + 3, 313), (x + 9, 312), (x + 10, 319), (x + 4, 320)]), 'skin', 4); tone(L, h & (L.yy == 315), 3); h = part(L, L.ell(x - 6, 326, 4, 3), 'skin', 5); step(L, h & (L.xx.astype(int) % 2 == 0) & (L.yy > 325), -1)
    head(L, x, 292, 1, pose); return ink(L)
def seated(pose='phone'): return _seated(pose).copy()   # 'phone' or 'look'
@lru_cache(None)
def _standing():
    L = Layer(); x = 135
    for sd in (1, -1):
        kx = x + sd * 9; k = part(L, L.poly([(kx - 6, 352), (kx + 6, 352), (kx + 5, 380), (kx - 5, 380)]), 'coat', 5); tone(L, k & (L.xx > kx + 1), 4); tone(L, k & (L.yy < 362), 3)
        for y in (366, 372): step(L, k & L.line([(kx - 4, y), (kx + 3, y + 2)], 1), 1)
        boot(L, kx, 399, 15, 23, sd); k = part(L, L.rect(kx - 7, 373, 14, 5), 'glow', 2); tone(L, k & (L.xx < kx - 1), 3); step(L, k & (L.xx.astype(int) % 3 == 0), -1)
    k = part(L, L.poly([(x - 17, 332), (x + 17, 332), (x + 22, 361), (x + 8, 363), (x - 8, 363), (x - 22, 361)]), 'jean', 3); tone(L, k & (L.xx < x - 3), 4); tone(L, k & (L.xx > x + 14), 2); step(L, k & (L.yy > 359), -1)
    for a in (-13, -5, 5, 12): p = L.line([(x + a, 338), (x + a * 1.3, 361)], 1); step(L, k & p, -1); step(L, k & sh(p, -1, 0), 1)   # pleats
    k = part(L, L.poly([(x - 17, 293), (x - 9, 286), (x + 9, 286), (x + 17, 293), (x + 20, 314), (x + 20, 340), (x + 3, 342), (x - 3, 342), (x - 20, 340), (x - 20, 314)]), 'metal', 4)
    puffer(L, k, x, np.where(L.xx < x - 6, 4, 3), 290, 10); L.put(L.rect(x, 294, 1, 48), 'void', S(2)); L.put(L.rect(x - 2, 296, 1, 45) & (L.yy % 4 < 3), 'white', S(5)); L.put(L.rect(x - 1, 306, 2, 4), 'glow', S(3))
    for sd in (-1, 1): L.put(L.line([(x + sd * 8, 325), (x + sd * 14, 333)], 1), 'void', S(4))   # slanted pockets
    k = part(L, L.poly([(x - 17, 283), (x - 10, 280), (x - 4, 288), (x + 4, 288), (x + 10, 280), (x + 17, 283), (x + 12, 296), (x, 303), (x - 12, 296)]), 'plum', 4); tone(L, k & (L.xx < x - 4), 5); tone(L, k & (L.xx > x + 7), 3)
    for a in (-4, 4): L.put(L.rect(x + a, 296, 1, 11), 'white', S(5)); L.put(L.rect(x + a, 306, 1, 2), 'metal', S(6))
    k = part(L, L.poly([(x + 14, 291), (x + 20, 295), (x + 26, 313), (x + 27, 334), (x + 19, 335), (x + 17, 314)]), 'metal', 3); puffer(L, k, x + 22, 3, 291, 9, .5)   # arm on the tote's side
    a = L.line([(154, 364), (157, 346)], 2) | L.line([(169, 364), (160, 346)], 2); part(L, a, 'paper', 4); tote(L, 149, 363, 24, 26, False)
    h = part(L, L.poly([(x + 19, 337), (x + 26, 337), (x + 27, 344), (x + 25, 350), (x + 21, 350), (x + 18, 344)]), 'skin', 4); tone(L, h & (L.xx > x + 23), 3); step(L, h & L.rect(x + 22, 343, 1, 7), -1)
    k = part(L, L.poly([(x - 14, 291), (x - 20, 295), (x - 27, 314), (x - 28, 326), (x - 20, 330), (x - 10, 322), (x - 13, 314), (x - 18, 314)]), 'metal', 4); puffer(L, k, x - 22, 4, 291, 9, .5)   # arm with the phone
    k = part(L, L.poly([(x - 15, 298), (x - 7, 297), (x - 6, 313), (x - 14, 314)]), 'plum', 2); L.put(k & (L.xx > x - 8), 'white', S(6), .85); L.put(L.rect(x - 13, 300, 2, 3), 'white', S(5))
    h = part(L, L.poly([(x - 16, 310), (x - 8, 309), (x - 6, 316), (x - 9, 321), (x - 15, 321)]), 'skin', 4); tone(L, h & (L.xx < x - 12), 5)
    for y in (312, 315, 318): step(L, h & L.rect(x - 12, y, 6, 1), -1)
    head(L, x, 285, 1.3, 'front'); return ink(L)
def standing(): return _standing().copy()

# ------------------------------------------------------------------ the close-up under the rule board: lamp on the right, phone light on the left
C, EY = 114, 196   # middle of the face, eye line; chin at y 262
hn = lambda x: 6 if x > C + 30 else 5 if x > C - 30 else 4   # hair: ramp step across the head
def coil(L, x, y, r, n, a0, turn=1):   # one big loose curl: a dark gap round it, a spiral groove, a broken highlight towards the lamp (upper right)
    k = L.ell(x, y, r, r * .92); L.put(grow(k) & ~k & (L.m > 0), 'wood', S(1)); L.put(k, 'wood', S(n)); tone(L, k & ~L.ell(x + r * .28, y - r * .3, r, r * .95), n - 1); tone(L, k & ~L.ell(x + r * .13, y - r * .15, r, r * .95), n - 2)
    P = [(x + r * q * np.cos(a0 + turn * w), y + r * .92 * q * np.sin(a0 + turn * w)) for w, q in zip(np.linspace(0, 6.9, 22), np.linspace(.92, .12, 22))]; g = L.line(P, 1) & k; hi = sh(g, -1, 1) & k & ~g
    tone(L, g, n - 2); tone(L, hi & (L.xx > x - r * .3) & (L.yy < y + r * .4), n + 1)
    h = L.ell(x + r * .12, y - r * .08, r * .8, r * .74) & ~L.ell(x + r * .04, y + r * .04, r * .66, r * .62) & (L.yy < y - r * .1) & (L.xx > x - r * .1) & ~g; tone(L, h, n + 1); tone(L, h & (L.xx > x + r * .28) & (L.xx < x + r * .6), min(7, n + 2))
def mop(L, Q, seed):   # a mass of coils [(x, y, r)] with one contour round it, painted back to front
    r = np.random.default_rng(seed); U = np.zeros(L.m.shape, bool)
    for x, y, q in Q: U |= L.ell(C + x, y, q, q * .92)
    L.put(grow(U) & ~U, 'void', S(2)); L.put(U, 'wood', S(2))
    for x, y, q in Q: coil(L, C + x, y, q, hn(C + x), r.uniform(0, 6.28), r.choice([-1, 1]))
def spring(L, pts, n):   # a loose hair that escaped
    k = strand(L, pts); L.put(grow(k) & ~k & (L.m == 0), 'void', S(2)); L.put(k, 'wood', S(n))
def c_back():   # curls behind the head
    L = Layer(); mop(L, [(-46, 248, 9), (48, 247, 9), (-55, 238, 11), (55, 236, 11), (-62, 222, 12), (59, 220, 12), (-57, 206, 12), (55, 204, 12), (-66, 194, 12), (61, 192, 12), (-60, 177, 13), (57, 176, 13), (-64, 162, 12), (60, 161, 12), (-54, 146, 13), (55, 146, 13)], 3)
    spring(L, [(C + 70, 206), (C + 74, 212), (C + 70, 217)], 5); spring(L, [(C - 72, 236), (C - 76, 242), (C - 71, 247)], 3)
    k = L.m == MATS['wood']; e = k & (L.xx < C - 50) & (L.yy > 172); L.put(e & ~sh(k, 1, 0) & sh(L.m == MATS['void'], 1, 0), 'fog1', S(6), .7); return L   # the phone's cold light on the near curls
def c_head():
    L = Layer(); c = C
    k = part(L, shape(L, [(c - 21, 240), (c + 22, 240), (c + 27, 288), (c - 26, 288)]), 'skin', 2); tone(L, k & (L.xx > c + 10), 3)
    f = part(L, shape(L, [(c - 50, 150), (c - 53, 182), (c - 51, 210), (c - 43, 233), (c - 28, 251), (c - 11, 260), (c + 1, 262), (c + 13, 260), (c + 30, 251), (c + 44, 233), (c + 52, 210), (c + 54, 182), (c + 50, 150), (c, 126)]), 'skin', 5)
    tone(L, f & shape(L, [(c - 66, 130), (c - 30, 140), (c - 36, 176), (c - 42, 200), (c - 30, 222), (c - 24, 240), (c - 6, 254), (c + 6, 268), (c - 40, 272), (c - 72, 210)]), 4)
    tone(L, f & shape(L, [(c - 66, 150), (c - 48, 160), (c - 48, 206), (c - 38, 232), (c - 22, 250), (c - 2, 260), (c - 30, 274), (c - 76, 220)]), 3)
    tone(L, f & shape(L, [(c - 60, 120), (c + 60, 120), (c + 56, 158), (c + 30, 164), (c + 2, 160), (c - 26, 165), (c - 56, 168)]), 3)   # shadow of the curls
    tone(L, f & shape(L, [(c + 22, 220), (c + 38, 216), (c + 50, 204), (c + 47, 218), (c + 40, 228), (c + 29, 229)]), 6)                    # lit cheek
    tone(L, f & shape(L, [(c - 6, 253), (c + 4, 251), (c + 13, 253), (c + 5, 257), (c - 3, 257)]), 6)
    tone(L, f & L.line(crv([(c + 52, 208), (c + 43, 232), (c + 29, 250), (c + 13, 259)], False), 2), 4)
    for sd in (-1, 1): L.put(shape(L, [(c + sd * 26, 217), (c + sd * 38, 214), (c + sd * 43, 219), (c + sd * 33, 225)]) & f & (((L.xx + L.yy).astype(int) % 2) == 0), 'plum', S(6 if sd > 0 else 5))   # blush
    # broad soft nose with a gold stud
    tone(L, shape(L, [(c - 2, 200), (c - 5, 210), (c - 11, 217), (c - 8, 222), (c, 222), (c - 1, 212)]), 4); tone(L, strand(L, [(c - 11, 219), (c - 6, 222), (c + 1, 221), (c + 7, 222), (c + 11, 219)]), 3)
    for x in (c - 6, c + 4): tone(L, L.rect(x, 220, 4, 2), 1)
    tone(L, L.rect(c + 2, 210, 4, 6) | L.rect(c + 3, 208, 2, 10), 6); tone(L, L.rect(c + 3, 211, 2, 3), 7); L.put(L.rect(c - 11, 216, 2, 2), 'glow', S(5)); tone(L, L.rect(c - 11, 216, 1, 1), 7)
    tone(L, L.rect(c + 30, 238, 2, 2), 2)   # beauty mark
    M = f & ~sh(f, 1, 0) | f & ~sh(f, 1, -1); L.put((M | sh(M, 1, 0)) & (L.xx < c - 14) & (L.yy > 196), 'fog1', S(7), .85); L.put(sh(M, 2, 0) & f & (L.xx < c - 24) & (L.yy > 204) & (L.yy < 246), 'fog1', S(5), .6)   # the phone's cold edge
    return L
@lru_cache(None)
def c_eyes(st='up', dx=0, dy=0):   # 'open', 'half', 'laugh'
    L = Layer()
    for sd in (-1, 1):
        x, y = C + sd * 29, EY; lit = sd > 0; P = lambda u, v: (x + sd * u * 14, y + v); sk = 5 if lit else 4
        if st == 'laugh':   # two happy arches, the cheeks push them up
            k = lock(L, [P(-1, 5), P(-.6, -2), P(0, -5), P(.6, -2), P(1.08, 6)], 5, .5, .5); L.put(k, 'void', S(2)); L.put(strand(L, [P(-.6, -8), P(0, -11), P(.7, -8)]), 'skin', S(sk - 1))
            for u, v, a, b in ((.95, 2, 1.32, 0), (.8, -1, 1.15, -4)): L.put(L.line([P(u, v), P(a, b)], 1), 'void', S(2))
            L.put(strand(L, [P(-.6, 12), P(0, 10), P(.6, 12)]), 'skin', S(sk - 1)); continue
        up, dn = dict(open=(10, 10), half=(3, 9))[st]
        op = shape(L, [P(-1, 4), P(-.72, -up * .5), P(-.2, -up), P(.4, -up * .95), P(.85, -up * .45), P(1.02, 0), P(.66, dn * .8), P(0, dn), P(-.62, dn * .85)])
        L.put(op, 'white', S(6 if lit else 5)); L.put(op & ~sh(op, 0, 3), 'white', S(4 if lit else 3)); L.put(op & (L.xx > x + 6) & (L.yy < y + 5) & sh(op, 0, 3), 'white', S(7 if lit else 6))
        ix, iy = x + dx, y + dy; I = op & L.ell(ix, iy, 8.6, 9.6); L.put(I, 'void', S(2)); J = I & L.ell(ix, iy, 7.3, 8.3); L.put(J, 'leaf', S(4)); L.put(J & L.ell(ix, iy + 3, 6, 5.5), 'leaf', S(5)); L.put(J & L.ell(ix, iy + 5, 5, 3.6), 'leaf', S(6)); L.put(J & L.ell(ix + 1, iy + 6, 3, 1.8), 'leaf', S(7))
        L.put(op & L.ell(ix, iy, 4, 4.8), 'void', S(1)); L.put(I & (L.yy < iy - 6), 'void', S(2)); L.put(op & (L.rect(ix + 2, iy - 6, 4, 4) | L.rect(ix + 1, iy - 5, 6, 2)), 'white', S(7), .85); L.put(op & L.rect(ix - 5, iy + 3, 2, 2), 'fog1', S(7), .9)
        k = (sh(op, 0, -1) | sh(op, 0, -2) | sh(op, sd, -1) | (sh(op, sd, -3) & (sd * (L.xx - x) > -3)) | (sh(op, sd * 2, -2) & (sd * (L.xx - x) > 5))) & ~op & (L.yy < y + 3); L.put(k, 'void', S(2))
        for u, v, a, b in ((.95, -3, 1.3, -6), (.7, -8, 1.0, -12)): L.put(L.line([P(u, v + (10 - up) * .7), P(a, b + (10 - up) * .7)], 1), 'void', S(2))
        L.put(strand(L, [P(-.7, -up - 3), P(0, -up - 5), P(.8, -up - 1)]) & ~k, 'skin', S(sk - 1)); j = sh(op, 0, 1) & ~op & (L.yy > y + 3); L.put(j, 'skin', S(2))
    return L
def c_glasses():   # big round cream frames
    L = Layer()
    for sd in (-1, 1):
        x, y = C + sd * 29, EY + 1; o, i = L.ell(x, y, 25.5, 24.5), L.ell(x, y, 22, 21); k = o & ~i; L.put((L.ell(x, y, 26.6, 25.6) & ~o) | (i & ~L.ell(x, y, 21, 20)), 'void', S(3)); L.put(k, 'white', S(5 if sd > 0 else 4))
        a = np.arctan2(-(L.yy - y), L.xx - x); tone(L, k & (a > .1) & (a < 1.5), 7 if sd > 0 else 6); tone(L, k & (a < -1.2) & (a > -2.6), 4 if sd > 0 else 3); L.put(k & ((a > 2.75) | (a < -2.1)) & (sd < 0), 'fog1', S(7), .85)
        g = i & ~L.ell(x, y, 21, 20); h = L.ell(x, y, 19, 18) & ~L.ell(x, y, 17.4, 16.4); L.put(h & (a > .5) & (a < 1.15), 'white', S(6)); L.put(h & (a < -2.2) & (a > -2.9), 'fog1', S(6), .75)
    k = lock(L, [(C - 5, EY - 2), (C, EY - 5), (C + 5, EY - 2)], 5, .9, .9); part(L, k, 'white', 5); tone(L, k & (L.yy < EY - 4), 7)
    return L
@lru_cache(None)
def c_brows(up=0, soft=0):
    L = Layer()
    for sd in (-1, 1):
        x, y = C + sd * 29, EY - 29 - up; k = lock(L, [(x - sd * 13, y + 3 - soft), (x - sd * 3, y - 2), (x + sd * 8, y - 1), (x + sd * 17, y + 5)], 6, .2, .8); L.put(k, 'wood', S(1)); tone(L, k & ~sh(k, 0, 1), 3)
    return L
@lru_cache(None)
def c_mouth(m):
    L = Layer(); c, y = C, 236
    if m in ('smile', 'smirk'):
        w = 14 if m == 'smile' else 17; e = -3 if m == 'smile' else -5; d = strand(L, [(c - w, y + e), (c - 7, y + 1), (c, y + 2), (c + 7, y + 1), (c + w, y + e - (m == 'smirk'))])
        L.put(shape(L, [(c - w + 3, y - 1), (c - 4, y - 2), (c, y - 1), (c + 4, y - 2), (c + w - 3, y - 1), (c, y + 2)]), 'skin', S(3)); L.put(shape(L, [(c - 11, y + 1), (c, y + 3), (c + 11, y + 1), (c + 5, y + 6), (c - 5, y + 6)]), 'plum', S(5)); L.put(L.rect(c, y + 4, 6, 1), 'plum', S(6)); L.put(d, 'red', S(0))
        for sd in (-1, 1): L.put(L.rect(c + sd * w - 1, y + e - 1 - (sd > 0) * (m == 'smirk'), 2, 2), 'skin', S(2))
        return L
    w, h = (21, 17) if m == 'laugh' else (20, 11); y -= 5
    k = shape(L, [(c - w, y - 4), (c - 9, y), (c, y + 1), (c + 9, y), (c + w, y - 4), (c + w - 3, y + h * .55), (c + 8, y + h), (c - 8, y + h), (c - w + 3, y + h * .55)])
    o = grow(k); L.put((sh(o, 0, 2) | o) & ~k, 'plum', S(5)); L.put(sh(o, 0, 2) & ~o & (L.xx > c), 'plum', S(6)); L.put(o & ~k, 'red', S(0)); L.put(k, 'red', S(1))
    L.put(k & L.ell(c, y + h + 1, 11, h * .42), 'plum', S(5)); L.put(k & L.ell(c + 3, y + h - 1, 5, h * .16), 'plum', S(6))
    q = k & ~sh(k, 0, 6 if m == 'laugh' else 5); q &= L.yy < y + 8; L.put(q, 'white', S(6)); L.put(q & (L.xx < c - 8), 'white', S(5)); L.put(q & (L.xx > c + 2) & (L.xx < c + 12), 'white', S(7)); L.put(q & (np.abs(L.xx - c) < 1), 'red', S(1))   # a gap between the front teeth
    for a in (-13, -7, 7, 13): L.put(q & (L.xx == c + a), 'white', S(4))
    for sd in (-1, 1): L.put(strand(L, [(c + sd * (w + 3), y - 9), (c + sd * (w + 6), y - 3), (c + sd * (w + 5), y + 4)]), 'skin', S(3 if sd < 0 else 4))
    return L
def c_hair():   # curls over the forehead and the crown
    L = Layer(); c = C
    mop(L, [(-44, 134, 12), (45, 134, 12), (-28, 126, 11), (30, 126, 11), (-10, 124, 11), (11, 124, 11), (-52, 151, 12), (53, 150, 12), (-54, 169, 9), (55, 168, 9), (-37, 146, 12), (38, 146, 12), (-20, 139, 12), (21, 139, 12), (1, 137, 11), (-45, 160, 7), (46, 159, 7), (-29, 156, 7), (31, 156, 7), (-10, 151, 10), (12, 150, 8), (-3, 160, 5)], 12)
    spring(L, [(c + 16, 157), (c + 21, 162), (c + 17, 167), (c + 13, 164)], 4)
    return L
def quilt(L, k, n, y0, dy, bend):   # one panel of the puffer jacket: fat baffles, lit on the upper swell, short puckers at the stitches; bend(x) = how the rows run
    q = (L.yy - y0 - bend(L.xx)) / dy; v = q % 1; row = np.floor(q); r = np.random.default_rng(int(y0)); L.s[k] = S(np.clip(n + np.where(v < .05, -3, np.where(v < .13, -1, np.where(v < .5, 0, np.where(v < .8, 0, np.where(v < .93, -1, -2))))), 1, 6))[k]
    b = blobs(L.m.shape, 5, 26, 2); step(L, k & (v > .2) & (v < .42 + .08 * b), 1); step(L, k & (v > .24) & (v < .31) & (b > .1), 1)
    for x in range(-PAD, W + PAD, 9):   # puckers: short creases that start at a stitch line
        for up in (0, 1):
            X = x + r.integers(-3, 4) + (row.astype(int) % 2) * 4; ln = r.uniform(.12, .26); z = (L.xx == X) | (L.xx == X + 1) & (v < ln * .5); step(L, k & z & ((v > .05) & (v < ln + .05) if up else (v > 1 - ln)), -1); step(L, k & (L.xx == X + 1) & (v > .08) & (v < ln) & (up == 1), 1)
def c_body():
    L = Layer(); c = C; k = part(L, shape(L, [(c - 40, 280), (c - 82, 292), (c - 122, 314), (c - 146, 356), (c - 160, 520), (c + 190, 520), (c + 158, 356), (c + 128, 314), (c + 86, 292), (c + 40, 280)]), 'metal', 4)
    arm = shape(L, [(c + 84, 280), (c + 78, 330), (c + 74, 400), (c + 84, 530), (c + 230, 530), (c + 230, 290)]); quilt(L, k & ~arm, 4, 303, 31, lambda x: .0022 * (x - c) ** 2 * -1); quilt(L, k & arm, 5, 318, 31, lambda x: -.32 * (x - c - 110)); step(L, k & (L.xx < c - 46), -1)
    a = L.line([(c + 80, 312), (c + 77, 350), (c + 75, 400), (c + 82, 520)], 2); step(L, k & a, -3)
    k = L.rect(c - 5, 300, 11, 220); L.put(k, 'metal', S(2)); L.put(L.rect(c - 1, 300, 3, 220) & (L.yy % 4 < 3), 'white', S(5)); L.put(L.rect(c - 6, 300, 1, 220) | L.rect(c + 6, 300, 1, 220), 'void', S(2))
    for sd in (-1, 1):   # stand-up collar, open
        k = part(L, shape(L, [(c + sd * 56, 262), (c + sd * 70, 268), (c + sd * 78, 292), (c + sd * 50, 316), (c + sd * 12, 330), (c + sd * 8, 318), (c + sd * 40, 296)]), 'metal', 5 if sd > 0 else 3); step(L, k & lock(L, [(c + sd * 66, 280), (c + sd * 48, 304), (c + sd * 14, 322)], 5, .6), -1); step(L, k & ~sh(k, 0, 2), 1)
    k = part(L, shape(L, [(c - 44, 256), (c - 26, 268), (c, 276), (c + 27, 268), (c + 46, 256), (c + 60, 268), (c + 54, 290), (c + 26, 308), (c, 322), (c - 25, 308), (c - 52, 290), (c - 58, 268)]), 'plum', 4)   # hoodie
    tone(L, k & (L.xx < c - 24), 3); tone(L, k & (L.xx > c + 20), 5); i = shape(L, [(c - 34, 262), (c - 20, 271), (c, 277), (c + 21, 271), (c + 36, 262), (c + 28, 280), (c, 290), (c - 27, 280)]); step(L, k & i, -2)
    for p, w in (([(c - 46, 268), (c - 34, 288), (c - 8, 304)], 6), ([(c + 48, 268), (c + 36, 288), (c + 8, 304)], 6), ([(c - 20, 290), (c - 10, 300), (c, 316)], 4)): step(L, k & lock(L, p, w), -1); step(L, k & sh(lock(L, p, w * .5), 2, 3), 1)
    for sd in (-1, 1): a = strand(L, [(c + sd * 18, 296), (c + sd * 20, 318), (c + sd * 17, 344)]); a |= sh(a, 1, 0); L.put(grow(a) & ~a, 'void', S(2)); L.put(a, 'white', S(5 + (sd > 0))); step(L, a & ((L.yy + L.xx).astype(int) % 4 == 0), -2); L.put(L.rect(c + sd * 17 - 1, 344, 4, 6), 'metal', S(6))
    return L
def c_phone():   # her raised hand; the screen faces her
    L = Layer(); k = part(L, shape(L, [(4, 306), (28, 300), (56, 304), (70, 330), (84, 420), (90, 520), (-20, 520), (-16, 380)]), 'metal', 3); quilt(L, k, 3, 322, 30, lambda x: -.006 * (x - 34) ** 2); k = part(L, shape(L, [(14, 298), (34, 294), (56, 298), (58, 309), (36, 312), (12, 309)]), 'plum', 3); step(L, k & (L.xx.astype(int) % 4 == 0), -1); step(L, k & (L.xx > 46), 1)
    part(L, L.poly([(20, 280), (50, 278), (52, 300), (19, 302)]), 'skin', 3)
    part(L, L.poly([(47, 209), (52, 212), (59, 284), (54, 288)]), 'white', 7); L.put(L.poly([(48, 211), (51, 213), (58, 283), (55, 285)]), 'white', S(7), .97)
    k = part(L, L.poly([(14, 217), (17, 213), (44, 208), (48, 210), (55, 285), (52, 289), (24, 293), (20, 290)]), 'plum', 3); tone(L, k & (L.xx < 20), 2); L.put(k & ~sh(k, -1, 0), 'fog1', S(7), .9); step(L, k & ~sh(k, 0, 1), 1); L.put(L.poly([(20, 219), (32, 217), (34, 236), (22, 238)]), 'void', S(4))
    for x, y in ((25, 223), (28, 231)): L.put(L.ell(x + .5, y + .5, 3, 3), 'metal', S(3)); L.put(L.rect(x, y, 2, 2), 'void', S(1)); L.put(L.rect(x + 1, y - 1, 1, 1), 'white', S(6))
    L.put(L.ell(42, 243, 4, 4), 'glow', S(4))   # sun sticker
    for a in range(0, 360, 45): L.put(L.rect(round(42 + 6 * np.cos(np.radians(a))), round(243 + 6 * np.sin(np.radians(a))), 1, 1), 'glow', S(4))
    k = part(L, shape(L, [(18, 266), (28, 260), (38, 264), (42, 282), (40, 300), (20, 302), (13, 286)]), 'skin', 4); tone(L, k & (L.xx < 20), 3); tone(L, k & L.ell(32, 272, 6, 6), 5)
    for i, (y, n) in enumerate(((258, 5), (267, 5), (276, 4), (285, 4))):   # fingers wrap round to the screen side
        k = part(L, lock(L, [(30, y + 4), (42, y), (54 - i, y - 2), (59 - i, y - 1)], 10, .75, .9), 'skin', n); tone(L, k & ~sh(k, 0, -2), n - 1); tone(L, k & ~sh(k, 0, 1) & (L.xx < 52), n + 1); L.put(k & (L.xx > 56 - i), 'fog1', S(7), .9)
    k = part(L, lock(L, [(18, 284), (12, 268), (12, 252), (16, 243)], 10, .7, .9), 'skin', 4); tone(L, k & ~sh(k, -2, 0), 3); tone(L, k & ~sh(k, 1, 0), 5)
    return L
def c_board():   # the rule, painted at this size: three lines above her head
    from counter import GLYPH
    L = Layer(); r = np.random.default_rng(8); x0, y0, w, h = 45, 37, 138, 78; L.add(L.rect(x0 - 1, y0 + 2, w + 5, h + 5), 0)
    L.put(L.rect(x0 - 2, y0 + 3, w + 4, h + 3), 'void', S(3)); k = L.poly([(x0 + 1, y0), (x0 + w - 2, y0 + 1), (x0 + w, y0 + 4), (x0 + w - 1, y0 + h - 5), (x0 + w - 5, y0 + h), (x0, y0 + h - 1)])
    n, g = blobs(L.m.shape, 12, 26, 3), streaks(L.m.shape, 13, 4, 14, axis=0, keep=.7); L.put(k, 'paper', np.clip(.74 + .05 * n + .03 * g, 0, 1)); ed = np.minimum(np.minimum(L.xx - x0, x0 + w - L.xx), np.minimum(L.yy - y0, y0 + h - L.yy)); L.add(k & (ed < 3), -.1); L.rim(k, 1, -1, .1, -.2)
    P = blobs(L.m.shape, 44, 14, 3) - np.clip(ed, 0, 20) * .06; q = k & (P > .3); red = np.zeros(L.m.shape, bool)
    for word, X, Y in (('NEVER', 60, 43), ('WAIT', 70, 66), ('ALONE', 60, 89)):
        for ch in word:
            ww = {'W': 22, 'I': 4, 'N': 17}.get(ch, 15); dy = int(r.integers(0, 2))
            for st in GLYPH[ch]:
                pts = [(X + a * ww, Y + dy + b * 15) for a, b in st]
                for d in ((0, 0), (1, 0), (0, 1), (1, 1), (2, 1), (2, 0), (1, -1), (2, 2), (1, 2), (0, 2)): red |= L.line([(a + d[0], b + d[1]) for a, b in pts], 1)
            if r.random() < .3: red |= L.rect(X + 1, Y + 17, 1, int(r.integers(3, 6)))
            X += ww + 7
    L.put(red & k, 'red', np.clip(.60 + .05 * n + .06 * g, 0, 1)); L.rim(red & k, 1, -1, .08, -.16); L.add(sh(red, 1, 1) & ~red & k, -.12)
    q &= ~grow(red); L.put(q, 'wood', np.clip(.5 + .1 * n, 0, 1)); L.rim(q, 1, 1, .14, -.2)
    for x, y in ((x0 + 5, y0 + 5), (x0 + w - 6, y0 + 6), (x0 + 5, y0 + h - 7), (x0 + w - 8, y0 + h - 7)): L.add(L.rect(x, y + 2, 1, 9) & k, -.15); z = L.ell(x, y, 2.2, 2.2); L.put(z, 'metal', S(4)); L.rim(z, 1, -1, .25, -.25)
    return L
def bark_hand(t, T):   # long fingers come round the shelter post, one after the other, and tighten
    from counter import limbs, bark, settle
    p = t / T; L = Layer(); it = []; g = [settle(p, .30 + .07 * i, .62 + .07 * i) for i in (1, 0, 2, 3)]; a = min(1, max(0, ease((p - .24) / .3)))
    if p < .24: return L
    z = 60 * (1 - a); it.append(([(226 + z, 186), (250 + z, 200), (310, 236)], (20, 17, 15)))
    for i, y in enumerate((146, 166, 187, 208)):
        o = 30 * (1 - g[i]); n = (3, 0, 2, 7)[i]; it.append(([(228 + z, 184 + i * 5), (215 + z + o * .5, y - 5), (199 + z + o * .8, y - 7), (190 + n * .7 + z + o, y + 6)], (9, 11, 10, 2)))
    k = limbs(L, it); bark(L, k, .5, -1, .95); L.put(k & ~sh(k, 0, 1) & (L.xx < 250), 'fog1', S(3)); return L
def shot_laugh(t, T=3.):   # she reads the rule, a held breath, then she laughs at it; behind her something takes hold of the post
    p = t / T; fl = 1 + .02 * np.sin(t * 9) + .012 * np.sin(t * 23); laugh = ease((p - .38) / .05) * (1 - .55 * ease((p - .62) / .3))
    ph = np.sin(2 * np.pi * 3.6 * (t - .38 * T)) if p > .38 else 0; lag = np.sin(2 * np.pi * 3.6 * (t - .38 * T) - .9) if p > .38 else 0
    by = round(-1.6 * ease((p - .30) / .06) * (1 - ease((p - .38) / .04)) + 2.2 * laugh * ph) + round(.5 + .5 * np.sin(t * 2.4)) * (p < .3); hy = round(-1 * ease((p - .30) / .06) + 1.8 * laugh * lag) ; hx = round(1.2 * laugh * np.sin(2 * np.pi * 1.8 * (t - .38 * T)))
    if p < .38: st = 'half' if .155 < p < .185 or p > .358 else 'open'; e = (st, round(np.interp(p, [0, .05, .13, .19, .26, .3], [-4, -4, 4, -3, 3, 0])), -5 if p < .3 else -2); m = 'smile' if p < .24 else 'smirk'; b = (2 if p < .24 else 4, 0)
    else: e = ('laugh', 0, 0); m = 'laugh' if ph > -.2 and laugh > .3 else 'grin'; b = (3, 1)
    pool = lamp(262, 60, 330, 1.05 * fl); li = .46 + pool * .75; d = 5 * (p - .5); body = fl * np.where(((XX - 170) / 190) ** 2 + ((YY - 230) / 165) ** 2 < 1, 1, .8).astype(np.float32); f = lambda L: (L, hx, hy, fl)
    img = compose([(lay(bg_woods, 11), d * .4, 0, .75), (lay(bg_boards), d, 0, li), (lay(c_board), d, 0, .30 + pool * 1.05), (bark_hand(t, T), d, 0, 1), f(lay(c_back)), f(lay(c_head)), f(c_eyes(*e)), f(lay(c_glasses)), f(c_mouth(m)), f(lay(c_hair)), f(c_brows(*b)), (lay(c_body), 0, by, body), (lay(c_phone), 0, round(by * .5), fl)])
    img = bloom(img, 56, 246 + round(by * .5), 40, (120, 190, 230), .30, 4)
    for b0 in (.42, .58, .76): img = mist(img, C + 34, 236, t - b0 * T, a=.6, skip=skin_at(lay(c_head), hx, hy) | skin_at(lay(c_back), hx, hy) | skin_at(lay(c_body), 0, by))
    return motes(img, t)

if __name__ == '__main__':
    import time
    O = '/tmp/claude-0/s/087405508710/scratchpad/p2/newcomer/'; os.makedirs(O, exist_ok=True); shot_laugh(0., 3.)
    for T in (3., 2.2):
        for t in (0, T / 2, T - 1 / 30): i = shot_laugh(t, T); assert i.shape == (H, W, 3) and i.dtype == np.uint8 and (i == shot_laugh(t, T)).all()
    a = time.time(); fr = [shot_laugh(k * .15, 3.) for k in range(20)]; a = (time.time() - a) / 20; print('ms per frame', round(a * 1000)); assert a < .15, a
    for l in (seated('phone'), seated('look')): y, x = np.nonzero(l.m); print('seated box', x.min() - PAD, y.min() - PAD, x.max() - PAD, y.max() - PAD); assert y.max() - PAD <= 364 and y.min() - PAD >= 258
    save(np.concatenate([fr[2], fr[9], fr[17]], 1), O + 'laugh.png', 3); save(np.concatenate(fr[4:20:2], 1), O + 'strip.png', 1)
