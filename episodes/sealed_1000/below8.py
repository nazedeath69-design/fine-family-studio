# What was under the lock. Nobody ever sees more of it than a HAND, an EYE and a CROWN, all of black stone, older than the city: cousins of our golem (moss, the sign of the seven branches), only the light in their cracks is cold. And the square after the knock.
#   hand8(c, V, T, x, y, rot, open, z=, k=, lit=, arm=, hurt=)   (x, y) = the middle of its palm, which looks DOWN when rot is 0; fingers to the left (d=-1) or right (d=1), the arm goes up and away behind. open 1 = flat, 0 = a fist. 250 units from wrist to finger tip, as long as the golden man is tall
#   eye8(c, V, T, x, y, r, open, look=(0, 0), z=, lit=, wide=)   crown8(c, V, T, x, y, rot, z=, k=, lit=, gone=)   (x, y) = middle of its lower edge; 330 wide. gone = how many of the seven points are broken off already
#   square8(c, V, T, snow=1, split=1, ...)   python3 below8.py out.png = a look at all of it
from jubilee import *
BLK8 = tuple(hx(z) for z in '05060f 1a1c30 34384f 6a7290'.split()); BLK8_ = tuple(hx(z) for z in '05060f 111322 232638 454c68'.split()); MOSS8 = tuple(hx(z) for z in '0c1a1c 1c3a38 2f5a4c 5c8c66'.split()); COLDL = (70, 60, 220), (130, 130, 255), (226, 226, 255)
def stone8(p, P_, seed=1, m=BLK8, moss=.6, lit=1., crack=1, kk=6.):   # one block: no edge straight, chips out of it, moss on what points up, cold light in one crack
    j = np.random.default_rng(seed); P_ = [v2(*a) for a in P_]; n = len(P_); C = sum(P_) / n; L = []
    for a, b in zip(P_, P_[1:] + P_[:1]): w = np.hypot(*(b - a)); u = (b - a) / max(w, 1e-6); N = v2(-u[1], u[0]); L += [a + (b - a) * .06 + N * j.uniform(-.02, .02) * w, a + (b - a) * j.uniform(.35, .6) + N * j.uniform(-.045, .045) * w]
    q = p.part(p.path(L, 0), m, kk, 1.3); p.clip(q); R = np.mean([np.hypot(*(a - C)) for a in P_])
    for i in range(3): a = C + A(j.uniform(0, 360)) * R * j.uniform(.2, .8); p.fill(p.path([a + A(z + j.uniform(-20, 20)) * R * j.uniform(.07, .17) for z in (0, 90, 180, 270)], 0), m[1 if i % 2 else 3], .75 if i % 2 else .35)
    if moss:
        for i, (a, b) in enumerate(zip(L, L[1:] + L[:1])):
            N = b - a
            if N[0] * (1 if sum((x[0] * y[1] - y[0] * x[1]) for x, y in zip(L, L[1:] + L[:1])) < 0 else -1) > .55 * np.hypot(*N) and j.uniform() < moss: u = np.linspace(0, 1, 6); p.fill(p.path([a + N * z for z in u] + [a + N * z - (0, R * (.05 + .17 * j.uniform()) * (1 + (e % 2))) for e, z in enumerate(u[::-1])], 1), MOSS8[2]); p.stroke([a + N * z - (0, .6) for z in u], 1.2, MOSS8[3], .8)
    if crack and lit > .02:
        g = j.uniform(0, 360); K = [C + A(g) * R * .95, C + A(g + 24) * R * .5, C + A(g - 30) * R * .12, C + A(g + 196) * R * .45]; p.fill(p.tube(K, (R * .05, R * .035, R * .03, .2)), (4, 4, 14)); p.fill(p.tube(K, (R * .03, R * .02, R * .018, .1)), COLDL[1], lit); p.glow(*K[1], R * 1.1, COLDL[0], .5 * lit)
    p.c.restore(); return q
