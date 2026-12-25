# The telephone exchange as it is NOW: dust, moonlight, dead lamps, one living amber light. For everybody: ROOM, jack(), room(), chair_back(), chair(), RULES. Then every shot of module 'exch_now'.
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); L_ = os.path.dirname(D); sys.path[:0] = [p for p in (D, L_) if p not in sys.path]; sys.path.append(f'{L_}/01_the_passenger')
from engine.wpx import *
wren = tall('wren'); S, grow, crv, tone, step, strand = wren.S, wren.grow, wren.crv, wren.tone, wren.step, wren.strand
_m = {}
def lay(fn, *a):   # painted layers stay in memory
    if (fn, a) not in _m: _m[fn, a] = fn(*a)
    return _m[fn, a]
def ramp(t, a, b): return float(ease((t - a) / max(1e-3, b - a)))

# ================================================================ for everybody
ROOM = dict(board=(60, 40, 420, 170), desk=178, shelf=152, floor=206, vp=(240, 110), wall=(56, 22, 424, 206),   # wall = back wall x0, y0, x1, y1
            chair=(240, 186, .46), windows=[(430, 446), (453, 477)], door=(12, 44), clock=(240, 22, 13), amber=(337, 60), cup=(338, 168), log=(128, 170), headset=(186, 172))
def jack(p, c, r): return 73 + 120 * p + 8 * c, 60 + 11 * r   # lamp of bay p (0..2), column c (0..11), row r (0..7); its hole is 5 px lower. RIVER ROAD BOX = jack(2, 3, 0)
def tear(u, w=1.):   # the torn edge of the card, u 0..1 from left to right -> pixels up or down for a card 200 px wide
    return w * (3.2 * np.sin(u * 9.1 + .6) + 2.1 * np.sin(u * 23. + 1.9) + 1.1 * np.sin(u * 61.) + 1.3 * np.sign(np.sin(u * 37. + .5)))

def dab(L, x, y, w, h, mat, v): q = slice(y + PAD, y + PAD + h), slice(x + PAD, x + PAD + w); L.m[q] = MATS[mat]; L.s[q] = v; L.e[q] = 0   # small painted rectangle, fast
def _gloss(): q = Layer().m.shape; return streaks(q, 40, 3, 11, 0, .30) + streaks(q, 41, 3, 11, 1, .30)
def cable(L, pts, w, seed=0, hi=5, sm=True):   # shiny black cable: contour, body, broken cold highlight on its upper right side
    p = crv(pts, False, 9) if sm else pts; k = L.line(p, max(1, round(w)))
    if w >= 2: L.put(grow(k) & ~k, 'void', S(0))
    L.put(k, 'near', S(2 if w < 2 else 1)); g = np.roll(lay(_gloss), (seed * 13, seed * 29), (0, 1))
    e = k & ~sh(k, -1, 1); L.put(e, 'fog3', S(4) + (g > 0) * (hi - 3) / 8 if w >= 2 else np.clip(S(4) + g * .15, .2, .8)); return k

# ---------------------------------------------------------------- the chair: a tall wing chair, a bent shell seen from any side
def _shell():   # plan view of the shell, left front -> round the back -> right front: (u, w, height)
    o = [(-80, 40 - 7 * i, 158 + 38 * np.sin(i / 11 * 1.57)) for i in range(12)]
    o += [(-80 + 16 * (1 - np.cos(a)), -37 - 16 * np.sin(a), 197 + 3 * np.sin(a)) for a in np.linspace(.2, 1.57, 7)]
    m = [(u, -53 - 3 * np.cos(u / 64 * 1.57), 200 + 17 * np.cos(u / 64 * 1.57)) for u in np.linspace(-64, 64, 60)[1:-1]]
    return o + m + [(-u, w, h) for u, w, h in o[::-1]]
SHELL = _shell(); NS = len(SHELL); ARC = np.cumsum([0] + [np.hypot(q[0] - p[0], q[1] - p[1]) for p, q in zip(SHELL, SHELL[1:])]); ARC = ARC - ARC[-1] / 2   # ARC: way round the outside, 0 = middle of the back, about -64..64 = the flat back, beyond = the wings
TURN = (0, 24, 52, 78)   # degrees of the four drawn steps; her front comes round over the right side of the picture
def spot(turn, u, v, w, s=1., x=240, y=236):   # chair space (u to the right, v up from the seat, w away from us) -> screen
    a = np.radians(TURN[turn]); return x + s * (u * np.cos(a) + w * np.sin(a)), y - s * (v + .13 * (w * np.cos(a) - u * np.sin(a)))
def on_shell(q, v, turn, s, x, y, out=2.):   # a point on the outside of the shell, q = way round it
    j = int(np.clip(np.searchsorted(ARC, q) - 1, 0, NS - 2)); a, b = SHELL[j], SHELL[j + 1]; f = (np.clip(q, ARC[0], ARC[-1]) - ARC[j]) / (ARC[j + 1] - ARC[j]); du, dw = b[0] - a[0], b[1] - a[1]; n = np.hypot(du, dw)
    return spot(turn, a[0] + du * f + dw / n * out, v, a[1] + dw * f - du / n * out, s, x, y)
def _chair(turn, cables, s, x, y):
    L = Layer(); P = lambda u, v, w: spot(turn, u, v, w, s, x, y); a = np.radians(TURN[turn]); depth = lambda q: q[1] * np.cos(a) - q[0] * np.sin(a); big = s > .8
    Q = lambda q, v, o=1.: on_shell(q, v, turn, s, x, y, o); seen = lambda q: Q(q + 1, 0)[0] > Q(q - 1, 0)[0] + .1 * s; hgt = lambda q: float(np.interp(q, ARC, [c[2] for c in SHELL]))
    if not big:   # foot: turned column on four claws
        for u, w in ((0, 50), (-50, 0), (50, 0), (0, -50)): k = L.line(crv([P(0, -78, 0), P(u * .5, -84, w * .5), P(u, -108, w), P(u * 1.1, -112, w * 1.1)], False), round(8 * s)); L.put(grow(k), 'void', S(0)); L.put(k, 'wood2', S(2)); L.rim(k, 1, -1, .2, -.1)
        k = L.poly([P(-9, -20, 0), P(9, -20, 0), P(5, -84, 0), P(-5, -84, 0)]); L.put(k, 'wood2', S(1)); L.rim(k, 1, 0, .2, -.1)
    for sd in sorted((-1, 1), key=lambda q: -depth((80 * q, 0))):   # seat box and arms, far things first
        k = L.poly([P(80 * sd, 74, -30), P(80 * sd, 74, 52), P(80 * sd, 62, 62), P(80 * sd, -26, 58), P(80 * sd, -26, -30)]); L.put(k, 'plum', S(2)); L.rim(k, 1, -1, .12, -.1); k = L.line([P(80 * sd, 74, -30), P(80 * sd, 74, 52), P(80 * sd, 62, 62)], max(2, round(6 * s))); L.put(k, 'wood2', S(3)); L.rim(k, 1, -1, .2, -.15)
    k = L.poly([P(-78, -26, -50), P(78, -26, -50), P(78, -26, 56), P(78, 18, 56), P(-78, 18, 56), P(-78, -26, 56)]); L.put(k, 'plum', S(1))
    dust = streaks(L.m.shape, 8, 4, 16, 1, .5); G = blobs(L.m.shape, 5, 22 if big else 9, 2); G2 = blobs(L.m.shape, 15, 8 if big else 4, 2); vis = np.zeros(L.m.shape, bool); front = [P(b[0], 0, b[1])[0] > P(a_[0], 0, a_[1])[0] + .02 for a_, b in zip(SHELL, SHELL[1:])]
    def rail(want):   # wooden rail over the top with dust on it
        pt = [P(c[0], c[2] + 2, c[1]) for c in SHELL]; run = [i for i in range(NS - 1) if front[i] == want]
        for w_, m_, n_ in ((9 * s + 1, 'void', S(1)), (7 * s, 'wood2', S(3))):
            k = np.zeros(L.m.shape, bool)
            for i in run: k |= L.line([pt[i], pt[i + 1]], max(2, round(w_)))
            L.put(k, m_, n_)
        L.rim(k, 1, -1, .26, -.12); L.add(k, .05 * G); L.put(k & ~sh(k, 0, 1) & (dust > -.4), 'white', S(4 if big else 3))
    done = False
    for i in sorted(range(NS - 1), key=lambda i: (front[i], -depth(((SHELL[i][0] + SHELL[i + 1][0]) / 2, (SHELL[i][1] + SHELL[i + 1][1]) / 2)))):   # the shell, strip by strip: first the inside of the far side, then the leather that faces us
        A, B = SHELL[i], SHELL[i + 1]; q = L.poly([P(A[0], A[2], A[1]), P(B[0], B[2], B[1]), P(B[0], -26, B[1]), P(A[0], -26, A[1])])
        if not front[i]: L.put(q, 'coat', S(1)); continue
        if not done: rail(False); done = True
        du, dw = B[0] - A[0], B[1] - A[1]; nx = (dw * np.cos(a) - du * np.sin(a)) / np.hypot(du, dw); arc = (ARC[i] + ARC[i + 1]) / 2; v = (P(A[0], 0, A[1])[1] - L.yy) / s; pil = 0
        if abs(arc) < 58: p_, r_ = (arc / 11 + (v - 6) / 15) / 2, (arc / 11 - (v - 6) / 15) / 2; fp, fr = p_ - np.floor(p_), r_ - np.floor(r_); pil = np.where((v > 21) & (v < 186), .16 * (np.minimum(np.minimum(fp, 1 - fp), np.minimum(fr, 1 - fr)) * 2.6 - .5) + .09 * (fp - .5), 0)   # deep-buttoned: every diamond is a small cushion
        roll = .10 * np.cos(np.clip(abs(arc) - 64, -9, 9) / 9 * 1.57) if 55 < abs(arc) < 73 else 0
        L.put(q, 'plum', np.clip(.35 + .15 * nx + .10 * np.exp(-((nx - .45) / .2) ** 2) + .05 * G + pil + roll - .05 * (v < 6) - .10 * np.clip(1 - (hgt(arc) - v) / 16, 0, 1) - .0006 * np.clip(90 - v, 0, 200), .06, .8)); vis |= q
    L.add(vis & (G2 > .62), .05)   # leather gone dull and dry
    for q in (-58, 58, -72, 72):   # piping
        if seen(q): k = L.line([Q(q, -26), Q(q, hgt(q) - 6)], 1) & vis; L.add(k, .12); L.add(sh(k, -1, 0) & vis, -.12)
    for j in range(1, 13):   # buttons where the folds meet
        for i in range(-5, 6):
            q, v = i * 11, 6 + 15 * j
            if (i + j) % 2 == 0 and v > 20 and seen(q): c = Q(q, v); r = 2.4 * s + .3; L.add(L.ell(c[0], c[1], r + 1.4 * s, r + s) & vis, -.10); L.put(L.ell(c[0], c[1], max(.7, r - .6), max(.7, r - .6)), 'plum', S(3)); L.put(L.rect(round(c[0] + .4 * r), round(c[1] - .5 * r), 1, 1), 'plum', S(5))
    rail(True)
    for q in np.linspace(ARC[0] + 4, ARC[-1] - 4, 74 if big else 36):   # brass nails
        if seen(q): c = Q(q, hgt(q) - 11); z = 1 + big; L.put(L.rect(round(c[0]), round(c[1]), z, z), 'metal', S(4)); L.put(L.rect(round(c[0]) + big, round(c[1]), 1, 1), 'metal', S(5 + big))
    c = P(0, 226, -56); f = max(.3, np.cos(a)); k = L.ell(c[0], c[1] + 5 * s, 20 * s * f, 10 * s); L.put(grow(k), 'void', S(1)); L.put(k, 'wood2', S(3)); L.rim(k, 1, -1, .25, -.15); k = L.ell(c[0], c[1] + 5 * s, 9 * s * f, 5 * s); L.put(k, 'wood2', S(2)); L.rim(k, -1, 1, .2, -.1)   # carved crest
    if cables: _cables(L, cables, s, vis, Q, seen, hgt)
    return outline(L)
WOUNDS = [(16, 128, 1.), (-36, 84, .85), (40, 58, .8), (-20, 172, .7)]   # where they come out of the leather: (q, v, size)
ROOTS = [   # ways of the cables from each wound, mostly along the slit, so that they never look like legs: (thickness, (dq, dv) steps)
    [(6, (3, 12), (4, -14), (12, -70), (8, -150)), (5, (-5, 9), (-12, -14), (-18, -70), (-22, -160)), (5, (6, 6), (14, -20), (34, -70), (58, -160)), (4, (-3, -10), (-7, 16), (2, 62), (0, 110)), (4, (5, -8), (10, 20), (20, 60), (24, 84))],
    [(6, (-2, 10), (-4, -14), (-8, -64), (-4, -114)), (5, (-6, 7), (-14, -16), (-28, -64), (-36, -114)), (4, (-3, -8), (-8, 18), (-20, 68), (-26, 126)), (4, (5, 6), (10, -18), (16, -72), (20, -114))],
    [(5, (2, 10), (4, -12), (0, -52), (2, -90)), (4, (5, 7), (12, -16), (22, -54), (24, -90)), (4, (3, -7), (8, 16), (18, 70), (26, 118))],
    [(4, (-2, 7), (-10, -16), (-36, -74), (-48, -200)), (4, (3, -6), (8, 14), (12, 42), (8, 54))]]
