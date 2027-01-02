# Blood and gore (director, night of 1 Jan 2027: "Add blood and gore"). Drawn like everything else: hard edges, four reds. Table driven, no shot had to be redrawn:
#   dress(S, EV, HURT): S = the shots of a section; EV = {shot: [(t, x, h, d, k, opt)]}: at second t blood bursts from the point (x, h) towards d (1 right, -1 left), k = how much (.4 a scratch, 1 a cut, 2 a killing blow); t < 0 = it is already on the ground
#   opt: 'kill' the picture turns to red and black for two frames, 'splash' (x, h are parts of the picture, 0 to 1) it hits the picture itself just before the bell, 'ink' what the thing at sunset has instead of blood, 'pool' it keeps running
#   HURT = {shot: {who: how badly, 0 to 1.5, or (second, how badly)}}: cuts, a bleeding brow, soaked clothes
import part1, knights
from part1 import *
RED = ((54, 6, 20), (122, 10, 28), (190, 20, 36), (236, 66, 58)); INK9B = ((24, 6, 34), (74, 12, 62), (132, 20, 78), (255, 120, 60)); NOW = {}; done = set(); LOG = []   # LOG: what bled when, for the sound
ball = lambda p, x, y, r, col, a=1., ry=None: p.dot(x, y, r, col, a, ry if ry is not None else r)
def drop(p, x, y, vx, vy, r, C):   # a drop flies long and thin
    n = max(1., np.hypot(vx, vy)); u = v2(vx, vy) / n; w = v2(-u[1], u[0]); l = r + min(15., n * .05) ; a = v2(x, y); p.fill(p.path([a + u * r, a + w * r, a - u * l, a - w * r], 1), C[0]); p.fill(p.path([a + u * r * .5, a + w * r * .55, a - u * l * .6, a - w * r * .55], 1), C[2])
def blood(p, V, a, x, h, d, k, seed, C, pool=0):
    r = np.random.default_rng(seed); s = V.s; X0, Y0 = V.at((x, h), -7); G = lambda X, z: V.at((X, 0), z); n = int(16 + 26 * min(k, 2)); wet, puddle = [], None
    if k >= 1 and a > .25 or pool:   # a puddle that still grows
        t = a if a > 0 and not pool else 9.; R = (13 * k) * (1 - np.exp(-1.5 * (t - .2))) * (1 if not pool else pool); X, Y = G(x + d * 16 * k, 3); E = lambda f, o: p.path([(X + f * R * s * (1 + .22 * np.sin(3 * z + seed) + .12 * np.sin(5 * z)) * np.cos(z), Y + o + f * .26 * R * s * (1 + .2 * np.sin(2 * z + seed)) * np.sin(z)) for z in np.linspace(0, 6.28, 26)[:-1]], 1); puddle = lambda: (p.fill(E(1., 0), C[1]), p.fill(E(.8, -.3), C[2], .35), p.stroke([(X - .5 * R * s, Y - .1 * R * s), (X - .1 * R * s, Y - .15 * R * s), (X + .25 * R * s, Y - .13 * R * s)], .7 * s, (255, 190, 180), .5))
    for i, (e, f, g, z, o) in enumerate(r.uniform(0, 1, (n, 5))):
        A = np.radians(lerp(-22, 78, e) + (150 if i % 6 == 5 else 0)); v = (70 + 250 * f ** 1.6) * (.75 + .35 * min(k, 2)); vx, vy = d * v * np.cos(A), v * np.sin(A); zz = lerp(-16, 12, z); q = (.9 + 2.3 * g ** 2) * (.8 + .25 * k); tl = (vy + np.sqrt(vy * vy + 2 * 620 * max(1, h))) / 620
        if a < tl: a > .02 and drop(p, *(v2(X0, Y0) + v2(vx * a, -(vy * a - 310 * a * a)) * s), vx, -(vy - 620 * a), q * s, C)
        else: X, Y = G(x + vx * tl, zz); g2 = min(1, (a - tl) / .05); wet.append((X, Y, q * 2.1 * s * g2, q * .5 * s))
    [ball(p, X, Y + .45 * s, w, C[0], .8, h_ * 1.1) for X, Y, w, h_ in wet]; [ball(p, X, Y, w, C[1], 1, h_) for X, Y, w, h_ in wet]; puddle and puddle()   # one wet place, not many coins
    sheet(p, V, a, x, h, d, k, seed, C); r = np.random.default_rng(seed + 1)
    for i in range(2 + int(2 * min(k, 2))):   # and jets that go on a little longer than the blow
        A = np.radians(r.uniform(8, 74)); v = r.uniform(170, 300) * (.7 + .25 * min(k, 2)); w = r.uniform(1.1, 2.2) * (.7 + .3 * k); du = r.uniform(.07, .16); f = r.uniform(4, 11); strand(p, V, a - .02 * i, lambda t: (x, h), lambda t, A=A, v=v, f=f, du=du: (d * v * np.cos(A + .16 * np.sin(f * t * 9)) * (1 - .35 * t / du), v * np.sin(A + .16 * np.sin(f * t * 9)) * (1 - .35 * t / du)), du, w, seed + i, C)
