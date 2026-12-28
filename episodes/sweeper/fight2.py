# "One straw": the second fight test, 2D. Dain could beat everyone in the yard and must not: each time he uses his real strength a paper seal on his broom burns, and what sleeps under the temple hears it.
# So he sweeps, and everything that goes wrong for the others looks like an accident.  python3 fight2.py check | strip out.png [n] | still T out.png | all out.mp4
from fight import *
import fight as F1, json, wave, film, mixdown as sound
GOLD = (255, 204, 96); MARK = 'ONE STRAW'; Q = lambda *a, p=None, **k: K(*a, prop=p, **k); B_ = 'broom'; S_ = 'saber'
# rear, front = world x of the feet ((x, height) when lifted). Gao comes from the left, the disciple from the right, Dain sweeps between them
GAO = [Q(0, -62, 40, -8, -76, -46, (-6, 66), (20, 62), 6, p=S_), Q(.34, -37, 37, 9, -72, -4, (34, 69), (-26, 58), 1, p=S_, snap=1), Q(.55, -36, 37, 8, -72, -4, (34, 69), (-26, 58), 0, p=S_), Q(.85, -38, 39, 0, -68, -10, (4, 74), (18, 62), 128, p=S_), Q(1.05, -26, 31, 18, -60, 2, (31, 36), (-24, 58), -9, p=S_, snap=1), Q(1.22, -25, 32, 14, -60, 2, (30, 38), (-22, 58), -6, p=S_), Q(1.45, -46, 38, -20, -79, -34, (10, 44), (16, 74), 60, p=S_, eye=.2), Q(1.8, -52, 42, -6, -70, -40, (12, 50), (12, 80), 64, p=S_, eye=.2), Q(2.3, -52, 43, 2, -70, -40, (14, 52), (-8, 50), 70, p=S_),
 Q(2.72, -44, 45, -14, -64, -34, (2, 96), (-2, 90), 130, p=S_), Q(2.95, -30, 37, 13, -61, -10, (26, 93), (17, 89), 1, p=S_, snap=1), Q(3.3, -31, 36, 15, -61, -10, (26, 92), (17, 88), 1, p=S_), Q(3.55, -38, 41, -6, -61, -20, (2, 84), (16, 64), 118, p=S_), Q(3.72, -8, 35, 14, -44, 14, (30, 80), (-20, 58), 20, p=S_, snap=1), Q(3.80, -7, 35, 15, -44, 14, (30, 79), (-20, 58), 18, p=S_), Q(3.95, 6, 38, 0, -22, 26, (-2, 52), (18, 62), 170, p=S_), Q(4.08, 16, 33, 18, -22, 38, (31, 44), (-22, 58), -8, p=S_, snap=1), Q(4.16, 17, 33, 18, -22, 38, (31, 44), (-22, 58), -8, p=S_), Q(4.30, 28, 37, 6, 5, 48, (8, 40), (14, 64), -60, p=S_), Q(4.42, 40, 36, 8, 5, 62, (29, 64), (-22, 60), 38, p=S_, snap=1), Q(4.52, 40, 36, 8, 5, 62, (29, 65), (-22, 60), 40, p=S_), Q(4.9, 22, 43, -4, 5, 38, (12, 54), (4, 56), 60, p=S_),
 Q(5.35, 14, 26, 20, -8, 32, (0, 60), (4, 56), 120, p=S_), Q(5.62, 30, 60, -18, (12, 26), (46, 34), (2, 112), (-2, 108), 130, p=S_), Q(5.80, 46, 54, 8, (26, 14), (62, 16), (27, 88), (20, 84), 2, p=S_, snap=1), Q(6.0, 46, 54, 10, (26, 14), (62, 16), (27, 88), (20, 84), 2, p='stub'), Q(6.22, 14, 40, -34, (10, 22), (42, 30), (24, 70), (20, 82), 70, p='stub', eye=2, snap=1), Q(6.45, -14, 12, -26, 16, 24, (16, 26), (-20, 8), 60, p='stub', eye=2, head=-10), Q(7.4, -18, 11, -20, 12, 20, (17, 34), (-20, 6), 80, p='stub', eye=2, head=-4), Q(9., -18, 11, -10, 12, 20, (20, 44), (-18, 6), 90, p='stub', eye=1.2, head=10), Q(12., -18, 11, -10, 12, 20, (20, 44), (-18, 6), 90, p='stub', head=10)]
