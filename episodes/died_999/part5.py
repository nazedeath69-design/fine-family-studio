# Section 5 of SCRIPT.md, "The truth": death 999. Ducks, an old painting, a talk that is too long, the Evenfall, and the light that is Elin.   commands: reel9.py
from reel9 import *
import part3 as PT3
from part3 import town, belltower, puff, clash, FX
from part4 import bell9, BELL_, C2
from knights import evenfall, POSE_E, greatsword, dead_lamp, pauldron, worn, iron
TK = Talk(5); says = TK.says
SR.person('young', AN.HAIR['corvin'], AN.BACK['corvin'], AN.FRONT['corvin'], AN.IRIS['corvin'], AN.BUILD['tobin'], dict(AN.WEAR['tobin'], top='must', sl='cream', col='red'), SR.WHO3['corvin'][1] if isinstance(SR.WHO3['corvin'][1], int) else 0, 1); M['skin'], _sk = M['skin'], 0; SR.WHO3['young'] = SR.WHO3['corvin']; KIT['young'] = dict(under=quilt, hold=greatsword); [KIT.setdefault(w, {}) for w in SR.WHO3]
AN.MOOD.update(plead=(.9, -.9, .7, 'open', 'tear'), call5=(1.2, .8, .9, 'shout', 'tear'), tell=(.66, -.3, .2, 'small'), tell_=(.66, -.3, .2, 'line'), down5=(.4, -.5, .1, 'line'), down5_t=(.42, -.5, .1, 'small'), hot=(1.05, .9, .8, 'shout'), hot_=(1., .8, .8, 'line'), brave=(1.0, -.2, .9, 'small'))
DUSK = (((255, 120, 70), .22), ((70, 16, 60), .26), ((20, 6, 40), .46))
mx = lambda a, b, e: tuple(int(round(x + (y - x) * e)) for x, y in zip(hx(a) if isinstance(a, str) else a, hx(b) if isinstance(b, str) else b)); hx_ = lambda z: '%02x%02x%02x' % tuple(z)
SUN5 = (150., 128.)   # where the sun stands behind the bridge in the evening
def duck(p, x, y, k=1., d=1, T=0., i=0, eat=0., fly=-1):   # brown or white, and always looking as if it had paid for the bread
    c = p.c; c.save(); c.translate(float(x), float(y)); c.scale(float(k * d), float(-k)); C = (((74, 52, 44), (150, 108, 76), (196, 152, 108), (236, 206, 160)), ((120, 110, 130), (206, 204, 214), (244, 242, 240), (255, 255, 255)))[i % 2]; H = ((26, 60, 50), (44, 112, 88), (70, 160, 116), (140, 214, 160)) if i % 2 == 0 else C
    if fly >= 0:
        w = np.sin(T * 24 + i); p.part(p.path([(-13, 1), (-3, 5), (8, 3), (10, -1), (2, -4), (-9, -3)], 1), C, 1.4, .6); p.part(p.tube([(8, 1), (16, 4), (20, 6)], (2.6, 1.9, 1.8)), H, .8, .4); p.dot(21, 6.6, 3., H[1]); p.part(p.path([(23, 7.6), (28, 6), (23, 5)], 0), 'must', .4, .3); p.dot(22, 7.4, .6, (20, 14, 20)); p.part(p.path([(-5, 2), (5, 2), (1, 2 + 20 * w), (-8, 1 + 17 * w)], 1), C, 1.4, .5)
    else:
        b = 1.1 * np.sin(T * 2.2 + 1.7 * i); g = eat * (.5 + .5 * np.sin(T * 9 + i)); p.part(p.path([(-15, 7 + b), (-9, 1 + b), (4, 0 + b), (11, 5 + b), (9, 10 + b), (0, 10 + b), (-8, 9 + b)], 1), C, 2., .7); p.part(p.path([(-9, 7 + b), (-2, 9 + b), (6, 7 + b), (0, 3 + b), (-7, 4 + b)], 1), C, .9, .5, dk=1); hx0, hy = lerp(11, 17, g), lerp(18, 5, g); p.part(p.tube([(7, 7 + b), (lerp(11, 14, g), lerp(12, 10, g) + b), (hx0, hy + b)], (3.2, 2.2, 2.2)), H, 1., .5); p.dot(hx0 + .6, hy + 1 + b, 3.6, H[0]); p.dot(hx0 + .6, hy + 1 + b, 3.1, H[2]); p.part(p.path([(hx0 + 3, hy + 1.6 + b), (hx0 + 9, hy - .6 + b), (hx0 + 3, hy - 1.2 + b)], 1), 'must', .6, .4); p.dot(hx0 + 1.6, hy + 2 + b, .7, (20, 14, 20))
    c.restore()
