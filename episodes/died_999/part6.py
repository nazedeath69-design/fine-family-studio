# Section 6 of SCRIPT.md, "The last morning": life 1,000. Nobody throws boots, the forge is cold, one foot in the market, a gate nobody breaks any more, and a line in the grass.   commands: reel9.py
from reel9 import *
from part3 import town, smithy, sweeper, puff, clash, TRY, FORGE
from part5 import straw, loft, BED, SIT, tob, mx, KIT
from places9 import hill
TK = Talk(6); says = TK.says; GB = 24.   # GB: where Garrick is
AN.MOOD.update(listen=(1.15, -.7, .9, 'line'), empty=(.9, -1., .7, 'line'), hurt6=(1.0, -1., .8, 'line', 'tear'), set6=(.95, .25, .3, 'line'), set6_t=(.95, .25, .3, 'small'), set6_s=(.9, .1, .5, 'smile'), calm6=(.62, -.15, .2, 'line'), calm6_t=(.62, -.15, .2, 'small'))
COLD = (((150, 180, 230), .14), ((40, 50, 110), .20), ((16, 16, 60), .30))
beam6 = lambda c, T, a=.2: [(beam(p, [(60, -20), (200, -20), (420, 300), (150, 300)], (255, 226, 150), a, 14), PL.bokeh(p, T, 0, (255, 232, 170), 40, .9)) for p in (AN.Pen(c, -1, .5),) for _ in (0,)]
def sunny(c, T, a=.2):
    with big(c) as p: beam(p, [(60, -20), (200, -20), (420, 300), (150, 300)], (255, 226, 150), a, 14); PL.bokeh(p, T, 0, (255, 232, 170), 40, .9)
def eyes6(c, u, q, T):   # the eyes open. And then he listens
    V = aim(BED + 42, 27, 6.6 - .5 * ease(q / 2.5), 140); loft(c, V, T, 8); straw(c, V, BED + 6, 92, 15, 6, 2); act(c, V, 'tobinb', BED, -1, T, 0, AN.DAY, 0, **dict(up9(dict(hip=(0, 45), nf=(-7, 0), ff=(6, 0), nh=(6, 50), fh=(10, 47)), -27), roll=-88, head=-4, mood='sleep' if q < .7 else 'listen', look=(.0, .5) if q < 1.3 else (-.6, .5), wind=0), blink=0); straw(c, V, BED + 30, 66, 7, -14, 5); sunny(c, T)
def wait6(c, u, q, T):   # one hand up, ready to catch them. Nobody comes
    V = aim(-16 + 4 * u, 50, 2.3 + .1 * u, 142); loft(c, V, T, .6); straw(c, V, BED + 14, 76, 15, 10, 2); k = ease(q / .25) * (1 - ease((q - 1.75) / 1.)); act(c, V, 'tobinb', BED, 1, T, 0, AN.DAY, .34, **dict(SIT, lean=-7, nh=(lerp(10, 26, k), lerp(22, 72, k)), mood='listen' if q < 1.9 else 'empty', look=(.9, .2) if q < 1.9 else (.5, -.7), head=-3 + 12 * ease((q - 1.9) / .6))); straw(c, V, BED + 34, 46, 9, -12, 5)
    with world(c, V, 58, 14) as p: p.fill(p.path([(-40, 3), (40, 3), (48, -7), (-48, -7)]), (40, 20, 26)); p.part(p.path([(-44, 3), (44, 3), (44, 5), (-44, 5)]), 'wood', .8, .4); p.part(p.path([(34, 5), (40, 46), (43, 46), (40, 5)]), 'wood', 1.2, .5)
    with world(c, V, 58, 6) as p: p.part(p.path([(-50, -3.4), (50, -3.4), (52, -9), (-52, -9)]), 'wood', 1.4, .6)
    sunny(c, T, .16)
