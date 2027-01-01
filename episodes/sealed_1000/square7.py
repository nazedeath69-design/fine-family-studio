# The jubilee square by night, for section 7 of SCRIPT_3.md: lanterns in a ring, the crowd, his stage on the right, his golden statue, the bell tower on the left. Used by jubilee.py and siege.py.
#   square(c, V, T, lit=, grey=, statue_=, tower=, front=, ...)   the whole place behind whoever acts at z = 0. Ground y = 0
#   statue7(c, V, T, x, y, rot, z)   tower7(c, V, T, x, y, rot, z)   alone, at any angle; (x, y) = the middle of the foot, rot = degrees to the left (90 = he lies on his back, head left)
#   aldric7(c, V, x, d, p, T, age=, gold=)   gold paint over grey.   greyed(c, g)   draw people inside it: g 0..1 of their colour is gone.   python3 square7.py out.png = a look at all of it
from feast import *
import fame, reveal as RE, battle_fx as FX
NIGHT7 = (((255, 196, 120), .13), ((84, 60, 130), .18), ((14, 16, 64), .40)); POWER7 = (((255, 226, 130), .26), ((255, 180, 70), .12), ((70, 24, 60), .26)); PL.RIM.update({NIGHT7: (255, 206, 138), POWER7: (255, 236, 150)})
STAT7 = dict(x=150., y=34., rot=0.); SZ, SCALE7 = 104., 2.1   # where he stands at first (on his plinth, this far back); how much bigger than a man
TOW7 = (-262., 128.); STAGE7 = (208., 440., 30., 26., 100.)   # tower: x, z. stage: from, to, height, front z, back z
@contextmanager
def greyed(c, g):
    if g <= .01: yield; return
    L = (.30, .59, .11); m = []
    for i, (k, o) in enumerate(((.74, .02), (.78, .03), (.90, .07))): m += [(1 - g) * (i == j) + g * k * L[j] for j in range(3)] + [0, g * o]
    c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix(m + [0, 0, 0, 1, 0]))); yield; c.restore()
R4 = lambda p, x0, y0, x1, y1: p.path([(x0, y0), (x0, y1), (x1, y1), (x1, y0)], 0)
# ---- what stands still
DARK7 = tuple(hx(z) for z in '0c1030 1c2452 2c3870 4c5c98'.split()); HOUSE7 = [tuple(hx(z) for z in s.split()) for s in ('1c1630 4a3a5c 705470 9c7c8c', '161a38 36406c 545e8c 8490b4', '24142c 5c3450 84506a b47c84')]; ROOF7 = [tuple(hx(z) for z in s.split()) for s in ('100c24 2c2048 4a3468 70588c', '0c1430 1c3058 30507c 5480a8', '1c0c20 481c34 702c44 a05058')]
def houses7(q, W):   # old town houses shoulder to shoulder, people still at the windows
    j = np.random.default_rng(7)
    with world(q, W, 0, 300) as p:
        x = -700.
        for i in range(17):
            w, h, r = j.uniform(70, 104), j.uniform(104, 168), j.uniform(44, 76); m, t = HOUSE7[i % 3], ROOF7[(i * 2 + 1) % 3]; p.part(R4(p, x, -4, x + w, h), m, 6, 1.4)
            p.part(p.path([(x - 6, h - 2), (x + w * .5, h + r), (x + w + 6, h - 2)], 0), t, 7, 1.6); p.stroke([(x, h * .52), (x + w, h * .52)], 2, m[0])
            for a in (.16, .42, .68):
                for b in (.16, .60):
                    k = j.uniform(0, 1); z = R4(p, x + w * a, h * b, x + w * (a + .17), h * (b + .2)); p.fill(z, (255, 196, 96) if k < .62 else (40, 44, 92)); p.stroke(z, 1.8, m[0]); p.stroke([(x + w * (a + .085), h * b), (x + w * (a + .085), h * (b + .2))], 1.2, m[0])
            x += w + 1
