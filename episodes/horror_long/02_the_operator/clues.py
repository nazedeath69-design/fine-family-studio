# The clues: the door that is held shut, the empty hook, the cut wires, the fingers round the door. Shots of module 'clues'.
# ---- WHERE THINGS ARE (for power.py, hide.py, exch_now.py). Door wall seen from INSIDE:
#   hinge LEFT, round handle RIGHT (nearest the switchboard, as in xn.room()); it opens inwards, towards us. The switchboard wall is to the right of it.
#   coat hooks are LEFT of the door, so xn.room() does not show them: WARD, HOLT, DOYLE (coats grey with dust), CRANE (empty).
#   the broom stands jammed under the handle and leans to the lower RIGHT, bristles on the floor. From c6_door on it lies on the floor and the door is open a hand's width.
#   when she faces us, her BARE foot is on screen LEFT, the SHOE (strap, small brass buckle) on screen RIGHT: the shoe is on her own left foot.
#   behind the board: c5_wire mends a black cloth wire, c5_join a pale one; the third is power's. From c5_three on warm light comes from the board, so from the RIGHT.
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from engine.wpx import *
import exch_now as xn
wren = xn.wren; S, grow, crv, shape, part, tone, step, lock, strand, tube, ink = (getattr(wren, n) for n in 'S grow crv shape part tone step lock strand tube ink'.split())
lay, ramp, drift, night, shine, motes, over_, cable = xn.lay, xn.ramp, xn.drift, xn.night, xn.shine, xn.motes, xn.over_, xn.cable
KNOCKS = (.67, .78, .89)   # all at the same distance. c5_shut: the three knocks, fractions of the shot length (for the sound person)
JAM = .42                  # c5_shut: the broom is in, and the picture cuts to the foot of the door
SLAM = .15                 # c5_shut: the door falls shut
AMB = (226, 140, 60)
def tex(seed, a=1): return streaks(Layer().m.shape, seed, 6, 30, a)

# ================================================================ the foot of the door, very close
GAP, SILL, FLOOR = 102, 146, 168   # lower edge of the boards, where she stands, where our floor begins
FEET = (196, 288)   # bare, shoe
def _outside():   # fog and grass seen through the gap
    L = Layer(); k = L.rect(-PAD, 60, 528, 100); L.put(k, 'fog1', np.clip(.62 + .0035 * (L.yy - 100), 0, 1), .72); foliage(L, [(x, 146, 34, 9 + 5 * (i % 3)) for i, x in enumerate(range(-10, 500, 44))], 'fog2', 4, (.2, -1), .50, .16, .3); tufts(L, -20, 500, SILL + 1, 'fog3', 5, 3, 13, .40, 3)
    k = L.rect(-PAD, SILL, 528, 40); n = blobs(L.m.shape, 7, 26, 3); L.put(k, 'fog2', np.clip(.52 + .10 * n, 0, 1)); L.add(k & (L.yy < SILL + 1.5), .16); L.put(k & (L.yy > FLOOR - 5), 'near', S(1)); return L   # the stone step
def _boards():
    L = Layer(); r = np.random.default_rng(12); gv, n = tex(13, 0), blobs(L.m.shape, 14, 30, 3); x = -30
    for i, w in enumerate((62, 56, 64, 58, 60, 56, 62, 58, 70)):
        e = GAP + (0, 3, -2, 1, -3, 2, 0, 3, 0)[i] + np.round(1.6 * np.sin(L.xx * .41 + i) + 1.1 * np.sin(L.xx * .97)); k = L.rect(x, -PAD, w, 200) & (L.yy < e)
        L.put(k, 'roof', np.clip(.40 + (r.random() - .5) * .07 + .07 * gv + .05 * n - .0016 * np.clip(L.yy, 0, 200), 0, 1)); L.add(k & (L.xx < x + 1.5), .14); L.add(k & (L.xx > x + w - 2.5), -.24); L.add(k & (L.yy > e - 14) & (n > .05), -.09); L.put(k & (L.yy > e - 2), 'near', S(1)); L.put(k & (L.xx < x + 1.5) & (i > 0), 'fog1', S(5), .62); x += w   # damp has eaten the ends
    k = L.rect(-PAD, 24, 528, 34); g = tex(15); L.put(sh(k, 0, 5) & ~k, 'near', S(2)); L.put(k, 'roof', np.clip(.46 + .07 * g + .04 * n, 0, 1)); L.rim(k, 0, -1, .16, -.24); L.put(L.rect(-PAD, 23, 528, 1) & (g > -.6), 'white', S(4))
    for i in range(9):
        for y in (33, 48): a = i * 59 + 2; q = L.ell(a, y, 2.6, 2.6); L.put(grow(q), 'void', S(1)); L.put(q, 'metal', S(4)); L.put(L.rect(a, y - 1, 1, 1), 'metal', S(6)); L.add(L.rect(a, y + 3, 1, 9), -.12)   # nails, and the rust that ran down from them
    return L
def _near_floor():
    L = Layer(); k = L.yy >= FLOOR; n, g = blobs(L.m.shape, 16, 30, 3), tex(17, 0); u = (L.xx - 240) / np.maximum(1, L.yy - 60) * 2.1; p = np.floor(u).astype(int)
    L.put(k, 'wood2', np.clip(.44 + .03 * ((p * 7919) % 5 - 2) + .05 * g + .06 * n, 0, 1)); L.add(k & (u - p < 2.1 * 1.4 / np.maximum(1, L.yy - 60)), -.24); L.add(k & (L.yy < FLOOR + 1.5), .14); return L
def _broom_low():
    L = Layer(); a, b = np.array((352., -30.)), np.array((398., 168.)); k = L.line([tuple(a), tuple(b)], 9); part(L, k, 'wood', 4); tone(L, k & ~sh(k, 3, 0), 5); tone(L, k & ~sh(k, -3, 0), 3)
    h = part(L, shape(L, [(372, 166), (420, 160), (432, 172), (434, 186), (374, 192), (366, 180)]), 'wood', 4); tone(L, h & (L.yy < 171), 5); r = np.random.default_rng(3)
    for i in range(72): x = 370 + i * .9; q = L.line([(x, 186 - (i / 72) * 5), (x + r.normal(0, 3) + (i - 36) * .16, 214 + r.integers(-4, 7))], 2); L.put(q, 'paper', S(int(r.integers(2, 5))))
    for y in (194, 199): L.put(L.line([(371, y), (433, y - 4)], 1), 'red', S(4))
    return ink(L)
def _bare(x):   # long, grey, clean, no wound: the front of a bare foot
    L = Layer(); k = part(L, shape(L, [(x - 11, 66), (x + 13, 66), (x + 17, 110), (x + 26, 134), (x + 27, 146), (x - 24, 147), (x - 25, 137), (x - 15, 110)]), 'pale', 4); tone(L, k & (L.xx > x + 11 + (L.yy - 110) * .24), 3); tone(L, k & shape(L, [(x - 8, 70), (x + 2, 70), (x + 3, 112), (x + 1, 132), (x - 12, 134), (x - 9, 110)]), 5)
    for a in (-9, 1, 10): step(L, k & L.line([(x + a * .5, 104), (x + a * 1.35, 136)], 1), -1)
    for a, r, y in ((-23, 4.4, 148), (-15, 4.9, 150), (-6, 5.2, 151), (4, 5.5, 151.5), (17, 8, 151)):
        q = L.ell(x + a, y - 3, r, r + 3.5); part(L, q, 'pale', 5); tone(L, q & (L.xx > x + a + r * .45), 4); tone(L, q & (L.yy > y + 2), 3); tone(L, L.ell(x + a - .5, y, r * .55, 2.4), 6); L.put(L.rect(round(x + a - r * .4), round(y - 2), round(r * .8), 1), 'pale', S(3))
    return L
