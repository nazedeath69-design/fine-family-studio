# Between sections 3 and 4, "The ladder" (director, 1 Jan: more enemies, each stronger than the last, until he is the strongest). Deaths 601 to 940.
# He is a nobody who walks from place to place (places9.py), and every foe is stronger than the last: market, roofs, snow, fire, a palace garden. Everything lies on the beat of its own music, 136 a minute.    commands: reel9.py
from reel9 import *
from enemies import *
from places9 import roofs, snow, lava, garden, woods, hill, map9, SN
import part2 as PT2
TK = Talk('3b'); says = TK.says; B = .4412
INK9.setdefault('ember', (255, 190, 130)); INK9.setdefault('garrick', (255, 206, 220)); AN.MOOD.setdefault('still_s', (.72, -.1, .35, 'smile'))
AN.MOOD.update(soot9=(1.3, -1., 1.3, 'line'), ask8=(1.0, .2, .8, 'small'), vex=(1.3, .9, 1., 'shout'), vex_=(1.3, .5, 1.2, 'wave', 'sweat'), dry=(.6, .0, .2, 'small'), dry_=(.6, .0, .2, 'smirk'))
def mv9(K, b, d, who):   # K = [(beat, pose with X, snap?)]: between them he walks as far as he moves
    p = seq(K, b); X = p.pop('X'); v = (seq(K, b + .06)['X'] - seq(K, b - .06)['X']) / (.12 * B); w = float(np.clip((abs(v) - 40) / 60, 0, 1)) * (1 - p.pop('air', 0)); h = p.pop('h', 0.); r = p.pop('roll', 0.)
    if w > 0: g = P2.walk(X * d / (50 * H9(who)), 'corvin' if who in ('tower', 'ram') else 'tobin'); [p.__setitem__(n, tuple(np.array(p.get(n, (0, 0)), float) * (1 - w) + np.array(g[n], float) * w)) for n in ('nf', 'ff')]
    p['wind'] = float(np.clip(abs(v) / 260, .1, 1)) + .4 * (h > 3); return X, (up9(p, h) if h > .5 else p), v, h, r
def who9(c, V, T, who, K, b, d, z=0., tone=AN.DAY, **q):
    x, p, v, h, r = mv9(K, b, d, who); act(c, V, who, x, d, T, z, tone, .52 * max(.3, 1 - h / 150), **{**p, **({'roll': r} if abs(r) > .5 else {}), **q}); return x, h
fx9 = lambda K, d, who: (lambda q: {k: v for k, v in mv9(K, q / B, d, who)[1].items()})
S0 = dict(TRY, h=0.); STAND9 = dict(hip=(0, 43), lean=4, nh=(18, 54), fh=(-10, 46), nf=(-12, 0), ff=(12, 0)); BACK9 = dict(hip=(0, 34), lean=-20, nh=(24, 60), fh=(-22, 60), nf=(8, 10), ff=(18, 16), air=1)
# ---- the board: sixty-four names. His hangs at the bottom, and the nail is loose
NAMES = {50: 'THE RAM', 32: 'THE MAGPIES', 16: 'THE TOWER', 8: 'DAME EMBER', 1: 'SIR GARRICK', 64: 'TOBIN'}
def plate9(p, c, X, Y, k, n, me=0, rot=0.):
    WD = ((50, 26, 26), (128, 82, 56), (182, 126, 84), (236, 190, 134)) if not me else ((70, 42, 30), (196, 140, 66), (244, 200, 110), (255, 240, 190)); c.save(); c.translate(float(X), float(Y)); c.rotate(float(rot)); p.part(p.path([(-62 * k, -9 * k), (62 * k, -9 * k), (64 * k, 9 * k), (-63 * k, 9 * k)], 0), WD, 1.6 * k, .8); [p.dot(a * k, 0, 1.3 * k, WD[0]) for a in (-57, 57)]; c.scale(.25, .25); PL.text(c, str(n), 'Bangers-Regular.ttf', 52 * k, -176 * k, 18 * k, WD[0], mid=True); PL.text(c, NAMES.get(n, '~ ~ ~ ~ ~'), 'Bangers-Regular.ttf', 44 * k, 40 * k, 16 * k, WD[0], mid=True); c.restore()
BH = 21.
def board9(c, T, cy, at, me_y=None, s=1., rot=0., sh=0.):   # cy = which row is in the middle, at = the row he hangs on
    c.save(); c.scale(4, 4); grad(c, (-60, -60, 540, 330), ('8ccbe6', 'ffe8c0')); p = AN.Pen(c, -1, .5); p.glow(420, 20, 160, (255, 240, 180), .8); c.translate(240, 135); c.scale(s, s); YT = (-1.9 - cy) * BH; YB = (65.6 - cy) * BH; WD = ((44, 24, 28), (104, 64, 50), (146, 96, 68), (200, 146, 100)); p.part(p.path([(-92, max(YT, -400)), (92, max(YT, -400)), (92, min(YB, 400)), (-92, min(YB, 400))]), WD, 5, 1.2); [p.stroke([(x, -400), (x, 400)], .7, WD[0], .5, 0) for x in (-46, 0, 46) if YT < -400]
    for n in range(0, 65):
        y = (n - cy) * BH
        if n == 64 or not -170 < y < 170: continue
        if n == 0: FEATHER(p, 0, y); continue
        plate9(p, c, 2 * np.sin(n * 2.1), y + (sh if n >= at else 0) * 0, .96, n, 0, 1.6 * np.sin(n * 1.7))
    my = (at - cy) * BH if me_y is None else (me_y - cy) * BH; plate9(p, c, 3, my, 1.06, 64, 1, rot); c.restore()
def FEATHER(p, x, y): p.glow(x, y, 46, (20, 10, 40), .4); AN.locks(p, [((x - 40, y + 2), (x + 44, y - 4), 5.4, -3, 1.5)], 'raven', lambda k, z=0.: 0); p.stroke([(x - 46, y + 3), (x + 40, y - 4)], .8, M['night'][3]); p.dot(x - 42, y + 2, 2., M['gold'][1])
def board0(c, u, q, T):   # from the bottom to the top, and above the top hangs something that has no number
    k = ease((q - TK[0] * .50) / (TK[0] * .42)); board9(c, T, lerp(62.4, 1.1, k), 64, None, 1.16 + .04 * u, 5 * np.sin(q * 3) * np.exp(-q)); OA.CAM['float_'] = .4; k > .02 and k < .98 and OA.shake(.5)
# ---- who it is: the figure fills the picture, the number burns behind it
def card9(n, who, x, y, s, col, pose, set_=None, nx=1420, size=500, ex=None):
    def f(c, u, q, T):
        c.save(); c.scale(4, 4); rad(c, 200, 150, 330, col, [0, .35, .75, 1.]); p = AN.Pen(c, -1, .5); [p.fill(p.path([(200, 150), (200 + 600 * np.cos(a + .05 * T), 150 + 600 * np.sin(a + .05 * T)), (200 + 600 * np.cos(a + .1 + .05 * T), 150 + 600 * np.sin(a + .1 + .05 * T))]), (255, 240, 200), .13) for a in np.linspace(0, 2 * np.pi, 17)[:-1]]; c.restore(); nm = f'n{n}'; NM.KIND[nm], NM.PLACE[nm] = 'ember' if n == 8 else 'sun', {}; NM.NOW[0] = NM.art(nm, q + .02, 9., rows=[str(n)], cx=nx, cy=470, size=size, ang=-7); NM.put(c); NM.NOW[0] = None
        V = View(x, y, s * (1 + .05 * u)); ex and ex(c, V, T, q, 0); e = 1 - np.exp(-9 * q); act(c, V, who, -60 * (1 - e), 1, T, 0, AN.DAY, 0, **pose); ex and ex(c, V, T, q, 1); PL.text(c, NAMES[n], 'Bangers-Regular.ttf', 150, 1370 + 60 * (1 - e) - 10 * u, 940, (255, 248, 230), (40, 16, 36), 26); q < .1 and OA.POST.update(white=.8 - 8 * q); OA.shake(3 * np.exp(-8 * q))
    f.__name__ = f'card{n}'; return f
