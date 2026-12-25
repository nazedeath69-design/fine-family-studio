# The hunt in the woods (HUNT.md): c4_quiet, c4_tall, c4_run, c4_feet, c4_near, c10_woods, c10_fall. The same place as pwoods.py: its trees, floor, fog and receivers.
# Rule of the picture: she never runs and never slides. Between two trunks at the lens he leaves her behind; when the next trunk has passed she is nearer.
import pwoods as PW
from pwoods import *
from functools import lru_cache
import dialop, zlib

# ---------------------------------------------------------------- speed: the same floor and ferns as they look when they fly past
def dot(L, x, y, w, h, mat, s_):
    x, y = int(x) + PAD, int(y) + PAD; b = np.s_[max(0, y):max(0, y + h), max(0, x):max(0, x + w)]; L.m[b] = MATS[mat]; L.s[b] = s_
def _fast():
    def go(L, rep):
        g = streaks(L.m.shape, 63, 26, 120, keep=.35); top = FEET - 10 + 2 * np.sin(L.xx * 2 * np.pi * 3 / FPER)
        L.put(L.yy > top, 'fog3', np.clip(.34 + .11 * g, 0, 1)); L.put((L.yy > FEET - 6) & (L.yy < FEET + 9), 'grass', np.clip(.35 + .13 * g, 0, 1)); r = np.random.default_rng(18)
        for y in range(FEET - 22, FEET - 6):   # undergrowth, drawn out into lines
            for _ in range(int(5 + (y - FEET + 22) * 1.6)): x, n = r.integers(0, FPER), int(r.integers(16, 60)); rep(x, lambda q: dot(L, q, y, n, 1, 'fog3', r.uniform(.30, .46)))
        for _ in range(110): x, y, n = r.integers(0, FPER), r.integers(FEET - 5, 286), int(r.integers(10, 34)); q = r.random(); rep(x, lambda X: dot(L, X, y, n, 1, 'plum' if q < .35 else 'grass' if q < .8 else 'fog2', .50 if q < .8 else .55))
        for r_ in ROOT[::2]: rep(r_, lambda q: root(L, q))
        for x in range(0, FPER, 4): y = lie(x); dot(L, x, y - 1, 4, 1, 'fog2', .7); dot(L, x, y, 4, 1, 'void', .3)
    return loop(go, FPER)
def _ferns():   # what stands right in front of the lens: only dark lines with a torn upper edge
    def go(L, rep):
        r = np.random.default_rng(5)
        for y in range(238, H + PAD):
            for _ in range(int(2 + (y - 238) * .9)): x, n = r.integers(0, 1500), int(r.integers(50, 170)); rep(x, lambda q: dot(L, q, y, n, 1, 'near', r.uniform(.22, .42)))
    return loop(go, 1500)
@lru_cache(None)
def bar(w, seed=1):   # a trunk that tears past: a solid dark middle, both edges pulled out into lines
    L = Layer(); r = np.random.default_rng(seed); g = streaks(L.m.shape, seed + 40, 10, 60); u = (L.xx - 240) / (w / 2); L.put(np.abs(u) < 1, 'near', np.clip(.27 - .10 * u + .07 * g, .04, .6)); y = -PAD
    while y < H + PAD:
        h = int(r.integers(1, 6))
        for sd in (-1, 1):
            n = int(r.choice((r.integers(2, 9), r.integers(9, 28), r.integers(28, 58)), p=(.45, .38, .17))); x0 = 240 + sd * w // 2
            for f, m, s_ in ((1., 'fog3', .34), (.62, 'near', .5), (.34, 'near', .32)): q = max(1, int(n * f)); o = int(f < .5 and h > 2); dot(L, x0 if sd > 0 else x0 - q, y - o, q, max(1, h - 2 + (f < .9) + 2 * o), m, s_)
        y += h
    return L
def lensbar(x, w=70, seed=1): return (place(bar(w, seed), round(x) - 240, 0), 0, 0, 1)
def behind_him(xs, cam): return [(place(once(_mid, i % 3), round(x - cam) - 240, 0), 0, 0, .9) for i, x in enumerate(xs) if -60 < x - cam < W + 60]
def _mid(i):   # a tree of the path itself, passing behind him: bark still to be seen, its edges a little torn
    L = Layer(); w = (22, 30, 18)[i]; trunk(L, 240, -PAD, FEET - 4, w, 'near', 91 + i, .46, -1, (3, -4, 2)[i]); r = np.random.default_rng(i)
    for sd in (-1, 1):
        y = -PAD
        while y < FEET - 20: h = int(r.integers(2, 9)); n = int(r.choice((r.integers(0, 3), r.integers(3, 12)), p=(.6, .4))); x = 240 + sd * w // 2; dot(L, x if sd > 0 else x - n, y, n, min(h, 3), 'near', .42); y += h
    return L
