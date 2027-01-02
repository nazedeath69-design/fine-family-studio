# Section 7 of SCRIPT.md, "Sunset": two men against four swords, on the hill. It learns, the armour breaks, a knock from inside the lantern, move one four times over, the twelfth bell.   commands: reel9.py
from reel9 import *
from part3 import puff, clash, trail, LIT, chain9, sweeper, FX
from part4 import T_, K_, cv
import part5
from part5 import mx, KIT, glow_girl, DUSK
from knights import evenfall, POSE_E, greatsword, worn
from places9 import hill
import part3b as P3
TK = Talk(7); says = TK.says; B7 = .6669; BB = lambda n: n * B7
KIT['corvin_bare'] = dict(KIT['corvin_bare'], over=both(KIT['corvin_bare'].get('over'), chain9)); KIT['corvin_shirt'] = dict(over=on2(worn), hold=greatsword)
INK9['boy'] = (255, 232, 190); AN.MOOD.update(fight=(1.0, .7, .7, 'line'), fight_s=(1.05, .8, .9, 'shout'), sure7=(.9, .4, .8, 'smirk'), weak7=(.8, -.8, .6, 'wave', 'sweat'), sees7=(1.3, .2, 1.4, 'small'), wet7=(1.1, -.9, 1., 'line', 'tear'), wet7_s=(1.1, -.9, 1., 'smile', 'tear'), wet7_t=(1.1, -.9, 1., 'small', 'tear'), mad7=(1.05, .9, .8, 'shout'), mad7_=(1., .7, .8, 'line'), who7=(1.15, -.5, 1.1, 'small'), who7_=(1.15, -.5, 1.1, 'smile'))
def efall(c, V, x, h, z, k, T, d=-1, q=POSE_E, tone=None):   # it has no feet: it stands on its own shadow
    part1.CAMV[:] = [V, tone]
    if h > -1:
        with big(c) as p: X, Y = V.at((x, 0), z); [p.fill(p.path([(X + w * V.s * np.cos(a), Y + .2 * w * V.s * np.sin(a)) for a in np.linspace(0, 6.28, 24)], 1), (14, 6, 26), al) for w, al in ((62, .35), (46, .5))]
    part5.efall(c, V, x, h, z, k, T, d, q, tone)
def TN7(s): return (((255, 170, 90), .20 * s + .04), ((80, 20, 64), .20), ((26, 10, 46), .34 + .14 * (1 - s)))
LAST = ('light7', 'home7', 'boy7', 'hold7', 'boot7', 'elin7', 'thanks7')
def sun7(T): return float(np.interp(T, [0., R7.st('learns'), R7.st('alone7'), R7.st('four7'), R7.st('bell12')], [1., .62, .42, .16, .03])) if T < R7.st('light7') else .22
def H7(c, V, T, n=0.): s = sun7(T); hill(c, V, T, n, e=1., sun=s); return TN7(s)
def line7(c, V, x0=-400, x1=400, z=70):   # the swept line, and behind it somebody has put up torches
    with big(c) as p: L = [V.at((a, .8 * np.sin(a / 9.)), z) for a in np.linspace(x0, x1, 50)]; p.stroke(L, 5 * V.s, (60, 26, 50), .7, 0); p.stroke([(a, b + 1.6) for a, b in L], 1.4 * V.s, (255, 190, 116), .7, 0)
def torch(c, V, x, z, T, on):
    with world(c, V, x, z) as p:
        p.part(p.tube([(0, 0), (0, 44)], (1.6, 2.2)), 'wood', .8, .4); p.part(p.path([(-4, 42), (4, 42), (5, 50), (-5, 50)], 0), 'iron', .8, .4); on > 0 and (p.glow(0, 58, 40 * on, (255, 160, 60), .8), [p.fill(p.path([(-5 * k, 49), (-6 * k, 56), (-1 + 2 * np.sin(T * 9 + x), 50 + 22 * k * on), (5 * k, 57), (5 * k, 49)], 1), col) for k, col in ((1, (230, 90, 30)), (.7, (255, 170, 50)), (.4, (255, 240, 170)))]); on <= 0 and [p.dot(3 * np.sin(T * 2 + i), 54 + 9 * i, 3 + 1.6 * i, (70, 50, 90), .5 - .1 * i) for i in range(4)]
EX, EK = 90., 1.27   # where it stands and how large it is
REST7 = ((-50, 138, 104), (-44, 84, -114), (50, 142, 74), (46, 80, -66))
WIND = ((-34, 190, 112), (-40, 150, 150), (30, 194, 104), (34, 166, 96))
BLOW = dict(down=((34, 104, -58), (38, 72, -46), (58, 104, -44), (60, 74, -34)), flat=((34, 128, -10), (44, 84, -8), (62, 118, -6), (62, 76, -14)), low=((30, 84, -44), (40, 58, -20), (56, 82, -42), (58, 54, -18)), up=((20, 190, 60), (20, 160, 40), (54, 176, 50), (58, 130, 30)))
def arms(q, H=(), g=1., base=REST7):   # H: (when, which arm, which blow). The others wait, like the hands of a clock
    P_ = [np.array(z, float) for z in base]
    for t, i, k in H: w = ease((q - t + .52) / .34); s = float(np.clip((q - t + .09) / .09, 0, 1)) ** 2; r = ease((q - t - .22) / .4); P_[i] = P_[i] * (1 - w) * 1 + np.array(WIND[i], float) * w if s == 0 else lerp(np.array(WIND[i], float) * (1 - s) + np.array(BLOW[k][i], float) * s, np.array(base[i], float), r)
    return dict(a=tuple((z[0], z[1]) for z in P_), ang=tuple(z[2] for z in P_), glow=g, on=tuple(1. if not H else max([0.] + [ease((q - t + .6) / .2) * (1 - ease((q - t - .3) / .3)) for t, j, _ in H if j == i]) for i in range(4)))
def tip7(i, k, x=EX): a, b, g = BLOW[k][i]; l = (60, 52, 56, 58)[i]; return x - EK * (a + l * np.cos(np.radians(g)) * .8), EK * (b + l * np.sin(np.radians(g)) * .8)
def man7(c, V, T, who, K, q, d=1, z=0., tone=AN.DAY, **k):   # K in seconds: (when, pose with X and h, snap)
    return P3.who9(c, V, T, who, [(t / P3.B, *r) for t, *r in K], q / P3.B, d, z, tone, **k)
