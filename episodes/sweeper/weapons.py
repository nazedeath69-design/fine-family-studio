# Seven weapons, each in colour and as a black shape (it must be recognisable in black). python3 weapons.py out.png
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cast import *
def circ(c, r, a0=0, a1=360, k=26): return [np.array(c) + A(a) * r for a in np.linspace(a0, a1, k)]
W_ = lambda k, r: (r,) * k
def broom(n, seals=7):   # Dain: a sweeper's broom, seven seals; under the straw band a gold chain shows: the shaft comes apart in three
    n.paint(n.limb([(0, 0), (0, 30)], (1.6, 1.6)), 'wood', .56, 1.5); n.paint(n.limb([(0, 34), (0, 62)], (1.6, 1.6)), 'wood', .56, 1.5); n.paint(n.limb([(0, 66), (0, 84)], (1.6, 1.6)), 'wood', .56, 1.5)
    for y in (32, 64): n.paint(n.limb([(0, y - 2.4), (0, y + 2.4)], (1.1, 1.1)), 'glow', .75, 1); [n.paint(n.limb([(-1.6, y + e), (1.6, y + e)], (1.1, 1.1)), 'glow', .5, 1) for e in (-3.4, 3.4)]
    for i in range(-4, 5): n.paint(n.limb([(0, 84), (i * 1.7, 94), (i * 3.3, 108 - abs(i) * .8)], (1.8, 1.7, .6)), 'paper', .48 + .06 * (i % 2), 1.3, .1)
    for y in (87, 91): n.paint(n.limb([(-3 - (y - 87) * .5, y), (3 + (y - 87) * .5, y)], (1, 1)), 'red', .45, 1)
    for i in range(seals): y = 40 + i * 6.2 + 3 * (i > 3); s_ = 1 if i % 2 else -1; L_ = n.mask([[(s_ * 1.2, y), (s_ * 6.4, y - 1), (s_ * 7.4, y - 11), (s_ * 2.4, y - 10)]]); n.paint(L_, 'white', .84, 1.2); n.paint(n.limb([(s_ * 4, y - 3), (s_ * 4.8, y - 8)], (.6, .6)), 'red', .5, 1, ink=False)
STAR = [(-1, 44), (1, 53), (-1, 62), (1, 71), (-1, 80), (1, 89)]   # side and height of the six side branches; the point is the seventh
def legend(n, lit=1):   # what the broom hides. After the seven-branched sword of Isonokami, which people took for an odd halberd for centuries: night-blue steel, one branch for each seal, one star lit for each seal burned
    edge = [(-3.2, 27), (-3., 100), (0, 114), (3., 100), (3.2, 27)]; br = [[(s_ * 1.6, y - 5), (s_ * 5, y - 3.4), (s_ * 9.4, y + 1.6), (s_ * 10.4, y + 10), (s_ * 7, y + 4.4), (s_ * 1.6, y + 3)] for s_, y in STAR]
    k = n.mask([edge]); 
    for b in br: k |= n.mask([b])
    n.paint(k, 'jean', .44, 2.4, .24); n.L.put(k & ~sh(k, 1, 1), 'white', .78); n.paint(n.limb([(0, 30), (0, 106)], (.6, .4)) & k, 'glow', .45 + .45 * (lit > 0), 1, ink=False)
    for i, (x, y) in enumerate([(0, 36)] + [(s_ * 1.2, y - 1) for s_, y in STAR]):
        on = i < lit; r = 2.6 if on else 1.3; n.paint(n.mask([[(x, y + r * 1.5), (x + r * .45, y + r * .45), (x + r * 1.5, y), (x + r * .45, y - r * .45), (x, y - r * 1.5), (x - r * .45, y - r * .45), (x - r * 1.5, y), (x - r * .45, y + r * .45)]]), 'glow' if on else 'metal', .98 if on else .55, 1, ink=False)
    n.paint(n.limb([(0, 2), (0, 22)], (1.7, 1.7)), 'wood', .54, 1.5); [n.paint(n.limb([(-1.7, y), (1.7, y + 1.4)], (.8, .8)), 'red', .5, 1, ink=False) for y in (6, 10, 14, 18)]   # still the broom's own wood and red band
    [n.paint(n.limb([(0, 23), (s_ * 7, 23.5), (s_ * 12, 28 + 2 * a), (s_ * (13 - 3 * a), 33 + 4 * a)], (2.2, 1.8, 1.2, .3)), 'glow', .62 - .1 * a, 1.5) for s_ in (-1, 1) for a in (1, 0)]; n.paint(n.mask([circ((0, 24), 3.2)]), 'glow', .7, 2)
    for i in range(-2, 3): n.paint(n.limb([(0, 2), (i * 1.2, -3), (i * 2.4, -10 + abs(i))], (1.2, 1.2, .4)), 'paper', .52 + .06 * (i % 2), 1)   # the last of the straw is its tassel
    n.paint(n.limb([(-1.8, 1), (1.8, 1)], (1.1, 1.1)), 'glow', .55, 1)
