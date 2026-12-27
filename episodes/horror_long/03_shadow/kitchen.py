# Scenes 5 and 6: the kind old man's kitchen. One set, painted once and lit; the old man (old_man = whole figure, old_bust = close up) and what he casts: his granddaughter.
# python3 kitchen.py out.png = sheet of him + self-check
from kit import *
from kit import _turn
sn, part, tone, step, shape, strand, lock, grow = wren.S, wren.part, wren.tone, wren.step, wren.shape, wren.strand, wren.lock, wren.grow
HITS = {}
# ---------------------------------------------------------------- light on a painted set and on figures
def lamps_at(L_, amb, body=False):   # L_ = [(x, y, rx, ry, power)] -> light without relief
    return amb + sum(a * np.clip(1.12 - np.hypot((XX - x) / rx, (YY - y) / ry), 0, 1) ** 1.2 for x, y, rx, ry, a in L_)
def view(L, L_, amb=.3, cx=0, cy=0, shade=None, dark=.86, relief=1.1):   # the part of a big Layer that starts at (cx, cy), lit; shade = 0..1 mask of cast shadow
    c = np.s_[PAD + int(round(cy)):PAD + int(round(cy)) + H, PAD + int(round(cx)):PAD + int(round(cx)) + W]; m, s, e = L.m[c], L.s[c], L.e[c]; n = V.normals(s, relief); l = np.zeros((H, W), np.float32)
    for x, y, rx, ry, a in L_: l += a * np.clip(1.12 - np.hypot((XX - x) / rx, (YY - y) / ry), 0, 1) ** 1.2 * V.facing(n, x, y)
    if shade is not None: l = l * (1 - dark * shade)
    return RAMP[m, np.clip(np.floor(np.maximum(s * (amb + l), e) * 8 + (BAYER - .5) * .3), 0, 7).astype(np.uint8)]
def fig(img, L, L_, amb=.35, dx=0, dy=0, top=1.2, rnd=7):   # a painted figure in the same light, round towards the first lamp
    if dx or dy: L = lift(L, dx, dy)
    q = seen(L)
    if not q.any(): return img
    li = np.clip(lamps_at(L_, amb), 0, top)
    if L_: li = li * V.body(q, rnd, L_[0][0], L_[0][1], .2)
    r = L.m[PAD:PAD + H, PAD:PAD + W] == MATS['red']; li = np.where(r, np.minimum(li, .84), li)   # the patch on his knee must never glow
    return np.where(q[..., None], compose([(L, 0, 0, li)]), img)
flick = lambda t: .93 + .05 * np.sin(t * 9.1) * np.sin(t * 5.3) + .03 * np.sin(t * 23)
def dust(img, t, x=240, y=130, r=170, n=16, seed=4, a=70):   # motes in the light
    g = np.random.default_rng(seed); p = g.random((n, 4)); X = x + (p[:, 0] - .5) * 2 * r + 9 * np.sin(t * .5 + p[:, 2] * 9); Y = y + ((p[:, 1] - t * .02 * (1 + p[:, 3])) % 1 - .5) * 1.5 * r; img = img.copy()
    for i in range(n):
        u, v = int(X[i]), int(Y[i])
        if 0 <= u < W and 0 <= v < H: img[v, u] = np.minimum(255, img[v, u].astype(int) + (np.array((a, a * .8, a * .5)) * max(0, 1 - np.hypot(X[i] - x, Y[i] - y) / r) * (.6 + .4 * np.sin(t * 2 + i))).astype(int))
    return img
def push(img, k, x=240, y=135):   # slow push-in on a finished picture: whole source pixels, nearest
    if k <= 1.0005: return img
    return img[np.clip(np.floor((np.arange(H) + .5 - y) / k + y), 0, H - 1).astype(int)][:, np.clip(np.floor((np.arange(W) + .5 - x) / k + x), 0, W - 1).astype(int)]
