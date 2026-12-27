# Scene 8, inside the cold store: the lamp burns only while the door stands open, and he can't quite hold it shut.
from street3 import *
from whistler import Pen
from shadow import A
ICE = (.60, .90, 1.14)   # the colour of the light in here
def block(L, x, y, w, h, seed, b=.62):   # one block of ice: cloudy inside, bright edges, a crack
    r = np.random.default_rng(seed); k = L.rect(x, y, w, h); u, v = (L.xx - x) / w, (L.yy - y) / h; c = np.exp(-(((u - .5) / .30) ** 2 + ((v - .55) / .34) ** 2)); L.put(k, 'white', np.clip(b - .13 * c + .08 * blobs(L.m.shape, seed, 13, 3) + .06 * (1 - v), 0, 1)); L.add(k & (np.abs(u - .5) < .03 + .02 * np.sin(v * 9)), .06)
    L.add(L.rect(x, y, w, 2) | L.rect(x, y, 2, h), .22); L.add(L.rect(x + 3, y + 3, w - 6, 1), .10); L.add(L.rect(x, y + h - 3, w, 3) | L.rect(x + w - 3, y, 3, h), -.26); a = [(x + w * r.uniform(.2, .8), y)]
    for _ in range(4): a.append((a[-1][0] + r.uniform(-9, 9), a[-1][1] + h * .16))
    L.add(L.line(a, 1) & k, .20)
def icicles(L, x0, x1, y, seed, lo=5, hi=26):
    r = np.random.default_rng(seed); x = x0
    while x < x1: w, h = r.uniform(3, 7), r.uniform(lo, hi); k = L.poly([(x - w / 2, y), (x + w / 2, y), (x, y + h)]); L.put(k, 'white', .72); L.add(k & ~sh(k, 1, 0), .18); L.add(k & ~sh(k, -1, 0), -.2); x += r.uniform(4, 11)
@cached
def _room():
    L = Layer(); b, f = blobs(L.m.shape, 61, 40, 3), blobs(L.m.shape, 62, 6); L.put(L.yy < 226, 'white', np.clip(.44 + .09 * b + .05 * f - .10 * (L.xx.astype(int) % 58 == 0), 0, 1)); L.put(L.yy >= 226, 'white', np.clip(.54 + .06 * f + .05 * b - (L.yy - 226) * .002, 0, 1)); L.add(L.rect(-PAD, 224, 600, 3), -.18)
    for i, (y, x0) in enumerate(((168, 262), (110, 290), (52, 262))):
        for j in range(4): block(L, x0 + j * 74, y, 72, 57, 20 + i * 5 + j)
    k = L.rect(-PAD, 8, 540, 7); L.put(k, 'metal', .56); L.rim(k, 0, -1, .2, -.2)
    for x, h in ((132, 34), (228, 44), (256, 26)):   # empty hooks on the rail
        L.put(L.rect(x, 14, 2, h), 'metal', .6); r = np.hypot(L.xx - x - 6, L.yy - 16 - h); L.put((np.abs(r - 6) < 1.6) & ((L.yy > 14 + h) | (L.xx > x + 9)), 'metal', .72)
    icicles(L, -PAD, 510, 15, 7, 3, 12); icicles(L, 262, 500, 52, 8, 4, 12); return L
