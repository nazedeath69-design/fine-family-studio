# Edith Crane, night operator, about 30, sixty-eight years ago; and Mr Pell. One drawing at any size: every outline goes through a frame P (size z, place, tilt), so nothing is ever a scaled pixel. Lit from the LEFT by her desk lamp.
#   bust(mood, mouth=0, look=(0, 0), lid=None, tilt=0, head=(0, 0))   close-up, middle x 240, eyes y 104, chin y 163, brooch y 202. moods: MOODS
#   desk(mood, mouth=0, look=(0, 0), lid=None, tilt=0, arms='fold')   waist up behind her desk (desk top y 186), head 65 px. arms: fold, cup, cup1 (her other hand is busy), write0..write3
#   seated(stage=0)    small, from behind, facing the board: middle x 240, crown y 122, seat y 205. Put the chair over or under it yourself
#   behind(stage)      0..3 in quarters, from behind, waist up, x 240: the bun comes loose and becomes shiny black cables that run off the bottom
#   pell()             full figure for a doorway, x 240, crown y 38, soles y 236, lantern in his right hand (screen left) at PELL_LAMP
#   DRESS, collar(L, P, z), brooch(L, x, y): the dress colour and the two things the Operator still wears. P = frame(z, cx, cy): (a, b) of the close-up -> screen
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from functools import lru_cache
from engine.wpx import *
import exch_then as E
_w = tall('wren'); S, crv, grow, shape, part, tone, step, lock, strand, ink, tube = (getattr(_w, n) for n in 'S crv grow shape part tone step lock strand ink tube'.split())
LEFT = (-.62, -.78); C = 240; DRESS = ('white', 3); COLLAR = ('white', 6)   # grey cloth, white cotton
def frame(z=1., cx=C, cy=186, tilt=0.):   # the pit of her neck (0, 186) lands on (cx, cy); tilt in degrees turns the drawing round it, not the pixels
    c, n = np.cos(np.radians(tilt)), np.sin(np.radians(tilt)); return lambda a, b: (cx + z * (a * c - (b - 186) * n), cy + z * (a * n + (b - 186) * c))
BIG, MID = (1., C, 186), (.62, C, 128)
def Q(L, P, pts): return shape(L, [P(*p) for p in pts])
def lk(L, P, z, pts, w, *a): return lock(L, [P(*p) for p in pts], max(1, w * z), *a)
def st(L, P, pts): return strand(L, [P(*p) for p in pts])

