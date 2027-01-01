# The film sample as anime: the same story, clock and voices as opening.py, drawn with anime.py, battle_fx.py and places.py. The team battle of team.py sits between the golem rising and the song. The big faces are the director's front views from before: do not redraw them.
#   python3 opening_anime.py still T out.png | part k out.mp4 | check | strip out.png t0 t1 n      full HD, 24 pictures a second
import rubble as RB
import sys, subprocess
import opening as O
CALLS, SAY = list(O.CALLS), list(O.SAY)
from places import *
import team as TM, brand as BR, finish as FI, reveal as RE, lens, fight2 as F2
from team import WHO5
import names as NA
from lens import CAM, shake, pulse
st, GX = O.st, 170.; W_, H_ = 1920, 1080; FPS = 24; INS = st('s0'); GAP = TM.LEN; LEN = O.LEN + GAP
fold = lambda T: T if T < INS else None if T < INS + GAP else T - GAP   # second of the film -> second of opening.py (None = inside the team battle)
unfold = lambda t: t if t < INS else t + GAP
POST = {}   # what a shot asks of the finished picture: ink, split, bars, white, dim
VC = dict(kaen='dain'); LOOK_ = (.35, .6); NIGHTC = (10, 20, 60)
tk = lambda i, T: O.mouth(i, T) > 0
FEEL = dict(aldric=((0, 'focus'), (.45, 'rage'), (1.3, 'strain'), (2.0, 'sneer'), (2.8, 'shock'), (3.35, 'sneer'), (4.3, 'worry'), (5.07, 'shock'), (5.7, 'joy')), kaen=((0, 'grim'), (.6, 'strain'), (1.3, 'calm'), (2.4, 'focus'), (2.8, 'strain'), (3.3, 'calm'), (4.8, 'focus'), (5.1, 'calm')), seris=((0, 'worry'), (.77, 'shock'), (1.4, 'focus'), (2.2, 'strain'), (2.75, 'rage'), (3.3, 'sneer'), (3.95, 'focus'), (5.1, 'shock'), (6.3, 'relief')), voss=((0, 'grim'), (4.1, 'focus'), (4.78, 'shock'), (5.3, 'relief'), (6.2, 'calm')), mirelle=((0, 'worry'), (.77, 'shock'), (1.4, 'worry'), (2.5, 'shock'), (3.3, 'relief'), (3.9, 'worry'), (5.07, 'shock'), (6.2, 'joy')))   # what each feels at each second of the fight
feel = lambda w, t: [m for a, m in FEEL[w] if a <= t][-1]
def big_hit(kind, age, x, y, k=1.): 0 <= age < BR.LONG[kind] and POST.update(hit=(kind, age, 4 * x, 4 * y, k))   # every great blow has its own picture; the broken screen comes once, for the last punch
def sun(c, V, T): FX.pass_(c, V, T)
def day(c, V, T):
    with big(c) as p: sun(c, V, T)
    NA.put(c)
def air(c, V, T, cam=None):
    with big(c) as p: hz = V.at((0, 0), 1e6)[1]; shafts(p, 104 - V.cx * V.s * .05, hz - 46, T); bokeh(p, T, (V.cx if cam is None else cam) * V.s)
def fx(c, V, *F):   # (start, length, picture) as in team.py: only what is alive now
    with big(c) as p: [f(p, V, min(1., q / n), q) for q, n, f in F if 0 <= q < n]
at = lambda t, F: [(t - t0, n, f) for t0, n, f, b in F]
# ---- the betrayal
def pinned(c, u, q, T):
    hit = np.exp(-max(0, q - .13) * 7) * (q >= .13); shake(6 * hit); V = View(-6, 0, 1.55 + .20 * ease(q / 1.7)); hall(c, V, T, .4 + .6 * ease(q / .5)); a = .35 + .65 * ease((q - .1) / .5); X, Y = V.at((4, 0)); Y += 4
    with big(c) as p: p.glow(X, Y, 120 * V.s, (255, 170, 60), .35 * a); FX.mcircle(p, 'lock', X, Y, 104 * V.s, min(0., q - O.CLICK), min(1, a * 1.1), .24, .9 + .4 * a + .8 * np.exp(-max(0, q - O.CLICK) * 6) * (q > O.CLICK))
    e = ease((q - .3) / .6); w = lambda s: .22 * np.sin(T * 2.3 + s) + .5 * hit
    for who, x, d, p_, s in (('voss', -96, 1, dict(nh=(12, 46), fh=(6, 50), head=16, prop=None, mood='guilt', lean=4), 1), ('seris', 80, -1, dict(nh=(22, 58), ang=86, fh=(12, 40), mood='grim', prop=1), 2), ('mirelle', 128 - 16 * e, -1, dict(nh=(12 + 14 * e, 48 + 28 * e), fh=(8 + 14 * e, 50 + 24 * e), lean=6 + 12 * e, head=8 * e, prop=None, mood='shock' if q < .5 else 'hurt'), 3)): man(c, V, who, x, d, dict(P(), **{**p_, 'wind': w(s), 'blink': blink(T, s), 'look': (.6, -.7)}), T, 42, HALL_, .5, 0.)
    down = 34 * (1 - ease((q - .02) / .11)); man(c, V, 'kaen', 46, -1, dict(P(), prop=None, hip=(0, 23 - 2 * hit), lean=26 + 5 * hit, nf=(-20, 0), ff=(13, 0), nh=(27, 5), fh=(25, 50), head=-20, mood='shock' if q < .13 else 'pain' if q < .6 else 'hurt', look=(.6, .8), wind=.2 + .5 * hit), T, 0, HALL_, .5, 0.)
    man(c, V, 'aldric', -26, 1, dict(P(), prop=1, hip=(0, 42 - 3 * hit), lean=12, nf=(-16, 0), ff=(14, 0), nh=(24, 58 + down), fh=(20, 64 + down), ang=-66, mood='rage' if q < .6 else 'grim', look=(.5, -.6), wind=w(5) + .2), T, 0, HALL_, .5, 0.)
    fx(c, V, *at(q, [(.13, .3, lambda p, V, a, s: FX.sparks(p, *V.at((8, 2)), 60 * V.s, a, 22, 3, 90, 80), 0), (.13, .2, lambda p, V, a, s: FX.star(p, *V.at((8, 3)), 26 * V.s, a), 0), (.13, .5, lambda p, V, a, s: FX.ring(p, *V.at((4, 0)), 170 * V.s, a, .24, FX.STAR), 0), (O.CLICK, .5, lambda p, V, a, s: FX.ring(p, *V.at((4, 0)), 150 * V.s, a, .24, FX.STAR, .08), 0)]))
    big_hit('focus', q - .13, X, Y)
    with big(c) as p: beam(p, [(X - 95 * V.s, Y), (X + 95 * V.s, Y), (X + 110 * V.s, Y - 120), (X - 110 * V.s, Y - 120)], (255, 170, 60), .16 * a, 14); gather(p, X, Y - 30, -T, .30 * a, 200, ((255, 200, 90), (255, 226, 150), (255, 160, 60))); bokeh(p, T, 0, (255, 200, 110), 40, .8)
def smile(c, u, q, T):
    V = View(20, 0, 2.2)
    with soft(c, 9): hall(c, V, T, 1.)
    with big(c) as p: p.glow(240, 320, 260, (255, 170, 70), .6)
    face(c, 'aldric', 0, 10 - 6 * u, 1 + .05 * u, DIM(.42, .0, (10, 8, 34)), (255, 190, 100), **(dict(lid=.7, mouth=7, brow=.8, look=-6) if q < .40 else dict(lid=.0, mouth=4, brow=.2) if q < .52 else dict(lid=.35, mouth=4, brow=-1.)))   # ashamed, shuts it out, goes hard
    with big(c) as p: beam(p, [(-20, 290), (500, 290), (420, 130), (60, 130)], (255, 170, 70), .16, 24); bokeh(p, T, 0, (255, 200, 110), 40, .9)
def closing(c, u, q, T):   # from below: the floor closes over him like an eye
    k_ = 1 - ease(q / 1.55) ** 1.4; h = 118 * k_; xs = np.linspace(4, 476, 41); y = np.clip(1 - ((xs - 240) / 236) ** 2, 0, 1); L = [(a, 128 - h * b) for a, b in zip(xs, y)] + [(a, 128 + h * .92 * b) for a, b in zip(xs[::-1], y[::-1])]; pic = skia.Path(); pic.addPoly([skia.Point(float(a) * 4, float(b) * 4) for a, b in L], True)
    c.save(); c.clipPath(pic, True)
    with big(c) as p: rad(c, 240, 120, 270, ('fff6d8', 'ffd88c', 'e08a48', '6a2c3a'), [0, .35, .75, 1.]); [beam(p, [(240, 110), v2(240, 110) + A(a + 5 * T) * 400, v2(240, 110) + A(a + 5 * T + 8) * 400], (255, 240, 190), .22, 5) for a in range(0, 360, 24)]
    V = View(0, 26, 2.15)
    for who, x, lean, p_ in (('voss', -118, 26, dict(nh=(20, 60), head=20, mood='guilt')), ('seris', 112, 30, dict(nh=(20, 60), ang=92, prop=1, mood='sneer')), ('aldric', -58, 26, dict(nh=(8, 50), ang=-86, head=8, prop=1, mood='grim')), ('mirelle', 50, 40, dict(nh=(40, 26 + 10 * u), fh=(36, 34), mood='cry'))): man(c, V, who, x, 1 if x < 0 else -1, dict(P(), **{**dict(lean=lean, mood='cold', prop=None, wind=.3 + .2 * np.sin(T * 3 + x), look=(.6, -.8)), **p_}), T, 0, GOLD_, 0)
    c.restore(); c.save(); c.clipPath(pic, skia.ClipOp.kDifference, True)
    with big(c) as p: blocks(p, -20, -20, 500, 290, 58, 30, 6, .75 + .5 * k_); p.glow(240, 128, 250, (255, 170, 60), .4 * k_ + .06); FX.mcircle(p, 'lock', 240, 128, 112, min(0., q - 1.5), .3 + .7 * ease(q / 1.3), 1., 1.1 - .2 * k_)
    c.restore()
    with big(c) as p: r = p.path(L, 0); FX.plus(p, r, (0, 0, 0), 0); p.stroke([(a, b) for a, b in L] + [L[0]], 3.4, (60, 30, 40), 1, 0); p.stroke([(a, b) for a, b in L] + [L[0]], 1.5, (255, 220, 130), 1, 0); [FX.chunks(p, View(0, 0, 1.), 240 + e, 200, q - .2 - .2 * i, 4, i, .3, 2.4) for i, e in enumerate((-150, 90, 160, -40))]
    g = ease(q / 1.3); l = min(1, k_ * 1.7); hand(c, O.reach_, 268 - 14 * g + 1.6 * np.sin(T * 13), 236 - 46 * g, 1.02 + .10 * g, .55 + .45 * g, 5 - 4 * g, tone=(((255, 220, 150), .25 * l), ((20, 14, 50), .55 - .45 * l), ((8, 8, 30), .85 - .3 * l))); POST['dim'] = 1. if k_ > .02 else float(np.clip(1 - (q - 1.5) / .3, 0, 1))
# ---- in the dark
def eyes(c, u, q, T):
    c.clear(C4((4, 5, 11))); a = ease((q - .2) / .3)
    with big(c) as p: p.glow(240, 150, 170, (60, 80, 170), .30 * a)
    face(c, 'dain', 0, -6 - 3 * u, 1 + .03 * u, DIM(.60, .74, (4, 5, 14)), (60, 84, 170), a, mend=.5 + .5 * (q > .8), **(dict(lid=0., mouth=4, brow=.5) if q < .30 else dict(lid=.7, mouth=7, brow=1., power=.3) if q < .74 else dict(lid=0., mouth=4, brow=0.) if q < .82 else dict(lid=.45, mouth=4, brow=-1., power=1., look=2)))   # hurt first, then not any more
