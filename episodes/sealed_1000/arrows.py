# "Night, roofs, rain" of SCRIPT_3.md, 9:45: the archer fight. Arrows from everywhere and no archer. DAIN walks through them with a lantern and uses no strength at all, until the bow turns to RUNA's window. Six seals, then five.
# f(c, u, q, T) as everywhere. CUES_ = what can be heard, and when.   python3 arrows.py = self-check
from part2_anime import *
for i_, l_ in enumerate(LINE): i_ >= len(DUR) and (DUR.append(.35 + len(l_['say']) / 15), WORD.append(DUR[-1] / 2))   # until the voice is there: about as long as it will be
from seasons import *
from luck import sq
import seasons, rubble; unit, COLD_ = AN.unit, rubble.COLD_
rain = lambda c, V, T, back=0: [seasons.rain(c, V, T + 7.37 * i) for i in (0, 1)]   # twice as heavy as in summer
M.update({k: tuple(hx(z) for z in v.split()) for k, v in dict(tile='0a1228 1c3452 34587c 86b4d8', tile2='0a1026 182c4a 2a4a6c 6c98c4', kasa='3a2430 9c7448 d8b070 fae4a8', plas='1c2036 5c6888 98a6c4 d4e0f2', beam='100c1c 34222c 5c3a38 98685c').items()})
AN.MOOD.update(scared=(1.18, .85, 1.3, 'line', 'sweat'), hate=(.62, -1.25, 1.1, 'line'))
NITE = (((170, 200, 255), .12), ((40, 60, 130), .16), ((8, 14, 50), .34)); WET = (150, 190, 255); __import__("places").RIM[NITE] = (150, 182, 236)
mix_ = lambda a, b, k: tuple(int(x + (y - x) * k) for x, y in zip(a, b)); hexs = lambda c_: '%02x%02x%02x' % c_
flash = lambda q, *t: max([0.] + [np.exp(-(q - a) * 7) * (.6 + .4 * np.cos((q - a) * 60)) for a in t if q >= a])   # lightning, with its flicker
def talk_(i, T):
    try: return lev(i, T) > .12
    except OSError: return 0 <= T - AT.get(i, 1e9) < d_(i) - .35 and int(T * 8) % 2
# ---- the place: a sky, the town below in the rain, and the ridge people walk on (its top is y = 0)
R2 = R_(3).uniform(0, 1, (90, 4))
def roof_(p, w, h, y, col, li=0., T=0., i=0):   # one house of the town: wall, windows, a roof with turned-up corners
    p.fill(p.path([(-w * .8, y - h * 1.6), (-w * .8, y), (w * .8, y), (w * .8, y - h * 1.6)], 0), mix_(col[0], (8, 10, 30), .4))
    for k in (-.5, -.05, .4): (i * 7 + int(k * 20)) % 3 == 0 and (p.fill(p.path([(w * k, y - h * .95), (w * k, y - h * .4), (w * k + w * .22, y - h * .4), (w * k + w * .22, y - h * .95)], 0), (255, 176, 84), .9), p.glow(w * (k + .11), y - h * .6, w * .7, (255, 140, 60), .3))
    q = p.path([(-w * 1.14, y + h * .10), (-w * .9, y + h * .16), (-w * .5, y + h * .86), (-w * .46, y + h), (w * .46, y + h), (w * .5, y + h * .86), (w * .9, y + h * .16), (w * 1.14, y + h * .10), (w * .9, y - h * .10), (-w * .9, y - h * .10)], 0); p.part(q, col, h * .10, h * .05, .8); p.clip(q); [p.stroke([(w * k * .52, y + h), (w * k, y - h * .1)], h * .035, col[0], .7, 0) for k in np.linspace(-.95, .95, 11)]; p.c.restore()
def sky_(c, V, T, f=0.):
    with big(c) as p:
        hz = V.at((0, 0), 1e6)[1]; F_ = lambda a: hexs(mix_(hx(a), (190, 205, 255), .55 * f)); grad(c, (-60, -60, 540, hz + 30), [F_(a) for a in ('0c1434', '1a2a58', '34508a', '5a7cb0')], [0, .4, .8, 1]); grad(c, (-60, hz + 29, 540, 340), [F_('2c4470'), F_('0c1636')])
        for a, b, k, g in R2[:16]:   # clouds, flat and torn
            X = (a * 700 - V.cx * .05 * V.s + 6 * T) % 700 - 110; Y = hz - 34 - 120 * b; w = 50 + 60 * k; q = p.path([(X - w, Y + 3), (X - w * .5, Y - 4), (X - w * .1, Y - 8 - 5 * g), (X + w * .4, Y - 4), (X + w, Y + 2), (X + w * .4, Y + 5), (X - w * .3, Y + 4)], 1); p.fill(q, mix_((22, 34, 76), (120, 140, 210), f), .8)
        for w, h, par, col in ((90, 46, .05, (38, 58, 104)), (64, 30, .10, (28, 44, 86))): p.fill(p.path([(-60, hz + 12)] + [(x, hz + 8 - h * (.35 + .65 * abs(np.sin((x + V.cx * par * V.s) / w)) * (.7 + .3 * np.sin(x / 31.)))) for x in range(-60, 541, 12)] + [(540, hz + 12)], 0), mix_(col, (130, 150, 220), .7 * f))