GR = 620.   # how fast blood falls, in the units of the picture
def strand(p, V, a, O, VEL, du, w, seed, C, life=.5, z=-7):   # one thread of blood: every bit of it left the wound at its own moment t, from O(t), as fast as VEL(t), and falls. So it bends like water, not like a drawn line; when it is old it tears into drops
    if a <= 0: return
    t0, t1 = max(0., a - life), min(a, du)
    if t1 <= t0: return
    T_ = np.linspace(t0, t1, max(7, min(40, int((t1 - t0) * 70)))); Q = []
    for t in T_:
        e = a - t; o, v = O(t), VEL(t); X, H = o[0] + v[0] * e, o[1] + v[1] * e - GR / 2 * e * e
        if H > 0: Q.append((*V.at((X, H), z), e / life, t, v[0], v[1] - GR * e))
    if len(Q) < 3: return
    P_ = np.array([q[:2] for q in Q], float); g = np.gradient(P_, axis=0); n = np.stack([-g[:, 1], g[:, 0]], 1) / np.maximum(1e-3, np.hypot(*g.T))[:, None]; L = np.cumsum(np.hypot(*g.T)) / V.s; e = np.array([q[2] for q in Q]); R = w * V.s * (1 - .75 * e) * (.62 + .38 * np.sin(L * .33 + seed) + .22 * np.sin(L * .81 + 2 * seed)) * np.minimum(1, .25 + np.arange(len(Q)) / 3.) * np.minimum(1, .45 + np.arange(len(Q))[::-1] / 3.)
    torn = e > .5; m = len(Q) - int(torn.sum())   # the old end comes first in the list
    for c_, f, o in ((C[0], 1., .55 * V.s), (C[1], 1., 0), (C[2], .6, -.15 * V.s)):
        if m > 2: K = P_[-m:]; N = n[-m:]; r_ = np.maximum(.25, np.maximum(0, R[-m:]) * f + o)[:, None]; p.fill(p.path(np.vstack([K + N * r_, (K - N * r_)[::-1]]), 1), c_)
    m > 6 and p.stroke([tuple(z_) for z_ in P_[-m + 2:-2] - n[-m + 2:-2] * .3 * np.maximum(0, R[-m + 2:-2])[:, None]], .3 * V.s, C[3], .9)
    for i in range(0, len(Q) - m, 2): X, Y, _, t, vx, vy = Q[i]; drop(p, X, Y, vx, -vy, max(.7, w * (.5 + .4 * abs(np.sin(seed + i)))) * V.s, C)