def sun(n):   # Aldric / Gao: a sunrise. The guard is half a sun, its rays are the crossbar; the blade above it is slit like a window: beautiful, and half as strong as it looks
    P = [(-4.6, 30), (-4, 38), (-8.6, 43), (-4.6, 47), (-5.4, 74), (-7.4, 90), (0, 112), (7.4, 90), (5.4, 74), (4.6, 47), (8.6, 43), (4, 38), (4.6, 30)]   # ricasso with two parrying hooks, then the widening blade
    slit = n.limb([(0, 62), (0, 88)], (1.5, 1.9)); bl = n.mask([P]) & ~slit; n.paint(bl, 'white', .74, 3); n.paint(n.limb([(0, 34), (0, 57)], (1.5, 1.)) & bl, 'glow', .55, 1, ink=False); L_ = n.limb([(-4.6, 76), (-6., 90), (0, 109)], (.9, .9, .5)) & bl; n.L.add(L_, .2)
    n.paint(n.limb([(0, 5), (0, 22)], (1.8, 1.8)), 'red', .42, 1.5); [n.paint(n.limb([(-1.8, y), (1.8, y + 1.6)], (.6, .6)), 'glow', .6, 1, ink=False) for y in (8, 12, 16)]
    for a, r in ((0, 19), (28, 17), (56, 12.5), (124, 12.5), (152, 17), (180, 19)): u, v = A(a), A(a + 90); c = np.array((0, 24.)); n.paint(n.mask([[c + u * 6 + v * 2.3, c + u * r, c + u * 6 - v * 2.3]]), 'glow', .60, 1.5)
    n.paint(n.mask([circ((0, 24), 8, 0, 180) ]), 'glow', .66, 4); n.paint(n.mask([circ((0, 24.6), 3.6, 0, 180)]), 'red', .52, 2); n.paint(n.limb([(-8, 23.6), (8, 23.6)], (1.1, 1.1)), 'glow', .5, 1); n.paint(n.mask([circ((0, 2), 3.4)]), 'glow', .62, 2); n.paint(n.limb([(2, 2), (8, 1), (11, -6)], (.8, 1.3, 2)), 'red', .55, 1.5)
def staff(n):   # Seris: a small dragon grown out of charred wood, curled round an ember it can never bite. Three loose brass rings ring when she moves
    n.paint(n.limb([(-1, 0), (.8, 24), (-.8, 48), (0, 74)], (1.1, 1.8, 2., 2.3)), 'wood', .42, 2); n.paint(n.limb([(-1, 0), (0, 13)], (1.2, 1.9)), 'void', .45, 1)
    for y in (57, 75): n.paint(n.limb([(-3, y), (3, y)], (1.4, 1.4)), 'glow', .55, 1.5)
    n.paint(n.limb([(-2.6, 60), (2.6, 72)], (.8, .8)), 'red', .5, 1, ink=False); n.paint(n.limb([(2.6, 60), (-2.6, 72)], (.8, .8)), 'red', .5, 1, ink=False)
    c = np.array((3., 96.)); a_ = np.linspace(232, -60, 15); r_ = np.linspace(17, 11.5, 15); N = [(0, 76)] + [c + A(a) * r for a, r in zip(a_, r_)]
    for i in range(3, 13, 2): u = N[i] - c; u = u / np.hypot(*u); v = np.array((-u[1], u[0])); n.paint(n.mask([[N[i] + v * 2.6 + u * 1.5, N[i] + u * 7.5 + v * 2.4, N[i] - v * 2.2 + u * 1.5]]), 'red', .50, 1.5)   # the flame-shaped crest on its back
    n.paint(n.limb(N, (2.6,) + tuple(np.linspace(3.5, 2.3, 15))), 'red', .40, 3, .28); n.paint(n.limb([c + (np.array(p) - c) * .86 for p in N[1:]], W_(15, .7)), 'glow', .55, 1, ink=False)   # its gold belly
    n.paint(n.mask([[(15, 93), (8, 94.4), (4, 92.6), (-4.4, 93), (-5, 90.4), (3, 88.6), (-2.6, 85.6), (-1, 83.4), (7, 82), (15, 84)]]), 'red', .56, 3, .3)   # its head: jaws open towards the ember
    [n.paint(n.limb([(11, y), (16.5, y - 1.6), (21, y + .6)], (1.5, 1.1, .3)), 'glow', .62, 1) for y in (84.6, 89)]; n.paint(n.limb([(6.4, 91), (7.6, 91)], (1., 1.)), 'glow', .98, 1, ink=False)
    e = c + (-2.6, 4.4); n.paint(n.mask([[e + p for p in ((0, 8), (3, 3), (5, 0), (3.6, -4), (0, -5.6), (-3.6, -4), (-5, 0), (-2.4, 2))]]), 'glow', .74, 3, ink=False); n.paint(n.mask([circ(e + (0, -1.2), 2.3)]), 'white', .97, 1, ink=False)
    for i, (x, y) in enumerate(((5.4, 70), (6.4, 64), (5.2, 58))): o = np.array((x, y)); n.paint(n.mask([circ(o, 3.6)]) & ~n.mask([circ(o, 2.1)]), 'glow', .62 - .06 * i, 1)
