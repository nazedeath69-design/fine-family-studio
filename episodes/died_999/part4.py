# Section 4 of SCRIPT.md, "Move twelve": deaths 601 to 998. One duel without a break, all twelve moves, then ONE MORE TIME, the helmet, and the quiet word at last.
#   commands: reel9.py. The duel is one single piece of choreography on the beat of its music (142 a minute); the shots are cameras inside it, so nobody ever jumps.
from reel9 import *
import part3 as PT3
from part3 import kn, tb, K0, KUP, KDN, KLOW, TRY, BALL, KNEE, CHAM, KICK9, LLN, trail, clash, puff, stop, chain9, flatblade, LIT, KIT, THR7
from part2 import sunk, SHADE, hatch
from places9 import woods, roofs, hill, lava, snow, SN
TK = Talk(4); BT = 60 / 142.; says = TK.says
SR.person('tobinh', 'sand', SR.SHORT, SR.MESS, SR.BL_, AN.BUILD['tobin'], dict(AN.WEAR['tobin']), 0, 1); KIT['tobinh'] = dict(under=quilt, over=plate1('tin'), hold=crooked)   # his helmet is somewhere else
AN.MOOD.update(still=(.78, .05, .1, 'line'), still_s=(.72, -.1, .35, 'smile'), wet=(.62, -.9, .35, 'line', 'tear'), wet_t=(.62, -.9, .35, 'small', 'tear'), what=(1.25, -.2, 1.1, 'open'))
CK = [0.]; ZZ = [(1.2, 12.6), (-.6, 9), (2.2, 5.4), (.2, 2.6), (1.8, -1), (-.4, -4.4), (1.4, -8), (0, -13)]
def beak4(p, w, t):   # the raven's helmet with a crack from top to bottom. CK: 0 whole, 1 cracked, 2 = its front has gone
    if CK[0] < 2: beak(p, w, t); n = CK[0] * (len(ZZ) - 1); L = [v2(*ZZ[i]) for i in range(int(n) + 1)] + ([v2(*ZZ[int(n)]) * (1 - n % 1) + v2(*ZZ[int(n) + 1]) * (n % 1)] if n % 1 else []); n > .05 and len(L) > 1 and (p.stroke(L, 1.1, (2, 2, 8)), p.stroke([(a + .5, b) for a, b in L], .4, (224, 232, 255)))
    else: p.c.save(); q = skia.Path(); q.addPoly([skia.Point(*map(float, z)) for z in [(-40, 15)] + ZZ + [(-40, -13)]], True); p.c.clipPath(q, True); beak(p, w, t); p.c.restore(); p.stroke(ZZ[:-1], .9, M['night'][0]); p.stroke([(a - .5, b) for a, b in ZZ[:-1]], .35, M['night'][3])
def front4(p, x, y, r, k=1.38 * .82):   # the half that falls: beak and slit
    c = p.c; c.save(); c.translate(float(x), float(y)); c.rotate(float(r)); c.scale(k, k); q = skia.Path(); q.addPoly([skia.Point(*map(float, z)) for z in [(40, 15)] + ZZ + [(40, -13)]], True); c.clipPath(q, True); beak(AN.Pen(c, -1, .5), 0, 0); c.restore()
KIT['corvin'] = {**KIT['corvin'], 'over': both(pauldron, on2(beak4), chain9)}; KIT['corvin4'] = dict(KIT['corvin'], over=both(pauldron, on2(worn), on2(beak4), chain9))
def cv(c, V, T, x, d=1, z=0., tone=AN.DAY, sh=.5, **q):   # Corvin with half a helmet: his own face under it
    o = KIT['corvin']; KIT['corvin'] = KIT['corvin4']; CK[0] = 2; act(c, V, 'corvin', x, d, T, z, tone, sh, **{**dict(nh=(8, 52), fh=(14, 44)), **q}); KIT['corvin'] = o; CK[0] = 0
# ---- what the Knight does: wind up, strike, follow through. Hips first
K_ = {1: (KUP, dict(KDN, ang=-43, nh=(32, 46), lean=26), dict(KLOW, ang=-40, nh=(31, 44), lean=24)), 2: (dict(K0, hip=(-7, 43), lean=-7, twist=-1., nh=(-20, 62), fh=(20, 60), ang=-150), dict(K0, hip=(13, 41), lean=20, twist=1., nh=(26, 58), fh=(-9, 52), ang=-168, nf=(-20, 0), ff=(18, 0)), None), 3: (dict(K0, **CHAM), dict(K0, **KICK9), dict(K0, **CHAM)),
      4: (dict(K0, hip=(-4, 34), lean=10, twist=-1., nh=(-20, 30), fh=(-10, 34), ang=-176, nf=(-19, 0), ff=(19, 0)), dict(K0, hip=(7, 33), lean=17, twist=1., nh=(30, 27), fh=(23, 31), ang=-5, nf=(-19, 0), ff=(19, 0), head=-8), None), 5: (dict(K0, hip=(-8, 41), lean=-4, twist=-1., nh=(-18, 60), fh=(6, 62), ang=-2, nf=(-16, 0), ff=(11, 0)), dict(K0, hip=(14, 38), lean=17, twist=1., nh=(36, 63), fh=(-14, 54), ang=0, nf=(-22, 0), ff=(22, 0)), None),
      6: (dict(K0, hip=(-6, 42), lean=-3, twist=-1., nh=(-20, 64), fh=(-10, 62), ang=172), dict(K0, hip=(9, 40), lean=8, twist=1., nh=(34, 60), fh=(28, 56), ang=3, nf=(-18, 0), ff=(18, 0)), None), 8: (dict(K0, hip=(-4, 40), lean=8, twist=-1., nh=(-14, 40), fh=(-6, 44), ang=-172), dict(K0, hip=(8, 42), lean=-4, twist=1., nh=(30, 84), fh=(24, 78), ang=48, nf=(-16, 0), ff=(18, 0)), None),
      9: (dict(K0, hip=(3, 42), lean=-4, twist=1., nh=(20, 72), fh=(-10, 58), ang=60), dict(K0, hip=(7, 39), lean=12, twist=-1., nh=(33, 74), fh=(-16, 50), ang=-14, nf=(-20, 0), ff=(20, 0)), None), 10: (KUP, dict(KDN, hip=(6, 34), lean=30, nh=(30, 44), fh=(33, 40), ang=-34), dict(KDN, hip=(6, 34), lean=30, nh=(30, 40), fh=(33, 37), ang=-36))}
