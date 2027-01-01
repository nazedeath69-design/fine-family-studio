# "Bad luck", part 4 of SCRIPT_3.md at 6:15: Gao and three friends pick a fight with the sweeper. Nothing that happens to them is his fault; every move of his is exact.
#   The yard here, world x: Runa on her step -150 (z 40), Dain 0, the bucket 56, its water 44..160 (their own fault), the gate 120..214 with a winter of snow on its roof. Everybody flies to the right.
from temple import *
M['snow_'] = PL.SNOW; RX, POST_ = -150., (120., 214.); DN = P(cuff=1)
WET_, ICE_ = tuple(hx(z) for z in '1c3c74 3c74b4 78b0e0 c4e4fa'.split()), tuple(hx(z) for z in '4a78a8 a8cfe8 d2e9f6 ffffff'.split())
BROOM, LONG_ = BRM(7), BRM(7, .75, 80.)   # held at the end, or near the straw: then the handle sticks out behind him
STAND = P(prop=None, nh=(4, 40), fh=(-2, 41), nf=(-7, 0), ff=(8, 0)); FISTS = P(prop=None, hip=(0, 43), lean=9, nh=(16, 58), fh=(23, 60), nf=(-12, 0), ff=(13, 0))
ONBACK = dict(hip=(0, 8), lean=-80, bend=-6, nf=(42, 3), ff=(38, 9), nh=(-3, 17), fh=(-52, 20), twist=0.); SEAT = dict(hip=(0, 9), lean=-8, nf=(36, 0), ff=(40, 2), nh=(6, 22), fh=(12, 24)); BELLY = dict(hip=(0, 9), lean=84, bend=4, nf=(-40, 4), ff=(-37, 10), nh=(54, 6), fh=(50, 14), head=-34)
def sq(K, q):   # seq(), but every key only says what changes, and a face changes on its key
    C = [K[0]]; [C.append((k[0], {**C[-1][1], **k[1]}, *k[2:])) for k in K[1:]]; o = seq(C, q); o['mood'] = [k[1].get('mood', 'calm') for k in C if k[0] <= q][-1]; return o
def pal(c, V, T, w, d, K, q, z=0., **k):   # Gao or a friend, by his keys; x is one of them
    p = sq(K, q) if isinstance(K, list) else dict(K); x = p.pop('x'); who(c, V, w, x, d, {**dict(blink=blink(T, len(w) * 3 + ord(w[0]))), **p, **k}, T, z, WINTER)
def me(c, V, T, x, d, p, prop=BROOM, z=0., **k): p = later({**DN, **p, 'mood': 'calm', 'blink': blink(T, 1), **k}, prop, T); man(c, V, 'kaen', x, d, p, T, z, WINTER)
def bucket(c, V, x, y=0., rot=0., z=0., water=0):
    with world(c, V, x, z) as p:
        c.translate(0, float(y) + 9); c.rotate(float(rot)); c.translate(0, -9); p.stroke([(-8.6, 16), (-7, 24), (0, 27.4), (7, 24), (8.6, 16)] if abs(rot) < 40 else [(-8.6, 16), (-10, 9), (-4, 5), (5, 6), (8.6, 16)], 1.5, M['wood'][0]); q = p.path([(-7, 0), (7, 0), (9.4, 18), (-9.4, 18)], 0); p.part(q, 'wood', 2.4, .9); p.clip(q); [p.stroke([(x_, 0), (x_ * 1.34, 18)], .5, M['wood'][0]) for x_ in (-4.4, -1.4, 1.6, 4.6)]; p.c.restore()
        [p.part(p.path([(-7 - y_ * .133, y_), (7 + y_ * .133, y_), (7.3 + y_ * .133, y_ + 2.4), (-7.3 - y_ * .133, y_ + 2.4)], 0), 'iron', .8, .4) for y_ in (3, 12.4)]; e = skia.Rect.MakeLTRB(-9.4, 16.4, 9.4, 19.8); c.drawOval(e, skia.Paint(AntiAlias=True, Color=C4(M['wood'][0]))); c.drawOval(e.makeInset(1.2, .6), skia.Paint(AntiAlias=True, Color=C4(WET_[2] if water else M['wood'][1])))
def wet(c, V, grow=1., ice=1.):   # the water, and then the ice
    if grow <= 0: return
    j = np.random.default_rng(4).uniform(.82, 1.12, 22); P_ = [V.at((66 + (30 + 66 * max(0, np.cos(a))) * grow * np.cos(a) * r, 0), -4 + 36 * np.sin(a) * r * grow) for a, r in zip(np.linspace(0, 2 * np.pi, 23)[:-1], j)]; m = lambda i: tuple(a * (1 - ice) + b * ice for a, b in zip(WET_[i], ICE_[i]))
    with big(c) as p:
        q = p.path(P_, 1); p.stroke(q, 1.7 * V.s, m(0)); p.fill(q, m(1)); p.clip(q); p.fill(AN.moved(q, 0, 2.2 * V.s), m(2)); [p.stroke([V.at((x, 0), z), V.at((x + l, 0), z - 5)], .8 * V.s, m(3), .5 + .5 * ice, 0) for x, z, l in ((52, -8, 12), (84, -22, 20), (92, -28, 10), (118, -20, 18), (70, 16, 14), (132, -12, 8), (104, 20, 14))]; p.c.restore()
def gate(c, V, T, j=0., snow_=1.):   # two red posts and a small roof; j = how it trembles, in units at the top
    with world(c, V, 0, 16) as p:
        k = lambda x, y: (x + j * y / 140, y); red = tuple(hx(z) for z in '2a1024 7c2230 c4483c e8806a'.split()); til = tuple(hx(z) for z in '0c2030 1c4a56 2f6c74 78b4b0'.split())
        for x in POST_: p.part(p.path([k(x - 5.4, 0), k(x - 4.8, 140), k(x + 4.8, 140), k(x + 5.4, 0)], 0), red, 3, 1); p.part(p.path([k(x - 8, 0), k(x - 7, 9), k(x + 7, 9), k(x + 8, 0)], 0), 'iron', 2, .8); p.part(p.path([k(x - 11, 134), k(x - 6, 124), k(x + 6, 124), k(x + 11, 134)], 0), 'gold', 1.4, .6)
        p.part(p.path([k(98, 126), k(236, 126), k(236, 133), k(98, 133)], 0), red, 2, .8); r = p.path([k(82, 137), k(100, 163), k(234, 163), k(252, 137), k(246, 134), k(88, 134)], 0); p.part(r, til, 4, 1); p.clip(r); [p.stroke([k(x, 134), k(167 + (x - 167) * .8, 164)], 1.1, til[0]) for x in range(84, 254, 8)]; p.c.restore(); [p.dot(*k(x, 136), 2.2, til[3]) for x in range(88, 250, 8)]; p.part(p.path([k(94, 161), k(94, 168), k(240, 168), k(240, 161)], 0), til, 2, .8)
        snow_ > 0 and [p.fill(p.path([k(x - 1.3, 134), k(x + 1.3, 134), k(x, 134 - 5 - 4 * (x % 3))]), (226, 240, 255)) for x in range(92, 248, 13)]
