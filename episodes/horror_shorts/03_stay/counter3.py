# The Counter in Part 3: rise (it stands up from the bench), count (its plate, close; the old counts wake), hundred (the plate turns to light, and in the light stands Elsie).
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
import counter as C, counter_wide as CW, counter_close as CC, newcomer, wide, wren
from counter import ease, mix, limbs, tf
from film_art import art
from wren import grow
_c = {}
def once(fn, *a):   # painted layers stay in memory
    k = (fn, a)
    if k not in _c: _c[k] = fn(*a)
    return _c[k]
# shares of T at which things happen: the sound mix reads these
LEAN, UP, BRUSH, TOUCH, STANDS = .05, .28, .46, .60, .76          # rise: starts to lean, starts up, antler tips meet the beam, its weight comes against it (snow dust), stands fully
SAY, TILT, WAKE, WOKE = (.077, .25), (.48, .66), (.69, .74, .79, .84), .13   # count: the two strokes flare, the tilt, each tally group starts to wake and how long that takes
SWELL, MELT, GIRL, SMILE = (.02, .32), (.18, .40), (.28, .48), .62          # hundred: warm swell, plate -> light, light -> girl, she blinks and smiles

def frost(src, n, seed, y0=-PAD, y1=H + PAD, lit=.72):   # snow on everything that faces the sky, n pixels deep
    L = Layer(); k = src.m > 0; b = blobs(k.shape, seed, 7, 1); top = k & ~sh(k, 0, 1) & (L.yy >= y0) & (L.yy < y1); q = top.copy()
    for j in range(1, n + 1): q |= sh(top, 0, -j) & sh(top, 1, -j) & sh(top, -1, -j) & (b > -.9 + 1.2 * j / n)
    L.put(q, 'white', lit); L.put(q & ~sh(q, 0, -1), 'white', lit - .22); return L
def snow(img, t, n, seed, v, big=0, off=None):   # slow flakes, the first `big` of them 2 px wide; off = (x, y, rx, ry) kept free
    r = np.random.default_rng(seed).random((n, 4)); a, b, p, q = r.T; y = (b * H + v * (.7 + .6 * q) * t) % H; x = (a * W + 7 * np.sin(t * (.5 + q) + 9 * p) - 5 * t) % W; k = np.ones(n, bool) if off is None else np.hypot((x - off[0]) / off[2], (y - off[1]) / off[3]) > 1
    for i in range(n):
        if k[i]: z = 1 + (i < big); CW._px(img, [x[i] + u for u in range(z) for _ in range(z)], [y[i] + u for _ in range(z) for u in range(z)], ((226, 230, 226), (156, 176, 188), (113, 138, 155))[0 if i < big else 1 + i % 2], .9)
    return img
def over(img, parts):   # compose() in front of a finished picture
    k = np.zeros((H, W), bool)
    for L, dx, dy, _ in parts: dx, dy = round(dx), round(dy); k |= L.m[PAD - dy:PAD - dy + H, PAD - dx:PAD - dx + W] > 0
    return np.where(k[..., None], compose(parts), img)

# ---- shot: it stands up. Joints as in counter_wide; the feet never leave their place
BOW = [(179, 318), (177, 289), (176, 278), (174, 258), (153, 276), (127, 291), (151, 283), (200, 276), (229, 291), (207, 283), (151, 288), (158, 360), (207, 288), (200, 360)]     # weight forward, hands press on its knees
HALF = [(180, 292), (178, 250), (177, 238), (173, 239), (156, 244), (128, 272), (149, 290), (201, 243), (231, 272), (209, 289), (156, 300), (158, 360), (203, 300), (200, 360)]
STAND = [(180, 261), (180, 217), (179, 204), (176, 222), (158, 206), (143, 254), (147, 304), (203, 206), (218, 254), (213, 304), (165, 310), (158, 360), (195, 310), (200, 360)]   # too tall for the shelter: the neck has to bend
N, ROOF = 26, 187
ANT = (((-8, 0), (-14, -13), (-13, -23), (-21, -36)), (5, 4, 3, 1)), (((-14, -13), (-22, -19), (-24, -27)), (3, 2, 1)), (((1, -2), (-1, -15), (4, -27), (3, -38)), (5, 4, 3, 1)), (((-1, -15), (-6, -26)), (2, 1)), (((9, 0), (15, -12), (23, -22), (25, -36)), (5, 4, 3, 1)), (((23, -22), (31, -21), (36, -28)), (3, 2, 1))
def antlers(x, y):   # twigs of one length: what no longer fits under the beam bends and lies along it
    o = []
    for P, w in ANT:
        Q = [(x + a, max(ROOF, y + b)) for a, b in P]; lost = max(0, ROOF - (y + P[-1][1])); sd = -1 if P[-1][0] < 0 else 1
        if lost: Q[-1] = (Q[-1][0] + sd * lost * .8, ROOF); Q.append((Q[-1][0] + sd * (4 + lost * .3), ROOF + 2)); w = (*w, 1)
        o.append((Q, w))
    return o
