# The wide shot: the bus stop in the woods. Layers are painted once; every frame only relights and slides them.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import numpy as np
from engine.px import *
GY = 364   # ground line under the shelter
LAMP = (143, 206)

@cached
def sky():
    L = Layer(); a = L.rect(-PAD, -PAD, W + 2 * PAD, H + 2 * PAD)
    L.put(a, 'sky', np.clip(.18 + .0021 * (L.yy + 10) + .10 * blobs(L.m.shape, 3, 46, 3) * (L.yy < 210), 0, 1))
    r = np.random.default_rng(5)
    for _ in range(70):
        x, y = r.integers(-PAD, W + PAD), r.integers(-PAD, 170); L.put(L.rect(x, y, 1, 1), 'white', r.choice([.35, .5, .8], p=[.6, .3, .1]))
    k = L.ell(214, 52, 18, 18); L.put(k, 'white', np.clip(.86 - .02 * (L.xx - 208) + .10 * blobs(L.m.shape, 8, 7, 2), .55, .99)); L.rim(k, -1, -1, .06, -.12)
    return L
@cached
def woods(i):   # three depths of misty forest, far to near
    L = Layer(); mat = ('fog1', 'fog2', 'fog3')[i]; r = np.random.default_rng(20 + i)
    if i == 0:
        L.put(L.yy > 250 + 8 * np.sin(L.xx / 23), mat, .45)
        for _ in range(17): conifer(L, int(r.integers(-20, W + 20)), 330, int(r.integers(120, 205)), int(r.integers(30, 50)), mat, int(r.integers(1e6)), .33)
    if i == 1:
        for x in (-8, 20, 58, 116, 152, 171, 186, 236, 262, 284): trunk(L, x + r.integers(-5, 5), -PAD, GY + 4, int(r.integers(7, 13)), mat, int(r.integers(1e6)), .36, -1, r.integers(-8, 8))
        for _ in range(9): conifer(L, int(r.integers(-20, W + 20)), 352, int(r.integers(70, 150)), int(r.integers(30, 52)), mat, int(r.integers(1e6)), .27)
        for x, y, a in ((58, 120, 150), (116, 90, 30), (171, 110, 145), (236, 80, 20), (262, 140, 160)): branch(L, x, y, a, 34, 3, mat, x, .3, 3)
    if i == 2:
        for x, w in ((4, 17), (92, 15), (180, 14), (250, 19)): trunk(L, x, -PAD, GY + 6, w, mat, 40 + x, .34, -1, r.integers(-10, 10))
        for x, y, a in ((92, 96, 155), (92, 60, 28), (180, 74, 150), (250, 100, 165), (250, 50, 130)): branch(L, x, y, a, 42, 4, mat, x + y, .26, 4)
        foliage(L, [(x, GY - r.integers(2, 16), r.integers(13, 24), r.integers(9, 18)) for x in range(-20, W + 24, 13)], mat, 77, base=.36, amp=.3, dens=.55)
    # mist lies in the bottom of every depth: the trunks fade as they go down
    fade = np.clip((L.yy - 215) / 130, 0, 1); L.add(L.m > 0, fade * (.26, .2, .1)[i]); return L

