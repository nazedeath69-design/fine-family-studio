# The shots of Whistler Part 3. Light, road and car come from car.py. The Whistler is only ever a shadow; Wren's own shadow stays whole (the film needs it)
from car import *
import face as F, wren
from two import paste
spring = A.spring; PUSH = A.PUSH
def sketch(fn, q=2):   # limbs in screen pixels -> mask
    im = Image.new('L', (W * q, H * q)); d0 = ImageDraw.Draw(im)
    class D:
        def polygon(_, P, fill): d0.polygon([(x * q, y * q) for x, y in P], fill=fill)
        def ellipse(_, b, fill): d0.ellipse([v * q for v in b], fill=fill)
    fn(D()); return np.array(im.resize((W, H), Image.BOX)) > 110
@lru_cache(64)
def _front_him(spread, curl):   # the Whistler from the front, only as a shadow: hat far too wide, thin, arms down to the ground. Row 0 = feet
    q = 3; w, h = 300, 330; im = Image.new('L', (w * q, h * q)); d0 = ImageDraw.Draw(im)
    class D:
        def polygon(_, P, fill): d0.polygon([((150 + x) * q, (h - y) * q) for x, y in P], fill=fill)
        def ellipse(_, b, fill): d0.ellipse([(150 + b[0]) * q, (h - b[3]) * q, (150 + b[2]) * q, (h - b[1]) * q], fill=fill)
    d = D(); d.polygon([(-20, 196), (20, 196), (22, 120), (15, 96), (9, 112), (3, 88), (-4, 110), (-11, 92), (-20, 116)], 255)
    for x in (-1, 1): S._limb(d, [(x * 9, 122), (x * 13, 62), (x * 9, 4)], (8, 6, 4)); S._limb(d, [(x * 9, 4), (x * 20, 2)], (4, 2.5)); wr = np.array((x * (34 + 46 * spread), 78 + 6 * spread)); el = np.array((x * (40 + 14 * spread), 138.)); S._limb(d, [(x * 18, 190), el, wr], (8, 5.5, 4)); v = wr - el; S._hand(d, wr, np.degrees(np.arctan2(v[1], v[0])), curl, 1.1, 46)
    S._limb(d, [(-20, 190), (20, 190)], (9, 9)); S._limb(d, [(0, 190), (3, 222)], (7, 6)); d.ellipse((-10, 214, 16, 252), 255); d.polygon([(-66, 236), (-50, 243), (-26, 250), (30, 252), (54, 246), (74, 236), (66, 235), (58, 239), (48, 234), (36, 241), (-30, 240), (-40, 234), (-50, 238), (-58, 232)], 255); d.polygon([(-21, 248), (-17, 276), (-6, 284), (5, 279), (16, 286), (24, 274), (27, 249)], 255)
    return np.array(im.resize((w, h), Image.BOX))[::-1][:290] > 110
def lying(m, cam, z0, zl, w, x0=0., p=.55, lean=0.):   # a silhouette (row 0 = feet) lies on the road: feet at z0, zl metres long
    X, Zg = R.ground(*cam.key()); k = (Zg - z0) / zl; i = np.floor(np.clip(k, 0, 2) ** p * m.shape[0]).astype(int); j = np.floor((X - x0 - lean * k) / w * m.shape[1] + m.shape[1] / 2).astype(int); q = (k >= 0) & (i < m.shape[0]) & (j >= 0) & (j < m.shape[1]) & (YY > cam.hor + 1); o = np.zeros((H, W), bool); o[q] = m[i[q], j[q]]; return o
def him_(cam, z0, zl, w=3.2, x0=0., spread=0., curl=0.): return lying(_front_him(round(spread * 12) / 12, round(curl * 10) / 10), cam, z0, zl, w, x0)
@lru_cache(8)
def _runner(i):   # his running outline, seen along the road; row 0 = the lowest foot
    m = A._spr(1.6, 200 + i, 'scared')[0] > 0; ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0)); c = 135; w = max(c - xs[0], xs[-1] - c) + 1; return m[ys[0]:ys[-1] + 1, c - w:c + w][::-1]
