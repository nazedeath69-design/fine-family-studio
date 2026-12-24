# 68 years ago: left (Elsie at the stop, headlights), full (her face in the bus door, then the one empty seat), away (she waves, seen through the rear window).
# Characters, shelter and passengers come from the long film (film_art.art); rooms, road, rain and the door are painted here for the tall frame.
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
from functools import lru_cache
import wide
from bus import rr, stamp, blank
from film_art import art as _art
art = lru_cache(None)(_art)   # shared from here on: copy before painting on one
once = lru_cache(None)(lambda f, *a: f(*a))
GY, LX, LY = wide.GY, *wide.LAMP
ease = lambda x: (lambda c: c * c * (3 - 2 * c))(float(np.clip(x, 0, 1)))
bands = lambda g, n=5: np.floor(np.clip(g, 0, 1) * n + BAYER * .9) / n
grow = lambda k: k | sh(k, 1, 0) | sh(k, -1, 0) | sh(k, 0, 1) | sh(k, 0, -1)
flame = lambda t: 1 + .03 * np.sin(t * 5.1) + .015 * np.sin(t * 13)
S = lambda n: (n + .5) / 8
def part(L, k, mat, s): L.put(grow(k) & ~k, 'void', .3); L.put(k, mat, s); return k
def bloom(img, cx, cy, r, col=(255, 200, 110), a=.5, steps=5):   # px.bloom, worked out only where it shines
    x0, x1, y0, y1 = max(0, int(cx - r)), min(W, int(cx + r) + 2), max(0, int(cy - r)), min(H, int(cy + r) + 2)
    if x1 <= x0 or y1 <= y0: return img
    b = np.s_[y0:y1, x0:x1]; img = img.copy(); q = img[b]; d = np.clip(1 - np.hypot(XX[b] - cx, YY[b] - cy) / r, 0, 1) ** 1.6; d = np.floor(d * steps + BAYER[b] * .9) / steps * a
    img[b] = np.clip(q + (np.array(col) - q * .4) * d[..., None], 0, 255).astype(np.uint8); return img
def light(img, a, col): return np.clip(img + np.array(col) * a[..., None] * (1 - img / 340), 0, 255).astype(np.uint8)
def over(img, parts):   # painted layers on top of a finished picture
    k = np.zeros((H, W), bool)
    for L, dx, dy, _ in parts: k |= L.m[PAD - dy:PAD - dy + H, PAD - dx:PAD - dx + W] > 0
    y = np.flatnonzero(k.any(1)); img = img.copy()
    if len(y): img[k] = compose(parts)[k]
    return img

# ---------------------------------------------------------------- rain
def _px(img, x, y, c, a=1.):
    x, y = np.asarray(x).astype(int), np.asarray(y).astype(int); k = (x >= 0) & (x < W) & (y >= 0) & (y < H); a = np.broadcast_to(a, x.shape)[k][:, None]; img[y[k], x[k]] = (img[y[k], x[k]] * (1 - a) + np.array(c) * a).astype(np.uint8)
def rain(img, t, roof=True, a=1., n=300):   # heavy slanting rain; under the shelter it is dry, but the eaves drip and the road splashes
    img = img.copy(); r = np.random.default_rng(12); x, y0, v, q = r.uniform(-10, W + 90, n), r.uniform(0, H, n), r.uniform(330, 470, n), r.random(n); y = (y0 + v * t) % (H + 30) - 15
    for j in range(15):
        x1, y1 = x - (y + j) * .16, y + j; dry = (x1 > 24) & (x1 < 246) & (y1 > 170) & (y1 < GY) if roof else np.zeros(n, bool)
        _px(img, x1, y1, (150, 182, 198), a * np.where(dry | (j > 8 + 7 * q), 0, .30 + .30 * q))
    if roof:
        for i in range(46):   # splashes on kerb and road
            f = t * 2.4 + r.random(); p = np.random.default_rng([i, int(f)]); f %= 1; x1, y1, w = p.integers(4, W - 4), p.integers(GY + 9, H - 6), 1 + int(f * (3 + i % 3))
            _px(img, [x1 - w, x1 + w, x1 - w + 1, x1 + w - 1], [y1, y1, y1 + 1, y1 + 1], (134, 164, 184), a * .75 * (1 - f)); f < .3 and _px(img, [x1, x1 - 1], [y1 - 2, y1 - 3], (190, 210, 214), a * .7)
        for i, x1 in enumerate(range(16, 257, 9)):   # a string of drops from every shingle
            y1 = 176 + ((t * (170 + 13 * (i % 5)) + i * 77) % 190); _px(img, [x1] * 4, y1 + np.arange(4), (186, 208, 212), a * .7 * (y1 < GY - 4))
    return img

# ---------------------------------------------------------------- the stop of 68 years ago
def _sky():   # low torn clouds, no moon
    L = Layer(); b = blobs(L.m.shape, 3, 60, 3) + .5 * blobs(L.m.shape, 9, 22, 2); L.put(L.m == 0, 'sky', np.clip(.22 + .0016 * (L.yy + 10) + .13 * b, .04, .8)); return L
