# Battle effects, drawn the anime way: hard shapes that are big for a moment and then break up, never a soft puff. All in the 480 x 270 picture (y down), so the same effect works on the pixel film and, four times larger, on the anime one.
#   a = age 0..1 of the effect.  view.at(q, z) = where a point of the world is.    And the mountain pass at sunset for the anime version: pass_()
from anime import *
from circles import rings, INKS, _hex
out3 = lambda a: 1 - (1 - np.clip(a, 0, 1)) ** 3; sm = lambda u: (lambda v: v * v * (3 - 2 * v))(np.clip(u, 0, 1))
FIRE, STONE, WIND, LIGHT, STAR = (((140, 24, 30), (246, 92, 30), (255, 178, 50), (255, 246, 200)), ((74, 44, 66), (150, 98, 104), (222, 172, 142), (255, 228, 188)), ((24, 90, 64), (70, 190, 110), (170, 250, 170), (250, 255, 240)), ((60, 90, 190), (120, 180, 255), (200, 234, 255), (255, 255, 255)), ((130, 60, 10), (255, 168, 40), (255, 226, 120), (255, 255, 240)))
def plus(p, q, col, a, blur=0): p.c.drawPath(q, skia.Paint(AntiAlias=True, Color=C4(col, a), BlendMode=skia.BlendMode.kPlus, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, float(blur)) if blur else None))
def star(p, x, y, r, a, cols=STAR, seed=1, n=11):   # the blow itself: a jagged white star, hollow a moment later
    if not 0 <= a < 1: return
    j = np.random.default_rng(seed); R = r * (.55 + .75 * out3(a * 2.2)); f = lambda k, h: p.path([v2(x, y) + A(i * 180 / n + 17 * seed) * R * k * (j.uniform(.85, 1.35) if i % 2 == 0 else h) for i in range(2 * n)]); p.glow(x, y, R * 2.2, cols[1], .8 * (1 - a)); w = 1 - a
    p.c.save(); a > .35 and p.c.clipPath(f(.95 * (a - .35) / .65 * 1.25, .5), skia.ClipOp.kDifference, True); st = j.bit_generator.state
    for k, c in ((1.18, cols[0]), (1., cols[2]), (.72, cols[3])): j.bit_generator.state = st; p.fill(f(k * (.4 + .6 * w ** .3), .42), c)
    p.c.restore()
    for i in range(4): g = A(i * 90 + 17 * seed + 9); n_ = v2(-g[1], g[0]); l = R * (2.1 if i % 2 else 1.5) * w ** .5; p.fill(p.path([v2(x, y) + n_ * R * .10 * w, v2(x, y) + g * l, v2(x, y) - n_ * R * .10 * w, v2(x, y) - g * l * .7]), cols[3])
def ring(p, x, y, r, a, flat=.24, cols=STONE, w=.16):   # a shock wave: thick in front, thin behind
    if not 0 < a < 1: return
    R = r * out3(a); q = skia.Path(); t = w * (1 - a) ** .8; q.addOval(skia.Rect.MakeLTRB(x - R, y - R * flat, x + R, y + R * flat)); q.addOval(skia.Rect.MakeLTRB(x - R * (1 - t), y - R * flat * (1 - t * 1.6) - R * t * flat * .5, x + R * (1 - t), y + R * flat * (1 - t * 1.6) - R * t * flat * .5)); q.setFillType(skia.PathFillType.kEvenOdd); p.fill(q, cols[3], min(1, 1.6 * (1 - a))); plus(p, q, cols[2], .6 * (1 - a), 3)
def sparks(p, x, y, r, a, n=14, seed=1, ang=None, spread=70, cols=STAR, g=.35):
    if not 0 <= a < 1: return
    for q, u, v in np.random.default_rng(seed).uniform(0, 1, (n, 3)): w = A(ang + spread * (2 * q - 1)) if ang is not None else A(360 * q); d = lambda k: v2(x, y) + w * r * (.4 + 1.1 * u) * out3(k) + (0, g * r * k * k); h, t = d(a), d(max(0, a - .14 - .1 * v)); n_ = unit(h - t + 1e-6); n_ = v2(-n_[1], n_[0]) * r * .028 * (1 + v) * (1 - a); p.fill(p.path([t, h + n_, h + unit(h - t + 1e-6) * r * .06, h - n_]), cols[3 if v > .5 else 2])
