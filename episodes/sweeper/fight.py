# The fight, 30 s: two bodies on keyframes. Feet are kept in WORLD x, so a planted foot never slides; hips carry the weight, hands and blade meet at real points.
#  1 lunge thrust / roll back and stick (Tai Chi)   2 high cut / drop stance and leg sweep   3 overhead chop / two-handed block, the broom breaks
#  4 empty hands: lean, wrist slap, wrist lock      5 crushing fist (Xingyi beng quan): heel, hip, shoulder, fist, half-step after it
from sets import *
from cast import _bend
def K(t, x, h, lean, rear, front, nh, fh=None, ang=0., d=1, head=0., eye=1., prop=0, snap=0): (rear, ry), (front, fy) = (q if isinstance(q, tuple) else (q, 0) for q in (rear, front)); return dict(t=t, x=x, h=h, lean=lean, rear=rear, front=front, ry=ry, fy=fy, nh=nh, fh=fh or (4, 44), ang=ang, d=d, head=head, eye=eye, prop=prop, snap=snap)   # rear, front = world x of the feet, or (x, height) for a kick; snap 1 = whips into this key
GAO = [K(0, -46, 46, 0, -54, -36, (16, 58), (-10, 48), 12), K(.5, -53, 37, -7, -64, -36, (-6, 62), (20, 62), 4), K(.76, -27, 33, 17, -62, 2, (33, 62), (-24, 60), 3, snap=1), K(.98, -23, 33, 19, -62, 4, (32, 68), (-24, 58), 38), K(1.32, -4, 38, 30, -34, 6, (33, 74), (-20, 62), 52, head=-8), K(1.62, 26, 43, 32, -2, 38, (28, 50), (-22, 66), -14, head=-12), K(1.9, 54, 42, 24, 44, 62, (22, 48), (-20, 60), -20), K(2.25, 72, 40, 4, 62, 88, (14, 50), (-12, 52), 62),
 K(2.5, 76, 44, 0, 88, 66, (8, 56), (-6, 50), 72, d=-1), K(2.8, 80, 38, -8, 92, 66, (-6, 78), (18, 60), 150, d=-1), K(3.0, 60, 37, 14, 88, 44, (29, 82), (-18, 60), 10, d=-1, snap=1), K(3.14, 57, 38, 14, 88, 42, (26, 82), (-20, 58), 22, d=-1), K(3.24, 57, 33, 8, 74, 44, (18, 74), (-10, 60), 56, d=-1), K(3.45, 62, 58, 6, 74, 54, (16, 80), (-14, 82), 78, d=-1), K(3.72, 72, 30, 16, 86, 60, (13, 50), (-12, 50), 72, d=-1), K(4.02, 76, 43, 0, 88, 66, (14, 56), (-4, 52), 70, d=-1),
 K(4.3, 88, 47, -14, 100, 76, (2, 98), (-2, 92), 128, d=-1), K(4.55, 85, 42, 14, 100, 64, (26, 95), (17, 91), 5, d=-1, snap=1), K(4.95, 82, 38, 20, 100, 64, (27, 88), (18, 84), 3, d=-1), K(5.1, 78, 32, 34, 100, 58, (27, 40), (18, 40), -51, d=-1, snap=1), K(5.45, 78, 33, 34, 100, 58, (27, 40), (18, 40), -51, d=-1), K(5.85, 66, 40, 6, 82, 48, (8, 50), (-8, 50), 24, d=-1),
 K(6.08, 50, 38, 4, 68, 36, (30, 76), (-18, 56), 58, d=-1, snap=1), K(6.3, 47, 42, -6, 62, 36, (2, 88), (14, 60), 118, d=-1), K(6.52, 42, 39, 8, 60, 28, (20, 90), (-16, 60), 90, d=-1, snap=1), K(6.78, 41, 38, 6, 60, 28, (19, 87), (-16, 62), 94, d=-1), K(6.98, 38, 36, 16, 58, 24, (26, 64), (-18, 62), 86, d=-1, snap=1), K(7.2, 38, 35, 16, 58, 24, (27, 56), (-16, 66), 96, d=-1), K(7.29, 38, 35, 16, 58, 24, (29, 51), (-15, 67), 100, d=-1), K(7.3, 38, 35, 16, 58, 24, (29, 51), (-15, 67), 100, d=-1, prop=1), K(7.55, 38, 34, 27, 58, 24, (29, 38), (-14, 68), d=-1, prop=1, head=-14), K(7.62, 38, 34, 27, 58, 24, (29, 38), (-14, 68), d=-1, prop=1, head=-14), K(8.0, 48, 42, 2, 62, 38, (10, 56), (6, 58), d=-1, prop=1),
 K(8.25, 50, 38, -8, 66, 38, (-4, 66), (20, 66), d=-1, prop=1), K(8.5, 38, 35, 18, 62, 18, (36, 74), (-16, 56), d=-1, prop=1, snap=1), K(9.38, 39, 36, 14, 62, 18, (36, 80), (-14, 58), d=-1, prop=1), K(9.42, 43, 37, 24, 64, 26, (30, 82), (22, 74), d=-1, prop=1, eye=2), K(9.6, 72, 33, 44, 86, 58, (34, 50), (32, 44), d=-1, prop=1, eye=2, snap=1), K(10.15, 124, 29, 34, 140, 110, (30, 40), (30, 34), d=-1, prop=1, eye=0, head=10), K(10.6, 134, 20, 30, 154, 122, (24, 14), (18, 40), d=-1, prop=1, eye=0, head=12), K(12., 134, 19, 32, 154, 122, (23, 9), (12, 34), d=-1, prop=1, eye=0, head=14)]