SLAB = [(80, 135), (78, 146), (92, 166), (108, 178), (132, 181), (150, 187), (176, 184), (196, 189), (222, 180), (242, 168), (256, 148), (253, 135), (236, 131), (214, 135), (190, 130), (166, 134), (140, 130), (112, 135), (96, 131)]
RIP = [(80 + 176 * f, [(80 + 176 * f + d * m * (.25 if y > 165 else 1), y) for y, d in zip((104, 124, 134, 143, 152, 160, 169, 178, 188, 214), np.random.default_rng(n + 2).uniform(-1, 1, 10))]) for n, (f, m) in enumerate(((-.2, 0), (.17, 8), (.36, 9), (.63, 10), (.84, 8), (1.2, 0)))]   # where it tears
LUMP = np.random.default_rng(12).uniform(0, 1, (22, 5))
def slab(c, V, T, y=0., j=0., br=0., z=14.):   # the snow on that roof. y = how far it has come down, br = how far it has come apart
    folds_ = [[(100, 146), (124, 160), (150, 158)], [(180, 150), (204, 164), (232, 156)]]
    with world(c, V, 0, z) as p:
        if br <= 0: c.save(); c.translate(float(j), float(-y)); q = p.path(SLAB, 1); p.part(q, PL.SNOW, 5, 1.2, .7); p.folds(q, folds_, 'snow_', 1.); c.restore(); return
        for n in (0, 4, 2, 1, 3):
            (_, L_), (_, R_) = RIP[n:n + 2]; m = min(244, max(92, (RIP[n][0] + RIP[n + 1][0]) / 2)); h = 158; q = skia.Op(p.path(SLAB, 1), p.path(L_ + R_[::-1], 0), skia.PathOp.kIntersect_PathOp)
            c.save(); c.translate(float(m + (m - 167) * .10 * br), float(h - y * (1, .86, 1.06, .92, 1.)[n] - 5 * br * (n % 2))); c.rotate(float((-9, 13, -5, 10, -14)[n] * br)); c.translate(-m, -h); p.part(q, PL.SNOW, 4, 1.1, .7); p.folds(q, folds_, 'snow_', 1.); c.restore()
        for f, h, g, k, t in LUMP:   # crumbs of every size, before and behind the big ones
            x, y_, r = 88 + 160 * f + (f - .5) * 26 * br, 134 + 34 * h - y * (.72 + .5 * k), (1.6 + 7 * g ** 2.5) * min(1, 2.5 * br); y_ > 2 and p.part(p.path([(x + r * (.8 + .35 * np.sin(5 * t + 2.3 * w)) * np.cos(w + 3 * k * br), y_ + r * (.8 + .35 * np.sin(5 * t + 2.3 * w)) * np.sin(w + 3 * k * br)) for w in np.arange(7) * .8976], 1), PL.SNOW, 1.4, .8, .6)
    with big(c) as p:
        for n in (1, 2, 3, 4) if br > .25 else (): X, Y = V.at((RIP[n][0] + (RIP[n][0] - 167) * .10 * br, 150 - .9 * y), z); FX.puffs(p, X, Y, (11 + 3 * (n % 3)) * V.s, .8 * br - .15, 5, n, 0, .25, PL.COLD, size=.3, flat=.9)
PILE = [(98, -3), (104, 10), (118, 22), (134, 30), (148, 42), (166, 47), (184, 43), (198, 33), (214, 25), (228, 12), (238, -3), (200, -7), (150, -6)]
def pile(c, V, up=1., z=-8.):
    with world(c, V, 0, z) as p: q = p.path([(168 + (x - 168) * (.7 + .3 * up), y * up if y > 0 else y) for x, y in PILE], 1); p.part(q, PL.SNOW, 5, 1.3, .7); p.folds(q, [[(120, 12), (136, 20), (150, 18)], [(170, 32), (184, 30), (196, 20)], [(150, 4), (172, 9), (196, 5)]], 'snow_', 1.2)
def set_(c, V, T, grow=1., ice=1., j=0., snow_=1., runa=None):
    YARD['day'](c, V, T); step(c, V, RX, z=40); runa is not None and tea_(c, V, T, **runa); gate(c, V, T, j, snow_); snow_ > 0 and slab(c, V, T, j=j); wet(c, V, grow, ice)
def tea_(c, V, T, cup_=(17, 44), **k):   # Runa on her step
    hold_ = lambda p, nk, U, sd, hc, hu, hs, hip, w, t, k_, nh: cup(p, nh[0] + 2.4, nh[1] - 4.6, .8, 1, 0); who(c, V, 'runa', RX, 1, dict(SIT, nh=cup_, fh=(cup_[0] + 3, cup_[1] - 3), wind=.1, **{**dict(mood='smile', blink=blink(T, 5), look=(.6, .1)), **k}), T, 40, WINTER, hold=hold_)