def rush(t, cam, mid=(), back=(), front=(), lens_=(), light=1., thick=1., up=0):   # forest() at speed; up = the whole picture stands so many pixels higher
    pr = woods_parts(cam, light)
    for n, L in sorted(mid, key=lambda q: -q[0]): pr.insert(n, (L, 0, 0, 1.))
    v = lambda q: [(L, dx, dy - up, li) for L, dx, dy, li in q]; img = fog(compose(v(pr)), t, .8 * thick, 100); img = over(img, v([(strip_view(once(_fast), int(cam), FPER, 0), 0, 0, .92 * light)] + list(back) + list(front))); img = fog(img, t + 30, .45 * thick, 200)
    return over(img, v([(strip_view(once(_ferns), int(cam * 2.6), 1500, 0), 0, 0, .8)] + list(lens_)))
def leaves(L, t, steps, V, y=FEET):   # each footfall throws wet leaves up behind him; V = his way in px a second (+ right)
    for j, (tj, x) in enumerate(steps):
        a = t - tj
        if not 0 <= a < .75: continue
        r = np.random.default_rng(int(tj * 997) + 3); d = np.sign(V)
        for i in range(8):
            vx, vy, n = -V - d * r.uniform(10, 110) + d * 150 * r.random(), r.uniform(50, 165), int(r.integers(3, 8)); Y = y - vy * a + 210 * a * a; X = x + vx * a
            if Y < y + 6: dot(L, X, Y, n, 1 + (i % 3 < 2), ('plum', 'grass', 'leaf')[i % 3], (.74, .78, .72)[i % 3])
            if Y < y + 6 and i % 2: dot(L, X + (n if d > 0 else -n), Y, n, 1, 'fog3', .5)
    return L
def whip(L, t, x, y, d=1, ln=170, a=13):   # the loose cord flies out behind him, a wave runs down it, then it drags over the ground. d = the way he runs
    u = np.linspace(0, 1, 34); X = x - d * ln * u; Y = y + (FEET - 2 - y) * u ** 1.5 + a * np.sin(np.pi * u) * np.sin(2 * np.pi * (1.5 * u - 3.1 * t)); Y = np.minimum(Y, FEET - 2); p = list(zip(X, Y)) + [(x - d * 600, FEET - 2)]
    k = L.line(p, 1); L.put(sh(k, 0, -1) & ~k, 'fog1', .75); L.put(k, 'void', .3); return L

# ---------------------------------------------------------------- the two of them
def run_(px): k = int(px / 11.5) % 8; return him('phone_run', k), 3, 286 + (1, 3, 0, -3)[k % 4] + FEET - 363   # his run to the right after px pixels of way -> Layer (middle x 240), where the cord leaves
@lru_cache(10)
def _op(*a): return _op_(*a, zlib.crc32(open(dialop.__file__, 'rb').read()))   # her steps are slow to draw: kept on disk until dialop.py or this file changes
@cached
def _op_(kind, h, q, d, tone_, face, bend, _):   # her colour comes from the depth of the fog: 0 far .. 3 near. face only after chapter 9: until then what she is stays a secret
    L = dialop._walk(q, h, d, int(face > 0), int(not face), bend, 0, max(0, face - 1)).copy() if kind == 'walk' else dialop.walk_front(q / 8, h, face, int(not face)) if kind == 'front' else dialop._turn(q, h, face, int(not face), int(kind == 'stand'), glow=max(0, face - 1)).copy()
    if face: L.s *= (.45, .55, .62, .7)[tone_]; return L   # we know her now: grey dress, white collar, amber holes
    k = L.m == MATS['void']; L.m[k] = MATS[('fog2', 'fog3', 'near', 'void')[tone_]]; L.s[k] = np.clip((.08, .04, .06, .10)[tone_] + (.6, .75, .95, .8)[tone_] * L.s[k], .04, .7); q = (L.m > 0) & ~k; L.s[q] = np.clip(L.s[q] * ((.5, .8, 1.2, 1.2)[tone_] if kind != 'front' else np.where(L.m[q] == MATS['white'], 1.15, 2.1)), 0, .8)
    if kind == 'front': a = L.m > 0; y = L.yy < 236 - .42 * h; r_ = k & ~sh(a, 1, 0) | k & ~sh(a, 0, 1) & y | k & ~sh(a, -1, 0) & y; L.m[r_] = MATS['fog1']; L.s[r_] = .84
    return L
def oper(kind, h, x, k=0., tone_=2, dy=0, d=1, face=0, bend=0): return place(_op(kind, h, round(k * 8) % 64 if kind in ('walk', 'front') else int(round(k / 12) * 12), d, tone_, face, bend), round(x) - 240, dy)   # 'walk', 'front': k = her gait 0..8. 'back', 'stand' (still, her back or her front to us): k = where her head looks, 180 away .. 90 right .. 0 to us
def amber(img, L, a=.36):   # the light of her dial on the fog round it. face = 1 + lit holes
    k = (L.m == MATS['glow']) & (L.e > .3); k[PAD + 130:] = 0
    return bloom(img, float(L.xx[k].mean()), float(L.yy[k].mean()), 30, (226, 140, 52), a, 4) if k.any() else img
GAIT = .0625   # her way in heights per 1 of k (8 = two steps): what keeps the standing foot in its place