DAIN = [Q(0, 66, 45, 10, 76, 56, (16, 38), None, -44, -1, 6, .4, p=B_), Q(.16, 68, 45, 14, 78, 56, (18, 37), None, -40, -1, 6, .4, p=B_), Q(.24, 66, 32, 80, 80, 48, (24, 24), None, -20, -1, -24, .4, p=B_), Q(.60, 67, 32, 78, 80, 48, (12, 24), None, -24, -1, -24, .4, p=B_), Q(.85, 68, 43, 26, 78, 52, (16, 44), None, -34, -1, 0, .4, p=B_), Q(1.05, 70, 46, 6, 76, (52, 30), (20, 58), None, 60, -1, 0, .4, p=B_), Q(1.20, 66, 45, 4, 76, (50, 24), (20, 60), None, 24, -1, 0, .4, p=B_, snap=1), Q(1.30, 66, 45, 4, 76, 50, (20, 60), None, 25, -1, 0, .4, p=B_), Q(1.65, 66, 44, 6, 76, 52, (14, 50), None, 60, -1, 0, .4, p=B_),
 Q(1.85, 66, 43, 8, 58, 76, (8, 48), None, 88, 1, 0, .4, p=B_), Q(2.02, 66, 34, 26, 50, 84, (24, 27), None, -21, 1, -10, .4, p=B_, snap=1), Q(2.30, 68, 35, 22, 50, 84, (28, 28), None, -20, 1, -8, .4, p=B_), Q(2.70, 62, 45, 2, 54, 72, (14, 52), None, 100, 1, 0, .4, p=B_), Q(2.92, 62, 45, 0, 54, 72, (6, 63), None, 146, 1, 0, .4, p=B_, snap=1), Q(3.30, 62, 43, -2, 54, 72, (6, 61), None, 146, 1, 0, 1, p=B_), Q(3.52, 68, 44, 2, 76, 54, (16, 56), None, 96, -1, 0, .5, p=B_), Q(3.72, 88, 42, -4, 100, 74, (22, 58), None, 99, -1, 0, .5, p=B_, snap=1), Q(3.80, 89, 42, -4, 100, 74, (22, 58), None, 101, -1, 0, .5, p=B_), Q(4.08, 116, 40, 4, 128, 102, (24, 60), None, -88, -1, 0, .5, p=B_, snap=1), Q(4.16, 117, 40, 4, 128, 102, (24, 60), None, -86, -1, 0, .5, p=B_), Q(4.42, 136, 42, -6, 150, 122, (22, 58), None, 97, -1, 0, .5, p=B_, snap=1), Q(4.52, 137, 42, -6, 150, 122, (22, 58), None, 99, -1, 0, .5, p=B_), Q(4.9, 144, 45, 0, 152, 134, (12, 52), None, 92, -1, 0, .5, p=B_),
 Q(5.1, 144, 46, 0, 152, 134, (10, 48), (2, 42), 92, -1, 0, .5, p=B_), Q(5.12, 144, 46, 0, 152, 134, (10, 48), (2, 42), 60, -1, 0, .5, p='straw'), Q(5.6, 142, 45, 0, 152, 132, (14, 54), (-4, 42), 80, -1, 0, .6, p='straw'), Q(5.78, 140, 44, 2, 152, 130, (28, 80), (-6, 42), 92, -1, 0, 2, p='straw', snap=1), Q(6.22, 140, 43, 3, 152, 130, (28, 80), (-6, 42), 92, -1, 0, 2, p='straw'), Q(6.7, 141, 45, 0, 152, 132, (20, 60), (-4, 42), 80, -1, 0, 1, p='straw'), Q(7.0, 141, 45, 0, 152, 132, (12, 46), (-4, 42), 60, -1, 10, 1), Q(7.35, 141, 45, -4, 152, 132, (10, 46), (4, 46), 0, -1, -4, 1), Q(7.62, 152, 13, -30, 122, 114, (-18, 6), (16, 40), 0, -1, 4, .2, snap=1), Q(7.8, 152, 12, -14, 122, 114, (-16, 6), (6, 38), 0, -1, 0, .2), Q(9., 152, 12, -8, 122, 114, (8, 34), (12, 32), 0, -1, 8, .5), Q(9.6, 152, 12, 6, 122, 114, (24, 4), (12, 30), 0, -1, 22, .8), Q(12., 152, 12, 6, 122, 114, (24, 4), (12, 30), 0, -1, 22, .8)]
PUP = [Q(0, 230, 42, 10, 240, 218, (16, 50), (2, 48), 0, -1), Q(1.35, 230, 42, 12, 240, 218, (16, 50), (2, 48), 0, -1), Q(1.62, 186, 40, 20, 206, 166, (24, 66), (-14, 52), 0, -1), Q(1.88, 160, 41, 10, 178, 140, (10, 64), (26, 66), 0, -1), Q(2.02, 147, 41, 4, 164, 119, (30, 72), (-14, 58), 0, -1, snap=1), Q(2.16, 142, 38, -30, 150, (106, 34), (22, 84), (-18, 66), 0, -1, 0, 2, snap=1), Q(2.34, 154, 20, -72, (126, 40), (114, 30), (14, 60), (-24, 40), 0, -1, 0, 2), Q(2.50, 176, 8, -78, (146, 16), (138, 24), (10, 40), (-30, 8), 0, -1, 0, 2), Q(3.1, 236, 8, -80, (204, 8), (196, 12), (6, 24), (-30, 6), 0, -1, 0, 0), Q(12., 236, 8, -80, (204, 8), (196, 12), (6, 20), (-30, 6), 0, -1, 0, 0)]
CAST = (('pupil', PUP), ('gao', GAO), ('kaen', DAIN))
def flow(ts, vs, i, u, hard):   # a smooth curve through the poses: full speed through a pose on the way, at rest only where the move turns, lands (hard) or begins
    vs = [np.array(v, float) for v in vs]; d = lambda j: (vs[j + 1] - vs[j]) / (ts[j + 1] - ts[j])
    def m(j):
        if j in (0, len(ts) - 1) or j in hard: return vs[j] * 0
        a, b = d(j - 1), d(j); return np.where(a * b > 0, 2 * a * b / np.where(a + b == 0, 1, a + b), 0)
    h = ts[i + 1] - ts[i]; return vs[i] * (2 * u ** 3 - 3 * u * u + 1) + vs[i + 1] * (3 * u * u - 2 * u ** 3) + h * m(i) * (u ** 3 - 2 * u * u + u) + h * m(i + 1) * (u ** 3 - u * u)