def town(c, V, T, f=0., ys=0., tower=-260):   # rows of roofs, the far ones in the haze of the rain; a tower of the temple
    HZC = mix_((58, 84, 132), (170, 190, 240), .6 * f)
    for r, (z, st, y0, m) in enumerate(((1100, 190, -30, .72), (640, 150, -44, .5), (330, 124, -58, .26))):
        cols = tuple(mix_(a, HZC, m) for a in M['tile2']); k_ = V.s * kz(z)
        if r == 1 and tower is not None:
            with world(c, V, tower, 760) as p:
                for i in range(4): p.fill(p.path([(-34 + 5 * i, 44 * i - 60), (-34 + 5 * i, 44 * i - 10), (34 - 5 * i, 44 * i - 10), (34 - 5 * i, 44 * i - 60)], 0), mix_(cols[0], (90, 30, 44), .3)); i in (1, 2) and p.fill(p.path([(-8, 44 * i - 40), (-8, 44 * i - 18), (8, 44 * i - 18), (8, 44 * i - 40)], 0), (255, 170, 80), .9); w = 66 - 9 * i; p.part(p.path([(-w - 6, 44 * i - 4), (-w * .5, 44 * i + 10), (-w * .4, 44 * i + 20), (w * .4, 44 * i + 20), (w * .5, 44 * i + 10), (w + 6, 44 * i - 4), (w * .8, 44 * i - 14), (-w * .8, 44 * i - 14)], 0), cols, 3, 1, .8)
                p.stroke([(0, 150), (0, 196)], 3, cols[0])
        n0 = int((V.cx - 270 / k_) // st) - 1; n1 = int((V.cx + 270 / k_) // st) + 2
        for i in sorted(range(n0, n1), key=lambda i: i % 2):
            a, b, g, e = R2[(i * 7 + r * 31) % 90]
            with world(c, V, i * st + 40 * (a - .5), z + 60 * (i % 2 == 0)) as p: roof_(p, st * (.42 + .16 * b), 34 + 20 * g, y0 - 26 * e + ys, cols, 0, T, i)
TL = 9.
def ridge(c, V, T, x0=-3000, x1=3000, y=0., z=0., h=170, end=1):   # wet tiles, the row on top that people walk on, water running down
    a, b = max(x0, V.cx - 270 / V.s / kz(z)), min(x1, V.cx + 270 / V.s / kz(z)); Y = V.at((0, y), z)[1]; s = V.s * kz(z)
    if b <= a: return
    with lit(c, NITE, Y, Y + 120 * s), world(c, V, 0, z) as p:
        q = p.path([(a, y - 5), (b, y - 5), (b, y - h), (a, y - h)], 0); p.fill(q, M['tile'][1]); p.clip(q); X = np.arange(np.floor(a / TL) * TL, b + TL, TL)
        for x in X: p.stroke([(x, y - 5), (x, y - h)], 4.6, M['tile'][2], 1, 0); p.stroke([(x + 3., y - 5), (x + 3., y - h)], 1.8, M['tile'][0], .9, 0); p.stroke([(x - 1.2, y - 5), (x - 1.2, y - h)], .7, M['tile'][3], .6, 0)
        for r in range(1, int(h / 13)): [p.stroke([(x - 2.4, y - 5 - 13 * r), (x, y - 6.6 - 13 * r), (x + 2.4, y - 5 - 13 * r)], .9, M['tile'][0], .8, 0) for x in X]
        for i, (k, g, e, f_) in enumerate(R2[:60]): x = a + ((k * 997) % 1) * (b - a); x = np.round(x / TL) * TL - 1.2 if s > .1 else x; t = (T * (.5 + .5 * g) + e) % 1; p.stroke([(x, y - 8 - 90 * t), (x, y - 12 - 97 * t)], .9, (214, 234, 255), .8 * (1 - t), 0)
        p.c.restore(); p.part(p.path([(a - 9, y - 7), (b + 9, y - 7), (b + 9, y - 2), (a - 9, y - 2)], 0), 'tile', 2, .8, .8); [(p.dot(x, y - 7.6, 2.8, M['tile'][0]), p.dot(x, y - 7.6, 2.1, M['tile'][3]), p.dot(x, y - 7.6, 1.2, M['tile'][1])) for x in X]
        p.part(p.tube([(a - 9, y - 1.6), (b + 9, y - 1.6)], (1.7, 1.7)), 'tile', 1.2, .7, .9); [p.stroke([(x, y - 3.2), (x + .5, y)], .5, M['tile'][0], .9, 0) for x in X[::2]]
        for w_, sg in ((x0, -1), (x1, 1)):   # the ridge ends in a curl
            if a - 1 < w_ < b + 1 and end: (p.part(p.path([(w_ + a_ * sg, y + b_) for a_, b_ in ((-9, 0), (-2, 1), (4, 4), (9, 10), (12, 19), (13.4, 10), (11, 0), (7, -7), (-4, -9))], 0), 'tile', 2, .9), p.part(p.path([(w_ - 3 * sg, y - 13), (w_ - 3 * sg, y - 2), (w_ + 8 * sg, y - 2), (w_ + 8 * sg, y - 13)], 0), 'tile', 1.6, .7), p.dot(w_ + 2.5 * sg, y - 7.6, 2.6, M['tile'][0]), p.dot(w_ + 2.5 * sg, y - 7.6, 1.7, M['tile'][3]))
        for a_, g, e, f_ in R2[:40]: t = (T * 2.3 + e) % 1; x = a + ((a_ + .37 * int(T * 2.3 + e)) % 1) * (b - a); t < .5 and [p.stroke([(x + sg * 5 * t, y + 9 * t - 14 * t * t), (x + sg * (5 * t + .8), y + 1 + 9 * t - 14 * t * t)], .4, (214, 234, 255), .8 * (1 - 2 * t), 0) for sg in (-1, 1)]   # drops that jump up
def roofs(c, V, T, f=0., **k): sky_(c, V, T, f); town(c, V, T, f, **{a: k.pop(a) for a in ('ys', 'tower') if a in k}); rain(c, V, T + 5); ridge(c, V, T, **k)
def chimney(c, V, x, T, h=52, w=13, z=30, f=0.):
    Y = V.at((x, 0), z)[1]
    with lit(c, NITE, Y - 60 * V.s, Y), world(c, V, x, z) as p: p.part(p.path([(-w, -30), (-w, h), (w, h), (w, -30)], 0), 'plas', 4, 1); [p.stroke([(-w, y), (w, y)], .5, M['plas'][0], .5, 0) for y in range(-20, h, 9)]; p.part(p.path([(-w - 4, h), (-w - 1, h + 6), (0, h + 9), (w + 1, h + 6), (w + 4, h)], 0), 'tile', 2, 1); f > .1 and p.stroke([(-w + .8, -30), (-w + .8, h)], 1.4, (236, 244, 255), min(1, f))
def leaves(p, x, y, t, n=9, seed=4, k=1., dx=70):   # what is left of an archer: green leaves on the wind
    for i, (a, b, e, g) in enumerate(R_(seed).uniform(0, 1, (n, 4))):
        if 0 < t < 1.6 + e: X = x + (dx * t * (.6 + e) + 24 * (a - .5)) * k; Y = y - (20 * t * (g - .3) + 40 * (b - .5) + 7 * np.sin(5 * t + 9 * a)) * k; u = A(300 * t * (e - .3) + 360 * g); n_ = v2(-u[1], u[0]); r = (2.6 + 1.6 * a) * k * min(1, 6 * t, 2 * (1.6 + e - t)); p.part(p.path([v2(X, Y) - u * r, v2(X, Y) + n_ * r * .5, v2(X, Y) + u * r, v2(X, Y) - n_ * r * .5], 1), 'green', .5 * k, .3 * k, .6)
# ---- hat, lantern, broom on his back
def kasa(p, hole=0., k=1.):   # brim at y = 0, top at 15; seen a little from below
    q = p.path([(-21, .6), (-1, 15.6), (1.4, 15.6), (21, .6), (12, -2.6), (0, -3.6), (-12, -2.6)], 0); p.part(q, 'kasa', 2.6, .9); p.clip(q); [p.stroke([(0, 15.4), (x, -4)], .5, M['kasa'][0], .5, 0) for x in np.linspace(-20, 20, 12)]; [p.stroke([(-21 * r, 15.4 - 14.8 * r), (0, 15.4 - 18.4 * r), (21 * r, 15.4 - 14.8 * r)], .5, M['kasa'][1], .9) for r in (.3, .55, .8)]; p.c.restore(); p.stroke([(-20.6, .4), (-12, -2.6), (0, -3.6), (12, -2.6), (20.6, .4)], .8, M['kasa'][3])
    if hole: p.dot(7.4, 4.6, 1.9, (12, 16, 44)); [p.stroke([v2(7.4, 4.6) + A(a) * 1.7, v2(7.4, 4.6) + A(a + 9) * 3.1], .5, M['kasa'][3], 1, 0) for a in (20, 100, 170, 240, 310)]
def hat(hole=0, dy=0.): return on_(lambda p, w, t: (p.c.save(), p.c.translate(-.4, 8.6 + dy), p.c.rotate(4), kasa(p, hole), p.c.restore()))
def lamp_(p, t, w=0., fl=1., out=0.):   # paper lantern on a short stick, hanging straight down whatever he does; its flame hardly moves
    a = .5 * np.sin(t * 2.1) - w; p.part(p.tube([(-3, -.6), (6, 1.6), (9, 3)], (.8, .7, .5)), 'wood', .4, .3, .8); p.stroke([(9, 3), (9 + a * .4, -3)], .4, M['wood'][3], 1, 0); o = v2(9 + a, -12)
    L_ = ((96, 40, 24), (246, 160, 74), (255, 214, 126), (255, 246, 206)) if not out else ((20, 24, 48), (66, 74, 106), (110, 120, 156), (160, 176, 214)); out or p.glow(*o, 46, (255, 170, 70), .55 * fl)
    q = p.path([o + (x, y) for x, y in ((-4, 8), (-7.4, 4), (-7.8, -1), (-6.4, -6), (-3.6, -8.4), (3.6, -8.4), (6.4, -6), (7.8, -1), (7.4, 4), (4, 8))], 1); p.part(q, L_, 2.2, .8, .9); [p.stroke([o + (-7.6 + .5 * abs(y), y), o + (0, y - 1.1), o + (7.6 - .5 * abs(y), y)], .35, L_[0], .6) for y in (-5, -2, 1, 4)]
    if not out: p.fill(p.path([o + (-1.3, -4.4), o + (-1.5, -1.6), o + (0, 2.8 + .25 * np.sin(t * 6)), o + (1.5, -1.6), o + (1.3, -4.4)], 1), (255, 255, 240)); p.glow(*o, 10, (255, 236, 170), .7)
    [p.part(p.path([o + (-4, y), o + (-4, y + 2), o + (4, y + 2), o + (4, y)], 0), 'dark' if 'dark' in M else 'wood', .4, .3, .8) for y in (7.2, -9.8)]; p.stroke([o + (0, -9.8), o + (-.6 * a, -14)], .9, M['red'][2])
LAN = lambda p, t, w: lamp_(p, t)
def LANB(p, t, w): p.c.save(); p.c.scale(-1, 1); lamp_(p, t); p.c.restore()
def onback(n, burn=0., tilt=27., k=.70):   # the broom on a cord, straw up; n seals
    def g(p, hip, U, sd, w):
        o = hip + U * 15 - sd * 6; c = p.c; c.save(); c.translate(*map(float, o)); c.rotate(float(np.degrees(np.arctan2(U[1], U[0]))) - 90 + tilt); c.scale(k, k); c.translate(0, -44); PL.broom(AN.Pen(c, p.lx, p.w / k), t=PL.HE.CLOCK[0], seals=n, w=.2 * w); c.restore()
    return g
BACK = lambda n, **k: (lambda p, nk, U, sd, hc, hu, hs, hip, w, *a: onback(n, **k)(p, hip, U, sd, w))   # the same from behind, over everything
def da(c, V, x, d, p, T, z=0., hole=0, seals=6, hat_=1, lan=1, tone=NITE, warm=1., **k):   # DAIN on the roof
    p = {**dict(P(), nh=(21, 53), fh=(-3, 41), wind=.06, blink=blink(T, 1), mood='calm'), **p}; bk = 105 < p.get('yaw', 0) % 360 < 255; O_ = [f for f in (hat_ and hat(hole), p.pop('over', None)) if f]
    bk and p.update(over=BACK(seals)); p.update(pack=onback(seals), under=all_(*O_) if O_ else None); p.setdefault('hold', None); p = {a: b for a, b in p.items() if b is not None or a == 'prop'}
    p = later(p, p['hold'] if 'hold' in p else LAN, T, ang=p.get('ang', 0)) if lan or 'hold' in p else {**p, 'prop': None, 'cuff': 1}; man(c, V, 'kaen', x, d, p, T, z, tone, 0, **k)
def gait(x, **k): w = walk(x / 51, 'kaen'); return {**{a: w[a] for a in ('hip', 'nf', 'ff', 'fh', 'lean')}, 'nh': (21, 53 + .5 * np.sin(x / 4)), **k}
def vo(c, V, x, d, p, T, z=0., **k): p = {**dict(P(), prop=1, wind=.35, blink=blink(T, 3), mood='aim'), **p, 'prop': 1}; man(c, V, 'voss', x, d, p, T, z, NITE, 0, **k)
def bowp(a, pull=1., s=(1, 64), draw=True): u = A(a); h = v2(*s) + u * 30; return dict(nh=tuple(h), ang=90 + a, fh=tuple(h - u * (8 + 33 * pull)), draw=draw)
# ---- arrows
def A2(p, P0, P1, w, a=1.):   # tail, tip, how large
    P0, P1 = v2(*P0), v2(*P1); u = unit(P1 - P0 + 1e-6); n = v2(-u[1], u[0]); p.stroke([P0, P1], 1.9 * w, (14, 16, 40), a, 0); p.stroke([P0, P1], 1.05 * w, (250, 220, 160), a, 0); e = P1 - u * 6 * w; p.part(p.path([e + u * 7 * w, e + n * 2.5 * w, e + u * 1.4 * w, e - n * 2.5 * w], 0), 'steel', .5 * w, .4 * w, .8); [p.part(p.path([P0, P0 + n * 2.7 * w * k - u * 2.4 * w, P0 + n * 2.7 * w * k + u * 5 * w, P0 + u * 8 * w], 0), 'red', .4 * w, .3 * w, .7) for k in (1, -1)]
def A1(p, P0, P1, w0, w1):   # an arrow that comes at us: feathers far behind, the point large in front
    P0, P1 = v2(*P0), v2(*P1); a0 = np.degrees(np.arctan2(*(P1 - P0)[::-1])) if np.hypot(*(P1 - P0)) > .5 else 0; u = A(-a0) * (1, -1)
    [p.part(p.path([P0, P0 + A(a) * 4.2 * w0 + A(a + 90) * .9 * w0, P0 + A(a) * 4.2 * w0 - A(a + 90) * .9 * w0]), 'red', .4 * w0, .3 * w0, .7) for a in (30, 150, 270)]; q = p.path([P0 + A(a) * .7 * w0 for a in range(0, 360, 60)]); p.fill(q, (14, 16, 40)); p.stroke([P0, P1], 1.9 * w1, (14, 16, 40), 1, 0); p.stroke([P0, P1], 1.05 * w1, (250, 220, 160), 1, 0)
    K = [P1 + A(a) * r * w1 for a, r in ((90, 3.4), (0, 2.1), (270, 3.4), (180, 2.1))]; p.part(p.path(K, 0), 'steel', .5 * w1, .4 * w1, .8); p.fill(p.path([P1, K[2], K[3], K[0]], 0), M['steel'][1], .8); p.stroke([K[0], K[2]], .3 * w1, (255, 255, 255), 1, 0); p.dot(*P1, .7 * w1, (255, 255, 255))
S_ = lambda dt, v=430., near=.10, fast=1500.: v * dt + np.sign(dt) * fast * max(0., abs(dt) - near)   # quick, slower where it passes him, quick again: so the eye can follow
def shoot(c, V, q, L, front, **k):   # L = (when, where its middle is then (x, y, z), which way). front = only what is nearer to us than he is
    with big(c) as p:
        for t0, C, D_, *r in L:
            D_ = np.array(D_, float); D_ /= np.linalg.norm(D_); m = np.array(C, float) + D_ * S_(q - t0, **{**k, **(r[0] if r else {})}); a, b, z_ = m - D_ * 24, m + D_ * 24, m - D_ * 120
            if (m[2] < 0) != bool(front) or min(a[2], b[2]) < -225 or abs(m[0] - V.cx) > 900 or m[2] > 1500: continue
            f = lambda v: v2(*V.at((v[0], v[1]), max(v[2], -235))); w = V.s * kz(m[2]); Z, A_, B_ = f(z_), f(a), f(b); n = unit(v2(-(B_ - Z)[1], (B_ - Z)[0]) + 1e-6); g = p.path([Z, A_ + n * 1.5 * w, B_, A_ - n * 1.5 * w], 0); FX.plus(p, g, (150, 240, 190), .34, 1.2); A1(p, A_, B_, 1.4 * V.s * kz(max(a[2], -225)), 1.4 * V.s * kz(max(b[2], -225))) if np.hypot(*(B_ - A_)) < 17 * w and D_[2] < 0 else A2(p, A_, B_, w)
def splash(p, x, y, t, r=14, n=10, seed=2): [p.fill(p.tube([v2(x, y) + (w * r * t * 3, -(1 + g) * r * (2.6 * t - 4.4 * t * t)), v2(x, y) + (w * r * (t * 3 + .12), -(1 + g) * r * (2.6 * t - 4.4 * t * t) - r * .14)], (.35, .6)), (214, 234, 255), 1 - t / .6) for w, g in R_(seed).uniform((-1, 0), (1, 1), (n, 2)) if 0 < t < .6]
# ---- 1 quiet
def r_ridge(c, u, q, T):   # the ridge of the temple, the town below, rain. DAIN with a lantern
    x = -70 + 47 * q; V = aim(lerp(-10, 48, u), 44 - 4 * u, 1.02 + .16 * ease(u)); roofs(c, V, T, tower=250); da(c, V, x, 1, gait(x, look=(.7, 0)), T); rain(c, V, T)
def post(c, V, x, T, on, t=0.):   # a lamp that stands on the ridge
    with world(c, V, x, 6) as p: p.part(p.tube([(0, -4), (0, 58)], (1.8, 1.5)), 'beam', 1, .5); p.part(p.tube([(-2, 55), (12, 57)], (1.2, 1.)), 'beam', .7, .4); c.save(); c.translate(3, 54); c.scale(1.25, 1.25); c.rotate(float(9 * np.sin(t * 11) * np.exp(-2.2 * t) * (t > 0))); lamp_(p, T, 0, 1., out=not on); c.restore()
def r_lamp(c, u, q, T):   # the first arrow is not for him: the lamp beside him goes out. The arrow stays in the post
    H = .95; x = -66 + 47 * min(q, 1.0); t = q - H; V = aim(-4 + 5 * u, 50, 1.86 + .16 * u); roofs(c, V, T); post(c, V, 34, T, q < H, t); k = ease((q - 1.05) / .3); g = gait(x)
    da(c, V, x, 1, dict(g, **(dict(nf=(lerp(g['nf'][0], 11, k), 0), ff=(lerp(g['ff'][0], -11, k), 0), hip=(0, 46), lean=lerp(g['lean'], 2, k)) if k else {}), look=(.8, .1 + .5 * k), head=-5 * k, mood='calm'), T)
    shoot(c, V, q, [(H - .04, (34, 42, -1), (-.8, -.35, .3), dict(fast=2400))], 1) if q < H - .02 else None
    with big(c) as p:
        if t >= -.02: a, b = V.at((60, 52)), V.at((36, 41)); w = np.exp(-9 * max(0, t)) * 2 * np.sin(q * 90); A2(p, v2(*a) + (0, w), b, V.s); [p.dot(*(v2(*V.at((47 + 3 * np.sin(6 * t + i), 40 + 26 * t + 7 * i))) + (-9 * t, 0)), (2 + 4 * t) * V.s * .8, (150, 164, 200), .4 * max(0, 1 - t / .9), 2) for i in range(4)]; FX.sparks(p, *V.at((46, 40)), 40, t / .35, 12, 3)
    rain(c, V, T)
def r_leaf(c, u, q, T):   # lightning. Between two chimneys: somebody. Dark. Lightning: nobody. Leaves on the wind
    F, G_ = .55, 1.35; f = flash(q, F, G_); V = aim(6 * u, 62, 1.34 + .10 * u); sky_(c, V, T, f); town(c, V, T, f, tower=None); rain(c, V, T + 5); chimney(c, V, -58, T, f=f); chimney(c, V, 62, T, 64, f=f)
    if F <= q < G_: c.saveLayer(None, skia.Paint(Alphaf=float(min(1, 2.2 * f)), ColorFilter=skia.ColorFilters.Blend(C4((10, 16, 44)), skia.BlendMode.kSrcIn))); vo(c, V, 4, -1, dict(bowp(-4), hip=(0, 34), nf=(-17, 0), ff=(15, 0), lean=3, wind=.7), T, 12); c.restore()
    ridge(c, V, T)
    with big(c) as p: leaves(p, *V.at((8, 56)), q - F - .35, 13, 4, 1.5, 58)
    rain(c, V, T)
# ---- 2 he does not hurry
def r_ear(c, u, q, T):   # he tilts his head and it passes his ear
    H = .82; x = -40 + 40 * q; k = sm_(H - .34, H - .06, q) * (1 - sm_(H + .42, H + .85, q)); V = aim(x + 6 + 5 * u, 62, 2.7 + .2 * u); roofs(c, V, T, tower=120); g = gait(x); L = [(H, (x + 17, 79, 0), (-.02, -.20, -1))]; shoot(c, V, q, L, 0)
    da(c, V, x, 1, dict(g, lean=g['lean'] - 13 * k, head=-13 * k, look=(.8, 0), mood='calm', blink=.5 < k and q < H + .05), T); shoot(c, V, q, L, 1); rain(c, V, T)
def r_shoulder(c, u, q, T):   # he turns one shoulder
    H = .80; x = -30 + 26 * q; k = sm_(H - .36, H - .08, q) * (1 - sm_(H + .30, H + .75, q)); V = aim(x + 4, 56, 2.35 - .1 * u); roofs(c, V, T, tower=-190); g = gait(x); L = [(H, (x + 21, 62, 0), (.03, -.18, -1)), (H + .16, (x - 24, 62, 0), (-.06, -.16, -1))]; shoot(c, V, q, L, 0)
    da(c, V, x, 1, dict(g, yaw=52 * k, twist=.9 * k, lean=lerp(g['lean'], -5, k), nh=(lerp(21, 17, k), 53), look=(.8, 0), head=-4 * k), T); shoot(c, V, q, L, 1); rain(c, V, T)
def r_back(c, u, q, T):   # bends back from the knees until the hat nearly touches the tiles, and comes up again by the hips
    H = 1.02; V = aim(-8, 50 - 8 * sm_(.3, .95, q) + 8 * sm_(1.4, 2.1, q), 1.92 + .16 * ease(q / 1.1) - .1 * sm_(1.5, 2.1, q)); roofs(c, V, T, tower=230)
    K = [(0., dict(P(), hip=(0, 45), nf=(9, 0), ff=(-13, 0), lean=4, bend=1, head=0, nh=(21, 53), fh=(-3, 41), mood='calm', look=(.8, 0))), (.30, dict(hip=(3, 43), nf=(15, 0), ff=(-3, 0), lean=0)), (.92, dict(hip=(9, 29), nf=(18, 0), ff=(3, 3), lean=-81, bend=-10, head=-8, nh=(31, 40), fh=(-26, 11), look=(.2, .9))), (1.30, dict(hip=(9.5, 28.5), lean=-82)), (1.72, dict(hip=(15, 36), ff=(2, 4), lean=-52, bend=-13, head=8, nh=(31, 47), fh=(-16, 30))), (2.15, dict(hip=(9, 45), ff=(-3, 0), lean=5, bend=2, head=3, nh=(26, 53), fh=(2, 41), look=(.8, 0))), (2.9, dict(hip=(8, 45.6), lean=2, bend=1, head=0))]
    L = [(H, (-6, 58, -2), (-1, -.035, 0)), (H + .20, (-4, 66, 6), (-1, .02, 0))]; shoot(c, V, q, L, 0); da(c, V, -4, 1, sq(K, q), T); shoot(c, V, q, L, 1); rain(c, V, T)
def r_ankle(c, u, q, T):   # over the one at his ankle; he comes down on wet tiles, slides, and uses it
    H = .72; sl = 34 * ease((q - 1.02) / .75); x = -44 + 34 * min(q, .55) + 16 * ease((q - .45) / .5) + sl; V = aim(lerp(-26, 26, ease(u)), 50, 1.84); roofs(c, V, T, tower=-120)
    K = [(0., dict(P(), hip=(0, 45), nf=(12, 0), ff=(-13, 0), lean=4, nh=(21, 53), fh=(-6, 41), look=(.7, 0), mood='calm')), (.42, dict(hip=(0, 41), nf=(6, 0), ff=(-9, 0), lean=8, look=(.6, -.7))), (.70, dict(hip=(2, 52), nf=(15, 24), ff=(-9, 15), lean=5, nh=(21, 58), fh=(-15, 52))), (1.0, dict(hip=(1, 41), nf=(17, 0), ff=(-7, 4), lean=2, nh=(22, 51), fh=(-14, 50))), (1.35, dict(hip=(-2, 37), nf=(21, 0), ff=(-14, 4), lean=-7, nh=(24, 52), fh=(-21, 51), look=(.8, 0))), (1.8, dict(hip=(0, 42), nf=(14, 0), ff=(-13, 0), lean=5, nh=(21, 53), fh=(-5, 42))), (2.2, dict(hip=(0, 45)))]
    L = [(H, (x, 7, -3), (-1, -.01, 0))]; da(c, V, x, 1, sq(K, q), T); shoot(c, V, q, L, 0); shoot(c, V, q, L, 1)
    with big(c) as p: t = q - 1.02; 0 < t < .8 and [p.fill(p.tube([v2(*V.at((x + 24 - 7 * i - 20 * g, 1))), v2(*V.at((x + 27 - 7 * i, 3 + (5 + 9 * g) * np.sin(np.pi * t / .8))))], (.3, .9)), (206, 230, 255), .85 * (1 - t / .8)) for i, g in enumerate(R2[:7, 0])]
    rain(c, V, T)
def r_gap(c, u, q, T):   # he lifts the lantern a little, and one goes through between arm and ribs
    H = .84; x = -20 + 28 * q; k = sm_(H - .40, H - .12, q) * (1 - sm_(H + .40, H + .8, q)); V = aim(x + 10, 58, 2.45 + .12 * u); roofs(c, V, T, tower=170); g = gait(x); L = [(H, (x + 20, 53, 0), (.0, .03, -1))]; shoot(c, V, q, L, 0)
    da(c, V, x, 1, dict(g, nh=(lerp(21, 31, k), lerp(53, 71, k)), lean=lerp(g['lean'], -6, k), twist=.2 - .5 * k, look=(.8, -.5 * k), head=3 * k), T); shoot(c, V, q, L, 1); rain(c, V, T)
def r_fan(c, u, q, T):   # five at once, and time goes slowly: he turns through the gaps as if he were dancing with nobody
    a = 360 * ease((q - .55) / 2.7); x = -8 + 14 * ease(q / 3.6); V = aim(x + 2, 50, 1.9 + .28 * u); Ts = T - .72 * q; roofs(c, V, Ts, .12, tower=-240); w = np.sin(np.radians(a)); n = dict(v=95., near=.42, fast=900.)
    L = [(1.15, (x + 25, 64, 0), (.04, -.14, -1), n), (1.55, (x - 24, 70, 0), (-.05, -.10, -1), n), (1.95, (x + 22, 13, 0), (.05, .04, -1), n), (2.35, (x - 24, 58, 0), (-.06, -.12, -1), n), (2.75, (x + 24, 80, 0), (.04, -.12, -1), n)]; shoot(c, V, q, L, 0)
    s_ = 4 * np.sin(np.radians(2 * a)); da(c, V, x, 1, dict(P(), hip=(0, 43 + 1.5 * abs(w)), nf=(9 + s_, 3 * max(0, np.sin(np.radians(2 * a)))), ff=(-9 - s_, 3 * max(0, -np.sin(np.radians(2 * a)))), nh=(20, 55 + 2 * w), fh=(-14 * abs(w) - 3, 43 + 8 * abs(w)), lean=3 + 3 * w, yaw=a % 360, look=(.7, 0), wind=.1 + .25 * np.sin(np.pi * u)), T); shoot(c, V, q, L, 1); rain(c, V, Ts)
def r_eyes(c, u, q, T):   # over his shoulder: they come straight at us, and he sways like a man who thinks of something else
    HT_ = (.55, .95, 1.35, 1.72, 2.05); sw = sum(s * (sm_(h - .30, h - .06, q) * (1 - sm_(h + .08, h + .34, q))) for h, s in zip(HT_, (-1, 1, -1, 1, -1))); f = flash(q, 1.28); V = aim(22, 68, 2.75 + .25 * u); roofs(c, V, T, f, tower=None)
    vx = [145, 188, 138, 172, 150][min(4, sum(q > h - .42 for h in HT_[1:]))]; ridge(c, V, T, y=60, z=430, h=130); k = min((q - a) / .3 for a in [0.] + [h - .42 for h in HT_[1:]] if q >= a); vo(c, up(V, 60 * kz(430)), vx, -1, dict(bowp(-8, min(1, .3 + .7 * k)), hip=(0, 42), nf=(13, 0), ff=(-15, 0), wind=.9), T, 430, alpha=float(np.clip(k * 3, 0, 1)))
    with big(c) as p: leaves(p, *V.at((vx + 10, 124), 430), .1 + .3 * k, 8, int(vx), 1.3, 40)
    L = [(h, (-1 + 21 * -s, 80 - 6 * (i % 2), 0), (.10 - .04 * s, -.05, -1), dict(v=620., fast=1700.)) for i, (h, s) in enumerate(zip(HT_, (-1, 1, -1, 1, -1)))]; shoot(c, V, q, L, 0)
    da(c, V, -1 + 3 * sw, 1, dict(P(), yaw=180, hip=(0, 45), nf=(9, 0), ff=(-9, 0), nh=(-27, 50), fh=(8, 41), hold=LANB, lean=-3.5 * sw, head=-14 * sw, wind=.02), T); shoot(c, V, q, L, 1); rain(c, V, T)
def r_hat(c, u, q, T):   # he takes his hat off for the next one. Looks at the hole. Looks through it. Puts it on again
    H = .74; V = aim(5, 63, 2.5 + .2 * ease((q - 1.) / .8)); roofs(c, V, T, tower=-150); on = q < .30 or q > 3.0; k = sm_(.18, .55, q); r = sm_(1.25, 1.75, q); b = sm_(2.6, 3.0, q); j = np.exp(-max(0, q - H) * 9) * (q >= H)
    h = v2(lerp(lerp(lerp(17, 33, k), 23, r), 17, b), lerp(lerp(lerp(85, 68, k), 71, r), 85, b)); rot = lerp(lerp(0, -78, k), -96, r) * (1 - b) - 9 * j; h = h - (4 * j, 0)
    def hold_(p, t, w):
        c_ = p.c
        if .18 < q and not on: e_ = 1 - k if q < 1 else b; c_.save(); c_.translate(-16.5 * e_, 1.5 * e_); c_.scale(1 - .26 * e_, 1 - .26 * e_); c_.rotate(float(rot)); c_.translate(0, 1.5); H <= q < 1.5 and A2(p, (7.4, 32), (7.4, -16), 1.); kasa(p, q >= H); A_ = H <= q < 1.5; c_.restore() if not A_ else (kasa(p, 1), p.stroke([(7.4, 5), (7.4, 32)], 1.9, (14, 16, 40), 1, 0), p.c.save(), p.c.clipRect(skia.Rect.MakeLTRB(-9, 4.8, 40, 60)), A2(p, (7.4, 32), (7.4, -16), 1.), p.c.restore(), c_.restore())
    f_ = q > 1.5; L = [(H - .045, (66, 63, -2), (-1, -.05, 0), dict(fast=2200))]; q < H and (shoot(c, V, q, L, 0), shoot(c, V, q, L, 1)); X = V.at((-21, 48))
    with world(c, V, 0) as p: c.save(); c.translate(-18, 46); c.scale(-1, 1); lamp_(p, T); c.restore()   # the lantern waits in his other hand
    da(c, V, 0, 1, dict(P(), hip=(0, 45 - .8 * j), nf=(10, 0), ff=(-11, 0), lean=3 - 5 * j - 2 * r, nh=tuple(h) if .1 < q < 3.15 else (lerp(12, 17, sm_(0, .1, q)), 72) if q < 1 else (lerp(17, 14, sm_(3.1, 3.4, q)), lerp(85, 50, sm_(3.1, 3.4, q))), fh=(-18, 46), hold=hold_, ang=0, look=(.8, .1) if q < 3. else (.8, 0), mood='calm' if q < 1.3 else 'blank' if q < 2.6 else 'calm', head=4 * r * (1 - b), blink=1.98 < q < 2.1), T, hat_=on, hole=q > 3.)
    with big(c) as p:
        FX.sparks(p, *V.at((38, 69)), 36, (q - H) / .3, 9, 5, cols=FX.STAR); t = q - 1.5
        if 0 < t < .9: m = v2(56 + 40 * t, 66 + 20 * t - 300 * t * t); e = A(200 + 420 * t) * 22; A2(p, V.at(m - e), V.at(m + e), V.s)   # the arrow is no longer needed
    rain(c, V, T)
# ---- 3 VOSS
def r_run(c, u, q, T):   # along the ridges, over the gap, and he shoots while he is in the air
    J0, J1, RL = .85, 1.75, 1.32; x = -210 + 175 * q; t = np.clip((q - J0) / (J1 - J0), 0, 1); y = 4 * 40 * t * (1 - t); g0, g1 = -210 + 175 * J0 + 14, -210 + 175 * J1 - 12; f = flash(q, 1.18); V = aim(x + 24, 60 + .45 * y, 1.46); sky_(c, V, T, f); town(c, V, T, f, tower=330); rain(c, V, T + 5); ridge(c, V, T, x1=g0); ridge(c, V, T, x0=g1)
    if q < J0 or q > J1: w = walk((x + 210) / 74, 'voss'); a = 1.22; p = dict(P(), hip=(0, w['hip'][1] - 4), nf=(w['nf'][0] * a, w['nf'][1] * 2.2), ff=(w['ff'][0] * a, w['ff'][1] * 2.2), lean=21, **bowp(-24, .0 if q < .3 or q > J1 else .5 * sm_(.3, J0, q), (8, 60), q < J0), wind=1.1, mood='focus', look=(.8, -.2))
    else: p = dict(P(), **bowp(-12 if q < RL else -6, 1. if q < RL else .8, (2, 64), q < RL), hip=(0, 46 + y), wind=1., lean=6, mood='strain' if q < RL else 'worry', look=(.8, -.3)); p.update({a: (p[a][0], p[a][1] + y) for a in ('nh', 'fh')}, nf=(15, y + 15 * np.sin(np.pi * t)), ff=(-22, y + 11 * np.sin(np.pi * t)))
    vo(c, V, x, 1, p, T); s0 = v2(x + 46, y + 56)
    with big(c) as p_: q >= RL and (lambda r: r < 500 and A2(p_, V.at((-210 + 175 * RL + 30 + r, 90 - .12 * r)), V.at((-210 + 175 * RL + 76 + r, 84 - .12 * r)), V.s))(1100 * (q - RL)); leaves(p_, *V.at((x - 10, y + 40)), .2 + (q % .8), 8, 6, 1.2, -60)
    rain(c, V, T)
def r_three(c, u, q, T):   # his hands get faster, three at once, and his face gets frightened: nothing hits
    R3 = (.0, .62, 1.08, 1.42, 1.68, 1.90, 2.10); i = max(n for n, t in enumerate(R3) if t <= q); n_ = (R3[i + 1] if i + 1 < len(R3) else 2.4) - R3[i]; k = (q - R3[i]) / n_; three = i in (1, 3, 5); sh = .5 * np.sin(q * 70) * sm_(1.0, 2.2, q); pull = ease(k / .62); dr = .12 < k < .80; V = aim(6 + 4 * u, 64, 2.5 + .5 * ease(u)); roofs(c, V, T, flash(q, 1.5), tower=-210)
    b = bowp(-7 + 4 * (i % 2), pull if k < .8 else .9, (0, 65), dr); b['nh'] = tuple(v2(*b['nh']) + (sh, sh)); b['fh'] = tuple(v2(*b['fh']) + ((-7, 2) if k >= .8 else (0, 0)) + (0, sh)); a_ = b['ang'] - 90
    ex = (lambda p, *r: [A2(p, v2(*b['fh']), v2(*b['fh']) + A(a_ + s * 9) * 45, .9) for s in (-1, 1)]) if three and dr else None; vo(c, V, 0, 1, dict(P(), hip=(-3, 43), nf=(15, 0), ff=(-15, 0), lean=-1 + 3 * sm_(1., 2.2, q), **b, mood='focus' if q < .62 else 'strain' if q < 1.42 else 'worry' if q < 1.9 else 'scared', look=(.9, -.15), wind=.5, **(dict(under=ex) if ex else {})), T)
    with big(c) as p:
        for m, t in enumerate(R3):   # those that are on their way
            e = q - t - .8 * ((R3[m + 1] if m + 1 < len(R3) else 2.4) - t)
            if 0 <= e < .16: [A2(p, V.at((34 + 900 * e, 61 - 40 * e + s * 260 * e)), V.at((78 + 900 * e, 58 - 40 * e + s * (4 + 260 * e))), V.s * .95) for s in ((-1, 0, 1) if m in (1, 3, 5) else (0,))]
    rain(c, V, T)
def wall_(c, V, T, x=0, f=0.):   # the white wall of a store house that stands higher than the ridge
    with lit(c, (((30, 44, 104), .42), ((30, 40, 100), .46), ((10, 14, 50), .62)), 0, 230), world(c, V, x, 26) as p: p.part(p.path([(-190, -40), (-190, 152), (190, 152), (190, -40)], 0), 'plas', 3, 1); [p.part(p.path([(a - 4, -40), (a - 4, 152), (a + 4, 152), (a + 4, -40)], 0), 'beam', 2, .8) for a in (-186, 186)]; [p.part(p.path([(-190, y), (-190, y + 5), (190, y + 5), (190, y)], 0), 'beam', 1.6, .6) for y in (6, 146)]; [p.stroke([(a, 150), (a + 2, 150 - 60 * g - 20)], 1.6, (90, 104, 140), .5) for a, g in ((380 * r[0] - 190, r[1]) for r in R2[:26])]
def r_shadow(c, u, q, T):   # lantern light on a white wall. A hat, a broom: it grows. He knows before he turns round
    k = ease((q - .1) / 2.6); V = aim(8 - 6 * u, 62, 1.62 + .12 * u); sky_(c, V, T); wall_(c, V, T); H_ = V.at((40, 0))
    with big(c) as p: p.glow(*V.at((-20, 60)), 150 + 120 * k, (255, 176, 84), .08 + .10 * k)
    s = lerp(.55, 1.30, k); sx = lerp(-150, -26, k); W_ = View(0, 0, V.s * s); X, Y = V.at((sx, -4), 26); W_ = View((240 - X) / W_.s, 0, W_.s); W_.cy = (Y - W_.at((0, 0))[1]) / W_.s; c.saveLayer(None, skia.Paint(Alphaf=float(.45 + .45 * k), ColorFilter=skia.ColorFilters.Blend(C4((12, 10, 38)), skia.BlendMode.kSrcIn), ImageFilter=skia.ImageFilters.Blur(5, 5))); da(c, W_, 0, 1, gait(60 * q, hold=lambda p, t, w: None, ang=0), T); c.restore()
    ridge(c, V, T); m = sm_(1.35, 1.75, q); sh = .5 * np.sin(q * 60) * sm_(.6, 2., q); vo(c, V, 46, 1 if q < 1.55 else -1, dict(P(), **{**bowp(-30 + 10 * m, .0, (2, 60), False), 'fh': (-3 + sh, 45)}, yaw=75 * sm_(1.2, 1.55, q) if q < 1.55 else 75 * (1 - sm_(1.55, 1.9, q)), hip=(0, 44 - 2 * k), nf=(12, 0), ff=(-13, 0), lean=5 - 11 * sm_(1.7, 2.4, q), head=-9 * sm_(1.8, 2.5, q), look=(.7, 0) if q < 1.1 else (-.9, .2) if q < 1.55 else (.6, .9), mood='worry' if q < 1.3 else 'scared', wind=.2), T)
    with big(c) as p: p.glow(*V.at((-90 + 30 * k, 20)), 110, (255, 170, 80), .35 * k)
    rain(c, V, T)
# ---- 4 "It is you"
DX, VX = -115, 115   # 230 units = four metres
def r_dust(c, u, q, T):   # four metres. Lightning. VOSS: It is you. You should be dust
    k = ease((q - 1.0) / 1.0); f = flash(q, .30, .62); V = aim(lerp(0, VX - 16, k), lerp(56, 66, k), lerp(1.26, 2.7, k)); roofs(c, V, T, f, tower=-420); t = talk_(67, T); sh = .5 * np.sin(q * 55)
    if q < 2.4: da(c, V, DX, 1, dict(P(), nf=(9, 0), ff=(-9, 0), look=(.9, 0)), T, hole=1)
    with big(c) as p:
        if f > .25 and q < .9: b = [(300, -10), (286, 22), (304, 34), (282, 70), (296, 78), (276, 116)]; [FX.plus(p, p.tube(b, np.linspace(w, .3, 6), 1), (170, 200, 255), min(1, f), w) for w in (4, 1.4)]; p.stroke(b, 1.2, (255, 255, 255), min(1, f), 0)
    vo(c, V, VX, -1, dict(P(), **bowp(-3 + sh * .4, .95 + .03 * sh, (0, 64)), hip=(-4, 42), nf=(14, 0), ff=(-16, 0), lean=-6, look=(.9, 0), mood='talk' if t else 'scared', head=-3, wind=.3), T); rain(c, V, T)
def r_hear(c, u, q, T):   # DAIN: I keep hearing that
    t = talk_(68, T); V = aim(DX + 7, 68, 2.9 + .22 * u); roofs(c, V, T, tower=-420); da(c, V, DX, 1, dict(P(), nf=(9, 0), ff=(-9, 0), look=(.85, .05), mood='talk' if t else 'calm' if q < 1.4 else 'half', head=-2 + 3 * sm_(1.1, 1.4, q), blink=.30 < q < .40), T, hole=1); rain(c, V, T)
# ---- 5 the window
def hall(c, V, T, f=0., work=0., eave=92, fig=(1., 0.)):   # the side of the temple where RUNA works: one paper window with light in it
    Y0_, Y1 = V.at((0, 150))[1], V.at((0, -30))[1]; X = lambda x, y: V.at((x, y))
    with lit(c, NITE, Y0_, Y1), world(c, V) as p:
        p.fill(p.path([(-400, -200), (-400, eave + 8), (400, eave + 8), (400, -200)], 0), (30, 38, 74)); p.fill(p.path([(-400, 0), (-400, eave + 8), (400, eave + 8), (400, 0)], 0), (62, 52, 80)); [p.stroke([(x, 0), (x, eave + 4)], .5, (30, 24, 48), .8, 0) for x in range(-400, 400, 8)]
        for x in range(-279, 280, 62): x != 31 - 62 * 0 - 31 and abs(x) > 40 and p.part(p.path([(x - 24, 16), (x - 24, 76), (x + 24, 76), (x + 24, 16)], 0), ((14, 16, 40), (44, 54, 92), (62, 76, 122), (104, 124, 176)), 2, .6)
    with world(c, V) as p:   # the window
        w = p.path([(-32, 14), (-32, 80), (32, 80), (32, 14)], 0); p.stroke(w, 6, M['beam'][0]); p.stroke(w, 4, M['beam'][2]); c.drawPath(w, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((9., 48.), 48., [C4(k) for k in ((255, 240, 180), (255, 200, 104), (226, 128, 56))], [0, .5, 1])))
    c.save(); a, b = X(-32, 80), X(32, 14); c.clipRect(skia.Rect.MakeLTRB(a[0] * 4, a[1] * 4, b[0] * 4, b[1] * 4)); shade = lambda k: c.saveLayer(None, skia.Paint(Alphaf=.80 * float(k), ColorFilter=skia.ColorFilters.Blend(C4((96, 40, 34)), skia.BlendMode.kSrcIn), ImageFilter=skia.ImageFilters.Blur(.9 * V.s, .9 * V.s))); m = np.sin(T * 5) * work
    if fig[0] > 0: shade(fig[0]); who(c, up(V, 4), 'runa', -9, 1, dict(SIT, hip=(0, 20), nh=(20, 44), fh=(29 + 1.5 * m, 50 + 1.2 * m), lean=8, head=12, wind=0, yaw=0), T, 0, NITE, 0, hold=inhand((23, 45), .8)); c.restore()
    if fig[1] > 0: shade(fig[1]); who(c, up(V, -20), 'runa', 8, -1, dict(P(), prop=None, nh=(13, 40), fh=(19, 39), lean=6, wind=0), T, 0, NITE, 0); c.restore()   # she has got up
    c.restore()
    with world(c, V) as p:
        [p.stroke([(x, 14), (x, 80)], 1.1, M['beam'][1], 1, 0) for x in (-16, 0, 16)]; [p.stroke([(-32, y), (32, y)], 1.1, M['beam'][1], 1, 0) for y in (30.5, 47, 63.5)]; p.glow(0, 46, 86, (255, 160, 70), .45)
    with lit(c, NITE, Y0_, Y1), world(c, V) as p:
        [p.part(p.path([(x - 4, -6), (x - 4, eave + 8), (x + 4, eave + 8), (x + 4, -6)], 0), 'beam', 2.4, .8) for x in (-310, -248, -186, -124, -62 + 8, 62 - 8, 124, 186, 248, 310)]; p.part(p.path([(-420, -8), (-420, 0), (420, 0), (420, -8)], 0), 'beam', 2, .8)
        q = p.path([(-430, eave), (-430, eave + 98), (430, eave + 98), (430, eave)], 0); p.fill(q, M['tile'][1]); [p.stroke([(x, eave), (x, eave + 98)], 4.6, M['tile'][2], 1, 0) or p.stroke([(x + 3, eave), (x + 3, eave + 98)], 1.8, M['tile'][0], .9, 0) or p.stroke([(x - 1.2, eave), (x - 1.2, eave + 98)], .7, M['tile'][3], .6, 0) for x in range(-430, 431, 9)]; [(p.dot(x, eave - 1, 3.4, M['tile'][0]), p.dot(x, eave - 1, 2.5, M['tile'][3]), p.dot(x, eave - 1, 1.4, M['tile'][1])) for x in range(-430, 431, 9)]
        for i, x in enumerate(range(-425, 430, 9)): t = (T * 1.3 + R2[i % 90][0]) % 1; p.stroke([(x, eave - 4 - (eave - 2) * t * t), (x, eave - 8 - (eave + 4) * t * t)], .8, (206, 226, 255), .8, 0)   # water from the eaves
        p.fill(p.path([(-34, -8), (34, -8), (62, -60), (-62, -60)], 0), (255, 170, 90), .28); [p.stroke([(x - 8 * g, y), (x + 8 * g, y)], .8, (150, 180, 240), .5, 0) for x, y, g in ((800 * r[0] - 400, -12 - 60 * r[1], .4 + r[2]) for r in R2[:60])]
