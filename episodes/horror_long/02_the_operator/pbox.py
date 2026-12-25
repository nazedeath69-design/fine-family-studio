# The red phone box of The Operator, outside and inside. For everybody: see the docstrings of outside, outside_parts, roadside, inside, inside_pic, receiver, small_receiver, clock_face, cardtop, lowglass. Then every shot of module 'pbox'.
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); L_ = os.path.dirname(D); sys.path[:0] = [p for p in (D, L_) if p not in sys.path]; sys.path.append(f'{L_}/01_the_passenger')
import stop as P
from engine.wpx import *
from stop import once, conifer, fog, bloom, over, place, rain, _px
wren = P.wren; S, crv, grow, part, tone, step, strand, lock, tube = (getattr(wren, n) for n in ('S', 'crv', 'grow', 'part', 'tone', 'step', 'strand', 'lock', 'tube'))
FOOT, MID = 236, 240   # outside(): the box stands on this line, its middle is here
R = lambda v: int(np.floor(v + .5))

# ---------------------------------------------------------------- the box from outside. Units: 1 = one pixel at size z 1 (150 high); x from the middle, y up from the foot
_F3 = dict(T='111 010 010 010 010', E='111 100 110 100 111', L='100 100 100 100 111', P='111 101 111 100 100', H='101 101 111 101 101', O='111 101 101 101 111', N='110 101 101 101 101')
def tiny(L, x, y, t, mat, s, glow=0):   # letters 3 wide, 5 high
    for i, c in enumerate(t):
        for j, r in enumerate(_F3[c].split()):
            for k in range(3):
                if r[k] == '1': L.put(L.rect(x + i * 4 + k, y + j, 1, 1), mat, s, glow)
COLS = ((.0, .17), (.22, .78), (.83, 1.))   # narrow, wide, narrow
def panes(L, q, rows=8, bar=1.):   # q = corners TL TR BR BL of the glazed field -> list of pane masks
    A = np.array(q, float); at = lambda u, v: (A[0] * (1 - u) + A[1] * u) * (1 - v) + (A[3] * (1 - u) + A[2] * u) * v; o = []; hh = np.hypot(*(A[3] - A[0]))
    for a, b in COLS:
        for j in range(rows): v0, v1 = j / rows, (j + 1) / rows - (bar + 1) / hh; o.append(L.poly([at(a, v0), at(b, v0), at(b, v1), at(a, v1)]))
    return o
def _wear(L, k, era, seed=5, sz=7):   # old paint: chalky patches, bare grey spots, rust that ran down
    if era == 'then': return
    b, g = blobs(L.m.shape, seed, sz, 2), streaks(L.m.shape, seed, 4, 15, axis=0); h_ = .62 if sz < 14 else .78; step(L, k & (b > h_), 1); step(L, k & (b < -h_), -1); step(L, k & (sz > 13) & (streaks(L.m.shape, seed + 3, 3, 12) < -.9) & (b < .1), -1)
    q = k & (blobs(L.m.shape, seed + 1, sz - 2, 2) > (.80 if sz < 20 else .93)); L.m[q] = MATS['wood2']; step(L, q & ~sh(q, 0, 1), -2); q = k & (g > .8) & (b < .1) & (L.yy > 150); L.m[q] = MATS['wood']
@cached
def _box(z, era, open_, on, strip=1):
    B, F = Layer(), Layer(); X = lambda x: MID + R(x * z); Y = lambda y: FOOT - R(y * z); then = era == 'then'; lit = on > .3; r = np.random.default_rng(7); n = 5 if then else 4
    pt = lambda *p: [(X(a), Y(b)) for a, b in p]; w1 = max(1, R(z)); k = lambda L, x0, y0, x1, y1: L.rect(X(x0), Y(y1), X(x1) - X(x0), Y(y0) - Y(y1))
    # what the glass shows: lit fog, the far frame, the black phone on its board, the floor
    gm = 'glow' if lit else 'sky'; h = (FOOT - B.yy) / z; g = np.clip(.10 + h / 126 * .62, .06, .80) + .05 * blobs(B.m.shape, 3, 13, 2) if lit else .16 + .1 * h / 126
    f = B.poly(pt((-33, 129), (17, 129), (34, 125), (34, 5), (17, 2), (-33, 2))); B.put(f, gm, g)
    for x in (-24, -18): B.put(k(B, x, 4, x + 1.6, 127), 'red' if lit else 'coat', S(3 if x < 0 else 2))
    for j in range(9): B.put(k(B, -32, 6 + j * 14, 14, 7 + j * 14) & (B.xx < X(-2)), 'red' if lit else 'coat', S(3 if j > 4 else 2))
    q = k(B, -10, 24, 11, 122); B.put(q, 'wood2', np.clip(.22 + h / 126 * .36, 0, .6)); B.rim(q, -1, 0, .16, -.1); B.put(k(B, -33, 2, 34, 7), 'road', S(3)); B.put(k(B, -33, 6.5, 14, 7.5), 'wood', S(4))
    q = B.poly(pt((-7, 104), (-5, 107), (6, 107), (8, 104), (8, 66), (-7, 66))); part(B, q, 'coat', 3); B.rim(q, -1, -1, .22, -.1); d = B.ell(X(.5), Y(80), 5 * z, 5 * z); B.put(d, 'metal', S(5)); B.put(B.ell(X(.5), Y(80), 2.4 * z, 2.4 * z), 'coat', S(3))
    if z > 1.2:
        for a in range(10): B.put(B.rect(X(.5) + R(3.7 * z * np.cos(a * .6 - .9)), Y(80) + R(3.7 * z * np.sin(a * .6 - .9)), 1, 1), 'void', S(3))
        B.put(B.ell(X(-1), Y(97), 4.4, 4.4), 'metal', S(6)); B.put(B.ell(X(-1), Y(97), 3.2, 3.2), 'paper', S(6)); B.put(B.rect(X(-1), Y(97), 3, 1), 'void', S(0)); B.put(B.rect(X(4), Y(100), 1, 5), 'metal', S(6))
    B.put(k(B, -6, 111, 7, 116), 'paper' if strip else 'wood2', S(6 if then else 5)); B.put(k(B, -11, 92, -7, 93.5), 'metal', S(6))   # card, hook
    # frame: posts, side, front
    q = part(F, F.poly(pt((16, 139), (36, 134), (36, 2), (16, 0))), 'red', n - 2); tone(F, q & (F.xx >= X(34)), n - 1)
    side = panes(F, pt((20, 125), (32, 122), (32, 9), (20, 7.5)), 8, max(z, 1))
    q = part(F, k(F, -35, 0, 17, 139), 'red', n); tone(F, q & (F.xx < X(-33)), n + 1); tone(F, q & (F.xx >= X(15)), n - 1); L = F
    frontq = pt((-29, 126), (11, 126), (11, 8), (-29, 8)); fr = panes(F, frontq, 8, max(z, 1))
    if open_ <= 0: tone(F, k(F, -31.5, 4, 13, 5), n - 2); F.add(k(F, -31, 5, -30, 128) | k(F, 12, 5, 13, 128), -.14)   # the gap round the door
    F.add(k(F, -35, 0, 17, 4), -.1); F.add(k(F, -35, 4, 17, 5), .16)
    _wear(F, F.m == MATS['red'], era)
    hole = np.zeros(F.m.shape, bool)
    for q in ([k(F, -31, 5, 13, 128)] if open_ > 0 else fr) + side: hole |= q
    fm = (F.m > 0) & ~hole; near = grow(hole) & fm; F.add(near, np.where(F.yy < Y(60), .22, .10) * (1 if lit else 0)); F.add(near & sh(hole, 0, 1), .12 * lit)
    F.m[hole] = 0; F.s[hole] = 0
    # roof: dome, two bows, cornice, sign
    q = part(F, F.poly(crv(pt((-33, 140), (-24, 147), (-4, 150), (14, 149), (28, 144), (35, 137)), False) + pt((35, 135), (-33, 138))), 'red', n - 1); F.add(q & ~sh(q, 0, 1), .16)
    q = part(F, F.poly(crv(pt((-36, 141), (-22, 146.5), (-9, 148), (4, 146.5), (18, 141)), False) + pt((18, 138), (-36, 138))), 'red', n); F.add(q & ~sh(q, 0, 1), .2); _wear(F, q, era, 9)
    q = part(F, F.poly(crv(pt((18, 141), (27, 142.5), (37, 136)), False) + pt((37, 133), (18, 138))), 'red', n - 2); F.add(q & ~sh(q, 0, 1), .14)
    q = k(F, -37, 137.4, 18, 139) ; F.put(q, 'red', S(n + 1)); F.put(sh(q, 0, w1), 'red', S(1)); F.put(k(F, -36, 127, 17, 128.4), 'red', S(n + 1 if lit else n)); F.put(k(F, -36, 126, 17, 127), 'red', S(1))
    s = k(F, -28, 128.6, 10, 136.6); F.put(grow(s) & ~s, 'void', S(3)); F.put(s, 'glow' if lit else 'paper', .70 if lit else .34); F.add(s & (F.yy < Y(135)), .12); sg = F.poly(pt((20, 134.5), (33, 131.5), (33, 125), (20, 127.5))); F.put(sg, 'glow' if lit else 'paper', .54 if lit else .26)
    if z < 1: pass   # too small for letters: only the lit sign
    elif z < 1.3: tiny(F, X(-9) - 17, Y(136.6) + 2, 'TELEPHONE', 'wood', S(1))
    else: F.text(X(-9) - 26, Y(136.6) - 1, 'TELEPHONE', 'wood', S(1), 8)
    for i in range(5): F.put(L.rect(X(22 + i * 2.2), Y(130.5 - i * .5), 1, max(2, R(2 * z))), 'wood', S(2))
    # plinth of old concrete, grass
    q = part(F, F.poly(pt((-38, 1), (17, 1), (39, 4), (39, 1), (18, -3), (-38, -3))), 'pale', 3); F.add(q & ~sh(q, 0, 1), .14); F.add(q & (F.xx > X(18)), -.12); step(F, q & (blobs(F.m.shape, 6, 7, 2) > .4), -1)
    if open_ > 0:   # the leaf swings out to the left on its hinge
        a = np.radians(122 * open_); c, s_ = np.cos(a), np.sin(a); hx = -31; ex = hx + 44 * c; lo, hi = 5 - 9 * s_, 128 + 5 * s_; Q = pt((hx, 128), (ex, hi), (ex, lo), (hx, 5)); inn = open_ > .7
        q = part(F, F.poly(Q), 'red', n - 1 if inn else n); _wear(F, q, era, 21); A = np.array([(hx, 128), (ex, hi), (ex, lo), (hx, 5)], float); at = lambda u, v: tuple((A[0] * (1 - u) + A[1] * u) * (1 - v) + (A[3] * (1 - u) + A[2] * u) * v)
        if abs(ex - hx) * z > 9:
            pn = panes(F, pt(at(.07, .02), at(.93, .02), at(.93, .97), at(.07, .97)), 8, z); o = np.logical_or.reduce(pn) & q; F.put(o, 'fog2' if inn else gm, S(3) if inn else np.clip(g * .75, 0, 1)); F.add(grow(o) & q & ~o, .12)
            for p in pn[9:15:2]: F.put(p & q & ((F.xx - F.yy * .6).astype(int) % 15 < 2), 'fog1', S(5))
        F.put(F.line(pt((ex, hi), (ex, lo)), 1), 'red', S(n + 2))
    outline(B); outline(F)
    if not then:
        for x, a, b in ((-38, 3, 9), (20, 2, 7)): tufts(F, X(x), X(x + 13), Y(-3), 'grass', int(x + 90), a, R(b * z), .42, 2)
        c = side[13]; F.put(c & (F.line(pt((22, 66), (27, 60), (25, 54)), 1) | F.line(pt((27, 60), (31, 63)), 1)), 'white', S(6)); c = fr[13]   # one cracked pane
        for a in (((-20, 50), (-14, 45), (-13, 38)), ((-14, 45), (-7, 47), (-1, 43))): F.put(c & F.line(pt(*a), 1), 'white', S(6), .3 * lit) if open_ <= 0 else None
    elif open_ <= 0: F.put(k(F, -34.4, 30, -33.4, 120), 'red', S(6)); F.put(k(F, -34.4, 122, -33.4, 128), 'white', S(6))
    for j, q in enumerate(('#.#.#', '#.#.#', '#####', '.###.') if z < 1.3 else ('..#.#..', '#.#.#.#', '#.#.#.#', '#.#####', '.######', '..####.')):   # the child's print, low on the side glass
        for i, c in enumerate(q):
            if c == '#': F.put(L.rect(X(24) + i - (0 if z < 1.3 else 1), Y(41) + j, 1, 1), 'glow' if lit else 'fog1', S(5))
    for q in (fr[14:16] if open_ <= 0 else []) + side[10:14:3]: g_ = q & ((F.xx + F.yy * .6).astype(int) % 17 < 2) & (F.m == 0); F.put(g_, 'glow' if lit else 'fog1', S(5) if lit else S(4))   # light sliding on the glass
    return B, F
