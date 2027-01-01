"""The jokes of the day (director, 1 Jan 2027), with our own people: the sideways dance (36), 6-7 (67), the bird nobody understands (in the snow), aura points. Only the idea of a meme, never its figure, its music or its picture."""
from part5 import *   # stuck(): the sword that waits beside him
from places9 import pal, snow, SN, rnd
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
def bird(c, V, x, T, look=0.):   # ours: a walking snowdrift with a beak, and a little bell round its neck. Nobody knows what it wants
    with world(c, V, x, 30) as p:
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
