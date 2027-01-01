# The wedding (11:40 to 13:20 of SCRIPT_3.md): the yard by lantern light, the bride, the groom, the guests. Shots here start with g_ ; the dance is in dance.py and uses place, bride, groom.
from arrows import *
from collections import OrderedDict
from functools import lru_cache
import temple as TE, street as SR, king as KI
FEAST_ = (((255, 200, 130), .14), ((150, 70, 90), .08), ((30, 24, 90), .28))   # light on the people
SEALS, FL = 5, [0.]   # paper on the broom by the gate; how much firelight there is right now (place sets it, bride and groom take it)
NIGHT6 = TE._yard([r for i, r in enumerate(TE._day("", ('', ''), ("", ""), "('34505c', '46685e', '35544f', '182a3c')", '3c2648 8c5c90 d09cbc f8d8e4', '(30, 50, 66)', 20, 0, lit=1)) if i not in (0, 1, 2, 3, 4, 5, 6, 8)])   # the spring yard by night: blossom on the roof, moon and stars
# ---- pictures that are kept: a guest is drawn eight times and then only shown. Everything that stands still too
STEPS_, KEEP = (.45, .65, .9, 1.3), OrderedDict()
def spr(c, V, x, z, key, f, box):   # f(canvas, View) draws it at (x, 0, z); box = left, right, top, bottom in world units round its foot
    k = V.s * kz(z); S = next((s for s in STEPS_ if s >= k * .98), STEPS_[-1]); X, Y = V.at((x, 0), z); a, b, t, u = box
    if X + b * k < -4 or X + a * k > 484: return
    if (key, S) not in KEEP:
        W = View(x, 0, S / kz(z)); X0, Y0 = W.at((x, 0), z); s_ = skia.Surface(int((b - a) * S * 4) + 2, int((t - u) * S * 4) + 2); q = s_.getCanvas(); q.clear(0); q.translate(-(X0 + a * S) * 4, -(Y0 - t * S) * 4); f(q, W); KEEP[key, S] = s_.makeImageSnapshot()
        while len(KEEP) > 520: KEEP.popitem(last=False)
    KEEP.move_to_end((key, S)); m = KEEP[key, S]; r = 4 * k / (4 * S); L, T_ = (X + a * k) * 4, (Y - t * k) * 4
    c.drawImageRect(m, skia.Rect.MakeXYWH(float(L), float(T_), float(m.width() * r), float(m.height() * r)), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
# ---- forty guests: the town, the students, and more of the town in other good clothes
for j_, n_ in enumerate(SR.FOLK):
    for k_ in (2, 3):
        w_ = dict(AN.WEAR[n_]); a_ = ('rose', 'teal', 'must', 'plum', 'sky2', 'olive', 'lilac', 'jade', 'clay_', 'green')[(j_ * 3 + 4 * k_) % 10]; w_.update(top=a_, skirt=a_, sl=a_ if j_ % 2 else 'cream', col=('cream', 'red', 'must')[(j_ + k_) % 3])
        SR.person(n_ + str(k_), ('dark', 'sand', 'auburn', 'brick', 'grey', 'straw', 'must')[(j_ * 2 + 3 * k_) % 7], *(AN.BACK[n_], AN.FRONT[n_], AN.IRIS[n_]), AN.BUILD[n_], w_, (j_ + k_) % 3, AN.BAG[n_], {'mason': SR.beard('grey'), 'miller': SR.beard('dark')}.get(n_))
ROWS = [(w, x, 92.) for w, x in zip(('gao', 'tik', 'tok', 'bo', 'gran', 'miller', 'pim', 'weaver', 'mason', 'lass', 'baker', 'clerk'), (-86, -116, -146, -178, -210, -240, 86, 114, 144, 174, 204, 234))]
ROWS += [(w, x, 132.) for w, x in zip(('girl', 'weaver2', 'mason2', 'lad', 'clerk2', 'gran2', 'dyer', 'baker2', 'lass2', 'miller2', 'dyer2', 'lad2', 'clerk3', 'girl2'), np.linspace(-268, 268, 14))]
ROWS += [(w, x, 172.) for w, x in zip(('mason3', 'dyer3', 'clerk', 'weaver3', 'baker3', 'miller3', 'gran3', 'mason', 'weaver', 'lad3', 'clerk2', 'miller', 'dyer2', 'baker'), np.linspace(-292, 292, 14))]   # 40
WATCH6, CLAP6 = ('hear', 'clap', 'talk', 'hear', 'clap', 'hear', 'hold'), ('clap',)
def guest(c, V, T, i, do=WATCH6, skip=(), tone=FEAST_, dx=0., mood=None):   # they move on threes, there and back, each in his own time
    w, x, z = ROWS[i]
    if w in skip and i < 12: return
    d = 1 if x < 0 else -1; a = do[(i * 3 + i // 7) % len(do)]; n = int(T * 7.7778 + 5 * i) % 14; n = min(n, 14 - n)
    spr(c, V, x + dx, z, ('g', i, a, n, mood), lambda q, W: SR.body(q, W, n / 8 + 1.3 * i, w, x + dx, z, d, a, tone, .28, i=i, **({'mood': mood} if mood else {})), (-40, 40, 118, -9))
# ---- paper lanterns on two strings, the tables, the gate, the chair
STR_ = [(-330., 172., 330., 172., 150., 34., 13), (-300., 188., 300., 188., 74., 44., 10)]   # from, to, how far back, how much it hangs through, how many
SKY6 = [(x0 + (x1 - x0) * (i + .5) / n, y0 - sag * (1 - (2 * (i + .5) / n - 1) ** 2), z, j, i) for j, (x0, y0, x1, y1, z, sag, n) in enumerate(STR_) for i in range(n)]; ON6 = np.argsort(np.argsort([abs(x) + 60 * j for x, y, z, j, i in SKY6]))   # the middle ones are lit first
PAP = (((96, 36, 24), (240, 146, 66), (255, 206, 118), (255, 244, 200)), ((86, 16, 24), (196, 50, 40), (246, 104, 62), (255, 206, 130))); OUT_ = ((20, 24, 48), (62, 68, 102), (104, 112, 150), (150, 166, 208))
def lantern(c, V, T, x, y, z, i, li=1.):   # li 0..1: how much it burns
    with world(c, V, x, z) as p:
        a = 1.6 * np.sin(T * 1.1 + 1.7 * i); o = v2(a, y - 13); p.stroke([(0, y), o + (0, 9)], .6, M['wood'][0]); L_ = tuple(mix_(u, v, li) for u, v in zip(OUT_, PAP[i % 2])); li > .02 and p.glow(*o, 40, (255, 160, 70), .42 * li)
        q = p.path([o + v for v in ((-4.4, 8), (-8.6, 4), (-9, -1), (-7.4, -6), (-4, -8.6), (4, -8.6), (7.4, -6), (9, -1), (8.6, 4), (4.4, 8))], 1); p.part(q, L_, 2.4, .9, .9); [p.stroke([o + (-8.8 + .5 * abs(h), h), o + (0, h - 1.2), o + (8.8 - .5 * abs(h), h)], .4, L_[0], .55) for h in (-5, -2, 1, 4)]; p.part(p.path([o + (-4.4, 7.4), o + (-4.4, 9.6), o + (4.4, 9.6), o + (4.4, 7.4)], 0), 'wood', .4, .3, .8); p.stroke([o + (0, -9), o + (-.7 * a, -16)], 1.1, M['red'][2 if li > .5 else 1])
def strings(c, V, T, on=1., rows=(0, 1)):   # on = how many of them burn, 0..1
    for j, (x0, y0, x1, y1, z, sag, n) in enumerate(STR_):
        if j not in rows: continue
        with big(c) as p: p.stroke([V.at((x0 + (x1 - x0) * u, y0 - sag * (1 - (2 * u - 1) ** 2)), z) for u in np.linspace(0, 1, 25)], .7, M['wood'][0])
    for m, (x, y, z, j, i) in enumerate(SKY6): j in rows and lantern(c, V, T, x, y, z, i + j, float(np.clip((on * 1.06 * len(SKY6) - ON6[m]) / 1., 0, 1)))
CAKE = ('cream', 'rose', 'must', 'cream', 'bay')
def table_(c, V, T, x0, x1, side):   # long and low, a red cloth on it, and not one bowl without gold
    Q = lambda y, z, a=0: [V.at((x0 - a, y), z), V.at((x1 + a, y), z)]; f, b = Q(27, 56, 2), Q(27, 84, 2); s = V.s * kz(56)
    with big(c) as p:
        g = Q(0, 58); p.fill(p.path([(g[0][0] - 4 * s, g[0][1] + 2 * s), (g[1][0] + 4 * s, g[1][1] + 2 * s), (g[1][0], g[1][1] - 5 * s), (g[0][0], g[0][1] - 5 * s)], 0), (12, 14, 34), .4)
        for x in (x0 + 6, x1 - 6): a, h = V.at((x, 0), 58), V.at((x, 24), 58); p.part(p.path([(a[0] - 3 * s, a[1]), (a[0] - 3 * s, h[1]), (a[0] + 3 * s, h[1]), (a[0] + 3 * s, a[1])], 0), 'wood', 2 * s, .6 * s)
        lo = [V.at((x, 12 + 1.4 * np.sin(x * .16 + .5)), 56) for x in np.linspace(x1 - 4, x0 + 4, 22)]; q = p.path([v2(*f[0]) + (3 * s, 0), v2(*f[1]) - (3 * s, 0)] + lo, 0); p.part(q, 'red', 2.4 * s, .8 * s); p.clip(q); [p.stroke([V.at((x, 27), 56), V.at((x + 1.5, 10), 56)], 1.5 * s, M['red'][1], .7) for x in np.arange(x0 + 14, x1, 21)]; p.stroke([v2(*z) - (0, 2.2 * s) for z in lo], 1.1 * s, M['gold'][2]); p.c.restore()
        p.part(p.path([*b, f[1], f[0]], 0), 'milk', 1.6 * s, .6 * s); p.fill(p.path([V.at((x0 - 2, 27), 74), V.at((x1 + 2, 27), 74), V.at((x1 + 2, 27), 66), V.at((x0 - 2, 27), 66)], 0), M['rose'][2], .8)
    def things(q, W):
        with world(q, W, x0, 64) as p:
            for i, x in enumerate(np.arange(12, x1 - x0 - 6, 19)):
                k = (i + (side > 0) * 2) % 5; y = 26.4 + 1.4 * (i % 2)
                if k == 2: [p.part(p.tube([(x - 7 + 2 * j, y + 1.6 + 3.8 * j), (x + 7 - 2 * j, y + 1.6 + 3.8 * j)], (2.2, 2.2)), CAKE[(i + j) % 5], .8, .4) for j in range(3)]; petal(p, x, y + 13, 1.8, 40, i)
                elif k == 4: p.part(p.path([(x - 3, y), (x + 3, y), (x + 2, y + 2), (x + 1.4, y + 9), (x - 1.4, y + 9), (x - 2, y + 2)], 0), 'cream', 1, .5); p.fill(p.path([(x - 1.2, y + 9.6), (x, y + 14.4), (x + 1.2, y + 9.6)], 1), (255, 220, 130)); p.glow(x, y + 11, 13, (255, 170, 80), .5)
                else: bowl(p, x, y, .72, ('jade', 'sky2', 'milk', 'clay_')[(i * 3 + (side > 0)) % 4], 1, 1., 0, k == 1)
    spr(c, V, x0, 64, ('t', x0), things, (-4, x1 - x0 + 4, 48, 20))
WALL_ = tuple(hx(z) for z in '141a34 3c4668 6a769c 9caacc'.split()); TILE_ = tuple(hx(q) for q in '081420 12303c 1f4c56 4a8a8c'.split()); GX, GZ = 292., 52.   # middle of the gate
def wall_(p, a, b, h=58):   # white wall, blue tiles on top, a little dirty at the foot
    p.part(p.path([(a, 0), (a, h), (b, h), (b, 0)], 0), WALL_, 4, 1); p.fill(p.path([(a, 0), (a, 9)] + [(x, 9 + 3 * np.sin(x * .2)) for x in np.linspace(a, b, 24)] + [(b, 0)], 0), WALL_[1], .8); q = p.path([(a - 4, h - 1), (a + 2, h + 13), (b - 2, h + 13), (b + 4, h - 1)], 0); p.part(q, TILE_, 3, 1); p.clip(q); [p.stroke([(x, h - 2), (x, h + 14)], 1.6, TILE_[0], .8, 0) for x in np.arange(a, b, 8)]; p.c.restore(); p.part(p.tube([(a - 2, h + 13), (b + 2, h + 13)], (2.4, 2.4)), TILE_, 1.2, .6)
def wall6(q, W):
    with world(q, W, -330, GZ) as p: wall_(p, -100, 76)
def wall7(q, W):
    with world(q, W, 420, GZ) as p: wall_(p, -80, 100)
def gate_(q, W):   # two posts, a roof, the dark road behind
    with world(q, W, GX, GZ) as p:
        p.fill(p.path([(-44, 0), (-44, 112), (44, 112), (44, 0)], 0), (34, 52, 104)); [p.fill(p.path([(x + a * w, 26 + b * h) for a, b in ((-1, 0), (-.45, .3), (-.75, .3), (-.3, .6), (-.5, .6), (0, 1), (.5, .6), (.3, .6), (.75, .3), (.45, .3), (1, 0))], 0), (12, 20, 48)) for x, w, h in ((-34, 13, 60), (-13, 11, 74), (12, 10, 56), (34, 12, 70))]; p.fill(p.path([(-44, 0), (-44, 27), (44, 27), (44, 0)], 0), (26, 36, 70)); p.fill(p.path([(-26, 0), (-8, 27), (6, 27), (28, 0)], 0), (48, 60, 100), .8)
        for s in (-1, 1): p.part(p.path([(s * 40, 0), (s * 40, 114), (s * 50, 114), (s * 50, 0)], 0), tuple(hx(z) for z in '160a18 3c1420 7c2230 c4483c'.split()), 3, 1); p.part(p.path([(s * 38, 0), (s * 38, 7), (s * 52, 7), (s * 52, 0)], 0), WALL_, 1.6, .7)
        p.part(p.path([(-60, 100), (-60, 107), (60, 107), (60, 100)], 0), 'wood', 2, .8); r = p.path([(-78, 116), (-60, 128), (-44, 146), (44, 146), (60, 128), (78, 116), (66, 113), (-66, 113)], 0); p.part(r, TILE_, 5, 1.2); p.clip(r); [p.stroke([(x * .8, 148), (x, 112)], 2., TILE_[0], .8, 0) for x in range(-76, 80, 9)]; p.c.restore(); p.part(p.tube([(-46, 146), (46, 146)], (3, 3)), TILE_, 1.6, .7)
        p.part(p.path([(-15, 101), (-15, 113), (15, 113), (15, 101)], 0), 'gold', 1.2, .7); p.dot(0, 107, 3.4, M['clay_'][1])
def bow_(p, x, y, k=1.): [p.part(p.path([(x, y), (x + s * 5 * k, y + 4.4 * k), (x + s * 9 * k, y + 1.4 * k), (x + s * 6 * k, y - 2.4 * k)], 1), 'red', 1 * k, .5 * k) for s in (-1, 1)]; [p.part(p.path([(x, y), (x + a * k, y - 14 * k), (x + (a + 3.4) * k, y - 12 * k)], 0), 'red', .6 * k, .4 * k) for a in (-5, 2)]; p.dot(x, y, 1.8 * k, M['red'][3])
def chair(c, V, x=-206., z=14., tea=0.):   # nobody sits here, and everybody knows who
    def f(q, W):
        with world(q, W, x, z) as p:
            p.dot(2, 0, 22, (10, 12, 34), .4, 4); [p.part(p.tube([(s * 13, 24), (s * 14.6, 0)], (1.9, 1.5)), 'wood', 1.2, .6) for s in (-1, 1)]; [p.part(p.tube([(s * 12, 24), (s * 13, 66)], (1.8, 1.5)), 'wood', 1.2, .6) for s in (-1, 1)]; [p.part(p.path([(-13.6, y), (13.6, y), (13.8, y + h), (-13.8, y + h)], 0), 'wood', 1.6, .6) for y, h in ((56, 7), (42, 5))]; p.part(p.tube([(-14, 10), (14, 10)], (1.1, 1.1)), 'wood', .8, .4)
            p.part(p.path([(-17, 22), (-15.4, 27.4), (15.4, 27.4), (17, 22)], 0), 'red', 2, .8); p.stroke([(-16.6, 23), (16.6, 23)], .9, M['gold'][2]); [petal(p, a, b, 1.6, r, i) for i, (a, b, r) in enumerate(((-11, 27.6, 20), (10, 27.8, -30)))]
    spr(c, V, x, z, 'chair', f, (-24, 24, 72, -6))
    with world(c, V, x, z) as p: KI.cup(p, 0, 26.4, 1.25, 1 if tea > .5 else 0, 0, 1)
def broom_(c, V, n):   # it has the evening off
    def f(q, W):
        with world(q, W, 226, 40) as p: p.dot(4, 0, 12, (10, 12, 34), .4, 3); q.rotate(-9.); PL.broom(p, 1., n); bow_(p, 0, 73, 1.05)
    spr(c, V, 226, 40, ('broom', n), f, (-24, 44, 122, -5))
def place(c, V, T, guests=1, flash=0., on=1., do=WATCH6, skip=(), seals=None, seat=1, tea=1., mood=None, mid=None):   # the whole wedding behind the couple. guests 0 = nobody, 1 = they watch. flash 0..1 = firelight on everything. skip = who of the front row is somewhere else; mid = draws people at z 92, behind the tables
    FL[0] = flash; n = SEALS if seals is None else seals; NIGHT6(c, V, T)
    for x, z in ((-330, 190), (336, 196)): spr(c, V, x, z, ('tree', x), lambda q, W: cherry(q, W, x, z, 1., FEAST_), (-130, 130, 190, -8))
    strings(c, V, T, on, (0,)); G = [i for i in range(40) if i / 40 < guests]
    [guest(c, V, T, i, do, skip, mood=mood) for i in G if i >= 26]; [guest(c, V, T, i, do, skip, mood=mood) for i in G if 12 <= i < 26]
    spr(c, V, -330, GZ, 'wall', wall6, (-106, 84, 80, -2)); spr(c, V, 420, GZ, 'wall2', wall7, (-84, 104, 80, -2))
    [guest(c, V, T, i, do, skip, mood=mood) for i in G if i < 12]; mid and mid(); strings(c, V, T, on, (1,)); table_(c, V, T, -232, -72, -1); table_(c, V, T, 72, 222, 1)
    spr(c, V, GX, GZ, 'gate', gate_, (-84, 84, 152, -3)); broom_(c, V, n); seat and chair(c, V, tea=tea)
    with big(c) as p:
        X, Y = V.at((0, 0), 40); p.glow(X, Y, 190 * V.s, (255, 150, 70), .16 * on); flash > 0 and c.drawRect(skia.Rect.MakeLTRB(-60, -60, 540, 340), skia.Paint(BlendMode=skia.BlendMode.kPlus, Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 270)], [C4((255, 130, 50), .42 * flash), C4((255, 110, 40), .16 * flash)])))
