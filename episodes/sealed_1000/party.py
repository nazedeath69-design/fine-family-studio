# The five friends, their weapons in their hands, and the stone giant.  python3 party.py out.png = sheet
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'sweeper'))
from sets import *
from cast import _bend
import weapons as Wp
LOOK.update(aldric=dict(robe='white', b=.56, trim='glow', sash='glow', hair='paper', boots='wood', tail=False, knot=False, face='gao', shine='glow'), seris=dict(robe='plum', b=.50, trim='red', sash='red', hair='red', boots='coat', knot=False),
            voss=dict(robe='grass', b=.46, trim='wood', sash='wood', hair='wood2', boots='wood2', tail=False, knot=False), mirelle=dict(robe='white', b=.62, trim='jean', sash='jean', hair='wood', boots='wood', knot=False))
class Held(Pen):   # a weapon of weapons.py, turned into the hand: its point (0, g) sits at h, its top points along v
    def __init__(p, n, h, v, g, k): Pen.__init__(p, n.L, n.x, n.y, n.s * k, n.d, n.l, n.li); p.n, p.h, p.v, p.g, p.k = n, np.array(h, float), v, g, k
    def at(p, q): return p.n.at(p.h + p.v * (q[1] - p.g) * p.k + np.array((p.v[1], -p.v[0])) * q[0] * p.k)
def held(f, g, k, tip=0):   # tip = degrees leaned forward, so that a tall head never hides its owner's face
    c, s = np.cos(np.radians(tip)), np.sin(np.radians(tip)); return lambda n, h, v: f(Held(n, h, np.array((c * v[0] + s * v[1], c * v[1] - s * v[0])), g, k))
SWORD, STAFF, BOW, LAMP = held(Wp.sun, 12, .62), held(Wp.staff, 50, .82, 20), held(Wp.bow, 56, .62), held(Wp.lantern, 46, .78, 14)
def shield_(n):   # Dain's: plain planks and an iron boss, like the round shields of the Gokstad ship. No sign on it, only repairs: one patch and one row of nails for every blow nobody saw him take
    k = n.mask([Wp.circ((0, 0), 19)]); q = np.random.default_rng(4)
    for a, b in ((-20, -11.5), (-11.5, -4), (-4, 4), (4, 11), (11, 20)): n.paint(n.mask([[(a, -20), (b, -20), (b, 20), (a, 20)]]) & k, 'wood', .46 + .12 * q.random(), 3, .16)
    [n.paint(n.limb([(a, -19), (a, 19)], (.5, .5)) & k, 'void', .4, 1, ink=False) for a in (-11.5, -4, 4, 11)]
    n.paint(n.mask([[(5, 4), (14.5, 7), (12, 15), (3.6, 12)]]) & k, 'metal', .48, 2); [n.paint(n.limb([p, p], (.7, .7)), 'metal', .8, 1, ink=False) for p in ((6.4, 5.8), (12.8, 8.2), (11, 13.4), (5.2, 11))]
    e = k & ~n.mask([Wp.circ((0, 0), 15.8)]); n.paint(e, 'metal', .56, 2); [n.paint(n.limb([A(a) * 17.4, A(a) * 17.4], (.9, .9)), 'metal', .82, 1, ink=False) for a in range(15, 360, 45)]
    n.paint(n.mask([Wp.circ((0, 0), 7.4)]), 'metal', .46, 1.5); n.paint(n.mask([Wp.circ((0, 0), 5.2)]), 'metal', .70, 4)
    [n.paint(n.limb([a, b, c], (.8, .7, .3)), 'void', .35, 1, ink=False) for a, b, c in (((-15, -2), (-11, -7), (-9, -13)), ((-9, 13), (-8, 9), (-9.5, 6)))]
SHIELD = held(shield_, 0, 1.)
def cape(mat, l=40):
    def f(n, hip, up, sd, w): T = hip + up * 29; a = T - sd * 7; n.paint(n.mask([[T + sd * 5, a, a - (4 + 6 * abs(w), l * .5 - 3 * abs(w)), a - (9 + 13 * w, l * (1 - .25 * abs(w))), a - (-6 + 9 * w, l * (1.04 - .2 * abs(w))), hip + sd * 5 + (0, 4)]]), mat, .48, 6, .3)
    return f
