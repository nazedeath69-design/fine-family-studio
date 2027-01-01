"""The jokes of the day (director, 1 Jan 2027), with our own people: the sideways dance (36), 6-7 (67), the bird nobody understands (in the snow), aura points. Only the idea of a meme, never its figure, its music or its picture."""
from part5 import *   # stuck(): the sword that waits beside him
from places9 import pal, snow, SN, rnd, garden
from part3 import act, arena, toss, town
BT = 60 / 117.5; AT9 = 16.1   # the beat of pip_cute.mp3 (CC0) and where it is loud
KI = dict(hip=(-3, 46), nf=(27, 37), ff=(-5, 0), nh=(-22, 78), fh=(24, 74), lean=-15, head=-9, twist=-.4)   # one leg as high as it goes
CRS = dict(hip=(3, 41), nf=(-7, 0), ff=(12, 0), nh=(15, 50), fh=(-15, 52), lean=7, head=5)   # down, and the feet change places
DN = (KI, CRS, {**KI, 'nf': KI['ff'], 'ff': KI['nf'], 'nh': KI['fh'], 'fh': KI['nh'], 'twist': .4}, {**CRS, 'nf': CRS['ff'], 'ff': CRS['nf']})
def step9(b): i = int(np.floor(b)); f = b - i; return up9(seq([(0, DN[i % 4]), (1, DN[(i + 1) % 4])], .999 * ease(min(1, f / .5))), 9 * np.sin(np.pi * min(1, f / .5)))
def dance9(c, u, q, T):   # he has tried everything else: he dances out, sideways. And the Knight ...
    b = q / BT; tx = 62 - 18 * b; f = ease((b - 2.4) / 1.4); k = 128 - 18 * max(0, b - 4); V = View(lerp(tx + 34, (tx + k) / 2 + 6, f), 6, lerp(1.72, 1.5, f)); arena(c, V, T, 1.6, .6, 9.); own = b > 4; stuck(c, V, 106, 14)
    act(c, V, 'corvin', k, -1, T, 22, **({**step9(b), 'wind': .5} if own else dict(nh=(12, 52), fh=(-6, 50), head=-5 + 9 * ease((b - 2.2) / .6), wind=.2)))
    act(c, V, 'tobin', tx, 1 if b < 5.4 else -1, T, 0, **step9(b), mood='laugh9' if b < 4.7 else 'hm' if b < 5.4 else 'shock', look=(.5, .2) if b < 4.7 else (.9, .1), wind=.7)
def six7(c, u, q, T):   # two hands that weigh nothing against nothing. Everybody under fourteen understands it
    V = View(lerp(4, -2, u), 5, 1.62 + .05 * u); town(c, V, T, 2.5); w = np.sin(q * 9.5)
    for i, (who, x, z, d) in enumerate((('lad', -62, 14, 1), ('tobin', 0, 0, 1), ('lass', 62, 14, -1))):
        on = 1. if who != 'tobin' else ease((q - .55) / .25); act(c, V, who, x, d, T, z, hip=(0, 44 + .8 * abs(w)), nf=(-10, 0), ff=(11, 0), nh=(lerp(12, 24, on), lerp(42, 60 + 19 * w, on)), fh=(lerp(-5, 20, on), lerp(42, 60 - 19 * w, on)), lean=1.5 * w * on, head=3 * w * on, mood='joy' if who != 'tobin' else 'hm' if q < .6 else 'laugh9', look=(.7, -.4) if who == 'tobin' and q < .7 else (.5, .2))
