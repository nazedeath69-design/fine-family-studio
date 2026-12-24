# The Passenger and Elsie. late: he stands before it, small, his hat on his chest. two: they wait together; its long hand comes to rest on his.
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
import wide, counter as C, counter_wide as cw, newcomer as nc, passenger as ps, hats as hs
from passenger import part, q as snap, grow, limb, bits
from hats import got, moved, merged, remat, flame, thirteen
from counter import ease, settle, mix, limbs, tf, OLD, FACE
from film_art import art
# ---- when things happen, in shares of T (for the sound)
BOW, SPEAK = (.04, .66), (.41, .90)                  # late: it bends down to him; his lips move
HAND_UP, HAND_ON, LOOK = .30, .62, (.40, .70)        # two: its hand lifts off its knee, rests on his; he looks down at the hands, then up at her

# ---- late
G, ME = 362, 70   # ground; his middle
def head_up(L, x, y, mouth):   # his bare head from the side, tipped back to look up at it; (x, y) = root of the neck
    n = lambda v: (v + .5) / 8; w = np.radians(17); V = lambda a, b: (x + a * np.cos(w) + (b + 8) * np.sin(w), y - 8 - a * np.sin(w) + (b + 8) * np.cos(w)); P = lambda pts: L.poly([V(*p) for p in pts]); R = lambda a, b, c, d: L.rect(*(round(v) for v in V(a, b)), c, d)
    k = L.poly([(x - 7, y + 6), (x - 6, y - 5), (x + 4, y - 7), (x + 6, y + 6)]); part(L, k, 'pale', n(4)); L.put(k & (L.xx > x), 'pale', n(3)); L.put(P([(-3, -5), (5, -5), (5, -1)]), 'pale', n(2))
    f = P([(-8, -8), (-7, -21), (0, -27), (7, -26), (11, -23), (12, -19), (17, -17), (17, -15), (13, -13), (13, -11), (12, -9), (13, -7), (11, -3), (6, -2), (-2, -5)]); part(L, f, 'pale', n(6)); L.put(f & (L.xx < x + 3), 'pale', n(5)); L.put(f & P([(-3, -5), (6, -2), (11, -3), (10, -5), (2, -8), (-3, -9)]), 'pale', n(4)); L.put(f & P([(9, -23), (13, -19), (17, -17), (12, -18), (9, -20)]), 'pale', n(7)); L.put(P([(3, -14), (8, -12), (6, -9), (2, -10)]), 'pale', n(7))
    L.put(R(6, -21, 6, 1) | R(5, -20, 2, 1), 'void', n(2)); L.put(R(7, -19, 4, 3), 'white', n(6)); L.put(R(9, -19, 2, 2), 'leaf', n(6)); L.put(R(10, -19, 1, 1), 'void', n(1)); L.put(R(6, -19, 1, 3) | R(7, -16, 3, 1), 'pale', n(3)); L.put(R(14, -14, 2, 1), 'pale', n(2))
    if mouth: L.put(R(9, -10, 5, 1 + mouth), 'void', n(3)); L.put(R(9, mouth - 9, 4, 1), 'pale', n(7))
    else: L.put(R(8, -9, 5, 1), 'pale', n(1))
    e = L.ell(*V(-1, -14), 2.6, 4); part(L, e, 'pale', n(5)); L.put(L.ell(*V(-1, -14), 1, 2), 'pale', n(3))
    h = P([(-2, -10), (-4, -4), (-9, -5), (-12, -12), (-12, -21), (-7, -28), (1, -31), (8, -30), (12, -27), (9, -25), (10, -22), (6, -24), (6, -20), (3, -22), (2, -17), (-1, -19), (-4, -17)]); part(L, h, 'white', n(3)); L.put(h & (L.xx < x - 6), 'white', n(4))
    for q, v in (([(6, -30), (-3, -27), (-7, -19)], 5), ([(9, -28), (2, -25), (-1, -20)], 4), ([(0, -30), (-8, -24), (-10, -14)], 5), ([(3, -30), (-5, -23), (-7, -10)], 2), ([(8, -29), (5, -25)], 2), ([(-6, -28), (-11, -20), (-10, -8)], 2)): L.put(L.line([V(*p) for p in q], 1) & h, 'white', n(v))
