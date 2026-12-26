import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../07_quiet', '../06_pole_41', '../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# Whistler Part 2, the run: he runs towards us in the rain and the umbrella behind him is nearer at every look; then it stands in front of him. And the end: the long fingers on his shadow.
import road as R, chase as C, wall as A
from road import go
J = (.38, .60, .80)                                               # away: it is one lamp nearer
POP = .30                                                         # front: there it stands
GRIP = .50                                                        # mine_: the fingers close
def away(t, T):
    u = t / T; off = 5.2 * t; n = sum(u > j for j in J); img = C.street(t, off, [((1.5 + 5.2 * i + off) % 26, 1.) for i in range(5)], wall=False, xl=-3.1); z = (15., 8.6, 5.2, 3.2)[n]; w = (u - max([j for j in J if u > j] + [0])) * T; cam = R.Cam(C.HOR, C.EYE)
    img, b = R.holder(img, t, (-1.0, -1.15, -1.0, -.72)[n], z + .25 * min(w, 2.), cam, li=1.1, sc=1.15 if n == 0 else 1., a=.75, brel=min(1., w / .1) if n else 1.); img = R.splashes(img, t, cam, b); img = C.wren_(img, 146 + 3 * np.sin(t * 5), 446, 1.95, 200 + int(t * 11) % 6, 'scared', .85); return R.drops(img, t, 230, 3, None, .9)
def front(t, T):   # he stops dead: it stands right before him
    u = t / T; on = u > POP; img = R.scene(t, R.C0, R.mine(R.C0, .42, zl=2.2, t=t), back=.7); b = None
    if on: img, b = R.holder(img, t, -.22, 2.35 - .10 * go(u, POP, 1), li=1.12, a=1.)
    img, m = R.self_(img, t, 1.3, 206, drop=round(10 * (1 - go(u, 0, .16)) + 5 * go(u, POP, POP + .06))); return R.shot(img, t, m if b is None else b | m)
def mine_(t, T):   # from above: his shadow on the wet road, and the long fingers close round it
    u = t / T; g = go(u, .02, GRIP - .04); c = go(u, GRIP - .06, GRIP + .10); d = .30 * go(u, GRIP + .14, GRIP + .24) + .16 * go(u, GRIP + .27, GRIP + .33) + .18 * go(u, GRIP + .41, GRIP + .45) + .012 * np.sin(t * 29) * (u > GRIP + .1); cam = R.CS
    k = R.mine(cam, .30 - d, z0=1.55, zl=2.5, t=t) | R.gmap(cam, R.fingers(-1.45 + 1.25 * g - d, 1.5 + 1.45 * g, round(.05 + .75 * c, 2)), -4., 0., 80); return R.shot(R.scene(t, cam, k, lamps=(6.6,), back=.85), t, None, cam)
if __name__ == '__main__':
    import time; o = []
    for n in sys.argv[2].split(','): a = time.time(); f = globals().get(n) or getattr(R, n); o.append(np.hstack([f(q * 3, 3.) for q in (.02, .2, .42, .5, .65, .85, .97)])); print(n, round((time.time() - a) / 7 * 1000), 'ms')
    Image.fromarray(np.vstack(o)).save(sys.argv[1])