FUR = pal('7c8cb4 c0cce4 e8eef8 ffffff')
def bird(c, V, x, T, look=0., z=30):   # ours: a walking snowdrift with a beak, and a little bell round its neck. Nobody knows what it wants
    with world(c, V, x, z) as p:
        p.c.scale(1.15, 1.15); g = lambda y: 2.2 * np.sin(T * 1.9 + y * .05); p.fill(p.path([(52 * np.cos(a) + 6, 5 * np.sin(a)) for a in np.linspace(0, 6.28, 24)], 1), (70, 90, 150), .45)
        [p.part(p.tube([(a, 16), (a + 1, 3), (a + 11, 0)], (3, 2.6, 2.)), 'dark', 1.6, .6) for a in (-10, 9)]
        L = lambda s: [(s * (13 + 27 * (1 - y / 178.) ** .7) + g(y) * (1 - y / 200.), y) for y in range(176, 8, -14)]; l, r = L(-1), L(1)
        shag = [(a + e * (5 if i % 2 else 0) * s, b - (7 if i % 2 else 0)) for s, E_ in ((-1, l[::-1]), (1, r)) for e in (1,) for i, (a, b) in enumerate(E_)]; hem = [(34 - 8 * i + g(0), 6 if i % 2 else 15) for i in range(9)]
        q = p.path(shag + hem, 0); p.part(q, FUR, 4.5, 1.1); p.clip(q)
        for j in range(11):
            for i in range(8): a, b, e = rnd(40 * j + i + 7); X, Y = -36 + 10 * i + 7 * a + g(150 - 14 * j), 166 - 15 * j - 6 * b; p.part(p.path([(X - 5, Y), (X + 5, Y), (X + 1 + 2 * (e - .5) + .6 * g(Y), Y - 17 - 8 * e)], 0), (FUR[1], FUR[1 + (i + j) % 2], FUR[2 + (i + j) % 2], FUR[3]), .5, .5)
        p.c.restore(); t = 6 * look
        p.part(p.path([(-15, 168), (-17, 188), (-8, 200), (6, 201), (15, 192), (15, 176), (8, 166)], 1), FUR, 3, .9); [p.part(p.path([(-4 + 4 * i, 197), (-9 + 3 * i + g(9), 212 - 3 * i), (1 + 4 * i, 199)], 0), FUR, 1., .5) for i in range(3)]
        p.part(p.path([(9 - t * .3, 192), (30 - t, 189), (62 - 2.6 * t, 176), (34 - t, 180.5), (10 - t * .3, 180)], 1), 'must', 2.4, .8); p.stroke([(12 - t * .3, 186), (34 - t, 184), (56 - 2.4 * t, 177.4)], .7, M['must'][0]); [p.dot(4 - t * .4 + e, 191, 3.2, (16, 14, 28)) or p.dot(5 - t * .4 + e, 192.2, 1., (255, 255, 255)) for e in ((0,) if look < .5 else (0, -11))]
        p.part(p.tube([(-15, 166), (0, 161), (13, 166)], (2, 2.2, 2)), 'red', 1., .5); p.part(p.path([(-5, 152), (-3, 160), (3, 160), (5, 152), (0, 150)], 1), 'gold', 1.2, .6)
def bird9(c, u, q, T):   # the tower is down. And there it stands. They look at each other. That is all
    V = View(lerp(6, 14, ease(u)), 30, lerp(.84, .9, ease(u))); snow(c, V, T, 1., .5, 9.)
    with world(c, V, 176, 46) as p: p.part(p.path([(-3, 0), (3, 0), (3, 52), (-3, 52)]), 'wood', 1.8, .7); p.part(p.path([(-27, 44), (24, 47), (33, 58), (24, 69), (-27, 67)], 0), 'wood', 2.2, .9); p.part(p.path([(-26, 67), (-10, 72), (8, 70), (25, 70), (22, 66), (-25, 64)], 1), FUR, 1., .5)
    X, Y = V.at((174, 54), 46); PL.text(c, '2027', 'Bangers-Regular.ttf', 84 * V.s, 4 * X, 4 * Y + 30, M['wood'][0], mid=True)
    bird(c, V, 62, T, ease((q - 1.55) / .25)); act(c, V, 'tobin', -62, 1, T, 0, hip=(0, 43), nh=(16, 46 + 4 * ease((q - 2.) / .3)), fh=(-8, 44), ang=-52, lean=-5, head=-12 + 9 * ease((q - 1.9) / .3) * (q < 2.35), mood='hm' if q < .9 else 'wow' if q < 1.9 else 'flat_', look=(.9, .9) if q < 1.9 else (.9, .1), wind=.5)
def aura(f, when, s, x=1420, y=330):   # points for dignity
    def g(c, u, q, T):
        f(c, u, q, T); a = q - when
        if 0 <= a < 1.5: k = 1 + .55 * np.exp(-14 * a); c.save(); c.translate(x, y - 46 * ease(a / 1.2)); c.rotate(-5); c.scale(k, k); PL.text(c, s, 'Bangers-Regular.ttf', 150, 0, 0, (255, 96, 80) if s[0] == '−' else (140, 244, 150), (24, 10, 32), 22, mid=True); c.restore()
    g.__name__ = f.__name__; return g
# ---- the second five (director: "add more")
def shout9(c, s, x, y, a, size=150, col=(255, 214, 90), rot=-5):   # a word that lands and stays; x, y in full HD
    if a < 0: return
    k = 1 + .55 * np.exp(-14 * a); c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); PL.text(c, s, 'Bangers-Regular.ttf', size, 0, 0, col, (24, 10, 32), 22, mid=True); c.restore()
