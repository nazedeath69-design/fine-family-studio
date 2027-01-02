# Section 3 of SCRIPT.md, "One move longer": deaths 51 to 600. Move one, the sweeper, the training song (cut on its beats), the first scratch, and what the Knight really does.
#   python3 part3.py check | still T out.png | sheet out.png [shot ...] | part k out.mp4 [n] | mix out.wav        the song's beats: song.json
from functools import lru_cache
import part1
from part1 import *
import part2 as PT2
from part2 import ring, sunk, hatch, dawn, SHADE, DAWN, THR as THR7, lid
import wave
LN3 = json.load(open(f'{D9}/lines3.json')); _d3 = f'{D9}/voice3/dur.json'; REC3 = os.path.exists(_d3); D3 = json.load(open(_d3)) if REC3 else [4.6, 1.4, 1.5, .9, 3.4]
SONG = json.load(open(f'{D9}/song.json')); i_, j_ = SONG['cut']; BE = SONG['beats'][:i_] + [x - SONG['beats'][j_] + SONG['beats'][i_] for x in SONG['beats'][j_:]]   # the song sings beats 76 to 108 twice: we take them once
B_ = (BE[-1] - BE[0]) / (len(BE) - 1); INK9['sweeper'] = (214, 220, 232)
@lru_cache(None)
def _wav3(i): w = wave.open(f'{D9}/voice3/{i:02d}.wav'); a = np.abs(np.frombuffer(w.readframes(w.getnframes()), np.int16)).astype(float); return a, w.getframerate(), a.max()
def says(i, T):
    t = T - AT3[i]
    if not 0 <= t < D3[i]: return False
    if not REC3: return t * 7 % 1 < .6
    a, sr, mx = _wav3(i); z = a[max(0, int((t - .03) * sr)):int((t + .05) * sr) + 1]; return len(z) > 0 and z.mean() / mx / .30 > .16
AN.MOOD.update(ache=(1.1, -1., .9, 'line', 'tear'), wow=(1.3, -.9, 1.5, 'small'), wise=(.56, -.35, .1, 'line'), wise_t=(.56, -.35, .2, 'small'), cheek=(.9, -.6, 1., 'grin'), cheek_t=(.9, -.6, 1., 'small'), sure=(.8, .25, .7, 'smirk'), steady=(.95, .3, .5, 'line'))
for n_ in ('weaver', 'dyer', 'miller', 'mason', 'lad', 'lass', 'girl', 'baker'): h_ = SR.WHO3[n_][1]; KIT[n_] = dict(over=lambda *a, h_=h_: h_(*a[:11], None)) if callable(h_) else {}
# ---- twelve small bells on a chain across his breastplate: one for every move somebody has lived through
LIT = [1]
def bellet(p, x, y, r, on, sw=0.):
    c = p.c; c.save(); c.translate(float(x), float(y)); c.rotate(float(sw)); on and p.glow(0, -r, r * 3.4, (255, 200, 90), .55); p.fill(p.path([(-.5 * r, 0), (.5 * r, 0), (1.0 * r, -1.5 * r), (1.35 * r, -1.9 * r), (-1.35 * r, -1.9 * r), (-1.0 * r, -1.5 * r)], 0), M['night'][0]); p.fill(p.path([(-.34 * r, -.2 * r), (.34 * r, -.2 * r), (.78 * r, -1.45 * r), (-.78 * r, -1.45 * r)], 0), M['gold'][2] if on else M['night'][3]); p.dot(0, -2.0 * r, .36 * r, M['gold'][1] if on else M['night'][2]); c.restore()
def chain9(p, nk, U, sd, hc, hu, hs, hip, w, t, k, *_):
    g = lambda a, b: hip + sd * a + U * b; P_ = [v2(*g(lerp(-7.6, 9.4, v), lerp(25, 9.4, v) - 3.2 * np.sin(np.pi * v))) for v in np.linspace(0, 1, 12)]; p.stroke(P_, 1., M['night'][0]); p.stroke(P_, .45, M['gold'][1]); [bellet(p, a[0], a[1], .92, i < LIT[0], 9 * np.sin(t * 3 + i)) for i, a in enumerate(P_)]
KIT['corvin'] = {**KIT['corvin'], 'over': both(KIT['corvin'].get('over'), chain9)}
def kn(c, V, T, x, d=1, z=0., tone=AN.DAY, sh=.52, **q): act(c, V, 'corvin', x, d, T, z, tone, sh, **{**dict(ang=-132, nh=(-6, 51), fh=(16, 50), wind=.25), **q})
def tb(c, V, T, x, d=-1, z=0., tone=AN.DAY, sh=.52, **q): act(c, V, 'tobin', x, d, T, z, tone, sh, **{**dict(ang=40, nh=(17, 52), fh=(10, 46), mood='steady'), **q})
K0 = dict(hip=(0, 44), lean=2, nh=(8, 60), fh=(15, 58), ang=-110, nf=(-11, 0), ff=(11, 0), head=4, twist=0.)
KUP = dict(RAISE[2][1], twist=-.5); KDN = dict(RAISE[3][1], twist=.6); KLOW = dict(RAISE[4][1], twist=.6)
def cut9(q, s, pre=.35): return seq([(0., K0 if pre > .3 else KUP), (max(.01, s - pre + .1), KUP), (s - .10, KUP), (s, KDN, 1), (s + .3, KLOW), (s + .75, KLOW), (s + 1.2, K0), (99., K0)], q)
def trail(c, V, x, d, f, q, s, n=9, dt=.011, a=.9, z=0., HT=1.38, l=66, cols=((20, 16, 50), (60, 70, 130), (150, 170, 230), (240, 246, 255))):   # the path of a blade; f(q) = the pose
    if not s - .13 < q < s + .09: return
    with big(c) as p:
        O, I = [], []
        for i in range(n): z_ = f(q - dt * i); a_ = np.radians(z_['ang']); [L.append(V.at((x + d * (z_['nh'][0] + r * np.cos(a_)) * HT, max(1., (z_['nh'][1] + r * np.sin(a_)) * HT)), z)) for L, r in ((O, l), (I, l * .5))]
        FX.smear(p, O, I, cols, a)
def clash(c, V, x, y, a, z=0., r=26, n=14, seed=1, ground=0):
    if a < 0: return
    with big(c) as p: X, Y = V.at((x, y), z); FX.star(p, X, Y, r * V.s, a / .2, FX.STAR, seed); FX.sparks(p, X, Y, 2.6 * r * V.s, a / .4, n, seed); ground and (FX.ring(p, *V.at((x, 1), z), 4.6 * r * V.s, a / .5, .18, SAND9))
    ground and puff(c, V, x, a / .9, 2.2 * r, z, seed)
def stop(q, at, h=.085, out=.3):   # the moment steel meets steel stands still for two pictures, then time catches up. at: when it hits, all in the unit of q
    for t in at:
        if t <= q < t + out: a = q - t; return t + (.12 * a if a < h else lerp(.12 * h, out, (a - h) / (out - h)))
    return q
def puff(c, V, x, a, r=18, z=0., seed=1, dx=0.):   # low and soft, in layers: no balls
    if 0 < a < 1:
        with big(c) as p:
            X, Y = V.at((x, 1), z); k = r * V.s; o = (1 - a) ** 1.3
            for j, (w, h, al) in enumerate(((1.5, .30, .34), (1.05, .42, .42), (.6, .34, .5))):
                p.c.saveLayer(None, skia.Paint(Alphaf=float(al * o), ImageFilter=skia.ImageFilters.Blur(.10 * k, .06 * k))); g = np.random.default_rng(seed * 7 + j).uniform(.6, 1.1, 9); W = k * w * (.55 + .9 * ease(a)); H = k * h * (.7 + .8 * a)
                p.fill(p.path([(X - W + dx * k * a, Y + .05 * k)] + [(X + dx * k * a + W * np.cos(z_), Y - H * g[i] * np.sin(z_)) for i, z_ in enumerate(np.linspace(np.pi * .94, np.pi * .06, 9))] + [(X + W + dx * k * a, Y + .05 * k)], 1), SAND9[1 + j]); p.c.restore()
legs = lambda dx, w='tobin', k=.97: {n: v for n, v in P2.walk(dx / (48 * k), w).items() if n in ('hip', 'nf', 'ff')}
BALL = dict(hip=(0, 17), nf=(13, 20), ff=(17, 17), nh=(18, 22), fh=(21, 26), lean=52, head=22, ang=40)   # rolled up; roll turns him round his middle
KNEE = dict(hip=(0, 24), nf=(-17, 1), ff=(17, 0), nh=(22, 46), fh=(-14, 34), lean=6, ang=30)
TRY = dict(hip=(-2, 42), nf=(-13, 0), ff=(12, 0), nh=(18, 54), fh=(12, 47), lean=3, ang=46, head=0)
# ---- 51, 52, 53: like a nail
def nail(i):
    d0, d1, s = (0., 19., 41.)[i], (19., 41., 62.)[i], .42
    def f(c, u, q, T):
        LIT[0] = 1; a = q - s; h = lerp(d0, d1, float(1 - np.exp(-max(0, a) * 26)) if a > 0 else 0); V = View(-34, 12, 1.52 + .07 * i + .05 * u); arena(c, V, T, 2., .1, 9.); k = lambda t: {**cut9(t, s, .30), **({} if t < s else {'ang': lerp(12, (8, -9, -27)[i], ease((t - s) / .08)), 'lean': 20 + 4 * i, 'hip': (10, 38 - 5 * i)})}; kn(c, V, T, -104, **k(q), wind=.3)
        with big(c) as p: X, Y = V.at((32, 1)); d0 and [p.fill(p.path([(X + r * V.s * np.cos(w), Y + .26 * r * V.s * np.sin(w)) for w in np.linspace(0, 6.28, 26)], 1), col) for r, col in ((27, SAND9[1]), (22, SAND9[0]))]
        j = .8 * np.sin(q * 46) * (a < 0); PO = dict(hip=(0, 43 - 3 * (a > 0)), nf=(-9, 0), ff=(9, 0), nh=(19, 82 + j), fh=(-3, 84 + j), ang=172 + j, lean=-3, head=-8, mood='heave' if a < .05 else ('oops_', 'dread9', 'flat_')[i], look=(.5, .9) if a < .1 else ((.4, -.9), (.6, .2), (0, .1))[i])
        sunk(c, V, 32, 0, -3 if d0 or a > 0 else -30, h, lambda: tb(c, V, T, 32, **PO))
        if d0 or a > 0:
            with world(c, V, 32, -4) as p: g = min(1, h / 40) if a <= 0 else min(1, d1 / 40); p.part(p.path([(-34 * g - 8, -4), (-26 * g - 6, 4 + 3 * g), (-15, 5 + 2 * g), (0, 3.4), (14, 6 + 2 * g), (27 * g + 6, 4 + 3 * g), (36 * g + 8, -4), (0, -7)], 1), SAND9, 2.4, .9)
        trail(c, V, -104, 1, k, q, s); clash(c, V, 20, 84 - d1, a, 0, 24, 16, i + 2, 1); OA.shake(OA.pulse(q, s, 3.6 + .8 * i, 6)); 0 <= a < .3 and i == 2 and OA.big_hit('press', a, *V.at((24, 40)))
    f.__name__ = f'nail{i}'; return f
# ---- 60: he doesn't block. He turns his hip
S60 = .95
def turn60(c, u, q, T):
    LIT[0] = 1; slow = lambda t: t if t < S60 - .10 else S60 - .10 + (t - S60 + .10) * .28 if t < S60 + .35 else S60 + .026 + (t - S60 - .35); t = slow(q); a = t - S60; V = aim(-62 + 14 * ease((q - .2) / .9), 82, 1.72 + .46 * ease((q - .3) / .7), 134); arena(c, V, T, 4, .08, 9.); f = lambda w: {**cut9(w, S60, .5), **({} if w < S60 else {'ang': lerp(12, -24, ease((w - S60) / .1)), 'nh': (33, lerp(68, 52, ease((w - S60) / .1)))})}; kn(c, V, T, -126, **f(t), wind=.3)
    k = ease((q - S60 + .16) / .26); tb(c, V, T, 22, hip=(lerp(0, -9, k), 43 - 1.5 * k), lean=lerp(1, -17, k), twist=lerp(.2, -.95, k), nh=(lerp(17, -4, k), lerp(54, 47, k)), fh=(lerp(11, -14, k), lerp(47, 52, k)), ang=lerp(46, 118, k), nf=(lerp(-12, -17, k), 0), ff=(lerp(12, 9, k), 0), head=lerp(0, -9, k), mood='dread9' if q < S60 - .2 else 'wow', look=(.8, .8 - 1.5 * k), wind=.9 * k); trail(c, V, -126, 1, f, t, S60, 9, .011)
    puff(c, V, 22 + 14, (q - S60) / .6, 15, 0, 3, .4); clash(c, V, -2, 2, q - S60 - .42, 0, 17, 10, 4, 1); OA.shake(OA.pulse(q, S60 + .42, 2.6, 6)); OA.CAM['z'] = 1
