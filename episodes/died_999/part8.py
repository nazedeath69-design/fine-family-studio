# Section 8 of SCRIPT.md, "Tomorrow": a real night, two seconds of nothing, rain, a new number, and the sweeper nods.   commands: reel9.py
from reel9 import *
from part3 import town, sweeper, puff, clash, FX
from part5 import loft, straw, BED, SIT, mx, KIT
from part7 import soot
from places9 import roofs
import part3b as P3, knights
TK = Talk(8); says = TK.says
AN.MOOD.update(rest8=(.6, -.5, .3, 'line'), rest8_t=(.6, -.5, .4, 'small'), think8=(.9, -.5, .9, 'line'), think8_t=(.9, -.5, .9, 'small'), warm8=(.75, -.4, .8, 'smile'), joy8=(0, -.6, 1.3, 'grin', 'flush'), joy8_=(1.1, -.6, 1.4, 'grin', 'flush'))
NT = (((150, 170, 230), .16), ((40, 50, 110), .28), ((14, 16, 56), .42)); RT = (((190, 210, 236), .12), ((70, 90, 140), .16), ((30, 36, 80), .22))
STARS = np.random.default_rng(99).uniform(0, 1, (150, 4))
@look9.painted('stars')
def night(c, V, T, n=0.):   # the roof again, the same roof. And for the first time in a hundred years there are stars over it
    roofs(c, V, T, n); c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kMultiply)); c.clear(C4((62, 70, 138))); c.restore(); hz = V.at((0, 40), 380)[1]
    with big(c) as p:
        G = [(-60, -60), (540, -60), (540, max(0, hz)), (-60, max(0, hz))]; c.save(); c.clipRect(skia.Rect.MakeLTRB(-60, -60, 540, max(1, hz))); grad(c, (-60, -60, 540, max(10, hz)), ('0c1034', '1c2860', '4c5c98')); [p.dot(480 * a, hz * b, .5 + .9 * g, (255, 250, 226), (.45 + .5 * g) * (.75 + .25 * np.sin(T * (1 + 2 * h) + 9 * h))) for a, b, g, h in STARS]; p.glow(392, hz * .24, 60, (200, 214, 255), .5); p.dot(392, hz * .24, 13, (250, 246, 226)); p.dot(398, hz * .24 - 3, 11.5, (24, 32, 78)); c.restore()
def roof8(c, V, T, n=0.):
    night(c, V, T, n)
    with big(c) as p: [p.glow(*V.at((x, y), 300), 9, (255, 196, 100), .8) for x, y in ((-170, 20), (-90, 26), (-20, 16), (60, 24), (130, 18), (210, 26))]   # every lamp is on. Nobody dares to sleep
def seat8(c, V, x, z, w=26):
    with world(c, V, x, z) as p: p.part(p.path([(-w, 0), (w, 0), (w, 17), (-w, 17)]), 'wood', 2, .8); [p.stroke([(a, 1), (a, 16)], .6, M['wood'][0]) for a in (-w + 9, 0, w - 9)]
def pair8(c, V, T, mc, mt, lc=(.5, .6), lt=(.5, .6), hc=0., ht=0., n=0., bl=0):
    roof8(c, V, T, n); seat8(c, V, -6, 14, 62); act(c, V, 'corvin_shirt', -34, 1, T, 10, NT, .4, hip=(-2, 19), nf=(24, 0), ff=(17, 0), nh=(18, 32), fh=(10, 30), lean=6, head=hc, mood=mc, look=lc, wind=.15); act(c, V, 'tobinb', 30, -1, T, 4, NT, .4, **dict(hip=(0, 24), nf=(20, 0), ff=(26, 0), nh=(17, 28), fh=(12, 27), lean=5, head=ht, mood=mt, look=lt, wind=.15), **({'blink': bl} if bl else {}))