def river(c, V, T, n=0., e=0., li=1., gap=0):   # the bank, the old bridge, the town behind it. e: 0 morning .. 1 the sun is on the bridge
    import contextlib
    with (soft(c, n) if n else contextlib.nullcontext()):
        c.save(); c.scale(4, 4); p = AN.Pen(c, -1, .5); at = V.at; hz = at((0, 0), 400)[1]; grad(c, (-60, -60, 540, max(30, hz + 4)), tuple(hx_(mx(a, b, e)) for a, b in (('6cc0e8', '3c1c50'), ('b0e2f0', 'a83c50'), ('fff0c8', 'ff9a4c'))), [0, .55, 1.]); sx, sy = at((SUN5[0], SUN5[1] * 1.2), 420); p.glow(sx, sy, 150, mx((255, 244, 190), (255, 120, 60), e), .8); e > .15 and (p.dot(sx, sy, 34 * V.s ** .5, mx((255, 244, 200), (255, 226, 150), e), ease((e - .15) / .5)))
        for i, (x, y, w) in enumerate(((-210, 200, 50), (-20, 232, 66), (230, 210, 44))): X, Y = at((x + 2 * T, y), 420); p.fill(p.path([(X + a * w * V.s * .5, Y + b * w * .14 * V.s) for a, b in ((-1, .4), (-.6, -.5), (-.1, -.2), (.3, -1), (.7, -.2), (1, .4))], 1), mx((255, 252, 244), (196, 70, 90), e), .9)
        s = V.s * PL.kz(390); HL = [(x, 26 + 13 * np.sin(x / 47.) + 7 * np.sin(x / 19.)) for x in np.linspace(V.cx - 300 / s, V.cx + 300 / s, 50)]; p.fill(p.path([at((HL[0][0], -40), 390), *[at(z, 390) for z in HL], at((HL[-1][0], -40), 390)], 0), mx((158, 200, 180), (96, 44, 88), e))
        for i in range(-14, 9):   # the town: small houses, and over all of them the bell
            a, b = np.random.default_rng(i + 700).uniform(0, 1, 2); x = i * 21 + 7 * a - 90; h = 24 + 20 * b; w = 9 + 3 * a; yb = 18; q = [(x - w, yb), (x - w, yb + h), (x, yb + h + 13), (x + w, yb + h), (x + w, yb)]; p.part(p.path([at(z, 380) for z in q], 0), tuple(mx(u, v, e) for u, v in zip(((120, 92, 100), (214, 180, 164), (240, 214, 190), (255, 238, 214)), ((40, 20, 54), (82, 40, 86), (112, 54, 92), (200, 96, 92)))), 3 * s, .7); p.fill(p.path([at(z, 380) for z in ((x - w - 2, yb + h), (x, yb + h + 15), (x + w + 2, yb + h))], 0), mx((176, 92, 84), (70, 28, 66), e)); e > .3 and p.fill(p.path([at(z, 380) for z in ((x - 2.4, yb + h * .4), (x - 2.4, yb + h * .7), (x + 2.4, yb + h * .7), (x + 2.4, yb + h * .4))]), (255, 206, 110), ease((e - .3) / .3))
        X, Y = at((-176, 20), 385); belltower(c, X, Y, .78 * s); wy0, wy1 = at((0, 0), 372)[1], at((0, 0), 62)[1]; grad(c, (-60, wy0, 540, wy1), tuple(hx_(mx(a, b, e)) for a, b in (('bfe6e4', 'f08a50'), ('6cb8cc', '8c3460'), ('3c86a8', '2c1848'))), [0, .4, 1.])
        for i, (a, b, g) in enumerate(np.random.default_rng(12).uniform(0, 1, (46, 3))): z = 70 + 290 * a ** 1.3; X, Y = at((V.cx + (b - .5) * 620 / (V.s * PL.kz(z)) + 6 * np.sin(T * .8 + 9 * g), 0), z); l = (10 + 22 * g) * V.s * PL.kz(z); near = np.exp(-((X - sx) / 46.) ** 2); p.stroke([(X - l, Y), (X + l, Y)], 1.2 * V.s * PL.kz(z), mx((236, 252, 250), (255, 190, 110), e), .5 + .4 * near * e)
        zb = 300; BR5 = tuple(mx(u, v, e) for u, v in zip(((96, 84, 104), (170, 152, 158), (208, 192, 186), (244, 232, 214)), ((26, 12, 40), (54, 26, 62), (80, 36, 72), (255, 150, 90)))); top = lambda x: 62 + 22 * np.cos(np.clip(x / 190., -1.5, 1.5)); O = [at((x, top(x) + 9), zb) for x in np.linspace(-330, 330, 41)]; L = [at((-330, -6), zb)]; q = skia.Path(); q.addPoly([skia.Point(*map(float, z)) for z in O + [at((330, -6), zb), at((-330, -6), zb)]], True); H_ = skia.Path()
        for cx, r, h in ((0, 54, 58), (-124, 42, 46), (124, 42, 46), (-226, 30, 30), (226, 30, 30)): H_.addPoly([skia.Point(*map(float, at((cx + r * np.cos(a), h * np.sin(a) - 6), zb))) for a in np.linspace(0, np.pi, 20)], True)
        q = skia.Op(q, H_, skia.PathOp.kDifference_PathOp); p.part(q, BR5, 5 * s, 1.1); p.clip(q); [p.stroke([at((x + 7 * (j % 2), 84 - 13 * j), zb), at((x + 7 * (j % 2), 73 - 13 * j), zb)], .6, BR5[0], .5, 0) for j in range(7) for x in range(-320, 330, 15)]; [p.stroke([at((x, top(x) - 4 - 13 * j), zb) for x in np.linspace(-330, 330, 30)], .6, BR5[0], .5, 0) for j in range(6)]; c.restore(); p.stroke(O, 2.2 * s, BR5[3], .9, 0)
        p.glow(sx, sy, 60, (255, 200, 120), .8 * ease((e - .6) / .4))
        G = tuple(mx(u, v, e) for u, v in zip(((40, 92, 60), (92, 156, 74), (132, 192, 92), (206, 236, 140)), ((26, 20, 44), (58, 42, 66), (88, 56, 72), (255, 150, 90)))); X = np.linspace(V.cx - 260 / V.s, V.cx + 260 / V.s, 50); E = [at((x, 1.6 * np.sin(x / 13.) + 1.5 * np.sin(x / 5.)), 62) for x in X]; p.fill(p.path([(-60, 340), *E, (540, 340)], 0), G[2]); p.stroke(E, 2.4 * V.s, G[1], 1, 0); grad(c, (-60, at((0, 0), 40)[1], 540, 300), tuple(hx_(z) for z in (G[2], G[1])), None, .8)
        for i in range(int(X[0] // 12), int(X[-1] // 12) + 1): a, b, g = np.random.default_rng(i + 7000).uniform(0, 1, 3); z = 60 - 90 * b; x = i * 12 + 9 * a; [p.stroke([at((x + j, 0), z), at((x + 2 * j + 1.3 * np.sin(T * 3 + x), 6 + 5 * g), z)], .9 * V.s * PL.kz(z), G[3] if j == 0 else G[0], .8) for j in (-2, 0, 2)]; g > .72 and p.dot(*at((x, 7), z), 1.7 * V.s, mx(((255, 250, 240), (255, 214, 90), (240, 130, 130))[i % 3], (150, 80, 110), e))
        c.restore()
def kettle(c, V, x, z, e=0.):   # the stone he sits on
    G = ((70, 64, 84), (134, 128, 144), (176, 170, 176), (226, 222, 216))
    with world(c, V, x, z) as p: p.part(p.path([(-36, -3), (-32, 20), (-16, 30), (14, 30), (30, 21), (36, -3)], 1), G, 4, 1.); p.stroke([(-20, 12), (-6, 15), (0, 9)], .7, G[0]); e and p.fill(p.path([(-36, -3), (-32, 20), (-16, 30), (14, 30), (30, 21), (36, -3)], 1), (60, 16, 50), .4 * e)
SITC = dict(hip=(-2, 26), nf=(24, 0), ff=(16, 0), nh=(18, 42), fh=(12, 38), lean=10, head=6, wind=.15)
def tob(c, V, T, x, d=1, z=0., tone=AN.DAY, sh=.45, **q): act(c, V, 'tobinb', x, d, T, z, tone, sh, **q)
def cor(c, V, T, x, d=1, z=8., tone=AN.DAY, sh=.4, **q): act(c, V, 'corvin_bare', x, d, T, z, tone, sh, **{**SITC, **q})
def stuck(c, V, x, z, tone=None):   # his sword, beside him in the grass
    with world(c, V, x, z) as p: p.c.save(); p.c.clipRect(skia.Rect.MakeLTRB(-60, 0, 60, 200)); p.c.translate(0, 66); p.c.scale(1.38, 1.38); p.c.rotate(-87); greatsword(p); p.c.restore()
RX = -46.; TX = 46.   # where the two of them are
DK5 = lambda c, V, T, n=5, e=0., fly=-1: big5(c, V, T, n, e, fly)
def big5(c, V, T, n, e, fly):
    with big(c) as p: [duck(p, *((V.at((20 + 27 * i - 8 * (i % 2), 0), 66 + 13 * (i % 3))) if fly < 0 else (V.at((20 + 27 * i - 8 * (i % 2) + 150 * fly * (1 + .2 * i), 190 * fly * (1 + .12 * (i % 3)) + 5), 66))), .8 * V.s, -1 if i % 3 and fly < 0 else 1, T, i, .7 * (fly < 0), fly) for i in range(n)]
# ---- shots
def dash5(c, u, q, T):   # half dressed, past Elin, who still has his boots in her hand
    x = -190 + 260 * q; V = View(lerp(-60, 70, ease(u)), 16, 1.5); town(c, V, T, 2.2); g = P2.walk(x / 47., 'tobinb'); lk = ease((q - .55) / .3)
    act(c, V, 'elin', 22, -1 if q < .78 else 1, T, 20, AN.DAY, .5, nh=(lerp(22, 15, lk), lerp(66, 48, lk)), fh=(-6, 44), mood='talk_e' if q < .5 else 'wow', look=(.7, .1), lean=4 - 7 * np.exp(-((q - .8) / .15) ** 2), wind=.3 + .6 * (.7 < q < 1.1))
    with world(c, V, 22 + (22 - 7 * lk) * (-1 if q < .78 else 1) * .92, 18) as p: y = (lerp(66, 48, lk)) * .92; pair9(p, (-5, y - 15 + 2 * np.sin(q * 20), 8), (6, y - 17 + 2 * np.sin(q * 20 + 1), -10), .8, 3)
    act(c, V, 'tobinb', x, 1, T, 0, AN.DAY, .5, **{**g, 'lean': 24, 'nh': (20 + 6 * np.sin(x / 9.), 54), 'fh': (-16 - 6 * np.sin(x / 9.), 52), 'wind': 1.}, mood='hot_', look=(.8, 0)); [puff(c, V, x - 18 - 20 * i, .2 + .25 * i, 13, 2, i, -.3) for i in (0, 1)]
def bridge5(c, u, q, T):   # under the old bridge a huge man in black is feeding ducks
    V = View(lerp(4, -4, u), 6, lerp(1.34, 1.46, ease(u))); river(c, V, T, .6); DK5(c, V, T, 6); stuck(c, V, RX - 52, 12); kettle(c, V, RX - 2, 12); a = (q * 1.1) % 1; cor(c, V, T, RX, 1, nh=(lerp(18, 30, np.exp(-((q - .5) / .14) ** 2)), 42 + 8 * np.exp(-((q - .5) / .14) ** 2)), mood='kind' if q < 1.3 else 'tell_', look=(.7, -.4) if q < 1.3 else (.9, .1))
    with big(c) as p: [p.dot(*V.at((lerp(RX + 40, 40 + 20 * i, t), 50 + 30 * t - 60 * t * t), lerp(8, 66, t)), 1.5 * V.s, (244, 220, 170)) for i in range(3) for t in ((q - .5 - .04 * i) / .55,) if 0 < t < 1]
    x = lerp(190, TX + 18, ease(q / .95)); g = P2.walk(-x / 47., 'tobinb'); w = 1 - ease((q - .7) / .25); tob(c, V, T, x, -1, 0, **{**({**g, 'lean': 20 * w} if w > .02 else {}), 'nh': (lerp(28, 18, w), lerp(66, 54, w)), 'fh': (-14 * w + 6 * (1 - w), 48), 'lean': 20 * w - 4 * (1 - w) + 8 * np.exp(-((q - 1.) / .12) ** 2), 'wind': .3 + .6 * w}, mood='hot' if says(0, T) else 'hot_', look=(.8, .1))
def two5(c, V, T, n=4, e=0., mc='tell_', mt='hot_', lc=(.9, .1), lt=(.8, .1), c_={}, t_={}, tone=AN.DAY, seat=False):
    river(c, V, T, n, e); DK5(c, V, T, 5, e); stuck(c, V, RX - 52, 12); kettle(c, V, RX - 2, 12, e); cor(c, V, T, RX, 1, 8, tone, mood=mc, look=lc, **c_); seat and kettle(c, V, TX + 4, 10, e); tob(c, V, T, TX, -1, 0, tone, **{**(dict(hip=(0, 31), nf=(20, 0), ff=(25, 0), nh=(18, 34), fh=(14, 32), lean=8, head=2, wind=.1) if seat else dict(nh=(14, 46), fh=(4, 42))), **t_}, mood=mt, look=lt)
def sit5(c, u, q, T): two5(c, aim(RX + 6, 76, 4.2 + .2 * u, 126), T, 6, 0., 'down5_t' if says(1, T) and q < 1.3 else 'tell' if says(1, T) else 'tell_', lc=(.5, -.6) if q < .25 else (.9, .0), c_=dict(head=2, nh=(16, 46)))
def hurt5(c, u, q, T): two5(c, aim(TX + 2, 77, 4.8 + .2 * u, 134), T, 8, 0., mt='hot_' if q < .35 else 'wow', lt=(.8, -.1), t_=dict(head=-3 + 5 * ease((q - .3) / .3)))
# ---- an old painting: brown ink, one red, one gold
SEP = skia.ColorFilters.Matrix([.52, .46, .10, 0, .05, .42, .42, .10, 0, .0, .28, .30, .14, 0, -.03, 0, 0, 0, 1, 0])
def paint5(f, seed=1, red=0):   # inside a brushed edge on old paper. The gold of the sun and of the bell stays gold
    def g(c, u, q, T):
        c.clear(C4((222, 196, 150))); r = np.random.default_rng(seed + 40)
        with big(c) as p: [p.dot(a * 480, b * 270, 20 + 60 * e, ((206, 176, 128), (232, 210, 168))[i % 2], .35) for i, (a, b, e) in enumerate(r.uniform(0, 1, (26, 3)))]
        a = np.linspace(0, 2 * np.pi, 64)[:-1]; k = .55 + .45 * ease(q / .5); w = r.uniform(-1, 1, 63); P_ = [(960 + 905 * k * np.sign(np.cos(z)) * abs(np.cos(z)) ** .38 + 20 * e, 532 + 482 * k * np.sign(np.sin(z)) * abs(np.sin(z)) ** .38 + 20 * e) for z, e in zip(a, w)]; m = AN.Pen(c, -1, 1).path(P_, 1)
        c.save(); c.clipPath(m, True); c.saveLayer(None, skia.Paint(ColorFilter=SEP)); f(c, u, q, T); c.restore(); c.drawColor(C4((255, 214, 150), .10)); c.restore()
        with big(c) as p: L = [(x / 4, y / 4) for x, y in P_]; L.append(L[0]); p.stroke(L, 5., (222, 196, 150), .9); p.stroke(L, 1.6, (110, 66, 46), .75); [p.stroke([(x, y), (x + 7 * np.cos(z), y + 5 * np.sin(z))], .8, (110, 66, 46), .5) for (x, y), z in zip(L[::3], a[::3])]
        if red: red(c, u, q, T)
        q < .18 and OA.POST.update(white=.6 - 3.4 * q)
    return g
def gold_sun(x, y, r, a=1.):
    def f(c, u, q, T):
        with big(c) as p: p.glow(x, y, r * 4, (255, 180, 60), .55 * a); p.dot(x, y, r, (236, 150, 50), a); p.dot(x, y, r * .8, (255, 214, 110), a)
    return f
PE = dict(a=((-50, 138), (-44, 84), (50, 142), (46, 80)), ang=(104, 246, 74, -66), glow=1.)
def efall(c, V, x, h, z, k, T, d=-1, q=POSE_E, tone=None): X, Y = V.at((x, h), z); evenfall(c, 4 * X, 4 * Y, 4 * V.s * PL.kz(z) * k, d, T, q, tone)
def old1(c, u, q, T):   # the same town, the same bell, a thin squire. And something with four arms comes over the bridge
    V = View(6, 22, 1.2 + .08 * u); river(c, V, T, 0, .8); up = ease((q - .9) / 2.6); c.save(); c.scale(4, 4); c.clipRect(skia.Rect.MakeLTRB(-60, -60, 540, V.at((0, 77), 300)[1] - 1)); c.scale(.25, .25); efall(c, V, 96, lerp(-130, 62, up), 330, 1.35, T, -1, POSE_E, None); c.restore(); act(c, V, 'young', -50, 1, T, 0, AN.DAY, .5, nh=(16, 46), fh=(-4, 42), ang=-64, hold=crooked, mood='wow' if q > 2.2 else 'sure', look=(.9, .7), head=-6 * up, wind=.5)
TABLE = ('mason', 'gran', 'jory', 'baker', 'clerk', 'weaver')
def old2(c, u, q, T):   # breakfast. Every morning one more empty chair
    V = View(0, 36, 1.55 + .12 * u); WD = ((52, 26, 24), (120, 76, 54), (170, 116, 78), (224, 176, 124)); c.save(); c.scale(4, 4); p = AN.Pen(c, -1, .5); grad(c, (-60, -60, 540, 200), ('c89c6c', 'e8c894')); wx, wy = V.at((0, 128), 120); p.glow(wx, wy, 120, (255, 230, 170), .9); [p.part(p.path([(wx + o - 20, wy - 24), (wx + o + 20, wy - 24), (wx + o + 20, wy + 22), (wx + o - 20, wy + 22)]), ((90, 54, 40), (255, 240, 200), (255, 246, 214), (255, 250, 230)), 1, .6) or p.stroke([(wx + o, wy - 24), (wx + o, wy + 22)], 2, WD[1]) for o in (-120, 0, 120)]; grad(c, (-60, V.at((0, 0), 60)[1], 540, 330), ('a87850', '8a5c40')); c.restore(); n = len(TABLE); L = TK[3]; tg = lambda i: .35 + (L + .2) * (i + .5) / n
    for i, w in enumerate(TABLE):
        x = -128 + 40 * i + (42 if i > 2 else 0); t = q - tg(i)
        with world(c, V, x, 26) as p: [p.part(p.path([(a, 0), (a + 4, 0), (a + 4, 74), (a, 74)]), WD, 1.2, .6) for a in (-17, 13)]; [p.part(p.path([(-16, y), (16, y), (16, y + 6), (-16, y + 6)]), WD, 1, .5) for y in (54, 66)]
        if t < .3: c.saveLayer(None, skia.Paint(Alphaf=float(1 - ease(t / .3)))); act(c, V, w, x, 1 if i < 3 else -1, T, 18, AN.DAY, 0, hip=(0, 30), nh=(15, 44 + 5 * max(0, np.sin(T * 2 + 2 * i))), fh=(8, 40), nf=(10, 0), ff=(14, 0), lean=4, mood='smile' if i % 2 else 'glad', look=(.5, 0)); c.restore()
    act(c, V, 'young', 0, 1, T, 16, AN.DAY, 0, hip=(0, 30), nh=(13, 40), fh=(-10, 40), nf=(10, 0), ff=(14, 0), lean=lerp(0, 7, u), head=lerp(-2, 12, ease((q - L * .5) / 1.2)), mood='glad' if q < tg(1) else 'unsure' if q < tg(3) else 'down5', look=(.3, -.2 - .5 * u))
    with world(c, V, 0, 0) as p:
        p.part(p.path([(-168, 38), (168, 38), (172, 31), (-172, 31)]), WD, 2, .8); [p.part(p.path([(a, 0), (a + 9, 0), (a + 9, 31), (a, 31)]), WD, 1.6, .7) for a in (-150, 141)]; [(p.part(p.path([(x - 10, 38), (x + 10, 38), (x + 6, 42), (x - 6, 42)], 0), 'pearl', .8, .4), p.part(p.path([(x + 13, 38), (x + 19, 38), (x + 19, 46), (x + 13, 46)], 0), 'must', .8, .4)) for x in (-128, -88, -48, 6, 34, 74, 114)]
def lights2(c, u, q, T):   # what is left of them goes up and away, gold
    V = View(0, 36, 1.55 + .12 * u); n = len(TABLE)
    with big(c) as p:
        for i in range(n):
            t = q - (.35 + (TK[3] + .2) * (i + .5) / n); x = -128 + 40 * i + (42 if i > 2 else 0)
            if t > 0: k = min(1, t / 1.3); X, Y = V.at((lerp(x, 190, k * k), 62 + 90 * k), 18); p.glow(X, Y, 20, (255, 180, 60), .7 * (1 - k ** 4)); p.dot(X, Y, 3.2 * (1 - .4 * k), (255, 232, 160), 1 - k ** 5)
BOT = ((44, 100), (48, 74))
def old3(c, u, q, T):   # I had two hands. It has four
    V = View(8, 40, 1.06 + .1 * u); river(c, V, T, 0, .95); s = np.sin(q * 4.2); hit = [.9, 1.9, 2.9]; k = sum(np.exp(-((q - h) / .12) ** 2) for h in hit); w = ease((q % 1.) / .8); PO = dict(a=((-36, lerp(150, 128, k)), (-50, 90), (52 + 6 * k, lerp(146, 112, k)), (50, 84 + 6 * s)), ang=(lerp(60, 20, k), 230, lerp(70, 4, k), -12 + 8 * s), glow=1.); efall(c, V, 112, 0, 40, 1.32, T, -1, PO); act(c, V, 'young', -52 - 12 * u, 1, T, 0, AN.DAY, .5, hip=(-4 - 3 * k, 40 - 4 * k), nh=(22 - 4 * k, 66), fh=(14, 60), ang=lerp(60, 78, k), lean=-4 - 8 * k, nf=(18, 0), ff=(-20, 0), mood='heave', look=(.9, .5), wind=.8); [clash(c, V, -14, 92, q - h, 0, 26, 16, i) for i, h in enumerate(hit)]; OA.shake(.9 * k)
RED1 = lambda c, u, q, T: None
# ---- and back
def every5(c, u, q, T): two5(c, aim(TX - 2, 77, 4.5 + .25 * u, 132), T, 7, .12, mt='plead' if says(5, T) else 'ache', lt=(.8, .1), t_=dict(head=4))
def before5(c, u, q, T): two5(c, aim(RX + 8, 76, 4.3 + .2 * u, 126), T, 7, .2, 'down5_t' if says(6, T) and q < TK[6] * .62 else 'tell' if says(6, T) else 'wet', lc=(.6, -.5) if q < TK[6] * .6 else (.9, .05), c_=dict(nh=(14, 40), head=8 - 7 * ease((q - TK[6] * .6) / .4)))
def told5(c, u, q, T): k = ease(q / .18); V = View(0, 14, 1.72 + .06 * u); river(c, V, T, 2, .3); DK5(c, V, T, 5, .3, -1); stuck(c, V, RX - 52, 12); kettle(c, V, RX - 2, 12, .3); cor(c, V, T, RX, 1, mood='tell_', look=(.9, .2), head=-2); tob(c, V, T, TX - 6 * k, -1, 0, nh=(lerp(14, -12, k), lerp(46, 44, k)), fh=(lerp(4, 20, k), lerp(42, 44, k)), lean=12 * k, nf=(-9, 0), ff=(12, 0), mood='hot' if says(7, T) else 'hot_', look=(.8, .2), wind=.3 + .6 * np.exp(-3 * q))
def afraid5(c, u, q, T): two5(c, aim(RX + 8, 76, 4.7 + .25 * u, 124), T, 8, .42, 'down5_t' if says(8, T) else 'down5', lc=(.3, -.8), c_=dict(nh=(13, 38), head=11))
def gotup5(c, u, q, T): two5(c, aim(0, 58, 2.3 + .12 * u, 138), T, 4, .55, 'tell' if says(9, T) else 'kind', 'wow' if q < 1. else 'ache', lc=(.9, .0), lt=(.8, .2), t_=dict(head=-3))
def ducks5(c, u, q, T):   # they talked too long
    V = View(lerp(0, 14, u), lerp(8, 30, ease((q - .2) / .9)), 1.4 - .14 * u); e = lerp(.6, 1., ease(q / .8)); river(c, V, T, .5, e); stuck(c, V, RX - 52, 12); kettle(c, V, RX - 2, 12, e); cor(c, V, T, RX, 1, 8, DUSK, mood='grim', look=(.9, .6), head=-7 * ease(q / .5), wind=.5); tob(c, V, T, TX, 1 if q > .5 else -1, 0, DUSK, nh=(12, 46), fh=(-2, 42), mood='wow', look=(.7, .6), wind=.6); DK5(c, V, T, 6, e, max(0., q - .25)); OA.CAM['float_'] = 1.5
LAMPS = None
def lamps5(c, u, q, T):   # one street after another
    c.save(); c.scale(4, 4); k = ease(q / 1.9); grad(c, (-60, -60, 540, 330), tuple(hx_(mx(a, b, k)) for a, b in (('5c2048', '1c0e30'), ('b04850', '5a2248'), ('f08850', 'a83c44')))); p = AN.Pen(c, -1, .5)
    for j in range(5):   # rows of roofs, the nearest in front
        y = 120 + 32 * j; s = .62 + .17 * j; off = q > .25 + .34 * j; C_ = mx((90, 40, 80), (26, 14, 40), j / 4.); C_ = mx(C_, (16, 9, 28), ease((q - .25 - .34 * j) / .15))
        for i in range(-1, 13):
            a, b, g = np.random.default_rng(j * 100 + i + 9).uniform(0, 1, 3); x = i * 42 * s ** .5 + 14 * a - 10 * j + 6 * u * j; w = 21 * s; h = (26 + 22 * b) * s; p.fill(p.path([(x - w, y + 90), (x - w, y - h * .2), (x, y - h), (x + w, y - h * .2), (x + w, y + 90)], 0), C_); p.stroke([(x - w, y - h * .2), (x, y - h), (x + w, y - h * .2)], 1.2, mx((230, 110, 90), (60, 30, 60), 1. if off else 0.), .9)
            on = not (q > .25 + .34 * j + .012 * i)
            for m in (-.4, .35): X, Y = x + m * w, y + 8 * s + 6 * g; p.fill(p.path([(X - 3 * s, Y - 5 * s), (X + 3 * s, Y - 5 * s), (X + 3 * s, Y + 5 * s), (X - 3 * s, Y + 5 * s)]), (255, 214, 120) if on else (14, 8, 26)); on and p.glow(X, Y, 15 * s, (255, 170, 70), .5)
        j == 0 and (c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix([m_ for i_, e_ in enumerate((lerp(.9, .24, k), lerp(.56, .17, k), lerp(.66, .32, k))) for m_ in ([0] * i_ + [e_] + [0] * (4 - i_))] + [0, 0, 0, 1, 0]))), belltower(c, 352, y + 74, 1.2), c.restore())
    c.restore(); q > .25 and OA.shake(.3)
