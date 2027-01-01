# "Full power", 17:40 of SCRIPT_3.md: the last two seals burst, seven stars at once. One palm for the hand that fell on her, one blow for the hand, one for the crown, and then SEVENTH STAR.
#   f(c, u, q, T), shots in the order they play, prefix po_. 120 beats a minute like siege.py (B7 = .5), every blow has a name and lies on a quarter beat. He stands left of RUNA, at X8; the thing is behind everything, at TX8.   python3 stars.py = self-check
from stands import *
from below8 import *
import cv2, siege as SI, names as NA
from siege import B7, bump, bear7, SQ7, CLOUD7, AIR7
from opening_anime import gather
NA.KIND['SEVENTH STAR!'] = 'star'; NA.PLACE['SEVENTH STAR!'] = dict(rows=['SEVENTH', 'STAR'], at=[(110, -200), (330, 150)], cy=500, size=320, ang=-7.)
INK2.setdefault('seris', (224, 200, 255))   # her first line in this part
X8, TX8 = -130., 60.
STAR_ = ((16, 20, 92), (58, 104, 240), (168, 214, 255), (255, 255, 255)); SHINE8 = (((190, 214, 255), .12), ((60, 80, 190), .10), ((14, 16, 70), .34)); BLAZE8 = (((220, 232, 255), .20), ((90, 110, 230), .10), ((16, 18, 84), .22)); PL.RIM.update({SHINE8: (226, 238, 255), BLAZE8: (255, 255, 255)})
AN.MOOD.update(iron=(.80, .55, -.5, 'line'), iron_t=(1., 1.25, -.8, 'roar'), in8=(0, .1, .2, 'line'), awe8=(1.25, -.7, 1.2, 'small'), awe8_t=(1.2, -.9, 1.2, 'o'))
def cracks8(a):   # the gold that closed his cracks burns through: neck, chest, along the arm
    def f(p, nk, U, sd, hc, hu, hs, hip, w, t, *z):
        n = v2(U[1], -U[0]); m = [[nk + U * 2 + n * 2, nk - U * 4 + n * 4, nk - U * 7 + n * 1, nk - U * 13 + n * 4, hip + U * 8 + n * 1], [nk - U * 7 + n * 1, nk - U * 9 - n * 4, nk - U * 14 - n * 5]]; fl = .85 + .15 * np.sin(t * 9)
        for l in m: p.glow(*l[1], 15, (255, 190, 70), .7 * a * fl); p.stroke(l, 1.5, (110, 50, 14), a, 0); p.stroke(l, .95, (255, 200, 80), a, 0); p.stroke(l, .4, (255, 250, 220), a, 0)
    return f
SWORD = lambda n: OA.held(legend, 12, .68, lit=n)
def d8(c, V, x, d, p, T, arm=None, a=1., z=0., tone=SHINE8, **k):   # him now: no scarf, gold light in the cracks. arm = what is in his near hand
    p = {**P(), 'mood': 'iron', 'wind': .5, 'blink': 0, **dict(p)}; SI.up(p); p['over'] = cracks8(a) if a > .02 and not 105 < p.get('yaw', 0) % 360 < 255 else p.pop('over', None); p = {n: v for n, v in p.items() if v is not None}
    if a > .02:
        with big(c) as q: X, Y = V.at((x, p['hip'][1] + 14), z); q.glow(X, Y, 120 * V.s * (1 + .05 * np.sin(T * 11)), (110, 150, 255), .6 * a); q.glow(X, Y, 50 * V.s, (255, 214, 120), .45 * a)
    with bare8(): man(c, V, 'kaen', x, d, later(p, arm, T, ang=p.get('ang', 0)) if arm else {**p, 'prop': None, 'cuff': 1}, T, z, tone)
def rise8(c, V, T, y=0., wide=0., open=1., look=(-.7, -.5), gone=0, rot=0., lit=1., z=150., x=TX8, k=1.):   # eye and crown, over the roofs
    dark8(c, V, x, 235 + y, 300 * k, 210 * k, z, .96); crown8(c, V, T, x, 318 + y, rot, z, 1.15 * k, lit, gone); eye8(c, V, T, x, 236 + y, 66 * k, open, look, z, lit, wide)
def stop8(c, V, T0, lift=0.): 
    with big(c) as p: flakes(p, T0 - lift, V.cx * V.s * .3, 6.)
HALO = lambda p, X, Y, r, a: [p.glow(X, Y, r, (110, 140, 255), .6 * a), p.glow(X, Y, r * .4, (230, 238, 255), .7 * a)]
def night8(c, V, T, blur=0, snow_t=None, z=1., **k):   # the square, people far back, nobody between him and it
    def f(c_=c): square8(c_, V, T, snow_t=snow_t, **k)
    if blur:
        s = skia.Surface(1080, 660); q = s.getCanvas(); q.translate(60, 60); q.scale(.5, .5)
        with soft(q, blur): f(q)
        c.drawImageRect(s.makeImageSnapshot(), skia.Rect.MakeLTRB(-120, -120, 2040, 1200), skia.SamplingOptions(skia.FilterMode.kLinear))
    else: f()
# ---- 1: it is behind him. He looks at her
ROAR8 = 1.
def po_back(c, u, q, T):
    r = sm_(ROAR8 - .1, ROAR8 + .3, q) * (1 - .3 * sm_(2., 2.5, q)); V = aim(-22, 62, 1.5 + .06 * u, 150); shake(.5 + 5 * bump(q, ROAR8, 1, 1.6)); night8(c, V, T, 1.5, mid=lambda: None); rise8(c, View(V.cx, V.cy + 52, V.s * .62), T, 24, .8 * r, sm_(.1, .7, q) * (.8 + .3 * r), (-.5, -.9), z=90)
    sleeping8(c, V, T, .14, x=10, pm='scared'); d8(c, V, -44, 1, dict(hip=(0, 45), nf=(-7, 0), ff=(7, 0), lean=2, head=12, nh=(9, 41), fh=(-3, 41), look=(.6, -1), mood='numb' if q < 2. else 'in8', wind=.1 + 1. * r), T, a=.15)
    with big(c) as p: r > .05 and FX.streaks(p, T, 184, int(16 * r), (190, 204, 255), .4); flakes(p, T * (1 + 0), 40 - 300 * r * q, 30)
# ---- 2: the broom lies where he let it fall
GRIP8 = 1.
def po_take(c, u, q, T):
    k = ease(q / GRIP8); up_ = ease((q - GRIP8 - .2) / .7) ** 1.6; V = aim(-90, 18, 3.2, 150); night8(c, V, T, 13); snowbed(c, T, 176); shake(1.2 * bump(q, GRIP8, 1)); tr = .8 * np.sin(T * 47) * (q < GRIP8); g = ease((q - GRIP8 + .12) / .12)
    with big(c) as p: w_ = 1 - .7 * up_; p.fill(p.path([(60, 216), (210, 209), (430, 213), (430, 223), (210, 226), (60, 222)], 1), SNOW8[0], .55 * w_); f = (q - GRIP8) / .6; 0 < f < 1 and [FX.puffs(p, x, 216, 34, f, 6, 2, 0, .3, SNOW8, size=.2, flat=.35) for x in (130, 300)]
    o = v2(lerp(150, 196, k), lerp(36, 196, k) - 118 * up_ + tr); G0 = v2(202, 206); G_ = G0 + (o - (196, 196)) * (q > GRIP8); c.save(); c.translate(*(float(z * 4) for z in G_)); c.rotate(float(-24 * up_)); c.translate(*(float(-z * 4) for z in G0)); OA.upright(c, 430, 232, 3.5, lambda p, t, w: broom(p, t=t, seals=2, w=w), 82, t=T, w=.1); c.restore()
    c.save(); c.scale(4, 4); c.scale(1, -1); pen = AN.Pen(c, -1, .8); big_hand(pen, (o[0], -o[1] + 4 - 10 * g), (.52, -1.), 'skin', 'wrap', 1.02, -1, .05 + .95 * g); c.restore()
    with big(c) as p: flakes(p, T, 0, 8)