# ---------------------------------------------------------------- the old man, close up. Same size and place as kit.face: middle x 240, chin about y 216
@lru_cache(None)
def _ob_back():
    L = Layer(); c = 240
    k = part(L, shape(L, [(c - 34, 224), (c - 78, 238), (c - 118, 258), (c - 136, 300), (c - 150, 420), (c + 150, 420), (c + 138, 300), (c + 120, 258), (c + 80, 238), (c + 36, 224)]), 'white', 3)   # shirt
    tone(L, k & (L.xx < c - 70), 2); tone(L, k & (L.xx > c + 84), 4)
    for p, w_ in (([(c - 112, 266), (c - 104, 290), (c - 112, 330)], 7), ([(c + 112, 264), (c + 106, 290), (c + 116, 330)], 7), ([(c - 92, 256), (c - 98, 276)], 5), ([(c + 96, 254), (c + 101, 276)], 5)): q = lock(L, p, w_) & k; step(L, q, -1); step(L, sh(q, 3, 0) & ~q & k, 1)
    v = part(L, shape(L, [(c - 58, 236), (c - 88, 246), (c - 94, 290), (c - 100, 420), (c + 100, 420), (c + 95, 290), (c + 90, 246), (c + 60, 236), (c + 30, 262), (c + 3, 304), (c - 26, 262)]), 'grass', 4)   # knitted waistcoat
    ph = (L.xx - c) / 100; n = np.where(ph > .5, 5, np.where(ph > -.45, 4, 3)); t = wren.knit((L.xx - c) / 5., (L.yy + 3 * np.sin(L.xx * .05)) / 6.); L.s[v] = sn(np.clip(n + t, 1, 7))[v]
    for sd in (-1, 1):   # ribbed edge of the neckline
        q = lock(L, [(c + sd * 58, 238), (c + sd * 30, 264), (c + 2 + sd * 3, 306), (c + 2 + sd * 5, 420)], 9, 1) & v; L.put(q, 'grass', sn(3 if sd < 0 else 5)); step(L, q & ((L.yy.astype(int) + sd * L.xx.astype(int) // 2) % 4 == 0), -1); step(L, sh(q, sd * 2, 0) & ~q & v, -1)
        k = part(L, shape(L, [(c + sd * 6, 252), (c + sd * 30, 226), (c + sd * 47, 232), (c + sd * 44, 262), (c + sd * 26, 276)]), 'white', 3 if sd < 0 else 5); tone(L, k & ~sh(k, 0, -3), 2 if sd < 0 else 3)   # collar
    return L
@lru_cache(None)
def _ob_head():
    L = Layer(); c = 240
    k = part(L, shape(L, [(c - 27, 186), (c + 29, 186), (c + 32, 236), (c + 18, 262), (c + 2, 270), (c - 16, 262), (c - 31, 236)]), 'skin', 3); tone(L, k & (L.xx > c + 10), 4)
    for x in (-13, -4, 6): q = strand(L, [(c + x, 218), (c + x * .8 + 1, 236), (c + x * .5, 252)]) & k; step(L, q, -1); step(L, sh(q, 1, 0) & k, 1)
    for sd in (-1, 1):   # big old ears
        k = part(L, shape(L, [(c + sd * 50, 118), (c + sd * 60, 108), (c + sd * 70, 114), (c + sd * 71, 132), (c + sd * 65, 150), (c + sd * 62, 164), (c + sd * 54, 164), (c + sd * 49, 150)]), 'skin', 4 if sd < 0 else 6)
        tone(L, k & shape(L, [(c + sd * 54, 122), (c + sd * 62, 116), (c + sd * 65, 128), (c + sd * 59, 146), (c + sd * 55, 144)]), 2 if sd < 0 else 4); tone(L, k & L.ell(c + sd * 59, 156, 4, 5), 5 if sd < 0 else 7)
    F = [(c - 47, 86), (c - 54, 112), (c - 54, 142), (c - 53, 168), (c - 48, 190), (c - 34, 208), (c - 16, 219), (c + 2, 221), (c + 20, 219), (c + 38, 208), (c + 51, 190), (c + 55, 168), (c + 56, 142), (c + 56, 112), (c + 49, 86), (c + 30, 56), (c + 1, 47), (c - 28, 56)]
    f = part(L, shape(L, F), 'skin', 6)
    tone(L, f & shape(L, [(c - 80, 70), (c - 24, 58), (c - 34, 92), (c - 40, 120), (c - 44, 146), (c - 34, 172), (c - 26, 200), (c - 4, 218), (c - 10, 240), (c - 90, 220)]), 5)
    tone(L, f & shape(L, [(c - 80, 90), (c - 46, 92), (c - 49, 126), (c - 50, 150), (c - 42, 178), (c - 30, 200), (c - 14, 216), (c - 30, 240), (c - 90, 200)]), 4)
    tone(L, f & shape(L, [(c + 4, 54), (c + 26, 62), (c + 36, 78), (c + 24, 84), (c + 8, 74)]), 7)                                # shine on the bald forehead
    for sd in (-1, 1):
        x = c + sd * 26; n = 4 if sd < 0 else 5
        tone(L, f & shape(L, [(x - 17, 118), (x, 110), (x + 17, 116), (x + 19, 134), (x + 8, 146), (x - 9, 146), (x - 19, 134)]), n)    # sunken eyes
        tone(L, f & shape(L, [(c + sd * 16, 152), (c + sd * 34, 148), (c + sd * 49, 146), (c + sd * 46, 162), (c + sd * 34, 170), (c + sd * 20, 164)]), 5 if sd < 0 else 7)   # cheekbone
        q = lock(L, [(c + sd * 14, 160), (c + sd * 27, 170), (c + sd * 36, 184), (c + sd * 37, 200)], 3.4, .4, .6) & f; tone(L, q, 3 if sd < 0 else 4); tone(L, sh(q, sd * 2, -1) & ~q & f, 5 if sd < 0 else 7)   # deep fold beside the moustache
        for a, b in (((41, 122), (51, 117)), ((42, 128), (53, 128)), ((41, 134), (51, 139))): q = L.line([(c + sd * a[0], a[1]), (c + sd * b[0], b[1])], 1) & f; tone(L, q, n - 1)     # crow's feet
        for dy, w_ in ((0, 12), (5, 9)): q = strand(L, [(x - w_, 145 + dy), (x, 149 + dy), (x + w_, 144 + dy)]) & f; tone(L, q, n - 1); tone(L, sh(q, 0, 1) & f, n + 1)                 # tired bags
        q = lock(L, [(c + sd * 44, 176), (c + sd * 47, 192), (c + sd * 38, 208)], 4, .3, .6) & f; step(L, q, -1)
    for i, y in enumerate((74, 82, 91)): q = strand(L, [(c - 34 + 3 * i, y + 2), (c - 14, y - 2), (c + 2, y + 1), (c + 18, y - 2), (c + 37 - 2 * i, y + 1)]) & f; step(L, q, -1); step(L, sh(q, 0, 1) & ~q & f, 1 if i else 0)
    for x in (-4, 5): tone(L, L.line([(c + x, 105), (c + x * .8, 115)], 1) & f, 3)
    for x, y, r in ((-36, 98, 2.4), (-30, 66, 2), (33, 100, 2.2), (39, 178, 2), (20, 60, 1.6), (-41, 172, 2)): tone(L, L.ell(c + x, y, r, r * .8) & f, 4)   # age spots
    n = part(L, shape(L, [(c - 6, 118), (c - 9, 140), (c - 17, 156), (c - 15, 167), (c - 5, 170), (c + 2, 173), (c + 9, 170), (c + 18, 167), (c + 19, 156), (c + 11, 140), (c + 8, 118)]), 'skin', 6, ink=False)   # a big kind nose
    tone(L, n & (L.xx < c - 3), 5); tone(L, n & (L.xx < c - 9), 4); tone(L, n & L.ell(c + 4, 160, 5, 5) | L.rect(c + 2, 126, 3, 24), 7); tone(L, strand(L, [(c - 17, 158), (c - 15, 168), (c - 5, 170), (c + 2, 174), (c + 10, 170), (c + 18, 168), (c + 19, 157)]), 3)
    for x in (-8, 7): tone(L, L.ell(c + x + .5, 168, 3.4, 1.8), 2)
    tone(L, shape(L, [(c - 8, 206), (c + 2, 203), (c + 14, 206), (c + 8, 214), (c - 3, 214)]) & f, 7)
    return L
@lru_cache(None)
def _ob_hair():   # thin and white: a wreath round the ears, a few long ones combed over
    L = Layer(); c = 240
    for sd in (-1, 1):
        for i, (p, w_) in enumerate((([(46, 74), (60, 92), (66, 116)], 15), ([(50, 82), (68, 98), (75, 122)], 12), ([(44, 70), (59, 80), (72, 96)], 12), ([(51, 92), (57, 112), (56, 132)], 10), ([(40, 62), (55, 70), (66, 82)], 9), ([(56, 100), (70, 116), (80, 126)], 7))):
            q = [(c + sd * a, b) for a, b in p]; k = part(L, lock(L, q, w_), 'white', 4 if sd < 0 else 6); tone(L, k & lock(L, [(a + 1.5, b) for a, b in q], w_ * .3), 6 if sd < 0 else 7); tone(L, k & ~sh(k, 0, -2), 3 if sd < 0 else 4)
    for i in range(7): a = [(c - 40 + i * 2, 66 - i * 1.5), (c - 18 + i * 2, 47 + i * .8 - 2), (c + 12, 43 + i * 2.2), (c + 38, 58 + i * 2.6)]; q = lock(L, a, 2.2, .2, .6); L.put(q, 'white', sn(5 if i % 2 else 7))
    return L
@lru_cache(None)
def _ob_eyes(lid, dx, dy):
    L = Layer(); c = 240; up, dn = dict(calm=(7, 6), half=(4, 6), wide=(10, 8), shut=(0, 5), sad=(6, 7))[lid]
    for sd in (-1, 1):
        x, y = c + sd * 26, 131; P = lambda u, v: (x + sd * u * 14, y + v); d = 3 if sd < 0 else 4; drop = 3 if lid in ('sad', 'calm', 'half') else 0
        if lid == 'shut': k = lock(L, [P(-1, 2), P(-.4, 5), P(.3, 5.5), P(1.05, 3)], 2.6, .5, .5); L.put(shape(L, [P(-1, 1), P(-.4, -7), P(.4, -6), P(1.05, 2), P(.2, 5)]), 'skin', sn(d + 1)); L.put(k, 'void', sn(2)); continue
        op = shape(L, [P(-1, 2), P(-.5, -up * .8), P(0, -up), P(.55, -up * .65), P(1.03, 2 + drop * .6), P(.5, dn * .85), P(0, dn), P(-.6, dn * .75)]); L.put(op, 'white', sn(5 if sd < 0 else 6)); L.put(op & ~sh(op, 0, 3), 'white', sn(3))
        ix, iy = x + dx, y + dy; I = op & L.ell(ix, iy, 6.6, 7.4); L.put(I, 'void', sn(3)); J = op & L.ell(ix, iy, 5.6, 6.4); L.put(J, 'sky', sn(5)); L.put(J & (L.yy > iy + 1), 'sky', sn(6)); L.put(op & L.ell(ix, iy, 2.8, 3.2), 'void', sn(1)); L.put(op & L.rect(ix + 1, iy - 4, 3, 3), 'white', sn(7), .8)   # pale eyes
        k = (sh(op, 0, -1) | sh(op, 0, -2)) & ~op & (L.yy < y + 3); L.put(k, 'void', sn(2)); q = strand(L, [P(-1, 0), P(-.3, -up - 4), P(.5, -up - 2), P(1.2, 3 + drop)]); L.put(q, 'skin', sn(d - 1)); q2 = sh(q, 0, 1) & ~q & ~k & ~op; L.put(q2, 'skin', sn(d + 2))
        j = sh(op, 0, 1) & ~op & (L.yy > y + 2); L.put(j, 'skin', sn(3)); L.put(sh(j, 0, 1) & ~op, 'plum', sn(6 if sd > 0 else 5)); L.put(L.rect(x - sd * 14, y + 1, 2, 2), 'plum', sn(6))
    return L
@lru_cache(None)
def _ob_brows(mood):
    L = Layer(); c = 240
    for sd in (-1, 1):
        a, b = dict(calm=(0, 2), sad=(-7, 5), stern=(5, -2), up=(-5, -4))[mood]; x = c + sd * 27; P = lambda u, v: (x + sd * u, 113 + v)
        for i in range(8): u = -16 + i * 4.4; q = (u + 16) / 31; y = a * (1 - q) + b * q - 3.5 * np.sin(np.pi * q); k = lock(L, [P(u, y + 4), P(u + 3, y - 1), P(u + 8, y - 4 + (i % 3))], 6, .1, .8); L.put(grow(k) & ~k & (L.m == 0), 'skin', sn(3)); L.put(k, 'white', sn(5 if sd < 0 else 6)); L.put(k & ~sh(k, 0, 2), 'white', sn(6 if sd < 0 else 7)); L.put(k & ~sh(k, 0, -1), 'white', sn(3))
    return L
@lru_cache(None)
def _ob_mouth(m):   # 0 shut, 1 half, 2 open, under a big moustache that moves with it
    L = Layer(); c = 241; y = 189; h = (0, 5, 10)[m]
    if m: k = shape(L, [(c - 11 + m, y - 2), (c, y - 3), (c + 11 - m, y - 2), (c + 9, y + h * .7), (c, y + h), (c - 9, y + h * .7)]); L.put(grow(k) & ~k, 'skin', sn(2)); L.put(k, 'red', sn(1)); L.put(k & L.ell(c, y + h, 6, 3), 'plum', sn(4)); m == 2 and L.put(k & (L.yy > y + h - 3) & (np.abs(L.xx - c) < 5), 'white', sn(4))
    else: L.put(strand(L, [(c - 10, y + 2), (c, y + 3), (c + 10, y + 2)]), 'skin', sn(2))
    L.put(strand(L, [(c - 7, y + h + 5), (c, y + h + 6), (c + 8, y + h + 5)]), 'skin', sn(4)); d = -1 if m == 2 else 0
    for sd in (-1, 1):
        for i, (u, v, w_) in enumerate(((27, 14, 9), (24, 11, 10), (19, 11, 10), (13, 12, 10), (7, 12, 9), (2, 11, 7))):
            k = lock(L, [(c + sd * (1 + u * .25), 173 + d), (c + sd * (3 + u * .75), 177 + d), (c + sd * (3 + u), 178 + v + d)], w_, .1, .9); L.put(grow(k) & ~k & (L.m != MATS['white']), 'skin', sn(2)); L.put(k, 'white', sn(5 if sd < 0 else 6)); L.put(k & ~sh(k, -1, 1), 'white', sn(6 if sd < 0 else 7)); L.put(k & ~sh(k, 0, -2), 'white', sn(3 if sd < 0 else 4))
    return L
_OB = {}
def old_bust(lid='calm', look=0, down=0, brows='calm', mouth=0, x=0, y=0, nod=0, turn=0, flip_=False):
    """the old man close up on the wide canvas, middle x 240 + x, chin about y 216 + y. lid calm half wide shut sad; brows calm sad stern up; mouth = c.mouth(i, t) 0..2; look -6..6, down -3..3 = eyes; nod = head px down; turn = head px. Lit from the right; flip_ = from the left"""
    k = (lid, round(look), round(down), brows, mouth, round(nod), round(turn), flip_)
    if k not in _OB:
        if len(_OB) > 60: _OB.clear()
        h = merge(_ob_head(), _ob_eyes(*k[:3]), _ob_brows(brows), _ob_mouth(mouth), _ob_hair())
        if k[6]: h = _turn(h, k[6], 240, 76)
        o = merge(_ob_back(), (h, 0, k[5])); _OB[k] = flip(outline(o)) if flip_ else outline(o)
    return lift(_OB[k], round(x), round(y)) if round(x) or round(y) else _OB[k]
# ---------------------------------------------------------------- the old man, whole. About 130 units stooped, z = size like kit.put_wren (Wren is 124)
def _slipper(L, x, y, a, d, z, n):
    c, s_ = np.cos(np.radians(a)), np.sin(np.radians(a)); P = lambda q: L.poly([(x + d * z * (u * c - v * s_), y + z * (u * s_ + v * c)) for u, v in q])
    k = part(L, P([(-7, 0), (4, -1), (11, 3), (12, 7), (-7, 7)]), 'plum', n); step(L, k & (((L.xx - L.yy).astype(int) % 6) < 2), -1); tone(L, k & P([(-9, 5.6), (13, 5.6), (13, 9), (-9, 9)]), 1); tone(L, k & P([(-7, -1), (-2, -1), (-2, 1), (-7, 1)]), n + 2)
def hammer(L, x, y, ang, z, d=1):   # handle leaves the fist at (x, y) towards ang (90 up), head at the end, its face towards d
    e = np.array((np.cos(np.radians(ang)), -np.sin(np.radians(ang)))); n = np.array((-e[1], e[0])) * d; p = np.array((x, y)); part(L, L.poly([p - e * 5 * z - n * 1.7 * z, p - e * 5 * z + n * 1.7 * z, p + e * 27 * z + n * 1.4 * z, p + e * 27 * z - n * 1.4 * z]), 'wood', 5); tone(L, L.line([tuple(p), tuple(p + e * 24 * z)], 1), 6); h = p + e * 28 * z
    k = part(L, L.poly([h - e * 3.6 * z - n * 5 * z, h - e * 3.6 * z + n * 9 * z, h + e * 3.6 * z + n * 9 * z, h + e * 3 * z - n * 5 * z, h - n * 11 * z + e * 2 * z]), 'metal', 5); tone(L, k & ~sh(k, 1, 2), 7); tone(L, k & ~sh(k, 0, -2), 3); return h + n * 10 * z
def old_man(L, x, y, d=1, near=(6, 28), far=(12, 26), lean=15, nod=0, z=1.3, tool=None, open_=False, k=None, eye=0):
    """whole figure into Layer L, soles at (x, y), looks to d. near, far = wrist seen from its shoulder (forward, down) in units; tool = angle of a hammer in his near hand (90 up, 0 the way he looks); nod = head down; k 0..8 = a shuffling step (26 units a round); eye 1 = shut. -> dict of screen points"""
    U = lambda a, b: (x + d * a * z, y - b * z); A_ = lambda q: (q[0] * z * d + x, y - q[1] * z); hip = np.array((-2., 46.)); a = np.radians(lean); nk = hip + 46 * np.array((np.sin(a), np.cos(a))); sg = np.sin((k or 0) / 8 * 2 * np.pi); cs = np.cos((k or 0) / 8 * 2 * np.pi)
    fx = (-6, 7) if k is None else (6.5 * cs, -6.5 * cs); fl = (0, 0) if k is None else (2.5 * max(0, -sg), 2.5 * max(0, sg)); J = {}
    def arm(s, w, n, dn=0):
        sp = nk + np.array((-6 if s == 'n' else 7, -9)); w = sp + np.array((w[0], -w[1])); e, w = S._bend(sp, w, 18, 17, -1 if True else 1); m = e + (w - e) * .25; wren._limb(L, [A_(sp), A_(e), A_(m)], 12 * z, 9.6 * z, 'white', n); wren._limb(L, [A_(m), A_(w)], 6.6 * z, 5.4 * z, 'skin', n + 1); c = part(L, L.ell(*A_(m), 5.6 * z, 4.4 * z), 'white', n + 1); step(L, c & ~sh(c, 0, -2), -1)
        v = (w - e) / max(1e-6, np.hypot(*(w - e))); h = w + v * 5; J[s] = A_(h); J[s + 'w'] = A_(w)
        if tool is not None and s == 'n': J['hit'] = hammer(L, *J[s], tool if d > 0 else 180 - tool, z, d * (1 if abs(tool) <= 200 else -1))
        if open_ and s == 'n':
            u = np.array((-v[1], v[0])); q = L.ell(*A_(h), 5 * z, 5 * z); q |= np.any([L.line([A_(h + u * o * .7), A_(h + u * o * 1.5 + v * l)], round(2.6 * z)) for o, l in ((-3.4, 9), (-1.1, 11), (1.2, 10.5), (3.4, 9))], 0) | L.line([A_(h), A_(h + u * 7 + v * 3)], round(2.6 * z)); part(L, q, 'skin', n + 2)
        else: q = part(L, L.ell(*A_(h), 5.6 * z, 5.2 * z), 'skin', n + 2); [step(L, q & L.line([A_(h + (o, 1)), A_(h + (o + 1, -5))], 1), -1) for o in (-2, 1, 4)]; tone(L, q & ~sh(q, 0, -2), n)
    arm('f', far, 2)
    for i in (1, 0):   # trousers, slippers
        f = np.array((fx[i] + 0., 7 + fl[i])); h = hip + (3 if i else -3, 0); kn, f = S._bend(h, f, 20.5, 20.5, 1); _slipper(L, *A_(f), (fl[i] * 6), d, z, 5 - i); q = wren._limb(L, [A_(h), A_(kn), A_(f + (0, 1))], 15 * z, 10.5 * z, 'wood2', 4 - i); step(L, q & L.line([A_(kn + (-5, -4)), A_(kn + (4, -2))], 1), -1)
    P = lambda u, v: A_(hip + (nk - hip) * v + np.array((u, 0)))   # body: knitted waistcoat with a round belly
    sk = part(L, L.poly([P(-12, .92), P(-7, 1.05), P(8, 1.05), P(13, .9), P(12, .1), P(-13, .1)]), 'white', 3); k_ = part(L, L.poly([P(-12, .86), P(-6, 1.03), P(4, 1.0), P(9, .74), P(16, .42), P(15, .1), P(12, -.13), P(-14, -.13), P(-14, .4)]), 'grass', 4)
    lo = L.poly([P(-20, 1.1), P(-7, 1.1), P(-8, .5), P(-9, -.3), P(-20, -.3)]); hi = L.poly([P(6, 1.1), P(22, 1.1), P(22, -.3), P(8, -.3), P(10, .4)]); tone(L, k_ & lo, 3); tone(L, k_ & hi, 5); step(L, k_ & ((L.xx.astype(int) % 4 == 0) & (L.yy.astype(int) % 4 < 2) | ((L.xx.astype(int) + 2) % 4 == 0) & ((L.yy.astype(int) + 2) % 4 < 2)), -1)
    r = k_ & L.poly([P(-20, .0), P(20, .0), P(20, -.2), P(-20, -.2)]); step(L, r & (L.xx.astype(int) % 3 == 0), -1); step(L, r & ~sh(r, 0, 1), -2)
    for v in (.62, .42, .22, .04): q = P(9.5 + 2.5 * np.sin(v * 3), v); L.put(L.ell(*q, 1.5 * z, 1.5 * z), 'wood', sn(6))
    h = nk + np.array((6, 13 - nod)); C = lambda u, v: A_(h + np.array((u, v))); q = lambda pts: L.poly([C(*w) for w in pts])   # head, three quarters
    part(L, L.poly([A_(nk + (-6, -3)), A_(nk + (6, -4)), C(5, -8), C(-7, -6)]), 'skin', 4); part(L, L.poly([A_(nk + (-9, 1)), A_(nk + (1, -5)), A_(nk + (9, -3)), A_(nk + (8, 3)), A_(nk + (-6, 6))]), 'white', 4)
    f = part(L, q([(-10, 9), (-12, 2), (-9, -6), (-4, -12), (4, -14), (10, -12), (12, -6), (12.5, 2), (11, 9), (6, 14.5), (-3, 15.5)]), 'skin', 5); tone(L, f & q([(4, -20), (16, -20), (16, 20), (5, 20), (3, 6), (6, -2)]), 6); tone(L, f & q([(-14, 6), (-7, 4), (-6, -8), (0, -15), (-14, -15)]), 4); tone(L, f & q([(2, 10), (8, 9), (6, 13), (1, 14)]), 7)
    part(L, L.ell(*C(-6, -1), 3 * z, 4.4 * z), 'skin', 4); tone(L, L.ell(*C(-6, -1), 1.5 * z, 2.6 * z), 3)
    for w in ([(-12, 10), (-7, 9), (-6, 4), (-9, 1), (-10, -5), (-14, -3), (-15, 4)], [(-9, 12), (-3, 13), (-7, 6), (-12, 6)]): q2 = part(L, q(w), 'white', 5); tone(L, q2 & ~sh(q2, 0, -2), 4)
    q2 = L.poly([C(*w) for w in ((-9, 13), (-2, 17), (6, 15.5), (7, 14), (-2, 14.6), (-9, 11))]); L.put(q2, 'white', sn(6))
    n_ = part(L, q([(9, 2), (13, -1), (16.5, -5), (14, -7.5), (9, -6)]), 'skin', 6); tone(L, n_ & ~sh(n_, 0, -2), 4)
    for u in (4, 11): L.put(L.ell(*C(u, .6 if not eye else 0), 1.5 * z, 1.9 * z if not eye else .6 * z), 'void', sn(2))
    for u, w in ((3.6, 3.6), (10.4, 2.6)): L.put(L.poly([C(u - w, 3), C(u, 4.8), C(u + w, 3.4), C(u + w, 5.4), C(u, 6.6), C(u - w, 5)]), 'white', sn(6))
    m = part(L, q([(1, -7), (8, -5.6), (14, -7), (16, -11), (12, -10.4), (8, -10.6), (2, -11.6), (-1, -10)]), 'white', 5); tone(L, m & ~sh(m, 0, 2), 6); tone(L, m & ~sh(m, 0, -2), 3)
    arm('n', near, 3); J['head'] = C(0, 0); J['neck'] = A_(nk); return J
@lru_cache(300)
def girl(la=20, ra=20, z=1., bow=True, tilt=0, legs=6):   # HIS shadow: his granddaughter, about seven, a ribbon in her hair. la = arm on screen right, ra = on screen left, degrees from hanging to straight up. -> sprite, 92 px tall at z = 1
    L = Layer(160, 160); X, G = 80, 140; C = lambda a, b, r, r2=None: L.ell(X + a, G - b, r, r2 or r); P = lambda *p: L.poly([(X + a, G - b) for a, b in p]); limb = lambda pts, w: np.any([L.line([(X + a, G - b) for a, b in (u, v)], round(w * 2)) | C(*u, w) | C(*v, w) for u, v in zip(pts, pts[1:])], 0); T = tilt
    m = C(T, 70, 12.5, 13.5) | C(T, 73, 14.5, 13) | P((T - 14, 74), (T - 17, 56), (T - 8, 59), (T + 8, 59), (T + 17, 56), (T + 14, 74)) | P((-3, 62), (3, 62), (4, 52), (-4, 52)) | P((-9, 54), (9, 54), (10, 42), (21, 21), (13, 19), (5, 21), (-4, 19), (-12, 21), (-21, 21), (-10, 42))
    if bow:   # tied on the side of her head: two round loops, a knot, two long ends
        r0 = np.radians(-16); Q = lambda u, v: (T + 5 + u * np.cos(r0) - v * np.sin(r0), 89 + u * np.sin(r0) + v * np.cos(r0)); m |= C(*Q(0, 0), 3.6)
        for sd in (-1, 1): m |= P(*[Q(sd * u, v) for u, v in ((0, 1.6), (6, 7), (12, 10), (18, 10), (21, 6), (21.5, 0), (20, -6), (16, -8), (9, -6), (0, -1.6))]); m &= ~P(*[Q(sd * u, v) for u, v in ((7, 1.8), (15, 4), (16, 0), (13, -2.4))])
        m |= P(Q(1, 0), Q(16, -20), Q(22, -17), Q(25, -24), Q(17, -30), Q(4, -8))
    for sd, a in ((1, la), (-1, ra)):
        r, r2 = np.radians(a), np.radians(a * 1.12 + 5); u = (sd * 8.5, 51); e = (u[0] + sd * 13 * np.sin(r), u[1] - 13 * np.cos(r)); w = (e[0] + sd * 12 * np.sin(r2), e[1] - 12 * np.cos(r2)); m |= limb([u, e, w], 2.7) | C(w[0] + sd * 2.5 * np.sin(r2), w[1] - 2.5 * np.cos(r2), 3.6)
        m |= limb([(sd * 5, 22), (sd * legs, 4)], 2.8) | P((sd * (legs - 4), 0), (sd * (legs + 8), 0), (sd * (legs + 6), 5), (sd * (legs - 3), 7))
    ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0)); c = m[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]; h, w = c.shape
    return np.asarray(Image.fromarray(c.astype(np.uint8) * 255).resize((max(1, round(w * z)), max(1, round(h * z))), Image.BILINEAR)) > 127, round((xs[0] - PAD - X) * z), round((ys[0] - PAD - G) * z)
# ---------------------------------------------------------------- the set
def coat(L, x, y, s, kind):   # one coat on its hook at (x, y), s = size (1: a man's coat 100 px long)
    q = lambda *p: L.poly([(x + a * s, y + b * s) for a, b in p]); ln = lambda *p: lock(L, [(x + a * s, y + b * s) for a, b in p], 4 * s, .3, .6)
    mat, n, h, w = dict(child=('paper', 5, 62, .72), soldier=('grass', 4, 106, 1.), postman=('jean', 4, 98, 1.), red=('red', 4, 74, .92), lady=('plum', 5, 92, .9), grey=('white', 3, 108, 1.), tweed=('wood2', 5, 90, 1.05), rain=('metal', 5, 70, .74), black=('coat', 6, 112, 1.), work=('sky', 5, 84, 1.), cream=('paper', 6, 88, .86))[kind]
    k = part(L, q((-5 * w, 3), (5 * w, 3), (17 * w, 12), (20 * w, h * .55), (22 * w, h), (-22 * w, h), (-20 * w, h * .55), (-17 * w, 12)), mat, n); r = np.random.default_rng(len(kind) + h)
    tone(L, k & q((-30, 0), (-9 * w, 6), (-11 * w, h * .6), (-9 * w, h + 4), (-30, h + 4)), n - 1); tone(L, k & q((8 * w, 8), (30, 8), (30, h + 4), (13 * w, h + 4), (11 * w, h * .5)), min(7, n + 1))
    for i in range(4): u = (-14 + 9 * i + r.uniform(-2, 2)) * w; f = ln((u * .7, h * .45), (u, h * .72), (u * 1.05, h * .98)) & k; step(L, f, -1); step(L, sh(f, 2, 0) & ~f & k, 1)
    for sd in (-1, 1):   # empty sleeves
        z_ = part(L, q((sd * 12 * w, 10), (sd * 18 * w, 13), (sd * 25 * w, h * .4), (sd * 25 * w, h * .66), (sd * 17 * w, h * .67), (sd * 17 * w, h * .42)), mat, n - (sd < 0)); tone(L, z_ & ~sh(z_, -2, 0) if sd > 0 else z_ & ~sh(z_, 0, -3), n + (1 if sd > 0 else -1) if n < 7 else n)
        f = ln((sd * 23 * w, h * .4), (sd * 19 * w, h * .45)) & z_; step(L, f, -1)
    step(L, k & L.line([(x, y + 14 * s), (x + 1, y + h * s)], 1), -2)
    c = part(L, q((-7 * w, 1), (0, 5), (7 * w, 1), (11 * w, 10), (3 * w, 19), (0, 13), (-3 * w, 19), (-11 * w, 10)), mat, min(7, n + 1)); tone(L, c & ~sh(c, 0, -2), n - 1)
    bt = lambda m_, v: [part(L, L.ell(x + 5 * s, y + b_ * s, 1.9 * s, 1.9 * s), m_, v) for b_ in np.arange(24, h * .75, 15)]
    if kind == 'soldier':
        bt('metal', 7); [part(L, q((sd * 9, 9), (sd * 18, 12), (sd * 18, 16), (sd * 9, 13)), 'metal', 6) for sd in (-1, 1)]; part(L, q((-21, 54), (21, 54), (21, 60), (-21, 60)), 'wood2', 3); part(L, q((-3, 53), (4, 53), (4, 61), (-3, 61)), 'metal', 7)
        part(L, q((-13, -8), (13, -8), (17, -1), (-13, 0)), 'grass', 3); part(L, q((-15, -16), (0, -19), (15, -16), (13, -7), (-13, -7)), 'grass', 5); part(L, L.ell(x + 1 * s, y - 11 * s, 2.6 * s, 2.6 * s), 'metal', 7)
    elif kind == 'postman':
        bt('metal', 6); [tone(L, q((sd * 17, 60), (sd * 25, 60), (sd * 25, 62), (sd * 17, 62)), 5, 'red') for sd in (-1, 1)]; part(L, q((-12, 3), (-8, 2), (15, 56), (11, 58)), 'wood', 4); g = part(L, q((0, 54), (27, 52), (28, 80), (1, 82)), 'wood', 5); part(L, q((-1, 53), (28, 51), (27, 66), (14, 70), (1, 67)), 'wood', 4); part(L, L.ell(x + 14 * s, y + 68 * s, 2 * s, 2 * s), 'metal', 7)
        part(L, q((3, 54), (12, 45), (17, 53)), 'white', 6); part(L, q((13, 53), (19, 43), (24, 52)), 'paper', 6); part(L, q((-15, -7), (14, -7), (18, -1), (-13, 0)), 'coat', 4); part(L, q((-14, -15), (0, -18), (14, -15), (13, -7), (-13, -7)), 'jean', 5); part(L, q((-3, -14), (4, -14), (3, -8), (-2, -8)), 'metal', 7)
    elif kind == 'red':
        wren.fur(L, [(x - 15 * s, y + 13 * s), (x - 8 * s, y + 3 * s), (x + 1 * s, y), (x + 9 * s, y + 3 * s), (x + 16 * s, y + 13 * s)], 10 * s, 5, lambda a, b: 4 + 1.4 * (a > x), 5, 2.2); bt('metal', 6); [wren.cuff(L, x + sd * 21 * w * s, y + h * .67 * s, 6 * s, 3.4 * s, 5) for sd in (-1, 1)]
    elif kind == 'child':
        for b_ in (22, 34, 46): part(L, q((-5, b_), (5, b_ - 1), (5, b_ + 2), (-5, b_ + 3)), 'wood', 4)
        part(L, q((-8, 0), (0, -6), (8, 0), (9, 9), (0, 14), (-9, 9)), 'paper', 6); part(L, q((14, 40), (20, 40), (20, 50), (16, 54), (12, 48)), 'red', 5); L.put(L.line([(x + 16 * s, y + 20 * s), (x + 16 * s, y + 42 * s)], 1), 'red', sn(4))   # a mitten on its string
    elif kind == 'lady': bt('coat', 5); part(L, q((-9, 8), (-3, 4), (3, 26), (6, 52), (0, 53), (-4, 28)), 'glow', 3)
    elif kind == 'work': part(L, q((4, 30), (13, 30), (13, 42), (4, 42)), 'sky', 6); bt('white', 6)
    elif kind == 'rain': part(L, q((-9, 0), (0, -8), (9, 0), (10, 8), (0, 13), (-10, 8)), 'metal', 6)
    elif kind == 'tweed': step(L, k & ((L.xx + L.yy).astype(int) % 5 == 0), 1); bt('wood', 4)
    else: bt('coat', 3)
COATS = 'grey lady child soldier tweed rain postman work cream black red'.split()   # eleven
def slippers(L, x, y, s):   # the only pair in the house besides his own: a little girl's, with a bow on each
    for sx, dy, n in ((3, -6, 3), (0, 0, 4)):
        q = lambda *p: L.poly([(x + (a + sx) * s, y + (b + dy) * s) for a, b in p]); k = part(L, q((-11, -4), (-5, -6), (4, -4), (12, 0), (14, 4), (12, 7), (-11, 7)), 'plum', n); tone(L, k & q((-11, 5), (15, 5), (15, 8), (-11, 8)), 2); tone(L, k & ~sh(k, 0, 1), n + 1); L.put(q((-9, -3.6), (-5, -4.8), (1, -3.4), (-1, -1), (-8, -1)), 'void', sn(3))
        [part(L, q((5, -2), (5 + a, -7), (5 + a * 1.1, -1)), 'red', 4 if a > 0 else 3) for a in (-5, 5)]; L.put(L.ell(x + (5 + sx) * s, y + (dy - 2) * s, 1.5 * s, 1.5 * s), 'red', sn(5))
def hooks(L, x0, x1, y, step_, s): k = L.rect(x0, y - 9 * s, x1 - x0, 11 * s); L.put(k, 'wood', np.clip(.44 + .06 * streaks(L.m.shape, 3), 0, 1)); L.rim(k, 0, -1, .2, -.25); [part(L, lock(L, [(x, y - 5 * s), (x, y + 1 * s), (x + 4 * s, y + 2 * s), (x + 5 * s, y - 2 * s)], 2.4 * s, 1), 'metal', 6) for x in np.arange(x0 + step_ / 2, x1, step_)]
def wall(L, w, foot, seed=2):   # old plaster above, painted boards below, floor boards in front
    n1, n2 = blobs(L.m.shape, seed, 34, 3), blobs(L.m.shape, seed + 1, 6, 2); k = L.rect(-PAD, -PAD, w + 2 * PAD, foot + PAD); L.put(k, 'paper', np.clip(.50 + .07 * n1 + .04 * n2, 0, 1)); st = k & (n1 + .4 * n2 > .95); L.add(st, -.10); L.add(k & (L.yy < 24), np.clip((L.yy - 24) / 160, -.25, 0))
    for x, y, p in ((130, 0, ((0, 0), (8, 14), (3, 30), (12, 44))), (430, 10, ((0, 0), (-9, 18), (-4, 34))), (640, 0, ((0, 0), (6, 10), (14, 34)))): q = L.line([(x + a, y + b) for a, b in p], 1); L.add(q, -.2); L.add(sh(q, 1, 0) & ~q, .08)
    y0 = foot - 62
    for i, x in enumerate(range(-PAD, w + PAD, 15)): plank(L, x, y0, 15, 62, 'roof', .44 + .02 * (i % 3), 40 + i % 9, vert=True)
    q = L.rect(-PAD, y0 - 5, w + 2 * PAD, 6); L.put(q, 'roof', .60); L.rim(q, 0, -1, .16, -.3); q = L.rect(-PAD, foot - 9, w + 2 * PAD, 9); L.put(q, 'roof', .36); L.rim(q, 0, -1, .2, -.2); floor(L, w, foot)
def floor(L, w, foot):
    k = L.yy >= foot; z = np.maximum(.1, (L.yy - foot + 30) / 30); u = (L.xx - w / 2) / z / 26 + 50; c = np.floor(u); f = u - c; g = streaks(L.m.shape, 9, 6, 30, keep=.4); h_ = np.modf(np.abs(np.sin(c * 12.99) * 4375.8))[0]; L.put(k, 'wood', np.clip(.40 + .09 * (h_ - .5) + .05 * g, 0, 1)); L.add(k & (f < .05 / 1), -.2); L.add(k & (f > .05) & (f < .1), .07)
    j = np.modf((L.yy - foot) / 31. + h_ * 1.7)[0]; L.add(k & (j < .035), -.18); L.add(k & (L.yy < foot + 7), -.14)
def window(L, x, y, w, h, boards=()):   # the night behind it, boards nailed across
    q = L.rect(x - 7, y - 7, w + 14, h + 14); L.put(q, 'wood2', .60); L.rim(q, -1, -1, .16, -.24); L.rim(L.rect(x - 1, y - 1, w + 2, h + 2), 1, 1, .1, -.2); k = L.rect(x, y, w, h); L.put(k, 'sky', .56 - .001 * (L.yy - y), .56 - .001 * (L.yy - y)); L.put(L.rect(x + w // 2 - 2, y, 4, h), 'wood2', .3); L.put(L.rect(x - 11, y + h + 7, w + 22, 6), 'wood2', .66); L.add(L.rect(x - 11, y + h + 12, w + 22, 1), -.3)
    for i, b in enumerate(boards): board(L, *b, seed=60 + i)
def board(L, x0, y0, x1, y1, h=15, seed=60, nails=(1, 1)):   # one board from (x0, y0) to (x1, y1) = middle line, with its shadow on whatever is behind
    v = np.array((x1 - x0, y1 - y0), float); v /= np.hypot(*v); n = np.array((-v[1], v[0])) * h / 2; a, b = np.array((x0, y0)), np.array((x1, y1)); r = np.random.default_rng(seed); j = lambda: r.uniform(-2, 2)
    k = L.poly([a - n + v * j(), b - n + v * j(), b + n + v * j(), a + n + v * j()]); q = sh(k, -2, 4) & ~k; L.add(q, -.22); L.e[q] *= .5; g = streaks(L.m.shape, seed, 5, 24, keep=.35); L.put(grow(k) & ~k, 'void', sn(2)); L.put(k, 'wood', np.clip(.50 + .03 * (seed % 3) + .08 * g, 0, 1)); L.add(k & ~sh(k, 0, 1), .16); L.add(k & ~sh(k, 0, -1), -.2)
    kn = L.ell(*(a + (b - a) * r.uniform(.3, .7)), 4, 2.4) & k; L.add(kn, -.16)
    for e, d_, on in ((a, 1, nails[0]), (b, -1, nails[1])):
        if on: [L.put(L.ell(*(e + v * d_ * 6 + n * o), 1.6, 1.6), 'metal', .8) for o in (-.45, .45)]
def door(L, x, y, w, h, open_=()):   # solid, five old planks, two iron bands, a bolt and a letter box
    q = L.rect(x - 9, y - 9, w + 18, h + 9); L.put(q, 'wood2', .56); L.rim(q, -1, -1, .18, -.24)
    for i in range(5): plank(L, x + i * w // 5, y, w // 5 + 1, h, 'wood', .52 + .025 * (i % 3), 20 + i, vert=True)
    L.add(L.rect(x, y, 3, h) | L.rect(x, y, w, 3), -.2)
    for v in (.14, .80): b = L.rect(x + w * .2, y + h * v, w * .8, 8); L.put(b, 'metal', .5); L.rim(b, 0, -1, .2, -.24); [L.put(L.ell(x + w * u, y + h * v + 4, 1.8, 1.8), 'metal', .8) for u in (.26, .48, .7, .92)]
    part(L, L.ell(x + 12, y + h * .53, 5, 5), 'metal', 6); L.put(L.rect(x + 9, y + h * .53 + 8, 7, 9), 'metal', .4); L.put(L.ell(x + 12.5, y + h * .53 + 12, 1.4, 2), 'void', .2)
    for v in (.36, .66): b = L.rect(x + 3 + 16 * (v in open_), y + h * v, 27, 5); L.put(b, 'metal', .6); L.rim(b, 0, -1, .2, -.24); L.put(L.rect(x - 7, y + h * v - 3, 8, 11), 'metal', .46)
FOOT, SOLE = 212, 244                                # foot of the back wall, row the soles stand on
WX, WY, WW, WH = 160, 52, 150, 88                     # window
DX, DW = 472, 108                                    # door
BOARDS = ((144, 62, 326, 58), (146, 84, 324, 88), (140, 133, 330, 128))
@cached
def _room(n=3):   # n boards are up already
    L = Layer(1100, 270); wall(L, 1100, FOOT); window(L, WX, WY, WW, WH, BOARDS[:n])
    q = L.rect(350, 66, 92, 5); L.put(q, 'wood', .58); L.rim(q, 0, -1, .2, -.24); L.add(L.rect(350, 71, 92, 6), -.16)   # a shelf: jars, a clock, one photograph turned to the wall
    for x, w, h, m, v in ((354, 11, 17, 'metal', 4), (368, 9, 13, 'plum', 5), (380, 12, 20, 'white', 4), (418, 9, 15, 'glow', 3), (430, 9, 12, 'roof', 5)): k = part(L, L.rect(x, 66 - h, w, h), m, v); tone(L, k & (L.xx > x + w * .6), v + 1); tone(L, k & (L.yy < 66 - h + 3), v - 1)
    k = part(L, L.rect(397, 44, 16, 22), 'wood', 4); tone(L, k & L.rect(400, 47, 10, 16), 3)
    for x, r_ in ((362, 10), (386, 13)): L.put(L.rect(x, 77, 1, 7), 'metal', .5); k = part(L, L.ell(x, 92, r_ * .5, r_ * .5) | L.rect(x - 1.5, 90, 3, 10), 'metal', 4); tone(L, k & ~sh(k, 1, 1), 6)
    k = L.rect(445, 104, 13, 17); part(L, k, 'white', 4); L.rim(k, -1, -1, .2, -.2); part(L, L.rect(449, 109, 5, 8), 'coat', 5)   # the switch, and a wire up from it
    L.put(L.rect(451, -PAD, 2, 104 + PAD), 'coat', .5); door(L, DX, 22, DW, FOOT - 22)
    hooks(L, 600, 1096, 66, 45, 1.); [coat(L, 622 + 45 * i, 68, .92, k) for i, k in enumerate(COATS)]; slippers(L, 816, FOOT + 9, 1.1); return L
@lru_cache(8)
def room(n=3): return _room(n)
@cached
def _table():   # its near edge, and on it the tin with the candle, a tin plate leaning in front of the flame's right side
    L = Layer(); k = L.poly([(-30, 226), (150, 226), (186, 300), (-30, 300)]); L.put(k, 'wood', np.clip(.52 + .07 * streaks(L.m.shape, 71, 8, 40), 0, 1)); L.add(k & (L.yy < 228), .12); return L
def candle(L, x, y, s=1.):   # tin and candle, foot at (x, y); wick at (x, y - 31 s)
    k = part(L, L.rect(x - 9 * s, y - 20 * s, 18 * s, 20 * s) | L.ell(x, y, 9 * s, 2.5 * s), 'metal', 4); tone(L, k & (np.abs(L.xx - x + 3 * s) < 2 * s), 6); tone(L, k & (L.xx > x + 5 * s), 3); [step(L, k & L.rect(x - 20 * s, y - v * s, 40 * s, 1), -1) for v in (5, 10, 15)]
    r = part(L, L.ell(x, y - 20 * s, 9 * s, 2.6 * s), 'metal', 6); L.put(L.ell(x, y - 20 * s, 7 * s, 1.6 * s), 'void', .3); c = part(L, L.rect(x - 3.4 * s, y - 28 * s, 7 * s, 9 * s), 'paper', 6); tone(L, c & (L.yy < y - 25 * s), 7); L.put(L.line([(x, y - 28 * s), (x, y - 31 * s)], max(1, round(s))), 'void', .3)
def flame(img, x, y, t, s=1., a=1.):   # the flame itself, standing on its wick at (x, y); a = how strong its halo is
    f = flick(t); w = 1.1 * np.sin(t * 7) * s; v = (y - YY) / (15 * s * (.9 + .25 * (f - .9) * 5)); u = (XX - x - w * np.clip(v, 0, 1) ** 2 * 2) / (3.6 * s); q = np.clip(v, 0, 1); r = np.sin(np.pi * np.minimum(1, q ** .62 * 1.0)) ; k = (v > -.05) & (v < 1) & (np.abs(u) < np.maximum(r, .12)); img = img.copy()
    img[k] = (255, 186, 70); img[k & (np.abs(u) < r * .62) & (v < .72)] = (255, 236, 160); img[k & (np.abs(u) < r * .3) & (v < .16)] = (120, 130, 190); return V.lamp(img, int(x), int(y - 6 * s), 40, .30 * a * f, max(1, int(2 * s)), t, cone=0, h=max(2, int(9 * s)))
def plate(L, x, y, r, sq=.28): k = part(L, L.ell(x, y, r * sq, r), 'metal', 5); tone(L, k & L.ell(x - r * .06, y, r * sq * .74, r * .8), 4); tone(L, k & ~sh(k, 1, 0), 7); return k
# ---------------------------------------------------------------- scene 5
CAND = np.array((0, 0))
def scene(t, cx, n=3, figs=(), lx=90, ly=170, a=1., shade=None, amb=.30, cy=0, L=None):   # the kitchen by candle light: set, then whoever stands in it
    f = flick(t); Ls = [(lx, ly, 380, 250, 1.05 * a * f)]; img = view(L or room(n), Ls, amb, cx, cy, shade)
    for F in figs: q = seen(F); img = darken(img, sh(q, 5, 3) & ~q, .35, 3.) if q.any() else img; img = fig(img, F, Ls, amb + .1)
    return img
def onfloor(img, *xs, y=SOLE, z=1.4): 
    for x in xs: img = V.contact(img, x, y - 1, 26 * z, 6, .5)
    return img
@lru_cache(4)
def tabletop(x, y, s): L = lift(_table(), 0, 0); candle(L, x, y, s); plate(L, x + 24 * s, y - 20 * s, 21 * s); return L
def c5_room(t, T, c):
    cut_ = min(2.3, .24 * T); V.begin()
    if t < cut_:   # the door is shut and bolted behind them
        k = ease(t / .7); F = Layer(); d = B.add(B.PANT, lean=-22 + 6 * np.sin(t * 5) * .4); old_man(F, 226, SOLE, -1, near=(30 - 8 * k * (t < .1), 14 if t < 1.1 else 14 + 18 * ease((t - 1.1) / .35) * (t < 1.7) + 16 * (t >= 1.7)), far=(10, 27), z=1.45, lean=17); put_wren(F, 352, SOLE + 1, B.key(-1, dead(B.P(0, 1 + .8 * np.sin(t * 5), 9, 0, 2, nh=(6, 20)), -1, 1)), 'scared' if t < 1. else 'alone', 1.35)
        img = scene(t, 330, figs=(F,), lx=430, ly=160, L=_unbolt(2 if t < .35 else 1 if t < 1.35 else 0)); L = lift(tabletop(110, 232, 1.3), 330, 0); img = lay(img, L, 1.05); img = flame(img, 440, 192, t, 1.3); return V.grade(dust(img, t, 420, 130))
    t -= cut_; w_ = c.word(17, 9) - cut_; k = go(t, w_ - .3, w_ + 1.4); br = round(1.2 * np.sin(t * 1.9)); x = 44 - 104 * k
    m = S.stamp(np.zeros((H, W), bool), girl(12 + 2 * np.sin(t * 1.9), 14, 2.45, False, round(1.5 * np.sin(t * 1.9 - .4))), 250 + x * .55 + 118 * k, 330 + br); f = flick(t); Ls = [(170, 190, 330, 260, .95 * f)]
    img = view(room(), [(150 + 130 * k, 170, 400, 260, 1.0 * f)], .28, 210 + 26 * k, -10, V.soft(m, 2.2), .8); bl = t % 3.4 > 3.25 or abs(t - w_) < .08; O = old_bust('shut' if bl else 'calm', -3 if t < w_ else 3 * (t > w_ + 2.2), 0, 'calm', 0, x, 4 + br, 0, -3 if t < w_ else 0, True)
    q = seen(O); img = darken(img, sh(q, 6, 3) & ~q, .3, 4.); img = fig(img, O, [(120, 160, 420, 330, .9 * f)], .30, rnd=9); return V.grade(dust(img, t, 160, 130))
HITS['c5_room'] = [('door shut', .02), ('bolt', lambda T, c: .35), ('bolt', lambda T, c: 1.35)]
@cached
def _unbolt(n): L = room().copy(); door(L, DX, 22, DW, FOOT - 22, (.36, .66)[:n] if n < 2 else (.36, .66)); return L
_unbolt = lru_cache(3)(_unbolt)
def blows(T, c): e = c.off(18); return [.45, 1.0, e + .55, e + 1.15, e + 1.75]
def swing(t, times):   # hammer: how far back (0 on the nail .. 1 lifted) and which blow landed last
    b = 0.
    for q in times:
        if q - .42 < t <= q: u = (t - q + .42) / .42; b = ease(u / .62) if u < .62 else 1 - ((u - .62) / .38) ** 2
        elif q < t < q + .12: b = .16 * np.sin((t - q) / .12 * np.pi)
    return b, sum(t >= q for q in times)
def hammering(F, b, x=372, nod=0, extra=0): return old_man(F, x, SOLE, -1, near=(20 - 10 * b, 27 - 29 * b), far=(33, 6), lean=15 - 6 * b, nod=nod, z=1.45, tool=88 + 62 * b)
def holding(t, press=0., look='look'):   # Wren: good hand and shoulder against the board, the other hand hangs
    return B.key(1, dead(B.P(4, 3 + .6 * np.sin(t * 2.1) + press, 13, 1, 0, (-13, 0, 0), (11, 0, 0), (21, -1), (3, 25), 1), 1, 1, sway=1.5 * np.sin(t * 1.6)))
def c5_board(t, T, c):
    V.begin(); bl = blows(T, c); b, n = swing(t, bl); hit = min([t - q for q in bl if t >= q] or [9]); j = 1 if hit < .07 else 0; L = Layer(); board(L, 138, 134 + j, 332, 128 + j, seed=62, nails=(0, 0)); p = 16 * (1 - n / 5.)   # the nail goes in, blow by blow
    q = L.line([(325, 129 + j), (326 + p, 128 + j)], 2); L.put(q, 'metal', .8); L.put(L.rect(326 + p, 125 + j, 2, 7), 'metal', .95); F = Layer(); J = hammering(F, b, 386 + p, nod=1); G = Layer(); put_wren(G, 112, SOLE + 1, holding(t, 1.5 * (hit < .1)), 'look' if t < c.on(18) or t > c.off(18) + .3 else 'right' if False else 'look', 1.35)
    img = view(room(2), [(250, 190, 380, 240, 1.05 * flick(t))], .30); Lt = [(250, 190, 380, 240, 1.0 * flick(t))]; img = onfloor(img, 112, 391); q = seen(L); img = darken(img, sh(q, -2, 5) & ~q, .5, 2.); img = fig(img, L, Lt, .35, rnd=4); img = fig(img, F, Lt, .4); img = fig(img, G, Lt, .4)
    if hit < .25:   # a little dust jumps from the board
        g = np.random.default_rng(n); 
        for u in range(9): x, y = int(300 + g.normal(0, 16) + g.normal(0, 60) * hit), int(138 + 90 * hit * g.random() + 200 * hit * hit); img[y:y + 1, x:x + 2] = (190, 150, 100)
    C = Layer(); candle(C, 246, 262, 1.5); plate(C, 214, 236, 30); plate(C, 282, 238, 0.1); img = lay(img, C, 1.); img = flame(img, 246, 216, t, 1.5, .8); return push(V.grade(dust(img, t, 250, 150, 200)), 1 + .05 * t / T, 240, 140)
HITS['c5_board'] = [('hammer', (lambda i: lambda T, c: blows(T, c)[i])(i)) for i in range(5)]
@cached
def _bigtable():   # table for the close shot: planks towards us, one nail standing upright in it
    L = Layer(); k = L.yy >= 210; L.put(k, 'wood', np.clip(.54 + .07 * streaks(L.m.shape, 71, 10, 60) + .05 * blobs(L.m.shape, 6, 20), 0, 1)); L.add(k & (L.yy < 212), .2); L.add(k & (np.abs(L.yy - 240) < .6), -.2); return L
def table_nail(L, x, y, h): part(L, L.rect(x - 1, y - h, 3, h), 'metal', 6); part(L, L.rect(x - 4, y - h - 2, 9, 3), 'metal', 7); tone(L, L.rect(x + 1, y - h, 1, h), 4)
def c5_wax(t, T, c):   # he shows it: the lower the light, the longer the shadow of a nail
    V.begin(); a, b = c.on(19), c.off(19); k = go(t, a + .1, a + 2.1); k = k + .05 * np.sin(t * 1.7) * (1 - k); y = 142 + 82 * k; s = 1.7; fx, fy = 180, y - 31 * s - 8; f = flick(t); nod = round(2 * go(t, b - 1.6, b - 1.1) * (1 - go(t, b - .9, b - .4))); lk = (-6 if t < a + 1.9 else 0); O = old_bust('shut' if 0 < t - (a + 2.0) < .13 else 'calm' if t < a + 2 else 'sad', lk, 3 if t < a + 1.9 else 0, 'calm' if t < a + 2 else 'up', c.mouth(19, t), 132, -52, nod, 0 if lk == 0 else -4, True)
    Ls = [(fx, fy, 420, 270, 1.05 * f)]; img = view(room(), Ls, .26, 330, -20); q = seen(O); img = darken(img, sh(q, 7, 2) & ~q, .35, 4.); img = fig(img, O, [(fx, fy + 20, 460, 320, 1. * f)], .28, rnd=9); D = _bigtable(); img = np.where(seen(D)[..., None], view(D, Ls, .30), img)
    nx, ny, nh = 112, 226, 27; h = ny - fy; ln = min(420, nh * (fx - nx) * 1.5 / max(4, h - nh)); X = nx - XX; w = 1.6 + X * .012; ed = np.abs(YY - ny - .5 + X * .035) < w; m = ed & (X >= 0) & (X < ln) | (np.abs(YY - ny - .5 + X * .035) < 5 + X * .02) & (X > ln - 7) & (X < ln + 2); img = darken(img, m, .82, .8)   # the nail's shadow with its head
    N = Layer(); table_nail(N, nx, ny, nh); img = fig(img, N, Ls, .4, rnd=3); img = V.contact(img, fx, 225, 30, 5, .5 * k); G = Layer(); candle(G, fx, y + 2, s); q = Layer(); old_hand(q, (fx + 70, y + 16), 168, .62, 1, GRIP, [(fx + 92, y * .8 + 56, 12), (300, y * .35 + 154, 15), (330, 226, 24)], sleeve=.62)
    img = fig(img, merge(q, G), Ls, .42, rnd=6); th = Layer(); wren.tube(th, [(fx + 44, y + 1, 8), (fx + 26, y - 5, 7.4), (fx + 9, y - 9, 6.4), (fx + 1, y - 10, 5)], 'skin', 5, 2.); img = fig(img, th, Ls, .42, rnd=4); img = flame(img, fx, y + 2 - 31 * s, t, s * 1.1); return V.grade(dust(img, t, fx - 20, 90, 160))
HITS['c5_wax'] = [('tin down', lambda T, c: c.on(19) + 2.1)]
GRIP = dict(t=[(8, 14, 11), (20, 24, 10)], i=[(48, 19, 9.4), (74, 20, 8.4), (96, 14, 7.4), (108, 6, 6)], m=[(52, 6, 9.4), (80, 5, 8.4), (102, 0, 7.4), (113, -6, 6)], r=[(48, -8, 9.2), (74, -12, 8.2), (95, -17, 7.2), (105, -22, 5.8)], p=[(40, -21, 8.6), (60, -30, 7.6), (76, -36, 6.6), (86, -40, 5.4)])
@lru_cache(60)
def _ohand(a, s, side, F, nails, over, palm):   # without its arm, once per shape: the slow part
    q = Layer(); wren._hand(q, (240, 135), a, s, side, dict(F), [(-600, -300, 5), (-620, -300, 5), (-640, -300, 5)], [(-600 + v, -300) for v in (0, 9, 18, 27, 36)], 7, nails, over, palm); q.m[q.m == MATS['red']] = 0; return q
def old_hand(L, o, a, s, side, F, arm, nails='imrpt', over='', palm=0, sleeve=.7):   # the old man's hand: Wren's hand drawing on a bare forearm arm = [(x, y, r)] from wrist to elbow and on; sleeve = where along it the rolled shirt begins
    o = (round(o[0]), round(o[1])); c_, z_ = np.cos(np.radians(a)), np.sin(np.radians(a)); P = lambda u, v: (o[0] + s * (u * c_ + side * v * z_), o[1] - s * (u * z_ - side * v * c_)); q = Layer(); P0 = (*P(-16, 0), 15.5 * s); pts = [P0, *arm]; e = np.array(wren.crv(pts, False, 24)); n = int(len(e) * sleeve)
    hnd = lift(_ohand(a, s, side, tuple((n_, tuple(map(tuple, v))) for n_, v in F.items()), nails, over, palm), round(o[0]) - 240, round(o[1]) - 135)
    f = wren.tube(q, pts, 'skin', 5, 1.6); [step(q, f & strand(q, [(e[i][0], e[i][1] + d), (e[i + 9][0], e[i + 9][1] + d + 1), (e[i + 18][0], e[i + 18][1] + d * .6)]), -1) for i, d in ((n // 5, -3), (n // 3, 4)) if i + 18 < len(e)]
    g = wren.tube(q, [tuple(v * (1, 1, 1.3)) for v in e[n::max(1, (len(e) - n) // 3)]] if len(e) - n > 4 else pts[-2:], 'white', 4, 1.6); r_ = e[n]; w = part(q, q.ell(r_[0], r_[1], r_[2] * .75, r_[2] * 1.4), 'white', 5); step(q, w & ~sh(w, 2, 0), 1)
    k = hnd.m > 0; X, Y = L.xx - o[0], o[1] - L.yy; u = (X * c_ + Y * z_) / s; v = side * (X * z_ - Y * c_) / s; seam = (hnd.m == MATS['void']) & (u < -8) & (np.abs(v) < 13); hnd.m[seam] = MATS['skin']; hnd.s[seam] = sn(4); q.m[k], q.s[k], q.e[k] = hnd.m[k], hnd.s[k], hnd.e[k]
    for u_, v_, w_ in ((30, 8, 2.6), (22, -9, 2.), (12, 4, 2.2), (38, -2, 1.7), (4, -8, 2.4)): step(q, q.ell(*P(u_, v_), w_ * s + .5, w_ * s) & (q.m == MATS['skin']), -1)   # age spots
    k = q.m > 0; L.m[k], L.s[k], L.e[k] = q.m[k], q.s[k], q.e[k]
@cached
def _coats():   # the same coats close by: eleven of them
    L = Layer(1010, 440); wall(L, 1010, 330, 12); hooks(L, 0, 1010, 40, 88, 1.8); [coat(L, 50 + 88 * i, 44, 1.75, k) for i, k in enumerate(COATS)]; slippers(L, 312, 362, 2.9); return L
@lru_cache(1)
def coats(): return _coats()
@lru_cache(1)
def _coatmask(): L = Layer(1010, 440); [coat(L, 50 + 88 * i, 44, 1.75, k) for i, k in enumerate(COATS)]; return L.m > 0
def coats_view(t, cx, cy, lx, ly):   # their shadows breathe on the wall behind them with the flame
    f = flick(t); c0 = np.s_[PAD + int(cy):PAD + int(cy) + H, PAD + int(cx):PAD + int(cx) + W]; m = _coatmask()[c0]; dx, dy = 9 + 2 * np.sin(t * 5.3), 7 + 1.5 * np.sin(t * 9.1); q = sh(m, round(dx), round(dy)) & ~m; return dust(view(coats(), [(lx, ly, 330, 240, 1.12 * f)], .27, cx, cy, V.soft(q, 1.5), .75), t, lx, ly)
def c5_coats(t, T, c):
    V.begin(); k = ease(np.clip((t - .25) / (T - 1.0), 0, 1)); return V.grade(coats_view(t, 90 + 438 * k, 14, 220 + 30 * k, 150))
def c5_family(t, T, c):
    V.begin(); f = flick(t); cu = (c.off(20) + c.on(21)) / 2 + .15
    if t < cu:   # Wren looks at the coats, then asks
        a = c.on(20); lk = 7 if t < a - .45 else 0 if t < a + 1.6 else 4; F = fear(t, lk, .15, c.mouth(20, t) if a - .05 < t < c.off(20) else None, 6 if lk == 7 else 0, -20, 0, a - .5); img = view(room(), [(400, 150, 360, 260, .95 * f)], .27, 60 + 7 * t / cu, -14); q = seen(F); img = darken(img, sh(q, -6, 3) & ~q, .3, 4.); return V.grade(fig(img, F, [(400, 150, 420, 300, .95 * f)], .30, rnd=9))
    a = c.on(21); u = t - cu; O = old_bust('half' if t < c.off(21) + .2 else 'calm', 0 if t < c.off(21) + .2 else -5, 3 if t < c.off(21) + .2 else 0, 'calm', c.mouth(21, t), 30, 6 + round(np.sin(t * 1.9)), 3 if t < c.off(21) + .2 else 0, 0, True); img = view(coats(), [(120, 150, 380, 260, .85 * f)], .24, 330 + 3 * u, 40); q = seen(O); img = darken(img, sh(q, 6, 3) & ~q, .35, 4.); return V.grade(fig(img, O, [(110, 160, 430, 320, .95 * f)], .30, rnd=9))
def c5_slippers(t, T, c): V.begin(); k = go(t, .2, .62 * T); return push(V.grade(coats_view(t, 100, 20 + 124 * k, 230, 170 - 20 * k)), 1 + .08 * go(t, .5 * T, T), 224, 220)
def c5_hush(t, T, c):   # three notes, two, one, none: both stand still; something goes past the slits, then two feet stop under the door
    V.begin(); f = flick(t) * (1 - .2 * go(t, 0, T)); R = room()
    if t < .56 * T:
        b = .72 * (1 - go(t, .20 * T, .34 * T)); u = (t / T - .24) / .28; Lt = [(250, 200, 380, 250, .95 * f)]; img = view(R, Lt, .30); sl = R.m[PAD:PAD + H, PAD:PAD + W] == MATS['sky']; d = np.zeros((H, W), bool)   # the blue between the boards goes black where he passes
        if -.2 < u < 1.3: S.stamp(d, S.whistler(.95, round(u * 10 % 8 * 4) / 4), round(60 + 330 * u), 306); img[sl & d] = (4, 7, 14)
        F, G = Layer(), Layer(); hammering(F, b, 391, nod=1); trn = t > .15 * T; put_wren(G, 112, SOLE + 1, B.key(1, dead(B.P(3 - 3 * trn, 3 + .5 * np.sin(t * 2.4), 9 - 5 * trn, 1, 0, (-13, 0, 0), (11, 0, 0), (12, 14) if trn else (21, -1), (3, 25), 1.5 * trn), 1, 1)), 'scared' if trn else 'look', 1.35)
        img = onfloor(img, 112, 391); img = fig(img, F, Lt, .4); img = fig(img, G, Lt, .4); C = Layer(); candle(C, 246, 262, 1.5); plate(C, 214, 236, 30); img = lay(img, C, 1.); img = flame(img, 246, 216, t, 1.4, .8); return push(V.grade(dust(img, t, 250, 150, 200)), 1 + .10 * ease(t / T / .56), 236, 100)
    v = t / T; cx = 322 + round(10 * (v - .56) / .44); x0 = DX - cx; Lt = [(60, 150, 420, 300, .85 * f), (x0 + 50, 205, 170, 70, .3 * f)]; img = view(R, Lt, .30, cx); g = (YY >= FOOT - 7) & (YY < FOOT) & (XX > x0 + 2) & (XX < x0 + DW - 2); img[g] = (74, 128, 160); shut = 0
    for x, a in ((30, ease((v - .64) / .03)), (72, ease((v - .76) / .03))): shut += a; img[g & (np.abs(XX - x0 - x - 1) < 13 * a)] = (4, 7, 14)
    img = V.air(img, .10 * (1 - .42 * shut) * np.clip(1 - np.hypot((XX - x0 - 54) / 90, (YY - FOOT - 6) / 22), 0, 1), np.array((.35, .65, 1.), np.float32))
    E = old_bust('wide' if v > .66 else 'half', -6, 0, 'up' if v > .66 else 'calm', 0, 132, 34 + round(np.sin(t * 1.6)), 0, -6, True); q = seen(E); img = darken(img, sh(q, 5, 3) & ~q, .35, 4.); img = fig(img, E, [(150, 130, 420, 330, .8 * f)], .26, rnd=9); return V.grade(dust(img, t, 120, 150, 200))
HITS['c5_hush'] = [('board creaks', .24), ('step outside', .30), ('step outside', .42), ('step stops', .65), ('step stops', .77)]
@cached
def _gapboards(y0, y1):   # two boards right in front of the lens, a crack between them
    L = Layer(); r = blobs((1, W + 2 * PAD), 5, 22, 2)[0] * 5 + blobs((1, W + 2 * PAD), 6, 5, 2)[0] * 1.6; a, b = y0 + r, y1 + np.roll(r, 90) * .8; k = (L.yy < a) | (L.yy > b); L.put(k, 'wood', np.clip(.34 + .10 * streaks(L.m.shape, 77, 14, 90, keep=.3) + .06 * blobs(L.m.shape, 8, 30), 0, 1))
    e = k & ((L.yy > a - 4) & (L.yy < a) | (L.yy < b + 3) & (L.yy > b)); L.add(e, -.2); L.add(k & (np.abs(L.yy - a + 5) < .8), .1)
    for x, y in ((84, y0 - 30), (398, y0 - 26), (90, y1 + 30), (392, y1 + 34)): L.put(L.ell(x, y, 5, 5), 'metal', .5); L.add(L.ell(x + 1, y + 1, 3.6, 3.6), -.15)
    return L
gapboards = lru_cache(4)(_gapboards)
def c5_crack(t, T, c):   # his eye at the crack, from outside: black boards, a strip of cold light on his face
    V.begin(); k = ease(t / .5); lk = -6 if t < .3 * T else 7 if t < .62 * T else 2; F = fear(t, lk, .8, None, 0, round(16 + 30 * (1 - k)), 4 + round(4 * (1 - k)), .30 * T); img = np.zeros((H, W, 3), np.uint8); img[:] = (6, 9, 16); img = fig(img, F, [(150, 150, 330, 240, .62)], .20 + .30 * k, rnd=9, top=.82)
    img = (img * np.array((.62, .82, 1.02))).clip(0, 255).astype(np.uint8); D = gapboards(108, 172); q = seen(D); img = darken(img, sh(q, 0, 9) & ~q, .75, 4.); return V.grade(np.where(q[..., None], view(D, [(150, 135, 300, 170, .55)], .42), img))
@lru_cache(400)
def shade(kind, k=0., z=1.):   # stolen shadows: 'woman' with a basket, 'boy', 'dog' (k 0..8 = it struggles). -> sprite like girl()
    L = Layer(200, 170); X, G = 100, 150; C = lambda a, b, r, r2=None: L.ell(X + a, G - b, r, r2 or r); P = lambda *p: L.poly([(X + a, G - b) for a, b in p]); limb = lambda pts, w: np.any([L.line([(X + a, G - b) for a, b in (u, v)], round(w * 2)) | C(*u, w) | C(*v, w) for u, v in zip(pts, pts[1:])], 0); q = np.sin(k / 8 * 2 * np.pi); r = np.cos(k / 8 * 2 * np.pi)
    if kind == 'woman':
        m = C(0, 100, 10, 12) | C(1, 113, 7, 6) | P((-4, 92), (4, 92), (5, 82), (-5, 82)) | P((-13, 84), (13, 84), (10, 58), (24, 16), (-24, 16), (-10, 58)) | limb([(-12, 80), (-20, 62), (-13, 48)], 3.6) | limb([(12, 80), (24, 66), (30, 54)], 3.6)
        m |= P((16, 50), (46, 50), (42, 32), (20, 32)) | C(24, 52, 4) | C(32, 54, 5) | C(39, 52, 4); h_ = C(31, 50, 15, 17) & ~C(31, 50, 12, 14) & (L.yy < G - 50); m |= h_ | limb([(-7, 20), (-8, 4)], 3) | limb([(7, 20), (8, 4)], 3) | P((-15, 0), (-4, 0), (-4, 6), (-12, 6)) | P((4, 0), (16, 0), (13, 6), (4, 6))
    elif kind == 'boy':
        m = C(0, 70, 11, 12) | P((-13, 76), (12, 76), (21, 72), (12, 71)) | C(0, 76, 12, 8) | P((-3, 60), (3, 60), (4, 52), (-4, 52)) | P((-10, 55), (10, 55), (11, 28), (-11, 28)) | limb([(-9, 52), (-20, 42), (-26, 50)], 3) | limb([(9, 52), (17, 40), (15, 28)], 3) | P((-11, 32), (11, 32), (12, 18), (2, 18), (0, 24), (-2, 18), (-12, 18)) | limb([(-7, 18), (-8, 4)], 2.6) | limb([(7, 18), (8, 4)], 2.6) | P((-16, 0), (-4, 0), (-4, 6), (-13, 6)) | P((4, 0), (17, 0), (14, 6), (4, 6))
        for a in (-1, 0, 1): m |= limb([(-26, 50), (-27 + a * 3, 56)], 1.2)
    else:
        m = P((-30, 40), (-10, 46), (16, 46), (28, 40), (26, 24), (8, 22), (-12, 27), (-27, 24)) | C(-24, 33, 10, 10) | C(20, 34, 12, 12); hd = (40 + 3 * r, 52 + 7 * q); m |= limb([(24, 38), (hd[0] - 4, hd[1] - 2)], 6.5) | C(*hd, 9, 8) | P((hd[0] + 4, hd[1] + 5), (hd[0] + 21, hd[1] - 1), (hd[0] + 20, hd[1] - 6), (hd[0] + 3, hd[1] - 7)) | P((hd[0] - 7, hd[1] + 4), (hd[0] - 2, hd[1] + 5), (hd[0] - 9, hd[1] + 17)) | P((hd[0] - 1, hd[1] + 5), (hd[0] + 4, hd[1] + 5), (hd[0] + 2, hd[1] + 17))
        m |= limb([(-30, 38), (-42, 46 + 8 * r), (-50, 54 + 14 * r)], 2.6)
        for x, o in ((-26, 0), (-18, 3), (16, 1.6), (24, 4.6)): u = 10 * np.sin(k / 8 * 2 * np.pi + o); m |= limb([(x, 28), (x + u * .7 - 3, 15), (x + u * 1.4, 4)], 3) | C(x + u * 1.4 + 2, 3, 4.5, 3)
    ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0)); c = m[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]; h, w = c.shape; return np.asarray(Image.fromarray(c.astype(np.uint8) * 255).resize((max(1, round(w * z)), max(1, round(h * z))), Image.BILINEAR)) > 127, round((xs[0] - PAD - X) * z), round((ys[0] - PAD - G) * z)
def sack(L, x, y, s, wob=0., tip=0., li=1.):   # his sack on the ground at (x, y), bulging from the inside; tip 0..1 = it leans over and its mouth lies open to the right
    p = Wh.Pen(L, x, y, s, 1, (-.5, -.8), li); r = np.radians(-62 * tip); R = lambda u, v: np.array((u * np.cos(r) - (v - 10) * np.sin(r) + 14 * tip, max(1., u * np.sin(r) + (v - 10) * np.cos(r) + 10))); P = []
    for i in range(48): a = i / 48 * 2 * np.pi; q = 1 + .07 * np.sin(3 * a + 1 + wob * .7) + .05 * np.sin(5 * a + wob * 1.3) + .03 * np.sin(9 * a - wob); P.append(R(np.cos(a) * 52 * q * (1.1 - .18 * np.sin(a)), 58 + np.sin(a) * 60 * q))
    k = p.mask([P]); p.paint(k, 'wood2', .54, 20, .34, Wh._tex(L, 8, .07) + .05 * ((L.xx.astype(int) + L.yy.astype(int)) % 3 == 0))
    for i, (u, v) in enumerate(((-16, 70), (20, 44), (-20, 34))): h = p.mask((), [(R(u + 3 * np.sin(wob + i * 2), v + 2 * np.cos(wob * 1.3 + i)), 11 - 2 * i)]) & k; L.add(h & ~sh(h, 1, 2), .15); L.add(h & ~sh(h, -1, -2), -.16)
    for i in range(-3, 4): m = R(6 + 3 * i, 60 + i * 9); L.put(p.limb([m - (4, 0), m + (4, 2)], (.8, .8)) & k, 'coat', .3)
    p.paint(p.limb([R(0, 104), R(0, 124)], (18, 7 + 8 * tip)), 'wood2', .5, 7, .3, Wh._tex(L, 8, .07)); f = p.paint(p.limb([R(0, 124), R(2, 138)], (7 + 9 * tip, 11 + 10 * tip)), 'wood2', .44, 4)
    if tip > .3: L.put(p.limb([R(1, 134), R(2, 139)], (9 + 8 * tip, 9 + 9 * tip)), 'void', .3)
    return p.at(R(2, 136))
def night_street(t, cam, L, night=.44):   # the street outside by night light only; the wet stones carry the last of it
    i = town_street(cam, t, back=L, on=lambda n: 0., night=night).astype(float); k = np.ones((H, 1, 1)) * .72; k[KERB:] = 2.3; g = L.m[PAD:PAD + H, PAD:PAD + W] > 0; k = np.where(g[..., None], 1., k); return (i * k * np.array((.84, .97, 1.08))).clip(0, 255).astype(np.uint8)
town_street = street
def c5_sack(t, T, c):   # through the crack: the first time anybody sees him. He puts the sack down like a tired man, and empties it
    a, b, d = .30 * T, .43 * T, .60 * T; s = .68; x1 = 112; xw = x1 - 230 * (1 - min(1, t / a)); k = max(0., t / a) * 230 / (150 * s) * 8 % 8; put = ease((t - a) / (b - a)); L = Layer(); wob = t * 2.4; LT = (.4, -.9)
    if t < a: J = Wh.walk(L, xw, LINE, s, k, lean=36, sack=5 * np.sin(t * 3), light=LT, li=1.3)
    else:   # off his back, down in front of him; then a moment's rest, a hand on his knee; then he tips it
        rest = go(t, b, b + .5) * (1 - go(t, d - .5, d)); lean = 36 + 34 * put - 22 * rest + 4 * np.sin(t * 1.7) * rest; still = go(t, a, a + .5); sx, sy = x1 - 40 + (118 + 40) * put, LINE - 90 * (1 - put) * (1 - put) ; tip = go(t, d, d + .9); hx, hy = (sx - x1) / s + 6 * (1 - tip) + 40 * tip, 128 - 60 * tip
        if put < .55: sack(L, sx, sy, s, wob, 0, 1.25)
        Wh.walk(L, x1, LINE, s, 0., lean=lean, still=still, reach=(hx * 1. - 6, max(40, hy + 90 * (1 - put) - 6)), head=-16 * rest, load=False, light=LT, li=1.3, curl=.5, spread=.7)
        if put >= .55: sack(L, sx, sy, s, wob, tip, 1.25)
    outline(L); img = night_street(t, 1002, L)
    out = seen(L); img = np.where(out[..., None], img, (img * (1 + .75 * go(t, d + .3, d + 1.3) * np.exp(-((XX - 385) / 95) ** 2 - ((YY - 130) / 75) ** 2))[..., None]).clip(0, 255)).astype(np.uint8)   # moonlight on that wall
    for i, (kind, dx, w_) in enumerate((('boy', 48, 1), ('woman', 96, 1), ('dog', 168, 0))):   # what comes out: flat, dark, without a sound. It runs over the stones and stands up against the pale house, and one sees who it was
        a_ = d + .55 + .5 * i; u, up_ = go(t, a_, a_ + .75), go(t, a_ + .5, a_ + 1.35)
        if u <= 0: continue
        X = x1 + 176 + dx; q = shade(kind, round(t * 6) % 8 if kind == 'dog' else 0); q = q[0] > 0; rows, cols = np.flatnonzero(q.any(1)), np.flatnonzero(q.any(0)); q = q[rows[0]:rows[-1] + 1, cols[0]:cols[-1] + 1]; h_, b_ = q.shape; foot = KERB + 1; hh = max(1., 1.06 * h_ * up_); m = np.zeros((H, W), bool)
        v, x_ = (YY - (foot - hh)) / hh, (XX - X + 2 * np.sin(YY * .16 + t * 2.4)) / 1.06 + b_ / 2; k = (v >= 0) & (v < 1) & (x_ >= 0) & (x_ < b_); m[k] = q[(v[k] * h_).astype(int), x_[k].astype(int)]
        mx, my = x1 + 176, LINE - 14; r_ = np.clip((XX - mx) / max(1., X - mx), 0, 1); tail = go(t, a_ + .6, a_ + 1.5); cy = my + (foot - my) * r_ + 3 * np.sin(XX * .09 + t * 3 + i * 2); m |= (XX > mx) & (r_ >= tail) & (XX < mx + (X - mx) * u + 5) & (np.abs(YY - cy) < 3.2 + 2.5 * np.sin(r_ * 3)) & (YY > KERB) & (tail < 1)
        m &= ~out; img = darken(img, m, .90, .7)
        u = go(t, d + .6 + .55 * i, d + 2.0 + .7 * i)
    D = gapboards(20, 262); q = seen(D); img = darken(img, sh(q, 0, 7) & ~q, .7, 4.); return push(np.where(q[..., None], view(D, [], .30), img), 1.04 + .16 * go(t, d, d + 2.), 280, 240)
HITS['c5_sack'] = [('heavy step', .10), ('heavy step', .20), ('heavy step', .29), ('sack down', .43), ('cloth slides', .67)]
@cached
def _stones():   # wet doorstep stones from above
    L = Layer(); r = np.random.default_rng(5); y = -PAD; L.put(L.m == 0, 'road', .16); g = blobs(L.m.shape, 3, 7, 2); g2 = blobs(L.m.shape, 4, 40, 2)
    while y < H + PAD:
        h = int(r.integers(30, 40)); x = -PAD - int(r.integers(0, 40))
        while x < W + PAD:
            w = int(r.integers(44, 74)); cx, cy = x + w / 2, y + h / 2; q = (np.abs((L.xx - cx) / (w / 2 - 1.5)) ** 4 + np.abs((L.yy - cy) / (h / 2 - 1.5)) ** 4); k = q < 1; b = .50 + r.uniform(-.05, .05); L.put(k, 'fog2', np.clip(b + .05 * g + .05 * g2 - .10 * np.clip(q - .5, 0, 1) - .0016 * (L.yy - cy) * 3, 0, 1)); x += w
        y += h
    return L
stones = lru_cache(1)(_stones)
def flat(mk, x, y, ang, fl=1., z=1.):   # a silhouette lying on the stones, seen from above, turned over round its long middle line by fl (1 face up, 0 on edge, -1 the other side)
    return onground(mk, x, y, ang, 1., (max(.05, abs(fl)) * (1 if fl >= 0 else -1)))
def c5_shades(t, T, c):   # he turns them over, one by one, with one long finger, and puts them back
    V.begin(); n = 3; D = (T - .1) / n; i = min(n - 1, int(t / D)); u = (t - i * D) / D; kind = ('woman', 'boy', 'dog')[i]; Ls = [(150, 30, 460, 330, .55)]; img = view(stones(), Ls, .38)
    z = (1.75, 2.3, 2.0)[i]; k = (round(t * 9) % 8) if i == 2 and not .70 > u > .58 else 0; sp = shade(kind, k, z); w0 = go(u, 0, .16); tn = go(u, .36, .62); back = go(u, .80, 1.); fl = np.cos(np.pi * tn); jig = 5 * np.sin(t * 31) * (i == 2) * (u < .8); lx = 340 + 230 * (1 - w0) + 260 * back; y0 = 128 + jig * .6
    if i == 2: ang, bx, by = 90, lx - 90, y0 + 66
    else: ang, bx, by = 176, lx + 15, y0
    m = flat(sp, bx, by, ang, fl if i < 2 else 1.) if i < 2 else np.zeros((H, W), bool)
    if i == 2: q, a, b = sp; f = max(.06, abs(fl)); h2 = max(1, round(q.shape[0] * f)); qq = np.asarray(Image.fromarray(q.astype(np.uint8) * 255).resize((q.shape[1], h2), 0)) > 127; qq = qq if fl >= 0 else qq[::-1]; S.stamp(m, (qq, a, -h2 // 2), bx, y0)
    lift_ = float(np.sin(np.pi * tn)); img = darken(img, sh(m, round(3 + 5 * lift_), round(4 + 14 * lift_)) & ~m, .3, 2. + 3 * lift_) if lift_ > .02 else img; img = darken(img, m, .92, .7); e = m & ~sh(m, 1, 1); img[e] = (img[e] * .4 + np.array((38, 66, 88)) * .6 * (1 + lift_)).clip(0, 255).astype(np.uint8)   # thin cold edge where it lifts
    fx = 250 - 6 * np.sin(np.pi * tn) + (260 * back if u > .8 else 0); fy = y0 + (46 if i < 2 else 40) * (np.cos(np.pi * tn)) * .8; dn = go(u, .14, .30); fx, fy = fx + 60 * (1 - dn) + jig * .3, fy - 150 * (1 - dn) + (6 * np.sin(u * 60) * (.62 < u < .78) if i == 2 else 0)
    L = Layer(); long_finger(L, fx, fy, 470, -60, 2.0, .10 + .25 * lift_ + .2 * back); q = seen(L); img = darken(img, sh(q, -7, 12) & ~q, .45, 5.); img = lay(img, L, .92); G = gapboards(12, 262); q = seen(G); img = np.where(q[..., None], view(G, [], .30), img); return V.grade(img)
def long_finger(L, x, y, ex, ey, s, curl=0.):   # a hand from the upper right, first finger stretched out: its tip at (x, y); elbow (ex, ey)
    v = np.array((x - ex, ey - y), float); a = np.degrees(np.arctan2(v[1], v[0])); u = np.array((np.cos(np.radians(a)), -np.sin(np.radians(a)))); w = np.array((x, y)) - u * 72 * s; p = Wh.Pen(L, w[0], w[1], s, 1, (-.5, -.8), 1.15); A_ = S.A; e = np.array(((ex - w[0]) / s, (w[1] - ey) / s)); ue = e / np.hypot(*e)
    p.paint(p.limb([e, ue * 34], (12, 9)), 'coat', .5, 7, .28, Wh._tex(L, 11, .05)); p.paint(p.limb([ue * 40, (0, 0)], (6, 4.8)), 'pale', .52, 4)
    for o, l, cu in ((30, .8, 1.), (17, .95, .92), (4, 1.02, .84)):   # three folded fingers, then the thumb, the back of the hand, the long one
        r = A_(a) * 11; q = [r + A_(a - o * .8) * 4]; b = a - o * .7
        for f in (.42, .33, .3): q.append(q[-1] + A_(b) * 46 * l * f); b -= cu * 74
        p.paint(p.limb(q, (2.6, 2.4, 1.8, .7)), 'pale', .44, 2.5)
    q = [A_(a) * 5, A_(a) * 5 + A_(a + 42) * 14, A_(a) * 5 + A_(a + 42) * 14 + A_(a + 10) * 13, A_(a) * 5 + A_(a + 42) * 14 + A_(a + 10) * 13 + A_(a - 14) * 9]; p.paint(p.limb(q, (3, 2.6, 1.9, .7)), 'pale', .5, 2.5); p.paint(p.limb([(0, 0), A_(a) * 14], (4.8, 7.6)), 'pale', .54, 4)
    b = a + 14 + 10 * curl; q = [A_(a) * 12]; Lg = (28, 20, 15)
    for i, f in enumerate(Lg): q.append(q[-1] + A_(b) * f); b -= 14 + 24 * curl
    q = np.array(q); q = q + (A_(a) * 72 - q[-1]) * np.linspace(0, 1, 4)[:, None]; p.paint(p.limb(q, (3, 2.7, 2., .7)), 'pale', .56, 2.5); L.put(p.limb([q[-1] - (q[-1] - q[-2]) * .35, q[-1]], (1.3, .5)), 'coat', .2)
    for c_ in q[1:3]: k = p.mask((), [(c_ + (0, 1.2), 1.3)]); L.add(k & (L.m == MATS['pale']), .12)
    return outline(L)
def hand_shadow(curls, z=1.):   # the small left hand he took in scene 2, cut off at the wrist; curls = (thumb, first .. little finger) 0 open .. 1 shut. Fingers up, its middle at (0, 0) -> mask on the screen when stamped
    L = Layer(200, 200); X, Y = 100, 120; P = lambda *p: L.poly([(X + a, Y - b) for a, b in p]); C = lambda a, b, r, r2=None: L.ell(X + a, Y - b, r, r2 or r); m = P((-21, 22), (21, 24), (24, 2), (15, -26), (-13, -26), (-22, -2)) | C(0, 14, 22, 12)
    for (bx, by, a, l, w), c in zip(((-20, -8, 142, 34, 7), (-16, 22, 101, 42, 6.6), (-4, 26, 92, 48, 6.8), (8, 25, 83, 44, 6.4), (18, 20, 72, 34, 5.8)), curls):   # a finger that bends towards the palm gets short, then lies over it
        q = l * (1 - .92 * c); e = S.A(a - (50 * c if bx == -20 else 0)); n = 5; pts = [np.array((bx, by)) + e * q * i / (n - 1) for i in range(n)]
        for u, v, i in zip(pts, pts[1:], range(n)): ww = w * (1 - .06 * i) + 1.6 * c; m |= L.line([(X + u[0], Y - u[1]), (X + v[0], Y - v[1])], round(ww * 2)) | C(*u, ww) | C(*v, ww * .96)
    nz = blobs(L.m.shape, 5, 5, 2) * 4; m &= ~(L.yy + nz > Y + 19)   # torn like cloth
    ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0)); c = m[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]; h, w = c.shape; return np.asarray(Image.fromarray(c.astype(np.uint8) * 255).resize((max(1, round(w * z)), max(1, round(h * z))), Image.BILINEAR)) > 127, round((xs[0] - PAD - X) * z), round((ys[0] - PAD - Y) * z)

SHUT = lambda T: [.40 * T + i * .085 * T for i in range(5)]   # when each finger is bent shut, in c5_left; the same rhythm in c5_closes
def c5_left(t, T, c):   # right in front of the crack: he bends the fingers of the stolen shadow shut, one after another
    V.begin(); img = night_wall(t); up_ = go(t, 0, .26 * T); y = 128 + 150 * (1 - up_) + 1.2 * np.sin(t * 2.1); x = 232 + 40 * (1 - up_); sh_ = SHUT(T); cu = [float(ease((t - q) / (.075 * T))) for q in sh_]; order = (4, 3, 2, 1, 0); cur = [0.] * 5
    for j, i in enumerate(order): cur[i] = cu[j]
    wv = 2 * np.sin(t * 2.6); L = Layer(); claw_ = claw(x + 60, y + 118, 1.9, 118, .55, .7, (x + 190, 330), 1.0, (-.6, -.7)); img = lay(img, claw_, .78)
    m = S.stamp(np.zeros((H, W), bool), hand_shadow(cur, 1.5), x + wv, y + 8); e = V.soft(m, 5); img = V.air(img, .10 * e, np.array((.3, .55, .9), np.float32)); img = darken(img, m, .97, .6); q = m & ~sh(m, 1, 2); img[q] = (62, 98, 126); img[sh(q, 1, 1) & m] = (26, 44, 62)
    th = Layer(); p = Wh.Pen(th, x + 60, y + 118, 1.9, 1, (-.6, -.7), 1.); a = S.A(118); p.paint(p.limb([a * 8, a * 8 + S.A(150) * 18, a * 8 + S.A(150) * 18 + S.A(132) * 13, a * 8 + S.A(150) * 18 + S.A(132) * 13 + S.A(112) * 9], (3.2, 2.8, 2.1, .9)), 'pale', .56, 2.5); img = lay(img, outline(th), .85)
    j = min(4, max(0, sum(t >= q for q in sh_) - 1)); i = order[j]; bx = (-34, -26, -6, 13, 34)[i] * 1.5; tp = cur[i] if t > sh_[0] else 0; hx, hy = x + bx + 5, y - (86 if i else 18) * 1. + 92 * tp * (1 if i else .3)
    if t < sh_[0]: hy -= 120 * (1 - go(t, .24 * T, sh_[0])); hx += 60 * (1 - go(t, .24 * T, sh_[0]))
    if t > sh_[-1] + .08 * T: k = go(t, sh_[-1] + .08 * T, sh_[-1] + .2 * T); hx, hy = hx + 70 * k, hy - 130 * k
    F = Layer(); long_finger(F, hx, hy, 470, -90, 1.9, .3); q = seen(F); img = darken(img, sh(q, -4, 6) & ~q, .3, 4.); img = lay(img, F, .9); G = gapboards(16, 256); q = seen(G); return push(V.grade(np.where(q[..., None], view(G, [], .30), img)), 1.02 + .06 * t / T, x, y)
HITS['c5_shades'] = [('finger', (lambda i, k: lambda T, c: (i + k) * (T - .1) / 3)(i, k)) for i in range(3) for k in (.18, .38)]
HITS['c5_left'] = [('joint', (lambda i: lambda T, c: SHUT(T)[i] + .05 * T)(i)) for i in range(5)]
@lru_cache(1)
def _nw(): return V.soft((blobs((H, W), 31, 60, 3) + 1) / 2, 6)
def night_wall(t):   # blue fog behind a close thing
    v = .30 + .16 * _nw() + .22 * np.clip(1 - np.hypot((XX - 220) / 300, (YY - 90) / 190), 0, 1); return RAMP[MATS['fog2'], np.clip(np.floor(v * 8 + (BAYER - .5) * .8), 0, 7).astype(np.uint8)]
OPEN = dict(t=[(6, 13, 12), (26, 27, 10.6), (46, 35, 8.8), (63, 38, 6.6)], i=[(48, 19, 9), (74, 23, 8), (94, 24, 7.2), (111, 22, 5.8)], m=[(52, 6, 9), (80, 7, 8), (102, 6, 7.2), (119, 3, 5.8)], r=[(48, -8, 8.8), (74, -11, 7.8), (95, -13, 7), (111, -16, 5.6)], p=[(40, -21, 8.2), (60, -28, 7.2), (75, -32, 6.4), (88, -35, 5.2)])
FIST = dict(t=[(6, 13, 12), (28, 25, 11.4), (50, 24, 10), (62, 12, 8.4)], i=[(48, 18, 10), (64, 18, 10.4), (70, 15, 9.8), (66, 11, 8.6)], m=[(50, 5, 10), (68, 5, 10.6), (74, 2, 10), (69, -1, 8.6)], r=[(47, -9, 9.8), (64, -10, 10.2), (70, -12, 9.6), (65, -13, 8.2)], p=[(40, -21, 9), (55, -25, 9.4), (61, -27, 8.8), (56, -27, 7.4)])
@lru_cache(80)
def dead_hand(cs, dx=0, dy=0, a=-82):   # Wren's left hand hanging, seen from its back; cs = five steps 0..6 of closing (thumb .. little finger)
    L = Layer(); F = {}
    for n, k in zip('timrp', cs): F[n] = [tuple((1 - k / 6) * np.array(u) + k / 6 * np.array(v) - (0, 0, 0)) for u, v in zip(OPEN[n], FIST[n])]
    wren._hand(L, (236 + dx, 74 + dy), a, 1.25, 1, F, [(230 + dx, 34 + dy, 34), (226 + dx, -20, 40), (214, -90, 48)], wren.CUFF, 83, ''.join(n for n, k in zip('timrp', cs) if k < 3)); return L
def c5_closes(t, T, c):   # inside: his dead hand shuts by itself. Then he looks at it
    V.begin(); t0 = .25; cut_ = max(2.7, c.on(23) + .9); f = flick(t)
    if t < cut_:
        ts = [t0 + i * .30 for i in range(5)]; cu = [int(round(6 * float(ease((t - q) / .24)))) for q in ts]; cs = [0] * 5
        for j, i in enumerate((4, 3, 2, 1, 0)): cs[i] = cu[j]
        n = sum(t >= q for q in ts); jk = 1 if any(0 < t - q < .1 for q in ts) else 0; tr = round(.8 * np.sin(t * 41)) if t > ts[-1] + .3 else 0; Ls = [(420, 150, 420, 300, 1.0 * f)]
        img = view(room(), [(420, 150, 420, 300, .55 * f)], .24, 40 + 8 * t / cut_, 0); Bd = Layer(); shape_body(Bd); img = fig(img, Bd, Ls, .22, rnd=9); O = dead_hand(tuple(cs), tr, jk + round(np.sin(t * 1.7))); q = seen(O); img = darken(img, sh(q, -8, 5) & ~q, .45, 4.); img = fig(img, O, Ls, .34, rnd=9); return V.grade(dust(img, t, 330, 140, 160))
    u = t - cut_; F = fear(t, -3, .62, None, -5, 24, 6, c.off(23) - .1); F = lift(eyes_down(t), 24, 6 + round(np.sin(t * 2.4))) if t < c.off(23) - .5 else F; img = view(room(), [(400, 150, 380, 280, .9 * f)], .27, 60 + 8 * u / max(1, T - cut_), -14); q = seen(F); img = darken(img, sh(q, -6, 3) & ~q, .3, 4.); return V.grade(fig(img, F, [(420, 150, 420, 300, .95 * f)], .30, rnd=9))
HITS['c5_closes'] = [('joint', (lambda i: lambda T, c: .30 + i * .30)(i)) for i in range(5)]
def eyes_down(t): return face('half' if t % 2.9 > .14 else 'shut', -4, 5, .8, 'terrified', 'press')
@cached
def _cb():   # his coat and trouser leg behind the hand, out of focus: big flat shapes
    L = Layer(); k = part(L, shape(L, [(262, -60), (250, 60), (246, 170), (258, 196), (520, 200), (520, -60)]), 'red', 3); step(L, k & (L.yy > 180), -1); step(L, k & lock(L, [(300, 10), (292, 80), (300, 180)], 9), -1); step(L, k & lock(L, [(372, 40), (384, 110), (376, 190)], 10), -1); step(L, k & (np.abs(L.xx - 420) < 1.5), -2); [part(L, L.ell(420, y, 6, 6), 'metal', 5) for y in (40, 110)]
    k = part(L, shape(L, [(266, 196), (262, 260), (268, 330), (420, 330), (430, 198)]), 'jean', 3); step(L, k & lock(L, [(330, 200), (322, 260), (330, 320)], 8), -1); return L
def shape_body(L): q = _cb(); k = q.m > 0; L.m[k], L.s[k], L.e[k] = q.m[k], q.s[k], q.e[k]
_cb = lru_cache(1)(_cb)
# ---------------------------------------------------------------- scene 6
@cached
def _bare():   # the wall behind the old man: nothing on it but what he throws
    L = Layer(620, 270); wall(L, 620, 232, 21); return L
bare = lru_cache(1)(_bare)
def c6_back(t, T, c):   # Wren steps back and looks: the old man lifts his arm, and on the wall a little girl with a ribbon lifts hers
    V.begin(); f = flick(t); cut_ = min(1.7, .19 * T)
    if t < cut_: u = t / cut_; lk = -4 if u < .3 else 7; F = fear(t, lk, .6, None, 0 if u < .3 else 6, -30 - round(14 * ease(u / .4)), 0, .25 * cut_); img = view(room(), [(400, 150, 380, 280, .95 * f)], .27, 60 + 10 * ease(u / .4), -14); q = seen(F); img = darken(img, sh(q, -6, 3) & ~q, .3, 4.); return V.grade(fig(img, F, [(420, 150, 420, 300, .95 * f)], .30, rnd=9))
    t -= cut_; T -= cut_; up1 = go(t, .10 * T, .24 * T) * (1 - go(t, .36 * T, .46 * T)); up2 = go(t, .52 * T, .64 * T) * (1 - .15 * go(t, .8 * T, T)); a = max(up1, up2); wv = 6 * np.sin(t * 5.) * (a > .8); br = .8 * np.sin(t * 1.8)
    m = S.stamp(np.zeros((H, W), bool), girl(16 + br, 14 + 118 * a + wv, 2.12, True, round(2 * a)), 168, 246 + round(br * .5)); m |= sh(m, 0, 0); Ls = [(176, 128, 330, 250, 1.12 * f)]; img = view(bare(), Ls, .27, 60, 0, V.soft(m, 1.3), .93)
    O = Layer(); old_man(O, 396, 262, -1, near=(12 + 19 * a, 26 - 36 * a + wv * .3), far=(9, 27), lean=15, z=1.86, open_=a > .35, eye=1 if .47 * T < t < .47 * T + .13 else 0); q = seen(O); img = darken(img, sh(q, 5, 4) & ~q, .3, 4.); img = fig(img, O, [(150, 190, 420, 300, 1.05 * f)], .34, rnd=9)
    return push(V.grade(dust(img, t, 180, 120, 190)), 1 + .30 * go(t, .62 * T, T * 1.02), 172, 108)
def switchbox(L, x, y, s, on=0):   # the switch, big
    k = part(L, L.poly([(x - 21 * s, y - 30 * s), (x + 21 * s, y - 30 * s), (x + 21 * s, y + 30 * s), (x - 21 * s, y + 30 * s)]), 'white', 5); L.rim(k, -1, -1, .15, -.25); tone(L, k & (L.xx > x + 17 * s), 4); [part(L, L.ell(x, y + v * s, 2.6 * s, 2.6 * s), 'metal', 5) for v in (-23, 23)]; part(L, L.rect(x - 8 * s, y - 13 * s, 16 * s, 26 * s), 'coat', 4); d = -1 if on else 1; k = part(L, L.poly([(x - 5 * s, y), (x + 5 * s, y), (x + 6 * s, y + d * 15 * s), (x - 6 * s, y + d * 15 * s)]), 'paper', 6); tone(L, k & (L.xx > x + 2 * s), 5); L.put(L.rect(x - 2, -PAD, 4, y - 30 * s + PAD), 'coat', .5)
POINT = dict(t=[(8, 14, 11), (26, 22, 10), (44, 16, 8.4), (52, 6, 6.8)], i=[(48, 18, 9.4), (74, 20, 8.4), (96, 19, 7.4), (113, 17, 6)], m=[(50, 6, 9.4), (72, 3, 9), (74, -1, 8)], r=[(46, -8, 9), (67, -11, 8.6), (68, -14, 7.6)], p=[(38, -21, 8.6), (55, -25, 7.8), (56, -27, 6.8)])
@lru_cache(40)
def _swhand(x, y, a): L = Layer(); c, z = np.cos(np.radians(a)), np.sin(np.radians(a)); s = .82; o = (x - s * (113 * c - 17 * z), y + s * (113 * z + 17 * c)); old_hand(L, o, a, s, -1, POINT, [(o[0] - 24 * c + 2, o[1] + 34, 16), (o[0] + 26, o[1] + 90, 21), (o[0] + 40, 330, 27)], 'it', 'i', sleeve=.5); return L
def c6_switch(t, T, c):   # his hand is on a switch, his face doesn't want to
    V.begin(); f = flick(t) * .95; a, b = c.on(25), c.off(25); ck = T - .14; w_ = c.word(25, 5); dn = t > w_ - .1 and t < b; lid = 'shut' if t % 3.1 > 2.97 or t > ck - .25 else 'half' if dn else 'sad'; O = old_bust(lid, 5 if t < a - .4 else 0 if not dn else -2, 2 if t < a - .4 else 3 if dn else 0, 'sad', c.mouth(25, t), -88, 0 + round(1.2 * np.sin(t * 1.7)), 2 * dn, 5 if t < a - .4 else 0)
    Ls = [(250, 160, 420, 300, 1.0 * f)]; img = view(bare(), Ls, .27, 40, 0); q = seen(O); img = darken(img, sh(q, -6, 3) & ~q, .35, 4.); img = fig(img, O, [(300, 150, 420, 320, 1. * f)], .30, rnd=9); B_ = Layer(); switchbox(B_, 388, 106, 1.25, t > ck); q = seen(B_); img = darken(img, sh(q, 5, 4) & ~q, .4, 3.); img = fig(img, B_, Ls, .3, rnd=4)
    pr = go(t, ck - .12, ck); tr = round(.8 * np.sin(t * 27) * (t > .3 * T)); h = lift(_swhand(388, 124, 96), 2 + tr, round(4 + 5 * np.sin(t * 1.7) * .3 - 26 * pr)); q = seen(h); img = darken(img, sh(q, 6, 5) & ~q, .35, 4.); img = fig(img, h, Ls, .36, rnd=7); return V.grade(dust(img, t, 260, 150, 190))
HITS['c6_switch'] = [('switch', lambda T, c: T - .14)]
BX_, BY_, BW_, BH_ = 236, 4, 178, 226               # the door from close by, in the shots with the bulb
@cached
def _bigdoor(open_=0):
    L = Layer(); wall(L, W, 230, 33); door(L, BX_, BY_, BW_, BH_, (.36, .66) if open_ else ()); return L
bigdoor = lru_cache(2)(_bigdoor)
def cage(L, x, y, s, dent=0., lit=1.):   # a bare bulb in an iron cage on a low iron foot; (x, y) = the bulb's middle
    p = lambda *q: [(x + a * s, y + b * s) for a, b in q]; part(L, L.poly(p((-4, 30), (4, 30), (5, 52), (-5, 52))), 'metal', 3); part(L, L.poly(p((-20, 52), (20, 52), (24, 58), (-24, 58))), 'metal', 3); part(L, L.poly(p((-9, 18), (9, 18), (11, 31), (-11, 31))), 'coat', 5)
    if lit >= 0: b = L.ell(x, y, 12 * s, 13 * s) | L.poly(p((-8, 8), (8, 8), (6, 20), (-6, 20))); L.put(grow(b) & ~b, 'void', .3); L.put(b, 'white', .95 if lit > .1 else .45, .97 * lit); lit > .1 or tone(L, b & L.ell(x - 4 * s, y - 5 * s, 4 * s, 4 * s), 7)
    d = 9 * dent
    for i, a in enumerate((-19, -7, 7, 19)): k = lock(L, p((a * .45, 27), (a + d * (a < 0), 10), (a + d * 1.4 * (a < 0), -8), (a * .3 + d * .5, -22)), 2.6 * s, 1, 1); part(L, k, 'coat', 4); tone(L, k & ~sh(k, 1, 0), 6)
    for v, w_ in ((-10, 18), (4, 20), (17, 17)): k = L.line([(x + (-w_ + d) * s, y + v * s), (x, y + (v + 2.5) * s), (x + w_ * s, y + v * s)], max(1, round(1.8 * s))); part(L, k, 'coat', 4); tone(L, k & ~sh(k, 0, 1), 6)
COLD = np.array((.95, .98, 1.), np.float32)
def white_light(img, x, y, a, r=60): V.lamp(img, int(x), int(y), r, .55 * a, 9, 0, cone=0, h=18); return V.air(img, .13 * a * np.clip(1 - np.hypot((XX - x) / 260, (YY - y) / 210), 0, 1) ** 2, COLD)
def bulbroom(t, a, stage, bite=1., la=34, ra=30, gap=0., wren_=None, x=112, extra=None, claws=None, tremble=0., wz=1.62):   # Wren between the bulb (low, behind him) and the door; his shadow on it, huge
    Ls = [(30, 196, 640, 420, 1.2 * a), (BX_ + 90, 110, 200, 200, .55 * a)]; D = bigdoor(1); m = S.stamp(np.zeros((H, W), bool), front(stage, round(la), round(ra), 10, 0, 1.7, bite, -1), BX_ + 96 + tremble, 246); g = V.soft(m, 1.1); img = view(D, Ls, .20, 0, 0, g, .94)
    if gap > .5:   # the door comes towards us on its far hinges: what is painted and what falls on it goes with it
        k = (XX >= BX_ - 1) & (XX < BX_ + BW_); u = BX_ + (XX - BX_ - gap) * BW_ / (BW_ - gap); sx = np.clip(np.round(u), 0, W - 1).astype(int); sx = np.where(u < BX_, 0, sx); s2 = img[YY.astype(int), sx]; img = np.where(k[..., None], s2, img); q = (XX >= BX_) & (XX < BX_ + gap) & (YY > BY_) & (YY < 230); img[q] = (3, 5, 11); q = (XX >= BX_ + gap) & (XX < BX_ + gap + 4) & (YY > BY_) & (YY < 230); img[q] = (150, 116, 78)
    if claws is not None: img = claws(img)
    if extra is not None: img = extra(img)
    if wren_ is not None: F = Layer(); put_wren(F, x, 256, *wren_, wz); img = V.contact(img, x + 10, 254, 44, 7, .6 * a); img = fig(img, F, [(20, 190, 300, 300, .95 * a)], .34, rnd=9)
    return img
def c6_light(t, T, c):
    V.begin(); a = 1. if t > .12 else .35 if t > .06 else 1.2; a *= 1 - .04 * (np.sin(t * 40) > .9); j = go(t, .02, .22) * (1 - go(t, .4, .9)); up_ = go(t, .9, 1.7); p = B.P(-3 + 2 * j, 3 + 5 * j + .7 * np.sin(t * 3), 4 + 9 * j, 1, 1, (-13, 0, 0), (9, 0, 0), (6 + 4 * j, 20 - 14 * j), (15 * up_ + 3, 24 - 20 * up_), 3 * j); p = dead(p, 1, 1)
    img = bulbroom(t, a, 1, la=34 + 34 * up_ + 2 * np.sin(t * 2.2), ra=26 + 30 * j, wren_=(B.key(1, p), 'scared' if t > .1 else 'look')); C = Layer(); cage(C, 36, 186, 1.5, lit=min(1, a)); img = lay(img, C, .8); img = white_light(img, 36, 186, a)
    if t < .10: img = np.minimum(255, img.astype(int) + 70).astype(np.uint8)
    return push(V.grade(img), 1 + .12 * ease(t / T), 330, 110)
HITS['c6_light'] = [('light on', 0.), ('hum', .02)]
GR = (.18, .34, .46, .68)                            # c6_shoulder in shares: door opens, fingers lie down, they close, it tears; then his real arm falls
def c6_shoulder(t, T, c):
    V.begin(); v = t / T; gap = 24 * go(v, .02, GR[0]); a = 1 - .05 * (np.sin(t * 37) > .92); dn = go(v, GR[0], GR[1]); cl = go(v, GR[1] + .03, GR[2]); tear = go(v, GR[2], GR[2] + .10); away = go(v, GR[2] + .02, GR[3]); stage, bite = (1, 1.) if tear <= 0 else (2, float(np.round(tear, 2))); fall = go(v, GR[3] + .05, GR[3] + .09); lx = 68 - 34 * cl
    hx, hy = BX_ + gap - 6 - 30 * (1 - dn) - 40 * away, 74 + 26 * dn - 8 * away
    def claws(img):
        if v < GR[0] * .7: return img
        L = claw(hx, hy, 1.62, -7 + 24 * (1 - dn) - 10 * cl, .08 + .78 * cl, .9 - .35 * cl, (BX_ - 150, 30), 1.25, (-.9, .5)); K = seen(L) & (XX > BX_ + 1); img = darken(img, sh(K, 7, -2) & ~K & (XX > BX_ + gap), .55, 2.5)
        if tear > 0:   # what comes off hangs from his fingers like wet cloth
            w0 = S.stamp(np.zeros((H, W), bool), front(1, lx, 30, 10, 0, 1.7, 1., -1), BX_ + 96, 246); w1 = S.stamp(np.zeros((H, W), bool), front(2, lx, 30, 10, 0, 1.7, bite, -1), BX_ + 96, 246); w0 = sh(w0, round(gap), 0); w1 = sh(w1, round(gap), 0); q = w0 & ~w1 & (XX < BX_ + gap + 80); d = round(40 * away); q = sh(q, -d, -round(6 * away)) & (XX > BX_ + 1); img = darken(img, q, .95, .8)
        i = compose([(L, 0, 0, 1.)]); return np.where(K[..., None], i, img)
    p = B.P(-4, 4 + .7 * np.sin(t * 3), 3 - 6 * cl, 1, 1, (-13, 0, 0), (9, 0, 0), (7, 18), (18 - 4 * cl, 4 + 6 * cl), 2); p = dead(p, 1, 1 if fall < .5 else 2, sway=5 * np.sin((v - GR[3]) * T * 9) * np.exp(-(v - GR[3]) * T * 2.2) if fall > .5 else 0.)
    if v > GR[3]:   # close: the arm he still has goes down, all at once
        u = (v - GR[3]) * T; Ls = [(-20, 190, 620, 420, 1.15 * a)]; m = S.stamp(np.zeros((H, W), bool), front(2, 60, 30, 10, 0, 2.3, 1., -1), 388, 330); img = view(bigdoor(1), Ls + [(400, 110, 200, 200, .5 * a)], .22, 0, 0, V.soft(m, 1.6), .93); g_ = (XX >= BX_) & (XX < BX_ + 26) & (YY > BY_) & (YY < 230); img[g_] = (3, 5, 11); img[g_ & (XX > BX_ + 21)] = (150, 116, 78); F = Layer(); p = B.P(-4 - 2 * fall, 4 + 2 * np.sin(np.pi * go(u, .1, .5)) + .5 * np.sin(t * 3), 2 + 8 * go(u, .15, .6), 1, 3 * go(u, .5, 1.1), (-13, 0, 0), (9, 0, 0), (7, 18), (16 - 14 * fall, 4 + 22 * fall), 2, open=0); put_wren(F, 196, 306, B.key(1, dead(p, 1, 1 if fall < .9 else 2, sway=7 * np.sin(u * 8) * np.exp(-u * 2.) if fall >= .9 else 0.)), 'scared', 2.); return V.grade(white_light(fig(img, F, [(40, 200, 420, 340, .95 * a)], .34, rnd=9), -30, 214, a))
    tr = 1.2 * np.sin(t * 45) * cl * (tear < 1); img = bulbroom(t, a, stage, bite, lx, 30, gap, (B.key(1, p), 'scared'), claws=claws, tremble=round(tr)); C = Layer(); cage(C, 36, 186, 1.5, lit=1.); img = lay(img, C, .8); img = white_light(img, 36, 186, a)
    z = 1.12 + .30 * go(v, .30, GR[2]); return push(V.grade(img), z, 300, 110)
HITS['c6_shoulder'] = [('door opens', .02), ('fingers on wood', GR[0] + .12), ('fingers on wood', GR[0] + .16), ('cloth tears', GR[2]), ('arm falls', GR[3] + .09)]
HA = (.36, .62)                                      # the two blows, shares of the shot
def c6_hammer(t, T, c):   # not at the fingers: at the bulb
    V.begin(); v = t / T; h1, h2 = HA; on = v < h2; gr = go(v, .02, .13); X_ = 330; Y_ = 186; dent = .9 * (v >= h1); a = (1. if v < h1 else .66 + .10 * np.sin(t * 7)) if on else 0.; wind = lambda q: ease((v - q + .16) / .09) * (v < q - .045); hit = lambda q: max(0, min(1, (v - q + .045) / .045)) if v < q else max(0., 1 - (v - q) / .09)
    w_ = max(wind(h1), wind(h2)); k = max(hit(h1), hit(h2)); sh_x = 1 if any(0 <= v - q < .03 for q in HA) else 0; dn = np.sin(np.pi * min(1, v / .15)) if v < .15 else 0
    if k > 0: nh = (24 - 1 * (1 - k), 6 + 6 * k); lean = 20 + 6 * k; ang = 100 - 78 * k; hy = 8 + 3 * k; hx = 6 + 5 * k
    else: nh = (14 - 22 * w_, 20 - 40 * w_); lean = 12 - 16 * w_ + 22 * dn; ang = 60 + 95 * w_; hy = 5 + 10 * dn; hx = -2 - 5 * w_
    p = dead(B.P(hx, hy, lean, 1, 1, (-15, 0, 0), (15, 0, 0), nh, (3, 25), 1), 1, 2, sway=3 * np.sin(t * 8)); key = B.key(1, p); z = 1.62; wx = 232; F = Layer(); G = Layer()
    try: put_wren(F, wx, 256, key, 'alone' if not on else 'scared', z)
    except AssertionError: p[B.I['hy']] += 4; key = B.key(1, p); put_wren(F, wx, 256, key, 'scared', z)
    tx, ty = B.tip(key, 'n'); hxy = (wx + tx * z * .92, 256 - ty * z)
    if v > .08: hammer(G, *hxy, ang, 1.62, 1); mk = seen(G)
    Ls = [(X_, Y_, 560, 400, 1.35 * a)] if on else []; m = S.stamp(np.zeros((H, W), bool), front(2, 60, 40, 10, 0, 2.1, 1., 1), 92 + sh_x * 4, 262) if on else None
    if on:   # his shadow behind him on the wall, and thin fingers at its neck
        n = 1 - v / h2; H_ = seen(claw(150 + 70 * n, 92 - 14 * n, 1.5, 200 - 14 * n, .25 + .4 * (1 - n), .9, (420, -60))); m |= H_ & (XX < 300)
    img = view(bare(), Ls, .20 if on else .46, 70, 0, V.soft(m, 1.4) if on else None, .92)
    if not on: img = (img * np.array((.55, .75, 1.1))).clip(0, 255).astype(np.uint8)
    C = Layer(); cage(C, X_ + sh_x * 2, Y_, 1.5, dent * (1 if v < h2 else 1.8), 1. if on else -1); L2 = [(X_ + 10, Y_, 300, 300, .95 * a)] if on else []; img = V.contact(img, wx, 254, 44, 7, .5); img = fig(img, F, L2, .34 if on else .46, rnd=9); img = fig(img, G, L2, .4 if on else .3, rnd=3); img = lay(img, C, .8 if on else .35)
    if on: img = white_light(img, X_, Y_, a)
    for q in HA:   # sparks, then glass
        u = (v - q) * T
        if 0 <= u < .55:
            g = np.random.default_rng(int(q * 100)); n = 14 if q == h1 else 46
            for _ in range(n):
                an, sp, w0 = g.uniform(0, 6.28), g.uniform(60, 260), g.random(); x, y = X_ + np.cos(an) * sp * u, Y_ + np.sin(an) * sp * u * .8 + 330 * u * u
                if 0 <= x < W - 3 and 0 <= y < 256: cc = np.array((255, 214, 140) if q == h1 else (190, 220, 236)) * (1 - u / .6); img[int(y):int(y) + 1 + (w0 > .6), int(x):int(x) + 1 + (w0 > .4) + (w0 > .8)] = np.maximum(img[int(y), int(x)], cc.astype(np.uint8))
            if q == h2 and u < .06: img = np.minimum(255, img.astype(int) + 45).astype(np.uint8)
    img = np.roll(img, 3 * sh_x, 0) if sh_x else img; return push(V.grade(img), 1.06, 240, 150)
HITS['c6_hammer'] = [('hammer picked up', .08), ('iron cage hit', HA[0]), ('iron cage hit', HA[1]), ('glass breaks', HA[1]), ('light dies', HA[1] + .01)]
@cached
def _outside():   # the back of the house at night: plaster, bricks, a window with boards behind it, weeds and a dirt path
    L = Layer(); n1, n2 = blobs(L.m.shape, 41, 38, 3), blobs(L.m.shape, 42, 5, 2); k = L.yy < 206; L.put(k, 'white', np.clip(.46 + .06 * n1 + .04 * n2, 0, 1)); hole = k & (n1 + .5 * n2 > .8); br = (L.yy.astype(int) % 7 == 0) | ((L.xx.astype(int) + (L.yy.astype(int) // 7 % 2) * 8) % 16 == 0); L.put(hole, 'wood', np.where(br, .18, .40 + .05 * n2)); L.add(hole & ~sh(hole, 1, 1), -.18); L.add(k & (L.yy > 176), -.08)
    k = L.yy >= 206; L.put(k, 'road', np.clip(.44 + .08 * n1 + .06 * n2, 0, 1)); L.add(k & (L.yy < 210), -.16); r = np.random.default_rng(8); [L.put(L.ell(r.uniform(-20, 500), r.uniform(212, 270), r.uniform(2, 6), r.uniform(1, 2.4)), 'road', r.uniform(.3, .62)) for _ in range(60)]; tufts(L, -20, 500, 210, 'grass', 6, 4, 13, .42, 2)
    q = L.rect(90, 40, 150, 104); L.put(q, 'wood2', .6); L.rim(q, -1, -1, .16, -.24); L.put(L.rect(98, 48, 134, 88), 'void', .3); L.put(L.rect(84, 144, 162, 8), 'white', .66); L.add(L.rect(84, 151, 162, 1), -.3); return L
outside = lru_cache(1)(_outside)
OUTB = ((92, 58, 238, 62), (92, 82, 238, 78), (90, 104, 238, 108), (94, 126, 236, 122))
def c6_out(t, T, c):
    V.begin(); v = t / T; b0, l0 = .16, .40; img = view(outside(), [(300, -60, 620, 420, .42), (300, 260, 420, 110, .45)], .42); u = (v - b0) * T
    if u < 0: P = Layer(); j = round(1.4 * np.sin(t * 70)) if v > .08 else 0; [board(P, x0, y0 + j * (i % 2 * 2 - 1), x1, y1, seed=80 + i, nails=(0, 0)) for i, (x0, y0, x1, y1) in enumerate(OUTB)]; img = fig(img, P, [(300, -60, 620, 420, .40)], .42, rnd=4)
    else:
        P = Layer()
        for i, (x0, y0, x1, y1) in enumerate(OUTB):   # halves of boards, turning, thrown at us
            for sd in (0, 1):
                g = np.random.default_rng(i * 2 + sd); cx, cy = (x0 * .75 + x1 * .25, y0) if not sd else (x0 * .25 + x1 * .75, y1); v0 = 110 - 40 * i + 50 * g.random(); ff = min(u, (v0 + np.sqrt(v0 * v0 + 1320 * (222 + 11 * i - cy))) / 660); X, Y = cx + (90 + 190 * g.random() - 60 * (1 - sd)) * ff, cy - v0 * ff + 330 * ff * ff; down = u > ff; an = g.uniform(-1, 1) * 9 * ff; l = 36 * (1 + .5 * ff); e = np.array((np.cos(an), np.sin(an) * (.3 if down else 1))) * l; board(P, X - e[0], Y - e[1], X + e[0], Y + e[1], 14 + 5 * ff, 80 + i, (0, 0))
        img = fig(img, P, [(300, -60, 620, 420, .40)], .40, rnd=4)
    if u > 0:
        w_ = min(1, (v - b0) / (l0 - b0)); x = 176 + 150 * w_ + 26 * go(v, l0, l0 + .14); L = Layer(); land = go(v, l0, l0 + .05); st = go(v, .70, .92)
        if w_ < 1: p = B.P(0, -14 - 6 * np.sin(np.pi * w_), 34 + 34 * w_, 0, -3, (-30, 18, 60), (-20 + 6 * w_, 22 - 10 * w_, 40), (22, -12), (3, 25), 1, flare=.6, tail=t * 20 % 4); y = 178 + 66 * w_ ** 1.7 - 34 * np.sin(np.pi * w_) * .5; f_ = 'scared'
        else: p = B.mix(B.P(2, 27, 44, 2, 4, (-20, 3, 70), (13, 0, 0), (16, 20), (4, 25), 2), B.P(0, 15, 24, 1, 2, (-14, 8, 60), (12, 0, 0), (17, 10), (3, 25), 2), st); y = 247; f_ = 'scared' if v < .75 else 'alone'
        put_wren(L, x, y, B.key(1, dead(p, 1, 2, sway=6 * np.sin(t * 7) * (1 - st))), f_, 1.4); img = V.contact(img, x, 246, 40, 7, .55 * min(1, w_)); img = fig(img, L, [(420, 20, 420, 380, .5)], .42, rnd=8)
        if 0 < v - l0 < .3: k = (v - l0) / .3; img = V.air(img, .16 * (1 - k) * np.clip(1 - np.hypot((XX - x) / (40 + 90 * k), (YY - 246 + 10 * k) / (10 + 16 * k)), 0, 1), np.array((.7, .8, 1.), np.float32))
    sx = 3 if 0 <= v - b0 < .03 or 0 <= v - l0 < .03 else 0; img = np.roll(img, sx, 0); return push(V.grade(img), 1.04 + .10 * go(v, b0, .5), 250, 170)
HITS['c6_out'] = [('boards burst', .16), ('body lands', .40), ('board falls', .52), ('board falls', .58)]
if __name__ == '__main__':
    bg = np.full((H, W, 3), (70, 52, 44), np.uint8); a = [lay(bg, old_bust(*q)) for q in (('calm', 0, 0, 'calm', 0), ('sad', 3, 1, 'sad', 2))]
    L = Layer(); old_man(L, 70, 230); old_man(L, 170, 230, tool=100, near=(16, -6), far=(20, 14)); old_man(L, 280, 230, -1, near=(22, 0), open_=True, k=2); put_wren(L, 370, 230, B.key(1, B.STAND), 'look', 1.3); i = lay(bg, L); o = np.zeros((H, W), bool); S.stamp(o, girl(20, 110, 1.6), 425, 230); a += [darken(i, o)]
    L = Layer(); [old_man(L, 60 + 90 * j, 230, 1, z=1., k=2 * j) for j in range(5)]; a += [lay(bg, L)]
    Image.fromarray(up(np.vstack([np.hstack(a[:2]), np.hstack(a[2:])]), 2)).save(sys.argv[1])
    if len(sys.argv) > 2: L = room(); Image.fromarray(up(np.vstack([view(L, [(240, 150, 420, 260, 1.)], .35, cx) for cx in (0, 260, 520)]), 2)).save(sys.argv[2])