# ---- the two of them
flower = lambda p, x, y, r=2.4: ([petal(p, x + .62 * r * np.cos(w), y + .62 * r * np.sin(w), .72 * r, np.degrees(w), 0) for w in np.linspace(.3, 6.58, 6)[:-1]], p.dot(x, y, .34 * r, M['red'][2]))
CRK = lambda P_, p: (p.stroke(P_, 1.1, (150, 92, 24), 1, 0), p.stroke(P_, .65, (255, 206, 84), 1, 0))   # gold in a crack
def pins(p, w, t):   # her knot of black hair with the two brushes, tonight with gold and blossom
    TE.brushes(p, w, t); [p.stroke(z, .8, M['gold'][2]) or p.dot(*z[-1], 1.3, M['gold'][3]) for z in ([(-7, 12), (-3.4, 19)], [(-10, 12.6), (-10.6, 20)])]; [flower(p, *z) for z in ((-4.2, 13.4, 3.4), (-8.6, 15.8, 2.7), (-1., 10.6, 2.4))]
    for i, x in enumerate((-10.8, -8.8)): a = .8 * np.sin(t * 3 + i) - 2 * w; p.stroke([(x, 6), (x + a, 1 - 2 * i)], .45, M['gold'][1]); p.dot(x + a, .4 - 2 * i, 1., M['red'][2])
