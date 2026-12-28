# Six weapons, each in colour and as a black shape (it must be recognisable in black). python3 weapons.py out.png
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cast import *
def circ(c, r, a0=0, a1=360, k=26): return [np.array(c) + A(a) * r for a in np.linspace(a0, a1, k)]
W_ = lambda k, r: (r,) * k
def broom(n):   # Dain: a sweeper's broom, seven seals; under the straw band a gold chain shows: the shaft comes apart in three
    n.paint(n.limb([(0, 0), (0, 30)], (1.6, 1.6)), 'wood', .56, 1.5); n.paint(n.limb([(0, 34), (0, 62)], (1.6, 1.6)), 'wood', .56, 1.5); n.paint(n.limb([(0, 66), (0, 84)], (1.6, 1.6)), 'wood', .56, 1.5)
    for y in (32, 64): n.paint(n.limb([(0, y - 2.4), (0, y + 2.4)], (1.1, 1.1)), 'glow', .75, 1); [n.paint(n.limb([(-1.6, y + e), (1.6, y + e)], (1.1, 1.1)), 'glow', .5, 1) for e in (-3.4, 3.4)]
    for i in range(-4, 5): n.paint(n.limb([(0, 84), (i * 1.7, 94), (i * 3.3, 108 - abs(i) * .8)], (1.8, 1.7, .6)), 'paper', .48 + .06 * (i % 2), 1.3, .1)
    for y in (87, 91): n.paint(n.limb([(-3 - (y - 87) * .5, y), (3 + (y - 87) * .5, y)], (1, 1)), 'red', .45, 1)
    for i in range(7): y = 40 + i * 6.2 + 3 * (i > 3); s_ = 1 if i % 2 else -1; L_ = n.mask([[(s_ * 1.2, y), (s_ * 6.4, y - 1), (s_ * 7.4, y - 11), (s_ * 2.4, y - 10)]]); n.paint(L_, 'white', .84, 1.2); n.paint(n.limb([(s_ * 4, y - 3), (s_ * 4.8, y - 8)], (.6, .6)), 'red', .5, 1, ink=False)
def sun(n):   # Aldric / Gao: broad, gold, a sun cut out of it. All show
    bl = n.mask([[(-3.4, 24), (3.4, 24), (4.4, 60), (9.5, 84), (9, 96), (0, 110), (-9, 96), (-9.5, 84), (-4.4, 60)]]) & ~n.mask([circ((0, 88), 5)]); n.paint(bl, 'white', .72, 3); n.paint(n.limb([(0, 28), (0, 78)], (.9, .9)) & bl, 'glow', .6, 1, ink=False)
    for a in range(0, 360, 45): n.paint(n.limb([np.array((0, 88)) + A(a) * 6.4, np.array((0, 88)) + A(a) * 8.6], (.7, .5)) & bl, 'glow', .7, 1, ink=False)
    n.paint(n.limb([(0, 4), (0, 21)], (1.9, 1.9)), 'red', .42, 1.5); n.paint(n.limb([(-14, 27), (-8, 22), (0, 22), (8, 22), (14, 27)], (.9, 2, 2.6, 2, .9)), 'glow', .6, 2); n.paint(n.mask([circ((0, 1), 3.4)]), 'glow', .62, 2); n.paint(n.limb([(3, 2), (9, 3), (12, -3)], (.8, 1.3, 2)), 'red', .55, 1.5)
def compass(n):   # Seris: a pair of compasses as tall as she is. It draws the circles, so it drew the seal
    n.paint(n.limb([(0, 92), (-17, 6), (-18, 0)], (2.6, 1.9, .5)), 'metal', .62, 2); n.paint(n.limb([(0, 92), (15, 20)], (2.6, 1.9)), 'metal', .62, 2); n.paint(n.limb([(15, 20), (18, 5), (18.6, 1)], (2.5, 2.3, .6)), 'red', .5, 2)
    n.paint(n.limb([p for p in circ((0, 92), 38, 247, 294, 9)], W_(9, 1.)), 'glow', .62, 1); n.paint(n.mask([circ((0, 94), 6)]), 'glow', .6, 3); n.paint(n.mask([circ((0, 94), 2.4)]), 'red', .6, 1); n.paint(n.limb([(0, 99), (0, 110)], (1.7, 1.3)), 'metal', .6, 1.5)
