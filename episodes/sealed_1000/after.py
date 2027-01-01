# "A living lock" and "Ever after", sections 9 and 10 of SCRIPT_3.md, the end of the film. lo_ ALDRIC gets DAIN's old place, ev_ what became of everybody.
#   f(c, u, q, T), SHOTS_, SAY_, CUES_ as everywhere; part9_anime.py plays them. After section 8 DAIN has no gold in his face, no chain and no seals; RUNA has a gold line on her shoulder.   python3 after.py = self-check
from stands import *
import opening_anime as OA_, brand as BR
from king import kettle, table, cup, candle
from opening_anime import blocks, gather, text, GY, CELL_
RING9 = (((255, 220, 130), .18), ((60, 44, 90), .26), ((8, 8, 34), .58)); PL.RIM[RING9] = (255, 206, 120)
# ---- the people, as they are now
GL_ = crack8(0, 1.)
def knot9(p, nk, U, *a): p.part(p.tube([nk + (-6, -1), nk + (-2, -4.4), nk + (3, -4.6), nk + (6.6, -1.4)], (2.6, 3.4, 3.2, 2.2)), 'red', 1.6, .7); p.part(p.tube([nk + (-5, -3), nk + (-8, -9), nk + (-7.4, -16)], (2.2, 2.8, 2.)), 'red', 1.2, .6)   # his scarf, on her from now on
def grey9(n=3): return on_(lambda p, w, t: [(p.stroke([(a, 11.6), (a - 3 + 1.2 * i, 7.6), (a - 6.4 + 1.5 * i, 2.4 - i)], 1.1, (96, 104, 140), 1, 0), p.stroke([(a, 11.6), (a - 3 + 1.2 * i, 7.6), (a - 6.4 + 1.5 * i, 2.4 - i)], .7, (222, 226, 236), 1, 0)) for i, a in enumerate((-4., -1.6, .8)[:n])])   # a few at the temple
def dn9(c, V, x, d, p, T, z=0., tone=NIGHT7, grey=0, scarf=0, **k):   # DAIN. His scarf is hers
    p = dict(P(), **{**dict(prop=None, cuff=0, wind=.08, blink=blink(T, 1)), **p}); f = p.pop('over', None); g = all_(*[a for a in (f, grey and grey9(grey)) if a]); p['over'] = g
    if scarf: man(c, V, 'kaen', x, d, p, T, z, tone, **k)
    else:
        with bare8(): man(c, V, 'kaen', x, d, p, T, z, tone, **k)
def rn9(c, V, x, d, p, T, z=0., tone=NIGHT7, hold=None, scarf=1, grey=0, **k):   # RUNA
    F = [GL_] + [knot9] * scarf + ([on_(lambda p, w, t: p.stroke([(3, 11), (-1.4, 10), (-6.4, 8.4)], 1., (206, 208, 222), .9, 0))] if grey else []); who(c, V, 'runa', x, d, dict(P(), **{**dict(prop=None, wind=.08, blink=blink(T, 6), over=all_(*F)), **p}), T, z, tone, hold=hold, **k)
def al9(c, V, x, d, p, T, z=0., tone=RING9, **k): aldric7(c, V, x, d, dict(P(), **{**dict(prop=None, wind=.06), **p}), T, 1., 0., z=z, tone=tone, **k)
# ---- the circle: RUNA's gold is in it. gap 1..0 = how much of the last line is missing
def ring9(c, V, T, gap=1., li=1., grow=1., x=4., click=9.):
    X, Y = V.at((x, 0)); Y += 4; R = 104 * V.s; f = np.exp(-4 * click) if 0 <= click < 3 else 0
    with big(c) as p:
        p.glow(X, Y, 1.15 * R, (255, 170, 60), .30 * li); FX.mcircle(p, 'lock', X, Y, R, min(0., -gap), grow, .24, (.55 + .45 * (1 - gap)) * li + 1.2 * f); a0, a1 = 2.55 - .62 * gap, 2.55 - 2 * np.pi; L = [(X + 1.13 * R * np.cos(a), Y + 1.13 * .24 * R * np.sin(a)) for a in np.linspace(a0, a1, 90)]
        [p.stroke(L, w * V.s, k, a, 0) for w, k, a in ((4.2, (255, 160, 50), .25 * li), (2.1, (96, 52, 12), 1.), (1.3, (255, 206, 84), 1.), (.5, (255, 248, 210), li))]; 0 < gap < 1 and p.glow(*L[0], 26 * V.s, (255, 220, 120), .8)
        f > .02 and FX.ring(p, X, Y, 170 * V.s, min(1, click / .5), .24, FX.STAR, .1)