# ---- 3: they do not burn this time
BURST81, BURST82, LINE8 = .75, 1.25, 1.75
def po_burst(c, u, q, T):
    n = int(q < BURST81) + int(q < BURST82); g = q - LINE8; w = sm_(.2, BURST81, q) * (q < BURST82); tr = (.6 + w) * np.sin(T * 61) * (g < 0); shake(4 * bump(q, BURST81, 1) + 6 * bump(q, BURST82, 1) + 5 * bump(q, LINE8, 1, 4)); V = aim(X8 + 30, 66, 4., 130); night8(c, V, T, 10); SI.dark(c, .45)
    K_ = 2.2; o = v2(214 + tr, 288 if g < 0 else 279); lit = int(np.clip(g / .09 + 1, 0, 7)) if g >= 0 else 0
    with big(c) as p: HALO(p, 240, 130, 190, .25 * w + (.9 if g > 0 else 0)); g > 0 and FX.radial(p, 236, 130, T, 40, 120, (200, 220, 255), .35 * np.exp(-1.2 * g))
    if g < 0: OA.upright(c, *o, K_, broom, -10, t=T, seals=n, w=.2 + w)
    else: OA.upright(c, *o, K_, legend, -10, t=T * 0 + .9, lit=lit)
    c.save(); c.scale(4, 4); c.scale(1, -1); pen = AN.Pen(c, -1, .8); big_hand(pen, (o[0] + 20 + tr, -236), (-.2, 1.), 'skin', 'wrap', .78, 1, 1.); c.restore()
    with big(c) as p:
        for t0, i in ((BURST81, 1), (BURST82, 0)):   # the paper flies to pieces, blue fire behind it
            f = q - t0; r = np.radians(-10); at = v2((1 if i % 2 else -1) * 4.5, SEALP(i) - 5); X, Y = o + K_ * v2(at[0] * np.cos(r) - at[1] * np.sin(r), -(at[0] * np.sin(r) + at[1] * np.cos(r)))
            if 0 <= f < 1.2: f < .3 and FX.star(p, X, Y, 52, f / .3, STAR_, 3 + i, 9); [p.part(p.path([v2(X, Y) + A(a * 360) * (30 + 190 * b) * (1 - np.exp(-3 * f)) * (1.2, .9) + (0, 60 * f * f) + A(z + 500 * f * (k - .5)) * (3 + 4 * k) for z in (0, 100, 180, 280)], 0), 'white', 1., .5, .7) for a, b, k in R_(i + 2).uniform(0, 1, (15, 3))]
        if g >= 0:   # the wood flies off it like a shell
            f = g; [p.part(p.path([v2(o[0] + 30 * a + 120 * (1 - y_) * 0, 270 - 250 * y_) + v2((a - .5) * 620 * f, -60 * f + 420 * f * f) + A(z + 300 * f * (a - .5)) * v2(8 + 9 * k, 2.2) for z in (0, 90, 180, 270)], 0), 'wood', 1., .5, .7) for a, y_, k in R_(9).uniform(0, 1, (22, 3)) if f < 1]; f < .25 and FX.star(p, o[0] + 24, 130, 90, f / .25, STAR_, 5, 12)
# ---- 4: the snow stops in the air. Every window hums. The ground goes down under him
HALT8, SINK8 = .5, 1.5
def po_halt(c, u, q, T):
    T0 = T - max(0, q - HALT8); g = sm_(SINK8, 3., q); V = aim(X8 + 24, 72, 1.22 - .10 * ease(u), 140); hum = .5 * np.sin(T * 190) * (q > HALT8); shake(.5 * (q > HALT8) + 6 * bump(q, SINK8, 1, 3)); W = View(V.cx + hum, V.cy, V.s); night8(c, W, T0, 0, snow_t=T0 - .04 * g, mood='awe'); rise8(c, W, T0, 0, .6, 1., (-.9, -.6))
    with big(c) as p:
        for a, b in R_(7).uniform(0, 1, (16, 2)): X, Y = W.at((-400 + 800 * a, 30 + 80 * b), 300); q > HALT8 and p.glow(X, Y, 16 * (1 + .3 * np.sin(T * 31 + 9 * a)), (255, 206, 120), .8)
        q > SINK8 and RB.crater(p, V, X8, (q - SINK8) * .25, 96 + 34 * g, 21, 0, .0, 1., SQ7)
    sleeping8(c, V, T0, .14, x=10, pm='oh_'); d8(c, V, X8, 1, dict(hip=(0, 45 - 7 * g), nf=(-9, -7 * g), ff=(10, -7 * g), lean=-1, nh=(20, 40 - 7 * g), fh=(-9, 40 - 7 * g), ang=-42, look=(.7, .5), wind=.9 + .5 * np.sin(T * 6)), T, SWORD(7), .4 + .6 * sm_(0, 1, q))
    with big(c) as p:   # dust and pebbles do not fall any more, they go up
        for a, b, k in R_(3).uniform(0, 1, (40, 3)): h = max(0, q - .8 - .6 * b) * (12 + 46 * k); X, Y = V.at((X8 - 110 + 220 * a, h), -20 + 50 * b); h > 0 and p.part(p.path([v2(X, Y) + A(z + 40 * h / 20) * (1.2 + 2.6 * k) for z in range(0, 360, 72)], 0), SQ7, .6, .4, .6)
# ---- 5: and his face
OLD8 = PL._pic
@lru_cache(20)
def pic8(who, k):   # the portrait as it always is, only without his scarf
    im, gl = OLD8(who, k); a = im.toarray(colorType=skia.kRGBA_8888_ColorType).copy(); Y = np.mgrid[:a.shape[0], :a.shape[1]][0]; r, g = (a[..., i].astype(int) for i in range(2)); m = (Y > 900) & (r > 2 * g) & (r > 60); a[..., :3][m] = np.clip(r[m][:, None] * (.34, .50, .80), 0, 255); return a, gl
def drift8(a, T, k):   # the long hair at both sides lifts and drifts, as under water. The face, the knot and the shoulders stay where they are
    Y, X = np.mgrid[:a.shape[0], :a.shape[1]].astype(np.float32); s = np.sign(X - 720); w = np.clip((abs(X - 720) - 212) / 50, 0, 1) * np.clip(np.sin(np.pi * np.clip((Y - 430) / 560, 0, 1)), 0, 1) ** 1.5 * k; X -= w * (s * (17 + 5 * np.sin(1.9 * T)) + 9 * np.sin(1.5 * T - Y / 130)); return cv2.remap(a, X.astype(np.float32), Y, cv2.INTER_LINEAR)
def face8(c, T, loose, x, y, zoom, tone, rim_, **k):
    def pic(w, k_): a, gl = pic8(w, k_); return skia.Image.fromarray(np.ascontiguousarray(drift8(a, T, loose)), colorType=skia.kRGBA_8888_ColorType), gl
    PL._pic = pic
    try: face(c, 'dain', x, y, zoom, tone, rim_, mend=1., **k)
    finally: PL._pic = OLD8
def po_face(c, u, q, T):
    night8(c, View(X8, 30, 3.), T, 13, snow_t=3.); SI.dark(c, .35); e = sm_(.45, .7, q); shake(.7)
    with big(c) as p: HALO(p, 240, 140, 230, .6 + .3 * e); stop = R_(5).uniform(0, 1, (26, 3)); [p.dot(480 * a, 270 * b, .8 + 2.2 * k, (236, 244, 255), .9) for a, b, k in stop]
    c.save(); c.translate(960, 560); c.scale(1.04 + .06 * ease(u), 1.04 + .06 * ease(u)); c.translate(-960, -560); 
    face8(c, T, e, 3, 14, .98, (((210, 226, 255), .16), ((0, 0, 0), 0), ((14, 18, 90), .30)), (226, 238, 255), lid=.05 + .6 * e, look=0, mouth=0, brow=-.7, power=.55 + .45 * e)
    c.restore()
    with big(c) as p: fl = .8 + .2 * np.sin(T * 13); [p.glow(x, y, 26 + 10 * e, (255, 196, 80), (.35 + .55 * e) * fl) for x, y in ((206, 122), (215, 160), (222, 186))]
# ---- 6: SERIS, on his stage
S105 = .5
def po_seris(c, u, q, T):
    t = talk_(105, T); V = aim(SG + 4, 108, 2.7 + .14 * ease(u), 132); shake(.4); night8(c, V, T, 5, snow_t=3.); ho = .25 * np.sin(T * 180); W = View(V.cx + ho, V.cy, V.s)
    olds(c, W, T, dict(mood='awe8_t' if t else 'awe8', look=(-.9, .1), nh=(10, 62), fh=(6, 50), wind=.5, blink=0, lean=3, head=-3), dict(mood='awe8', look=(-.9, .1), wind=.4, blink=0))
    with big(c) as p: p.glow(-20, 150, 330, (110, 140, 255), .75 + .1 * np.sin(T * 9)); [p.dot(480 * a, 270 * b, .8 + 2. * k, (236, 244, 255), .9) for a, b, k in R_(15).uniform(0, 1, (30, 3))]