def under_him(c, V, at, k, T, l=112, t=60):   # that side of the temple, small, below the roof; at = where the foot of the window is
    W = V.at(at); w_ = k * V.s; hv = View(0, 0, w_); hv.cx = (240 - W[0]) / w_; hv.cy = (W[1] - hv.at((0, 0))[1]) / w_; c.save(); c.clipRect(skia.Rect.MakeLTRB((W[0] - l * V.s) * 4, (W[1] - t * V.s) * 4, 2400, 1300)); hall(c, hv, T, 0, 1.); c.restore()
def below(c, V, T): sky_(c, V, T); town(c, V, T, tower=None, ys=-60); under_him(c, V, (108, -34), .36, T)   # the yard lies below, one window lit
def r_turn(c, u, q, T):   # VOSS cannot hit him. So he turns the bow away, and down
    k = ease((q - .75) / .9); s_ = q >= 1.08; sh = .7 * np.sin(q * 60); V = aim(lerp(8, 30, k), lerp(64, 30, k), lerp(2.3, 1.62, k)); below(c, V, T); rain(c, V, T + 5); ridge(c, V, T, x1=42)
    yw = 75 * sm_(.72, 1.08, q) if not s_ else 75 * (1 - sm_(1.08, 1.4, q)); b = bowp(lerp(-3, -40.7, k) + sh * .3, .96 + .02 * sh, (1, 64)); vo(c, V, 14, 1 if s_ else -1, dict(P(), **b, yaw=yw, hip=(-2, 42 - 2 * k), nf=(15, 0), ff=(-15, 0), lean=lerp(-6, 9, k), head=6 * k, look=(.9, 0) if q < .45 else (-.7, -.5) if not s_ else (.7, -.7), mood='scared' if q < 1.9 else 'strain', wind=.3), T); rain(c, V, T)