K_ = {**K_, 1: (P3.KUP, P3.KDN, P3.KLOW)}   # here his big cut goes into the Evenfall, not into the ground
TB, CB = dict(TRY_ := T_['side'], hip=(-2, 42), nf=(-13, 0), ff=(12, 0), nh=(18, 54), fh=(12, 47), lean=3, ang=46, head=0, twist=0., h=0.), dict(K_[1][2], hip=(0, 44), lean=2, nh=(8, 60), fh=(15, 58), ang=-110, nf=(-11, 0), ff=(11, 0), head=4, twist=0., h=0.)
Tp = lambda t, k, x, h=0., *s, **e: (t, {**TB, **(T_[k] if k else {}), 'X': x, 'h': h, **({'air': 1} if h > 1 else {}), **e}, *s)
Cp = lambda t, k, j, x, *s, **e: (t, {**CB, **(K_[k][j] or K_[k][1] if k else {}), 'X': x, **e}, *s)
H9_ = P3.H9; P3.H9 = lambda w: 1.38 if w.startswith('corvin') else H9_(w)
# ---- shots
def dusk7(c, u, q, T):   # the shadow comes up the hill like water. It puts the torches out, and it stops at the line
    V = View(lerp(20, -6, ease(u)), 20, 1.16); TN = H7(c, V, T, .4); k = ease((q - .25) / 1.7); x = lerp(330, -22, k)
    for a in (150, 78, 6, -70, -146): torch(c, V, a, 76, T, 1. if a < x + 8 or a < -30 else 0.)
    with big(c) as p:
        for j, (al, o) in enumerate(((.5, 26), (.9, 0))): E = [V.at((x - o + 12 * np.sin(z / 17. + T * 2.4) + 7 * np.sin(z / 7. - T * 3), 0), z) for z in np.linspace(150, -90, 26)]; p.fill(p.path([*E, (560, 340), (560, E[0][1])], 0), (14, 6, 26), al)
        p.stroke([V.at((-27, 0), z) for z in np.linspace(150, -90, 20)], 2.2 * V.s, (255, 196, 120), .85, 0)
    act(c, V, 'corvin_bare', -118, 1, T, 8, TN, .5, **{**CB, 'nh': (14, 48), 'fh': (-8, 46), 'ang': -74, 'head': 0}, mood='stern', look=(.9, .3), wind=.5 + .5 * k); act(c, V, 'tobin', -66, 1, T, 0, TN, .5, **{k_: v for k_, v in TB.items() if k_ != 'h'}, mood='fight', look=(.9, .3), wind=.4 + .5 * k)
    u_ = ease((q - 1.55) / .8); u_ > 0 and (c.save(), c.scale(4, 4), c.clipRect(skia.Rect.MakeLTRB(-60, -60, 540, V.at((0, 0), 4)[1])), c.scale(.25, .25), efall(c, V, EX + 20, lerp(-250, 0, u_), 4, EK, T, -1, arms(0), None), c.restore()); OA.shake(1.2 * u_ * (1 - u_) * 4)
def see7(c, u, q, T):   # from below: what has come
    V = View(74, 84, 1.18 + .1 * u); TN = H7(c, V, T, 3); efall(c, V, 84, 0, 0, EK * 1.05, T, -1, arms(q, [(.62 + .0, 2, 'up'), (.8, 0, 'up'), (.98, 3, 'up'), (1.16, 1, 'up')], .9 + .3 * np.sin(q * 6))); OA.shake(sum(1.5 * np.exp(-12 * (q - t)) for t in (.62, .8, .98, 1.16) if q > t))
def both7(c, V, T, Q, KC, KT, H, dt=1, dc=1, ex=EX, mt='fight', mc='stern', n=.9, marks=(), lt=(.9, .2), zt=-4, ang7=0.):
    TN = H7(c, V, T, n); line7(c, V, z=90); efall(c, V, ex(Q) if callable(ex) else ex, 0, 10, EK, T, -1, arms(q := P3.stop(Q, [m[0] for m in marks]), H)); man7(c, V, T, 'corvin_bare', KC, q, dc, 4, TN, mood=mc, look=(.9, .2)); man7(c, V, T, 'tobin', KT, q, dt, zt, TN, mood=mt, look=lt)
    for i, (t, x, y, r) in enumerate(marks): clash(c, V, x, y, Q - t, -8, r, 16, i + 3, y < 8); OA.shake(OA.pulse(Q, t, 2.2 if r > 16 else 1.2, 8))
def sm(c, V, K, who, q, t, d=1, cols=None): trail(c, V, P3.mv9([(a / P3.B, *r) for a, *r in K], t / P3.B, d, who)[0], d, lambda z: P3.mv9([(a / P3.B, *r) for a, *r in K], z / P3.B, d, who)[1], q, t, **(dict(HT=.97, l=44, cols=((20, 16, 50), (70, 110, 170), (170, 220, 255), (250, 255, 255))) if who == 'tobin' else {}), z=-4)
def duo1(c, u, q, T):   # neither looks at the other. Where one swings, the other is already under it
    t = [BB(i) for i in (1, 2, 3, 4)]; KC = [Cp(0, 6, 0, -104), Cp(t[0] - .25, 6, 0, -98), Cp(t[0], 6, 1, -84, 1), Cp(t[1] - .3, 1, 0, -80), Cp(t[1], 1, 1, -66, 1), Cp(t[1] + .3, 1, 1, -64), Cp(t[2] - .1, 8, 0, -66), Cp(t[2] + .1, 8, 1, -58, 1), Cp(t[3] - .25, 5, 0, -62), Cp(t[3], 5, 1, -50, 1), Cp(9, 5, 1, -50)]
    KT = [Tp(0, None, -60), Tp(t[0] - .1, 'duck', -44), Tp(t[0] + .25, 'duck', -40), Tp(t[1] - .12, 'low', -34), Tp(t[1] + .02, 'cut', -14, 0, 1), Tp(t[1] + .3, 'cut', -12), Tp(t[2] - .08, 'arch', -20), Tp(t[2] + .25, 'arch', -22), Tp(t[3] - .1, 'low', -18), Tp(t[3] + .04, 'up', 2, 0, 1), Tp(9, 'up', 2)]
    V = View(lerp(-8, 10, u), 17, .98 + .05 * u); both7(c, V, T, q, KC, KT, [(t[0], 2, 'flat'), (t[1], 0, 'down'), (t[2], 3, 'flat'), (t[3], 1, 'low')], ex=lambda q: EX + 8 * ease((q - t[1]) / .3), marks=((t[0], 6, 92, 20), (t[1], 30, 62, 20), (t[2], 8, 104, 22), (t[3], 44, 74, 24))); [sm(c, V, KC, 'corvin_bare', q, z) for z in (t[0], t[1], t[2] + .1, t[3])]; [sm(c, V, KT, 'tobin', q, z) for z in (t[1] + .02, t[3] + .04)]