def lid(c, u, q, T, feel=('grim', 'calm')):   # one finger
    th = np.radians(5.6 * ease((q - .75) / .75) * (1 - ease((q - 2.75) / .30) ** 3)); op = float(th / np.radians(5.6)); s = 1.25; X = 200.; Y0, PV = 118., 330.; bang = np.exp(-max(0, q - 3.05) * 6) * (q > 3.05); shake(8 * bang + .8 * (.75 < q < 1.5)); under = lambda x: Y0 - (PV - x) * np.tan(th); V = View((240 - X) / s, 0, s); GR = GY + 1
    with big(c) as p:
        blocks(p, -20, Y0 - 6, 500, GR - 4, 50, 25, 3, .85 + .5 * op); grad(c, (-20, Y0, 500, GR), ('04050c', '04050c'), None, .30 * (1 - op)); blocks(p, -20, GR - 4, 500, 300, 70, 17, 9, 1. + .5 * op); blocks(p, -20, -20, 500, Y0, 74, 32, 4, .6)
        p.fill(p.path([(36, -10), (PV, -10), (PV, Y0), (36, Y0)]), (3, 4, 9)); sky = p.path([(36, Y0), (PV, Y0), (36, under(36))]); p.fill(sky, (238, 246, 255)); op > .02 and FX.plus(p, sky, (200, 226, 255), .8 * op, 9)
        c.save(); c.translate(PV, Y0); c.rotate(float(np.degrees(th))); c.translate(-PV, -Y0); q_ = p.path([(36, Y0 - 58), (PV, Y0 - 58), (PV, Y0), (36, Y0)]); p.part(q_, STONE_[:1] + tuple(hx(z) for z in ('1c2840', '2c3e5e', '5a78a4')), 7, 1.6, .9); [p.stroke([(x, Y0 - 58), (x + 2, Y0 - 34), (x - 1, Y0)], .8, STONE_[0], .8, 0) for x in range(85, 330, 49)]; GLW = .55 + .45 * np.sin(T * 2) * .3
        for y in (Y0 - 40, Y0 - 22): p.stroke([(38, y), (PV - 2, y)], 2.4, (84, 44, 16)); p.stroke([(38, y), (PV - 2, y)], 1.1, (255, 200, 90))
        for x in range(46, 326, 21): p.stroke([(x, Y0 - 38), (x + 5, Y0 - 31), (x, Y0 - 24)], 1.2, (255, 196, 84), GLW + .3, 0); p.stroke([(x + 9, Y0 - 37), (x + 9, Y0 - 25)], 1.2, (255, 196, 84), GLW + .3, 0)
        FX.plus(p, p.path([(38, Y0 - 42), (PV - 2, Y0 - 42), (PV - 2, Y0 - 20), (38, Y0 - 20)]), (255, 160, 50), .20 * GLW + .1, 6); op > .02 and p.stroke([(36, Y0), (PV, Y0)], 2.2, (226, 240, 255), op); c.restore()
        op > .01 and (beam(p, [(36, Y0), (36 + 205 * op, Y0), (36 + 250 * op + 105, GR + 40), (26, GR + 40)], (170, 206, 255), .55 * op, 7), beam(p, [(60, Y0), (60 + 90 * op, Y0), (120 + 120 * op, GR + 40), (70, GR + 40)], (220, 236, 255), .35 * op, 4), p.glow(130, GR, 150, (150, 190, 255), .4 * op))
    hy = (GY - (under(X + 7))) / s; r_ = ease((q - .15) / .45) * (1 - ease((q - 3.1) / .4)); nh = (6 * r_ + 9 * (1 - r_), (hy - 7) * r_ + 42 * (1 - r_)); tone = tuple((tuple(int(a * (1 - op) + b * op) for a, b in zip(x[0], y[0])), x[1] * (1 - op) + y[1] * op) for x, y in zip(CELL_, (((190, 220, 255), .34), ((90, 120, 190), .10), ((20, 24, 70), .36)))); pp = dict(P(), prop=None, nh=nh, fh=(-4, 41), nf=(-8, 0), ff=(8, 0), hip=(0, 45), lean=-2, head=-14 * r_ * (q > .8), mood=feel[0] if q < .75 else feel[1] if q < 2.6 else 'sad' if q < 3.8 else 'shock', look=(.3, .8 if .4 < q < 3 else 0), blink=2.3 < q < 2.42 or 3.5 < q < 3.6, wind=.8 * op + .06 * np.sin(T * 1.3), cuff=1)
    man(c, V, 'kaen', 0, 1, pp, T, 0, tone, .45, -.2 - .8 * op, (4, 6, 20)); g_ = F2.grip(pp)
    with big(c) as p:
        if r_ > .5: gx, gy = V.at((g_[0] + .4, g_[1])); f = p.tube([(gx, gy - 1.5), (gx + .8, gy - 8.6)], (2., 1.45)); p.part(f, 'skin', 1., .5, 1.2)   # the finger
        if op > .1: [p.dot(x, y, .5 + .7 * v, (255, 255, 255), .9 * op) for a, b, v in np.random.default_rng(3).uniform(0, 1, (70, 3)) for x, y in [(44 + 150 * a + 40 * b * q, Y0 + (b * 118 + (22 + 20 * v) * q) % 122)] if x < 40 + 205 * op + (y - Y0) * .8]
        if q > 3.05: s_ = q - 3.05; [p.fill(p.path([v2(40 + 290 * a, y) + A(60 * i + 400 * s_ * v) * (.8 + 2.2 * v) for i in range(5)]), (110, 124, 150)) for a, b, v in np.random.default_rng(8).uniform(0, 1, (70, 3)) for y in [Y0 + 200 * s_ ** 2 * (1 + v) * 2 + 8 * b] if y < GR + 14 * b]; FX.puffs(p, 180, Y0 + 2, 150, min(1, s_ / 1.), 22, 4, 0, -.25, ((10, 14, 30), (34, 48, 80), (70, 94, 140), (140, 170, 210)), size=.10, flat=.10)
        k = ease((q - 3.75) / .22) * (1 - (4.42 < q < 4.50))   # somebody is watching, and he is a lot bigger
        if k > .05:
            p.glow(392, 150, 80, (200, 40, 30), .4 * k)
            for dx in (-34, 34): sg = np.sign(dx); q_ = p.path([(392 + dx - 23 * sg, 150 + 5 - 0 * sg), (392 + dx - 4 * sg, 150 - 7 * k), (392 + dx + 24 * sg, 150 - 9 * k), (392 + dx + 8 * sg, 150 + 7 * k)], 1); FX.plus(p, q_, (255, 60, 30), .8 * k, 5); p.fill(q_, (226, 52, 34)); p.clip(q_); p.dot(392 + dx - 2 * sg, 149, 5.4, (255, 206, 90), 1, 7); p.dot(392 + dx - 2 * sg, 149, 1.7, (40, 4, 10), 1, 7); c.restore()
def title(c, u, q, T):
    c.clear(C4((4, 5, 12))); a = ease(q / .15); k = 1 + .5 * np.exp(-q * 14)
    with big(c) as p: rad(c, 240, 128, 300, ('2a1a38', '120c22', '04050c'), [0, .5, 1]); c.save(); c.clipPath(p.path([(-20, 84), (500, 84), (500, 186), (-20, 186)], 0), skia.ClipOp.kDifference, True); FX.mcircle(p, 'lock', 240, 134, 118, T, 1, 1., .8 * a); c.restore(); gather(p, 240, 134, T, .3, 220, ((255, 200, 90), (255, 226, 150), (255, 160, 60))); bokeh(p, T, 0, (255, 200, 110), 30, .8)
    c.save(); c.translate(960, 560); c.scale(k, k); c.translate(-960, -560); text(c, 'SEALED FOR', 'CinzelDecorative-Black.ttf', 74, 960, 430, (250, 240, 214), lw=12, a=a, track=8); text(c, '1,000 YEARS', 'CinzelDecorative-Black.ttf', 190, 960, 604, lw=20, line=(50, 14, 20), grad_=((255, 250, 210), (232, 142, 44)), a=a, track=4); text(c, 'by his own hero party', 'AlegreyaSans-ExtraBold.ttf', 60, 960, 700, (222, 214, 200), lw=10, a=ease((q - .15) / .2)); c.restore(); BR.stamp(c, 1420, 716, 50, q - .45); POST['white'] = .5 * np.exp(-q * 16)