def stop(t, on=1.15, who=(), beam=0., push=0., rain_a=1.):   # who: [(Layer, dx, dy, own brightness)]; beam: extra light, HxW
    P = wide.parts(); fl = on * flame(t); sw = np.sin(t * 1.1) * 2; d = lambda k: round(push * k); g = d(12)
    pool = lamp(LX + g + sw, LY + 40, 170, fl, 1, 1.05); cone = lamp(LX + g + sw * 3, GY + 10, 135, .72 * fl, 1.25, .5)
    li = .32 + pool * 1.3 + cone * 1.2 + beam; near = .34 + pool * .8 + cone * 1.8 + beam; far = 1 + np.maximum(beam, 0) * .7; B = art('stop', 'shelter', 'then', False)
    pr = [(once(_sky), d(2), 0, 1), (P['w0'], d(3), 0, far), (P['w1'], d(6), 0, far), (P['w2'], d(9), 0, .92 + pool * .35 + beam), (P['ground'], g, 0, near), (B, g, 0, li), (P['bench'], g, 0, li)]
    pr += [(L, g + dx, dy, li * z) for L, dx, dy, z in who] + [(P['on'], g + round(sw * .5), 0, 1), (P['pole'], g, 0, .5 + pool * .7 + beam), (P['front'], d(20), 0, .9 + pool * .3 + beam * .6)]
    img = compose(pr, mirror=(GY + 15, H, P['wet'], .72)); x = LX + g + sw * .5
    img = bloom(img, x, 206, 62, (255, 186, 90), .38 * fl); img = bloom(img, x, 205, 13, (255, 236, 180), .6 * fl, 3)
    return rain(img, t, True, rain_a) if rain_a else img
def _waves():   # the raised hand goes over by two pixels
    o = art('people', 'elsie', 'wave').copy(); k = (o.yy < 171 + 112) & (o.xx > 252 - 105) & (o.m > 0)
    q = [np.where(k, getattr(o, f), 0) for f in 'mse']
    for f in 'mse': getattr(o, f)[k] = 0
    z = sh(k, 2, 0)
    for f, a in zip('mse', q): getattr(o, f)[z] = sh(a, 2, 0)[z]
    return o
def _wetstreaks(): return streaks((H, W), 95, 8, 34, keep=.4)
def _runs(): return streaks((H, W), 5, 3, 9, axis=0, keep=.5)
def _grain(): return streaks((H + 2 * PAD, W + 2 * PAD), 6, 5, 22)
def left(t, T):   # headlights come up the road from the right, sweep the trees and find her; her hand goes up
    u = t / T; f = ease((u - .10) / .42); up = .40; x = W + 260 - 258 * f; y = 322
    a = (x - XX); b = np.clip(a / 30, 0, 1) * np.clip(1.25 - a / 460, 0, 1) * np.clip(1.15 - np.abs(YY - y - a * .02) / (14 + a * .36), 0, 1) * f * (1 + .03 * np.sin(t * 9)); wet = np.exp(-((XX - 236) / 52) ** 2) * np.clip((YY - 384) / 14, 0, 1) * np.clip(1.25 - (YY - 384) / 100, 0, 1) * (once(_wetstreaks) > -.2) * f
    q = (u - up) * T; wave = q > 0; hop = -3 * np.sin(np.clip(q / .22, 0, 1) * 3.14) + 2 * np.sin(np.clip((q + .18) / .18, 0, 1) * 3.14) * (q < 0); br = -int(np.sin(t * 2.4) > .5)
    el = (once(_waves) if int(q * 5) % 2 else art('people', 'elsie', 'wave')) if wave else art('people', 'elsie', 'stand')
    img = stop(t, 1.15 - .10 * f, [(art('people', 'suitcase'), 52, 0, 1 - .12 * f), (el, 4, round(hop) if abs(hop) > .5 else br, 1. - .30 * f)], beam=.52 * b, push=.5 - u)
    img = light(img, bands(b * .95) * .34 + bands(wet) * .55, (255, 214, 140)); img = bloom(img, x, y + 2, 110, (255, 236, 184), .85 * f)
    return bloom(img, x, y + 2, 34, (255, 250, 220), 1. * f, 3)