def cheers(c, u, q, T):   # so surprised that he cheers
    LIT[0] = 1; V = View(-20, 10, 1.56 + .06 * u); arena(c, V, T, 1.6, .15, 9.); kn(c, V, T, -118, **{**KLOW, 'ang': -24, 'nh': (33, 52), 'head': -6 + 20 * ease((q - .55) / .3)}, wind=.1); j = abs(np.sin(q * 7.6)); h = 15 * j; w = np.sin(q * 15.2); tb(c, V, T, 40, -1, **up9(dict(hip=(0, 42 + 3 * j), nf=(-8 - 5 * j, 4 * j), ff=(8 + 3 * j, 7 * j), nh=(12 + 3 * w, 92), fh=(-12 + 3 * w, 90), lean=-5), h), ang=84 + 16 * w, head=-8, mood='ha' if q * 4 % 1 < .6 else 'laugh9', look=(.4, .5), sh=.52 - .2 * j); [puff(c, V, 40, (q - t) / .4, 14, 0, i) for i, t in enumerate((.41, .82, 1.24))]
def chain(c, u, q, T):   # the chain across his breast: one bell is lit, and now the second
    c.clear(C4((12, 14, 26))); V = View(0, 0, 1.); on = ease((q - .55) / .12)
    with big(c) as p:
        zz = lerp(2.5, 1., ease((q - .8) / .8)); p.c.translate(lerp(150, 0, ease((q - .8) / .8)), lerp(120, 20, ease((q - .8) / .8))); p.c.scale(zz, zz); p.c.translate(*(lerp(a_, 0, ease((q - .8) / .8)) for a_ in (-62, -112)))
        p.part(p.path([(-60, -60), (540, -60), (540, 330), (-60, 330)]), 'night', 2, .5); p.fill(p.path([(250, -60), (292, 130), (250, 330), (540, 330), (540, -60)], 0), M['night'][1], .8); p.stroke([(250, -60), (292, 130), (250, 330)], 2.4, M['night'][3]); [p.stroke([(a, b), (a + 26 * e, b + 15 * e)], .8, M['night'][3], .6) for a, b, e in ((70, 50, 1), (110, 190, .6), (380, 60, .8), (420, 200, 1), (330, 230, .5))]
        x0 = 40 - 16 * ease(u); P_ = [(x0 + 39 * i, 92 + 2.3 * i + 30 * np.sin(np.pi * i / 11.)) for i in range(12)]; p.stroke([(-60, 72), (x0 - 20, 84)] + P_ + [(540, 128)], 7, M['night'][0]); p.stroke([(-60, 72), (x0 - 20, 84)] + P_ + [(540, 128)], 3.4, M['gold'][0]); p.stroke([(-60, 71), (x0 - 20, 83)] + [(a, b - 1) for a, b in P_] + [(540, 127)], 1., M['gold'][2])
        for i, (x, y) in enumerate(P_):
            sw = (26 * np.sin((q - .55) * 15) * np.exp(-2.6 * max(0, q - .55)) if i == 1 and q > .55 else 2.4 * np.sin(T * 3 + i)); L = i == 0 or (i == 1 and q > .55); c_ = p.c; c_.save(); c_.translate(x, y); c_.rotate(float(sw)); L and p.glow(0, 26, 58 + (50 * np.exp(-5 * max(0, q - .55)) if i else 0), (255, 196, 84), .6)
            q_ = p.path([(-3.4, 2), (3.4, 2), (9, 10), (11.5, 25), (15.5, 33), (-15.5, 33), (-11.5, 25), (-9, 10)], 1); p.part(q_, ((70, 36, 18), (176, 110, 40), (244, 180, 74), (255, 240, 180)) if L else ((6, 7, 14), (34, 38, 58), (58, 66, 96), (112, 124, 164)), 2.2, 1.1); p.dot(0, 36, 4.4, (40, 20, 20) if L else (8, 8, 16)); p.dot(-1, 35, 2.2, (230, 160, 70) if L else (70, 78, 110)); c_.restore()
        q > .55 and FX.ring(p, P_[1][0], P_[1][1] + 20, 110, (q - .55) / .6, 1., ((255, 226, 150),) * 4)
        PL.bokeh(p, T, 0, (255, 210, 130), 20, .5)
def two(c, u, q, T):   # he dances for the people. Behind him move two gets ready
    n = D3[0] + .30 - (st3('two') - AT3[0]); a = q - n; V = View(6 + 18 * ease(a / .2), 12, 1.66 + .07 * u); arena(c, V, T, 2., .5 if a < 0 else .1, 9.); LIT[0] = 2
    PU = dict(K0, hip=(-7, 43), lean=-7, twist=-1., nh=(-20, 62), fh=(20, 60), ang=-150); PH = dict(K0, hip=(13, 41), lean=20, twist=1., nh=(26, 58), fh=(-9, 52), ang=-168, nf=(-20, 0), ff=(18, 0)); k = seq([(0, K0), (max(.3, n - .6), K0), (n - .12, PU), (n, PH, 1), (n + .4, PH), (99, PH)], q); w = np.sin(q * 11.)
    if a < 0: kn(c, V, T, -56, **k, wind=.3); tb(c, V, T, 26, 1, hip=(3 * w, 43 - 1.6 * abs(w)), nf=(-11, 4 * max(0, w)), ff=(11, 4 * max(0, -w)), nh=(18 + 3 * w, 90), fh=(-14 + 3 * w, 82), lean=5 * w, ang=82 + 18 * w, head=-5 * w, mood='laugh9' if q * 3 % 1 < .6 else 'goof', look=(.3, .2))
    else: dx, r, s = toss(a, 520, 240, -95); tb(c, V, T, 26 + dx, 1, **{**r, 'roll': -r['roll'] - 360}, ang=None, prop=None, mood='pain') if 0 else act(c, V, 'tobin', 26 + dx, -1, T, 0, **{**r, 'roll': -r['roll']}, mood='pain'); kn(c, V, T, -56, **k, wind=.8)
    clash(c, V, 14, 62, a, -4, 30, 18, 5); OA.shake(OA.pulse(q, n, 4., 5)); 0 <= a < .3 and OA.big_hit('focus', a, *V.at((14, 62)))
# ---- the sweeper
def old9(p, w, t): p.stroke([(-3.6, -3.8), (-1.4, -4.3)], .3, M['skin'][1]); [p.stroke([(a, b), (a + 2.2, b - .5)], .28, M['skin'][1]) for a, b in ((4.2, -3.9), (1.6, 6.4))]
AN.WEAR['broom9'] = dict(AN.WEAR['broom9'], skirt='sky', legs='brown', hem='wrap', col='grey', boot='dark'); KIT['broom9'] = dict(KIT['broom9'], over=both(lambda *a, g=SR.beard('steel'): g(*a, None), on2(old9)))
SWB = lambda w: dict(hip=(3 * w, 43 - abs(w)), lean=12 + 4 * w, twist=.5 * w, nh=(17 + 6 * w, 50), fh=(5 + 4 * w, 62), ang=-58 + 9 * w, nf=(-13, 0), ff=(13, 0), head=3)
def sweeper(c, V, T, x, d=1, z=0., tone=AN.DAY, **q): act(c, V, 'broom9', x, d, T, z, tone, .5, **{**SWB(np.sin(T * 4.4)), 'mood': 'wise', 'wind': .1, **q})
def post(c, V, x, top=92., z=0., tip=None):   # somebody has hit it a great many times, and never in the same place
    with world(c, V, x, z) as p:
        FX.shadow(AN.Pen(p.c, -1, .5), 2, 0, 13, .4) if 0 else p.fill(p.path([(14 * np.cos(a) + 2, 3 * np.sin(a)) for a in np.linspace(0, 6.28, 18)], 1), (70, 34, 44), .5); q = p.path([(-7, 0), (7, 0), (7, top), (-7, top - (0 if tip is None else 6))]); p.part(q, 'wood', 3, 1.1); p.clip(q); [p.stroke([(a, 0), (a + 1, top)], .6, M['wood'][0], .7) for a in (-3, 2)]; [p.stroke([(-8, b), (-2 - e, b - 2)], 1.5, M['wood'][0]) for b, e in ((74, 0), (66, 2), (58, 0), (48, 1), (40, 3), (82, 1))]; p.c.restore()
        tip is None or p.part(p.path([(-7, top - 6), (7, top), (6, top + 1), (-6, top - 4.6)]), 'cream', .6, .3)
    if tip:
        dx, dy, r = tip
        with world(c, V, x, z) as p: p.c.translate(dx, top - 3 + dy); p.c.rotate(r); p.part(p.path([(-7, -3), (7, 3), (7, 22), (-7, 22)]), 'wood', 2.4, 1.); p.part(p.path([(-7, 22), (7, 22), (6, 24), (-6, 24)]), 'cream', .6, .3)
HACK = [(0., dict(nh=(-4, 88), fh=(6, 90), ang=128, lean=-7, hip=(-4, 43), twist=-.5)), (.24, dict(nh=(-4, 88), fh=(6, 90), ang=132, lean=-9, hip=(-4, 43), twist=-.5)), (.34, dict(nh=(27, 66), fh=(27, 72), ang=8, lean=10, hip=(5, 42), twist=.5), 1), (.42, dict(nh=(22, 74), fh=(23, 79), ang=34, lean=2, hip=(2, 42), twist=.2)), (.62, dict(nh=(-4, 88), fh=(6, 90), ang=128, lean=-7, hip=(-4, 43), twist=-.5))]
def hacks(c, u, q, T):   # shoulders up at his ears, and the post is winning
    V = View(8 + 4 * u, 8, 1.72 + .05 * u); arena(c, V, T, 2.2, .0, 9.); m = q % .62; n = int(q / .62); post(c, V, 80); p = seq(HACK, m); L = 7 * np.exp(-((q - 1.5) / .12) ** 2); tb(c, V, T, 12, 1, **p, nf=(-13, L), ff=(13, 0), head=6, mood='heave' if m < .36 else 'pain', look=(.8, 0), sh=.5); x = lerp(-70, -34, ease(q / 1.3)); sweeper(c, V, T, x, 1, -14)
    [puff(c, V, x + 52, ((T * 4.4 / 6.283 + .5 * i) % 1) / .9, 13, -14, i, .5) for i in (0,)]; clash(c, V, 72, 69, m - .34, 0, 9, 6, n + 1); OA.shake(OA.pulse(m, .34, .8, 10)); dawn(c, .15)