# ================================================================ the shots
def sitting(cx, y, s, up_, t):   # the Whistler behind the wheel: hat far too wide, long face, shoulders, fingers round the wheel. y = lower edge of the glass
    X = lambda v: cx + v * s; Y = lambda v: y + (1 - up_) * .5 * s - v * s; L = lambda d, P, w: S._limb(d, [(X(a), Y(b)) for a, b in P], [q * s for q in w]); sw = .008 * np.sin(t * 3)
    def go_(d):
        L(d, [(-.24, .02), (-.17, .11), (0, .14), (.17, .11), (.24, .02)], (.07, .06, .06, .06, .07)); L(d, [(0, .12), (sw, .22)], (.05, .045)); L(d, [(sw, .28), (sw + .01, .205), (sw + .015, .165)], (.072, .055, .02))
        d.polygon([(X(a + sw), Y(b)) for a, b in ((-.36, .245), (-.25, .295), (-.12, .325), (.12, .325), (.25, .30), (.37, .25), (.31, .262), (.24, .272), (.12, .288), (-.12, .286), (-.22, .268), (-.29, .262))], fill=255); d.polygon([(X(a + sw), Y(b)) for a, b in ((-.125, .31), (-.105, .40), (-.04, .432), (.01, .415), (.06, .438), (.11, .395), (.13, .31))], fill=255)
        for q in (-1, 1): L(d, [(q * .24, .03), (q * .27, -.02), (q * .13, .05)], (.05, .035, .025)); [L(d, [(q * .13, .05), (q * (.10 - .022 * k), .105 - .012 * k), (q * (.07 - .022 * k), .07 - .012 * k)], (.012, .011, .006)) for k in range(4)]
    return sketch(go_, 3)
def close_(t, T, z, look, fear, turn, him=0., sh_=(0, 0), on=1.):   # the first picture, and the answer: his face, and beside him the car with nobody in it. z = how far away it is
    cam = Cam(136, 1.5); s = FO / z; x = (206 + 4 * (him > 0) - 135) * z / FO; sx, sy = cam.at(x, z); m = sitting(sx + .03 * s, sy - .90 * s, s, him, t) if him > 0 else None
    bg = front(leaf(along(t, cam, beams(cam, [(x, z, on)])), t, 6), x, z, cam, on, t=t, him=m, bob=round(.7 * np.sin(t * 38))); return paste(bg, A.act(A.scared(t, (1.0, -66, 62), look, fear, 60, 236, .97, turn=turn), sh_, (0, -.5 * sh_[1])))   # the engine runs: it trembles
ROLL = .55                                                        # open: it jerks towards him
def open_(t, T):   # the headlights have just come on, right beside him; and it is moving
    j = go(t, .22, .34); u = t / T; k = go(u, ROLL, ROLL + .10); return close_(t, T, 3.95 - .30 * u - .80 * k, 3 + 4 * j, .8 + .2 * j, 2 + 3 * j, sh_=(-5 * j + 2 * spring(t, .30) - 4 * k + 3 * spring(t, (ROLL + .06) * T), 2 * j + 2 * k), on=.88 + .12 * go(t, 0, .25))