def night8(c, u, q, T): pair8(c, View(lerp(10, 0, u), lerp(26, 12, ease(u)), lerp(1.3, 1.55, ease(u))), T, 'rest8', 'think8', hc=-8, ht=-8)
def people8(c, u, q, T): pair8(c, aim(-12, 76, 3.5 + .2 * u, 128), T, 'rest8_t' if says(0, T) else 'rest8', 'think8', (.8, -.1), (.8, .1), 2, 0, 5)
def think8(c, u, q, T): pair8(c, aim(26, 66, 4.5 + .2 * u, 132), T, 'rest8', 'think8_t' if says(1, T) and q > .1 else 'warm8' if q > TK[1] + .2 else 'think8', (.8, 0), (.3, .9) if q < .9 else (.8, .3), 0, -5 * ease(q / .4) + 4 * ease((q - .9) / .3), 6)
def close8(c, u, q, T):   # he fights it. He has never slept from a day into the next one
    V = aim(26, 68, 5.2 + .3 * u, 132); k = np.interp(q, (0, .35, .5, .75, 1.05, 1.15, 1.45), (0, .75, .1, .1, 1, .55, 1)); pair8(c, V, T, 'rest8', 'rest8', (.8, 0), (.6, .1), 0, 3 + 11 * k, 7, float(k) if k > .4 else .01)
def black8(c, u, q, T): c.clear(C4((0, 0, 0)))   # a blink long, the rain is already there: longer, and people think the film is over
def wet8(c, T, a=1.):   # rain between us and the world
    with big(c) as p: [p.stroke([(x, y), (x - 5 - 5 * g, y + 20 + 22 * g)], .5 + .7 * g, (210, 226, 250), a * (.28 + .4 * g)) for i, (b, e, g) in enumerate(np.random.default_rng(77).uniform(0, 1, (120, 3))) for x in ((b * 560 + 40 * ((T * (1.6 + g) + e) // 1) * .37) % 560 - 20,) for y in (((T * (1.6 + g) + e) % 1) * 330 - 40,)]
def wake8(c, u, q, T):   # no bell. Something else is drumming on the roof
    V = aim(BED + 42, 27, 6.4 - .4 * ease(q / 1.6), 140); loft(c, V, T, 8); c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kMultiply)); c.clear(C4((150, 164, 204))); c.restore(); straw(c, V, BED + 6, 92, 15, 6, 2); act(c, V, 'tobinb', BED, -1, T, 0, RT, 0, **dict(up9(dict(hip=(0, 45), nf=(-7, 0), ff=(6, 0), nh=(6, 50), fh=(10, 47)), -27), roll=-88, head=-4, mood='sleep' if q < .4 else 'think8' if q < 1. else 'joy8_', look=(-.5, .6) if q < .9 else (-.8, .2), wind=0, blink=0)); straw(c, V, BED + 30, 66, 7, -14, 5)
    q < .4 and c.drawColor(C4((0, 0, 0), float(1 - ease(q / .4))))   # out of the dark with him
def rtown(c, V, T, n=0.): town(c, V, T, n); c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kMultiply)); c.clear(C4((136, 146, 176))); c.restore(); c.drawColor(C4((128, 138, 162), .24))
def rings8(c, V, T):
    with big(c) as p:
        for i, (a, b, f) in enumerate(np.random.default_rng(6).uniform(0, 1, (44, 3))): t = (T * 1.7 + f) % 1; n = int(T * 1.7 + f); X, Y = V.at((V.cx - 190 + (a * 380 + 97 * n) % 380, 0), 70 - 120 * b); r = (1 + 7 * t) * V.s * .8; p.stroke([(X + r * np.cos(z), Y + .26 * r * np.sin(z)) for z in np.linspace(0, 6.3, 14)], .7, (224, 236, 255), .7 * (1 - t))
def rain8(c, u, q, T):   # in a thousand mornings it had never rained
    V = View(lerp(-60, 46, ease(u)), 18, 1.42); rtown(c, V, T, .9); rings8(c, V, T); x = -190 + 150 * q; x = min(x, 44); k = ease((q - 1.25) / .3); g = P2.walk(x / 47., 'tobinb'); h = 20 * abs(np.sin((q - 1.5) * 5)) * k
    for w, X, z, d in (('weaver', 120, 44, -1), ('baker', 160, 50, -1), ('mason', -120, 56, 1)): act(c, V, w, X, d, T + X, z, RT, .4, nh=(14, 66), fh=(8, 64), mood='warm', lean=6)
    with world(c, V, x - 12, -6) as p: a = max(0, q - 1.3); 0 < a < .5 and [p.dot((20 * i - 50) * a * 2.4 + 12, 46 * a * (1 + i % 3) - 190 * a * a + 2, 1.5, (230, 240, 255), .9) for i in range(6)]
    act(c, V, 'tobinb', x, 1, T, 0, RT, .45, **up9({**(dict(g, lean=16) if k < .5 else dict(hip=(0, 43), nf=(-11, 0 + .4 * h), ff=(11, .3 * h), lean=-8)), 'nh': (lerp(24, 35, k), lerp(66, 76, k)), 'fh': (lerp(-16, -35, k), lerp(56, 56, k)), 'mood': 'joy8_' if q < 1.2 else 'joy8', 'head': lerp(0, -15, k), 'look': (.6, .8), 'wind': .5}, h)); wet8(c, T)