# ---------------------------------------------------------------- c4_quiet: the swinging stops, the far ones first, and the silence comes nearer
def swing(L, items, t, stops, dx=0):   # items (x, y of the cord's end, length, turn 0..15, phase); each stops dead at its lowest point at stops[i]
    for (x, y, h, k, ph), s_ in zip(items, stops):
        w_ = 2 * np.pi / (1.1 + .008 * y + .1 * (ph % 3)); a = 0 if t >= s_ else (7.5 - h / 24) * np.sin(w_ * (t - s_)); X = round(x + dx - (y + 40) * np.tan(np.radians(a))); mat = 'metal' if h > 17 else 'near' if h > 11 else 'fog3'; o = PAD if mat != 'metal' else 0
        drop(L, x + dx, -PAD, X, y, 'void' if h > 11 else mat, 1 + (h > 60), h > 17); stamp(L, once(PW._handset, h, k, round(a / 3) * 3, mat), X - h - o, y - 2 - o)
    return L
QF = [(x, y, 9, 0, i * 1.3) for i, (x, y, *_) in enumerate(FARH)]; QM = [(x, y, 15, 0, i * 1.7) for i, (x, y, *_) in enumerate(MIDH)]
QN = [(52, 92, 34, 1, 1.), (196, 40, 30, 14, 2.), (300, 84, 34, 3, 3.), (430, 60, 30, 12, 4.4)]
def _veil(): return blobs((H, W * 2), 31, 46, 3)
def veil(img, x, a, y=178, ry=96):   # one thick bank of fog, its middle at x; a = 1 hides everything .. 0 gone
    if a <= 0: return img
    n = once(_veil)[:, W - x:2 * W - x]; d = np.clip(1.75 - np.hypot((XX - x) / 58, (YY - y) / ry) + .55 * n, 0, 1) * np.clip(a * 1.5, 0, 1) * np.clip(.5 + a + .5 * n, 0, 1); d = np.floor(d * 9 + BAYER * .95) / 9; return (img + (np.array((58, 100, 126)) - img) * np.minimum(d, 1)[..., None]).astype(np.uint8)
def c4_quiet(t, T, c):
    a, e = .9, c.word(93, 4) + .25; f = lambda i, n, lo, hi: a + (e - a) * (lo + (hi - lo) * i / max(1, n - 1)); p = round(4 - 8 * float(ease(t / T))); up = 34
    far, mid, near_ = [[f(np.argsort(np.argsort(o))[i], len(q), lo, hi) for i in range(len(q))] for q, o, lo, hi in ((QF, [abs(q[0] - 330) for q in QF], 0, .34), (QM, [abs(q[0] - 330) for q in QM], .28, .66), (QN, [-q[0] for q in QN], .64, .9))]
    pr = woods_parts(300 + p, 1., up); tall_ = oper('back', 142, 392 + round(p * .5), 180, 2, 22); u = float(ease((t - a - .25 * (e - a)) / 1.9)); img = over(compose(pr[:3]), [(swing(Layer(), QF, t, far, round(p * .4)), 0, 0, 1)])
    img = veil(over(img, [(tall_, 0, 0, 1)]), 392 + round(p * .5) + round(70 * u), 1 - u)   # where the silence began, something stands: the fog that hid it moves on
    img = fog(over(img, pr[3:] + [(swing(Layer(), QM, t, mid, round(p * .7)), 0, 0, .9)]), min(t, e), .8, 60)
    man = him('phone_stand', 'ear' if t < near_[0] else 'right', x=132, dy=up); img = over(img, [(man, 0, 0, .82), (place(tail(132, 300), 0, up), 0, 0, 1)])
    img = fog(img, min(t, e) + 30, .5, 190); return over(img, [(swing(Layer(), QN, t, near_, p), 0, 0, 1), (once(canopy), round(p * 1.3), 0, .8), (swing(Layer(), [(246, 96, 110, 11, .4)], t, [e], round(1.6 * p)), 0, 0, 1.05)])

# ---------------------------------------------------------------- c4_tall: over his shoulder. One of the trunks is not a trunk
def c4_tall(t, T, c):
    u = float(ease(t / 3.)); cam = 860 + 12 * u; k = float(np.clip((t - c.on(110) - .4) / .95, 0, 1)); pr = woods_parts(cam, .95, 16); her = oper('back', 166, 352, 180 * (1 - k), 2, 2)
    img = fog(over(compose(pr[:4]), pr[4:]), t, 1.4 - .5 * u, 40); img = bloom(img, 352, 104, 96, (112, 168, 188), .42 * u, 7); img = over(img, [(her, 0, 0, 1)]); img = fog(img, t + 30, .6 - .3 * u, 190); fl = -(.0 < t - c.on(110) < .45) - (.04 < (t / 3.1) % 1 < .5)   # the light stands behind her, the fog only round her feet
    return over(img, [(place(once(_cover), round(118 * (1 - u)), 0), 0, 0, .8), (once(_wback), round(-6 * u), int(fl), .84)])
def _wback(): return lift(wren.phone_back(), 76, -142)
def _cover(): L = Layer(); trunk(L, 234, -PAD, H + PAD, 46, 'near', 55, .40, -1, 5); return L