def far9(c, V, T, blur=0, **k): sq8(c, V, T, blur, mood='still', **k)
def others9(c, V, T, **m):   # who else stands at the edge, and nobody is glad
    who(c, V, 'gao', -128, 1, dict(P(), prop=None, nh=(10, 44), fh=(5, 43), mood='still', look=(.7, -.3), wind=.05, blink=blink(T, 8)), T, 44, RING9); who(c, V, 'pim', -98, 1, dict(P(), prop=None, nh=(12, 42), fh=(14, 42), mood='still', look=(.7, -.1), wind=.05, blink=blink(T, 3)), T, 46, RING9)
    seris6(c, V, 92, -1, dict(nh=(13, 46), fh=(16, 45), lean=8, head=8, mood='sorry', look=(.6, -.4)), T, 44, RING9); SR.one_(c, V, 'voss7', 132, -1, dict(P(), prop=None, nh=(12, 42), fh=(8, 41), lean=6, head=6, mood='sorry', look=(.6, -.4), wind=.05, blink=blink(T, 4)), T, 48, RING9)
KN = P(hip=(0, 23), lean=14, nf=(17, 0), ff=(-19, 0), head=10, prop=None)
DOWN9 = dict(hip=(0, 21), nf=(-19, 1), ff=(12, 0), lean=10)   # on one knee
# ---- lo_
WINE9 = tuple(mix_(k, (20, 16, 60), .45) for k in M['wine'])
def cloth9(c, V, x0, x1, pull, T):   # the red cloth of his stage, from behind: no suns on this side, only seams and the wood that holds it
    with world(c, V, 0, 16) as p:
        X = np.linspace(x0, x1, 27); e = lambda y: pull * np.sin(np.pi * np.clip((y + 8) / 120, 0, 1)); q = p.path([(x0 + e(y), y) for y in range(150, 1, -12)] + [(x, 2 + 1.8 * np.sin(i * 2.1)) for i, x in enumerate(X) if x > x0 + 3] + [(x1, 150)], 0); p.part(q, WINE9, 6, 1.4)
        p.clip(q); [p.stroke([(x + e(y) * max(0, 1 - (x - x0) / 60) + 1.6 * np.sin(y * .05 + i), y) for y in range(150, -4, -14)], 2.6, WINE9[0], .7) for i, x in enumerate(np.arange(x0 + 9, x1, 15))]; p.c.restore(); [p.part(p.path([(x - 3, 0), (x + 3, 0), (x + 3, 150), (x - 3, 150)], 0), 'wood', 1.8, .7) for x in np.arange(x0 + 70, x1, 104)]; p.part(p.path([(x0 + 60, 84), (x1, 84), (x1, 90), (x0 + 60, 90)], 0), 'wood', 1.6, .7)
def lo_find(c, u, q, T):   # behind his own stage, in the dark, with his back to us all
    o = ease((q - 1.25) / .4); V = aim(lerp(54, 34, ease(u)), 52, 1.95 + .1 * u, 142); far9(c, View(V.cx * .5 - 60, V.cy, V.s * .8), T, 6); cloth9(c, V, -6, 330, 13 * o, T)
    with big(c) as p: o > 0 and beam(p, [V.at((-4, 118)), V.at((4 + 16 * o, 118)), V.at((150, -6)), V.at((28, -6))], (170, 190, 255), .13 * o, 9)
    x = lerp(-104, -26, ease(q / 1.5)); w = walk((x + 104) / 44, 'kaen') if q < 1.5 else {}; dn9(c, V, x, 1, dict({a: w[a] for a in ('hip', 'nf', 'ff') if a in w}, nh=(lerp(10, 33, o), lerp(42, 66, o)), fh=(-4, 41), mood='calm' if q < 2. else 'sorry', look=(.8, -.2 - .5 * o), lean=2, head=4), T, 0)
    t = q > 1.75; al9(c, V, 84, -1 if t else 1, dict(hip=(0, 13), nf=(21, 0), ff=(17, 0), nh=(22, 27), fh=(24, 24), lean=14 if t else 20, head=(-10 if t else 6) + .6 * np.sin(q * 31), mood='scared' if t else 'dread', look=(.7, .8) if t else (.8, .1)), T, 0, NIGHT7); fl8(c, V, T)