def hatman(p, x, y, r, s=1.):
    c = p.c; c.save(); c.translate(float(x), float(y)); c.rotate(float(r)); c.scale(s, s); p.part(p.path([(-15, 0), (-9, 2.4), (9, 2.4), (15, 0), (9, -2), (-9, -2)], 1), 'plum', 1.4, .6); p.part(p.path([(-8, 1), (-7, 11), (0, 13), (7, 11), (8, 1)], 1), 'plum', 1.8, .8); p.stroke([(-8, 3), (8, 3)], 1.8, M['gold'][1], 1, 0); c.restore()
def hat8(c, u, q, T):   # the man with the hat. Only this time nobody knows where it will land
    V = View(lerp(8, -4, u), 24, 1.5); rtown(c, V, T, .9); rings8(c, V, T); a = max(0, q - .38); act(c, V, 'clerk', -52, 1, T, 12, RT, .45, nh=(lerp(12, 27, ease(a / .25)), lerp(46, 84, ease(a / .25))), fh=(-9, 46), lean=10 * ease(a / .3), mood='wow' if a > 0 else 'calm', look=(.8, .6), wind=.9)
    hx0, hy = (-50, 101) if a <= 0 else (-50 + 120 * a + 16 * np.sin(5 * a), 101 + 74 * a - 34 * a * a + 9 * np.sin(7 * a)); act(c, V, 'tobinb', 34, 1 if a > .5 else -1, T, 0, RT, .45, nh=(14, 50), fh=(-4, 46), mood='joy8_' if a < .9 else 'wow' if a < 1.2 else 'joy8_', look=(.6, .9), head=-9 * ease(a / .4), lean=-4, wind=.5)
    with world(c, V, 0, 10) as p: hatman(p, hx0, hy, -6 + 320 * a if a > 0 else -6)
    wet8(c, T)
PL8 = ((70, 42, 30), (196, 140, 66), (244, 200, 110), (255, 240, 190))
def number8(c, u, q, T):   # 64 off. And a new one
    c.save(); c.scale(4, 4); grad(c, (-60, -60, 540, 330), ('8ccbe6', 'ffe8c0')); p = AN.Pen(c, -1, .5); p.glow(420, 20, 160, (255, 240, 180), .8); WD = ((44, 24, 28), (104, 64, 50), (146, 96, 68), (200, 146, 100)); k = 1 + .05 * u; c.translate(240, 135); c.scale(k, k); p.part(p.path([(-178, -104), (178, -104), (178, 260), (-178, 260)]), WD, 7, 1.5); p.part(p.path([(-190, -116), (190, -116), (182, -100), (-182, -100)], 0), WD, 4, 1.)
    fl = float(np.clip((q - .3) / .32, 0, 1)); w = np.cos(np.pi * fl); back = fl > .5; c.save(); c.translate(0, -46); c.save(); c.scale(1, float(max(.04, abs(w)))); p.part(p.path([(-150, -38), (150, -38), (154, 38), (-152, 38)], 0), PL8, 5, 1.6); [p.dot(a, 0, 3.4, PL8[0]) for a in (-138, 138)]; c.scale(.25, .25); pr = ease((q - .85) / .55)
    if not back: PL.text(c, '64', 'Bangers-Regular.ttf', 230, -380, 82, PL8[0], mid=True); PL.text(c, 'TOBIN', 'Bangers-Regular.ttf', 190, 130, 68, PL8[0], mid=True)
    else:
        if pr > 0: c.save(); c.clipRect(skia.Rect.MakeLTRB(-600, lerp(-120, 130, pr) - 250, 600, lerp(-120, 130, pr))); PL.text(c, '1', 'Bangers-Regular.ttf', 270, -380, 96, (196, 52, 44), mid=True); c.restore()
        PL.text(c, 'TOBIN', 'Bangers-Regular.ttf', 190, 130, 68, PL8[0], mid=True)
    c.restore(); c.restore(); P3.plate9(p, c, 0, 40, 2.1, 1, 0); p.fill(p.path([(-46, 31), (46, 31), (46, 49), (-46, 49)]), (182, 126, 84), 0) ; [p.part(p.path([(-132, 84 + 44 * j), (132, 84 + 44 * j), (134, 118 + 44 * j), (-133, 118 + 44 * j)], 0), ((50, 26, 26), (128, 82, 56), (182, 126, 84), (236, 190, 134)), 3, 1.2) for j in (0, 1)]
    if q > .72:   # her hand, and a brush
        x, y = -88 + 7 * np.sin(q * 9) * (pr < 1), lerp(-76, -18, pr); o = 150 * (1 - ease((q - .7) / .16)) + 190 * ease((q - 1.5) / .25); c.save(); c.translate(float(x + o), float(y + .5 * o)); p.stroke([(0, 0), (26, 22)], 3.2, M['wood'][1]); p.fill(p.path([(-5, -7), (3, 3), (7, 0), (2, -8)], 1), (196, 52, 44)); p.part(p.tube([(150, 120), (70, 60), (38, 32)], (20, 15, 12)), 'teal', 4, 1.6); p.part(p.path([(42, 28), (34, 18), (22, 14), (16, 20), (24, 30), (32, 40)], 1), 'skin', 2.4, 1.); c.restore()
    c.restore(); .3 < q < .75 and OA.shake(1.2 * np.exp(-16 * abs(q - .62)))