def sheet(p, V, a, x, h, d, k, seed, C):   # the first tenth of a second: blood leaves a cut as one torn cloth that follows the blade, with holes in it
    if not 0 <= a < .2: return
    r = np.random.default_rng(seed + 5); n = 23; B_ = np.linspace(-34, 82, n); u = a / .2; J = r.uniform(0, 1, (n, 2)); v = 330 * (.62 + .24 * min(k, 2)); E = np.sin(np.linspace(0, np.pi, n)) ** .55
    at = lambda b, R: V.at((x + d * R * np.cos(np.radians(b)), max(.5, h + R * np.sin(np.radians(b)) - GR / 2 * a * a)), -7); ro = lambda i: (2 + v * (1 - (1 - a / .34) ** 2) * .34) * (.36 + .64 * E[i]) * ((.72 + .34 * J[i, 0]) if i % 2 else (.97 + .2 * J[i, 0])); ri = lambda i: ro(i) * (u ** .75) * (.80 + .22 * J[i, 1])
    rm = lambda i, f: lerp(ri(i), ro(i), f) * .25 + .75 * np.mean([lerp(ri(j), ro(j), f) for j in range(max(0, i - 3), min(n, i + 4))])
    out, inn = [at(b, ro(i)) for i, b in enumerate(B_)], [at(b, ri(i)) for i, b in enumerate(B_)]; q = p.path(out + inn[::-1], 1); H_ = skia.Path()
    for b, f, g in r.uniform(0, 1, (9, 3)): i = int(2 + b * (n - 5)); X, Y = at(B_[i], lerp(ri(i), ro(i), .25 + .55 * f)); w = (1.2 + 3.4 * g) * u * (.6 + .4 * k) * V.s; H_.addOval(skia.Rect.MakeLTRB(X - w * 1.5, Y - w, X + w * 1.5, Y + w))
    p.c.save(); p.c.clipPath(H_, skia.ClipOp.kDifference, True); p.stroke(q, 1.5 * V.s, C[0]); p.fill(q, C[1]); p.clip(q); p.fill(p.path([at(b, ro(i) * .96) for i, b in enumerate(B_)] + [at(b, rm(i, .5)) for i, b in enumerate(B_)][::-1], 1), C[2]); p.c.restore(); p.stroke([at(b, rm(i, .84)) for i, b in list(enumerate(B_))[6:17]], .7 * V.s * (1 - u), C[3]); p.c.restore()
    if a < .07: X, Y = V.at((x, h), -7); w = 11 * k * V.s * (1 - a / .07); p.fill(p.path([(X + w * (.6 + .5 * (i % 2)) * np.cos(z), Y + w * (.6 + .5 * (i % 2)) * np.sin(z)) for i, z in enumerate(np.linspace(0, 6.28, 15)[:-1])], 0), C[2])
# ---- what is cut off (director, 2 Jan: "severed head or arm"). CUT = {shot: [(t, who, 'head' 'near' or 'far', d, more)]}: a white line, a moment in which nothing happens, then it comes off. It flies, bounces, rolls and stays there; the wound beats
WAIT = .125; LOSE = {}
def dry(f0, u_, q, T, t):   # one picture drawn on nothing, to know where things are. It leaves no trace: cloth, shake and names are put back
    import cloth, copy; K = {n: copy.deepcopy(v) for n, v in vars(cloth).items() if isinstance(v, (dict, list)) and n[0] != '_'}; S = [(o, copy.copy(o)) for o in (OA.POST, OA.CAM, NM.NOW)]; AN.CUTS.clear(); AN.FACE.clear(); rec = skia.PictureRecorder(); f0(rec.beginRecording(skia.Rect.MakeLTRB(-60, -60, 1980, 1140)), u_(t), t, T - q + t)
    for n, v in K.items(): o = getattr(cloth, n); o.clear(); o.update(v) if isinstance(v, dict) else o.extend(v)
    for o, v in S: o.clear(); o.update(v) if isinstance(v, dict) else o.extend(v)
def spot(f0, u_, q, T, who, part, t):   # where the wound is at the moment it opens
    LOSE.clear(); LOSE[who] = {part}; who == 'evenfall' and knights.GONE9.update({part: 0.}); dry(f0, u_, q, T, t)
    LOSE.clear(); knights.GONE9.clear(); a, n = AN.CUTS[(who, part if who == 'evenfall' else 'head' if part == 'head' else 'arm')]; V = CAMV[0]; o = v2(*V.at((0, 0), -4)); e = v2(*V.at((1, 1), -4)); w = v2(a[0] / 4, a[1] / 4); return v2(*((w - o) / (e - o))), v2(n[0], -n[1]) / max(1e-6, np.hypot(*n)), np.hypot(*n) / 4 / V.s / (1 / (1 - 4 / 300.))