def fly(p, V, T, x0=-200, x1=300): OA.flakes(p, T + 40, V.cx * V.s, 8, 0.)
puff = lambda p, V, x, a, r=30, seed=1, dx=0., y=2, n=11: 0 < a < 1 and FX.puffs(p, *V.at((x, y), -4), r * V.s, a, n, seed, dx, .25, PL.COLD, size=.2, flat=.35)
def boomf(p, V, q, t, x, y, r=20, seed=1): 0 <= q - t < .36 and (FX.star(p, *V.at((x, y), -4), r * V.s, (q - t) / .24, seed=seed), FX.sparks(p, *V.at((x, y), -4), 2.4 * r * V.s, (q - t) / .36, 12, seed))
def dizzy(p, V, T, x, y): [p.fill(p.path([v2(*V.at((x + 13 * np.cos(w), y + 3.4 * np.sin(w)))) + A(90 + 36 * i + 40 * np.sin(T * 5)) * (2.9 if i % 2 == 0 else 1.2) * V.s for i in range(10)]), M['gold'][2 if np.sin(w) < 0 else 1]) for w in (T * 6 + 2.1 * n for n in range(3))]
swag = lambda f, w, x, **k: dict(walk(f, w), prop=None, x=x, lean=-5, nh=(8 + 5 * np.sin(6.283 * f), 42), fh=(-2 - 7 * np.sin(6.283 * f), 42), **k)
CREW = (('tok', 192., 20.), ('bo', 156., 8.), ('tik', 124., 26.), ('gao', 86., 0.))
AIR_ = ((70, 100, 160), (150, 190, 240), (216, 234, 252), (255, 255, 255))   # where they stop: name, x, z
def l_yard(c, u, q, T):   # a quiet morning. Then they come in through the gate
    V = View(34, 4, .84 + .03 * ease(u)); set_(c, V, T, 0, runa=dict(cup_=(16, 47 + 2 * np.sin(T * 1.2)), look=(.7, 0), mood='smile')); bucket(c, V, 56, water=1); k = max(0, 3.25 - q); go = 62. * k
    for (w, x, z), m in zip(CREW, ('laugh', 'grim', 'laugh', 'sneer')): g = go * 1.0 + 20 * (w == 'tok'); g = g if k > 0 else 0; pal(c, V, T, w, -1, swag(-g / STRIDE, w, x + g, mood=m, look=(.7, 0)) if g > 0 else dict(STAND, x=x, mood=m, look=(.7, 0)), q, z)
    p = RE.sweeping(q, T, 2.5); me(c, V, T, -24, 1, p, mood='calm', look=(.5, -.6) if q < 2.5 else (.9, .1), head=0 if q < 2.5 else -4)
    with big(c) as p: [puff(p, V, 22 + 3 * i, (q - .25 - 1.12 * i) / .5, 16, 3 + i, .5, n=7) for i in range(3)]; fly(p, V, T)
KICK_ = .62
def l_kick(c, u, q, T):   # his foot, my bucket. The base goes one way and the water the other: under his own boots
    V = View(72, -2, 1.42 + .06 * u); a = q - KICK_; shake(2.4 * np.exp(-max(0, a) * 8) * (a >= 0)); set_(c, V, T, ease((a - .12) / .75), ease((a - .85) / .5))
    [pal(c, V, T, w, -1, dict(STAND, x=x, mood='laugh' if a > .1 else m, look=(.7, -.3), head=-8 * (a > .1), hip=(0, 45 - 1.2 * abs(np.sin(T * 13 + x)) * (a > .1))), q, z) for (w, x, z), m in zip(CREW[:3], ('smile', 'grim', 'smile'))]
    pal(c, V, T, 'gao', -1, [(0, dict(STAND, x=86, mood='sneer', look=(.8, -.6))), (.38, dict(hip=(-3, 44), lean=8, nf=(-26, 13), ff=(6, 0), nh=(12, 50), fh=(-10, 46))), (KICK_, dict(hip=(3, 45), lean=-13, nf=(32, 13), ff=(6, 0), nh=(-12, 46), fh=(16, 52)), 1), (.80, dict(nf=(35, 20), lean=-15)), (1.15, dict(STAND, hip=(0, 45), nf=(-7, 0), ff=(8, 0), lean=-4, mood='laugh', look=(.8, .2), nh=(6, 46), fh=(8, 46)))], q)
    e = np.clip(a / .30, 0, 1); bucket(c, V, 56 - 18 * ease(np.clip(a / .5, 0, 1)), 13 * np.sin(np.pi * e), -90 * e ** .7 - 8 * np.sin(max(0, a - .3) * 14) * np.exp(-max(0, a - .3) * 4) * (a > .3) if a > 0 else 0, -3 + 13 * e, a < .02)
    me(c, V, T, -24, 1, dict(RE.sweeping(9, T, 0), lean=5), mood='calm' if a < .1 else 'shock' if a < .3 else 'cold', look=(.7, -.6), blink=.5 < a < .62)
    with big(c) as p:
        boomf(p, V, q, KICK_, 60, 13, 13, 3)
        if 0 < a < .7: [p.fill(p.path([v2(*V.at((56 + 90 * (f - .15) * a, max(1, 16 + (30 + 90 * h) * a - 260 * a * a)), -6 + 12 * g_)) + A(w) * (1.1 + 2.4 * g_) * V.s * (1 - a) for w in range(0, 360, 45)], 1), WET_[2 + (g_ > .5)]) for f, h, g_ in np.random.default_rng(3).uniform(0, 1, (30, 3)) if 16 + (30 + 90 * h) * a - 260 * a * a > 0]
        for i, (x, z) in enumerate(((70, 6), (104, 14), (128, 0), (90, -8), (146, 8))):   # it freezes: a wink here and there
            g = np.clip((a - .95 - .07 * i) / .3, 0, 1); X, Y = V.at((x, 0), z); r = 7 * np.sin(np.pi * g) * V.s; 0 < g < 1 and p.fill(p.path([(X, Y - r), (X + r * .16, Y - r * .16), (X + r, Y), (X + r * .16, Y + r * .16), (X, Y + r), (X - r * .16, Y + r * .16), (X - r, Y), (X - r * .16, Y - r * .16)]), (255, 255, 255))
        fly(p, V, T)
def l_gao(c, u, q, T):   # GAO: Are you laughing, sweeper?
    t = lev(57, T); V = View(80, 38 + 0 * u, 2.5 + .12 * ease(u)); e = ease(q / .3); set_(c, V, T)
    [pal(c, V, T, w, -1, dict(STAND, x=x + 6, mood=m, nh=(14, 56), fh=(17, 55), head=2 * np.sin(T * 5 + x), look=(.7, 0)), q, z) for (w, x, z), m in zip(((('bo', 142, 16)), ('tik', 116, 30)), ('grim', 'sneer'))]
    pal(c, V, T, 'gao', -1, dict(STAND, x=88, hip=(3 * e, 44), lean=6 + 7 * e + 3 * t, head=-4 - 5 * t, nf=(-10, 0), ff=(15, 0), nh=(-9, 47), fh=(18 + 15 * e, 60 + 6 * e + 2 * t), mood='shout' if t > .5 else 'talk' if t > .15 else 'angry', look=(.8, .1)), q)
    with big(c) as p: fly(p, V, T)