def bow(n):   # Voss: no string. He pulls light out of the air, and it only comes when he means it
    c = [(-10, 4), (-6, 10), (3, 20), (9, 36), (6, 50), (4, 56), (6, 62), (9, 76), (3, 92), (-6, 102), (-10, 108)]; n.paint(n.limb([(-10, 4), (-10, 56), (-10, 108)], (.35, .35, .35)), 'glow', .95, 1, ink=False); n.paint(n.limb(c, (.8, 1.4, 2, 2.6, 2.2, 1.9, 2.2, 2.6, 2, 1.4, .8)), 'wood', .5, 2)
    n.paint(n.limb([(4.8, 51), (4, 56), (4.8, 61)], (2.7, 2.5, 2.7)), 'red', .42, 2); [n.paint(n.limb([(3, y), (3 - 9, y + s * 9), (3 - 7, y + s * 18)], (1.6, 1.8, .4)), 'white', .78, 1.5) for y, s in ((22, 1), (90, -1))]; n.paint(n.limb([(-10, 56), (24, 56)], (.6, .6)), 'glow', .95, 1, ink=False); n.paint(n.mask([[(23, 53.4), (30, 56), (23, 58.6)]]), 'glow', .95, 1, ink=False)
def lantern(n):   # Mirelle: a healer's lantern on a crook. The light heals; the crook pulls people out
    n.paint(n.limb([(0, 0), (0, 88)] + circ((9, 90), 9, 180, 20, 12), (1.7, 1.7) + W_(12, 1.6)), 'wood', .56, 1.6); n.paint(n.limb([(17.6, 92), (17.6, 85)], (.6, .6)), 'metal', .7, 1)
    n.paint(n.mask([[(11, 78), (24.2, 78), (17.6, 86)]]), 'metal', .5, 2); n.paint(n.mask([[(12.2, 62), (23, 62), (24, 77), (11.2, 77)]]), 'glow', .86, 6, .12); n.paint(n.limb([(17.6, 65), (17.6, 72)], (2, .5)), 'white', .98, 1, ink=False); [n.paint(n.limb([(a, 62), (b, 77)], (.6, .6)), 'metal', .45, 1) for a, b in ((12.2, 11.2), (17.6, 17.6), (23, 24))]
    n.paint(n.limb([(11.5, 60.5), (23.7, 60.5)], (1.5, 1.5)), 'metal', .5, 1.5); [n.paint(n.limb([(0, 58), (s * 4, 50), (s * 2.4, 42)], (1.1, 1.8, .7)), 'white', .8, 1.2) for s in (-1, 1)]
def bell(n):   # the Demon King: a temple bell on a pole. He never wanted to hit with it; it keeps the thing below asleep
    n.paint(n.limb([(0, 0), (0, 84)], (2.2, 2.2)), 'wood', .42, 2); n.paint(n.limb([(0, 86), (0, 106)], (1.8, 1.4)), 'metal', .5, 1.5); n.paint(n.limb([(-20, 92), (17, 92)], (2.4, 2.4)), 'metal', .5, 2)
    k = n.mask([[(-31, 70), (-29, 73), (-28, 90), (-25, 99), (-19, 102.5), (-13, 99), (-10, 90), (-9, 73), (-7, 70)]]); n.paint(k, 'metal', .60, 8, .3); [n.paint(n.limb([(a, y), (b, y)], (.8, .8)) & k, 'glow', .55, 1, ink=False) for a, b, y in ((-29, -9, 76), (-27, -11, 93))]; n.paint(n.mask([circ((-19, 84), 3.6)]), 'glow', .62, 2); n.paint(n.limb([(-19, 69), (-19, 65)], (1.6, 2.6)), 'metal', .4, 1.5)
    n.paint(n.mask([[(8, 83), (22, 81), (22, 103), (8, 101)]]), 'coat', .55, 5)
ALL = [(broom, 'DAIN', 'broom, 7 seals'), (sun, 'ALDRIC', 'sun sword'), (compass, 'SERIS', 'compasses'), (bow, 'VOSS', 'string of light'), (lantern, 'MIRELLE', 'lantern'), (bell, 'DEMON KING', 'bell hammer')]
def sheet():
    img = np.full((H, W, 3), (38, 54, 70), np.uint8); img[178:] = (150, 172, 180); cw = W // 6; dark = np.array((12, 14, 22), np.uint8)
    for i, (f, a, b) in enumerate(ALL):
        x = cw * i + cw // 2 + (6 if f is bell else -4 if f is lantern else 0); L = Layer(); f(Pen(L, x, 146, 1.16, 1, (-.5, -.8))); outline(L); q = seen(L); img[q] = compose([(L, 0, 0, 1.)])[q]
        L = Layer(); f(Pen(L, x, 254, .58, 1, (-.5, -.8))); img[seen(L)] = dark
    im = Image.fromarray(up(img, 4)); d = ImageDraw.Draw(im); F1, F2 = fnt(28, font='PressStart2P-Regular.ttf'), fnt(40, font='PixelifySans.ttf'); mid = lambda x, y, t, f, c: d.text((x - d.textlength(t, f) / 2, y), t, fill=c, font=f)
    for i, (_, a, b) in enumerate(ALL): x = (cw * i + cw // 2) * 4; mid(x, 624, a, F1, (246, 240, 222)); mid(x, 662, b, F2, (255, 214, 130))
    return im
if __name__ == '__main__': sheet().save(sys.argv[1])