AWAY = ((-30, 0, 4, ((-30, -12), (-70, 34), (-130, 58), (-200, 20), (-290, -30))), (34, 0, 3.4, ((26, -14), (62, 22), (120, 40), (190, 4), (290, -44))), (-62, 0, 5, ((-18, -4), (-40, 50), (-80, 104), (-150, 118), (-290, 66))), (64, -20, 4, ((16, 0), (34, 60), (72, 120), (150, 128), (290, 84))))
def _cables(L, stage, s, vis, Q, seen, hgt):
    big = s > .8; z = s if big else s * 1.25
    for i, (q, v, w, P_) in enumerate(AWAY[:stage + 1] if big and stage > 1 else ()):   # some have left the chair and hang away to the board
        if seen(q): c = Q(q, hgt(q) + 6 + v); cable(L, [(c[0] - .2 * P_[0][0] * s, c[1] + 16 * s), c] + [(c[0] + a * s, c[1] + b * s) for a, b in P_], w * z, i + 7)
    for q0, v0, k_ in WOUNDS[:1 + stage]:   # split leather: raised lip, dark inside
        if not seen(q0): continue
        c = Q(q0, v0); fx = max(.35, (Q(q0 + 4, v0)[0] - Q(q0 - 4, v0)[0]) / (8 * s)); L.add(L.ell(c[0], c[1], 14 * k_ * s * fx + 5 * s, 22 * k_ * s + 5 * s) & vis, -.08)
        for g_, m_, n_ in ((3, 'plum', S(5)), (1.2, 'red', S(3)), (0, 'void', S(1))): L.put((np.abs(L.xx - c[0]) / ((10 * k_ + g_) * s * fx) + (np.abs(L.yy - c[1]) / ((21 * k_ + g_ * 1.6) * s)) ** 1.6 < 1) & vis, m_, n_)
    for j, (q0, v0, k_) in enumerate(WOUNDS[:1 + stage]):
        for i, (w, *P_) in enumerate(ROOTS[j] if seen(q0) else ()):
            p = [(q0 + P_[0][0] * .2, v0 + P_[0][1] * .25)] + [(q0 + a, min(v0 + b, hgt(q0 + a) + 10)) for a, b in P_]; p = [q for q in p if seen(q[0]) and q[1] > -(140 if big else 30)]
            if len(p) < 3: continue
            pts = [Q(a, b, 3) for a, b in p]; cable(L, pts, w * z * .9, j * 20 + i); cable(L, crv(pts, False, 9)[:9], w * z * .9 + 1.6, j * 20 + i, 5, False)   # thick where it leaves the leather
    for q0, v0, f in ((16, 138, 1), (-36, 98, -1), (40, 72, 1), (-20, 184, -1))[:1 + stage] if big else ():   # thin feelers with a curl at the tip
        if seen(q0): c = Q(q0, v0); cable(L, [c] + [(c[0] + f * a, c[1] - b) for a, b in ((14, 14), (24, 34), (20, 50), (11, 50), (12, 41), (17, 42))], 1.6, 77, 6)
def chair_back(turn=0, cables=2):
    """-> Layer: the high-backed chair from behind, big, waist-high (seat y 236, top y 9, x 160..320). turn 0..3 = 0, 24, 52, 78 degrees (her front comes round over the right side), cables 0..3 = how far they have grown."""
    return lay(_chair, turn, cables, 1., 240, 236)
def chair(turn=0, cables=2):
    """-> Layer: the same chair in the size of the room, feet on the floor (y 238), top y 82, x 203..277."""
    return lay(_chair, turn, cables, ROOM['chair'][2], *ROOM['chair'][:2])

