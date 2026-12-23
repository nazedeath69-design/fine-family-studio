# The Operator: Edith's dress, collar and brooch, black cables for hair, and an old telephone dial where a face was. She is polite. She waits. Lit softly from above, so she is symmetrical.
#   big(dial=0, glow=0)      chest up, middle x 240, dial centre (240, 84) radius 60, brooch y 203. dial = degrees the wheel is wound (clockwise), glow = how many of the ten holes are lit amber (0..10, may be 3.5)
#   sitting()                whole, in her chair, from the front: middle x 240, crown y 62, shoes y 205
#   standing(h=214)          whole, hands folded, hem y 236, middle x 240, h px tall. Drawn new for every h, never resized
#   sil(h=2, face=0)         the same as a still silhouette for the woods; no dial (dial=1: a last bit of light on it). hem y 236, middle x 240; h 0, 1, 2 = 120, 155, 190 px tall, or any height in px; face: 0 to us, 1 / 2 turned a quarter / a half to the right, -1 / -2 to the left
#   bent(face=-1)            whole, bent low beside the phone box (outside(), x middle 240): dial at (287, 160), one hand on the glass, hem y 236, looks left
#   hand_glass()             the long grey hand flat on the OUTSIDE of the glass, fingers down, palm middle (240, 88), fingertips to y 192, the arm comes in from the top
#   dial(L, cx, cy, R, ang, glow, sq) paints the dial alone at any size
#   --- the hunt (23 Dec): with face=0, dark=1 she is black against the fog and shows no dial. NEVER flip() her: left foot shoe, right foot bare
#   walk(k, h=214, d=1, face=1, dark=0)   side view, k 0..8 = two steps, may be a fraction (drawn in eighths). Soles y 236, middle x 240, h px tall. d=1 to the right, -1 to the left. x = x0 + d * k * h / 16 keeps her feet still on the ground
#   walk_front(k, h=214, face=1, dark=0, glow=0)   towards us, same k, same anchor; let h grow slowly while she comes
#   turn_head(k, h=190, face=0, dark=1, front=0)   she stands, back to us, hands folded in front of her; k 0..4 = her head comes round, away .. to us. front=1: body to us. Feet y 236, middle x 240
#   hem_shoes(k=None, d=1, sink=0)   LARGE feet and hem, see its docstring
#   hand_floor(k)   LARGE, floor y 200: her long hand from the upper right, fingers to the left. k 0 hangs, 1 fingertips touch, 2 the fingers lie down, 3 flat. flip() is allowed here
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
def dial(L, cx, cy, R, ang=0, glow=0, sq=1., sv=1.):   # sq < 1: turned away, sv < 1: tipped down; the circles become ellipses
    L = Win(L, cx, cy, R + 4)
    E = lambda r, ox=0, oy=0: L.ell(cx + ox * sq, cy + oy, max(1, r * sq), max(1, r * sv))
    P = lambda a, r: (cx + r * np.sin(np.radians(a)) * sq, cy - r * np.cos(np.radians(a)) * sv)   # a = degrees from the top
    d = np.hypot((L.xx - cx) / max(sq, .05), (L.yy - cy) / sv) / R; up = (cy - L.yy) / R / sv; q = R / 62
    if R < 20:   # small figure: rim, face, ten dots
        k = part(L, E(R), 'void', 6); tone(L, k & (up > .5), 5, 'metal'); k = E(R * .84); L.put(k, 'pale', S(5)); tone(L, k & (up < 0), 4)
        for i, a in enumerate(HOLES):
            x, y = P(a + ang, R * .59); r = max(.9, R * .15); L.put(L.ell(round(x), round(y), max(.9, r * sq), max(.9, r * sv)), *(('glow', S(4), .7) if i < glow else ('void', S(1))))
        L.put(E(R * .27), 'pale', S(6)); return
    k = part(L, E(R), 'coat', 4)                                     # black bakelite ring
    tone(L, k & (d < .97) & (up > .35), 5); tone(L, k & (d < .95) & (d > .90) & (up > .62), 7, 'sky'); tone(L, k & (d < .96) & (d > .92) & (up < -.75), 6)
    L.put(E(R * .87), 'void', S(1)); w = E(R * .855); v = np.clip(5.1 - 1.7 * np.hypot((L.xx - cx) / max(sq, .05), (L.yy - cy) / sv + .42 * R) / R + 1.1 * (d < .8), 3, 6); L.put(w, 'pale', S(np.round(v)))   # finger wheel: pale enamel
    tone(L, w & (d > .83) & (up > .1), 7); tone(L, w & (d > .83) & (up < -.2), 2)
    g = blobs(L.m.shape, 5, max(5, round(13 * q)), 2); step(L, w & (g > .75) & (d < .8), 1); step(L, w & (g < -.8) & (d < .8), -1)
    for a, b, r0, r1 in ((102, 109, .84, .72), (-61, -57, .84, .76), (19, 13, .84, .5)):   # hair cracks and chips in the enamel: they turn with the wheel
        c = [P(a + ang + (b - a) * t + 2 * np.sin(t * 9), R * (r0 + (r1 - r0) * t)) for t in np.linspace(0, 1, 6)]; tone(L, w & L.line(c, 1), 2)
    x, y = P(47 + ang, R * .82); tone(L, w & L.ell(x, y, 3.2 * q, 2 * q), 2, 'metal')
    for i, a in enumerate(HOLES):
        x, y = P(a + ang, R * .60); r = R * .148; e = lambda r, oy=0: L.ell(round(x), round(y) + oy, max(1, r * sq), max(1, r * sv))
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
def big_parts(ang=0, glow=0, nod=0, light=1., R=R0):   # for compose(); nod = the head sinks by whole pixels
    q = lambda f, dy=0: (f, 0, dy, light); return [q(hair_back(), nod), q(neck(), nod // 2), q(torso()), q(collar()), q(face(round(ang, 1), round(glow, 1), R), nod), q(hair_front(), nod)]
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
    f = (np.hypot((L.xx - C) / 1.4, L.yy - Y(0) - R * 1.3) < R * 1.1) & (pale | (a.m == MATS['glow']))
    for sd in (-1, 1): M &= ~L.ell(C + sd * .059 * h, Y(.415), .010 * h, .055 * h)   # a little night between arm and waist
    L.m[~M] = 0; L.put(M, 'void', S(2)); L.put(M & ~sh(M, 1, 0) & (L.yy > Y(.24)), 'void', S(5))
    L.put(f, 'pale', np.clip(a.s - .40, .10, .42)); L.put((a.m == MATS['white']) & (a.s > .6) & (np.abs(L.xx - C) < .06 * h) & (L.yy > Y(.2)) & (L.yy < Y(.27)), 'white', S(1)); L.put(pale & ~f & (L.yy > Y(.5)) & (L.yy < Y(.57)), 'pale', S(1)); return L
def sil(h=2, face=0, dial=0): h = {0: 120, 1: 155, 2: 190}.get(h, h); return (_sil(h, face) if dial else _turn(face * 45, h, 0, 1, 1)).copy()   # dial=0: before c9_turn nobody sees what her face is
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
@lru_cache(None)
def _over_back(): import acts_b as ab; L = Layer(); ab._headback(L, C, 24, 36); return L
def c9_turn(t, T, c):   # the chair turns the rest of the way, without a sound and without a hurry. First the back of her head stands over it, 24 px low as c9_cord leaves it; it sinks behind the back while the chair turns
    a = YAW[0] + (180 - YAW[0]) * float(ease((t / T - .07) / .74)); j = max(i for i, q in enumerate(YAW) if q <= a + .5); down = float(ease((a - 26) / 34)); dy = round(24 * (1 - float(ease((t / T - .07) / .6)))); hd = [] if down >= 1 else [(place(_over_back(), round(xn.spot(N0 + j, 0, 0, 10)[0] - C), round(96 * down) + dy), 0, 0, 1.)]
    img = xn.near_board(t, light=.6 - .25 * float(ease((t / T - .3) / .6)), lamps=.55, parts=hd + [(seat_at(j)[0], 0, dy, .9 + .3 * FALL)]); return dust(front(img, [(seat_at(j)[1], 0, dy, .8 + .24 * FALL)], .42), t, FALL * .4, 20)
@lru_cache(None)
def stray():   # one cable that has come out of its place. It sinks, slowly
    L = Layer(); cable(L, [(C - 30, -30), (C - 72, -4), (C - 98, 30), (C - 103, 70), (C - 101, 112), (C - 103, 148)], 3, 3); plug(L, C - 103, 149); return L
def c9_face(t, T, c):   # she has turned round. She only waits; but she is wet, a cable sinks, and once the wheel moves by itself, as if she had heard her name
    k = float(ease(t / T)); d = 1 - .45 * k; u = t - c.off(98) - .35; a = 0 if u < 0 else round(6 * float(ease(u / .5)) * (1 - float(ease((u - 1.1) / 1.6)))) ; lean = float(ease(t / T * .94 + .03)); nod = round(17 * lean)   # and all the time she leans nearer, too slowly to be caught at it: the dial grows and sinks pixel by pixel
    img = xn.near_board(t, light=.35 - .2 * k, lamps=.55 - .2 * k, parts=[(roots(), 0, 0, d), (chair_near(), 0, 0, d * (.6 + .6 * FALL)), (stray(), 0, round(18 * k), 1 - .2 * k)]); img = front(img, big_parts(a, 0, nod, 1. + .05 * k, R0 + round(8 * lean)), .24); return dust(drip(img, t, ((178, 224, 2.1, 4.6), (307, 214, 5.9, 5.2))), t, FALL * .7, 24)
def drip(img, t, spots):   # x, y where a cable ends, first second, period: a drop gathers, hangs, falls
    for x, y, a, per in spots:
        u = (t - a) % per if t > a - 1.2 else 9; v = u - (per - 1.2)
        if v > 0 and v < .9: img[y:y + 1 + (v > .4), x] = (150, 196, 214)
        elif v >= .9: f = v - .9; yy = int(y + 420 * f * f); img[min(yy, H - 4):min(yy + 3, H - 1), x] = (128, 176, 200)
    return img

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
    B, F = curtain(C, 104, 98); img = front(xn.near_board(t, light=.1, lamps=.45), [(B, 0, dy, .9), (near_dial(g, 0, C, 104, 98), 0, dy, 1.02), (F, 0, dy, 1)]); return dust(img, t, FALL * .5, 26)

# ================================================================== chapter 10
AX, AY, AR = 296, 106, 96
@lru_cache(None)
def held(): return lift(ed._w.phone_hold(), 82, -168)   # his hand holds the receiver out to her
def c10_amber(t, T, c):   # hello? And one hole after the other begins to glow
    n = float(np.clip((t / T - .16) / .066, 0, 10)); B, F = curtain(AX, AY, AR); q = round(n * 4) / 4
    x = round(-20 + 20 * float(ease(t / T / .3))); img = front(xn.near_board(t, light=.1, dx=-8, lamps=.55), [(B, 0, 0, .9), (near_dial(0, q, AX, AY, AR), 0, 0, 1), (F, 0, 0, 1), (held(), x, -x // 2, .72 + .034 * n)], .3 - .02 * n); return dust(dialled(img, 0, q, AX, AY, AR), t, FALL * .5, 26)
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
def legs():   # what the hem uncovers: too long; one dark stocking and a neat old shoe, one bare grey leg and foot
    L = Layer()
    for sd, shoe in ((1, 1), (-1, 0)):
        x = C + sd * 13; m, n = ('coat', 4) if shoe else (SK, 3); k = part(L, L.poly([(x - 8, -40), (x + 8, -40), (x + 7, 60), (x + 8, 110), (x + 5, 170), (x + 5, FL - 2), (x - 5, FL - 2), (x - 5, 170), (x - 8, 110), (x - 7, 60)]), m, n); tone(L, k & (L.xx < x - 2), n + 1); tone(L, k & (L.xx > x + 3), n - 1)
        if shoe: L.put(k & (L.xx == x - 4) & (L.yy.astype(int) % 7 < 5), 'sky', S(4))
        else: tone(L, k & L.line([(x + 1, 118), (x, 172), (x - 1, FL - 6)], 1), 5); tone(L, k & L.ell(x, 104, 5, 7) & ~L.ell(x, 101, 5, 6), 2)
        foot_front(L, x, FL + 17, 62, shoe, 0, -sd)
    return L
def pleats(L, k, y0, y1):
    for i in range(-8, 9):
        X_ = lambda y: C + i * (5.1 + .005 * (y + 24)); q = L.line([(X_(y0), y0), (X_(y1), y1)], 1) & k; step(L, q, -1); step(L, sh(q, 1, 0) & k, 1); step(L, sh(q, -1, 0) & k & (i % 2 == 0), -1)
@lru_cache(40)
def skirt(w, hem=199):   # the long skirt from her waist (y w) to the hem: it comes along as she rises and gets longer and longer
    L = Layer(); w = max(-PAD, w); X_ = lambda y: 47 + 9 * np.clip((y + 24) / 222, 0, 1); k = part(L, L.poly([(C - X_(w), w), (C + X_(w), w), (C + 56, hem - 3), (C + 51, hem), (C - 51, hem), (C - 56, hem - 3)]), ed.DRESS[0], 2); tone(L, k & (L.xx < C - 26), 3); tone(L, k & (L.xx > C + 34), 1); pleats(L, k, w, hem + 1); step(L, k & (L.yy > hem - 9), -1); return L
@lru_cache(None)
def rising(lap=1):   # what goes up with her, painted as she sits: collar, folded hands, two knees
    L = Layer(); mat = ed.DRESS[0]
    k = part(L, shape(L, [(C - 30, -40), (C + 30, -40), (C + 64, -14), (C + 62, 24), (C + 44, 72), (C + 50, 112), (C - 50, 112), (C - 44, 72), (C - 62, 24), (C - 64, -14)]), mat, 2); tone(L, k & (L.xx < C - 26), 3); tone(L, k & (L.xx > C + 30), 1)
    for a in (-36, -20, 20, 36): q = lock(L, [(C + a, 20), (C + a * .8, 60), (C + a * .9, 110)], 6, 0, .3) & k; step(L, q, -1); step(L, sh(q, -2, 0) & k & ~q, 1)
    for y in (44, 60, 76): part(L, L.ell(C, y, 3, 3), 'white', 4); L.put(L.rect(C - 1, y - 1, 1, 1), 'white', S(7))
    if lap:   # two knees under the cloth
        sk = L.poly(crv([(C - 56, 112), (C - 42, 100), (C, 105), (C + 42, 100), (C + 50, 112), (C + 53, 140)], False) + [(C + 56, 194), (C + 51, 199), (C - 51, 199), (C - 56, 194)] + crv([(C - 53, 140), (C - 50, 112)], False)); L.put(grow(sk) & ~sk, 'void', S(2)); L.put(sk, mat, S(2)); tone(L, sk & (L.xx < C - 26), 3); tone(L, sk & (L.xx > C + 34), 1); pleats(L, sk, 148, 200); tone(L, sk & (L.yy < 150), 3); step(L, sk & (L.yy > 153) & (L.yy < 166) & (np.abs(L.xx - C) < 50), -1); step(L, sk & (L.yy > 190), -1)
        for sd in (-1, 1): tone(L, sk & L.ell(C + sd * 26, 146, 22, 5), 4 if sd < 0 else 3)
        step(L, sk & (np.abs(L.xx - C) < 2) & (L.yy > 108), -1)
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
@lru_cache(None)
def low_lamps(y):   # one lit row of the board, as in near_board
    L = Layer()
    for x in range(-20, 500, 20): L.put(L.ell(x, y, 2.4, 2.4), 'eye', S(4), .5); L.put(L.rect(x - 1, y - 1, 2, 2), 'glow', S(5), .8)
    return L
LOW_ROWS = ((-2, .30), (26, .56), (54, 9.))   # rows 5, 6 and 7 of the board (0 = top): y, when it goes out (part of T). Of the whole board rows 1, 4 and 7 stay on until the end
def c10_rise(t, T, c):   # low and still: she gets up, and she does not stop getting up. The cables let go of the board one by one
    k = float(ease((t / T - .06) / .92)); up_ = round(236 * k); hem = 199 - round(5 * min(1, 2 * k)); cam = -round(19 * float(ease((t / T - .15) / .50))); lies = tuple(d for d in DROPS if t - d[3] * T > np.sqrt((d[2] + 14) / 520) + .8); A, B = _lying(lies, 0).copy(), _lying(lies, 1).copy()   # behind her, in front of her; the picture moves up, so her feet stay clear of the subtitles
    for x, th, fy, f in DROPS:
        if t > f * T and (x, th, fy, f) not in lies: fallen(B if fy > 224 else A, x, th, fy, t - f * T)
    s_ = np.clip(1 - np.hypot((XX - C) / 95, (YY - FL - 10 - cam) / 16), 0, 1); li = (.42 + .55 * FALL) * (1 - .5 * s_)
    on = [.55 * (1 if t < f * T else .5 * (int((t - f * T) * 5) % 2) if t < f * T + .5 else 0) for _, f in LOW_ROWS]; sm = sum(on) / 1.65   # each one dips, comes back weakly, and is gone
    li = li + .22 * sum(q * np.exp(-((YY - y - cam) / 34) ** 2) for q, (y, _) in zip(on, LOW_ROWS)).astype(np.float32)
    back = [(low_room(), 0, cam, li)] + [(low_lamps(y), 0, cam, 1.7 * q) for q, (y, _) in zip(on, LOW_ROWS) if q > 0] + [(low_chair(), 0, cam, .95), (A, 0, cam, .9), (legs(), 0, cam, .95)]; knees = 1 - float(ease((up_ - 6) / 46))
    def her(lap): return compose(back + [(skirt(106 - up_ if not lap else 150, hem), 0, cam, 1.), (place(rising(lap), 0, cam - up_), 0, 0, 1.), (B, 0, cam, 1.)])
    img = her(1) if knees >= 1 else her(0) if knees <= 0 else dissolve(her(0), her(1), knees); return dust(xn.warm(xn.night(img, .5 - .3 * sm), .16 * sm * np.clip(1 - YY / 230, 0, 1)), t, FALL * .7)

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


# ================================================================== the hunt: she walks. One gait and one pair of feet for every size
# Her LEFT foot wears an old wet strap shoe with a brass buckle, her RIGHT foot is bare. So never flip() her: facing right the bare foot is the near one, facing left (d=-1) the shoe; from the front the bare foot is on screen left.
def stride(p):   # one foot over a whole cycle p 0..1 -> x -1..1, lift 0..1, pitch in degrees (toe down is +). Long on the ground, slow over it
    p %= 1
    if p < .6: q = p / .6; return 1 - 2 * q, 0., -13 * max(0, 1 - q / .14) + 27 * float(ease((q - .72) / .28))
    q = (p - .6) / .4; return -1 + 2 * float(ease(q)), np.sin(np.pi * q) ** .8, 27 - 40 * float(ease(q * 1.1))
def foot_side(L, x, y, s, a, shoe, n=0):   # s = its length in px, toe to the right, the ankle over x, the sole on y; -> ankle (x, y). n = darker by so many steps
    c, w = np.cos(np.radians(a)), np.sin(np.radians(a)); pu = .74 if a > 0 else .06
    P = lambda u, v: (x + s * ((u - pu) * c + v * w + pu - .24), y + s * ((u - pu) * w - v * c)); G = lambda pts: shape(L, [P(*q) for q in pts])
    if shoe:
        k = part(L, G([(-.01, .17), (.02, .03), (.20, .04), (.36, .07), (.60, .01), (.90, .005), (1.0, .05), (.97, .12), (.80, .18), (.60, .20), (.50, .15), (.34, .16), (.20, .30), (.04, .30)]), 'void', 6 - n); L.put(k & L.poly([P(-.05, .33), P(.36, .33), P(.30, .13), (P(.05, .13))]) & ~G([(.0, .24), (.0, .05), (.3, .05), (.24, .20), (.12, .24)]), 'coat', S(4 - n))
        tone(L, k & L.poly([P(-.1, .035), P(1.1, .035), P(1.1, -.1), P(-.1, -.1)]), 4 - n); L.put(k & L.line([P(.60, .17), P(.80, .155), P(.95, .10)], round(max(1, s / 34))), 'sky', S(6 - n)); L.put(k & L.line([P(.02, .22), P(.03, .10)], round(max(1, s / 40))), 'sky', S(4 - n))
        L.put(L.line([P(.30, .10), P(.40, .20), P(.36, .27)], round(max(1, s / 18))), 'void', S(5 - n)); bx, by = P(.375, .185); r = max(.9, s / 26); q = L.ell(bx, by, r, r * 1.1); L.put(grow(q) & ~q, 'void', S(1)) if s > 30 else None; L.put(q, 'glow', S(4 - n), .15 if n < 2 else 0)
        if s > 40: L.put(L.ell(bx, by, r * .45, r * .5), 'void', S(1)); L.put(L.rect(round(bx) - 1, round(by - r), 2, 1), 'glow', S(6))
    else:
        k = part(L, G([(-.01, .10), (.03, .015), (.16, .005), (.34, .055), (.56, .03), (.74, .0), (.94, .005), (1.0, .045), (.95, .085), (.80, .11), (.60, .165), (.42, .25), (.33, .33), (.10, .33), (.04, .20)]), SK, 4 - n); tone(L, k & G([(.36, .34), (.42, .26), (.60, .175), (.80, .12), (.95, .09), (.80, .07), (.56, .11), (.38, .18), (.26, .30)]), 6 - n)
        tone(L, k & L.poly([P(-.1, .03), P(1.1, .03), P(1.1, -.1), P(-.1, -.1)]), 2 - min(n, 1))
        if s > 30:
            for u in (.80, .855, .905, .95): tone(L, k & L.line([P(u, .095), P(u + .015, .02)], 1), 2)   # toes, side by side
            for u, v in ((.56, .14), (.64, .12)): tone(L, k & L.line([P(u, v), P(u + .16, v - .055)], 1), 3)   # sinews
            q = L.ell(*P(.20, .20), s * .035, s * .035) & k; tone(L, q, 6); tone(L, sh(q, 0, 2) & ~q & k, 2)
    return P(.17, .29)
def foot_front(L, x, y, s, shoe, n=0, sd=1):   # the same foot from the front, s = its length: middle x, toes on y; sd = side of the big toe (screen)
    w = s * .15; P = lambda pts: shape(L, [(x + sd * a * w, y - b * s) for a, b in pts])
    if shoe:
        k = part(L, P([(-.75, .36), (.75, .36), (1.0, .20), (1.02, .07), (.45, .0), (-.45, .0), (-1.02, .07), (-1.0, .20)]), 'void', 6 - n); L.put(k & L.ell(x, y - .30 * s, .62 * w, .085 * s), 'coat', S(4 - n)); tone(L, k & (L.yy > y - .03 * s), 4 - n); L.put(k & L.ell(x - .3 * w, y - .13 * s, .30 * w, .035 * s), 'sky', S(6 - n))
        st = L.rect(x - 1.0 * w, y - .255 * s, 2.0 * w, max(1, .055 * s)) & k; L.put(st, 'void', S(4 - n))
        if s > 60:   # near: worn black leather with wet light on it, a strap over the stocking
            L.put(k, 'coat', S(3)); tone(L, k & ~sh(k, 2, 1), 5); tone(L, k & (L.yy > y - .10 * s) & (L.yy < y - .035 * s), 4); L.put(k & (L.yy > y - .03 * s), 'void', S(5)); o = L.ell(x, y - .31 * s, .66 * w, .115 * s) & k; L.put(grow(o) & ~o & k, 'void', S(2)); L.put(o, 'void', S(6)); tone(L, o & (L.xx < x - .2 * w), 7)
            L.put(k & L.line(crv([(x - .62 * w, y - .10 * s), (x - .35 * w, y - .150 * s), (x + .1 * w, y - .160 * s)], False), 2), 'sky', S(6)); L.put(grow(st) & ~st & k, 'void', S(1)); L.put(st, 'coat', S(4)); L.put(st & ~sh(st, 0, 1), 'sky', S(5))
        r = max(1, s / 26); q = L.ell(x - sd * .62 * w, y - .23 * s, r, r * 1.15); L.put(grow(q) & ~q, 'void', S(1)) if s > 30 else None; L.put(q, 'glow', S(4 - n), .15)
        if s > 40: L.put(L.ell(x - sd * .62 * w, y - .23 * s, r * .45, r * .5), 'void', S(1)); L.put(L.rect(round(x - sd * .62 * w) - 1, round(y - .23 * s - r), 2, 1), 'glow', S(6))
    else:
        k = part(L, P([(-.60, .42), (.60, .42), (.72, .26), (1.0, .11), (1.02, .04), (.5, .0), (-.6, .015), (-1.08, .05), (-1.02, .13), (-.72, .26)]), SK, 4 - n); tone(L, k & L.ell(x - .1 * w, y - .24 * s, .42 * w, .14 * s), 5 - n)
        if s > 24:
            for i in range(5):
                a = (.60, .08, -.28, -.60, -.88)[i]; r = (.40, .20, .18, .165, .15)[i] * w; q = L.ell(x + sd * a * w, y - (.045 + .012 * i) * s, max(1, r), max(1.2, (.060, .050, .046, .040, .036)[i] * s)); L.put(grow(q) & ~q & k, SK, S(2)); tone(L, q & k, 5 - n); tone(L, q & k & (L.yy < y - (.055 + .012 * i) * s), 6 - n)
            for a in (.35, .02, -.3): tone(L, k & L.line([(x + sd * a * w, y - .12 * s), (x + sd * a * .6 * w, y - .27 * s)], 1), 3)
        tone(L, k & (L.yy > y - .012 * s), 2)
HOLD = [56, 78, 100, 122, 143, 160, 174, 187, 200, 217, 238, 260, 282, 304]   # where the cables grow round her head, degrees from the middle of the face
def head_hair(L, x, y, R, yaw, ln, front, sway=0.):   # yaw in degrees: 0 to us, 90 to the right, 180 away. front 0 = the cables behind her body, 1 = the ones on our side
    s_ = np.sin(np.radians(yaw)); cw = max(1, round(R / 6.5))
    if not front: L.put(L.poly([(x - 1.05 * R, y), (x + 1.05 * R - .5 * R * s_, y), (x + (.55 - .9 * s_) * R, y + ln * .75), (x - (.55 + .5 * s_) * R, y + ln * .8)]), 'void', S(2))
    for i, f in enumerate(HOLD):
        a = np.radians(f + yaw); z = np.cos(a)
        if (z > -.12) != bool(front): continue
        X = 1.16 * R * np.sin(a); q = ln * (1 + .12 * np.sin(i * 2.4)); c = crv([(x - .15 * R * s_, y - 1.2 * R), (x + X * .72, y - .98 * R), (x + X * 1.02, y - .25 * R), (x + X * (1 - .25 * abs(s_)) - .3 * R * s_, y + .8 * R), (x + X * (.84 - .5 * abs(s_)) - sway * .4 - .62 * R * s_, y + q * .55), (x + X * (.88 - .5 * abs(s_)) - sway - .80 * R * s_, y + q)], False, 6)
        k = L.line(c, cw); L.put(grow(k) & ~k & (L.m > 0), 'void', S(1)); L.put(k, 'coat', S(2 if i % 2 else 1)); L.put(L.line(c[3:15], 1) & k & ((L.yy + i * 3).astype(int) % 9 < 6), 'sky', S(4 if i % 3 else 3)) if R > 7 else None
def head(L, x, y, R, yaw, face, glow=0):   # the head without its loose cables. face 0: only dark between the hair, never a hint of a dial
    s_, c = np.sin(np.radians(yaw)), np.cos(np.radians(yaw)); k = part(L, L.ell(x - .22 * R * s_, y - .06 * R, R * (1.24 - .14 * abs(s_)), R * 1.26), 'void', 3)
    if c > -.2 and not face: L.put(k & L.ell(x + .55 * R * s_, y + .1 * R, R * max(.15, .72 * c), R * .95), 'void', S(1))
def her_face(L, x, y, R, yaw, face, glow=0, sv=1.):   # the dial goes on last, in front of her hair
    s_, c = np.sin(np.radians(yaw)), np.cos(np.radians(yaw))
    if c > -.2 and face: dial(L, x + .76 * R * s_, y, R, 0, glow, max(.30, c), sv)
def dusk(L, h):   # a finished figure -> the same as a silhouette: black, a thin edge of fog light, dim collar, hands and feet, one spark of brass
    a = L.copy(); M = a.m > 0; f = (L.yy - 236 + h) / h; sk = a.m == MATS[SK]; L.e[:] = 0; L.put(M, 'void', S(2)); L.put(M & ~sh(M, 1, 0) & (f > .2), 'void', S(5)); L.put(M & ~sh(M, 0, 1) & (f < .4), 'void', S(5)); L.put((a.m == MATS['sky']) & (f < .6), 'void', S(5))
    L.put(sk & (f > .18), 'pale', np.clip(a.s - .30, S(1), S(3))); k = (a.m == MATS['white']) & (a.s > .6) & (f < .27); L.put(k, 'white', S(3)); L.put(k & ~sh(k, 0, 1), 'white', S(4)); L.put((a.m == MATS['white']) & (a.s > .6) & (f > .4) & (f < .6), 'white', S(2)); L.put((a.m == MATS['glow']) & (f > .85), 'glow', S(3)); return L
def cloth(L, k, xs, y0, y1, h):   # pleats between two edges: xs(y) -> (left, right)
    ys = np.linspace(y0, y1, 7); n = max(4, min(11, round(h / 20)))
    for i in range(1, n): q = L.line([(xs(y)[0] + (xs(y)[1] - xs(y)[0]) * i / n, y) for y in ys], 1) & k; step(L, q, -1); step(L, sh(q, 1, 0) & k, 1) if h > 110 else None
@lru_cache(40)
def _walk(q, h, d, face, dark, bend=0, low=0, glow=0):   # bend = degrees she is folded forward at the waist, low = hip sinks by h * low / 100, glow = lit holes. facing right; mirrored at the end for d=-1, with the shoe on the near foot
    L = Layer(); p = q / 64; z = h / 214; g = 236; x = C; Y = lambda f: g - h * (1 - f); mat = ed.DRESS[0]; F = .118 * h; half = .15 * h; near = stride(p); far = stride(p + .5); lag = np.sin(2 * np.pi * (2 * p - .20)); dip = round(1.6 * z * np.cos(4 * np.pi * (p - .02)))   # the hip sinks when both feet are down; the head stays level
    wy = Y(.475) + .01 * low * h; cb, sb = np.cos(np.radians(bend)), np.sin(np.radians(bend)); rot = lambda a, b: (x + (a - x) * cb - (b - Y(.475)) * sb, wy + (a - x) * sb + (b - Y(.475)) * cb); hip = (x + .004 * h - .0006 * h * bend, Y(.50) + max(0, dip) + .01 * low * h); legs = []
    for ft, o, shoe in ((far, .010, d > 0), (near, -.006, d < 0)):
        T_ = Layer(); fx = hip[0] + o * h + half * ft[0]; fy = g - .055 * h * ft[1] - (.012 * h if ft is far else 0); an = foot_side(T_, fx, fy, F, ft[2], shoe, 1 if ft is far else 0); v = np.array(an) - hip; r = min(.249 * h * 2, np.hypot(*v)); e = v / np.hypot(*v); b = np.sqrt(max(0, (.25 * h) ** 2 - (r / 2) ** 2)); kn = np.array(hip) + e * r / 2 + np.array((e[1], -e[0])) * b * (1 if e[1] > 0 else -1)
        legs.append((T_, an, kn, shoe))
    for T_, an, kn, shoe in legs: k = part(L, L.line([tuple(kn), an], round(max(2, .026 * h))), 'coat' if shoe else SK, 3 if shoe else 3); tone(L, k & ~sh(k, 1, 0), 5 if shoe else 4); L = merge(L, T_)
    ys = np.linspace(Y(.47) + .01 * low * h, Y(.945), 60); X_ = [np.interp(ys, [hip[1], kn[1], an[1]], [hip[0], kn[0], an[0]]) for _, an, kn, _ in legs]; dy = ys[1] - ys[0]; u = np.linspace(0, 1, 60)
    fr, bk = np.maximum(*X_) + (.034 + .012 * u) * h, np.minimum(*X_) - (.036 + .020 * u) * h
    for i in range(1, 60): fr[i] = max(fr[i], fr[i - 1] - .10 * dy); bk[i] = min(bk[i], bk[i - 1] + .06 * dy)   # cloth falls from the knee, it does not follow the shin back
    s9 = lambda a: np.convolve(np.pad(a, 5, 'edge'), np.ones(11) / 11, 'valid'); fr, bk = s9(fr) + .010 * h * lag * u ** 2, s9(bk) + .014 * h * lag * u ** 2; fr[0] = min(fr[0], x + .042 * h); bk[0] = max(bk[0], x - .040 * h); xs = lambda y: (np.interp(y, ys, bk), np.interp(y, ys, fr))
    hem = Y(.945) + .010 * h * np.sin(np.linspace(0, 2 * np.pi, 9) + 4 * np.pi * p); k = part(L, L.poly([*zip(fr, ys), *zip(np.linspace(fr[-1], bk[-1], 9), hem), *list(zip(bk, ys))[::-1]]), mat, 2); mid = (L.yy - ys[0]) / (ys[-1] - ys[0])
    tone(L, k & (L.xx < x - .010 * h - .05 * h * mid), 1); kx = legs[1][2]; tone(L, k & L.poly([(x - .01 * h, ys[0]), (x + .06 * h, ys[0]), (max(kx[0], legs[0][2][0]) + .07 * h, kx[1]), (fr[-1] + 4, Y(.95)), (fr[-1] - .07 * h, Y(.95)), (max(kx[0], legs[0][2][0]) - .012 * h, kx[1])]), 3); cloth(L, k, xs, ys[0] + .02 * h, Y(.95), h); step(L, k & (L.yy > Y(.932)), -1)
    lean = .012 * h; hx, hd = rot(x + lean + .030 * h, Y(0) + 14.5 * z * 1.3 + (.02 * h if bend else 0)); hd += .0009 * h * bend; R = 14.5 * z; ln = min(.43 * h, (g - 3 - hd) / 1.12); head_hair(L, hx, hd, R, 90, ln * .93, 0, 0); B = lambda pts: [rot(x + a * h + lean * (1 - (b - .24) / .24), Y(b)) for a, b in pts]
    part(L, L.poly([(hx - .030 * h, hd + .6 * R), (hx - .002 * h, hd + .8 * R), *B([(.022, .245), (-.018, .245)])]) if bend < 20 else L.line(crv([(hx - .4 * R, hd), (hx - .1 * R, hd - 1.1 * R), B([(.0, .20)])[0], B([(0, .25)])[0]], False), round(.034 * h)), SK, 3)
    k = part(L, shape(L, B([(-.028, .235), (.012, .225), (.030, .25), (.040, .31), (.036, .39), (.036, .475), (-.036, .475), (-.034, .40), (-.050, .31), (-.046, .26)])), mat, 2); tone(L, k & ((L.xx > x + .018 * h) if bend < 20 else ~sh(k, 0, round(.05 * h))), 3); tone(L, k & ((L.xx < x - .024 * h) if bend < 20 else ~sh(k, 0, -round(.016 * h))), 1); L.put(k & (((L.xx - x) * sb - (L.yy - wy) * cb < max(1, 3 * z))), 'coat', S(3))
    c = B([(-.034, .232), (.022, .224), (.034, .243), (.010, .256), (-.034, .252)]); k = part(L, L.poly(c), 'white', 5); tone(L, k & ~sh(k, 0, 1), 6)
    yaw = 90 if bend < 20 else 58; head(L, hx, hd, R, yaw, face); head_hair(L, hx, hd, R, yaw, ln, 1, .012 * h * lag); her_face(L, hx, hd, R, yaw, face, glow)
    k = part(L, L.poly(B([(.004, .232), (.026, .226), (.040, .245), (.030, .262), (.002, .258)])), 'white', 6); tone(L, k & ~sh(k, 0, -1), 4)   # the collar shows in front of her hair
    if bend >= 20: ink(L); L = dusk(L, h) if dark else L; return flip(L) if d < 0 else L   # her arms are free: the picture draws them
    k = part(L, L.line(crv(B([(-.012, .262), (-.020, .34), (-.012, .425), (.020, .475), (.048, .505)]), False), round(max(3, .034 * h))), mat, 3); tone(L, k & ~sh(k, 1, 1), 4); tone(L, k & ~sh(k, 0, -1), 2)   # the near arm: down, then in. Her hands stay folded and still
    L.put(L.line(B([(.044, .500), (.055, .510)]), round(max(2, .036 * h))), 'white', S(6)); k = part(L, L.poly(B([(.055, .494), (.082, .505), (.094, .530), (.098, .562), (.090, .566), (.080, .545), (.062, .533), (.052, .525)])), SK, 4); tone(L, k & ~sh(k, 0, 1), 6); tone(L, k & L.line(B([(.066, .512), (.088, .550)]), 1), 3)
    ink(L); L = dusk(L, h) if dark else L; return flip(L) if d < 0 else L
def walk(k=0, h=214, d=1, face=1, dark=0): return _walk(round(k * 8) % 64, int(h), d, int(bool(face)), int(bool(dark))).copy()
@lru_cache(24)
def _front(q, h, face, dark, glow, g=236, v=1.):   # g = ground line (taller than the picture: g = h + 10, then place()). coming towards us: the weight goes from one foot over the other
    L = Layer(); p = q / 64; z = h / 214; top = g - h; Y = lambda f: top + h * (min(f, .235) + v * max(0, f - .235)); wide = 1 + (1 - v) * .75; hard = v < 1; mat = ed.DRESS[0]; w = np.sin(2 * np.pi * (p - .05)); x = C - round((.026 if hard else .012) * h * w); a, b = stride(p), stride(p + .5); lag = np.sin(2 * np.pi * (p - .17)); hd = Y(0) + 14.5 * z * 1.3; R = 14.5 * z
    for ft, sd, shoe in sorted(((a, -1, 0), (b, 1, 1)), key=lambda q_: q_[0][0]):   # p 0: her bare right foot (screen left) is in front. A foot further back stands higher and is drawn shorter
        fx, fy = C + sd * .034 * h, g - .014 * h * (1 - ft[0]) - .035 * h * ft[1]; s_ = .118 * h * (1 + .10 * ft[0]); k = part(L, L.line([(fx, Y(.90)), (fx, fy - .3 * s_)], round(max(2, .026 * h))), 'coat' if shoe else SK, 3); foot_front(L, fx, fy, s_ * (1 + .22 * max(0, ft[2]) / 27), shoe, 0 if ft[0] > -.3 else 1, -sd)
    k0 = (.022 if hard else .010) * h * lag; kb = lambda f, ft: .034 * h * hard * max(0, 1 - abs(ft[0] - .2) * 1.3) * np.exp(-((f - .70) / .09) ** 2); E0 = lambda y: (.045 + .062 * np.clip((y - .47) / .13, 0, 1) ** .8 * .62 + .040 * np.clip((y - .60) / .345, 0, 1)); E = lambda y: E0(y) * (1 + (wide - 1) * np.clip((y - .47) / .2, 0, 1)); ff_ = np.linspace(0, 1, 41); fy_ = [Y(f) for f in ff_]; xs = lambda yy: (lambda f: (x - E(f) * h + k0 * max(0, f - .55) * 2.4 - .012 * h * max(0, a[0]) * (f - .47) * 2 - kb(f, a), x + E(f) * h + k0 * max(0, f - .55) * 2.4 + .012 * h * max(0, b[0]) * (f - .47) * 2 + kb(f, b)))(np.interp(yy, fy_, ff_))
    ys = np.linspace(Y(.47), Y(.945), 24); hem = np.linspace(1, 0, 9); k = part(L, L.poly([(xs(y)[1], y) for y in ys] + [(xs(ys[-1])[0] + (xs(ys[-1])[1] - xs(ys[-1])[0]) * u, Y(.945) + .008 * h * (np.sin(u * 7 + 2 * np.pi * p) + (u - .5) * 1.6 * w)) for u in hem] + [(xs(y)[0], y) for y in ys[::-1]]), mat, 2); tone(L, k & (L.xx < x - .035 * h * wide), 3); tone(L, k & (L.xx > x + .055 * h * wide), 1); cloth(L, k, xs, Y(.48), Y(.95), h); step(L, k & (L.yy > Y(.932)), -1)
    for ft, sd in ((a, -1), (b, 1)):   # the knee that comes forward carries the light under the cloth
        u = max(0, 1 - abs(ft[0] - .25) * 1.5); q = k & lock(L, [(C + sd * .030 * h * wide, Y(.62)), (C + sd * .040 * h * wide, Y(.72)), (C + sd * .036 * h * wide, Y(.90))], (.085 if hard else .040) * h, 0, .4); step(L, q, 1) if u > .3 else None; step(L, sh(q, round(sd * .05 * h), 0) & k & ~q, -1) if hard and u > .5 else None; step(L, L.ell(C + sd * .042 * h * wide, Y(.70), .034 * h, .05 * h * v) & k, 1) if hard and u > .4 else None; step(L, k & L.line([(C + sd * .036 * h, Y(.82)), (C + sd * .030 * h, Y(.94))], 1), -1)
    T_ = _figtop(h, face, glow, g=g, v=v); return dusk(ink(merge(L, (T_, x - C, 0))), h) if dark else ink(merge(L, (T_, x - C, 0)))
@lru_cache(6)
def _figtop(h, face, glow, yaw=0, tip=0, apart=0, g=236, v=1.):
    """From the waist up, from the front. Head turned by yaw degrees; tip 0..1 = she looks down at her feet; apart 0..1 = the folded hands come loose."""
    L = Layer(); z = h / 214; x = C; Y = lambda f: g - h + h * (min(f, .235) + v * max(0, f - .235)); X = lambda f: x + f * h; mat = ed.DRESS[0]; R = 14.5 * z; hd = Y(0) + (1.3 + .55 * tip) * R; mix = lambda a, b: a + (b - a) * apart; head_hair(L, x, hd, R, yaw, .36 * h, 0)
    k = part(L, shape(L, [(X(-.076), Y(.252)), (X(-.03), Y(.225)), (X(.03), Y(.225)), (X(.076), Y(.252)), (X(.064), Y(.36)), (X(.046), Y(.46)), (X(.048), Y(.485)), (X(-.048), Y(.485)), (X(-.046), Y(.46)), (X(-.064), Y(.36))]), mat, 2); tone(L, k & (L.xx < x - .03 * h), 3); tone(L, k & (L.xx > x + .04 * h), 1); L.put(k & (np.abs(L.yy - Y(.47)) < max(1, 1.6 * z)), 'coat', S(3))
    if h > 150:
        for u in (-.026, -.013, .013, .026): q = L.line([(X(u), Y(.30)), (X(u * .8), Y(.46))], 1) & k; step(L, q, -1); step(L, sh(q, -1, 0) & k, 1)
    part(L, L.poly([(x - 2 * z, hd + R * .8), (x + 2 * z, hd + R * .8), (x + 3 * z, Y(.235)), (x - 3 * z, Y(.235))]), SK, 3); P = lambda a, c: (x + a * z * .27, Y(.232) + (c - 192) * z * .27)
    for sd in (1, -1):
        k = shape(L, [(X(sd * mix(a, a_)), Y(mix(c, c_))) for a, c, a_, c_ in ((.064, .244, .064, .244), (.086, .262, .086, .262), (.094, .33, .098, .33), (.097, .41, .106, .41), (.090, .475, .110, .485), (.050, .531, .102, .545), (.036, .513, .080, .543), (.062, .462, .084, .48), (.070, .41, .080, .41), (.068, .33, .070, .33), (.058, .27, .058, .27))]); part(L, k, mat, 3 if sd < 0 else 2); tone(L, k & ~sh(k, 1, 1), 4 if sd < 0 else 3)
        if apart > .02: loose_hand(L, X(sd * mix(.047, .091)), Y(mix(.517, .553)), sd, apart, h, 4 if sd < 0 else 3)
        L.put(L.line([(X(sd * mix(.054, .101)), Y(mix(.507, .546))), (X(sd * mix(.040, .081)), Y(mix(.523, .546)))], max(2, round(mix(8, 5) * z))), 'white', S(6 if sd < 0 else 5))
    if apart <= .02: hands(L, x, Y(.533), .82 * z)
    ed.collar(L, P, .27 * z) if z > .6 else L.put(L.rect(x - 7 * z, Y(.225), 14 * z, 3 * z), 'white', S(6)); head(L, x, hd, R, yaw, face, glow); head_hair(L, x, hd, R, yaw, .40 * h, 1); her_face(L, x, hd + .50 * R * tip, R, yaw, face, glow, np.cos(np.radians(62 * tip)))
    if tip: [L.put(L.line(crv([(x + a * R * .10, hd - 1.18 * R), (x + a * R * .5, hd - R * (.75 - .2 * tip)), (x + a * R * .98, hd - .1 * R)], False), round(max(1, R / 8))), 'coat', S(2 + (abs(a) > .5))) for a in (-.85, -.5, .5, .85)]
    return L
def walk_front(k=0, h=214, face=1, dark=0, glow=0): return _front(round(k * 8) % 64, int(h), int(bool(face)), int(bool(dark)), glow).copy()

TURNS = (180, 142, 96, 48, 0)   # her head, in degrees, away from us .. to us
@lru_cache(12)
def _turn(yaw, h, face, dark, f, tip=0, apart=0, glow=0):   # f = 1: she stands with her front to us, 0: with her back to us; the body stays, only the head goes round
    L = Layer(); z = h / 214; g = 236; x = C; Y = lambda q: g - h * (1 - q); X = lambda q: x + q * h; mat = ed.DRESS[0]; R = 14.5 * z; hd = Y(0) + 1.3 * R
    for sd in (-1, 1): shoe = (sd > 0) == bool(f); foot_front(L, x + sd * .034 * h, g, .118 * h, shoe, 0, -sd) if f else foot_back(L, x + sd * .034 * h, g, .118 * h, not shoe)
    E = lambda y: .045 + .042 * np.clip((y - .47) / .13, 0, 1) ** .8 + .034 * np.clip((y - .60) / .345, 0, 1); xs = lambda yy: (x - E((yy - Y(0)) / h) * h, x + E((yy - Y(0)) / h) * h); ys = np.linspace(Y(.47), Y(.950), 24)
    k = part(L, L.poly([(xs(y)[1], y) for y in ys] + [(x + E(.95) * h * u, Y(.950) + .008 * h * (1 - u * u)) for u in np.linspace(1, -1, 9)] + [(xs(y)[0], y) for y in ys[::-1]]), mat, 2); tone(L, k & (L.xx < x - .035 * h), 3); tone(L, k & (L.xx > x + .055 * h), 1); cloth(L, k, xs, Y(.48), Y(.95), h); step(L, k & (L.yy > Y(.936)), -1)
    if f: return _done(merge(L, _figtop(h, face, glow, yaw, tip, apart)), h, dark)
    if yaw < 60: head_hair(L, x, hd, R, yaw, .30 * h, 0)
    for sd in (1, -1):   # from behind: the elbows stand out a little, the hands are folded in front of her
        k = part(L, shape(L, [(X(sd * a), Y(c)) for a, c in ((.056, .244), (.084, .262), (.094, .33), (.098, .41), (.090, .475), (.050, .512), (.040, .49), (.062, .45), (.068, .40), (.066, .33), (.054, .27))]), mat, 3 if sd < 0 else 2); tone(L, k & ~sh(k, 1, 1), 4 if sd < 0 else 3)
    k = part(L, shape(L, [(X(-.078), Y(.252)), (X(-.03), Y(.225)), (X(.03), Y(.225)), (X(.078), Y(.252)), (X(.066), Y(.36)), (X(.046), Y(.46)), (X(.048), Y(.485)), (X(-.048), Y(.485)), (X(-.046), Y(.46)), (X(-.066), Y(.36))]), mat, 2); tone(L, k & (L.xx < x - .03 * h), 3); tone(L, k & (L.xx > x + .04 * h), 1); step(L, k & (np.abs(L.xx - x) < 1), -1); L.put(k & (np.abs(L.yy - Y(.47)) < max(1, 1.6 * z)), 'coat', S(3))
    part(L, L.poly([(x - 2.4 * z, hd + R * .6), (x + 2.4 * z, hd + R * .6), (x + 3.4 * z, Y(.24)), (x - 3.4 * z, Y(.24))]), SK, 3); k = part(L, L.poly([(X(-.040), Y(.240)), (X(-.024), Y(.222)), (X(.024), Y(.222)), (X(.040), Y(.240)), (X(.034), Y(.262)), (X(-.034), Y(.262))]), 'white', 5); tone(L, k & ~sh(k, 0, 1), 6)
    head(L, x, hd, R, yaw, face); head_hair(L, x, hd, R, yaw, (.40 if yaw > 60 else .24) * h, 1); her_face(L, x, hd, R, yaw, face); return _done(L, h, dark)
def loose_hand(L, x, y, sd, f, h, n):   # one long hand at (x, y) of the wrist: f 0 still points to the other one, 1 hangs open
    a = np.radians(10 + 74 * f); u = np.array((-sd * np.cos(a), np.sin(a))); v = np.array((u[1], -u[0])) * sd; P = lambda p, w: tuple(np.array((x, y)) + (u * p + v * w) * h)
    for w, p in ((-.013, .070), (-.004, .082), (.005, .078), (.013, .064)): k = part(L, L.line([P(.024, w * .8), P(p * .7, w * 1.1), P(p, w * 1.0)], max(1, round(.0085 * h))), SK, n); tone(L, k & ~sh(k, 1, 0), n + 1)
    k = part(L, L.poly([P(-.006, -.011), P(-.006, .011), P(.030, .017), (P(.034, -.016))]), SK, n); tone(L, k & ~sh(k, 0, 1), n + 1); part(L, L.line([P(.006, .013), P(.030, .026), P(.046, .024)], max(1, round(.008 * h))), SK, n + 1)
def _done(L, h, dark): ink(L); return dusk(L, h) if dark else L
def turn_head(k=0, h=190, face=0, dark=1, front=0): return _turn(TURNS[int(np.clip(k, 0, 4))], int(h), int(bool(face)), int(bool(dark)), int(bool(front))).copy()
def foot_back(L, x, y, s, shoe):   # heels
    k = part(L, shape(L, [(x + a * s * .15, y - b * s) for a, b in ((-.62, .36), (.62, .36), (.70, .16), (.74, .02), (-.74, .02), (-.70, .16))]), 'void' if shoe else SK, 6 if shoe else 4); tone(L, k & (L.yy > y - .07 * s), 4 if shoe else 2); tone(L, k & L.ell(x - .15 * s * .2, y - .13 * s, .15 * s * .35, .07 * s), 7 if shoe else 5)

# ---- her feet, large
FLOOR = 200
@lru_cache(24)
def _hem_side(q, near_shoe, sink):
    L = Layer(); p = q / 64; F = 62; half = 50; g = FLOOR; near, far = stride(p), stride(p + .5); lag = np.sin(2 * np.pi * (2 * p - .2)); hip = np.array((C + 4., -20.)); legs = []
    for n, ft, o, shoe in ((1, far, 3, not near_shoe), (0, near, -3, near_shoe)):
        T_ = Layer(); an = foot_side(T_, C + o + half * ft[0], g - 13 * ft[1] - 6 * n, F, ft[2], shoe, n); d_ = half * ft[0]; bend = 16 * ft[1] + (10 if ft[0] < 0 else 3); kn = (C + o + .42 * d_ + bend, 86); legs.append((T_, an, kn, shoe, n))
    for T_, an, kn, shoe, n in legs:
        e = np.array(an); u = np.array(kn); k = part(L, lock(L, [tuple(u), tuple(u * .45 + e * .55 + (-3, 0)), tuple(e + (0, 3))], 24, .56, 1), 'coat' if shoe else SK, 4 if shoe else 3 - n); tone(L, k & ~sh(k, 3, 0), 3 if shoe else 2); tone(L, k & ~sh(k, -2, 0) & sh(k, -4, 0), 5 if shoe else 5 - n); L = merge(L, T_)
    ys = np.linspace(-40, 156 + sink, 50); u = np.clip((ys + 40) / 196, 0, 1); X_ = [np.interp(ys, [-20, kn[1], an[1]], [hip[0], kn[0], an[0]]) for _, an, kn, *_ in legs]; fr, bk = np.maximum(*X_) + 20 + 7 * u, np.minimum(*X_) - 21 - 9 * u; dy = ys[1] - ys[0]
    for i in range(1, 50): fr[i] = max(fr[i], fr[i - 1] - .08 * dy); bk[i] = min(bk[i], bk[i - 1] + .05 * dy)
    s9 = lambda a: np.convolve(np.pad(a, 5, 'edge'), np.ones(11) / 11, 'valid'); fr, bk = s9(fr) + 5 * lag * u ** 2, s9(bk) + 7 * lag * u ** 2; return _skirt(L, ys, bk, fr, p, 3 * (1 - sink / 44))
def _skirt(L, ys, bk, fr, p, wav):   # heavy grey wool, wet at the hem
    m = 13; y1 = ys[-1]; e = [(fr[-1] + (bk[-1] - fr[-1]) * v, y1 + wav * np.sin(v * 9 + 4 * np.pi * p) + 1.4 * np.cos(v * 31)) for v in np.linspace(0, 1, 40)]; k = part(L, L.poly([*zip(fr, ys), *e, *list(zip(bk, ys))[::-1]]), ed.DRESS[0], 2); l_, r_ = np.interp(L.yy, ys, bk), np.interp(L.yy, ys, fr); f = (L.xx - l_) / np.maximum(1, r_ - l_); tone(L, k & (f < .34), 3); tone(L, k & (f < .10), 2); tone(L, k & (f > .74), 1)
    for i in range(1, m):   # box pleats: a dark fold, its lit edge, a softer one beside it
        X_ = lambda y, o=0: np.interp(y, ys, bk) + (np.interp(y, ys, fr) - np.interp(y, ys, bk)) * (i + .35 * np.sin(i * 2.7)) / m + o; w = lambda o, n=1: L.line([(X_(y, o), y) for y in ys] + [(X_(y1, o), y1 + 6)], n) & k; step(L, w(1, 2), -1); step(L, w(-1), 1)
        if i % 3 == 0: step(L, w(4), -1)
    n = blobs(L.m.shape, 61, 20, 2); step(L, k & (L.yy > y1 - 15 - 7 * n), -1); return ink(L)
@lru_cache(6)
def _hem_front(sink, z=1.):   # z = size (drawn anew, 1.75 in c11_shoe)
    L = Layer(); g = FLOOR
    for sd, shoe in ((-1, 0), (1, 1)):
        x = C + sd * 19 * z; k = part(L, L.poly([(x - 9 * z, g - 110 * z), (x + 9 * z, g - 110 * z), (x + 6.5 * z, g - 20 * z), (x - 6.5 * z, g - 20 * z)]), 'coat' if shoe else SK, 4 if shoe else 3); tone(L, k & (L.xx < x - 3 * z), 5 if shoe else 4); tone(L, k & (L.xx > x + 3 * z), 3 if shoe else 2); foot_front(L, x, g + 6, 74 * z, shoe, 0, -sd)
    ys = np.linspace(-40, g - 44 * z + sink, 50); u = np.linspace(0, 1, 50); return _skirt(L, ys, C - (64 * z - 20 * (1 - u)), C + (64 * z - 20 * (1 - u)), .1, 2.5 * z)
def hem_shoes(k=None, d=1, sink=0):
    """Her skirt hem and feet, LARGE. The shoe is ALWAYS her left foot, the bare one her right: never flip(). Middle x 240; the skirt leaves the picture at the top, its hem hangs at y 156 + sink.
    k = 0..8 (8 frames = one cycle = two steps, fractions are fine): side view, soles of the near foot y 200, of the far one y 194; the ground slides 20.8 px per 1 of k, so x = x0 + d * 20.8 * k keeps the feet still.
    d=1 walks right (near foot bare), d=-1 left (near foot in the shoe). k=None: she stands, toes to us, y 206, bare foot screen left, shoe right. sink 0..44 = the hem comes down: she is bending."""
    if k is None: return _hem_front(int(sink)).copy()
    L = _hem_side(round(k * 8) % 64, int(d < 0), int(sink)); return flip(L) if d < 0 else L.copy()

# ---- her long hand, lying down on a floor
@lru_cache(None)
def _hand_floor(k):   # wrist, knuckles; she comes from the upper right, the fingers point left, to him
    L = Layer(); g = FLOOR; wr = [(286, 118), (286, 142), (288, 166), (290, 181)][k]; kn = [(262, 140), (258, 160), (253, 178), (250, 190)][k]
    arm = [(344, -50), (330, 30), (wr[0] + 22, wr[1] - 52), (wr[0] + 6, wr[1] - 14)]; q = part(L, lock(L, arm, 44, .62, 1), ed.DRESS[0], 2); tone(L, q & ~sh(q, 7, 0), 3); tone(L, q & ~sh(q, 3, 0), 4); tone(L, q & ~sh(q, -10, 0), 1)
    for o in (-6, 5): a = L.line(crv([(x + o, y) for x, y in arm], False), 1) & q; step(L, a, -1); step(L, sh(a, -1, 0) & q, 1)
    tube(L, [(wr[0] + 5, wr[1] - 12, 10), (wr[0], wr[1], 9), ((wr[0] + kn[0]) / 2, (wr[1] + kn[1]) / 2 - 2, 11), (*kn, 11)], SK, 3, .8, (-.3, -.9))
    c = part(L, L.poly([(wr[0] - 9, wr[1] - 15), (wr[0] + 19, wr[1] - 21), (wr[0] + 22, wr[1] - 11), (wr[0] - 7, wr[1] - 4)]), 'white', 5); tone(L, c & ~sh(c, 0, 2), 6); tone(L, c & ~sh(c, 0, -2), 3)
    for i, (ox, oy, ln) in enumerate(((10, -7, .84), (4, -3, 1.), (-1, 1, 1.05), (-2, 5, .95))):   # four long fingers, far to near
        bx, by = kn[0] + ox - 6, kn[1] + oy; f = g - 7 + 3.4 * i; T_ = [[(-18, 16), (-32, 38), (-38, 58)], [(-28, 3), (-50, 16), (-60, 99)], [(-32, -3), (-60, 5), (-80, 99)], [(-34, 0), (-66, 2), (-92, 99)]][k]; pts = [(bx + a * ln, min(by + b, f - 1) if b < 90 else f) for a, b in T_]
        tube(L, [(bx + 8, by, 7.2), (bx, by, 6.6), (*pts[0], 5.4), (*pts[1], 4.8), (*pts[2], 3.6)], SK, 4, .8, (-.3, -.9)); s1 = L.m == MATS[SK]
        for (x, y), r in zip(pts[:2], (5, 4.4)): step(L, L.line([(x - 1, y - r + 1), (x + 1, y + r - 2)], 1) & s1, -1); step(L, L.ell(x + 1, y - r * .5, 2.4, 1.6) & s1, 1)
        x, y = pts[2]; tone(L, L.ell(x + (0 if k else 1), y - 1.6, 3.4 if k else 2, 1.8 if k else 3.4) & s1, 6)   # a pale clean nail
    th = [[(-4, 14, 6), (-12, 34, 5), (-15, 50, 3.6)], [(-8, 14, 6), (-24, 28, 5), (-32, 39, 3.6)], [(-10, 9, 6), (-28, 17, 5), (-42, 23, 3.6)], [(-12, 9, 6), (-32, 14, 5), (-48, 17, 3.6)]][k]; tube(L, [(wr[0] - 12, wr[1] + 9, 7.5)] + [(wr[0] - 12 + a, min(wr[1] + 9 + b, g + 7), r) for a, b, r in th], SK, 4, .8, (-.3, -.9)); return ink(L)
def hand_floor(k=3): return _hand_floor(int(np.clip(k, 0, 3))).copy()

# ================================================================== the hunt: shots
def at_(L, x, dy=0): return place(L, round(x) - 240, round(dy))
# ---- c9_lean: two people listening to one phone
LX, LY, LR = 126, 104, 54
@lru_cache(8)
def _lean_dial(ang): L = Layer(); dial(L, LX, LY, LR, ang, 0, .86, .97); return L
@lru_cache(None)
def _lean_body():   # her back comes down in a long arch from the upper left; hair hangs straight down on both sides of the dial
    A, B, F = Layer(), Layer(), Layer(); x, y, r = LX, LY, LR; mat = ed.DRESS[0]
    k = part(A, shape(A, [(-190, -260), (-70, -250), (10, -190), (60, -120), (x + 24, y - 70), (x + 14, y - 30), (x - 44, y - 24), (-30, y - 40), (-120, -90), (-200, -160)]), mat, 2); tone(A, k & ~sh(k, -6, 9), 3); tone(A, k & sh(k, 0, -12) & ~sh(k, 6, -16), 1)
    for p in ([(-60, -200), (0, -120), (44, y - 50)], [(-110, -170), (-50, -90), (10, y - 44)], [(-20, -190), (40, -130), (88, y - 66)]): q = lock(A, p, 9, 0, .3) & k; step(A, q, -1); step(A, sh(q, 2, -1) & k & ~q, 1)
    q = part(A, shape(A, [(x - 62, y - 86), (x - 8, y - 92), (x + 34, y - 72), (x + 26, y - 40), (x - 50, y - 44)]), 'white', 5); tone(A, q & ~sh(q, 0, 2), 6); tone(A, q & (A.yy > y - 56), 4)
    B.put(B.ell(x - 7, y - 4, r * 1.30, r * 1.28) | B.poly([(x - 7 - r * 1.30, y), (x - 7 + r * 1.22, y), (x + r * .8, y + 118), (x + r * .3, y + 140), (x - r * .4, y + 128), (x - r * 1.2, y + 112)]), 'void', S(2))
    for i in range(15): u = i / 14 * 2 - 1; cable(B, [(x + u * r * .8, y + r * .5), (x + u * r * .86, y + 90), (x - 4 + u * r * .84 + 5 * np.sin(i * 2.3), y + 146 + 30 * np.sin(i * 1.9))], 4 + i % 3, 2 + (i % 3 == 0))   # the longest hair hangs under her
    for i in range(17):
        for sd in (-1, 1): u = i / 16; o = r * (1.0 + (.62 if sd < 0 else .30) * u); cable(B, [(x - 8 + sd * 3, y - r * (1.15 + .14 * u)), (x - 4 + sd * o * .62, y - r * (1.0 + .08 * u)), (x - 3 + sd * o, y - r * .35), (x - 3 + sd * o * (1.02 + .02 * np.sin(i * 2)), y + r * .5), (x - 3 + sd * o * (.96 + .05 * np.sin(i * 1.3)), y + r * (2.5 + .45 * np.sin(i * 1.7)))], 3 + i % 3, 2 + i % 2)
    for i in range(4):
        for sd in (-1, 1): o = r * (.95 + .06 * i); cable(F, [(x - 5 + sd * 2, y - r * (1.05 + .03 * i)), (x - 2 + sd * o * .55, y - r * (.95 + .03 * i)), (x - 1 + sd * o * .95, y - r * .30), (x - 1 + sd * o * .99, y + r * .4), (x - 2 + sd * o * (.93 + .06 * np.sin(i * 2)), y + r * (2.3 + .2 * i))], 4 + i % 2, 2 + i % 2)
    return A, B, F
def c9_lean(t, T, c):   # she bends down to him, very slowly, until both have an ear at the same receiver
    import acts_b as ab; a0, a1, b0, b1 = c.on(74), c.off(74), c.on(75), c.off(75); u = float(ease((t - .3) / (b0 - 1.2))); near = float(ease((t - b1 - .1) / 1.2)); y = -round(250 * (1 - u)) + round(3 * near); x = -round(46 * (1 - u) ** 1.4) + round(4 * near)
    ang = 0
    for i in (74, 75):   # each word of the small voice moves the wheel by a hair
        for n in range(6 if i == 75 else 4):
            try: w = c.word(i, n)
            except (IndexError, KeyError): break
            if u > .55 and 0 <= t - w < .34: ang = 3 if t - w < .17 else 2
    seen = t > .30 * b0 + .2; look = seen and t < b0 - .15 or b1 + .5 < t < b1 + 1.4
    dx = round(ab.track(t, (0, 2), (.30 * b0, 2), (.30 * b0 + .25, -7), (b0 - .5, -8), (b0 - .3, 0), (b1 + .4, 0), (b1 + .6, -8), (b1 + 1.4, -8), (b1 + 1.6, 0))); dy = round(ab.track(t, (0, 0), (.30 * b0, 0), (.30 * b0 + .25, -5), (a1 + 1.2, -2), (b0 - .5, 0), (b0 - .3, 1)))
    lid = ab.lids(t, ab.close(t, (0, 'calm'), (.30 * b0 + .1, 'wide'), (b0 - .4, 'low'), (b0 + .5, 'half'), (b1 + .4, 'wide'), (b1 + 1.6, 'low')), .30 * b0 - .3, b1 + 1.45)
    P = ab.face(lid, dx, dy, .82 if seen and t < b0 - .3 else .94, 'uneasy', -round(ab.track(t, (.3 * b0, 0), (.3 * b0 + .3, 3), (b0, 3), (b0 + .5, 1))), 'press' if seen else 'calm', round(ab.track(t, (0, 0), (b0 - .8, 0), (b0 + .2, 2))), 0, ab.breath(t * .7), 1., lean=round(2 * u), px=62)
    A, B, F = _lean_body(); bg = compose(ab.A.EXCH(t, ab.slide(t, T, -4, 4), .55)); sh_ = 1 - .30 * u * np.clip(1 - np.hypot((XX - 170) / 260, (YY - 90) / 200), 0, 1)
    img = front((bg * sh_[..., None]).astype(np.uint8), [(place(q, x, y), 0, 0, l_) for q, l_ in ((A, .78), (B, .85), (_lean_dial(ang), 1.), (F, .95))], .30); img = xn.warm(img, .10 + .06 * np.sin(t * .8)); return dust(over(img, [(L, a, b, l_) for L, a, b, l_ in P]), t, FALL * .5, 18)

# ---- c10_door: the cord pulls him out; the door is made for people of his size
@lru_cache(None)
def _outside():
    q = xn.lay; pr = [(q(f), 0, 0, l_) for f, l_ in ((xn._side_trees, .9), (xn._brick, .86), (xn._ivy, .98), (xn._open, .9))]; leak = Layer(); k = np.zeros(leak.m.shape, bool); w = q(xn._brick)   # the lamps inside shine through the boarded windows
    for x0, x1 in ((140, 174), (184, 218), (294, 328), (342, 376)): k |= leak.rect(x0, 133, x1 - x0, 56)
    k &= (w.m == MATS['void']) & (w.s < .2); leak.put(k, 'eye', np.clip(S(2) - .09 + .07 * blobs(leak.m.shape, 4, 26, 2) - .0016 * np.abs(leak.yy - 158), .05, .4)); return merge(*[p[0] for p in pr[:3]]), pr[3][0], leak
def jamb_hand(L, x, y, u, d=-1):   # four long fingers fold round a door frame at x, one after the other: u 0..4
    for i in range(4):
        k = min(1, max(0, u - i * .8)); yy = y + i * 5.5 - (i == 0)
        if k > 0: ln = (17, 20, 19, 15)[i] * k; q = tube(L, [(x + 5, yy + 1, 2.4), (x - ln * .5, yy - 1.5 * k, 2.2), (x - ln, yy + 3 * k, 1.5)], SK, 4, .8, (-.3, -.9)); tone(L, L.rect(round(x - ln) - 1, round(yy + 3 * k) - 1, 3, 2) & (L.m == MATS[SK]), 6)
@lru_cache(None)
def _jamb(u): L = Layer(); jamb_hand(L, C, 186, u / 4); return L   # u in quarter steps
def c10_door(t, T, c):
    import pwoods; f = t / T; cam = round(-10 + 34 * float(ease(f))); F, op_, leak = _outside(); X0, X1, Y0 = xn.DOOR; X0, X1, Y0 = X0 + cam, X1 - 11 + cam, Y0; img = pwoods.woods_bg(t, 300 - cam // 2, .9)
    fl = 1 + .05 * np.sin(t * 6) * np.sin(t * 1.7); img = over(img, [(F, cam, 0, .92), (leak, cam, 0, .78 * fl), (op_, cam, 0, .9), (xn.lay(xn._yard), cam, 0, .95)]); img = bloom(img, 256 + cam, 160, 150, (190, 112, 40), .07 * fl, 5)
    h = 204; u = max(0, f - .20) / .80; k = 1 + 9.4 * u; hx = 352 + cam - k * h / 16; out = float(ease((f - .66) / .34)); bend = round((86 - 34 * out) / 3) * 3; low = round(17 - 11 * out)   # she can only get through folded over; outside she begins to unfold
    if f > .20:
        her = at_(_walk(round(k * 8) % 64, h, -1, 1, 0, bend, low, 10), hx, 1); fig = over(img, [(her, 0, 0, .74 + .10 * out)]); fig = xn.night(fig, .5); inside = (XX >= X0) & (XX < X1) & (YY >= Y0) & (YY < 236); dark_ = np.clip((XX - X0) / 40, 0, 1)
        m = her.m[PAD:PAD + H, PAD:PAD + W] > 0; am = (her.m[PAD:PAD + H, PAD:PAD + W] == MATS['eye']) | (her.e[PAD:PAD + H, PAD:PAD + W] > 0); shown = m & ((XX < X0 + 3 * max(0, X0 + 26 - hx)) | inside); q = np.where((inside & ~am)[..., None], (fig * (1 - .72 * dark_ * (1 - .5 * out))[..., None]).astype(np.uint8), fig); img = np.where(shown[..., None], q, img)
        hyx = _door_head(bend, low, h); dx_, dy_ = hx - hyx[0], hyx[1] + 1
        if dx_ < X1: img = bloom(img, dx_, dy_, 26 + 16 * out, (255, 172, 66), .42 * fl, 5); img = bloom(img, dx_, dy_, 70, (220, 130, 44), .16 * fl, 5)
    hand = Layer(); hu = 4.2 * float(ease((f - .27) / .20))
    if f > .45:   # the arm that goes with it
        sx, sy = hx - hyx[2], hyx[3] + 8; w = (X0 + 6, 193); 
        if sx < X0 + 40: k_ = part(hand, L_line(hand, [(sx, sy), ((sx + w[0]) / 2 - 10, (sy + w[1]) / 2 + 10), w], 8), ed.DRESS[0], 3); tone(hand, k_ & ~sh(k_, 0, 1), 4)
    img = over(img, [(hand, 0, 0, .9), (place(_jamb(round(hu * 4)), X0 - 1 - C, 0), 0, 0, .9)])
    px = f / .60 * 330; kx = px / 10; x = 250 + cam - px; img = over(img, [(place(xn.lay(xn._yard_front), round(cam * 1.6), 0), 0, 0, .8)]) if f > 2 else img; hx_, hy_ = x - 48, 292 - 363 + 241
    if x > -70:
        me = at_(_him_small(int(kx) % 6), x, 5); img = over(img, [(me, 0, 0, .70 + .25 * min(1, f / .07))])
    cx, cy = hx_, hy_; tr = int(t * 11) % 2
    if cx > -30: img = xn.line_(img, [(cx, cy), (cx * .5 - 30, cy + 13 + tr), (-40, cy + 26)], (8, 10, 16), (96, 136, 160))
    return over(fog(img, t * 2, .55, 150), [(place(xn.lay(xn._yard_front), round(cam * 1.6), 0), 0, 0, .8)])
def L_line(L, pts, w): return L.line(crv(pts, False), w)
@lru_cache(None)
def _him_small(k): return lift(ed._w.phone_stumble(k), 122, 236 - 363)
def _door_head(bend, low, h):   # where dial and shoulder of the folded figure are (px in front of her middle, y); the same sums as in _walk
    a = np.radians(bend); z = h / 214; Y = lambda f: 236 - h * (1 - f); r = lambda px, py: (px * np.cos(a) - (py - Y(.475)) * np.sin(a), Y(.475) + .01 * low * h + px * np.sin(a) + (py - Y(.475)) * np.cos(a)); x, y = r(.042 * h, Y(0) + 14.5 * z * 1.3 + .02 * h); sx, sy = r(0, Y(.27)); return x + .76 * 14.5 * z * np.sin(np.radians(58)), y + .0009 * h * bend, sx, sy

# ---- c10_run: he stumbles towards us, she fills the sky behind him
def c10_run(t, T, c):
    import hunt, pwoods; f = t / T; tq = int(t * 12) / 12; near = min(1., (tq + .08) / T); h = int(236 * 2.75 ** near) // 4 * 4; v = round(.86 - .46 * near, 2); k = tq * 8 / 2.1; w = np.sin(2 * np.pi * (k / 8 - .05))   # drawn anew twelve times a second, she never stops growing; a step takes her a second
    img = compose([(pwoods.once(pwoods.P.sky, 'cloud'), 0, -pwoods.CAM, 1), (pwoods.strip_view(pwoods.once(pwoods.P.strip_, 0), 300, 600, pwoods.CAM), 0, -30, .9), (hunt.ahead(t, 1.25), 0, 0, .9)]); img = fog(img, t, 1., 50, (74, 104, 126))
    top = round(24 - 48 * near) + round((2 + 4 * near) * np.cos(4 * np.pi * (k / 8 - .02))); her = place(_front(round(k * 4) * 2 % 64, h, 1, 0, 10, h + 10, v), round(14 - 2 * near), top - 10); a = .40 + .60 * float(ease((f - .02) / .30)); x = 214 + round(5 * np.sin(t * 2.1)); s_ = np.clip(1 - np.hypot((XX - x) / 26, (YY - 236) / 5), 0, 1); img = (img * (1 - .5 * (s_ > .25))[..., None]).astype(np.uint8); o = xn.night(over(img, [(her, 0, 0, .62 + .22 * near)]), .5)
    img = (img + (o.astype(np.float32) - img) * np.where(YY > 150, a * (1 - .30 * np.clip((YY - 150) / 70, 0, 1) * (1 - near)), a)[..., None]).astype(np.uint8)
    R = 14.5 * h / 214; dx, dy = 254 - 2 * near - round(.026 * h * w), top + 1.3 * R; fl = 1 + .05 * np.sin(t * 5.3)   # ten small lamps, seen before anything else of her
    img = dialled(img, 0, 10, dx, dy, R, .9 * fl); img = bloom(img, dx, dy, 3.1 * R, (255, 168, 66), .30 * fl, 6); img = bloom(img, dx, dy + 40, 150, (210, 124, 48), .14 * near * fl, 6); img = fog(img, t * 1.4 + 9, .75 - .35 * near, 150)
    kk = int(t * 13) % 6; trip = max(0, 1 - abs(f - .56) / .035); x = 214 + round(5 * np.sin(t * 2.1)) + round(4 * trip); y = 1 + round(5 * trip); me = _run_front(kk); hx, hy = x + 111 - 118 + (1, 0, -1)[kk % 3] * (1 if kk < 3 else -1), 236 - 363 + 286 + (2, 0, -3)[kk % 3] + y
    img = over(img, [(place(me, x - 240, y), 0, 0, .90 + .10 * near)])
    tr = int(t * 11) % 2; return xn.line_(img, [(hx, hy), (hx - 34, hy + 38 + tr), (hx - 96, 292)], (6, 8, 13), (104, 146, 168), 2)   # the cord runs past us, tight
@lru_cache(None)
def _run_front(k): return lift(ed._w.phone_run_front(k), 122, 236 - 363)

# ---- c11_shoe: she looks down at herself
@lru_cache(None)
def _wetroad():   # the ground at her feet, near: wet tar with the red box in it
    L = Layer(); g = streaks(L.m.shape, 6, 5, 26); n = blobs(L.m.shape, 8, 40, 3); L.put(L.m == 0, 'fog3', np.clip(.24 + .10 * n - .0006 * np.abs(L.yy - 60), .05, 1)); k = L.yy > 148 + 2 * np.sin(L.xx / 30); L.put(k, 'road', np.clip(.40 + .0016 * (L.yy - 148) + .07 * g + .09 * n, 0, 1)); tufts(L, -30, 510, 149, 'grass', 5, 3, 9, .24); q = k & (.55 * n + .7 * streaks(L.m.shape, 9, 3, 60) > .22); L.put(q, 'fog3', np.clip(.40 + .07 * g + .0010 * (L.yy - 150), 0, 1)); return L
def c11_shoe(t, T, c):   # she does not move; then the dial goes down; one shoe, one bare foot; and the hands come apart
    a, b = .40 * T, .70 * T
    if a <= t < b:
        u = (t - a) / (b - a); fl = 1 + .02 * np.sin(t * 9); red = lamp(20, 190, 330, fl, 1.2, .5); L = _hem_front(0, 1.75); y = -round(3 + 5 * u); img = compose([(_wetroad(), 0, y, .66 + .5 * red)]); img = bloom(img, 6, 90, 150, (190, 74, 44), .22 * fl, 6); m = np.clip(1 - np.abs(XX - 34 - 3 * np.sin(YY / 5 + t * .9)) / 40, 0, 1) * (YY > 150); img = (img + (np.array((206, 70, 48)) - img) * (np.floor(m * 4 + BAYER * .9) / 4 * .34)[..., None]).astype(np.uint8)
        r_ = L.copy(); r_.m[:] = 0; yy = np.arange(L.m.shape[0]); src = 2 * (FLOOR + 6 + PAD) - yy; ok = (src >= 0) & (src < L.m.shape[0]) & (yy > FLOOR + 6 + PAD); r_.m[ok], r_.s[ok] = L.m[src[ok]], L.s[src[ok]]; r_.m[(np.sin(L.yy * 1.7 + L.xx / 11 + round(t * 3)) > .45)] = 0; o = over(img, [(r_, 0, y, .5)]); img = (img + (o.astype(np.float32) - img) * .5).astype(np.uint8)   # their wet mirror
        s_ = np.clip(1 - np.hypot((XX - 240) / 104, (YY - 205 - y) / 12), 0, 1); img = (img * (1 - .5 * np.floor(s_ * 3 + BAYER) / 3)[..., None]).astype(np.uint8); img = over(img, [(L, 0, y, .98 + .34 * lamp(60, 190, 300, fl))]); g = max(0, 1 - abs(u - .52) / .13); bx, by = 240 + round(1.75 * (19 + .62 * 11.1)), FLOOR + 6 - round(.23 * 74 * 1.75) + y
        if g > 0: img = bloom(img, bx, by, 15, (255, 214, 130), .55 * g, 4); [img.__setitem__((by + j, bx + i), (255, 236, 176)) for i, j in ((0, 0),) + ((1, 0), (-1, 0), (0, 1), (0, -1)) * (g > .6)]   # the buckle, once
        return fog(img, t, .5, 150)
    tip = round(3 * float(ease((t - .10 * T) / (.27 * T)))) / 3 if t < a else 1.; tip = min(1., round(6 * float(ease((t - .10 * T) / (.27 * T)))) / 6) if t < a else 1.; ap = 0. if t < b else round(8 * float(ease((t - b - .05 * T) / (.17 * T)))) / 8; D_ = pbox.drift(t, T, 3, -3); fl = 1 - .16 * (np.sin(t * 1.7) > .97)
    return pbox.roadside(t + 90, figs=[pbox.me('look')], before=[(_turn(0, 196, 1, 0, 1, tip, ap), 116, 0, 1.22 + .55 * lamp(190, 150, 120, fl))], x=150, vx=390, drift=D_, on=fl, strip=0)

if __name__ == '__main__':
    import time; O = '/tmp/claude-0/s/391580751063/scratchpad/op/dialop/'; b = Layer(); b.put(b.xx > -99, 'sky', .22)
    P = lambda *l: compose([(b, 0, 0, 1)] + [(merge((x, dx, 0)), 0, 0, 1) for x, dx in l]); t = time.time()
    v = [P((big(), 0)), P((standing(), -120), (sil(), 0), (sil(1, 1), 80), (sil(0, -2), 140)), P((bent(), 0)), P((hand_glass(), 0))]; print(time.time() - t)
    Image.fromarray(up(np.vstack([np.hstack(v[:2]), np.hstack(v[2:])]), 2)).save(O + 'all.png')