def mv(s, k, x, pre=1., hold=.5, dx=10.): w, h, f = K_[k]; f = f or h; return [(s - pre, {**w, 'X': x - dx * .6}), (s - .30, {**w, 'X': x - dx * .5}), (s, {**h, 'X': x}, 1), (s + hold, {**f, 'X': x})]
T_ = dict(side=dict(TRY, hip=(-5, 43), lean=-12, twist=-1., nh=(-12, 58), fh=(18, 62), ang=140), duck=dict(TRY, hip=(-2, 23), lean=34, head=-20, nh=(20, 32), fh=(12, 16), ang=20, nf=(-19, 0), ff=(15, 0)), back=dict(TRY, hip=(3, 33), lean=-58, head=18, nh=(-14, 34), fh=(-24, 24), ang=200, nf=(-10, 0), ff=(17, 0)), hop=dict(TRY, hip=(0, 42), lean=12, nh=(24, 62), fh=(-18, 60), ang=74, nf=(2, 20), ff=(15, 25)),
          slip=dict(TRY, hip=(8, 41), lean=15, twist=.9, nh=(30, 62), fh=(-14, 50), ang=14), low=dict(TRY, hip=(-12, 36), lean=-4, twist=-1., nh=(-20, 48), fh=(22, 60), ang=176, nf=(-20, 0), ff=(14, 0)), cut=dict(TRY, hip=(10, 38), lean=16, twist=1., nh=(35, 60), fh=(-16, 50), ang=14, nf=(-20, 0), ff=(20, 0)), up=dict(TRY, hip=(7, 42), lean=-3, twist=1., nh=(26, 84), fh=(-14, 52), ang=58, nf=(-17, 0), ff=(16, 0)), arch=dict(TRY, hip=(0, 40), lean=-30, head=10, nh=(-10, 66), fh=(-22, 56), ang=150, nf=(-14, 0), ff=(14, 0)), ball={k: v for k, v in BALL.items() if k != 'roll'})
def tv(s, k, x, pre=.55, hold=.55): return [(s - pre, {**TRY, 'X': x - 0.}), (s - .06, {**T_[k], 'X': x}), (s + hold, {**T_[k], 'X': x})]
# ---- beats: 0 they walk, 8 to 37 eleven moves, 40 the first touch, 42 both hands on the sword, 49 to 60 faster, 64 sand, 72 over him, 79 his helmet, 92 move twelve, 108 the answer
HITS = [(8, 1), (11, 2), (14, 3), (17, 4), (20, 5), (22, 6), (24, 1), (27, 8), (29, 9), (32, 10), (36, 6), (37.5, 9)]; FAST = [(49, 6), (50.5, 8), (52, 1), (53.5, 9), (55, 4), (56.5, 1), (60, 5)]
KX = [-100, -92, -86, -78, -70, -62, -56, -50, -44, -38, -34, -38]; FX_ = [-70, -98, -124, -150, -174, -200, -222]
KK = [(0., {**K0, 'nh': (-6, 51), 'fh': (16, 50), 'ang': -132, 'X': -236}), (5.6, {**K0, 'nh': (-6, 51), 'fh': (16, 50), 'ang': -132, 'X': -112})] + [z for (s, k), x in zip(HITS, KX) for z in mv(s, k, x, min(1., .9 if s != 37.5 else .55), .45)] + [(39.3, {**K0, 'X': -40}), (40.0, {**K0, 'lean': -6, 'hip': (-4, 43), 'X': -36}), (41, {**K0, 'X': -34}), (48., {**K0, 'X': -40})] + [z for (s, k), x in zip(FAST, FX_) for z in mv(s, k, x, .6 if s < 60 else 1.3, .35, 10. if s < 60 else -50.)]
KK += [(62.4, {**K0, 'X': -226}), (64., {**K0, 'lean': 8, 'X': -214}), (64.5, {**K0, 'hip': (-7, 42), 'lean': -14, 'fh': (17, 90), 'nh': (-10, 46), 'ang': -120, 'head': -10, 'X': -222}), (66.5, {**K0, 'hip': (-4, 42), 'lean': -6, 'fh': (15, 88), 'nh': (-8, 46), 'ang': -120, 'head': 6, 'X': -218})] + mv(69.5, 6, -206, 1.2, .7) + [(71.4, {**K0, 'X': -204}), (72., {**K0, 'X': -204}), (72.3, {**K0, 'hip': (9, 40), 'lean': 24, 'X': -192}, 1), (74, {**K0, 'X': -190}), (76.5, {**K0, 'head': -8, 'X': -190})] + mv(79, 6, -196, 1.3, 1.1) + [(80.9, {**K0, 'hip': (-8, 39), 'lean': 18, 'X': -186}, 1), (82.5, {**K0, 'hip': (-4, 42), 'lean': 10, 'head': 16, 'X': -184}), (85, {**K0, 'X': -180}), (88., {**KUP, 'X': -180}), (91.7, {**KUP, 'lean': -14, 'hip': (-7, 43), 'X': -180}), (92, {**K_[10][1], 'X': -174}, 1), (99, {**K_[10][2], 'X': -174}), (120, {**K_[10][2], 'X': -174})]
TS = [(8, 'side', 26), (11, 'duck', 30), (14, 'arch', 40), (17, 'hop', 36), (20, 'back', 42), (22, 'duck', 46), (24, 'side', 54), (27, 'arch', 56), (29, 'duck', 58)]
TT = [(0., {**TRY, 'X': 136}), (5.6, {**TRY, 'X': 26})] + [z for s, k, x in TS for z in tv(s, k, x, .55 if s not in (22, 24, 29) else .5, .45)]
TT += [(31.2, {**TRY, 'X': 60}), (31.9, {**T_['side'], 'X': 64}), (32.5, {**T_['side'], 'X': 64}), (33., {**TRY, 'hip': (2, 38), 'X': 40}), (33.9, {**T_['hop'], 'X': -42}), (34.9, {**KNEE, 'X': -136}), (35.4, {**TRY, 'X': -138})] + tv(36, 'duck', -142, .35, .4) + tv(37.5, 'back', -142, .5, .4) + [(38.9, {**T_['low'], 'X': -134}), (39.7, {**T_['low'], 'X': -130}), (40, {**T_['cut'], 'X': -112}, 1), (40.8, {**T_['cut'], 'X': -112}), (42.5, {**TRY, 'X': -140}), (48, {**TRY, 'X': -146})]
TT += [z for s, k, x in ((49, 'duck', -164), (50.5, 'arch', -190), (52, 'side', -216), (53.5, 'duck', -242), (55, 'hop', -264), (56.5, 'side', -292)) for z in tv(s, k, x, .5, .35)] + [(58.8, {**TRY, 'X': -306}), (59.9, {**T_['slip'], 'twist': -1., 'X': -290}), (60.5, {**T_['slip'], 'X': -262}), (61.6, {**TRY, 'X': -190}), (62.6, {**KNEE, 'X': -104}), (63.5, {**T_['low'], 'hip': (-6, 24), 'nh': (-10, 16), 'ang': 196, 'X': -104}), (64., {**T_['cut'], 'hip': (6, 30), 'nh': (30, 34), 'ang': 30, 'X': -100}, 1), (64.9, {**T_['up'], 'X': -100}), (66.2, {**TRY, 'X': -90}),
      (68.2, {**TRY, 'lean': 16, 'nh': (-12, 48), 'fh': (16, 58), 'ang': 190, 'X': 26}), (69.2, {**TRY, 'lean': 16, 'nh': (-12, 48), 'fh': (16, 58), 'ang': 190, 'X': -44}), (70.6, {**T_['hop'], 'nh': (-12, 60), 'ang': 170, 'X': -132}), (71.6, {**T_['ball'], 'nh': (-14, 40), 'ang': 190, 'X': -196}), (72.3, {**T_['cut'], 'nf': (-8, 16), 'ff': (14, 20), 'X': -244}, 1), (73.2, {**KNEE, 'X': -272}), (74.4, {**TRY, 'X': -302}), (76., {**TRY, 'nh': (17, 40), 'fh': (4, 88), 'ang': -40, 'X': -302}), (77., {**TRY, 'nh': (17, 40), 'fh': (-16, 84), 'ang': -40, 'lean': -10, 'X': -302}), (77.4, {**TRY, 'nh': (17, 40), 'fh': (28, 76), 'ang': -40, 'lean': 14, 'X': -298}, 1), (78.6, {**T_['low'], 'hip': (-8, 26), 'lean': 20, 'X': -280}), (79.8, {**T_['low'], 'hip': (-8, 22), 'lean': 26, 'X': -240}), (80.5, {**T_['cut'], 'hip': (10, 27), 'nh': (34, 52), 'X': -184}, 1), (81.6, {**T_['cut'], 'hip': (6, 34), 'X': -110}), (83, {**TRY, 'X': -66}), (84.5, {**TRY, 'X': -62}), (99, {**TRY, 'X': -62}), (120, {**TRY, 'X': -62})]