def him(mouth):   # Part 1's standing figure with the hat off: head, near arm and case are new
    L = ps.standing().copy(); x = 135; L.m[L.yy < 257] = 0; L.m[(L.xx < 113) & (L.yy > 270) & (L.yy < 384)] = 0; a, b = slice(PAD + 113, PAD + 120), slice(PAD + 286, PAD + 380); L.m[b, a], L.s[b, a] = L.m[b, PAD + 120:PAD + 121], L.s[b, PAD + 120:PAD + 121]; L.m[(L.m > 0) & (L.xx >= 160) & (L.yy >= 366)] = 0
    k = (L.m > 0) & ~sh(L.m > 0, 1, 0) & (L.yy > 284) & (L.yy < 384) & (L.xx < 116); L.add(k, .16); o = sh(k, -1, 0) & (L.m == 0); L.put(o, 'void', .3)
    c = art('people', 'suitcase', dx=0, dy=0); y, X = np.nonzero(c.m); hs.stamp(L, c, 173 - round((X.min() + X.max()) / 2 - PAD), 390 - (y.max() - PAD))
    for i in range(4): part(L, L.rect(158 + 3 * i, 356, 2, 8), 'pale', snap(.56 - .05 * i))
    z = Layer(); ps.hat(z, x, 317, .28); z.s = np.clip(z.s + .13 * (z.m == MATS['coat']), 0, 1); k = z.m > 0; L.put(grow(k) & ~k, 'void', .1); hs.stamp(L, z, 0, 0); e = k & ~sh(k, 0, 1); L.put(e, 'coat', .92)
    k = L.rect(x - 13, 294, 12, 19); part(L, k, 'paper', .80); L.add(k & ~sh(k, 1, 0), .12); thirteen(L, x - 11, 299, 1); k = L.rect(x - 13, 312, 26, 5); L.put(k, 'red', .58); L.put(k & (L.yy == 312), 'red', .75)
    tw = .05 * streaks(L.m.shape, 95, 2, 8, axis=0); limb(L, [(x - 19, 280), (x - 30, 311), (x - 13, 331)], [4.4, 5.6, 4.8], 'coat', .68, .20, (-1, -.35), tex=tw, join=(x - 17, 279, 5, 5)); L.put(L.poly([(x - 16, 325), (x - 12, 334), (x - 9, 332), (x - 13, 323)]), 'white', .60)
    limb(L, [(x - 10, 329), (x - 1, 328)], [4, 4], 'pale', .66, .18)
    for i in range(4): limb(L, [(x - 7 + 4 * i, 328 - i * .6), (x - 5 + 4 * i, 317 + abs(i - 1) * .8)], [1.7, 1.4], 'pale', .80 - .04 * i, .12)
    L.put(L.rect(x - 7, 257, 14, 9) & (L.m == 0), 'coat', .15); y = [L.m[PAD + 262:].copy(), L.s[PAD + 262:].copy()]; head_up(L, x - 1, 262, mouth); L.m[PAD + 262:], L.s[PAD + 262:] = y; return L   # the collar stays in front of his neck
TALL = [(214, 212), (208, 112), (203, 88), (198, 58), (184, 116), (166, 172), (160, 230), (228, 112), (242, 170), (236, 236), (204, 288), (200, 360), (230, 286), (232, 360)]
BENT = [(218, 212), (200, 108), (174, 92), (132, 130), (176, 124), (158, 180), (150, 238), (222, 104), (240, 162), (236, 230), (206, 288), (200, 360), (234, 286), (232, 360)]
NB = 14
TWO = [[(a, -.52), (a + .03, 0), (a - .02, .54)] for a in (-.13, .15)]   # the two fresh strokes down the middle, for the two who wait
def two_strokes(L, *at): return L.line(tf(TWO[0], *at), 2) | L.line(tf(TWO[1], *at), 2)
def thing(i):
    L = Layer(); f = i / NB; J = mix(TALL, BENT, f); C.figure(L, J, 1., (22, 32), 4 + 24 * f)
    k = L.m == MATS['eye']; L.put(k, 'glow', .62, .62)   # the old counts woke gold in `count` and stay so
    k = L.m == MATS['pale']; q = two_strokes(L, *J[3], 22, 32, 4 + 24 * f); L.put(grow(q) & k & ~q, 'eye', .30, .30); L.put(q, 'eye', .60, .60); L.put(q & (np.hypot(L.xx - J[3][0], L.yy - J[3][1]) < 9), 'eye', .74, .74)
    C.bark(L, limbs(L, [([J[7], J[8], J[9]], (9, 8, 6))] + C.hand(L, *J[9], 272, 56, 44, (0, -4, 0, 4, 8), 5)), .5)
    for x, y in (J[11], J[13]): C.bark(L, limbs(L, [([(x, y - 8), (x + d, y - 1), (x + d * 1.8, y + 2)], (5, 3, 1)) for d in (-9, -3, 5, 10)]), .5)
    k = L.m > 0; e = k & ~sh(k, 1, 0) & (L.m != MATS['pale']); L.put(e, 'wood', np.clip(.40 + .0016 * (L.yy - 60), .3, .84)); return L   # the lamp behind him finds its edge