def robe(p, nk, U, sd, hc, hu, hs, hip, w, t, k, nh=None):   # white over red. The gold runs through it like through her bowls
    g = lambda a, b: hip + sd * a + U * b + (v2(-.10 * (10 - b) * w, 0) if b < 0 else 0); z = .8 * np.sin(t * 4)
    for P_, F_ in (([g(-6.4, 7), g(-9.4, -4), g(-14 - z, -31), g(-8 - z, -34), g(-2.8, -33), g(-1.6, -8), g(-1, 7)], [[g(-5, 4), g(-7, -8), g(-10 - z, -30)], [g(-3, 3), g(-4, -12), g(-5 - z, -31)]]), ([g(4., 7), g(5.4, -8), g(7.8, -32), g(11, -32.4), g(14.4 + z, -29.6), g(9.4, -5), g(6.4, 7)], [[g(5.6, 3), g(8, -11), g(10.8, -29)]])):
        q = p.path(P_, 0); p.part(q, 'milk', 2.2, .9); p.folds(q, F_, 'milk', 1.1)
    for L in ([(-6.4, 4), (-7.6, -3), (-5.4, -8), (-8.4, -15), (-7.4, -22), (-9.4, -31)], [(-5.4, -8), (-2.4, -12), (-3.4, -18)], [(-8.4, -15), (-11.4, -18)], [(6, 3), (7.4, -6), (6.6, -12), (9.6, -18), (9.4, -24), (11.4, -30)], [(6.6, -12), (10, -12.6)]): CRK([g(*a) for a in L], p)
    q = p.path([g(-6.6, 4), g(-6.8, 11.4), g(6.4, 11.8), g(6.8, 4.4)], 0); p.part(q, 'gold', 1.8, .7); [p.stroke([g(-6.7, b), g(6.6, b + .3)], .8, M['red'][1]) for b in (6., 9.8)]; p.part(p.path([g(1, 5), g(1, 11), g(5.4, 11), g(5.4, 5)], 1), 'red', 1.1, .5); flower(p, *g(3.2, 8), 2.4)
    CRK([g(-4, 24), g(-2.6, 20), g(-4.8, 17), g(-3, 13)], p); p.stroke([nk + sd * 2.6 - U, g(6.6, 19), g(3.4, 12.4)], 1.5, M['red'][2])
def robe_b(p, nk, U, sd, hc, hu, hs, hip, w, t, k, nh=None):   # from behind: the back of it, with the bow
    g = lambda a, b: hip + sd * a + U * b + (v2(-.10 * (10 - b) * w, 0) if b < 0 else 0); q = p.path([g(-6, 7), g(-9.6, -6), g(-14, -32), g(0, -34.4), g(14, -32), g(9.6, -6), g(6, 7)], 0); p.part(q, 'milk', 2.4, .9); p.folds(q, [[g(-3, 4), g(-5, -10), g(-7, -24)], [g(2, 4), g(3, -10), g(3, -25)], [g(5, 3), g(8, -12), g(10, -23)]], 'milk', 1.1)
    for L in ([(-2, 24), (0, 18), (-3, 14)], [(1, 2), (-2, -6), (2, -12), (-1, -19), (1, -26), (-1, -33)], [(-2, -6), (-7, -9), (-8, -16)], [(2, -12), (7, -14), (9, -21)]): CRK([g(*a) for a in L], p)
    p.part(p.path([g(-6.8, 4), g(-7, 11.4), g(7, 11.4), g(6.8, 4)], 0), 'gold', 1.8, .7); [p.part(p.path([g(0, 8), g(s * 6, 13), g(s * 11, 10), g(s * 9.6, 4), g(s * 4, 4.6)], 1), 'red', 1.5, .7) for s in (-1, 1)]; [p.part(p.path([g(0, 7), g(a, -9), g(a + 4, -8)], 0), 'red', 1, .5) for a in (-5, 1.4)]; p.part(p.path([g(-2, 5.4), g(-2, 10.4), g(2, 10.4), g(2, 5.4)], 1), 'red', .9, .5)