KAEN = [K(0, 40, 46, 5, 48, 33, (12, 42), None, -70, -1, 8, .4), K(.5, 43, 46, 5, 50, 33, (10, 44), None, -76, -1, 8, .4), K(.76, 64, 40, -8, 78, 48, (22, 56), None, 70, -1, snap=1), K(.98, 66, 37, -8, 78, 48, (26, 62), None, 84, -1), K(1.22, 62, 38, -3, 74, 48, (22, 62), None, 88, -1), K(1.42, 40, 39, 4, 42, 42, (16, 58), None, 92, 1), K(1.7, 16, 41, 0, 4, 33, (20, 52), None, 86, 1), K(2.25, 14, 45, 2, 4, 24, (20, 48), None, 82, 1, eye=.6), K(2.72, 14, 45, 2, 4, 24, (20, 48), None, 84, 1, eye=.6),
 K(2.96, 6, 21, 14, -2, 34, (-3, 38), None, 146, 1, snap=1), K(3.12, 5, 20, 14, -2, 34, (-5, 38), None, 147, 1), K(3.30, 11, 20, 18, -2, 36, (3, 32), None, 149, 1, snap=1), K(3.6, 13, 22, 12, -2, 36, (12, 33), None, 146, 1), K(4.1, 14, 40, 0, 0, 32, (24, 50), None, 86, 1), K(4.38, 14, 40, 0, 0, 34, (24, 62), None, 92, 1), K(4.55, 14, 35, 2, 0, 34, (20, 89), None, 126, 1, snap=1), K(4.95, 13, 28, 4, 0, 34, (20, 82), None, 126, 1), K(5.0, -8, 35, -11, -23, 6, (22, 66), (22, 54), 126, 1, prop=1), K(5.06, -15, 40, -14, -32, -2, (18, 60), (10, 54), 0, 1, prop=1), K(5.2, -14, 42, -8, -32, -2, (16, 56), (4, 52), 0, 1, prop=1), K(5.7, -14, 42, 0, -32, -2, (20, 60), (12, 50), 0, 1, prop=1),
 K(6.08, -17, 38, -20, -32, 0, (20, 62), (8, 48), 0, 1, prop=1, head=-6, snap=1), K(6.36, -12, 40, -4, -28, 6, (18, 66), (12, 60), 0, 1, prop=1), K(6.52, -4, 39, 0, -28, 10, (26, 86), (24, 80), 0, 1, prop=1, snap=1), K(6.78, -4, 38, 0, -28, 10, (26, 83), (24, 77), 0, 1, prop=1), K(6.98, -8, 36, -8, -28, 8, (20, 62), (18, 57), 0, 1, prop=1, snap=1), K(7.2, -9, 35, -6, -28, 8, (19, 54), (17, 50), 0, 1, prop=1), K(7.55, -9, 31, 2, -28, 8, (17, 38), (16, 46), 0, 1, prop=1), K(7.62, -9, 31, 2, -28, 8, (17, 38), (16, 46), 0, 1, prop=1), K(8.0, -14, 39, 0, -30, 2, (18, 58), (14, 50), 0, 1, prop=1),
 K(8.3, -16, 39, 0, -34, 0, (16, 58), (16, 54), 0, 1, prop=1), K(8.5, -18, 37, -3, -38, -4, (6, 48), (19, 73), 0, 1, prop=1, snap=1), K(9.3, -22, 28, -5, -40, -4, (-7, 38), (24, 78), 0, 1, prop=1, eye=2), K(9.38, -11, 31, 9, -40, 8, (32, 60), (-6, 44), 0, 1, prop=1, eye=2, snap=1), K(9.42, -9, 31, 10, -40, 8, (35, 60), (-8, 42), 0, 1, prop=1, eye=2), K(9.6, -5, 31, 9, -28, 8, (37, 60), (-8, 42), 0, 1, prop=1, eye=2), K(10.7, -5, 32, 7, -28, 8, (37, 59), (-8, 42), 0, 1, prop=1, eye=2), K(11.3, -2, 41, 2, -14, 8, (18, 66), (14, 66), 0, 1, prop=1, eye=1), K(12., 1, 46, 1, -6, 8, (10, 38), (4, 38), 0, 1, prop=1, eye=.4)]