# ---- everybody their own shape: what they wear, and what is drawn over the body (n, hip, up, side, wind, q = a point on the head)
def plates(n, hip, up, sd, w, q):   # Aldric: a sun in armour. Breastplate, two big shoulders, hip plates, a circlet with rays
    T = hip + up * 27; n.paint(n.mask([[T + sd * 7, T + sd * 9.6 - up * 9, T + sd * 6 - up * 18, T - sd * 6 - up * 18, T - sd * 9 - up * 8, T - sd * 6 + up * 1]]), 'glow', .56, 5, .3); L_ = n.limb([T + sd * 2 - up * 1, T + sd * 2.6 - up * 17], (.6, .5)); n.L.add(L_, -.2); n.paint(n.mask([Wp.circ(T + sd * 3 - up * 7, 2.6)]), 'red', .55, 1.5)
    for a in (-7, 0, 7): n.paint(n.mask([[hip + sd * (a - 4) + up * 4, hip + sd * (a + 4) + up * 4, hip + sd * (a + 4.6) - up * 6, hip + sd * a - up * 10, hip + sd * (a - 4.6) - up * 6]]), 'glow', .48 + .06 * (a == 0), 3)
    n.paint(n.limb([T + sd * 8 + up * 2, T + sd * 10 - up * 2], (4.6, 3.6)), 'glow', .50, 3)
    n.paint(n.limb([q(-8, 8.6), q(1, 10.4), q(9, 8.6)], (1.1, 1.3, 1.1)), 'glow', .70, 1); [n.paint(n.limb([q(a, 10.6), q(a * 1.25 - .6, 10.6 + r)], (1.2, .3)), 'glow', .74, 1) for a, r in ((-5, 4.5), (-1, 6.5), (3, 6.5), (7, 4.5))]
def shoulder(n, hip, up, sd):
    T = hip + up * 27 - sd * 4; n.paint(n.mask([[T + sd * 6 + up * 4, T + sd * 1 + up * 8, T - sd * 6 + up * 6, T - sd * 10 - up * 1, T - sd * 9 - up * 7, T + sd * 1 - up * 6, T + sd * 7 - up * 3]]), 'glow', .64, 4, .34); n.paint(n.limb([T - sd * 9 - up * 6.6, T + sd * 1 - up * 5.8, T + sd * 6.8 - up * 2.6], (1.1, 1.1, 1.1)), 'red', .5, 1); n.paint(n.mask([Wp.circ(T - sd * 1.4 + up * 1.4, 1.7)]), 'red', .6, 1)
def hat(n, hip, up, sd, w, q):   # Seris: a wide hat with a scorched brim, still glowing: she has burned it more than once. And a short cape of flames
    T = hip + up * 27; n.paint(n.mask([[T + sd * 9 + up * 2, T - sd * 9 + up * 3, T - sd * (13 + 3 * w) - up * 10, T - sd * 8 - up * 7, T - sd * 4 - up * 13, T + sd * 1 - up * 8, T + sd * 6 - up * 12, T + sd * 10 - up * 5]]), 'red', .46, 4, .28); n.paint(n.mask([Wp.circ(T + sd * 5 + up * 1, 2.2)]), 'glow', .7, 1.2)
    n.paint(n.mask([[q(-9, 9), q(-7, 17), q(-9, 24), q(-15 - 3 * w, 30), q(-20 - 6 * w, 29), q(-12, 32.5), q(-3, 27), q(5, 17), q(9, 9)]]), 'plum', .44, 5, .32); n.paint(n.limb([q(-8.6, 11.4), q(0, 13), q(8.4, 11.2)], (1.8, 2., 1.8)), 'red', .5, 1.5); n.paint(n.mask([Wp.circ(q(4.6, 12.6), 1.9)]), 'glow', .8, 1)
    br = n.mask([[q(-21, 5 - w), q(-12, 10.4), q(0, 12), q(12, 10.2), q(20, 6.4), q(12, 6.9), q(0, 8.), q(-12, 6.2)]]); n.paint(br, 'plum', .52, 2.5, .3); e = br & ~sh(br, 0, -max(1, round(.9 * n.s))); r = blobs(n.L.m.shape, 17, 4, 2); n.L.put(e & (r > .1), 'glow', .72, .7)
