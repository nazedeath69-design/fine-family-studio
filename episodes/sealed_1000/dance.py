# "The dance", 12:00 of SCRIPT_3.md: the fight nobody sees. SERIS throws fire over the wall, DAIN makes a dance step out of every parry, and RUNA never misses a beat. Five seals, then four.
#   f(c, u, q, T) as everywhere. A waltz: one beat is .6 s, a bar 1.8 s, beat one is the first picture of n_first. Every shot is a whole number of bars, every blow lies on a beat: t(3) = the fourth beat of the shot.
#   Place, bride and groom come from feast.py.   python3 dance.py = self-check
from feast import *
import contextlib
BEAT, BAR = .6, 1.8
t = lambda n: n * BEAT
AN.MOOD.update(puffed=(0, -.5, 1.1, 'open', 'flush'), chin=(1.05, -.6, 1.1, 'line', 'flush'), far=(.62, -.35, .2, 'line'), lost=(.95, -1.1, .4, 'frown'), burn_=(1.0, -.5, -.2, 'clench', 'tear'))
SMOKE = tuple(hx(z) for z in '2a2440 5e5678 a096b4 e4dcea'.split()); EMBER = ((70, 14, 24), (176, 44, 30), (240, 110, 40), (255, 206, 120))
def bx(*X): return lambda q: (lambda n: lerp(X[min(int(n), len(X) - 1)], X[min(int(n) + 1, len(X) - 1)], ease(n - int(n))))(max(0., q / BEAT))   # where he is on every beat
# ---- two people, one frame. th = how far the pair has turned (0: he is on the left, pi: on the right). Hands are points in the yard, so that both hold the same one
THIN = .58   # nobody gets thinner than this in a turn
def side_(s, th): a = np.cos(th); return s * a, (1 if a * s < 0 else -1), max(THIN, abs(a)), float(np.degrees(np.arccos(max(THIN, abs(a)))))
def feet_(x_, d, cy, q, first, HT):   # a foot lands on its beat and stays where it is until it is its turn again
    o = {}; n = q / BEAT
    for k, name, off in ((first, 'ff', 7.), (1 - first, 'nf', -7.)):
        j = 2 * np.floor((n - k) / 2) + k; P = [(lambda r: r[0] + r[1] * off * r[2])(x_(max(0, i * BEAT))) for i in (j, j + 2)]; u = ease(np.clip((n - j - 1.35) / .65, 0, 1)); w = lerp(*P, u); x = x_(q)[0]; o[name] = (float(np.clip((w - x) * d / cy / HT, off - 13, off + 13)), 4. * np.sin(np.pi * u))
    return o
def duet(c, V, T, q, X=lambda q: 0., th=lambda q: 0., H=lambda q: (0, 66), g=lambda q: {}, b=lambda q: {}, gap=lambda q: 15., free='', front='b', rise=1., bd=None, z=0., over=None):
    """g, b: what his and her pose say beyond the steps; hands as W=(x, y) in the yard under 'hold' (the joined ones), 'gf', 'bf' (the free ones). front = who stands nearer"""
    beat = (q / BEAT) % 3; hy = 43. + rise * 2.4 * np.sin(np.pi * np.clip((beat - .4) / 2.5, 0, 1)); out = {}
    for w, s, body, HT in (('g', -1, 'dain', AN.BUILD['dain'][0]), ('b', 1, 'runa', AN.BUILD['runa'][0])):
        def x_(q_, s=s, w=w): a, d, cy, yaw = side_(s, th(q_)); e = (g if w == 'g' else b)(q_); d = e.get('d', d); return X(q_) + a * gap(q_) + e.get('dx', 0.), d, cy
        x, d, cy = x_(q); out[w] = [x, d, cy, side_(s, th(q))[3], HT, feet_(x_, d, cy, q, 0 if w == 'g' else 1, HT)]
    xg, dg = out['g'][:2]; xb, db = out['b'][:2]; h = H(q)
    for w in (('g', 'b') if front == 'b' else ('b', 'g')):
        x, d, cy, yaw, HT, F = out[w]; e = dict((g if w == 'g' else b)(q)); e.pop('d', 0); e.pop('dx', 0); spin = e.pop('spin', None)
        if spin is not None: a = np.cos(np.radians(spin)); cy = np.copysign(max(THIN, abs(a)), a); yaw = float(np.degrees(np.arccos(cy))) * (1 if spin % 360 < 180 else -1) % 360
        p = {**P(), 'prop': None, 'hip': (0, hy), 'lean': 1, 'wind': .12, 'blink': blink(T, 1 if w == 'g' else 6), **F, 'yaw': yaw, 'look': (.7, 0), 'mood': 'calm'}; W1 = e.pop('near', h); W2 = e.pop('far', (xb + 4 * (1 if xb > xg else -1), 60) if w == 'g' else (xg - 1 * dg, 70)); air = e.pop('air', 0.); p.update(e)
        if air: p['hip'] = (p['hip'][0], p['hip'][1] + air); p.update(nf=(e.get('nf', p['nf'])[0], e.get('nf', (0, 0))[1] + air), ff=(e.get('ff', p['ff'])[0], e.get('ff', (0, 0))[1] + air))
        for n, W in (('nh', W1), ('fh', W2)): n in e or p.update({n: (float(((W[0] - x) * d / HT - p['hip'][0]) / cy + p['hip'][0]), float(W[1] / HT))})
        (groom if w == 'g' else bride)(c, V, x, d, p, T, z); over and w == over[0] and over[1]()
    return xg, xb
# ---- the fires, each its own shape; flat colours with a hard edge. X, Y in the picture, s = size
def lay(p, f, cols=FX.FIRE): [p.fill(f(k), col) for k, col in zip((1., .78, .54, .30), cols)]
def bird(p, X, Y, s, a, T):   # the first: wings, a neck, three long feathers
    c = p.c; w = np.sin(T * 17); p.glow(X, Y, 3.6 * s, FX.FIRE[1], .55); c.save(); c.translate(float(X), float(Y)); c.rotate(float(a)); c.scale(float(s / 10), float(s / 10))
    for k, col in zip((1., .74, .44), FX.FIRE):
        for e in (-1, 1): r = e * (10 + 9 * w * e if e < 0 else 9 - 8 * w); p.fill(p.path([(5 * k, 0), (1, r * .7 * k), (-5, r * 1.6 * k), (-6 - 4 * k, r * 1.9 * k), (-8, r * 1.25 * k), (-12 * k - 2, r * 1.3 * k), (-10, r * .7 * k), (-13 * k - 2, r * .5 * k), (-6, 0)]), col)
        [p.fill(p.tube([(-4, 0), (-13, e * 2.4 + 1.4 * np.sin(T * 14 + e)), (-22 * (.6 + .4 * k), e * 4.6 + 3 * np.sin(T * 14 - 1 + e)), (-31 * (.5 + .5 * k), e * 5 + 4 * np.sin(T * 14 - 2 + e))], (2.2 * k, 1.9 * k, 1.5 * k, .3)), col) for e in (-1.4, 0, 1.4)]
        p.fill(p.path([(14 * k + 1, .6), (10 * k, -1.8 * k), (6, -3.4 * k), (-6, -3.6 * k), (-9, 0), (-6, 3.6 * k), (6, 3 * k), (9 * k, 1.8 * k)], 1), col)
    p.dot(8.4, -1., .8, FX.FIRE[0]); c.restore()
