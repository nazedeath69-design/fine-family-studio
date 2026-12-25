# Hiding: the door from inside, and the time under the desk. Floor level, near and far, long holds. She is only a hem, one shoe, one bare foot, one hand; never the dial.
#   his view = exch_now.low(); IN = from the room into the kneehole where he sits
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from functools import lru_cache
from engine.wpx import *
import acts_a as aa, exch_now as xn, dialop as op
wren = aa.wren; S, part, tone, step, lock, shape, grow, strand, crv = (getattr(wren, n) for n in 'S part tone step lock shape grow strand crv'.split())
lay, ramp, front, blink = aa.lay, aa.ramp, aa.front, aa.blink
AMB = (228, 132, 48)
def one(img, x, y, k, col=(176, 190, 188)):   # one grain of dust with a short tail
    x, y = int(round(x)), int(round(y))
    if 0 <= x < W and 1 <= y < H and k > 0: img[y, x] = img[y, x] + (np.array(col) - img[y, x]) * k; img[y - 1, x] = img[y - 1, x] + (np.array(col) - img[y - 1, x]) * k * .4
    return img

# ================================================================ c5_hush: his back to the door
GAPS = (22, 86, 151, 330, 393, 456)   # where the boards of the door don't meet; cold night shines in
def _door():   # old green boards from very near, two cross rails
    L = Layer(); g = streaks(L.m.shape, 61, 8, 44, 0, .4); n = blobs(L.m.shape, 62, 40, 3); L.put(L.m == 0, 'roof', np.clip(.33 + .07 * g + .05 * n, 0, 1))
    for i, x in enumerate((-40, *GAPS, 520)):
        L.add((L.xx >= x + 2) & (L.xx < x + 5), .13); L.add((L.xx >= x - 5) & (L.xx < x), -.10)
        L.add((L.xx >= x) & (L.xx < (*GAPS, 520, 600)[i]), (-.03, .03, 0, .02, -.04, .02, 0, 0)[i])
    r = np.random.default_rng(7)
    for _ in range(16):   # paint flaked off to the grey wood
        x, y = r.integers(0, W), r.integers(-10, H); k = (np.hypot((L.xx - x) / 5, (L.yy - y) / 22) + .5 * n) < .8; L.put(k, 'wood2', np.clip(.44 + .08 * g, 0, 1)); L.add(k & ~sh(k, 1, 1), -.16)
    for y in (4, 176):
        k = L.rect(-PAD, y, W + 2 * PAD, 26); L.put(sh(k, 0, 5) & ~k, 'void', S(3)); L.put(k, 'roof', np.clip(.40 + .07 * streaks(L.m.shape, 63 + y, 10, 50) + .04 * n, 0, 1)); L.rim(k, 0, -1, .18, -.24)
        for x in GAPS:
            for d in (-20, 24): q = L.ell(x + d, y + 13, 2.6, 2.6); L.put(sh(q, 1, 1), 'void', S(1)); L.put(q, 'metal', S(4)); L.put(L.rect(x + d - 1, y + 11, 2, 1), 'metal', S(6))
    return L
RAIL = lambda: ((YY >= 4) & (YY < 30)) | ((YY >= 176) & (YY < 202))
def _cracks():   # where they are, their soft light on the boards, and a phase for each
    i = np.abs(XX[..., None] - np.array(GAPS)).argmin(-1); g = np.array(GAPS)[i]; k = (XX >= g) & (XX < g + 1 + (i % 3 == 1)) & ~RAIL(); return k, (np.clip(1 - np.abs(XX - g) / 9, 0, 1) * ~k * ~RAIL()).astype(np.float32), (YY / 37 + i).astype(np.float32)