def r_window(c, u, q, T): V = aim(0, 46 + 4 * (1 - u), 1.15 + .95 * ease(u)); hall(c, V, T, 0, 1.); rain(c, V, T)   # RUNA behind paper, mending a bowl
def r_loose(c, u, q, T):   # he lets go. The arrow falls through the rain, slowly, and we fall with it
    R0 = .42; t = max(0, q - R0); d = A(-40.7); s = 160 * min(t, .12) + 16 * max(0, t - .12); m0 = v2(14, 64) + d * 40; m = m0 + d * s; k = ease((q - .5) / .7); V = aim(*(lerp(v2(26, 58), m + d * 30, k)), lerp(2.2, 2.9, k)); Ts = T - .75 * t; below(c, V, Ts)
    ridge(c, V, Ts, x1=42); sh = .6 * np.sin(q * 60) * (q < R0); b = bowp(-40.7 + sh * .3, .97 if q < R0 else .97 + .35 * ease(t / .15), (1, 64), q < R0); vo(c, V, 14, 1, dict(P(), **b, hip=(-2, 40), nf=(15, 0), ff=(-15, 0), lean=9, head=6, look=(.7, -.7), mood='strain' if q < R0 else 'scared', wind=.3), T)
    with big(c) as p:
        if q >= R0: a, b_ = v2(*V.at(m - d * 24)), v2(*V.at(m + d * 24)); FX.plus(p, p.path([V.at(m - d * (24 + min(100, s))), a + (0, 1.6 * V.s), b_, a - (0, 1.6 * V.s)], 0), (150, 230, 200), .22, 1.5); A2(p, a, b_, V.s)
        for x, y, g, e in R2[:70]: X = (x * 560 - (V.cx + 40) * V.s * .8 * (.6 + e)) % 560 - 40; Y = (y * 330 + V.cy * V.s * .8 * (.6 + e) * -1 + Ts * 120) % 330 - 30; k > .3 and p.fill(p.tube([(X, Y - (3 + 5 * g) * k), (X - .5, Y)], (.3, 1.0 + .7 * g)), (206, 228, 255), .75 * k)   # every drop can be counted
    rain(c, V, Ts) if k < .5 else None
