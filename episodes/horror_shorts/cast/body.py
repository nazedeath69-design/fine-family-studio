# Wren with a skeleton, seen from the side: pelvis, spine, shoulders, elbows, knees, feet. Painted only from his locked pieces (cast/wren.py), so he stays himself in every pose.
# Forward is always the way he faces (d = 1 to the right, -1 to the left): knees and elbows CANNOT bend the wrong way. Soles stand on y 363, his middle is x 118. A step too long for his legs stops the render (check()). python3 cast/body.py out.png = sheet
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(_d, '..'), os.path.join(_d, '../cast')]
import numpy as np, wren
from engine.px import *
GROUND, HIP, SPINE, ARM, FORE, LEG = 356, 318, 41., 14., 12.5, 39.4   # ankle on the ground, pelvis when he stands, bones
N = 'hx hy lean head nod nfx nfl nfp ffx ffl ffp nhx nhy fhx fhy shrug tw flare open tail'.split(); I = {n: i for i, n in enumerate(N)}
def P(hx=0, hy=0, lean=2, head=0, nod=0, near=(-4, 0, 0), far=(5, 0, 0), nh=(-3, 24), fh=(4, 24), shrug=0, tw=0, flare=0, open=0, tail=0):
    """hx, hy = pelvis forward / down; lean = spine in degrees, forward +; head, nod = head forward / down; near, far = foot (forward, lift, toes down in degrees); nh, fh = wrist as seen from its shoulder (forward, down);
    shrug = shoulders up; tw = near shoulder forward (the hips turn against it); flare = coat blown back 0..1; open 1 = far hand spread, -1 = near hand"""
    return np.array([hx, hy, lean, head, nod, *near, *far, *nh, *fh, shrug, tw, flare, open, tail], float)
mix = lambda a, b, k: a + (b - a) * k
def add(p, **k):
    p = p.copy()
    for n, v in k.items(): p[I[n]] += v
    return p
def two(p, q, a, b, side):   # two bones from p towards q -> joint, end. side: on which side of the line the joint lies
    p, q = np.array(p, float), np.array(q, float); v = q - p; r = max(1e-6, np.hypot(*v)); D = min(r, a + b - .3); D = max(D, abs(a - b) + .3); e = v / r; t = (a * a - b * b + D * D) / (2 * D); return p + e * t + np.array((-e[1], e[0])) * side * np.sqrt(max(0, a * a - t * t)), p + e * D
def joints(d, *v):   # -> every joint of the pose in his px
    g = dict(zip(N, v)); x = 118; dx = [g['nfx'] - g['hx'], g['ffx'] - g['hx']]; hy = HIP + g['hy']
    for q, l in zip(dx, (g['nfl'], g['ffl'])):   # a long step pulls the pelvis down: a foot on the ground stays there
        if l < 1: hy = max(hy, GROUND - np.sqrt(max(9., (LEG - .2) ** 2 - q * q)))
    a = np.radians(g['lean']); hx = x + d * g['hx']; X = hx + d * SPINE * np.sin(a); T = hy - SPINE * np.cos(a); c, y = X - 2 * d, T + 8 - g['shrug']; J = dict(hip=(hx, hy), neck=(X, T), chin=(X + d * g['head'], T + g['nod']))
    J['ns'], J['fs'] = (c - d * (11 - g['tw']), y), (c + d * (10 - g['tw']), y)
    for s in 'nf': J[s + 'e'], J[s + 'w'] = two(J[s + 's'], np.array(J[s + 's']) + (d * g[s + 'hx'], g[s + 'hy']), ARM, FORE, d)
    for s, o in (('n', -2 + g['tw'] * -.5), ('f', 2 + g['tw'] * .5)): J[s + 'h'] = (hx + d * o * .7, hy); J[s + 'f'] = (x + d * g[s + 'fx'], GROUND - g[s + 'fl'])
    return J
def _hand(L, w, e, wide, n):   # wrist, elbow -> a fist, or a spread hand
    v = np.array(w) - e; v = v / np.hypot(*v); u = np.array((-v[1], v[0])); c = np.array(w) + v * 5
    if wide:
        k = L.ell(*c, 4.2, 4.2)
        for o, l in ((-3, 8), (0, 10), (3, 8)): k |= L.line([tuple(c + u * o * .7), tuple(c + u * o + v * l)], 3)
        k |= L.line([tuple(c), tuple(c - (0, 7) + v * 1)], 2); part_(L, k, n); [tone_(L, k & L.line([tuple(c + u * o + v * 4), tuple(c + u * o + v * 9)], 1), n - 2) for o in (-1.5, 1.5)]
    else: part_(L, L.ell(*c, 3.8, 4.2), n)