def door(t, lean):   # lean 0..1 = an ear is laid against the other side: the light in the cracks goes out from the middle, the boards come one pixel towards us
    b = np.hypot((XX - 362) / 120, (YY - 84) / 104); bow = lean * np.clip(1.25 - b, 0, 1); li = .50 + .34 * np.clip(1 - np.hypot((XX - 250) / 330, (YY - 120) / 190), 0, 1)
    A = compose([(lay(_door), 0, 0, li + .10 * bow * np.where(XX < 366, 1, -1.2))]); img = np.where((bow > .55)[..., None], compose([(lay(_door), -1, 0, li + .10 * bow * np.where(XX < 366, 1, -1.2))]), A)
    dark = np.clip((1.2 - b) * 2.4, 0, 1) * lean
    k, h, ph = lay(_cracks); v = (1 - dark) * (.78 + .12 * np.sin(t * .7 + ph)); q = np.floor(h * (1 - dark) * 3 + BAYER * .9) / 3; img = np.minimum(img + np.array((26, 52, 60), np.float32) * q[..., None], 255); img[k] = np.array((4, 8, 16)) + np.array((112, 168, 178)) * v[k][:, None]; return img.astype(np.uint8)
def mv(L, dx, dy): return L if not (dx or dy) else merge((L, round(dx), round(dy)))   # any distance (compose() and over_() only slide by PAD)
def big(lid, dx=0, dy=0, brow='sad', nod=0, arm=None, hug=None, ear=1, fy=-84, x=109, li=.9, br=0):
    """Wren from near, from his locked parts. arm = (dx, dy) of the hand with the receiver, None = not there; hug = how many px both arms are still below their place against his chest, None = not there"""
    g = lambda n, *a: (lay(aa._part, n, a, x, fy), 0, nod, li); P = [(lay(aa._part, 'f_back', (), x, fy), 0, br, li), g('f_head'), g('f_eyes', lid, int(dx), int(dy), 1.), g('f_brows', brow), g('f_talk', 'press' if hug is not None else 'calm'), g('f_hat'), (lay(aa._part, 'f_body', (), x, fy), 0, br, li)]
    if ear == 2: P.append(g('headset'))
    if arm: P.append((mv(lay(aa._part, 'phone_arm', (), x, fy), *arm), 0, 0, li))
    if hug is not None: P.append((mv(lay(aa._part, '_hug', (), x, fy), 0, hug), 0, br, li))
    return P
def smothering(t, a, b, lids, **k):   # a = he starts, b = it's under his arms: first the hand sinks from the ear, then both arms close over it
    u = np.clip((t - a) / (b - a), 0, 1); m = .52
    if u < m: v = float(ease(u / m)); return big(arm=(30 * v, 58 * v ** 1.3), nod=round(2 * v), **lids, **k)
    v = float(ease((u - m) / (1 - m))); return big(hug=34 * (1 - v), nod=round(2 + 6 * v), **lids, **k)
def c5_hush(t, T, c):
    a, b = c.on(111), c.off(111); lean = ramp(t, b + 1.1, T - 1.1); s = b + .62   # s = his eyes close
    lid = 'wide' if t < a + .16 or a + .55 < t < s - .3 else 'calm' if t < s - .1 else 'half' if t < s else 'shut'; look = (0, 0) if t < a + .16 else (-6, 4) if t < b else (0, 0)
    img = xn.over_(door(t, lean), smothering(t, a + .42, b + .38, dict(lid=lid, dx=look[0], dy=look[1], brow='sad'), li=.72, br=round(.5 + .5 * np.sin(t * 2.6)) if t > s else 0)); img = xn.night(img, .28); u = t - (T - 1.9)   # his shoulders go on breathing, small and quick
    return one(img, 392 + 2 * np.sin(u * 2), 31 + 52 * u, .9 if u > 0 else 0)

# ================================================================ his view: exch_now.low(), and she goes through it
GY = xn.LOW['walk']; STEP = 20.8   # px of floor for 1 of k, see hem_shoes
def shadow(x, y, w, h=5): return _shadow(round(x), round(y), round(w), round(h))
@lru_cache(64)
def _shadow(x, y, w, h):
    L = Layer(); q = np.hypot((L.xx - x) / w, (L.yy - y) / h); L.put((q < 1) & ((L.xx + L.yy).astype(int) % 2 == 0) | (q < .62), 'void', S(2)); return L