def rune8(p, x, y, r, rot=0., lit=1.):   # the stem with the seven branches: the same sign as in the golems and in the sword
    c = p.c; c.save(); c.translate(float(x), float(y)); c.rotate(float(rot)); S_ = [[(0, -r), (0, r)]] + [[(0, r * h), (s * r * .55, r * (h + .22)), (s * r * .55, r * (h + .55))] for h in (-.55, -.1, .35) for s in (-1, 1)] + [[v2(np.cos(a), np.sin(a)) * r * 1.3 for a in np.linspace(a0, a0 + 2.1, 9)] for a0 in (-1.05, 2.1)]
    [p.stroke(s, r * .17, (4, 4, 14), 1, 0) for s in S_]; lit > .02 and (p.glow(0, 0, r * 2.6, COLDL[0], .7 * lit), [p.stroke(s, r * .085, COLDL[1], lit, 0) for s in S_], [p.stroke(s, r * .03, COLDL[2], lit, 0) for s in S_]); c.restore()
def hand8(c, V, T, x, y, rot=0., open=1., z=0., k=1., d=-1, lit=1., arm=1., hurt=0., sh=1):   # drawn with the fingers to the left, palm down at y = 0
    if sh and y < 260:
        with big(c) as p: X, Y = V.at((x - d * 10, 0), z); a_ = (1 - max(0, y) / 300); p.fill(p.path([(X + 165 * k * (1.2 - .3 * a_) * V.s * np.cos(t), Y + 24 * k * V.s * np.sin(t)) for t in np.linspace(0, 6.28, 29)[:-1]], 1), (5, 5, 24), .30 + .35 * a_)
    with world(c, V, x, z) as p0:
        c.translate(0, float(y)); c.rotate(float(rot)); c.scale(float(-d * k), float(k)); p = AN.Pen(c, 1 if d < 0 else -1, max(.9, 1.1 / (V.s * k))); lk = lit * (.82 + .18 * np.sin(T * 2.3))
        if arm:   # it goes up into the dark, block on block
            for i, (a, b, w0, w1) in enumerate(((3, 4, 50, 58), (2, 3, 46, 50), (1, 2, 42, 46), (0, 1, 38, 42))): A0, A1 = (v2(66 + 44 * t_, 34 + 78 * t_ + 4 * t_ * t_) for t_ in (a - .06, b + .03)); u = unit(A1 - A0); N = v2(-u[1], u[0]); stone8(p, [A0 + N * w0, A1 + N * w1, A1 - N * w1, A0 - N * w0], 20 + a, BLK8_ if a % 2 else BLK8, .8, lk * (1 - .18 * a), 1, 11); a == 1 and rune8(p, *(A0 + (A1 - A0) * .5), 17, np.degrees(np.arctan2(u[1], u[0])) - 90, lk)
        cl = 1 - open; B = [(-62, 42, .92, 31), (-70, 32, 1.0, 33), (-74, 21, 1.02, 35), (-66, 9, .92, 37)]   # four fingers, the far ones first: root x, root height, length, seed
        def finger(i):
            bx, by, l, sd = B[i]; h = v2(bx, by + 10); g = 176 - 4 * i + 10 * open; W_ = (21, 18.5, 16, 11); S_ = (58 * l, 48 * l, 42 * l)
            for s_ in range(3):
                e = h + A(g) * S_[s_]; u = A(g); N = v2(-u[1], u[0]); w0, w1 = W_[s_] * .96, W_[s_ + 1]
                if s_ == 2: stone8(p, [h + N * w0, e - u * 14 + N * w1, e + u * 8 - N * 2, e - u * 10 - N * w1, h - N * w0], sd * 3 + s_, BLK8 if i > 1 else BLK8_, .5, lk * (i > 1), i == 2, 5)
                else: stone8(p, [h + N * w0, e + N * w1, e - N * w1, h - N * w0], sd * 3 + s_, BLK8 if i > 1 else BLK8_, .9 - .3 * s_, lk * (i > 1), 1, 6)
                p.part(p.path([e + A(t) * w1 * .80 for t in range(0, 360, 45)], 0), BLK8_, 4, 1.) if s_ < 2 else None; h = e + u * 2; g += 16 * open + 20 + cl * (66 if s_ == 0 else 62)
        [finger(i) for i in (0, 1, 2)]
        stone8(p, [(-84, 12), (-78, 52), (-30, 74), (30, 78), (78, 62), (96, 26), (84, 2), (30, -5), (-40, -3)], 3, BLK8, 1., lk, 1, 13); stone8(p, [(-62, 20), (-52, 54), (0, 62), (14, 30), (-8, 12)], 5, BLK8, .7, 0, 0, 7); rune8(p, 38, 36, 19, -8, lk)
        if hurt > 0:   # split by what hit it
            for i, a in enumerate((-160, -112, -64, -20, 24, 66, 112, 158)): K = [v2(4, 30) + A(a + 14 * np.sin(3 * i + e)) * (4 + 13 * e * min(1, hurt * 1.4) * (1 + .3 * (i % 2))) for e in range(4)]; p.fill(p.tube(K, (3, 2.4, 1.6, .2)), (4, 4, 14)); p.fill(p.tube(K, (1.7, 1.2, .8, .1)), (255, 232, 170), min(1, 2 * hurt)); p.glow(*K[1], 30, (255, 190, 90), .5 * hurt)
        finger(3)
        t0 = v2(-4, 6); g = 212 + 30 * open - 30 * cl; [(stone8(p, [t0 + v2(-A(g_)[1], A(g_)[0]) * w0, t0 + A(g_) * l + v2(-A(g_)[1], A(g_)[0]) * w1, t0 + A(g_) * l - v2(-A(g_)[1], A(g_)[0]) * w1, t0 - v2(-A(g_)[1], A(g_)[0]) * w0], 50 + n, BLK8, .5, lk, n == 0, 6), t0.__iadd__(A(g_) * l)) for n, (g_, l, w0, w1) in enumerate(((g - 28 * open, 46 - 14 * open, 21, 17), (g - 50 * open - 10 * cl, 38 - 8 * open, 16, 8)))]
