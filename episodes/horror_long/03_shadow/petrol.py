# Scene 4, "One lamp too many": the dead petrol station. Lamps click on towards him, a hat already standing in every pool; he kills them all but one.
from street3 import *
HY, EH = 72, 900.   # horizon row of the forecourt; eye 3 m up x lens 300
ISL = [(27., -2.6), (17.5, .6), (11.4, 2.7), (7.4, 4.1)]   # the islands: metres away, metres to the right of the middle
def pump(L, x, y, s):   # a tall old pump on its island; s = pixels a metre
    k = L.poly([(x - 1.5 * s, y + .22 * s), (x + 1.5 * s, y + .22 * s), (x + 1.35 * s, y - .02 * s), (x - 1.35 * s, y - .02 * s)]); L.put(k, 'white', .42); L.add(k & (L.yy > y + .10 * s), -.16)
    k = L.rect(x + .1 * s, y - 1.75 * s, .8 * s, 1.75 * s); L.put(k, 'plum', .44); L.rim(k, -1, 0, .18, -.2); L.put(L.rect(x + .2 * s, y - 1.6 * s, .6 * s, .45 * s), 'white', .56); L.put(L.line([(x + .5 * s, y - 1.38 * s), (x + .36 * s, y - 1.52 * s)], 1), 'void', .4); L.put(L.ell(x + .5 * s, y - 2.02 * s, .3 * s, .3 * s), 'white', .6); L.put(L.rect(x + .22 * s, y - 1.0 * s, .56 * s, max(1, .06 * s)), 'metal', .6)
    q = np.linspace(0, 1, 12); L.put(L.line([(x + (.9 + .5 * np.sin(np.pi * u)) * s, y - (1.2 - .9 * u + .4 * np.sin(np.pi * u) * -1) * s) for u in q], max(1, round(.06 * s))), 'void', .4)
def pole(L, x, y, s, a):   # the lamp over it
    k = L.rect(x - .45 * s, y - 4.6 * s, max(1, .12 * s), 4.6 * s); L.put(k, 'metal', .5); L.put(L.line([(x - .4 * s, y - 4.55 * s), (x + .7 * s, y - 4.7 * s)], max(1, round(.1 * s))), 'metal', .5); k = L.poly([(x + .2 * s, y - 4.75 * s), (x + 1.0 * s, y - 4.75 * s), (x + 1.25 * s, y - 4.42 * s), (x - .05 * s, y - 4.42 * s)]); L.put(k, 'roof', .5); L.rim(k, 0, -1, .2, -.1); q = L.ell(x + .6 * s, y - 4.38 * s, .42 * s, .17 * s); L.put(q, 'glow' if a > .05 else 'pale', .95 if a > .05 else .34, .95 * (a > .05))
@lru_cache(1)
def _yard():   # night sky, wall and shop behind, and the concrete, all unlit
    img = np.zeros((H, W, 3), np.float32); f = np.clip(YY / HY, 0, 1)[..., None]; img[:] = np.array((12, 21, 40)) * (1 - f) + np.array((52, 80, 106)) * f; img *= (1 + .16 * np.floor(blobs((H, W), 17, 70, 3) * 4 + BAYER) / 4)[..., None]; r = np.random.default_rng(3)
    for _ in range(60): x, y = int(r.integers(0, W)), int(r.integers(0, HY - 14)); img[y, x] = np.array((150, 175, 200)) * r.uniform(.4, 1)
    L = Layer(); [L.put(L.rect(x, HY - h, w, h + 4), 'fog2', .42) or L.put(L.poly([(x - 2, HY - h), (x + w / 2, HY - h - 14), (x + w + 2, HY - h)]), 'fog2', .36) for x, w, h in ((300, 46, 30), (350, 60, 38), (414, 40, 26), (452, 60, 42))]
    k = L.rect(-PAD, 26, 150, HY - 8); L.put(k, 'white', .50 + .07 * blobs(L.m.shape, 4, 20, 3)); L.rim(k, 1, -1, .12, -.1); L.put(L.rect(-PAD, 18, 160, 9), 'metal', .46); L.put(L.rect(10, 40, 60, 28), 'void', .44); L.put(L.rect(39, 40, 2, 28), 'metal', .4); L.put(L.rect(86, 38, 24, 50), 'wood2', .40); L.add(L.rect(-PAD, 78, 150, 12), -.08); return lay(img.astype(np.uint8), L, .62)