SR.person('bride', 'ink_', AN.BACK['runa'], AN.FRONT['runa'], AN.IRIS['runa'], AN.BUILD['runa'], dict(AN.WEAR['runa'], top='milk', skirt='red', sl='milk', hem='gold', col='red', cuff='red', boot='red', ln=37), 1, 0, None)
def tone6(): f = FL[0]; return FEAST_ if f <= 0 else (((255, 190, 110), min(.6, .14 + .34 * f)), ((230, 110, 60), .08 + .14 * f), ((60, 24, 80), .28 - .12 * f))
def bride(c, V, x, d, p, T, z=0., hold=None, **k):   # Runa
    b = 105 < p.get('yaw', 0) % 360 < 255; F = [SR.nape('bride'), on_(pins), robe_b] if b else [robe, on_(pins)]; one_(c, V, 'bride', x, d, dict(p, under=all_(*F, *([hold] if hold else []))), T, z, k.pop('tone', None) or tone6(), k.pop('sh', .36), **k)
def pin_(p, nk, U, sd, *a): flower(p, *(nk - U * 7.4 + sd * 6.2), 3.4)
def groom(c, V, x, d, p, T, z=0., **k):   # Dain
    p = {**P(), 'prop': None, 'cuff': 1, 'wind': .10, 'blink': blink(T, 1), **{a: b for a, b in p.items() if a != 'prop'}}; b = 105 < p.get('yaw', 0) % 360 < 255; u = p.get('under'); p['under'] = u if b else all_(pin_, u) if u else pin_
    man(c, V, 'kaen', x, d, p, T, z, k.pop('tone', None) or tone6(), **k)
# ---- Seris now: grey runs into the red, the fires are out, no hat. hood 1 = up, 2 = up and in the dark, only two red lights
M.update(ash_g=tuple(hx(z) for z in '36303e 857e90 b2acb8 d8d4de'.split()), ash_r=tuple(hx(z) for z in '2a0e18 78302e b4503c dc8460'.split())); AN.MOOD.update(spent=(.56, -.95, .2, 'frown'), spent_t=(.56, -.95, .2, 'small'), plead=(.98, -1.2, .8, 'wave', 'tear'), plead_t=(1., -1.2, .8, 'small', 'tear'), dread=(1.22, -1.05, 1.1, 'wave'), dread_t=(1.22, -1.05, 1.1, 'small'), sob=(0, -1.35, 1.3, 'roar', 'flush'), brave=(.95, -1.1, .9, 'clench', 'flush'), gulp=(1.12, -.7, 1., 'line', 'sweat'), dry=(.72, .35, -.2, 'line'), dry_t=(.72, .35, -.2, 'small'), stern=(.70, 1., -.9, 'line'), stern_t=(.70, 1., -.9, 'small'))
SR.person('seris6', 'ash_r', [((-3, 4), (-15, -24), 4., 3.2, 4), ((-2, 3), (-11, -29), 4.2, 2.6, 4), ((-3, 2), (-6, -26), 3.6, -2., 4), ((0, 0), (-3, -20), 3., 2., 3)], AN.FRONT['seris'], AN.IRIS['seris'], AN.BUILD['seris'], dict(AN.WEAR['seris'], hem='rag', cuff='rag'))
def old_(p, w, t):   # red and grey over the hood, the grey in front, the shadow under her eye
    sw = lambda k, z=0.: -w * k + .22 * k * np.sin(t * 5 + z); AN.locks(p, [((-4, 3), (-14.6, -17), 2.6, 2.6, 2.4), ((-5, 5), (-12, -23), 2.4, 2., 2.6)], 'ash_r', sw); [AN.locks(p, [L], 'ash_g', sw) for L in (((-5, 4), (-13.4, -12), 1.1, 2., 2.4), ((-2.6, 8.6), (-8.2, -14), 1., 1.8, 2.4), ((-.6, 9.), (-5., -5.6), .9, 1.7, 1.), ((4.8, 8.8), (10, -9), .8, -2., 1.5))]; [p.stroke([(x, -4.), (x + 1.5, -4.7), (x + 2.9, -4.1)], .3, (150, 84, 84), .8) for x in (.4, 5.2)]
def fallen(p, nk, U, sd, hc, hu, hs, hip, w, t, k, nh=None):   # the hood lies on her back, the cloak round her shoulders
    g = lambda a, b: nk + sd * a + U * b; q = p.path([g(4, 1), g(-3, 4), g(-9, 7), g(-15, 4), g(-16, -4), g(-10, -9), g(-1, -8), g(6, -5)], 1); p.part(q, 'rag', 2.6, .8); p.folds(q, [[g(-13, 3), g(-9, 0), g(-3, 0)], [g(-13, -5), g(-7, -4), g(2, -4)]], 'rag', 1.3); q = p.path([g(-8, -4), g(-11, -16), g(-13, -30), g(-6, -29), g(-4, -14), g(0, -6)], 1); p.part(q, 'rag', 2.4, .7)
def eyes_(li, *a): SR.ragged(*a[:11]); on_(lambda p, w, t: (p.fill(p.path([(9.4, 9), (4, 12.6), (-3, 10), (-6.4, 3), (-5.4, -6), (-1, -11), (6, -9.4), (10, -2)], 1), (12, 8, 24), .95), li > .02 and [(p.glow(x, .2, 8., (255, 50, 30), li), p.fill(p.path([(x - 2.1, .1), (x, 1.6), (x + 2.1, .6), (x, -1.)], 1), (255, 74, 44), li), p.dot(x, .2, .5, (255, 220, 170), li)) for x in (1.6, 6.8)]))(*a[:11], None)
def seris6(c, V, x, d, p, T, z=0., tone=None, hood=0, lit_=1., **k):
    AN.CLOAK['seris6'] = SR.CL_; p = {**P(), 'wind': .06, 'blink': blink(T, 9), **p, 'prop': None}
    if hood == 2: p['over'] = lambda *a: eyes_(lit_, *a)
    elif hood: p['over'] = lambda *a: SR.ragged(*a[:11])
    else: p['under'] = all_(fallen, on_(old_))
    one_(c, V, 'seris6', x, d, p, T, z, tone or ROAD_, k.pop('sh', .3), **k)