def ribbon(p, f, a, b, s, T): U_ = np.linspace(a, b, 15); L = [v2(*f(u)) + (0, s * .55 * np.sin(9 * u - T * 13) * (i / 14 if i < 13 else .9)) for i, u in enumerate(U_[::-1])]; p.glow(*L[0], 3 * s, FX.FIRE[1], .5); [p.fill(p.tube(L, [s * k * (.36 + .30 * np.sin(i * 1.4 - T * 16)) * (1 - i / 15) ** .6 * (.55 if i == 0 else 1) for i in range(15)]), col) for k, col in zip((1.25, .95, .62, .3), FX.FIRE)]   # from its head at b back to a
def wheel(p, X, Y, r, rot):   # a ring with teeth, it rolls
    p.glow(X, Y, 2.6 * r, FX.FIRE[1], .5)
    for k, col in zip((1., .74, .46), FX.FIRE): [p.fill(p.tube([v2(X, Y) + A(rot + i * 45 + a) * r * e for a, e in ((-6, .66), (8, .92), (26, .96 + .20 * k), (50, .98 + .36 * k + .08 * np.sin(rot + 3 * i)))], (r * .30 * k, r * .27 * k, r * .16 * k, .2)), col) for i in range(8)]
    [p.stroke([v2(X, Y) + A(z) * r * .68 for z in range(0, 361, 15)], r * w, col, 1, 0) for w, col in ((.40, FX.FIRE[0]), (.26, FX.FIRE[1]), (.12, FX.FIRE[3]))]
def swarm(p, a, b, k, s, T, n=11, seed=2):   # many small ones, each on its own way, all there at the same moment
    a, b = v2(*a), v2(*b); d = b - a; m = v2(-d[1], d[0]) / max(1, np.hypot(*d))
    for i, (e, f, g_) in enumerate(R_(seed).uniform(0, 1, (n, 3))):
        z = lambda v: a + d * v ** (1 + .5 * f) + m * (np.sin(np.pi * v) * (e - .5) * 90 + 5 * np.sin(v * 14 + 9 * g_) * (1 - v)); h, o = z(k), z(max(0, k - .07)); u = unit(h - o + (1e-3, 0)); r = s * (.6 + .7 * g_); [p.fill(p.path([h + u * r * l, h + v2(-u[1], u[0]) * r * .7 * l, h - u * r * 3.4 * l, h - v2(-u[1], u[0]) * r * .7 * l], 1), col) for l, col in ((1., FX.FIRE[0]), (.76, FX.FIRE[1]), (.42, FX.FIRE[3]))]
def poof(p, X, Y, r, a, seed=1, dx=.2):   # fire that has become a puff
    if 0 < a < 1: FX.puffs(p, X, Y, r, a, 8, seed, dx, .55, SMOKE, flat=.8, size=.34); a < .35 and FX.sparks(p, X, Y, r * 1.2, a / .35, 10, seed, cols=EMBER)
def sun_(p, X, Y, r, T):   # cut out of paper: three rings of teeth that turn against each other, a white middle
    p.glow(X, Y, 3.2 * r, (255, 150, 60), .6)
    for k, col, n, w in ((1.28, FX.FIRE[0], 18, 9), (1.13, FX.FIRE[1], 15, -14), (.98, FX.FIRE[2], 13, 20)): p.fill(p.path([v2(X, Y) + A(360 * (i + (.5 if j else 0)) / n + w * T) * r * (k * (1 + .05 * np.sin(7 * i + 9 * T)) if j else k * .86) for i in range(n) for j in (0, 1)]), col)
    p.dot(X, Y, r * .74, FX.FIRE[3]); p.dot(X - r * .05, Y - r * .05, r * .58, (255, 255, 244))
def ring_o(p, X, Y, r, a, T): L = [v2(X + r * np.cos(z) * (1 + .04 * np.sin(3 * z + T)), Y + r * .42 * np.sin(z) * (1 + .06 * np.sin(2 * z - T))) for z in np.linspace(0, 2 * np.pi, 41)]; [p.stroke(L, r * w, col, a, 0) for w, col in ((.30, SMOKE[1]), (.20, SMOKE[2]), (.07, SMOKE[3]))]   # one ring of smoke
def omen(p, X, Y, a, T, n=18):   # a fire shows itself before it comes: its light and its sparks run ahead of it. X, Y = the edge it comes from
    if a > .02: u = unit(v2(240, 140) - (X, Y)); [p.glow(X, Y, r * a, col, a) for r, col in ((230, (255, 70, 30)), (120, (230, 70, 20)), (50, (200, 90, 30)))]; [p.dot(*(v2(X, Y) + u * 170 * z * (.4 + g_) * a + v2(-u[1], u[0]) * 150 * (e - .5) * (z + .3) + (0, 6 * np.sin(9 * z + 7 * e))), (1.6 + 2.4 * g_) * (1 - z) * a, FX.FIRE[2 + (i % 2)]) for i, (e, d, g_) in enumerate(R_(11).uniform(0, 1, (n, 3))) for z in [(T * 1.5 + d) % 1]]
def yard(c, V, T, r, **k):   # the wedding, out of focus when we are near the two
    if r: 
        with soft(c, r): place(c, V, T, **k)
    else: place(c, V, T, **k)
def warm(c, a, col=(255, 150, 60)): a > .01 and c.drawColor(C4(col, float(a)), skia.BlendMode.kSoftLight)
def dark(c, a): a > .01 and c.drawColor(C4((8, 9, 34), float(a)))
# ---- the wall by the gate, seen from the yard: only for her
RED_ = (((255, 170, 90), .20), ((120, 40, 60), .14), ((24, 16, 60), .40)); SUN_ = (((255, 220, 130), .34), ((160, 50, 50), .14), ((40, 16, 60), .45)); BACK_ = (((120, 90, 160), .10), ((30, 16, 60), .45), ((12, 8, 40), .62))
__import__('places').RIM.update({RED_: (176, 150, 232), SUN_: (255, 206, 120), BACK_: (255, 160, 84)})
def wall(c, V, T, li=0.):
    with big(c): grad(c, (-60, -60, 540, 330), ('070a26', '141a48', '34306c', '6a3f68'), [0, .4, .75, 1])
    x_ = lambda x: 240 + (x - V.cx) * V.s; Y = V.at((0, 0))[1]
    with big(c) as p:
        [p.dot((x * 520 - V.cx * .3) % 500 - 10, y * 190, .5 + .7 * r, (206, 220, 255), .35 + .5 * r) for x, y, r in R_(4).uniform(0, 1, (46, 3))]; li and p.glow(240, 40, 330, (255, 120, 50), .55 * li)
        s = V.s; q_ = p.path([(-20, Y + 13 * s), (500, Y + 13 * s), (500, 340), (-20, 340)], 0); p.part(q_, tuple(hx(z) for z in '2a1626 6c3a40 96584c c88a5c'.split()), 5, 1); p.part(p.path([(-20, Y + 1), (500, Y + 1), (500, Y + 14 * s), (-20, Y + 14 * s)], 0), 'tile2', 3, 1)
        for i in range(-24, 24): x = x_(i * 13); -20 < x < 500 and (p.part(p.tube([(x, Y + 2 * s), (x, Y + 13 * s)], (2.6 * s, 2.9 * s)), 'tile2', 1.6, .6), p.part(p.path([v2(x, Y + 13.6 * s) + A(a) * 3.4 * s for a in range(0, 360, 40)], 1), 'tile2', 1.2, .5))
        p.part(p.tube([(-20, Y + .5 * s), (500, Y + .5 * s)], (2.7 * s, 2.7 * s)), 'tile2', 1.8, .7); p.glow(240, 330, 260, (255, 170, 80), .35)