# ---------------------------------------------------------------- c4_run
RV, LENS_ = 230, 5.   # his speed, and how much faster the trunks at the lens go
def wipes(t, ts, xs, V, w=112): return [lensbar(x - (t - q) * V * LENS_, w, 3 + i % 3) for i, (q, x) in enumerate(zip(ts, xs)) if -170 < x - (t - q) * V * LENS_ < W + 170]
def c4_run(t, T, c):   # each time a trunk has passed the lens she is nearer; in between she takes one slow step, one for ten of his
    ts = [T * f for f in (.16, .33, .50, .67, .84)]; hs = (108, 122, 142, 166, 196, 236); x0 = (166, 186, 198, 206, 214, 208); st = sum(t >= q for q in ts); a = t - ([0] + ts)[st]; cam = 2000 + RV * t; d = (3, 3, 4, 4, 5, 5)[st]; h = hs[st]
    vk = 2.; Vl = (26, 24, 20, 14, 6, -44)[st];   # she loses almost nothing between two trunks, and in the last one she gains
    her = oper('walk', h, x0[st] - Vl * a, (.6, 4.7)[st % 2] + vk * a, (1, 1, 1, 2, 2, 2)[st], (-14, -13, -9, -8, -4, 1)[st])
    tj = .465 * T; J = .46; j = (t - tj) / J; air = 0 < j < 1; dy = -round(25 * 4 * j * (1 - j)) if air else 0; px = RV * (t if t < tj else tj + max(0, t - tj - J)); x = 338 + round(9 * np.sin(t * .9)); man, hx, hy = run_(px) if not air else run_(11.5 * 3)
    L = leaves(Layer(), t, [(q * .2, x - 4) for q in range(int(t / .2) + 1) if not tj - .02 < q * .2 < tj + J] + [(tj + J, x), (tj + J + .02, x + 4)], RV); log = x + 10 - (t - tj - J / 2) * RV; tree = behind_him([2350 + 390 * i + 60 * (i % 3) for i in range(14)], cam)
    return rush(t, cam, [(d, her)], tree, [(whip(Layer(), t, x + hx, hy + dy), 0, 0, 1), (place(man, x - 240, dy), 0, 0, .82), (place(once(_log), round(log) - 240, 0), 0, 0, .9), (L, 0, 0, 1)], wipes(t, ts, x0[1:], RV) + [lensbar(q - t * RV * LENS_ * 1.2, 30, 7) for q in (1100, 3100, 5300, 7600, 9900) if -90 < q - t * RV * LENS_ * 1.2 < W + 90], up=16)   # his legs stay clear of the subtitle
def _log():   # the fallen tree he jumps
    L = Layer(); g = streaks(L.m.shape, 9, 6, 30); k = L.poly([(206, FEET - 12), (284, FEET - 15), (286, FEET + 3), (206, FEET + 4)]); L.put(k, 'near', np.clip(.46 + .012 * (FEET - 6 - L.yy) + .08 * g, 0, 1)); L.rim(k, 0, -1, .24, -.1); q = L.ell(285, FEET - 6, 4, 9); L.put(q, 'wood2', .5); L.put(L.ell(285, FEET - 6, 2, 5), 'wood2', .36); tufts(L, 200, 290, FEET + 5, 'near', 4, 3, 9, .4, 3); return outline(L)

# ---------------------------------------------------------------- c4_near: from in front
HOR = 146
@lru_cache(None)
def _ground(): return blobs((256, 1024), 8, 7, 2) * .6 + .5 * streaks((256, 1024), 5, 3, 12)
def _hedge():   # low bushes where the path is lost in the fog
    L = Layer(); [foliage(L, [(x, HOR - 1 - (x * 13) % 7, 15, 8 + (x * 7) % 6)], 'fog2', x + 50, base=.36, amp=.3, dens=.7) for x in range(-20, 510, 11)]; return L
@lru_cache(None)
def ragged(i): r = np.random.default_rng(i); return [(y, int(r.integers(2, 7)), int(r.choice((0, r.integers(2, 8), r.integers(8, 24)), p=(.4, .4, .2)))) for y in range(-PAD, H + PAD, 6)]
def ahead(t, v, light=1.):   # the path between the trees, seen backwards: everything shrinks away behind him
    L = Layer(); z = 96 / np.maximum(1.2, L.yy - HOR); k = L.yy > HOR + 1.5; g = _ground()[((z - v * t) * 40).astype(int) % 256, ((L.xx - 240) * z * .8).astype(int) % 1024]
    L.put(k, 'fog3', np.clip(.40 + .10 * g, 0, 1)); L.put(k & (np.abs(L.xx - 240 + 6 * np.sin(z * 2)) * z < 74 + 8 * g), 'grass', np.clip(.40 + .12 * g, 0, 1)); r = np.random.default_rng(6); T_ = []; q = once(_hedge).m > 0; L.m[q] = MATS['fog2']; L.s[q] = once(_hedge).s[q]
    for i in range(34): X = (1 if i % 2 else -1) * (104 + 420 * r.random() ** 1.3); T_.append((.24 + (r.random() * 5 + v * t) % 5., X, 24 + 16 * r.random(), i))
    for z, X, w, i in sorted(T_, reverse=True):
        x, w, y = 240 + X / z, max(3, w / z), HOR + 96 / z
        if not -w < x < W + w: continue
        m, s_ = ('near', .36) if z < 1. else ('fog3', .40) if z < 2.2 else ('fog2', .36) if z < 3.6 else ('fog1', .34); a, b = max(-PAD, round(x - w / 2)), min(W + PAD, round(x + w / 2)); q = np.s_[:int(min(y, H + PAD - 1)) + PAD, a + PAD:b + PAD]
        if b <= a: continue
        u = (np.arange(a, b) - x) / (w / 2); L.m[q] = MATS[m]; L.s[q] = np.clip(s_ - .13 * u + .07 * _ground()[(np.arange(a, b) / max(1, w / 40)).astype(int) % 256, i * 9][None], 0, 1); 
        if z < 1.: [dot(L, a - n if sd < 0 else b, yy, n, h_, m, .3) for sd in (-1, 1) for yy, h_, n in ragged(i * 2 + (sd > 0)) if yy < y - 6]   # near the lens their edges tear
    return L