def hood(n, hip, up, sd, w, q):   # Voss: a deep hood, a mantle of grey fur, one long feather
    T = hip + up * 27; n.paint(n.mask([[q(2, 16.4), q(-6, 17), q(-13, 11), q(-19 - 3 * w, 3), q(-12, -1), q(-10, -9), q(-4, -12), q(-5.4, -4), q(-6, 5), q(-1, 9.6), q(5, 10.4), q(10.4, 8.4), q(9, 13)]]), 'grass', .40, 4, .3); n.L.put(n.limb([q(-5.4, -5), q(-6, 5), q(-1, 9.8), q(5, 10.6), q(10, 8.6)], (.7, .8, .8, .8, .6)), 'wood', .62)
    k = n.mask([[T + sd * 10 + up * 3 - up * (3 + 3 * (i % 2)) * (i > 0) if False else T + sd * (11 - 2.2 * i) - up * (4 + 4 * (i % 2)) for i in range(11)] + [T - sd * 10 + up * 4, nk_(hip, up) - sd * 5, nk_(hip, up) + sd * 5, T + sd * 10 + up * 3]]); n.paint(k, 'metal', .62, 3, .3)
    n.paint(n.limb([q(-7, 11), q(-14, 19), q(-23 - 4 * w, 23)], (1., 2.2, .3)), 'white', .72, 1.2); n.paint(n.limb([T + sd * 8 - up * 6, hip - sd * 7 + up * 7], (1.4, 1.4)), 'wood', .55, 1)
def veil(n, hip, up, sd, w, q):   # Mirelle: a long white headscarf with a blue edge, a moon at the throat, the bag she never leaves behind
    T = hip + up * 27; v = n.mask([[q(6, 13.6), q(0, 17.6), q(-8, 15), q(-12, 7), q(-14 - 2 * w, -8), q(-17 - 7 * w, -26), q(-9 - 5 * w, -29), q(-6, -14), q(-5, -4), q(-4.6, 5), q(1, 10.4), q(7.6, 11)]]); n.paint(v, 'white', .70, 5, .3); n.L.put(n.limb([q(-9 - 5 * w, -28), q(-6, -14), q(-5, -4), q(-4.6, 5), q(1, 10.4), q(7.6, 11.2)], (.8,) * 6) & v, 'jean', .6)
    n.paint(n.limb([T + sd * 7 + up * 1, hip - sd * 7 + up * 1], (1.2, 1.2)), 'wood', .5, 1); b = hip - sd * 7 - up * 3; n.paint(n.mask([[b + (-6, 5), b + (6, 5), b + (6.6, -5), b + (-6.6, -5)]]), 'wood', .56, 3); n.paint(n.mask([[b + (-6.4, 5.4), b + (6.4, 5.4), b + (0, -1)]]), 'wood', .66, 2); n.paint(n.mask([Wp.circ(b + (0, 0), 1.2)]), 'glow', .7, 1)
    m = T + sd * 4.6 + up * 1.4; n.paint(n.mask([Wp.circ(m, 2.8)]) & ~n.mask([Wp.circ(m + (1.4, .8), 2.1)]), 'glow', .8, 1)
def scarf(n, hip, up, sd, w, q):   # Dain: plain clothes, mended, and one red scarf. A strip of it ends up round the broom
    T = hip + up * 28.6; n.paint(n.limb([T - sd * 6 + up * 1, T - sd * (15 + 4 * w) - up * (1 - 3 * w), T - sd * (24 + 9 * w) - up * (10 - 9 * w), T - sd * (31 + 14 * w) - up * (13 - 15 * w)], (2.4, 3.4, 3.4, 1.6)), 'red', .44, 2.5, .3); n.paint(n.limb([T - sd * 7 + up * 1.4, T - sd * 1 - up * 1, T + sd * 6 + up * 1.], (3.4, 4., 3.)), 'red', .54, 2.5, .3)
    n.paint(n.limb([T + sd * 6 - up * 6, hip - sd * 7 + up * 8], (1.4, 1.4)), 'wood', .5, 1); n.paint(n.mask([[hip + sd * a + up * b_ for a, b_ in ((-7.5, 13), (-3, 14), (-2.6, 9.4), (-7.4, 9))]]), 'jean', .66, 1)
nk_ = lambda hip, up: hip + up * 31
DRESS = dict(kaen=dict(tight=1, cuff='wood2', cb=.62, hem=13, legs='coat', greave='wood2', gb=.56, wide=1.12, trim='wood'), aldric=dict(tight=1, cuff='glow', cb=.58, hem=15, legs='white', greave='glow', gb=.56, wide=1.25, trim='glow', tail=False), seris=dict(trim='glow', wide=.92),
             voss=dict(tight=1, cuff='wood', cb=.52, hem=14, legs='wood2', greave='wood', gb=.48, wide=1.05, trim='wood'), mirelle=dict(wide=.92, tail=False))