def lo_put(c, u, q, T):   # no word, no push: a hand on his back, as with an old man on ice
    k = ease(q / 2.); x = lerp(118, 8, k); s = ease((q - 1.95) / .5); V = aim(lerp(20, 2, ease(u)), 58, 1.42 + .1 * ease(u), 158); far9(c, V, T); ring9(c, V, T); others9(c, V, T); w = walk((118 - x) / 32, 'aldric'); v = walk((118 - x) / 40 + .3, 'kaen')
    a = {n: tuple(lerp(v2(*w[n]), v2(*DOWN9[n]), s)) for n in ('hip', 'nf', 'ff')}; dn9(c, V, x + 32, -1, dict({n: v[n] for n in ('hip', 'nf', 'ff')} if k < .99 else {}, nh=(25 - 8 * s, 62 - 14 * s), fh=(-3, 41), lean=5, mood='calm', look=(.7, -.3)), T, 0, RING9); al9(c, V, x, -1, dict(a, lean=18 - 6 * s, head=12, nh=(14, 40 - 16 * s), fh=(9, 41 - 15 * s), mood='dread', look=(.6, -.7)), T)
    rn9(c, V, -96, 1, dict(KN, nh=(23, 24), fh=(13, 26), lean=18, head=8, mood='calm', look=(.7, -.2)), T, -12, RING9); brush9(c, V, -96, -12, (23, 24)); fl8(c, V, T)
def brush9(c, V, x, z, h):
    with world(c, V, x, z) as p: h = v2(*h) * .84 + (4, 1); brush8(p, h[0] + 8, h[1] - 10, 128, .62)
P109, P110, P111, P112, P113, P114 = .3, .2, .3, .25, .3, 1.7
def lo_beg(c, u, q, T):   # ALDRIC: You can't. Dain. Please. We were friends!
    t = talk_(109, T); a, b = P109 + part_(109, 1), P109 + part_(109, 2); V = aim(-20, 49, 2.42 + .12 * ease(u), 142); far9(c, V, T, 8); ring9(c, V, T); k = ease((q - a + .2) / .5)
    dn9(c, V, -62, 1, dict(nh=(8, 41), fh=(-4, 41), mood='still' if q < b else 'sorry', look=(.6, -.7), head=8), T, 0, RING9); al9(c, V, 14, -1, dict(DOWN9, nh=(lerp(15, 27, k), lerp(26, 38, k) + .7 * np.sin(q * 29)), fh=(lerp(9, 25, k), lerp(24, 35, k)), lean=8 + 8 * k, head=-10, mood='plead_t' if t else 'plead', look=(.6, .8)), T); fl8(c, V, T)
def lo_lock(c, u, q, T):   # DAIN: It needs a lock, Aldric. A living one.
    t = talk_(110, T); V = aim(-38, 72, 2.45 + .12 * ease(u), 128); far9(c, View(V.cx - 20, V.cy + 20, V.s), T, 8); ring9(c, V, T); rn9(c, V, -112, 1, dict(nh=(12, 44), fh=(6, 42), mood='still', look=(.7, 0)), T, 26, RING9); dn9(c, V, -44, 1, dict(nh=(9, 42), fh=(-4, 41), head=10, lean=3, mood='stern_t' if t else 'sorry', look=(.6, -.9), wind=.14), T, 0, RING9); al9(c, V, 22, -1, dict(DOWN9, nh=(12, 24), fh=(8, 23), lean=8, head=-4, mood='plead', look=(.6, .8)), T); fl8(c, V, T)
def lo_quiet(c, u, q, T):   # DAIN: It isn't hard. It sleeps, as long as you're quiet.
    b = P111 + part_(111, 1); far9(c, View(-30, 0, 2.2), T, 12); face(c, 'dain', 4, 22 - 2 * u, 1.20 + .05 * ease(u), DIM(.08, .26, (10, 14, 56)), (255, 206, 120), mend=0., lid=.42 if q < b else .5, look=2 if q < b else 3, mouth=7 if talk_(111, T) else 0, brow=.5); fl8(c, View(0, 0, 1), T)
def lo_nobody(c, u, q, T):   # Nobody will sing. Nobody will know. (thousands stand there, and not one of them makes a sound)
    V = aim(0, lerp(60, 74, ease(u)), lerp(1.02, .84, ease(u)), 150); sq8(c, V, T, 0, show=1, mood='still', do=HUSH7); ring9(c, V, T); others9(c, V, T); rn9(c, V, -96, 1, dict(KN, nh=(23, 24), fh=(13, 26), lean=18, mood='calm'), T, -12, RING9); dn9(c, V, -44, 1, dict(nh=(9, 42), fh=(-4, 41), head=10, mood='sorry', look=(.6, -.8)), T, 0, RING9); al9(c, V, 8, -1, dict(DOWN9, nh=(12, 24), fh=(8, 23), lean=18, head=18 * ease(q / 1.4), mood='dread', look=(.4, -.9)), T); fl8(c, V, T)