def driver(t, T):   # through the windscreen: the belt pulls tight around nobody, the wheel turns, towards him
    u = t / T; z = 1.75 + .12 * u; ox, oy = 206 - 135 / z, 112; b = go(u, .10, .26); br = b * (.5 + .5 * np.sin(t * 9)); q = 2; im = Image.new('RGB', (W * q, H * q), (26, 40, 50)); d = ImageDraw.Draw(im); C = lambda p: ((p[0] - ox) * z * q, (p[1] - oy) * z * q); P = lambda c, *p: d.polygon([C(a) for a in p], fill=c); Ln = lambda p, c, w: d.line([C(a) for a in p], fill=c, width=max(1, round(w * z * q)), joint='curve'); O = lambda x, y, r, c, w: d.ellipse([*C((x - r, y - r)), *C((x + r, y + r))], outline=c, width=round(w * z * q))
    P((13, 21, 30), (110, 60), (300, 60), (300, 165), (110, 165)); x = 206; dent = 5 * b   # the seat gives way under nobody
    P((56, 47, 38), (x - 46, 338), (x + 46, 338), (x + 40, 172), (x + 30, 160), (x - 30, 160), (x - 40, 172)); P((98, 82, 62), (x - 38, 332), (x + 38, 332), (x + 33, 176), (x + 25, 166), (x - 25, 166), (x - 33, 176))
    for i in (-18, 0, 18): Ln([(x + i, 330), (x + i * (.9 - .02 * dent), 240), (x + i * .9, 178)], (58, 48, 38), 1.6)
    P((56, 47, 38), (x - 20, 156 + dent), (x + 20, 156 + dent), (x + 17, 122 + dent), (x - 17, 122 + dent)); P((98, 82, 62), (x - 16, 152 + dent), (x + 16, 152 + dent), (x + 14, 127 + dent), (x - 14, 127 + dent)); [Ln([(x + s, 156 + dent), (x + s, 165)], (128, 134, 138), 2) for s in (-9, 9)]
    k = np.linspace(0, 1, 24); f = (3 + 17 * b + 4 * br) * np.sin(np.pi * k); p = [(x + 42 - 74 * a - .3 * e, 160 + 128 * a - .55 * e) for a, e in zip(k, f)]; Ln(p, (16, 18, 22), 11); Ln(p, (156, 162, 156), 7); Ln([(a, c - 2) for a, c in p], (204, 206, 196), 1); p = [(x - 34 + 76 * a, 290 - 2 * a - .5 * e) for a, e in zip(k, f)]; Ln(p, (16, 18, 22), 11); Ln(p, (156, 162, 156), 7); P((120, 88, 40), (x - 42, 280), (x - 28, 280), (x - 28, 298), (x - 42, 298))
    a = np.radians(4 - 118 * go(u, .30, .72) + 5 * np.sin(t * 24) * go(u, .3, .4)); w = x, 300; O(*w, 42, (12, 14, 18), 9); O(*w, 40, (74, 82, 88), 2.4)
    for g in (a, a + 2.1, a - 2.1): Ln([w, (w[0] + 34 * np.cos(g), w[1] - 34 * np.sin(g))], (44, 50, 56), 7)
    d.ellipse([*C((w[0] - 11, w[1] - 11)), *C((w[0] + 11, w[1] + 11))], fill=(60, 68, 74)); a0 = np.asarray(im.resize((W, H), Image.BOX), np.float32); grey = a0.mean(2) / 255; lx = 40 + 150 * go(u, .2, .9); n = V.normals(V.soft(grey, 1.2) + .05 * blobs((H, W), 41, 5) * (grey > .12), 7.); worn = 1 - .10 * (blobs((H, W), 42, 22) > .35) - .16 * (streaks((H, W), 43, 3, 12, keep=.9) != 0)   # cracked, worn leather
    o = a0 * (.42 + .72 * np.clip(1.2 - np.hypot(XX - 135, YY - 250) / 260, 0, 1) * V.facing(n, lx, 430., 120.))[..., None] * worn[..., None]; o = np.clip(o, 0, 255).astype(np.uint8); o = V.air(o, V.shine(n, lx, 420., np.full((H, W), .42, np.float32), .10) * .5 * (grey > .1)); r = np.clip(1 - np.abs(XX - 30 - 260 * u - (H - YY) * .35) / 26, 0, 1) * .10; return V.air(o, r, np.array((.55, .75, 1.), np.float32))   # the dashboard glows from below; trees slide over the glass
def way_(t): g = max(0., t - PUSH); return 300. * (g - .11 * (1 - np.exp(-g / .11)))
def dash(t, T):   # it rolls; he starts back, sinks over the rear foot, and is off, and it comes after him
    w = way_(t); dn = go(t, 0, .11); fw = go(t, PUSH, PUSH + .10); p = B.mix(B.mix(A.startled(B.STAND, 9, 0), B.COIL, dn), B.run(A.K0 + w / (11.5 * Z), 27 - 10 * go(t, PUSH + .1, PUSH + .8)), fw); hx = 78 + 95 * t - w + 235 * max(0., t - .30) - 26 * go(t, .3, 1.4)
    return view(t, w + 60, (196, Z, B.key(1, p), 'scared' if t < PUSH - .03 else 'alone'), hx, fx=lambda i: dust(i, t, PUSH + .02, 182, -1))