# ---------------------------------------------------------------- the bus door, from the driver's seat
OX0, OX1, OY0, SILL = 30, 240, 52, 362
def _door():   # inside wall round the opening, both leaves folded back, two steps, the runner
    L = Layer(); sp = L.m.shape; st, g = blobs(sp, 21, 26, 3), streaks(sp, 22, 5, 20); hole = rr(L, OX0, OY0, OX1 - OX0, SILL - OY0 + 30, 9)
    L.put(L.m == 0, 'paper', np.clip(.74 - .0016 * np.abs(L.xx - 135) + .025 * g, 0, 1)); k = L.yy > 214; L.put(k, 'red', np.clip(.44 + .04 * g + .03 * st, 0, 1)); L.put(L.rect(-PAD, 210, 400, 5), 'metal', .72); L.add(L.rect(-PAD, 210, 400, 1), .16); L.add(L.rect(-PAD, 215, 400, 2), -.25)
    k = L.yy < 9; L.put(k, 'wood', np.clip(.44 + .05 * g, 0, 1)); L.put(L.rect(-PAD, 9, 400, 2), 'metal', .7); L.put(L.rect(-PAD, 11, 400, 1), 'void', .4)
    k = rr(L, 98, 18, 74, 22, 3); part(L, k, 'white', .74); L.rim(k, -1, -1, .12, -.22); L.text(106, 24, 'ROUTE 13', 'red', .5)   # enamel plate over the door
    for x in (103, 166): L.put(L.rect(x, 28, 2, 2), 'metal', .4)
    k = rr(L, OX0 - 7, OY0 - 7, OX1 - OX0 + 14, 420, 12); L.put(grow(k) & ~k, 'void', .3); L.put(k, 'metal', .60); L.rim(k, 0, -1, .2, -.2); L.rim(k, -1, 0, .16, -.2); L.put(rr(L, OX0 - 2, OY0 - 2, OX1 - OX0 + 4, 400, 10), 'void', .5)
    for f in 'mse': getattr(L, f)[hole] = 0
    for sd in (-1, 1):   # leaves folded against the frame: two narrow panels each
        X = lambda a, w: L.rect(OX0 + a if sd < 0 else OX1 - a - w, OY0, w, SILL - OY0) & hole
        for a, w, v in ((9, 7, .40), (0, 10, .56)):
            k = X(a, w); L.put(k, 'red', np.clip(v + .04 * st, 0, 1)); L.rim(k, -1, 0, .14, -.22); L.put(X(a + 2, w - 4) & (L.yy > OY0 + 14) & (L.yy < 236), 'fog3', np.clip(.52 + .1 * st, 0, 1)); L.put(X(a + 1, w - 2) & (np.abs(L.yy - 246) < 2), 'metal', .7)
        L.put(X(16, 2), 'void', .6)
    k = L.rect(-PAD, SILL, 400, 200); L.put(k, 'wood', np.clip(.32 + .05 * g, 0, 1))   # threshold, step, floor
    for j, (y, h) in enumerate(((SILL, 9), (406, 10))):
        q = L.rect(16 - 24 * j, y, 238 + 48 * j, h); part(L, q, 'metal', .68 + .04 * j); L.add(L.rect(-PAD, y, 400, 1) & q, .2); [L.add(L.rect(x, y + 4, 5, 2) & q, -.34) for x in range(-20, 290, 10)]
        z = L.rect(16 - 24 * j, y + h, 238 + 48 * j, 34 if j == 0 else 90); L.put(z, 'red' if j else 'wood', np.clip((.44 if j else .40) - .003 * (L.yy - y - h) + .04 * g, 0, 1)); L.add(z & (L.yy < y + h + 3), -.22)
    for x in (24, 243): L.put(L.rect(x, 416, 2, 90), 'glow', .30)
    for x, y0 in ((9, -PAD), (255, -PAD)):   # chrome poles near us
        k = L.rect(x, y0, 7, 520); part(L, k, 'metal', .58); L.add(L.rect(x + 1, y0, 2, 520), .24); L.add(L.rect(x + 6, y0, 1, 520), -.2); q = L.rect(x - 2, 208, 11, 9); part(L, q, 'metal', .5); L.add(q & ~sh(q, 0, 1), .2)
    return L
def _rail():
    L = Layer(); r = L.rect(214, 60, 6, SILL - 60); part(L, r, 'metal', .56); L.add(L.rect(215, 60, 2, 400) & r, .24); L.add(L.rect(219, 60, 1, 400) & r, -.2)
    for y in (66, 350): part(L, L.rect(212, y, 10, 6), 'metal', .5)
    return L
def _hand(dy):   # her left hand holds the rail of the door: yellow sleeve, small fingers round the chrome
    L = Layer(); k = L.poly([(204, 280), (225, 277), (231, 296), (236, 326), (238, 372), (200, 372), (201, 330), (202, 300)]); part(L, k, 'glow', S(4)); L.put(k & (L.xx < 208), 'glow', S(3)); L.put(k & (L.xx > 224) & ~sh(k, -4, 0), 'glow', S(5)); L.put(k & ~sh(k, -1, 0), 'glow', S(6))
    for p in ([(206, 300), (216, 303), (229, 297)], [(204, 326), (218, 324), (226, 316)], [(212, 350), (232, 344)]): z = L.line(p, 2) & k; L.put(z, 'glow', S(2)); L.put(sh(z, 0, 2) & k & ~z, 'glow', S(5))
    q = L.poly([(201, 275), (226, 272), (228, 281), (203, 285)]); part(L, q, 'glow', S(5)); L.put(q & (L.xx < 207), 'glow', S(3)); L.put(q & ~sh(q, 0, -2), 'glow', S(3)); L.put(q & ~sh(q, 0, 1) & (L.xx > 210), 'glow', S(6))
    k = L.poly([(206, 251), (212, 246), (222, 247), (226, 256), (225, 275), (207, 277)]); part(L, k, 'skin', S(4))
    for i, (x, w) in enumerate(((207, 17), (205, 20), (205, 20), (207, 16))):
        q = rr(L, x, 246 + 7 * i, w, 7, 3); part(L, q, 'skin', S(6)); L.put(q & (L.yy > 246 + 7 * i + 4), 'skin', S(5)); L.put(q & (L.xx > x + w - 6) & (L.yy < 246 + 7 * i + 4), 'skin', S(7)); L.put(L.rect(x + 1, 248 + 7 * i, 3, 3), 'skin', S(7)); L.put(L.rect(x + 1, 250 + 7 * i, 3, 1), 'plum', S(6))
    L.m[L.yy + dy >= SILL] = 0; return L