def pose(keys, t):   # -> x, facing, pose for fig()
    i = max(0, min(len(keys) - 2, next((j for j, k in enumerate(keys) if k['t'] > t), len(keys)) - 1)); a, b = keys[i], keys[i + 1]; u = float(np.clip((t - a['t']) / (b['t'] - a['t']), 0, 1)); e = u ** 2.2 if b['snap'] else u * u * (3 - 2 * u); L_ = lambda q: a[q] + (b[q] - a[q]) * e
    x = L_('x'); d = a['d']; HY = dict(rear='ry', front='fy'); dd = b['d']; low = lambda q: np.sin(np.pi * u) * min(8, abs(b[q] - a[q]) * .32) if a['d'] == b['d'] else 4 * np.sin(np.pi * u)
    air = max(0, L_('h') - 47.5) if keys is GAO else 0   # both feet off the ground in the jump
    foot = lambda q: ((a[q] + (b[q] - a[q]) * (u * u * (3 - 2 * u)) - x) * d, low(q) * (a[HY[q]] + b[HY[q]] == 0) + L_(HY[q]) + air * 1.35); hand = lambda q: tuple(np.array(a[q], float) * (1 - e) + np.array(b[q], float) * e)
    if d != dd: d = d if u < .5 else dd; foot = lambda q: ((a[q] + (b[q] - a[q]) * u - x) * d, 3 * np.sin(np.pi * u))
    return x, d, dict(REST, hip=(0, L_('h')), lean=L_('lean'), head=L_('head'), eye=a['eye'] if u < .5 else b['eye'], nf=foot('rear'), ff=foot('front'), nh=hand('nh'), fh=hand('fh'), ang=L_('ang'), prop=None if a['prop'] else 'sword' if keys is GAO else 'broom')
def hair(keys, t): v = lambda q: (pose(keys, q + .02)[0] - pose(keys, q - .02)[0]) / .04; return float(np.clip(np.mean([v(t - o) for o in (.04, .10, .16)]) * pose(keys, t)[1] / 75, -1.6, 1.8))   # cloth and hair lag behind the hips
def body(L, keys, t, cx, s, who, li=1.):
    x, d, p = pose(keys, t); p['wind'] = hair(keys, t)
    if p['prop'] == 'broom': p['fh'] = tuple(np.array(p['nh']) + A(p['ang']) * (15 if p['ang'] < 90 else -15))   # the second hand is on the same shaft
    return fig(L, 240 + (x - cx) * s, GY, s, who, p, d, li), x