AWAY = dict(a=((-20, 92), (-18, 74), (20, 90), (18, 72)), ang=(-96, -84, -84, -96), glow=.6)
def over5(c, u, q, T):   # no roar. It steps over the river
    V = View(14, 34, .96 + .05 * u); river(c, V, T, 0, 1.); k = ease(q / 2.1); st = np.sin(np.pi * ((q * 1.15) % 1)); z = lerp(330, 120, k); x = lerp(150, 86, k); h = lerp(20, 2, k) + 10 * st; efall(c, V, x, h, z, 1.75, T, -1, AWAY, None); OA.shake(1.8 * np.exp(-9 * ((q * 1.15) % 1)) * (q > .2)); act(c, V, 'corvin_bare', -96, 1, T, 8, DUSK, .5, nh=(16, 52), fh=(-8, 46), ang=-70, hip=(0, 43), lean=6, mood='stern', look=(.9, .8), wind=.9); tob(c, V, T, -34, 1, 0, DUSK, nh=(12, 52), fh=(0, 46), lean=-5, mood='shock', look=(.9, .9), head=-9, wind=.9)
    with big(c) as p: [p.glow(*V.at((x - 40 + 80 * a, 0), 110 + 60 * b), 20, (20, 8, 40), .5) for a, b in ((.2, .3), (.7, .8))]
