# "He gives him the arrow back" and "Runa opens the window" of SCRIPT_3.md, 10:45 to 11:20. VOSS misses for the first time in a thousand years; RUNA has known the name all along. Five seals.
# f(c, u, q, T) as everywhere.   python3 visit.py = self-check
from arrows import *
import arrows as AR_, temple as TP
VW, DW = -50, 44   # where VOSS and DAIN stand
KN = P(hip=(0, 23), lean=14, nf=(17, 0), ff=(-19, 0), head=10, prop=None)
dan = lambda c, V, x, d, p, T, **k: da(c, V, x, d, p, T, seals=5, hat_=0, lan=0, **k)
def bow_(c, V, x):   # his bow, where he let it fall
    with world(c, V, x) as p: c.save(); c.translate(0, 7); AN.weapon(AN.Pen(c, -1, .8), 'voss'); c.restore()
def v_back(c, u, q, T):   # DAIN: Go on. You never miss. He holds it out, feathers first
    a = .6; k = ease((q - a - d_(69) * .3) / .8); g = sm_(.05, .4, q); V = aim(lerp(0, -1, k), lerp(54, 58, k), lerp(1.7, 2.1, k)); roofs(c, V, T, .5 * np.exp(-q * 5), tower=-300)
    vo(c, V, VW - 7 * sm_(.0, .35, q), 1, dict(P(), nh=(12, 46), fh=(-4, 42), ang=80, draw=None, hip=(-3, 42), nf=(12, 0), ff=(-16, 0), lean=-9, mood='scared', look=(.8, .2), head=-4), T)
    da(c, V, DW, -1, dict(P(), hold=lambda p, t, w: A2(p, (24, 0), (-21, 0), 1.), ang=0, nh=(lerp(18, 30, g), lerp(44, 55, g)), nf=(9, 0), ff=(-9, 0), look=(.9, 0), mood='talk' if talk_(69, T) else 'grim', blink=1.0 < q < 1.08, wind=.12), T, seals=5, hat_=0, lan=0); rain(c, V, T)
def v_aim(c, u, q, T):   # three steps. A child could hit him. His hands shake
    sh = 1.7 * np.sin(q * 47) + .8 * np.sin(q * 31); V = aim(lerp(0, VW - 2, ease((q - .9) / 1.)), lerp(54, 66, ease((q - .9) / 1.)), lerp(1.7, 3.1, ease((q - .9) / 1.))); roofs(c, V, T, tower=-300)
    dan(c, V, DW, -1, dict(P(), nh=(6, 41), fh=(-5, 41), nf=(8, 0), ff=(-8, 0), look=(.9, 0), mood='calm', wind=.1), T)
    vo(c, V, VW, 1, dict(P(), **bowp(3 + sh * .6, min(1., .2 + q / 1.1) + .015 * sh, (0, 64)), hip=(-3, 42), nf=(14, 0), ff=(-16, 0), lean=-4, mood='focus' if q < .9 else 'scared', look=(.9, .1), blink=1.5 < q < 1.58, wind=.3), T); rain(c, V, T)
def v_miss(c, u, q, T):   # it goes past
    H = .55; V = aim(4 + 6 * u, 58, 1.75 + .2 * u); roofs(c, V, T, tower=-300); t = q - H; s = 230 * max(0, t) + 900 * max(0, t - .7); e = A(37); m = v2(VW + 30, 78) + e * s; sh = np.sin(q * 50) * (q < H)
    with world(c, V, 0) as p: 0 < t < 1.1 and (FX.plus(p, p.path([m - e * min(90, s), m + (0, 1.3), m + e * 20, m - (0, 1.3)], 0), (150, 240, 190), .4, 1.2), A2(p, m - e * 24, m + e * 21, 1.05))   # high over him, sky between
    pas = np.exp(-((m[0] - DW) / 40) ** 2); dan(c, V, DW, -1, dict(P(), nh=(6, 41), fh=(-5, 41), nf=(8, 0), ff=(-8, 0), look=(.9, 0), mood='calm', wind=.1 + .9 * pas), T)
    vo(c, V, VW, 1, dict(P(), **(bowp(3 + sh + 34 * sm_(H - .12, H, q), .97, (0, 64)) if q < H else dict(nh=(26, 76 - 18 * ease(t - .5)), fh=(lerp(-8, 2, ease(t / .3)), 62 - 6 * ease(t - .5)), ang=99, draw=None)), hip=(-3, 42), nf=(14, 0), ff=(-16, 0), lean=-4, mood='scared' if q < H + .8 else 'shock', look=(.9, .2), wind=.3), T)
    rain(c, V, T)