def dust(img, t, t0, x, side=1, n=26, seed=3, y=341, up_=1., a_=.16):   # dry grit and dust thrown up by a foot or a tyre
    r = np.random.default_rng(seed); u = t - t0
    if not 0 < u < .75: return img
    a = np.zeros((H, W), np.float32)
    for i in range(n): b, s = r.uniform(.05, 1.0), r.uniform(20, 95) * up_; px, py = x + side * np.cos(b) * s * (1 - np.exp(-3 * u)), y - 2 - np.sin(b) * s * .7 * (1 - np.exp(-3 * u)); a = np.maximum(a, np.clip(1.1 - np.hypot(XX - px, YY - py) / (3 + 16 * u), 0, 1) * r.uniform(.4, 1))
    return V.air(img, a_ * V.soft(a, 2.) * (1 - u / .75), np.array((.9, .86, .78), np.float32))
GAIN = .55
def flee(t, T):   # it is faster than he is
    u = t / T; w = 300 * t + 330; k = w / (11.5 * Z); hx = 80 + 58 * go(u, .02, .98) + 2.5 * np.sin(t * 9); back = GAIN - .12 < u < GAIN + .12; return view(t, w, (196, Z, B.key(1, B.run(k, 18 + 3 * u)), 'scared' if back else 'look'), hx, fx=lambda i: dust(i, t, .30 * int(t / .30), 180, -1, 12, int(t / .30)))
def longer(t, T):   # its light behind him: his shadow runs ahead of him, and grows, until it has no end
    g = go(t / T, .0, .95); cam = Cam(120, 1.35); off = 4.4 * t; i = int(t * 11) % 6; m = lying(_runner(i), cam, 1.0 + .05 * (i % 3), 2.6 + 15 * g ** 2, .95 * _runner(i).shape[1] / 112 * (1 + .5 * g), .06 * np.sin(t * 17), 1.25, .3 * np.sin(t * 2)); return leaf(along(t, cam, None, m, .62 + .38 * g, off), t, 6, a=.9)
WAIT = .30                                                        # waiting: the hat, where his shadow ends
def waiting(t, T):   # he stops dead. Where his shadow ends, another one begins; it opens its arms
    u = t / T; cam = Cam(120, 2.6); k = go(u, WAIT - .10, WAIT + .06); q = go(u, WAIT + .16, .97); m = R.mine(cam, 0., 1.35, 4.2, t=t) | (him_(cam, 6.6 - 1.7 * q, .5 + 10. * k, 3.6 + .7 * q, 0., q, .3 * q) if k > .02 else False)
    return back_(leaf(along(t, cam, None, m, 1.), t), t, x=135, drop=34 + round(3 * spring(t, .02)), dim=.6)