def lo_long(c, u, q, T):   # ALDRIC: For how long?
    t = talk_(112, T); V = aim(0, 61, 4.9 + .2 * u, 132); far9(c, V, T, 13); al9(c, V, 4, -1, dict(DOWN9, nh=(12, 24), fh=(8, 23), lean=9, head=-6 - 5 * ease(q / .5), mood='dread_t' if t else 'dread', look=(.5, .9)), T); fl8(c, V, T)
def lo_inside(c, u, q, T):   # DAIN, down to where his eyes are: The lid opens from the inside.
    k = ease(q / .7); V = aim(-14, lerp(46, 36, k), 2.75 + .12 * ease(u), 138); far9(c, V, T, 8); ring9(c, V, T); p1 = dict(hip=(0, 20), nf=(13, 0), ff=(-15, 0), lean=12, nh=(20, 30), fh=(14, 24)); p0 = dict(hip=(0, 45), nf=(7, 0), ff=(-7, 0), lean=3, nh=(9, 42), fh=(-4, 41)); dp = {n: tuple(lerp(v2(*p0[n]), v2(*p1[n]), k)) if isinstance(p1[n], tuple) else lerp(p0[n], p1[n], k) for n in p1}
    dn9(c, V, -46, 1, dict(dp, mood='talk' if talk_(113, T) else 'calm', look=(.8, .1), head=2), T, 0, RING9); al9(c, V, 14, -1, dict(DOWN9, nh=(12, 24), fh=(8, 23), lean=12, head=2, mood='dread', look=(.8, .1)), T); fl8(c, V, T)
def lo_songs(c, u, q, T):   # If you're the man in the songs, you can leave on the first day. (and he looks at his hands)
    L = part_(113, 2) - part_(113, 1); k = ease((q - .5) / .7); e = ease((q - L - .8) / .5); V = aim(-3, 50, 3.9 + .25 * ease(u), 136); far9(c, V, T, 12); tr = .6 * np.sin(q * 37)
    al9(c, V, 6, -1, dict(DOWN9, nh=(lerp(12, 20, k), lerp(24, 40, k) + tr), fh=(lerp(8, 15, k), lerp(23, 38, k) - tr), lean=12, head=lerp(2, 16, k) - 16 * e, mood='dread' if e < .5 else 'ashen', look=(.7, .3) if k < .3 else (.6, -.9) if e < .5 else (.2, .2), blink=blink(T, 5)), T); fl8(c, V, T)
def lo_pot(c, u, q, T):   # the old king's little teapot, beside him
    k = ease(q / .8); off = ease((q - 1.15) / .6); V = aim(20, 26, 3.2, 150); far9(c, V, T, 14); snowbed(c, T, 190)
    with big(c) as p: y = lerp(78, 121, k); p.dot(214, 200, 66 * (.6 + .4 * k), (30, 34, 84), .5 * k, 9); p.glow(250, 190, 170, (255, 180, 80), .28)
    c.saveLayer(None, None); c.scale(4, 4); c.translate(214, float(y)); c.scale(1, -1); p = AN.Pen(c, -1, .8); kettle(p, 0, 6, 3.1); F = lambda P_, r, m='skin': p.part(p.tube([v2(*a) + (12 * off, 66 * off) for a in P_], r), m, 3, 1.)
    F([(190, 190), (92, 84), (44, 36)], (40, 33, 23), 'coat'); F([(96, 88), (52, 44)], (28, 25), 'wrap'); F([(58, 50), (26, 26), (8, 18)], (21, 20, 15)); [F([(16 - 9 * j, 26 - j), (6 - 10 * j, 18), (4 - 10 * j + 5 * off, 4 - 2 * off)], (7.6, 7.2, 6.)) for j in range(3)]; AN.wash(c, RING9, (0, -130), (0, 60)); c.restore(); fl8(c, View(0, 0, 1), T)