# ---------------------------------------------------------------- the room
def _room():
    L = Layer(); x0, y0, x1, y1 = ROOM['wall']; X, Y = ROOM['vp']; g = streaks(L.m.shape, 3, 5, 20); gv = streaks(L.m.shape, 4, 5, 26, 0); n = blobs(L.m.shape, 6, 34, 3); n2 = blobs(L.m.shape, 9, 12, 2)
    yy = lambda x, y: Y + (y - Y) * abs(x - X) / (x1 - X)   # a height on the back wall -> the same height at x on a side wall
    L.put(L.m == 0, 'near', S(2)); L.put(L.rect(x0, y0, x1 - x0, y1 - y0), 'metal', np.clip(.30 + .05 * n + .03 * gv, 0, 1))
    for sd, a, b in ((-1, -PAD, x0), (1, x1, W + PAD)):   # side walls
        k = (L.xx >= a) & (L.xx < b) & (L.yy >= yy(L.xx, y0)) & (L.yy < yy(L.xx, y1)); L.put(k, 'metal', np.clip((.25 if sd < 0 else .20) + .05 * n + .03 * gv, 0, 1)); q = k & (L.yy > yy(L.xx, 150)); L.put(q, 'wood2', np.clip(.26 + .05 * gv - .06 * ((L.xx // 6) % 2), 0, 1)); L.put(k & (np.abs(L.yy - yy(L.xx, 150)) < 1.2), 'wood2', S(3))
    j = (L.m == MATS['metal']) & (n2 > .55); L.add(j, .07); L.add(j & ~sh(j, 0, -1), -.12)   # plaster coming off
    side = (L.xx < x0) | (L.xx >= x1); L.put(L.yy < np.where(side, yy(L.xx, y0), y0), 'near', np.clip(.30 + .05 * n, 0, 1))
    fl = L.yy >= np.where(side, yy(L.xx, y1), y1); d = np.maximum(1, L.yy - Y); u = (L.xx - X) / d * 6.3; pl = np.floor(u).astype(int)   # floor boards run to the vanishing point
    L.put(fl, 'wood2', np.clip(.35 + .035 * ((pl * 7919) % 5 - 2) + .04 * g + .06 * n + .0012 * (L.yy - y1), 0, 1)); L.add(fl & (u - pl < 6.3 / d), -.16)
    L.put(L.line([(x0, y0), (x0, y1)]) | L.line([(x1, y0), (x1, y1)]) | L.line([(x0, y0), (x1, y0)]), 'near', S(1))
    a, b = ROOM['door']; box = lambda a, b, u, v: L.poly([(a, yy(a, u)), (b, yy(b, u)), (b, yy(b, v)), (a, yy(a, v))])   # door on the left, night under it
    k = box(a - 3, b + 3, 60, 206); L.put(k, 'wood2', S(3)); L.rim(k, 1, 0, .15, -.1); k = box(a, b, 64, 206); L.put(k, 'wood2', np.clip(.27 + .05 * gv, 0, 1)); L.rim(k, 1, 0, -.12, .1)
    for u, v in ((74, 122), (134, 192)): q = box(a + 5, b - 5, u, v); L.add(q, -.09); L.rim(q, 1, 1, .15, -.05)
    L.put(L.ell(b - 3, 136, 1.8, 1.8), 'metal', S(5)); L.put(box(a, b, 204, 206), 'sky', S(3))
    for a, b in ROOM['windows']:   # two boarded windows on the right
        k = box(a - 2, b + 2, 46, 142); L.put(k, 'wood2', S(3)); k = box(a, b, 49, 139); L.put(k, 'sky', np.clip(.80 - .003 * (L.yy - 40), 0, 1), .62); L.put(L.rect((a + b) // 2, 0, 1, 200) & k, 'near', S(1))
        for v, h, t_ in ((56, 10, 3), (79, 8, -2), (98, 11, 2), (120, 9, -3)): q = L.poly([(a - 3, yy(a, v)), (b + 3, yy(b, v) + t_), (b + 3, yy(b, v + h) + t_), (a - 3, yy(a, v + h))]); L.put(q, 'wood2', np.clip(.24 + .05 * g, 0, 1)); L.add(q & ~sh(q, 0, 1), .18); L.put(L.rect(a - 1, round(yy(a, v + h / 2)), 1, 1) | L.rect(b, round(yy(b, v + h / 2)) + t_, 1, 1), 'void', S(1))
    _board(L, g, n); _desk(L, g, n)
    cx, cy, r = ROOM['clock']; L.put(L.ell(cx, cy, r + 1, r + 1), 'void', S(1)); L.put(L.ell(cx, cy, r, r), 'wood2', S(4)); k = L.ell(cx, cy, r - 2.4, r - 2.4); L.put(k, 'white', S(4)); L.add(k & (L.xx - L.yy < cx - cy - 4), -.13)   # clock over the board: 3:13
    for i in range(12): L.put(L.rect(round(cx + (r - 4) * np.sin(i * .5236)), round(cy - (r - 4) * np.cos(i * .5236)), 1, 1), 'void', S(1))
    L.put(L.line([(cx, cy), (cx + 5, cy + 1)], 2) | L.line([(cx, cy), (cx + 8, cy - 2)], 1), 'void', S(0)); return L
def _board(L, g, n):
    x0, y0, x1, y1 = ROOM['board']; k = L.rect(x0 - 2, y0, x1 - x0 + 4, y1 - y0); L.put(sh(k, 3, 2) & ~k, 'void', S(1)); L.put(k, 'wood2', np.clip(.34 + .04 * g + .03 * n, 0, 1))
    q = L.rect(x0 - 5, y0 - 2, x1 - x0 + 10, 5); L.put(q, 'wood2', S(3)); L.rim(q, 0, -1, .25, -.15); L.put(L.rect(x0 - 5, y0 - 3, x1 - x0 + 10, 1) & (g > -.4), 'white', S(3)); q = L.rect(x0 - 3, y0 + 3, x1 - x0 + 6, 5); L.put(q, 'wood2', S(3)); L.rim(q, 0, -1, .1, -.2)   # crown moulding with dust on it
    r = np.random.default_rng(1)
    for p in range(3):
        a = x0 + 120 * p; q = L.rect(a + 7, 54, 106, 96); L.put(q, 'near', np.clip(.32 + .04 * n, 0, 1)); L.rim(q, -1, -1, -.12, .22); L.put(L.rect(a, 48, 1, 104), 'void', S(1)); L.put(L.rect(a + 1, 48, 1, 104), 'wood2', S(4))
        for i in range(8):
            if i % 2: L.put(L.rect(a + 10, 69 + 11 * i, 100, 1), 'paper', np.clip(.36 + .1 * g, 0, 1))   # paper strips between the rows
            for c in range(12):
                x, y = jack(p, c, i); dab(L, x - 1, y, 4, 2, 'metal', S(2)); dab(L, x, y - 1, 2, 4, 'metal', S(2)); dab(L, x, y, 2, 2, 'white', S(2)); dab(L, x + 1, y, 1, 1, 'white', S(5 if r.random() < .5 else 4))   # dead lamp: a blind glass bead
                dab(L, x - 1, y + 4, 4, 4, 'metal', S(3)); dab(L, x + 2, y + 4, 1, 2, 'metal', S(5)); dab(L, x, y + 4, 2, 1, 'metal', S(5)); dab(L, x, y + 5, 2, 2, 'void', S(0))
    x, y = ROOM['amber']; q = L.rect(x - 7, 55, 16, 2); L.put(q, 'paper', S(5))
    for i, (a, b, sag) in enumerate((((0, 2, 2), (0, 9, 5), 30), ((0, 11, 5), (1, 3, 3), 30), ((2, 6, 1), (2, 10, 5), 26), ((2, 1, 5), (2, 7, 6), 14), ((0, 4, 6), (0, 7, 6), 10))):   # old patch cords nobody pulled out
        (xa, ya), (xb, yb) = jack(*a), jack(*b); cable(L, [(xa + 1, ya + 6), (xa + 3, ya + 13), ((xa + xb) / 2, max(ya, yb) + sag), (xb - 2, yb + 13), (xb + 1, yb + 6)], 1, i + 60)
        for u, v in ((xa, ya), (xb, yb)): L.put(L.rect(u, v + 4, 2, 5), 'metal', S(5)); L.put(L.rect(u, v + 7, 2, 3), 'near', S(1))
def _desk(L, g, n):
    x0, y0, x1, y1 = ROOM['board']; dk = ROOM['desk']; k = L.rect(x0 - 2, dk + 3, x1 - x0 + 4, 28); L.put(k, 'wood2', np.clip(.22 + .03 * g, 0, 1))   # front
    for p in range(6): q = L.rect(x0 + 60 * p + 5, dk + 8, 50, 17); L.add(q, -.07); L.rim(q, 1, 1, .16, -.06)
    L.put(L.rect(x0 - 2, 206, x1 - x0 + 4, 2), 'void', S(1)); k = L.rect(x0 - 2, 152, x1 - x0 + 4, dk - 151); L.put(k, 'white', np.clip(.24 + .0045 * (L.yy - 152) + .035 * g + .03 * n, 0, 1)); L.put(L.rect(x0 - 2, 152, x1 - x0 + 4, 1), 'void', S(1)); k = L.rect(x0 - 5, dk, x1 - x0 + 10, 4); L.put(k, 'wood2', S(4)); L.rim(k, 0, -1, .16, -.24)   # sloped shelf, grey with dust
    for i in range(44):   # plugs standing in their row, little keys before them
        x = 66 + 8 * i; L.put(L.rect(x, 154, 2, 5), 'near', S(1)); L.put(L.rect(x, 151, 2, 3), 'metal', S(4)); L.put(L.rect(x + 1, 151, 1, 3), 'metal', S(6)); L.put(L.rect(x - 1, 159, 4, 1), 'void', S(1))
        if x < 100 or 200 < x < 316 or x > 360: L.put(L.rect(x, 165, 2, 3), 'near', S(1)); L.put(L.rect(x, 165, 1, 1), 'white', S(4))
    x, y = ROOM['cup']; L.put(L.ell(x, y + 4, 15, 4), 'white', S(4)); q = L.ell(x, y + 3, 11, 3); L.put(sh(q, -2, 1), 'void', S(1)); L.put(q, 'white', S(5)); L.rim(q, 1, -1, .12, -.2); q = L.poly([(x - 7, y - 8), (x + 7, y - 8), (x + 6, y - 1), (x + 3, y + 2), (x - 3, y + 2), (x - 6, y - 1)]); L.put(grow(q), 'void', S(1)); L.put(q, 'white', S(6)); L.put(q & (L.xx < x - 2), 'white', S(4)); L.put(L.ell(x, y - 8, 7, 1.6), 'white', S(6)); L.put(L.ell(x, y - 8, 5.4, 1), 'wood', S(4)); L.put(L.ell(x + 9, y - 4, 3.4, 3.4) & ~L.ell(x + 9, y - 4, 2, 2) & (L.xx > x + 6), 'white', S(6))
    x, y = ROOM['log']; q = L.poly([(x - 24, y + 5), (x - 18, y - 5), (x + 18, y - 5), (x + 24, y + 5)]); L.put(sh(q, -1, 2) | grow(q), 'void', S(1)); L.put(q, 'paper', S(5)); L.put(L.rect(x, y - 5, 1, 10), 'paper', S(2))
    for i in range(4): L.put(L.rect(x - 17 - i, y - 3 + 2 * i, 14 + i, 1) | L.rect(x + 3, y - 3 + 2 * i, 14 + i, 1), 'paper', S(3))
    x, y = ROOM['headset']; k = L.line(crv([(x - 9, y + 2), (x - 6, y - 7), (x + 2, y - 8), (x + 8, y)], False), 2); L.put(k, 'metal', S(4)); L.add(k & ~sh(k, 0, 1), .2); L.put(L.ell(x - 9, y + 2, 3.4, 3) | L.ell(x + 9, y + 2, 3.4, 3), 'near', S(1)); L.put(L.rect(x - 9, y, 2, 1) | L.rect(x + 9, y, 2, 1), 'metal', S(5))
def _roots():   # from the chair up into the holes of the board
    L = Layer()
    for i, (p, c, j) in enumerate(((1, 0, 5), (1, 2, 2), (1, 3, 6), (2, 1, 3), (1, 10, 6), (2, 4, 5), (0, 9, 6), (1, 4, 0), (1, 8, 1), (2, 0, 6), (0, 11, 2))):
        x, y = jack(p, c, j); sd = 1 if x > 240 else -1; x_ = 240 + sd * (30 + 5 * (i % 3)); cable(L, [(x + 1, y + 6), (x - sd * 2, y + 15), ((x + x_) / 2 + sd * 5, max(y + 24, 164 - 3 * (i % 4))), (x_, 178 + 3 * (i % 5)), (240 + sd * 16, 198)], 1.6 if i % 2 else 2.4, i); L.put(L.rect(x, y + 4, 2, 5), 'metal', S(5)); L.put(L.rect(x, y + 8, 2, 3), 'near', S(1))
    return L
def _floor_cables():
    L = Layer()
    for i, P in enumerate(([(224, 214), (200, 236), (150, 232), (110, 246), (70, 238), (28, 215)], [(256, 214), (290, 238), (340, 230), (372, 250), (430, 262)], [(232, 220), (210, 250), (170, 262), (120, 300)], [(250, 222), (262, 250), (300, 262), (330, 300)], [(262, 206), (312, 222), (352, 214), (396, 222), (424, 214)], [(218, 206), (170, 220), (128, 214), (84, 222), (56, 214)])): cable(L, P, (2.4, 3, 3.4, 2.6, 2, 2)[i], i + 30)
    return L
_beam = {}
def _stripes(dx):   # the moon through the four gaps in the boards, falling to the left, one picture 0..1 for each
    if dx not in _beam:
        X_ = XX - dx; v = YY - (446 - X_) * .5; s_ = 1 + (446 - X_) / 260; f = (X_ < 446) * np.clip(1.08 - (446 - X_) / 470, 0, 1)
        _beam[dx] = [(p * np.clip((v - a) / (2.5 * s_), 0, 1) * np.clip((c + 3 * s_ - v) / (2.5 * s_), 0, 1) * f).astype(np.float32) for a, c, p in ((63, 71, 1.), (80, 89, .8), (100, 109, 1.), (121, 128, .7))]
    return _beam[dx]
def beam(dx=0, stripes=(1, 1, 1, 1)): return np.maximum.reduce([b * k for b, k in zip(_stripes(dx), stripes)])   # stripes = how bright each one is, the highest first
def window(i):   # the four corners of window i (0 the far one, 1 the near one) on the right wall, on screen: top left, top right, bottom right, bottom left
    X, Y = ROOM['vp']; a, b = ROOM['windows'][i]; yy = lambda x, y: Y + (y - Y) * (x - X) / (ROOM['wall'][2] - X); return [(a, yy(a, 49)), (b, yy(b, 49)), (b, yy(b, 139)), (a, yy(a, 139))]
def _panes(): L = Layer(); k = L.poly(window(0)) | L.poly(window(1)); return (k & (lay(_room).m == MATS['sky']))   # the night one can see between the boards
# the board alive again (from c5_three on). lamps = one number 0..1, or eight, one for every row from the top
def rows(lamps): return np.clip(np.full(8, lamps, float) if np.isscalar(lamps) else np.array(lamps, float), 0, 1)
def _beads(row):
    L = Layer()
    for p in range(3):
        for c in range(12): x, y = jack(p, c, row); dab(L, x - 1, y - 1, 4, 4, 'glow', S(2)); dab(L, x, y - 1, 2, 4, 'glow', S(3)); dab(L, x - 1, y, 4, 2, 'glow', S(3)); dab(L, x, y, 2, 2, 'glow', S(5))
    return L
def _shine_room(): return (np.clip(1.15 - np.hypot(np.maximum(np.abs(XX - 240) - 150, 0) / 120, np.maximum(np.maximum(60 - YY, YY - 150), 0) / 110), 0, 1) ** 1.2).astype(np.float32)   # how far the light of the board reaches
def warm(img, f):   # honey light f (0..1, number or picture) over a finished picture
    f = np.floor(np.clip(f, 0, 1) * 9 + BAYER * .95) / 9; g = img.astype(np.float32); return np.clip(g * (1 + f[..., None] * np.array((.95, .42, -.12), np.float32)) + f[..., None] * np.array((16, 8, 0), np.float32), 0, 255).astype(np.uint8)
def night(img, k=1.):   # moonlight colour over the finished picture
    f = img.astype(np.float32); return np.clip(f * (1 - k + k * np.array((.74, 1., 1.22), np.float32)) + k * np.array((1, 4, 9), np.float32), 0, 255).astype(np.uint8)
def shine(img, m, a=.5, col=(150, 196, 214), n=5): m = np.floor(np.clip(m, 0, 1) * n + BAYER * .95) / n * a; f = img.astype(np.float32); return (f + (np.array(col, np.float32) - f * .55) * np.clip(m, 0, 1)[..., None]).clip(0, 255).astype(np.uint8)
def motes(img, t, m=None, n=70, seed=4, col=(176, 206, 214)):   # dust: every grain on its own slow way, only bright where light falls (m)
    for a, b, c, e in np.random.default_rng(seed).random((n, 4)):
        x, y = int((a * W + 9 * np.sin(t * (.25 + .4 * c) + 9 * e) - 3 * t * (c - .3)) % W), int((b * H + 5 * np.sin(t * .3 + 20 * e) + 3.2 * t * (c - .35)) % H); q = .25 if m is None else .10 + .9 * float(m[y, x]); q *= .65 + .35 * np.sin(t * (.6 + c) + 7 * e); img[y, x] = np.clip(img[y, x] + (np.array(col) - img[y, x]) * q, 0, 255)
        if c > .86 and x + 1 < W: img[y, x + 1] = np.clip(img[y, x + 1] + (np.array(col) - img[y, x + 1]) * q * .6, 0, 255)
    return img
def steam(img, x, y, t, h=30, w=5, a=.6, col=(206, 224, 226), k=1.):   # two twisting ribbons that rise and thin out
    u = (y - YY) / h; on = (u > 0) & (u < 1); m = np.zeros((H, W), np.float32)
    for ph, off, z in ((0, -.35, 1.), (2.4, .4, .8)):
        c = x + w * (off + (.25 + 1.0 * u) * np.sin(u * 5.2 - t * 1.5 + ph) * .9 + .5 * u * np.sin(u * 2.1 - t * .6 + ph * 2)); wd = w * (.22 + .55 * u) * (.75 + .25 * np.sin(u * 8 - t * 2.1 + ph)); m = np.maximum(m, z * np.clip(1.25 - np.abs(XX - c) / np.maximum(wd, .1), 0, 1))
    return shine(img, k * m * on * np.clip(u * 9, 0, 1) * np.clip(1 - u, 0, 1) ** .8, a, col, 6)
def amber(img, x, y, on=1., big=1.):   # the living lamp, small in the wide room
    if on <= 0: return img
    img = bloom(img, x + 1, y + 1, 34 * big, (232, 132, 40), .34 * on, 5); img = bloom(img, x + 1, y + 1, 9 * big, (255, 190, 90), .6 * on, 3); q = .35 + .65 * on; img[y:y + 2, x:x + 2] = np.array((255, 206, 110)) * q; img[y, x + 1] = np.array((255, 240, 190)) * q; return img
def _passing(x, d):   # her outline against the night: narrow head, neck, sloping shoulders, and on down. d = how far from the vanishing point: the nearer window shows her bigger
    s_ = d / 184; v = 110 + (YY - 110) / s_; u = np.abs(XX - x) / s_; return (np.hypot(u / 4.6, (v - 72) / 8.) < 1) | (u < 2.2) & (v > 72) | (u < np.interp(v, (84, 87, 91, 97, 139), (0, 4, 8.4, 9.8, 9.2))) & (v > 84)
def room(t, light=1., parts=(), chair_=0, cables=2, on=1., dx=0, tea=1., lamps=0, stripes=(1, 1, 1, 1), passer=None):
    """-> finished picture (H, W, 3): the dusty room now. light = how much moon 0..1, parts = compose parts standing in the room behind the chair (light them about .8),
    chair_ = turn of the chair 0..3 or None for no chair, on = the amber lamp, dx = slow drift in whole pixels (-12..12),
    lamps = the board's lamps (0..1, or eight numbers, one for each row), stripes = brightness of the four moonbeams, passer = x of her head and shoulders outside the windows (about 415..500; None = nobody)."""
    far, near = round(dx), round(dx * 1.35); b = beam(far, stripes) * light; R = rows(lamps); w = R.mean() * lay(_shine_room) if R.any() else 0; li = .58 + .16 * light + .5 * b + .34 * w; P = [(lay(_room), far, 0, li)] + [(lay(_beads, i), far, 0, k) for i, k in enumerate(R) if k > .05] + [(lay(_floor_cables), far, 0, li + .25)]
    if chair_ is not None: P.append((lay(_roots), far, 0, li + .2))
    P += list(parts)
    if chair_ is not None: P.append((chair(chair_, cables), near, 0, .80 + .2 * light + .55 * b))
    img = compose(P); img = shine(night(img) if not R.any() else warm(night(img, 1 - .6 * R.mean()), w), b, .30 - .12 * R.mean()); x, y = ROOM['amber']
    if passer is not None: g = lay(_panes)[PAD:PAD + H, PAD - far:PAD - far + W]; img[g] = (img[g] + (np.array((104, 160, 186)) - img[g]) * .62 * light).astype(np.uint8); k = g & _passing(passer + far, passer - 240); img[k] = (6, 10, 18)
    img = amber(img, x + far, y, on * (.92 + .08 * np.sin(t * 1.7)))
    if tea: x, y = ROOM['cup']; img = steam(img, x + far, y - 9, t, 34, 5, .62 * tea)
    return motes(img, t, b)

# ---------------------------------------------------------------- the board from near, in any scale
def cell(L, x, y, r, seed, wide=0, dead=True):   # one lamp (radius r) over its hole; wide > 0 = with a paper label of that width between them
    q = np.random.default_rng(seed); dy = round(r * 3.1 + (wide > 0) * 21); k = L.ell(x, y, r + 1.6, r + 1.6); L.put(sh(k, 1, 1) | sh(k, 1, 2), 'void', S(0)); L.put(k, 'metal', S(3)); L.rim(k, 1, -1, .28, -.16)
    k = L.ell(x, y, r - .4, r - .4); L.put(k, 'white', np.clip(.30 + .03 * (L.xx - x) / r - .10 * (L.yy - y) / r, 0, 1)); L.put(k & L.ell(x + r * .15, y + r * .2, r * .55, r * .5), 'white', S(1)); L.put(L.ell(x + r * .35, y - r * .4, max(.6, r * .22), max(.6, r * .22)), 'white', S(6)); L.put(k & (L.yy > y + r * .45) & (L.xx < x), 'white', S(3))
    y2 = y + dy; k = L.ell(x, y2, r * 1.25 + 1, r * 1.25 + 1); L.put(sh(k, 1, 1) | sh(k, 1, 2), 'void', S(0)); L.put(k, 'metal', S(3)); L.rim(k, 1, -1, .34, -.16)
    if r > 5: j = L.ell(x, y2, r * 1.0, r * 1.0); L.put(j, 'metal', S(4)); L.rim(j, -1, 1, .15, -.2)
    k = L.ell(x, y2, r * .72, r * .72); L.put(k, 'void', S(0)); L.put(k & ~L.ell(x - 1, y2 + 1, r * .72, r * .72) if r > 5 else k & False, 'metal', S(2)); return y2
def _wall_near():   # behind the big chair: lamps every 18 px, rows 26 px apart, 1 bay border on each side
    L = Layer(); g = streaks(L.m.shape, 23, 6, 28); n = blobs(L.m.shape, 24, 40, 3); L.put(L.m == 0, 'near', np.clip(.30 + .05 * n, 0, 1))
    for j in range(8):
        for i in range(29): x, y = -12 + 18 * i, 8 + 26 * j; cell(L, x, y, 2.6, i * 31 + j) if x not in (96, 384) else None
        L.put(L.rect(-PAD, 21 + 26 * j, 528, 2) & (g > -.5), 'paper', np.clip(.24 + .08 * g, 0, 1)) if j % 2 else None
    for x in (96, 384): k = L.rect(x - 6, -PAD, 12, H + 2 * PAD); L.put(k, 'wood2', np.clip(.34 + .05 * streaks(L.m.shape, 25, 5, 30, 0), 0, 1)); L.rim(k, 1, 0, .16, -.16)
    k = L.rect(-PAD, 206, 528, 100); L.put(k, 'white', np.clip(.26 + .04 * g + .04 * n + .001 * (L.yy - 206), 0, 1)); L.put(L.rect(-PAD, 205, 528, 1), 'void', S(0))
    for i, P in enumerate((((-24, 40), (30, 62), (80, 92), (120, 150), (160, 230)), ((-24, 120), (40, 170), (100, 176), (170, 150)), ((504, 66), (440, 120), (380, 132), (330, 110), (300, 150)), ((504, 180), (430, 196), (360, 170), (310, 190)))): cable(L, P, (4, 3, 4, 3)[i], 80 + i)
    return L
NEAR_LAMP = (402, 60)
def _beads_near():
    L = Layer()
    for j in range(8):
        for i in range(29):
            x, y = -12 + 18 * i, 8 + 26 * j
            if x not in (96, 384): L.put(L.ell(x, y, 3.4, 3.4), 'glow', S(2)); L.put(L.ell(x, y, 2.4, 2.4), 'glow', S(4)); L.put(L.ell(x, y, 1.5, 1.5), 'glow', S(6)); L.put(L.rect(x, y - 1, 1, 1), 'glow', S(7))
    return L
def near_board(t, dx=0, on=1., light=.6, parts=(), lamps=0):
    """-> finished picture (H, W, 3): the dead board close behind the big chair_back() (which stands at its own 240, 236). Give the chair and whoever sits in it as parts, compose() style, light about .9. lamps 0..1 = the whole board glows (from c5_three on); then the one living lamp is only the strongest."""
    dx = round(dx); x, y = NEAR_LAMP; fl = min(1., on * (.92 + .08 * np.sin(t * 1.7)));   # over 1 the bead would run over 255 and turn green
    wm = lamp(x + dx, y, 130, fl); b = _slant() * light; img = night(compose([(lay(_wall_near), dx, 0, .42 + .30 * b + .9 * wm + .16 * lamps)] + [(lay(_beads_near), dx, 0, lamps * (.9 + .04 * np.sin(t * 1.1)))] * (lamps > .05) + [(L, a, c, q * (.72 + .35 * b + .7 * wm + .10 * lamps)) for L, a, c, q in parts]), 1 - .6 * lamps); img = shine(warm(img, .55 * lamps) if lamps else img, b, .16); x += dx
    if on > 0 and not any(L.m[y + PAD - c, x + PAD - a] for L, a, c, _ in parts): img = bloom(img, x, y, 90, (226, 122, 36), .30 * fl, 6); img = bloom(img, x, y, 20, (255, 184, 84), .6 * fl, 4); k = np.hypot(XX - x, YY - y) < 2.6; img[k] = np.array((255, 208, 112)) * (.3 + .7 * fl); img[y - 1, x + 1] = (255, 244, 206)
    return motes(img, t, .25 + .6 * b, 60, 7)
def _slant():   # one broad soft shaft of moonlight from the upper right
    if 's' not in _beam: v = YY + XX * .5; _beam['s'] = np.maximum(np.clip(1 - np.abs(v - 268) / 26, 0, 1), .7 * np.clip(1 - np.abs(v - 340) / 18, 0, 1)).astype(np.float32)
    return _beam['s']

# ---------------------------------------------------------------- at the floor, from under the desk: we look out into the room. The door is off to the left, the big chair stands on the right
LOW = dict(desk=40, wall=122, vp=(240, 96), chair=(356, 184), walk=204)   # lower edge of the desk over us, foot of the far wall, vanishing point, middle of the chair's foot, the line big feet walk on (soles)
def _low_floor():
    L = Layer(); g = streaks(L.m.shape, 131, 7, 34); gv = streaks(L.m.shape, 132, 5, 26, 0); n = blobs(L.m.shape, 133, 40, 3); f = blobs(L.m.shape, 134, 9, 2); X, Y = LOW['vp']; w = LOW['wall']
    L.put(L.m == 0, 'metal', np.clip(.25 + .05 * n + .03 * gv, 0, 1)); k = (L.yy >= 60) & (L.yy < w); L.put(k, 'wood2', np.clip(.27 + .05 * gv, 0, 1)); L.add(k & (L.xx % 17 < 1), -.12); L.add(k & (L.xx % 17 == 1), .05)   # far wall, panelled below
    L.put(L.rect(-PAD, w - 9, 600, 9), 'wood2', S(3)); L.put(L.rect(-PAD, w - 9, 600, 1), 'white', S(3)); L.put(L.rect(-PAD, w - 1, 600, 1), 'void', S(0))
    k = L.yy >= w; d = np.maximum(1, L.yy - Y); u = (L.xx - X) / d * 1.9; pl = np.floor(u).astype(int); L.put(k, 'wood2', np.clip(.36 + .05 * ((pl * 7919) % 5 - 2) + .03 * gv * (L.yy > 150) + .06 * n + .0008 * (L.yy - w), 0, 1)); q = u - pl; L.put(k & (q < 2.6 / d), 'void', S(2)); L.add(k & (q >= 2.6 / d) & (q < 5 / d), .13)
    for i, y in ((-3, 140), (-2, 176), (-1, 151), (0, 232), (0, 138), (1, 166), (2, 146), (3, 208), (4, 158)):   # where the boards are joined, with their nails
        a, b = X + i * (y - Y) / 1.9, X + (i + 1) * (y - Y) / 1.9; L.put(L.line([(a, y), (b, y)], 1), 'void', S(2)); z = 1 + (y > 190)
        for x in (a + (b - a) * .2, a + (b - a) * .8): L.put(L.rect(round(x), y - 4 - z, z, z), 'void', S(0)); L.put(L.rect(round(x), y + 3, z, z), 'void', S(0))
    j = k & (g + .8 * n > .75) & (f > -.2); L.add(j, .07); r = np.random.default_rng(8)   # dust lies along the boards, with crumbs in it
    for a, b in r.random((240, 2)): y = w + 3 + 140 * b ** 1.5; z = 1 + (b > .55); L.put(L.rect(round(a * 560 - 40), round(y), z + (a * 50 % 1 > .6), 1), 'white', S(2 if a * 37 % 1 < .5 else 3))
    return L
def _low_desk():   # what frames the picture: the underside of the desk with its joists, a leg on either side, cobwebs, a cable that hangs down
    L = Layer(); g = streaks(L.m.shape, 135, 7, 40); gv = streaks(L.m.shape, 136, 7, 40, 0); y0 = LOW['desk']; k = L.yy < y0; L.put(k, 'near', np.clip(.24 + .07 * g + .0022 * L.yy, .05, 1))
    for y in (10, 25): L.add(L.rect(-PAD, y, 600, 1), -.2); L.add(L.rect(-PAD, y + 1, 600, 1), .08)
    for x in (112, 236, 372): q = L.poly([(x - 9, -PAD), (x + 9, -PAD), (x + 7, y0 - 9), (x - 7, y0 - 9)]); L.put(q, 'near', np.clip(.32 + .06 * gv, 0, 1)); L.rim(q, 1, 0, .14, -.18)
    q = L.rect(-PAD, y0 - 8, 600, 9); L.put(q, 'wood2', np.clip(.26 + .05 * g, 0, 1)); L.rim(q, 0, 1, .16, -.12); L.put(L.rect(-PAD, y0 + 1, 600, 1), 'void', S(0))
    for sd, x in ((-1, 10), (1, 470)):   # legs, turned
        q = L.poly([(x - 13, y0), (x + 13, y0), (x + 13, y0 + 34), (x + 8, y0 + 44), (x + 11, y0 + 58), (x + 8, 222), (x + 12, 232), (x + 12, 250), (x - 12, 250), (x - 12, 232), (x - 8, 222), (x - 11, y0 + 58), (x - 8, y0 + 44), (x - 13, y0 + 34)]); L.put(sh(q, 0, 4) | sh(q, 3 * sd, 2), 'void', S(1)); L.put(q, 'wood2', np.clip(.25 + .06 * gv, 0, 1)); L.rim(q, -sd, 0, .24, -.12)
        for y in (y0 + 46, 226): L.add(q & (L.yy == y), -.2); L.add(q & (L.yy == y + 1), .14)
        c = (x - sd * 13, y0 + 1); pt = [(c[0] - sd * 44 * np.cos(a), c[1] + 36 * np.sin(a)) for a in (.05, .5, 1., 1.5)]
        for p in pt: L.put(L.line([c, p]), 'white', S(2))
        for r_ in (.35, .62, .9): L.put(L.line(crv([(c[0] + (p[0] - c[0]) * r_, c[1] + (p[1] - c[1]) * r_) for p in pt], False)), 'white', S(2))
    cable(L, [(150, 20), (156, y0 + 4), (178, y0 + 17), (206, y0 + 12), (218, 20)], 3, 150); return L
def _low_chair():   # foot of the wing chair: seat, column, four claws, cables down to the floor
    L = Layer(); x, y = LOW['chair']; g = streaks(L.m.shape, 137, 4, 20); q = L.poly([(x - 70, -PAD), (x + 70, -PAD), (x + 70, 66), (x + 62, 74), (x - 62, 74), (x - 70, 66)]); L.put(q, 'plum', np.clip(.24 + .04 * g + .08 * ((x - L.xx) / 70), .08, .6)); L.rim(q, -1, 0, .12, -.1); L.put(L.rect(x - 70, 62, 140, 1), 'plum', S(1)); [L.put(L.rect(x - 66 + 7 * i, 67, 2, 2), 'metal', S(4)) for i in range(20)]
    for dx, dy, w in ((-20, -14, 7), (26, -13, 7), (-60, 5, 10), (58, 8, 10)): k = L.line(crv([(x, y - 34), (x + dx * .4, y - 26), (x + dx * .8, y + dy - 12), (x + dx, y + dy)], False), w); L.put(grow(k), 'void', S(0)); L.put(k, 'wood2', S(3)); L.rim(k, -1, -1, .2, -.14)
    k = L.poly([(x - 8, 74), (x + 8, 74), (x + 7, 100), (x + 12, 108), (x + 8, 116), (x + 10, y - 28), (x + 5, y - 18), (x - 5, y - 18), (x - 10, y - 28), (x - 8, 116), (x - 12, 108), (x - 7, 100)]); L.put(grow(k), 'void', S(0)); L.put(k, 'wood2', S(3)); L.rim(k, -1, 0, .22, -.14)
    for i, P in enumerate(([(x - 48, 74), (x - 52, 120), (x - 40, 166), (x - 70, 178), (x - 130, 168), (x - 210, 174)], [(x + 34, 74), (x + 30, 130), (x + 48, 168), (x + 100, 172), (x + 180, 160)], [(x - 16, 74), (x - 26, 130), (x - 14, 172), (x + 20, 186), (x + 60, 214), (x + 150, 222)])): cable(L, P, (3, 3, 4)[i], 152 + i)
    return L
def _low_light(): return np.maximum.reduce([np.clip(1 - np.abs(XX - x - (YY - 122) * .9) / (w + np.maximum(0, YY - 122) * .12), 0, 1) ** .6 * (YY > 122) * a for x, w, a in ((62, 13, .9), (104, 11, .7), (150, 12, 1.))]).astype(np.float32)   # the moon lies on the floor in stripes
def low(t, dx=0, lamps=0, light=1., parts=(), front=(), chair_=1., wet=None, desk=1.):
    """-> finished picture: from under the desk, at floor level. parts = compose parts out in the room, behind the desk's legs (soles on LOW['walk'], light about .8); front = parts in here with us, before everything. lamps 0..1 = the board over us glows onto the floor. wet = mask (H, W) of prints, see foot(). desk = 0: without the desk round the picture."""
    far, near = round(dx), round(dx * 1.6); b = lay(_low_light) * light; g = np.clip((YY - 116) / 60, 0, 1) * np.clip(1.25 - np.abs(XX - 240) / 330, 0, 1) * lamps; li = .52 + .34 * b + .36 * g; img = compose([(lay(_low_floor), far, 0, li)]); img = shine(img, b, .20)
    if wet is not None: img = wet_(img, wet, t)
    P = [(lay(_low_chair), far, 0, (.66 + .2 * b + .5 * g) * chair_)] * bool(chair_) + list(parts); img = over_(img, P) if P else img; img = warm(night(img, 1 - .7 * lamps), g); F = [(lay(_low_desk), near, 0, .60 + .25 * np.clip((YY - 40) / 90, 0, 1))] * bool(desk) + list(front); return motes(over_(img, F) if F else img, t, .25 + .6 * b, 46, 31)
SOLE = dict(shoe=(((-30, 0), (-29, 6), (-22, 8), (-12, 6), (-11, -5), (-21, -7), (-28, -6)), ((-3, 5), (6, 8), (18, 10), (28, 8), (35, 2), (33, -4), (24, -8), (10, -8), (-3, -5))),   # sole and heel of the neat shoe; a long bare foot: heel, outer edge, ball, five toes. (forward, inward)
            bare=(((-34, 0), (-32, 6), (-24, 7), (-14, 3), (0, -1), (8, 8), (18, 10), (24, 5), (24, -5), (16, -9), (0, -9), (-16, -8), (-28, -7)), *(tuple((u + r * np.cos(a), v + .8 * r * np.sin(a)) for a in np.linspace(0, 6.28, 9)[:-1]) for u, v, r in ((32, 7, 4.6), (33, 1.5, 3.4), (31.5, -2.6, 3), (29, -6.2, 2.7), (26, -9.2, 2.4)))))
def foot(x, y, kind='shoe', s=1., ang=0., sq=.6):   # one print on the boards -> mask (H, W). kind 'shoe' = always her LEFT foot, 'bare' = always the right; 70 px long at s 1; ang = where it goes (0 right, 90 away from us); sq = how flat we see the floor. Use |= to add them up
    a = np.radians(ang); sd = -1 if kind == 'shoe' else 1; im = Image.new('L', (W, H)); d = ImageDraw.Draw(im)
    for q in SOLE[kind]: d.polygon([(x + s * (u * np.cos(a) - sd * v * np.sin(a)), y - s * sq * (u * np.sin(a) + sd * v * np.cos(a))) for u, v in q], fill=255)
    return np.array(im) > 0
def wet_(img, m, t=0, a=1.):   # water on wood: darker, with the light on its far edge and a few slow gleams. a = how wet
    up_ = m & ~sh(m, 0, 1); lo = m & ~sh(m, 0, -1); g = np.sin(XX * .23 + YY * .4 + t * .8) + np.sin(XX * .11 - t * .5); f = img.astype(np.float32); f[m] *= 1 - .46 * a; f[m & (g > .9)] += np.array((10, 20, 26)) * a; f[up_] += np.array((26, 44, 52)) * a; f[lo & (g > 0)] += np.array((52, 76, 84)) * a; return f.clip(0, 255).astype(np.uint8)

# ---------------------------------------------------------------- the framed card
CARD = (140, 40, 200, 74)   # x, y of the printed card, width, height of its upper half at the tear
def _card(half):   # 'top' = what still hangs in the frame, 'low' = the strip from the box, where it fits. Same coordinates, so they meet
    L = Layer(); x, y, w, h = CARD; e = y + h + np.round(tear(np.clip((L.xx - x) / w, 0, 1))); n = blobs(L.m.shape, 21, 30, 3); f = blobs(L.m.shape, 22, 10, 2); box = L.rect(x, y, w, h + 48); k = box & ((L.yy < e) if half == 'top' else (L.yy >= e))
    ed = np.minimum(np.minimum(L.xx - x, x + w - 1 - L.xx), np.minimum(L.yy - y, y + h + 47 - L.yy)); L.put(k, 'paper', np.clip(.77 + .035 * n + .02 * f - .14 * np.clip(1 - ed / (7 + 4 * f), 0, 1), .2, .95)); j = k & (n > .42); L.add(j, -.05); L.add(j & ~(sh(j, 1, 0) & sh(j, -1, 0) & sh(j, 0, 1) & sh(j, 0, -1)), -.05)
    near = np.abs(L.yy - e + (1 if half == 'top' else -1)) < 1.6 + .8 * f; L.put(k & near, 'white', S(6)); L.add(k & near & (f < -.1), -.06)   # white torn fibres
    for a, b in ((6, 2), (10, 1)): L.put(L.rect(x + a, y + a, w - 2 * a, h + 48 - 2 * a) & ~L.rect(x + a + b, y + a + b, w - 2 * a - 2 * b, h + 48 - 2 * a - 2 * b) & k & ~near, 'red', S(4))
    o = Layer(); d = ImageDraw.Draw(Image.new('L', (4, 4)))
    def mid(yy, tx, size, bold, mat, v, f_=None): o.text(round(x + w / 2 - d.textlength(tx, fnt(size, bold, f_)) / 2), yy, tx, mat, v, size, bold, f_)
    if half == 'top': mid(y + 15, 'RULES FOR', 8, True, 'red', S(4)); mid(y + 24, 'OPERATORS', 16, True, 'red', S(4)); o.put(o.rect(x + 40, y + 47, 48, 1) | o.rect(x + 112, y + 47, 48, 1) | o.rect(x + 98, y + 46, 4, 3), 'red', S(4)); mid(y + 49, 'AN OPERATOR MUST', 16, False, 'void', S(1), 'PixelifySans.ttf')
    else: mid(y + h + 9, 'NEVER HANG UP FIRST', 16, False, 'void', S(1), 'PixelifySans.ttf')
    q = (o.m > 0) & k; L.m[q] = o.m[q]; L.s[q] = np.clip(o.s[q] + .07 * f[q], .05, 1); return L
RULES = _card('top')

# ================================================================ the shots
def drift(t, T, a, b): return round(a + (b - a) * float(ease(t / T)))
def over_(img, parts):   # compose() in front of a finished picture
    k = np.zeros((H, W), bool)
    for L, dx, dy, _ in parts: k |= (L.m[PAD - dy:PAD - dy + H, PAD - dx:PAD - dx + W] if max(abs(dx), abs(dy)) <= PAD else sh(L.m, dx, dy)[PAD:PAD + H, PAD:PAD + W]) > 0
    return np.where(k[..., None], compose(parts), img)
def line_(img, pts, col, lit, w=1):   # a cord drawn on the finished picture
    im = Image.fromarray(img); d = ImageDraw.Draw(im); p = [tuple(int(round(v)) for v in q) for q in crv(pts, False, 9)]; d.line([(x + 1, y) for x, y in p], fill=lit, width=1); d.line(p, fill=col, width=w); return np.array(im)
def feeler(img, p0, steps, k, t, w=2):   # a thin black cable that grows: k 0..1 of its way is there; the tip looks about
    p = np.array(crv([p0] + [(p0[0] + a, p0[1] + b) for a, b in steps], False, 14)); n = max(2, int(len(p) * min(1, k))); p = p[:n].copy(); p[:, 0] += np.round(1.6 * np.linspace(0, 1, n) ** 3 * np.sin(t * 1.3)); p = [tuple(int(round(v)) for v in q) for q in p]; im = Image.fromarray(img); d = ImageDraw.Draw(im)
    m = max(2, int(n * .72)); d.line(p, fill=(2, 4, 9), width=w); d.line(p[:m], fill=(2, 4, 9), width=w + 2); d.line([(x + 1, y - 1) for x, y in p[:m]], fill=(46, 72, 98), width=1); d.line([(x, y - 1) for x, y in p[m - 1:]], fill=(38, 58, 80), width=1); x, y = p[-1]; d.point([(x, y), (x, y - 1)], fill=(196, 214, 210)); return np.array(im)

# ---- c5_ivy: the little brick building in the fog
BX0, BX1, BY0, DOOR = 118, 392, 74, (234, 284, 121)
def _brick():
    L = Layer(); g = streaks(L.m.shape, 51, 5, 20); n = blobs(L.m.shape, 52, 30, 3); r = np.random.default_rng(6); k = L.rect(BX0, BY0, BX1 - BX0, 236 - BY0); L.put(k, 'wood', np.clip(.31 + .06 * n, 0, 1))
    for j, y in enumerate(range(BY0, 236, 5)):   # courses of bricks
        L.put(L.rect(BX0, y + 4, BX1 - BX0, 1), 'near', S(2))
        for x in range(BX0 - 6 * (j % 2), BX1, 12):
            a = max(BX0, x); b = min(BX1, x + 11); v = r.random(); m = 'red' if v < .22 else 'plum' if v < .4 else 'wood'; dab(L, a, y, b - a, 4, m, float(np.clip(.33 + .06 * r.normal() + .05 * float(n[y + PAD, a + PAD]), .12, .6))); dab(L, a, y, b - a, 1, m, .48); dab(L, min(BX1 - 1, x + 11), y, 1, 4, 'near', S(2))
    L.add(L.rect(BX0, BY0, 5, 170), .10); L.add(L.rect(BX1 - 10, BY0, 10, 170), -.14)
    k = L.rect(BX0 - 8, BY0 - 8, BX1 - BX0 + 16, 9); L.put(k, 'wood2', S(3)); L.rim(k, 0, -1, .28, -.2); k = L.poly([(BX0 - 4, BY0 - 8), (BX0 + 26, BY0 - 38), (BX1 - 26, BY0 - 38), (BX1 + 4, BY0 - 8)]); L.put(k, 'roof', np.clip(.36 + .07 * g - .004 * (L.yy - BY0 + 40), 0, 1))   # slate roof, moon on it
    for j, y in enumerate(range(BY0 - 36, BY0 - 8, 5)):
        L.add(k & (L.yy == y), -.16); L.add(k & (L.yy == y + 1), .08)
        for x in range(BX0 - 8 + 5 * (j % 2), BX1 + 8, 10): L.add(k & L.rect(x, y, 1, 5), -.12)
    L.put(L.rect(BX0 + 25, BY0 - 40, BX1 - BX0 - 50, 3), 'roof', S(5)); k = L.rect(334, 18, 18, 30); L.put(k, 'wood', S(3)); L.rim(k, -1, 0, .15, -.15); L.put(L.rect(332, 15, 22, 4), 'wood2', S(4))
    hole = L.poly([(196, 46), (210, 44), (220, 52), (212, 60), (200, 58)]); L.put(hole, 'void', S(1)); L.put(L.line([(198, 58), (216, 45)]) & hole, 'wood2', S(3))   # slates gone
    for x in (142, 186, 296, 344):   # windows, boarded up
        k = L.rect(x - 2, 132, 34, 56); L.put(k, 'wood2', S(4)); L.rim(k, -1, -1, .15, -.2); L.put(L.rect(x, 134, 30, 52), 'void', S(1)); L.put(L.rect(x + 14, 134, 2, 52), 'wood2', S(2)); L.put(L.rect(x - 4, 188, 38, 4), 'wood2', S(5)); L.put(L.rect(x - 4, 191, 38, 1), 'void', S(1))
        for y in (138, 152, 165, 177):
            a, b = int(r.integers(-3, 4)), int(r.integers(8, 11)); q = L.poly([(x - 3, y + a), (x + 32, y - a), (x + 32, y - a + b), (x - 3, y + a + b)]); L.put(q, 'wood2', np.clip(.44 + .08 * g, 0, 1)); L.rim(q, 0, -1, .2, -.24)
            for u in (0, 29): L.put(L.rect(x + u, y + b // 2 + round(a * (1 - 2 * u / 29)), 1, 1), 'void', S(1))
    a, b, y = DOOR; k = L.rect(a - 5, y - 6, b - a + 10, 242 - y); L.put(k, 'wood2', S(4)); L.rim(k, -1, -1, .2, -.2); k = L.rect(a, y, b - a, 236 - y); L.put(k, 'roof', np.clip(.40 + .08 * streaks(L.m.shape, 53, 5, 30, 0) + .05 * n, 0, 1))   # green door
    for u in range(a, b, 8): L.add(L.rect(u, y, 1, 100) & k, -.18)
    for v in (138, 206): L.put(L.rect(a, v, 26, 3), 'near', S(3))
    L.put(L.ell(b - 6, 190, 2.2, 2.2), 'metal', S(6)); L.put(L.rect(a, 231, b - a, 5), 'void', S(0)); L.put(L.rect(a - 8, 236, b - a + 16, 4), 'wood2', S(4)); L.put(L.rect(a - 8, 236, b - a + 16, 1), 'wood2', S(5))   # gap under the door, step
    k = L.rect(165, 80, 182, 34); L.put(sh(k, 2, 2), 'void', S(1)); L.put(k, 'white', np.clip(.52 + .06 * n + .05 * g, 0, 1)); L.rim(k, 1, -1, .15, -.2); L.put(L.rect(167, 82, 178, 30) & ~L.rect(168, 83, 176, 28), 'near', S(3))   # the sign
    d = ImageDraw.Draw(Image.new('L', (4, 4)))
    for v, tx in ((81, 'COUNTY TELEPHONE'), (95, 'EXCHANGE')): L.text(round(256 - d.textlength(tx, fnt(16, font='PixelifySans.ttf')) / 2), v, tx, 'near', S(1), 16, font='PixelifySans.ttf')
    return L
def _ivy():
    L = Layer(); r = np.random.default_rng(9)
    for P, w in (([(BX0 + 4, 236), (BX0 + 14, 190), (BX0 + 2, 130), (BX0 + 24, 84), (150, 50)], 4), ([(BX1 - 6, 236), (BX1 - 20, 180), (BX1 - 4, 120), (BX1 - 34, 80), (340, 50)], 5), ([(222, 236), (230, 180), (224, 134), (190, 128)], 2), ([(294, 236), (292, 170), (294, 128), (330, 126)], 2)): L.put(L.line(crv(P, False), w), 'wood2', S(2))
    B = [(BX0 + 4, 60, 34, 16), (BX0 - 4, 96, 24, 30), (BX0 + 2, 140, 20, 34), (BX0 - 2, 190, 26, 34), (BX0 + 4, 226, 34, 16), (BX1, 50, 38, 20), (BX1 - 4, 92, 30, 36), (BX1 + 4, 146, 24, 36), (BX1 - 2, 196, 30, 36), (BX1 - 8, 228, 40, 14), (156, 80, 44, 9), (206, 78, 32, 7), (262, 77, 50, 7), (322, 78, 50, 8), (146, 44, 30, 9), (330, 40, 34, 9), (228, 128, 12, 5), (295, 130, 13, 6), (222, 176, 8, 26), (295, 186, 7, 30), (180, 128, 24, 4), (326, 128, 30, 5), (220, 224, 12, 14), (290, 226, 14, 14)]
    foliage(L, B, 'leaf', 19, (.5, -1), .32, .40, .62)
    for x in range(BX0 + 8, BX1 - 8, 9):   # runners hanging from the gutter
        n_ = int(r.integers(4, 26)) if not 158 < x < 352 else int(r.integers(2, 8))
        for i in range(0, n_, 3):
            v = .34 + .14 * r.random() - .004 * i; o = int(r.integers(-1, 2))
            for a, b in LEAF[r.integers(4)]: dab(L, x + a + o, 84 + i + b, 1, 1, 'leaf', v)
    L.m[L.rect(165, 82, 182, 34)] = 0   # never over the letters of the sign
    return L
def _yard():
    L = Layer(); g = streaks(L.m.shape, 54, 5, 22); n = blobs(L.m.shape, 55, 24, 2); L.put(L.yy > 233 + 1.5 * np.sin(L.xx / 23.), 'grass', np.clip(.36 + .07 * g + .07 * n + .001 * (L.yy - 233), 0, 1)); k = L.poly([(236, 238), (282, 238), (250, 300), (120, 300)]); L.put(k, 'wood2', np.clip(.40 + .07 * g + .06 * n, 0, 1))
    tufts(L, -20, 232, 239, 'grass', 3, 3, 9, .34); tufts(L, 280, 500, 239, 'grass', 4, 3, 10, .34); return L
def _yard_front(): L = Layer(); tufts(L, -20, 180, 270, 'near', 5, 8, 20, .30); tufts(L, 290, 500, 272, 'near', 6, 8, 22, .30); return L
WAY_IN = [(64, 257), (90, 262), (126, 253), (172, 256), (214, 246), (242, 241), (254, 236), (257, 232)]
def _cord_in(): L = Layer(); cable(L, WAY_IN, 2.4, 3, 6); return L
def _side_trees():
    L = Layer()
    for x, w, m, v in ((16, 26, 'fog3', .30), (66, 15, 'fog2', .36), (446, 24, 'fog3', .28), (418, 13, 'fog2', .34)): trunk(L, x, -PAD, 244, w, m, int(x), v, 1, 4); branch(L, x, 70 + x % 40, 40 if x < 200 else 140, 60, w // 5, m, int(x) + 1, v - .04, 3)
    return L
def _open():   # the door stands open: dark inside, the leaf swung inwards on the right, a little wet light on the sill
    L = Layer(); a, b, y = DOOR; L.put(L.rect(a, y, b - a, 236 - y), 'void', S(0)); k = L.poly([(b, y), (b - 11, y + 7), (b - 11, 229), (b, 236)]); L.put(k, 'roof', S(2)); L.rim(k, -1, 0, .2, 0); L.put(L.poly([(a, 236), (b, 236), (b - 11, 229), (a + 4, 229)]), 'wood2', S(2)); return L
def _lens_trunk(): L = Layer(); trunk(L, 240, -PAD, H + PAD, 58, 'near', 77, .20, 1, 6); return L
def c5_ivy(t, T, c):   # HUNT. He runs in from the left, pulls the door open and is gone. Far behind him somebody walks
    import pwoods, dialop as op; F = pwoods.P.fog; cam = round(20 - 40 * float(ease(t / (.75 * T)))); far = round(cam * .5); wall = .90 * (.9 + .10 * np.sin(t * .5)) + .5 * lamp(330, 30, 260); ta = .53 * T; op_ = t > ta + .08
    img = bloom(pwoods.woods_bg(t, 300 - far * 2, .9), 300, 26, 190, (120, 166, 190), .30, 6); img = over_(img, [(lay(_side_trees), far, 0, .9)]); q = t * 8 / 1.5   # one step of hers in 0.75 s
    img = F(img, t, .85, 120); img = over_(img, [(lay(_brick), cam, 0, wall), (lay(_ivy), cam, 0, wall + .12)] + [(lay(_open), cam, 0, .9)] * op_); img = F(img, t, .55, 150)
    go = max(0., t - ta - .10); X = -34 + (DOOR[0] + 2 + 34) * min(1., t / ta) + min(34, 150 * go); k = int(t * 15) % 8; inn = ramp(go, 0, .23); dk = ramp(go, .23, .50)   # his way along the ground; over the sill and in behind the open door; then the dark takes him
    up_ = round(max(-3 * ramp(t, ta - .25, ta), DOOR[2] + 1 - np.where(lay(_him_at, 120, k).m.any(1))[0][0] + PAD) * ramp(t, ta - .3, ta))   # his hat stays under the lintel
    img = over_(img, [(lay(_yard), cam, 0, .95), (lay(_cord_in), cam, 0, 1.5), (op.walk(q, 186, 1, 0, 1), round(-276 + 186 / 16 * q + cam), 5, .85)]); img = line_(img, [(a + cam, b - 1) for a, b in WAY_IN[:-1]], (98, 134, 158), (6, 10, 18))
    if dk < 1:
        me = over_(img, [(lay(_him_at, round(X), k), cam, up_, .95 * (1 - .45 * inn) * (1 - dk))]); door = np.True_ if not op_ else (XX < DOOR[1] - 11 + cam) & ((XX < DOOR[0] + cam) | (YY < 246 - 10 * inn)); img = np.where(np.broadcast_to(door, (H, W))[..., None], me, img)   # the leaf hides what is behind it
        x, y = X + 3 + cam, 243 - 363 + 286 + (1, 3, 0, -3)[k % 4] + up_; g = ramp(go, .05, .50)   # the cord flies out behind him and lies down on the way in
        A = np.array([(x, y), (x - 9, y + 16), (x - 30, y + 22 + 5 * np.sin(t * 17)), (x - 52, y + 46 + 6 * np.sin(t * 17 - 1)), (x - 80, 256)]); img = line_(img, [tuple(q) for q in A * (1 - g) + (np.array(WAY_IN[:2:-1]) + (cam, -1)) * g], (8, 12, 22), (74, 104, 128))
    img = over_(F(img, t + 30, .45, 170), [(lay(_yard_front), max(-24, min(24, round(cam * 1.8))), 0, .8)]); u = t / (.42 * T)
    return over_(img, [(lay(_lens_trunk), round(150 - 560 * u), 0, .8)]) if u < 1 else img   # a trunk tears past the lens
def _him_at(x, k): return lift(wren.phone_run(k), x - 118, 243 - 363)

# ---- c5_room: the moon walks over the board to the chair; then something passes outside, and one stripe after the other goes out
def c5_room(t, T, c):
    a, b, z = .34 * T, .60 * T, .80 * T; x = 414 + 51 * ramp(t, a, b) + 34 * ramp(t, z, z + .13 * T); st = tuple(1 - .94 * ramp(t, a + (b - a) * (.18 + .22 * i), a + (b - a) * (.34 + .22 * i)) * (1 - ramp(t, z + .035 * T * i, z + .035 * T * i + .06 * T)) for i in range(4))   # it stops at the near window and listens
    return room(t, .30 + .70 * ramp(t, .4, .30 * T), chair_=0, dx=drift(t, T, 6, -6), stripes=st, passer=x)

# ---- c5_tea: a cup nobody could have put there
CUP = (240, 128)   # middle of the rim
def _tea_bg():   # shelf, plugs and dead lamps behind the cup
    L = Layer(); g = streaks(L.m.shape, 61, 7, 30); n = blobs(L.m.shape, 62, 34, 3); f = blobs(L.m.shape, 63, 7, 2); L.put(L.m == 0, 'near', np.clip(.27 + .04 * n, 0, 1))
    for j in range(3):
        for i in range(12): cell(L, 2 + 44 * i, -6 + 44 * j, 5.4, 500 + i * 7 + j)
    k = L.yy >= 118; L.put(k, 'white', np.clip(.30 + .0011 * (L.yy - 118) + .035 * g + .05 * n, 0, 1)); L.put(L.rect(-PAD, 117, 600, 2), 'void', S(0)); j = k & (f > .55); L.add(j, .06); L.add(k & sh(j, 0, 2) & ~j, -.05)   # dust lies in flakes
    for i in range(13):   # plugs in their row
        x = -4 + 42 * i; q = L.rect(x - 4, 108, 9, 22); L.put(sh(q, -5, 3) & k, 'near', S(2)); L.put(q, 'near', S(1)); L.rim(q, 1, 0, .22, 0); q = L.rect(x - 2, 90, 5, 18); L.put(q, 'metal', S(4)); L.rim(q, 1, 0, .28, -.18); L.put(L.ell(x, 90, 2.4, 2.4), 'metal', S(5)); L.put(L.rect(x - 2, 97, 5, 1), 'near', S(1)); L.put(L.ell(x, 130, 8, 2.6) & ~L.rect(x - 4, 100, 9, 30), 'void', S(1))
    q = L.ell(CUP[0] - 6, 196, 112, 27) & k; L.put(q, 'wood2', np.clip(.30 + .05 * g, 0, 1)); L.add(q & ~sh(q, 0, -2), .14)   # clean wood round the saucer: it has not stood here long
    cable(L, [(-40, 226), (30, 212), (84, 220), (112, 204)], 6, 90); cable(L, [(520, 170), (440, 182), (400, 174), (372, 186), (350, 180), (348, 172), (356, 168)], 3, 91, 6); return L
def _cup():
    L = Layer(); x, y = CUP; e = L.ell(x, 192, 96, 20); L.put(sh(e, -10, 5) & ~e, 'void', S(1)); L.put(sh(e, 0, 3), 'white', S(2)); L.put(e, 'white', np.clip(.62 + .0022 * (L.xx - x) - .004 * (L.yy - 192), 0, 1)); L.rim(e, 1, -1, .1, -.12); q = L.ell(x, 191, 62, 11); L.add(q & ~sh(q, 0, -2), .16); L.add(q, -.12)   # saucer
    L.put(L.ell(x, 192, 90, 18) & ~L.ell(x, 192, 86, 16.8), 'glow', S(2)); k = L.line(crv([(x + 48, 142), (x + 76, 136), (x + 86, 150), (x + 74, 168), (x + 42, 176)], False), 9); L.put(grow(k), 'void', S(1)); L.put(k, 'white', S(5)); L.rim(k, 1, -1, .24, -.26)   # ear of the cup
    u = np.maximum(56 * np.sqrt(np.clip(1 - np.clip((L.yy - 128) / 68, 0, 1) ** 2.3, 0, 1)) + 1, 24); k = (L.yy >= 128) & (L.yy < 188) & (np.abs(L.xx - x) < u); k |= L.ell(x, 187, 25, 6); L.put(grow(k), 'void', S(1)); nx = (L.xx - x) / u
    L.put(k, 'white', np.clip(.52 + .30 * nx - .14 * nx ** 2 * (nx > .6) - .18 * np.clip((L.yy - 160) / 30, 0, 1) + .12 * np.exp(-((nx - .55) / .12) ** 2) - .10 * np.exp(-((nx + .55) / .3) ** 2), .1, .95)); L.add(k & (L.yy > 182), -.2)
    for i in range(-3, 4):   # painted sprigs round the cup, foreshortened to its sides
        a = i * .42 + .1; X = x + 53 * np.sin(a); f = max(.35, np.cos(a)); Y = 152 + 5 * np.cos(a)
        for du, dv, r_ in ((0, 0, 3), (-4, -3, 2), (4, -3, 2), (-4, 3, 2), (4, 3, 2)): L.put(L.ell(X + du * f, Y + dv, r_ * f + .3, r_) & k, 'jean', S(3 + (a > 0)))
        L.put(L.ell(X, Y, 1.2, 1.2) & k, 'glow', S(3)); L.put((L.line([(X + 6 * f, Y + 2), (X + 11 * f, Y + 6)], 1) | L.line([(X - 6 * f, Y - 2), (X - 11 * f, Y - 6)], 1)) & k, 'roof', S(4))
    k = L.ell(x, 128, 57, 12); L.put(grow(k) & (L.yy < 128), 'void', S(1)); L.put(k, 'white', S(6)); L.put(k & ~L.ell(x, 128.8, 55, 11), 'glow', S(3)); q = L.ell(x, 129, 53, 10); L.put(q, 'white', np.clip(.46 - .003 * (L.xx - x), 0, 1)); q = L.ell(x, 132, 48, 7.4) & q; L.put(q, 'wood', np.clip(.52 + .0022 * (L.xx - x), 0, 1)); L.put(q & ~sh(q, 0, 1), 'wood', S(2)); return L
def c5_tea(t, T, c):
    dx = drift(t, T, -5, 5); b = _slant() * .9; li = .50 + .34 * b + .5 * lamp(330, 90, 190); img = night(compose([(lay(_tea_bg), dx, 0, li - .08), (lay(_cup), round(dx * 1.4), 0, li + .28)]), .85); x, y = CUP; x += round(dx * 1.4)
    for i in range(3):   # the tea is still moving
        r_ = (t * .22 + i / 3) % 1; e = ((XX - x) / (46 * r_ + 1)) ** 2 + ((YY - y - 4) / (6.6 * r_ + .5)) ** 2; k = (np.abs(e - 1) < .16 / (r_ + .25)) & (e < 1.3) & (BAYER < .75 * (1 - r_)); img[k] = np.minimum(255, img[k] * .7 + np.array((74, 62, 52)))
    hot = min(c.off(33) + .55, T - 1.5); k = ramp(t, hot - 1.5, hot - .25) * .86 + .14 * ramp(t, hot - .25, hot); back = ramp(t, hot + .10, hot + .26) - .35 * ramp(t, hot + .5, hot + 1.5); sh_ = round(np.sin(t * 38) * max(0, 1 - abs(t - hot - .4) / .3))   # his finger comes, touches, and is back at once
    img = steam(shine(img, b, .10), x + 2, y + 3, t, 138, 30, .62, (214, 230, 230)); img = steam(img, x - 14, y + 3, t * .8 + 5, 96, 18, .40, (190, 214, 220)); return motes(over_(img, [(lay(_point), round(90 + 150 * (1 - k) + 34 * back) + round(dx * 1.4), round(14 + 34 * (1 - k) - 20 * back) + sh_, li + .12)]) if k > 0 else img, t, .2 + .7 * b, 70, 12)
def _point(): return wren.hand_point()

# ---- c5_rule: the two halves
def _frame():
    L = Layer(); g = streaks(L.m.shape, 71, 6, 30); gv = streaks(L.m.shape, 72, 6, 30, 0); n = blobs(L.m.shape, 73, 40, 3); n2 = blobs(L.m.shape, 74, 16, 2); L.put(L.m == 0, 'metal', np.clip(.31 + .06 * n + .03 * gv, 0, 1)); j = n2 > .72; L.put(j, 'wood2', np.clip(.33 + .05 * g, 0, 1)); L.add(sh(j, 1, 1) & ~j, .14); L.add(j & ~sh(j, 1, 1), -.16)   # plaster coming off the lath
    x, y, w, h = CARD; h2 = h + 48; o = L.rect(x - 26, y - 24, w + 52, h2 + 50); L.put(sh(o, -5, 6), 'void', S(1)); L.put(o, 'wood', np.clip(.46 + .06 * g, 0, 1)); L.put(o & ((L.xx < x - 12) | (L.xx > x + w + 11)), 'wood', np.clip(.42 + .06 * gv, 0, 1)); L.rim(o, 1, -1, .24, -.24); i = L.rect(x - 12, y - 10, w + 24, h2 + 22); L.put(grow(i) & ~i, 'glow', S(1)); L.put(i, 'wood2', np.clip(.33 + .04 * g + .04 * n, 0, 1)); L.add(i & ((L.yy < y - 6) | (L.xx > x + w + 7)), -.16)
    for a in (-1, 1):
        for v0, v1 in ((y - 23, y - 11), (y + h2 + 25, y + h2 + 12)): L.put(L.line([(x + w / 2 + a * (w / 2 + 25), v0), (x + w / 2 + a * (w / 2 + 12), v1)], 1), 'wood', S(1))
    L.put(L.rect(x - 26, y - 25, w + 52, 2) & (g > -.6), 'white', S(4)); L.put(L.line([(x + w / 2 - 40, y - 25), (x + w / 2, -30), (x + w / 2 + 40, y - 25)], 1), 'near', S(1))   # dust, picture wire
    for a in range(-1, 2): cable(L, [(430 + 12 * a, -30), (424 + 15 * a, 60), (436 + 11 * a, 140), (420 + 17 * a, 210), (430 + 14 * a, 300)], 4 - abs(a), 95 + a)
    for a, b in ((x - 12, y - 10), (x + w + 11, y - 10)):   # cobwebs
        d = 1 if a < 240 else -1; pt = [(a + d * 30 * np.cos(q), b + 24 * np.sin(q)) for q in (.08, .5, .95, 1.4)]
        for p in pt: L.put(L.line([(a, b), p]), 'white', S(2))
        for f in (.4, .7, .95): L.put(L.line([(a + (p[0] - a) * f, b + (p[1] - b) * f) for p in pt]), 'white', S(2))
    return L
def _hold(which): return wren.hand_strip(which)
def c5_rule(t, T, c):   # his hand brings the strip from the box: beside the card, a first try too far to the left, and on "somebody's" it goes home
    a, b, z = c.word(34, 11), c.word(34, 13), c.word(34, 14) + .1; dx, dy = drift(t, T, -3, 3), drift(t, T, 4, -4) - 4; b_ = _slant(); m = ramp(t, a - .4, z); K = ((.7, 90, 190), (2.0, 34, 66), (2.6, 30, 60), (3.5, -20, 34), (a - 1.5, -17, 31), (a - .5, 6, 22), (a, 5, 20), (b, 1, 5), (b + .16, 0, 0))   # (time, x, y) of the strip
    j = next((i for i, q in enumerate(K) if t < q[0]), len(K)); q = K[0][1:] if j == 0 else K[-1][1:] if j == len(K) else [K[j - 1][i] + (K[j][i] - K[j - 1][i]) * ramp(t, K[j - 1][0], K[j][0]) for i in (1, 2)]; X, Y = round(q[0]) + dx, round(q[1] + .8 * np.sin(t * 1.9) * (t < b)) + dy
    li = .60 + .20 * b_ + .45 * lamp(250, 90, 210) * (1 + .35 * m) + .03 * np.sin(t * .8); P = [(lay(_frame), dx, dy, li - .10 - .10 * m), (RULES, dx, dy, li)]
    if t > .7: P += [(lay(_hold, 'under'), X + 17, Y, li + .08), (lay(_card, 'low'), X, Y, li + .04), (lay(_hold, 'over'), X + 17, Y, li + .08)]
    img = night(compose(P), .8 - .35 * m); f = max(0, 1 - abs(t - b - .3) / .55)
    if f > 0: img[(np.abs(YY - CARD[1] - CARD[3] - dy - tear(np.clip((XX - CARD[0] - dx) / CARD[2], 0, 1))) < 1.6) & (XX >= CARD[0] + dx) & (XX < CARD[0] + CARD[2] - 34 + dx) & (BAYER < f)] = (255, 236, 180)   # the edges meet
    return motes(shine(img, b_, .12), t, .2 + .6 * b_, 60, 15)

# ---- c5_log: thirteen minutes past three, on every row
LOGX, LOGY, LOGS, LASTROW = 52, 66, 21, 5
def _hand(rows, seed, xh):   # her small tidy writing: [(x, y, text)] -> how much ink on every pixel
    import reading as R_; R_.CAP.update(R=[[(.15, 2), (.1, 0)], [(.05, 1.95), (.7, 2), (.9, 1.5), (.5, 1.05), (.2, 1.), (.6, .6), (1., 0), (1.2, .15)]], B=[[(.15, 2), (.1, 0)], [(.05, 1.95), (.7, 2), (.8, 1.5), (.3, 1.1), (.9, .9), (.9, .2), (.4, 0), (.08, .05)]], C=[[(1.05, 1.65), (.7, 2), (.2, 1.5), (.1, .6), (.5, 0), (1.1, .35)]]); R_.MARK[':'] = [[(.2, .1), (.28, .18)], [(.25, .9), (.33, .98)]]
    r = np.random.default_rng(seed); return R_.pencil(Layer().m.shape, [[(x + (a + .22 * b) * xh, y - b * xh) for a, b in q] for x, y, tx in rows for q in R_.words(tx, r, .12)[0]], 1.05)
def _row(i, seed=0): return _hand([(LOGX + a, LOGY + LOGS * i, q) for a, q in zip((0, 9, 14, 22, 32), '3:13.')] + [(LOGX + 54, LOGY + LOGS * i, 'River Road box. Caller waiting.')], 10 + i + seed, 8.2)
def _book(kind):   # 'old' and 'old2' = earlier pages, 'last' = the one she is still writing, 'torn' = what is left of the next one, on top of a clean page, 'back' = the back of a leaf
    L = Layer(); g = streaks(L.m.shape, 81, 6, 30); n = blobs(L.m.shape, 82, 46, 3); f = blobs(L.m.shape, 83, 12, 2); L.put(L.m == 0, 'white', np.clip(.26 + .04 * g + .05 * n, 0, 1)); k = L.poly([(16, 6), (470, 6), (476, 300), (10, 300)]); L.put(sh(k, -6, 4), 'void', S(1)); L.put(k, 'wood', np.clip(.40 + .05 * g, 0, 1)); L.rim(k, 1, -1, .2, -.2)   # desk, cloth cover
    for i in range(4, 0, -1): L.put(L.poly([(26 - i, 12), (456 + i * 2, 12), (460 + i * 2, 300), (22 - i, 300)]), 'paper', .56 if i % 2 else .38)
    k = L.poly([(26, 12), (456, 12), (460, 300), (22, 300)]); ed = np.minimum(np.minimum(L.xx - 24, 458 - L.xx), L.yy - 12); L.put(k, 'paper', np.clip(.80 + .035 * n - .16 * np.clip(1 - ed / (12 + 6 * f), 0, 1) - .10 * np.exp(-(L.xx - 24) / 14), 0, 1)); j = k & (blobs(L.m.shape, 84, 60, 2) < -.55); j &= kind not in ('torn', 'back'); L.add(j, -.05); L.add(j & ~sh(j, 1, 1), -.06); L.add(k, -.07 * (kind == 'torn'))
    for i in range(-1, 11): L.add(k & (L.yy == LOGY + 4 + LOGS * i), -.13)
    for x in (46, 98): L.put(k & (L.xx == x) & (L.yy > 44), 'red', S(5))
    L.put(k & (L.yy == LOGY - LOGS + 3), 'red', S(5))
    if kind == 'back': return L
    if kind != 'torn': c = _hand([(150, 35, 'Night desk: Edith Crane')], 3, 7.4); L.put(k & (c > .42), 'jean', S(2)); L.put(k & (c > .72), 'jean', S(1))
    for i in range(dict(old=7, old2=7, last=LASTROW).get(kind, 0)): c = _row(i, dict(old=40, old2=70).get(kind, 0)); v = kind == 'last' and i > 1; L.add(k & (c > .2), -.14); L.put(k & (c > .42), 'plum', S(4 - v)); L.put(k & (c > .78), 'plum', S(3 - v))   # every row the same; the older ones are paler
    if kind == 'torn':
        e = 238 + 9 * np.sin(L.yy * .043 + 1) + 6 * np.sin(L.yy * .13) + 3.4 * np.sin(L.yy * .41 + 2) + 2 * np.sign(np.sin(L.yy * .9)) + 3 * f - 26 * np.clip((L.yy - 150) / 90, 0, 1) - 20 * np.clip((60 - L.yy) / 40, 0, 1); q = k & (L.xx < np.round(e)); L.put(k & (L.xx < np.round(e) + 7) & ~q & ((L.xx - e) / 7 < np.tile(BAYER[:4, :4], (L.m.shape[0] // 4 + 1, L.m.shape[1] // 4 + 1))[:L.m.shape[0], :L.m.shape[1]] * 1.6), 'paper', S(3))
        L.put(q, 'paper', np.clip(.84 + .04 * n - .20 * np.exp(-(L.xx - 24) / 12), 0, 1)); w = q & (L.xx > np.round(e) - 3.5 - 1.5 * f); L.put(w, 'white', S(7)); L.add(w & (f < 0), -.09); [L.add(q & ~w & (L.yy == LOGY + 4 + LOGS * i), -.15) for i in range(-1, 11)]; L.put(q & (L.xx == 46), 'red', S(5))   # white fibres along the tear
        c = _hand([(140, LOGY + LOGS * 2, 'Gone')], 5, 21); L.add(q & (c > .2), -.10); L.put(q & (c > .40), 'near', S(4)); L.put(q & (c > .70), 'near', S(2)); z = _hand([(224, LOGY + LOGS * 2, 't')], 6, 21); L.put(q & (z > .4), 'near', S(3))   # pencil, not her pen; the next word is torn through
    return L
def _wet(): L = Layer(); c = _row(LASTROW); L.put(c > .22, 'jean', S(1)); L.put(c > .6, 'void', S(1)); return L   # the last row: thick, dark, standing on the paper
def _smear():   # the last row after his finger went over the end of it
    a = _row(LASTROW) > .3; L = Layer(); m = np.zeros(a.shape, bool); r_ = np.random.default_rng(2).random(a.shape)
    for j in range(1, 16): m |= sh(a, -j, j // 6) & (r_ > .18 + .045 * j)
    L.put(m & (L.xx > SMEAR[0]) & (L.xx < SMEAR[1]), 'jean', S(2)); return L
SMEAR = (236, 318)
def _inky():   # the same finger with ink on its tip
    L = lay(_point).copy(); k = L.ell(204, 115, 8, 6.5) & (L.m == MATS['skin']); L.put(k, 'jean', np.clip(L.s - .42, S(0), S(2))); L.put(k & L.ell(202, 112, 1.8, 1.2), 'jean', S(6)); return L
def _turned(A, B, back, k):   # leaf A turns over to the left and shows B under it; k 0..1. back = picture of its other side. -> picture, x of the free edge
    if k <= 0: return A, 458
    e = 458 - 868 * k; s_ = (YY - 200) * .16 * np.sin(np.pi * min(1, k * 1.15)); f = (458 + e) / 2 + s_; E = e + 2 * s_; g = B.astype(np.float32); d = XX - f; g *= (1 - .45 * np.clip(1 - d / 26, 0, 1) * (d > 0) * (1 - k))[..., None]   # its shadow runs ahead of it
    a = A.astype(np.float32) * (1 - .4 * np.clip(1 - (E - XX) / 16, 0, 1))[..., None]; g = np.where((XX < E)[..., None], a, g); u = np.clip((XX - E) / np.maximum(f - E, 1), 0, 1); q = (XX >= np.maximum(E, 20)) & (XX < f) & (YY > 11)
    g[q] = (back * (.62 + .34 * u - .50 * np.clip((u - .86) / .14, 0, 1))[..., None])[q]; g[q & (XX < E + 1)] = (224, 206, 158); g[q & (XX >= f - 1.2)] = (30, 26, 30); return g.clip(0, 255).astype(np.uint8), float(E[134, 0])
def c5_log(t, T, c):   # he leafs on: the same line, page after page, up to the wet one; he wipes it; then the leaf after that
    dx, dy = drift(t, T, 2, -2), drift(t, T, 3, -3); on = c.on(104); gone = c.word(104, 3); D = (.3, 1.1, gone - 1.2); n_ = sum(t >= a for a in D); seq = ('old', 'old2', 'last', 'torn'); y0 = LOGY + LOGS * LASTROW + dy; w0, w1 = 2.25, 3.05   # he wipes from w0 to w1
    foc = np.maximum(np.clip(1 - np.abs(YY - y0 + 5 + (XX - 240) * .10) / 34, 0, 1) * ramp(t, 1.6, 2.3) * (1 - ramp(t, D[2] - .2, D[2] + .3)), 1.1 * lamp(178, 100, 130) * ramp(t, D[2] + .4, D[2] + 1.6)); li = .68 + .14 * lamp(240, 90, 300) + .24 * foc; W_ = ramp(t, w0, w1); tip = SMEAR[1] - (SMEAR[1] - SMEAR[0]) * W_
    def page(kind):
        img = night(compose([(lay(_book, kind), dx, dy, li)] + [(lay(_wet), dx, dy, 1)] * (kind == 'last')), .42)
        if kind != 'last': return img
        s_ = slice(PAD - dy, PAD - dy + H), slice(PAD - dx, PAD - dx + W); m = lay(_wet).m[s_] > 0; g = lay(_gloss)[s_]; halo = grow(grow(m)) & ~m; img[halo] = (img[halo] * .72).astype(np.uint8); edge = m & ~sh(m, -1, 1); img[edge & (g > -.1)] = (104, 156, 210)   # damp paper, light on the upper edge of the strokes
        sw = ((t - D[1]) * 260) % 460 - 40; img[edge & (np.exp(-((XX + (YY - y0) * .8 - sw) / 34) ** 2) + .25 * (g > 0) > .55)] = (236, 248, 250)   # a gleam walks along the wet ink
        if t > w0: q = (lay(_smear).m[s_] > 0) & (XX > tip + dx); img[q] = (img[q] * .3 + np.array((20, 32, 62)) * .7).astype(np.uint8)
        return img
    j = max(0, n_ - 1); k = 0 if n_ == 0 else ramp(t, D[j], D[j] + (.65, .65, 1.35)[j]); A = page(seq[j if k < 1 else j + 1] if n_ else 'old'); E = 458
    if 0 < k < 1: A, E = _turned(A, page(seq[j + 1]), page('back'), k)
    img = shine(A, foc, .10, (190, 214, 220)); P = []
    if t < w0 - .55 or t > D[2] - .45:   # the hand that turns: takes the edge, goes with it to the middle, lets go
        if 0 < k < 1 and E > 150: h = 1 if E > 330 else 2 if E > 210 else 3; X = E - 10 - wren.PAGE[h][3][0]; P = [(lay(_paging, h), round(X), 10, .95)]
        else:
            nx = next((a for a in D if a > t), None); a = 1 - ramp(t, nx - .42, nx) if nx else 1; b = ramp(t, D[j] + .4, D[j] + .8) if n_ else 1; o = min(a, 1) if t < D[0] else a if nx and t > nx - .42 else b
            if n_ and k >= 1 or n_ == 0 or E <= 150: P = [(lay(_paging, 0 if o > .5 else 1), round(165 + (120 if n_ < 2 else 230) * o), round(10 + 50 * o), .95)]
    else:   # one finger along the last row, up into the light with ink on it
        a, u = ramp(t, w0 - .5, w0), ramp(t, w1, w1 + .35); o = ramp(t, D[2] - .7, D[2] - .45); P = [(lay(_inky) if t > w0 + .25 else lay(_point), round(tip - 201 + 170 * (1 - a) + 34 * u + 200 * o), round(y0 - 3 - 114 + 40 * (1 - a) - 44 * u + 60 * o), .95 + .10 * u)]
    if t > gone + 1.: a = ramp(t, gone + 1., gone + 1.8); P = [(lay(_inky), round(61 + 220 * (1 - a) + dx), round(42 + 40 * (1 - a) + 1.4 * np.sin(t * 2.1)), .98)]   # his finger stops where the paper stops, clear of the word
    if P: img = over_(_cast(img, P[0]), P)
    return motes(img, t, None, 40, 18)
def _paging(k): return wren.hand_page(k)
def _cast(img, p):   # soft shadow of the hand on the paper under it
    k = sh(p[0].m, p[1] - 6, p[2] + 9)[PAD:PAD + H, PAD:PAD + W] > 0; img = img.copy(); img[k] = (img[k] * .62).astype(np.uint8); return img

# ---- c5_lamp, c9_lamp: RIVER ROAD BOX
def _wall_close():
    import reading as R_; L = Layer(); g = streaks(L.m.shape, 91, 8, 36); n = blobs(L.m.shape, 92, 44, 3); L.put(L.m == 0, 'wood2', np.clip(.31 + .05 * g + .05 * n, 0, 1)); r = np.random.default_rng(5)
    for j in range(-1, 3):
        for i in range(-1, 6):
            x, y = 44 + 98 * i, 88 + 92 * j; cell(L, x, y, 7, 900 + i * 9 + j); yl = y + 38; q = L.rect(x - 44, yl - 2, 88, 15); L.put(sh(q, 1, 2), 'void', S(1)); L.put(q, 'metal', S(3)); L.rim(q, 1, -1, .2, -.15); q = L.rect(x - 42, yl, 84, 11); L.put(q, 'paper', np.clip(.50 + .05 * r.normal() + .05 * n + .04 * g, 0, 1)); L.add(L.rect(x - 42, yl, 84, 1), -.14)
            if (i, j) == (2, 0): L.add(q, .16); o = Layer(); o.text(round(x - ImageDraw.Draw(Image.new('L', (4, 4))).textlength('RIVER ROAD BOX', fnt(8)) / 2), yl, 'RIVER ROAD BOX', 'void', S(0)); L.put(o.m > 0, 'void', S(0))
            else: L.put(q & (R_.pencil(L.m.shape, [[(x - 36 + (a + .2 * b) * 4.2, yl + 9 - b * 4.2) for a, b in s_] for s_ in R_.words(' '.join(r.choice(R_.FAKE) for _ in range(int(r.integers(1, 3)))), r, .3, .7)[0]], 1.) > .4), 'paper', S(3))   # names nobody can read any more
            for a in (-43, 42): dab(L, x + a, yl + 5, 1, 1, 'void', S(0))
            L.put(L.rect(x - 9, y - 10, 18, 1) & (g > -.2), 'white', S(3))
    for i, (P, w_) in enumerate((([(-30, 176), (40, 156), (110, 176), (142, 210)], 7), ([(520, 226), (430, 262), (380, 212), (352, 146), (338, 118)], 6), ([(520, 30), (452, 60), (420, 40), (392, 12), (380, -30)], 8), ([(-30, 20), (30, 52), (62, 30), (60, -30)], 5))): cable(L, P, w_, 110 + i, 6)
    for x, y in ((142, 210), (338, 118)): q = L.ell(x, y, 7, 7); L.put(grow(q), 'void', S(0)); L.put(q, 'near', S(2)); L.rim(q, 1, -1, .3, -.1)
    return L
def _beads_close():   # the rest of the board, dimmer than hers
    L = Layer()
    for j in range(-1, 3):
        for i in range(-1, 6):
            x, y = 44 + 98 * i, 88 + 92 * j
            if (i, j) != (2, 0): L.put(L.ell(x, y, 5.6, 5.6), 'glow', S(2)); L.put(L.ell(x, y, 3.8, 3.8), 'glow', S(4)); L.put(L.ell(x + .5, y - .5, 1.8, 1.8), 'glow', S(6))
    return L
def _lampshot(t, on, dx, dy, feel):
    x, y = 240 + dx, 88 + dy; br = on * (.90 + .10 * np.sin(t * 1.6)); wm = lamp(x, y, 170, br); img = compose([(lay(_wall_close), dx, dy, .40 + .10 * _slant() + .75 * wm + .5 * lamp(x, y, 60, br)), (lay(_beads_close), dx, dy, .62)]); q = np.clip(wm * 2.2, 0, 1)[..., None]; img = (night(img) * (1 - q) + img * q).astype(np.uint8)
    img = bloom(bloom(img, x, y, 150, (226, 116, 32), .26 * br, 7), x, y, 44, (255, 164, 62), .42 * br, 5); d = np.hypot(XX - x, YY - y)   # then the glass bead itself
    for r_, col in ((6.6, (206, 96, 24)), (5.6, (246, 160, 52)), (4.2, (255, 204, 100)), (2.4, (255, 240, 190))): k = d < r_; img[k] = (img[k] * (1 - br) + np.array(col) * br).astype(np.uint8)
    img[y - 4:y - 2, x + 2:x + 4] = (255, 252, 236); return feeler(img, (386 + dx, 272), [(-18, -28), (-34, -66), (-26, -108), (-50, -136), (-78, -150), (-102, -161)], feel, t, 3)
def c5_lamp(t, T, c): dx, dy = drift(t, T, 5, -5), drift(t, T, 3, -2); return motes(_lampshot(t, .8 + .2 * ramp(t, 0, 1.5), dx, dy, .15 + .55 * ramp(t, T * .35, T)), t, .22 + .5 * lamp(240 + dx, 88 + dy, 150), 60, 21, (230, 186, 126))
def c9_lamp(t, T, c): return motes(_lampshot(t + 5, 1., drift(t, T, -2, -6), drift(t, T, 0, 3), .92), t + 9, .22 + .5 * lamp(240, 88, 150), 60, 22, (230, 186, 126))

# ---- c5_chair: only her voice, and the chair
def c5_chair(t, T, c):   # nobody in it, and one cable after the other wakes up
    dx = drift(t, T, -4, 4); a, b = c.on(38), c.off(38); v = ramp(t, a - .2, a + .5) * (1 - .6 * ramp(t, b, b + .8)); q = round(dx * 1.5)   # the strong lamp warms while she speaks
    ch = chair_back(0, 2); base = near_board(t, dx, .76 + .3 * v, .75, [(ch, q, 0, 1.3)], .9)
    img = feeler(base, (196 + q, 120), [(-36, 4), (-54, -14), (-60, -44), (-82, -60), (-108, -52), (-118, -32), (-106, -20)], ramp(t, a + .6, T * 1.02), t + 2, 6)   # comes out from behind the chair and feels its way along the lamps
    img = np.where((ch.m[PAD:PAD + H, PAD - q:PAD - q + W] > 0)[..., None], base, img); return feeler(img, (307 + q, 116), [(14, -16), (30, -20), (42, -34), (56, -38), (66, -50)], .2 + .75 * ramp(t, T * .2, T), t, 2)

# ---- c7_dust: from under the desk. The hem, the shoe and the bare foot walk on, to the chair
def _soles(): return wren.sneakers_low()
def _hem(q): import dialop as op; return op.hem_shoes(q / 8)
def c7_dust(t, T, c):
    a = .25; k = 12 * np.clip((t - a) / (T - a - .5), 0, 1); k = round(8 * (k + .55 * np.sin(k * np.pi / 2) / (np.pi / 2) * -1)) / 8   # three steps of hers, each foot stands before the next one goes; then she waits at the chair
    x = -196 + 20.8 * k; m = np.zeros((H, W), bool); q = lay(_trail)
    for n, kind, mask in q:
        if k >= n: m |= mask
    return low(t, 0, 1., .8, [(lay(_hem, round(k * 8) % 64), round(x), 4, .92)], [(lay(_soles), -round(7 * ramp(t, .5, .9)), 0, .80)], wet=m)
def _trail(): return [(n * 4, 'bare' if n % 2 == 0 else 'shoe', foot(-196 + 240 + 47 + 20.8 * 4 * n, 204 if n % 2 == 0 else 198, 'bare' if n % 2 == 0 else 'shoe', .9, 0, .5)) for n in range(-2, 4)]   # (from which k on, whose, where)

# ---- c9_cord: along the floor, up the back of the chair, and in
CC = (300, 166, .67); CORD = [(-30, 262), (40, 236), (104, 246), (150, 232), (196, 243), (236, 236), (262, 222)]
def _hall():   # floor and board for somebody who looks down
    L = Layer(); g = streaks(L.m.shape, 121, 6, 30); n = blobs(L.m.shape, 122, 36, 3); L.put(L.m == 0, 'near', np.clip(.30 + .05 * n, 0, 1))
    for j in range(-2, 7):
        for i in range(39): cell(L, -14 + 13 * i, 19 * j, 1.9, abs(i * 13 + j))
    for x in (84, 227, 370): k = L.rect(x - 4, -PAD, 9, 160); L.put(k, 'wood2', np.clip(.32 + .05 * g, 0, 1)); L.rim(k, 1, 0, .16, -.16)
    k = L.rect(-PAD, 130, 528, 22); L.put(k, 'white', np.clip(.26 + .004 * (L.yy - 130) + .04 * g, 0, 1)); L.put(L.rect(-PAD, 129, 528, 1), 'void', S(0)); k = L.rect(-PAD, 151, 528, 5); L.put(k, 'wood2', S(4)); L.rim(k, 0, -1, .16, -.24); k = L.rect(-PAD, 156, 528, 36); L.put(k, 'wood2', np.clip(.21 + .04 * g, 0, 1))
    for i in range(7): q = L.rect(-10 + 76 * i, 162, 64, 23); L.add(q, -.07); L.rim(q, 1, 1, .16, -.06)
    k = L.yy >= 192; d = np.maximum(1, L.yy - 100); u = (L.xx - 240) / d * 4.6; pl = np.floor(u).astype(int); L.put(k, 'wood2', np.clip(.36 + .035 * ((pl * 7919) % 5 - 2) + .05 * g + .06 * n + .0012 * (L.yy - 192), 0, 1)); L.add(k & (u - pl < 4.6 / d), -.16); L.put(L.rect(-PAD, 191, 528, 2), 'void', S(0))
    for i in range(34): x = -6 + 15 * i; dab(L, x, 131, 3, 7, 'near', S(1)); dab(L, x, 126, 3, 5, 'metal', S(4)); dab(L, x + 2, 126, 1, 5, 'metal', S(6))
    for i, P in enumerate(([(320, 206), (380, 232), (440, 220), (520, 240)], [(330, 214), (372, 250), (430, 248), (520, 280)], [(284, 206), (200, 214), (110, 206), (-30, 220)], [(290, 60), (220, 20), (120, 36), (-30, 10)], [(330, 40), (400, 16), (520, 40)], [(346, 90), (420, 110), (520, 84)])): cable(L, P, (4, 3, 3, 3, 4, 3)[i], 130 + i)
    return L
def _cord9(): L = Layer(); k = L.line([(x, y + 3) for x, y in crv(CORD, False, 14)], 3); L.put(k, 'void', S(1)); cable(L, CORD, 3, 140, 7); return L
def _beads9():
    L = Layer()
    for j in range(-2, 7):
        for i in range(39): x, y = -14 + 13 * i, 19 * j; L.put(L.ell(x, y, 2.4, 2.4), 'glow', S(2)); L.put(L.ell(x, y, 1.4, 1.4), 'glow', S(5))
    k = np.zeros(L.m.shape, bool)
    for x in (84, 227, 370): k |= L.rect(x - 4, -PAD, 9, 160)
    L.m[k] = 0; return L
def _prints9(): return [foot(x, y, ('shoe', 'bare')[i % 2], .66, a, .62) for i, (x, y, a) in enumerate(((10, 217, -2), (62, 226, 2), (114, 217, 2), (166, 224, 3), (218, 216, 8)))]   # from the door to the chair
def _climb():   # the same cord on the chair: up its back and into the split leather
    q = lambda a, b: on_shell(a, b, 1, CC[2], CC[0], CC[1], 4); L = Layer(); P = [CORD[-1], q(-30, -60), q(-10, -26), q(-16, 20), q(2, 52), q(-4, 86), q(12, 112), q(16, 124)]; cable(L, P, 4, 141, 7); return L, [tuple(p) for p in crv(P, False, 14)]
def _chair9(): return _chair(1, 3, CC[2], *CC[:2])
def _head9():   # her head over the back, where c8_sits has it: 250 over the seat, 33 wide
    import acts_b as ab; L = Layer(); x, y = spot(1, 0, 250, -20, CC[2], *CC[:2]); ab._headback(L, round(x), round(CC[1] - 250 * CC[2]), 33 * CC[2]); return L
def c9_cord(t, T, c):
    dy = drift(t, T, 12, 24); b = _slant(); L, up_ = lay(_climb); way = crv(CORD, False, 14)[:-1] + up_; x, y = way[int(ramp(t, .1, T * .66) * (len(way) - 1))]; y += dy; eye = lamp(x, y, 92, 1.1 * (1 - .3 * ramp(t, T * .7, T)))   # our look goes along it as a soft light
    li = .58 + .22 * b + .5 * eye; hall = compose([(lay(_hall), 0, dy, li + .04), (lay(_beads9), 0, dy, .55)])
    for i, m in enumerate(lay(_prints9)): hall = wet_(hall, sh(m, 0, dy), t, .4 + 1.2 * ramp(x, 52 * i - 20, 52 * i + 30))   # wet, one shoe, one bare foot; the light finds them one by one
    img = shine(night(over_(hall, [(lay(_head9), 0, dy, li + .30), (lay(_chair9), 0, dy, li + .34), (lay(_cord9), 0, dy, li + .5), (L, 0, dy, li + .5)]), .7), b, .13); img = warm(img, .38 * np.clip(1.2 - YY / 190, .2, 1)); k = np.hypot(XX - x, YY - y)
    s_ = slice(PAD - dy, PAD - dy + H), slice(PAD, PAD + W); cord = (lay(_cord9).m[s_] == MATS['fog3']) | (L.m[s_] == MATS['fog3']); img[cord & (k < 26)] = (168, 206, 220)
    img = amber(img, 401, 37 + dy, .92 + .08 * np.sin(t * 1.7), 1.3)   # the one living lamp, to the right of the chair as in near_board()
    im = Image.fromarray(img); d = ImageDraw.Draw(im); j = int(ramp(t, .1, T * .66) * (len(way) - 1)); p = [(round(a) + 1, round(e) - 1 + dy) for a, e in way[:j + 1]]
    if j > 1: d.line(p, fill=(96, 136, 160), width=1); d.line(p[-9:], fill=(236, 248, 250), width=2)   # what we have followed stays lit
    img = np.array(im)
    for j, (q0, st) in enumerate((((16, 140), [(8, -14), (20, -26), (18, -44), (34, -58), (52, -54)]), ((40, 70), [(16, -8), (28, -24), (46, -28), (58, -46), (78, -48)]), ((-36, 96), [(-14, -10), (-26, -30), (-46, -34), (-56, -56), (-80, -60)]))):   # and then they move: they grow
        p = on_shell(*q0, 1, CC[2], CC[0], CC[1], 4); img = feeler(img, (p[0], p[1] + dy), st, .12 + .88 * ramp(t, T * (.42 + .08 * j), T * (1.02 + .06 * j)), t + j, 3)
    return motes(img, t, .2 + .6 * b + .3 * eye, 60, 25)

if __name__ == '__main__':   # python3 exch_now.py base | <shot> ...: strips of 8 and the time of a frame
    import film, time; O = '/tmp/claude-0/s/391580751063/scratchpad/op/exch_now/'; os.makedirs(O, exist_ok=True)
    for n in sys.argv[1:]:
        if n == 'base': Image.fromarray(np.vstack([np.hstack([room(0.), room(3., .3, chair_=None)])] + [np.hstack([near_board(1., parts=[(chair_back(q), 0, 0, 1)]) for q in p]) for p in ((0, 1), (2, 3))])).save(O + 'base.png'); continue
        _, _, a, b = next(x for x in film.cut if x[0] == n); N = b - a; at = [round((N - 1) * i / 7) for i in range(8)]; f = lambda i: film.mark(globals()[n](i / FPS, N / FPS, film.Ctx(a / FPS))); t0 = time.time(); fr = [f(i) for i in at]; t1 = time.time(); [f(i) for i in at]; t2 = time.time()
        Image.fromarray(np.vstack([np.hstack([fr[0], fr[2]]), np.hstack([fr[5], fr[7]])])).save(O + n + '.png'); print(n, 'build', round(t1 - t0, 1), 's, frame', round((t2 - t1) / 8 * 1000), 'ms', flush=True)