def l_dust(c, u, q, T):   # DAIN: No, sir. Dust.
    V = View(-20, 0, 2.2); t = lev(58, T)
    with soft(c, 9): YARD['day'](c, V, T)
    k = q < .30; face(c, 'dain', 0, 4, 1.04 + .03 * u, WINTER, (236, 246, 255), mend=1, lid=.62 if k else .34 if q < .9 else .46, look=0 if q < .9 or q > 1.7 else 6, mouth=3 if k else 2 if t > .6 else 1 if t > .15 else 0, brow=.3 if k else .1)   # the corner of his mouth, gone at once
    with big(c) as p: fly(p, V, T)
HIT, SLIP, THUMP = .74, .82, 1.24
def l_swing(c, u, q, T):   # he bows to his dust. The fist goes over him, the boots go under it
    V = View(40, 4, 1.28 + .05 * ease(u)); shake(3.4 * np.exp(-max(0, q - THUMP) * 7) * (q >= THUMP)); set_(c, V, T, runa=dict(cup_=(16, 48), mood='smile' if q < THUMP else 'joy')); bucket(c, V, 38, 0, -90, 14)
    K = [(0, dict(FISTS, x=84, mood='angry', look=(.8, 0))), (.40, dict(LOAD, x=84, hip=(-9, 37), lean=-12, nh=(-24, 60), fh=(27, 58), mood='rage')), (.60, dict(hip=(0, 41), lean=2, nh=(-20, 72), nf=(-14, 0), ff=(20, 5), x=70)), (HIT, dict(PUNCH, x=62, hip=(4, 40), lean=20, nh=(43, 78), fh=(-10, 46), nf=(-18, 0), ff=(17, 0)), 1), (SLIP, dict(hip=(4, 40), lean=10, ff=(33, 3), nf=(-8, 1), nh=(36, 60), fh=(4, 66), mood='shock')),
         (1.0, dict(x=86, hip=(6, 42), lean=-44, bend=-12, ff=(48, 52), nf=(40, 34), nh=(-14, 78), fh=(8, 88), twist=0.)), (THUMP, dict(ONBACK, x=94, ff=(40, 36), nf=(44, 26), mood='pain'), 1), (1.42, dict(ff=(38, 20), nf=(45, 12), hip=(0, 11))), (1.62, dict(ONBACK, x=100, mood='pain')), (9, dict(x=102))]
    for w, x, z, m in (('tok', 192, 20, 'smile'), ('bo', 156, 8, 'grim'), ('tik', 124, 28, 'laugh')): s = q > SLIP + .1; pal(c, V, T, w, -1, dict(STAND, x=x + (20 * ease((q - SLIP - .1) / .2)), mood='shock' if s else m, look=(.7, -.2), lean=-9 if s else 0, nh=(12, 60) if s else (4, 40), fh=(18, 62) if s else (-2, 41)), q, z)
    D = [(0, dict(RE.sweeping(9, T, 0), x=0)), (.46, dict(hip=(-3, 44), lean=8, nh=(12, 47), ang=-56, fh=(3, 60))), (HIT - .04, dict(hip=(-13, 35), lean=58, bend=14, head=8, nh=(10, 31), ang=-33, fh=(-2, 38), nf=(-17, 0), ff=(9, 0))), (SLIP + .06, dict(nh=(17, 31), ang=-32, fh=(5, 38))), (1.2, dict(hip=(-11, 37), lean=48)), (1.7, dict(hip=(0, 45), lean=2, head=6, nh=(10, 47), ang=-58, fh=(2, 60), nf=(-13, 0), ff=(11, 0)))]
    f_ = lambda s, r: (lambda p: v2(*V.at((p['x'] - (p['nh'][0] + r[0]) * 1.07, (p['nh'][1] + r[1]) * 1.07))))(sq(K, s))
    with big(c) as p:   # behind him, or it hides his face
        if .63 < q < HIT + .05: S = np.linspace(max(.61, q - .13), min(q, HIT + .02), 9)[::-1]; W_ = 4.5 * np.linspace(1, .05, 9); FX.smear(p, [f_(s, (0, w)) for s, w in zip(S, W_)], [f_(s, (0, -w)) for s, w in zip(S, W_)], AIR_, .85)
    pal(c, V, T, 'gao', -1, K, q, 4); p_ = sq(D, q); me(c, V, T, p_.pop('x'), 1, p_, mood='calm', look=(.5, -.8) if q < 1.3 else (.9, -.4), blink=.62 < q < .95, wind=.3)
    with big(c) as p:
        [puff(p, V, x, (q - t) / .45, r, s_, d_x) for t, x, r, s_, d_x in ((.60, 66, 18, 2, .4), (SLIP, 34, 22, 3, -.6), (THUMP, 112, 44, 4, 0.), (THUMP + .03, 86, 30, 5, -.4))]; boomf(p, V, q, THUMP, 116, 7, 18, 5); q > 1.5 and dizzy(p, V, T, 142, 26); fly(p, V, T)