SR.person('cinder', 'orange', AN.BACK['seris'], AN.FRONT['seris'], AN.IRIS['seris'], AN.BUILD['seris'], dict(AN.WEAR['seris'], col='wine'), 0, 0, None)   # Seris without her hat: it would not go under a hood
def seris(c, V, x, d, p, T, hood=1, tone=RED_): AN.CLOAK['cinder'] = SR.CL_; one_(c, V, 'cinder', x, d, {**P(), 'blink': blink(T, 9), **p, **(dict(over=SR.ragged) if hood else {}), 'prop': None}, T, 0, tone, 0)
# ---- 1: stiff steps. She leads, he counts his feet. She lifts his chin
CHIN = t(7)
def n_first(c, u, q, T):
    V, r = (aim(-4, 56, 1.32 + .05 * q, 138), 0) if q < t(3) else (aim(1 - 2 * q, 17, 3.3, 158), 7) if q < t(6) else (aim(3, 70, 2.55 + .1 * (q - t(6)), 136), 6); yard(c, V, T, r); k = sm_(CHIN - .35, CHIN, q) * (1 - sm_(t(8), t(8.5), q)); X = bx(-8, -4, 2, 5, 3, -1, -1, 1, 5, 9); n = q / BEAT; jerk = np.exp(-4 * (n % 1)); up_ = sm_(CHIN - .1, CHIN + .35, q)
    f = X(q) - 15 + 11, 77.; duet(c, V, T, q, X, H=lambda q: (X(q), 66 + 1.5 * jerk * (1 - up_)), rise=.4 + .6 * up_,
        g=lambda q: dict(lean=lerp(5, 1, up_), head=lerp(15, 0, up_) + 2 * jerk * (1 - up_), look=(.5, -1) if up_ < .4 else (.8, 0), mood='worry' if q < t(4) else 'strain' if q < CHIN - .1 else 'chin' if q < t(8) else 'soft'), b=lambda q: dict(lean=0, head=-3, look=(.6, -.7) if t(1) < q < t(3) else (.8, .35), mood='glad' if q < t(3) else 'smile' if q < t(8) else 'joy', **(dict(far=tuple(lerp(v2(X(q) - 16, 70), v2(*f), k))) if k else {})))
THROW = t(2)
def n_wall(c, u, q, T):   # on the wall by the gate stands somebody who was not invited
    V = aim(-8, 52, 2.05 + .12 * u, 130); b = sm_(.1, t(1), q); f = q - THROW; wall(c, V, T, .5 * b * (f < .1)); p = sq([(0, dict(hip=(0, 45), lean=5, head=8, nf=(-9, 0), ff=(10, 0), nh=(13, 58), fh=(-6, 44), look=(.8, -.6), wind=.35, mood='grim')), (t(1), dict(nh=(15, 66))), (THROW - .22, dict(hip=(-4, 43), lean=-9, nh=(-25, 47), twist=-.8)), (THROW, dict(hip=(6, 42), lean=17, nh=(33, 70), twist=.8, mood='strain'), 1), (THROW + .3, dict(nh=(30, 60), lean=14)), (9, {})], q); seris(c, V, 10, -1, p, T); h = v2(10 - p['nh'][0] - 2, p['nh'][1] + 4)
    with big(c) as p_:
        X, Y = V.at(h)
        if f < 0: r = 9 * V.s * b * (1 + .1 * np.sin(T * 30)); p_.glow(X, Y, 5 * r, FX.FIRE[1], .8); lay(p_, lambda k: p_.path([(X + r * k * a, Y - r * k * e) for a, e in ((-.6, 0), (-.7, .7), (-.35, 1.2 + .2 * np.sin(T * 22)), (0, 2.2 + .3 * np.sin(T * 27)), (.3, 1.3), (.7, .8 + .2 * np.sin(T * 25)), (.6, 0), (0, -.45))], 1))
        else: bird(p_, X - 430 * f, Y + 40 * f + 160 * f * f, 13 + 34 * f, 172, T)
        f > 0 and FX.sparks(p_, X, Y, 60, f / .35, 10, 3, ang=170, spread=50)
# ---- 2: he turns his bride, and his sleeve is in the way of a bird
PUT = t(4)
def n_bird(c, u, q, T):   # a bar over her shoulder, a bar with him
    X = bx(0, 2, 4, 5, 4, -2, -8); th = lambda q: np.pi * (sm_(t(2.9), t(3.8), q) + sm_(t(4.8), t(6), q)); far_ = q < t(3); f = np.clip(q / PUT, 0, 1); xg = X(PUT) + 15; W = v2(xg + 27, 72); out = sm_(t(3.3), PUT, q) * (1 - sm_(PUT + .3, PUT + .75, q))
    V = aim(20, 60, .98 + .03 * q, 176) if far_ else aim(14, 62, 1.95, 140); yard(c, V, T, 0 if far_ else 4, flash=.5 * f * (q < PUT))
    duet(c, V, T, q, X, th, front='g' if th(q) > .1 else 'b', H=lambda q: (X(q), 66 + 4 * abs(np.sin(th(q)))), g=lambda q: dict(wind=.1 + .9 * out, lean=1 - 5 * out, look=(.9, .6) if t(2) < q < t(3.3) else (-.9, .3) if q < t(4.4) else (.8, 0), mood='calm' if q < t(2) else 'focus' if q < t(4.6) else 'soft', **(dict(far=tuple(lerp(v2(X(q) - 12 * np.cos(th(q)) * -1, 60), W, out))) if out else {})), b=lambda q: dict(wind=.15 + .5 * np.sin(np.pi * sm_(t(2.7), t(5), q)), mood='joy', look=(.8, .2), head=-3))
    with big(c) as p:
        if far_: z = q / t(3); h, o = (lerp(v2(330, 92), v2(292, 118), k) - (0, 52 * np.sin(np.pi * k)) for k in (z, z + .03)); bird(p, *h, lerp(30, 9, ease(z) ** .7), np.degrees(np.arctan2(*(o - h)[::-1])), T)
        else:
            A_, B_ = v2(500, 10), v2(*V.at(W)); m = lambda k: (1 - k) ** 2 * A_ + 2 * k * (1 - k) * v2(410, 20) + k * k * B_; z = (q - t(3)) / (PUT - t(3)); q < PUT and bird(p, *m(z), 24 - 6 * z, np.degrees(np.arctan2(*(m(z + .03) - m(z))[::-1])), T); poof(p, *B_, 44, (q - PUT) / 1.1, 4, .1)
    warm(c, .30 * f * (q < PUT))
    if far_: z = sm_(0, t(1.5), q); seris(c, aim(0, 74, 3.5, 150), 52, -1, dict(hip=(5, 43), lean=lerp(15, 6, z), nh=tuple(lerp(v2(31, 72), v2(17, 46), z)), fh=(-6, 44), look=(.9, -.5), mood='focus', wind=.5, yaw=0), T, tone=BACK_)
