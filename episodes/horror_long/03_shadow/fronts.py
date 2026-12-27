# The painted house fronts of the main street, alone in this file so that the slow painting is only done again when it changes.
from town import *
from town import _door, _window
HT = 448
@cached
def _fronts():
    L = Layer(P, HT + 40); r = np.random.default_rng(31); x = 0; i = 0; big = blobs(L.m.shape, 2, 40, 3); fine = blobs(L.m.shape, 3, 5, 2); wins = []; roof = np.zeros(P, int); f = HT - 6
    while x < P:
        w = int(r.integers(180, 270)); w = P - x if P - x - w < 180 else w; mat = ('white', 'plum', 'pale', 'wood2', 'paper')[i % 5]; b = (.42, .46, .46, .46, .34)[i % 5]; top = int(r.integers(20, 110)); k = L.rect(x, top, w, f - top); L.put(k, mat, np.clip(b + .07 * big + .05 * fine, 0, 1))
        hole = k & (big + .5 * fine > .8); br = ((L.yy.astype(int) % 6 == 0) | ((L.xx.astype(int) + (L.yy.astype(int) // 6 % 2) * 6) % 12 == 0)); L.put(hole, 'wood', np.where(br, .16, .36 + .05 * fine)); L.add(hole & ~sh(hole, 1, 1), -.18)
        st = L.rect(x, f - 26, w, 26); L.put(st, 'white', np.clip(.30 + .06 * fine, 0, 1)); L.add(st & (((L.xx.astype(int) + (L.yy.astype(int) // 13 % 2) * 11) % 24 == 0) | (L.yy.astype(int) % 13 == 1)), -.14)
        L.put(L.rect(x - 2, top - 8, w + 4, 9), 'roof', .42); L.add(L.rect(x - 2, top - 8, w + 4, 2), .15); L.add(k & (L.yy < top + 8), -.14); L.add(L.rect(x, top, 2, f - top), -.24)
        d = x + int(r.integers(20, 34))
        for row in range(4):
            y = f - 122 - 100 * row
            if y < top + 14: continue
            for wx in range(d + 62 if row == 0 else x + 26, x + w - 42, 64): _window(L, r, wx, y, 36, 58, i * 7 + wx + row); wins.append((wx, y, 36, 58))
        _door(L, r, d, f, 38, 92, i); L.put(L.rect(x + w - 9, top, 4, f - top), 'metal', .36); roof[x:x + w] = top - 8; x += w; i += 1
    return L, wins, roof
