# The Operator: Edith's dress, collar and brooch, black cables for hair, and an old telephone dial where a face was. She is polite. She waits. Lit softly from above, so she is symmetrical.
#   big(dial=0, glow=0)      chest up, middle x 240, dial centre (240, 84) radius 60, brooch y 203. dial = degrees the wheel is wound (clockwise), glow = how many of the ten holes are lit amber (0..10, may be 3.5)
#   sitting()                whole, in her chair, from the front: middle x 240, crown y 62, shoes y 205
#   standing(h=214)          whole, hands folded, hem y 236, middle x 240, h px tall. Drawn new for every h, never resized
#   sil(h=2, face=0)         the same as a still silhouette for the woods, a last bit of light on the dial. hem y 236, middle x 240; h 0, 1, 2 = 120, 155, 190 px tall, or any height in px; face: 0 to us, 1 / 2 turned a quarter / a half to the right, -1 / -2 to the left
#   bent(face=-1)            whole, bent low beside the phone box (outside(), x middle 240): dial at (287, 160), one hand on the glass, hem y 236, looks left
#   hand_glass()             the long grey hand flat on the OUTSIDE of the glass, fingers down, palm middle (240, 88), fingertips to y 192, the arm comes in from the top
#   dial(L, cx, cy, R, ang, glow, sq) paints the dial alone at any size
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from functools import lru_cache
from engine.wpx import *
sys.path.append(os.path.join(D, '..', '01_the_passenger'))
import edith as ed, exch_now as xn, pbox
from stop import over, place, fog, bloom
S, crv, grow, shape, part, tone, step, lock, strand, ink, tube = ed.S, ed.crv, ed.grow, ed.shape, ed.part, ed.tone, ed.step, ed.lock, ed.strand, ed.ink, ed.tube
C, CY, R0 = 240, 84, 60
HOLES = [-135 + 30 * i for i in range(10)]   # degrees from the top, clockwise; the gap is at the bottom, where a mouth would be

# ================================================================== the dial
class Win(Layer):   # a window into a layer: the same coordinates, only the small part that is painted is worked out
    def __init__(s, L, cx, cy, r):
        h, w = L.m.shape; s.y0, s.x0 = int(np.clip(cy - r + PAD, 0, h - 1)), int(np.clip(cx - r + PAD, 0, w - 1)); q = slice(s.y0, int(np.clip(cy + r + PAD, 1, h))), slice(s.x0, int(np.clip(cx + r + PAD, 1, w)))
        for a in ('m', 's', 'e', 'yy', 'xx'): setattr(s, a, getattr(L, a)[q])   # views, so painting here paints the layer
    def poly(s, pts): return super().poly([(x - s.x0, y - s.y0) for x, y in pts])
    def line(s, pts, w=1): return super().line([(x - s.x0, y - s.y0) for x, y in pts], w)
def dial(L, cx, cy, R, ang=0, glow=0, sq=1.):   # sq < 1: turned away, the circles become ellipses
    L = Win(L, cx, cy, R + 4)
    E = lambda r, ox=0, oy=0: L.ell(cx + ox * sq, cy + oy, max(1, r * sq), r)
    P = lambda a, r: (cx + r * np.sin(np.radians(a)) * sq, cy - r * np.cos(np.radians(a)))   # a = degrees from the top
    d = np.hypot((L.xx - cx) / max(sq, .05), L.yy - cy) / R; up = (cy - L.yy) / R; q = R / 62
    if R < 20:   # small figure: rim, face, ten dots
        k = part(L, E(R), 'void', 6); tone(L, k & (up > .5), 5, 'metal'); k = E(R * .84); L.put(k, 'pale', S(5)); tone(L, k & (up < 0), 4)
        for i, a in enumerate(HOLES):
            x, y = P(a + ang, R * .59); r = max(.9, R * .15); L.put(L.ell(round(x), round(y), max(.9, r * sq), r), *(('glow', S(4), .7) if i < glow else ('void', S(1))))
        L.put(E(R * .27), 'pale', S(6)); return
    k = part(L, E(R), 'coat', 4)                                     # black bakelite ring
    tone(L, k & (d < .97) & (up > .35), 5); tone(L, k & (d < .95) & (d > .90) & (up > .62), 7, 'sky'); tone(L, k & (d < .96) & (d > .92) & (up < -.75), 6)
    L.put(E(R * .87), 'void', S(1)); w = E(R * .855); v = np.clip(5.1 - 1.7 * np.hypot((L.xx - cx) / max(sq, .05), L.yy - cy + .42 * R) / R + 1.1 * (d < .8), 3, 6); L.put(w, 'pale', S(np.round(v)))   # finger wheel: pale enamel
    tone(L, w & (d > .83) & (up > .1), 7); tone(L, w & (d > .83) & (up < -.2), 2)
    g = blobs(L.m.shape, 5, max(5, round(13 * q)), 2); step(L, w & (g > .75) & (d < .8), 1); step(L, w & (g < -.8) & (d < .8), -1)
    for a, b, r0, r1 in ((102, 109, .84, .72), (-61, -57, .84, .76), (19, 13, .84, .5)):   # hair cracks and chips in the enamel: they turn with the wheel
        c = [P(a + ang + (b - a) * t + 2 * np.sin(t * 9), R * (r0 + (r1 - r0) * t)) for t in np.linspace(0, 1, 6)]; tone(L, w & L.line(c, 1), 2)
    x, y = P(47 + ang, R * .82); tone(L, w & L.ell(x, y, 3.2 * q, 2 * q), 2, 'metal')
    for i, a in enumerate(HOLES):
        x, y = P(a + ang, R * .60); r = R * .148; e = lambda r, oy=0: L.ell(round(x), round(y) + oy, max(1, r * sq), r)
        rim = e(r + 1.6 * q); tone(L, rim, 3); tone(L, rim & ~e(r + 1.6 * q, -round(max(1, 1.4 * q))), 7)           # bevel: the lower lip catches the light from above
        L.put(e(r), 'void', S(0)); wall = e(r) & ~e(r, -round(max(1, 2 * q))); L.put(e(r) & ~e(r, -round(max(1, 3.4 * q))), 'metal', S(1)); L.put(wall, 'metal', S(3))
        k = min(1, max(0, glow - i))
        if k > 0:   # a lamp, far back in the hole
            g_ = lambda q_, n, m='eye': L.put(e(r * q_, 1 if q_ < 1 else 0), m, S(n), S(n) * min(1, k * 1.2))
            g_(1, 1 + (k > .5)); g_(.84, 2 + (k > .4)); g_(.62, 3 + (k > .6)); g_(.40, 4 + (k > .7)); L.put(e(r * .22, 1), 'glow', S(5 + (k > .8)), .8 * k); L.put(wall, 'eye', S(3 + (k > .6)), .55 * k); tone(L, rim & ~e(r), 3 + (k > .5), 'glow')
    # hub: chrome ring, a blank card under a glass
    k = E(R * .335); L.put(grow(k) & ~k, 'void', S(1)); L.put(k, 'metal', S(3)); tone(L, k & (up > .12), 6); tone(L, k & (up > .24), 7, 'pale'); k = E(R * .27); L.put(grow(k) & ~k, 'void', S(2)); L.put(k, 'pale', S(6)); tone(L, k & (up > .13), 5); step(L, k & (g < -.5), -1)
    # finger stop: a small bent hook, fixed, in the gap
    h = [P(180, R * .90), P(180, R * .66)]; k = L.line(h, max(2, round(5 * q))); L.put(sh(k, 0, 2) & ~k & w, 'pale', S(2)); part(L, k, 'metal', 5); tone(L, k & (L.xx < cx), 7); x, y = P(180, R * .64); k = part(L, L.ell(x, y, max(1, 5.2 * q * sq), 3.2 * q), 'metal', 5); tone(L, k & (L.yy < y), 7)