# ---- 3: a dip, and the next one flies over both of them
DIP, OVER, BURST_ = t(2), t(3), t(4)
def n_dip(c, u, q, T):
    X = bx(-10, -6, -6, -6, -6, -6, -6); k = sm_(t(1), DIP, q) * (1 - sm_(t(5), t(6), q)); b = q - BURST_; w = sm_(OVER + .05, BURST_ + .05, q); V = aim(lerp(4, -34, w), lerp(62, 176, w), lerp(1.9, 1.5, w), 140); yard(c, V, T, 3 * (1 - w), flash=max(0, np.exp(-abs(q - OVER) * 5) * .5, .9 * np.exp(-b * 1.8) * (b >= 0))); xg = X(q) - 13; la = 58 * k; xb_ = X(q) + 11
    G = lambda q: dict(hip=(9 * k, 44 - 6 * k), lean=16 * k, head=6 * k, nf=(-15 * k - 7 * (1 - k), 0), ff=(7 + 16 * k, 0), look=(.9, .7) if t(.7) < q < t(1.5) else (.8, -.4 * k), mood='calm' if q < OVER - .1 else 'soft', far=tuple(lerp(v2(X(q) + 11, 60), v2(xg + 9 + 27, 54), k)), near=tuple(lerp(v2(X(q), 66), v2(xb_ + 3, 46), k)))
    Bp = lambda q: dict(dx=-2 * k, hip=(-1 * k, 43 - 5 * k), lean=1 - la, bend=-9 * k, head=-10 * k, nf=(-5 + 2 * k, 0), ff=(7 + 9 * k, 14 * k), look=(.7, .5), mood='joy' if q > OVER - .2 else 'smile', wind=.1, far=tuple(lerp(v2(X(q) - 14, 70), v2(xg + 12, 63), k)), near=tuple(lerp(v2(X(q), 66), v2(xb_ + 33, 25), k)))
    Z = np.clip((q - t(1.7)) / (BURST_ - t(1.7)), 0, 1); way = lambda v: V.at((1 - v) ** 2 * v2(190, 124) + 2 * v * (1 - v) * v2(10, 70) + v * v * v2(-50, 214)); S = v2(*V.at((-50, 214)))
    with big(c) as p: omen(p, 484, 60, sm_(t(.3), t(1.6), q) * (1 - sm_(OVER - .3, OVER, q)), T)
    duet(c, V, T, q, X, g=G, b=Bp, gap=lambda q: 13., front='b', H=lambda q: tuple(lerp(v2(X(q), 66), v2(X(q) + 14, 74), k)), rise=1 - k)
    with big(c) as p:
        if 0 < Z < 1: ribbon(p, way, max(0, Z - .34), Z, 20, T)
        if b >= 0: FX.boom(p, *S, 62, b / 1.3, 5); fan(p, *S, b, 120)
    warm(c, .35 * np.exp(-abs(q - OVER) * 5) + .4 * np.exp(-max(0, b) * 2) * (b >= 0))
def fan(p, X, Y, b, r):   # what a fire over a roof looks like to people who are happy
    for i, (h, v) in enumerate(R_(8).uniform(0, 1, (26, 2))): w = A(360 * i / 26); e = 1 - np.exp(-3.4 * b); z = lambda e_: v2(X, Y) + w * (1, .8) * r * (.55 + .6 * v) * e_ + (0, 46 * b * b); L = [z(max(0, e - d)) for d in (0, .08, .18, .30)]; b < 1.6 and [p.fill(p.tube(L, [k * (1 - b / 1.7) * s for s in (1.5, 1.7, 1.1, .2)]), col) for k, col in ((1.7, FX.FIRE[0]), (1., (FX.FIRE[2], (255, 120, 120), FX.FIRE[3])[i % 3]))]
def n_ohh(c, u, q, T):   # GAO: Ohh! Fireworks!
    V = aim(4, 58, 1.72 + .08 * u, 140); L_ = [(0., 0), (t(2), 1), (t(4), 2)]; g_ = max(np.exp(-(q - a) * 2.6) for a, _ in L_ if q >= a)
    with soft(c, 5): place(c, V, T, 0, flash=.7 * g_)
    say = talk_(78, T)
    for i, (w, x, z, d) in enumerate((('gran', -96, 26, 1), ('mason', -62, 30, 1), ('lass', 64, 30, -1), ('weaver', 98, 26, -1))): SR.body(c, V, T, w, x, z, d, ('hear', 'clap', 'clap', 'hear')[i], FEAST_, i=i, head=-13, look=(.4, 1), mood='joy' if i % 2 else 'grin')
    who(c, V, 'pim', -26, 1, dict(P(), prop=None, nf=(-7, 0), ff=(7, 0), nh=(9, 98 + 3 * np.sin(T * 9)), fh=(17, 99 - 3 * np.sin(T * 9)), head=-14, look=(.4, 1), mood='joy', blink=blink(T, 3)), T, 6, FEAST_); k = ease(q / .3)
    who(c, V, 'gao', 14, 1, dict(P(), prop=None, hip=(0, 45), lean=-4 * k, head=-12 * k, nf=(-9, 0), ff=(10, 0), nh=tuple(lerp(v2(14, 46), v2(27, 98), k)), fh=tuple(lerp(v2(10, 44), v2(-17, 78), k)), look=(.5, 1), mood='shout_' if say else 'joy', blink=blink(T, 5)), T, 0, FEAST_)
    with big(c) as p: [q >= a and p.glow(X, -20, 260, col, .55 * np.exp(-(q - a) * 2.4)) for (a, i), X, col in zip(L_, (300, 150, 380), ((255, 170, 70), (255, 110, 100), (255, 220, 120)))]; [q >= a and fan(p, X, 6, q - a, 74) for (a, i), X in zip(L_, (330, 120, 410))]
    warm(c, .4 * g_)
AN.MOOD.update(shout_=(1.2, -.5, 1.3, 'open', 'flush'))
# ---- 4: a slow turn. RUNA: Friend of yours? / DAIN: Old friend. The yard goes round them
S79 = .30; S80 = S79 + d_(79) + .45
def n_friend(c, u, q, T):
    v = lerp(-95, 95, u); V = View(v, 0, 1.); V = aim(v, 70, 2.75 + .15 * ease(u), 134); W = aim(0, 70, V.s, 134)
    with soft(c, 9): place(c, V, T)
    a, b = talk_(79, T), talk_(80, T); s = np.sin(np.pi * q / BAR); g_ = S79 + d_(79)
    duet(c, W, T, q, lambda q: 1.2 * s, gap=lambda q: 12.5, H=lambda q: (1.2 * s + 1, 63 + s), rise=.7, g=lambda q: dict(lean=3, bend=2, head=5, look=(.9, -.15) if q < .8 or q > S80 - .15 else (.2, .5), mood='small_d' if b else 'soft_d', wind=.10 + .06 * s, blink=S80 - .25 < q < S80 - .14), b=lambda q: dict(lean=2, head=-5, look=(.9, .3), mood='talk_r' if a else 'smile' if q < g_ else 'half' if q < S80 + d_(80) else 'grin', wind=.12 - .06 * s, blink=g_ + .1 < q < g_ + .2))