ring9 = lambda n, l=.62: PT2.ring(n, 1.15, l)
# ---- 50: the Ram. In the market. He has only one idea, but it is a fast one
RAMR = dict(hip=(6, 32), lean=62, head=-38, nh=(8, 30), fh=(-14, 40), nf=(-12, 0), ff=(14, 0))
def ramback(c, V, T, b, x): [cloud9(*(p_, *V.at((x - 34 - 26 * i, 5 + 2 * i), 2), (11 + 5 * i) * V.s, .25 + .16 * i, 6, i, -.5, .2, SAND9)) for i in range(4) for p_ in (None,) if 0]
def dust9(c, V, x, d, n=4, k=1.):
    with big(c) as p: [cloud9(p, *V.at((x - d * (26 + 24 * i), 4 + 2 * i), 2), (10 + 5 * i) * V.s * k, .22 + .16 * i, 6, i, -.5 * d, .2, SAND9) for i in range(n)]
def ram1(c, u, q, T):   # he holds his sword in front of him. That helps nobody
    b = q / B; h = 2.; V = View(lerp(-20, 30, u), 14, 1.5); town(c, V, T, 1.6); rx = lerp(-250, 20, (b / h) ** 1.2) if b < h else 20 + 210 * (b - h) * B; a = (b - h) * B
    dust9(c, V, rx, 1); act(c, V, 'ram', rx, 1, T, 0, **{**{**RAMR, **{k: P2.walk(rx / 34., 'corvin')[k] for k in ('nf', 'ff')}}, 'wind': 1.})
    if a < 0: act(c, V, 'tobin', 58, -1, T, 0, **{**{**TRY, 'lean': -4, 'ang': 70}, 'mood': 'oops_', 'look': (.8, .1)})
    else: dx, p, s = toss(a, 250, 210, -400, 20); act(c, V, 'tobin', 58 + dx, -1, T, -3, **{**p, 'ang': 150, 'mood': 'shock'})
    a > 0 and clash(c, V, 48, 46, a, -6, 44, 20, 3); OA.shake(OA.pulse(q, h * B, 5, 5))
def ram2(c, u, q, T):   # he turns his hip, as with the big sword. And a wall is a wall
    b = q / B; h = 2.; w = 3.; V = View(lerp(-10, 62, ease((b - 1.) / 2.2)), 14, 1.5); town(c, V, T, 1.6); rx = lerp(-250, 40, (b / h) ** 1.1) if b < h else min(164, lerp(40, 164, (b - h) / (w - h))); a = (b - w) * B; k = ease((b - h + .7) / .55) * (1 - ease((b - 3.4) / .5)); WALL = ((70, 40, 34), (150, 96, 62), (202, 142, 92), (244, 198, 142))
    act(c, V, 'tobin', 52 - 8 * k, -1, T, 16, **{**{**TRY, 'hip': (-3 * k, 43), 'lean': lerp(4, -16, k), 'twist': -k, 'nh': (lerp(18, -14, k), lerp(52, 60, k)), 'fh': (lerp(10, 20, k), lerp(46, 64, k))}, 'ang': lerp(40, 130, k), 'mood': 'focus' if b < 2.6 else 'dry_', 'look': (.9, -.1) if b < 2 else (-.7, 0), 'wind': .3 + .8 * (2 < b < 2.6)})
    if a < 0: dust9(c, V, rx, 1); act(c, V, 'ram', rx, 1, T, 0, **{**{**RAMR, **{k_: P2.walk(rx / 34., 'corvin')[k_] for k_ in ('nf', 'ff')}}, 'wind': 1.})
    with world(c, V, 196, -4) as p:   # a wagon full of cabbages, painted on its side. It has stood there all morning
        j = (3 * np.sin(a * 40) * np.exp(-7 * a) if a > 0 else 0); p.c.translate(j, 0); [p.part(p.path([v2(x, 15) + A(z) * 15 for z in range(0, 360, 24)], 1), 'wood', 2, .8) or p.dot(x, 15, 4, M['iron'][1]) for x in (-34, 46)]; q_ = p.path([(-56, 22), (70, 22), (74, 66), (-60, 66)]); p.part(q_, WALL, 3, 1.1); [p.stroke([(-58, y), (72, y)], .7, WALL[0], .8, 0) for y in (36, 51)]
        [p.part(p.path([v2(-46 + 15 * i, 70 + 5 * (i % 2) + (max(0, 60 * a - 200 * a * a) * (1 + i % 3) * .5 if a > 0 else 0)) + A(z) * 8.8 for z in range(0, 360, 30)], 1), 'moss', 1.4, .7) for i in range(8)]
        if a > 0: p.fill(p.path([v2(-46, 44) + A(z) * (15 if z % 40 else 20) for z in range(0, 360, 20)], 0), (26, 12, 22))
    if a >= 0: c.save(); k2 = ease(a / .1); act(c, V, 'ram', 124 - 3 * k2, 1, T, -8, hip=(0, 36), lean=70, head=-10, nh=(14, 24 + 4 * np.sin(a * 22) * np.exp(-2 * a)), fh=(-10, 30), nf=(-14, 0), ff=(4, 0), wind=.1); c.restore(); clash(c, V, 146, 46, a, -12, 40, 20, 5); [0 for _ in ()]
    if a > .25:
        with big(c) as p: [FX.star(p, *V.at((118 + 20 * np.cos(T * 5 + i * 2.1), 84 + 5 * np.sin(T * 5 + i * 2.1)), -12), 7, 5, (255, 224, 110)) for i in range(3)]
    OA.shake(OA.pulse(q, w * B, 5, 5))