def flame_(p, X, Y, b, T):   # as in opening_anime.seal
    f = 9 + 26 * np.sin(np.pi * b); p.glow(X, Y, 120, (255, 160, 60), .9)
    for m, col in ((1., FX.FIRE[0]), (.82, FX.FIRE[1]), (.56, FX.FIRE[2]), (.30, FX.FIRE[3])): w = lambda i: 1 + .28 * np.sin(T * 26 + i * 2.2); p.fill(p.path([(X - f * .5 * m, Y + f * .2), (X - f * .62 * m, Y - f * .3 * w(1)), (X - f * .30 * m, Y - f * .9 * m * w(2)), (X - f * .1 * m, Y - f * .7 * m), (X + f * .12 * m, Y - f * 1.75 * m * w(3)), (X + f * .3 * m, Y - f * .7 * m), (X + f * .62 * m, Y - f * .5 * m * w(4)), (X + f * .5 * m, Y + f * .2), (X, Y + f * .5 * m)], 1), col)
def r_seal(c, u, q, T):   # on his back, in the rain: one seal burns, and no wind and no water can put it out
    b = np.clip((q - .12) / .85, 0, 1); V = aim(2, 71, 5.0 + .5 * u); shake(2.2 * (q > .95))
    with soft(c, 9): roofs(c, V, T, .1, tower=None)
    da(c, V, 0, 1, dict(P(), yaw=180, hip=(0, 45), nf=(9, 0), ff=(-9, 0), nh=(-27, 50), fh=(6, 42), hold=LANB, lean=0, wind=.1 + .8 * b), T, hole=1, seals=6 if b < .8 else 5); X, Y = V.at(SPOT)
    with big(c) as p: .02 < b < 1 and flame_(p, X, Y, b, T); OA.ash(p, [(X + 60 * (a - .5) + 20 * np.sin(T * 5 + 9 * a), Y - (q - .2 - .5 * d) * 150 * (.5 + e), 1 - (q - .2 - .5 * d) * 1.3) for a, d, e in R_(5).uniform(0, 1, (50, 3)) if q > .2 + .5 * d]); q > .9 and p.glow(X, Y, 260, (255, 226, 150), ease((q - .9) / .3))
    rain(c, V, T); POST['white'] = .55 * sm_(1.12, 1.25, q)