def v_hands(c, u, q, T):   # he looks at his hands, and they are old hands
    V = aim(0, 40, 2.2)
    with soft(c, 12): roofs(c, V, T, tower=None)
    old = ease((q - .8) / 1.5); sh = 1.6 * np.sin(q * 41); c.save(); c.scale(4, 4); c.translate(240, 176 - 6 * u); c.scale(1.05 + .06 * u, -1.05 - .06 * u); p = AN.Pen(c, -1, .8); F = lambda P_, r, m='skin': p.part(p.tube([v2(*o) for o in P_], r), m, 3, 1.)
    for s in (-1, 1):
        o = v2(s * 76, -24 + s * sh); F([o + (s * 74, -150), o + (s * 40, -92), o + (s * 20, -52)], (40, 34, 29), 'green'); F([o + (s * 36, -84), o + (s * 20, -48)], (31, 28), 'wrap')
        F([o + (s * 26, -18), o + (s * 50, 8), o + (s * 58, 32)], (12, 10.4, 7.6)); L_ = (50, 60, 56, 44)
        for j in range(4): b = o + (s * (23 - 15.4 * j), 18); F([b, b + (s * (3 - 3 * j), L_[j] * .28), b + (s * (3 - 3 * j), L_[j] * .5), b + (s * (2 - 3.5 * j), L_[j] * .76), b + (s * (1 - 4 * j), L_[j])], [w - .3 * j - n_ * old for w, n_ in zip((8.6, 8.4, 8.2, 7.4, 6.4), (1.2, 2.9, .2, 2.4, 1.2))])
        p.part(p.path([o + (s * a, b) for a, b in ((34, -6), (28, 22), (0, 27), (-28, 22), (-32, -8), (-22, -46), (4, -56), (26, -44))], 1), 'skin', 4, 1.2); [p.stroke(p.path([o + (s * a, b) for a, b in l], 1, False), 1.3, M['skin'][0], .75) for l in ([(28, 8), (8, 14), (-18, 6)], [(26, -4), (4, 2), (-22, -10)], [(16, 4), (10, -18), (14, -38)])]
        if old > .02:
            K = lambda l, w=1.: p.stroke(p.path([o + (s * a, b) for a, b in l], 1, False), w, M['skin'][0], .8 * old); [K([(23 - 15.4 * j + (3 - 3 * j) * f - 6, 18 + L_[j] * f + 1.), (23 - 15.4 * j + (3 - 3 * j) * f, 18 + L_[j] * f - 1.4), (23 - 15.4 * j + (3 - 3 * j) * f + 6, 18 + L_[j] * f + 1.)]) for j in range(4) for f in (.36, .42, .68, .73)]
            [K(l) for l in ([(-26, 14), (-10, 20), (6, 18)], [(-28, -2), (-12, -6), (2, -14)], [(-24, -18), (-8, -22), (8, -30)], [(24, -12), (18, -26), (20, -40)], [(-16, -34), (0, -38), (14, -46)], [(30, 6), (22, -2), (24, -16)], [(44, 6), (49, 3), (55, 5)], [(47, 14), (53, 12), (59, 14)])]; [p.dot(*(o + (s * a, b)), r, (120, 70, 50), .42 * old, .6) for a, b, r in ((-18, -26, 3.2), (12, -30, 2.4), (-6, 8, 2.), (20, -20, 1.8))]
    c.restore()
    with big(c) as p: r = np.random.default_rng(4); [p.fill(p.tube([(x * 480, y_), (x * 480 - 2, y_ - 24)], (1., .4)), (214, 234, 255), .5) for x, g in r.uniform(0, 1, (34, 2)) for y_ in ((g * 330 + T * 620) % 330,)]
