# The woods and the road of The Operator. For everybody: road(), woods_bg(), woods_parts(), over(). Then every shot of module 'pwoods'.
# Coordinates: feet and road line y 236 (FEET). The woods are endless strips: the camera position (cam, in pixels) may be any number, bigger = further right (away from the box).
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); L_ = os.path.dirname(D); sys.path[:0] = [p for p in (D, L_) if p not in sys.path]; sys.path.append(f'{L_}/01_the_passenger')
_keep = sys.path[:]; import stop as P; sys.path[:] = _keep   # stop.py puts its own folder first: film.py and sound.py exist in both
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

# ---------------------------------------------------------------- Wren, small. x = his middle on the screen
def him(fn, *a, x=240, dy=0): return place(once(_him, fn, *a), x - 240, dy)
def gait(fn, px):   # the pose after px pixels of way: drawn every 2 px, so the shoe on the ground stays where it is. Walk: 52 px for two steps, stumble 60
    n, per = (8, 52) if fn == 'phone_walk' else (6, 60); return fn, int(px % per / 2) * 2 * n / per
def _him(fn, *a):
    if a and isinstance(a[0], float):   # between two of his drawn poses only the legs go on: same drawing, stride a little later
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

# ---------------------------------------------------------------- the shots
def c2_road(t, T, c):   # out of the black: fog, then the road, then the box; on "here" its light is clear and steady
    u = float(ease(t / (.85 * c.word(5, 22)))); return road(t, .62 + .38 * u, round(-7 + 12 * float(ease(t / T))), 1.7 - 1.05 * u)
def c4_walk(t, T, c):
    cam = 40 + 33 * t; k = gait('phone_walk', cam); x = 196
    return forest(t, cam, front=[(him(*k, x=x), 0, 0, .80), (tail(x, int(cam), (112, 283 + (k[1] % 4 < 2))), 0, 0, 1)], red=(104 - .11 * cam, 182, .95))
def c4_behind(t, T, c):   # he stops, looks back; nobody; when he walks on, the fog has taken the red light
    a, b = c.off(25) + .15, c.on(26) + .5; v = 33; cam = 700 + v * min(t, a) + v * max(0, t - b); x = 330; go = t < a or t >= b; k = gait('phone_walk', cam)
    look = c.off(25) + .7 < t < c.on(26) - .1; man = him(*k, x=x) if go else him('phone_stand', 'look' if look else 'right', x=x); lost = 1 - float(ease((t - b) / (.45 * (T - b))))
    return forest(t, cam, front=[(man, 0, 0, .80), (tail(x, int(cam), (112, 283 + (k[1] % 4 < 2)) if go else (107, 284) if look else (111, 284)), 0, 0, 1)], red=(87 - .11 * (cam - 700), 182, .75 * lost), thick=1.15)
NEARH = [(38, 74, 30, .8, 1), (212, 96, 34, -.6, 2), (296, 58, 30, .7, 3), (372, 112, 34, .5, 4.4), (446, 70, 30, -.7, 5.2), (250, 26, 30, .5, 6)]
MIDH = [(x, y, 15, 0, i * 1.7) for i, (x, y) in enumerate(((14, 118), (76, 40), (104, 92), (186, 52), (232, 132), (270, 104), (330, 30), (348, 140), (408, 44), (424, 128), (470, 120)))]
FARH = [(int(x), int(y), 9, 0, i * 1.3) for i, (x, y) in enumerate(zip(np.linspace(-6, 486, 26) + np.random.default_rng(3).integers(-7, 7, 26), np.random.default_rng(4).integers(34, 158, 26)))]
def canopy():   # the boughs they hang from
    L = Layer(); trunk(L, -4, -PAD, H + PAD, 44, 'near', 31, .40, 1, 4, roots=False); trunk(L, 474, -PAD, H + PAD, 34, 'near', 32, .40, -1, -5, roots=False)
    for x, y, a, n, w in ((0, 34, 14, 96, 9), (30, 4, 2, 150, 8), (200, 6, 178, 90, 5), (476, 26, 168, 84, 8), (470, 2, 179, 150, 8), (250, 4, 4, 80, 5)): branch(L, x, y, a, n, w, 'near', n + x, .42, 1)
    foliage(L, [(x, -12 + (x * 13) % 9, 34, 15) for x in range(-10, 500, 34)], 'near', 21, base=.34, amp=.3, dens=.5); return L
def c4_hang(t, T, c):   # near ones first; then he sees the others, then the ones behind those
    up = 34; x = 150; p = round(5 - 10 * float(ease(t / T))); g = float(ease((t - .9) / 1.6)), float(ease((t - 2.8) / 2.2)); pr = woods_parts(300 + p, 1., up)
    img = compose(pr[:2]); img = dissolve(img, over(img, [(hangers(Layer(), FARH, t, dx=round(p * .4)), 0, 0, 1)]), g[1]) if g[1] else img; img = over(img, pr[2:]); img = dissolve(img, over(img, [(hangers(Layer(), MIDH, t, dx=round(p * .7)), 0, 0, .9)]), g[0]) if g[0] else img; img = fog(img, t, .7, 60)
    man = him('phone_stand', 'up' if t > .5 else 'right', x=x, dy=up); return over(fog(over(img, [(man, 0, 0, .82), (place(tail(x, 300), 0, up), 0, 0, 1)]), t + 30, .5, 190), [(hangers(Layer(), NEARH, t, dx=p), 0, 0, 1), (once(canopy), round(p * 1.3), 0, .8)])
