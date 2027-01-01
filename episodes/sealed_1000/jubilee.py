# "The revenge" (13:20 to 17:00 of SCRIPT_3.md), without the fight: rf_ the roof, jb_ the jubilee, en_ one straw, the shield, the knock. The fight between jb_ and en_ is siege.py, the place is square7.py.
# f(c, u, q, T), SHOTS_, SAY_, CUES_ as everywhere.   python3 jubilee.py = self-check
from square7 import *
import rubble as RB, siege as SI   # the square as the fight left it, and how he stands under the statue
AN.MOOD.update(ashen=(1.16, -1.0, 1.1, 'wave'), proud=(.66, .15, .3, 'smile'), vow=(.74, .9, -.6, 'small'), vow_s=(.74, .9, -.6, 'line'), awe=(1.15, -.3, 1.0, 'line'), cross=(.78, 1.05, -.5, 'small'), cross_s=(.78, 1.05, -.5, 'smirk'), lean_=(.5, .9, -.7, 'line'), sorry=(.58, -.75, .2, 'line'), sorry_t=(.58, -.75, .2, 'small'))
TUNE7.update({(87, 2): 4.18, (88, 1): 1.54, (88, 2): 2.86, (92, 1): 1.66, (96, 1): 1.72, (96, 2): 3.04, (97, 1): 2.38, (98, 1): 2.04, (98, 2): 3.70})   # (line, part) -> second it begins, measured in the pauses of voice/*.wav. shortcut: a newly recorded line needs its numbers again; without one, letters decide
def part_(i, k): t = LINE[i]['text'].split('|'); return TUNE7.get((i, k), d_(i) * sum(map(len, t[:k])) / max(1, sum(map(len, t))))   # when part k of line i begins
up_ = lambda V, y, z=0.: View(V.cx, V.cy - y * kz(z), V.s)   # somebody who stands y higher than the ground
dn7 = lambda c, V, x, d, p, T, z=0., tone=NIGHT7, **k: man(c, V, 'kaen', x, d, dict(P(), **{**dict(prop=None, cuff=1, wind=.12, blink=blink(T, 1)), **p}), T, z, tone, **k)
ru7 = lambda c, V, x, d, p, T, z=0., tone=NIGHT7, **k: who(c, V, 'runa', x, d, dict(P(), **{**dict(prop=None, wind=.10, blink=blink(T, 6)), **p}), T, z, tone, **k)
ON_ = dict(nf=(-7, 0), ff=(7, 0)); legs_ = lambda w: {a: w[a] for a in ('hip', 'nf', 'ff')}
# ---- the roof
RTONE = (((255, 190, 120), .08), ((50, 60, 140), .22), ((12, 14, 56), .40)); PL.RIM[RTONE] = (170, 196, 250)
@lru_cache(1)
def town7():   # every light of the city and of the land round it: x, y on the plain (1 = where the houses stop standing close), and how bright. Nowhere does it simply end
    L, b = lights6(); j = R_(77); w = np.hypot(*L.T)[:, None]; L = L * (1 + .30 * np.clip(w - .72, 0, 1) * j.exponential(1., (len(L), 1))); a, r = j.uniform(0, 2 * np.pi, 2600), .95 + j.exponential(.42, 2600); R7 = np.c_[r * np.cos(a), r * np.sin(a)]
    V7 = np.concatenate([np.c_[x, y] + j.normal(0, 1, (n, 2)) * (.10, .07) for x, y, n in ((-1.9, .5, 60), (1.7, -.6, 50), (2.3, .5, 60), (-1.5, -.9, 40), (.5, 1.75, 60), (-2.7, -.1, 40))]); W = np.concatenate([np.c_[g * np.cos(a) + .05 * np.sin(5 * g + a), g * np.sin(a) + .05 * np.cos(4 * g + a)] for a in ROAD7 for g in (.95 + 1.9 * j.uniform(0, 1, 80) ** 1.5,)])
    Z = np.concatenate([L, R7, V7, W]); return Z, np.concatenate([b * (1 - .45 * np.clip(np.hypot(*L.T) - .8, 0, 1)), j.uniform(0, .7, len(R7)), j.uniform(.3, .9, len(V7)), j.uniform(.2, .8, len(W))])
ROAD7 = (.5, 1.15, 2.2, 2.95, 3.7, 4.5, 5.6)
def town_(c, x, y, rx, ry, T, k, cam=0., eaves=1):   # the whole city from up here; k 0..1 = how much of the ring of lanterns hangs; eaves = roofs of our own hill in front of it
    L, b = town7(); at = lambda u, v: (x + u * rx, y + v * ry)
    with big(c) as p:
        for r, a in ((2.2, .10), (1.7, .12), (1.35, .14), (1.1, .16), (.8, .16)): p.fill(p.path([at(r * np.cos(z) * (1 + .07 * np.sin(3 * z + 5 * r)), r * np.sin(z) * (1 + .07 * np.sin(4 * z + r))) for z in np.linspace(0, 2 * np.pi, 41)[:-1]], 1), (120, 74, 110), a)   # its light lies on the land
        rv = [at(*z) for z in ((-3.4, -.55), (-2.3, -.15), (-1.35, .22), (-.6, .10), (.1, .34), (.8, .16), (1.5, .55), (2.4, .95), (3.6, 1.1))]; w = [ry * z for z in (.03, .05, .07, .08, .10, .10, .13, .18, .24)]
        X, Y = x + L[:, 0] * rx, y + L[:, 1] * ry; tw = np.clip(b * 4, 0, 3).astype(int)
        for i, (col, s_) in enumerate((((170, 96, 74), .8), ((230, 144, 80), 1.), ((255, 198, 112), 1.2), ((255, 240, 196), 1.6))): m = tw == i; c.drawPoints(skia.Canvas.kPoints_PointMode, [skia.Point(float(u), float(v)) for u, v in zip(X[m], Y[m])], skia.Paint(AntiAlias=True, Color=C4(col, .62 + .1 * i + .05 * np.sin(T * 4 + i)), StrokeWidth=s_, StrokeCap=skia.Paint.kRound_Cap))
        p.fill(p.tube(rv, w), (20, 26, 84)); p.stroke([(a, e - .4 * z) for (a, e), z in zip(rv, w)], .7, (126, 120, 190), .5); [p.stroke([at(u, v - .13), at(u + .02, v + .16)], 1.3, (240, 180, 110), .9) for u, v in ((-.6, .10), (.1, .34), (.8, .16))]   # the river and its bridges
        for r, n, w_, off in ((.97, 130, 1.5, 0.), (.50, 70, 1.1, .35)):
            for i in range(n):
                z = abs(i / n - .5) * 2; h = np.clip((k - off) / (1 - off) * 1.1 - z, 0, .1) / .1
                if h > 0: a = 2 * np.pi * (i / n) + np.pi * .5; u, v = at(r * np.cos(a), r * np.sin(a)); s_ = w_ * (.75 + .35 * np.sin(a)); p.glow(u, v, 7 * s_, (255, 110, 50), .5 * h); p.dot(u, v, 1.7 * s_ * h, (255, 120, 56)); p.dot(u, v, .8 * s_ * h, (255, 226, 160))
        if eaves:
            for i, (u, h, w_) in enumerate(((-.05, 30, 46), (.13, 20, 34), (.27, 34, 52), (.46, 16, 36), (.60, 28, 44), (.77, 20, 38), (.92, 34, 54))):   # the nearest roofs, dark against it
                X0 = 480 * u + .05 * (x - 240); Y0 = max(y + 1.0 * ry, 142) + 30 - h; p.fill(p.path([(X0 - w_ * .72, Y0 + h * .62), (X0 - w_ * .2, Y0 + 2), (X0 - w_ * .12, Y0), (X0 + w_ * .12, Y0), (X0 + w_ * .2, Y0 + 2), (X0 + w_ * .72, Y0 + h * .62), (X0 + w_ * .6, Y0 + h * .62), (X0 + w_ * .6, 330), (X0 - w_ * .6, 330), (X0 - w_ * .6, Y0 + h * .62)], 0), (22, 22, 70)); p.stroke([(X0 - w_ * .7, Y0 + h * .6), (X0 - w_ * .12, Y0), (X0 + w_ * .12, Y0)], .8, (110, 110, 176), .8, 0); i % 2 and p.fill(p.path([(X0 - 3, Y0 + h * .62 + 7), (X0 + 4, Y0 + h * .62 + 7), (X0 + 4, Y0 + h * .62 + 15), (X0 - 3, Y0 + h * .62 + 15)], 0), (255, 190, 100))
def night_(c, V, T, hz=64):   # sky, far hills, and the dark plain the city lies on
    with big(c) as p:
        grad(c, (-60, -60, 540, hz + 14), ('050820', '101a54', '34347e', '7a5a98'), [0, .5, .8, 1]); [p.dot((a * 640 - V.cx * .05) % 560 - 40, (hz + 4) * b, .4 + .8 * k, (236, 240, 255), .3 + .6 * abs(np.sin(T * (1 + 2 * k) + 9 * a))) for a, b, k in R_(31).uniform(0, 1, (90, 3))]
        for h, col, f in ((12, (52, 48, 110), 1.3), (4, (30, 32, 88), 2.1)): p.fill(p.path([(-60, hz + 20)] + [(-60 + 30 * i, hz + 2 - h - 6 * np.sin(i * f) - 5 * np.sin(i * f * 2.3)) for i in range(21)] + [(540, hz + 20)], 1), col)
        grad(c, (-60, hz + 6, 540, 340), ('2c2e78', '1a1e58', '0e1238'), [0, .4, 1.])
def roof_7(c, V, front=0):   # blue tiles; the ridge is 19 high, feet stand on the first row below it (y = 0)
    with big(c) as p:
        A_ = lambda x, y: V.at((x, y)); s = V.s; X = np.arange(-330, 331, 15.); q = p.path([A_(-330, 17), A_(330, 17), A_(330, -150), A_(-330, -150)], 0); p.fill(q, TILE_[1]); p.clip(q)
        for r in range(7):
            y = 17 - 21 * r; [p.part(p.path([A_(x + 7.5 * (r % 2), y), A_(x + 7.5 * (r % 2) + 14, y), A_(x + 7.5 * (r % 2) + 14, y - 15), A_(x + 7.5 * (r % 2) + 7, y - 21), A_(x + 7.5 * (r % 2), y - 15)], 1), TILE_, 3 * s, .8 * s, .8) for x in X if -30 < A_(x, 0)[0] < 510]
        p.c.restore(); p.part(p.tube([A_(-330, 18), A_(330, 18)], (4.4 * s, 4.4 * s)), TILE_, 2.4 * s, .8 * s); [p.stroke([A_(x, 22.4), A_(x + 1.6, 18), A_(x, 13.8)], .8 * s, TILE_[0]) for x in np.arange(-320, 330, 22)]