def far7(q, W):   # the city climbs the hill behind it: lights, lights, lights
    j = np.random.default_rng(3)
    with world(q, W, 0, 900) as p:
        for h, col in ((430, (22, 28, 76)), (330, (16, 20, 60))):
            X = np.arange(-1500, 1501, 60); Y = [h * (.55 + .45 * np.cos(x / 1500 * 1.3)) + 46 * ((i * 7) % 5) / 5 for i, x in enumerate(X)]; p.fill(p.path([(-1500, -10)] + [z for x, y in zip(X, Y) for z in ((x, y), (x + 30, y + 34), (x + 60, y))] + [(1500, -10)], 0), col); [p.dot(a, b * h * .9 * (.55 + .45 * np.cos(a / 1500 * 1.3)), 3 + 3 * k, (255, 190, 100), .55 + .4 * k) for a, b, k in zip(j.uniform(-1480, 1480, 420), j.uniform(.1, 1, 420), j.uniform(0, 1, 420))]
def plinth7(q, W):
    with world(q, W, STAT7['x'], SZ) as p: p.dot(0, 0, 60, (8, 10, 30), .4, 5); [p.part(p.path([(-a, y0), (-b, y1), (b, y1), (a, y0)], 0), m, 4, 1.2) for a, b, y0, y1, m in ((54, 50, 0, 9, 'stone_'), (42, 38, 9, 27, 'stone_'), (46, 46, 27, 34, 'gold'))]; fame.sign(p, 0, 18, 7, (250, 200, 90))
def stage7(q, W):   # red cloth, gold suns, and behind him one more sun
    a, b, h, z0, z1 = STAGE7
    with world(q, W, a, z1) as p:
        w = b - a; p.part(R4(p, 4, h, w, h + 128), 'wine', 7, 2); [p.stroke([(x, h), (x + 2, h + 126)], 3, M['wine'][0], .6) for x in range(18, int(w), 24)]; fame.sign(p, 86, h + 78, 44, (236, 176, 70)); p.stroke([(0, h + 128), (w, h + 128)], 5, M['gold'][0]); p.stroke([(0, h + 128), (w, h + 128)], 3, M['gold'][2])
        for x in (2, w): p.part(p.tube([(x, 0), (x, h + 140)], (4, 3)), 'gold', 2, .8); p.dot(x, h + 144, 6, M['gold'][2])
    with big(q) as p:
        A_ = lambda x, y, z: W.at((x, y), z); k = W.s * kz(z0); p.part(p.path([A_(a, h, z1), A_(b, h, z1), A_(b, h, z0), A_(a, h, z0)], 0), 'nut', 3, 1); [p.stroke([A_(a, h, z), A_(b, h, z)], .9, M['nut'][0]) for z in (42, 60, 80)]
        p.part(p.path([A_(a, 0, z0), A_(a, h, z0), A_(b, h, z0), A_(b, 0, z0)], 0), 'red', 5 * k, 1); [p.stroke([A_(x, 0, z0), A_(x + 1, h - 3, z0)], 2 * k, M['red'][1], .8) for x in np.arange(a + 10, b, 17)]; p.stroke([A_(a, h - 2, z0), A_(b, h - 2, z0)], 4 * k, M['gold'][0]); p.stroke([A_(a, h - 2, z0), A_(b, h - 2, z0)], 2.6 * k, M['gold'][2]); [fame.sign(p, *A_(x, 13, z0), 8 * k, (250, 200, 90)) for x in np.arange(a + 30, b, 58)]
        for i in range(3): x0, x1, y = a - 14 * (3 - i), a - 14 * (2 - i), 7.5 * (i + 1); f = p.path([A_(x0, 0, z0 + 6), A_(x0, y, z0 + 6), A_(x1, y, z0 + 6), A_(x1, 0, z0 + 6)], 0); p.part(p.path([A_(x0, y, 62), A_(x1, y, 62), A_(x1, y, z0 + 6), A_(x0, y, z0 + 6)], 0), 'stone_', 1, .6, dk=0); p.part(f, 'stone_', 2 * k, .8)   # three steps at its left end
