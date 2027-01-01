# "A living lock" and "Ever after", sections 9 and 10 of SCRIPT_3.md, the end of the film. lo_ ALDRIC gets DAIN's old place, ev_ what became of everybody.
#   f(c, u, q, T), SHOTS_, SAY_, CUES_ as everywhere; part9_anime.py plays them. After section 8 DAIN has no gold in his face, no chain and no seals; RUNA has a gold line on her shoulder.   python3 after.py = self-check
from stands import *
import opening_anime as OA_, brand as BR
from king import kettle, table, cup, candle
from opening_anime import blocks, gather, text, GY, CELL_
RING9 = (((255, 220, 130), .18), ((60, 44, 90), .26), ((8, 8, 34), .58)); PL.RIM[RING9] = (255, 206, 120)
# ---- the people, as they are now
GL_ = crack8(0, 1.)
from stay import crook
from part2_anime import KNEEL, steam
from feast import lantern
from street import dog
BRM = OA_.BRM
on9 = lambda f: lambda *a: on_(f)(*a[:11], None)   # the same for what is drawn over somebody
def knot9(p, nk, U, *a): p.part(p.tube([nk + (-6, -1), nk + (-2, -4.4), nk + (3, -4.6), nk + (6.6, -1.4)], (2.6, 3.4, 3.2, 2.2)), 'red', 1.6, .7); p.part(p.tube([nk + (-5, -3), nk + (-8, -9), nk + (-7.4, -16)], (2.2, 2.8, 2.)), 'red', 1.2, .6)   # his scarf, on her from now on
def grey9(n=3): return on9(lambda p, w, t: [(p.stroke([(a, 11.6), (a - 3 + 1.2 * i, 7.6), (a - 6.4 + 1.5 * i, 2.4 - i)], .9, (96, 104, 140), 1, 0), p.stroke([(a, 11.6), (a - 3 + 1.2 * i, 7.6), (a - 6.4 + 1.5 * i, 2.4 - i)], .55, (222, 226, 236), 1, 0)) for i, a in enumerate((-4., -1.6, .8)[:n])])   # a few at the temple
def dn9(c, V, x, d, p, T, z=0., tone=NIGHT7, grey=0, scarf=0, **k):   # DAIN. His scarf is hers
    p = dict(P(), **{**dict(prop=None, cuff=0, wind=.08, blink=blink(T, 1)), **p}); f = p.pop('over', None); g = all_(*[a for a in (f, grey and grey9(grey)) if a]); p['over'] = g
    if scarf: man(c, V, 'kaen', x, d, p, T, z, tone, **k)
    else:
        with bare8(): man(c, V, 'kaen', x, d, p, T, z, tone, **k)
def rn9(c, V, x, d, p, T, z=0., tone=NIGHT7, hold=None, scarf=1, grey=0, **k):   # RUNA
    F = [GL_] + [knot9] * scarf + ([on9(lambda p, w, t: p.stroke([(3, 11), (-1.4, 10), (-6.4, 8.4)], 1., (206, 208, 222), .9, 0))] if grey else []); who(c, V, 'runa', x, d, dict(P(), **{**dict(prop=None, wind=.08, blink=blink(T, 6), over=all_(*F)), **p}), T, z, tone, hold=hold, **k)
def al9(c, V, x, d, p, T, z=0., tone=RING9, **k): aldric7(c, V, x, d, dict(P(), **{**dict(prop=None, wind=.06), **p}), T, 1., 0., z=z, tone=tone, **k)
# ---- the circle: RUNA's gold is in it. gap 1..0 = how much of the last line is missing
def ring9(c, V, T, gap=1., li=1., grow=1., x=4., click=9.):
    X, Y = V.at((x, 0)); Y += 4; R = 104 * V.s; f = np.exp(-4 * click) if 0 <= click < 3 else 0
    with big(c) as p:
        p.glow(X, Y, 1.15 * R, (255, 170, 60), .30 * li); FX.mcircle(p, 'lock', X, Y, R, min(0., -gap), grow, .24, (.55 + .45 * (1 - gap)) * li + 1.2 * f); a0, a1 = 2.55 - .25 * gap, 2.55 - 2 * np.pi; L = [(X + 1.13 * R * np.cos(a), Y + 1.13 * .24 * R * np.sin(a)) for a in np.linspace(a0, a1, 90)]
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
TUNE7.update({(109, 1): 1.96, (109, 2): 2.72, (110, 1): 1.82, (111, 1): 1.72, (111, 2): 4.60, (113, 1): 2.58, (114, 1): 1.78, (115, 2): 4.84, (116, 1): .92, (116, 2): 2.56, (118, 1): 1.48, (119, 1): 1.06, (120, 1): 3.34})   # as in jubilee.py
INK2.setdefault("boy", (255, 200, 150))   # colour of his subtitle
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
    X, Y = V.at((4, 0)); Y += 4; at = lambda b: (X + 1.13 * 104 * V.s * np.cos(b), Y + 1.13 * .24 * 104 * V.s * np.sin(b)); W_ = lambda b: (at(b)[0] - 240) / (V.s * kz(-20)) + V.cx; rx = W_(2.55) - 27; dx = W_(2.55 - .25 * g) - W_(2.55)   # she kneels still, only the hand goes along the line
    rn9(c, V, rx, 1, dict(KN, hip=(0, 21), nh=(24 + 1.1 * dx, 12), fh=(12, 22), lean=30 + .3 * dx, head=6, mood='focus' if f < 0 else 'still', look=(.7, -.8)), T, -20, RING9)
    with world(c, V, rx, -20) as p: brush8(p, 27 + dx, 1.5, 118, .62)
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
    g = ease(q / 1.4); l = min(1, k_ * 1.7); old = dict(PL.SKIN); PL.SKIN.update(jean=STEEL7, wood2=M['gold'], skin=SKIN7)
    try: OA_.hand(c, OA_.O.reach_, 268 - 14 * g + 2.6 * np.sin(T * 17), 240 - 46 * g, 1.02 + .10 * g, .55 + .45 * g, 5 - 4 * g, tone=(((200, 210, 255), .22 * l), ((20, 14, 50), .55 - .45 * l), ((8, 8, 30), .85 - .3 * l)))
    finally: PL.SKIN.update(old)
    POST['dim'] = 1. if k_ > .02 else float(np.clip(1 - (q - 1.68) / .3, 0, 1))
def lo_dark(c, u, q, T):   # both hands, and everything he has. DAIN (telling): I didn't kill him. I gave him my chair.
    z = 1 + .34 * ease(u); c.save(); c.translate(880, 800); c.scale(z, z); c.translate(-880, -800); old, OA_.man = OA_.man, lambda *a, **k: None   # the same wall, the same lid; only the man is another one
    try: OA_.lid(c, 0., 0., T)
    finally: OA_.man = old
    V = View((240 - 200.) / 1.25, 0, 1.25); E = 2.9; push = ease((q - .55) / .5) * (1 - ease((q - E) / .5)); tr = (.5 + .7 * ease((q - .9) / 1.2)) * push * np.sin(q * 53); d = ease((q - E - .3) / .9); hy = (GY - 118) / 1.25 / HA9; shake(.5 * push)
    with world(c, V, 46) as p: kettle(p, 0, 23, 1.)
    a = dict(hip=(0, 26 + 7 * push), nf=(-17, 0), ff=(17, 0), lean=24 - 26 * push, nh=(lerp(16, 9, push) + tr, lerp(30, hy, push)), fh=(lerp(12, 3, push) + tr, lerp(29, hy, push)), head=-10 - 6 * push); b = dict(hip=(0, 12), nf=(21, 0), ff=(17, 0), lean=12, nh=(21, 25), fh=(23, 23), head=14)
    al9(c, V, 0, 1, {n: tuple(lerp(v2(*a[n]), v2(*b[n]), d)) if isinstance(a[n], tuple) else lerp(a[n], b[n], d) for n in a} | dict(mood='dread' if q < .6 else 'strain' if push > .3 else 'numb' if d < .6 else 'ashen', look=(.2, .8) if d < .4 else (.8, -.3), wind=.02), T, 0, CELL_)
    with big(c) as p: push > .5 and [p.dot(150 + 120 * a + 6 * np.sin(T + a), 119 + ((b * 120 + 60 * q * (1 + b)) % 118), .5 + .6 * b, (150, 164, 196), .5) for a, b in R_(3).uniform(0, 1, (10, 2))]; p.glow(*V.at((46, 12)), 46, (255, 190, 100), .22 * d)
    c.restore(); POST['dim'] = float(np.clip((SHOTS_L['lo_dark'] - q) / .5, 0, 1))