def _strap(x):   # a neat old strap shoe, wet, with a small brass buckle
    L = Layer(); k = part(L, shape(L, [(x - 13, 60), (x + 12, 60), (x + 16, 100), (x + 19, 134), (x - 19, 134), (x - 16, 100)]), 'pale', 4); tone(L, k & (L.xx > x + 7), 3); tone(L, k & (L.xx < x - 1) & (L.xx > x - 9), 5)
    s_ = shape(L, [(x - 21, 113), (x - 16, 112), (x - 15, 126), (x - 9, 134), (x, 136), (x + 9, 134), (x + 15, 126), (x + 16, 112), (x + 21, 113), (x + 24, 130), (x + 25, 142), (x + 20, 151), (x + 9, 157), (x - 9, 157), (x - 20, 151), (x - 25, 142), (x - 24, 130)]); part(L, s_, 'coat', 3); tone(L, s_ & (L.yy > 152), 1); tone(L, s_ & ~sh(s_, 0, 1) & (L.yy < 140), 6); tone(L, s_ & (np.abs(L.xx - x) > 19), 2)
    q = shape(L, [(x - 17, 142), (x - 9, 140), (x - 2, 141), (x - 6, 145), (x - 15, 147)]); L.put(q, 'fog2', S(5)); L.put(q & ~sh(q, 0, 1), 'fog1', S(7)); L.put(L.ell(x + 13, 144, 5, 1.2), 'fog2', S(4)); L.put(L.line([(x - 14, 155), (x + 14, 155)], 1), 'fog2', S(3))   # wet shine
    b = L.poly([(x - 19, 112), (x, 116), (x + 19, 112), (x + 21, 118), (x, 123), (x - 21, 118)]); part(L, b, 'coat', 3); L.put(b & ~sh(b, 0, 1), 'fog2', S(4)); c = L.rect(x + 7, 110, 12, 12); L.put(grow(c), 'void', S(1)); L.put(c, 'glow', S(3)); L.put(L.rect(x + 10, 113, 6, 6), 'coat', S(1)); L.put(L.rect(x + 7, 110, 12, 1) | L.rect(x + 7, 110, 1, 9), 'glow', S(6)); L.put(L.rect(x + 11, 115, 7, 1), 'glow', S(4)); L.put(L.rect(x + 8, 111, 2, 2), 'glow', S(7)); return L
def _wetstep():   # what they leave: dark wet marks on the stone, and a little water that finds its way in to us
    L = Layer(); a, b = FEET
    for q in (L.ell(a, 153, 24, 4) | L.ell(a, 157, 13, 3), L.ell(b, 153, 23, 4.4) | L.ell(b, 159, 9, 2)):
        L.put(q, 'fog3', S(3)); L.put(q & ~sh(q, 0, 1), 'sky', S(7), .82); L.put(q & sh(q, 0, -1) & ~sh(q, 0, -2) & (tex(8) > -.2), 'sky', S(6), .7)
    return L
TRICK = [(292, 160), (290, 170), (283, 180), (286, 190), (276, 201), (270, 206)]
def low(t, dx, foot, shake=0, wet=0., run=0., feet=None):   # foot = how far each foot is down, 0 (gone) .. 1 (stands). -> picture. feet = instead of foot: (layer, dx, dy, middle of its shadow, half its width, how dark 0..1)
    d = np.maximum(0, YY - FLOOR); spill = np.exp(-d / 34) * (YY >= FLOOR - 2) * (1.02 + .05 * np.sin(t * .9))
    feet = feet or [(lay(fn, x), 0, round(-52 * (1 - f)), x, 27, f) for fn, x, f in zip((_bare, _strap), FEET, foot)]
    for _, _, _, x, w_, f in feet: c = x + dx + (x - 240) * d * .006; spill = spill * (1 - .88 * f * np.clip((w_ + .16 * d - np.abs(XX - c)) / 4, 0, 1))   # their shadows lie towards us
    P = [(lay(_outside), dx, 0, 1.)] + ([(lay(_wetstep), dx, 0, 1.)] if wet else [])
    P += [(merge((L, a + dx, b)), 0, 0, .80) for L, a, b, _, _, f in feet if f > 0]
    P += [(lay(_boards), dx + shake, 0, .60 + .25 * np.clip((YY - 60) / 60, 0, 1)), (lay(_near_floor), dx, 0, .42 + .70 * spill), (lay(_cordlow), dx, 0, .9 + .5 * spill), (lay(_broom_low), dx + shake, 0, .62 + .4 * spill)]
    img = night(compose(P), .4); img = shine(img, spill * .8, .30, (150, 200, 214))
    if run > 0:
        p = crv(TRICK, False, 8); p = p[:max(2, round(len(p) * run))]; im = Image.fromarray(img); q = ImageDraw.Draw(im); p = [(round(x + dx), round(y)) for x, y in p]; q.line(p, fill=(14, 28, 44), width=3); q.line([(x + 1, y) for x, y in p], fill=(150, 196, 214), width=1); q.ellipse([p[-1][0] - 2, p[-1][1] - 1, p[-1][0] + 2, p[-1][1] + 2], fill=(26, 48, 66)); q.point([p[-1]], fill=(224, 244, 244)); img = np.array(im)
    return img
def _side(shoe, q):   # the same foot when it has turned to the right; q = 1, 2, 3: how far round
    import dialop as d_; L = Layer(); x = FEET[shoe]; an = d_.foot_side(L, x, 155 - 2 * shoe, 128, 0, shoe); k = part(L, L.poly([(an[0] - 14, 40), (an[0] + 15, 40), (an[0] + 11, an[1] + 3), (an[0] - 11, an[1] + 3)]), 'coat' if shoe else d_.SK, 4); tone(L, k & (L.xx > an[0] + 4), 5); ink(L)
    i = np.round(x + PAD + (np.arange(L.m.shape[1]) - x - PAD) / (.5, .76, 1.)[q - 1]).astype(int).clip(0, L.m.shape[1] - 1); L.m, L.s, L.e = L.m[:, i], L.s[:, i], L.e[:, i]; return L
def _going(u, shoe):   # c5_away: one foot, u = part of the time under the door. It stands, turns to the far sound, goes. -> an entry for low(feet=)
    a, g = ((.52, .72), (.40, .80))[shoe]; q = sum(u > a + .035 * i for i in range(3)); v = float(ease((u - g) / .15)); x = FEET[shoe]; w = (27, 34, 46, 60)[q]
    return lay(_side, shoe, q) if q else lay((_bare, _strap)[shoe], x), round(150 * v), round(-56 * v) - (3 if 0 < u - a < .07 else 0), x + (0, 14, 26, 42)[q] + 150 * v, w, 1 - v
def _cordlow(): L = Layer(); cable(L, [(120, 142), (116, 160), (98, 178), (112, 196), (80, 216), (30, 236), (-40, 250)], 4, 21, 6); return L   # the cord comes in under the door
def _falls(img, t, t0, seed, n=16, x0=90, x1=400, y0=70):   # dust that a knock shakes loose
    if not 0 <= t - t0 < 1.2: return img
    u = t - t0
    for a, b, c in np.random.default_rng(seed).random((n, 3)):
        x, y = int(x0 + a * (x1 - x0) + 3 * np.sin(u * 4 + 9 * b)), int(y0 + 12 * b + u * (22 + 40 * c)); q = .75 * (1 - u / 1.2)
        if 0 <= y < 206: img[y, x] = np.clip(img[y, x] + (np.array((176, 200, 206)) - img[y, x]) * q, 0, 255)
    return img