def ball(c, V, x, y, T, rot=0., mad=1.):   # a leather ball, and it has had enough
    with world(c, V, x, -4) as p:
        p.fill(p.path([(15 * np.cos(a) * max(.3, 1 - y / 160), 3 * np.sin(a)) for a in np.linspace(0, 6.28, 20)], 1), (70, 34, 44), .45); p.c.translate(0, y + 18); p.c.scale(1.15, 1.15)
        O = p.path([(16 * np.cos(a), 16 * np.sin(a)) for a in np.linspace(0, 6.283, 25)[:-1]], 1); p.part(O, ((96, 40, 34), (196, 96, 48), (236, 142, 66), (255, 196, 120)), 4, 1.1); p.c.save(); p.clip(O); p.c.rotate(rot); [p.stroke(z, .9, (96, 40, 34)) for z in ([(-17, 0), (17, 0)], [(0, -17), (0, 17)], [(-12, -14), (-5, 0), (-12, 14)], [(12, -14), (5, 0), (12, 14)])]; p.c.restore()
        for e in (-1, 1): p.dot(5.5 * e - 2, 2, 4.1, (255, 255, 255)); p.dot(5.5 * e - 3.6, 1.4, 1.7, (30, 14, 24)); p.part(p.path([(5.5 * e - 2 + 5.4 * e, 9), (5.5 * e - 2 - 4.4 * e, 3.6), (5.5 * e - 2 - 4 * e, 6.4), (5.5 * e - 2 + 5 * e, 11.8)], 0), 'dark', .8, .3)
        g = .6 + .4 * np.sin(T * 40) * mad; p.part(p.path([(-10, -4.6), (6, -4.6), (5, -10.5), (-9, -10.5)], 0), 'cream', .8, .5); [p.stroke([(a, -4.6), (a, -10.5)], .7, (60, 24, 30)) for a in (-6, -2, 2)]; p.stroke([(-10, -7.5), (6, -7.5)], .6 * g, (60, 24, 30))
HB = 1.62
def ball9(c, u, q, T):   # 45: it rolls in, it looks at him, and it is angry. Nobody knows why
    a = q - HB; V = View(lerp(40, -84, ease(a / .55)) if a > 0 else 40, 6, 1.4 + .05 * u); arena(c, V, T, 1.8, .2, 9.); act(c, V, 'corvin', 118, -1, T, 54, nh=(-4, 51), ang=-128, wind=.2, head=8 * ease((q - .9) / .3)); t = q / .9
    x = 190 - 152 * ease(min(t, 1)) ** .8 if t < 1 else 38 + 9 * ease((q - 1.3) / .22); y = 46 * abs(np.cos(np.pi * 2.5 * t)) * (1 - .6 * t) if t < 1 else 0
    if 1 < t and a < -.1: x += 1.3 * np.sin(T * 60)
    k = np.clip((a + .1) / .1, 0, 1)
    if a < 0: act(c, V, 'tobin', -26, 1, T, 0, nh=(lerp(12, 22, ease((q - .8) / .25)), 48), fh=(-6, 43), lean=6 * ease((q - .8) / .3), head=8 * ease((q - .6) / .3), mood='hm' if q < .8 else 'smile' if q < 1.25 else 'oops_', look=(.9, -.5)); ball(c, V, lerp(x, -8, k), lerp(y, 74, k), T, -300 * min(t, 1))
    else: dx, r, s = toss(a, 250, 170, -95); act(c, V, 'tobin', -26 - dx, 1, T, 0, **r, mood='pain'); ball(c, V, -8 + 70 * a, max(0, 74 + 120 * a - 330 * a * a), T, 200 * a)
    clash(c, V, -10, 88, a, 4, 26, 16, 5); OA.shake(OA.pulse(q, HB, 4., 6))
def huss9(c, u, q, T):   # in this town nobody is locked in except him
    V = View(4, 6, 1.68 + .08 * u); arena(c, V, T, 2., .05, 9.); g = np.sin(q * 17.); h = abs(np.cos(q * 17.)); L = lambda i: 3 * abs(np.sin(q * 6 + i))
    for i, (w, x, d) in enumerate((('k_miller', -104, 1), ('k_lad', 96, -1), ('k_mason', 132, -1))): act(c, V, w, x, d, T + i, 46, lean=-7 - L(i), head=-2 * L(i), nh=(10, 46 + L(i)), fh=(5, 43), mood='laugh9' if (q * 3 + i) % 2 < 1.2 else 'smile')
    act(c, V, 'tobin', 0, 1, T, 0, hip=(0, 43 + 3 * h), nf=(6 + 6 * g, max(0, 24 * g)), ff=(6 - 6 * g, max(0, -24 * g)), nh=(18 - 5 * g, 62 + 11 * g), fh=(16 + 5 * g, 62 - 11 * g), lean=6, head=5, mood='heave' if (q % .5) < .22 else 'focus', look=(.9, 0), wind=.3)
    for i, (x, y) in enumerate(((1330, 560), (1400, 400), (1330, 240))): a = q - .3 - .5 * i; shout9(c, 'HUSS', x + 5 * np.sin(T * 50 + i), y, a, 120 + 18 * i, rot=(-6, 5, -4)[i])
    with big(c) as p: [p.dot(*V.at((20 + 60 * b, 92 + 26 * b + 6 * i)), 3 + 9 * b, (255, 255, 255), .5 * (1 - b)) for i in range(3) for b in ((q * 2 - i * .08) % 1,)]