@cached
def shelter():
    L = Layer()
    # back wall boards (left part), a low rail and open woods on the right
    for j, x in enumerate(range(46, 122, 11)): plank(L, x, 183, 11 - (j in (2, 5)), GY - 186 + (j * 7 % 5), 'wood2', .60 - .05 * (j % 3), 100 + j, vert=True)
    L.add(L.rect(46, 183, 77, 16), -.28); L.add(L.rect(46, 199, 77, 7), -.12)
    for y in (250, 338): plank(L, 46, y, 76, 6, 'wood2', .5, y)
    for y in (300, 330): plank(L, 121, y, 102, 6, 'wood', .42, y)
    # rule board
    k = L.rect(51, 207, 62, 38); L.put(L.rect(50, 206, 64, 40), 'wood', .2); L.put(k, 'paper', np.clip(.68 + .04 * blobs(L.m.shape, 12, 9), 0, 1)); L.rim(k, -1, -1, .1, -.18)
    for i, w in enumerate(('NEVER', 'WAIT', 'ALONE')): L.text((62, 65, 62)[i], 209 + 11 * i, w, 'red', .42, 8, True)
    for p in ((53, 209), (110, 209), (53, 242), (110, 242)): L.put(L.rect(*p, 1, 1), 'metal', .2)
    # torn timetable
    k = L.poly([(51, 262), (84, 261), (85, 293), (75, 297), (69, 293), (52, 296)]); L.put(k, 'paper', .60); L.rim(k, -1, -1, .1, -.2)
    for y in range(266, 291, 4):
        for x in (54, 64, 74): L.put(L.rect(x, y, 6 + (x * y) % 3, 1), 'paper', .30)
    # posts, beam, rafters
    for x in (38, 222): plank(L, x, 176, 11, GY - 174, 'wood', .50, x, vert=True); L.put(L.rect(x - 2, GY - 9, 15, 11), 'road', .55); L.rim(L.rect(x - 2, GY - 9, 15, 11), 0, -1)
    for x, d in ((49, 1), (222, -1)): L.put(L.poly([(x, 206), (x + 22 * d, 184), (x + 28 * d, 184), (x, 214)]), 'wood', .36)
    plank(L, 28, 173, 214, 11, 'wood', .47, 9)
    for x in range(34, 240, 19): L.put(L.rect(x, 168, 6, 10), 'wood', .30); L.add(L.rect(x, 168, 1, 10), .15)
    # shingle roof, sagging and mossy
    top, bot = 112, 171; r = np.random.default_rng(4); moss = blobs(L.m.shape, 31, 17, 3)
    for n, y in enumerate(range(top, bot, 7)):
        f = (y - top) / (bot - top); xl, xr = 47 - 32 * f, 223 + 32 * f; x = xl - (n % 2) * 5
        while x < xr:
            w = int(r.integers(8, 13)); sag = 2.5 * np.sin((x - xl) / (xr - xl) * 3.14); a, b = max(x, xl), min(x + w - 1, xr)
            if b > a:
                k = L.rect(round(a), round(y + sag), round(b - a), 8 if r.random() > .05 else 5); v = .44 + .10 * (1 - f) + r.normal(0, .055)
                L.put(k, 'roof', np.clip(v + .12 * (moss > .25), 0, 1)); L.add(L.rect(round(a), round(y + sag), round(b - a), 1), .12); L.add(L.rect(round(a), round(y + sag) + 6, round(b - a), 1), -.2)
                L.put(L.rect(round(b), round(y + sag), 1, 7), 'roof', .06)
            x += w
    foliage(L, [(70, 113, 16, 4), (190, 112, 20, 4), (30, 167, 10, 4), (128, 114, 9, 3)], 'leaf', 6, base=.4)
    k = L.rect(13, 170, 244, 4); L.put(k, 'wood', .34); L.add(L.rect(13, 170, 244, 1), .15)
    for x in range(20, 252, 9): L.put(L.rect(x, 174, 1, 1 + (x * 7) % 5), 'leaf', .28)
    # lamp: cord, tin shade, bulb
    L.put(L.rect(LAMP[0], 184, 1, 11), 'void', .5); k = L.poly([(139, 194), (147, 194), (153, 202), (133, 202)]); L.put(k, 'metal', .5); L.rim(k, -1, -1)
    return L
def bulb(on):
    L = Layer(); k = L.ell(LAMP[0], 204, 4, 4) & (L.yy >= 202); L.put(k, 'glow' if on else 'metal', .95 if on else .3, .95 if on else 0); return L
@cached
def bench():
    L = Layer()
    for x in (68, 208): L.put(L.rect(x, 300, 6, GY - 298), 'wood', .30); L.add(L.rect(x, 300, 1, GY - 298), .18)
    for j, y in enumerate((297, 307)): plank(L, 62, y, 158, 8, 'wood', .56 - .05 * j, 60 + j)
    plank(L, 58, 326, 166, 6, 'wood', .72, 66); plank(L, 58, 332, 166, 4, 'wood', .36, 67); return L