POKE, SWEPT, FLAT = .66, 1.40, 1.80
def l_handle(c, u, q, T):   # he turns away, and the handle turns with him; he turns round to say sorry, and the straw turns with him
    V = View(34, 4, 1.14); shake(2.2 * np.exp(-max(0, q - POKE) * 9) * (q >= POKE) + 3.2 * np.exp(-max(0, q - FLAT) * 7) * (q >= FLAT)); set_(c, V, T, runa=dict(cup_=(16, 48 + 8 * ease((q - .2) / .3)), mood='smile')); bucket(c, V, 38, 0, -90, 24)
    pal(c, V, T, 'tik', -1, dict(STAND, x=144, mood='shock' if q > POKE else 'angry', nh=(12, 58), fh=(18, 60), look=(.7, 0)), q, 34); pal(c, V, T, 'gao', -1, {**STAND, **ONBACK, 'x': 142, 'mood': 'pain'} | dict(head=-4 * np.sin(T * 6)), q, 26)
    fat = sq([(0, dict(FISTS, x=182, lean=6, nh=(20, 66), fh=(30, 62), mood='rage')), (POKE - .06, dict(x=20, lean=16)), (POKE, dict(x=16, lean=8, hip=(-2, 43), nh=(16, 62), fh=(24, 58), mood='shock'), 1), (POKE + .12, dict(x=20, hip=(-13, 40), lean=44, bend=16, head=-18, nh=(26, 44), fh=(28, 40), nf=(-6, 0), ff=(14, 0))), (POKE + .20, dict(x=23)), (POKE + .42, dict(x=66, hip=(-6, 38), lean=26, nh=(12, 40), fh=(15, 38), mood='pain')), (POKE + .60, dict(SEAT, x=100, nh=(12, 24), fh=(14, 26), lean=6), 1), (9, dict(x=100))], q)
    if q < POKE - .04: fat.update({k: v for k, v in walk(-fat['x'] / 44, 'bo').items() if k in ('nf', 'ff')})
    pal(c, V, T, 'bo', -1, fat, q, 10)
    r_ = ease((q - 1.14) / .28); d = -1 if r_ < .5 else 1; yw = 180 * r_ if r_ < .5 else 180 * (1 - r_); x = -14 - 36 * min(1, q / .56)
    if r_ < .5: p_, h = sq([(0, dict(hip=(0, 45), lean=4, nh=(11, 49), fh=(18, 50), ang=-10, nf=(-10, 0), ff=(10, 0))), (POKE - .12, dict(ang=-5)), (POKE, dict(nh=(8, 50), fh=(15, 50), ang=1, hip=(1, 45), lean=-2), 1), (1.14, dict(ang=0))], q), LONG_
    else: p_, h = sq([(1.0, dict(RE.sweeping(9, T, 0), nh=(8, 34), fh=(-2, 44), ang=-34, hip=(-2, 42), lean=14)), (SWEPT, dict(nh=(22, 32), fh=(10, 40), ang=-32, lean=18)), (SWEPT + .12, dict(nh=(24, 36), fh=(12, 45), ang=-18)), (SWEPT + .42, dict(hip=(0, 45), lean=3, nh=(16, 48), fh=(-1, 41), ang=87, head=7))], q), BROOM
    if q < .56: p_.update({k: v for k, v in walk(-(x + 14) / STRIDE + .1, 'kaen').items() if k in ('nf', 'ff', 'hip')})
    long = sq([(0, dict(STAND, x=212, lean=-9, nh=(12, 60), fh=(18, 62), mood='shock', look=(.7, -.2))), (.30, dict(FISTS, x=212, lean=-4, mood='angry')), (.46, dict(x=206, lean=18, nh=(18, 70), fh=(26, 74), mood='rage')), (SWEPT - .03, dict(x=37)), (SWEPT, dict(x=32, hip=(0, 45), lean=22, nf=(-9, 2), ff=(12, 0), nh=(24, 68), fh=(34, 72), mood='shock'), 1), (SWEPT + .13, dict(x=42, hip=(2, 56), lean=48, bend=8, nf=(-30, 44), ff=(-24, 52), nh=(40, 62), fh=(46, 56))), (FLAT - .10, dict(x=50, hip=(0, 36), lean=82, nf=(-40, 46), ff=(-34, 54), nh=(50, 24), fh=(54, 30))), (FLAT, dict(BELLY, x=52, nf=(-38, 26), ff=(-34, 34), mood='pain'), 1), (FLAT + .22, dict(BELLY, x=56)), (9, dict(x=57))], q)
    if .40 < q < SWEPT - .02: long.update({k: v for k, v in walk(-long['x'] / 58, 'tok').items() if k in ('nf', 'ff')})
    me(c, V, T, x, d, dict(p_, yaw=yw), h, -8, mood='calm' if q < POKE + .1 else 'worry' if q < SWEPT else 'talk' if lev(59, T) > .2 else 'guilt' if q > FLAT else 'shock', look=(.8, .1) if q < 1.1 else (.8, -.7), blink=POKE < q < POKE + .1, wind=.25); pal(c, V, T, 'tok', -1, long, q, 20 - 34 * ease((q - .4) / .5))
    with big(c) as p:
        if 1.22 < q < SWEPT + .08: E = lambda s, k: V.at((-50 + 62 * k * np.sin(s), 4), -8 - 26 * k * np.cos(s)); S = np.linspace(-1.2 + 2.7 * np.clip((q - 1.24) / .16, 0, 1), -1.4, 9); FX.smear(p, [E(s, 1.05) for s in S], [E(s, .72) for s in S], AIR_, .8 * (1 if q < SWEPT else .5))
        boomf(p, V, q, POKE, 4, 50, 11, 4); boomf(p, V, q, SWEPT, 16, 8, 12, 6); boomf(p, V, q, FLAT, 18, 8, 14, 7); [puff(p, V, x_, (q - t) / .45, r, s_, dx) for t, x_, r, s_, dx in ((POKE + .24, 40, 18, 2, -.5), (POKE + .6, 104, 34, 3, .2), (SWEPT, 22, 20, 4, .6), (FLAT, 42, 40, 5, .2), (FLAT + .04, 8, 18, 6, -.4))]; q > FLAT + .3 and dizzy(p, V, T, 10, 36); fly(p, V, T)
def l_sip(c, u, q, T):   # RUNA drinks. This is the best morning in years
    V = View(RX + 14, 26, 3.3 + .1 * u); a = ease((q - .30) / .35) * (1 - ease((q - 1.15) / .3)); YARD['day'](c, V, T); X = RX + 120 - 150 * q; pal(c, V, T, 'tik', -1, dict(STAND, **{**walk(150 * q / 38, 'tik'), 'x': X}, mood='angry', look=(.6, .2)), q, 62); step(c, V, RX, z=40); tea_(c, V, T, cup_=(17 - 1.5 * a, 48 + 11.5 * a), mood='joy' if a < .2 else 'smile', blink=.62 < q < 1.12, look=(.8, 0), head=-3 * a + 2 * np.sin(T * 9) * (q > 1.2), lean=4)
    with big(c) as p: fly(p, V, T)
