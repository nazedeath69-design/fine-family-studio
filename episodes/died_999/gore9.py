# Blood and gore (director, night of 1 Jan 2027: "Add blood and gore"). Drawn like everything else: hard edges, four reds. Table driven, no shot had to be redrawn:
#   dress(S, EV, HURT): S = the shots of a section; EV = {shot: [(t, x, h, d, k, opt)]}: at second t blood bursts from the point (x, h) towards d (1 right, -1 left), k = how much (.4 a scratch, 1 a cut, 2 a killing blow); t < 0 = it is already on the ground
#   opt: 'kill' the picture turns to red and black for two frames, 'splash' (x, h are parts of the picture, 0 to 1) it hits the picture itself just before the bell, 'ink' what the thing at sunset has instead of blood, 'pool' it keeps running
#   HURT = {shot: {who: how badly, 0 to 1.5, or (second, how badly)}}: cuts, a bleeding brow, soaked clothes
import part1
from part1 import *
RED = ((54, 6, 20), (122, 10, 28), (190, 20, 36), (236, 66, 58)); INK9B = ((24, 6, 34), (74, 12, 62), (132, 20, 78), (255, 120, 60)); NOW = {}; done = set(); LOG = []   # LOG: what bled when, for the sound
ball = lambda p, x, y, r, col, a=1., ry=None: p.dot(x, y, r, col, a, ry if ry is not None else r)
def drop(p, x, y, vx, vy, r, C):   # a drop flies long and thin
    n = max(1., np.hypot(vx, vy)); u = v2(vx, vy) / n; w = v2(-u[1], u[0]); l = r + min(15., n * .05) ; a = v2(x, y); p.fill(p.path([a + u * r, a + w * r, a - u * l, a - w * r], 1), C[0]); p.fill(p.path([a + u * r * .5, a + w * r * .55, a - u * l * .6, a - w * r * .55], 1), C[2])
def blood(p, V, a, x, h, d, k, seed, C, pool=0):
    r = np.random.default_rng(seed); s = V.s; X0, Y0 = V.at((x, h), -7); G = lambda X, z: V.at((X, 0), z); n = int(16 + 26 * min(k, 2))
    if k >= 1 and a > .25 or pool:   # a puddle that still grows
        t = a if a > 0 and not pool else 9.; R = (13 * k) * (1 - np.exp(-1.5 * (t - .2))) * (1 if not pool else pool); X, Y = G(x + d * 16 * k, 3); E = lambda f, o: p.path([(X + f * R * s * (1 + .22 * np.sin(3 * z + seed) + .12 * np.sin(5 * z)) * np.cos(z), Y + o + f * .26 * R * s * (1 + .2 * np.sin(2 * z + seed)) * np.sin(z)) for z in np.linspace(0, 6.28, 26)[:-1]], 1); p.fill(E(1.06, .5), C[0]); p.fill(E(1., 0), C[1]); p.fill(E(.62, -.4), C[2], .7)
    for i, (e, f, g, z, o) in enumerate(r.uniform(0, 1, (n, 5))):
        A = np.radians(lerp(-22, 78, e) + (150 if i % 6 == 5 else 0)); v = (70 + 250 * f ** 1.6) * (.75 + .35 * min(k, 2)); vx, vy = d * v * np.cos(A), v * np.sin(A); zz = lerp(-16, 12, z); q = (.9 + 2.3 * g ** 2) * (.8 + .25 * k); tl = (vy + np.sqrt(vy * vy + 2 * 620 * max(1, h))) / 620
        if a < tl: a > .02 and drop(p, *(v2(X0, Y0) + v2(vx * a, -(vy * a - 310 * a * a)) * s), vx, -(vy - 620 * a), q * s, C)
        else: X, Y = G(x + vx * tl, zz); g2 = min(1, (a - tl) / .05); ball(p, X, Y, q * 2.3 * s * g2, C[0], 1, q * .74 * s); ball(p, X, Y, q * 1.9 * s * g2, C[1 + (i % 3 == 0)], 1, q * .52 * s)
    if 0 <= a < .26:   # the burst itself: a torn crown, fast out, thin at once
        e = 1 - (1 - a / .26) ** 3; w = (1 - a / .26) ** .7
        for c_, f in ((C[0], 1.), (C[1], .84), (C[2], .66), (C[3], .3)):
            for i, (b, l) in enumerate(r.uniform(0, 1, (6 + int(2 * k), 2)) if 0 else [(z, .55 + .45 * abs(np.sin(seed + 2.3 * j))) for j, z in enumerate(np.linspace(0, 1, 5 + int(2 * k)))]): A = np.radians(lerp(-30, 72, b)); u = v2(d * np.cos(A), -np.sin(A)); m = v2(-u[1], u[0]); L = (26 + 30 * k) * l * e * s; W = (3.2 + 2 * k) * w * s * f; o_ = v2(X0, Y0) + u * L * .45 * (1 - w); p.fill(p.path([o_ - u * 3 * s, o_ + m * W, o_ + u * L * (.35 + .1 * f) + m * W * .7, o_ + u * L * f + u * 4 * s * f, o_ + u * L * (.35 + .1 * f) - m * W * .6, o_ - m * W], 1), c_)
