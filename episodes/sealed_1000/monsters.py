# More monsters for the film, same hand, same sign, each with one place that must be hit.  python3 monsters.py out.png = sheet
#   each: f(L, x, y, s, t, go): stands at (x, y), looks left, t = time, go 0 .. 1 = from standing to the middle of its attack
from golem import *
def own(f):   # its own sheet, one dark line round the whole
    def g(L, x, y, s, t=0., go=0., d=1, li=1.):
        G = Layer(); old = CLOCK[0]; CLOCK[0] = t; o = f(Pen(G, x, y, float(s), d, (-.5, -.8), li), t, go); CLOCK[0] = old; k = G.m > 0; G.put(edge(k), 'ink', .3); k = G.m > 0; L.m[k], L.s[k], L.e[k] = G.m[k], G.s[k], G.e[k]; return o
    return g
eye_ = lambda n, ST, c, w=4.6, h=3., m='h_lava', slit=True: (ST(n.mask([cr([c + (-w, 0), c + (-w * .2, h), c + (w, h * .5), c + (w * .5, -h * .7)], 4)]), 'ink', 3), ST(n.mask([cr([c + (-w * .75, 0), c + (0, h * .7), c + (w * .8, h * .3), c + (w * .3, -h * .5)], 4)]), m, 5, .85), slit and ST(n.limb([c + (-w * .1, h * .6), c + (-w * .1, -h * .4)], (.7, .5)), 'ink', 3))
@own
def toad(n, t, go):   # BELLBACK. A toad that crept into a fallen temple bell and grew. The bell rings when it lands. Hit: the crack in the bell
    ST, stone, moss, rune, seam, fern, vine, heart, tree = tools(n); b = 1.4 * np.sin(t * 2.4); j = 26 * np.sin(np.pi * go); up_ = lambda x, y: np.array((x, y + j + b * (y / 60)))
    C = lambda P_, st, r=8, m='h_leaf', k=4, **kw: n.cel(n.mask([cr([up_(*q) for q in P_], 4)]), m, st, r, **kw)
    C(((44, 40), (74, 44), (90, 22 - .5 * j), (72, 4 - .6 * j), (46, 6 - .5 * j), (34, 20)), 3); C(((58, 0 - .7 * j), (60, 7 - .7 * j), (84, 8 - .7 * j), (106, 1 - .9 * j), (96, -2 - .8 * j), (70, -2 - .7 * j)), 3, 4)   # far hind leg
    C(((-58, 34), (-70, 54), (-52, 74), (-10, 82), (40, 76), (66, 50), (62, 22), (30, 8), (-24, 6), (-50, 16)), 4, 16); k = n.mask([cr([up_(*q) for q in ((-60, 34), (-30, 26), (10, 22), (30, 9), (-24, 6), (-52, 16))], 4)]); n.cel(k, 'h_white', 4, 8); [ST(n.limb([up_(-52 + 9 * i, 28 - i), up_(-46 + 9 * i, 14 - .6 * i)], (.4, .8)) & k, 'h_white', 3) for i in range(8)]
    # the bell
    ang = 14 + 3 * np.sin(t * 2.4) - 10 * go; u, v = A(90 - ang), A(-ang); o = up_(14, 58); q = lambda a, e: o + v * a + u * e; k = n.mask([cr([q(-48, -4), q(-44, 6), q(-39, 34), q(-30, 56), (q(0, 70)), q(30, 56), q(39, 34), q(44, 6), q(48, -4), q(20, -9), q(-20, -9)], 5)]); n.cel(k, 'h_bronze', 4, 18, .3, -.2)
    for e, w in ((4, 1.6), (12, .9), (42, 1.4)): ST(n.limb([q(-46, e + 2), q(-20, e - 3), q(20, e - 3), q(46, e + 2)], (w,) * 4) & k, 'h_gold', 4)
    for a in range(-3, 4): n.cel(n.mask([], [(q(a * 11, 48 - .35 * a * a * 1.6), 2.8)]), 'h_bronze', 5, 1.5)
    rune(q(-14, 25), 11, 90 - ang, .8); n.cel(n.limb([q(-7, 68), q(-9, 77), q(0, 82), q(9, 77), q(7, 68)], (2.8,) * 5), 'h_bronze', 4, 2); moss(k, o, 11, 4); fern(q(30, 54), 20, 0, 3); fern(q(-27, 57), 14, 0, 6)
    cr_ = [q(20, 44), q(14, 32), q(24, 24), q(17, 12), q(27, 2)]; ST(n.limb(cr_, (1., 4., 4.6, 3.4, .8)) & k, 'ink', 3); ST(n.limb(cr_, (.4, 2.4, 3., 2., .4)) & k, 'h_lava', 5, .9); ST(n.limb(cr_, (.1, .8, 1.2, .8, .1)) & k, 'h_lava', 7, .97); [ST(n.limb([up_(56 - 0 * a, 44), up_(60 + a, 30)], (.5, .3)), 'h_moss', 4) for a in (0, 4)]
    # head: wide mouth, throat that swells, eyes on top
    th = 1 + .12 * np.sin(t * 5) + .5 * go; C(((-46, 30), (-62, 26), (-62 - 6 * th, 14), (-50, 14 - 9 * th), (-34, 12), (-30, 26)), 5, 7, 'h_white'); C(((-34, 34), (-54, 30), (-78, 36), (-84, 46), (-74, 60), (-52, 66), (-30, 62), (-22, 46)), 5, 12)
    op = 12 * go; k = n.mask([cr([up_(-84, 44), up_(-60, 38 - op), up_(-34, 42 - op * .5), up_(-26, 47), up_(-50, 41 + op * .2), up_(-70, 43 + op * .3)], 4)]); ST(k, 'ink', 3); go > .15 and ST(n.limb([up_(-36, 40 - op * .4), up_(-62, 38 - op * .5), up_(-84 - 60 * go, 32), up_(-96 - 74 * go, 38)], (2., 3., 2.6, 4.6)), 'h_red', 5)
    for x, y, r in ((-46, 66, 10), (-68, 62, 8)): C([(x + r * np.cos(a), y + r * np.sin(a)) for a in np.linspace(0, 6.28, 9)[:-1]], 5, 5); eye_(n, ST, up_(x - 2, y + 1), r * .72, r * .52, 'h_gold')
    ST(n.limb([up_(-79, 52), up_(-77, 53)], (1., 1.)), 'ink', 3); w_ = np.random.default_rng(2); [n.cel(n.mask([], [(up_(*q_), r)]), 'h_leaf', 5, 1.4) for q_, r in (((-40, 52), 2.6), ((-52, 56), 1.8), ((-30, 44), 3.2), ((-20, 26), 3.), ((-36, 24), 2.4), ((40, 30), 3.4), ((50, 40), 2.4), ((-60, 49), 1.6))]
    # near legs
    C(((14, 34), (36, 44), (62, 34 - .3 * j), (66, 14 - .6 * j), (46, 2 - .7 * j), (22, 8 - .3 * j)), 5, 10); C(((30, 9 - .8 * j), (56, 9 - .8 * j), (68, 3 - .9 * j), (64, -2 - .9 * j), (16, -2 - j), (4, 1 - j), (12, 6 - .9 * j)), 5, 4); [C(((a, 3 - j), (a - 9, 0 - j), (a - 8, -3 - j), (a + 2, -2 - j)), 5, 2) for a in (10, 20)]
    C(((-40, 32), (-30, 26), (-30, 10 - .5 * j), (-36, 2 - .7 * j), (-48, 3 - .7 * j), (-50, 16)), 5, 6); [C(((-34 - a, 5 - .8 * j), (-46 - a, 1 - .8 * j), (-46 - a, -2 - .8 * j), (-32 - a, -2 - .8 * j)), 5, 2) for a in (0, 9, 16)]
    return n.at(q(18, 24))