SPOT = (10, 78)
def r_stripe(c, u, q, T):   # one stripe of light, down through the rain, and every drop is pushed aside. Hat and lantern have not noticed yet
    V = aim(0, 0, .86 + .05 * u); k = ease(q / .20) ; fa = np.exp(-max(0, q - .30) * 2.6); a, b = v2(-205, 46), v2(150, -120); shake(3 * (q < .5)); sky_(c, V, T, .25 * fa); town(c, V, T, .25 * fa, tower=-20, ys=-70); under_him(c, V, tuple(b + (28, -20)), .52, T, 190, 400); ridge(c, V, T, x1=-52); vo(c, V, -80, 1, dict(P(), **bowp(-36, .0, (1, 62), False), hip=(-2, 41), nf=(15, 0), ff=(-15, 0), lean=4 - 7 * sm_(.1, .4, q), head=8, look=(.7, -.8), mood='scared', blink=0, wind=.4 + .5 * fa), T)
    a_, b_ = v2(*V.at(a)), v2(*V.at(b)); v = unit(b_ - a_); n = v2(-v[1], v[0]); L = np.hypot(*(b_ - a_)); pu = k * (1 - ease((q - .75) / .7))
    with world(c, V, -205) as p: t = q; c.save(); c.translate(17 + 3 * t, 53 - 60 * t * t); lamp_(p, T); c.restore(); c.save(); c.translate(1 - 12 * t, 90 + 26 * t - 60 * t * t); c.rotate(float(-50 * t)); kasa(p, 1); c.restore()
    with big(c) as p:
        for x, y, g, e in np.vstack([R2, R2[:, ::-1]]):   # rain that has to go round it
            Y = (y * 330 + T * 90 + 60 * q) % 330 - 30; X = (x * 560 - Y * .16) % 560 - 40; o = v2(X, Y); s = (o - a_) @ v; h = (o - a_) @ n; near = np.exp(-(h / 34) ** 2) * (0 < s < L * k) * pu; o = o + n * np.sign(h) * 40 * near; p.fill(p.tube([o, o + (-1.6, 10 * (1 - near))] if near < .3 else [o - n * np.sign(h) * 7 * near, o], (.4, .8 + near)), (214, 234, 255), .55 + .4 * near)
        for w, col, al in ((15, (255, 150, 50), .5), (7, (255, 216, 120), .9)): FX.plus(p, p.path([a_, a_ + v * L * k * .5 + n * w * fa, a_ + v * L * k, a_ + v * L * k * .5 - n * w * fa], 0), col, al * fa, 5)
        p.fill(p.path([a_, a_ + v * L * k * .5 + n * 3.4 * fa, a_ + v * L * k, a_ + v * L * k * .5 - n * 3.4 * fa], 0), (255, 255, 240), min(1, 1.4 * fa)); k >= .99 and FX.ring(p, *b_, 90, (q - .2) / .6, .4, FX.LIGHT, .1)