def cold(c, V, T, n):   # the same four walls, without the fire
    smithy(c, V, T, n)
    with (soft(c, n) if n else world(c, V, 0, 0)) as _: pass
    if look9.ON and look9.has('smithy'): look9.NOW.update(l=look9.L['cold']); c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kSaturation, Alphaf=.8)); c.drawColor(C4((128, 128, 128))); c.restore(); c.drawColor(C4((26, 40, 92), .45)); return
    c.save(); c.scale(4, 4); p = AN.Pen(c, -1, .5); q = p.path([V.at(z, 103) for z in ((-164, 16), (-164, 62), (-146, 84), (-110, 84), (-92, 62), (-92, 16))], 0); p.fill(q, (20, 14, 30)); [p.fill(p.path([V.at((-150 + 11 * i, 17), 102), V.at((-146 + 11 * i, 24 + 3 * (i % 2)), 102), V.at((-139 + 11 * i, 17), 102)], 0), (62, 56, 74)) for i in range(5)]; c.restore(); c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kMultiply)); c.clear(C4((118, 128, 176))); c.restore(); c.drawColor(C4((120, 150, 210), .10))
    with big(c) as p: a, b = V.at((150, 190), 90); beam(p, [(a - 30, b - 30), (a + 30, b - 30), (a - 120, 300), (a - 300, 300)], (220, 232, 255), .26, 10)
def apron6(c, V, T, x=-20, z=46):   # her apron, and under it the first sword she ever made
    with world(c, V, x, z) as p:
        p.c.translate(0, 26); p.c.scale(1.18, 1.08); sw = 1.2 * np.sin(T * 1.1); p.part(p.path([(-3, 88), (3, 88), (3, 94), (-3, 94)]), 'iron', .8, .5); p.stroke([(0, 90), (-9, 76)], 1.3, M['leather'][1]); p.stroke([(0, 90), (9, 76)], 1.3, M['leather'][1]); q = p.path([(-9, 77), (9, 77), (10, 64), (18 + sw, 58), (19 + sw, 20), (6 + sw, 16), (-15 + sw, 19), (-18 + sw, 57), (-10, 64)], 0); p.part(q, 'leather', 3, 1.); p.clip(q); [p.dot(a, b, r, M['leather'][0], .55) for a, b, r in ((6, 40, 2.), (-7, 32, 1.5), (-3, 56, 1.2))]; p.c.restore(); p.part(p.path([(-7 + sw, 46), (8 + sw, 46), (8 + sw, 35), (-7 + sw, 35)], 0), 'leather', 1., .5); p.stroke([(-18 + sw, 58), (0, 56), (18 + sw, 58)], 1.7, M['leather'][0]); p.stroke([(18 + sw, 58), (24 + 2 * sw, 44), (22 + 2 * sw, 34)], 1.3, M['leather'][1])
def forge6(c, u, q, T):   # her apron hangs there, and nobody in this town knows whose it is
    V = View(-20 + 8 * u, 14, 1.62 + .1 * u); cold(c, V, T, .8); apron6(c, V, T); k = ease(q / 1.1)
    with world(c, V, -24, 30) as p: p.part(p.path([(-46, 0), (-40, 0), (-40, 24), (-46, 24)]), 'wood', 1, .5); p.part(p.path([(40, 0), (46, 0), (46, 24), (40, 24)]), 'wood', 1, .5); p.part(p.path([(-52, 24), (52, 24), (52, 28), (-52, 28)]), 'wood', 1.4, .7); p.c.translate(-26, 31); crooked(p)
    x = lerp(120, 50, k); act(c, V, 'tobin', x, -1, T, 0, COLD, .5, **{**({n: v for n, v in P2.walk(-x / 47., 'tobin').items() if n in ('hip', 'nf', 'ff')} if k < .97 else dict(nf=(-10, 0), ff=(9, 0))), 'nh': (11, 42), 'fh': (-6, 42), 'mood': 'empty', 'look': (.8, .2), 'head': -3, 'wind': .1})
def face6(c, u, q, T):   # first it hurts. Then it doesn't any more
    k = ease((q - .95) / .5); V = aim(44, 80 - 3 * (1 - k), 5. + .25 * u, 132); cold(c, V, T, 8); act(c, V, 'tobin', 44, -1, T, 0, COLD, 0, nh=(12, 42), fh=(0, 40), mood='hurt6' if q < 1.05 else 'set6', look=(lerp(.5, .9, k), lerp(-.9, .1, k)), head=lerp(9, -2, k), blink=1 if .97 < q < 1.08 else 0, lean=1)
def hold6(c, u, q, T):   # he doesn't grip it. He just holds it
    V = aim(4, 58, 2.75 + .15 * u, 136); cold(c, V, T, 4); k = ease((q - .1) / .6); s = ease((q - .9) / .5); act(c, V, 'tobin', 2, 1, T, 0, COLD, .4, nh=(lerp(28, 20, k), lerp(34, 56, k)), fh=(-8, 42), ang=lerp(2, 62, k) - 104 * s, mood='set6', look=(.7, lerp(-.6, .1, s)), head=lerp(7, -2, s), nf=(-10, 0), ff=(10, 0), lean=lerp(9, 0, k))
    with big(c) as p: q > .7 and FX.star(p, *V.at((28, 92), 0), 18 * np.exp(-5 * (q - .7)), 4, (240, 248, 255))
