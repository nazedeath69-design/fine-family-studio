# The second chase, over the water (V4.md): c10_drag = the cord pulls him over the fallen pole, from pole 42 to pole 40. c10_wait = on the left bank she already stands and waits.
# World, water and trunk are gap.hollow, she is hunt.oper. All x below are world pixels (gap.py); she faces left with d = -1 or with a head turned 270.
import gap, hunt
from gap import *
from gap import _on
import dialop as O
HER, UP = 170, SOLE + 1 - 236   # her height; what lifts her soles from her own ground line to the bank
AMB = (226, 140, 52)

# ---------------------------------------------------------------- Wren, dragged: every pose may lean and give at the knees; -> layer (middle 240, soles PW.FEET) and where the receiver is in it
def _body(pose, deg, sink):
    L = PW._him(*pose).copy(); q = PW.FEET - 363
    if sink: k = L.yy >= 324 + q; u = sh((L.m > 0) & ~k, 0, sink); L.m[~k] = 0; o_ = PW._him(*pose); [getattr(L, n).__setitem__(u, sh(getattr(o_, n), 0, sink)[u]) for n in 'mse']
    if deg: L = wren.tilt(L, deg, 240, PW.FEET - 1)
    if pose[0] == 'phone_stand': return L, ((-11 if pose[1] == 'look' else -7), -79 + sink)
    z = np.argwhere(L.m[:, :240 + PAD] == MATS['metal']); a = z[:, 1].min(); z = z[z[:, 1] < a + 7]; return L, (a - PAD - 240 + 2, z[:, 0].max() - PAD - PW.FEET - 8)
def body(pose, x, y, deg=0, sink=0):   # x, y on the screen -> layer, receiver x, y
    L, (a, b) = once(_body, tuple(pose), round(deg), int(round(sink))); x, y = round(x), round(y); return place(L, x - 240, y - PW.FEET), x + a, y + b
def path(t, P, w=.05): return float(np.mean(np.interp([t - w, t - w / 2, t, t + w / 2, t + w], *zip(*P))))   # his way: straight pulls with soft corners
def halo(img, L, x, y, a, r=46):   # the light of her dial on the fog BEHIND her: she stays dark in front of it, only her edge is lit
    o = bloom(img, x, y, r, AMB, a, 5); k = _on(L) & (YY < y + 1.6 * r); e = k & ~(sh(k, 1, 0) & sh(k, -1, 0) & sh(k, 0, 1)); o[k] = img[k]; f = np.clip(1 - np.hypot(XX[e] - x, YY[e] - y) / (1.5 * r), 0, 1)[:, None] * min(1., 1.7 * a); o[e] = (o[e] * (1 - f) + np.array((214, 138, 62)) * f).astype(np.uint8); return o

# ---------------------------------------------------------------- c10_drag
WAY = ((-.1, 468), (0, 461), (.62, 408), (1.04, 344), (1.25, 326), (1.6, 306), (1.8, 301), (2.8, 247), (2.96, 239), (3.25, 225), (3.72, 222), (4.2, 212), (4.3, 210))   # starts where hunt.c10_fall ends (461, camera 196), ends where gap.c10_stride begins (kneeling at 212, camera 40)
def c10_drag(t, T, c):   # off the bank, through the gap, up on the trunk; on his knees; he gets up and runs; he goes down and is dragged on
    s = t * 4.2 / T; x = path(s, WAY); land, up1, slip = 1.04, 1.6, 2.88; dx = round(196 - 156 * float(ease((s + .1) / 4.2)))
    hit = lambda a, n, f=4.: n * float(ease((s - a + .06) / .1)) * np.exp(-f * max(0, s - a))   # the trunk goes down under a blow and comes up again
    dip = 2 * (s > land) + hit(land, 6) + hit(slip + .06, 5); roll = 22 * damp(s - land, 8, 1.6) - 9 * np.sin((s - up1) * 7) * (up1 < s < slip) - 30 * damp(s - slip, 7, 1.7); deg = sink = 0
    if s < land: u = float(np.clip((404 - x) / 60, 0, 1)); y = SOLE + 1 + (ptop(344) - SOLE) * u + 17 * 4 * u * (1 - u); pose, deg = ('phone_fallen',), key(s, (0, 0), (.45, 4), (.80, -9), (land, 4))
    else:
        y = ptop(x, dip) + 1
        if s < up1 or s >= slip + .12: pose = ('phone_fallen',); deg = 6 * damp(s - (land if s < up1 else slip + .12), 11, 2.6) + 5 * (s > 3.6) * damp(s - 3.7, 9, 5)
        else: a = up1; pose = PW.gait('phone_stumble', 400 - x); sink = 17 * (1 - float(ease((s - a) / .26))); deg = 5 * np.sin((s - a) * 7 + 1.4) * float(ease((s - a) / .3))
        if slip <= s < slip + .12: sink, deg = 16 * float(ease((s - slip) / .12)), -9
    X = x - dx; man, hx, hy = body(pose, X, y, deg, sink)
    if s < land: man = man.copy(); man.m[PAD + WL:] = 0   # his knees go through the water
    pull = min(1., abs(path(s + .04, WAY) - path(s - .04, WAY)) / 8); C = hunt.cordline(Layer(), hx, hy, 118 + 32 * float(ease(s / 2)), 5 * (1 - pull) if pull < .6 else int(s * 18) % 3 == 0); F = Layer()
    for a, n, p in ((.68, 16, 120), (.80, 40, 190), (.91, 34, 170), (land, 34, 170), (slip + .1, 40, 180), (slip + .22, 20, 130)): hunt.drops(F, s, a, path(a, WAY) + 6 - dx, WL, n, p, -50)
    for i in range(22):   # spray where knees and hand scrape over the wet wood; then only what his shoes throw up
        a = 1.14 + i * .14; k = a < up1 or a > slip; hunt.drops(F, s, a, path(a, WAY) + (22 if i % 2 else -18) * k - dx, ptop(path(a, WAY)) + 2, 12 if k else 5, 95 if k else 60, 40)
    b = round(hunt.DOWN * (1 - float(ease((s - .15) / 1.6))) / 2) * 2; k = 4 + 4 * float(ease((s - 1.5) / 2.3)); hr = 548 - hunt.GAIT * 186 * (k - 4) - dx   # she straightens up; then one slow step to the edge, the shoe in front, as c10_stride needs it
    her = place(hunt._down(b), round(hr) - 240, UP) if b >= 20 else hunt.oper('walk', 186, hr, k, 2, UP, -1, 11, b)
    rings = [(384, 213, .72, 1.), (368, 215, .85, 1.), (350, 214, land, 1.), (314, 214, 1.35, .6), (226, 214, slip + .08, 1.), (262, 215, slip + .14, .8), (200, 214, 3.75, .6)] + [(path(a, WAY), 214, a, .35) for a in (2., 2.3, 2.6)]
    return hunt.amber(hollow(s, dx, [her, C, man], [F], rings, roll, dip, 1.9, cord=False), her)