def duo2(c, u, q, T):   # he jumps, and there is already something to land on
    t = [BB(i) for i in (1, 2, 3)]; fl = dict(K_[5][1], nh=(34, 50), fh=(-12, 46), ang=3, hip=(6, 40), lean=8); KC = [Cp(0, 6, 0, -92), Cp(t[0] - .3, 5, 0, -90), (t[0] - .05, {**CB, **fl, 'X': -84}), (t[0] + .12, {**CB, **fl, 'nh': (34, 46), 'X': -84}), (t[0] + .32, {**CB, **fl, 'nh': (34, 66), 'ang': 14, 'lean': 0, 'X': -84}, 1), Cp(t[1] + .3, 1, 0, -80), Cp(t[2] - .1, 1, 0, -70), Cp(t[2] + .05, 1, 1, -52, 1), Cp(9, 1, 1, -52)]
    KT = [Tp(0, None, -128), Tp(.28, None, -84), Tp(t[0] - .28, 'hop', -50, 74), Tp(t[0], 'duck', -12, 66), Tp(t[0] + .16, 'duck', -11, 62), Tp(t[0] + .5, 'low', 20, 150), Tp(t[1] - .05, 'low', 34, 158), Tp(t[1] + .08, 'cut', 42, 140, 1), Tp(t[1] + .45, 'hop', 34, 70), Tp(t[2] - .15, 'duck', 6, 0), Tp(t[2] + .3, 'low', -2), Tp(9, None, -2)]
    V = View(lerp(-26, 10, u), lerp(17, 42, ease(q / t[1])) - 25 * ease((q - t[1] - .3) / .4), .98); both7(c, V, T, q, KC, KT, [(t[0], 3, 'low'), (t[1], 2, 'up'), (t[2] + .05, 0, 'down')], ex=lambda q: EX + 10 * ease((q - t[1]) / .2), mt='sure7' if q < t[1] else 'fight', marks=((t[1] + .06, 66, 166, 30), (t[2] + .05, 24, 92, 24))); sm(c, V, KT, 'tobin', q, t[1] + .08); sm(c, V, KC, 'corvin_bare', q, t[2] + .05)
def bells7(c, u, q, T):   # one after another, until only one is dark
    n = 4 + int(np.clip(q / (B7 * 1.55) * 7.01, 0, 7)); LIT[0] = n; V = aim(-6, 74, 8.4 + .5 * u, 134); H7(c, V, T, 9); act(c, V, 'corvin_bare', -14, 1, T, 0, TN7(.7), 0, **{**CB, 'nh': (26, 74), 'fh': (-16, 50), 'ang': 60, 'lean': 4}, mood='stern', look=(.9, .1), wind=.6); OA.shake(.5)
def duo3(c, u, q, T):   # back to back, and round
    t = [BB(i) for i in (1, 1.5, 2, 2.5, 3, 4)]; KC = [Cp(0, 2, 0, -60), Cp(t[0] - .2, 2, 0, -56), Cp(t[0], 9, 1, -44, 1), Cp(t[1] + .05, 8, 0, -44), Cp(t[2], 8, 1, -38, 1), Cp(t[3] + .05, 6, 0, -40), Cp(t[4], 6, 1, -30, 1), Cp(t[4] + .25, 1, 0, -34), Cp(t[5] - .1, 1, 0, -30), Cp(t[5], 1, 1, -12, 1), Cp(9, 1, 1, -10)]
    KT = [Tp(0, 'low', -14), Tp(t[0] - .1, 'duck', -6), Tp(t[1] - .1, 'low', -2), Tp(t[1], 'up', 10, 0, 1), Tp(t[2], 'duck', 4), Tp(t[3] - .1, 'low', 6), Tp(t[3], 'cut', 18, 0, 1), Tp(t[4], 'arch', 6), Tp(t[5] - .3, 'low', 2), Tp(t[5], 'cut', 26, 0, 1), Tp(9, 'cut', 28)]
    V = View(lerp(8, 34, u), 15, 1.04 + .06 * u); ph = [(t[0], 2, 'flat'), (t[1], 1, 'low'), (t[2], 0, 'down'), (t[3], 3, 'low'), (t[4], 2, 'flat'), (t[5], 0, 'up'), (t[5], 2, 'up'), (t[5], 3, 'up')]; both7(c, V, T, q, KC, KT, ph, ex=lambda q: EX + 12 + 14 * ease((q - t[2]) / .2) + 34 * ease((q - t[5]) / .3), marks=((t[0], 36, 96, 20), (t[1], 48, 72, 16), (t[2], 40, 112, 22), (t[3], 56, 60, 16), (t[4], 44, 100, 20), (t[5], 78, 84, 44))); [sm(c, V, KC, 'corvin_bare', q, z) for z in (t[0], t[2], t[4], t[5])]; [sm(c, V, KT, 'tobin', q, z) for z in (t[1], t[3], t[5])]
    0 <= q - t[5] < .5 and OA.big_hit('focus', q - t[5], *V.at((80, 90), 0), 300)
def learns(c, u, q, T):   # it has understood. All four points turn to the smaller one
    c.save(); c.scale(4, 4); rad(c, 240, 130, 320, ('a83c44', '5c2048', '180a26'), [0, .5, 1.]); c.restore(); k = ease((q - .35) / .3); z = [np.array(a, float) * (1 - k) + np.array(b, float) * k for a, b in zip(REST7, ((26, 176, -18), (36, 116, 8), (58, 158, -12), (60, 110, 10)))]; evenfall(c, 860, 1560 + 20 * u, 8. + .4 * u, 1, T, dict(a=tuple((a[0], a[1]) for a in z), ang=tuple(a[2] for a in z), glow=1. + .3 * k, left={i: ease((q - .06 - .07 * (i > 0)) / .26) for i in (0, 2)})); OA.shake(1.4 * np.exp(-9 * max(0, q - .55)) * (q > .55)); OA.CAM['float_'] = .5
