# The bell has rung. hats: every hat on the bus turns to us, row after row, and a long pale hand lifts the one that kept the seat. driver: whose it is.
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
import passenger as ps, seat as st
from passenger import part, q as snap, grow, limb
from bus import rr, blank, stamp, bands
from counter import ease
from film_art import art
# ---- when things happen, in shares of T (for the sound)
TURN0, TURN_STEP, TURN_LEN = .04, .055, .14            # hats: row i (0 = the last row of the bus) turns from TURN0 + i * TURN_STEP; all still from TURN_END
TURN_END = TURN0 + 4 * TURN_STEP + TURN_LEN
REACH, GRIP, LIFT = (.47, .62), .64, (.67, .90)        # the hand comes in, closes on the brim, lifts
HAT_ON, THEN = (.14, .48), (.62, .70, .88, .97)        # driver: the hat comes down and lands; 68 years ago fades in, is there, begins to go, is gone
_c = {}
def got(k, fn, *a, **kw):   # built once, then kept
    if (k,) + a not in _c: _c[(k,) + a] = fn(*a, **kw)
    return _c[(k,) + a]
def flip(L): o = L.copy(); o.m, o.s, o.e = (a[:, ::-1].copy() for a in (L.m, L.s, L.e)); return o
def moved(L, dx, dy): return stamp(blank(), L, dx, dy)   # any layer, any distance; compose() only slides by PAD
def merged(*Ls):
    o = Layer()
    for L in Ls: stamp(o, L, 0, 0)
    return o
def remat(L, a, b, d=0): k = L.m == MATS[a]; L.m[k] = MATS[b]; L.s[k] = np.clip(L.s[k] + d / 8, .06, .94); return L

# ---- the bus from the front, seat.py's projection with the camera nearer: x = 135 + X * s, y = hy + Y * s
HY, FRONT, NEAR = 90, 1.33, 1.4   # eye line; scale of the first row and of the free seat
ROWS = [(.33, (62, 115)), (.46, (62, 115)), (.66, (62, 115)), (1., (62, 115)), (FRONT, (62,))]   # back to front
def room(hy):
    L = Layer(); sp = L.m.shape; b, g = blobs(sp, 301, 26, 3), streaks(sp, 302, 4, 18); X, Y = L.xx - 135, L.yy - hy
    S_ = np.stack([np.abs(X) / 150, Y / 216, -Y / 110, np.full(sp, .2)]); k, s = S_.argmax(0), S_.max(0); z = 1 / s; wx, wy = X / s, Y / s; far = np.clip((1.3 - s) / 1.1, 0, 1); wall, floor, ceil, back = (k == i for i in range(4)); w = wall | back
    L.put(w, 'glow', np.clip(.10 + .15 * far + .03 * b, 0, 1)); L.put(w & (wy > 46), 'wood', np.clip(.32 + .16 * far + .04 * g, 0, 1)); L.put(w & (np.abs(wy - 44) < 3), 'metal', .62)
    f = z % .62; win = wall & (wy > -66) & (wy < 34); L.put(win, 'metal', .55); L.put(win & (f > .09) & (f < .53) & (wy > -58) & (wy < 28), 'fog3', np.clip(.34 + .05 * b, 0, 1))
    L.put(ceil, 'wood', np.clip(.36 + .22 * far + .03 * g, 0, 1)); L.add(ceil & (z % .5 < .07), -.18); L.put(ceil & (np.abs(np.abs(wx) - 78) < 5), 'metal', .62)
    k = back & (np.abs(wx) < 104) & (wy > -70) & (wy < 32); L.put(k, 'metal', .5); k = back & (np.abs(wx) < 94) & (wy > -60) & (wy < 24); L.put(k, 'fog3', np.clip(.30 + .05 * b, 0, 1)); L.put(k & (np.abs(wx) < 5), 'metal', .5)
    L.put(floor, 'wood', np.clip(.30 + .16 * far + .05 * g, 0, 1)); L.add(floor & (np.abs(wx) % 26 < 1.6 / s), -.12)
    r = floor & (np.abs(wx) < 30); L.put(r, 'red', np.clip(.24 + .18 * far + .03 * b, 0, 1)); L.add(floor & (np.abs(np.abs(wx) - 27) < 1.2 / s), .14); return L
