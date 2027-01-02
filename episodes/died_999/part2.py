# Section 2 of SCRIPT.md, "Everything except fighting": deaths 3, 7, 12, 19, 26, 33, 41, then the fiftieth morning. Places, people, bell: part1.py.
#   python3 part2.py check | still T out.png | sheet out.png [shot ...] | part k out.mp4 [n] | mix out.wav
from functools import lru_cache
import part1
from part1 import *
import wave   # after the star: one of its names is wave too
LN2 = json.load(open(f'{D9}/lines2.json')); _d2 = f'{D9}/voice2/dur.json'; REC2 = os.path.exists(_d2); D2 = json.load(open(_d2)) if REC2 else [round(.15 + .38 * len(l['text'].replace('|', ' ').split()), 2) for l in LN2]
@lru_cache(None)
def _wav2(i): w = wave.open(f'{D9}/voice2/{i:02d}.wav'); a = np.abs(np.frombuffer(w.readframes(w.getnframes()), np.int16)).astype(float); return a, w.getframerate(), a.max()
def says(i, T):   # is the mouth open that says line i
    t = T - AT_[i]
    if not 0 <= t < D2[i]: return False
    if not REC2: return t * 7 % 1 < .6
    a, sr, mx = _wav2(i); z = a[max(0, int((t - .03) * sr)):int((t + .05) * sr) + 1]; return len(z) > 0 and z.mean() / mx / .30 > .16
SR.STEED['tobin'] = ('bay', 'dark', 'must')
AN.MOOD.update(peep=(1.3, -.9, 1.5, 'line'), smug=(.5, -.3, .9, 'grin', 'flush'), flat_=(.52, -.5, .1, 'line'), flat_t=(.52, -.5, .2, 'small'), soft_=(.8, -.6, .6, 'smile'), soft_t=(.8, -.6, .6, 'small'), ha=(0, -.7, 1.3, 'open', 'flush'), heave=(.3, 1.2, -.6, 'clench', 'sweat'))
DAWN = (((120, 140, 220), .16), ((40, 40, 110), .22), ((16, 14, 60), .34)); SHADE = (((20, 16, 50), .20), ((20, 14, 50), .34), ((10, 6, 34), .5))
def ring(n, z=1., l=.8):   # the bell between two deaths. Every time a little nearer, every time the crack is a little longer
    a, b = .08 + .0032 * (n - 8), .08 + .0032 * n; f = toll(n, max(.06, a), b, l)
    def g(c, u, q, T): c.save(); c.translate(960, 560); c.scale(z, z); c.translate(-960, -560); f(c, u, q, T); c.restore()
    g.__name__ = f.__name__; return g
def sunk(c, V, x, z, y, dy, f):   # f is drawn dy units lower and only what is above height y is seen: somebody in a barrel, a pit, a hatch
    c.save(); Y = V.at((x, y), z)[1]; c.clipRect(skia.Rect.MakeLTRB(-300, -900, 2300, Y * 4)); c.translate(0, dy * V.s * PL.kz(z) * 4); f(); c.restore()
# ---- 3: the barrel
BX = 34.
def barrel(c, V, x, z=0., back=0):
    with world(c, V, x, z) as p:
        E = lambda y, r: [(r * np.cos(a), y + .2 * r * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 26)[:-1]]
        if back: p.part(p.path(E(58, 23), 1), 'wood', 2, .8); p.fill(p.path(E(57, 20.6), 1), (30, 14, 22)); return
        q = p.path([(-23, 58), (-28, 30), (-23, 0), (-12, -3.6), (0, -4.6), (12, -3.6), (23, 0), (28, 30), (23, 58), (12, 54.4), (0, 53.4), (-12, 54.4)], 0); p.part(q, 'wood', 7, 1.3); p.clip(q); [p.stroke([(a, 60), (a * 1.25, 30), (a, -6)], .8, M['wood'][0], .8) for a in (-15, -6, 4, 13)]; [p.stroke([(-32, y + 3), (-14, y), (0, y - 1), (14, y), (32, y + 3)], 4.6, M['iron'][0]) or p.stroke([(-32, y + 3), (-14, y), (0, y - 1), (14, y), (32, y + 3)], 3., (96, 92, 120)) for y in (44, 8)]; p.c.restore()
def lid(p, x, y, r=0., k=1.): p.c.save(); p.c.translate(x, y); p.c.rotate(r); p.part(p.path([(25 * k * np.cos(a), 4.6 * k * np.sin(a) + 2) for a in np.linspace(0, 2 * np.pi, 26)[:-1]], 1), 'wood', 2., .9); p.stroke([(-9, 2), (9, 2.6)], .8, M['wood'][0]); p.c.restore()
def hides(c, u, q, T):   # the lid looks left, the lid goes down, the barrel shakes
    V = View(2 + 10 * u, 10, 1.62 + .08 * u); arena(c, V, T, 1.2, .1, 9.); xk = lerp(-190, -46, ease(q / 2.2)); act(c, V, 'corvin', xk, 1, T, 26, ang=-132, nh=(-6, 51), wind=.3, **strides(144 * ease(q / 2.2)), **({} if q < 2.2 else {}))
    up = ease(q / .3) * (1 - ease((q - 1.15) / .16)); j = .9 * np.sin(q * 46) * (q > 1.35); barrel(c, V, BX + j, 0, 1); sunk(c, V, BX, 0, 54, 62 - 38 * up, lambda: act(c, V, 'tobin', BX - 2 + j, -1, T, 0, AN.DAY, 0, mood='peep' if q < .75 else 'dread9', look=(.8, .1) if q > .5 else (-.6, .1), nh=(9, 40), fh=(2, 40)))
    barrel(c, V, BX + j)
    with world(c, V, BX + j, -2) as p: lid(p, 2, 57 + 23 * up + 1.5 * (up > 0), 9 * up)
    with big(c) as p: [cloud9(p, *V.at((-190 + 144 * ease(t / 2.2) + 14, 2), 26), 16 * V.s, (q - t) / .4, 6, i, 0, .2, SAND9) for i, t in enumerate((.3, .75, 1.2, 1.65, 2.1)) if 0 < q - t < .4]
    OA.shake(.7 * (abs(np.sin(q * 7)) ** 8) * (q < 2.2))