def splash(p, a, x, y, seed, C):   # thrown against the picture in three frames: one torn blot, long thin rays, a cloud of small drops, and it starts to run
    r = np.random.default_rng(seed); e = float(np.clip((a + .03) / .09, 0, 1)) ** .5; X0, Y0 = 480 * x, 270 * y; Z = np.linspace(0, 6.283, 61)[:-1]; n1 = r.uniform(0, 6.28, 5); rim = lambda z: 62 + 11 * np.sin(3 * z + n1[0]) + 9 * np.sin(7 * z + n1[1]) + 7 * np.sin(11 * z + n1[2]); L = r.uniform(0, 1, (34, 4)); S_2 = r.uniform(0, 1, (110, 3)); D_ = r.uniform(0, 1, (7, 2))
    for c_, f, o in ((C[0], 1., 3.2), (C[1], 1., 0), (C[2], .74, -2.)):
        p.fill(p.path([(X0 + (rim(z) * f * e + o) * np.cos(z), Y0 + (rim(z) * f * e + o) * .86 * np.sin(z)) for z in Z], 1), c_)
        for b, l, g, h in L:   # rays: wide at the blot, a round drop at the end
            A = 6.283 * b; u = v2(np.cos(A), .86 * np.sin(A)); m = v2(-u[1], u[0]); q0, q1 = 40 * e, (80 + 190 * l ** 1.5) * e * (.9 if f < 1 else 1); w = (2.2 + 5 * g) * f + .5 * o; o_ = v2(X0, Y0); p.fill(p.path([o_ + u * q0 + m * w * 1.6, o_ + u * (q0 + .45 * (q1 - q0)) + m * w * .4, o_ + u * q1 + m * w * .55, o_ + u * (q1 + w), o_ + u * q1 - m * w * .55, o_ + u * (q0 + .45 * (q1 - q0)) - m * w * .4, o_ + u * q0 - m * w * 1.6], 1), c_)
        for b, l, g in S_2: A = 6.283 * b; R = (70 + 250 * l) * e; w = (.8 + 4.2 * g ** 3) * f + .4 * o; w > .3 and p.dot(X0 + R * np.cos(A), Y0 + .86 * R * np.sin(A), w, c_)
        a > .06 and [p.stroke([(X0 + 90 * (b - .5), Y0 + 30), (X0 + 90 * (b - .5), Y0 + 50 + (a - .06) * (300 + 600 * g))], (3. + 2 * g) * f + o * .5, c_) for b, g in D_]