def v_hello(c, u, q, T):   # DAIN: Tell Aldric I said hello. He says it in passing
    a = 1.15; x = 42 - 62 * q; g = 1; V = aim(lerp(-22, -74, ease(u)), 54, 2.0 + .1 * ease(u)); roofs(c, V, T, tower=-330); bow_(c, V, VW + 20); vo(c, V, VW - 16, 1, dict(KN, nh=(20, 42), fh=(15, 40), prop=1, ang=0, draw=None, hold=lambda p, t, w: None, mood='shock', look=(.5, -1), wind=.1), T)
    w = walk((42 - x) / 51, 'kaen'); dan(c, V, x, -1, dict(P(), **({k_: w[k_] for k_ in ('hip', 'nf', 'ff', 'nh', 'fh', 'lean')} if g else dict(nh=(6, 41), fh=(-5, 41), nf=(8, 0), ff=(-8, 0))), look=(.8, 0), head=0, mood='talk' if talk_(70, T) else 'grim', wind=.08), T, z=-14); rain(c, V, T)
def v_first(c, u, q, T):   # telling: That was the first one. All he had was that he never missed
    f = flash(q, 2.4); V = aim(-10 + 10 * u, 66 - 4 * u, .92 - .06 * u); roofs(c, V, T, f, tower=-230); vo(c, V, 62, 1, dict(KN, nh=(20, 42), fh=(15, 40), prop=1, ang=0, draw=None, hold=lambda p, t, w: None, mood='sad', look=(.4, -1), wind=.1, head=16), T)
    bow_(c, V, 98); x = -4 - 34 * q; dan(c, V, x, -1, gait(-x, nh=(6, 41), look=(.7, -.2), mood='sad', wind=.15), T); rain(c, V, T)
    with big(c) as p: leaves(p, *V.at((78, 30)), .4 + q * .25, 7, 4)
weapon = AN.weapon; EV = 122   # the edge of this roof is higher than his broom
def sill(c, V): a = V.at((0, 14)); c.clipRect(skia.Rect.MakeLTRB(-400, -400, 2400, a[1] * 4))   # nothing below the window sill is seen
# ---- the window
def room(c, V, T, o, x, p, hold=None, hat=None):   # the paper slides apart (o = how far) and RUNA stands there in the light, elbows on the sill
    if o < .01: return
    a, b = V.at((-30 * o, 79)), V.at((30 * o, 14)); c.save(); c.clipRect(skia.Rect.MakeLTRB(a[0] * 4, a[1] * 4, b[0] * 4, b[1] * 4))
    with world(c, V) as p_:
        c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((14., 62.), 70., [C4(k) for k in ((255, 226, 150), (236, 160, 84), (150, 80, 60))], [0, .5, 1]))); [p_.part(p_.path([(-32, y), (32, y), (32, y - 2.4), (-32, y - 2.4)], 0), 'beam', .6, .4) for y in (64, 44)]
        [TP.bowl(p_, x_, y, .34, m, 1, 1) for x_, y, m in ((-25, 67, 'jade'), (-12, 67, 'clay_'), (20, 67, 'jade'), (-22, 47, 'clay_'), (25, 47, 'milk'))]; p_.glow(20, 58, 40, (255, 220, 130), .5)
    who(c, up(V, -20), 'runa', x, -1, p, T, 0, DUSK_, 0, hold=hold); c.restore()
    with world(c, V) as p_: [p_.stroke([(s * 30 * o, 14), (s * 30 * o, 80)], 1.6, M['beam'][2], 1, 0) for s in (-1, 1)]; p_.part(p_.path([(-36, 10.6), (-36, 14.6), (36, 14.6), (36, 10.6)], 0), 'beam', 1, .6)