JUMP, OVER, CLASH, CUT = .52, .84, 1.10, 1.52
BANG = .34
HEAP = (('tok', 197., 10., -1, dict(SEAT, lean=-10, nh=(10, 50), fh=(16, 54))), ('bo', 170., 4., -1, dict(SEAT, lean=-14, nh=(12, 30), fh=(18, 34))), ('gao', 142., -2., -1, dict(SEAT, lean=-20, nh=(-4, 12), fh=(16, 34))), ('tik', 112., -6., 1, dict(hip=(0, 11), lean=30, nf=(-30, 4), ff=(-20, 2), nh=(30, 16), fh=(28, 34), head=-14)))
SLIDE = lambda t: 38 * t / BANG - 38 if t > 0 else -38 + 112 * t + 350 * t * t if t > -.16 else -47.   # one slide over the cut: t = seconds since l_crash began, 0 = at the post
def l_jump(c, u, q, T):   # from behind. But there lies his bucket
    dx = SLIDE(q - CUT); go = dx + 47; hp = {w: {**p, 'x': x - 47} for w, x, z, d, p in HEAP}; V = View(24 + 34 * ease((q - .9) / .6), 6, 1.12); shake(3.6 * np.exp(-max(0, q - CLASH) * 6) * (q >= CLASH)); set_(c, V, T, runa=dict(cup_=(16, 56) if q < .5 else (17, 52), mood='smile' if q < 1. else 'shock', look=(.7, .2)))
    for w, z, m, nh, fh in (('tok', 24, 'hurt', (12, 24), (18, 30)), ('bo', 14, 'pain', (12, 24), (14, 26))): g = sq([(0, {**STAND, **SEAT, 'x': hp[w]['x'] - 3, 'nh': nh, 'fh': fh, 'mood': m}), (CLASH, dict(mood='shock')), (CLASH + .16, {}), (CLASH + .28, hp[w], 1)], q); g['x'] += go; pal(c, V, T, w, -1, g, q, z - 12 * ease((q - CLASH - .1) / .2))
    up_ = [(0, dict(STAND, x=88, hip=(-6, 26), lean=34, nh=(16, 22), fh=(20, 24), nf=(-12, 0), ff=(9, 0), mood='strain')), (.7, dict(hip=(0, 43), lean=6, nh=(12, 56), fh=(-6, 54), mood='angry')), (CLASH - .12, dict(FISTS, lean=-6, nh=(18, 70), fh=(26, 74), mood='shock', look=(.7, .7))), (CLASH, dict(hip=(-5, 42), lean=-20, nh=(26, 64), fh=(30, 60)), 1), (CLASH + .14, dict(x=92, hip=(-3, 32), lean=-40, nf=(16, 14), ff=(24, 10), mood='pain')), (CLASH + .28, {**hp['gao'], 'mood': 'pain'}, 1), (9, dict(mood='shock'))]
    g = sq(up_, q); g['x'] += go; pal(c, V, T, 'gao', -1, g, q, 2)
    B = 36, 0; grab = ease((q - .56) / .20); lift = ease((q - 1.35) / .35); D = [(0, dict(hip=(0, 45), lean=4, nh=(6, 47), fh=(0, 40), nf=(-12, 0), ff=(11, 0), ang=-104, x=-9)), (.36, dict(lean=8, head=6)), (.60, dict(hip=(-10, 27), lean=60, bend=14, head=4, nh=(-15, 30), fh=(33, 14), nf=(-15, 0), ff=(12, 0), ang=-150)), (1.35, dict(x=-9)), (1.75, dict(hip=(0, 45), lean=2, head=4, nh=(4, 47), fh=(18, 34), ang=-104))]
    b = sq(D, q); fh = v2(*b['fh']); on = q > .80; me(c, V, T, b.pop('x'), 1, b, mood='calm' if q < CLASH else 'worry' if q < CLASH + .3 else 'guilt', look=(.5, -.8) if q < 1.3 else (.9, .1), blink=.48 < q < .9, wind=.2); rot = -90 * (1 - ease((q - 1.2) / .4)) if on else -90
    bucket(c, V, fh[0] - 8 + 11 * (1 - lift) if on else 38, max(0, fh[1] - 26) * lift if on else 0, rot, -6)
    f = q - JUMP; k = np.clip(f / (CLASH - JUMP), 0, 1); t_ = sq([(0, dict(FISTS, x=-158, lean=24, nh=(12, 60), fh=(22, 64), mood='rage')), (JUMP - .12, dict(x=-66, hip=(2, 33), lean=36, nf=(-14, 0), ff=(12, 0), nh=(-18, 44), fh=(-14, 48))), (JUMP, dict(x=-54, hip=(10, 46), lean=30, nf=(-10, 4), ff=(14, 10), nh=(20, 72), fh=(26, 76)), 1), (JUMP + .16, dict(x=-28, hip=(0, 88), lean=66, nf=(-34, 74), ff=(-20, 68), nh=(40, 104), fh=(46, 100))), (OVER, dict(x=10, hip=(0, 90), lean=80, nf=(-42, 78), ff=(-32, 86), nh=(44, 84), fh=(48, 78), mood='shock')), (CLASH, dict(x=50, hip=(0, 64), lean=86, nf=(-38, 78), ff=(-32, 86), nh=(42, 58), fh=(40, 50))), (CLASH + .14, dict(x=58, hip=(0, 42), lean=66, nf=(-40, 40), ff=(-34, 46), nh=(34, 40), fh=(30, 36), mood='pain')), (CLASH + .28, hp['tik'], 1)], q); t_['x'] += go
    if q < JUMP - .14: t_.update({k_: v for k_, v in walk(t_['x'] / 38, 'tik').items() if k_ in ('nf', 'ff')})
    pal(c, V, T, 'tik', 1, t_, q, -4)
    with big(c) as p: [puff(p, V, x, (q - t) / .45, r, s_, dx) for t, x, r, s_, dx in ((.18, -104, 12, 2, -.4), (JUMP, -58, 26, 3, -.5), (CLASH + .1, 100, 26, 4, .5), (CLASH + .28, 112, 34, 5, .5))]; boomf(p, V, q, CLASH, 82, 62, 24, 8); OVER - .1 < q < OVER + .12 and [p.stroke([V.at((t_['x'] - 40 - 34 * a_, 76 + 14 * i), -4), V.at((t_['x'] - 66 - 60 * a_, 74 + 14 * i), -4)], 1.4, (255, 255, 255), .8) for i, a_ in enumerate((.3, 1., .5))]; fly(p, V, T)