def leaves(n, c, r, st, seed, t):   # a clump of autumn: leaves round the edge, a few loose ones falling
    j = np.random.default_rng(seed); k = n.mask([[c + A(i * 360 / 16 + 4) * r * (1.12 if i % 2 else .80) * (1, .86) for i in range(16)]]); n.cel(k, 'h_copper', st, r * .6, .3, -.2)
    for _ in range(5): p = c + j.uniform(-.55, .55, 2) * r; f = n.limb([p, p + (r * .22, r * .14)], (1.1, .4)) & k; n.L.put(f, 'h_gold' if st > 3 else 'h_copper', (st + .5 + (st > 3)) / 8 * n.li)
    if st > 3 and seed in (1, 9): u = (t * .22 + seed * .3) % 1; p = c + (14 * np.sin(u * 9 + seed), -10 - 120 * u); p[1] > -60 and n.cel(n.limb([p, p + A(t * 200 + seed * 50) * 4], (1.5, .4)), 'h_copper', 5, 1)
@own
def stag(n, t, go):   # THE HOLLOW STAG. A forest that got up and walked away from its own fire. No flesh: roots, bark, and one flame inside the ribs. Hit: the flame
    ST, stone, moss, rune, seam, fern, vine, heart, tree = tools(n); b = 1.2 * np.sin(t * 2.2); dn = go; T_ = lambda x, y: np.array((x - 10 * go, y + b * (y > 40) - 6 * go))
    R = lambda P_, w, st=4, m='h_bark': n.cel(n.limb([T_(*q) for q in P_] if m else P_, w), m, st, 3)
    def leg(P_, w, st): Q = [T_(*P_[0]), T_(*P_[1])] + [np.array(q, float) for q in P_[2:]]; n.cel(n.limb(Q, w), 'h_bark', st, 3); f = Q[-1]; n.cel(n.mask([cr([f + (-6.4, -1), f + (-3.4, 6), f + (3.4, 6), f + (4.6, -1)], 2)]), 'h_coal', st, 2); [ST(n.limb([Q[1] + (a, 6), Q[2] + (a * .6, 4)], (.4, .5)), 'h_bark', st - 1) for a in (-1.6, 1.4)]
    leg(((36, 74), (46, 46), (40, 24), (42, 2)), (9, 5.4, 3.4, 3.), 2); leg(((-26, 74), (-22, 44), (-26 - 16 * go, 22 + 12 * go), (-24 - 22 * go, 2 + 10 * go)), (7.6, 4.6, 3.2, 2.8), 2)
    # ribs of root round a hollow, the flame in it
    ho = n.mask([cr([T_(*q) for q in ((-34, 62), (-38, 84), (-16, 98), (16, 96), (44, 92), (48, 74), (30, 60), (0, 54))], 4)]); n.cel(ho, 'h_coal', 0, 8); c = T_(-6, 74); f = 1 + .14 * np.sin(t * 11) + .5 * go
    for z, v in ((1., 3), (.74, 4), (.5, 5), (.28, 7)): ST(n.mask([cr([c + np.array(q) * z * f for q in ((-13, -10), (-15, 2), (-8, 8), (-7 + 2 * np.sin(t * 9), 20), (0, 12), (5 + 2 * np.sin(t * 8 + 1), 24), (9, 9), (14, 3), (11, -10), (0, -14))], 3)]) & ho, 'h_lava', v, (v + .5) / 8 * .95)
    for i, x in enumerate((-31, -20, -8, 5, 18, 31)): R(((x + 2, 97), (x - 6, 84), (x - 4, 66), (x + 5, 56)), (3., 2.4, 2.2, 1.6), 4 + (i % 2)); 
    R(((-36, 90), (-20, 100), (10, 98), (40, 96), (54, 84)), (8, 7, 6.6, 7.4, 7), 4); R(((-34, 62), (-10, 55), (20, 57), (40, 66)), (4.6, 4., 3.6, 5), 3); R(((52, 90), (62, 88), (70, 76 + 3 * np.sin(t * 3))), (4, 3, .6), 4)
    n.cel(n.mask([cr([T_(*q) for q in ((26, 98), (48, 98), (60, 84), (56, 66), (40, 58), (28, 70))], 4)]), 'h_bark', 4, 9); rune(T_(42, 80), 10, 90, .75); k = n.mask([cr([T_(*q) for q in ((-30, 100), (0, 106), (34, 104), (54, 96), (30, 98), (0, 98), (-24, 94))], 3)]); n.cel(k, 'h_moss', 4, 5, .3, -.2); [vine(T_(x, 97), l, 3 * np.sin(t * 2), i) for i, (x, l) in enumerate(((-16, 26), (10, 34), (30, 22), (50, 30)))]; fern(T_(14, 103), 18, 0, 2); [n.cel(n.mask([cr([T_(x - 4.4, 104), T_(x, 109), T_(x + 4.4, 104), T_(x, 102.6)], 3)]), 'h_red', 5, 2) for x in (-6, 28, 36)]
    leg(((44, 78), (34, 48), (46, 26), (40, 2)), (10, 6, 3.8, 3.2), 4); leg(((-28, 80), (-32, 48), (-32 - 26 * go, 26 + 20 * go), (-34 - 26 * go, 2 + 22 * go)), (9, 5.4, 3.6, 3.), 5)
    # neck and skull
    h = T_(-66 - 12 * go, 128 - 44 * go); nk = [T_(-28, 90), T_(-44 - 4 * go, 106 - 14 * go), h + (12, -4)]; n.cel(n.limb(nk, (13, 9.6, 7.4)), 'h_bark', 4, 6); [n.cel(n.limb([q + (2, -4), q + (-3 - i, -15), q + (2 - i, -24 + 3 * np.sin(t * 3 + i))], (3.4, 3., .4)), 'h_moss', 3 + i % 2, 2) for i, q in enumerate((nk[0] + (-8, 2), (nk[0] + nk[1]) / 2 + (-6, 0), nk[1] + (-4, 0)))]
    a = -28 - 30 * go; u, v = A(180 - a * -1 if False else 208 + 26 * go), A(118 + 26 * go); q = lambda x, y: h + u * x + v * y
    for z, st in ((1, 3), (0, 5)):   # antlers of living wood
        o = q(-4 - 3 * z, 8); s_ = 1 - .12 * z; B_ = [o, o + np.array((8 + 10 * z, 16)) * s_, o + np.array((20 + 14 * z, 30)) * s_, o + np.array((20 + 12 * z, 50)) * s_, o + np.array((6 + 10 * z, 66)) * s_]; n.cel(n.limb(B_, (3.4, 3., 2.6, 2., .5)), 'h_bark', st, 2); 
        for i, e in ((1, (-13, 12)), (2, (17, 9)), (3, (-14, 9)), (3, (13, 14))): e = np.array(e) * s_; n.cel(n.limb([B_[i], B_[i] + e * .6 + (0, 1), B_[i] + e + (0, 6)], (2.2, 1.7, .4)), 'h_bark', st, 1.5); p_ = B_[i] + e + (0, 6); leaves(n, p_ + (np.sin(t * 2 + i), 0), 9 * s_, st, i, t)
        leaves(n, B_[4], 11 * s_, st, 9, t)
    n.cel(n.limb([q(-6, 4), q(-15, 9)], (3.6, .8)), 'h_bark', 5, 2); n.cel(n.mask([cr([q(-9, 6), q(2, 9), q(12, 5), q(26, 2.4), q(31, -2), q(27, -6), q(14, -7), q(2, -10), q(-8, -6)], 4)]), 'h_white', 5, 6, .4, -.2); ST(n.limb([q(29, -3.6), q(16, -3.4), q(8, -5)], (.7, .7, .3)), 'ink', 3); ST(n.limb([q(26, 0), q(28, .4)], (1.1, .8)), 'ink', 3); c = q(5, 1.6); ST(n.mask([], [(c, 4.)]), 'ink', 3); ST(n.mask([], [(c, 1.9)]), 'h_lava', 6, .97); [ST(n.limb([q(12 + 4 * i, 3), q(11 + 4 * i, -.6)], (.3, .3)), 'h_white', 3) for i in range(3)]
    return n.at(T_(-6, 74))