HA9 = 1.16
# ---- ev_: what became of everything. Short pictures, one thing in each
import reveal as RE
DAY9 = (((255, 244, 214), .14), ((255, 190, 150), .05), ((50, 50, 130), .22)); EVE9 = (((255, 214, 140), .20), ((170, 90, 110), .10), ((40, 26, 84), .34)); FIRE9 = (((255, 210, 110), .30), ((210, 90, 40), .22), ((44, 14, 40), .46)); SNOW9 = (((255, 246, 232), .10), ((140, 160, 220), .08), ((34, 44, 110), .26)); PL.RIM.update({DAY9: (255, 244, 214), EVE9: (255, 206, 130), FIRE9: (255, 220, 120), SNOW9: (240, 246, 255)})
GOLD9 = ((120, 64, 20), (214, 140, 40), (255, 206, 84), (255, 244, 180)); JOY9 = ('glad', 'joy', 'smile')
SR.person('mila', 'hair', [((-6, 8), (-12, 15), 3.4, 1.4, 1.2), ((-4, 4), (-9, -4), 2.6, 1., 1.)], AN.FRONT['girl'], AN.IRIS['runa'], (.42, .84, .88, 1.0, .98, .86, 1.0, 1.34, 0), dict(top='jade', skirt='jade', sl='milk', hem='gold', col='red', legs='trousers', ln=22), 1, 0, on_(lambda p, w, t: (p.part(p.path([v2(-7, 12.6) + A(a) * (4., 3.8) for a in range(0, 360, 40)], 1), 'hair', 1.6, .7), p.stroke([(-11, 15), (-2.6, 10.4)], 1.1, M['red'][2], 1, 0))))
mila9 = lambda c, V, x, d, p, T, z=0., tone=EVE9, **k: SR.one_(c, V, 'mila', x, d, dict(P(), **{**dict(prop=None, wind=.06, blink=blink(T, 3), under=WHO3['mila'][1]), **p}), T, z, tone, .3, **k)
def sky9(c, V, T, cs, far, near, gr, sun=None):   # an open land by day: sky, two rows of hills, a field
    hz = V.at((0, 0), 1400)[1]
    with big(c) as p:
        grad(c, (-60, -60, 540, hz + 6), cs); sun and p.glow(sun[0], sun[1], 110, (255, 244, 200), .35)
        for i, (x, y, w) in enumerate(((60, 42, 44), (250, 26, 60), (420, 54, 40))): X = (x + 3 * T - V.cx * .1) % 620 - 70; p.fill(p.path([(X + a * w, y + b * w * .24) for a, b in ((-1, .4), (-.6, -.5), (-.1, -.2), (.3, -1), (.7, -.2), (1, .4))], 1), (255, 255, 255), .55)
        for h, col, f, m in ((30, far, .9, .08), (15, near, 1.7, .2)): p.fill(p.path([(-60, hz + 12)] + [(-60 + 30 * i, hz + 5 - h * (.55 + .45 * np.sin(i * f + 2 * m + V.cx * m * .03))) for i in range(21)] + [(540, hz + 12)], 1), col)
        grad(c, (-60, hz + 2, 540, 330), gr)
def ev_melt(c, u, q, T):   # the golden man goes into the pot, smiling to the end
    V = aim(0, 52, 1.5 + .05 * u, 138); y = -62 - 44 * ease(q / 1.5)
    with big(c) as p: blocks(p, -20, -20, 500, 300, 64, 26, 5, .8, ((34, 16, 34), (80, 40, 52), (128, 66, 60), (190, 110, 80))); p.glow(240, 190, 250, (255, 130, 40), .6)
    with world(c, V) as p: p.part(R4(p, -76, 2, 76, 34), 'iron', 6, 1.6)
    c.save(); a, b = V.at((-200, 300)), V.at((200, 33)); c.clipRect(skia.Rect.MakeLTRB(a[0] * 4, a[1] * 4, b[0] * 4, b[1] * 4)); statue7(c, V, T, 0, y, 3 * np.sin(q * 2), 0, sh=0, cape=0); c.restore()
    with world(c, V) as p:
        O = lambda k, e=0.: p.path([(66 * k * np.cos(a), 33 + 6.5 * k * np.sin(a) + e) for a in np.linspace(0, 2 * np.pi, 30)[:-1]], 1); c.save(); c.clipPath(p.path([(-90, 33), (90, 33), (90, -10), (-90, -10)], 0), True); p.fill(O(1.), (255, 150, 40)); p.fill(O(.9), (255, 216, 90)); p.fill(O(.5, -2), (255, 248, 190)); c.restore(); p.part(p.path([(-74, 33), (-62, 28.6), (-40, 26.6), (0, 25.6), (40, 26.6), (62, 28.6), (74, 33), (72, 8), (52, -4), (-52, -4), (-72, 8)], 0), 'iron', 6, 1.6); p.stroke([(-76, 30.6), (-40, 27.2), (0, 26.4), (40, 27.2), (76, 30.6)], 1.6, (255, 190, 90), .9); p.glow(0, 34, 90, (255, 180, 70), .7)
    SR.body(c, V, T, 'mason', -116, 0, 1, 'lean_', FIRE9, .3, mood='focus', nh=(24, 46), fh=(17, 42), lean=9); SR.body(c, V, T, 'baker2', 116, 0, -1, 'hold', FIRE9, .3, mood='glad')
    with big(c) as p: [p.dot(240 + (a - .5) * 210 + 9 * np.sin(T * 2 + 9 * b), 168 - ((T * (30 + 40 * b) + 190 * k) % 170), .6 + 1.3 * k, (255, 214, 110), .9) for a, b, k in R_(2).uniform(0, 1, (34, 3))]
def bridge9(c, V):   # one golden arch; where the handrail ends the old sun is still on it
    B = lambda x: 20 + 30 * np.sqrt(max(0, 1 - (x / 150) ** 2)); X = np.linspace(-150, 150, 41)
    with world(c, V) as p:
        q = p.path([(x, B(x)) for x in X] + [(x, 20 + 30 * np.sqrt(max(0, 1 - (x / 118) ** 2)) - 30) for x in np.linspace(118, -118, 31)], 0); p.part(q, GOLD9, 6, 1.8); p.clip(q); [p.stroke([(x, -20), (x * 1.04, 60)], .8, GOLD9[0], .6) for x in range(-144, 150, 18)]; p.c.restore(); [p.part(R4(p, s * 138 - 22, -26, s * 138 + 22, 31), 'stone_', 4, 1.4) for s in (-1, 1)]
    return B
def rail9(c, V, B):
    with world(c, V, 0, -14) as p: [p.part(R4(p, x - 1.6, B(x) - 3, x + 1.6, B(x) + 19), GOLD9, 1, .6) for x in range(-132, 133, 24)]; p.part(p.tube([(x, B(x) + 20) for x in np.linspace(-140, 140, 31)], [2.2] * 31), GOLD9, 1.4, .8); [fame.sign(p, s * 152, 44, 11, (255, 206, 84)) for s in (-1, 1)]
def ev_bridge(c, u, q, T):   # a bridge. Everybody walks over him now, and everybody gets to the other side
    V = aim(lerp(-10, 14, u), 42, 1.28, 140); sky9(c, V, T, ('5aa8e0', '8cc8f0', 'c4e6f4', 'fff2d0'), (120, 170, 190), (104, 168, 130), ('9cc884', '86b874', '6aa066'), (90, 50))
    with big(c) as p: a, b = V.at((-132, 0), 40), V.at((132, 0), 40); hz = V.at((0, 0), 900)[1]; p.fill(p.path([(a[0] + 74 * V.s, hz), (b[0] - 74 * V.s, hz), (b[0] + 24, 300), (a[0] - 24, 300)], 0), (92, 160, 214)); [p.stroke([(240 + (x - .5) * 260 * (.4 + y), hz + 8 + 110 * y), (240 + (x - .5) * 260 * (.4 + y) + 26, hz + 8 + 110 * y)], 1.3, (226, 246, 255), .5 + .4 * np.sin(T * 3 + 9 * x)) for x, y in R_(8).uniform(0, 1, (26, 2))]
    B = bridge9(c, V)
    for i, (w, x0, s, d) in enumerate((('gran', 84, -11, -1), ('miller', -108, 20, 1), ('girl', -74, 26, 1), ('lad3', -56, 26, 1), ('weaver', 40, -16, -1), ('mason', 124, -18, -1))): x = x0 + s * q; n = walk(s * q / 30 + i * .3, w); SR.body(c, up_(V, B(x) - 1, 0), T, w, x, 0, d, ('stick', 'carry', 'wave', 'up', 'carry', 'talk')[i], DAY9, 0, i=i, mood=JOY9[i % 3], **{a: n[a] for a in ('nf', 'ff')})
    rail9(c, V, B)
