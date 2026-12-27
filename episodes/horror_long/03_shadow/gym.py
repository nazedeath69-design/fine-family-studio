# Scene 9: the school. One lamp, one shadow, and a net. python3 film.py strip c9_wait x.png
from kitchen import *
HITS = {}
NIGHT = np.array((.35, .62, 1.), np.float32)
@cached
def _hall():   # corridor with lockers, windows above them on the other side throw moonlight; 1400 wide
    L = Layer(1400, 270); n1, n2 = blobs(L.m.shape, 51, 40, 3), blobs(L.m.shape, 52, 6, 2); L.put(L.m == 0, 'white', np.clip(.46 + .05 * n1 + .03 * n2, 0, 1)); L.add(L.yy < 20, -.12); r = np.random.default_rng(3)
    for i, x in enumerate(range(-20, 1400, 37)):   # lockers: slits, handles, numbers scratched off, dents, one hanging open
        if i % 13 in (6, 7): continue
        y0, h = 48, 158; k = L.rect(x, y0, 37, h); m = ('jean', 'sky', 'jean', 'fog2')[i // 4 % 4]; L.put(k, m, np.clip(.52 + .03 * n1 + .04 * n2, 0, 1)); L.rim(k, -1, -1, .16, -.26); q = L.rect(x + 4, y0 + 4, 29, h - 8); L.rim(q, 1, 1, .08, -.14)
        for v in (12, 17, 22, 27, 128, 133, 138): L.add(L.rect(x + 9, y0 + v, 19, 2), -.24); L.add(L.rect(x + 9, y0 + v + 2, 19, 1), .1)
        L.put(L.rect(x + 27, y0 + 72, 4, 15), 'metal', .66); L.add(L.rect(x + 27, y0 + 86, 4, 1), -.3); L.put(L.rect(x + 13, y0 + 38, 11, 6), 'white', .6)
        if r.random() < .35: d = L.ell(x + r.uniform(10, 26), y0 + r.uniform(50, 120), 7, 9); L.add(d & k, -.09); L.add(d & k & ~sh(d, -1, -1), .16)
        if r.random() < .25: q = L.rect(x + 10, y0 + 52, 13, 11); L.put(q, ('paper', 'white', 'glow')[i % 3], .6)                                      # a sticker or a drawing
        if i % 11 == 4: d = L.poly([(x + 1, y0 + 2), (x - 13, y0 + 9), (x - 13, y0 + h + 8), (x + 1, y0 + h - 2)]); L.put(L.rect(x + 2, y0 + 3, 33, h - 6), 'void', .4); part(L, d, m, 5); [step(L, d & L.rect(x - 10, y0 + v, 9, 2), -2) for v in (18, 24, 30)]; part(L, L.poly([(x + 9, y0 + 34), (x + 24, y0 + 33), (x + 27, y0 + 84), (x + 7, y0 + 85)]), 'plum', 3)
    for x in range(-20 + 37 * 6, 1400, 37 * 13):   # classroom doors between them
        q = L.rect(x + 2, 30, 70, 178); L.put(q, 'wood2', .5); L.rim(q, -1, -1, .16, -.22); [plank(L, x + 7 + 30 * j, 36, 30, 172, 'wood', .46, 90 + j, vert=True) for j in (0, 1)]; k = L.rect(x + 18, 52, 38, 44); L.put(k, 'void', .4); L.rim(k, 1, 1, .2, -.1); L.add(k & ((L.xx - L.yy).astype(int) % 17 < 3), .12); L.put(L.ell(x + 62, 126, 3, 3), 'metal', .8)
    L.put(L.rect(-PAD, 40, 1500, 5), 'white', .60); L.add(L.rect(-PAD, 45, 1500, 3), -.2); k = L.yy >= 206; z = np.maximum(.1, (L.yy - 160) / 46); u = np.floor((L.xx - 700) / z / 30 + 90); v = np.floor(1 / z * 9); L.put(k, 'white', np.where((u + v) % 2 == 0, .50, .34) + .03 * n2); L.add(k & (L.yy < 211), -.16); L.put(L.rect(-PAD, 200, 1500, 6), 'coat', .5); return L
hall = lru_cache(1)(_hall)
def broom(L, x0, y0, x1, y1, z=1.3):   # held like a crutch: bristles up under his arm at (x0, y0), handle on the floor at (x1, y1)
    a, b = np.array((x0, y0), float), np.array((x1, y1), float); e = (b - a) / np.hypot(*(b - a)); n = np.array((-e[1], e[0])); k = part(L, L.poly([a - n * 1.6 * z, b - n * 1.4 * z, b + n * 1.4 * z, a + n * 1.6 * z]), 'wood', 5); tone(L, k & ~sh(k, 1, 0), 6)
    q = part(L, L.poly([a - n * 11 * z, a + n * 11 * z, a + n * 13 * z - e * 11 * z, a - n * 13 * z - e * 11 * z]), 'paper', 4); step(L, q & (L.xx.astype(int) % 3 == 0), -1); part(L, L.poly([a - n * 11 * z, a + n * 11 * z, a + n * 11 * z + e * 4 * z, a - n * 11 * z + e * 4 * z]), 'red', 3)
def limper(L, x, y, k, z=1.35, face='alone', stand=False):   # Wren on one leg and a broom, going right; the broom's foot is planted while he hops past it
    p = limp(k) if not stand else dead(B.P(0, 3 + .8 * stand, 9, 1, 1, (-12, 0, 4), (6, 0, 0), (13, 15), (8, 14)), 1, 3, True); key = B.key(1, p); u = (k / 8) % 1; q = 13 - 30 * ((u + .55) % 1) + 16; J = B.joints(*key); hx, hy = x + (J['nw'][0] - 118 + 2) * z, y - (363 - J['nw'][1] - 2) * z; fx = x + (q if not stand else 17) * z; v = np.array((fx - hx, y - hy)); v /= np.hypot(*v); t_ = np.array((hx, hy)) - v * 24 * z
    broom(L, *t_, fx, y - (3 * z if .30 < (u + .55) % 1 < .32 else 0), z); put_wren(L, x, y, key, face, z); return key
def c9_hall(t, T, c):   # along the lockers, through the moonlight. No lamp is on
    V.begin(); z = 1.35; sp = 30 * z / 1.15; w_ = sp * t; cam = 120 + w_ * .92; sx = 190 + w_ * .08; k = (w_ / (30 * z) * 8) % 8; img = view(hall(), [], .52, cam)
    lit = np.zeros((H, W)); 
    for i in range(-1, 6):   # patches of moon through tall windows: panes on the lockers and the floor
        x = i * 235 + 60 - (cam % 235) - 40; y = np.clip(YY, 0, 206); s_ = (YY - 60) * -.32; X = XX - x - s_; k1 = (YY > 58) & (YY < 206) & (X > 0) & (X < 84) & (np.abs(X - 42) > 2.5) & (np.abs(YY - 120) > 2.5); X2 = XX - x + 47 - (YY - 206) * 1.1; k2 = (YY >= 206) & (X2 > -4) & (X2 < 92) & (np.abs(X2 - 44) > 3); lit += V.soft(k1 | k2, 1.6)
    img = np.clip(img * (1 + .95 * lit[..., None] * np.array((1.05, 1., .86))), 0, 255).astype(np.uint8); F = Layer(); limper(F, sx, 252, k, z, 'alone'); img = V.contact(img, sx, 251, 34, 6, .5); f = np.interp(sx, np.arange(W), lit[170]); li = V.soft(lit > .5, 8); q = seen(F); img = np.where(q[..., None], (compose([(F, 0, 0, np.clip(.80 + .20 * li, 0, 1.))]) * np.array((.82, .95, 1.08))).clip(0, 255).astype(np.uint8), img)
    beam_ = sum(np.clip(1 - np.abs(XX - (i * 235 + 100 - (cam % 235)) + (YY - 60) * .32) / 60, 0, 1) for i in range(-1, 6)); img = V.air(img, .035 * beam_ * (YY < 215), NIGHT); return V.grade(img)
HITS['c9_hall'] = [('wood', (lambda i: lambda T, c: (i + .45) * 1.15)(i)) for i in range(7)] + [('shoe', (lambda i: lambda T, c: (i + .95) * 1.15)(i)) for i in range(7)]
# ---------------------------------------------------------------- the gym
HZ = 118                                             # where the floor meets the far wall
def floorxy(gx, gd): z = 1 / gd; return 240 + (gx) * z, HZ + 118 * z   # floor point: gx to the side, gd = distance 1 (near) .. -> screen
@cached
def _gym():   # enormous: far wall with wall bars and high windows, planks towards us, court lines. 720 wide
    L = Layer(720, 270); cx = 360; n1, n2 = blobs(L.m.shape, 61, 44, 3), blobs(L.m.shape, 62, 6, 2); L.put(L.m == 0, 'white', np.clip(.44 + .06 * n1 + .03 * n2, 0, 1)); L.add(L.yy < 14, -.2)
    for y in (4, 12): L.put(L.rect(-PAD, y, 800, 4), 'metal', .36)
    for i in range(-1, 9):   # high windows, moon behind
        x = 20 + i * 86; q = L.rect(x - 3, 14, 60, 42); L.put(q, 'metal', .36); k = L.rect(x, 17, 54, 36); L.put(k, 'sky', .74 - .003 * L.yy, .74 - .003 * L.yy); [L.put(L.rect(x + 13 * j, 17, 2, 36), 'metal', .34) for j in (1, 2, 3)]; L.put(L.rect(x, 34, 54, 2), 'metal', .34)
    for i in range(-1, 8):   # wall bars
        x = 14 + i * 98
        if i == 3: continue
        for a in (0, 27, 54): L.put(L.rect(x + a, 62, 3, 56), 'wood', .5); L.add(L.rect(x + a + 2, 62, 1, 56), -.2)
        for y in range(65, 116, 6): L.put(L.rect(x, y, 57, 2), 'wood', .62); L.add(L.rect(x, y + 2, 57, 1), -.2)
    q = L.rect(326, 60, 68, 58); L.put(q, 'wood2', .5); L.rim(q, -1, -1, .14, -.2); [L.put(L.rect(330 + 31 * j, 64, 29, 54), 'wood', .44) for j in (0, 1)]; [L.put(L.rect(338 + 31 * j, 70, 13, 14), 'glow', .3) for j in (0, 1)]
    k = L.yy >= HZ; z = np.maximum(.02, (L.yy - HZ) / 118); gd = 1 / z; gx = (L.xx - cx) * gd; u = np.floor(gx / 22 + 300); h_ = np.modf(np.abs(np.sin(u * 12.99) * 4375.8))[0]; v = np.modf(gd * 1.1 + h_ * 3)[0]; fine = np.clip(1.6 - gd / 2.6, 0, 1); g = streaks(L.m.shape, 63, 4, 22, keep=.5); L.put(k, 'wood', np.clip(.52 + (.09 * (h_ - .5) + .04 * g) * fine, 0, 1)); f = gx / 22 + 300 - u; L.add(k & (f < .07 * gd) & (gd < 2.6), -.12); L.add(k & (v < .05) & (gd < 3), -.1)
    ln = lambda m, mat, s_: L.put(m & k, mat, s_); w_ = 4.; ln((np.abs(gx + 420) < w_) | (np.abs(gx - 420) < w_), 'white', .66); ln(np.abs(gd - 2.0) * 118 < 4 * 1.2, 'white', .62); ln(np.abs(np.hypot(gx, (gd - 2.0) * 210) - 150) < 4.5, 'red', .60); ln((np.abs(gx - 260) < w_) & (gd > 1), 'glow', .34); ln((np.abs(gx + 260) < w_) & (gd > 1), 'glow', .34); L.add(k & (L.yy < HZ + 4), -.2); return L
gym_ = lru_cache(1)(_gym)
LX_, LY_ = 178, 170                                  # the lamp on the floor in the wide pictures: bulb
def ball(L, x, y, r, a, k=0):   # a ball standing on (x, y), rolled by a radians: seams turn
    m, n = [('wood', 5), ('white', 5), ('red', 4), ('jean', 5), ('leaf', 5)][k % 5]; c = (x, y - r); q = part(L, L.ell(*c, r, r), m, n); u, v = (L.xx - c[0]) / r, (L.yy - c[1]) / r; tone(L, q & (u * .5 + v * .7 > .42), n - 1); tone(L, q & (np.hypot(u + .32, v + .42) < .34), n + 1)
    if r > 4: p, w = u * np.cos(a) + v * np.sin(a), -u * np.sin(a) + v * np.cos(a); s_ = 1.1 / r; step(L, q & ((np.abs(p) < s_) | (np.abs(w) < s_) | (np.abs(np.hypot(p - 1.25, w) - .85) < s_) | (np.abs(np.hypot(p + 1.25, w) - .85) < s_)), -2)
def moon(img, L_, cx=0):   # what the high windows give: pale panes far out on the floor
    k = np.zeros((H, W)); z = np.maximum(.02, (YY - HZ) / 118); gd = 1 / z; gx = (XX - 240 - (120 - cx)) * gd
    for i in (-2, -1, 0, 1, 2, 3): k += (np.abs(gx - i * 250 - 40 + gd * 60) < 60) & (gd > 1.9) & (gd < 3.1) & (np.abs(gx - i * 250 - 40 + gd * 60) > 4) & (np.abs(gd - 2.5) > .04)
    return V.air(img, L_ * V.soft(k * (YY > HZ), 1.5), NIGHT)
def gym(t, lamp_on=1., cx=120, lx=LX_, ly=LY_, shade_=None, amb=.30, m_=.05, r=1.):   # the hall by one low lamp; the rest of it only has the moon
    Ls = [(lx, ly + 26, 250 * r, 92 * r, 1.25 * lamp_on), (lx, ly - 20, 330 * r, 170 * r, .34 * lamp_on)] if lamp_on > .01 else []; img = view(gym_(), Ls, amb, cx, 0, shade_, .9); return moon(img, m_, cx)
def handlamp(L, x, y, s=1., on=1., cable=True):   # a work lamp on a foot: a bulb in a wire basket with a tin shade behind; (x, y) = bulb, foot 22 s lower
    p = lambda *q: [(x + a * s, y + b * s) for a, b in q]; part(L, L.poly(p((-12, 19), (12, 19), (15, 23), (-15, 23))), 'metal', 4); part(L, L.poly(p((-2, 8), (2, 8), (2, 20), (-2, 20))), 'metal', 4); b = part(L, L.ell(x, y, 6 * s, 7 * s), 'glow', 6); L.e[b] = .97 * on; k = part(L, L.poly(p((-9, -6), (-5, -13), (5, -13), (9, -6), (7, -5), (-7, -5))), 'red', 4); tone(L, k & ~sh(k, 0, 1), 6); [part(L, L.line(p((a, -6), (a * 1.25, 0), (a, 8)), 1), 'coat', 5) for a in (-7, 7)]
def cable(L, pts, w=1.4): k = L.line(wren.crv(pts, False), max(1, round(w))); L.put(k, 'coat', sn(3)); L.put(sh(k, 0, -1) & ~k, 'coat', sn(6))
def netbag(L, x, y, w, h, full=1., sway=0., balls=True, seed=3):   # a big net hanging from (x, y): neck, belly; full 1 = stuffed with balls
    g = np.random.default_rng(seed); W2 = w * (.34 + .16 * full); X = lambda v: x + sway * v * v * 22; prof = lambda v: W2 * (np.sin(np.pi * np.clip(v, 0, 1) ** 1.45) ** .8 + .10 * (1 - v))
    if balls:
        n = int(26 * full)
        for i in range(n): v = .93 - .62 * ((i + .5) / 26) ** .9; r = w * .105; hw = max(0, prof(v) - r * .8); ball(L, X(v) + g.uniform(-1, 1) * hw, y + h * v + r * .5, r, g.uniform(0, 6), i * 7 % 5)
    vs = np.linspace(0, 1, 22); E = [[(X(v) + sd * prof(v) * np.sin(f), y + h * v) for v in vs] for sd in (1,) for f in np.linspace(-1.5, 1.5, 9)]
    for q in E:
        L.put(L.line(q, 1), 'paper', .66)
    for v in np.linspace(.12, .97, 9): p_ = [(X(v) + prof(v) * np.sin(f), y + h * v + 5 * np.cos(f)) for f in np.linspace(-1.5, 1.5, 9)]; L.put(L.line(p_, 1), 'paper', .60)
    for q in (E[0], E[-1]): L.put(L.line(q, 2), 'paper', .74)
    part(L, L.rect(x - 4, y - 4, 8, 9), 'paper', 5)
def rope(L, pts, w=2.): k = L.line(wren.crv(pts, False) if len(pts) > 2 else pts, max(1, round(w))); L.put(grow(k) & ~k, 'void', sn(2)); L.put(k, 'paper', .66); step(L, k & ((L.xx + L.yy).astype(int) % 4 == 0), -1)
def night(img): return (img * np.array((.84, .96, 1.08))).clip(0, 255).astype(np.uint8)   # what only the moon reaches
def bounce(t, h, g=520., e=.55):   # height of a ball dropped from h, seconds after it lets go
    t0 = np.sqrt(2 * h / g)
    if t < t0: return h - g * t * t / 2
    t -= t0; v = e * np.sqrt(2 * g * h)
    while v > 14:
        if t < 2 * v / g: return v * t - g * t * t / 2
        t -= 2 * v / g; v *= e
    return 0.
NB = 22
def rel(i, T): return .20 * T + i * .115 + .1 * (i % 3)
def c9_net(t, T, c):   # the net already hangs there. He opens it from below and the balls roll away into the dark
    V.begin(); nx = 262; a = .20 * T; n_out = sum(t > rel(i, T) for i in range(NB)); full = 1 - n_out / NB; sw = .35 * np.sin(t * 2.1) * go(t, a - .3, a + .4) * (1 - .4 * t / T); img = night(gym(t, 0., amb=.62, m_=.15)); F = Layer(); G = Layer(); B1, B2 = [], []
    for i in range(NB):
        u = t - rel(i, T)
        if u < 0: continue
        r = np.random.default_rng(100 + i); an = i * 2.4 + r.uniform(-.4, .4); v = r.uniform(60, 150); s_ = v * (1 - np.exp(-u * .55)) / .55 * min(1, u / .5); gx = 22 / .5 + np.cos(an) * s_ * 1.5 + 0; gd = 2.0 + np.sin(an) * s_ * .0085
        if not .82 < gd < 5: continue
        x, y = floorxy(gx * 1., gd); h = bounce(u, 78) / gd * 2; (B1 if gd > 1.55 else B2).append((gd, x, y, h, 15 / gd, u * v / 16 * np.sign(np.cos(an)), i))
    q = np.zeros((H, W), bool)
    for gd, x, y, h, r, an, i in B1 + B2: q |= np.hypot((XX - x) / (r * (1 + h / 200)), (YY - y) / (r * .3)) < 1
    img = darken(img, q, .45, 1.5)
    for gd, x, y, h, r, an, i in sorted(B1, reverse=True): ball(F, x, y - h, r, an, i * 7)
    rope(F, [(nx, -20), (nx, 12)], 3); netbag(F, nx, 10, 118, 124, max(.12, full), sw, balls=True) if full > .02 else netbag(F, nx, 10, 118, 118, .05, sw, balls=False)
    p = min(1, max(0, (t - a + .5) / .5)); pl = p * (1 - .6 * go(t, a + .1, a + .6)); wx, wy = 170, 236; k = dead(B.P(-2 - 3 * pl, 2 + 3 * pl, -2 - 8 * pl, 1, -2, (-13, 0, 0), (8, 0, 0), (19 - 5 * pl, -14 + 10 * pl), (8, 14)), 1, 3, True); key = B.key(1, k); put_wren(G, wx, wy, key, 'up' if t < .6 * T else 'look', 1.05); hx, hy = B.tip(key, 'n'); yb = 10 + 122
    if t < a + .5: rope(F, [(wx + hx * 1.05, wy - hy * 1.05), (wx + 58, wy - 78 + 8 * (1 - pl)), (nx - 4, yb)], 2)
    broom(F, 140, 196, 128, 238, 1.05); li = .86; img = V.contact(img, wx, wy - 1, 30, 5, .45); H_ = lambda L, l: (compose([(L, 0, 0, l)]) * np.array((.86, .97, 1.08))).clip(0, 255).astype(np.uint8)
    for L in (F, G): q = seen(L); img = np.where(q[..., None], H_(L, li), img)
    for gd, x, y, h, r, an, i in sorted(B2, reverse=True): L = Layer(); ball(L, x, y - h, r, an, i * 7); q = seen(L); img = np.where(q[..., None], H_(L, li), img)
    return V.grade(img)
HITS['c9_net'] = [('rope', .19)] + [('ball', (lambda i: lambda T, c: rel(i, T) + .55)(i)) for i in range(0, NB, 2)] + [('balls', .55)]
CUFFR = [(-20, 24), (-16, 10), (-15, 0), (-17, -12), (-21, -24)]
RFIST = dict(FIST); RFIST['t'] = [(6, 13, 12), (28, 25, 11.4), (52, 22, 10), (66, 6, 8.4)]
@lru_cache(30)
def rhand(x, y, a, s, open_=0., ax=0, ay=0):   # his right hand, seen from its back: wrist (x, y), pointing to a; open_ 0 fist .. 1; the sleeve goes back past (ax, ay)
    L = Layer(); F = {n: [tuple((1 - open_) * np.array(u) + open_ * np.array(v)) for u, v in zip(RFIST[n], OPEN[n])] for n in 'timrp'}; c, z = np.cos(np.radians(a)), np.sin(np.radians(a)); p = (x - 34 * s * c, y + 34 * s * z)
    wren._hand(L, (x, y), a, s, -1, F, [(*p, 27 * s), ((p[0] + ax) / 2, (p[1] + ay) / 2, 31 * s), (ax, ay, 38 * s)], CUFFR, 83, 'imrpt', 't' if open_ < .5 else ''); return L
def cord(L, pts, w=9, sh_=0.):   # a thick rope from close by, laid strands
    q = np.array(wren.crv(pts, False, 20) if len(pts) > 2 else np.linspace(pts[0], pts[1], 40)); k = np.zeros(L.m.shape, bool)
    for a, b in zip(q, q[1:]): k |= L.line([tuple(a), tuple(b)], w) | L.ell(*b, w / 2, w / 2)
    part(L, k, 'paper', 5); tone(L, k & ~sh(k, 1, 2), 6); tone(L, k & ~sh(k, -1, -2), 3); d = q[-1] - q[0]; step(L, k & (((L.xx + L.yy * (1 if d[0] * d[1] <= 0 else -1) + sh_).astype(int) % 7) < 2), -2)
@cached
def _closewall(): L = Layer(); n1, n2 = blobs(L.m.shape, 71, 50, 3), blobs(L.m.shape, 72, 7, 2); L.put(L.m == 0, 'white', np.clip(.40 + .07 * n1 + .04 * n2, 0, 1)); [L.put(L.rect(-PAD, y, W + 2 * PAD, 13), 'wood', np.clip(.46 + .05 * streaks(L.m.shape, 73, 10, 50), 0, 1)) for y in (18, 84, 150, 216)]; [L.add(L.rect(-PAD, y + 13, W + 2 * PAD, 6), -.16) for y in (18, 84, 150, 216)]; [L.add(L.rect(-PAD, y, W + 2 * PAD, 2), .15) for y in (18, 84, 150, 216)]; return L
closewall = lru_cache(1)(_closewall)
TIE = (.30, .62)
def c9_tie(t, T, c):   # three quick pictures: off the hook, round the wrist, the knot with his teeth
    V.begin(); v = t / T; col = lambda i: (i * np.array((.86, .97, 1.08))).clip(0, 255).astype(np.uint8); on = lambda img, L, li: np.where(seen(L)[..., None], col(compose([(L, 0, 0, li)])), darken(img, sh(seen(L), -7, 6) & ~seen(L), .4, 4.))
    Mo = [(150, 40, 420, 300, .42)]
    if v < TIE[0]:   # the end of the rope lies on an iron hook
        u = v / TIE[0]; up_ = ease((u - .38) / .3); off = ease((u - .62) / .38); img = col(view(closewall(), Mo, .42)); L = Layer(); hk = lock(L, [(228, 92), (228, 150), (244, 172), (268, 164), (272, 138)], 13, 1); part(L, hk, 'metal', 4); tone(L, hk & ~sh(hk, 1, 1), 6); part(L, L.rect(206, 70, 44, 40), 'metal', 4); [part(L, L.ell(x, 90, 4, 4), 'metal', 6) for x in (214, 242)]; img = on(img, L, .9)
        x, y = 262 + 34 * off, 150 - 44 * up_ + 20 * off; R = Layer(); cord(R, [(x + 10, y - 4), (x - 22, y + 14), (x - 26, y + 44), (x - 4, y + 60), (x + 18, y + 42), (x + 10, y - 4)], 9); cord(R, [(x + 10, y - 2), (x + 30, y - 120), (x + 34, y - 300)], 9); h = Layer(); hk2 = lock(h, [(244, 172), (268, 164), (272, 138)], 13, 1); part(h, hk2, 'metal', 4); tone(h, hk2 & ~sh(hk2, 1, 1), 6); img = on(img, R, .95)
        if up_ < .5: img = on(img, h, .9)
        gr = ease(u / .3); hx = x + 96 + 120 * (1 - gr); img = on(img, lift(rhand(330, 176, 172, .95, 0. if u > .25 else .6, 560, 260), round(hx - 340 + 8), round(y - 158 + 20 * (1 - gr))), .95); return V.grade(img)
    if v < TIE[1]:   # three turns round his wrist
        u = (v - TIE[0]) / (TIE[1] - TIE[0]); n = 3 * u * 1.15; img = col(view(closewall(), Mo, .36, 0, 20)); j = round(2 * np.sin(u * 3 * 2 * np.pi)); h = rhand(262, 150, 158, 1.25, 0., 560, 300); img = on(img, lift(h, j, j), .95); R = Layer(); ax = np.array((-np.cos(np.radians(158)), np.sin(np.radians(158)))); up2 = np.array((ax[1], -ax[0]))
        for i in range(3):
            f = np.clip(n - i, 0, 1)
            if f <= 0: break
            p = np.array((262, 150)) + ax * (-6 + 15 * i) + (j, j); w = 26 + 1.5 * i; an = np.linspace(-1.35, -1.35 + 2.7 * f, 9); cord(R, [tuple(p + up2 * w * -np.sin(a) * 1. + ax * (7 * np.cos(a) - 3)) for a in an], 10)
        e_ = 2 * np.pi * n; p = np.array((262, 150)) + ax * (-6 + 15 * min(2, int(n))) + (j, j); fr = p + up2 * 27; cord(R, [tuple(fr), (fr[0] + 30 + 46 * np.cos(e_), 60 + 26 * np.sin(e_)), (330 + 30 * np.cos(e_), -30)], 9); img = on(img, R, .95); return V.grade(img)
    u = (v - TIE[1]) / (1 - TIE[1]); pull = max(np.exp(-((u - .34) / .10) ** 2), .0) * .7 + ease((u - .55) / .14) * (1 - .55 * ease((u - .82) / .15)); jx, jy = round(-20 * pull), round(-5 * pull + 1.5 * np.sin(t * 30) * (pull > .5)); img = night(view(gym_(), [], .46, 90, -16)); F = face('half' if pull > .55 else 'calm', 5, 5, .85, 'uneasy' if pull < .5 else 'terrified', 'press', 3, -34 + jx, jy); img = on(img, F, .86)
    mx, my = 240 - 34 + jx + 6, 190 + jy; hx, hy = 372, 214 + round(6 * pull); img = on(img, lift(rhand(420, 262, 146, .95, 0., 600, 420), hx - 372, hy - 214), .95); R = Layer(); cord(R, [(mx - 8, my), (mx + 18, my + 2), ((mx + hx) / 2 + 10, (my + hy) / 2 + 22 * (1 - pull) + 2), (hx - 4, hy - 6)], 8); cord(R, [(hx + 30, hy - 20), (440, 60), (446, -40)], 9)
    for a, b in ((-16, -14), (-6, -5), (4, 4)): cord(R, [(hx + 26 + a - 14, hy + 16 + b + 14), (hx + 30 + a, hy + b + 6), (hx + 36 + a + 6, hy + b - 18)], 9)
    kn = 11 - 3 * pull; part(R, R.ell(hx - 2, hy - 4, kn, kn * .85), 'paper', 5); step(R, R.ell(hx - 2, hy - 4, kn, kn * .85) & ((R.xx - R.yy).astype(int) % 7 < 2), -2); img = on(img, R, .95); L2 = Layer(); teeth = L2.rect(mx - 7, my - 5, 15, 3); L2.put(teeth, 'white', .8); L2.put(L2.rect(mx - 8, my - 7, 17, 2), 'skin', sn(2)); img = np.where(seen(L2)[..., None], col(compose([(L2, 0, 0, .9)])), img); return V.grade(img)
HITS['c9_tie'] = [('rope', .20), ('rope', .36), ('rope', .46), ('rope', .56), ('knot', .75), ('knot', .85)]
def lampset(img, t, x, y, s=1., on=1., plug=None): L = Layer(); cable(L, plug, 1.6 * s) if plug else None; handlamp(L, x, y, s, on); img = np.where(seen(L)[..., None], compose([(L, 0, 0, .8)]), img); return V.air(V.lamp(img, int(x), int(y), 40, .22 * on, max(2, int(4 * s)), t, cone=0, h=int(9 * s)), .10 * on * np.clip(1 - np.hypot((XX - x) / (130 * s), (YY - y) / (90 * s)), 0, 1) ** 1.5)
SW = .74
def c9_lamp(t, T, c):   # behind his back a light: a lamp stands in the middle of the floor, plugged in. He didn't do that
    V.begin(); v = t / T; c1, c2 = .13, .30
    if v < c2:   # his face; the light comes on behind him
        on = v > c1; img = gym(t, 1. * on, 60, 372, 150, None, .40, .09, 1.4); img = img if on else night(img); img = lampset(img, t, 372, 150, 1.2, 1.) if on else img; F = face('calm' if not on else 'wide', -3 if not on else 7 if v > c1 + .03 else 0, 4 if not on else 0, .9 if not on else .66, 'uneasy' if not on else 'terrified', 'uneasy' if not on else 'press', 0 if v < c1 + .07 else 6, -56, 0); q = seen(F); e = V.soft(np.clip((XX - 160) / 90, 0, 1) * q, 1); rim = q & ~sh(q, -3, 0); li = .60 + (.30 * np.clip((XX - 170) / 70, 0, 1) if on else 0); li = np.where(rim & on, 1.3, li); i = compose([(F, 0, 0, li)]); i = i if on else night(i); return V.grade(np.where(q[..., None], i, img))
    u = (v - c2) / (1 - c2); off = v > SW; f = .97 + .03 * np.sin(t * 17) * np.sin(t * 5); x, y = 262, 150; wx, wy = 74, 226; m = onground(front(3, 40, 35, 9, 0, 1.0, 1., -1), wx - 6, wy, 187, 1.25, .5); img = gym(t, f, 120, x, y, V.soft(m & (YY > HZ), 1.), .18 if off else .42, .05); img = np.where((m & (YY > HZ))[..., None], darken(img, m, .35, 1.), img)
    if off: d = (XX > 200) & (XX < 280) & (YY > 60) & (YY < 118); img = np.where(d[..., None], (img * .5).astype(np.uint8), img); img = np.where(((YY < 116))[..., None], (img * .72).astype(np.uint8), img)
    img = lampset(img, t, x, y, 1.1, f, [(x + 14, y + 25), (330, 190), (408, 168), (452, 132), (474, 112)]); L = Layer(); part(L, L.rect(470, 104, 9, 11), 'white', 5); tn = go(u, .02, .12); r_ = go(v, SW - .10, SW - .02) * (1 - go(v, SW + .05, SW + .14)); part(L, L.rect(26, 150, 12, 16), 'white', 5); part(L, L.rect(30, 154 if off else 158, 4, 5), 'coat', 5); rope(L, [(wx + 14, wy - 40), (wx + 44, wy - 120), (252, 6), (330, 2)], 1.6)
    d_ = 1 if r_ < .05 else -1; p = dead(B.P(0, 2 + .4 * np.sin(t * 2), 4 * tn, 1, 0, (-12, 0, 0), (6, 0, 0), (9, 18), (8, 14)), 1, 3, True) if d_ > 0 else dead(B.P(2, 2, 4, 1, 0, (-10, 0, 0), (9, 0, 0), (8, 14), (12 + 16 * r_, 18 - 24 * r_)), -1, 3, True); F = Layer(); broom(F, wx - 16, wy - 62, wx - 24, wy, 1.05); put_wren(F, wx, wy, B.key(d_, p), 'look' if v > .4 or d_ < 0 else 'scared', 1.1)
    img = np.where(seen(L)[..., None], compose([(L, 0, 0, .7)]), img); img = V.contact(img, wx, wy - 1, 30, 5, .5); img = fig(img, F, [(x, y, 330, 240, .85 * f)], .34, rnd=6); return V.grade(dust(img, t, x, 130, 140))
HITS['c9_lamp'] = [('light on', .13), ('hum', .14), ('light on', SW)]
# ---------------------------------------------------------------- the trap: he sits left, the lamp behind him, his shadow to the right under the net
LS, WS, GY = (70, 184), (142, 212), 210              # lamp bulb, Wren, the line the ball rolls on
SITP = lambda t, near=(15, 6), look=0: dead(B.P(-4, 33, -6 + look + .6 * np.sin(t * 1.7), 2, 3 + .5 * np.sin(t * 1.7), (33, 0, -60), (18, 0, 0), near, (9, 13)), 1, 2, True)
def bait(stretch=1., bite=1., dx=0): return onground(front(3, 60, 62, 12, 0, 1., bite, -1), 174 + dx, GY, 1, 1.30 * stretch, .74)
def trap(t, face_='look', net=1., near=(15, 6), rope_=1., stretch=1., look=0, amb=.24, lampf=1.):   # the picture sit, wait, fingers and drop share
    f = lampf * (.97 + .03 * np.sin(t * 13) * np.sin(t * 4.1)); m = bait(stretch) & (YY > HZ); img = gym(t, f, 120, *LS, V.soft(m, 1.), amb, .035, 1.45); img = np.where((YY < 116)[..., None], (img * .8).astype(np.uint8), img); img = darken(img, m, .45, 1.); Ls = [(*LS, 330, 230, .95 * f)]
    N = Layer(); p = SITP(t, near, look); key = B.key(1, p); hx, hy = B.tip(key, 'n'); h = (WS[0] + hx * 1.1, WS[1] - hy * 1.1)
    if net: netbag(N, 318, -34 + 2 * np.sin(t * 1.1), 150, 96, .55, .05 * np.sin(t * 1.3), False)
    if rope_: rope(N, [h, ((h[0] + 262) / 2 + 6, (h[1] - 8) / 2 + 10 + np.sin(t * 2.3)), (268, -8)], 2)
    img = np.where(seen(N)[..., None], compose([(N, 0, 0, np.clip(.25 + .7 * (YY / 100) * np.clip(1.2 - (XX - 120) / 420, 0, 1), 0, 1))]), img); img = lampset(img, t, *LS, 1.1, f, [(LS[0] - 10, LS[1] + 24), (30, 226), (-20, 222)]); img = V.contact(img, WS[0] + 6, WS[1] - 1, 46, 7, .55); F = Layer(); put_wren(F, *WS, key, face_, 1.1); return fig(img, F, Ls, .30, rnd=6), f
def c9_sit(t, T, c):   # small in the light, and what is left of his shadow lies there like bait
    V.begin(); a = c.on(40) - .35
    if t < a: img, f = trap(t, 'ground' if t < a * .7 else 'look'); return V.grade(dust(img, t, 110, 150, 120))
    img = gym(t, 1., 30, 60, 150, None, .30, .04, 1.2); img = lampset(img, t, 60, 150, 1.3); u = t - a; F = fear(t, 4, .5 if t < c.on(40) or t > c.off(40) else .3, c.mouth(40, t) if c.on(40) <= t <= c.off(40) else None, 4, 30); return V.grade(fig(img, F, [(30, 150, 380, 300, .85)], .34, rnd=9))
HITS['c9_sit'] = [('rope', .06)]
BALL = (.40, .68)                                    # comes out of the dark, stops at his foot
def rolling(L, t, T, x1=208, x0=520):
    u = np.clip((t / T - BALL[0]) / (BALL[1] - BALL[0]), 0, 1); x = x0 + (x1 - x0) * (1 - (1 - u) ** 1.9); ball(L, x, GY + 10, 11, -(x - x1) / 11, 1); return x
def c9_wait(t, T, c):   # nothing. Then one ball comes back
    V.begin(); v = t / T; stop = v > BALL[1]; L = Layer(); x = rolling(L, t, T); img, f = trap(t, 'look' if v < BALL[1] - .03 else 'ground' if v < .84 else 'scared', look=2 * go(v, BALL[1], BALL[1] + .04)); sh_ = np.hypot((XX - x - 7) / 14, (YY - GY - 9) / 4) < 1
    if v > BALL[0]: img = fig(darken(img, sh_, .55, 1.2), L, [(*LS, 330, 230, .95 * f)], .20, rnd=5)
    return push(V.grade(dust(img, t, 110, 150, 120)), 1.18 + .30 * go(v, 0, .95), 196, 212)
HITS['c9_wait'] = [('ball', (lambda i: lambda T, c: T * (BALL[0] + (BALL[1] - BALL[0]) * i))(i)) for i in (.12, .3)] + [('ball', BALL[1] - .01)]
def near_floor(t, stretch=1., cx=330, amb=.24): return push(trap(t, 'look', stretch=stretch, amb=.34, net=0., rope_=0.)[0], 2., cx, 206)   # the shadow's head and the edge of the light, twice as close
def c9_fingers(t, T, c):   # long fingers, then a hand, come into the light. Nothing hurries it
    V.begin(); v = t / T; img = near_floor(t); u = .06 + .94 * ease(np.clip(v / .92, 0, 1) ** 1.1); hx = 560 - 170 * u; hy = 176 + 2 * np.sin(t * 1.9); tap = .10 * max(0, np.sin(v * 21)) * (v > .3); H1 = claw(hx, hy, 1.9, 6 - 4 * tap, .30 + tap, 1.05, (hx + 260, hy - 150), 1., (-.8, -.5), -1); q = seen(H1); img = darken(img, sh(q, 10, 12) & ~q, .62, 3.); li = np.clip(1.30 - (XX - 150) / 420, .12, 1.); return V.grade(np.where(q[..., None], compose([(H1, 0, 0, li)]), img))
HITS['c9_fingers'] = [('finger', k) for k in (.36, .66, .95)]
DR = (.24, .37, .45)                                 # it closes on the shadow; his hand opens; the net is down
def netpile(L, x, y, w, h, t, pull=0., seed=5):   # the net on the ground with something under it that wants out
    g = np.random.default_rng(seed); n = 13; a = np.linspace(np.pi, 0, 25); top = lambda q: 1 + .13 * np.sin(q * 5 + t * 9 * (pull > 0)) * (.3 + pull) + .10 * np.sin(q * 3 - t * 13) * pull; E = lambda s_, q: (x + s_ * w * np.cos(q) * (1 + .03 * np.sin(q * 9)), y - s_ * h * np.sin(q) * top(q) + (1 - s_) * 0)
    for s_ in np.linspace(.18, 1., 7): L.put(L.line([E(s_, q) for q in a], 1 if s_ < 1 else 2), 'paper', .62 if s_ < 1 else .74)
    for q in np.linspace(.12, np.pi - .12, n): L.put(L.line([E(s_, q + .10 * np.sin(s_ * 5 + q * 3 + t * 7 * pull)) for s_ in np.linspace(.0, 1., 9)], 1), 'paper', .60)
    for i in range(26): u = g.uniform(-1.12, 1.12); part(L, L.ell(x + u * w, y + 3 + g.uniform(-2, 5) * (1 - abs(u) * .4), 3.4, 1.8), 'paper', 4 + i % 2)
def c9_drop(t, T, c):   # it takes the bait. He lets go. The net comes down
    V.begin(); v = t / T; lit = lambda L, k=1.: np.clip(1.32 * k - (XX - 150) / 440, .25, 1.)
    if v < DR[0]:
        cl = go(v, .04, .18); pl = go(v, .16, DR[0] + .06); img = near_floor(t, 1 + .10 * pl); hx = 390 + 14 * pl - 6 * cl; hy = 176 + 4 * cl; H1 = claw(hx, hy, 1.9, 6 - 10 * cl, .30 + .42 * cl, 1.05 - .25 * cl, (hx + 260, hy - 150), 1., (-.8, -.5), -1); q = seen(H1); img = darken(img, sh(q, 10, 12) & ~q, .62, 3.); return V.grade(np.where(q[..., None], compose([(H1, 0, 0, lit(H1))]), img))
    if v < DR[1] + .02:   # his fist, and it opens
        u = (v - DR[0]) / (DR[1] + .02 - DR[0]); o = go(u, .45, .75); img = push(night(view(gym_(), [(60, 180, 420, 260, .7)], .28, 130, 0)), 1.6, 240, 200); y = -170 * go(u, .62, 1.) ; j = round(1.5 * np.sin(t * 40) * (u < .45)); img = fig(img, rhand(236 + j, 196, 74, 1.25, min(1., o), 200, 420), [(-20, 190, 620, 420, .95)], .3, rnd=9); R = Layer(); cord(R, [(262, 150 + y), (300, 60 + y), (344, -60 + y)], 9)
        [cord(R, [(212 + 3 * i, 176 - 14 * i + y * .9), (240 + 3 * i, 184 - 14 * i + y * .9), (274 + 2 * i, 172 - 14 * i + y * .9)], 9) for i in range(2)]; return V.grade(fig(img, R, [(-20, 190, 620, 420, .95)], .3, rnd=5))
    fall = np.clip((v - DR[1] - .02) / (DR[2] - DR[1] - .02), 0, 1) ** 2; hit = (v - DR[2]) * T; pull = 0 if hit < .25 else .35 + .65 * abs(np.sin(hit * 1.9)) * np.exp(-max(0, hit - 2.6) * .8); shk = round(3 * np.sin(hit * 50) * np.exp(-hit * 7)) if 0 <= hit < .5 else 0; tug = 7 * np.sin(hit * 4.3) * pull if hit > 0 else 0
    img, f = trap(t, 'scared', 0., near=(15, 6) if v < DR[1] + .05 else (17, 0), rope_=0., stretch=1.10, look=-3 * go(hit, 0, .2)); hx, hy = 366 + tug + 3 * np.sin(t * 23) * (pull > .5), 200; H1 = claw(hx, hy, .74, 4 + 10 * np.sin(hit * 6) * (pull > 0), .55 + .35 * np.sin(hit * 5.1) * (pull > 0), .9, (hx + 74, hy - 78 + 16 * np.sin(hit * 3.3) * (pull > 0)), 1., (-.8, -.5), -1); q = seen(H1); img = darken(img, sh(q, 5, 4) & ~q, .55, 2.); N = Layer()
    if fall < 1: netbag(N, 350, -34 + 128 * fall, 150 + 20 * fall, 110 - 10 * fall, .6, 0., False); rope(N, [(350, -36 + 128 * fall), (330, -60), (300, -90)], 2)
    else: netpile(N, 362 + tug * .5, 214, 66 + 6 * np.exp(-hit * 6), 40 * (1 - .4 * np.exp(-hit * 5)) + 8 * pull, t, pull); rope(N, [(362 + tug * .5, 172 - 6 * pull), (330, 186), (306, 208), (268, 219), (240, 214)], 2)
    L_ = lit(N); img = np.where(q[..., None], compose([(H1, 0, 0, L_)]), img); img = np.where(seen(N)[..., None], compose([(N, 0, 0, np.maximum(.45, L_))]), img)
    if hit > 0:
        a = np.exp(-hit * 1.3); r_ = 60 + 90 * (1 - np.exp(-hit * 3)); n_ = blobs((H + 2 * PAD, W + 2 * PAD), 77, 22, 3)[PAD:PAD + H, PAD:PAD + W]; img = V.air(img, .34 * a * np.clip(1.1 - np.hypot((XX - 360) / r_, (YY - 212 + 16 * min(1.5, hit)) / (r_ * .42)) + .25 * n_, 0, 1))
    return push(V.grade(np.roll(dust(img, t, 110, 150, 120), shk, 0)), 1.14 + .10 * go(hit, .3, 4.), 270, 236)
HITS['c9_drop'] = [('grip', .10), ('rope', DR[1] - .02), ('net', DR[2]), ('dust', DR[2] + .02), ('net', .58), ('net', .74), ('net', .88)]
def armup(L, x, y, s, t, top=-40, joints=((34, 62), (-6, 128), (40, 196), (6, 268)), li=1.):   # from the hand in the net up, joint after joint, until the picture ends. Offsets in px at s = 1
    p = Wh.Pen(L, x, y, s, 1, (-.7, .5), li); P = [(0, 0)] + [(a + 1.2 * np.sin(t * 1.3 + i), b) for i, (a, b) in enumerate(joints)]; g = Wh._tex(L, 11, .05)
    for i in range(len(P) - 1, 0, -1): a, b = np.array(P[i - 1], float), np.array(P[i], float); p.paint(p.limb([b, a], (8.4, 6.4) if i > 1 else (6, 4.6)), 'jean' if i > 1 else 'pale', .42 if i > 1 else .6, 5, .30, g)
    for a in P[1:-1]: p.paint(p.mask((), [(a, 9.2)]), 'jean', .48, 4, .28, g)
    a = np.array(P[1], float); u = (np.array(P[0]) - a); u = u / np.hypot(*u); p.paint(p.limb([a, a + u * 22], (9.5, 11)), 'jean', .42, 5, .28, g)
ONL = .40
def c9_only(t, T, c):   # nearer, on one leg. A hand. Only a hand; its arm goes up, out of the light, and on
    V.begin(); v = t / T
    if v < ONL:   # he drags himself to it, the lamp in his good hand
        u = t; sp = 30 / 1.15; x = 92 + sp * u; k = (sp * u / 30 * 8) % 8; p = limp(k, False); p[B.I['nhx']], p[B.I['nhy']] = 21, 8 + 2 * np.sin(k * .785); key = B.key(1, p); hx, hy = B.tip(key, 'n'); lx, ly = x + hx * 1.1 + 4, 214 - hy * 1.1 + 16; pull = .22 + .2 * max(0, np.sin(t * 2.2)); img = gym(t, 1., 120, lx, ly, None, .20, .035, .95); Ls = [(lx, ly, 250, 200, .95)]
        A_ = Layer(); armup(A_, 344, 200, .84, t, joints=((26, 56), (-10, 120), (30, 190), (0, 262))); li = np.clip(1.1 - np.hypot((XX - lx) / 260, (YY - ly) / 120), .20, 1.); img = np.where(seen(A_)[..., None], compose([(A_, 0, 0, li)]), img); H1 = claw(344, 200, .84, 6, .5 + .25 * np.sin(t * 3), .9, None, 1., (-.8, -.5), -1); img = np.where(seen(H1)[..., None], compose([(H1, 0, 0, np.maximum(li, .5))]), img); N = Layer(); netpile(N, 330, 214, 66, 42, t * .5, pull); img = np.where(seen(N)[..., None], compose([(N, 0, 0, np.maximum(li, .55))]), img)
        img = V.contact(img, x, 213, 30, 5, .5); F = Layer(); put_wren(F, x, 214, key, 'look', 1.1); img = fig(img, F, Ls, .30, rnd=6); return V.grade(lampset(img, t, lx, ly, .62))
    u = (v - ONL) / (1 - ONL); up1 = go(u, .10, .34); up2 = go(u, .48, .74); r_ = up1 * .55 + up2 * .45; wx, wy = 142, 268; p = dead(B.P(0, 1 - r_, -3 * r_ + .4 * np.sin(t * 2), 1, -2 * r_, (-12, 0, 0), (6, 0, 0), (17 - 27 * r_, 6 - 35 * r_), (8, 14)), 1, 3, True); key = B.key(1, p); hx, hy = B.tip(key, 'n'); z = 1.6; lx, ly = wx + hx * z + 8 * (1 - r_), wy - hy * z - 10 - 10 * r_; cy = -20 * r_
    img = view(gym_(), [(lx, 252, 300, 110, 1.1 * (1 - .4 * r_)), (lx, ly, 380, 240, .75)], .19, 140, cy); img = moon(img, .03, 140); A_ = Layer(); armup(A_, 322, 226, 1.12, t, joints=((30, 58), (-14, 116), (34, 172), (-4, 232))); li = np.clip(1.12 - np.hypot((XX - lx) / 460, (YY - 250 + 110 * r_) / (120 + 110 * r_)) + .1, .07, 1.); wall_ = sh(seen(A_), 26, 0); img = darken(img, wall_ & ~seen(A_), .35, 6.); img = np.where(seen(A_)[..., None], compose([(A_, 0, 0, li)]), img)
    H1 = claw(322, 226, 1.12, 8, .45 + .28 * np.sin(t * 2.6), .9, None, 1., (-.8, -.5), -1); img = np.where(seen(H1)[..., None], compose([(H1, 0, 0, np.maximum(li, .6))]), img); N = Layer(); netpile(N, 306, 246, 92, 56, t * .5, .25); img = np.where(seen(N)[..., None], compose([(N, 0, 0, np.maximum(li, .62))]), img); F = Layer(); put_wren(F, wx, wy, key, 'look' if u < .2 else 'up', z); img = fig(img, F, [(lx, ly, 260, 220, .9)], .34, rnd=7); return V.grade(dust(lampset(img, t, lx, ly, .9), t, lx, 120, 140))
HITS['c9_only'] = [('shoe', (lambda i: lambda T, c: (i + .95) * 1.15)(i)) for i in range(3)] + [('net', .2), ('light on', ONL + .10 * (1 - ONL))]
@cached
def _roof():   # the roof from below: three iron beams with crossbars, the hook, boards above; windows' light only at the edge
    L = Layer(); n1, n2 = blobs(L.m.shape, 91, 50, 3), blobs(L.m.shape, 92, 7, 2); L.put(L.m == 0, 'wood2', np.clip(.30 + .05 * n1 + .04 * streaks(L.m.shape, 93, 3, 30, axis=1, keep=.5), 0, 1))
    for i in range(-2, 24): x = 240 + (i - 11) * 24; L.add(L.poly([(x, -PAD), (x + 2, -PAD), (240 + (x - 240) * 1.5 + 2, 300), (240 + (x - 240) * 1.5, 300)]), -.12)
    for y, h in ((26, 9), (112, 13), (222, 18)):
        for j in range(-1, 13): x = j * 44 + 8; q = L.line([(x, y + h), (x + 22, y + h * 3.2), (x + 44, y + h)], max(2, h // 4)); L.put(q, 'metal', .36); L.add(q & ~sh(q, 0, 1), .10)
        for yy in (y, y + round(h * 3.2)): q = L.rect(-PAD, yy, W + 2 * PAD, h * .55); L.put(q, 'metal', np.clip(.44 + .06 * n2, 0, 1)); L.rim(q, 0, -1, .16, -.2)
    return L
roof = lru_cache(1)(_roof)
def folded(L, t, x, y, s, near=0., eye=0., tilt=0.):   # him between the beams: knees and elbows from wall to wall, the hat in the middle. near 0..1 = it closes
    p = Wh.Pen(L, x, y, s, 1, (-.1, -.9)); g = Wh._tex(L, 11, .05); w_ = lambda i, a=1.2: a * np.sin(t * .9 + i * 1.7); n = near
    def limb_(P, W_, b):
        for a, c, u, v in list(zip(P, P[1:], W_, W_[1:])): p.paint(p.limb([a, c], (u, v)), 'jean', b * .74, 6, .34, g)
        for a, u in zip(P[1:-1], W_[1:-1]): p.paint(p.mask((), [(a, u * 1.2)]), 'jean', b * .74 + .06, 5, .34, g)
    for sd in (-1, 1):   # legs folded behind: hip, knee at the wall, ankle back, foot against the other beam
        limb_([(sd * 20, 34), (sd * (150 - 40 * n), 66 + w_(1)), (sd * (78 - 20 * n), 4 + w_(2)), (sd * (196 - 70 * n), -26 - 20 * n)], (15, 12, 10, 7), .50); f = (sd * (196 - 70 * n), -26 - 20 * n); p.paint(p.limb([f, (f[0] + sd * 30, f[1] - 4)], (6, 3.4)), 'pale', .56, 4)
    p.paint(p.limb([(-46, 44), (-20, 30), (22, 30), (46, 44)], (18, 25, 25, 18)), 'jean', .36, 12, .3, g); [p.paint(p.limb([(k * 9, 47 - abs(k) * 1.5), (k * 9 + 1, 16)], (1.4, .8)), 'jean', .5, 2) for k in range(-4, 5)]
    limb_([(-38, 40), (-104 + 30 * n, 82 + w_(3)), (-142 + 60 * n, 10 + w_(4)), (-84 + 34 * n, -58 - 34 * n)], (14, 11, 9, 6), .66); h1 = np.array((-84 + 34 * n, -58 - 34 * n)); p.hand(h1, -64 + 30 * n, .15 + .5 * n, 1.1, 46, .56)
    limb_([(38, 40), (92, 88 + w_(5)), (128, 22), (84 - 20 * n, -34), (122 - 40 * n, -190)], (14, 11, 9.5, 8, 6.5), .66)   # the arm that goes down to the net
    p.paint(p.limb([(0, 30), (0, -14)], (10, 8)), 'jean', .30, 5); ry = .22 + .60 * tilt; rr = np.random.default_rng(4); C_ = np.array((0, -26 - 12 * n)); an = np.linspace(0, 2 * np.pi, 73)[:-1]; R_ = 64 + 5 * np.sin(an * 3 + 1) + rr.uniform(-5, 3, 72) - 9 * (rr.random(72) < .14)
    pt = lambda k: [tuple(C_ + (np.cos(a) * u * k, np.sin(a) * u * k * ry)) for a, u in zip(an, R_)]; b = p.mask([pt(1.)]); X_, Y_ = p.at(tuple(C_)); th = np.arctan2((L.yy - Y_) / ry, L.xx - X_); rd = np.hypot(L.xx - X_, (L.yy - Y_) / ry) / s; st = .035 * np.sign(np.sin(th * 34 + 3 * np.sin(rd * .3))) * (rd > 26) + .05 * np.sin(rd * 1.1); p.paint(b, 'paper', .56, 7, .30, st)   # the brim from below: torn straw round a hole
    p.L.add(b & (rd < 34), -.18); hole = p.L.ell(X_, Y_, 27 * s, 27 * s * ry); p.L.put(hole, 'void', .02); p.L.put(hole & ~p.L.ell(X_, Y_ + 2 * s, 25 * s, 25 * s * ry), 'paper', .24)
    for k in range(9): a = rr.uniform(0, 6.28); e_ = C_ + (np.cos(a) * 62, np.sin(a) * 62 * ry); p.L.put(p.limb([e_, e_ + (np.cos(a) * 9, np.sin(a) * 6 - 7)], (1., .4)), 'paper', .5)
    return p
UPB = .72
def c9_up(t, T, c):   # between the beams, from wall to wall: him. And he looks down
    V.begin(); v = t / T; b = (v - UPB) * T; near = go(v, UPB - .10, UPB) ** 2; cx, cy_ = 240, 104; s_ = 1.06 + .05 * v + 1.0 * near; eyes = go(v, .30, .36); turn = go(v, .20, .32); f = (.95 + .05 * np.sin(t * 15) * np.sin(t * 4)) * (1 - .3 * (near > .3) * (np.sin(t * 60) > 0)); on = b < 0
    lift_ = go(v, .0, .24); ly = 330 - 70 * lift_; Rr = 150 + 190 * lift_; img = view(roof(), [(240, ly, Rr * 1.5, Rr * 1.25, 1.45 * f)] if on else [], .16 if on else .10, 0, 14 * (1 - lift_)); L = Layer(); p = folded(L, t, cx, cy_, s_, near if on else 1., 0., turn + .03 * np.sin(t * .8)); q = seen(L)
    if on: img = darken(img, sh(q, 0, -14) & ~q, .55, 5.); li = np.clip(1.22 - np.hypot((XX - 240) / (Rr * 1.5), (YY - ly) / (Rr * 1.12)) + .16 * lift_, .06, 1.08) * f; img = np.where(q[..., None], compose([(L, 0, 0, li)]), img); img[q & (L.m[PAD:PAD + H, PAD:PAD + W] == MATS['void'])] = (3, 4, 9); img = V.air(img, .03 * f * np.clip(1 - np.hypot((XX - 240) / 260, (YY - ly) / 230), 0, 1))
    else: img = (img * (.35 + .65 * np.exp(-max(0, b) * 1.1)) * np.array((.8, .95, 1.1))).clip(0, 255).astype(np.uint8); img[q] = (3, 4, 9)
    ex, ey = p.at((0, -28 - 12 * near)); a_ = eyes if on else 1 - go(b, 2.3, 2.35); a_ *= not (0 < (t * .37) % 1 < .025); gap, r_ = 6.5 * s_, 1.7 * s_
    if a_ > .02:
        for sd in (-1, 1): d = np.hypot(XX - ex - sd * gap, (YY - ey) * 1.1); img = np.where((d < r_)[..., None], (np.array((206, 226, 232)) * a_).astype(np.uint8), img); img = np.where((np.hypot(XX - ex - sd * gap + .4 * r_, YY - ey + .4 * r_) < .35 * r_)[..., None], (np.array((255, 255, 255)) * a_).astype(np.uint8), img)
    img = V.grade(img)
    if 0 <= b < .1: img = (img + 70 * (1 - b / .1)).clip(0, 255).astype(np.uint8)
    if 0 <= b < .8:   # glass
        g = np.random.default_rng(8)
        for i in range(26): x, y = 240 + g.uniform(-170, 170) * (b + .08) * 2, 270 - g.uniform(120, 320) * b * 1.3 + 420 * b * b; x, y = int(x), int(y); img[max(0, y - 1):max(0, y + 1), max(0, x - 1):max(0, x + 1)] = (150, 176, 190)
    return img
HITS['c9_up'] = [('joint', k) for k in (.10, .17, .22, .29)] + [('bones', UPB - .08), ('bones', UPB - .03), ('glass breaks', UPB)]