def bow(n):   # Voss: two antlers of one stag. No string: he pulls light out of the air, and it only comes when he means it
    U = [(3, 62), (9.5, 72), (10, 84), (3, 97), (-6, 105), (-9.6, 113)]; m = lambda p: (p[0], 112 - p[1])
    n.paint(n.limb([(-9.6, 1), (-9.6, 56), (-9.6, 111)], (.35, .35, .35)), 'glow', .95, 1, ink=False)
    for f in (lambda p: p, m):   # each limb, with three tines pointing away from him
        for a, b, c in (((8.4, 71), (16, 74), (20, 82)), ((10, 83), (17, 88), (18.6, 96)), ((3.6, 96), (8.6, 102), (8.4, 109))): n.paint(n.limb([f(a), f(b), f(c)], (1.7, 1.4, .4)), 'paper', .66, 1.4)
        n.paint(n.limb([f(p) for p in U], (2.7, 2.7, 2.4, 1.9, 1.3, .6)), 'paper', .56, 2, .28); n.paint(n.limb([f((1.6, 98)), f((5, 95))], (1.2, 1.2)), 'grass', .5, 1)
    n.paint(n.limb([(3.4, 47), (1.6, 56), (3.4, 65)], (3., 2.6, 3.)), 'wood', .42, 2); [n.paint(n.limb([(-.6, y), (4.8, y + 1.2)], (.6, .6)), 'grass', .6, 1, ink=False) for y in (50, 54, 58, 62)]
    for x, y, h_ in ((5, 48, 13), (8, 47, 10)): n.paint(n.mask([[(x - 1.2, y), (x + 1.2, y), (x + 1.8, y - h_ * .6), (x, y - h_), (x - 1.8, y - h_ * .6)]]), 'grass', .55, 1.2)   # two feathers
    n.paint(n.limb([(-9.6, 56), (24, 56)], (.6, .6)), 'glow', .95, 1, ink=False); n.paint(n.mask([[(23, 53.4), (30, 56), (23, 58.6)]]), 'glow', .95, 1, ink=False)
def lantern(n):   # Mirelle: a healer's lamp hung in a crescent moon. Aldric carries the sun and burns, she carries the moon and heals
    n.paint(n.limb([(0, 0), (0, 74)], (1.6, 1.7)), 'wood', .60, 1.6); n.paint(n.limb([(0, 0), (0, 5)], (1.9, 1.9)), 'metal', .6, 1)
    c = np.array((4., 92.)); O = circ(c, 20, 62, 322, 30); I = circ(c + (5.4, 1.6), 15.6, 318, 66, 26); n.paint(n.mask([O + I]), 'white', .76, 3.5); n.paint(n.limb(circ(c, 17.6, 110, 262, 16), W_(16, .6)), 'jean', .62, 1, ink=False); n.paint(n.limb([(-3, 71), (0, 76), (3, 71)], (1.5, 1.8, 1.5)), 'glow', .58, 1.5)
    o = c + (9.4, 17.6); n.paint(n.limb([o, o - (0, 6)], (.7, .7)), 'metal', .7, 1); x, y = o[0], o[1] - 6
    n.paint(n.mask([[(x - 5.6, y - 3.4), (x - 2, y), (x + 2, y), (x + 5.6, y - 3.4)]]), 'metal', .52, 1.5); n.paint(n.mask([[(x - 4.8, y - 3.8), (x + 4.8, y - 3.8), (x + 5.4, y - 12), (x + 3.4, y - 16), (x - 3.4, y - 16), (x - 5.4, y - 12)]]), 'glow', .84, 5, .12); n.paint(n.limb([(x, y - 13.4), (x, y - 7.4)], (2., .5)), 'white', .98, 1, ink=False); [n.paint(n.limb([(x + a, y - 4), (x + a * 1.1, y - 12), (x + a * .7, y - 16)], (.6, .6, .6)), 'metal', .45, 1) for a in (-4.8, 4.8)]; n.paint(n.limb([(x - 4, y - 16.8), (x + 4, y - 16.8)], (1.1, 1.1)), 'metal', .5, 1)
    [n.paint(n.limb([(s * 1.6, 70), (s * (3 + i), 60), (s * (2.4 + i * 2), 50 - 3 * (s > 0))], (1., 1.2, 1.4)), 'jean', .55 + .1 * (s > 0), 1.2) for s, i in ((-1, 1), (1, 1))]   # ribbons, one for each person she healed