# ---- film time -> fight time: (seconds on screen, from, to, camera x from/to, size from/to). Slow where the technique is, fast where the force is
SEG = [(1.15, 0, .5, 0, -8, 1.3, 1.35), (.42, .5, .98, -8, 14, 1.35, 1.45), (.12, .98, .98, 14, 14, 1.5, 1.5), (1.10, .98, 1.22, 18, 20, 1.75, 1.75), (1.50, 1.22, 2.35, 26, 42, 1.4, 1.25), (.75, 2.35, 2.82, 44, 44, 1.3, 1.3), (.22, 2.82, 2.97, 44, 36, 1.35, 1.4), (.60, 2.97, 3.06, 34, 34, 1.7, 1.7), (1.35, 3.06, 4.02, 38, 44, 1.4, 1.3),
 (.85, 'gao', 0), (.85, 4.02, 4.38, 46, 46, 1.3, 1.3), (.24, 4.38, 4.55, 46, 44, 1.3, 1.45), (.15, 4.55, 4.55, 44, 44, 1.5, 1.5), (1.25, 4.55, 4.95, 42, 40, 1.7, 1.8), (.3, 4.95, 5.12, 38, 34, 1.4, 1.35), (.9, 5.12, 5.8, 32, 28, 1.35, 1.35), (1.7, 'kaen', 0), (.45, 5.8, 6.1, 24, 20, 1.4, 1.4), (.55, 6.1, 6.52, 18, 12, 1.4, 1.45), (.10, 6.52, 6.52, 10, 10, 1.6, 1.6), (.50, 6.52, 6.98, 10, 2, 1.45, 1.45), (.10, 6.98, 6.98, 1, 1, 1.8, 1.8), (.9, 6.98, 7.25, 0, -2, 1.9, 1.95), (.75, 7.25, 7.62, 0, 0, 1.7, 1.6), (.75, 7.62, 8.02, 6, 10, 1.4, 1.35), (.7, 8.02, 8.5, 10, 4, 1.35, 1.45),
 (1.0, 8.5, 8.75, 2, 0, 1.6, 1.65), (1.0, 8.75, 9.0, -30, -30, 3.4, 3.5), (1.35, 9.0, 9.3, -8, -8, 1.95, 2.1), (.13, 9.3, 9.42, 2, 8, 1.7, 1.7), (.42, 'hit', 0), (.55, 'shock', 0), (1.9, 9.42, 10.6, 30, 62, 1.35, 1.05), (2.3, 'mountain', 0), (2.85, 10.6, 12., 58, 52, 1.05, 1.1)]
_t = np.cumsum([0] + [q[0] for q in SEG]); LEN = float(_t[-1])
def when(ft): return next(float(_t[i] + q[0] * (ft - q[1]) / max(1e-6, q[2] - q[1])) for i, q in enumerate(SEG) if not isinstance(q[1], str) and q[1] <= ft <= q[2] and q[2] > q[1])   # second of the scene at which a moment of the fight is seen
start = lambda n: float(next(_t[i] for i, q in enumerate(SEG) if q[1] == n))
CLASH = [(.80, 1.10, 'blade'), (4.55, 4.95, 'shaft')]
PUFF = [(.76, 2, 9), (1.90, 62, 6), (2.25, 88, 9), (2.96, 40, 8), (3.72, 62, 16), (4.55, 34, 8), (4.55, 64, 8), (5.1, 20, 18), (6.52, 16, 7), (6.98, 2, 7), (8.48, -76, 12), (8.5, 14, 7), (9.38, 8, 14), (9.42, -34, 12)]
def spray(img, t, cx, s):   # snow thrown up where weight lands
    r = np.random.default_rng(5)
    for t0, x, n in PUFF:
        q = t - t0
        for _ in range(n * 2):
            u, v, z = r.uniform(-38, 38), r.uniform(26, 90), r.integers(1, 4)
            if 0 < q < .55:
                X, Y = int(240 + (x + u * q - cx) * s), int(GY + 1 - (v * q - 190 * q * q) * s)
                if 0 <= X < W - 3 and 0 <= Y < min(GY + 6, H - 3): img[Y:Y + z, X:X + z] = (206, 218, 210) if z < 3 else (150, 180, 188)
    return img