KK.sort(key=lambda z: z[0]); TT.sort(key=lambda z: z[0])
dk = lambda b: 1 if b < 35. or 62.6 <= b < 75.6 or b >= 81.6 else -1
dt = lambda b: -1 if b < 34. or 61.3 <= b < 73. or b >= 81.4 else 1
if 1: dt = lambda b: -1 if b < 34. or 62. <= b < 67. or 68.2 <= b < 73. or b >= 81.4 else 1   # 67 to 68: he runs to the bench with his back to the Knight
JUMP = [(13.9, 15.4, 24), (16.5, 17.9, 46), (32.9, 34.9, 118), (54.5, 55.9, 46)]
BX4, BW = -60., 104.   # the bench: a plank from the steps, one end on a block. It climbs towards the Knight
def bench_y(x): return float(np.clip((26 - x) / 86., 0, 1)) * 34.
def high(b, x):   # how far his feet are above the sand
    h = sum(4 * z * u * (1 - u) for a, e, z in JUMP for u in ((b - a) / (e - a),) if 0 < u < 1)
    if 68.2 < b <= 69.6: h += bench_y(x)
    if 69.6 < b < 73.1: u = (b - 69.6) / 3.5; h += 32 * (1 - u) + 4 * 128 * u * (1 - u)
    return h
def pose(K, b, d, who):
    p = seq(K, b); X = p.pop('X'); v = (seq(K, b + .06)['X'] - seq(K, b - .06)['X']) / (.12 * BT); w = float(np.clip((abs(v) - 40) / 60, 0, 1))
    if w > 0: g = P2.walk(X * d / (50 * (1.38 if who == 'corvin' else .97)), who); [p.__setitem__(n, tuple(np.array(p.get(n, (0, 0)), float) * (1 - w) + np.array(g[n], float) * w)) for n in ('nf', 'ff')]
    return X, p, v
def kpose(b): return pose(KK, b, dk(b), 'corvin')
def tpose(b):
    x, p, v = pose(TT, b, dt(b), 'tobin'); h = high(b, x); q = seq(TT, b)
    if h > 1: p = {**p, 'nf': q.get('nf', (-10, 0)), 'ff': q.get('ff', (10, 0))} if not 68.2 < b < 69.6 else p; p = up9(p, h)
    return x, p, v, h
def mood4(b):
    for a, m, l in ((-9, 'steady', (.7, .2)), (7.3, 'focus', (.7, .5)), (15.3, 'steady', (.7, .2)), (16.5, 'sure', (.6, -.5)), (18.5, 'steady', (.7, .2)), (19.6, 'wow', (.2, 1.)), (21, 'steady', (.7, .3)), (32.9, 'cheek', (.3, -.9)), (35, 'focus', (.8, .3)), (40, 'heave', (.8, .1)), (41, 'sure', (.8, .2)), (49, 'heave', (.8, .3)), (57.6, 'oops_', (.8, .3)), (61, 'focus', (.8, .1)), (64, 'cheek', (.8, .3)), (66.5, 'heave', (.8, .2)), (73, 'focus', (.8, .2)), (76, 'cheek', (.8, .4)), (78, 'focus', (.8, .3)), (82, 'heave', (.8, .2)), (88, 'wow', (.7, .8))): m9 = (m, l) if b >= a else m9
    return m9
def bench(c, V, T):
    with world(c, V, BX4, 6) as p: p.part(p.path([(-40, 0), (-14, 0), (-14, 30), (-40, 30)]), ST9, 2, .8); p.stroke([(-40, 15), (-14, 15)], .6, ST9[1]); p.part(p.path([(-44, 30), (88, -1), (89, 3), (-44, 35.6)]), 'wood', 1.8, .7); [p.dot(a, 32 - (a + 44) * .234 + .8, 1., M['iron'][1]) for a in (-34, 30, 78)]
def gone(b): return b >= 77.4   # the helmet has left his head
def helm(b):   # its own way: thrown, struck, up into the sky and down into the sand. -> x, y, angle
    if b < 77.4: return None
    if b < 79: u = (b - 77.4) / 1.6; return lerp(-270, -246, u) - 0, lerp(78, 74, u) + 130 * u * (1 - u), 200 * u
    t = (b - 79) * BT; x, y, r = -246 - 190 * t, 74 + 330 * t - 280 * t * t, 200 + 900 * t; tl = (330 + np.sqrt(330 ** 2 + 1120 * 66)) / 560
    return (x, y, r) if t < tl else (-246 - 190 * tl - 14 * (1 - np.exp(-5 * (t - tl))), 8, 200 + 900 * tl + 60 * (1 - np.exp(-5 * (t - tl))))