def piece(c, V, who, part, a, O, U_, k, d, C, vx, vy, spin, grip=None, fade=None):   # -> where it is. It falls, jumps up once, rolls and lies
    r0 = 8.6 * k if part == 'head' else 3. * k; h0 = max(r0 + 1, O[1]); tl = (vy + np.sqrt(vy * vy + 2 * GR * (h0 - r0))) / GR; v2_ = .30 * np.sqrt(vy * vy + 2 * GR * (h0 - r0)); t2 = 2 * v2_ / GR
    def at(t):
        if t < tl: return O[0] + vx * t, h0 + vy * t - GR / 2 * t * t, spin * t
        b = t - tl; X = O[0] + vx * tl + .42 * vx * min(b, t2); R = spin * tl + .5 * spin * min(b, t2)
        if b < t2: return X, r0 + v2_ * b - GR / 2 * b * b, R
        s = 1 - np.exp(-4.2 * (b - t2)); g = .16 * vx * s; return X + g, r0, (R + np.degrees(-g / r0) * (part == 'head')) if part == 'head' else R + ((round(R / 180) * 180 - R) * min(1., (b - t2) / .07))
    x, h, rot = at(a); p = None
    with big(c) as p:
        if a > tl: X, Y = V.at((x, 0), 2); s = V.s; E = min(1, (a - tl) / .6); FX.shadow(AN.Pen(c), 4 * X, 4 * Y, 44 * s * k, .4) if 0 else None; p.fill(p.path([(X + (13 + 2 * np.sin(3 * z)) * k * s * E * np.cos(z) - 4 * d * s, Y + 3.4 * k * s * E * np.sin(z)) for z in np.linspace(0, 6.28, 22)[:-1]], 1), C[1])
        for i in range(3): f = .30 + .16 * i; strand(p, V, min(a, tl + .3), lambda t: at(t)[:2], lambda t, f=f, i=i: (vx * f + 9 * np.sin(13 * t + 2 * i) + 16 * (i - 1), (vy - GR * t) * f * .6), min(tl, .55), (2.3 - .5 * i) * k, 3 + i, C, .42, -4)
    X, Y = V.at((x, h), -4); s = 4 * V.s * k; c.save(); c.translate(4 * X, 4 * Y); c.scale(s * d, -s); c.rotate(float(rot)); tone = CAMV[1] if len(CAMV) > 1 else None; rim = PL.RIM.get(tone) if isinstance(tone, tuple) else None; c.saveLayer(None, skia.Paint(Alphaf=1. if not fade else float(1 - ease((a - fade[0]) / fade[1])))); p = AN.Pen(c, -1, max(AN.LINE, 1.5 / s)); W_ = AN.WEAR.get(who.split('_')[0])
    if who == 'evenfall':
        knights.stump_e(p, v2(0, 0), v2(-1, 0), 0.); p.part(p.path([(-1, 4.6), (9, 3.6), (19, 4.4), (22, -5), (17, -9), (13, -5), (8, -13), (4, -6), (-1, -8)], 1), 'dusk', 1.8, .6); knights.dusk_sword(p, v2(45, 9), (70, 20, 60, -30)[part], (52, 44, 48, 50)[part], part); p.part(p.tube([(18, 0), (31, 2.5), (43, 7.6)], (2.6, 3.1, 1.8)), 'bone_', 1.3, .6); p.part(p.path([v2(18, 0) + A(z) * 3.3 for z in range(0, 360, 60)], 1), 'horn_', 1, .5); [p.part(p.tube([(42, 7 + j), (45.6, 9 + j), (47, 8 + j * .5)], (1., .9, .5)), 'bone_', .5, .3) for j in (-1.8, 0, 1.8)]
    elif part == 'head':
        c.translate(0, 1.5); flesh(p, v2(-1.5, -11.2), v2(0, -1), 3.9); p.part(p.path([(-4.6, -5), (2.2, -5), (2.2, -11.4), (-4.8, -11.2)], 0), 'skin', 1, .4); old = M['skin']; M['skin'] = SR.WHO3.get(who.split('_')[0], (old,))[0]; AN.head(p, who, 'dead9', 0, (.1, .5), 0., .2); M['skin'] = old; AN.NOHEAD[0] = 0
        for g in HEADS.get(who, ()): g(p, .2, 0.)
    else:
        u = v2(1, 0); c.translate(-12, 0); E_ = v2(9, 0); H_ = E_ + v2(15.4 * np.cos(.5), 15.4 * np.sin(.5)); u = v2(np.cos(.5), np.sin(.5)); flesh(p, v2(0, 0), v2(-1, 0), 3.2); grip and (c.save(), c.translate(*map(float, H_)), c.rotate(70.), grip(AN.Pen(c, -1, p.w), 0., 0.), c.restore()); cu = W_.get('cuff', W_['sl']); p.part(p.tube([(0, 0), E_ * .6, E_], (4.4, 4.6, 3.8)), W_['sl'], 1.6, .6); p.part(p.tube([E_, E_ + u * 7, H_ - u * 2], (3.8, 3.5, 2.5)), W_['sl'], 1.5, .6); p.part(p.tube([H_ - u * 5.4, H_ - u * 2], (3., 2.9)), cu, .8, .4); n = v2(-u[1], u[0]); m = W_.get('hand', 'skin'); old = M['skin']; M['skin'] = SR.WHO3.get(who.split('_')[0], (old,))[0]
        p.part(p.path([H_ - u * 2.6 - n * 2.3, H_ + u - n * 3.1, H_ + u * 3 - n * 1.5, H_ + u * 3 + n * 1.9, H_ + u * .8 + n * 3., H_ - u * 2.6 + n * 2.3], 1), m, 1.3, .5); [p.stroke([H_ + u + n * k_, H_ + u * 2.8 + n * k_ * .95], .3, M[m][0], .9) for k_ in (-1.4, 0, 1.4)]; M['skin'] = old
    isinstance(tone, tuple) and AN.wash(c, tone, (0., 30.), (0., -10.)); c.restore(); c.restore(); return tl