# ---- 32: the Magpies, in the arena. Two at once, and never from the same side
M1, M2 = dict(hip=(-4, 42), lean=-4, twist=-1., nh=(-16, 78), fh=(14, 58), ang=120, nf=(-14, 0), ff=(12, 0)), dict(hip=(8, 38), lean=22, twist=1., nh=(32, 50), fh=(-16, 52), ang=-20, nf=(-20, 0), ff=(18, 0)); M0 = dict(hip=(0, 41), lean=10, nh=(18, 56), fh=(-12, 50), ang=60, nf=(-12, 0), ff=(12, 0)); ML = dict(hip=(0, 42), lean=10, nh=(6, 84), fh=(-16, 70), ang=100, nf=(-8, 20), ff=(16, 26), air=1)
def slash9(c, V, K, d, who, q, s, cols=((20, 16, 50), (70, 110, 170), (170, 220, 255), (250, 255, 255))): trail(c, V, mv9(K, s / B, d, who)[0], d, fx9(K, d, who), q, s, 9, .012, .9, 0, H9(who), 42, cols)
def mag1(c, u, q, T):   # he watches the big one
    b = q / B; V = View(lerp(6, 0, u), 14, 1.55); roofs(c, V, T, 2.2, .5, 9.); Ka = [(0, {**M0, 'X': -190}), (1.2, {**M1, 'X': -70}), (1.5, {**M2, 'X': -52}, 1), (3.2, {**M2, 'X': -50})]; Kb = [(0, {**M0, 'X': 210}), (1.6, {**M1, 'X': 92}), (2.0, {**M2, 'X': 56}, 1), (3.2, {**M2, 'X': 54})]
    Kt = [(0, {**TRY, 'X': 0}), (1.2, {**TRY, 'X': 2}), (1.5, {**TRY, 'lean': -8, 'nh': (20, 64), 'ang': 78, 'X': 6}, 1), (2.0, {**TRY, 'lean': -8, 'nh': (20, 64), 'ang': 78, 'X': 6}), (2.1, {**BACK9, 'lean': 34, 'ang': 60, 'h': 8, 'X': -2}, 1), (2.8, {**BACK9, 'lean': 50, 'ang': 30, 'h': 0, 'X': -26})]
    who9(c, V, T, 'mag2', Kb, b, -1, 10); who9(c, V, T, 'tobin', Kt, b, -1, 0, mood='focus' if b < 1.6 else 'shock', look=(.8, .1)); who9(c, V, T, 'mag1', Ka, b, 1, -6); slash9(c, V, Ka, 1, 'mag1', q, 1.5 * B); slash9(c, V, Kb, -1, 'mag2', q, 2. * B); clash(c, V, -24, 62, q - 1.5 * B, -6, 20, 12, 2); clash(c, V, 12, 56, q - 2. * B, -6, 30, 16, 4); OA.shake(OA.pulse(q, 1.5 * B, 1.6, 7) + OA.pulse(q, 2 * B, 3.4, 6))
MGT = [(0, {**TRY, 'X': 0}), (1.3, {**TRY, 'X': 0}), (1.6, {**TRY, 'hip': (-5, 36), 'lean': -12, 'twist': -1., 'nh': (-10, 56), 'X': 10}, 1), (2.3, {**TRY, 'hip': (0, 24), 'lean': 36, 'nh': (20, 30), 'ang': 10, 'X': 14}), (3.0, {**TRY, 'hip': (0, 24), 'lean': 36, 'nh': (20, 30), 'ang': 10, 'X': 20}), (3.4, {**TRY, 'X': 34}), (4.0, {**TRY, 'nh': (-4, 60), 'fh': (20, 62), 'X': 44, 'air': 1, 'h': 4}), (4.6, {**BACK9, 'hip': (0, 43), 'lean': -50, 'nh': (18, 72), 'fh': (-20, 50), 'X': 4, 'h': 54, 'ang': 60}), (5.4, {**TRY, 'hip': (0, 26), 'nf': (-14, 0), 'ff': (16, 0), 'X': -58}), (6.2, {**TRY, 'X': -66}), (7.4, {**TRY, 'nh': (17, 48), 'ang': -40, 'X': -68})]
MGA = [(0, {**M0, 'X': -170}), (1.2, {**M1, 'X': -66}), (1.6, {**M2, 'X': -44}, 1), (2.4, {**M1, 'X': -40}), (2.8, {**M2, 'nh': (34, 66), 'X': -24}, 1), (3.8, {**M1, 'X': -40}), (4.9, {**M1, 'X': -32}), (5.2, {**M2, 'lean': 30, 'X': 2}, 1), (5.4, {**M2, 'lean': -20, 'nh': (20, 80), 'X': -4}, 1), (6.3, {**BACK9, 'lean': -84, 'hip': (0, 9), 'nf': (18, 2), 'ff': (22, 4), 'nh': (-20, 12), 'fh': (-24, 10), 'X': -16}), (9, {**BACK9, 'lean': -84, 'hip': (0, 9), 'nf': (18, 2), 'ff': (22, 4), 'nh': (-20, 12), 'fh': (-24, 10), 'X': -16})]
MGB = [(0, {**M0, 'X': 190}), (1.9, {**M1, 'X': 78}), (2.3, {**M2, 'nh': (34, 66), 'X': 56}, 1), (3.0, {**M1, 'X': 74}), (3.5, {**M2, 'X': 66}, 1), (4.3, {**M1, 'X': 80}), (4.9, {**M1, 'X': 66}), (5.2, {**M2, 'lean': 30, 'X': 36}, 1), (5.4, {**M2, 'lean': -20, 'nh': (20, 80), 'X': 42}, 1), (6.3, {**BACK9, 'lean': -84, 'hip': (0, 9), 'nf': (18, 2), 'ff': (22, 4), 'nh': (-20, 12), 'fh': (-24, 10), 'X': 56}), (9, {**BACK9, 'lean': -84, 'hip': (0, 9), 'nf': (18, 2), 'ff': (22, 4), 'nh': (-20, 12), 'fh': (-24, 10), 'X': 56})]
def mag3(c, u, q, T):   # he never stands still, so one of them is always in the other one's way
    b = q / B; V = View(float(np.interp(b, (0, 3, 5, 7), (8, 10, -6, -10))), float(np.interp(b, (3.6, 4.6, 5.6), (14, 26, 12))), 1.5 + .1 * ease((b - 5) / .6)); roofs(c, V, T, 2.2, .9 if b > 5.2 else .5, 9.); d = -1 if b < 1.9 or 4.9 > b > 3.5 else 1; d = -1 if b < 1.9 else 1 if b < 5.4 else 1
    b = stop(b, (5.25,), .085 / B, .3 / B); who9(c, V, T, 'mag2', MGB, b, -1, 12); who9(c, V, T, 'tobin', MGT, b, d, 2, mood='focus' if b < 5.6 else 'dry_', look=(.8, .1), **({'roll': 0}) if 0 else {}); who9(c, V, T, 'mag1', MGA, b, 1, -8)
    for s in (1.6, 2.8): slash9(c, V, MGA, 1, 'mag1', q, s * B)
    for s in (2.3, 3.5): slash9(c, V, MGB, -1, 'mag2', q, s * B)
    a = (b - 5.25) * B; clash(c, V, 20, 84, a, -10, 50, 22, 7); clash(c, V, 10, 60, q - 2.8 * B, -8, 16, 8, 3); puff(c, V, -2, (b - 6.2) * B / .5, 30, -10, 2); puff(c, V, 56, (b - 6.3) * B / .5, 26, 10, 3)
    if b > 6.3:
        with big(c) as p: [FX.star(p, *V.at((x + 14 * np.cos(T * 5 + i * 2.1), 32 + 4 * np.sin(T * 5 + i * 2.1)), -12), 6, 5, (255, 224, 110)) for x in (100,) for i in range(3)]; AN.locks(p, [(v2(*V.at((20 + 40 * np.sin(1.3 * i + 2 * a), 110 - 40 * a + 9 * i), -4)), v2(*V.at((34 + 40 * np.sin(1.3 * i + 2 * a), 112 - 40 * a + 9 * i), -4)), 2.2, 1, 1) for i in range(5)], 'raven', lambda k, z=0.: 0)
    OA.shake(OA.pulse(q, 5.25 * B, 4.6, 5) + sum(OA.pulse(q, s * B, .8, 8) for s in (1.6, 2.3, 2.8, 3.5)))