def royal(p, t=0., w=0.):   # the great sword of the kingdom: as long as he is, and twice as proud
    p.part(p.path([(7, 5.4), (66, 4.6), (84, 0), (66, -4.6), (7, -5.4)], 0), 'steel', 2.4, 1.2); p.stroke([(9, 0), (74, 0)], 1., M['steel'][0]); p.part(p.path([(3, 17), (8, 15), (8, -15), (3, -17), (1, 0)], 1), 'gold', 1.8, .8); p.part(p.tube([(-17, 0), (4, 0)], (2.2, 2.2)), 'wine', .9, .4); p.dot(-19, 0, 4., M['gold'][0]); p.dot(-19, 0, 3., M['gold'][2]); p.dot(5.5, 0, 2.4, (200, 50, 60))
def sword8(c, u, q, T):   # and the great sword of the kingdom falls over. With him
    V = View(lerp(2, 14, u), 10, 1.5); town(c, V, T, 1.1); f = float(np.clip((q - .75) / .42, 0, 1)) ** 2; dn = q > 1.17; b = 3.5 * abs(np.sin((q - 1.17) * 13)) * np.exp(-7 * (q - 1.17)) if dn else 0
    for w, X, z, d in (('k_mason', -96, 40, 1), ('k_miller', -128, 46, 1), ('k_lad', 128, 30, -1), ('k_dyer', 158, 44, -1)): act(c, V, w, X, d, T + X, z, AN.DAY, .5, nh=(15, 60 + 7 * abs(np.sin(T * 7 + X)) * (not dn)), fh=(10, 60 + 7 * abs(np.sin(T * 7 + X + 1)) * (not dn)), lean=3)
    act(c, V, 'elin', -52, 1, T, 12, AN.DAY, .5, nh=(lerp(18, 14, f), lerp(56, 74, dn)), fh=(-6, 44), mood='joy' if not dn else 'talk_e', look=(.8, .1)); wob = 5 * np.sin(q * 8) * (1 - f); act(c, V, 'tobinb', 6 + 8 * f, 1, T, 0, AN.DAY, .5 * (1 - .5 * f), **(up9(dict(hip=(0, 43), nf=(-12, 0), ff=(12, 0), nh=(18, 52), fh=(17, 64), lean=3 + .5 * wob, ang=86 + wob), 0) if f == 0 else {**up9(dict(hip=(lerp(0, 8, f), lerp(43, 40, f)), nf=(-12, 0), ff=(12, 4 * f), nh=(20, 54), fh=(19, 62), lean=3), 6 * f - 34 * max(0, f - .6) / .4 + b), 'ang': 84, 'roll': 78 * f}), hold=royal, mood='steady' if q < .5 else 'shock' if not dn else 'joy8_', look=(.7, .5), head=-3); dn and puff(c, V, 62, (q - 1.17) / .8, 30, -4, 3); OA.shake(OA.pulse(q, 1.17, 3., 5))