def flesh(p, z, u, a):   # the end of it, as in anime.figure
    n = v2(-u[1], u[0])
    for f, o, col in ((1.16, 0, (54, 6, 20)), (1., 0, (150, 14, 32)), (.72, .2, (206, 34, 46)), (.4, .3, (250, 226, 200)), (.18, .4, (150, 40, 50))): p.fill(p.path([z + u * o + n * a * f * np.cos(g) + u * 1.9 * f * np.sin(g) for g in np.linspace(0, 6.28, 17)[:-1]], 1), col)
    [p.fill(p.tube([z + n * a * k, z + n * a * k * .9 + u * l * .6, z + n * a * k * .9 + u * l], (.8, .5, .7)), (150, 14, 32)) for k, l in ((-.7, 3.6), (.1, 5.), (.6, 2.8))]
HEADS = dict(tobin=[lambda p, w, t: look9.pot9()(p, w, t) if hasattr(look9, 'pot9') and 0 else knights.pot(p, w, t)]); AN.MOOD['dead9'] = (.5, -.9, .1, 'line')
def cutline(p, V, a, O, U_, d, L=34.):   # the stroke, seen only afterwards
    if 0 <= a < WAIT + .05: e = ease(a / .05); f = 1 - max(0, a - WAIT + .03) / .08; n = v2(-U_[1], U_[0]); n = n * np.sign(n[0] * d + 1e-6); A_, B_ = v2(*V.at(O - n * L, -8)), v2(*V.at(O + n * L * 1.2, -8)); B_ = A_ + (B_ - A_) * e; m = AN.unit(B_ - A_ + 1e-6); m = v2(-m[1], m[0]); [p.fill(p.path([A_, (A_ + B_) / 2 + m * w, B_, (A_ + B_) / 2 - m * w], 0), col) for w, col in ((1.5 * V.s * f, (255, 120, 120)), (.8 * V.s * f, (255, 255, 255)))]