def ev_bell(c, u, q, T):   # a school bell
    r = 24 * np.sin(q * 4.4 + .5); V = aim(4, 74, 1.72 + .06 * u, 140); sky9(c, V, T, ('5aa8e0', '8cc8f0', 'c4e6f4', 'fff2d0'), (120, 170, 190), (104, 168, 130), ('c4bc84', 'b0a870', '988c5c'), (380, 46))
    with world(c, V, 0, 60) as p: p.part(R4(p, -190, 0, -46, 92), 'plast', 4, 1.4); p.part(p.path([(-204, 88), (-36, 88), (-58, 126), (-182, 126)], 0), 'jade', 5, 1.4); [(p.fill(R4(p, x, 34, x + 26, 66), (255, 226, 150)), p.stroke(R4(p, x, 34, x + 26, 66), 2., M['beam'][1]), p.stroke([(x + 13, 34), (x + 13, 66)], 1.2, M['beam'][1])) for x in (-176, -138, -100)]
    with world(c, V) as p: [p.part(R4(p, s * 34 - 3, 0, s * 34 + 3, 128), 'red', 3, 1) for s in (-1, 1)]; p.part(R4(p, -46, 122, 46, 129), 'red', 2, .9); p.part(p.path([(-58, 128), (58, 128), (40, 143), (-40, 143)], 0), 'jade', 4, 1.2)
    with world(c, V) as p:
        c.translate(0, 121); c.rotate(float(r)); b = np.clip(26 * np.sin(q * 4.4 - .1), -20, 20); p.stroke([(0, 1), (0, -8)], 2.4, M['iron'][1]); p.part(p.tube([(0, -18), (b * .22, -37)], (1.1, 3.2)), 'iron', 1, .6); g = p.path([(-5, -7), (5, -7), (9.6, -14), (11, -24), (16, -33), (-16, -33), (-11, -24), (-9.6, -14)], 1); p.part(g, GOLD9, 3, 1.2); p.clip(g); fame.sign(p, 0, -21, 5.4, (214, 130, 40)); p.c.restore(); p.stroke([(-13, -30), (13, -30)], 1., GOLD9[0], .7); p.stroke([(b * .22, -38), (9, -52), (16, -70)], .9, M['wrap'][1])
    for i, (w, x) in enumerate((('girl', -44), ('lad', -14), ('girl2', 62), ('lad3', 88))): h = 5 * abs(np.sin(q * 6.4 + i)); SR.body(c, up_(V, h), T, w, x, -6, 1 if x < 20 else -1, ('up', 'clap', 'wave', 'up')[i], DAY9, .3 if h < 1 else 0, i=i, mood=('joy', 'laugh', 'joy', 'glad')[i], head=-8)
def ev_bowls(c, u, q, T):   # and a great deal of gold for broken bowls
    V = aim(lerp(-6, 8, u), 47, 3.1, 138)
    with big(c) as p: OA_.rad(c, 250, 110, 300, ('ffe0a0', 'e8a05c', '96503c', '4c2434'), [0, .4, .8, 1.])
    with world(c, V) as p:
        for y in (20, 50, 80): p.part(R4(p, -110, y - 3, 110, y), 'beam', 1.4, .7); p.fill(R4(p, -110, y - 6, 110, y - 3), (60, 20, 30), .35)
        for i in range(24):
            r, x = i // 8, -70 + 20 * (i % 8); k = (.84, .9, .8)[(i * 5) % 3]; (crook if i == 11 else bowl)(p, x + 10 * (r == 1) + 2, 20 + 30 * r + .7, k, **(dict() if i == 11 else dict(col=('jade', 'clay_', 'milk', 'teal', 'plum')[(i * 3) % 5])))
        s = (q * 90) % 400 - 130; p.glow(s, 50, 30, (255, 236, 170), .5)
    with big(c) as p: bokeh(p, T, 0, (255, 220, 150), 26, .7)
def old_s(c, V, x, d, p, T, z=0., tone=EVE9, **k):   # SERIS, white now
    o = M['ash_r'], M['grey']; M['ash_r'] = M['grey'] = M['snowy']
    try: seris6(c, V, x, d, p, T, z, tone, **k)
    finally: M['ash_r'], M['grey'] = o
def ev_seris(c, u, q, T):   # the fire goes from one candle to the next. This is how big it has to be
    V = aim(lerp(-22, 18, ease(u)), 42, 2.15 + .1 * u, 142); K9 = ((-22, 'lass', .35), (8, 'lad3', .85), (36, 'girl', 1.3), (66, 'lad2', 1.75))
    with big(c) as p: blocks(p, -20, -20, 500, 300, 70, 40, 2, .8, ((44, 24, 48), (80, 48, 74), (110, 68, 90), (160, 110, 120))); li = .35 + .15 * sum(q > t for *_, t in K9); p.glow(*V.at((6, 46)), 240, (255, 160, 70), .4 * li)
    with world(c, V, 30, 50) as p: g = R4(p, -36, 42, 36, 100); p.fill(g, (24, 30, 80)); [p.dot(a * 70 - 35, 44 + b * 54, .8, (230, 236, 255), .9) for a, b in R_(4).uniform(0, 1, (14, 2))]; p.stroke(g, 4, M['beam'][1]); p.stroke([(0, 42), (0, 100)], 2, M['beam'][1]); p.stroke([(-36, 70), (36, 70)], 2, M['beam'][1])
    with world(c, V) as p: p.part(R4(p, -240, -40, 240, 0), 'wood', 4, 1)
    old_s(c, V, -62, 1, dict(nh=(21, 50), fh=(8, 42), lean=9, head=7, mood='soft', look=(.7, -.3)), T, 0, EVE9)
    for i, (x, w, t) in enumerate(K9): SR.body(c, V, T, w, x, 0, -1, 'hold', EVE9, .3, i=i, nh=(13, 46), fh=(7, 43), lean=3, mood='awe' if q > t else 'focus', look=(.7, -.2), head=2)
    with world(c, V) as p:
        candle(p, -62 + 21 * .84 + 3, 50 * .84 + 2, T, .5)
        for i, (x, w, t) in enumerate(K9): b = AN.BUILD[w][0] * .84; candle(p, x - 13 * b - 2, 46 * b + 1, T + i, .6, 0, ease((q - t) / .2))
    with big(c) as p: bokeh(p, T, 0, (255, 190, 100), 24, .6)