# ---- 7: it comes down on him. One palm
PALM8 = 1.5
def jump8(f): return 15 * np.sin(np.pi * min(1, f / .42)) * (0 < f < .42) + 2.5 * np.sin(np.pi * np.clip((f - .42) / .18, 0, 1)) * (f > .42)   # the whole city leaves the ground once, and sets itself down again
HOLD8 = dict(hip=(0, 42), lean=-2, head=-12, nf=(-10, 0), ff=(11, 0), nh=(7, 104), fh=(-9, 42), look=(.4, 1), ang=0)
def sunk(p, s=7.): p = dict(p); p['h'] = -s; return p   # he stands in the hole he made
def pose8(K, q): return sunk(sq(K, q))
def hole8(c, V, r=130.):
    with big(c) as p: RB.crater(p, V, X8, 9, r, 21, 0, 0., 1., SQ7)
def po_palm(c, u, q, T):
    f = q - PALM8; fall = np.clip((q - .55) / (PALM8 - .55), 0, 1) ** 2.4; y = lerp(470, 98, fall) + (-3.5 * np.exp(-6 * f) if f > 0 else 0); V = aim(lerp(-96, X8 + 12, sm_(1., 2., q)), lerp(122, 86, sm_(.6, PALM8, q)), lerp(.84, 1.14, sm_(.7, 2.6, q)), 142); shake(.6 + 11 * bump(q, PALM8, 1, 4)); W = up_(V, jump8(f)); night8(c, W, T, 0, snow_t=3. - .03 * jump8(f), mood='scared' if f < 0 else 'awe'); rise8(c, W, T, 0, .5 * (f > 0), .8 + .2 * (f > 0), (-.8, -.7)); hole8(c, V); SI.dark(c, .30 * fall * (1 if f < 0 else np.exp(-1.5 * f)) + (.5 * (0 <= f < 3.5 / 24)))
    sleeping8(c, W, T, .14, x=10, pm='scared'); sword_(c, V, T)
    d = pose8([(0, dict(WAIT8, nh=(33, 64), lean=4)), (.45, dict(look=(.5, .6))), (.8, dict(nh=(14, 50), lean=-1)), (1.35, dict(nh=(12, 84), look=(.4, 1), head=-10)), (PALM8, dict(HOLD8, nh=(8, 104)), 1), (PALM8 + .18, dict(hip=(0, 35), nh=(8, 98), lean=2)), (2.1, dict(hip=(0, 40), nh=(7, 101), lean=-1)), (2.6, dict(HOLD8, look=(.8, .3), head=-4)), (9, {})], q)
    hand8(c, V, T, X8 + 8, y, 0, 1. - .25 * sm_(PALM8 + .2, 3., q) if f > 0 else .75 + .25 * fall, 2, 1., -1, 1.); d8(c, V, X8, 1, dict(d, wind=.7 + 1. * bump(q, PALM8, 1, 2)), T, None, 1., -4)
    with big(c) as p:
        if f >= 0: X, Y = V.at((X8 + 8, 96)); [FX.puffs(p, *V.at((X8 + s_ * 90, 2)), 54 * V.s, f / 1.1, 9, 4 + s_, .9 * s_, .25, CLOUD7, flat=.3) for s_ in (-1, 1) if f < 1.1]; [p.fill(p.path([v2(X, Y) + A(a) * (16 + 330 * f) * (1, .30), v2(X, Y) + A(a + 5) * (40 + 430 * f) * (1, .30), v2(X, Y) + A(a + 10) * (16 + 330 * f) * (1, .30)], 0), STAR_[2], .8 * (1 - f / .4)) for a in range(0, 360, 24) if f < .4]
WAIT8 = dict(hip=(0, 45), lean=-1, nf=(-9, 0), ff=(10, 0), nh=(9, 42), fh=(-9, 42), head=0, look=(.8, .3), mood='iron', twist=0., yaw=0, h=0, bend=0)
def sword_(c, V, T, lift=0.):   # it stands in the ground before him: for this he needs his hands
    X, Y = V.at((X8 + 36, 0))
    with big(c) as p: HALO(p, X, Y - 40 * V.s, 60 * V.s, .5)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(-400, -900, 2400, (Y + 3 * V.s) * 4)); OA.upright(c, X, Y - (70 + lift) * V.s, .72 * V.s, legend, 180, t=.9, lit=7); c.restore()
# ---- 8: the whole city, once
JUMP8 = .25
def po_city(c, u, q, T):   # from far: roofs, hill, tower, everything one hand high in the air. And back. Not one stone falls
    h = jump8(q - JUMP8) * 1.15; V = View(0, 64, .42); s_ = lambda p, P_, col: p.fill(p.path(P_, 0), col); shake(3 * bump(q, JUMP8, 1, 6) + 2.5 * bump(q, JUMP8 + .42, 1, 7))
    with big(c): grad(c, (-60, -60, 540, 230), ('05061c', '10163e', '27285e', '4a3a72'), [0, .4, .8, 1])
    rise8(c, aim(-90, 300, .44, 104), T, 50, .7, 1., (-.8, -.9), z=0)
    with big(c) as p:
        grad(c, (-60, 196, 540, 340), ('10143a', '070922'), None)
        j = R_(44)
        for row, (y0, n, col, lc) in enumerate(((176, 30, (30, 34, 84), .5), (200, 24, (24, 26, 70), .8), (228, 17, (17, 18, 54), 1.))):
            hh = h * (1 + .35 * row); p.fill(p.path([(-20, y0 - 2), (500, y0 - 2), (500, 300), (-20, 300)], 0), tuple(int(v * .7) for v in col))
            for i in range(n):
                x = -14 + 508 * i / n; w = 508 / n * j.uniform(.84, 1.06); b = j.uniform(10, 22) * (1 + .4 * row); r = j.uniform(7, 13) * (1 + .4 * row); lag = h and .0; y = y0 - hh * (1 + .0 * lag); k = j.uniform(0, 1, 4)
                hh > .5 and p.fill(p.path([(x + 1, y0 - 1), (x + w - 1, y0 - 1), (x + w - 1, y), (x + 1, y)], 0), (150, 170, 255), .30)
                p.part(p.path([(x, y + 2), (x, y - b), (x + w, y - b), (x + w, y + 2)], 0), (tuple(int(v * .4) for v in col), tuple(int(v * .8) for v in col), col, tuple(min(255, int(v * 1.7)) for v in col)), 3, .8, 1.); p.part(p.path([(x - 1.5, y - b), (x + w / 2, y - b - r), (x + w + 1.5, y - b)], 0), (tuple(int(v * .4) for v in col), (40, 26, 66), (66, 42, 92), (130, 96, 150)), 2, .8, 1.)
                for e in range(2): z = (x + w * (.22 + .36 * e), y - b * .62); k[e] < .8 and (p.fill(p.path([z, (z[0] + w * .17, z[1]), (z[0] + w * .17, z[1] + b * .3), (z[0], z[1] + b * .3)], 0), (255, 206, 116), lc), p.glow(z[0] + 2, z[1] + 2, 8, (255, 190, 90), .5 * lc))
        X = 118; y = 200 - h * 1.3; stone_ = ((14, 14, 44), (40, 44, 92), (70, 76, 130), (150, 160, 215)); p.part(p.path([(X - 7, y + 4), (X - 6, y - 62), (X + 6, y - 62), (X + 7, y + 4)], 0), stone_, 3, 1); p.part(p.path([(X - 9, y - 62), (X, y - 82), (X + 9, y - 62)], 0), 'red', 2, .8); p.dot(X + 2.5 * np.sin(T * 14) * np.exp(-q), y - 54, 2.6, (255, 206, 90)); HALO(p, 150, 216, 70, .9)
        [p.dot(480 * a, 270 * b, .5 + 1. * k, (236, 244, 255), .9) for a, b, k in R_(25).uniform(0, 1, (70, 3))]
