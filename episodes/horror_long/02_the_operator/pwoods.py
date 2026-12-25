# The woods and the road of The Operator. For everybody: road(), woods_bg(), woods_parts(), over(). Then every shot of module 'pwoods'.
# Coordinates: feet and road line y 236 (FEET). The woods are endless strips: the camera position (cam, in pixels) may be any number, bigger = further right (away from the box).
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); L_ = os.path.dirname(D); sys.path[:0] = [p for p in (D, L_) if p not in sys.path]; sys.path.append(f'{L_}/01_the_passenger')
_keep = sys.path[:]; import stop as P; sys.path[:] = _keep   # stop.py puts its own folder first: film.py and sound.py exist in both
from functools import lru_cache
from engine.wpx import *
from stop import once, conifer, trunk, fog, bloom, over, loop, strip_view, place, _px
wren = P.wren; FEET, CAM = 236, 16   # CAM: the strips of The Passenger stand on y 252, ours on 236

# ---------------------------------------------------------------- the road
VX, VY, WIDE = 206, 124, 2.9   # where the road disappears
def _sky(): L = Layer(); L.put(L.m == 0, 'sky', np.clip(.20 + .0019 * (L.yy + 10) + .20 * np.clip(1 - np.hypot((L.xx - VX) / 230, (L.yy - VY) / 90), 0, 1) + .11 * blobs(L.m.shape, 3, 54, 3), 0, .8)); return L
def _bank(d):   # one depth of trees on both sides of the road, far to near
    L = Layer(); mat = ('fog1', 'fog2', 'fog3')[d]; r = np.random.default_rng(14 + d); n = (30, 22, 13)[d]; sl = (.05, .10, .16)[d]
    for i in range(n):
        u = (i + r.random()) / n; sd = 1 if i % 2 else -1; q = (10, 46, 112)[d] + 270 * u ** 1.15; h = (40, 84, 138)[d] + q * (.45, .55, .7)[d]; conifer(L, VX + sd * q, int(VY + q * sl + 12), int(h), int(h * .33), mat, int(r.integers(1e6)), (.36, .29, .23)[d])
    q = np.abs(L.xx - VX); L.put(L.yy > VY + 1 + q * sl + 2 * np.sin(L.xx / 9), mat, .34); L.add(L.m > 0, np.clip((L.yy - 80) / 90, 0, 1) * (.24, .16, .06)[d]); return L