def pose(keys, t):   # like fight.pose, but the body moves in sequence: hips first, then the trunk, then the hand, the weapon last (proximal to distal). Every key is still reached exactly
    i = max(0, min(len(keys) - 2, next((j for j, k in enumerate(keys) if k['t'] > t), len(keys)) - 1)); a, b = keys[i], keys[i + 1]; u = float(np.clip((t - a['t']) / (b['t'] - a['t']), 0, 1)); sm = lambda v: v * v * (3 - 2 * v)
    seq = lambda lo, hi: (lambda v: v ** 1.7 if b['snap'] else sm(v))(float(np.clip((u - lo) / (hi - lo), 0, 1))); hipk, lean, hand, tip = (seq(0, .80), seq(.08, .88), seq(.22, .96), seq(.30, 1.)) if b['snap'] else (seq(0, .90), seq(.04, .94), seq(.08, 1.), seq(.12, 1.)); L_ = lambda q, k: a[q] + (b[q] - a[q]) * k
    x = L_('x', hipk); d = a['d'] if a['d'] == b['d'] or u < .5 else b['d']; HY = dict(rear='ry', front='fy'); ts = [k['t'] for k in keys]; hard = {j for j, k in enumerate(keys) if k['snap'] or (j + 1 < len(keys) and (keys[j + 1]['snap'] or keys[j + 1]['d'] != k['d'])) or (j and keys[j - 1]['d'] != k['d'])}
    if not b['snap']:   # hips lead, the hand follows, the weapon last, and nothing stops on the way
        lag = lambda k: u - k * np.sin(np.pi * u) ** 2; F = lambda q, k: flow(ts, [z[q] for z in keys], i, lag(k), hard); x = float(F('x', -.05)); C = {q: F(q, k) for q, k in (('h', -.05), ('lean', -.02), ('head', .10), ('nh', .05), ('fh', .05), ('ang', .11))}; L0 = L_; L_ = lambda q, k: float(C[q]) if q in C else L0(q, k)
    lift = lambda q: np.sin(np.pi * u) * min(8, abs(b[q] - a[q]) * .32) * (a[HY[q]] + b[HY[q]] == 0); foot = lambda q: ((L_(q, sm(u)) - x) * d, lift(q) + L_(HY[q], sm(u))); v = lambda q: tuple(C[q]) if not b['snap'] else tuple(np.array(a[q], float) * (1 - hand) + np.array(b[q], float) * hand)
    return x, d, dict(REST, hip=(0, L_('h', hipk)), lean=L_('lean', lean), head=L_('head', tip), eye=a['eye'] if u < .5 else b['eye'], nf=foot('rear'), ff=foot('front'), nh=v('nh'), fh=v('fh'), ang=L_('ang', tip), prop=a['prop'])
def wind(keys, t):   # cloth and hair answer late, swing past, and never hang quite still
    v = lambda q: (pose(keys, q + .02)[0] - pose(keys, q - .02)[0]) / .04; w = sum(v(t - o) * k for o, k in ((.05, .5), (.11, .6), (.18, .3), (.28, -.35))); return float(np.clip(w * pose(keys, t)[1] / 80 + .12 * np.sin(t * 5), -1.5, 1.7))
def grip(p):   # the hand as the drawing has it: an arm is 33.5 long
    T = np.array(p['hip'], float) + A(90 - p['lean']) * 27; v = np.array(p['nh'], float) - T; return T + v / max(1, np.hypot(*v) / 33.5)
def body(L, who, keys, t, cx, s, seals=7, dx=0, li=1.):
    x, d, p = pose(keys, t); p['wind'] = wind(keys, t)
    if who == 'kaen': p['cuff'] = 1; p['seals'] = seals
    if p['prop'] == B_: p['fh'] = tuple(np.array(p['nh']) + A(p['ang']) * (15 if p['ang'] < 90 else -15))
    return fig(L, 240 + (x + dx - cx) * s, GY, s, who, p, d, li), x