def step7(x): a, h = STAGE7[0], STAGE7[2]; return float(h if x >= a else 7.5 * (int(np.clip((x - a + 42) / 14, -1, 2)) + 1))   # how high the floor is at x for somebody who climbs up at z 34..60
# ---- what can fall
@lru_cache(1)
def bare7():   # the same man of gold without his cape: it breaks off when he falls, nobody under him gets it on the head
    cl = AN.CLOAK.pop('aldric'); fame._statue.cache_clear(); q = fame._statue(); AN.CLOAK['aldric'] = cl; fame._statue.cache_clear(); return q
def statue7(c, V, T, x, y, rot=0., z=0., sh=1, cape=None):   # cape: None = on while he stands or leans, gone from 50 degrees on
    X, Y = V.at((x, y), z); k = V.s * kz(z) * SCALE7
    if sh and y < 60: G = V.at((x - 60 * SCALE7 * np.sin(np.radians(rot)), 0), z); c.save(); c.scale(4, 4); AN.Pen(c, -1, .4).fill(AN.Pen(c, -1).path([(G[0] + (30 + 70 * abs(np.sin(np.radians(rot)))) * k * np.cos(a), G[1] + 7 * k * np.sin(a)) for a in np.linspace(0, 6.28, 20)[:-1]], 1), (8, 8, 30), .42); c.restore()
    c.save(); c.scale(4, 4); c.translate(float(X), float(Y)); c.rotate(-float(rot)); 
    if cape if cape is not None else rot < 50: fame.statue(c, 0, 0, k)
    else: c.saveLayer(None, skia.Paint(ColorFilter=fame.gilt())); c.scale(k / 4, k / 4); c.drawPicture(bare7()); c.restore()
    c.restore()
def tower7(c, V, T, x, y, rot=0., z=0., ring=0.):   # 300 high, about 84 wide. ring = degrees the bell swings
    X, Y = V.at((x, y), z); s = V.s * kz(z); S_ = 'stone_'
    def f(q, W):
        with world(q, W, 0, 0) as p:
            p.part(p.path([(-44, -6), (-40, 14), (40, 14), (44, -6)], 0), S_, 5, 1.6); b = p.part(R4(p, -34, 10, 34, 176), S_, 9, 2); p.clip(b); j = np.random.default_rng(4)
            for r in range(13): [p.stroke([(u, 12 + 13 * r), (u, 25 + 13 * r)], .9, M[S_][0], .7) for u in np.arange(-34 + 9 * (r % 2), 36, 18)]; p.stroke([(-34, 12 + 13 * r), (34, 12 + 13 * r)], .9, M[S_][0], .8)
            p.c.restore()
            for h in (48, 104): g = p.path([(-7, h), (-7, h + 20), (0, h + 28), (7, h + 20), (7, h)], 0); p.fill(g, (255, 190, 92)); p.stroke(g, 2, M[S_][0])
            p.part(p.path([(-42, 174), (-40, 184), (40, 184), (42, 174)], 0), S_, 2, 1); p.fill(R4(p, -32, 184, 32, 234), (24, 16, 44)); q.save(); q.translate(0, 230); q.rotate(float(ring)); p.part(p.path([(-17, -40), (-14, -34), (-11, -16), (-7, -6), (0, -3), (7, -6), (11, -16), (14, -34), (17, -40)], 1), 'gold', 5, 1.4); p.dot(0, -42, 4, M['gold'][1]); q.restore()
            for a in (-34, 34): p.part(R4(p, a - 5, 184, a + 5, 234), S_, 2, 1)
            p.part(p.path([(-42, 232), (-40, 242), (40, 242), (42, 232)], 0), S_, 2, 1); r = p.part(p.path([(-48, 240), (0, 306), (48, 240)], 0), 'red', 8, 2); p.clip(r); [p.stroke([(-50, h), (50, h)], 1.1, M['red'][0], .8) for h in range(250, 306, 9)]; p.c.restore(); fame.sign(p, 0, 314, 11, (250, 204, 96))
    S = next((u for u in STEPS_ if u >= s * .98), STEPS_[-1]); k_ = ('tow7', S, round(float(ring), 0))
    if k_ not in KEEP: u = skia.Surface(int(104 * S * 4), int(340 * S * 4)); q = u.getCanvas(); q.clear(0); W = View(0, 0, S); a, b = W.at((0, 0)); q.translate(-(a - 52 * S) * 4, -(b - 330 * S) * 4); f(q, W); KEEP[k_] = u.makeImageSnapshot()
    KEEP.move_to_end(k_); c.save(); c.scale(4, 4); c.translate(float(X), float(Y)); c.rotate(-float(rot)); c.saveLayer(None, None); c.drawImageRect(KEEP[k_], skia.Rect.MakeLTRB(-52 * s, -330 * s, 52 * s, 10 * s), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); c.drawColor(C4((20, 20, 78), .34), skia.BlendMode.kSrcATop); c.restore(); c.restore()