def inside(c, u, q, T):   # from the bottom of the barrel: the lid goes away, and there he is
    o = ease((q - .35) / .35); V = aim(0, 116 - 3 * ease((q - .7) / .5), 3.7 + .25 * u, 118); c.save(); c.scale(4, 4); rad(c, 300, 40, 260, ('fffbe0', 'ffe6a0', '9cd4ec', '5494c8'), [0, .2, .6, 1.]); c.restore(); act(c, V, 'corvin', lerp(50, 16, ease((q - .55) / .4)), -1, T, 0, SHADE, 0, lean=10, head=6 + 12 * ease((q - 1.0) / .3), nh=(20, 60), fh=(12, 50), wind=.1)
    with big(c) as p:
        C, R = v2(240, 116), 96.; a_ = np.linspace(0, 2 * np.pi, 19)
        q_ = skia.Path(); q_.addRect(skia.Rect.MakeLTRB(-60, -60, 540, 340)); q_.addCircle(float(C[0]), float(C[1]), R); q_.setFillType(skia.PathFillType.kEvenOdd); p.fill(q_, (58, 30, 34)); [p.fill(p.path([C + (R * np.cos(a), R * np.sin(a)), C + (R * np.cos(b), R * np.sin(b)), C + (420 * np.cos(b), 420 * np.sin(b)), C + (420 * np.cos(a), 420 * np.sin(a))]), (88, 48, 44) if i % 2 else (74, 38, 40)) or p.stroke([C + (R * np.cos(a), R * np.sin(a)), C + (420 * np.cos(a), 420 * np.sin(a))], 1.4, (30, 14, 24)) for i, (a, b) in enumerate(zip(a_, a_[1:]))]
        for r_, w in ((R, 3.), (R + 34, 7.), (R + 110, 11.)): p.c.drawCircle(float(C[0]), float(C[1]), r_, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=C4((30, 16, 28))))
        p.c.save(); p.c.clipPath((lambda k: (k.addCircle(float(C[0]), float(C[1]), R - 1), k)[1])(skia.Path()), True); p.c.translate(C[0] + 210 * o, C[1] - 60 * o); p.part((lambda k: (k.addCircle(0., 0., 99.), k)[1])(skia.Path()), 'wood', 8, 1.6); [p.stroke([(a, -95), (a, 95)], 1.2, M['wood'][0]) for a in (-50, -16, 20, 56)]; p.c.restore()
    V2 = aim(0, 90, 6.2, 262 + 3 * np.sin(q * 30) * (q > .7)); act(c, V2, 'tobin_back', 0, 1, T, 0, SHADE, 0, yaw=180, nh=(-9, 36.5), fh=(9, 36.5), head=0)
    OA.shake(.5 * (q < .35))
# ---- mornings, each shorter than the last
def hatch(c, V, T, **q):   # she stands on the ladder, half in the room
    with world(c, V, HX9 - 4, 14) as p: p.fill(p.path([(-40, 3), (40, 3), (48, -7), (-48, -7)]), (40, 20, 26)); p.part(p.path([(-44, 3), (44, 3), (44, 5), (-44, 5)]), 'wood', .8, .4)
    sunk(c, V, 0, 8, -3, 33, lambda: act(c, V, 'elin', HX9, -1, T, 10, AN.DAY, 0, **{**dict(hip=(0, 45), nf=(-4, 0), ff=(4, 0)), **q}))
    with world(c, V, HX9 - 4, 6) as p: p.part(p.path([(-50, -3.4), (50, -3.4), (52, -9), (-52, -9)]), 'wood', 1.4, .6)
THR = [(0., dict(nh=(-12, 115), fh=(18, 97), lean=-9)), (.10, dict(nh=(-12, 115), fh=(18, 97), lean=-9)), (.18, dict(nh=(30, 111), fh=(-6, 83), lean=12), 1), (.6, dict(nh=(16, 91), fh=(7, 89), lean=4)), (9., dict(nh=(16, 91), fh=(7, 89), lean=4))]
def morning7(c, u, q, T):   # with his eyes: boots, straight at us
    h = np.exp(-max(0, q - .44) * 5) * (q > .44); c.translate(960, 540); c.rotate(float(-7 * h)); c.scale(1 + .14 * h, 1 + .14 * h); c.translate(-960, -540); V = aim(16 - 4 * u, 58, 2.9, 138); loft(c, V, T, 4); thr = seq(THR, q); thr = {k: ((v[0], v[1] - 33) if isinstance(v, tuple) else v) for k, v in thr.items()}; hatch(c, V, T, **{**thr, 'hip': (0, 45), 'nh': (thr['nh'][0], thr['nh'][1]), 'fh': (thr['fh'][0], thr['fh'][1])}, mood='talk_e' if says(0, T) else 'joy', look=(.7, -.2), head=3 * np.sin(q * 6))
    with world(c, V, 0, -20) as p:
        PR = []
        for i, dt in enumerate((0., .09)):
            t = q - .18 - dt; k = t / .26
            if 0 < k < 1.1: PR.append((lerp(HX9 - 30, -66 - 14 * i, k), lerp(58, 34, k) + 20 * k * (1 - k), 900 * t + 80 * i, lerp(.9, 3.4, k)))
        len(PR) == 2 and lace(p, top9(*PR[0]), top9(*PR[1]), 9); [boot9(p, *z) for z in PR[::-1]]
    if 0 <= q - .44 < .25:
        with big(c) as p: FX.star(p, 130, 150, 90, (q - .44) / .25, FX.STAR, 4)
    OA.shake(OA.pulse(q, .44, 1.6, 8))
def morning12(c, u, q, T):   # his face, and the sole of a boot
    V = aim(BED + 50, 23, 8.2, 128); loft(c, V, T, 9); straw(c, V, BED + 10, 92, 15, 6, 2); hit = .42; act(c, V, 'tobinb', BED, -1, T, 0, AN.DAY, 0, **dict(up9(dict(hip=(0, 45), nf=(-7, 0), ff=(6, 0), nh=(6, 50), fh=(10, 47)), -27), roll=-88, head=-4, mood='flat_' if q < hit else 'pain', look=(.4, .2), wind=0)); straw(c, V, BED + 34, 66, 7, -14, 5)
    with world(c, V, 0, -6) as p: k = float(np.clip((q - .16) / (hit - .16), 0, 1)) ** 1.6; s = max(0, q - hit); q > .16 and boot9(p, lerp(BED + 130, BED + 54, k) + 30 * s, lerp(70, 33, k) + 50 * s - 160 * s * s, 40 - 130 * k - 400 * s, 1.15)
    OA.shake(OA.pulse(q, hit, 1.5, 8))