@lru_cache(1)
def room(): return flat(_room())
def innerdoor(L, gap):   # the white door from inside, in the left wall, a little from the side; its near edge moves out by gap px
    L.put(L.poly([(-PAD, -PAD), (112, -PAD), (112, 226), (20, 300), (-PAD, 300)]), 'white', .36 + .05 * blobs(L.m.shape, 63, 9)); k = L.poly([(16, 4), (108, 34), (108, 229), (16, 276)]); L.put(k, 'metal', .60); L.rim(k, 1, -1, .2, -.2); k = L.poly([(26, 18), (101, 43), (101, 226), (26, 264)]); L.put(k, 'void', .16); x = 27 + gap
    k = L.poly([(x, 20 + gap * .3), (100, 45), (100, 224), (x, 262 - gap * .5)]); L.put(k, 'white', np.clip(.72 + .05 * blobs(L.m.shape, 64, 16, 3) + (L.xx - 60) * .001, 0, 1)); L.rim(k, 1, 0, .0, -.2); L.add(k & ~sh(k, 2, 0), .16); q = L.poly([(x + 9, 40), (92, 60), (92, 208), (x + 9, 236)]); L.add(q & ~sh(q, 1, 1), -.2)
    k = L.poly([(x + 8, 128), (x + 20, 130), (x + 20, 160), (x + 8, 160)]); L.put(k, 'metal', .56); L.rim(k, -1, -1, .2, -.2); k = L.line([(x + 14, 142), (x + 52, 146)], 7) | L.ell(x + 53, 146, 4, 4); L.put(k, 'metal', .78); L.rim(k, 0, -1, .18, -.3); return x + 50, 146
def cage(L, x, y, s, a):   # lamp behind thick glass and wire
    k = L.rect(x - 11 * s, y - 16 * s, 22 * s, 9 * s); L.put(k, 'metal', .5); L.rim(k, -1, -1, .2, -.2); k = L.ell(x, y, 9 * s, 12 * s) & (L.yy > y - 8 * s); L.put(k, 'white' if a > .1 else 'pale', .96 if a > .1 else np.clip(.34 + .2 * (np.hypot(L.xx - x + 3 * s, L.yy - y + 3 * s) < 3 * s), 0, 1), .96 * (a > .1)); w = max(1, round(1.1 * s))
    for u in (-.95, -.4, .4, .95): L.put(L.line([(x + u * 11 * s, y - 8 * s), (x + u * 12 * s, y + 4 * s), (x + u * 5 * s, y + 14 * s)], w), 'metal', .44)
    for v in (-4, 3, 10): L.put(L.line([(x - (12 - max(0, v - 3) * .5) * s, y + v * s), (x + (12 - max(0, v - 3) * .5) * s, y + v * s)], w), 'metal', .5)
def fingers(L0, x, y, s, n=4, out=1., curl=0., li=1., seed=0., x0=-99):   # four long fingers round an edge at x, coming in from the left (out of the dark right of x0); out 0..1
    L = Layer(); p = Pen(L, x, y, s, 1, (.4, -.9), li)
    for i in range(4):
        g = np.clip(out * 4 - i * .9, 0, 1) if n == 4 else out
        if g <= 0: continue
        l = (30, 36, 34, 26)[i]; b = np.array((-46 + 46 * g, 26 - 15 * i)); a = 6 - 5 * i + 3 * np.sin(seed * 2 + i); q = [b - (60, 3), b]
        for f, d in ((.52, 0), (.40, -30 - 30 * curl), (.34, -34 - 40 * curl)): a += d; q.append(q[-1] + A(a) * l * f * (.35 + .65 * g))
        p.paint(p.limb(q, (4.6, 4.4, 4.0, 3.1, 1.)), 'pale', .60 - .03 * i, 3); p.L.put(p.limb([q[-1] - (q[-1] - q[-2]) * .42, q[-1]], (2., .7)), 'coat', .25)
        for c in q[2:4]: k = p.mask((), [(c + (0, 1.6), 2.)]); p.L.add(k & (p.L.m == MATS['pale']), .12)
    outline(L); k = (L.m > 0) & (L.xx >= x0); L0.m[k], L0.s[k], L0.e[k] = L.m[k], L.s[k], L.e[k]; return L0