# ================================================================ the wall with the door, whole (c5_shut, c5_away, c11_clues)
DX, DW, DY, FY = 214, 68, 46, 184   # door: hinge x, width, top, floor line
KN = (DX + DW - 9, 118)             # handle
HOOKS = (44, 86, 128, 170)
def _wall():
    L = Layer(); n, n2, g, gv = blobs(L.m.shape, 31, 34, 3), blobs(L.m.shape, 32, 13, 2), tex(33), tex(34, 0); L.put(L.m == 0, 'metal', np.clip(.40 + .05 * n + .03 * gv + .0006 * (L.yy - 90), 0, 1)); j = n2 > .55; L.add(j, .07); L.add(j & ~sh(j, 0, -1), -.12)
    k = (L.yy > 138) & (L.yy < FY); L.put(k, 'wood2', np.clip(.40 + .05 * gv, 0, 1)); L.add(k & (L.xx.astype(int) % 13 == 0), -.2); L.add(k & (L.xx.astype(int) % 13 == 1), .07); q = L.rect(-PAD, 135, 528, 4); L.put(q, 'wood2', S(4)); L.rim(q, 0, -1, .16, -.24); q = L.rect(-PAD, FY - 7, 528, 7); L.put(q, 'wood2', S(3)); L.rim(q, 0, -1, .15, -.1); L.put(L.rect(-PAD, 14, 528, 3), 'wood2', S(3)); L.put(L.yy < 14, 'near', S(2))
    k = L.yy >= FY; u = (L.xx - 240) / np.maximum(1, L.yy - 100) * 6.3; p = np.floor(u).astype(int); L.put(k, 'wood2', np.clip(.44 + .03 * ((p * 7919) % 5 - 2) + .04 * g + .05 * n, 0, 1)); L.add(k & (u - p < 6.3 / np.maximum(1, L.yy - 100)), -.18); L.put(L.rect(-PAD, FY, 528, 1), 'void', S(1))
    k = L.poly([(392, -30), (520, -30), (520, 300), (392, FY)]); L.put(k, 'near', np.clip(.42 + .05 * n, 0, 1)); L.put(L.line([(392, -30), (392, FY)], 2), 'void', S(1))   # the corner: the switchboard's wall comes towards us
    Z = lambda x, y: 100 + (y - 100) * (1 + (x - 392) / 170)
    k = L.poly([(400, Z(400, 34)), (520, Z(520, 34)), (520, Z(520, 176)), (400, Z(400, 176))]); L.put(k, 'wood2', np.clip(.36 + .04 * g, 0, 1)); L.rim(k, -1, 0, .15, 0); k = L.poly([(408, Z(408, 44)), (520, Z(520, 44)), (520, Z(520, 134)), (408, Z(408, 134))]); L.put(k, 'near', S(2))
    for i, x in enumerate((414, 422, 431, 441, 452, 464, 477, 491)):
        for v in range(50, 134, 11): y = Z(x, v); L.put(L.ell(x, y, 1 + i * .18, 1.4 + i * .2), 'metal', S(3)); L.put(L.rect(x, round(y), 1, 1), 'white', S(5)); L.put(L.ell(x, y + 5 + i * .6, 1 + i * .15, 1.4 + i * .2), 'void', S(0))
    k = L.poly([(400, Z(400, 140)), (520, Z(520, 140)), (520, Z(520, 152)), (400, Z(400, 152))]); L.put(k, 'white', np.clip(.34 + .05 * g, 0, 1)); L.rim(k, 0, -1, .15, -.25)
    k = L.rect(DX - 8, DY - 8, DW + 16, FY - DY + 8); L.put(sh(k, 3, 2) & ~k & (L.yy < FY), 'near', S(1)); L.put(k, 'wood2', np.clip(.52 + .05 * gv, 0, 1)); L.rim(k, 1, -1, .18, -.2); L.put(L.rect(DX - 8, DY - 9, DW + 16, 1) & (g > -.6), 'white', S(5)); L.m[L.rect(DX, DY, DW, FY - DY + 1)] = 0   # the hole stays open: _night() shows through
    return L
def _night():   # what the open door shows
    L = Layer(); k = L.rect(DX - 6, DY - 6, DW + 12, 150); L.put(k, 'fog1', np.clip(.50 + .0018 * (L.yy - 40), 0, 1), .62)
    for x, w, m, v in ((226, 7, 'fog2', .4), (262, 9, 'fog2', .34), (240, 4, 'fog1', .3)): trunk(L, x, DY - 6, 176, w, m, int(x), v, 1)
    L.put(k & (L.yy > 172), 'fog2', S(3)); tufts(L, DX - 4, DX + DW + 4, 178, 'fog3', 9, 4, 12, .4); return L
BIG = np.pad(BAYER, PAD, 'wrap')
def _hooks():   # hooks, coats and cards from across the room
    L = Layer(); g = tex(35); k = L.rect(26, 62, 162, 13); L.put(sh(k, 1, 3), 'near', S(2)); part(L, k, 'wood2', 5); L.add(k, .05 * g); tone(L, k & ~sh(k, 0, 1), 6)
    for i, x in enumerate(HOOKS):
        L.put(L.rect(x - 9, 64, 18, 6), 'paper', S(4 if i < 3 else 6)); L.put(L.rect(x - 6, 67, 12, 1), 'void', S(1)); L.put(L.line([(x, 73), (x, 79), (x + 3, 81), (x + 4, 78)], 2), 'glow', S(3)); L.put(L.rect(x, 73, 1, 4), 'glow', S(5))
    for x, w, h, m, v in ((44, 15, 82, 'coat', 5), (86, 14, 66, 'plum', 3), (128, 15, 88, 'jean', 3)):
        for sd in (-1, 1): q = part(L, shape(L, [(x + sd * w * .45, 86), (x + sd * w * .95, 91), (x + sd * w * 1.12, 116), (x + sd * w * 1.0, 78 + h * .72), (x + sd * w * .62, 78 + h * .72), (x + sd * w * .6, 110)]), m, v - (sd > 0)); L.put(q & ~sh(q, 0, 2) & (L.yy < 96), 'white', S(4))   # sleeves
        k = part(L, L.poly([(x - 3, 79), (x + 3, 79), (x + w * .62, 85), (x + w * .60, 112), (x + w * .8, 78 + h), (x - w * .8, 78 + h), (x - w * .60, 112), (x - w * .62, 85)]), m, v); top = k & ~sh(k, 1, 3) & (L.yy < 90); L.put(top, 'white', S(4)); L.put(k & sh(top, 0, 2) & (BIG < .4), 'white', S(3))
        step(L, L.line([(x, 90), (x, 77 + h)], 1) & k, -2); step(L, k & (L.line([(x - 6, 84), (x, 97)], 1) | L.line([(x + 6, 84), (x, 97)], 1)), 2)
        for d in (-6, 6): q = L.line([(x + d * .7, 108), (x + d, 76 + h)], 1) & k; step(L, q, -1); step(L, sh(q, 1, 0) & k, 1)
    return L
def _pt(a):   # a point of the open door leaf: u 0..1 from the hinge, y as on the wall
    c, s_ = np.cos(np.radians(a)), np.sin(np.radians(a))
    def f(u, y): z = 1 / (1 - u * DW * s_ / 300); return 240 + (DX + u * DW * c - 240) * z, 104 + (y - 104) * z
    return f