# seconds on screen, fight time from/to, camera x from/to, size from/to. Same time twice = the world stops: 2 frames for a tap, 4 for a hit, 8 for the big one
SEG = [(.25, 0, .16, 6, 6, 1.5, 1.5), (.22, .16, .34, 6, 14, 1.5, 1.55), (2.5, .34, .56, 16, 22, 1.95, 2.1), (.55, .56, .85, 14, 10, 1.5, 1.5), (.22, .85, 1.05, 10, 12, 1.5, 1.5), (.16, 1.05, 1.19, 14, 14, 1.6, 1.6), (.14, 1.2, 1.2, 14, 14, 1.8, 1.8), (.75, 1.2, 1.68, 10, 20, 1.55, 1.45), (.42, 1.68, 2.01, 60, 74, 1.4, 1.5), (.14, 2.02, 2.02, 84, 84, 1.75, 1.75), (.85, 2.02, 2.5, 92, 110, 1.5, 1.4), (.35, 2.5, 2.72, 50, 34, 1.35, 1.35), (.20, 2.72, 2.95, 26, 24, 1.45, 1.55), (.24, 2.95, 2.95, 22, 22, 1.75, 1.75), (.8, 2.95, 3.2, 22, 22, 1.75, 1.85),
 (2.6, 'seal', 6), (2.2, 'eye', 0), (.34, 3.3, 3.62, 20, 26, 1.4, 1.4), (.12, 3.62, 3.72, 34, 40, 1.45, 1.45), (.07, 3.72, 3.72, 40, 40, 1.5, 1.5), (.32, 3.72, 4.0, 46, 60, 1.45, 1.45), (.10, 4.0, 4.08, 62, 66, 1.45, 1.45), (.07, 4.08, 4.08, 66, 66, 1.5, 1.5), (.28, 4.08, 4.34, 72, 86, 1.45, 1.45), (.10, 4.34, 4.42, 86, 88, 1.45, 1.45), (.10, 4.42, 4.42, 88, 88, 1.6, 1.6), (.75, 4.42, 5.0, 90, 88, 1.45, 1.35), (1.75, 'straw', 0), (.75, 5.12, 5.55, 86, 86, 1.3, 1.35), (.24, 5.55, 5.79, 88, 90, 1.35, 1.5), (.27, 'hit', 0), (1.15, 5.80, 5.99, 92, 94, 1.9, 2.05), (1.5, 6.0, 6.6, 76, 60, 1.35, 1.1), (1.1, 6.6, 7.3, 66, 66, 1.12, 1.16), (.55, 7.3, 7.75, 130, 134, 1.5, 1.55), (2.4, 7.75, 8.6, 128, 122, 1.6, 1.7), (2.3, 'stub', 0), (2.0, 'seal', 5), (3.9, 9., 11.5, 130, 80, 1.7, 1.02)]
_t = np.cumsum([0] + [q[0] for q in SEG]); LEN = float(_t[-1]); when = lambda ft: next(float(_t[i] + q[0] * (ft - q[1]) / max(1e-6, q[2] - q[1])) for i, q in enumerate(SEG) if not isinstance(q[1], str) and q[1] <= ft <= q[2] and q[2] > q[1]); start = lambda n, j=0: float([_t[i] for i, q in enumerate(SEG) if q[1] == n][j])
KNOCK = [start('seal', 1) + 2.0 + k for k in (1.0, 1.45, 1.9)]; HITS = [(1.2, 1.2), (2.02, 2.), (2.95, 2.5), (3.72, 1.), (4.08, 1.), (4.42, 1.4), (5.80, 5.), (6.45, 2.), (7.62, 1.5)]
PUFF = [(.34, -4, 9), (.34, 8, 8), (1.05, 2, 6), (2.02, 116, 12), (2.45, 178, 14), (2.7, 206, 9), (2.95, -10, 9), (3.72, 14, 6), (4.08, 38, 6), (4.42, 62, 7), (5.62, 10, 12), (6.45, -14, 20), (7.62, 150, 16)]
SMEAR = dict(gao=(50, 24, (240, 240, 222)), kaen=(55, 36, (226, 200, 150)))
def smear(img, who, keys, t, cx, s):   # one solid crescent on the fast frames only, thin where the blow began, full at the weapon
    k = next((b for a, b in zip(keys, keys[1:]) if b['snap'] and a['t'] + .35 * (b['t'] - a['t']) < t <= b['t'] + 1e-6), None)
    if not k or who not in SMEAR or pose(keys, t)[2]['prop'] not in (S_, B_): return img
    r1, r0, col = SMEAR[who]; O, I_ = [], []
    for i in range(9): x, d, p = pose(keys, t - .0105 * (8 - i)); h = grip(p); v = A(p['ang']); f = lambda r: (240 + (x + d * (h + v * r)[0] - cx) * s, GY - (h + v * r)[1] * s); O.append(f(r1)); I_.append(f(r1 - (r1 - r0) * (i / 8) ** 1.3))
    m = Layer().poly(O + I_[::-1])[PAD:PAD + H, PAD:PAD + W]; img = img.copy(); img[m] = (img[m] * .25 + np.array(col) * .75).astype(np.uint8); return img
def shards(img, t, cx, s):   # the blade, in nine pieces, over his head
    r = np.random.default_rng(4); q = t - 6.0; im = Image.fromarray(img); d = ImageDraw.Draw(im)
    if q > 0:
        for i in range(11):
            x0, vx, vy, w, l = 82 + r.uniform(0, 42), r.uniform(-20, 190), r.uniform(60, 190), r.uniform(-900, 900), r.uniform(3, 7); e = (vy + np.sqrt(vy * vy + 2 * 260 * 88)) / 260; k = min(q, e); x, y = x0 + vx * k, 88 + vy * k - 130 * k * k; a = np.radians(w * k); X, Y = 240 + (x - cx) * s, GY - y * s
            v = np.array((np.cos(a), np.sin(a))) * l * s; n = np.array((-v[1], v[0])) * .32; d.polygon([tuple(np.array((X, Y)) + z) for z in (v, n, -v * .7, -n)], fill=(236, 240, 226) if i % 3 else (255, 210, 110), outline=(24, 34, 46))
    return np.array(im)