LX_, LY_ = 178, 30
def scene(t, a, gap, pose=None, x=150, y=250, face_='scared', stage=2, reach=None, arms=(60, 58), extra=None, night=.36, shx=378, bite=1., legs=9, fin=1., z=1.):
    """the whole room; a = lamp; gap = how far the door is open; reach = how far the fingers' shadow has come (0..1) towards the knee of his"""
    M = np.zeros((H, W), bool)
    if a > .05:
        w = 1.2 * np.sin(t * 5); M = lampshadow(front(stage, arms[0], arms[1], legs, 0, 1., bite), shx + w, 246, 1.42)
        if reach is not None: kn = np.array((shx - 16., 208.)); h = kn - (132 - 98 * reach, -2 + 4 * np.sin(t * 3)); G = Layer(); q = Pen(G, h[0], h[1], 1.15, 1); q.paint(q.limb([(-130, 34), (-60, 16), (0, 0)], (9, 7, 5)), 'pale', .5, 4, ink=False); q.hand((0, 0), 2, .10 + .30 * max(0, reach - .8) * 4, .8, 52); M |= seen(G) & (XX > 104)
    img, l = lit(room(), [(LX_ + 40, LY_ + 40, 420, 330, 1.12 * a)], night, M); D_ = Layer(); hx, hy = innerdoor(D_, gap)
    if gap > 1 and fin > 0: fingers(D_, 24 + gap * .8, 112, .52, 4, fin, .4, 1.1, t, 27)
    img = lay(img, D_, night * 1.7 + .55 * a); C_ = Layer(); C_.put(C_.rect(LX_ - 1, -PAD, 3, PAD + 16), 'metal', .5); cage(C_, LX_, LY_, .9, a); img = lay(img, C_, .7)
    if extra: img = extra(img, l)
    F = None
    if pose is not None: F = put_wren(Layer(), x, y, B.key(-1, pose), face_, z); img = lay(V.contact(img, x, y + 1, 26, 5), F, np.clip(.78 + .16 * a, 0, .98))
    img = tint(img, ICE)
    if a > .05: img = V.lamp(img, LX_, LY_ + 2, 60, .6 * a, 5, t, cone=0, h=9); img = V.air(img, V.beam(LX_, LY_ + 6, .10 * a, t, .8, 260, None, 262))
    return img, hx, hy
def pull_(x, hx, hy, gap, y=250, sit=0., tr=0.):   # both feet braced, his right hand on the lever: the arm always ends on it
    p = B.P(-15 + tr, 13 + 3 * sit, -17 - 5 * sit, 3, 2, (6, 0, -8), (17, 0, -14), (-6, 14), (20, 8), 2); p = dead(p, -1, 2, True); J = B.joints(-1, *p); g = np.array((hx - x + 118 + 5, hy - y + 363 + 1)) - J['fs']; p[B.I['fhx']], p[B.I['fhy']] = -g[0], g[1]; return p
def holding(t, k, gap, a, face_='scared'):   # in the dark, heels in, holding on
    with cold():
        V.begin(); tr = .8 * np.sin(t * 31) * k; x = 132 + 4 * (1 - k); hx, hy = 27 + gap + 50, 146; img, _, _ = scene(t, a, gap, B.mix(B.P(-2, 3, -4, 1, 0, (-6, 0, 0), (9, 0, 0), (-5, 20), (22, 4), 1), pull_(x, hx, hy, gap, tr=tr), k), x, 250, face_, night=.40, fin=0.); return V.grade(motes(img, t, .5, col=(190, 215, 235)))
@cached
def _lampbg():
    L = Layer(); b, f = blobs(L.m.shape, 65, 50, 3), blobs(L.m.shape, 66, 7); L.put(L.yy < 400, 'white', np.clip(.44 + .10 * b + .05 * f - .12 * (L.xx.astype(int) % 110 == 40), 0, 1)); L.put(L.rect(-PAD, -PAD, 540, PAD + 24), 'metal', .46); L.add(L.rect(-PAD, 22, 540, 2), -.2); icicles(L, -PAD, 510, 24, 12, 10, 44); [block(L, -40 + i * 152, 196 + 8 * (i % 2), 148, 120, 70 + i) for i in range(4)]; return L