def boom9(c, u, q, T):   # the market is free again. He wants to enjoy that. The market has confetti
    V = View(4, 5, 1.66 + .05 * u); town(c, V, T, 2.); P = (.44, 1.1); a = [q - t for t in P]; f = sum(np.exp(-7 * z) for z in a if z > 0)
    for w, x, z, d, i in (('baker', -96, 24, 1, 0), ('miller', 100, 24, -1, 1)):
        k = ease((a[i] + .25) / .2); act(c, V, w, x, d, T + x, z, nh=(lerp(12, 30, k), lerp(46, 84, k)), fh=(lerp(-4, 22, k), lerp(42, 78, k)), lean=-9 * np.exp(-5 * max(0, a[i])) * (a[i] > 0), mood='joy' if k > .5 else 'smile')
        if k > .2:
            with world(c, V, x + d * 36, z) as p: p.c.translate(0, 89); p.c.rotate(d * -52); p.part(p.path([(-5, -13), (5, -13), (8, 15), (-8, 15)]), 'red', 1.6, .6); p.part(p.path([(-8.6, 13), (8.6, 13), (8.6, 18), (-8.6, 18)]), 'gold', .9, .4)
    act(c, V, 'tobin', 0, 1, T, 0, hip=(0, 44 - 7 * min(1, f)), nh=(lerp(14, 26, min(1, f)), lerp(46, 88, min(1, f))), fh=(lerp(-12, 6, min(1, f)), lerp(44, 90, min(1, f))), lean=-3 - 6 * f, head=-10 * min(1, f) if f > .2 else -6, mood='shock' if f > .45 else 'goof' if q > 1.3 else 'smug', look=(.6, .6))
    with big(c) as p:
        for i, (z, d) in enumerate(zip(a, (1, -1))):
            if z < 0: continue
            o = np.array(V.at((-96 + 48 if d > 0 else 100 - 48, 100), 24)); p.glow(*o, 60, (255, 240, 190), np.exp(-9 * z))
            for j, (e, g, h, w) in enumerate(np.random.default_rng(50 + i).uniform(0, 1, (140, 4))):
                s = (1 - np.exp(-3.2 * z)) / 3.2; X = o[0] + d * (140 + 620 * e) * s + 7 * np.sin(6 * z + 9 * h); Y = o[1] - (420 * g - 40) * s + 95 * z * z; r = T * 9 + 6 * w; b = 4.4 * abs(np.cos(r)) + .8; p.fill(p.path([(X - b, Y - 3), (X + b, Y - 3 + np.sin(r)), (X + b, Y + 3), (X - b, Y + 3 - np.sin(r))], 0), ((240, 84, 84), (255, 206, 84), (96, 190, 220), (130, 206, 120), (244, 150, 190))[j % 5])
    shout9(c, 'BOOM!', 350, 250, a[0], 150, (255, 120, 90)); shout9(c, 'BOOM!', 1610, 270, a[1], 170, (255, 206, 84), 6); OA.shake(sum(OA.pulse(q, t, 2.4, 8) for t in P))
def cine9(c, u, q, T):   # the sweeper has seen a thousand fights. This one was cinema
    c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix([.36, .68, .12, 0, -.15] * 3 + [0, 0, 0, 1, 0]))); V = aim(0, 72, 2.75 + .16 * u, 132); garden(c, V, T, 6, .1, 9.); k = ease((q - .15) / .4)
    act(c, V, 'broom9', 0, 1, T, 0, AN.DAY, 0, hip=(0, 44), nh=(lerp(14, 25, k), lerp(50, 84, k)), fh=(lerp(-8, -23, k), lerp(46, 84, k)), lean=-3 * k, head=-7 * k, mood='wise', look=(.4, .3))
    with world(c, V, 0, 0) as p: k > .6 and [p.part(p.tube([(x, 86), (x + 8 * np.sin(np.radians(a)), 87 + 8 * np.cos(np.radians(a)))], (1.9, 1.5)), 'skin', .7, .35) for x, s in ((26, 1), (-24, -1)) for a in (-38 * s, -8 * s, 12 * s, 32 * s, 70 * s)]   # open hands
    c.restore()
    with big(c) as p: [p.fill(p.path([(-60, y), (560, y), (560, y + 60), (-60, y + 60)]), (8, 6, 12)) for y in (-60 + 24 * ease(q / .25), 270 - 24 * ease(q / .25))]
    shout9(c, 'ABSOLUTE CINEMA', 960, 935, q - .6, 150, (255, 255, 255), 0)