def morning19(c, u, q, T):   # he has learned: a hand comes up and catches it
    V = aim(-16, 50, 2.5, 140); loft(c, V, T, 2); straw(c, V, BED + 14, 76, 15, 10, 2); k = ease((q - .14) / .14); act(c, V, 'tobinb', BED, 1, T, 0, AN.DAY, .2, **dict(SIT, lean=-8, nh=(lerp(-14, 24, k), lerp(20, 68, k)), mood='sleep', head=-6)); straw(c, V, BED + 34, 46, 9, -12, 5); hatch(c, V, T, hip=(0, 45), nh=(30, 78), fh=(-6, 50), lean=12 - 8 * ease(q / .5), mood='talk_e' if says(2, T) else 'shock', look=(.7, 0))
    with world(c, V, 0, -4) as p:   # he has one, the other one swings on the lace and hits the back of his hand
        f = float(np.clip(q / .27, 0, 1)); a_ = (lerp(20, BED + 25, f), lerp(66, 67, f) + 20 * f * (1 - f), 330 - 360 * f); s = max(0, q - .27); w = np.radians(-72 + 150 * np.exp(-3 * s) * np.cos(9 * s)); tp = v2(*top9(*a_)); b_ = (lerp(34, tp[0] + 17 * np.cos(w), ease(q / .30)), lerp(60, tp[1] + 17 * np.sin(w), ease(q / .30)) + 10 * f * (1 - f), 200 * (1 - f) + 30 * np.exp(-3 * s) * np.cos(9 * s) * (s > 0)); pair9(p, a_, b_, sag=2)
def morning26(c, u, q, T):   # nobody there any more: a hollow in the straw, and his boots land in it
    V = aim(BED + 20, 34, 3.6, 140); loft(c, V, T, 5); straw(c, V, BED + 16, 80, 18, 6, 2)
    with world(c, V, BED + 6, 0) as p: p.fill(p.path([(30 * np.cos(a), 15 + 4.5 * np.sin(a)) for a in np.linspace(0, 6.28, 20)], 1), M['straw'][0], .8)
    with world(c, V, 0, -4) as p:
        PR = []
        for i, dt in enumerate((0., .05)): t = max(0, q - dt); k = min(1, t / .24); s = max(0, t - .24); PR.append((lerp(36, BED - 3 + 19 * i, k), lerp(74, 23, k ** 1.5) + 5 * np.exp(-9 * s) * abs(np.sin(15 * s)), (70 + 30 * i) * (1 - k) + (7 - 15 * i) * k))
        pair9(p, *PR, sag=3)
    straw(c, V, BED + 12, 52, 9, -12, 5)
# ---- 7: he warns everybody
def warns(c, u, q, T):
    V = View(GW + 12 + 6 * u, 12, 1.72 + .05 * u); arena(c, V, T, 1.5, .5); L = lambda i: 5 * abs(np.sin(q * 9 + i)); f = q * 11; act(c, V, 'tobin', GW - 62, 1, T, 0, hip=(1.5 * np.sin(f / 2), 43), lean=8 + 5 * np.sin(f / 2), nh=(24 + 8 * np.sin(f), 88 + 8 * np.cos(f)), fh=(18 - 9 * np.sin(f + 1), 84 - 9 * np.cos(f + 1)), nf=(-12, 0), ff=(12, 0), mood='call9' if f % 2 < 1.2 else 'dread9', look=(.6, .2), head=4 * np.sin(f))
    for i, (w, x, z) in enumerate((('k_mason', 20, 44), ('k_miller', 128, 40), ('k_lad', 92, 6))): act(c, V, w, GW + x, -1, T + i, z, lean=-4 - L(i), head=-3 * L(i) + 4, nh=(12, 46 + L(i) * .5), fh=(7, 44), hip=(0, 44 - .4 * L(i)))
    act(c, V, 'garrick', GW + 52, -1, T, 12, lean=-6 - 1.6 * L(3), head=-2 * L(3), nh=(12, 44 + .6 * L(3)), fh=(2, 42), hip=(-2, 44), mood='ha' if q * 4 % 1 < .6 else 'laugh9')
def longest(c, u, q, T):   # GARRICK laughs longest, and then his hair needs him. The gate opens without him
    b = 1.55; g = q - b; VB = View(GW - 46, 18, 1.5 + .05 * u); arena(c, VB, T, 2., .1, g); OA.shake(.8 * (.9 < q < b) + OA.pulse(q, b, 3.2, 3)); g > .5 and dark_one(c, VB, T, GW - 2 + 10 * (g - .5), 190 - 60 * (g - .5), a=1.1, **strides(40 * (g - .5))); c.saveLayer(None, None); blast(c, VB, g); c.restore()
    V = aim(42, 84, 4.1 + .1 * u, 132); k = ease((q - .75) / .25); L = 5 * abs(np.sin(q * 9)) * (1 - k); cb = np.sin(q * 8) * k; w = dict(wind=.2 if g < 0 else 1.5 * np.exp(-g)); act(c, V, 'garrick', 22 if g < 0 else 22, -1, T, 0, lean=-4 - 1.5 * L, head=-1.8 * L + 5 * cb, nh=(lerp(12, 15 + 2 * cb, k), lerp(46, 92 + 3 * cb, k)), fh=(-2, 42), ang=lerp(40, 148, k) + 14 * cb, mood=('ha' if q * 4 % 1 < .6 else 'laugh9') if q < .75 else 'smug' if g < .35 else 'oops_', look=(-.3, .5) if g < .35 else (-.9, 0), **w)
    0 <= g < .4 and OA.big_hit('press', g, *VB.at((GW, 46), 250))
# ---- 12: the biggest sword there is
def huge(k=2.15, back=8.): return lambda p, t=0., w=0.: (p.c.save(), p.c.scale(k, k), p.c.translate(-back / k, 0), greatsword(AN.Pen(p.c, p.lx, p.w / k)), p.c.restore())
def proud12(c, u, q, T):   # he has found it
    V = aim(10, 84 + 2 * u, 3.1, 146); arena(c, View(60, 16, 1.2), T, 6, .5, 9.); j = np.sin(q * 30) * .8; act(c, V, 'tobin', 0, 1, T, 0, AN.DAY, 0, hold=huge(), ang=92 + j, nh=(15, 64 + j), fh=(16, 52 + j), lean=-7, hip=(-3, 42), mood='goof' if q < .5 else 'heave', look=(.3, .9), head=-10, nf=(-13, 0), ff=(12, 0))