AN.MOOD.update(small_d=(.74, -.1, .1, 'small'), soft_d=(.74, -.15, .1, 'line'), talk_r=(.92, -.3, 1., 'small', 'flush'))
# ---- 5: faster. A ribbon from the left, a wheel along the ground, two swarms at once
Q1, Q3, Q4 = t(2), t(5), t(8)
def n_quick(c, u, q, T):
    X = bx(8, 4, -4, -4, -4, -2, 0, 0, 0, 0); th = lambda q: -2 * np.pi * (1 - sm_(0, t(1.8), q)); up_ = sm_(t(2.9), t(3.8), q) * (1 - sm_(t(4.9), t(5.6), q)); o = sm_(t(6), t(7.4), q); V, r = (aim(-16, 68, 2.25, 138), 4) if q < t(3) else (aim(18, 50, 1.7, 142), 3) if q < t(6) else (aim(0, 64, 1.36, 138), 0); yard(c, V, T, r, flash=.3)
    hit = sm_(t(1.3), Q1, q) * (1 - sm_(Q1 + .25, t(3), q)); tw = sm_(t(5.9), t(7.2), q); gp = lambda q: lerp(15, 29, sm_(t(7), t(7.8), q)); fl = sm_(t(7.3), Q4, q); li = sm_(t(2.6), t(3.1), q) * (1 - sm_(t(5.5), t(5.9), q)); xg, xb = X(q) + np.cos(th(q)) * -gp(q), X(q) + np.cos(th(q)) * gp(q); st_ = np.clip((q - t(4.25)) / (Q3 - t(4.25)), 0, 1)
    def G(q):
        e = dict(mood='focus' if q < Q1 + .2 else 'strain' if li > .6 else 'calm', look=(.8, .5 * li), wind=.15 + .7 * max(hit, fl), lean=1 - 5 * max(hit, fl) + 3 * li)
        if hit: e['far'] = tuple(lerp(v2(X(q) + np.cos(th(q)) * 11, 60), v2(xg - 27, 74), hit))
        if li: e.update(near=tuple(lerp(v2(X(q), 66), v2(xb - 6, 54 + 26 * up_), li)), far=tuple(lerp(v2(xb, 60), v2(xb - 3, 56 + 26 * up_), li)))
        if fl: e['far'] = tuple(lerp(v2(xg + 12, 54), v2(xg - 28, 70), fl))
        elif o: e['far'] = tuple(lerp(v2(xb, 60), v2(xg + 12, 54), min(1, 2 * o)))
        if 0 < st_ < 1 and t(4.2) < q < t(5): e.update(ff=(7 + 6 * st_, 15 * np.sin(np.pi * st_ ** 1.6)), nf=(-7, 0), hip=(-2, 44))
        return e
    def B_(q):
        e = dict(mood='joy', look=(.8, .1), wind=.2 + .5 * tw * (1 - fl) + .3 * up_, head=-3)
        if li: e.update(near=tuple(lerp(v2(X(q), 66), v2(xg + 6, 70), li)), far=(xg + 4, 71)); up_ and e.update(air=27 * up_, nf=(-9, 5 * up_), ff=(3, 0), lean=5)
        if o: e.update(spin=360 * tw if tw < 1 else 0, far=tuple(lerp(v2(xb, 66), v2(xb + 26, 70), fl)))
        return e
    wx = lerp(190, 0, np.clip((q - t(2.2)) / (Q3 - t(2.2)), 0, 1)); Y9 = 9.5
    with big(c) as p:
        if t(2.2) < q < Q3: wheel(p, *V.at((wx, Y9), -3), Y9 * V.s, wx / Y9 * -57.3 * -1)
    duet(c, V, T, q, X, th, g=G, b=B_, gap=gp, front='g' if -2.9 < th(q) < -.1 or th(q) < -6 or li > .3 else 'b', H=lambda q: (X(q) + 5 * np.sin(np.pi * tw), 66 + 5 * abs(np.sin(th(q))) * (th(q) < 0) + 20 * np.sin(np.pi * tw)))
    with big(c) as p:
        a = V.at((X(Q1) - 15 - 27, 74))
        omen(p, -4, 70, sm_(.05, t(.8), q) * (1 - sm_(Q1 - .2, Q1, q)), T); omen(p, 484, 200, sm_(t(2), t(3), q) * (1 - sm_(t(3.6), t(4.2), q)), T); [omen(p, x, 60, sm_(t(5.5), t(6.5), q) * (1 - sm_(t(7), t(7.6), q)), T) for x in (-4, 484) if q > t(6)]
        if t(.5) < q < Q1: Z = (q - t(.5)) / (Q1 - t(.5)); ribbon(p, lambda v: (lerp(-60, a[0], v), a[1] - 60 * np.sin(np.pi * v) * (1 - .4 * v)), max(0, Z - .42), Z, 21, T)
        poof(p, *a, 30, (q - Q1) / 1.2, 2, -.2); poof(p, *V.at((0, 5), -4), 30, (q - Q3 + .05) / .66, 7, .5)
        l, r = V.at((X(Q4) - 29 - 28, 70)), V.at((X(Q4) + 29 + 27, 70))
        if t(6) < q < Q4: z = (q - t(6)) / t(2); swarm(p, (-30, 40), l, z, 6.5, T, 11, 3); swarm(p, (510, 60), r, z, 6.5, T, 11, 5)
        poof(p, *l, 28, (q - Q4) / 1.2, 3, -.2); poof(p, *r, 28, (q - Q4) / 1.2, 9, .2)
    warm(c, .22)
# ---- RUNA: Left! He does not look
S81, CATCH = t(1), t(3)
def n_left(c, u, q, T):
    X = bx(0, 3, 5, 6, 4, 1, 0); V = aim(-12, 70, 2.3 + .1 * u, 138); yard(c, V, T, 5, flash=.3); k = sm_(t(2.2), CATCH - .05, q) * (1 - sm_(t(4.2), t(5), q)); W = v2(X(CATCH) - 15 - 29, 72)
    duet(c, V, T, q, X, g=lambda q: dict(look=(.9, 0), mood='soft_d' if q < t(4) else 'soft', lean=1 + 2 * k, hip=(1.5 * k, 44), wind=.12 + .7 * np.exp(-abs(q - CATCH) * 5), twist=-.5 * k, **(dict(far=tuple(lerp(v2(X(q) + 11, 60), W, k))) if k else {})), b=lambda q: dict(look=(.95, .3) if q < t(3) else (.8, 0), head=-4, mood='call_' if talk_(81, T) else 'oh_' if t(.5) < q < CATCH else 'joy', wind=.15))
    a = v2(*V.at(W)); f = q - CATCH
    with big(c) as p:
        omen(p, -4, 84, sm_(0, t(.9), q) * (1 - sm_(t(2), CATCH, q)), T)
        if t(1.2) < q < CATCH: z = (q - t(1.2)) / (CATCH - t(1.2)); h = v2(lerp(-60, a[0] - 8, z), a[1] - 26 * np.sin(np.pi * z)); FX.bolt(p, *h, 16, 1, .5 * (z - .4), T)
        0 <= f < .16 and FX.star(p, *a, 30, f / .16, seed=5, n=9); poof(p, *(a - (6, 0)), 36, f / 1.5, 6, -.25)
    warm(c, .3 * sm_(t(.4), CATCH, q) * (q < CATCH))
AN.MOOD.update(call_=(1.15, -.2, 1.1, 'open', 'flush'), oh_=(1.2, -.35, 1.3, 'small'))
# ---- and one is hers, and one belongs to Pim's cake plate
KICK5, TAKE, TING = t(2), t(4), t(5)
def plate(p, x, y, k=1., tilt=0., cake=0):   # held by its rim
    c = p.c; c.save(); c.translate(float(x), float(y)); c.rotate(float(tilt)); c.scale(k, k); p.part(p.path([(-9, 1.6), (-5, -1.2), (5, -1.2), (9, 1.6), (0, 2.6)], 1), 'jade', 1.2, .5); p.stroke([(-8.6, 1.7), (0, 2.5), (8.6, 1.7)], .8, M['gold'][2]); cake and p.part(p.path([(-3.6, 2.4), (-3, 7), (3.4, 6.4), (4, 2.4)]), 'milk', 1., .5); c.restore()