def c4_near(t, T, c):
    f = t / T; k = int(t * 17) % 6; h = int(246 + 46 * f); img = compose([(once(P.sky, 'cloud'), 0, -CAM, 1), (strip_view(once(P.strip_, 0), 300, 600, CAM), 0, -30, .9), (ahead(t, 1.9), 0, 0, .9)]); img = fog(img, t, .7, 60, (74, 104, 126)); x = 214 + round(4 * np.sin(t * 5))
    L = leaves(Layer(), t, [(q * .176, x + (6 if q % 2 else -6)) for q in range(int(t / .176) + 1)], 1); g = Layer(); hx, hy = x - 7 + (1, 0, -1)[k % 3] * (1 if k < 3 else -1), 286 + (2, 0, -3)[k % 3] + FEET - 363; q = g.line(wren.crv([(hx, hy), (hx - 13, hy + 22), (hx - 8 + 5 * np.sin(t * 13), hy + 42), (hx + 16, FEET - 16), (244, 196)], False), 1); g.put(sh(q, 0, -1) & ~q, 'fog1', .7); g.put(q, 'void', .3)
    return over(fog(over(img, [(oper('front', h, 268, 2.6 * t, 2, round(-14 + 13 * f)), 0, 0, 1)]), t + 9, .5, 150), [(g, 0, 0, 1), (him('phone_run_front', k, x=x), 0, 0, .86), (L, 0, 0, 1)])

# ---------------------------------------------------------------- c4_feet: the lens lies in the leaves
GN, GF, SZ = 202, 193, 104; HH_ = SZ / .118   # the near and the far foot's line; length of her foot; her height at that size
def _low():   # wet ground from very low, great soft trunks behind
    L = Layer(); g, b = streaks(L.m.shape, 21, 8, 40), blobs(L.m.shape, 22, 22, 3); L.put(L.m == 0, 'fog1', np.clip(.44 - .0012 * L.yy + .10 * b, 0, 1))
    for x, w, m, s_ in ((52, 22, 'fog1', .30), (214, 18, 'fog1', .28), (300, 26, 'fog1', .30), (428, 20, 'fog1', .26), (120, 40, 'fog2', .32), (372, 50, 'fog2', .30), (470, 74, 'fog3', .34), (8, 60, 'fog3', .34)): trunk(L, x, -PAD, 176, w, m, x, s_, -1, 3)
    for x in range(-20, 510, 13): foliage(L, [(x, 166 + (x * 7) % 9, 17, 9)], 'fog2' if x % 2 else 'fog3', x + 60, base=.30, amp=.25, dens=.6)
    top = 172 + 2.5 * np.sin(L.xx / 23) + 1.5 * np.sin(L.xx / 7); d = (L.yy - 170) / 100; L.put(L.yy > top, 'fog3', np.clip(.36 + .10 * g * (.4 + d) + .08 * b - .10 * d, 0, 1)); L.put((L.yy > 184 + 2 * np.sin(L.xx / 31)) & (L.yy < 232 + 4 * np.sin(L.xx / 40)), 'grass', np.clip(.36 + .10 * g + .08 * b, 0, 1)); r = np.random.default_rng(12)
    for i in range(190):   # fallen leaves, bigger to the front
        y = 178 + 90 * r.random() ** 1.2; z = (y - 160) / 40; x = r.integers(-20, 500); n = 3 + 5 * z * r.uniform(.6, 1.1); k = L.poly([(x - n, y), (x - n * .3, y - z * 1.3), (x + n, y - .4 * z), (x + n * .3, y + z * 1.2)]); L.put(k, 'plum' if i % 3 else 'leaf', r.uniform(.34, .60)); L.rim(k, 0, -1, .16, -.1)
    return L
def _reeds():
    L = Layer(); r = np.random.default_rng(3)
    for x in range(-20, 506, 9): n = int(r.integers(10, 40)) + (24 if x < 60 or x > 430 else 0); L.put(L.line(wren.crv([(x, 280), (x + r.integers(-4, 5), 270 - n * .5), (x + r.integers(-14, 15), 270 - n)], False), 2 if n > 34 else 1), 'near', r.uniform(.3, .55))
    return L