DAYS = [(7, woods), (15.5, roofs), (21.2, lambda c, V, T, n, *a: hill(c, V, T, n, e=0.)), (28.2, lava), (31, snow), (35.3, arena), (48.1, lambda c, V, T, n, *a: hill(c, V, T, n, e=.8)), (61.2, arena)]   # every camera is another day, and he finds him in another place
def where4(b): return ([arena] + [p for s, p in DAYS if b >= s - .01])[-1]
def bout(c, V, b, T, blur=1.8, joy=.25, who=None):   # everything that is there at beat b
    LIT[0] = 12 if b >= 90 else min(11, 1 + sum(s <= b for s, _ in HITS)) if b < 90 else 12; q = b * BT; pl = where4(b); pl(c, V, T, blur, joy, 9.); 65 < b < 82 and bench(c, V, T)
    if 32 < b < 35.3:
        with big(c) as p: FX.cracks(p, V, 62, min(1., (b - 32) / .3), 62, 5, 0, 0, .5, (SN[0], (120, 146, 190), (190, 212, 236), (255, 255, 255)))
    bs = stop(b, [s for s, _ in HITS + FAST], .085 / BT, .3 / BT); X, kp, _ = kpose(bs); x, tp, v, h = tpose(bs); m, l = mood4(b); r = {}
    if 70.4 < b < 72.2: r['roll'] = -360 * ease((b - 70.4) / 1.8) * 1.
    if 33. < b < 34.9: tp['lean'] = tp.get('lean', 0) + 8
    d_k, d_t = dk(b), dt(b); low_ = any(k == 4 and s - .8 < b < s + .6 for s, k in HITS + FAST)
    if low_: s = next(s for s, k in HITS + FAST if k == 4 and s - .8 < b < s + .6); kp['hold'] = flatblade(lerp(-1, 1, ease((b - s + .25) / .5)) * lerp(1, .3, ease((b - s - .2) / .4)))
    me = lambda: act(c, V, 'tobinh' if gone(b) else 'tobin', x, d_t, T, 0, AN.DAY, .52 * max(.3, 1 - h / 150), **{**dict(ang=46), **tp, **r}, mood=m, look=l, wind=float(np.clip(abs(v) / 260, .1, 1)) + .4 * (h > 4))
    he = lambda: kn(c, V, T, X, d_k, 0., **kp, wind=.3 + .5 * any(-.3 < b - s < .5 for s, _ in HITS + FAST))
    behind = 33. < b < 34.2 or 60.3 < b < 61.8 or 80.3 < b < 81.2
    (me(), he()) if 53. < b < 54 and 0 else (he(), me())
    f = lambda t: kpose(t / BT)[1]; g = lambda t: tpose(t / BT)[1]
    for s, k in HITS + FAST:
        if abs(b - s) < .5:
            kx = kpose(s)[0]; k != 4 and k != 3 and k != 2 and trail(c, V, kx, dk(s), f, q, s * BT); a = (b - s) * BT
            if k == 4 and -.3 < b - s < .4:
                with big(c) as p: w_ = ease((b - s + .25) / .5); A_ = np.linspace(np.pi, np.pi * (1 + w_), 16); O, I = ([V.at((kx + dk(s) * (42 + R_ * np.cos(z)), 26), R_ * .42 * np.sin(z)) for z in A_][-10:][::-1] for R_ in (108, 58)); FX.smear(p, O, I, ((20, 16, 50), (60, 70, 130), (150, 170, 230), (240, 246, 255)), .8)
            if k == 5 and 0 <= a < .16:
                with big(c) as p: FX.streaks(p, q, 0, 12, a=.6)
            k == 1 and clash(c, V, kx + dk(s) * 122, 2, a - .07, 0, 16, 9, int(s), 1); k == 10 and clash(c, V, 62, 4, a, 0, 32, 18, 4, 1); k == 3 and clash(c, V, x, 62, a, 0, 20, 10, 3)
    b >= 32 and b < 36 and (lambda p_: 0)(0)
    if 32 <= b < 35:
        with big(c) as p: FX.chunks(p, V, 62, 4, (b - 32) * BT, 10, 6, 1., 5., (SAND9[0], (150, 96, 80), (222, 172, 124)), dust=0)
    for s, xh, yh, ln in ((40, -46, 96, .4), (72.3, -206, 92, .4), (80.5, -176, 56, .4)):   # the three times the crooked sword arrives
        if abs(b - s) < 1.6: trail(c, V, tpose(s)[0], dt(s), g, q, s * BT, 11, .012, 1., 0, .97, 50, (SAND9[1], SAND9[2], (255, 244, 210), (255, 255, 250))); clash(c, V, xh, yh, (b - s) * BT, -4, 24, 20, int(s))
    for s in (8.2, 11.5, 15.4, 17.9, 22.6, 24.3, 29.5, 34.9, 50.2, 52.3, 53.8, 55.9, 56.8, 61.2, 62.6, 73.2, 81.2): x_ = tpose(s)[0]; puff(c, V, x_, (b - s) * BT / .5, 15, 0, int(s), .4)
    if 64. <= b < 66.4:   # a spade of sand, straight into the slit
        with big(c) as p:
            t = (b - 64) * BT; [p.dot(*V.at((lerp(-136, -196, u) + 14 * (e - .5), lerp(6, 124, u) + 40 * u * (1 - u) + 22 * (g_ - .5) * u - 190 * max(0, t - .24 - .1 * e) ** 2), -3), (1. + 2. * e) * V.s * (1 - .4 * u), SAND9[1 + int(2.9 * g_)], min(1, max(0, 2.4 - 3 * t))) for e, g_ in np.random.default_rng(3).uniform(0, 1, (70, 2)) for u in (float(np.clip((t - .05 * e) / (.20 + .07 * g_), 0, 1)),) if u > 0]; cloud9(p, *V.at((-190, 122), -3), 24 * V.s, (t - .2) / .7, 8, 2, -.3, .1, SAND9)
    H = helm(b)
    if H:
        with world(c, V, H[0], 3) as p: p.c.translate(0, H[1]); p.c.rotate(H[2]); p.c.scale(.8, .8); p.c.translate(0, -8); pot(p, 0., 0.)
        clash(c, V, -246, 78, (b - 79) * BT, -4, 24, 18, 9); puff(c, V, H[0], (b - 79 - 1.34 / BT) * BT / .5, 16, 3, 2)
    OA.shake(sum(OA.pulse(q, s * BT + (.07 if k == 1 else 0), {10: 4.2, 1: 2.2, 3: 2.2}.get(k, 1.1), 7) for s, k in HITS + FAST if s <= b < s + 3) + sum(OA.pulse(q, s * BT, 1.8, 7) for s in (40, 72.3, 79, 80.5) if s <= b < s + 3)); return x, X, h
def cam(z, y=14., mid=.5, dx=0., tilt=0.):   # a camera that goes along with both of them
    def V(b): L = [(.5 - mid) * 0 + mid * tpose(b + e)[0] + (1 - mid) * kpose(b + e)[0] for e in np.linspace(-1.6, 1.6, 9)]; return View(float(np.mean(L)) + dx, y + tilt, z(b) if callable(z) else z)
    return V
def shot4(b0, V, **k):
    def f(c, u, q, T): b = b0 + q / BT; bout(c, V(b), b, T, **k)
    return f
# ---- shots
def crackall(p, x, y, k, a, cr, T, glow=0.): bell(p, x, y, k, a, min(1., cr), T, glow)
C2 = [[(-41, 74), (-31, 63), (-26, 50), (-20, 41), (-23, 30)], [(3, 50), (-6, 47), (-9, 55), (-18, 53)], [(13, 17), (4, 14), (-3, 19), (-12, 13), (-16, 20)], [(34, 74), (28, 62), (29, 54)], [(-20, 41), (-12, 36), (-9, 27), (1, 29)], [(-23, 30), (-17, 21), (-22, 12)]]   # the younger cracks, in the order they come
BELL_ = part1.bell
def bell9(p, x, y, k, a, cr, T, glow=0.):   # cr 0..1 the first crack, 1..2 the others, until hardly anything holds
    BELL_(p, x, y, k, a, min(1., cr), T, glow); e = float(np.clip(cr - 1, 0, 1)) * len(C2); c = p.c; c.save(); c.translate(x, y); c.scale(k, k); c.rotate(a)
    for i, L in enumerate(C2):
        g = float(np.clip(e - i, 0, 1)) * (len(L) - 1)
        if g > .02: n = int(g); P_ = [v2(*z) for z in L[:n + 1]] + ([v2(*L[n]) + (v2(*L[n + 1]) - v2(*L[n])) * (g - n)] if n < len(L) - 1 else []); p.stroke(P_, 1.7, (24, 8, 14), 1, 0); p.stroke([(m + .8, h) for m, h in P_], .45, (255, 232, 160), .9, 0)
    c.restore()