SIT7 = dict(hip=(0, 27), nf=(17, 2), ff=(22, 1)); DR, RR_ = -24., 26.
def duo7(c, V, T, dp, rp, rx=RR_, r=None): dn7(c, V, DR, 1, dict(SIT7, **{**dict(nh=(18, 40), fh=(20, 39), lean=12, head=4, mood='still', look=(.7, -.4)), **dp}), T, 0, RTONE, sh_=.2); ru7(c, V, rx, -1, dict(r or SIT7, **{**dict(nh=(17, 39), fh=(20, 41), lean=5, mood='calm', look=(.7, .1)), **rp}), T, 0, RTONE)
P85 = 1.5
def rf_up(c, u, q, T):   # DAIN: I came up here to be left alone. She comes anyway
    V = aim(lerp(34, 14, ease(u)), 56, lerp(1.42, 1.72, ease(u)), 142); night_(c, V, T); town_(c, 330 - 10 * u, 122, 150, 25, T, .10 + .16 * u); roof_7(c, V); g = ease(q / 1.5); s = sm_(1.5, 2.1, q); x = lerp(118, RR_, g); t = talk_(85, T)
    w = walk((118 - x) / 42, 'runa'); r = {**legs_(w), 'nf': (w['nf'][0], w['nf'][1] + 22), 'ff': (w['ff'][0], w['ff'][1] + 22), 'hip': (w['hip'][0], w['hip'][1] + 22)} if s <= 0 else {k: tuple(lerp(v2(*a), v2(*SIT7[k]), s)) for k, a in (('hip', (0, 67)), ('nf', (-6, 22)), ('ff', (6, 22)))}
    if 0 < s < 1: r['nf'], r['ff'] = tuple(v2(*r['nf']) + (0, 6 * np.sin(np.pi * s))), tuple(v2(*r['ff']) + (0, 9 * np.sin(np.pi * s)))
    duo7(c, V, T, dict(mood='sorry_t' if t else 'sorry', look=(.9, -.5) if q < P85 + .2 else (.9, .1), head=7 if q < P85 else 2), dict(mood='calm' if q < 2 else 'soft' if 2.3 < q < 2.7 else 'smile', look=(.8, .2), nh=tuple(lerp(v2(6, 62), v2(17, 39), s)), fh=tuple(lerp(v2(-2, 60), v2(20, 41), s)), lean=lerp(3, 5, s)), x, r)
def rf_know(c, u, q, T):   # RUNA: I know
    V = aim(10, 62, 2.9 + .12 * u, 140); night_(c, V, T, 40)
    with soft(c, 7): town_(c, 300, 128, 230, 40, T, .3)
    roof_7(c, V); t = talk_(86, T); duo7(c, V, T, dict(mood='sorry', look=(.9, .2) if q > .5 else (.7, -.6)), dict(mood='talk' if t else 'smile', look=(.9, .2), head=3 * sm_(.2, .5, q)))
def rf_ring(c, u, q, T):   # DAIN: They called me a coward for a thousand years, and I didn't lift a finger. From behind: two small backs, and the ring
    V = aim(0, 40, 1.16 + .10 * ease(u), 170); night_(c, V, T, 34); town_(c, 240, 110 - 3 * u, 222 + 8 * u, 56, T, .30 + .60 * ease(u)); lay_ = dict(yaw=160, lean=2, nh=(8, 34), fh=(-8, 34), nf=(-7, 2), ff=(7, 2), hip=(0, 27))
    dn7(c, V, -19, 1, dict(lay_, head=5 * sm_(.3, 1., q), wind=.25), T, 0, RTONE, sh_=0); ru7(c, V, 19, 1, dict(lay_, head=-3), T, 0, RTONE, sh=0); roof_7(c, V)
def rf_people(c, u, q, T):   # But those are people
    V = aim(6, 60, 2.25 + .12 * u, 138); k = sm_(.5, 1.05, q)
    with soft(c, 4): sky7(c, V, T); spr(c, V, 0, 300, 'hou7', houses7, (-720, 820, 250, -8)); [lamp7(c, V, T, -150 + 50 * i, 128 - 10 * np.sin(i * 1.05), 150, i, 0.) for i in range(7)]
    SR.body(c, V, T, 'gran', -62, 24, 1, 'stick', NIGHT7, .3, mood='smile', look=(.8, .6)); SR.body(c, V, T, 'mason', -25, 6, 1, 'hold', NIGHT7, .3, nh=(23, 62), fh=(27, 58), lean=4, mood='smile', look=(.8, .7), head=-6)
    with world(c, V, 8) as p: p.dot(0, 0, 20, (8, 10, 34), .45, 3); p.part(R4(p, -13, 0, 13, 24), 'wood', 3, 1); [p.stroke([(-13, h), (13, h)], .8, M['wood'][0]) for h in (8, 16)]
    W = up_(V, 24); h = lerp(v2(17, 74), v2(19, 84), k); SR.body(c, W, T, 'girl', 8, 0, 1, 'hold', NIGHT7, 0, nh=tuple(h), fh=(h[0] + 1.5, h[1] - 3), lean=3, mood='joy' if k > .9 else 'focus', look=(.7, .9), head=-9, **ON_)
    with big(c) as p: a, b, m = V.at((-70, 120)), V.at((130, 124)), V.at((21, 112)); p.stroke([a, m, b], 1.1 * V.s / 2, (40, 28, 60))
    H = v2(8, 24) + h * .64; lamp7(c, V, T, 21, min(112., H[1] + 9) if k < 1 else 112., 0, 1, 0.); POST.pop('hit', None)
P88 = .25
def rf_front(c, u, q, T):   # RUNA: So stand in front. You're good at it. And I'll fix the crack
    a, b = P88 + part_(88, 1), P88 + part_(88, 2); V = aim(lerp(2, 12, sm_(b - .2, b + .2, q)), 62, 2.35 + .5 * sm_(b - .2, b + .3, q), 140); night_(c, V, T, 46)
    with soft(c, 5): town_(c, 300, 132, 210, 36, T, .9)
    roof_7(c, V); t = talk_(88, T); el = sm_(a, a + .2, q) * (1 - sm_(a + .35, a + .6, q)); duo7(c, V, T, dict(mood='still' if q < a else 'awe' if q < b else 'half2', look=(.9, .15), head=lerp(4, -2, sm_(a, a + .4, q)), lean=12 - 5 * sm_(b, b + .5, q)), dict(mood='talk' if t and q < b else 'vow' if t else 'smile', look=(.9, .15) if q < b else (.8, -.5), nh=tuple(lerp(v2(17, 39), v2(27, 50), el)), head=2 + 3 * el, lean=5 + 5 * el))
def rf_pack(c, u, q, T):   # her gold, and the smallest brush
    with big(c) as p: grad(c, (-60, -60, 540, 340), ('3a2030', '6a3c34', '9a5c3c'), [0, .6, 1.]); [p.stroke([(-60, y), (540, y + 6)], 1.6, (52, 26, 36), .8) for y in (60, 128, 206)]
    k1, k2, k3 = ease((q - .15) / .6), ease((q - .95) / .6), ease((q - 1.8) / .6); c.save(); c.scale(4, 4); c.translate(240, 150); c.scale(1, -1); p = AN.Pen(c, -1, .8); sk = SR.WHO3['runa'][0]; F = lambda P_, r, m=sk: p.part(p.tube(P_, r), m, 3, 1.)
    cl = p.path([(-128, -62), (-104, 34), (20, 52), (132, 30), (122, -70), (0, -86)], 1); p.part(cl, 'jade', 7, 1.6); p.folds(cl, [[(-100, -40), (-60, -10), (-40, 20)], [(90, -56), (70, -10), (84, 18)]], 'jade', 2)
    G = v2(-34 - 140 * (1 - k1), -8 + 60 * (1 - k1)); p.dot(G[0], G[1] - 22, 27, (20, 30, 40), .35, 3); p.part(p.path([G + z for z in ((-20, 16), (-25, 0), (-20, -20), (0, -25), (20, -20), (25, 0), (20, 16))], 1), 'sky2', 6, 1.6); p.part(p.path([G + (22 * np.cos(a), 17 + 7 * np.sin(a)) for a in np.linspace(0, 6.28, 17)[:-1]], 1), 'cream', 1.4, .8); p.part(p.path([G + (18 * np.cos(a), 17 + 5 * np.sin(a)) for a in np.linspace(0, 6.28, 17)[:-1]], 1), 'gold', 2, .8); p.glow(*(G + (0, 18)), 46, (255, 214, 110), .7)
    B = v2(50 + 160 * (1 - k2), -6 + 50 * (1 - k2)); D = unit(v2(.35, 1)); p.part(p.tube([B - D * 24, B + D * 34], (2.6, 1.9)), 'red', 1.4, .5); p.part(p.tube([B - D * 24, B - D * 30], (2.9, 2.6)), 'gold', 1, .5); p.part(p.path([B - D * 29 + (-3, 0), B - D * 29 + (3, 0), B - D * 44], 1), 'ink_', 1, .4)
    def hand7(h, s, g=1.):   # fingers over the thing, thumb on our side, the white sleeve behind
        F([h + (s * 190, 70), h + (s * 96, 34), h + (s * 46, 12)], (36, 32, 25), 'milk'); F([h + (s * 60, 18), h + (s * 30, 6)], (17, 16)); [F([h + (s * 26, 16 - 11 * j), h + (s * 8, 16 - 11 * j), h + (-s * 5 * g, 13 - 11 * j)], (7.4, 7.2, 6.)) for j in range(4)]; p.dot(*(h + (-s * 4 * g, 2)), 2.6, (255, 206, 84))
    o1, o2 = ease((q - .8) / .4), ease((q - 1.6) / .3); hand7(G + (-27 - 130 * o1, 0), -1); k2 > 0 and hand7(B + D * 10 + (8 + 150 * o2 * (1 - k3), 0), 1)
    if k3 > 0: f = p.path([(132, 30), (122, -70), (lerp(122, -10, k3), -80 - 4 * k3), (lerp(132, -2, k3), 44 + 4 * k3)], 1); p.part(f, 'jade', 7, 1.6); p.folds(f, [[(110, -50), (80, -20), (70, 20)]], 'jade', 2)
    c.restore(); petals(c, T, 5)
