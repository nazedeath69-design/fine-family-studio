# Rough thumbnail of "It's Eating My Shadow", from the film's own drawings: python3 thumb.py out.png [a|b]
import sys; from whistler import *; import whistler as Wh
wren = tall('wren'); seen = lambda L: L.m[PAD:PAD + H, PAD:PAD + W] > 0
def shadow_of(L, foot, n, slant, x0):   # a figure's outline laid on the ground behind him: n = how long, slant = where it leans
    k = seen(L); o = np.zeros((H, W), bool); ys, xs = np.nonzero(k); h = ys.max() - ys.min()
    for y in range(foot, H):
        q = int(ys.max() - (y - foot) / n * h)
        if q < ys.min(): break
        c = np.arange(W); u = np.round((c - x0 - (y - foot) * slant) / (1 + (y - foot) / n * .5) + x0).astype(int); g = (u >= 0) & (u < W); o[y, c[g]] = k[q, u[g]]
    return o
def make(out, kind='a'):
    img = np.zeros((H, W, 3), np.float32); hz = 96; r = np.random.default_rng(3); X, Y = XX, YY
    l = np.clip(1.15 - np.hypot((X - 170) / 330, (Y - 150) / 190), 0, 1); g = blobs((H, W), 4, 5, 3) * .10 + streaks((H, W), 6, 3, 10) * .06
    v = np.clip(l * (1 + g), 0, 1); v = np.floor(v * 9 + BAYER * .9) / 9; img = np.array((250, 196, 112)) * v[..., None] + np.array((8, 16, 34)) * (1 - v[..., None])   # one hard warm light on the road
    crack = np.abs(Y - 170 - 14 * np.sin(X * .02) - 3 * np.sin(X * .13)) < .7; img[crack] *= .7; return img
def go(out, kind='a'):
    face = lambda: wren.merge(wren.f_back(), wren.f_head(), wren.f_eyes('wide', 5, -1, .62), wren.f_brows('terrified'), wren.f_mouth('open'), wren.f_hat(), wren.f_body())
    img = make(out); him = lift(face(), -52, -38); q = seen(him); c = np.zeros((H, W), bool)
    L = face(); m = (L.m > 0)[:, ::-1]; ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0)); m = m[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]; Z = .80
    v, h_ = (YY - 34) / Z, (XX - 236) / Z; pull = np.exp(-((YY - 78) / 26) ** 2) * np.clip((XX - 300) / 80, 0, 1); h_ = h_ - pull * 34 / Z   # his own outline on the wall; at the fingers it stretches like wet cloth
    a, b = np.round(v).astype(int), np.round(h_).astype(int); g = (a >= 0) & (a < m.shape[0]) & (b >= 0) & (b < m.shape[1]); k = np.zeros((H, W), bool); k[g] = m[a[g], b[g]]; u = blobs((H, W), 9, 9, 2) * 7
    for x, y, r in ((424, 160, 26), (420, 206, 34), (398, 250, 36), (352, 276, 32), (306, 280, 22)): k &= np.hypot(XX - x, YY - y) > r + u * .35   # what has been eaten already
    img[k] = (9, 11, 26); e = k & ~sh(k, 1, 1); img[e] = (52, 42, 52)
    for i, (x, y, r) in enumerate(((300, 262, 4), (330, 250, 3), (392, 250, 5), (420, 214, 4), (365, 256, 2), (442, 228, 2))): img[np.hypot(XX - x, YY - y) < r + u * .1] = (9, 11, 26)   # crumbs
    img = np.clip(img, 0, 255).astype(np.uint8); img[sh(q, 5, 3) & ~q] //= 3; img = np.where(q[..., None], compose([(him, 0, 0, np.clip(.84 + .4 * lamp(240, 60, 260), 0, 1.25))]), img)
    F = Layer(); p = Pen(F, 0, H, 1., 1, (-.7, -.6), 1.25); p.paint(p.limb([(560, 300), (500, 262), (462, 214)], (30, 21, 14)), 'coat', .5, 9, .3); p.paint(p.limb([(474, 228), (456, 204)], (12, 11)), 'pale', .62, 6); Pen(F, 456, H - 204, 2.1, 1, (-.7, -.6), 1.3).hand((0, 0), 194, .5, 1.1, 46, .62); outline(F)
    q = seen(F); img[sh(q, -5, 7) & ~q] //= 2; img = np.where(q[..., None], compose([(F, 0, 0, 1.)]), img)
    Image.fromarray(up(img, 4)).save(out)
if __name__ == '__main__': go(sys.argv[1])