def outside_parts(era='now', open=0, on=1., z=1., strip=1):
    """(back, front): put figures between them (feet at FOOT - 2, middle near MID - 9). open 0 .. 1 (drawn in steps of a quarter), on = lamp (above .3 = lit). z = 1 (150 px) or 1.5 (225 px, for pictures of the box alone). strip = 0: Wren has taken the torn card (every picture of NOW after c3_card)."""
    return once(_box, z, era, R(open * 4) / 4, 1. if on > .3 else 0., strip)
def outside(era='now', open=0, on=1., strip=1):
    """The whole box as one layer: 150 px high, middle x 240, stands on y 236. Move it with place(layer, dx, dy) or compose offsets up to 24. strip as in outside_parts."""
    return once(_whole, era, R(open * 4) / 4, 1. if on > .3 else 0., 1., strip)
def _whole(*a): return merge(*outside_parts(*a))

# ---------------------------------------------------------------- the road it stands on
HZ = 128   # where the road goes into the fog
def _r_sky(vx): L = Layer(); L.put(L.m == 0, 'sky', np.clip(.13 + .0017 * (L.yy + 10) + .34 * np.clip(1 - np.hypot((L.xx - vx) / 250, (L.yy - HZ) / 110), 0, 1) + .10 * blobs(L.m.shape, 3, 54, 3), 0, .85)); return L
@cached
def _r_trees(vx, d):   # three depths on both sides of the road
    L = Layer(); mat = ('fog1', 'fog2', 'fog3')[d]; r = np.random.default_rng(31 + d); n = (44, 30, 15)[d]; sl = (.015, .035, .06)[d]
    for i in range(n):
        q = (8, 40, 118)[d] + 400 * ((i + r.random()) / n) ** 1.2; sd = 1 if i % 2 else -1; h = (46, 92, 170)[d] + q * (.30, .34, .36)[d]; conifer(L, vx + sd * q, int(HZ + q * sl + 8), int(h), int(h * .34), mat, int(r.integers(1e6)), (.38, .30, .23)[d])
    L.put(L.yy > HZ + 2 + np.abs(L.xx - vx) * sl + 2 * np.sin(L.xx / 9), mat, .36); L.add(L.m > 0, np.clip((L.yy - 76) / 90, 0, 1) * (.26, .19, .08)[d]); return L