def swords5(c, u, q, T):   # four, one after another, like the hands of a clock
    c.save(); c.scale(4, 4); rad(c, 240, 130, 300, ('ffb060', 'c84848', '4c1c4c', '160a24'), [0, .3, .7, 1.]); p = AN.Pen(c, -1, .5); p.dot(240, 104, 74, (255, 214, 130), .9); [p.stroke([(240 + 92 * np.sin(a), 120 - 92 * np.cos(a)), (240 + (104 if i % 3 else 110) * np.sin(a), 120 - (104 if i % 3 else 110) * np.cos(a))], 2.2 if i % 3 == 0 else 1.1, (90, 24, 50), .8) for i, a in enumerate(np.linspace(0, 2 * np.pi, 13)[:-1])]; c.restore(); B5 = [.18, .55, .92, 1.29]; E = lambda i: ease((q - B5[i]) / .16); m = lambda a, b, i: tuple(lerp(np.array(a, float), np.array(b, float), E(i))); D_ = POSE_E
    PO = dict(a=(m(AWAY['a'][0], D_['a'][0], 0), m(AWAY['a'][1], D_['a'][1], 2), m(AWAY['a'][2], D_['a'][2], 1), m(AWAY['a'][3], D_['a'][3], 3)), ang=(lerp(-96, 104 - 360, E(0)), lerp(-84, 246 - 360, E(2)), lerp(-84, 74, E(1)), lerp(-96, -66, E(3))), glow=.8 + .3 * np.sin(q * 6)); evenfall(c, 960, 1200, 5.6 + .3 * u, 1, T, PO); OA.shake(sum(1.6 * np.exp(-14 * (q - b)) for b in B5 if q > b)); OA.CAM['float_'] = .6
    with big(c) as p: [FX.star(p, *z, 26 * np.exp(-9 * (q - b)), 4, (255, 240, 200)) for b, z in zip(B5, ((150, 60), (330, 60), (160, 190), (330, 190))) if b < q < b + .4]