# ================================================================== what the Operator still wears
def brooch(L, x, y, r=7):   # ten small pearls round a dark stone. Look at it again when you have seen the dial
    x, y = round(x), round(y); k = part(L, L.ell(x, y, r + 1.4, r + 1.4), 'glow', 1); tone(L, k & (L.xx + L.yy < x + y), 2)
    for i in range(10): a = 2 * np.pi * (i + .5) / 10; px, py = round(x + r * .82 * np.cos(a)), round(y + r * .82 * np.sin(a)); s_ = 2 if r > 5 else 1; L.put(L.rect(px - s_ // 2, py - s_ // 2, s_, s_), 'glow', S(4)); L.put(L.rect(px - s_ // 2, py - s_ // 2, 1, 1), 'white', S(7))
    L.put(L.ell(x, y, r * .45, r * .45), 'void', S(3)); L.put(L.rect(x - 1 - (r > 5), y - 1 - (r > 5), 1 + (r > 5), 1), 'white', S(6))
def collar(L, P, z=1.):   # round white collar, two leaves that meet under the brooch
    for sd in (1, -1):
        k = part(L, Q(L, P, [(sd * 1, 200), (sd * 9, 192), (sd * 19, 181), (sd * 30, 181), (sd * 45, 189), (sd * 51, 200), (sd * 45, 212), (sd * 27, 218), (sd * 10, 213)]), 'white', 6 if sd < 0 else 5); tone(L, k & ~sh(k, 0, 2 if z > .8 else 1), 7 if sd < 0 else 6); step(L, k & ~sh(k, 0, -2 if z > .8 else -1), -1)
        step(L, k & lk(L, P, z, [(sd * 27, 184), (sd * 33, 196), (sd * 30, 212)], 5, 0, .3), -1)
        if z > .8: q = k & sh(k, 0, -4) & ~sh(k, 0, -5) & (L.xx.astype(int) % 4 < 2); step(L, q, -2)   # fine stitching along the hem
    x, y = P(0, 203); brooch(L, x, y, max(3, round(7 * z)))

# ================================================================== the head
# mood: brow lift, inner ends up, lids, mouth shape
MOODS = dict(warm=(1, 0, 'calm', 'smile'), smile=(2, 0, 'soft', 'grin'), listen=(2, 1, 'calm', 'kind'), ask=(3, 4, 'calm', 'kind'), busy=(0, 1, 'calm', 'flat'), torn=(1, 5, 'soft', 'press'), brave=(1, 5, 'soft', 'smile'), guilt=(-1, 6, 'low', 'sad'), empty=(-1, 1, 'half', 'flat'), gone=(-2, 2, 'half', 'flat'))
LIDS = dict(down=.16, calm=.82, wide=1.0, soft=.68, low=.6, half=.36)
def b_back(L, P, z, bun=True):   # bun, back hair, neck
    if bun:
        k = part(L, Q(L, P, [(-23, 36), (-25, 22), (-15, 9), (3, 5), (20, 11), (27, 24), (23, 38), (0, 46)]), 'wood', 2)
        for pts, w, n in (([(-20, 34), (-17, 17), (1, 10), (17, 18)], 9, 3), ([(22, 34), (20, 20), (4, 13), (-9, 20)], 8, 2), ([(-13, 35), (-9, 22), (3, 18), (12, 25)], 7, 3), ([(14, 36), (12, 26), (3, 24), (-3, 30)], 6, 2)):
            q = k & lk(L, P, z, pts, w, .3, .5); tone(L, q, n); tone(L, q & ~sh(q, 0, 1), n + 1); step(L, sh(q, 1, 1) & k & ~q, -1)
        tone(L, k & lk(L, P, z, [(-18, 24), (-12, 14), (0, 9)], 3, .2, .4), 5)
    k = part(L, Q(L, P, [(-46, 66), (-50, 92), (-47, 116), (-38, 124), (38, 124), (47, 116), (50, 92), (46, 66), (0, 36)]), 'wood', 1)
    k = part(L, Q(L, P, [(-15, 146), (15, 146), (17, 172), (24, 192), (0, 206), (-24, 192), (-17, 172)]), 'skin', 5); tone(L, k & Q(L, P, [(-3, 146), (30, 140), (34, 196), (4, 206), (2, 180)]), 4); tone(L, k & Q(L, P, [(-24, 140), (28, 140), (24, 172), (6, 179), (-14, 170)]), 3)   # shadow of the chin
    step(L, k & st(L, P, [(-9, 176), (-4, 190), (-2, 198)]), -1); step(L, k & st(L, P, [(12, 178), (6, 191), (3, 198)]), -1)
def b_face(L, P, z):
    for sd in (-1, 1):
        k = part(L, Q(L, P, [(sd * 41, 100), (sd * 48, 96), (sd * 52, 102), (sd * 50, 115), (sd * 45, 122), (sd * 41, 119)]), 'skin', 6 if sd < 0 else 4); tone(L, k & Q(L, P, [(sd * 44, 103), (sd * 48, 101), (sd * 48, 110), (sd * 45, 116)]), 4 if sd < 0 else 3)
    e = Q(L, P, [(-51, 121), (-48, 118), (-45, 121), (-48, 125)]); L.put(grow(e) & ~e, 'void', S(2)); L.put(e, 'white', S(7))   # a pearl at the ear
    f = part(L, Q(L, P, [(-42, 70), (-44, 94), (-42, 116), (-36, 135), (-25, 151), (-11, 161), (0, 164), (11, 161), (25, 151), (36, 135), (42, 116), (44, 94), (42, 70), (0, 50)]), 'skin', 6)
    tone(L, f & Q(L, P, [(60, 70), (31, 74), (34, 100), (36, 116), (26, 134), (18, 150), (4, 159), (-3, 170), (40, 174), (62, 116)]), 5); tone(L, f & Q(L, P, [(60, 86), (41, 90), (40, 118), (31, 139), (17, 155), (4, 162), (40, 176), (66, 126)]), 4)
    tone(L, f & Q(L, P, [(-52, 46), (52, 46), (46, 82), (26, 84), (6, 72), (-16, 80), (-38, 92), (-50, 96)]), 5)   # shadow of the hair
    for sd in (-1, 1): tone(L, f & Q(L, P, [(sd * 8, 97), (sd * 14, 91), (sd * 30, 91), (sd * 36, 97), (sd * 28, 95), (sd * 15, 96)]), 5 if sd < 0 else 4)
    tone(L, f & Q(L, P, [(-38, 118), (-29, 122), (-16, 122), (-17, 129), (-24, 134), (-33, 131)]), 7); tone(L, f & Q(L, P, [(-7, 154), (0, 152), (6, 154), (2, 158), (-4, 158)]), 7); tone(L, f & Q(L, P, [(-14, 76), (-2, 74), (4, 80), (-2, 86), (-12, 86)]), 7)
    for a in (-29, 29): x, y = P(a, 128); L.put(L.ell(x, y, 9 * z, 4.5 * z) & f & (((L.xx + L.yy).astype(int) % 2) == 0), 'red', S(7))
    # nose: short and straight, a soft shadow on the far side
    tone(L, Q(L, P, [(2, 104), (4, 112), (7, 122), (6, 127), (1, 127), (3, 118), (1, 108)]), 5); tone(L, st(L, P, [(-1, 102), (-1, 119)]), 7); tone(L, Q(L, P, [(-4, 120), (0, 118), (2, 122), (-1, 124)]), 7)
    tone(L, st(L, P, [(-6, 124), (-3, 128), (1, 129), (5, 127), (7, 124)]), 4)
    for a in (-4, 3): x, y = P(a, 126); tone(L, L.rect(round(x), round(y), max(1, round(2.4 * z)), 1), 2)
    return f
def b_front(L, P, z):   # parted hair swept back over the ears, headset band, pencil
    k = part(L, Q(L, P, [(-46, 104), (-51, 86), (-47, 62), (-31, 44), (-6, 36), (16, 37), (38, 49), (50, 70), (51, 90), (45, 106), (41, 96), (36, 82), (26, 71), (13, 62), (-4, 71), (-24, 80), (-37, 91), (-41, 102)]), 'wood', 2)
    for pts, w, n in (([(12, 40), (-16, 46), (-36, 64), (-46, 96)], 11, 3), ([(12, 44), (-12, 54), (-32, 72), (-43, 100)], 11, 2), ([(12, 50), (-8, 62), (-26, 76), (-41, 94)], 10, 3), ([(12, 57), (-3, 68), (-18, 77), (-30, 84)], 6, 2),
                      ([(14, 40), (33, 50), (45, 70), (47, 98)], 10, 2), ([(14, 46), (30, 58), (41, 76), (45, 98)], 9, 2), ([(14, 54), (27, 66), (37, 80), (42, 94)], 7, 1)):
        q = k & lk(L, P, z, pts, w, .3, .5); tone(L, q, n); tone(L, q & ~sh(q, 0, 1) & ~sh(q, 1, 0), n + 1); step(L, sh(q, 0, 1) & k & ~q, -1)
    q = k & (Q(L, P, [(-40, 70), (-30, 56), (-14, 48), (-10, 53), (-26, 64), (-35, 78)])); tone(L, q & ((L.xx + 2 * L.yy).astype(int) % 5 > 1), 4); tone(L, q & Q(L, P, [(-34, 66), (-26, 58), (-18, 54), (-22, 60), (-30, 70)]) & ((L.xx + 2 * L.yy).astype(int) % 5 > 2), 5)   # a comb of lamplight
    tone(L, k & st(L, P, [(13, 37), (12, 50), (13, 61)]), 0)   # the parting
    for pts in ([(-42, 98), (-40, 108), (-43, 116)], [(42, 96), (40, 106), (43, 113)]): q = lk(L, P, z, pts, 3, .2, .8); L.put(grow(q) & ~q & (L.m == MATS['skin']), 'skin', S(4)); L.put(q, 'wood', S(3 if pts[0][0] < 0 else 2))   # one loose hair at each temple
def headset(L, P, z):
    b = [P(*p) for p in crv([(-52, 100), (-54, 74), (-39, 48), (-14, 36), (0, 34), (14, 36), (39, 48), (54, 74), (52, 100)], False)]; w = max(2, round(4 * z)); k = L.line(b, w); L.put(grow(k) & ~k, 'void', S(2)); L.put(k, 'metal', S(4)); L.put(k & ~sh(k, 1, 1), 'metal', S(6)); L.put(k & (L.xx > P(20, 60)[0]), 'metal', S(3)); L.put(k & ~sh(k, 0, 1) & (np.abs(L.xx - P(-26, 60)[0]) < 9 * z), 'metal', S(7))
    x, y = P(53, 110); k = part(L, L.ell(x, y, 9 * z, 15 * z), 'void', 5); tone(L, k & L.ell(x - 2 * z, y - 2 * z, 6 * z, 11 * z), 7); r = k & L.ell(x - z, y, 5.5 * z, 9.5 * z); L.put(r, 'glow', S(2)); L.put(r & ~sh(r, 1, 1), 'glow', S(4)); L.put(r & L.ell(x, y, 3 * z, 6 * z), 'void', S(4))
    m = lk(L, P, z, [(52, 124), (47, 141), (36, 152), (25, 157)], 4, .8, .9); L.put(grow(m) & ~m, 'void', S(2)); L.put(m, 'metal', S(4)); L.put(m & ~sh(m, 1, 1), 'metal', S(6))   # the arm of the mouthpiece
    k = part(L, Q(L, P, [(27, 154), (20, 152), (14, 151), (14, 165), (21, 163), (27, 161)]), 'void', 6); tone(L, k & ~sh(k, 0, 1), 7); q = lk(L, P, z, [(17, 151), (13, 157), (14, 165)], 3.4, .9, .9); L.put(grow(q) & ~q, 'void', S(2)); L.put(q, 'glow', S(3)); L.put(q & ~sh(q, 1, 1), 'glow', S(5))
def pencil(L, P, z):   # behind the ear on the side of the lamp
    a, b = np.array(P(-73, 71)), np.array(P(-41, 96)); u = (b - a) / np.hypot(*(b - a)); w = max(2, round(5 * z)); at = lambda f: tuple(a + (b - a) * f); sg = lambda f, g: L.line([at(f), at(g)], w)
    k = sg(0, .8); L.put(grow(k) & ~k, 'void', S(2)); L.put(k, 'glow', S(3)); L.put(k & ~sh(k, 0, 1), 'glow', S(5)); L.put(k & ~sh(k, 0, -1), 'glow', S(2)); q = sg(0, .1); L.put(q, 'red', S(5)); q = sg(.13, .2); L.put(q, 'metal', S(6))
    n = np.array([-u[1], u[0]]) * w * .5; t = np.array(at(.8)); k = L.poly([tuple(t + n), tuple(t - n), tuple(b)]); L.put(grow(k) & ~k & (L.m != MATS['glow']), 'void', S(2)); L.put(k, 'paper', S(6)); L.put(L.line([at(.94), at(1)], 1), 'void', S(2))
def eye(L, P, z, sd, lid, dx, dy, dim=0):   # brown, with a lit underside; lashes that turn up
    X, Y, w, h = sd * 22.5, 106, 12.2, 9.6; p = lambda u, v: (X + sd * u * w, Y + v); sk = 6 - (sd > 0); s_ = lambda n: S(max(0, n - dim)); V = lambda pts: Q(L, P, [p(*q) for q in pts]); T_ = lambda pts: st(L, P, [p(*q) for q in pts]); ln = max(1, round(2 * z)); hi = 1 if z < .8 else 2
    if lid in ('shut', 'happy'):
        up = lid == 'happy'; k = lk(L, P, z, [p(-1, 3), p(-.5, h * .42), p(.1, h * .55), p(.65, h * .4), p(1.1, 0)] if not up else [p(-1, 5), p(-.6, 0), p(0, -2.5), p(.6, -.5), p(1.12, 4)], 3.2, .6, .5); L.put(k, 'void', S(2)); 
        L.put(L.line([P(*p(.95, 1 if not up else 3)), P(*p(1.32, 2 if not up else 0))], 1), 'void', S(2)); L.put(T_([(-.7, -h * .55), (0, -h * .8), (.8, -h * .45)]), 'skin', S(sk - 2)); 
        if up: L.put(T_([(-.6, 9), (0, 7.5), (.6, 9)]), 'skin', S(sk - 1))
        return
    up, dn = h * LIDS[lid], h * (.82 if lid != 'down' else .46)
    op = V([(-1, 3.4), (-.72, -up * .5), (-.2, -up), (.4, -up * .95), (.86, -up * .46), (1.05, 0), (.66, dn * .78), (0, dn), (-.62, dn * .85)]); L.put(op, 'white', s_(6 if sd < 0 else 5)); L.put(op & ~sh(op, 0, ln), 'white', s_(4))
    x, y = P(X, Y); x, y = round(x + dx), round(y + dy); rx, ry = w * .66 * z, h * .88 * z; I = op & L.ell(x, y, rx, ry); L.put(I, 'void', S(2)); J = I & L.ell(x, y, rx - 1.2, ry - 1.2); L.put(J, 'wood', s_(4)); L.put(J & (L.yy > y), 'wood', s_(5)); L.put(J & L.ell(x, y + 4.5 * z, rx * .66, ry * .45), 'wood', s_(6))
    L.put(op & L.ell(x, y, rx * .48, ry * .5), 'void', S(1)); L.put(I & (L.yy < y - ry * .55), 'void', S(2))
    if not dim and lid != 'down': L.put(op & L.rect(x - 1 - 2 * hi, y - round(5 * z), 2 * hi, 2 * hi), 'white', S(7), .85); L.put(op & L.rect(x + hi + 1, y + round(3 * z), hi, hi), 'white', S(6))
    elif dim < 3: L.put(op & L.rect(x - hi - 1, y - round(4 * z), hi, hi), 'white', S(5))
    k = sh(op, 0, -1) | sh(op, sd, -1)
    if z > .8: k |= sh(op, 0, -2) | (sh(op, 2 * sd, -2) & (sd * (L.xx - P(X, Y)[0]) > w * .4))
    k &= ~op & (L.yy < P(X, Y + 2)[1]); L.put(k, 'void', S(2)); L.put(L.line([P(*p(.92, -2)), P(*p(1.36, -5.5))], 1) | (L.line([P(*p(.7, -5)), P(*p(1.1, -9))], 1) if z > .8 else False), 'void', S(2))
    j = T_([(-.75, -h * .8 - 1), (0, -h * 1.05 - 2.4), (.85, -h * .7 - 1)]) & ~k & ~op; L.put(j, 'skin', S(sk - 2)); j = sh(op, 0, 1) & ~op & (L.yy > y + 2 * z); L.put(j, 'skin', S(sk - 2)); q = P(*p(-1, 3)); L.put(L.rect(round(q[0]) - (sd < 0), round(q[1]) - 1, hi, hi), 'plum', S(6))
    if lid == 'down': L.put(T_([(-.8, -h * .2), (0, -h * .5), (.9, -h * .2)]), 'skin', S(sk - 1))
    if lid in ('low', 'half'): L.put(sh(j, 0, round(4 * z)) & (np.abs(L.xx - P(X, Y)[0]) < w * z * .7), 'skin', S(sk - 2))   # tired: a second line under the eye
def brows(L, P, z, up, inner):
    for sd in (-1, 1): x, y = 22.5, 86 - up; k = lk(L, P, z, [(sd * (x - 12), y + 3 - inner), (sd * (x - 3), y - 1 - inner * .4), (sd * (x + 7), y - .5), (sd * (x + 15), y + 5)], 4.4, .1, .45); L.put(k, 'wood', S(2)); tone(L, k & ~sh(k, 0, 1), 3)
SHAPES = dict(smile=(-3.4, 14, 0), grin=(-4.6, 16, 1), kind=(-1.4, 12, 0), flat=(.4, 11, 0), press=(1., 11, 2), sad=(2.4, 10.5, 0))   # corners, half width, extra
def mouth(L, P, z, m, o):   # o = 0 shut, 1 half, 2 open: soft red lips
    e, w, x_ = SHAPES[m]; y = 143; hi = z > .8; o = min(o, 2); h = (0, 3, 6)[o]
    if o: w -= 1.8 * o
    a = [(-w, y + e), (-w * .5, y - 2.4 + e * .4), (-2.2, y - 3.8), (0, y - 2.8), (2.2, y - 3.8), (w * .5, y - 2.4 + e * .4), (w, y + e)]; up = Q(L, P, a + [(w * .5, y + e * .25 + .8), (0, y + 1), (-w * .5, y + e * .25 + .8)])
    lo = Q(L, P, [(-w, y + e), (-w * .5, y + e * .25), (0, y + .6), (w * .5, y + e * .25), (w, y + e), (w * .55, y + h + 4 + e * .2), (0, y + h + 5.6 - x_ * .4), (-w * .55, y + h + 4 + e * .2)])
    L.put(lo, 'plum', S(6)); L.put(up, 'plum', S(5)); L.put(lo & ~sh(lo, 0, -1), 'plum', S(5))
    if hi: L.put(Q(L, P, [(-5, y + h + 2), (0, y + h + 1.6), (3, y + h + 2), (0, y + h + 3.4)]) & lo, 'plum', S(7))
    if o:
        k = Q(L, P, [(-w + 2, y + e * .7), (-w * .45, y - .6 + e * .2), (0, y), (w * .45, y - .6 + e * .2), (w - 2, y + e * .7), (w * .5, y + h * .8), (0, y + h + .6), (-w * .5, y + h * .8)]); L.put(k, 'red', S(0)); L.put(k & (L.yy < P(0, y + 1.4 + o)[1]), 'white', S(6)); 
        if o == 2: L.put(k & Q(L, P, [(-6, y + h + 1), (0, y + h - .6), (6, y + h + 1), (0, y + h + 4)]), 'plum', S(5))
    else: L.put(st(L, P, [(-w, y + e), (-w * .5, y + e * .25 + .3), (0, y + .8), (w * .5, y + e * .25 + .3), (w, y + e)]), 'red', S(1))
    for sd in (-1, 1):
        q = P(sd * (w + 1), y + e - (e < 0)); L.put(L.rect(round(q[0]) - (sd < 0) * hi, round(q[1]), 1 + hi, 1 + hi), 'skin', S(4 if sd < 0 else 3))
        if e < -3: L.put(st(L, P, [(sd * (w + 4), y - 10), (sd * (w + 7), y - 4), (sd * (w + 5), y + 1)]), 'skin', S(5 if sd < 0 else 4))
        elif e > 1: L.put(st(L, P, [(sd * (w + 1), y - 9), (sd * (w + 5), y - 2), (sd * (w + 5), y + 5)]), 'skin', S(5 if sd < 0 else 4))
    L.put(st(L, P, [(-4, y + h + 8), (0, y + h + 9), (4, y + h + 8)]), 'skin', S(5))
def b_body(L, P, z):   # grey wool with a row of small buttons; shoulders, no arms
    k = part(L, Q(L, P, [(-22, 184), (-52, 194), (-78, 206), (-89, 224), (-80, 250), (-62, 274), (-55, 300), (-60, 330), (60, 330), (55, 300), (62, 274), (80, 250), (89, 224), (78, 206), (52, 194), (22, 184)]), *DRESS); g = streaks(L.m.shape, 61, 2, 5, axis=0, keep=.6)
    tone(L, k & Q(L, P, [(-96, 190), (-50, 188), (-34, 214), (-42, 262), (-50, 330), (-110, 330)]), 4); tone(L, k & Q(L, P, [(34, 180), (100, 190), (110, 330), (44, 330), (38, 280), (48, 236)]), 2)
    if z > .8: step(L, k & (g > .8) & (L.xx < C + 30) & (L.xx.astype(int) % 3 == 0), 1)
    for pts, w in (([(-46, 214), (-36, 240), (-40, 276)], 8), ([(-22, 222), (-18, 252), (-22, 300)], 6), ([(24, 222), (22, 252), (24, 300)], 6), ([(50, 212), (38, 242), (42, 280)], 8), ([(-70, 220), (-60, 240), (-58, 262)], 7), ([(66, 220), (58, 240), (56, 264)], 7)):
        step(L, k & lk(L, P, z, pts, w, 0, .3), -1); step(L, k & lk(L, P, z, [(a + w * .8, b + 1) for a, b in pts], w * .5, 0, .3), 1)
    for a in (-6, 6): step(L, k & st(L, P, [(a, 214), (a, 330)]), -1)
    for b in (226, 246, 266, 286): x, y = P(0, b); r = max(1.5, 3.2 * z); q = part(L, L.ell(round(x), round(y), r, r), 'white', 5); L.put(L.rect(round(x) - 1, round(y) - 1, 1, 1), 'white', S(7))
def sleeve(L, P, z, sd):   # upper arm for the close-up
    k = part(L, Q(L, P, [(sd * 56, 200), (sd * 76, 199), (sd * 94, 212), (sd * 103, 238), (sd * 106, 330), (sd * 72, 330), (sd * 72, 250), (sd * 62, 222)]), 'white', 4 if sd < 0 else 2); tone(L, k & ~sh(k, 2, 2), 5 if sd < 0 else 3); 
    for pts in ([(sd * 64, 204), (sd * 72, 222), (sd * 76, 250)], [(sd * 78, 202), (sd * 84, 222), (sd * 86, 260)], [(sd * 92, 214), (sd * 95, 240), (sd * 96, 290)]): q = lk(L, P, z, pts, 6, 0, .3); step(L, k & q, -1); step(L, k & sh(q, -2, 0) & ~q, 1)
@lru_cache(None)
def _back(z, cx, cy, tilt, bun=True): L = Layer(); b_back(L, frame(z, cx, cy, tilt), z, bun); return L
@lru_cache(None)
def _face(z, cx, cy, tilt): L = Layer(); b_face(L, frame(z, cx, cy, tilt), z); return L
@lru_cache(None)
def _front(z, cx, cy, tilt): L = Layer(); P = frame(z, cx, cy, tilt); b_front(L, P, z); pencil(L, P, z); headset(L, P, z); return L
@lru_cache(None)
def _body(z, cx, cy, arms=True):
    L = Layer(); P = frame(z, cx, cy)
    b_body(L, P, z)
    if arms: [sleeve(L, P, z, sd) for sd in (1, -1)]
    return L
@lru_cache(None)
def _collar(z, cx, cy): L = Layer(); collar(L, frame(z, cx, cy), z); return L
@lru_cache(256)
def _look(z, cx, cy, tilt, mood, o, dx, dy, lid):   # eyes, brows, mouth on their own layer
    L = Layer(); P = frame(z, cx, cy, tilt); up, inner, l, m = MOODS[mood]; dim = dict(empty=2, gone=4).get(mood, 0)
    for sd in (-1, 1): eye(L, P, z, sd, lid or l, dx, dy, dim)
    brows(L, P, z, up, inner); mouth(L, P, z, m, o); return L
@lru_cache(256)
def _whole(fr, mood, o, look, lid, tilt, head): 
    h = [(q, *head) for q in (_back(*fr, tilt), _face(*fr, tilt), _look(*fr, tilt, mood, o, *look, lid), _front(*fr, tilt))]; return merge(_body(*fr, fr == BIG), *h, _collar(*fr))
def bust(mood='warm', mouth=0, look=(0, 0), lid=None, tilt=0, head=(0, 0)): return _whole(BIG, mood, int(mouth), tuple(int(v) for v in look), lid, tilt, tuple(int(v) for v in head)).copy()

@lru_cache(None)
def hand_ear():   # close-up: her left hand presses the earpiece to her ear; back of the hand to us
    L = Layer(); k = tube(L, [(C + 100, 330, 27), (C + 112, 262, 25), (C + 104, 214, 19), (C + 92, 178, 14)], 'white', 2, 1.5, LEFT)
    for pts in ([(C + 96, 192), (C + 104, 220), (C + 100, 262)], [(C + 112, 210), (C + 120, 240), (C + 114, 290)]): q = lock(L, pts, 7, 0, .3); step(L, k & q, -1); step(L, k & sh(q, -3, 0) & ~q, 1)
    b = part(L, shape(L, [(C + 76, 174), (C + 66, 152), (C + 63, 134), (C + 69, 122), (C + 83, 120), (C + 92, 131), (C + 97, 150), (C + 101, 168)]), 'skin', 5); tone(L, b & (L.xx > C + 86), 4); tone(L, b & (L.xx < C + 72), 6)
    for i, p in enumerate(([(88, 130), (82, 112), (70, 101)], [(82, 128), (72, 109), (60, 100)], [(76, 129), (64, 113), (52, 107)], [(71, 134), (59, 121), (49, 117)])):
        q = part(L, lock(L, [(C + a, y) for a, y in p], 9.5 - .5 * i, .7, .95), 'skin', 5 + (i > 0)); tone(L, q & ~sh(q, 1, 2), 7 if i else 6); tone(L, q & ~sh(q, -1, -2), 4); a, y = p[-1]; L.put(L.rect(C + a - 1, y - 1, 4, 3), 'plum', S(7)); L.put(L.rect(C + a - 1, y - 1, 2, 1), 'white', S(6))
    for x, y in ((85, 131), (79, 131), (74, 134)): step(L, L.line([(C + x, y), (C + x + 3, y + 10)], 1) & b, -1)
    q = part(L, lock(L, [(C + 70, 156), (C + 58, 146), (C + 52, 134)], 10, .7, .95), 'skin', 6); tone(L, q & ~sh(q, 1, 1), 7); tone(L, q & ~sh(q, -1, -1), 4)
    k = part(L, L.poly([(C + 71, 176), (C + 101, 166), (C + 107, 178), (C + 76, 190)]), 'white', 5); tone(L, k & ~sh(k, 0, 2), 6); tone(L, k & (L.xx > C + 94), 4); return L
# ================================================================== waist up at her desk
def _hand(L, pts, n=5):   # palm shape, then its shading
    k = part(L, shape(L, pts), 'skin', n); tone(L, k & ~sh(k, 0, 2), min(7, n + 1)); tone(L, k & ~sh(k, 0, -1), n - 1); return k
def _arm(L, sd, wrist, r=8.):   # sleeve from the shoulder over the elbow on the desk to the wrist, white cuff
    x, y = wrist; k = tube(L, [(C + sd * 47, 146, 11.5), (C + sd * 60, 166, 11), (C + sd * 58, 186, 10), (C + sd * 40, 191, 9), (x, y, r * .8)], 'white', 3 if sd < 0 else 2, 1.4, LEFT)
    for p in ([(C + sd * 50, 142), (C + sd * 57, 158), (C + sd * 55, 172)], [(C + sd * 62, 168), (C + sd * 58, 180), (C + sd * 48, 186)]): q = lock(L, p, 4, 0, .3); step(L, k & q, -1); step(L, k & sh(q, -2, -1) & ~q, 1)
    q = part(L, L.poly([(x + sd * 5, y - 6), (x - sd * 0, y - 6), (x - sd * 1, y + 6), (x + sd * 5, y + 7)]), 'white', 6 if sd < 0 else 5); tone(L, q & (L.yy > y + 3), 4)
@lru_cache(None)
def _arms(kind):
    L = Layer()
    if kind == 'fold':
        [_arm(L, sd, (C + sd * 23, 190)) for sd in (1, -1)]; _hand(L, [(C + 21, 184), (C + 10, 182), (C - 2, 186), (C - 12, 193), (C - 6, 198), (C + 8, 198), (C + 21, 196)], 5)   # one hand laid over the other
        _hand(L, [(C - 20, 183), (C - 9, 180), (C - 1, 182), (C + 2, 188), (C - 3, 195), (C - 20, 196)], 6)
        for j in (3, 2, 1, 0): q = part(L, lock(L, [(C - 5, 183 + 3.2 * j), (C + 5, 183 + 3.5 * j), (C + 14 - (j in (0, 3)) * 3, 186 + 3.3 * j)], 4.6, .75, .9), 'skin', 6 if j < 3 else 5); tone(L, q & ~sh(q, 0, 1), 7 if j < 3 else 6)
        q = part(L, lock(L, [(C - 11, 183), (C - 2, 179), (C + 7, 180)], 4.6, .75, .9), 'skin', 6); tone(L, q & ~sh(q, 0, 1), 7)
    elif kind[:3] == 'cup':
        SD = (1, -1) if kind == 'cup' else (-1,); [_arm(L, sd, (C + sd * 24, 189)) for sd in SD]; cup(L, C, 190)
        for sd in SD:
            _hand(L, [(C + sd * 21, 183), (C + sd * 13, 179), (C + sd * 9, 184), (C + sd * 10, 193), (C + sd * 20, 195)], 5 + (sd < 0))
            for i in range(4): q = part(L, lock(L, [(C + sd * 15, 181 + 3.6 * i), (C + sd * 9, 180 + 3.7 * i), (C + sd * (3 + (i in (0, 3)) * 1.2), 181 + 3.6 * i)], 4, .8, .9), 'skin', 6 if sd < 0 else 5); tone(L, q & ~sh(q, 0, 1), 7 if sd < 0 else 6)
    else:   # she writes: the pen moves along the line, step 0..3
        i = int(kind[5:] or 0); x, y = C - 22 + 3 * i, 191 + (i % 2); _arm(L, 1, (C + 30, 190)); _hand(L, [(C + 27, 184), (C + 15, 183), (C + 8, 188), (C + 10, 194), (C + 27, 196)], 5)
        for j in range(4): q = part(L, lock(L, [(C + 16, 185 + 3 * j), (C + 8, 185 + 3.2 * j), (C + 2 + (j in (0, 3)) * 2, 187 + 3 * j)], 3.8, .8, .9), 'skin', 5); tone(L, q & ~sh(q, 0, 1), 6)
        _arm(L, -1, (x - 14, y - 2)); _hand(L, [(x - 12, y - 7), (x - 3, y - 9), (x + 3, y - 4), (x + 1, y + 3), (x - 6, y + 4), (x - 12, y + 3)], 6)
        k = L.line([(x + 6, y + 6), (x - 4, y - 16)], 3); L.put(grow(k) & ~k, 'void', S(2)); L.put(k, 'void', S(6)); L.put(k & ~sh(k, 1, 0), 'metal', S(5)); L.put(L.line([(x + 5, y + 4), (x + 7, y + 8)], 1), 'glow', S(4))
        for p in ([(x - 5, y - 4), (x + 2, y - 3), (x + 4, y + 2)], [(x - 7, y), (x - 1, y + 1), (x + 2, y + 4)]): q = part(L, lock(L, p, 4, .8, .9), 'skin', 6); tone(L, q & ~sh(q, 0, 1), 7)
    return L
def cup(L, x, y):   # her tea cup with a blue band; y = bottom of the saucer
    k = part(L, L.ell(x, y - 1, 18, 3.6), 'white', 5); tone(L, k & (L.xx < x - 2) & (L.yy < y), 6); k = part(L, shape(L, [(x + 10, y - 14), (x + 17, y - 14), (x + 18, y - 9), (x + 9, y - 5)]) & ~L.ell(x + 12.5, y - 10, 2.6, 2.4), 'white', 5)
    k = part(L, shape(L, [(x - 11, y - 18), (x + 11, y - 18), (x + 10, y - 9), (x + 5, y - 2), (x - 5, y - 2), (x - 10, y - 9)]), 'white', 6); tone(L, k & (L.xx > x + 2), 5); tone(L, k & (L.xx > x + 7), 4); L.put(k & L.rect(x - 12, y - 14, 24, 2), 'jean', S(5)); L.put(k & L.rect(x + 3, y - 14, 9, 2), 'jean', S(4))
    k = part(L, L.ell(x, y - 18, 11, 3), 'white', 7); L.put(L.ell(x, y - 17.6, 9, 2), 'wood', S(4)); L.put(L.ell(x - 3, y - 18, 4, 1), 'wood', S(6))
@lru_cache(256)
def _desk(mood, o, look, lid, tilt, arms, head):
    h = [(q, *head) for q in (_back(*MID, tilt), _face(*MID, tilt), _look(*MID, tilt, mood, o, *look, lid), _front(*MID, tilt))]; return merge(_body(*MID, False), *h, _collar(*MID), _arms(arms))
def desk(mood='warm', mouth=0, look=(0, 0), lid=None, tilt=0, arms='fold', head=(0, 0)): return _desk(mood, int(mouth), tuple(int(v) for v in look), lid, tilt, arms, tuple(int(v) for v in head)).copy()

# ================================================================== from behind: the bun comes loose
FALL = [(-15, -40, 0, 1), (12, 34, .1, 0), (-4, -14, .35, 1), (18, 66, .45, 0), (-20, -72, .5, 1), (4, 12, .7, 0), (-10, -54, .8, 1), (15, 48, .9, 1), (-2, 22, 1.05, 0), (-17, -28, 1.15, 0), (8, 82, 1.25, 1), (-12, -88, 1.35, 0), (0, 2, 1.5, 1), (10, 58, 1.6, 0), (-6, -62, 1.7, 1), (14, 26, 1.8, 0), (-8, -20, 1.9, 1)]   # x at the bun, x at the bottom, when it starts, shine
def _behind(L, P, z, stage):
    k = part(L, Q(L, P, [(-22, 186), (-52, 194), (-80, 207), (-98, 228), (-106, 262), (-108, 330), (108, 330), (106, 262), (98, 228), (80, 207), (52, 194), (22, 186)]), *DRESS); tone(L, k & Q(L, P, [(-120, 190), (-60, 186), (-40, 220), (-50, 330), (-120, 330)]), 4); tone(L, k & Q(L, P, [(48, 186), (120, 200), (120, 330), (62, 330), (54, 250)]), 2)
    for pts in ([(-70, 206), (-78, 232), (-76, 330)], [(70, 206), (78, 232), (76, 330)]): step(L, k & lk(L, P, z, pts, 3, .6), -2)
    for pts, w in (([(-46, 214), (-38, 246), (-44, 300)], 8), ([(40, 214), (34, 246), (40, 300)], 8), ([(-20, 224), (-16, 258), (-20, 310)], 6), ([(20, 226), (18, 262), (22, 310)], 6)): q = lk(L, P, z, pts, w, 0, .3); step(L, k & q, -1); step(L, k & sh(q, -3, 0) & ~q, 1)
    step(L, k & st(L, P, [(0, 206), (0, 330)]), -2)
    for b in (222, 240, 258, 276): x, y = P(0, b); part(L, L.ell(round(x), round(y), max(1.5, 3 * z), max(1.5, 3 * z)), 'white', 5)
    k = part(L, Q(L, P, [(-15, 130), (15, 130), (17, 170), (24, 194), (-24, 194), (-17, 170)]), 'skin', 5); tone(L, k & (L.xx > P(5, 0)[0]), 4); tone(L, k & (L.yy < P(0, 160)[1]), 3); step(L, k & st(L, P, [(0, 160), (0, 186)]), -1)
    k = part(L, Q(L, P, [(-30, 180), (0, 185), (30, 180), (50, 192), (48, 206), (20, 213), (0, 208), (-20, 213), (-48, 206), (-50, 192)]), 'white', 6); tone(L, k & (L.xx > P(8, 0)[0]), 5); tone(L, k & ~sh(k, 0, 2 if z > .8 else 1) & (L.xx < C + 8), 7); L.put(k & st(L, P, [(0, 184), (0, 212)]), 'void', S(2))
    for sd in (-1, 1): part(L, Q(L, P, [(sd * 43, 98), (sd * 50, 97), (sd * 51, 112), (sd * 44, 119)]), 'skin', 5 if sd < 0 else 4)
    dark = stage >= 2.; hm = lambda n: ('void', min(7, n + 2)) if dark else ('wood', n)
    pt = lambda k, a: L.put(k, a[0], S(a[1]))
    k = part(L, Q(L, P, [(-44, 128), (-50, 96), (-46, 62), (-26, 40), (0, 34), (26, 40), (46, 62), (50, 96), (44, 128), (24, 150), (0, 155), (-24, 150)]), *hm(2))
    for a in (-44, -34, -22, -10, 4, 16, 28, 38):
        q = k & lk(L, P, z, [(a * .8, 150 - abs(a) * .5), (a * 1.08, 104), (a * .5, 48)], 7, .4, .5); pt(q, hm(3 if a < 6 else 1)); q &= ~sh(q, 1, 0); pt(q & (a < 6), hm(4)); pt(q & (a < -8) & (np.abs(L.yy - P(0, 82)[1]) < 14 * z) & ((L.xx + 2 * L.yy).astype(int) % 5 > 1), ('metal', 5) if dark else ('wood', 5))
    sag = min(1, stage / 1.6); o = 12 * sag; wd = 1 + .16 * sag
    if stage < 2.6:   # the bun, sinking and opening
        k = part(L, Q(L, P, [(-24 * wd, 38 + o), (-27 * wd, 22 + o), (-15, 8 + o), (2, 4 + o), (19, 10 + o), (28 * wd, 25 + o), (22 * wd, 42 + o), (0, 50 + o)]), *hm(2))
        for pts, w, n in (([(-21, 38), (-19, 18), (1, 10), (18, 19)], 9, 3), ([(23, 36), (21, 20), (4, 13), (-10, 21)], 8, 1), ([(-14, 40), (-10, 24), (3, 19), (13, 27)], 7, 3), ([(14, 41), (12, 28), (3, 25), (-4, 31)], 6, 2)): q = k & lk(L, P, z, [(a * wd, b + o) for a, b in pts], w, .3, .5); pt(q, hm(n)); pt(q & ~sh(q, 0, 1), hm(n + 1))
    if stage < 2.9: b = [P(*p) for p in crv([(-50, 98), (-53, 74), (-39, 48), (0, 33), (39, 48), (53, 74), (50, 98)], False)]; w = max(2, round(4 * z)); k = L.line(b, w); L.put(grow(k) & ~k, 'void', S(2)); L.put(k, 'metal', S(4)); L.put(k & ~sh(k, 1, 1), 'metal', S(6))
    x, y = P(-53, 110); k = part(L, L.ell(x, y, 6 * z, 15 * z), 'void', 6); L.put(k & (L.xx > x + 1) & (np.abs(L.yy - y) < 8 * z), 'metal', S(5))
    for i, (a, b, t0, shine) in enumerate(FALL):
        p = float(np.clip((stage - t0) / .9, 0, 1))
        if p <= 0: continue
        sd = 1 if b > 0 else -1; path = crv([(a, 34 + o), (a * 1.5 + sd * (8 + (i * 7) % 13), 66 + o), (a + (b - a) * .30 + sd * ((i * 5) % 9), 126), (a + (b - a) * .55, 178), (b * .95, 226), (b + (i * 11) % 9 - 4, 340)], False, 16); q = path[:max(3, round(len(path) * p))]
        w = 2. + 3. * float(np.clip((stage - t0 - .5) / 1.2, 0, 1)); k = lk(L, P, z, q[::3] if len(q) > 6 else q, w, .9 if p == 1 else .2, .9); blk = stage - t0 > .75; L.put(grow(k) & ~k, 'void', S(1 if blk else 2)); pt(k, ('void', 5) if blk else ('wood', 2 + i % 2))
        e = k & ~sh(k, 1, 0); pt(e, ('metal', 4) if blk else ('wood', 4)); pt(e & (((L.yy + 9 * i).astype(int) % 38) < (9 if shine else 5)), ('metal', 6) if blk else ('wood', 5))
@lru_cache(20)
def _beh(q): L = Layer(); _behind(L, frame(*BIG), 1., q / 4); return ink(L)
def behind(stage=0.): return _beh(round(float(np.clip(stage, 0, 3)) * 4)).copy()
@lru_cache(None)
def _seat(q): L = Layer(); P = frame(.33, C, 176); _behind(L, P, .33, q / 4); L.m[L.yy > 207] = 0; k = part(L, shape(L, [(C - 24, 200), (C + 24, 200), (C + 27, 210), (C, 214), (C - 27, 210)]), 'white', 2); tone(L, k & (L.xx < C - 8), 3); return ink(L)
def seated(stage=0): return _seat(round(stage * 4)).copy()

# ================================================================== Mr Pell
PELL_LAMP = (196, 168)
@lru_cache(None)
@cached
def _pell():
    L = Layer(); x = C; g = streaks(L.m.shape, 8, 4, 14, axis=0, keep=.6)
    for sd in (1, -1): k = part(L, L.poly([(x + sd * 3, 196), (x + sd * 19, 196), (x + sd * 17, 230), (x + sd * 5, 230)]), 'coat', 3 + (sd < 0)); k = part(L, shape(L, [(x + sd * 4, 227), (x + sd * 16, 227), (x + sd * 21, 234), (x + sd * 18, 237), (x + sd * 3, 237)]), 'void', 6); L.put(k & ~sh(k, 0, 1), 'metal', S(4))
    tube(L, [(x + 29, 98, 10), (x + 38, 130, 9.5), (x + 36, 166, 8)], 'coat', 4, 1.2, LEFT); part(L, shape(L, [(x + 30, 172), (x + 41, 172), (x + 41, 184), (x + 35, 189), (x + 30, 184)]), 'skin', 3)
    k = part(L, shape(L, [(x - 12, 84), (x - 33, 91), (x - 37, 108), (x - 31, 144), (x - 38, 190), (x - 42, 216), (x - 18, 220), (x + 4, 217), (x + 24, 221), (x + 42, 215), (x + 36, 186), (x + 31, 144), (x + 37, 108), (x + 33, 91), (x + 12, 84)]), 'coat', 5); tone(L, k & (L.xx > x + 8), 4); tone(L, k & shape(L, [(x - 44, 120), (x - 24, 124), (x - 18, 170), (x - 22, 224), (x - 50, 224)]), 6); step(L, k & (g > .8), 1); step(L, k & (g < -.8), -1)
    for p, w in (([(x - 12, 146), (x - 16, 180), (x - 12, 222)], 6), ([(x + 12, 148), (x + 18, 184), (x + 16, 222)], 7), ([(x + 28, 150), (x + 32, 190), (x + 32, 220)], 6), ([(x - 28, 150), (x - 32, 184), (x - 30, 220)], 5)): q = lock(L, p, w, .3, .2); step(L, k & q, -2); step(L, k & sh(q, -3, 0) & ~q, 1)
    k = part(L, L.poly([(x - 32, 143), (x + 32, 143), (x + 32, 151), (x - 32, 151)]), 'coat', 4); tone(L, k & (L.yy < 145), 6); k = part(L, L.rect(x - 7, 141, 13, 12) & ~L.rect(x - 4, 144, 7, 6), 'metal', 5)
    L.put(L.line([(x + 1, 104), (x + 1, 219)], 1), 'void', S(2))
    for y in (112, 128, 164, 182):
        for a in (-9, 11): part(L, L.ell(x + a, y, 2.4, 2.4), 'metal', 5 if a < 0 else 3)
    part(L, shape(L, [(x - 11, 74), (x + 11, 74), (x + 14, 92), (x, 106), (x - 14, 92)]), 'white', 3); part(L, L.poly([(x - 3, 90), (x + 3, 90), (x + 4, 104), (x, 110), (x - 4, 104)]), 'coat', 3)
    for sd in (1, -1): k = part(L, shape(L, [(x + sd * 11, 78), (x + sd * 25, 86), (x + sd * 24, 104), (x + sd * 6, 124), (x + sd * 2, 116), (x + sd * 13, 98)]), 'coat', 5 + (sd < 0)); tone(L, k & ~sh(k, 0, 1), 7 if sd < 0 else 6)
    f = part(L, shape(L, [(x - 16, 52), (x - 17, 66), (x - 14, 78), (x - 6, 87), (x + 6, 87), (x + 14, 78), (x + 17, 66), (x + 16, 52)]), 'void', 4); L.put(f & shape(L, [(x - 18, 66), (x - 12, 72), (x - 5, 82), (x + 2, 85), (x - 6, 90), (x - 18, 84)]), 'skin', S(1)); L.put(f & ~sh(f, 1, -1) & (L.yy > 66) & (L.xx < x), 'skin', S(3)); L.put(L.rect(x - 4, 72, 3, 1), 'skin', S(1))   # only the jaw catches a little light
    k = part(L, shape(L, [(x - 18, 54), (x - 20, 38), (x - 15, 27), (x - 4, 28), (x, 32), (x + 6, 27), (x + 16, 29), (x + 20, 40), (x + 18, 55)]), 'coat', 5); tone(L, k & (L.xx > x + 5), 4); tone(L, k & (L.xx < x - 12), 6); step(L, k & lock(L, [(x - 1, 32), (x - 2, 42), (x, 48)], 5, 0, .4), -1); k = part(L, L.poly([(x - 19, 47), (x + 19, 47), (x + 19, 54), (x - 19, 54)]), 'void', 4)
    k = part(L, shape(L, [(x - 36, 57), (x - 26, 51), (x, 50), (x + 26, 51), (x + 36, 57), (x + 22, 62), (x, 64), (x - 22, 62)]), 'coat', 5); tone(L, k & (L.yy > 59), 3); tone(L, k & ~sh(k, 0, 1), 7)
    for a, b in ((-15, 33), (-9, 30), (9, 30), (-28, 54), (-18, 53), (20, 53), (-30, 96), (-22, 92), (27, 93)): L.put(L.rect(x + a, b, 2, 1), 'metal', S(6))   # rain standing on felt and wool
    tube(L, [(x - 30, 99, 10), (x - 41, 126, 9.5), (x - 44, 148, 8)], 'coat', 5, 1.3, LEFT); lx, ly = PELL_LAMP; h = part(L, shape(L, [(lx - 5, 151), (lx + 5, 151), (lx + 6, 159), (lx, 164), (lx - 6, 159)]), 'skin', 4); [step(L, L.rect(lx - 3 + 3 * i, 156, 1, 6) & h, -2) for i in range(3)]; return L
@lru_cache(None)
@cached
def _plamp():   # the hurricane lamp, apart, because it swings by a pixel
    L = Layer(); x, y = PELL_LAMP; k = L.line(crv([(x - 7, y + 9), (x - 8, y - 2), (x, y - 8), (x + 8, y - 2), (x + 7, y + 9)], False), 1); L.put(k, 'metal', S(6)); part(L, L.poly([(x - 5, y + 4), (x + 5, y + 4), (x + 8, y + 9), (x - 8, y + 9)]), 'metal', 5); g = part(L, shape(L, [(x - 6, y + 10), (x + 6, y + 10), (x + 9, y + 18), (x + 6, y + 26), (x - 6, y + 26), (x - 9, y + 18)]), 'glow', 4); L.put(g, 'glow', S(4), .62); L.put(g & L.ell(x, y + 19, 5, 6), 'glow', S(5), .8); L.put(shape(L, [(x, y + 11), (x + 3, y + 20), (x, y + 25), (x - 3, y + 20)]), 'glow', S(7), .97)
    k = part(L, L.poly([(x - 7, y + 27), (x + 7, y + 27), (x + 9, y + 34), (x - 9, y + 34)]), 'metal', 4); tone(L, k & (L.yy < y + 29), 6); return L
def pell(): return merge(_pell(), _plamp())

# ================================================================== places
RIV, OTH = (66, 93), (390, 93)   # the two lamps of her night: River Road box on the left, Cellar Row, the wet cellar, on the right
jx, jy = (lambda c: 12 + 54 * c), (lambda r: 54 + 56 * r)
@lru_cache(None)
def board():   # the board of exch_then.board_close from a seat in front of it: same sockets, other lines, so that her head hides none of the two that matter
    L = Layer(); E.field(L, 8); own = lambda w: next(q for q in E.NAMES if q.startswith(w)); FIX = {(1, 0): own('TOWN'), (1, 1): own('RIVER'), (1, 2): own('INN'), (1, 7): own('CELLAR')}; O = iter([q for q in E.NAMES if q not in FIX.values()])   # RIVER ROAD always between TOWN LINE and INN
    for r in range(-1, 5): y = round(jy(r) - 27.5); L.put(L.rect(-PAD, y, W + 2 * PAD, 1), 'void', S(2)); L.put(L.rect(-PAD, y + 1, W + 2 * PAD, 1), 'mahog', S(5))
    for r in range(4):
        for c in range(9): E.socket(L, jx(c), jy(r), 1, FIX.get((r, c)) or next(O))
    step(L, (L.m == MATS['paper']) & ~L.rect(28, 120, 76, 30) & ~L.rect(352, 120, 76, 30), -1)   # the other names stay quiet behind her face
    for c, r, e, m in ((0, 2, 34, 'red'), (2, 0, 136, 'bank'), (8, 0, 424, 'red'), (6, 1, 366, 'coat'), (8, 2, 462, 'bank'), (3, 0, 150, 'red')):   # callers who are talking
        x, y = jx(c), jy(r); p = [(x, y + 12), (x + (e - x) * .15, y + 46), (x + (e - x) * .7, y + 96), (e, 300)]; k = L.line(crv(p, False), 3); L.put(sh(k, 2, 1), 'void', S(2)); L.put(grow(k) & ~k, 'void', S(2)); L.put(k, m, S(3)); L.put(k & ~sh(k, 1, 0), m, S(5)); q = part(L, L.rect(x - 3, y - 2, 6, 15), m, 4); tone(L, q & (L.xx < x - 1), 6); q = L.rect(x - 3, y - 2, 6, 3); L.put(q, 'brass', S(5)); L.put(q & (L.xx < x), 'brass', S(6))
    return L
def bulb(on): return _bulb(tuple(on))
@lru_cache(128)
def _bulb(on):   # burning lamps (x, y)
    L = Layer(); [E.glowlamp(L, x, y, 1, 1.) for x, y in on]; return L
LAMPS = [(jx(c), jy(r) - 17) for r in range(4) for c in range(9) if (r, c) not in ((1, 1), (1, 7))]
CALL = np.random.default_rng(8).permutation(len(LAMPS))
def talk(t, n, tau=2.6): return [(*LAMPS[CALL[(j * 7 + int((t + tau * j / max(n, 1)) / tau)) % len(LAMPS)]],) for j in range(n)]   # n callers at a time, one changing after the other
@lru_cache(None)
@cached
def desktop():   # her desk from the front: top y 180, its far half carries lamp and papers
    L = Layer(); g = streaks(L.m.shape, 31, 14, 60, keep=.5); k = part(L, L.rect(-24, 181, 540, 120), 'wood', 4); step(L, k & (g > .7), 1); step(L, k & (g < -.7), -1); tone(L, k & (L.yy < 183), 6); d = np.hypot((L.xx - 92) / 1.7, L.yy - 190); tone(L, k & (d < 46) & (g > -.8), 5); step(L, k & (np.hypot((L.xx - 150) / 1.5, (L.yy - 180) * 1.6) > 96 + 10 * ((L.xx + 2 * L.yy).astype(int) % 5 > 2)), -1); step(L, k & (np.hypot((L.xx - 150) / 1.5, (L.yy - 180) * 1.6) > 150 + 14 * ((L.xx + 2 * L.yy).astype(int) % 5 > 2)), -1)
    return L
@lru_cache(None)
@cached
def desklamp():   # brass, with a green glass shade; its light is what we see her by
    L = Layer(); x, y = 92, 190; k = part(L, L.ell(x, y, 19, 5), 'glow', 2); tone(L, k & (L.yy < y - 1), 4); k = part(L, L.rect(x - 2, y - 58, 5, 57), 'glow', 3); tone(L, k & (L.xx < x), 5); tone(L, k & (L.xx > x + 1), 1); part(L, L.ell(x, y - 30, 4, 3), 'glow', 4)
    L.put(L.poly([(x - 26, y - 57), (x + 26, y - 57), (x + 22, y - 54), (x - 22, y - 54)]), 'glow', S(7), .95); k = part(L, shape(L, [(x - 33, y - 58), (x - 30, y - 73), (x - 17, y - 84), (x + 17, y - 84), (x + 30, y - 73), (x + 33, y - 58), (x, y - 56)]), 'leaf', 5)
    L.put(k, 'leaf', S(4), .5); L.put(k & (L.yy > y - 66), 'leaf', S(5), .72); L.put(k & lock(L, [(x - 24, y - 64), (x - 20, y - 75), (x - 10, y - 80)], 5, .3, .5), 'leaf', S(6), .85); L.put(k & (L.yy > y - 60), 'glow', S(3), .5); part(L, L.rect(x - 3, y - 89, 6, 5), 'glow', 4); return L
@lru_cache(8)
def book(n=0):   # the night log, open; n = 0..6 how far the last line is written
    L = Layer(); r = np.random.default_rng(2); part(L, L.poly([(C - 66, 184), (C + 66, 184), (C + 80, 212), (C - 80, 212)]), 'wood', 2)
    for sd in (-1, 1):
        k = part(L, L.poly([(C, 185), (C + sd * 63, 183), (C + sd * 77, 209), (C, 211)]), 'paper', 6 if sd < 0 else 5); tone(L, k & (np.abs(L.xx - C) < 4), 4)
        for j, y in enumerate((187, 190, 194, 198, 203)):
            x = C + 6 if sd > 0 else C - 60 - j * 2; e = C + 58 + j * 2 if sd > 0 else C - 8
            if sd < 0 and j == 4: e = x + 10 * n
            while x < e: q = int(r.integers(3, 9)); L.put(L.rect(x, y, q, 1) & k, 'jean', S(3)); L.put(L.rect(x + q // 2, y - 1, 1, 1) & k, 'jean', S(3)); x += q + 2
    return L
def steam(img, t, x, y, a=.4):   # warm air over the tea
    o = img.astype(np.float32)
    for i in range(34): f = i / 34; px = round(x + (2 + 5 * f) * np.sin(f * 5 - t * 1.5) + 3 * f); py = y - i; o[py, px:px + 2] += (np.array((250, 236, 206)) - o[py, px:px + 2]) * a * (1 - f) * min(1, f * 6)
    return o.astype(np.uint8)
def motes(img, t, n=12, col=(255, 220, 150), seed=4):   # dust in the lamplight
    r = np.random.default_rng(seed); img = img.copy()
    for i in range(n): x, y, v, p = r.uniform(0, 480), r.uniform(10, 205), r.uniform(1.5, 4), r.uniform(0, 6.3); X, Y = int(x + 9 * np.sin(t * .3 + p) + v * t) % W, int(y - v * t * .7) % 208; img[Y, X] = img[Y, X] * .55 + np.array(col) * .45 * (.6 + .4 * np.sin(t + p))
    return img
def grade(img, mul, add=(0, 0, 0)): return np.clip(img * np.array(mul, np.float32) + np.array(add, np.float32), 0, 255).astype(np.uint8)
FLOOD, GREY = (.86, .89, 1.03), (.66, .80, .98)   # her night of rain; the mornings after
br = lambda t, w=1.9: round(.5 + .5 * np.sin(t * w))   # breath
def blink(t, every=3.9, off=0.): q = (t + off) % every; return 'shut' if q < .1 else 'half' if q < .17 else None
def pulse(t, per=1.7): return float(ease((np.sin(t * 2 * np.pi / per) + .45) * 2.2))   # a call lamp: swells and sinks
def at(t, *q):   # q = (from second, value) in order -> the value that holds now
    v = q[0][1]
    for a, b in q[1:]: v = b if t >= a else v
    return v
WARMTH = lamp(70, 130, 360, .50, 1.15, 1)
def scene(t, fig, dx=0, riv=0., oth=0., n=9, fdx=0, amb=.62, front=(), pool=1., hand=(), own=(), back=()):   # soft board, lamps, somebody before it. dx = drift of the camera; riv, oth = the two lamps 0..1; hand = layers that touch the board, (layer, dx, dy); own = more lamps ((x, y), v)
    fl = (1 + .012 * np.sin(t * 5.1)) * pool; bl = (amb + WARMTH * .7) * fl; call = [q for q in talk(t, n) if q not in [p for p, _ in own]]; P = [(board(), dx // 2, 0, bl), (bulb(call), dx // 2, 0, 1)]
    for (x, y), v in ((RIV, riv), (OTH, oth), *own):
        if v > .02: P.append((bulb(((x, y),)), dx // 2, 0, 1)); L = P[-1][0].copy(); L.s *= v; L.e *= v; P[-1] = (L, dx // 2, 0, 1)
    f = (.88 + WARMTH * .42) * fl + .20 * oth * lamp(430, 110, 260) + .16 * riv * lamp(40, 100, 260); P += [(*E.moved(L, dx // 2 + a, b), f) for L, a, b in back] + [(fig, dx + fdx, 0, f)] + [(L, dx, 0, (.74 + WARMTH * .7) * fl) for L in front]; on_ = [E.moved(L, dx // 2 + a, b) for L, a, b in hand]; P += [(*q, f) for q in on_]; img = compose(P)
    k = sh(fig.m, dx + fdx, 0)[PAD:PAD + H, PAD:PAD + W] > 0
    for L in front: k |= sh(L.m, dx, 0)[PAD:PAD + H, PAD:PAD + W] > 0
    for L, a, b_ in on_: k |= sh(L.m, a, b_)[PAD:PAD + H, PAD:PAD + W] > 0
    b = img
    for (x, y), v in own: b = bloom(b, x + dx // 2, y, 24, (255, 196, 100), .4 * v)
    for x, y in call: b = bloom(b, x + dx // 2, y, 13, (255, 206, 110), .28)
    if riv > .02: b = bloom(b, RIV[0] + dx // 2, RIV[1], 44, (255, 150, 60), .6 * riv)
    if oth > .02: b = bloom(b, OTH[0] + dx // 2, OTH[1], 36, (255, 150, 60), .55 * oth)
    return np.where(k[..., None], img, b)
def bloom(img, cx, cy, r, col=(255, 200, 110), a=.5):   # the engine's stepped halo, worked out only where it is
    y0, y1, x0, x1 = max(0, int(cy - r)), min(H, int(cy + r) + 1), max(0, int(cx - r)), min(W, int(cx + r) + 1)
    if y1 <= y0 or x1 <= x0: return img
    q = np.s_[y0:y1, x0:x1]; d = np.clip(1 - np.hypot(XX[q] - cx, YY[q] - cy) / r, 0, 1) ** 1.6; d = np.floor(d * 5 + BAYER[q] * .9) / 5 * a; o = img.copy(); o[q] = np.clip(o[q] + (np.array(col) - o[q] * .4) * d[..., None], 0, 255); return o
def reach(x, y, t, t0, t1, sd=1, z=.62, ang=78, mat='red', pull=0, out=None, press=0):   # her hand with a plug for the lamp at (x, y): comes up from t0, there at t1, goes down again from out. -> for scene(hand=)
    if t < t0 or out is not None and t > out + .8: return []
    u = 1 - float(ease((t - t0) / (t1 - t0))) if t < t1 else float(ease((t - out) / .7)) if out is not None and t > out else 0.; return [(E.held(x, y + 17, z, sd, pull, True, mat, press, ang=ang), sd * 26 * u, 190 * u)]
def drift(t, T, a=-5, b=5): return round(a + (b - a) * ease(t / T))

# ================================================================== the shots
CALLER, WAITS = (336, 37), (390, 37)   # the lamps of c6: somebody she puts through without looking; somebody who needs a long time
@lru_cache(None)
def _cuff(L): L = L.copy(); L.m[L.xx < C + 20] = 0; return L   # only the forearm shows beside her; the rest is behind her back
def c6_desk(t, T, c):   # the first time we see her: she looks up from her tea as if she had been expecting us, and puts a call through behind her back without looking
    a, z = c.on(39), c.off(39); up = a - .7; opp = c.word(39, 11); m = c.mouth(39, t); d = drift(t, T); go = c.word(39, 9); in_ = c.word(39, 14); r = t > go
    mood = at(t, (0, 'listen'), (up + .3, 'warm'), (opp - .2, 'smile'), (z - 1.6, 'warm')); look = at(t, (0, (0, 3)), (up, (0, 0)), (go + .3, (4, -1)), (go + .8, (0, 0)))
    lid = 'down' if t < up - .1 else 'shut' if t < up else blink(t, 4.1, .9); arms = 'cup1' if r else 'cup'; fig = desk(mood, m, look, lid, at(t, (0, -3), (up, 0), (opp, 3)), arms, (0, 1 if t < up else 0))
    H_ = reach(*CALLER, t, go, in_ - .1, -1, .46, 57, 'bank', 24 if t < in_ - .1 else 10 if t < in_ else 0, press=2 if in_ < t < in_ + .3 else 0); B = [(_cuff(L), x, y * .5) for L, x, y in H_]
    img = scene(t, fig, d, n=13, amb=.86, front=(desktop(), desklamp(), _arms(arms)), back=B, own=((CALLER, 1. if t > in_ else .85 * (t % .9 < .5) * (t > a + 1.)),)); img = bloom(img, 92 + d, 134, 80, (255, 206, 120), .20); return motes(steam(img, t, C + d - 1, 168), t)
def c6_smile(t, T, c):   # close: she holds one line and waits. All the other lamps go to bed; then this one too, and only now she takes the plug out
    a, z = c.on(41), c.off(41); m = c.mouth(41, t); once = c.word(41, 6); need = c.word(41, 14); fin = c.word(41, 20); out = fin + .35; mood = at(t, (0, 'warm'), (once, 'smile'), (need - .5, 'warm'), (fin + .4, 'smile')); look = at(t, (0, (0, 0)), (once + 1., (3, 1)), (once + 1.9, (0, 0)), (need + .8, (5, -2)), (fin + .9, (0, 0)))
    lid = 'happy' if once < t < once + .6 and m == 0 or z + .7 < t < z + 1.5 else blink(t, 3.6, 2.); n = int(round(12 * (1 - np.clip((t - a) / (fin - a), 0, 1)))); fig = bust(mood, m, look, lid, at(t, (0, 0), (once, 3), (need - .5, 0), (need + .8, -3), (z, 0)), (0, br(t)))
    H_ = reach(*WAITS, t, -2, -1, 1, mat='bank', pull=0 if t < out else 12 if t < out + .12 else 30, out=out + .45, press=int(out - .4 < t)); return motes(scene(t, fig, drift(t, T, 4, -4), n=n, amb=.86, hand=H_, own=((WAITS, float(np.clip((fin + .2 - t) / .3, 0, 1))),)), t)
def c7_ask(t, T, c):   # her hand goes up to the earpiece: such a small voice
    q = c.word(48, 2) - .15; m = c.mouth(48, t) if t >= q else 0; hy = br(t); y = round(130 * (1 - ease((t + .1) / .6))); look = at(t, (0, (-2, 2)), (q, (-3, 0)), (c.off(48) + .2, (-3, 2)))
    fig = merge(bust(at(t, (0, 'listen'), (q, 'ask')), m, look, blink(t, 3., 1.2), at(t, (0, 0), (q, -3)), (0, hy)), E.moved(hand_ear(), 0, hy + y)); return grade(scene(t, fig, drift(t, T, 3, -3), riv=.85 + .15 * np.sin(t * 2), n=0, amb=.5), FLOOD)
def c7_dear(t, T, c):   # the second lamp. Her hand has a plug for it before she knows. It stops half way, and she asks. Lantern light creeps in from the left
    q = c.word(50, 2) - .15; o = pulse(t - .5) if t > .5 else 0.; m = c.mouth(50, t) if t >= q else 0; H_ = [(L, x, y + 30) for L, x, y in reach(*OTH, t, .7, 1.5, mat='bank', pull=24, press=int(t > q))]
    fig = bust(at(t, (0, 'listen'), (.9, 'busy'), (q - .3, 'ask')), m, at(t, (0, (-3, 1)), (.85, (5, 0)), (q - .3, (-3, 0)), (c.off(50) + .25, (5, 0))), 'half' if .75 < t < .85 or q - .4 < t < q - .3 else blink(t, 3.3, .2), at(t, (0, 0), (q - .3, -3)), (0, br(t))); img = scene(t, fig, drift(t, T, -3, 3), .9, o, 0, amb=.5, hand=H_); return grade(bloom(img, -30, 200, 170, (255, 190, 90), .26 * float(ease(t / T))), FLOOD)
@lru_cache(None)
@cached
def _loom():   # Mr Pell close to us at the edge of the picture: brim, collar, a wet shoulder. No face
    L = Layer(); g = streaks(L.m.shape, 8, 4, 14, axis=0, keep=.6); k = part(L, shape(L, [(-60, 330), (-60, 120), (-20, 112), (30, 124), (72, 146), (96, 182), (106, 330)]), 'coat', 4); step(L, k & (g > .8), 1); tone(L, k & ~sh(k, -4, 3), 6); L.put(k & ~sh(k, -1, 1), 'wood', S(5)); q = lock(L, [(56, 148), (66, 190), (64, 280)], 7, .3); step(L, k & q, -2)
    f = part(L, shape(L, [(-40, 40), (30, 40), (36, 62), (40, 74), (35, 84), (34, 100), (20, 112), (-40, 116)]), 'void', 3); L.put(f & ~sh(f, -1, 0) & (L.yy > 60), 'skin', S(3)); k = part(L, shape(L, [(-50, 130), (-10, 104), (24, 106), (52, 122), (44, 144), (0, 138), (-50, 160)]), 'coat', 5); tone(L, k & ~sh(k, 0, 2), 7)
    k = part(L, shape(L, [(-60, 50), (-50, -10), (0, -22), (28, -4), (34, 44)]), 'coat', 4); tone(L, k & (L.xx > 18), 6); k = part(L, L.poly([(-60, 26), (33, 24), (35, 42), (-60, 46)]), 'void', 5); k = part(L, shape(L, [(-70, 54), (-20, 42), (36, 40), (70, 50), (62, 57), (20, 56), (-30, 62), (-70, 70)]), 'coat', 5); tone(L, k & ~sh(k, 0, 1), 7); tone(L, k & ~sh(k, 0, -3), 2)
    for a, b in ((8, 48), (30, 45), (52, 49), (40, 116), (70, 150), (84, 170), (24, 110)): L.put(L.rect(a, b, 2, 1), 'metal', S(6))
    return L
def drops(img, t, pts, col=(170, 200, 220)):   # (x, y, period, offset, fall): gathers, lets go
    img = img.copy()
    for x, y, p, o, f in pts:
        u = (t + o) % p / p; Y = y if u < .7 else y + f * ((u - .7) / .3) ** 2; n = 1 if u < .7 else 3
        for i in range(n):
            if 0 <= int(Y) - i < H and 0 <= x < W: img[int(Y) - i, int(x)] = col
    return img
def looming(img, t, x, g):   # Mr Pell and the light of his lantern over a finished picture; x = how far he stands outside
    if g < .01: return img
    img = bloom(img, 30 + x, 196, 170, (255, 190, 90), .34 * g); y = br(t + 1, 1.3); a = compose([(_loom(), x, y, 1)]); k = sh(_loom().m, x, y)[PAD:PAD + H, PAD:PAD + W] > 0; return drops(np.where(k[..., None], a, img), t, [(66 + x, 57, 1.9, .4, 60), (40 + x, 57, 2.7, 1.5, 50)])
def c7_busy(t, T, c):   # her hand with the plug, between two lamps: it sinks at "polite". Then somebody stands beside her, says nothing, and it goes up again. At the end it sinks out of the picture, plug and all: the last frame is the first one of c7_girl
    pol, bz, b = c.word(52, 12), c.word(52, 14), c.off(52); g = float(ease((t - bz + .5) / 1.1)); near = t > b + .5; w_ = 1 - float(ease((t - pol + .2) / .6)) + float(ease((t - bz - .5) / .9))
    mood = at(t, (0, 'listen'), (pol - .2, 'warm'), (bz - .2, 'busy'), (b - .2, 'torn')); look = at(t, (0, (-4, 1)), (pol - .2, (-3, 0)), (bz, (-5, -3)), (b, (5, 0)), (b + 1., (0, 3)), (T - .45, (-5, -2)))
    lid = 'half' if any(abs(t - x) < .06 for x in (pol - .25, bz - .05, b - .05, T - .5)) else blink(t, 4.3, 1.); H_ = [(L, x, y + 52 - 34 * w_ - 18 * near) for L, x, y in reach(*OTH, t, -2, -1, mat='bank', pull=24 if not near else 14, press=1 + near, out=T - .66)]
    return looming(grade(scene(t, bust(mood, 0, look, lid, at(t, (0, 0), (pol, 3), (bz, 0), (b, -3), (T - .45, 0)), (0, br(t - c.on(56)) + (b + 1. < t < T - .45))), drift(t, T, 4, -4), .9, pulse(t - c.on(56)), 0, amb=.5, fdx=12, hand=H_), FLOOD), t, round(-124 * (1 - g)), g)
def c7_girl(t, T, c):   # he still stands there. She shuts her eyes for a moment; then she says it as kindly as she can
    a = c.word(56, 2) - .15; gd = c.word(56, 6) - .2; z = c.off(56); m = c.mouth(56, t) if t >= a else 0
    ear = round(176 * (1 - ease(t / .55)))   # the hand comes back up, without the plug, to the earpiece
    bow = br(t - c.on(56)) + (.6 < t < a - .3); fig = bust(at(t, (0, 'torn'), (a - .3, 'brave'), (z + .05, 'guilt')), m, at(t, (0, (-5, -2)), (.6, (0, 2)), (a - .3, (-3, 0)), (gd, (-3, 2)), (z, (-3, 3))), 'half' if .5 < t < .6 or a - .4 < t < a - .3 else 'shut' if .6 <= t <= a - .4 or z + .05 < t < z + .2 else None, at(t, (0, 0), (.6, 3), (a - .3, -3)), (0, bow)); fig = merge(fig, E.moved(hand_ear(), 0, bow + ear))
    return looming(grade(scene(t, fig, drift(t, T, -4, 2), .9, pulse(t - c.on(56)), 0, amb=.5, fdx=12), FLOOD), t, -round(32 * ease(t / T)), 1.)
@lru_cache(None)
@cached
def _hall():   # the door of the exchange, open on the rain: frame, wall, night
    L = Layer(); g = streaks(L.m.shape, 17, 20, 60, axis=0, keep=.5); L.put(np.ones(L.m.shape, bool), 'wood', S(3)); step(L, g > .7, 1); step(L, g < -.7, -1)
    for x in range(-20, 510, 34): k = L.rect(x, -24, 2, 330); tone(L, k, 1); step(L, sh(k, 2, 0), 1)
    k = part(L, L.rect(-24, 150, 540, 6), 'wood', 4); tone(L, k & (L.yy < 152), 5); L.put(L.rect(-24, 232, 540, 80), 'wood', S(2)); tone(L, L.rect(-24, 228, 540, 5), 1)
    part(L, L.rect(196, 8, 156, 226), 'wood', 4); tone(L, L.rect(196, 8, 3, 226), 5); tone(L, L.rect(346, 8, 6, 226), 2); part(L, L.rect(208, 20, 132, 214), 'fog3', 1); f = L.rect(208, 20, 132, 214); b = blobs(L.m.shape, 4, 26); L.put(f, 'fog3', S(np.clip(np.round(2 + b * 1.2 - (L.yy - 120) / 90), 0, 4))); L.put(f & (L.yy > 200), 'road', S(2)); L.put(f & (L.yy > 200) & (streaks(L.m.shape, 5, 4, 16) > .4), 'road', S(5))
    k = part(L, L.poly([(340, 20), (392, 6), (392, 246), (340, 234)]), 'wood', 3); [tone(L, k & L.poly([(348, a), (384, a - 5), (384, b_ + 3), (348, b_)]), 2) for a, b_ in ((36, 110), (128, 214))]; part(L, L.ell(385, 126, 3, 3), 'glow', 4)   # the door, opened towards us
    return L
@lru_cache(None)
@cached
def _hooks(crane):   # four hooks beside the door, a name card over each. Her coat hangs on the last one, or it does not
    L = Layer(); part(L, L.rect(66, 60, 126, 7), 'wood', 4); tone(L, L.rect(66, 60, 126, 1), 6)
    for i, (n, m, v) in enumerate((('WARD', 'jean', 2), ('HOLT', 'leaf', 2), ('DOYLE', 'wood', 3), ('CRANE', 'sky', 3))):
        x = (82, 111, 143, 177)[i]; w = E.tw(n, fnt(8)) + 2; k = part(L, L.rect(x - w // 2, 48, w, 9), 'paper', 6); L.text(x - w // 2 + 1, 47, n, 'void', S(2), 8); L.put(L.rect(x, 62, 2, 4), 'glow', S(5)); L.put(L.rect(x - 1, 66, 4, 2), 'glow', S(6))
        if i == 3 and not crane: L.put(L.rect(x + 2, 69, 1, 3), 'glow', S(3)); continue
        k = part(L, shape(L, [(x - 2, 67), (x + 4, 67), (x + 11, 76), (x + 13, 110), (x + 12, 150 + 5 * (i % 2)), (x, 154 + 5 * (i % 2)), (x - 10, 151 + 5 * (i % 2)), (x - 11, 110), (x - 9, 76)]), m, v); step(L, k & (L.xx < x - 5), -1); step(L, k & (L.xx > x + 8), 1); [step(L, k & lock(L, [(x + a, 84), (x + a - 1, 120), (x + a * 1.3, 150)], 3, .4, .3), -1) for a in (-4, 5)]
        if i == 3: q = part(L, shape(L, [(x - 8, 73), (x, 69), (x + 2, 69), (x + 10, 73), (x + 7, 82), (x + 1, 76), (x - 5, 82)]), 'white', 5); [part(L, L.ell(x + 2, y, 1.6, 1.6), 'glow', 4) for y in (92, 106, 120)]; tube(L, [(x + 9, 78, 3.6), (x + 12, 104, 3.4), (x + 11, 126, 3)], m, v, 1)
    return L
def _night(img, t, x0, y0, x1, y1, n=70, col=(110, 146, 186)):   # rain seen through a doorway
    r = np.random.default_rng(3); o = img.copy()
    for i in range(n): x, y, v, l = r.integers(x0, x1), r.uniform(0, y1 - y0), r.uniform(190, 300), int(r.integers(4, 9)); Y = int(y0 + (y + v * t) % (y1 - y0)); e = min(y1, Y + l); o[Y:e, x] = o[Y:e, x] * .6 + np.array(col) * .4
    return o
@lru_cache(4)
def _over(b): return merge((behind(0), -166, 34 + b))
def c7_pell(t, T, c):   # her supervisor comes in out of the rain and holds the light up. She has turned her head; we look past her. Her coat hangs on its hook
    HX = 20; n = float(np.clip((t - .05) / .95, 0, 1)); st_ = int(n * 3.99); px = round(62 * (1 - ease(n))); up = -(st_ < 3 and int(t * 6) % 2)   # three steps, then he stands
    g = float(ease((t + .3) / 1.1)); sw = round((2.6 * (1 - n) + 1.3 * np.exp(-t * .15)) * np.sin(t * 3.1)); d = HX + drift(t, T, 3, -3); fl = 1 + .03 * np.sin(t * 6.3) + .02 * np.sin(t * 13); X0 = d + 24 + px; lx, ly = PELL_LAMP[0] + X0, PELL_LAMP[1] + 18; Lt = lamp(lx, ly, 210, .95 * g * fl, 1.1, 1)
    img = compose([(_hall(), d, 0, .42 + Lt * .9), (_hooks(True), d, 0, .52 + Lt * .75)]); img = _night(img, t, 208 + d, 20, 340 + d, 214); P = compose([(_pell(), X0, up, .55 + Lt * .95), (_plamp(), X0 + sw, up, .3 + .7 * g)]); k = ((sh(_pell().m, X0, up) | sh(_plamp().m, X0 + sw, up))[PAD:PAD + H, PAD:PAD + W] > 0) & ((XX < 340 + d) | (n >= 1)); img = np.where(k[..., None], P, img)
    if lx < 346 + d: img = bloom(img, lx, ly, 74, (255, 196, 100), .42 * g * fl)
    img = drops(img, t, [(240 + d, 60, 1.5, .2, 150), (262 + d, 63, 2.3, 1.1, 140), (286 + d, 60, 1.9, .7, 150)] if n >= 1 else []); img = grade(img, (.92, .94, 1.04))
    B = _over(br(t)); q = d - HX; a = compose([(B, q * 2, 0, .34 + .5 * lamp(226, 170, 200, g, 1, 1.2))]); k = sh(B.m, q * 2, 0)[PAD:PAD + H, PAD:PAD + W] > 0; return np.where(k[..., None], a, img)
@lru_cache(None)
def _over_late(): return merge((behind(1.), -166, 34))
def home_time(t, T):   # the same door, a grey morning years later: they all go home past her, and nobody turns his head. Her hook is empty
    d = 20 + drift(t, T, 1, -1); day = .62 + .35 * lamp(230 + d, 100, 230); men = Layer(); step_ = lambda x0: int((t + x0) * 4.4) % 4
    img = compose([(_hall(), d, 0, day), (_hooks(False), d, 0, day + .25)]); k = (sh(_hall().m, d, 0)[PAD:PAD + H, PAD:PAD + W] == MATS['fog3'])[..., None]; img = np.where(k, img * .25 + np.array((150, 164, 168)) * (.62 + .2 * (BAYER > YY / 230))[..., None], img).astype(np.uint8)
    for kind, x0 in ((1, 338), (0, 462)): _slide(men, walker(kind, step_(x0)), round(x0 - 74 * t) - C, 18 + step_(x0) % 2)
    F = [(men, 0, 0, .62), (_over_late(), 0, 0, .60)]; k = (men.m | _over_late().m)[PAD:PAD + H, PAD:PAD + W] > 0; return motes(grade(np.where(k[..., None], compose(F), img), GREY, (6, 10, 14)), t, 10, (200, 220, 235))
def c8_man(t, T, c):   # a wet cellar. She takes the call; while he talks we can see the moment when she understands. Then her other hand takes the plug of the box
    a, z = c.on(60), c.off(60); f = c.on(61); r = c.off(61); in_ = .55; o = pulse(t) if t < in_ else 1.; u = np.clip((t - z) / max(.1, T - z), 0, 1); back = max(f + 1.1, T - 1.5); rv = T - .28
    mood = at(t, (0, 'busy'), (1., 'listen'), (a + .55 * (z - a), 'busy'), (z - .2, 'torn'), (f + .2, 'guilt')); look = at(t, (0, (5, 0)), (1., (2, 0)), (a + .55 * (z - a), (0, 1)), (z - .2, (0, 3)), (f - .5, (-5, 1)))
    lid = 'half' if abs(t - z + .2) < .07 or abs(t - f + .5) < .07 else blink(t, 4.6, 2.2) if t < z else None; h = br(t) + (t > z); y = round(150 * (1 - ease((t - 1.3) / .6)))
    fig = merge(bust(mood, 0, look, lid, 0, (0, h)), *([E.moved(hand_ear(), 0, h + y)] if t > 1.3 else [])); H_ = [(E.held(OTH[0], OTH[1] + 17, .62, 1, 0, False, 'bank', ang=78), 0, 0)] if t > in_ else []
    H_ += reach(*OTH, t, -2, -1, mat='bank', pull=24 if t < in_ - .12 else 10 if t < in_ else 0, out=in_ + .25, press=2) + reach(*RIV, t, back, rv - .25, -1, pull=24 if t < rv - .1 else 10 if t < rv else 0, press=2)
    pl = float(1 - .22 * u); img = scene(t, fig, drift(t, T, 3, -5), 0, o, 0, amb=.5, pool=pl, hand=H_); g = np.array(FLOOD) * (1 - u) + np.array((.74, .84, 1.)) * u; return grade(img, g)
@lru_cache(None)
def walker(kind, i):   # a man in a hat going by, to the left, seen to the hips; i = 0..3 swing of the arm. Middle x 240, hat y 14
    L = Layer(); x = C; m, n = (('coat', 5), ('wood2', 3), ('jean', 3))[kind]; g = streaks(L.m.shape, 20 + kind, 4, 12, axis=0, keep=.6); a = (-1, 0, 1, 0)[i] * 13
    tube(L, [(x + 3, 92, 11), (x + 7 - a * .5, 128, 10), (x - 3 - a, 160, 8)], m, n - 1, 1, LEFT); k = part(L, shape(L, [(x - 9, 74), (x - 21, 90), (x - 25, 122), (x - 23, 160), (x - 27, 260), (x + 29, 260), (x + 25, 160), (x + 27, 110), (x + 20, 84), (x + 8, 74)]), m, n); step(L, k & (L.xx < x - 12), 1); step(L, k & (L.xx > x + 14), -1); step(L, k & (g > .8), 1); q = lock(L, [(x - 6, 140), (x - 10, 190), (x - 8, 240)], 7, .4); step(L, k & q, -1)
    k = part(L, shape(L, [(x - 10, 60), (x + 10, 58), (x + 12, 80), (x - 9, 84)]), 'skin', 4); f = part(L, shape(L, [(x - 15, 34), (x - 17, 46), (x - 22, 55), (x - 17, 58), (x - 17, 68), (x - 8, 73), (x + 8, 66), (x + 14, 50), (x + 13, 34)]), 'skin', 5); tone(L, f & (L.xx > x - 4), 4); tone(L, f & (L.yy < 46), 3); L.put(L.rect(x - 15, 46, 3, 2), 'void', S(2)); L.put(L.rect(x - 17, 63, 5, 1), 'skin', S(2)); part(L, shape(L, [(x + 3, 46), (x + 8, 46), (x + 7, 56), (x + 3, 55)]), 'skin', 4); L.put(shape(L, [(x + 8, 40), (x + 14, 40), (x + 14, 60), (x + 9, 62)]), 'wood', S(2))
    k = part(L, shape(L, [(x - 12, 76), (x + 4, 70), (x + 18, 74), (x + 18, 88), (x - 6, 98)]), m, n + 1); tone(L, k & ~sh(k, 0, 1), min(7, n + 2)); h = ('coat', 'wood', 'coat')[kind]; k = part(L, shape(L, [(x - 17, 36), (x - 16, 20), (x - 8, 13), (x + 2, 18), (x + 12, 14), (x + 18, 24), (x + 18, 38)]), h, 4); tone(L, k & (L.xx < x - 8), 5); L.put(k & (L.yy > 30), 'void', S(5)); k = part(L, shape(L, [(x - 34, 41), (x - 14, 36), (x + 12, 36), (x + 28, 34), (x + 24, 41), (x, 44)]), h, 5); tone(L, k & ~sh(k, 0, 1), 6)
    k = tube(L, [(x + 3, 94, 12), (x + 8 + a * .5, 128, 10.5), (x - 2 + a, 162, 8.5)], m, n, 1.4, LEFT); part(L, L.ell(x - 3 + a * 1.05, 172, 6, 7), 'skin', 4)
    if kind == 1: part(L, L.rect(x - 16 + a, 178, 28, 40), 'wood', 3)
    return L
def _slide(o, L, dx, dy):   # a walker onto the layer o; copies only his own columns
    a, b = C - 45 + PAD, C + 45 + PAD; a, b = max(a, -dx), min(b, L.m.shape[1] - dx)
    if b > a: k = L.m[:-dy, a:b] > 0; [getattr(o, q)[dy:, a + dx:b + dx].__setitem__(k, getattr(L, q)[:-dy, a:b][k]) for q in 'mse']
def c8_log(t, T, c):   # grey light. The whole morning goes past her desk, and nobody looks down
    a, z = c.on(64), c.off(64); d = drift(t, T, -4, 4); fl = 1 + .01 * np.sin(t); n = min(6, int(7 * np.clip((t - a) / (z - a), 0, 1))); wr = a - .8 < t < z + .1; i = [0, 1, 2, 3, 2, 1][int(t * 5) % 6] if wr and int(t * 1.1) % 4 != 3 else 0
    P = [(board(), d // 2, 0, .60)]; men = Layer()
    for kind, t0, v, x0 in ((0, -1.2, 74, 560), (2, 2.1, 66, 560), (1, 4.8, 80, 560), (0, 7.2, 70, 560)):
        x = x0 - v * (t - t0) * (9.6 / max(T, 6)); 
        if -60 < x < 560: s_ = int((t - t0) * 4.4) % 4; _slide(men, walker(kind, s_), round(x) - C, 18 + (s_ % 2))
    fig = desk(at(t, (0, 'guilt'), (z + .1, 'empty')), 0, at(t, (0, (1, 3)), (z + .4, (0, 1))), 'down' if t < z + .4 else None, at(t, (0, 3), (z + .4, 0)), f'write{i}', (0, 1 + br(t) if t < z + .4 else 0)); f = .80 + .18 * lamp(300, 30, 330)
    img = compose(P + [(men, d // 2, 0, .72), (fig, d, 0, f), (desktop(), d, 0, .72), (book(n), d, 0, .95), (_arms(f'write{i}'), d, 0, f)]); return motes(grade(img, GREY, (6, 10, 14)), t, 10, (200, 220, 235))
def c8_hair(t, T, c):   # years, from behind. What came loose is not hair any more
    q = 12 * (.12 + .88 * ease(t / (T * .82))); i = min(12, int(q)); u = q - i; d = drift(t, T, 3, -3); r = .72 + .28 * np.sin(t * 1.6); li = .78 + .22 * lamp(66, 90, 330, r); A = [compose([(board(), d // 2, 0, .34 + .3 * lamp(66, 90, 130, r)), (bulb((RIV,)), d // 2, 0, .6 + .4 * r), (_reach(j), d, 0, li), (_beh(j), d, 14, li)]) for j in ((i, i + 1) if i < 12 and u > .02 else (i,))]
    img = dissolve(A[0], A[-1], ease(u * 1.6)) if len(A) > 1 else A[0]; k = sh(_beh(i).m, d, 14)[PAD:PAD + H, PAD:PAD + W] > 0; img = grade(img, (.70, .86, 1.04)); return motes(np.where(k[..., None], img, bloom(img, 66 + d // 2, 93, 46, (255, 150, 60), .6 * r)), t, 16, (150, 180, 200))
@lru_cache(None)
def _reach(q):   # q = 0..12: what grows out of her hair finds the board
    L = Layer()
    for i, (x, y, a, b) in enumerate(((120, 166, 176, 236), (390, 110, 300, 230), (66, 110, 160, 252), (444, 166, 318, 252), (120, 54, 184, 214), (336, 54, 292, 210), (390, 166, 306, 246), (12, 166, 168, 250))):
        p = float(np.clip((q - 2 - i * .9) / 3, 0, 1)); path = crv([(a, b), ((a * 2 + x) / 3, max(b, y) + 22 - i), ((a + x * 2) / 3, y + 40 + 3 * i), (x, y)], False, 14); path = path[:round(len(path) * p)]
        if len(path) < 3: continue
        k = L.line(path, 4); L.put(grow(k) & ~k, 'void', S(1)); L.put(k, 'void', S(7)); e = k & ~sh(k, 1, 1); L.put(e, 'metal', S(4)); L.put(e & ((L.xx + 7 * i).astype(int) % 30 < 9), 'metal', S(6))
    return L
@lru_cache(None)
def _cables(front):   # the same cables from the front: behind her neck, and down over both shoulders
    L = Layer(); P = [(-40, 60, -58, 120, -84), (-30, 50, -66, 130, -104), (36, 56, 60, 118, 88), (28, 48, 68, 132, 110), (-46, 70, -52, 130, -62), (44, 70, 54, 134, 66), (-20, 42, -74, 118, -128), (20, 42, 78, 118, 134)] if not front else [(-44, 72, -56, 136, -58), (43, 74, 58, 140, 56), (-47, 84, -50, 146, -40), (46, 86, 50, 150, 38), (-40, 64, -62, 128, -76), (40, 66, 64, 134, 78)]
    for i, (a, y, b, y1, e) in enumerate(P): k = lock(L, [(C + a, y), (C + b, y + 34), (C + b * 1.02, y1), (C + e * .92, 190), (C + e, 300)], 5.4 - i % 2, .9, .7); L.put(grow(k) & ~k, 'void', S(1)); L.put(k, 'void', S(5)); q = k & ~sh(k, 1, 0); L.put(q, 'metal', S(3)); L.put(q & ((L.yy + 13 * i).astype(int) % 40 < 9), 'metal', S(5))
    return L
@lru_cache(32)
def _late(mood, m, look, lid, tilt, head): fr = BIG; return merge(_cables(0), _body(*fr), *[(q, *head) for q in (_back(*fr, tilt, False), _face(*fr, tilt), _look(*fr, tilt, mood, m, *look, lid), _front(*fr, tilt))], _collar(*fr), _cables(1))
def c8_hung(t, T, c):   # she does not blame them. Then the light leaves her face, and only the lamp is left
    a, z, v = c.on(67), c.off(67), c.on(68); would = c.word(67, 14); e = c.off(68); g = float(ease((t - z - .2) / max(.5, (v - z) * .8 + (e - v) * .75))); d = drift(t, T, -5, 5); r = .8 + .2 * np.sin(t * 1.6)
    mood = at(t, (0, 'guilt'), (would - .3, 'torn'), (z + .3, 'empty'), (v - .4, 'gone')); m = c.mouth(67, t) if t < z + .1 else 0; look = at(t, (0, (0, 3)), (a - .2, (0, 0)), (would - 1.2, (-4, 1)), (would - .2, (0, 0)), (z + .3, (0, 2)), (v - .4, (0, 0))); lid = 'half' if t < a - .2 or abs(t - would + .25) < .06 else blink(t, 4.9, 1.3) if t < z else 'shut' if z + .2 < t < z + .38 else None
    fig = _late(mood, m, look, lid, at(t, (0, 0), (would - .3, 3), (z + .3, 0)), (0, (br(t) if t < v else 0))); warm = lamp(66, 110, 300, 1.05 * r, .95, 1.1); dark = 1 - g * np.clip(1.25 - np.hypot((XX - C - d) / 74, (YY - 104) / 92), 0, 1) * .96; f = np.clip((.30 * (1 - g * .75) + warm * (.95 - .35 * g) + .22 * (1 - g)) * dark, .02, 1.05)
    img = compose([(board(), d // 2, 0, .26 + .5 * warm * (1 - .3 * g)), (bulb((RIV,)), d // 2, 0, .6 + .4 * r), (fig, d, 0, f)]); img = grade(img, (.74, .86, 1.02)); k = sh(fig.m, d, 0)[PAD:PAD + H, PAD:PAD + W] > 0; return motes(np.where(k[..., None], img, bloom(img, 66 + d // 2, 93, 50, (255, 150, 60), .65 * r)), t, 14, (170, 180, 190))
if __name__ == '__main__': assert len(FALL) == 17 and all(bust(m).m.any() for m in MOODS) and np.array_equal(behind(9).m, behind(3).m); print('ok')