KIT = dict(kaen=dict(prop=SHIELD, over=scarf), aldric=dict(prop=SWORD, behind=cape('red', 58), over=plates, top=shoulder), seris=dict(prop=STAFF, over=hat), voss=dict(prop=BOW, behind=cape('grass', 44), over=hood), mirelle=dict(prop=LAMP, over=veil))
for k_ in KIT: KIT[k_]['dress'] = DRESS[k_]
def aldric_face(**k):   # close-up: gold plates, circlet, red cape
    x, y = k.pop('x', 0), k.pop('y', 0); L = face('aldric', **k).copy(); J = lambda *p_: [(240 + a, b) for a, b in p_]
    for sd in (-1, 1): part(L, shape(L, J((sd * 44, 246), (sd * 84, 236), (sd * 128, 246), (sd * 150, 300), (sd * 62, 300))), 'glow', 4 if sd > 0 else 3); part(L, shape(L, J((sd * 84, 262), (sd * 122, 262), (sd * 146, 300), (sd * 76, 300))), 'glow', 3 if sd > 0 else 2)
    for a, r in ((-40, 14), (-22, 20), (0, 25), (22, 20), (40, 14)): y0 = 78 + .0055 * a * a; part(L, shape(L, J((a - 5, y0 + 2), (a * 1.12, y0 - r), (a + 5, y0 + 2))), 'glow', 5 if a > -10 else 4)   # the same rays as his crown
    part(L, shape(L, J((-50, 88), (-26, 76), (0, 73), (26, 76), (50, 88), (49, 95), (26, 84), (0, 81), (-26, 84), (-49, 95))), 'glow', 5); L.put(L.ell(240, 78, 4, 6), 'red', S(5)); return lift(L, round(x), round(y))
def dain_face(**k):   # close-up with his red scarf
    x, y = k.pop('x', 0), k.pop('y', 0); L = face('kaen', **k).copy(); J = lambda *p_: [(240 + a, b) for a, b in p_]
    part(L, shape(L, J((-52, 226), (-30, 238), (0, 244), (30, 238), (52, 226), (64, 246), (40, 266), (0, 274), (-40, 266), (-66, 248))), 'red', 3); part(L, shape(L, J((-50, 232), (0, 252), (56, 234), (60, 244), (0, 264), (-58, 246))), 'red', 4); part(L, shape(L, J((22, 256), (44, 250), (58, 300), (28, 300))), 'red', 3); return lift(L, round(x), round(y))
def moss(n, k, at, h=8.):   # old: green has settled on everything that points up. The pattern is fixed to the stone, not to the screen
    X, Y = n.at(at); g = np.roll(blobs(n.L.m.shape, 23, 7, 2), (int(Y), int(X)), (0, 1)); o = np.zeros_like(k); H_ = max(2, round(h * n.s))
    for i in range(1, H_ + 1): o |= k & ~sh(k, 0, i) & (g > -.55 + 1.5 * (i - 1) / H_)
    n.L.put(o, 'leaf', np.clip((.50 + .14 * g) * n.li, .05, .9)); n.L.put(o & ~sh(o, 0, max(1, round(1.6 * n.s))) & (g > -.2), 'grass', .70 * n.li)
def vine(n, a, l, sway=0., seed=1):   # hangs straight down, whatever the stone does
    r = np.random.default_rng(seed); a = np.array(a, float); P = [a + (sway * (i / 5) ** 2 + r.uniform(-1.5, 1.5), -l * i / 5) for i in range(6)]; n.L.put(n.limb(P, (1.1, 1., .9, .8, .7, .4)), 'leaf', .30 * n.li); [n.L.put(n.limb([q, q + (e * 4.4, -2.6)], (1.7, .5)), 'grass' if i % 2 else 'leaf', (.52 if i % 2 else .46) * n.li) for i, q in enumerate(P[1:]) for e in ((-1, 1) if i % 2 else (1, -1))[:1 + i % 2]]