TK7 = .62
def takes7(c, u, q, T):   # four against the weaker one. And then there is somebody in front of him
    a = q - TK7; V = View(lerp(-10, -22, ease(a / .5)), 28, 1.2 + .08 * u); TN = H7(c, V, T, .9); st = ease((q - .25) / .28); rec = (1 - np.exp(-7 * max(0, a))) * 46
    efall(c, V, EX - 6, 0, 10, EK, T, -1, arms(q, [(TK7, i, 'down') for i in range(4)])); act(c, V, 'tobin', -78 - .9 * rec, 1, T, -2, TN, .5, **{**{k: v for k, v in TB.items() if k != 'h'}, **(dict(nh=(16, 40), fh=(-16, 40), lean=-14, hip=(-4, 36)) if q > .2 else {})}, mood='fight' if q < .3 else 'shock', look=(.9, .6), wind=.5); x = lerp(-150, -38, st) - rec
    if a < 0: act(c, V, 'corvin_bare', x, 1, T, 6, TN, .5, **{**(P2.walk(x / 66., 'corvin') if st < .95 else dict(hip=(-2, 40), nf=(-20, 0), ff=(17, 0))), **dict(nh=(22, 74), fh=(20, 92), ang=96, wind=.9)}, mood='stern', look=(.9, .4))
    else:
        k = ease(a / 1.); act(c, V, 'corvin_shirt', x, 1, T, 6, TN, .5, hip=(lerp(-10, -2, k), lerp(40, 25, k)), nf=(-21, 1), ff=(17, 0), nh=(lerp(18, 20, k), lerp(76, 50, k)), fh=(lerp(-22, 15, k), lerp(80, 44, k)), ang=lerp(110, 262, k), lean=lerp(-22, 12, k), head=lerp(-16, 14, k), mood='pain' if a < .7 else 'grim', look=(.7, -.3), wind=.9 - .6 * k)
        with big(c) as p:   # the black iron that nobody could scratch for a hundred years
            for i, (b, e, g, h) in enumerate(np.random.default_rng(21).uniform(0, 1, (19, 4))):
                vx, vy = -210 + 330 * b, 60 + 190 * e; y0 = 70 + 50 * g; y = y0 + vy * a - 260 * a * a; t_ = (vy + np.sqrt(vy * vy + 1040 * y0)) / 520; r = (b * 900 - 400) * min(a, t_) + 90 * h; X, Y = V.at((-38 - .3 * rec + vx * min(a, t_), max(2., y)), -6 - 10 * h); s = (5 + 6 * h) * V.s; p.part(p.path([(X + s * A(r + z)[0] * m, Y + s * A(r + z)[1] * m) for z, m in ((0, 1.1), (70, .8), (140, 1), (215, .9), (290, .7))], 0), 'night', 1.4, .7)
            [bellet_(p, V, i, a) for i in range(7)]
        clash(c, V, -22, 92, a, -8, 46, 24, 5); 0 <= a < .5 and OA.big_hit('focus', a, *V.at((-26, 92), 0), 340)
    OA.shake(OA.pulse(q, TK7, 6., 4)); 0 <= a < .07 and OA.POST.update(white=.85 - 10 * a)
def bellet_(p, V, i, a): from part3 import bellet; b, e = np.random.default_rng(i + 60).uniform(0, 1, 2); X, Y = V.at((-40 + (b * 220 - 120) * min(a, .9), max(3, 84 + 150 * e * a - 260 * a * a)), -14); bellet(p, X, Y, 2.3 * V.s ** .5, a < .5 + .1 * i, 200 * a * (b - .5))
def knee7(c, u, q, T):   # on one knee. He has nothing left to hold in front of the boy
    V = aim(-50, 74, 3.7 + .2 * u, 138); TN = H7(c, V, T, 6); act(c, V, 'corvin_shirt', -50, 1, T, 0, TN, .3, hip=(-2, 24), nf=(-19, 1), ff=(17, 0), nh=(21, 50), fh=(15, 44), ang=266, lean=12 + 1.5 * np.sin(q * 4), head=lerp(16, -2, ease((q - .5) / .4)), mood='grim' if q < .6 else 'call5' if 'call5' in AN.MOOD else 'stern', look=(.8, .2), wind=.3)
def alone7(c, u, q, T):   # his body is the one of the first morning. He can't lift it any more
    V = View(18, 26, 1.24 + .1 * u); TN = H7(c, V, T, 1.); efall(c, V, 112, 0, 40, EK, T, -1, arms(0)); up = 26 * np.exp(-((q - .62) / .26) ** 2) + 14 * np.exp(-((q - 1.25) / .2) ** 2); j = 1.3 * np.sin(q * 46) * (up > 2); act(c, V, 'tobin', -32, 1, T, 0, TN, .5, hip=(-1, 38 - 2 * u), nf=(-13, 0), ff=(13, 0), nh=(20 + .5 * j, 30 + .7 * up + j), fh=(14 + .5 * j, 27 + .7 * up + j), ang=-50 + 1.9 * up + 2 * j, lean=10 - .4 * up, head=7, mood='weak7', look=(.8, -.1 + .4 * (up > 8)), wind=.4)
