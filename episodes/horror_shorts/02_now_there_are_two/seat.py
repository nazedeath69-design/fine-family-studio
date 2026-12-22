# The cliffhanger: the doors of Bus 13 fold open on a full bus with exactly one free seat.
# One projection for everything inside: screen x = 135 + X*s, y = HY + Y*s, with s = 1 at the empty seat, smaller = farther back.
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('..', '../cast', '../01_never_wait_alone')]
import numpy as np
from engine.px import *
import bus, passenger as ps
from bus import rr, blank, stamp, smooth, bands
HY, FLOOR, WALL, CEIL, BACK = 126, 216, 150, 86, .20
ROWS = [(.24, (62, 115)), (.33, (62, 115)), (.46, (62, 115)), (.66, (62,)), (1., (62,))]   # scale, seat columns; back to front
SW, SC, SB = 101, 50, 44                                                                   # figure sprite: width, centre x, brim line
_c = {}
def got(k, fn):
    if k not in _c: _c[k] = fn()
    return _c[k]
def flip(L):
    o = L.copy(); o.m, o.s, o.e = (a[:, ::-1].copy() for a in (L.m, L.s, L.e)); return o

# ---- the bus from the door to the back window: a box seen from its open end
def room():
    L = Layer(); sp = L.m.shape; st, g = blobs(sp, 301, 26, 3), streaks(sp, 302, 4, 18); X, Y = L.xx - 135, L.yy - HY
    S = np.stack([np.abs(X) / WALL, Y / FLOOR, -Y / CEIL, np.full(sp, BACK)]); k, s = S.argmax(0), S.max(0); z = 1 / s; wx, wy = X / s, Y / s
    far = np.clip((1 - s) / .8, 0, 1)                                                      # warm haze thickens with distance
    wall, floor, ceil, back = (k == i for i in range(4))
    L.put(wall | back, 'glow', np.clip(.13 + .15 * far + .03 * st, 0, 1)); low = (wall | back) & (wy > 46); L.put(low, 'wood', np.clip(.34 + .16 * far + .04 * g, 0, 1))
    L.put((wall | back) & (np.abs(wy - 44) < 3), 'metal', .62)
    f = z % .62; win = wall & (wy > -56) & (wy < 34); L.put(win, 'metal', .55); L.put(win & (f > .09) & (f < .53) & (wy > -50) & (wy < 28), 'fog3', np.clip(.34 + .05 * st, 0, 1))
    L.put(ceil, 'wood', np.clip(.40 + .20 * far + .03 * g, 0, 1)); L.add(ceil & (z % .5 < .07), -.18); L.put(ceil & (np.abs(np.abs(wx) - 78) < 5), 'metal', .62)
    q = back & (np.abs(wx) < 104) & (wy > -58) & (wy < 32); L.put(q, 'metal', .5); q = back & (np.abs(wx) < 94) & (wy > -48) & (wy < 24); L.put(q, 'fog3', np.clip(.30 + .05 * st, 0, 1)); L.put(q & (np.abs(wx) < 5), 'metal', .5)
    L.put(floor, 'wood', np.clip(.32 + .14 * far + .05 * g, 0, 1)); L.add(floor & (np.abs(wx) % 26 < 1.6 / s), -.12)
    r = floor & (np.abs(wx) < 30); L.put(r, 'red', np.clip(.26 + .16 * far + .03 * st, 0, 1)); L.add(floor & (np.abs(np.abs(wx) - 27) < 1.2 / s), .14)
    for j, y in enumerate((384, 401)):
        L.put(L.rect(20, y, 230, 19), 'wood', np.clip(.36 - .07 * j + .06 * g, 0, 1)); L.put(L.rect(20, y, 230, 3), 'metal', .66); [L.add(L.rect(x, y + 1, 3, 1), -.3) for x in range(22, 250, 7)]
    return L
def lampbox():   # the one lamp that still works
    L = Layer(); q = rr(L, 119, 98, 32, 6, 2); L.put(q, 'metal', .6); L.rim(q, 0, -1, .1, -.3); L.put(rr(L, 122, 102, 26, 5, 2), 'glow', .8, .84); return outline(L)