@cached
def ground():
    L = Layer(); k = L.yy >= GY - 3; g = streaks(L.m.shape, 50, 4, 16); st = blobs(L.m.shape, 51, 20, 3)
    L.put(k, 'grass', np.clip(.36 + .06 * g + .08 * st, 0, 1))
    r = np.random.default_rng(8)      # paving slabs under the shelter
    x = 18
    while x < 252:
        w = int(r.integers(15, 27)); q = L.rect(x, GY - 3, w - 1, 11); L.put(q, 'road', np.clip(.70 + .05 * g + r.normal(0, .03), 0, 1)); L.rim(q, 0, -1, .1, -.22); L.put(L.rect(x + w - 1, GY - 3, 1, 11), 'road', .08); x += w
    q = L.rect(-PAD, GY + 8, W + 2 * PAD, 7); L.put(q, 'road', np.clip(.60 + .06 * g, 0, 1)); L.rim(q, 0, -1, .2, -.35)   # kerb
    for x in range(-PAD, W + PAD, 37): L.put(L.rect(x, GY + 8, 1, 7), 'road', .1)
    q = L.yy >= GY + 15; L.put(q, 'road', np.clip(.40 + .07 * g + .09 * st - .0006 * (L.yy - GY), 0, 1))                  # wet road
    for x0 in (-30, 62, 154, 246): L.put(L.poly([(x0, 436), (x0 + 50, 436), (x0 + 46, 442), (x0 - 7, 442)]), 'white', np.clip(.46 + .1 * g, 0, 1))
    c = L.line([(20, 392), (38, 398), (51, 394), (76, 404), (88, 401)], 1) | L.line([(190, 470), (204, 461), (226, 463), (240, 452)], 1); L.put(c, 'road', .1)
    tufts(L, -PAD, 20, GY, 'grass', 2, 5, 14, .40); tufts(L, 250, W + PAD, GY, 'grass', 3, 5, 15, .40); tufts(L, 18, 252, GY - 2, 'grass', 4, 2, 6, .42, 5); tufts(L, -PAD, W + PAD, GY + 8, 'grass', 9, 1, 4, .36, 9)
    return L
def wetmask():   # where the road mirrors: puddle shapes, denser near the kerb
    b = blobs((H, W), 91, 26, 3); s = streaks((H, W), 92, 6, 26); return (YY > GY + 15) & (b + .5 * s > .05 + (YY - GY - 15) / 190)

@cached
def stop_pole():
    L = Layer(); x = 25; L.put(L.rect(x - 1, 214, 3, GY - 208), 'metal', .46); L.add(L.rect(x + 1, 214, 1, GY - 208), .2); L.add(L.rect(x - 1, 214, 1, GY - 208), -.2)
    k = L.ell(x, 206, 15, 15); L.put(k, 'white', .55); L.put(L.ell(x, 206, 13, 13), 'red', np.clip(.50 + .08 * blobs(L.m.shape, 5, 6), 0, 1)); L.rim(k, 1, 0, .2, -.2)
    L.put(L.rect(x - 12, 201, 25, 10), 'white', .62); L.text(x - 9, 200, 'BUS', 'red', .2, 8)
    for a, y in ((x + 5, 213), (x - 11, 213), (x + 7, 196)): L.put(L.rect(a, y, 2, 2), 'wood', .5)
    k = L.rect(x - 8, 244, 17, 23); L.put(k, 'paper', .55); L.rim(k, 1, -1); L.text(x - 5, 245, '13', 'red', .3, 8)
    for y in (258, 261, 264): L.put(L.rect(x - 5, y, 11, 1), 'paper', .28)
    return outline(L)

def narrator():   # the teller: red hoodie, seated, hands between the knees
    L = Layer(); x = 100
    for sx, kx in ((-1, x - 8), (1, x + 8)):     # legs
        k = L.poly([(x + sx * 2, 322), (x + sx * 11, 322), (kx + 5, 338), (kx + 4, 358), (kx - 4, 358), (kx - 5, 338)]); L.put(k, 'jean', .52); L.rim(k, 1, -1, .16, -.22)
        k = L.poly([(kx - 5, 356), (kx + 5, 356), (kx + 7 * (1 if sx > 0 else .8), 363), (kx - 7, 363)]); L.put(k, 'white', .55); L.rim(k, 1, -1, .15, -.3); L.put(L.rect(kx - 6, 362, 13, 1), 'void', .3)
    k = L.poly([(x - 12, 287), (x - 6, 282), (x + 6, 282), (x + 12, 287), (x + 13, 328), (x - 13, 328)]); L.put(k, 'red', np.clip(.50 + .012 * (L.xx - x), 0, 1)); L.rim(k, 1, -1, .18, -.25)
    for a in ([(x - 4, 292), (x - 6, 305), (x - 4, 318)], [(x + 7, 296), (x + 5, 310)], [(x, 290), (x, 326)]): L.add(L.line(a, 1), -.16)
    k = L.rect(x - 8, 312, 16, 9); L.add(k, -.07); L.add(L.rect(x - 8, 312, 16, 1), -.14)
    for sx in (-1, 1):
        k = L.poly([(x + sx * 9, 287), (x + sx * 14, 291), (x + sx * 15, 310), (x + sx * 6, 324), (x + sx * 2, 320), (x + sx * 9, 308)]); L.put(k, 'red', .56 if sx > 0 else .44); L.rim(k, 1, -1, .16, -.24)
        L.add(L.line([(x + sx * 12, 303), (x + sx * 9, 306)], 1), -.2)
    k = L.ell(x, 324, 5, 4); L.put(k, 'skin', .58); L.rim(k, 1, -1, .14, -.25); L.add(L.rect(x, 322, 1, 5), -.2)
    k = L.ell(x, 273, 10, 13); L.put(k, 'red', .46); L.rim(k, 1, -1, .2, -.25)                       # hood
    k = L.ell(x + 1, 274, 7, 9); L.put(k, 'skin', np.clip(.56 + .02 * (L.xx - x), 0, 1)); L.add(L.rect(x - 8, 263, 18, 6), -.24)
    L.put(L.poly([(x - 6, 270), (x - 5, 265), (x + 1, 264), (x + 7, 266), (x + 8, 270), (x + 4, 268), (x, 270), (x - 3, 268)]), 'wood', .18)   # fringe
    for ex in (x - 2, x + 4): L.put(L.rect(ex, 273, 2, 2), 'void', .2); L.put(L.rect(ex, 271, 3, 1), 'wood', .16)
    L.put(L.rect(x + 1, 277, 1, 1), 'skin', .42); L.put(L.rect(x, 280, 3, 1), 'skin', .2)
    for sx in (-2, 4): L.put(L.rect(x + sx, 286, 1, 7), 'white', .55)
    return L