KN = (.55, 1.18, 1.80)   # knock. Knock. And the third time something gives
def knock7(c, u, q, T, sw=-1.):   # a small light is hitting the glass from inside, always at the same spot. She has a hammer arm
    h = max([float(np.exp(-((q - t) / .05) ** 2)) for t in KN]); w = max([ease((q - t + .32) / .24) * (q < t) for t in KN] + [0]); G = (255, 252, 226); k = 1 + .14 * u; X, Y = 250., 138.
    with big(c) as p:
        rad(c, 240, 130, 320, ('4a1c44', '2a1036', '0c0618'), [0, .5, 1.]); c.save(); c.translate(240, 135); c.scale(k, k); c.translate(-240, -135)
        for s_ in (-1, 1): p.part(p.path([(X + s_ * 118, -40), (X + s_ * 96, 40), (X + s_ * 104, 130), (X + s_ * 88, 220), (X + s_ * 112, 320), (X + s_ * 340, 320), (X + s_ * 340, -40)], 1), 'dusk', 9, 2)   # its robe stands open
        p.glow(X, Y, 190, (255, 150, 60), .55 + .2 * h); gl = p.path([(X - 34, 52), (X + 34, 52), (X + 58, 120), (X + 46, 206), (X - 46, 206), (X - 58, 120)], 1); p.part(gl, ((70, 30, 30), (150, 66, 34), (196, 96, 40), (255, 190, 90)), 3, 1.4); p.clip(gl); sx, sy = X - 6 + 9 * w - 13 * h, Y + 6 - 6 * w; p.glow(sx, sy, 84 + 34 * h, (255, 226, 140), .95)
        c.save(); c.translate(float(sx), float(sy)); c.scale(-1.42, 1.42); p.fill(p.path([(-6, -27), (-17, -19 + 2 * np.sin(T * 5)), (-16, -4), (-5, -13)], 1), (255, 226, 150)); p.dot(0, -22, 8.5, G); p.fill(p.path([(-6, -13), (6, -13), (8, 8), (12, 22), (-13, 22), (-8, 8)], 1), G); p.stroke([(-4, 20), (-6, 34)], 4, G); p.stroke([(5, 20), (8, 34)], 4, G); p.stroke([(-5, -10), (-13, 0), (-8, 7)], 3.6, G)
        ha = lerp(125, 2, h) if h > .02 else lerp(10, 125, w); E_ = np.array([4, -9.]) + 13 * np.array([np.cos(np.radians(ha)), -np.sin(np.radians(ha))]); e2 = E_ + 8 * np.array([np.cos(np.radians(ha + 30)), -np.sin(np.radians(ha + 30))]); p.stroke([(4, -10), tuple(E_)], 4.2, G); p.stroke([tuple(E_ - .4 * (e2 - E_)), tuple(e2)], 2.2, (255, 214, 120)); n_ = np.array([-(e2 - E_)[1], (e2 - E_)[0]]) / 8; p.stroke([tuple(e2 - 4.6 * n_), tuple(e2 + 4.6 * n_)], 5., (255, 240, 190), 1, 0); c.restore(); p.c.restore()
        gx, gy = X - 46, Y - 12   # the spot
        for i, (t, L) in enumerate(((KN[0], [(0, 0), (-3, -5)]), (KN[1], [(0, 0), (8, -10), (6, -20)]), (KN[1], [(0, 0), (9, 7)]), (KN[2], [(0, 0), (-5, 9), (4, 20), (0, 34)]), (KN[2], [(9, 7), (17, 10), (20, 21)]), (KN[2], [(6, -20), (14, -30), (12, -42)]), (KN[2], [(0, 0), (-7, -12), (-4, -26)]))): q > t and (p.stroke([(gx + a, gy + b) for a, b in L], 2.6, (80, 30, 30), .9), p.stroke([(gx + a, gy + b) for a, b in L], 1.2, (255, 252, 230)))
        for s_ in (-1, 1): [p.part(p.tube([(X + s_ * 104, y - 18), (X + s_ * 66, y - 4), (X + s_ * (20 if s_ > 0 or j_ else 62), y + 10)], (7, 5.4, 2.4)), 'bone_', 2.4, 1.) for j_, y in enumerate((126, 64, 168, 206))]
        if sw >= 0:
            import knights; c.save(); c.translate(float(lerp(-210, gx - 131, sw)), float(lerp(gy + 92, gy + 15, sw))); c.rotate(float(lerp(-24, -6, sw))); c.scale(2.95, -2.95); knights.crooked(AN.Pen(c, -1, .4)); c.restore(); p.part(p.tube([(X - 104, 108), (X - 82, 118), (X - 62, 136)], (7, 5.4, 2.4)), 'bone_', 2.4, 1.)   # round the crooked rib
        p.part(p.path([(X - 42, 54), (X + 42, 54), (X + 28, 36), (X - 28, 36)], 0), 'horn_', 2, 1.); p.part(p.path([(X - 50, 204), (X + 50, 204), (X + 56, 220), (X - 56, 220)], 0), 'horn_', 2, 1.)
        for t in KN: 0 <= q - t < .45 and (p.stroke([(gx + (8 + 190 * (q - t)) * np.cos(z), gy + (8 + 190 * (q - t)) * np.sin(z)) for z in np.linspace(0, 6.3, 50)], 3.4 - 6 * (q - t), (255, 250, 226), .9 - 2 * (q - t)), FX.star(p, gx, gy, 24 * np.exp(-9 * (q - t)), 4, (255, 255, 240)))
        c.restore()
    OA.shake(sum(2.6 * np.exp(-14 * (q - t)) for t in KN if q > t))
def there7(c, u, q, T): V = aim(-30, 80, 5. + .35 * u, 134); TN = H7(c, V, T, 8); act(c, V, 'tobin', -30, 1, T, 0, TN, 0, nh=(20, 40), fh=(14, 38), lean=6, head=-5 * ease(q / .2), mood='mad7' if says(0, T) else 'sees7', look=(.9, .5), wind=.5)
FO = 1.0
def four7(c, u, q, T):   # move one. A cut from above, four times over. He turns his hip, and it goes past his nose
    t = q if q < FO - .12 else FO - .12 + (q - FO + .12) * .22 if q < FO + .55 else FO + .0274 + (q - FO - .55); a = t - FO; V = View(lerp(20, 2, ease(q / FO)), 27, lerp(1.16, 1.34, ease((q - .5) / .6))); TN = H7(c, V, T, 1.1); efall(c, V, 84, 0, 12, EK, T, -1, arms(t, [(FO, i, 'down') for i in range(4)])); k = ease((t - FO + .34) / .28); x = -34 - 4 * k
    act(c, V, 'tobin', x, 1, T, -4, TN, .5, **{**{n: v for n, v in TB.items() if n != 'h'}, 'hip': (lerp(-1, -11, k), lerp(38, 42, k)), 'lean': lerp(9, -19, k), 'twist': -1.1 * k, 'nh': (lerp(20, -17, k), lerp(34, 52, k)), 'fh': (lerp(14, 16, k), lerp(30, 62, k)), 'ang': lerp(-44, 166, k), 'nf': (lerp(-13, -20, k), 0), 'ff': (13, 0), 'head': lerp(5, -7, k)}, mood='weak7' if t < FO - .35 else 'steady', look=(.9, .7 - .7 * k), wind=.4 + .5 * k)
    if a > 0: [(clash(c, V, tip7(i, 'down', 84)[0] + 8, 3, (a - .02 * i) * 1., -4 - 6 * i, 17, 8, i, 1)) for i in range(4)]; OA.shake(4 * np.exp(-5 * a))