# ---------------------------------------------------------------- c10_wait
KNEEL, NEXT = 84, 46   # where he comes up on the bank; where he stands beside her (she is at 0)
def _woods(cam, li): return fog(compose(PW.woods_parts(cam, li, -40)), 3., 1.2, 40)
def _hem():   # her skirt beside his face, too near to be sharp
    ys = np.linspace(-PAD, H + PAD, 40); return O._skirt(Layer(), ys, -40 + 0 * ys, 96 + 34 * ((ys + PAD) / 310) ** 1.5, .1, 0)
def near_him(q, n):   # he lifts his eyes from her feet all the way up to her head. He isn't dragged any more. q = seconds of this picture, n = how long it is
    u = float(ease((q - .30) / .95)); lid = 'shut' if .62 * n < q < .62 * n + .10 else 'half' if abs(q - .62 * n - .05) < .10 else 'wide' if q < .55 * n else 'calm'
    L = once(lambda *a: lift(wren.phone_front(*a), 170, -42), lid, -7, round(4 - 10 * u), 'terrified' if q < .5 * n else 'uneasy', 'press', 1, int(q * .9 % 1 > .5), round(5 - 7 * u))
    bg = once(_woods, 2050, .7); img = bloom(bg, 90, -14, 230, AMB, .30 + .16 * u + .015 * np.sin(q * 5), 7); m = round(2 * u); C = Layer(); y = 262 - 42 + round(5 - 7 * u)
    line_(C, [(84 + 170, y), (232, y + 24), (196, 268), (170, 300)]); img = over(img, [(place(once(_hem), m, 0), 0, 0, .95), (L, 0, 0, .86), (C, 0, 0, 1.)])
    k = _on(L); e = k & ~sh(k, 2, 0); f = (.55 * u) * np.clip(1 - YY / 260, .15, 1)[e][:, None]; img[e] = (img[e] * (1 - f) + np.array((236, 156, 74)) * f).astype(np.uint8); return fog(img, q + 5, .35, 170)   # amber on the side of him that is turned to her
def _nape(yaw):   # the back of her head, near, turning to the left: the wheel comes out from behind the hair
    x, y, R = 350, 104, 60; L = Layer();
    O.head_hair(L, x, y, R, yaw, 280, 0); o = L.xx > x + 1.27 * R; L.m[o] = 0; O.head(L, x, y, R, yaw, 1); O.head_hair(L, x, y, R, yaw, 280, 1); v = float(np.clip((yaw - 236) / 36, 0, 1))
    if v: G = Layer(); O.her_face(G, x, y, R, max(yaw, 262), 1, 7); q = (G.m > 0) & (G.xx < x - 1.10 * R + 46 * v); [getattr(L, n).__setitem__(q, getattr(G, n)[q]) for n in 'mse']
    k = L.poly([(x - 128, H + PAD), (x - 112, 226), (x - 70, 202), (x + 70, 202), (x + 112, 226), (x + 128, H + PAD)]) & (L.m == 0); L.put(k, 'near', .42); L.put(k & (streaks(L.m.shape, 5, 4, 26) > .5), 'near', .34); L.rim(k, 0, -1, .3, -.1); return O.ink(L)