CLICK9 = 1.15
def lo_ring(c, u, q, T):   # the last line. The same picture as a thousand years ago
    g = 1 - ease((q - .1) / (CLICK9 - .1)); f = q - CLICK9; hit = np.exp(-6 * f) if f > 0 else 0; shake(5 * hit); V = View(-6, 0, 1.50 + .22 * ease(q / 2)); far9(c, V, T); ring9(c, V, T, g, 1 + .4 * hit, click=f); others9(c, V, T); a = ease((q - .2) / 1.)
    with world(c, V, 52, 4) as p: kettle(p, 0, 23 + 1.4 * hit, 1.)
    al9(c, V, 6, -1, dict(DOWN9, nh=(14, 26), fh=(10, 25), lean=12, head=4 - 18 * (f > 0), mood='dread' if f < 0 else 'scared', look=(.5, -.8) if f < 0 else (.3, .9), wind=.06 + .5 * hit), T); dn9(c, V, -58, 1, dict(nh=(9, 42), fh=(-4, 41), head=8, mood='sorry', look=(.7, -.6), wind=.1 + .4 * hit), T, 20, RING9)
    X, Y = V.at((4, 0)); Y += 4; at = lambda b: (X + 1.13 * 104 * V.s * np.cos(b), Y + 1.13 * .24 * 104 * V.s * np.sin(b)); tx, ty = at(2.55 - .62 * g); rx = (tx - 240) / (V.s * kz(-20)) + V.cx - 27; rn9(c, V, rx, 1, dict(KN, hip=(0, 21), nh=(24, 12), fh=(12, 22), lean=30, head=6, mood='focus' if f < 0 else 'still', look=(.7, -.8)), T, -20, RING9)
    with world(c, V, rx, -20) as p: brush8(p, 27, 1.5, 118, .62)
    with big(c) as p: beam(p, [(X - 95 * V.s, Y), (X + 95 * V.s, Y), (X + 110 * V.s, Y - 120), (X - 110 * V.s, Y - 120)], (255, 170, 60), .05 + .14 * (1 - g), 14); gather(p, X, Y - 30, -T, .22 * (1 - g), 200, ((255, 200, 90), (255, 226, 150), (255, 160, 60)))
    fl8(c, V, T)
def lo_close(c, u, q, T):   # from below: the floor closes like an eye. The same picture, and another hand
    k_ = 1 - ease(q / 1.7) ** 1.4; h = 118 * k_; xs = np.linspace(4, 476, 41); y = np.clip(1 - ((xs - 240) / 236) ** 2, 0, 1); L = [(a, 128 - h * b) for a, b in zip(xs, y)] + [(a, 128 + h * .92 * b) for a, b in zip(xs[::-1], y[::-1])]; pic = skia.Path(); pic.addPoly([skia.Point(float(a) * 4, float(b) * 4) for a, b in L], True)
    c.save(); c.clipPath(pic, True)
    with big(c) as p: OA_.rad(c, 240, 120, 270, ('e8ecff', 'a8b4ec', '5c62b0', '20245c'), [0, .35, .75, 1.]); [p.dot((a * 480 + 14 * np.sin(T + 9 * b)) % 480, (b * 260 + T * 26 * (1 + k)) % 260, .8 + 1.4 * k, (255, 255, 255), .9) for a, b, k in R_(6).uniform(0, 1, (60, 3))]
    V = View(0, 26, 2.15); dn9(c, V, -58, 1, dict(lean=26, head=10, nh=(10, 42), fh=(0, 40), mood='sorry', look=(.6, -.8), wind=.3), T, 0, RING9, sh_=0); rn9(c, V, 54, -1, dict(lean=26, head=10, nh=(14, 42), fh=(10, 40), mood='still', look=(.6, -.8), wind=.2), T, 0, RING9, sh=0)
    seris6(c, V, 116, -1, dict(nh=(20, 56), lean=28, head=10, mood='sorry', look=(.6, -.8)), T, 0, RING9, sh=0); SR.one_(c, V, 'voss7', -120, 1, dict(P(), prop=None, nh=(20, 56), lean=26, head=16, mood='sorry', look=(.6, -.8)), T, 0, RING9, 0); c.restore(); c.save(); c.clipPath(pic, skia.ClipOp.kDifference, True)
    with big(c) as p: blocks(p, -20, -20, 500, 290, 58, 30, 6, .75 + .5 * k_); p.glow(240, 128, 250, (255, 170, 60), .25 * k_ + .06); FX.mcircle(p, 'lock', 240, 128, 112, min(0., q - 1.65), .3 + .7 * ease(q / 1.4), 1., 1.1 - .2 * k_)
    c.restore()
    with big(c) as p: [p.stroke(L + [L[0]], w, k, 1, 0) for w, k in ((3.4, (60, 30, 40)), (1.5, (255, 220, 130)))]; [FX.chunks(p, View(0, 0, 1.), 240 + e, 200, q - .2 - .2 * i, 4, i, .3, 2.4) for i, e in enumerate((-150, 90, 160, -40))]
    g = ease(q / 1.4); l = min(1, k_ * 1.7); old = M['coat'], M['skin'], M['wrap']; M['coat'], M['skin'] = tuple(mix_(a, b, .5) for a, b in zip(M['steel'], M['dark'])), SKIN7
    try: OA_.hand(c, OA_.O.reach_, 268 - 14 * g + 2.6 * np.sin(T * 17), 240 - 46 * g, 1.02 + .10 * g, .55 + .45 * g, 5 - 4 * g, tone=(((200, 210, 255), .22 * l), ((20, 14, 50), .55 - .45 * l), ((8, 8, 30), .85 - .3 * l)))
    finally: M['coat'], M['skin'], M['wrap'] = old
    POST['dim'] = 1. if k_ > .02 else float(np.clip(1 - (q - 1.68) / .3, 0, 1))