MISS9 = 1.35
def ev_voss(c, u, q, T):   # for a bowl of soup he tells it as it was. Best of all he tells the part where he missed
    V = aim(lerp(4, -4, ease(u)), 50, 1.95 + .12 * ease(u), 142); m = q > MISS9; a = ease((q - .2) / .5); r = ease((q - MISS9) / .16)
    with big(c) as p: OA_.rad(c, 150, 120, 330, ('f2ac60', 'b8603e', '6a3040', '2c1630'), [0, .4, .8, 1.])
    with world(c, V, 0, 60) as p:
        [p.part(R4(p, x - 4, 0, x + 4, 170), 'beam', 2.4, 1) for x in (-150, -52, 60, 158)]; p.part(R4(p, -220, 118, 220, 126), 'beam', 2, .9); p.part(R4(p, -24, 58, 34, 61), 'beam', 1, .5); [cup(p, x, 61, 1.1, 0) for x in (-16, 0, 16)]; p.fill(R4(p, 86, 44, 134, 96), (30, 40, 96)); p.stroke(R4(p, 86, 44, 134, 96), 3, M['beam'][1]); p.stroke([(110, 44), (110, 96)], 1.6, M['beam'][1])
    [lantern(c, V, T, x, 126, 46, i, 1.) for i, x in enumerate((-100, 12, 108))]
    with world(c, V, 0, 10) as p: p.part(R4(p, -240, -60, 240, 0), 'wood', 4, 1)
    for i, (w, x, z) in enumerate((('mason2', 34, 26), ('dyer2', 66, 28), ('gran', 98, 24), ('baker', -118, 26))): b = 1.6 * abs(np.sin(q * 11 + i)) * m * (q < 2.8); SR.body(c, V, T, w, x, z, -1 if x > 0 else 1, 'clap' if m and i < 2 else 'hear', EVE9, .25, i=i, mood=('laugh' if m else 'awe') if i != 2 else ('joy' if m else 'smile'), head=-6 * m, hip=(0, 45 + b))
    e = lerp(4, 38, r); bw = dict(nh=(28, 62 + .5 * e), fh=(lerp(18, lerp(-6, 12, r), a), lerp(52, 62, a)), lean=-4 if not m else 4, head=-4 + 8 * r); SR.one_(c, V, 'voss7', -58, 1, dict(P(), **{**dict(prop=None, mood='focus' if not m else 'laugh' if q > MISS9 + .25 else 'oops', look=(.8, .2 + .6 * r), blink=0, wind=.1), **bw}), T, 0, EVE9)   # no bow: he shows it with his hands
    with world(c, V, 0, -16) as p: table(p, -12, 62, 20); bowl(p, -24, 20.5, .95, 'clay_', soup=1); steam(p, -24, 31, T, .6); table(p, 74, 50, 18); bowl(p, 62, 18.5, .7, 'jade', soup=1); bowl(p, 84, 18.5, .7, 'milk', soup=1)
    with big(c) as p: bokeh(p, T, 0, (255, 190, 100), 20, .5)
# ---- the note
P115, P116, P117, P118, P119, P120 = 2.45, .35, .9, .9, .25, .9
def ev_note(c, u, q, T):   # where the last seal was, there is a seam in the wood, and something white in it
    V = aim(20, 46, 2.5, 140); k = ease((q - .5) / 1.1)
    with soft(c, 14): YARD['spring'](c, V, T)
    OA_.upright(c, 226, 560, 7.4, broom, 6, t=T, seals=0)
    c.save(); c.scale(4, 4); c.translate(240, 128); c.scale(1, -1); p = AN.Pen(c, -1, .8); G = v2(-56, -13); w = lerp(6, 92, k)
    p.stroke([G + (-3, -15), G + (-1, 14)], 2.6, (40, 20, 20), .9, 0)   # the seam
    Q = [(-2, 11), (w * .5, 13 + 2 * np.sin(T * 2)), (w, 12), (w + 1, -11), (w * .5, -10 + 2 * np.sin(T * 2)), (-2, -12)]; L = p.path([G + z for z in Q], 0); p.part(L, 'cream', 2.2, 1.); p.clip(L)
    [p.stroke([G + (12 + 9 * i + 1.1 * np.sin(j * 2.3 + i), 9 - 2.9 * j) for j in range(1, 7 - (i % 3 == 2))], 1.1, (70, 60, 110), .9, 0) for i in range(9)]; p.c.restore()   # her small upright writing
    r = p.path([G + (w + a, b) for a, b in ((-3, 13), (4, 14), (7, 12), (7, -11), (4, -13), (-3, -12))], 1); p.part(r, 'cream', 2, 1.); big_hand(p, G + (w + 23, -25), (-.72, .66), 'skin', 'wrap', .84, 1, .8); c.restore(); petals(c, T, 9)
def snowland9(c, V, T, n):   # the same place, three times: first only ruins, then a few houses, then a village with lamps
    hz = V.at((0, 0), 900)[1]; cs = (('6a86c4', '9ab0e0', 'd0dcf4', 'f8ece4'), ('3c5aa8', '7c94d4', 'd8c4dc', 'ffd8b4'), ('2a2e78', '5a4e9c', 'b87aa0', 'ffb47c'))[n]
    with big(c) as p:
        grad(c, (-60, -60, 540, hz + 4), cs, [0, .4, .8, 1]); [p.fill(p.path([(-60, hz + 20)] + [(-60 + 30 * i, hz + 3 - h * (.6 + .4 * np.sin(i * f + 1))) for i in range(21)] + [(540, hz + 20)], 1), mix_(hx(cs[1]), col, .5)) for h, f, col in ((40, .8, (200, 214, 244)), (20, 1.5, (110, 130, 190)))]
        [p.fill(p.path([(x - w * m, hz + 8 - h * (1 - m) * .9), (x, hz + 8 - h * (1.25 - m)), (x + w * m, hz + 8 - h * (1 - m) * .9)]), (46, 62, 118)) for i in range(15) for x, h, w in (((i * 41 - V.cx * .5) % 620 - 60, 34 + 14 * ((i * 7) % 4) / 3, 13),) for m in (1., .7, .45) if n < 2 or i % 3 == 0]
    for x, z, w, h in (((), ((-150, 190, 44, 34), (150, 230, 46, 36)), ((-210, 150, 54, 44), (-140, 210, 52, 46), (-70, 260, 46, 50), (110, 250, 50, 46), (176, 180, 56, 48), (250, 220, 54, 52)))[n]):
        with world(c, V, x, z) as p: p.part(R4(p, -w / 2, 0, w / 2, h), 'plast' if n == 2 else 'wood', 4, 1.4); p.part(p.path([(-w * .66, h - 2), (-w * .1, h + w * .46), (w * .1, h + w * .46), (w * .66, h - 2)], 0), 'snowy', 4, 1.4); g = R4(p, -7, h * .35, 7, h * .7); p.fill(g, (255, 206, 110)); p.stroke(g, 1.4, M['wood'][0]); n == 2 and p.glow(0, h * .5, 40, (255, 180, 80), .6)
    with big(c) as p: grad(c, (-60, hz + 4, 540, 330), ('c0cef0', 'dce6fa', 'f2f6ff', 'e4ecfc')); [p.stroke([(a * 560 - 40, hz + 12 + b * 120), (a * 560 - 40 + 40 * b, hz + 12 + b * 120 + 1)], 1.6, (168, 186, 230), .5) for a, b in R_(5).uniform(0, 1, (34, 2))]
    for i, (x, h) in enumerate(((-104, 92), (96, 64), (132, 108))):   # what stands of the hall
        h = h * (1, .7, .42)[n]
        with world(c, V, x, 40) as p: p.part(p.path([(-9, 0), (9, 0), (8, h - 6), (3, h), (-2, h - 9), (-8, h - 3)], 0), 'stone_', 4, 1.3); p.part(p.path([(-8, h - 3), (-2, h - 9), (3, h), (8, h - 6), (8, h - 2), (2, h + 4), (-3, h - 4), (-8, h + 2)], 1), 'snowy', 1, .5)
def seal9(c, V, T, clean, li=1.):   # the lid from above, flat in the snow. clean = how much of it is free
    X, Y = V.at((20, 0)); R = 62 * V.s
    with big(c) as p:
        p.fill(p.path([(X + 1.12 * R * np.cos(a), Y + 4 + .27 * R * np.sin(a)) for a in np.linspace(0, 6.28, 40)[:-1]], 1), (120, 136, 190), .6); q = p.path([(X + R * np.cos(a), Y + 3 + .24 * R * np.sin(a)) for a in np.linspace(0, 6.28, 40)[:-1]], 1); p.fill(q, (74, 86, 134)); p.clip(q); FX.mcircle(p, 'lock', X, Y + 3, .95 * R, 0., 1, .24, .7 * li); e = X - R + 2.05 * R * clean
        p.fill(p.path([(e + 5 * np.sin(i * 1.9), Y - .3 * R + .05 * R * i) for i in range(13)] + [(X + 1.2 * R, Y + .4 * R), (X + 1.2 * R, Y - .4 * R)], 1), (236, 242, 255)); p.stroke([(e + 5 * np.sin(i * 1.9), Y - .3 * R + .05 * R * i) for i in range(13)], 2.4, (176, 194, 236)); p.c.restore(); p.glow(X, Y, R, (255, 200, 110), .22 * li)