# ---- the jubilee
AX, AZ, SH_ = 292., 62., STAGE7[2]   # Aldric on his stage
SPREAD = dict(hip=(0, 45), lean=-4, nh=(25, 72), fh=(-22, 70), nf=(-10, 0), ff=(11, 0), ang=62, prop=1, head=-6, twist=.1); REST7 = dict(hip=(0, 45), lean=2, nh=(15, 48), fh=(-6, 44), nf=(-9, 0), ff=(10, 0), ang=-40, prop=1)
def drum7(c, V, T, x, z, i, b=1):
    def f(q, W):
        with world(q, W, x, z) as p: p.part(p.path([(-24, 6), (-30, 26), (-24, 48), (24, 48), (30, 26), (24, 6)], 1), 'red', 7, 1.6); [p.stroke([(u, 8), (u * 1.2, 26), (u, 46)], 1.1, M['gold'][2]) for u in (-16, 0, 16)]; p.part(p.path([(24 * np.cos(a), 48 + 6 * np.sin(a)) for a in np.linspace(0, 6.28, 19)[:-1]], 1), 'cream', 2, .8); p.part(R4(p, -28, 0, 28, 7), 'wood', 2, .8)
    W = up_(V, SH_, z); spr(c, W, x, z, 'drum7', f, (-36, 36, 60, -4)); s = np.sin(T * 7.8 + 3 * i) * (b == 1); SR.body(c, W, T, ('miller', 'lad')[i], x + 30, z + 5, -1, 'hold', NIGHT7, .2, i=i, **ON_, nh=(20, 62 + 12 * s) if b == 1 else (13, 46), fh=(25, 62 - 12 * s) if b == 1 else (4, 42), lean=7 if b == 1 else 2 + 9 * (b == 2), mood=('awe', 'joy', 'spent')[b], look=(.7, -.3))
def al7(c, V, T, p, age=.3, gold=0., x=AX, d=-1, drum=0, **k):   # Aldric and the two drums behind him. drum 0: they only watch, 1: they beat, 2: grey
    with greyed(c, float(drum == 2)): drum7(c, V, T, 352, 74, 0, drum); drum7(c, V, T, 405, 60, 1, drum)
    aldric7(c, up_(V, SH_, AZ), x, d, p, T, age, gold, AZ, **k)
def jb_drums(c, u, q, T):   # drums. Down from the golden sword to the golden man
    k = ease((q - .3) / 3.); V = aim(lerp(178, 196, k), lerp(262, 92, k), lerp(1.25, .98, k), lerp(128, 120, k)); square(c, V, T, do=JOY7); al7(c, V, T, dict(SPREAD, mood='proud', look=(.5, .4)), .3, drum=1)
    with big(c) as p: [p.dot((a * 560 + 12 * np.sin(T + 7 * e)) % 520 - 20, (b * 320 + T * 34 * (.6 + k_)) % 300 - 14, 1.2 + k_, ((255, 214, 110), (240, 120, 90), (160, 210, 255))[int(e * 3)], .95) for a, b, k_, e in R_(5).uniform(0, 1, (44, 4))]   # paper snow
P89 = .3
def jb_speech(c, u, q, T):   # ALDRIC: A thousand years ago I stood alone against the dark!
    b = P89 + part_(89, 1); t = talk_(89, T)
    if q < b: V = aim(AX - 4, 92, 1.9 + .08 * q, 142); square(c, V, T, do=JOY7); al7(c, V, T, dict(SPREAD, nh=(24 + 2 * np.sin(q * 3), 72), mood='shout' if t else 'proud', look=(.5, .3)), .3); return
    f = q - b; V = aim(AX - 6, 112, 3.1 + .2 * ease(f / 2), 140); k = ease(f / .35); square(c, V, T, do=JOY7); al7(c, V, T, dict(SPREAD, nh=tuple(lerp(v2(24, 72), v2(27, 85), k)), ang=lerp(62, 76, k), fh=tuple(lerp(v2(-22, 70), v2(6, 60), k)), mood='shout' if t else 'grin', look=(.3, .9), head=-10), .3)
def jb_swish(c, u, q, T):   # nobody claps any more. Swish. Swish
    x = -120 + 15 * q; V = aim(x + 32, 18, 3.9, 176)
    with soft(c, 4): sky7(c, V, T); spr(c, V, 0, 300, 'hou7', houses7, (-720, 820, 250, -8)); stump = spr(c, V, 0, 250, 'hou7', houses7, (-720, 820, 250, -8))
    for i, (w, bx, z) in enumerate((('mason', -148, 60), ('weaver2', -108, 66), ('clerk', -66, 58), ('gran2', -28, 64), ('baker2', 12, 60), ('girl', 40, 70))):   # feet that make room
        g = ease((q - .35 - .012 * (bx + 148)) / .5); wk = walk(1.1 * g, w) if 0 < g < 1 else ON_; spr(c, V, bx, z + 34 * g, ('fe', w, int(10 * g)), lambda q_, W: SR.body(q_, W, 1., w, bx, z + 34 * g, 1 if bx < x else -1, 'carry', NIGHT7, .28, **{a: wk[a] for a in ('nf', 'ff')}), (-44, 44, 124, -9))
    p = later(RE.sweeping(q, T, 9.), BRM(4), T); p.update(blink=blink(T, 1), mood='calm', look=(.6, -.7)); dn7(c, V, x, 1, p, T)
    with big(c) as p_:
        for i in range(10): g = (q * 1.3 + i * .1) % 1; X, Y = V.at((x + 44 + 46 * g, 3 + 10 * np.sin(np.pi * g) * ((i * 7) % 5) / 5), -4); p_.dot(X, Y, 1.6 * (1 - .5 * g) * 2, ((255, 214, 110), (240, 120, 90), (160, 210, 255))[i % 3], 1 - g ** 4)   # he sweeps up their paper snow
def jb_part(c, u, q, T):   # a lane opens, all the way to the stage
    x = lerp(-170, 96, u); V = aim(lerp(-50, 110, ease(u)), 66, 1.32, 140); square(c, V, T, do=HUSH7, mood='awe')
    al7(c, V, T, dict(REST7, mood='ashen' if q > 2. else 'stern', look=(.8, -.3), ang=-40), .35); M_ = []
    for i, w in enumerate(('lad', 'weaver', 'miller', 'dyer', 'clerk2', 'lass', 'mason2', 'girl2')):
        bx = -128 + 31 * i; g = ease((x + 62 - bx) / 52); z = lerp(8 + 7 * (i % 2), 46 + 16 * (i % 2), g); M_.append((z, w, bx + 8 * g, g, i))
    M_.append((0, None, x, 0, 0))
    for z, w, bx, g, i in sorted(M_, key=lambda m: -m[0]):
        if w is None: p = later(RE.sweeping(q, T, 9.), BRM(4), T); p.update({a: v for a, v in walk((x + 170) / 44, 'kaen').items() if a in ('nf', 'ff')}, mood='calm', look=(.8, -.2), blink=blink(T, 1)); dn7(c, V, x, 1, p, T)
        else: wk = walk(1.4 * g, w) if 0 < g < 1 else ON_; SR.body(c, V, T, w, bx, z, 1 if bx < x else -1, 'carry', NIGHT7, .3, i=i, nf=wk['nf'], ff=wk['ff'], mood='awe', look=(.7, .1))
P90, P91 = .55, .35
def dark7(c, T, cs=('060824', '141c58', '3a2c6c', '6a4470')):
    with big(c) as p: grad(c, (-60, -60, 540, 340), cs, [0, .45, .8, 1.]); [p.glow(x + 3 * np.sin(T + x), y, 2.6 * r, (255, 180, 90), .35) or p.dot(x + 3 * np.sin(T + x), y, r, col, .5) for x, y, r, col in ((40, 70, 9, (255, 170, 90)), (96, 46, 7, (250, 110, 70)), (386, 50, 10, (255, 180, 100)), (440, 78, 8, (250, 110, 70)))]
def jb_look(c, u, q, T):   # ALDRIC: ...You look terrible. First he is frightened, then he remembers who is watching
    t = talk_(90, T); k = ease((q - .55) / .5); dark7(c, T)
    with greyed(c, .30): face(c, 'aldric', 0, 6 - 3 * u, 1.10 + .06 * u, DIM(.06, .30, (30, 16, 60)), (255, 214, 130), lid=lerp(1., .5, k), look=0, brow=lerp(1.2, -.9, k), mouth=7 if t else 0 if q < P90 + d_(90) * .7 else 3)
def jb_thousand(c, u, q, T):   # DAIN: You look a thousand
    V = aim(104, 66, 2.45 + .15 * ease(u), 140); t = talk_(91, T)
    with soft(c, 4): square(c, V, T, do=HUSH7, mood='awe')
    dn7(c, V, 96, 1, later(dict(nh=(17, 52), fh=(12, 40), ang=84, lean=2 + 2 * u, head=-5, **ON_, mood='dry_t' if t else 'dry', look=(.8, .7)), BRM(4), T), T)
def jb_laugh(c, u, q, T):   # he laughs, and sets the sword on the stone
    h = 1.35; k = ease((q - .75) / .4); d = np.clip((q - h) / .09, 0, 1) ** 2; V = aim(AX - 6, 88, 1.75 + .1 * ease(u), 150); gl = sm_(h, h + .5, q); q > h and shake(3.2 * np.exp(-5 * (q - h))); square(c, V, T, do=HUSH7, mood='awe', lit=.25 * gl)
    l = .5 + .5 * np.sin(q * 15); nh = lerp(lerp(v2(15, 48), v2(13, 98), k), v2(19, 69), d); al7(c, V, T, dict(hip=(0, 45 - 4 * d), lean=-7 - 2 * l if q < h - .1 else 6, nh=tuple(nh), fh=tuple(lerp(v2(-10, 46), v2(23, 65), d)) if q > h - .1 else (-12 - l, 48), nf=(-11, 0), ff=(12, 0), ang=float(lerp(lerp(-40, -86, k), -90, d)), prop=1, mood='laugh' if q < h - .25 else 'rage' if q < h + .3 else 'grin', head=-12 - 3 * l if q < h - .25 else 0, look=(.6, .3), wind=.1 + .9 * gl), .35, gl)
    if gl > 0:
        with big(c) as p: X, Y = V.at((AX - 20, SH_), AZ); p.glow(X, Y, 130 * gl * V.s, (255, 224, 120), .9); FX.sparks(p, X, Y, 60 * V.s, np.clip((q - h) / .8, 0, 1), 16, 3, cols=FX.STAR)
def jb_circle(c, u, q, T):   # every lantern turns gold
    k = ease((q - .15) / 2.3); V = aim(20, lerp(96, 110, k), lerp(.86, .74, k), 128); square(c, V, T, do=HUSH7, mood='awe', lit=k); dn7(c, V, 96, 1, later(dict(nh=(17, 50), fh=(12, 38), ang=84, **ON_, mood='stern', look=(.4, .7)), BRM(4), T), T); al7(c, V, T, dict(hip=(0, 41), lean=6, nh=(19, 69), fh=(23, 65), nf=(-11, 0), ff=(12, 0), ang=-90, prop=1, mood='grin', look=(.5, .6), wind=.8), .3, .4 + .4 * k)