NEARLY = .80                                                      # catch: the fingers are round it
def catch(t, T):   # straight down on the road: the shadow of his woollen hat, and long fingers that come for it
    u = t / T; g = go(u, .02, NEARLY); s = 74.; X, Zg = (XX - 135) / s, (H - YY) / s; o, _, nx, ny = grit(X * .55 + 6, Zg * .55 + 1.4); o = .22 * o + .78 * np.array((76, 84, 94)); a = np.clip(1.18 - np.hypot((XX - 135) / 300, (YY - 230) / 400), 0, 1) ** .8
    m = np.zeros((H, W), bool); w = 3 * np.sin(t * 31); m |= (np.hypot((XX - 135 - w) / 58, (YY - 318) / 70) < 1) | ((np.abs(XX - 135 - w) < 50 - .0 * YY) & (YY > 350) & (np.hypot((XX - 135 - w) / 90, (YY - 470) / 90) < 1)) | (np.hypot((XX - 135) / 108, (YY - 500) / 96) < 1) | (np.hypot((XX - 135 - w) / 11, (YY - 246) / 11) < 1)   # head, shoulders
    wr = np.array((200. - 40 * g, 10 + 160 * g)); el = np.array((262. - 10 * g, -110.)); m2 = sketch(lambda d: (S._limb(d, [el, wr], (24, 13)), S._hand(d, wr, 90 + 14 * (1 - g) + 3 * np.sin(t * 7), -.02 + .55 * go(u, .45, NEARLY) + .04 * np.sin(t * 11), 1.35, 150))); wr2 = np.array((40. + 30 * g, -30 + 150 * go(u, .30, .95))); m2 |= sketch(lambda d: (S._limb(d, [(-10, -150), wr2], (22, 12)), S._hand(d, wr2, 70, .10 + .3 * go(u, .6, .95), 1.2, 118)))
    dk = np.maximum(V.soft(m, 1.6) * .84, V.soft(m2, 1.1) * .95); L = np.floor(np.clip(a * np.clip(1 + .25 * ny, .4, 1.7) * (1 - dk), 0, 1) * 10 + (BAYER - .5) * .9) / 10; return np.clip(o * (.10 + 1.45 * L)[..., None] * np.array((1.1, 1., .82)) + np.array((5, 9, 17)), 0, 255).astype(np.uint8)
TURN = .36                                                        # back: he has turned round and runs at it
def back(t, T):   # he turns on the spot, sinks, and runs straight at the lights
    u = t / T; tt = TURN * T; fw = go(t, tt, tt + .10); d = -1 if t > tt - .10 else 1; g = max(0., t - tt); w = 290 * (g - .10 * (1 - np.exp(-g / .10))); x = 216 - .30 * w
    if d > 0: p = A.startled(B.add(B.STAND, shrug=np.sin(t * 9)), t, 0., .8); p = B.mix(p, B.COIL, .5 * go(t, tt - .22, tt - .10))
    else: p = B.mix(B.COIL, B.run(A.K0 + w / (11.5 * Z), 24), fw)
    return view(t, 900 - .70 * w, (x, Z, B.key(d, p), 'scared' if d > 0 else 'alone'), 40 + .13 * w + 10 * np.sin(u * 3), fx=lambda i: dust(i, t, tt + .02, x + 8, 1))
def _dash(on, turn):   # the light switch on the dashboard, very close: cracked plastic, a worn metal knob
    im = Image.new('RGB', (W, H), (40, 70, 78)); d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 96], fill=(18, 22, 28)); d.rectangle([0, 96, W, 112], fill=(84, 126, 128)); d.rectangle([34, 150, 236, 330], fill=(20, 22, 26)); d.rectangle([38, 154, 232, 326], fill=(50, 54, 60)); c, y = 135, 240; d.ellipse([c - 62, y - 62, c + 62, y + 62], fill=(18, 20, 24)); d.ellipse([c - 56, y - 56, c + 56, y + 56], fill=(120, 126, 130)); d.ellipse([c - 48, y - 48, c + 48, y + 48], fill=(74, 80, 86)); a = np.radians(-90 + turn); v = np.array((np.cos(a), np.sin(a))); n = np.array((-v[1], v[0]))
    for i in range(36): e = np.radians(turn + i * 10); d.line([(c + 50 * np.cos(e), y + 50 * np.sin(e)), (c + 56 * np.cos(e), y + 56 * np.sin(e))], fill=(66, 72, 78), width=2)
    d.polygon([tuple(np.array((c, y)) + p) for p in (v * 46 + n * 9, v * 46 - n * 9, -v * 40 - n * 12, -v * 40 + n * 12)], fill=(158, 164, 166)); d.line([tuple(np.array((c, y)) + v * 20), tuple(np.array((c, y)) + v * 43)], fill=(255, 226, 150) if on > .5 else (90, 60, 40), width=4); d.text((58, 160), 'OFF', font=fnt(16, True), fill=(150, 156, 150)); d.text((180, 160), 'ON', font=fnt(16, True), fill=(255, 220, 130) if on > .5 else (110, 100, 84)); o = np.asarray(im, np.float32); q = o.mean(2) / 255; n = V.normals(V.soft(q, 1.) + .05 * blobs((H, W), 31, 6) + .03 * streaks((H, W), 32, 3, 16), 6.)
    k = (.40 + .60 * on) * np.clip(1.25 - np.hypot(XX - 105, YY - 215) / 270, .22, 1.1) * V.facing(n, 90., 60., 110.) * (1 - .22 * (blobs((H, W), 33, 11) > .4)); return o * k[..., None] * np.array((1.05, .98, .82)), V.shine(n, 90., 60., np.where(np.hypot(XX - c, YY - y) < 57, .32, .5).astype(np.float32), .12) * (.35 + .65 * on)