# ---- 9: one blow for the hand
FIST8 = 1.
def blocks8(seed, n): j = R_(seed); return [(j.uniform(-150, 60), j.uniform(0, 60), j.uniform(-150, 150), j.uniform(150, 420), j.uniform(-260, 260), j.uniform(11, 26), i) for i in range(n)]
def block8(c, V, x, y, a, r, seed, z=0., lit=.6, flat=.72):   # one piece of it, its upper side at y
    with world(c, V, x, z) as p0: c.translate(0, float(y)); p = AN.Pen(c, -1, max(.9, 1.1 / V.s)); j = R_(seed + 200); stone8(p, [v2(0, -r * flat) + v2(np.cos(np.radians(g)), np.sin(np.radians(g)) * flat) * r * j.uniform(.88, 1.12) if 200 < g < 340 else v2(np.cos(np.radians(g)) * r, 0 if 20 < g < 160 else -r * flat * .7) for g in np.linspace(0, 360, 8)[:-1]] if abs(a) < 1 else [A(a + g) * r * j.uniform(.8, 1.1) * (1, .9) for g in np.linspace(0, 360, 8)[:-1]], seed, BLK8 if seed % 2 else BLK8_, .8, lit, 1, r * .22)
def po_one(c, u, q, T):
    f = q - FIST8; V = aim(X8 + lerp(6, 10, u), lerp(84, 118, ease(max(0, f) / 1.2)), lerp(1.35, 1.02, ease(max(0, f) / .9)), 142); shake(.5 + 12 * bump(q, FIST8, 1, 4.5)); night8(c, V, T, 0, snow_t=3. - .12 * sm_(FIST8, 2.5, q), mood='awe'); rise8(c, V, T, 0, .5 + .5 * (f > 0), 1., (-.8, -.7)); hole8(c, V); sleeping8(c, V, T, .14, x=10, pm='oh_'); SI.dark(c, .15 + .45 * (0 <= f < 2.5 / 24)); sword_(c, V, T, 16 * ease((q - 2.1) / .4))
    d = pose8([(0, dict(HOLD8, look=(.4, 1))), (.3, {}), (.72, dict(hip=(-3, 27), lean=6, head=-20, nh=(-14, 32), fh=(16, 88), nf=(-14, 0), ff=(14, 0), twist=-.9)), (.9, dict(hip=(-3, 25), nh=(-16, 29))), (FIST8, dict(hip=(5, 50), lean=-6, head=-14, nh=(12, 109), fh=(-10, 50), nf=(-12, 3), ff=(13, 0), twist=.8, h=-3), 1), (1.25, dict(nh=(12, 110))), (1.9, dict(hip=(0, 45), nf=(-9, 0), ff=(10, 0), nh=(33, 64), lean=4, look=(.8, .8), twist=0., h=-7)), (2.1, {}), (2.5, dict(nh=(33, 80)))], q)
    if f < .10: hand8(c, V, T, X8 + 8, 98 - 2 * sm_(.3, .9, q) + 4 * (f > 0), 0, .75 - .1 * u, 2, 1., -1, 1., 1., hurt=max(0, f) * 10 if f > 0 else 0)
    else:   # it comes apart along its old cracks, block by block, and goes UP
        g = f - .10; e = (1 - np.exp(-2.2 * g)) / 2.2
        for x, y, vx, vy, w, r, i in sorted(blocks8(6, 17), key=lambda b: b[5]): block8(c, V, X8 + x + vx * e, 112 + y + vy * e - 30 * g * g, 4 + w * e + 30 * i, r * 1.25, i, 2, .7)
        with world(c, V, X8 + 120 + 30 * e, 2) as p0: pass
    d8(c, V, X8, 1, dict(d, wind=.5 + 1.2 * bump(q, FIST8, 1, 2)), T, None, 1., -4, BLAZE8 if 0 <= f < .25 else SHINE8)
    with big(c) as p:
        f < 0 and q > .5 and gather(p, *V.at((X8 - 15, 26)), T, ease((q - .5) / .5), 90, (STAR_[2], STAR_[3], (255, 214, 120)), 4)
        if f >= 0: X, Y = V.at((X8 + 10, 104)); f < .32 and FX.star(p, X, Y, 48 * V.s, f / .32, STAR_, 11, 7); k = ease(f / .1) * np.exp(-7 * f); k > .02 and p.fill(p.path([(X - 13 * k * V.s, Y), (X - 40 * k * V.s, -20), (X + 40 * k * V.s, -20), (X + 13 * k * V.s, Y)], 0), STAR_[3], .75 * k); 0 < f < 1 and [FX.puffs(p, *V.at((X8 + s_ * 100, -4)), 62 * V.s, f, 8, 6 + s_, .8 * s_, .2, CLOUD7, flat=.28) for s_ in (-1, 1)]
# ---- 10: the stones fall. He walks up
STEP8 = [.25 + .5 * i for i in range(6)]; ST_ = [(X8 + 20 + 52 * i, 70 + 40 * i) for i in range(7)]
def sky8(c, V, T, open=0., clouds=1.):   # high over the roofs: only night, cloud and the lights below
    with big(c) as p:
        grad(c, (-60, -60, 540, 330), ('050720', '0c1240', '1e2258', '3a3268'), [0, .4, .75, 1]); [p.dot((a * 640 - V.cx * .1) % 560 - 40, 200 * b, .4 + .9 * k, (236, 240, 255), .4 + .6 * abs(np.sin(T + 9 * a))) for a, b, k in R_(21).uniform(0, 1, (60, 3))]
        for a, b, k in R_(3).uniform(0, 1, (170, 3)): X, Y = V.at((-900 + 1800 * a, -30 - 60 * b), 120 + 500 * b); -5 < X < 485 and Y < 280 and p.dot(X, Y, (.7 + 1.1 * k) * max(.6, V.s), (255, 196, 104), .5 + .5 * k)
        if clouds:
            for l, (y0, r, col) in enumerate(((16, 40, (22, 24, 68)), (-6, 46, (34, 36, 90)), (-30, 52, (52, 52, 118)))):
                P_ = [(i * 62 - 60 + 21 * l - (V.cx * (.12 + .06 * l)) % 62, y0 - V.cy * 0) for i in range(11)]; [p.dot(x, y + 5 * np.sin(i * 2.3 + l), r, col) for i, (x, y) in enumerate(P_)]; [p.stroke([(x + s * r * (.84 - .7 * k) * np.cos(2.2 - 8 * k), y + 5 * np.sin(i * 2.3 + l) + r * (.84 - .7 * k) * np.sin(2.2 - 8 * k)) for s in [1 if i % 2 else -1] for k in np.linspace(0, 1, 15)], 1.1, (12, 14, 46), .8) for i, (x, y) in enumerate(P_) if (i + l) % 2]
def po_stairs(c, u, q, T):
    t = np.clip((q - STEP8[0]) / .5, 0, 5.99); i = int(t); k = t - i; e = ease(np.clip((k - .12) / .76, 0, 1)); sag = lambda n: 7 * ease(np.clip((q - STEP8[n]) / .3, 0, 1)) + 150 * max(0, q - STEP8[n] - .5) ** 2 if n < 6 else 0
    spot = lambda n: v2(ST_[n][0], ST_[n][1] - sag(n) + (26 * max(0, STEP8[min(n, 5)] - q) if n else 0)); a, b = spot(i), spot(i + 1); o = a + (b - a) * e; o[1] += 5 * np.sin(np.pi * e); V = aim(o[0] + 26, o[1] + 58, 1.45 - .12 * u, 140); shake(.4 + 1.6 * sum(bump(q, z, 1, 9) for z in STEP8)); sky8(c, V, T); rise8(c, V, T, 100, .9, 1., (-.9, -.1), x=300, z=90, k=1.1)
    for x, y, vx, vy, w, r, n in blocks8(16, 22): block8(c, V, X8 + 150 + x * 2.6 + vx, (y * 9 - 70 * q * (1 + r / 30)) % 560 + 20, 3 + w * .4 * (q + 1) + 40 * n, r * .9, n + 40, 70 + 3 * n, .35)
    for n in range(7): z = spot(n); block8(c, V, *z, 0, 27 + 3 * (n % 3), n + 60, 0, .5 + .5 * (n <= i))
    prev = spot(i - 1) if i else a + (-34, -30); F0, F1 = a - o + (0, 0), prev + (b - prev) * e + (0, 16 * np.sin(np.pi * e)) - o; nf, ff = (F0, F1) if i % 2 else (F1, F0)
    d = dict(hip=(0, 46 - 3 * np.sin(np.pi * k)), lean=9, head=-8, nf=tuple(nf), ff=tuple(ff), nh=(13, 55 + 1.5 * np.sin(np.pi * t)), fh=(-5 - 9 * np.sin(np.pi * t), 44), ang=136, look=(.9, .7), wind=.35 + .15 * np.sin(T * 5)); d8(c, View(V.cx, V.cy - o[1], V.s), o[0], 1, d, T, SWORD(7), 1.)
    with big(c) as p:
        for n, z in enumerate(STEP8): g = q - z; X, Y = V.at(spot(n)); 0 <= g < .45 and p.glow(X, Y, 50 * V.s, (130, 160, 255), .8 * (1 - g / .45))
        [p.dot(480 * a_, (270 * b_ + 30 * q) % 270, .8 + 1.8 * k_, (236, 244, 255), .9) for a_, b_, k_ in R_(35).uniform(0, 1, (36, 3))]