def walker(k, x0): x = round(x0 + STEP * k); return x, mv(lay(op.hem_shoes, k % 8), x - 240, GY - 200)   # k in eighths, x goes on only with k: the standing foot stays on its board
def trail(k, x0, k0):   # wet prints of every foot that has come down between k0 and k
    m = np.zeros((H, W), bool)
    for j in range(-6, 14):   # her bare foot lands at whole cycles, the shoe half way between
        if k0 <= 4 * j + .5 <= k: m |= xn.foot(round(x0 + 4 * j * STEP + 50 + 17), GY - 2 - 6 * (j % 2), 'shoe' if j % 2 else 'bare', .88)
    return m
KF, X0, XE = 18.6, -44, 372   # c6_feet: her way in eighths of k, where it starts; c6_bend: where she stops
def c6_feet(t, T, c):   # a hem from the left, one wet shoe, one bare foot. She has all the time in the world
    k = int(8 * KF * t / T) / 8; x, L = walker(k, X0); img = xn.low(t, lamps=1, wet=trail(k, X0, -99), parts=[(shadow(x, GY - 1, 66, 6), 0, 0, 1), (L, 0, 0, .68)])
    for j in (1, 2, 3, 4):   # each time her weight comes down, a little dust falls from the desk
        u = t - (4 * j + .6) / KF * T
        if 0 < u < 2: [one(img, 60 + 78 * j + 11 * i, 43 + (22 + 7 * i) * u + 26 * u * u, .7 * (1 - u / 2)) for i in range(3)]
    return img

# ---- c6_voice
def _hole():   # the back of the kneehole, close behind his head, the desk over it
    L = Layer(); g = streaks(L.m.shape, 91, 10, 46, 0); n = blobs(L.m.shape, 92, 40, 3); L.put(L.m == 0, 'wood2', np.clip(.30 + .05 * g + .04 * n, 0, 1))
    for x in range(-10, 500, 58): L.put(L.rect(x, -PAD, 2, 330), 'void', S(2)); L.add(L.rect(x + 2, -PAD, 1, 330), .12)
    k = L.yy < 20; L.put(k, 'near', np.clip(.26 + .06 * streaks(L.m.shape, 93, 10, 50), 0, 1)); L.put(L.rect(-PAD, 18, 540, 3), 'void', S(1))
    for P, w, i in (([(70, -20), (64, 60), (84, 130), (60, 290)], 5, 1), ([(404, -20), (416, 70), (398, 150), (420, 290)], 6, 2), ([(430, -20), (440, 90), (436, 290)], 4, 3)): xn.cable(L, P, w, 90 + i)
    return L
def passing(x):   # the light that comes in to him over the floor, and her shadow in it (x = its middle)
    v = np.clip((YY + 30) / 230, 0, 1) * np.clip(1.25 - np.abs(XX - 240) / 330, 0, 1); return v * (1 - .78 * np.clip(1.5 - np.abs(XX - x - (YY - 135) * .12) / 46, 0, 1))
def c6_voice(t, T, c):
    a, b = c.on(112), c.off(112); f = passing(292 - 128 * float(min(1, t / (a + .3)))); s = a + .14   # her shadow slides over him, and stops when it hears
    lid = 'half' if .30 < t < .36 or .44 < t < .50 else 'shut' if .36 <= t <= .44 else 'calm' if t < s else 'wide'; dx, dy = (round(3 - 8 * min(1, t / a)), 1) if t < s else (-6, 5) if t < a + .60 else (-7, 0)
    P = smothering(t, a + .40, min(b + .12, T - .35), dict(lid=lid, dx=dx, dy=dy, brow='sad'), ear=2, fy=-78, li=.50 + .44 * f); img = xn.warm(compose([(lay(_hole), 0, 0, .34 + .42 * f)] + P), .40 * f)
    u = t + .1; return one(img, 336 + 2 * np.sin(2.4 * u), 24 + 66 * u, .9, (250, 214, 160))