def arc(img, t, dt, cx, s):   # the path the blade has just cut, as a pale crescent
    if not any(a['snap'] and a['t'] - .14 < t < a['t'] + .05 for a in GAO if not a['prop']) or dt <= 0: return img
    q = Layer(); P_ = [body(q, GAO, t - .10 + .02 * i, cx, s, 'gao')[0] for i in range(6)] if False else []
    for i in range(7):
        x, d, p = pose(GAO, t - .012 * (6 - i)); T = np.array(p['hip']) + A(90 - p['lean']) * 27; h = np.array(p['nh']); v = h - T; h = T + v / max(1, np.hypot(*v) / 33.5); f = lambda k: (240 + (x + d * (h + A(p['ang']) * k)[0] - cx) * s, GY - (h + A(p['ang']) * k)[1] * s); P_.append((f(50), f(36 - 3 * (6 - i) * 0 + 1.6 * i)))
    k = Layer().poly([a for a, _ in P_] + [b for _, b in P_][::-1])[PAD:PAD + H, PAD:PAD + W]; img = img.copy(); img[k & (BAYER < .72)] = (236, 238, 220); return img
def spark(img, x, y, t, n=9, col=(255, 226, 140)):
    r = np.random.default_rng(int(t * 60)); img = V.bloom(img, x, y, 26, (255, 200, 110), .8) if hasattr(V, 'bloom') else bloom(img, x, y, 26, (255, 200, 110), .8)
    im = Image.fromarray(img); d = ImageDraw.Draw(im); [d.line([(x + np.cos(a) * l, y + np.sin(a) * l), (x + np.cos(a) * m, y + np.sin(a) * m)], fill=col) for a, l, m in zip(r.uniform(0, 6.3, n), r.uniform(2, 7, n), r.uniform(9, 22, n))]; return np.array(im)
def bits(L, t, cx, s):   # the broken broom, the lost sword
    n = Pen(L, 0, 0, 1.); q = t - 4.98
    if q > 0:
        for i, (x0, y0, vx, vy, w, ln) in enumerate(((26, 80, -34, 50, 300, 26), (8, 104, -86, 70, 400, 30))):
            ln_t = (vy + np.sqrt(vy * vy + 2 * 260 * (y0 - 2))) / 260; k = min(q, ln_t); x, y = x0 + vx * k, y0 + vy * k - 130 * k * k; a = (w * k if q < ln_t else round(w * ln_t / 180) * 180 + 4) + 5; X, Y = 240 + (x - cx) * s, GY - y * s + 2; v = np.array((np.cos(np.radians(a)), -np.sin(np.radians(a)))) * ln / 2 * s; L.put(L.line([(X - v[0], Y - v[1]), (X + v[0], Y + v[1])], max(2, round(2.2 * s))), 'wood', .58)
            if i: L.put(L.poly([(X + v[0], Y + v[1]), (X + v[0] * 1.8 - v[1] * .4, Y + v[1] * 1.8 + v[0] * .4), (X + v[0] * 1.8 + v[1] * .4, Y + v[1] * 1.8 - v[0] * .4)]), 'paper', .5)
    if t > FREE:
        x, y, a = loose(t); X, Y = 240 + (x - cx) * s, GY - y * s; v = np.array((np.cos(np.radians(a)), -np.sin(np.radians(a)))) * s; L.put(L.line([(X - v[0] * 8, Y - v[1] * 8), (X + v[0] * 22, Y + v[1] * 22)], max(2, round(2.4 * s))), 'white', .78); L.put(L.line([(X - v[0] * 14, Y - v[1] * 14), (X - v[0] * 8, Y - v[1] * 8)], max(2, round(2 * s))), 'wood', .4); L.put(L.line([(X - v[0] * 8 - v[1] * 4, Y - v[1] * 8 + v[0] * 4), (X - v[0] * 8 + v[1] * 4, Y - v[1] * 8 - v[0] * 4)], 2), 'glow', .6)
FREE, LAND = 7.3, 8.48
def loose(t): k = min(t, LAND) - FREE; return 4 - 68 * k, 70 + 268 * k - 270 * k * k if t < LAND else 13., 100 + 720 * k / (LAND - FREE) * .93 if t < LAND else 256.   # Gao's sword: up out of the turned wrist, over Kaen's head, into the snow behind him
def groove(t):   # two furrows where Gao was driven back, and the ring blown bare by the punch
    return (28, 28 + 240 * float(np.clip((t - 9.42) / .5, 0, 1)), float(np.clip((t - 9.42) / .35, 0, 1))) if t > 9.42 else None