@cached
def _r_ground(vx, foot):   # wet road out of the fog, widening into a lay-by in front of the box
    L = Layer(); g = streaks(L.m.shape, 6, 5, 24); b = blobs(L.m.shape, 4, 26, 2); d = np.maximum(0, L.yy - HZ); sd = 1 if vx < 240 else -1
    L.put(L.yy > HZ + 2 + np.abs(L.xx - vx) * .02, 'grass', np.clip(.30 + .05 * g + .0012 * d + .06 * b, 0, 1)); r = np.random.default_rng(3)
    for y in range(HZ + 14, foot + 4, 3): tufts(L, -PAD, W + PAD, y, 'grass', y, 1 + (y - HZ) // 34, 3 + (y - HZ) // 12, .28 + .0012 * (y - HZ), 5)
    c = L.poly(crv([(vx - sd * 190, 330), (vx - sd * 118, 236), (vx - sd * 64, HZ + 50), (vx - sd * 27, HZ + 20), (vx - sd * 14, HZ + 8), (vx - sd * 22, HZ + 3)], False) + crv([(vx - sd * 17, HZ + 3), (vx - sd * 6, HZ + 8), (vx + sd * 6, HZ + 20), (vx + sd * 34, HZ + 44), (vx + sd * 74, foot - 10), (vx + sd * 112, foot), (vx + sd * 200, foot + 3), (vx + sd * 420, foot + 5)], False) + [(vx + sd * 420, 330)])
    L.put(c, 'road', np.clip(.60 - .0012 * d + .06 * g + .07 * b, 0, 1)); e = c & ~sh(c, 0, 2); L.put(e, 'road', S(5)); L.put(sh(e, 0, 2) & c & ~e, 'road', S(1))
    for x in range(-PAD, W + PAD, 3):
        k = np.where(c[:, x + PAD])[0]
        if len(k) and r.random() < .7: tufts(L, x, x + 2, k[0] - PAD + 1, 'grass', x + 99, 1, 3 + max(0, k[0] - PAD - HZ) // 12, .34, 2)
    y = HZ + 7.
    while y < 300: h = (y - HZ + 3) * .15; f = lambda y: vx - sd * (11 + (y - HZ) * .20 + 7 * np.exp(-(y - HZ) / 7)); w_ = (y - HZ) * .03; L.put(L.poly([(f(y) - w_, y), (f(y) + w_, y), (f(y + h) + w_ * 1.2, y + h), (f(y + h) - w_ * 1.2, y + h)]) & (g > -.9), 'white', np.clip(.44 + .1 * g, 0, 1)); y += h * 2.6
    return L
@cached
def _r_poles(vx):   # telephone poles that lead out of the fog; their wires are gone
    import pwoods; L = Layer(); sd = 1 if vx < 240 else -1
    for q, m, s_ in ((7, 'fog1', .60), (15, 'fog1', .48), (30, 'fog2', .46), (58, 'fog2', .32), (112, 'fog3', .28)): pwoods.pole_(L, vx - sd * (12 + R(q * 1.3)), HZ + 3 + R(q * .30), 18 + R(q * 1.5), m, s_, max(1, q // 15), q > 100)
    return L
def _r_wet(foot): b = blobs((H, W), 91, 30, 3); s_ = streaks((H, W), 92, 8, 30); return (YY > foot + 1) & (b * .7 + .45 * s_ > -.62 + (YY - foot) / 200)
def _r_front(vx):   # black branches near the lens, upper corners, and grass at the lower ones
    L = Layer(); a = W + 6 if vx < 240 else -6; sd = -1 if vx < 240 else 1; branch(L, a, 58, 90 - sd * 66, 74, 6, 'near', 12, .36, 4); foliage(L, [(a + sd * x, y, p, q) for x, y, p, q in ((-6, -4, 48, 20), (46, -12, 40, 14), (2, 22, 26, 18), (86, -17, 30, 10))], 'near', 13, base=.36, amp=.34, dens=.5)
    return L
def _drift(t): b = once(P._bank); s_ = int(t * 4) % 480; return b[0][:, 480 - s_:960 - s_]
def _drifts(): return blobs((H, W), 73, 60, 2)
def _placed(L, dx, dy): return place(L, dx, dy)
def _bell(z):   # the outside ringer, a nickel dome under the eaves
    L = Layer(); x, y = MID + R(40 * z), FOOT - R(118 * z); part(L, L.rect(x - 4, y - 1, 4, 3), 'metal', 3); k = part(L, (L.ell(x + 1, y + 1, 4.4 * z, 4 * z)) & (L.yy <= y + 2 * z), 'metal', 5); L.rim(k, -1, -1, .25, -.2); L.put(L.rect(x - R(3 * z), y + R(2 * z) + 1, R(8 * z), 1), 'metal', S(7)); L.put(L.rect(x + 1, y + R(2 * z) + 2, 1, 2), 'metal', S(4)); return L
def snowfall(img, t): return P.flakes(img, t, False, .15)
def roadside(t, era='now', on=1., figs=(), before=(), open=0, weather='', x=314, bell=0, drift=0., z=1., vx=None, fogk=1., mist=0., dim=1., swing=None, strip=1, foot=None):
    """-> finished picture: the box beside the wet night road, its middle at x, its foot at y 206 (z 1) or 226 (z 1.5). on = lamp 0..1, open = door 0..1, weather '' 'rain' 'snow', drift in pixels (about -6..6).
    figs = [(Layer, dx, dy[, light])] inside the box, before = the same but in front of it; both in the coordinates of outside() (middle 240, foot 236): they move with the box. swing not None: the receiver hangs off the hook, swing = its turn (0..3). strip = 0: the torn card is gone (now, after c3_card)."""
    foot = foot or (206 if z == 1 else 226); vx = vx if vx is not None else 150 if x > 200 else 380; fl = on * (1 + .015 * np.sin(t * 9) + .01 * np.sin(t * 23)); D_ = R(drift); bx = x - MID + D_; by = foot - FOOT; cy = foot - R(80 * z)
    pool = lamp(x + D_, foot + 3, 128 * z, fl, 1.35, .42); air = lamp(x + D_, cy, 130 * z, fl); am = .80 * dim
    pr = [(once(_r_sky, vx), D_ * .15, 0, dim), (once(_r_trees, vx, 0), D_ * .3, 0, (.94 + .16 * air) * dim), (once(_r_trees, vx, 1), D_ * .5, 0, (.84 + .34 * air) * dim), (once(_r_poles, vx), D_ * .6, 0, .9 * dim), (once(_r_trees, vx, 2), D_ * .75, 0, (.72 + .6 * air) * dim), (once(_r_ground, vx, foot), D_, 0, .62 * dim + .80 * pool)]
    B, F = outside_parts(era, open, on, z, strip); li = .30 + .74 * fl if on > .3 else .62 * dim; put = lambda q, l: pr.append((q[0], q[1] + bx, q[2] + by, (q[3] if len(q) > 3 else 1) * l) if abs(q[1] + bx) <= PAD and abs(q[2] + by) <= PAD else (once(_placed, q[0], int(q[1] + bx), int(q[2] + by)) if q[0] is B or q[0] is F else place(q[0], int(q[1] + bx), int(q[2] + by)), 0, 0, (q[3] if len(q) > 3 else 1) * l))
    put((B, 0, 0), li if on > .3 else .8); [put(q, .22 + .74 * fl) for q in figs]
    put((once(_bell, z), bell, 0), .62 * dim + .5 * fl)
    if swing is not None: put((once(_hung, z, R(swing * 2) / 2 % 4, era), 0, 0), .4 + .7 * fl)
    put((F, 0, 0), (.74 * dim + .30 * fl)); [put(q, .66 * dim + .35 * pool + .62 * air) for q in before]
    img = compose(pr, mirror=(foot + 3, H, once(_r_wet, foot), .86)); X0 = x + D_; far = np.clip(1.12 - np.abs(YY - HZ - 6) / np.where(YY < HZ + 6, 52, 44), 0, 1) * (.62 + .5 * _drift(t)) * fogk; far = np.floor(far * 7 + BAYER * .95) / 7 * .78; mine = np.zeros((H, W), bool)
    for q in (B, F): yy, xx = np.where(q.m[PAD:-PAD, PAD:-PAD] > 0); yy, xx = yy + by, xx + bx; k_ = (yy >= 0) & (yy < H) & (xx >= 0) & (xx < W); mine[yy[k_], xx[k_]] = True
    near = np.zeros((H, W), bool)
    for q in before: near |= place(q[0], int(q[1] + bx), int(q[2] + by)).m[PAD:-PAD, PAD:-PAD] > 0
    far[mine | near] = 0; mix_ = np.clip(1 - np.hypot(XX - X0, (YY - cy) * 1.1) / (170 * z), 0, 1)[..., None] * fl * (on > .3); col = np.array((70, 108, 130)) * (1 - mix_) + np.array((158, 104, 84)) * mix_; img = (img + (col * dim - img) * far[..., None]).astype(np.uint8)
    if weather == 'snow':
        g_ = once(_r_ground, vx, foot).m[PAD:PAD + H, PAD - D_:PAD - D_ + W] == MATS['grass']; g_ &= ~mine & ~near; n_ = np.floor((.5 + .30 * once(_mb) + .22 * once(_drifts)) * 5 + BAYER * .8)[g_][:, None] / 5; img[g_] = (img[g_] * .42 + (np.array((66, 84, 106)) + np.array((46, 50, 48)) * n_) * dim).astype(np.uint8); cap = np.zeros((H, W), bool); cap[max(0, by):, :] = place(F, bx, by).m[PAD:-PAD, PAD:-PAD][max(0, by):] > 0; top = cap & (np.cumsum(cap, 0) <= 3 + (once(_mb) > .1)) & (YY < foot - 118 * z); img[top] = (196, 210, 220); img[top & ~sh(top, 0, -1)] = (124, 146, 168)
    if on > .3:
        img = bloom(img, X0 - 6, foot - R(96 * z), R(120 * z), (206, 96, 50), .30 * fl, 7); img = bloom(img, X0 - 9 * z, foot - R(132 * z), R(34 * z), (255, 196, 110), .22 * fl, 4)
    img = fog(img, t, .62 * fogk, 84, (74, 106, 128)); warm = np.clip(1 - np.hypot((XX - X0) / (150 * z), (YY - foot + 14) / (70 * z)), 0, 1) * fl
    img = over(img, [(once(_r_front, vx), R(D_ * 1.6), 0, .8)])
    if weather == 'rain': img = rain(img, t, False, .8)
    if weather == 'snow': img = snowfall(img, t)
    b = fog(img, t * 1.6 + 60, .55 * fogk, foot - 62, (92, 122, 140)); q = fog(img, t * 1.6 + 60, .60 * fogk, foot - 62, (206, 132, 84)); return np.where((np.floor(warm * 5 + BAYER) / 5 > .30)[..., None], q, b)   # low fog, warm where the lamp reaches it

# ---------------------------------------------------------------- the receiver: painted at any size and turn from its real shape
def _recv(z, q):   # q quarter turns: 0 cups to the right, 1 towards us, 2 to the left, 3 away. Hangs from its cord at (240, 40)
    L = Layer(); a = q * np.pi / 2; c, s_ = np.cos(a), np.sin(a); x, y = 240 + 6 * c * z, 40; big = z > .6; T = lambda *p: [(x + u * z, y + v * z, max(1., r * z)) for u, v, r in p]
    def handle():
        k = tube(L, T((-6 * c, 4, 5), (-9 * c, 16, 8.5), (-14 * c, 40, 8), (-15 * c, 62, 7.4), (-14 * c, 86, 8), (-9 * c, 110, 9), (-5 * c, 116, 8)), 'coat', 3 if big else 3.4, 1.5)
        if big: L.put(strand(L, [(x + (-14 * c + 2) * z, y + 22 * z), (x + (-18 * c + 2.5) * z, y + 50 * z), (x + (-18 * c + 2.5) * z, y + 74 * z), (x + (-14 * c + 2) * z, y + 100 * z)]) & k, 'metal', S(6)); L.put(strand(L, [(x + (-16 * c - 5) * z, y + 34 * z), (x + (-19 * c - 5) * z, y + 62 * z), (x + (-16 * c - 5) * z, y + 92 * z)]) & k, 'sky', S(5))
    def cups():
        for v, r in ((17, 17), (103, 19)):
            n = 14; k = np.zeros(L.m.shape, bool); rx = max(2.2 / z * (z < .6) + 3 * (z >= .6), abs(s_) * r)
            for i in range(n + 1): u = -4 * c + (19 * c) * i / n; w_ = 1 - .28 * (1 - i / n) ** 2; k |= L.ell(x + u * z, y + v * z, rx * w_ * z, r * w_ * z)
            part(L, k, 'coat', 3); L.add(k & ~sh(k, -2 if big else -1, 1), .2); L.add(k & ~sh(k, 1, -1), -.12)
            if big: L.put(k & ~sh(k, -1, 1) & (L.yy < y + v * z), 'metal', S(6))
            f = L.ell(x + 15 * c * z, y + v * z, rx * z, r * z)
            if s_ > .3:   # we look into the cup
                L.put(f, 'coat', S(4)); L.add(f & ~sh(f, 1, -1), .2); g = L.ell(x + 15 * c * z, y + v * z, rx * .74 * z, r * .74 * z); L.put(g, 'coat', S(2 if big else 1))
                if big:
                    for m_, e in ((1, 0), (6, .5)):
                        for i in range(m_): w_ = i * np.pi / 3; L.put(L.ell(x + 15 * c * z + np.cos(w_) * rx * e * z, y + v * z + np.sin(w_) * r * e * z, max(.8, 2 * abs(s_)), 2), 'void', S(0)); L.put(L.rect(R(x + 15 * c * z + np.cos(w_) * rx * e * z), R(y + v * z + np.sin(w_) * r * e * z) + 2, 1, 1), 'metal', S(4))
            elif abs(s_) < .3 and big: e = k & (L.xx > x + (11 * z if c > 0 else -99)) if c > 0 else k & (L.xx < x - 11 * z); L.add(e, .14)
    (handle(), cups()) if s_ >= -.3 else (cups(), handle()); return outline(L)
def receiver(turn=0):
    """The black receiver hanging from its cord, big (about 125 px). turn = 0..3 quarter turns (halves are drawn too: .5, 1.5 ...): 0 cups to the right, 1 towards us, 2 to the left, 3 away. The cord comes down to (240, 40); draw it yourself: 2 px, straight up."""
    return once(_recv, 1., R(turn * 2) / 2 % 4)
def small_receiver(turn=0):
    """The same, small, for the woods: 34 px long. The cord comes down to (240, 40)."""
    return once(_recv, .28, R(turn * 2) / 2 % 4)
@cached
def _hung(z, q, era='then'):   # off the hook in the box, cord from the phone's foot; box coordinates
    L = Layer(); X = lambda u: MID + R(u * z); Y = lambda v: FOOT - R(v * z); k = L.line(crv([(X(a), Y(b)) for a, b in (((-5, 67), (-8, 60), (-15, 56), (-17, 50), (-17, 44)) if era == 'then' else ((33, 17), (20, 11), (2, 14), (-6, 34), (-10, 50), (-15, 53), (-17, 44)))], False), 1); L.put(k, 'coat', S(1)); r = _recv(.15 * z, q); return merge(L, place(r, X(-17) - 240, Y(44) - 40))

# ---------------------------------------------------------------- small things that others need too
def cardtop():
    """The torn strip NEVER HANG UP FIRST: x 140 .. 340, y 114 .. 162, torn along the top. The very card of the exchange (exch_now), so the two halves fit."""
    import exch_now; return exch_now._card('low')
CLOCK = (240, 104, 62)
def _dialface(L, x, y, r, big=True):   # a round nickel clock: bezel, cream face
    a = np.arctan2(L.yy - y, L.xx - x); q_ = .5 + .30 * np.cos(a + 2.2) + .12 * np.cos(a * 3 + .5)
    k = L.ell(x, y, r + (9 if big else 2), r + (9 if big else 2)); L.put(grow(k) & ~k, 'void', S(1)); L.put(k, 'metal', np.clip(q_ + .12, .1, .95))
    if big: L.put(L.ell(x, y, r + 5, r + 5), 'metal', np.clip(1 - q_, .1, .8))
    f = L.ell(x, y, r, r); L.put(L.ell(x, y, r + 1.4, r + 1.4) if big else f, 'void', S(1)); L.put(f, 'paper', np.clip(.72 - .10 * np.hypot(L.xx - x, L.yy - y) / r + .08 * blobs(L.m.shape, 12, 17, 2), .1, .84))
    if not big: return f
    step(L, f & ~sh(f, 2, 3), -2); step(L, f & (blobs(L.m.shape, 32, 12, 2) > .66), -1)
    for i in range(60):
        w_ = i * np.pi / 30; n = 7 if i % 5 == 0 else 3; L.put(L.line([(x + np.sin(w_) * (r - 3), y - np.cos(w_) * (r - 3)), (x + np.sin(w_) * (r - 3 - n), y - np.cos(w_) * (r - 3 - n))], 2 if i % 5 == 0 else 1), 'wood', S(1))
    for i in range(1, 13):
        w_ = i * np.pi / 6; t = str(i); tw = _tw(t, 8, True); L.text(R(x + np.sin(w_) * (r - 17) - tw / 2) + 1, R(y - np.cos(w_) * (r - 17)) - 5, t, 'wood', S(1), 8, True)
    return f
def _tw(t, size, bold=False): return ImageDraw.Draw(Image.new('L', (4, 4))).textlength(t, fnt(size, bold))
def _hand(L, x, y, w_, ln, wd, mat='void', n=1, tail=8):   # one drawn hand of the clock
    c, s_ = np.sin(w_), -np.cos(w_); P_ = lambda u, v: (x + c * u - s_ * v, y + s_ * u + c * v); k = L.poly([P_(-tail, wd * .7), P_(ln * .72, wd), P_(ln, 0), P_(ln * .72, -wd), P_(-tail, -wd * .7)]) | L.line([P_(-tail, 0), P_(ln, 0)], 1); L.put(k, mat, S(n)); return k
def clock_face():
    """The small clock of the phone, seen close: middle (240, 104), radius 62 (71 with its nickel rim). Hour and minute hand say 3:13; the second hand is a layer of its own: second_hand(k)."""
    return once(_clock)
HANDS = ((np.radians(96.5), 32, 3.2), (np.radians(78), 47, 2.2))
def _clock():
    L = Layer(); x, y, r = CLOCK; f = _dialface(L, x, y, r)
    o = L.copy(); q = np.logical_or.reduce([_hand(o, x + 2, y + 3, *h) for h in HANDS]); step(L, q & f, -2)
    for h in HANDS: q = _hand(L, x, y, *h, 'coat', 2); L.put(q & ~sh(q, 0, 1), 'metal', S(5))
    return L
def second_hand(k=0.):
    """The red second hand, k degrees past the mark where it stopped (-6 .. 12 used)."""
    return once(_second, R(k))
def _second(k):
    L = Layer(); x, y, r = CLOCK; w_ = np.radians(222 + k); _hand(L, x, y, w_, r - 8, .6, 'red', 5, 16); L.put(L.ell(x - np.sin(w_) * 14, y + np.cos(w_) * 14, 3, 3), 'red', S(5)); L.put(L.ell(x, y, 4, 4), 'metal', S(3)); L.put(L.ell(x - .6, y - .8, 2.4, 2.4), 'metal', S(6)); return L

# ---------------------------------------------------------------- inside, half close: the wall with the phone
HOOK, HOLE, PRINT = (204, 146), (120, 190), (346, 192)   # inside(): fork of the hook; hole in the glass where the cord goes out; the child's print
PX = 256   # middle of the phone
def _in_out():   # what is outside the panes: fog, pale trunks
    L = Layer(); L.put(L.m == 0, 'fog3', np.clip(.52 - .0014 * np.abs(L.xx - 240) + .16 * blobs(L.m.shape, 23, 44, 3) - .0008 * L.yy, 0, .8))
    for x, w_, n in ((104, 9, .40), (142, 14, .30), (334, 8, .42), (372, 15, .30), (30, 17, .22), (446, 20, .2)): P.trunk(L, x, -PAD, 250, w_, 'fog3', x, n, -1, x % 7 - 3)
    return L
def _hand_print(L, x, y, h):   # a child's right hand, h pixels high, seen as grease on glass -> its mask
    z = h / 30; k = L.ell(x, y + 5 * z, 8.4 * z, 8 * z) & ~L.ell(x + 1.5 * z, y + 7 * z, 2.6 * z, 2 * z)
    for u, a, n in ((-6.4, -15, 9.5), (-2.3, -4, 12), (2, 5, 11.6), (6, 15, 9)):
        c, s_ = np.sin(np.radians(a)), np.cos(np.radians(a)); q = lambda p, o: (x + (u + c * n * p + o) * z, y + (-3 - s_ * n * p) * z)
        for p0, p1 in ((0, .42), (.54, .74), (.86, 1.12)): k |= L.poly([q(p0, -1.5), q(p0, 1.3), q(p1, 1.2), q(p1, -1.2)])
        k |= L.ell(*q(1.05, 0), 1.9 * z, 1.9 * z)
    return k | L.ell(x + 10.5 * z, y + 3 * z, 2 * z, 3.4 * z) | L.ell(x + 13 * z, y - 1.4 * z, 2 * z, 2.6 * z)
def _in_wall(era, print_):
    L = Layer(); then = era == 'then'; n = 5 if then else 4; glass = np.zeros(L.m.shape, bool)
    fr = part(L, L.rect(-PAD, -PAD, W + 2 * PAD, H + 2 * PAD), 'red', n, False)
    # back wall x 80 .. 400: panes left and right of the board; the side walls run towards us
    for x0, x1 in ((90, 100), (106, 166), (314, 374), (380, 390)):
        for j in range(5): glass |= L.rect(x0, 8 + j * 41 - 8 * (j == 0), x1 - x0, 37 + 8 * (j == 0))
    for sd in (-1, 1):
        q = lambda u, v: (240 + sd * (166 + u * 110), 104 + (v - 104) * (1 + u * .55))
        for u0, u1 in ((.05, .22), (.28, .82), (.88, 1.2)):
            for j in range(5): glass |= L.poly([q(u0, 8 + j * 41), q(u1, 8 + j * 41), q(u1, 45 + j * 41), q(u0, 45 + j * 41)])
    _wear(L, fr, era, 41, 14); L.m[glass] = 0; bars = L.m > 0; lx = np.clip(1 - np.hypot(L.xx - 240, (L.yy + 10) * .8) / 330, 0, 1); L.s = np.where(bars, np.clip(L.s * (.62 + .62 * lx), .05, .93), L.s)
    L.add(bars & ~sh(bars, 0, 1), .16); L.add(bars & ~sh(bars, 0, -1), -.22); L.add(bars & ~sh(bars, 1, 0) & (L.xx > 240), .10); L.add(bars & ~sh(bars, -1, 0) & (L.xx < 240), .10)
    q = np.abs(L.xx - 240); L.add(bars & (q > 160) & (q < 163), .2); L.add(bars & (q >= 163), -.10)
    b = part(L, L.rect(172, -PAD, 136, 238), 'wood2', 4 if then else 3); g = streaks(L.m.shape, 61, 5, 22, axis=0); L.s[b] = np.clip((.50 if then else .42) - .0011 * L.yy[b] + .05 * g[b] + .06 * blobs(L.m.shape, 62, 24, 2)[b], .05, .8); L.rim(b, 1, 0, .14, -.14)
    for x in (178, 301):
        for y in (12, 204): L.put(L.ell(x, y, 1.7, 1.7), 'metal', S(6)); L.put(L.rect(x, y, 1, 1), 'void', S(1))
    if not then:   # years of strangers scratched into the paint
        for x, y in ((181, 70), (182, 98), (294, 40), (179, 176)):
            for i in range(4): L.put(L.rect(x + i * 2, y + i % 2, 1, 6), 'wood2', S(5))
            L.put(L.line([(x - 1, y + 5), (x + 7, y + 1)], 1), 'wood2', S(5))
    q = L.yy > 212; L.put(q, 'wood', np.clip(.26 + .06 * streaks(L.m.shape, 63, 6, 20) + .1 * lx, 0, 1)); L.put(L.rect(-PAD, 211, W + 2 * PAD, 2), 'red', S(n + 1)); L.put(L.rect(-PAD, 213, W + 2 * PAD, 2), 'void', S(1))
    for x, y, m_ in ((112, 14, 24), (330, 58, 26), (120, 98, 20), (352, 104, 18), (30, 40, 30), (440, 90, 30)):   # glints
        for o in (0, 4, 5): L.put(L.line([(x + m_ + o, y), (x + o, y + m_ * 1.3)], 1) & glass, 'fog1', S(3))
    if print_: k = _hand_print(L, *PRINT, 26) & glass; L.put(k, 'fog1', S(5)); L.put(k & (((L.xx + L.yy).astype(int)) % 3 == 0), 'fog1', S(4))
    if not then:
        x, y = HOLE; h = L.ell(x, y, 4, 3.4); L.put(grow(h) & ~h & glass, 'white', S(6)); L.put(h, 'void', S(0))
        for a in ((9, -11), (-10, -8), (13, 2), (-7, 7)): L.put(L.line([(x + a[0] * .4, y + a[1] * .4), (x + a[0] * .8, y + a[1]), (x + a[0] * 1.3, y + a[1] * 1.1)], 1) & glass & ~h, 'white', S(5))
    return L
def _in_phone(era):   # the black wall phone: x 212 .. 300, y 62 .. 194
    L = Layer(); x = PX; then = era == 'then'; q = L.poly(crv([(x - 44, 74), (x - 38, 64), (x, 61), (x + 38, 64), (x + 44, 74), (x + 45, 130), (x + 44, 186), (x + 38, 194), (x, 196), (x - 38, 194), (x - 44, 186), (x - 45, 130)])); L.put(sh(q, 4, 5), 'void', S(2)); part(L, q, 'coat', 3)
    v = np.clip(1 - (L.yy - 60) / 60, 0, 1); L.s[q] = np.clip(.32 + .16 * v[q] - .0016 * np.abs(L.xx - x + 14)[q], .1, .8)
    for d, n in ((2, 6), (3, 5)): L.put(q & sh(q, 0, d) & ~sh(q, 0, d + 1) & (L.yy < 90), 'metal', S(n))
    L.put(q & sh(q, 2, 0) & ~sh(q, 4, 0) & (L.yy > 78) & (L.yy < 180), 'metal', S(4)); L.put(q & sh(q, -2, 0) & ~sh(q, -3, 0) & (L.yy > 78), 'sky', S(4)); L.put(L.line([(x - 38, 106), (x + 38, 106)], 1), 'void', S(0)); L.put(L.line([(x - 38, 107), (x + 38, 107)], 1), 'metal', S(3))
    for a, b in ((-38, 70), (38, 70), (-38, 188), (38, 188)): L.put(L.ell(x + a, b, 1.7, 1.7), 'metal', S(6)); L.put(L.rect(x + a - 1, b, 3, 1), 'void', S(1))
    _dialface(L, x - 16, 86, 12, False)
    for i in range(12): w_ = i * np.pi / 6; L.put(L.rect(R(x - 16.5 + np.sin(w_) * 9.6), R(85.5 - np.cos(w_) * 9.6), 1, 1), 'wood', S(1))
    L.put(L.line([(x - 16, 86), (x - 10, 87)], 1) | L.line([(x - 16, 86), (x - 8, 84)], 1), 'void', S(0)); L.put(L.line([(x - 16, 86), (x - 21, 92)], 1), 'red', S(5))
    s_ = L.poly([(x + 11, 72), (x + 31, 72), (x + 34, 75), (x + 34, 98), (x + 31, 101), (x + 11, 101), (x + 8, 98), (x + 8, 75)]); part(L, s_, 'metal', 5); L.add(s_ & (L.yy < 78), .12); L.put(L.rect(x + 20, 77, 3, 18), 'void', S(0)); L.rim(s_, 1, -1, .15, -.15)
    L.put(L.ell(x + 22, 84, 4, 6) & ~L.rect(x + 14, 60, 6, 50), 'wood', S(6 if then else 5)); L.put(L.rect(x + 25, 80, 1, 6), 'wood', S(7))   # the coin that never went down
    x0, y0, r = x, 146, 31; L.put(L.ell(x0, y0, r + 2, r + 2), 'void', S(1)); a = np.arctan2(L.yy - y0, L.xx - x0); L.put(L.ell(x0, y0, r, r), 'metal', np.clip(.56 + .20 * np.cos(a + 2.1) + .10 * np.cos(2 * a), 0, .9)); L.put(L.ell(x0, y0, r - 1.6, r - 1.6) & ~L.ell(x0, y0, r - 2.6, r - 2.6), 'metal', S(3))
    for i in range(10):
        w_ = np.radians(-60 + i * 30); hx, hy = x0 + np.cos(w_) * 22, y0 - np.sin(w_) * 22; h_ = L.ell(hx, hy, 4.6, 4.6); L.put(h_, 'void', S(1)); L.put(L.rect(R(hx) - 1, R(hy) - 1, 2, 3), 'paper', S(5)); L.put(h_ & ~sh(h_, 0, -1), 'metal', S(7))
    L.put(L.ell(x0, y0, 12, 12), 'void', S(1)); L.put(L.ell(x0, y0, 10.6, 10.6), 'paper', S(5)); L.put(L.rect(x0 - 6, y0 - 3, 12, 1) | L.rect(x0 - 5, y0, 10, 1) | L.rect(x0 - 6, y0 + 3, 12, 1), 'wood', S(2)); L.put(L.line([(x0 + 23, y0 + 24), (x0 + 17, y0 + 17)], 3), 'metal', S(7)); L.put(L.line([(x0 + 24, y0 + 24), (x0 + 18, y0 + 17)], 1), 'metal', S(2))
    return outline(L)
def _in_hook(up):   # the forked lever at the phone's left side; up = nothing hangs on it
    L = Layer(); x, y = HOOK; y -= 4 * up; tube(L, [(x + 12, 142, 3), (x + 4, y + 1, 2.6), (x - 6, y + 2, 2.2)], 'metal', 5, 1.6)
    for o in (0, 5): tube(L, [(x - 5 - o, y + 3 + o * .4, 2), (x - 12 - o, y + 1 + o * .4, 2), (x - 14 - o, y - 5 + o * .3, 1.8)], 'metal', 5 + (o > 0), 1.5)
    L.put(L.rect(x + 8, 134, 4, 18), 'metal', S(4)); L.put(L.rect(x + 8, 134, 1, 18), 'metal', S(6)); return outline(L)
def _in_card(era, strip=1):   # over the phone: the torn strip, or the whole new card, or only the clean place where the strip was
    if not strip:
        L = Layer(); k = L.rect(192, 28, 97, 27); L.put(k, 'wood2', np.clip(.50 + .05 * streaks(L.m.shape, 61, 5, 22, axis=0), 0, .8)); L.put(k & ~sh(k, 0, 1), 'wood2', S(2)); L.put(k & ~sh(k, 0, -1), 'wood2', S(5))
        for x in (195, 285): L.put(L.rect(x, 51, 2, 2), 'wood', S(5))
        return L
    L = Layer(); x = 240; e = np.full(97, 20.)
    if era == 'now': import exch_now; e = np.array([28 + R(exch_now.tear(i / 96) * .5) for i in range(97)], float)
    Yt = np.full(L.m.shape[1], 999.); Yt[192 + PAD:289 + PAD] = e; k = (L.yy >= Yt[None]) & (L.yy < 55); L.put(sh(k, 1, 2), 'void', S(1)); L.put(k, 'paper', np.clip(.74 + .10 * blobs(L.m.shape, 8, 12, 2), 0, .86)); L.put(k & ~sh(k, 0, 1), 'white', S(7)); step(L, k & ~sh(k, 0, -1), -2)
    L.put(k & (L.rect(194, 52, 93, 1) | L.rect(194, 20, 1, 33) | L.rect(286, 20, 1, 33)), 'red', S(4))
    for i, t in enumerate(('NEVER HANG', 'UP FIRST')): L.text(R(x - _tw(t, 8, True) / 2), 31 + i * 9, t, 'void', S(3), 8, True)
    return L
def _in_recv(q, on):   # receiver on its hook (on) or hanging from the phone's foot
    if on: return place(_recv(.62, 0), HOOK[0] - 11 - 240, 126 - 40)
    L = Layer(); k = L.line(crv([(218, 184), (206, 196), (192, 190), (186, 172), (184, 164)], False), 2); part(L, k, 'coat', 2); L.put(k & ~sh(k, 0, 1), 'metal', S(4)); return merge(L, place(_recv(.36, q), 184 - 240, 160 - 40))
def inside(era='now', off=0, swing=None, mist=0., print_=1, strip=1):
    """[(Layer, dx, dy, light)] for compose(): the inside, half close. Phone x 212..300, y 62..194 on a board; card above it; hook (fork) at pbox.HOOK; panes left and right (what is outside is the first layer); hole for the cord at pbox.HOLE (now); child's print, 26 px, at pbox.PRINT.
    off = 1: the receiver is not on the hook. swing = None or 0..3: it hangs from its cord, turned so far (era 'then'). mist is drawn by inside_pic, not here. strip = 0: the torn card is gone (now, after c3_card)."""
    o = [(once(_in_out), 0, 0, 1), (once(_in_wall, era, print_), 0, 0, 1), (once(_in_card, era, strip), 0, 0, 1), (once(_in_hook, 1 if off else 0), 0, 0, 1), (once(_in_phone, era), 0, 0, 1)]
    if not off: o.append((once(_in_recv, 0, 1), 0, 0, 1))
    elif swing is not None: o.append((once(_in_recv, R(swing * 2) / 2 % 4, 0), 0, 0, 1))
    return o
def _glassmask(era, print_): m = once(_in_wall, era, print_).m[PAD:PAD + H, PAD:PAD + W]; return (m == 0) | (m == MATS['fog1'])
def inside_pic(t, era='now', on=1., off=0, swing=None, mist=0., print_=1, weather='', figs=(), dx=0, strip=1):
    """The same as a finished, living picture: lamp above (on 0..1), fog or 'rain' outside, mist 0..1 round the print. figs = [(Layer, dx, dy[, light])] in front of the phone, dx = slow drift in whole pixels (-12..12)."""
    dx = int(dx); fl = on * (1 + .015 * np.sin(t * 9) + .01 * np.sin(t * 23)); li = .26 + .30 * fl + lamp(240 + dx, -16, 330, .72 * fl, 1.15, 1); g = sh(once(_glassmask, era, print_), dx, 0); q = inside(era, off, swing, 0, print_, strip)
    out = fog(compose([(q[0][0], R(dx * .5), 0, .92)]), t, .9, 20, (80, 112, 132))
    if weather == 'rain': out = P.drops(rain(out, t, False, .7), t)
    img = over(out, [(L, dx, 0, l * li) for L, _, _, l in q[1:]])
    if mist > 0: img = _mistpatch(img, PRINT[0] + dx, PRINT[1], 34, mist, g, once(_pm, *PRINT, 26), dx)
    img = bloom(img, 240 + dx, -14, 150, (255, 196, 110), .34 * fl, 6)
    for f in figs:
        f = (*f, 1)[:4]; f = f if abs(f[1] + dx) <= PAD and abs(f[2]) <= PAD else (place(f[0], int(f[1] + dx), int(f[2])), -dx, 0, f[3]); img = over(img, [(f[0], int(f[1] + dx), int(f[2]), f[3] * li)])
    return img
def _pm(x, y, h): return _hand_print(Layer(), x, y, h)[PAD:PAD + H, PAD:PAD + W]
def _mb(): return blobs((H, W), 71, 14, 2)
def _mistpatch(img, x, y, r, k, glass, pm, dx=0):   # breath on the glass, in hard steps; where the hand was, the glass stays clear
    d = np.clip(1.25 * k + .16 * once(_mb) - np.hypot((XX - x) / 1.12, YY - y - 2) / r, 0, .75); d = np.floor(d / .75 * 5 + BAYER * .9) / 5 * .62 * glass; d = np.where(sh(pm, dx, 0), d * .12, d); return (img + (np.array((178, 196, 196)) - img) * d[..., None]).astype(np.uint8)

# ---------------------------------------------------------------- the glass, low down and close
LP, LH = (240, 88), (112, 172)   # the child's print, the hole
def _lg_out():   # fog outside, the wet road seen low, grass at the foot of the box
    L = Layer(); L.put(L.m == 0, 'fog3', np.clip(.60 - .0016 * np.abs(L.xx - 250) + .15 * blobs(L.m.shape, 25, 60, 3) - .0010 * L.yy, 0, .8))
    for x, w_, n in ((40, 20, .30), (96, 11, .44), (318, 10, .46), (372, 22, .32), (432, 13, .40)): P.trunk(L, x, -PAD, 176, w_, 'fog3', x, n, -1, x % 9 - 4)
    g = streaks(L.m.shape, 26, 6, 26); L.put(L.yy > 158 + 2 * np.sin(L.xx / 21), 'road', np.clip(.56 + .06 * g - .0006 * L.yy, 0, 1)); tufts(L, -PAD, W + PAD, 162, 'grass', 27, 3, 12, .34, 3); return L
def lowglass_back(t, on=1., out=None):
    """Finished picture: what one sees through the low pane (fog, wet road). Lay figures outside the box on it with over(), then call lowglass_front. out = the way of the cord outside, if it isn't the usual one."""
    img = compose([(once(_lg_out), R(3 * np.sin(t * .13)), 0, 1 + .22 * lamp(240, 220, 260, on))]); img = fog(fog(img, t, 1., 10, (84, 116, 136)), t * 1.7 + 30, .7, 110, (96, 124, 138))
    f = fog(img, t, 1., 60, (84, 116, 136)); q = cordline(img, out or OUT, 1, (58, 84, 100)); a = np.clip((352 - XX) / 170, .12, 1)[..., None]; return (f * (1 - a) + q * a).astype(np.uint8)   # the cord outside, seen through the glass
def _lg_frame():
    L = Layer(); k = L.m == 0; g = L.rect(74, 12, 332, 180) | L.rect(-PAD, 12, 82, 180) | L.rect(422, 12, 90, 180) | L.rect(74, -PAD, 332, 26) | L.rect(-PAD, -PAD, 82, 26) | L.rect(422, -PAD, 90, 26)
    L.put(k, 'red', S(4)); _wear(L, k, 'now', 51, 22); u = np.clip(1 - np.abs(L.xx - 240) / 420, 0, 1); L.s = np.clip(L.s * (.72 + .4 * u), .05, .9); L.m[g] = 0; b = L.m > 0
    for d, n in ((0, .20), (1, .08)): L.add(b & (sh(b, 0, d) if d else b) & ~sh(b, 0, d + 1), n)
    L.add(b & ~sh(b, 0, -1), -.2); L.add(b & ~sh(b, 1, 0) & (L.xx > 240), .12); L.add(b & ~sh(b, -1, 0) & (L.xx < 240), .12)
    s_ = L.yy > 208; L.put(s_, 'wood', np.clip(.30 + .07 * streaks(L.m.shape, 52, 6, 24) + .06 * blobs(L.m.shape, 53, 18, 2), 0, 1)); L.put(L.rect(-PAD, 208, W + 2 * PAD, 2), 'void', S(1)); L.put(L.rect(-PAD, 210, W + 2 * PAD, 1), 'wood', S(5))   # the ledge
    for x in (66, 414): L.put(L.ell(x, 200, 3, 3), 'metal', S(4)); L.put(L.rect(x - 2, 200, 4, 1), 'void', S(1))
    for x, y, m_ in ((96, 24, 50), (330, 96, 60), (440, 30, 40), (20, 80, 40)):
        for o in (0, 6, 7, 8): L.put(L.line([(x + m_ + o, y), (x + o, y + m_ * 1.3)], 1) & g, 'fog1', S(3))
    r = np.random.default_rng(54)
    for _ in range(60): x, y = r.integers(76, 404), 190 - int(28 * r.random() ** 2.5); L.put(L.rect(x, y, int(r.integers(1, 4)), 1) & g, 'fog2', S(2))   # dirt in the corners
    x, y = LH; h = L.poly([(x - 9, y - 2), (x - 4, y - 8), (x + 5, y - 7), (x + 9, y - 1), (x + 5, y + 7), (x - 5, y + 6)]); L.put(grow(h) & ~h, 'white', S(6)); L.put(h, 'void', S(1))
    for p in ([(-8, -4), (-17, -13), (-24, -12), (-38, -25)], [(-17, -13), (-20, -30), (-15, -45), (-19, -58)], [(-5, 6), (-12, 13), (-9, 21)]): L.put(L.line([(x + a, y + b) for a, b in p], 1) & g & ~h, 'white', S(4))   # straight, forked cracks on one side only: curved ones all round looked like a spider
    return L
def _lgm(): q = once(_lg_frame).m[PAD:PAD + H, PAD:PAD + W]; return (q == 0) | (q == MATS['fog1'])
def lowglass_front(img, t, mist=0., on=1., loose=True):
    """Adds the pane, its red frame (glass x 74..406, y 12..192), the hole for the cord at pbox.LH (112, 172), the child's print, 34 px high, middle (240, 88), and mist 0..1 round it. loose: inside, the cord just drops from the hole to the floor; False = the shot draws it itself."""
    fl = on * (1 + .015 * np.sin(t * 9)); pm = once(_pm, *LP, 34); q = pm & (once(_mb) > -.62); img = img.copy(); l_ = img[q].mean(1, keepdims=True) > 88; img[q] = (img[q] + (np.where(l_, (30, 50, 64), (150, 178, 184)) - img[q]) * np.where(l_, .62, .40 * (1 - min(1, mist * 1.6)))).astype(np.uint8)   # pale on the night, dark on something pale (her palm)
    if mist > 0: img = _mistpatch(img, *LP, 58, mist, once(_lgm), pm)
    img = over(img, [(once(_lg_frame), 0, 0, .40 + .62 * fl)]); return cordline(img, [LH, (120, 181), (128, 194), (126, 214), (119, 240), (121, 290)], 2) if loose else img
def lowglass(t, mist=0., on=1.): return lowglass_front(lowglass_back(t, on), t, mist, on)

# ================================================================ the shots
def cordline(img, pts, w=1, hi=(74, 96, 104)):   # the black cord on the finished picture: smooth, w px, lit upper edge
    im = Image.fromarray(img); d = ImageDraw.Draw(im); q = [(R(x), R(y)) for x, y in crv(pts, False, 9)]
    if w > 1: d.line([(x, y + 1) for x, y in q], fill=(4, 6, 10), width=w + 2)
    d.line([(x, y - 1) for x, y in q], fill=hi, width=1); d.line(q, fill=(6, 8, 13), width=w); return np.array(im)
def me(pose='ear', f='phone_stand', dx=0): return (once(_me, f, pose), dx, 0)   # Wren small, in the coordinates of outside(), standing in the box
def _me(f, *a): return lift(getattr(wren, f)(*a), MID - 9 - 118, FOOT - 1 - 363)
def drift(t, T, a, b): return a + (b - a) * float(ease(t / T))
def dust(img, t, n=12, seed=4, x0=40, x1=440):   # specks in the lamp light
    img = img.copy(); r = np.random.default_rng(seed); x, y, v, p = r.uniform(x0, x1, n), r.uniform(0, 200, n), r.uniform(2, 6, n), r.uniform(0, 6, n); _px(img, (x + 5 * np.sin(t * .5 + p)), (y + v * t) % 204, (232, 190, 120), .35 + .25 * np.sin(t * .9 + p)); return img
def ring(t, on=lambda t: True):   # one pixel left or right while the bell rings: two short bursts, then a rest
    q = t % 3.; return 0 if not on(t) or not (q < .55 or .8 < q < 1.35) else (-1, 0, 1, 0)[int(t * 15) % 4]

@cached
def _dark(h, k=0):   # her shape far off in the night, no blacker than the trunks round her; k = dialop.turn_head
    import dialop; L = dialop.turn_head(k, h); k = L.m > 0; q = L.s[k]; L.m[k] = MATS['fog3']; L.s[k] = .13 + .12 * (q - q.mean()) + .04 * streaks(L.m.shape, 8, 3, 20, axis=0)[k]; return L
def stands(img, L, x, foot, li=1., a=.8, low=.30):   # something far off (a layer, middle 240, feet 236) as the night leaves it to be seen: a = 1 clear .. 0 gone in the fog; low = how much the ground fog takes of its feet
    if a <= 0: return img
    L = once(_placed, L, R(x) - MID, R(foot) - FOOT); o = over(img, [(L, 0, 0, li)]); k = np.clip(a - low * np.clip(1 - (foot - YY) / 60, 0, 1) * (1.6 - a), 0, 1); return (img + (o.astype(np.float32) - img) * k[..., None]).astype(np.uint8)
def _bare():   # dead trunks at the edge of the light, left of the box
    L = Layer()
    for x, f, w_, n, b in ((166, 226, 9, .16, -9), (203, 234, 8, .18, 5), (274, 238, 8, .14, 6)): P.trunk(L, x, -PAD, f, w_, 'fog3', x, n, 1, b)
    branch(L, 168, 96, -40, 26, 2, 'fog3', 5, .16, 3); branch(L, 192, 118, -140, 22, 2, 'fog3', 8, .2, 3); return L
def _edge(k): return once(_bare) if k > 4 else merge(place(_dark(104, k), -20, -9), once(_bare))
def bank(img, x, y, rx, ry, a):   # one thick bank of fog, middle (x, y), soft and without dots; whatever is behind it is gone from sight. a 0..1
    if a <= 0: return img
    n = np.roll(once(_bankn), R(x) - 240, 1); d = np.clip((1.5 - np.hypot((XX - x) / rx, (YY - y) / np.where(YY < y, ry, ry * .5)) + .50 * n) * 1.25, 0, 1); d = (d * d * (3 - 2 * d) * a)[..., None]; c = np.array((44, 76, 98)) + (13 * n + 16 * np.clip((YY - 60) / 100, 0, 1))[..., None] * np.array((.8, 1., 1.05)); return (img + (c - img) * d).clip(0, 255).astype(np.uint8)
def _bankn(): b = blobs((H, W), 77, 34, 3); return (.65 * np.repeat(np.repeat(b[::2, :], 2, 0)[:H, :W // 3], 3, 1)[:, :W] + .35 * once(_mb))   # long lazy swathes
def c1_box(t, T, c):   # fog, an empty road, one red box, somebody in it. One of the trunks at the edge of the light isn't a trunk; when he says that he answered, it looks round to him, and then a bank of fog comes by and takes it along
    a = c.word(0, 10); D_ = drift(t, T, -4, 5); img = roadside(t, figs=[me()], drift=D_, bell=ring(t, lambda t: t < a), x=316)
    q = max(0., (t - a) / (T - a)); k = 9 if q > .61 else int(np.clip((t - a - .3) / .14, 0, 4))   # 9: in the middle of the fog bank she is gone
    img = stands(img, once(_edge, k), 240 + D_ * .7, 172, .9, .82); f = bank(img, 70 + 300 * q * .82, 122, 88, 78, float(ease(q * 3)) * float(ease((1 - q) * 3.2))); u = XX - 316 - R(D_)
    img = np.where(((u > -39) & (u < 38) & (YY > 58 + np.abs(u) * .15) & (YY < 210))[..., None], img, f); return P.moth(img, t * .8, 336 + R(D_), 48)

def _front():   # the front of the phone, close: black bakelite, clock, and the top of the dial below it
    L = Layer(); g = np.clip(.62 - .0014 * L.yy - .0011 * np.abs(L.xx - 190) + .06 * blobs(L.m.shape, 91, 40, 2), .06, .8); L.put(L.m == 0, 'coat', g)
    for x, d, n in ((30, 1, 5), (33, 1, 3), (452, -1, 4)): L.put(L.line(crv([(x + d * 26, -30), (x + d * 6, 40), (x, 110), (x - d * 3, 300)], False), 2 if n > 3 else 1), 'metal', S(n))
    L.put((L.xx < 26 - 3 * np.sin(L.yy / 90)) | (L.xx > 456), 'wood2', np.clip(.24 - .0006 * L.yy + .05 * streaks(L.m.shape, 92, 6, 26, axis=0), 0, 1)); L.put(L.line([(24, -30), (24, 300)], 3) | L.line([(457, -30), (457, 300)], 3), 'void', S(1))
    k = L.ell(CLOCK[0] + 5, CLOCK[1] + 8, 76, 75); L.put(k, 'void', S(2)); r = np.random.default_rng(93)
    for _ in range(26): x, y = r.integers(50, 430), r.integers(0, 200); L.put(L.line([(x, y), (x + r.integers(4, 15), y - r.integers(1, 7))], 1) & (L.m == MATS['coat']), 'coat', S(5))   # thumbs and coins have scratched it
    for x in (62, 418):
        for y in (22, 186): part(L, L.ell(x, y, 5, 5), 'metal', 5); L.put(L.line([(x - 3, y + 2), (x + 3, y - 2)], 1), 'void', S(1)); L.put(L.ell(x - 2, y - 2, 1, 1), 'metal', S(7))
    a = np.arctan2(L.yy - 306, L.xx - 240); k = L.ell(240, 306, 112, 112); L.put(grow(k) & ~k, 'void', S(0)); L.put(k, 'metal', np.clip(.48 + .24 * np.cos((a + 1.9) * 2), .1, .9)); k = L.ell(240, 306, 107, 107) & ~L.ell(240, 306, 105, 105); L.put(k, 'metal', S(2))
    for i in range(-2, 3): w_ = np.radians(-90 + i * 25); h = L.ell(240 + np.cos(w_) * 82, 306 + np.sin(w_) * 82, 15, 15); L.put(h, 'void', S(1)); L.put(h & ~sh(h, 0, -2), 'metal', S(7)); L.text(236 + R(np.cos(w_) * 82), 299 + R(np.sin(w_) * 82), str(5 + i), 'paper', S(5), 8, True)
    return L
def _clockshot(t, T, k, dy, on=1., dx=0):
    fl = on * (1 + .015 * np.sin(t * 9) + .01 * np.sin(t * 23)); sway = 26 * np.sin(t * .55); li = .34 + .22 * fl + lamp(190 + sway, -30, 330, .80 * fl); L = [(once(_front), dx, dy, li), (clock_face(), dx, dy, .30 + li * .72), (second_hand(k), dx, dy, .36 + li * .74)]
    img = compose(L); x = 206 + sway * .8 + dx; q = np.hypot(XX - CLOCK[0] - dx, YY - CLOCK[1] - dy) < 60; u = XX - x + (YY - 60 - dy) * .55
    for a, b, z in ((-13, 3, .17), (6, 9, .13)): m = q & (u > a) & (u < b); img[m] = (img[m] + (np.array((226, 226, 196)) - img[m]) * z).astype(np.uint8)   # the lamp slides over the glass of the clock
    return dust(img, t)
def c1_clock(t, T, c):   # the second hand tries, and stays where it is
    b = 1.55; n = int(t / b); q = t % b; k = 0 if q < .5 else 6 if q < .6 else 4 if q < .68 else 6 if q < .8 else 2 if q < .88 else 0; return _clockshot(t, T, k, R(drift(t, T, 4, -5)))
def c11_clock(t, T, c):   # it has not moved. It does not even try any more, until his last word is said
    q = t - c.off(85) - .7; k = 0 if q < 0 or q > .5 else (2, 3, 1)[min(2, int(q * 6))]; return _clockshot(t + 40, T, k, R(drift(t, T, -4, 3)), .86, R(drift(t, T, -3, 3)))

def _board():   # the wall over the phone, close: painted wood, old scratches, the phone's top edge, the big empty hook
    L = Layer(); g = streaks(L.m.shape, 95, 8, 34, axis=0); L.put(L.m == 0, 'wood2', np.clip(.58 - .0018 * L.yy - .0006 * np.abs(L.xx - 210) + .055 * g + .07 * blobs(L.m.shape, 96, 40, 2), .04, .8)); r = np.random.default_rng(97)
    for x in (58, 424): k = L.rect(x, -PAD, 2, 330); L.put(k, 'void', S(2)); L.put(sh(k, 2, 0), 'wood2', S(4))
    for x, y in ((76, 30), (382, 20), (78, 128), (92, 188), (386, 60)):   # somebody counted here, too
        for i in range(4): L.put(L.line([(x + i * 5, y), (x + i * 5 - 1, y + 14)], 1), 'wood2', S(5)); L.put(L.line([(x + i * 5 + 1, y), (x + i * 5, y + 14)], 1), 'wood2', S(1))
        L.put(L.line([(x - 4, y + 11), (x + 19, y + 3)], 1), 'wood2', S(5))
    k = L.poly(crv([(300, 300), (298, 190), (304, 158), (322, 148), (400, 145), (540, 144)], False) + [(540, 300)]); L.put(sh(k, -5, 3), 'void', S(1)); part(L, k, 'coat', 3); L.s[k] = np.clip(.44 - .003 * (L.yy[k] - 145) - .0006 * np.abs(L.xx[k] - 330), .08, .8)
    for d, n in ((3, 6), (4, 5), (5, 4)): e = k & sh(k, 0, d) & sh(k, d, 0) & ~(sh(k, 0, d + 1) & sh(k, d + 1, 0)); L.put(e, 'metal', S(n))
    part(L, L.ell(328, 168, 5, 5), 'metal', 5); L.put(L.line([(325, 170), (331, 166)], 1), 'void', S(1))
    return L
def _bighook():   # forked nickel lever: comes out of the phone at the right, two prongs that wait for the receiver
    L = Layer(); o = Layer(); pts = [(312, 186, 6), (282, 188, 6), (252, 190, 5.6), (226, 190, 5.4)]; m = np.zeros(L.m.shape, bool)
    for p in ([(230, 184, 5.4), (212, 178, 5), (190, 176, 4.6), (178, 168, 4.2), (174, 154, 3.8), (176, 146, 3.4)],): tube(o, p, 'metal', 4, 2.)
    tube(o, pts, 'metal', 5, 2.2); tube(o, [(230, 192, 5.6), (210, 200, 5.4), (184, 200, 5), (168, 192, 4.6), (161, 176, 4.2), (162, 166, 3.6)], 'metal', 5, 2.2); part(o, o.rect(296, 172, 9, 30), 'metal', 4); o.rim(o.rect(296, 172, 9, 30), -1, -1, .25, -.2); outline(o)
    k = sh(o.m > 0, 7, 9); L.put(k & (L.xx < 298), 'void', S(2)); return merge(L, o)
def c1_card(t, T, c):   # the rule; then slowly down to the empty hook
    dy = -R(12 * float(ease((t - c.on(4)) / (T - c.on(4))))); fl = 1 + .015 * np.sin(t * 9) + .01 * np.sin(t * 23); sway = 20 * np.sin(t * .6); li = .34 + .22 * fl + lamp(220 + sway, -20 + dy * .5, 330, .74 * fl); look = lamp(220, 178 + dy, 130, .30 * float(ease((t - c.word(4, 7)) / 1.)))
    img = compose([(once(_board), 0, dy, li), (once(_cardpin), 0, dy, li * 1.02), (once(_bighook), 0, dy, li + look)]); x = 178 + 120 * ((t * .33) % 1.6); g = np.abs(XX - x + (YY - 180 - dy) * .4) < 3
    k = once(_bighook).m[PAD - dy:PAD - dy + H, PAD:PAD + W] == MATS['metal']; q = g & k; img[q] = np.minimum(255, img[q].astype(int) + 60).astype(np.uint8); return dust(img, t, 12, 8)
def _cardpin():   # the strip with its shadow and four rusty nails
    L = Layer(); s_ = place(cardtop(), 0, -56); k = s_.m > 0; L.put(sh(k, 3, 4) & ~k, 'void', S(2)); L = merge(L, s_); ys, xs = np.where(k); a, b, y = xs.min() - PAD, xs.max() - PAD, ys.max() - PAD
    for x in (a + 4, b - 4): part(L, L.ell(x, y - 4, 2, 2), 'wood', 4); L.put(L.rect(x - 1, y - 5, 1, 1), 'metal', S(7))
    return L

def _slot():   # coin slot, close; the penny of that night has never gone down
    L = Layer(); g = np.clip(.62 - .0014 * L.yy - .0011 * np.abs(L.xx - 210) + .06 * blobs(L.m.shape, 101, 40, 2), .06, .8); L.put(L.m == 0, 'coat', g); r = np.random.default_rng(5)
    for _ in range(40): x, y = r.integers(30, 450), r.integers(0, 210); L.put(L.line([(x, y), (x + r.integers(4, 18), y - r.integers(-3, 7))], 1), 'coat', S(5))
    p = lambda d: L.poly(crv([(150 + d, 24 + d), (180, 22 + d), (300, 22 + d), (330 - d, 24 + d), (339 - d, 33 + d), (341 - d, 60), (341 - d, 150), (339 - d, 177 - d), (330 - d, 186 - d), (300, 188 - d), (180, 188 - d), (150 + d, 186 - d), (141 + d, 177 - d), (139 + d, 150), (139 + d, 60), (141 + d, 33 + d)])); k = p(0); L.put(sh(k, 5, 7), 'void', S(1)); part(L, k, 'metal', 5); b = blobs(L.m.shape, 102, 24, 2)
    L.s[k] = np.clip(.60 - .0016 * (L.yy[k] - 24) - .0009 * (L.xx[k] - 200) + .05 * b[k] + .05 * streaks(L.m.shape, 103, 8, 30)[k], .1, .9); L.rim(k, 1, 1, -.1, .1); L.add(k & ~p(3), .14 * np.sign(200 - L.xx - (L.yy - 100))); q = p(9) & ~p(11); L.put(q, 'metal', S(2)); L.put(sh(q, 1, 1) & p(11), 'metal', S(7))
    for x in (160, 320):
        for y in (44, 166): part(L, L.ell(x, y, 5, 5), 'metal', 5); L.put(L.line([(x - 3, y - 2), (x + 3, y + 2)], 1), 'void', S(1)); L.put(L.rect(x - 3, y - 3, 2, 1), 'white', S(7))
    step(L, k & (blobs(L.m.shape, 104, 9, 2) > .74), -1)
    for i, t in enumerate(('ONE COIN',)): L.text(240 - R(_tw(t, 16) / 2), 33, t, 'void', S(3), 16); q = L.m == MATS['void']; L.put(sh(q, 1, 1) & (L.m == MATS['metal']) & L.rect(150, 34, 180, 18), 'metal', S(7))
    s_ = L.rect(229, 62, 13, 110) | L.ell(235, 62, 6.4, 5) | L.ell(235, 172, 6.4, 5); L.put(grow(grow(s_)) & ~s_, 'metal', S(3)); L.put(sh(s_, 2, 2) & ~s_, 'metal', S(7)); L.put(s_, 'void', S(0))
    x, y = 243, 116; rim_ = L.ell(x - 4, y, 27, 40); f = L.ell(x + 1, y, 27, 40); on = L.xx >= 235   # the penny, two thirds out, turned a little to us
    q = (rim_ | f) & on; L.put(sh(q, 5, 7) & (L.m == MATS['metal']) & on, 'metal', S(2)); part(L, q, 'wood', 3); L.put(q & ~f & (L.yy.astype(int) % 2 == 0), 'wood', S(6)); u = ((L.xx - x - 1) * .8 - (L.yy - y) * .7) / 40; v = np.clip(.60 + .26 * u + .07 * blobs(L.m.shape, 105, 8, 2), .15, .93); L.put(f & on, 'wood', v)
    i_ = L.ell(x + 1, y, 23, 35) & on; L.put(f & on & ~i_, 'wood', np.clip(v + .14, 0, .93)); L.put(L.ell(x + 1, y, 24, 36) & ~i_ & on, 'wood', S(2)); h = L.poly(crv([(x + 1, y - 21), (x + 9, y - 22), (x + 14, y - 14), (x + 14, y - 7), (x + 18, y - 1), (x + 14, y + 2), (x + 14, y + 7), (x + 8, y + 9), (x + 9, y + 15), (x - 4, y + 17), (x - 8, y + 2), (x - 7, y - 14)])) & on; L.add(h, .10); L.rim(h, 1, -1, .16, -.22); L.put(L.line([(x + 8, y - 8), (x + 11, y - 8)], 1), 'wood', S(2))   # a worn head
    L.add(L.rect(x - 8, y + 19, 24, 9) & i_, .16); L.text(x - 5, y + 18, '1958', 'void', S(1), 8); q = f & on & (blobs(L.m.shape, 106, 7, 2) > .3) & ((L.yy < y - 20) | (L.yy > y + 29)); L.put(q, 'leaf', np.clip(v * .8, 0, 1)); return L   # verdigris
def c3_coin(t, T, c):
    dx = R(drift(t, T, -5, 5)); fl = 1 + .015 * np.sin(t * 9) + .01 * np.sin(t * 23); sway = 30 * np.sin(t * .6); li = .36 + .18 * fl + lamp(170 + sway, -30, 340, .78 * fl); L = once(_slot); img = compose([(L, dx, R(dx * .4), li)]); a = L.m[PAD - R(dx * .4):PAD - R(dx * .4) + H, PAD - dx:PAD - dx + W]
    g = np.abs(XX - 60 - 150 * ((t * .42) % 2.6) + (YY - 100) * .5); k = (a == MATS['wood']) | (a == MATS['metal']); q = k & (g < 7) & (BAYER < .75 - g / 12); img[q] = np.minimum(255, img[q] * 1.12 + np.array((40, 34, 20))).astype(np.uint8)   # a long glint, as if somebody walked past the lamp
    return dust(img, t, 12, 6)

def _hide_():   # c3_wait: what she stands behind: two near trunks, a few twigs
    L = Layer(); P.trunk(L, 14, -PAD, H + PAD, 44, 'near', 41, .16, 1, 6); P.trunk(L, 470, -PAD, H + PAD, 30, 'near', 42, .16, -1, -8)
    for x, y, a, n, w_, q in ((38, 168, 16, 66, 3, 6), (452, 36, 196, 74, 4, 7), (456, 182, 166, 50, 3, 8)): branch(L, x, y, a, n, w_, 'near', q, .16, 3)
    return L
def hang(img, pts, w):   # one hanging black cable, near and wet: it gets thin at its end, light on its left side. Paints into img
    q = np.array(crv(pts, False, 24), float); y = np.arange(0, int(q[-1][1])); x = np.interp(y, q[:, 1], q[:, 0]).round().astype(int); n = np.clip((y[-1] - y) / 26, 0, 1)
    for d in range(-1, w + 1):
        k = (d < 1 + (w - 1) * n) & (y < H) & (x + d >= 0) & (x + d < W); on = d == 0; g = .55 + .45 * np.sin(y / 9. + pts[0][0]); img[y[k], x[k] + d] = np.where(on, np.outer(g[k], (62, 92, 108)) + 6, np.array((5, 7, 12)))
def c3_wait(t, T, c):   # somebody stands between the trees and looks at the box. Her head tips to one side, slowly; the cables beside her eyes swing after it
    k = float(ease(t / T)); lag = float(ease((t - .35) / T)); img = roadside(t + 9, figs=[me()], drift=R(-3 + 5 * k), x=276, fogk=1.25, dim=.8); f = R(-8 + 18 * k); img = over(img, [(once(_hide_), f, R(3 * k), .55)])
    for x, y, w_, q, n in ((60, 196, 4, 0., 5), (72, 118, 3, .5, 4), (84, 158, 4, 1., 5), (99, 74, 3, 1.5, 4), (121, 40, 3, 2., 3), (366, 52, 3, .8, 3), (386, 128, 3, 1.4, 4), (400, 182, 4, 1.9, 5), (416, 92, 3, 2.4, 4)):   # they hang from above our own eyes
        a = 13 * (k - .5) + n * np.sin(t * 1.5 + q); b = 24 * (lag - .5) + n * 2.2 * np.sin(t * 1.5 + q - .8); x += f; bow = 9 * np.sin(q * 2.3); hang(img, [(x, -14), (x + a * .25 + bow, y * .35), (x + a * .7 - bow * .4, y * .7), (x + b + bow * .6, y)], w_)
    return img

def _loop(t, tight=0.):   # the cord inside the low pane: down from above, one lazy loop, to the hole
    s_ = 2 * np.sin(t * 1.1); u = 1.6 * np.sin(t * .8 + 1); return [(318 + s_ * .5, -14), (320 + s_, 40), (306 + s_, 96 + u), (262 + s_, 150 + u), (206 + s_ * .5, 176 + u), (176, 158 + u), (190, 128 + u), (222 + s_ * .5, 134 + u), (222, 168 + u), (178, 190), (136, 184), LH]
OUT = [LH, (92, 178), (128, 166), (196, 172), (250, 162), (300, 163), (338, 155), (352, 146)]   # the same cord outside: over the wet road and away into the fog
def c3_cord(t, T, c):   # it does not go into the phone. It goes out
    q = t - T + 7; img = lowglass_front(lowglass_back(q), q, loose=False); a = float(ease((t - T + 1.45) / .75)); g = float(ease((t - T + .62) / .6))   # his hand comes in and takes the loop; g: the loop runs through it and is gone. The last picture is the first of c3_pull
    B = np.concatenate([_even(HELD[0], 40), _even(HELD[1], 24)[1:]]); n = len(B); A = _even(_loop(t), n); img = cordline(img, [tuple(p) for p in A * (1 - g) + B * g], 2) if g > 0 else cordline(img, _loop(t), 2)
    if a > 0: img = over(img, [(place(once(_pullhand), 188 - 150 + R(60 * (1 - a)), 160 - 113 + R(130 * (1 - a))), 0, 0, .92)])
    return dust(img, q, 8, 9)
HELD = [(388, -14), (392, 60), (386, 150), (352, 196), (228, 220), (202, 164), (188, 160)], [(188, 160), (142.4, 172.2), LH]   # the cord in his hand, as c3_pull begins
def _even(pts, n=63): p = np.array(crv(pts, False, 12), float); d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]); u = np.linspace(0, d[-1], n); return np.stack([np.interp(u, d, p[:, 0]), np.interp(u, d, p[:, 1])], 1)
def _pullhand(): a, b = wren.phone_hold(1), wren.phone_hold(0); return lift(a, 40, -190, (a.m != b.m) | (np.abs(a.s - b.s) > 1e-6))
def marks(img, pts, off, gap=26):   # drops of fog on the cord: they travel with it, so one sees it slide. off = pixels it has come in
    p = np.array(crv(pts, False, 9), float); d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]); u = np.arange(off % gap, d[-1], gap); x, y = np.interp(u, d, p[:, 0]), np.interp(u, d, p[:, 1]); img = img.copy(); _px(img, x, y - 1, (190, 214, 216)); _px(img, x + 1, y - 1, (120, 150, 160)); return img
def c3_pull(t, T, c):   # he pulls, and more comes; he stops. Then the other end pulls back; he holds against it, about a second; then it draws his fist hard to the glass, and line 101 is said with the cord tight
    y0 = .655; A = max(1.2, c.on(101) - 1.55); Z = c.on(101) - .25; u = y0 * min(1, t / A); pull = lambda a, b: float(ease((u - a) / (b - a))); a, b = pull(.03, .22), pull(.28, .47); r = pull(.22, .28); go = a - r + b; p1, p2 = (float(np.clip(q, 0, 1)) ** 2 for q in ((t - A) / .25, (t - Z) / .18)); hold = float(ease((t - A - .3) / .4)) * (1 - p2); back = .66 * p1 + .34 * p2 - .10 * hold; tight = pull(.58, y0); n = 118 * (a + b) * (1 - back) - 40 * back; after = max(0., t - Z - .18 if t > Z else t - A - .25)
    jit = (0, 1, 0, -1)[int(t * 15) % 4] * (after > 0 and (after < .5 or hold > .5 or after % 1.1 < .3)); ox, oy = R(188 + 104 * go), R(160 - 84 * go + 1.5 * np.sin(t * 2.1) * (1 - tight)); ox, oy = R(ox + (135 - ox) * back - 2 * tight), R(oy + (177 - oy) * back) + jit
    z = max(tight * .35, p1); far = [(x, y + (172 - (x - 112) * .16 - y) * z + (.9 * np.sin(t * 50 + x) * np.exp(-4 * after) if after > 0 else 0)) for x, y in OUT]   # outside, the slack comes up off the road
    img = lowglass_front(lowglass_back(t + 7, out=far), t + 7, loose=False); sw = 2 * np.sin(t * 1.4) + 9 * np.exp(-4 * after) * np.sin(after * 11) * (after > 0)
    k = max(0, n) / 62   # what has come in lies in loops on the ledge; it goes out again faster than it came
    for i in range(int(np.ceil(k))):
        f = min(1, k - i); w_ = (30 + 5 * (i % 3)) * (.3 + .7 * f); x, y = 352 + (i * 37) % 23 - 11, 206 - i * 3.4; img = cordline(img, [(x - w_, y), (x - w_ * .4, y - 5 * f), (x + w_ * .5, y - 5 * f), (x + w_, y), (x + w_ * .4, y + 4 * f), (x - w_ * .5, y + 4 * f), (x - w_, y)], 1, (104, 132, 140))
    low = 196 - k - 34 * back; img = cordline(img, [(ox + 14, oy + 4), (ox + 40 + sw + 40 * back, oy + 60 + 34 * go * (1 - back) - 40 * back), (352 + sw, low), (386, 150 - 20 * back), (392 + sw * .5, 60), (388, -14)], 2)
    sag = 5 * (1 - go) * (1 - min(1, a * 8)) + 9 * pull(.47, .55) * (1 - tight); q = [LH, (LH[0] * .6 + ox * .4, LH[1] * .6 + oy * .4 + sag), (ox, oy)]; img = marks(cordline(img, q, 2), q, n)
    if after > 0: img = img.copy(); i = np.arange(7); _px(img, 118 + i * 5 % 31, 178 + i * 3 % 7 + 60 * after ** 2 + 6 * i * after, (190, 214, 216), np.clip(1 - after * 1.2, 0, 1))   # the drops it shook off
    h = once(_pullhand); L = place(h, ox - 150, oy - 113); return dust(over(img, [(L, 0, 0, .92)]), t + 7, 8, 9)
def _patch():   # what stays on the wall where the strip was: clean wood in its shape, and the nails
    L = Layer(); k = place(cardtop(), 0, -56).m > 0; g = streaks(L.m.shape, 95, 8, 34, axis=0); L.put(k, 'wood2', np.clip(.70 - .0018 * L.yy + .05 * g, .1, .86)); L.put(k & ~sh(k, 0, 1), 'wood2', S(2)); L.put(k & ~sh(k, 1, 0), 'wood2', S(3)); ys, xs = np.where(k); a, b, y = xs.min() - PAD, xs.max() - PAD, ys.max() - PAD
    for x in (a + 4, b - 4): part(L, L.ell(x, y - 4, 2, 2), 'wood', 4); L.put(L.rect(x - 1, y - 5, 1, 1), 'metal', S(7))
    return L
@cached
def _peel(n, m=8):   # the strip on the wall, its right end lifted: n of 16 steps from the right end to the left, bent m eighths -> (strip, its shadow), in the place of cardtop()
    A = cardtop(); o, w_ = Layer(), Layer(); xf = 340 - 200 * n / 16
    for x in range(138, 344):
        q = max(0., x - xf); d = R(.0011 * q * q * m / 8); c = x + PAD; o.m[d:, c], o.s[d:, c] = A.m[:A.m.shape[0] - d, c], np.clip(A.s[:A.s.shape[0] - d, c] + (.07 * np.sin(min(1, q / 60) * np.pi) if q else 0), 0, 1); e = R(q * .10); w_.m[d + 4 + e:, min(c + 3 + e // 2, w_.m.shape[1] - 1)] |= A.m[:A.m.shape[0] - d - 4 - e, c]
    k = w_.m > 0; w_.m[:] = 0; w_.put(k, 'void', S(2)); return o, w_
def c3_card(t, T, c):   # he works the strip off its nails, and looks along the torn edge. Then it goes into his pocket, and the wall is bare
    g0, p0, p1 = .10 * T, .12 * T, .44 * T; torn, half, out = .46 * T, .60 * T, .74 * T; z = np.clip((t - p0) / (p1 - p0), 0, 1); n = int(16 * (.45 * float(ease(z / .4)) + .55 * float(ease((z - .55) / .45)))); free = float(ease((t - p1) / .5)); away = float(ease((t - out) / (.24 * T)))   # it holds at the first nail, then gives
    fl = 1 + .015 * np.sin(t * 9) + .01 * np.sin(t * 23); sway = 20 * np.sin(t * .6 + 1); li = .34 + .22 * fl + lamp(220 + sway, -20, 330, .74 * fl); m = R(8 * (1 - free)); O_, W_ = _peel(n, m)
    img = compose([(once(_board), 0, 0, li), (once(_patch), 0, 0, li), (once(_bighook), 0, 0, li)])
    x, y = R(26 * away * 9 - 6 * free), R(-56 + 40 * free + 6 * float(ease((t - half + .3) / 1.2)) * (1 - away) + 1.5 * np.sin(t * 1.7) * free + 190 * away ** 1.5); d = R(.0011 * (200 * n / 16) ** 2 * m / 8); come = R(150 * (1 - float(ease(t / g0 / .95))))
    A = [(once(_hs_, 'under'), x + come, y + d), (O_, x, y), (once(_hs_, 'over'), x + come, y + d)]
    if free < 1 or away == 0: k = place(W_, x + R(9 * free), y + R(16 * free)).m[PAD:-PAD, PAD:-PAD] > 0; img[k] = (img[k] * .52).astype(np.uint8)
    pl = [(place(L, a, b), 0, 0, (li + .06) * 1.04) for L, a, b in A]; img = over(img, pl)
    for w_ in (torn, half):   # the lamp runs along the torn edge
        u = (t - w_ + .1) / .9
        if 0 < u < 1: e = pl[1][0].m[PAD:-PAD, PAD:-PAD] == MATS['white']; q = e & (np.abs(XX - 130 - 220 * u) < 16); img[q] = np.minimum(255, img[q].astype(int) + (62, 54, 34)).astype(np.uint8)
    return dust(img, t, 12, 8)
def _hs_(w_): return lift(wren.hand_strip(w_), 0, 0)
def _clipped(L, dx, x0=205, x1=274): o = place(L, dx, 0); k = (o.xx < x0) | (o.xx > x1); o.m[k] = 0; return o   # a figure in the box never sticks out through its walls
def _swung(t, a, b): return R(4 * float(np.clip((t - a) / (b - a), 0, 1))) / 4
def c3_door(t, T, c):   # out with the shoulder, the receiver at his ear; the cord shows him the way
    X0 = 172; D_ = R(drift(t, T, 5, -6)); a = .12 * T; b = .26 * T; o = _swung(t, a, b); k = max(0., t - b - .15) * 6.4; n = int(k); dx = R(6.5 * n); out = dx > 0; figs, bef = [], []
    if not out: figs = [me('right' if t > a else 'ear', dx=-2 if a < t < b else 0)]; ear = (231 + figs[0][1], 156)
    else: f = me(n % 8, 'phone_walk'); s_ = min(7, dx // 3); bef = [(f[0], dx, s_)]; ear = (225 + dx, 155 + s_ + (n % 4 < 2))
    img = roadside(t + 20, figs=figs, before=bef, open=o, x=X0, vx=390, drift=D_, strip=0); q = lambda x, y: (x + X0 - MID + D_, y - 30)
    img = cordline(img, [q(271, 219), q(330, 222), q(400, 221), q(560, 216)], 1)   # out of the hole and away over the road: straight, since the other end took back its slack
    if out:
        g = min(1, dx / 50); x1, y1 = ear; img = cordline(img, [q(x1, y1), q(x1 - 5 - 4 * g, y1 + 26), q(x1 - 9 - 8 * g, y1 + 62), q(x1 - 14 - 14 * g, 241), q(232 + dx * .45, 244), q(232 + dx * .1, 238), q(233, 229)], 1)
    return img

def dawn(img, k):   # grey morning creeps in: one grade, the lamp pales
    g = img.mean(2, keepdims=True); y = np.clip(1.1 - YY / 330, .5, 1)[..., None]; return np.clip(img + ((g * .45 + img * .62) + np.array((58, 66, 72)) * y - img) * k, 0, 255).astype(np.uint8)
def c8_rings(t, T, c):   # it rings with its receiver off the hook, all night, for nobody
    k = float(np.floor(ease((t / T - .2) / .72) * 24) / 24); img = roadside(t, 'then', open=1, weather='rain', z=1.5, x=292 , drift=drift(t, T, -4, 5), bell=ring(t), swing=1.2 * np.sin(t * .55) + .9, on=1 - .25 * k)
    return dawn(img, .72 * k) if k > 0 else img
def c9_ends(t, T, c):   # the same box: the night of the flood, winters, autumns, now. The receiver was never put back
    a = c.off(76) - .3; e = c.on(77) + .7 * (c.off(77) - c.on(77)); st = (e - a) / 3; ds = min(.9, .4 * st); i = int(np.clip(np.floor((t - a) / st) + 1, 0, 3)); D_ = drift(t, T, -5, 5); sw = .9 + .7 * np.sin(t * .45) * (1 - .6 * t / T)
    def year(i):
        img = roadside(t, 'then' if i < 3 else 'now', open=1, weather=('rain', 'snow', '', '')[i], z=1.5, x=292, drift=D_, swing=sw if i < 3 else None, strip=int(i < 3), fogk=(1, .8, .7, 1.25)[i])
        if i == 1: img = np.clip(img * np.array((.96, 1.02, 1.08)) + np.array((8, 12, 18)) * np.clip((YY - 120) / 60, 0, 1)[..., None], 0, 255).astype(np.uint8)
        if i == 2: img = P.leaffall(np.clip(img * np.array((1.26, 1.04, .80)) + (16, 9, 0), 0, 255).astype(np.uint8), t, 70, 5)
        if i == 3: q = lambda x, y: (292 + R(D_) + x, y); img = cordline(cordline(img, [q(46, 201), q(58, 213), q(88, 222), q(140, 220), q(200, 224)], 1), [q(-16, 218), q(-14, 226), q(20, 233), q(90, 230), q(200, 233)], 1)   # now Wren has the receiver: only the cord goes away along the road
        return img
    img = year(i); q = (t - a) % st if i else 9.
    return dissolve(year(i - 1), img, q / ds) if i and q < ds and t < a + i * st else img
def breath(t, per=3.4): q = (t % per) / per; return float(ease(q / .36) if q < .36 else 1 - ease((q - .42) / .52))   # comes fast, goes slowly
def c9_mist(t, T, c):   # somebody small is breathing on the glass
    a = .5; k = breath(t - a) * float(ease((t - a) / 2.)) if t > a else 0; img = lowglass_front(lowglass_back(t), t, .85 * k); return dust(img, t, 10, 9)
def c10_print(t, T, c):   # her hand outside, over the small one; on the inside the mist comes and goes. Then the old print is pressed again, from the fingertips down: wet, new, and drops run from it
    import dialop; q = float(ease(t / 1.2)); k = breath(t + .6) * q + .42 * (1 - q); a = c.off(82) + .25; k = max(k, .8 * float(ease((t - a + .5) / .8))); img = over(lowglass_back(t + 7), [(dialop.hand_glass(), 0, 0, 1)]); img = lowglass_front(fog(img, t + 7, .5, 60), t, .8 * k)
    if t > a:
        x, y = LP; pm = once(_pm, *LP, 34); u = float(ease((t - a) / 1.5)); m = pm & (YY < y - 19 + 42 * u); e = m & ~(sh(m, 0, 1) & sh(m, 0, -1) & sh(m, 1, 0) & sh(m, -1, 0)); img = img.copy(); img[m] = (img[m] * .72).astype(np.uint8); img[e] = (img[e] * .25 + np.array((206, 232, 230)) * .75).astype(np.uint8)
        for dx, d, v in ((-8, 1.1, 26), (-1, 1.7, 17), (7, 1.35, 34)):
            z = t - a - d
            if z > 0: y0 = y + 12; y1 = min(188, y0 + R(v * z + 3 * np.sin(z * 5))); g = (XX == x + dx) & (YY >= y0) & (YY < y1); img[g] = (img[g] * .6 + np.array((176, 206, 210)) * .4).astype(np.uint8); g = (np.abs(XX - x - dx - .5) < 1) & (np.abs(YY - y1) < 2); img[g] = (214, 238, 236)
    return dust(img, t, 10, 9)

def c10_in(t, T, c):   # he falls in, she is one step behind; the door shuts in front of her at the last moment, and the cord goes slack
    import dialop; X0, D_ = 172, R(drift(t, T, -3, 3)); a = .40 * T; n = int(t * 10.); dx = max(0, 128 - 11 * n); in_ = dx < 12; b = .60 * T; shut = 1 - _swung(t, b, b + .28); f = 'phone_fallen' if t > a + .1 else 'phone_stumble'; L = once(_me, f, *(() if f[6] == 'f' else (n % 6,)))
    h, e_ = 200, .76 * T; u = min(t, e_) / e_; go = 1.12 * (u + .10 * np.sin(np.pi * u) * u); go = min(go, 1.12); gx = 80 + R((1.12 - go) * .5 * h); lit = 1 - float(ease((t - .34 * T) / (.46 * T))); her = (dialop._walk(round(((go - 1.12) * 8 + 2) * 8) % 64, h, -1, 1, 0, glow=int(np.ceil(8 * lit))), gx, 1)   # she takes two steps for his twelve; the light in her dial, still on from c10_wait, goes out hole by hole as she stops
    img = roadside(t + 60, figs=[(once(_clipped, L, 20 if f[6] == 'f' else 6), 0, 0)] if in_ else [], before=[her] if in_ else [her, (L, dx, 5)], open=shut, x=X0, vx=390, drift=D_, strip=0); q = lambda x, y: (x + X0 - MID + D_, y - 30); s_ = float(ease((t - b) / .5))
    if lit > 0: import hunt; img = hunt.amber(img, place(her[0], her[1] + X0 - MID + D_, her[2] - 30), .45 * lit)
    if not in_: img = cordline(img, [q(183 + dx, 170), q((183 + dx + 232) / 2, 174), q(232, 178)] if 183 + dx > 236 else [q(228, 176), q(230, 177)], 1)   # one straight, tight line
    out = cordline(img, [q(271, 219), q(300, 219 + 14 * s_), q(345, 218 + 25 * s_), q(400, 216 + 26 * s_), q(470, 214 + 32 * s_), q(560, 212 + 32 * s_)], 1)
    for Q, x, y in ([her] if in_ else [her, (L, dx, 5)]): k = place(Q, x + X0 - MID + D_, y - 30).m[PAD:-PAD, PAD:-PAD] > 0; out[k] = img[k]   # it runs behind them
    return out
def c11_out(t, T, c):   # him inside, her outside: she folds down slowly from the waist, until her dial lies against the side pane, as high as his face
    import dialop; D_ = drift(t, T, -4, 5); fl = 1 - .16 * (np.sin(t * 1.7) > .97); X0 = 196; h = 188; b = R(26 + 38 * float(ease((t / T - .04) / .84))); her = dialop._walk(16, h, -1, 1, 0, b); gx = 280 - _reach(h, 64)
    img = roadside(t + 80, figs=[me('ear')], before=[(her, gx, 1, 1.08)], x=X0, vx=390, drift=D_, on=fl, strip=0); q = lambda x, y: (x + X0 - MID + R(D_), y - 30)
    out = cordline(img, [q(271, 219), q(300, 233), q(345, 243), q(400, 242), q(470, 246), q(560, 244)], 1); k = place(her, gx + X0 - MID + R(D_), 1 - 30).m[PAD:-PAD, PAD:-PAD] > 0; out[k] = img[k]; return out   # the slack cord of c10_in, behind her
def c12_box(t, T, c):   # the last picture, under YouTube's end screen: the box, small and low, its panes steamed up, so nobody can see whether he is still there. Only the fog moves; left and right stay dark and calm
    z, X0, foot = .75, 240, 236; img = roadside(t * .5 + 140, x=X0, z=z, vx=380, dim=.66, fogk=1.3, strip=0, foot=foot).astype(np.float32); m, g = once(_steam, z, X0, foot)
    img[m] = img[m] * .06 + g * (1 + .015 * np.sin(t * 9) + .01 * np.sin(t * 23)) * .94; side = np.clip((np.abs(XX - X0) - 40) / 80, 0, 1)[..., None]
    for y, l in ((19, -14), (25, -45)): q = img[foot + y:, X0 + l:X0 + (45 if y > 19 else -5)]; m_ = np.median(q, 1, keepdims=True); d = q - m_; q[:] = np.where(((d[..., 0] - d[..., 2] > 22) & (d[..., 1] > 3))[..., None], m_, q)   # no lit crumbs of the panes and the hand print in the wet road: cut off by the edge they looked like a letter
    return (img * (1 - .42 * side) * float(ease(t / 1.4))).clip(0, 255).astype(np.uint8)
def _steam(z, x, foot):   # wet warm light on every pane of the box, a little uneven, with a few runs of water -> mask, colours
    B, F = outside_parts('now', 0, 1., z, 0); q = np.s_[PAD + FOOT - foot:PAD + FOOT - foot + H, PAD + MID - x:PAD + MID - x + W]; m = (B.m[q] > 0) & (F.m[q] == 0); v = np.clip((foot - YY) / (130 * z), 0, 1); n = blobs((H, W), 15, 7, 2)
    k = np.floor((.42 + .46 * v + .10 * n) * 9 + BAYER * .7) / 9; k = k - .16 * ((XX * 7 + (XX // 5) * 3) % 23 < 2) * (n > -.3); return m, (np.array((70, 34, 24)) + np.array((176, 142, 84)) * k[..., None])[m]
@cached
def _reach(h, b): import dialop; return int(np.where((dialop._walk(16, h, -1, 1, 0, b).m > 0).any(0))[0][0]) - PAD   # how far left her face comes, bent b degrees