# ---- the free seat and the hat that keeps it
def seat():
    L = Layer(); sp = L.m.shape; st, g = blobs(sp, 311, 9, 3), streaks(sp, 312, 3, 9, axis=0)
    q = L.rect(129, 280, 12, 56); L.put(q, 'metal', .40); L.rim(q, -1, 0, .15, -.15); q = rr(L, 113, 334, 44, 7, 3); L.put(q, 'metal', .42); L.rim(q, 0, -1, .2, -.2)
    for x in (103, 163): q = rr(L, x, 200, 4, 70, 2); L.put(q, 'metal', .7); L.rim(q, -1, -1, .2, -.2)
    b = rr(L, 106, 190, 58, 82, 11); L.put(b, 'plum', np.clip(.80 - .0010 * (L.xx - 135) ** 2 * .35 - .0012 * (L.yy - 190) + .07 * st, 0, 1)); L.rim(b, 0, -1, .2, -.2); L.rim(b, 1, 0, -.05, -.05)
    for x in (120, 134, 149): L.add(b & L.rect(x, 196, 1, 74), -.24); L.add(b & L.rect(x + 1, 196, 1, 74), .09)
    for y in (206, 224): [L.put(L.rect(x, y, 2, 2), 'plum', .34) or L.add(L.rect(x, y - 1, 2, 1), .12) for x in (112, 126, 141, 156)]
    q = b & (blobs(sp, 314, 5, 2) > .62) & (np.abs(L.xx - 135) > 20); L.put(q, 'skin', .60); L.add(q & ~sh(q, 0, 1), .1)      # leather worn pale at the edges
    L.add(b, .15 * np.exp(-((L.xx - 134) / 17) ** 2 - ((L.yy - 212) / 17) ** 2))
    q = L.poly([(151, 212), (157, 209), (160, 217), (154, 221)]); L.put(q, 'paper', .78); L.rim(q, 1, 1, .1, -.25)
    c = rr(L, 101, 262, 68, 24, 8); L.put(c, 'plum', np.clip(.90 - .022 * np.clip(L.yy - 270, 0, 99) + .06 * st, 0, 1)); L.rim(c, 0, -1, .1, -.25); L.add(c & L.rect(101, 274, 68, 1), -.25); L.add(c & L.rect(101, 275, 68, 1), .08)
    L.add(c & (np.abs(L.yy - 280) < 5) & (g > .4), -.08); outline(L)
    L.add(L.ell(137, 266, 30, 6), -.42); L.add(b & L.ell(139, 250, 20, 20), -.16)                                         # the hat's shadow
    return L