@lru_cache(1)
def lampbg(): return flat(_lampbg())
def lampshot(t, a, off):   # the lamp alone, high over the ice; off = seconds since it went out
    with cold():
        V.begin(); img, l = lit(lampbg(), [(240, 104, 330, 260, 1.15 * a)], .36); L = Layer(); L.put(L.rect(236, -PAD, 8, PAD + 70), 'metal', .5); cage(L, 240, 108, 3.6, a); img = tint(lay(img, L, 1.15 if a < .1 else .9, .3), ICE)
        if a > .05: img = V.lamp(img, 240, 112, 60, .65 * a, 18, t, cone=0, h=44); img = V.air(img, .20 * a * np.exp(-np.hypot((XX - 240) / 130, (YY - 112) / 110) ** 1.5))
        elif off < 3: img = V.air(img, .8 * np.exp(-off * 2.2) * np.exp(-(((XX - 240) / 9) ** 2 + ((YY - 112) / 6) ** 2)), np.array((1., .45, .2), np.float32))
        return V.grade(motes(img, t, .3 + .5 * a, 40, col=(200, 222, 240)))
HITS = {}
@lru_cache(2)
def braced(far):   # one leg of his, leaning back from the door: the heel dug in, the toes against the frame. Heel at (258, 231)
    L = flip(wren.run_feet_low(1, far)); L = mv(L, -1, 0); o = Layer(); [setattr(o, n, getattr(L, n).copy()) for n in 'mse']; T_ = o.copy(); y0 = int(np.flatnonzero((o.m > 0).any(1))[0]); T_.m[y0 + 62:] = 0; return affine(merge(*(mv(T_, 0, 31 - 59 * i) for i in (4, 3, 2, 1)), mv(o, 0, 31)), -15, 1, 1, 262, 231)
HITS['c8_hold'] = [('shoe', .05), ('shoe', .13), ('squeak', .22), ('cloth', .40), ('metal', .47), ('metal', .60), ('metal', .74)]
@cached
def _sill():   # the foot of the door from inside, close
    L = Layer(); b, f = blobs(L.m.shape, 67, 30, 3), blobs(L.m.shape, 68, 6); L.put(L.yy < 226, 'white', np.clip(.64 + .06 * b, 0, 1)); L.add(L.rect(-PAD, 60, 600, 2), -.14); L.put(L.yy >= 226, 'white', np.clip(.52 + .07 * f + .06 * b, 0, 1)); k = L.rect(86, -PAD, 30, 300); L.put(k, 'metal', np.clip(.62 - np.abs(L.xx - 98) * .012 + .05 * f, 0, 1)); L.rim(k, -1, 0, .2, -.25); [L.put(L.ell(101, y, 3, 3), 'metal', .4) for y in (30, 110, 190)]; L.add(L.rect(-PAD, 222, 600, 4), -.2)
    for i in range(26): x = 116 + i * 15; k = L.ell(x, 228, 12, 5 + i % 3 * 2); L.put(k, 'white', .66); L.add(k & ~sh(k, 0, 2), .14)
    icicles(L, -PAD, 86, 60, 9, 4, 14); return L