HAIR9 = lambda a: tuple(mix_(x, y, a) for x, y in zip(M['moonhair'], M['snowy']))
def mir9(c, V, x, d, p, T, age, z=0., tone=SNOW9, prop=1):   # MIRELLE. age 0, .5, 1
    o = M['moonhair'], M['skin'], M['white']; M['moonhair'] = HAIR9(.9 * age); M['white'] = tuple(mix_(a, b, .22 * age) for a, b in zip(o[2], M['wrap'])); g = lines7(.2 + .55 * age)
    try: man(c, V, 'mirelle', x, d, {**(OA.later(p, BRM(0), T) if prop else dict(p, prop=None)), 'cuff': 0, **(dict(over=(lambda *y, f=p.get('over'): (g(*y), f and f(*y)))) if age > .3 else {})}, T, z, tone)
    finally: M['moonhair'], M['skin'], M['white'] = o
def ev_mir(n):
    age = n / 2.; spd = (1., .82, .6)[n]; X0 = (-62, -52, -46)[n]
    def f(c, u, q, T):   # MIRELLE: I came back every day / I could hear you two laughing down there / so I kept it quiet for you
        V = (aim(-4, 52, 1.72 + .08 * u, 146), aim(8, 46, 2.05 + .06 * u, 146), aim(-8, 50, 1.6 + .2 * ease(u), 146))[n]; snowland9(c, V, T, n); s = ease(q * spd / 2.4); seal9(c, V, T, .30 + .45 * s); p = RE.sweeping(q * spd + n, T); a = n == 1 and q > .9; x = X0 + 20 * s
        if a: p.update(head=14, lean=p['lean'] + 4)   # she listens, and has to smile
        mir9(c, V, x, 1, dict(P(), **{**p, 'lean': p['lean'] + 7 * age * age + 3 * (n == 2), 'head': p.get('head', 0) + 6 * age, 'mood': ('smile' if q > 1. else 'calm', 'soft' if not a else 'glad', 'smile')[n], 'look': (.6, -.6) if not a else (.5, -1), 'blink': blink(T, 2 + n)}), T, age)
        with big(c) as p_: [p_.dot(*V.at((x + 44 + 26 * k + 20 * b * ((q * 2.2 * spd + k) % 1), 2 + 14 * b * np.sin(np.pi * ((q * 2.2 * spd + k) % 1)))), (1.2 + 1.6 * b) * V.s * .6, (255, 255, 255), .9) for b, k in R_(n).uniform(0, 1, (16, 2))]
        snow(c, V, T, 4.)
    return f
def ev_mirend(c, u, q, T):   # MIRELLE: When you come out, don't look back too long. Find someone who makes soup.
    b = P116 + part_(116, 2); V = aim(lerp(-8, -4, u), 46, 2.9 + .2 * ease(u), 138); snowland9(c, View(V.cx * .6, V.cy + 14, V.s * .72), T, 2)
    with world(c, V, -6, 0) as p: p.part(p.path([(-30, -2), (-29, 12), (-22, 15), (18, 15), (26, 12), (27, -2)], 0), 'stone_', 4, 1.4); p.part(p.path([(-30, 12), (-22, 17.4), (18, 17.2), (27, 12), (16, 13.6), (-20, 13.4)], 1), 'snowy', 1.4, .6)
    k = ease((q - b - .2) / 1.); t = talk_(116, T); h = v2(lerp(19, 27, k), lerp(50, 38, k))
    mir9(c, V, -8, 1, dict(SIT, hip=(0, 23), nh=tuple(h), fh=(25, 36), lean=10, head=12 - 8 * k, mood='talk' if t and int(q * 7) % 3 else 'soft' if q < b else 'glad', look=(.6, -.8) if k < .8 else (.8, .1), blink=blink(T, 2), wind=.06), T, 1., prop=0)
    with world(c, V, -8) as p: c.save(); c.translate(24, 33); c.rotate(-16); c.scale(.62, .62); broom(AN.Pen(c, -1, .8), t=T, seals=0); c.restore(); g = h * .74 + (1.5, 6.4); p.part(p.tube([g + (-1, 0), g + (7 - 3 * k, .6)], (1.5, 1.5)), 'cream', .5, .5)   # the paper, rolled, on its way into the handle
    snow(c, V, T, 4.)
# ---- years later
def yard9(c, V, T): YARD['spring'](c, V, T); cherry(c, V, -118, 66, T)
def wall9(c, V, T):   # the white wall of the yard, seen from the lane
    sky9(c, V, T, ('5aa8e0', '8cc8f0', 'c4e6f4', 'fff2d0'), (120, 170, 190), (104, 168, 130), ('d8c89c', 'c8b488', 'b09a70'), (400, 40)); cherry(c, V, 120, 90, T)
    with lit(c, DAY9, V.at((0, 90), 50)[1], V.at((0, 0), 50)[1]), world(c, V, 0, 50) as p: p.part(R4(p, -330, 0, 330, 66), 'plast', 3, 0); p.part(R4(p, -330, 0, 330, 11), 'stone_', 2, .8); p.part(p.path([(-340, 62), (340, 62), (330, 78), (-330, 78)], 0), 'teal', 3, 1); [p.stroke([(x, 63), (x, 77)], 1.2, M['teal'][0], .8, 0) for x in range(-324, 330, 12)]
def ev_wall(c, u, q, T):   # two small boys and something enormous. BOY: I'm being a dain!
    V = aim(6, 31, 2.75 + .1 * ease(u), 150); wall9(c, V, T); g = ease((q - .25) / .4); t = talk_(117, T); e = q < .6 or q > 2.4; dog(c, V, -52, T, 4, yawn=pulse9(q, .15, .75) * .6, eye=1. * (q > .8), wag=ease((q - 1.2) / .4), tone=DAY9, k=.80)
    f = ease((q - 2.) / .35); SR.one_(c, V, 'lad', 69, -1, dict(P(), prop=None, hip=(1.5 * np.sin(q * 29) * .3 * (1 - f), 42), nh=(lerp(13, 25, f), lerp(46, 62, f)), fh=(lerp(15, -23, f), lerp(44, 60, f)), lean=-5 * (1 - f), head=6 - 12 * f, mood='scared' if q < 2. else 'joy', look=(.8, -.3), blink=0, wind=.05), T, 6, DAY9)
    x = lerp(50, 33, g); w = walk(g * 1.1, 'lad2') if 0 < g < 1 else dict(nf=(13, 0), ff=(-13, 0)); SR.one_(c, V, 'lad2', x, -1, dict(P(), prop=None, **{a: w[a] for a in ('nf', 'ff')}, hip=(0, 41), nh=(lerp(10, 25, g), lerp(42, 62, g)), fh=(lerp(4, -23, g), lerp(42, 60, g)), lean=-4 * g, head=-6 * g, mood='joy' if t and int(q * 8) % 3 else 'proud' if q > .8 else 'stern', look=(.8, -.1), blink=blink(T, 5), wind=.1), T, 0, DAY9); petals(c, T, 20)
pulse9 = lambda q, a, b: SR.pulse_(q, a, b)
def ev_down(c, u, q, T):   # he has to put the broom down for a moment
    k = ease((q - .75) / .6); h = ease((q - 1.35) / .5); V = aim(lerp(6, 0, u), 58, lerp(1.9, 2.5, ease(u)), 142); yard9(c, V, T); S = RE.sweeping(min(q, .75), T); b = dict(hip=(0, 45), nf=(-7, 0), ff=(10, 0), lean=14 - 6 * h, fh=(3, 43)); P_ = {n: tuple(lerp(v2(*S[n]), v2(*b[n]), k)) if isinstance(b[n], tuple) else lerp(S[n], b[n], k) for n in b}
    th = lerp(S['ang'] + 180, 82, k); foot = lerp(v2(*S['nh']) + 56 * A(S['ang']), v2(33, 1.5), k); g = foot + 56 * A(th)   # the broom stands up over its own bristles and leans on the post; the hand goes with it
    with world(c, V) as p:
        p.part(R4(p, 44, 0, 52, 64), 'red', 3, 1); p.part(R4(p, 42, 62, 54, 68), 'gold', 1.4, .6)
        if h > 0: c.save(); c.translate(*map(float, g)); c.rotate(float(th - 180)); BRM(0)(p, T, .05); c.restore()
    p_ = dict(P_, nh=tuple(lerp(g, v2(10.5, 66.5), h)), head=12 * h, mood='calm' if q < .35 else 'shock' if q < .75 else 'worry' if h < .5 else 'happy', look=(.8, .2) if q < .8 else (.6, -.6), blink=h > .6)
    dn9(c, V, 0, 1, p_ if h > 0 else OA.later({**p_, 'ang': th - 180}, BRM(0), T) | dict(cuff=0), T, 0, DAY9, 2)
    petals(c, T, 24)