LX_ = -44   # DAIN beside the window
def v_open(c, u, q, T):   # he creeps past below the window. It opens above him. RUNA: Dain
    O_ = 1.5; a = 2.0; x = min(-54., -144 + 60 * q); st = ease((q - a - .5) / .7); x = lerp(x, LX_, st); V = aim(lerp(-34, -14, ease(u)), 48, 1.62 + .28 * ease(u)); o = ease((q - O_) / .28); s_ = ease((q - .95) / .3); hall(c, V, T, eave=EV, fig=(1 - s_, s_) if o < .01 else (0, 0))
    room(c, V, T, o, 8, dict(P(), nh=(13, 40), fh=(19, 39), lean=6, mood='talk' if talk_(72, T) else 'smile', look=(.7, -.9) if q < a + .9 else (.8, .1), head=10 * (1 - st), wind=.04))
    w = walk((x + 144) / 44, 'kaen'); cr = dict(P(), hip=(0, 26), lean=50, bend=8, nf=(w['nf'][0], .35 * w['nf'][1]), ff=(w['ff'][0], .35 * w['ff'][1]), nh=(20, 24), fh=(10, 22), head=-20, look=(.9, .3), mood='focus') if q < O_ else dict(P(), hip=(0, lerp(26, 45, st)), lean=lerp(50, 2, st), nf=(12, 0), ff=(-12, 0), nh=(lerp(20, 7, st), lerp(24, 41, st)), fh=(lerp(10, -5, st), lerp(22, 41, st)), mood='shock' if q < a + 1. else 'guilt', look=(.8, .9) if q < a + .5 else (.8, .1), head=lerp(-26, 0, st))
    dan(c, V, x, 1, dict(cr, wind=.05), T, z=-16); rain(c, V, T)
LET = [[(0, 0), (0, 4), (1.8, 3.4), (2.2, 2), (1.8, .6), (0, 0)], [(3.4, 0), (4.8, 4), (6.2, 0)], [(3.9, 1.4), (5.7, 1.4)], [(7.4, 0), (7.4, 4)], [(9, 0), (9, 4), (11.4, 0), (11.4, 4)]]   # DAIN
def strap(c, V, x, y, a=0., k=1.):
    with world(c, V) as p: c.save(); c.clipRect(skia.Rect.MakeLTRB(-99, 14, 99, 199)); c.translate(float(x), float(y)); c.rotate(float(a)); c.scale(k, k); p.part(p.tube([(-19, -17), (-17.4, -6), (-12, -.6), (0, 0), (10, -.6), (15, -7), (16, -20)], (3., 3.3, 3.5, 3.5, 3.5, 3.3, 3.)), 'leather', .9, .5); p.stroke([(-20, -17.6), (-15.8, -17.6), (-15.8, -13), (-20, -13), (-20, -17.6)], 1.1, M['gold'][2], 1, 0); [p.stroke([v2(-7, -2) + (z[0] * 1.05, z[1]) for z in l], .8, (255, 226, 170), 1, 0) for l in LET]; c.restore()
def v_read(c, u, q, T):   # RUNA: A thousand years old, and you think I can't read? It's scratched inside your shield strap
    a = .4; k = ease((q - a - d_(73) * .42) / .5); V = aim(lerp(-20, -10, k), lerp(56, 54, k), 2.3 + .3 * ease(u) + .25 * k); hall(c, V, T, eave=EV); t = talk_(73, T)
    h = (lerp(13, 24, k), lerp(14, 68, k)); room(c, V, T, 1, 8, dict(P(), nh=h, fh=(19, 36), lean=6, mood='talk' if t else 'smug', look=(.8, .1), head=-3 * k, wind=.04)); strap(c, V, 8 - h[0] - 2, h[1] - 19, 3 * np.sin(q * 3), .65)
    dan(c, V, LX_, 1, dict(P(), nh=(7, 41), fh=(-5, 41), nf=(8, 0), ff=(-8, 0), mood='guilt' if q < a + d_(73) * .5 else 'shock' if q < a + d_(73) * .8 else 'sad', look=(.8, .1), wind=.05), T, z=-16); rain(c, V, T)
def v_coward(c, u, q, T):   # DAIN: It means coward
    V = aim(LX_ + 7, 68, 2.9 + .2 * u); hall(c, V, T, eave=EV); room(c, V, T, 1, 8, dict(P(), nh=(24, 68 - 10 * ease(q / 1.2)), fh=(19, 39), lean=6, mood='calm', look=(.8, .1), wind=.04)); strap(c, V, -18, 49 - 10 * ease(q / 1.2), 0, .65); dan(c, V, LX_, 1, dict(P(), nh=(7, 41), fh=(-5, 41), nf=(8, 0), ff=(-8, 0), mood='talk' if talk_(74, T) else 'sad', look=(.5, -1), head=9, wind=.05), T, z=-16); rain(c, V, T)