def _leaf(a):   # the door leaf from inside, a = degrees open
    L = Layer(); P = _pt(a); gv = tex(36, 0); r = np.random.default_rng(9)
    for i in range(6):
        u0, u1 = i / 6, (i + 1) / 6; y = FY - 3 + i % 3; k = L.poly([P(u0, DY), P(u1, DY), P(u1, y), P(u0, y)]); L.put(k, 'roof', np.clip(.45 + .05 * gv + (r.random() - .5) * .08, 0, 1)); q = L.line([P(u0, DY), P(u0, FY - 2)], 1); L.put(q, 'near', S(2)); L.add(sh(q, 1, 0) & k, .12)
    for y in (62, 150): k = L.poly([P(.02, y), P(.98, y), P(.98, y + 13), P(.02, y + 13)]); L.put(sh(k, 0, 2), 'near', S(2)); L.put(k, 'roof', S(4)); L.rim(k, 0, -1, .2, -.1)
    x, y = P(.87, KN[1]); k = L.poly([P(.80, KN[1] - 9), P(.94, KN[1] - 9), P(.94, KN[1] + 11), P(.80, KN[1] + 11)]); L.put(k, 'metal', S(3)); q = L.ell(x, y, 3.6, 3.6); L.put(grow(q), 'void', S(1)); L.put(q, 'metal', S(5)); L.put(L.rect(round(x), round(y) - 2, 2, 2), 'metal', S(7))
    if a: L.put(L.line([P(1, DY), P(1, FY - 2)], 2), 'roof', S(6))
    return L
BROOM = dict(lean=((304, 78), (312, 188)), jam=((KN[0] + 1, KN[1] + 6), (318, 199)))
def _broom(p):
    L = Layer(); a, b = BROOM[p]; k = L.line([a, b], 4); part(L, k, 'wood', 5); tone(L, k & ~sh(k, 1, 0) & ~sh(k, 0, 1), 6); d = np.subtract(b, a) / np.hypot(*np.subtract(b, a)); n = np.array((-d[1], d[0])); b = np.array(b, float)
    h = L.poly([b + n * 8 - d * 3, b - n * 8 - d * 3, b - n * 9 + d * 2, b + n * 9 + d * 2]); part(L, h, 'wood', 4); q = L.poly([b + n * 9 + d * 2, b - n * 9 + d * 2, b - n * 11 + d * 13, b + n * 11 + d * 13]); part(L, q, 'paper', 4); [step(L, L.line([tuple(b + n * i + d * 2), tuple(b + n * i * 1.2 + d * 13)], 1) & q, -1) for i in range(-8, 9, 3)]; return L
_mb = {}
def moon():   # the windows are behind us: two barred patches of moonlight on the wall
    if 'b' not in _mb:
        b = np.zeros((H, W), np.float32)
        for x0, w in ((60, 60), (196, 62)):
            u = XX - (YY - 30) * .32 - x0; v = YY - 26 + u * .10
            for a, c in ((0, 18), (27, 45), (54, 74), (84, 112)): b = np.maximum(b, np.clip(np.minimum(v - a, c - v) / 2.5, 0, 1) * np.clip(np.minimum(u, w - u) / 2.5, 0, 1) * np.clip(np.abs(u - w / 2) - .8, 0, 1))
        _mb['b'] = b
    return _mb['b']
def wall(t, dx=0, open_=0, broom=None, parts=(), light=1., jolt=0, shade=None):   # -> picture. parts stand before the door, compose() style; open_ = degrees
    b = moon() * light * (.92 + .08 * np.sin(t * .6))
    if shade is not None: b = b * np.clip((np.abs(XX - shade - (YY - 100) * .1) - np.where(YY < 52, 11, np.minimum(9 + (YY - 52) * 1.2, 24))) / 4, 0, 1)   # a tall narrow shadow, head and shoulders
    o = min(1, open_ / 40); spill = o * lamp(250 + dx, 196, 150, .9, 1.2, .6)
    li = .52 + .10 * light + .36 * b + .55 * spill; wb = np.zeros((H, W), np.float32); wb[FY - 1:FY + 26] = (np.exp(-np.arange(27) / 7.) * .8)[:, None] * ((XX[0] > DX + dx + 2) & (XX[0] < DX + DW + dx - 2))
    P = [(lay(_night), dx, 0, 1.), (lay(_wall), dx, 0, li + .30 * wb), (lay(_hooks), dx, jolt, li), (lay(_leaf, round(open_)), dx, 0, li + .05)]
    if broom: P.append((lay(_broom, broom), dx, 0, li + .12))
    a = compose(P[:-1] if broom else P); front = [(L, a_ + dx, c, q) for L, a_, c, q in parts] + (P[-1:] if broom else [])
    if not open_: a = shine(a, wb, .35, (150, 200, 214))   # the light under the shut door
    img = shine(night(over_(a, front), .8), b, .14)
    return motes(img, t, .15 + .7 * b)

# ================================================================ the handle, close (c5_shut, second beat)
def _handle():
    L = Layer(); r = np.random.default_rng(41); gv, g, n = tex(42, 0), tex(43), blobs(L.m.shape, 44, 34, 3); L.put(L.m == 0, 'metal', np.clip(.40 + .05 * n + .03 * gv, 0, 1)); k = L.rect(330, -PAD, 46, 330); L.put(k, 'wood2', np.clip(.50 + .06 * gv, 0, 1)); L.rim(k, 1, 0, .2, -.2); L.put(L.rect(322, -PAD, 8, 330), 'void', S(1)); L.put(L.rect(325, -PAD, 2, 330), 'fog1', S(5), .55)   # frame, and the night in the crack
    for i in range(6): x = -40 + 62 * i; k = L.rect(x, -PAD, 62, 330) & (L.xx < 322); L.put(k, 'roof', np.clip(.42 + .07 * gv + .04 * n + .06 * (r.random() - .5), 0, 1)); L.add(k & (L.xx < x + 1.5), .15); L.add(k & (L.xx > x + 59), -.24); L.put(k & (L.xx < x + 1), 'fog1', S(5), .55)
    k = L.rect(-PAD, 176, 346, 44); L.put(sh(k, 0, 5) & (L.xx < 322), 'near', S(2)); L.put(k, 'roof', np.clip(.47 + .07 * g, 0, 1)); L.rim(k, 0, -1, .18, -.24)
    k = shape(L, [(240, 14), (284, 14), (288, 50), (284, 104), (240, 104), (236, 50)]); L.put(sh(k, -3, 4), 'near', S(2)); part(L, k, 'metal', 3); L.rim(k, 1, -1, .22, -.2); L.put(L.ell(262, 90, 3, 4) | L.rect(261, 92, 3, 8), 'void', S(0))
    q = L.ell(262, 50, 19, 19); L.put(sh(q, -4, 6), 'near', S(1)); part(L, q, 'metal', 4); tone(L, q & ~L.ell(266, 46, 17, 17), 3); tone(L, L.ell(267, 44, 9, 8) & q, 5); L.put(L.ell(269, 41, 4, 3), 'metal', S(7)); return L