@own
def wolf(n, t, go):   # FROSTMANE. Winter that learned to hunt. The ice on its back grew round an old spear. Hit: the ice with the light in it
    ST, stone, moss, rune, seam, fern, vine, heart, tree = tools(n); b = 1. * np.sin(t * 3); cr__ = 12 * (1 - go); T_ = lambda x, y: np.array((x - 16 * go, y + b * (y > 36) - (cr__ * .5 if x < 0 else 0) + go * (10 if x < 0 else 2)))
    C = lambda P_, st, r=7, m='h_fur', f=T_: n.cel(n.mask([cr([f(*q) for q in P_], 3)]), m, st, r)
    def leg(P_, w, st):
        Q = [T_(*P_[0]), T_(*P_[1])] + [np.array(q, float) for q in P_[2:]]; n.cel(n.limb(Q, w), 'h_fur', st, 4); f = Q[-1]; n.cel(n.mask([cr([f + (-10, -2), f + (-9, 3), f + (-2, 5.4), f + (5, 3), f + (5, -2)], 3)]), 'h_fur', st + 1, 3); [ST(n.limb([f + (-8 + 3.4 * i, -1.6), f + (-10 + 3.4 * i, -2.4)], (.8, .4)), 'ink', 3) for i in range(3)]; k = n.limb([Q[2], Q[3] + (0, 5)], (w[2] + .6, w[3] + .8)); ST(k & (L_x := (np.sin(n.L.xx * .9) + (n.L.yy - n.at(Q[2])[1] - PAD) / max(1, 10 * n.s) > .6)), 'h_ice', 4 + (st > 3))
    leg(((38, 52), (50, 34), (46 + 14 * go, 18), (40 + 26 * go, 2 + 4 * go)), (12, 6.4, 4.4, 4.), 2); leg(((-26, 50), (-24, 32), (-34 - 20 * go, 18 + 14 * go), (-32 - 34 * go, 2 + 20 * go)), (10, 6, 4.6, 4.2), 2)
    w = 5 * np.sin(t * 3); C(((44, 62), (62, 72 + w), (84, 70 + w * 1.6), (102, 58 + 2 * w), (84, 56 + w), (66, 50), (48, 48)), 3, 6); [ST(n.limb([T_(56 + 9 * i, 60 + w), T_(66 + 9 * i, 57 + 1.4 * w)], (.4, .8)), 'h_fur', 2) for i in range(3)]
    C(((-34, 70), (-10, 72), (24, 68), (48, 66), (54, 52), (44, 38), (14, 40), (-14, 34), (-38, 38), (-44, 54)), 4, 12); C(((-30, 40), (-10, 38), (20, 44), (10, 36), (-14, 31)), 5, 4)
    # ice on the back, a broken spear in it, one shard with the light
    [(n.cel(n.mask([[T_(x - w_, y), T_(x + dx, y + h_), T_(x + w_, y - 1)]]), 'h_ice', st, 4, .1, -.1), ST(n.limb([T_(x + dx, y + h_ - 2), T_(x - w_ * .2, y + 2)], (.3, .8)), 'h_ice', min(7, st + 2))) for x, y, w_, h_, dx, st in ((40, 62, 6, 20, 8, 3), (28, 65, 7, 28, 9, 4), (-14, 68, 7, 24, 5, 4), (2, 67, 9, 40, 8, 4), (15, 66, 7, 26, 9, 5))]; c = T_(5, 82); ST(n.mask([[c + (-3.4, -8), c + (0, 13), c + (4, -8), c + (0, -12)]]), 'h_ice', 7, .97); n.cel(n.limb([T_(20, 66), T_(40, 102)], (1.6, 1.4)), 'h_brown', 4, 1); n.cel(n.limb([T_(34, 92), T_(42, 86 + w)], (1.6, .6)), 'h_red', 4, 1); rune(T_(34, 54), 9, 90, .8, 'h_ice')
    leg(((40, 56), (30, 34), (48 + 16 * go, 20), (42 + 30 * go, 2 + 4 * go)), (13.4, 7.4, 5., 4.4), 4); leg(((-28, 54), (-36, 32), (-32 - 30 * go, 18 + 18 * go), (-38 - 40 * go, 2 + 26 * go)), (11, 7, 5.2, 4.6), 4)
    # mane of icicles, head low
    H_ = T_(-66 - 10 * go, 58 + 8 * go); q = lambda x, y: H_ + (x, y)
    for z, mt, st in ((1.22, 'h_ice', 4), (1., 'h_fur', 4), (.74, 'h_fur', 5)):   # three layers of frozen fur, all combed back
        o = T_(-42 + 4 * z, 57); P_ = []
        for i, g in enumerate(np.linspace(118, -122, 10)): u = A(g + 3 * np.sin(t * 3 + i)); P_ += [o + u * (21 * z, 23 * z), o + A(g - 12) * (30 * z, 30 * z) + np.array((7 * z, -2))]
        n.cel(n.mask([P_ + [H_ + (-2, -8), H_ + (-4, 10)]]), mt, st, 7 * z, .4, -.25)
    [(n.cel(n.mask([[q(a + 9, 10), q(a + 13 - 4 * go, 27), q(a - 2, 13)]]), 'h_fur', st, 3), ST(n.mask([[q(a + 7, 12), q(a + 10.6 - 4 * go, 22), q(a + 1, 13.6)]]), 'h_plum', 5)) for a, st in ((-6, 3), (4, 5))]
    op = 9 * go + 2.4; n.cel(n.mask([cr([q(4, -4), q(-14, -6 - op * .5), q(-30, -5 - op), q(-29, -9 - op), q(-12, -12 - op * .6), q(6, -11)], 3)]), 'h_fur', 4, 3); ST(n.mask([[q(6, -3), q(-31, -1), q(-29, -5 - op), q(-10, -7 - op * .5)]]), 'h_red', 2)
    [ST(n.mask([[q(-27 + 6 * i, -5.4 - op * (.92 - .16 * i)), q(-25.4 + 6 * i, -1.4 - op * (.7 - .16 * i)), q(-23.6 + 6 * i, -5.6 - op * (.86 - .16 * i))]]), 'h_white', 6) for i in range(3)]
    n.cel(n.mask([cr([q(16, 6), q(8, 15), q(-6, 14), q(-15, 6), q(-32, 4), q(-36, 0), q(-31, -3), q(-14, -3.4), q(4, -8), q(14, -6)], 4)]), 'h_fur', 5, 7, .3, -.25); [ST(n.mask([[q(-30 + 6 * i, -2), q(-28.4 + 6 * i, -7.4 + i), q(-26.6 + 6 * i, -2)]]), 'h_white', 7) for i in range(4)]; n.cel(n.mask([cr([q(-37, 3), q(-32, 4.6), q(-31, 0), q(-35, -1)], 3)]), 'h_coal', 2, 1.5)
    eye_(n, ST, q(-8, 5.4), 4.6, 2.8, 'h_ice', False); ST(n.limb([q(-15, 7.4), q(-6, 10.6), q(1, 10)], (.9, 1.2, .6)), 'ink', 3); [ST(n.limb([q(6 - 3 * i, -1 - 2 * i), q(12 - 3 * i, -3 - 3 * i)], (.8, .2)), 'h_fur', 3) for i in range(3)]
    if go < .6: [ST(n.mask([], [(q(-40 - 9 * ((t * .8 + i / 3) % 1), 2 + 7 * ((t * .8 + i / 3) % 1)), 1 + 2.6 * ((t * .8 + i / 3) % 1))]) & (BAYER_(n.L) > .35 + .6 * ((t * .8 + i / 3) % 1)), 'h_ice', 6, .6) for i in range(3)]   # its breath freezes
    return n.at(c)