def eye8(c, V, T, x, y, r=60., open=1., look=(0., 0.), z=0., lit=1., wide=0.):   # no lid, no lashes: two rows of stones that part, and behind them it is cold
    with world(c, V, x, z) as p:
        c.translate(0, float(y)); p = AN.Pen(c, -1, max(.9, 1.1 / V.s)); o = max(.02, open); U_ = np.linspace(-1, 1, 15); up_ = [v2(t * 1.5, .78 * o * (1 - t * t) ** .8) * r for t in U_]; lo = [v2(t * 1.5, -.55 * o * (1 - t * t) ** .8) * r for t in U_]
        lit and p.glow(0, 0, 3.4 * r, COLDL[0], .75 * lit * min(1, .25 + o)); hole = p.path(up_ + lo[::-1], 0); p.fill(hole, (4, 3, 16)); p.clip(hole); e = v2(*look) * r * (.55, .25); R = r * (.66 - .10 * wide)
        p.glow(*e, 1.6 * r, COLDL[0], lit)
        for m_, n, a_, col in ((1., 9, 16, (58, 48, 170)), (.80, 7, -22, (112, 104, 246)), (.56, 5, 30, (190, 188, 255))): [p.fill(p.path([e + A(a) * R * m_ for a in np.linspace(g, g + 300 / n, 5)] + [e + A(a) * R * (m_ - .16) for a in np.linspace(g + 300 / n, g, 5)], 0), col, lit) for i in range(n) for g in [360 * i / n + a_ * T]]   # an iris of broken rings that turn against each other
        s = .5 - .22 * wide; p.fill(p.path([e + v2(0, .95) * R, e + v2(.17 * s * 2, .3) * R, e + v2(.10 * s * 2, .05) * R, e + v2(.24 * s * 2, -.2) * R, e + v2(0, -.95) * R, e + v2(-.20 * s * 2, -.35) * R, e + v2(-.09 * s * 2, 0) * R, e + v2(-.22 * s * 2, .25) * R], 0), (3, 2, 12)); p.fill(p.path([v2(*a) + (0, -.18 * r) for a in up_] + up_[::-1], 0), (3, 2, 14), .7); p.c.restore()
        j = np.random.default_rng(4)
        for s_, E_ in ((1, up_), (-1, lo)):
            for i in range(0, 14, 2): a, b = E_[i], E_[i + 2]; h = r * (.30 + .26 * np.sin(np.pi * (i + 1) / 14) + .10 * j.uniform()) * (1. if s_ > 0 else .8); stone8(p, [a + (0, -1.5 * s_), b + (0, -1.5 * s_), b * (1.07, 1) + (0, s_ * h), a * (1.07, 1) + (0, s_ * h * (1 + .25 * j.uniform()))][::s_], 60 + i + (s_ > 0) * 20, BLK8 if s_ > 0 else BLK8_, .7 * (s_ > 0), .8 * lit, i % 4 == 0, 5)