# ---- the fight, once: t in seconds of the fight
def kit(w, k, p, t, T): return dict(p, wind=F2.wind(k, t) + .35 + .15 * np.sin(T * 3.1 + len(w)), mood=feel(w, t), look=(.35, .7 if t < 6 else -.3), blink=blink(T, len(w)))
def alive_(p, T, seed, fear=0.): e = p.get('eye'); m = p['mood']; p = alive(p, T, seed, fear); p['mood'] = 'shock' if fear > .3 else m; return p
def battle(c, t, cx, cy, s, T, hide=(), frozen=False, shake_=True, mood={}):
    jolt = max([np.exp(-(t - a) * 8) * b for a, b in ((.77, 5), (1.17, 5), (2.85, 5), (3.18, 4), (5.07, 3), (6.05, 9)) if t >= a] + [0]) if shake_ else 0; shake(1.3 * jolt); V = View(cx, cy, s); gp = O.gpose(t); day(c, V, T)
    if t < 6.05: gp['lean'] += .8 * np.sin(T * 1.7)
    fear = max([b * np.clip((t - a) / .10, 0, 1) * np.exp(-max(0, t - a - .25) * 4) for a, b in O.FEAR if t > a] + [0])
    fx(c, V, *[(t - t0, 9., lambda p, V, a, q, x=x, r=r, k=k, d=d: FX.cracks(p, V, x, q / .12, r, k, 0, .8 * np.exp(-q * 5), d)) for t0, x, r, k, d in ((.77, 24, 60, 3, .25), (2.85, 92, 84, 4, 1.), (6.05, 250, 190, 5, 1.))], (t - .77, .45, lambda p, V, a, q: FX.ring(p, *V.at((24, 0)), 150 * V.s, a, .22)), (t - 2.85, .45, lambda p, V, a, q: FX.ring(p, *V.at((92, 0)), 160 * V.s, a, .22)), (t - 6.05, .6, lambda p, V, a, q: FX.ring(p, *V.at((250, 0)), 330 * V.s, a, .22)))
    if .765 < t < 1.75:   # the furrow his heels cut
        with big(c) as p: X, Y = V.at((-14, 0)); X2 = V.at((min(28., 42 - 14 * ease((t - .765) / .27)), 0))[0] + 26 * s; [p.fill(p.path([(X, Y + d), (X2, Y - 1.6 * s + d), (X2 + 3, Y + d), (X2, Y + 1.8 * s + d)]), (62, 26, 56)) or p.stroke([(X, Y + 1.6 * s + d), (X2, Y + 2.1 * s + d)], .7 * s, (255, 190, 150)) for d in (0, 5 * s)]
    for w, k, z in O.TEAM: x, d, p = O.pose(k, t); w == 'voss' and p.update(draw=4.28 < t < 4.755); w not in hide and man(c, V, w, x, d, alive_(kit(w, k, p, t, T), T, z, fear * (not (w == 'voss' and 4.1 < t < 5.6))), T, z)
    golem(c, V, T, gp, GX)
    for w, k in O.FRONT:
        x, d, p = O.pose(k, t)
        if w in hide: continue
        if w == 'kaen' and .765 < t < 1.1: p['nf'], p['ff'] = ((q[0], 0.) for q in (p['nf'], p['ff']))
        p = kit(w, k, p, t, T); w in mood and p.update(mood=mood[w])
        if w == 'aldric' and .9 < t < 1.2:   # his own light behind him while he falls
            for b, al in ((.09, .20), (.06, .32), (.03, .46)): x_, d_, p_ = O.pose(k, max(.9, t - b)); X, Y = (4 * v for v in V.at((x_, 0))); p_['prop'] = 1; p_['at'] = (x_, 0); AN.figure(c, X, Y, 4 * s, w, p_, d_, T, alpha=al, tint=(255, 206, 90))
        man(c, V, w, x, d, p, T, 0)
    if 'seris' not in hide: x, d, p = O.pose(O.SER, t); man(c, V, 'seris', x, d, alive_(kit('seris', O.SER, p, t, T), T, 5, fear * (not 2.2 < t < 3.6)), T, O.NEAR)
    tip = lambda q, r: (lambda x, d, p: V.at((x + d * (F2.grip(p) + A(p['ang']) * r)[0], (F2.grip(p) + A(p['ang']) * r)[1])))(*O.pose(O.ALD, q))
    with big(c) as p:
        if .78 < t < 1.17:   # the stone cracks here, before anybody cuts anything
            r = np.random.default_rng(2); o = v2(GX + gp['near'][0], gp['near'][1]); g = ease((t - .84) / .25)
            for a in (200, 235, 268, 300, 335): L = [o + (0, -24)]; [L.append(L[-1] + A(a - 180 + r.uniform(-45, 45)) * 11 * g) for _ in range(4)]; L = [V.at(z) for z in L]; FX.plus(p, p.path(L, 0, False), (0, 0, 0), 0); p.stroke(L, 2.6 * s, (150, 50, 20), .8, 0); p.stroke(L, 1.1 * s, (255, 226, 130), 1, 0)
        if 1.06 < t <= 1.30: Q_ = np.linspace(max(1.03, t - .075), t, 10); FX.smear(p, [tip(q, 68) for q in Q_], [tip(q, 22) for q in Q_], FX.STAR)
        if 2.5 < t < 3.12: k = ease((t - 2.5) / .22) * (1 - ease((t - 2.87) / .2)); X, Y = V.at((-72, 84), O.NEAR); p.glow(X, Y, 60 * s, (255, 110, 40), .6 * k); FX.mcircle(p, 'fire', X, Y, 44 * s, T * 3, k, 1., 1.2 * k); t < 2.8 and gather(p, X, Y, T, .7 * k, 60 * s, ((255, 200, 90), (255, 140, 50), (255, 240, 190)))
        b, b0 = O.ball(t), O.ball(max(2.801, t - .03))
        if b is not None and b0 is not None: z = O.NEAR * (1 - (t - 2.80) / .38); X, Y = V.at(b, z); Xo, Yo = V.at(b0, z); FX.bolt(p, X, Y, 11 * s, X - Xo + .1, Y - Yo, T)
        z = O.arrow(t)
        if z: q_, v = z; v = AN.unit(v); pa = lambda q: V.at(q, 70 * np.clip((56 - q[0]) / 182, 0, 1)); a, b = v2(*pa(q_ - v * 60)), v2(*pa(q_)); e = AN.unit(b - a); m = v2(-e[1], e[0]) * s; q_ = p.path([a, b - e * 7 * s + m * 1.6, b + e * 6 * s, b - e * 7 * s - m * 1.6]); FX.plus(p, q_, FX.WIND[1], .9, 3); p.fill(q_, FX.WIND[3])
        if 4.45 < t < 4.76: X, Y = V.at((-130, 77), 70); FX.mcircle(p, 'aim', X, Y, 24 * s, T, ease((t - 4.45) / .1), 1., 1.2); gather(p, X, Y, T, .5, 50 * s, ((170, 250, 170), (240, 255, 220), (90, 210, 120)))
    F = [(t0, .7, lambda p, V, a, q, x=x, n=n: FX.puffs(p, *V.at((x, 2)), (24 + 2.6 * n) * V.s, a, 13 + int(n / 2), int(abs(x)) + 2, -.3, .2, size=.14, flat=.34), 0) for t0, x, n in O.PUFF[:-2] if not (x == -10 or 'kaen' in hide)]
    F += TM.hit(.77, 36, 92, 44, FX.STAR, 2) + TM.hit(1.17, 24, 134, 58, FX.STAR, 3) + [(1.17, 9., lambda p, V, a, q: FX.chunks(p, V, 21, 124, q, 26, 9, 1.1, 8), 0), (1.17, .5, lambda p, V, a, q: FX.ring(p, *V.at((24, 134)), 120 * V.s, a, .9, FX.STAR, .1), 0)] + TM.hit(2.85, 92, 84, 44, FX.STONE, 5) + [(3.18, .62, lambda p, V, a, q: FX.boom(p, *V.at((124, 158)), 66 * V.s, a, 6), 0), (3.18, 9., lambda p, V, a, q: FX.chunks(p, V, 124, 150, q, 16, 6, 1., 6), 0)] + TM.hit(4.95, 56, 99, 22, FX.WIND, 7) + TM.hit(5.07, *O.EYE, 56, FX.STAR, 8) + [(5.07, 1.4, lambda p, V, a, q: FX.sparks(p, *V.at(O.EYE), 130 * V.s, a, 30, 9, 200, 60, FX.FIRE, .8), 0)] + TM.slam(6.05, 262, 150, 14, 1.0) + [(6.10, 1.5, lambda p, V, a, q: FX.puffs(p, *V.at((250, 2)), 230 * V.s, a, 40, 15, -.2, .2, size=.07, flat=.13), 0)]
    fx(c, V, *at(t, F))
    with big(c) as p: near_ = [(.775, (34, 92)), (1.17, (24, 134)), (3.18, (124, 158)), (5.07, O.EYE)]; [FX.radial(p, *V.at(z), T, 40, 96, (255, 250, 230), .55 * np.exp(-(t - a) * 9)) for a, z in near_ if a <= t < a + .16]
    [big_hit(k, t - a, *V.at(z)) for k, a, z in (('press', 1.17, (24, 134)), ('ink', 5.07, O.EYE))]; air(c, V, T, cx); return V
BLOW = (.775, 1.165, 1.17, 2.845, 3.18, 5.07, 6.05)
def piece(R, hide=(), song=False):
    def f(c, u, q, T):
        _, tm, cx, cy, s = R; e = .7 * u + .3 * ease(u); t = float(np.interp(q, *zip(*tm))); v = lambda k: float(k[0] + (k[1] - k[0]) * e); battle(c, t, v(cx), v(cy), v(s), T, hide)
        for (a, x), (b, y) in zip(tm, tm[1:]):   # he stops for a breath where it hits: the first picture of that is ink
            if abs(x - y) < 1e-6 and a <= q < a + 1 / 24 and x in BLOW and not song: POST['ink'] = 1
        song and gilt(c, T)
    return f
def gilt(c, T):   # the song: an old painting, warm, in a gold frame
    c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kMultiply, Color=C4((255, 236, 196)))); POST['frame'] = 1; POST.pop('hit', None)
def frame_(c, T):   # stands still while the picture shakes
    p = AN.Pen(c, -1, 1.6); r = lambda m, rx: (lambda q: (q.addRoundRect(skia.Rect.MakeLTRB(m, m, W_ - m, H_ - m), rx, rx), q)[1])(skia.Path()); ring = lambda a, b, x, y: skia.Op(r(a, x), r(b, y), skia.PathOp.kDifference_PathOp); p.fill(ring(-20, 40, 0, 26), (36, 14, 26)); g = ring(8, 34, 8, 24); p.part(g, 'gold', 6, 3); p.stroke(r(50, 20), 3, M['gold'][2]); p.stroke(r(21, 16), 3, M['gold'][0])
    for x, y, a in ((44, 44, 0), (W_ - 44, 44, 90), (W_ - 44, H_ - 44, 180), (44, H_ - 44, 270)):
        c.save(); c.translate(x, y); c.rotate(a); [p.part(p.tube(L, w), 'gold', 5, 2) for L, w in (([(0, 0), (60, 4), (110, 30), (92, 58), (70, 40)], (13, 11, 9, 7, 3)), ([(0, 0), (4, 60), (30, 110), (58, 92), (40, 70)], (13, 11, 9, 7, 3)), ([(6, 6), (46, 46)], (12, 3)))]; p.part(p.path([A(i * 45) * (22 if i % 2 else 30) for i in range(8)]), 'gold', 5, 2); p.dot(0, 0, 10, M['red'][2]); p.dot(-3, -3, 3.4, (255, 214, 200)); c.restore()
    for i in range(9): x = 260 + 175 * i; [p.part(p.path([(x - 16, y), (x, y - 9), (x + 16, y), (x, y + 9)]), 'red', 3, 1.4, .8) for y in (21, H_ - 21)]
def back_(c, u, q, T): t = 6.6 * (1 - ease(u)) + .4 * ease(u); battle(c, t, 20, 0, 1.0, T, shake_=False); POST['rewind'] = 1; POST.pop('hit', None)
def cheer(c, u, q, T):
    t = 6.6 + q; m = 'joy' if tk(7, T) else 'sneer'; V = View(22 - 6 * u, 0, 1.5 + .06 * u); battle(c, t, V.cx, 0, V.s, T, mood=dict(aldric=m))
def turns(c, u, q, T):   # he saw it
    V = View(-40, 0, 2.2)
    with soft(c, 9): day(c, V, T)
    face(c, 'aldric', -10, 2, 1 + .03 * u, (((255, 210, 150), .10), ((0, 0, 0), 0), ((90, 30, 70), .22)), (255, 236, 180), **(dict(lid=.5, mouth=2, brow=.4) if q < .3 else dict(lid=.6, mouth=3, brow=.2) if q < .45 else dict(lid=1., look=6, mouth=1, brow=1.) if q < .95 else dict(lid=.35, look=7, mouth=4, brow=-1.)))   # glad, sees it, understands, and hates it; air(c, V, T, 0)
def deadpan(c, u, q, T):
    V = View(60, 0, 2.2)
    with soft(c, 9): day(c, V, T)
    face(c, 'dain', 8, 2, 1 + .03 * u, (((255, 210, 150), .10), ((0, 0, 0), 0), ((90, 30, 70), .22)), (255, 236, 180), **(dict(lid=.9, look=0, mouth=7, brow=.8) if q < .2 else dict(lid=.4, look=-6, mouth=0 if not q < 1.0 else O.mouth(8, T), brow=.4)))   # caught; air(c, V, T, 0)
def travel(c, u, q, T):   # five of us, the evening before
    fear = ease((q - 1.72) / .25); shake(.5 * fear + sum(pulse(q, a, b) for a, b in O.WARN)); go = STRIDE * 1.15 * q; V = View(-64 + go, 2 + 3 * u, 1.18 + .06 * u); day(c, V, T)
    for who, x, z, f in sorted((('aldric', 42, 0, 0), ('seris', -12, 60, .37), ('voss', -62, 110, .61), ('mirelle', -112, 0, .22), ('kaen', -166, -34, .8)), key=lambda a: -a[2]):
        p = dict(walk(1.15 * q + f, who), prop=1, mood=dict(aldric='sneer', mirelle='smile', seris='cold', voss='focus').get(who, 'sad'), blink=blink(T, abs(x)), look=(-.6, 0) if who == 'mirelle' and .9 < q < 2 else (.35, 0), wind=.45 + .2 * np.sin(T * 3 + x))
        who in ('seris', 'mirelle') and p.update(nh=(24, 57)); who == 'voss' and p.update(nh=(28, 50)); who == 'kaen' and p.update(pack=pack, lean=11)
        if fear > .3: p.update(mood=dict(kaen='grim', voss='grim', mirelle='worry').get(who, 'shock'), look=(.8, -.4), blink=0, head=p['head'] - 7 * fear, lean=p['lean'] - 5 * fear)
        man(c, V, who, x + go, 1, p, T, z)
    pebbles(c, V, q, O.WARN, V.cx * V.s)
    with big(c) as p:
        for i in range(10):   # what their boots kick up
            for k, (x, z, f) in enumerate(((42, 0, 0), (-112, 0, .22), (-166, -34, .8))): s_ = 1.15 * q + f - i * .5; 0 < s_ / 1.15 < .5 and FX.puffs(p, *V.at((x + 12 + STRIDE * (1.15 * q - s_), 1), z), 11 * V.s, s_ / .575, 5, i * 3 + k, -.6, .2, size=.18, flat=.2)
    air(c, V, T); near(c, View(0, 0, 1), T, at=(-250 - 60 * u, 260 - 60 * u))