part_ = lambda L, k, n: wren.part(L, k, 'skin', n); tone_ = lambda L, k, n: wren.tone(L, k, n)
def figure(d, *v, face='look'):
    check(d, np.array(v)); g = dict(zip(N, v)); J = joints(d, *v); L = wren.Layer(); (hx, hy), (X, T), (cx, cy) = J['hip'], J['neck'], J['chin']; fl = g['flare']
    if fl > .4 and d > 0: j = int(round(g['tail'])) % 4; wren._wisps(L, cx - 1, cy - 3, (8, 6, 7, 10)[j], (-4, 1, 4, 0)[j]); wren._stream(L, X - 8, T + 8, (2, 0, 1, 4)[j], (6, 1, -2, 3)[j])
    def arm(s, w0, n, light=0):
        q = wren._limb(L, [J[s + 's'], tuple(J[s + 'e']), tuple(J[s + 'w'])], w0, 8, 'red', n)
        if light: wren.step(L, q & ~wren.sh(q, -1, 1), 1)
        _hand(L, J[s + 'w'], J[s + 'e'], g['open'] * (1 if s == 'f' else -1) > .5, 6 if s == 'n' else 5); wren.cuff(L, *J[s + 'w'], 4, 3, 5)
    up = g['fhy'] < -4   # an arm held up before his face
    if not up: arm('f', 9, 4)
    wren._leg(L, J['fh'], J['ff'], d, g['ffp'], 1, d > 0); wren._leg(L, J['nh'], J['nf'], d, g['nfp'], 0, d < 0)
    if d < 0: wren.step(L, (L.m == MATS['red']) & (L.yy > hy + 4) & (L.yy < 350), -2)   # his knee patch is towards the lamp now: or it glows like one
    if fl > .05: wren.part(L, L.poly([(hx - d * 9, T + 22), (hx + d * 6, T + 34), (hx + d * 4, T + 45), (hx - d * (12 + 8 * fl), T + 45 - 5 * fl)]), 'red', 3)
    k = np.clip(g['lean'] / 16, -1, 1); wren._trunk(L, X - d * (1 + 3 * k), T + 2 - g['shrug'] * .5, (hx - d, hy + 3), d)
    if not (fl > .4 and d > 0): wren._tail(L, X - d, T + 11, -d * round(g['tail']))
    wren._collar(L, cx, cy, face)
    if up: arm('f', 9, 4)
    arm('n', 10, 4 if fl > .4 else 3, 1); return wren.ink(L)
def key(d, p):   # whole and half pixels: the same pose is painted once
    s = np.full(len(N), 2.); s[[I['lean'], I['shrug'], I['tail'], I['open']]] = 1; s[[I['nfp'], I['ffp']]] = .25; s[I['flare']] = 4; return (d, *(float(q) for q in np.round(p * s) / s + 0.))
def tip(k, s='f'):   # the hand -> px right of his middle, px above his soles
    J = joints(*k); v = J[s + 'w'] - J[s + 'e']; q = J[s + 'w'] + v / np.hypot(*v) * 11; return q[0] - 118, 363 - q[1]
def knee(p, s, d=1):   # wrist on his knee, for somebody out of breath
    J = joints(d, *p); h, f = np.array(J[s + 'h'], float), np.array(J[s + 'f'], float); q, _ = two(h, f, 19.9, 19.9, -d); o = (q + (0, -5) - J[s + 's']) * (d, 1); return add(p, **{s + 'hx': o[0] - p[I[s + 'hx']], s + 'hy': o[1] - p[I[s + 'hy']]})