def face(t, T):   # T = length of this picture
    u = t / T; fl = flame(t); sad = u > .80; bl = min(abs(t - .24 * T), abs(t - .70 * T)) < .06; look = (0, -4) if u > .10 else (-2, -2); k = ease((u - .04) / .22); br = int(np.sin(t * 2.2) > .5)
    img = stop(t, 1., beam=.05, rain_a=0); img = (img * .80).astype(np.uint8); img = rain(img, t, False, .9, 260)
    dip = round(3 * np.sin(np.clip((u - .78) / .14, 0, 1) * 3.14)); e = art('people', 'elsie_bust', 'calm' if sad else 'hope', 0, look, 'shut' if bl else None, (0, round(4 - 6 * k) + dip + br), dx=-105, dy=78)
    grip = round(3 * ease((u - .30) / .10)) - round(ease((u - .42) / .08))
    img = dry = over(img, [(e, 0, 0, 1)]); img = rain(img, t + 7, False, .8, 90); img = drip(img, t, dip + br); k = ((XX - 135) / 62) ** 2 + ((YY - 200) / 66) ** 2 < 1; img[k] = dry[k]   # none on her face: they would look like tears
    img = over(img, [(once(_door), 0, 0, (.72 + lamp(135, 30, 380, .40) + lamp(135, 400, 170, .42, sy=.6)) * fl), (once(_rail), 0, 0, 1), (once(_hand, 3 - grip), 0, 3 - grip, 1)])
    y = np.arange(371, 406); src = 360 - (y - 371) * 2; k = np.clip(1 - np.abs(XX[y] - 135) / 96, 0, 1) * (once(_wetstreaks)[y] > .1); img[y] = np.maximum(img[y], (img[src] * (.62 * (k > .12))[..., None]).astype(np.uint8))   # the wet step holds her yellow
    r = np.random.default_rng(3); n = 40; q = (r.random(n) + t * r.uniform(1.1, 1.7, n)) % 1; x0 = r.uniform(44, 226, n)   # drops blown in over the sill
    x, y = x0 + (x0 - 135) * .2 * q + 8 * q, 352 + 70 * q ** 1.5; _px(img, x, y, (170, 196, 206), .7); _px(img, x, y - 1, (150, 180, 194), .5); return bloom(img, 135, -6, 90, (255, 200, 110), .34 * fl)
def drip(img, t, dy):   # beads gather on the rim of the hood and fall
    for i, (x, y) in enumerate(((66, 178), (74, 158), (199, 160), (58, 226), (207, 188))):
        p = 1.1 + .23 * i; q = ((t + i * .7) % p) / p; y1 = y + dy + (0 if q < .5 else int(((q - .5) / .5) ** 2 * 170)); y1 < 350 and _px(img, [x] * 3, [y1, y1 + 1, y1 + 2], (222, 236, 236), [.9, .9, .9 * (q > .3)])
    return img

# ---------------------------------------------------------------- the aisle of 68 years ago. x = 135 + X * s, y = HY + Y * s, s = 1 at the size the film paints its people
HY, WALL, FLOOR, CEIL, BACK, SQ = 70, 176, 232, 66, .29, 1.24   # SQ = size of the free seat
ROWS = (.35, .43, .53, .66, .82, 1.0, 1.52); COLS = (76, 134)
COATS = [('jean', .50), ('wood2', .52), ('roof', .46), ('wood', .42), ('metal', .42), ('coat', .74), ('plum', .44)]; HATS = 'fedora bowler wide fedora cap fedora bowler'.split()
def _room():
    L = Layer(); sp = L.m.shape; st, g = blobs(sp, 301, 26, 3), streaks(sp, 302, 4, 18); X, Y = L.xx - 134.5, L.yy - HY
    A = np.stack([np.abs(X) / WALL, Y / FLOOR, -Y / CEIL, np.full(sp, BACK)]); k, s = A.argmax(0), A.max(0); z = 1 / s; wx, wy = X / s, Y / s; far = np.clip((z - .8) / 2.4, 0, 1); wall, floor, ceil, back = (k == i for i in range(4)); wb = wall | back
    L.put(wb, 'paper', np.clip(.50 + .16 * far + .03 * st, 0, 1)); low = wb & (wy > 86); L.put(low, 'red', np.clip(.36 + .16 * far + .04 * g, 0, 1)); L.put(wb & (np.abs(wy - 84) < 3), 'metal', .72)
    L.add(back & (wy > 86), -.18); f = z % .5; w = wall & (wy > -46) & (wy < 74); L.put(w, 'metal', .62); L.rim(w, 0, -1, .15, -.2); gl = w & (f > .06) & (f < .44) & (wy > -40) & (wy < 68); L.put(gl, 'fog3', np.clip(.42 + .06 * st, 0, 1)); L.add(gl & ~sh(gl, 0, 1), -.2)
    q = back & (np.abs(wx) < 128) & (wy > -40) & (wy < 62); L.put(q, 'metal', .58); q = back & (np.abs(wx) < 118) & (wy > -32) & (wy < 54); L.put(q, 'fog3', np.clip(.34 + .05 * st, 0, 1)); L.put(q & (np.abs(wx) < 5), 'metal', .5); gl |= q
    L.put(ceil, 'paper', np.clip(.46 + .18 * far + .02 * g, 0, 1)); L.add(ceil & (z % .5 < .05), -.16); L.put(ceil & (np.abs(np.abs(wx) - 104) < 5), 'metal', .68); L.put(ceil & (np.abs(wx) < 26), 'wood', np.clip(.42 + .1 * far, 0, 1))
    L.put(floor, 'wood', np.clip(.34 + .16 * far + .05 * g, 0, 1)); L.add(floor & (np.abs(wx) % 26 < 1.6 / s), -.12); r = floor & (np.abs(wx) < 44); L.put(r, 'red', np.clip(.36 + .18 * far + .03 * st, 0, 1)); L.put(floor & (np.abs(np.abs(wx) - 39) < 1.4 / s), 'glow', .34)
    for sg in (-1, 1): L.put(L.line([(134.5 + sg * 150 * a, HY - 52 * a) for a in (1.3, BACK)], 1), 'wood', .74)   # the bell cord
    y = 438; k = L.rect(-PAD, y, 400, 9); part(L, k, 'metal', .68); L.add(L.rect(-PAD, y, 400, 1), .2); [L.add(L.rect(x, y + 4, 5, 2), -.34) for x in range(-20, 290, 10)]; L.put(L.yy > y + 9, 'wood', np.clip(.36 - .004 * (L.yy - y) + .04 * g, 0, 1))
    return L, gl[PAD:-PAD, PAD:-PAD]