def pebbles(c, V, q, beats, cam=0., y0=0):   # every loose stone jumps on every beat, each a hair later than the shock
    with big(c) as p:
        for i, (a, b, k, e, f) in enumerate(O.PEB):
            y = HZ + 8 + y0 + (H - HZ - 14 - y0) * b; x = (a * 620 - cam * (.7 + .8 * b)) % 620 - 70; r = 1.1 + 2.8 * b * (.5 + k); up_ = 0.
            for t0, j in beats: t = q - t0 - .05 * e; v = (34 + 20 * j * (.5 + f)) * (.6 + .6 * b); up_ = max(up_, v * t - 190 * t * t if t > 0 else 0)
            p.dot(x + 1, y + .8, r * 1.1, (60, 24, 60), .45, r * .35); p.part(p.path([v2(x, y - up_ - r * .5) + A(60 * n + 50 * f + 14 * up_) * r * (.75 + .3 * ((n * 7 + i) % 3) / 2) * (1, .8) for n in range(6)]), ((44, 22, 50), (104, 58, 92), (184, 116, 122), (255, 210, 166)), r * .5, r * .2, 1.)
def boss(c, u, q, T):   # and what stood in the pass; seen from where Dain stood
    RI = O.RISE; e = sum(w * ease((q - a) / .25) for a, _, w in O.HEAVE); beats = [(a, b) for a, b, _ in O.HEAVE] + [(RI, 8.)]; shake((1. + 1.6 * q) * (q < RI) + sum(pulse(q, a, b) for a, b in beats[:-1]) * (q < RI) + pulse(q, RI, 12., 3.6) + pulse(q, RI + .34, 3.2, 2.2, .15)); s = 1.0 + .07 * ease((q - RI) / 1.1); V = View(60, 14, 2.); gy = HZ + 28 + 22; k_ = ease(q / RI); hot = float(k_ * np.clip(2.2 - q * .7, 0, 1)); day(c, V, T)
    with big(c) as p:
        for a, j in O.CRACK:   # the pass splits open from where he stands
            L = [(252 + 24 * n * k_ * 1.35 * np.cos(np.radians(a + 22 * j[n - 1])) * (1 + .1 * n), gy + max(-8, 24 * n * k_ * .36 * np.sin(np.radians(a + 22 * j[n - 1])))) for n in range(1, 9)]; g = p.tube(L, np.linspace(5.5, .3, 8) * k_ + .1); p.stroke(g, 1.4, (255, 190, 150), .6); p.fill(g, (38, 14, 40)); hot > 0 and (FX.plus(p, p.tube(L[:6], np.linspace(2.6, .3, 6)), (255, 110, 30), hot, 3), p.fill(p.tube(L[:6], np.linspace(1.7, .1, 6)), (255, 200, 90), hot))
        p.fill(p.path([(252 + 118 * k_ * np.cos(z) * (1 + .1 * np.sin(5 * z)), gy + 18 * k_ * np.sin(z)) for z in np.linspace(0, 6.28, 24)[:-1]], 1), (30, 10, 34)); p.glow(252, gy, 150, (255, 120, 40), .5 * hot)
    pebbles(c, V, q, beats, 0, 14); ey = 0 if q < RI + .10 else (1.5 if q < RI + .2 else 1.); X, Y = front(c, 252, gy + 262 * s * (1 - e), .86 * s, ey, 0, ((-90, 60), (90, 60)), T=T, below=gy)
    with big(c) as p:
        ey and p.glow(X, Y, 70, (255, 90, 50), .7)
        for a, b, k, f in np.random.default_rng(7).uniform(0, 1, (40, 4)):   # the ground breaks and falls off him
            t = q - .1 - 1.2 * f
            if 0 < t < 1.1: x, y, r = 252 + 230 * (a - .5) * (1 + .6 * t), gy - (60 + 150 * b) * t + 210 * t * t, 3 + 8 * k; y < gy + 6 and p.part(p.path([v2(x, y) + A(w + 500 * t * (f - .5)) * r * m for w, m in zip(range(0, 360, 60), (1, .8, 1.1, .85, 1, .9))]), ((40, 18, 44), (92, 50, 82), (156, 96, 108), (240, 180, 146)), r * .5, r * .16)
        for i, (a, b, r) in enumerate(((.05, 1.0, 130), (.5, 1.1, 170), (1.0, 1.0, 200), (1.45, 1.3, 250))): FX.puffs(p, 252, gy + 2, r, (q - a) / b, 34, 20 + i, 0, .16, size=.065, flat=.12)
        FX.ring(p, 252, gy, 330, (q - RI) / .5, .22); 0 <= q - RI < .3 and FX.radial(p, 252, 130, T, 60, 110, (255, 246, 226), .8 * (1 - (q - RI) / .3))
        for a, b, k, f in np.random.default_rng(31).uniform(0, 1, (11, 4)):   # and some of it flies right past us
            t = q - RI - .08 * f; x, y, r = 40 + 400 * a + (a - .5) * 700 * t, 286 - (330 + 260 * b) * t + 520 * t * t, (8 + 10 * k) * (1 + 1.2 * t)
            if 0 < t < .62 and y < 330: p.part(p.path([v2(x, y) + A(w + 400 * t) * r * m for w, m in zip(range(0, 360, 51), (1, .8, 1.1, .8, 1, .85, 1.1))]), ((20, 6, 26), (44, 20, 50), (82, 44, 76), (190, 120, 120)), r * .5, r * .12)
    big_hit('cubes', q - RI, 252, gy); air(c, V, T, 0); q > RI + .25 and POST.update(name=q - RI - .25); RI <= q < RI + 1 / 24 and POST.update(ink=1); POST['split'] = 9 * np.exp(-max(0, q - RI) * 9) * (q > RI)
def nameplate(c, k):   # his name
    a = ease(k / .16); b = ease((k - .15) / .4); w = 640 * a; p = AN.Pen(c, -1, 2.); q = p.path([(960 - w, 930), (960 - w + 60, 886), (960 + w - 60, 886), (960 + w, 930), (960 + w - 60, 1016), (960 - w + 60, 1016)]); p.fill(q, (18, 6, 26), .86); p.stroke(q, 5, M['gold'][0]); p.stroke(q, 2.6, M['gold'][2])
    if a > .9: text(c, 'THE GATEKEEPER', 'CinzelDecorative-Black.ttf', 66, 960, 960, lw=8, grad_=((255, 248, 214), (236, 168, 70)), a=b, track=6); r = skia.Rect.MakeLTRB; c.drawRoundRect(r(400, 978, 1520, 996), 9, 9, skia.Paint(AntiAlias=True, Color=C4((70, 14, 28)))); c.drawRoundRect(r(400, 978, 400 + 1120 * b, 996), 9, 9, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, 978), (0, 996)], [C4((255, 130, 80)), C4((200, 30, 40))])))
    for e in (-1, 1): x = 960 + e * w; p.part(p.path([(x + e * 26, 951), (x, 925), (x - e * 26, 951), (x, 977)]), 'gold', 6, 2); p.dot(x, 951, 8, M['red'][2]); k > .3 and e > 0 and BR.stamp(c, 1690, 830, 46, k - .3)
def povfist(c, u, q, T):   # the same fist, from behind the shield
    HT, PU = O.HIT, O.PULL; hit = q - HT; k = np.exp(-max(0, hit) * 7) * (hit >= 0); jy = 12 * k; g_ = ease(q / .7); shake(11 * k + 2.4 * g_ * (hit < 0)); push = 10 * ease(max(0, hit) / .3); V = View(60, 16 + jy / 3, 2. - .012 * push); day(c, V, T); s = .98 + .10 * ease(q / HT); front(c, 262, 240 + jy, s, 1., 10 * ease(q / HT), ((-88, 60), (60, 60)), (1, 0), T=T)
    e = ease(q / PU); w0 = PU + .20; z = np.clip((q - w0) / (HT - w0), 0, 1) ** 2.6; o = v2(372 + 26 * e + 1.5 * g_ * np.sin(T * 60) * (z == 0), 96 - 44 * e); P_ = o * (1 - z) + v2(250., 128.) * z + (0, jy); fs = .92 + 4.5 * z; sh0 = v2(262 + 70 * s, 240 - 168 * s + jy); mid = (sh0 + P_) / 2 + v2(26, 18) * (1 - z)
    c.saveLayer(None, None); n = AN.Rock(HL(c), 0, 0, 4.); ST, stone, *_ = AN._tools(n); f = lambda a: (a[0], -a[1]); n.cel(n.limb([f(sh0), f(mid), f(P_)], (14 * s, 15 + 6 * z, 18 + 40 * z)), 'h_stone', 3, 26); stone(f(sh0), 25 * s, 24 * s, 0, 4, 17, .8); stone(f(mid), 17 + 8 * z, 16 + 8 * z, 0, 4, 13, .3); AN.wash(c, AN.DAY, (0, 100), (0, 900)); c.restore(); fist_stone(c, *P_, fs)
    with big(c) as p:
        if hit < 0: gather(p, *P_, T, g_ * (1 - .6 * z), 170, ((255, 214, 130), (255, 140, 50), (220, 170, 140)), 4)
        if .1 < z < 1: FX.radial(p, *P_, T, 50, 70 + 90 * z, (255, 250, 230), .4 + .6 * z)
        k > .02 and p.glow(238, 140, 220, (255, 200, 120), .8 * k)
    r = ease((q - HT + .22) / .16); w = .9 * np.sin(T * 40) * (hit > 0) * (1 - push / 14)
    if r > .01: inside_shield(c, 236 + w, 150 + 250 * (1 - r) + 14 * k + 3 * np.sin(T * 2), 1.16 + .10 * k, T)
    if hit >= 0:   # what gets past the rim: grit and dust, straight at us
        with big(c) as p:
            FX.star(p, 238, 40, 70, hit / .16, FX.STAR, 3)
            for a, b, k_ in np.random.default_rng(2).uniform(0, 1, (36, 3)): d = 140 + 330 * hit * (1 + b); x, y = 238 + d * np.cos(a * 6.283) * 1.1, 146 + d * np.sin(a * 6.283) + 160 * hit * hit; r_ = 1.5 + 5 * k_ + 9 * hit * k_; p.part(p.path([v2(x, y) + A(w_ + 600 * hit * b) * r_ * m for w_, m in zip(range(0, 360, 60), (1, .75, 1.1, .8, 1, .8))]), ((40, 18, 44), (92, 60, 84), (160, 120, 112), (250, 214, 170)), r_ * .5, r_ * .16)
            FX.puffs(p, 238, 282, 250, hit / .45, 26, 6, 0, .2, size=.07, flat=.14)
    big_hit('echo', hit - .06, 238, 146); 0 <= hit < 1.5 / 24 and POST.update(ink=1 + (hit >= 1 / 24)); POST['split'] = 9 * k; air(c, V, T, 0)