def nod8(c, u, q, T):   # SWEEPER: Better. He has looked at the sword, and not at the number
    V = aim(-4, 82, 3.5 + .2 * u, 130); town(c, V, T, 5); k = ease((q - .55) / .2) * (1 - ease((q - .85) / .25)); sweeper(c, V, T, -34, 1, 10, **{'nh': (16, 50), 'fh': (6, 60), 'ang': -76, 'lean': 4, 'mood': 'wise_t' if says(2, T) else 'kind' if q > .9 else 'wise', 'look': (.8, -.5) if q < .5 else (.9, 0), 'head': 2 + 11 * k}); act(c, V, 'tobinb', 30, -1, T, 0, AN.DAY, .5, nh=(16, 54), fh=(-3, 44), ang=62, hold=crooked, mood='warm8' if q > .9 else 'think8', look=(.8, .2))
def end8(c, u, q, T):   # wet through, and the happiest face of the film
    V = aim(lerp(6, 2, u), 74, lerp(4.6, 3.5, ease(u)), 134); rtown(c, V, T, 5); t = TK[3] + .35; soot and act(c, V, 'elin', 46, -1, T, 14, RT, .4, nh=(14, 50), fh=(-4, 44), mood='warm', look=(.8, .1), wind=.3) if q > 0 else None; act(c, V, 'tobinb', 0, 1, T, 0, RT, 0, nh=(16, 50), fh=(-12, 44), head=-7 + 2 * np.sin(q * 1.6), lean=-2, mood='joy8_' if (q % 2.6) < 1.9 else 'joy8', look=(.5, .7 * (1 - ease((q - t) / .5)) + .1), wind=.4); wet8(c, T)
def fin8(c, u, q, T):   # the whole town in the rain, and one who stands in it on purpose
    V = View(0, lerp(24, 48, ease(u)), lerp(1.24, 1.02, ease(u))); rtown(c, V, T, .2); rings8(c, V, T); c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Blend(C4((150, 160, 190)), skia.BlendMode.kModulate))); __import__('memes9').bird(c, V, -128, T, ease((q - 1.6) / .25), 110); c.restore()   # and the bird, which nobody mentions
    for w, X, z, d in (('corvin_shirt', -70, 22, 1), ('elin', 64, 12, -1), ('boy9', -34, 16, 1), ('garrick', 142, 40, -1), ('baker', -136, 46, 1), ('lass', 104, 24, -1), ('weaver', -166, 54, 1)): act(c, V, w, X, d, T + X, z, RT, .42, nh=(14, 46), fh=(-5, 42), mood='warm' if w != 'garrick' else 'vex_', wind=.3)
    act(c, V, 'tobinb', 4, 1, T, 0, RT, .42, hip=(0, 43), nf=(-11, 0), ff=(11, 0), nh=(34, 76), fh=(-34, 56), head=-14, lean=-7, mood='joy8', wind=.4); wet8(c, T); a = ease((q - .7) / .4); a > 0 and PL.text(c, 'THE END', 'Bangers-Regular.ttf', 170, 960, 300, (255, 248, 226), (40, 16, 36), 24) if a > .5 else None; k = ease((q - 2.3) / .7); k > 0 and c.drawColor(C4((0, 0, 0), float(k)))
S8 = [('night8', 1.9, night8), ('people8', TK[0] + .55, people8), ('think8', TK[1] + 1., think8), ('close8', 1.7, close8), ('black8', .45, black8), ('wake8', 1.6, wake8), ('rain8', 2.9, rain8), ('hat8', 1.75, hat8), ('number8', 1.9, number8), ('sword8', 1.95, sword8), ('nod8', .75 + TK[2] + .6, nod8), ('end8', TK[3] + TK[4] + .95, end8), ('fin8', 3.1, fin8)]
part1.KEYW.update({'people', 'next', 'day', 'breakfast', 'better', 'tuesday', 'worth', 'every', 'hundred'})
import faces9; faces9.hero(S8, '8')
R8 = Reel(S8, TK, lambda r: [(r.st('people8') + .25, 0), (r.st('think8') + .35, 1), (r.st('nod8') + .75, 2), (r.st('end8') + .25, 3), (r.st('end8') + .25 + TK[3] + .3, 4)])
if __name__ == '__main__':
    def mix(w): import mix8; mix8.mix(w, sys.modules['__main__'])
    R8.main(mix)