def jb_grey(c, u, q, T):   # the colour leaves them from the feet up; a girl looks at her hand
    V = aim(-60, 62, 2.0 + .14 * ease(u), 138); g = sm_(.5, 2.4, q); square(c, V, T, lit=1., grey=g, do=HUSH7 if g < .5 else WEAK7, mood='awe' if g < .5 else None, statue_=None)
    with greyed(c, g):
        s = sm_(1.1, 2.6, q)
        for w, x, d, z in (('dyer', -122, 1, 8), ('mason', -84, 1, 14), ('girl', -50, 1, -4), ('gran', -14, -1, 4)):
            ht = .62 if w == 'girl' else .84 if w == 'gran' else 1.; SR.body(c, V, T, w, x, z, d, 'carry', NIGHT7, .3, **ON_, hip=(0, 45 - 5 * s), lean=2 + 10 * s, head=(12 if w == 'girl' else 0) + 12 * s, mood='awe' if s < .15 else 'scared' if s < .6 else 'spent', look=(.5, -.6), **(dict(nh=(18, 60 - 8 * s), fh=(5, 40)) if w == 'girl' else dict(nh=(11, 44 - 6 * s), fh=(3, 40 - 4 * s)) if w != 'gran' else {}))
    if g > .02:
        with big(c) as p:
            for i in range(46):
                x0, y0, s_, f = R_(i).uniform(0, 1, 4); t = (q * .75 + f) % 1; X, Y = V.at((-136 + 140 * x0 + 90 * t ** 2, 12 + 66 * y0 - 30 * t * t), -8); p.fill(p.tube([(X, Y), (X + 9 * t * V.s, Y + 1.5)], (1.7 * (.6 + s_), .3)), (255, 212, 96), min(1, 3 * g) * (1 - t ** 5))
P92 = .35
def jb_lock(c, u, q, T):   # ALDRIC: You were one lock, Dain. Look how many I have now!
    b = P92 + part_(92, 1); t = talk_(92, T)
    if q < b: dark7(c, T, ('2a1440', '7a3c3c', 'd08c3c', 'ffdc84')); f = q / b; face(c, 'aldric', 0, 4 - 3 * f, 1.14 + .06 * f, DIM(.0, .16, (90, 30, 20)), (255, 244, 180), lid=.62, look=0, brow=-.7, mouth=7 if t else 3, power=1.); return
    f = q - b; k = ease(f / .5); V = aim(AX - 50, 92, lerp(1.35, 1.12, ease(f / 2)), 136); square(c, V, T, lit=1., grey=1., to=(AX, 76., AZ)); al7(c, V, T, dict(SPREAD, hip=(0, 45), nh=tuple(lerp(v2(20, 60), v2(25, 80), k)), fh=tuple(lerp(v2(-10, 50), v2(-25, 84), k)), ang=80, lean=-8 * k, mood='rage' if t else 'grin', look=(.5, .3), head=-9, wind=1.1), .12, 1., drum=2)
# ---- after the fight: he holds up the golden man and has no hand free
ALX = 140.; TIP = v2(58., 66.)   # where Aldric strikes from; the end of the one straw
def sq7(c, V, T, lit=0., grey=0., **k):   # holes, and the tower where Dain put it down
    square(c, V, T, lit=lit, grey=grey, statue_=None, tower=False, **k); tower7(c, V, T, *SI.SET_, 0, 40)
    with big(c) as p: [RB.crater(p, V, x, 9, r, sd, z, 0, .8, SI.SQ7) for x, r, sd, z in SI.HOLES[:6]]
dnb = lambda c, V, x, d, p, T, **k: SI.dn(c, V, x, d, dict(P(), **p), T, 2, 2, **k)   # the broom on his back, two seals
HOLD7 = SI.bow7(30)
def load7(c, V, T, dp={}, grey=0., pim={}, gao={}, w=0.):   # the children, Dain, the golden man on his back, and one straw of the broom that will not lie down
    with greyed(c, grey): SI.kids(c, V, T, [dict(SI.HUG[0], **pim), dict(SI.HUG[1], **gao)])
    dnb(c, V, 0, 1, {**HOLD7, **dp}, T); SI.lying(c, V, T, 30, .2 * np.sin(T * 8))
    with world(c, V, 0, -4) as p: L = [(8, 64), (22, 74), (42, 74), TIP - (6, 4), TIP + (0, .4 * np.sin(T * 3) - 3 * w)]; p.stroke(L, 1.5, M['wrap'][0]); p.stroke(L, .8, M['wrap'][3])
def cut7(p, part, seed=2):   # his sword, broken: part 0 = what stays in his hand, 1..3 = the pieces. x along the blade from his fist
    B = (-14., 27., 38., 50., 70.); j = R_(seed).uniform(-2.4, 2.4, (5, 5)); E = lambda i: [(B[i] + (j[i][k] if 0 < i < 4 else 0), y) for k, y in enumerate((-14, -2.4, 0, 2.2, 14))]; p.c.save(); p.c.clipPath(p.path(E(part) + E(part + 1)[::-1], 0), True); AN.weapon(p, 'aldric'); p.c.restore()
stub = lambda p, t=0., w=0.: cut7(p, 0)
def chips(c, V, t):   # the pieces: up, over, and down for good
    for i, (x0, x1, h, v, r0, r1) in enumerate(((75, 108, 68, 190, 176, -470), (63, 82, 67, 250, 178, 630), (49, 44, 66, 160, 180, -86)), 1):
        G = 560.; end = (v + np.sqrt(v * v + 2 * G * h)) / G; s = min(t, end); k = s / end; y = max(1.6 if i < 3 else 7., h + v * s - G * s * s / 2); a = lerp(r0, r1, k)
        with world(c, V, lerp(x0, x1, k), (-16, -24, -12)[i - 1] * min(1, 2 * k)) as p:
            k == 1 and p.dot(0, .5, 7, (8, 10, 34), .4, 1); c.translate(0, float(y)); c.rotate(float(a if k < 1 or i == 3 else round(a / 180) * 180 + 5)); k == 1 and i < 3 and c.scale(1, .55); c.translate(-(32.5, 44., 58.)[i - 1], 0); cut7(p, i)
def old7(c, V, x, d, p, T, age, gold=0., **k): aldric7(c, V, x, d, {**ON_, **p}, T, age, gold, **k)
ALOFT = dict(hip=(-4, 44), lean=-10, nh=(2, 101), fh=(-3, 97), nf=(-14, 0), ff=(13, 0), ang=112, prop=1, head=4, twist=-.4)
LAST7 = dict(hip=(-4, 40), lean=-9, nh=(0, 98), fh=(-5, 92), nf=(-14, 0), ff=(15, 0), ang=124)   # how siege.fg_last leaves him, at x = 90
def en_lift(c, u, q, T):   # two steps back for more room; the sword comes down with the first one and goes up with everything he has. Dain's hands are full
    b = ease((q - .12) / 1.15); k = ease((q - .75) / .75); V = aim(lerp(46, 66, ease(u)), 84, 1.30 + .06 * u, 136); x = lerp(90, ALX, b); sq7(c, V, T, lit=1., grey=1., to=(x, 60., 2.)); load7(c, V, T, grey=.85); d = np.sin(np.pi * np.clip((q - .1) / 1.1, 0, 1)); w = walk((ALX - x) / 46, 'aldric')
    p = {a: tuple(lerp(v2(*LAST7[a]), v2(*ALOFT[a]), k)) for a in ('hip', 'nh', 'fh', 'nf', 'ff')}; e = min(1., 5 * b * (1 - b)); p.update({a: tuple(lerp(v2(*p[a]), v2(*w[a]), e)) for a in ('hip', 'nf', 'ff')}); p.update(nh=(p['nh'][0] + 13 * d, p['nh'][1] - 22 * d), fh=(p['fh'][0] + 13 * d, p['fh'][1] - 22 * d))
    old7(c, V, x, -1, dict(p, lean=lerp(-9, -10, k) + 9 * d, ang=lerp(124, 112, k) - 34 * d, prop=1, mood='grin' if .2 < q < 1.3 else 'rage', look=(.8, -.4), wind=.7), T, .1, 1.)
def en_stroke(c, u, q, T):   # the last stroke of her brush: the gap of siege.be_sleeve, from the height where that shot leaves it
    g = .55 + .26 * ease(q / 1.5); z = ease((q - 1.55) / .5); V = aim(lerp(146, 154, ease(u)), lerp(62, 68, ease(u)), 2.15 + .1 * u, 138); shake(1.1 * (1 - z) + 2.5 * bump7(q - 2.05)); SI.cave(c, V, T, 1. - .5 * z); E = [v2(SI.CX7 + e * (1 - z), y) for e, y in SI.EDGE[:9]]
    if z < 1: tip = v2(*SI.gap7(c, V, T, 1. - .8 * z, lerp(g, 1., z), max(.02, 1 - z)))
    with world(c, V) as p:
        if z > .9: L = [v2(*a) + (1.6 * np.sin(i * 2.4), 0) for i, a in enumerate(E)]; [p.stroke(L, w, k, 1, 0) for w, k in ((5.4, (90, 50, 10)), (3.8, (255, 204, 80)), (1., (255, 248, 210)))]
    n = g * 8; i = int(n); tip = v2(SI.CX7 + lerp(SI.EDGE[i][0], SI.EDGE[i + 1][0], n - i), lerp(SI.EDGE[i][1], SI.EDGE[i + 1][1], n - i)); off = ease((q - 1.5) / .5); x = 134.; h = ((tip[0] - x) / .84 - 13 - 12 * off, tip[1] / .84 - 10 - 20 * off)
    SI.runa7(c, V, x, 1, dict(hip=(0, 41 + 3 * off), nf=(-12, 0), ff=(11, 0), lean=14 - 12 * off, fh=(6, 44), nh=h, look=(.8, .1) if q < 1.6 else (.7, .6), head=-6, mood='focus' if q < 1.7 else 'awe' if q < 2.2 else 'smile', wind=(.75 + .2 * np.sin(T * 8)) * (1 - z) + .05), T, SI.GOLD7 if z < .6 else SI.DARK7)
    with world(c, V, x) as w_: h = (v2(*h) + (1, 8)) * .84; w_.part(w_.tube([h - (5, 2), h + (7, 1)], (.7, .7)), 'red', .7, .4); w_.part(w_.path([h + (7, 2.4), h + (12.5, 1.2), h + (7, -.2)], 1), 'gold', .6, .3)
    with big(c) as p: q < 1.5 and FX.sparks(p, *V.at(tip), 26, (q * 1.6) % 1, 7, int(q * 1.6), cols=FX.STAR); z > 0 and FX.sparks(p, *V.at((SI.CX7, 62)), 70 * V.s, (q - 1.9) / .8, 18, 5, cols=FX.STAR); z > 0 and p.glow(*V.at((SI.CX7, 60)), 90 * V.s, (255, 200, 100), .5 * z * np.exp(-1.6 * max(0, q - 2.05)))