def puffs(p, x, y, r, a, n=9, seed=1, dx=0., up_=.35, cols=STONE, flat=.55, size=.26):   # smoke as balls with a light side; they do not fade, they shrink and leave holes
    if not 0 < a < 1: return
    Z = []
    for q, u, v in np.random.default_rng(seed).uniform(0, 1, (n, 3)): e = out3(a * (.8 + .4 * v)); Z.append((x + (2 * q - 1 + dx) * r * (.25 + .75 * e), y - (u * flat + up_ * a * (1 + v)) * r * e, r * size * (.6 + .8 * v) * (.45 + .8 * out3(a * 2)) * np.clip(1.25 * (1 - a ** 4), 0, 1)))
    Z = [z for z in Z if z[2] > .6]; C_ = lambda f, ox=0, oy=0: (lambda q: ([q.addCircle(float(x_ + ox * r_), float(y_ + oy * r_), float(r_ * f)) for x_, y_, r_ in Z], q)[1])(skia.Path()); p.c.save()
    if a > .30: h = (a - .30) / .70; p.c.clipPath(C_(1.18 * h ** .8, .55 - .3 * h, .5 - .5 * h), skia.ClipOp.kDifference, True)   # eaten away from below: what is left are sickles
    p.fill(C_(1.08), cols[0]); p.fill(C_(1.), cols[1]); p.fill(C_(.80, -.14, -.16), cols[2]); p.fill(C_(.42, -.34, -.38), cols[3])
    done = []
    for i, (x_, y_, r_) in enumerate(sorted(Z, key=lambda z: -z[2])[:18]):   # ours: every big ball is a curl of an old print
        if r_ < 3.2: break
        if any(np.hypot(x_ - a_, y_ - b_) < .85 * (r_ + c_) for a_, b_, c_ in done): continue   # curls side by side, never through each other
        done.append((x_, y_, r_))
        s_ = 1 if i % 2 else -1; g = np.linspace(0, 1, 15); p.stroke([(x_ + s_ * r_ * (.90 - .74 * k) * np.cos(2.5 - 9.2 * k), y_ + r_ * (.90 - .74 * k) * np.sin(2.5 - 9.2 * k)) for k in g], max(.35, .085 * r_), cols[0], .85)
    p.c.restore()
def chunks(p, view, x, y, t, n=16, seed=1, v=1., sz=5., cols=((52, 40, 58), (112, 98, 96), (188, 172, 150))):   # stones that fly, fall and stay lying
    j = np.random.default_rng(seed); s = view.s
    for a, b, c, e, f in j.uniform(0, 1, (n, 5)):
        vx, vy, r = 420 * (a - .5) * v, (110 + 230 * b) * v, sz * (.4 + 1.2 * c * c); g = 620.; end = (vy + np.sqrt(vy * vy + 2 * g * max(1, y))) / g; k = min(t, end); q = view.at((x + vx * k, max(r * .5, y + vy * k - g / 2 * k * k)), 60 * (e - .5)); w = 360 * f + 900 * (e - .5) * k; P_ = np.array([v2(*q) + A(w + i * 60) * r * s * (.8 + .35 * ((i * 7 + int(9 * a)) % 3) / 2) for i in range(6)]); h = p.path(P_); p.stroke(h, 1.1, cols[0]); p.fill(h, cols[1]); p.fill(p.path(np.vstack([P_[[i for i in range(6) if P_[i, 1] <= np.median(P_[:, 1])]], [np.array(q)]])), cols[2])
def cracks(p, view, x, a, r=90, seed=3, z=0., hot=0.):   # the ground breaks away from the blow
    j = np.random.default_rng(seed)
    for i in range(6):   # few and short: the blow is the picture, not the crack
        w = i * 60 + j.uniform(-20, 20); q = [v2(x, z)]; [q.append(q[-1] + A(w + j.uniform(-34, 34)) * (1, .9) * r * j.uniform(.11, .22)) for _ in range(4)]; m = max(2, int(np.ceil(5 * np.clip(a * 3, 0, 1)))); P_ = [view.at((c[0], 0), c[1]) for c in q[:m]]; l = len(P_); up = [(X, Y + .1) for X, Y in P_]; w_ = [1.9 * view.s * (1 - k / l) for k in range(l)]; q_ = p.path(up + [(X, Y + b * 1.3) for (X, Y), b in zip(P_[::-1], w_[::-1])]); p.fill(q_, (52, 24, 48)); p.stroke([(X, Y + b * 1.5) for (X, Y), b in zip(P_, w_)], .5, (255, 196, 150), .9, 0); hot and plus(p, q_, (255, 120, 30), hot, 1.5)