HIT5 = 1.02
def strike(q, h):   # one of them, faster than anything in 998 lives
    k = ease((q - h + .10) / .10); w = ease((q - h + .6) / .4); return dict(a=((-50, 138), (-26, 80), tuple(lerp(np.array((50, 142.)), np.array((28, 152.)), w) * (1 - k) + np.array((62, 76.)) * k), (46, 80)), ang=(104, 262, lerp(lerp(74, 118, w), -26, k), -66), glow=1.)
def push5(c, u, q, T):   # somebody pushes him away
    h = HIT5; V = View(lerp(20, 14, u), 24, 1.14 + .1 * u); river(c, V, T, .8, 1.); efall(c, V, 154, 0, 40, 1.3, T, -1, strike(q, h)); act(c, V, 'corvin_bare', -150, 1, T, 22, DUSK, .4, **{**P2.walk(q * 3, 'corvin'), 'nh': (22, 62), 'fh': (-8, 50), 'ang': 30, 'lean': 14, 'wind': .9}, mood='shout', look=(.9, .4)); p0 = h - .17; t = q - p0
    if t < 0: tob(c, V, T, 34, 1, 0, DUSK, nh=(12, 54), fh=(4, 48), lean=-8, head=-10, hip=(-2, 41), mood='shock', look=(.8, .9), wind=.7)
    else: r_ = min(1, t / .5); tob(c, V, T, 34 + 92 * ease(r_), 1, -26, DUSK, **{**dict(up9(LOOSE, 18 * 4 * r_ * (1 - r_) - 30 * ease(r_))), 'roll': 82 * ease(r_)}, mood='shock', look=(-.6, .2), wind=.9)
    x = lerp(-150, 14, min(1, q / p0) ** .9) + (8 * ease(t / .12) if t > 0 else 0); g = P2.walk(x / 46., 'elin'); k = ease((t + .1) / .1); hitw = q - h
    if hitw < .05: act(c, V, 'elin', x, 1, T, 0, DUSK, .5, **{**(g if t < 0 else dict(nf=(-19, 0), ff=(18, 0), hip=(8, 40))), 'lean': lerp(20, 24, k), 'nh': (lerp(12, 34, k), lerp(52, 62, k)), 'fh': (lerp(-10, 31, k), lerp(50, 57, k)), 'wind': 1.}, mood='hot_' if t < 0 else 'hot', look=(.9, .1)); pair5(c, V, x, T, t)
    else: glow_girl(c, V, T, x, hitw)
    if 0 <= hitw < .5:
        with big(c) as p: X, Y = V.at((24, 46), 0); FX.streaks(p, q, -70, 12, a=.7 * (1 - 2 * hitw)); FX.star(p, X, Y, 90 * np.exp(-6 * hitw), 8, (255, 244, 210)); p.stroke([(X + (10 + 380 * hitw) * np.cos(z), Y + (10 + 380 * hitw) * np.sin(z)) for z in np.linspace(0, 6.3, 60)], 4.4 - 8 * hitw, (255, 244, 214), .9 - 1.7 * hitw)
    OA.shake(OA.pulse(q, h, 5., 4)); 0 <= hitw < .08 and OA.POST.update(white=.9 - 9 * hitw)