# ---- 16: the Tower. Up to the clouds. He has never had to look at anybody before
T0 = dict(hip=(0, 43), lean=2, nh=(18, 50), fh=(-10, 46), ang=66, nf=(-11, 0), ff=(11, 0)); TU = dict(hip=(-6, 43), lean=-10, twist=-1., nh=(-6, 78), fh=(8, 74), ang=112, nf=(-13, 0), ff=(13, 0)); TD_ = dict(hip=(9, 36), lean=30, twist=1., nh=(30, 30), fh=(24, 28), ang=-34, nf=(-20, 0), ff=(18, 0))
def tow1(c, u, q, T):   # a shadow, and then the ball
    b = q / B; V = View(-12, 41, .76); snow(c, V, T, 1.2, .4, 9.); K = [(0, {**T0, 'X': -110}), (.9, {**TU, 'X': -106}), (1.7, {**TU, 'X': -104}), (2.0, {**TD_, 'X': -98}, 1), (4, {**TD_, 'X': -98})]; a = (b - 2) * B; hx9, hy9 = hand9(-98, 1, 'tower', TD_['nh']); bx = hx9 + 50 * 2.5 * np.cos(np.radians(-34))
    with big(c) as p: a > 0 and FX.cracks(p, V, bx, min(1, a / .1), 70, 5, 0, 0, .5, (SN[0], (120, 146, 190), (190, 212, 236), (255, 255, 255))); a < 0 and p.fill(p.path([V.at((bx + 40 * np.cos(z), 0), 14 * np.sin(z)) for z in np.linspace(0, 6.28, 24)], 1), (70, 36, 60), .5 * ease(b / 1.6))
    a < 0 and act(c, V, 'tobin', bx, -1, T, 0, **{**{**TRY, 'lean': -8, 'ang': 60, 'head': -14}, 'mood': 'oops_', 'look': (.8, 1.1)}); who9(c, V, T, 'tower', K, b, 1, 4); a >= 0 and act(c, V, 'tobin', bx + 30, -1, T, -8, **{**dict(up9(dict(hip=(0, 45), nf=(-7, 0), ff=(6, 0), nh=(6, 66), fh=(10, 47)), -38)), 'roll': -88, 'mood': 'flat_', 'look': (.2, .9)}) if a > .4 else None
    with big(c) as p: a > 0 and (FX.chunks(p, V, bx, 4, a, 16, 8, 1.2, 7., SN9[:3], dust=0), cloud9(p, *V.at((bx, 8), -4), 90 * V.s, a / 1.6, 20, 4, 0, .3, SN9))
    slash9(c, V, K, 1, 'tower', q, 2 * B); OA.shake(OA.pulse(q, 2 * B, 7, 3))
TWK = [(0, {**T0, 'X': -120}), (.9, {**TU, 'X': -114}), (1.7, {**TU, 'X': -112}), (2.0, {**TD_, 'X': -106}, 1), (4.4, {**TD_, 'X': -106}), (5.0, {**TD_, 'lean': 20, 'X': -108}), (5.8, {**T0, 'lean': -8, 'nh': (-4, 78), 'fh': (-26, 70), 'ang': 130, 'X': -112}), (9, {**T0, 'lean': -8, 'nh': (-4, 78), 'fh': (-26, 70), 'ang': 130, 'X': -112})]
def towpt(f):   # a point on the path up: ball, shaft, hand, elbow, shoulder, crown
    h = 2.5; hx_, hy_ = hand9(-106, 1, 'tower', TD_['nh']); e = v2(np.cos(np.radians(-34)), np.sin(np.radians(-34))); P_ = [v2(hx_, hy_) + e * 50 * h + v2(0, 30), v2(hx_, hy_) + e * 20 * h + v2(4, 8), v2(hx_, hy_) + v2(2, 14), v2(-106 + 22 * h, 46 * h), v2(-106 + 15 * h, 63 * h), v2(-106 + 16 * h, 84 * h)]; f = float(np.clip(f, 0, len(P_) - 1.001)); i = int(f); return P_[i] * (1 - f + i) + P_[i + 1] * (f - i)
def tow2(c, u, q, T):   # the ball is stuck. And what is stuck is a staircase
    b = q / B; V = View(float(np.interp(b, (0, 2, 4.5, 6, 8), (-12, -6, -46, -40, -30))), float(np.interp(b, (0, 2, 4.5, 6.5, 8), (39, 37, 94, 46, 26))), float(np.interp(b, (0, 2.4, 4.6, 6.2, 8), (.80, .86, 1.10, .84, .82)))); snow(c, V, T, 1.2, .6 if b < 5 else 1., 9.); bx = towpt(0)[0]; a = (b - 2) * B; cut = (b - 5.) * B
    with big(c) as p: a > 0 and FX.cracks(p, V, bx, min(1, a / .1), 70, 5, 0, 0, .5, (SN[0], (120, 146, 190), (190, 212, 236), (255, 255, 255)))
    fall = ease(((b - 6.1) / 1.5) ** 1.5 if b > 6.1 else 0)
    c.save(); X0, Y0 = V.at((-130, 0), 4); c.translate(4 * X0, 4 * Y0); c.rotate(float(-84 * fall)); c.translate(-4 * X0, -4 * Y0); nohead = cut > 0
    if nohead: o = KIT['tower']; KIT['tower'] = KIT['towerx']; who9(c, V, T, 'tower', TWK, min(b, 6.1), 1, 4); KIT['tower'] = o
    else: who9(c, V, T, 'tower', TWK, b, 1, 4)
    c.restore()
    if b < 1.85: act(c, V, 'tobin', bx - 2 + 50 * ease((b - 1.3) / .5), -1, T, 0, **{**{**TRY, 'lean': 12 if b > 1.2 else 0, 'ang': 40}, 'mood': 'focus', 'look': (.8, 1.)})
    elif b < 4.7:
        f = float(np.interp(b, (1.85, 2.4, 2.9, 4.6), (-.6, -.6, 0, 4.6))); g = P2.walk(f * 3.4, 'tobin')
        if f < 0: x, y = bx + 48 * (1 - ease((b - 2.3) / .6)) , 76 * np.sin(np.pi * .5 * ease((b - 2.3) / .6)); act(c, V, 'tobin', x, -1, T, -4, **{**up9({**TRY, 'lean': 20}, y), 'ang': 160, 'mood': 'focus', 'wind': .8})
        else: x, y = towpt(f); act(c, V, 'tobin', x, -1, T, -6, **{**up9({**TRY, 'lean': 26, 'nh': (-12, 48), 'nf': g['nf'], 'ff': g['ff']}, y / .97), 'ang': 190, 'mood': 'focus', 'look': (.8, .6), 'wind': 1.})
    else:
        P5 = [(4.7, dict(T_CUT0, X=-62, h=188)), (4.95, dict(T_CUT0, X=-70, h=212)), (5.05, dict(T_CUT1, X=-76, h=214), 1), (5.9, dict(T_CUT1, X=-150, h=170)), (7.0, dict(KNEE, X=-196, h=0, ang=-20)), (7.7, dict(TRY, X=-198, h=0)), (9, dict(TRY, X=-198, h=0))]; P5 = [(z[0], {**z[1], 'X': -62 + (z[1]['X'] + 62) * -1.3}, *z[2:]) for z in P5]; d = -1; x, h = who9(c, V, T, 'tobin', P5, b, d, -6, mood='heave' if b < 5.3 else 'focus' if b < 7 else 'wow' if b > 7.4 else 'focus', look=(.8, .2)); trail(c, V, mv9(P5, 5.05, d, 'tobin')[0], d, fx9(P5, d, 'tobin'), q, 5.05 * B, 9, .012, 1., -6, .97, 50, (SN9[1], SN9[2], (255, 244, 210), (255, 255, 250)))
    if cut > 0:   # the castle flies off. Somebody lived there after all
        x, y = -60 - 60 * cut, 214 + 90 * cut - 200 * cut * cut; g9 = y < 20; t2 = min(cut, 1.24)
        with world(c, V, -60 - 60 * t2 - 14 * (1 - np.exp(-4 * max(0, cut - 1.24))), 20) as p: p.c.translate(0, max(20, 214 + 90 * t2 - 200 * t2 * t2)); p.c.rotate(260 * t2 * .7); p.c.scale(2.05, 2.05); towerhelm(p, 0, T)
    clash(c, V, -58, 206, cut, -10, 46, 20, 4); thud = (b - 7.4) * B
    with big(c) as p: a > 0 and (FX.chunks(p, V, bx, 4, a, 16, 8, 1.2, 7., SN9[:3], dust=0), cloud9(p, *V.at((bx, 8), 20), 80 * V.s, a / 1.3, 18, 4, 0, .3, SN9)); thud > 0 and [cloud9(p, *V.at((-200 + 50 * i, 6), -8), 60 * V.s, thud / 1.8, 14, i, .1 * (i - 2), .3, SN9) for i in range(5)]
    slash9(c, V, TWK, 1, 'tower', q, 2 * B); OA.shake(OA.pulse(q, 2 * B, 6, 4) + OA.pulse(q, 5.05 * B, 3, 7) + OA.pulse(q, 7.4 * B, 7, 3))