def smear(p, out, inn, cols=STAR, a=1.):   # the path of a blade: white inside, a hard coloured edge
    if len(out) < 2: return
    n = len(out); O, I_ = np.array(out), np.array(inn); q = p.path(np.vstack([O, I_[::-1]]), 0); plus(p, q, cols[1], .7 * a, 4); p.fill(q, cols[2], a); M_ = I_ + (O - I_) * (.18 + .55 * (1 - np.linspace(0, 1, n)))[:, None]; p.fill(p.path(np.vstack([O * .985 + I_ * .015, M_[::-1]]), 0), cols[3], a)
def radial(p, x, y, T, n=60, r0=95, col=(255, 255, 255), a=1., len_=1.):   # everything runs to one point
    j = np.random.default_rng(int(T * 24))
    for q, u, v in j.uniform(0, 1, (n, 3)): w = A(360 * q); R = r0 * (1 + .7 * u); e = v2(-w[1], w[0]) * (.5 + 2.6 * v); b = v2(x, y) + w * (1.7, 1.) * R; p.fill(p.path([b, v2(x, y) + w * 420 * len_ + e, v2(x, y) + w * 420 * len_ - e]), col, a * (.35 + .6 * v))
def streaks(p, T, ang=0., n=26, col=(255, 255, 255), a=.8, v=2600, box=(0, 0, 480, 270)):   # the world rushing past
    j = np.random.default_rng(7); d = A(ang) * (1, -1); m = v2(-d[1], d[0])
    for q, u, w in j.uniform(0, 1, (n, 3)): l = 60 + 170 * u; s_ = ((q * 900 - v * (.6 + .8 * w) * T) % 900) - 210; c = v2(240, 135) + d * (s_ - 240) + m * (300 * (j.uniform() - .5)); e = m * (.35 + .9 * w); p.fill(p.path([c - d * l / 2, c + e, c + d * l / 2, c - e]), col, a * (.3 + .7 * w))
def bolt(p, x, y, r, dx, dy, T, cols=FIRE):   # a flying fire: tongues that trail
    d = unit(v2(dx, dy)); n = v2(-d[1], d[0]); p.glow(x, y, r * 4, cols[1], .9); w = lambda i, o: np.sin(T * 60 + i * 2.1 + o)
    for k, c in ((1.25, cols[0]), (1., cols[1]), (.72, cols[2]), (.42, cols[3])): p.fill(p.path([v2(x, y) + d * r * k, v2(x, y) + (d * .5 + n * .9) * r * k, v2(x, y) + n * r * k - d * r * .6 * k, v2(x, y) - d * r * (2.0 + .4 * w(0, k)) * k + n * r * .5, v2(x, y) - d * r * (1.6) * k + n * .2 * r, v2(x, y) - d * r * (4.2 + .7 * w(1, k)) * k, v2(x, y) - d * r * 1.7 * k - n * .3 * r, v2(x, y) - d * r * (2.4 + .5 * w(2, k)) * k - n * r * .7, v2(x, y) - n * r * k - d * r * .5 * k, v2(x, y) + (d * .5 - n * .9) * r * k], 1), c)
def boom(p, x, y, r, a, seed=1, cols=FIRE):   # an explosion in four colours that tears open from inside
    if not 0 < a < 1: return
    j = np.random.default_rng(seed); B = [(A(q * 360) * (.15 + .75 * u), .34 + .30 * v, v) for q, u, v in j.uniform(0, 1, (13, 3))]; e = out3(a * 1.7); p.glow(x, y, r * 2.4, cols[1], .9 * (1 - a)); hole = np.clip((a - .30) / .7, 0, 1)
    for k, c, o in ((1.16, cols[0], 0), (1., cols[1], 0), (.78, cols[2], .06), (.5, cols[3], .12)):
        z = k * (1 - hole * (.3 + .9 * (1.16 - k)));
        if z <= .05: continue
        q = skia.Path(); [q.addCircle(float(x + b[0] * r * e), float(y + (b[1] - o - .35 * a) * r * e), float(max(0, f * r * z * (.35 + .65 * e) * (1 - hole * v * .5)))) for b, f, v in B]; p.c.save(); hole and p.c.clipPath((lambda h_: ([h_.addCircle(float(x + (b[0] * r + .3 * f * r) * e), float(y + (b[1] - .35 * a + .25 * f) * r * e), float(f * r * 1.15 * hole)) for b, f, v in B], h_)[1])(skia.Path()), skia.ClipOp.kDifference, True); p.fill(q, c); p.c.restore()
    sparks(p, x, y, r * 1.7, a, 16, seed + 3, cols=cols)