# ---- c6_bend
@lru_cache(90)
def gown(sink, turn):   # her hem from the front; sink px lower than when she stands, and the wider the lower: near the floor it lies down in folds. turn 0 / 1: which foot has come round to him already
    L = Layer(); y1 = 156 + sink; s = sink / 48; lies = max(0, sink - 30) / 18
    if turn: op.foot_front(L, 259, 206, 74, True, 0, -1); op.foot_front(L, 221, 206, 74, False, 0, 1)
    else: op.foot_front(L, 262, 202, 72, True, 0, -1); op.foot_side(L, 210, GY, 62, 0, False)
    for x, m, n in ((221 if turn else 205, op.SK, 3), (259, 'coat', 4)): k = L.rect(x - 7, 120, 14, 66) & (L.m == 0); L.put(k, m, S(n)); tone(L, k & (L.xx > x + 3), n - 1)
    ys = np.linspace(-40, y1, 50); u = np.linspace(0, 1, 50); w = 44 + 6 * s + (20 + 30 * s) * u + 40 * lies * np.clip((u - .72) / .28, 0, 1) ** 2; o = Layer(); op._skirt(o, ys, 240 - w, 240 + w, .1, 2.5 + 3 * lies); k = (o.m == MATS[op.ed.DRESS[0]])
    if lies: q = k & (o.yy > y1 - 7 * lies) & (np.sin(o.xx * .21) + .5 * np.sin(o.xx * .53) > 0); step(o, q, 1); step(o, sh(q, 0, 1) & ~q & k, -1)
    return merge(L, o)
@lru_cache(90)
def tips(d):   # the ends of the black cables that hang from her head, d px below the desk's edge. Never more
    L = Layer()
    for i in range(8): x = 240 + (-58, -46, -33, -20, 12, 25, 40, 55)[i]; q = 40 + d * (.60 + .40 * np.sin(i * 2.3 + 1) ** 2); op.cable(L, [(x * .9 + 24, -30), (x, 0), (x + 3 * np.sin(i), (q + 10) / 2), (x + 6 * np.sin(i * 1.7), q)], 4 if i % 2 else 3, 2 + i % 2)
    return L
def c6_bend(t, T, c):   # she stops. She turns, exactly. She bends down, and a hand is laid on the floor
    st, click = .09 * T, .72 * T; bend_ = ramp(t, .30 * T, .62 * T) * (1 - .8 * ramp(t, click + .45, T + .3)); x = XE; sink = round(46 * bend_); hang = round(58 * ramp(t, .40 * T, .68 * T) * (1 - ramp(t, click + .3, T - .1)))
    k1 = 20.; x0 = X0; k = k1 - max(0, int(8 * (st - t) * KF / 6.6) / 8)
    if t < .19 * T: x, G = walker(k, x0)
    else: G = mv(gown(sink + round(3 * np.sin(np.pi * np.clip((t / T - .19) / .10, 0, 1))), int(t > .25 * T)), x - 240, 0)   # the hem dips a little while she steps round
    P = [(shadow(x, GY - 1, 66 + 46 * bend_, 6 + 3 * bend_), 0, 0, 1), (G, 0, 0, .68)]
    if hang > 2: P.append((mv(tips(hang), x - 240 + round(2 * np.sin(t * 1.5)), 0), 0, 0, .95))
    d1, d2 = .36 * T, .57 * T; up_ = ramp(t, click + .30, T + .15); y = -118 * (1 - float(ease((t - d1) / (d2 - d1)) if t < d2 else 1)) - 124 * up_; q = 0 if t < d2 - .05 or up_ > .10 else 1 if t < d2 + .16 or up_ > .03 else 2 if t < d2 + .36 or up_ > 0 else 3   # down; tips, fingers, palm. Then the same way back
    if t > d1 and y > -180: P += [(shadow(250 - 12 * q, GY + 17, 44 + 14 * q + y * .8, 3), 0, 0, 1)] * (y > -40) + [(mv(op.hand_floor(q), HX, GY - 200 + 14 + y), 0, 0, .74)]
    return xn.low(t, lamps=1 + .35 * np.exp(-max(0, t - click) * .9) * (t > click), wet=trail(k1, x0, -99), parts=P)