def n_kick(c, u, q, T):
    X = bx(-14, -12, -10, -10, -10, -12, -13); V, r_ = (aim(22, 46, 1.75, 146), 3) if q < t(3) else (aim(26, 68, 2.05, 138), 4); yard(c, V, T, r_, flash=.3, skip=('pim',)); k = np.sin(np.pi * np.clip((q - t(1.25)) / t(1.5), 0, 1)) ** .8 if t(1.25) < q < t(2.75) else 0.; tw = sm_(t(2.3), t(2.7), q) * (1 - sm_(t(3.5), t(4), q)); gp = lambda q: 29 - 14 * sm_(t(2.2), t(2.7), q) * (1 - sm_(t(3.4), t(4), q)); xb = lambda q: X(q) + gp(q); r = sm_(t(3.2), TAKE, q); hit = np.exp(-max(0, q - TING) * 6) * (q >= TING); w_ = sm_(TAKE + .1, TING - .12, q); hp = tuple(lerp(lerp(v2(xb(q) + 9, 50), v2(50, 50), r), v2(xb(TING) + 27, 74), w_)); Pm = 102 if q < t(3) else 66   # the child stays well away from the fire
    who(c, V, 'pim', Pm, -1, dict(P(), prop=None, nf=(-6, 0), ff=(6, 0), nh=(13 if q < TAKE + .1 else 9, 80 if q < TAKE + .1 else 62), fh=(16 if q < TAKE + .1 else 13, 80 if q < TAKE + .1 else 63), look=(.7, .5), mood='smile' if q < t(3.4) else 'oh_', blink=blink(T, 3)), T, 22, FEAST_)
    if q < TAKE:
        with world(c, V, Pm - 16, 22) as p: plate(p, 0, 50, 1.)
    spin = 360 * sm_(t(2.6), t(3.6), q)
    duet(c, V, T, q, X, gap=gp, H=lambda q: tuple(lerp(v2(X(q), 65), v2(X(q) + 5, 86), tw)), g=lambda q: dict(mood='soft', look=(.9, 0), far=(X(q) - gp(q) + 9, 48), lean=1 - 3 * k), b=lambda q: dict(d=1, spin=spin if 0 < spin < 360 else 0, look=(.8, -.5) if q < t(2.6) else (.8, .2), mood='joy' if q < t(4.2) else 'grin_' if q < TING + .25 else 'joy', wind=.2 + .7 * k + .3 * hit, far=hp, **(dict(hip=(-3 * k, 44.5), lean=1 - 9 * k, nf=(lerp(-7, -4, k), 0), ff=(7 + 17 * k, 21 * k)) if k else {})))
    with big(c) as p: a = v2(*V.at((xb(KICK5) + 29, 23))); z = (q - t(.5)) / (KICK5 - t(.5)); omen(p, 484, 170, sm_(0, t(.6), q) * (1 - sm_(t(1.3), KICK5, q)), T); omen(p, 484, 20, sm_(t(2.4), t(3.3), q) * (1 - sm_(t(4), TING, q)) * (q >= t(3)), T); 0 < z < 1 and swarm(p, (510, 150), a, z, 6.5, T, 12, 6); poof(p, *a, 28, (q - KICK5) / 1.2, 5, .3); b = v2(*V.at((xb(TING) + 33, 78)))
    if q >= TAKE:
        with world(c, V) as p: plate(p, hp[0] + 5, hp[1] + 2 + 0, 1., 78 * w_ + 14 * hit)
    with big(c) as p:
        if t(3.2) < q < TING: z = (q - t(3.2)) / (TING - t(3.2)); FX.bolt(p, *lerp(v2(540, 10), b, z), 11, -1, .35, T)
        elif q >= TING: f = q - TING; FX.bolt(p, *(b + v2(150, -420) * f), 11, .35, -1, T); FX.star(p, *b, 24, f / .15, seed=2, n=9)
    warm(c, .2)
AN.MOOD.update(grin_=(.8, .55, -.2, 'grin', 'flush'))
# ---- 6: both arms. A sun, big enough for the street
def n_sun(c, u, q, T):
    k = ease(q / t(2)); r = 6 + 92 * ease((q - t(.6)) / t(5.2)); V = aim(-2, lerp(70, 92, ease(u)), lerp(1.7, 1.15, ease(u)), 146); wall(c, V, T, .4 + .6 * u); hood = q < t(2); X, Y = V.at((-2, 118)); Y = Y - r * 1.05
    with big(c) as p: sun_(p, X, Y, r, T)
    seris(c, V, -2, -1, dict(hip=(0, 45 - 2 * k), lean=-3 * k, head=-9 * k, nf=(-12, 0), ff=(12, 0), nh=tuple(lerp(v2(14, 58), v2(12, 108), k)), fh=tuple(lerp(v2(9, 56), v2(-9, 108), k)), look=(.5, .8 * k), wind=.4 + 1.2 * u, mood='grim' if q < t(1.4) else 'burn_', blink=0), T, hood, SUN_)
    shake(1.6 * u); warm(c, .35 * u + .5 * np.exp(-abs(q - t(2)) * 12))   # the flare takes her hood off
def n_light(c, u, q, T):   # and they clap
    X = bx(-8, -2, 2, 0); V = aim(0, 84, 1.0 + .04 * u, 140); yard(c, V, T, 0, flash=1.); th = lambda q: 2 * np.pi * sm_(0, t(2.8), q)
    with big(c) as p: sun_(p, 386, 34, 74 + 8 * u, T); p.glow(386, 34, 420, (255, 170, 80), .35)
    duet(c, V, T, q, X, th, front='g' if .1 < th(q) < 3.2 else 'b', H=lambda q: (X(q), 66 + 4 * abs(np.sin(th(q)))), g=lambda q: dict(mood='grim' if q > t(1) else 'calm', look=(.6, .9), wind=.2), b=lambda q: dict(mood='joy', wind=.3)); warm(c, .55)
    with soft(c, 2): [SR.body(c, aim(0, 60, 2.9, 170), T, w, x, 0, d, 'clap', BACK_, i=i, head=-4, look=(.8, .6), mood='joy') for i, (w, x, d) in enumerate((('mason', -58, 1), ('lass', 62, -1)))]   # people who think this is the best show of their lives
    shake(.8)