CP8 = [(-150, 74), (-104, 106), (-54, 134), (0, 168), (54, 134), (104, 106), (150, 74)]   # seven points, the middle one highest. Once there was a star on each
def crown8(c, V, T, x, y, rot=0., z=0., k=1., lit=1., gone=0):
    with world(c, V, x, z) as p:
        c.translate(0, float(y)); c.rotate(float(rot)); c.scale(float(k), float(k)); p = AN.Pen(c, -1, max(.9, 1.1 / (V.s * k))); lk = lit * (.8 + .2 * np.sin(T * 1.9 + 1)); lit and p.glow(0, 60, 260, COLDL[0], .30 * lk)
        for i in sorted(range(7), key=lambda i: -abs(i - 3)):
            X, H = CP8[i]; l = X * .07; br = i in (1, 5, 3)[:gone] or i == 5; w = 27 - 2 * abs(i - 3)
            if br: stone8(p, [(X - w, 20), (X - w * .74 + l, 52), (X - w * .3 + l, 44), (X + l, 60), (X + w * .5 + l, 46), (X + w, 20)], 80 + i, BLK8, .6, lk, 1, 7)
            else: stone8(p, [(X - w, 20), (X - w * .80 + l, H * .55), (X + 2.2 * l, H), (X + w * .80 + l, H * .55), (X + w, 20)], 80 + i, BLK8 if i % 2 else BLK8_, .5, lk, 1, 8); rune8(p, X + l * .9, H * .50, 9 + 2 * (i == 3), -l * .8, lk)
        for i in range(6): a, b = -166 + 55.4 * i, -166 + 55.4 * (i + 1); f = lambda u: 9 * (u / 166) ** 2; stone8(p, [(a + 1, f(a)), (a + 2, 32 + f(a)), (b - 2, 32 + f(b)), (b - 1, f(b))], 90 + i, BLK8 if i % 2 else BLK8_, .9, lk, i % 2, 7)
        for i in range(5): X = -120 + 60 * i; p.fill(p.tube([(X, 2), (X + 2 * np.sin(T + i), -14 - 7 * (i % 3)), (X - 1 + 4 * np.sin(T + i), -24 - 12 * (i % 3))], (3, 2, .3)), MOSS8[2])   # moss hangs from it
def dark8(c, V, x, y, rx, ry, z=0., a=.9):   # what is between hand, eye and crown: nothing anybody could describe
    with big(c) as p:
        X, Y = V.at((x, y), z); s = V.s * kz(z); [c.drawOval(skia.Rect.MakeLTRB(X - rx * k * s, Y - ry * k * s, X + rx * k * s, Y + ry * k * s), skia.Paint(AntiAlias=True, Color=C4((5, 4, 20), float(a * q)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, float(max(.5, 26 * s))))) for k, q in ((1., .55), (.8, .8))]