def pair5(c, V, x, T, t):   # his boots. She had run after him with them
    with world(c, V, x - 12 if t < 0 else x + 10 + 120 * t, 6) as p: y = 48 if t < 0 else 48 + 60 * t - 330 * t * t; pair9(p, (-5, max(2, y - 14), 8 - 300 * max(0, t)), (6, max(2, y - 15), -10 - 240 * max(0, t)), .8, 3)
def glow_girl(c, V, T, x, t, **q):   # no wound: she turns into light, from her hands on
    c.saveLayer(None, skia.Paint(Alphaf=float(max(0, 1 - ease((t - .1) / 1.1))))); act(c, V, 'elin', x, 1, T, 0, (((255, 230, 150), .5), ((255, 190, 90), .4), ((255, 160, 80), .5)), .2, **{**dict(nf=(-15, 0), ff=(14, 0), hip=(4, 43), lean=8, nh=(26, 58), fh=(18, 50), mood='brave', look=(.8, -.1)), **q}); c.restore()
def taken5(c, u, q, T):   # ELIN: Try not to. And then she is a small light
    V = aim(6, 84, 4.6 + .3 * u, 134); river(c, V, T, 8, 1.); a = q - TK[10] - .10; k = ease(a / .5); act(c, V, 'elin', 2, 1, T, 0, (((255, 220, 140), .30 + .3 * k), ((255, 150, 80), .26), ((90, 30, 60), .34 * (1 - k))), 0, nh=(25, 60), fh=(14, 50), lean=7, mood='brave' if says(10, T) or a < 0 else 'still_s' if 'still_s' in AN.MOOD else 'soft_', look=(.8, -.2), wind=.7) if a < .55 and not a > 0 else None
    if a > 0:
        c.saveLayer(None, skia.Paint(Alphaf=float(1 - ease(a / .5)))); act(c, V, 'elin', 2, 1, T, 0, (((255, 240, 180), .6), ((255, 210, 120), .5), ((255, 190, 100), .5)), 0, nh=(25, 60), fh=(14, 50), lean=7, mood='brave', look=(.8, -.2), wind=.7); c.restore()
    with big(c) as p:
        X0, Y0 = V.at((10, 62), 0)
        for i, (b, e, g) in enumerate(np.random.default_rng(3).uniform(0, 1, (70, 3))): t = a - .1 * b; t > 0 and p.dot(X0 + (b - .5) * 110 * (1 - min(1, t / .9)) + 60 * max(0, t - .5) ** 1.5 * 3, Y0 + (e - .5) * 190 * (1 - min(1, t / .9)) - 130 * max(0, t - .5) ** 1.5 * 2, 1.2 + 2 * g, (255, 236, 170), .9 * min(1, t / .1))
        if a > 0: t = max(0, a - .5); X, Y = X0 + 170 * t ** 1.5, Y0 - 250 * t ** 1.5; p.glow(X, Y, 80, (255, 190, 90), .8 * ease(a / .5)); p.dot(X, Y, 9 * ease((a - .1) / .5), (255, 250, 220), 1)