def bag():
    L = Layer(); k = L.poly([(72, 342), (75, 336), (86, 336), (89, 342), (90, 363), (71, 363)]); L.put(k, 'leaf', .52); L.rim(k, 1, -1, .16, -.24); q = L.rect(75, 349, 11, 9); L.add(q, -.1); L.rim(q, 1, -1, .1, -.15); L.put(L.rect(79, 341, 3, 4), 'white', .5); return L
def stranger():   # too tall, too still: hat, long coat, pale hands flat on the knees
    L = Layer(); x = 178
    for sx in (-1, 1):
        kx = x + sx * 9; k = L.poly([(x + sx * 1, 318), (x + sx * 13, 318), (kx + 5, 334), (kx + 4, 360), (kx - 4, 360), (kx - 5, 334)]); L.put(k, 'coat', .52); L.rim(k, -1, -1, .2, -.25)
        k = L.poly([(kx - 5, 357), (kx + 4, 357), (kx + 7, 363), (kx - 6, 363)]); L.put(k, 'void', .7); L.rim(k, -1, -1, .3, -.2)
    k = L.poly([(x - 15, 281), (x - 6, 272), (x + 6, 272), (x + 15, 281), (x + 17, 340), (x + 11, 352), (x - 12, 352), (x - 17, 340)]); L.put(k, 'coat', np.clip(.54 - .012 * (L.xx - x), 0, 1)); L.rim(k, -1, -1, .24, -.25)
    for a in ([(x, 280), (x - 1, 352)], [(x - 8, 300), (x - 10, 345)], [(x + 8, 292), (x + 9, 346)]): L.add(L.line(a, 1), -.22)
    for y in (292, 304, 316): L.put(L.rect(x + 3, y, 2, 2), 'metal', .62)
    for a in ([(x - 1, 278), (x - 9, 275), (x - 5, 292)], [(x + 1, 278), (x + 9, 275), (x + 5, 292)]): k = L.poly(a); L.put(k, 'coat', .62); L.rim(k, -1, -1, .2, -.2)
    for sx in (-1, 1):
        k = L.poly([(x + sx * 12, 279), (x + sx * 18, 285), (x + sx * 19, 312), (x + sx * 12, 330), (x + sx * 7, 328), (x + sx * 12, 310)]); L.put(k, 'coat', .60 if sx < 0 else .44); L.rim(k, -1, -1, .2, -.25)
        for f in range(4): L.put(L.rect(x + sx * 9 - 4 + f * 2, 328, 1, 9 - abs(f - 1)), 'pale', .68 - .05 * f)     # long fingers
        L.put(L.rect(x + sx * 9 - 4, 326, 8, 4), 'pale', .62)
    k = L.poly([(x - 6, 256), (x + 6, 256), (x + 6, 268), (x + 2, 274), (x - 2, 274), (x - 6, 268)]); L.put(k, 'pale', .56); L.rim(k, -1, 1, .1, -.22); L.add(L.rect(x - 7, 254, 14, 8), -.42)
    L.put(L.rect(x - 3, 270, 7, 1), 'pale', .16)
    k = L.poly([(x - 8, 254), (x - 7, 242), (x - 3, 240), (x + 4, 241), (x + 8, 243), (x + 8, 254)]); L.put(k, 'coat', .62); L.rim(k, -1, -1, .2, -.2); L.put(L.rect(x - 8, 251, 16, 3), 'red', .28)
    k = L.poly([(x - 17, 256), (x - 14, 253), (x + 14, 253), (x + 17, 256), (x + 10, 258), (x - 10, 258)]); L.put(k, 'coat', .66); L.rim(k, 0, -1, .2, -.3)
    return L