def arrowcam(c, u, q, T):   # behind the arrow: it goes wrong, meets a shield, and is right
    GL, EN = O.GL, O.END; a = np.clip(q / GL, 0, 1); b = np.clip((q - GL) / (EN - GL), 0, 1); k = np.exp(-max(0, q - GL) * 9) * (q >= GL); shake(5 * k); w = 1.4 * np.sin(T * 47); gs = .40 + .22 * a + 3.4 * b ** 2.2; hx_, hy = 250 * (1 - b) + 240 * b, (118 - 14 * a) * (1 - b) + 132 * b + 12 * k; gy = hy + 134 * gs; V = View(20 + 10 * a, (gy - GY) / (1 + gs) * (1 - b) + 46 * b, 1 + gs * .8); day(c, V, T); front(c, hx_, gy, gs, 1. + .25 * b, 0, ((-92, 70), (92, 70)), heart=1, T=T)
    with big(c) as p: p.glow(hx_, hy, 40 + 110 * b, (255, 110, 50), .6)
    ds = .62 + 1.75 * a ** 2 + 5 * b
    if b < .35: x, d, p_ = O.pose(O.DAIN, 4.92); X, Y = 232 - 18 * a - 420 * b, 206 + 74 * a + 300 * b; AN.figure(c, X * 4, Y * 4, ds * 4, 'dain', dict(p_, prop=1, mood='cold', wind=.4, look=(-.6, 0)), 1, T)
    ang = v2(44 - 60 * a, 118 - 6 * a) if q < GL else v2(6 + 26 * np.exp(-(q - GL) * 6) * np.cos((q - GL) * 60), 104.); tip = v2(hx_ * .55 + 118 - 14 * a, hy + 30 - 16 * b + w); tail = tip + ang * 1.25; v = tip - tail; n = v2(-v[1], v[0]) / np.hypot(*v); P_ = lambda f, o: tail + v * f + n * o
    with big(c) as p:
        FX.radial(p, hx_, hy, T, 60, 110, (255, 250, 230), .5 + .5 * b); sh_ = p.path([P_(0, -5), P_(.92, -1.8), P_(.92, 1.8), P_(0, 5)]); FX.plus(p, sh_, (150, 255, 170), .8, 7); p.part(sh_, 'wrap', 2.4, 1., 1.4); [p.stroke([P_(f, -5 * (1 - .6 * f)), P_(f + .02, 5 * (1 - .6 * f))], 1.2, M['red'][1]) for f in (.08, .12, .16)]; p.part(p.path([P_(1.07, 0), P_(.86, -8), P_(.90, 0), P_(.86, 8)]), 'steel', 3, 1.2, 1.4); p.fill(p.path([P_(1.07, 0), P_(.86, -8), P_(.90, 0)]), (255, 255, 255), .9)
        for o in (-1, 1): f_ = p.path([P_(.05, 5 * o), P_(-.02, 31 * o), P_(.24, 27 * o), P_(.42, 4 * o)]); p.part(f_, 'red', 5, 1.6, 1.4); [p.stroke([P_(.07 + .08 * i, 5 * o), P_(.0 + .09 * i, (28 - 1.5 * i) * o)], .7, M['red'][0], .7) for i in range(4)]
        p.glow(*tip, 44, (200, 255, 190), .7); s_ = q - GL; FX.star(p, *tip, 54, s_ / .14, FX.WIND, 4) if s_ >= 0 else None; FX.sparks(p, *tip, 130, s_ / .3, 34, 5, cols=FX.WIND); q >= EN and p.glow(hx_, hy, 300, (255, 236, 190), 1.)
    GL <= q < GL + 1 / 24 and POST.update(ink=1); POST['white'] = .7 * float(np.clip((q - EN) / .06, 0, 1))
# ---- a thousand years later
BRM = lambda n, k=.75, at=34.7: held(broom, at, k, seals=n); SEVEN = held(legend, 12, .68, lit=1)
def later(p, prop, T, **k): return {**p, 'prop': 1, 'hold': prop, 'cuff': 1, **k}
def dain(c, V, x, d, p, T, tone=NIGHT_): man(c, V, 'kaen', x, d, p, T, 0, tone, .5, .15, NIGHTC)
def rock(c, V, T, li=.86, clip=None, sink=0, **k): golem(c, V, T, k, GX, NIGHT_, li, .5, .1, NIGHTC, clip, sink)
def moonrim(c, V, T, cam=1.): 
    with big(c) as p: beam(p, [(40, 20), (70, 14), (430, 300), (220, 300)], (120, 160, 255), .10, 12)
def snow(c, V, T, wind=8., lift_=0.):
    with big(c) as p: flakes(p, T + 40, V.cx * V.s, wind, lift_)
def sweep(c, u, q, T):
    shake(2.4 * np.sin(np.pi * np.clip((q - .5) / 1.2, 0, 1)) + pulse(q, 1.45, 3.)); V = View(66 - 4 * u, 0, .93 + .05 * u); yard(c, V, T); a = ease((q - .55) / .9); up_ = ease((q - 1.5) / .7);
    if a > .01: rock(c, V, T, .86, sink=250 * (1 - a) ** 1.3 if a < 1 else 0, near=(-86 + 20 * up_, 80 + 146 * up_), far=(66, 66), lean=2 - 9 * up_, eye=1. * (q > 1.0))   # he lay under the snow the whole time
    with big(c) as p: q > 1. and p.glow(*V.at((GX - 22, 208 - 250 * (1 - a) ** 1.3)), 46, (255, 80, 44), .7); [FX.puffs(p, *V.at((172, 2)), (110 + 14 * i) * V.s, (q - .5 - .3 * i) / .7, 26, 7 + i, 0, .2, COLD, size=.08, flat=.16) for i in range(4)]; q > .8 and FX.chunks(p, V, 172, 20, q - .8, 14, 5, 1.2, 6, ((20, 28, 60), (70, 90, 140), (190, 214, 250)))
    p_ = RE.sweeping(q, T, 1.45); p_ = later(dict(P(), **p_), BRM(7), T, mood='sad' if q < .9 else 'calm' if q < 1.5 else 'grim', look=(.4, -.6) if q < 1.45 else (-1, .3), blink=blink(T, 1) or 1.9 < q < 2.05); dain(c, V, 14, -1, p_, T)
    with big(c) as p:   # what the broom pushes away
        w = np.sin(min(q, 1.6) * 5.6); [FX.puffs(p, *V.at((-42 - 8 * i, 1)), 20 * V.s, (q - t_) / .5, 7, i, -.5, .3, COLD, size=.2, flat=.3) for i, t_ in enumerate((.2, 1.3))]
    snow(c, V, T); moonrim(c, V, T)
    if .15 < q < 1.6: text(c, '1,000 YEARS LATER', 'CinzelDecorative-Black.ttf', 84, 960, 170, (244, 248, 255), (8, 12, 40), 14, a=ease((q - .15) / .25) * (1 - ease((q - 1.35) / .25)), track=5)
def grip_(p): sl = p.part(p.tube([(48, -14), (17, 21), (4, 29)], (12, 8.4, 6)), 'blue', 3, .9); p.folds(sl, [[(30, 16), (18, 14), (12, 16)], [(38, 2), (26, 4), (20, 2)]], 'blue', 1.6); p.part(p.tube([(9, 25.4), (4.4, 28)], (6.2, 5.8)), 'wrap', 1.4, .5); p.part(p.tube([(4, 26), (3.4, 36)], (3.4, 3.2)), 'skin', 1.2, .4); [p.part(p.tube([(3.6, 26 + 3.3 * i), (-1, 26 + 3.3 * i), (-2.8, 26.6 + 3.3 * i)], (2., 2., 1.7)), 'skin', .9, .4) for i in range(4)]; p.part(p.tube([(5, 35.4), (1.4, 38.6), (-1.6, 39)], (2.1, 1.9, 1.6)), 'skin', .9, .4)   # his hand on the broom, seen close; in the broom's own measure
def seal(c, u, q, T):   # close: one paper seal burns
    V = View(20, 0, 2.2)
    with soft(c, 14): yard(c, V, T)
    c.drawColor(C4((6, 8, 30), .45)); b = np.clip((q - .25) / .55, 0, 1); shake(1.6 * (q > .8)); X0_, Y0_, k = 232, 290, 2.9; r = np.radians(-7); at_ = lambda v: (X0_ + k * (np.cos(r) * v[0] - np.sin(r) * v[1]), Y0_ - k * (np.sin(r) * v[0] + np.cos(r) * v[1]))
    c.saveLayer(None, None); upright(c, X0_, Y0_, k, broom, np.degrees(r), t=T, seals=7 if b < .8 else 6); c.save(); c.translate(X0_ * 4, Y0_ * 4); c.scale(4 * k, -4 * k); c.rotate(float(np.degrees(r))); p = AN.Pen(c, -1, .45); grip_(p); c.restore(); g = .3 * np.sin(np.pi * b); AN.wash(c, (((255, 200, 110), .20 + g), ((30, 40, 110), .16), ((8, 14, 50), .40)), (0, 0), (0, 1080)); c.restore()
    X, Y = at_((-4.6, SEALP(6) - 5))
    with big(c) as p:
        if .02 < b < 1:
            f = 9 + 30 * np.sin(np.pi * b); p.glow(X, Y, 120, (255, 160, 60), .9)
            for m, col in ((1., FX.FIRE[0]), (.82, FX.FIRE[1]), (.56, FX.FIRE[2]), (.30, FX.FIRE[3])): w = lambda i: 1 + .28 * np.sin(T * 26 + i * 2.2); p.fill(p.path([(X - f * .5 * m, Y + f * .2), (X - f * .62 * m, Y - f * .3 * w(1)), (X - f * .30 * m, Y - f * .9 * m * w(2)), (X - f * .1 * m, Y - f * .7 * m), (X + f * .12 * m, Y - f * 1.75 * m * w(3)), (X + f * .3 * m, Y - f * .7 * m), (X + f * .62 * m, Y - f * .5 * m * w(4)), (X + f * .5 * m, Y + f * .2), (X, Y + f * .5 * m)], 1), col)
        ash(p, [(X + 60 * (a - .5) + 20 * np.sin(T * 5 + 9 * a), Y - (q - .3 - .5 * d) * 150 * (.5 + e), 1 - (q - .3 - .5 * d) * 1.3) for a, d, e in np.random.default_rng(5).uniform(0, 1, (50, 3)) if q > .3 + .5 * d])
        if q > .75: k_ = ease((q - .75) / .4); t_ = at_((0, 98)); p.glow(*t_, 80 + 150 * k_, (255, 220, 130), .95 * k_); gather(p, *t_, T, k_, 130)
    snow(c, V, T)