def spr(name, *a): return art('bus_in', name, *a, dx=0, dy=0)   # small sprites of the film: centre x 60, brim line y 44, sit in the top left corner of our canvas
def man(i, c):   # row i, column c (0 aisle, 1 window), right side of the bus -> seat, coat, head that looks out, head that looks down
    q, n = ROWS[i], (i * 2 + c * 3) % 7; return spr('p_seat', q), spr('p_coat', q, *COATS[n], 'bag' if n == 1 else '', False, 40 + n), spr('p_head', q, HATS[n], 1, 'away', n), spr('p_head', q, HATS[n], 1, 'down', n)
@lru_cache(None)
def _mir(L): o = L.copy(); w = 121 + 2 * PAD; [getattr(o, f).__setitem__(np.s_[:, :w], getattr(L, f)[:, :w][:, ::-1].copy()) for f in 'mse']; return o
@lru_cache(None)
def _cut(L):   # only the painted box of a sprite, and where it begins
    y, x = np.flatnonzero(L.m.any(1)), np.flatnonzero(L.m.any(0)); V = Layer.__new__(Layer); b = np.s_[y[0]:y[-1] + 1, x[0]:x[-1] + 1]; V.m, V.s, V.e = L.m[b], L.s[b], L.e[b]; return V, x[0], y[0]
def put(o, L, x, y): V, a, b = _cut(L); return stamp(o, V, x + a, y + b)
def crowd(o, t, i, turned, push):
    q = ROWS[i]
    for c in (1, 0):
        for sg in (-1, 1):
            st, co, aw, dn = man(i, c if sg > 0 else 1 - c); p = turned - ((i * 3 + c * 2 + (sg > 0)) % 5) * .13; f = (lambda L: L) if sg > 0 else _mir   # the left side is the other man of the row, mirrored
            x, y = round(135 + sg * (COLS[c] * q + (push + 4) * (q > 1.2) + 2)) - 60, round(HY + 95 * q) - 44; hx = round(.9 * q * np.sin(t * 1.7 + i * 2.4 + c)) + (sg if .0 < p < .12 else 0); br = int(np.sin(t * 1.5 + i + c) > .4) * (q > .7)
            put(o, f(st), x, y); put(o, f(aw if p > .06 else dn), x + hx, y); put(o, f(co), x, y - br)
    return o
def seat(t, T):   # T = length of this picture
    u = t / T; L, gl = once(_room); fl = flame(t); spot = .65 + .35 * ease((u - .04) / .30); push = round(3 * u); turned = (u - .30) / .45
    pool = np.zeros((H, W), np.float32); lz = [(s, 135 + round(2 * s * np.sin(t * 1.3 - s)), HY - 60 * s) for s in (.34, .48, .70, 1.02)]
    for s, x, y in lz: pool += lamp(x, HY + 60 * s, 210 * s, .20 + .10 * s, sx=1.3)
    li = (.74 + pool * .9) * (1 - .30 * spot) * fl; ss = lamp(135, HY + 135 * SQ, 105, 1., sy=1.15); run = np.roll(once(_runs), int(t * 40), 0) > .3
    P = [(L, 0, 0, li + spot * .35 * ss + np.where(gl, .24 * run, 0))]
    o = blank(); [crowd(o, t, i, turned, push) for i in range(6)]; P += [(o, 0, 0, li * 1.12 + .10 * ss * spot)]
    o = blank(); put(o, spr('free_seat', SQ, False), 75, HY + 60 * SQ); P += [(o, 0, 0, li * .8 + (.26 + .62 * spot) * ss), (crowd(blank(), t, 6, turned, push), 0, 0, li * 1.22 + .08 * ss * spot)]
    img = compose(P)
    h = 20 + (YY - 8) * .24; cone = np.clip((h - np.abs(XX - 135)) / 18, 0, 1) * np.clip((390 - YY) / 90, 0, 1) * spot; img = light(img, bands(cone * .8, 4) * .17 * fl, (255, 196, 104))
    g = blank(); X = once(Layer)
    for s, x, y in lz: k = X.ell(x, y + 7 * s, 10 * s, 7 * s); part(g, k, 'glow', .8); g.e[k] = .92; k = X.ell(x, y + 2 * s, 9 * s, 2.4 * s) | X.rect(x - 1, y - 8 * s, 2, 9 * s); part(g, k, 'metal', .74)
    img = over(img, [(g, 0, 0, 1)])
    for s, x, y in lz: img = bloom(img, x, y + 8 * s, 46 * s, (255, 200, 110), .36 * fl)
    r = np.random.default_rng(5); n = 26; a, b, p = r.uniform(96, 174, n), r.uniform(0, 260, n), r.uniform(0, 6.3, n); _px(img, a + 5 * np.sin(t * .6 + p), 40 + (b + 7 * t) % 260, (255, 224, 160), .5 * spot * (np.sin(t * 1.3 + p) > -.2)); return img   # dust in the light
def full(t, T): return face(t, .5 * T) if t < .5 * T else seat(t - .5 * T, .5 * T)