@cached
def front():   # nearest frame: black trunk on the left edge, hanging leaves, grass at the bottom
    L = Layer(); trunk(L, -10, -PAD, H + PAD, 30, 'near', 71, .42, 1, 4)
    branch(L, -2, 70, 34, 80, 7, 'near', 12, .4, 4); branch(L, W + 14, 20, 200, 60, 5, 'near', 15, .4, 4)
    foliage(L, [(x, y, a, b) for x, y, a, b in ((20, -6, 44, 22), (74, -10, 40, 18), (8, 24, 30, 20), (128, -14, 34, 15), (236, -10, 46, 20), (266, 14, 26, 24), (184, -16, 30, 13), (46, 16, 22, 12))], 'leaf', 13, base=.3, amp=.34, dens=.6)
    tufts(L, -PAD, W + PAD, lambda x: 486 - 26 * abs((x - 135) / 159) ** 3, 'near', 14, 8, 30, .4); return L

_c = {}
def parts():
    if not _c: _c.update(sky=sky(), w0=woods(0), w1=woods(1), w2=woods(2), ground=ground(), shelter=shelter(), bench=bench(), pole=stop_pole(), me=narrator(), bag=bag(), him=stranger(), front=front(), on=bulb(1), off=bulb(0), wet=wetmask())
    return _c
def eyes(img, x, y, open_, dx=0, size=2, gap=6):   # a pair of ember eyes in the woods; open_ 0..1
    h = max(1, round(size * open_))
    if open_ > .05:
        for ex in (x, x + gap): img[y - h // 2:y - h // 2 + h, ex:ex + size] = RAMP[MATS['eye'], 6]; img[y - h // 2 + h, ex:ex + size] = RAMP[MATS['eye'], 3]
    return img
def wide(t=0, on=1., him=False, me=True, push=0., extra=(), him_dx=0):
    """on: lamp level 0..1; push: 0..1 slow sideways drift of the depths; extra: more (Layer,dx,dy,light) parts between shelter and front (the bus)."""
    P = parts(); fl = on * (1 + .03 * np.sin(t * 9) + .02 * np.sin(t * 23)); sway = np.sin(t * 1.1) * 2 * (on > 0)
    pool = lamp(LAMP[0] + sway, LAMP[1] + 40, 165, 1.0 * fl, 1, 1.05); cone = lamp(LAMP[0] + sway * 3, GY + 10, 130, .62 * fl, 1.25, .5)
    li = .36 + pool * 1.25 + cone * 1.2; near = .36 + pool * .8 + cone * 1.7; d = lambda k: (push - .5) * k
    pr = [(P['sky'], d(2), 0, 1), (P['w0'], d(5), 0, 1), (P['w1'], d(9), 0, 1), (P['w2'], d(14), 0, .92 + pool * .35), (P['ground'], d(20), 0, near), (P['shelter'], d(20), 0, li), (P['bench'], d(20), 0, li)]
    if me: pr += [(P['bag'], d(20), 0, li), (P['me'], d(20), round(.5 + .5 * np.sin(t * 1.9)) * 0, li)]
    if him: pr += [(P['him'], d(20) + him_dx, 0, li)]
    pr += [(P['on' if on > .3 else 'off'], d(20) + sway * .5, 0, 1 if on > .3 else .4), (P['pole'], d(20), 0, .5 + pool * .7), *extra, (P['front'], d(36), 0, .9 + pool * .3)]
    img = compose(pr, mirror=(GY + 15, H, P['wet'], .62))
    if on > .3: img = bloom(img, LAMP[0] + d(20) + sway * .5, 206, 46, a=.34 * fl); img = bloom(img, LAMP[0] + d(20) + sway * .5, 205, 12, (255, 240, 190), .6 * fl, 3)
    return img
if __name__ == '__main__':
    import time; a = time.time(); i = wide(him=True); print('build', time.time() - a); a = time.time(); wide(1.); print('frame', time.time() - a)
    save(i, sys.argv[1], 3)