def c4_kept(t, T, c):   # close: the one in the middle turns its open side to us while he says it
    p = 5 - 10 * float(ease(t / T)); f = float(ease((t - c.on(30)) / (.8 * (c.off(30) - c.on(30))))); img = compose(woods_parts(520 + p, .8, 40)[:3]); img = over(img, [(hangers(Layer(), FARH, t, dx=round(p * .4)), 0, 0, 1)]); img = over(fog(img, t, .8, 30), [(hangers(Layer(), [(x, y, 40, .5 * (-1) ** i, i * 1.9) for i, (x, y) in enumerate(((52, 60), (182, 118), (318, 40), (352, 128), (446, 84)))], t, dx=round(p)), 0, 0, .8)]); img = fog(img, t + 20, .6, 60)
    L = Layer()
    for x, y, h, k in ((104, 66, 110, 3 + .9 * t), (244, 54, 110, 11 + 5 * f), (404, 24, 110, 9 - .8 * t)): X = round(x + 1.7 * p + 1.5 * np.sin(t * .6 + x)); drop(L, x + 1.7 * p, -PAD, X, y, 'void', 3); stamp(L, once(_handset, h, int(round(k)) % 16, 0, 'metal'), X - h, y - 2)
    return over(img, [(L, 0, 0, 1.05)])
def c4_empty(t, T, c):
    cut_ = c.off(31) + .45
    if t < cut_:   # he comes along bent low; one cord ends at the height of his face, and nothing is on it
        d = min(1, t / (c.on(31) - .3)); cam = 420 + 58 * d; k = gait('phone_walk', cam); x = 206; L = Layer(); hx = round(286 + 58 * (1 - d) + 1.4 * np.sin(t * .9)); hy = 141; drop(L, hx, -PAD, hx, hy, 'void', 2); cord_end(L, hx, hy, t * .8)
        man = place(once(_bent, *k) if d < 1 else once(_bent, 'phone_stand', 'right'), x - 240, 0); L2 = hangers(Layer(), [(q[0] + 58 * (1 - d), *q[1:]) for q in ((58, 62, 30, .6, 1), (400, 84, 30, -.5, 3), (452, 50, 30, .5, 5))], t)
        return over(forest(t, cam, mid=[(4, hangers(Layer(), [q for q in MIDH if q[0] != 232], t, dx=round(40 * (1 - d))), 0, 0, .85)], front=[(man, 0, 0, .82), (tail(x + 10, int(cam)), 0, 4, 1), (L, 0, 0, 1)]), [(L2, 0, 0, 1)])
    s_ = t - cut_; e = c.on(32) - cut_; q = float(ease((s_ - .5) / .9)); z = float(ease((s_ - 1.5) / max(1., e - 2.1)))   # close: he goes down; the cord follows him, slowly, and stops
    img = compose(woods_parts(640, .8, 40)[:3]); img = over(img, [(hangers(Layer(), MIDH, t, dx=8), 0, 0, .8)]); img = fog(img, t, .9, 20); y = round(26 * q); look = 0 if s_ < 1.3 else 3; lid = 'calm'
    if s_ > e + 1.1: look = 0
    if (s_ + .3) % 3.1 < .12: lid = 'shut'
    L = Layer(); X = round(337 + 1.2 * np.sin(t * .8)); Y = 104 + round(28 * z); drop(L, 337, -PAD, X, Y, 'metal', 4); cord_end(L, X + 1, Y + 6, t * .7, 2); face = once(_face, lid, look, 'fear' if s_ > e else 'calm'); k = L.line(wren.crv([(193, 198 + y), (190, 222 + y), (194, 250 + y), (188, 292)], False), 2); L.put(sh(k, -1, 0) & ~k, 'fog1', .8); L.put(k, 'void', .4); return over(img, [(face, 0, y - 22, .86), (L, 0, 0, 1)])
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
def c11_empty(t, T, c):   # it turns, and when he has said it, it hangs still
    e = c.off(84); u = t if t < e else e + 1.2 * (1 - np.exp(-(t - e) / 1.2)); p = round(4 - 8 * float(ease(t / T))); img = compose(woods_parts(760 + p, .85, 40)[:4]); img = over(img, [(hangers(Layer(), FARH[::2], t), 0, 0, .9), (hangers(Layer(), [q for q in MIDH if abs(q[0] - 240) > 40], t, dx=p), 0, 0, .8)]); img = fog(img, t, 1., 40)
    L = Layer(); X = round(240 + 2.2 * np.sin(u * .7)); drop(L, 240, -PAD, X, 122, 'metal', 6); cord_end(L, X + 2, 142, u * .9, 3); return over(img, [(hangers(Layer(), [(74, 40, 34, .5, 2), (404, 66, 34, -.5, 4)], t, dx=round(1.5 * p)), 0, 0, .9), (L, 0, 0, 1.1)])

if __name__ == '__main__':
    import time, film; O = '/tmp/claude-0/s/391580751063/scratchpad/op/pwoods/'
    for n in sys.argv[1:] or [x[0] for x in film.cut if x[1] == 'pwoods']:
        T, a = film.LEN[n], film.S[n]; f = film._mod.setdefault('pwoods', sys.modules['__main__']); q = time.time(); f = [globals()[n](T * (i + .5) / 6, T, film.Ctx(a)) for i in range(6)]; r = time.time(); [globals()[n](T * i / 12, T, film.Ctx(a)) for i in range(12)]; print(n, round(r - q, 1), 's build,', round((time.time() - r) / 12 * 1000), 'ms a frame')
        Image.fromarray(np.vstack([np.hstack(f[i:i + 2]) for i in (0, 2, 4)]).repeat(2, 0).repeat(2, 1)).save(f'{O}{n}.png')