bump7 = lambda t: np.exp(-7 * t) if t > 0 else 0.
def en_stop(c, u, q, T):   # the gold stops. They come back in colour
    k = sm_(.35, .8, q); g = 1 - sm_(.7, 2.2, q); V = aim(lerp(20, 10, u), 92, .94 + .05 * ease(u), 136); sq7(c, V, T, lit=1 - k, grey=g, to=(ALX, 60., 2.), do=WEAK7 if g > .5 else HUSH7, mood=None if g > .5 else ('glad', 'awe', 'relief', 'smile'))
    load7(c, V, T, grey=g); old7(c, V, ALX, -1, dict(ALOFT, mood='rage' if q < .7 else 'ashen', look=(.8, -.4) if q < 1. else (.3, .9), wind=.7 * (1 - k)), T, .1 + .35 * k, 1 - k)
def en_hands(c, u, q, T):   # the girl has her red back
    V = aim(-62, 52, 2.7 + .1 * u, 140); g = 1 - sm_(.1, 1., q)
    with soft(c, 4): sq7(c, V, T, grey=g, do=HUSH7, mood='glad')
    with greyed(c, g):
        for w, x, d, z, h in (('mason', -100, 1, 12, (14, 46)), ('girl', -62, 1, 0, (18, 62)), ('gran', -28, -1, 8, None)): s = 1 - sm_(.2, .9, q); SR.body(c, V, T, w, x, z, d, 'carry', NIGHT7, .3, **ON_, lean=2 + 8 * s, head=10 * s, mood='spent' if s > .6 else 'awe' if s > .1 else 'glad', look=(.6, -.2 if w == 'girl' else -.5), **(dict(nh=h, fh=(5, 40)) if h else {}))
def swing_(k): a = dict(hip=(7, 39), lean=16, nh=(33, 71), fh=(27, 69), nf=(-13, 0), ff=(17, 0), twist=.5); return {**{z: tuple(lerp(v2(*ALOFT[z]), v2(*a[z]), k)) for z in ('hip', 'nh', 'fh', 'nf', 'ff')}, 'lean': lerp(-10, 16, k), 'twist': lerp(-.4, .5, k), 'ang': lerp(112, -5, k), 'prop': 1}
def en_swing(c, u, q, T):   # with everything he has
    w = ease(q / .55); k = np.clip((q - .62) / .2, 0, 1) ** 2.2; V = aim(74, 80, 1.5 + .2 * ease(u), 140); shake(1.4 * w * (1 - k)); sq7(c, V, T, do=HUSH7, mood='awe'); load7(c, V, T); p = swing_(k); p.update(hip=(p['hip'][0] - 3 * w * (1 - k), p['hip'][1] - 3 * w * (1 - k)), lean=p['lean'] - 6 * w * (1 - k), mood='rage', look=(.8, -.2), wind=.3 + k); old7(c, V, ALX, -1, p, T, .45)
    if 0 < k < 1:   # the way of the point
        w_ = [(ALX - z['nh'][0] - rr * np.cos(a), z['nh'][1] + rr * np.sin(a)) for rr, kk in ((62, np.linspace(max(0, k - .35), k, 9)), (40, np.linspace(k, max(0, k - .35), 9))) for m in kk for z in (swing_(m),) for a in (np.radians(z['ang']),)]
        with big(c) as p_: p_.fill(p_.path([V.at(z) for z in w_], 1), (255, 206, 104), .5)
def en_straw(c, u, q, T):   # one straw
    h = 2.55; f = q - h; j = np.exp(-16 * q); dim = .0; y0 = 148.
    with big(c) as p: grad(c, (-60, -60, 540, 340), ('04061a', '0a1038', '1c1c54', '3a2c5c'), [0, .45, .8, 1.])
    with big(c) as p:
        for a, b, k in R_(14).uniform(0, 1, (16, 3)): x, y = 480 * a, 40 + 150 * b; p.dot(x, y, 9 + 9 * k, ((150, 70, 60), (170, 120, 70), (120, 60, 90))[int(3 * k)], .30)   # the lanterns of the city, far out of focus
    with big(c) as p:
        z = .9 * np.sin(q * 70) * np.exp(-7 * q); X, Y = 300., y0 + z
        S = [(196, 300), (236, 236), (276, 186), (X, Y + 2)]; p.fill(p.tube(S, (3.6, 2.9, 2.2, 1.5)), M['wrap'][0]); p.fill(p.tube(S, (2.7, 2.1, 1.5, .8)), M['wrap'][2]); p.stroke([(v[0] - .9, v[1]) for v in S], .9, M['wrap'][3], 1, 0); [p.stroke([(a - 3, b), (a + 3, b - 1)], .9, M['wrap'][0], .8) for a, b in ((236, 236), (262, 203))]
    c.save(); c.scale(4, 4); c.translate(300, float(y0 + z)); c.rotate(-17); K = 5.6
    def blade(a, b, dx=0., dy=0., r=0.):   # a = 0..3 piece; the edge looks down and lies on the straw at (0, 0)
        E = (-62, -24, 2, 27, 66); J_ = R_(11).uniform(-2.2, 2.2, (5, 6)); e = lambda i: [(E[i] + (J_[i][k] if 0 < i < 4 else 0), v) for k, v in enumerate((-6, 1.2, 3.4, 5.4, 8., 16))]; c.save(); c.translate(float(dx), float(dy)); m = (E[a] + E[b]) / 2 * K; c.translate(m, -20); c.rotate(float(r)); c.translate(-m, 20); c.scale(K, -K); p = AN.Pen(c, -1, .28)
        c.clipPath(p.path(e(a) + e(b)[::-1], 0), True); q_ = p.path([(-80, 0), (80, 0), (80, 11), (-80, 11)], 0); p.part(q_, 'steel', 0, 0); p.fill(p.path([(-80, 0), (80, 0), (80, 2.6), (-80, 2.6)], 0), (240, 246, 255)); p.fill(p.path([(-80, 2.6), (80, 2.6), (80, 3.3), (-80, 3.3)], 0), M['steel'][1]); p.fill(p.path([(-80, 8.4), (80, 8.4), (80, 11), (-80, 11)], 0), M['steel'][1]); p.stroke([(-80, 5.7), (80, 5.7)], 1.3, M['gold'][0]); p.stroke([(-80, 5.7), (80, 5.7)], .8, M['gold'][2]); [p.stroke([(x, 7.5), (x + 1.8, 5.7), (x, 3.9)], .34, M['gold'][1]) for x in range(-76, 76, 6)]
        p.stroke([(-80, 0), (80, 0)], .4, M['steel'][0]); p.stroke([(-80, 11), (80, 11)], .5, M['steel'][0]); c.clipRect(skia.Rect.MakeLTRB(-80, 0, 80, 11)); [p.stroke(e(i), .5, M['steel'][0]) for i in (a, b) if 0 < i < 4 and f > 0]
        if f <= 0 and q > 1.75: n = np.clip((q - 1.75) / .6, 0, 1); [p.stroke([v2(*z) for z in e(i)[1:1 + max(2, int(2 + 3 * n))]], .34, M['steel'][0], 1, 0) for i in ((2,) if q < 2.1 else (1, 2, 3))]
        c.restore()
    if f <= 0: blade(0, 4, 90 * (q < .03))
    else:
        s = f * .55; [blade(i, i + 1, dx, dy, r) for i, dx, dy, r in ((0, -60 * s, 70 * s * s * 3 - 30 * s, -26 * s), (1, -34 * s, 60 * s * s * 3 - 95 * s, 40 * s), (2, 40 * s, 60 * s * s * 3 - 110 * s, -50 * s), (3, 120 * s, -40 * s, 8 * s))]
    c.restore()
    with big(c) as p:
        if 0 < f < .7: [p.fill(p.path([v2(300 + 130 * np.cos(a) * f * (1 + b), 140 - 70 * np.sin(a) * f * (1 + b) + 130 * f * f) + A(360 * b + 300 * f + w) * (3.2 * d + 1) for w in (0, 120, 240)], 0), (236, 242, 255)) for a, b, d in R_(6).uniform(0, 1, (18, 3)) * (3.14, 1, 1)]
        for a, b, k in R_(4).uniform(0, 1, (12, 3)): p.dot(480 * a + 5 * np.sin(T * .5 + 9 * k), 260 * b - 4 * q, .8 + k, (255, 220, 160), .5)
def en_break(c, u, q, T):   # and it breaks. The straw is still there
    V = aim(74, 72, 1.5 + .05 * u, 138); k = ease(q / .8); q < .5 and shake(2.6 * np.exp(-7 * q)); sq7(c, V, T, do=HUSH7, mood='awe'); load7(c, V, T, dict(mood='heave' if q < .8 else 'lean_'), pim=dict(mood='awe'), gao=dict(mood='awe'), w=1. if q < .1 else 0.); p = swing_(1.); p.update(nh=tuple(lerp(v2(33, 71), v2(22, 60), k)), fh=tuple(lerp(v2(27, 69), v2(6, 52), k)), lean=lerp(16, -4, k), ang=lerp(-5, 30, k), hip=tuple(lerp(v2(7, 39), v2(-2, 44), k)), hold=stub, mood='rage' if q < .2 else 'awe' if q < .7 else 'ashen', look=(.8, .4) if q < .9 else (.5, -.2)); old7(c, V, ALX + 8 * k, -1, p, T, .48); chips(c, V, q + .12)
P96 = .5
def en_you(c, u, q, T):   # DAIN: That was you. Just you.
    t = talk_(96, T); dark7(c, T); face(c, 'dain', 0, 5 - 4 * u, 1.10 + .07 * ease(u), DIM(.16, .34, (10, 12, 44)), (255, 206, 138), mend=1., lid=.58, look=0, brow=-.55, mouth=(7 if t else 0)); petals(c, T, 3)
def en_alone(c, u, q, T):   # No one helping. One old man in a big square
    V = aim(70, 98, .80 - .05 * ease(u), 132); sq7(c, V, T, do=HUSH7, mood='still'); load7(c, V, T, dict(mood='vow' if talk_(96, T) else 'vow_s', look=(.8, .4))); old7(c, V, ALX + 8, -1, dict(nh=(22, 58), fh=(4, 46), lean=-3, ang=24, prop=1, hold=stub, mood='ashen', look=(-.6, .3)), T, .5); chips(c, V, 9.)