def heap(c, V, T, q, dx=0., **k): [pal(c, V, T, w, d, {**STAND, **p, 'x': x + dx, **k}, q, z) for w, x, z, d, p in HEAP]
def l_crash(c, u, q, T):   # all four, and the post
    V = View(152, 12, 1.20 + .05 * ease(u)); a = q - BANG; j = 5 * np.exp(-max(0, a) * 3.2) * np.cos(a * 34) * (a >= 0); shake(5 * np.exp(-max(0, a) * 6) * (a >= 0)); set_(c, V, T, j=j)
    for w, x, z, d, p in HEAP:
        jolt = np.exp(-max(0, a) * 7) * (a >= 0); g = {**STAND, **p}
        g['lean'] += (-14 if d < 0 else 12) * jolt; g['hip'] = (g['hip'][0], g['hip'][1] + 5 * jolt); pal(c, V, T, w, d, {**g, 'x': x + (SLIDE(q) if a < 0 else 0) + 4 * jolt, 'mood': ('shock' if a < 0 else 'pain' if a < .75 else 'worry'), 'look': (0, 1) if a > .85 else (.5, 0), 'head': p.get('head', 0) - 13 * ease((a - .8) / .2)}, q, z)
    with big(c) as p:
        a < 0 and [puff(p, V, 84 + 13 * i, (q + .1 - .05 * i) / .4, 20, i, -.6, n=6) for i in range(8)]; boomf(p, V, q, BANG, 208, 46, 28, 9); puff(p, V, 190, a / .5, 46, 9); [p.dot(*V.at((90 + 156 * f, 132 - 200 * s_ * s_ - 10 * s_), 6), (1 + 1.6 * g) * V.s, (255, 255, 255)) for f, h, g in np.random.default_rng(6).uniform(0, 1, (46, 3)) for s_ in [a - .1 - .9 * h] if 0 < s_ < .8]; fly(p, V, T)
TOCK = .35 + d_(60) + .45; GO, DOWN = TOCK + .18, TOCK + .62
def boots(c, V, T, w, x, y, d, rot, kick=0., z=-2.):   # two legs in the air, the rest of him is in the snow
    pal(c, V, T, w, d, dict(STAND, x=x, hip=(0, y), lean=0, roll=180 + rot, nf=(-9 + 3 * kick, y - 45), ff=(9 - 5 * kick, y - 41 + 3 * kick), nh=(6, y + 10), fh=(-6, y + 10)), 0, z)
def buried(c, V, T, q, a, tw=1.):   # a = seconds since it came down
    k = lambda i: np.sin(T * 13 + 2 * i) * tw * (np.sin(T * 1.9 + i * 2) > .2); c.save(); c.clipRect(skia.Rect.MakeLTRB(-99, -99, 2100, 4 * float(V.at((0, 0), 2)[1]))); boots(c, V, T, 'tik', 134, 14, 1, -14, k(1), 6); boots(c, V, T, 'tok', 206, 10, -1, -14, k(2), 6); boots(c, V, T, 'bo', 122, 16, -1, 58, k(3), 4)
    if a > .5: e = ease((a - .5) / .2); pal(c, V, T, 'gao', -1, dict(STAND, x=172, hip=(0, -30 + 42 * e), nf=(-7, -33), ff=(7, -33), nh=(20, 4), fh=(-15, 82 * e + 3 * k(0)), lean=4, mood='hurt' if a > 1.2 else 'shock', look=(.6, 0)), q, 5); e > .9 and hat(c, V)
    c.restore()
def hat(c, V):
    with big(c) as p: p.part(p.path([v2(*V.at((168, 64), 5)) + A(w) * (11, 6.5) * V.s for w in range(180, 361, 30)], 1), PL.SNOW, 1.6, .5, .6)
def l_roof(c, u, q, T):   # they look up. It holds. He puts down his bucket: tock
    a = q - DOWN; z_ = ease((a - .5) / .8); V = View(112 + 28 * z_, 12 - 8 * z_, 1.0 + .26 * z_); j = .5 * np.sin(q * 60) * np.exp(-max(0, q - TOCK) * 5) * (q > TOCK); g = np.clip((q - GO) / (DOWN - GO), 0, 1); shake(7 * np.exp(-max(0, a) * 5) * (a >= 0)); set_(c, V, T, j=j, snow_=q < GO)
    e = ease((q - TOCK + .30) / .28); r = ease((q - TOCK - .1) / .4); p_ = dict(hip=(-5 * e * (1 - r), 45 - 13 * e * (1 - r)), lean=2 + 34 * e * (1 - r), head=4, nh=(4, 47 - 6 * e * (1 - r)), fh=(18 + 6 * e, 34 - 8.5 * e * (1 - r)), nf=(-12, 0), ff=(11, 0), ang=-104, x=6); lk = (.4, -.8) if q < TOCK + .1 else (.9, .3)
    y = max(0., 26 * 1. + 8 - 8.5 * e - 26) if q < TOCK else 0.; x = p_.pop('x'); m_ = ('talk' if lev(60, T) > .2 else 'guilt') if q < TOCK - .3 else 'calm' if a < 0 else 'shock' if a < .25 else 'guilt'; p_['fh'] = p_['fh'] if q < TOCK + .05 else (18 + 6 * (1 - r) - 14 * r, 26 + 14 * r); me(c, V, T, x, 1, p_, mood=m_, look=lk, blink=0 < a < .12, wind=.15 + .9 * np.exp(-max(0, a - .1) * 4) * (a > .1)); bucket(c, V, x + 25, y, 0, -6)
    if a < .10: heap(c, V, T, q, mood='worry' if q < TOCK - .5 else 'relief' if q < GO else 'shock', look=(0, 1) if q < TOCK - .5 or q > GO else (.5, -.2), head=-14 if q < TOCK - .5 or q > GO else 2)
    if q >= GO: a < .10 and slab(c, V, T, 6 * g + 124 * g ** 2.2, br=min(1, 1.6 * g), z=14 - 22 * g)
    if a >= .10: buried(c, V, T, q, a)
    if a >= 0: pile(c, V, min(1, .75 + 1.6 * a) + .10 * np.sin(np.pi * np.clip(a / .3, 0, 1)))
    with big(c) as p:
        [p.dot(*V.at((100 + 140 * f, 134 - 260 * s_ * s_), 0), (.9 + 1.4 * h) * V.s, (255, 255, 255)) for f, h, k in np.random.default_rng(8).uniform(0, 1, (22, 3)) for s_ in [q - TOCK - .16 * k] if 0 < s_ < .7]
        [FX.puffs(p, *V.at((168 + x, 6), -14), r_ * V.s, (a - t) / n, 26, s_, 0, .3, PL.COLD, size=.16, flat=.3) for x, r_, t, n, s_ in ((0, 132, -.15, .95, 3), (-50, 60, -.10, .74, 4), (52, 60, -.08, .74, 5)) if 0 < a - t < n]; fly(p, V, T)