HX = 26   # the hand comes down beside her, nearer to him

# ================================================================ from the room, at the floor, into the kneehole where he sits
KX0, KX1, TOP, FB = 146, 292, 92, 188   # the opening, the desk's lower edge, and where the desk stands on the floor
def _planks(L, k, vp, seed, w=5.2, base=.40, mat='wood2'):   # floor boards running away from us
    d = np.maximum(1, L.yy - vp[1]); u = (L.xx - vp[0]) / d * w; p = np.floor(u).astype(int); g = streaks(L.m.shape, seed, 6, 26); n = blobs(L.m.shape, seed + 1, 26, 3); z = 34 / d + ((p * 5) % 7) * .37
    L.put(k, mat, np.clip(base + .030 * ((p * 7919) % 5 - 2) + .035 * g + .045 * n, 0, 1)); L.add(k & (u - p < w * 1.2 / d), -.20); L.add(k & (u - p >= w * 1.2 / d) & (u - p < w * 2.6 / d), .07)
    L.add(k & (np.abs((z % 1) - .5) < .012 + .05 / d), -.16); return L   # where two boards meet end to end
def _in():
    L = Layer(); g = streaks(L.m.shape, 81, 6, 26); gv = streaks(L.m.shape, 82, 6, 30, 0); n = blobs(L.m.shape, 83, 30, 3); b = lay(xn._wall_near); q = sh(b.m, 0, -14); L.m[:] = q; L.s[:] = sh(b.s, 0, -14)
    k = L.yy >= TOP - 14; L.put(k, 'wood2', np.clip(.29 + .05 * gv + .04 * n, 0, 1))
    for x0, x1 in ((-70, 26), (38, KX0 - 20), (KX1 + 20, 400), (412, 520)): q = L.rect(x0, TOP + 14, x1 - x0, 68); step(L, q, -.7); L.rim(q, 1, 1, .15, -.09); q = L.rect((x0 + x1) // 2 - 9, TOP + 24, 18, 3); L.put(q, 'metal', S(4)); L.put(sh(q, 0, 2) & ~q, 'void', S(1))
    i0, i1, d0, d1 = KX0 + 20, KX1 - 20, TOP + 10, FB - 14; L.put(L.rect(KX0, TOP, KX1 - KX0, FB - TOP), 'void', S(3)); L.put(L.rect(i0, d0, i1 - i0, d1 - d0), 'near', np.clip(.22 + .05 * gv + .03 * n, 0, 1))   # its back wall in the dark
    for x in range(i0, i1, 19): L.put(L.rect(x, d0, 1, d1 - d0), 'void', S(2))
    L.put(L.poly([(KX0, TOP), (KX1, TOP), (i1, d0), (i0, d0)]), 'near', S(1))
    for a, e, v in ((KX0, i0, 2), (KX1, i1, 3)): q = L.poly([(a, TOP), (e, d0), (e, d1), (a, FB)]); L.put(q, 'wood2', np.clip(S(v) + .04 * gv, 0, 1))
    q = L.poly([(i0, d1), (i1, d1), (KX1, FB), (KX0, FB)]); L.put(q, 'wood2', np.clip(.32 + .05 * g, 0, 1))
    for x in range(KX0 - 40, KX1 + 60, 17): L.add(q & L.line([(x, FB), (219 + (x - 219) * .74, d1)], 1), -.14)
    for i, (P, w) in enumerate((([(160, TOP - 4), (163, 112), (176, 116), (180, TOP - 4)], 3), ([(262, TOP - 4), (258, 120), (268, 140), (264, 164), (276, 180)], 3))): xn.cable(L, P, w, 60 + i)
    for x in (KX0 - 8, KX1): k = L.rect(x, TOP, 8, FB - TOP); L.put(k, 'wood2', S(3)); L.rim(k, 1 if x < 200 else -1, 0, .16, -.2)
    k = L.rect(-PAD, TOP - 14, 560, 14); L.put(k, 'wood2', np.clip(.45 + .06 * g, 0, 1)); L.rim(k, 0, -1, .2, -.24); L.put(L.rect(-PAD, TOP, 560, 3), 'void', S(1)); L.put(L.rect(-PAD, TOP - 15, 560, 1), 'white', S(4))
    for x in range(-14, 500, 18): L.put(L.rect(x, TOP - 24, 3, 9), 'near', S(1)); L.put(L.rect(x, TOP - 28, 3, 5), 'metal', S(4)); L.put(L.rect(x + 1, TOP - 28, 1, 5), 'metal', S(6))   # plugs in their row
    f = L.yy >= FB; _planks(L, f, (219, 118), 84, 4.4, .41); L.put(L.rect(-PAD, FB - 3, KX0 + PAD, 4) | L.rect(KX1, FB - 3, 220, 4), 'void', S(1))
    for x, y, a, e in ((60, 202, 60, 4), (390, 214, 90, 7), (200, 250, 150, 9)): q = f & (np.hypot((L.xx - x) / a, (L.yy - y) / e) + .5 * n < .8); L.put(q & ((L.xx + L.yy).astype(int) % 2 == 0), 'white', S(2))
    return L
def _glow(): b = lay(xn._beads_near); L = Layer(); L.m[:] = sh(b.m, 0, -14); L.s[:] = sh(b.s, 0, -14); L.e[:] = sh(b.e, 0, -14); L.m[L.yy >= TOP - 30] = 0; return L
def inn(t, amber=1., parts=(), front_=(), light=0., shade=None, wet=None):   # light 0..1 = the strip the open door throws over the floor from the left, shade = how far her shadow has come in on it (0..1)
    a = amber * aa.flick(t); fl = np.clip(1.25 - np.hypot((XX - 236) / 330, (YY - 232) / 50), 0, 1) * (YY >= FB) * a; top = np.clip(1 - (YY - TOP + 14) / 24, 0, 1) * a; s = np.zeros((H, W), np.float32)
    if light:
        d = YY - FB; e = (d > 5 + XX * .012) & (d < 22 + XX * .05); s = e * np.clip(1.2 - XX / 430, 0, 1) * light
        if shade: X_ = -30 + 330 * shade; m = d - 12 - XX * .027; s = np.where((XX < X_) & (np.abs(m) < 3.2 + XX * .006) | (np.hypot((XX - X_ + 8) / 22, m / (5 + XX * .008)) < 1), 0, s)   # a long thin body, a round head
    img = compose([(lay(_in), 0, 0, .62 + .16 * top + .34 * fl + .5 * s), (lay(_glow), 0, 0, min(1.1, .92 * a))]); img = xn.wet_(img, wet, t) if wet is not None else img; img = xn.over_(img, list(parts)) if parts else img
    img = xn.warm(img, np.clip(.75 * fl + .55 * top * (YY < TOP) + .16 * a * (YY >= TOP) * (YY < FB) * (np.abs(XX - 219) < 73), 0, 1)); q = np.floor(s * 4 + BAYER * .9) / 4; f = img.astype(np.float32); f += (np.array((120, 172, 190)) - f * .4) * (.26 * q)[..., None]
    img = xn.motes(f.clip(0, 255).astype(np.uint8), t, .1 + .5 * fl + .5 * s, 40, 23, (214, 190, 150)); return xn.over_(img, list(front_)) if front_ else img
def small(name, *a):   # a small pose of his with the headset on it: a steel band over the hat, the ear piece on the free ear
    L = getattr(wren, name)(*a); L = L.copy(); k = np.argwhere((L.m == MATS['jean']) | (L.m == MATS['sky'])); y0 = int(k[:, 0].min()); r = k[k[:, 0] < y0 + 3]; x, y = round(float(r[:, 1].mean())) - PAD, y0 - PAD
    q = L.line(crv([(x + 11, y + 26), (x + 13, y + 14), (x + 9, y + 3), (x, y - 1), (x - 8, y + 3)], False), 1); L.put(q, 'metal', S(6)); L.put(sh(q, 1, 0) & ~q & (L.m == 0), 'void', S(1)); q = L.ell(x + 11, y + 27, 3, 4); part(L, q, 'metal', 2); L.put(L.ell(x + 11, y + 27, 1, 1.6), 'wood', S(6)); return L
def him(x, y, name, *a): return lift(lay(small, name, *a), x - 118, y - 363)   # middle x, soles y
def cord(img, x, y, t=0): return xn.line_(img, [(x, y), (x - 4, y + 12), (x - 22, FB + 5), (x - 90, FB + 14), (-10, FB + 10)], (3, 5, 10), (62, 82, 96))
DIVE = (.12, .235, .33, .64, .67, .82)   # c6_dive, parts of T: he runs, is down on one knee, on his stomach, quite in the dark, turned round, seen again
def _down(x, y, q): return lift(wren.tilt(small('phone_crawl', 0), (0, 6, 13, 21)[q], 48, 363), x - 118, y - 363)   # half way down from his knee to his stomach: q = 3, 2, 1
def c6_dive(t, T, c):   # he sees the fingers on the door and is gone: two steps, down on one knee, on his stomach, in under the desk. In the dark in there he turns round
    a, b, d, e, f, g = (T * q for q in DIVE); X, Y = 219, FB - 3; light = ramp(t, 0, .8 * T); sh_ = max(0., 1.05 * ramp(t, .42 * T, 1.12 * T)); li = .92; w = 30
    if t < a: x, y = 88, 204; p = him(x, y, 'phone_stand', 'look'); cx, cy = x - 6, y - 76
    elif t < b: k = min(4, int((t - a) / (b - a) * 5)); x, y = 92 + 10 * k, 204; p = him(x, y, 'phone_run', k); cx, cy = x + 3, y - 76
    elif t < d: x, y = round(137 + 12 * float(ease((t - b) / (d - b)))), 203; p = him(x, y, 'phone_crouch', 'look'); cx, cy = x + 3, y - 48
    elif t < e:
        u = (t - d) / (e - d); s = 72 * (.75 * u + .25 * u * u); x, y = round(149 + s), round(202 - (202 - Y) * float(ease(u))); q = max(0, 3 - int((t - d) * 15)); w = 58; cx, cy = x + 19, y - 13 - (0, 8, 18, 28)[q]
        p = lay(_down, x, y, q) if q else him(x, y, 'phone_crawl', int(s / 7) % 4); li = .92 * (1 - float(ease((u - .62) / .38)))
    else: x, y = X, Y; p = him(X, Y, 'phone_hide', 'left' if not g < t < g + .25 else 'look', int(t * 2.6) % 2) if t > f else him(221, Y, 'phone_crawl', 2); cx, cy = (X - 7, Y - 35) if t > f else (240, Y - 13); li = .80 * ramp(t, f, g)
    return cord(inn(t, 1, [(shadow(x, 204 if t < d else y + 1, w, 3), 0, 0, 1), (p, 0, 0, li)], light=light, shade=sh_), cx, cy)
@lru_cache(None)
def beside():   # she stands next to him, seen from the room: near, her hem over one bare foot and one shoe
    L = Layer(); g = 206
    for x, y, shoe, n in ((262, g - 7, True, 1), (228, g, False, 0)): an = op.foot_side(L, x, y, 72, 0, shoe, n); k = part(L, L.poly([(an[0] - 8, 110), (an[0] + 9, 110), (an[0] + 6, an[1] + 2), (an[0] - 6, an[1] + 2)]), 'coat' if shoe else op.SK, 4 if shoe else 3); tone(L, k & (L.xx > an[0] + 2), 5 if shoe else 4)
    ys = np.linspace(-40, 158, 50); u = np.linspace(0, 1, 50); return op._skirt(L, ys, 240 - 50 - 24 * u, 240 + 48 + 18 * u, .1, 2.5)
def _wide(t, T, face, e, breath, x, hand=()):   # he in the kneehole, she next to him; x = her middle
    X, Y = 219, FB - 3; img = inn(t, e, [(shadow(X, Y + 1, 26, 3), 0, 0, 1), (him(X, Y, 'phone_hide', face, breath), 0, 0, .98)]); img = cord(img, X - 7, Y - 35)
    m = np.hypot((XX - x - 16 - 26 * t / T) / (34 + 40 * t / T), (YY - 206 + 3 * t / T) / (3 + 3 * t / T)) + .12 * np.sin(XX * .3) < 1; img = xn.wet_(img, m, t)   # the water from her hem goes on running, towards him
    return xn.over_(img, [(shadow(x, 207, 82, 6), 0, 0, 1), (mv(beside(), x - 240, 0), 0, 0, .74), *hand])
def c6_under(t, T, c):   # she stands next to him. He takes the receiver from his ear and shuts it in with both arms. No sound: so her feet turn away
    k1 = c.word(113, 5) - .30; z = c.off(113) + .15; k2 = z + .60
    if t < k1: return _wide(t, T, 'left', 1, int(t * 1.6) % 2, 84)
    if t < k2:
        f = passing(164); lid = 'shut' if t > z + .1 else 'half' if t > z else 'wide'; img = xn.warm(compose([(lay(_hole), 0, 0, .34 + .42 * f)] + smothering(t, k1 + .12, z, dict(lid=lid, dx=-7, dy=1, brow='sad'), ear=2, fy=-78, li=.50 + .44 * f)), .40 * f)
        return one(img, 336 + 2 * np.sin(2.4 * t), 24 + 30 * (t - k1), .9, (250, 214, 160))
    u = (t - k2) / (T - k2); k = 20 + int(8 * 4 * float(ease((u - TURN[2]) / (.97 - TURN[2])))) / 8; x = XE   # his view again: toes to him, one foot turns, the other one follows, then one slow step
    if u < TURN[1]: G = mv(gown(round(3 * np.sin(np.pi * np.clip((u - TURN[0] + .04) / .16, 0, 1))), int(u < TURN[0])), x - 240, 0)
    else: x, G = walker(k, X0)
    return xn.low(t, lamps=1, wet=trail(k, X0, -99), parts=[(shadow(x, GY - 1, 66, 6), 0, 0, 1), (G, 0, 0, .68)])
TURN = (.22, .40, .56)   # c6_under, parts of its last picture: one foot turns, the other one follows, she goes
def c7_under(t, T, c):   # now, in the middle of the kind story: a long hand comes down next to him, feels the floor, and stops a finger from his shoe
    d2 = .46 * T; q = sum(t > d2 + a for a in (-.05, .26, .58)); y = -232 * (1 - float(ease((t - .04 * T) / (d2 - .04 * T)))); s = float(ease((t - d2 - .75) / .50)) + float(ease((t - d2 - 1.35) / .45)); x = round(-168 + 14 * s)   # tips, fingers, palm; then it feels its way nearer, twice
    P = [(shadow(238 + x + 14 * q, 205, max(9, 50 + 12 * q + y * .4), 3), 0, 0, 1)] * (y > -60) + [(mv(lay(_left, q), x, round(y) + 2), 0, 0, .92)]
    return _wide(t, T, 'left' if t > d2 + .22 else 'look', .74, int(t * 1.6) % 2 if t < d2 else 0, 40, P)   # from the touch on he doesn't move any more
def _left(q): return flip(op.hand_floor(q))   # her hand from the left, the fingers point right, to him