TH7 = .78
def go7(c, u, q, T):   # a back to stand on, and two arms that have thrown the same sword for a hundred years
    a = q - TH7; V = View(lerp(-46, -26, u), lerp(20, 92, ease((q - .55) / .45)), 1.26 - .16 * ease(a / .3)); TN = H7(c, V, T, 1.); efall(c, V, 128, 0, 30, EK, T, -1, arms(1.1, [(1., i, 'down') for i in range(4)])); k = ease((a + .12) / .16); w = ease((q - .3) / .3)
    act(c, V, 'corvin_shirt', -66, 1, T, 4, TN, .5, hip=(lerp(-2, 2, k), lerp(25, 46, k)), nf=(-19, 0), ff=(16, 0), nh=(lerp(18, 20, k), lerp(34, 104, k)), fh=(lerp(10, 12, k), lerp(34, 106, k)), lean=lerp(18, -6, k), head=-10 * k, mood='mad7' if says(1, T) else 'stern', look=(.8, .6), wind=.5)
    X0 = -66 + 15 * 1.38; x = lerp(-128, X0, ease(q / .42)); h = lerp(0, 34 * 1.38 + 4, ease((q - .22) / .24)); h = h if a < -.12 else lerp(50, 150, k) if a < .04 else 150 + 150 * (a - .04) - 90 * (a - .04) ** 2; x += 110 * max(0, a); P_ = {**(P2.walk(x / 47., 'tobin') if q < .22 else T_['hop'] if q < .42 else T_['duck'] if a < -.05 else dict(T_['low'], nf=(-16, -2), ff=(-6, 8), lean=20))}
    act(c, V, 'tobin', x, 1, T, -4, TN, .4 * max(.2, 1 - h / 120), **(lambda p: up9(p, h))({**{n: v for n, v in TB.items() if n != 'h'}, **{n: v for n, v in P_.items() if n in TB and n != 'h'}}), mood='fight', look=(.9, .6), wind=1.); a > 0 and (puff(c, V, -66, a / .8, 26, 0, 4), OA.shake(3 * np.exp(-6 * a)))
def fly7(c, u, q, T):   # the sun is one last thin line. Everything stands still
    V = View(20 + 8 * u, 108, 1.62 + .1 * u); TN = H7(c, V, T, 2.2); efall(c, V, 92, 0, 16, EK, T * .3, -1, arms(1.04, [(1., i, 'down') for i in range(4)], 1.2)); k = ease(u); act(c, V, 'tobin', lerp(-34, -14, u), 1, T, -4, TN, 0, **up9({**{n: v for n, v in TB.items() if n != 'h'}, 'nf': (-18, 12), 'ff': (10, 24), 'hip': (-2, 44), 'lean': lerp(-16, -6, k), 'twist': -1.1, 'nh': (-21, lerp(44, 50, k)), 'fh': (26, 70), 'ang': lerp(196, 176, k)}, lerp(74, 90, u)), mood='steady', look=(.9, .0), wind=1.)
    with big(c) as p: [p.dot(40 + 400 * a, 30 + 220 * b + 3 * u * g, .8 + 2 * g, ((120, 60, 60), (255, 200, 130))[i % 2], .9) for i, (a, b, g) in enumerate(np.random.default_rng(5).uniform(0, 1, (46, 3)))]
    OA.CAM['float_'] = .3
def face7(who, x, y, i, side):   # the loudest picture of the film, one half each
    def f(c, T, q): V = aim(x, y, 5.2 + .5 * q, 138); c.save(); c.scale(4, 4); rad(c, 240, 140, 330, ('ffe6a0', 'ff8c40', '8c2848', '200a28'), [0, .3, .7, 1.]); c.restore(); act(c, V, who, x, side, T, 0, TN7(.9), 0, **(dict(nh=(25, 58), fh=(18, 54), ang=64, lean=7, head=-4) if who == 'tobin' else dict(nh=(30, 60), fh=(20, 60), lean=6, head=-8)), mood='mad7', look=(.9, .2), wind=1.)
    return f
def bell12(c, u, q, T):   # TWELFTH BELL!
    c.clear(C4((20, 8, 30))); d = 26 * np.exp(-8 * q)
    for f, pts, dx in ((face7('tobin', -2, 78, 2, 1), [(0, 0), (1120, 0), (800, 1080), (0, 1080)], -380 - 8 * d), (face7('corvin_shirt', 0, 110, 3, 1), [(1140, 0), (1920, 0), (1920, 1080), (820, 1080)], 450 + 8 * d)): m = skia.Path(); m.addPoly([skia.Point(*z) for z in pts], True); c.save(); c.clipPath(m, True); c.translate(dx, 0); c.scale(1, 1); f(c, T, q); c.restore()
    with big(c) as p: p.stroke([(283, -4), (203, 274)], 3.4, (255, 250, 230)); FX.streaks(p, T, 200, 16, a=.35)
    OA.shake(3.4 * np.exp(-2. * q) + .8); q < .08 and OA.POST.update(white=.9 - 10 * q)
CU = .34
def fits7(c, u, q, T):   # the crooked sword goes round the crooked rib, as no straight one could
    k = float(np.clip(q / CU, 0, 1)) ** 2; knock7(c, .6, 2.4, T, k); a = q - CU
    with big(c) as p:
        a < 0 and FX.streaks(p, T, 200, 12, a=.3)
        if a > 0: X, Y = 200., 126.; p.glow(X, Y, 300 * ease(a / .2), (255, 250, 220), .9); FX.star(p, X, Y, 150 * ease(a / .1), 8, (255, 255, 240)); [p.stroke([(X, Y), (X + 50 * np.cos(z), Y + 50 * np.sin(z)), (X + 110 * np.cos(z + .16), Y + 110 * np.sin(z + .16)), (X + 210 * np.cos(z + .04), Y + 210 * np.sin(z + .04))], 1.8, (255, 255, 246), 1, 0) for z in np.linspace(0, 6.28, 10)[:-1] + .3]
    a > 0 and OA.shake(5)