def after_him(q, n):   # over her shoulder: he goes on to the left with the cord; her head goes round after him, exactly
    v = float(ease((q - .35) / (n - .65))); yaw = 180 + round(46 * v) * 2; L = once(_nape, yaw); px = 58 * q; X = 196 - px; man, hx, hy = body(PW.gait('phone_stumble', px), X, 214)
    img = over(once(_woods, 1700, .95), [(hunt.cordline(Layer(), hx, hy, 176, 3), 0, 0, 1.), (man, 0, 0, .9)]); img = fog(img, q + 12, .5, 190); a = .34 + .22 * v
    img = halo(img, L, 292, 96, a, 100); img = over(img, [(man, 0, 0, .9)]) if X > 150 else img; b = over(img, [(L, 0, 0, .95)]); k = _on(L); e = k & ~(sh(k, 1, 0) & sh(k, 0, 1)); b[e] = img[e]; return hunt.amber(b, L, .3) if v > .75 else b
def c10_wait(t, T, c):   # he crawls up; he sees her, from the feet to the head; he gets up and stands beside her; he goes on; her head follows; she follows, one step
    on, off = c.on(95), c.off(95); cut1, cut2 = on + .55, off - .4; cut3 = c.on(81) - .12; cut4 = c.word(81, 4) - .05; go = cut3 - .45; rise = cut2 + .55; near = rise + .70 * (go - rise)
    if cut1 <= t < cut2: return near_him(t - cut1, cut2 - cut1)
    if cut3 <= t < cut4: return after_him(t - cut3, cut4 - cut3)
    deg = sink = 0; rings = []; F = Layer(); y = SOLE + 3; sag = 1.
    if t < cut1:   # two hauls up the bank, then the cord goes slack
        P = ((0, 130), (.16, 126), (.42, 102), (.72, 100), (1.0, KNEEL)); x = path(t, P); y = ptop(x) + 1 if x > 88 else SOLE + 2; pose = ('phone_fallen',); deg = 5 * damp(t - .3, 9, 3) + 4 * damp(t - .9, 9, 3); dx = round(-104 - 14 * float(ease(t / 2))); sag = float(ease((t - 1.05) / .5)); rings = [(140, 214, .2, .8), (128, 214, .8, .6), (116, 213, 1.3, .3)]
    elif t < cut3:
        dx = round(-118 - 12 * float(ease((t - cut2) / (cut3 - cut2)))); w = KNEEL - NEXT; up = rise + .56 * (near - rise); m = float(np.clip((t - up) / (near - up), 0, 1)) * w; x = KNEEL - m
        if t < rise: pose = ('phone_fallen',); sink = 0; deg = -4 * float(ease((t - rise + .2) / .2))   # he kneels and looks at her; his weight goes forward
        elif t < near: pose = PW.gait('phone_stumble', m); q = (t - rise) / (up - rise); sink = key(q, (0, 26), (.35, 17), (.52, 16), (1., 0)); deg = -8 * (1 - float(ease(q)))   # first half up, knees bent, then he stands; only then he walks
        elif t < go: pose = ('phone_stand', 'look' if t < near + .22 else 'up')   # at arm's length. He looks up at her; she doesn't move
        else: m = 58 * (t - go); x -= m; pose = PW.gait('phone_stumble', w + m)
    else: q = t - cut4; x = -52 - 30 * q; dx = round(-138 - 20 * float(ease(q / 2))); pose = PW.gait('phone_stumble', 30 * q); sag = .1
    X = x - dx; man, hx, hy = body(pose, X, y, deg, sink)
    for i in range(9): a = .1 + i * .19; hunt.drops(F, t, a, 118 - 26 * min(1, a) + (i % 3) * 14 - dx, SOLE + 2, 5, 40)   # water runs out of his jacket
    C = hunt.cordline(Layer(), hx, hy, 150 + 34 * sag, 9 * sag)
    if t < cut4: her = hunt.oper('back', HER, -dx, 180, 2, UP, 1, 1); img = halo(hollow(t, dx, [her, C, man], [F], rings, cord=False, calm=.4 + 1.2 * float(np.exp(-t))), her, -dx - 5, 34, .50 + .03 * np.sin(t * 2.1)); return over(img, [(man, 0, 0, .84)]) if t > go else img
    k = 4 * float(ease((t - cut4 - .25) / 1.25)); her = hunt.oper('walk', HER, 26 - hunt.GAIT * HER * k - dx, k, 2, UP, -1, 1 + 8); return hunt.amber(hollow(t, dx, [her, C, man], [], [], cord=False, calm=.4), her, .45)