# ---------------------------------------------------------------- out of the rear window
HZ, CAM, SIDE = 140, 164, 184   # horizon, height of our eyes over the road, how far beside the road the shelter stands (all at size 1)
ZS = [.80 * .92 ** i for i in range(33)]   # sizes at which the stop is painted
def girl(L, x, y, u, arm):   # the yellow raincoat at any size (after stop.girl of the film), soles at y; arm 0/1 = the waving hand
    Q = lambda P: L.poly([(x + a * u, y + b * u) for a, b in P]); w = max(1, round(6 * u)); hx = 17 + 10 * arm
    A = [(Q([(-9, -14), (-2, -14), (-2, 0), (-10, 0)]), 'leaf', .62), (Q([(2, -14), (9, -14), (10, 0), (2, 0)]), 'leaf', .52), (Q([(-10, -50), (10, -50), (17, -13), (-17, -13)]), 'glow', .46), (Q([(-10, -48), (-15, -40), (-18, -24), (-12, -24)]), 'glow', .54), (L.ell(x, y - 58 * u, max(1.6, 14 * u), max(1.6, 15 * u)), 'glow', .50), (L.line([(x + 9 * u, y - 44 * u), (x + 18 * u, y - 58 * u), (x + hx * u, y - 76 * u)], w), 'glow', .52)]
    E = np.zeros(L.m.shape, bool)
    for k, *_ in A: E |= k
    L.put(grow(E) & ~E, 'void', .35)
    for k, m, v in A: L.put(k, m, v); u > .3 and L.rim(k, -1, -1, .10, -.16)
    k = L.ell(x + hx * u, y - 80 * u, max(.8, 4.2 * u), max(.8, 5 * u)); u > .2 and L.put(grow(k) & ~k, 'void', .35); L.put(k, 'skin', .76)
    k = L.ell(x + u, y - 55 * u, max(1.1, 9 * u), max(1.1, 9.6 * u)); L.put(k, 'skin', .74)
    if u > .22: L.put(k & (L.yy < y - 59 * u) | k & (np.abs(L.xx - x - u) > 6.6 * u), 'wood', .30)
    if u > .3: [L.put(L.rect(round(x + a * u), round(y - 56 * u), 1 + (u > .6), 2 + (u > .6)), 'void', .3) for a in (-4, 5)]; u > .5 and L.put(L.line([(x - 2 * u, y - 50 * u), (x, y - 48.6 * u), (x + 3 * u, y - 48.6 * u), (x + 5 * u, y - 50 * u)], 1), 'red', .3); [L.put(L.rect(round(x - u), round(y + b * u), 1, 1), 'wood', .4) for b in (-40, -32, -24)]
    k = Q([(24, -24), (54, -24), (54, 0), (24, 0)]); L.put(grow(k) & ~k, 'void', .3); L.put(k, 'wood', .62); L.rim(k, -1, -1, .14, -.2)
    if u > .3: L.put(L.rect(round(x + 30 * u), round(y - 24 * u), max(1, round(3 * u)), round(24 * u)) | L.rect(round(x + 45 * u), round(y - 24 * u), max(1, round(3 * u)), round(24 * u)), 'wood', .28); L.put(L.rect(round(x + 37 * u), round(y - 17 * u), round(5 * u), round(5 * u)), 'paper', .8)
def _mini(i, arm):   # the stop at size ZS[i]: middle x 135, ground y 252
    L = art('stop', '_mini', ZS[i], 240, 252, 'then', None, dx=-105, dy=0).copy(); girl(L, 135 + 8 * ZS[i], 252, ZS[i], arm); return L
@cached
def _trees():   # one spruce at 16 heights, three kinds of it, darker when near
    o = {}
    for j in range(16):
        h = round(400 * .79 ** j) + 4; w = round(h * .36) + 3; mat, v = ('fog3', .22) if h > 150 else ('fog2', .28) if h > 45 else ('fog1', .26)
        for n in range(3): L = Layer(w=round(w * 1.5) + 4, h=h + 4); conifer(L, w * .75, h, h, w, mat, 10 * j + n, v); o[j, n] = L
    return o
def _back():   # night and the far tree line, twice as wide as the window: it swings with the road
    L = Layer(w=560); b = blobs(L.m.shape, 3, 44, 3); L.put(L.m == 0, 'sky', np.clip(.44 - .0011 * np.hypot((L.xx - 280) * .7, (L.yy - HZ) * 1.5) + .11 * b, .05, 1)); r = np.random.default_rng(4)
    for i in range(70): x = r.uniform(-20, 580); conifer(L, x, HZ + 6, 16 + abs(x - 280) * .10 + r.uniform(0, 14), 14, 'fog1', int(r.integers(1e6)), .30)
    return L
def _brush():   # dark brushwood where the fields end, open where the road goes through
    L = Layer(w=560); foliage(L, [(x, HZ + 3 + abs(x - 280) * .03, 9, 5 + abs(x - 280) * .03) for x in range(-20, 581, 6) if abs(x - 280) > 9], 'fog2', 5, base=.30, amp=.22, dens=.8); return L
WX0, WX1, WY0, WY1 = 16, 254, 46, 330
def _wall():   # back wall of the bus round its window: cream above, red below, chrome and rubber
    L = Layer(); sp = L.m.shape; g, st = streaks(sp, 22, 5, 20), blobs(sp, 2, 30, 2); rnd = lambda a: rr(L, WX0 - a, WY0 - a, WX1 - WX0 + 2 * a, WY1 - WY0 + 2 * a, 26 + a)
    L.put(L.m == 0, 'paper', np.clip(.60 - .0020 * np.abs(L.xx - 135) + .02 * g, 0, 1)); L.put(L.yy < 8, 'wood', .42); L.put(L.rect(-PAD, 8, 400, 3), 'metal', .7); L.put(L.yy > 348, 'red', np.clip(.40 + .04 * g + .03 * st, 0, 1)); L.put(L.rect(-PAD, 344, 400, 5), 'metal', .66)
    for x in (58, 135, 212): L.add(L.rect(x, 12, 1, 26), -.16); L.put(L.rect(x - 1, 22, 2, 2), 'metal', .5)
    for a, m, v in ((8, 'void', .4), (7, 'metal', .60), (4, 'metal', .44), (2, 'void', .3)): L.put(rnd(a), m, v)
    k = rnd(7) & ~rnd(5); L.add(k & (L.yy < 70), .18)
    for f in 'mse': getattr(L, f)[rnd(0)] = 0
    return L
