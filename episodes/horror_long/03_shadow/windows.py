# Scene 10 and the end of 12: one window, four shadows, the whole town at its light switches, and the picking.
from floor import *
import avenue as AV
HITS = dict(c10_out=[('doorbang', .06), ('fall', .13)], c10_first=[('switch', .10), ('wipe', .22), ('wipe', .40), ('wipe', .56)], c10_four=[('switch', .10), ('switch', .34), ('switch', .56)], c10_seen=[('switch', .02), ('switch', .52)],
            c10_pick=[('bite', .16), ('bite', .46), ('bite', .76)], c10_down=[('lampset', .42)], c12_out=[('fuse', 0.), ('lastlamp', .86)], c12_end=[('chain', .02)])
# ---- one window, near
@cached
def _wall():   # plaster with a big window hole
    L = Layer(); r = np.random.default_rng(8); big, fine = blobs(L.m.shape, 5, 46, 3), blobs(L.m.shape, 6, 6, 2); L.put(L.m == 0, 'white', np.clip(.50 + .08 * big + .05 * fine, 0, 1)); hole = big + .55 * fine > .95; br = (L.yy.astype(int) % 12 < 1) | ((L.xx.astype(int) + (L.yy.astype(int) // 12 % 2) * 12) % 24 < 1); L.put(hole, 'wood', np.where(br, .14, .36 + .06 * fine)); L.add(hole & ~sh(hole, 2, 2), -.2)
    return L
def pane(x, y, w, h): return (XX >= x) & (XX < x + w) & (YY >= y) & (YY < y + h)
def someone(kind, x, y, s, look=0., hand=1, li=1.):
    """a person behind the glass, head and shoulders, one hand up at the switch: 'soldier', 'post', 'woman', 'child', 'baker'. (x, y) = chin, s = 1: head 44 px high. Warm light from behind, so only edges and eyes"""
    L = Layer(); X = lambda a: x + a * s; Y = lambda b: y - b * s; E = lambda a, b, r, q: L.ell(X(a), Y(b), r * s, q * s); P_ = lambda *p: L.poly([(X(a), Y(b)) for a, b in p]); coat = dict(soldier='leaf', post='jean', woman='plum', child='red', baker='paper')[kind]; hair = dict(soldier='near', post='wood', woman='near', child='wood', baker='wood')[kind]
    body = P_((-40, -26), (-13, -5), (13, -5), (40, -26), (48, -120), (-48, -120)); L.put(body, coat, .34); L.add(body & ~sh(body, 3, 3), .30); L.add(body & ~sh(body, -3, 3), .22); L.put(P_((-8, 4), (8, 4), (10, -10), (-10, -10)), 'skin', .22); L.put(P_((-14, -4), (0, -18), (14, -4), (20, -12), (0, -30), (-20, -12)), coat, .46)
    if kind in ('soldier', 'post'): [L.put(E(0, -34 - 14 * i, 1.8, 1.8), 'glow', .7) for i in range(4)]
    if kind == 'soldier': [L.put(P_((d * 26, -18), (d * 41, -26), (d * 41, -31), (d * 25, -23)), 'glow', .52) for d in (-1, 1)]
    hd = E(0, 21, 16, 21); L.put(hd, 'skin', .50); L.add(hd & ~sh(hd, 2, 1), .30); L.add(hd & ~sh(hd, -2, 1), .20); L.add(E(0, 6, 11, 6) & hd, -.05)
    for d in (-1, 1): L.put(E(d * 6.4 + look * .4, 21, 3.4, 2.5), 'white', .80); L.put(E(d * 6.4 + look, 21, 1.9, 2.2), 'near', .12); L.put(P_((d * 2.6, 27), (d * 10, 28), (d * 10.5, 26.2), (d * 3, 25)), hair, .2)
    L.put(P_((-1.4 + look * .5, 20), (1.6 + look * .5, 20), (3 + look * .5, 12.5), (-1.6 + look * .5, 12.5)), 'skin', .27); L.put(P_((-5, 7.4), (5, 7.4), (4, 5.8), (-4, 5.8)), 'skin', .12)
    if kind == 'post': k = P_((-18, 32), (18, 32), (22, 46), (-22, 46)); L.put(k, 'jean', .40); L.add(k & ~sh(k, 0, 3), .2); L.put(P_((-19, 33), (19, 33), (13, 27), (-13, 27)), 'near', .22); L.put(E(0, 39, 4, 4), 'glow', .66)
    elif kind == 'soldier': k = P_((-20, 31), (20, 33), (15, 47), (-14, 44)); L.put(k, 'leaf', .40); L.add(k & ~sh(k, 0, 3), .2); L.put(E(8, 39, 2.6, 2.6), 'glow', .7)
    elif kind == 'woman': k = (E(0, 30, 18.5, 17) | E(-13, 17, 6, 14) | E(13, 17, 6, 14)) & ~E(0, 17, 12.5, 15.5); L.put(k, hair, .30); L.add(k & ~sh(k, 2, 2), .25); L.put(E(0, 48, 8, 6), hair, .34)
    else: k = (E(0, 31, 18, 13)) & ~P_((-14, 28), (14, 29), (14, 10), (-14, 10)); L.put(k, hair, .32); L.add(k & ~sh(k, 2, 2), .25)
    if hand:
        d = hand; a = L.line([(X(d * 38), Y(-44)), (X(d * 62), Y(-24)), (X(d * 58), Y(20))], round(17 * s)); L.put(a, coat, .36); L.add(a & ~sh(a, 2, 1), .26); c = E(d * 58, 27, 8, 9); L.put(c, 'skin', .46); L.add(c & ~sh(c, 2, 1), .24)
        for i in range(4): f = L.line([(X(d * 58 - 6 + 4 * i), Y(30)), (X(d * 58 - 7 + 4.4 * i), Y(43 - abs(i - 1.4) * 2))], max(2, round(4 * s))); L.put(f, 'skin', .46 + .06 * (i % 2))
    return wren.ink(L) if hasattr(wren, 'ink') else L
def window(img, rect, on, person=None, wipe=None, t=0., outline=0.):   # rect (x, y, w, h); on 0..1 light in the room; wipe = HxW 0..1, where the paint is gone (None: all of it); outline 0..1: only the thin edge of a person
    x, y, w, h = rect; g = pane(*rect); q = np.clip(1.25 - np.hypot((XX - x - w * .5) / (w * .8), (YY - y - h * .15) / (h * .95)), .22, 1); room = V.to_srgb(np.array((1.25, .82, .36)) * (q * on * (1 + .015 * np.sin(t * 19)))[..., None] + .004)
    if person is not None:
        k = seen(person); lay_ = compose([(person, 0, 0, .8 + .5 * on)]); room = np.where((k & (outline >= 1))[..., None], lay_, room)
        if 0 < outline < 1: e = np.minimum(1, 1.8 * V.soft(k & ~(sh(k, 2, 0) & sh(k, -2, 0) & sh(k, 0, 2) & sh(k, 0, -2)), .7)); room = (room * (1 - (.95 * outline * e)[..., None]) + np.array((70, 26, 8)) * (.9 * outline * e)[..., None]).astype(np.uint8) if outline < .6 else (room + (lay_.astype(float) - room) * (k * (outline - .6) / .4)[..., None]).astype(np.uint8)
    if wipe is not None: p = np.array((9, 11, 19)) + (blobs((H, W), 14, 5, 2)[..., None] * 3); room = (room * wipe[..., None] + p * (1 - wipe[..., None])).clip(0, 255).astype(np.uint8)
    img = np.where(g[..., None], room, img); bar = g & ((np.abs(XX - x - w / 2) < 3.5) & (YY < y + h * (.30 if person is not None and wipe is None else 1)) | (np.abs(YY - y - h * .30) < 3.5)); rim = pane(x - 9, y - 9, w + 18, h + 18) & ~g; sill = pane(x - 16, y + h + 7, w + 32, 11)
    c = np.array((104, 82, 66)) * (.45 + .55 * on); img = np.where((rim | bar)[..., None], c * (1 - .35 * ((XX + YY).astype(int) % 7 == 0))[..., None], img); hi = (rim & ~sh(rim, 1, 1)) | (sill & ~sh(sill, 0, 2)); img = np.where(sill[..., None], np.array((150, 146, 136)) * (.4 + .35 * on), img); return np.where(hi[..., None], np.minimum(255, img * 1.4), img).astype(np.uint8)
def plaster(rects, night=.42):   # the wall round lit windows: [(rect, on)]
    img = compose([(_wall(), 0, 0, np.full((H, W), night))]).astype(float); a = np.zeros((H, W))
    for (x, y, w, h), on in rects: d = np.hypot(np.maximum(np.abs(XX - x - w / 2) - w / 2, 0), np.maximum(np.abs(YY - y - h / 2) - h / 2, 0)); a += on * np.exp(-d / 34) * 1.3
    return (img * (np.array((.70, .84, 1.05)) + a[..., None] * np.array((1.9, 1.25, .6)))).clip(0, 255).astype(np.uint8)
def c10_first(t, T, c):   # the light behind the paint; a hand wipes it free from the inside
    u = t / T; on = float(u > .10) * (1 if u > .13 or int(t * 30) % 3 else .3); R = (152, 34, 188, 168); V.begin(); path = [(182, 78), (302, 62), (186, 106), (308, 104), (190, 142), (306, 150), (200, 182), (312, 184), (250, 120)]; v = np.clip((u - .20) / .66, 0, .999) * (len(path) - 1); v = int(v) + ease(v % 1); n = int(v)
    wp = np.zeros((H, W), np.float32); sr = blobs((H, W), 3, 5, 2) * 5; hx, hy = path[0]
    for i in range(min(n + 1, len(path) - 1)):
        (a, b), (p, q) = path[i], path[i + 1]; f = min(1, v - i); s_ = np.clip(((XX - a) * (p - a) + (YY - b) * (q - b)) / ((p - a) ** 2 + (q - b) ** 2), 0, f); d = np.hypot(XX - a - (p - a) * s_, YY - b - (q - b) * s_); wp = np.maximum(wp, np.clip((23 + sr - d) / 5, 0, 1)); hx, hy = a + (p - a) * f, b + (q - b) * f
    wp = np.maximum(wp * (.90 + .10 * (np.sin(XX * .25 + YY * .8) > -.4)), .035); L = Layer()
    if u > .17: s_ = 1.35; a = L.line([(hx + 74, hy + 150), (hx + 10, hy + 18)], 34); L.put(a, 'jean', .30); L.add(a & ~sh(a, 3, 1), .2); k = L.ell(hx, hy, 17 * s_, 14 * s_); L.put(k, 'wood2', .40); L.add(k & ~sh(k, 2, 2), .3); L.add(blobs(L.m.shape, 9, 6, 2) * 9 * k > 6, -.14); [L.put(L.line([(hx - 14 + 8 * i, hy - 6), (hx - 16 + 9 * i, hy - 25 + 3 * abs(i - 1.5))], 8), 'skin', .40 - .05 * (i % 2)) for i in range(4)]
    L = wren.ink(L); img = window(plaster([(R, on * (.10 + .9 * float(wp[34:202, 152:340].mean())))]), R, on, L, wp, t, 1.); return V.grade(img)
FOUR = (24, 118, 205, 318)   # where the four shadows of him point
def round_(t, on, stage, bite=1., hatpos=None, li=1., la=60):   # him from above, the shadows round him like the hands of a clock
    X, Y = 240, 128; k = np.zeros((H, W), np.float32); w = max(1., sum(on)); sp = front(stage, la, 62, 13, z=1.12, bite=bite); g = np.zeros((H, W), np.float32)
    for a, o in zip(FOUR, on):
        if o <= 0: continue
        r = np.radians(a); lx, ly = X - 330 * np.cos(r), Y + 230 * np.sin(r); m = V.soft(onground(sp, X + 34 * np.cos(r), Y - 20 * np.sin(r), a, 1.18, .95), 1.); k = np.maximum(k, m * o); g += o
    br = hatpos if hatpos is not None else 0.
    img = floor(X, Y, t, li=.34 + .36 * w ** .5 * li if sum(on) else .12, reach=420, shade=np.maximum(k, br) if hatpos is not None else k, amb=.09); L = lying(X, Y); q = seen(L); img = darken(img, sh(q, 0, 4) & ~q, .6, 2.); return lay(img, L, .45 + .15 * min(3, sum(on)))
def c10_four(t, T, c): u = t / T; V.begin(); return V.grade(round_(t, [float(u > p) for p in (0., .10, .34, .56)], 3))
def c10_out(t, T, c):   # the school door flies open, he falls out; then from above: dark, and no shadow at all
    u = t / T
    if u < .40:
        v = u / .40; a = float(np.clip((v - .13) / .12, 0, 1)); f = 1 if v < .3 else 0; V.begin(); X = 190 + 74 * ease(a); P_ = B.mix(dead(B.P(6, 6, 22, 0, 0, (-10, 0, -8), (12, 3, 0), nh=(-10, 10), fh=(18, 2)), 1, 3), dead(B.COWER, 1, 3), a)
        if v > .55: P_ = B.mix(P_, dead(B.PANT, 1, 3), ease((v - .55) / .25))
        L = figures((X, LINE + 3 - 9 * np.sin(np.pi * a), 1, P_, 'scared', 1.15), li=1.0) if v > .12 else None; cam = 1240; img = street(cam, t, None, L, None, on=lambda n: 0., night=.42)
        if v > .06: d = pane(148, 92, 42, 104); img = np.where(d[..., None], (4, 6, 12), img).astype(np.uint8); w = 30 if v > .1 else 14; q = pane(148 - w, 90, w, 108); img = np.where(q[..., None], (np.array((52, 60, 74)) * (.8 + .2 * ((XX.astype(int) - 118) % 8 > 0))[..., None]), img).astype(np.uint8)
        r = np.random.default_rng(3); k = v - .06
        if 0 < k < .5: d = sum(np.exp(-(((XX - 150 - r.uniform(-40, 120) * k * 2) / (12 + 60 * k)) ** 2 + ((YY - 196 + r.uniform(0, 60) * k) / (7 + 30 * k)) ** 2)) for _ in range(7)); img = (img + np.minimum(d, 1)[..., None] * np.array((60, 70, 86)) * (1 - 2 * k)).clip(0, 255).astype(np.uint8)
        return img if v > .1 or v < .05 else np.roll(img, 3, 1)
    V.begin(); v = (u - .4) / .6; img = floor(150, -40, t, cam=(0, 0), li=.05, amb=.34, reach=500, zoom=1. + .05 * v); img = darken(img, V.soft(np.hypot((XX - 240) / 190, (YY - 135) / 110) > 1, 26.), .55 * v, 0) if v > 0 else img; L = lying(240, 128 + round(1.0 * np.sin(t * 2.2))); q = seen(L); return V.grade(lay(img, L, .62))
W1, W2 = (36, 40, 174, 176), (272, 40, 174, 176)
def c10_seen(t, T, c):   # an outline, where nobody stood; a face in the second
    u = t / T; d = c.on(45) / T if False else .52; V.begin(); on = 1.; o1 = float(np.clip((u - .12) / .34, 0, 1)); on2 = float(u > d); a = someone('soldier', 118, 142 + round(np.sin(t * 1.6)), 1.35, 0, 1); b = someone('post', 354, 144 + round(np.sin(t * 1.5 + 1)), 1.35, 0, -1); img = plaster([(W1, on), (W2, on2)]); img = window(img, W1, on, a, None, t, o1)
    img = window(img, W2, on2, b, None if on2 else np.full((H, W), .0), t, float(np.clip((u - d - .06) / .18, 0, 1))); z = 1 + .05 * u; return V.grade(_zoom(img, z, 300, 120))
def _zoom(img, z, x, y): a = np.clip(np.round((YY - y) / z + y).astype(int), 0, H - 1); b = np.clip(np.round((XX - x) / z + x).astype(int), 0, W - 1); return img[a, b]
@lru_cache(1)
def rows():   # every window of the street in the order in which it comes on: near ones first, in clicks
    AV.tex(); o = []
    for sd in (-1, 1):
        for rd in range(4):
            for k in range(len(AV.WIN)):
                z = rd * AV.LEN_ + (AV.WIN[k][0] + 18) / AV.M_ - (17.3 if sd > 0 else 0)
                if 1.5 < z < 95: o.append((z, sd, k + 1000 * rd, (k * 37 + rd * 11 + sd * 5) % 100 / 100))
    return sorted(o)
DARK = lambda: min((o for o in rows() if o[1] == 1 and 9 < o[0] < 15 and AV.WIN[o[2] % 1000][1] > AV.HT - 140), key=lambda o: abs(o[0] - 11))   # her window
def lights(f):   # f(z, rnd) -> 0..1
    o = {-1: {}, 1: {}}; dk = DARK()
    for z, sd, k, r in rows():
        v = f(z, r)
        if v > 0 and (sd, k) != (dk[1], dk[2]): o[sd][k] = v
    return o
def c10_town(t, T, c):   # from the stones up, over the whole street
    u = t / T; g = ease(np.clip(u / .9, 0, 1)); V.begin(); front_ = 3 + 95 * np.clip(u / .62, 0, 1) ** 1.6; on = lights(lambda z, r: float(z + 9 * r < front_ + 6)); return V.grade(AV.view((0, .7 + 4.6 * g, .5 - 1.5 * g, 186 - 96 * g, 250.), t, [], on, amb=.24))
def c10_pick(t, T, c):   # from shadow to shadow, unhurried; with every one, all of them lose a piece
    u = t / T; b = sum(.34 * float(np.clip((u - p) / .07, 0, 1)) for p in (.16, .46, .76)); V.begin(); k = [0, .16, .30, .46, .60, .76, 1]; tg = [(430, -70), (330, 62), (330, 62), (150, 74), (150, 74), (176, 196), (176, 196)]; i = min(5, int(np.searchsorted(k, u, 'right')) - 1); f = ease((u - k[i]) / (k[i + 1] - k[i])); x, y = (np.array(tg[i]) * (1 - f) + np.array(tg[i + 1]) * f)
    dip = max(np.exp(-((u - p - .03) / .05) ** 2) for p in (.16, .46, .76)); h_ = V.soft(hatshade(x, y - 34 + 16 * dip, 1.05, .14 * np.sin(u * 14) - .25 * dip, (240, -170)), 1.4); return V.grade(round_(t, [1, 1, 1, 1], 4 if b > 0 else 3, min(1., b), h_))
def c10_down(t, T, c):   # his face on the stones; the windows are far away now, and somebody puts a lamp down beside his head
    u = t / T; g = go(t, .12 * T, .42 * T) - .9 * go(t, .52 * T, .92 * T); on = float(u > .40); V.begin(); lx, ly = 246, 58; img = floor(lx, ly, t, li=.22 + .95 * on, reach=250, amb=.10, shade=V.soft(last_piece(356, 236, .92), 1.) * on); L = fear(t, 7 if u > .2 else 0, 1., None, x=-134, y=2); q = seen(L); img = lay(darken(img, sh(q, 8, 5) & ~q, .55, 3.), L, lit(250, 30, 420, .32 + .22 * on, .62 + .5 * on))
    y = round(-60 + 118 * go(t, .12 * T, .42 * T)); img = handlamp(img, lx, y, on, t, .42)
    if u < .98: img = lay(img, claw(lx + 20, (y if u < .5 else 58 - 170 * go(t, .52 * T, .92 * T)) - 70, 1.7, 236, .75 - .5 * go(t, .46 * T, .56 * T), .8, arm=(lx + 110, y - 300), light=(-.5, -.6)), .5 + .5 * on)
    return V.grade(img)
def c12_out(t, T, c):   # from the far end towards us
    u = t / T; V.begin(); lim = 100 * (1 - np.clip(u / .80, 0, 1)) ** 1.5; on = lights(lambda z, r: float(z + 7 * r < lim + 2)); img = AV.view((0, 5.3, -1., 90, 250.), t, [(0., 1.0, 4.6, .9)] if u < .86 else [], on, amb=.20); return V.grade(AV.bulb(img, (0, 5.3, -1., 90, 250.), 0., .3, 4.6, .8, t, 3) if u < .86 else img)
def c12_end(t, T, c):   # the street from above, dark; a chain across it comes slowly to rest. Room for two videos
    V.begin(); img = AV.view((0, 5.3 + .3 * np.sin(t * .1), -1., 90, 250.), t, [], None, amb=.46); a = 26 * np.exp(-t / 5.) * np.sin(t * 2.1) + 1.5 * np.sin(t * .7); L = Layer(); [L.put(L.rect(x - 7, 196, 14, 90), 'metal', .30) or L.add(L.rect(x - 7, 196, 3, 90), .16) for x in (40, 440)]
    for i in range(41):
        v = i / 40; s_ = 1 - (2 * v - 1) ** 2; x, y = 40 + 400 * v + a * .5 * s_, 204 + 34 * s_ + a * .22 * s_ * np.sin(v * 9 + t); k = L.ell(x, y, 5.5, 2.6) & ~L.ell(x, y, 3.2, 1) if i % 2 else L.ell(x, y, 5, 1.6); L.put(k, 'white', .74 if i % 2 else .5)
    return V.grade(lay(darken(img, sh(seen(L), 0, 5), .5, 2.), L, .95))