@lru_cache(1)
def _floor(): d = np.maximum(YY - HY, .5); z = EH / d; X = (XX - 240) * z / 300; b = blobs((900, 1400), 5, 60, 4), blobs((900, 1400), 6, 9, 2); i, j = (z * 40 % 899).astype(int), np.clip(X * 40 + 700, 0, 1399).astype(int); v = .42 + (.07 * b[0][i, j] + .05 * b[1][i, j]) * np.clip(d / 40, 0, 1); jt = (np.abs((X + 40) % 4 - 2) > 1.985 - .0012 * z) | (np.abs(z % 4 - 2) > 1.96); return X, z, v - .12 * jt * np.clip(d / 30, 0, 1), np.clip(b[0][i, j] * 1.8 - .5, 0, 1)
def yard(t, on, night=.34, shade=None, hats=True):
    """the forecourt; on = strength 0..1 of the four lamps, far to near; shade = mask of what lies on the ground -> picture, light on the ground"""
    X, z, v, wet = _floor(); l = np.zeros((H, W), np.float32); img = _yard().copy(); fl = [a * (1 - .05 * (np.sin(t * 27 + i * 5) > .93)) for i, a in enumerate(on)]; g = YY > HY + 1
    for (iz, ix), a in zip(ISL, fl): l += a * np.clip(1.25 - np.hypot((X - ix) / 3.4, (z - iz + .8) / 3.0), 0, 1) ** .9 * 1.25
    G = np.zeros((H, W), bool) if shade is None else shade & g; d = l * (1 - .93 * V.soft(G, .7)); q = np.clip(np.floor(v * (night * 1.9 + 1.25 * np.minimum(d, 1.3)) * 8 + (BAYER - .5) * .35), 0, 7).astype(np.uint8); img[g] = RAMP[MATS['white'], q][g]; img = V.mirror(img, HY + 2, wet * g * .8, 1.1, .35)
    for i, ((iz, ix), a, b) in enumerate(zip(ISL, on, fl)):
        s = 300 / iz; x, y = 240 + ix * s, HY + EH / iz; L = Layer(); pump(L, x - 2.3 * s, y, s); k = L.rect(x - 1.35 * s, y - 3.5 * s, 2.7 * s, 3.2 * s); L.put(L.rect(x - 1.2 * s, y - .4 * s, .16 * s, .5 * s) | L.rect(x + 1.04 * s, y - .4 * s, .16 * s, .5 * s), 'metal', .4); L.put(k, 'white', .60 + .05 * blobs(L.m.shape, 20 + i, 9)); L.rim(k, -1, -1, .16, -.3); pole(L, x + .1 * s, y, s, a); img = lay(img, L, night * 1.7 + .92 * b)
        if hats and a > .05:   # nobody casts it. It stands on the empty board before the light has settled
            M = S.stamp(np.zeros((H, W), bool), S.whistler(round(.0092 * s, 3), 0., 24, None, 5 * np.sin(t * .8 + i), .15, 1., 2 * np.sin(t * 1.3 + i)), x + .22 * s, y - .32 * s, True); img = darken(img, M & (np.abs(XX - x) < 1.32 * s) & (YY > y - 3.45 * s) & (YY < y - .34 * s), .90, .5)
    for (iz, ix), a in zip(ISL, fl):
        if a > .02: s = 300 / iz; x, y = 240 + (ix + .7) * s, HY + EH / iz - 4.38 * s; img = V.lamp(img, int(x), int(y), 60, .7 * a, max(1, int(.3 * s)), t, cone=0, h=max(1, int(.2 * s))); img = V.air(img, V.beam(x, y, .07 * a, t, .34, 260, None, HY + EH / iz + 20))
    return img, l
def rail(L, sw, y0=-20):   # gate bars, close, and the chain with its lock swinging from them
    for x in (40, 128, 352, 440): k = L.rect(x, -PAD, 13, 330); L.put(k, 'metal', np.clip(.62 - np.abs(L.xx - x - 4) * .05, .2, .8)); L.add(k & (blobs(L.m.shape, 4, 7) > .5), -.14)
    k = L.rect(-PAD, 26, 540, 15); L.put(k, 'metal', np.clip(.66 - np.abs(L.yy - 30) * .05, .2, .8)); L.add(k & (blobs(L.m.shape, 5, 7) > .5), -.12)
    for i in range(11): u = i / 10; a = np.radians(sw * (.7 + .5 * u)); x, y = 240 + 15 * i * np.sin(a) + 2 * np.sin(i), 44 + 14.5 * i * np.cos(a); link(L, x, y, i % 2, a)
    a = np.radians(sw * 1.25); x, y = 240 + 163 * np.sin(a), 44 + 161 * np.cos(a); k = (((L.xx - x) / 11) ** 2 + ((L.yy - y - 2) / 13) ** 2 <= 1) & (((L.xx - x) / 6.5) ** 2 + ((L.yy - y - 2) / 9) ** 2 > 1) & (L.yy < y + 4); L.put(k, 'metal', .74); k = L.poly([(x - 17, y + 3), (x + 17, y + 3), (x + 15, y + 30), (x - 15, y + 30)]); L.put(k, 'glow', np.clip(.38 - (L.xx - x) * .010, .1, .7)); L.rim(k, -1, -1, .2, -.2); L.put(L.ell(x, y + 14, 3, 3) | L.rect(x - 1, y + 14, 3, 9), 'void', .3); return x, y
def link(L, x, y, flat_, a):
    c, s = np.cos(a), np.sin(a); u, v = (L.xx - x) * c - (L.yy - y) * s, (L.xx - x) * s + (L.yy - y) * c
    k = (np.hypot(u / 8.5, v / 11.5) <= 1) & (np.hypot(u / 4., v / 7.) > 1) if flat_ else (np.abs(u) < 2.6) & (np.abs(v) < 11); L.put(sh(k, 1, 1), 'void', .4); L.put(k, 'metal', np.clip(.66 - u * .035 - v * .01, .2, .95))