CR9 = lambda n: float(np.clip(1. + (n - 600) / 400., 1, 2))   # how broken it is at death n
def ring4(n, long_=1.6, n0=None):
    f = part1.toll(n, CR9(n0 or n - 1), CR9(n), long_)
    def g(c, u, q, T):
        part1.bell = bell9
        try: f(c, u, q, T)
        finally: part1.bell = BELL_
    return g
ROLL = [601, 634, 671, 702, 748, 783, 821, 856, 889, 917, 942, 963, 979, 990, 997]
def count4(c, u, q, T):   # 601 to 997: the bell hardly stops any more
    n = float(np.clip(q / 1.85, 0, .9999)) * len(ROLL); i = int(n); d = 1.85 / len(ROLL); s = f'#{ROLL[i]}'; NM.KIND[s], NM.PLACE[s] = 'sun', {}; c.clear(C4((9, 5, 16))); c.save(); c.scale(4, 4); rad(c, 240, 150, 300, ('6a3430', '2c1428', '0a0612'), [0, .5, 1.]); c.restore(); NM.NOW[0] = NM.art(s, .34, 9., rows=[str(ROLL[i])], cx=1330, cy=500, size=400, ang=-6 + 2 * np.sin(i * 2.4))
    with big(c) as p: p.glow(160, 130, 200, (255, 180, 90), .35 + .3 * (1 - n % 1)); bell9(p, 160, 44, 2.05, 13 * np.sin(q * 12) * (1 - .3 * u), 1 + (ROLL[i] - 600) / 400., T, .6 * (1 - n % 1)); PL.bokeh(p, T, 0, (255, 200, 120), 24, .6)
    NM.put(c); OA.shake(2.2 * (1 - n % 1)); q > 2.0 and OA.POST.update(white=(q - 2.) / .15)
def nod(c, u, q, T):   # both hands on the sword. It is a compliment
    LIT[0] = 11; k = ease((q - .55) / .45); V = aim(lerp(-34, -30, u), 98, 2.9 + .25 * ease(u), 118); arena(c, V, T, 5, .0, 9.); g = lambda a, b: lerp(a, b, k)
    act(c, View(V.cx, V.cy, V.s), 'tobin', -132, 1, T, -14, AN.DAY, .4, nh=(18, 54), fh=(12, 48), ang=52, mood='hm' if q < .7 else 'wow' if q < 1.6 else 'sure', look=(.9, .3), head=-5) if 0 else None
    kn(c, V, T, -34, -1, 0, nh=(lerp(8, 12, k), lerp(50, 62, k)), fh=(lerp(-9, 19, k), lerp(42, 58, k)), ang=lerp(-110, 62, ease((q - .75) / .5)), lean=2, head=6 * np.exp(-((q - 1.7) / .22) ** 2) * 2, wind=.15); q > .95 and q < 1.3 and OA.shake(.8 * np.exp(-12 * (q - .95)))
def nod2(c, u, q, T): V = aim(-132, 84, 4.7 + .3 * u, 138); arena(c, View(-100, 16, 1.3), T, 7, .0, 9.); act(c, V, 'tobin', -134, 1, T, 0, AN.DAY, 0, nh=(15, 62), fh=(8, 54), ang=78, mood='wow' if q < .35 else 'cheek', look=(.9, .35), head=-5 * ease((q - .3) / .2) + (-5 if q < .3 else 0))
def raises(c, u, q, T):   # the twelfth bell lights up. Sand runs to him from everywhere
    b = 84 + q / BT; LIT[0] = 11 if q < 1.9 else 12; V = aim(-170, 92 + 12 * u, 1.9 + .55 * ease(u), 142); arena(c, V, T, 4, .0, 9., li=1 - .3 * ease(q / 2.)); X, kp, _ = kpose(b); kn(c, V, T, X, 1, 0., (((255, 200, 130), .10), ((20, 14, 50), .18 + .14 * u), ((10, 6, 34), .35)), **kp, wind=.5 + .5 * u)
    with big(c) as p:
        for i, (a, e, g) in enumerate(np.random.default_rng(6).uniform(0, 1, (60, 3))): t = (q * (.5 + .5 * e) + g) % 1; r_ = (1 - t) * 190; an = 6.28 * a + 1.4 * t; p.dot(*V.at((X + 30 + r_ * np.cos(an), 6 + 130 * t * t + 20 * e), 40 * np.sin(an)), (.7 + 1.5 * e) * V.s, SAND9[1 + i % 3], min(1, 3 * t) * ease(q / .6))
        q > 1.9 and p.glow(*V.at((X + 14, 74)), 60 * V.s * np.exp(-3 * (q - 1.9)), (255, 210, 110), .9)
    OA.shake(.3 + 1.1 * u * u)
# ---- the ground stands up
SLABS = [(-96, 26, 34, 78, .04, 70), (-50, 30, 46, 70, .12, 40), (4, 120, 20, 37, .22, 0), (88, 34, 60, 104, .30, 30), (126, 30, 44, 112, .38, -26), (40, 30, 30, 64, .34, 86), (-20, 24, 26, 102, .26, 96)]   # x, length, thickness, angle, when, z
MAT = ((60, 32, 42), (134, 88, 82), (198, 150, 116), (250, 220, 170))
def slab4(c, V, x, L, w, an, k, z, seed=1):   # one piece of the arena, standing
    if k <= 0: return
    with world(c, V, x, z) as p:
        p.c.save(); p.c.clipRect(skia.Rect.MakeLTRB(-400, 0, 400, 500)); p.c.translate(0, -L * .6 * (1 - k)); p.c.rotate(float(an * k)); j = np.random.default_rng(seed).uniform(-3, 3, 8); q = p.path([(-14, -w * .5), (-14, w * .5 + j[0]), (L * .4, w * .5 + 2), (L, w * .5 + j[1] * .6), (L + 4 + j[2], 0), (L - 3, -w * .5 + j[3] * .5), (L * .5, -w * .5 + j[4])], 0); p.part(q, MAT, 4, 1.1); p.clip(q); [p.stroke([(a, -w), (a + j[i], 0), (a - 2, w)], .7, MAT[0], .7, 0) for i, a in enumerate((L * .3, L * .62, L * .85))]; p.stroke([(-14, w * .5 - 2), (L + 4, w * .5 - 1.4)], 2.4, MAT[3], .8, 0); p.c.restore(); p.c.restore()