# ---- the road outside: the wedding is a warm hole in the dark
ROAD_ = (((255, 180, 110), .10), ((60, 50, 120), .26), ((12, 14, 56), .46)); CAME_ = (((255, 190, 120), .18), ((90, 60, 120), .20), ((16, 18, 64), .44)); HOOD_ = (((30, 30, 80), .5), ((10, 12, 46), .72), ((4, 6, 24), .84)); PL.RIM.update({ROAD_: (150, 176, 232), CAME_: (255, 196, 120), HOOD_: (96, 120, 196)})
def outside(c, V, T, seals=4, li=1.):
    with big(c) as p:
        hz = V.at((0, 0), 1e6)[1]; grad(c, (-60, -60, 540, hz + 4), ('050820', '0c1640', '1c3468', '3c4c80'), [0, .4, .8, 1]); [p.dot((a * 620 - V.cx * .06) % 540 - 30, 150 * b, .4 + .7 * k, (230, 238, 255), .3 + .6 * abs(np.sin(T * (1 + 2 * k) + 9 * a))) for a, b, k in R_(12).uniform(0, 1, (54, 3))]
        x, y = V.at((0, 60), 200); p.glow(x, y, 210 * V.s, (255, 140, 60), .42 * li); g0 = V.at((0, 0), 120)[1]; grad(c, (-60, g0, 540, 340), ('24365c', '1c2c4c', '0c1430'), [0, .4, 1.])
        w = lambda u, h, z=120: V.at((u, h), z); q = p.path([w(-330, 96), w(-290, 128), w(-270, 146), w(270, 146), w(290, 128), w(330, 96)], 0); p.part(q, tuple(mix_(a, (40, 50, 90), .35) for a in TILE_), 5 * V.s, 1); p.fill(p.path([w(-300, 58), w(-300, 97), w(300, 97), w(300, 58)], 0), (70, 30, 50)); [p.fill(p.path([w(u, 58), w(u, 90), w(u + 34, 90), w(u + 34, 58)], 0), (250, 170, 80), .9) for u in range(-290, 290, 46)]
    for x, z in ((-150, 90), (196, 96)): spr(c, V, x, z, ('tree', x), lambda q, W: lit_wall(q, W, lambda q, W: cherry(q, W, x, z, 1., ROAD_), .7), (-130, 130, 190, -8))
    for i in range(9): lantern(c, V, T, -200 + 50 * i, 112 + 10 * abs(i - 4) / 2, 70, i, li)
    def wall8(q, W):
        with world(q, W, 0, 40) as p: wall_(p, -330, -46); wall_(p, 46, 330)
    def gate8(q, W):
        with world(q, W, 0, 40) as p:
            g = p.path([(-44, 0), (-44, 112), (44, 112), (44, 0)], 0); p.clip(g); p.c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0., 14.), (0., 112.)], [C4(z) for z in ((255, 224, 150), (252, 190, 100), (226, 128, 66), (120, 44, 58))], [0, .35, .7, 1]))); p.fill(p.path([(-44, 0), (-44, 20), (44, 20), (44, 0)], 0), (206, 122, 70)); [(p.part(p.path([(x - r * .5, y + r), (x - r, y), (x - r * .5, y - r), (x + r * .5, y - r), (x + r, y), (x + r * .5, y + r)], 1), PAP[i % 2], 1., .4, .6), p.stroke([(x - r, y), (x + r, y)], .3, PAP[i % 2][0], .6)) for i, (x, y, r) in enumerate(((-28, 80, 5.4), (-9, 74, 5.8), (13, 75, 5.4), (33, 82, 5.)))]
            for x, h, a in ((-34, 34, 0), (-23, 38, 1), (28, 37, 1), (38, 32, 0)): p.fill(p.path([(x - 5, 14), (x - 5.6, h - 10), (x - 2.6, h - 6), (x - 3.4, h - 1), (x, h + 2.4), (x + 3.4, h - 1), (x + 2.6, h - 6), (x + 5.6, h - 10), (x + 5, 14)], 1), (124, 52, 56))
            p.fill(p.path([(-44, 12), (-44, 19), (-14, 19), (-14, 12)], 0), (150, 40, 44)); p.fill(p.path([(18, 12), (18, 19), (44, 19), (44, 12)], 0), (150, 40, 44)); p.c.restore()
            for s in (-1, 1): p.part(p.path([(s * 40, 0), (s * 40, 114), (s * 50, 114), (s * 50, 0)], 0), tuple(hx(z) for z in '120a18 2c1220 5c1c30 a03c40'.split()), 3, 1); p.part(p.path([(s * 38, 0), (s * 38, 7), (s * 52, 7), (s * 52, 0)], 0), WALL_, 1.6, .7)
            p.part(p.path([(-60, 100), (-60, 107), (60, 107), (60, 100)], 0), 'wood', 2, .8, dk=1); r = p.path([(-78, 116), (-60, 128), (-44, 146), (44, 146), (60, 128), (78, 116), (66, 113), (-66, 113)], 0); p.part(r, TILE_, 5, 1.2); p.clip(r); [p.stroke([(x * .8, 148), (x, 112)], 2., TILE_[0], .8, 0) for x in range(-76, 80, 9)]; p.c.restore(); p.part(p.tube([(-46, 146), (46, 146)], (3, 3)), TILE_, 1.6, .7); p.part(p.path([(-15, 101), (-15, 113), (15, 113), (15, 101)], 0), 'gold', 1.2, .7); p.dot(0, 107, 3.4, M['clay_'][1])
    def broom8(q, W):
        with world(q, W, 70, 28) as p: p.dot(-4, 0, 12, (6, 8, 26), .4, 3); q.rotate(9.); PL.broom(p, 1., seals); bow_(p, 0, 73, 1.05)
    spr(c, V, 0, 40, 'wall8', lambda q, W: lit_wall(q, W, wall8), (-336, 336, 80, -2)); spr(c, V, 0, 40, 'gate8', gate8, (-84, 84, 152, -3)); spr(c, V, 70, 28, ('broom8', seals), broom8, (-44, 24, 122, -5))
    with big(c) as p:   # its light on the road
        beam(p, [V.at((-44, 0), 40), V.at((44, 0), 40), V.at((70, 0), -60), V.at((-120, 0), -60)], (255, 160, 80), .34 * li, 9); j = R_(9).uniform(0, 1, (26, 3))
        for a, b, k in j: X, Y = V.at((-300 + 600 * a, 0), -30 + 60 * b); p.dot(X, Y, (2 + 4 * k) * V.s, (14, 22, 48), .6, 1. * V.s)
def lit_wall(q, W, f, k=1.): q.saveLayer(None, None); f(q, W); AN.wash(q, (((40, 50, 110), .30 * k), ((16, 20, 66), .48 * k), ((8, 10, 40), .6 * k)), (0, 0), (0, 700)); q.restore()
def dish(p, x, y, k=1., cake=1):   # a plate with a piece of the wedding cake
    c = p.c; c.save(); c.translate(float(x), float(y)); c.scale(k, k); p.part(p.path([(-10, 1.8), (-5.4, -1.2), (5.4, -1.2), (10, 1.8), (0, 2.8)], 1), 'jade', 1.2, .5); p.stroke([(-9.4, 1.9), (0, 2.8), (9.4, 1.9)], .8, M['gold'][2])
    if cake: p.part(p.path([(-5.4, 2.2), (-5.4, 9.4), (5.6, 7.8), (5.6, 2.2)], 0), 'cream', 1.4, .6); p.stroke([(-5.2, 5.4), (5.4, 4.8)], 1.3, M['rose'][2], 1, 0); p.part(p.path([(-6, 8.4), (-5.6, 11), (0, 10.8), (6, 9), (5.8, 7), (2, 7.8), (-2, 7.6)], 1), 'white', .8, .4); petal(p, -1, 11.6, 2., 30, 0)
    c.restore()
# ---- before the dance
_L82, _L83, _L84 = d_(82), d_(83), d_(84)
COMING = (('gran', 214, .0, 1.), ('pim', 176, .3, 1.7), ('bo', 268, .1, 1.), ('tok', 306, .2, 1.), ('tik', 342, .55, 1.15), ('gao', 384, .35, 1.05))   # who, where he is at the beginning, his step, how fast
def g_lanterns(c, u, q, T):   # evening. One lantern after the other, and the guests are coming
    V = View(lerp(26, 0, ease(u)), 8, lerp(.98, .92, ease(u))); on = sm_(.25, 3.1, q); n = [w for w, *_ in COMING]; place(c, V, T, on=on, skip=n, do=('hear', 'talk', 'hear'), tea=0.)
    for w, x0, f, v in COMING:
        go = 50 * v * q; x = x0 - go; p = {a: b for a, b in walk(go / (50 * (.66 if w in ('pim', 'gran') else 1.)) + f, w).items() if a in ('hip', 'nf', 'ff', 'nh', 'fh', 'lean')}; w == 'gran' and p.update(nh=(16, 46), lean=15); p['nh'] = p['nh'] if w != 'gao' else (10 + 5 * np.sin(T * 9), 100)
        who(c, V, w, x, -1, dict(p, look=(.5, .7 if q < 3 else .1), head=-7 if q < 3 else 0, mood=dict(gran='smile', pim='joy', bo='calm', tok='smile', tik='laugh', gao='joy')[w], blink=blink(T, len(w) + ord(w[0]))), T, 18, FEAST_, hold=SR.stick_ if w == 'gran' else None)
    c.drawRect(skia.Rect.MakeLTRB(-60, -60, 2400, 1400), skia.Paint(BlendMode=skia.BlendMode.kMultiply, Color=C4(mix_((96, 104, 176), (255, 255, 255), on)))); petals(c, T, 20)
def band6(p, k, T):   # one red ribbon round both their hands. k = how far it is wound
    w = .5 * np.sin(T * 2.6); [p.part(p.tube([(x - 1.2, y), (x, 60.6), (x + 1.2, z)], (.5, .75, .5)), 'red', .3, .3, .6) for x, y, z, a in ((-3.4, 56.6, 64.2, .2), (-.8, 56., 64.8, .4), (1.8, 56., 64.8, .6), (4.2, 56.6, 64.2, .8)) if k > a]
    if k > .3: [p.part(p.path([(x, 56.6), (x + s * 1.4 + w, 49), (x + s * 3 + 2 * w, y), (x + s * 3 + .9 + 2 * w, y + 1.5), (x + s * 3 + 2. + 2 * w, y + .4), (x + s * 1.4 + 1.6 + w, 49), (x + 1.1, 56.4)], 0), 'red', .5, .3, .6) for x, s, y in ((-.8, -1, 39.), (.6, 1, 42.))]