def ash(p, P_): [p.dot(x, y, .5 + 1.2 * a, (255, 240, 180) if a > .6 else (255, 160, 60) if a > .25 else (190, 70, 40), min(1, max(0, 2 * a))) for x, y, a in P_ if a > 0]
def turn(c, u, q, T):   # the straw goes up in light from the hand to the tip; what is left is a sword
    k = ease((q - .18) / .62); f = np.exp(-max(0, q - .80) * 5) * (q > .80); shake(6 * f); s = 1.62 + .04 * u; oy = 206
    with big(c) as p: rad(c, 240, 110, 330, ('3c62b4', '1c3478', '0c1640', '05060f'), [0, .3, .65, 1.]); [beam(p, [(240, 112), v2(240, 112) + A(a + 8 * T) * 460, v2(240, 112) + A(a + 8 * T + 9) * 460], (130, 170, 255), (.07 + .13 * k) * (1 + f), 4) for a in range(0, 360, 26)]; FX.mcircle(p, 'stars', 240, 112, 104, T, .15 + .85 * k, 1., .7 + .5 * k + .5 * f, int(q > .95)); p.glow(240, 110, 150, (150, 190, 255), .4 * k + .5 * f)
    yl = oy + 22 - 214 * k
    for f_, box, kw in ((legend, (-400, yl * 4, 2400, 1200), dict(lit=int(q > .95))), (broom, (-400, -400, 2400, yl * 4), dict(seals=6))): c.save(); c.clipRect(skia.Rect.MakeLTRB(*map(float, box))); upright(c, 240, oy, s, f_, t=T, **kw); c.restore()
    c.save(); c.translate(960, oy * 4); c.scale(4 * s, -4 * s); p = AN.Pen(c, -1, .6); sl = p.part(p.tube([(56, -36), (20, 0), (5, 9)], (16, 10.5, 7.6)), 'blue', 4, 1.1); p.folds(sl, [[(36, -6), (22, -9), (14, -6)], [(46, -22), (32, -20), (26, -24)]], 'blue', 2.); p.part(p.tube([(10, 5.4), (5.4, 8)], (7.4, 7)), 'wrap', 1.8, .6); [p.stroke([(6 + 2.4 * i, 14.5 - i), (4.6 + 2.4 * i, .5 - i * 1.4)], .4, M['wrap'][0]) for i in range(3)]; p.part(p.tube([(4.6, 6), (4, 17)], (3.8, 3.4)), 'skin', 1.4, .5); [p.part(p.tube([(4.2, 6 + 3.5 * i), (-1, 6 + 3.5 * i), (-3.2, 6.4 + 3.5 * i)], (2.1, 2.1, 1.8)), 'skin', 1., .5) for i in range(4)]; p.part(p.tube([(5.4, 17), (1.4, 20.4), (-1.6, 20.6)], (2.2, 2.1, 1.7)), 'skin', 1., .5); c.restore()
    with big(c) as p:
        if 0 < k < 1: p.glow(240, yl, 110, (255, 220, 140), .9); q_ = p.path([(240 - 60, yl), (240, yl - 2.2), (240 + 60, yl), (240, yl + 2.2)]); FX.plus(p, q_, (255, 210, 110), 1, 3); p.fill(q_, (255, 255, 236)); FX.sparks(p, 240, yl, 60, (T * 3) % 1, 16, int(T * 3), cols=FX.STAR)
        for a, b, d, e in np.random.default_rng(6).uniform(0, 1, (60, 4)):   # straw flying off, each piece alight
            t = q - .18 - .62 * (.55 + .45 * b)
            if 0 < t < .8: sg = 1 if a > .5 else -1; x, y = 240 + sg * (6 + (60 + 190 * d) * t), oy - (84 + 24 * b) * s - 60 * e * t + 150 * t * t; w = 6 * a + 9 * t * sg; v = v2(np.cos(w), np.sin(w)) * (4 + 5 * e); q_ = p.tube([v2(x, y) - v, v2(x, y) + v], (1.3, .2)); FX.plus(p, q_, (255, 150, 50), .7, 2); p.fill(q_, (255, 240, 180) if t < .3 else (255, 160, 60) if t < .55 else (170, 70, 50))
        if q > .80: z = (q - .80) / .35; z < 1 and p.glow(240, oy - (30 + 84 * ease(z)) * s, 40, (255, 255, 235), 1.); FX.star(p, 240, oy - 112 * s, 34, (q - 1.12) / .35, FX.LIGHT, 2, 4) if q > 1.12 else None; FX.ring(p, 240, 112, 240, (q - .80) / .5, 1., FX.LIGHT, .08)
    if q > 1.05: a = ease((q - 1.05) / .12); text(c, 'SEVENFOLD', 'CinzelDecorative-Black.ttf', 128, 960, 1000, lw=16, line=(30, 14, 50), grad_=((255, 252, 220), (246, 170, 60)), a=a, track=8); text(c, 'one seal burned, one star lit', 'AlegreyaSans-ExtraBold.ttf', 48, 960, 1052, (222, 232, 250), (10, 14, 44), 10, a=ease((q - 1.2) / .2))
    POST['white'] = .75 * f * (q < 1)
PIM = lambda c, V, T: 0   # section 4 puts the girl he protects behind him
def slash(c, u, q, T):
    CUT, HOLD = RE.CUT, RE.HOLD; t = min(q, CUT) if q < CUT + HOLD else q - HOLD; af = max(t - CUT, 0.) if q >= CUT + HOLD else t - CUT; hit = np.exp(-max(0, af) * 6) * (q >= CUT); s = .90 + .10 * ease(q / CUT) - .10 * ease(max(0, af) / .5); shake(9 * hit); V = View(58, 0, s); yard(c, V, T); f = np.clip(t / (CUT + .02), 0, 1) ** 2.6; fist = v2(-66., 226.) * (1 - f) + v2(-146., 128.) * f
    if q < CUT + HOLD: rock(c, V, T, near=tuple(fist), far=(66, 70), lean=-7 + 12 * f, eye=1., heart=0)
    else: k = ease(af / .45); rock(c, V, T, near=(-100 + 50 * k, 128 - 54 * k), far=(66, 70), lean=9 - 21 * k + 3 * np.sin(af * 9) * np.exp(-af * 3), eye=1.5 - .5 * k, broken=1, heart=1)
    PIM(c, V, T); x, d, p_ = F2.pose(RE.KEYS, t); dain(c, V, x, 1, later(p_, SEVEN, T, mood='focus' if q < .3 else 'rage' if af < .35 else 'grim', look=(.5, .8 if af < .4 else 0), blink=.95 < af < 1.05, wind=.5 + 1.1 * hit), T)
    a0, h0 = v2(*V.at((GX - 146, 128))), v2(*V.at((152, 150))); v = AN.unit(h0 - a0); n = v2(-v[1], v[0])
    with big(c) as p:
        if CUT - .10 < q < CUT + HOLD: tip = lambda t_, r: (lambda x, d, p: V.at((x + (F2.grip(p) + A(p['ang']) * r)[0], (F2.grip(p) + A(p['ang']) * r)[1])))(*F2.pose(RE.KEYS, max(.36, t_))); Q_ = np.linspace(t - .09, t, 12); FX.smear(p, [tip(z, 74) for z in Q_], [tip(z, 24) for z in Q_], FX.LIGHT)
        if q >= CUT and af < .4:   # the cut itself: one long line of light, right through him
            L = 330 * ease((q - CUT + 1 / 24) / .10); w = 5.5 * np.exp(-max(0, af) * 9) + .2; q_ = p.path([a0 - v * 80, a0 + v * L * .35 + n * w, a0 + v * L, a0 + v * L * .35 - n * w]); FX.plus(p, q_, (255, 190, 90), .9, 5); p.fill(q_, (255, 226, 140)); p.fill(p.path([a0 - v * 60, a0 + v * L * .35 + n * w * .5, a0 + v * L * .9, a0 + v * L * .35 - n * w * .5]), (255, 255, 244))
        if af > 0: FX.chunks(p, V, GX - 146, 128, af, 30, 5, 1.1, 9); FX.puffs(p, *V.at((74, 2)), 120 * s, (af - .05) / .8, 28, 7, 0, .2, COLD, size=.075, flat=.14)
        q >= CUT and (FX.star(p, *a0, 34 * s, (q - CUT) / .22, FX.LIGHT, 3), FX.sparks(p, *a0, 130 * s, (q - CUT) / .4, 22, 4, cols=FX.LIGHT), FX.ring(p, *a0, 200 * s, (q - CUT) / .5, .9, FX.LIGHT, .08), FX.sparks(p, *h0, 130 * s, (q - CUT - .06) / .5, 40, 6, cols=FX.FIRE), FX.boom(p, *h0, 40 * s, (q - CUT - .08) / .5, 5)); CUT <= q < CUT + .16 and FX.radial(p, *a0, T, 70, 70, (230, 240, 255), .9)
        af > 0 and ash(p, [(V.at((30 + 260 * a, 0))[0] + 26 * np.sin(T * 2 + 9 * b), V.at((0, 40 + 190 * b))[1] - 34 * af * (1 + e), 1.1 - af * .8) for a, b, e in np.random.default_rng(8).uniform(0, 1, (80, 3)) if af > .3 * e])
    big_hit('cut', q - CUT - .08, *a0); snow(c, V, T, 8 + 90 * hit); CUT <= q < CUT + 2 / 24 and POST.update(ink=1 + (q >= CUT + 1 / 24)); POST['split'] = 9 * hit
def knock(c, u, q, T):   # a broom again, six seals left. And from below ...
    KN = RE.KN; j = max([np.exp(-(q - a) * 9) * b for a, b in zip(KN, (2, 2, 4)) if q >= a] + [0]); shake(1.7 * j); V = View(12, 0, 1.9 + .12 * u); s = V.s; yard(c, V, T); k = np.clip((q - .12) / .32, 0, 1); p_ = dict(P(), **RE.sweeping(max(0, q - .5), T, .95))
    if k < 1: p_.update(nh=(16, 49), fh=(4, 52), ang=-44)
    p_ = later(p_, SEVEN if k <= 0 else BRM(6), T, mood='calm' if q < .75 else 'talk' if tk(10, T) else 'grim' if q < KN[0] + .1 else 'worry' if q < KN[2] else 'shock', look=(.4, -.5) if q < KN[1] else (.2, -1), blink=.42 < q < .55 or 1.35 < q < 1.45); g = sum(.34 * ease((q - a) / .22) for a in KN); r = np.random.default_rng(3); X, Y = V.at((4, 0)); Y += 4
    with big(c) as p:
        RB.crater(p, V, 172, 9., 170, 5, 0, 0, 1., RB.COLD_)   # the hole of his blow is still there: he has walked back to the sword
        p.glow(X, Y, 130 * s, (255, 60, 120), .30 * g + .1 * j); p.dot(X, Y, 108 * s, (40, 8, 60), .55 * min(1, g * 1.4), 21 * s); FX.mcircle(p, 'below', X, Y, 112 * s, T, g, .20, 1.1 + .2 * j)   # not his circle: each knock opens a third of it
        for i, (a, b, d) in enumerate(r.uniform(0, 1, (34, 3))): x, y = V.at((30 + 42 * a, 0)); y += 2 + 18 * b - 6 * j * d; z = 2 + 5 * d; p.part(p.path([v2(x, y) + A(w + 60 * d) * z * (1, .7) * m for w, m in zip(range(0, 360, 60), (1, .8, 1.1, .85, 1, .9))]), ((14, 18, 40), (52, 66, 104), (104, 124, 166), (206, 224, 250)), z * .5, z * .18)
    dain(c, V, -4, 1, p_, T)
    with big(c) as p:
        if 0 < k < 1: x, y = V.at((34, 30)); p.glow(x, y, 120, (255, 220, 130), .95 * (1 - k)); ash(p, [(V.at((14 + 46 * a, 0))[0], V.at((0, 6 + 50 * b))[1] - 40 * k * d, 1 - k) for a, b, d in r.uniform(0, 1, (60, 3))])
        if g > .02: beam(p, [(X - 100 * s, Y), (X + 100 * s, Y), (X + 108 * s, Y - 90), (X - 108 * s, Y - 90)], (255, 70, 140), .10 * g, 14)
        [FX.ring(p, X, Y, 150 * s, (q - a) / .5, .20, ((80, 10, 50), (220, 50, 110), (255, 130, 170), (255, 226, 236)), .10) for a in KN]
    snow(c, V, T, 8., .8 * min(1, j / 3)); moonrim(c, V, T)