SN9 = (SN[0], (176, 198, 226), (224, 236, 248), (255, 255, 255))
T_CUT0 = dict(TRY, hip=(0, 43), lean=-16, twist=-1., nh=(-16, 74), fh=(18, 60), ang=150, nf=(-12, 12), ff=(14, 18), air=1); T_CUT1 = dict(TRY, hip=(6, 42), lean=18, twist=1., nh=(34, 54), fh=(-16, 54), ang=-6, nf=(-14, 10), ff=(12, 16), air=1)
def pip9(p, w, t):   # who sat in the tower: a small bald head with big eyebrows, very surprised
    q = p.path([(-6, -11), (-7, -4), (-4, 1), (2, 1.6), (6, -3), (5.6, -11)], 1); p.part(q, 'skin', 1.6, .7); [p.stroke([(a, -1.2), (a + 2.6, -.6)], .9, M['grey'][1]) for a in (-.6, 3)]; [p.dot(a, -3.6, 1.15, (255, 255, 255), 1) or p.dot(a + .4, -3.5, .55, (20, 14, 30)) for a in (.8, 4.2)]; p.dot(2.8, -7.6, 1.2, (90, 30, 40)); p.part(p.path([(-9, -12), (9, -12), (8, -15), (-8, -15)]), 'tin', 1, .6)
def nohead9(f):   # the same head frame, but the head itself is the small one
    return f
SR.person('towerx', 'grey', [], [], SR.BR_, AN.BUILD['tower'], dict(AN.WEAR['tower']), 0); KIT['towerx'] = dict(under=slabs9, over=both(plate1('tin', 1.15, 'gold'), on2(lambda p, w, t: (p.part(p.path([(-11.6, -13), (-11.6, 13), (11.8, 13), (11.6, -13)], 0), ((16, 10, 26), (34, 28, 50), (44, 38, 62), (70, 62, 92)), 1, .8), p.c.save(), p.c.translate(0, 6), pip9(p, w, t), p.c.restore()))), hold=mace9)
# ---- 8: Dame Ember. A chain is a sword that goes round corners
E0 = dict(hip=(0, 43), lean=2, nh=(20, 62), fh=(-12, 50), nf=(-13, 0), ff=(13, 0)); EU = dict(hip=(-5, 42), lean=-6, twist=-1., nh=(-14, 82), fh=(16, 56), nf=(-13, 0), ff=(13, 0)); ED = dict(hip=(8, 39), lean=16, twist=1., nh=(32, 58), fh=(-16, 50), nf=(-19, 0), ff=(18, 0))
HOT = (((255, 200, 120), .10), ((90, 20, 40), .14), ((40, 10, 40), .3))
def dusk8(c): c.drawColor(C4((150, 40, 40), .13))
def chainpts(h, kind, t, aim_=None, L=150.):   # the shape of the chain: 'spin' over her head, 'lash' at somebody, 'hang'
    h = v2(*h)
    if kind == 'spin': A_ = np.linspace(0, 1, 18); return [h + v2(np.cos(t * 15 - 3.2 * a) * L * .62 * a ** .8, 30 * a + np.sin(t * 15 - 3.2 * a) * 20 * a) for a in A_]
    if kind == 'hang': return [h + v2(10 * a + 4 * np.sin(t * 3 + a * 3), -h[1] * min(1, a * 1.6) + 4 + 70 * max(0, a - .62) * 0) + v2(90 * max(0, a - .62), 0) for a in np.linspace(0, 1, 14)]
    e = v2(*aim_); n = v2(-(e - h)[1], (e - h)[0]) / max(1, np.hypot(*(e - h))); return [h + (e - h) * a + n * 26 * np.sin(np.pi * a * 1.6 + t * 6) * (1 - a) * np.sin(np.pi * a) for a in np.linspace(0, 1, 18)]
def emb1(c, u, q, T):   # he thinks he has room
    b = q / B; h = 2.; a = (b - h) * B; V = View(6, 20, 1.34); lava(c, V, T, 2, .5, 9., li=.9); K = [(0, {**EU, 'X': -96}), (1.6, {**EU, 'X': -96}), (2, {**ED, 'X': -88}, 1), (4, {**ED, 'X': -88})]; x = lerp(140, 64, ease(b / 1.6)); who9(c, V, T, 'ember8', K, b, 1, 4, mood='sure', look=(.9, 0)); X, p_, *_r = mv9(K, b, 1, 'ember8'); H = hand9(X, 1, 'ember8', p_['nh'])
    if a < .05: act(c, V, 'tobin', x, -1, T, 0, **{**{**P2.walk(-x / 46., 'tobin'), **({} if b < 1.5 else TRY), 'nh': (18, 54), 'fh': (8, 46), 'ang': 50}, 'mood': 'sure' if b < 1.5 else 'oops_', 'look': (.8, .2)})
    else: act(c, V, 'tobin', x + 14 * ease(a / .2), -1, T, 0, ((((60, 40, 50), .5)), (((30, 20, 36), .74)), (((14, 8, 24), .84))), .4, **{**{**TRY, 'lean': -5, 'nh': (14, 40), 'fh': (-4, 40), 'ang': -80}, 'mood': 'soot9', 'look': (.0, .1), 'blink': 1 if .45 < a < .56 else 0})
    with world(c, V, 0, -4) as p: whip(p, chainpts(H, 'spin', T) if b < 1.75 else chainpts(H, 'lash', T, (lerp(-60, x, ease((b - 1.75) / .25)), 50)), T)
    with big(c) as p: 0 <= a < .6 and ([FX.ring(p, *V.at((x, 50), -6), 110, a / .5, .8, ((120, 30, 40), (240, 100, 40), (255, 200, 90), (255, 250, 220)))], [cloud9(p, *V.at((x, 50 + 60 * a), -6), 46 * V.s, .1 + a / 1.1, 12, 5, 0, .8, ((60, 44, 60), (96, 76, 92), (140, 118, 130), (190, 170, 176)))]); a >= .6 and [p.dot(*V.at((x + 8 * np.sin(3 * a + i), 92 + 26 * (a - .5) + 9 * i), -6), (3.5 - .8 * i) * V.s, (120, 104, 120), .5) for i in range(3)]
    OA.shake(OA.pulse(q, h * B, 4, 5))