def two9(c, V, T, rp, dp, grey=3): step(c, V, 0, 78, snow=0); rn9(c, V, 27, -1, dict(SIT, **{**dict(wind=.05), **rp}), T, 0, SPRING_, scarf=1, grey=1); dn9(c, V, -27, 1, dict(SIT, **{**dict(wind=.05), **dp}), T, 0, SPRING_, grey)
PLUCK = .62
def ev_hair(c, u, q, T):   # RUNA: You're getting old. With me.
    r = ease(q / .45); k = ease((q - PLUCK) / .35); b = P118 + part_(118, 1); t = talk_(118, T); o = np.exp(-7 * max(0, q - PLUCK)) * (q > PLUCK); V = aim(2, 52, 2.7 + .2 * ease(u), 138); yard9(c, V, T); h = lerp(lerp(v2(20, 42), v2(42, 68), r), v2(20, 62), k)
    two9(c, V, T, dict(nh=tuple(h), fh=(17, 40), lean=lerp(6, 17, r) - 12 * k, mood=('talk' if int(q * 7) % 3 else 'soft') if t else 'focus' if q < PLUCK else 'smile', look=(.8, .2) if q < PLUCK + .5 or q > b else (.6, .7), head=0), dict(nh=(17, 39), fh=(20, 38), lean=6 - 5 * o, head=4 - 12 * o, mood='calm' if q < PLUCK else 'oops' if q < PLUCK + .5 else 'unsure' if q < b else 'soft', look=(.8, .1) if q < PLUCK + .5 or q > b + .3 else (.7, .3)))
    if k > 0:
        with world(c, V, 27) as p: g = v2(-h[0], h[1]) * .815 + (-1, 9); L = [g, g + (-1.6, 4), g + (-2.6 + .8 * np.sin(T * 3), 9), g + (-1 + 2. * np.sin(T * 3), 15)]; p.stroke(L, 1.1, (90, 96, 140), 1, 0); p.stroke(L, .65, (246, 248, 255), 1, 0)
    petals(c, T, 22)
def ev_won(c, u, q, T):   # DAIN: I know. Isn't it wonderful?
    b = P119 + part_(119, 1); t = talk_(119, T)
    with soft(c, 7): V = View(-24, 26, 2.7); yard9(c, V, T)
    petals(c, T, 16, 9, 8); face(c, 'dain', 0, 21 - 2 * u, 1.16 + .06 * ease(u), SPRING_, (255, 236, 220), mend=0., lid=.5 if q < b else .30, look=3, brow=.8, mouth=(7 if t else 3) if q < b else (3 if t else 2))
# ---- evening
EVW = (((255, 206, 120), .18), ((200, 110, 70), .10), ((50, 20, 50), .30)); PL.RIM[EVW] = (255, 224, 150)
def room9(c, V, T, j=0.):   # their room. j = how the door trembles
    with world(c, V, 0, 30) as p:
        c.drawPaint(skia.Paint(Color=C4((120, 66, 52)))); p.part(R4(p, -260, 0, 260, 118), ((84, 40, 40), (168, 100, 66), (214, 146, 90), (244, 196, 130)), 3, 1); [p.part(R4(p, x - 4, 0, x + 4, 124), 'beam', 2, .9) for x in (-170, -62, 84, 172)]; p.part(R4(p, -260, 112, 260, 122), 'beam', 2, .9); p.fill(R4(p, -260, 122, 260, 240), (70, 34, 40))
        g = R4(p, -148, 40, -84, 92); p.fill(g, (54, 62, 130)); [p.dot(-146 + 60 * a, 44 + 46 * b, .7, (240, 244, 255), .8) for a, b in R_(5).uniform(0, 1, (12, 2))]; [p.fill(p.path([(-150, y - 3), (-120 + 8 * i, y + 4), (-112 + 6 * i, y - 1), (-150, y - 8)], 1), (244, 170, 196)) for i, y in enumerate((90, 82, 70))]; p.stroke(g, 3, M['beam'][1]); p.stroke([(-116, 40), (-116, 92)], 1.6, M['beam'][1])
        [p.part(R4(p, -40, y - 2.4, 62, y), 'beam', 1, .5) for y in (66, 90)]; [bowl(p, x, y + .6, .62, m) for x, y, m in ((-30, 66, 'jade'), (-10, 66, 'clay_'), (34, 66, 'milk'), (52, 66, 'jade'), (-22, 90, 'milk'), (46, 90, 'clay_'))]; crook(p, 12, 66.6, .8)
        c.save(); c.translate(float(j), 0); g = R4(p, 92, 0, 164, 104); p.part(g, 'beam', 2, 1.); [(p.fill(R4(p, a, 30, a + 30, 98), (250, 214, 150)), p.stroke(R4(p, a, 30, a + 30, 98), 1., M['beam'][1]), p.stroke([(a, 64), (a + 30, 64)], .9, M['beam'][1]), p.stroke([(a + 15, 30), (a + 15, 98)], .9, M['beam'][1]), p.part(R4(p, a, 5, a + 30, 26), 'wood', 1, .6)) for a in (96, 130)]; c.restore()
    with world(c, V, 0, 30) as p: p.part(R4(p, -300, -120, 300, 0), ((70, 50, 40), (168, 148, 92), (206, 188, 120), (236, 222, 160)), 3, .6); [p.stroke([(x, 0), (x * 1.5, -60)], 1.2, (96, 70, 50), .6) for x in range(-280, 290, 70)]
KN9 = 1.0; KNOCK9 = (KN9, KN9 + .26, KN9 + .58)   # short, short, long
def ev_table(c, u, q, T):   # two cups, and the third one. And then the knock that nobody can know
    e = ease((q - KN9 - .9) / .9); V = aim(lerp(8, -2, e) + 4, lerp(44, 46, e), lerp(1.75, 2.35, e), 142); n = sum(np.exp(-9 * (q - a)) * (q >= a) for a in KNOCK9); room9(c, V, T, 1.3 * n * np.sin(q * 90)); f = q >= KN9 + .1
    rn9(c, V, 50, -1, dict(KNEEL, nh=(17, 34), fh=(20, 31), lean=5, mood='soft' if not f else 'smile' if q > KN9 + 1.1 else 'calm', look=(.7, 0), wind=.02), T, 0, EVW, grey=1); s = ease(q / .6); dn9(c, V, -44, 1, dict(KNEEL, nh=(lerp(17, 15, s), lerp(30, 44, s)), fh=(13, lerp(28, 40, s)), lean=5, head=0 if not f else -4, mood='glad' if not f else 'shock', look=(.7, -.3) if not f else (.95, .1), wind=.02, blink=0 if f else blink(T, 1)), T, 0, EVW, 3)
    with world(c, V, 0, -4) as p: table(p, 4, 58, 17); candle(p, 4, 17, T, .8, .2 * n); cup(p, 24, 17, .95, 1); cup(p, -7, 17, .95, 1, 1, 1); steam(p, 24, 26, T, .5); steam(p, -7, 26, T, .4)
    with world(c, V, -44) as p: cup(p, lerp(22, 20, s), lerp(22, 36, s), .95, 1)
    with big(c) as p: bokeh(p, T, 0, (255, 200, 120), 18, .5)