def puddle(L, x, y, n, h, fill, t, kind='shoe'):   # a print seen from low down, n px long: a dark hollow; the water runs in from its edges and carries the sky
    e = L.ell(x + n * .42, y, n * .56, h) if kind != 'bare' else L.ell(x + n * .60, y, n * .40, h) | L.ell(x + n * .08, y, n * .20, h * .8) | L.rect(x, y - h * .3, n * .7, h * .8); L.put(e, 'near', .22); L.put(e & ~sh(e, 0, 1), 'near', .08); L.put(~e & sh(e, 0, 1), 'grass', .62)
    if fill > 0: q = e & (np.abs(L.yy - y - .4) > h * (1 - fill) * .9) | e & (np.abs(L.xx - x - n * .4) > n * .6 * (1 - fill)); L.put(q, 'sky', .52); s_ = np.sin(L.xx * .30 + t * 5 + L.yy * 1.7); L.put(q & (s_ > .55), 'sky', .86); L.put(q & sh(~q, 0, 1), 'sky', .30)
def drops(L, t, t0, x, y, n, pw, d=0.):   # water thrown up by a foot
    a = t - t0
    if not 0 <= a < .8: return
    r = np.random.default_rng(int(t0 * 1000) + 1)
    for i in range(n):
        vx, vy = r.uniform(-1, 1) * pw * .8 + d, r.uniform(.4, 1.1) * pw; X, Y = x + r.uniform(-20, 20) + vx * a, y - vy * a + 260 * a * a
        if Y < y + 4: m = i % 5 == 0; dot(L, X, Y, 4 if m else 2, 2, 'plum' if m else 'sky', .6 if m else .92)
def ring(L, t, t0, x, y, r0=14, v=70, life=1.1):
    for j in range(2):
        a = t - t0 - .16 * j
        if 0 < a < life: R = r0 + v * a ** .7; k = L.ell(x, y, R, R * .13); e = k & ~L.ell(x, y, R - 2, R * .13 - 1); L.put(e & (np.tile(BAYER[:4, :4], (80, 133))[:L.m.shape[0], :L.m.shape[1]] < 1.2 * (1 - a / life)), 'sky', .85)
def skirt(bx, xs, sway):   # the end of a very long skirt, coming down from far above the picture; the shins push it forward and back. xs = the ankles
    L = Layer(); T_ = GF - .055 * HH_ + 2; ys = np.linspace(-PAD, T_, 9); f = (ys + PAD) / (T_ + PAD); hi, lo = max(xs) - bx, min(xs) - bx; lt = bx + (-60 + .25 * lo) * (1 - f) + min(-84, lo * .92 - 22) * f + sway * f ** 2; rt = bx + (58 + .30 * hi) * (1 - f) + max(84, hi * .92 + 22) * f + sway * f ** 2
    hem = [(rt[-1] - i * (rt[-1] - lt[-1]) / 14, T_ + 2.5 * np.sin(i * 1.7 + sway)) for i in range(15)]; k = L.poly([*zip(rt, ys), *hem, *list(zip(lt, ys))[::-1]]); L.put(wren.grow(k) & ~k, 'void', .2); L.put(k, 'near', .56)
    for i in range(1, 12): u = i / 12; q = L.line([(a + (b - a) * u, y) for a, b, y in zip(lt, rt, ys)], 5) & k; L.put(q, 'near', .36); L.put(sh(q, 4, 0) & k & ~q, 'near', .72)
    L.put(k & ~sh(k, 2, 0), 'fog3', .66); L.put(k & ~sh(k, 0, -3), 'near', .30); L.put(k & (np.abs(L.yy - T_ + 6) < 1), 'near', .80); return L