# ---- 11: one for the crown
CROWN8 = 1.25
def po_crown(c, u, q, T):
    f = q - CROWN8; Y0 = 400.; V = aim(lerp(150, 176, sm_(1., 1.5, q)), Y0 + 78, lerp(1.12, .98, sm_(1., 2., q)), 140); shake(.4 + 10 * bump(q, CROWN8, 1, 4)); sky8(c, V, T); fl = 90 * max(0, f) ** 1.6; w = .4 + .6 * (f > 0); cx, cy = 230, Y0 + 86; dark8(c, V, cx, cy - 60 - fl, 250, 170, 60, .96); eye8(c, V, T, cx, cy - 84 - fl, 60, 1., (-.9, .5 - .9 * (f > 0)), 60, 1., w)
    if f < 0: crown8(c, V, T, cx, cy, 0, 60, .92)
    else:   # it breaks in two, and the points go their own ways
        for s_ in (-1, 1):
            X, Y = V.at((cx, cy + 20), 60); c.save(); c.scale(4, 4); c.translate(float(X + s_ * 60 * f * V.s), float(Y + (70 * f * f - 18 * f) * V.s * 1.2)); c.rotate(float(s_ * 24 * (1 - np.exp(-2.5 * f)))); c.translate(-float(X), -float(Y)); j = [v2(X + 4 * (-1) ** n, Y - 160 + 26 * n) for n in range(11)]; c.clipPath(AN.Pen(c, -1).path(j + [(X + s_ * 400, Y + 110), (X + s_ * 400, Y - 170)], 0), True); c.scale(.25, .25); crown8(c, V, T, cx, cy, 0, 60, .92, gone=3); c.restore()
        [block8(c, V, cx + a_ * (1 + 1.3 * f), cy + 110 + (150 + 40 * n) * f - 260 * f * f, 20 + (200 - 130 * n) * f, 20 - 2 * n, 80 + n, 60, .9) for n, a_ in enumerate((-120, 0, 60, 110))]
    KD = [(0, dict(x=70, h=Y0 - 20, hip=(-2, 38), lean=12, nf=(-13, 0), ff=(14, 0), nh=(12, 50), fh=(0, 52), ang=-60, twist=0., mood='iron', look=(.9, .5), head=-6)), (.42, dict(hip=(-5, 30), lean=18, nh=(-14, 46), ang=-150, twist=-.8)), (.62, dict(hip=(6, 50), nf=(-16, -6), ff=(8, 14), lean=8, nh=(-16, 74), fh=(-8, 70), ang=-196)), (1., dict(x=118, h=Y0 + 74, hip=(0, 46), lean=-16, nf=(-18, 14), ff=(12, 22), nh=(-10, 98), fh=(-14, 90), ang=-214, twist=-.9)), (1.14, {}), (CROWN8, dict(x=140, h=Y0 + 62, lean=30, nh=(38, 56), fh=(28, 50), nf=(-20, 20), ff=(4, 12), ang=-24, twist=.9), 1), (1.5, dict(h=Y0 + 58, nh=(30, 40), ang=-50)), (2.5, dict(x=150, h=Y0 + 50, lean=14, nh=(22, 44), ang=-62, twist=.2)), (9, {})]
    d = sq(KD, q); x = d.pop('x'); h = d.pop('h'); W = lambda h_: View(V.cx, V.cy - h_, V.s); q < 1.4 and block8(c, V, 70, Y0 - 20 - 40 * max(0, q - .6), 0, 34, 66, 0, .9); 1.14 < q < 1.5 and SI.swing(c, V, [(t, {**p, 'dir': 1}, *r) for t, p, *r in KD], q, .12, STAR_); d8(c, W(h), x, 1, dict(d, wind=.9), T, SWORD(7), 1., 0, BLAZE8 if 0 <= f < .2 else SHINE8)
    with big(c) as p:
        X, Y = V.at((cx - 6, cy + 30), 60)
        if 0 <= f < .8: k = np.exp(-4 * f); p.fill(p.path([(X - 150 * V.s, Y - 120 * V.s), (X + 8 * k, Y - 6 * k), (X + 170 * V.s, Y + 120 * V.s), (X - 8 * k, Y + 6 * k)], 0), STAR_[3], min(1, 1.6 * k)); FX.sparks(p, X, Y, 170 * V.s, f / .8, 26, 4, cols=STAR_)
def stuck8(c, V, x, y):   # the sword in the last stone, beside him
    X, Y = V.at((x, y)); c.save(); c.clipRect(skia.Rect.MakeLTRB(-400, -900, 2400, Y * 4)); OA.upright(c, X, Y - 62 * V.s, .68 * V.s, legend, 180, t=.9, lit=7); c.restore()
# ---- 12 to 16: nothing moves any more. Fist, hip, heel, breath
HEART8 = .5
AIM8 = dict(hip=(-4, 36), lean=-10, head=-2, nf=(-17, 0), ff=(18, 0), nh=(-17, 44), fh=(29, 66), twist=-.9, mood='iron', look=(.9, -.3), wind=.25)
def po_hush(c, u, q, T):   # he stands high over it on the last stone. Everything waits
    V = aim(40, 360, .60, 132); sky8(c, V, 2.); dark8(c, V, 150, 210, 420, 190, 60, .98); eye8(c, V, 2., 170, 190, 92, 1.1, (-.8, .9), 60, 1., 1.); [block8(c, V, x, y, a, r, n, 30, .5) for n, (x, y, a, r) in enumerate(((-230, 300, 30, 26), (260, 460, 80, 30), (330, 330, 10, 20), (-140, 210, 50, 18), (110, 520, 70, 16)))]
    block8(c, V, -90, 420, 0, 46, 66, 0, 1.); stuck8(c, V, -116, 420); d8(c, View(V.cx, V.cy - 420, V.s), -90, 1, {**WAIT8, 'nh': (9, 42), 'look': (.8, -.6), 'wind': .12}, T, None, 1.)
    with big(c) as p: [p.dot(480 * a, 270 * b, .6 + 1.2 * k, (236, 244, 255), .9) for a, b, k in R_(45).uniform(0, 1, (50, 3))]
def near8(c, V, T, a, p, x=0., dy=0.):   # close: dark, he, and the light that runs in
    with big(c) as q: grad(c, (-60, -60, 540, 330), ('04051a', '0a0e36', '141a50'), None); HALO(q, 240, 135, 210, .35 + .5 * a)
    d8(c, V, x, 1, p, T, None, a, 0, SHINE8)
def po_fist(c, u, q, T): k = ease(q / .4); V = aim(-17, 42, 7.6 + .5 * u, 132); shake(.4 + 2 * bump(q, HEART8, 1)); near8(c, V, T, .7, dict(AIM8, nh=(-17 + 1.5 * (1 - k), 44 + 2 * (1 - k)))); glow8(c, V.at((-17, 42)), T, q)
def po_hip(c, u, q, T): k = ease(q / .5); V = aim(-4, 40, 6.2 + .4 * u, 136); shake(.4 + 2 * bump(q, HEART8, 1)); near8(c, V, T, .8, dict(AIM8, hip=(-4 - 3 * k, 38 - 5 * k), twist=-.4 - .7 * k, nh=(-17 - 3 * k, 46 - 3 * k))); glow8(c, V.at((-5, 35)), T, q, .6)
def po_heel(c, u, q, T):
    k = ease(q / .5); V = aim(-15, 6, 7. + .4 * u, 138); shake(.4 + 3 * bump(q, HEART8, 1)); near8(c, V, T, .9, dict(AIM8, nf=(-17, 0), hip=(-7, 33)))
    with big(c) as p: Y = V.at((0, 0))[1]; p.part(p.path([(-20, Y), (120, Y - 1), (300, Y + 1), (500, Y), (500, 300), (-20, 300)], 0), BLK8, 8, 2.); [p.fill(p.tube([V.at((-17 + s_ * 2, -1)), V.at((-17 + s_ * (6 + 9 * k), -4 - n * 2)), V.at((-17 + s_ * (9 + 22 * k), -3 - n * 7))], (3.4 * k + .1, 2.4 * k + .1, .2)), c_, a_) for s_ in (-1, 1) for n in (0, 1) for c_, a_ in (((4, 4, 14), 1), (STAR_[2], .0))]; [p.fill(p.tube([V.at((-17 + s_ * 2, -1)), V.at((-17 + s_ * (6 + 9 * k), -4 - n * 2)), V.at((-17 + s_ * (9 + 22 * k), -3 - n * 7))], (1.6 * k + .1, 1.1 * k + .1, .1)), STAR_[2], k) for s_ in (-1, 1) for n in (0, 1)]
    glow8(c, V.at((-15, 2)), T, q, .7)