ramp(h_rose='1a0a2a 3c1450 741e6e b0347e e0608e f898a4 ffd0c8 fff6ee', h_tea='1e0e1c 42201e 74381e a85a20 d08430 ecb050 fad88a fff6d0')
@own
def hush(n, t, go):   # THE HUSH. What slips out from below each time a seal burns, to see who was so loud. Smoke behind a paper mask. Hit: the paper
    ST = tools(n)[0]; b = 4 * np.sin(t * 2.1); c = np.array((-26. * go, 74 + b)); Z = lambda x, y: c + (x * (1 + .12 * go), y * (1 - .06 * go)); wv = lambda i, y: (3 + .10 * abs(y)) * np.sin(t * 3.6 + i * 1.7 + y * .07)
    for i, (x, l, r) in enumerate(((-16, 44, 6), (17, 46, 6), (-8, 58, 8), (9, 56, 8), (0, 68, 10))): P_ = [Z(x * (1 - .5 * u) + 26 * go * u * u + wv(i, -l * u), -14 - l * u) for u in np.linspace(0, 1, 7)]; n.cel(n.limb(P_, [r * (1 - u) ** .7 + .4 for u in np.linspace(0, 1, 7)]), 'h_plum', 2 + (i > 1) + (i == 4), 4)
    def arm(e, st):   # long sleeves of smoke, thin fingers
        h = Z(e * 38 - 30 * go, 4 + 24 * go * (e < 0) + 3 * np.sin(t * 2.6 + e)); el = Z(e * 30, -14 + 4 * go); n.cel(n.limb([Z(e * 13, 8), el, h], (8, 6.4, 4.6)), 'h_plum', st, 4); [n.cel(n.limb([h, h + A(a + 5 * np.sin(t * 5 + a)) * (10 + 5 * go)], (1.9, .4)), 'h_plum', st + 1, 1) for a in ((150, 182, 214) if go > .1 else (240, 268, 296))]
    arm(1, 2); n.cel(n.mask([cr([Z(-15, 12), Z(-20, -6), Z(-12, -26), Z(0, -32), Z(12, -26), Z(20, -6), Z(15, 12)], 4)]), 'h_plum', 3, 9); ST(n.mask([cr([Z(x, y) for x, y in ((-6, 2), (0, 8), (6, 2), (2, -14), (0, -20), (-3, -13))], 3)]), 'h_rose', 4, .6)
    hr = []   # hair of smoke
    for i, (x, h_) in enumerate(((-25, 12), (-20, 26), (-13, 30), (-6, 44), (3, 56), (9, 40), (16, 32), (21, 24), (25, 10))): hr += [Z(x * .86, 26 + h_ * .35), Z(x + wv(i, h_ * 2) * .6 + 16 * go, 28 + h_)]
    n.cel(n.mask([cr([Z(-23, 20), *hr, Z(23, 20), Z(15, 6), Z(-15, 6)], 3)]), 'h_plum', 3, 9); [ST(n.mask([cr([Z(x - 3, 40), Z(x + wv(i, 40) * .5, 40 + l), Z(x + 3, 39)], 3)]), 'h_rose', 3, .5) for i, (x, l) in enumerate(((-10, 14), (1, 24), (11, 15)))]
    arm(-1, 4); m = Z(-2 - 2 * go, 24); r_ = np.radians(6 * np.sin(t * 1.7) - 8 * go); q = lambda x, y: m + (np.cos(r_) * x - np.sin(r_) * y, np.sin(r_) * x + np.cos(r_) * y); pa = n.mask([[q(-15, 17), q(15, 17), q(15, -11), q(12, -14), q(9, -11), q(5, -17), q(1, -13), q(-4, -18), q(-8, -13), q(-12, -16), q(-15, -10)]]); n.cel(pa, 'h_white', 5, 8, .5, -.35); e_ = pa & ~sh(pa, 0, -max(1, round(1.6 * n.s))); ST(e_, 'h_copper', 4, .6)   # its lower edge is still burning
    [ST(n.mask([cr([q(a - 4.6 * z, 1), q(a - 1, 4.4), q(a + 4.6 * z, 2.6), q(a + 1, -1.6)], 3)]), 'ink', 3) or ST(n.mask([], [(q(a + .2, 1.6), 1.7 + .7 * go)]), 'h_rose', 6, .97) for a, z in ((-7, 1), (7, -1))]; [ST(n.limb([q(*a), q(*b)], (.9, .9)), 'h_red', 4) for a, b in (((0, 14), (0, 5)), ((-5, 13), (-5, 10)), ((5, 13), (5, 10)), ((-5, 10), (0, 8)), ((5, 10), (0, 8)))]
    go > .4 and ST(n.mask([cr([q(-6, -5), q(0, -4), q(6, -5), q(4, -10 - 3 * go), q(-4, -10 - 3 * go)], 3)]), 'ink', 3)
    for i in range(3): g = t * 1.1 + i * 2.09; p = Z(48 * np.cos(g), (14 if abs(np.cos(g)) > .62 else -30) + 6 * np.sin(g * 1.3) + 4 * i); [ST(n.mask([cr([p + np.array(a) * z for a in ((0, -5), (4.4, 0), (1 + 2 * np.sin(t * 9 + i), 12), (-4.4, 0))], 4)]), 'h_rose', v, g_) for z, v, g_ in ((1, 3, .5), (.72, 5, .85), (.4, 7, .97))]
    return n.at(m)