def c4_feet(t, T, c):   # he is through and gone; the leaves settle; then somebody else
    img = fog(compose([(once(_low), 0, 0, .95)]), t, .9, 80); ta, st = .36 * T, 1.25; xa = 118; v = .25 * HH_ / st; half = .15 * HH_; L = Layer(); F = Layer(); his = ((.27, 300, GN), (.10, 84, GN + 3))   # his left leg is the far one
    for q, x, _ in his: puddle(L, x - 20, GN + 3, 58, 4, float(np.clip((t - q - .15) / .8, 0, 1)), t) if t > q + .10 else None; ring(L, t, q + .02, x + 6, GN + 4)
    legs = []
    for q, x, y in his:   # two steps of his run, legs only
        a = t - q; X, Y, an = (x, y, 1) if abs(a) < .05 else (x + (a - .05) * 1500, y - 330 * (a - .05) - 6, 2) if a > 0 else (x + (a + .05) * 1500, y + 210 * (a + .05), 0)
        if t < .6 and -70 < X < W + 70: legs.append((place(once(wren.run_feet_low, an, int(x == 300)), round(X) - 240, round(Y) - 200), 0, 0, .9)); [dot(F, X - 40 - 13 * i, Y - 8 - 11 * i, 30 + 9 * i, 1, 'white', .5) for i in range(3) if abs(a) >= .05]
        drops(F, t, q, x + 16, y, 34, 150, 60)
    ph = (t - ta) / (2 * st); bx = xa - half + v * (t - ta); feet = [(kind, bx + half * p[0], y - .10 * HH_ * p[1], p[2], ta + 2 * st * o, X0, y) for kind, y, o, X0 in (('shoe', GF, 0., xa), ('bare', GN, .5, xa + .25 * HH_)) for p in [dialop.stride(ph - o)]] if t > ta - .75 else []   # her left foot has the shoe and is further from us
    for kind, x, y, a, land, X0, y0 in feet:
        if t >= land: puddle(L, X0 - .24 * SZ, y0 + 1, SZ, 4.5, float(np.clip((t - land - .30) / 1.4, 0, 1)), t, kind); ring(L, t, land + .03, X0 + 26, y0 + 2, 50, 46, 1.4)
    parts = [(L, 0, 0, 1.)]
    for kind, x, y, a, land, X0, y0 in feet:
        G = Layer(); sho = kind == 'shoe'; an = dialop.foot_side(G, x, y, SZ, a, sho, 1 if sho else 0); o = (bx - x) * .16; leg = G.poly([(an[0] - 12, an[1] + 3), (an[0] + 11, an[1] + 3), (an[0] + 13 + o, -PAD), (an[0] - 13 + o, -PAD)]) & (G.m == 0); m = 'coat' if sho else 'pale'; G.put(leg, m, .46 if sho else .40); G.put(leg & ~sh(leg, 3, 0), m, .62); G.put(wren.grow(leg) & ~leg & (G.m == 0), 'void', .2); parts.append((G, 0, 0, .95)); drops(F, t, land, X0 + 26, y0, 9, 60)
    if feet: parts.append((skirt(bx, [q[1] for q in feet], -7 * np.sin(2 * np.pi * (2 * ph - .2))), 0, 0, .9))
    lf = t - .5; X = 226 + 26 * np.sin(lf * 2.6); Y = 40 + 92 * lf   # one leaf still comes down
    if 0 < lf and Y < 206: w = 4 + round(3 * abs(np.sin(lf * 5))); dot(F, X, Y, w, 2, 'plum', .72); dot(F, X + 1, Y - 1, w - 2, 1, 'plum', .85)
    return over(fog(over(img, parts), t + 20, .35, 150), legs + [(F, 0, 0, 1), (once(_reeds), 0, 0, .8)])

# ---------------------------------------------------------------- the way back: the cord pulls
BV = 190   # px a second, three times as fast as she needs
def c10_woods(t, T, c):   # far behind him, close behind him, over him
    ts = [T * f for f in (.27, .56, .84)]; x0 = (408, 382, 356, 338); st = sum(t >= q for q in ts); a = t - ([0] + ts)[st]; cam = 3000 - BV * t; h = (146, 172, 202, 230)[st]; vk = 2.6; Vl = (14, 8, -4, -16)[st]; dy = (-9, -6, -3, 0)[st]
    her = oper('walk', h, x0[st] + Vl * a, (.7, 4.7)[st % 2] + vk * a, (1, 2, 2, 2)[st], dy, -1, 1 + (5, 6, 8, 10)[st]); x = 262 - round(8 * np.sin(t * 1.3)); pose = gait('phone_stumble', BV * t); man = him(*pose, x=x); hx, hy = x - 48, 292 + FEET - 363; lean = lambda q, b: b + 7 * np.sin(q * 7.3)
    hg = hangers(Layer(), rows(MIDH, -cam * .75, 560), t, lean(t, 20)); near_ = hangers(Layer(), rows(LEANH, -cam * 1.7), t, lean(t + .4, 24)); L = leaves(Layer(), t, [(q * .158, x + 2) for q in range(int(t / .158) + 1)], -BV); big = [(q_ + (t - q) * BV * LENS_, 116, 3 + i) for i, (q, q_) in enumerate(zip(ts, x0[1:]))] + [(q + t * BV * LENS_ * 1.2, 30, 7) for q in (-300, -2300, -4300)]
    img = rush(t, cam, [((4, 4, 5, 5)[st], her), (3, hg)], behind_him([3300 - 370 * i - 50 * (i % 3) for i in range(9)], cam), [(tight(t * 2, hx, hy, 150), 0, 0, 1), (man, 0, 0, .82), (L, 0, 0, 1), (near_, 0, 0, 1)], [lensbar(*q) for q in big if -170 < q[0] < W + 170])
    return img if any(abs(q[0] - x0[st] - Vl * a) < q[1] / 2 + 20 for q in big) else amber(img, her)
def cordline(L, x, y, y0, sag):   # from his hand to the left edge; sag 0 = a straight tight line
    u = np.linspace(0, 1, 24); k = L.line(list(zip(x + (-PAD - x) * u, y + (y0 - y) * u + sag * 4 * u * (1 - u))), 1); L.put(sh(k, 0, -1) & ~k, 'fog1', .8); L.put(k, 'void', .2); return L