@lru_cache(2)
def sill(): return flat(_sill())
def c8_hold(t, T, c):   # his shoes against the frame; his hand round the handle; quiet
    u = t / T
    if u < .38:
        with cold():
            V.begin(); s1 = go(u, .015, .055); s2 = go(u, .10, .14); sl = 9 * go(u, .20, .25) * (1 - .6 * go(u, .26, .32)); tr = round(.8 * np.sin(t * 40) * (u > .16)); img, l = lit(sill(), [(420, -30, 520, 330, .30)], .42)
            for f, s_, x0 in ((1, s1, 0), (0, s2, 50)): X = 158 + x0 + 70 * (1 - s_) + sl * (1 if f == 0 else .3) + tr; Y = 231 - 30 * np.sin(np.pi * s_); img = darken(img, np.abs((XX - X - 6) / 42) + np.abs((YY - 234) / 5) < 1, .45 * s_, 2.); img = lay(img, mv(braced(f), X - 240, Y - 231), .80)
            return V.grade(motes(tint(img, ICE), t, .5, col=(190, 215, 235)))
    if u < .72:
        with cold():
            V.begin(); q = (u - .38) / .34; g = go(q, .02, .16); tr = .9 * np.sin(t * 38) * (.4 + .6 * q); dn = 5 * go(q, .60, .64) - 4 * go(q, .74, .84); img, l = lit(sill(), [(420, -30, 520, 330, .34)], .42, None, 0); L = Layer(); k = L.rect(130, 66, 46, 120); L.put(k, 'metal', .56 + .04 * blobs(L.m.shape, 3, 8)); L.rim(k, -1, -1, .2, -.25); [L.put(L.ell(153, y, 4, 4), 'metal', .4) for y in (78, 174)]
            k = L.line([(153, 122 + dn), (322, 128 + dn * 2)], 19) | L.ell(322, 128 + dn * 2, 10, 10) | L.ell(153, 122 + dn, 15, 15); L.put(k, 'metal', np.clip(.74 - (L.yy - 118) * .012, .3, .95)); L.rim(k, 0, -1, .2, -.3); L.put(k & (blobs(L.m.shape, 5, 6) > .55), 'white', .8); img = lay(img, L, .74, .5); h = hand(158, .98, ('pinch', 'fist', round(g * 4) / 4), ((36, 14), (92, 46), (250, 150))); img = lay(img, mv(h, 330 + 130 * (1 - g) - 240 + tr, 150 + dn * 1.6 + 50 * (1 - g) - 135 + tr * .6), .84)
            return V.grade(motes(tint(img, ICE), t, .5, col=(190, 215, 235)))
    return holding(t, 1., 1.2 * np.sin(np.pi * np.clip((u - .82) / .05, 0, 1)), 0.)
