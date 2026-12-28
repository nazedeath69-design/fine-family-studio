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
held = lambda f, g, k: lambda n, h, v: f(Held(n, h, v, g, k))
SWORD, COMPASS, BOW, LAMP = held(Wp.sun, 12, .62), held(Wp.compass, 66, .86), held(Wp.bow, 56, .62), held(Wp.lantern, 46, .80)
def shield_(n):   # Dain's: wide, plain, dented. No sign on it
    k = n.mask([Wp.circ((0, 0), 19)]); n.paint(k, 'wood', .50, 8, .22); [L_ for L_ in [n.paint(n.limb([(a, -17), (a, 17)], (.5, .5)) & k, 'wood', .34, 1, ink=False) for a in (-10, -3, 4, 11)]]; e = k & ~n.mask([Wp.circ((0, 0), 16)]); n.paint(e, 'metal', .60, 2); n.paint(n.mask([Wp.circ((0, 0), 5.5)]), 'metal', .66, 4)
    [n.paint(n.limb([a, b], (.6, .4)), 'metal', .28, 1, ink=False) for a, b in (((8, 9), (13, 4)), ((-12, -4), (-7, -10)), ((-6, 12), (-3, 7)))]
SHIELD = held(shield_, 0, 1.)
def cape(mat, l=40):
    def f(n, hip, up, sd, w): T = hip + up * 29; a = T - sd * 7; n.paint(n.mask([[T + sd * 5, a, a - (4 + 6 * abs(w), l * .5 - 3 * abs(w)), a - (9 + 13 * w, l * (1 - .25 * abs(w))), a - (-6 + 9 * w, l * (1.04 - .2 * abs(w))), hip + sd * 5 + (0, 4)]]), mat, .48, 6, .3)
    return f
def plates(n, hip, up, sd, w, q): T = hip + up * 27; n.paint(n.limb([T - sd * 7 + up * 1, T - sd * 9 - up * 3], (5.4, 4.2)), 'glow', .58, 4); n.paint(n.mask([[T + sd * 6, T + sd * 8 - up * 12, T - sd * 1 - up * 16, T - sd * 7 - up * 11, T - sd * 5]]), 'glow', .52, 5); n.paint(n.limb([q(-7, 9), q(1, 10.6), q(8, 9)], (1., 1.2, 1.)), 'glow', .66, 1)
KIT = dict(kaen=dict(prop=SHIELD), aldric=dict(prop=SWORD, behind=cape('red', 46), over=plates), seris=dict(prop=COMPASS), voss=dict(prop=BOW, behind=cape('wood2', 34)), mirelle=dict(prop=LAMP))
def aldric_face(**k):   # close-up: gold plates, circlet, red cape
    x, y = k.pop('x', 0), k.pop('y', 0); L = face('aldric', **k).copy(); J = lambda *p_: [(240 + a, b) for a, b in p_]
    for sd in (-1, 1): part(L, shape(L, J((sd * 44, 246), (sd * 84, 236), (sd * 128, 246), (sd * 150, 300), (sd * 62, 300))), 'glow', 4 if sd > 0 else 3); part(L, shape(L, J((sd * 84, 262), (sd * 122, 262), (sd * 146, 300), (sd * 76, 300))), 'glow', 3 if sd > 0 else 2)
    part(L, shape(L, J((-50, 88), (-26, 76), (0, 73), (26, 76), (50, 88), (49, 95), (26, 84), (0, 81), (-26, 84), (-49, 95))), 'glow', 5); L.put(L.ell(240, 78, 4, 6), 'red', S(5)); return lift(L, round(x), round(y))
def rocks(n):   # rough stone, cut the same way every frame
    def rock(P, mat='metal', b=.42, rd=14): j = np.random.default_rng(int(abs(P[0][0] * 7 + P[0][1])) + 1); k = n.mask([[np.array(q) + j.uniform(-2.5, 2.5, 2) for q in P]]); n.paint(k, mat, b, rd, .26); return k
    def blob(c, R, b=.42, m=9, mat='metal'): return rock([np.array(c) + A(360 / m * i + 12) * R * (1 if i % 2 else .88) for i in range(m)], mat, b, R * .7)
    return rock, blob
def giant(L, x, y, s, near=(-70, 60), far=(60, 70), lean=0., foot=(-34, 0), eye=1., broken=0, d=1, li=1., back=(38, 0), tilt=0.):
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
    blob(hd, 25, .44, 8); rock([hd + (-26, 8), hd + (-24, 16), hd + (18, 15), hd + (20, 7)], b=.36, rd=4); e = hd + (-15, 0); L.put(n.limb([e + (-6, 0), e + (6, .5)], (4.2, 3.4)), 'void', .2)
    if eye: L.put(n.limb([e + (-4, 0), e + (2, .4)], (2.7 * eye, 2.3 * eye)), 'red', .72, .85); L.put(n.limb([e + (-3, .4), e + (-1, .4)], (1.2 * eye, 1.1 * eye)), 'glow', .95, .95)
    F = arm(Tn, near, .44, not broken)
    if s > .5: outline(L)
    return n.at(F), n.at(e), n.at(hip + up_ * 80 - sd * 50)
if __name__ == '__main__':
    img = np.full((H, W, 3), (86, 74, 84), np.uint8); L = Layer(); giant(L, 370, 262, 1.); 
    for i, (w_, k) in enumerate(KIT.items()): fig(L, 36 + i * 50, 262 if i % 2 else 254, 1.25, w_, P(wind=.4, nh=(16, 54), fh=(-6, 42), ang=dict(aldric=62, voss=90, kaen=90).get(w_, 88), **k))
    q = seen(L); img[q] = compose([(L, 0, 0, 1.)])[q]; f = aldric_face(lid=.6, mouth=3); im2 = np.full((H, W, 3), (86, 74, 84), np.uint8); q = seen(f); im2[q] = compose([(f, 0, 0, 1.)])[q]; Image.fromarray(up(np.vstack([img, im2]), 3)).save(sys.argv[1])