HITS = {}
HITS['c4_keep'] = [('step', .05), ('step', .13), ('step', .21), ('step', .29), ('step', .37), ('gate', lambda T, c: c.word(14, 7) - .1), ('chain', lambda T, c: c.word(14, 7) + .4)]
def c4_keep(t, T, c):   # along the walls, round the light; then the dead station
    b = c.word(14, 7) - .35
    if t < b:   # back to the wall, he steps round the edge of a pool of light
        u = t / b; x = 60 + 118 * go(u, 0, .62) + 0 * u; k = (x - 60) / 6.5 % 8; back_ = go(u, .66, .74); x -= 13 * back_; w = B.walk(k, 2); w = B.add(w, hy=5, shrug=2); p = B.mix(w, B.P(-5, 6, -8, 1, 1, (-9, 0, 0), (7, 0, 0), (-10, 22), (8, 22), 3), max(go(u, .60, .68), .45)); F = put_wren(Layer(), x, LINE - 14, B.key(1, p), 'look' if u < .63 else 'scared', 1.)
        return street(452 + 26 * u, t, None, F, None, on=lambda n: 1. if n == 2 else 0., night=.38)
    V.begin(); q = (t - b) / (T - b); img, l = yard(t, (0, 0, 0, 0), .44); k = 8 * q * 1.5; x, z = -2.4 + 1.2 * q, 5.6 - .3 * q; F = put_wren(Layer(), 240 + x * 300 / z, HY + EH / z, B.key(1, B.add(B.walk(k, 7), hy=3)), 'look', round(300 / z / 122 * 1.52, 2)); img = lay(img, F, .72); L = Layer(); sw = 9 * np.sin(t * 2.2)
    for x0 in (418, 452): L.put(L.rect(x0, -PAD, 8, 330), 'metal', .5)
    L.put(L.rect(410, 60, 90, 8), 'metal', .5); [link(L, 435 + i * 8 * np.sin(np.radians(sw)), 72 + i * 12, i % 2, np.radians(sw)) for i in range(7)]; return V.grade(motes(lay(img, L, .5), t, .35))
HITS['c4_chain'] = [('chain', .02), ('chain', .30), ('chain', .60), ('chain', .88)]
def swing(t, a=11.): return a * np.sin(t * 2 * np.pi / 1.55)   # in time with the whistle
def c4_chain(t, T, c):   # the chain on the gate keeps time with the whistle; behind it he crosses the open yard
    V.begin(); img, l = yard(t, (0, 0, 0, 0), .46); q = t / T; x, z = -2.2 + 1.5 * q, 7.; F = put_wren(Layer(), 240 + x * 300 / z, HY + EH / z, B.key(1, B.add(B.walk((t * 2.1 * 4) % 8, 7), hy=2)), 'look', .56); img = near(lay(img, F, .8), .9); L = Layer(); a, y = rail(L, swing(t)); img = darken(img, sh(seen(L), 4, 3) & ~seen(L), .35, 3.); return V.grade(motes(lay(img, L, np.clip(1.05 - np.hypot((XX - 200) / 420, (YY - 90) / 300), .5, 1.)), t, .4))
CLK = (.10, .33, .53, .70)   # the four lamps
HITS['c4_lamps'] = [('lamp', x) for x in CLK] + [('step', .78), ('step', .84), ('run', .92)]
def warm(x): return 0. if x < 0 else (1., .25, .8, .5, 1.)[min(4, int(x * 16))]
def c4_lamps(t, T, c):   # clack. clack. Every lamp one nearer, and in every light a hat
    V.begin(); on = [warm(t - x * T) for x in CLK]; img, l = yard(t, on, .32); j = max([np.exp(-(t - x * T) * 5) for x in CLK if t > x * T] + [0]); back_ = go(t, .73 * T, .9 * T); x = 132 - 40 * back_; y = 246; k = 40 * back_ / 6.5
    p = B.mix(B.P(-1, 1, 3, 2, 0, (-7, 0, 0), (8, 0, 0), (-5, 23), (6, 23)), B.P(-7, 9, -6, -2, 1, (-10, 0, 0), (8, 0, 0), (-12, 16), (16, 0), 4, open=1), min(1, j * .7 + back_)); 
    if .02 < back_ < .98: p = B.mix(B.walk((8 - k) % 8, -5), p, .35)
    F = put_wren(Layer(), x, y, B.key(1, p), 'look' if j < .3 and not back_ else 'scared', 1.); M = np.zeros((H, W), bool)
    if sum(on) > .1: M = onground(sil(B.key(1, p), 1, 1.), x, y + 1, 196, .5 + .45 * on[3], 1.) & (YY > HY + 4); img = darken(img, M, .30 + .35 * on[3], 1.)
    return V.grade(motes(lay(V.contact(img, x + 2, y + 1, 24, 5), F, np.clip(.62 + .10 * sum(on) + .18 * on[3], 0, 1.)), t, .4))