def bell(n):   # the Demon King: a temple bell on a pole. He never wanted to hit with it; it keeps the thing below asleep
    n.paint(n.limb([(0, 0), (0, 84)], (2.2, 2.2)), 'wood', .42, 2); n.paint(n.limb([(0, 86), (0, 106)], (1.8, 1.4)), 'metal', .5, 1.5); n.paint(n.limb([(-20, 92), (17, 92)], (2.4, 2.4)), 'metal', .5, 2)
    k = n.mask([[(-31, 70), (-29, 73), (-28, 90), (-25, 99), (-19, 102.5), (-13, 99), (-10, 90), (-9, 73), (-7, 70)]]); n.paint(k, 'metal', .60, 8, .3); [n.paint(n.limb([(a, y), (b, y)], (.8, .8)) & k, 'glow', .55, 1, ink=False) for a, b, y in ((-29, -9, 76), (-27, -11, 93))]; n.paint(n.mask([circ((-19, 84), 3.6)]), 'glow', .62, 2); n.paint(n.limb([(-19, 69), (-19, 65)], (1.6, 2.6)), 'metal', .4, 1.5)
    [n.paint(n.limb([(-19 + s_ * 5, 100), (-19 + s_ * 12, 105), (-19 + s_ * 11, 113)], (2.2, 1.8, .4)), 'coat', .6, 1.5) for s_ in (-1, 1)]; n.paint(n.limb([(-26, 71), (-23.5, 75.5), (-26, 79.5), (-23, 82)], (.9, .8, .7, .3)) & k, 'glow', .92, 1, ink=False)   # horns, and a crack: what it keeps asleep shines through
    n.paint(n.mask([[(8, 87), (14, 80), (24, 80), (21, 87), (25, 92), (21, 97), (24, 104), (14, 104), (8, 97)]]), 'coat', .58, 4); [n.paint(n.limb([(11, y), (18, y)], (.7, .7)), 'red', .5, 1, ink=False) for y in (88, 96)]
ALL = [(broom, 'DAIN', 'broom, 7 seals'), (legend, '... HIDES', 'sevenfold'), (sun, 'ALDRIC', 'sunrise sword'), (staff, 'SERIS', 'ember dragon'), (bow, 'VOSS', 'antler bow'), (lantern, 'MIRELLE', 'moon lamp'), (bell, 'DEMON KING', 'bell hammer')]
def sheet():
    img = np.full((H, W, 3), (38, 54, 70), np.uint8); img[178:] = (150, 172, 180); cw = W // 7; dark = np.array((12, 14, 22), np.uint8)
    for i, (f, a, b) in enumerate(ALL):
        x = cw * i + cw // 2 + (6 if f is bell else -4 if f in (lantern, bow) else 0); L = Layer(); f(Pen(L, x, 146, 1.16, 1, (-.5, -.8))); outline(L); q = seen(L); img[q] = compose([(L, 0, 0, 1.)])[q]
        L = Layer(); f(Pen(L, x, 254, .58, 1, (-.5, -.8))); img[seen(L)] = dark
    im = Image.fromarray(up(img, 4)); d = ImageDraw.Draw(im); F1, F2 = fnt(24, font='PressStart2P-Regular.ttf'), fnt(36, font='PixelifySans.ttf'); mid = lambda x, y, t, f, c: d.text((x - d.textlength(t, f) / 2, y), t, fill=c, font=f)
    for i, (_, a, b) in enumerate(ALL): x = (cw * i + cw // 2) * 4; mid(x, 624, a, F1, (246, 240, 222)); mid(x, 662, b, F2, (255, 214, 130))
    return im
if __name__ == '__main__': sheet().save(sys.argv[1])