FA = 1.05
def timber(c, u, q, T):   # it goes, and he goes with it
    V = aim(54, 100, 1.02 + .03 * u, 126); arena(c, V, T, .8, .15 if q < FA + .4 else .7, 9.); act(c, V, 'corvin', -92, 1, T, 30, nh=(-6, 51), ang=-132, wind=.15, head=14 * ease((q - FA - .7) / .4)); a = 5 * np.sin(q * 5.2) * min(1, q * 2) if q < FA - .35 else 0; t = max(0, q - FA + .35); f = min(1., (t / .75) ** 2.6) * 90; b = 4 * np.sin(min(1, max(0, t - .75) / .22) * np.pi); f -= b; X, Y = V.at((6, 0)); k = f / 90; c.save(); c.translate(4 * X, 4 * (Y - 15.5 * V.s * k)); c.rotate(float(a + f)); c.translate(-4 * X, -4 * Y)
    act(c, V, 'tobin', 0, 1, T, 0, AN.DAY, 0, hold=huge(), ang=90 - 3 * k, nh=(12, 68 + 20 * k), fh=(13, 57 + 20 * k), hip=(-2 + 2 * k, 43 + 2 * k), lean=-5 + 5 * k, nf=(-12 + 14 * k, 0), ff=(11 - 5 * k, 0), mood='heave' if t < .2 else 'dread9', head=-8, wind=-.1); c.restore()
    h = t - .75
    with big(c) as p:
        if h > 0: FX.ring(p, *V.at((150, 1)), 150 * V.s, h / .5, .16, SAND9); [cloud9(p, *V.at((x, 2)), 60 * V.s, h / .8, 9, i, .0, .25, SAND9, .4, .12) for i, x in enumerate((70, 130, 190, 240))]
    FX.shadow(AN.Pen(c), (X + 4) * 4, Y * 4, 24 * V.s * 4, .3 * (1 - k)); OA.shake(OA.pulse(q, FA + .40, 4., 5))
# ---- 19: four cows
SPOT = ([(-22, 52, 9, 7), (6, 46, 11, 8), (-4, 60, 6, 4)], [(-14, 48, 12, 8), (14, 55, 7, 6)], [(-20, 45, 8, 6), (2, 56, 10, 6), (18, 44, 6, 6)], [(-10, 55, 11, 6), (12, 46, 8, 7)])
def cow(c, V, x, T, i, z=0., d=1, fake=0, graze=1., eye=0., peek=0.):
    X, Y = V.at((x, 0), z); s = V.s * PL.kz(z); FX.shadow(AN.Pen(c), X * 4, Y * 4, 44 * s * 4, .42); WH = tuple(hx(v) for v in '4a3444 c4b0b4 f0e4dc fffaf0'.split()); BL = tuple(hx(v) for v in '1c1424 3a2c3c 54424e 80687a'.split())
    with world(c, V, x, z) as p:
        p.c.scale(d, 1); ch = 1.2 * np.sin(T * 7 + i) * (not fake); tl = np.sin(T * 2.4 + 2 * i) * 5
        if fake:   # two brown boots in front, two sticks behind
            [p.part(p.tube([(-26 + 9 * e, 36), (-28 + 9 * e, 1)], (2., 1.7)), 'wood', .8, .4) for e in (0, 1)]; [(p.part(p.tube([(8 + 17 * e, 38), (8 + 17 * e, 12)], (4.6, 4.)), 'moss_', 1.2, .5), boot9(p, 8 + 17 * e, 8.2, 0, .9)) for e in (1, 0)]
        else: [(p.part(p.tube([(a, 40), (a - 1, 20), (a + b, 3)], (5.4, 3.6, 3.)), WH, 1.6, .6, dk=dk), p.part(p.path([(a + b - 3.4, 4), (a + b + 3, 4), (a + b + 4, 0), (a + b - 4, 0)]), BL, .8, .3)) for a, b, dk in ((-20, 1, 1), (25, 1, 1), (-28, -1, 0), (18, -1, 0))]
        p.stroke([(-35, 58), (-41, 44), (-42 + tl, 26)], 2., WH[0]); p.stroke([(-35, 58), (-41, 44), (-42 + tl, 26)], 1.1, WH[2]); p.dot(-42 + tl, 24, 3., BL[1])
        B = p.path([(-36, 60), (-20, 64), (4, 62), (28, 65), (36, 54), (33, 36), (16, 30), (-8, 29), (-28, 31), (-38, 42)], 1) if not fake else p.path([(-34, 60), (-18, 57), (2, 63), (26, 68), (35, 56), (34, 34), (28, 27), (20, 32), (10, 25), (0, 32), (-10, 25), (-20, 31), (-31, 25), (-37, 42)], 0); p.part(B, WH, 5, 1.2); p.clip(B); [p.fill(p.path([(a + r1 * np.cos(w) * (1 + .15 * np.sin(3 * w)), b + r2 * np.sin(w)) for w in np.linspace(0, 6.28, 14)[:-1]], 1), BL[1]) for a, b, r1, r2 in SPOT[i]]; fake and [p.stroke([(a, 24 + 38), (a + 3, 50), (a - 1, 40), (a + 2, 28)], .8, WH[1]) for a in (-26, -6, 12)]; p.c.restore()
        if not fake: p.part(p.path([(-14, 31), (-4, 31), (-6, 25.6), (-12, 25.6)], 1), 'skin', 1, .4)
        hx2, hy, r = (44, 30, -52) if graze > .5 else (46, 62, -14); hy += ch * (graze > .5)
        if not fake: p.part(p.tube([(26, 54), (36, (54 + hy) / 2 + 3), (hx2 - 2, hy + 5)], (11, 9, 7)), WH, 2, .8)
        else: p.part(p.tube([(24, 56), (38, 62), (45, 63)], (11, 10, 9)), WH, 2, .8); hx2, hy, r = 46, 64, -10 + 2 * np.sin(T * 3)
        p.c.save(); p.c.translate(hx2, hy); p.c.rotate(r); [p.part(p.path([(-5, 7), (-4 + 1.5 * e, 15), (-1, 7.6)], 1), 'straw', .8, .3) for e in (-1, 1)]; p.part(p.path([(-8, 4), (-18, 7), (-15, 1)], 1), BL, .8, .3)
        p.part(p.path([(-8, 8), (4, 8.6), (17, 3), (19, -5), (13, -9), (0, -8), (-8, -4)], 1), WH, 2.6, .9); p.part(p.path([(11, 4.6), (18, 2), (19.4, -5), (13.4, -9), (9.6, -6)], 1), 'skin', 1.4, .5); p.dot(16, -1.6, 1., (90, 40, 50)); p.stroke([(11.4, -6), (15.6, -5.6)], .7, (90, 40, 50))
        if fake:   # holes cut for his eyes, and his eyes in them
            p.stroke([(-4.6, -7), (5, 8)], .6, WH[1]); p.part(p.path([(-3.4, 5), (5.6, 5.4), (6, -.6), (-3, -1.2)], 1), (('2a1a28'),) and tuple(hx(v) for v in '1c1020 2c1a2c 2c1a2c 2c1a2c'.split()), .6, .2); [p.dot(a, 2.1, 2.1, (255, 255, 255)) or p.dot(a + 1.1 * eye, 2. + .8 * peek, 1.15, (68, 120, 176)) or p.dot(a + 1.1 * eye, 2. + .8 * peek, .6, (16, 20, 40)) for a in (-.7, 4.)]; p.fill(p.path([(-7.4, 6), (-6, 2), (-7.6, .6), (-9, 2)], 1), (150, 210, 250))
        else: p.dot(1.4, 2.4, 1.5, BL[0]); p.dot(1.9, 3., .5, (255, 255, 255)); p.stroke([(-.6, 4.6), (3.4, 4.8)], .7, BL[0])
        p.c.restore()