EBT = [(0, {**TRY, 'X': 120}), (1.0, {**TRY, 'X': 96}), (1.5, {**TRY, 'hip': (0, 23), 'lean': 36, 'nh': (20, 30), 'ang': 16, 'X': 82}, 1), (2.1, {**TRY, 'hip': (0, 23), 'lean': 36, 'nh': (20, 30), 'ang': 16, 'X': 74}), (2.5, {**TRY, 'X': 62}), (2.9, {**BACK9, 'hip': (0, 43), 'lean': 10, 'nh': (22, 64), 'ang': 70, 'X': 52, 'h': 44}), (3.5, {**TRY, 'X': 40, 'h': 0}), (4.0, {**TRY, 'hip': (-5, 38), 'lean': -10, 'nh': (22, 76), 'fh': (17, 70), 'ang': 84, 'X': 36}, 1), (4.7, {**TRY, 'hip': (-6, 36), 'lean': -14, 'nh': (18, 70), 'fh': (13, 64), 'ang': 92, 'X': 40}), (5.2, {**TRY, 'hip': (-8, 34), 'lean': -26, 'twist': -1., 'nh': (-4, 60), 'fh': (-8, 54), 'ang': 120, 'X': 52}, 1), (5.9, {**TRY, 'lean': 8, 'nh': (26, 58), 'fh': (-10, 48), 'ang': 8, 'X': 60}), (12, {**TRY, 'lean': 8, 'nh': (26, 58), 'fh': (-10, 48), 'ang': 8, 'X': 60})]
EBK = [(0, {**EU, 'X': -92}), (1.1, {**EU, 'X': -90}), (1.5, {**ED, 'X': -84}, 1), (2.2, {**EU, 'X': -88}), (2.8, {**ED, 'nh': (30, 30), 'X': -84}, 1), (3.5, {**EU, 'X': -88}), (4.0, {**ED, 'X': -82}, 1), (4.7, {**ED, 'X': -80}), (5.2, {**ED, 'lean': 34, 'X': -50}, 1), (5.9, {**E0, 'lean': -6, 'nh': (16, 38), 'X': -28}), (12, {**E0, 'lean': -6, 'nh': (16, 38), 'X': -28})]
def emb2(c, u, q, T):   # under it, over it, and the third time he holds out the one sword in the world that has a kink
    b = q / B; V = View(float(np.interp(b, (0, 3, 5, 6), (6, -4, -10, 8))), 18, float(np.interp(b, (0, 3.6, 4.2, 6), (1.36, 1.5, 1.7, 1.8)))); lava(c, V, T, 2, .6, 9., li=.9); b = stop(b, (4.,), .1 / B, .32 / B); who9(c, V, T, 'ember8', EBK, b, 1, 4, mood='focus' if b < 4 else 'wow', look=(.9, .1)); tx, th = who9(c, V, T, 'tobin', EBT, b, -1, 0, mood='focus' if b < 5 else 'dry_', look=(.8, .1)); X, p_, *_r = mv9(EBK, b, 1, 'ember8'); H = hand9(X, 1, 'ember8', p_['nh']); TXP = mv9(EBT, b, -1, 'tobin'); K_ = v2(*hand9(tx, -1, 'tobin', TXP[1]['nh'])) + v2(-np.cos(np.radians(TXP[1]['ang'])), np.sin(np.radians(TXP[1]['ang']))) * 30
    with world(c, V, 0, -4) as p:
        if b < 1.15: L = chainpts(H, 'spin', T)
        elif b < 1.95: L = chainpts(H, 'lash', T, (lerp(-40, 130, ease((b - 1.15) / .35)), 78))
        elif b < 2.45: L = chainpts(H, 'spin', T)
        elif b < 3.1: L = chainpts(H, 'lash', T, (lerp(-40, 110, ease((b - 2.45) / .35)), 12))
        elif b < 3.7: L = chainpts(H, 'spin', T)
        elif b < 5.25:
            k = ease((b - 3.7) / .3); w = ease((b - 4.0) / .4); L = [v2(*H) + (K_ - v2(*H)) * k * a for a in np.linspace(0, 1, 10)]; L = L + ([K_ + v2(7 * np.cos(z + 9 * b * 0), 7 * np.sin(z) + 2 * z * .6) for z in np.linspace(np.pi, np.pi + 12 * w, 16)] if w > 0 else [])
        else: t = (b - 5.25) * B; g = max(4, 60 + 40 * t - 300 * t * t); L = [K_ * 0 + v2(70 + 40 * t + 18 * np.cos(z + 3 * t), g + (4 if g <= 4 else 12 * np.sin(z + 3 * t))) + v2(7 * z if g <= 4 else 0, 0) for z in np.linspace(0, 6, 18)]
        whip(p, L, T, 1., 1. if b < 5.3 else max(0, 1 - (b - 5.3) / 1.5))
    for s, y, x in ((1.5, 78, 130), (2.8, 10, 108)): clash(c, V, x, y, (b - s) * B, -4, 18, 14, int(s), 1)
    clash(c, V, float(K_[0]), float(K_[1]), (b - 4.) * B, -6, 30, 18, 8) if b < 5 else None; clash(c, V, 20, 62, (b - 5.2) * B, -6, 24, 12, 2); OA.shake(OA.pulse(q, 1.5 * B, 1.6, 7) + OA.pulse(q, 2.8 * B, 1.6, 7) + OA.pulse(q, 4 * B, 3, 6) + OA.pulse(q, 5.2 * B, 2.4, 6))
def met8(c, u, q, T): V = aim(-22, 84, 4.5 + .2 * u, 126); lava(c, V, T, 7, .4, 9., li=.9); act(c, V, 'ember8', -28, 1, T, 4, **{**{**E0, 'lean': -4, 'nh': (16, 34)}, 'mood': 'ask8' if says(2, T) else 'hm', 'look': (.9, -.1), 'head': 5}); act(c, V, 'tobin', 60, -1, T, 0, **{**TRY, 'lean': 8, 'nh': (26, 58), 'fh': (-10, 48), 'ang': 8})
def eleven8(c, u, q, T): V = aim(46, 80, 4.9 + .2 * u, 134); lava(c, V, T, 8, .4, 9., li=.9); act(c, V, 'tobin', 46, -1, T, 0, **{**{**TRY, 'lean': 4, 'nh': (26, 58), 'fh': (-10, 48), 'ang': 8}, 'mood': 'dry' if says(3, T) else 'dry_', 'look': (.9, .1), 'head': -3})
# ---- 1: Sir Garrick. He really is that good. That is the annoying part
G0 = dict(hip=(0, 44), lean=-3, nh=(22, 60), fh=(-14, 62), nf=(-11, 0), ff=(13, 0), ang=20); GT = dict(hip=(12, 36), lean=20, twist=1., nh=(37, 60), fh=(-20, 58), nf=(-24, 0), ff=(22, 0), ang=0); GW = dict(hip=(-4, 41), lean=-4, twist=-.8, nh=(8, 60), fh=(-12, 64), nf=(-13, 0), ff=(12, 0), ang=4); GP = dict(hip=(-3, 43), lean=-8, twist=.5, nh=(18, 74), fh=(-16, 60), nf=(-14, 0), ff=(12, 0), ang=70)
def gar1(c, u, q, T):   # he counts for him: five, before the boy has finished the first
    b = q / B; V = View(0, 16, 1.62); garden(c, V, T, 2.2, 1., 9.); HT = (1., 1.5, 2., 2.5, 3.); K = [(0, {**G0, 'fh': (4, 92), 'X': -60})] + [z for i, h in enumerate(HT) for z in ((h - .28, {**GW, 'X': -56 + 6 * i}), (h, {**GT, 'nh': (37, 60 + (8, -14, 4, -8, 6)[i]), 'X': -46 + 7 * i}, 1))] + [(4.2, {**G0, 'X': -24})]; j = sum(np.exp(-((b - h - .06) / .09) ** 2) for h in HT); i = int(np.searchsorted(HT, b)); d = (b - 3.) * B
    Kt = [(0, {**TRY, 'X': 56}), (.95, {**TRY, 'X': 56})] + [(h + .08, {**TRY, 'lean': (-10, 12, -14, 10, -20)[n], 'nh': ((18, 70), (22, 40), (10, 66), (22, 46), (0, 70))[n], 'ang': (80, 10, 100, 20, 120)[n], 'X': 58 + 8 * n}, 1) for n, h in enumerate(HT)] + [(4.2, {**BACK9, 'lean': -84, 'hip': (0, 9), 'nf': (18, 2), 'ff': (22, 4), 'nh': (-20, 20), 'ang': 200, 'X': 104})]
    who9(c, V, T, 'tobin', Kt, b, -1, 0, mood='shock' if b > .9 else 'focus', look=(.8, .1)); who9(c, V, T, 'garrick_2', K, b, 1, -4, mood='proud_', look=(.9, 0))
    with big(c) as p: [p.stroke([V.at((-20 + 7 * n, 60 + (8, -14, 4, -8, 6)[n]), -4), V.at((52 + 7 * n, 60 + (8, -14, 4, -8, 6)[n]), -4)], 3.4 * V.s * (1 - a / .16), (255, 250, 255), .9) for n, h in enumerate(HT) for a in ((b - h) * B,) if 0 <= a < .16]
    [clash(c, V, 46 + 7 * n, 58 + (8, -14, 4, -8, 6)[n], (b - h) * B, -6, 15, 9, n) for n, h in enumerate(HT)]; OA.shake(sum(OA.pulse(q, h * B, 1.2, 9) for h in HT))