def _arm(w, el, curl, ang, n=118): return sketch(lambda d: (S._limb(d, [el, w], (24, 13)), S._hand(d, w, np.degrees(np.arctan2(w[1] - el[1], w[0] - el[0])) + ang, curl, 1.15, n)))
def _lit(base, gl, k): o = np.clip(base * (1 - .90 * V.soft(k, .8))[..., None], 0, 255).astype(np.uint8); return V.air(o, gl * (1 - k) * .5)
GRIP = .40                                                        # switch: they are round the knob
def switch(t, T):   # nobody is in the car: long fingers of shadow spread over the switch, wait, draw back, and close on it
    u = t / T; c = go(u, GRIP - .03, GRIP + .04); g = .90 * go(u, .0, .20) - .12 * go(u, .22, .32) + .22 * go(u, GRIP - .04, GRIP); w = np.array((318. - 138 * g, 396 - 112 * g)); return _lit(*_dash(1., 42 + 3 * np.sin(t * 13) * c), _arm(w, np.array((420., 520.)), .05 + .75 * c + .07 * c * np.sin(t * 7), 6))
IN, NEED = .20, .60                                                          # again: he lifts his head behind the wheel
def again(t, T):   # the first picture. The car is empty; the crown of a hat comes up behind the wheel, while he looks the other way; and now somebody sits in it
    u = t / T; k = .42 * go(u, .07, .11) + .58 * go(u, IN - .03, IN + .02); j = go(u, IN + .02, IN + .12); n = go(u, NEED, NEED + .10); return close_(t, T, 3.0 - .15 * u - .42 * n, -5 + 12 * j, .85 + .15 * j, 4 + 2 * j, him=max(.02, k), sh_=(-4 * j - 4 * n + 2 * spring(t, (IN + .02) * T) + 3 * spring(t, (NEED + .05) * T), 3 * j + 2 * n))
HIT, WON = .28, .86                                               # slam: his hand is on it; it goes round
@lru_cache(1)
def _palm(): return wren.hand_hook()
def slam(t, T):   # no words: Wren's own hand, long fingers over it, they pull against each other, and it goes round to OFF
    u = t / T; g = go(u, 0, HIT); f = go(u, HIT + .02, HIT + .14); tug = 7 * np.sin((u - HIT) * 34) * (HIT < u < WON); q = go(u, WON - .02, WON + .06); on = 1.; turn = 42 - tug - 84 * q; o = _lit(*_dash(on, turn), _arm(np.array((310. - 124 * f + 60 * go(u, WON + .06, .98), 300 - 14 * f + 2 * tug)), np.array((420., 470.)), .15 + .6 * f, 2))
    L = _palm(); dx, dy = int(-52 + 110 * (1 - g) - 16 * q + tug), int(62 - 70 * (1 - g) + 10 * q); m, s, e = (np.zeros((H, W), a.dtype) for a in (L.m, L.s, L.e)); ys = np.arange(H) - dy + PAD; xs = np.arange(W) - dx + PAD; ok = (ys >= 0) & (ys < L.m.shape[0]); m[ok] = L.m[ys[ok]][:, np.clip(xs, 0, L.m.shape[1] - 1)]; s[ok] = L.s[ys[ok]][:, np.clip(xs, 0, L.m.shape[1] - 1)]; k = m > 0; s = s * (.50 + .45 * on) * V.body(k, 9, 90, 60, .14) + V.gloss(m, s, 9, 90, 60) * on; o = o.copy(); o[k] = RAMP[m, np.clip(np.floor(s * 8 + (BAYER - .5) * .3), 0, 7).astype(np.uint8)][k]; return o