def cows(c, u, q, T):   # he looks at four cows
    V = View(4, 6, 1.1 + .04 * u); arena(c, V, T, 1.2, .1, 9.); k = ease(q / 1.3); x = lerp(-150, -2, k); d = 1 if q < 1.55 or q > 2.0 else -1; act(c, V, 'corvin', x, d, T, 60, ang=-132, nh=(-6, 51), wind=.25, **{**strides(144 * k), 'head': 8 * (q > 1.4)}); [cow(c, V, a, T, i, z, e, i == 2, i != 2, .9 * (1 if q < 1.5 else -1)) for i, (a, z, e) in enumerate(((-158, 8, -1), (-62, 2, 1), (54, 2, 1), (162, 2, 1)))]
def points(c, u, q, T):   # he points at one
    V = aim(14, 84, 2.35 + .1 * u, 128); arena(c, V, T, 6, .1, 9.); k = ease((q - .25) / .22); cow(c, V, 74, T, 2, 0, -1, 1, 0, 1.1 if q > .3 else .2, .8); act(c, V, 'corvin', -52, 1, T, 6, SHADE, 0, nh=(lerp(10, 35, k), lerp(48, 62, k)), fh=(-4, 42), lean=2 + 7 * k, twist=.5 * k, head=6, wind=.15)
    with world(c, V, -52, 4) as p: k > .9 and p.part(p.tube([(36.5 * 1.38, 62 * 1.38), (44 * 1.38, 61 * 1.38)], (2.6, 2.)), 'night', 1, .5)
    OA.shake(OA.pulse(q, .47, 1., 9))