def lampbox(dy): return moved(st.lampbox(), 0, dy)
def sign():   # STOPPING: the bell has been rung
    L = Layer(); k = rr(L, 105, 58, 60, 13, 2); L.put(k, 'void', .7); L.rim(k, 0, -1, .3, 0); L.text(109, 58, 'STOPPING', 'red', .80, 8, glow=.80); return outline(L)
def seat_big(shadow):   # seat.seat at scale NEAR, painted for it
    s = NEAR; L = Layer(); sp = L.m.shape; P = lambda x, y: (135 + (x - 135) * s, HY + (y - st.HY) * s); R = lambda x, y, w, h, r=2: rr(L, *(round(v) for v in P(x, y)), round(w * s), round(h * s), round(r * s)); E = lambda x, y, a, b: L.ell(*P(x, y), a * s, b * s)
    b, g = blobs(sp, 311, 11, 3), streaks(sp, 312, 4, 12, axis=0); x, y = 135 + (L.xx - 135) / s, st.HY + (L.yy - HY) / s
    k = R(129, 280, 12, 56, 1); L.put(k, 'metal', .40); L.rim(k, -1, 0, .15, -.15); k = R(113, 334, 44, 7, 3); L.put(k, 'metal', .42); L.rim(k, 0, -1, .2, -.2)
    for a in (103, 163): k = R(a, 200, 4, 70); L.put(k, 'metal', .7); L.rim(k, -1, -1, .2, -.2)
    k = R(106, 190, 58, 82, 11); back = k; L.put(k, 'plum', np.clip(.82 - .00035 * (x - 135) ** 2 - .0012 * (y - 190) + .07 * b + .15 * np.exp(-((x - 134) / 17) ** 2 - ((y - 212) / 17) ** 2), 0, 1)); L.rim(k, 0, -1, .2, -.2); L.rim(k, 1, 0, -.05, -.05)
    for a in (120, 134, 149): X = round(P(a, 0)[0]); q = k & (y > 196); L.add(q & (L.xx == X), -.24); L.add(q & (L.xx == X + 1), .09)
    for b_ in (206, 224):
        for a in (112, 126, 141, 156): X, Y = (round(v) for v in P(a, b_)); L.put(L.rect(X, Y, 3, 3), 'plum', .34); L.put(L.rect(X, Y, 2, 1), 'plum', .92)
    q = k & (blobs(sp, 314, 7, 2) > .62) & (np.abs(x - 135) > 20); L.put(q, 'skin', .60); L.add(q & ~sh(q, 0, 1), .1)
    q = L.poly([P(*p) for p in ((151, 212), (157, 209), (160, 217), (154, 221))]); L.put(q, 'paper', .78); L.rim(q, 1, 1, .1, -.25)
    k = R(101, 262, 68, 24, 8); L.put(k, 'plum', np.clip(.90 - .022 * np.clip(y - 270, 0, 99) + .06 * b, 0, 1)); L.rim(k, 0, -1, .1, -.25); Y = round(P(0, 274)[1]); L.add(k & (L.yy == Y), -.25); L.add(k & (L.yy == Y + 1), .08); L.add(k & (np.abs(y - 280) < 5) & (g > .4), -.08)
    if shadow: L.add(E(137, 266, 30, 6), -.42); L.add(back & E(139, 250, 20, 20), -.16)
    else: L.add(k & E(134, 268, 24, 4), .10)   # the leather keeps the round print of the hat, polished
    return outline(L)
HX, HYB, HS = 135, 277, .42
def thirteen(L, x, y, k=2):   # the number on his ticket, k px strokes
    for j, w in enumerate(st.ONE3):
        for i, ch in enumerate(w):
            if ch == '0': L.put(L.rect(x + k * i + (i > 1), y + k * j, k, k), 'void', .5)