def mcircle(p, name, x, y, r, t, grow=1., flat=1., power=1., lit=1, rot=0.):
    if grow <= 0 or power <= 0: return
    a, b = INKS[name]; ink = _hex(a) + _hex(b); p.glow(x, y, r * 1.3, ink[1], .35 * power) if flat > .6 else None; L_ = []
    for strokes, sp, z, t0 in sorted(rings(name, lit), key=lambda q: q[2]):
        u = np.clip((grow - t0) / .24, 0, 1)
        if u <= 0: continue
        an = np.radians((t * sp * 360 + 180) % 360 - 180 + rot); k = r * (.72 + .28 * (1 - (1 - u) ** 3)); M_ = np.array(((np.cos(an), -np.sin(an)), (np.sin(an), np.cos(an))))
        for s in strokes: q = s[0] @ M_.T; q = q if len(s) > 2 or u == 1 else q[:max(2, int(len(q) * u))]; L_.append((np.stack([x + q[:, 0] * k, y + q[:, 1] * k * flat], 1), s[1], len(s) > 2))
    al = skia.Path(); [al.addPoly([skia.Point(*map(float, z)) for z in q], f) for q, c, f in L_]; p.c.drawPath(al, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=max(1.2, r * .03), Color=C4(ink[2], .55 * min(1, power)), BlendMode=skia.BlendMode.kPlus, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(1., r * .035))))
    for q, c, f in L_: g = p.path(q, 0, f); f and p.fill(g, ink[c]); p.stroke(g, (.45, .7, .9, .8, .6, .8)[c] * max(.6, r / 60), ink[min(c + (c < 3), 5) if c < 3 else c], min(1, power))