@own
def dregs(n, t, go):   # THE DREGS. A thousand years of spilled tea woke up. It wears the cup it came from. Hit: the key it swallowed
    ST = tools(n)[0]; sq = .06 * np.sin(t * 3.2); w = 46 * (1 + sq + .16 * go); h = 56 * (1 - sq - .22 * go) ; y0 = 0; X = lambda a, b: np.array((a * w - 10 * go * b, y0 + b * h)); body = n.mask([cr([X(-1.12, .02), X(-1.0, .22), X(-.84, .58), X(-.5, .92), X(0, 1.04), X(.5, .92), X(.84, .58), X(1.0, .22), X(1.12, .02), X(.6, -.03), X(0, .0), X(-.6, -.03)], 4)])
    n.cel(body, 'h_tea', 4, 12, .4, -.25, glow_=.0); inn = n.mask([cr([X(-.72, .16), X(-.6, .56), X(-.2, .80), X(.3, .78), X(.66, .5), X(.7, .16), X(0, .08)], 4)]) & body; ST(inn, 'h_tea', 3); [ST(n.mask([cr([X(a, b), X(a + .16, b + .15), X(a + .34, b + .05), X(a + .16, b - .10)], 2)]) & inn, 'h_tea', 2) for a, b in ((-.5, .2), (.1, .16), (.24, .5))]
    [n.cel(n.mask([cr([X(a, b + .02 * np.sin(t * 2 + i)) + np.array(q) * z for q in ((-5, 0), (0, 3), (7, 1), (0, -2.6))], 3)]), 'h_leaf', 4 + i % 2, 1) for i, (a, b, z) in enumerate(((-.86, .16, .9), (.52, .24, 1.1), (.44, .70, .8), (-.2, .14, .9)))]   # old tea leaves
    c = X(.06, .44); ST(n.mask([], [(c, 13)]) & body, 'h_tea', 5, .55); ST(n.mask([], [(c, 9)]) & body, 'h_tea', 6, .8); k = (n.mask([], [(c + (0, 5), 4.6)]) & ~n.mask([], [(c + (0, 5), 2.2)])) | n.limb([c + (0, 1), c + (0, -10)], (1.3, 1.3)) | n.limb([c + (0, -9), c + (4.4, -9)], (1.2, 1.2)) | n.limb([c + (0, -5.6), c + (3.4, -5.6)], (1.1, 1.1)); ST(edge(k), 'h_tea', 3); ST(k, 'h_gold', 7, .97)
    [ST(n.mask([cr([X(a - .07, b), X(a, b + .09 * (1 + .3 * z)), X(a + .07, b), X(a, b - .09)], 3)]), 'ink', 3) or n.dot(X(a - .01, b + .05), max(1, round(n.s)), max(1, round(n.s)), 'h_white', 7, .9) for a, b, z in ((-.70, .38, 1), (-.32, .34, 1))]; mo = 4 + 9 * go; ST(n.mask([cr([X(-.58, .22), X(-.50, .20), X(-.40, .22), X(-.50, .20) - (0, mo * .6)], 3)]), 'ink', 3)
    ST(n.limb([X(-.74, .66), X(-.52, .84), X(-.30, .92)], (.6, 1.8, .6)), 'h_white', 7, .7); ST(n.mask([], [(X(-.80, .54), 1.4)]), 'h_white', 7, .7); e = body & ~sh(body, 0, -max(1, round(1.6 * n.s))); ST(e, 'h_tea', 6)
    for i, (a, b, l) in enumerate(((-.95, .3, 1), (-.6, .8, 1.2), (.62, .82, 1.2), (.98, .3, 1), (-.25, 1., .8))):   # when it is angry it freezes into spikes of sugar
        if go > .15: o = X(a, b); u = np.array((a * 1.1, b - .15)); u = u / np.hypot(*u); v = np.array((-u[1], u[0])); L_ = 30 * l * go; n.cel(n.mask([[o - u * 4 + v * 5, o + u * L_ * .7 + v * 3, o + u * L_, o + u * L_ * .6 - v * 3.4, o - u * 4 - v * 5]]), 'h_tea', 6, 2)
    cu = X(.04, 1.) + (0, -2); r_ = np.radians(-9 - 14 * go + 3 * np.sin(t * 3.2)); q = lambda x, y: cu + (np.cos(r_) * x - np.sin(r_) * y, np.sin(r_) * x + np.cos(r_) * y); k = n.mask([], [(q(19, 11), 6.4)]) & ~n.mask([], [(q(19, 11), 3.6)]); n.cel(k, 'h_white', 5, 2); cp = n.mask([cr([q(-17, 21), q(-15.6, 8), q(-8, 0), q(8, 0), q(15.6, 8), q(17, 21)], 4)]); n.cel(cp, 'h_white', 5, 6, .4, -.25); n.cel(n.mask([[q(17 * np.cos(a), 21 + 3.4 * np.sin(a)) for a in np.linspace(0, 6.28, 18)[:-1]]]), 'h_tea', 3, 2); ST(n.limb([q(-16.4, 15), q(0, 13), q(16.4, 15)], (1., 1., 1.)) & cp, 'h_blue', 4); [ST(n.limb([q(*a), q(*b)], (.5, .4)) & cp, 'ink', 3) for a, b in (((6, 21), (4, 12)), ((4, 12), (7, 6)))]
    [ST(n.limb([q(x + 2 * np.sin(t * 2 + x + u * 5), 25 + 16 * u + 6 * ((t * .5 + x) % 1)) for u in np.linspace(0, 1, 5)], (.3, .9, 1.1, .8, .2)), 'h_white', 6, .3) for x in (-5, 5)]
    return n.at(c)