@lru_cache(8)
def _down(b): return _down_(b, zlib.crc32(open(dialop.__file__, 'rb').read()))
@cached
def _down_(b, _):   # she stands with both feet down, folded b degrees at the waist (20..), h 186, facing left. dialop turns her head at once from 20 degrees on: here it comes round little by little; and her arms stay as they were, folded
    h = 186; keep = dialop.head, dialop.head_hair, dialop.her_face; yaw = lambda a: 90 - 32 * min(1, max(0, (b - 18) / 24)) if a == 58 else a
    dialop.head = lambda L, x, y, R, w, *q: keep[0](L, x, y, R, yaw(w), *q); dialop.head_hair = lambda L, x, y, R, w, *q: keep[1](L, x, y, R, yaw(w), *q); dialop.her_face = lambda L, x, y, R, w, *q: keep[2](L, x, y, R, yaw(w), *q)
    try: L = dialop._walk(0, h, 1, 1, 0, b, 0, 10).copy()
    finally: dialop.head, dialop.head_hair, dialop.her_face = keep
    a = np.radians(b); c, s_ = np.cos(a), np.sin(a); x, wy = 240, 236 - h * .525; B = lambda pts: [(x + (u * h + .012 * h * (1 - (v - .24) / .24)) * c - (v - .475) * h * s_, wy + (u * h + .012 * h * (1 - (v - .24) / .24)) * s_ + (v - .475) * h * c) for u, v in pts]; part, tone, mat = dialop.part, dialop.tone, dialop.ed.DRESS[0]; M = Layer()
    k = part(M, M.line(dialop.crv(B([(-.012, .262), (-.020, .34), (-.012, .425), (.020, .475), (.048, .505)]), False), 6), mat, 3); tone(M, k & ~sh(k, 1, 1), 4); tone(M, k & ~sh(k, 0, -1), 2)
    M.put(M.line(B([(.044, .500), (.055, .510)]), 7), 'white', dialop.S(6)); k = part(M, M.poly(B([(.055, .494), (.082, .505), (.094, .530), (.098, .562), (.090, .566), (.080, .545), (.062, .533), (.052, .525)])), dialop.SK, 4); tone(M, k & ~sh(k, 0, 1), 6); tone(M, k & M.line(B([(.066, .512), (.088, .550)]), 1), 3); dialop.ink(M)
    L = dialop.flip(dialop.merge(L, M)); L.s *= .62; return L
DOWN = 58   # how deep she bends
def c10_fall(t, T, c):   # the hollow of pole 41, from the other side. He falls at its edge; she comes up behind him, stops, bends down over him; then the cord snaps tight. c10_drag goes on from here
    import gap
    up_ = -46; f = T / 6.5; a = .105 * T; s0 = 2.55 * f; b0 = 3.05 * f; g = T - .6; dx = round(196 + 24 * (1 - float(np.clip(t / (a + .35), 0, 1))) ** 1.6); X = 300; jerk = max(0, t - g - .06); w_ = round(30 * min(jerk / .54, 1) ** 1.5)
    if t < a: pose, hand, x = gait('phone_stumble', BV * .8 * t), (70, 292), X + 4 + round(82 * (1 - t / a))
    elif t < a + .16: pose, hand, x = ('half',), (72, 308), X
    else: pose, hand, x = ('phone_fallen',), (62, 334), X - round(5 * float(ease((t - a) / .4))) - w_
    dy = up_; hh = 186; X0 = 352; vk = 2.9; ly = up_ + 1; bend = 6 + (DOWN - 6) * float(ease((t - b0) / (g - .35 * f - b0))); n = round(bend / 2) * 2   # one last step, she stands, and folds over him, hole by hole her dial lights up
    her = place(_down(n), X0 - 240, ly) if n >= 20 else oper('walk', hh, X0 + GAIT * hh * vk * max(0, s0 - t), 4 - vk * max(0, s0 - t), 2, ly, -1, 11, n)
    sag = 46 * float(ease((t - a - .5) / 1.6)) * (1 - float(np.clip((t - g) / .1, 0, 1))); hx, hy = x + hand[0] - 118, hand[1] + FEET - 363 + dy; L = cordline(Layer(), hx, hy, 118, sag if sag > 1 else (int(t * 18) % 3 == 0) * 1.); D = Layer()
    for i in range(5): drops(D, t, g + .04 + .012 * i, 40 + 42 * i, 158 - 3 * abs(i - 2), 6, 60)   # the water flies off the cord
    leaves(D, t, [(g + .1 + .1 * i, x + 30) for i in range(5)], -60, FEET + dy)
    rings = [(430 - 4, 214, a + .5, .5), (496, 216, a + 2.6, .4), (466, 220, a + 4.1, .4), (300, 212, g + .25, .8)]
    return amber(gap.hollow(t, dx, (her, L, him(*pose, x=x, dy=dy), D), rings=rings, cord=False), her)

if __name__ == '__main__':   # python3 hunt.py [shot ...]: strips of 12 pictures; shot@seconds: 8 neighbouring frames
    import time, film; O = '/tmp/claude-0/s/391580751063/scratchpad/op/hunt/'; film._mod['hunt'] = sys.modules['__main__']
    for n in sys.argv[1:]:
        n, _, at = n.partition('@'); T, a = film.LEN[n], film.S[n]; ts = [float(at) + i / 30 for i in range(8)] if at else [T * (i + .5) / 12 for i in range(12)]; q = time.time(); g = globals()[n]; g(0, T, film.Ctx(a)); r = time.time()
        f = [film.subtitle(g(x, T, film.Ctx(a)), a + x) for x in ts]; print(n, round(r - q, 1), 's build,', round((time.time() - r) / len(ts) * 1000), 'ms a frame'); w_ = 4 if at else 3
        Image.fromarray(np.vstack([np.hstack(f[i:i + w_]) for i in range(0, len(f), w_)])).save(f'{O}{n}{"_" + at if at else ""}.png')