# ================================================================== hair
def cable(L, pts, w=4, n=2, hi=6, keep=None):   # one black cable with a wet shine where it turns to the light
    c = crv(pts, False, 9); k = L.line(c, w)
    if keep is not None: k &= keep
    L.put(grow(k) & ~k, 'void', S(1)); L.put(k, 'coat', S(n)); s_ = sh(L.line(c, max(1, w - 2)), -1, 0) & k; tone(L, s_, n + 1)
    for (x0, y0), (x1, y1) in zip(c, c[1:]):
        t = (x1 - x0) / (np.hypot(x1 - x0, y1 - y0) + 1e-6)
        if abs(t) > .62 or (int(y0 / 23 + x0 / 9) % 4 == 0): q = L.line([(x0 - (abs(t) < .62), y0 - (abs(t) >= .62)), (x1 - (abs(t) < .62), y1 - (abs(t) >= .62))], 1) & k; L.put(q, 'sky', S(hi if abs(t) > .8 else hi - 1))
def plug(L, x, y, a=180, z=1.):   # brass plug at the end of a cable, tip in direction a
    dx, dy = np.sin(np.radians(a)), -np.cos(np.radians(a)); p = lambda t: (x + dx * t * z, y + dy * t * z)
    k = part(L, L.line([p(0), p(9)], max(2, round(6 * z))), 'red', 3); tone(L, k & (L.xx < x), 4); k = part(L, L.line([p(10), p(18)], max(1, round(3 * z))), 'glow', 2); tone(L, k & (L.xx <= x - (z > .8)), 4)
@lru_cache(None)
def hair_back():
    L = Layer(); k = part(L, shape(L, [(C, 12), (C - 40, 20), (C - 68, 48), (C - 76, 92), (C - 74, 140), (C - 82, 200), (C - 88, 300), (C + 88, 300), (C + 82, 200), (C + 74, 140), (C + 76, 92), (C + 68, 48), (C + 40, 20)]), 'void', 3)
    for i in range(13):   # long hair, parted in the middle, falling behind the shoulders
        for sd in (-1, 1):
            u = i / 12; top = 11 + 9 * u; o = 58 + 24 * u
            cable(L, [(C + sd * (1 + 4 * u), top + 8), (C + sd * (24 + 10 * u), top + 5), (C + sd * (o - 5), 46 + 6 * u), (C + sd * (o + 1), 96), (C + sd * (o - 4 + 4 * np.sin(i * 2.1)), 150), (C + sd * (o + 2 + 5 * np.sin(i * 1.3)), 210), (C + sd * (o + 7 * np.sin(i)), 300)], 4 if i % 3 else 5, 2 if i % 2 else 3)
    return L
@lru_cache(None)
def neck():
    L = Layer(); k = part(L, shape(L, [(C - 9, 136), (C + 9, 136), (C + 9, 168), (C + 14, 184), (C + 22, 192), (C, 208), (C - 22, 192), (C - 14, 184), (C - 9, 168)]), 'pale', 3); tone(L, k & (np.abs(L.xx - C) > 6 + np.maximum(0, L.yy - 172) * .5), 2); tone(L, k & (L.yy < 158 - np.abs(L.xx - C) * .5), 2); tone(L, k & (L.yy < 151 - np.abs(L.xx - C) * .4), 1)
    for sd in (-1, 1): tone(L, k & L.line([(C + sd * 5, 158), (C + sd * 2, 200)], 1), 1); tone(L, k & L.line([(C + sd * 4, 160), (C + sd * 1, 200)], 1), 4)
    return L
@lru_cache(None)
def torso(): L = Layer(); P = ed.frame(1.); [ed.sleeve(L, P, 1., sd) for sd in (1, -1)]; ed.b_body(L, P, 1.); step(L, (L.m == MATS['white']) & (L.s > .3), -1); return L   # the same dress, sixty-eight years greyer
@lru_cache(None)
def collar(): L = Layer(); ed.collar(L, ed.frame(1.), 1.); return L
@lru_cache(None)
def hair_front():
    L = Layer()
    for i, (a, b, c_, w) in enumerate(((44, 62, 58, 5), (52, 68, 66, 4), (37, 57, 50, 4), (60, 76, 73, 5), (48, 71, 62, 4))):
        for sd in (-1, 1): cable(L, [(C + sd * 2, 22 - i), (C + sd * 30, 24 - i), (C + sd * (55 + i * 2), 50), (C + sd * (62 + i * 2), 92), (C + sd * (a + 14), 140), (C + sd * b, 186), (C + sd * (c_ + 3), 236), (C + sd * c_, 300)], w, 3 if i % 2 else 2)
    return L