# ---- 26: over three hills
HL_ = lambda x: 15 * np.sin(x / 58.)
@look9.painted('hillday')
def land(c, V, T, far=0):
    c.save(); c.scale(4, 4); grad(c, (-60, -60, 540, 200), ('5cb0e4', 'a4dcf4', 'fff0cc')); p = AN.Pen(c, -1, .5); p.glow(380, 40, 120, (255, 240, 180), .8)
    for i, (x, y, w) in enumerate(((60, 42, 44), (250, 26, 60), (420, 64, 40))): X = (x - V.cx * .08) % 620 - 70; p.fill(p.path([(X + a * w, y + b * w * .24) for a, b in ((-1, .4), (-.6, -.5), (-.1, -.2), (.3, -1), (.7, -.2), (1, .4))], 1), (255, 252, 244), .9)
    for h, b, col, f, m in ((26, 150, (150, 196, 200), .013, .15), (20, 172, (120, 184, 140), .02, .35)): p.fill(p.path([(-60, 330)] + [(-60 + 15 * i, b - h * np.sin((-60 + 15 * i + V.cx * m * V.s) * f)) for i in range(41)] + [(540, 330)], 1), col)
    X = np.linspace(V.cx - 260 / V.s, V.cx + 260 / V.s, 60); E = [V.at((x, HL_(x))) for x in X]; p.fill(p.path([(-60, 330), *E, (540, 330)], 0), (112, 176, 84)); p.fill(p.path([(-60, 340)] + [(a, b + 16 * V.s) for a, b in E] + [(540, 340)], 0), (88, 148, 74)); p.stroke(E, 1.6 * V.s, (196, 232, 130), 1, 0)
    for i in range(int(X[0] // 17), int(X[-1] // 17) + 1): a, b = np.random.default_rng(i + 4000).uniform(0, 1, 2); x = i * 17 + 9 * a; [p.stroke([V.at((x + e, HL_(x))), V.at((x + 2 * e + 1.5 * np.sin(T * 5 + x), HL_(x) + 5 + 4 * b))], .9 * V.s, (150, 206, 96)) for e in (-2, 0, 2)]; b > .7 and p.dot(*V.at((x, HL_(x) - 13 - 20 * a)), 1.7 * V.s, ((255, 250, 240), (255, 214, 90), (240, 130, 130))[i % 3])
    c.restore()
def ridden(c, V, x, T, ph, pitch=0., **p):   # horse and man on the slope they are on
    h1, h2 = HL_(x - 38), HL_(x + 34); X, Y = V.at((x, min(HL_(x), (h1 + h2) / 2 + 1))); Y0 = V.at((x, 0))[1]; a = np.degrees(np.arctan((h2 - h1) / 72)) + pitch; c.save(); c.translate(4 * X, 4 * Y); c.rotate(float(pitch - a)); FX.shadow(AN.Pen(c), 24 * V.s, 0, 264 * V.s, .42); c.rotate(float(-pitch)); c.translate(-4 * X, -4 * Y0); k = KIT['tobin']; sh, FX.shadow = FX.shadow, lambda *a, **k: None   # the shadow lies on the hill, also when the horse rears
    old = M['skin']; M['skin'] = SR.WHO3['tobin'][0]; AN.HOOD[0] = 0; SR.rider(c, V, 'tobin', x, T, ph, under=k['under'], over=k['over'], **p); M['skin'] = old; FX.shadow = sh; c.restore()
def rides(c, u, q, T):   # three hills, laughing into the wind. He looks back: nothing
    x = 215 * q; V = View(x + 26 - 20 * u, 2, 1.3); land(c, V, T); b = ease((q - 1.65) / .2) ; g = x / SR.GSTEP; SR.GALLOP[0] = 1; ridden(c, V, x, T, g, 5 * np.sin(2 * np.pi * (g + .15)), mood='ha' if q < 1.65 and q * 3.5 % 1 < .6 else 'laugh9' if q < 1.65 else 'peep' if q < 2.3 else 'smug', look=(.5, .2) if b < .5 else (-1, .1), head=-9 * (1 - b) + 6 * b, lean=14 - 20 * b, wind=1.2); SR.GALLOP[0] = 0
    with big(c) as p: FX.streaks(p, q, 0, 9, a=.5); [cloud9(p, *V.at((a, HL_(a) + 2)), 18 * V.s, (q - a / 215 - .1) / .45, 14, int(abs(a)), -.5, .2, ((150, 160, 110), (186, 190, 136), (212, 212, 164), (232, 230, 194)), .35, .15) for a in np.arange(0, x, 34) - 30 if 0 < (q - a / 215 - .1) < .45]
def ahead(c, u, q, T):   # he looks forward
    s = 1 - ease(q / .75); x1 = 58 * np.pi * 3.2 ; x = x1 - 105 * s; V = View(x1 + 52, 0, 1.2 + .06 * u); land(c, V, T); kx = x1 + 138; Y = HL_(kx); c.save(); c.translate(0, -4 * Y * V.s); act(c, V, 'corvin', kx, -1, T, 0, ang=-132, nh=(-6, 51), wind=.35, head=6); c.restore(); r = np.sin(np.clip((q - .2) / .9, 0, 1) * np.pi)
    ridden(c, V, x, T, .30 + .12 * (1 - s), 17 * r, hl=14 * r, mood='shock' if q > .3 else 'smug', look=(.9, .3), lean=-14 * r, head=-6 * r, wind=.9 * s + .1)
    with big(c) as p: 0 < q - .1 < .9 and cloud9(p, *V.at((x + 34, HL_(x + 34) + 1)), 44 * V.s, (q - .1) / .9, 12, 3, .5, .2, ((150, 160, 110), (186, 190, 136), (212, 212, 164), (232, 230, 194)), .3, .12)
# ---- 33: he simply asks
def asks(c, u, q, T):
    V = aim(2, 90, 2.28 + .12 * u, 126); arena(c, V, T, 5, .03, 9.); act(c, V, 'corvin', 52, -1, T, 4, nh=(-4, 51), ang=-128, head=7, wind=.2); t = says(3, T); act(c, V, 'tobin', -48, 1, T, 0, nh=(lerp(10, 20, ease((q - .3) / .3)), lerp(46, 56, ease((q - .3) / .3))), fh=(lerp(-3, 9, ease((q - .3) / .3)), lerp(41, 50, ease((q - .3) / .3))), lean=-4, head=-9, mood='small9' if t else 'guilt' if q < .4 else 'hm', look=(.6, .9)); sun_side(c)
def tilts(c, u, q, T):   # as if he wants to answer. Then he doesn't
    a = ease((q - .3) / .45) * (1 - ease((q - 1.35) / .25)); g = ease((q - 1.5) / .3); V = aim(8, 113 + 1 * a, 5.3 + .3 * u, 124); arena(c, View(-30, 20, 1.3), T, 9, .03, 9.); act(c, V, 'corvin', 0, 1, T, 0, (((255, 226, 160), .06), ((14, 10, 40), .22), ((10, 8, 34), .36)), 0, head=17 * a - 2 * g, lean=2 + 3 * a - 4 * g, nh=(20, 50 + 4 * a), fh=(4, 44), wind=.15)
    with big(c) as p: p.fill(p.path([(-40, -40), (520, -40), (520, 300), (-40, 300)]), (12, 8, 30), .30 * g)
# ---- 41: the pit
def spade(p, t=0., w=0.): p.part(p.tube([(-20, 0), (26, 0)], (1.5, 1.5)), 'wood', .8, .4); p.part(p.tube([(-20, -4), (-20, 4)], (1.5, 1.5)), 'wood', .8, .4); p.part(p.path([(25, -5), (36, -5.4), (43, 0), (36, 5.4), (25, 5)], 0), 'steel', 1.3, .7)
def pit(c, V, x, w=46., front=0):
    with world(c, V, x, 0) as p:
        E = lambda k, y=0.: [(w * k * np.cos(a), y + 9 * k * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 30)[:-1]]
        if not front: p.fill(p.path(E(1.07), 1), (206, 150, 100)); p.fill(p.path(E(1.), 1), (70, 36, 44)); p.fill(p.path([(w * np.cos(a), 9 * np.sin(a)) for a in np.linspace(0, np.pi, 16)] + [(-w * .96, -4), (w * .96, -4)], 0), (128, 76, 66)); p.fill(p.path(E(.93, -2.6), 1), (52, 26, 38)); p.stroke(E(1.03)[:15], 1., (255, 232, 180), .9)
        else: [p.part(p.path([(a - r, b), (a - .6 * r, b + .62 * r), (a, b + .8 * r), (a + .7 * r, b + .5 * r), (a + r, b)], 1), SAND9, 3, .9) for a, b, r in front_]
front_ = ((w_ * 1., y_, r_) for w_, y_, r_ in ()) ; front_ = ((62, 4, 17), (80, -1, 13))
def digs(c, u, q, T):   # sand flies
    V = aim(6, 40, 3.3, 142); arena(c, V, T, 5, .2, 9.); pit(c, V, 0, 46); f = (q * 1.9) % 1; L = ease(f / .35); H = ease((f - .42) / .16); B_ = ease((f - .72) / .28); w = lambda a, b, d_: lerp(lerp(a, b, L), d_, H) if f < .72 else lerp(d_, a, B_)
    def man_(): act(c, V, 'tobin', -6, 1, T, 0, AN.DAY, 0, hold=spade, ang=w(-50, -72, 48), nh=(w(22, 27, 22), w(50, 38, 72)), fh=(w(10, 20, 8), w(63, 52, 62)), lean=w(10, 27, -8), hip=(w(0, -3, 1), w(42, 37, 44)), nf=(-12, 0), ff=(14, 0), mood='heave' if f < .7 else 'goof', head=w(0, -6, -4))
    sunk(c, V, 0, 0, -6.4, 38, man_)
    with big(c) as p:
        for i in range(5):
            t = q - (.50 + i) / 1.9
            if 0 < t < .7: [p.dot(*V.at((16 + (70 + 70 * a) * t, 58 + (110 + 90 * b) * t - 280 * t * t)), (1. + 2.2 * e) * V.s * .7, SAND9[1 + int(3 * e)], 1) for a, b, e in np.random.default_rng(i).uniform(0, 1, (22, 3)) if 58 + (110 + 90 * b) * t - 280 * t * t > 0]
    pit(c, V, 0, 46, 1)
def admires(c, u, q, T):   # he steps back to admire it. Somebody else admires it too
    V = View(-10, 4, 1.5 + .05 * u); arena(c, V, T, 1.4, .05, 9.); pit(c, V, 66, 52); pit(c, V, 66, 52, 1); b = 1.55; w = float(np.clip((q - .55) / (b - .55), 0, 1)); x = lerp(-4, -45, w); g = q - b; act(c, V, 'corvin', -92, 1, T, 8, nh=(-6, 51), ang=-132, wind=.15, head=6 + 9 * np.sin(np.pi * np.clip((g - .35) / .5, 0, 1)) ** 2)
    s = P2.walk(-41 * w / 46, 'tobin'); s = s if 0 < w < 1 else STAND; h = np.exp(-max(0, g) * 7) * (g > 0); act(c, V, 'tobin', x + 2 * h, 1, T, 0, hold=spade, ang=-90, **{**{k: s[k] for k in ('hip', 'nf', 'ff')}}, nh=(18, 52), fh=(-9, 50), lean=-5 + 9 * h, head=-3 + 8 * h - 12 * ease((g - .55) / .3), mood='smug' if g < .15 else 'hm' if g < .6 else 'dread9', look=(.6, -.5) if g < .15 else (-.9, 0) if g < .6 else (-.6, 1.))
# ---- the fiftieth morning
def dawn(c, a=.34):
    c.drawColor(C4((48, 58, 128), a), skia.BlendMode.kMultiply) if 0 else c.drawColor(C4((40, 44, 110), a * .9))
    with big(c) as p: p.glow(190, 70, 150, (150, 180, 255), .20)
LAIN = dict(up9(dict(hip=(0, 45), nf=(-7, 0), ff=(6, 0), nh=(8, 52), fh=(9, 46)), -27), roll=-88, head=-3, wind=0)
SITE = dict(hip=(0, 14), nf=(20, 3), ff=(25, 2), nh=(22, 30), fh=(19, 26), lean=9, wind=0)
def stays(c, u, q, T):   # the boots come. He doesn't
    V = aim(-16, 58, 1.72 + .06 * u, 136); loft(c, V, T, .8); straw(c, V, BED + 14, 82, 15, 10, 2); act(c, V, 'tobinb', BED, -1, T, 0, DAWN, .1, **LAIN, mood='flat_', look=(.0, .6)); straw(c, V, BED + 34, 60, 7, -14, 5); thr = seq(THR, q - .25); k = ease((q - 1.5) / .5); hatch(c, V, T, hip=(0, 45), nh=(lerp(thr['nh'][0], 14, k), thr['nh'][1] - 33 - 6 * k), fh=(thr['fh'][0], thr['fh'][1] - 33), lean=thr['lean'], mood='warm' if q < 1.3 else 'unsure', look=(.7, -.4), head=9 * k)
    with world(c, V, 0, -18) as p:
        PR = []
        for i, dt in enumerate((0., .06)): t = q - .43 - dt; k = min(1, t / .42); e = min(1, max(0, t - .42) / .22); rr = 360 * (k - 1) + 5 - 13 * i; 0 < k and PR.append((lerp(HX9 - 30, BED + 62 + 19 * i, k) - 8 * e, lerp(50, rest9(rr), k) + 26 * k * (1 - k) + 6 * np.sin(np.pi * e), rr))
        len(PR) == 2 and pair9(p, *PR)
    dawn(c)
def seat(c, V, T, x, **p): sunk(c, V, 0, 8, -1, 0, lambda: act(c, V, 'elin', x, -1, T, 14, DAWN, .1, **p))   # her apron ends where the straw begins
def sits(c, u, q, T):   # she has never done that before
    k = ease((q - .15) / .8); V = aim(-20, 46, 2.3 + .12 * u, 138); loft(c, V, T, 4); straw(c, V, BED + 30, 96, 15, 10, 2); S = dict(hip=(lerp(6, 0, k), lerp(44, 14, k)), nf=(lerp(8, 20, k), 3), ff=(lerp(16, 25, k), 2), nh=(lerp(10, 22, k), lerp(46, 30, k)), fh=(lerp(4, 19, k), lerp(44, 26, k)), lean=lerp(3, 9, k) + 16 * np.sin(np.pi * k), wind=0); seat(c, V, T, 18, **S, mood='kind' if q < 1.1 else 'soft_', look=(.5, -.7), head=6 * k); act(c, V, 'tobinb', BED, -1, T, 0, DAWN, .1, **LAIN, mood='flat_', look=(0, .6) if q < 1. else (.9, .2)); straw(c, V, BED + 40, 74, 7, -14, 5); dawn(c)
def pair(c, V, T, em, tm, el=(.5, -.7), tl=(.9, .2), **k): loft(c, V, T, 6); straw(c, V, BED + 30, 96, 15, 10, 2); seat(c, V, T, 18, **{**SITE, **k}, mood=em, look=el); act(c, V, 'tobinb', BED, -1, T, 0, DAWN, .1, **LAIN, mood=tm, look=tl); straw(c, V, BED + 40, 74, 7, -14, 5); dawn(c)
def lost(c, u, q, T): pair(c, aim(6, 64, 4.9 + .15 * u, 112), T, 'soft_t' if says(4, T) else 'kind', 'flat_', head=8 + 2 * np.sin(q * 2.3))
def fifty(c, u, q, T): pair(c, aim(BED + 46, 26, 7.2 + .2 * u, 132), T, 'kind', 'flat_t' if says(5, T) else 'flat_', tl=(.1, .6) if q < .9 else (.7, .2))
def good(c, u, q, T): pair(c, aim(-16, 47, 3.1 + .15 * u, 128), T, 'soft_t' if says(6, T) else 'soft_', 'flat_' if q < 1.4 else 'hm', head=7 + 2 * np.sin(q * 2.6), lean=9 + 3 * ease(q / 2.), nh=(lerp(22, 33, ease((q - .5) / .5)), lerp(30, 24, ease((q - .5) / .5))))
def blade(c, V, x, y, r, z=0., k=.97):   # the crooked sword, by itself: (x, y) = the grip, r = where it points
    with world(c, V, x, z) as p: p.c.translate(0, y); p.c.scale(k, k); p.c.rotate(r); crooked(p)
def gives(c, u, q, T):   # she puts the crooked sword in his hands
    V = aim(-34, 42, 3.1 + .15 * u, 134); loft(c, V, T, 5); straw(c, V, BED + 18, 100, 16, 10, 2); k = ease((q - .35) / .7); g = ease((q - 1.15) / .3); x = lerp(-18, -49, k); y = lerp(33, 37, k); G = q > 1.15; G or blade(c, V, x, y, lerp(-3, -6, k), 10); seat(c, V, T, 22, **{**SITE, 'nh': (lerp(28, 36, k) - 12 * g, lerp(32, 34, k) - 6 * g), 'fh': (lerp(22, 30, k) - 8 * g, lerp(31, 33, k) - 8 * g), 'lean': 9 + 13 * k * (1 - g)}, mood='soft_', look=(.6, -.5), head=5); act(c, V, 'tobinb', BED, 1, T, 0, DAWN, .1, **{**SIT, 'lean': 4, 'nh': (lerp(10, 26, k), lerp(28, y - 2, k)), 'fh': (lerp(4, 21, k), lerp(28, y - 2, k))}, **(dict(hold=crooked, ang=lerp(-6, 12, ease((q - 1.25) / .5))) if G else {}), mood='unsure' if q < 1.3 else 'hm', look=(.7, -.5), head=6 * k); straw(c, V, BED + 34, 46, 9, -12, 5); dawn(c, .26)   # first her hands lie over the blade, from the moment he takes it the sword is part of his hand
def first(c, u, q, T):   # he looks at it properly for the first time
    V = aim(BED + 14, 60, 6.4 + .35 * ease(u), 116); loft(c, V, T, 8); a = ease((q - .2) / .9); act(c, V, 'tobinb', BED, 1, T, 0, DAWN, .0, **{**SIT, 'lean': 2, 'nh': (20, lerp(36, 41, a)), 'fh': (16, lerp(33, 36, a))}, ang=lerp(30, 66, a), hold=crooked, mood='hm' if q < 1.3 else 'focus' if q < 1.9 else 'soft_', look=(.7, lerp(-.8, .5, ease((q - .6) / 1.2))), head=lerp(9, -5, ease((q - .5) / 1.2)))
    with big(c) as p: g = ease((q - 1.0) / 1.4); beam(p, [(40, -20), (190, -20), (470, 300), (190, 300)], (255, 226, 150), .24 * g, 14); PL.bokeh(p, T, 0, (255, 232, 170), 34, .9 * g)
    dawn(c, .26 * (1 - .8 * ease((q - 1.0) / 1.4)))
# ---- the clock
def late(n): return lambda c, u, q, T: getattr(__import__('memes9'), n)(c, u, q, T)   # memes9 stands on part5, which stands on this file
def aura2(*a): import memes9; memes9.aura(timber, FA + .75, '−1000 AURA')(*a)
S2 = [('hides', 2.55, hides), ('inside', 1.7, inside), ('b3', 1.0, ring(3)), ('m7', max(1.15, D2[0] + .12), morning7), ('warns', 1.7, warns), ('longest', 2.7, longest), ('b7', 1.0, ring(7, 1.1)), ('m12', max(.75, D2[1] + .1), morning12), ('proud12', .95, proud12), ('timber', 2.35, aura2), ('b12', 1.0, ring(12)), ('m19', max(.7, D2[2] + .25), morning19), ('cows', 2.5, cows), ('points', 1.35, points), ('b19', 1.0, ring(19)), ('m26', .65, morning26), ('rides', 2.75, rides), ('ahead', 1.45, ahead), ('b26', 1.0, ring(26)), ('asks', .5 + D2[3] + .5, asks), ('tilts', 1.8, tilts), ('b33', 1.0, ring(33)), ('dance9', 3.575, late('dance9')), ('b36', 1.0, ring(36)), ('digs', 1.5, digs), ('admires', 2.5, admires), ('b41', 1.0, ring(41)), ('ball9', 2.45, late('ball9')), ('b45', .9, ring(45)), ('b50', 1.15, ring(50, 1., 1.15)), ('stays', 2.1, stays), ('sits', 1.45, sits), ('lost', D2[4] + .7, lost), ('fifty', D2[5] + 1.0, fifty), ('good', D2[6] + .8, good), ('gives', 1.9, gives), ('first', 2.7, first)]
NM2 = [s[0] for s in S2]; T2 = np.cumsum([0] + [s[1] for s in S2]); LEN2 = float(T2[-1]); st2 = lambda n: float(T2[NM2.index(n)]); n2 = lambda n: S2[NM2.index(n)][1]
SAY2 = [(st2('m7') + .1, 0), (st2('m12') + .05, 1), (st2('m19') + .1, 2), (st2('asks') + .5, 3), (st2('lost') + .3, 4), (st2('fifty') + .35, 5), (st2('good') + .25, 6)]; AT_ = {i: t for t, i in SAY2}
def final2(T):
    i = min(len(S2) - 1, int(np.searchsorted(T2, T + 1e-6, 'right') - 1)); NM.NOW[0] = None; o = OA.shot(S2[i][2], T - T2[i], S2[i][1], T, T, i)
    for t, j in SAY2:
        if t <= T < min(t + D2[j] + .25, T2[np.searchsorted(T2, t, 'right')] if j < 3 else 1e9):
            P_ = LN2[j]['text'].split('|'); n = np.cumsum([len(p) for p in P_]) / sum(map(len, P_)) * D2[j]; s = P_[min(len(P_) - 1, int(np.searchsorted(n, T - t, 'right')))].strip(); S = AN.surface(); c = S.getCanvas(); c.drawImage(skia.Image.fromarray(np.dstack([o, np.full(o.shape[:2], 255, np.uint8)]), colorType=skia.kRGBA_8888_ColorType), 0, 0); i_ = min(len(P_) - 1, int(np.searchsorted(n, T - t, 'right'))); t_ = n[i_ - 1] if i_ else 0; cap9(c, s, INK9[LN2[j]['who']], T - t - t_, n[i_] - t_); o = np.asarray(S.toarray())[..., 2::-1].copy()
    return o
def check2(): a = sorted(SAY2); bad = [(x, y) for (t, x), (u, y) in zip(a, a[1:]) if t + D2[x] > u - .1]; print('ok' if not bad else ('voices overlap', bad), round(LEN2, 2), 's'); print([(n, round(float(t), 2)) for n, t in zip(NM2, T2)]); return bool(bad)
def bloody(): import gore9; L = dict((s[0], s[1]) for s in S2); gore9.dress(S2, {n: [(L[n] - .12, x, .42, 1, 1, 'splash')] for n, x in (('longest', .35), ('points', .6), ('ahead', .55), ('tilts', .5))}); import faces9; faces9.hero(S2, '2')
if __name__ == '__main__':
    bloody()
    k, A9 = sys.argv[1], sys.argv[2:]
    if k == 'check': sys.exit(check2())
    if k == 'still': Image.fromarray(final2(float(A9[0]))).save(A9[1])
    if k == 'sheet':
        W9 = A9[1:] or NM2; U = (.06, .30, .54, .78, .97); o = Image.new('RGB', (480 * len(U), 270 * len(W9))); [o.paste(Image.fromarray(final2(st2(n) + n2(n) * u)).resize((480, 270), Image.LANCZOS), (480 * j, 270 * i)) for i, n in enumerate(W9) for j, u in enumerate(U)]; o.save(A9[0])
    if k == 'part': OA.LEN, OA.final = LEN2, final2; OA.part(int(A9[0]), A9[1], int(A9[2]) if len(A9) > 2 else 4)
    if k == 'mix': sys.path.insert(0, D9); import part2_score; part2_score.mix(A9[0], sys.modules['__main__'])
