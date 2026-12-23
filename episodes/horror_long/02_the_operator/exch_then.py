# The county telephone exchange 68 years ago: honey lamplight, brass, polished wood. Same floor plan as exch_now.py.
#   room(t, lamps, rain=0, parts=(), warm=1, stage=0)   the whole room. lamps = set of (row, col) or f(row, col) -> 0..1, 8 rows x 36 columns; parts = [(Layer, dx, dy, light)] drawn at the desk; rain 0..1 flood night; warm = how much lamplight
#   board_close(lamps, plugs)   layers of the board near by, 4 rows x 9 columns (names in NAMES, places jack(r, c)); plugs = {(r, c): pull 0..3}
#   hands(k)            Edith's two hands with plugs for board_close: 0 both away, 1 left one in, 2 both in, 3 right one at the next hole
#   RIVER, TOWN = the two lamps of the story in the room, RIVER_C, TOWN_C in the close view
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from functools import lru_cache
import engine.wpx as X
from engine.wpx import *
sys.path.append(os.path.join(D, '..', '01_the_passenger'))
_w = tall('wren'); S, crv, grow, shape, part, tone, step, lock, strand, ink = (getattr(_w, n) for n in 'S crv grow shape part tone step lock strand ink'.split())
for _k, _v in dict(   # four materials the Shorts do not have; added to the engine once
    brass='140d14 30201c 5a3a1e 8a5c22 ba842c e2b048 f8da80 fff8d0', mahog='0b0810 1d0f16 38181a 5a251d 843a22 b0582e d88c4c f6c684',
    wall='0c0e1a 1a1c2a 302b36 50423e 80623f a88650 ceae6e f0d9a0', bank='07120f 0c241b 123c2a 1c5c3c 30804e 5ca86a a0d28c e4f6c0').items():
    if _k not in MATS: MATS[_k] = len(X.RAMP); X.RAMP = np.vstack([X.RAMP, np.array([[[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in _v.split()]], np.uint8)])
def bloom(img, cx, cy, r, col=(255, 200, 110), a=.5, steps=5):   # the engine's bloom, worked out only where it falls
    y0, y1, x0, x1 = max(0, int(cy - r)), min(H, int(cy + r) + 2), max(0, int(cx - r)), min(W, int(cx + r) + 2)
    if y1 <= y0 or x1 <= x0: return img
    q = slice(y0, y1), slice(x0, x1); d = np.clip(1 - np.hypot(XX[q] - cx, YY[q] - cy) / r, 0, 1) ** 1.6; d = np.floor(d * steps + BAYER[q] * .9) / steps * a; o = img.copy()
    o[q] = np.clip(img[q] + (np.array(col) - img[q] * .4) * d[..., None], 0, 255).astype(np.uint8); return o
RIVER, TOWN = (0, 27), (4, 7)
LX = [73 + 120 * b + 8 * c for b in range(3) for c in range(12)]; LY = [60 + 11 * r for r in range(8)]
VX, VY = 240, 110; BX, BY0, BY1 = 184, 22, 206   # vanishing point; the back wall runs from x 56 to 424
def persp(x, y): q = abs(x - VX) / BX; return x, VY + (y - VY) * q   # a height y of the back wall, on a side wall at screen column x
def quad(L, x0, x1, y0, y1): return L.poly([persp(x0, y0), persp(x1, y0), persp(x1, y1), persp(x0, y1)])
def grid(lamps):   # any lamps description -> 8 x 36 numbers
    if isinstance(lamps, np.ndarray): return lamps
    if callable(lamps): return np.array([[float(lamps(r, c)) for c in range(36)] for r in range(8)])
    g = np.zeros((8, 36))
    for r, c in lamps: g[r, c] = 1
    return g
_R = np.random.default_rng(41); _PH, _SP, _DU = _R.random((8, 36)), _R.uniform(3.5, 8, (8, 36)), _R.uniform(.15, .75, (8, 36))
def busy(t, k=1.):   # a county talking: every lamp has its own slow rhythm
    p = (t / _SP + _PH) % 1; return ((p < _DU * k) * np.clip(np.minimum(p, _DU * k - p) * _SP * 6, .35, 1)).astype(float)

# ================================================================== the room
@lru_cache(None)
def shell():   # walls, floor, ceiling, door, window frames
    L = Layer(); x, y = L.xx, L.yy; q = np.maximum(np.abs(x - VX) / BX, 1); g = streaks(L.m.shape, 5, 6, 26)
    side = np.abs(x - VX) > BX; yb = VY + (y - VY) / q; u = np.where(side, (1 - 1 / q) * 330, x)   # yb = height on the wall, u = running place along it
    pat = (u % 14 < 1) * -.09 + (((u % 14) - 7) ** 2 + ((yb % 16) - 8) ** 2 < 5) * .07 + ((((u + 7) % 14) - 7) ** 2 + (((yb + 8) % 16) - 8) ** 2 < 2) * .05
    L.put(np.ones_like(side), 'wall', S(4) + pat - .09 * side)
    k = yb > 150; L.put(k, 'mahog', S(3) + (((u % 22) < 1) * -.12 + ((u % 22) >= 1) * ((u % 22) < 2) * .1) - .06 * side + .03 * g); L.put((yb > 147) & (yb <= 151), 'mahog', S(5) - .1 * side); L.put((yb > 150.5) & (yb <= 152), 'mahog', S(1))
    k = (yb > 199); L.put(k, 'mahog', S(4) - .08 * side); L.put((yb > 198) & (yb <= 199.5), 'mahog', S(5) - .1 * side)
    fl = (y >= VY + (BY1 - VY) * np.maximum(q, 1)); fq = (y - VY) / (BY1 - VY); fx = (x - VX) / np.maximum(fq, .5)   # floor boards run towards us
    b = np.floor(fx / 17); L.put(fl, 'mahog', S(3) + .035 * np.sin(b * 12.9) + .035 * streaks(L.m.shape, 9, 5, 20, axis=0)); L.put(fl & (np.abs(fx / 17 - b) < .055), 'mahog', S(1))
    rug = fl & (np.abs(fx) < 118) & (fq > 1.12); e = np.minimum(118 - np.abs(fx), (fq - 1.12) * 180); L.put(rug, 'plum', S(4) + .05 * streaks(L.m.shape, 3, 2, 5)); L.put(rug & (e > 5) & (e < 9), 'paper', S(4)); L.put(rug & (e > 13) & (e < 15), 'paper', S(3)); L.put(rug & (e <= 1.5), 'plum', S(1))
    k = rug & (e > 20) & (np.abs((fx + 120) % 40 - 20) + np.abs((fq - 1.12) * 180 % 26 - 13) < 8); L.put(k, 'plum', S(5))
    ce = y < VY + (BY0 - VY) * np.maximum(q, 1); L.put(ce, 'wall', S(3)); L.put(ce & ~sh(ce, 0, -4), 'wall', S(5)); L.put(ce & ~sh(ce, 0, -1), 'wall', S(1))
    L.put((np.abs(np.abs(x - VX) - BX) < .6) & ~fl, 'wall', S(1))
    # door on the left wall
    k = quad(L, 8, 47, 44, 203); L.put(k, 'mahog', S(5)); L.put(k & ~sh(k, 1, 0) | k & ~sh(k, -1, 0), 'mahog', S(2)); k = quad(L, 12, 44, 50, 206); L.put(k, 'mahog', S(3) + .04 * streaks(L.m.shape, 12, 6, 30, axis=0)); L.put(k & ~sh(k, 0, 1), 'mahog', S(1))
    k = quad(L, 17, 39, 58, 112); part(L, k, 'bank', 3); L.put(k & (((x + y).astype(int) % 11) < 3), 'bank', S(4)); L.put(L.line([persp(28, 58), persp(28, 112)], 1), 'mahog', S(4))   # its pane: ribbed glass
    k = quad(L, 17, 39, 124, 190); L.put(k, 'mahog', S(2)); L.put(k & ~sh(k, 1, 1), 'mahog', S(1)); L.put(k & ~sh(k, -1, -1), 'mahog', S(5)); hx, hy = persp(41, 128); part(L, L.ell(hx, hy, 2.2, 2.2), 'brass', 5); L.put(L.rect(round(hx) - 1, round(hy) - 1, 1, 1), 'brass', S(7))
    # coat on a hook beside the door, a calendar under the clock line
    for a, b in ((429, 447), (452, 478)):   # window frames; the glass is a layer of its own
        k = quad(L, a - 3, b + 3, 42, 140); L.put(k, 'mahog', S(4)); L.put(k & ~sh(k, 0, 1), 'mahog', S(6)); L.put(k & ~sh(k, 1, 0), 'mahog', S(6)); k = quad(L, a - 4, b + 4, 139, 144); L.put(k, 'mahog', S(5)); L.put(k & ~sh(k, 0, -1), 'mahog', S(1))
    return L
@lru_cache(None)
def panes():   # mask of the glass, and the curtains in front of it
    M = Layer(); 
    for a, b in ((429, 447), (452, 478)):
        k = quad(M, a, b, 46, 137); m = (a + b) / 2 + .5; k &= ~(np.abs(M.xx - m) < 1); k &= ~M.poly([persp(a, 84), persp(b, 84), persp(b, 86.5), persp(a, 86.5)]); M.put(k, 'sky', S(2))
    C = Layer()
    for a, b, s_ in ((425, 432, 1), (444, 454, 1), (474, 486, -1)):
        k = quad(C, a, b, 40, 146); part(C, k, 'bank', 3); step(C, k & (C.xx.astype(int) % 4 == 0), 1); step(C, k & (C.xx.astype(int) % 4 == 2), -1); k = quad(C, a - 1, b, 112, 116); C.put(k, 'brass', S(4))
    k = quad(C, 424, 484, 37, 40); part(C, k, 'brass', 4); return M, C
@lru_cache(None)
def cabinet():   # the switchboard: three bays of black panel in polished wood, brass between them
    L = Layer(); g = streaks(L.m.shape, 21, 8, 40); x, y = L.xx, L.yy
    part(L, L.rect(60, 44, 360, 134), 'mahog', 4); L.put(L.rect(60, 44, 360, 134), 'mahog', S(4) + .05 * g)
    k = L.poly([(55, 38), (425, 38), (421, 46), (59, 46)]); part(L, k, 'mahog', 5); L.put(k, 'mahog', S(5) + .05 * g); L.put(L.rect(55, 38, 370, 1), 'mahog', S(7)); L.put(L.rect(58, 42, 364, 1), 'mahog', S(3)); L.put(L.rect(60, 46, 360, 2), 'mahog', S(1)); L.put(L.rect(60, 48, 360, 1), 'brass', S(5))
    for b in range(3):
        x0 = 67 + 120 * b; part(L, L.rect(x0 - 1, 53, 101 - 1, 97), 'brass', 3); L.put(L.rect(x0 - 1, 53, 100, 1), 'brass', S(6)); L.put(L.rect(x0 - 1, 53, 1, 97), 'brass', S(5)); k = L.rect(x0, 54, 98, 95); L.put(k, 'mahog', S(1) + .05); L.put(L.rect(x0, 54, 98, 1), 'void', S(2))
        for r in range(8):
            for c in range(12):
                X_, Y_ = 73 + 120 * b + 8 * c, LY[r]; L.put(L.rect(X_, Y_, 2, 2), 'glow', S(1)); L.put(L.rect(X_, Y_, 1, 1), 'brass', S(3))      # a sleeping lamp
                L.put(L.rect(X_ - 1, Y_ + 4, 4, 4), 'brass', S(3)); L.put(L.rect(X_ - 1, Y_ + 4, 3, 1), 'brass', S(5)); L.put(L.rect(X_, Y_ + 5, 2, 2), 'void', S(2))
            if r % 2: L.put(L.rect(x0 + 3, LY[r] + 9, 92, 1), 'paper', S(4)); L.put(L.rect(x0 + 3, LY[r] + 9, 92, 1) & ((x * 7).astype(int) % 5 < 2), 'paper', S(2))
    for px in (60, 179, 299, 414):   # turned posts with brass caps
        w = 6 if px in (60, 414) else 4; L.put(L.rect(px, 50, w, 100), 'mahog', S(5)); L.put(L.rect(px, 50, 1, 100), 'mahog', S(6)); L.put(L.rect(px + w - 1, 50, 1, 100), 'mahog', S(2))
        for yy in (50, 98, 146): L.put(L.rect(px, yy, w, 3), 'brass', S(5)); L.put(L.rect(px, yy, w, 1), 'brass', S(7))
    k = L.poly([(60, 152), (420, 152), (424, 176), (56, 176)]); part(L, k, 'mahog', 5); L.put(k, 'mahog', np.clip(S(4) + .012 * (y - 152) + .05 * g, 0, 1)); L.put(L.rect(60, 152, 360, 1), 'mahog', S(7))   # sloped key shelf
    r_ = np.random.default_rng(3)
    for i in range(43):   # plugs asleep in their row, and the keys below them
        xx = 68 + 8 * i + (i // 14) * 3
        if xx > 410: break
        L.put(L.rect(xx - 1, 160, 4, 2), 'void', S(2)); L.put(L.rect(xx, 153, 2, 7), ('red', 'coat', 'coat', 'bank')[i % 4], S(4)); L.put(L.rect(xx, 153, 1, 7), ('red', 'coat', 'coat', 'bank')[i % 4], S(6)); L.put(L.rect(xx, 150, 2, 3), 'brass', S(6))
        L.put(L.rect(xx - 1, 167, 4, 4), 'brass', S(3)); L.put(L.rect(xx, 165 + (r_.random() < .3) * 3, 2, 4), 'coat', S(5)); L.put(L.rect(xx, 165, 1, 1), 'white', S(6))
    return L
@lru_cache(None)
def desk():   # desk edge and front, and what stands on it
    L = Layer(); g = streaks(L.m.shape, 33, 10, 50); x, y = L.xx, L.yy
    k = L.rect(52, 181, 376, 27); part(L, k, 'mahog', 3); L.put(k, 'mahog', S(3) + .04 * g)
    for i in range(6):
        if 2 <= i <= 3: continue
        k = L.rect(58 + 62 * i, 186, 54, 18); L.put(k, 'mahog', S(4) + .04 * g); L.put(k & ~sh(k, 1, 1), 'mahog', S(1)); L.put(k & ~sh(k, -1, -1), 'mahog', S(6)); L.put(L.rect(81 + 62 * i, 194, 8, 2), 'brass', S(6)); L.put(L.rect(81 + 62 * i, 196, 8, 1), 'brass', S(3))
    k = L.rect(180, 182, 118, 26); L.put(k, 'void', S(4)); L.put(k & (y < 186), 'void', S(2))   # knee hole
    k = L.rect(48, 176, 384, 6); part(L, k, 'mahog', 5); L.put(k, 'mahog', S(5) + .05 * g); L.put(L.rect(48, 176, 384, 1), 'mahog', S(7)); L.put(L.rect(48, 181, 384, 1), 'mahog', S(2))
    # logbook with pencil, cup and saucer, small vase with three asters
    k = L.poly([(140, 175), (143, 171), (178, 171), (181, 175)]); part(L, k, 'paper', 6); L.put(L.rect(160, 171, 1, 5), 'paper', S(3)); [L.put(L.rect(146 + 18 * (i // 2), 172 + 2 * (i % 2), 11, 1), 'paper', S(3)) for i in range(4)]; L.put(L.rect(140, 175, 41, 1), 'red', S(4)); L.put(L.line([(172, 170), (183, 173)], 1), 'glow', S(4))
    k = L.ell(306, 176, 8, 1.6); part(L, k, 'white', 6); k = L.poly([(300, 167), (312, 167), (311, 173), (308, 175), (304, 175), (301, 173)]); part(L, k, 'white', 6); step(L, k & (x > 307), -1); L.put(L.rect(300, 167, 12, 1), 'wood', S(4)); L.put(L.rect(312, 168, 2, 1) | L.rect(313, 169, 1, 2) | L.rect(312, 171, 1, 1), 'white', S(5)); L.put(L.rect(301, 170, 10, 1), 'jean', S(5))
    part(L, L.poly([(357, 166), (362, 166), (364, 171), (362, 176), (357, 176), (355, 171)]), 'jean', 5); L.put(L.rect(357, 168, 1, 5), 'jean', S(7))
    for a, b, m in ((354, 157, 'plum'), (360, 153, 'white'), (366, 158, 'plum')): L.put(L.line([(360, 166), (a, b)], 1), 'leaf', S(5)); k = L.ell(a, b, 3, 2.6); part(L, k, m, 6); step(L, k & (y > b), -1); L.put(L.rect(a, b, 1, 1), 'glow', S(5))
    return L
@lru_cache(None)
def fittings():   # clock, two hanging lamps, the desk lamp with its green glass
    L = Layer(); x, y = L.xx, L.yy
    k = L.ell(240, 22, 14, 14); part(L, k, 'mahog', 5); L.rim(k, -1, -1, .2, -.2); part(L, L.ell(240, 22, 11, 11), 'brass', 5); k = L.ell(240, 22, 10, 10); L.put(k, 'paper', S(7)); step(L, k & (x + y > 270), -1)
    for a in range(12): L.put(L.rect(round(240 + 8.2 * np.sin(a * np.pi / 6)), round(22 - 8.2 * np.cos(a * np.pi / 6)), 1, 1), 'void', S(2))
    for cx in (124, 356):
        L.put(L.rect(cx, -PAD, 1, PAD + 8), 'void', S(4)); part(L, L.rect(cx - 2, 7, 5, 4), 'brass', 5); k = L.poly([(cx - 4, 10), (cx + 5, 10), (cx + 13, 19), (cx + 17, 24), (cx - 16, 24), (cx - 12, 19)]); part(L, k, 'bank', 4); step(L, k & (x < cx - 3), 1); step(L, k & (x > cx + 7), -1); L.put(k & L.line([(cx - 5, 12), (cx - 11, 21)], 1), 'bank', S(7)); L.put(L.rect(cx - 16, 24, 33, 1), 'brass', S(5))
    part(L, L.ell(98, 175, 9, 2.4), 'brass', 4); L.put(L.rect(91, 174, 12, 1), 'brass', S(7)); part(L, L.rect(97, 158, 2, 16), 'brass', 5); k = L.poly([(84, 158), (87, 151), (109, 151), (112, 158)]); part(L, k, 'bank', 4); L.put(k & (y < 153), 'bank', S(6)); L.put(L.rect(89, 152, 7, 1), 'bank', S(7)); L.put(L.rect(110, 158, 1, 6), 'brass', S(6)); L.put(L.rect(110, 164, 1, 2), 'brass', S(7)); return L
@lru_cache(None)
def bulbs():   # only what glows when the lamps burn
    L = Layer()
    for cx in (124, 356): L.put(L.ell(cx + .5, 25, 7, 3.4) & (L.yy > 24), 'glow', S(6), S(6)); L.put(L.ell(cx + .5, 25, 4, 2.2) & (L.yy > 24), 'glow', S(7), S(7))
    L.put(L.rect(85, 158, 27, 1), 'glow', S(6), S(6)); k = L.poly([(86, 157), (88, 153), (108, 153), (110, 157)]); L.put(k, 'bank', S(5), S(5) + .04 * (L.yy - 155)); return L
@lru_cache(None)
def fields():   # light maps: hanging lamps, desk lamp, window
    f = np.zeros((H, W), np.float32)
    for cx in (124.5, 356.5):
        dy = np.maximum(YY - 24, 0); cone = np.clip(1.25 - np.abs(XX - cx) / (24 + dy * 1.15), 0, 1) * (YY > 24); f = np.maximum(f, cone * np.clip(1.12 - dy / 330, 0, 1)); f = np.maximum(f, .55 * lamp(cx, 22, 60))
    d = np.maximum(lamp(98, 164, 90, 1.1, 1.25, .9), 0); return f, d, np.clip(1.1 - np.hypot((XX - 470) / 190, (YY - 100) / 150), 0, 1), np.clip(1 - np.abs(XX - 240) / 330, 0, 1)
@lru_cache(None)
def skirt(bare=False):   # what shows of her below the seat when she sits forward: two neat strap shoes; after that night one shoe and one bare foot, and nobody says so
    L = Layer()
    for x in (262, 273):
        b = bare and x == 262; part(L, L.poly([(x - 4, 231), (x + 2, 231), (x + 4, 234), (x + 8, 236), (x + 8, 238), (x - 6, 238)]), 'skin' if b else 'coat', 3 if b else 4)
        if not b: L.put(L.rect(x - 3, 233, 5, 1), 'coat', S(6)); L.put(L.rect(x + 1, 233, 1, 1), 'brass', S(6))
        else: L.put(L.rect(x + 4, 236, 4, 1), 'skin', S(5))
    k = L.poly([(236, 200), (277, 198), (282, 206), (281, 228), (278, 233), (268, 231), (260, 234), (250, 232), (236, 233)]); part(L, k, 'white', 3); step(L, k & (L.xx > 274), 1)
    for a, b in ((256, 252), (265, 264), (273, 275)): q = k & L.line([(a, 206), (b, 232)], 1); step(L, q, -1); step(L, k & sh(q, 1, 0), 1)
    return L
def at_desk(stage=0, lean=1., turn=2, cables=0, bare=False):   # Edith in her tall chair (the one of exch_now), seen from behind. lean 1 = she sits forward and works, 0 = the chair hides her
    import edith, exch_now; d = round(8 + 26 * lean); return ([(*moved(skirt(bare), d, 0), 1)] if lean > 0 else []) + [(*moved(edith.seated(stage), d if lean > 0 else 0, 0), 1), (exch_now.chair(turn, cables), round(-10 * lean), 0, 1)]
CORDS = [((2, 14), 178, 'red'), ((5, 10), 132, 'bank'), ((3, 4), 116, 'red'), ((6, 26), 330, 'bank'), ((1, 31), 354, 'red'), ((4, 34), 378, 'coat'), ((5, 22), 306, 'red'), ((6, 2), 92, 'coat')]
@lru_cache(None)
def cord_masks():
    L = Layer(); o = []
    for (r, c), x0, m in CORDS:
        x1, y1 = LX[c] + .5, LY[r] + 6; k = L.line(crv([(x1, y1 + 1), (x1 + (x0 - x1) * .12, y1 + 24), (x1 + (x0 - x1) * .55, 158), (x0, 163)], False, 12), 1); o.append((k[PAD:-PAD, PAD:-PAD], (r, c), m, x1, y1))
    return o
_L = {}
def lit(g):   # lamps that burn and the cords plugged in under them, as one layer
    L = _L.setdefault('lit', Layer()); L.m[:] = 0; L.e[:] = 0
    for k, (r, c), m, x1, y1 in cord_masks():
        if g[r, c] > .3:
            kk = np.pad(k, PAD); L.put(sh(kk, 1, 1), 'void', S(2)); L.put(kk, m, S(5)); L.put(L.rect(x1 - 1, y1 - 2, 3, 5), m, S(5)); L.put(L.rect(x1 - 1, y1 - 2, 1, 5), m, S(7))
    for r, c in zip(*np.where(g > .05)):
        x, y, v = LX[c] + PAD, LY[r] + PAD, g[r, c]; L.m[y:y + 2, x:x + 2] = MATS['glow']; L.s[y:y + 2, x:x + 2] = L.e[y:y + 2, x:x + 2] = .3 + .6 * v
        if v > .6: 
            for a, b in ((-1, 0), (-1, 1), (2, 0), (2, 1), (0, -1), (1, -1), (0, 2), (1, 2)): L.m[y + b, x + a] = MATS['glow']; L.s[y + b, x + a] = L.e[y + b, x + a] = .40 if (r, c) == RIVER else .3
    return L
def glass(t, rain, sky=.18):   # night behind the two windows, with water running down
    M = panes()[0]; L = _L.setdefault('glass', Layer()); L.m[:] = M.m; q = slice(None), slice(420 + PAD, None); x, y = L.xx[q], L.yy[q]; v_ = np.full(x.shape, sky, np.float32)   # they are far right in the picture
    if rain > 0: v = (np.sin(x * 12.9 + 4) * 43758.5) % 1; v_ += rain * (.16 * (((y - t * (150 + 60 * v) + v * 300) % 46) < 9) + .10 * (((y * .5 - t * (9 + 14 * v) + v * 90) % 31) < 3) + .05)
    L.s[q] = v_; L.e[q] = v_ * (L.m[q] > 0); return L
def hands_clock(L, h=3, m=13.):
    for a, ln in ((h % 12 + m / 60) / 12, 5), (m / 60, 8): L.put(L.line([(240, 22), (240 + ln * np.sin(a * 2 * np.pi), 22 - ln * np.cos(a * 2 * np.pi))], 1), 'void', S(2))
def steam(img, t, x, y, a=.35, h=26):   # one thin curl, hard steps
    for i in range(h):
        p = (i / h); xx = round(x + 2.4 * np.sin(i * .32 - t * 1.7) * p ** .6 + 1.5 * np.sin(i * .11 + t * .6)); yy = y - i
        if 0 <= yy < H and BAYER[yy % 4, xx % 4] < 1.1 * (1 - p): img[yy, xx:xx + 1 + (i % 9 < 5)] = np.clip(img[yy, xx:xx + 1 + (i % 9 < 5)] * (1 - a) + np.array([255, 240, 214]) * a, 0, 255)
    return img
def dust(img, t, n=14, seed=5, col=(255, 214, 140)):
    r = np.random.default_rng(seed)
    for _ in range(n):
        a, b, p, v = r.uniform(70, 410), r.uniform(0, 150), r.uniform(0, 6.3), r.uniform(1.5, 4); y, x = int(30 + (b + v * t) % 150), int(a + 8 * np.sin(t * .3 + p)); img[y, x] = np.clip(img[y, x] * .55 + np.array(col) * .3 * (1 + .6 * np.sin(t * .8 + p)), 0, 255)
    return img
def lights(t, warm=1., rain=0., glow=0., amb=.44):
    p, d, w_, c = fields(); return amb * (.66 + .5 * warm) + warm * (.62 * p + .55 * d) + w_ * (.10 + .10 * rain) + glow * .16 * np.clip(1 - np.hypot((XX - 240) / 230, (YY - 100) / 90), 0, 1)
def room(t, lamps, rain=0, parts=(), warm=1., clock=(3, 13.), extra=(), sky=.18):
    g = grid(lamps); li = lights(t, warm, rain, g.mean() * 2.4); F = fittings()
    ck = _L.setdefault('ck', Layer()); ck.m[:] = 0; hands_clock(ck, *clock)
    P = [(shell(), 0, 0, li), (glass(t, rain, sky), 0, 0, 1), (panes()[1], 0, 0, li), (cabinet(), 0, 0, li), (lit(g), 0, 0, li), (F, 0, 0, li + .1), (ck, 0, 0, 1)]
    if warm > .15: P.append((bulbs(), 0, 0, 1))
    P += [(desk(), 0, 0, li), *extra, *[(a, b, c, li + .13 if d == 1 else li * d) for a, b, c, d in parts]]
    img = X.compose(P, .7)
    if warm > .15:
        for x in (124, 356): img = bloom(img, x, 26, 44, (255, 206, 120), .34 * warm, 4)
        img = bloom(img, 98, 160, 34, (255, 214, 120), .3 * warm, 4)
    if g[RIVER] > .4: img = bloom(img, LX[RIVER[1]] + 1, LY[RIVER[0]] + 1, 13, (255, 170, 60), .6 * g[RIVER], 3)
    return img

# ================================================================== the board near by
NAMES = ['MILL|LANE', 'DR|HOBBS', 'BAKERY', 'CHAPEL', 'WEIR|FARM', 'POST|OFFICE', 'MRS|OAKES', 'FERRY', 'SCHOOL',
         'HILL|FARM', 'OLD|FORGE', 'MR|HALE', 'DAIRY', 'TOWN|LINE', 'RIVER RD|BOX', 'INN', 'CELLAR|ROW', 'SAW|MILL',
         'NURSE|PRICE', 'BRIDGE|FARM', 'GROCER', 'STATION', 'FIRE|BELL', 'MISS|LARK', 'QUARRY', 'VET', 'LOW|FIELD',
         'LOCK|HOUSE', 'HIGH|STREET', 'MANOR', 'TAILOR', 'WATER|LANE', 'ELM|FARM', 'DEPOT', 'BANK', 'NORTH|ROAD']
RIVER_C, TOWN_C = (1, 5), (1, 4)
jack = lambda r, c: (24 + 54 * c, 35 + 56 * r)   # middle of the hole; its lamp sits 17 above it
def tw(t, f): return round(ImageDraw.Draw(Image.new('L', (4, 4))).textlength(t, f))
def socket(L, x, y, z, name, size=8, plate=None, off=0):   # lamp glass (asleep), brass ring, paper label: drawn for size z
    x, y = round(x), round(y); ly = round(y - 17 * z); a = 4.6 * z
    part(L, L.ell(x, ly, a + 1.6 * z, a + 1.6 * z), 'brass', 4); k = L.ell(x, ly, a + 1.6 * z, a + 1.6 * z); L.rim(k, -1, -1, .3, -.2); k = L.ell(x, ly, a, a); part(L, k, 'glow', 1); step(L, k & (L.xx + L.yy > x + ly + 2 * z), 1); L.put(L.ell(x - a * .35, ly - a * .4, max(1, a * .25), max(1, a * .2)), 'white', S(5))
    k = L.ell(x, y, 7.4 * z, 7.4 * z); part(L, k, 'brass', 4); v = (x - L.xx + y - L.yy) / (7.4 * z); L.put(k, 'brass', S(np.clip(np.round(4 + 1.9 * v), 2, 7))); q = L.ell(x, y, 5.4 * z, 5.4 * z); L.put(q, 'brass', S(np.clip(np.round(4 - 1.6 * v), 2, 6))); q = L.ell(x, y, 3.7 * z, 3.7 * z); part(L, q, 'void', 1)
    ws = name.split('|'); f = fnt(size); w = plate or max(tw(q, f) for q in ws) + 5 * z ** .5; w = max(w, 28 * z); lh = 7 if size == 8 else 13; h = lh * len(ws) + (3 if size == 8 else 5); x += off; x0, y0 = round(x - w / 2), round(y + 10 * z)
    k = L.rect(x0, y0, round(w), h); part(L, k, 'paper', 6); L.put(L.rect(x0, y0, round(w), 1), 'paper', S(7)); L.put(L.rect(x0, y0 + h - 1, round(w), 1), 'paper', S(4)); [L.put(L.rect(a_, y0 + h // 2, 1, 1), 'brass', S(3)) for a_ in (x0 + 1, x0 + round(w) - 2)]
    for i, q in enumerate(ws): L.text(round(x - tw(q, f) / 2 + .5), y0 + i * lh - (1 if size == 8 else 2), q, 'void', S(2), size)
def field(L, seed, n=3):   # black panel: long soft polish marks, no noise
    g = streaks(L.m.shape, seed, 30, 120, keep=.8); L.put(np.ones_like(L.m, bool), 'mahog', S(n - 1) + .02 + .05 * g)
@lru_cache(None)
def _close():
    L = Layer(); field(L, 8)
    for r in range(-1, 5):
        y = jack(r, 0)[1] - 27.5; L.put(L.rect(-PAD, round(y), W + 2 * PAD, 1), 'void', S(2)); L.put(L.rect(-PAD, round(y) + 1, W + 2 * PAD, 1), 'mahog', S(5))
    for r in range(4):
        for c in range(9): socket(L, *jack(r, c), 1, NAMES[r * 9 + c])
    return L
def glowlamp(L, x, y, z, v):   # a burning lamp over its glass, v 0..1
    if v <= .04: return
    a = 4.6 * z; n = np.clip(1 + 6 * v, 1, 7); 
    for q, d in ((1., -2), (.8, -1), (.55, 0)): k = L.ell(x, y, a * q, a * q); w_ = S(np.clip(n + d, 1, 7)); L.put(k, 'glow', w_, w_)
def lamp_layer(g, z=1., pos=None, key='lc'):   # g = {(r, c): v}
    L = _L.setdefault(key, Layer()); L.m[:] = 0; L.e[:] = 0
    for q, v in g.items(): x, y = (pos or jack)(*q); glowlamp(L, x, round(y - 17 * z), z, v)
    return L
def way(jx, jy, z, sd, ang=33):   # (u, v) -> screen: u along the plug from the hole towards us, v = across it, up and outwards; ang = how steeply the arm comes up
    a, b = np.cos(np.radians(ang)), np.sin(np.radians(ang)); return lambda u, v=0: (jx + sd * z * (u * a + v * b), jy + z * (u * b - v * a))
def tb(L, pts, mat, n, amp=1.6, light=(-.62, -.78), ink_=True):   # smooth limb, worked out only where it is
    c = np.array(crv(pts, False, 24), np.float32); m = c[:, 2].max() + 3; h, w = L.m.shape; k = np.zeros((h, w), bool)
    y0, y1 = [int(np.clip(v + PAD, 0, h)) for v in (c[:, 1].min() - m, c[:, 1].max() + m)]; x0, x1 = [int(np.clip(v + PAD, 0, w)) for v in (c[:, 0].min() - m, c[:, 0].max() + m)]
    if y1 <= y0 or x1 <= x0: return k
    q = slice(y0, y1), slice(x0, x1); ox = (L.xx[q][..., None] - c[:, 0]) / c[:, 2]; oy = (L.yy[q][..., None] - c[:, 1]) / c[:, 2]; d = ox * ox + oy * oy; i = d.argmin(-1)[..., None]
    g = lambda a: np.take_along_axis(a, i, -1)[..., 0]; k[q] = g(d) <= 1; v = np.zeros((h, w), np.float32); v[q] = g(ox) * light[0] + g(oy) * light[1]
    if ink_: L.put(grow(k) & ~k, 'void', S(2))
    L.put(k, mat, S(np.clip(np.round(n + amp * v), 1, 7))); return k
def plug(L, P, z, mat='red', cord=((90, -4), (118, -34), (140, -80), (150, -150), (166, -270)), tip=True):   # P = way(...) of its own hole; the brass tip is what shows when it is pulled out
    if cord: k = tb(L, [(*P(66), 2.2 * z), *[(*P(*q), 1.9 * z) for q in cord]], 'coat', 4, 2)
    if tip: tb(L, [(*P(-24), 1.6 * z), (*P(-20), 2.6 * z), (*P(-15), 2. * z), (*P(-10), 3. * z), (*P(4), 3. * z)], 'brass', 5, 2)
    tb(L, [(*P(1), 5 * z), (*P(12), 5 * z)], 'brass', 5, 2); tb(L, [(*P(12), 7.4 * z), (*P(44), 7.8 * z), (*P(62), 7 * z)], mat, 4, 1.8)
    for u in (15, 18): a, b = P(u, 7), P(u, -7); L.add(L.line([a, b], 1), -.14)
def fist(L, P, z, sd, press=0, open_=0):   # a slim hand holding the plug like a key: thumb on the near side, two fingers over it, two curled away. press 0..2 = the fingertips close
    F = lambda *q: [(*P(a, b), r * z) for a, b, r in q]; sk = 'skin'; p = press * .8; o = open_
    tb(L, F((160, 9, 11.5), (146, 9, 11.8), (126, 13, 15)), sk, 5.4, 1.5)                                            # wrist
    tb(L, F((108, 38, 6.2), (88, 43, 6), (74, 36, 5.4), (75, 28, 4.8)), sk, 5, 1.6)                                  # little finger
    tb(L, F((102, 32, 7), (74, 39, 6.3), (57, 32, 5.8), (59, 23, 5)), sk, 5.2, 1.6)                                  # ring finger
    tb(L, F((97, 24, 7.4), (66, 30 + o, 6.6), (44, 22 + o - p, 6), (33, 13 + o - p, 4.8)), sk, 5.4, 1.7)              # middle finger
    tb(L, F((94, 15, 7.6), (64, 20 + o, 6.8), (41, 13 + o - p, 6.2), (28, 5 + o - p, 4.8)), sk, 5.6, 1.7)             # forefinger
    tb(L, F((136, 0, 10), (110, -12, 9.4), (82, -17 - o, 7.4), (58, -12 - o + p, 7), (41, -5 - o + p, 5.4)), sk, 5.4, 1.7)          # thumb
    k = shape(L, [P(154, 0), P(138, -3), P(120, -2), P(104, 1), P(93, 9), P(91, 17), P(95, 26), P(101, 34), P(109, 40), P(124, 36), P(152, 20)])
    v = ((P(116, 16)[0] - L.xx) * .62 * 1 + (P(116, 16)[1] - L.yy) * .78) / (27 * z); L.put(k, sk, S(np.clip(np.round(5.3 + 1.3 * v), 3, 6)))   # back of the hand, over the roots of the fingers
    sil = grow(k) & ~k & (L.m != MATS[sk]) & (L.m != MATS['white']); L.put(sil, 'void', S(2)); k0 = k
    for a, b in ((95, 17), (99, 26), (105, 33)): q = L.ell(*P(a, b), 4 * z, 3.2 * z) & k0; step(L, q, 1); step(L, q & ~sh(q, -1, -1), -1)      # knuckles
    for a, b in ((104, 17), (107, 25), (112, 31)): step(L, L.line([P(a, b), P(a + 26, b - 4 - (b - 17) * .4)], 1) & k0, -1)      # sinews
    q = L.line(crv([P(130, -1), P(114, 2), P(102, 0)], False), 1) & k0; step(L, q, -2)                               # fold at the root of the thumb
    for a, b in ((66, 24 + o), (63, 18 + o)): step(L, L.line([P(a, b), P(a - 2, b - 4)], 1) & (L.m == MATS[sk]), -1)     # creases of the forefinger
    for a, b in ((82, -13 - o), (79, -13 - o)): step(L, L.line([P(a, b), P(a + 1, b - 5)], 1) & (L.m == MATS[sk]), -1)
    tb(L, F((430, 70, 42), (262, 40, 27), (210, 24, 21), (172, 12, 16.5)), 'white', 4, 1.3)                                         # grey sleeve
    for a in (196, 218, 240): step(L, strand(L, [P(a, 4), P(a + 5, 16), P(a + 14, 24)]) & (L.m == MATS['white']), -1)
    k = L.poly([P(169, -7), P(158, -5), P(155, 9), P(157, 24), P(166, 29), P(170, 12)]); part(L, k, 'white', 6); step(L, k & (L.yy > P(162, 6)[1]), -1); step(L, k & ~sh(k, sd * -2, 0), -1); L.put(L.ell(*P(164, 2), 1.4 * z, 1.4 * z), 'brass', S(6))      # white cuff
    nail(L, P, z, 32, 9 + o - p, -28)
    nail(L, P, z, 47, -9 - o + p, 24)
def nail(L, P, z, u, v, turn):   # short, clean nail
    c, s_ = np.cos(np.radians(turn)), np.sin(np.radians(turn)); T = lambda a, b: P(u + a * c - b * s_, v + a * s_ + b * c); k = shape(L, [T(-5, 0), T(-4, 2.8), T(2, 3), T(5, 1.6), T(5, -1.6), T(2, -3), T(-4, -2.8)]); L.put(grow(k) & ~k, 'skin', S(4)); L.put(k, 'skin', S(7)); L.put(k & (L.xx + L.yy > sum(T(1, 0))), 'skin', S(6)); L.put(L.rect(round(T(-3, 0)[0]), round(T(-3, 0)[1]), 1, 1), 'white', S(7))
@lru_cache(None)
def held(jx, jy, z, sd, pull=0, hand=True, mat='red', press=0, plug_=True, open_=0, cord=None, ang=33):   # a plug (and the hand on it), pull = how far it is out of the hole, in units of z; what is still inside the hole is not drawn
    L = Layer(); P0 = way(jx, jy, z, sd, ang); P = lambda u, v=0: P0(u + pull, v)
    if plug_:
        if ang != 33: a, b = np.cos(np.radians(ang)), np.sin(np.radians(ang)); cord = ((90, -4), (114, -7), *[(u * a + v * b, u * b - v * a) for u, v in ((100 * a - 4, 100 * b + 60), (100 * a - 12, 100 * b + 140), (100 * a - 20, 100 * b + 400))])   # it hangs straight down
        plug(L, P, z, mat, cord or ((90, -4), (118, -34), (140, -80), (150, -150), (166, -270)), pull > 0)
        inside = ((L.xx - jx) * sd * np.cos(np.radians(ang)) + (L.yy - jy) * np.sin(np.radians(ang)) < 0) & (np.hypot(L.xx - jx, L.yy - jy) < 40 * z)
        if pull < 28: L.m[inside] = 0; L.s[inside] = 0
    if hand: fist(L, P, z, sd, press, open_)
    return L
def moved(L, dx, dy):   # further than the engine's margin allows
    dx, dy = int(round(dx)), int(round(dy))
    if abs(dx) <= PAD and abs(dy) <= PAD: return (L, dx, dy)
    o = Layer.__new__(Layer); o.m, o.s, o.e = sh(L.m, dx, dy), sh(L.s, dx, dy), sh(L.e, dx, dy); return (o, 0, 0)
def board_close(lamps, plugs=(), pulls=None):   # -> parts for compose(): the board, plugs in their holes, lamps. lamps = {(r, c): 0..1} or a set
    g = lamps if isinstance(lamps, dict) else {q: 1. for q in lamps}
    return [(_close(), 0, 0, 1), *[(held(*jack(*q), .8, 1 if q[1] > 3 else -1, 0, False, ('red', 'coat', 'bank')[(q[0] + q[1]) % 3]), 0, 0, 1) for q in plugs], (lamp_layer(g), 0, 0, 1)]
def hands(k):   # her two hands for board_close: 0 both on their way, 1 the left one in, 2 both in, 3 the right one at the next hole
    a, b = jack(1, 1), jack(0, 6) if k == 3 else jack(1, 6); return merge(held(*a, .8, -1, 26 if k == 0 else 0), held(*b, .8, 1, 26 if k in (0, 1) else 0))
def relight(parts, li): return [(L, a, b, li if d == 1 else d) for L, a, b, d in parts]
def halo(img, x, y, v, r=30, a=.55): return bloom(img, x, y, r, (255, 176, 70), a * v, 5) if v > .05 else img
def tint(img, col, k): return img if k <= 0 else np.clip(img * (1 + (np.array(col) - 1) * k), 0, 255).astype(np.uint8)
def wet(t, seed=2):   # light through a window with water running down it: slow crooked bands
    w_ = np.sin(XX * .055 + 1.4 * np.sin(YY * .03 - t * .9) + seed) + .7 * np.sin(XX * .13 - .9 * np.sin(YY * .05 - t * 1.4) + seed * 2); return np.clip(.035 * w_, -.04, .055).astype(np.float32)
LOW = np.clip(1.25 - np.maximum(YY - 176, 0) / 60, .5, 1).astype(np.float32)   # the lowest row stays quiet under the subtitles
COLD = (.72, .94, 1.22)

# ================================================================== the shots
def c6_plugs(t, T, c):   # two hands, a plug in each; every plug that goes in lights a lamp
    f = t / T; A, B, C2, D2 = jack(1, 1), jack(1, 6), jack(1, 2), jack(0, 5); z = .8
    def go(j, sd, t0, t1, t2, hold=.6, mat='red'):   # come up from below, in at t1, let go and leave at t1 + hold; -> parts, lamp
        if f < t0: return [], 0
        u = ease((f - t0) / (t1 - t0 - .03)); k = (f - t1) * T; s_ = held(*j, z, sd, 26, True, mat)
        if f < t1 - .03: return [moved(s_, sd * 110 * (1 - u), 150 * (1 - u))], 0
        if k < 0: return [(held(*j, z, sd, 14 if f < t1 - .015 else 6, True, mat), 0, 0, 1)], 0
        if k < hold: return [(held(*j, z, sd, 0, True, mat, 2 if k < .25 else 0), 0, 0, 1)], 1
        v = ease((k - hold) / .8); q = [(held(*j, z, sd, 0, False, mat), 0, 0, 1)]
        return q + ([moved(held(*j, z, sd, 0, True, mat, 0, False, 3), sd * 120 * v, 160 * v)] if v < 1 else []), 1
    ps = []; g = {(0, 7): 1., (2, 8): 1., (3, 0): 1., (2, 4): 1., (0, 0): .8 * (t % 2.4 < 1.5), (3, 6): .8 * ((t + 1) % 3 < 1.9), (2, 1): .8 * ((t + .4) % 2.8 < 1.4)}
    for q, sd, a, b, m in (((1, 1), -1, -.25, .13, 'red'), ((1, 6), 1, -.1, .36, 'bank'), ((1, 2), -1, .36, .60, 'coat'), ((0, 5), 1, .58, .84, 'red')):
        p, v = go(jack(*q), sd, a, b, 0, .55, m); ps.append((p, b)); g[q] = v if v else .8 * (f > b - .22) * ((t % .9) < .55)
    li = (.92 + .36 * lamp(150, -20, 330) + .30 * lamp(400, 10, 260)) * LOW; dy = -round(6 * ease(f))
    P = relight(board_close(g, [(0, 7), (2, 8), (3, 0), (2, 4)]), li)
    img = X.compose([(a, b, d + dy, e) for a, b, d, e in P], .7)
    for q, v in g.items(): x, y = jack(*q); img = halo(img, x, y - 17 + dy, v, 22, .5)
    return over(img, [(a, b, d + dy, li * 1.02) for p, _ in ps for a, b, d, *_ in p])
@lru_cache(None)
def outside_wall():   # wet brick and a white window frame, seen from the garden at night
    L = Layer(); x, y = L.xx, L.yy; r = np.random.default_rng(2)
    for j in range(-3, 38):
        for i in range(-3, 24):
            k = L.rect(i * 22 + (j % 2) * 11, j * 8, 21, 7); L.put(k, 'metal' if r.random() < .3 else 'plum', S(int(r.choice([2, 2, 3, 3])))); L.add(L.rect(i * 22 + (j % 2) * 11, j * 8, 21, 1), .1)
    L.put(L.m == 0, 'void', S(3)); k = L.rect(24, 4, 432, 252); part(L, k, 'metal', 5); L.put(L.rect(24, 4, 432, 1), 'metal', S(6)); L.put(L.rect(24, 4, 1, 252), 'metal', S(6)); part(L, L.rect(14, 254, 452, 9), 'metal', 5); L.put(L.rect(14, 254, 452, 1), 'metal', S(7))
    o = np.zeros_like(L.m, bool)
    for a, b in ((32, 156), (163, 317), (324, 448)):
        for p, q in ((11, 78), (84, 247)): o |= L.rect(a, p, b - a, q - p)
    L.put(grow(o) & ~o, 'void', S(2)); L.put(sh(o, 1, 1) & ~grow(o), 'metal', S(3)); L.m[o] = 0; L.s[o] = 0
    r = np.random.default_rng(8)   # young ivy at the edge, wet
    for i in range(60): a = r.choice([r.uniform(-4, 22), r.uniform(458, 484)]); b = r.uniform(-10, 270); foliage(L, [(a, b, 5, 4)], 'leaf', i, base=.42, amp=.25)
    return L
_DR = np.random.default_rng(17); RIV = [(_DR.uniform(30, 450), _DR.uniform(0, 1), _DR.uniform(6, 13), _DR.uniform(0, 6.3)) for _ in range(26)]; BEADS = [(int(_DR.uniform(30, 448)), int(_DR.uniform(10, 246)), int(_DR.integers(2, 4))) for _ in range(150)]
def on_glass(img, t, k=1.):   # drops that stand, drops that run: each one shows the room behind it moved over
    o = img.copy(); src = img
    for x, y, r in BEADS:
        q = src[np.clip(H - 1 - y, 0, H - 1), np.clip(W - x, 0, W - 1)]; o[y:y + r, x:x + r - 1] = np.clip(src[y:y + r, np.clip(np.arange(x + 7, x + 6 + r), 0, W - 1)] * .8 + 14, 0, 255); o[y, x] = np.clip(o[y, x] + np.array([60, 74, 84]), 0, 255)
    for x, p, d, a in RIV:
        u = (t / d + p) % 1; head = int(-20 + 330 * (u * .55 + .45 * ease((u * 3) % 1) / 3 + .45 * int(u * 3) / 3)); n = int(60 + 50 * p)   # it runs, waits, runs on
        ys = np.arange(max(0, head - n), min(H, max(0, head))); 
        if not len(ys): continue
        xs = np.clip(np.round(x + 3 * np.sin(ys * .045 + a) + 1.6 * np.sin(ys * .13 + a * 2)).astype(int), 4, W - 8)
        for j in range(2): o[ys, xs + j] = np.clip(src[ys, np.clip(xs + j + 6, 0, W - 1)] * .85 + (18 if j == 0 else 4), 0, 255)
        o[ys[-3:], xs[-3:] + 2] = np.clip(src[ys[-3:], xs[-3:]] * .6, 0, 255); o[ys[-3:], xs[-3:]] = np.clip(o[ys[-3:], xs[-3:]] + np.array([64, 76, 84]), 0, 255)
    return o
@lru_cache(None)
def _drops(n, seed): r = np.random.default_rng(seed); return r.uniform(-20, W + 20, n), r.uniform(0, 330, n), r.uniform(330, 470, n), r.integers(6, 14, n)
def rain_front(img, t, n=150, seed=4, a=.4):
    x, y, v, l = _drops(n, seed); y0 = ((y + v * t) % 330).astype(int) - 30; i = np.arange(14)[:, None]; ys = y0 + i; xs = (x - y0 * .08).astype(int) - i // 9; k = (i < l) & (ys >= 0) & (ys < H) & (xs >= 0) & (xs < W); ys, xs = ys[k], xs[k]
    img[ys, xs] = (img[ys, xs] * (1 - a) + np.array([150, 190, 215]) * a).astype(np.uint8); return img
def c7_rain(t, T, c):   # from outside, through the wet window: the warm room, and the rows of lamps that die one after another
    t0, t1 = c.word(43, 5), c.word(43, 15); g = busy(t + 20, 1.35); g[RIVER] = 0; warm = 1.   # her lamp has not come on yet
    for i, r in enumerate((0, 7, 1, 6, 2, 5, 3)):
        a = t0 + (t1 - t0) * i / 6.; v = 1 - np.clip((t - a) / .35, 0, 1); g[r] *= v; warm -= .085 * (1 - v)
    img = room(t, g, 1, at_desk(), warm=warm, clock=(11, 38 + int(t > T * .5))); img = steam(img, t, 306, 165, .3)
    img = on_glass(tint(img, (.93, 1., 1.06), 1), t); O = outside_wall(); li = .62 + .5 * np.clip(1 - np.abs(np.hypot((XX - 240) / 1.5, YY - 130) - 130) / 60, 0, 1) * warm; k = O.m[PAD:-PAD, PAD:-PAD] > 0; img = np.where(k[..., None], X.compose([(O, 0, 0, li)]), img)
    return rain_front(img, t)
def c7_line(t, T, c):   # everything dark but one line into town. Then the whole county asks for it
    a0 = c.word(43, 17); g = {(0, 2): 1 - np.clip((t - a0 * .3) / .4, 0, 1), (2, 7): 1 - np.clip((t - a0 - .3) / .4, 0, 1), (3, 3): 1 - np.clip((t - a0 - 1.1) / .4, 0, 1), TOWN_C: 1.}
    b0, b1 = c.word(43, 28), max(c.off(43), c.word(43, 28) + 1.); order = [(0, 1), (2, 7), (0, 6), (2, 1), (0, 3), (3, 8), (1, 1), (0, 8), (2, 3), (1, 7), (3, 1), (0, 5), (1, 0), (2, 8), (0, 0), (3, 7), (1, 2)]
    for i, q in enumerate(order):
        s0 = b0 - .5 + (b1 - b0 + .4) * (i / len(order)) ** .8
        if t > s0: u = (t - s0) % (1.5 + .13 * i); g[q] = max(g.get(q, 0), np.clip(np.minimum(u, 1. - u) * 7, 0, .9))
    n = sum(v for q, v in g.items() if q != TOWN_C); x, y = jack(*TOWN_C); li = (.60 + wet(t) + .75 * lamp(x, y - 17, 150) + .02 * n) * LOW; dx = round(4 * ease(t / T))
    ha = held(x, y, .8, 1, 0, True, 'red', 1 if b0 < t else 0); img = X.compose([(a, b - dx, d, e) for a, b, d, e in relight(board_close(g, []), li)], .7); img = tint(img, COLD, .42)
    for q, v in g.items(): X_, Y_ = jack(*q); img = halo(img, X_ - dx, Y_ - 17, v, 34 if q == TOWN_C else 20, .6 if q == TOWN_C else .45)
    m = ha.m[PAD:PAD + H, PAD + dx:PAD + dx + W] > 0; return np.where(m[..., None], tint(X.compose([(ha, -dx, 0, np.minimum(li, 1.05) * 1.02)]), COLD, .42), img)
@lru_cache(None)
def _clock_wall():
    L = Layer(); x, y = L.xx, L.yy; pat = (x % 28 < 2) * -.09 + ((np.abs((x % 28) - 15) + np.abs((y % 30) - 15)) < 5) * .06 - (((np.abs((x % 28) - 15) + np.abs((y % 30) - 15)) < 2)) * .06
    L.put(np.ones_like(x, bool), 'wall', S(4) + pat); g = streaks(L.m.shape, 21, 10, 50)
    k = L.rect(-PAD, 118, W + 2 * PAD, 200); L.put(k, 'mahog', S(2) + .02 + .05 * streaks(L.m.shape, 8, 30, 120, keep=.8)); k = L.rect(-PAD, 98, W + 2 * PAD, 16); L.put(k, 'mahog', S(5) + .05 * g); L.put(L.rect(-PAD, 97, W + 2 * PAD, 1), 'void', S(2)); L.put(L.rect(-PAD, 98, W + 2 * PAD, 1), 'mahog', S(7)); L.put(L.rect(-PAD, 106, W + 2 * PAD, 1), 'mahog', S(3)); L.put(L.rect(-PAD, 114, W + 2 * PAD, 3), 'mahog', S(2)); L.put(L.rect(-PAD, 117, W + 2 * PAD, 2), 'brass', S(5)); L.put(L.rect(-PAD, 117, W + 2 * PAD, 1), 'brass', S(7)); L.put(L.rect(-PAD, 119, W + 2 * PAD, 2), 'void', S(2))
    for i, n in enumerate(('MR|HALE', 'DAIRY', 'TOWN|LINE', 'RIVER ROAD|BOX', 'INN')): socket(L, 48 + 96 * i, 164, 1.7, n)
    return L
CX_, CY_, CR = 138, 60, 52
@lru_cache(None)
def _clock_big():
    L = Layer(); x, y = L.xx, L.yy; g = streaks(L.m.shape, 4, 5, 20); d = np.hypot(x - CX_, y - CY_); v = (CX_ - x + CY_ - y) / CR
    L.put(L.ell(CX_ + 4, CY_ + 5, CR + 1, CR + 1), 'void', S(3)); k = d <= CR; part(L, k, 'mahog', 5); L.put(k, 'mahog', np.clip(S(np.round(np.where(d > CR - 5, 4.6 + 1.3 * v, 4.6 - 1.3 * v))) + .05 * g, 0, 1)); q = d <= CR - 9; part(L, q, 'brass', 4); L.put(q, 'brass', S(np.clip(np.round(4.5 - 1.6 * v), 2, 7))); q = d <= CR - 12; part(L, q, 'paper', 6); L.put(q & (v > -.55), 'paper', S(7))
    R_ = CR - 13
    for a in range(60):
        an = a * np.pi / 30; r0 = R_ - (2 if a % 5 else 5); p = lambda r: (CX_ + r * np.sin(an), CY_ - r * np.cos(an)); L.put(L.line([p(r0), p(R_ - 1)], 1 if a % 5 else 2), 'void', S(2) if a % 5 == 0 else S(4))
    f = fnt(8)
    for h in range(1, 13): an = h * np.pi / 6; t_ = str(h); L.text(round(CX_ + (R_ - 11) * np.sin(an) - tw(t_, f) / 2 + .5), round(CY_ - (R_ - 11) * np.cos(an) - 5), t_, 'void', S(2), 8)
    return L
def c7_light(t, T, c):   # no words: the clock comes to 3:13 and stops; one lamp wakes; her hand comes up and answers it
    a, b, h, d = .20 * T, .36 * T, .50 * T, .80 * T; m = 13 if t > a else 12; v = np.clip((t - b) / .5, 0, 1); v = round(v * 4) / 4
    H_ = _L.setdefault('hc', Layer()); H_.m[:] = 0; P = lambda an, r, o=0: (CX_ + r * np.sin(an) + o * np.cos(an), CY_ - r * np.cos(an) + o * np.sin(an))
    for an, r, w_ in (((3 + m / 60) * np.pi / 6, 20, 1.9), (m * np.pi / 30, 33, 1.1)): k = H_.poly([P(an, -4, w_ * .6), P(an, r * .7, w_), P(an, r), P(an, r * .7, -w_), P(an, -4, -w_ * .6)]); H_.put(k, 'void', S(3))
    s_ = int(np.floor(min(t, a) - a)) % 60; an = s_ * np.pi / 30; H_.put(H_.line([P(an, -8), P(an, 35)], 1), 'red', S(5)); H_.put(H_.ell(CX_, CY_, 3, 3), 'brass', S(5)); H_.put(H_.rect(CX_ - 1, CY_ - 1, 1, 1), 'brass', S(7))
    X0, Y0 = 336, 164 - round(17 * 1.7); base = .62 + wet(t) + .34 * lamp(CX_ - 40, -30, 260); li = base + 1.0 * v * lamp(X0, Y0, 170); dx = 4 - round(8 * ease(t / T)); P = [(_clock_wall(), dx, 0, li), (_clock_big(), dx, 0, li + .06), (H_, dx, 0, .9), (lamp_layer({(0,): v}, 1.7, lambda *_: (X0, 164), 'l1'), dx, 0, 1)]
    if t > h:   # up from below, a breath in front of the hole, in
        u = 1 - float(ease((t - h) / (.7 * (d - h)))); q = 26 if t < d - .1 else 12 if t < d else 0; L, x, y = moved(held(X0, 164, 1.15, 1, q, True, 'red', 2 if t > d and t < d + .25 else 0), dx + 120 * u, 130 * u); P.append((L, x, y, np.minimum(li, 1.05) + .05))
    img = tint(X.compose(P, .95), COLD, .5 * (1 - .45 * v)); return halo(img, X0 + dx, Y0, v * (1 - .1 * (t % 1.6 < .8)), 58, .6)
PX, PY = 178, 88
@lru_cache(None)
def _plug_board():
    L = Layer(); field(L, 14)
    for y in (PY - 60, PY + 72): L.put(L.rect(-PAD, y, W + 2 * PAD, 2), 'void', S(2)); L.put(L.rect(-PAD, y + 2, W + 2 * PAD, 1), 'mahog', S(5))
    for i, n in enumerate(('TOWN|LINE', 'RIVER ROAD|BOX', 'INN', 'CELLAR|ROW')): socket(L, PX - 124 + 124 * i - (12 if i == 3 else 0), PY, 2, n, off=-17 * (i == 1))
    for i, n in enumerate(('FIRE|BELL', 'MISS|LARK', 'QUARRY', 'VET')): socket(L, PX - 124 + 124 * i, PY + 134, 2, n)
    return L
def c7_plug(t, T, c):   # her hand on the plug. A very long pause. Then the amber lamp goes out, in the same moment as the click of sound.py; the rain light stands still from then on
    d = c.off(59) + .06; k = t - d; z = 1.4; pull = 0 if k < 0 else 7 if k < .1 else 16 if k < .2 else 38; press = 2 if -.7 < k < .4 else 1 if t > d * .45 else 0; v = 1. if k < .1 else .55 if k < .2 else .25 if k < .32 else 0
    sink = 0 if k < .3 else round(9 * ease((k - .3) / 2.2)); H_ = held(PX, PY, z, 1, pull, True, 'red', press); o = 1 if k < -.7 and (t % 3.1) > 1.7 else 0   # she breathes
    X0, Y0 = PX, PY - 34; bx = PX + 236; u = t % 1.7; b = np.clip(np.minimum(u, .95 - u) * 8, 0, .9); dy = -round(5 * ease(t / T))
    li = .66 + wet(min(t, d)) + v * .95 * lamp(X0, Y0, 270, 1, 1.15) + .30 * b * lamp(bx, Y0, 90); g = {(0,): v, (1,): b}
    pos = lambda i: ((X0, bx)[i], PY); img = X.compose([(_plug_board(), 0, dy, li), (lamp_layer(g, 2, pos, 'lp'), 0, dy, 1), (H_, o, sink + dy + o, (np.minimum(li, 1.0) + .04) * (.7 + .3 * v))], .8)
    img = tint(img, COLD, .30 + .5 * (1 - v)); img = halo(img, X0, Y0 + dy, v, 74, .62); return halo(img, bx, Y0 + dy, b, 34, .45)
@lru_cache(None)
def sheet():   # a new machine under a white sheet, on wheels
    L = Layer(); x, y = L.xx, L.yy
    for a in (76, 142): part(L, L.ell(a, 241, 4, 4), 'coat', 4)
    k = shape(L, [(70, 236), (67, 190), (72, 140), (80, 126), (100, 122), (128, 124), (142, 129), (147, 150), (150, 196), (153, 235), (144, 239), (132, 235), (118, 240), (102, 235), (86, 240)]); part(L, k, 'white', 5); step(L, k & (x > 128), -1); step(L, k & (x > 141), -1); step(L, k & (y < 130), 1)
    for p in ([(84, 128), (80, 170), (84, 238)], [(98, 124), (102, 180), (101, 234)], [(126, 126), (120, 176), (119, 238)], [(140, 134), (134, 190), (133, 234)]): q = k & lock(L, p, 5, .5, .2); step(L, q, -1); step(L, k & sh(q, -3, 0) & ~q, 1)
    L.put(k & L.line([(70, 196), (150, 200)], 1), 'wood', S(4)); L.put(k & L.line([(70, 197), (150, 201)], 1), 'wood', S(2)); return ink(L)
@lru_cache(None)
def calendar(i):
    L = Layer(); part(L, L.rect(181, 74, 22, 30), 'paper', 6); L.put(L.rect(181, 74, 22, 13), ('leaf', 'red', 'jean', 'plum', 'coat')[i], S(5)); L.put(L.rect(181, 83, 22, 4), ('grass', 'wood', 'white', 'wood', 'coat')[i], S(5)); L.put(L.ell(197, 79, 2, 2), 'glow', S(5)); L.put(L.rect(191, 72, 2, 2), 'brass', S(6))
    for r in range(3): [L.put(L.rect(184 + 3 * q, 90 + 4 * r, 2, 2), 'red' if q == 5 else 'void', S(4)) for q in range(6)]
    if i > 2: L.m[(L.xx - 181 + 104 - L.yy) < (i - 2) * 6] = 0
    return L
ROWS, RX, RY = 6, 60, 52   # the log near by: six nights on one page
@lru_cache(None)
def _page():
    L = Layer(); g = streaks(L.m.shape, 31, 14, 60, keep=.5); L.put(L.m == 0, 'mahog', S(3) + .05 * g); k = L.poly([(24, 8), (468, 8), (474, 300), (18, 300)]); L.put(sh(k, 5, 5), 'mahog', S(1)); part(L, k, 'red', 2)
    k = L.poly([(32, 13), (460, 13), (464, 300), (28, 300)]); part(L, k, 'paper', 6); L.put(k, 'paper', S(6) + .03 * blobs(L.m.shape, 82, 46, 3) - .10 * np.exp(-(L.xx - 30) / 14))
    for i in range(-1, 10): L.put(k & (L.yy == RY + 5 + 25 * i), 'paper', S(4))
    for x in (54, 112): L.put(k & (L.xx == x), 'red', S(4))
    return L
@lru_cache(None)
def _ink():   # ink of every row, and how far along it is when the pen has come that far
    import exch_now; return [exch_now._hand([(RX, RY + 25 * i, '3:13.'), (RX + 62, RY + 25 * i, 'River Road box. Caller waiting.')], 40 + i, 9.4) for i in range(ROWS)]
@lru_cache(4)
def _pen(k):   # her hand with the pencil, tip at (60, 60); k = small strokes
    L = Layer(); P = way(60, 60, .95, 1, 40 + 3 * (k % 2)); tb(L, [(*P(4), 1.4), (*P(16), 3.2), (*P(50, 3), 3.4), (*P(85, 6), 3.4), (*P(120, 9), 3.4), (*P(160, 12), 3.4)], 'glow', 4, 1.4); L.put(L.ell(*P(3), 1.6, 1.6), 'void', S(2)); fist(L, lambda u, v=0: P(u - 6, v - 2), .95, 1, 1); return L
def log_page(t, T1_):   # every night the same line; she never writes anything else. Each row takes less time than the one before
    e = np.cumsum([1, .8, .62, .48, .38, .30]); e = e / e[-1] * T1_; i = int(np.searchsorted(e, min(t, T1_ - 1e-3), 'right')); s0 = e[i - 1] if i else 0; f = min(1, (t - s0) / (e[i] - s0) / .82); w_ = 292; x = RX + w_ * f
    p_ = (t - s0) / (e[i] - s0); day = .82 + .16 * np.cos(np.pi * p_) if i == 0 else .66 + (.16, .10, .05, 0, 0)[i - 1] * (1 - np.cos(2 * np.pi * p_));
    P = _page().copy(); q = P.m == MATS['paper']
    for j in range(i + 1): k = _ink()[j]; k = k * (P.xx < x) if j == i else k; P.put(q & (k > .42), 'jean', S(3)); P.put(q & (k > .75), 'jean', S(2))
    li = day * (.80 + .25 * lamp(120, 60, 330)); L, a, b = moved(_pen(int(t * 11) % 2), x - 58, RY + 25 * i - 63 - 3 * (int(t * 13) % 2) - round(8 * (f >= 1))); return tint(X.compose([(P, 0, 0, li), (L, a, b, li)]), (.80, .92, 1.08), 1)
def last_night(t, T, c):
    g = busy(t, .5) * (busy(3., .9) > 0); cut_ = c.word(65, 13)
    g[RIVER] = 0   # that one stays out until Wren
    for j in range(36): g[:, j] *= t < cut_ + .012 * j   # they cut the wires: the lamps go out from the door to the window
    img = room(t, g, 0, at_desk(.5, .6, 1, 1, True), .34 * (t < cut_ + .45), sky=.8, clock=(3, 13), extra=[(calendar(2), 0, 0, .8)]); li = .65 + .22 * np.clip((XX - 60) / 420, 0, 1)
    return dust(tint(over(img, [(sheet(), -14, 0, li)]), (.86, .97, 1.08), 1), t, 16, 5, (190, 200, 205))
def over(img, parts):   # more layers in front of a finished picture
    m = np.zeros((H, W), bool)
    for L, dx, dy, *_ in parts: m |= L.m[PAD - dy:PAD - dy + H, PAD - dx:PAD - dx + W] > 0
    return np.where(m[..., None], X.compose(parts), img)
def c8_years(t, T, c):   # three pictures: she writes the same line night after night; everybody goes home past her and nobody looks; the wires are cut, and she is still there
    import edith; a, b = c.word(65, 5) - .12, c.word(65, 10) - .1; n = .2; F = (lambda: log_page(t, a), lambda: edith.home_time(t - a, b - a), lambda: last_night(t, T, c)); i = int(t > a) + int(t > b); s0 = (0, a, b)[i]
    return dissolve(F[i - 1](), F[i](), (t - s0) / n) if i and t < s0 + n else F[i]()
if __name__ == '__main__':   # self-check: the room, both sizes of hand, and what the lamps description may be
    assert (grid({RIVER}) == grid(lambda r, c: (r, c) == RIVER)).all() and room(1., busy(1.)).shape == (H, W, 3) and hands(3).m.any(); print('ok')