def crowd(L, t, cx, s, T):   # the other disciples, back at the hall steps; the blow makes them flinch
    k = float(np.clip((t - 9.45) / .2, 0, 1)); z = s * .56
    for i, X in enumerate((-178, -128, 120, 172, 222)):
        x = 240 + (X - cx * .7) * s * .8
        if -30 < x < W + 30: b = np.sin(T * 1.6 + i * 2) * .5; fig(L, x, HZ + 15 + 4 * (i % 2), z, 'pupil', P(lean=2 - 13 * k + b, hip=(-2 * k, 46 - 4 * k), nf=(-8 - 8 * k, 0), ff=(6, 0), nh=(7 + 9 * k, 40 + 26 * k), fh=(-3 + 14 * k, 40 + 22 * k)), 1 if X < 0 else -1, .86)
def wide(t, dt, cx, s, T, li=1.):
    q = dt if dt > 0 else 0; sh_ = max([np.exp(-(t - a) * 9) * b for a, b in ((.98, 1.5), (3.72, 1.5), (4.55, 3), (5.1, 2), (6.52, 1.5), (9.42, 5)) if t >= a] + [0]); cx = cx + sh_ * np.sin(T * 70) / s; charge = float(np.clip((t - 8.55) / .7, 0, 1)) * (t < 9.42); dark = 1 - .42 * charge
    img, lf = court(cx, s, T + 20, [(X, GY + 2, 5 * s, 1) for X in range(-150, -56, 18)], groove(t), li=dark * li, blur=.8 if s > 1.6 else 0, cut=1. if t > 10.5 else 0); C = Layer(); crowd(C, t, cx, s, T); img = put(img, C); L = Layer(); bits(L, t, cx, s); G = body(L, GAO, t, cx, s, 'gao'); Kn = body(L, KAEN, t, cx, s, 'kaen'); lf = np.clip(lf + .25 * charge * np.exp(-((XX - Kn[0][1][0]) / 60) ** 2), 0, 1.15)
    img = put(img, L, lf, [(240 + (G[1] - cx) * s, GY + 1, 22 * s), (240 + (Kn[1] - cx) * s, GY + 1, 22 * s)]); img = spray(img, t, cx, s); img = V.grade(img); img = arc(img, t, dt, cx, s)
    for a, b, w in CLASH:
        if a <= t <= a + .09 or (w == 'blade' and False and int(T * 30) % 3 == 0): h, u = G[0][1], G[0][0]; k = .55 if w == 'blade' else .5; img = spark(img, h[0] + (u[0] - h[0]) * k, h[1] + (u[1] - h[1]) * k, T)
    if charge > .1:   # the snow round him lets go of the ground, gold gathers at the fist
        r = np.random.default_rng(11); f = Kn[0][1]
        for _ in range(int(60 * charge)): x, y, v = r.uniform(-70, 70), r.uniform(0, 60), r.uniform(10, 30); X, Y = int(240 + (Kn[1] + x - cx) * s), int(GY + 4 - ((y + v * (t - 8.55) * 2.4) % 74) * s * charge); 0 <= X < W - 2 and 0 <= Y < H - 2 and img[Y:Y + 2, X:X + 2].__setitem__(slice(None), (214, 226, 214))
        img = bloom(img, f[0], f[1], 16 + 26 * charge, (255, 196, 84), .75 * charge)
    if 9.42 < t < 10.2:   # the wave of the blow, a flat ring over the snow
        u = (t - 9.42) / .6; X = 240 + (34 - cx) * s; d = np.hypot((XX - X) / (330 * u + 1), (YY - GY + 6) / (70 * u + 1)); k = (np.abs(d - 1) < .10 * (1.3 - u)) & (BAYER < 1.1 - u) & (YY > HZ); img[k] = (232, 240, 228)
    return snow(img, T + 20 + 0 * dt, cx * s, wind=8 if t < 9.42 else 8 + 60 * np.exp(-(t - 9.42) * 1.2), lift_=charge * .62)