# ---- the last blow
def yard2(c, t, cx, s, T, **k): V = View(cx, 0, s); yard(c, V, T); rock(c, V, T, **{**FI.foe(t), **k}); return V
def me(c, V, t, T, li=0.): x, d, p = F2.pose(FI.FIN, t); p.pop('prop', 0); dain(c, V, x, 1, dict(p, prop=None, cuff=1, mood='grim' if t < .45 else 'strain' if t < 1.42 else 'rage' if t < 2.7 else 'relief' if t < 3.3 else 'sad', wind=F2.wind(FI.FIN, t) + .3 * (t < 1.4), look=(.5, .7 if t < 2.7 else 0), blink=3.7 < t < 3.85), T)
def stance(c, u, q, T):   # the foot comes down, the hips turn away from him, everything goes back into the hand
    k = ease((q - .45) / .6); shake(pulse(q, .34, 6., 6.) + 1.8 * k); V = yard2(c, q, 34 - 8 * u, 1.30 + .22 * ease(u), T); s = V.s; X, Y = V.at((6, 0)); Y += 4
    with big(c) as p: p.glow(X, Y, 100 * s, (110, 160, 255), .45 * k); FX.mcircle(p, 'stars', X, Y, 74 * s, T, ease((q - .34) / .7), .22, .9 + .5 * k); FX.cracks(p, V, 14, (q - .34) / .15, 84, 3, 0, 0, .25, RB.COLD_) if q > .34 else None
    PIM(c, V, T); planted(c, V, -66, T); me(c, V, q, T); fx_, fy = V.at(FI.fist_at(q))
    with big(c) as p: gather(p, fx_, fy, T, k, 130); FX.puffs(p, *V.at((34, 2)), 60 * s, (q - .34) / .6, 13, 9, 0, .25, COLD, size=.15, flat=.3); FX.ring(p, *V.at((34, 0)), 90 * s, (q - .34) / .4, .22, COLD)
    snow(c, V, T, 8., 1.6 * k)
def clench(c, u, q, T):   # finger by finger
    f = [ease((q - .12 - .13 * i) / .16) for i in range(4)] + [ease((q - .66) / .16)]; g = sum(f) / 5; sq = pulse(q, .82, 4.5, 5.); shake(1. * g + sq); rays(c, T, 240, 124, .15 + .7 * g)
    with big(c) as p: p.glow(240, 124, 190, (90, 140, 255), .3 + .4 * g); FX.mcircle(p, 'stars', 240, 122, 112, T * (1 + 2 * g), .35 + .65 * g, 1., .7 + .6 * g); gather(p, 240, 128, T, g, 190)
    hand(c, FI.grasp, 240 + (q > .82) * .8 * np.sin(T * 90), 176, (1.62 - .10 * pulse(q, .82, 1., 8.)) * (1 + .10 * u), f, tone=(((190, 220, 255), .10 + .25 * g), ((60, 80, 180), .10), ((10, 14, 50), .45)))
    with big(c) as p: q > .80 and (p.glow(240, 128, 150, (255, 226, 150), .7 * np.exp(-(q - .82) * 3)), FX.ring(p, 240, 124, 260, (q - .82) / .4, 1., FX.LIGHT, .08), FX.sparks(p, 240, 124, 230, (q - .82) / .4, 18, 3, 90, 180, FX.LIGHT)); bokeh(p, T, 0, (170, 206, 255), 30, .8)
def gaze(c, u, q, T):   # one look. He says it quietly
    shake(.7 + .8 * u); rays(c, T, 240, 130, .5 + .5 * u)
    with big(c) as p: p.glow(240, 140, 200, (80, 130, 255), .5)
    NA.put(c); face(c, 'dain', 0, 6, 1. + .16 * ease(u) + .05 * u, DIM(.34 - .2 * u, .10, (8, 14, 56)), (150, 196, 255), mend=1., lid=.36, mouth=O.mouth(14, T) or 4, brow=-1., power=.45 + .55 * u); snow(c, View(0, 0, 1), T, 30, 1.4)
def drive(c, u, q, T):   # down, and up: the ground breaks under the back foot, and the fist stays behind until the last moment
    t = 1.18 + q; up_ = ease((t - 1.42) / .45); shake(1.6 + pulse(t, 1.48, 8., 7.)); V = yard2(c, t, 28 + 66 * up_, 1.36 - .20 * up_, T); s = V.s
    with big(c) as p:
        if t > 1.46: z = t - 1.46; X, Y = V.at((6, 0)); p.glow(X, Y, 120, (255, 226, 150), .8 * np.exp(-z * 6)); FX.mcircle(p, 'stars', X, Y + 4, 74 * s * (1 + 1.6 * z), T, 1, .22, max(0, 1.3 - 2.4 * z)); FX.cracks(p, V, 0, z / .1, 90, 4, 0, .3, .25, RB.COLD_); FX.ring(p, *V.at((0, 0)), 170 * s, z / .45, .22, COLD)
    planted(c, V, -66, T)
    if t > 1.5:
        for b, al in ((.10, .16), (.066, .28), (.033, .42)): x, d, p_ = F2.pose(FI.FIN, max(1.46, t - b)); X, Y = V.at((x, 0)); AN.figure(c, X * 4, Y * 4, s * 4, 'dain', dict(p_, prop=None, at=(x, 0)), 1, T, alpha=al, tint=(110, 160, 255))
        with big(c) as p: trail(p, [V.at(FI.fist_at(max(1.46, t - .022 * i))) for i in range(16)], 8 * s)
    me(c, V, t, T); X, Y = V.at(FI.fist_at(t))
    with big(c) as p: gather(p, X, Y, T, .5, 50); FX.star(p, X, Y, 11 * s, .1 + .1 * (int(T * 24) % 2), FX.LIGHT, 1 + int(T * 24) % 3); FX.puffs(p, *V.at((0, 2)), 110 * s, (t - 1.46) / .6, 28, 9, 0, .25, COLD, size=.08, flat=.16); FX.chunks(p, V, 0, 4, t - 1.46, 16, 3, 1., 5, ((20, 28, 60), (70, 90, 140), (190, 214, 250))) if t > 1.46 else None; t > 1.52 and FX.streaks(p, T, 52, 26, (220, 234, 255), .7)
    snow(c, V, T, 8 + 60 * up_, 1.6)
def lens_(c, u, q, T):   # straight at us
    z = np.clip(q / .30, 0, 1) ** 2.4; shake(1.5 + 5 * z); rays(c, T, 250, 118, 1.2); face(c, 'dain', 34 + 26 * z, 2 + 6 * z, 1.02 + .1 * z, DIM(.30, .30, (8, 14, 56)), (150, 196, 255), mend=1., lid=.6, look=-4, mouth=6, brow=-1., power=1.); P_ = v2(250., 300.) * (1 - z) + v2(226., 138.) * z; k = 1.15 + 4.4 * z
    c.save(); c.scale(4, 4); p = AN.Pen(c, -1, .9); a, b = v2(350 + 26 * z, 310.), P_ + (8, 8 * k); sl = p.part(p.tube([a, b], (36, 20 * k)), 'blue', 9, 2.4, 1.2); p.part(p.tube([b + (2, 4), b], (20.5 * k, 21.5 * k)), 'wrap', 5, 1.6, 1.2); c.restore()
    with big(c) as p: p.glow(*P_, 90 + 160 * z, (150, 196, 255), .8)
    hand(c, FI.knuckles, *P_, k, tone=(((220, 236, 255), .28), ((255, 200, 160), .04), ((40, 30, 110), .34)))
    with big(c) as p: FX.radial(p, *P_, T, 70, 60 + 130 * z, (226, 238, 255), .5 + .5 * z)
    POST['split'] = 8 * z
def core(c, u, q, T):   # contact, as near as we can get
    t = FI.HIT_ - .05 + min(q, .05) + max(0, q - .22) * .35; h = q - .05; k = max(0, h); shake(9 * np.exp(-k * 4) * (h > 0) + 2); C0 = FI.C0; s = 2.9; Yg = 132 + C0[1] * s; V = View(C0[0] - 6, (Yg - GY) / s, s); rays(c, T, 252, 130, 1.1 if h < 0 else 1.5); gp = FI.foe(t); c.saveLayer(None, None); X, Y = (4 * v for v in V.at((GX, 3))); AN.giant(c, X, Y, 4 * s, t=T, li=.95, **gp); AN.wash(c, (((190, 220, 255), .16), ((40, 60, 140), .12), ((8, 14, 50), .36)), (0, 0), (0, 1080)); c.restore()
    x, d, p_ = F2.pose(FI.FIN, t); man(c, V, 'kaen', x, 1, dict(p_, prop=None, cuff=1, mood='rage', wind=1.1, look=(.6, .3)), T, 0, (((210, 230, 255), .22), ((40, 60, 140), .06), ((8, 14, 50), .30)), 0); fx_, fy = FI.fist_at(t); X, Y = V.at((fx_ + 3, fy))
    with big(c) as p:
        if h < 0: gather(p, X, Y, T, 1., 160)
        else:
            g = ease((h - .06) / .34); p.glow(X, Y, 90 + 220 * g, (170, 206, 255), .6 + .4 * g); r = np.random.default_rng(12)
            for a in np.arange(0, 360, 24):   # light finds every crack
                L = [v2(X, Y)]; [L.append(L[-1] + A(a + r.uniform(-38, 38)) * (1, -1) * (12 + 30 * g) * r.uniform(.6, 1.2)) for _ in range(5)]; m = max(2, int(1 + 5 * g)); q_ = p.tube(L[:m], np.linspace(3.2, .3, m)); FX.plus(p, q_, (110, 170, 255), .9, 5); p.fill(q_, (255, 255, 250))
            FX.star(p, X, Y, 40 + 46 * g, .06 + .25 * h, FX.LIGHT, 3 + int(T * 24) % 2, 13); FX.sparks(p, X, Y, 260, h / .5, 40, 6, cols=FX.LIGHT); FX.ring(p, X, Y, 330, h / .4, 1., FX.LIGHT, .1); FX.radial(p, X, Y, T, 80, 100, (255, 255, 255), .9)
    big_hit('crack', h - .12, X, Y, .8)
    if 0 <= h < 3 / 24: POST['ink'] = 1 + int(h * 24) % 2
    POST['white'] = float(np.clip((h - .42) / .13, 0, 1)); POST['split'] = 12 * np.exp(-k * 5) * (h > 0)
CELL = [(gx_ * 19 + 9 * (gy_ % 2), gy_ * 17, np.random.default_rng(gx_ * 97 + gy_ + 500).uniform(0, 1, 9)) for gx_ in range(-1, 19) for gy_ in range(-1, 16)]   # the pieces he falls into, over his whole body (world units from x = 40)
def burst(c, u, q, T):   # it leaves through his back, and he is a thousand years older at once
    t = FI.HIT_ + .12 + max(0, q - .10); shake(pulse(q, .0, 12., 2.6, .01) + pulse(q, FI.FALL_, 5., 6.)); e = ease(q / 2.2); V = View(78 - 16 * e, 0, .84 + .16 * e); s = V.s; yard(c, V, T); w = np.exp(-q * 2.4); C0 = FI.C0; X, Y = V.at(C0); f = np.clip((q - .08) / 1.0, 0, 1) * 330; path = skia.Path(); fly = []; dx = 16 * ease(q / .5)
    for x, y, r in CELL:
        o = v2(40 + x, y); d = np.hypot(*(o - C0)) + 60 * r[8]; P_ = [o + (19 * .5, 17 * .5) + A(60 * i + 30) * 13.6 * (.82 + .3 * r[i]) for i in range(6)]
        if d < f: path.addPoly([skia.Point(*(4 * z for z in V.at(v + (dx, 0)))) for v in P_], True); d > f - 150 and 20 < o[0] - 40 < 270 and np.hypot((o[0] - GX) / 95, (o[1] - 118) / 125) < 1 and fly.append((o, r, (f - d) / 330 * 1.0))
    if f < 330: c.save(); c.translate(dx * s * 4, 0); path.offset(-dx * s * 4, 0); path.setFillType(skia.PathFillType.kWinding); rock(c, V, T, .86 + .3 * w, clip=path, **dict(FI.foe(FI.HIT_ + .3), eye=0 if q > .3 else 1.4, heart=1 if q < .3 else 2)); c.restore()
    with big(c) as p:
        for o, r, a in fly:   # stone, out through his back
            v = AN.unit(o - C0 + (30, 0)); z = o + v * (150 + 330 * r[0]) * a + (120 * a, 60 * a * r[1] - 420 * a * a); x, y = V.at((z[0], max(4, z[1]))); R = (4 + 8 * r[2]) * s * (1 - .5 * a); p.part(p.path([v2(x, y) + A(60 * i + 700 * a * (r[3] - .5)) * R * (.8 + .4 * r[i]) for i in range(6)]), ((18, 20, 44), (62, 74, 112), (128, 142, 176), (226, 238, 255)), R * .5, R * .18); r[4] > .55 and p.glow(x, y, R * 3, (150, 196, 255), .5 * (1 - a))
        for v, cols in ((330, FX.LIGHT), (230, FX.STAR)): 0 <= q < 1.2 and ring_side(p, X, Y, v * (1 - np.exp(-q * 3.2)), 1 - q / 1.2, cols)
        FX.puffs(p, *V.at((210, 2)), 260 * s, (q - .06) / 1.3, 44, 7, .2, .25, COLD, size=.065, flat=.2); FX.puffs(p, *V.at((190, 2)), 200 * s, (q - .4) / 1.2, 34, 8, 0, .2, COLD, size=.065, flat=.14); FX.cracks(p, V, 110, q / .15, 170, 5, 0, .5 * w, .25, RB.COLD_); w > .05 and p.glow(X, Y, 240, (190, 216, 255), .95 * w); FX.star(p, X, Y, 90, q / .26, FX.LIGHT, 5, 13); q < .25 and FX.radial(p, X, Y, T, 80, 80, (240, 246, 255), .9)
    PIM(c, V, T); planted(c, V, -66, T); me(c, V, t, T)
    with big(c) as p: FX.puffs(p, *V.at((86, 2)), 74 * s, (q - FI.FALL_) / .7, 16, 9, 0, .25, COLD, size=.15, flat=.3); FX.ring(p, *V.at((86, 0)), 100 * s, (q - FI.FALL_) / .4, .22, COLD); ash(p, [(V.at((40 + 270 * a, 0))[0] + 26 * np.sin(T * 2 + 9 * b), V.at((0, 30 + 200 * b))[1] - 30 * q * (1 + d), 1.2 - q * .45) for a, b, d in np.random.default_rng(8).uniform(0, 1, (90, 3)) if q > .3 * d])
    snow(c, V, T, 8 + 110 * w); POST['white'] = .9 * np.exp(-q * 12); POST['split'] = 10 * np.exp(-q * 5)