SPOT = {}; HIT = {}   # who was struck how long ago: part1.act shows it in the face, and the head flies round a little after the body
def sever(c, V, q, T, who, part, t, d, o, key):   # everything that is seen of it, over the finished picture
    a = q - t; O, U_, k = SPOT[key]; E_ = who == 'evenfall'; C = INK9B if E_ else RED
    with big(c) as p: cutline(p, V, a, O, U_, d, 26 if part == 'head' or E_ else 17)
    if (b := a - WAIT) <= 0: return
    vx, vy, spin = o.get('v', (d * -70, 190, -d * 420)); piece(c, V, who, part, b, O + U_ * (9 if part == 'head' else 4) * k, U_, k * (AN.BUILD[who.split('_')[0]][7] if part == 'head' else .9 if E_ else 1), d, C, vx, vy, spin, o.get('grip'), o.get('fade'))
    wound(c, V, (who, part if E_ else 'head' if part == 'head' else 'arm'), b, k, C, o.get('long', 1.7), 9)
def wound(c, V, key, b, k, C, long=1.7, seed=9, z=-6):   # the heart goes on for a moment: three strong jets, each weaker than the one before, then it only runs
    if key not in AN.CUTS: return
    (X, Y), n = AN.CUTS[key]; m_ = c.getTotalMatrix(); X, Y = (X - m_.getTranslateX()) / m_.getScaleX(), (Y - m_.getTranslateY()) / m_.getScaleY(); o = v2(*V.at((0, 0), z)); e = v2(*V.at((1, 1), z)); W = (v2(X / 4, Y / 4) - o) / (e - o); n = v2(n[0], -n[1]) / max(1e-6, np.hypot(*n)); m = v2(-n[1], n[0]); beat = lambda t: np.exp(-1.25 * t) * (.22 + .78 * max(0., np.cos((t % .36) / .36 * np.pi * 1.15)) ** 1.5) * (1 - t / long)
    with big(c) as p:
        for i, (f, g) in enumerate(((1., 0.), (.82, .17), (.7, -.2), (.5, .34))): strand(p, V, b, lambda t, i=i: W + m * (i - 1.5) * .8 * k, lambda t, f=f, g=g: (n * np.cos(g + .09 * np.sin(23 * t)) + m * np.sin(g + .09 * np.sin(23 * t))) * 290 * f * beat(t) + (0, 30 * beat(t)), long, (2.7 - .45 * i) * k, seed + i, C, .55, z)
        G = V.at((W[0] + n[0] * 30 * min(1, 2 * b), 0), z); R = 15 * k * (1 - np.exp(-1.6 * b)) * V.s; W[1] < 400 and b > .25 and [p.fill(p.path([(G[0] + f * R * (1 + .2 * np.sin(3 * a_ + seed)) * np.cos(a_), G[1] + y + f * .25 * R * np.sin(a_)) for a_ in np.linspace(0, 6.28, 24)[:-1]], 1), col) for f, y, col in ((1., 0, C[1]), (.75, -.4, C[2]))]
def splash(p, a, x, y, seed, C):   # thrown against the picture in three frames: one torn blot, long thin rays, a cloud of small drops, and it starts to run
    r = np.random.default_rng(seed); e = float(np.clip((a + .03) / .09, 0, 1)) ** .5; X0, Y0 = 480 * x, 270 * y; Z = np.linspace(0, 6.283, 61)[:-1]; n1 = r.uniform(0, 6.28, 5); rim = lambda z: 62 + 11 * np.sin(3 * z + n1[0]) + 9 * np.sin(7 * z + n1[1]) + 7 * np.sin(11 * z + n1[2]); L = r.uniform(0, 1, (34, 4)); S_2 = r.uniform(0, 1, (110, 3)); D_ = r.uniform(0, 1, (7, 2))
    for c_, f, o in ((C[0], 1., 3.2), (C[1], 1., 0), (C[2], .74, -2.)):
        p.fill(p.path([(X0 + (rim(z) * f * e + o) * np.cos(z), Y0 + (rim(z) * f * e + o) * .86 * np.sin(z)) for z in Z], 1), c_)
        for b, l, g, h in L:   # rays: wide at the blot, a round drop at the end
            A = 6.283 * b; u = v2(np.cos(A), .86 * np.sin(A)); m = v2(-u[1], u[0]); q0, q1 = 40 * e, (80 + 190 * l ** 1.5) * e * (.9 if f < 1 else 1); w = (2.2 + 5 * g) * f + .5 * o; o_ = v2(X0, Y0); p.fill(p.path([o_ + u * q0 + m * w * 1.6, o_ + u * (q0 + .45 * (q1 - q0)) + m * w * .4, o_ + u * q1 + m * w * .55, o_ + u * (q1 + w), o_ + u * q1 - m * w * .55, o_ + u * (q0 + .45 * (q1 - q0)) - m * w * .4, o_ + u * q0 - m * w * 1.6], 1), c_)
        for b, l, g in S_2: A = 6.283 * b; R = (70 + 250 * l) * e; w = (.8 + 4.2 * g ** 3) * f + .4 * o; w > .3 and p.dot(X0 + R * np.cos(A), Y0 + .86 * R * np.sin(A), w, c_)
        a > .06 and [p.stroke([(X0 + 90 * (b - .5), Y0 + 30), (X0 + 90 * (b - .5), Y0 + 50 + (a - .06) * (300 + 600 * g))], (3. + 2 * g) * f + o * .5, c_) for b, g in D_]