HITS = (.95, 2.0, 3.2)
def en_fists(c, u, q, T):   # again, and again. Nothing
    V = aim(34, 66, 2.0 + .16 * ease(u), 138); i = sum(q >= h for h in HITS); hit = max([0.] + [np.exp(-8 * (q - h)) for h in HITS if q >= h]); shake(1.6 * hit); sq7(c, V, T, do=HUSH7, mood='still'); load7(c, V, T, dict(mood='lean_' if i < 2 else 'sorry', look=(.8, .4), wind=.12 + .5 * hit, blink=0), pim=dict(mood='cross_s', look=(.8, .6)), gao=dict(mood='awe'))
    nx = next((h for h in HITS if h > q), None); b = 0. if nx is None else ease((q - (HITS[i - 1] + .25 if i else .15)) / max(.1, nx - .14 - (HITS[i - 1] + .25 if i else .15))); s = 0. if nx is None else np.clip((q - nx + .1) / .1, 0, 1); rest = 1 - sm_(.25, .6, q - HITS[i - 1]) if i else 0.; k = max(rest, s ** 2); back = b * (1 - s)
    age = .5 + .14 * i + (.16 * sm_(HITS[2], HITS[2] + 1.2, q) if i == 3 else 0); tired = sm_(HITS[2] + .3, HITS[2] + 1.2, q); nh = lerp(lerp(v2(16, 52), v2(-10, 62), back), v2(31, 45), k); nh = lerp(nh, v2(17, 54), tired); old7(c, V, 66 + 3 * back, -1, dict(nh=tuple(nh), fh=tuple(lerp(v2(15, 54), v2(18, 50), tired)), hip=(5 * k - 3 * back, 43 - 3 * tired), lean=10 * k - 8 * back + 10 * tired, twist=.7 * k - .8 * back, prop=None, mood=('hate' if i < 1 else 'rage' if i < 2 else 'strain') if tired < .3 else 'ashen', look=(.8, .2) if tired < .3 else (.5, -.8), nf=(-12, 0), ff=(13, 0), head=14 * tired), T, age)
    if hit > .25:
        with big(c) as p: X, Y = V.at((34, 45), -6); FX.puffs(p, X, Y, 9 * V.s, 1 - hit, 5, i, 0, .2, SI.CLOUD7, size=.22, flat=.6)
def en_old(c, u, q, T):   # his hands. The paint goes, and the thousand years are under it
    with big(c) as p: grad(c, (-60, -60, 540, 340), ('0a1038', '20205c', '4a3468'), [0, .6, 1.]); [p.dot(x, y, r, (170, 110, 90), .32) for x, y, r in ((50, 50, 15), (96, 84, 9), (420, 62, 16), (378, 30, 9))]
    k = sm_(.3, 1.9, q); sk = tuple(mix_(a, b, k) for a, b in zip(((92, 50, 20), (214, 160, 66), (252, 214, 112), (255, 246, 196)), ((66, 42, 46), (160, 122, 108), (210, 178, 158), (240, 220, 202)))); tr = (.3 + 1.2 * k) * np.sin(q * 37)
    c.save(); c.scale(4, 4); c.translate(240, 150 + tr); c.scale(1.35, -1.35); p = AN.Pen(c, -1, .8); F = lambda P_, r, m=sk: p.part(p.tube(P_, r), m, 3, 1.)
    for s in (-1, 1):   # both of them, palms to him, backs to us
        o = v2(s * 74, 0); w = 1 - .20 * k; F([o + (s * 40, -190), o + (s * 16, -96), o + (s * 4, -52)], (40, 34, 25 * w), tuple(mix_(a, b, k * .8) for a, b in zip(PAINT7, STEEL7))); [F([o + (x, -8 + 2 * k), o + (x * 1.25 + s * 1, 28 + l * .5), o + (x * 1.32 - s * 3 * k * np.sign(x) * s, 52 + l - 9 * k)], (9.4 * w, 8.4 * w, 6.4 * w)) for x, l in ((-24 * s * -1, 2), (-8 * s * -1, 14), (8 * s * -1, 12), (23 * s * -1, -2))]
        F([o + (-s * 22, -26), o + (-s * 42, -6), o + (-s * 46, 20 - 5 * k)], (11 * w, 9 * w, 7 * w)); q_ = p.path([o + (-31 * w, -46), o + (-34 * w, -14), o + (-28 * w, 10), o + (0, 16), o + (30 * w, 8), o + (34 * w, -16), o + (26 * w, -50), o + (0, -58)], 1); p.part(q_, sk, 6, 1.4); p.clip(q_)
        [p.stroke([o + (x, 12), o + (x * .8 + 3 * np.sin(x), -14), o + (x * .5, -44)], 2.2, sk[1], .9 * k) for x in (-22, -7, 8, 22)]; [p.stroke([o + (x, 2), o + (x * .7 + 5, -20), o + (x * .6 - 2, -46)], 1.3, (120, 126, 168), .75 * k) for x in (-13, 15)]; [p.dot(*(o + (a * 24, -18 + 20 * b)), 1.5 + r, sk[1], .8 * k) for a, b, r in R_(3 + s).uniform(-1, 1, (7, 3))]; p.c.restore(); [p.stroke([o + (x - 5, 31 + l), o + (x, 33 + l), o + (x + 5, 31 + l)], 1., sk[0], .7 * k) for x, l in ((-27, 2), (-9, 8), (10, 8), (27, 0))]
    c.restore()
    with big(c) as p:
        for i, (a, b, r, e) in enumerate(R_(9).uniform(0, 1, (40, 4))):   # the gold paint comes off in flakes
            g = (q - .35 - 1.3 * b) / 1.1
            if 0 < g < 1: x, y = 100 + 280 * a + 14 * np.sin(5 * g + 9 * e), 110 + 80 * b + 190 * g * g; w = A(360 * e + 400 * g); p.fill(p.path([v2(x, y) + w * (3 + 4 * r), v2(x, y) + v2(-w[1], w[0]) * 2.4, v2(x, y) - w * (2 + 3 * r), v2(x, y) - v2(-w[1], w[0]) * 2.4 * abs(np.cos(7 * g))], 0), (255, 214, 104), 1 - g ** 5)
P97 = .5
def en_never(c, u, q, T):   # DAIN: A thousand years, Aldric. And you never once practised.
    b = P97 + part_(97, 1); t = talk_(97, T); V = aim(lerp(34, 40, u), 66, 2.3 + .16 * ease(u), 138); sq7(c, V, T, do=HUSH7, mood='still'); load7(c, V, T, dict(mood='sorry_t' if t else 'sorry', look=(.8, .2), head=-34 + 4 * np.sin(np.pi * u)), pim=dict(mood='still'), gao=dict(mood='still')); a = sm_(b + .4 * d_(97), b + .4 * d_(97) + .6, q); old7(c, V, 80, -1, dict(nh=(18, 52 - 4 * a), fh=(20, 48 - 4 * a), hip=(-1, 41 - 3 * a), lean=14 + 8 * a, head=16 + 6 * a, prop=None, mood='ashen' if q < b + .5 else 'spent', look=(.5, -.9) if q < .9 or q > b + 1.2 else (.8, .1), nf=(-10, 0), ff=(10, 0)), T, .95)
PIMX, GAOX, DUX = -70., -36., -108.   # where the children and Runa stand from now on
def en_down(c, u, q, T):   # he sets the golden man down, carefully, as one sets down a cup
    k = ease((q - .35) / 1.5); l = np.sin(np.pi * np.clip((q - .1) / .7, 0, 1)); V = aim(lerp(20, 6, k), 74, 1.34, 138); sq7(c, V, T, do=HUSH7, mood=('awe', 'glad', 'awe')); z = lerp(14, 56, k); land = .1 + 1.75
    z <= 30 or statue7(c, V, T, lerp(62, 92, k), lerp(101, 40, k) + 8 * l, 90, z); out = ease((q - .9) / 1.1)
    if out <= 0: SI.kids(c, V, T, [dict(SI.HUG[0], mood='awe'), dict(SI.HUG[1], mood='awe')])
    else:
        for w, x0, x1, zz, m_ in (('gao', SI.KIDS[1], GAOX, 8, 'relief'), ('pim', SI.KIDS[0], PIMX, 4, 'proud')): wk = walk(1.4 * out, w) if out < 1 else dict(hip=(0, 45), **ON_); h = ease(out / .3); who(c, V, w, lerp(x0, x1, out), 1 if out >= 1 or x1 > x0 else -1, dict(P(), prop=None, **{a: wk[a] for a in ('nf', 'ff')}, hip=(0, lerp(21, wk['hip'][1], h)), lean=lerp(14, 3, h), nh=(11, lerp(30, 45, h)), fh=(6, lerp(26, 42, h)), mood=m_, look=(.8, .4)), T, zz, NIGHT7)
    r = ease((q - 1.75) / .6); a = {z_: tuple(lerp(v2(*HOLD7[z_]), v2(*b), k)) for z_, b in dict(hip=(0, 37), nh=(20, 46), fh=(28, 44), nf=(-15, 0), ff=(15, 0)).items()}; a = {z_: tuple(lerp(v2(*b), v2(*dict(hip=(0, 45), nh=(9, 42), fh=(-2, 41), nf=(-8, 0), ff=(8, 0))[z_]), r)) for z_, b in a.items()}; dnb(c, V, 0, 1, dict(a, bend=12 * (1 - r), lean=lerp(lerp(47, 32, k), 1, r) - 9 * l, head=lerp(lerp(-34, 0, k), 0, r), mood='heave' if q < .8 else 'focus' if r < .5 else 'calm', look=(.7, -.2)), T); old7(c, V, 122, -1, dict(nh=(16, 46), fh=(19, 42), hip=(-3, 36), lean=22, head=18, prop=None, mood='spent', look=(.4, -1), nf=(-10, 0), ff=(10, 0)), T, 1.); z <= 30 and statue7(c, V, T, lerp(62, 92, k), lerp(101, 40, k) + 8 * l, 90, z)
    if 0 < q - 1.82 < .7:
        with big(c) as p: [FX.puffs(p, *V.at((x, 2), 40), 20 * V.s, (q - 1.82) / .7, 6, i, 0, .25, SI.CLOUD7, size=.24, flat=.35) for i, x in enumerate((-96, 40))]
# ---- who stood in front
SR.person('voss7', 'grey', AN.BACK['voss'], AN.FRONT['voss'], AN.IRIS['voss'], AN.BUILD['voss'], AN.WEAR['voss'], 0, 1, SR.beard('grey')); SG, VG = 262., 232.
def olds(c, V, T, sp, vp, sx=SG, vx=VG, y=(SH_, SH_)):   # Seris and Voss on his stage
    W = up_(V, y[1], 50); SR.one_(c, W, 'voss7', vx, 1, dict(P(), **{**dict(prop=None, nh=(24, 52), fh=(8, 40), lean=8, mood='sorry', look=(.7, -.1), blink=blink(T, 4), wind=.05), **ON_, **vp}), T, 50, NIGHT7); seris6(c, up_(V, y[0], 46), sx, 1, dict(P(), **{**dict(nh=(12, 46), fh=(-4, 42), lean=7, mood='spent', look=(.6, 0)), **ON_, **sp}), T, 46, NIGHT7)