def house9(c, V, T, o=0., sil=None, li=1.):   # the same door from outside, blue evening. o = how far it is open; sil = what is seen through the paper of the window
    with lit(c, (((120, 120, 200), .22), ((60, 50, 130), .24), ((16, 16, 70), .42)), V.at((0, 130))[1], V.at((0, 0))[1]), world(c, V) as p:
        grad_ = R4(p, -400, 112, 400, 400); p.fill(grad_, (40, 50, 110)); p.part(R4(p, -400, 0, 400, 118), 'wood', 4, 1); [p.stroke([(x, 0), (x, 116)], .6, M['wood'][0], .6, 0) for x in range(-396, 400, 11)]; p.part(p.path([(-420, 114), (420, 114), (420, 206), (-420, 206)], 0), 'teal', 6, 1.4); [p.stroke([(x, 115), (x, 206)], 2., M['teal'][0], .7, 0) for x in range(-416, 420, 12)]; p.part(R4(p, -420, 111, 420, 117), 'beam', 2, .8); [p.part(R4(p, x - 4, 0, x + 4, 112), 'beam', 2, .8) for x in (-190, -46, 46, 150, 260)]
        p.fill(R4(p, -400, -200, 400, -12), (64, 92, 96)); p.part(R4(p, -400, -14, 400, 2), 'stone_', 3, 1); p.part(R4(p, -52, -26, 52, -12), 'stone_', 3, 1.2)
    with world(c, V) as p:
        g = R4(p, -33, 1, 33, 107); c.save(); c.clipPath(g, True); c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((0., 50.), 74., [C4(k) for k in ((255, 236, 170), (246, 176, 96), (170, 90, 64))], [0, .55, 1]))); p.part(R4(p, -33, 56, 33, 58.4), 'beam', .6, .4); [bowl(p, x, 58.6, .5, m) for x, m in ((-22, 'jade'), (0, 'clay_'), (21, 'milk'))]; c.restore()
        w = R4(p, 66, 30, 134, 82); c.drawPath(w, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((100., 56.), 52., [C4(k) for k in ((255, 240, 180), (255, 200, 104), (226, 128, 56))], [0, .5, 1])))
    if sil:
        c.save(); a, b = V.at((66, 82)), V.at((134, 30)); c.clipRect(skia.Rect.MakeLTRB(a[0] * 4, a[1] * 4, b[0] * 4, b[1] * 4)); c.saveLayer(None, skia.Paint(Alphaf=.78, ColorFilter=skia.ColorFilters.Blend(C4((96, 40, 34)), skia.BlendMode.kSrcIn), ImageFilter=skia.ImageFilters.Blur(.7 * V.s, .7 * V.s))); sil(); c.restore(); c.restore()
    with world(c, V) as p: [p.stroke([(x, 30), (x, 82)], 1., M['beam'][1], 1, 0) for x in (83, 100, 117)]; [p.stroke([(66, y), (134, y)], 1., M['beam'][1], 1, 0) for y in (47, 65)]; p.stroke(R4(p, 66, 30, 134, 82), 3., M['beam'][1]); p.glow(100, 54, 86, (255, 170, 80), .5 * li)
def doors9(c, V, o):   # two panels of paper that slide apart, in front of whoever stands inside
    a, b = V.at((-33, 107)), V.at((33, 1)); c.save(); c.clipRect(skia.Rect.MakeLTRB(a[0] * 4, a[1] * 4, b[0] * 4, b[1] * 4))
    with world(c, V) as p: [(p.part(R4(p, x, 1, x + 33, 107), 'beam', 1.4, .8), p.fill(R4(p, x + 3, 26, x + 30, 103), (252, 204, 124)), [p.stroke([(x + 3, y), (x + 30, y)], .8, M['beam'][1], 1, 0) for y in (45, 64, 84)], p.stroke([(x + 16.5, 26), (x + 16.5, 103)], .8, M['beam'][1], 1, 0)) for x in (-33 - 33 * o, 33 * o)]
    c.restore()
    with world(c, V) as p: [p.stroke(z, w, M['beam'][i], 1, 0) for w, i in ((4, 1), (2, 2)) for z in ([(-35, 0), (-35, 109)], [(-36, 109), (36, 109)], [(35, 109), (35, 0)])]; o > .05 and p.glow(0, 44, 80, (255, 190, 100), .45 * o)
def spill9(c, V, o):
    with big(c) as p: o > .02 and beam(p, [V.at((-30 * o, 0)), V.at((30 * o, 0)), V.at((70 * o, -60)), V.at((-70 * o, -60))], (255, 190, 100), .5 * o, 6)
def ev_open(c, u, q, T):   # he tears it open. Nobody. He looks left, he looks right. He looks down
    o = ease((q - .25) / .22); dn = ease((q - 1.75) / .55); V = aim(0, lerp(90, 54, dn), lerp(2.9, 2.2, dn), 132); house9(c, V, T, o); L = (.9, .1) if q < .9 else (-.7, .1) if q < 1.3 else (.9, .1) if q < 1.6 else (.55, -1.)
    c.save(); a, b = V.at((-33, 107)), V.at((33, 0)); c.clipRect(skia.Rect.MakeLTRB(a[0] * 4, a[1] * 4, b[0] * 4, 1200)); o > .05 and dn9(c, V, -6, 1, dict(nh=(14, 47), fh=(-5, 44), nf=(8, 0), ff=(-8, 0), lean=5 + 5 * dn, head=-4 + 22 * dn, mood='shock' if q < 1.3 else 'blank' if q < 1.8 else 'awe' if q < 2.2 else 'glad', look=L, blink=1.36 < q < 1.46), T, 8, EVW, 3); c.restore(); doors9(c, V, o); spill9(c, V, o)
    mila9(c, up_(V, -14), 31, -1, dict(nh=(17, 76 - 8 * dn), fh=(-3, 41), head=-10, lean=-3, mood='proud', look=(.6, .9)), T, -22)
def ev_she(c, u, q, T):   # DAIN (telling): They sealed me for a thousand years. She is four, and the knock was perfect
    V = aim(1, 24.5, 4.75 + .2 * ease(u), 142)
    with soft(c, 6): house9(c, V, T, 1.); spill9(c, V, 1.)
    h = q > 1.25 and np.exp(-3 * (q - 1.25)) * abs(np.sin(q * 11)); mila9(c, V, 2, -1, dict(nh=(16, 74 if q < 1.2 else 60), fh=(-4, 41), head=-9, lean=-3, hip=(0, 45 + 3 * (h or 0)), mood='proud' if q < 1.2 else 'joy', look=(.6, .9)), T, -22)
    with big(c) as p: bokeh(p, T, 0, (255, 200, 120), 18, .6)
def ev_in(c, u, q, T):   # he kneels, she runs in, the door closes. Three shadows in a warm window
    r = ease((q - .5) / .6); shut = ease((q - 1.7) / .35); e = ease((q - 1.6) / 2.2); V = aim(lerp(8, 58, e), lerp(50, 48, e), lerp(1.95, 1.55, e), 138); o = 1 - shut; i_ = q > 2.
    def sil():
        W = up_(V, -27); far = 1 - ease((q - 2.1) / .9); rn9(c, W, 121 + 70 * far, -1, dict(nh=(8, 41), fh=(-4, 41), head=8, lean=4, wind=0), T, 0, DAY9, scarf=0, sh=0); dn9(c, W, 80 - 75 * far, 1, dict(nh=(8, 41), fh=(-5, 41), head=12 + 2 * np.sin(q * 2), lean=5, wind=0), T, 0, DAY9, sh_=0); mila9(c, up_(V, 9 + 5 * abs(np.sin(q * 5)) * (q < 4.6)), 101 - 75 * far, -1 if 3. < q < 3.6 else 1, dict(nh=(17, 74 + 8 * np.sin(q * 9) * (q < 4.6)), fh=(-4, 41), wind=0), T, 0, DAY9)
    house9(c, V, T, o, sil if q > 2.1 else None); c.save(); a, b = V.at((-33, 107)), V.at((33, 0)); c.clipRect(skia.Rect.MakeLTRB(a[0] * 4, a[1] * 4, b[0] * 4, 1200))
    if shut < 1:
        dn9(c, V, -14, 1, dict(hip=(0, 20), nf=(13, 0), ff=(-15, 0), lean=12 - 6 * r, nh=(lerp(28, 18, r), 42), fh=(lerp(24, 16, r), 34), mood='happy' if r > .6 else 'glad', look=(.7, 0), wind=.05), T, 8, EVW, 3)
        r > .35 and mila9(c, V, lerp(31, 3, r), -1, dict(walk(q * 3.2, 'mila') if r < 1 else dict(hip=(0, 44), nf=(4, 0), ff=(-5, 0)), nh=(18, 62), fh=(16, 58), lean=12, mood='joy', look=(.7, .5)), T, 4)
    c.restore(); doors9(c, V, o); spill9(c, V, o)
    if r <= .35: mila9(c, up_(V, lerp(-14, 0, r / .35)), lerp(31, 21, r / .35), -1, dict(walk(q * 3.2, 'mila'), nh=(18, 62), fh=(14, 58), lean=10, mood='joy', look=(.7, .5)), T, -10)
    petals(c, T, 14)