@cached
def _wall():   # the side wall of the shop: whitewashed bricks, pipes, a grey box
    L = Layer(900, H); b, f = blobs(L.m.shape, 41, 44, 3), blobs(L.m.shape, 42, 6, 2); k = L.yy < 226; r = (L.yy // 11).astype(int); e = (L.yy.astype(int) % 11 == 0) | ((L.xx.astype(int) + r % 2 * 13) % 26 == 0); L.put(k, 'white', np.clip(.50 + .09 * b + .05 * f - .14 * e, 0, 1)); h = k & (b + .4 * f > .74); L.put(h, 'wood', np.where(e, .18, .44 + .08 * f)); L.add(L.yy > 196, -.10); L.put(L.yy >= 226, 'white', np.clip(.40 + .06 * f, 0, 1)); L.add(L.rect(-PAD, 226, 950, 2), -.2)
    for x in (250, 262, 640): k = L.rect(x, -PAD, 7, 252); L.put(k, 'metal', np.clip(.62 - np.abs(L.xx - x - 2) * .07, .2, .8)); [L.put(L.rect(x - 2, y, 11, 4), 'metal', .4) for y in (30, 120, 200)]
    paint_window(L, 90, 60, 90, 84, 71); return L
@lru_cache(1)
def wall_(): return flat(_wall())
def box(L, x, y, w, h, open_=0.):   # the grey fuse box, shut or torn open
    k = L.rect(x - 4, y - 4, w + 8, h + 8); L.put(k, 'metal', .5); L.rim(k, -1, -1, .2, -.25)
    if open_ < .1: k = L.rect(x, y, w, h); L.put(k, 'metal', .60 + .04 * blobs(L.m.shape, 3, 9)); L.rim(k, -1, -1, .16, -.2); L.put(L.rect(x + w - 9, y + h / 2 - 6, 4, 12), 'void', .4); L.put(L.poly([(x + w / 2, y + 10), (x + w / 2 - 7, y + 26), (x + w / 2, y + 24), (x + w / 2 - 4, y + 38), (x + w / 2 + 8, y + 20), (x + w / 2 + 1, y + 21)]), 'glow', .6)
    L.put(L.rect(x + w / 2 - 4, -PAD, 8, y + PAD - 3), 'metal', .46)
HITS['c4_wall'] = [('step', .08), ('step', .2), ('step', .32), ('step', .44), ('step', .56), ('hand', .72), ('metal', .93)]
def c4_wall(t, T, c):   # flat against the wall, the light coming after him, until his hand finds the box
    V.begin(); u = go(t, 0, .66 * T) * .55 + .45 * min(1, t / (.66 * T)); cam = 180 + 235 * u; x = 150 + 60 * u; q = go(t, .60 * T, .74 * T); k = 295 * u / 6.5 % 8; p = B.mix(B.add(B.walk(k, -7), hy=4, nhx=-9, nhy=-4), B.P(3, 5, -4, 3, 0, (-8, 0, 0), (9, 0, 0), (-9, 21), (25, -5), 2, open=1), q); p[B.I['open']] = 1
    edge = -120 + 250 * go(t, 0, T); L = Layer(); box(L, 262, 104, 62, 84); L = mv(L, 415 - cam, 0) if cam < 414 else L; M = np.zeros((H, W), bool); S.stamp(M, S.whistler(.62, 0., 30, None, 3 * np.sin(t), .1, 1.), edge - 76, 236); l0 = np.clip((edge + 26 - XX) / 34 + .5, 0, 1) * np.clip(1.3 - np.hypot((XX - edge + 90) / 260, (YY - 130) / 220), 0, 1)
    img, _ = lit(wall_(), [], .42, None, cam); im2, _ = lit(wall_(), [(edge - 60, 60, 460, 330, 1.2)], .3, M, cam); img = (img + (im2.astype(np.float32) - img) * np.floor(l0 * 5 + BAYER * .9).clip(0, 5)[..., None] / 5).astype(np.uint8); img = lay(img, L, .66, .4); F = put_wren(Layer(), x, 252, B.key(1, p), 'scared' if q < .5 else 'look', 1.); return V.grade(motes(lay(V.contact(img, x + 2, 253, 24, 5), F, np.clip(.68 + .4 * l0, 0, 1)), t, .4))
@cached
def _fuses():   # the inside of the box: porcelain fuses in rows, one big lever fuse, a small radio on the shelf below left
    L = Layer(); k = L.rect(-PAD, -PAD, 540, 330); b = blobs(L.m.shape, 41, 44, 3); e = (L.yy.astype(int) % 26 == 0) | ((L.xx.astype(int) + (L.yy // 26).astype(int) % 2 * 30) % 60 == 0); L.put(k, 'white', np.clip(.40 + .09 * b - .12 * e, 0, 1)); k = L.rect(150, 10, 296, 226); L.put(k, 'metal', .56); L.rim(k, -1, -1, .2, -.25); L.put(L.rect(160, 20, 276, 206), 'coat', .72 + .1 * blobs(L.m.shape, 6, 20)); L.add(L.rect(160, 20, 276, 7) | L.rect(160, 20, 7, 206), -.3)
    for y in (66, 122): L.put(L.rect(176, y, 160, 5), 'wood', .5)
    k = L.poly([(62, 26), (146, 12), (146, 236), (62, 254)]); L.put(k, 'metal', np.clip(.40 + (L.xx - 62) / 900 + .04 * b, 0, 1)); L.rim(k, 1, 0, .2, -.2); L.put(L.poly([(104, 70), (92, 104), (103, 101), (96, 134), (118, 94), (106, 97), (114, 68)]), 'glow', .55); return L
@lru_cache(1)
def fuses(): return flat(_fuses())
def fuse(L, x, y, big=0):   # porcelain with a brass cap; big = the main one with a handle
    if big: k = L.rect(x - 26, y - 46, 52, 92); L.put(k, 'red', .56); L.rim(k, -1, -1, .2, -.22); k = L.rect(x - 17, y - 62, 34, 124) & ~L.rect(x - 26, y - 46, 52, 92); L.put(k, 'glow', .42); k = L.rect(x - 16, y - 12, 32, 24); L.put(k, 'white', .74); L.rim(k, -1, -1, .16, -.3); return
    k = L.rect(x - 8, y - 14, 16, 28); L.put(k, 'white', np.clip(.80 - (L.xx - x) * .02, .3, .95)); L.rim(k, -1, -1, .1, -.25); L.put(L.rect(x - 6, y - 20, 12, 7) | L.rect(x - 6, y + 13, 12, 6), 'glow', .44); L.put(L.ell(x, y, 3, 3), 'red', .5)
FY = (.36, .84)   # the wrong fuse, the right one
HITS['c4_fuse'] = [('metal', .03), ('hand', .26), ('fuse', FY[0]), ('radio off', FY[0] + .01), ('hand', .66), ('bigfuse', FY[1])]
def c4_fuse(t, T, c):   # one hand, rows of fuses. The wrong one: only the radio dies. The big one
    V.begin(); a, b = FY[0] * T, FY[1] * T; img, l = lit(fuses(), [(60, 10, 520, 380, .74 * (1 - .06 * (np.sin(t * 27) > .9)))], .34); L = Layer(); F_ = [(190 + 34 * i, y) for y in (54, 110, 166) for i in range(5)]; w = 8; g1, g2 = go(t, a, a + .16), go(t, b - .05, b + .12)
    for i, (x, y) in enumerate(F_): i != w and fuse(L, x, y)
    k = L.rect(366, 40, 60, 150); L.put(k, 'metal', .34); L.rim(k, -1, -1, .16, -.2); ry, on = 200, t < a + .03   # the radio: a dial that glows
    k = L.rect(176, 192, 150, 40); L.put(k, 'wood', .50 + .05 * streaks(L.m.shape, 8)); L.rim(k, -1, -1, .2, -.2); L.put(L.rect(184, 198, 66, 27), 'wood2', np.where(L.xx.astype(int) % 5 < 2, .2, .46)); L.put(L.rect(258, 200, 60, 14), 'glow' if on else 'pale', .62 if on else .24, .62 if on else 0); L.put(L.rect(286 + 5 * np.sin(t * 3) * on, 200, 2, 14), 'eye', .5, .5 * on); L.put(L.ell(272, 222, 4, 4) | L.ell(304, 222, 4, 4), 'metal', .7); img = lay(img, L, np.clip(.62 + .5 * l, 0, 1.05), .45)
    wx, wy = F_[w]; px, py = wx + 40 * g1, wy + 14 * g1; bx, by = 396 + 34 * g2, 114 + 10 * g2; m = go(t, a + .55, .64 * T); come = go(t, .05 * T, .24 * T); L = Layer()
    if t < a + .6: fuse(L, px + 180 * go(t, a + .3, a + .6), py + 200 * go(t, a + .3, a + .6) ** 2)
    fuse(L, bx, by, 1); img = lay(img, L, .92, .5); pull = np.sin(np.clip((t - .70 * T) / (.14 * T), 0, 1) * np.pi * 3) * 2.5 * (t < b); hx, hy = (px + 74) * (1 - m) + (bx + 72) * m + 200 * (1 - come) + pull, (py + 34) * (1 - m) + (by + 40) * m + 90 * (1 - come)
    h = hand(152, .84, ('pinch', 'fist', .6 if m > .5 else .1), ((36, 18), (90, 50), (240, 150)), 1 if False else -1); img = lay(img, mv(h, hx - 240, hy - 135), .92); return V.grade(motes(img, t, .5))
HITS['c4_dark'] = [('power down', .12), ('tick', .5), ('tick', .75)]
def c4_dark(t, T, c):   # everything at once
    V.begin(); o = t - .12 * T; k = 1. if o < 0 else (.25 if o < .05 else .6 if o < .09 else 0.); img, l = yard(t, (k,) * 4, .36 if k else .42); F = put_wren(Layer(), 96, 246, B.key(1, B.mix(B.P(-4, 6, 6, 0, 2, (-8, 0, 0), (9, 0, 0), (-8, 18), (12, 12), 3), B.add(B.STAND, lean=2 + 1.5 * np.sin(t * 5)), go(t, .4 * T, .8 * T))), 'scared' if o < .5 else 'look', 1.)
    if o > 0:   # the wires still glow
        for iz, ix in ISL: s = 300 / iz; img = V.air(img, .5 * np.exp(-o * 2.4) * np.exp(-(((XX - 240 - (ix + .7) * s) / (.4 * s)) ** 2 + ((YY - HY - EH / iz + 4.38 * s) / (.16 * s)) ** 2)), np.array((1., .34, .1), np.float32))
    return V.grade(motes(lay(img, F, .66 + .3 * k), t, .4))
# ---------------------------------------------------------------- the drinks machine
def machine(L, x, y, h, a):   # rounded old drinks machine seen from the front, foot at y; a = its light burns
    w = h * .52; k = L.rect(x - w / 2, y - h + 8, w, h - 8) | L.ell(x, y - h + 12, w / 2, 12); L.put(k, 'metal', .54); L.rim(k, -1, -1, .2, -.25); g = L.rect(x - w * .38, y - h * .88, w * .76, h * .52); L.put(g, 'white' if a else 'pale', .94 if a else .28, .94 * a); n = 4
    for r in range(3):
        L.put(L.rect(x - w * .38, y - h * (.88 - .172 * (r + 1)) - 2, w * .76, 2), 'metal', .4)
        for i in range(n): c = x - w * .38 + w * .76 * (i + .5) / n; b = y - h * (.88 - .172 * (r + 1)) - 2; q = L.rect(c - h * .025, b - h * .10, h * .05, h * .10) | L.rect(c - h * .011, b - h * .145, h * .022, h * .05); L.put(q, ('red', 'leaf', 'wood')[(r + i) % 3], .56 if a else .24, .56 * a)
    L.put(L.rect(x - w * .38, y - h * .33, w * .76, h * .10), 'red', .5, .4 * a); q = L.rect(x - w * .26, y - h * .17, w * .52, h * .09); L.put(q, 'void', .3); L.put(L.rect(x + w * .28, y - h * .30, 3, 5), 'void', .2); L.put(L.rect(x - w / 2 + 2, y - 4, w - 4, 4), 'void', .3)
CB = np.array((.60, .86, 1.12), np.float32)
@lru_cache(1)
def _mback(): L = Layer(); plaster(L, 400, 'white', .50, 77); return flat(L)
HITS['c4_machine'] = [('hum', lambda T, c: c.word(15, 5) - .1), ('click', lambda T, c: c.word(15, 5) - .1)]
def c4_machine(t, T, c):   # relief. Then something hums behind him, and lights up his back
    on = c.word(15, 5) - .1; a = 0. if t < on else (1., .1, 0., .9, .4, 1.)[min(5, int((t - on) * 11))]; a *= 1 - .08 * (np.sin(t * 41) > .85); f = go(t, on + .2, on + .5); V.begin(); L = Layer(); machine(L, 404, 300, 270, a > .3)
    with cold():
        img, l = lit(_mback(), [(404, 120, 330, 260, 1.1 * a)], .30); img = tint(img, (.72, .92, 1.15)); img = lay(img, L, .5 + .3 * a); img = near(img, 1.3); img = V.air(img, .30 * a * np.exp(-np.hypot((XX - 404) / 90, (YY - 126) / 110) ** 2))
        A = face('half' if t < .9 and t > .4 else 'calm' if t < on + .2 else 'wide', 7 * f * (t > on + .3), 0, .9 - .2 * f, 'calm' if t < on else 'uneasy' if f < .9 else 'terrified', 'calm' if t < on + .3 else 'press', 0 if t < on + .7 else round(11 * go(t, on + .7, on + 1.1)), -70, 6 + round(1.5 * np.sin(t * 2.2)) - (3 if 0 < t - on - .2 < .12 else 0)); k = seen(A); li = np.where(k, .66 - .12 * a, 0); img = lay(img, A, li); e = V.soft(k & ~sh(k, -4, 1), .8) * k; img = np.clip(img + (np.array((150, 205, 240)) - img * .4) * (np.floor(e * 4 + BAYER * .8) / 4 * a * .8)[..., None], 0, 255).astype(np.uint8); return V.grade(motes(img, t, .4, col=(180, 210, 230)))
def shadowhand(x, y, s, ang, curl, spread=1.1, arm=None, d=1): return seen(claw(x, y, s, ang, curl, spread, arm, d=d))   # only its outline: nobody is there
@cached
def _court():   # forecourt from the side: wall behind, wide pale concrete in front
    L = Layer(); plaster(L, 132, 'white', .44, 58); L.put(L.yy >= 132, 'white', np.clip(.54 + .05 * blobs(L.m.shape, 9, 26, 3) + .03 * blobs(L.m.shape, 10, 6), 0, 1)); L.add(L.rect(-PAD, 126, 600, 6), -.16); L.add(L.rect(-PAD, 132, 600, 1), -.25)
    for y in (160, 206): L.add(L.rect(-PAD, y, 600, 1), -.14)
    for x in (60, 200, 340, 480): L.add(L.line([(240 + (x - 240) * .9, 132), (240 + (x - 240) * 1.9, 290)], 1), -.12)
    return L
@lru_cache(1)
def court(): return flat(_court(), .5)
HITS['c4_reach'] = [('hum', 0.), ('scrape', .2), ('scrape', .55), ('step', .86)]
def c4_reach(t, T, c):   # his own shadow lies across the whole yard, and long fingers are feeling for its feet
    V.begin(); j = go(t, .74 * T, .82 * T); x, y = 118, 168; fl = 1 - .07 * (np.sin(t * 43) > .85); g = go(t, 0, .8 * T); la = 82 + 5 * np.sin(t * 1.6) + 14 * j; M = onground(front(1, round(la), round(66 + 20 * j), 10, 0, 1.), x + 6, y - 2, -11, 2.12, .98); N = np.zeros((H, W), bool)
    p, q = np.array((330., 262.)), np.array((196., 226.)); h = p + (q - p) * g ** .8; cu = .30 + .22 * np.sin(t * 5.); N = shadowhand(h[0], h[1], .92, 158 + 4 * np.sin(t * 3.4), cu, 1.15, (h[0] + 190, h[1] + 60)); M2 = (M | N) & (YY > 130); L = Layer(); machine(L, 56, 166, 132, 1.)
    with cold(): img, l = lit(court(), [(70, 118, 520, 270, 1.15 * fl)], .30, M2); img = tint(img, CB); img = lay(img, L, .85, .5); img = V.air(img, .26 * fl * np.exp(-np.hypot((XX - 56) / 70, (YY - 80) / 70) ** 2)); P_ = B.mix(B.P(-1, 1, 2, 2, 0, (-7, 0, 0), (8, 0, 0), (-12, 20), (14, 18), 1), B.P(-10, 9, -20, -2, 2, (-13, 4, 20), (6, 0, -10), (-20, 6), (20, -8), 4, open=1), j); F = put_wren(Layer(), x, y, B.key(1, P_), 'ground' if False else 'look' if j < .1 and g < .5 else 'scared', .82); img = lay(V.contact(img, x + 2, y, 20, 4), F, tint_li(.80 * fl)); return V.grade(motes(img, t, .5, col=(180, 210, 230)))
def tint_li(a): return a
YK = (.40, .56, .74)   # two pulls, and the one that does it
HITS['c4_plug'] = [('run', .02), ('fall', .15), ('foot', .27), ('pull', YK[0]), ('pull', YK[1]), ('plug', YK[2]), ('hum off', YK[2])]
@cached
def _behind():
    L = Layer(); plaster(L, 234, 'white', .48, 83); L.put(L.yy >= 234, 'white', .40 + .06 * blobs(L.m.shape, 12, 9)); L.add(L.rect(-PAD, 234, 600, 2), -.2); k = L.rect(66, 176, 30, 34); L.put(k, 'white', .74); L.rim(k, -1, -1, .16, -.3); L.put(L.ell(75, 193, 2, 2) | L.ell(87, 193, 2, 2), 'void', .3)
    k = L.rect(286, -PAD, 260, 262); L.put(k, 'metal', .50 + .05 * blobs(L.m.shape, 13, 12)); L.rim(k, -1, 0, .22, 0); [L.put(L.rect(306, y, 130, 4), 'void', .4) or L.add(L.rect(306, y + 4, 130, 1), .16) for y in range(40, 120, 11)]; L.put(L.ell(372, 176, 34, 34), 'void', .5); [L.put(L.line([(372, 176), (372 + 32 * np.cos(a), 176 + 32 * np.sin(a))], 3), 'metal', .44) for a in np.arange(0, 6.28, .785)]; L.put((np.abs(np.hypot(L.xx - 372, L.yy - 176) - 34) < 2.4) | (np.abs(np.hypot(L.xx - 372, L.yy - 176) - 20) < 1), 'metal', .64); return L
@lru_cache(1)
def behind(): return flat(_behind())
def c4_plug(t, T, c):   # behind it, foot against the wall, the cable in his hand: out
    V.begin(); off = YK[2] * T; on = t < off; a = 1 - .10 * (np.sin(t * 43) > .85) - .5 * any(0 < t - y * T < .06 for y in YK[:2]) if on else 0.; r = go(t, 0, .13 * T); br = go(t, .16 * T, .28 * T); hv = max([np.sin(np.pi * np.clip((t - y * T + .05) / .42, 0, 1)) for y in YK[:2]] + [0]); fl = go(t, off - .02, off + .16)
    x = 262 - 106 * r + 7 * hv + 34 * fl; coil = B.P(-6, 14, 18, 1, 2, (-14, 0, 0), (6, 0, 0), (-12, 14), (20, 8), 1); push = B.P(-13 - 5 * hv, 15 - 2 * hv, -14 - 9 * hv, 2, 2, (-8, 0, 0), (15.5, 11, -40), (14 - 5 * hv, 10), (24 - 5 * hv, 8), 2); p = B.mix(B.mix(B.run(t * 14, 14), coil, r), push, br); p = B.mix(p, B.P(-20, 26, -34, 0, 0, (-6, 0, -20), (12, 8, -60), (-14, 12), (10, 2), 1), fl); d = -1
    with cold():
        img, l = lit(behind(), [(292, 250, 130, 150, .35 * a), (276, 60, 210, 320, .8 * a)], .36); img = tint(img, CB); e = np.floor(np.clip(1 - np.abs(XX - 283) / 20, 0, 1) * 5 + BAYER) / 5; img = V.air(img, .32 * a * e * (YY < 240))
        F = put_wren(Layer(), x, 250, B.key(d, p), 'reach' if br < .5 else 'scared' if hv > .3 or fl else 'alone', 1.); J = B.joints(*B.key(d, p)); h = (x + J['fw'][0] - 118 - 5, 250 + J['fw'][1] - 363 + 2)
        if br > .1:   # the cable: from the plug to his hand, on to the machine
            g = go(t, off, off + .25); px, py = (99, 193) if on else (99 + (h[0] - 99) * min(1, g * 1.6), 193 + 30 * np.sin(np.pi * g) + (h[1] + 20 - 193) * g); L = Layer(); q = L.line(wren.crv([(px, py), ((px + h[0]) / 2, (py + h[1]) / 2 + 9 * (1 - hv) * on), (h[0], h[1])], False), 3) | L.line(wren.crv([(h[0], h[1]), (x + 50, 246), (290, 236)], False), 3); L.put(sh(q, 1, 1), 'void', .3); L.put(q, 'coat', .84); k = L.rect(px - 4, py - 6, 12, 12); L.put(k, 'coat', .8); L.rim(k, -1, -1, .2, -.2); img = lay(img, L, .8)
        img = lay(V.contact(img, x, 251, 24, 5), F, .60 + .24 * a)
        if 0 <= t - off < .14: L = Layer(); r_ = np.random.default_rng(int(t * 30)); [L.put(L.line([(96, 193), (96 + r_.uniform(6, 34), 193 + r_.uniform(-22, 22))], 1), 'white', .9, .95) for _ in range(9)]; img = V.lamp(lay(img, L), 98, 193, 40, .5, 3, t, cone=0)
        return V.grade(motes(dust(img, t, x + 10, 250, t - off - .1, 40, 16, 2, (90, 112, 134)), t, .4, col=(180, 210, 230)))
HITS['c4_past'] = [('chain', .02), ('chain', .17), ('chain', .32), ('heavy', .38), ('heavy', .50), ('chain stop', .56), ('heavy', .63), ('heavy', .76), ('dust', .82)]
def c4_past(t, T, c):   # dark. The chain. Something very large goes by, and the chain hangs still
    b = .24 * T
    if t < b: V.begin(); img, l = lit(behind(), [(170, 20, 300, 330, .26)], .38); img = tint(img, (.72, .94, 1.22)); L = face('wide', -7 if t < .55 * b else 4, 0, .72, 'terrified', 'press', -9 if t < .55 * b else 3, -40, 8 + round(np.sin(t * 2.4))); return V.grade(motes(lay(near(img, 1.6), L, np.clip(.78 - (XX - 120) / 900, .5, .8)), t, .45, col=(180, 205, 230)))
    V.begin(); u = (t - b) / (T - b); stop = (.56 * T - b) / (T - b); sw = swing(t) * 1.2 * np.clip((stop - u) / .10 + .5, 0, 1) if u < stop else 0.; img, l = yard(t, (0, 0, 0, 0), .46); img = near(img, 1.2); cx = 600 - 880 * np.clip((u - .03) / .85, 0, 1) + 4 * np.sin(u * 30); M = np.zeros((H, W), bool)
    w = S.whistler(1.16, round(u * 26 % 8, 1), 40, None, -4, .3, .0, round(4 * np.sin(u * 26))); S.stamp(M, w, cx, 372 + 3 * np.sin(u * 40), True); k = V.soft(M, 1.6); img = (img * (1 - .90 * k[..., None])).astype(np.uint8) + (np.array((3, 5, 10)) * k[..., None]).astype(np.uint8); e = V.soft(M & ~sh(M, 2, 3), .7); img = np.clip(img + np.array((40, 62, 84)) * (e * .7)[..., None], 0, 255).astype(np.uint8)
    L = Layer(); rail(L, sw); lk = .80 - .34 * np.clip(k, 0, 1); img = lay(img, L, lk); f = u - stop - .16; img = V.grade(motes(img, t, .55, 60 if f > 0 else 24, 5, (190, 205, 215), 16.)); return img
# ---------------------------------------------------------------- the old man, still only an outline
@cached
def _back(): L = Layer(); plaster(L, 226, 'pale', .46, 91); L.put(L.yy >= 226, 'white', np.clip(.44 + .06 * blobs(L.m.shape, 14, 11, 3), 0, 1)); L.add(L.rect(-PAD, 226, 600, 2), -.2); k = L.rect(262, 26, 116, 200); L.put(k, 'wood2', .46); L.rim(k, -1, -1, .18, -.2); return L
@lru_cache(1)
def back_(): return flat(_back())
HITS['c4_door'] = [('latch', .10), ('creak', .16)]
def c4_door(t, T, c):   # a crack of warm light opens in the dark, and somebody in it
    V.begin(); o = .10 * go(t, .10 * T, .17 * T) + .90 * go(t, .20 * T, .56 * T); fl = 1 - .05 * np.sin(t * 13) * (np.sin(t * 3.1) > 0); x0, x1 = 270, 270 + 100 * o; img, l = lit(back_(), [(320, 130, 90 + 170 * o, 220, .5 * o * fl)], .34); g = YY - 226; w0, w1 = x0 - g * 1.5 * (1 if o else 0), x1 + g * .5
    k = (XX >= x0) & (XX < x1) & (YY >= 36) & (YY < 226); warm_ = np.clip(1.15 - np.hypot((XX - 330) / 120, (YY - 120) / 170), .3, 1); im = RAMP[MATS['glow'], np.clip(np.floor((.42 + .20 * warm_ * fl) * 8 + (BAYER - .5) * .6), 0, 7).astype(int)]; img = np.where(k[..., None], im, img); fan = np.clip((XX - w0) / 14, 0, 1) * np.clip((w1 - XX) / 14, 0, 1) * (g >= 0) * np.clip(1.2 - g / 62, 0, 1) * (o > .01); img = V.air(img, .55 * fan * fl * min(1, o * 3)); img = V.air(img, .10 * o * np.exp(-np.hypot((XX - 320) / 120, (YY - 130) / 130) ** 2) * ~k)
    s_ = go(t, .30 * T, .55 * T)
    if s_ > 0: import kitchen; w_ = go(t, c.on(16) - .2, c.on(16) + .3); L = Layer(); kitchen.old_man(L, 330 + 40 * (1 - s_), 228, -1, near=(10 + 16 * w_, 24 - 18 * w_ + 4 * w_ * np.sin(t * 9)), far=(10, 27), z=1.42, lean=14); L.m[~L.rect(x0, 36, max(1, x1 - x0) + 60, 194) | (L.xx > x1)] = 0; img = lay(img, L, np.clip(.86 - (XX - 300) / 300, .55, .95))
    L = Layer(); dw = 100 * (1 - o); k = L.rect(x1, 34, 372 - x1, 192); L.put(k, 'plum', .42 + .05 * streaks(L.m.shape, 9, axis=0)); L.rim(k, -1, 0, .2, 0); L.put(L.ell(min(366, x1 + 10), 134, 3, 3), 'metal', .7); img = lay(img, L, .55 + .5 * o)
    tn = go(t, .16 * T, .26 * T); up_ = go(t, c.on(16) + .5, c.off(16) + .3); p = B.mix(B.P(-6, 17, 24, 0, 4, (-8, 0, 0), (9, 0, 0), (10, 10), (15, 4), 4), B.P(-1, 5, 10, 3, 0, (-9, 0, 0), (9, 0, 0), (-6, 21), (12, 16), 1), .55 * tn + .45 * up_); F = put_wren(Layer(), 128 + 10 * up_, 252, B.key(1, p), 'scared' if tn < .5 else 'look', 1.); q = np.zeros((H, W), bool)
    if o > .2: q = onground(sil(B.key(1, p), 1, 1.), 128, 252, 188, .9, .7) & (YY > 228); img = darken(img, q, .35 * o, 1.4)
    img = lay(V.contact(img, 130, 253, 24, 5), F, np.clip(.60 + .42 * o * np.clip((XX - 90) / 70, .2, 1), 0, 1.)); return V.grade(motes(img, t, .3 + .3 * o))