RAMP = (-2., 190.); SL4 = np.tan(np.radians(34.)); up_y = lambda x: max(0., (x + 2) * SL4)   # the great slab he runs up, towards... the Knight stands left of it
def standing(c, V, T, t, front=0): [slab4(c, V, x, L, w, an, ease((t - t0) / .28) * (1 + .06 * np.sin(12 * (t - t0)) * np.exp(-5 * max(0, t - t0))), z, i + 3) for i, (x, L, w, an, t0, z) in enumerate(SLABS) if (z <= 0) == bool(front)]
def twelve(c, u, q, T):   # down. And the arena breaks along one line, straight at him
    s = .42; a = q - s; b = 92 + a / BT; LIT[0] = 12; V = View(-54 + 8 * ease(a / .6), 18, 1.16 - .06 * ease(a / .5)); arena(c, V, T, 2.2, .0, 9., li=.78); X, kp, _ = kpose(b)
    if a > 0:
        with big(c) as p: FX.cracks(p, V, -70, min(1., a / .1), 96, 7, 0, 0, .7, MAT); cloud9(p, *V.at((-60, 4), 90), 190 * V.s, a / 2.2, 30, 5, .1, .2, SAND9, .4, .15)
    standing(c, V, T, a); kn(c, V, T, X, 1, 0, **kp, wind=.9); act(c, V, 'tobinh', 112 + 14 * ease(a / .3), -1, T, 0, **{**T_['side'], 'nh': (16, 50), 'fh': (10, 46), 'ang': 40, 'lean': -8 * ease(a / .2)}, mood='wow', look=(.6, .8)); standing(c, V, T, a, 1); f = lambda t: kpose(92 + (t - s) / BT)[1]; trail(c, V, X, 1, f, q, s)
    with big(c) as p: a >= 0 and (FX.chunks(p, V, -70, 4, a, 22, 7, 1.3, 7., MAT[:3], dust=0), FX.ring(p, *V.at((-70, 1)), 330 * V.s, a / .7, .2, SAND9))
    OA.shake(OA.pulse(q, s, 6.5, 2.2)); 0 <= a < .42 and OA.big_hit('press', a, *V.at((-70, 10)))
def calm4(c, u, q, T):   # he doesn't hold it too tight
    V = aim(6, 86, 5.0 + .5 * u, 130); arena(c, View(60, 20, 1.2), T, 9, .0, 9., li=.8); sh = ease(q / .8); act(c, V, 'tobinh', 4, -1, T, 0, (((255, 220, 160), .08), ((30, 16, 50), .30 * sh), ((14, 8, 36), .36 * sh)), 0, nh=(15, 58 - 3 * ease((q - .5) / .3)), fh=(4, 40), ang=70 - 24 * ease((q - .5) / .4), mood='wow' if q < .3 else 'still' if q < .8 else 'still_s', look=(.7, .7 - .5 * ease(q / .5)), head=-4, wind=.5)
    with big(c) as p: [p.dot((90 * i + 260 * q * (1 + .3 * (i % 3))) % 560 - 40, (37 * i) % 270 + 20 * q, 1.2 + i % 3, SAND9[1 + i % 3], .8) for i in range(16)]
RUN = dict(TRY, lean=34, nh=(-14, 48), fh=(18, 60), ang=196)
def runs(c, u, q, T):   # up the falling stone
    w = q / (5 * BT); x = lerp(172, -88, w ** .9); y = max(0., (118 - x)) * .47 if x < 118 else 0.; V = View(x - 8 - 30 * u, 14 + .62 * y, 1.5); arena(c, V, T, 2.4, .0, 9., li=.8); LIT[0] = 12; kn(c, V, T, -190, 1, 30, **{**K_[10][2]}, wind=.4)
    for i, (sx, L, wd, an, z, v) in enumerate(((150, 90, 30, 118, 70, 30), (10, 100, 36, 72, 80, -20), (-90, 90, 30, 104, 90, 26), (210, 80, 26, 66, 50, -30))): slab4(c, V, sx, L, wd, an + v * q * .6, 1, z, i + 4)
    with world(c, V, 118, 0) as p: q_ = p.path([(20, -2), (4, 2), (-120, 58), (-236, 114), (-244, 108), (-232, 96), (-150, 30), (-120, -2)], 0); p.part(q_, MAT, 7, 1.3); p.clip(q_); [p.stroke([(a, 120), (a + 10, -10)], .9, MAT[0], .7, 0) for a in (-30, -84, -140, -190)]; p.stroke([(4, .6), (-120, 56), (-236, 112)], 3.4, MAT[3], .9, 0); p.c.restore()
    g = P2.walk((172 - x) / 46., 'tobin'); act(c, V, 'tobinh', x, -1, T, -2, AN.DAY, .2, **up9({**RUN, 'hip': (0, 43), 'nf': (g['nf'][0], g['nf'][1] + .47 * g['nf'][0] * (x < 118)), 'ff': (g['ff'][0], g['ff'][1] + .47 * g['ff'][0] * (x < 118))}, y / .97), mood='focus', look=(.8, .4), wind=1.); [puff(c, V, x + 16 + 22 * i, .15 + .25 * i, 13, -2, i) for i in (0, 1) if y < 1]
    with big(c) as p: FX.chunks(p, V, 40, 60, q, 14, 8, .6, 5., MAT[:3], dust=0); [cloud9(p, *V.at((x + 14 + 20 * i, y - 9 * i)), 12 * V.s, .2 + .22 * i, 5, i, .5, .2, SAND9) for i in range(3)]
    OA.shake(.9)
NAME4 = 'ONE MORE TIME'; NM.KIND[NAME4] = 'sun'; NM.PLACE[NAME4] = dict(rows=['ONE MORE', 'TIME'], at=[(0, -112), (40, 130)], cx=690, cy=520, size=248, ang=-6)
def apex(c, u, q, T):   # the sun behind him, sand hanging in the air, and one long calm line
    c.save(); c.scale(4, 4); rad(c, 352, 96, 340, ('fffbe0', 'ffe4a0', 'f0b070', 'a85c64'), [0, .2, .6, 1.]); p = AN.Pen(c, -1, .5); PL.shafts(p, 352, 96, T, .16, (255, 244, 200)); c.restore(); NM.NOW[0] = NM.art(NAME4, q - .12, 5 * BT + .5, **NM.PLACE[NAME4]) if q > .12 else None; NM.put(c)
    with big(c) as p: [p.dot((e * 560 - 40 - 30 * q * (1 + g)) % 540 - 20, 270 * a + 9 * q * (g - .3), (.7 + 2.2 * g) * (1 + .3 * (i % 2)), SAND9[1 + i % 3], .95) for i, (a, e, g) in enumerate(np.random.default_rng(4).uniform(0, 1, (80, 3)))]
    V = aim(-4 * u, 50, 1.95 + .14 * u, 148); k = ease(q / .9); e = LLN[1][1]; c.save(); c.translate(4 * 104, 0); act(c, V, 'tobinh', 0, -1, T, 0, (((255, 236, 180), .16), ((60, 24, 60), .16), ((40, 16, 50), .36)), 0, **{**e, 'nf': (-16, 12), 'ff': (15, 20), 'nh': (lerp(4, -16, k), lerp(60, 66, k)), 'fh': (lerp(14, 20, k), lerp(66, 58, k)), 'ang': lerp(120, 158, k), 'lean': lerp(-4, -14, k), 'hip': (0, 44)}, mood='still_s', look=(.8, -.5), roll=6 - 10 * u, wind=.9); c.restore(); OA.CAM['float_'] = .5