def ev_end(c, u, q, T):   # the end, small
    c.clear(C4((4, 5, 12))); a = ease(q / .5)
    with big(c) as p:
        OA_.rad(c, 240, 130, 260, ('3a2434', '1a1230', '06070f'), [0, .5, 1]); bokeh(p, T, 0, (255, 200, 110), 22, .6 * a); X = np.linspace(176, 304, 9); g = ease((q - .35) / .7); L = [(x, 158 + 2.2 * (-1) ** i * (.5 + .5 * (i % 3))) for i, x in enumerate(X) if x <= 176 + 128 * g]; [len(L) > 1 and p.stroke(L, w, k, 1, 0) for w, k in ((2.6, (96, 54, 12)), (1.5, (255, 206, 84)), (.5, (255, 250, 220)))]; p.glow(240, 140, 120, (255, 190, 90), .16 * a)
    text(c, 'The end', 'CinzelDecorative-Black.ttf', 88, 960, 590, lw=10, line=(50, 14, 20), grad_=((255, 250, 210), (232, 142, 44)), a=a, track=6)
CRED = (('Story, pictures and sound', ('PixelLifeBits',)), ('Songs by Josh Woodward', ('Already There', 'This Is Everything', 'Golden Sunrise', 'Overthrown', 'The Dreamers')), ('Music by', ('Zander Noriega', 'Matthew Pablo', 'Leonard B. Blaesing', 'nene, CleytonKauffman', 'Hitctrl, tyops and others')), ('Thank you for watching', ('All credits and links are in the description',)))
def ev_cred(c, u, q, T):   # the names, four quiet cards, while the song plays out
    c.clear(C4((4, 5, 12))); n = SHOTS_L['ev_cred'] / len(CRED); i = min(len(CRED) - 1, int(q / n)); e = q - i * n; a = float(min(ease(e / .5), ease((n - e) / .4)))
    with big(c) as p: OA_.rad(c, 240, 130, 260, ('3a2434', '1a1230', '06070f'), [0, .5, 1]); bokeh(p, T, 0, (255, 200, 110), 22, .6); p.glow(240, 140, 120, (255, 190, 90), .16)
    h, L = CRED[i]; y = 560 - 46 * (len(L) - 1); text(c, h, 'AlegreyaSans-ExtraBold.ttf', 46, 960, y - 74, (196, 176, 220), a=a, track=2)
    for k, l in enumerate(L): text(c, l, 'CinzelDecorative-Black.ttf' if i < 3 else 'AlegreyaSans-ExtraBold.ttf', 72 if i < 3 else 50, 960, y + 20 + 92 * k, lw=8, line=(50, 14, 20), grad_=((255, 250, 210), (232, 142, 44)), a=a, track=3)
    POST['dim'] = float(np.clip((SHOTS_L['ev_cred'] - q) / 1.2, 0, 1))
# ---- the list
c111, c113, c115, d115 = P111 + part_(111, 2), P113 + part_(113, 1), part_(115, 1), part_(115, 2)
SHOTS_ = [('lo_find', 2.9, lo_find), ('lo_put', 2.6, lo_put), ('lo_beg', P109 + d_(109) + .3, lo_beg), ('lo_lock', P110 + d_(110) + .3, lo_lock), ('lo_quiet', c111, lo_quiet), ('lo_nobody', P111 + d_(111) - c111 + .4, lo_nobody), ('lo_long', P112 + d_(112) + .4, lo_long), ('lo_inside', c113, lo_inside), ('lo_songs', P113 + d_(113) - c113 + .5, lo_songs), ('lo_pot', 1.9, lo_pot), ('lo_ring', 2., lo_ring), ('lo_close', 2.1, lo_close), ('lo_dark', P114 + d_(114) + .8, lo_dark),
          ('ev_melt', 1.5, ev_melt), ('ev_bridge', 2.1, ev_bridge), ('ev_bell', 1.9, ev_bell), ('ev_bowls', 1.4, ev_bowls), ('ev_seris', 2.5, ev_seris), ('ev_voss', 2.8, ev_voss), ('ev_note', 2.6, ev_note), ('ev_mir1', P115 + c115 - 2.6, ev_mir(0)), ('ev_mir2', d115 - c115, ev_mir(1)), ('ev_mir3', d_(115) - d115 + .6, ev_mir(2)), ('ev_mirend', P116 + d_(116) + .7, ev_mirend),
          ('ev_wall', P117 + d_(117) + .8, ev_wall), ('ev_down', 2.6, ev_down), ('ev_hair', P118 + d_(118) + .3, ev_hair), ('ev_won', P119 + d_(119) + .7, ev_won), ('ev_table', 3.3, ev_table), ('ev_open', 2.7, ev_open), ('ev_she', P120 + 1.1, ev_she), ('ev_in', d_(120) + .9, ev_in), ('ev_end', 2.5, ev_end), ('ev_cred', 19.7, ev_cred)]
SHOTS_L = {n: l for n, l, _ in SHOTS_}
SAY_ = [('lo_beg', P109, 109), ('lo_lock', P110, 110), ('lo_quiet', P111, 111), ('lo_long', P112, 112), ('lo_inside', P113, 113), ('lo_dark', P114, 114), ('ev_note', P115, 115), ('ev_mirend', P116, 116), ('ev_wall', P117, 117), ('ev_hair', P118, 118), ('ev_won', P119, 119), ('ev_she', P120, 120)]; 
CUES_ = [('lo_find', 0., 'snow, far away many people who say nothing; until "lo_close"'), ('lo_find', .1, 'slow steps in snow, three'), ('lo_find', 1.3, 'heavy cloth is moved aside'), ('lo_put', 0., 'two people walk, one of them in armour that is too heavy'), ('lo_put', 2.1, 'armour kneels'), ('lo_nobody', 0., 'nothing at all, a whole square of it'), ('lo_pot', .75, 'a small clay pot is set into snow'), ('lo_ring', .1, 'a thin brush on stone'), ('lo_ring', CLICK9, 'the same click and the same deep tone as at the beginning of the film'), ('lo_close', 0., 'the same stone as at the beginning: the floor closes, 1.7 s'), ('lo_close', 1.65, 'stone on stone, shut. And everything above is gone'), ('lo_dark', .6, 'armour strains, the stone does not even creak'), ('lo_dark', 3.3, 'he sits down. Somewhere a drop of water'), ('lo_dark', SHOTS_L['lo_dark'] - .6, 'a great fire, already'),
         ('ev_melt', 0., 'gold boils slowly, a fire under it'), ('ev_bridge', 0., 'water, many feet on metal, a child laughs'), *[('ev_bell', t, 'a bright school bell') for t in (.1, .82, 1.53)], ('ev_bowls', .1, 'a finger along the rims of bowls, one note after the other'), *[('ev_seris', t, 'a candle catches') for t in (.35, .85, 1.3, 1.75)], ('ev_voss', 0., 'an inn, wood, spoons'), ('ev_voss', MISS9 + .05, 'the whole room laughs and claps'), ('ev_note', .5, 'paper is drawn out of wood'), ('ev_note', 2., 'wind over snow, one broom, already'), ('ev_mir1', 0., 'a broom on snow: swish; until "ev_mir3"'), ('ev_mir2', .9, 'two men laugh, far down, under stone'), ('ev_mirend', 4.9, 'the paper slides into the handle'),
         ('ev_wall', .3, 'a very big dog yawns'), ('ev_wall', 1.2, 'its tail on the ground: tap, tap, tap'), ('ev_down', 0., 'a broom on dry ground, and it stops'), ('ev_down', 1.2, 'wood against wood, put down with care'), ('ev_hair', PLUCK, 'a tiny pluck'), ('ev_table', 0., 'evening: a candle, tea, crickets'), *[('ev_table', t, 'KNOCK, a small hand on wood' + (' (long: the hand stays)' if i == 2 else '')) for i, t in enumerate(KNOCK9)], ('ev_table', KN9 + .7, 'nothing'), ('ev_open', .25, 'the door flies open'), ('ev_open', .5, 'crickets, nobody'), ('ev_in', .2, 'small boots, very fast'), ('ev_in', 1.7, 'the door slides shut, softly. Voices behind paper'), ('ev_end', .35, 'the last note; the gold line has the sound of the brush')]
if __name__ == '__main__':
    n_ = SHOTS_L; bad = [(n, a) for n, a, *_ in CUES_ if not 0 <= a < n_.get(n, 0)]; assert not bad, bad; assert len(n_) == len(SHOTS_) and all(n in n_ for n, *_ in SAY_) and all(l > .6 for l in n_.values()), n_
    print('ok', len(SHOTS_), 'shots', {k: round(sum(l for n, l in n_.items() if n[:2] == k), 1) for k in ('lo', 'ev')})
