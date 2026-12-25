# The last two pictures: the newcomer goes home on an ordinary blue bus; Wren walks on, up the road that only goes one way.
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
import wide, wren, bus, newcomer
from wren import S, grow, part, tone, step, ink, ease
from bus import rr, stamp, blank
from counter_wide import once, _px

def drift(img, t, col, a, y0, y1, seed=5, n=5):   # slow banks of fog between the rows y0 and y1, in hard steps, moved by whole pixels
    b = once('drift', lambda s: np.hstack([(lambda q, f: np.where(np.arange(540)[None] < 120, q[:, :540] * f + q[:, 540:] * (1 - f), q[:, :540]))(np.repeat(blobs((H // 3, 1080), s, 90, 3)[:, :1080], 3, 0), np.clip(np.arange(540) / 120, 0, 1)[None])] * 2), seed)
    x, x2 = int(t * 6) % 540, int(t * 4) % 540; m = np.maximum(b[:, x:x + W], b[:, 540 - x2:540 - x2 + W]) * .8 + .35; m = np.clip(m, 0, 1) * np.clip((YY - y0) / 30, 0, 1) * np.clip((y1 - YY) / 40, 0, 1) * a
    return (img + (np.array(col) - img) * (np.floor(m * n + BAYER * .95) / n)[..., None]).astype(np.uint8)
def snowfall(img, t, seed=3, k=1.):   # three depths: far dust, flakes, a few big ones close to us
    r = np.random.default_rng(seed)
    for n, v, sway, c, pts in ((110, 15, 3, (120, 142, 158), ((0, 0),)), (46, 27, 6, (176, 190, 198), ((0, 0),)), (13, 46, 11, (222, 228, 228), ((0, 0), (1, 0), (0, 1), (1, 1)))):
        n = int(n * k); x0, y0, p, q = r.uniform(0, W, n), r.uniform(0, H, n), r.uniform(0, 6.28, n), r.uniform(.75, 1.25, n); x = (x0 + sway * np.sin(t * 1.3 * q + p) - 4 * t) % W; y = (y0 + v * q * t) % H
        for a, b in pts: _px(img, x + a, y + b, c, .85)
    return img
def over(img, parts):   # layers in front of a finished picture
    m = Layer.__new__(Layer); k = np.zeros((H, W), bool); a = compose(parts)
    for L, dx, dy, _ in parts: k |= sh(L.m, int(dx), int(dy))[PAD:PAD + H, PAD:PAD + W] > 0
    return np.where(k[..., None], a, img)

# ================================================================ the road
VX, VY = 135, 186                                # where it disappears
A, R_, N, HIGH = 166, .175, 8, .66               # his first step stands A rows below the horizon; every step is R_ of that distance; N steps; his height as a share of the rows below the horizon
WALK, LIGHT, STILL = .66, .56, .70               # shares of T: he goes on until, the red light comes on, he stands still
RED = (157, 182)
row = lambda n: VY + A / (1 + n * R_)            # screen row of a point n steps up the road
FOG = (92, 122, 142)
@cached
def r_sky():
    L = Layer(); d = np.hypot((L.xx - VX) / 1.1, L.yy - VY); L.put(L.m == 0, 'sky', np.clip(.86 - .0031 * d + .08 * blobs(L.m.shape, 3, 46, 3), .10, .95)); return L
def bare(L, x, y0, w, mat, seed, shade, arms, snow):   # a bare trunk that leaves the picture at the top; arms = [(row, angle, length)]
    M = L.m.copy(); L.m[:] = 0; trunk(L, x, -PAD, y0, w, mat, seed, shade, -1 if x > VX else 1, np.random.default_rng(seed).integers(-6, 7))
    for j, (y, a, n) in enumerate(arms): branch(L, x, y, a, n, max(1, w * .28), mat, seed + j, shade - .03, 4 if w > 9 else 3)
    k = L.m > 0
    if snow: q = k & ~sh(k, 0, 1) & (blobs(L.m.shape, seed, 5, 1) > -.5); q |= k & (sh(k, 1 if x < VX else -1, 0) == 0) & (blobs(L.m.shape, seed + 1, 12, 2) > .25) & (L.yy > 40); L.put(q, 'sky', snow)   # snow lies on the branches and sticks to one side of the bark
    z = L.m == 0; L.m[z] = M[z]; return L
@cached
def r_trees(d):   # three depths on both sides: thin grey spruces far off, then trunks; every one is bigger and further from the middle the nearer it stands
    L = Layer(); r = np.random.default_rng((31, 8, 77)[d])
    if d == 0:
        L.put((L.yy > VY - 2) & (np.abs(L.xx - VX) > 5), 'fog1', .60)
        for q in np.linspace(5, 30, 22):
            for sd in (-1, 1): x = VX + sd * (q * 1.15 + 3 + r.uniform(0, 70 - q)); h = q * 3.1 + r.uniform(16, 40); conifer(L, int(x), int(VY + q * .8), int(h), int(h * .34), 'fog1', int(r.integers(1e6)), .52 - .006 * q)
    if d == 1:
        for q, o in [(q, o) for q in np.linspace(22, 56, 8) for o in (0, 34 + q * .4, 78)]:
            for sd in (-1, 1):
                x = VX + sd * (q * 1.12 + o + r.uniform(2, 14)); h = q * 5 + r.uniform(0, 26)
                if r.random() < .5: conifer(L, int(x + sd * 14), int(VY + q), int(h * .8), int(h * .25), 'fog2', int(r.integers(1e6)), .42)
                bare(L, x, int(VY + q), q * .15, 'fog2', int(r.integers(1e6)), .42, [(VY + q - h * f, 90 - sd * -1 * r.uniform(30, 65) * o, q * .55) for f, o in ((.45, 1), (.62, -1), (.78, 1))], .56)
    if d == 2:
        for q, o in ((66, 6), (70, 60), (92, 4), (98, 44)):
            for sd in (-1, 1): x = VX + sd * (q * 1.02 + o + r.uniform(0, 7)); bare(L, x, int(VY + q), q * .17, 'fog3', int(r.integers(1e6)), .30, [(int(r.integers(90, 150)), 90 + sd * r.uniform(35, 60), q * .5), (int(r.integers(30, 80)), 90 + sd * r.uniform(30, 62), q * .55), (int(r.integers(10, 60)), 90 - sd * r.uniform(30, 60), q * .4)], .52)
    if d:   # undergrowth and drifts round the feet of the trunks, so that no trunk ends in a line
        for q in np.linspace((22, 62)[d - 1], (60, 118)[d - 1], (14, 12)[d - 1]):
            for sd in (-1, 1):
                for x in np.arange(VX + sd * q * 1.14, VX + sd * 170, sd * q * .42): x += r.uniform(-4, 4); h = q * r.uniform(.05, .12); k = L.ell(x, VY + q * 1.04, q * .30, h) & (L.yy <= VY + q * 1.04); d == 1 and (L.put(k, 'sky', .52), L.put(k & ~sh(k, 0, 1), 'sky', .66)); r.random() < .5 and tufts(L, x - q * .12, x + q * .12, VY + q, ('fog2', 'fog3')[d - 1], int(r.integers(1e6)), 1, 4 + int(q * .2), .30, 4)
    L.add(L.m > 0, np.clip((L.yy - (90, 110, 150)[d]) / 110, 0, 1) * (.24, .17, .08)[d]); return L
@cached
def r_ground():   # snow, two wet wheel tracks, banks of ploughed snow; every shape runs to the same point
    L = Layer(); q = L.yy - VY; u = (L.xx - VX) / np.maximum(q, 1); g = streaks(L.m.shape, 6, 3, 14); b = blobs(L.m.shape, 4, 22, 2); wob = .012 * np.sin(170 / np.maximum(q, 4) * 4.) + .010 * g
    k = q > 1; L.put(k, 'white', np.clip(.44 - .0006 * q + .035 * g + .05 * b, 0, 1))
    road = k & (np.abs(u) < .80); L.put(road, 'white', np.clip(.47 - .0004 * q + .03 * g + .05 * b, 0, 1))
    sl = streaks(L.m.shape, 61, 2, 9) * .5 + blobs(L.m.shape, 62, 13, 2)   # slush
    for c, w in ((-.40, .085), (.40, .085)):   # wheel tracks: black wet road between ragged slush, here and there the pale sky in it
        o = np.abs(u - c + wob + .03 * sl * np.clip(q / 60, 0, 1)); t = k & (o < w) & (sl > -1.05); L.put(k & (o < w + .06) & ~t, 'white', np.clip(.30 + .04 * g, 0, 1)); L.put(t, 'road', np.clip(.42 - .0010 * q + .06 * g, 0, 1)); L.put(t & (o < w * .7) & (sl + .004 * (90 - q) > .12), 'white', np.clip(.46 - .0006 * q + .05 * g, .1, 1)); e = t & ~sh(t, 0, 1); L.s[e] = .10
    for sd in (-1, 1):   # the bank: a lit crown, a blue foot
        o = sd * u + .02 * np.sin(q * .21) + .03 * b; t = k & (o > .80) & (o < .98); L.put(t, 'white', np.clip(.62 - .0005 * q - 1.1 * (o - .80) * (1 if sd > 0 else .5), .1, 1)); L.put(k & (o > .77) & (o <= .80) & (b + g * .3 > -.2), 'white', .30)
        L.add(k & (o > .98) & (g * .5 + b > .55), -.12)
    r = np.random.default_rng(12)
    for _ in range(150):   # dead grass that comes through the snow
        d_ = 6 + 250 * r.random() ** 1.6; sd = r.choice([-1, 1]); x = VX + sd * d_ * r.uniform(.92, 1.9); n = max(1, d_ * .055)
        if -PAD < x < W + PAD:
            for _ in range(3): L.put(L.line([(x, VY + d_), (x + r.uniform(-n, n) * .6, VY + d_ - n * r.uniform(.6, 1.6))], 1), 'grass' if d_ > 30 else 'fog2', r.uniform(.2, .42))
    return L
@cached
def r_front():   # the two black trunks we look out between, their branches over the road, snow on them
    L = Layer()
    for x, w, sd, sm in ((-2, 42, 1, 71), (271, 48, -1, 72)):
        bare(L, x, H + PAD + 8, w, 'near', sm, .30, [(118, 90 - sd * 42, 74), (52, 90 - sd * 58, 84), (12, 90 - sd * 70, 60)], .40)
    tufts(L, -PAD, 78, lambda x: 486 + max(0, x - 20) * .25, 'near', 14, 12, 40, .30); tufts(L, 192, W + PAD, lambda x: 486 + max(0, 250 - x) * .25, 'near', 15, 12, 40, .30); return L
def r_back():   # everything that never moves, lit and fogged once
    y = np.clip(1 - np.abs(YY - VY - 6) / 74, 0, 1); img = compose([(r_sky(), 0, 0, 1), (r_trees(0), 0, 0, 1)])
    haze = lambda i, a: (i + (np.array(FOG) - i) * (np.floor(y * a * 7 + BAYER * .95) / 7)[..., None]).astype(np.uint8)
    snow = over(img, [(r_ground(), 0, 0, .92 + lamp(VX, VY, 200, .34, 1.2, .8))]); low = YY > VY + 1; img = haze(img, .50); img[low] = np.clip(snow[low] * np.array((.80, .98, 1.18)), 0, 255).astype(np.uint8)
    e = np.floor(np.clip(1 - (YY - VY) / 52, 0, 1) ** 1.3 * .92 * 8 + BAYER * .95) / 8 * low; img = (img + (np.array(FOG) * .92 - img) * e[..., None]).astype(np.uint8); return haze(over(haze(over(img, [(r_trees(1), 0, 0, 1)]), .36), [(r_trees(2), 0, 0, 1)]), .16)

SUB = 6   # drawings a step
def body(j):   # drawing j of the walk -> (row of the ground point, size, left foot, right foot, arm swing, bob); j may run past the last step: he stands
    n, f = min(divmod(j, SUB), (N, 0)); f = f / SUB; last = n == N - 1; z = N - 1 if n >= N else n - .58 + (f if not last else f * (1.08 - .5 * f)); G = row(z); s = HIGH * (G - VY) / 122; feet = [None, None]
    if n >= N: return G, s, (0, 0, 0), (0, 0, 0), 0., 0
    feet[n % 2] = (row(n) - G, 0, 0); k = float(np.clip((f - .10) / .82, 0, 1)); a = n - 1 + (1 if last else 2) * float(ease(k)); up_ = np.sin(np.pi * k) ** .8 * (4 if last else 8)
    feet[1 - n % 2] = (row(a) - G, 0 if k in (0, 1) else round(up_, 2), 0. if k == 1 else round(max(.25 * (f < .1), 1 - 1.25 * k) if f else .35, 2)); w = (1 - 2 * f) if not last else (1 - f) ** 2
    return G, s, *feet, round(w if n % 2 == 0 else -w, 2), 1 if f < .3 and s > .4 else 0
def prints(img, n):   # what he leaves in the snow, one print a step, also those from before the picture began
    for i in range(-3, n):
        q = row(i) - VY; s = q / A; x = VX + (-1 if i % 2 == 0 else 1) * 6.6 * .9 * s; k = ((XX - x) / (5.2 * s)) ** 2 + ((YY - VY - q + 2 * s) / (3.4 * s)) ** 2 <= 1
        img[k] = (img[k] * .62).astype(np.uint8); e = k & ~sh(k, 0, -1); img[e] = np.minimum(255, img[e] * 1.9).astype(np.uint8)
    return img
def road(t, T):
    u = t / T; j = min(N * SUB, 2 + int(u / WALK * (N * SUB - 2))); G, s, l, r, w, bob = body(j); stands = u > STILL; n = min(N, j // SUB)
    img = once('r_back', r_back).copy(); prints(img, n)
    on = float(ease((u - LIGHT) / .05)) * (1 + .06 * np.sin(t * 2.4)); img = drift(img, t, FOG, .42, VY - 60, VY + 62)
    if on > 0:   # one small light in the fog, and what the wet road makes of it
        x, y = RED; img = bloom(img, x, y, 28, (190, 36, 30), .38 * on, 5); img = bloom(img, x, y, 9, (255, 74, 44), .62 * on, 3)
        for c in (-.40, .40): k = np.clip(1 - np.abs((XX - VX) - c * (YY - VY)) / np.maximum(1.5, (YY - VY) * .06), 0, 1) * np.clip(1 - (YY - VY) / 95, 0, 1) * (YY > VY + 5) * on; img = (img + (np.array((204, 56, 42)) - img) * (np.floor(k * 4 + BAYER * .9) / 4 * .5)[..., None]).astype(np.uint8)
        img[y - 1:y + 2, x - 1:x + 1] = (img[y - 1:y + 2, x - 1:x + 1] * (1 - min(1, on)) + np.array((255, 122, 78)) * min(1, on)).astype(np.uint8)
    g = int(np.floor(G)); k = ((XX - VX) / (15 * s)) ** 2 + ((YY - G + 2 * s) / (4.5 * s)) ** 2 <= 1; img[k] = (img[k] * .55).astype(np.uint8)
    far = .30 * min(1, u / WALK); base = img.copy(); img = base.astype(np.float32); near = float(np.clip((s - .56) / .30, 0, 1)); mid = float(np.clip((s - .42) / .12, 0, 1))
    for d, w8 in ((1., near), (.5, (1 - near) * mid), (.4, (1 - near) * (1 - mid))):   # the fine lines fade with the distance instead of switching off
        if w8 <= 0: continue
        o = blank(); stamp(o, wren.back_walk(round(s, 3), tuple(l), tuple(r), w, round(G - g, 2), bob, d), VX - wren.BX, g - wren.BY); me = compose([(o, 0, 0, 1.06 - .10 * u)]); k = o.m[PAD:PAD + H, PAD:PAD + W] > 0; img[k] += w8 * (me[k] * (1 - far) + np.array(FOG) * far * .8 - base[k])
    img = np.clip(img + .5, 0, 255).astype(np.uint8)
    if stands: b = ((t - STILL * T) % 2.6) / 1.5; b < 1 and _puff(img, VX + 9 * s, G - 92 * s - 10 * b, b)
    f, m = once('r_near', _near); img[m] = f[m]; return snowfall(img, t)
def _near(): q = r_front(); return compose([(q, 0, 0, 1)]), q.m[PAD:PAD + H, PAD:PAD + W] > 0
def _puff(img, x, y, b): k = np.clip(1.2 - np.hypot(XX - x - 4 * b, (YY - y) * 1.3) / (2 + 4 * b), 0, 1) * .5 * min(1, b * 5) * (1 - b); k = np.floor(k * 4 + BAYER * .8) / 4; img[:] = (img + (np.array((190, 206, 212)) - img) * k[..., None]).astype(np.uint8)

# ================================================================ the way home
LEN, TOP, SKIRT, TYRE = 440, 180, 372, 386       # the friendly bus: length, roof, bottom of the body, tyres on the road. x 0 = its nose, it drives to the LEFT
DOOR, SILL, FLOOR = (52, 98), 362, 349           # door left / right, the outer step, the floor inside
WINS = [(108 + 64 * i, 208, 56, 78) for i in range(5)]; WHEELS = (140, 356)
STOP, GONE = 46, 134                             # nose while it stands; how far it gets before the cut
IN, SHUT, SEATED, OFF = .20, (.28, .38), .405, .47   # shares of T, also for the sound: both boots on the bus floor, the door folds shut, she sits, the bus moves off
def rider(L, clip, x, y, skin, hair, coat, kind=''):   # somebody on the way home: bare head, warm light. x middle, y chin
    o = Layer(w=LEN + 12); k = part(o, o.poly([(x - 19, y + 40), (x - 17, y + 12), (x - 7, y + 4), (x + 7, y + 4), (x + 17, y + 12), (x + 19, y + 40)]), *coat); tone(o, k & (o.xx < x - 8), coat[1] + 1); step(o, k & (np.abs(o.xx - x) < 1), -2)
    if kind == 'bun': part(o, o.ell(x + 3, y - 27, 5, 4.5), *hair)
    part(o, rr(o, x - 12, y - 25, 24, 22, 9), *hair); part(o, o.rect(x - 4, y - 2, 8, 7), 'skin', skin - 2); f = part(o, rr(o, x - 9, y - 19, 18, 20, 7), 'skin', skin); tone(o, f & (o.xx > x + 5), skin - 1)
    k = o.poly([(x - 11, y - 12), (x - 11, y - 22), (x - 4, y - 26), (x + 6, y - 25), (x + 11, y - 20), (x + 11, y - 12), (x + 7, y - 17), (x - 3, y - 18), (x - 8, y - 16)]); o.put(k, hair[0], S(hair[1])); tone(o, k & ~sh(k, 1, 1), hair[1] + 1)
    if kind == 'beard': k = o.poly([(x - 9, y - 8), (x - 3, y - 5), (x + 3, y - 5), (x + 9, y - 8), (x + 7, y + 3), (x, y + 6), (x - 7, y + 3)]); o.put(k, hair[0], S(hair[1]))
    for sd in (-1, 1):
        if kind in ('beard', 'bun'): o.put(o.rect(x + sd * 4 - 1, y - 9, 3, 1), 'skin', S(1))   # asleep, or smiling with shut eyes
        else: o.put(o.rect(x + sd * 4 - 1, y - 11, 2, 3), 'void', S(2))
        kind == 'beard' or o.put(o.rect(x + sd * 6 - 1, y - 6, 2, 1), 'plum', S(6))
    o.put(o.rect(x - 2, y - 4, 5, 1), 'skin', S(1)); kind != 'beard' and o.put(o.rect(x - 3, y - 5, 1, 1) | o.rect(x + 3, y - 5, 1, 1), 'skin', S(1))
    k = (o.m > 0) & clip; L.m[k], L.s[k], L.e[k] = o.m[k], o.s[k], o.s[k] * .94
def dog(L, clip, x, y):   # somebody's dog looks out: the only one who looks at us
    o = Layer(w=LEN + 12)
    for sd in (-1, 1): part(o, o.poly([(x + sd * 7, y - 17), (x + sd * 13, y - 13), (x + sd * 13, y - 2), (x + sd * 9, y - 4)]), 'wood', 3)
    part(o, rr(o, x - 11, y - 3, 22, 40, 7), 'wood', 5); part(o, rr(o, x - 9, y - 19, 18, 18, 7), 'wood', 6); k = part(o, rr(o, x - 5, y - 10, 10, 10, 4), 'paper', 6); o.put(o.rect(x - 2, y - 10, 4, 3), 'void', S(2)); o.put(o.rect(x - 1, y - 3, 3, 3), 'red', S(6)); o.put(o.rect(x - 9, y, 18, 3), 'red', S(5))
    for sd in (-1, 1): o.put(o.rect(x + sd * 5 - 1, y - 13, 2, 3), 'void', S(2)); o.put(o.rect(x + sd * 5, y - 13, 1, 1), 'white', S(7))
    k = (o.m > 0) & clip; L.m[k], L.s[k], L.e[k] = o.m[k], o.s[k], o.s[k] * .94
def glass(L, i): x, y, w, h = WINS[i]; return rr(L, x, y, w, h, 7)
@cached
def blue():   # an ordinary bus: box shape, big windows, warm light, people. The door stands open; leaves() are laid over it
    L = Layer(w=LEN + 12); sp = L.m.shape; st, g = blobs(sp, 3, 26, 2), streaks(sp, 1, 8, 30); B = rr(L, 0, TOP, LEN, SKIRT - TOP, 13) | L.rect(2, 330, LEN - 4, SKIRT - 330)
    L.put(L.rect(14, SKIRT - 4, LEN - 28, 12), 'void', S(2)); L.put(B, 'sky', np.clip(.72 - .0010 * (L.yy - 280) + .03 * st + .015 * g, 0, 1)); L.put(B & (L.yy > 352), 'sky', S(3)); L.put(B & (L.yy > 352) & (L.yy < 355), 'sky', S(2))
    k = B & (L.yy < 198); L.put(k, 'white', np.clip(.80 - .012 * (L.yy - TOP) + .03 * st, 0, 1)); L.put(B & (L.yy >= 198) & (L.yy < 200), 'sky', S(2))
    k = B & (L.yy > 296) & (L.yy < 306); L.put(k, 'white', S(6)); L.put(k & (L.yy > 303), 'white', S(5)); L.put(B & (L.yy > 308) & (L.yy < 311), 'glow', S(3))   # cream band, thin yellow line
    for x in (104, 168, 232, 296, 360, 424): L.add(B & L.rect(x, 311, 1, 60), -.13); L.add(B & L.rect(x + 1, 311, 1, 60), .07)
    # snow on the roof, two hatches
    k = L.rect(150, TOP - 5, 40, 6) | L.rect(300, TOP - 4, 30, 5); L.put(k, 'metal', S(4)); h = TOP + 1 - 3 * np.clip(blobs(sp, 9, 17, 2)[TOP + PAD] + .9, 0, 1.6); k = (L.yy > h - 1) & (L.yy < TOP + 4 + 2 * np.sin(L.xx / 7)) & (L.xx > 9) & (L.xx < LEN - 9); L.put(k, 'white', S(6)); L.put(k & ~sh(k, 0, 1), 'white', S(7))
    # cab: windscreen from the side, its driver
    def room(k, seed):
        o = grow(grow(k)); L.put(o, 'void', S(3)); v = np.clip(.72 - .0022 * (L.yy - 208), 0, 1); L.put(k, 'glow', v, v * .95); L.put(k & (L.yy < 215), 'paper', .80, .78); L.put(k & (L.yy == 215), 'wood', S(4), .45)
        for x in range(-6, LEN, 46): q = k & rr(L, x + 12, 226, 30, 34, 4); L.put(q, 'fog1', S(5), S(5)); L.put(q & (L.yy > 246), 'fog1', S(4), S(4)); L.put(q & ~sh(q, 0, 1), 'wood', S(4), .4)   # the grey morning through the far windows
    cab = L.poly([(13, 208), (45, 208), (45, 286), (6, 286), (6, 262)]); room(cab, 1); rider(L, cab, 30, 262, 5, ('white', 5), ('jean', 5)); L.put(cab & (L.line([(9, 284), (17, 266)], 2)), 'void', S(4), .3); L.put(cab & L.line([(13, 270), (20, 274)], 2), 'skin', S(6), .75)
    for i in range(5): room(glass(L, i), i)
    for i in range(5):   # seats, poles with yellow grips
        x, y, w, h = WINS[i]; k = glass(L, i)
        for sx in (4, 32): q = k & rr(L, x + sx, y + 42, 22, 40, 6); L.put(q, 'jean', S(5), S(4)); L.put(q & ~sh(q, 0, 2), 'jean', S(6), S(6)); L.put(q & (L.yy > y + 55) & ((L.xx + L.yy).astype(int) % 6 == 0), 'jean', S(6), S(5))
        L.put(k & L.rect(x + 28, y, 2, 78), 'glow', S(3), .46); L.put(k & L.rect(x + 10, y + 1, 30, 3), 'glow', S(7), .97)
    k = glass(L, 1); rider(L, k, 172 + 15, 262, 6, ('white', 6), ('plum', 4), 'bun'); rider(L, k, 172 + 42, 268, 5, ('wood', 3), ('leaf', 4)); k = glass(L, 2); rider(L, k, 236 + 40, 264, 4, ('coat', 4), ('wood', 5), 'beard'); dog(L, k, 236 + 15, 262)
    k = glass(L, 3); rider(L, k, 300 + 18, 263, 6, ('plum', 4), ('fog1', 5)); k = glass(L, 4); rider(L, k, 364 + 30, 263, 5, ('coat', 3), ('red', 5))
    for i in list(range(5)) + [5]:   # shine, sill with a little snow
        k = cab if i == 5 else glass(L, i); x = 4 if i == 5 else WINS[i][0]; u = (L.xx - x) + (L.yy - 208) * .7; q = k & (((u > 46) & (u < 52)) | ((u > 55) & (u < 57))); L.e[q] = np.minimum(.97, L.e[q] + .13); e = grow(k) & ~k & sh(k, 0, 1); L.put(e, 'white', S(6)); L.put(sh(e, 0, 1), 'white', S(5))
    # the open door
    a, b = DOOR; q = rr(L, a - 3, 200, b - a + 6, SILL + 6 - 200, 4); L.put(q, 'void', S(4)); k = L.rect(a, 203, b - a, SILL - 203); v = np.clip(.86 - .0024 * (L.yy - 203), 0, 1); L.put(k, 'glow', v, v * .97); L.put(k & (L.yy < 209), 'paper', S(7), .9); q = rr(L, a + 12, 226, 24, 40, 3); L.put(q, 'fog1', S(5), S(5)); L.put(q & (L.yy > 246), 'fog1', S(4), S(4))
    L.put(k & (L.yy > 292), 'wood', S(5), .62); L.put(k & (L.yy >= FLOOR), 'metal', S(4), .45); L.put(L.rect(a, FLOOR, b - a, 2), 'glow', S(4), .62); L.put(L.rect(a, SILL, b - a, 5), 'metal', S(3), .3); L.put(L.rect(a, SILL, b - a, 2), 'glow', S(3), .5); L.put(L.rect(a + 5, 209, 2, FLOOR - 209), 'glow', S(3), .5)
    # sign over the door, the big 7, lamps, bumpers, mirror, wheel arches
    q = rr(L, a - 5, 183, b - a + 10, 14, 2); L.put(q, 'void', S(3)); L.text(a - 1, 184, '7', 'glow', S(5), 8, True, glow=.8); L.text(a + 12, 184, 'TOWN', 'glow', S(5), 8, glow=.8)
    q = rr(L, 178, 314, 30, 32, 6); L.put(q, 'white', S(6)); L.text(183, 312, '7', 'sky', S(3), 24, True); L.text(216, 320, 'TOWN BUS', 'white', S(6), 16)
    k = L.ell(7, 336, 7, 8); L.put(grow(k), 'void', S(3)); L.put(k, 'glow', S(7), .97); L.put(rr(L, 3, 318, 8, 5, 2), 'eye', S(5), .7); q = rr(L, -4, 354, 52, 9, 3); L.put(q, 'metal', S(5)); L.put(q & (L.yy < 356), 'metal', S(6)); q = rr(L, LEN - 40, 354, 44, 9, 3); L.put(q, 'metal', S(5)); L.put(rr(L, LEN - 7, 318, 6, 18, 2), 'eye', S(5), .7)
    L.put(L.line([(10, 214), (-3, 216)], 2), 'void', S(5)); q = rr(L, -9, 214, 8, 22, 3); L.put(q, 'metal', S(3)); L.rim(q, -1, -1)
    for x in WHEELS: q = L.ell(x, 364, 31, 31) & (L.yy < SKIRT); L.put(q, 'sky', S(2)); L.put(q & ~sh(q, 0, 2), 'sky', S(6)); L.put(L.ell(x, 364, 28, 29) & (L.yy < SKIRT + 2), 'void', S(2))
    k = B & ~sh(B, 1, 0); L.s[k] = np.clip(L.s[k] + .12, 0, 1); return ink(L)
@cached
def leaves(d):   # the two glass leaves of the door: 0 shut .. 4 folded away
    L = Layer(w=LEN + 12); a, b = DOOR; w = (23, 19, 14, 9, 5)[d]
    for x in (a, b - w):
        q = L.rect(x, 203, w, SILL - 203); L.put(q, 'sky', S(5)); L.put(q & ~sh(q, 1, 0), 'sky', S(6)); L.put(q & ~sh(q, -1, 0), 'void', S(3))
        if w > 8: k = rr(L, x + 3, 209, w - 6, 132, 3); L.m[k] = 0; e = grow(k) & ~k; L.put(e, 'void', S(3)); L.put(L.rect(x + 3, 280, w - 6, 2), 'glow', S(3), .5)
    return L
@cached
def hub(i):   # Part 1's turning wheel with a grey hub, a size smaller than its arch
    L = bus.wheel(i).copy(); k = L.m == MATS['red']; L.m[k] = MATS['metal']; L.s[k] = np.clip(L.s[k] + .06, 0, 1); L.m[L.m == MATS['wood2']] = MATS['metal']; return L

# ---- she gets on: seen from behind, her face in her phone
CW, CH, CX, CY = 100, 170, 50, 146   # small canvas; the soles stand on (CX, CY)
def her_back(lf, rf, bob=0):   # lf, rf = how many pixels each boot is above the lower one's ground
    L = Layer(w=CW, h=CH); x, y0 = CX, CY - bob; Y = lambda v: y0 + v
    for sd, f in sorted(((-1, lf), (1, rf)), key=lambda q: -q[1]):
        kx = x + sd * 7; k = part(L, L.poly([(kx - 5, Y(-38)), (kx + 5, Y(-38)), (kx + 4, CY - f - 14), (kx - 4, CY - f - 14)]), 'coat', 5); tone(L, k & (L.xx > kx), 4); newcomer.boot(L, kx, CY - f, 11, 17, sd); k = part(L, L.rect(kx - 5, CY - f - 20, 10, 4), 'glow', 2); tone(L, k & (L.xx < kx - 1), 3)
    k = part(L, L.poly([(x - 13, Y(-50)), (x + 13, Y(-50)), (x + 16, Y(-28)), (x, Y(-26)), (x - 16, Y(-28))]), 'jean', 3); tone(L, k & (L.xx < x - 3), 4); [step(L, k & L.line([(x + a, Y(-46)), (x + a * 1.25, Y(-27))], 1), -1) for a in (-9, -3, 4, 10)]
    k = part(L, L.poly([(x + 10, Y(-81)), (x + 15, Y(-78)), (x + 20, Y(-63)), (x + 20, Y(-48)), (x + 13, Y(-47)), (x + 12, Y(-64))]), 'metal', 3); newcomer.puffer(L, k, x + 16, 3, Y(-82), 7, .5); part(L, L.ell(x + 17, Y(-43), 3.4, 4), 'skin', 4)
    part(L, L.line([(x + 13, Y(-27)), (x + 16, Y(-41))], 1) | L.line([(x + 24, Y(-27)), (x + 18, Y(-41))], 1), 'paper', 4); newcomer.tote(L, x + 10, Y(-27), 17, 19, False)
    k = part(L, L.poly([(x - 13, Y(-80)), (x - 7, Y(-85)), (x + 7, Y(-85)), (x + 13, Y(-80)), (x + 15, Y(-62)), (x + 15, Y(-44)), (x, Y(-42)), (x - 15, Y(-44)), (x - 15, Y(-62))]), 'metal', 4); newcomer.puffer(L, k, x, np.where(L.xx < x - 5, 4, 3), Y(-83), 8)
    k = part(L, L.poly([(x - 11, Y(-86)), (x + 11, Y(-86)), (x + 9, Y(-74)), (x, Y(-69)), (x - 9, Y(-74))]), 'plum', 4); tone(L, k & (L.xx < x - 3), 5)   # hood of the hoodie
    k = part(L, L.poly([(x - 11, Y(-81)), (x - 16, Y(-79)), (x - 23, Y(-68)), (x - 28, Y(-79)), (x - 23, Y(-84)), (x - 17, Y(-76))]), 'metal', 4); newcomer.puffer(L, k, x - 20, 4, Y(-84), 6, .5)   # arm folded up, the phone beside her head
    k = part(L, rr(L, x - 31, Y(-100), 11, 18, 2), 'plum', 2); q = rr(L, x - 30, Y(-98), 9, 14, 1); L.put(q, 'white', S(7), .97); [L.put(q & L.rect(x - 28, Y(-96 + a), 5 - a % 2 * 2, 1), 'sky', S(5), .6) for a in (0, 3, 5, 8)]
    h = part(L, L.poly([(x - 30, Y(-86)), (x - 21, Y(-86)), (x - 22, Y(-79)), (x - 28, Y(-79))]), 'skin', 5); part(L, L.line([(x - 22, Y(-87)), (x - 25, Y(-91))], 2), 'skin', 6)   # thumb on the glass
    newcomer.curls(L, [(x - 2 + a, Y(-103 + b), c, n) for a, b, c, n in ((11, 12, 4, 3), (-11, 12, 4, 4), (0, 15, 4.5, 3), (-6, 14, 4, 4), (6, 14, 4, 3), (14, 5, 4.5, 3), (-14, 5, 4.5, 4), (13, -4, 4.6, 3), (-13, -4, 4.6, 5), (8, -11, 4.6, 3), (-8, -11, 4.6, 5), (0, -14, 5, 4), (8, 6, 4.5, 3), (-7, 6, 4.5, 4), (1, 8, 4.5, 3), (4, -4, 5, 3), (-5, -4, 5, 4), (-1, 1, 4.4, 4), (9, -2, 4, 3), (-9, 1, 4, 4), (1, -9, 4, 4))]); return ink(L)
STEPS = [(0, 384, (22, 0, 0)), (.05, 384, (22, 0, 5)), (.08, 376, (14, 5, 3)), (.105, 366, (4, 8, 0)), (.13, SILL + 1, (0, 0, 0)), (.155, SILL + 1, (13, 0, 2)), (.18, 354, (4, 5, 1)), (.20, FLOOR + 1, (0, 0, 0))]   # share of T, ground of the lower boot, (left boot up, right boot up, body up)
def _her(i): return her_back(*STEPS[i][2])
def _inside(): L = newcomer.seated(); L.m[(L.yy > 352) | (L.xx > 200)] = 0; k = L.m > 0; L.e[k] = np.maximum(L.e[k], L.s[k] * .97); return L   # her in the light of the bus, from the lap up
def _slush():   # snow on the road, driven to rags where the wheels go
    L = Layer(); b = blobs(L.m.shape, 23, 24, 3) + .35 * streaks(L.m.shape, 24, 4, 18); q = L.yy - 392; k = (L.yy > 381) & (b > .42 - .5 * np.clip(q / 60, -.4, .8)); L.put(k, 'white', np.clip(.44 + .06 * b + .0006 * q, 0, .62)); L.put(k & ~sh(k, 0, 1), 'white', .64); L.put(k & ~sh(k, 0, -1), 'white', .28); return L
def h_back():   # the stop at first light: snow, a grey sky behind the trees, the lamp still on and no longer needed
    import counter_wide as C; P = wide.parts(); sky = Layer(); sky.put(sky.m == 0, 'sky', np.clip(.50 + .0011 * sky.yy + .10 * blobs(sky.m.shape, 3, 46, 3), 0, .93)); cap = wren.merge(once('snow', C._snow), once('cap', C._pole)); pool = lamp(143, 246, 150, .34)
    img = compose([(sky, 0, 0, 1), (P['w0'], 0, 0, 1.22), (P['w1'], 0, 0, 1.2), (P['w2'], 0, 0, 1.15), (P['ground'], 0, 0, .74 + pool), (P['shelter'], 0, 0, .70 + pool), (P['pole'], 0, 0, .85), (cap, 0, 0, .86), (once('slush', _slush), 0, 0, 1)], mirror=(wide.GY + 15, H, P['wet'], .62))
    f = np.floor((.30 + .34 * np.clip(1 - np.abs(YY - 260) / 200, 0, 1)) * 9 + BAYER * .95) / 9 * ((YY < wide.GY + 12) & (img.max(2) < 150)); img = img + (np.array((150, 162, 172)) - img) * f[..., None]; img = img * .82 + img.mean(2, keepdims=True) * .18; return np.clip(img * np.array((.90, .94, 1.0)) + np.array((12, 15, 19)), 0, 255).astype(np.uint8)
def _trunk(): q = wide.front(); return np.clip(compose([(q, 0, 0, 1.)]) * .94 + np.array((5, 8, 11)), 0, 255).astype(np.uint8), q.m[PAD:PAD + H, PAD:PAD + W] > 0
def home(t, T):
    u = t / T; g = float(np.clip((u - OFF) / (1 - OFF), 0, 1)); nx = STOP - round(GONE * g ** 1.9) + (OFF - .05 < u < OFF); dip = int(.40 < u < .44) if g == 0 else int(t * 7) % 6 == 0
    img = once('h_back', h_back).copy(); o = blank(); stamp(o, once('blue', blue), nx, dip); at = lambda L, x, y, clip: _clipped(o, L, x, y, clip)
    d = 4 - round(4 * float(ease((u - SHUT[0]) / (SHUT[1] - SHUT[0])))); leaf = lambda: stamp(o, once('leaf', leaves, d), nx, dip)
    i = max(k for k, q in enumerate(STEPS) if u >= q[0] or k == 0); a, b = DOOR
    i < 4 and leaf()
    if u < .275:   # on the step, or behind the open door on her way to the seat
        go = round(8 * float(ease((u - .09) / .04)) + 32 * float(ease((u - .20) / .075))); box = (nx + a, 203, nx + b, SILL) if i >= 4 else None; at(once('her', _her, i), nx + 75 - CX + go, STEPS[i][1] + dip - CY, box)
    i < 4 or leaf()
    if u > .26:   # the same girl in the first window: comes in from the left, sits down, reads
        x, y, w, h = WINS[0]; s = float(ease((u - .26) / .08)); sit = float(ease((u - .345) / .06)); up_ = round(20 * (1 - sit)) + (0 < s < 1) * (int(u * 60) % 2); thumb = int(t * 2.6) % 3 == 0
        at(once('ins', _inside), nx + x + 28 - 178 - round(52 * (1 - s)), 262 - 292 - up_ + dip + (.40 < u < .43), (nx + x, y + dip, nx + x + w, y + h + dip))
        if s == 1: X, Y = nx + x + 28 + PAD, 262 - 292 - up_ + dip + PAD; o.m[Y + 311 - thumb:Y + 313 - thumb, X + 3:X + 5] = MATS['skin']; o.e[Y + 311 - thumb:Y + 313 - thumb, X + 3:X + 5] = S(6)   # the thumb goes on scrolling
    p = int((STOP - nx) / 23 * 12 / np.pi) % 24
    for wx in WHEELS: stamp(o, once('hub', hub, p), nx + wx - 28, TYRE - 23 - 28)
    k = o.m[PAD:PAD + H, PAD:PAD + W] > 0; rgb = compose([(o, 0, 0, 1.)]); ys = np.arange(TYRE, H); src = np.clip(TYRE - 1 - ((ys - TYRE) * 1.55).astype(int), 0, H - 1); slip = np.round(1.3 * np.sin(ys * .8 + t * 2.2)).astype(int)
    slush = once('slush', _slush).m[PAD:PAD + H, PAD:PAD + W] > 0; wet = once('wet', lambda: wide.wetmask() | (streaks((H, W), 93, 8, 30, keep=.5) > .4)); xs = np.clip(np.arange(W)[None] + slip[:, None], 0, W - 1); q = k[src[:, None], xs] & wet[ys] & ~slush[ys]; z = img[ys]; sd = k[TYRE - 8][None] & (ys[:, None] < TYRE + 5); z[sd] = (z[sd] * .5).astype(np.uint8); z[q] = (z[q] * .35 + rgb[src[:, None], xs][q] * .5).astype(np.uint8); img[ys] = z
    img[k] = rgb[k]
    if u < SHUT[1]: f = 1 - float(ease((u - SHUT[0]) / (SHUT[1] - SHUT[0]))); e = np.floor(np.clip(1 - np.hypot((XX - nx - 75) / 46, (YY - 392) / 26), 0, 1) * f * 5 + BAYER * .9) / 5 * (YY > TYRE - 14) * ~k; img = (img + (np.array((250, 196, 110)) - img) * (e * .5)[..., None]).astype(np.uint8)   # warm light from the door on the snow
    img = bloom(img, nx + 4, 336, 26, (255, 232, 170), .42, 4)
    if g > 0: img = bus.puffs(img, [(nx + 150 + 34 * j + 40 * g, 388 - 3 * j, 9 + 5 * j, .34 * min(1, g * 5)) for j in range(4)], (150, 164, 176))
    f, m = once('h_near', _trunk); img[m] = f[m]; return snowfall(img, t, 9, .9)
def _clipped(o, L, x, y, box):
    if box is None: stamp(o, L, x, y); return
    q = blank(); stamp(q, L, x, y); m = np.zeros(q.m.shape, bool); m[box[1] + PAD:box[3] + PAD, max(0, box[0] + PAD):max(0, box[2] + PAD)] = True; k = (q.m > 0) & m
    for n in 'mse': getattr(o, n)[k] = getattr(q, n)[k]

SHOTS = dict(home=2.8, road=6.)
if __name__ == '__main__':
    import time; out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/087405508710/scratchpad/p3/leaving'; sheet = []
    for n, T in SHOTS.items():
        f = globals()[n]; b = time.time(); f(0, T); b = time.time() - b; c = []
        for t in np.arange(0, T, 1 / FPS): a = time.time(); i = f(t, T); c.append(time.time() - a); assert i.shape == (H, W, 3) and i.dtype == np.uint8
        for q in (T * .8, T * 1.3): [f(t, q) for t in (0, q / 2, q - 1 / FPS)]
        assert np.array_equal(f(T / 2, T), f(T / 2, T)); sheet.append(np.hstack([f(t, T) for t in (0, T / 4, T / 2, T * 3 / 4, T - 1 / FPS)])); print(n, 'first %.1f s, frame mean %.3f max %.3f' % (b, np.mean(c), max(c)))
    held = {}   # a planted foot never leaves its row
    for j in range(N * SUB):
        G, _, l, r, *_ = body(j); n = j // SUB; y = round(G + (l, r)[n % 2][0], 3); assert held.setdefault(n, y) == y
    save(np.vstack(sheet), f'{out}/leaving_sheet.png', 2)