def duo(c, V, T, n, pt, ps, **k): arena(c, V, T, n, .0, 9.); post(c, V, 80); tb(c, V, T, 12, **{**dict(nh=(20, 62), fh=(15, 55), ang=60, lean=2, nf=(-11, 0), ff=(11, 0)), **pt}); sweeper(c, V, T, -52, 1, -6, **ps); dawn(c, .15)
def tight(c, u, q, T): duo(c, aim(-22, 78, 2.5 + .12 * u, 132), T, 4, dict(d=-1, mood='hm' if q > .5 else 'heave', look=(.7, -.1), head=-3), dict(mood='wise_t' if says(1, T) else 'wise', head=-5 * ease((q - .1) / .3), look=(.6, .3) if q > .15 else (.3, -.8)))
def askg(c, u, q, T): duo(c, aim(4, 86, 5. + .2 * u, 124), T, 8, dict(d=-1, mood='cheek_t' if says(2, T) else 'cheek', look=(.7, 0), head=5 * ease((q - .4) / .3), nh=(20, 60), fh=(14, 50)), dict(mood='wise'))
def isweep(c, u, q, T): w = np.sin(T * 4.4) * (1 - ease((q - .05) / .2) * (1 - ease((q - 1.15) / .3))); duo(c, aim(-43, 82, 5. + .25 * u, 128), T, 8, dict(d=-1), {**SWB(w), 'lean': 7, 'mood': 'wise_t' if says(3, T) else 'kind' if q > 1.05 else 'wise', 'look': (.8, .2), 'head': -4})
LLN = [(0., dict(hip=(-9, 42), lean=4, twist=-1., nh=(-12, 50), fh=(-20, 62), ang=-122, nf=(-17, 0), ff=(10, 0), head=-2)), (.55, dict(hip=(-10, 41), lean=5, twist=-1., nh=(-13, 49), fh=(-21, 61), ang=-124, nf=(-17, 0), ff=(10, 0), head=-2)), (.95, dict(hip=(2, 39), lean=6, twist=-.7, nh=(-7, 46), fh=(-15, 58), ang=-112, nf=(-17, 0), ff=(17, 0), head=2)), (1.9, dict(hip=(10, 40), lean=9, twist=1., nh=(32, 49), fh=(20, 59), ang=-46, nf=(-15, 0), ff=(18, 0), head=3)), (2.5, dict(hip=(10, 41), lean=6, twist=1., nh=(33, 52), fh=(21, 62), ang=-40, nf=(-15, 0), ff=(18, 0), head=2)), (99., dict(hip=(10, 41), lean=6, twist=1., nh=(33, 52), fh=(21, 62), ang=-40, nf=(-15, 0), ff=(18, 0), head=2))]
def swl(c, V, x0, e, r=92., z0=4., seed=1, al=1.):   # the line in the sand: a long calm curve, e = how much of it is there
    if e <= 0: return
    A_ = np.radians(np.linspace(196, 196 + 168 * e, 40)); P_ = [V.at((x0 + r * np.cos(a), 0), z0 + .62 * r * np.sin(a)) for a in A_]; w = np.interp(np.linspace(0, 1, 40), (0, .15, .9, 1), (.1, 1, 1, .2)) * 3.4 * V.s
    with big(c) as p: p.fill(p.path(P_ + [(X, Y + b) for (X, Y), b in zip(P_[::-1], w[::-1])]), (150, 92, 76), .8 * al); p.stroke([(X, Y + b) for (X, Y), b in zip(P_, w)], .8, (255, 236, 190), .95 * al, 0); [p.stroke([(X + k, Y + .5 * b - k * .2) for (X, Y), b in zip(P_[2:-2], w[2:-2])], .4, (120, 70, 66), .5 * al, 0) for k in (0,)]
    return P_[-1]
def oneline(c, u, q, T):   # foot, hip, shoulder, arm
    V = View(-6 + 10 * ease(u), -6, 1.66 + .06 * u); arena(c, V, T, 3, .0, 9.); post(c, V, 150, z=40); e = ease((q - .9) / 1.1); tb(c, V, T, 98, -1, 34, mood='wow' if q > 1.2 else 'hm', look=(.7, -.7), nh=(15, 46), fh=(9, 42), ang=-60, head=5); P_ = swl(c, V, -28, e, 88); act(c, V, 'broom9', -28, 1, T, 0, AN.DAY, .5, **seq(LLN, q), mood='wise', look=(.5, -.8), wind=.15 + .5 * (0 < e < 1))
    with big(c) as p:
        if P_ is not None and 0 < e < 1: [p.dot(P_[0] + (14 * a - 4) * V.s, P_[1] - 16 * b * V.s * (1 - a * .4), (.8 + 1.4 * g_) * V.s, SAND9[1 + int(3 * g_)], .9) for a, b, g_ in np.random.default_rng(int(q * 24)).uniform(0, 1, (16, 3))]
        g = ease((q - .5) / .8); beam(p, [(470, -20), (360, -20), (60, 300), (260, 300)], (255, 230, 160), .16 * g, 16)
    dawn(c, .12 * (1 - .6 * ease(u)))
CS = 1.75; CPL = lambda q: seq([(0., dict(TRY, nh=(18, 46), ang=-40)), (.75, dict(TRY, nh=(18, 46), ang=-40)), (CS - .35, dict(hip=(-9, 41), lean=3, twist=-1., nh=(-13, 52), fh=(-7, 46), ang=158, nf=(-17, 0), ff=(10, 0), head=0)), (CS, dict(hip=(8, 40), lean=8, twist=1., nh=(31, 63), fh=(-15, 52), ang=14, nf=(-15, 0), ff=(18, 0), head=0), 1), (CS + .5, dict(hip=(9, 40), lean=7, twist=1., nh=(25, 72), fh=(-16, 50), ang=42, nf=(-15, 0), ff=(18, 0), head=-3)), (99., dict(hip=(9, 40), lean=7, twist=1., nh=(25, 72), fh=(-16, 50), ang=42, nf=(-15, 0), ff=(18, 0), head=-3))], q)
def copies(c, u, q, T):   # he stares. Then he copies it, with the crooked sword. And the post thinks about it
    a = q - CS; V = View(26, -2, 1.66 + .12 * ease(q / CS)); arena(c, V, T, 2.6, .0, 9.); swl(c, V, -6, 1., 84); t = max(0, a - .55); k = min(1, t / .5); post(c, V, 76, 92 if a < 0 else 72, 4, None if a < .0 else (4 * k + 26 * max(0, t - .3), -9 * k * k * .6 - 280 * max(0, t - .34) ** 2 if 72 - 280 * max(0, t - .34) ** 2 > 8 else -64, -6 - 84 * ease((t - .25) / .5)))
    tb(c, V, T, -6, 1, **CPL(q), mood='wow' if q < .7 else 'steady' if a < .5 else 'hm' if a < .95 else 'shock', look=(.6, -.8) if q < .7 else (.8, 0), wind=.1 + .8 * (0 < a + .1 < .4)); trail(c, V, -6, 1, CPL, q, CS, 12, .014, 1., 0, .97, 50, (SAND9[1], SAND9[2], (255, 244, 210), (255, 255, 250))); clash(c, V, 66, 72, a - .02, 0, 10, 8, 3); puff(c, V, 104, (a - 1.05) / .7, 20, 4, 5); OA.shake(OA.pulse(q, CS, 1.2, 7) + OA.pulse(q, CS + 1.05, 1.4, 7)); dawn(c, .06)