def en_climb(c, u, q, T):   # two old people, three steps
    k = ease(q / 2.4); sx, vx = lerp(150, 262, k), lerp(120, 232, k); V = aim(lerp(178, 226, k), 84, 1.62 + .08 * u, 140); sq7(c, V, T, do=HUSH7, mood='still'); w = walk((sx - 150) / 36, 'kaen'); m = {a: (w[a][0] * .8, w[a][1]) for a in ('nf', 'ff')} if k < .99 else {}; olds(c, V, T, dict(m, lean=13, head=4, mood='spent', look=(.7, -.5)), dict(m, lean=12, look=(.8, -.2)), sx, vx, (step7(sx), step7(vx)))
P98 = .4
def en_five(c, u, q, T):   # SERIS: There were five of us.
    V = aim(250, 92, 2.5 + .1 * ease(u), 138); sq7(c, V, T, do=HUSH7, mood='still'); t = talk_(98, T); olds(c, V, T, dict(mood='sorry_t' if t else 'sorry', look=(.5, .1), lean=4, head=-4, d=1), dict(mood='sorry', look=(.5, -.6), head=8))
def en_front(c, u, q, T):   # He stood in front.
    V = aim(-26, 66, 2.05 + .12 * u, 138); sq7(c, V, T, do=HUSH7, mood=('awe', 'glad', 'awe')); statue7(c, V, T, 92, 40, 90, 56)
    who(c, V, 'gao', GAOX, 1, dict(P(), prop=None, **ON_, nh=(8, 42), fh=(2, 41), mood='awe', look=(.8, .3)), T, 8, NIGHT7); who(c, V, 'pim', PIMX, 1, dict(P(), prop=None, **ON_, nh=(24, 52), fh=(4, 41), mood='proud', look=(.8, .8)), T, 4, NIGHT7); dnb(c, V, 0, 1, dict(**ON_, nh=(4, 41), fh=(-4, 41), mood='unsure' if q > .5 else 'awe', look=(.9, .5) if q < .7 else (.3, -.7), head=6 * sm_(.6, 1., q)), T)
def en_ran(c, u, q, T):   # We ran. And nobody in the square says a word
    V = aim(SG - 6, 104, 3.3 - .2 * ease(u), 140)
    with soft(c, 4): sq7(c, V, T, do=HUSH7, mood='still')
    t = talk_(98, T); olds(c, V, T, dict(mood='sorry_t' if t else 'spent', look=(.5, 0) if q < 1.1 else (.2, -1), lean=5, head=0 if q < 1.1 else 9 * sm_(1.1, 1.6, q)), dict(mood='spent', look=(.5, -.9), head=14, blink=q > .9))
def dusty(c, f):   # she was under the whole city
    c.saveLayer(None, None); f(); c.drawColor(C4((34, 28, 44), .40), skia.BlendMode.kSrcATop); c.restore()
def shield7(p, k=1., dents=1, T=0.):   # his old shield from the front; ten years are in it. The biggest dent is a fist of stone
    c = p.c; c.save(); c.scale(k, k); AN.weapon(AN.Pen(c, p.lx, .5), 'dain')
    if dents:
        def dent(x, y, r, f=1.): p.fill(p.path([(x + r * np.cos(a), y + .8 * r * np.sin(a)) for a in np.linspace(0, 6.28, 13)[:-1]], 1), (30, 16, 26), .62 * f); p.fill(p.path([(x + r * np.cos(a), y + .8 * r * np.sin(a)) for a in np.linspace(3.5, 5.9, 8)] + [(x + .74 * r * np.cos(a), y + .5 * r * np.sin(a)) for a in np.linspace(5.9, 3.5, 8)], 1), (255, 224, 170), .85 * f)
        [dent(x, y, r) for x, y, r in ((-12, 9.4, 1.5), (-13.4, -3.4, 1.1), (-9, -11.4, 1.7), (-3.4, 14.6, 1.1), (13.6, -7.6, 1.2), (3.6, -14.6, 1.3), (-15.6, 2.8, .9), (-6.6, 12.2, .8), (11.4, -12, .9), (-4.6, -15.6, .8))]; [p.stroke([a, b], .5, (34, 18, 26)) or p.stroke([v2(*a) + (.3, -.4), v2(*b) + (.3, -.4)], .25, (255, 220, 170), .8) for a, b in (((-16, 7), (-10, 3.6)), ((-4, -9), (-10, -6)), ((1, -17), (7, -11.6)), ((-9, 15), (-7, 8)))]
        q = p.path([(-1.4, 4.4), (-1.8, 9.6), (.6, 12.2), (2.2, 10.8), (4.2, 12.9), (6.2, 11.2), (8.4, 12.5), (10., 10.3), (12.4, 10.9), (13.6, 7.6), (12.8, 1.6), (10, -2.4), (3.6, -2.8), (-.4, -.4)], 1); p.fill(q, (22, 12, 24), .90); p.clip(q); [p.dot(x, y, 2.5, (74, 48, 46), .9) for x, y in ((.8, 9.2), (4.3, 9.9), (8.1, 9.5), (11.5, 8.1))]; [p.stroke([(x, y), (x + .3, y - 5.4)], .8, (12, 6, 16)) for x, y in ((2.5, 11), (6.2, 11.4), (9.9, 10.6))]; p.c.restore(); p.stroke([(-1.4, 5), (-.4, -.4), (3.6, -2.8), (10, -2.4), (12.8, 1.6), (13.6, 7.6), (12.4, 10.6)], .5, (236, 180, 130)); [p.stroke([a, b, e], .5, (24, 12, 22), 1, 0) for a, b, e in (((-1.6, 8), (-4.6, 9.4), (-6, 7.6)), ((13.4, 4), (15, 3.2), (16.4, 4.6)), ((6, -2.8), (5.4, -6), (7.2, -8.6)))]
    c.restore()
on_arm = lambda p, t=0., w=0.: shield7(p, 1., 1)
def en_runa(c, u, q, T):   # out of the ground, black with dust
    k = ease((q - .2) / 1.5); y = lerp(-64, 0, k); V = aim(DUX + 16, lerp(34, 56, k), 2.15, 142)
    with soft(c, 3): sq7(c, V, T, do=HUSH7, mood='awe')
    st = ease((q - 1.7) / .5)
    def her(): ru7(c, up_(V, y), DUX + 2 * k, 1, dict(hip=(0, 45 - 3 * np.sin(np.pi * k)), **(dict(nf=(-6, 0), ff=(7, 7 * np.sin(np.pi * k)))), nh=tuple(lerp(v2(17, 66), v2(16, 54), st)), fh=tuple(lerp(v2(20, 62), v2(5, 42), st)), ang=0, prop=1, hold=on_arm, lean=lerp(12, 2, k), head=lerp(-6, 0, k), mood='focus' if q < 1.6 else 'vow_s', look=(.5, .8) if q < 1.2 else (.8, .1)), T, 0, sh=.36 * (k > .97))
    c.save(); X, Y = V.at((0, 2)); c.clipRect(skia.Rect.MakeLTRB(-400, -400, 2400, float(4 * Y))) if k < .97 else None; dusty(c, her); c.restore();
    with big(c) as p: [FX.puffs(p, *V.at((DUX + x, 4), 0), 16 * V.s, np.clip((q - t0) / .8, 0, 1), 5, i, 0, .3, SI.CLOUD7, size=.22, flat=.5) for i, (x, t0) in enumerate(((-20, .3), (22, .6), (4, 1.))) if 0 < q - t0 < .8]
def en_shield(c, u, q, T):   # she turns it round. Every dent of ten years
    tu = ease((q + .12) / .75); k = lerp(1.25, 1.5, ease((q - .9) / 2.2)); V = aim(-90, 60, 1.6, 138)
    with soft(c, 8): sq7(c, V, T, do=HUSH7, mood='still')
    sx = np.sin(np.pi / 2 * tu); x, y = 240 - 24 * sm_(.9, 2.5, q), 136 + 12 * sm_(.9, 2.5, q); sk = SR.WHO3['runa'][0]
    if 1:
        c.save(); c.scale(4, 4); c.translate(float(x), float(y)); c.scale(float(max(.05, sx)) * 5.4 * k / 1.25, -5.4 * k / 1.25); p = AN.Pen(c, -1, .16); c.saveLayer(None, None); shield7(p, 1., 1); c.drawColor(C4((34, 28, 44), .20), skia.BlendMode.kSrcATop); c.restore()
        q_ = p.path([A(a) * 19 for a in range(0, 360, 12)], 1); p.clip(q_); X = lerp(-40, 7, ease((q - .8) / 1.6)); p.glow(X, 6, 15, (255, 220, 150), .55); p.c.restore(); c.restore()
        if tu > .8:   # her hands on the rim
            c.save(); c.scale(4, 4); c.translate(float(x), float(y)); c.scale(1, -1); p = AN.Pen(c, -1, .8); R = 19.2 * 5.4 * k / 1.25; F = lambda P_, r, m: p.part(p.tube(P_, r), m, 3, 1.)
            for s in (-1, 1): o = v2(s * R * .95, -R * .36); F([o + (s * 110, -80), o + (s * 56, -34), o + (s * 20, -8)], (30, 24, 17), 'milk'); [F([o + (s * 14, 12 - 10 * j), o + (s * 2, 12 - 10 * j), o + (-s * 9, 10 - 10 * j)], (6.4, 6.2, 5.2), sk) for j in range(4)]; [p.dot(*(o + (s * a, b)), 2., (50, 38, 50), .6) for a, b in ((10, 8), (18, -6), (4, -14))]
            c.restore()
P99 = .9
def en_told(c, u, q, T):   # PIM: I told you.
    V = aim(PIMX - 20, 50, 2.5 + .12 * ease(u), 138); sq7(c, V, T, do=HUSH7, mood=('awe', 'glad', 'sorry')); t = talk_(99, T); dusty(c, lambda: ru7(c, V, DUX, 1, dict(**ON_, nh=(18, 56), fh=(8, 40), ang=0, prop=1, hold=on_arm, mood='soft' if q > P99 + .9 else 'smile', look=(.7, -.4)), T, 2)); who(c, V, 'gao', GAOX + 2, 1, dict(P(), prop=None, **ON_, nh=(14, 66), fh=(17, 60), mood='hurt', look=(.7, 0)), T, 10, NIGHT7)
    k = ease((q - .2) / .4); who(c, V, 'pim', PIMX + 6, 1, dict(P(), prop=None, **ON_, nh=(13, 51 - 2 * k), fh=(14, 47), lean=-3, head=-5 + 4 * np.sin(np.pi * np.clip((q - P99) / .9, 0, 1)), mood='cross' if t else 'cross_s', look=(.6, .2), blink=q > P99 + d_(99) and (q - P99 - d_(99)) < .2), T, -6, NIGHT7)