def ring_side(p, X, Y, R, a, cols): q = skia.Path(); o = lambda k: q.addOval(skia.Rect.MakeLTRB(X - R * .55 * k, Y - R * k, X + R * .55 * k, Y + R * k)); o(1); o(1 - .07 * a); q.setFillType(skia.PathFillType.kEvenOdd); FX.plus(p, q, cols[1], .6 * a, 4); p.fill(q, cols[3], a)
DRAW = dict(pinned=pinned, smile=smile, closing=closing, eyes=eyes, lid=lid, title=title, travel=travel, boss=boss, back=back_, fist=povfist, arrow=arrowcam, cheer=cheer, dead=deadpan, turns=turns, sweep=sweep, seal=seal, turn=turn, slash=slash, knock=knock, stance=stance, clench=clench, gaze=gaze, drive=drive, lens=lens_, core=core, burst=burst, t0=piece(O.TRUE[0]), t1=piece(O.TRUE[1]), t2=piece(O.TRUE[2]), t3=piece(O.TRUE[3], ('seris',)), t4=piece(O.TRUE[4])); DRAW.update({f's{i}': piece(r, ('aldric',) if i in (2, 4) else (), True) for i, r in enumerate(O.SONG)}); SHOT = [k[0] for k in O.CUTS]
C_ = lambda a, col=(16, 6, 40): C4(col, a)
def picture(t, T): i = min(len(SHOT) - 1, int(np.searchsorted(O._t, t + 1e-6, 'right') - 1)); return shot(DRAW[SHOT[i]], t - O._t[i], O.SHOTS[i][0], t, T, i)
def shot(f, q, n, t, T, i):   # one shot, the camera's shake, the light that bleeds, the dark corners
    AN.CLOTH.scene((f.__name__, i)); lens.reset(); POST.clear(); HE.CLOCK[0] = T; rec = skia.PictureRecorder(); d = rec.beginRecording(skia.Rect.MakeLTRB(-60, -60, 1980, 1140)); f(d, float(np.clip(q / n, 0, 1)), q, t); pic = rec.finishRecordingAsPicture()
    S = AN.surface(); c = S.getCanvas(); c.clear(C4((4, 5, 11))); a, f = CAM['a'], CAM['float_']; w = lambda *z: sum(k * np.sin(T * v + o) for k, v, o in z); r = f * .0011 * np.sin(T * .8) + a * .0021 * w((.7, 61, 1.), (.5, 39, 0)); dx = f * .9 * np.sin(T * .9 + .5) + a * w((.62, 71, 0), (.42, 47, 2.)); dy = f * .55 * np.sin(T * 1.25) + a * w((.70, 58, 1.), (.40, 83, .5)); z = 1.012 * (1 + a * .0115); c.save(); c.translate(960 + 4 * dx, 540 + 4 * dy); c.rotate(float(np.degrees(r))); c.scale(z, z); c.translate(-960, -540); c.drawPicture(pic); c.restore(); im = S.makeImageSnapshot()
    c.drawImage(im, 0, 0, skia.SamplingOptions(), skia.Paint(Alphaf=.20, BlendMode=skia.BlendMode.kScreen, ImageFilter=skia.ImageFilters.Blur(22, 22, skia.TileMode.kClamp), ColorFilter=skia.ColorFilters.Matrix([1.5, 0, 0, 0, -.45, 0, 1.5, 0, 0, -.45, 0, 0, 1.5, 0, -.45, 0, 0, 0, 1, 0]))); c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((960, 540), 1180, [C_(0), C_(0), C_(.42)], [0, .62, 1.])))
    if POST.get('white', 0) > .01: c.drawColor(C4((255, 255, 250), min(1, POST['white'])), skia.BlendMode.kPlus)
    if POST.get('dim', 1) < 1: c.drawColor(C4((0, 0, 0), 1 - POST['dim']))
    o = np.asarray(S.toarray())[..., 2::-1].copy()
    if POST.get('rewind'): r = np.random.default_rng(int(T * 24)); [o.__setitem__(slice(y, y + h), np.roll(o[y:y + h], d_, 1)) for y, h, d_ in zip(r.integers(0, 1020, 9), r.integers(8, 60, 9), r.integers(-120, 120, 9))]; g = o.mean(2, keepdims=True); o = np.minimum(o * .55 + g * (.52, .46, .40), 255).astype(np.uint8); o[::4] = (o[::4] * .7).astype(np.uint8); POST['split'] = 9
    if POST.get('split', 0) > 1: n = int(POST['split'] * 1.1); o[..., 0] = np.roll(o[..., 0], n, 1); o[..., 2] = np.roll(o[..., 2], -n, 1)
    o = BR.print_(o); return TM.ink_frame(o, POST['ink'] + 1) if POST.get('ink') else BR.hit(o, *POST['hit'], seed=i) if POST.get('hit') else o
def lines_of(T):   # who says what now, as in fight2.words
    for t, i in [(unfold(t), i) for t, i in SAY]:
        if t <= T < t + O.DUR_[i] + .2: P_ = O.LINE[i]['text'].split('|'); n = np.cumsum([len(p) for p in P_]) / sum(map(len, P_)); return P_[int(np.searchsorted(n, min(.999, (T - t) / O.DUR_[i])))].strip(), O.INKS[O.LINE[i]['who']]
def over(o, T):   # what stands still in front of the picture: the gold frame, his name, the words
    say = lines_of(T); fr, nm = POST.get('frame'), POST.get('name')
    if fr or nm is not None or say:
        S = AN.surface(); c = S.getCanvas(); c.drawImage(skia.Image.fromarray(np.dstack([o, np.full(o.shape[:2], 255, np.uint8)]), colorType=skia.kRGBA_8888_ColorType), 0, 0); fr and frame_(c, T); nm is not None and nameplate(c, nm); say and text(c, say[0], 'AlegreyaSans-ExtraBold.ttf', 62, 960, 985 if fr else 1030 if nm is None else 850, say[1], (8, 8, 22), 13); o = np.asarray(S.toarray())[..., 2::-1].copy()
    return o
def final(T):
    t = fold(T)
    if t is None: return TM.final('anime', T - INS)
    i, q, l = next(((i, t - t0, l) for t0, i, *_ in CALLS for l in (1.1 if i != 14 else st('drive') - t0,) if 0 <= t - t0 < l), (11, -1, 1)); s = O.LINE[i]['text']; a = NA.call(s, q, l, **(NA.LOW if i == 11 else {}))   # the name stands behind the people: day() and gaze() lay it down
    o = picture(t, T); o = over(NA.light(o, s, q, l, a) if q >= 0 else o, T); NA.NOW[0] = None
    k = np.clip((LEN - T) / .4, 0, 1); return o if k == 1 else (o * k).astype(np.uint8)
def part(k, fn, n=4):
    N = round(LEN * FPS); p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', str(FPS), '-i', 'pipe:0', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-threads', '1', '-preset', 'veryfast', '-crf', '16', '-tune', 'animation', '-g', '48', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', fn], stdin=subprocess.PIPE)
    AN.CLOTH.warm(final, N * k // n / FPS)
    for i in range(N * k // n, N * (k + 1) // n): p.stdin.write(final(i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
def check():   # every shot has its anime drawing, the two clocks fit, and nobody's leg is too short is already checked by opening.py and team.py
    bad = [n for n in SHOT if n not in DRAW]; e = [T for T in np.arange(0, LEN, .5) if fold(T) is not None and abs(unfold(fold(T)) - T) > 1e-6]; print('ok' if not bad + e else ('FAULTS', bad, e), round(LEN, 2), 's; battle at', round(INS, 2)); return bool(bad + e)
def mix(wav):   # the opening's own sound, opened at INS for the sound of the battle
    import tempfile; from scipy.io import wavfile as W; d = tempfile.mkdtemp(); [subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), f), 'mix', f'{d}/{f}.wav'], check=True) for f in ('opening.py', 'team.py')]
    a, b = [(lambda x: x / (np.iinfo(x.dtype).max if x.dtype.kind == 'i' else 1.))(W.read(f'{d}/{f}.wav')[1]) for f in ('opening.py', 'team.py')]; R = 48000; i, n, f = round(INS * R), round(GAP * R), int(.10 * R); r = np.linspace(0, 1, f)[:, None]; b = np.pad(b, ((0, max(0, n - len(b))), (0, 0)))[:n]; o = np.concatenate([a[:i], b, a[i:]]); o[i:i + f] = b[:f] * r ** .5 + a[i:i + f] * (1 - r) ** .5; o[i + n:i + n + f] *= r ** .5; o[i + n - f:i + n] *= (1 - r) ** .5
    W.write(f'{d}/j.wav', R, o.astype(np.float32)); subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', f'{d}/j.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=14,aresample=48000', '-c:a', 'pcm_s16le', wav], check=True)
if __name__ == '__main__':
    k, A_ = sys.argv[1], sys.argv[2:]
    if k == 'check': sys.exit(check())
    if k == 'still': Image.fromarray(final(float(A_[0]))).save(A_[1])
    if k == 'part': part(int(A_[0]), A_[1], int(A_[2]) if len(A_) > 2 else 4)
    if k == 'strip':   # pictures from t0 to t1 on one sheet
        n = int(A_[3]); T_ = np.linspace(float(A_[1]), float(A_[2]), n); cols = min(n, 4); o = Image.new('RGB', (640 * cols, 360 * -(-n // cols))); [o.paste(Image.fromarray(final(float(t))).resize((640, 360), Image.LANCZOS), (640 * (i % cols), 360 * (i // cols))) for i, t in enumerate(T_)]; o.save(A_[0])
    if k == 'mix': mix(A_[0])