def lo_dark(c, u, q, T):   # both hands, and everything he has. DAIN (telling): I didn't kill him. I gave him my chair.
    old, OA_.man = OA_.man, lambda *a, **k: None   # the same wall, the same lid; only the man is another one
    try: OA_.lid(c, 0., 0., T)
    finally: OA_.man = old
    V = View((240 - 200.) / 1.25, 0, 1.25); E = 2.9; push = ease((q - .55) / .5) * (1 - ease((q - E) / .5)); tr = (.5 + .7 * ease((q - .9) / 1.2)) * push * np.sin(q * 53); d = ease((q - E - .3) / .9); hy = (GY - 118) / 1.25 / HA9; shake(.5 * push)
    with world(c, V, 46) as p: kettle(p, 0, 23, 1.)
    a = dict(hip=(0, 44 - 11 * push), nf=(-12 - 5 * push, 0), ff=(13 + 4 * push, 0), lean=-2, nh=(9 + tr, lerp(44, hy, push)), fh=(3 + tr, lerp(43, hy, push)), head=-16 * push); b = dict(hip=(0, 12), nf=(21, 0), ff=(17, 0), lean=12, nh=(21, 25), fh=(23, 23), head=14)
    al9(c, V, 0, 1, {n: tuple(lerp(v2(*a[n]), v2(*b[n]), d)) if isinstance(a[n], tuple) else lerp(a[n], b[n], d) for n in a} | dict(mood='dread' if q < .6 else 'strain' if push > .3 else 'numb' if d < .6 else 'ashen', look=(.2, .8) if d < .4 else (.8, -.3), wind=.02), T, 0, CELL_)
    with big(c) as p: push > .5 and [p.dot(150 + 120 * a + 6 * np.sin(T + a), 119 + ((b * 120 + 60 * q * (1 + b)) % 118), .5 + .6 * b, (150, 164, 196), .5) for a, b in R_(3).uniform(0, 1, (10, 2))]; p.glow(*V.at((46, 12)), 46, (255, 190, 100), .22 * d)
    POST['dim'] = float(np.clip((SHOTS_L['lo_dark'] - q) / .5, 0, 1))
HA9 = 1.16
c111, c113 = P111 + part_(111, 2), P113 + part_(113, 1)
SHOTS_ = [('lo_find', 2.9, lo_find), ('lo_put', 2.6, lo_put), ('lo_beg', P109 + d_(109) + .3, lo_beg), ('lo_lock', P110 + d_(110) + .3, lo_lock), ('lo_quiet', c111, lo_quiet), ('lo_nobody', P111 + d_(111) - c111 + .4, lo_nobody), ('lo_long', P112 + d_(112) + .4, lo_long), ('lo_inside', c113, lo_inside), ('lo_songs', P113 + d_(113) - c113 + .8, lo_songs), ('lo_pot', 1.9, lo_pot), ('lo_ring', 2., lo_ring), ('lo_close', 2.1, lo_close), ('lo_dark', P114 + d_(114) + .8, lo_dark)]
SHOTS_L = {n: l for n, l, _ in SHOTS_}
SAY_ = [('lo_beg', P109, 109), ('lo_lock', P110, 110), ('lo_quiet', P111, 111), ('lo_long', P112, 112), ('lo_inside', P113, 113), ('lo_dark', P114, 114)]; CUES_ = []
