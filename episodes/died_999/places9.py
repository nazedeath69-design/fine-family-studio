# Where he travels (director, 1 Jan: a nobody who goes to different places and meets his foes there; not always the arena). All are called like arena(c, V, T, n).      python3 places9.py out.jpg = the sheet
from part3 import *
import contextlib
mix3 = lambda a, b, e: tuple(int(round(x + (y - x) * e)) for x, y in zip(hx(a) if isinstance(a, str) else a, hx(b) if isinstance(b, str) else b))
pal = lambda *s: tuple(hx(z) for z in ' '.join(s).split())
rnd = lambda s, n=3: np.random.default_rng(int(s) + 90000).uniform(0, 1, n)
CL = pal('5c7c9c b8d4e4 f0f4f0 ffffff'); WD9 = pal('361a1c 80503a b07850 e0ac78')
@contextlib.contextmanager
def stage(c, V, n, sky, hz=400., stops=None):   # blurred behind a close-up, sharp in a fight
    with (soft(c, n) if n else contextlib.nullcontext()):
        c.save(); c.scale(4, 4); p = AN.Pen(c, -1, .5); y = V.at((0, 0), hz)[1]; grad(c, (-60, -60, 540, max(30, y + 6)), sky, stops); yield p, V.at, lambda z: V.s * PL.kz(z); c.restore()
def floor9(c, V, z, cols, al=1.): grad(c, (-60, V.at((0, 0), z)[1], 540, 330), cols, None, al)
def span(V, z, n=40): s = V.s * PL.kz(z); return np.linspace(V.cx - 300 / s, V.cx + 300 / s, n)
def ridge(p, V, z, f, col, edge=None, w=1.):
    X = span(V, z); E = [V.at((x, f(x)), z) for x in X]; p.fill(p.path([V.at((X[0], -60), z), *E, V.at((X[-1], -60), z)], 0), col); edge and p.stroke(E, w * V.s * PL.kz(z), edge, 1, 0)
def puffs9(p, V, T, L, col=(255, 252, 244), a=.92):
    for i, (x, y, w) in enumerate(L): X, Y = V.at((x + 2.4 * T, y), 420); s = V.s * .5; p.fill(p.path([(X + u * w * s, Y + b * w * .2 * s) for u, b in ((-1, .4), (-.62, -.4), (-.2, -.3), (.1, -1.), (.5, -.35), (.8, -.3), (1, .4))], 1), col, a)