def shield_dome(p, x, y, r, T, a, cols=LIGHT): q = p.path([v2(x, y) + A(i * 60 + 30) * r for i in range(6)]); plus(p, q, cols[1], .22 * a); [plus(p, p.path([v2(x, y) + A(i * 60 + 30) * r * k for i in range(6)]), cols[1], .12 * a) for k in (.8, .5)]; p.stroke(q, 1.8, cols[3], a); p.stroke(q, 5, cols[1], .35 * a)
# ---- the pass at sunset, painted
CLOUDS = [(x, y, k) for x, y, k in zip(np.random.default_rng(12).uniform(0, 900, 11), np.random.default_rng(13).uniform(28, 128, 11), np.random.default_rng(14).uniform(.5, 1.35, 11))]
def pass_(c, view, T, GY=236, HZ=176, blur=0.):   # c already scaled so that the picture is 480 x 270
    p = Pen(c, -1, .4); hz = view.at((0, 0), 1e6)[1]; s = view.s; cx = view.cx; L_ = lambda y0, y1, cs, ps: skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, float(y0)), (0, float(y1))], [C4(hx(z)) for z in cs], ps)); c.drawRect(skia.Rect.MakeLTRB(-60, -60, 540, hz + 2), L_(hz - 230, hz, ('2c2a72', '6a3a8c', 'd0588a', 'ff8a62', 'ffd890'), [0, .30, .56, .80, 1.]))
    sx, sy = 104 - cx * s * .05, hz - 46; p.glow(sx, sy, 210, (255, 190, 90), .75); p.dot(sx, sy, 25, (255, 250, 220)); p.glow(sx, sy, 60, (255, 240, 170), .8)
    for i, (x, y, k) in enumerate(CLOUDS):
        X = (x - cx * s * (.05 + .03 * k) - 5 * T * k) % 900 - 200; Y = hz - 60 - y * (.6 + .4 * s); j = np.random.default_rng(i); q = skia.Path(); w = 64 * k
        for a, u, e_ in [(a, u, 0) for a, u in j.uniform(0, 1, (12, 2))] + [(a, u, 1) for a, u in j.uniform(0, 1, (26, 2))]: q.addCircle(float(X + w * (2 * a - 1)), float(Y - (13 + 15 * e_) * k * u * (1 - (2 * a - 1) ** 2)), float((7 + 12 * u * (1 - (2 * a - 1) ** 2)) * k * (1 - .62 * e_)))
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-60, -60, 540, float(Y + 5 * k)), skia.ClipOp.kIntersect, True); p.fill(q, (176, 78, 134)); c.save(); c.clipPath(moved(q, 7 * k, 8 * k), skia.ClipOp.kDifference, True); c.drawColor(C4((255, 150, 120), 0)); p.fill(q, (255, 146, 122)); c.restore(); c.save(); c.clipPath(moved(q, 3 * k, 3.4 * k), skia.ClipOp.kDifference, True); p.fill(q, (255, 224, 170)); c.restore(); c.restore(); c.drawRect(skia.Rect.MakeLTRB(X - w * 1.5, Y + 4.2 * k, X + w * 1.6, Y + 5.2 * k), skia.Paint(Color=C4((255, 190, 150), .5)))
    for sd, par, h, w, cs in ((3, .10, 74, 118, ('8a4a92', 'c86a92', 'ff9c86')), (8, .2, 44, 82, ('4c2a66', '7a3a72', 'd8627a'))):   # jagged, the sun's side lit
        j = np.random.default_rng(sd).uniform(0, 1, (40, 3)); b, m, l = map(hx, cs); o = cx * s * par
        for i in range(-2, 9): I = i + int(o // w); a = j[I % 40]; X = (I + .5 + .5 * a[0]) * w - o; t = h * (.55 + .7 * a[1]) * (.6 + .4 * s); W_ = w * (.9 + .5 * a[2]); pk = v2(X, hz - t); q = p.path([(X - W_, hz + 3), (X - W_ * .55, hz - t * .42), (X - W_ * .3, hz - t * .55), pk, (X + W_ * .12, hz - t * .82), (X + W_ * .5, hz - t * .45), (X + W_, hz + 3)]); p.fill(q, b); p.clip(q); p.fill(p.path([pk, pk + (3, t * .3), pk + (-W_ * .12, t * .5), pk + (W_ * .05, t), (X - W_, hz + 3), (X - W_, hz - t)]), m); p.fill(p.path([pk, pk + (-W_ * .06, t * .26), pk + (-W_ * .2, t * .42), pk + (-W_ * .34, t * 1.), pk + (-W_ * .7, t), (X - W_, hz - t)]), l, .75); c.restore()
    [p.stroke([(X, Y), (X + 3, Y - 1.6 - np.sin(T * 9 + i)), (X + 5, Y), (X + 7, Y - 1.6 - np.sin(T * 9 + i)), (X + 10, Y)], .55, (70, 30, 80)) for i, (X, Y) in enumerate(((190 + 9 * T, 60), (204 + 9 * T, 54), (176 + 8 * T, 70), (330 + 7 * T, 40)))]
    c.drawRect(skia.Rect.MakeLTRB(-60, hz - 16, 540, hz + 1), L_(hz - 16, hz, ('ffb08a', 'ffc890'), None) if False else skia.Paint(Color=C4((255, 190, 140), .28))); c.drawRect(skia.Rect.MakeLTRB(-60, hz, 540, 340), L_(hz, hz + 95, ('f2a088', 'c87484', '8c4c74', '6a3a64'), [0, .22, .7, 1.])); j = np.random.default_rng(21).uniform(0, 1, (150, 5)); F = 900.
    for a, b, u, v, e in j:   # flat stones, slabs of light, cracks: the ground runs away from us
        z = -120 + 900 * b * b; x = a * F; x += F * round((cx - x) / F); X, Y = view.at((x, 0), z); k = s / (1 + z / 300)
        if not (-80 < X < 560 and Y < 300): continue
        w, h_ = (12 + 46 * u) * k, (1.2 + 3.4 * v) * k; p.fill(p.path([(X - w, Y), (X - w * .4, Y - h_), (X + w * .5, Y - h_ * .8), (X + w, Y + h_ * .1), (X + w * .3, Y + h_), (X - w * .5, Y + h_ * .7)]), (255, 178, 142) if e > .62 else (92, 44, 82), .55 if e > .62 else .38)
    for i, (a, b, u, v, e) in enumerate(j[:42]):
        z = -90 + 620 * b; x = v * F; x += F * round((cx - x) / F); X, Y = view.at((x, 0), z); k = s / (1 + z / 300); r = (3 + 11 * u * u) * k
        if -40 < X < 520: p.fill(p.path([(X - r, Y + .5), (X + r * 4, Y + r * .7), (X + r * 1.2, Y + 1)]), (70, 30, 66), .5); p.part(p.path([(X - r * 1.2, Y), (X - r * .9, Y - r * .7), (X - r * .1, Y - r * 1.1), (X + r * .8, Y - r * .8), (X + r * 1.3, Y)]), ((48, 24, 54), (104, 58, 92), (176, 108, 118), (255, 206, 160)), r * .5, r * .16, .8)
    ruins(p, view); tufts(p, view, T)
def ruins(p, view):   # what stood here before: broken columns with his sign, swords nobody came back for
    for i, (x, z, h, t) in enumerate(((-330, 210, 92, 6), (-190, 330, 130, -4), (30, 420, 150, 3), (250, 300, 104, -7), (390, 200, 70, 12), (-90, 170, 0, 14), (330, 120, 0, -16), (-420, 120, 0, 9), (520, 340, 120, 5))):
        x += 900 * round((view.cx - x) / 900); k = view.s / (1 + z / 300); X, Y = view.at((x, 0), z); hz = min(.62, z / 560); C_ = lambda c: tuple(a * (1 - hz) + b * hz for a, b in zip(c, (232, 128, 124))); m = tuple(C_(c) for c in ((40, 22, 50), (92, 56, 88), (158, 104, 116), (255, 196, 152)))
        if not -90 < X < 570: continue
        U = A(90 + t); s_ = v2(U[1], -U[0]); q = lambda a, b: v2(X, Y) + (s_ * a + U * b) * k * (1, -1); fl = lambda P_: p.path([q(*a) for a in P_]); p.fill(p.path([(X - 14 * k, Y), (X + (h or 40) * 1.3 * k, Y + 9 * k), (X + 16 * k, Y + 2 * k)]), (70, 24, 66), .35)
        if h:
            c_ = p.part(fl([(-13, 0), (-12, h * .62), (-13.6, h * .8), (-6, h * .96), (-1, h * .84), (5, h), (10, h * .74), (12, h * .5), (13, 0)]), m, 7 * k, 1.6 * k, .8); p.part(fl([(-18, 0), (-17, 9), (17, 9), (18, 0)]), m, 3 * k, k, .8); p.clip(c_); [p.stroke([q(a, 9), q(a, h)], 1.2 * k, m[1], 1, 0) for a in (-7, -2, 3, 8)]; [p.stroke([q(-13, h * b), q(-2, h * b - 3), q(13, h * b + 2)], .9 * k, m[0], 1, 0) for b in (.3, .55)]; p.c.restore(); [p.part(fl([(a, 0), (a + 2, 6), (a + 9, 7), (a + 12, 0)]), m, 2 * k, .8 * k, .7) for a in (20, -34)]
        else: p.part(fl([(-1.8, 0), (-1.8, 34), (1.8, 34), (1.8, 0)]), m, k, .6 * k, .7); p.part(fl([(-8, 34), (-8, 37), (8, 37), (8, 34)]), m, k, .6 * k, .7); p.part(fl([(-1.2, 37), (-1.2, 48), (1.2, 48), (1.2, 37)]), m, .8 * k, .4 * k, .7); p.fill(fl([(1, 46), (14, 42), (22, 36), (10, 38), (1, 40)]), C_((190, 50, 60)))
def tufts(p, view, T):   # dry grass, all in one wind
    for i, (a, b, u) in enumerate(np.random.default_rng(33).uniform(0, 1, (46, 3))):
        z = -95 + 420 * b; x = a * 900; x += 900 * round((view.cx - x) / 900); X, Y = view.at((x, 0), z); k = view.s / (1 + z / 300)
        if -20 < X < 500: [p.stroke([(X + e * k * 1.4, Y), (X + (e * 2 + 3 + np.sin(T * 3 + i + e * .4)) * k, Y - (5 + 5 * u) * k), (X + (e * 3 + 8 + 2.4 * np.sin(T * 3 + i + e * .4)) * k, Y - (8 + 7 * u) * k)], .75 * k, ((96, 44, 84), (190, 100, 96), (255, 190, 130))[(e + i) % 3], .95) for e in range(-2, 3)]
def shadow(p, x, y, r, a=.45): p.fill(p.path([(x + r * np.cos(w) * (1.2 if np.cos(w) > 0 else .8), y + r * .16 * np.sin(w)) for w in np.linspace(0, 2 * np.pi, 24)[:-1]], 1), (60, 22, 60), a)