FADE = .30                                                        # dark: the light goes, and with it everything it made
def dark(t, T):   # he stands right in front of him with open arms; the light dies, and there is only a road
    u = t / T; on = 1 - go(u, FADE, FADE + .10); cam = Cam(120, 2.6); q = go(u, .0, FADE + .05); m = R.mine(cam, 0., 1.35, 4.2, t=t) | him_(cam, 4.6 - .5 * q, 9., 4.4, 0., 1., .3 + .5 * q); img = leaf(along(t, cam, None, m, on, moon=.40 - .20 * on, sky=1.5 - .5 * on), t, v=1.4)
    return back_(img, t, x=135, drop=34 - round(3 * go(u, FADE + .1, .6)), dim=.62 - .06 * (1 - on), rim=.35 + .4 * on)
BACKS = .30                                                       # away: he is off
def away(t, T):   # nobody drives it now. He backs off from it, turns, and runs, by the light of the sky
    tt = BACKS * T; g = max(0., t - tt); w = 270 * (g - .11 * (1 - np.exp(-g / .11))); d = 1 if t > tt - .10 else -1; pant = np.sin(t * 11)
    p = B.add(B.COWER, shrug=pant, hy=pant - 5 * go(t, 0, .3)) if d < 0 else B.mix(B.COIL, B.run(A.K0 + w / (11.5 * Z), 22), go(t, tt, tt + .10))
    return view(t, w + 40, (150, Z, B.key(d, p), 'scared' if d < 0 else 'look'), 92 - w, 0., 1.32, fx=lambda i: dust(i, t, tt + .02, 140, -1, a_=.05))