def sapling(n, a):   # a thousand quiet years: a tree on his shoulder, with white flowers, and three mushrooms
    a = np.array(a, float); n.paint(n.limb([a, a + (2, 12), a + (-1, 22)], (2.2, 1.6, .9)), 'wood', .5, 1.5); n.paint(n.limb([a + (1.6, 11), a + (8, 18)], (1.1, .7)), 'wood', .5, 1)
    for x, y, r in ((-6, 24, 7), (3, 29, 8), (10, 20, 6)): n.paint(n.mask([Wp.circ(a + (x, y), r * (1 + .12 * (i % 2)), k=11) if False else [a + (x, y) + A(i * 33) * r * (1 + .16 * (i % 2)) for i in range(11)]]), 'leaf', .46, 4, .34)
    [n.L.put(n.mask([Wp.circ(a + q, 1.3, k=8)]), 'white', .85 * n.li) for q in ((-8, 26), (-2, 22), (4, 33), (8, 27), (12, 20))]; [(n.paint(n.limb([a + (x, 0), a + (x, h)], (1., 1.)), 'paper', .7, 1), n.paint(n.mask([Wp.circ(a + (x, h), 3, 0, 180)]), 'red', .55, 1.5)) for x, h in ((-13, 5), (-18, 3.4), (15, 4))]
def core(n, c, r, state, glow_=1.):   # his heart. state 0: behind stone ribs, only the gaps shine; 1: laid open; 2: broken and dark
    c = np.array(c, float); rock, blob = rocks(n); n.paint(n.mask([[c + A(a) * r * (1.5 + .16 * (i % 2)) for i, a in enumerate(range(0, 360, 30))]]), 'void', .30, 3, ink=False); L = n.L
    if state < 2:
        for k, m, v in ((1.12, 'red', .55), (.86, 'glow', .55), (.52, 'glow', .85), (.24, 'white', .98)): L.put(n.mask([[c + A(a + 15) * r * k * (1 if i % 2 else .84) for i, a in enumerate(range(0, 360, 45))]]), m, v * min(1., glow_), min(1., v * glow_))
        [L.put(n.limb([c + A(a) * r * .2, c + A(a) * r * 1.02], (.6, .4)), 'white', .9, .9) for a in (35, 155, 275)]
    else: n.paint(n.mask([[c + A(a + 15) * r * .95 * (1 if i % 2 else .8) for i, a in enumerate(range(0, 360, 45))]]), 'coat', .5, 4, .3); [L.put(n.limb([c, c + A(a) * r * .5 + (1, 1), c + A(a + 14) * r * .95], (1.1, .9, .4)), 'glow', .5, .4) for a in (20, 100, 170, 250, 310)]
    if state == 0:
        for e in (-.62, .0, .62): u = np.array((0, e * r * 1.5)); rock([c + u + (-r * 1.7, 3.6), c + u + (0, 2.4), c + u + (r * 1.7, 3.6), c + u + (r * 1.7, -3.2), c + u + (0, -2.2), c + u + (-r * 1.7, -3.2)], b=.46, rd=3)
    else: [rock([c + A(a) * r * 1.35, c + A(a + 16) * r * 1.9, c + A(a - 14) * r * 1.95], b=.46, rd=3) for a in (18, 82, 140, 205, 262, 322)]
    for a in (0, 60, 120, 180, 240, 300): o = c + A(a) * r * 2.35; L.put(n.limb([o + A(a + 90) * 3.4, o + A(a) * 2, o - A(a + 90) * 3.4], (.8, .8, .8)), 'glow' if state < 2 else 'coat', .42 if state < 2 else .2, .42 * (state < 2))   # the old signs round it
def rocks(n):   # rough stone, cut the same way every frame
    def rock(P, mat='metal', b=.42, rd=14): j = np.random.default_rng(int(abs(P[0][0] * 7 + P[0][1])) + 1); k = n.mask([[np.array(q) + j.uniform(-2.5, 2.5, 2) for q in P]]); n.paint(k, mat, b, rd, .26); mat == 'metal' and moss(n, k, P[0]); return k
    def blob(c, R, b=.42, m=9, mat='metal'): return rock([np.array(c) + A(360 / m * i + 12) * R * (1 if i % 2 else .88) for i in range(m)], mat, b, R * .7)
    return rock, blob