RAL = [1., 1.5, 2., 2.75, 3.25, 3.75, 4.5, 4.75, 5., 5.25, 6.]   # steel on steel: he knows every one of them
GK = [(0, {**G0, 'X': -64})] + [z for i, h in enumerate(RAL) for z in ((h - .24, {**GW, 'X': -58 + (0, 8, 16, 20, 14, 6, 0, 2, 4, 6, 10)[i]}), (h, {**(GT if i % 3 else dict(GT, nh=(34, 76), ang=-20)), 'X': -48 + (0, 8, 16, 20, 14, 6, 0, 2, 4, 6, 10)[i]}, 1))]; GK += [(6.6, {**GT, 'X': -30}), (7.0, {**GT, 'lean': 30, 'X': -16}), (7.6, {**G0, 'lean': -10, 'X': -24}), (10, {**G0, 'lean': -6, 'nh': (14, 46), 'ang': -50, 'X': -26})]
GT2 = [(0, {**TRY, 'X': 60})] + [(h, {**TRY, 'twist': (-.8, .8)[i % 2], 'lean': (-6, 8, -4)[i % 3], 'nh': ((20, 72), (24, 52), (20, 62))[i % 3], 'ang': (84, 40, 110)[i % 3], 'X': 56 + (0, 8, 14, 18, 10, 2, -2, 0, 2, 6, 8)[i]}, 1) for i, h in enumerate(RAL)] + [(6.3, {**TRY, 'hip': (0, 26), 'lean': 26, 'nh': (-14, 40), 'ang': 200, 'X': 40}), (6.9, {**TRY, 'hip': (0, 26), 'lean': 26, 'twist': -1., 'nh': (-16, 40), 'ang': 200, 'X': 14}), (7.05, {**TRY, 'hip': (8, 40), 'lean': 2, 'twist': 1., 'nh': (28, 88), 'fh': (-16, 50), 'ang': 52, 'X': -2}, 1), (7.7, {**TRY, 'hip': (8, 40), 'lean': 2, 'twist': 1., 'nh': (28, 88), 'fh': (-16, 50), 'ang': 52, 'X': -66}), (8.6, {**TRY, 'nh': (16, 46), 'ang': -40, 'X': -84}), (10, {**TRY, 'nh': (16, 46), 'ang': -40, 'X': -84})]
def gar2(c, u, q, T):   # the whole square goes quiet, one row after another
    b = q / B; V = View(float(np.interp(b, (0, 4, 7, 8), (-6, 4, -8, -40))), 16, float(np.interp(b, (0, 4, 6, 7.2), (1.55, 1.7, 1.85, 1.75)))); garden(c, V, T, 2.2, .7 * (1 - ease((b - 2) / 4)), 9.); b = stop(b, (1., 2., 6., 7.05), .085 / B, .28 / B); beh = b > 7.0
    G = lambda: who9(c, V, T, 'garrick_2', GK, b, 1, -2, mood='proud_' if b < 2 else 'focus' if b < 7 else 'wow', look=(.9, 0)); Tt = lambda: who9(c, V, T, 'tobin', GT2, b, -1, -6 if not beh else 8, mood='focus' if b < 7.4 else 'steady', look=(.8, .1)); (Tt(), G()) if beh else (G(), Tt())
    for i, h in enumerate(RAL): clash(c, V, 14 + (0, 8, 15, 19, 12, 4, -1, 1, 3, 6, 9)[i], (74, 56, 62)[i % 3], (b - h) * B, -8, 20 + (i == 10) * 12, 12, i)
    K9x = (b - 7.05) * B; trail(c, V, mv9(GT2, 7.05, -1, 'tobin')[0], -1, fx9(GT2, -1, 'tobin'), q, 7.05 * B, 9, .012, 1., -6, .97, 50, (SAND9[1], SAND9[2], (255, 244, 210), (255, 255, 250)))
    if K9x > 0:   # one curl. It comes down very slowly
        with big(c) as p: t = K9x; x, y = V.at((-20 + 6 * np.sin(5 * t), 116 - 22 * t), -8); AN.locks(p, [(v2(x, y), v2(x + 15, y + 9 * np.cos(4 * t)), 2.6, 3.4, 1)], 'peach', lambda k, z=0.: 0)
    OA.shake(sum(OA.pulse(q, h * B, 1.1, 9) for h in RAL) + OA.pulse(q, 7.05 * B, 2.6, 6))
def who1(c, u, q, T):
    V = aim(-22, 92, 4.5 + .2 * u, 124); garden(c, V, T, 7, .0, 9.); act(c, V, 'garrick', -26, -1, T, 0, hip=(0, 44), nh=(8, 82 if q < 5 else 60), fh=(-8, 46), lean=-3, mood='vex' if says(4, T) else 'vex_', look=(.9, .1), head=-3, wind=.1)
    with big(c) as p: x, y = V.at((-30 + 5 * np.sin(4 * q), 106 - 40 * q), -8); AN.locks(p, [(v2(x, y), v2(x + 24, y + 13 * np.cos(4 * q)), 4.2, 5, 1)], 'peach', lambda k, z=0.: 0)
def me64(c, u, q, T): V = aim(-96, 80, 4.9 + .2 * u, 134); garden(c, V, T, 8, .2, 9.); act(c, V, 'tobin', -98, 1, T, 0, **{**TRY, 'lean': 4, 'nh': (26, 58), 'fh': (-10, 48), 'ang': 8, 'mood': 'dry' if says(5, T) else 'dry_', 'look': (.9, .05), 'head': -3})
def board1(c, u, q, T):   # number one. And over number one hangs the thing that has no number
    k = ease((q - .1) / .5); j = ease((q - TK[6] * .55) / 1.); y = lerp(8, 1, k); board9(c, T, lerp(y - .2, -.15, j), 1, y, 1.3 + .25 * j, 6 * np.exp(-9 * max(0, q - .6)) * np.sin((q - .6) * 30) * (q > .6)); q > .6 and OA.shake(1.6 * np.exp(-9 * (q - .6)))
    with big(c) as p: j > 0 and p.glow(240, 110, 200, (20, 8, 40), .5 * j)