# ---- the square after the knock: the same crack as in jubilee.en_knock, and the first snow
L8 = [(-400 + 40 * i, -90 + (9 if i % 2 else -9) + 8 * np.sin(i * 2.1) + 1.6 * (i - 10)) for i in range(21)]; W8 = [30 + 16 * abs(np.sin(i * 1.7 + .5)) for i in range(21)]
def split8(c, V, T, k=1., z0=0.):   # z0: the crack of en_knock runs in front of the people; z0 = 150 puts it behind them, where the thing comes up
    if k <= .01: return
    with big(c) as p:
        J = R_(12).uniform(-5, 5, (21, 4)); W_ = [w * ease(np.clip(k * 1.4 - .04 * abs(i - 10), 0, 1)) for i, w in enumerate(W8)]; far = [V.at((x + a, 0), z + z0 + h * .62) for (x, z), h, (a, *_) in zip(L8, W_, J)]; near = [V.at((x + b, 0), z + z0 - h * .62) for (x, z), h, (_, b, *_) in zip(L8, W_, J)]; s = V.s * kz(z0 - 90); q = p.path(far + near[::-1], 0); p.fill(q, (10, 6, 22)); p.clip(q)
        [p.fill(p.path([v2(*a), v2(*b), v2(*b) + (0, (8 + 3 * (i % 3)) * s), v2(*a) + (0, (8 + 3 * ((i + 2) % 3)) * s)], 0), (70, 62, 110) if i % 2 else (52, 46, 92)) for i, (a, b) in enumerate(zip(far, far[1:]))]; [FX.plus(p, p.tube([(x + 6, y + 16 * s), (x + 30, y + 15 * s)], (5, 5)), COLDL[0], (.34 + .10 * np.sin(T * 3 + x)) * k, 8) for x, y in far[::2]]; p.c.restore(); p.stroke(near, 1.6, (150, 140, 190), .9, 0); p.stroke(far, 1.2, (20, 16, 50), 1, 0)
def bed8(c, V, k=1.):   # snow on the floor: thin far away, thick near us, the stones still look through in places
    if k <= 0: return
    y0, y1 = V.at((0, 0), 110)[1], V.at((0, 0), -70)[1]; c.save(); c.scale(4, 4); c.drawRect(skia.Rect.MakeLTRB(-60, float(y0), 540, 400), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, float(y0)), (0, float(max(y1, y0 + 20)))], [C4((130, 146, 206), .10 * k), C4((150, 166, 222), .62 * k), C4((116, 132, 196), .84 * k)], [0, .5, 1])))
    p = AN.Pen(c, -1, .4); [p.fill(p.path([V.at((x + w * np.cos(t), 0), z + w * .5 * np.sin(t)) for t in np.linspace(0, 6.28, 11)[:-1]], 1), (206, 218, 250), .42 * k) for a, b, e in R_(18).uniform(0, 1, (26, 3)) for x, z, w in [(-430 + 860 * a, -80 + 180 * b, 14 + 26 * e)]]; c.restore()
def square8(c, V, T, *, snow=1., split=1., snow_t=None, z0=0., mood='scared', **k):   # snow 0..1 on the ground and in the air (snow_t: the clock of the flakes, so that they can stand still); k goes to jubilee.sq7: statue and tower lie and stand where section 7 left them
    m = k.pop('mid', None); sq7(c, V, T, do=k.pop('do', HUSH7), mood=mood, mid=lambda: (bed8(c, V, snow), m and m()), **k); split8(c, V, T, split, z0)
    if snow > 0:
        with big(c) as p: flakes(p, T if snow_t is None else snow_t, V.cx * V.s * .3, 6.)
if __name__ == '__main__':
    def pic(f): s = skia.Surface(1920, 1080); c = s.getCanvas(); c.clear(0xff000000); f(c); return Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]).resize((960, 540), Image.LANCZOS)
    def a(c): V = View(20, 20, .62); square8(c, V, 1.); dark8(c, V, 20, 260, 260, 180); crown8(c, V, 1., 20, 330); eye8(c, V, 1., 20, 240, 62); hand8(c, V, 1., -190, 60, 0, 1.)
    def b(c): V = aim(-10, 90, 1.0, 130); square8(c, V, 2.); hand8(c, V, 2., -10, 92, 0, .9); SI.dn(c, V, -10, 1, SI.bear7(0, 36), 2., 2)
    def d(c): V = aim(0, 70, 1.5, 150); square8(c, V, 2., mid=None); hand8(c, V, 2., 0, 40, 0, .0, d=1, hurt=1.)
    def e(c): V = aim(0, 90, 1.3, 150); c.clear(0xff080818); eye8(c, V, 2., 0, 60, 74, .8, (-.6, -.4)); crown8(c, V, 2., 0, 140, 6)
    o = Image.new('RGB', (1920, 1080)); [o.paste(pic(f), (960 * (i % 2), 540 * (i // 2))) for i, f in enumerate((a, b, d, e))]; o.save(sys.argv[1])