def joints(i):   # step i of N: sitting -> bowed -> half up -> standing under the beam
    f = i / N; ks = ((0, CW.SEAT), (.27, BOW), (.55, HALF), (1, STAND)); j = max(q for q in range(3) if f >= ks[q][0]); u = (f - ks[j][0]) / (ks[j + 1][0] - ks[j][0]); return mix(ks[j][1], ks[j + 1][1], u)
def _pose(i):
    f = i / N; J = joints(i); L = Layer(); lap = 1 - ease(f, .27, .8); CW.body(L, J, lap=lap); x, y = J[3]; tilt = 5 * ease(f, 0, .27) - 3 * ease(f, .6, 1)
    CW.bit(L, antlers(x, y - 21), .5, warm=.56); keep = CW.antlers; CW.antlers = lambda *a, **k: None   # head() draws rubber antlers that always reach the roof: ours have a length
    try: CW.head(L, x, y, marks=2, tilt=tilt)
    finally: CW.antlers = keep
    return L
def _load(i): return frost(once(_pose, i), max(1, 4 - i // 2), 5, 200, 306)   # the snow of forty-one nights slides off as it bows
def _hers(): return wren.merge((newcomer.seated(), 100 - 178, 0))
def step(p):   # share of T -> pose: a slow bow, a held breath, then up against its own weight; at the beam it gives one step and rests
    return N * (.27 * ease(p, LEAN, UP - .04) + .73 * (.77 * ease(p, UP, TOUCH) ** 1.25 + .19 * ease(p, TOUCH - .02, STANDS) + .04 * np.sin(np.pi * np.clip((p - STANDS + .08) / .13, 0, 1))))
def fall(img, q, n, seed, x0, x1, y0, y1, g=150, spread=.5, size=2):   # snow that lets go: q = seconds since then; every bit starts a little later, falls, lies still
    for a, b, c, d in np.random.default_rng(seed).random((n, 4)):
        s = q - spread * b
        if s > 0:
            y = y0(a) if callable(y0) else y0; y = y + 5 * s + g * (.7 + .5 * c) * s * s / 2; z = 1 + (d > .55) * (size - 1)
            if y < y1 + 5 * c: CW._px(img, *zip(*[(x0 + (x1 - x0) * a + (d - .5) * 12 * s + i, y + j) for i in range(z) for j in range(z)]), ((226, 230, 226), (180, 196, 202), (134, 156, 170))[int(3 * c)], .95)
    return img
def dust(img, q):   # a thin veil under the beam, in hard steps, sinking and thinning out
    if not 0 < q < 1.3: return img
    d = np.exp(-((XX - 180) / 40) ** 2) * np.exp(-((YY - 192 - 46 * q) / (8 + 26 * q)) ** 2) * (YY > ROOF + 1) * (1 - q / 1.3) * min(1, q * 9); d = np.floor(d * 4 + BAYER * .9) / 4 * .42
    return (img + (np.array((196, 208, 208)) - img) * d[..., None]).astype(np.uint8)
def rise(t, T):
    p = t / T; i = int(np.clip(round(step(p)), 0, N)); L = once(_pose, i); x, y = joints(i)[3]; br = round(.5 + .5 * np.sin(t * 2.2)) if p < LEAN or p > STANDS + .05 else 0
    seat = [(L, br if p < LEAN else 0), (once(_hers), 0)]
    if i < 8: seat.insert(1, (once(_load, i), br if p < LEAN else 0))
    img = CW.scene(t, None, 1., .44 + .12 * p, behind=[(CW.once('snow', CW._snow), 0)], seat=seat, over=[(CW.once('cap', CW._pole), 0)], bench_dy=int(p < UP + .06), embers=[(x, y, 13)])
    fall(img, t - .10 * T, 34, 3, 140, 218, lambda a: 250 + 60 * abs(a - .5), 360); q = t - TOUCH * T   # from its shoulders; then from the beam, and a lump over the eaves
    fall(img, t - BRUSH * T, 24, 11, 150, 214, 189, 362, 230, .4); fall(img, q, 130, 7, 132, 232, 189, 362, 230, .5); fall(img, q - .08, 26, 9, 196, 214, 174, 366, 190, .12); CW._flakes(img, t); return dust(img, q)

# ---- the plate, close. Painted for every whole degree of tilt, as in counter_close
CX, CY = CC.FC[:2]
def at(tilt): a = np.radians(tilt); return CX + round(CC.PV * np.sin(a)), CY + round(CC.PV * (1 - np.cos(a)))   # it tilts round its neck
def head(tilt): return once(CC.head, tilt, *at(tilt), CC.TN)
def edges(tilt): return once(CC.edges, tilt, *at(tilt), CC.TN)
def _groups(tilt):   # the old counts as light behind a door: one Layer for each group of five
    o = []
    for j in range(4):
        L = Layer(); P = [tf(q, *at(tilt), *CC.FC[2:], tilt) for q in C.OLD[j * 5:j * 5 + 5]]; q = limbs(L, [(a, (3, 5, 2) if len(a) == 3 else (3, 4, 2)) for a in P]) & (head(tilt).m > 0); L.put(grow(q), 'glow', .30); L.put(q, 'glow', .56); L.put(limbs(L, [(a, (1, 2, 1)) for a in P]) & q, 'glow', .74); o.append(L)
    return o
def _strokes(tilt):   # both fresh strokes; their light comes from compose, so they can breathe
    o = []
    for w in (CC.ONE, CC.TWO): L = Layer(); CC.ember(L, tilt, *at(tilt), *w, 1.); L.s = L.e.copy(); L.e[:] = 0; o.append(L)
    return o
def _back(): return frost(once(CC.snags), 2, 12)
def _shoulders(): return frost(head(0), 3, 8, 338, 420, .62)
def woods(t, li=1.): return [(C.once('of', C.fogwall, 125, 150, 330, .75, 34), 0, 0, C.drift(t + 2, .1) * li), (C.once('t1', C.trees_layer, 1), 0, 0, li)]
def plate(t, tilt, burn, wake, dy=0):   # burn = light of the two strokes, wake = light of the four groups; the lamp on it grows with them
    G = float(np.mean(wake)); x, y = at(tilt); y += dy; heat = max(burn); hot = lamp(x, y + 20, 300, 1.35, .8, 1.2) * max(.62 * heat, G); amb = .62 + .12 * G
    key = .30 + lamp(x - 30, y - 40, 260, .42) + lamp(x, y, 200, .40 + .34 * G, .85, 1.1); E = edges(tilt); E = E.copy(); E.m[E.s * hot.max() < .12] = 0
    pr = [(once(CC.snags), 0, dy, amb), (once(_back), 0, dy, amb), (head(tilt), 0, dy, key), (E, 0, dy, np.clip(hot, 0, 1)), (once(_shoulders), 0, dy, .7 + .3 * G)]
    pr += [(L, 0, dy, float(g)) for L, g in zip(once(_groups, tilt), wake) if g > .12] + [(L, 0, dy, float(b)) for L, b in zip(once(_strokes, tilt), burn)] + [(once(CC.beam), 0, 0, .55 + .35 * hot)]
    img = over(compose(woods(t, .72 - .10 * G)), pr); img = bloom(img, x, y, 125, (240, 100, 36), .24 * heat * (1 - .6 * G)); return bloom(img, x, y, 175, (255, 176, 92), .26 * G, 7) if G > .02 else img
def count(t, T):
    p = t / T; u = np.clip((p - TILT[0]) / (TILT[1] - TILT[0]), 0, 1); tilt = round(-1.6 * np.sin(np.pi * np.clip(u / .22, 0, 1)) + 11 * ease(u, .16, .86) + 1. * np.sin(np.pi * np.clip((u - .72) / .28, 0, 1)) - 2 * ease(p, .84, .97))   # small wind-up, over, a little too far, rest
    burn = [.72 + .06 * np.sin(t * 2.1 + i) + .26 * ease(p, a - .02, a + .02) * (1 - .8 * ease(p, a + .05, a + .22)) for i, a in enumerate(SAY)]
    wake = [ease(p, a, a + WOKE) * (.95 + .05 * np.sin(t * 1.9 + i)) for i, a in enumerate(WAKE)]
    img = plate(t, tilt, burn, wake, round(.5 + .5 * np.sin(t * 1.5))); x, y = at(tilt); return snow(CC.sparks(img, x + 4, y - 10, t, 8), t, 30, 9, 30, 10, (x, y, 78, 108))

# ---- shot: a hundred
DY, EX, EY = 16, 135, 60   # the plate a little lower than in count; where the film's bust lands: her eyes at y 186, where the middle of the plate was
def _elsie(mood, lid, nod):   # her bust from the long film, its coat carried on to the bottom of the frame
    L = art('people', 'elsie_bust', mood, 0, (0, -4), lid, (0, nod), dx=EX - 240, dy=EY); r = 290 + EY + PAD; k = L.yy >= r - PAD; f = L.yy - r + PAD; d = L.xx - EX
    src = np.clip(np.rint(EX + d / (1 + .0016 * f) + 4 * np.sin(f / 26) * np.clip((np.abs(d) - 12) / 40, 0, 1)) + PAD, 0, L.m.shape[1] - 1).astype(int); L.m[k] = L.m[r][src[k]]; L.s[k] = np.clip(L.s[r][src[k]] , .02, 1); L.e[k] = 0
    b = slice(250 + EY + PAD, 263 + EY + PAD), slice(EX - 6 + PAD, EX + 7 + PAD)
    for j in range(30, 181, 30): q = slice(b[0].start + j, b[0].stop + j); L.m[q, b[1]] = L.m[b]; L.s[q, b[1]] = L.s[b]
    return L
def _hood(): return frost(once(_elsie, 'smile', None, 0), 2, 14, 60, 262, .92)
def girl(t, p):
    q = p - SMILE; lid = 'shut' if .02 < q < .06 else 'half' if 0 < q < .085 else None; new = q > .03; mood = 'smile' if new else 'hope'; dy = round(.5 + .5 * np.sin(t * 2.)); li = .62 + lamp(165, 150, 360, .52)
    return [(once(_elsie, mood, lid, -int(new)), 0, dy, li), (once(_hood), 0, dy - int(new), 1)]
def hundred(t, T):
    p = t / T; cx, cy = at(0)[0] + 6, at(0)[1] + DY; g = ease(p, *SWELL); m, e = ((p - a) / (b - a) for a, b in (MELT, GIRL)); r = np.clip(np.hypot((XX - cx) / 150, (YY - cy) / 230), 0, 1); rest = 1 - .5 * ease(p, GIRL[0], .85); a = .95 * g * rest
    glow = lambda img: bloom(bloom(img, cx, cy, 300, (250, 176, 84), .85 * a, 9), cx, cy, 170, (255, 208, 124), .55 * a, 7)   # one long swell; behind her it sinks to a halo
    if m < 1: A = glow(plate(t, 0, [.74 + .2 * g] * 2, [.80 + .2 * g] * 4, DY + round(.5 + .5 * np.sin(t * 1.5))))
    if m > 0: B = glow(snow(compose(woods(t, .78) + [(once(CC.beam), 0, 0, .75 + .2 * g)]), t, 90, 5, 24, 24))
    if e > 0: Gi = over(B, girl(t, p)); Gi = bloom(Gi, cx, cy + 20, 190, (255, 188, 100), .10 * rest); B = np.where((.62 * (1 - r) + .38 * BAYER < ease(e) * 1.02)[..., None], Gi, B)   # coat and hood first, her face last
    img = A if m <= 0 else B if m >= 1 else np.where((.62 * r + .38 * BAYER < ease(m) * 1.02)[..., None], B, A)   # the light eats the plate from its heart outwards: nothing of it is left when her eyes come
    return snow(img, t, 30, 9, 30, 13, (EX, 196, 62, 66))

if __name__ == '__main__':
    import time; O = '/tmp/claude-0/s/087405508710/scratchpad/p3/counter'; os.makedirs(O, exist_ok=True); state = {k: (id(v), getattr(v, 'm', v).sum(), getattr(v, 's', v).sum()) for k, v in wide.parts().items()}; row = []
    for f, T in ((rise, 2.5), (count, 6.), (hundred, 3.)):
        if sys.argv[1:] and f.__name__ not in sys.argv[1:]: continue
        a = time.time(); [f(t, T) for t in np.arange(0, T, 1 / FPS)]; b = time.time(); c = []; ims = []
        for t in np.arange(0, T, .1): s = time.time(); f(t, T); c.append(time.time() - s)
        for t in (0, .25 * T, .5 * T, .75 * T, T - 1 / FPS): i = f(t, T); assert i.shape == (H, W, 3) and i.dtype == np.uint8 and (i == f(t, T)).all(); ims.append(i)
        assert np.median(c) < .15, np.median(c); [f(z * k * T, k * T) for k in (.7, 1.4) for z in (0, .5, .99)]; row.append(np.hstack(ims)); print(f.__name__, 'whole shot the first time %.1f s, then median %.3f max %.3f s a frame' % (b - a, np.median(c), max(c)))
        save(np.vstack([np.hstack([f(min((j * 6 + i) * T / 11, T - 1 / FPS), T) for i in range(6)]) for j in (0, 1)]), f'{O}/{f.__name__}_strip.png', 1)
    y = [joints(int(np.clip(round(step(p)), 0, N)))[3][1] for p in np.arange(0, 1, 1 / 75)]; assert np.abs(np.diff(y)).max() < 5   # its head, and the glow on it, never jump
    save(np.vstack(row), f'{O}/sheet.png', 1); assert state == {k: (id(v), getattr(v, 'm', v).sum(), getattr(v, 's', v).sum()) for k, v in wide.parts().items()}