def _tar():
    L = Layer(); g = streaks(L.m.shape, 6, 5, 22); q = L.yy - VY; k = L.poly([(VX - 2, VY + 1), (VX + 3, VY + 1), (VX + 3 + 196 * WIDE, 320), (VX - 2 - 196 * WIDE, 320)])
    L.put(L.yy > VY + 10 + np.abs(L.xx - VX) * .19, 'fog3', np.clip(.26 + .05 * g, 0, 1)); L.put(k, 'road', np.clip(.60 - .0014 * q + .07 * g + .07 * blobs(L.m.shape, 4, 26, 2), 0, 1))
    for sd in (-1, 1):   # worn verge, then grass that leans over it
        e = lambda y, o=0: VX + sd * (2 + (y - VY) * WIDE + o); L.put(L.poly([(e(VY + 2), VY + 2), (e(320), 320), (e(320, 34), 320), (e(VY + 2, 1), VY + 2)]), 'grass', np.clip(.42 + .1 * g, 0, 1))
        for y in range(VY + 8, 300, 3): tufts(L, e(y) - 3, e(y) + 6, y, 'grass', y * 7 + sd, 1 + (y - VY) // 26, 3 + (y - VY) // 11, .40, 3)
    y = VY + 8.
    while y < 300: h = (y - VY + 4) * .15; w_ = (y - VY) * .026; L.put(L.poly([(VX - w_, y), (VX + w_, y), (VX + w_ * 1.2, y + h), (VX - w_ * 1.2, y + h)]) & (g > -.9), 'white', np.clip(.50 + .1 * g, 0, 1)); y += h * 2.5
    return L
def pole_(L, x, y, h, mat='near', shade=.36, w=None, wire=0):   # old telephone pole: two cross arms, glass caps, the wires long gone
    w = w or max(1, h // 26); k = L.rect(x - w // 2, y - h, w, h); g = streaks(L.m.shape, int(x) + 900, 3, 14, axis=0); L.put(k, mat, np.clip(shade + .06 * g, 0, 1)); L.rim(k, 1, 0, .16, -.08) if w > 2 else None
    for f, a in ((.94, .17), (.84, .13)):
        a = round(h * a); q = L.rect(x - a, y - h * f, 2 * a + 1, max(1, w // 2)); L.put(q, mat, shade); L.rim(q, 0, -1, .16, 0)
        for s_ in (-1, -.6, .6, 1): L.put(L.rect(round(x + s_ * (a - 1)), y - h * f - max(1, w // 2), max(1, w // 3), max(1, w // 2)), mat, min(1, shade + .24))
        if h > 90: L.put(L.line([(x - a * .6, y - h * f + 2), (x - w / 2, y - h * f + a * .5)], 1), mat, shade - .06); L.put(L.line([(x + a * .6, y - h * f + 2), (x + w / 2, y - h * f + a * .5)], 1), mat, shade - .06)
    if wire: L.put(L.line(wren.crv([(x - round(h * .17), y - h * .94), (x - round(h * .20), y - h * .8), (x - round(h * .18), y - h * .62)], False), 1), mat, shade)   # one torn wire still hangs
def _poles():
    L = Layer()
    for q, m, s_ in ((5, 'fog1', .52), (11, 'fog1', .44), (24, 'fog2', .44), (52, 'fog2', .32), (118, 'fog3', .26)): pole_(L, VX - 6 - round(q * 1.75), VY + 4 + round(q * .56), 20 + round(q * 1.62), m, s_, max(1, q // 14), q > 100)
    return L
BOX = (322, 160)   # middle and foot of the little box beside the road
def _box():   # 46 px high: roof, sign, panes, and somebody small inside with something at his ear
    L = Layer(); x, y = BOX; k = L.rect(x - 11, y - 42, 23, 42); L.put(k, 'red', .56); L.rim(k, 1, 0, .1, -.2); L.put(L.rect(x - 12, y - 44, 25, 3), 'red', .66); L.put(L.poly([(x - 9, y - 45), (x - 6, y - 48), (x + 6, y - 48), (x + 9, y - 45)]), 'red', .52); L.put(L.rect(x - 13, y - 1, 27, 2), 'road', .7)
    L.put(L.rect(x - 8, y - 40, 17, 3), 'paper', .74, .5)
    for i in range(3):
        for j in range(5): L.put(L.rect(x - 8 + i * 6, y - 35 + j * 6, 5, 5), 'glow', .52 - .035 * j)
    inside = L.m == MATS['glow']; me = L.ell(x + 1, y - 26, 3.4, 3.6) | L.rect(x - 2, y - 30, 7, 3) | L.poly([(x - 3, y - 22), (x + 5, y - 22), (x + 6, y - 5), (x - 4, y - 5)]) | L.rect(x - 4, y - 28, 2, 6) | L.line([(x - 4, y - 23), (x - 4, y - 17)], 2)
    L.put(inside & me, 'plum', .20); return outline(L)
def road(t, on=1., dx=0, thick=1., box=True):
    """-> finished picture (H, W, 3): the night road in fog with the box as a small red light at its side. on = its lamp 0..1, dx = drift in whole pixels (-20..20), thick = how much fog. Put layers in front of it with over(img, [(Layer, dx, dy, light)])."""
    fl = on * (1 + .02 * np.sin(t * 7)); x, y = BOX; b = dx * .55; pool = lamp(x + b, y + 6, 74, fl, 1.5, .42)
    pr = [(once(_sky), dx * .15, 0, 1), (once(_bank, 0), dx * .3, 0, .95 + .3 * lamp(x + b, y - 20, 80, fl)), (once(_bank, 1), dx * .5, 0, .84 + .5 * lamp(x + b, y - 20, 90, fl))]; pr += [(once(_bank, 2), dx * .55, 0, .80 + .4 * lamp(x + b, y - 20, 70, fl)), (once(_tar), dx * .55, 0, .62 + 1.25 * pool), (once(_poles), dx * .55, 0, .9)]
    if box: pr.append((once(_box), round(b), 0, .34 + .9 * fl))
    img = compose(pr)
    if box:   # its light lies long and red on the wet road
        w_ = np.clip(1 - np.abs(XX - x - b + (YY - y) * .5 - 2 * np.sin(YY / 3. + t * .8)) / (7 + np.maximum(0, YY - y) * .10), 0, 1) * np.clip(1 - (YY - y) / 66, 0, 1) * (YY > y + 1) * fl; q = np.floor(w_ * 4 + BAYER * .95) / 4 * .42; img = (img + (np.array((206, 92, 52)) - img) * q[..., None]).astype(np.uint8)
        img = bloom(img, x + b, y - 24, 74, (190, 62, 40), .30 * fl, 6); img = bloom(img, x + b, y - 26, 26, (255, 176, 92), .34 * fl, 4)
    return fog(fog(img, t, .8 * thick, 60, (74, 104, 126)), t + 40, .5 * thick, 110)

# ---------------------------------------------------------------- the woods
def _polestrip():
    def go(L, rep):
        for x, h, wi in ((110, 196, 1), (430, 176, 0)): rep(x, lambda q: pole_(L, q, 250, h, 'fog3', .40, 6, wi))
    return loop(go, 640)
def woods_parts(cam=0, light=1., up=0):
    """The misty trees with old telephone poles as compose() parts, back to front: sky, far, middle, poles, near. cam = camera position, any number. Nearer layers slide faster. up 0..40 = the camera looks that much higher."""
    x = int(cam); row = max(0, CAM - up); dy = min(0, CAM - up) * -1; pr = [(once(P.sky, 'cloud'), 0, -CAM, light)]
    for L, k, per, li in ((once(P.strip_, 0), .2, 600, .9), (once(P.strip_, 1), .45, 560, .9), (once(_polestrip), .58, 640, .8), (once(P.strip_, 2), .75, 504, .74)): pr.append((strip_view(L, int(x * k), per, row), 0, dy, li * light))
    return pr
def woods_bg(t, dx=0, light=1.):
    """-> finished picture (H, W, 3): fog, trees, old poles; the ground starts at y 224. dx = camera position (any number). Put your layers in front with over(img, [(Layer, dx, dy, light)])."""
    return fog(compose(woods_parts(dx, light)), t, .9, 110)


# ---------------------------------------------------------------- the floor he walks on, with the cord
FPER = 1200; WRAP = ((190, 26, 3), (560, 34, 4), (905, 24, 2))   # trunks the cord winds round: x, width, turns
def lie(x): return FEET - 3 + round(2.2 * np.sin(x * 2 * np.pi * 7 / FPER) + 1.6 * np.sin(x * 2 * np.pi * 17 / FPER)) - 5 * sum(max(0, 1 - abs((x % FPER) - r) / 9) for r in ROOT)   # how the cord lies: over every root
ROOT = (62, 118, 268, 330, 420, 486, 640, 700, 790, 850, 1000, 1075, 1150)
def _floor():
    def go(L, rep):
        yy, g = L.yy, streaks(L.m.shape, 61, 4, 17); top = FEET - 11 + 2.5 * np.sin(L.xx * 2 * np.pi * 5 / FPER) + 1.5 * np.sin(L.xx * 2 * np.pi * 19 / FPER)
        L.put(yy > top, 'fog3', np.clip(.34 + .06 * g + .06 * blobs(L.m.shape, 9, 16, 2), 0, 1)); L.put((yy > FEET - 6) & (yy < FEET + 9 + 3 * np.sin(L.xx / 21)), 'grass', np.clip(.34 + .08 * g, 0, 1))   # the trodden strip
        for x, w, n in WRAP:
            rep(x, lambda q: (trunk(L, q, -PAD, FEET - 2, w, 'near', x, .50, -1, 3), [L.put(L.line(wren.crv([(q + s_ * w * .4, FEET - 14), (q + s_ * w * .8, FEET - 5), (q + s_ * w * 1.35, FEET + 1)], False), 4), 'near', .46) for s_ in (-1, 1)]))
        for r in ROOT: rep(r, lambda q: root(L, q))
        for x in range(0, FPER, 9): rep(x, lambda q: tufts(L, q, q + 9, FEET - 9, 'fog3', x, 3, 10, .40)) if (x * 7919) % 5 < 3 else None
        r = np.random.default_rng(8)
        for _ in range(260): x, y = r.integers(0, FPER), r.integers(FEET - 6, 290); L.put(L.rect(x, y, int(r.integers(2, 5)), 1), 'plum' if r.random() < .3 else 'grass', r.uniform(.3, .52))   # fallen leaves
    return loop(go, FPER)
def root(L, q): k = L.line(wren.crv([(q - 15, FEET + 2), (q - 6, FEET - 3), (q + 3, FEET - 4), (q + 12, FEET + 2)], False), 4); L.put(k, 'near', .52); L.rim(k, -1, -1, .22, -.1)
def _cord():   # its own strip: black, 1 px, with a moonlit edge
    L = Layer(FPER, H + P.EX)
    def ln(p): k = L.line(p, 1); L.put(sh(k, 0, -1) & ~k, 'fog2', .78); L.put(k, 'void', .3)
    X = []
    for x in range(-PAD, FPER + PAD + 4, 3):
        near = next(((a, w, n) for a, w, n in WRAP if abs(x - a) < w / 2 + 16), None)
        if near is None: X.append((x, lie(x)))
        elif X and x > near[0]: ln(X) if len(X) > 1 else None; X = []
        else: X.append((x, lie(x) - round(12 * ease((x - near[0] + near[1] / 2 + 16) / 16.))))
        if near is None and len(X) == 1: a, w, n = min(WRAP, key=lambda q: abs(q[0] - x)); X = ([(a + w * .52, lie(x) - 12 - 13 * n), (a + w * .52 + 5, lie(x) - 9 * n), (a + w * .52 + 9, lie(x) - 3)] if x > 0 else []) + X
    ln(X)
    for a, w, n in WRAP:   # the turns: we see only the front half of each
        for i in range(n + 1): y = lie(a) - 11 - 13 * i; ln(wren.crv([(a - w * .52, y), (a - w * .2, y - 1), (a + w * .2, y - 6), (a + w * .52, y - 11)], False))
    return L
def _near():   # ferns and black trunks that slide past the lens
    def go(L, rep):
        for x, w, s_ in ((470, 24, 5), (1120, 30, 6)): rep(x, lambda q: trunk(L, q, -PAD, H + PAD, w, 'near', s_, .34, -1, 5, roots=False))
        for x in range(0, 1500, 26): rep(x, lambda q: foliage(L, [(q, 268 - int(5 * np.sin(x / 57.)), 22, 9)], 'near', x, base=.34, amp=.3, dens=.5))
    return loop(go, 1500)
def floor_parts(cam, light=1., up=0, cord=True): return [(strip_view(L, int(cam), FPER, 0), 0, up, li * light) for L, li in ((once(_floor), .92), (once(_cord), 1.))[:1 + cord]]
def near_part(cam, up=0): return (strip_view(once(_near), int(cam * 2.6), 1500, 0), 0, up, .8)

# ---------------------------------------------------------------- things that hang
def _handset(h, k, phi, mat): import pbox, zlib; return _hs(h, k, phi, mat, zlib.crc32(open(pbox.__file__, 'rb').read()))   # kept on disk until pbox.py or this file changes
@cached
def _hs(h, k, phi, mat, _):   # a receiver hanging by its cord, h px long, turned k/16 round (0 = open side to us), leaning phi degrees. The cord enters at (h, 2) of this small layer. Near ones are the phone's own receiver (pbox), far ones a silhouette
    if mat == 'metal':
        import pbox; k = k if h > 60 else k // 2 * 2; q = once(pbox._recv, h / 122, (1 - k / 4) % 4); q = wren.tilt(q, -phi, 240, 40) if phi else q; o = Layer.__new__(Layer); b = np.s_[38 + PAD:38 + PAD + 2 * h, 240 + PAD - h:240 + PAD + h]
        for n in 'mse': setattr(o, n, getattr(q, n)[b].copy())
        return o
    L = Layer(h * 2, h * 2); a, b = np.radians(phi), 2 * np.pi * k / 16; c, s_ = np.cos(b), np.sin(b); x, y = L.xx - h, L.yy - 2; u, v = x * np.cos(a) + y * np.sin(a), -x * np.sin(a) + y * np.cos(a); r = h * .155; hw = max(1, h * .07); B = .34
    d = (u + s_ * h * .06) / (hw + .3); L.put((np.abs(d) < 1) & (v > .1 * h) & (v < .9 * h), mat, np.clip(B - .10 * d, .05, 1))
    for vv in (.13, .87): L.put(np.hypot((u - s_ * h * .1) / max(1.2, r * (abs(c) * .95 + abs(s_) * .55)), (v - vv * h) / max(1.3, r)) <= 1, mat, B)
    return L
def stamp(L, S_, x, y):   # small layer into a big one, its first pixel at (x, y)
    x, y = int(x) + PAD, int(y) + PAD; h, w = S_.m.shape; y0, x0 = max(0, -y), max(0, -x); y1, x1 = min(h, L.m.shape[0] - y), min(w, L.m.shape[1] - x)
    if y1 > y0 and x1 > x0:
        k = S_.m[y0:y1, x0:x1] > 0
        for n in 'mse': getattr(L, n)[y + y0:y + y1, x + x0:x + x1][k] = getattr(S_, n)[y0:y1, x0:x1][k]
def drop(L, x0, y0, x1, y1, mat, w=1, edge=True, bow=0.):   # a hanging cord, row by row
    ys = np.arange(int(max(y0, -PAD)), int(min(y1, H + PAD - 1)) + 1); f = (ys - y0) / max(1, y1 - y0); xs = np.round(x0 + (x1 - x0) * f + bow * np.sin(np.pi * f)).astype(int) + PAD; k = (xs > 3) & (xs < L.m.shape[1] - 4); xs, ys = xs[k], ys[k] + PAD
    for i in range(-1 if edge else 0, w): L.m[ys, xs + i] = MATS['fog1' if i < 0 else mat]; L.s[ys, xs + i] = .55 if i < 0 else .3
def hangers(L, items, t, lean=0., dx=0, dy=0):   # items: (x, y of the cord end, length of the receiver, turns per second, phase). lean in degrees, + = to the left
    for x, y, h, sp, ph in items:
        mat = 'metal' if h > 17 else 'near' if h > 11 else 'fog3'; sw = h * .10 * np.sin(t * (.5 + .13 * (ph % 3)) + ph) - (y + 10) * np.tan(np.radians(lean)); X, Y = round(x + dx + sw), y + dy
        if -40 < X < W + 40: drop(L, x + dx, -PAD, X, Y, 'void' if h > 11 else mat, 1 + (h > 60), h > 17); stamp(L, once(_handset, h, int((ph * 3 + sp * t + .7 * np.sin(t * .4 + ph)) % 16), round(lean / 6) * 8, mat), X - h - (PAD if mat != 'metal' else 0), Y - 2 - (PAD if mat != 'metal' else 0))
    return L
def cord_end(L, x, y, a, big=1):   # the empty end: black sheath cut open, four thin copper wires. a = its turn (radians)
    w = 1 + 2 * big; L.put(L.rect(x - w // 2 - 1, y - 8 * big, w + 2, 6 * big), 'metal', .18); L.put(L.rect(x - w // 2 - 1, y - 8 * big, 1, 6 * big), 'fog1', .8); L.put(L.rect(x - w // 2, y - 2 * big, w, 2 * big), 'metal', .42)
    for i in sorted(range(4), key=lambda i: np.cos(a + i * np.pi / 2)):
        f = a + i * np.pi / 2; o = np.sin(f) * 3.4 * big; d = np.cos(f); k = L.line(wren.crv([(x + o * .2, y - 1), (x + o * .5, y + 3 * big), (x + o * 1.15, y + (5 + (i * 3) % 3) * big + d)], False), 1); L.put(k, ('red', 'glow', 'pale', 'grass')[i], .62 + .14 * d); X, Y = round(x + o * 1.15), round(y + (5 + (i * 3) % 3) * big + d); L.put(L.rect(X, Y, 1, 1 + big), 'glow', .55 + .2 * d)

def _bigcord(k):   # the same end right at the lens: thick black sheath, two wires, two bare copper ends. k = its turn in 16ths; the tips end at (240, 200)
    L = Layer(); f = 2 * np.pi * k / 16; g = streaks(L.m.shape, 44, 3, 9, axis=0); q = L.rect(229, -PAD, 22, 118 + PAD) | L.poly([(229, 117), (251, 117), (249, 124), (243, 120), (237, 126), (231, 121)])
    for sd in sorted((-1, 1), key=lambda n: n * np.cos(f)):
        o = sd * np.sin(f); d = sd * np.cos(f); c = wren.crv([(240 + 4 * o, 114), (240 + 7 * o, 130), (240 + 13 * o, 148)], False); w_ = L.line(c, 9); L.put(wren.grow(w_) & ~w_, 'void', .1); L.put(w_, 'red' if sd > 0 else 'paper', np.clip((.42 if sd > 0 else .36) + .10 * d + .05 * g, 0, 1)); L.rim(w_, 1, 0, .2, -.14); L.rim(w_, 0, -1, 0, -.12)
        c = wren.crv([(240 + 13 * o, 147), (240 + 16 * o, 166), (240 + 18 * o + 3 * d, 192)], False); w_ = L.line(c, 7); L.put(wren.grow(w_) & ~w_, 'void', .1); L.put(w_, 'wood', .72 + .06 * d); L.put(w_ & ((L.yy + (L.xx - 240) * 1.1).astype(int) % 6 < 2), 'wood', .95); L.put(w_ & ((L.yy + (L.xx - 240) * 1.1).astype(int) % 6 == 4), 'wood', .58); L.put(w_ & ~sh(w_, -1, 0), 'wood', .50)
        for i, u in enumerate((-3, -1, 1, 3)): X = 240 + 18 * o + 3 * d; h = L.line([(X + u, 190), (X + u * 1.8, 196 + (3, 1, 4, 0)[i] - (sd > 0))], 1); L.put(h, 'wood', (.98, .86, .92, .74)[i])   # its strands, a little frayed
    L.put(wren.grow(q) & ~q, 'void', .05); L.put(q, 'metal', np.clip(.15 + .04 * g, 0, 1)); L.put(q & (np.abs(L.xx - 233.5) < 1.6), 'metal', .46); L.put(q & (np.abs(L.xx - 236) < 1), 'metal', .28); L.put(q & (np.abs(L.xx - 230) < 1), 'metal', .05); L.put(q & (np.abs(L.xx - 250) < 1), 'fog1', .5); L.put(q & ~sh(q, 0, -2), 'metal', .56); return L
def bigcord(x, y, a): return place(once(_bigcord, int(round(a * 8 / np.pi)) % 16), round(x) - 240, round(y) - 200)   # x, y = where its copper tips hang (y < 200)

# ---------------------------------------------------------------- Wren, small. x = his middle on the screen
def him(fn, *a, x=240, dy=0): return place(once(_him, fn, *a), x - 240, dy)
def gait(fn, px):   # the pose after px pixels of way: drawn every 2 px, so the shoe on the ground stays where it is. Walk: 52 px for two steps, stumble 60
    n, per = (8, 52) if fn == 'phone_walk' else (6, 60); return fn, int(px % per / 2) * 2 * n / per
def _him(fn, *a):
    if a and isinstance(a[0], float) and fn != 'phone_walk_low':   # between two of his drawn poses only the legs go on: same drawing, stride a little later
        k, keep = int(a[0]), wren._stride; f = (a[0] - k) / (8 if fn == 'phone_walk' else 6); wren._stride = lambda p, *q: keep(p + f, *q)
        try: L = getattr(wren, '_' + fn).__wrapped__(k)
        finally: wren._stride = keep
    elif fn == 'half': L = _half()
    else: L = getattr(wren, fn)(*a)
    return lift(L, 240 - 118, FEET - 363)
def _half():   # between stumbling and kneeling: his own upper body, sunk, over his own kneeling legs
    b, l = wren.phone_stumble(1), wren.phone_fallen(); b.m[(b.yy > 324) | (b.yy > 316) & (b.m == MATS['jean'])] = 0; l.m[(l.yy < 336) | (l.xx < 112) | (l.m == MATS['red']) & (l.yy < 350) | (l.yy < 350) & (l.m == MATS['void'])] = 0; h = wren.Layer()
    for far, o in ((1, -5), (0, 0)): wren._limb(h, [(127 + o, 332), (121 + o, 355)], 14, 13, 'jean', 4 - far)   # the thighs the parka hides when he is right down
    return wren.ink(wren.merge(h, l, (b, 2, 16)))
def slack(L, x, y, gx, gy):   # the loose cord from the receiver to the ground
    k = L.line(wren.crv([(x, y), (x - 3, y + (gy - y) * .45), (gx + (x - gx) * .35, gy - 3), (gx, gy)], False), 1); L.put(sh(k, -1, 0) & ~k, 'fog1', .7); L.put(k, 'void', .3)
def tail(x, cam, h=(111, 284)): L = Layer(); hx, hy = x + h[0] - 118, h[1] + FEET - 363; slack(L, hx, hy, x - 34, lie(x - 34 + cam)); return L
def redlight(img, x, y, a):   # the box, a mile away
    if a <= 0: return img
    x = round(x); b = np.s_[y - 5:y + 5, max(0, x - 3):x + 3]; img = img.copy(); img[b] = (img[b] * (1 - a) + np.array((222, 74, 44)) * a).astype(np.uint8); b = np.s_[y - 3:y + 3, max(0, x - 1):x + 1]; img[b] = (img[b] * (1 - a) + np.array((255, 206, 130)) * a).astype(np.uint8); return bloom(img, x, y, 30, (196, 48, 34), .55 * a, 5)
def forest(t, cam, mid=(), front=(), light=1., red=None, up=0, near=True, thick=1., cord=True):   # the usual order. mid = [(place in the row 1..5, Layer, dx, dy, light)]: between the trees; red = (x, y, strength)
    pr = woods_parts(cam, light, up); far = compose(pr[:2]) if red else None; rest = pr[2:]; 
    for n, *q in sorted(mid, key=lambda q: -q[0]): rest.insert(n - 2, tuple(q))
    if red: img = over(redlight(far, *red), rest)
    else: img = compose(pr[:2] + rest)
    img = fog(img, t, .8 * thick, 100); img = over(img, floor_parts(cam, light, up, cord) + list(front)); img = fog(img, t + 30, .5 * thick, 190)
    return over(img, [near_part(cam, up)]) if near else img

# ---------------------------------------------------------------- the one that stands among the poles
@lru_cache(64)
def tallone(h=202, nod=0, arm=0, mat='near', shade=.30):
    """A telephone pole that is somebody. Foot at (240, FEET - 8), h px high. nod 0..10: the top bows to the right and is a head; arm 0..14: the cross arm folds down and is two long hands. (0, 0) = only a pole. No face, no dial."""
    L = Layer(); z = h / 202; x, b = 240, FEET - 8; a, n = arm / 14, nod / 10; Y = lambda q: b - (202 - q) * z; X = lambda q: x + q * z; g = streaks(L.m.shape, 940, 3, 14, axis=0); S_ = lambda d=0: np.clip(shade + d + .05 * g, .02, 1)
    P_ = lambda pts: L.poly([(X(u), Y(v)) for u, v in pts]); sk = max(0, a * 1.5 - .5)   # the skirt: the wood comes loose from below
    nk = 5 - 1.6 * n; body = P_([(-nk, 40), (nk, 40), (nk, 48 + 4 * n), (4.6 + 2.6 * a, 54), (5.4 + 4.6 * a, 60), (6 + 4 * a, 74), (5 + a, 104), (6 + 4 * sk, 150), (6.5 + 9 * sk, 203), (-6.5 - 9 * sk, 203), (-6 - 4 * sk, 150), (-5 - a, 104), (-6 - 4 * a, 74), (-5.4 - 4.6 * a, 60), (-4.6 - 2.6 * a, 54), (-nk, 48 + 4 * n)]); L.put(body, mat, S_()); L.rim(body, 1, 0, .16, -.08)
    for i in range(-2, 3): L.put(P_([(i * 2.2, 112), (i * 2.2 + .6, 112), (i * (2.4 + 3.2 * sk) + .6, 203), (i * (2.4 + 3.2 * sk), 203)]) & body, mat, S_(-.10)) if sk > .2 else None
    # head: the upper end of the pole sinks forward, and is round
    t = np.radians(13 * n); c, s_ = np.cos(t), np.sin(t); R = lambda u, v: (u * c - v * s_, 41 + 9 * n + u * s_ + v * c); r = 5 + 4.8 * n; tp = -39 + 9 * n; m = lambda p, q: p + (q - p) * n
    hd = P_([R(sd * u, v) for sd, Q in ((1, 1), (-1, -1)) for u, v in ((m(5, 3), 2), (m(5, 6.5), m(-4, -3)), (m(5, r), -12), (m(5, r), m(-20, -19)), (m(5, 7.4), m(-34, -26)), (m(5, 3), tp))[::Q]]); L.put(hd, mat, S_(-.02)); L.rim(hd, 1, 0, .16, -.08)
    for sd in (-1, 1):   # the short upper arm was only stiff cables: they sink and hang down beside the head
        f_ = np.radians(84 * ease(n * 1.15)); p = R(sd * m(3, r - 1), m(-11, -17)); q = (p[0] + sd * m(20, 26) * np.cos(f_), p[1] + 26 * np.sin(f_)); k = L.line(wren.crv([(X(p[0]), Y(p[1])), (X(m((p[0] + q[0]) / 2, p[0] + sd * 3)), Y((p[1] + q[1]) / 2 - 3 * np.sin(2 * f_))), (X(q[0]), Y(q[1]))], False), max(1, round(m(4, 2) * z))); L.put(k, mat, shade)
        if n < .1: L.rim(k, 0, -1, .14, 0); [L.put(L.rect(X(sd * e) - 1, Y(25), max(1, 3 * z), max(1, 4 * z)), mat, min(1, shade + .24)) for e in (13, 21)]
    for u, ln, w in ((-1, 20, 2), (-.72, 27, 1), (.62, 17, 1), (.86, 31, 1), (1, 22, 2)):   # cables that lay close to the wood fall free
        if n > .15: p = R(u * r, -17); L.put(L.line(wren.crv([(X(p[0]), Y(p[1])), (X(p[0] + u * 2.5 * n), Y(p[1] + 9 * n)), (X(p[0] + u * 1.5), Y(p[1] + 12 + ln * n))], False), max(1, round(w * z))), mat, shade - .10)
    if n > .4 and z > .4: L.put(P_([(-4 - a, 51), (4 + a, 51), (5 + 1.5 * a, 54), (-5 - 1.5 * a, 54)]), 'fog2', .26 + .14 * n)   # a pale collar
    # cross arm: upper arm out, forearm folded back over it, the hand flat along the wood
    ta, tf = np.radians(74 * ease(a)), np.radians(180 - 92 * ease(a * 1.25) + 20 * ease(a * 2 - 1))
    for sd in (-1, 1):
        S0 = (sd * 3, 56 + 2 * a); l1 = 31 + 9 * a; l2 = 20 + 14 * a; E_ = (S0[0] + sd * l1 * np.cos(ta), S0[1] + l1 * np.sin(ta)); W_ = (E_[0] + sd * l2 * np.cos(tf), E_[1] + l2 * np.sin(tf)); ln = lambda p, q, w: L.line([(X(p[0]), Y(p[1])), (X(q[0]), Y(q[1]))], max(1, round(w * z)))
        k = ln(S0, E_, 4 + a) | (ln(E_, W_, 4) if a > .02 else False); L.put(k, mat, S_(.02 * sd)); L.rim(k, 0, -1, .14, 0)
        for i in range(4):   # four long fingers
            u = i - 1.5; l = 13 * a + 1; q = (W_[0] + sd * l * np.cos(tf + u * .10 * a), W_[1] + l * np.sin(tf + u * .10 * a)); L.put(ln((W_[0] + sd * u * a, W_[1]), q, 1.4), 'fog2' if z > .4 else mat, .16 + .30 * a) if a > .1 else None
        for q in (30, 17):   # the glass caps; they were knuckles
            if a < .3: p = (S0[0] + sd * q * np.cos(ta), S0[1] + q * np.sin(ta) - 5 + 4 * a); L.put(L.rect(X(p[0]) - 1, Y(p[1]), max(1, 3 * z), max(1, 4 * z)), mat, min(1, shade + .24))
    return L
def seen(img, L, dx, dy, k, light=1.): return dissolve(img, over(img, [(place(L, int(dx), int(dy)), 0, 0, light)]), k) if k > 0 else img

# ---------------------------------------------------------------- tin number plates, close
NUM = {'0': ([(.5, 0), (.08, .22), (.06, .5), (.08, .78), (.5, 1), (.92, .78), (.94, .5), (.92, .22), (.5, 0)],), '4': ([(.72, 1), (.72, 0)], [(.72, 0), (.02, .70)], [(.02, .70), (1, .70)]),
       '3': ([(.08, .18), (.26, .03), (.52, 0), (.86, .1), (.88, .32), (.68, .46), (.42, .48)], [(.42, .48), (.76, .53), (.94, .72), (.8, .94), (.48, 1), (.2, .96), (.05, .8)]),
       '9': ([(.92, .34), (.78, .05), (.48, 0), (.14, .08), (.06, .32), (.16, .55), (.48, .63), (.80, .54), (.92, .34)], [(.92, .30), (.9, .62), (.7, .88), (.34, 1)])}
def number(L, x, y, h, txt):   # hand-made numerals, h px high, x = middle -> mask
    w = h * .56; st = round(h * .19); k = L.m < 0
    for i, ch in enumerate(txt):
        for p in NUM[ch]:
            q = [(x + (i - (len(txt) - 1) / 2) * (w + st + h * .13) - w / 2 + u * w, y + st / 2 + v * (h - st)) for u, v in p]; q = wren.crv(q, False) if len(q) > 2 else q; k |= L.line(q, st)
            for a, b in q: k |= L.ell(a, b, st / 2, st / 2)
    return k
def tin(L, x, y, w, h, txt, seed=1):   # a tin plate with a number, its middle at (x, y)
    a, b = np.abs(L.xx - x), np.abs(L.yy - y); k = (a < w / 2) & (b < h / 2) & (w / 2 - a + h / 2 - b > 5); L.put(sh(k, 3, 4) & ~k, 'void', .3); g = blobs(L.m.shape, seed, h // 4, 3); L.put(k, 'pale', np.clip(.70 + .08 * g, 0, 1)); L.rim(k, 0, -1, .16, -.24); L.rim(k, -1, 0, .08, -.16)
    L.put(k & (g > .42) & (np.hypot(a / w, b / h) > .36), 'wood', .58); q = (a < w / 2 - 5) & (b < h / 2 - 5); L.add(q & ~sh(q, 1, 1), -.16); L.add(q & ~sh(q, -1, -1), .10)
    n = number(L, x, y - round(h * .32), round(h * .64), txt); L.put(sh(n, 1, 1) & k, 'pale', .95); L.put(n, 'coat', np.clip(.30 + .10 * g, 0, 1))
    for sd in (-1, 1): X = x + sd * (w // 2 - 9); L.put(k & (np.abs(L.xx - X) < 1.6) & (L.yy > y + 2) & (L.yy < y + 15), 'wood', .6); L.put(L.ell(X, y, 2.6, 2.6), 'metal', .3); L.put(L.rect(X - 1, y - 1, 2, 1), 'metal', .8)
    return k

# ---------------------------------------------------------------- prints in the mud, from above
SOLE = [(0, -.04), (.0, .045), (.05, .082), (.2, .085), (.31, .058), (.43, .055), (.58, .10), (.74, .112), (.88, .082), (.97, .03), (1, -.012), (.97, -.052), (.86, -.098), (.72, -.115), (.55, -.098), (.4, -.066), (.25, -.074), (.08, -.082)]
FOOT = [(0, 0), (.03, .058), (.12, .076), (.24, .054), (.38, .028), (.52, .052), (.64, .098), (.74, .112), (.80, .085), (.81, .02), (.78, -.05), (.72, -.098), (.6, -.106), (.44, -.092), (.26, -.078), (.1, -.07), (.03, -.05)]
TOES = ((.90, .078, .072, .031), (.915, .026, .070, .023), (.895, -.018, .064, .021), (.858, -.056, .058, .019), (.808, -.090, .048, .018))   # u, v, half length, half width
def foot(L, x, y, deg, ln, kind, left):   # print with its middle at (x, y), toes towards deg (0 = right, 90 = up) -> (mask, distance of every pixel in it from its edge)
    a = np.radians(deg); d, r = np.array((np.cos(a), -np.sin(a))), np.array((np.sin(a), np.cos(a))) * (1 if left else -1); P_ = lambda u, v: tuple(np.array((x, y)) + d * (u - .5) * ln + r * v * ln); dx, dy = L.xx - x, L.yy - y; u, v = (dx * d[0] + dy * d[1]) / ln + .5, (dx * r[0] + dy * r[1]) / ln
    if kind == 'shoe': k = L.poly(wren.crv([P_(*q) for q in SOLE])) & ((u < .255) | (u > .30))
    else:
        k = L.poly(wren.crv([P_(*q) for q in FOOT]))
        for a_, b_, c, e in TOES: k |= ((u - a_) / c) ** 2 + ((v - b_ + (u - a_) * .10) / e) ** 2 < 1
    q, o = k.copy(), np.zeros(k.shape, np.int16)
    while q.any(): o += q; q = q & sh(q, 1, 0) & sh(q, -1, 0) & sh(q, 0, 1) & sh(q, 0, -1)
    return k, o
def press(L, *q):   # presses it into the mud: a soft raised rim, a dark wall on the side of the moon, a lit one opposite
    k, o = foot(L, *q); b = max(1, q[3] // 60); rim_ = sh(k, b, b + 1) & ~k; L.add(rim_, .13); L.add((sh(k, -b, -b) | sh(k, 0, -b)) & ~k & ~rim_, .07); L.m[k] = MATS['road']; L.s[k] = .20 + .05 * streaks(L.m.shape, 5, 3, 9)[k]; L.add(k & ~sh(k, b, b), -.14); L.add(k & ~sh(k, -b, -b), .20); return k, o
def leaf(L, x, y, a, n, mat, sh_):   # one fallen leaf, n px long, with its midrib
    c, s_ = np.cos(a), np.sin(a); T_ = lambda pts: [(x + (u * c - v * s_) * n, y + (u * s_ + v * c) * n) for u, v in pts]; k = L.poly(T_([(-.5, 0), (-.22, .2), (.12, .22), (.5, 0), (.15, -.2), (-.25, -.18)])); L.put(sh(k, 1, 1) & ~k, 'void', .4); L.put(k, mat, sh_); L.rim(k, -1, -1, .16, -.10)
    if n > 7: L.put(L.line(T_([(-.62, 0), (.45, 0)]), 1), mat, sh_ + .12)
def mud(seed, n, big, free=(), pud=.42):   # wet forest floor from straight above. free = (x, y, r): places without leaves
    L = Layer(); r = np.random.default_rng(seed); b = blobs(L.m.shape, seed, 46, 3); g = blobs(L.m.shape, seed + 1, 9, 2); L.put(L.m == 0, 'road', np.clip(.36 + .10 * b + .06 * g, .1, .6)); L.put(b < -pud, 'fog3', np.clip(.40 + .1 * g, 0, 1)); q = b < -pud - .2; L.put(q, 'fog2', .24 + .1 * (g > .2)); L.rim(q, 0, 1, .2, -.1)   # puddles that hold a little sky
    for _ in range(n * 3): x, y = r.integers(-20, W + 20), r.integers(-20, H + 20); L.put(L.line([(x, y), (x + r.integers(-9, 10), y + r.integers(-5, 6))], 1), 'wood', r.uniform(.2, .42))   # needles
    for _ in range(n):
        x, y = r.integers(-20, W + 20), r.integers(-20, H + 20); p = r.uniform(0, 6.3), int(r.integers(big // 2, big + 5)), ('plum', 'wood', 'leaf', 'wood2')[r.integers(4)], r.uniform(.34, .56)
        if all(np.hypot(x - a, y - d) > e for a, d, e in free): leaf(L, x, y, *p)
    return L
YYP, XXP = np.mgrid[-PAD:H + PAD, -PAD:W + PAD].astype(np.float32)
def wet(img, k, o, lvl, t, seed=0):   # water rises in a print: lvl 0..1. It starts in the deepest place
    c = np.s_[PAD:PAD + H, PAD:PAD + W]; q = (o > (1 - lvl) * o.max() + 1.2 * np.sin(XXP / 5 + seed)) & k; e = q & ~(sh(q, 0, 1) & sh(q, 1, 0)); w_ = np.floor(2.2 + 1.3 * np.sin((XXP + 2 * YYP) / 13 + t * 1.3 + seed) * np.sin(YYP / 7 - t * .9)) / 8; col = RAMP[MATS['fog1']][np.clip((.30 + w_) * 8, 0, 6).astype(int)]
    img = img.copy(); img[q[c]] = col[c][q[c]]; img[e[c]] = RAMP[MATS['fog1']][7]; return img

# ---------------------------------------------------------------- the shots
TITLE = 3.4   # so long film.py lays the title over the road
def c2_road(t, T, c):   # the camera moves from the first frame; the title; and when it has gone, somebody very tall stands on the road behind the box, until the fog comes back. On "here" the light of the box is steady
    u = float(ease(t / (.85 * c.word(5, 20)))); dx = round(-20 + 36 * t / T); img = road(t, .62 + .38 * u, dx, 1.35 - .70 * u); s_ = float(ease((t - TITLE + .7) / .8)); g = float(ease((t - TITLE - 1.6) / 1.5)); x = VX - 5 + round(dx * .55)
    if s_ and g < 1: img = over(img, [(place(once(_faraway), x - 240, VY + 32 - FEET), 0, 0, 1.)]) if s_ == 1 and not g else seen(img, once(_faraway), x - 240, VY + 32 - FEET, s_ * (1 - g))
    if 0 < g < 1: import hunt; img = hunt.veil(img, x + round(46 * (1 - g)), float(np.sin(np.pi * g)) * .55, VY + 10, 40)
    return over(img, [(strip_view(once(_near), int(505 + 13 * t), 1500, 0), 0, 0, .7)])   # ferns at the lens, one trunk that slides out of the picture
def _faraway(): L = tallone(66, 10, 14, 'near', .10); k = L.m > 0; L.s[k & ~sh(k, 1, 0)] = .42; return L   # a head, folded hands, a long skirt
def _trunkish(): import dialop; L = dialop.sil(118); k = L.m > 0; L.m[k] = MATS['near']; L.s[k] = .50 + .06 * streaks(L.m.shape, 3, 3, 14, axis=0)[k]; return L   # her silhouette in the colour of the trunks there
def c4_walk(t, T, c):   # every tree moves back, except one
    cam = 40 + 40 * t; k = gait('phone_walk', cam); x = 236; far = 92 + round(3 * np.sin(t * .9))
    return forest(t, cam, mid=[(3, place(once(_trunkish), far - 240, -14), 0, 0, .9)], front=[(place(once(_bent, 'phone_walk_low', k[1]), x - 240, 0), 0, 0, .82), (tail(x + 10, int(cam)), 0, 4, 1)])
def c4_tracks(t, T, c):   # the whole trail; then one print, and his hand beside it
    cut_ = c.word(99, 7) - .15; return _trail(t, cut_) if t < cut_ else _measure(t - cut_, T - cut_, c.word(99, 9) - cut_)   # 7 = "One shoe.", 9 = "One bare foot."
TRAIL = [(30, 112, 3, 96, 'shoe', 1), (206, 134, -4, 96, 'bare', 0), (386, 108, 2, 96, 'shoe', 1), (112, 170, 184, 96, 'bare', 0), (296, 190, 177, 96, 'shoe', 1), (468, 168, 181, 96, 'bare', 0)]
def _trailbed():
    L = mud(5, 190, 9, [(x + i, y, 17) for x, y, *_ in TRAIL for i in (-36, -12, 12, 36)], .56); w = [press(L, *q) for q in TRAIL]
    q = L.line(wren.crv([(-60, 66), (40, 58), (120, 72), (220, 61), (300, 70), (390, 56), (540, 66)], False), 2); L.put(sh(q, 1, 2) & ~q, 'void', .3); L.put(q, 'metal', .12); L.put(q & ~sh(q, 0, 1), 'fog1', .72); return L, w
def _trail(t, T):   # the cord, and beside it the way there and the way back
    L, w = once(_trailbed); dx = round(9 - 18 * t / T); img = compose([(L, dx, 0, 1.)])
    for i, (k, o) in enumerate(w): img = wet(img, sh(k, dx, 0), sh(o, dx, 0), .60 + .05 * np.sin(i * 2) + .10 * t / T, t, i)
    return img
def _measurebed():
    L = mud(11, 70, 20, [(x + i * j, y + i * j, 34) for x, y in ((78, 112), (212, 132)) for i in (-1, 1) for j in (0, 30, 60)]); return L, press(L, 78, 112, 315, 206, 'shoe', 1), press(L, 212, 132, 135, 206, 'bare', 0)
def _hand(): return wren.hand_flat_ground()
def _measure(t, T, b):   # his hand comes down next to the bare one; the water is still running in
    L, s1, s2 = once(_measurebed); img = wet(wet(compose([(L, 0, 0, 1.)]), *s1, .30 + .3 * t / T, t), *s2, .12 + .55 * t / T, t, 2); q = float(ease((t - b + .5) / .9)); h = once(_hand); o = round(130 * (1 - q)); s_ = 3 + round(9 * (1 - q)); X, Y = 62 + o, 26 + o
    k = sh(place(h, X + s_, Y + s_).m > 0, 0, 0)[PAD:PAD + H, PAD:PAD + W]; img = np.where(k[..., None], img * .45, img).astype(np.uint8); return over(img, [(place(h, X, Y), 0, 0, .86)]) if q > 0 else img
def c4_poles(t, T, c):   # 39 under the moss. 40. Then a hole in the woods, and beyond it 42
    a, b = c.word(102, 5) - .2, c.word(102, 6) - .1; return _plate(t, a) if t < a else _plate(t - a, b - a, '40') if t < b else _hollow(t - b, T - b)
def _bark(txt):
    L = Layer(); sd = 70 + int(txt); fl = (lambda x: x) if txt == '39' else (lambda x: 480 - x); g = streaks(L.m.shape, sd, 14, 60, axis=0); b = blobs(L.m.shape, sd, 40, 3); k = L.rect(118, -PAD, 244, H + 2 * PAD); u = (L.xx - 240) / 122; L.put(k, 'wood2', np.clip(.46 - .20 * u * np.abs(u) - .14 * np.abs(u) ** 3 + .09 * g + .05 * b, .05, 1))
    for x, y, n in ((150, -20, 120), (176, 150, 140), (214, 170, 130), (283, -24, 70), (318, 60, 190), (340, -10, 90), (262, 196, 90)): q = L.line(wren.crv([(fl(x), y), (fl(x) + 3, y + n * .4), (fl(x) - 2, y + n * .7), (fl(x) + 1, y + n)], False), 2); L.put(q & k, 'void', .4); L.add(sh(q, 2, 0) & k & ~q, .13)   # long cracks
    tin(L, 240, 104, 150, 92, txt, 39 if txt == '39' else 3); return L
def _moss():   # what has grown over the plate; e = when the hand has been there: how far along its way (0..1)
    L = Layer(); b = blobs(L.m.shape, 9, 22, 3); g = blobs(L.m.shape, 10, 5, 2); k = (np.hypot((L.xx - 236) / 118, (L.yy - 106) / 72) + .22 * b < 1) & (np.abs(L.xx - 240) < 121); L.put(sh(k, 1, 2) & ~k, 'void', .4); L.put(k, 'leaf', np.clip(.44 + .16 * g + .10 * b, .1, .8)); L.rim(k, -1, -1, .16, -.14); L.put(k & (g > .72), 'grass', .78)
    e = np.full(L.m.shape, 9.)
    for q in np.linspace(1, 0, 90): x, y = _wipe(q); e[np.hypot((L.xx - x) / 1.25, L.yy - y) < 25 + 5 * g] = q
    return L, e
def _wipe(q): return 312 - 146 * (.5 - .5 * np.cos(q * 3 * np.pi)), 76 + 58 * q   # middle of the palm: across, back, across
def _plate(t, T, txt='39'):
    img = fog(compose(woods_parts(300, .8, 40)[:3]), t, 1., 0); img = over(img, [(once(_bark, txt), 0, 0, 1)])
    if txt != '39': return img
    a, b = .16 * T, .70 * T; q = float(np.clip((t - a) / (b - a), 0, 1)); L, e = once(_moss); M = L.copy(); M.m[e <= q - 1e-6 if t > a else e < -1] = 0; img = over(img, [(M, 0, 0, .95)]); r = np.random.default_rng(4); P_ = Layer()
    for i in range(26):   # crumbs of moss fall
        s_ = t - a - (i + .5) / 26 * (b - a); x, y = _wipe((i + .5) / 26); y += 10 + 150 * max(0, s_) ** 2; x += r.uniform(-34, 30) + r.uniform(-14, 6) * max(0, s_); n = int(r.integers(2, 5))
        if s_ > 0 and y < H: P_.put(P_.rect(round(x), round(y), n, n - 1), 'leaf', .5); P_.put(P_.rect(round(x), round(y), n - 1, 1), 'leaf', .72)
    x, y = _wipe(q); o = 230 * float(1 - ease(t / a) + ease((t - b) / (.26 * T))); h = place(once(_hand), round(x - 262 + o), round(y - 112 + o * .8)); k = place(h, 5, 7).m[PAD:PAD + H, PAD:PAD + W] > 0; img = over(img, [(P_, 0, 0, 1)])
    return over(np.where(k[..., None], img * .5, img).astype(np.uint8), [(h, 0, 0, .86)]) if o < 228 else img
def _hollow(t, T): import gap; dx = round(-44 + 58 * float(ease(t / (.62 * T)))); return gap.hollow(t, dx=dx)   # from 40 over the black water to 42
def _back(t):   # c4_behind and c4_pole are one standing picture with one clock: t = seconds since "Who's that behind you?" was said
    a, b, v = .15, 2.75, 44; go = t < a or t >= b; cam = POLECAM + 33 * min(0, t - a); x = round(330 + v * max(0, t - b)); k = gait('phone_walk', cam + x - 330); lk = .65 < t < b - .35
    return cam, [(him(*k, x=x) if go else him('phone_stand', 'look' if lk else 'right', x=x), 0, 0, .80), (tail(x, int(cam), (112, 283 + (k[1] % 4 < 2)) if go else (107, 284) if lk else (111, 284)), 0, 0, 1)] if x < 540 else []
POLECAM = 780
def _standing(t, nod=0, arm=0):
    cam, man = _back(t); px = round(POLECAM - cam); img = once(_wood, POLECAM) if px == 0 else _wood(cam); img = over(fog(img, t + 60, .92, 100), [(place(tallone(202, nod, arm), px, 0), 0, 0, 1.)]); return over(fog(over(img, floor_parts(cam) + man), t + 90, .5, 190), [near_part(cam)])
def _wood(cam): return bloom(compose(woods_parts(cam)), 240 + round(POLECAM - cam), 92, 150, (96, 140, 160), .30, 6)
def c4_behind(t, T, c): return _standing(t - c.off(25))   # he stops, looks back; nobody. Only trees, and an old pole
def c4_pole(t, T, c):   # he has gone. Then the pole lowers its head, and unfolds its hands
    a = .42 * T; return _standing(t - c.off(25), round(10 * float(ease((t - a) / (.26 * T)))), round(14 * float(ease((t - a - .20 * T) / (.28 * T)))))
NEARH = [(38, 74, 30, .8, 1), (212, 96, 34, -.6, 2), (296, 58, 30, .7, 3), (372, 112, 34, .5, 4.4), (446, 70, 30, -.7, 5.2), (250, 26, 30, .5, 6)]
MIDH = [(x, y, 15, 0, i * 1.7) for i, (x, y) in enumerate(((14, 118), (76, 40), (104, 92), (186, 52), (232, 132), (270, 104), (330, 30), (348, 140), (408, 44), (424, 128), (470, 120)))]
FARH = [(int(x), int(y), 9, 0, i * 1.3) for i, (x, y) in enumerate(zip(np.linspace(-6, 486, 26) + np.random.default_rng(3).integers(-7, 7, 26), np.random.default_rng(4).integers(34, 158, 26)))]
def canopy():   # the boughs they hang from
    L = Layer(); trunk(L, -4, -PAD, H + PAD, 44, 'near', 31, .40, 1, 4, roots=False); trunk(L, 474, -PAD, H + PAD, 34, 'near', 32, .40, -1, -5, roots=False)
    for x, y, a, n, w in ((0, 34, 14, 96, 9), (30, 4, 2, 150, 8), (200, 6, 178, 90, 5), (476, 26, 168, 84, 8), (470, 2, 179, 150, 8), (250, 4, 4, 80, 5)): branch(L, x, y, a, n, w, 'near', n + x, .42, 1)
    foliage(L, [(x, -12 + (x * 13) % 9, 34, 15) for x in range(-10, 500, 34)], 'near', 21, base=.34, amp=.3, dens=.5); return L
def c4_hang(t, T, c):   # the last part is close, on "The ones who hung up."
    q = c.word(29, 9) - .15; return _hang(t, q) if t < q else _kept(t - q, T - q, c.off(29) - q)
def _hang(t, T):   # near ones first; then he sees the others, then the ones behind those
    up = 34; x = 150; p = round(5 - 10 * float(ease(t / T))); g = float(ease((t - .9) / 1.6)), float(ease((t - 2.8) / 2.2)); pr = woods_parts(300 + p, 1., up)
    img = compose(pr[:2]); img = dissolve(img, over(img, [(hangers(Layer(), FARH, t, dx=round(p * .4)), 0, 0, 1)]), g[1]) if g[1] else img; img = over(img, pr[2:]); img = dissolve(img, over(img, [(hangers(Layer(), MIDH, t, dx=round(p * .7)), 0, 0, .9)]), g[0]) if g[0] else img; img = fog(img, t, .7, 60)
    man = him('phone_stand', 'up' if t > .5 else 'right', x=x, dy=up); return over(fog(over(img, [(man, 0, 0, .82), (place(tail(x, 300), 0, up), 0, 0, 1)]), t + 30, .5, 190), [(hangers(Layer(), NEARH, t, dx=p), 0, 0, 1), (once(canopy), round(p * 1.3), 0, .8)])
def _kept(t, T, e):   # close: the one in the middle turns its open side to us while he says it
    p = 5 - 10 * float(ease(t / T)); f = float(ease(t / (.9 * e))); img = compose(woods_parts(520 + p, .8, 40)[:3]); img = over(img, [(hangers(Layer(), FARH, t, dx=round(p * .4)), 0, 0, 1)]); img = over(fog(img, t, .8, 30), [(hangers(Layer(), [(x, y, 40, .5 * (-1) ** i, i * 1.9) for i, (x, y) in enumerate(((52, 60), (182, 118), (318, 40), (352, 128), (446, 84)))], t, dx=round(p)), 0, 0, .8)]); img = fog(img, t + 20, .6, 60)
    L = Layer()
    for x, y, h, k in ((104, 66, 110, 3 + .9 * t), (244, 54, 110, 11 + 5 * f), (404, 24, 110, 9 - .8 * t)): X = round(x + 1.7 * p + 1.5 * np.sin(t * .6 + x)); drop(L, x + 1.7 * p, -PAD, X, y, 'void', 3); stamp(L, once(_handset, h, int(round(k)) % 16, 0, 'metal'), X - h, y - 2)
    return over(img, [(L, 0, 0, 1.05)])
def c4_empty(t, T, c):
    cut_ = .30 * c.on(32)
    if t < cut_:   # he comes along bent low; one cord ends at the height of his face, and nothing is on it
        d = min(1, t / (.70 * cut_)); cam = 420 + 58 * d; k = gait('phone_walk', cam); x = 206; L = Layer(); hx = round(286 + 58 * (1 - d) + 1.4 * np.sin(t * .9)); hy = 141; drop(L, hx, -PAD, hx, hy, 'void', 2); cord_end(L, hx, hy, t * .8)
        man = place(once(_bent, *k) if d < 1 else once(_bent, 'phone_stand', 'right'), x - 240, 0); L2 = hangers(Layer(), [(q[0] + 58 * (1 - d), *q[1:]) for q in ((58, 62, 30, .6, 1), (400, 84, 30, -.5, 3), (452, 50, 30, .5, 5))], t)
        return over(forest(t, cam, mid=[(4, hangers(Layer(), [q for q in MIDH if q[0] != 232], t, dx=round(40 * (1 - d))), 0, 0, .85)], front=[(man, 0, 0, .82), (tail(x + 10, int(cam)), 0, 4, 1), (L, 0, 0, 1)]), [(L2, 0, 0, 1)])
    s_ = t - cut_; e = c.on(32) - cut_; q = float(ease((s_ - .9) / 1.)); z = float(np.clip((s_ - .2) / max(1., e - .7), 0, 1)); z = z * z * (3 - 2 * z)   # close: he ducks; the big one in front of him comes down after him, slowly, and stops at his ear
    img = compose(woods_parts(640 + round(3 * t), .8, 40)[:3]); img = over(img, [(hangers(Layer(), MIDH, t, dx=8), 0, 0, .8)]); img = fog(img, t, .9, 20); y = round(26 * q); look = 0 if s_ < .7 else 3
    lid = 'shut' if (s_ + .3) % 3.1 < .12 else 'calm'; face = once(_face, lid, look, 'fear' if s_ > e - .6 else 'calm'); L = Layer(); k = L.line(wren.crv([(193, 198 + y), (190, 222 + y), (194, 250 + y), (188, 292)], False), 2); L.put(sh(k, -1, 0) & ~k, 'fog1', .8); L.put(k, 'void', .4)
    return over(img, [(place(face, -44, y - 22), 0, 0, .86), (place(L, -44, 0), 0, 0, 1), (bigcord(EARX + 3 * (1 - z) * np.sin(t * 1.1), 62 + (EARY - 62) * z, TURN + .55 * (min(s_, e) - e)), 0, 0, 1.05)])
EARX, EARY, TURN = 301, 158, 1.96   # beside his free ear; how far it is turned when it hangs still
def _bent(fn, a, hip=190, k=.30):   # bent low: the legs stay, every row above the belt slides forward, the whole upper body sinks 4 px
    L = _him(fn, a); o = L.copy()
    for n in 'mse': getattr(o, n)[L.yy < hip] = 0
    for y in range(hip, 90, -1):
        d = round((hip - y) * k); f = np.roll(L.m[y + PAD], d) > 0
        for n in 'mse': getattr(o, n)[y + 4 + PAD][f] = np.roll(getattr(L, n)[y + PAD], d)[f]
    return o
def _face(lid, dx, brow): return lift(wren.phone_front(lid, dx, 0, 'calm', 'calm', 1), 109, -42)

def operator(n, face=-1): return once(_op, n, face)   # n 0..2 = far to near: the Operator's own silhouette, drawn at three sizes, coloured by the depth of the fog. face: -1 the way they go, 1 to him
def _op(n, face):
    import dialop; L = dialop.sil(n, face).copy(); k = L.m == MATS['void']; L.m[k] = MATS[('fog3', 'near', 'near')[n]]; L.s[k] = np.clip((.10, .14, .10)[n] + .45 * L.s[k], .05, .7); q = (L.m > 0) & ~k; L.s[q] *= (.45, .65, .85)[n]; return L
def tight(t, x, y, y0): L = Layer(); k = L.line([(-PAD, y0 + (int(t * 9) % 3 == 0)), (x, y)], 1); L.put(sh(k, 0, -1), 'fog1', .8); L.put(k, 'void', .2); return L   # one straight line, trembling
V, LENS, STOPCAM = 62, 3.8, 1400 - 62 * 5.5   # LENS: how much faster the trunks at the lens slide; speed of the way back; where the camera stands when he falls (about)
LEANH = [(x, y, h, .4, i * 1.9) for i, (x, y, h) in enumerate(((40, 60, 30), (150, 40, 30), (236, 78, 30), (372, 52, 34), (470, 88, 30), (560, 46, 30), (640, 70, 30))) if abs((x - STOPCAM + 60) % 680 - 100 - .29 * y - 138) > 52]   # none of them hangs in front of her while she waits
def lens(x, w=66): return place(once(_lens, w), round(x) - 240, 0)
def _lens(w): L = Layer(); trunk(L, 240, -PAD, H + PAD, w, 'near', 77, .30, -1, 6, roots=False); return L
def rows(items, off, per=680): return [((x + off) % per - 100, *q) for x, *q in items]
def drag(t, cam, x, stage, ox, pose, trunks, face=-1, hand=(70, 292), lean=16):   # everything of the way back: the camera runs left, so the trees slide right
    man = him(*pose, x=x); hx, hy = x + hand[0] - 118, hand[1] + FEET - 363; mid = [((2, 4, 5)[stage], place(operator(stage, face), ox - 240, (-14, -8, -2)[stage]), 0, 0, 1.)]
    img = forest(t, cam, mid=mid + [(3, hangers(Layer(), rows(MIDH, -cam * .55, 560), t, lean), 0, 0, .85)], front=[(tight(t, hx, hy, 152), 0, 0, 1), (man, 0, 0, .82)], near=False, cord=False)
    return over(img, [(hangers(Layer(), rows(LEANH, -cam), t, lean), 0, 0, 1)] + [(lens(q), 0, 0, 1) for q in trunks if -70 < q < W + 70])
def c10_woods(t, T, c):   # behind each trunk that passes the lens she is a little nearer
    ox = 150; tn = (.02 * T, .36 * T, .70 * T, 1.04 * T); st = sum(t > q for q in tn[1:3]); cam = 1400 - V * t
    return drag(t, cam, 330, st, ox - 6 * st, gait('phone_stumble', 1400 - cam), [ox + (t - q) * V * LENS for q in tn[:3]])
def c10_fall(t, T, c):   # he falls; she waits until he is up; then she walks on
    a, b, d = .10 * T, c.on(81) - 1.4, c.on(81) + .55 * (c.off(81) - c.on(81)); cam = STOPCAM - V * (min(t, a) + .5 * min(max(0, t - a), .4)) - V * .8 * max(0, t - d); x = 330 - round(6 * float(ease((t - a) / .3)))
    half = a <= t < a + .2 or b - 1. <= t < b; pose, hand = (gait('phone_stumble', 1400 - cam), (70, 292)) if t < a or t >= d else (('half',), (72, 308)) if half else (('phone_fallen',), (62, 334)) if t < b else (('phone_stand', 'reach'), (67, 297))
    return drag(t, cam, x, 2, 138, pose, [150 + .30 * 5.5 * V * LENS + (STOPCAM - cam) * LENS], -1 if t < a + .6 or t > d - .3 else 0 if t < a + .9 or t > d - .6 else 1, hand, 16 if t < a or t > b else 11)
def c11_cord(t, T, c):   # the same cord, the same place, the same height. Nobody. It turns a little, and waits
    img = compose(woods_parts(662 + round(5 * t), .8, 40)[:3]); img = over(img, [(hangers(Layer(), MIDH, t, dx=8 - round(2 * t)), 0, 0, .8)]); img = fog(img, t + 11, 1., 20)
    return over(img, [(bigcord(240 + 3 * np.sin(t * 1.1), EARY, TURN - 1.2 + 1.2 * float(ease(t / T))), 0, 0, 1.05)])

if __name__ == '__main__':
    import time, film; O = '/tmp/claude-0/s/391580751063/scratchpad/op/pwoods/'
    for n in sys.argv[1:] or [x[0] for x in film.cut if x[1] == 'pwoods']:
        T, a = film.LEN[n], film.S[n]; f = film._mod.setdefault('pwoods', sys.modules['__main__']); q = time.time(); f = [globals()[n](T * (i + .5) / 6, T, film.Ctx(a)) for i in range(6)]; r = time.time(); [globals()[n](T * i / 12, T, film.Ctx(a)) for i in range(12)]; print(n, round(r - q, 1), 's build,', round((time.time() - r) / 12 * 1000), 'ms a frame')
        Image.fromarray(np.vstack([np.hstack(f[i:i + 2]) for i in (0, 2, 4)]).repeat(2, 0).repeat(2, 1)).save(f'{O}{n}.png')