def answer(c, u, q, T):   # foot, hip, shoulder, arm
    s = .34; a = q - s; LIT[0] = 12; V = View(-120 + 6 * u, 30, 1.62); arena(c, V, T, 2.4, .0, 9., li=.85); [slab4(c, V, x, L, w, an, 1, z, i + 3) for i, (x, L, w, an, z) in enumerate(((-40, 60, 36, 74, 80), (60, 90, 34, 104, 70), (-250, 50, 30, 100, 80)))]
    hk = dict(K_[10][2]); k = ease(a / .25) if a > 0 else 0; kn(c, V, T, -174 - 10 * k, 1, 0, **{**hk, 'lean': lerp(30, 4, k), 'head': lerp(0, -14, k), 'hip': (lerp(6, -4, k), lerp(34, 38, k)), 'nh': (lerp(30, 20, k), 40), 'fh': (lerp(33, 24, k), 37), 'ang': lerp(-36, -50, k)}, wind=.3 + .8 * (0 < a < .4)); f = float(np.clip(q / s, 0, 1)); x = lerp(-20, -104, f) + (-34 * ease(a / .4) if a > 0 else 0); h = lerp(112, 46, f ** 1.3) if a < 0 else 46 * (1 - ease(a / .30)); w0, w1 = LLN[1][1], LLN[3][1]
    p = seq([(0, {**w0, 'nf': (-14, 14), 'ff': (14, 18), 'nh': (-16, 66), 'fh': (20, 58), 'ang': 158}), (s - .12, {**w0, 'nf': (-14, 14), 'ff': (14, 18), 'nh': (-16, 66), 'fh': (20, 58), 'ang': 158}), (s, {**T_['cut'], 'nh': (34, 64), 'ang': 6, 'nf': (-12, 8), 'ff': (18, 6)}, 1), (s + .3, {**T_['cut'], 'hip': (8, 30), 'nh': (32, 36), 'ang': -28}), (9, {**T_['cut'], 'hip': (8, 30), 'nh': (32, 36), 'ang': -28})], q); act(c, V, 'tobinh', x, -1, T, -4, **up9(p, h), mood='heave' if abs(a) < .3 else 'focus', look=(.8, 0), wind=1.)
    trail(c, V, x, -1, lambda t: up9(seq([(0, {'nh': (-16, 66), 'ang': 158}), (s - .12, {'nh': (-16, 66), 'ang': 158}), (s, {'nh': (34, 64), 'ang': 6}, 1), (s + .3, {'nh': (32, 36), 'ang': -28}), (9, {'nh': (32, 36), 'ang': -28})], t) | dict(hip=(0, 0), fh=(0, 0), nf=(0, 0), ff=(0, 0)), h), q, s, 12, .014, 1., -4, .97, 52, (SAND9[1], SAND9[2], (255, 244, 210), (255, 255, 250))); clash(c, V, -148, 106, a, -6, 46, 30, 8); puff(c, V, x, (a - .28) / .5, 24, 0, 5)
    OA.shake(OA.pulse(q, s, 6., 4)); 0 <= a < .85 and OA.big_hit('crack', a, *V.at((-148, 106)))
def splits(c, u, q, T):   # from top to bottom. Nobody breathes
    fall = .95 * 1.; a = q - 1.25; CK[0] = float(np.clip((q - .25) / .8, 0, 1)) if a < 0 else 2; V = aim(8, 109, 6.0 + .5 * u, 128); arena(c, View(-120, 30, 1.3), T, 10, .0, 9., li=.9); LIT[0] = 12; o = dict(nh=(20, 30), fh=(14, 26), lean=6, head=8 - 10 * ease((a - .25) / .9), wind=.05)
    if a < 0: kn(c, V, T, 0, 1, 0, AN.DAY, 0, **o)
    else: cv(c, V, T, 0, 1, 0, AN.DAY, 0, **o, mood='wet', look=(.5, -.7 if a < .7 else .1), blink=1 if .35 < a < .5 else 0)
    CK[0] = 0
    if a >= 0:
        with world(c, V, 12, -3) as p: front4(p, 2 + 30 * a, 108 - 190 * a * a - 6 * a, -110 * a)
    with big(c) as p: 0 <= a < .4 and FX.sparks(p, *V.at((12, 112)), 60, a / .4, 9, 4, cols=SAND9); [p.dot(*V.at((14 + 5 * i, 118 - 90 * t * t - 8 * i)), 1.4, M['night'][2]) for i in range(4) for t in (max(0., q - .4 - .16 * i),) if 0 < t < .8]
    OA.shake(.6 * (.25 < q < 1.05) + OA.pulse(q, 1.25, 1., 8)); OA.CAM['float_'] = .4
def two4(c, V, T, n=5, m='still', mt='wow', tl=(.8, .3), **k): arena(c, V, T, n, .0, 9., li=.95); LIT[0] = 12; slab4(c, V, 86, 70, 34, 100, 1, 90, 5); cv(c, V, T, -34, 1, 0, **{**dict(nh=(21, 47), fh=(16, 44), ang=-84, lean=5), **k}, mood=m); act(c, V, 'tobinh', 44, -1, T, 0, nh=(17, 46), fh=(6, 42), ang=-38, mood=mt, look=tl, lean=-2, head=-5)
def says998(c, u, q, T): two4(c, aim(-22 + 3 * u, 102, 4.4 + .3 * u, 126), T, 7, 'wet_t' if says(0, T) else 'wet', look=(.8, -.35), head=6)
def hears(c, u, q, T): V = aim(40, 84, 4.9 + .2 * u, 138); two4(c, V, T, 8, 'wet', 'wow' if q < .6 else 'hm', (.8, .5))
def word(i, rot, x):   # he has heard it every time: from below, from the sand, the beak right over him
    def f(c, u, q, T):
        c.save(); c.translate(960, 540); c.rotate(rot); c.scale(1.2, 1.2); c.translate(-960, -540); c.save(); c.scale(4, 4); rad(c, x, 40, 330, (('fffbe0', 'ffe6a0', '8ccbe6', '3c7cb4'), ('fff4d0', 'ffc47c', 'd07c64', '6c3c5c'), ('f4fbff', 'c4e4f4', '84b0d4', '4c6ca0'))[i], [0, .2, .6, 1.]); c.restore(); V = aim(0, 106, 4.6 + .5 * u, 118); LIT[0] = (1, 2, 8)[i]; kn(c, V, T, -6, 1, 0, SHADE, 0, lean=10, head=16 + 3 * np.sin(q * 5), nh=(20, 40), fh=(12, 36), wind=.15); c.restore()
        with big(c) as p: X, Y = 318, 150; m = 1 if says(1 + i, T) else .15; [p.stroke([(X + 14 * j + 30 * q, Y - 9 - 3 * j), (X + 6 + 16 * j + 30 * q, Y), (X + 14 * j + 30 * q, Y + 9 + 3 * j)], 2.2, (255, 244, 220), .8 * m) for j in range(3)]
        c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kSaturation, Alphaf=.45)); c.drawColor(C4((128, 128, 128))); c.restore(); c.drawColor(C4((255, 226, 176), .12)); q < .12 and OA.POST.update(white=.7 - 6 * q)
    return f