b_ = lambda n: n * B
S3B = [('board0', TK[0] + .5, board0), ('map50', .95, map9(64, 50)), ('card50', b_(3), card9(50, 'ram', 52, 20, 2.35, ('fff0c0', 'f0b060', 'b85c40', '4c2030'), dict(lean=14, nh=(22, 52), fh=(-16, 46), hip=(0, 42), nf=(-14, 0), ff=(14, 0)))), ('ram1', b_(4), ram1), ('b601', .75, ring9(601)), ('ram2', b_(6), ram2), ('boom9', b_(4), PT2.late('boom9')), ('map32', .95, map9(50, 32)),
       ('card32', b_(3), card9(32, 'mag1', 52, 24, 2.15, ('e8f8ff', '9cc8e8', '4c6ca0', '1c2040'), dict(M0, ang=30), ex=lambda c, V, T, q, f: f == 0 and act(c, V, 'mag2', -52 - 50 * np.exp(-8 * q), 1, T, 20, **dict(M1, ang=110)))), ('mag1', b_(3.5), mag1), ('b640', .7, ring9(640)), ('mag3', b_(8), mag3), ('b700', .7, ring9(700)), ('map16', .95, map9(32, 16)),
       ('card16', b_(4), card9(16, 'tower', 122, 84, 1.0, ('fff4d0', 'd8c0a0', '846c7c', '2c2440'), dict(T0, head=8), nx=1440)), ('tow1', b_(4.5), tow1), ('b781', .7, ring9(781)), ('tow2', b_(9.4), tow2), ('bird9', 2.9, PT2.late('bird9')), ('map8', .95, map9(16, 8)),
       ('card8', b_(3), card9(8, 'ember8', 52, 24, 2.15, ('fff0a0', 'ff9440', 'b02c30', '300c20'), dict(E0, mood='sure', look=(.9, 0)), nx=1420, ex=lambda c, V, T, q, f: f and [whip(p_, chainpts(hand9(0, 1, 'ember8', E0['nh']), 'spin', T, L=120), T) for w_ in (world(c, V, 0, -4),) for p_ in (w_.__enter__(),)] and c.restore())), ('emb1', b_(4.5), emb1), ('b856', .7, ring9(856)), ('emb2', b_(7), emb2), ('met8', TK[2] + .35, met8), ('eleven8', TK[3] + .95, lambda *a: __import__('memes9').aura(eleven8, TK[3] + .2, '+1000 AURA', 1530, 260)(*a)), ('map1', .95, map9(8, 1)),
       ('card1', b_(3), card9(1, 'garrick_2', 52, 24, 2.15, ('fff6ff', 'ffc8dc', 'c87ca8', '4c2450'), dict(G0, mood='proud_', look=(.9, 0), head=-5))), ('gar1', b_(4.6), gar1), ('b940', .75, ring9(940)), ('gar2', b_(9.4), gar2), ('cine9', 1.75, PT2.late('cine9')), ('who1', TK[4] + .5, who1), ('me64', TK[5] + .5, me64), ('board1', TK[6] + 1.1, board1)]
part1.KEYW.update({'nobody', 'better', 'sixty-four', 'eleven', 'above', 'met', 'impossible'})
import gore9; gore9.HEADS.update(mag1=[maskhelm], mag2=[maskhelm]); BL = lambda *X: [(-3., x, 0, 1, k) for x, k in X]; TX = 2 * B; bt7 = hand9(-98, 1, 'tower', TD_['nh'])[0] + 50 * 2.5 * np.cos(np.radians(-34))
gore9.dress(S3B, {'ram1': [(TX, 48, 50, 1, 1.7, 'kill')], 'ram2': [(3 * B, 140, 52, -1, 1.5)], 'mag1': [(1.5 * B, -24, 62, -1, .9), (2 * B, 12, 56, 1, 1.3)], 'mag3': [(1.6 * B, 24, 60, 1, .4), (2.8 * B, 10, 60, 1, .6), (5.25 * B, 20, 84, 1, 1.1), (5.40 * B, 26, 70, -1, .7)],
    'tow1': [(TX + .02, bt7, 20, 1, 2., 'kill'), (TX + .03, bt7, 20, -1, 1.7), (TX + .5, bt7 + 20, 0, 1, 1.6, 'pool')], 'tow2': [(5.05 * B, -58, 206, 1, 1.5)], 'emb1': [(TX, 66, 54, 1, 1.5)], 'emb2': [(5.2 * B, 14, 64, -1, 1.1)],
    'gar1': [(h * B, 50 + 8 * n, 58 + (8, -14, 4, -8, 6)[n], 1, .7 + .2 * n) for n, h in enumerate((1., 1.5, 2., 2.5, 3.))], 'gar2': BL((70, .8)) + [(1.5 * B, 24, 66, 1, .4), (3.75 * B, 10, 60, 1, .5), (7.05 * B, -24, 104, -1, .9)]},
    {'ram2': {'tobin': .3}, 'mag1': {'tobin': (2 * B, .9), '@hook': (1.5 * B, .6)}, 'mag3': {'@hook': (2.8 * B, .7), 'tobin': .35, 'mag1': (5.25 * B, .9), 'mag2': (5.25 * B, .9)}, 'tow1': {'tobin': (TX, 1.2)}, 'tow2': {'tobin': .5}, 'bird9': {'tobin': .5}, 'emb1': {'tobin': (TX, 1.)}, 'emb2': {'tobin': .5, '@crooked': (5.2 * B, .7), 'ember8': (5.2 * B, .7)}, 'met8': {'ember8': .7, 'tobin': .6}, 'eleven8': {'tobin': .6}, 'gar1': {'tobin': (B, 1.3), '@rapier': (B, .9)}, 'gar2': {'tobin': .5, '@rapier': .6, '@crooked': (7.05 * B, .6), 'garrick_2': (7.05 * B, .4)}, 'me64': {'tobin': .6}},
    {'mag3': [(5.25 * B, 'mag1', 'head', 1, dict(v=(-62, 235, -560))), (5.25 * B, 'mag2', 'near', -1, dict(v=(60, 215, 620), grip=hook9))], 'gar1': [(3. * B, 'tobin', 'head', -1, dict(v=(-66, 205, 560)))]},
    {'ram1': [(TX - .52, TX - .1, 'tobin')], 'mag1': [(1.6 * B, 1.95 * B, 'tobin')], 'mag3': [(4.55 * B, 5.1 * B, 'mag1', 4.2)], 'emb1': [(TX - .5, TX - .1, 'tobin')], 'gar1': [(.25 * B, .9 * B, 'garrick_2'), (2.1 * B, 2.45 * B, 'tobin')], 'gar2': [(6.15 * B, 6.85 * B, 'tobin')]})
import faces9; faces9.hero(S3B, '3b')
R3B = Reel(S3B, TK, lambda r: [(.3, 0), (r.st('b700') - .35, 1), (r.st('met8') + .12, 2), (r.st('eleven8') + .15, 3), (r.st('who1') + .2, 4), (r.st('me64') + .2, 5), (r.st('board1') + .55, 6)])
if __name__ == '__main__':
    def mix(w): import mix3b; mix3b.mix(w, sys.modules['__main__'])
    R3B.main(mix)