def ring(img, u, X, col=(232, 240, 228), rx=330): d = np.hypot((XX - X) / (rx * u + 1), (YY - GY + 6) / (.21 * rx * u + 1)); k = (np.abs(d - 1) < .10 * (1.3 - u)) & (BAYER < 1.1 - u) & (YY > HZ); img[k] = col; return img
def crowd(L, t, cx, s, T):
    k = float(np.clip((t - 6.0) / .2, 0, 1)) * (1 - ease((t - 6.6) / .5)); up_ = ease((t - 8.95) / .3); z = min(1., s * .56)   # first they duck, later they cheer the wrong man
    for i, X in enumerate((-178, -128, -78, 10, 60, 222, 272)):
        x = 240 + (X - cx * .7) * s * .8
        if -30 < x < W + 30: b = np.sin(T * 1.6 + i * 2) * .5; j = up_ * abs(np.sin(T * 7 + i)) * 4; fig(L, x, HZ + 15 + 4 * (i % 2), z, 'pupil', P(lean=2 - 13 * k + b, hip=(-2 * k, 46 - 4 * k), nf=(-6 - 8 * k, 0), ff=(6, 0), nh=(7 + 9 * k + 3 * up_, 40 + 26 * k + 40 * up_ + j), fh=(-3 + 14 * k - 4 * up_, 40 + 22 * k + 38 * up_ + j), wind=.2 * np.sin(T * 3 + i) - 1.2 * k), 1 if X < 60 else -1, .86)
def upright(L, t, cx, s, n):   # the broom, standing in the snow behind him
    if t < 5.12: return
    o = np.array((166., 27.)); X, Y = 240 + (o[0] - cx) * s, GY - o[1] * s; q = Pen(L, 240 + (o[0] - cx) * s, GY, s, 1, (-.5, -.8), 1.); v = A(88); m = np.array((-v[1], v[0])); h = np.array((0., 26.)); z = h + v * 34
    q.paint(q.limb([h - v * 26, z], (1.2, 1.3)), 'wood', .58, 1); [q.paint(q.limb([z, z + v * 9 + m * i * 1.4, z + v * 21 + m * i * 2.7], (1.6, 1.4, .5)), 'paper', .5 + .05 * (i % 2), 1.2, .1) for i in range(-3, 4)]
    for i in range(n): a = h + v * (10 + 3.4 * i); L.put(q.limb([a, a + (-1, -7)], (1.5, 1.5)), 'white', .86 - .1 * (i % 2)); L.put(q.limb([a + (0, -2.5), a + (-1, -5)], (.5, .5)), 'red', .5)
    outline(L)
def wide(t, cx, s, T, hold=False, still=0.):
    n = 7 if t < 3.2 else 6 if t < 9 else 5; sk = max([np.exp(-(t - a) * 9) * b for a, b in HITS if t >= a] + [0]); kn = max([np.exp(-(T - a) * 8) * 3 for a in KNOCK if T >= a] + [0]); cx = cx + (sk + kn) * np.sin(T * 70) / s; shiver = 1.3 * np.sign(np.sin(T * 95)) if hold else 0
    sw = (80 - 190 * ease((t - 6.0) / .4), 92 + 170 * ease((t - 6.0) / .4), 1.) if t > 6.0 else None; img, lf = court(cx, s, T + 20, [(X, GY + 2, 5 * s, 1) for X in range(-170, -80, 18)], sw, blur=.8 if s > 1.7 else 0); C = Layer(); crowd(C, t, cx, s, T); img = put(img, C)
    G = {}; hitman = dict([(1.2, 'gao'), (2.02, 'pupil'), (4.42, 'gao')]).get(round(t, 2)); un = []; Z = Layer(); upright(Z, t, cx, s, n); img = put(img, Z, lf)
    for who, keys in CAST:
        if who == 'pupil' and (t < 1.3): continue
        L = Layer(); G[who] = body(L, who, keys, t, cx, s, n, shiver if who == hitman else 0); img = put(img, L, lf, [(240 + (G[who][1] - cx) * s, GY + 1, 22 * s)])   # only the one who is hit shakes in the freeze
    P0, F1.PUFF = F1.PUFF, PUFF; img = spray(img, t, cx, s); F1.PUFF = P0; img = V.grade(img)
    if not hold:
        for who, keys in CAST: img = smear(img, who, keys, t, cx, s)
    h = G['gao'][0]
    if abs(t - 2.95) < .004 or t in (3.72, 4.08, 4.42): X = {2.95: 22, 3.72: 66, 4.08: 92, 4.42: 114}[round(t, 2)]; a, b = h[1], h[0]; k = np.clip((240 + (X - cx) * s - a[0]) / (b[0] - a[0] + 1e-6), .2, 1); img = spark(img, a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, T, 13 if t == 2.95 else 8)
    if hold and t in (1.2, 2.02): X, Y = (240 + (-8 - cx) * s, GY - 74 * s) if t == 1.2 else (240 + (116 - cx) * s, GY - 6 * s); img = pop(img, X, Y)
    if 5.78 < t < 6.0: f = G['kaen'][0][1]; img = bloom(img, f[0], f[1] - 8 * s, 26, (255, 200, 90), .7); img = spark(img, f[0], f[1] - 8 * s, T, 6)
    img = shards(img, t, cx, s)
    if 6.0 < t < 6.6: img = ring(img, (t - 6.0) / .6, 240 + (112 - cx) * s)
    if 3.0 < t < 3.21: img = ring(img, (t - 3.0) / .3, 240 + (62 - cx) * s, GOLD, 200)
    for i, a in enumerate(KNOCK):   # something answers from below: the snow jumps in rings, and a circle shows through
        q = T - a
        if 0 < q < .6: img = ring(img, q / .6, 240 + (130 - cx) * s, GOLD, 420); img = snowhop(img, q, i)
    if T > KNOCK[0]:
        g = np.clip((T - KNOCK[0]) / 1.2, 0, 1); X = 240 + (60 - cx) * s; d = np.hypot((XX - X) / 250, (YY - GY + 14) / 38); an = np.arctan2((YY - GY + 14) / 38, (XX - X) / 250); k = (YY > HZ + 2) & ((np.abs(d - 1) < .022) | (np.abs(d - .82) < .016) | ((np.abs(d - .91) < .05) & (np.sin(an * 16) > .93))); fgm = np.zeros((H, W), bool); L = Layer(); [body(L, w_, k_, t, cx, s, n) for w_, k_ in CAST]; fgm = seen(L); img[k & ~fgm & (BAYER < g * .85)] = GOLD
    return snow(img, T + 20, cx * s, wind=8 if t < 6 else 8 + 60 * np.exp(-(t - 6) * 1.5), lift_=.8 * max([np.exp(-(T - a) * 4) for a in KNOCK if T >= a] + [0]))