def seat_hat():   # the hat of the stranger, its ticket big enough to read
    L = Layer(); x, y = HX, HYB; ps.hat(L, x, y, HS); r, s = L.m == MATS['red'], L.s.copy(); L.put(r, 'red', np.clip(s + .12, 0, 1)); k = np.zeros(L.m.shape, bool)
    for i in range(17): k |= L.rect(x - 24 + i, y - 39 - i // 5 + (i % 5 == 2), 1, 33)
    part(L, k, 'paper', snap(.80 + .05 * blobs(L.m.shape, 88, 6, 2))); L.add(k & ~sh(k, 1, 0), .1); L.add(k & ~sh(k, -1, 0), -.18)
    thirteen(L, x - 23, y - 32)
    k = r & (L.yy > y - 11); L.put(k, 'red', np.clip(s + .12, 0, 1)); L.add(k & ~sh(k, 0, 1), .12); return outline(L)

# ---- the passengers: seat.py's bodies and hats; the head is a drum with a chin painted on it, so it really turns
SC, SB, N = st.SC, st.SB, 8
def chin(q):
    L = Layer(w=st.SW, h=200)
    if q == FRONT: ps.face(L, SC, SB + 17, .26); L.m[L.yy < SB - 2] = 0; L.m[L.m != MATS['pale']] = 0
    else: r = st.CHIN[q]; ps.bits(L, SC - len(r[0]) // 2, SB + 1, r, 'pale')
    return L
def head(q, n):   # n = 0 turned to the window .. N at us, N + 1 a little past
    F = got('chin', chin, q); L = Layer(w=st.SW, h=200); a = np.radians(78) * (1 - n / N)
    for y in np.flatnonzero(F.m.any(1)):
        x = np.flatnonzero(F.m[y]); c, R = (x[0] + x[-1]) / 2, (x[-1] - x[0]) / 2 + .5; X = np.arange(x[0], x[-1] + 1); th = np.arcsin(np.clip((X - c) / R, -1, 1)) - a; k = np.abs(th) < 1.5
        src = np.clip(np.round(c + R * np.sin(th)), x[0], x[-1]).astype(int); L.m[y, X] = np.where(k, F.m[y, src], MATS['coat']); L.s[y, X] = np.where(k, F.s[y, src] * (1 - .55 * a), .30)
    return outline(L)
def figure(q, n, sg):   # -> body, head, hat of one passenger; the hat hangs low until he turns
    if ('fig', q, n, sg) not in _c:
        away = 1 - n / N; o = stamp(blank_s(), got('body', st.body, q), 0, 0); dy, dx = round(8 * q * away), round(4 * q * away); stamp(o, got('head', head, q, n), round(dx * .6), round(dy * .55)); stamp(o, got('hat', st.hat, q), dx, dy)
        if q == FRONT: L_ = o.m == MATS['coat']; o.s[L_] = np.clip(o.s[L_] + .05, 0, 1)
        _c['fig', q, n, sg] = o if sg > 0 else flip(o)
    return _c['fig', q, n, sg]
def blank_s(): L = Layer(w=st.SW, h=200); return L
def turn(u, i):   # a short breath the other way, the turn, a little too far, still
    v = np.clip((u - TURN0 - i * TURN_STEP) / TURN_LEN, 0, 1); return ease(v, .10, .86) + .12 * np.sin(np.pi * np.clip((v - .66) / .34, 0, 1))
def row(i, n, hy):
    if ('row', i, n, hy) not in _c:
        q, cols = ROWS[i]; o = blank()
        for X in cols[::-1]:
            for sg in (-1, 1): stamp(o, figure(q, n, sg), round(135 + sg * X * q) - SC, round(hy + 79 * q) - SB)
        _c['row', i, n, hy] = o
    return _c['row', i, n, hy]
def dust(img, t, x0, x1, y0, y1, n=18, seed=5):
    r = np.random.default_rng(seed)
    for _ in range(n):
        a, b, p, v = r.uniform(x0, x1), r.uniform(0, y1 - y0), r.uniform(0, 6.3), r.uniform(2, 6); x, y = int(a + 5 * np.sin(t * .5 + p)), int(y0 + (b - v * t) % (y1 - y0)); img[y, x] = np.maximum(img[y, x], RAMP[MATS['glow'], 5 if np.sin(t * 1.3 + p) > 0 else 3])
def flame(t): return 1 + .03 * np.sin(t * 5.1) + .02 * np.sin(t * 11)
def cone(img, y0, x0, k, fl):   # the lamp's light in the dusty air
    half = x0 + (YY - y0) * k; g = np.clip((half - np.abs(XX - 135)) / 16, 0, 1) * np.clip((300 - YY) / 60, 0, 1) * (YY > y0) * .24 * fl; return np.clip(img + np.array((255, 196, 104)) * bands(g * 4, 4)[..., None] * .16, 0, 255).astype(np.uint8)
def fingers():   # his hand under the brim: thin wrist, narrow palm, four long fingers with one joint too many to count
    L = Layer(); tw = .05 * streaks(L.m.shape, 71, 2, 9); k = limb(L, [(238, 286), (262, 288), (318, 293)], [12, 15, 18], 'coat', .60, .22, (-.4, -.9), tex=tw); L.add(k & ~sh(k, 0, 1), .16)
    for x in (252, 268): z = L.line([(x, 272), (x + 5, 288), (x + 2, 304)], 1) & k; L.add(z, -.16); L.add(sh(z, 1, 0) & k & ~z, .10)
    limb(L, [(240, 285), (224, 284), (212, 283)], [6, 6.6, 9.5], 'pale', .56, .26); k = L.poly([(233, 275), (238, 274), (239, 297), (234, 296)]); part(L, k, 'white', .62); L.add(k & (L.yy > 288), -.2)
    for i in (3, 2, 1, 0):
        y = 277 + 4.6 * i; n = (54, 60, 56, 43)[i]; P = [(210, y), (210 - n * .36, y - 2.5 + i), (210 - n * .70, y - 1.5 + i * .6), (210 - n, y - 4 + i * .3)]; limb(L, P, [3.3, 2.9, 2.4, 1.7], 'pale', .66 - .05 * i, .24, join=(211, y, 5, 5))
        for a, b in P[1:3]: L.add(L.rect(round(a), round(b) - 2, 1, 4) & (L.m == MATS['pale']), -.16); L.add(L.rect(round(a) + 1, round(b) - 2, 2, 2) & (L.m == MATS['pale']), .12)
        L.put(L.rect(round(P[3][0]) - 1, round(P[3][1]) - 1, 4, 2), 'pale', .95)
    for y in (279, 284, 289): L.add(L.line([(226, y + (284 - y) * .5), (213, y)], 1), .12)   # sinews
    return L
def thumb(): L = Layer(); limb(L, [(219, 279), (203, 270), (188, 270), (177, 273)], [4.2, 3.8, 3.0, 2.0], 'pale', .70, .24, join=(220, 280, 6, 6)); L.add(L.rect(189, 267, 1, 5) & (L.m == MATS['pale']), -.16); L.put(L.rect(176, 271, 5, 2), 'pale', .95); return L
def hats(t, T):
    if ('thumb',) not in _c: got('fingers', fingers); got('thumb', thumb); [got('seat', seat_big, k) for k in (True, False)]   # all built on the first frame
    u = t / T; fl = flame(t); img0 = [(got('room', room, HY), 0, 0, (.78 + lamp(135, 120, 150, .6) + lamp(135, 330, 110, .7, sy=.5)) * fl), (got('box', lampbox, -62), 0, 0, 1), (got('sign', sign), 0, 0, 1)]
    for i in range(5):
        n = int(np.clip(round(turn(u, i) * N), 0, N + 1)); img0.append((row(i, n, HY), 0, 0, ((1.32, 1.26, 1.18, 1.04, .84)[i] + lamp(135, 200, 150, .55)) * fl * (.80 + .025 * n)))
    a, l = ease(u, *REACH), ease(u, *LIFT); dip = 2 * np.sin(np.pi * np.clip((u - GRIP) / .05, 0, 1)); up = l + .05 * np.sin(np.pi * np.clip((u - LIFT[1] + .03) / .08, 0, 1)); dy = round(dip - 58 * up); dx = round(-6 * up)
    rx, ry = round(110 * (1 - a)) + dx, round(10 * (1 - a) - 3 * np.sin(np.pi * a)) + dy; li = (.90 + lamp(135, 250, 130, .34)) * fl; hl = (.84 + lamp(135, 225, 150, .30)) * fl
    parts = img0 + [(got('seat', seat_big, up < .08), 0, 0, li)]; hat_ = (moved(got('shat', seat_hat), dx, dy), 0, 0, li * 1.06)
    if a > 0: parts += [(moved(got('fingers', fingers), rx, ry), 0, 0, hl), hat_, (moved(got('thumb', thumb), rx, ry - (u < GRIP) * 4), 0, 0, hl)]
    else: parts.append(hat_)
    img = cone(compose(parts), 46, 16, .30, fl); dust(img, t, 90, 180, 60, 290); img = bloom(img, 135, 42, 54, (255, 200, 110), .26 * fl, 5); return bloom(img, 135, 64, 40, (220, 60, 30), .16, 4)

# ---- driver
DX, DY, MY = -105, 108, 242   # film portrait -> our canvas; his mouth
def face(mood, lid, eyes, hat):   # Tobias at the end: the bare head nobody has seen, brown hair gone grey. hat = with the brim's shadow
    l, a, b, m = dict(guilt=('low', 4, -2, 'press'), calm=('open', 2, 0, 'calm'), sad=('low', 4, -1, 'sad'))[mood]; A = lambda *q: art('tobias', *q, dx=DX, dy=DY); age = 'long' if hat else 'coat'
    f = [A('_b_face', age), A('_b_eyes', age, lid or l, *eyes), A('_b_brows', 'long', a, b), A('_b_mouth', 'long', m, 0)]; o = merged(*(remat(L, 'skin', 'pale') for L in f)); h = remat(A('_b_top', 'coat'), 'wood', 'white', -1 if hat else 0); return merged(remat(o, 'wood', 'white', -1), h)
def body(): return ps.bust(Layer(), 135, MY, .82)
def hat_big(): L = ps.hat(Layer(), 135, 77 + DY, .82); k = (L.m == MATS['paper']) | (L.m == MATS['red']) & (L.yy < 162); L.put(k, 'paper', .74); L.add(k & ~sh(k, -1, 0), -.14); thirteen(L, 103, 141); return L
def arm(dy):   # his arm, screen left, holding the brim when the hat is dy above its place
    L = Layer(); tw = .05 * got('tw1', streaks, L.m.shape, 71, 2, 9) + .05 * got('tw2', blobs, L.m.shape, 72, 14, 3); e = (-30 - dy * .12, 322 + dy * .55)
    limb(L, [(66, 345), (30, 338 + dy * .20), e], [26, 23, 21], 'coat', .62, .20, (-.5, -.8), tex=tw, join=(76, 345, 34, 40)); k = L.m == MATS['coat']
    for x in (52, 26, 8): z = L.line([(x, 300 + dy * .3), (x + 8, 330), (x + 3, 372)], 2) & k; L.add(z, -.12); L.add(sh(z, 2, 0) & k & ~z, .09)
    L.add(k & ~sh(k, 1, 1), .10); return merged(L, moved(got('pinch', art, 'tobias', 'H_', 114, 128, -52, 'pinch', 1, mat='pale', n=5, sleeve='long', dx=DX - 6, dy=DY - 15), 0, dy))
def uniform():
    b, h = art('tobias', 'bust_parts', 'calm', 'driver', dx=DX, dy=DY)
    r = PAD + 388; b.m[r:], b.s[r:], b.e[r:] = b.m[r], b.s[r], 0   # the film cuts him at the picture's edge: his jacket goes on
    y = slice(PAD + 298, PAD + 340); k = np.zeros(b.m.shape, bool); k[y] = b.m[y] == MATS['glow']; k = grow(grow(k)); [a.__setitem__(k, np.roll(a, 14, 1)[k]) for a in (b.m, b.s, b.e)]   # no brass buttons where the captions stand: they read as commas
    return b, h
def driver(t, T):
    u = t / T; fl = flame(t); d = ease(u, *HAT_ON); lift = 78 * (1 - d) + 4 * np.sin(np.pi * np.clip((u - .05) / .10, 0, 1)); dy = -round(lift) + round(2 * np.sin(np.pi * np.clip((u - HAT_ON[1] + .03) / .09, 0, 1)))
    br = round(.5 + .5 * np.sin(t * 2.2)); nod = 2 if u < .10 else 1 if u < .54 else 0; on = u > .52
    lid = 'down' if u < .52 else 'half' if u < .56 else 'shut' if abs(u - .93) < .02 else None; mood = 'guilt' if u < .60 else 'calm'
    A, B = got('face', face, mood, lid, (0, 0), False), got('face', face, mood, lid, (0, 0), True); f = A.copy(); k = f.yy < 219 + min(0, dy) + nod; f.m[k], f.s[k] = B.m[k], B.s[k]; f.m[f.yy < 188 + dy] = 0   # the brim's shadow comes down over his face with the hat
    L0 = lamp(40, 150, 300, fl); li = .66 + .74 * L0; a = got('arm', arm, min(dy, 0)); a2 = got('arm2', lambda y: flip(arm(y)), min(dy, 0)); lr = li * .92
    bg = [(got('room', room, 128), 0, 0, (.55 + lamp(135, 140, 170, .55)) * fl)] + [(row(i, N, 128), 0, 0, (1.0, .92, .80, .60)[i] * fl) for i in range(4)] + [(got('box', lampbox, -54), 0, 0, 1)]
    back = compose(bg); back = np.clip(back * np.array((1.0, .90, .80)), 0, 255).astype(np.uint8)
    def him(q, warm): img = compose(q); m = np.zeros((H, W), bool); [np.logical_or(m, sh(L.m, 0, y)[PAD:PAD + H, PAD:PAD + W] > 0, out=m) for L, _, y, _ in q]; return np.where(m[..., None], np.clip(img * warm, 0, 255).astype(np.uint8), back)
    img = him([(got('body', body), 0, br, li), (f, 0, nod, li * 1.08), (a, 0, 0, np.minimum(li, 1.02)), (a2, 0, 0, lr), (got('hat_big', hat_big), 0, dy, li * 1.10)], np.array((1.20, .98, .84)))
    v = ease(u, *THEN[:2]) * (1 - ease(u, *THEN[2:]))
    if v > 0:
        b, h = got('uniform', uniform)
        now = him([(b, 0, br, li), (h, 0, 0, li * 1.02)], np.array((1.06, 1.0, .90))); img = np.where((BAYER < v * 1.01)[..., None], now, img)
    dust(img, t, 20, 250, 60, 290, 24); return bloom(img, 0, 120, 120, (255, 190, 96), .20 * fl, 5)

SHOTS = dict(hats=3.4, driver=3.0)
def check(ns, out):
    import time; os.makedirs(out, exist_ok=True)
    for n, T in SHOTS.items() if ns is globals() else ns['SHOTS'].items():
        f = ns[n]; a = time.time(); [f(k / FPS, T) for k in range(0, int(T * FPS), 2)]; b = time.time() - a; c = []
        for t in (0, T / 2, T - 1 / 30):
            i = f(t, T); assert i.shape == (H, W, 3) and i.dtype == np.uint8 and (i == f(t, T)).all()
        for k in range(0, int(T * FPS), 3): a = time.time(); f(k / FPS, T); c.append(time.time() - a)
        assert f(1, T * 1.3).shape == (H, W, 3) and max(c) < .15, (n, max(c)); save(np.hstack([f(min(T * j / 4, T - 1 / 30), T) for j in range(5)]), f'{out}/{n}_strip.png', 2); print(n, 'first pass %.1f s, then median %.3f max %.3f s per frame' % (b, np.median(c), max(c)))
if __name__ == '__main__': check(globals(), sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/087405508710/scratchpad/p3/hats')