def buck6(p, w, t):   # a bucket, the right way round for a bucket
    p.part(p.path([(-11.6, -9), (12.6, -9), (10, 16), (-9, 16)], 0), 'wood', 3, 1.); [p.stroke([(-11.2, y), (12, y)], 1.8, M['iron'][1], 1, 0) for y in (-5, 10)]; p.stroke([(-2, 16), (-3, -9)], .5, M['wood'][0]); p.stroke([(5, 16), (6, -9)], .5, M['wood'][0]); p.stroke([(-10, 13), (-15, 5), (-11, -3)], .9, M['iron'][2])
KIT['garrick_6'] = dict(KIT['garrick_2'] if 'garrick_2' in KIT else KIT['garrick']); AN.MOOD.setdefault('ha', AN.MOOD['laugh9'])
def one6(c, u, q, T):   # he walks past the best knight of the kingdom and moves one foot
    V = View(lerp(-14, 24, ease(q / 2.6)), 14, 1.55); town(c, V, T, 1.5); s = 1.22; f = q - s; x = -150 + 92 * min(q, 2.9); L = lambda i: 5 * abs(np.sin(q * 9 + i)) * (q < s + .5)
    for i, (w, X, z) in enumerate((('k_mason', 96, 40), ('k_miller', 132, 36), ('k_lad', -100, 44))): act(c, V, w, X, -1 if X > 0 else 1, T + i, z, lean=-3 - L(i), head=-3 * L(i) + (0 if q < s + .5 else 6), nh=(12, 46 + L(i) * .5), fh=(7, 44))
    with world(c, V, GB + 44, 8) as p: p.part(p.path([(-20, 0), (20, 0), (23, 20), (-23, 20)]), 'wood', 3, .9); p.fill(p.path([(-20, 20), (20, 20), (18, 17), (-18, 17)]), (110, 190, 220)) if f < .42 else None
    if f < 0: act(c, V, 'garrick', GB, -1, T, 4, AN.DAY, .5, hip=(-3, 43) if q < .7 else (lerp(-3, 10, ease((q - .7) / .5)), 40), lean=lerp(-4, 18, ease((q - .85) / .35)), nh=(lerp(14, 34, ease((q - .8) / .4)), lerp(70, 58, ease((q - .8) / .4))), fh=(-12, 58), ang=lerp(80, 2, ease((q - .85) / .35)), hold=RAPIER, nf=(-16, 0), ff=(15, 0), mood='ha' if q < .7 else 'proud_', look=(.9, -.2), wind=.3)
    else:   # his own speed does the rest
        k = min(1., f / .42); y = 30 * np.sin(np.pi * k); a = ease(k); KIT['garrick']['over_'] = None; o = KIT['garrick']; wet = f > .42; KIT['garrick'] = dict(o, over=both(o.get('over'), on2(buck6))) if wet else o; KIT['garrick'].pop('over_', None)
        act(c, V, 'garrick', lerp(GB, GB + 44, a), -1, T, 6, AN.DAY, .2, **up9(dict(hip=(0, lerp(40, 27, a)), nf=(lerp(-16, 24, a), lerp(0, 24, a)), ff=(lerp(15, 30, a), lerp(0, 20, a)), nh=(lerp(30, 17, a), lerp(60, 40, a)), fh=(-14, 44), lean=lerp(10, -14, a)), y), mood='shock', look=(.5, .8), wind=1. if not wet else .1); KIT['garrick'] = o
        with world(c, V, GB + 44, 2) as p: p.part(p.path([(-20, 0), (20, 0), (23, 20), (-23, 20)]), 'wood', 3, .9); [p.stroke([(-21 + i, 6 + 9 * i), (21 - i, 6 + 9 * i)], 1.6, M['iron'][1], 1, 0) for i in (0, 1)]
        t = f - .42
        with big(c) as p: 0 < t < .8 and [p.dot(*V.at((GB + 44 + 46 * (a_ - .5) * 2 * t * 2, 22 + 90 * b_ * t - 190 * t * t), -2), (1.5 + 2 * g_) * V.s * .6, (150, 214, 240), .9) for a_, b_, g_ in np.random.default_rng(8).uniform(0, 1, (26, 3))]
    g = P2.walk(x / 47., 'tobin'); k = np.exp(-((q - s) / .16) ** 2); act(c, V, 'tobin', x, 1, T, -6, AN.DAY, .5, **{**g, 'nh': (15, 46), 'fh': (-7, 44), 'ang': -42, 'twist': -.7 * k, 'lean': 2 - 9 * k, 'ff': (g['ff'][0] + 15 * k, g['ff'][1]), 'mood': 'set6', 'look': (.9, .1), 'wind': .2}); OA.shake(OA.pulse(q, s + .42, 1.8, 6))