def glow8(c, at, T, q, k=1.):
    with big(c) as p: gather(p, *at, T, .5 + .5 * ease(q / .7), 150, (STAR_[2], STAR_[3], (255, 214, 120)), 5); b = bump(q, HEART8, 1, 4); HALO(p, *at, 70 * k * (1 + .6 * b), .45 + .5 * b)
OPEN8 = .75
def po_breath(c, u, q, T):   # he breathes out: a small white cloud. Then the eyes
    e = sm_(OPEN8 - .1, OPEN8 + .08, q); shake(.3 + 2 * bump(q, OPEN8, 1))
    with big(c) as p: grad(c, (-60, -60, 540, 330), ('04051a', '0a0e36', '141a50'), None); HALO(p, 240, 140, 260, .5 + .5 * e)
    face8(c, T, .8 + .2 * e, 4, 14, 1. + .05 * ease(u), (((210, 226, 255), .18), ((0, 0, 0), 0), ((12, 16, 84), .30)), (255, 255, 255), lid=.0 + .75 * e, look=0, mouth=0, brow=-.3 - .9 * e, power=.4 + .6 * e)
    with big(c) as p: [p.glow(x, y, 30 + 14 * e, (255, 200, 90), .5 + .5 * e) for x, y in ((206, 122), (215, 160), (222, 186))]; k = q / .9; 0 < k < 1 and [p.c.drawCircle(float(262 + 46 * k * (.6 + .5 * b) + 8 * a), float(206 + 12 * b + 10 * k), float(5 + 13 * k), skia.Paint(AntiAlias=True, Color=C4((214, 226, 255), .26 * (1 - k)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4.))) for a, b in R_(2).uniform(-1, 1, (8, 2))]
# ---- 17: SEVENTH STAR
S106 = .25; STAR8 = round(np.ceil((S106 + d_(106) + .25) / .25) * .25, 2); LST8 = STAR8 + .75
AT8_ = lambda i, n=7: v2(960 + 110, 500 - 200) / 4 + v2((i - 3) * 43, -(i - 3) * 5.3)   # where the seven letters of SEVENTH stand: every star becomes one of them
def po_star(c, u, q, T):
    f = q - STAR8; l = STAR8 - .05; g = q - .25; V = aim(84, 388, .8 + .1 * u, 132); shake(.8 + 2.5 * sm_(.8, STAR8, q) + 9 * bump(q, STAR8, 1, 4)); sky8(c, V, T)
    if f < 0:
        dark8(c, V, 220, 226, 420, 190, 60, .98); eye8(c, V, T, 250, 232, 84, 1.1, (-.8, .7), 60, 1., 1.); NA.call('SEVENTH STAR!', g, l, **NA.PLACE['SEVENTH STAR!']); NA.put(c); NA.NOW[0] = None
        with big(c) as p:
            for i in range(7):   # one after the other they come down from where they were, and stand in a line
                t = g + .30 - .045 * i; a, b = v2(480 * (.1 + .13 * i) + 40 * np.sin(i * 2.4), -30 - 20 * (i % 3)), AT8_(i); k = ease(np.clip(t / .32, 0, 1)); o = a + (b - a) * k; r = (9 if t < .32 else 15 * np.exp(-5 * (t - .32))); t > 0 and r > .4 and (p.glow(*o, 5 * r, (130, 170, 255), .9), [p.fill(p.path([o + A(z * 90 + 45 * e) * r * (1.9 if not e else .9) * (1 if h % 2 == 0 else .0) + (A(z * 90 + 45 * e + 90) * r * .2 * (h - 2) if h % 2 else 0) for h in range(4)], 0), STAR_[3]) for z in range(4) for e in (0, 1)], t < .32 and p.fill(p.tube([a + (b - a) * ease(max(0, t - .1) / .32), o], (.2, r * .45)), STAR_[2], .8))
    K = [(0, dict(AIM8, x=-90, h=420)), (STAR8 - .55, dict(hip=(-8, 32), nh=(-20, 43))), (STAR8 - .35, dict(hip=(6, 50), lean=14, nf=(-22, -4), ff=(10, 18), h=432)), (STAR8 - .12, dict(x=10, h=400, lean=34, nh=(-16, 62), fh=(30, 58), nf=(-34, 18), ff=(-6, 24))), (STAR8, dict(x=112, h=286, lean=58, head=-34, nh=(46, 44), fh=(-12, 60), nf=(-44, 36), ff=(-24, 22), twist=.95), 1), (9, {})]; d = sq(K, q); x, h = d.pop('x'), d.pop('h')
    if f < 0:
        y_ = 420 - 60 * max(0, q - STAR8 + .35); stuck8(c, V, -116, y_); block8(c, V, -90, y_, 0, 46, 66, 0, 1.)
        with big(c) as p:
            if q > STAR8 - .35:   # the line of stars runs into his fist: the trail of the blow
                o = V.at((x + 40, h + 44)); [p.fill(p.tube([v2(*o) + v2(-1, -.95) * (260 - 20 * n), v2(*o) + v2(-1, -.95) * 60, o], (.3, w_ * .6, w_)), c_, .8) for n, (w_, c_) in enumerate(((20, STAR_[1]), (12, STAR_[2]), (6, STAR_[3])))]
        d8(c, View(V.cx, V.cy - h, V.s), x, 1, dict(d, mood='iron_t' if talk_(106, T) or q > STAR8 - .4 else 'iron', wind=.7), T, None, 1., 0, BLAZE8)
    else:   # it does not get white. It gets dark, and there is only one line from the sky into the eye
        k = ease(f / .5); c.drawColor(C4((3, 4, 18), .93)); W = View(0, 0, 1.); z0 = W.at((0, 0)); eye8(c, W, T, 300 - z0[0], z0[1] - 190, 78, 1.25 - .5 * k, (0, 0), 0, 1., 1.)
        with big(c) as p:
            a, b = v2(20, -40), v2(300, 190); v = unit(b - a); n = v2(-v[1], v[0]); w = 1.2 + 15 * np.exp(-3.2 * f); [FX.plus(p, p.path([a + n * w * m, b + v * 20, a - n * w * m], 0), col, 1., bl) for m, col, bl in ((2.2, STAR_[1], 8), (1., STAR_[2], 2))]; p.fill(p.path([a + n * w * .6, b + v * 20, a - n * w * .6], 0), STAR_[3]); [HALO(p, *(a + (b - a) * (.12 + .135 * i)), 30, 1.) for i in range(7)]; [p.fill(p.path([a + (b - a) * (.12 + .135 * i) + A(z) * (13 if z % 90 == 0 else 3.4) for z in range(0, 360, 45)], 0), STAR_[3]) for i in range(7)]; p.glow(*b, 130, (130, 160, 255), .9); FX.star(p, *b, 34, min(.99, f / .75), STAR_, 7, 7)
            for z in range(0, 360, 20): e = v2(*b) + A(z + 7) * (1, .7) * (40 + 120 * k); p.fill(p.tube([e, e + A(z + 7) * (1, .7) * 46 * (1 - f / .8)], (.3, 1.6)), STAR_[2], .8)