def light7(c, u, q, T):   # 80 milliseconds of nothing. Then it rings
    if q < .084: c.clear(C4((0, 0, 0))); return
    a = q - .084; V = View(10, lerp(46, 34, u), lerp(1.1, .94, ease(a / 1.2))); H7(c, V, T, 1.); al = 1 - ease((a - .5) / .8)
    if al > .02: c.saveLayer(None, skia.Paint(Alphaf=float(al))); efall(c, V, 92, 8 * a, 10, EK * (1 + .1 * a), T, -1, arms(0, (), 1.6, ((-58, 168, 130), (-60, 130, 160), (58, 170, 50), (60, 130, 20)))); c.restore()
    with big(c) as p:
        X, Y = V.at((92, 112 * EK), 0); p.glow(X, Y, 260, (255, 232, 160), .9 * np.exp(-.7 * a)); [p.fill(p.path([(X, Y), (X + 520 * np.cos(z + .1 * a), Y + 520 * np.sin(z + .1 * a)), (X + 520 * np.cos(z + .09 + .1 * a + .03 * (i % 3)), Y + 520 * np.sin(z + .09 + .1 * a + .03 * (i % 3)))]), (255, 244, 190), .5 * np.exp(-.9 * a)) for i, z in enumerate(np.linspace(0, 2 * np.pi, 15)[:-1])]; [p.stroke([(X + R_ * np.cos(w), Y + R_ * np.sin(w)) for w in np.linspace(0, 6.3, 60)], 5 * (1 - e_) + .6, (255, 250, 220), .8 * (1 - e_)) for z in (0, .3, .6, .9) if 0 < a - z < 1.2 for e_ in ((a - z) / 1.2,) for R_ in (20 + 400 * ease(e_ * .9 + .1),)]
        for i, (b, e, g) in enumerate(np.random.default_rng(31).uniform(0, 1, (60, 3))): t = min(1, a / (1.1 + .8 * e)); w = ease(t); x1, y1 = V.at((-250 + 520 * b, 30), 60 - 60 * g); p.dot(X + (x1 - X) * w, Y + (y1 - Y) * w - 130 * np.sin(np.pi * w) * (.4 + g), 1.6 + 2 * g, (255, 246, 200), 1)
    OA.shake(7 * np.exp(-2. * a)); a < .3 and OA.POST.update(white=.95 - 3.2 * a)
OLD7 = (('mason', -160, 60, -1), ('weaver', -118, 74, 1), ('baker', -76, 52, 1), ('lass', 44, 62, -1), ('miller', 84, 50, -1), ('dyer', 126, 70, -1), ('clerk', 166, 54, -1)); SEP7 = (((240, 200, 130), .30), ((120, 80, 70), .20), ((60, 30, 50), .24))
def home7(c, u, q, T):   # a hundred years of evenings, and here they stand, blinking, in their old clothes
    V = View(lerp(-14, 6, u), 14, 1.26); H7(c, V, T, .5); W = [w for w in OLD7 if w[0] in SR.WHO3]
    for i, (w, x, z, d) in enumerate(W): k = ease((q - .1 * i) / .55); h = 40 * (1 - k) ** 2; act(c, V, w, x, d if q < 1.1 + .1 * i else -d, T + i, z, (((255, 244, 190), .9 * (1 - k) + .12), ((255, 220, 140), .9 * (1 - k) + .12), ((60, 30, 50), .24)), .4 * k, **up9(dict(STAND, nh=(14, lerp(46, 62, k * (1 - ease((q - 1.) / .5)))), fh=(-6, 44), mood='wow' if q < 1.2 else 'warm', hip=(0, 43)), h), look=(.7, .3))
    act(c, V, 'tobin', -30, 1, T, 0, TN7(.6), .5, hip=(0, 27), nf=(-17, 1), ff=(16, 0), nh=(18, 30), fh=(8, 40), ang=-34, mood='wow', look=(.8, .4), lean=3, wind=.3)
    with big(c) as p: PL.bokeh(p, T, 0, (255, 240, 180), 46, .9)
BX7 = 8.
def boyc(c, V, T, n, q, tb='who7_', tc='wet7', hug=0., head=0.): H7(c, V, T, n); act(c, V, 'corvin_shirt', -34, 1, T, 6, TN7(.8), .4, **(dict(hip=(0, 20), nf=(-16, 1), ff=(14, 0), lean=14, nh=(lerp(18, 30, hug), lerp(44, 34, hug)), fh=(lerp(8, 29, hug), lerp(40, 41, hug)), head=6 + head)), mood=tc, look=(.9, -.2), wind=.2); act(c, V, 'boy9', lerp(BX7 + 12, BX7, hug), -1, T, 0, TN7(.8), .4, nh=(lerp(9, 16, hug), lerp(42, 56, hug)), fh=(-4, 42), lean=lerp(-2, 9, hug), mood=tb, look=(.8, .4 if not hug else 0), head=-6 * (1 - hug), wind=.1)
def boy7(c, u, q, T): boyc(c, aim(-8, 62, 3.9 + .25 * u, 128), T, 6, q, 'who7' if says(4, T) else 'who7_', 'wet7')
def hold7(c, u, q, T): boyc(c, aim(-16, 62, 4.1 + .25 * u, 128), T, 7, q, 'still_s', 'wet7_s' if q > .6 else 'wet7', ease((q - .05) / .3), 6 * ease(q / .5))
BT7 = .36
def smut(p, w, t_):   # soot, and only where a hand or a hammer puts it
    [p.dot(x, y, a, (54, 44, 54), .62, b) for x, y, a, b in ((-3.4, -3.2, 2.3, 1.5), (6.4, -5.6, 1.9, 1.2), (1.6, 4.4, 2.8, 1.1), (3.4, -9.4, 1.6, .9), (-5.4, 1.4, 1.3, 2.))]; [p.stroke([(a, b), (a + 2.6, b - 1.)], .7, (54, 44, 54), .6) for a, b in ((4.6, -2.6), (-2.6, -6.4))]
def smut2(p, nk, U, sd, hc, hu, hs, hip, w, t_, k): [p.dot(*(hip + sd * a + U * b), r, (40, 34, 46), .5, r * .7) for a, b, r in ((3, 20, 3.4), (-3, 12, 2.8), (5, 6, 2.2), (0, -9, 3.6), (6, -14, 2.6))]
def soot(c, V, T, x, d, **q):   # black as coal, furious, alive
    o = KIT['elin']; KIT['elin'] = dict(o, over=both(o.get('over'), both(smut2, on2(smut)))); act(c, V, 'elin', x, d, T, q.pop('z', 0), TN7(.6), .5, **q); KIT['elin'] = o
def boot7(c, u, q, T):   # it knows the way by itself
    V = aim(-12, 76, 3.2 + .1 * u, 138); TN = H7(c, V, T, 5); a = q - BT7; j = np.exp(-7 * max(0, a)) * (a > 0); act(c, V, 'tobin', -14, -1, T, 0, TN, .4, nh=(12, 44 - 2 * j), fh=(0, 42), lean=4 + 12 * j, head=14 * j, mood='wow' if a < 0 else 'pain' if a < .3 else 'who7', look=(.5, .1) if a < .3 else (-.5, .5))
    with world(c, V, 0, -6) as p: k = q / BT7; x, y = (lerp(66, -4, k), lerp(70, 92, k) + 18 * np.sin(np.pi * k)) if a < 0 else (-4 + 46 * a, max(7, 92 + 70 * a - 300 * a * a)); part1.boot9(p, x, y, 620 * q, .95)
    0 <= a < .3 and clash(c, V, -8, 89, a, -8, 13, 6, 3); OA.shake(OA.pulse(q, BT7, 1.8, 8))