# ---- the broom by the gate, a wedding ribbon round it. Something burns behind the silk
KNOCK = t(2)
def n_seal(c, u, q, T):
    b = np.clip((q - .15) / (KNOCK - .2), 0, 1); f = q - KNOCK; j = 5 * np.exp(-max(0, f) * 9) * np.sin(max(0, f) * 60) * (f >= 0); V = View(0, 0, 1)
    c.save(); z_ = 1.45 + .15 * ease(u); c.translate(960, 340); c.scale(z_, z_); c.translate(-4 * 240, -4 * 76)   # near enough to see it burn
    with big(c): grad(c, (-60, -60, 540, 340), ('3c4668', '54608a', '6a769c', '3c4668'))
    with big(c) as p:
        p.part(p.path([(330, -20), (420, -20), (420, 300), (330, 300)], 0), 'red', 12, 2); [p.stroke([(352 + 22 * i, -20), (350 + 22 * i, 300)], 1., M['red'][0], .6, 0) for i in range(3)]; [p.stroke([(-20, y), (150 + 20 * (i % 2), y + 2), (330, y - 1)], .8, (36, 42, 70), .5, 0) for i, y in enumerate((36, 118, 204))]; p.glow(420, 20, 420, (255, 170, 70), .5)
        c.save(); c.scale(.25, .25); c.saveLayer(None, skia.Paint(Alphaf=.45, ColorFilter=skia.ColorFilters.Blend(C4((30, 14, 50)), skia.BlendMode.kSrcIn), ImageFilter=skia.ImageFilters.Blur(6, 6))); OA.upright(c, 196 - 12, 292, 3.4, broom, -7 + j * .6, t=T, seals=5, w=.05); c.restore(); c.restore()
    OA.upright(c, 214, 292 - abs(j) * .6, 3.4, broom, -7 + j * .6, t=T, seals=5 if f < 0 else 4, w=.05)
    with big(c) as p:   # the ribbon: silk, light comes through it
        c.save(); c.translate(214, 292); c.rotate(7 - j * .6); X, Y = 0, -3.4 * 67; h = np.sin(np.pi * b) if f < 0 else 0.; fl = .8 + .2 * np.sin(T * 34)
        h and p.glow(X, Y, 130 * h, (255, 150, 50), .9)
        silk = tuple(tuple(int(lerp(a, e, .75 * h * fl)) for a, e in zip(m, w)) for m, w in zip(M['red'], ((190, 40, 10), (255, 130, 30), (255, 196, 80), (255, 250, 210))))
        h > .1 and [lay(p, lambda k: p.path([(x + w * k * r, Y - 8 - l_ * k * e) for r, e in ((-1, 0), (-.8, .45), (-.3 + .3 * np.sin(T * 19 + x), 1.05), (.5, .55), (1, 0))], 1)) for x, w, l_ in ((-9, 7, 20 * h * fl), (8, 7, 24 * h * (1.8 - fl)), (0, 9, 36 * h * fl))]   # the seal behind the silk
        for s, l in ((-1, 40), (1, 46)): w = 5 * np.sin(T * 2.2 + s) + 14 * np.exp(-max(0, f) * 5) * (f >= 0); L = [(X + s * 5, Y + 6), (X + s * 24 + w * .3, Y + l * .5), (X + s * 27 + w, Y + l)]; p.part(p.tube(L, (4, 7.5, 7)), silk, 2, .8)
        p.part(p.path([(X - 21, Y - 13), (X + 21, Y - 11), (X + 22, Y + 13), (X - 20, Y + 12)], 1), silk, 3, .9); [p.stroke([(X - 19, Y + y), (X, Y + y * .6 + 2), (X + 20, Y + y)], .8, silk[1]) for y in (-6, 3, 8)]
        if h > .05: p.c.save(); p.c.clipPath(p.path([(X - 20, Y - 12), (X + 20, Y - 10), (X + 21, Y + 12), (X - 19, Y + 11)], 0), True); p.fill(p.path([(X - 8, Y - 10), (X + 8, Y - 10), (X + 8 - 5 * b, Y + 12 - 18 * b), (X - 2, Y + 9 - 15 * b), (X - 8 + 4 * b, Y + 12 - 19 * b)]), (120, 30, 20), .75 * h); lay(p, lambda k: p.path([(X - 11 * k, Y + 12), (X - 9 * k, Y + 2 - 5 * k * fl), (X - 3 * k, Y - 3 * k), (X + 1, Y + 4 - 18 * k * fl), (X + 6 * k, Y - 2 * k), (X + 10 * k, Y + 1 - 6 * k), (X + 11 * k, Y + 12)], 1), FX.FIRE[1:]) if h > .5 else None; p.c.restore()
        for s in (-1, 1): p.part(p.path([(X, Y), (X + s * 14, Y - 13), (X + s * 25, Y - 9), (X + s * 24, Y + 5), (X + s * 12, Y + 8)], 1), silk, 2.4, .8)
        p.part(p.path([v2(X, Y) + A(a) * 5.4 for a in range(0, 360, 45)], 1), silk, 1.6, .6); c.restore(); X2, Y2 = 214 + 28, 292 - 226; a = q - .4
        a > 0 and [p.fill(p.path([v2(X2 + 70 * (e - .5) + 9 * np.sin(6 * z + 9 * e), Y2 - 16 - 110 * z * (.5 + g_)) + A(300 * z + i * 50 + m) * (1.2 + 1.8 * g_) * (1 - z / 1.3) for m in (0, 110, 230)]), (36, 22, 34) if i % 3 else FX.FIRE[2]) for i, (e, d, g_) in enumerate(R_(6).uniform(0, 1, (26, 3))) for z in [a - .7 * d] if 0 < z < 1.3]
        f >= 0 and (FX.ring(p, 196, 262, 260 * f + 20, f / .55, cols=SMOKE), FX.puffs(p, 200, 266, 90, f / .7, 8, 3, 0, .2, SMOKE, flat=.3, size=.2))
    c.restore(); shake(4 * np.exp(-max(0, f) * 7) * (f >= 0))
# ---- 7: the last beat of the song
CLAP5 = t(3)
def n_clap(c, u, q, T):
    X = bx(0, -4, -6, -6, -6, -6, -6); f = q - CLAP5; D_ = .0 if f < 0 else min(1, f / .10); V = aim(8, 66, 1.62 + .08 * ease(u), 141); yard(c, V, T, 3, on=1 - D_, flash=1. if f < 0 else max(0, 1 - f / .15), seals=4); o = sm_(t(.6), t(2), q); r = 58 * (1 if f < 0 else max(0, 1 - f / .22) ** 1.4); S = v2(398, 46); k = sm_(t(1.7), CLAP5 - .22, q); hit = sm_(CLAP5 - .10, CLAP5, q); hold_ = np.exp(-max(0, f) * 1.); th = lambda q: 0.; xg = X(q) - 24 - 5 * o
    with big(c) as p: r > 1 and sun_(p, *S, r + 2 * np.sin(T * 20), T)
    dark(c, .55 * D_); w_ = lerp(15, 1.2, hit); hh = (18, 64); free = q > t(1.9)
    G = lambda q: dict(d=1, dx=-5 * o, mood='focus' if q < CLAP5 - .1 else 'grim' if f < .9 else 'calm', look=(.6, .8) if f < .8 else (.8, .1), head=-6 * o, wind=.15 + .8 * np.exp(-abs(f) * 5), **(dict(nh=(hh[0] + 1 - .3 * w_, hh[1] - w_ + 4 * k), fh=(hh[0] + 1 - .1 * w_, hh[1] + w_ + 4 * k)) if free else {}))
    duet(c, V, T, q, X, th, front='b', gap=lambda q: lerp(15, 24, sm_(t(1.5), t(2.3), q)), H=lambda q: (X(q) + 5 * np.sin(np.pi * o), 66 + 20 * np.sin(np.pi * o)), g=G, b=lambda q: dict(spin=360 * o if 0 < o < 1 else 0, mood='joy' if f < 0 else 'oh_', look=(.8, .5), wind=.15 + .5 * np.sin(np.pi * o), far=(X(q) + 15 + 9 * o - 5, 52), **(dict(near=(X(q) + 24 - 11, 56)) if free else {})))
    warm(c, .5 * (f < 0)); dark(c, .30 * D_)
    with big(c) as p:
        a = V.at((xg + 20, 68)); 0 <= f < .34 and (FX.star(p, *a, 24, f / .2, seed=3, n=9)); 0 <= f < .7 and p.dot(*S, 5 * (1 - f / .7), FX.FIRE[2]); f > .12 and ring_o(p, S[0], S[1] - 9 * f, 16 + 44 * (1 - np.exp(-1.6 * (f - .12))), min(1, (f - .12) * 5) * min(1, max(0, 2.6 - f)), T)
    shake(3 * np.exp(-max(0, f) * 9) * (f >= 0))
