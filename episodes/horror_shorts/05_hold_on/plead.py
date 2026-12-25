import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# The two in the glass plead, closer than in two.py: beg (the frightened one, its palm flat on the pane), soothe (the kind one, fingertips resting on it). The real Wren says nothing.
import numpy as np, wren, two
from face import E_, got, blink, bump, go, breath, box_, motes
from two import COLD, SOFT, at, flip, paste, mirror, pane, edge
from wren import S, step, lock
# all times are shares of T
MOUTH_BEG = [(0, 'uneasy'), (.05, 'half'), (.10, 'open'), (.17, 'half'), (.23, 'uneasy'), (.36, 'half'), (.40, 'open'), (.48, 'half'), (.54, 'open'), (.61, 'half'), (.67, 'uneasy'), (.70, 'half'), (.75, 'open'), (.80, 'half'), (.85, 'uneasy')]   # Please. Don't leave me.
MOUTH_SOOTHE = [(0, 'smile'), (.05, 'half'), (.13, 'open'), (.21, 'half'), (.27, 'open'), (.33, 'half'), (.40, 'smile'), (.58, 'half'), (.62, 'open'), (.67, 'half'), (.71, 'open'), (.79, 'half'), (.84, 'smile')]                                       # It's all right. Let go.
FLAT = dict(t=[(4, 14, 13), (22, 29, 11.8), (39, 41, 9.8), (54, 49, 7.6)], i=[(48, 19, 9.6), (71, 25, 9), (89, 29, 8.2), (102, 32, 6.8)], m=[(52, 6, 9.6), (77, 7, 9), (97, 7, 8.2), (112, 7, 6.8)], r=[(48, -8, 9.4), (71, -12, 8.8), (89, -15, 8), (103, -17, 6.6)], p=[(40, -21, 8.8), (59, -29, 8), (72, -35, 7.2), (83, -39, 6)])   # spread and pressed flat
REST = dict(t=[(4, 14, 12.6), (22, 27, 11.2), (39, 36, 9.4), (53, 39, 7.4)], i=[(48, 19, 9.4), (68, 22, 8.6), (83, 23, 8), (94, 22, 7)], m=[(52, 5, 9.4), (74, 5, 8.6), (91, 4, 8), (103, 3, 7)], r=[(48, -9, 9.2), (69, -12, 8.4), (85, -13, 7.8), (97, -14, 6.8)], p=[(40, -22, 8.4), (56, -28, 7.6), (68, -31, 7), (78, -33, 6.2)])       # a little bent, only the tips touch

def palm(o, a, s, F, flat):   # its free hand from the inside, fingers up, thumb towards the face; what touches the glass is pressed pale
    L = Layer(); c, z = np.cos(np.radians(a)), np.sin(np.radians(a)); P = lambda u, v: (o[0] + s * (u * c + v * z), o[1] - s * (u * z - v * c))
    wren._hand(L, o, a, s, 1, F, [(*P(-34, 0), 27 * s), (*P(-90, 0), 33 * s), (*P(-160, 0), 40 * s)], [P(*p) for p in wren.CUFF], 87, '', 't', 1); k = L.m == MATS['skin']
    x, y = L.xx - o[0], o[1] - L.yy; u, v = (x * c + y * z) / s, (x * z - y * c) / s; q = (L.m == MATS['void']) & (u < 34) & (np.abs(v) < 26) & (v < 12 + .55 * u); L.put(q, 'skin', S(4)); k |= q; L.s[k & (L.s < S(3))] = S(4)   # inside a hand the ball of the thumb is a soft fold, no dark webs
    for q in F.values(): (x, y), r = P(*q[-1][:2]), q[-1][2] * s; step(L, k & L.ell(x, y, r * .75, r * .9), 1)
    if flat: [step(L, k & L.ell(*P(u, v), a_ * s, b * s), 1) for u, v, a_, b in ((48, 0, 24, 8), (22, 20, 10, 14), (20, -10, 8, 15))]
    return L
def wet():   # a tear that stays: a bright line on the lower lids
    L = wren.Layer()
    for sd in (-1, 1): x, y = wren.CX + sd * 34, wren.EY; L.put(lock(L, [(x - 10, y + 8), (x, y + 10), (x + 10, y + 8)], 2.4, .4, .4), 'white', S(7), .9)
    return L