def hammer5(c, u, q, T):   # her hammer drops into the grass
    V = View(0, -22, 4.4); river(c, V, T, 5, 1.); t = min(q, .42); y = 50 - 283 * t * t if q < .42 else 0; b = max(0, 7 * np.sin((q - .42) * 14) * np.exp(-7 * (q - .42))) if q > .42 else 0
    with world(c, V, 0, 6) as p: FX.shadow(p, 0, 0, 24, .4) if 0 else None; p.c.translate(2, max(0, y) + 2 + b); p.c.rotate(-70 + 260 * t - 5); p.part(p.tube([(-26, 0), (18, 0)], (2.3, 2.1)), 'wood', 1, .6); p.part(p.path([(14, -12), (28, -12), (28, 13), (14, 13)], 0), 'iron', 2., .9)
    with big(c) as p: [p.stroke([V.at((x, -2), -20), V.at((x + 2 * np.sin(T * 3 + x), 11 + 5 * np.sin(x * 7)), -20)], 4.2, ((58, 34, 66), (96, 50, 74), (200, 100, 84))[i % 3], .95) for i, x in enumerate(np.linspace(-60, 60, 40))]; q > .42 and [p.dot(*V.at((8 * i - 24, 4 + 30 * (q - .42) * (1 + i % 3) - 90 * (q - .42) ** 2)), 1.6, (160, 90, 90), max(0, 1 - 2 * (q - .42))) for i in range(7)]; k = ease((q - .5) / .7); p.glow(240, 20 - 40 * k, 90, (255, 190, 90), .6 * (1 - k))
    OA.shake(OA.pulse(q, .42, 1.4, 9))
def lantern5(c, u, q, T):   # the light is in the lantern
    c.save(); c.scale(4, 4); rad(c, 240, 130, 320, ('7a2c50', '3a1440', '120820'), [0, .5, 1.]); c.restore(); k = ease(q / .55); evenfall(c, 960, 2080, 13.6 + .8 * u, -1, T, dict(POSE_E, glow=.7 + .5 * k)); y = 2080 - 112 * (13.6 + .8 * u)
    with big(c) as p: X, Y = 240, y / 4; x = lerp(120, X, k); Y_ = lerp(-20, Y, k) + 20 * np.sin(np.pi * k); p.glow(x, Y_, 50, (255, 200, 110), .8); p.dot(x, Y_, 5.4 + 1.2 * np.sin(q * 11), (255, 252, 230), 1); q > .55 and [p.stroke([(X - 17, Y - 34), (X - 17, Y + 34)], 0, (0, 0, 0), 0)]; q > .55 and FX.ring(p, X, Y, 70, (q - .55) / .5, 1., ((120, 40, 80), (255, 150, 80), (255, 220, 150), (255, 250, 230)))
def eyes5(c, u, q, T):   # CORVIN: Close your eyes, boy! And for the first time his voice breaks
    V = aim(4, 104, 5. + .3 * u, 116); c.save(); c.translate(960, 540); c.rotate(-4); c.scale(1.1, 1.1); c.translate(-960, -540); river(c, V, T, 9, 1.); k = ease((q - .7) / .4); act(c, V, 'corvin_bare', -2, 1, T, 0, DUSK, 0, nh=(26, 40 + 3 * k), fh=(-12, 46), ang=-74, lean=8, head=14, mood='call5' if says(11, T) else 'wet', look=(.6, -.6), wind=.9); c.restore()