def RAPIER(p, t=0., w=0.): import enemies; enemies.rapier(p, t, w)
def stop6(c, u, q, T):   # nobody laughs any more
    V = aim(112, 86, 2.9 + .12 * u, 130); town(c, V, T, 4); [act(c, V, w, X, -1, T + i, z, nh=(11, 46), fh=(5, 44), head=lerp(0, 9, ease((q - .15 * i) / .3)), lean=lerp(-5, 4, ease((q - .15 * i) / .3))) for i, (w, X, z) in enumerate((('k_miller', 146, 30), ('k_mason', 104, 18), ('k_lad', 74, 6)))]
def gate6(c, u, q, T):   # he comes in on foot, without a helmet, and nothing breaks. All the swords go up
    V = View(-8 + 6 * u, 16, 1.42 + .06 * u); town(c, V, T, 1.6); x = min(-62, -240 + 92 * q); e = ease((q - 1.15) / .16); st = ease((q - 1.9) / .45)
    for i, (w, X, z, h_) in enumerate((('k_mason', 62, 34, axe9), ('k_miller', 102, 28, spear), ('k_dyer', 138, 40, None), ('k_clerk', 84, 52, spear), ('k_lad', 122, 8, None))): act(c, V, w, X + 6 * e, -1, T + i, z, **dict(lean=-7 * e, nh=(lerp(12, 20, e), lerp(46, 62, e)), fh=(lerp(6, 12, e), lerp(44, 56, e)), nf=(-12 - 5 * e, 0), ff=(11 + 4 * e, 0), hip=(-3 * e, 43 - 2 * e)), **(dict(ang=lerp(-50, 24, e), hold=h_ if h_ is axe9 else None if h_ is None else spear) if h_ else dict(ang=lerp(-50, 36, e), hold=plain6)))
    act(c, V, 'corvin_bare', x, 1, T, 6, AN.DAY, .55, **{**(strides(x) if x < -62.5 else dict(hip=(0, 44), nf=(-11, 0), ff=(11, 0))), 'nh': (14, 46), 'fh': (-8, 46), 'ang': -72, 'mood': 'calm6', 'look': (.9, .1), 'wind': .3}); tx = lerp(40, -4, st); act(c, V, 'tobin', tx, 1 if st > 0 and st < 1 else -1 if st <= 0 else 1, T, 0, AN.DAY, .5, **{**(P2.walk(tx / 40., 'tobin') if 0 < st < 1 else dict(nf=(-13, 0), ff=(13, 0))), 'nh': (16, 46), 'fh': (-16 if st >= .9 else -5, 52 if st >= .9 else 44), 'ang': -44, 'mood': 'set6', 'look': (.9, .15), 'wind': .5 * (0 < st < 1)})