def pop(img, x, y):   # a tap, not steel: short white strokes
    im = Image.fromarray(img); d = ImageDraw.Draw(im); [d.line([(x + np.cos(a) * 9, y + np.sin(a) * 9), (x + np.cos(a) * l, y + np.sin(a) * l)], fill=(250, 246, 226), width=2) for a, l in zip(np.arange(0, 6.2, .785) + .3, (20, 15, 22, 14, 19, 16, 23, 15))]; return np.array(im)
def snowhop(img, q, seed):
    r = np.random.default_rng(seed + 20)
    for _ in range(90): x, y, v = r.integers(0, W - 2), r.integers(HZ + 6, H - 4), r.uniform(30, 90); Y = int(y - max(0, v * q - 150 * q * q)); img[Y:Y + 2, x:x + 2] = (220, 230, 220)
    return img
def back(T, cx=60, li=.6): img, _ = court(cx, 2.2, T + 20, li=li, blur=2.6); return V.grade(img)
def seal(u, T, left):   # the count: paper strips tied to the shaft. One burns from below
    img = back(T, 40); L = Layer(); yy = 96; L.put(L.rect(-20, yy - 8, 540, 17), 'wood', np.clip(.46 + .05 * np.sin(L.xx * .11 + 2 * np.sin(L.yy * .5)), 0, 1)); L.put(L.rect(-20, yy - 8, 540, 3), 'wood', .66); L.put(L.rect(-20, yy + 6, 540, 3), 'wood', .28); b = blobs(L.m.shape, 9, 7, 2); em = []
    for i in range(left + 1):
        x = 52 + i * 62; sway = 3 * np.sin(T * 2.4 + i * .9); y1 = yy + 104 + 4 * np.sin(i * 2.3); k = shape(L, [(x - 17, yy + 2), (x + 17, yy + 2), (x + 17 + sway * .6, (yy + y1) / 2), (x + 16 + sway, y1), (x - 17 + sway, y1 + 3), (x - 17 + sway * .6, (yy + y1) / 2)]) if False else L.poly([(x - 17, yy + 2), (x + 17, yy + 2), (x + 17 + sway * .5, (yy + y1) / 2), (x + 16 + sway, y1), (x - 17 + sway, y1 + 3), (x - 17 + sway * .5, (yy + y1) / 2)])
        edge = y1 + 8 - (y1 - yy + 20) * ease((u - .25) / .6) + 7 * b if i == left else np.full(L.m.shape, 999.); a = k & (L.yy < edge); L.put(a, 'white', np.clip(.80 + .05 * b - .10 * (L.xx > x + 9), 0, 1)); xx = x + sway * .4
        for g_ in ([(xx - 8, 124), (xx + 8, 124)], [(xx, 116), (xx, 184)], [(xx - 9, 142), (xx + 9, 138)], [(xx - 8, 154), (xx - 8, 172), (xx + 8, 172), (xx + 8, 154)], [(xx - 5, 162), (xx + 5, 162)]): L.put(L.line(g_, 3) & a, 'red', .46)
        L.put(L.rect(x - 19, yy - 10, 38, 5), 'red', .5); L.put(L.rect(x - 19, yy + 7, 38, 4), 'red', .36)
        if i == left: L.put(k & (np.abs(L.yy - edge) < 5), 'glow', .92, .95); L.put(k & (L.yy < edge - 4) & (L.yy > edge - 12), 'wood', .3); em = (x, float(y1 + 8 - (y1 - yy + 20) * ease((u - .25) / .6)))
    img = put(img, L, .95); r = np.random.default_rng(6)
    if .25 < u < .98:
        img = bloom(img, em[0], np.clip(em[1], 60, 220), 46, (255, 180, 80), .8)
        for j in range(26): a = (u * 3.2 + r.uniform(0, 1)) % 1; X, Y = int(em[0] + r.uniform(-18, 18) + 14 * a * np.sin(j + T * 3)), int(em[1] - 90 * a); 0 <= X < W - 2 and 0 <= Y < H - 2 and img[Y:Y + 2, X:X + 2].__setitem__(slice(None), GOLD if j % 3 else (255, 120, 50))
    return snow(img, T + 20)