def almost(c, u, q, T): e = ease((q - TK[4] * .35) / .8); two4(c, aim(2, 88, 2.5 + .22 * u, 134), T, 4, 'wet_t' if says(4, T) else 'kind', 'hm', look=(.8, -.3), head=3, nh=(lerp(21, 12, e), lerp(47, 62, e)), fh=(lerp(16, 20, e), lerp(44, 60, e)), ang=lerp(-84, -294, e))
def readyw(c, u, q, T):   # Ready for what? And there is the sword again, nearly gentle
    e = ease((q - TK[5] - .1) / .3); V = aim(lerp(40, 30, e), 84, lerp(4.7, 3.6, e), 138); arena(c, V, T, 8, .0, 9., li=.95); cv(c, V, T, -50, 1, 0, **{**KUP, 'head': 4}, mood='kind', look=(.8, -.2)) if e > .05 else None; act(c, V, 'tobinh', 44, -1, T, 0, nh=(17, 46 + 14 * (q > .2)), fh=(10, 44 + 12 * (q > .2)), mood='what' if says(5, T) else 'wow' if e < .2 else 'flat_', look=(.8, .4 + .5 * e), lean=3 - 6 * e, head=-5)
W4 = lambda n: n * BT
S4 = [('count', 2.15, count4), ('meet', W4(7), shot4(0, lambda b: View(lerp(-50, -42, b / 7), 14, lerp(.98, 1.34, ease(b / 7))), joy=.9)), ('m123', W4(8.5), shot4(7, cam(lambda b: 1.5 + .05 * np.sin(b), 12, .5))), ('m45', W4(5.7), shot4(15.5, cam(1.62, 10, .55))), ('m678', W4(7), shot4(21.2, cam(1.45, 14, .5))), ('m9', W4(2.8), shot4(28.2, cam(1.9, 4, .55))), ('m10', W4(4.3), shot4(31, lambda b: View(lerp(20, -50, ease((b - 32) / 3)), 19, 1.3))), ('touch4', W4(6.7), shot4(35.3, cam(lambda b: lerp(1.55, 2.1, ease((b - 38) / 2)), 10, .5))),
      ('nod', W4(4.2), nod), ('nod2', W4(2), nod2), ('press', W4(6.2), shot4(48.2, cam(1.45, 12, .5))), ('press2', W4(8.2), shot4(54.4, cam(1.58, 12, .5))), ('sand', W4(4.0), shot4(62.6, cam(lambda b: lerp(1.5, 1.85, ease((b - 63.4) / .8)), 20, .42))), ('bench', W4(8.2), shot4(66.6, lambda b: View(float(np.interp(b, (66.6, 69, 73, 75), (-110, -84, -196, -220))), lerp(14, 34, ease((b - 69) / 1.6)) - 20 * ease((b - 72.4) / 1), 1.36))), ('bait', W4(9.2), shot4(74.8, lambda b: View(float(np.interp(b, (75, 79, 81, 84), (-226, -224, -180, -140))), 14, 1.56))),
      ('raises', W4(7.) - .0, raises), ('twelve', .42 + W4(4), twelve), ('calm4', W4(3.), calm4), ('runs', W4(5.), runs), ('apex', W4(5.2), apex), ('answer', 1.35, answer), ('splits', 3.1, splits), ('says998', TK[0] + .7, says998), ('hears', 1.0, hears), ('w1', max(.75, TK[1] + .25), word(0, -14, 330)), ('w12', max(.75, TK[2] + .25), word(1, 10, 120)), ('w400', max(.9, TK[3] + .25), word(2, -7, 260)), ('almost', TK[4] + .7, almost), ('readyw', TK[5] + .55, readyw), ('b998', 2.2, ring4(998, 2.))]
part1.KEYW.update({'ninety-eight', 'one', 'twelve', 'hundred', 'ready', 'almost', 'what'})
import gore9; B4 = dict(m123=7, m45=15.5, m678=21.2, m9=28.2, m10=31, touch4=35.3, press=48.2, press2=54.4, sand=62.6, bench=66.6, bait=74.8); E4 = {n: [] for n in B4}
for b_, k_, h_, d_, w_ in ((11.06, .6, 60, 1, 0), (14.05, 1.3, 46, 1, 0), (20.05, 1.4, 64, 1, 0), (24.1, .5, 84, 1, 0), (27.1, 1.3, 60, 1, 0), (29.1, 1., 50, 1, 0), (32.1, .8, 30, 1, 0), (40, .5, 92, -1, 1), (50.6, .6, 66, 1, 0), (55.1, .8, 50, 1, 0), (60.1, 1., 66, 1, 0), (72.3, .9, 92, -1, 1), (80.5, 1.2, 56, -1, 1)):   # beat, how much, how high, who: 0 Tobin, 1 the Knight
    n_ = [n for n in B4 if B4[n] <= b_][-1]; E4[n_].append(((b_ - B4[n_]) * BT, (kpose if w_ else tpose)(b_)[0], h_, d_ * (1 if w_ else -dt(b_)), k_))
E4['m10'].append((-3., -60, 0, 1, 1.2)); E4['press2'] += [(-3., -90, 0, 1, .8)]; E4['bench'] += [(-3., -150, 0, 1, .9)]; L4 = {s[0]: s[1] for s in S4}
gore9.dress(S4, {**E4, 'answer': [(.34, -148, 100, -1, 1.8, 'kill')], 'readyw': [(L4['readyw'] - .13, .5, .5, 1, 1, 'splash')]},
    {**{n: {'tobin': l, 'tobinh': l} for n, l in dict(m45=.35, m678=.5, m9=.5, m10=.6, touch4=.6, nod=.6, nod2=.6, press=.7, press2=.8, sand=.9, bench=.9, bait=1., raises=1., twelve=1., calm4=1., runs=1., apex=1., answer=1., splits=1., almost=1., readyw=1.).items()}, 'splits': {'tobinh': 1., 'corvin4': (1.75, .48)}, **{n: {'tobinh': 1., 'corvin4': .48} for n in ('says998', 'hears', 'w1', 'w12', 'w400', 'almost', 'readyw')}})
R4 = Reel(S4, TK, lambda r: [(r.st('says998') + .35, 0), (r.st('w1') + .12, 1), (r.st('w12') + .12, 2), (r.st('w400') + .12, 3), (r.st('almost') + .3, 4), (r.st('readyw') + .1, 5)])
if __name__ == '__main__':
    def mix(w): import mix4; mix4.mix(w, sys.modules['__main__'])
    R4.main(mix)