def g_vows(c, u, q, T):   # he has fought dragons
    V = aim(0, 63, 2.35 + .28 * ease(u), 142)
    with soft(c, 5): place(c, V, T, do=('hear', 'hold', 'hear'), tea=0.)
    sq_ = sm_(2.0, 2.25, q); tr = .45 * np.sin(q * 41) * (1 - sq_); g = q < 1.9; b_ = q >= 2.9
    groom(c, V, -17.6, 1, dict(P(), nh=(16.6 + tr, 59.4 + .5 * tr), fh=(17.6 + tr, 57), nf=(-7, 0), ff=(7, 0), lean=1 - 2 * (1 - sq_), head=lerp(-5, 2, sm_(2.7, 3.1, q)), mood='gulp' if g else 'shock' if q < 2.5 else 'relief' if q < 3. else 'smile', look=((.9, .1) if q < .6 else (-.5, .8) if q < 1.1 else (.4, -.9) if q < 1.6 else (.9, .1)), blink=any(0 < q - a < .1 for a in (.5, .75, 1.6))), T, 0)
    bride(c, V, 17.6, -1, dict(P(), prop=None, nh=(17.4, 61), fh=(18, 58), nf=(-7, 0), ff=(7, 0), lean=2 + 1.5 * sq_, head=3 * np.sin(np.pi * np.clip((q - 1.7) / 1.2, 0, 1)), mood='calm' if q < .9 else 'smile' if q < 2.3 else 'glad', look=(.8, .25), blink=blink(T, 6)), T, 0)
    with world(c, V) as p: band6(p, 1., T)
    petals(c, T, 22)
def g_gao(c, u, q, T):   # and somebody has to cry
    B = .95; f = q - B; hv = abs(np.sin(q * 8.5)) if f > 0 else 0; V = View(-124, 23 + 1.2 * hv, 2.5 + .36 * ease(u)); X = -128
    def them():
        hd = []
        d_g = dict(P(), prop=None, nf=(-8, 0), ff=(8, 0), nh=(8, 47), fh=(2, 44), lean=2, head=4, mood='brave', look=(.8, .1)) if f < 0 else dict(P(), prop=None, nf=(-8, 0), ff=(8, 0), nh=(12, 52 + 3 * hv), fh=(-2, 50 + 3 * hv), lean=-6 + 5 * hv, head=-17 + 6 * hv, mood='sob', look=(.5, .8))
        crew = lambda w, x, d, **k: who(c, V, w, x, d, {**P(), 'prop': None, 'nf': (-7, 0), 'ff': (7, 0), 'blink': blink(T, ord(w[0]) + len(w)), **k}, T, 92, FEAST_, hold=k.pop('hold', None))
        k = ease((q - B - .35) / .3); crew('tok', X - 62, 1, nh=(14, 44), fh=(4, 42), mood='smile' if f < 0 else 'worry' if f < .8 else 'mask', look=(.8, .1), head=-2)
        crew('tik', X - 34, 1, nh=tuple(lerp(v2(3, 42), v2(17, 72), k)), fh=tuple(lerp(v2(6, 42), v2(21, 70), k)), lean=4 * k, mood='smile' if f < .1 else 'focus', look=(.8, .4), head=-6 * k)
        crew('bo', X + 38, -1, nh=tuple(lerp(v2(6, 44), v2(27, 71), sm_(0, .3, f))), fh=(4, 44), lean=5 * sm_(0, .3, f), mood='calm' if f < 0 else 'tired', look=(.8, .1), head=2, blink=(f > .5 and (q * 2.1) % 1 < .16)); who(c, V, 'gao', X, 1, d_g, T, 92, FEAST_, hold=lambda p, nk, U, sd, hc, hu, hs, *a: hd.append([(v2(*hc) + k_ * hs + .8 * hu) * AN.BUILD['gao'][0] for k_ in (2.6, 5.6)]))
        with world(c, V, X, 92) as p:
            if k > 0: bowl(p, lerp(-28, -17.6, k), lerp(40, 66, k), .66, 'jade', 1, 1.)
            if f > .08:
                e = min(1., (f - .08) / .3)
                for a, land, top in zip(hd[-1], ((-17.6, 72), (31, 62)), (12, 9)):
                    b = v2(*land); L = [a + (b - a) * z + (0, 4 * top * z * (1 - z)) for z in np.linspace(0, e, 12)]; p.fill(p.tube(L, np.linspace(.9, 2., 12)), (70, 120, 190)); p.fill(p.tube(L, np.linspace(.5, 1.5, 12)), (164, 218, 255)); [p.dot(*(a + (b - a) * z + (0, 4 * top * z * (1 - z) + .3)), .5, (255, 255, 255)) for z in ((q * 1.9 + g) % 1 for g in (0, .3, .62)) if z < e]
                    e >= 1 and [p.dot(b[0] + 7 * (z - .1) * h, b[1] + 1 + 9 * z - 16 * z * z, .8, (190, 230, 255)) for h, z in ((-1, (q * 3) % 1), (1, (q * 3 + .5) % 1))]
    place(c, V, T, do=('hear', 'talk', 'hear'), skip=('gao', 'tik', 'tok', 'bo'), mid=them, tea=0.); petals(c, T, 14)
POUR = (1.75, 2.75)   # when the tea runs
def g_chair(c, u, q, T):   # nobody told her to
    V = aim(-150, 50, 1.86 + .10 * ease(u), 146); place(c, V, T, do=('hear', 'hold', 'hear'), skip=('gao',), tea=sm_(POUR[0] + .1, POUR[1], q)); w = ease(q / 1.15); x = lerp(-128, -181.4, w); g = sm_(1.2, 1.6, q) * (1 - sm_(POUR[1] + .05, POUR[1] + .4, q)); rot = 32 * sm_(1.5, POUR[0], q) * (1 - sm_(POUR[1] - .05, POUR[1] + .2, q)); H = .61
    nod = np.sin(np.pi * np.clip((q - 3.5) / .8, 0, 1)); groom(c, V, -88, -1, dict(P(), nh=(7, 42), fh=(-2, 41), nf=(-7, 0), ff=(7, 0), lean=2 + 3 * nod, head=2 + 13 * nod, mood='calm' if q < 1.9 else 'soft' if 3.55 < q < 4.1 else 'still', look=(.9, -.2) if q > 1.2 else (.5, .4), blink=blink(T, 1)), T, 4)
    st = {a: b for a, b in walk(max(0, -128 - x) / 31., 'pim').items() if a in ('hip', 'nf', 'ff')} if w < .99 else dict(hip=(0, 45 + 1.5 * g), nf=(-6, 0), ff=(6, 0)); h = v2(lerp(20, 27, g), lerp(56, 81, g)); bow = sm_(3.2, 3.5, q) * (1 - sm_(3.9, 4.3, q)); h = h - (2 * bow, 6 * bow); hw = v2(x - H * h[0], H * h[1])
    with world(c, V, 0, 13) as p: KI.kettle(p, hw[0] - 1, hw[1] - 2.2, .62, rot)
    who(c, V, 'pim', x, -1, dict(P(), prop=None, **st, nh=tuple(h), fh=(h[0] + 2, h[1] - 3), lean=2 + 12 * bow, head=4 + 8 * bow - 4 * g, mood='focus' if q < 2.9 else 'smile', look=(.7, -.6) if q < 3.2 else (.7, -.2), blink=blink(T, 3) or 3.3 < q < 3.9), T, 13, FEAST_)
    with world(c, V, 0, 13) as p:
        a = np.radians(rot); k = .62; tip = v2(hw[0] - 1, hw[1] - 2.2) + v2(-17 * k * np.cos(a) + 4 * k * np.sin(a), -17 * k * np.sin(a) - 4 * k * np.cos(a)); POUR[0] < q < POUR[1] and stream(p, tip, (-206, 37), T, .8); q > POUR[0] + .4 and steam(p, -206, 39, T, .8 * sm_(POUR[0] + .4, POUR[1] + .4, q), 22)
    petals(c, T, 18)