BAYER_ = lambda L: np.pad(BAYER, PAD, mode='wrap')[:L.m.shape[0], :L.m.shape[1]]
ALL_M = [(toad, 'BELLBACK', 'hit the crack in the bell'), (stag, 'THE HOLLOW STAG', 'hit the flame in its ribs'), (wolf, 'FROSTMANE', 'hit the ice that shines'), (hush, 'THE HUSH', 'hit the paper mask'), (dregs, 'THE DREGS', 'hit the key it swallowed')]
if __name__ == '__main__':
    img = np.full((H, W, 3), (198, 200, 206), np.uint8); rows = []
    for f, a, b in ALL_M:
        im = img.copy()
        for x, go in ((122, 0.), (366, .5 if f is toad else .8)): L = Layer(); f(L, x, 226, 1.05, .7 + go, go); q = seen(L); im[q] = compose([(L, 0, 0, 1.)])[q]
        rows.append(im)
    im = Image.fromarray(up(np.vstack(rows), 3)); d = ImageDraw.Draw(im)
    for i, (_, a, b) in enumerate(ALL_M): d.text((24, i * 810 + 716), a, fill=(30, 26, 44), font=fnt(24, font='PressStart2P-Regular.ttf')); d.text((24, i * 810 + 750), b, fill=(140, 52, 36), font=fnt(36, font='PixelifySans.ttf'))
    im.save(sys.argv[1])