def elin7(c, u, q, T): V = aim(30, 72, 3.5 + .25 * u, 132); H7(c, V, T, 6); t = says(5, T); soot(c, V, T, 30, -1, nh=(20 + 2 * np.sin(q * 15) * t, 66 + 5 * np.sin(q * 11) * t), fh=(-15, 52), lean=7, mood='mad7' if t else 'mad7_', look=(.9, .2), wind=.3, nf=(-13, 0), ff=(13, 0), head=2 * np.sin(q * 9) * t)
def thanks7(c, u, q, T):   # she doesn't know why he is crying
    h = TK[6] + .55; k = ease((q - h) / .3); V = aim(lerp(0, 8, k), 76, lerp(4.2, 3.6, k), 136); TN = H7(c, V, T, 7); soot(c, V, T, 36, -1, z=4, nh=(lerp(12, 20, k), lerp(46, 62, k)), fh=(-4, 44), mood='mad7_' if q < .4 else 'wow' if q < h + .5 else 'warm', look=(.8, .1), lean=-3 * k); act(c, V, 'tobin', lerp(-16, 12, k), 1, T, 0, TN, .4, nh=(lerp(12, 26, k), lerp(44, 62, k)), fh=(lerp(0, 24, k), lerp(42, 54, k)), lean=10 * k, head=5 * k, mood='wet7_t' if says(6, T) else 'wet7_s', look=(.9, .1), wind=.1)
    with big(c) as p: PL.bokeh(p, T, 0, (255, 230, 170), 36, .8)
B8 = AN.BUILD['lad'] if 'lad' in AN.BUILD else AN.BUILD['tobin']; SR.person('boy9', *[SR.WHO3['lad'][0]] * 0, 'nut_', SR.SHORT, SR.FRINGE, AN.IRIS['corvin'], (.74,) + tuple(AN.BUILD['tobin'][1:]), dict(AN.WEAR['tobin'], top='cream', sl='cream', col='red'), 0, 1); KIT['boy9'] = dict(under=quilt)
S7 = [('dusk7', 2.6, dusk7), ('see7', BB(2.5), see7), ('duo1', BB(4.5), duo1), ('duo2', BB(3.6), duo2), ('bells7', BB(1.9), bells7), ('duo3', BB(4.9), duo3), ('learns', BB(1.8), learns), ('takes7', 2.1, takes7), ('knee7', 1.25, knee7), ('alone7', 1.85, alone7), ('knock7', 2.5, knock7), ('there7', max(.8, TK[0] + .3), there7), ('four7', 2.1, four7), ('go7', 1.35, go7), ('fly7', 1.5, fly7), ('bell12', max(TK[2], TK[3]) + .2, bell12), ('fits7', .62, fits7), ('light7', 2.4, light7), ('home7', 2.2, home7), ('boy7', TK[4] + .7, boy7), ('hold7', 1.8, hold7), ('boot7', .95, boot7), ('elin7', TK[5] + .35, elin7), ('thanks7', TK[6] + 2.2, thanks7)]
part1.KEYW.update({'there', 'go', 'boy', 'twelfth', 'bell', 'old', 'not', 'die', 'thank'})
import gore9; I7 = lambda t, x, h, k, d=1: (t, x, h, d, k, 'ink'); Q = BB
gore9.dress(S7, {'duo1': [I7(Q(2), 62, 70, 1.), I7(Q(4), 74, 78, 1.5)], 'duo2': [(-3., 84, 0, 1, 1., 'ink'), I7(Q(2) + .06, 84, 164, 1.8), I7(Q(3) + .05, 50, 92, 1.)], 'duo3': [(-3., 100, 0, 1, 1.5, 'ink'), (Q(1), -2, 84, -1, .5)] + [I7(Q(t), 70 + 8 * i, h, 1 + .2 * i) for i, (t, h) in enumerate(((1.5, 72), (2.5, 60), (4, 84)))],
    'takes7': [(TK7, -20, 92, -1, 2., 'kill'), (TK7 + .05, -20, 74, -1, 1.5)], 'knee7': [(.05, -44, 40, 1, .3)], 'four7': [(-3., -70, 0, -1, 1.6)], 'light7': [(-3., -80, 0, -1, 1.5)]},
    {**{n: {'tobin': .5, 'corvin_bare': .4} for n in ('duo1', 'duo2')}, 'duo3': {'tobin': .6, 'corvin_bare': .6}, 'takes7': {'tobin': .6, 'corvin_bare': (TK7, 1.3), 'corvin_shirt': (TK7, 1.3)}, 'knee7': {'corvin_shirt': 1.4}, **{n: {'tobin': .8, 'corvin_shirt': 1.1} for n in ('alone7', 'there7', 'four7', 'go7', 'fly7', 'bell12', 'light7', 'home7', 'boy7', 'hold7', 'boot7', 'elin7', 'thanks7')}, 'boy7': {'corvin_shirt': .48}, 'hold7': {'corvin_shirt': .48}},
    {'duo3': [(Q(4), 'evenfall', 0, 1, dict(v=(-52, 190, 640))), (Q(4) + .05, 'evenfall', 2, 1, dict(v=(66, 230, -560)))], 'light7': [(.10 + .07 * i, 'evenfall', j, 1, dict(v=((-90, 200, 380), (120, 260, -420), (-60, 120, 300), (80, 150, -300))[i], fade=(.45, .6))) for i, j in enumerate((0, 2, 1, 3))]},
    {'duo1': [(Q(2.35), Q(2.85), 'corvin_bare')], 'duo2': [(Q(1.25), Q(1.8), 'tobin')], 'duo3': [(Q(3.2), Q(3.8), 'corvin_bare')], 'takes7': [(.92, 1.45, 'corvin_shirt')]})   # the light took the worst of it: no gore next to the child
import faces9; faces9.hero(S7, '7')
R7 = Reel(S7, TK, lambda r: [(r.st('there7') + .1, 0), (r.st('go7') + TH7 - .25, 1), (r.st('bell12') + .05, 2), (r.st('boy7') + .35, 4), (r.st('elin7') + .1, 5), (r.st('thanks7') + .45, 6)])
if __name__ == '__main__':
    def mix(w): import mix7; mix7.mix(w, sys.modules['__main__'])
    R7.main(mix)