def g_drum(c, u, q, T):   # music. He can stand on one leg on a roof, but this
    k = ease((q - .35) / 1.9); go = 56 * k; pn = ease((q - 2.75) / .75); V = aim(lerp(lerp(66, 8, k), 286, pn), lerp(58, 56, pn), lerp(1.5, 1.72, pn) + .62 * sm_(3.5, 4.9, q), 142); place(c, V, T, do=CLAP6); on = ease((q - 3.75) / .15)
    seris6(c, V, GX + 2, -1, dict(hip=(0, 45), nf=(-6, 0), ff=(6, 0), nh=(6, 40), fh=(0, 40), lean=2, head=5, wind=.12), T, 46, HOOD_, 2, on)
    w = walk(-go / 48, 'runa'); m = 0 < q - .35 < 1.9; hy = 58 + 1.5 * np.sin(q * 5); xb, xg = 44 - go, 84 - go; g = walk(go / 48, 'kaen'); leg = lambda w_: {a: w_[a] for a in ('hip', 'nf', 'ff')} if m else dict(hip=(0, 45), nf=(-7, 0), ff=(7, 0)); pull = sm_(.1, .4, q) * (1 - sm_(2., 2.4, q))
    groom(c, V, xg, -1, dict(P(), **leg(g), nh=(20, hy + 2), fh=(20, hy - 1), lean=-7 * pull, head=-4 * pull, mood='gulp' if q < 1.4 else 'mask' if q < 2.3 else 'gulp', look=(.8, -.9) if .7 < q < 1.6 else (.9, 0), wind=.1, blink=blink(T, 1)), T, 0)
    bride(c, V, xb, 1, dict(P(), prop=None, **leg(w), nh=(20.6, hy + 2.6), fh=(21, hy), lean=-9 * pull, head=-3, mood='laugh' if .4 < q < 1.3 else 'joy', look=(.8, .1), wind=.12), T, 0); petals(c, T, 22)
# ---- at the gate, after the dance
SX, DX_ = -90., -25.; KN_ = dict(hip=(0, 18), nf=(-15, 1), ff=(-11, 1), lean=6, nh=(13, 24), fh=(17, 23))
def smoke6(p, x, y, T, a=1.): [p.fill(p.tube([(x + e + (.5 + z * .10) * np.sin(T * 1.6 + e + z * .10), y + z) for z in (0, 7, 14, 22)], (.5, 1.1, 1., .2)), (150, 156, 190), .5 * a) for e in (-1, 3)]
def dain6(c, V, T, x, p, z=0., plate=1, **k):   # from the feast to her; what he carries is cake
    p = dict(P(), **p); groom(c, V, x, -1, p, T, z, tone=CAME_, **k)
    if plate:
        with world(c, V, x, z) as q: h = p['nh']; dish(q, -(h[0] + 5) * 1.02, (h[1] + 2.6) * 1.02 - .4, .9)
def gate_knee(c, u, q, T):   # outside it is dark, and the music is far away
    V = aim(lerp(-22, -40, ease(u)), 58, 1.42 + .12 * ease(u), 142); outside(c, V, T); k = ease(q / 1.9); x, z = lerp(8, DX_, k), lerp(34, 0, k); go = 52 * k
    dain6(c, V, T, x, dict({a: b for a, b in walk(go / 50, 'kaen').items() if a in ('hip', 'nf', 'ff', 'fh')} if k < .99 else dict(nf=(-7, 0), ff=(7, 0), fh=(-3, 40)), nh=(17, 50), lean=2, head=6, mood='still', look=(.8, -.4)), z)
    seris6(c, V, SX, 1, dict(KN_, lean=14, head=18, mood='spent', look=(.4, -1), blink=0), T)
    with world(c, V, SX) as p: smoke6(p, 14, 28, T, 1); smoke6(p, 18, 26, T + 2, .7)
    petals(c, T, 9)
def two6(c, V, T, sp, dp, z=0., **k): outside(c, V, T); dain6(c, V, T, DX_, dp, **k); seris6(c, V, SX, 1, dict(KN_, **{}) | sp, T)
P82 = .35; F82 = lambda q: (q - P82) / _L82
def gate_circle(c, u, q, T):   # SERIS: I drew the circle. I've drawn it in my sleep every night since
    V = aim(-58, 50, 2.1 + .16 * ease(u), 146); t = talk_(82, T); f = F82(q); two6(c, V, T, dict(lean=12 - 2 * u, head=15 if f < .24 else 11, mood='spent_t' if t else 'spent', look=(.3, -1) if f < .5 else (-.2, -.7)), dict(nf=(-7, 0), ff=(7, 0), nh=(17, 50), fh=(-3, 40), lean=2, head=9, mood='still', look=(.8, -.5), blink=blink(T, 1)))
    with world(c, V, SX) as p: smoke6(p, 14, 28, T, 1 - .5 * u)
    petals(c, T, 8)
def gate_why(c, u, q, T):   # SERIS: Why aren't you angry?
    V = aim(SX + 9, 43, 3.7 + .2 * ease(u), 138); t = talk_(82, T); k = ease(q / .35)
    with soft(c, 6): outside(c, V, T)
    seris6(c, V, SX, 1, dict(KN_, lean=10 - 5 * k, head=lerp(11, -13, k), mood='plead_t' if t else 'plead', look=(.7, .8)), T); petals(c, T, 8)
P83 = .55
def gate_cake(c, u, q, T):   # DAIN: I am. It's also my wedding
    V = aim(-58, 50, 2.12, 146); t = talk_(83, T); f = (q - P83) / _L83; kn = sm_(P83 + .45 * _L83, P83 + .45 * _L83 + .6, q); gv = sm_(P83 + _L83 + .1, P83 + _L83 + .45, q); L2 = lambda a, b, k=kn: tuple(lerp(v2(*a), v2(*b), k)); outside(c, V, T)
    dp = dict(hip=L2((0, 45), (0, 22)), nf=L2((-7, 0), (12, 0)), ff=L2((7, 0), (-17, 1)), nh=L2(L2((17, 50), (24, 36)), (12, 30), gv), fh=L2((-3, 40), (2, 27)), lean=2 + 6 * kn, head=9 - 4 * kn, mood=('stern_t' if t else 'stern') if f < .42 else 'dry_t' if t else 'dry', look=(.8, -.5) if kn < .5 else (.8, 0), blink=abs(f - .46) < .05); dain6(c, V, T, DX_, dp, plate=0)
    hd = v2(DX_, 0) + v2(-(L2((17, 50), (24, 36))[0] + 5), L2((17, 50), (24, 36))[1] + 2.6) * 1.02; hs_ = v2(SX + 21, 31.); pl = lerp(hd, hs_, gv); tk = sm_(P83 + .45 * _L83 + .5, P83 + _L83 + .1, q)
    with world(c, V) as p: dish(p, *pl, .9)
    seris6(c, V, SX, 1, dict(KN_, lean=8, head=lerp(-13, 6, kn), nh=tuple(lerp(v2(13, 24), v2(17, 29.6), tk)), fh=tuple(lerp(v2(17, 23), v2(23, 28.6), tk)), mood='plead' if f < .4 else 'shock' if gv < .5 else 'hurt', look=(.7, .8) if kn < .4 else (.6, -.6)), T); petals(c, T, 8)
F84 = .782; P84, CUT84 = .3, .3 + d_(84) * F84   # shortcut: measured in this take of voice/84.wav (pause 6.00 to 6.30 s, "The circle" after it); measure again if the line is spoken anew
def gate_bigger(c, u, q, T):   # SERIS: He isn't looking for you any more. He has found something bigger. In three days, at the jubilee
    V = aim(SX + 9, 42, 3.4 + .3 * ease(u), 138); t = talk_(84, T); f = (q - P84) / _L84
    with soft(c, 6): outside(c, V, T)
    with world(c, V, SX) as p: dish(p, 21, 30.6 + .25 * np.sin(q * 23), .9)
    seris6(c, V, SX, 1, dict(KN_, lean=8 + 5 * sm_(.2, .5, f), head=lerp(4, -11, sm_(-.02, .10, f)), nh=(17, 29.4 + .25 * np.sin(q * 23)), fh=(23, 28.4 + .25 * np.sin(q * 23)), mood='dread_t' if t else 'dread', look=(.6, -.3) if f < .05 else (.8, .7) if f < .27 else (-.7, .4) if f < .42 else (.8, .7)), T); petals(c, T, 8)
@lru_cache(1)
def lights6():   # half a million, as far as one can count them
    j = R_(66); n = 17000; a = j.uniform(0, 2 * np.pi, n); r = np.sqrt(j.uniform(0, 1, n)) * 1.06; st = j.uniform(0, 1, n) < .45; a = np.where(st, np.round(a / (np.pi / 14)) * np.pi / 14 + j.normal(0, .006, n), a); r = np.where(~st, np.round(r * 30) / 30 + j.normal(0, .006, n), r); return np.c_[r * np.cos(a), r * np.sin(a)], j.uniform(0, 1, n)