@lru_cache(12)
def face(ang=0, glow=0, R=R0, cx=C, cy=CY): L = Layer(); dial(L, cx, cy, R, ang, glow); return L
def big_parts(ang=0, glow=0, nod=0, light=1.):   # for compose(); nod = the head sinks by whole pixels
    q = lambda f, dy=0: (f, 0, dy, light); return [q(hair_back(), nod), q(neck(), nod // 2), q(torso()), q(collar()), q(face(round(ang, 1), round(glow, 1)), nod), q(hair_front(), nod)]
@lru_cache(8)
def _big(a, g): return merge(*[p[0] for p in big_parts(a, g)])
def big(dial=0, glow=0): return _big(round(dial, 1), round(glow, 1)).copy()

# ================================================================== whole figures, drawn for any height
SK = 'pale'
def hands(L, x, y, z, n=4):   # long hands, folded: the near one lies over the other
    for sd, d in ((1, 0), (-1, 1)):
        k = part(L, L.poly([(x + sd * 13 * z, y - 4 * z), (x + sd * 3 * z, y - 5 * z), (x - sd * 6 * z, y - 1 * z), (x - sd * 6 * z, y + 3 * z), (x + sd * 4 * z, y + 5 * z), (x + sd * 13 * z, y + 3 * z)]), SK, n - 1 + d); tone(L, k & ~sh(k, 0, 1), n + 1)
        for a in range(-1, 2): tone(L, k & L.line([(x - sd * 6 * z, y + (a * 2 + 1) * z), (x + sd * 1 * z, y + (a * 2 - 1) * z)], 1), n - 2)
def small_head(L, x, y, R, yaw=0, glow=0):   # (x, y) = middle of the dial. yaw -2..2
    sq = (1, .74, .34)[abs(yaw)]; o = np.sign(yaw) * (0, .34, .72)[abs(yaw)] * R
    part(L, L.ell(x - o * .5, y - .08 * R, R * 1.24, R * 1.26) | L.poly([(x - o * .5 - R * 1.24, y), (x - o * .5 + R * 1.24, y), (x - o * .5 + R * .6, y + R * 2.5), (x - o * .5 - R * .6, y + R * 2.5)]), 'void', 3)
    dial(L, x + o, y, R, 0, glow, sq)
def locks_(L, x, y, R, h, yaw=0, n=6):   # hair that hangs in front of the shoulders
    for i in range(n):
        for sd in (-1, 1):
            u = i / max(1, n - 1); a = R * (.95 + .38 * u) - np.sign(yaw) * sd * R * .3 * abs(yaw) / 2; ln = h * (.40 - .13 * u + .05 * np.sin(i * 2.4 + sd))
            c = crv([(x + sd * a * .55, y - R * (1.16 - .1 * u)), (x + sd * a, y - R * .5), (x + sd * a * 1.03, y + R * .8), (x + sd * a * .74, y + ln * .5), (x + sd * a * (.72 + .14 * np.sin(i * 1.7)), y + ln)], False, 6); k = L.line(c, 2 if R > 9 else 1); L.put(k, 'coat', S(2 if i % 2 else 1)); q = L.line(c[len(c) // 8:len(c) // 2], 1) & k
            if i % 2 == 0: L.put(q & (L.yy.astype(int) % 11 < 6), 'sky', S(4))
@lru_cache(12)
def _fig(h, yaw=0, glow=0):
    L = Layer(); z = h / 214; x, b = C, 236; Y = lambda f: b - h * (1 - f); R = 14.5 * z; hd = Y(0) + R * 1.3; X = lambda f: x + f * h; mat, n = ed.DRESS
    k = part(L, shape(L, [(X(-.082), Y(.25)), (X(-.03), Y(.22)), (X(.03), Y(.22)), (X(.082), Y(.25)), (X(.066), Y(.36)), (X(.045), Y(.46)), (X(.085), Y(.60)), (X(.105), Y(.80)), (X(.125), Y(.985)), (X(.06), Y(1.)), (X(-.06), Y(1.)), (X(-.125), Y(.985)), (X(-.105), Y(.80)), (X(-.085), Y(.60)), (X(-.045), Y(.46)), (X(-.066), Y(.36))]), mat, 2)
    tone(L, k & (L.xx < x - .035 * h), 3); tone(L, k & (L.xx > x + .05 * h), 1); f = L.yy > Y(.5)
    for i in range(-5, 6):   # pleats fall straight from the waist to the ground
        q = L.line([(X(i * .0095), Y(.47)), (X(i * .017), Y(.7)), (X(i * .0225), Y(1.))], 1); step(L, k & f & q, -1); step(L, k & f & sh(q, 1, 0), 1)
    L.put(k & (np.abs(L.yy - Y(.47)) < max(1, 1.6 * z)), 'coat', S(3))
    P = lambda a, c: (x + a * z * .27, Y(.232) + (c - 192) * z * .27)
    small_head(L, x, hd, R, yaw, glow); part(L, L.poly([(x - 2 * z, hd + R), (x + 2 * z, hd + R), (x + 3 * z, Y(.235)), (x - 3 * z, Y(.235))]), SK, 3)
    for sd in (1, -1):   # arms: down, then in to the folded hands
        k = shape(L, [(X(sd * a), Y(c)) for a, c in ((.070, .244), (.092, .262), (.099, .33), (.101, .41), (.094, .475), (.050, .531), (.036, .513), (.066, .462), (.076, .41), (.074, .33), (.064, .27))]); part(L, k, mat, 3 if sd < 0 else 2); tone(L, k & ~sh(k, 1, 1), 4 if sd < 0 else 3)
        L.put(L.line([(X(sd * .054), Y(.507)), (X(sd * .040), Y(.523))], max(2, round(8 * z))), 'white', S(6 if sd < 0 else 5))
    hands(L, x, Y(.533), .82 * z); ed.collar(L, P, .27 * z) if z > .6 else L.put(L.rect(x - 7 * z, Y(.225), 14 * z, 3 * z), 'white', S(6)); locks_(L, x, hd, R, h, yaw); return ink(L)
def standing(h=214, glow=0): return _fig(h, 0, glow).copy()
@lru_cache(12)
def _sil(h, yaw):
    a = _fig(h, yaw); L = a.copy(); M = a.m > 0; Y = lambda f: 236 - h * (1 - f); R = 14.5 * h / 214; pale = (a.m == MATS['pale']) | (a.m == MATS['metal'])
    f = (np.hypot((L.xx - C) / 1.4, L.yy - Y(0) - R * 1.3) < R * 1.1) & pale; 
    for sd in (-1, 1): M &= ~L.ell(C + sd * .059 * h, Y(.415), .010 * h, .055 * h)   # a little night between arm and waist
    L.m[~M] = 0; L.put(M, 'void', S(2)); L.put(M & ~sh(M, 1, 0) & (L.yy > Y(.24)), 'void', S(5))
    L.put(f, 'pale', np.clip(a.s - .40, .10, .42)); L.put((a.m == MATS['white']) & (a.s > .6) & (np.abs(L.xx - C) < .06 * h) & (L.yy > Y(.2)) & (L.yy < Y(.27)), 'white', S(1)); L.put(pale & ~f & (L.yy > Y(.5)) & (L.yy < Y(.57)), 'pale', S(1)); return L
def sil(h=2, face=0): return _sil({0: 120, 1: 155, 2: 190}.get(h, h), face).copy()
@lru_cache(None)
def _bent():
    L = Layer(); mat, n = ed.DRESS; b = 236
    k = part(L, shape(L, [(334, 116), (338, 108), (350, 105), (361, 110), (366, 124), (368, 170), (376, 232), (370, b), (336, b), (331, 232), (335, 170)]), mat, 2)   # the skirt stands straight and very tall; from the waist she is folded over
    tone(L, k & (L.xx < 343), 3); tone(L, k & (L.xx > 361 + (L.yy - 120) * .06), 1)
    for i in range(6): q = L.line([(341 + i * 4, 118), (340 + i * 5, 170), (337 + i * 7, b)], 1) & k; step(L, q, -1); step(L, sh(q, 1, 0) & k, 1)
    k = part(L, shape(L, [(364, 118), (356, 104), (338, 93), (318, 87), (304, 90), (298, 98), (301, 108), (313, 114), (330, 118), (342, 126), (356, 128)]), mat, 2); tone(L, k & ~sh(k, 0, 3), 4); tone(L, k & sh(k, 0, 3) & ~sh(k, 0, 6), 3); tone(L, k & ~sh(k, 0, -4), 1)
    for p in ([(316, 90), (322, 100), (320, 112)], [(330, 94), (334, 104), (333, 116)], [(345, 100), (346, 110), (344, 122)]): q = lock(L, p, 4, 0, .3) & k; step(L, q, -1); step(L, sh(q, -1, 0) & k & ~q, 1)
    L.put(L.line([(364, 116), (352, 127)], 3) & grow(k), 'coat', S(3))
    k = part(L, L.line(crv([(303, 98), (294, 108), (289, 126), (289, 146)], False), 6), SK, 3); tone(L, k & ~sh(k, 1, 0), 4)
    P = lambda a, c: (303 + (a * .72 - (c - 192) * .6) * .27, 101 + ((c - 192) * .72 + a * .5) * .27); ed.collar(L, P, .3)
    part(L, shape(L, [(281, 148), (290, 142), (303, 146), (309, 160), (308, 190), (304, 222), (296, 226), (291, 200), (286, 178)]), 'void', 3); dial(L, 287, 160, 16.5, 0, 0, .62)
    for i in range(7): c = crv([(288 + i * 2, 143 + i * .8), (298 + i * 2, 152), (299 + i * 1.7, 180), (293 + i * 2.2, 206 + 5 * np.sin(i * 2)), (292 + i * 2.4, 222 + 9 * np.sin(i * 1.7))], False); L.put(L.line(c, 2), 'coat', S(1 + i % 2)); L.put(L.line(c[4:18], 1) & (L.yy.astype(int) % 9 < 5), 'sky', S(4))
    k = part(L, L.line(crv([(311, 103), (316, 134), (307, 164), (295, 183)], False), 8), mat, 3); tone(L, k & ~sh(k, 1, 1), 4); L.put(L.line([(296, 181), (292, 186)], 8), 'white', S(6))
    part(L, L.poly([(294, 183), (286, 181), (281, 184), (278, 172), (276, 172), (276, 184), (274, 198), (274, 209), (276, 209), (278, 199), (281, 192), (289, 190)]), SK, 4); return ink(L)
def bent(face=-1): return _bent().copy() if face < 0 else flip(_bent())

# ================================================================== the long grey hand on the glass
@lru_cache(None)
def _hand(press=1):
    L = Layer(); k = part(L, shape(L, [(217, -60), (263, -60), (259, -8), (256, 16), (240, 20), (224, 16), (221, -8)]), *ed.DRESS); tone(L, k & (L.xx < 232), 4); tone(L, k & (L.xx > 249), 2)
    for p in ([(230, -30), (233, -10), (230, 14)], [(247, -30), (244, -10), (248, 14)]): q = lock(L, p, 6, 0, .3) & k; step(L, q, -1); step(L, sh(q, -2, 0) & k & ~q, 1)
    k = part(L, shape(L, [(219, 11), (240, 15), (261, 11), (264, 22), (260, 30), (240, 34), (220, 30), (216, 22)]), 'white', 5); tone(L, k & ~sh(k, 0, 2), 6); tone(L, k & (L.yy > 28), 3); q = k & sh(k, 0, -4) & ~sh(k, 0, -5) & (L.xx.astype(int) % 4 < 2); step(L, q, -2)
    tube(L, [(240, 28, 11), (240, 46, 10), (240, 66, 13)], SK, 3, .8, (0, -1))
    F = dict(thumb=[(228, 72, 7), (213, 90, 6.6), (203, 114, 5.4), (197, 138, 4.8), (195, 150, 4)], a=[(228, 100, 6.6), (222, 132, 5.2), (218, 163, 4.7), (215, 190, 4.4), (215, 196, 3.6)], b=[(237, 104, 6.6), (235, 139, 5.3), (234, 172, 4.8), (233, 200, 4.4), (233, 206, 3.6)], c=[(247, 102, 6.6), (251, 135, 5.2), (252, 168, 4.7), (253, 194, 4.3), (253, 200, 3.6)], d=[(256, 94, 6), (266, 122, 4.6), (271, 148, 4.2), (274, 168, 3.9), (274, 173, 3.2)])
    F = {n: [(x, 100 + (y - 100) * .85 if y > 100 else y, r) for x, y, r in q] for n, q in F.items()}   # they end inside the low pane
    for q in F.values(): tube(L, q, SK, 4, .7, (-.3, -.9))
    b = shape(L, [(230, 56), (250, 56), (259, 72), (263, 90), (259, 106), (243, 113), (226, 108), (218, 92), (221, 72)]); w = b & (L.yy < 98); L.put(grow(w) & ~w & (L.yy < 94), 'void', S(2)); L.put(b, SK, S(4))
    skin = (L.m == MATS[SK]) & (press > 0); tone(L, b & (L.yy < 68), 3); d = lambda *e: tone(L, L.ell(*e) & skin, 5)   # where the skin is pressed flat against the glass it turns lighter
    d(228, 84, 7, 13); d(252, 88, 7, 14); d(240, 102, 18, 5)
    for q in F.values():
        (x, y, r), n, m = q[-1], q[-3], q[1]; d(x, y - 5, r, 9); d((n[0] + q[-2][0]) / 2, (n[1] + q[-2][1]) / 2 - 3, 2, 5); d((n[0] + m[0]) / 2, (n[1] + m[1]) / 2, 2.6, 9)
        for X, Yy, r_ in (m, n): step(L, L.line([(X - r_ + 1, Yy + 1), (X + r_ - 1, Yy + 1)], 1) & skin, -2); step(L, L.line([(X - r_ + 2, Yy + 3), (X + r_ - 2, Yy + 3)], 1) & skin, -1)
    for p in ([(221, 94), (231, 84), (238, 70), (239, 60)], [(224, 100), (240, 92), (258, 95)], [(231, 81), (245, 83), (260, 86)]): step(L, strand(L, p) & skin, -2)   # the lines of the palm
    return ink(L)
def hand_glass(): return _hand().copy()

# ================================================================== in her chair, seen from any side. exch_now's chair is computed from its plan, so further turns are drawn the same way
YAW = (24, 34, 45, 57, 69, 82, 95, 108, 120, 132, 143, 153, 162, 170, 176, 180)   # degrees; 0 = her back to us, 180 = her front
N0 = len(xn.TURN); xn.TURN = tuple(xn.TURN) + YAW   # indexes 0..3 of its owner stay what they are
def band(L, pts, w, mat, n):   # a limb of even width in the light from above left
    k = part(L, lock(L, pts, w, 1, 1), mat, n); tone(L, k & ~sh(k, 2, 2), n + 1); tone(L, k & ~sh(k, -2, -1), n - 1); return k
def seated_in(j, z=1., x=240, y=236, cables=2):   # YAW[j]; z, x, y as in exch_now.spot
    k0 = N0 + j; a = np.radians(YAW[j]); L = xn._chair(k0, 0 if YAW[j] > 100 else cables, z, x, y).copy(); f = -np.cos(a); s_ = np.sin(a)   # f = how much of her front we see
    if YAW[j] < 50: return L, Layer()
    P = lambda u, v, w: xn.spot(k0, -u, v, w, z, x, y); F = Layer(); mat = ed.DRESS[0]
    w_ = lambda a_, b_: np.hypot(a_ * f, b_ * s_); m = P(0, 0, 0)[0]; Yv = lambda v: P(0, v, 0)[1]; q = lambda a_, b_, v: [(m - z * w_(a_, b_), Yv(v)), (m + z * w_(a_, b_), Yv(v))]
    nx, ny = P(0, 130, 2); hx, hy = P(0, 172, 10 + 16 * s_); R = 27 * z; sq = max(.10, f)
    part(F, F.ell(hx - 9 * z * s_, hy - 2 * z, R * (1.24 - .05 * s_), R * 1.25) | F.poly([(hx - 9 * z * s_ - R * 1.2, hy), (hx - 9 * z * s_ + R * 1.2 * (1 - .4 * s_), hy), (nx + 22 * z * (1 - .6 * s_), ny + 26 * z), (nx - 30 * z, ny + 26 * z)]), 'void', 3)   # hair behind
    rows = [q(13, 11, 132), q(33, 16, 124), q(38, 18, 110), q(31, 19, 78), q(25, 18, 48), q(34, 24, 20), q(38, 26, 2)]
    k = part(F, shape(F, [r[0] for r in rows] + [r[1] for r in rows[::-1]]), mat, 2); tone(F, k & (F.xx < m - .45 * z * w_(36, 18) - .12 * (F.yy - Yv(80))), 3); tone(F, k & (F.xx > m + .55 * z * w_(36, 18)), 1)
    mid = m + 12 * z * s_   # the row of buttons down her front, and folds that run to the waist
    for u in (-24, -14, 13, 23): q = lock(F, [(mid + u * f * z, Yv(112)), (mid + u * .72 * f * z, Yv(80)), (mid + u * .8 * f * z, Yv(46))], 4 * z, 0, .3) & k; step(F, q, -1); step(F, sh(q, -1, 0) & k & ~q, 1)
    if f > .25:
        for v in (106, 92, 78, 64): q = F.ell(round(mid), round(Yv(v)), 1.7 * z, 1.7 * z); L_ = grow(q) & ~q; F.put(L_, 'void', S(3)); F.put(q, 'white', S(5))
    for sd in (-1, 1): band(F, [P(sd * 35, 117, 0), P(sd * 41, 92, 3), P(sd * 42, 64, 10), P(sd * 36, 46, 24)], 13 * z, mat, 2)   # upper arms
    kx, kn = P(0, 14, 62); hx_, hp = P(0, 16, 0); wk, wh = max(17, 32 * abs(f)) * z, w_(38, 26) * z   # lap, knees, and the skirt that falls from them
    k = F.ell(hx_, hp + 2 * z, wh, 11 * z) | F.poly([(hx_ - wh, hp), (hx_ + wh, hp), (kx + wk * 1.1, kn), (kx + wk * 1.1, kn + 12 * z), (kx - wk * 1.1, kn + 12 * z)]) | shape(F, [(kx - wk * .9, kn - 6 * z), (kx + wk * .9, kn - 6 * z), (kx + wk * 1.12, kn + 5 * z), (kx + wk * 1.16, kn + 40 * z), (kx + wk * 1.3, kn + 110 * z), (kx - wk * 1.3, kn + 110 * z), (kx - wk * 1.16, kn + 40 * z), (kx - wk * 1.12, kn + 5 * z)]); part(F, k, mat, 2); g = k & (F.yy < kn + 1 * z); tone(F, g, 3)
    for sd in (-1, 1): tone(F, k & F.ell(kx + sd * wk * .5, kn - 1 * z, wk * .42, 5 * z), 4 if sd < 0 else 3)
    for i in range(-3, 4): q = F.line([(kx + i * wk * .3, kn + (9 + 3 * (i % 2)) * z), (kx + i * wk * .36, kn + 110 * z)], 1) & k; step(F, q, -1); step(F, sh(q, 1, 0) & k, 1)
    step(F, k & F.line([(hx_, hp), (kx, kn + 4 * z)], 1), -1)
    for sd in (1, -1):   # forearms come in to the folded hands
        band(F, [P(sd * 41, 60, 10), P(sd * 32, 41, 32), P(sd * 16, 31, 46)], 12 * z, mat, 3); part(F, F.line([P(sd * 17, 31, 45), P(sd * 12, 30, 48)], max(2, round(11 * z))), 'white', 6)
    hands(F, *P(0, 29, 50), 1.25 * z * max(.55, abs(f)))
    hx, hy = P(0, 172, 10 + 16 * s_)
    band(F, [(hx - 4 * z * s_, hy + R * .8), (nx, ny - 2 * z), (nx, ny + 4 * z)], 8 * z, SK, 3)
    if f > .12: ed.collar(F, lambda u, c: (nx + (u * f + 9 * s_) * z * .44, ny + (c - 190) * z * .44), .44 * z)
    else: part(F, F.poly([(nx - 8 * z, ny - 4 * z), (nx + 15 * z, ny - 2 * z), (nx + 17 * z, ny + 8 * z), (nx - 9 * z, ny + 5 * z)]), 'white', 5)
    if f > -.05: dial(F, hx + R * .62 * s_, hy, R, 0, 0, sq)
    for i in range(9):   # hair that falls forward over the shoulders, both sides of the dial
        for sd in (-1, 1):
            if sd > 0 and s_ > .35: continue
            u = i / 8; o = (R * (.97 + .3 * u)) * 1; b_ = hx - 6 * z * s_ * (sd < 0)
            cable(F, [(hx - 8 * z * s_ + sd * 2, hy - R * (1.22 - .05 * u)), (b_ + sd * o * .72, hy - R * .93), (b_ + sd * o * 1.02, hy - R * .1), (b_ + sd * o * (.96 + .03 * np.sin(i * 2)), hy + R * .9), (nx + sd * z * (26 + 11 * u), ny + 14 * z), (nx + sd * z * (25 + 12 * u + 3 * np.sin(i * 1.9)), ny + z * (60 + 34 * np.sin(i * 2.3 + sd)))], 2 if i % 3 else 3, 2 + i % 2, 5)
    occ = np.zeros(L.m.shape, bool)   # the wing of the chair that stands between her and us
    if YAW[j] < 176:
        for A, B in zip(xn.SHELL, xn.SHELL[1:]):
            pa, pb = [xn.spot(k0, c[0], c[2], c[1], z, x, y) for c in (A, B)]
            if pb[0] > pa[0] + .01: occ |= L.poly([pa, pb, xn.spot(k0, B[0], -26, B[1], z, x, y), xn.spot(k0, A[0], -26, A[1], z, x, y)])
        occ |= sh(occ, 2, 0) | sh(occ, 0, -3) | sh(occ, 2, -4)
    F.m[occ] = 0
    if YAW[j] > 165:   # from the front the rail and the edges of the wings stand against the dark
        e = [P(-80, v, 40) for v in (-26, 60, 158)] + [P(q[0], q[2] + 2, q[1]) for q in xn.SHELL[1:-1]] + [P(80, v, 40) for v in (158, 60, -26)]; q = L.line(e, max(2, round(7 * z))); L.put(grow(q) & ~q, 'void', S(1)); L.put(q, 'wood2', S(3)); L.put(q & ~sh(q, 1, 1), 'wood2', S(5))
    return L, F
_s = {}
def seat_at(j):
    if j not in _s: _s[j] = seated_in(j)
    return _s[j]
@lru_cache(None)
def _sitting(): return merge(*seated_in(len(YAW) - 1, xn.ROOM['chair'][2], *xn.ROOM['chair'][:2]))
def sitting(): return _sitting().copy()

# ================================================================== places
def dust(img, t, m=None, n=46, seed=11): return xn.motes(img, t, m, n, seed)
@lru_cache(None)
def roots():   # her cables, from behind her up into the holes, the same on both sides
    L = Layer()
    for i, (x, y) in enumerate(((300, 26), (320, 82), (360, 54), (380, 138), (440, 26), (440, 110), (460, 166), (340, 166), (340, -2), (380, -2), (460, 54))):
        for sd in (-1, 1):
            X = C + sd * (x - C); q = L.rect(X - 2, y - 5, 5, 11); L.put(grow(q), 'void', S(1)); L.put(q, 'metal', S(3)); L.put(L.rect(X - 1, y - 5, 1, 11), 'metal', S(5))
            xn.cable(L, [(X, y + 6), (X - sd * 3, y + 24), (X - sd * (22 + i * 3), y + 52 + 5 * (i % 3)), (C + sd * (92 - i * 2), 190 + 4 * i), (C + sd * 66, 262)], 3 + i % 3, i)
    return L
@lru_cache(None)
def chair_near():   # the wing chair behind her, near by: only its padded back and the wings show
    L = Layer(); k = part(L, shape(L, [(C - 132, 330), (C - 130, 150), (C - 128, 60), (C - 112, 16), (C - 64, 2), (C, -10), (C + 64, 2), (C + 112, 16), (C + 128, 60), (C + 130, 150), (C + 132, 330)]), 'plum', 2); u = np.abs(L.xx - C)
    n = blobs(L.m.shape, 5, 24, 2); L.put(k, 'plum', np.clip(.26 + .05 * n - .0012 * np.maximum(0, L.yy - 60) + .10 * (u > 104), .08, 1)); step(L, k & (np.abs(u - 104) < 1), -2)
    e = k & ~(sh(k, 0, 5) & sh(k, 5, 0) & sh(k, -5, 0)); L.put(e, 'wood2', S(2)); L.put(k & ~sh(k, 0, 2), 'wood2', S(4)); q = sh(k, 0, 9) & sh(k, 9, 0) & sh(k, -9, 0); q = q & ~(sh(q, 0, 1) & sh(q, 1, 0) & sh(q, -1, 0)); L.put(q & ((L.xx + L.yy).astype(int) % 5 < 2), 'metal', S(4))
    for y, o in ((30, 0), (62, 1), (94, 0), (126, 1), (158, 0), (190, 1)):
        for x in range(-96 + 16 * o, 97, 32): L.put(L.ell(C + x, y, 3, 2.6) & k, 'plum', S(1)); L.put(L.rect(C + x, y - 1, 1, 1), 'plum', S(4))
    return L
def dialled(img, ang, lit_, cx=C, cy=CY, R=R0, a=1.):   # amber from the holes on everything near them
    for i in range(int(np.ceil(lit_))):
        k = min(1, lit_ - i); r = np.radians(HOLES[i] + ang); img = bloom(img, cx + .6 * R * np.sin(r), cy - .6 * R * np.cos(r), R * .42, (255, 176, 70), .30 * k * a, 4)
    return img
def front(img, parts, k=.3):   # she stands out of the blue room: her own, paler light
    m = np.zeros((H, W), bool)
    for L, dx, dy, _ in parts: m |= L.m[PAD - dy:PAD - dy + H, PAD - dx:PAD - dx + W] > 0
    return np.where(m[..., None], xn.night(compose(parts), k), img)
FALL = np.clip(1.15 - np.hypot((XX - C) / 300, (YY - 70) / 210), .1, 1).astype(np.float32)   # the light stands over her

# ================================================================== chapter 9
def c9_turn(t, T, c):   # the chair turns the rest of the way, without a sound and without a hurry
    a = YAW[0] + (180 - YAW[0]) * float(ease((t / T - .07) / .74)); j = max(i for i, q in enumerate(YAW) if q <= a + .5)
    img = xn.near_board(t, light=.6 - .25 * float(ease((t / T - .3) / .6)), parts=[(seat_at(j)[0], 0, 0, .9 + .3 * FALL)]); return dust(front(img, [(seat_at(j)[1], 0, 0, .8 + .24 * FALL)], .42), t, FALL * .4, 20)
@lru_cache(None)
def stray():   # one cable that has come out of its place. It sinks, slowly
    L = Layer(); cable(L, [(C - 30, -30), (C - 72, -4), (C - 98, 30), (C - 103, 70), (C - 101, 112), (C - 103, 148)], 3, 3); plug(L, C - 103, 149); return L
def c9_face(t, T, c):   # she has turned round. Nothing moves; only the room behind her goes darker, and one loose cable sinks
    k = float(ease(t / T)); d = 1 - .62 * k; img = xn.near_board(t, light=.35 - .3 * k, parts=[(roots(), 0, 0, d), (chair_near(), 0, 0, d * (.6 + .6 * FALL)), (stray(), 0, round(18 * k), 1 - .2 * k)]); return dust(front(img, big_parts(light=1. + .05 * k)), t, FALL * .7, 24)

# ---- the dial very near
@lru_cache(None)
def curtain(cx, cy, R):   # her hair on both sides of a dial of any size, and over its upper edge
    B, F = Layer(), Layer(); B.put(B.ell(cx, cy, R * 1.5, R * 1.4) | B.rect(cx - R * 1.5, cy, R * 3, 400), 'void', S(2))
    for i in range(22):
        for sd in (-1, 1): u = i / 21; o = R * (1.02 + .78 * u); cable(B, [(cx + sd * 3, cy - R * (1.15 + .2 * u)), (cx + sd * o * .62, cy - R * (.98 + .12 * u)), (cx + sd * o, cy - R * .35), (cx + sd * o * (1.02 + .02 * np.sin(i * 2)), cy + R * .5), (cx + sd * o * (.96 + .03 * np.sin(i * 1.3)), cy + R * 2.7)], 4 + i % 3, 2 + (i % 2))
    for i in range(6):
        for sd in (-1, 1): o = R * (1.0 + .05 * i); cable(F, [(cx + sd * 2, cy - R * (1.02 + .03 * i)), (cx + sd * o * .55, cy - R * (.92 + .03 * i)), (cx + sd * o * .97, cy - R * .30), (cx + sd * o * 1.01, cy + R * .4), (cx + sd * o * (.95 + .05 * np.sin(i * 2)), cy + R * 2.7)], 5 + i % 2, 2 + (i % 2))
    return B, F
@lru_cache(40)
def near_dial(ang, glow, cx, cy, R): L = Layer(); dial(L, cx, cy, R, ang, glow); return L
def wound(t, a):   # the wheel: a listening pause, wound right round (270 degrees), and slowly back, one hole at a time. a = when the voice begins
    u = t / a
    if u < .20: return 0.
    if u < .42: return 270 * float(ease((u - .20) / .20))
    n = (u - .46) / .054; i = np.floor(n); return float(np.clip(270 - 27 * (i + ease((n - i) / .45)), 0, 270)) if n > 0 else 270.
def c9_dial(t, T, c):
    a = c.on(72); g = round(wound(t, a) / 3) * 3 if t < a else (0, 3, 6)[c.mouth(72, t)]; dy = 0 if t < a else round(3 * float(ease((t - a) / 1.2)))   # then it speaks through her: small clicks of the wheel, and she bends a little nearer
    B, F = curtain(C, 104, 98); img = front(xn.near_board(t, light=.1), [(B, 0, dy, .9), (near_dial(g, 0, C, 104, 98), 0, dy, 1.02), (F, 0, dy, 1)]); return dust(img, t, FALL * .5, 26)

# ================================================================== chapter 10
AX, AY, AR = 296, 106, 96
@lru_cache(None)
def held(): return lift(ed._w.phone_hold(), 82, -168)   # his hand holds the receiver out to her
def c10_amber(t, T, c):   # hello? And one hole after the other begins to glow
    n = float(np.clip((t / T - .16) / .066, 0, 10)); B, F = curtain(AX, AY, AR); q = round(n * 4) / 4
    x = round(-20 + 20 * float(ease(t / T / .3))); img = front(xn.near_board(t, light=.1, dx=-8), [(B, 0, 0, .9), (near_dial(0, q, AX, AY, AR), 0, 0, 1), (F, 0, 0, 1), (held(), x, -x // 2, .72 + .034 * n)], .3 - .02 * n); return dust(dialled(img, 0, q, AX, AY, AR), t, FALL * .5, 26)
FL = 206   # floor line of the low picture
@lru_cache(None)
def low_room():
    L = Layer(); g = streaks(L.m.shape, 3, 6, 24); gv = streaks(L.m.shape, 4, 5, 26, 0); n = blobs(L.m.shape, 6, 34, 3); r = np.random.default_rng(3)
    L.put(L.m == 0, 'near', np.clip(.34 + .05 * n + .02 * g, 0, 1))   # the lowest rows of the dead board
    for y in (-2, 26, 54):
        L.put(L.rect(-30, y + 21, 540, 1), 'metal', S(2)); L.put(L.rect(-30, y + 22, 540, 1) & (g > -.3), 'white', S(2))
        for x in range(-20, 500, 20):
            L.put(L.ell(x, y, 3.6, 3.6), 'metal', S(2)); L.put(L.ell(x, y, 2.4, 2.4), 'white', S(2)); L.put(L.rect(x, y - 2, 1, 1), 'white', S(5 if r.random() < .5 else 4)); q = L.ell(x, y + 12, 4.2, 4.2); L.put(q, 'metal', S(3)); L.put(q & ~sh(q, 0, 1), 'metal', S(5)); L.put(L.ell(x, y + 12, 2.6, 2.6), 'void', S(0))
    k = L.yy >= 96; L.put(k, 'wood2', np.clip(.27 + .04 * gv + .04 * n, 0, 1)); L.put(L.rect(-30, 92, 540, 6), 'wood2', S(4)); L.put(L.rect(-30, 92, 540, 1), 'white', S(3)); L.put(L.rect(-30, 98, 540, 2), 'void', S(1))
    for x in range(-14, 480, 84): q = L.rect(x, 110, 70, 78); step(L, q, -.6); L.rim(q, 1, 1, .16, -.08); q = L.rect(x + 27, 126, 16, 3); L.put(q, 'metal', S(4)); L.put(sh(q, 0, 2) & ~q, 'void', S(1))
    k = L.yy >= FL; d = np.maximum(1, L.yy - 120); u = (L.xx - C) / d * 3.2; p = np.floor(u).astype(int); L.put(k, 'wood2', np.clip(.36 + .035 * ((p * 7919) % 5 - 2) + .04 * g + .05 * n, 0, 1)); L.add(k & (u - p < 3.2 / d), -.18); L.put(L.rect(-30, FL - 3, 540, 3), 'void', S(1)); return L
@lru_cache(None)
def low_chair():
    L = xn._chair(N0 + len(YAW) - 1, 0, 1.25, C, 132).copy(); k = part(L, L.rect(C - 8, 164, 16, FL - 160), 'metal', 2); tone(L, k & (L.xx < C - 3), 4)
    for sd in (-1, 1): k = part(L, lock(L, [(C, FL - 8), (C + sd * 34, FL - 3), (C + sd * 62, FL + 9)], 8, .6, 1), 'wood2', 2); tone(L, k & ~sh(k, 0, 1), 4)
    return L
@lru_cache(None)
def legs():   # what the hem uncovers: dark stockings, too long, and two neat shoes side by side
    L = Layer()
    for sd in (1, -1):
        x = C + sd * 12; k = part(L, L.poly([(x - 8, -40), (x + 8, -40), (x + 7, 60), (x + 8, 110), (x + 5, 170), (x + 4, FL - 4), (x - 4, FL - 4), (x - 5, 170), (x - 8, 110), (x - 7, 60)]), 'coat', 4); tone(L, k & (L.xx < x - 2), 5); tone(L, k & (L.xx > x + 3), 3); L.put(k & (L.xx == x - 4) & (L.yy.astype(int) % 7 < 5), 'sky', S(4))
        k = part(L, shape(L, [(x - 6, FL - 8), (x + 6, FL - 8), (x + 9, FL + 4), (x + 8, FL + 14), (x, FL + 18), (x - 8, FL + 14), (x - 9, FL + 4)]), 'void', 6); tone(L, k & L.ell(x - 2, FL + 9, 4, 5), 7); L.put(L.ell(x - 2, FL + 9, 2, 3), 'sky', S(5)); L.put(L.ell(x, FL - 3, 4.5, 3), 'coat', S(4)); L.put(L.line([(x - 7, FL), (x + 7, FL)], 2), 'void', S(5)); L.put(L.rect(x + sd * 5 - 1, FL - 1, 2, 2), 'glow', S(4))
    return L
def pleats(L, k, y0, y1):
    for i in range(-8, 9):
        X_ = lambda y: C + i * (5.1 + .005 * (y + 24)); q = L.line([(X_(y0), y0), (X_(y1), y1)], 1) & k; step(L, q, -1); step(L, sh(q, 1, 0) & k, 1); step(L, sh(q, -1, 0) & k & (i % 2 == 0), -1)
@lru_cache(None)
def skirt():   # the long skirt, straight down
    L = Layer(); k = part(L, L.poly([(C - 44, -30), (C + 44, -30), (C + 55, 198), (C + 50, 201), (C - 50, 201), (C - 55, 198)]), ed.DRESS[0], 2); tone(L, k & (L.xx < C - 26), 3); tone(L, k & (L.xx > C + 34), 1); pleats(L, k, -24, 202)
    step(L, k & (L.yy > 191), -1); L.put(k & (L.yy == 194) & (L.xx.astype(int) % 4 < 2), 'white', S(4)); return L
@lru_cache(None)
def rising():   # what goes up with her, painted as she sits: collar, folded hands, two knees
    L = Layer(); mat = ed.DRESS[0]
    k = part(L, shape(L, [(C - 30, -40), (C + 30, -40), (C + 64, -14), (C + 62, 24), (C + 44, 72), (C + 50, 112), (C - 50, 112), (C - 44, 72), (C - 62, 24), (C - 64, -14)]), mat, 2); tone(L, k & (L.xx < C - 26), 3); tone(L, k & (L.xx > C + 30), 1)
    for a in (-36, -20, 20, 36): q = lock(L, [(C + a, 20), (C + a * .8, 60), (C + a * .9, 110)], 6, 0, .3) & k; step(L, q, -1); step(L, sh(q, -2, 0) & k & ~q, 1)
    for y in (44, 60, 76): part(L, L.ell(C, y, 3, 3), 'white', 4); L.put(L.rect(C - 1, y - 1, 1, 1), 'white', S(7))
    sk = L.poly(crv([(C - 56, 112), (C - 42, 100), (C, 105), (C + 42, 100), (C + 50, 112), (C + 53, 140)], False) + [(C + 54, 178), (C - 54, 178)] + crv([(C - 53, 140), (C - 50, 112)], False)); L.put(grow(sk) & ~sk & (L.yy < 178), 'void', S(2)); L.put(sk, mat, S(2)); tone(L, sk & (L.xx < C - 26), 3); tone(L, sk & (L.xx > C + 34), 1)
    fade = sk & ((178 - L.yy) / 22 < _bay(L)); pleats(L, sk, 148, 178); tone(L, sk & (L.yy < 150), 3); step(L, sk & (L.yy > 153) & (L.yy < 166) & (np.abs(L.xx - C) < 50), -1)
    for sd in (-1, 1): tone(L, sk & L.ell(C + sd * 26, 146, 22, 5), 4 if sd < 0 else 3)
    step(L, sk & (np.abs(L.xx - C) < 2) & (L.yy > 108), -1); L.m[fade] = 0
    for sd in (1, -1):   # sleeves, cuffs, hands in her lap
        band(L, [(C + sd * 60, -12), (C + sd * 66, 40), (C + sd * 63, 88), (C + sd * 44, 112), (C + sd * 30, 118)], 18, mat, 3 if sd < 0 else 2); k = part(L, L.poly([(C + sd * 37, 103), (C + sd * 26, 107), (C + sd * 27, 127), (C + sd * 39, 131)]), 'white', 6 if sd < 0 else 5); tone(L, k & ~sh(k, 0, 1), 7)
    for sd, d in ((1, 0), (-1, 1)):   # one hand laid over the other, long fingers side by side
        k = part(L, shape(L, [(C + sd * 28, 110), (C + sd * 14, 107), (C + sd * 2, 109), (C - sd * 3, 116), (C + sd * 2, 124), (C + sd * 14, 127), (C + sd * 28, 125)]), SK, 3 + d); tone(L, k & ~sh(k, 0, 2), 4 + d)
        for y0, y1, x1 in ((123.5, 125.5, 17), (119.5, 122, 25), (115, 118, 27), (110.8, 113.5, 23)):
            q = part(L, lock(L, [(C + sd * 5, y0), (C - sd * 8, y0 - 1.4), (C - sd * x1, y1)], 4.6, .75, 1), SK, 3 + d); tone(L, q & ~sh(q, 0, 1), 5 + d); tone(L, L.rect(round(C - sd * x1) - 1, round(y1) - 1, 3, 2) & q, 6)
            tone(L, L.rect(C + sd * 5 - 2, round(y0) - 2, 4, 3), 5 + d)
    ed.collar(L, ed.frame(1., C, 0), 1.)
    for i in range(9):
        for sd in (-1, 1): cable(L, [(C + sd * (34 + 2.4 * i), -40), (C + sd * (42 + 2.4 * i), 6), (C + sd * (43 + 2.4 * i + 3 * np.sin(i * 2)), 50), (C + sd * (42 + 2.2 * i + 4 * np.sin(i * 1.4)), 78 + 22 * np.sin(i * 2.1 + sd))], 3 + i % 2, 2 + i % 2)
    return L
def _bay(L): return np.tile(BAYER[:4, :4], (L.m.shape[0] // 4 + 1, L.m.shape[1] // 4 + 1))[:L.m.shape[0], :L.m.shape[1]]
DROPS = [(56, 1, 232, .10), (398, 0, 250, .20), (128, 1, 222, .285), (344, 1, 226, .37), (24, 0, 256, .45), (436, 1, 220, .52), (170, 0, 246, .59), (310, 0, 238, .655), (92, 1, 260, .72), (376, 1, 262, .785), (150, 0, 224, .845), (420, 0, 236, .90)]   # x, thick, floor y, when it lets go (part of T)
def fallen(L, x, th, fy, u):   # a cable u seconds after it let go: the plug first, then its long tail lays itself down in loops
    y = -30 + 520 * u * u; w = 3 + th
    if y < fy - 16: cable(L, [(x, -40), (x + 1, max(-30, y / 2)), (x, y)], w, 3); plug(L, x, y); return
    v = u - np.sqrt((fy + 14) / 520); top = -40 + 620 * max(0, v - .12) ** 2; k = min(1, max(0, v - .05) / .55); sd = 1 if th else -1
    cable(L, [(x + sd * 9, fy - 1)] + [(x + sd * (4 + (17 + q) * np.cos(q * 1.25)), fy - 1 + 5.4 * np.sin(q * 1.25)) for q in range(1, 2 + int(9 * k))], w, 3)
    if top < fy - 12: cable(L, [(x + sd * 6, fy - 2), (x + sd * 2, (top + fy) / 2), (x, top)], w, 3)
    plug(L, x + sd * 9, fy - 1 - max(0, .25 - v) * 14, 90 * sd)
@lru_cache(None)
def _lying(ds, front):   # the cables that have come to rest
    L = Layer(); [fallen(L, x, th, fy, 9.) for x, th, fy, _ in ds if (fy > 224) == bool(front)]; return L
def c10_rise(t, T, c):   # low and still: she gets up, and she does not stop getting up. The cables let go of the board one by one
    k = float(ease((t / T - .08) / .86)); up_ = round(230 * k); hem = round(88 * max(0, k - .22) / .78); lies = tuple(d for d in DROPS if t - d[3] * T > np.sqrt((d[2] + 14) / 520) + .8); A, B = _lying(lies, 0).copy(), _lying(lies, 1).copy()   # behind her, in front of her
    for x, th, fy, f in DROPS:
        if t > f * T and (x, th, fy, f) not in lies: fallen(B if fy > 224 else A, x, th, fy, t - f * T)
    s_ = np.clip(1 - np.hypot((XX - C) / 95, (YY - FL - 10) / 16), 0, 1); li = (.42 + .55 * FALL) * (1 - .5 * s_)
    img = compose([(low_room(), 0, 0, li), (low_chair(), 0, 0, .95), (A, 0, 0, .9), (legs(), 0, 0, .95), (place(skirt(), 0, -hem), 0, 0, 1.), (place(rising(), 0, -up_), 0, 0, 1.), (B, 0, 0, 1.)]); return dust(xn.night(img, .5), t, FALL * .7)

# ================================================================== at the glass
@lru_cache(None)
def fogged():   # the night outside, near the glass: soft fog with a trace of trunks
    L = Layer(); n = blobs(L.m.shape, 31, 70, 3); L.put(L.m == 0, 'fog2', np.clip(.40 + .10 * n - .0011 * np.abs(L.yy - 120), 0, 1))
    for x, w, n in ((30, 26, .30), (66, 11, .37), (414, 13, .36), (450, 24, .29)): pbox.P.trunk(L, x, -PAD, H + PAD, w, 'fog2', x, n, -1, x % 9 - 4)
    return L
@lru_cache(None)
def frame_():   # red glazing bars seen from inside, warm from the lamp in the roof
    L = Layer(); k = L.rect(-PAD, -PAD, W + 2 * PAD, PAD + 8) | L.rect(-PAD, 215, W + 2 * PAD, 15) | L.rect(78, -PAD, 15, H + 2 * PAD) | L.rect(387, -PAD, 15, H + 2 * PAD); L.put(k, 'red', S(4)); pbox._wear(L, k, 'now', 51, 22)   # the same old paint as in pbox's low pane
    for d, n in ((0, .20), (1, .08)): L.add(k & (sh(k, 0, d) if d else k) & ~sh(k, 0, d + 1), n)
    L.add(k & ~sh(k, 0, -1), -.2); L.add(k & ~sh(k, 1, 0) & (L.xx > C), .12); L.add(k & ~sh(k, -1, 0) & (L.xx < C), .12); e = grow(k) & ~k; L.put(e, 'void', S(2))
    for x in (85, 394): L.put(L.ell(x, 222, 3, 3), 'metal', S(4)); L.put(L.rect(x - 2, 222, 4, 1), 'void', S(1))
    return L
def panes_shine(img):   # the lamp above, mirrored in the glass: two slanted bands
    q = XX + YY * .55; k = ((q > 118) & (q < 140) | (q > 147) & (q < 153)) & (XX > 92) & (XX < 388) & (YY < 216); a = (BAYER < .5) * .10 + .05; return np.where(k[..., None], img + (np.array((190, 214, 214)) - img) * a[..., None], img).astype(np.uint8)
@lru_cache(None)
def hunched():   # bent down to the pane: the shoulders stand higher than the chin
    L = Layer(); k = part(L, shape(L, [(C, -40), (C - 90, -20), (C - 136, 30), (C - 150, 110), (C - 146, 320), (C + 146, 320), (C + 150, 110), (C + 136, 30), (C + 90, -20)]), ed.DRESS[0], 2); tone(L, k & (L.xx < C - 96), 3); tone(L, k & (L.xx > C + 100), 1)
    for a in (-128, -112, 112, 128): q = lock(L, [(C + a, 20), (C + a * 1.03, 110), (C + a, 250)], 7, 0, .3) & k; step(L, q, -1); step(L, sh(q, -2, 0) & k & ~q, 1)
    ed.collar(L, ed.frame(1.05, C, 178), 1.05); return L
def breath_on(img, x, y, r, k, clear=None):   # a patch of mist on the pane, in hard steps; clear = mask that was wiped free
    d = np.clip(1 - np.hypot((XX - x) / r, (YY - y) / (r * .8)), 0, 1) * k; d = np.floor(np.clip(d * 1.5, 0, 1) * 4 + BAYER * .9) / 4 * .42
    if clear is not None: d = np.where(clear, 0, d)
    return (img + (np.array((156, 184, 190)) - img) * d[..., None]).astype(np.uint8)
def at_glass(t, ang=0, dx=0):   # her dial against the pane, seen from inside the box
    B, F = curtain(C, 98, 76); P = [(hunched(), dx, 0, .62), (B, dx, 0, .85), (near_dial(ang, 0, C, 98, 76), dx, 0, .96), (F, dx, 0, .9)]
    return fog(xn.night(compose([(fogged(), round(6 * np.sin(t * .3)), 0, 1)] + P), .35), t, .8, 128)
def finish(img, t): return over(panes_shine(img), [(frame_(), 0, 0, .86 + .05 * np.sin(t * 7) * np.sin(t * 1.3))])
def c11_bent(t, T, c):   # she listens at the glass; the frightened voice comes out of her
    return finish(breath_on(at_glass(t, (0, 3, 6)[c.mouth(86, t)]), C, 160, 58, .78 + .22 * np.sin(t * 1.5)), t)
@lru_cache(None)
def finger():   # one long finger against the pane, the pad pressed flat; the rest of the hand is folded behind it
    L = Layer(); tube(L, [(368, 320, 20), (362, 262, 19), (352, 226, 17)], SK, 3, .8, (-.3, -.9))
    for x, y in ((374, 196), (366, 200), (357, 203)): tube(L, [(x, y + 26, 7), (x + 1, y + 6, 7), (x - 1, y, 6)], SK, 3, .8, (-.4, -.8))
    tube(L, [(338, 222, 8), (331, 206, 6.4), (330, 194, 5.2)], SK, 3, .8, (-.4, -.8)); tube(L, [(346, 214, 8), (344, 178, 6.4), (341, 142, 5.8), (340, 112, 5.4), (340, 104, 4.8)], SK, 4, .8, (-.4, -.6))
    skin = L.m == MATS[SK]; tone(L, L.ell(340, 110, 4, 8) & skin, 5); tone(L, L.ell(340, 110, 2.6, 5) & skin, 6); tone(L, L.ell(342, 146, 3, 9) & skin, 5)
    for y, x in ((128, 340), (163, 343)): step(L, L.line([(x - 4, y), (x + 5, y)], 1) & skin, -2); step(L, L.line([(x - 3, y + 2), (x + 4, y + 2)], 1) & skin, -1)
    return ink(L)
def c11_finger(t, T, c):   # that one was Edith, too. The finger draws one short line down through the mist, and rests
    dy = round(22 * float(ease((t - c.word(88, 6)) / (T * .42)))); img = at_glass(t, 0, -20); line = (np.abs(XX - 340) < 4) & (YY > 98) & (YY < 104 + dy)
    img = over(img, [(finger(), 0, dy, .92)]); return finish(breath_on(img, 340, 116, 66, 1.25 - .12 * np.sin(t * 1.3), line | (finger().m[PAD - dy:PAD - dy + H, PAD:PAD + W] > 0)), t)
def c10_hand(t, T, c):   # out of the fog, and very gently down on the glass, over the small one
    a = float(ease((t / T - .12) / .50)); on = t / T > .62; dy = -round(70 * (1 - a)) - (0 if on else 2); q = t - T + 7; far = pbox.lowglass_back(q)   # q: pbox's c10_print goes on from second 7
    k = round(min(1, a * 1.15) * 16) / 16; img = (far + (over(far, [(place(_hand(int(on)), 0, dy), 0, 0, .70 + .3 * a)]).astype(np.float32) - far) * k).astype(np.uint8); return pbox.lowglass_front(fog(img, q, .9 - .4 * a, 60), q, .35 * float(ease((t / T - .72) / .25)))

if __name__ == '__main__':
    import time; O = '/tmp/claude-0/s/391580751063/scratchpad/op/dialop/'; b = Layer(); b.put(b.xx > -99, 'sky', .22)
    P = lambda *l: compose([(b, 0, 0, 1)] + [(merge((x, dx, 0)), 0, 0, 1) for x, dx in l]); t = time.time()
    v = [P((big(), 0)), P((standing(), -120), (sil(), 0), (sil(1, 1), 80), (sil(0, -2), 140)), P((bent(), 0)), P((hand_glass(), 0))]; print(time.time() - t)
    Image.fromarray(up(np.vstack([np.hstack(v[:2]), np.hstack(v[2:])]), 2)).save(O + 'all.png')