def brolly(c, V, h, o):   # her paper umbrella: h = her hand, o = how far it is open
    with world(c, V, 0, -20) as p:
        c.save(); c.translate(float(h[0]), float(h[1])); c.rotate(lerp(8, -3, o)); p.part(p.tube([(0, -8), (0, 56)], (.9, .9)), 'wood', .6, .3); w, y = lerp(5, 37, o), lerp(20, 42, o); q = p.path([(-w, y), (-w * .62, lerp(48, 53, o)), (0, 58), (w * .62, lerp(48, 53, o)), (w, y), (w * .5, y + 2.6 * o), (0, y + 3.4 * o), (-w * .5, y + 2.6 * o)], 1); p.part(q, 'red', 2.6, .9); p.clip(q); [p.stroke([(0, 58), (w * f, y)], .5, M['red'][0], .8, 0) for f in (-.66, -.33, 0, .33, .66)]; p.stroke([(-w * .7, lerp(44, 49, o)), (0, 52), (w * .7, lerp(44, 49, o))], 1.6, M['gold'][2], .9); p.c.restore(); c.restore()
def v_house(c, u, q, T):   # RUNA: Not in this house. She holds an umbrella over him, and it stops raining
    a = .35; k = ease((q - .15) / .5); o = ease((q - .5) / .4); e = ease((q - a - d_(75) - .5) / 2.2); V = aim(lerp(-20, -6, e), lerp(65, 62, e), lerp(2.0, 1.12, e)); hall(c, V, T, eave=EV); h = v2(lerp(-4, -21, k), lerp(-40, 55, k)); room(c, V, T, 1, 8, dict(P(), nh=(8 - h[0], h[1] + 20), fh=(19, 36), lean=6 + 6 * k, mood='talk' if talk_(75, T) else 'joy' if q > a + d_(75) + .9 else 'smile', look=(.8, .1), wind=.04))
    s_ = q > a + d_(75) + .25; dan(c, V, LX_, 1, dict(P(), nh=(7, 41), fh=(-5, 41), nf=(8, 0), ff=(-8, 0), mood='sad' if q < .7 else 'shock' if not s_ else 'relief' if q < a + d_(75) + 1.3 else 'smile', look=(.6, .8) if .5 < q < a + d_(75) + .2 else (.8, .1), head=-5 * o * (not s_), wind=.04), T, z=-16)
    strap(c, V, 17, 16.4, 180, .6); c.save(); k < 1 and sill(c, V)
    with world(c, V, 0, -20) as p: h[1] > 24 and p.part(p.tube([(-9, lerp(26, 38, k)), (h[0], h[1])], (4.6, 3.6)), 'milk', 1.2, .5); fame.palm(p, h, unit(v2(-.4, 1)), 1.2, 'skin', 1)
    brolly(c, V, h, o); c.restore(); rain(c, V, T)
    with world(c, V, 0, -22) as p: o > .8 and [p.stroke([(x_, 85 - 80 * t * t), (x_, 82 - 85 * t * t)], .7, (214, 234, 255), .8, 0) for i, x_ in enumerate((-69, 1)) for t in ((T * 1.5 + .37 * i) % 1,)]
import fame
SHOTS_ = [('v_back', .6 + d_(69) + .5, v_back), ('v_aim', 2.5, v_aim), ('v_miss', 2.5, v_miss), ('v_hands', 3.0, v_hands), ('v_hello', 1.15 + d_(70) + .7, v_hello), ('v_first', .3 + d_(71) + .6, v_first), ('v_open', 2.0 + d_(72) + 1.4, v_open), ('v_read', .4 + d_(73) + .5, v_read), ('v_coward', .5 + d_(74) + .7, v_coward), ('v_house', .35 + d_(75) + 3.6, v_house)]
SAY_ = [('v_back', .6, 69), ('v_hello', 1.15, 70), ('v_first', .3, 71), ('v_open', 2.0, 72), ('v_read', .4, 73), ('v_coward', .5, 74), ('v_house', .35, 75)]
if __name__ == '__main__': n_ = {n: l for n, l, _ in SHOTS_}; assert all(t + d_(i) < n_[n] for n, t, i in SAY_); print('ok', round(sum(n_.values()), 2), 's')