def straw(u, T):   # the whole armoury: one straw, drawn out of the bundle
    img = back(T, 100, .5); L = Layer(); r = np.random.default_rng(12); L.put(L.rect(222, 196, 36, 100), 'wood', .5)
    for i in range(46): x = -1 + 2 * i / 45; x += r.uniform(-.03, .03); L.put(strand(L, [(240 + 40 * x, 214), (240 + 62 * x, 150), (240 + (104 + r.uniform(-6, 6)) * x, 84 + 26 * x * x + r.uniform(-8, 8))]) if False else L.line([(240 + 40 * x, 214), (240 + 62 * x, 150), (240 + (104 + r.uniform(-6, 6)) * x, 84 + 26 * x * x + r.uniform(-8, 8))], 5), 'paper', .36 + .32 * r.random())
    for y in (166, 186): L.put(L.poly([(182 + (y - 166) * .6, y), (298 - (y - 166) * .6, y), (296 - (y - 166) * .6, y + 9), (184 + (y - 166) * .6, y + 9)]), 'red', .46)
    outline(L); img = put(img, L, .9); k = ease((u - .12) / .5); L = Layer(); a, b = np.array((246., 150. - 96 * k)), np.array((252. + 6 * k, 60. - 74 * k)); L.put(L.line([tuple(a), tuple(b)], 5), 'glow', .8, .55); L.put(L.line([tuple(a + (-1, 0)), tuple(b + (-1, 0))], 2), 'glow', .98, .9); img = put(img, L)
    q = float(np.clip((u - .6) / .3, 0, 1)); img = bloom(img, 250, 60, 60, (255, 210, 110), .5 * k); return snow(img, T + 20)
LINE = json.load(open(f'{D}/lines2.json')); DUR_ = json.load(open(f'{D}/voice2/dur.json')); INKS = dict(nar=(246, 240, 222), gao=(255, 176, 150), kaen=(255, 222, 130))
SAY = [(.25, 0), (2.75, 1), (when(2.5) + .02, 2), (start('seal') + .1, 3), (start('straw') + .1, 4), (when(7.75) + .1, 5), (start('stub') + .55, 6), (start('seal', 1) + .35, 7), (KNOCK[-1] + .35, 8)]
def mouth(i, T):   # 0 shut, 1, 2: follows the recording
    w = wave.open(f'{D}/voice2/{i:02d}.wav'); a = np.abs(np.frombuffer(w.readframes(w.getnframes()), np.int16)).astype(float); sr = w.getframerate(); t = T - dict((b, a_) for a_, b in SAY)[i]; q = a[max(0, int((t - .03) * sr)):max(1, int((t + .05) * sr))]; return 0 if t < 0 or not len(q) else int(q.mean() > .10 * a.max()) + int(q.mean() > .24 * a.max())
def words(img, T, y=246):
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; f = fnt(16, font='PixelifySans.ttf'); tl = lambda x: d.textlength(x, f, features=['-liga'])
    for t, i in SAY:
        if t <= T < t + DUR_[i] + .2:
            parts = LINE[i]['text'].split('|'); n = np.cumsum([len(p_) for p_ in parts]) / sum(map(len, parts)); x = parts[int(np.searchsorted(n, min(.999, (T - t) / DUR_[i])))].strip(); d.text((round((W - tl(x)) / 2), y), x, fill=INKS[LINE[i]['who']], font=f, features=['-liga'], stroke_width=2, stroke_fill=(5, 8, 14))
    f = fnt(8, font='PressStart2P-Regular.ttf'); d.text((W - 8 - round(d.textlength(MARK, f)), 8), MARK, fill=(210, 208, 194), font=f, stroke_width=1, stroke_fill=(5, 8, 14)); img = np.array(im); k = np.clip((LEN - T) / .4, 0, 1); return img if k == 1 else (img * k).astype(np.uint8)