def night(L, k, d):   # snow turns from lamp white to night blue along a wide dithered edge; d < 0 in the light, > 1 in the dark
    by = np.tile(BAYER[:4, :4], (L.m.shape[0] // 4 + 1, L.m.shape[1] // 4 + 1))[:L.m.shape[0], :L.m.shape[1]]; L.s[k] = np.maximum(L.s, .40)[k]; c = k & (d > by); L.m[c] = MATS['sky']; L.s[c] = np.clip(L.s[c] + .40, 0, 1)
def snow_ground():
    L = Layer(); s = L.m.shape; b, g = blobs(s, 5, 34, 3), streaks(s, 6, 6, 26); y0 = 352 + 3 * np.sin(L.xx / 21) + 2 * np.sin(L.xx / 8); k = L.yy > y0
    L.put(k, 'white', np.clip(.40 + .07 * b + .03 * g - .0012 * (L.yy - 360), 0, 1)); L.put(k & (L.yy < y0 + 2), 'white', .56)
    for x, y, a in ((-6, 420, 90), (150, 412, 80), (60, 450, 120), (230, 444, 90)): q = L.ell(x, y, a, 9) & ~L.ell(x + 3, y + 3, a, 9) & k; L.put(q, 'white', .52); L.add(sh(q, 0, 4) & k & ~q, -.06)
    night(L, k, (np.hypot((L.xx - 20) / 1.7, L.yy - 380) - 46 + 6 * b) / 58)
    for i in range(3): X = 2 + 11 * i; Y = 371 + (i % 2) * 5 - i * .8; q = L.ell(X, Y, 4.5, 1.8); L.put(q, 'fog3', .42); L.put(sh(q, 0, 2) & ~q & k, 'white', .62)   # he came from the bus
    L.put(L.ell(ME + 34, G + 3, 38, 3.4), 'fog3', .52); L.put(L.ell(222, G + 2, 34, 3), 'fog3', .45); return L
def late(t, T):
    u = t / T; P = wide.parts(); fl = 1 + .03 * np.sin(t * 9) + .02 * np.sin(t * 21); f = settle(u, *BOW); i = int(np.clip(round(f * NB), 0, NB)); br = round(.5 + .5 * np.sin(t * 1.9)); d = 3 * (u - .5)
    m = 0 if not SPEAK[0] < u < SPEAK[1] else (0, 1, 2, 1)[int(t * 7) % 4]; glow = lamp(8, 230, 190, .9 * fl, 1, 1.1); fog = C.drift(t + 3, .10)
    if ('thing', 0) not in hs._c: [got('thing', thing, j) for j in range(NB + 1)]; [got('him', him, j) for j in range(3)]   # all built on the first frame
    img = compose([(got('fogw', C.fogwall, 104, 178, 280, .98, 24), 0, 0, fog), (got('cl', C.count_layer, 0), d, 0, fog), (got('cl', C.count_layer, 1), d * 1.5, 0, 1), (P['pole'], 0, 0, .55 + glow * .5), (got('cl', C.count_layer, 4), 0, 0, .9), (got('polecap', cw._pole), 0, 0, .8 + glow * .4), (got('sg', snow_ground), 0, 0, .74 + .95 * lamp(30, 372, 170, fl, 1, .6)),
                   (got('thing', thing, i), 0, br * (i > 2), .92 + .3 * glow), (got('him', him, m), ME - 135, G - 400, .74 + .62 * glow)])
    img = bloom(img, -20, 236, 150, (255, 186, 96), .46 * fl, 6); s = t - .12 * T
    r = np.random.default_rng(4)   # snow that lay on it falls
    for _ in range(34):
        x, t0, y0 = r.uniform(150, 246), r.uniform(0, .5 * T), r.uniform(70, 120); y = y0 + 20 * (s - t0) + 120 * max(0, s - t0) ** 2
        if s > t0 and y < G: cw._px(img, [x, x + 1], [y, y], RAMP[MATS['white'], 5 + int(r.integers(2))])
    cw._flakes(img, t); return cw.breath(img, t, ME + 16, 214, 1.9)

# ---- two
PX, HB, HS = 90, 152, .41   # the Passenger: middle, brim, size; his face is the one of driver() at half its size
EX = 207                             # Elsie
def set2():   # the shelter from inside the light: boards, beam under snow, bench; the right half is open to the woods
    L = Layer(); s = L.m.shape
    L.put(L.rect(-PAD, 20, 180, 366), 'void', .3)
    for j, x in enumerate(range(-22, 150, 22)): plank(L, x, 30, 21, 356, 'wood2', .60 - .05 * (j % 3), 100 + j, vert=True)
    plank(L, -PAD, 318, 184, 10, 'wood2', .5, 9); plank(L, 153, 30, 7, 356, 'wood', .40, 13, vert=True)
    plank(L, 254, 20, 26, 372, 'wood', .46, 12, vert=True); L.put(L.poly([(254, 74), (226, 38), (238, 38), (254, 58)]), 'wood', .36)
    plank(L, -PAD, 14, W + 2 * PAD, 21, 'wood', .47, 11); lump = 2 * np.sin(L.xx / 13) + 1.5 * np.sin(L.xx / 5.3); k = (L.yy < 14 + lump) & (L.yy > -PAD); L.put(k, 'white', np.clip(.62 + .05 * blobs(s, 9, 20, 2), 0, 1)); L.put(k & ~sh(k, 0, -1), 'white', .42)
    for x in range(-18, W + 20, 9):
        n = (x * 7) % 11
        if n > 3: L.put(L.rect(x, 35, 2, n // 2) | L.rect(x, 35, 1, n), 'white', .56)
    b = nc.c_board(); b = moved(b, -34, 3); k = b.m > 0; L.add((sh(k, 3, 4)) & ~k & (L.m > 0), -.2); hs.stamp(L, b, 0, 0); return L
def bench2():
    L = Layer()
    for j, y in enumerate((236, 256)): plank(L, -PAD, y, 276, 15, 'wood', .58 - .05 * j, 60 + j)
    for x in (12, 232): L.put(L.rect(x, 296, 12, 94), 'wood', .30); L.add(L.rect(x, 296, 2, 94), .18)
    plank(L, -PAD, 286, 284, 12, 'wood', .74, 66); plank(L, -PAD, 298, 284, 7, 'wood', .36, 67); return L
def floor2():
    L = Layer(); s = L.m.shape; g, b = streaks(s, 50, 5, 20), blobs(s, 51, 24, 3); r = np.random.default_rng(8); k = L.yy >= 384; L.put(k, 'road', .7); x = -PAD
    while x < W + PAD: w = int(r.integers(34, 58)); q = L.rect(x, 384, w - 1, 34); L.put(q, 'road', np.clip(.70 + .05 * g + r.normal(0, .03), 0, 1)); L.rim(q, 0, -1, .1, -.22); L.put(L.rect(x + w - 1, 384, 1, 34), 'road', .08); x += w
    y0 = 412 + 4 * np.sin(L.xx / 27) + 2 * np.sin(L.xx / 9); k = L.yy > y0; L.put(k, 'white', np.clip(.44 + .06 * b + .03 * g - .0014 * (L.yy - 412), 0, 1)); L.put(k & (L.yy < y0 + 3), 'white', .62)
    night(L, k, (np.hypot((L.xx - 150) / 1.8, (L.yy - 400) * 1.3) - 34 + 6 * b) / 56)
    for x, a, h in ((-14, 58, 19), (286, 60, 22)): q = L.ell(x, 416, a, h) & (L.yy < 416); L.put(q, 'white', .50); L.put(q & ~sh(q, 0, 2), 'white', .66)
    return L
def lamp2():   # cord, tin shade, bulb
    L = Layer(); x = 160; L.put(L.rect(x, 35, 1, 20), 'void', .5); k = L.poly([(x - 6, 54), (x + 6, 54), (x + 15, 66), (x - 15, 66)]); part(L, k, 'metal', .5); L.rim(k, -1, -1); L.put(L.ell(x, 68, 6, 6) & (L.yy > 66), 'glow', .95, .95); return L
def her_edge():   # the newcomer: an elbow, a knee and the phone
    L = Layer(); k = part_(L, [(-20, 290), (12, 286), (24, 297), (20, 318), (-20, 322)], 'jean', .50); L.add(k & (L.yy < 295), .12); k = part_(L, [(-20, 318), (14, 316), (12, 384), (-20, 386)], 'coat', .55)
    k = part_(L, [(-20, 200), (-8, 202), (7, 218), (18, 244), (21, 268), (13, 282), (-4, 284), (-20, 276)], 'metal', .62); nc.puffer(L, k, 0, 4, 206, 12, 1.); L.add(k & ~sh(k, -1, 0), .22)
    part_(L, [(15, 226), (31, 221), (39, 254), (24, 260)], 'void', .7); k = L.poly([(17, 228), (30, 224), (37, 252), (25, 257)]); L.put(k, 'sky', .95, .95)
    for y, w in ((230, 8), (234, 6), (240, 9), (244, 5), (248, 7)): L.put(L.rect(20 + (y - 228) // 4, y, w, 1), 'white', .95, .95)
    k = part_(L, [(6, 256), (22, 252), (30, 256), (34, 262), (26, 268), (10, 272)], 'skin', .66); L.add(k & (L.yy > 264), -.14); k = part_(L, [(20, 256), (24, 244), (28, 244), (27, 257)], 'skin', .74); L.add(k & (L.xx < 23), -.12); return L
def part_(L, pts, mat, v): k = L.poly(pts); part(L, k, mat, v); return k
def tobias(look, smile):   # sitting beside her, all but the hat; look: 0 at us, 1 down at the hands, 2 up at her. Painted with the lamp on the left, then turned over: here it hangs on his right
    L = Layer(); x = 135; s = L.m.shape; tw = .05 * streaks(s, 51, 2, 8, keep=.5) + .05 * blobs(s, 52, 9, 3); n = lambda v: (v + .5) / 8
    ps.bust(L, x, HB + 28, HS); L.s = np.clip(L.s + .07 * (L.m == MATS['coat']), 0, 1); L.m[L.yy > 288] = 0
    for sg in (1, -1):
        kx = x + sg * 18; limb(L, [(kx, 288), (kx + sg, 340), (kx + sg, 376)], [10.5, 8.5, 7.5], 'coat', .52, .22, (-1, -.2), tex=tw); a, b = (15, 9) if sg > 0 else (9, 15)
        k = part_(L, [(kx - 9, 374), (kx + 9, 374), (kx + a, 383), (kx + a, 387), (kx - b, 387), (kx - b, 383)], 'void', .85); L.put(k & ~sh(k, 0, 1), 'coat', .8); L.add(k & ~sh(k, 0, -1), -.3)
        k = L.ell(kx, 284, 16, 12) | L.poly([(kx - 15, 284), (kx + 15, 284), (kx + 13 + 3 * sg, 317), (kx - 12 + 3 * sg, 313)]); part(L, k, 'coat', snap(.72 - .009 * (L.yy - 276) - .008 * (L.xx - kx) + tw)); L.add(k & ~sh(k, 1, 1), .14)
        limb(L, [(x + sg * 35, 226), (x + sg * 45, 256), (x + sg * 24, 272)], [9, 10.5, 8.5], 'coat', .66 - .05 * (sg > 0), .20, (-1, -.5), tex=tw, join=(x + sg * 33, 224, 11, 11)); part(L, L.rect(x + sg * 21 - 9, 268, 18, 4), 'white', .62)
        hand_(L, x + sg * 20, 272, sg)
    fb = HB + 4; P = lambda pts: L.poly([(x + a * .5, fb + (b - 77) * .5) for a, b in pts])
    part(L, P([(-20, 145), (20, 145), (24, 182), (-24, 182)]), 'pale', n(3)); part_(L, [(x - 12, fb + 45), (x, fb + 56), (x + 12, fb + 45), (x + 8, fb + 61), (x, fb + 57), (x - 8, fb + 61)], 'white', n(5))
    for sg in (-1, 1): part(L, P([(sg * 41, 96), (sg * 50, 95), (sg * 53, 102), (sg * 50, 116), (sg * 42, 121)]), 'pale', n(5 if sg < 0 else 4))
    f = P([(-42, 66), (-44, 92), (-42, 112), (-38, 130), (-34, 144), (-27, 156), (-15, 164), (15, 164), (27, 156), (34, 144), (38, 130), (42, 112), (44, 92), (42, 66)]); part(L, f, 'pale', n(6))
    for pts, v in (([(26, 60), (22, 92), (33, 108), (28, 124), (22, 138), (8, 158), (0, 170), (60, 170), (60, 60)], 5), ([(39, 60), (38, 112), (31, 132), (25, 146), (12, 164), (60, 170), (60, 60)], 4), ([(-50, 50), (50, 50), (50, 88), (0, 94), (-50, 88)], 4), ([(-37, 113), (-18, 117), (-17, 125), (-34, 126)], 7), ([(16, 117), (30, 116), (26, 125), (17, 125)], 6), ([(1, 96), (6, 98), (6, 112), (10, 122), (8, 128), (1, 128)], 4), ([(-5, 96), (1, 96), (3, 124), (-6, 124)], 7), ([(-8, 153), (6, 153), (4, 160), (-6, 160)], 7)): L.put(f & P(pts), 'pale', n(v))
    L.put(L.rect(x - 4, fb + 25, 9, 1), 'pale', n(2)); L.put(L.rect(x + 14, fb + 22, 1, 1), 'pale', n(1)); ey = fb + 13; hi = 'white'
    for sg in (-1, 1): k = P([(sg * 47, 60), (sg * 32, 60), (sg * 35, 92), (sg * 38, 100), (sg * 40, 116), (sg * 45, 108)]); part(L, k, 'white', n(4 if sg < 0 else 3)); [L.put(L.line([(x + sg * a, fb + 2), (x + sg * (a + 1), fb + 17)], 1) & k, 'white', n(5 if a % 4 else 2)) for a in (18, 20, 22)]
    for sg in (-1, 1):   # brows with the inner ends up, tired kind eyes
        ex = x + sg * 10 - 5; dx = (4, 4, 0)[look]; L.put(L.line([(x + sg * 4, ey - 7), (x + sg * 10, ey - 7), (x + sg * 16, ey - 4)], 2), 'coat', n(5))
        if look == 1: L.put(L.rect(ex, ey - 2, 11, 5), 'pale', n(6 if sg < 0 else 5)); L.put(L.line([(ex, ey + 1), (ex + 3, ey + 3), (ex + 7, ey + 3), (ex + 10, ey + 1)], 1), 'void', .3); L.put(L.rect(ex, ey - 3, 11, 1), 'pale', n(3)); continue
        k = L.ell(ex + 5, ey, 6, 3.6 if smile < 2 else 3.1); L.put(k, hi, n(6 if sg < 0 else 5)); I = k & L.ell(ex + 1 + dx, ey, 3, 3.6); L.put(I, 'leaf', n(4)); L.put(I & (L.yy > ey), 'leaf', n(6)); L.put(L.rect(ex + dx, ey - 1, 2, 2), 'void', .1); L.put(L.rect(ex + dx + 1, ey - 2, 2, 1), 'white', .95, .9)
        L.put((sh(k, 0, -1) | sh(k, sg, 0) & (L.yy < ey + 2)) & ~k, 'void', .3); L.put(sh(k, 0, 2) & ~k & (L.yy > ey + 3), 'pale', n(3))
    y = fb + 32; a, l = ((6, 0), (7, 1), (8, 2))[smile]; L.put(L.line([(x - a, y - l), (x - 3, y), (x + 3, y), (x + a, y - l)], 1), 'pale', n(1)); L.put(L.rect(x - 3, y + 2, 6, 1), 'pale', n(7)); L.put(L.rect(x - 3, y - 2, 6, 1), 'pale', n(5))
    if smile == 2: [L.put(L.line([(x + sg * 8, fb + 24), (x + sg * 11, fb + 28), (x + sg * 11, fb + 32)], 1), 'pale', n(3)) for sg in (-1, 1)]
    return moved(hs.flip(L), PX - 134, 0)
def hand_(L, x, y, sg):   # his long hand on his knee
    for i in range(4): m = (14, 18, 17, 12)[i if sg < 0 else 3 - i]; k = L.rect(x - 9 + 5 * i, y + 5, 4, m); part(L, k, 'pale', snap(.90 - .04 * i - .010 * (L.yy - y))); L.add(L.rect(x - 9 + 5 * i, y + 12, 4, 1), -.14)
    k = part_(L, [(x - 7, y), (x + 7, y), (x + 10, y + 8), (x - 10, y + 8)], 'pale', .86); L.add(k & (L.xx > x + 4), -.12)
def his_hat():
    L = Layer(); ps.hat(L, PX, HB, HS); r, s = L.m == MATS['red'], L.s.copy(); L.put(r, 'red', np.clip(s + .12, 0, 1)); L.s = np.clip(L.s + .06 * (L.m == MATS['coat']), 0, 1); k = L.rect(PX - 18, HB - 33, 13, 24); part(L, k, 'paper', .80); L.add(k & ~sh(k, 1, 0), .1); L.add(k & ~sh(k, -1, 0), -.16); thirteen(L, PX - 16, HB - 27, 1)
    k = L.rect(PX - 20, HB - 9, 17, 7); L.put(k, 'red', .56); L.put(k & (L.yy == HB - 9), 'red', .68); return hs.outline(L)
E3 = [(EX + (x - 179) * 1.5, 172 + (y - 238) * 1.5) for x, y in cw.SEAT]; E3[10:] = [(EX - 38, 244), (EX - 28, 382), (EX + 36, 244), (EX + 30, 382)]
def els_body():
    J = list(E3); J[5] = (J[4][0], J[4][1] + 10); J[6] = (J[4][0] + 1, J[4][1] + 14); L = Layer(); cw.body(L, J, 1.5, lap=1., hands=False); paw(L, *J[9], -1); return L
def paw(L, x, y, sd, n=36):   # cw.fingers for this size: a long bark hand laid flat, very well behaved
    cw.bit(L, [([(x, y - 7), (x, y + 5)], (12, 20))], .60, 'wood2', 0, .72)
    for i in range(4):
        X = round(x) - 11 + 6 * i; m = round(n * (.84, 1, .96, .80)[i if sd > 0 else 3 - i]); k = L.rect(X, round(y) + 3, 5, m) & ~(L.rect(X, round(y) + 1 + m, 1, 3) | L.rect(X + 4, round(y) + 1 + m, 1, 3)); L.put(grow(k) & ~k & (L.yy > y + 6), 'void', .06)
        L.put(k, 'wood2', np.clip(.72 + .12 * C.grain(L), 0, 1)); L.put(k & (L.xx >= X + 3), 'wood2', .46); L.put(k & (np.abs(L.yy - round(y) - 3 - m // 2) < 1), 'wood2', .40); L.put(k & (L.yy > y + m - 1), 'void', .5)
def els_head(j):   # j / 4 turned to him; the tallies are gold now
    L = Layer(); f = j / 4; x, y = E3[3]; cw.head(L, x - 4 * f, y, 25, 37, .25 + .55 * f, -4 - 7 * f, 0, .86, 36); q = two_strokes(L, *plate_at(j)); L.put(grow(q) & ~q, 'glow', .22); return L
def plate_at(j): f = j / 4; tn = .25 + .55 * f; x, y = E3[3]; return x - 4 * f - 5 * tn, y, 25 * (1 - .24 * tn), 37, -4 - 7 * f
def tallies(j):
    L = Layer()
    for p in OLD: L.put(L.line(tf(p, *plate_at(j)), 1), 'glow', .56, .56)
    L.put(two_strokes(L, *plate_at(j)), 'glow', .60, .60)
    return L
REST, KNEE = (112, 256), (E3[6][0] + 3, E3[6][1] + 4)   # its hand over his; on its own knee
NA = 24
def els_arm(i):
    f = i / NA; s = E3[4]; w = (KNEE[0] + (REST[0] - KNEE[0]) * f, KNEE[1] + (REST[1] - KNEE[1]) * f - 26 * np.sin(np.pi * f)); e = (E3[5][0] + 4 * f, E3[5][1] - 4 - 16 * np.sin(np.pi * f) - 2 * f); L = Layer()
    cw.bit(L, [([s, e], (13, 12)), ([e, (e[0] - 7, e[1] - 5), (e[0] - 11, e[1] - 13)], (6, 3, 1))], .34, 'wood2', 0, .72, True); cw.bit(L, [([e, w], (12, 11))], .40, 'wood2', 0, .72, True); paw(L, *w, 1, round(36 - 10 * f)); return L
def case2():   # her suitcase, at this size
    L = Layer(); x, y, w, h = 128, 349, 46, 37; ps.suitcase(L, x, y, w, h); L.add(L.m == MATS['wood'], .08)
    for a, b, m, v in ((8, 5, 'paper', .85), (18, 7, 'paper', .74), (29, 4, 'paper', .82), (12, 21, 'sky', .72), (30, 24, 'red', .6)): part(L, L.rect(x + a, y + b, 8, 9 if b < 10 else 7), m, v); L.put(L.rect(x + a + 2, y + b + 3, 4, 1), 'void', .4)
    return L
def two(t, T):
    u = t / T; P = wide.parts(); fl = flame(t); br, b2 = round(.5 + .5 * np.sin(t * 1.7)), round(.5 + .5 * np.sin(t * 2.1 + 1)); sw = np.sin(t * 1.1) * 1.4
    f = ease(u, HAND_UP, HAND_ON); i = round(NA * f); press = (HAND_ON <= u < HAND_ON + .05) * 1; j = round(4 * ease(u, .10, .34)); look = 0 if u < LOOK[0] else 1 if u < LOOK[1] else 2; sm = 0 if u < HAND_ON else 1 if u < LOOK[1] else 2; g = .55 + .35 * np.sin(t * 1.6) * .5 + .25 * ease(u, HAND_ON, .8)
    if ('els_arm', 0) not in hs._c: [got('els_arm', els_arm, k) for k in range(NA + 1)]; [(got('els_head', els_head, k), got('tally', tallies, k)) for k in range(5)]; [got('tobias', tobias, *k) for k in ((0, 0), (1, 0), (1, 1), (2, 2))]
    pool = lamp(160 + sw, 130, 270, 1.05 * fl, 1, 1.1); low = lamp(150 + sw * 2, 390, 150, .7 * fl, 1.3, .5); li = .58 + .80 * pool + .8 * low; d = 4 * (u - .5)
    pr = [(P['sky'], 0, 0, 1), (P['w0'], d, 0, 1.05), (P['w1'], d * .7, 0, 1.05), (P['w2'], d * .4, 0, 1 + pool * .4), (got('set2', set2), 0, 0, .34 + .72 * pool + .5 * low), (got('floor2', floor2), 0, 0, .46 + .6 * pool + 1.2 * low), (got('bench2', bench2), 0, 0, li * .92), (got('els_body', els_body), 0, 0, li), (got('els_head', els_head, j), 0, br, li), (got('case2', case2), 0, 0, li * 1.05),
          (got('tobias', tobias, look, sm), 0, 0, np.minimum(li, 1.12) * np.where(YY < 212, .86, 1)), (got('his_hat', his_hat), 0, 0, li * 1.06), (got('els_arm', els_arm, i), 0, press, li), (got('her_edge', her_edge), 0, 0, li * .8), (got('lamp2', lamp2), sw, 0, 1)]
    img = compose(pr); q = got('tally', tallies, j); k = sh(q.m, 0, br)[PAD:PAD + H, PAD:PAD + W] > 0; img[k] = (img[k] * (1 - g) + np.array((255, 190, 84)) * g).astype(np.uint8)
    w = np.clip(pool * 1.1, 0, 1)[..., None]; img = np.clip(img * (1 + w * np.array((.20, .02, -.16))), 0, 255).astype(np.uint8)   # everything the lamp reaches is golden
    img = bloom(img, 160 + sw, 70, 96, a=.36 * fl); img = bloom(img, 160 + sw, 69, 22, (255, 240, 190), .55 * fl, 3); img = bloom(img, E3[3][0] - 6, E3[3][1], 58, (255, 180, 90), .12 + .10 * g, 4); img = bloom(img, 22, 242, 26, (120, 190, 235), .26, 3)
    cw._fall(img, t, 26, 6, 22, 4, [(207, 214, 214), (156, 172, 182)], [[(0, 0)]]); return cw.breath(img, t, PX + 10, 186, 2.4)

SHOTS = dict(late=2.0, two=3.5)
if __name__ == '__main__': hs.check(globals(), sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/087405508710/scratchpad/p3/hats')