def _mate(cx, by, s, kind):   # from behind: hat, cropped neck, collar up, wide shoulders, the seat he sits in. by = brim line
    L = Layer(); P = lambda pts: L.poly([(cx + a * s, by + b * s) for a, b in pts]); x = (L.xx - cx) / s; f = .04 * blobs(L.m.shape, 41, 13, 2) + .04 * streaks(L.m.shape, 42, 2, 7, keep=.6); mat, b = (('coat', .74), ('wood2', .46))[kind]
    k = P([(-9, 0), (9, 0), (10, 20), (-10, 20)]); part(L, k, 'skin', np.clip(.34 - .012 * x, 0, 1)); L.put(k & (L.yy < by + 7 * s), 'wood', .26)
    k = P([(-46, 130), (-44, 48), (-38, 34), (-24, 25), (-11, 19), (11, 19), (24, 25), (38, 34), (44, 48), (46, 130)]); part(L, k, mat, np.clip(np.floor((b - .10 - .0028 * np.abs(x) * 2 - .0012 * (L.yy - by) + f) * 8) / 8 + .06, .05, 1)); L.add(k & ~sh(k, 0, 2), .22); L.add(k & ~sh(k, 2, 0), .12)
    for p, d in (([(0, 34), (0, 130)], -.12), ([(-25, 40), (-31, 70), (-30, 130)], -.10), ([(25, 40), (31, 70), (30, 130)], -.10)): z = L.line([(cx + a * s, by + c * s) for a, c in p], 2) & k; L.add(z, d); L.add(sh(z, 2, 0) & k, .07)
    k = P([(-13, 14), (-6, 11), (6, 11), (13, 14), (16, 25), (0, 30), (-16, 25)]); part(L, k, mat, np.clip(b + f, 0, 1)); L.add(k & ~sh(k, 0, 2), .16)
    c = [(-12, 0), (-12, -13), (-9, -19), (-2, -17), (4, -20), (10, -17), (12, -11), (12, 0)] if kind else [(-12, 0), (-13, -8), (-9, -16), (0, -20), (9, -16), (13, -8), (12, 0)]
    k = P(c); part(L, k, mat, np.clip(np.floor((b + .02 - .012 * x + f) * 8) / 8 + .06, 0, 1)); L.add(k & ~sh(k, 1, 2), .16); z = k & (L.yy > by - 6 * s); L.put(z, 'red', np.clip(.44 - .010 * x, 0, 1)); L.add(z & ~sh(z, 0, 1), .16)
    w = (18, 24)[kind]; u = np.clip((L.xx - cx) / (w * s), -1, 1); k = (np.abs(L.xx - cx) <= w * s) & (np.abs(L.yy - by - 1.6 * s * u ** 2 * (-1 if kind == 0 else 1)) <= 3.6 * s * np.sqrt(1 - u ** 2) + .6); part(L, k, mat, np.clip(b + .06 + f, 0, 1)); L.add(k & ~sh(k, 0, 1), .22); L.add(k & ~sh(k, 0, -2), -.24)
    r = np.random.default_rng(kind)
    for _ in range(26): a = r.uniform(-34, 34); L.put(L.rect(round(cx + a * s), round(by + (28 + abs(a) * .2 + r.uniform(0, 9)) * s), 1, 1) & (L.m == MATS[mat]), 'white', .66)   # rain still on the shoulders
    y0 = 416; k = rr(L, cx - 62, y0, 124, 120, 16); part(L, k, 'plum', np.clip(.62 - .0024 * (L.yy - y0) - .10 * ((L.xx - cx + 62) % 20 < 2) + .03 * f, 0, 1)); L.add(k & ~sh(k, 0, 2), .22); q = rr(L, cx - 40, y0 - 9, 80, 5, 2); part(L, q, 'metal', .72); L.add(q & ~sh(q, 0, 1), .2); [part(L, L.rect(cx + a, y0 - 5, 4, 7), 'metal', .5) for a in (-38, 34)]; return L
def _woodland():
    r = np.random.default_rng(8); o = []
    for sd in (-1, 1):
        for d in np.arange(-19, 26, .30): o.append((d + r.uniform(-.1, .1), sd * (r.uniform(104, 330) if sd < 0 else r.uniform(300, 520) if d < 1.0 else r.uniform(120, 420)), int(r.integers(3)), r.uniform(.8, 1.15)))
    return sorted(o, reverse=True)