def close(who, u, T, img_li=.75, **k):   # a face over the blurred courtyard
    img, _ = court(30 if who == 'gao' else 60, 2.0, T + 20, li=img_li, blur=2.4); L = face(who, **k); return snow(V.grade(put(img, L, np.clip(.62 + .5 * np.clip(1.2 - np.hypot(XX - 330, YY - 70) / 260, 0, 1), 0, 1.08))), T + 20)
def frame(T, say=None):   # T = seconds since the fight began
    i = min(len(SEG) - 1, int(np.searchsorted(_t, T, 'right') - 1)); g = SEG[i]; u = float(np.clip((T - _t[i]) / g[0], 0, 1))
    if g[1] == 'gao': return close('gao', u, T, lid=.6, look=-3, mouth=2 if u > .25 else 1, brow=-1., x=20 - 8 * u, y=2 * np.sin(T * 40) * (u > .25))
    if g[1] == 'kaen': k = ease((u - .35) / .3); return close('kaen', u, T, .75 - .25 * k, lid=.0 if .12 < u < .26 else .35 + .25 * k, look=4, power=k, brow=-.35 * k, x=-24 + 8 * u, y=2 - 2 * u)
    if g[1] == 'shock': return close('gao', u, T, lid=1., look=-2, mouth=2, brow=1., x=10 + 14 * u + 2 * np.sin(T * 60), y=6 * u)
    if g[1] == 'hit':   # impact: the silhouettes alone, fist in his ribs, everything else gone
        L = Layer(); a = body(L, GAO, 9.42, 12, 1.9, 'gao'); b = body(L, KAEN, 9.42, 12, 1.9, 'kaen'); q = seen(L); Lg = Layer(); body(Lg, GAO, 9.42, 12, 1.9, 'gao'); Lk = Layer(); body(Lk, KAEN, 9.42, 12, 1.9, 'kaen'); g_ = seen(Lg) & ~seen(Lk); f = b[0][1]; d = np.hypot(XX - f[0], YY - f[1]); an = np.arctan2(YY - f[1], XX - f[0]); ray = np.sin(an * 23 + np.sin(an * 7) * 3) > .55 - .3 * (d > 120); inv = u < .28; img = np.zeros((H, W, 3), np.uint8); img[:] = (250, 240, 206) if inv else (14, 20, 32); img[ray & (d > 34 + 20 * u)] = (246, 190, 84) if inv else (226, 150, 52); img[q] = (10, 12, 22) if inv else (250, 240, 214); img[g_] = (150, 26, 30) if inv else (214, 52, 40); img[d < 11 * (1.4 - u)] = (255, 255, 246); return img
    if g[1] == 'mountain':   # behind the hall: the peak takes a moment to notice
        c = ease((u - .30) / .62) if u > .30 else 0.; V.begin(); img = view(20, max(c, .001) if u > .16 else 0., T); ln = 96 + .30 * (XX - 290 + 80); f = np.clip((u - .10) / .08, 0, 1) * np.clip((.42 - u) / .15, 0, 1); img[(np.abs(YY - ln) < 1.2) & (XX > 120) & (XX < 120 + 330 * f)] = (255, 236, 170); L = Layer(); n = blobs(L.m.shape, 4, 9, 2); k = shape(L, [(-30, 246), (30, 240), (110, 206), (150, 200), (330, 200), (370, 206), (450, 240), (510, 246), (510, 300), (-30, 300)]); L.put(k, 'roof', np.clip(.36 + .08 * np.sin(L.xx * .9), 0, 1)); cap(L, k, 14, 3); img = put(img, L)
        r = np.random.default_rng(3); y0 = 150
        for _ in range(int(80 * c)): x, y, z = r.uniform(170, 440), r.uniform(-34, 26), int(r.integers(4, 15)); d_ = np.hypot(XX - x - 20 * c, (YY - y0 - y + 26 * c) * 1.3) < z * c; img[d_ & (BAYER < .5)] = (150, 178, 186)
        return snow(V.grade(img), T + 20, wind=30)
    sm = g[0] < .2; t = g[1] + (g[2] - g[1]) * u; e = u * u * (3 - 2 * u); return wide(t, 0 if g[1] == g[2] else (g[2] - g[1]) / g[0], g[3] + (g[4] - g[3]) * e, g[5] + (g[6] - g[5]) * e, T)
