import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../08_umbrella', '../06_pole_41', '../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# Whistler Part 1, the same road from the front: Wren comes towards us, and the lamps behind him go out one by one. x in metres to the right, z in metres away from us.
import road as R, wall as A, shadow as S
from face import flick, go
from functools import lru_cache
from PIL import ImageFilter
from engine import light as V
FO, HOR = R.FO, 150; EYE = 1.6; XW, HW = 1.55, 3.0               # the wall on his left: how far to the side, how high
OUT = .42                                                         # street: the lamp behind him goes out
K = (.30, .56, .82)                                               # chase: a note stops, a lamp goes out
XL = -2.1                                                         # the lamps stand in a row on the other side
@lru_cache(1)
def _geo():
    X, Z = R.ground(HOR, EYE, 0.); zw = np.where(XX > 136, XW * FO / np.maximum(XX - 135, 1), 1e3); up_ = EYE - (YY - HOR) * zw / FO; w = (XX > 136) & (up_ > 0) & (up_ < HW) & (zw < 60); return X, Z, zw, up_, w, (YY > HOR + 1) & ~w
def street(t, off, lamps, shade=None, dim=1., wall=True, xl=XL, front=0.):   # wall=False: an open wet road; off = metres already run; lamps = [(z, strength 0..1)]; shade = mask on the ground
    X, Z, zw, U, w, g = _geo(); w, g = (w, g) if wall else (w & False, YY > HOR + 1); f = flick(t); img = R._sky(int(t * 6), HOR).astype(np.float32) * (.30 + .45 * max([a for _, a in lamps] + [0])); lit = np.zeros((H, W), np.float32)
    fu, fv = ((np.where(w, zw, Z) - off) / .42 + (np.floor(U / .15) % 2) * .5) % 1, (U % .15) / .15; edge = lambda q: np.clip((.16 - q) / .16, 0, 1) - np.clip((q - .84) / .16, 0, 1); near = np.clip((11 - np.where(w, zw, Z)) / 5, 0, 1); gx, gz = edge((np.abs(X) % .8) / .8), edge(((Z - off) % 1.1) / 1.1)   # bricks and slabs have rounded edges
    lean = lambda z: 1 + near * np.where(w, .42 * edge(fu) * np.sign(zw - z) + .30 * edge(fv) * -np.sign(1.7 - U), .34 * gz * np.sign(Z - z) + .16 * gx)
    ao = np.where(w, 1 - .55 * np.exp(-np.maximum(U, 0) / .28) - .35 * np.exp(-np.maximum(HW - U, 0) / .22), 1 - .60 * np.exp(-np.maximum(XW - X, 0) / .30) * wall)   # dark where wall and ground meet
    for z, a in lamps:
        if a > 0: lit = np.maximum(lit, a * lean(z) * np.where(w, np.clip(1.15 - np.hypot((zw - z) * .62, (U - 1.7) * .75) / 2.5, 0, 1), np.clip(1.15 - np.hypot(X - xl - 1.3, (Z - z) * .75) / 3.0, 0, 1)) ** .9)
    if front: lit = np.maximum(lit, front * np.clip(1.3 - (np.abs(X) / (1.5 + .16 * Z)) ** 2, 0, 1) / (1 + .05 * Z))   # headlights where we stand
    if shade is not None: lit = lit * (1 - .94 * V.soft(shade & g, 1.3))
    zz = np.where(w, zw, Z); row = np.floor(U / .15); u = (zz - off) / .42 + (row % 2) * .5; b = R._hash(np.floor(u), row); seam = ((U % .15) < .02) | ((u % 1) < .07)
    o = np.zeros((H, W, 3), np.float32); o[w] = (np.array((122, 92, 78)) * (.62 + .34 * b - .30 * (seam & (zw < 9)))[..., None])[w]
    v = zz - off; s = ((v % 1.1) < .05) | ((np.abs(X) % .8) < .03); n = R._hash(np.floor(X * 14), np.floor(v * 6)); o[g] = (np.array((96, 104, 118)) * (.70 + .20 * n - .30 * (s & (Z < 12)))[..., None])[g]
    q = np.sin(X * 3.1 + v * .7) + .8 * np.sin(X * 1.3 - v * 1.9 + 1) + .4 * np.sin(X * 9 + v * 5.3); wet = np.clip((q - .75) * 3, 0, 1) * g * wall; o *= (1 - .45 * wet)[..., None]; o[w & (R._hash(np.floor(u * 4), np.floor(U / .05)) > .94) & (zw < 9)] *= .62; dirt = np.exp(-np.maximum(U, 0) / (.35 + .2 * np.sin(v * 1.7))) * w; o *= (1 - .35 * dirt)[..., None]   # puddles, chipped bricks, dirt that has climbed the wall
    crack = np.abs(X + .30 * np.sin(v * 1.3) + .12 * np.sin(v * 4.1) + .05 * np.sin(v * 11) + .35) < .012 + .004 * Z; o[crack & g & (Z < 9) & (np.sin(v * .9) > -.2)] *= .5
    if not wall: o[g] = (np.array((74, 88, 108)) * (.80 + .24 * n)[..., None])[g]; c = g & (np.abs(X) < .07) & (v % 2.4 < 1.3); o[c] = (176, 168, 140); c = g & (np.abs(X) > R.SIDE); o[c] = o[c] * (.55, .75, .60)
    k = w | g; L = np.floor(np.clip(lit, 0, 1) * 9 + (BAYER - .5) * .9) / 9; q = o * (.10 * ao + 1.08 * L * (.4 + .6 * ao) * f)[..., None] * np.array((1.12, .98, .76)) + np.array((4, 8, 15)); h = np.exp(-np.maximum(zz - 12, 0) / 14)[..., None]; img[k] = (q * h + np.array((10, 18, 28)) * (1 - h))[k]; img = np.clip(img * dim, 0, 255).astype(np.uint8)
    if wall:   # the wet gives back the lamps and the sky
        s_ = sum((a * np.exp(-np.abs(XX - 135 - (xl + .7) * FO / z) / (4 + 30 / z)) * np.clip((YY - HOR - EYE * FO / z) / 10, 0, 1) * np.exp(-np.maximum(YY - HOR - EYE * FO / z, 0) / 120) for z, a in lamps if z > .9 and a > .01), np.zeros((H, W))); img = V.air(img, (s_ * (.05 + .22 * wet) + .035 * wet * (.3 + lit)) * dim * f)
    if not wall:   # the lamps shine in the wet
        for z, a in lamps:
            if z > .9: x, y = 135 + (xl + .7) * FO / z, HOR + EYE * FO / z; q = np.exp(-((XX - x - np.round(1.6 * np.sin(YY / 3. + t * 5))) / max(1.5, 60 / z)) ** 2) * np.clip((YY - y) / 14, 0, 1) * np.clip(1.15 - (YY - y) / (640 / z + 60), 0, 1) * a * .55; img = np.clip(img + (np.floor(q * 6 + BAYER * .7) / 6)[..., None] * (150, 112, 58), 0, 255).astype(np.uint8)
    for z, a in sorted(lamps, reverse=True):
        if not .9 < z < 60: continue
        x, y = 135 + xl * FO / z, HOR + EYE * FO / z; y1 = HOR + (EYE - 4.0) * FO / z; p = max(1, round(15 / z)); c = tuple(int(q) for q in np.array((12, 18, 27)) * min(1, 9 / z) + np.array((20, 32, 46)) * max(0, 1 - 9 / z)); xi, m, yi = int(x), int(.8 * FO / z), int(y1); img[max(0, yi):int(min(H, y)), max(0, xi - p):max(0, xi + p)] = c
        if yi > -3: img[max(0, yi):max(0, yi + p), max(0, xi):max(0, xi + m)] = c; l, e = xi + int(m * .5), xi + m + 1; img[max(0, yi + p):max(0, yi + 2 * p), max(0, l):max(0, e)] = np.array((26, 32, 40)) + np.array((229, 206, 144)) * a; img = V.lamp(img, (l + e) // 2, yi + p, int(300 / z + 14), .6 * a * min(1, 9 / z), max(1, int(m * .25)), t, cone=.10 if z < 9 else 0, h=2, end=y + 12) if a > .02 else img
    return img
def wren_(img, x, y, z, q, pose, li, lean=0., crouch=0.):
    m, s, e = A.bent(A._spr(z, q, pose), 340, 122 * z, lean, crouch); dx, dy = int(x) - 135, int(y) - 340; img = V.contact(img, x, y, 28 * z, 7 * z); m, s, e = (sh(q[:H], dx, dy) for q in (m, s, e)); k = m > 0
    s = s * V.body(k, 5 * z, 20, 60, .14) + V.gloss(m, s, 5 * z, 20, 60) * (e == 0); img[k] = RAMP[m, np.clip(np.floor(np.maximum(s * li, e) * 8 + (BAYER - .5) * .2), 0, 7).astype(np.uint8)][k]; r = k & ~sh(k, 1, 1); img[r] = np.minimum(255, img[r] * .55 + np.array((250, 190, 104)) * (.15 + .45 * li)).astype(np.uint8); return img
def street_(t, T):   # he stands still; behind him the farthest lamp goes out, then the next
    u = t / T; a = 1 - go(t, OUT * T, OUT * T + .08); b = 1 - go(t, OUT * T + .85, OUT * T + .93); return wren_(street(t, 0, [(3.2, 1.), (8., b), (13.5, a), (20, float(u < OUT * .5))]), 120, 446, 1.95, -1, 'look' if u < OUT else 'left' if t < OUT * T + .95 else 'scared', .95)
@lru_cache(60)
def _handmap(c):   # the shadow of his arm along the ground, 80 px a metre: fingertips at row 0, nearest to us
    im = Image.new('L', (200, 640)); d = ImageDraw.Draw(im); w = np.array((100., 118.)); S._limb(d, [(118, 640), (112, 330), w], (17, 11, 9)); S._hand(d, w, -90, c, 1.35, 78); S._limb(d, [w, w - (0, 14)], (9, 12)); return np.array(im.filter(ImageFilter.MaxFilter(9))) > 110
def flee(t, T):   # running at us, everything behind him going dark
    off = 5.2 * t; L = [(2.4 + 5.5 * i + off - 5.5 * j, i, j) for j in (0, 1) for i in range(4)]; z0 = 6.2 + .8 * t; return _run(t, off, [((1.5 + 5.5 * i + off) % 33, 0) for i in range(6)], z0 + 5 * (1 - t / T))
def _run(t, off, Z_, edge, shade=None, front=0.): return wren_(street(t, off, [(z, 1 - go(z, edge - .3, edge + .3)) for z, _ in Z_], shade, front=front), 122 + 5 * np.sin(int(t * 11) / 3 * np.pi + .5), 446, 1.95, 200 + int(t * 11) % 6, 'scared', .95, 7 * np.sin(int(t * 11) / 3 * np.pi + .5), 4 * (int(t * 11) % 3 == 0))   # over the foot that carries him; that knee gives
def chase(t, T):   # with every note a lamp less, and out of the dark comes a hat
    u = t / T; off = 5.0 * t; n = sum(u > k for k in K); q = max([k for k in K if u > k] + [0]); w = (u - q) * T; edge = (15., 10.5, 7.2, 4.2)[n]; z0 = np.interp(go(w, 0, .30), (0, 1), ((4.6, 3.4, 2.3)[n - 1], (3.4, 2.3, 1.05)[n - 1])) if n else 6.6 - 2. * u / K[0] ; shade = R.gmap(R.Cam(HOR, EYE), _handmap(round(.10 + .10 * np.sin(t * 9), 1)), -1.40 - .62 * go(z0, 1.6, 3.4), z0 - .12 * min(w, 1.5), 80)
    return _run(t, off, [((1.2 + 4.2 * i + off) % 25.2, 0) for i in range(6)], edge, shade, .55)   # a little light from our side, or nobody sees the hand
if __name__ == '__main__':   # python3 chase.py out.png name,name
    import time; o = []
    for n in sys.argv[2].split(','): a = time.time(); f = globals().get(n) or getattr(A, n); o.append(np.hstack([f(q * 3, 3.) for q in (.02, .2, .38, .5, .65, .8, .97)])); print(n, round((time.time() - a) / 7 * 1000), 'ms')
    Image.fromarray(np.vstack(o)).save(sys.argv[1])