def side(c, V, T, f=0.):   # the yard and that window, seen along the wall
    sky_(c, V, T, f); G = V.at((0, 0))[1]
    with lit(c, NITE, G - 120 * V.s, G + 40 * V.s), world(c, V, -260, 240) as p: roof_(p, 150, 60, 60, M['tile2'], i=1); roof_(p, 90, 40, 34, M['tile2'], i=5)
    with big(c) as p: grad(c, (-60, V.at((0, 0), 420)[1], 540, 340), ('24386a', '1c2c58', '101a3c')); [p.stroke([(X - 9 * r[2] * V.s, Y), (X + 9 * r[2] * V.s, Y)], .7, (130, 164, 230), .5, 0) for r in R2[:50] for X, Y in (V.at((600 * r[0] - 400, 0), 200 * r[1] - 50),)]
    with world(c, V) as p:
        q = p.path([(56, 80), (56, 24), (-190, -6), (-60, 2)], 0); FX.plus(p, p.path([(57, 82), (57, 22), (-150, -14), (-120, 40)], 0), (255, 160, 70), .20, 3); p.glow(57, 50, 90, (255, 170, 80), .6)
    with lit(c, NITE, G - 150 * V.s, G), world(c, V) as p:
        p.part(p.path([(60, -10), (60, 130), (300, 130), (300, -10)], 0), 'beam', 3, 1); [p.stroke([(x, 0), (x, 130)], .6, M['beam'][0], 1, 0) for x in range(70, 300, 9)]; p.part(p.path([(24, 104), (30, 98), (300, 116), (300, 190), (90, 150), (40, 114)], 0), 'tile', 4, 1.2); [p.stroke([(x, 100 + .067 * (x - 30)), (x + 26, 128 + .3 * (x - 30))], 2.2, M['tile'][0], .8, 0) for x in range(36, 200, 9)]; [p.part(p.path([(53, y), (53, y + 5), (64, y + 5), (64, y)], 0), 'beam', 1, .6) for y in (17, 82)]; p.part(p.path([(56, -4), (56, 8), (300, 8), (300, -4)], 0), 'stone_', 2, 1)
    with world(c, V) as p: p.fill(p.path([(56.5, 22), (56.5, 82), (60, 82), (60, 22)], 0), (255, 236, 170)); [p.stroke([(55.8, y), (60, y)], .9, M['beam'][0], 1, 0) for y in (37, 52, 67)]; p.glow(58, 50, 22, (255, 220, 140), .7)
AR = dict(ang=-17)
HOLDA = lambda p, t, w: A2(p, (-25, 0), (20, 0), 1.)
CR = P(hip=(0, 23), lean=17, nf=(17, 0), ff=(-19, 0), nh=(31, 45), fh=(-16, 26), prop=None)
def r_there(c, u, q, T):   # and he is simply there. The arrow stopped a finger's width from the pane. The rain comes back late
    j = np.exp(-q * 7); shake(4 * j); z_ = ease((q - .5) / 1.6); V = aim(lerp(8, 26, z_), lerp(42, 44, z_), lerp(1.75, 2.5, z_)); side(c, V, T, .8 * np.exp(-q * 6))
    with big(c) as p: rubble.crater(p, V, 2, q + .06, 74, 4, -6, 0, .35, COLD_); under_(c, V, 2, 0, 34, .5)
    da(c, V, 2, 1, dict(CR, hip=(0, 23 - 3 * j), hold=HOLDA, look=(.9, .1), mood='hate', blink=0, wind=.9 * np.exp(-q * 2.2) + .05, head=-4, **AR), T, seals=5, hat_=0)
    with big(c) as p: rubble.chunks(p, V, 0, 4, q + .05, 13, 6, .5, 3.4, COLD_, 40., 0); FX.ring(p, *V.at((2, 2)), 95 * V.s, q / .7, .22, FX.LIGHT, .09); splash(p, *V.at((-30, 2)), q * .6, 60, 26, 3); splash(p, *V.at((34, 2)), q * .6, 50, 18, 4); q < .3 and FX.plus(p, p.path([V.at((-190, 190)), V.at((-6, 30)), V.at((8, 26)), V.at((-170, 200))], 0), (255, 200, 110), .8 * (1 - q / .3), 5)
    if q > 1.25:   # one drop, ten, all
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-99, -99, 2400, float(min(1, (q - 1.25) / .35) * 1200 - 60))); rain(c, V, T); c.restore()
def r_inside(c, u, q, T):   # RUNA looks up from the bowl. On the paper there is only a shadow
    f = .55 + .45 * flash(q, .35) + .3 * np.exp(-q * 5); k = sm_(.45, .8, q); V = aim(-4 + 3 * u, 44, 2.1 + .12 * ease(u))
    with lit(c, HALL_ if 'HALL_' in globals() else PL.HALL_, 0, 270), world(c, V) as p: p.fill(p.path([(-300, -60), (-300, 200), (300, 200), (300, -60)], 0), (126, 84, 66)); [p.stroke([(-300, y), (300, y)], .6, (84, 50, 48), 1, 0) for y in (14, 100)]; p.fill(p.path([(-300, -60), (-300, 3), (300, 3), (300, -60)], 0), (150, 116, 70)); [p.stroke([(x, 3), (x * 1.5, -60)], .8, (92, 66, 50), 1, 0) for x in range(-280, 300, 40)]; [p.part(p.path([(x - 5, 3), (x - 5, 200), (x + 5, 200), (x + 5, 3)], 0), 'beam', 2.4, .8) for x in (-150, -26, 96, 200)]; p.part(p.path([(-116, 74), (-116, 78), (-66, 78), (-66, 74)], 0), 'beam', 1, .6); [bowl(p, x, 78, .85, m, 1) for x, m in ((-103, 'jade'), (-79, 'milk'))]
    with world(c, V) as p: w = p.path([(-20, 16), (-20, 92), (90, 92), (90, 16)], 0); p.stroke(w, 5, M['beam'][0]); p.stroke(w, 3.4, M['beam'][2]); p.fill(w, mix_((92, 112, 170), (232, 240, 255), f)); p.glow(30, 50, 70, (190, 214, 255), .4 * f)
    a, b = V.at((-20, 92)), V.at((90, 16)); c.save(); c.clipRect(skia.Rect.MakeLTRB(a[0] * 4, a[1] * 4, b[0] * 4, b[1] * 4)); c.saveLayer(None, skia.Paint(Alphaf=float(.55 + .35 * f), ColorFilter=skia.ColorFilters.Blend(C4((20, 22, 56)), skia.BlendMode.kSrcIn), ImageFilter=skia.ImageFilters.Blur(5, 5))); da(c, up(V, 2), 60, -1, dict(CR, hold=HOLDA, ang=-17, head=-4), T, seals=5, hat_=0); c.restore(); c.restore()
    with world(c, V) as p: [p.stroke([(x, 16), (x, 92)], 1.2, M['beam'][1], 1, 0) for x in (7.5, 35, 62.5)]; [p.stroke([(-20, y), (90, y)], 1.2, M['beam'][1], 1, 0) for y in (35, 54, 73)]
    with world(c, V) as p: p.part(p.path([(-68, 1), (-70, 5), (-67, 9.5), (-52, 10.5), (-37, 9.5), (-34, 5), (-36, 1)], 1), 'red', 2, .8); p.stroke([(-69, 5), (-52, 6), (-35, 5)], .7, M['red'][0])
    who(c, V, 'runa', -52, 1, dict(SIT, hip=(0, 14), nf=(17, 0), ff=(21, 0), nh=(15, 33), fh=(24, 34), lean=lerp(12, 2, k), head=lerp(10, -9, k), look=(.6, -.8) if q < .5 else (.9, .3), mood='calm' if q < .5 else 'unsure', blink=.62 < q < .70, wind=0), T, 0, (((255, 220, 150), .14), ((60, 40, 90), .06), ((60, 26, 60), .30)), .3, hold=inhand((19.4, 34)))
    with world(c, V) as p: p.part(p.tube([(-92, 3), (-92, 34)], (1.6, 1.2)), 'beam', .8, .4); p.part(p.path([(-99, 33), (-97, 48), (-87, 48), (-85, 33)], 0), ((110, 50, 24), (250, 180, 90), (255, 226, 150), (255, 250, 220)), 1.6, .8); p.glow(-92, 42, 90, (255, 180, 80), .6)