def reach5(c, u, q, T):   # he still holds one hand out to where she was. Then he does what he is told
    V = aim(-2, 40, 4.3 + .3 * u, 142); river(c, V, T, 7, 1.); s = q > .55; act(c, V, 'tobinb', -4, 1, T, 0, DUSK, .2, hip=(0, 18), nf=(-16, 0), ff=(14, 0), nh=(lerp(30, 24, u), lerp(44, 34, u)), fh=(-6, 20), lean=10, head=-4, mood='plead' if not s else 'pain', look=(.8, .5), blink=1 if s else 0, wind=.4)
    with big(c) as p: k = ease((q - .55) / .35); p.fill(p.path([(-40, -40), (520, -40), (520, lerp(-40, 330, k)), (-40, lerp(-60, 300, k))]), (9, 5, 16), .9 * k)
def breaks5(c, u, q, T):   # the crack meets itself. For the first time the bell doesn't swing: it falls apart
    a = q - .62; c.clear(C4((9, 5, 16))); c.save(); c.scale(4, 4); rad(c, 240, 150, 300, ('6a3430', '2c1428', '0a0612'), [0, .5, 1.]); c.restore(); NM.KIND['#999'], NM.PLACE['#999'] = 'sun', {}; NM.NOW[0] = NM.art('#999', q + .03, 2.3, rows=['999'], cx=1370, cy=500, size=400, ang=-6)
    L = [(9, 76)] + CRACK_ + [(10, -14)]; X, Y, k = 160, 44, 2.05
    with big(c) as p:
        p.glow(160, 130, 200, (255, 180, 90), .6 * np.exp(-1.6 * q) + .8 * np.exp(-3 * max(0, a)) * (a > 0)); c.save(); p.part(p.path([(-140, 18), (660, 18), (660, 38), (-140, 38)]), 'wood', 4, 1.2); c.restore()
        if a < 0: bell9(p, X, Y, k, 11 * np.cos(q * 4.6) * np.exp(-.5 * q), 2, T, .8 * ease(q / .6))
        else:
            for side, (vx, rot) in ((-1, (-46, -34)), (1, (52, 44))):
                c.save(); dy = 20 * a + 260 * a * a; c.translate(float(vx * a), float(dy)); c.translate(X, Y + 90); c.rotate(float(rot * a)); c.translate(-X, -Y - 90); m = skia.Path(); m.addPoly([skia.Point(float(X + k * x), float(Y + k * y)) for x, y in L] + [skia.Point(float(X + k * 90 * side), float(Y - 30 * k)), skia.Point(float(X + k * 90 * side), float(Y + 110 * k))], True); c.clipPath(m, True); bell_only(p, X, Y, k, T); c.restore()
            [p.part(p.path([(x0 + vx * a + 6 * np.cos(z + r * a + j * 2.1), y0 + vy * a + 250 * a * a + 6 * np.sin(z + r * a + j * 2.1)) for j in range(3)], 0), ((46, 20, 18), (142, 84, 34), (214, 148, 60), (255, 224, 138)), .7, .5) for x0, y0, vx, vy, z, r in zip(*[np.random.default_rng(8).uniform(lo, hi, 18) for lo, hi in ((110, 210), (60, 180), (-150, 170), (-160, 20), (0, 6), (-9, 9))])]
        PL.bokeh(p, T, 0, (255, 200, 120), 24, .6)
    NM.put(c); OA.shake(4.5 * np.exp(-3.4 * q) + 6 * np.exp(-3 * max(0, a)) * (a > 0)); (q < .1 and OA.POST.update(white=.9 - 9 * q)); 0 < a < .1 and OA.POST.update(white=.95 - 9 * a); q > 2.2 and OA.POST.update(black=min(1, (q - 2.2) / .5)) if 'black' in OA.POST else None
    if q > 2.0: c.drawColor(C4((0, 0, 0), float(ease((q - 2.0) / .6))))
CRACK_ = part1.CRACK
def bell_only(p, x, y, k, T):   # the bell with all its cracks, without its beam
    c = p.c; c.save(); c.clipRect(skia.Rect.MakeLTRB(-60, 39, 540, 500)); bell9(p, x, y, k, 0, 2, T, .5); c.restore()
S5 = [('dash5', 1.35, dash5), ('bridge5', 1.15 + TK[0] + .35, bridge5), ('sit5', .35 + TK[1] + .15, sit5), ('hurt5', .8, hurt5), ('old1', .45 + TK[2] + .35, paint5(old1, 1)), ('old2', .45 + TK[3] + .9, paint5(old2, 2, lights2)), ('old3', .35 + TK[4] + .35, paint5(old3, 3)), ('every5', .3 + TK[5] + .35, every5), ('before5', .25 + TK[6] + .5, before5), ('told5', .12 + TK[7] + .35, told5), ('afraid5', .35 + TK[8] + .5, afraid5), ('gotup5', .2 + TK[9] + .8, gotup5), ('ducks5', 1.7, ducks5),
      ('lamps5', 2.15, lamps5), ('over5', 2.2, over5), ('swords5', 1.75, swords5), ('push5', HIT5 + .55, push5), ('taken5', .15 + TK[10] + 1.3, taken5), ('hammer5', 1.15, hammer5), ('lantern5', 1.35, lantern5), ('eyes5', .25 + TK[11] + .3, eyes5), ('reach5', 1.0, reach5), ('breaks5', 2.8, breaks5)]
part1.KEYW.update({'remember', 'enough', '999', 'back', 'four', 'every', 'sunset', 'told', 'afraid', 'up', 'not', 'close'})
import gore9
gore9.dress(S5, {'hurt5': [(-3., -4, 0, 1, .7)], 'old3': [(.9, 100, 96, 1, 1.2, 'ink'), (1.95, -44, 70, -1, 1.2), (2.9, 100, 80, 1, 1.2, 'ink'), (-3., -70, 0, 1, 1.)]}, {'old3': {'young': (1.95, 1.)}, 'push5': {'tobin': .2}})
R5 = Reel(S5, TK, lambda r: [(r.st('bridge5') + 1.15, 0), (r.st('sit5') + .35, 1), (r.st('old1') + .45, 2), (r.st('old2') + .45, 3), (r.st('old3') + .35, 4), (r.st('every5') + .3, 5), (r.st('before5') + .25, 6), (r.st('told5') + .12, 7), (r.st('afraid5') + .35, 8), (r.st('gotup5') + .2, 9), (r.st('taken5') + .15, 10), (r.st('eyes5') + .25, 11)])
if __name__ == '__main__':
    def mix(w): import mix5; mix5.mix(w, sys.modules['__main__'])
    R5.main(mix)