def brow(w_):   # in the frame of the head, under the helmet: a cut over the eye that runs down beside the nose, a split lip, scratches
    def f(p, w, t):
        k = NOW.get(w_, 0.)
        if k <= 0: return
        p.clip(p.path([(-9, 2.6), (12, 2.9), (12, -14), (-9, -14)], 0)); p.stroke([(-2.6, -4.2), (-.4, -5.4)], .4, RED[2]); p.stroke([(-2., -5.8), (.2, -6.8)], .35, RED[1])
        if k > .45: [p.stroke([(a, 4), (a + .5, 1.2), (a + .2, -1.2), (a + .9, b)], z * q, c_) for a, b, q in ((3.3, -5.6, 1.), (4.5, -3.2, .6))[:1 + (k > .7)] for z, c_ in ((.72, RED[1]), (.34, RED[2]))]
        k > .25 and p.stroke([(3.3, -7.3), (3.1, -8.6)], .55, RED[2]); p.c.restore()
    return f
DRIP = np.array([1.5, 4, 2, 9, 3, 6.5, 2, 13, 4, 8, 2.4, 5, 2, 1])
def soaked(w_):   # on the body: one long cut across it, and it runs down in drips of different length
    def f(p, nk, U, sd, hc, hu, hs, hip, w, t, k_):
        k = NOW.get(w_, 0.)
        if k <= 0: return
        g = lambda a, b: hip + sd * a + U * b; x = np.linspace(-5, 5.4, 14); top = [(a, 19.6 - .78 * (a + 5)) for a in x]; L = DRIP * (.25 + .8 * min(1.1, k))
        for c_, e, o in ((RED[0], 1., .5), (RED[1], 1., 0), (RED[2], .55, -.3)): p.fill(p.path([g(a, b + .9 + o) for a, b in top] + [g(a, b - l * e - o) for (a, b), l in zip(top[::-1], L[::-1])], 0), c_)
    return f
def wear(who):
    b = who if who in KIT else who.split('_')[0]
    if b not in done: done.add(b); o = KIT[b]; KIT[b] = dict(o, over=both(o.get('over'), soaked(b), on2(brow(b))))
    return b