def frame(T):
    i = min(len(SEG) - 1, int(np.searchsorted(_t, T, 'right') - 1)); g = SEG[i]; u = float(np.clip((T - _t[i]) / g[0], 0, 1))
    if g[1] == 'seal': return seal(u, T, g[2])
    if g[1] == 'straw': return straw(u, T)
    if g[1] == 'eye': return F1.close('kaen', u, T, .75, lid=.0 if .30 < u < .36 else .4, look=-6 if u < .5 else 5, power=.5 * (u < .3), brow=.5, x=-16 + 6 * u, y=0)
    if g[1] == 'stub': return F1.close('gao', u, T, .75, lid=.9 if u < .45 else .45, look=-4 if u < .45 else 3, mouth=mouth(6, T), brow=.8 if u < .45 else -.5, x=12 - 6 * u, y=0)
    if g[1] == 'hit':   # only the two of them, and one straw
        a, b = Layer(), Layer(); body(a, 'gao', GAO, 5.80, 86, 1.9); f = body(b, 'kaen', DAIN, 5.80, 86, 1.9)[0][1]; f = (f[0], f[1] - 16); d = np.hypot(XX - f[0], YY - f[1]); an = np.arctan2(YY - f[1], XX - f[0]); ray = np.sin(an * 19 + np.sin(an * 7) * 3) > .5 - .3 * (d > 120); img = np.zeros((H, W, 3), np.uint8); img[:] = (24, 22, 40); img[ray & (d > 26 + 30 * u)] = (214, 140, 52); img[seen(a)] = (226, 62, 44); img[seen(b)] = (250, 240, 214); img[(np.abs(XX - f[0]) < 2) & (np.abs(YY - f[1]) < 22)] = (255, 250, 200); img[d < 9 * (1.4 - u)] = (255, 255, 246); return img
    hold = g[1] == g[2]; fast = (g[2] - g[1]) / g[0] > .8; tq = T if fast or hold else max(_t[i], np.floor(T * 15 + 1e-6) / 15); v = float(np.clip((tq - _t[i]) / g[0], 0, 1)); e = u * u * (3 - 2 * u)   # figures on twos (15 drawings a second) unless something is being hit; the camera on ones
    return wide(round(g[1] + (g[2] - g[1]) * v, 4), g[3] + (g[4] - g[3]) * e, g[5] + (g[6] - g[5]) * e, T, hold)
def check():
    bad = []; LIE = lambda n, t: (n == 'pupil' and t > 2.02) or (n == 'gao' and t > 5.4) or (n == 'kaen' and t > 7.35)
    for n, keys in CAST:
        for a, b in zip(keys, keys[1:]):
            assert b['t'] > a['t'], (n, a['t'])
            for u in (0, .25, .5, .75):
                t = a['t'] + (b['t'] - a['t']) * u; x, d, p = pose(keys, t)
                for q, w in (('nf', 'rear'), ('ff', 'front')):
                    r = np.hypot(p[q][0], p['hip'][1] - p[q][1] - 3.5); r > 49.5 and not LIE(n, t) and bad.append((n, 'leg too short', round(t, 2), w, round(float(r), 1))); a[w] == b[w] and a['d'] == b['d'] and abs(x + d * p[q][0] - a[w]) > .01 and bad.append((n, 'foot slides', t))
    def solid(keys, t):
        x, d, p = pose(keys, t); W_ = lambda q: np.array((x + d * q[0], q[1])); hip = np.array(p['hip'], float); up = A(90 - p['lean']); hu = A(90 - p['lean'] - p['head']); h = grip(p); v = A(p['ang']); bar = {S_: (5, 50), 'stub': (5, 17), B_: (-26, 55), 'straw': (-5, 24)}.get(p['prop']); return [('body', W_(hip), W_(hip + up * 27), 6.5), ('head', W_(hip + up * 31 + hu * 6), W_(hip + up * 31 + hu * 20), 8.)], bar and (W_(h + v * bar[0]), W_(h + v * bar[1]))
    MEANT = ((1.12, 1.4),)   # the straw in Gao's face
    for t in np.arange(0, 7.3, 1 / 60):
        (g, gw), (k, kw), (p, _) = solid(GAO, t), solid(DAIN, t), solid(PUP, t)
        for n, w, B in (('sword in Dain', gw, k), ('broom in Gao', kw, g), ('broom in disciple', kw, p if t > 1.3 else ()), ('sword in disciple', gw, p if t > 1.3 else ())):
            if w and not (n == 'broom in Gao' and any(a < t < b for a, b in MEANT)): bad += [(n, m, round(float(t), 2), round(e, 1)) for m, a, b, r in B for e in [gap(*w, a, b) - r] if e < -2]
        for m, a, b, r in g:
            for m2, c, d_, r2 in k: e = gap(a, b, c, d_) - r - r2; e < -3 and bad.append(('bodies', m, m2, round(float(t), 2), round(e, 1)))
    print('ok' if not bad else 'FAULTS', round(LEN, 2), 's', *bad, sep='\n'); return bad
if __name__ == '__main__':
    c, A_ = sys.argv[1], sys.argv[2:]
    final = lambda T: words(frame(T), T)
    if c == 'check': sys.exit(bool(check()))
    if c == 'still': Image.fromarray(up(final(float(A_[0])), 3)).save(A_[1])
    if c == 'mix': sound.straw_mix(A_[0], sys.modules[__name__])
    if c == 'part': from film_out import part; part(LEN, final, int(A_[0]), A_[1])
    if c == 'all': assert not check(); from film_out import render; render(__file__, 'straw', LEN, final, A_[0], lambda wav: sound.straw_mix(wav, sys.modules[__name__]))