# ---- 8: lanterns again
BACK5 = t(1)
def n_end(c, u, q, T):
    l = sm_(.15, t(2), q); near_ = q >= t(6); V = aim(4, 72, 2.9 + .12 * (q - t(6)), 138) if near_ else aim(6, 60, 1.5 + .05 * q, 142); yard(c, V, T, 6 if near_ else 0, on=l, do=CLAP6, seals=4); k = sm_(t(1), t(3), q); xg, xb = -13., 32 - 14 * k; pf = np.sin(q * 5.2) * np.exp(-q * .25); eye = sm_(t(4), t(4.3), q)   # he looks at her; then past her, to the gate: eyes first, head after them
    groom(c, V, xg, 1, dict(P(), prop=None, hip=(0, 45), lean=1, head=-3 * sm_(t(4.4), t(5), q), nf=(-7, 0), ff=(8, 0), nh=(8, 46), fh=(-3, 44), look=(lerp(.5, 1, eye), lerp(-.3, .15, eye)), mood='soft' if q < t(4) else 'far', wind=.12, blink=blink(T, 1) or t(3.9) < q < t(4.1)), T, -3)
    bride(c, V, xb, -1, dict(P(), prop=None, hip=(-2, 43 + .5 * pf), lean=lerp(15, 3, sm_(t(3), t(5), q)) + 1.4 * pf, head=-6, nf=(-9, 0), ff=(9, 0), nh=tuple(lerp(v2(12, 46), v2(xb - xg - 8, 62), sm_(t(3), t(4.4), q))), fh=(7, 55), look=(.8, .3), mood='puffed' if q < t(3) or t(5) < q < t(6) else 'joy', wind=.12, blink=0), T, 3); dark(c, .62 * (1 - l) * (.85 + .15 * np.sin(T * 23) if q > .2 else 1))
    with big(c) as p: ring_o(p, 398, 40 - 12 * q, 58 + 10 * q, max(0, .8 - q / 1.6), T)
SHOTS_ = [(n, round(b * BAR, 3), f) for n, b, f in (('n_first', 3, n_first), ('n_wall', 1, n_wall), ('n_bird', 2, n_bird), ('n_dip', 2, n_dip), ('n_ohh', 2, n_ohh), ('n_friend', 3, n_friend), ('n_quick', 3, n_quick), ('n_left', 2, n_left), ('n_kick', 2, n_kick), ('n_sun', 2, n_sun), ('n_light', 1, n_light), ('n_seal', 1, n_seal), ('n_clap', 2, n_clap), ('n_end', 3, n_end))]
SAY_ = [('n_ohh', .15, 78), ('n_friend', S79, 79), ('n_friend', S80, 80), ('n_left', S81, 81)]
def _c(n, *L): return [(n, round(a, 2), w) for a, w in L]
CUES_ = [*_c('n_first', (0., 'MUSIC: the waltz of the wedding band begins on this picture: flute, plucked strings, small drum; 3/4, one bar 1.8 s, 100 beats a minute; it runs without a break until the clap in "n_clap", fuller from "n_quick" on'), *[(t(i), 'his boot on earth, heavy, a little too late') for i in (1, 3, 5)], *[(t(i), 'her shoe on earth, light, exactly on the beat') for i in (0, 2, 4)], (CHIN, 'two fingers under a chin: nothing, only the flute goes up'), (t(8), 'from here their steps sound together')),
         *_c('n_wall', (0., 'the waltz a little further away; wind on a roof'), (.1, 'a flame catches in a hand, soft and dry'), (THROW - .22, 'sleeve swings back, cloth'), (THROW, 'the fire is thrown: deep whoosh, wings')),
         *_c('n_bird', (0., 'big wings of fire going away from us'), (t(3), 'the wings come near from the upper right'), (PUT - .2, 'a wide sleeve swings, heavy cloth'), (PUT, 'fire goes out in cloth: one dull pat, short hiss'), (t(5), 'guests: a few pleased "ooh", warm')),
         *_c('n_dip', (t(.3), 'warning: crackling sparks from the right'), (t(1), 'her robe sweeps down, silk'), (t(1.7), 'a ribbon of fire, thin long whoosh, right to left, nearest at 1.8'), (BURST_, 'it bursts high above the roof: round, deep, far, no crack'), (BURST_ + .3, 'sparks rain down, fine crackle')),
         *_c('n_ohh', (0., 'second burst, smaller'), (.15, 'the crowd with him: one long happy "ohh"'), (t(2), 'third burst, other side'), (t(4), 'fourth burst, and applause begins')),
         *_c('n_friend', (0., 'everything softer and further away, the waltz low under the two voices'), (t(4), 'a wind chime'), (t(8), 'the drum picks up: three quick taps into the next shot')),
         *_c('n_quick', (.05, 'warning left: crackle, rising'), (t(.5), 'ribbon of fire from the left, whoosh'), (Q1, 'sleeve puts it out: pat, hiss'), (t(2), 'warning right, low: something rolls and roars quietly, coming nearer until 3.0'), (t(3), 'she is lifted: silk upwards, her short laugh'), (Q3, 'his boot stamps the wheel out: thud, hiss'), (t(5.5), 'warning on both sides: crackle left and right'), (t(6), 'her turn: silk spinning, and two swarms of small whistles coming together'), (Q4, 'both out in the same moment: double pat, double hiss')),
         *_c('n_left', (0., 'warning left: crackle'), (t(1.2), 'one fast ball of fire, short whoosh'), (CATCH, 'it stops dead in his open hand: a smack like a ball in a glove'), (CATCH + .15, 'smoke, soft')),
         *_c('n_kick', (0., 'warning right, low: crackle'), (t(.5), 'small whistles along the ground'), (KICK5, 'the hem of her robe cracks like a flag, hiss'), (t(3), 'warning above right: crackle; her silk spins'), (TAKE, 'fingers on a plate, tiny click'), (TING, 'TING: fire against a jade plate, clear bell, goes away upwards')),
         *_c('n_sun', (0., 'the waltz loses its flute, only strings and drum'), (t(.6), 'a deep tone begins under everything and grows until "n_clap" 1.58'), (t(2), 'hood torn back, cloth; the fire breathes in')),
         *_c('n_light', (0., 'the sun roars, low and wide; the waltz stubbornly goes on'), (0., 'the crowd claps in time, delighted')),
         *_c('n_seal', (0., 'outside sounds as if behind a door'), (.15, 'paper begins to burn behind silk, dry crackle'), (KNOCK - .15, 'all sound away'), (KNOCK, 'ONE KNOCK on wood from the inside, very deep')),
         *_c('n_clap', (0., 'the waltz comes back for its last bar, full band, the sun roars over it'), (t(.6), 'her silk turns out of his arm'), (CLAP5 - .22, 'near silence: music, sun and crowd stop at once'), (CLAP5, 'ONE CLAP, dry, small, very near; the sun goes out like a candle'), (CLAP5 + .2, 'nothing; a thread of smoke; one wooden stool creaks')),
         *_c('n_end', (.15, 'lanterns catch one after the other, soft puffs, until 1.2'), (t(1), 'one pair of hands claps, then all forty'), (t(2), 'she laughs, out of breath is only seen, not heard'), (t(7), 'the applause sinks away behind him; crickets outside the gate begin early'))]
if __name__ == '__main__':
    n_ = {n: l for n, l, _ in SHOTS_}; on_ = lambda x: abs(x / BEAT - round(x / BEAT)) < 1e-6
    assert all(0 <= a < n_[n] for n, a, _ in CUES_) and {n for n, *_ in CUES_} == set(n_)   # every shot has its sounds, inside the shot
    assert all(a + d_(i) <= n_[n] for n, a, i in SAY_), 'a line is longer than its shot'
    assert all(abs(l / BAR - round(l / BAR)) < 1e-6 for l in n_.values()), 'whole bars'; assert all(map(on_, (CHIN, THROW, PUT, DIP, OVER, BURST_, Q1, Q3, Q4, CATCH, KICK5, TAKE, TING, KNOCK, CLAP5))), 'every blow on a beat'
    print('ok', round(sum(n_.values()), 2), 's,', round(sum(n_.values()) / BAR), 'bars,', len(CUES_), 'sounds')