GONE = .92   # share of T at which rain and distance have swallowed her; only the lamp is left
def away(t, T):   # the bus pulls out; she waves, small, smaller. The two hats in front of us do not turn
    u = t / T; s = .80 * np.exp(-2.75 * max(0., (u - .06) / .94) ** 1.22); sc, zc = s, 1 / s; i = int(np.clip(round(np.log(s / .80) / np.log(.92)), 0, len(ZS) - 1)); s = ZS[i]; fl = flame(t)
    vx = 140 - SIDE * sc * .95; jolt = round(.7 * np.sin(t * 2.1) + .5 * np.sin(t * 5.3)); hz = HZ; cx, gy = round(vx + SIDE * sc), round(hz + CAM * sc); lx, ly = cx + 8 * s, gy - 160 * s
    p = lamp(lx, ly + 40 * s, max(12, 165 * s), 1.1 * fl, 1, 1.05) + lamp(lx, gy, max(10, 150 * s), .8 * fl, 1.4, .5); gone = ease((u - GONE + .08) / .08)
    G = blank(); d = np.maximum(G_yy() - hz, .6); X = (G_xx() - vx) / d * CAM; z = CAM / d; below = G_yy() > hz; g = once(_grain); far = np.clip(1 - d / 150, 0, 1)
    G.m[below] = MATS['fog3']; G.s[below] = (.26 + .16 * far + .05 * g)[below]; k = below & (np.abs(X) < 74); G.m[k] = MATS['grass']; G.s[k] = (.42 + .1 * g)[k]; k = below & (np.abs(X) < 62); G.m[k] = MATS['road']; G.s[k] = (.42 + .12 * far + .07 * g)[k]
    k &= (np.abs(X) < 2.6) & ((z - zc) % .62 < .34) & (d > 3); G.m[k] = MATS['white']; G.s[k] = .50
    A, B = blank(), blank()
    for dz, X0, n, h in once(_woodland):   # trees behind the stop, then those between it and us
        q = zc + dz
        if not .50 < q < 26: continue
        x, y = vx + X0 / q, hz + CAM / q; j = int(np.clip(round(np.log(400 * h / q / 1.1 / 400) / np.log(.79)), 0, 15)); L = once(_trees)[j, n]; w = L.m.shape[1]; -w < x < W + w and stamp(A if dz > 0 else B, L, x - (w - 2 * PAD) / 2, y - L.m.shape[0] + 2 * PAD + 4)
    img = compose([(_shift(once(_back), round(vx) - 280), 0, 0, 1), (G, 0, 0, .80 + .9 * p), (_shift(once(_brush), round(vx) - 280), 0, 0, .9 + .6 * p), (A, 0, 0, .86 + .5 * p)])
    M = once(_mini, i, int(max(0, u - .02) * T * 3.4) % 2); o = blank(); stamp(o, M, cx - 135, gy - 252)
    if gone: o.m[PAD:-PAD, PAD:-PAD][BAYER < gone] = 0
    img = over(img, [(o, 0, 0, .40 + 1.25 * p)]); img = over(img, [(B, 0, 0, .80 + .3 * p)]); img = bloom(img, lx, ly, max(15, 56 * s), (255, 190, 96), .55 * fl); s < .16 and _px(img, [lx, lx + 1, lx, lx + 1], [ly, ly, ly + 1, ly + 1], (255, 232, 170), .95)
    img = light(img, bands(np.clip((YY - 196) / 120, 0, 1) * np.clip(1 - np.abs(XX - vx) / 170, 0, 1)) * .30 * fl, (190, 40, 26))   # our tail lights on the wet road
    img = drops(rain(img, t * .9, False, .75, 230), t); li = (.62 + lamp(135, 0, 420, .46)) * fl
    return over(img, [(once(_wall), 0, jolt, li), (once(_mate, 44, 282, 2.05, 0), 0, jolt + int(np.sin(t * 1.6) > .3), li * 1.16), (once(_mate, 233, 274, 2.05, 1), 0, jolt + int(np.sin(t * 1.4 + 2) > .3), li * 1.16)])
def G_yy(): return once(Layer).yy
def G_xx(): return once(Layer).xx
def _shift(L, dx): o = blank(); return stamp(o, L, dx, 0)
def drops(img, t):   # rain on the glass: beads that sit, a few that run
    r = np.random.default_rng(77)
    for i in range(96):
        x, y, w = r.integers(WX0 + 3, WX1 - 3), r.integers(WY0 + 4, 300), r.integers(1, 3)
        if i % 5 == 0: v = r.uniform(20, 50); y = WY0 + (y + v * t + 6 * np.sin(t * 1.7 + i)) % 250; q = np.arange(2, 18); _px(img, np.full(16, x), y - q, (150, 176, 188), .34 * (1 - q / 18))
        _px(img, [x, x + w - 1], [y, y], (196, 214, 214), .7); _px(img, [x, x + 1], [y + 1, y + 1], (22, 36, 54), .6)
    return img

SHOTS = dict(left=3.6, full=4.6, away=3.4)
if __name__ == '__main__':   # python3 past.py [out dir]: contact sheets, seconds per frame, self-check
    import time; out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/087405508710/scratchpad/p3/past'; os.makedirs(out, exist_ok=True); keep = {k: (id(v), v.m.sum() + v.s.sum() if isinstance(v, Layer) else 0) for k, v in wide.parts().items()}
    for n, T in SHOTS.items():
        f = globals()[n]; a = time.time(); [f(t, T) for t in np.arange(0, T, 1 / FPS)]; a = time.time() - a; c = []
        for t in np.arange(0, T, 1 / FPS): b = time.time(); i = f(t, T); c.append(time.time() - b); assert i.shape == (H, W, 3) and i.dtype == np.uint8
        for t in (0, T / 2, T - 1 / FPS): assert (f(t, T) == f(t, T)).all() and f(t * 1.3, T * 1.3).shape == (H, W, 3)
        Image.fromarray(np.hstack([f(t, T) for t in (0, .25 * T, .5 * T, .75 * T, T - 1 / FPS)])).save(f'{out}/{n}.png'); print(n, 'first pass %.1f s, frame %.3f, slowest %.3f' % (a, np.median(c), max(c)), flush=True)
    assert keep == {k: (id(v), v.m.sum() + v.s.sum() if isinstance(v, Layer) else 0) for k, v in wide.parts().items()}