# ---------------------------------------------------------------- the poses
STAND = P()
COIL = P(-7, 13, 26, 1, 2, (-15, 4, 34), (9, 0, 0), (-17, 14), (13, 8), 1)                   # anticipation: down and back over the rear foot, arms cocked
COWER = P(-6, 15, 24, 0, 5, (-8, 0, 0), (9, 0, 0), (11, 8), (17, -12), 4, open=1)            # small, a hand up before his head
PANT = P(-7, 5, 36, 2, 2, (-6, 0, 0), (8, 0, 0))                                             # bent over, hands on his knees
SNAP = P(9, 5, -19, -3, 1, (-9, 0, 24), (18, 9, -26), (-26, -3), (15, -9), 1, tw=-3, flare=.3, open=-1)   # the arm is stopped, hips and legs run on beneath it
BRACE = P(-7, 8, -11, 1, 1, (-8, 0, 0), (10, 0, -8), (-13, 17), (26, 3), 2, open=1)         # held by the hand: sits back against it
YANK = P(5, 4, 17, -3, 0, (-13, 3, 36), (8, 0, 0), (-20, 9), (27, 0), 0, open=1)            # one jerk: chest first, head after, up on his toes
HEELS = P(-18, 16, -25, 3, 3, (3, 0, -12), (11, 0, -16), (-18, 13), (25, 7), 2, open=1)     # hips low behind his feet, toes up
def run(k, lean=16., drive=1.):   # k = 0..8, may be a fraction: contact, down, toe-off, flight, twice; shoulders turn against the hips
    f = lambda q: [np.interp(q % 8, range(9), [r[i] for r in wren.RUN] + [wren.RUN[0][i]]) for i in range(3)]; n, r = f(k), f(k + 4); sw = np.cos(k / 8 * 2 * np.pi); b = np.interp(k % 4, range(5), (1, 3, 0, -3, 1))
    return P(0, b, lean, 0, .5 * b, (n[0] - 2, *n[1:]), (r[0] + 2, *r[1:]), (1 - 18 * sw * drive, 22 - 3 * abs(sw) - 12 * max(0, -sw)), (9 + 10 * sw * drive, 13 - 2 * abs(sw) - 4 * sw), 0, -2.5 * sw, 1, 0, int(k) % 4)
def walk(k, lean=3., tired=0.):   # k = 0..8, one round = 52 px of way
    n, r = wren._stride(k / 8, 13, 6 - 2 * tired), wren._stride(k / 8 + .5, 13, 6 - 2 * tired); sw = np.cos(k / 8 * 2 * np.pi); b = np.cos(k / 2 * np.pi)   # lowest with both feet down, highest over the standing leg
    return P(0, 1 + b + 1.5 * tired, lean + 1.5 * tired * b, 0, .6 + .8 * tired * np.cos(k / 2 * np.pi - .9), (n[0] - 1, *n[1:]), (r[0] + 2, *r[1:]), (-3 - 8 * sw, 24 - max(0, -2 * sw)), (4 + 7 * sw, 24 - 2 * max(0, sw)), 0, -2 * sw, tail=2 * sw)
def check(d, p):   # the rules no pose may break
    J = joints(d, *p)
    for s in 'nf':
        h, f = np.array(J[s + 'h'], float), np.array(J[s + 'f'], float); v = f - h; r = np.hypot(*v); assert p[I[s + 'fl']] >= 1 or r < LEG + 1.6, ('foot off the ground', s, r, p)
        w, e, a = J[s + 'w'], J[s + 'e'], np.array(J[s + 's']); u, z = w - a, e - a; q = (u[0] * z[1] - u[1] * z[0]) * d; assert q >= -1e-6, ('elbow bends backwards', s)
        n = np.array((v[1], -v[0])) / r; kn = h + v / 2 + n * np.sqrt(max(0, 19.9 ** 2 - min(r, LEG) ** 2 / 4)) * (1 if n[0] * d > 0 else -1); assert (kn[0] - (h + v / 2)[0]) * d >= -1e-6, ('knee bends backwards', s)
if __name__ == '__main__':
    R = [[(1, q) for q in (STAND, COIL, COWER, knee(knee(PANT, 'n'), 'f'), SNAP)] + [(-1, q) for q in (BRACE, YANK, HEELS)], [(1, run(k)) for k in range(8)], [(1, walk(k)) for k in range(8)]]; o = []
    for r in R:
        w = []
        for d, p in r: k = key(d, p); L = figure(*k, face='alone' if d > 0 else 'reach'); i = np.full((*L.m.shape, 3), 150, np.uint8); q = L.m > 0; i[q] = RAMP[L.m, np.clip((L.s * 8).astype(int), 0, 7)][q]; w.append(i[PAD + 225:PAD + 370, PAD + 58:PAD + 178])
        o.append(np.hstack(w))
    a = np.vstack(o); Image.fromarray(a).resize((a.shape[1] * 2, a.shape[0] * 2), 0).save(sys.argv[1]); print('knees, elbows and soles: ok')