def _shaft(): L = Layer(480, 330); k = L.line([(276, 72), (330, 140), (440, 278)], 13); part(L, k, 'wood', 4); tone(L, k & ~sh(k, 0, 4), 5); tone(L, k & ~sh(k, 0, 1), 6); tone(L, k & ~sh(k, 0, -4), 3); return L
def _strip(w_): return lift(wren.hand_strip(w_), 0, 0)
def handle(t, k, dx):   # k 0..1: three shoves, then it holds
    d = 0 if k > .52 else 7 if k > .34 else 20 if k > .14 else 34; thud = int(.52 < k < .62); b = lamp(300, 90, 230); li = .62 + .32 * b; h = lambda w_: (lay(_strip, w_), dx + d // 2, d, li + .22)
    return motes(shine(night(compose([(lay(_handle), dx - thud, thud, li), h('under'), (lay(_shaft), dx + round(d * .7), d, li + .1), h('over')]), .7), b, .10), t, .3 + .5 * b, 50, 9)

# ================================================================ four hooks
CX4, NAMES = (84, 184, 284, 384), ('WARD', 'HOLT', 'DOYLE', 'CRANE')
CARDY, BASE = 34, 168
def _coat(L, x, w, y1, m, v, belt=0, scarf=0, seed=0):   # an old coat on its hook, dust lying on collar and shoulders
    n = blobs(L.m.shape, 60 + seed, 12, 2)
    for sd in (-1, 1):
        q = part(L, shape(L, [(x + sd * w * .50, 90), (x + sd * w * .92, 97), (x + sd * w * 1.10, 122), (x + sd * w * 1.06, y1 - 34), (x + sd * w * .98, y1 - 26), (x + sd * w * .70, y1 - 26), (x + sd * w * .66, 126)]), m, v - (sd > 0)); step(L, q & ~sh(q, 2, 0), 1)
        for y in (112, 121, y1 - 48): step(L, q & L.line([(x + sd * w * .72, y), (x + sd * w * 1.0, y + 5)], 1), -1)
        o = q & ~sh(q, 0, 4) & (L.yy < 112); L.put(o, 'white', S(4)); L.put(q & sh(o, 0, 3) & (BIG < .5), 'white', S(3)); L.put(q & (L.yy > y1 - 32), m, S(max(1, v - 1)))
    k = part(L, shape(L, [(x - 6, 82), (x + 6, 82), (x + w * .5, 88), (x + w * .72, 98), (x + w * .66, 126), (x + w * .74, y1 - 20), (x + w * .80, y1), (x, y1 + 2), (x - w * .80, y1), (x - w * .74, y1 - 20), (x - w * .66, 126), (x - w * .72, 98), (x - w * .5, 88)]), m, v)
    for u in (-.5, -.28, .3, .52): q = lock(L, [(x + u * w * .8, 128), (x + u * w * .95, y1 - 30), (x + u * w * 1.1, y1)], 5, .8, .2) & k; step(L, q, -1); step(L, sh(q, -2, 0) & k & ~q, 1)
    step(L, L.line([(x, 112), (x, y1)], 2) & k, -2)
    for y in (122, 136, 150): q = L.ell(x + 6, y, 2.2, 2.2); L.put(grow(q), 'void', S(2)); L.put(q, 'paper', S(4))
    for sd in (-1, 1): q = part(L, L.poly([(x + sd * 5, 84), (x + sd * w * .5, 90), (x + sd * w * .52, 103), (x + sd * w * .30, 101), (x + sd * 2, 118)]), m, v + 1); o = q & ~sh(q, 0, 3) & (L.yy < 100); L.put(o, 'white', S(5)); L.put(q & sh(o, 0, 3) & (BIG < .5), 'white', S(4))   # lapels, dust on them
    if belt: part(L, L.rect(x - w * .68, 128, w * 1.36, 7), m, v - 1); part(L, L.rect(x - 5, 126, 10, 11), 'metal', 4); L.put(L.rect(x - 2, 129, 4, 5), m, S(1))
    if scarf: q = part(L, shape(L, [(x + 3, 88), (x + 13, 92), (x + 12, 120), (x + 15, 146), (x + 4, 147), (x + 4, 118)]), 'pale', 3); step(L, q & (L.yy.astype(int) % 11 < 3), -1)
    L.put(k & (n > .35) & (L.yy < 150) & (BIG < .45), 'white', S(3)); L.put(L.line([(x - w * .7, 98), (x - w * 1.02, 74)], 1) & (L.m != MATS[m]), 'white', S(3))   # a cobweb
def _spot():   # where a pair of shoes has stood
    L = Layer(); k = L.m > 0
    for sd in (-1, 1): x = CX4[3] + sd * 13; k |= shape(L, [(x - 6, 174), (x + 6, 174), (x + 6, 182), (x + 6 + 2 * (sd > 0), 192), (x + 5 + sd, 201), (x + sd, 204), (x - 5 + sd, 201), (x - 6 - 2 * (sd < 0), 192), (x - 6, 182)])
    return k
def _rack():
    L = Layer(); n, n2, g, gv = blobs(L.m.shape, 51, 34, 3), blobs(L.m.shape, 52, 14, 2), tex(53), tex(54, 0); L.put(L.m == 0, 'metal', np.clip(.38 + .06 * n + .03 * gv, 0, 1)); j = n2 > .55; L.add(j, .07); L.add(j & ~sh(j, 0, -1), -.12)
    k = L.rect(-PAD, 148, 528, 20); L.put(k, 'wood2', np.clip(.38 + .06 * g, 0, 1)); L.rim(k, 0, -1, .18, -.2); L.put(L.rect(-PAD, 146, 528, 2) & (g > -.6), 'white', S(3))
    k = L.yy >= BASE; d = np.maximum(1, L.yy - 40); u = (L.xx - 240) / d * 3; p = np.floor(u).astype(int); f = blobs(L.m.shape, 55, 20, 3); L.put(k, 'white', np.clip(.36 + .05 * f + .02 * ((p * 7919) % 5 - 2) + .0012 * (L.yy - BASE), 0, 1)); L.add(k & (u - p < 3.9 / d), -.12); L.put(L.rect(-PAD, BASE, 528, 2), 'void', S(1))   # a floor grey with dust
    k = L.rect(20, 24, 440, 44); L.put(sh(k, 3, 6) & ~k, 'near', S(1)); part(L, k, 'wood', 3); L.add(k, .06 * g); L.rim(k, 0, -1, .2, -.2); L.put(L.rect(20, 23, 440, 2) & (g > -.5), 'white', S(5)); L.put(L.rect(24, 28, 432, 1) | L.rect(24, 63, 432, 1), 'wood', S(2))
    for x in CX4:   # a brass hook under each card
        q = L.ell(x, 74, 9, 7); L.put(sh(q, 2, 3), 'near', S(1)); part(L, q, 'glow', 2); tone(L, q & ~sh(q, -1, 1), 4); q = L.line(crv([(x, 74), (x, 88), (x + 5, 94), (x + 11, 90), (x + 12, 83)], False), 5); L.put(sh(q, 3, 3), 'near', S(1)); part(L, q, 'glow', 2); tone(L, q & ~sh(q, 1, 1), 4); q = L.ell(x + 12, 82, 3.4, 3.4); part(L, q, 'glow', 3); L.put(L.rect(x + 12, 80, 2, 1), 'glow', S(6)); L.put(L.rect(x - 1, 77, 1, 9), 'glow', S(5))
    _coat(L, 84, 25, 164, 'coat', 5, belt=1, seed=0); _coat(L, 184, 23, 154, 'plum', 3, seed=1); _coat(L, 284, 26, 165, 'jean', 3, scarf=1, seed=2)
    for x in CX4[:3]: L.put(L.line([(x, 80), (x, 87)], 3), 'glow', S(4)); L.add(L.ell(x, 173, 40, 5) & (L.yy >= BASE + 2), -.12)
    k = _spot(); L.put(k, 'wood', np.clip(.32 + .05 * g, 0, 1)); L.put(grow(k) & ~k, 'white', S(4)); L.add(k & ~sh(k, 0, 1), -.12); return L
def _cards(clean):
    L = Layer(); n, g = blobs(L.m.shape, 57, 9, 2), tex(58); f = 'PixelifySans.ttf'
    for x, tx in zip(CX4, NAMES):
        q = L.rect(x - 38, CARDY - 3, 76, 26); L.put(sh(q, 1, 2), 'near', S(1)); part(L, q, 'glow', 2); L.rim(q, 0, -1, .3, -.12); k = L.rect(x - 35, CARDY, 70, 20); L.put(k, 'paper', np.clip(.72 + .04 * n, 0, 1)); L.add(k & (L.yy < CARDY + 1.5), -.2)
        o = Layer(); o.text(round(x - ImageDraw.Draw(Image.new('L', (4, 4))).textlength(tx, fnt(16, font=f)) / 2), CARDY, tx, 'void', S(1), 16, False, f); q = (o.m > 0) & k; L.put(q, 'void', S(1))
        if not clean: L.put(k, 'white', np.clip(.42 + .06 * n + .03 * g, 0, 1)); L.add(q, -.10); L.put(k & (L.yy > CARDY + 17), 'white', S(4))
    return L
def _finger():   # wren.hand_point() with a longer sleeve, because here it goes all the way to the left
    L = wren.Layer(900, 480); wren._hand(L, (302, 142), 172, .9, 1, dict(t=[(8, 14, 11), (28, 26, 10), (48, 28, 8.4), (62, 20, 6.4)], i=[(48, 19, 8.8), (74, 20, 7.8), (94, 19, 7), (112, 16, 5.4)], m=[(50, 6, 8.8), (72, 4, 8.4), (76, 1, 7.6)], r=[(46, -8, 8.6), (67, -10, 8), (70, -12, 7.2)], p=[(38, -21, 8), (55, -24, 7.2), (58, -25, 6.4)]), [(338, 150, 25), (390, 170, 31), (500, 214, 40), (700, 300, 48), (880, 380, 52)], wren.CUFF, 86, 'it', 'i'); return L
def on_screen(m, a, e): return sh(m, a, e)[PAD:PAD + H, PAD:PAD + W]
def moon2(dx):   # moonlight through the barred window, lying across hooks and floor
    b = np.zeros((H, W), np.float32); u = XX - dx - YY * .5
    for a, c in ((250, 296), (304, 350)): b = np.maximum(b, np.clip(np.minimum(u - a, c - u) / 4, 0, 1))
    return b * (((YY + u * .04) % 56) >= 9)
def _shade(x):   # head, thin neck, narrow shoulders, and the rest of her down over the floor. 0..1, soft edge
    y = np.clip(YY - 74, 0, None); w = np.where(YY < 62, 0, np.where(YY < 78, 8, np.minimum(8 + 2.2 * y ** .9, 35 + .06 * y))); X_ = XX - x - (YY - 100) * .10
    return np.clip(np.maximum((w - np.abs(X_)) / 5, (1 - np.hypot(X_ / 21, (YY - 40) / 27)) * 5), 0, 1)
def rack(t, dx, tip=None, wiped=999, glow=0., shade=None):   # tip = fingertip on the screen, wiped = how far the dust is off the cards, shade = x of her long shadow on the wall
    b = moon2(dx); li = .62 + .24 * b + .10 * lamp(384, 110, 200) * glow
    if shade is not None: q = _shade(shade); b = b * (1 - .9 * q); li = li * (1 - .64 * q)
    c =  c = lay(_cards, True).copy(); d = lay(_cards, False); k = (c.xx >= wiped - dx) & (d.m > 0); c.m[k], c.s[k] = d.m[k], d.s[k]; img = compose([(lay(_rack), dx, 0, li), (c, dx, 0, li + .06)])
    if tip:
        f = lay(_finger); a, e = round(tip[0] - 201), round(tip[1] - 114); s_ = on_screen(f.m > 0, a - 5, e + 9); img[s_] = (img[s_] * .55).astype(np.uint8); img = np.where(on_screen(f.m > 0, a, e)[..., None], compose([(f, a, e, li + .28)]), img)
    img = shine(night(img, .7), b, .13); return motes(shine(img, glow * lamp(384, 188, 70, 1, 1.2, .7), .20) if glow else img, t, .2 + .7 * b, 60, 23)

# ================================================================ behind the board: two ends of a wire
def _behind():
    L = Layer(); g, n = tex(71), blobs(L.m.shape, 72, 30, 3); r = np.random.default_rng(6); y = -PAD
    for i, h in enumerate((44, 50, 46, 52, 48, 50, 46)):
        k = L.rect(-PAD, y, 528, h); L.put(k, 'wood', np.clip(.24 + .06 * g + .04 * n + .03 * r.normal(), 0, 1)); L.add(k & (L.yy < y + 1.5), .10); L.put(k & (L.yy > y + h - 3), 'void', S(0)); y += h
        for x in range(20 + 17 * (i % 3), 500, 62): q = L.ell(x, y - h * .5, 5, 5); L.put(grow(q), 'void', S(0)); L.put(q, 'metal', S(3)); L.rim(q, 1, -1, .25, -.1); L.put(L.ell(x, y - h * .5, 2, 2), 'glow', S(3))   # backs of the jacks
    for x in (70, 410): k = L.rect(x, -PAD, 22, 330); L.put(sh(k, 5, 3), 'void', S(1)); L.put(k, 'wood', np.clip(.30 + .05 * tex(73, 0), 0, 1)); L.rim(k, 1, 0, .15, -.15)
    for i, P in enumerate((((-30, 40), (60, 86), (150, 60), (240, 30), (330, -30)), ((-30, 150), (40, 176), (120, 150), (170, 190), (160, 300)), ((520, 60), (440, 110), (380, 70), (330, 90), (300, 60), (310, -30)), ((520, 190), (430, 170), (350, 200), (300, 180), (270, 300)), ((90, -30), (110, 40), (96, 110), (120, 200), (100, 300)), ((380, -30), (396, 60), (372, 130), (392, 220), (380, 300)))): cable(L, P, (3, 4, 3, 3, 2, 2)[i], 70 + i, 6)
    for a, b in (((92, 10), (132, 0)), ((92, 26), (150, 0)), ((410, 6), (370, 0))): L.put(L.line([a, b], 1), 'white', S(3))   # cobwebs
    return L
def _cloth(L, k, pale): part(L, k, 'paper' if pale else 'metal', 4 if pale else 2); tone(L, k & ~sh(k, 0, 2), 6 if pale else 4)
def _ends(pale):   # the wire as he finds it: cut clean through, two bright copper tufts
    L = Layer()
    for sd, dr in ((-1, 16), (1, 8)):
        k = lock(L, [(240 + sd * 270, 78), (240 + sd * 150, 94), (240 + sd * 70, 102 + dr * .4), (240 + sd * 34, 106 + dr)], 9, 1); _cloth(L, k, pale); step(L, k & ((L.xx + L.yy).astype(int) % 4 == 0), -1)
        x, y = 240 + sd * 35, 106 + dr; part(L, L.line([(x + sd * 3, y - 1), (x - sd * 2, y)], 8), 'void', 4)
        for a in (-8, -3, 2, 7): q = L.line([(x - sd * 2, y + a * .3), (x - sd * 15, y + a + 1)], 3); L.put(grow(q) & (L.m == 0), 'void', S(1)); L.put(q, 'wood', S(5))
        for a in (-8, -3, 2, 7): L.put(L.line([(x - sd * 2, y + a * .3), (x - sd * 15, y + a)], 1), 'wood', S(7)); L.put(L.rect(round(x - sd * 15), round(y + a), 2, 2), 'glow', S(6))
    return L
def _hw(k, pale, only=0):   # wren's hands with the wire; pale = the other wire; only = the hands without it
    L = lift(wren.hands_wire(k), 0, 0)
    if only:
        q = np.isin(L.m, [MATS[a] for a in ('skin', 'white', 'red', 'plum')]); f = grow(grow(q)); L.m[~(q | f & (L.m == MATS['void']) | (L.yy > 150))] = 0
    elif pale: q = L.m == MATS['metal']; L.m[q] = MATS['paper']; L.s[q] = np.clip(L.s[q] + .22, 0, 1)
    return L
def _done(pale):   # the finished joint, without the hands
    L = Layer()
    for sd in (-1, 1): _cloth(L, lock(L, [(240 + sd * 270, 78), (240 + sd * 150, 96), (240 + sd * 15, 104)], 8, 1), pale)
    for i in range(6): x = 226 + i * 5.5; q = part(L, L.line([(x - 2, 109), (x + 3, 99)], 4), 'wood', 6); tone(L, q & ~sh(q, 1, 0), 7); tone(L, q & (L.yy > 106), 4)
    return L
def bench(t, dx, parts, warmth=0., seed=0):
    li = .42 + .66 * lamp(240 + dx, 96, 250, 1, 1.25); hl = .46 + .60 * lamp(240 + dx, 96, 300); img = night(compose([(lay(_behind), dx - 14 * seed, -12 * seed, li)] + [(L, dx + a, e, hl) for L, a, e in parts]), .55 * (1 - warmth))
    img = shine(img, np.clip(1 - np.abs(YY - 6 * np.sin(t * .4) - XX * .25 - 4) / 13, 0, 1) * .5, .16)   # a thread of light through a gap in the boards
    if warmth: img = xn.warm(img, warmth * lamp(240 + dx, 104, 150))
    return motes(img, t, .15 + .5 * lamp(240, 90, 200), 50, 33, (200, 190, 170))

# ================================================================ long fingers round the door (c6_door)
EDGE = 300
def _jamb():   # frame and wall on the right, the night in the opening
    L = Layer(); gv, n = tex(45, 0), blobs(L.m.shape, 46, 30, 3); L.put(L.m == 0, 'metal', np.clip(.42 + .05 * n + .03 * gv, 0, 1)); L.put(L.rect(200, -PAD, 104, 330), 'fog2', np.clip(.40 + .0014 * L.yy, 0, 1), .50)
    for x, w_ in ((262, 8), (290, 5)): trunk(L, x, -PAD, 300, w_, 'fog3', x, .3, 1, 3, False)
    k = L.rect(EDGE + 2, -PAD, 44, 330); L.put(k, 'wood2', np.clip(.52 + .06 * gv, 0, 1)); L.rim(k, 1, 0, .2, -.22); L.put(L.rect(EDGE + 2, -PAD, 6, 330), 'wood2', S(2)); return L
def _leafnear():   # the door itself, its edge at EDGE
    L = Layer(); r = np.random.default_rng(47); gv, g, n = tex(48, 0), tex(49), blobs(L.m.shape, 50, 34, 3)
    for i in range(7): x = EDGE - 58 * (i + 1); k = L.rect(x, -PAD, 58, 330); L.put(k, 'roof', np.clip(.46 + .07 * gv + .04 * n + .05 * (r.random() - .5), 0, 1)); L.add(k & (L.xx < x + 1.5), .14); L.add(k & (L.xx > x + 55), -.24); L.put(k & (L.xx < x + 1) & (i < 6), 'fog1', S(4), .45)
    k = L.rect(-PAD, 6, EDGE + PAD - 3, 26); L.put(sh(k, 0, 5) & (L.xx < EDGE), 'near', S(2)); L.put(k, 'roof', np.clip(.52 + .07 * g, 0, 1)); L.rim(k, 0, -1, .18, -.24)
    for x in range(18, EDGE, 58): q = L.ell(x, 19, 2.6, 2.6); L.put(grow(q), 'void', S(1)); L.put(q, 'metal', S(5))
    L.put(L.rect(EDGE - 4, -PAD, 4, 330), 'roof', S(6)); L.put(L.rect(EDGE - 5, -PAD, 1, 330), 'near', S(1))
    k = shape(L, [(238, 142), (276, 142), (279, 172), (276, 214), (238, 214), (235, 172)]); L.put(sh(k, -3, 4), 'near', S(2)); part(L, k, 'metal', 3); L.rim(k, 1, -1, .22, -.2); L.put(L.ell(257, 204, 3, 4), 'void', S(0)); q = L.ell(257, 172, 16, 16); L.put(sh(q, -4, 5), 'near', S(1)); part(L, q, 'metal', 4); tone(L, q & ~L.ell(260, 169, 14, 14), 3); tone(L, L.ell(261, 167, 7, 6), 5); L.put(L.ell(263, 165, 3, 2), 'metal', S(7)); return L
def _bar(): L = Layer(480, 420); k = L.line([(268, 190), (360, 330)], 11); part(L, k, 'wood', 4); tone(L, k & ~sh(k, 0, 4), 5); tone(L, k & ~sh(k, 0, 1), 6); return L
FY4, FL = (52, 76, 99, 120), (88, 98, 92, 70)   # where the four fingers lie, how long
def _fing(i, k):   # finger i, step k: 1 the tip feels round the edge, 2 it stretches along the wood, lifted, 3 it lies down
    L = Layer(); y, n = FY4[i], FL[i]; x = EDGE; r = 9 - (i == 3) * 1.2
    P = {1: [(x + 14, y - 4, r), (x - 4, y - 8, r), (x - 17, y - 3, r - 1), (x - 21, y + 4, r - 2.4)], 2: [(x + 14, y - 4, r + .4), (x - n * .30, y - 15, r), (x - n * .66, y - 15, r - 1.2), (x - n * .88, y - 3, r - 3)], 3: [(x + 14, y - 3, r + .4), (x - n * .34, y - 5, r + .3), (x - n * .70, y + 1, r - 1.4), (x - n, y + 8, r - 3.6)]}[k]
    s_ = Layer(); tube(s_, [(a - 3, b + (5, 12, 5)[k - 1], q) for a, b, q in P], 'near', 1, 0, ink=False); L.put((s_.m > 0) & (L.xx < EDGE - 4), 'near', S(1)); m = tube(L, P, 'pale', 3, 1.5, (.35, -.9))
    for a, b, q in P[1:3]:   # skin folded over long joints
        for d in (-3, 0, 3): step(L, strand(L, [(a + d + 1, b - q * .7), (a + d - 1, b - q * .1), (a + d, b + q * .35)]) & m, -1)
        tone(L, L.ell(a + 7, b - q * .45, 5, 1.6) & m, 5)
    a, b, q = P[3]; e = L.ell(a, b - 1, 6.5, q * .62) & m; step(L, grow(e) & m & ~e, -1); L.put(e, 'white', S(4)); L.put(e & ~sh(e, 0, 1), 'white', S(6)); return ink(L)   # a neat, clean nail

# ================================================================ wet prints, from above (c11_clues)
def _planks():
    L = Layer(); g, n = tex(91), blobs(L.m.shape, 92, 34, 3); r = np.random.default_rng(8); y = -PAD
    while y < 300:
        h = int(r.integers(30, 38)); k = L.rect(-PAD, y, 528, h); L.put(k, 'wood2', np.clip(.46 + .06 * g + .05 * n + .05 * (r.random() - .5), 0, 1)); L.add(k & (L.yy < y + 1.5), .14); L.put(k & (L.yy > y + h - 2.5), 'near', S(1)); x = int(r.integers(40, 440)); L.put(L.rect(x, y, 2, h), 'near', S(1))
        for a in (x - 6, x + 6): L.put(L.ell(a, y + 7, 1.6, 1.6) | L.ell(a, y + h - 9, 1.6, 1.6), 'void', S(1))
        y += h
    return L
PRINTS = ((84, 74, 'shoe'), (212, 146, 'bare'), (352, 76, 'shoe'), (476, 150, 'bare'))
def _prints(): return np.logical_or.reduce([xn.foot(x, y, k, 1.75, 4, .9) for x, y, k in PRINTS])

# ================================================================ the shots
def him(p, x, *a): return lift(getattr(wren, p)(*a), x - 118, 201 - 363)
def c5_shut(t, T, c):
    u = t / T
    if u < SLAM + .05:   # he throws himself at the door
        a = 62 * (1 - min(1, u / SLAM) ** 1.7); hit = int(u >= SLAM); x = round(_pt(a)(.80, 90)[0] - 46); img = wall(t, 0, round(a / 6) * 6, 'lean', [(lay(him, 'phone_push', x, 'right', hit), 0, 0, .95)], jolt=hit); return _falls(img, t, SLAM * T, 5, 24, 200, 300, 40)
    b = JAM - SLAM - .05
    if u < JAM: return _falls(handle(t, (u - SLAM - .05) / b, drift(t, T, 2, -4)), t, T * (SLAM + .05 + .52 * b), 6, 14, 200, 330, 30)
    foot = [float(ease((u - a) / .05)) for a in (JAM + .06, JAM + .14)]; img = low(t, drift(u - JAM, 1 - JAM, 3, -3), foot, int(any(0 <= u - q < .02 for q in KNOCKS)))
    for i, q in enumerate(KNOCKS): img = _falls(img, t, q * T, 20 + i)
    return img
FAR = .27   # c5_away: the far sound, part of the time before the cut to the wall (c.on(97) - .55)
def c5_away(t, T, c):
    cut_ = c.on(97) - .55
    if t < cut_: u = t / cut_; return low(t, drift(t, T, -3, 3), (), 0, 1., ramp(u, .88, 1.), [_going(u, 1), _going(u, 0)])   # they wait; far off, to the right, something sounds (u = FAR); they turn to it, and go
    v = t - cut_; dx = drift(t, T, -4, 4); d = round(30 * (1 - ramp(v, .1, 1.1))); sit = d < 12; br = int(np.sin(t * 2.4) > .3)   # he slides down the wood and stays there
    p = (lay(him, 'phone_hide', 250, 'up' if v > T - cut_ - 1.4 else 'look', br * (d == 0)), 0, 0, .95) if sit else (lay(him, *(('phone_crouch', 250) if d < 24 else ('phone_stand', 250, 'ear'))), 0, 0, .95)
    img = wall(t, dx, 0, 'jam', [p], shade=330 - 330 * (v - (T - cut_ - 2.6)) / 2.6); x, y = 243 + dx, 166 if sit else 122; return xn.line_(img, [(x, y), (x - 6, 184), (x - 22, 199), (x - 60, 204), (x - 120, 214), (x - 260, 232)], (8, 12, 22), (74, 104, 128))
def c5_coat(t, T, c):
    u = t / T; x = -20.; dx = drift(t, T, 3, -3)
    for a, cx in zip((.03, .13, .23, .33), CX4): x += ((cx + 40) - x) * float(ease((u - a) / (.09 if cx < 384 else .11)))   # from name to name, a short stop at each
    out = ramp(u, .61, .71); return rack(t, dx, (x + dx + 150 * out, 47 + 1.4 * np.sin(x * .07) + 170 * out + 190 * (1 - ramp(u, 0, .05))) if out < 1 else None, x, ramp(u, .70, .84), -70 + 620 * (u - .36) / .32 if .36 < u < .68 else None)   # at CRANE he stops: her shadow goes over the coats, and over the empty hook. Then the hook alone
def _twist(t, a, b, pale, dx, seed, n):   # a = the hands come, b = they let go, n = held steps a second
    if t < a: return bench(t, dx, [(lay(_ends, pale), 0, round(.8 * np.sin(t * 1.7)))], seed=seed)
    if t < a + .35: return bench(t, dx, [(lay(_ends, pale), 0, 0), (lay(_hw, 0, pale, 1), 0, round(150 * (1 - ease((t - a) / .35))))], seed=seed)
    if t > b: q = float(ease((t - b) / .35)); return bench(t, dx, [(lay(_done, pale), 0, 0), (lay(_hw, 0, pale, 1), 0, round(16 + 130 * q))], .5 * q, seed)
    k = int((t - a - .35) * n); k = k if k < 4 else 3 + k % 2; return bench(t, dx, [(lay(_hw, k, pale), 0, k % 2)], seed=seed)
def c5_wire(t, T, c): return _twist(t, c.word(100, 4) - .35, T - .75, False, drift(t, T, 4, -4), 0, 4.)
def c5_join(t, T, c):
    b = T - .8; dx = drift(t, T, -4, 4); img = _twist(t, .35, b, True, dx, 1, 7.); k = 1 - (t - b) / .22
    if not 0 < k <= 1: return img
    x, y = 241 + dx, 104; img = bloom(img, x, y, 60, (170, 210, 255), .75 * k, 5); im = Image.fromarray(img); d = ImageDraw.Draw(im)   # a small spark
    for i, a in enumerate(np.random.default_rng(4).random(9) * 6.28): q = (1.3 - k) * (16 + 3 * (i % 4)); d.line([(x + q * .5 * np.cos(a), y + q * .5 * np.sin(a)), (x + q * np.cos(a), y + q * np.sin(a) + 3 * (1 - k))], fill=(255, 220, 140), width=1)
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(244, 252, 255)); return np.array(im)
def c6_door(t, T, c):
    u = t / T; dx = drift(t, T, 3, -3); sl = float(ease((u - .06) / .17)); op = round(26 * ramp(u, .20, .37) + 5 * ramp(u, .86, 1.)); L = [(lay(_jamb), dx, 0, .72), (lay(_leafnear), dx - op, 0, .74 + .10 * lamp(420, 130, 300))]
    if sl < 1: L.append((lay(_bar), dx + round(120 * sl), round(150 * sl), .66))   # the broom goes, without a sound
    for i in range(4):
        v = (u - .40 - .10 * i) / .09
        if v > 0: L.append((lay(_fing, i, 1 if v < .45 else 2 if v < 1 else 3), dx - op, 0, .86))
    img = compose(L); f = np.clip((XX - 60) / 420, 0, 1) * .55 + .12; f[(XX > EDGE + dx - op) & (XX < EDGE + dx + 3) & (img[..., 2] > img[..., 0] + 24)] = 0; return motes(xn.warm(night(img, .45), f), t, .2 + f, 50, 27, (226, 196, 150))