def giant(L, x, y, s, near=(-70, 60), far=(60, 70), lean=0., foot=(-34, 0), eye=1., broken=0, d=1, li=1., back=(38, 0), tilt=0., heart=0):
    """250 units tall, looks left. near, far = where his fists are (from the ground under him); foot = his front foot; broken 1 = the near fist is gone; tilt = he topples backwards round his heel, degrees"""
    n = Pen(L, x, y, s, 1, (-.5, -.8), li)
    if tilt: co, si = np.cos(np.radians(-tilt)), np.sin(np.radians(-tilt)); o = np.array((40., 0.)); at = n.at; n.at = lambda q: at(o + np.array((co * (q[0] - o[0]) - si * (q[1] - o[1]), si * (q[0] - o[0]) + co * (q[1] - o[1]))))
    r = np.random.default_rng(3); hip = np.array((4., 78.)); up_ = A(90 + lean); sd = np.array((up_[1], -up_[0])); Tn = hip + up_ * 98 - sd * 46; Tf = hip + up_ * 98 + sd * 42; hd = hip + up_ * 128 - sd * 20
    rock, blob = rocks(n)
    def arm(T, F, b, fist): F = np.array(F, float); e, F = _bend(T, F, 74, 74, 1); blob(T, 25, b); m = lambda a, z, u, v: rock([a + np.array((-(z - a)[1], (z - a)[0])) / max(1, np.hypot(*(z - a))) * q for q in (u, -u)] + [z + np.array((-(z - a)[1], (z - a)[0])) / max(1, np.hypot(*(z - a))) * q for q in (-v, v)], b=b, rd=10); m(T, e, 13, 11); blob(e, 14, b - .04); m(e, F, 12, 16); fist and blob(F, 27, b + .06, 8); return F
    def leg(H_, f, b): f = np.array(f, float); k = (H_ + f) / 2 + (-7, 6); rock([H_ + (-17, 0), H_ + (17, 0), k + (14, 0), f + (17, 14), f + (-15, 14), k + (-14, 0)], b=b); rock([f + (-26, 0), f + (-20, 17), f + (16, 18), f + (22, 0)], b=b - .04, rd=8)
    arm(Tf, far, .30, 1); leg(hip + sd * 20, back, .30); leg(hip - sd * 16, foot, .42)
    t = rock([hip - sd * 34, hip - sd * 58 + up_ * 62, hip - sd * 44 + up_ * 112, hip + sd * 4 + up_ * 126, hip + sd * 48 + up_ * 108, hip + sd * 52 + up_ * 56, hip + sd * 32], b=.40, rd=26)
    for i in range(12): a = hip + sd * r.uniform(-40, 36) + up_ * r.uniform(10, 104); b = a + r.uniform(-13, 13, 2); c = b + r.uniform(-11, 11, 2); L.put(n.limb([a, b, c], (.9, .8, .4)) & t, 'coat', .2)
    ms = n.mask([[hip - sd * 46 + up_ * 110, hip + up_ * 127, hip + sd * 48 + up_ * 109, hip + sd * 38 + up_ * 98, hip + sd * 12 + up_ * 108, hip - sd * 14 + up_ * 97, hip - sd * 34 + up_ * 103]]) & t; n.paint(ms, 'leaf', .36, 5, .3)
    cp = hip + up_ * 70 - sd * 20; core(n, cp, 13, heart); sapling(n, hip + sd * 40 + up_ * 106); [vine(n, hip + sd * x + up_ * y, l, 3 * lean / 10, i) for i, (x, y, l) in enumerate(((-52, 60, 46), (-36, 6, 26), (46, 60, 54), (30, 8, 30)))]
    blob(hd, 25, .44, 8); rock([hd + (-26, 8), hd + (-24, 16), hd + (18, 15), hd + (20, 7)], b=.36, rd=4); e = hd + (-15, 0); L.put(n.limb([e + (-6, 0), e + (6, .5)], (4.2, 3.4)), 'void', .2)
    if eye: L.put(n.limb([e + (-4, 0), e + (2, .4)], (2.7 * eye, 2.3 * eye)), 'red', .72, .85); L.put(n.limb([e + (-3, .4), e + (-1, .4)], (1.2 * eye, 1.1 * eye)), 'glow', .95, .95)
    F = arm(Tn, near, .44, not broken)
    if not broken: vine(n, F + (6, -14), 22, 0, 7)
    if s > .5: outline(L)
    return n.at(F), n.at(e), n.at(cp)
if __name__ == '__main__':
    img = np.full((H, W, 3), (86, 74, 84), np.uint8); L = Layer(); giant(L, 370, 262, 1.); 
    for i, (w_, k) in enumerate(KIT.items()): fig(L, 36 + i * 50, 262 if i % 2 else 254, 1.25, w_, P(wind=.4, nh=(16, 54), fh=(-6, 42), ang=dict(aldric=62, voss=90, kaen=90).get(w_, 88), **k))
    q = seen(L); img[q] = compose([(L, 0, 0, 1.)])[q]; f = aldric_face(lid=.6, mouth=3); im2 = np.full((H, W, 3), (86, 74, 84), np.uint8); q = seen(f); im2[q] = compose([(f, 0, 0, 1.)])[q]; Image.fromarray(up(np.vstack([img, im2]), 3)).save(sys.argv[1])