def l_cup(c, u, q, T):   # RUNA has stopped drinking
    V = View(RX + 13, 27, 3.5 + .5 * ease(u)); YARD['day'](c, V, T); step(c, V, RX, z=40); k = q > .85; tea_(c, V, T, cup_=(17, 55.5 - 1.5 * ease((q - .2) / .8)), mood='shock' if q < .45 else 'calm' if not k else 'focus', blink=.80 < q < .88, look=(.8, 0) if q < 1.5 else (.7, -.1), head=1 + 4 * ease((q - .8) / .5), lean=4 + 5 * ease((q - .8) / .6))
    with big(c) as p: fly(p, V, T)
def l_neat(c, u, q, T):   # and he sweeps it all neatly round them
    V = View(26 + 8 * ease(u), 4, .86 + .05 * ease(u)); w = 1.25 < q < 2.05; set_(c, V, T, snow_=0, runa=dict(cup_=(17, 54), mood='focus', look=(.8, 0), lean=9, head=4, blink=0)); buried(c, V, T, 9, 9, .7); pile(c, V)
    p_ = RE.sweeping(q if q < 1.2 else q - .85 if q > 2.05 else 1.2, T); me(c, V, T, 62, 1, p_, z=-10, mood='calm', look=(.5, -.6) if not w else (-1, .1), head=0 if not w else -3, blink=1.2 < q < 1.3 or 2.0 < q < 2.1); bucket(c, V, 28, z=6)
    with big(c) as p: [puff(p, V, 104 + 3 * i, (q - t) / .5, 16, 3 + i, .4, n=7) for i, t in enumerate((.25, 2.2, 3.1))]; fly(p, V, T)
SHOTS_ = [('l_yard', 3.7, l_yard), ('l_kick', 2.3, l_kick), ('l_gao', d_(57) + .75, l_gao), ('l_dust', d_(58) + 1.0, l_dust), ('l_swing', 2.4, l_swing), ('l_handle', FLAT + .15 + d_(59) + .35, l_handle), ('l_sip', 1.6, l_sip), ('l_jump', CUT, l_jump), ('l_crash', BANG + 1.25, l_crash), ('l_roof', DOWN + 2.1, l_roof), ('l_cup', 2.3, l_cup), ('l_neat', 3.6, l_neat)]
SAY_ = [('l_gao', .30, 57), ('l_dust', .45, 58), ('l_handle', FLAT + .15, 59), ('l_roof', .35, 60)]
F_ = lambda n, a, b, dt, what: [(n, round(float(t), 2), what) for t in np.arange(a, b, dt)]
CUES_ = [*F_('l_yard', .25, 2.6, 1.12, 'broom stroke on snow, soft'), *F_('l_yard', .4, 3.2, .4, 'four pairs of boots in snow, swagger, nearer each time'), ('l_yard', 3.25, 'they stop'),
         ('l_kick', .38, 'boot swings back, cloth'), ('l_kick', KICK_, 'boot hits the wooden bucket, hard'), ('l_kick', KICK_ + .1, 'splash'), ('l_kick', KICK_ + .3, 'bucket lands on its side, rocks twice, wood'), ('l_kick', KICK_ + .2, 'three friends laugh, to the end'), ('l_kick', KICK_ + .85, 'water freezes: thin crackle, five small glints until +1.5'),
         ('l_gao', .1, 'fist goes up, cloth'), ('l_dust', .28, 'the smile vanishes: tiny comic tick'),
         ('l_swing', .2, 'big wind-up, cloth'), ('l_swing', .60, 'boot stamps on ice'), ('l_swing', .66, 'fist through the air, big whoosh, nothing hit'), ('l_swing', SLIP, 'broom stroke and boots slip: squeaky slide on ice'), ('l_swing', .95, 'he flies, rising whistle'), ('l_swing', THUMP, 'flat on his back, heavy thump on ice'), ('l_swing', 1.5, 'little stars, dizzy'),
         *F_('l_handle', .05, .6, .16, 'fat man runs, heavy steps'), ('l_handle', POKE, 'broom handle in the stomach: short soft punch, oof'), ('l_handle', POKE + .24, 'stumbles back, three steps in .3 s'), ('l_handle', POKE + .60, 'sits down hard, big soft thump'), *F_('l_handle', .45, 1.35, .15, 'tall man runs, quick steps'), ('l_handle', 1.24, 'broom turns round low, whoosh'), ('l_handle', SWEPT, 'straw takes his shins, sharp slap'), ('l_handle', FLAT, 'falls flat on his front, thump'), ('l_handle', FLAT + .3, 'little stars, dizzy'),
         ('l_sip', .62, 'she sips tea, happy'), *F_('l_jump', .05, .4, .1, 'small man runs up, light quick steps'), ('l_jump', JUMP, 'jumps off, snow'), ('l_jump', .60, 'he bends down, cloth; the other flies over him, whoosh until 1.1'), ('l_jump', CLASH, 'head first into the leader, very hard'), ('l_jump', CLASH + .28, 'both crash into the two who sit, soft and heavy, then all slide on ice'), ('l_jump', 1.4, 'bucket handle lifts, small clink'),
         ('l_crash', 0., 'four men slide on ice, louder and louder'), ('l_crash', BANG, 'all four into the wooden post, hardest hit of the scene'), ('l_crash', BANG + .05, 'gate and roof tremble, wood rattles for a second'), ('l_crash', BANG + .9, 'snow crumbs patter; they look up, silence'),
         ('l_roof', TOCK - .5, 'they breathe out, relieved'), ('l_roof', TOCK, 'he puts the bucket down: tock. Small, dry, in full silence'), ('l_roof', TOCK + .06, 'snow cracks'), ('l_roof', GO, 'the whole roof of snow slides and falls, rush'), ('l_roof', DOWN, 'it lands on them: huge soft whump'), ('l_roof', DOWN + .55, 'a head and a hand pop out, plop'), ('l_roof', DOWN + 1.2, 'boots kick, a small groan'),
         ('l_cup', .45, 'music stops; she has stopped drinking'), ('l_cup', .85, 'her eyes narrow, one low note'), *[('l_neat', t, 'broom stroke on snow, soft') for t in (.25, 2.2, 3.1)], ('l_neat', 1.25, 'he feels her look and stops; then sweeps on')]
if __name__ == '__main__': n_ = {n: l for n, l, _ in SHOTS_}; assert all(0 <= t < n_[n] for n, t, _ in CUES_) and all(t + d_(i) <= n_[n] for n, t, i in SAY_); print('ok', round(sum(n_.values()), 2), 's')