def _facing():   # her chair, turned to us, empty: buttoned leather, a worn seat
    import dialop as d_; L = xn._chair(d_.N0 + len(d_.YAW) - 1, 0, xn.ROOM['chair'][2], *xn.ROOM['chair'][:2]).copy(); k = (L.m > 0) & (L.yy < 192) & (L.yy > 88) & (np.abs(L.xx - 240) < 31); L.put(k, 'plum', np.clip(.44 - .0045 * np.abs(L.xx - 236) - .0008 * (L.yy - 90), 0, 1))
    for j, y in enumerate(range(98, 164, 11)):
        for x in range(214 + 6 * (j % 2), 268, 12): L.put(L.rect(x, y, 2, 2) & k, 'void', S(1)); L.add(L.line([(x, y), (x + 6, y + 11), (x + 12, y)], 1) & k, -.13); L.add(L.rect(x + 1, y + 3, 4, 2) & k, .10)
    q = part(L, shape(L, [(210, 168), (240, 164), (270, 168), (274, 180), (240, 184), (206, 180)]), 'plum', 4); tone(L, q & ~sh(q, 0, 3), 5); tone(L, L.ell(240, 173, 17, 4) & q, 3)
    for x in (205, 275): q = part(L, shape(L, [(x - 5, 146), (x + 5, 146), (x + 6, 192), (x - 6, 192)]), 'plum', 3); tone(L, q & ~sh(q, 0, 3), 5)
    return L
def c11_clues(t, T, c):
    a, b = c.word(105, 8) - .35, c.word(105, 17) - .15   # the hook from 'But' until 'wet'
    if t < a: dx = drift(t, a, 4, -4); return xn.room(t, .8, [(lay(_facing), dx, 0, .9)], None, dx=dx, lamps=.35)
    if t < b: return rack(t, drift(t - a, b - a, -3, 3), None, 999, 1.)
    dx = drift(t - b, T - b, 5, -5); s_ = np.clip(1 - np.abs(YY + XX * .5 - 250) / 40, 0, 1); img = night(compose([(lay(_planks), dx, 0, .80 + .36 * lamp(300, 60, 380))]), .75); return motes(shine(xn.wet_(img, sh(lay(_prints), dx, 0), t, 1.2), s_, .12), t, .3 + .5 * s_, 40, 41)