def dress(S, EV, HURT=None, CUT=None, NEAR=None):   # NEAR = {shot: [(from, to, who)]}: a close-up of that face inside a fight, the blow goes on meanwhile (director, 2 Jan)
    LOG.clear()   # a section imports others; only its own blood is heard
    HURT = HURT or {}; CUT = CUT or {}; NEAR = NEAR or {}; names = [s[0] for s in S]; assert not (bad := [k for k in {**EV, **HURT, **CUT, **NEAR} if k not in names]), bad
    for i, s in enumerate(S):
        LOG.extend((s[0], e[0], e[4], e[5] if len(e) > 5 else '') for e in EV.get(s[0], ()) if e[0] >= 0)
        E, H, X_ = EV.get(s[0], ()), {wear(w): l for w, l in HURT.get(s[0], {}).items() if w[0] != '@'}, CUT.get(s[0], ()); WE = {w[1:]: l for w, l in HURT.get(s[0], {}).items() if w[0] == '@'}; LOG.extend(z for x in X_ for z in ((s[0], x[0], .9, 'line'), (s[0], x[0] + WAIT, 2., 'off'), (s[0], x[0] + WAIT + .75, .5, 'falls')))
        def f(c, u, q, T, f0=s[2], E=E, H=H, i=i, X_=X_, WE=WE, N_=NEAR.get(s[0], ())):
            n_ = next((z for z in N_ if z[0] <= q < z[1]), None)
            NOW.clear(); NOW.update({w: (l if not isinstance(l, tuple) else l[1] * (q >= l[0])) for w, l in H.items()}); at_ = lambda l: l if not isinstance(l, tuple) else l[1] * (q >= l[0]); knights.WET9.clear(); knights.WET9.update({w: at_(l) for w, l in WE.items()}); LOSE.clear(); AN.CUTS.clear(); HIT.clear(); HIT.update({w: q - l[0] for w, l in H.items() if isinstance(l, tuple) and 0 <= q - l[0] < .5})
            for j, x in enumerate(X_):
                if q >= x[0] and (i, j) not in SPOT: SPOT[i, j] = spot(f0, lambda t: u * t / max(1e-6, q), q, T, x[1], x[2], x[0])
            for x in X_:
                if q - x[0] >= WAIT: LOSE.setdefault(x[1], set()).add(x[2]); x[1] == 'evenfall' and knights.GONE9.update({x[2]: 0.})
            K = [e for e in E if len(e) > 5 and 'kill' in e[5] and 0 <= q - e[0] < .085]; CAMV[0] = None
            if K: c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix([1.1, 2.2, .5, 0, -1.15, .1, .25, .05, 0, -.14, .1, .25, .08, 0, -.12, 0, 0, 0, 1, 0])))
            import faces9 as F9; b_ = n_ and F9.base(n_[2]); b_ = b_ if b_ in F9.WHO and n_[2] != 'corvin' else None; draw_ = lambda: f0(c, u, q, T)
            if b_: c.save(); c.translate(960, 560); c.scale(1.6, 1.6); c.translate(-960, -560)
            elif n_:
                dry(f0, lambda t: u, q, T, q); X, Y = AN.FACE.get(n_[2]) or AN.FACE[n_[2].split("_")[0]]; z = (n_[3] if len(n_) > 3 else 5.) / CAMV[0].s * (1 + .10 * (q - n_[0]) / (n_[1] - n_[0])); c.save(); c.translate(960, 560); c.scale(float(z), float(z)); c.translate(-X, -Y); CAMV[0] = None
            if b_: F9.big9(c, draw_, b_, T, (q - n_[0]) / (n_[1] - n_[0]), 1.06 / 1.6, None, int(NOW.get(n_[2], NOW.get(b_, 0)) > .25) + int(NOW.get(n_[2], NOW.get(b_, 0)) > .6), HIT.get(n_[2], HIT.get(b_)))
            else: f0(c, u, q, T)
            K and c.restore(); NOW.clear(); LOSE.clear(); AN.NOHEAD[0] = 0; V = CAMV[0]; [q >= x[0] and sever(c, V, q, T, x[1], x[2], x[0], x[3], x[4] if len(x) > 4 else {}, (i, j)) for j, x in enumerate(X_)]; knights.WET9.clear(); knights.GONE9.clear(); HIT.clear()
            for j, e in enumerate(E):
                t, x, h, d, k = e[:5]; o = e[5] if len(e) > 5 else ''; a = q - t; C = INK9B if 'ink' in o else RED; x = x() if callable(x) else x
                if a < 0: continue
                with big(c) as p: splash(p, a, x, h, 7 * i + j, C) if 'splash' in o else blood(p, V, a, x, h, d, k, 31 * i + 7 * j + 3, C, 1. if 'pool' in o else 0) if V is not None and a < 30 else None
            n_ and c.restore()
        f.__name__ = s[2].__name__ if hasattr(s[2], '__name__') else s[0]; S[i] = (s[0], s[1], f, *s[3:])