def stump7(q, W):   # what is left where it stood
    with world(q, W, *TOW7) as p: p.part(p.path([(-44, -4), (-40, 14), (-34, 14), (-33, 40), (-20, 32), (-10, 52), (2, 36), (14, 44), (22, 28), (34, 34), (34, 14), (40, 14), (44, -4)], 0), 'stone_', 6, 1.6)
# ---- the people and the lanterns
N7 = ['mason', 'weaver2', 'lad', 'clerk', 'gran2', 'dyer', 'baker2', 'girl', 'miller', 'weaver', 'clerk2', 'lass', 'mason2', 'gran', 'dyer2', 'lad2', 'baker', 'miller2', 'weaver3', 'girl2', 'clerk3', 'mason3', 'lass2', 'dyer3', 'baker3', 'lad3', 'gran3', 'miller3']
FOLK7 = [(N7[(i * 5 + 3) % 28], -214. + 30.5 * i, 92. + 5 * (i % 2)) for i in range(11)] + [(N7[(i * 9 + 2) % 28], -420. + 33 * i, 150. + 6 * (i % 3)) for i in range(25)] + [(N7[(i * 11 + 6) % 28], -470. + 36 * i, 205.) for i in range(26)]
JOY7, HUSH7, WEAK7 = ('clap', 'up', 'hear', 'wave', 'clap', 'hats', 'point'), ('hear', 'hold', 'hear'), ('carry',)
def folk7(c, V, T, do=JOY7, to=270., mood=None, tone=NIGHT7, gap=None, row=None):   # gap = (from, to): nobody of the first row stands there
    for i in sorted(range(len(FOLK7)), key=lambda i: -FOLK7[i][2]):
        w, x, z = FOLK7[i]
        if row is not None and (i < 11) != (row == 0) or gap and z < 120 and gap[0] < x < gap[1]: continue
        d = 1 if x < to else -1; a = do[(i * 3 + i // 7) % len(do)]; n = int(T * 7.7778 + 5 * i) % 10; n = min(n, 10 - n) // 2 * 2; m = (mood if isinstance(mood, str) else mood[i % len(mood)]) if mood else None
        spr(c, V, x, z, ('f7', w, d, a, n, m, tone), lambda q, W: SR.body(q, W, n / 5.5 + 1.3 * i, w, x, z, d, a, tone, .28, i=i, **({'mood': m} if m else {}), **({'lean': 9, 'head': 14, 'nh': (7, 38), 'fh': (3, 37)} if do is WEAK7 else {})), (-44, 44, 124, -9))
def near7(c, V, T, do=JOY7, tone=NIGHT7, gap=(-120, 150)):   # backs of heads, close to us; only at the sides, so that nobody stands in front of the story
    for i, x in enumerate(np.arange(-330, 400, 44)):
        if gap[0] < x < gap[1]: continue
        w = ('girl', 'lad', 'lass', 'clerk', 'girl2', 'lad2', 'miller')[i % 7]; n = int(T * 7 + 3 * i) % 8; n = min(n, 8 - n); a = do[(i * 2) % len(do)]
        spr(c, V, x, -64, ('b7', w, a, n, x > 0), lambda q, W: SR.body(q, W, n / 5.5 + i, w, x, -64, -1 if x > 0 else 1, a if a != 'point' else 'hear', (((20, 18, 60), .30), ((20, 18, 60), .36), ((8, 8, 40), .5)), .2, yaw=160, i=i), (-44, 44, 124, -9))
WIRE7 = [(-430., 240., 20., 205., 232., 40., 11), (-20., 205., 450., 236., 226., 38., 12), (-300., 176., 210., 168., 120., 30., 11)]   # from x, y, to x, y, how far back, how much it hangs through, how many
LAMP7 = [(x0 + (x1 - x0) * (i + .5) / n, y0 + (y1 - y0) * (i + .5) / n - sag * (1 - (2 * (i + .5) / n - 1) ** 2), z, j) for j, (x0, y0, x1, y1, z, sag, n) in enumerate(WIRE7) for i in range(n)]; RING7 = (20., 52., 330., 150.)   # middle x, z, half width, half depth
GOLDL = ((120, 70, 20), (255, 206, 84), (255, 238, 150), (255, 255, 236))
def lamp7(c, V, T, x, y, z, i, li):   # li 0..1: from red and orange paper to pure gold
    n = int(round(li * 4)); s = int(round(2 * np.sin(T * 1.1 + 1.7 * i)))
    def f(q, W):
        with world(q, W, x, z) as p: o = v2(s * .8, -13); C_ = tuple(mix_(a, b, n / 4) for a, b in zip(PAP[i % 2], GOLDL)); p.stroke([(0, 0), o + (0, 9)], .7, M['wood'][0]); g = p.path([o + v for v in ((-4.4, 8), (-8.6, 4), (-9, -1), (-7.4, -6), (-4, -8.6), (4, -8.6), (7.4, -6), (9, -1), (8.6, 4), (4.4, 8))], 1); p.part(g, C_, 2.4, .9, .9); [p.stroke([o + (-8.6, h), o + (0, h - 1.2), o + (8.6, h)], .4, C_[0], .5) for h in (-4, 0, 4)]; p.part(R4(p, o[0] - 4.4, o[1] + 7.4, o[0] + 4.4, o[1] + 9.6), 'wood', .4, .3, .8); p.stroke([o + (0, -9), o + (-s * .5, -16)], 1.1, M['red'][2])
    k = kz(z); spr(c, View(V.cx, V.cy - y * k, V.s), x, z, ('l7', i % 2, n, s), f, (-14, 14, 4, -34)); X, Y = V.at((x, y - 13), z)
    if -40 < X < 520:
        with big(c) as p: p.glow(X, Y, (34 + 26 * li) * V.s * k, mix_((255, 150, 64), (255, 220, 110), li), .34 + .30 * li)
def ring7(c, V, T, k, w=1., n=90):   # the circle in the floor of the square: k 0..1 how far it has run round; thick light, no thin line
    cx, cz, rx, rz = RING7; O = lambda a, r=1.: (cx + r * rx * np.cos(a), cz + r * rz * np.sin(a))
    with big(c) as p:
        for d in (1, -1):
            for r, w_, off in ((1., 5., 0.), (.62, 3.4, .25)):
                m = int(n / 2 * np.clip((k - off) / (1 - off), 0, 1)); P_ = [O(np.pi * .5 + d * np.pi * i / (n / 2), r) for i in range(m + 1)]
                if m < 2: continue
                up = [V.at((x, 0), z + w_ * w) for x, z in P_]; lo = [V.at((x, 0), z - w_ * w) for x, z in P_]; q = p.path(up + lo[::-1], 0); FX.plus(p, q, (255, 180, 60), .8, 5 * V.s); p.fill(q, (255, 222, 120), .9); p.stroke(up, .8 * V.s, (255, 250, 214), .9)
def rivers7(c, V, T, k, to, n=13):   # gold leaves the people and runs to him over the ground. k 0..1
    if k <= .01: return
    tx, ty, tz = to
    with big(c) as p:
        for i, (w, x, z) in enumerate([FOLK7[j] for j in np.linspace(0, 35, n).astype(int)]):
            if abs(x - tx) < 40: continue
            j = R_(i + 4).uniform(-1, 1, 4); a, m1, m2, b = v2(x, z), v2(x + (tx - x) * .3, z + 24 * j[0] - 34), v2(x + (tx - x) * .68, tz + 20 * j[1] - 10), v2(tx, tz); u = np.linspace(0, min(1., 1.25 * k - .25 * abs(j[2])) if k < 1 else 1., 22)
            if u[-1] <= 0: continue
            L = [a * (1 - q) ** 3 + 3 * m1 * q * (1 - q) ** 2 + 3 * m2 * q * q * (1 - q) + b * q ** 3 for q in u]; H = [ty * sm_(.86, 1., q) for q in u]; W_ = [(1.4 + 4.6 * q) * (1 + .22 * np.sin(q * 17 - T * 7 + i)) * min(1, 6 * (u[-1] - q) + .25) for q in u]
            up = [V.at((z_[0], h), z_[1] + w_) for z_, h, w_ in zip(L, H, W_)]; lo = [V.at((z_[0], h), z_[1] - w_) for z_, h, w_ in zip(L, H, W_)]; q = p.path(up + lo[::-1], 1); FX.plus(p, q, (255, 170, 50), .55, 4 * V.s); p.fill(q, (250, 190, 74), .96); p.fill(p.path([v2(*s) * .7 + v2(*t) * .3 for s, t in zip(up, lo)] + [v2(*s) * .4 + v2(*t) * .6 for s, t in zip(up, lo)][::-1], 1), (255, 236, 150), .95)
            for e in range(4): g = ((T * .55 + e / 4 + i * .13) % 1) * u[-1]; f = int(g / max(u[-1], 1e-6) * 21); X, Y = (v2(*up[f]) + lo[f]) / 2; p.dot(X, Y, 1.5 * V.s, (255, 255, 236))
        for i, (w, x, z) in enumerate(FOLK7[:36]):   # it drips off them like paint
            for e in range(3): g = (T * .8 + e / 3 + i * .37) % 1; X, Y = V.at((x + 9 * np.sin(i * 3 + e * 2), 66 * (1 - g * g)), z - 6); p.fill(p.tube([(X, Y - 3.4 * V.s), (X, Y)], (.2, 1.3 * V.s)), (255, 206, 90), .95 * min(1, 2 * k) * (1 - g ** 6))
def sky7(c, V, T, lit=0.):
    with big(c) as p:
        hz = V.at((0, 0), 1e6)[1]; grad(c, (-60, -60, 540, hz + 6), ('060824', '101a52', '2c2c70', '6a4a80'), [0, .45, .8, 1]); [p.dot((a * 640 - V.cx * .05) % 560 - 40, hz - 300 * b, .4 + .8 * k, (236, 240, 255), .3 + .6 * abs(np.sin(T * (1 + 2 * k) + 9 * a))) for a, b, k in R_(21).uniform(0, 1, (80, 3))]
        g0 = V.at((0, 0), 300)[1]; grad(c, (-60, g0, 540, 340), ('3a3468', '2c2c60', '1c2050'), [0, .4, 1.])
        for a, b, k in R_(8).uniform(0, 1, (90, 3)):   # worn flagstones
            z = -90 + 340 * b; x = -460 + 920 * a; w = 13 + 13 * k; q = [V.at((x - w, 0), z - 6), V.at((x - w + 4, 0), z + 6), V.at((x + w + 2, 0), z + 6), V.at((x + w, 0), z - 6)]; -40 < q[0][0] < 520 and p.fill(p.path(q, 0), (76, 72, 124) if k > .5 else (26, 28, 74), .42)
        lit > 0 and p.glow(*V.at((20, 30), 60), 330 * V.s, (255, 190, 80), .36 * lit)
def square(c, V, T, *, lit=0., grey=0., statue_=STAT7, tower=True, front=False, do=None, mood=None, gap=None, to=(270., 62., 50.), ring=0., mid=None, stat_z=SZ):   # statue_ = None: not here (draw it yourself); to = where the gold runs (x, height, z); mid = draws something between the last rows and the first
    do = do or (WEAK7 if grey > .5 else JOY7); mood = mood or ('tired', 'spent', 'scared') if grey > .5 else mood; sky7(c, V, T, lit); spr(c, V, 0, 900, 'far7', far7, (-1510, 1510, 500, -10)); spr(c, V, 0, 300, 'hou7', houses7, (-720, 820, 250, -8))
    L = lambda j: [lamp7(c, V, T, x, y, z, i, float(np.clip(lit * 1.5 - .5 * abs(x) / 430, 0, 1))) for i, (x, y, z, k) in enumerate(LAMP7) if k == j]
    def wire(j):
        x0, y0, x1, y1, z, sag, n = WIRE7[j]
        with big(c) as p: p.stroke([V.at((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - sag * (1 - (2 * u - 1) ** 2)), z) for u in np.linspace(0, 1, 25)], .7, (30, 22, 50))
        L(j)
    wire(0); wire(1)
    with greyed(c, grey): folk7(c, V, T, do, to[0], mood, gap=gap, row=1)
    if tower: tower7(c, V, T, TOW7[0], 0, 0, TOW7[1], ring)
    else: spr(c, V, *TOW7, 'stump7', lambda q, W: lit_wall(q, W, stump7, .5), (-50, 50, 60, -8))
    spr(c, V, STAT7['x'], SZ, 'pli7', plinth7, (-64, 64, 40, -8))
    if statue_ and statue_.get('rot', 0) < 8: statue7(c, V, T, **statue_, z=stat_z, sh=0)
    mid and mid(); spr(c, V, STAGE7[0], STAGE7[3], 'sta7', stage7, (-50, 250, 190, -40)); wire(2)
    with greyed(c, grey): folk7(c, V, T, do, to[0], mood, gap=gap, row=0)
    lit > 0 and ring7(c, V, T, min(1, lit * 1.1)); rivers7(c, V, T, grey * (lit > 0), to)
    if statue_ and statue_.get('rot', 0) >= 8: statue7(c, V, T, **statue_, z=20.)
    if front:
        with greyed(c, grey): near7(c, V, T, do)   # call it again yourself after your people if they stand at z < 0
# ---- Aldric, a thousand years old under gold paint
PAINT7 = ((92, 50, 20), (206, 146, 50), (250, 206, 96), (255, 244, 186)); ASH7 = tuple(hx(z) for z in '3a3644 8c8896 bcb8c4 e8e6ee'.split()); STEEL7, SKIN7 = M['steel'], ((70, 44, 48), (176, 138, 122), (222, 192, 172), (244, 226, 210))
def lines7(age):   # what the paint does not cover
    def f(p, w, t):
        a = float(np.clip((age - .2) / .5, 0, 1)); col = (126, 84, 78)
        for L in (((-.6, -4.9), (1., -5.7), (2.8, -5.)), ((5.1, -5.), (6.3, -5.6), (7.5, -4.9)), ((-1.2, -5.6), (1., -6.8), (2.4, -6.3)), ((1.6, -5.6), (.9, -7.6), (1.5, -9.)), ((-3.6, -1.6), (-4.4, -.8)), ((-3.6, -2.4), (-4.7, -2.4))): p.stroke(L, .32, col, .85 * a)
        a > .4 and [p.stroke([(x0, y), (x0 + 2.4, y + .5), (x0 + 5, y)], .26, col, .7 * a) for x0, y in ((.6, 4.6), (1.2, 5.8))]
        if age > .75: p.part(p.path([(-5., -2.6), (-4.4, -6.6), (-1.6, -9.6), (2.6, -12.4), (6, -10.6), (7.6, -6.8), (6, -8.6), (3.9, -9), (.6, -7.8), (-2.4, -5.2)], 1), ASH7, .8, .4, .7)   # a beard nobody has shaved off today
    return lambda *z: on_(f)(*(z if len(z) == 12 else z + (None,)))
def aldric7(c, V, x, d, p, T, age=.3, gold=0., z=0., tone=None, **k):   # age 0 = the golden hero, 1 = what is true. gold = how much of the city is in him
    a = float(np.clip(age, 0, 1)); old = M['steel'], M['blond'], M['skin'], M['red']; pn = 1 - .75 * sm_(.6, 1., a); M['steel'] = tuple(mix_(u, v, .62 * pn) for u, v in zip(STEEL7, PAINT7)); M['blond'] = tuple(mix_(u, v, sm_(.1, .9, a)) for u, v in zip(PAINT7, ASH7)); M['skin'] = tuple(mix_(u, v, sm_(.2, 1., a)) for u, v in zip(old[2], SKIN7))
    try:
        if gold > .02:
            with big(c) as q: X, Y = V.at((x, 52), z); q.glow(X, Y, (105 + 8 * np.sin(T * 9)) * V.s * kz(z), (255, 200, 80), .75 * gold)
        p = {**P(), 'wind': .1 + .35 * gold, 'blink': blink(T, 5), **p}; f = p.get('over'); g = lines7(a); p['over'] = (lambda *y: (g(*y), f(*y))) if f else g if a > .22 else None; p['over'] or p.pop('over')
        man(c, V, 'aldric', x, d, p, T, z, tone or (POWER7 if gold > .5 else NIGHT7), **k)
        if gold > .02:
            with big(c) as q:
                for i in range(int(16 * gold)): g_ = (T * .9 + i * .137) % 1; X, Y = V.at((x + 26 * np.sin(i * 2.4 + 2 * g_), 8 + 112 * g_), z); q.dot(X, Y, (1.5 - g_) * 1.5 * V.s, (255, 236, 150), .9 * (1 - g_))
    finally: M['steel'], M['blond'], M['skin'], M['red'] = old
if __name__ == '__main__':
    def pic(f): s = skia.Surface(1920, 1080); c = s.getCanvas(); c.clear(0xff000000); f(c); return Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]).resize((960, 540), Image.LANCZOS)
    import time
    def a(c): V = View(30, 20, .82); square(c, V, 1.); aldric7(c, V, 270, -1, dict(nh=(20, 70), fh=(-16, 66), ang=60, prop=1, mood='grin'), 1., .3)
    def b(c): V = View(30, 20, .82); square(c, V, 2., lit=1, grey=1, tower=False, statue_=None, front=True); statue7(c, V, 2., 70, 66, 90, 0); aldric7(c, V, 110, -1, dict(nh=(20, 70), fh=(-16, 66), ang=60, prop=1, mood='laugh'), 2., .1, 1.)
    def d(c): V = View(-60, 20, 1.5); square(c, V, 2., statue_=dict(x=150, y=34, rot=30)); tower7(c, V, 2., -100, 0, -35, 0); [aldric7(c, V, x, -1, dict(nh=(14, 46), fh=(-6, 44), ang=-20, prop=1, mood='hate'), 2., g) for x, g in ((-60, 0), (10, .5), (70, 1.))]
    t = time.time(); o = Image.new('RGB', (1920, 1080))
    for i, f in enumerate((a, b, d)): o.paste(pic(f), (960 * (i % 2), 540 * (i // 2))); print(round(time.time() - t, 1))
    t = time.time(); pic(a); print('second time', round(time.time() - t, 2)); o.save(sys.argv[1])