def grid(V, z, step, pad=0): s = V.s * PL.kz(z); return range(int((V.cx - 290 / s) // step) - pad, int((V.cx + 290 / s) // step) + 1 + pad)
def house9(p, V, x, z, w, h, W, R, seed, lit=0., y0=-50):
    at = V.at; s = V.s * PL.kz(z); p.part(p.path([at((x + a, b), z) for a, b in ((-w, y0), (-w, h), (w, h), (w, y0))], 0), W, 4 * s, .8); p.part(p.path([at((x + a, b), z) for a, b in ((-w - 6, h - 2), (-w * .55, h + w * .85), (w * .55, h + w * .85), (w + 6, h - 2))], 0), R, 4 * s, .9); [p.stroke([at((x + a * (1 - .3 * j / 3.), h + w * .85 * j / 3.), z) for a in (-w, w)], .8 * s, R[0], .5, 0) for j in (1, 2)]
    for a in (-.45, .45): X, Y = at((x + a * w, h - 16), z); p.part(p.path([(X - 5 * s, Y - 7 * s), (X + 5 * s, Y - 7 * s), (X + 5 * s, Y + 7 * s), (X - 5 * s, Y + 7 * s)]), ((70, 40, 40), (255, 214, 130), (255, 236, 170), (255, 250, 210)) if lit else pal('4a3440 5c8cac 8cc0d8 d8f0f8'), 1 * s, .6); p.stroke([(X, Y - 7 * s), (X, Y + 7 * s)], .8 * s, (80, 50, 46))
RO = (pal('5a201c b04c38 d87850 f8b080'), pal('3c2048 7c4a80 a870a0 dcb0cc'), pal('1c4048 387c84 60aca8 b0e0d0')); WA = (pal('6a4a44 d8b898 f4dcb8 fff6dc'), pal('584a64 b8a8b8 e0d0d4 fff4f0'))
def rooftop(p, V, T, at, kz, red=0):   # the flat roof they stand on
    R = pal(('4a1420 8c2e26 b8432f e87650' if red else '4c2420 a85c44 cc8058 f4b884')); y1 = at((0, 0), 74)[1]; X = span(V, 74); p.fill(p.path([(-60, y1), (540, y1), (540, 340), (-60, 340)]), R[2]); floor9(p.c, V, 74, (('b8432f', '5c1c26') if red else ('cc8058', 'a05440')), .8)   # the roof he stands on
    for j, z in enumerate((74, 44, 16, -12, -40)):
        s = kz(z); p.stroke([at((X[0], 0), z), at((X[-1], 0), z)], 1.1 * s, R[0], .55, 0)
        for i in grid(V, z, 22): x = i * 22 + 11 * (j % 2); p.stroke([at((x, 0), z), at((x + 1, 0), z - 27)], .8 * s, R[0], .4, 0); rnd(i * 11 + j, 1)[0] > .8 and p.fill(p.path([at((x + 1, 0), z - 1), at((x + 21, 0), z - 1), at((x + 21, 0), z - 26), at((x + 1, 0), z - 26)]), R[3], .35)
    p.part(p.path([at((X[0], -1), 74), at((X[-1], -1), 74), at((X[-1], 5), 74), at((X[0], 5), 74)]), R, 1.4 * kz(74), .7)
    for i in grid(V, 84, 230): x = i * 230 - 84; s = kz(84); p.part(p.path([at((x + a, b), 84) for a, b in ((-13, 0), (-13, 46), (13, 46), (13, 0))], 0), pal('3a1622 642c34 84403c c0705a' if red else '4a2a30 905048 b87058 e8a880'), 3 * s, .9); p.part(p.path([at((x + a, b), 84) for a, b in ((-16, 46), (-16, 52), (16, 52), (16, 46))], 0), pal('3a1622 642c34 84403c c0705a' if red else '4a2a30 905048 b87058 e8a880'), 1.4 * s, .7); [p.dot(*at((x + 9 * np.sin(T + m) + 5 * m, 60 + 16 * m + 6 * (T % 1)), 84), (5 + 2.4 * m) * s, (250, 244, 236), .5 - .1 * m) for m in range(0 if red else 4)]
def rooftop9(c, V, T, n=0., *_, **k):   # the same roof in front of the painted town
    with soft(c, n * .6) if n else contextlib.nullcontext(): c.save(); c.scale(4, 4); rooftop(AN.Pen(c, -1, .5), V, T, V.at, lambda z: V.s * PL.kz(z), 1); c.restore()
@look9.painted('roofs', more=rooftop9)
def roofs(c, V, T, n=0., *_, **k):   # a long flat roof above the town. Washing, chimneys, and a lot of air
    with stage(c, V, n, ('58b4e4', 'a8e0f0', 'fff0cc')) as (p, at, kz):
        p.glow(*at((170, 250), 420), 130, (255, 246, 190), .8); puffs9(p, V, T, ((-220, 230, 60), (-20, 260, 74), (210, 196, 50))); ridge(p, V, 410, lambda x: 20 + 16 * np.sin(x / 70.) + 7 * np.sin(x / 23.), hx('a8ccc0')); X, Y = at((-150, 10), 392); belltower(c, X, Y, 1.25 * kz(392))
        for z, sp, lo in ((360, 62, -34), (290, 76, -46), (215, 96, -62)):
            for i in grid(V, z, sp, 1): a, b, g = rnd(i * 7 + z); hz_ = (430 - z) / 430.; tint = lambda C: tuple(mix3(q, (176, 214, 226), .55 * (1 - hz_)) for q in C); house9(p, V, i * sp + 14 * a, z, 24 + 9 * b, lo + 50 + 26 * g, tint(WA[i % 2]), tint(RO[(i * 2 + z) % 3]), i, 0, -160)
        for i in grid(V, 120, 190):   # washing lines
            x = i * 190 + 40; A_, B_ = at((x, 66), 120), at((x + 120, 72), 120); s = kz(120); Q = [(lerp(A_[0], B_[0], t), lerp(A_[1], B_[1], t) + 26 * s * t * (1 - t)) for t in np.linspace(0, 1, 9)]; [p.part(p.path([at((a, -8), 120), at((a + 4, -8), 120), at((a + 4, b), 120), at((a, b), 120)]), WD9, 1 * s, .5) for a, b in ((x - 2, 68), (x + 119, 74))]; p.stroke(Q, .9 * s, (70, 50, 56))
            for j in (1, 3, 5, 6): X, Y = Q[j]; w = 3 * np.sin(T * 2.6 + j + i) * s; p.part(p.path([(X - 7 * s, Y), (X + 7 * s, Y), (X + 8 * s + w, Y + 20 * s), (X - 6 * s + w, Y + 19 * s)], 0), ('red', 'cream', 'teal', 'must')[(j + i) % 4], 1.2 * s, .5)
        rooftop(p, V, T, at, kz)
SN = pal('5870a0 a4bcdc dcecf8 ffffff'); PI = pal('12303c 24585c 3c8078 88c0a8')
def pine(p, V, x, z, h, C=PI, snow=1):
    at = V.at; s = V.s * PL.kz(z); p.part(p.path([at((x - 2, -4), z), at((x + 2, -4), z), at((x + 2, h * .3), z), at((x - 2, h * .3), z)]), WD9, 1 * s, .5)
    for j in range(3): b = h * (.16 + .24 * j); w = h * (.30 - .07 * j); t = b + h * .42; p.part(p.path([at((x - w, b), z), at((x - w * .4, b - 2), z), at((x + w * .4, b + 1), z), at((x + w, b), z), at((x, t), z)], 0), C, 2.4 * s, .7); snow and p.fill(p.path([at((x - w * .5, b + h * .21), z), at((x, t), z), at((x + w * .5, b + h * .21), z), at((x + w * .1, b + h * .17), z), at((x - w * .2, b + h * .24), z)], 0), SN[2], .9)
@look9.painted('snow')
def snow(c, V, T, n=0., *_, **k):   # the pass. There is one road over the mountains, and he stands on it
    with stage(c, V, n, ('4c84c4', 'a0cce8', 'f4ecec')) as (p, at, kz):
        p.glow(*at((-130, 240), 420), 120, (255, 240, 220), .7); puffs9(p, V, T, ((-190, 230, 70), (60, 250, 60), (250, 210, 66)))
        for z, h, sp, C in ((420, 210, 150, ('88a8cc', 'b4cce4', 'f4fafe')), (385, 150, 118, ('6484b0', '90b0d4', 'ffffff'))):
            for i in grid(V, z, sp, 1):
                a, b, g = rnd(i * 5 + z); x = i * sp + 40 * a; H = h * (.72 + .4 * b); w = sp * .95; P_ = [(x - w, -20), (x - w * .36, H * .58), (x - w * .2, H * .62), (x, H), (x + w * .22, H * .66), (x + w * .5, H * .44), (x + w, -20)]; p.fill(p.path([at(q, z) for q in P_], 0), hx(C[1])); p.fill(p.path([at(q, z) for q in [(x, H), *P_[4:], (x + w * .1, H * .3), (x + w * .05, H * .6)]], 0), hx(C[0])); p.fill(p.path([at(q, z) for q in ((x, H), (x + w * .22, H * .66), (x + w * .12, H * .6), (x + w * .04, H * .7), (x - w * .06, H * .56), (x - w * .14, H * .68), (x - w * .22, H * .6))], 0), hx(C[2]))
        ridge(p, V, 340, lambda x: 12 + 10 * np.sin(x / 60.) + 4 * np.sin(x / 17.), hx('c4d8ec'), SN[3], 2.)
        for z, sp in ((320, 30), (250, 46)): [pine(p, V, i * sp + 16 * rnd(i + z)[0], z, 46 + 26 * rnd(i + z)[1]) for i in grid(V, z, sp) if rnd(i * 3 + z)[2] > .35]
        floor9(c, V, 230, ('e4f0fa', 'ccdcf0', 'a8c0e0')); X = span(V, 120)
        for i in grid(V, 170, 120): a, b, g = rnd(i * 13); s = kz(170); x = i * 120 + 60 * a; p.part(p.path([at((x + u * (14 + 9 * b), v * (15 + 9 * g)), 170) for u, v in ((-1, -.1), (-.8, .6), (-.1, 1), (.7, .7), (1, -.1))], 1), pal('38405c 6c7894 949cb4 d4dcec'), 4 * s, .9); p.fill(p.path([at((x + u * (14 + 9 * b), v * (15 + 9 * g)), 170) for u, v in ((-.86, .5), (-.1, 1.06), (.74, .68), (.3, .62), (-.1, .78), (-.5, .5))], 1), SN[3])
        for i, z in enumerate((140, 96, 52, 8, -30)): [p.stroke([at((x + 6 * i, 0), z), at((x + 26 + 6 * i, 1.5), z), at((x + 54 + 6 * i, 0), z)], 1.3 * kz(z), hx('8ca8d0'), .45) for j in grid(V, z, 110) for x in (j * 110 + 50 * rnd(j + z)[0],)]
        for i in range(60): a, b, g = rnd(i + 400); p.dot((a * 520 + 22 * np.sin(T * .9 + i) - 14 * T * (1 + g)) % 520 - 20, (b * 300 + 34 * T * (.6 + g)) % 300 - 15, .7 + 1.3 * g, (255, 255, 255), .85)
@look9.painted('lava')
def lava(c, V, T, n=0., *_, **k):   # under the mountain. It is warm here
    RK = pal('0e0816 241428 3a2038 6c3848')
    with stage(c, V, n, ('1a0c20', '4c1828', 'a83420')) as (p, at, kz):
        p.glow(*at((40, 30), 400), 230, (255, 110, 40), .55)
        for z, C, hh in ((400, hx('5c1c2c'), 120), (330, hx('3c1424'), 96)):
            for i in grid(V, z, 70, 1): a, b, g = rnd(i * 3 + z); x = i * 70 + 30 * a; w = 20 + 18 * b; p.fill(p.path([at((x - w, -20), z), at((x - w * .5, hh * (.3 + .5 * g)), z), at((x - w * .1, hh * (.5 + .5 * g)), z), at((x + w * .5, hh * (.3 + .4 * g)), z), at((x + w, -20), z)], 0), C); p.fill(p.path([at((x - w, 330), z), at((x - w * .3, 250 - 60 * b), z), at((x, 220 - 80 * g), z), at((x + w * .4, 250 - 50 * a), z), at((x + w, 330), z)], 0), C)
        for x in (-118, 150):   # two falls of fire
            s = kz(360); X0 = at((x, 0), 360)[0]; y0, y1 = at((0, 190), 360)[1], at((0, 0), 360)[1]; [p.fill(p.path([(X0 - w * s + 2 * np.sin(T * 3 + j), y0 if y0 < -20 else -40), (X0 + w * s, -40), (X0 + w * s * 1.15 + 2 * np.sin(T * 4 + j), y1 + 4), (X0 - w * s * 1.15, y1 + 4)], 0), C) for j, (w, C) in enumerate(((15, (214, 62, 30)), (10, (255, 138, 44)), (4.5, (255, 222, 120))))]; p.glow(X0, y1, 70, (255, 150, 60), .7)
        y0, y1 = at((0, 0), 372)[1], at((0, 0), 130)[1]; grad(c, (-60, y0, 540, y1), ('ffd070', 'ff8c34', 'd8401c'), [0, .35, 1.])
        for i in range(34): a, b, g = rnd(i + 50); z = 136 + 230 * a; x = V.cx + (b - .5) * 620 / kz(z) + 10 * np.sin(T * .5 + i); s = kz(z); X, Y = at((x, 0), z); r = (12 + 22 * g) * s; p.fill(p.path([(X + r * np.cos(w), Y + .22 * r * np.sin(w)) for w in np.linspace(0, 6.28, 10)[:-1]], 0), (92, 26, 30), .85); p.stroke([(X - r, Y), (X - .3 * r, Y - .2 * r), (X + r * .8, Y - .05 * r)], 1 * s, (255, 220, 130), .7)
        XS = span(V, 128); E = [at((x, 2 * np.sin(x / 9.) + 2 * np.sin(x / 23.)), 128) for x in XS]; p.fill(p.path([(-60, 340), *E, (540, 340)], 0), RK[2]); p.stroke(E, 3. * V.s, (255, 150, 70), .9, 0); floor9(c, V, 118, ('4c2840', '2c1630'), .85)
        for i, z in enumerate((104, 70, 36, 0, -34)):
            for j in grid(V, z, 84): a, b, g = rnd(j * 9 + z); x = j * 84 + 50 * a; s = kz(z); L = [at((x, 0), z), at((x + 14, 0), z - 7), at((x + 24 + 16 * b, 0), z + 4), at((x + 52, 0), z - 6)]; p.stroke(L, 2.6 * s, RK[0], .8, 0); g > .5 and p.stroke(L, 1.1 * s, (255, 140, 60), .55 + .35 * np.sin(T * 2 + j), 0)
        for i in range(46): a, b, g = rnd(i + 900); t = (T * (.16 + .16 * g) + a) % 1; p.dot(b * 500 - 10 + 16 * np.sin(T + i), 290 - 320 * t, .7 + 1.3 * g, (255, 190, 90), .9 * (1 - t))
HE = pal('1a4430 347c48 5cac5c b4e090')
@look9.painted('garden')
def garden(c, V, T, n=0., *_, **k):   # the garden of Sir Garrick. He has a statue of himself. He has four
    MA = pal('7c70a0 d8cce0 f6eef4 ffffff')
    with stage(c, V, n, ('7cc4f0', 'c8e8f8', 'fff0f0')) as (p, at, kz):
        p.glow(*at((200, 240), 420), 130, (255, 240, 220), .7); puffs9(p, V, T, ((-230, 220, 60), (-60, 262, 56), (230, 250, 60)), (255, 246, 250)); s = kz(385); ridge(p, V, 410, lambda x: 20 + 9 * np.sin(x / 50.), hx('a8d4b8'))
        H = lambda a, b: at((a, b), 385)   # the palace
        for x, w, h, r in ((-96, 30, 92, 46), (96, 30, 92, 46), (0, 82, 76, 0), (0, 22, 128, 58), (-52, 11, 104, 34), (52, 11, 104, 34)):
            p.part(p.path([H(x - w, 0), H(x - w, h), H(x + w, h), H(x + w, 0)]), MA, 6 * s, .8); r and p.part(p.path([H(x - w - 5, h), H(x - w * .5, h + r * .5), H(x, h + r), H(x + w * .5, h + r * .5), H(x + w + 5, h)], 0), 'blush', 4 * s, .9); [p.fill(p.path([H(x + a - 4, b), H(x + a - 4, b + 13), H(x + a, b + 18), H(x + a + 4, b + 13), H(x + a + 4, b)], 0), (150, 176, 220)) for a in np.arange(-w + 11, w - 6, 20) for b in (16, 46)]; r and (p.stroke([H(x, h + r), H(x, h + r + 15)], 1.2 * s, M['gold'][1]), p.fill(p.path([H(x, h + r + 15), H(x + 15 + 2 * np.sin(T * 4 + x), h + r + 11), H(x, h + r + 6)], 0), M['gold'][2]))
        floor9(c, V, 372, ('a8dc8c', '88c878')); [p.part(p.path([at((x + a, b), 300) for a, b in ((-30, -2), (-30, 24), (-24, 29), (24, 29), (30, 24), (30, -2))], 1), HE, 5 * kz(300), .8) for i in grid(V, 300, 84) for x in (i * 84 + 42,) if abs(x) > 50]
        for i in grid(V, 230, 128):   # him, in marble, on a pillar. And cones of green between him and him
            x = i * 128 + 64; z = 230; s = kz(z); G = lambda a, b: at((x + a, b), z); p.part(p.path([G(-13, 0), G(-13, 26), G(13, 26), G(13, 0)]), MA, 3 * s, .8); p.part(p.path([G(-16, 26), G(-16, 31), G(16, 31), G(16, 26)]), MA, 1.4 * s, .6); p.part(p.path([G(-7, 31), G(-9, 56), G(-5, 62), G(5, 62), G(9, 55), G(7, 31)], 1), MA, 3 * s, .8); p.part(p.path([G(-5, 62), G(-10, 74), G(-12, 84), G(0, 86), G(6, 78), G(5, 64)], 1), MA, 2.4 * s, .8); p.part(p.tube([G(7, 57), G(18, 68), G(22, 84)], (3 * s, 2.4 * s, 2 * s)), MA, 1.4 * s, .6)
            x += 64; p.part(p.path([G(-16, 0), G(-13, 16), G(0, 66), G(13, 16), G(16, 0)], 1), HE, 5 * s, .9); p.part(p.path([G(-9, -3), G(-9, 5), G(9, 5), G(9, -3)]), 'must', 1.2 * s, .6)
        XS = span(V, 128); p.fill(p.path([at((XS[0], -4), 128), *[at((x, 15 + 1.6 * abs(np.sin(x / 7.))), 128) for x in np.linspace(XS[0], XS[-1], 90)], at((XS[-1], -4), 128)], 0), HE[1]); [rose(p, v2(*at((i * 15 + 6 * rnd(i)[0], 6 + 6 * rnd(i)[1]), 128)), 4.4 * kz(128)) for i in grid(V, 128, 15)]
        floor9(c, V, 122, ('f2e6e0', 'd8c4cc')); TL = hx('b8a0b8')
        for z in (122, 84, 46, 8, -30): p.stroke([at((XS[0] - 60, 0), z), at((XS[-1] + 60, 0), z)], 1.1 * kz(z), TL, .6, 0)
        for j in grid(V, 122, 40, 3): p.stroke([at((j * 40, 0), 122), at((j * 40, 0), -60)], 1.1 * V.s, TL, .5, 0)
        for i in range(30): a, b, g = rnd(i + 300); X, Y = (a * 540 + 46 * T * (.6 + g)) % 540 - 30, (b * 300 + 26 * T * (.5 + g) + 9 * np.sin(2 * T + i)) % 300 - 15; r = 2. + 1.6 * g; w = T * 2 + i; p.fill(p.path([(X + r * np.cos(w), Y + r * np.sin(w)), (X + .6 * r * np.cos(w + 1.6), Y + .6 * r * np.sin(w + 1.6)), (X - r * np.cos(w), Y - r * np.sin(w)), (X + .6 * r * np.cos(w - 1.6), Y + .6 * r * np.sin(w - 1.6))], 1), (240, 140, 170), .9)
@look9.painted('woods')
def woods(c, V, T, n=0., *_, **k):   # the old wood. Green light, and leaves that fall when somebody hits a tree
    with stage(c, V, n, ('e8f8c0', 'a4dca0', '6cb890')) as (p, at, kz):
        p.glow(*at((60, 150), 400), 190, (255, 255, 210), .9)
        for z, sp, C in ((390, 34, '8cc8a0'), (310, 52, '5ca088'), (230, 84, '38786c')):
            C = hx(C); s = kz(z)
            for i in grid(V, z, sp, 1): a, b, g = rnd(i * 17 + z); x = i * sp + .6 * sp * a; w = (5 + 4 * b); p.fill(p.path([at((x - w * 1.5, -6), z), at((x - w, 30), z), at((x - w * .8 + 5 * g, 400), z), at((x + w * .8 + 5 * g, 400), z), at((x + w, 30), z), at((x + w * 1.6, -6), z)], 1), C); g > .5 and p.stroke([at((x, 90 + 50 * b), z), at((x + 20 * (1 if a > .5 else -1), 130 + 50 * b), z)], 4 * s, C)
            [p.fill(p.path([at((i * 40 + (26 + 6 * r_) * np.cos(w), 232 + 20 * np.sin(w) - (400 - z) * .12), z) for r_, w in zip(rnd(i, 9), np.linspace(0, 6.28, 10)[:-1])], 1), C) for i in grid(V, z, 40, 1)]
        for i in range(5): X = 60 + 90 * i - 20 * np.sin(T * .2); c.save(); p.fill(p.path([(X + 60, -40), (X + 84 + 8 * i, -40), (X - 20 + 8 * i, 300), (X - 70, 300)], 0), (255, 255, 210), .13 + .04 * np.sin(T + i)); c.restore()
        G = pal('1c4c3c 3c8450 64b060 c0e48c'); E = [at((x, 5 + 3 * np.sin(x / 15.) + 2 * np.sin(x / 6.)), 190) for x in span(V, 190)]; p.fill(p.path([(-60, 340), *E, (540, 340)], 0), G[1]); floor9(c, V, 150, ('64b060', '4c9858', '347450'))
        for i in grid(V, 150, 46): a, b, g = rnd(i * 23); x = i * 46 + 20 * a; s = kz(150); [p.stroke([at((x, 0), 150), at((x + 9 * j, 15 + 8 * b - 2 * j * j), 150), at((x + 15 * j, 9 + 8 * b - 3 * j * j), 150)], 1.8 * s, G[2 if j % 2 else 1]) for j in (-2, -1, 0, 1, 2)]; g > .66 and (p.part(p.path([at((x + 22 + u, v), 150) for u, v in ((-2, 0), (-2, 9), (2, 9), (2, 0))]), 'cream', .8 * s, .5), p.part(p.path([at((x + 22 + u, v), 150) for u, v in ((-9, 8), (-5, 15), (5, 15), (9, 8))], 1), 'red', 1.4 * s, .6))
        for i, z in enumerate((120, 84, 48, 12, -24)): [p.stroke([at((x, 0), z), at((x + 2 * u + np.sin(T * 2 + x), 6 + 4 * u), z)], 1. * kz(z), G[3], .6) for j in grid(V, z, 38) for u in (0, 1) for x in (j * 38 + 30 * rnd(j + z)[0],)]
        for i in range(24): a, b, g = rnd(i + 620); X, Y = (a * 520 + 20 * np.sin(T * 1.2 + i)) % 520 - 20, (b * 300 + 22 * T * (.6 + g)) % 300 - 15; w = T * 1.6 + i; r = 2.4 + g; p.fill(p.path([(X + r * np.cos(w), Y + r * np.sin(w)), (X + .5 * r * np.cos(w + 1.6), Y + .5 * r * np.sin(w + 1.6)), (X - r * np.cos(w), Y - r * np.sin(w)), (X + .5 * r * np.cos(w - 1.6), Y + .5 * r * np.sin(w - 1.6))], 1), ((214, 232, 110), (250, 200, 90))[i % 2], .95)
@look9.painted('hillday', 'hill', e0=1.)
def hill(c, V, T, n=0., *_, e=1., sun=1., people=0, **k):   # the hill above the town, high grass, and the whole sky. e: 0 afternoon .. 1 the sun goes down; sun 1..0 how much of it is left
    C = lambda a, b: '%02x%02x%02x' % mix3(a, b, e); sk = lambda a, b, d: '%02x%02x%02x' % mix3(C(a, b), d, 1 - sun)
    with stage(c, V, n, (sk('5cb4e4', '3c1c5c', '120a28'), sk('a8dcf0', 'b83c5c', '3c1848'), sk('fff0c8', 'ffa048', 'a83c44')), 400., [0, .55, 1.]) as (p, at, kz):
        x0, y0 = at((40, lerp(190, lerp(-24, 62, sun), e)), 420); p.glow(x0, y0, 220, mix3((255, 246, 200), (255, 130, 60), e), .85 * (.5 + .5 * sun)); p.dot(x0, y0, 52 * V.s ** .5, mix3((255, 250, 214), (255, 226, 140), e))
        puffs9(p, V, T, ((-230, 200, 80), (-60, 238, 70), (170, 214, 90), (300, 170, 60)), mix3((255, 252, 244), (226, 84, 92), e), .85); ridge(p, V, 412, lambda x: 20 + 14 * np.sin(x / 64.) + 6 * np.sin(x / 21.), mix3((150, 196, 190), (108, 44, 92), e)); ridge(p, V, 396, lambda x: 7 + 8 * np.sin(x / 47. + 1), mix3((124, 176, 150), (76, 30, 78), e))
        for i in range(-9, 10): a, b, g = rnd(i + 70); x = i * 11 - 130 + 4 * a; h = 9 + 9 * b; z = 392; W = mix3((232, 206, 180), (58, 24, 66), e); p.fill(p.path([at((x - 5, 0), z), at((x - 5, h), z), at((x, h + 7), z), at((x + 5, h), z), at((x + 5, 0), z)], 0), W); e > .4 and g > .4 and p.dot(*at((x, h * .5), z), 1.2 * kz(z) ** .5, (255, 210, 110), sun ** .5)
        X, Y = at((-112, 4), 391); belltower(c, X, Y, .42 * kz(391)) if e < .4 else p.fill(p.path([at((-112 + a, b), 391) for a, b in ((-5, 0), (-5, 34), (-8, 35), (0, 48), (8, 35), (5, 34), (5, 0))], 0), (58, 24, 66))
        G = [tuple(mix3(mix3(u, v, e), (30, 14, 44), .45 * (1 - sun))) for u, v in zip(pal('3c7044 78b04c b4d468 f0f4a0'), pal('3c1c40 84384c c86c48 ffc474'))]; f = lambda x: 3 * np.sin(x / 40.); E = [at((x, 10 + f(x)), 250) for x in span(V, 250)]; p.fill(p.path([(-60, 340), *E, (540, 340)], 0), G[1]); floor9(c, V, 240, tuple('%02x%02x%02x' % q for q in (G[2], G[1], mix3(G[1], G[0], .6))))
        for z, sp, h in ((240, 9, 15), (190, 11, 14), (142, 13, 12)):   # the grass, in waves
            s = kz(z)
            for i in grid(V, z, sp): a, b, g = rnd(i + 31 * z); x = i * sp + 8 * a; w = (4 + 5 * np.sin(T * 1.7 - x / 46. + z)) ; p.stroke([at((x, -2), z), at((x + w * .4, h * .6), z), at((x + w, h * (.9 + .5 * b)), z)], 1.5 * s, G[2] if g > .4 else G[3] if g > .16 else G[0], .9)
        for i, z in enumerate((100, 62, 24, -14)): [p.stroke([at((x, 0), z), at((x + 3 * np.sin(T * 1.7 - x / 46.), 5 + 3 * u), z)], 1.1 * kz(z), G[3] if u else G[0], .55) for j in grid(V, z, 26) for u in (0, 1) for x in (j * 26 + 20 * rnd(j + z + 5 * u)[0],)]
        for i in range(26): a, b, g = rnd(i + 820); p.dot((a * 540 + 30 * T * (.5 + g)) % 540 - 30, b * 280 - 10 + 10 * np.sin(T + i), .8 + 1.1 * g, (255, 236, 180), .8)
# ---- the map. He walks where the red line goes
MP = {64: (92, 190), 50: (140, 142), 32: (196, 178), 16: (258, 92), 8: (330, 168), 1: (398, 108)}
def map9(a, b):
    def f(c, u, q, T):
        k = ease((q - .05) / .62); PA = pal('5a3424 d0ac78 ecd0a0 fff0cc'); c.clear(C4((70, 40, 36)))
        with big(c) as p:
            c.save(); zc = 1.36; A_, B_ = v2(*MP[a]), v2(*MP[b]); n = v2(-(B_ - A_)[1], (B_ - A_)[0]); way = lambda t: A_ + (B_ - A_) * t + n * .16 * np.sin(np.pi * t); W = way(k); c.translate(240, 135); c.scale(zc, zc); c.translate(-float(lerp(W[0], 240, .35)), -float(lerp(W[1], 138, .35)))
            r = np.random.default_rng(5); q_ = p.path([(x + r.uniform(-3, 3), y + r.uniform(-3, 3)) for x, y in [(x, 20) for x in range(30, 451, 30)] + [(456, y) for y in range(40, 250, 30)] + [(x, 254) for x in range(450, 29, -30)] + [(24, y) for y in range(240, 30, -30)]], 0); p.part(q_, PA, 8, 1.6); IN = (112, 66, 48)
            [p.stroke([(x + 9 * np.cos(z), y + 3 * np.sin(z)) for z in np.linspace(3.3, 6.1, 6)], .8, IN, .4) for x, y in r.uniform((40, 40), (440, 240), (16, 2))]; p.stroke([(30, 226), (110, 216), (170, 232), (250, 210), (330, 226), (450, 206)], 5, (140, 180, 190), .7); p.stroke([(30, 226), (110, 216), (170, 232), (250, 210), (330, 226), (450, 206)], .8, IN, .6)
            for x, y, h in ((236, 78, 20), (262, 74, 30), (286, 80, 22)): p.part(p.path([(x - h * .7, y), (x, y - h), (x + h * .7, y)], 0), pal('5a3424 b09c98 dcd0c4 fffaf0'), 3, .9)
            [p.part(p.path([(x - 7, y), (x - 7, y - 9), (x, y - 15), (x + 7, y - 9), (x + 7, y)], 0), ('red', 'must', 'teal')[i % 3], 1.6, .8) for i, (x, y) in enumerate(((78, 182), (96, 176), (126, 134), (144, 128), (160, 136), (184, 168), (204, 164)))]; p.part(p.path([(308, 160), (322, 132), (338, 132), (354, 160)], 0), pal('2a1420 5c2c38 8c4440 d87850'), 3, .9); p.part(p.path([(324, 132), (330, 122), (336, 132)], 1), 'ember', .8, .4); [p.part(p.path([(x - 6, 100), (x - 6, 100 - h), (x, 88 - h), (x + 6, 100 - h), (x + 6, 100)], 0), 'blush', 1.6, .8) for x, h in ((386, 10), (398, 18), (410, 10))]
            O = [64, 50, 32, 16, 8, 1]; i0 = O.index(a)
            for s, e in zip(O[:i0], O[1:i0 + 1]): U, D = v2(*MP[s]), v2(*MP[e]); m = v2(-(D - U)[1], (D - U)[0]); [p.stroke([U + (D - U) * t + m * .16 * np.sin(np.pi * t), U + (D - U) * (t + .05) + m * .16 * np.sin(np.pi * (t + .05))], 2.2, (176, 40, 44), .8) for t in np.arange(0, .96, .1)]
            [p.stroke([way(t), way(min(k, t + .05))], 2.6, (200, 44, 44)) for t in np.arange(0, k, .1)]
            x, y = W; h = 7 * abs(np.sin(k * 13)) * (k < 1); c.save(); c.translate(float(x), float(y) - h - 8); c.scale(1.05, 1.05); p.part(p.path([(-6, 9), (-7, 1), (0, -2), (7, 1), (6, 9)], 1), 'pad', 1.4, .7); p.dot(0, -5, 5.4, M['skin'][0]); p.dot(0, -5, 4.7, M['skin'][2]); [p.dot(d_, -3.6, .9, (40, 24, 30)) for d_ in (-2, 2)]; p.part(p.path([(-8, -6), (-6, -12), (0, -15), (6, -12), (8, -6)], 1), 'tin', 1.6, .8); p.stroke([(-9, -5.4), (9, -5.4)], 1.5, M['tin'][1]); c.restore()
            k >= 1 and FX.ring(p, x, y, 34, (q - .68) / .3, .4, ((176, 40, 44),) * 4); c.restore()
    f.__name__ = f'map{b}'; return f
if __name__ == '__main__':
    o = Image.new('RGB', (1920, 1080 * 5 // 3))
    for i, (f, w, k) in enumerate(((roofs, 'mag1', {}), (snow, 'tower', {}), (lava, 'ember8', {}), (garden, 'garrick', {}), (woods, 'corvin', {}), (hill, 'corvin', dict(e=0.)), (hill, 'corvin', dict(e=1.)), (hill, 'corvin', dict(e=1., sun=.15)), (map9(64, 50), None, 0), (map9(16, 8), None, 0))):
        import enemies
        s = AN.surface(); c = s.getCanvas(); V = View(0, 40 if w == 'tower' else 14, .8 if w == 'tower' else 1.5)
        if w: f(c, V, 2., 0., **k); act(c, V, w, -50, 1, 2., 0); act(c, V, 'tobin', 50, -1, 2., 0, **TRY)
        else: f(c, .5, .5, 2.)
        o.paste(Image.fromarray(np.asarray(s.toarray())[..., 2::-1].copy()).resize((640, 360), Image.LANCZOS), (640 * (i % 3), 360 * (i // 3)))
    o.save(sys.argv[1])