# ---- the song. b = beats since the shot began
def lines9(c, u, q, T):   # the same line in the sand, morning after morning, each time with another step added
    b = q / B_; i = int(b // 2); f = (b % 2) / 2; V = View(-6, -8, 1.5 + .08 * u); li = i % 2; arena(c, V, T + 40 * i, 2.4, .0, 9.); [swl(c, V, 0, 1., 84 + 9 * j, 4, 1, .75) for j in range(min(3, i))]; swl(c, V, 0, ease((f - .25) / .45), 84 + 9 * min(3, i)); p = seq(LLN, .55 + 1.5 * ease(f / .8)); p = {**p, 'fh': (p['fh'][0] - 2, p['fh'][1] - 10)}
    tb(c, V, T, 0, 1, **{**p, 'ang': p['ang'] + 40, 'nh': (p['nh'][0], p['nh'][1] + 8)}, mood=('hm', 'steady', 'steady', 'sure')[min(3, i)], look=(.6, -.5), wind=.4); sweeper(c, V, T, -150 + 14 * i, 1, 90); dawn(c, (.2, .1, .16, .04)[min(3, i)]); b % 2 < .25 and i and OA.POST.update(white=.5 - 2 * (b % 2))
def kick3(c, u, q, T):   # move three: he rides it, rolls, comes up on one knee
    LIT[0] = 3; s = 2 * B_; a = q - s; V = View(4 + 44 * ease((a + .05) / .9), 12, 1.34); arena(c, V, T, 1.8, .2, 9.); K1 = dict(K0, **{k: CHAM[k] for k in CHAM}); K2 = dict(K0, **KICK9); kn(c, V, T, -62, **seq([(0, K0), (s - .3, K0), (s - .1, K1), (s, K2, 1), (s + .22, K2), (s + .5, K1), (s + .9, K0), (99, K0)], q), wind=.5)
    fl = min(1., max(0., a) / .62); x = 30 + 88 * fl; h = 74 * fl * (1 - fl) * 1.5; r = ease((a - .58) / .62); x += 58 * r + 8 * ease((a - 1.2) / .3)
    if a < 0: tb(c, V, T, 30, **dict(TRY, nh=(20, 52), fh=(18, 46), ang=70, hip=(-3, 41)), mood='steady')
    elif a < .6: tb(c, V, T, x, **up9(dict(hip=(0, 40), nf=(12, 16), ff=(20, 22), nh=(24, 50), fh=(26, 44), lean=26, ang=74, head=8), h), mood='heave', look=(.8, 0), wind=-.8)
    elif a < 1.2: tb(c, V, T, x, **BALL, roll=360 * r * 1, mood='pain')
    else: k = ease((a - 1.2) / .25); tb(c, V, T, x, **seq([(0, dict(BALL, lean=30)), (.22, KNEE), (.8, dict(KNEE, nh=(20, 62), ang=62)), (9, dict(KNEE, nh=(20, 62), ang=62))], a - 1.2), mood='steady' if a < 1.55 else 'cheek', look=(.8, .1))
    clash(c, V, 20, 62, a, 0, 26, 14, 2); [puff(c, V, 118 + 17 * i, (a - .6 - .14 * i) / .5, 17, 0, i, .4) for i in range(5)]; OA.shake(OA.pulse(q, s, 2.6, 6) + OA.pulse(q, s + .62, 1.3, 7))
CHAM = dict(hip=(8, 46), lean=-6, nh=(4, 58), fh=(22, 58), nf=(24, 32), ff=(8, 0), twist=0., ang=-120); KICK9 = dict(hip=(12, 46), lean=-26, nh=(-4, 62), fh=(-2, 50), nf=(52, 46), ff=(8, 0), twist=-.6, ang=-118)
def flatblade(L): return lambda p, t=0., w=0.: (p.c.save(), p.c.scale(float(np.copysign(max(.12, abs(L)), L)), 1), greatsword(p, t, w), p.c.restore())
def low9(i):   # move four, a low sweep: too late, too late, too late, over it
    def f(c, u, q, T):
        LIT[0] = 4; s = (1 if i < 3 else 1.5) * B_; a = q - s; V = View(-10, 10, (1.44, 1.56, 1.44, 1.42)[i] + .04 * u); arena(c, V, T, 2., .15, 9.); w = float(np.clip((a + .16) / .34, 0, 1)); L = lerp(-1, 1, ease(w)) * lerp(1, .15, ease((a - .15) / .2)); K = dict(K0, hip=(-2 + 8 * w, 33), lean=16, twist=lerp(-1, 1, w), nf=(-19, 0), ff=(19, 0), nh=(lerp(-16, 30, ease(w)), 27), fh=(lerp(-8, 24, ease(w)), 32), ang=lerp(-4, -5, w), head=-8)
        def T_():
            if a < .0 or (i == 3): 
                if i < 3: e = ease((a + .1) / .1); tb(c, V, T, 42, **dict(TRY, hip=(0, 40 - 5 * e), nh=(20, 50)), mood='steady' if a < -.12 else 'oops_', look=(.7, -.6))
                else: h = 62 * max(0, 1 - ((a - .10) / .42) ** 2) if -.32 < a < .52 else 0; cr = ease((a + .62) / .25) * (1 - ease((a + .34) / .08)); tk = min(1, h / 40); tb(c, V, T, 42 + 24 * ease((a + .25) / .7), **up9(dict(hip=(0, 43 - 9 * cr), nf=(lerp(-10, 2, tk), 21 * tk), ff=(lerp(10, 15, tk), 25 * tk), nh=(lerp(18, 24, tk), lerp(52, 62, tk)), fh=(lerp(10, -18, tk), lerp(46, 60, tk)), lean=5 + 9 * tk, ang=lerp(44, 74, tk), head=4), h), mood='steady' if a < .1 else 'wow' if a < .5 else 'laugh9', look=(.5, -.9) if a < .4 else (.6, .2), sh=.5 - .25 * tk, wind=.6 * tk)
            else: dx, r, _ = toss(a, (70, -60, 90)[i], (150, 120, 190)[i], ((94, -96, 460)[i])); act(c, V, 'tobin', 42 + dx, -1, T, 0, **r, mood='pain')
        kn(c, V, T, -50, **{**K, 'hold': flatblade(L)}, z=0); T_()
        if 0 < w < 1:
            with big(c) as p: A_ = np.linspace(np.pi, np.pi + np.pi * ease(w), 16); O = [V.at((-50 + 42 + 108 * np.cos(z), 26), 46 * np.sin(z)) for z in A_]; I = [V.at((-50 + 42 + 58 * np.cos(z), 26), 24 * np.sin(z)) for z in A_]; FX.smear(p, O[-10:][::-1], I[-10:][::-1], ((20, 16, 50), (60, 70, 130), (150, 170, 230), (240, 246, 255)), .8)
        i < 3 and clash(c, V, 38, 20, a, 0, 20, 10, i + 1); puff(c, V, 20, a / .7, 34, 0, i + 2, .5); OA.shake(OA.pulse(q, s, 2. if i < 3 else 1., 7))
    f.__name__ = f'low{i}'; return f
SUNT = AN.DAY
def belltower(c, x, y, k, *_):   # what stands behind every roof of this town: the great bell
    for p in (AN.Pen(c, -1., .4),):
        c.save(); p.c.translate(float(x), float(y)); p.c.scale(float(k), float(k)); S9_ = tuple(hx(z) for z in '8a6c84 c4a4ac ecd0c0 fff0dc'.split()); p.part(p.path([(-26, 4), (-22, -74), (22, -74), (26, 4)]), S9_, 5, .9); [p.stroke([(-24, -12 * i), (24, -12 * i)], .5, S9_[1], .9, 0) for i in range(1, 6)]; p.part(p.path([(-27, -74), (27, -74), (27, -80), (-27, -80)]), S9_, 1.6, .8); p.fill(p.path([(-20, -80), (20, -80), (20, -118), (-20, -118)]), (120, 130, 176)); [p.part(p.path([(a, -80), (a + 6, -80), (a + 6, -118), (a, -118)]), S9_, 1.4, .7) for a in (-23, 17)]
        p.part(p.path([(-3, -114), (3, -114), (8, -107), (11, -94), (15, -88), (-15, -88), (-11, -94), (-8, -107)], 1), ((96, 56, 44), (178, 120, 60), (236, 182, 88), (255, 236, 168)), 2., .8); p.dot(0, -86, 2.6, (96, 56, 44)); p.part(p.path([(-32, -118), (32, -118), (0, -158)]), ((96, 44, 62), (164, 76, 84), (208, 112, 104), (244, 170, 140)), 4, .9); p.stroke([(0, -158), (0, -168)], 1.4, (96, 44, 62)); c.restore()
def flag9(p, X, Y, k, T, col, i=0):
    w = 2 * np.sin(T * 2.2 + i) * k; h = 30 * k; p.part(p.path([(X - 8 * k, Y), (X + 8 * k, Y), (X + 8 * k + w, Y + h), (X + w, Y + h + 5 * k), (X - 8 * k + w, Y + h)]), 'red' if col == 'red' else 'sky', 1. * k, .5); x, y = X + .5 * w, Y + 16 * k; p.fill(p.path([(x - 4 * k, y + 3 * k), (x - 2.4 * k, y - 3 * k), (x, y - 5 * k), (x + 2.4 * k, y - 3 * k), (x + 4 * k, y + 3 * k)], 1), M['gold'][3]); p.dot(x, y + 4 * k, 1. * k, M['gold'][3])
def bell_sign(p, x, y, r, col=None, a=1., rot=0.): k = r / 5.; p.fill(p.path([(x - 5 * k, y - 3 * k), (x - 2.8 * k, y + 2.6 * k), (x, y + 5 * k), (x + 2.8 * k, y + 2.6 * k), (x + 5 * k, y - 3 * k)], 1), (206, 60, 44), a); p.dot(x, y - 4 * k, 1.1 * k, (206, 60, 44), a)   # this town's sign is the bell, film 1 had the sun
def folk3(c, V, T, n=0., li=1., **k):   # the same people, in front of the painted houses
    import contextlib
    if V.s < 3.4:
        with (soft(c, n) if n else contextlib.nullcontext()): SR.corner(c, V, T, 1); SR.corner(c, V, T, 0)
@look9.painted('town', more=folk3)
def town(c, V, T, n=0., li=1.):
    import contextlib
    F9 = SR.fame; old = F9.statue, F9.banner, F9.sign; F9.statue, F9.banner, F9.sign = belltower, flag9, bell_sign
    try:
        with (soft(c, n) if n else contextlib.nullcontext()): SR.bg(c, V, T, li)
    finally: F9.statue, F9.banner, F9.sign = old
STEPS = (dict(hip=(0, 44), nf=(-8, 0), ff=(20, 16), nh=(21, 62), fh=(-21, 60), lean=-5), dict(hip=(3, 46), nf=(-5, 0), ff=(7, 0), nh=(10, 46), fh=(-9, 44), lean=2), dict(hip=(2, 44), nf=(20, 16), ff=(6, 0), nh=(-20, 60), fh=(21, 64), lean=-5, twist=.5), dict(hip=(-2, 46), nf=(-5, 0), ff=(6, 0), nh=(9, 46), fh=(-9, 46), lean=2))
def jig(b): i = int(np.floor(b)); e = ease((b - i) / .45); return seq([(0, STEPS[i % 4]), (1, STEPS[(i + 1) % 4])], .999 * e), 5 * np.sin(np.pi * min(1, (b - i) / .45))
def dancers(c, u, q, T):   # footwork he learns from the dancers
    b = q / B_; V = View(lerp(-12, 10, u), 4, 1.5 + .05 * u); town(c, V, T, 1.5)
    for i, (w, x) in enumerate((('weaver', -106), ('dyer', -54), ('tobin', 2), ('miller', 54), ('mason', 104))):
        if w == 'tobin': b_ = b + (1. if b < 3 else lerp(1., 0., ease((b - 3) / 1.2))) + (.25 * np.sin(b * 2) if b < 3 else 0); p, h = jig(b_); tb(c, V, T, x, 1, 0, prop=None, ang=None, **up9(p, h), mood='oops_' if b < 3 else 'hm' if b < 4.5 else 'laugh9', look=(.8, -.6) if b < 4.5 else (.4, 0), head=6 if b < 4 else -4) if 0 else act(c, V, 'tobin', x, 1, T, 0, **up9(p, h), mood='oops_' if b < 3 else 'hm' if b < 4.5 else 'laugh9', look=(.8, -.6) if b < 4.5 else (.4, 0), head=6 if b < 4 else -4)
        else: p, h = jig(b); act(c, V, w, x, 1, T + i, 6 if i % 2 else -2, **up9(p, h), mood='smile' if (b + i) % 4 < 2.6 else 'joy', head=-4)
def acro(c, u, q, T):   # falling he learns from the acrobats
    b = q / B_; V = View(-14, 6, 1.5 + .05 * u); town(c, V, T, 5.5)
    with world(c, V, 6, 0) as p: p.part(p.path([(-150, 3), (150, 3), (168, -12), (-168, -12)]), 'brick', 1.6, .6); [p.stroke([(a, 3), (a * 1.11, -12)], 1.2, M['must'][2]) for a in (-100, -50, 0, 50, 100)]
    for i, w in enumerate(('lad', 'lass')): f = ((b + 1.0 * i) / 2) % 1; h = 46 * 4 * f * (1 - f); act(c, V, w, -92 - 44 * i, 1, T + i, 4, **up9(dict(hip=(0, 30), nf=(8, 14), ff=(13, 12), nh=(20, 30), fh=(22, 34), lean=42, head=14), h), roll=-360 * ease(f), mood='joy') if .12 < f < .88 else act(c, V, w, -92 - 44 * i, 1, T, 4, hip=(0, 38), nh=(8, 80), fh=(-8, 80), mood='joy')
    if b < 4:
        t = b / 4; f = np.clip((b - .8) / 1.4, 0, 1); hit = b > 2.2
        act(c, V, 'tobin', -28 + 60 * f, 1, T, -2, **(dict(hip=(0, 38), nh=(8, 84), fh=(-4, 84), lean=-4, mood='goof') if b < .8 else {**up9(LOOSE, 50 * np.sin(np.pi * f) - 36 * f), 'roll': -(90 + 180 * 0) * f - 0 * f, 'mood': 'dread9' if not hit else 'pain'})); hit and puff(c, V, 32, (q - 2.2 * B_) / .6, 26, -4, 2); OA.shake(OA.pulse(q, 2.2 * B_, 1.6, 7))
    else:
        g = b - 4; f = float(np.clip((g - .4) / 1.1, 0, 1)); act(c, V, 'tobin', -40 + 96 * f, 1, T, -2, **(dict(hip=(0, 38), nh=(8, 84), fh=(-4, 84), lean=4, mood='steady') if g < .4 else {**up9(BALL, 9 * np.sin(np.pi * f)), 'ang': None, 'prop': None, 'roll': -360 * f, 'mood': 'steady'} if f < 1 else dict(hip=(0, 43), nf=(-12, 0), ff=(12, 0), nh=(28, 82), fh=(-28, 82), lean=-4, mood='laugh9', head=-6)) ) if not .4 <= g < 1.5 else act(c, V, 'tobin', -40 + 96 * f, 1, T, -2, **{k: v for k, v in up9(BALL, 9 * np.sin(np.pi * f)).items() if k != 'ang'}, roll=-360 * f, mood='steady'); b < 4.25 and OA.POST.update(white=.5 - 2 * (b - 4))
@look9.painted('smithy')
def smithy(c, V, T, n=0.):   # Elin's own four walls: bricks, tools, a fire that breathes
    import contextlib
    with (soft(c, n) if n else contextlib.nullcontext()), big(c) as p:
        BK = tuple(hx(z) for z in '1c0e1a 4a2830 6e3c3a 9a5c4a'.split()); yw = V.at((0, 0), 110)[1]; p.fill(p.path([(-60, -60), (540, -60), (540, yw), (-60, yw)]), BK[1]); s = V.s * PL.kz(110)
        for r in range(14):
            y = V.at((0, 13 * r), 110)[1]; p.stroke([(-60, y), (540, y)], .6, BK[0], .7, 0)
            for i in range(-12, 13): X = V.at((i * 32 + 16 * (r % 2), 0), 110)[0]; p.stroke([(X, y), (X, y - 13 * s)], .5, BK[0], .7, 0); (i * 7 + r * 3) % 5 == 0 and p.fill(p.path([(X, y), (X + 32 * s, y), (X + 32 * s, y - 13 * s), (X, y - 13 * s)]), BK[2], .6)
        fx, fy = V.at((-128, 30), 100); fl = 1 + .06 * np.sin(T * 9) + .04 * np.sin(T * 23); p.part(p.path([V.at(z, 104) for z in ((-178, 0), (-178, 92), (-150, 128), (-146, 200), (-108, 200), (-104, 128), (-78, 92), (-78, 0))]), BK, 5, 1.2); p.fill(p.path([V.at(z, 103) for z in ((-164, 16), (-164, 62), (-146, 84), (-110, 84), (-92, 62), (-92, 16))], 0), (40, 10, 14)); p.glow(fx, fy, 210 * fl, (255, 120, 40), .75)
        for k, col in zip((1., .7, .42), ((214, 60, 30), (255, 140, 40), (255, 230, 130))): p.fill(p.path([V.at((-128 + a * k, 18 + h * k * (1 + .18 * np.sin(T * 11 + a))), 102) for a, h in ((-30, 0), (-24, 26), (-16, 16), (-8, 46), (0, 24), (10, 52), (16, 20), (24, 30), (30, 0))], 1), col)
        for i, x in enumerate((-40, -14, 14, 120, 148)): a = V.at((x, 132), 108); p.stroke([a, (a[0], a[1] + 34 * s)], 1.6 * s, M['wood'][1]); p.part(p.path([(a[0] - 7 * s, a[1] + 34 * s), (a[0] + 7 * s, a[1] + 34 * s), (a[0] + (7 - 3 * (i % 2)) * s, a[1] + 46 * s), (a[0] - 7 * s, a[1] + 46 * s)]), 'iron', 1.2 * s, .5)
        grad(c, (-60, yw, 540, 330), ('4a2a2c', '6a4038', '7c4c3c')); p.glow(fx, yw + 20, 190, (255, 130, 50), .35); [p.dot(*V.at((-128 + 40 * np.sin(3 * e + T), 40 + 130 * ((T * .5 + e) % 1)), 90), .8 * s, (255, 190, 90), 1 - ((T * .5 + e) % 1)) for e in np.linspace(0, 3, 12)]
FORGE = (((255, 150, 70), .20), ((60, 20, 40), .16), ((30, 10, 40), .30))
def smith9(c, u, q, T):   # and timing from her hammer: he moves when it falls, with his eyes shut
    b = q / B_; m = (b % 2) * B_; n = int(b // 2); V = View(4, 10, 1.72 + .08 * u); smithy(c, V, T, 1.2); HM = [(0., dict(nh=(30, 46), fh=(22, 50), lean=15, hip=(4, 41), twist=.6)), (.16, dict(nh=(27, 54), fh=(20, 54), lean=10, hip=(3, 42), twist=.4)), (.5, dict(nh=(-8, 92), fh=(4, 88), lean=-8, hip=(-4, 43), twist=-.6)), (.66, dict(nh=(-9, 93), fh=(3, 89), lean=-9, hip=(-4, 43), twist=-.6)), (2 * B_, dict(nh=(30, 46), fh=(22, 50), lean=15, hip=(4, 41), twist=.6), 1)]; p_ = seq(HM, m)
    act(c, V, 'elin', -58, 1, T, 6, FORGE, .5, **p_, ang=lerp(128, 2, np.clip((p_['nh'][0] + 9) / 39, 0, 1)), hold=lambda p, t=0., w=0.: (p.part(p.tube([(-5, 0), (18, 0)], (1.3, 1.1)), 'wood', .7, .3), p.part(p.path([(16, 7), (23, 7), (23, -7), (16, -7)], 0), 'iron', 1.3, .6)), nf=(-12, 0), ff=(12, 0), mood='calm', look=(.7, -.7), head=6, wind=.05)
    with world(c, V, -8, -2) as p: p.part(p.path([(-13, 0), (13, 0), (9, 12), (8, 22), (-8, 22), (-9, 12)]), 'wood', 2.4, .9); p.part(p.path([(-20, 42), (20, 42), (36, 37), (20, 33), (9, 31), (8, 24), (12, 20), (-12, 20), (-8, 24), (-9, 31), (-20, 33)], 0), 'iron', 2.4, 1.); p.glow(-2, 44, 22, (255, 140, 50), .8); p.fill(p.path([(-14, 42), (22, 42), (24, 45), (-12, 45.4)]), (255, 196, 90)); p.stroke([(-14, 42), (22, 42)], .7, (200, 70, 30))
    e = np.exp(-m * 5); sd = 1 if n % 2 else -1; k = 1 - ease((m - .05) / .55); tb(c, V, T, 62 + 3 * sd * k, -1, 0, FORGE, hip=(-7 * k * (sd > 0) + 4 * k * (sd < 0), 43 - 9 * k * (sd < 0)), lean=-15 * k if sd > 0 else 19 * k, twist=-.8 * k * sd, nh=(18 - 6 * k, 52), fh=(8, 46), ang=52 + 30 * k, nf=(-13, 0), ff=(12, 0), mood='sleep' if b > 2 else 'hm', head=-4 * k, wind=.3 * k)
    clash(c, V, -6, 46, m if b > .05 else -1, -4, 13, 16, n + 1); OA.shake(1.1 * np.exp(-9 * m)); c.drawColor(C4((255, 150, 60), .08 * e))
G8 = (dict(hip=(-9, 40), lean=-30, twist=-.6, nh=(6, 50), fh=(-20, 48), ang=120, nf=(-16, 0), ff=(14, 0), mood='wow'), dict(hip=(0, 24), lean=34, twist=.5, nh=(28, 38), fh=(6, 30), ang=10, nf=(-18, 0), ff=(18, 0), mood='steady'), dict(hip=(5, 47), lean=12, nh=(24, 76), fh=(-18, 60), ang=66, nf=(-4, 17), ff=(18, 21), mood='cheek'), dict(hip=(-4, 42), lean=-16, twist=-1., nh=(-14, 60), fh=(20, 58), ang=150, nf=(-12, 0), ff=(18, 0), mood='steady'), dict(hip=(8, 38), lean=24, twist=1., nh=(36, 54), fh=(-16, 50), ang=-6, nf=(-20, 0), ff=(18, 0), mood='heave'), dict(hip=(-3, 30), lean=-20, nh=(16, 66), fh=(-22, 20), ang=100, nf=(8, 2), ff=(26, 6), mood='oops_'), dict(hip=(2, 43), lean=8, twist=.6, nh=(20, 88), fh=(12, 86), ang=128, nf=(-13, 0), ff=(14, 0), mood='steady'), dict(LOOSE, ang=40, mood='pain'))
def circle(c, u, q, T):   # the camera goes round once, and with every second beat there is one more of him
    b = q / B_; n = min(8, int(b / 2) + 1); th = 2 * np.pi * (.08 + .72 * u) ; V = View(0, 24, 1.06 + .08 * u); LIT[0] = min(9, 3 + n); bgV = View(520 * u - 260, 24, 1.06 + .08 * u); arena(c, bgV, T, 2.2, .1, 9.)
    with big(c) as p: X, Y = V.at((0, 0)); p.fill(p.path([(X + 182 * V.s * np.cos(a), Y + 42 * V.s * np.sin(a)) for a in np.linspace(0, 6.28, 40)], 1), (255, 232, 180), .20); p.stroke([(X + 182 * V.s * np.cos(a), Y + 42 * V.s * np.sin(a)) for a in np.linspace(0, 6.29, 40)], 1.2, (150, 92, 76), .5, 0)
    def one(i):
        a = th + 2 * np.pi * i / 8; x, z = 168 * np.cos(a), 96 * np.sin(a); t = q - 2 * B_ * i; pop = 1 + .0 * t; d = -1 if x > 0 else 1; G_ = dict(G8[i]); g = np.sin(T * 2 + i) * 1.2; G_['lean'] += g
        if t < .16: c.saveLayer(None, skia.Paint(Alphaf=float(np.clip(t / .16, 0, 1))))
        if i == 7: G_ = {**up9({k: v for k, v in G_.items()}, 26 + 2 * g), 'roll': 50.}
        tb(c, V, T, x, d, z, **G_, wind=.5); t < .16 and c.restore()
        if 0 <= t < .35:
            with big(c) as p: X, Y = V.at((x, 52), z); FX.star(p, X, Y, 24 * V.s, t / .25, FX.STAR, i + 1); FX.ring(p, *V.at((x, 1), z), 70 * V.s, t / .35, .2, SAND9)
    Z = sorted(range(n), key=lambda i: -np.sin(th + 2 * np.pi * i / 8)); m = (b % 2) / 2; w_ = ease(m * 2.6) if int(b / 2) % 2 == 0 else 1 - ease(m * 2.6); K = dict(K0, hip=(lerp(-5, 5, w_), 42), lean=lerp(-8, 8, w_), twist=lerp(-.9, .9, w_), nh=(lerp(-6, 20, w_), 97), fh=(lerp(4, 27, w_), 93), ang=lerp(146, 52, w_), nf=(-15, 0), ff=(16, 0))
    [one(i) for i in Z if np.sin(th + 2 * np.pi * i / 8) >= 0]; kn(c, V, T, 0, 1 if np.cos(th + np.pi * (n - 1) / 4) > 0 else -1, **K); [one(i) for i in Z if np.sin(th + 2 * np.pi * i / 8) < 0]; OA.shake(.8 * np.exp(-7 * m))
def apple(p, x, y, r, k=1., bite=0):
    p.c.save(); p.c.translate(float(x), float(y)); p.c.rotate(float(r)); p.c.scale(k, k); p.part(p.path([(0, 6), (5, 7.6), (8, 3), (6.6, -4), (2.4, -7.6), (0, -6.8), (-2.4, -7.6), (-6.6, -4), (-8, 3), (-5, 7.6)], 1), 'red', 2., .9); p.dot(-3.4, 2.6, 1.5, (255, 220, 210)); p.stroke([(0, 6), (1.2, 11)], 1.3, M['wood'][0]); p.part(p.path([(1, 9), (5, 12.6), (8, 10.4), (4, 8)], 1), 'green', .7, .3); bite and (p.fill(p.path([(9, 5), (4, 4), (3, 0), (5, -4), (10, -4)], 1), (255, 244, 206)), p.stroke([(4.4, 4.4), (3, 0), (5, -4)], .7, M['red'][0])); p.c.restore()
def apples(c, u, q, T):   # the same apple, five hundred times
    b = q / B_; i = min(3, int(b // 2)); f = b % 2; V = aim(10, 78, 2.5 + .03 * i, 138); town(c, V, T, 5); h = min(1., f / 1.); s = max(0, f - 1) * B_; X0 = (170, 118); E = ((16, 101), (4, 78), (26, 66), (-20, 41))[i]; PO = [dict(nh=(8, 44), fh=(-4, 42), mood='hm' if f < 1 else 'pain', head=0 if f < 1 else -12 * np.exp(-4 * s), look=(.2, 0)), dict(nh=(lerp(10, 27, ease(f / .9)), lerp(44, 82, ease(f / .9))), fh=(-4, 42), lean=5, mood='heave' if f < 1 else 'oops_', look=(.8, .5)), dict(nh=(lerp(12, 27, ease(f / .9)), lerp(44, 68, ease(f / .9))), fh=(lerp(8, 25, ease(f / .9)), lerp(44, 64, ease(f / .9))), lean=5 - 6 * np.exp(-5 * s) * (f > 1), mood='steady' if f < 1 else 'laugh9', look=(.8, .4)), dict(nh=(lerp(8, -23, ease(f / .7)), lerp(44, 41, ease(f / .7))), fh=(14, 44), twist=-.3, lean=-3, mood='smug', look=(-.5, .2), head=-3)][i]
    act(c, V, 'tobin', 6, 1, T, 0, **PO, nf=(-9, 0), ff=(9, 0)); b % 2 < .22 and i and OA.POST.update(white=.45 - 2 * (b % 2))
    with world(c, V, 6, -6) as p:
        x, y = lerp(X0[0], E[0], h), lerp(X0[1], E[1], h) + 34 * h * (1 - h)
        if f > 1 and i == 0: x, y = E[0] + 60 * s, E[1] + 90 * s - 280 * s * s
        if f > 1 and i == 1: x, y = E[0] - 190 * s, E[1] - 30 * s
        apple(p, x, y, 300 * f if i < 2 or f < 1 else 300, .72)
    with big(c) as p: i == 0 and f > 1 and FX.star(p, *V.at((20, 100)), 17 * V.s, s / .22, FX.STAR, 3)
# ---- moves five to ten, faster and faster
T5, T6, T7 = 2, 5, 8
def moves(c, u, q, T):   # a thrust: he bends back under it. A wide cut: down. An overhead cut: round it
    LIT[0] = 7; b = q / B_; a = [(b - t) * B_ for t in (T5, T6, T7)]; V = View(-22 + 10 * u, 12, 1.5 + .08 * np.sin(b * .8)); arena(c, V, T, 2., .35, 9.); xk = -98
    TH0 = dict(K0, hip=(-8, 41), lean=-4, twist=-1., nh=(-18, 60), fh=(6, 62), ang=-2, nf=(-16, 0), ff=(11, 0)); TH1 = dict(K0, hip=(14, 38), lean=17, twist=1., nh=(36, 63), fh=(-14, 54), ang=0, nf=(-22, 0), ff=(22, 0)); W0_ = dict(K0, hip=(-6, 42), lean=-3, twist=-1., nh=(-20, 64), fh=(-10, 62), ang=172); W1 = dict(K0, hip=(9, 40), lean=8, twist=1., nh=(34, 60), fh=(28, 56), ang=3, nf=(-18, 0), ff=(18, 0))
    KS = [(0, K0), (T5 - 1.1, TH0), (T5 - .25, TH0), (T5, TH1, 1), (T5 + .9, TH1), (T6 - .9, W0_), (T6 - .35, W0_), (T6, W1, 1), (T6 + .8, W1), (T7 - .8, KUP), (T7 - .25, KUP), (T7, KDN, 1), (T7 + .7, KLOW), (99, KLOW)]; f = lambda t: seq(KS, t / B_); kn(c, V, T, xk, **f(q), wind=.5)
    BB = dict(TRY, hip=(3, 33), lean=-62, head=18, nh=(-14, 34), fh=(-24, 22), ang=200, nf=(-10, 0), ff=(17, 0)); DU = dict(TRY, hip=(-2, 21), lean=36, head=-20, nh=(22, 30), fh=(14, 14), ang=20, nf=(-19, 0), ff=(15, 0)); SP = dict(TRY, hip=(-5, 43), lean=-9, twist=-1., nh=(-12, 58), fh=(18, 62), ang=140); ST = dict(TRY, hip=(8, 41), lean=14, twist=.9, nh=(32, 62), fh=(-14, 50), ang=14)
    PT = seq([(0, TRY), (T5 - .5, TRY), (T5 - .05, BB), (T5 + .8, BB), (T5 + 1.5, TRY), (T6 - .5, TRY), (T6 - .05, DU), (T6 + .6, DU), (T7 - .7, TRY), (T7 - .1, SP), (T7 + .9, SP), (T7 + 2., TRY), (T7 + 2.8, dict(TRY, nh=(20, 66), ang=72)), (99, dict(TRY, nh=(20, 66), ang=72))], b); x = 30 + 44 * ease((b - T7 + .8) / .7); tb(c, V, T, x, -1, 0, **PT, mood='wow' if T5 - .3 < b < T5 + 1 else 'steady' if b < T7 + 1 else 'cheek', look=(.7, .2) if not T5 - .3 < b < T5 + .9 else (.2, 1), wind=.7 * (abs(b - T5) < .8 or abs(b - T6) < .7))
    trail(c, V, xk, 1, f, q, T6 * B_); trail(c, V, xk, 1, f, q, T7 * B_); clash(c, V, -6, 2, a[2] - .1, 0, 18, 10, 2, 1); puff(c, V, 40, (a[0]) / .5, 15, 0, 2, .6); puff(c, V, 24, a[1] / .5, 17, 0, 3)
    with big(c) as p: 0 <= a[0] < .16 and FX.streaks(p, q, 0, 12, a=.7); 0 <= a[1] < .12 and FX.streaks(p, q, 0, 10, a=.6)
    OA.shake(OA.pulse(q, T5 * B_, 1.2, 8) + OA.pulse(q, T6 * B_, 1.2, 8) + OA.pulse(q, T7 * B_, 2.2, 7))
def slide(c, u, q, T):   # the ground breaks, and he is already between his legs and out behind
    LIT[0] = 10; s = 2 * B_; a = q - s; k = ease((a - .02) / .75); V = View(-10 - 26 * k, 12, 1.55 + .05 * u); arena(c, V, T, 1.8, .35, 9.); xk = -40; f = lambda t: {**cut9(t, s, .5), **(dict(nf=(-24, 0), ff=(26, 0), hip=(4, 40)) if t > s - .1 else {})}; b = q / B_
    with big(c) as p: a > 0 and FX.cracks(p, V, 72, min(1., a / .12) * 1., 74, 5, 0, 0, .5, (SAND9[0], (128, 78, 72), (206, 154, 110), (255, 232, 186)))
    tu = ease((b - 5.) / .6); K_ = f(q) if b < 5 else {**seq([(0, KLOW), (.5, K0), (9, K0)], q - 5 * B_)}; x = lerp(54, -112, k); d = -1
    sl = dict(hip=(0, 13), nf=(24, 3), ff=(30, 6), nh=(6, 40), fh=(-20, 8), lean=-38, head=18, ang=150)
    def me(): (tb(c, V, T, x, -1, -2, **seq([(0, TRY), (s - .2, TRY), (s + .08, sl), (s + .66, sl), (s + .95, KNEE), (9, KNEE)], q), mood='steady' if a < .7 else 'cheek', look=(.7, 0), wind=.8 * (0 < a < .7)) if b < 5 else tb(c, V, T, x, lerp(-1, 1, 1), -2, **seq([(0, KNEE), (.35, dict(TRY, nh=(16, 62), ang=82)), (9, dict(TRY, nh=(16, 62), ang=82))], q - 5 * B_), mood='cheek'))
    X = V.at((xk, 0))[0]; kn(c, V, T, xk, 1 if b < 5.3 else -1, **K_, wind=.6); me(); trail(c, V, xk, 1, f, q, s); clash(c, V, 72, 4, a, 0, 34, 18, 4, 1)
    with big(c) as p: a >= 0 and FX.chunks(p, V, 72, 4, a, 12, 6, 1., 5., (SAND9[0], (150, 96, 80), (222, 172, 124)), dust=0)
    [puff(c, V, lerp(54, -112, ease((t_) / .75)) + 16, (a - t_ - .05) / .45, 15, -4, i, .5) for i, t_ in enumerate((.15, .28, .40, .52))]; OA.shake(OA.pulse(q, s, 4.4, 4)); 0 <= a < .3 and OA.big_hit('press', a, *V.at((72, 10)))
# ---- he knows the day by heart
def cup9(p, x, y, r): p.c.save(); p.c.translate(float(x), float(y)); p.c.rotate(float(r)); p.part(p.path([(-5, 6), (5, 6), (4, -6), (-4, -6)], 0), 'must', 1.3, .6); p.stroke([(5, 3.6), (8.6, 2), (8, -2), (4.4, -3)], 1.3, M['must'][0]); p.stroke([(-4.6, 4), (4.6, 4)], .8, M['cream'][2]); p.c.restore()
def cupfall(c, u, q, T):   # a cup falls off a table, into his hand. He doesn't look
    b = q / B_ * .8; V = aim(10, 52, 2.5 + .05 * u, 138); town(c, V, T, 4.5); act(c, V, 'baker', 96, 1 if b < 2.4 else -1, T, 12, nh=(14, 52), fh=(-12, 52) if b < .8 else (4, 44), mood='calm' if b < 2.4 else 'wow', lean=3)
    with world(c, V, 74, 6) as p: p.part(p.path([(-30, 46), (34, 46), (34, 41), (-30, 41)]), 'wood', 1.6, .7); [p.part(p.path([(a, 41), (a + 4, 41), (a + 4, 0), (a, 0)]), 'wood', 1.2, .6) for a in (-26, 26)]; cup9(p, 6, 52, 0); cup9(p, 18, 52, 0)
    x = -58 + 62 * b * .62; x = min(x, 60); t = max(0, q - B_); gy = 52 - 280 * t * t; tc = np.sqrt((52 - 27) / 280); cx = 43 - 24 * min(t, tc); W = legs(x + 58) if x < 60 else dict(hip=(0, 44)); k = ease((t - tc + .2) / .18); hx2, hy2 = 43 - 24 * tc, 27
    up = ease((t - tc - .15) / .4); act(c, V, 'tobin', -4 + 26 * u, 1, T, -4, **legs(26 * u), lean=3 + 12 * k * (1 - up), nh=(10, 46), fh=(lerp(0, (hx2 - (-4 + 26 * u)) / .97, k), lerp(42, hy2 / .97, k) + 26 * up), mood='calm' if up < .5 else 'smug', look=(-.5, .2), head=-4)
    with world(c, V, 0, -6) as p: cup9(p, cx, gy if t < tc else hy2 + 2 + 25 * up, -70 * min(1, t / .1) + (70 * ease((t - tc) / .2) if t > tc else 0) - 0) if b > .8 else cup9(p, 43, 52, 0)
def child(c, u, q, T):   # a cart horse. A child looks at a butterfly. He has already moved her
    b = q / B_; V = View(6, 2, 1.42 + .05 * u); town(c, V, T, 1.5); g = ease((b - 2.2) / 1.3)
    hh = 24 * np.sin(np.pi * g); zc = lerp(44, -26, g); cx_ = lerp(36, 6, g)
    with world(c, V, cx_ + 4 + 8 * np.sin(q * 3), zc) as p: bx, by = 20, 84 + 6 * np.sin(q * 5); [p.fill(p.path([(bx, by), (bx + e * 6 * abs(np.sin(q * 22)), by + 6), (bx + e * 5 * abs(np.sin(q * 22)), by - 4)], 1), (255, 210, 90)) for e in (-1, 1)]
    if b > 2.: xh = lerp(-420, 420, (q - 2.0 * B_) / (4.2 * B_)); SR.GALLOP[0] = 1; SR.horse(c, V, xh, T, xh / SR.GSTEP, 40, 'bay', 'dark', 'brick', 'must', 1); SR.GALLOP[0] = 0; [puff(c, V, xh - 60 - 30 * i, .3 + .2 * i, 24, 38, i, -.5) for i in range(3)]
    if b < 1.98: act(c, V, 'tobin', lerp(-170, cx_ - 30, ease(b / 2)), 1, T, zc, **legs(176 * ease(b / 2)), lean=17, nh=(22, 62), fh=(-8, 50), mood='steady', wind=.7)
    else: act(c, V, 'tobin', cx_ - 30, 1, T, zc, **(legs(60 * g) if 0 < g < 1 else dict(hip=(0, 43), nf=(-10, 0), ff=(10, 0))), lean=6, nh=(22, 52 + .3 * hh), fh=(25, 44 + .3 * hh), mood='steady' if b < 4.4 else 'soft_', look=(.7, -.5), head=5)
    act(c, V, 'girl', cx_, 1, T, zc - 2, **up9(dict(hip=(0, 43), nf=(-5, 4 * (0 < g < 1)), ff=(6, 2 * (0 < g < 1)), nh=(20, 84 + 3 * np.sin(q * 6)), fh=(6, 46)), hh), mood='joy' if b < 2.6 or b > 4.6 else 'wow', look=(.6, .9) if b < 2.3 else (-.3, .8), head=-8)
    with big(c) as p: 2.4 < b < 5.4 and FX.streaks(p, q, 0, 7, a=.35)
def hat9(p, x, y, r, k=1.): p.c.save(); p.c.translate(float(x), float(y)); p.c.rotate(float(r)); p.c.scale(k, k); p.part(p.path([(-17, 0), (-8, 2), (-7, 11), (0, 13), (7, 11), (8, 2), (17, 0), (8, -2.4), (-8, -2.4)], 1), 'straw', 1.6, .7); p.stroke([(-7.6, 3), (7.6, 3)], 2.2, M['red'][1]); p.c.restore()
def hatman(c, u, q, T):   # the wind comes, and he hands a man his hat before it can take it
    b = q / B_; V = aim(6, 66, 2.05 + .07 * u, 138); town(c, V, T, 3.); gst = np.sin(np.pi * np.clip((b - 2.6) / 2.4, 0, 1)); g = ease((b - 1.2) / .7); pt = ease((b - 2.0) / .6); act(c, V, 'mason', 46, -1, T, 4, nh=(lerp(12, 14, pt), lerp(48, 88, pt) if b > 2. else 48), fh=(2, 43), lean=-4 + 7 * gst, mood='calm' if b < 1.6 else 'wow' if b < 4.2 else 'joy', look=(.7, 0), head=-5, wind=1.4 * gst)
    x = lerp(-120, -16, ease(b / 1.6)); act(c, V, 'tobin', x if b < 4.6 else -16, 1, T, 0, **(legs(x + 120) if b < 1.6 else dict(hip=(0, 44), nf=(-9, 0), ff=(9, 0))), lean=3 - 3 * gst, nh=(lerp(10, 38, g) * (1 - ease((b - 2.3) / .5)) + 10 * ease((b - 2.3) / .5), lerp(48, 74, g) * (1 - ease((b - 2.3) / .5)) + 46 * ease((b - 2.3) / .5)), fh=(-4, 43), mood='soft_' if b < 4 else 'cheek', look=(.7, .3), wind=1.4 * gst, head=-3)
    with world(c, V, 0, -4) as p: hat9(p, *((x + 41, 52 + 26 * g, 8) if b < 2.3 else (46 - 2, lerp(78, 93, pt), 4 * (1 - pt))), .95)
    with big(c) as p: gst > .05 and ([p.dot((70 * i + 620 * (b - 2.6)) % 560 - 40, 60 + 23 * i % 150 + 10 * np.sin(q * 6 + i), 2.2, ((150, 190, 90), (230, 180, 70))[i % 2], gst) for i in range(9)], FX.streaks(p, q, 0, 6, a=.3 * gst))
def catches(c, u, q, T):   # morning two hundred and something: both boots in one hand, before she has finished throwing
    b = q / B_; V = View(-10, 24, 1.72 + .06 * u); loft(c, V, T, 1.2); straw(c, V, BED - 20, 70, 13, 14, 2); thr = seq(THR7, q); hatch(c, V, T, hip=(0, 45), nh=(thr['nh'][0], thr['nh'][1] - 33), fh=(thr['fh'][0], thr['fh'][1] - 33), lean=thr['lean'], mood='joy' if q < .5 else 'wow', look=(.7, -.1)); k = ease((q - .14) / .14); act(c, V, 'tobin', -34, 1, T, 0, hip=(0, 45), nf=(-9, 0), ff=(8, 0), nh=(lerp(10, 25, k), lerp(46, 76, k)), fh=(-10, 46), lean=-3, mood='cheek' if q > .5 else 'smug', look=(.5, .2), head=-4)
    with world(c, V, 0, -4) as p:
        f = float(np.clip(q / .27, 0, 1)); s = max(0, q - .27); w = 50 * np.exp(-3 * s) * np.cos(9 * s); hx2, hy2 = -34 + 25 * .97, 76 * .97; A1, A2 = (lerp(30, hx2 - 3, f), lerp(66, hy2 - 9, f) + 18 * f * (1 - f), -20 * f + w * .5), (lerp(38, hx2 + 8, f), lerp(60, hy2 - 13, f) + 12 * f * (1 - f), 20 * f + w); pair9(p, A1, A2, .9, 4)
RA = (1.5, 3.5, 5.5, 7.5); HB = 10.
def touch(c, u, q, T):   # he comes from far away, under one cut, round one, over one. On the last beat of the chorus his blade arrives
    LIT[0] = 10; b = q / B_; xt = float(np.interp(b, (0, 1.2, 2.4, 3.6, 5., 6.4, 7.6, 9.2, HB, 99), (250, 180, 150, 132, 110, 92, 86, 84, 44, 44))); V = View(lerp(40, -18, ease(b / 8)), 12, 1.12 + .56 * ease((b - 3) / 7)); arena(c, V, T, 2., .7, 9.); xk = -66 + 40 * ease(b / 7) - 40
    W0_ = dict(K0, hip=(-6, 42), lean=-3, twist=-1., nh=(-20, 64), fh=(-10, 62), ang=172); W1 = dict(K0, hip=(9, 40), lean=8, twist=1., nh=(34, 60), fh=(28, 56), ang=3, nf=(-18, 0), ff=(18, 0)); R0 = dict(K0, hip=(-4, 40), lean=8, twist=-1., nh=(-14, 40), fh=(-6, 44), ang=-172); R1 = dict(K0, hip=(8, 42), lean=-4, twist=1., nh=(30, 84), fh=(24, 78), ang=48, nf=(-16, 0), ff=(18, 0))
    KS = [(0, KUP), (RA[0] - .3, KUP), (RA[0], KDN, 1), (RA[0] + .6, KLOW), (RA[1] - .7, W0_), (RA[1] - .3, W0_), (RA[1], W1, 1), (RA[1] + .5, W1), (RA[2] - .7, R0), (RA[2] - .25, R0), (RA[2], R1, 1), (RA[2] + .5, R1), (RA[3] - .6, KUP), (RA[3] - .25, KUP), (RA[3], KDN, 1), (99, KLOW)]; f = lambda t: seq(KS, t / B_); kn(c, V, T, xk, **f(q), wind=.5)
    RN = lambda: {**legs(250 - xt), 'lean': 20, 'nh': (-12, 48), 'fh': (16, 58), 'ang': 190}; DU = dict(TRY, hip=(0, 22), lean=38, head=-20, nh=(-16, 30), fh=(20, 22), ang=186, nf=(-20, 0), ff=(18, 0)); SP = dict(TRY, hip=(-4, 43), lean=-14, twist=-1., nh=(-12, 58), fh=(18, 62), ang=150); HO = up9(dict(TRY, hip=(0, 42), lean=14, nh=(-10, 66), fh=(22, 66), ang=170, nf=(-2, 18), ff=(16, 24)), 30); LO = dict(TRY, hip=(-12, 36), lean=-4, twist=-1., nh=(-20, 48), fh=(22, 60), ang=176, nf=(-20, 0), ff=(14, 0)); CU = dict(TRY, hip=(10, 38), lean=16, twist=1., nh=(35, 60), fh=(-16, 50), ang=14, nf=(-20, 0), ff=(20, 0))
    p = RN() if b < .9 else seq([(0, {**SP}), (RA[0] - .2, SP), (RA[0] + .5, SP), (RA[1] - .5, TRY), (RA[1] - .1, DU), (RA[1] + .5, DU), (RA[2] - .5, TRY), (RA[2] - .05, HO), (RA[2] + .35, HO), (RA[2] + 1., TRY), (RA[3] - .2, SP), (RA[3] + .5, SP), (HB - .8, LO), (HB - .3, LO), (HB, CU, 1), (99, CU)], b)
    tb(c, V, T, xt, -1, 0, **p, mood='steady' if b < HB - 1 else 'heave', look=(.8, .1), wind=.8); [trail(c, V, xk, 1, f, q, r * B_, 8) for r in RA]; clash(c, V, xk + 122, 2, (b - RA[0]) * B_ - .08, 0, 15, 8, 2, 1); clash(c, V, xk + 122, 2, (b - RA[3]) * B_ - .08, 0, 15, 8, 3, 1); [puff(c, V, xt + 12, (b - r) * B_ / .5, 14, 0, i, .5) for i, r in enumerate(RA)]
    with big(c) as p_: b < 1.2 and FX.streaks(p_, q, 0, 8, a=.5); HB - .35 < b and FX.smear(p_, [V.at((xt - (35 + 50 * np.cos(np.radians(z))) * .97, (60 + 50 * np.sin(np.radians(z))) * .97)) for z in np.linspace(14, 14 + 150 * (1 - ease((b - HB) / .3)), 8)], [V.at((xt - (35 + 25 * np.cos(np.radians(z))) * .97, (60 + 25 * np.sin(np.radians(z))) * .97)) for z in np.linspace(14, 14 + 150 * (1 - ease((b - HB) / .3)), 8)], (SAND9[1], SAND9[2], (255, 244, 210), (255, 255, 250)), .9)
    OA.shake(sum(OA.pulse(q, r * B_, 1.3, 8) for r in RA))
# ---- death 400: the first touch. No music
def scratch(c, u, q, T):   # a tiny sound
    k = ease((q - .05) / .22); V = View(0, 0, 1); c.clear(C4(M['night'][1]))
    with big(c) as p:
        q_ = p.path([(40, -60), (300, -40), (400, 60), (372, 190), (290, 330), (40, 330)], 1); p.part(p.path([(-60, -60), (540, -60), (540, 330), (-60, 330)]), 'raven', 1, .2); p.part(q_, 'night', 20, 3.); p.stroke([(300, -40), (344, 110), (262, 330)], 2.6, M['night'][3]); [p.stroke([(a, b), (a + 34 * e, b + 20 * e)], .9, M['night'][3], .55) for a, b, e in ((96, 60, 1), (130, 214, .7), (210, 30, .6), (66, 150, .5))]; p.glow(190, 100, 200, (110, 130, 190), .18)
        a, b_ = v2(150, 146), v2(236, 104); e = a + (b_ - a) * k; p.stroke([a + (0, 1.6), e + (0, 1.6)], 3.2, (4, 5, 10)); p.stroke([a, e], 1.7, (240, 246, 255)); L = e + v2(6, -3); S = max(0, q - .25); bl = v2(lerp(0, 210, ease(S / .5)), lerp(0, -70, ease(S / .5))); p.c.save(); p.c.translate(*map(float, L + bl)); p.c.rotate(206 - 0); p.c.scale(-7.5, 7.5); p.c.rotate(180); p.c.translate(-50.6, -.6); S < .6 and crooked(AN.Pen(p.c, -1, .3)); p.c.restore()
        k > 0 and q < .5 and FX.sparks(p, *e, 46, q / .5, 9, 3); [p.dot(e[0] + 30 * g * t_ * 2, e[1] + 30 * t_ + 150 * t_ * t_ + 9 * g, .9, (180, 190, 220), 1) for g in (-.6, .1, .7) for t_ in (max(0, q - .2),) if 0 < t_ < 1.2]
    OA.CAM['float_'] = .4
def bothlook(c, u, q, T):   # both of them stop and look at it
    LIT[0] = 10; V = aim(-6, 88, 2.3 + .16 * u, 130); arena(c, V, T, 5, .0, 9.); kn(c, V, T, -46, 1, 2, nh=(-10, 46), fh=(lerp(14, 12, u), lerp(46, 62, ease((q - 1.0) / .5))), ang=-120, head=19 * ease(q / .5), lean=4, wind=.08); tb(c, V, T, 50, -1, 0, nh=(20, 50), fh=(12, 46), ang=14, lean=5, head=3, mood='wow', look=(.8, .05) if q < 1.3 else (.7, .8))
    with world(c, V, -46, 0) as p: p.stroke([(9, 84), (16.5, 89)], .9, (240, 246, 255))
    sun_side(c, .08)
# ---- move eleven. And now he has time to look round for once
def eleven(c, u, q, T):
    LIT[0] = 11; V = View(-24, 12, 1.46 + .05 * u); arena(c, V, T, 2., .1, 9.); ss = (.7, 1.75); W0_ = dict(K0, hip=(-6, 42), lean=-3, twist=-1., nh=(-20, 64), fh=(-10, 62), ang=172); W1 = dict(K0, hip=(9, 40), lean=8, twist=1., nh=(34, 66), fh=(28, 60), ang=6, nf=(-18, 0), ff=(18, 0)); f = lambda t: seq([(0, KUP), (ss[0] - .1, KUP), (ss[0], KDN, 1), (ss[0] + .3, KLOW), (ss[1] - .35, W0_), (ss[1] - .12, W0_), (ss[1], W1, 1), (ss[1] + .36, W1), (ss[1] + .62, K0), (99, K0)], t); kn(c, V, T, -100, **f(q), wind=.5)
    SP = dict(TRY, hip=(-5, 43), lean=-12, twist=-1., nh=(-8, 52), fh=(14, 50), ang=130); DU = dict(TRY, hip=(0, 27), lean=24, head=-10, nh=(20, 34), ang=30, nf=(-17, 0), ff=(15, 0)); p = seq([(0, TRY), (ss[0] - .2, TRY), (ss[0], SP), (ss[0] + .35, SP), (ss[1] - .25, TRY), (ss[1] - .02, DU), (ss[1] + .35, DU), (ss[1] + .7, TRY), (99, TRY)], q); tb(c, V, T, 34, -1, 0, **p, mood='calm' if q < ss[1] + .5 else 'hm', look=(.7, .2) if q < ss[0] else (-.9, .2), wind=.4); [trail(c, V, -100, 1, f, q, s) for s in ss]; clash(c, V, 20, 2, q - ss[0] - .08, 0, 14, 7, 2, 1); OA.shake(OA.pulse(q, ss[0], 1.4, 8))
def men(c, u, q, T):   # the men at the gate are getting up again
    V = View(GW + 14 + 12 * u, 10, 1.5); arena(c, V, T, 1.4, .05, 9.); [(lambda k: act(c, V, w, GW + x, d, T + i, z, **(seq([(0, dict(KNEE, lean=24, nh=(18, 14), fh=(10, 12), head=12)), (1, dict(hip=(0, 43), nf=(-9, 0), ff=(9, 0), nh=(14, 46), fh=(4, 62) if i % 2 else (-4, 42), lean=-3, head=8 * np.sin(q * 9) * (i == 1)))], k)), **dict(prop=None, ang=None) if 0 else {}))(float(np.clip((q - t0) / .7, 0.001, .999))) for i, (w, x, z, d, t0) in enumerate((('k_baker', -58, 70, 1, .2), ('k_miller', 84, 76, -1, -.9), ('k_lad', 134, 10, -1, .9), ('k_mason', -12, 16, 1, .5), ('k_dyer', -104, 8, 1, -1.)))]
    with world(c, V, GW + 30, -12) as p: [p.part(p.path([(a, 0), (a + 30, 1), (a + 29, 5), (a + 2, 5)]), 'wood', 1.2, .5) for a in (-120, 10, 64)]
    sun_side(c)
PX = 176.
def great(c, V, T, a, r0=0, r1=176, at=None, spin=0., z=44):   # the great banner pole, half as tall again as anybody thinks; r0..r1 = the piece that is drawn
    with world(c, V, PX if at is None else at[0], z) as p:
        at and p.c.translate(0, at[1]); p.c.rotate(a + spin); p.c.scale(1.5, 1.5); at and p.c.translate(0, -(r0 + r1) / 2); w = lambda y: 3 * np.sin(T * 4 + y * .05); p.part(p.path([(-3, r0), (3, r0 + 3 * (r0 > 0)), (2.4, r1), (-2.4, r1 - 3 * (r1 < 176))]), 'wood', 1.6, .6)
        if r1 == 176: p.part(p.path([(-30, 168), (30, 168), (30 + w(90), 104), (w(70), 90), (-30 + w(90), 104)]), 'red', 4, .8); p.part(p.path([(-33, 166), (33, 166), (33, 171), (-33, 171)]), 'gold', 1.2, .5); p.fill(p.path([(-13, 120), (-8, 142), (0, 149), (8, 142), (13, 120)], 1), M['gold'][3]); p.dot(0, 117, 3.4, M['gold'][3])
def behind(c, u, q, T):   # and behind Elin a banner pole is falling
    V = View(118, 44 + 10 * u, 1.0 + .05 * u); arena(c, V, T, 2., .05, 9.); great(c, V, T, 4 + 17 * u ** 2.2); act(c, V, 'elin', 104, -1, T, 10, nh=(13, 72), fh=(9, 70), lean=5, mood='dread9', look=(.8, 0)); OA.shake(.5 * u)
def turns(c, u, q, T):   # the Knight turns round, and leaves him standing there
    LIT[0] = 11; V = aim(-34 + 40 * ease((q - .55) / .6), 84, 2.2, 130); arena(c, V, T, 4, .0, 9.); k = ease((q - .35) / .3); r = max(0, q - .6); kn(c, V, T, -60 + 260 * r * r + 60 * r, 1, 0, **({**strides(260 * r * r + 60 * r + 1), 'lean': 17, 'nh': (-14, 52), 'ang': -150, 'fh': (22, 62)} if r > 0 else dict(head=-16 * k, lean=2, nh=(8, 56), ang=-118)), wind=.2 + 1.2 * (r > 0)); tb(c, V, T, 30, -1, -26, mood='wow' if q > .5 else 'hm', look=(.7, .4) if q < .7 else (-.6, .4), lean=-5 * k)
CP = 1.05
def cuts(c, u, q, T):   # he lifts his sword over her, as on the first day. And cuts the pole in two
    a = q - CP; V = View(74, 40, 1.08 + .08 * ease(q / CP)); arena(c, V, T, 2.4, .05, 9.); xk = -2; an = lerp(21, 32, min(1, (q / CP)) ** 1.8)
    KR = dict(RAISE[2][1], ang=128, nh=(0, 99)); KC = dict(RAISE[3][1], nh=(30, 82), fh=(34, 76), ang=4, lean=8, hip=(4, 42)); f = lambda t: seq([(0, dict(K0, lean=12)), (.4, KR), (CP - .12, KR), (CP, KC, 1), (CP + .5, KC), (CP + 1.1, K0), (99, K0)], t); X = xk - 40 * (1 - ease(q / .4))
    if a < 0: great(c, V, T, an)
    else:   # the lower half falls back where it came from, the upper one flies away behind her
        great(c, V, T, max(-88., an - 50 * a - 190 * a * a), 0, 87); tl = .92; t = min(a, tl); g9 = 1 - np.exp(-5 * max(0, a - tl)); great(c, V, T, an - 122 * t / tl, 87, 176, (PX - 104 + 205 * t + 22 * g9, max(6., 168 + 75 * t - 280 * t * t)), z=52); [puff(c, V, PX + 96 + 46 * e, (a - tl) / .7, 40, 40, 3 + e, .2) for e in (-1, 0, 1)]
    act(c, V, 'elin', 104, 1, T, 6, hip=(0, 44), nh=(13, 62 + 2 * np.sin(q * 6)), fh=(8, 58), lean=7, head=5 if a < 1. else -3, mood='hm' if q < CP + .5 else 'calm', look=(.8, -.1) if a < 1. else (.9, .2)); kn(c, V, T, X, 1, 2, **f(q), wind=.9 * np.exp(-2 * q) + .5 * (0 < a < .4)); trail(c, V, X, 1, f, q, CP, 9, .011, .9, 0); clash(c, V, 106, 116, a, 30, 22, 14, 6); OA.shake(OA.pulse(q, CP, 2., 7) + OA.pulse(q, CP + .92, 1.6, 7)); 0 <= a < .25 and OA.big_hit('focus', a, *V.at((106, 116)))
def monster(c, u, q, T):   # TOBIN (telling): Six hundred times I'd thought he was a monster. His sword sinks by itself
    V = aim(12, 84, 4.2 + .35 * ease(u), 120); arena(c, View(40, 16, 1.25), T, 8, .0, 9.); k = ease((q - .5) / 1.3); act(c, View(40, 16, 1.25), 'corvin', 150, 1, T, 60, AN.DAY, .4, nh=(-6, 51), ang=-132, wind=.3, head=5); tb(c, V, T, 4, 1, 0, nh=(17, lerp(56, 44, k)), fh=(8, 46), ang=lerp(40, -50, k), lean=2 + 3 * k, mood='wow' if q < 1.3 else 'ache', look=(.9, .2) if q < 2.2 else (.5, -.5), head=5 * ease((q - 2.) / .6)); sun_side(c, .07)
# ---- the clock: seconds, or ('b', beats of the song)
b9 = lambda n: ('b', n)
from part2 import late
S3 = [('nail0', .92, nail(0)), ('b51', .42, ring(51, 1., .42)), ('nail1', .86, nail(1)), ('b52', .42, ring(52, 1., .42)), ('nail2', 1.0, nail(2)), ('b53', .55, ring(53, 1., .55)), ('turn60', 2.1, turn60), ('cheers', 1.35, cheers), ('chain', 1.9, chain), ('two', D3[0] - 1.9 + .30 + .62 + .15, two), ('b61', .9, ring(61)), ('six7', 1.75, late('six7')), ('b67', .9, ring(67)),
      ('hacks', 2.0, hacks), ('tight', D3[1] + .65, tight), ('askg', D3[2] + .5, askg), ('isweep', D3[3] + .85, isweep), ('oneline', 2.5, oneline), ('copies', 2.95, copies), ('huss9', 1.9, late('huss9')),
      ('lines9', b9(8), lines9), ('kick3', b9(8), kick3), ('low0', b9(2), low9(0)), ('b98', b9(1), ring(98, 1., .4)), ('low1', b9(2), low9(1)), ('b99', b9(1), ring(99, 1., .4)), ('low2', b9(2), low9(2)), ('b100', b9(1), ring(100, 1., .4)), ('low3', b9(5), low9(3)), ('dancers', b9(6), dancers), ('acro', b9(6), acro), ('smith9', b9(6), smith9), ('b186', b9(2), ring(186)), ('circle', b9(14), circle), ('moves', b9(12), moves), ('b289', b9(2), ring(289)), ('child', b9(6), child), ('hatman', b9(6), hatman), ('slide', b9(8), slide), ('catches', b9(4), catches), ('touch', b9(10), touch),
      ('scratch', 1.35, scratch), ('bothlook', 2.2, bothlook), ('b400', 1.25, ring(400)), ('eleven', 2.75, eleven), ('men', 2.0, men), ('behind', 1.5, behind), ('turns', 1.25, turns), ('cuts', 2.5, cuts), ('monster', D3[4] + .8, monster), ('b600', 1.7, ring(600, 1., 1.7))]
NM3 = [s[0] for s in S3]; n_song = sum(s[1][1] for s in S3 if isinstance(s[1], tuple)); T3, bt = [0.], 0
for _, l, _f in S3:
    if isinstance(l, tuple): T3.append(T3[-1] + BE[bt + l[1]] - BE[bt]); bt += l[1]
    else: T3.append(T3[-1] + l)
T3 = np.array(T3); LEN3 = float(T3[-1]); st3 = lambda n: float(T3[NM3.index(n)]); n3 = lambda n: float(T3[NM3.index(n) + 1] - T3[NM3.index(n)]); SONG0 = st3('lines9')
SAY3 = [(st3('chain') + .15, 0), (st3('tight') + .3, 1), (st3('askg') + .25, 2), (st3('isweep') + .3, 3), (st3('monster') + .55, 4)]; AT3 = {i: t for t, i in SAY3}; part1.KEYW.update({'twelve', 'next', 'tight', 'fight', 'sweep', 'monster'})
def final3(T):
    i = min(len(S3) - 1, int(np.searchsorted(T3, T + 1e-6, 'right') - 1)); NM.NOW[0] = None; o = OA.shot(S3[i][2], T - T3[i], n3(NM3[i]), T, T, i)
    for t, j in SAY3:
        if t <= T < t + D3[j] + .25:
            P_ = LN3[j]['text'].split('|'); n = np.cumsum([len(p) for p in P_]) / sum(map(len, P_)) * D3[j]; i_ = min(len(P_) - 1, int(np.searchsorted(n, T - t, 'right'))); t_ = n[i_ - 1] if i_ else 0; S = AN.surface(); c = S.getCanvas(); c.drawImage(skia.Image.fromarray(np.dstack([o, np.full(o.shape[:2], 255, np.uint8)]), colorType=skia.kRGBA_8888_ColorType), 0, 0); cap9(c, P_[i_].strip(), INK9[LN3[j]['who']], T - t - t_, n[i_] - t_); o = np.asarray(S.toarray())[..., 2::-1].copy()
    return o
def check3(): a = sorted(SAY3); bad = [(x, y) for (t, x), (u, y) in zip(a, a[1:]) if t + D3[x] > u - .1]; ok = n_song == len(BE) - 1; print('ok' if ok and not bad else ('voices overlap', bad, 'song beats', n_song, 'of', len(BE) - 1), round(LEN3, 2), 's'); print([(n, round(float(t), 2)) for n, t in zip(NM3, T3)]); return bool(bad) or not ok
def bloody():
    import gore9; L = dict((s[0], s[1]) for s in S3); a = D3[0] + .30 - (st3('two') - AT3[0]); Lw = {f'low{i}': [(B_, 42, 34, (1, -1, 1)[i], 1.2)] for i in range(3)}; ground = lambda *X: [(-3., x, 0, 1, k) for x, k in X]
    gore9.dress(S3, {'nail0': [(.42, 34, 84, 1, .7)], 'nail1': [(.42, 34, 64, 1, .9)] + ground((40, .8)), 'nail2': [(.42, 34, 44, 1, 1.3), (.88, .55, .5, 1, 1, 'splash')] + ground((40, 1.)), 'two': [(a, 20, 66, 1, 2., 'kill'), (L['two'] - .1, .6, .5, 1, 1, 'splash')], **Lw, 'circle': ground((-90, .7), (60, .9)), 'touch': ground((-120, .9), (90, .7)), 'bothlook': ground((-60, .8))},
                {'nail1': {'tobin': .5}, 'nail2': {'tobin': .95}, 'circle': {'tobin': .3}, 'moves': {'tobin': .5}, 'slide': {'tobin': .7}, 'touch': {'tobin': .8}, 'bothlook': {'tobin': .8}, 'eleven': {'tobin': .5}, **{f'low{i}': {'@great': (B_, .7)} for i in range(3)}},
                {'two': [(a, 'tobin', 'near', -1, dict(v=(150, 250, -760), grip=crooked))]}, {'two': [(a - .62, a - .16, 'tobin')]}); import faces9; faces9.hero(S3, '3')
if __name__ == '__main__':
    bloody()
    k, A9 = sys.argv[1], sys.argv[2:]
    if k == 'check': sys.exit(check3())
    if k == 'still': Image.fromarray(final3(float(A9[0]))).save(A9[1])
    if k == 'sheet':
        W9 = A9[1:] or NM3; U = (.06, .24, .42, .60, .78, .96); o = Image.new('RGB', (480 * len(U), 270 * len(W9))); [o.paste(Image.fromarray(final3(st3(n) + n3(n) * u)).resize((480, 270), Image.LANCZOS), (480 * j, 270 * i)) for i, n in enumerate(W9) for j, u in enumerate(U)]; o.save(A9[0])
    if k == 'part': OA.LEN, OA.final = LEN3, final3; OA.part(int(A9[0]), A9[1], int(A9[2]) if len(A9) > 2 else 4)
    if k == 'mix': sys.path.insert(0, D9); import part3_score; part3_score.mix(A9[0], sys.modules['__main__'])