STAR7 = [v2(np.cos(a), np.sin(a)) for a in np.linspace(np.pi / 2, np.pi / 2 + 2 * np.pi, 8)]
def gate_city(c, u, q, T):   # ... is the whole city
    s = lerp(206, 178, ease(u)); at = lambda p_: (240 + p_[0] * s * 1.18, 141 - p_[1] * s * .60); L, k = lights6(); g = np.clip((q - .35) / 2.1, 0, 1)
    with big(c) as p:
        grad(c, (-60, -60, 540, 340), ('0a1034', '101a44', '0a1030', '050818'), [0, .3, .7, 1]); O = lambda r: p.path([at((r * np.cos(z), r * np.sin(z))) for z in np.linspace(0, 2 * np.pi, 61)[:-1]], 1); p.fill(O(1.12), (24, 26, 58)); p.stroke(O(1.12), 2.4, (58, 60, 104)); p.fill(O(1.08), (30, 28, 56)); [p.stroke(O(z / 15), .8, (18, 20, 46)) for z in range(3, 16)]; [p.stroke([at((.1 * np.cos(z), .1 * np.sin(z))), at((1.08 * np.cos(z), 1.08 * np.sin(z)))], .9, (18, 20, 46), 1, 0) for z in np.arange(28) * np.pi / 14]
        rv = [at(z) for z in ((-1.5, .34), (-.8, .22), (-.3, .36), (.2, .10), (.7, .02), (1.5, -.3))]; X = 240 + L[:, 0] * s * 1.18; Y = 141 - L[:, 1] * s * .60; tw = .75 + .25 * np.sin(T * 3 + 40 * k); dim = 1 - .55 * g
        for b, (col, w) in enumerate((((150, 84, 50), 1.), ((226, 140, 66), 1.2), ((255, 196, 110), 1.5), ((255, 240, 196), 2.))): m = (k * 4).astype(int) == b; c.drawPoints(skia.Canvas.kPoints_PointMode, [skia.Point(float(x), float(y)) for x, y in zip(X[m], Y[m])], skia.Paint(AntiAlias=True, Color=C4(col, float(dim * (.7 + .1 * b + .06 * np.sin(T * 5 + b)))), StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap))
        p.stroke(rv, 9, (12, 18, 48)); p.stroke(rv, 1, (60, 80, 130), .7); p.glow(240, 141, 120, (255, 180, 90), .22 * dim)
        RED6 = ((120, 14, 30), (240, 54, 40), (255, 170, 110))
        def line_(f, a, b, n, w):   # lamps that turn red one after the other
            for i in range(n):
                z = i / n; h = np.clip((g - a) / (b - a) * 1.15 - z, 0, .15) / .15
                if h > 0: o = at(f(z)); p.glow(*o, 9 * w, (255, 60, 30), .5 * h); p.dot(*o, 1.9 * w * h, RED6[1]); p.dot(*o, .9 * w * h, RED6[2])
        for d in (1, -1): line_(lambda z: (.98 * np.cos(np.pi / 2 + d * np.pi * z), .98 * np.sin(np.pi / 2 + d * np.pi * z)), .0, .72, 78, 1.)
        for d in (1, -1): line_(lambda z: (.52 * np.cos(-np.pi / 2 + d * np.pi * z), .52 * np.sin(-np.pi / 2 + d * np.pi * z)), .35, .9, 40, .8)
        for i in range(7): a, b = STAR7[i] * .98, STAR7[(i + 3) % 7] * .98; line_(lambda z: a + (b - a) * z, .62 + .02 * i, 1.25 + .02 * i, 34, .62)
        for a, b, w in ((.1, .16, 110), (.7, .8, 130), (.3, .93, 90)): x = (a * 560 + T * 5) % 640 - 80; y = 270 * b; p.fill(p.path([(x - w, y + 3), (x - w * .4, y - 4), (x + w * .3, y - 6), (x + w, y + 2), (x + w * .3, y + 6), (x - w * .5, y + 6)], 1), (60, 72, 124), .34)
def gate_face(c, u, q, T):   # and he does not smile any more
    with big(c) as p: grad(c, (-60, -60, 540, 340), ('060a22', '141a48', '3a2648', '5c3440'), [0, .4, .8, 1.]); [p.dot(x + 3 * np.sin(T + x), y, r, col, .5) for x, y, r, col in ((60, 60, 9, (255, 170, 90)), (120, 40, 7, (250, 110, 70)), (372, 50, 11, (255, 180, 100)), (430, 74, 8, (250, 110, 70)), (24, 96, 6, (255, 190, 120)))]
    a = ease((q - .35) / .5); face(c, 'dain', 0, 5 - 4 * u, 1.08 + .08 * ease(u), DIM(.30, .30, (8, 8, 30)), (255, 170, 96), mend=1., lid=lerp(.95, .62, a), look=0, mouth=0, brow=lerp(.4, -1.05, a)); petals(c, T, 6)
# ---- the list
SHOTS_ = [('g_lanterns', 4.2, g_lanterns), ('g_vows', 4.0, g_vows), ('g_gao', 3.2, g_gao), ('g_chair', 4.8, g_chair), ('g_drum', 5.0, g_drum),
          ('gate_knee', 2.4, gate_knee), ('gate_circle', P82 + _L82 * .74, gate_circle), ('gate_why', _L82 * .26 + .5, gate_why), ('gate_cake', P83 + _L83 + 1.1, gate_cake), ('gate_bigger', CUT84, gate_bigger), ('gate_city', d_(84) * (1 - F84) + 1.1, gate_city), ('gate_face', 1.9, gate_face)]
SAY_ = [('gate_circle', P82, 82), ('gate_cake', P83, 83), ('gate_bigger', P84, 84)]
CUES_ = [('g_lanterns', 0., 'many people arriving outdoors at an evening party, warm, not loud, until the end of "g_drum"'), *[('g_lanterns', round(t, 2), 'a paper lantern is lit, small soft puff') for t in np.linspace(.4, 3., 9)], ('g_lanterns', .2, "an old woman's stick on stone, every 0.7 s, small"),
         ('g_vows', 0., 'the crowd goes quiet; one wind chime'), ('g_vows', .75, 'he swallows, dry and small, funny'), ('g_vows', 2.05, 'a ribbon is pulled tight, soft cloth'), ('g_gao', .95, 'a grown man bursts into tears like a trumpet, funny, warm'), ('g_gao', 1.5, 'thin water into a bowl, until the end of the shot'), ('g_gao', 1.8, 'two or three guests laugh kindly'),
         ('g_chair', 0., 'everything a little further away; small steps on earth until 1.1'), ('g_chair', 1.75, 'tea into a small cup, 1 second, very near'), ('g_chair', 2.95, 'tea pot lid, one small click'), ('g_chair', 3.5, 'nothing. Only the lanterns creak'), ('g_drum', .1, 'the band begins: drum and flute, everybody claps on the beat'), ('g_drum', 2.8, 'the music slides away with the camera'), ('g_drum', 3.75, 'two embers catch, small dry crackle, one very low note'),
         ('gate_knee', 0., 'night outside, crickets; the music of the feast far behind a wall, until the end of "gate_bigger"'), ('gate_knee', .1, 'boots on an earth road, four calm steps'), ('gate_circle', 0., 'a last hiss of smoke from her hands'), ('gate_cake', round(P83 + .45 * _L83 + .5, 2), 'his knee on the ground, cloth'), ('gate_cake', round(P83 + _L83 + .3, 2), 'a plate goes from hand to hand, one small click'),
         ('gate_city', 0., 'the feast is gone; wind, very high up'), ('gate_city', .35, 'lamps catch one after the other, faster and faster, dry ticks that become one tone'), ('gate_face', 0., 'the tone stops at once. One petal of music, then nothing')]
if __name__ == '__main__':
    n_ = {n: l for n, l, _ in SHOTS_}; assert all(0 <= a < n_[n] for n, a, _ in CUES_) and all(n in n_ for n, *_ in SAY_) and len(ROWS) == 40 and P84 + _L84 <= n_['gate_bigger'] + n_['gate_city'] and P82 + _L82 <= n_['gate_circle'] + n_['gate_why']
    print('ok', round(sum(l for n, l in n_.items() if n[:2] == 'g_'), 1), 's before,', round(sum(l for n, l in n_.items() if n[:4] == 'gate'), 1), 's after,', len(SHOTS_), 'shots')