ONE3 = ['.0.000', '00...0', '.0...0', '.0..00', '.0...0', '.0...0', '000000']
def seat_hat():
    L = Layer(); x, y = 135, 261; ps.hat(L, x, y, .29); b, s = L.m == MATS['red'], L.s.copy(); L.put(b, 'red', np.clip(s + .12, 0, 1))
    k = np.zeros(L.m.shape, bool)
    for i in range(11): k |= L.rect(119 + i, y - 27 - i // 4, 1, 22)
    ps.part(L, k, 'paper', .86); L.add(k & ~sh(k, 1, 0), .1); L.add(k & ~sh(k, -1, 0), -.18); L.add(k & (L.yy < y - 25), -.1)
    for j, r in enumerate(ONE3):
        for i, ch in enumerate(r):
            if ch == '0': L.put(L.rect(121 + i + (i > 2), y - 21 + j, 1, 1), 'void', .5)
    L.put(b & (L.yy > y - 9), 'red', np.clip(s + .12, 0, 1)); return outline(L)

# ---- the passengers: seat + coat, head, hat are separate small sprites, so a head can turn by whole pixels
CHIN = {1.: ['0111111111111110'] * 11 + ['.01112222211110.', '.12233333322110.', '.13445544443210.', '.24556554443210.', '.24556655443210.', '.21111111111210.', '.13455554443210.', '..245666543210..', '..134566543210..', '...2455543210...', '....23443210....'],
        .66: ['0111111110'] * 7 + ['.01222210.', '.13443321.', '.24554321.', '.21111121.', '.14555321.', '..245432..', '...2332...'],
        .46: ['0111110'] * 5 + ['.12221.', '1344321', '.21112.', '.24543.', '..243..'], .33: ['01110'] * 4 + ['13431', '21112', '.343.'], .24: ['010'] * 3 + ['242', '353', '.3.']}
def body(q):   # sitting, seen from the front: back rest, pedestal, cushion level with the free seat's, coat, shins, thighs and knees over the edge, hands on them
    L = Layer(w=SW, h=200); sp = L.m.shape; P = lambda pts: L.poly([(SC + a * q, SB + b * q) for a, b in pts]); x, y = (L.xx - SC) / q, (L.yy - SB) / q; st = blobs(sp, 321, max(3, int(9 * q)), 2); g = streaks(sp, 322, 2, 8, axis=0)
    B = lambda x0, y0, w, h, r: rr(L, round(SC + x0 * q), round(SB + y0 * q), round(w * q) + 1, max(2, round(h * q)), r * q)
    k = B(-4, 80, 8, 50, 1); ps.part(L, k, 'metal', .42); k = B(-13, 129, 26, 6, 2); ps.part(L, k, 'metal', .40)
    k = B(-25, 12, 50, 60, 8); ps.part(L, k, 'plum', np.clip(.46 + .06 * st, 0, 1)); L.rim(k, 0, -1, .2, -.1); L.rim(k, -1, 0, .12, -.1)
    k = B(-28, 58, 56, 23, 7); ps.part(L, k, 'plum', np.clip(.60 + .05 * st - .010 * (y - 58), 0, 1)); L.rim(k, 0, -1, .2, -.2); L.add(k & (np.abs(y - 70) < .6 / q), -.2)
    k = P([(-7, 18), (7, 18), (12, 28), (21, 34), (24, 44), (23, 64), (-23, 64), (-24, 44), (-21, 34), (-12, 28)])
    v = .50 - .007 * x + .11 * np.exp(-((x + 9 + .06 * y) / 2.5) ** 2) - .10 * np.exp(-((x + 4 + .05 * y) / 2) ** 2) + .05 * st + .05 * g - .012 * np.clip(y - 48, 0, 99)
    ps.part(L, k, 'coat', np.clip(v, .05, 1)); L.add(k & ~sh(k, 1, 0), .34); L.add(k & ~sh(k, 2, 0), .10); L.add(k & ~sh(k, 1, 1), .06)
    for sg in (-1, 1):
        k = P([(sg * 6, 76), (sg * 17, 76), (sg * 16, 126), (sg * 8, 126)]); ps.part(L, k, 'coat', np.clip(.30 - .012 * (x - sg * 12) + .04 * g, 0, 1)); L.add(k & ~sh(k, 1, 0), .16)                                     # shin
        k = P([(sg * 6, 126), (sg * 17, 126), (sg * 18, 135), (sg * 5, 135)]); ps.part(L, k, 'coat', .16); L.add(k & ~sh(k, 0, 1), .22)                                                                          # shoe
        k = B(sg * 12 - 9, 55, 18, 26, 7); ps.part(L, k, 'coat', np.clip(.60 - .017 * np.clip(y - 62, 0, 99) - .010 * (x - sg * 12) + .04 * st, 0, 1)); L.add(k & ~sh(k, 1, 0), .16); L.add(k & ~sh(k, 0, 1), .12)   # thigh coming at us, knee
    if q > .4:
        for sg in (-1, 1):
            z = P([(sg * 12, 14), (sg * 3, 32), (sg * 7, 42), (sg * 15, 34)]); ps.part(L, z, 'coat', .56 - .08 * (sg > 0)); L.add(z & ~sh(z, 1, 1), .16)       # turned-up collar
            L.add(L.line([(SC + sg * 17 * q, SB + 44 * q), (SC + sg * 18 * q, SB + 56 * q)], 1), -.16)
    if q == 1:   # long hands laid politely on the knees
        for sg in (-1, 1):
            z = P([(sg * 22, 48), (sg * 14, 48), (sg * 8, 58), (sg * 16, 61)]); ps.part(L, z, 'coat', .52); L.add(z & ~sh(z, 1, 1), .18)      # cuff
            r = ['.35543..', '3566543.', '35665432', '34.4.3.2', '34.4.3.2', '34.4.3.2', '34.4.3.2', '23.4.3.1', '.3.3.2.1', '.2.3.2..', '...2.1..']; ps.bits(L, SC + sg * 11 - 4, SB + 59, r if sg > 0 else [w[::-1] for w in r], 'pale')
        L.put(L.rect(SC - 1, SB + 48, 2, 2), 'glow', .32)
    return outline(L)
def head(q):
    L = Layer(w=SW, h=200); r = CHIN[q]; ps.bits(L, SC - len(r[0]) // 2, SB + 1, r, 'pale'); L.s *= .78 if q == 1 else 1; return outline(L)
def hat(q):
    L = Layer(w=SW, h=200); ps.hat(L, SC, SB, .23 * q); L.add(L.m == MATS['red'], .10); k = L.m == MATS['coat']; L.add(k & ~sh(k, 0, 1), .16); return outline(L)
def figs():   # right side as painted (lit from the left, by the lamp over the aisle), left side mirrored
    o = {}
    for q, _ in ROWS:
        for n, f in (('body', body), ('head', head), ('hat', hat)): r = f(q); o[n, q, 1] = r; o[n, q, -1] = flip(r)
    return o
GAZE = {1.: (3, 3), .66: (2, 2), .46: (2, 1), .33: (1, 1), .24: (1, 0)}   # how far a hat is turned away / bowed before it turns, px
def crowd(t, tn, push):
    """-> [Layer per row], ember points [(x, y, scale)]. tn 0 = looking off, 1 = at us (may run a little past both ends)."""
    F = got('figs', figs); out, em = [], []
    for q, cols in ROWS:
        o = blank(); gx, gy = GAZE[q]; p = round(push * 3 * (q - .3)) if q > .4 else 0
        for X in cols[::-1]:
            for sg in (-1, 1):
                x, y = 135 + sg * (X * q + p), HY + 79 * q + p; a = int(round(gx * (1 - tn))); d = int(round(gy * (1 - tn)))
                bob = int(np.sin(t * 7.5) > .25) if (q == 1 and sg == 1 and tn < .2) else 0
                X0, Y0 = round(x) - SC, round(y) - SB
                for n, dx, dy in (('body', 0, 0), ('head', sg * int(round(a * 1.5)), d // 2), ('hat', sg * a, d + bob)): stamp(o, F[n, q, sg], X0 + dx, Y0 + dy)
                em.append((round(x) - sg * round(3 * q), round(y) + 2 + round(6 * q), q))
        out.append(o)
    return out, em
def ember(img, x, y, r, a):   # small halo and hot core, cheap: only its own window
    x, y = int(x), int(y); s = slice(y - r, y + r + 1), slice(x - r, x + r + 1); d = np.clip(1 - np.hypot(XX[s] - x, YY[s] - y) / r, 0, 1) ** 1.5 * .55 * a
    img[s] = np.clip(img[s] + np.array((255, 105, 30)) * (np.floor(d * 5 + BAYER[s] * .8) / 5)[..., None], 0, 255); w = 1 + (r > 5)
    img[y, x:x + w] = img[y, x:x + w] * (1 - a) + RAMP[MATS['eye'], 5] * a
    if r > 5: img[y + 1, x] = img[y + 1, x] * (1 - a) + RAMP[MATS['eye'], 3] * a
def dust(img, t):
    r = np.random.default_rng(5)
    for _ in range(16):
        a, b, p, v = r.uniform(108, 162), r.uniform(0, 165), r.uniform(0, 6.3), r.uniform(2, 6); x, y = int(a + 5 * np.sin(t * .5 + p)), int(112 + (b + v * t) % 165)
        img[y, x] = np.maximum(img[y, x], RAMP[MATS['glow'], 5 if np.sin(t * 1.3 + p) > 0 else 3])

def _frame(t, c, tn=0, glow=0, push=0, knock=0):
    P = got('set', lambda: dict(room=room(), lamp=lampbox(), seat=seat(), hat=seat_hat(), out=bus.outside(), f=blobs((H, W), 41, 12, 3), wet=streaks((H, W), 95, 8, 34, keep=.4) > -.2))
    leaf, gl = bus.leaves_door(c - .012 * knock); s = slice(PAD, PAD + H), slice(PAD, PAD + W); gl = gl[s]
    fl = 1 + .03 * np.sin(t * 5.1) + .02 * np.sin(t * 13) - .13 * np.exp(-((t % 3.7 - 2.9) / .10) ** 2)                      # one soft dip every few seconds
    dim = np.where(gl, .82, 1); p2 = round(2 * push); rows, em = crowd(t, tn, push)
    parts = [(P['room'], 0, 0, (.80 + lamp(135, 150, 130, .55) + lamp(135, 356, 70, .8, sy=.45)) * fl * dim)]
    parts += [(o, 0, 0, (1.25 - .10 * i + lamp(135, 190, 120, .5)) * fl * dim) for i, o in enumerate(rows[:-1])]
    li = (.86 + lamp(135, 215, 130, .34)) * fl * dim
    parts += [(P['lamp'], 0, 0, 1), (P['seat'], 0, p2, li), (P['hat'], 0, p2, li * 1.05), (rows[-1], 0, 0, (.80 + lamp(135, 215, 120, .85)) * fl * dim)]
    img = compose(parts); half = 12 + (YY - 104) * .19; q = np.clip((half - np.abs(XX - 135)) / 14, 0, 1) * np.clip((290 - YY) / 40, 0, 1) * (YY > 104) * .24 * fl      # the lamp's cone in the dusty air
    img = np.clip(img + np.array((255, 196, 104)) * bands(q * 4, 4)[..., None] * .25 * .6, 0, 255).astype(np.uint8); dust(img, t)
    if glow > 0:
        for x, y, z in em: ember(img, x, y, 7 if z == 1 else 5 if z > .4 else 3, glow)
    fog = gl * bands(.82 + .24 * P['f'] + .06 * np.sin(t * .8) - .002 * (YY - 160), 6) * .84 * ((leaf.m[s] == 0)); img = np.clip(img * (1 - fog[..., None]) + np.array((222, 170, 92)) * fl * fog[..., None], 0, 255).astype(np.uint8)   # breath of a full bus on the inside of the glass
    front = compose([(leaf, 0, 0, .72 + lamp(135, 60, 380, .34)), (P['out'], 0, 0, .72 + lamp(135, 56, 260, .5))]); k = (leaf.m[s] > 0) | (P['out'].m[s] > 0); img[k] = front[k]
    img = bloom(img, 135, 51, 60, (255, 200, 110), .16 * fl, 5)
    y = np.arange(440, H); src = np.clip(436 - (y - 436) * 3, 0, H - 1); img[y] = np.where(P['wet'][y][..., None], np.maximum(img[y], (img[src] * .42).astype(np.uint8)), img[y])
    return bus.puffs(img, [((37 * i + 9 * t * (1 + i % 2)) % 330 - 30, 446 - 7 * np.sin(t * .7 + i * 2), 30 + 6 * (i % 3), .34) for i in range(7)], (98, 100, 110))

def shot_seat(t, T):
    u = t / T; o = np.clip((u - .03) / .17, 0, 1); c = 1 - .855 * smooth(o) ** .9 + .025 * np.sin(np.clip((u - .19) / .05, 0, 1) * 3.14)
    s = t - .82 * T; tn = -.35 * np.sin(np.clip((s + .12) / .12, 0, 1) * 3.14) + 1.0 * smooth(s / .34)
    return _frame(t, c, tn, smooth((s - .30) / .35), smooth((u - .2) / .75), np.sin(np.clip((u - .01) / .02, 0, 1) * 3.14))
def bus_wait(t, T): return _frame(t, 1.)

SHOTS = dict(shot_seat=7.0, bus_wait=3.0)
if __name__ == '__main__':
    import time; out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/087405508710/scratchpad/p2/seat'; os.makedirs(out, exist_ok=True)
    for n, T in SHOTS.items():
        f = globals()[n]; b = time.time(); f(0, T); b = time.time() - b; c = []; strip = []
        for u in (0, .1, .14, .5, .81, .87, .93, 1):
            t = min(T * u, T - 1 / FPS); a = time.time(); i = f(t, T); c.append(time.time() - a); assert i.shape == (H, W, 3) and i.dtype == np.uint8; assert (f(t, T) == i).all(); strip.append(i); save(i, f'{out}/{n}_{round(u * 100)}.png', 3)
        f(T / 2, T * 1.3); save(np.vstack([np.hstack(strip[:4]), np.hstack(strip[4:])]), f'{out}/{n}_strip.png', 1); print(n, 'build %.1f' % b, 'frame %.3f max %.3f' % (np.median(c), max(c))); assert max(c) < .15