def r_face(c, u, q, T):   # his face. The first time since the prison
    with big(c) as p: rad(c, 330, 150, 380, ('8a5a3c', '3c3a5c', '16234c', '060a1e'), [0, .25, .6, 1.])
    rain(c, View(0, 0, 1), T); e = ease((q - .55) / .5); sh = .35 * np.sin(q * 47) * e; f = flash(q, 1.15); face(c, 'dain', sh, 3 - 3 * u, 1.10 + .09 * ease(u), PL_DIM(f), (255, 180, 96), mend=1., **(dict(lid=.3, brow=-.6, mouth=0) if q < .5 else dict(lid=.6, brow=-1.3, mouth=0, power=round(float(e), 1))))
    with big(c) as p:   # water runs over it and he does not blink
        for i, (x, y, v, g) in enumerate(((176, 60, 34, .1), (194, 44, 34, .5), (229, 52, 40, .8), (250, 48, 60, .3), (286, 70, 38, .65), (246, 120, 30, .2), (190, 128, 36, .9), (222, 158, 40, .45), (276, 156, 34, .05))):
            t = (q * .55 + g) % 1.25; X = x + 2.4 * np.sin(t * 7 + i); Y = y + v * 2.2 * ease(t / 1.1); t < 1.1 and (p.stroke([(x + 2.4 * np.sin(s * 7 + i), y + v * 2.2 * ease(s / 1.1)) for s in np.linspace(max(0, t - .3), t, 6)], 1.1, (190, 214, 255), .45), p.dot(X, Y, 1.7, (150, 180, 236), .9), p.dot(X - .4, Y - .5, .7, (255, 255, 255)))
    rain(c, View(0, 0, 1), T + 3)
PL_DIM = lambda f: DIM(.30 - .15 * f, .50 - .3 * f, (6, 8, 26))
_L67, _L68 = d_(67), d_(68)
SHOTS_ = [('ridge', 3.6, r_ridge), ('lamp', 2.3, r_lamp), ('leaf', 2.4, r_leaf), ('ear', 1.8, r_ear), ('shoulder', 1.7, r_shoulder), ('back', 2.7, r_back), ('ankle', 2.0, r_ankle), ('gap', 1.8, r_gap), ('fan', 3.6, r_fan), ('eyes', 2.5, r_eyes), ('hat', 3.5, r_hat), ('run', 2.4, r_run), ('three', 2.4, r_three), ('shadow', 2.8, r_shadow), ('dust', 1.7 + _L67 + .2, r_dust), ('hear', .35 + _L68 + .5, r_hear), ('turn', 2.3, r_turn), ('window', 1.9, r_window), ('loose', 2.1, r_loose), ('seal', 1.25, r_seal), ('stripe', 1.3, r_stripe), ('there', 2.7, r_there), ('inside', 2.3, r_inside), ('face', 3.2, r_face)]
SAY_ = [('dust', 1.7, 67), ('hear', .35, 68)]
_ST = lambda n, a, b, v=47.: [(n, round(t, 2), 'a boot on wet tile, soft') for t in np.arange(a, b, 25.5 / v)]   # one foot every half turn of the walk
CUES_ = [('ridge', 0., 'heavy rain on roof tiles, wide, water running in the gutters, until the end of "seal"; far thunder, very low'), *_ST('ridge', .25, 3.5), ('ridge', .4, 'the paper lantern creaks on its string, small'),
         *_ST('lamp', .2, 1.0), ('lamp', .80, 'an arrow, short hiss'), ('lamp', .95, 'thock: it goes through paper into the post, wood hums after it'), ('lamp', 1.0, 'a flame goes out, pff'),
         ('leaf', .55, 'lightning, dry crack; for a blink somebody is there'), ('leaf', .75, 'a gust with leaves in it, like a whisper'), ('leaf', 1.35, 'second lightning, thunder rolls on under it: nobody'),
         ('ear', .82, 'an arrow close by the ear, fffft from far to near, a little air after it'), ('ear', .2, 'a boot on wet tile, soft'), ('ear', 1.5, 'a boot on wet tile, soft'),
         ('shoulder', .80, 'an arrow passes right'), ('shoulder', .96, 'an arrow passes left'), ('shoulder', .62, 'cloth turns'),
         ('back', .30, 'cloth and leather, he goes down'), ('back', .92, 'straw brushes a tile'), ('back', 1.02, 'an arrow right over him, long'), ('back', 1.22, 'a second one, higher'), ('back', 2.15, 'he is up again; one drop falls from the hat'),
         ('ankle', .42, 'a small push off'), ('ankle', .72, 'an arrow low over the tiles, it scratches'), ('ankle', 1.02, 'a boot lands and slides on wet tiles, .7 s, water sprays'),
         ('gap', .84, 'an arrow through cloth and air, dull, very near'), ('gap', .9, 'the lantern string creaks'),
         ('fan', .0, 'the rain slows down, everything lower and wider, until the end of the shot'), *[('fan', t, 'a slow arrow, deep hum passing, %s' % s) for t, s in ((1.15, 'right'), (1.55, 'left'), (1.95, 'low right'), (2.35, 'left'), (2.75, 'high right'))], ('fan', .6, 'a long turn of cloth'),
         *[('eyes', t, 'an arrow straight at us, %s' % s) for t, s in ((.55, 'past the right'), (.95, 'past the left'), (1.35, 'past the right'), (1.72, 'past the left'), (2.05, 'past the right'))], *[('eyes', round(t - .42, 2), 'leaves, and a bowstring somewhere else') for t in (.95, 1.35, 1.72, 2.05)], ('eyes', 1.28, 'lightning, thunder right on it'),
         ('hat', .28, 'the straw hat comes off'), ('hat', .74, 'tock: an arrow stuck in straw. Funny, dry'), ('hat', 1.5, 'the arrow is pulled out, slides away'), ('hat', 2.0, 'nothing: he looks at the hole'), ('hat', 3.0, 'the hat goes on again'), ('hat', 3.35, 'one drop through the hole, plip'),
         *[('run', round(t, 2), 'quick light boots on tiles') for t in np.arange(.1, .85, .21)], ('run', .85, 'he jumps, cape'), ('run', 1.32, 'bowstring in the air'), ('run', 1.75, 'he lands, two tiles rattle'), ('run', 1.98, 'quick light boots on tiles'), ('run', 2.2, 'quick light boots on tiles'),
         *[('three', round(a + .8 * (b - a), 2), 'bowstring' + (', three arrows at once' if i in (1, 3, 5) else '') + (', faster' if i > 1 else '')) for i, (a, b) in enumerate(zip((.0, .62, 1.08, 1.42, 1.68, 1.90, 2.10), (.62, 1.08, 1.42, 1.68, 1.90, 2.10, 2.40)))], ('three', 1.5, 'lightning'), ('three', 1.6, 'his breath, too quick'),
         ('shadow', .1, 'the rain steps back. Slow boots, each a little nearer and heavier: .1, .65, 1.2, 1.75, 2.3'), ('shadow', 1.4, 'he turns round, breath stops'), ('shadow', 1.8, 'a low note grows'),
         ('dust', .30, 'lightning, close, white'), ('dust', .62, 'and again'), ('dust', .9, 'long thunder, goes under the voice'), ('dust', 1.1, 'a bowstring held too long, it creaks'), ('hear', .1, 'rain on straw, close and calm'),
         ('turn', .3, 'the bow trembles, wood ticks'), ('turn', .78, 'he turns, boots scrape'), ('turn', 1.7, 'the string creaks further back'), ('window', .1, 'warm and small: a brush on a bowl, water drips from the eaves'),
         ('loose', .42, 'bowstring, alone, very clear'), ('loose', .55, 'the rain almost stops, single drops; the arrow sings, long and high'),
         ('seal', .12, 'paper catches fire, hiss in the rain'), ('seal', .5, 'the fire roars up'), ('seal', .95, 'gone; one heartbeat, deep'), ('seal', 1.12, 'everything is sucked in, silence for a blink'),
         ('stripe', .02, 'a crack of air from top left to down right, light tearing through rain'), ('stripe', .20, 'far below: one heavy blow'), ('stripe', .6, 'no rain at all; the lantern falls, its string flutters'),
         ('there', .0, 'the ground breaks, stones and water jump'), ('there', .15, 'an arrow shaft hums in a fist, and stops'), ('there', .45, 'stones roll out. Silence'), ('there', 1.25, 'first one drop, then ten, then the whole rain comes back'),
         ('inside', .05, 'the rain from indoors, dull; the flame of the lamp'), ('inside', .35, 'far lightning behind paper'), ('inside', .5, 'she holds her breath, the bowl touches wood, tk'),
         ('face', .0, 'rain, close, on skin'), ('face', .55, 'a low string under everything: the note from the prison'), ('face', 1.15, 'lightning without thunder'), ('face', 2.3, 'under the ground: one knock')]
if __name__ == '__main__':
    N_ = {n: l for n, l, _ in SHOTS_}; L_ = sum(N_.values()); assert len(N_) == len(SHOTS_) and all(n in N_ and 0 <= t < N_[n] for n, t, _ in CUES_), [x for x in CUES_ if not (x[0] in N_ and 0 <= x[1] < N_[x[0]])]
    assert all(t + d_(i) <= N_[n] + .01 for n, t, i in SAY_), 'a line is longer than its shot'; assert 52 <= L_ <= 64, L_
    assert abs(S_(0.)) < 1e-9 and S_(-.5) < S_(-.1) < 0 < S_(.1) < S_(.5); print('ok', round(L_, 2), 's,', len(SHOTS_), 'shots,', len(CUES_), 'cues')