def tilted(k, *a):   # mirror, the head leaning k to the left: whole pixels moved, nothing redrawn
    def lean(L): y, x = np.indices(L.m.shape); i = np.clip(y + np.round(k * (x - 160)).astype(int), 0, L.m.shape[0] - 1), np.clip(x - np.round(k * (y - 350)).astype(int), 0, L.m.shape[1] - 1); o = Layer.__new__(Layer); o.m, o.s, o.e = L.m[i], L.s[i], L.e[i]; return o
    two.flip = lambda q, L: got(('lean', k, q), lambda: lean(flip(q, L)))
    try: return mirror(*a)
    finally: two.flip = flip

def beg(t, T):   # Please. Don't leave me.
    u = t / T; z, x, oy = 1.8, 126, -166; B = box_(t, (-60, 256, 330), (-60, -8, 462), 1, round(1 - 2 * u)); dy = round(breath(t, 5) - 3 * bump(u, .30, .95))
    img = mirror(compose(B[:-1]), 'scared', z, x, oy, 14, 0, 0, at(MOUTH_BEG, u), 1, dy, .84); Z = (z, round(W - 1 - x - wren.CX * z), oy); tint, k, solid = COLD
    img = paste(img, [(flip((Z, 'wet'), E_(*Z, wet)), 0, dy, 1.)], solid, tint, k)
    img = paste(img, [(got('flat', lambda: palm((66, 492), 92, 1.3, FLAT, 1)), 0, round(2 * go(u, .3, 1)), 1.)], .95, tint, k)   # before the bars: it is on the far side of the pane
    return motes(edge(pane(img, B, 170), t, (1.42, 216, -40)), t)
def soothe(t, T):   # It's all right. Let go.
    u = t / T; B = box_(t, (-60, 6, 330), (-60, -8, 462), 2, round(1 - 2 * u)); tint, k, solid = SOFT
    img = tilted(.07, compose(B[:-1]), 'kind', 1.7, 158, -116, 5 * blink(t - .46 * T), 0, 0, at(MOUTH_SOOTHE, u), 1, round(breath(t, 1.8) + 3 * go(u, .4, .9)))
    return motes(pane(paste(img, [(got('rest', lambda: palm((84, 496), 80, 1.3, REST, 0)), 0, breath(t + .6, 1.8), 1.)], .92, tint, k), B, 206), t)

if __name__ == '__main__':   # python3 plead.py [folder]: contact sheet, time of a frame, shape and type
    import time; O = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/087405508710/scratchpad/p7/plead'; os.makedirs(O, exist_ok=True)
    assert at(MOUTH_BEG, .3) == at(MOUTH_BEG, .95) == 'uneasy' and at(MOUTH_SOOTHE, .5) == at(MOUTH_SOOTHE, .95) == 'smile'
    first = beg(0, 1.9)
    for f, T in ((beg, 1.9), (soothe, 2.1)):
        f(0, T); fr = [f(q * T, T) for q in (0, .12, .42, .64, .77, .97)]; n, tt = [], []; save(np.hstack(fr[:3]), f'{O}/{f.__name__}_a.png', 2); save(np.hstack(fr[3:]), f'{O}/{f.__name__}_b.png', 2); save(fr[2], f'{O}/{f.__name__}_full.png', 4)
        for i in range(int(T * FPS)): a = time.time(); n.append(f(i / FPS, T)); tt.append(time.time() - a)
        assert all(i.shape == (H, W, 3) and i.dtype == np.uint8 for i in n) and all((a != b).any() for a, b in zip(n, n[1:])), f.__name__   # something always moves
        d = [np.abs(a.astype(int) - b).mean() for a, b in zip(n, n[1:])]; print(f.__name__, 'slowest %.3f s, mean %.3f' % (max(tt), np.mean(tt)), 'biggest step %.1f at %.2f T' % (max(d), np.argmax(d) / len(n)), 'mean light %.0f' % np.mean(n))
    assert (beg(0, 1.9) == first).all() and not wren.f_mouth.cache_info().currsize and not wren.f_talk.cache_info().currsize   # no closer painting left in wren's own memory