# ---------------------------------------------------------------- the town
HOUSES = [(-52, 96, 118, 0), (52, 84, 156, 1), (142, 92, 128, 2), (240, 110, 168, 3)]                 # x, width, height, colour; the ground at y 330
WALL = [(46, 52, 62), (58, 48, 52), (44, 56, 58), (54, 52, 60)]; TOWN = 206                           # the row their ground lies on
def _panes(x, w, h): return [(x + w * (.22 + .5 * i) - 11, 330 - h + 26 + 46 * j, 23, 30) for j in range(int((h - 50) // 46)) for i in range(2)]
@cached
def _town():   # weathered boards, slates, every window painted over from inside
    im = Image.new('RGB', (W + 80, H), (0, 0, 0)); d = ImageDraw.Draw(im); r = np.random.default_rng(5)
    for x, w, h, c in HOUSES:
        x += 40; k = WALL[c]; top = 330 - h; d.rectangle([x, top, x + w, 330], fill=k); [d.line([(x, y), (x + w, y)], fill=tuple(int(v * .80) for v in k)) for y in range(top, 330, 5)]; [d.line([(x + a, y + 1), (x + a, y + 4)], fill=tuple(int(v * .78) for v in k)) for y in range(top, 330, 5) for a in r.integers(0, w, 2)]; d.polygon([(x - 7, top), (x + w + 7, top), (x + w * .5, top - 44)], fill=(26, 28, 38)); [d.line([(x + w * .5 - (w * .5 + 7) * q, top - 44 + 44 * q), (x + w * .5 + (w * .5 + 7) * q, top - 44 + 44 * q)], fill=(36, 40, 52)) for q in np.arange(.15, 1, .13)]; d.line([(x - 7, top), (x + w * .5, top - 44), (x + w + 7, top)], fill=(74, 88, 108), width=2); d.rectangle([x + w * .68, top - 46, x + w * .80, top - 14], fill=(30, 32, 42)); d.rectangle([x + w * .40, 288, x + w * .62, 330], fill=(22, 22, 28)); d.rectangle([x + w * .43, 292, x + w * .59, 330], fill=(40, 34, 36))
        for a, b, e, f in _panes(x, w, h):
            d.rectangle([a - 3, b - 3, a + e + 2, b + f + 3], fill=(86, 88, 92)); d.rectangle([a, b, a + e - 1, b + f], fill=(5, 5, 8))
            for i in range(5): yy = b + 2 + i * 6 + r.integers(0, 3); d.line([(a, yy), (a + e - 1, yy + r.integers(-2, 3))], fill=(18, 19, 25), width=2)
            for i in range(3): xx = a + r.integers(1, e - 1); d.line([(xx, b + f), (xx, b + f + r.integers(5, 15))], fill=(6, 6, 9), width=1 + int(r.integers(0, 2)))
    o = np.asarray(im, np.float32); q = np.where(o.any(2), 1 - .20 * (blobs(o.shape[:2], 12, 13) > .3) - .12 * np.clip((YY[:, :1] - 290) / 40, 0, 1), 1.); return (o * q[..., None]).astype(np.uint8)
def paint_(img, x, y, w, h, a):   # a lit window that somebody paints black from inside, stroke by stroke; a = 0..1
    img = img.copy(); X, Y = (XX - x) / w, (YY - y) / h; k = (X >= 0) & (X < 1) & (Y >= 0) & (Y < 1); n = 5; s = np.clip(np.floor(Y * n), 0, n - 1); e = .05 * np.sin(YY * 1.7); done = np.where(s % 2 < 1, X, 1 - X) + e < (a * n - s) * 1.12; img[k] = np.where(done[..., None], (9, 9, 13), np.array((250, 196, 96)) * (.72 + .28 * (1 - np.hypot(X - .5, Y - .55)))[..., None])[k].astype(np.uint8); return img
def place(t, a, lamp_=0., m=None):   # the road into the town; a = how much of the last window is painted; lamp_ = a low lamp behind him
    cam = Cam(TOWN - 1, 1.6); img = along(t, cam, None, m, .85 * lamp_, moon=.34, sky=.8); q = np.zeros((H, W, 3), np.uint8); k = 330 - TOWN; q[:TOWN] = _town()[k:330, 40:40 + W]; e = q.any(2); f = np.clip(1.1 - np.abs(XX - 135) / 190, .3, 1); q = np.clip(q * (.92 + .75 * lamp_ * f)[..., None] * np.array((1 + .12 * lamp_, 1., 1 - .12 * lamp_)), 0, 255).astype(np.uint8); img[e] = q[e]; x, y, w, h = [p for p in _panes(*HOUSES[1][:3])][1]; x, y = int(x), int(y) - k; li = 1 - a
    if li > .01: img = paint_(img, x, y, w, h + 1, a); img[y + h // 2, x:x + w] = (86, 88, 92); img = V.lamp(img, x + w // 2, y + h // 2, 40, .22 * li, w // 2 - 2, t, cone=0, h=h - 6); img = V.air(img, .10 * li * np.exp(-np.abs(XX - x - 12) / (10 + .3 * np.maximum(YY - TOWN, 0))) * (YY > TOWN) * np.exp(-np.maximum(YY - TOWN, 0) / 80))
    return leaf(G.fog(img, t, .4, 150, 300, 6), t, 6)
BLACK = .80
def town(t, T): u = t / T; return back_(place(t, go(u, .12, BLACK)), t, x=196, drop=round(10 * (1 - go(u, 0, .16))), dim=.66, rim=.35)   # every window is black; the last one is just being painted
LAMP = .30
def know(t, T):   # a low lamp comes on behind him; his shadow runs all the way into the town. That is where the film begins
    u = t / T; k = go(u, LAMP, LAMP + .08); g = go(u, LAMP, .96); cam = Cam(TOWN - 1, 1.6); m = lying(R._mine(), cam, 1.35, 2.5 + 13 * g ** 1.5, .92 * (1 + .5 * g), .30, 1.35) if k > .02 else None; return back_(place(t, 1., k, m), t, x=160, drop=20 + round(3 * spring(t, LAMP * T)), dim=.62 + .06 * k, rim=.35 + .65 * k)