# ---- 18: the clouds open from one end of the sky to the other
SKY8 = .5
def po_sky(c, u, q, T):
    k = np.clip((q - SKY8) / 1.5, 0, 1); V = View(0, 62, .44); shake(2.2 * (SKY8 < q < 2.1)); h_ = lambda x: 62 * ease(np.clip(k * 1.9 - .9 * (x + 30) / 540, 0, 1)) * (1 + .12 * np.sin(x * .05)); m = lambda x: 74 - .05 * x + 5 * np.sin(x * .03); X = np.linspace(-30, 510, 46); gap = [(x, m(x) - h_(x) + 3 * np.sin(x * .21)) for x in X] + [(x, m(x) + .8 * h_(x) + 3 * np.sin(x * .17 + 1)) for x in X[::-1]]
    with big(c) as p:
        grad(c, (-60, -60, 540, 200), ('0a1a58', '1c3c98', '5c86d8', 'c8dcff'), [0, .35, .75, 1]); [p.dot(520 * a - 20, 170 * b, .4 + 1.3 * e ** 3, (255, 255, 255), .6 + .4 * np.sin(T * 3 + 9 * a)) for a, b, e in R_(51).uniform(0, 1, (220, 3))]; p.fill(p.tube([(-30, 92), (120, 66), (300, 58), (520, 30)], (10, 22, 26, 12)), (190, 214, 255), .22)
        for i in range(7): o = v2(96 + 48 * i, 84 - 7 * i); HALO(p, *o, 26, .9); p.fill(p.path([o + A(z) * (9 if z % 90 == 0 else 2.2) for z in range(0, 360, 45)], 0), (255, 255, 255))
        c.save(); g = p.path(gap, 1); k > 0 and c.clipPath(g, skia.ClipOp.kDifference, True); grad(c, (-60, -60, 540, 210), ('0a0c30', '1c1e56', '3a346e'), None)
        for i, (a, b, e) in enumerate(sorted(R_(52).uniform(0, 1, (46, 3)), key=lambda z: z[1])): x, y, r = 520 * a - 20, -8 + 168 * b, 17 + 17 * e; y += (1 if y > m(x) else -1) * .45 * h_(x); p.dot(x, y, r, (16, 18, 54)); p.dot(x, y - 1, r * .95, ((44, 44, 102), (58, 54, 118), (34, 36, 88))[i % 3]); p.dot(x - .2 * r, y - .24 * r, r * .62, ((66, 64, 134), (82, 76, 150), (54, 54, 118))[i % 3]); e > .35 and p.stroke([(x + (1 if i % 2 else -1) * r * (.84 - .7 * z) * np.cos(2.4 - 8 * z), y + r * (.84 - .7 * z) * np.sin(2.4 - 8 * z)) for z in np.linspace(0, 1, 15)], 1.1, (16, 18, 54), .85)
        c.restore(); k > 0 and p.stroke(g, 2.4, (236, 244, 255), .9)
        for i in range(9): x = 30 + 52 * i; a = ease(np.clip(h_(x) / 62, 0, 1)) * (.16 + .06 * (i % 3)); a > .01 and p.fill(p.path([(x - 10, m(x) + .5 * h_(x)), (x + 14, m(x) + .5 * h_(x)), (x + 52, 262), (x - 24, 262)], 0), (190, 214, 255), a)
        lit = k; j = R_(44); row_ = ((196, 26, (34, 42, 98)), (220, 20, (26, 30, 78)), (246, 14, (17, 20, 56)))
        for y0, n, col in row_:
            p.fill(p.path([(-20, y0 - 2), (500, y0 - 2), (500, 300), (-20, 300)], 0), tuple(int(v * .7) for v in col))
            for i in range(n): x = -14 + 508 * i / n; w = 508 / n * j.uniform(.84, 1.06); b = j.uniform(10, 20); r = j.uniform(8, 14); z = ease(np.clip(h_(x) / 62, 0, 1)); hi = tuple(int(lerp(min(255, v * 1.5), t, z)) for v, t in zip(col, (220, 232, 255))); p.part(p.path([(x, y0 + 2), (x, y0 - b), (x + w, y0 - b), (x + w, y0 + 2)], 0), (tuple(int(v * .4) for v in col), tuple(int(v * .8) for v in col), col, hi), 3, 1., 1.); p.part(p.path([(x - 1.5, y0 - b), (x + w / 2, y0 - b - r), (x + w + 1.5, y0 - b)], 0), ((14, 14, 40), (50, 50, 100), tuple(int(lerp(a_, b_, z)) for a_, b_ in zip((70, 64, 118), (150, 170, 226))), hi), 2, 1.4, 1.); i % 3 and p.fill(p.path([(x + w * .3, y0 - b * .6), (x + w * .5, y0 - b * .6), (x + w * .5, y0 - b * .25), (x + w * .3, y0 - b * .25)], 0), (255, 206, 116))
        z_ = ease(np.clip((q - .1) / 1.6, 0, 1)); HALO(p, 236, 196, 60 * (1 - z_) + 12, .9 * (1 - .7 * z_))
# ---- 19: small, and asleep
LAND8 = 1.5
def po_sleep(c, u, q, T):   # down, down. It was never as big as it looked from above
    t = min(1, q / LAND8); s = .9 * (1 - ease(t)) ** 1.4 + .40; b = 1 + .02 * np.sin(T * 2.2) * (t >= 1); y = lerp(70, 198, ease(t) ** 1.3)
    with big(c) as p:
        grad(c, (-60, -60, 540, 330), ('0c1034', '080a24', '04040f'), None); [p.part(p.path([(x0, -20), (x0 + s_ * w, -20), (x0 + s_ * (w * .55 + 8 * (i % 2)), 60 + 40 * i), (x0 + s_ * w * .3, 300), (x0, 300)], 0), ((3, 3, 12), (10, 11, 32), c_, (52, 56, 110)), 8, 1.6) for x0, s_ in ((-20, 1), (500, -1)) for i, (w, c_) in enumerate(((190, (18, 20, 52)), (120, (26, 28, 66))))]
        p.fill(p.path([(150, -20), (250, -20), (330, 290), (120, 290)], 0), (150, 176, 255), .10); HALO(p, 236, 200, 130, .5); p.fill(p.path([(90, 232), (236, 226), (390, 233), (500, 250), (500, 300), (-20, 300), (-20, 250)], 1), (14, 15, 40)); p.stroke([(90, 232), (236, 226), (390, 233)], 1.2, (70, 76, 140), .8)
        for a, b_, k in R_(61).uniform(0, 1, (34, 3)): p.dot(140 + 190 * a + 6 * np.sin(T + 9 * a), (270 * b_ + 16 * T) % 236, .6 + 1. * k, (230, 238, 255), .85)
    W = View(0, 0, 1.); at = lambda x, y_: (x - 240, 134.4 + W.cy * 0 + (Y0_ - y_)); Y0_ = W.at((0, 0))[1]; at = lambda x, y_: (x - W.at((0, 0))[0], Y0_ - y_); wob = 20 * (1 - t) * np.sin(q * 5); o = 1. - sm_(.9, 2.0, q) * .97; tone = 1. - .2 * sm_(1.2, 2.2, q)
    with world(c, W, *[0]) as p0: pass
    hx_, hy_ = at(236 + 190 * s, y + 26 * s); hand8(c, W, T, hx_, hy_ - 30 * s * 0, -6 + wob, .55 - .45 * sm_(1., 2., q), 0, s * .62, -1, tone, 0., sh=0); ex, ey = at(236, y - 8 * s); eye8(c, W, T, ex, ey, 62 * s * b, max(.03, o), (-.2, -.5), 0, tone, 0.); cx, cy = at(236 - 14 * s, y - 66 * s * (1 + .0)); crown8(c, W, T, cx, cy, 11 + wob * .6, 0, s * .8 * b, tone, 3)
    with big(c) as p: f = q - LAND8; 0 < f < .9 and FX.puffs(p, 250, 232, 60, f / .9, 9, 3, 0, .25, CLOUD7, flat=.3)