ON = ((.300, .365), (.455, .530), (.625, .690), (.790, .880))   # the lamp in c8_flash, shares of T
HITS['c8_flash'] = [('finger', .05), ('finger', .09), ('finger', .13), ('finger', .17), ('metal', .235), ('lamp', .25), ('lamp off', .285)] + [h for a, b in ON for h in (('metal', a - .012), ('lamp', a), ('lamp off', b))]
def flick(d): return float(np.clip(d * 9, 0, 1))   # on in a tenth of a second, no flicker: never more than three flashes in a second
def c8_flash(t, T, c):   # four fingers come through the gap, without any hurry. In every flash they are nearer
    u = t / T
    if u < .295:
        with cold():
            V.begin(); o = go(u, .02, .20); g = 13 + 16 * go(u, .225, .25); a = flick((u - .25) * T) if u < .285 else 0.; img, l = lit(sill(), [(400, 20, 460, 330, 1.05 * a)], .42); L = Layer(); x = 176; k = L.rect(x - g, -PAD, g + 4, 330); L.put(k, 'void', .1); L.put(L.rect(-PAD, -PAD, x - g + PAD, 330), 'metal', np.clip(.56 + .05 * blobs(L.m.shape, 69, 12) + .0008 * L.xx, 0, 1)); L.add(L.rect(x - g - 3, -PAD, 3, 330), .2); k = L.xx > x + 3; L.put(k, 'white', np.clip(.70 + .06 * blobs(L.m.shape, 70, 26, 3) - .0006 * (L.xx - x), 0, 1)); L.add(L.rect(x + 3, -PAD, 3, 330), .16); L.add(L.rect(x + 40, -PAD, 2, 330), -.12); L.add(k & (blobs(L.m.shape, 71, 8) > .62), .12)
            G = Layer(); fingers(G, x + 6, 118, 1.75, 4, o, .15 + .25 * np.sin(max(0, u - .19) * 22) ** 2, 1., t * .8, x - g); e = seen(G); img = lay(img, L, .74 + .22 * a); img = darken(img, sh(e, 6, 8) & (XX > x + 3), .5, 3.); img = lay(img, G, .78 + .2 * a)
            if a: img = V.air(img, .10 * a * np.clip((XX - x) / 200, 0, 1))
            return V.grade(motes(tint(img, ICE), t, .5, 34, col=(190, 215, 235)))
    i = sum(u >= a for a, _ in ON); on = i > 0 and u < ON[i - 1][1]; a = flick((u - ON[i - 1][0]) * T) if on else 0.; r = (0, .28, .56, .80, .96)[i] + (.05 * (u - ON[i - 1][0]) / .07 if on else 0); gap = (3, 9, 11, 14, 17)[i] if on else 3 + i * 1.6; pull = 0 if on else go(u, ON[i - 1][1] if i else 0, (ON[i - 1][1] if i else 0) + .03); x = 134 - 3 * (gap > 8); tr = 1. * np.sin(t * 33)
    with cold():
        V.begin(); hx, hy = 27 + gap + 50, 146; img, _, _ = scene(t, a, gap, pull_(x, hx, hy, gap, sit=pull, tr=tr - (3 if on else 0)), x, 250, 'scared', 2, r, (58 + 6 * np.sin(t * 2) // 1, 58), night=.36)
        return V.grade(motes(img, t, .4 + .4 * a, 30, col=(190, 215, 235)))
HITS['c8_leg'] = [('lamp', 0.), ('pluck', .20), ('lamp off', .37), ('fall', .56), ('metal', .60)]
@cached
def _icewall(): L = Layer(); [block(L, -60 + j * 170 - 70 * (i % 2), -30 + i * 118, 167, 115, 80 + i * 4 + j, .66) for i in range(3) for j in range(4)]; return L
@lru_cache(1)
def icewall(): return flat(_icewall())
def c8_leg(t, T, c):   # on: the fingers close round its knee, and it is gone. Off. His own leg gives way
    u = t / T
    with cold():
        V.begin()
        if u < .37:
            a = 1 - .10 * (np.sin(t * 41) > .8); b = go(u, .20, .27); w = 1.5 * np.sin(t * 3); M = lampshadow(front(3, 55, 60, 11, 0, 1., round(b * 6) / 6), 300 + w, 268, 3.1); g = go(u, 0, .13); cl = go(u, .11, .18); G = Layer(); q = Pen(G, 84 + 78 * g - 120 * go(u, .24, .36), 196 - 8 * b - 24 * go(u, .24, .36), 2.0, 1); q.paint(q.limb([(-90, 26), (-40, 10), (0, 0)], (9, 7, 5)), 'pale', .5, 4, ink=False); q.hand((0, 0), 4, .06 + .52 * cl, .85, 52)
            if b > .02: sc = q; q.L.put(q.mask([[(58 + 4 * np.sin(i * 2.2), 0 + 0) if False else (52 + 17 * np.cos(i * .7) * (1 + .3 * (i % 2)), -8 + 24 * np.sin(i * .7) * (1 + .22 * (i % 2))) for i in range(9)]]), 'pale', .5)   # the torn piece in his fingers
            img, l = lit(icewall(), [(120, -10, 520, 380, 1.12 * a)], .34, M | seen(G)); return V.grade(motes(tint(img, ICE), t, .8, 30, col=(200, 225, 240)))
        f = np.clip((u - .47) / .13, 0, 1) ** 2; r = go(u, .60, .70); x, y = 134 + 16 * f, 250; hx, hy = 27 + 6 + 50, 146; p0 = pull_(x, hx, hy, 6, tr=np.sin(t * 33) * (1 - f)); p0[B.I['ffl']] += 0; p1 = dead(B.P(-12, 31, 8 + 6 * np.sin(np.pi * r), 2, 6 - 3 * r, (3, 0, 0), (21, 1, -40), (-6, 14), (20, 14), 3, open=1), -1, 2, True); p = B.mix(p0, p1, f); knee_ = go(u, .40, .47); p[B.I['hy']] += 5 * knee_ * (1 - f); img, _, _ = scene(t, 0., 4 + 3 * f, p, x, y, 'scared', night=.42); img = dust(img, t, x, 250, (u - .60) * T, 44, 16, 5, (170, 190, 205), .4); return V.grade(motes(img, t, .5, 30, col=(190, 215, 235)))
@lru_cache(8)
def crawler(k, li=0):   # on his stomach, pulling himself to the RIGHT with his right arm; the left one is tied, the right leg drags. From the pieces of wren._phone_crawl
    w = wren; L = w.Layer(); x = 118; S7 = w.S; b = (0, 5, 11, 15, 9, 4)[k % 6]; T = 344 - (k % 6 in (2, 3)); a = 6
    kn = w._limb(L, [(x - 12, 351), (x - 30 + b * .8, 350 - b * .5), (x - 54 + b * .8, 356)], 13, 9, 'jean', 3); w._patch(L, kn, x - 30 + b * .8, 349 - b * .5, 1); w.part(L, L.poly([(x - 62 + b * .8, 351), (x - 56 + b * .8, 351), (x - 56 + b * .8, 361), (x - 64 + b * .8, 363)]), 'white', 4)
    k_ = w.part(L, L.poly([(x - 76, 352), (x - 70, 351), (x - 69, 361), (x - 76, 363), (x - 78, 358)]), 'white', 5); L.put(k_ & (L.xx == x - 74), 'red', S7(4)); w._limb(L, [(x - 12, 354), (x - 38, 357), (x - 66, 357)], 14, 9, 'jean', 4); w.part(L, L.rect(x - 70, 352, 4, 10), 'jean', 6)
    k_ = w.part(L, L.poly([(x + 20, 341), (x + 27, 349), (x + 24, 362), (x - 4, 363), (x - 19, 362), (x - 20, 349), (x - 8, 342), (x + 8, 338)]), 'red', 4); w.tone(L, k_ & ~w.sh(k_, 0, 4), 5); w.tone(L, k_ & (L.yy > 356), 3); [w.step(L, k_ & L.line([(x + q, 344), (x + q - 3, 352), (x + q + 1, 360)], 1), -2) for q in (-8, 4)]
    w._collar(L, x + 28, T, 'scared'); q = w._limb(L, [(x + 14, 349), (x + 26 + b, 356 - 4 * (k % 6 in (1, 2))), (x + 42 + b, 358 - 6 * (k % 6 in (1, 2)))], 10, 8, 'red', 5); w._flat(L, x + 46 + b, 363 - 6 * (k % 6 in (1, 2))); w.cuff(L, x + 43 + b, 357 - 6 * (k % 6 in (1, 2)), 4, 4, 5); return lift(w.ink(L), 122, -163)   # his middle on the ground at (240, 200)
def shelf(L, x, y):   # steel shelf with crates and ice, its foot at (x, y), 172 high
    for u in (-34, 30): k = L.rect(x + u, y - 172, 5, 172); L.put(k, 'metal', .6); L.rim(k, -1, 0, .2, -.2)
    for i, v in enumerate((168, 122, 74, 26)):
        k = L.rect(x - 38, y - v, 78, 5); L.put(k, 'metal', .66); L.rim(k, 0, -1, .2, -.25)
        if i: block(L, x - 30 + 4 * i, y - v - 34, 34, 34, 90 + i) if i % 2 else None; q = L.rect(x + (8 if i % 2 else -30), y - v - 24, 26, 24); L.put(q, 'wood', .54); L.rim(q, -1, -1, .2, -.24); L.put(q & (np.abs(L.yy - y + v + 12) < 1.5), 'wood', .3)
        if i == 2: block(L, x + 2, y - v - 30, 30, 30, 95)
HITS['c8_shelf'] = [('hand', .06), ('metal', .15), ('shelf', .27), ('crash', .385), ('ice', .40), ('crates', .43), ('ice', .49), ('drag', .58), ('drag', .66), ('drag', .74), ('drag', .82), ('hatch', .88)]
@cached
def _backroom():
    L = _room().copy(); k = L.rect(372, 128, 92, 100); L.put(k, 'metal', .46); L.rim(k, -1, -1, .2, -.25); h_ = L.rect(382, 138, 72, 90); v_ = np.clip(.40 + (L.yy - 138) / 200 + .05 * blobs(L.m.shape, 5, 12), 0, 1); L.put(h_, 'sky', v_, v_); r = np.random.default_rng(4); [L.put(L.rect(int(r.integers(384, 452)), int(r.integers(140, 186)), 1, 1), 'white', .7, .7) for _ in range(12)]; return L
@lru_cache(1)
def backroom(): return flat(_backroom())
def c8_shelf(t, T, c):   # the shelf comes down across the door, with him hanging on it; then the hatch
    u = t / T
    with cold():
        V.begin(); fall = np.clip((u - .20) / .185, 0, 1); g = fall ** 2.2; bounce = 4 * np.exp(-max(0, u - .385) * 26) * abs(np.sin((u - .385) * 60)) if u > .385 else 0; ang = 78 * g - bounce; jl = 5 * np.exp(-max(0, u - .385) * 34) * np.sin(u * 240) if u > .385 else 0; img, l = lit(backroom(), [(418, 200, 170, 120, .50)], .40); D_ = Layer(); gap = 6 + 9 * go(u, .10, .34) * (u < .385); innerdoor(D_, gap); fingers(D_, 24 + gap * .8, 112, .52, 4, 1. if u < .37 else 1 - go(u, .385, .41), .4, 1.1, t, 27); img = lay(img, D_, .72)
        L = Layer(); shelf(L, 168, 252); L = affine(L, ang, 1, 1, 132, 252) if ang > .3 else L; L = mv(L, -3 * np.sin(np.pi * go(u, .13, .20)), jl)
        if u < .45:   # up on his good leg, his right hand on the shelf, and his whole weight
            q = go(u, .14, .22); k = go(u, .27, .37); x = 232 - 8 * q - 6 * k; p = B.mix(B.P(-6, 19, 10, 2, 3, (-6, 0, 0), (13, 1, -20), (-6, 14), (19, -2), 2), B.P(17, 9, 10, 2, 2, (-15, 0, 14), (9, 0, 0), (-6, 14), (22, -2), 2), q); p = B.mix(p, B.P(-4, 31, 26, 2, 6, (-8, 0, 0), (19, 1, -40), (-6, 14), (20, 14), 4), k); F = put_wren(Layer(), x, 252, B.key(-1, dead(p, -1, 2, True)), 'scared', 1.); img = lay(img, L, .74, .4 if fall < .1 else 0); img = lay(V.contact(img, x, 253, 24, 5), F, .76)
        else:
            img = lay(img, L, .74); q = (u - .47) / .53; d = np.clip(q, 0, 1) * 5.2; n = int(d); k = min(5, int((d - n) * 6)); x = 232 + 34 * n + (0, 2, 6, 12, 22, 30)[k] - 4; img = lay(V.contact(img, x + 8, 253, 60, 4), mv(crawler(k), x - 240, 252 - 200), np.clip(.74 + .22 * np.clip((x - 260) / 120, 0, 1), 0, 1))
        r = np.random.default_rng(2)   # blocks and crates burst over the floor
        for i in range(12):
            e = (u - .385 - .008 * (i % 3)) * T
            if e > 0: X = 60 + 11 * i; vx, vy = r.uniform(-60, 62), r.uniform(60, 150); e1 = min(e, .75); X += vx * e1 + (12 * (1 - np.exp(-(e - .75) * 3)) if e > .75 else 0); Y = min(256 - (i % 4) * 5, 226 - vy * e1 + 330 * e1 * e1); G = Layer(); z = r.uniform(9, 19); a = r.uniform(-4, 4) * e1; G.put(G.poly([(X + z * .7 * np.cos(a + j), Y - z * .5 + z * .7 * np.sin(a + j)) for j in (.7, 2.4, 3.8, 5.5)]), 'white' if i % 3 else 'wood', .70 if i % 3 else .5); G.rim(seen(G) if False else G.m > 0, -1, -1, .2, -.25); img = lay(img, G, .74)
            else: r.uniform(0, 1, 4)
        img = dust(img, t, 90, 250, (u - .385) * T * .7, 100, 40, 6, (178, 198, 212), .7); img = tint(img, ICE); return V.grade(motes(img, t, .6, 30 if u < .385 else 60, col=(195, 218, 236), fall=9.))