def brow(w_):   # in the frame of the head: a cut over the eye, a line of blood past it, a split lip, scratches
    def f(p, w, t):
        k = NOW.get(w_, 0.)
        if k <= 0: return
        p.stroke([(3.4, -8.4), (4.4, -8.)], .7, RED[1]) if k > .25 else None; p.stroke([(-2.6, -4.2), (-.4, -5.4)], .55, RED[2]); p.stroke([(-2., -5.8), (.2, -6.8)], .45, RED[1])
        if k > .45: p.stroke([(1.2, 5.6), (2.6, 3.4)], 1.1, RED[1]); p.stroke([(1.7, 4.8), (1., 1.6), (1.1, -2.2), (.2, -5.8), (.6, -9.)], 1.15, RED[1]); p.stroke([(1.7, 4.8), (1., 1.6), (1.1, -2.2), (.2, -5.8)], .6, RED[2])
        if k > .9: p.stroke([(5.2, 5.2), (5.6, 2.4), (6.6, .6)], .9, RED[1]); p.stroke([(4.2, -8.6), (3.8, -11.)], .9, RED[2]); p.dot(-3.4, 1.6, 1.5, RED[1], .8)
    return f
def soaked(w_):   # on the body: one long cut across the chest, dark wet cloth around it, and it runs down
    def f(p, nk, U, sd, hc, hu, hs, hip, w, t, k_):
        k = NOW.get(w_, 0.)
        if k <= 0: return
        g = lambda a, b: hip + sd * a + U * b; B = lambda a, b, r, e, c_: p.fill(p.path([g(a + r * np.cos(z) * (1 + .25 * np.sin(3 * z + a)), b + e * np.sin(z) * (1 + .2 * np.sin(2 * z))) for z in np.linspace(0, 6.28, 14)[:-1]], 1), c_, .92)
        if k > .5: B(1., 15, 4.4 + 2 * k, 3.2 + 2.4 * k, RED[1]); B(2., 9, 2.6 + k, 4. + 2 * k, RED[1]); B(1.6, 14, 2.6 + k, 2. + k, RED[2])
        p.stroke([g(-4.6, 19.5), g(0, 16), g(5.2, 11.5)], 1.9, RED[0]); p.stroke([g(-4.2, 19.2), g(0, 15.9), g(4.8, 11.8)], 1., RED[2]); k > .9 and [B(a, b, r, r * 1.6, RED[1]) for a, b, r in ((-3.6, 2, 2.2), (4.4, -3, 2.6), (-1, -8, 2.2))]
    return f
def wear(who):
    b = who if who in KIT else who.split('_')[0]
    if b not in done: done.add(b); o = KIT[b]; KIT[b] = dict(o, over=both(o.get('over'), soaked(b), on2(brow(b))))
    return b
def dress(S, EV, HURT=None):
    LOG.clear()   # a section imports others; only its own blood is heard
    HURT = HURT or {}; names = [s[0] for s in S]; assert not (bad := [k for k in {**EV, **HURT} if k not in names]), bad
    for i, s in enumerate(S):
        LOG.extend((s[0], e[0], e[4], e[5] if len(e) > 5 else '') for e in EV.get(s[0], ()) if e[0] >= 0)
        E, H = EV.get(s[0], ()), {wear(w): l for w, l in HURT.get(s[0], {}).items()}
        def f(c, u, q, T, f0=s[2], E=E, H=H, i=i):
            NOW.clear(); NOW.update({w: (l if not isinstance(l, tuple) else l[1] * (q >= l[0])) for w, l in H.items()}); K = [e for e in E if len(e) > 5 and 'kill' in e[5] and 0 <= q - e[0] < .085]; CAMV[0] = None
            if K: c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix([1.1, 2.2, .5, 0, -1.15, .1, .25, .05, 0, -.14, .1, .25, .08, 0, -.12, 0, 0, 0, 1, 0])))
            f0(c, u, q, T); K and c.restore(); NOW.clear(); V = CAMV[0]
            for j, e in enumerate(E):
                t, x, h, d, k = e[:5]; o = e[5] if len(e) > 5 else ''; a = q - t; C = INK9B if 'ink' in o else RED; x = x() if callable(x) else x
                if a < 0: continue
                with big(c) as p: splash(p, a, x, h, 7 * i + j, C) if 'splash' in o else blood(p, V, a, x, h, d, k, 31 * i + 7 * j + 3, C, 1. if 'pool' in o else 0) if V is not None and a < 30 else None
        f.__name__ = s[2].__name__ if hasattr(s[2], '__name__') else s[0]; S[i] = (s[0], s[1], f, *s[3:])