def check():   # what must stay true: planted feet stand still, legs reach the ground, weapon and hands meet where the technique says
    assert 29.5 < LEN < 30.6, LEN; bad = []
    for n, k in (('gao', GAO), ('kaen', KAEN)):
        for a, b in zip(k, k[1:]):
            assert b['t'] > a['t'], (n, a['t'])
            for u in (.2, .5, .8):
                t = a['t'] + (b['t'] - a['t']) * u; x, d, p = pose(k, t)
                for q, w in (('nf', 'rear'), ('ff', 'front')):
                    if a[w] == b[w] and a['d'] == b['d'] and abs(x + d * p[q][0] - a[w]) > .01: bad.append((n, 'foot slides', t))
                    r = np.hypot(p[q][0], p['hip'][1] - p[q][1] - 3.5); r > 49 and bad.append((n, 'leg too short', round(t, 2), q, round(float(r), 1)))
    hx = lambda k, t: (lambda q: q[0] + q[1] * q[2]['nh'][0])(pose(k, t)); hy = lambda k, t: pose(k, t)[2]['nh'][1]; bad += clips()
    assert abs(hx(KAEN, 7.1) - hx(GAO, 7.1)) < 6 and abs(hy(KAEN, 7.1) - hy(GAO, 7.1)) < 6, 'wrist lock misses'; x, d, p = pose(GAO, 9.42); front = x - (p['hip'][0] + np.sin(np.radians(p['lean'])) * 24) - 8; assert -3 < hx(KAEN, 9.42) - front < 6, ('the fist must stop on his chest', hx(KAEN, 9.42), front); print('ok', round(LEN, 2), 's', bad); return bad
def solid(keys, t):   # a body as round bars in the plane of the fight: (name, from, to, radius)
    x, d, p = pose(keys, t); W_ = lambda q: np.array((x + d * q[0], q[1])); hip = np.array(p['hip'], float); up = A(90 - p['lean']); hu = A(90 - p['lean'] - p['head']); o = [('body', W_(hip), W_(hip + up * 27), 6.5), ('head', W_(hip + up * 31 + hu * 6), W_(hip + up * 31 + hu * 20), 8.)]
    for q in ('nf', 'ff'): k, f = _bend(hip, np.array(p[q], float) + (0, 3.5), 23, 23, 1); o += [('leg', W_(hip), W_(k), 5.), ('leg', W_(k), W_(f), 4.)]
    h = np.array(p['nh'], float); T = hip + up * 27; v = h - T; h = T + v / max(1, np.hypot(*v) / 33.5); w = A(p['ang']); bar = dict(sword=(5, 50), broom=(-26, 55)).get(p['prop']); return o, bar and (W_(h + w * bar[0]), W_(h + w * bar[1]))
def gap(a, b, c, d): P = lambda u, v: u + (v - u) * np.linspace(0, 1, 40)[:, None]; return float(np.min(np.hypot(*(P(a, b)[:, None] - P(c, d)[None]).transpose(2, 0, 1))))
def clips(near=2.):   # a weapon deeper than `near` units inside the other one. Not judged: 1.25 to 2.0 s, where Kaen walks round him on our side
    o = []
    for t in np.arange(0, 10.6, 1 / 40):
        if 1.25 < t < 2.0: continue
        (gb, gw), (kb, kw) = solid(GAO, t), solid(KAEN, t)
        for who, w, B in (('sword in Kaen', gw, kb), ('broom in Gao', kw, gb)):
            for n, a, b, r in (B if w else ()):
                g = gap(*w, a, b) - r
                if g < -near: o.append((who, n, round(float(t), 2), round(g, 1)))
        if t > FREE: x, y, a = loose(t); v = A(a); o += [('loose sword', n, round(float(t), 2)) for n, a_, b_, r in kb + gb if y > 14 and gap(np.array((x, y)) - v * 14, np.array((x, y)) + v * 22, a_, b_) < r - near]
    return o
if __name__ == '__main__':
    if sys.argv[1] == 'check': sys.exit(bool(check()))
    if sys.argv[1] == 'strip': a, b, n = float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]); f = [frame(a + (b - a) * i / (n - 1)) for i in range(n)]; Image.fromarray(np.vstack([np.hstack(f[i:i + 4]) for i in range(0, n, 4)])).save(sys.argv[2])