KNOCK = .55
def en_knock(c, u, q, T):   # KNOCK. Not soft
    f = q - KNOCK; V = aim(20, 78, .92, 116); k = np.clip(f / .5, 0, 1) ** .7 if f > 0 else 0; f > 0 and shake(9 * np.exp(-2.2 * f) + 1.5); hop = 5 * np.exp(-5 * f) * abs(np.sin(f * 16)) * (f > 0); W = up_(V, hop); sw = 20 * np.exp(-1.2 * f) * np.sin(f * 9) * (f > 0); sq7(c, V, T, do=HUSH7, mood='still' if f < 0 else 'scared'); statue7(c, V, T, 92, 40, 90, 56)
    L = [(-400 + 40 * i, -90 + (9 if i % 2 else -9) + 8 * np.sin(i * 2.1) + 1.6 * (i - 10)) for i in range(21)]; w = [(30 + 16 * abs(np.sin(i * 1.7 + .5))) * ease((f - .012 * abs(i - 10) * 2) / .55) if f > 0 else 0 for i in range(21)]
    if f > 0:
        with big(c) as p:
            J = R_(12).uniform(-5, 5, (21, 4)); far = [V.at((x + a, 0), z + h * .62) for (x, z), h, (a, *_) in zip(L, w, J)]; near = [V.at((x + b, 0), z - h * .62) for (x, z), h, (_, b, *_) in zip(L, w, J)]; q_ = p.path(far + near[::-1], 0); p.fill(q_, (10, 6, 22)); p.clip(q_); [p.fill(p.path([v2(*a), v2(*b), v2(*b) + (0, (8 + 3 * (i % 3)) * V.s), v2(*a) + (0, (8 + 3 * ((i + 2) % 3)) * V.s)], 0), (70, 62, 110) if i % 2 else (52, 46, 92)) for i, (a, b) in enumerate(zip(far, far[1:]))]; p.c.restore(); p.clip(q_); [FX.plus(p, p.tube([(x + 6, y + 16 * V.s), (x + 30, y + 15 * V.s)], (5, 5)), (255, 60, 40), .30 * ease(f / .8), 8) for x, y in far[::2]]; p.c.restore(); [p.stroke([near[i], V.at((L[i][0] + 9, 0), L[i][1] - w[i] * .62 - 12), V.at((L[i][0] - 4, 0), L[i][1] - w[i] * .62 - 26)], 1., (16, 14, 44), min(1, 3 * f), 0) for i in range(2, 20, 3)]; p.stroke(near, 1.6, (150, 140, 190), .9, 0); p.stroke(far, 1.2, (20, 16, 50), 1, 0)
    low = dict(nf=(-12, 0), ff=(13, 0), hip=(0, 38)) if f > 0 else ON_; lo = -1. if f > 0 else 0.
    who(c, W, 'gao', GAOX, 1, dict(P(), prop=None, **low, nh=(14, 50), fh=(8, 46), mood='awe' if f < 0 else 'scared', look=(.6, lo)), T, -34, NIGHT7); ru = dict(**low, nh=(18, 56), fh=(8, 42), ang=0, prop=1, hold=on_arm, mood='soft' if f < -.2 else 'vow_s', look=(.7, lo)); dusty(c, lambda: ru7(c, W, DUX, 1, ru, T, -30)); who(c, W, 'pim', PIMX, 1, dict(P(), prop=None, **low, nh=(12, 46), fh=(16, 47), mood='cross_s' if f < 0 else 'scared', look=(.6, lo)), T, -38, NIGHT7)
    SI.dn(c, W, 6, 1, dict(P(), **low, nh=(10, 42), fh=(-3, 41), mood='calm' if f < 0 else 'stern', look=(.5, lo), head=8 if f > 0 else 0, wind=.1 + .6 * k), T, 2, -32); old7(c, W, 132, -1, dict(low, nh=(14, 44), fh=(18, 42), lean=14, head=10, prop=None, mood='spent' if f < 0 else 'ashen', look=(.4, -1)), T, 1., z=-30); olds(c, V, T, dict(mood='spent' if f < 0 else 'dread', look=(.6, lo)), dict(mood='spent' if f < 0 else 'worry', look=(.6, lo)))
    if f > 0:
        with big(c) as p: [RB.chunks(p, V, x, 6, f, 9, i + 3, .9, 2.6, RB.COLD_[:3]) for i, x in enumerate((-210, 60, 190))]
# ---- the list
c87, a96, a98, b98 = part_(87, 2), part_(96, 2), part_(98, 1), part_(98, 2); P87 = .3
SHOTS_ = [('rf_up', P85 + d_(85) + .35, rf_up), ('rf_know', .35 + d_(86) + .7, rf_know), ('rf_ring', P87 + c87, rf_ring), ('rf_people', d_(87) - c87 + 1.0, rf_people), ('rf_front', P88 + d_(88) + .5, rf_front), ('rf_pack', 2.7, rf_pack),
          ('jb_drums', 3.9, jb_drums), ('jb_speech', P89 + d_(89) + .6, jb_speech), ('jb_swish', 3.0, jb_swish), ('jb_part', 3.9, jb_part), ('jb_look', P90 + d_(90) + .5, jb_look), ('jb_thousand', P91 + d_(91) + .6, jb_thousand), ('jb_laugh', 2.3, jb_laugh), ('jb_circle', 3.0, jb_circle), ('jb_grey', 3.3, jb_grey), ('jb_lock', P92 + d_(92) + .6, jb_lock),
          ('en_lift', 2.2, en_lift), ('en_stroke', 2.7, en_stroke), ('en_stop', 2.5, en_stop), ('en_hands', 1.5, en_hands), ('en_swing', .84, en_swing), ('en_straw', 4.2, en_straw), ('en_break', 2.3, en_break), ('en_you', P96 + a96, en_you), ('en_alone', d_(96) - a96 + 1.0, en_alone), ('en_fists', 4.6, en_fists), ('en_old', 2.5, en_old), ('en_never', P97 + d_(97) + .8, en_never), ('en_down', 3.0, en_down),
          ('en_climb', 2.7, en_climb), ('en_five', P98 + a98, en_five), ('en_front', b98 - a98, en_front), ('en_ran', d_(98) - b98 + 1.9, en_ran), ('en_runa', 2.9, en_runa), ('en_shield', 3.4, en_shield), ('en_told', P99 + d_(99) + .7, en_told), ('en_knock', 2.6, en_knock)]
SAY_ = [('rf_up', P85, 85), ('rf_know', .35, 86), ('rf_ring', P87, 87), ('rf_front', P88, 88), ('jb_speech', P89, 89), ('jb_look', P90, 90), ('jb_thousand', P91, 91), ('jb_lock', P92, 92), ('en_you', P96, 96), ('en_never', P97, 97), ('en_five', P98, 98), ('en_told', P99, 99)]
CUES_ = [('rf_up', 0., 'high up, soft wind, the city far below like the sea; until "rf_pack"'), ('rf_up', .1, 'light steps on roof tiles, five'), ('rf_up', 1.9, 'she sits down, cloth'), ('rf_people', 0., 'close: a street in the evening, a child laughs, a paper lantern creaks'), ('rf_people', 1.05, 'a small hook, click'), ('rf_pack', .6, 'a small jar on cloth'), ('rf_pack', 1.4, 'a thin brush beside it'), ('rf_pack', 1.9, 'cloth is folded over; far away the first drum of the jubilee, already'),
         ('jb_drums', 0., 'two big drums, a whole city cheering; until the end of "jb_speech"'), ('jb_speech', 0., 'his voice comes back from the houses'), ('jb_swish', 0., 'the crowd goes quiet within half a second'), *[('jb_swish', round(t, 2), 'a broom on stone: swish') for t in (.45, 1.57, 2.69)], ('jb_part', 0., 'only the broom, every 1.1 s, and many careful feet'), ('jb_look', 0., 'nothing'), ('jb_laugh', .1, 'one man laughs in a silent square'), ('jb_laugh', 1.35, 'a sword is set into stone, deep bell'),
         ('jb_circle', .15, 'lanterns catch in a ring, a tone that climbs'), ('jb_grey', .5, 'the tone swallows all voices; gold like running sand'), ('jb_lock', 0., 'the gold roars behind him, low, under the voice'),
         ('en_lift', 0., 'the roar at its loudest'), ('en_stroke', 0., 'under the earth: the roar close by, and one small brush'), ('en_stroke', 1.9, 'the roar stops as if a door had closed'), ('en_stop', .7, 'a soft warm chord, a thousand people at once'), ('en_swing', .62, 'a great sword through the air'), ('en_straw', 0., 'NOTHING for 2.5 seconds. Only one tiny tick at 0.05'), ('en_straw', 1.75, 'steel, a hair crack, then two more'), ('en_straw', 2.55, 'the sword breaks: bright, clean, beautiful, long ring'), ('en_break', .85, 'pieces land on stone, one after the other'),
         *[('en_fists', h, 'a fist on something that does not move, dull' + (', weaker' if i == 2 else '')) for i, h in enumerate(HITS)], ('en_old', .4, 'flakes of gold, like dry leaves'), ('en_down', 1.82, 'something very heavy is set down gently'), ('en_climb', .3, 'two old people on three steps, a stick of breath between them, nobody else makes a sound'), ('en_ran', 1.2, 'silence, really nothing'), ('en_runa', .2, 'a lid scrapes, dust runs'), ('en_shield', .1, 'the old shield turns, leather creaks'), ('en_shield', 1.1, 'one low note for the biggest dent'), ('en_knock', KNOCK, 'KNOCK. From below, as big as the city'), ('en_knock', KNOCK + .1, 'the square tears from end to end, stones fall into it')]
if __name__ == '__main__':
    n_ = {n: l for n, l, _ in SHOTS_}; bad = [(n, a) for n, a, *_ in CUES_ if not 0 <= a < n_.get(n, 0)]; assert not bad, bad; assert len(n_) == len(SHOTS_) and all(n in n_ for n, *_ in SAY_) and all(l > .6 for l in n_.values()), n_
    print('ok', len(SHOTS_), 'shots', {k: round(sum(l for n, l in n_.items() if n[:2] == k), 1) for k in ('rf', 'jb', 'en')})