def plain6(p, t=0., w=0.): p.part(p.path([(4, 2), (44, 1.8), (50, 0), (44, -1.8), (4, -2)], 0), 'steel', 1, .6); p.part(p.tube([(-7, 0), (4, 0)], (1.3, 1.3)), 'leather', .7, .3); p.part(p.path([(3, 6), (5, 6), (5, -6), (3, -6)]), 'gold', .6, .3)
def both6(c, V, T, n, mt, mc, lt=(.9, .1), lc=(.9, -.3), ht=0., hc=4., dt_=1): town(c, V, T, n); act(c, V, 'corvin_bare', -50, 1, T, 8, AN.DAY, .5, nh=(14, 46), fh=(-8, 46), ang=-72, mood=mc, look=lc, head=hc, wind=.15); act(c, V, 'tobin', -2, dt_, T, 0, AN.DAY, .5, nh=(15, 46), fh=(-14, 52), ang=-44, mood=mt, look=lt, head=ht, nf=(-13, 0), ff=(13, 0))
def withme(c, u, q, T): both6(c, aim(-16, 90, 3.5 + .18 * u, 132), T, 7, 'set6_t' if says(1, T) else 'set6', 'calm6', ht=-3)
def tries6(c, u, q, T): both6(c, aim(-38, 106, 4.1 + .2 * u, 122), T, 8, 'set6', 'calm6_t' if says(2, T) else 'calm6', lc=(.8, -.6), hc=8)
def thisone(c, u, q, T): both6(c, aim(-4, 82, 5. + .25 * u, 134), T, 8, 'set6_t' if says(3, T) else 'set6_s', 'calm6', lt=(.9, .6), ht=-9, dt_=-1)
FOLK = (('mason', -150, 70), ('weaver', -116, 84), ('k_mason', -84, 66), ('lad', -56, 88), ('k_miller', -28, 72), ('miller', 4, 86), ('k_dyer', 34, 68), ('lass', 62, 84), ('baker', 92, 70), ('k_lad', 122, 80), ('dyer', 152, 72))
def line6(c, u, q, T):   # the hill above the town. One line from one end of the world to the other, and everybody takes a step back
    V = View(lerp(-26, 20, ease(u)), 10, 1.24); e = lerp(.55, .8, u); hill(c, V, T, .7, e=e); TN = (((255, 190, 110), .12), ((90, 30, 70), .14 + .1 * u), ((40, 16, 60), .24 + .1 * u)); x = -130 + 74 * q
    for i, (w, X, z) in enumerate(FOLK): k = ease((x - X - 4) / 26); act(c, V, w, X, 1 if i % 2 else -1, T + i, z + 16 * k, TN, .4, nh=(12, 44 + 3 * np.sin(T + i)), fh=(-4, 42), lean=-5 * np.sin(np.pi * k), head=5 * k)
    with big(c) as p: L = [V.at((a, .8 * np.sin(a / 9.)), 34) for a in np.linspace(-260, x + 20, 60)]; p.stroke(L, 7.5 * V.s, (70, 30, 54), .75, 0); p.stroke([(a, b + 2.4) for a, b in L], 2.2 * V.s, (255, 196, 120), .8, 0)
    sweeper(c, V, T, x, 1, 22, TN, **{**dict(P2.walk(x / 40., 'tobin')), 'nh': (18 + 4 * np.sin(q * 7), 50), 'fh': (6 + 3 * np.sin(q * 7), 62), 'ang': -58 + 8 * np.sin(q * 7), 'mood': 'wise_t' if says(4, T) else 'wise', 'look': (.8, -.2)}); puff(c, V, x + 32, (q * 1.1) % 1, 13, 20, 2, -.4)
def two6(c, u, q, T):   # on the other side of it there are only two
    V = View(10, lerp(6, 16, u), 1.5 - .16 * u); hill(c, V, T, .5, e=lerp(.84, .95, u)); TN = (((255, 170, 90), .18), ((80, 20, 64), .22), ((26, 10, 46), .40)); act(c, V, 'corvin_bare', -34, 1, T, 4, TN, .6, nh=(14, 48), fh=(-8, 46), ang=-74, mood='stern', look=(.9, .2), wind=.7); act(c, V, 'tobin', 26, 1, T, 0, TN, .6, nh=(15, 46), fh=(-7, 44), ang=-46, mood='set6', look=(.9, .2), wind=.6)
S6 = [('eyes6', 2.5, eyes6), ('wait6', 3.0, wait6), ('forge6', TK[0] * .58 + .2, forge6), ('face6', TK[0] * .42 + .35, face6), ('hold6', 1.7, hold6), ('one6', 2.75, one6), ('stop6', 1.0, stop6), ('gate6', 2.75, gate6), ('withme', TK[1] + .4, withme), ('tries6', TK[2] + .45, tries6), ('thisone', TK[3] + .75, thisone), ('line6', max(3.2, TK[4] + 1.3), line6), ('two6', 1.9, two6)]
part1.KEYW.update({'thank', 'thank you', 'behind', 'tries', 'with', 'me'})
import faces9; faces9.hero(S6, '6')
R6 = Reel(S6, TK, lambda r: [(r.st('forge6') + .1, 0), (r.st('withme') + .15, 1), (r.st('tries6') + .15, 2), (r.st('thisone') + .2, 3), (r.st('line6') + .7, 4)])
if __name__ == '__main__':
    def mix(w): import mix6; mix6.mix(w, sys.modules['__main__'])
    R6.main(mix)
