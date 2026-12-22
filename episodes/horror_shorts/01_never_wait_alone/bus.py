# Bus 13: the country bus in the wide shot (arrive, leave) and the close-up of its folding doors.
# The bus is painted once in its own coordinates (x 0 = nose, it drives to the LEFT), stamped at a whole-pixel x, then lit with px.compose.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); sys.path[1:1] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '../cast')]
import numpy as np
from engine.px import *
import wide
BL, ROOF, SKIRT, TYRE = 470, 193, 384, 398     # length, roof line, bottom of the body, where the tyres touch the road
STOP = 122                                     # nose x when it stands: the door is then in front of the Passenger, Wren stays visible on the left
WHEELS = (116, 372); DOOR = (40, 82)           # wheel centres, door left/right (bus coordinates)
WINS = [(96 + 50 * i, 44) for i in range(7)]
ease = lambda u: 1 - (1 - np.clip(u, 0, 1)) ** 3
smooth = lambda u: (lambda c: c * c * (3 - 2 * c))(np.clip(u, 0, 1))

# ---- small helpers
def rr(L, x, y, w, h, r=3):   # rounded rectangle mask
    dx = np.maximum(np.maximum(x + r - L.xx, L.xx - (x + w - 1 - r)), 0); dy = np.maximum(np.maximum(y + r - L.yy, L.yy - (y + h - 1 - r)), 0)
    return L.rect(x, y, w, h) & (np.hypot(dx, dy) <= r + .3)
def limb(L, pts, mat, base, light=(.7, -.7), amp=.2, line=True):   # tapered tube through pts [(x,y,r)], round shading, dark contour
    for pad in ((1, 0) if line else (0,)):
        for (ax, ay, ar), (bx, by, br) in zip(pts, pts[1:]):
            vx, vy = bx - ax, by - ay; h = np.clip(((L.xx - ax) * vx + (L.yy - ay) * vy) / (vx * vx + vy * vy + 1e-6), 0, 1)
            ox, oy, r = L.xx - ax - h * vx, L.yy - ay - h * vy, ar + (br - ar) * h; k = ox * ox + oy * oy <= (r + pad) ** 2
            if pad: L.put(k, mat, .10)
            else: L.put(k, mat, np.clip(base + amp * (ox * light[0] + oy * light[1]) / r, 0, 1))
def blank():
    o = Layer.__new__(Layer); o.m = np.zeros((H + 2 * PAD, W + 2 * PAD), np.uint8); o.s = np.zeros(o.m.shape, np.float32); o.e = np.zeros(o.m.shape, np.float32); return o
def stamp(o, L, x, y=0):   # paste a layer of any size on a screen layer, clipped at the edges
    x, y = int(round(x)), int(round(y)); h, w = L.m.shape; Hh, Ww = o.m.shape
    a, b, c, d = max(0, x), min(Ww, x + w), max(0, y), min(Hh, y + h)
    if a < b and c < d:
        q, p = (slice(c, d), slice(a, b)), (slice(c - y, d - y), slice(a - x, b - x)); k = L.m[p] > 0
        for n in 'mse': getattr(o, n)[q][k] = getattr(L, n)[p][k]
    return o
def bands(g, n=6): return np.floor(np.clip(g, 0, 1) * n + BAYER * .95) / n
def number(L, cx, cy, size, shade, glow):   # "13" centred on (cx, cy): the font sits low in its box
    z = Layer(w=L.m.shape[1] - 2 * PAD, h=L.m.shape[0] - 2 * PAD); z.text(cx - size, 100, '13', 'glow', shade, size, True, glow=glow); y, x = np.where(z.m > 0)
    k = sh(z.m > 0, int(round(cx + PAD - (x.min() + x.max()) / 2)), int(round(cy + PAD - (y.min() + y.max()) / 2))); L.put(k, 'glow', shade, glow); return k
def rust(L, k, seed, amount=.3, mat='wood', shade=.72):   # rust patches: lumpy clusters with a dark core and a lit lip
    b = blobs(L.m.shape, seed, 11, 3) + .35 * streaks(L.m.shape, seed + 1, 2, 7); q = k & (b > 1 - amount * 2)
    L.put(q, mat, np.clip(shade - .1 * (b > 1.25 - amount * 2), 0, 1)); L.add(q & ~sh(q, 0, 1), .14); L.add(q & ~sh(q, 0, -1), -.2)