# ---- 20: and what he has in his hand
FLAKE8 = 1.
DROP8, TAKE8 = .25, .75
def po_broom(c, u, q, T):   # he lands. His sword comes after him and he takes it out of the air. Its light goes out, one star after the other; it is only a broom. The snow falls again
    V = aim(X8 + 14, 50, 1.75 + .1 * ease(u), 140); n = int(np.clip(7 - (q - TAKE8 - .03) / .03, 0, 7)); a = 1 - sm_(.8, 1.3, q); night8(c, V, T, 1.5, snow_t=3. + max(0, q - FLAKE8) ** 1.5, mood='still', split=1.); hole8(c, V, 120); sleeping8(c, V, T, .12, x=10, pm='hurt'); SI.dark(c, .12); w = q > FLAKE8; shake(.2 + 7 * bump(q, DROP8, 1, 6))
    with big(c) as p: p.fill(p.path([(60, -20), (260, -20), (420, 290), (40, 290)], 0), (200, 220, 255), .12)
    d = sq([(0, dict(WAIT8, x=X8 - 44, h=128, hip=(0, 43), nf=(-10, 6), ff=(9, 1), nh=(20, 66), fh=(-18, 62), lean=5, ang=-90, look=(.7, -.8), head=6)), (DROP8, dict(x=X8 - 16, h=-7, hip=(0, 38), nf=(-15, 0), ff=(13, 0)), 1), (.36, dict(hip=(2, 23), lean=24, head=-4, nh=(20, 22), fh=(-16, 40))), (.46, dict(look=(.5, .9))), (.58, dict(x=X8 - 4, hip=(0, 38), lean=6, nf=(-6, 4), ff=(3, 0), nh=(18, 58), fh=(-10, 46), head=-12)), (.68, dict(x=X8, nf=(-9, 0), ff=(10, 0), nh=(21, 72))), (TAKE8, dict(hip=(0, 43), nh=(22, 74)), 1), (.86, dict(hip=(0, 40), nh=(20, 50), ang=-66)), (1., dict(hip=(0, 45), nh=(17, 42), ang=-50, look=(.7, -.6), head=6, lean=-1)), (1.15, dict(ang=-60)), (1.6, dict(look=(.9, -.1), head=0, mood='numb')), (2.1, dict(nh=(14, 40), lean=6)), (2.5, dict(lean=16, nf=(-16, 0), ff=(14, 0), hip=(3, 41), mood='plead', nh=(18, 44), ang=-70)), (9, {})], q); x, h = d.pop('x'), d.pop('h')
    if .3 < q < TAKE8:   # hilt up, as it fell off the stone
        f = TAKE8 - q; X, Y = V.at((X8 + 24, 5 + 380 * f + 160 * f * f))
        with big(c) as p: HALO(p, X, Y - 40 * V.s, 60 * V.s, .5)
        OA.upright(c, X, Y - 66 * V.s, .68 * V.s, legend, 180, t=.9, lit=7)
    d8(c, View(V.cx, V.cy - h, V.s), x, 1, dict(d, wind=.15 + .4 * a + .6 * bump(q, DROP8, 1, 2)), T, None if q < TAKE8 else SWORD(n) if not w else OA.BRM(0), .25 + .75 * a, 0, SHINE8 if q < .9 else NIGHT7)
    f = (q - DROP8) / .7; X, Y = V.at((X8 + 32, 22))
    with big(c) as p:
        0 < f < 1 and [FX.puffs(p, *V.at((X8 - 16 + s_ * 46, -5)), 26 * V.s, f, 7, 3 + s_, .8 * s_, .2, SNOW8, size=.22, flat=.3) for s_ in (-1, 1)]; f = q - FLAKE8
        0 <= f < .7 and [p.fill(p.path([v2(X, Y) + A(a_ * 360) * (10 + 52 * b_) * (1 - np.exp(-4 * f)) + (0, 40 * f * f) + A(z) * (1.6 + 2 * k) * (1 - f / .7) for z in (0, 90, 180, 270)], 0), STAR_[2 + int(k > .5)]) for a_, b_, k in R_(71).uniform(0, 1, (26, 3))]
SHOTS_ = [('po_back', 2.5, po_back), ('po_take', 2., po_take), ('po_burst', 3., po_burst), ('po_halt', 3., po_halt), ('po_face', 1.5, po_face), ('po_seris', round(np.ceil((S105 + d_(105) + .3) / B7) * B7, 2), po_seris), ('po_palm', 4., po_palm), ('po_city', 1.5, po_city), ('po_one', 2.5, po_one), ('po_stairs', 3.25, po_stairs), ('po_crown', 2.25, po_crown), ('po_hush', 1., po_hush), ('po_fist', 1., po_fist), ('po_hip', 1., po_hip), ('po_heel', 1., po_heel), ('po_breath', 1.5, po_breath), ('po_star', LST8, po_star), ('po_sky', 3., po_sky), ('po_sleep', 2.5, po_sleep), ('po_broom', 2.5, po_broom)]
SAY_ = [('po_seris', S105, 105), ('po_star', S106, 106)]
_c = lambda n, *L: [(n, a, t) for a, t in L]
CUES_ = [*_c('po_back', (0., 'only snow, and cloth: he stands up'), (.15, 'stone eyelids grind open'), (ROAR8, 'it roars: wind through a mountain, so deep that it is felt; no throat in it')),
         *_c('po_take', (0., 'the roar far off, as if behind snow'), (GRIP8, 'a hand closes round a wooden stick, snow crunches')),
         *_c('po_burst', (.2, 'two strips of paper begin to shake'), (BURST81, 'SEAL SIX bursts: paper, and a glass tone under it'), (BURST82, 'SEAL SEVEN, one step higher'), (LINE8, 'the wood flies off; seven star tones in seven quick steps, the last one stays')),
         *_c('po_halt', (0., 'the star tone holds'), (HALT8, 'THE SNOW STOPS: wind and crowd cut off; only every window of the city hums, very low'), (SINK8, 'the ground gives way under his feet, slow and heavy; pebbles go up')),
         *_c('po_face', (0., 'the hum'), (.45, 'the gold flares; hair lifts, slow, as under water')),
         *_c('po_seris', (0., 'the hum, softer, under her line')),
         *_c('po_palm', (.15, 'a sword goes into the ground, short'), (.6, 'something as big as a street comes down, air is pressed away'), (PALM8 - .08, 'all sound away'), (PALM8, 'BLOW: a mountain on one open hand. Dull, short, and then nothing falls'), (PALM8 + .42, 'the square sets itself down again: one soft thud')),
         *_c('po_city', (JUMP8, 'a thousand roof tiles, bells and cups clink once, all together'), (JUMP8 + .42, 'the whole city lands on its feet: wide, soft, deep; the tower bell just breathes')),
         *_c('po_one', (.5, 'light runs in, rising'), (FIST8 - .08, 'all sound away'), (FIST8, 'BLOW: a fist upwards. Dry crack like ice on a lake, then it goes through the whole arm'), (1.3, 'big stones float, knocking against each other softly'), (2.1, 'the sword out of the ground, ringing')),
         *_c('po_stairs', (0., 'high wind, no drums'), *[(z, 'one boot on stone, each one a tone higher') for z in STEP8]),
         *_c('po_crown', (.62, 'he jumps, a stone falls away'), (CROWN8 - .08, 'all sound away'), (CROWN8, 'BLOW: one cut, long and bright, and a crown splits like slate'), (1.75, 'black points tumble into the deep')),
         *_c('po_hush', (0., 'nothing. Wind, very far')), *_c('po_fist', (HEART8, 'a heartbeat; bandage creaks')), *_c('po_hip', (HEART8, 'a heartbeat, a belt')), *_c('po_heel', (HEART8, 'a heartbeat, stone cracks under a heel')),
         *_c('po_breath', (0., 'no breath to be heard'), (OPEN8, 'the star tone is back, very thin')),
         *_c('po_star', (.25, 'seven star tones one after the other, each comes down and stays: together one chord'), (STAR8 - .35, 'he is gone from the stone'), (STAR8 - .08, 'all sound away'), (STAR8, 'BLOW: not loud. So deep that everything else stops; then a long line of light going down')),
         *_c('po_sky', (0., 'still deaf'), (SKY8, 'the sky tears open from left to right: a wave as wide as the picture; the chord opens with it')),
         *_c('po_sleep', (0., 'something falls and gets smaller'), (LAND8, 'a small thump on sand'), (2., 'stone lids close; it sleeps')),
         *_c('po_broom', (DROP8, 'he lands: two boots, knees, snow'), (TAKE8, 'a hand closes round a falling sword'), (TAKE8 + .05, 'seven small lights go out, downwards, quick'), (FLAKE8, 'light falls off wood like dust; snow falls again'), (1.9, 'he remembers; cloth, one step'))]
if __name__ == '__main__':
    n_ = {n: l for n, l, _ in SHOTS_}; on_ = lambda x: abs(x / (B7 / 2) - round(x / (B7 / 2))) < 1e-6
    assert all(0 <= a < n_[n] for n, a, _ in CUES_) and {n for n, *_ in CUES_} == set(n_); assert all(a + d_(i) <= n_[n] for n, a, i in SAY_), 'a line is longer than its shot'
    assert all(map(on_, [*n_.values(), ROAR8, GRIP8, BURST81, BURST82, LINE8, HALT8, SINK8, PALM8, JUMP8, FIST8, *STEP8, CROWN8, HEART8, OPEN8, STAR8, SKY8, LAND8, DROP8, TAKE8, FLAKE8])), 'every cut and every blow on a beat or half beat'
    t_ = 0.
    for n, l, _ in SHOTS_: print(f'{t_:6.2f} {n} {l}'); t_ += l
    print('ok', round(t_, 2), 's,', len(CUES_), 'sounds', dict(PALM8=PALM8, FIST8=FIST8, CROWN8=CROWN8, STAR8=STAR8))