# ---- the bus, side view
@cached
def bus_layer(door=0, rider=False):
    """Side view, x 0 = nose .. 470 = tail, screen y. door 0 shut, 1 half, 2 open. rider: a hat in the last window. Place it with stamp()."""
    L = Layer(w=BL + 12); sp = L.m.shape
    body = [(0, 344), (-1, 318), (3, 284), (10, 248), (20, 219), (34, 203), (54, 195), (80, ROOF), (424, ROOF), (446, 197), (460, 207), (467, 226), (470, 262), (470, SKIRT - 4), (466, SKIRT), (6, SKIRT), (0, 376)]
    B = L.poly(body); g, gv, st = streaks(sp, 1, 6, 26), streaks(sp, 2, 5, 22, axis=0), blobs(sp, 3, 24, 3)
    L.put(L.rect(10, SKIRT - 6, BL - 22, TYRE - SKIRT + 3), 'void', .5)                                      # shadow and axles under the floor
    for x in range(150, 340, 38): L.put(L.rect(x, SKIRT, 24, 6), 'metal', .22); L.add(L.rect(x, SKIRT, 24, 1), .1)
    low = B & ((L.yy > 300) & ~L.poly([(-9, 290), (60, 290), (56, 306), (40, 322), (18, 336), (-9, 342)]))
    L.put(B, 'white', np.clip(.76 - .0022 * (L.yy - 214) + .05 * st + .02 * g, 0, 1))
    L.put(low, 'red', np.clip(.60 - .0028 * (L.yy - 300) + .04 * st + .015 * g, 0, 1)); L.add(low & (L.yy < 306), .08); L.add(low & (L.yy > 322) & (L.yy < 329), .07)
    top = B & (L.yy < 217); L.put(top, 'red', np.clip(.60 - .010 * (L.yy - ROOF) + .05 * st, 0, 1)); L.add(top & (L.yy > 198) & (L.yy < 201), .12)
    for x in range(64, 460, 25): L.add(top & L.rect(x, ROOF, 1, 24), -.14); L.add(top & L.rect(x + 1, ROOF, 1, 24), .06)
    k = L.rect(30, 217, 438, 2) & B; L.put(k, 'metal', .62); L.add(k & (L.yy > 217), -.3); L.add(B & L.rect(24, 219, 446, 2), -.2)
    # panel seams and rivets
    for x in (88, 146, 196, 246, 296, 344, 402, 442): L.add(low & L.rect(x, 304, 1, 90), -.22); L.add(low & L.rect(x + 1, 304, 1, 90), .10); [L.add(low & L.rect(x + 3, y, 1, 1), .22) for y in range(308, 384, 7)]
    for x in range(88, 466, 6): L.add(L.rect(x, 293, 1, 1), -.18); L.add(L.rect(x, 221, 1, 1), -.18)
    # chrome belt that swoops down over the nose
    k = (L.line([(468, 300), (60, 300), (50, 310), (36, 324), (18, 336), (-1, 342)], 3)) & B; L.put(k, 'metal', .60); L.add(k & ~sh(k, 0, 1), .22); L.add(k & ~sh(k, 0, -1), -.28)
    k = L.rect(140, 350, 210, 2) | L.rect(400, 350, 70, 2); L.put(k, 'metal', .55); L.add(k & (L.yy > 350), -.25)
    # windows
    for i, (x, w) in enumerate(WINS + [(9, 26)]):
        cab = i == 7; y, h = 228, 60; k = rr(L, x, y, w, h, 6)
        if cab: k = L.poly([(17, 236), (25, 228), (35, 228), (35, 288), (8, 288), (10, 262)])
        o = k | sh(k, 1, 0) | sh(k, -1, 0) | sh(k, 0, 1) | sh(k, 0, -1); oo = o | sh(o, 1, 0) | sh(o, -1, 0) | sh(o, 0, 1) | sh(o, 0, -1)
        L.put(oo, 'metal', .55); L.add(oo & ~sh(oo, 0, 1), .2); L.put(o, 'void', .4)
        v = np.clip(.60 - .0052 * (L.yy - y) + .04 * st, 0, 1); L.put(k, 'glow', v, v * .9)
        q = k & (L.yy < y + 7); L.put(q, 'paper', .74, .70); L.put(k & (L.yy == y + 7), 'wood', .4, .3)                 # ceiling
        far = k & rr(L, x + 9, y + 13, 24, 24, 2); L.put(far, 'fog3', .44, .4); L.add(far & (L.yy < y + 15), -.2)          # windows on the other side
        if not cab:
            L.put(k & L.rect(x + 12 + i % 3 * 7, y + 2, 13, 3), 'glow', .97, .97)                                        # ceiling lamp
            L.put(k & L.rect(x + 38 - i % 2 * 30, y + 6, 1, 60), 'metal', .7, .62)                                       # pole
            for sx in (4, 20): L.put(k & L.rect(x + sx + i % 3 * 3, y + 8, 1, 5), 'wood', .3, .2); L.put(k & L.rect(x + sx - 1 + i % 3 * 3, y + 13, 3, 3), 'wood', .24, .2)
            for sx in (2, 24):                                                                                          # empty seat backs
                q = k & rr(L, x + sx, y + 38 + i % 2, 18, 30, 4); L.put(q, 'plum', .52, .42); L.add(q & ~sh(q, 0, 1), .2); L.e[q & ~sh(q, 0, 1)] = .62
                L.put(k & L.rect(x + sx + 8, y + 40, 1, 24), 'plum', .3, .28)
        dirt = blobs(sp, 60 + i, 13, 3) + np.clip((L.yy - y - 36) / 26, 0, 1) * .8 + .3 * gv; q = k & (dirt > .72); L.e[q] *= .62; L.s[q] *= .62
        q = k & (dirt > 1.15); L.put(q, 'wood', .34, .28)
        q = k & ((L.xx - x) + (L.yy - y) * .6 > 30) & ((L.xx - x) + (L.yy - y) * .6 < 34); L.e[q] = np.clip(L.e[q] + .12, 0, 1)   # glass shine
        if not cab: L.put(L.rect(x, y + 19, w, 1), 'metal', .42); L.put(L.rect(x + w // 2, y, 1, 19), 'metal', .42)
    if rider:   # the Passenger, seated at the last window, facing nowhere
        x = 418; w = rr(L, 396, 228, 44, 60, 6)
        for q in (rr(L, x - 6, 236, 12, 10, 3), L.rect(x - 11, 245, 22, 2), rr(L, x - 5, 247, 10, 13, 3), L.poly([(x - 14, 290), (x - 13, 268), (x - 5, 260), (x + 5, 260), (x + 13, 268), (x + 14, 290)])): L.put(q & w, 'void', .5, .4)
        L.put(L.rect(x - 3, 253, 6, 5) & w, 'pale', .5, .42)
    # empty driver's place: wheel, seat, no driver
    k = L.poly([(17, 236), (25, 228), (35, 228), (35, 288), (8, 288), (10, 262)]); L.put(k & rr(L, 25, 256, 9, 40, 3), 'plum', .4, .36); L.put(k & L.line([(12, 279), (20, 264)], 2), 'void', .5, .3); L.put(k & L.line([(10, 270), (22, 276)], 2), 'void', .4)
    # dirt runs under the windows, road muck and rust along the skirt
    run = streaks(sp, 7, 6, 26, axis=0, keep=.5); L.add(B & (L.yy > 290) & (L.yy < 340) & (run < -.4), -.09); L.add(low & (L.yy > 340) & (run > .4), -.10)
    muck = blobs(sp, 9, 15, 3) + (L.yy - 372) / 14; q = low & (muck > .35); L.put(q, 'wood2', np.clip(.44 + .06 * st, 0, 1)); L.add(q & ~sh(q, 0, 1), .08)
    for i, (x, y, rx, ry) in enumerate(((150, 372, 22, 10), (340, 366, 20, 13), (404, 372, 16, 9), (92, 352, 12, 16), (250, 380, 26, 7), (452, 340, 14, 22), (300, 296, 9, 4), (200, 296, 6, 4), (430, 214, 16, 4), (240, 200, 14, 5), (30, 364, 14, 9))): rust(L, B & L.ell(x, y, rx, ry), 20 + 2 * i, .42)
    for x, y, n in ((152, 302, 16), (201, 302, 10), (301, 300, 22), (349, 302, 13), (449, 302, 26), (247, 302, 9)): L.put(L.rect(x, y, 1, n) & B, 'wood', .66); L.put(L.rect(x + 1, y, 1, n // 2) & B, 'wood', .52)
    # lettering, side lamp, flap, fuel cap, grille
    L.text(206, 308, 'COUNTY', 'white', .60, 16); L.text(302, 308, '13', 'white', .62, 24, True)
    q = L.rect(200, 306, 136, 26) & ((blobs(sp, 44, 7, 2) + .4 * run) > .45); L.put(q & (L.m == MATS['white']), 'red', .40)
    for x, y, w, h in ((406, 312, 30, 32), (156, 356, 30, 18)): q = L.rect(x, y, w, h); L.rim(q, -1, -1, .12, -.2); [L.add(L.rect(x + 3, a, w - 6, 1), -.24) or L.add(L.rect(x + 3, a + 1, w - 6, 1), .1) for a in range(y + 4, y + h - 3, 4)]
    q = L.ell(268, 362, 5, 5); L.put(q, 'metal', .5); L.rim(q, -1, -1); L.put(L.rect(266, 362, 5, 1), 'metal', .2)
    for x in (92, 236, 392): L.put(rr(L, x, 338, 6, 4, 1), 'eye', .5, .46)
    # side roll sign over the door
    q = rr(L, 38, 201, 46, 20, 3); L.put(q, 'metal', .56); L.rim(q, 0, -1); q = L.rect(41, 204, 40, 14); L.put(q, 'void', .5); number(L, 61, 211, 16, .72, .72); L.add(L.rect(41, 210, 40, 1), -.1)
    # wheel arches
    for x in WHEELS:
        up_ = L.yy < SKIRT + 1; q = L.ell(x, 375, 33, 33) & up_ & (L.xx > 0); L.put(q, 'metal', .50); L.add(q & ~sh(q, 0, 1), .22); rust(L, q, x, .34); L.put(L.ell(x, 376, 30, 31) & up_, 'void', .35)
    # nose: headlamp, bumper, mirror, roof lamps; tail: lamps, ladder, bumper, pipe
    q = L.ell(8, 354, 8, 9); L.put(q, 'metal', .62); L.rim(q, -1, -1, .25, -.3); L.put(L.ell(5, 354, 5, 7), 'glow', .9, .97); L.put(L.ell(12, 338, 3, 3), 'glow', .6, .6)
    for a, b in ((-7, 60), (430, BL + 5)): q = rr(L, a, 371, b - a, 8, 3); L.put(q, 'metal', .55); L.add(q & (L.yy < 373), .25); L.add(q & (L.yy > 376), -.3); rust(L, q, a + 90, .24)
    L.put(L.line([(14, 238), (3, 232)], 2), 'metal', .5); q = rr(L, -6, 230, 7, 17, 2); L.put(q, 'metal', .42); L.rim(q, 1, 0)
    for x in (46, 66, 426, 444): L.put(rr(L, x, 190, 6, 4, 1), 'eye' if x > 200 else 'glow', .45, .44 if x > 200 else .6)
    for y in (314, 326): q = L.ell(465, y, 4, 5); L.put(q, 'eye', .44, .44); L.put(L.ell(466, y, 2, 2), 'eye', .58, .60)
    for x in (440, 448): L.put(L.rect(x, 222, 1, 74), 'metal', .5)
    for y in range(228, 296, 8): L.put(L.rect(440, y, 9, 1), 'metal', .58)
    L.put(L.rect(452, 385, 18, 4), 'metal', .4); L.add(L.rect(452, 385, 18, 1), .2); L.put(L.rect(469, 386, 2, 3), 'void', .3)
    L.put(L.rect(130, 190, 60, 3) | L.rect(230, 189, 30, 4), 'metal', .40); L.add(L.rect(130, 190, 60, 1) | L.rect(230, 189, 30, 1), .2)   # roof vents
    foliage(L, [(150, 190, 8, 2), (244, 188, 7, 2), (330, 192, 10, 2)], 'leaf', 5, base=.36)
    # the door
    a, b = DOOR; w = b - a; q = L.rect(a - 2, 224, w + 4, SKIRT - 224); L.put(q, 'metal', .55); L.rim(q, -1, -1, .2, -.3)
    q = L.rect(a, 226, w, 154); v = np.clip(.78 - .0022 * (L.yy - 226) + .04 * st, 0, 1); L.put(q, 'glow', v * .86, v * .84)
    L.put(L.rect(a, 226, w, 5), 'paper', .8, .8); far = rr(L, a + 5, 240, 20, 38, 2); L.put(far, 'fog3', .42, .4)
    s = rr(L, a + 5, 288, 15, 30, 4); L.put(s, 'plum', .5, .5); L.add(s & ~sh(s, 0, 1), .2); L.put(L.rect(a + 3, 316, 20, 7), 'plum', .5, .5); L.put(L.rect(a + 10, 323, 5, 24), 'metal', .3, .3)   # empty driver's seat
    L.put(L.line([(a + 1, 306), (a + 6, 296)], 2), 'void', .5, .3); L.put(L.rect(a + 28, 231, 2, 118), 'metal', .8, .72)
    for j, y in enumerate((346, 358, 370)): L.put(L.rect(a + 2 - 0 * j, y, w - 4, 12), 'wood', .5 - .07 * j, .44 - .06 * j); L.put(L.rect(a + 1, y, w - 2, 2), 'metal', .74, .7)
    lw = (21, 12, 5)[door]
    for x in ((a, b - lw)):
        q = L.rect(x, 226, lw, 154); gl = L.rect(x + 3, 231, lw - 6, 92) if lw > 8 else q & False; f = q & ~gl
        L.put(f, 'red', np.clip(.50 + .05 * st, 0, 1)); L.add(q & ~sh(q, 1, 0), .16); L.add(q & ~sh(q, -1, 0), -.24)
        if lw > 8: L.rim(sh(gl, 0, 0), 0, 0, 0, 0); L.put(L.rect(x + 3, 328, lw - 6, 2), 'metal', .7); L.add(L.rect(x + 3, 336, lw - 6, 36), -.08); L.e[gl & (gv < -.3)] *= .7; L.e[gl] *= .9
    L.put(L.rect(a + 2, 379, w - 4, 3), 'metal', .7, .4); L.put(rr(L, b + 4, 262, 3, 50, 1), 'metal', .72)   # step edge, grab rail
    k = B & ~sh(B, 0, 1) & (L.yy < 230); L.s[k] = np.clip(L.s[k] + .15, 0, 1)
    return outline(L)
@cached
def wheel(i):   # one of 24 positions of the turning wheel
    L = Layer(w=56, h=56); c = 28; r = np.hypot(L.xx - c, L.yy - c); an = np.arctan2(L.yy - c, L.xx - c); a0 = -i * np.pi / 12
    L.put(r <= 23, 'road', np.clip(.34 - .012 * (L.yy - c), 0, 1)); L.add((r > 21) & (r <= 23) & (np.sin((an - a0) * 24) > .2), -.2); L.add((r > 17.5) & (r < 18.6), .16)
    k = r <= 15.5; L.put(k, 'metal', np.clip(.52 - .014 * (L.yy - c), 0, 1)); L.put(r <= 14, 'red', np.clip(.52 - .018 * (L.yy - c), 0, 1))
    for j in range(8):
        a = a0 + j * np.pi / 4; x, y = c + 10.5 * np.cos(a), c + 10.5 * np.sin(a); L.put(L.ell(x, y, 2.1, 2.1), 'void', .4)
    L.put(r <= 6.5, 'metal', np.clip(.62 - .03 * (L.yy - c) - .02 * (L.xx - c), 0, 1)); L.add((r > 5.5) & (r <= 6.5), -.25)
    for j in range(5): a = a0 + j * 2 * np.pi / 5; L.put(L.rect(round(c + 4 * np.cos(a)), round(c + 4 * np.sin(a)), 1, 1), 'metal', .2)
    k = (r > 7) & (r < 20) & (np.abs(np.angle(np.exp(1j * (an - a0 - .5)))) < .32); L.put(k & (blobs(L.m.shape, 4, 4) > -.1), 'wood2', .36)   # a clump of mud shows the turning
    return outline(L)

_c = {}
def got(k, fn):
    if k not in _c: _c[k] = fn()
    return _c[k]
def drive(img, nx, push=.5, door=0, rider=False, dip=0, t=0, li=.86):
    """Paint the bus with its nose at screen x nx over a finished wide frame: body, wheels, shadow, reflection. Stays behind the front trunk and grass."""
    nx = int(round(nx)); o = blank(); stamp(o, got(('b', door, rider), lambda: bus_layer(door, rider)), nx, dip)
    p = int(-nx / 23 * 12 / np.pi) % 24
    for wx in WHEELS: stamp(o, got(('w', p), lambda: wheel(p)), nx + wx - 28, 375 - 28)
    fr = got('front', wide.front).m > 0; dx = int(round((push - .5) * 36)); fr = fr[PAD:PAD + H, PAD - dx:PAD - dx + W]
    k = (o.m[PAD:PAD + H, PAD:PAD + W] > 0); rgb = compose([(o, 0, 0, li)]); out = img.copy()
    # reflection: the rows above the tyre line, upside down, only where the road is wet, each row slipping a little
    wet = got('wet', lambda: wide.wetmask() | (streaks((H, W), 93, 8, 30, keep=.5) > .4)); ys = np.arange(TYRE, H); src = np.clip(TYRE - 1 - ((ys - TYRE) * 1.55).astype(int), 0, H - 1)
    slip = np.round(1.3 * np.sin(ys * .8 + t * 2.2)).astype(int)
    xs = np.clip(np.arange(W)[None] + PAD + slip[:, None], 0, W + 2 * PAD - 1); m = o.m[src[:, None] + PAD, xs]; v = np.maximum(o.s[src[:, None] + PAD, xs] * li * .5, o.e[src[:, None] + PAD, xs] * .74)
    q = (m > 0) & wet[ys]; r = RAMP[m, np.clip(np.floor(v * 8 + (BAYER[ys] - .5) * .5), 0, 7).astype(int)]
    z = out[ys]; sd = k[TYRE - 6][None] & (ys[:, None] < TYRE + 5); z[sd] = (z[sd] * .45).astype(np.uint8); z[q] = r[q]; out[ys] = z
    out[k] = rgb[k]; out[fr] = img[fr]; return out
def beam(img, nx, a):   # headlights: a cone of lit mist to the left of the nose and a pool on the road
    d = np.maximum(nx + 2 - XX, 0); half = 10 + d * .62; v = np.abs(YY - 352 + d * .10) / half
    g = np.clip(1 - v, 0, 1) ** .7 * np.clip(1 - d / 470, 0, 1) ** 1.1 * (d > 0); p = np.clip(1 - np.hypot((XX - nx + 80) / 120, (YY - 404) / 26), 0, 1) ** .8 * (XX < nx + 6)
    q = bands(a * np.maximum(g, p), 8)[..., None]; return np.clip(img * (1 + q * (1.8, 1.25, .55)) + q * (54, 42, 20), 0, 255).astype(np.uint8)
def puffs(img, ps, col=(92, 116, 130)):   # soft mist balls [(x,y,r,a)] in hard bands
    g = np.zeros((H, W), np.float32)
    for x, y, r, a in ps:
        if a > .02 and -r < x < W + r: g = np.maximum(g, a * np.clip(1 - np.hypot(XX - x, (YY - y) * 1.5) / r, 0, 1))
    if not g.any(): return img
    q = bands(g + .10 * got('pf', lambda: blobs((H, W), 77, 12, 3)) * (g > .03), 5)[..., None]; return np.clip(img * (1 - q) + np.array(col) * q, 0, 255).astype(np.uint8)
def leaves(img, t, wind):   # a few dead leaves dragged along by the bus
    for i in range(7):
        x = int((40 * i + 17 * np.sin(i * 5) - wind) % (W + 20) - 10); y = int(384 - abs(np.sin(t * 3 + i * 1.7)) * (4 + 5 * (i % 3)))
        if 2 < x < W - 4: img[y, x:x + 2 + i % 2] = RAMP[MATS['bus'], 5]; img[y + 1, x + 1] = RAMP[MATS['bus'], 4]
    return img

def wide_arrive(t, T):
    u = t / T; push = .46 + .08 * u; k = ease((u - .16) / .68); nx = 330 - (330 - STOP) * k; dip = int(round(1.4 * np.sin(np.clip((u - .72) / .22, 0, 1) * 3.14)))
    img = wide.wide(t, on=1., him=True, push=push); a = smooth(u / .22) * (1 - .45 * smooth((u - .7) / .3)); img = beam(img, nx + 70 * (1 - smooth(u / .2)), a)
    img = leaves(img, t, -30 * k * (1 - .3 * k))
    img = drive(img, nx, push, door=0 if u < .82 else 1 if u < .87 else 2, dip=dip, t=t); s = np.clip((u - .55) / .45, 0, 1)
    img = bloom(img, nx + 4, 354, 34, (255, 226, 150), .7 * a, 5)
    return puffs(img, [(nx + 100 - 30 * s - 9 * i + 14 * (i % 2), 392 - 9 * s * (1 + i % 3 * .5), 10 + 20 * s + 3 * i, .50 * np.sin(3.14 * min(1, s * .8 + .05 * i))) for i in range(4)] if s > 0 else [])

FACE = """hhhhhhhhhhhhhhhhhhhhh
hhHhhhHHhhhhHhhhHHhhh
hhhhh4hhhh55hhhh5hhHh
hh4hh44hh555hh555hhHh
hh44h44h55555h5556hhh
.h4bbb4455555bbb56hHh
.hb44445555555 5bb6hh
.h4kkkk4555kkkkk6hhh.
.h4iiwk4555iiwwk6h45.
.h4iiw44555iiww56h45.
.h444444555555566h4..
.h4444334555555566h..
.hh444334555555566hh.
..h44444555555566hh..
..h44442225555566h...
...h442444255566h....
....h44455555566hh...
.....h4445555566h....
......44455555.......""".split('\n')
def wide_leave(t, T):
    s = t * 1.6 / T; push = .54 + .04 * s; tail = 252 - (130 * s + 190 * s * s); nx = tail - BL; gone = smooth((s - .90) / .62)
    p = 'reach' if s < 1.18 else 'alone'; w = got(('me', p), lambda: __import__('wren').standing_wide(p)); on = 1 - .22 * smooth((s - .5) / .9)
    pool = .40 + lamp(143, 246, 165, on); img = wide.wide(t, on=on, me=False, push=push, extra=[(got('bag', __import__('wren').bag), (push - .5) * 20, 0, pool), (w, (push - .5) * 20, 0, pool * 1.05)])
    if nx + BL > -12: img = drive(img, nx, push, rider=True, dip=int(s * 9) % 5 == 0, t=t)
    a = 1 - gone; gx = max(tail, -6); g = bands(a * np.clip(1 - np.hypot((XX - gx - 14) / 165, (YY - 366) / 84), 0, 1) ** 1.25 * (XX > tail - 4), 9)[..., None]          # red light left behind on road, mist and Wren
    img = np.clip(img * (1 + g * (1.6, .1, .05)) + g * (54, 6, 4), 0, 255).astype(np.uint8)
    wet = got('wet', lambda: wide.wetmask() | (streaks((H, W), 93, 8, 30, keep=.5) > .4)); z = bands(a * np.clip(1 - np.hypot((XX - gx - 20) / 175, (YY - 392) / 80), 0, 1) * wet * (YY > 379) * (XX > tail - 4), 7)[..., None]; img = np.clip(img + z * (120, 16, 8), 0, 255).astype(np.uint8)   # and in the wet road
    if tail > -30: img = bloom(img, tail - 5, 320, 26, (255, 70, 30), .7, 5)
    img = leaves(img, t, 90 * s)
    b = (s - .92) / .55; img = puffs(img, [(114 - 12 * b, 263 - 7 * b, 5 + 8 * b, .55 * np.sin(3.14 * b))] if 0 < b < 1 else [], (150, 168, 172))   # Wren breathes out
    return puffs(img, [(tail + 6 + 26 * j + 10 * s, 386 - 5 * j * (.5 + s), 11 + 7 * j, (.6 - .1 * j) * (1 - .8 * gone)) for j in range(5)], (88, 84, 98))

# ---- the doors, close
OX0, OX1, OY0, OY1, MID = 38, 232, 98, 420, 135   # the opening; the leaves meet at MID
@cached
def inside():   # what is behind the doors: sickly light, far windows, the driver's place with nobody in it
    L = Layer(); sp = L.m.shape; st, g = blobs(sp, 1, 30, 3), streaks(sp, 2, 6, 24); L.put(L.rect(20, 80, 230, 360), 'glow', np.clip(.52 - .0007 * (L.yy - 100) + .06 * st, 0, 1))
    L.put(L.rect(20, 80, 230, 34), 'paper', np.clip(.70 + .04 * g, 0, 1)); L.add(L.rect(20, 113, 230, 2), -.35)
    for x in range(30, 250, 31): L.add(L.rect(x, 80, 1, 33), -.2)
    q = rr(L, 100, 99, 84, 9, 4); L.put(q, 'glow', .95, .95); L.rim(q, 0, -1, 0, -.2)                                # lamp in the ceiling
    for x, w in ((30, 74), (112, 60), (180, 60)):                                                                 # far windows: the woods outside
        q = rr(L, x, 126, w, 88, 7); L.put(q, 'metal', .5); L.rim(q, 1, 1, .15, -.2); q = rr(L, x + 4, 130, w - 8, 80, 5); L.put(q, 'fog3', np.clip(.30 + .002 * (L.yy - 130), 0, 1))
        for a in range(x + 9, x + w - 6, 13): L.put(q & L.rect(a + a % 5, 130, 4 + a % 3, 80), 'fog3', .16)
        L.add(q & (np.abs((L.xx - x) + (L.yy - 130) * .7 - 40) < 5), .14)
    for x, y, w, h in ((20, 222, 230, 3), (20, 300, 230, 2)): L.put(L.rect(x, y, w, h), 'metal', .55); L.add(L.rect(x, y, w, 1), .2)
    L.put(L.rect(20, 225, 230, 75), 'wood', np.clip(.50 + .06 * g + .05 * st, 0, 1)); L.put(L.rect(20, 302, 230, 140), 'wood', np.clip(.36 + .05 * g, 0, 1))
    # seat: worn plum leather, split seams, one spring
    for q, b in ((rr(L, 78, 172, 46, 96, 10), .50), (rr(L, 70, 262, 58, 22, 7), .58)):
        L.put(q, 'plum', np.clip(b + .06 * st - .002 * np.abs(L.xx - 100), 0, 1)); L.rim(q, 0, -1, .25, -.3); L.rim(q, 1, 0, .12, -.2)
    for x in (90, 101, 112): L.add(L.rect(x, 180, 1, 80), -.18); L.add(L.rect(x + 1, 180, 1, 80), .1)
    for y in (196, 218, 240): [L.put(L.rect(x, y, 2, 2), 'plum', .24) for x in (95, 106)]
    q = L.poly([(103, 226), (109, 223), (113, 232), (108, 238)]); L.put(q, 'paper', .6); L.rim(q, 1, 1)
    L.put(L.rect(94, 284, 12, 40), 'metal', .34); L.rim(L.rect(94, 284, 12, 40), 1, 0)
    k = (L.ell(56, 236, 20, 27) & ~L.ell(56, 236, 17, 24)); L.put(k, 'void', .85); L.add(k & ~sh(k, 0, 1), .15); L.put(L.line([(40, 226), (56, 238), (72, 228)], 3) | L.line([(56, 238), (56, 262)], 3), 'void', .7); L.put(L.ell(56, 237, 5, 5), 'metal', .6)
    L.put(L.poly([(20, 252), (50, 258), (58, 330), (20, 330)]), 'metal', .30); L.put(L.line([(56, 262), (50, 300)], 4), 'metal', .4)
    for x, y in ((41, 268), (41, 280)): q = L.ell(x, y, 5, 5); L.put(q, 'paper', .7, .5); L.rim(q, 0, -1, 0, -.2); L.put(L.line([(x, y), (x + 2, y - 3)], 1), 'red', .4)
    for x in (134, 222): L.put(L.rect(x, 112, 4, 320), 'metal', .66); L.add(L.rect(x, 112, 1, 320), -.25); L.add(L.rect(x + 3, 112, 1, 320), -.25)
    L.put(L.rect(20, 118, 230, 2), 'metal', .7)
    for j, y in enumerate((384, 400)): L.put(L.rect(20, y, 230, 18), 'wood', np.clip(.44 - .08 * j + .06 * g, 0, 1)); L.put(L.rect(20, y, 230, 3), 'metal', .72); [L.add(L.rect(x, y + 1, 3, 1), -.3) for x in range(22, 250, 7)]
    return L
@cached
def outside():   # the bus side round the opening
    L = Layer(); sp = L.m.shape; st, g, gv = blobs(sp, 11, 26, 3), streaks(sp, 12, 6, 24), streaks(sp, 13, 8, 34, axis=0); A = L.rect(-PAD, -PAD, W + 2 * PAD, 436 + PAD); hole = rr(L, OX0, OY0, OX1 - OX0, OY1 - OY0, 6)
    L.put(A, 'red', np.clip(.50 + .05 * st + .03 * g - .0005 * L.yy, 0, 1)); c = L.rect(-PAD, 92, W + 2 * PAD, 196); L.put(c, 'white', np.clip(.60 + .05 * st + .03 * g - .0006 * (L.yy - 92), 0, 1))
    for y in (88, 288): k = L.rect(-PAD, y, W + 2 * PAD, 5); L.put(k, 'metal', .60); L.add(L.rect(-PAD, y, W + 2 * PAD, 1), .22); L.add(L.rect(-PAD, y + 3, W + 2 * PAD, 2), -.28)
    L.put(L.rect(-PAD, -PAD, W + 2 * PAD, PAD + 6), 'void', .4); k = L.rect(-PAD, 6, W + 2 * PAD, 4); L.put(k, 'metal', .5); L.rim(k, 0, -1)
    for x in range(-20, W + PAD, 9): [L.add(L.rect(x, y, 2, 2), -.16) or L.add(L.rect(x, y, 1, 1), .34) for y in (14, 83, 97, 283, 297, 428)]
    for x in (18, 252): L.add(L.rect(x, 294, 1, 140), -.25); L.add(L.rect(x + 1, 294, 1, 140), .12); L.add(L.rect(x, 10, 1, 78), -.2); [L.add(L.rect(x + 4, y, 2, 2), -.1) or L.add(L.rect(x + 4, y, 1, 1), .3) for y in range(302, 430, 11)]
    L.add(A & (gv < -.4), -.06); L.add(A & (gv > .8) & (L.yy > 290), -.09)
    for i, (x, y, rx, ry) in enumerate(((8, 292, 20, 14), (258, 296, 18, 20), (30, 410, 26, 24), (244, 414, 26, 26), (36, 96, 12, 12), (236, 92, 14, 10), (-6, 180, 14, 26), (262, 40, 12, 14), (70, 12, 20, 6))): rust(L, A & L.ell(x, y, rx, ry), 30 + 2 * i, .46)
    for x, y, n in ((6, 100, 30), (12, 299, 44), (246, 98, 36), (256, 300, 60), (28, 300, 20), (261, 98, 18)): L.put(L.rect(x, y, 1, n), 'wood', .66); L.put(L.rect(x + 1, y, 1, n * 2 // 3), 'wood', .52)
    # sign box with the roll blind
    k = rr(L, 78, 20, 114, 62, 7); L.put(k, 'metal', .56); L.rim(k, 0, -1, .3, -.3); L.rim(k, 1, 0, .1, -.1); k = rr(L, 84, 26, 102, 50, 4); L.put(k, 'void', .4); k = L.rect(86, 28, 98, 46); L.put(k, 'coat', np.clip(.30 + .05 * st, 0, 1))
    for y in (33, 51, 69): L.add(L.rect(86, y, 98, 1), .10)
    n = number(L, 135, 51, 48, .72, .72); L.e[n] = np.clip(.78 - .005 * np.abs(L.yy[n] - 50) - .12 * (st[n] > .35), 0, 1)
    for x, y in ((81, 23), (187, 23), (81, 77), (187, 77)): L.put(L.rect(x, y, 2, 2), 'metal', .25)
    # rubber lip, jambs, grab rails, step
    r = rr(L, OX0 - 4, OY0 - 4, OX1 - OX0 + 8, OY1 - OY0 + 8, 8); L.put(r, 'metal', .58); L.rim(r, 0, -1, .2, -.2); L.rim(r, 1, 0, .15, -.15); r = rr(L, OX0 - 1, OY0 - 1, OX1 - OX0 + 2, OY1 - OY0 + 2, 6); L.put(r, 'void', .5)
    for x in (19, 247): limb(L, [(x, 150, 2.5), (x, 270, 2.5)], 'metal', .62, amp=.3); [L.put(rr(L, x - 5, y, 11, 8, 2), 'metal', .5) or L.rim(rr(L, x - 5, y, 11, 8, 2), 0, -1) for y in (142, 270)]
    L.put(L.rect(OX0 - 6, OY1, OX1 - OX0 + 12, 7), 'metal', .62); L.add(L.rect(OX0 - 6, OY1, OX1 - OX0 + 12, 1), .2); L.add(L.rect(OX0 - 6, OY1 + 5, OX1 - OX0 + 12, 2), -.3)
    L.put(L.rect(-PAD, 436, W + 2 * PAD, 80), 'road', np.clip(.24 + .07 * g + .05 * st, 0, 1)); L.put(L.rect(-PAD, 436, W + 2 * PAD, 8), 'void', .4)
    for f in 'mse': getattr(L, f)[hole] = 0
    return L
def leaf_box(L, x, y, w, h, mat, sh_, tex=None):   # fast rectangle for the moving leaves
    a, b = max(0, int(x) + PAD), min(L.m.shape[1], int(x + w) + PAD); q = slice(int(y) + PAD, int(y + h) + PAD), slice(a, b)
    if a < b: L.m[q] = MATS[mat]; L.s[q] = sh_ if tex is None else np.clip(sh_ + tex[q], 0, 1); L.e[q] = 0
def leaves_door(c):   # both leaves, each a narrow and a wide folding panel (the wide pane frames the face), c = 1 shut .. 0.2 folded away. -> Layer, glass mask
    L = blank(); gl = np.zeros(L.m.shape, bool); tex = got('tx', lambda: .06 * blobs(L.m.shape, 5, 20, 3) + .03 * streaks(L.m.shape, 6, 5, 20, axis=0)); gr = got('gr', grime)
    a, b = max(5, round(15 * c)), max(12, round(82 * c)); f = (1 - c) * .22
    for sd in (0, 1):
        for j, (x, w) in enumerate(((OX0, a), (OX0 + a, b))):
            if sd: x = OX0 + OX1 - x - w
            sl = min(5 if j == 0 else 6, max(2, w // 3)); base = .50 + (f if j else -f); gx, gw = x + sl, w - 2 * sl
            leaf_box(L, x, OY0, w, OY1 - OY0, 'red', base, tex)
            for q, d in ((0, .16), (w - 1, -.28)): leaf_box(L, x + q, OY0, 1, OY1 - OY0, 'red', base + d)
            if gw > 1:
                leaf_box(L, gx - 1, OY0 + 9, gw + 2, 189, 'void', .5); k = slice(OY0 + 10 + PAD, OY0 + 197 + PAD), slice(int(gx) + PAD, int(gx + gw) + PAD); L.m[k] = 0; gl[k] = True
                for n in 'mse': z = getattr(L, n)[k]; o = getattr(gr, n)[k]; q = gr.m[k] > 0; z[q] = o[q]
                leaf_box(L, gx - 1, OY0 + 197, gw + 2, 2, 'metal', .62); leaf_box(L, gx, 340, gw, 64, 'red', base - .08, tex); leaf_box(L, gx, 340, gw, 1, 'red', .2); leaf_box(L, gx, 403, gw, 1, 'red', .68); leaf_box(L, gx, 340, 1, 64, 'red', .2)
                if j: leaf_box(L, gx, 308, gw, 3, 'metal', .62); leaf_box(L, gx, 308, gw, 1, 'metal', .82)
            for y in (OY0 + 5, 330, 336, 410): leaf_box(L, x + w // 2, y, 1, 1, 'red', .74)
        e = OX0 + a + b - 3 if sd == 0 else OX1 - a - b; leaf_box(L, e, OY0, 3, OY1 - OY0, 'void', .62); leaf_box(L, e + (0 if sd == 0 else 2), OY0, 1, OY1 - OY0, 'void', .95)   # rubber edges
        h = OX0 + a - 1 if sd == 0 else OX1 - a - 1; [leaf_box(L, h, y, 2, 12, 'metal', .66) for y in (116, 200, 284, 380)]      # hinges
    return L, gl
def grime():   # dirt, streaks and shine that sit on the glass (screen-fixed)
    L = Layer(); sp = L.m.shape; gv = streaks(sp, 21, 6, 30, axis=0, keep=.6); d = blobs(sp, 22, 15, 3) + np.clip((L.yy - 235) / 60, 0, 1) * .9 + np.clip((120 - L.yy) / 16, 0, 1) * .6 + .35 * gv
    k = (d > 1.0) & (L.yy > 100) & (L.yy < 300); L.put(k, 'wood', np.clip(.40 + .05 * gv, 0, 1)); L.put(k & (d > 1.35), 'wood', .28)
    for a in (74, 82, 196): L.put((np.abs(L.xx + (L.yy - 200) * .45 - a) < (2 if a != 82 else 1)) & (L.yy < 262) & (L.yy > 116) & (blobs(sp, a, 9) > -.3), 'pale', .5)
    return L
@cached
def hand(p):   # Wren's right hand reaching in from the left, back of the hand to us, thumb up. p 0 reaching, 1 pressed flat, 2 giving up
    L = Layer(); y = 268; lt = (.8, -.6)
    limb(L, [(-60, 304, 25), (10, 291, 22), (46, 280, 18)], 'red', .50, lt, .22)
    for a in ([(8, 272), (14, 284), (12, 300)], [(26, 268), (31, 282), (28, 298)], [(-6, 280), (2, 296)], [(38, 268), (42, 278)]): L.add(L.line(a, 2), -.13); L.add(sh(L.line(a, 1), 2, 0), .09)
    limb(L, [(45, 280, 17), (56, 277, 16)], 'paper', .60, lt, .24); fur = streaks(L.m.shape, 8, 2, 5, axis=0, keep=.3); L.add((L.m == MATS['paper']), .09 * fur)
    sp = (0, 5, 1)[p]; bend = (0, 0, 7)[p]; bx, by = 84, y + 4
    limb(L, [(62, 275, 9.5), (74, 273, 11)], 'skin', .56, lt, .18)
    tips = [(121 - bend, y + 21 + sp), (128 - bend, y + 11 + sp * .4), (130 - bend, y - 1 - sp * .3), (125 - bend, y - 12 - sp)]
    for i, (tx, ty) in enumerate(tips):
        kx, ky = 87 + (0, 2, 2, 0)[i], y + (15, 8, 0, -6)[i]; mx, my = (kx + tx) / 2 + 1, (ky + ty) / 2 - (2 + bend * .5); r = (3.4, 4, 4.2, 4)[i]
        limb(L, [(kx, ky, r + .6), (mx, my, r), (tx, ty, r - .8)], 'skin', .60, lt, .18); L.add(L.line([(mx - 1, my - 2), (mx - 1, my + 1)], 1), -.13); q = L.ell(tx + .5, ty - .6, 2.2, 1.6); L.put(q, 'skin', .86)
    limb(L, [(72, 266, 6), (84, y - 15, 5), (97, y - 23 - sp * .6, 3.6)], 'skin', .60, lt, .18); L.put(L.ell(97.5, y - 24 - sp * .6, 2.2, 1.5), 'skin', .86)
    k = L.ell(80, y + 4, 11.5, 12.5); L.put(k, 'skin', np.clip(.57 + .008 * (L.xx - 80) - .007 * (L.yy - y), 0, 1))
    for i in range(4): kx, ky = 87 + (0, 2, 2, 0)[i], y + (15, 8, 0, -6)[i]; L.add(L.ell(kx, ky, 2, 2), .09); L.add(L.line([(kx - 12, y + 4 + (ky - y - 4) * .5), (kx - 4, ky)], 1), -.05)
    return L
def _silhouette():   # stand-in until passenger.behind_glass exists
    L = Layer(); x = 135
    k = L.poly([(x - 48, 330), (x - 44, 262), (x - 14, 238), (x + 14, 238), (x + 44, 262), (x + 48, 330), (x + 48, 440), (x - 48, 440)]); L.put(k, 'coat', .5); L.rim(k, -1, -1, .2, -.2)
    k = L.ell(x, 206, 17, 28); L.put(k, 'pale', .5); L.add(k & (L.yy < 206), -.34); L.put(L.rect(x - 6, 220, 12, 1), 'pale', .16); k = rr(L, x - 21, 146, 42, 34, 6); L.put(k, 'coat', .54); L.rim(k, 0, -1); L.put(L.rect(x - 21, 170, 42, 7), 'red', .34); k = L.ell(x, 181, 44, 6); L.put(k, 'coat', .6); L.rim(k, 0, -1); return outline(L)
def _him():
    try: import passenger; b = passenger.behind_glass()
    except Exception: b = _silhouette()
    ys = np.where((b.m > 0).any(1))[0]; y0 = int(ys[-1]) - PAD; xs = np.where(b.m[ys[-1] - 2] > 0)[0] - PAD; x0, x1 = int(xs[0]), int(xs[-1]); g = streaks(b.m.shape, 88, 10, 40, axis=0)   # the bust ends at the hips: the coat goes on down to the step
    if y0 >= 392: return b
    L = Layer(); k = L.poly([(x0, y0 - 2), (x1, y0 - 2), (x1 - 3, 392), (x0 + 3, 392)]); L.put(k, 'coat', np.clip(.40 - .0016 * (L.xx - x0) + .05 * g, 0, 1)); L.rim(k, -1, 0, .2, -.2); c = (x0 + x1) // 2
    for a, d in ((c, 4), (c - 22, -6), (c + 24, 5), (c - 38, -3)): z = L.line([(a, y0), (a + d, 392)], 1); L.add(z & k, -.16); L.add(sh(z, 1, 0) & k, .09)
    outline(L); stamp(L, b, 0, 0); return L

def shot_doors(t, T):
    u = t / T; P = got('doors', lambda: dict(i=inside(), o=outside(), him=_him(), h=[hand(p) for p in range(3)], f=blobs((H, W), 41, 12, 3)))
    back = smooth((u - .07) / .22); c = .22 + .78 * smooth((u - .495) / .265) ** 1.15; shut = np.clip((u - .76) / .04, 0, 1)
    knock = int(round(np.sin(shut * 3.14)))                                                                       # the leaves meet and give one pixel
    leaf, gl = leaves_door(c - .012 * knock); gl = gl[PAD:PAD + H, PAD:PAD + W]
    fl = 1 + .03 * np.sin(t * 5.1) + .02 * np.sin(t * 13); li = (.80 + lamp(142, 100, 380, .72)) * fl; li = li * np.where(gl, .82, 1)
    hx = 14 + 17 * back + round(.6 * np.sin(t * 1.3)); hy = -round(3 * np.sin(np.clip((u - .07) / .22, 0, 1) * 6.28) ** 2) - round(.5 + .5 * np.sin(t * 1.7))
    parts = [(P['i'], 0, 0, li), (stamp(blank(), P['him'], hx, hy), 0, 0, li * (1.02 - .16 * back)), (leaf, 0, 0, .72 + lamp(135, 60, 380, .34)), (P['o'], 0, 0, .72 + lamp(135, 56, 260, .5))]
    r = smooth((u - .45) / .29); touch = smooth((u - .77) / .05); off = smooth((u - .89) / .10)
    if r > 0: parts.append((stamp(blank(), P['h'][0 if touch < .5 else 1 if off < .5 else 2], -150 * (1 - r) - 9 + 4 * touch - 12 * off, 14 * (1 - r) + 3 * off), 0, 0, .66 + lamp(150, 240, 200, .7) * (1.1 - .3 * shut)))
    img = compose(parts)
    fg = smooth((u - .72) / .18) * (.86 + .14 * np.sin(t * 3)); d = np.hypot((XX - 205) / 24, (YY - 222) / 32)                 # breath on the inside of the glass, beside the mouth
    if fg > .02:
        q = bands(np.clip((1.35 - d + .35 * P['f']) * fg, 0, .95), 5) * gl * ((leaf.m[PAD:PAD + H, PAD:PAD + W] == 0) & (XX > MID)); img = np.clip(img * (1 - q[..., None] * .85) + np.array((176, 192, 176)) * q[..., None] * .85, 0, 255).astype(np.uint8)
    if u > .80: x, y = int(127 + hx), int(184 + hy); a = smooth((u - .80) / .10); img[y, x:x + 2] = (img[y, x:x + 2] * (1 - a) + RAMP[MATS['eye'], 5] * a).astype(np.uint8); img = bloom(img, x + 1, y, 7, (255, 120, 40), .5 * a, 4)   # one ember under the brim
    img = bloom(img, 135, 51, 60, (255, 200, 110), .16 * fl, 5)
    y = np.arange(440, H); s = np.clip(436 - (y - 436) * 3, 0, H - 1); w = got('dw', lambda: streaks((H, W), 95, 8, 34, keep=.4) > -.2)[y][..., None]     # wet road under the step
    img[y] = np.where(w, np.maximum(img[y], (img[s] * .42).astype(np.uint8)), img[y]); return img

SHOTS = dict(wide_arrive=2.8, shot_doors=3.03, wide_leave=1.4)
if __name__ == '__main__':
    import time; out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/087405508710/scratchpad/bus'; os.makedirs(out, exist_ok=True)
    for n in (sys.argv[2].split(',') if len(sys.argv) > 2 else SHOTS):
        T = SHOTS[n]; f = globals()[n]; b = time.time(); f(0, T); b = time.time() - b; c = []; strip = []
        for j in range(8):
            t = min(T * j / 7, T - 1 / FPS); a = time.time(); i = f(t, T); c.append(time.time() - a); assert i.shape == (H, W, 3) and i.dtype == np.uint8; strip.append(i)
            if j in (0, 3, 4, 7): save(i, f'{out}/{n}_{j}.png', 3)
        assert (f(T / 2, T) == f(T / 2, T)).all(); f(T / 2, T * 1.3)
        save(np.vstack([np.hstack(strip[:4]), np.hstack(strip[4:])]), f'{out}/{n}_strip.png', 1); print(n, 'build %.1f' % b, 'frame %.3f max %.3f' % (np.median(c), max(c)))
