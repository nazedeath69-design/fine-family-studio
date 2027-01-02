# Section 1 of SCRIPT.md, "The first time": the arena, the loft, the bell, the title. The same tools and the same look as film 1.
#   python3 part1.py check | still T out.png | sheet out.png [shot ...] | part k out.mp4 [n] | mix out.wav        voices: see ../sealed_1000/speak.py, lines.json
import sys, os, json
D9 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D9)
from knights import *
import look9, part2_anime as P2, opening_anime as OA, names as NM
from part2_anime import sm_, lerp, aim, seq, lev, world, big, soft, beam, ease
P2.D_, P2.LINE = D9, json.load(open(f'{D9}/lines.json')); _d = f'{D9}/voice/dur.json'; P2.DUR = json.load(open(_d)) if os.path.exists(_d) else [1.9, 2.6, 1.7, .6, 3.6, 1.0, .7]; d_ = P2.d_; P2._wav.cache_clear()
VOX_ = os.path.exists(f'{D9}/voice/00.wav'); SAND9 = ((40, 26, 50), (104, 76, 92), (164, 124, 116), (232, 196, 164))
INK9 = dict(tobin=(255, 232, 170), elin=(176, 236, 224), corvin=(190, 200, 230))
mouth = lambda i, T: VOX_ and lev(i, T) > .16
# ---- who else is here. Sixty-two famous helmets
def bucket(kind, col):   # 0 flat pot with a feather tail, 1 pointed snout, 2 horns, 3 a high brush like a rooster
    def f(p, w, t):
        fl = lambda k, z=0.: -w * k + .2 * k * np.sin(t * 3 + z)
        if kind < 2: AN.locks(p, [((-1, 13), (-13 - 4 * w, 17), 3., -3, 2), ((-2, 12), (-17 - 4 * w, 9), 3., -2.4, 2.4), ((0, 13), (-7 - 3 * w, 21), 2.6, -2, 1.6)] if kind == 0 else [((-3, 13), (-9 - 5 * w, 27), 2.6, -4, 2), ((-4, 12), (-16 - 5 * w, 23), 2.6, -4, 2)], col, fl)
        if kind == 2: [p.part(p.path([(a, 9), (a + 4.6 * b, 11), (a + 10 * b, 17), (a + 9.6 * b, 25), (a + 6 * b, 17.4), (a, 14)], 1), 'cream', 1.2, .5) for a, b in ((-7, -1), (7, 1))]
        if kind == 3: p.part(p.path([(10, 11), (12 - w, 20), (5 - 2 * w, 25), (-5 - 3 * w, 25.6), (-14 - 4 * w, 20), (-17 - 4 * w, 9), (-15 - 3 * w, -4), (-9, -2), (-8, 9), (0, 14)], 1), col, 3, 1.); [p.stroke([(a * .8, 13 - abs(a) * .1), (a * 1.05 - 2 * w, 23 - .05 * a * a)], .5, M[col][0], .7) for a in (-9, -4, 1, 6)]
        q = p.path({0: [(-9.6, -9), (-9.8, 8), (-8, 14), (7.6, 14.6), (10, 8), (10.6, -3), (8.4, -11), (0, -12.4)], 1: [(-9.6, -8), (-9.8, 7), (-5, 14), (2, 16), (9, 7), (17.4, -2), (9, -10), (0, -12)], 2: [(-9.8, -6), (-10.4, 6), (-7, 13), (0, 15), (7, 13), (10.6, 6), (10.6, -6), (5, -12), (-4, -12)], 3: [(-9.6, -9), (-9.8, 7), (-4, 13), (4, 13.4), (9.4, 7), (12, -1), (8, -11), (0, -12)]}[kind], 0 if kind == 0 else 1); p.part(q, 'tin' if kind in (0, 2) else 'steel', 3., 1.1); p.clip(q); p.stroke([(-1, 1.4), (12, 1.8)], 1.7, (20, 14, 30)); p.stroke([(5.6, 14), (5.8, -12)], 1.1, M['gold'][2] if kind in (0, 3) else M['steel'][1]); [p.dot(a, b, .55, (20, 14, 30)) for a in (2, 4, 8) for b in (-4, -6.4)]; p.c.restore()
    return on2(f)
def shield(kind, col): return lambda p, nk, U, sd, hc, hu, hs, hip, w, t, k: (lambda g: (p.part(p.path([g(a, b) for a, b in ([(10.5 * np.cos(z), 10.5 * np.sin(z)) for z in np.linspace(0, 6.283, 17)[:-1]] if kind else [(-9, 11), (0, 13), (9, 11), (8.4, -2), (0, -16), (-8.4, -2)])], kind), col, 3, 1.2), p.stroke([g(0, 9), g(0, -11)] if not kind else [g(-7, 0), g(7, 0)], 1.6, M['gold'][2]), p.dot(*g(0, 0), 2.6, M['gold'][2]), p.dot(*g(-.5, .6), 1., M['gold'][3])))(lambda a, b: nk * .5 + hip * .5 - sd * 6.5 + sd * a + U * b)
def spear(p, t=0., w=0.): p.part(p.tube([(-44, 0), (40, 0)], (1.3, 1.3)), 'wood', .8, .4); p.part(p.path([(38, -3.4), (54, 0), (38, 3.4)], 0), 'steel', 1., .5); p.fill(p.path([(37, 0), (24, -9 - 2 * np.sin(t * 4)), (22, 0)], 0), M['red'][2])
def axe9(p, t=0., w=0.): p.part(p.tube([(-16, 0), (30, 0)], (1.5, 1.4)), 'wood', .8, .4); p.part(p.path([(21, 2), (18, 13), (27, 16), (36, 12), (32, 2)], 1), 'steel', 1.6, .7)
K9 = ('k_mason', 'k_clerk', 'k_baker', 'k_miller', 'k_dyer', 'k_lad')
for n_, (b_, ht, wd, cl, kd, sh_, hd) in zip(K9, (('mason', 1.04, 1.08, 'red', 2, (1, 'red'), axe9), ('clerk', .93, .88, 'teal', 1, None, spear), ('baker', .84, 1.16, 'must', 0, (1, 'must'), None), ('miller', 1.13, .94, 'plum', 3, None, spear), ('clerk', .99, 1., 'green', 0, (0, 'green'), None), ('mason', .78, .84, 'sky', 1, (0, 'sky'), None))):
    B_ = AN.BUILD[b_]; SR.person(n_, 'dark', SR.SHORT, SR.FRINGE, SR.BR_, (ht, *(z * wd for z in B_[1:7]), .80, 0), dict(top='steel', skirt=cl, sl='steel', hem='gold', legs='iron', boot='steel', col=cl, cuff='steel', hand='leather', ln=17), 0); KIT[n_] = dict(over=both(plate1('steel', 1.), bucket(kd, cl), *([shield(*sh_)] if sh_ else [])), **(dict(hold=hd) if hd else {}))
SR.person('tobinb', 'sand', SR.SHORT, SR.MESS, SR.BL_, AN.BUILD['tobin'], dict(AN.WEAR['tobin'], boot='cream', hem='cream'), 0, 1); KIT['tobinb'] = dict(under=quilt); SR.person('broom9', 'steel', SR.SHORT, SR.MESS, SR.BL_, AN.BUILD['mason'][:7] + (.80, 0), dict(AN.WEAR['tobin'], top='sky', sl='sky', cuff='sky'), 0); KIT['broom9'] = dict(hold=OA.BRM(6))   # in bed: socks, no helmet
AN.MOOD.update(sleep=(0, -.2, .6, 'line'), up_=(1.3, -1., 1.4, 'small', 'sweat'), dread9=(1.34, -1.1, 1.5, 'line', 'gloom'), call9=(1.3, -1.1, .9, 'open'), talk_e=(.9, -.45, 1., 'small', 'flush'), laugh9=(0, -.5, 1.2, 'grin', 'flush'), hm=(1., -.3, .8, 'line'))
CAMV = [None]   # the camera of the last figure drawn, for gore9.py
def act(c, V, who, x, d, T, z=0., tone=AN.DAY, sh=.52, **q):
    CAMV[:] = [V, tone]; g9 = sys.modules.get('gore9'); l_ = g9 and g9.LOSE.get(who); l_ and q.update(lost=l_)
    if g9 and who in g9.HIT: a_ = g9.HIT[who]; q.update(mood='pain' if a_ < .36 else q.get('mood', 'calm'), head=q.get('head', 0) + 22 * np.exp(-((a_ - .09) / .07) ** 2) - 9 * np.exp(-((a_ - .25) / .09) ** 2))
    k = KIT[who]; b = who if who in KIT and not who.startswith(('tobin_', 'corvin_')) else who.split('_')[0]; p = {**STAND, 'prop': None, 'blink': PL.blink(T, abs(x) + z) if q.get('mood') != 'sleep' else 0, **{a: f for a, f in k.items() if a != 'hold'}, **q}
    if 'ang' in q: p.update(prop=1, hold=q.get('hold', k.get('hold')))
    old = M['skin']; M['skin'] = SR.WHO3[b][0]; AN.HOOD[0] = 0; PL.man(c, V, b, x, d, p, T, z, tone, sh); M['skin'] = old
up9 = lambda p, h: {**p, **{k: (p[k][0], p[k][1] + h) for k in ('hip', 'nh', 'fh', 'nf', 'ff')}}   # the whole body, higher or lower
LOOSE = dict(hip=(0, 45), nf=(-15, 6), ff=(16, 10), nh=(24, 70), fh=(-20, 66), lean=-8, head=-10)
def toss(t, vx, vy, spin, h0=0.):   # somebody flies: -> how far, pose. He lands on his back and slides a little
    tl = (vy + np.sqrt(vy * vy + 2 * 560 * (h0 + 37))) / 560; u = min(t, tl); h = h0 + vy * u - 280 * u * u; r = spin * u / tl; s = max(0, t - tl); return vx * (u + .18 * (1 - np.exp(-6 * s))), dict(up9(LOOSE, max(h, -36.)), roll=r), s
def sword9(V, hand, ang, l=67, HT=1.38): a = np.radians(ang); return V[0] + 1 * (hand[0] + l * np.cos(a)) * HT, (hand[1] + l * np.sin(a)) * HT
# ---- the arena: pale stone, warm sand, half the kingdom on the steps
FOLK9 = tuple(tuple(int(.72 * a + .28 * b) for a, b in zip(hx(z), (236, 196, 160))) for z in 'b8503c 3c7c8c d8a440 6c5494 5c8848 c87084 8c5a3c e8dcc0 4c5c94'.split()); HAIR9 = tuple(hx(z) for z in '4a3028 8a5c34 c89c54 2c2430 b0a8a0'.split()); GW = -300.   # where the gate is
ST9 = tuple(hx(z) for z in '4c3040 a87c70 d8b294 f8dcb8'.split())
@look9.painted('arena', more=lambda c, V, T, n=0., joy=.3, gate=-1., *_: in_gate(c, V, T, gate))
def arena(c, V, T, n=0., joy=.3, gate=-1., li=1.):   # joy: how much the people jump. gate: seconds since it flew open, < 0 = closed
    import contextlib
    with (soft(c, n) if n else contextlib.nullcontext()):
        c.save(); c.scale(4, 4); p = AN.Pen(c, -1, .5); k = lambda z: V.s * PL.kz(z); at = V.at; yw = at((0, 0), 262)[1]; grad(c, (-40, -60, 520, max(20, yw)), ('5fb4e0', 'a8dcf0', 'ffeec8'), [0, .55, 1.]); p.glow(400, 20, 170, (255, 236, 170), .9)
        for x, y, r in ((60, 30, 1.), (230, 16, 1.4), (420, 52, .9)): x = (x - .05 * V.cx + 3 * T) % 620 - 70; [p.dot(x + a * r, y + b * r + .1 * V.cy, e * r, (255, 250, 240), .9) for a, b, e in ((-16, 2, 8), (-5, -3, 12), (9, -1, 10), (20, 3, 7))]; p.fill(p.path([(x - 24 * r, y + 4 * r + .1 * V.cy), (x + 27 * r, y + 4 * r + .1 * V.cy), (x + 24 * r, y + 11 * r + .1 * V.cy), (x - 20 * r, y + 11 * r + .1 * V.cy)], 1), (255, 250, 240), .9)
        for j in (4, 3, 2, 1, 0):   # five steps of people
            z = 268 + 24 * j; h = 62 + 21 * j; s = k(z); y = at((0, h), z)[1]; p.fill(p.path([(-60, y), (540, y), (540, y + 40 * s), (-60, y + 40 * s)]), ST9[2 if j % 2 else 1]); p.stroke([(-60, y), (540, y)], .7, ST9[3], .8, 0); x0, x1 = V.cx - 270 / s, V.cx + 270 / s
            for i in range(int(x0 // 13), int(x1 // 13) + 2):
                a, b, e = np.random.default_rng(i * 7 + j * 1009 + 90000).uniform(0, 1, 3); hop = 7 * joy * abs(np.sin(T * (6 + 3 * a) + 6 * b)); X, Y = at((i * 13 + 5 * a, h + 1 + hop), z); q = FOLK9[int(a * 8.99)]; g_ = float(np.random.default_rng(i * 31 + j * 77 + 90009).uniform(0, 1)); s_ = s; s = s_ * (.84 + .32 * g_); p.fill(p.path([(X - 4.8 * s, Y), (X - 4.2 * s, Y - 9 * s), (X, Y - 11 * s), (X + 4.2 * s, Y - 9 * s), (X + 4.8 * s, Y)], 1), q); p.dot(X, Y - 14.5 * s, 3.7 * s, (246, 200, 164)); p.fill(p.path([(X - 4. * s, Y - 14 * s), (X - 3 * s, Y - 18.6 * s), (X + 1 * s, Y - 19.4 * s), (X + 4 * s, Y - 16 * s), (X, Y - 16.4 * s)], 1), HAIR9[int(b * 4.99)]); g_ > .8 and p.fill(p.path([(X - 6.6 * s, Y - 16.6 * s), (X - 2.6 * s, Y - 17.4 * s), (X - 2 * s, Y - 23 * s), (X + 2.4 * s, Y - 23 * s), (X + 2.8 * s, Y - 17.2 * s), (X + 6.6 * s, Y - 16 * s)], 1), FOLK9[int(b * 8.99)]); g_ < .05 and (p.stroke([(X + 5 * s, Y - 6 * s), (X + 7 * s, Y - 30 * s)], .9 * s, (110, 74, 50)), p.fill(p.path([(X + 7 * s, Y - 30 * s), (X + (17 + 2 * np.sin(T * 5 + i)) * s, Y - (27 + 1.5 * np.sin(T * 6 + i)) * s), (X + 6.4 * s, Y - 22 * s)], 0), FOLK9[i % 3]))
                joy > .5 and e > .5 and [p.stroke([(X + u * 4 * s, Y - 8 * s), (X + u * 7.4 * s, Y - 20 * s - hop * s)], 1.9 * s, q) for u in (-1, 1)]
                s = s_
        s = k(262); yt = at((0, 62), 262)[1]; p.fill(p.path([(-60, yt), (540, yt), (540, yw + 2), (-60, yw + 2)]), ST9[2]); p.fill(p.path([(-60, yw - 13 * s), (540, yw - 13 * s), (540, yw + 2), (-60, yw + 2)]), ST9[1], .55)   # the wall
        for r in range(4):
            y = at((0, 15 * r + 2), 262)[1]; p.stroke([(-60, y), (540, y)], .55, ST9[1], .9, 0)
            for i in range(int((V.cx - 270 / s) // 34), int((V.cx + 270 / s) // 34) + 2): X = at((i * 34 + 17 * (r % 2), 0), 262)[0]; p.stroke([(X, y), (X, y - 15 * s)], .5, ST9[1], .8, 0)
        p.part(p.path([(-60, yt - 3 * s), (540, yt - 3 * s), (540, yt + 4 * s), (-60, yt + 4 * s)]), ST9, 1.2, .6)
        for i in range(int((V.cx - 300 / s) // 130), int((V.cx + 300 / s) // 130) + 2):   # banners with a bell
            x = i * 130 + 60; w = 2. * np.sin(T * 2.2 + i); col = ('red', 'sky', 'must', 'green')[i % 4]; B = [at((x + a, b), 260) for a, b in ((-13, 60), (13, 60), (13 + w, 20), (w, 12), (-13 + w, 20))]
            if abs(x - GW) > 70: p.part(p.path(B), col, 1.3, .6); X, Y = at((x + w * .5, 38), 260); p.fill(p.path([(X - 6 * s, Y + 4 * s), (X - 3.6 * s, Y - 5 * s), (X, Y - 7.4 * s), (X + 3.6 * s, Y - 5 * s), (X + 6 * s, Y + 4 * s)], 1), M['gold'][3]); p.dot(X, Y + 5 * s, 1.5 * s, M['gold'][3])
        grad(c, (-60, yw, 540, 330), ('d8a878', 'eec48c', 'f8d8a4'), [0, .35, 1.]); p.fill(p.path([(-60, yw), (540, yw), (540, yw + 9 * s), (-60, yw + 6 * s)]), (120, 66, 70), .35)
        for a, b, e in np.random.default_rng(8).uniform(0, 1, (70, 3)):   # raked sand, small stones
            z = 250 - 300 * a; X, Y = at((((b * 1400 - V.cx * 1.) % 1400) - 700 + V.cx, 0), z); l = (9 + 26 * e) * k(z); -40 < X < 520 and Y > yw + 2 and (p.stroke([(X - l, Y), (X, Y - .12 * l), (X + l, Y)], .5 * k(z), (196, 136, 96), .75) if e < .8 else (p.dot(X, Y, 1.5 * k(z), (150, 98, 84), 1, .9 * k(z)), p.dot(X - .4 * k(z), Y - .4 * k(z), .8 * k(z), (250, 224, 184), 1, .4 * k(z))))
        gatehouse(p, V, T, gate); hz = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, yw - 120 * s), (0, yw + 10 * s)], [C4((255, 236, 200), .30), C4((255, 232, 196), .12)])); c.drawRect(skia.Rect.MakeLTRB(-60, at((0, 150), 300)[1] - 30, 540, yw + 10 * s), hz) if 0 else p.fill(p.path([(-60, yt - 70 * s), (540, yt - 70 * s), (540, yw), (-60, yw)]), (255, 234, 200), .17)   # air between the steps and the fighters
        gate > 0 and c.drawColor(C4((34, 52, 128), .085)); n < 3 and (beam(p, [(470, -20), (400, -20), (170, 300), (300, 300)], (255, 232, 170), .13, 16), PL.bokeh(p, T, 0, (255, 236, 190), 22, .45)); li < 1 and c.drawColor(C4((20, 10, 40), 1 - li)); c.restore()
def in_gate(c, V, T, g):   # the gate itself is still drawn: it has to break
    if abs(GW - V.cx) * V.s < 330:
        c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Blend(C4((96, 86, 134)), skia.BlendMode.kModulate)))
        with big(c) as p: gatehouse(p, V, T, g)
        c.restore()
def gatehouse(p, V, T, g):
    at = lambda a, b, z=258: V.at((GW + a, b), z); s = V.s * PL.kz(258); q = p.path([at(-64, 0), at(-64, 128), at(64, 128), at(64, 0)]); p.part(q, ST9, 7 * s, 1.); [p.stroke([at(-64, y), at(64, y)], .6, ST9[1], .9, 0) for y in range(14, 128, 15)]; [p.part(p.path([at(x - 9, 126), at(x - 9, 142), at(x + 9, 142), at(x + 9, 126)]), ST9, 2 * s, .7) for x in (-55, -18, 18, 55)]
    hole = p.path([at(-38, 0), at(-38, 62)] + [at(38 * np.cos(a), 62 + 34 * np.sin(a)) for a in np.linspace(np.pi, 0, 12)] + [at(38, 62), at(38, 0)]); p.stroke(hole, 9 * s, ST9[1]); p.stroke(hole, 1.2, ST9[0]); p.fill(hole, (18, 10, 28))
    if g < 0:
        p.clip(hole); j = 1.6 * np.sin(T * 60) * (g > -.7); [p.part(p.path([at(x + j * (1 if x < 0 else -1), -2), at(x + j, 100), at(x + 12 + j, 100), at(x + 12 + j, -2)]), 'wood', 2 * s, .6) for x in range(-38, 38, 13)]; [p.part(p.path([at(-38, y), at(38, y), at(38, y + 7), at(-38, y + 7)]), 'iron', 1.4 * s, .5) for y in (18, 52, 78)]; p.c.restore()
    else: [p.part(p.path([at(x, h), at(x + 9, h - 5), at(x + 12, 100), at(x, 100)]), 'wood', 1.6 * s, .5) for x, h in ((-38, 50), (-27, 74), (27, 62))]
def cloud9(p, x, y, r, a, n=9, seed=1, dx=0., up=.35, cols=SAND9, flat=.55, size=.26):   # FX.puffs without the holes: it grows, rises, settles and thins out as one thing
    if not 0 < a < 1: return
    b = max(0., (a - .29) / .71); b and p.c.saveLayer(None, skia.Paint(Alphaf=float(1 - ease((b - .05) / .55)), ImageFilter=skia.ImageFilters.Blur(.1 + .13 * r * b, .1 + .13 * r * b))); k = 1 + .22 * ease(b); FX.puffs(p, x, y, r * k, min(a, .29), n, seed, dx, up, cols, flat, size, curl=False); b and p.c.restore()
def blast(c, V, t, back=1, front=1):   # the gate, in pieces, towards us. The dust stays behind the people, the wood flies past them
    if t < 0: return
    with big(c) as p:
        X, Y = V.at((GW, 46), 250); back and t < .5 and FX.star(p, X, Y, 60 * V.s, t / .28, FX.STAR, 3); back and FX.ring(p, *V.at((GW, 2), 240), 260 * V.s, t / .7, .22, SAND9); back and cloud9(p, *V.at((GW, 8), 225), 190 * V.s, t / 1.9, 46, 4, 0, .22, SAND9, .42, .125); front and FX.chunks(p, V, GW, 48, t, 20, 5, 1.5, 7., tuple(M['wood'][i] for i in (0, 1, 2)), dust=0)
        for i, (a, b, e, f) in enumerate(np.random.default_rng(12).uniform(0, 1, (13 * front, 4))):   # planks that fly past the lens
            z = 240 - (420 + 260 * e) * t; h = 30 + 50 * b + (150 + 130 * f) * t - 280 * t * t
            if z > -215 and h > 2: X, Y = V.at((GW + (a - .5) * (70 + 560 * t), h), z); s = V.s * PL.kz(z); g = i * 50 + (500 if i % 2 else -420) * t; u = A(g); n = v2(-u[1], u[0]); o = v2(X, Y); p.part(p.path([o + u * 19 * s + n * 3 * s, o + u * 15 * s - n * 3 * s, o - u * 18 * s - n * 3.4 * s, o - u * 15 * s + n * 2.6 * s]), 'wood', 1.4 * s, .5)
def dark_one(c, V, T, x, z, d=1, a=1., **q):   # he comes out of the dust
    act(c, V, 'corvin', x, d, T, z, (((20, 16, 50), .30 * a), ((16, 12, 44), .42 * a), ((120, 70, 70), .35 * a)), **{**dict(ang=-132, nh=(-6, 51), wind=.3), **q})
def groove(c, V, x0, x1, z=0.):   # what his sword leaves behind
    with big(c) as p: a, b = V.at((x0, 0), z), V.at((x1, 0), z); p.fill(p.path([a, b, (b[0], b[1] + 2.2 * V.s), (a[0], a[1] + 3.2 * V.s)]), (150, 92, 76), .8); p.stroke([(a[0], a[1] + 3.2 * V.s), (b[0], b[1] + 2.2 * V.s)], .6, (255, 232, 186), .9, 0)
def strides(x, k=1.38, who='corvin'): w = P2.walk(x / (50 * k), who); return {n: w[n] for n in ('hip', 'nf', 'ff', 'head')}
def sun_side(c, a=.16):
    with big(c) as p: beam(p, [(480, -20), (330, -20), (60, 300), (300, 300)], (255, 226, 150), a, 20)
# ---- the shots: f(c, u, q, T)
def down(c, u, q, T):   # a black sword, straight at us
    k = ease((q - .25) / .5); f = float(np.clip((q - .64) / .34, 0, 1)) ** 2.2; c.save(); c.scale(4, 4); p = AN.Pen(c, -1, .6); rad(c, 300, 60, 330, ('fffbe0', 'ffe6a0', '8ccbe6', '3c7cb4'), [0, .16, .55, 1.]); PL.shafts(p, 300, 60, T, .14, (255, 244, 200)); [p.dot(x, y, r, (255, 250, 240), .5) for x, y, r in ((60, 210, 40), (20, 230, 50), (440, 220, 46), (400, 240, 40))]; c.restore()
    s = 2.9 + .5 * k + .5 * f; V = aim(-6, 108 - 8 * f, s, 112); act(c, V, 'corvin', -14, 1, T, 0, (((255, 226, 150), .12), ((10, 8, 34), .45), ((6, 4, 24), .60)), 0, hip=(0, 43 - 3 * f), lean=-7 + 22 * f, nh=(lerp(4, 20, k) + 8 * f, lerp(66, 98, k) - 26 * f), fh=(lerp(14, 26, k) + 6 * f, lerp(62, 94, k) - 24 * f), ang=lerp(150, 118, k), hold=lambda p, t=0., w=0.: greatsword(p) if f <= 0 else None, head=10, nf=(-16, 0), ff=(18, 0), wind=.7)
    if f > 0:   # seen from under it: the point is nearest to us
        with big(c) as p:
            o = v2(*V.at((19, 124 - 24 * f))); e = v2(lerp(o[0] + 6, 196, f), lerp(o[1] + 46, 300, f)); d = (e - o) / np.hypot(*(e - o)); n = v2(-d[1], d[0]); L = np.hypot(*(e - o)); w = 7.5 + 50 * f; b = o + d * L * .84; g0 = 15 + 5 * f
            p.part(p.path([o + n * 3.4, b + n * w, e, b - n * w, o - n * 3.4]), 'night', 7, 2.4); p.fill(p.path([o + n * .9, b + n * w * .2, o + d * L * .86, b - n * w * .2, o - n * .9]), M['raven'][0]); p.fill(p.path([b - n * w, e, o + d * L * .96, b - n * w * .84, o - n * 2.4, o - n * 3.4]), (196, 210, 246), .9); p.part(p.path([o + n * g0 + d * 7, o + n * 5 - d * 3, o - n * 5 - d * 3, o - n * g0 + d * 7, o - n * 4 + d * 4, o + n * 4 + d * 4], 1), 'raven', 2, .8); FX.radial(p, 236, 130, T, 46, 90, (255, 255, 255), .75 * f)
    OA.shake(2.4 * f); q > 1.27 and OA.POST.update(white=(q - 1.27) / .08)
def look(c, u, q, T):   # a helmet that is too big, and under it somebody who would rather be somewhere else
    fr = q > 1.05; t = T if not fr else T - (q - 1.05); V = aim(4, 88, 5.0 + .25 * ease(q / 1.05) + .08 * max(0, q - 1.05), 158); arena(c, View(40, 10, 1.1), t, 9); k = ease(q / 1.0); act(c, V, 'tobin', 2, 1, t, 0, AN.DAY, 0, mood='up_' if q > .2 else 'oops_', look=(.3, .9), head=-9 - 3 * k, nh=(8, 20), fh=(4, 20), blink=0)
    with big(c) as p:   # the same point, from his side: it stops a hand above the helmet, because the picture stops
        X, Y = V.at((5, 105)); y = lerp(-90, Y - 6, float(np.clip((q - .55) / .5, 0, 1)) ** 2.4); p.part(p.path([(X - 26, y - 190), (X + 34, y - 190), (X + 20, y - 34), (X, y), (X - 17, y - 34)]), 'night', 6, 2.); p.fill(p.path([(X - 3, y - 190), (X + 8, y - 190), (X + 4, y - 40), (X, y - 20), (X - 3, y - 40)]), M['raven'][0]); p.stroke([(X + 34, y - 190), (X + 20, y - 34), (X, y)], 1.1, (214, 226, 255), .95, 0)
    if fr: c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kSaturation, Alphaf=min(.72, 3 * (q - 1.05)))); c.drawColor(C4((128, 128, 128))); c.restore(); c.drawColor(C4((255, 226, 176), .10)); OA.CAM['float_'] = .0
INK_ = (34, 18, 48)
def brush(p, y, x0, x1, w, seed, a=1.):   # one stroke of a wet brush: full in the middle, dry and split at its tail
    if x1 - x0 < 8: return
    j = np.random.default_rng(seed).uniform(-1, 1, (2, 15)); X = np.linspace(x0, x1, 15); k = np.sin(np.pi * np.linspace(.06, .97, 15)) ** .4; yy = y + 5 * np.sin(np.linspace(0, 2.4, 15) + seed); p.fill(p.path(list(zip(X, yy - w * k * (1 + .12 * j[0]))) + list(zip(X[::-1], (yy + w * k * (1 + .12 * j[1]))[::-1])), 1), INK_, a)
    for i in range(5): h = (j[0][i] * .8) * w; l = (.10 + .16 * abs(j[1][i])) * (x1 - x0); p.fill(p.path([(x1 - l, y + h - 1.4), (x1 + .8 * l, y + h - .3), (x1 + .8 * l, y + h + .3), (x1 - l, y + h + 1.6)], 0), INK_, .8 * a)
def ink_back(c, u):   # the hours are painted over: paper, brush strokes from right to left, and the last one covers everything
    c.drawColor(C4((250, 224, 172), .26)); u < .16 and c.drawColor(C4((255, 246, 222), 1 - u / .16))
    with big(c) as p:
        for i, (y, w, t0) in enumerate(((36, 5, .04), (222, 8, .12), (96, 4, .22), (250, 5, .30), (64, 9, .40), (196, 5, .48))): k = (u - t0) / .34; 0 < k < 1.5 and brush(p, y, lerp(520, -260, min(1, k * .9)), lerp(540, 560, 1) if k < .35 else lerp(560, -200, ease((k - .35) / .9)), w, i, .88)
        ink_wipe(p, (u - .76) / .24)
def ink_wipe(p, k):   # 0..1 covers the picture from the right, 1..2 leaves it to the left
    if not 0 < k < 2: return
    for i in range(9): e = ease(np.clip(k * 1.25 - .03 * ((i * 5) % 9), 0, 1)) if k <= 1 else 1; f = ease(np.clip((k - 1) * 1.25 - .03 * ((i * 4) % 9), 0, 1)) if k > 1 else 0; brush(p, 6 + 32 * i, lerp(530, -90, e), lerp(590, -70, f), 23, 20 + i)
def back(c, u, q, T):   # two seconds earlier: everything runs backwards
    v = 1 - u; V = View(lerp(GW + 120, 0, v), 8, 1.25); arena(c, V, T - 3 * q, 0, .6, .8 * v); [(c.saveLayer(None, skia.Paint(Alphaf=g_)), dark_one(c, V, 3 - 5 * (q - d_9), lerp(GW + 90, -40, v) + 210 * d_9, 40, **strides(240 * v + 210 * d_9)), c.restore()) for d_9, g_ in ((.16, .22), (.08, .40))]; dark_one(c, V, 3 - 5 * q, lerp(GW + 90, -40, v), 40, **strides(240 * v)); act(c, V, 'tobin', 90, -1, T, 0, mood='oops_', ang=70, nh=(18, 50)); ink_back(c, u)
G9 = .75
def gate(c, u, q, T):   # the gate of the arena flies apart
    t = q - G9; V = View(GW + 10 + 6 * u, 20 - 4 * ease((t) / .5), 1.52 + .07 * u + .1 * np.exp(-max(0, t) * 5) * (t > 0)); arena(c, V, T, 0, .7 if t < 0 else .05, t); OA.shake(.7 * (q > .25) * (t < 0) + OA.pulse(q, G9, 4.2, 2.6)); t > .95 and dark_one(c, V, T, GW - 2 + 14 * (t - .95), 215 - 55 * (t - .95), a=1.4, **strides(40 * (t - .95)))
    blast(c, V, t, front=0)
    for i, (w, x, z, d, vx, vy, sp) in enumerate((('k_clerk', -74, 120, 1, -190, 250, 110), ('k_baker', 60, 130, -1, 200, 290, -100), ('k_mason', -30, 84, 1, -130, 340, 450), ('k_miller', 26, 70, -1, 160, 320, -460), ('k_dyer', -118, 52, 1, -230, 210, 100), ('k_lad', 116, 44, -1, 240, 230, -100))):
        if t < .06 + .03 * i: b9 = np.sin(T * (2.1 + .3 * i) + 2 * i); act(c, V, w, GW + x, d, T + i, z, mood='calm', look=(.6, 0), **[dict(ang=58 + 3 * b9, nh=(17, 56 + b9), fh=(4, 43), lean=-4, head=4), dict(nh=(15, 46), fh=(-7, 50), lean=3, head=-6 + 3 * b9), dict(ang=112, nh=(14, 62 + b9), fh=(8, 52), lean=9, hip=(0, 41)), dict(ang=90, nh=(16, 54), fh=(-6, 45), lean=-6, head=7), dict(nh=(20, 62 + 2 * b9), fh=(12, 44), lean=12, hip=(3, 40), nf=(-15, 0), ff=(14, 0)), dict(nh=(10, 68 + 2 * b9), fh=(7, 48), lean=-2, head=-9)][i])
        else: dx, p, _ = toss(t - .06 - .03 * i, vx, vy, -sp * d * (1 if vx * d < 0 else -1)); act(c, V, w, GW + x + dx, d, T + i, z, **p)
    blast(c, V, t, back=0); 0 <= t < .5 and OA.big_hit('press', t, *V.at((GW, 46), 250))
    if q < .2:
        with big(c) as p: ink_wipe(p, 1 + q / .2)
W0 = -200.; VC = 78.
HIT9 = ((.62, 'k_mason', 4), (1.45, 'k_lad', -4), (2.30, 'k_miller', 6)); GAR = 3.45
def walks(c, u, q, T):   # he walks through all of them, and he is not in a hurry
    X = W0 + VC * q; V = View(X + 42 + 8 * u, 8, 1.42); arena(c, V, T, 0, .12, 9.); groove(c, V, X - 330, X - 58); p = dict(strides(VC * q), nh=(-7, 51), fh=(16, 52), ang=-132, lean=3, wind=.35)
    for t0, *_ in HIT9:   # one short back of the hand for each
        a = q - t0
        if -.28 < a < .5: w = ease((a + .28) / .2); r = float(np.clip(a / .05, 0, 1)) * (1 - ease((a - .2) / .3)); b = w * (1 - ease((a - .2) / .3)); p.update(fh=(lerp(lerp(16, 2, b), 42, r), lerp(lerp(52, 70, b), 66, r)), lean=3 - 5 * b + 9 * r, twist=-.5 * r)
    for i, (w, x, z) in enumerate((('k_baker', -150, 90), ('k_clerk', -96, 120), ('k_dyer', 40, 104), ('k_baker', 150, 128), ('k_clerk', 236, 96))): far = X - x; sd = 1 if x > X else -1; run = max(0, far) * .0; act(c, V, w, x + run, -1 if x > X else 1, T + i, z, lean=-9 if abs(far) < 90 else 3, nh=(18, 58), fh=(12, 54), hip=(-3, 43), nf=(-9, 0), ff=(9, 0))   # those who were wise
    def foe(i):
        t0, w, z = HIT9[i]; a = q - t0; xh = W0 + VC * t0 + 76
        if a < 0: s = -a * 190; g = P2.walk(s / 46 + .2, w); act(c, V, w, xh + s, -1, T, z, **dict({n: g[n] for n in ('hip', 'nf', 'ff')}, lean=17, nh=(22, 72), fh=(14, 62), head=-8))
        else: dx, p_, s = toss(a, 430 + 30 * i, 210 + 60 * (i % 2), -102 - (360 if i == 1 else 0)); act(c, V, w, xh + dx, -1, T, z, **{**p_, 'roll': -p_['roll']})
    [foe(i) for i in (0, 1, 2) if HIT9[i][2] > 0]; gx = W0 + VC * GAR + 92; a = q - GAR; act(c, V, 'garrick', gx + 46 * ease((a - .1) / .45), -1, T, 30, **(dict(ang=70, nh=(20, 80), mood='proud_', head=-7, lean=-3) if a < -.25 else dict(nh=(6, 82), fh=(14, 84), hip=(-7, 41), lean=-16, head=8, mood='oops_', look=(.8, .4), wind=.5)))
    act(c, V, 'corvin', X, 1, T, 0, **p); [foe(i) for i in (0, 1, 2) if HIT9[i][2] <= 0]
    with big(c) as pn:
        for i, (t0, w, z) in enumerate(HIT9):
            a = q - t0; x, y = V.at((W0 + VC * t0 + 72, 88), z)
            if 0 <= a < .5: FX.star(pn, x, y, 24 * V.s, a / .2, FX.STAR, i + 2); FX.sparks(pn, x, y, 60 * V.s, a / .4, 12, i)
            tl = a - 1.0; 0 < tl < .7 and cloud9(pn, *V.at((W0 + VC * t0 + 76 + 400, 3), z), 46 * V.s, tl / .7, 9, i, 0, .2, SAND9)
        for i in range(8): tf = q - i * .44 - .1; 0 < tf < .5 and cloud9(pn, *V.at((W0 + VC * (i * .44 + .1) + 18, 2)), 17 * V.s, tf / .5, 6, i, 0, .2, SAND9)
    OA.shake(sum(OA.pulse(q, t0, 1.7, 7) for t0, *_ in HIT9) + .35 * abs(np.sin(q * 7.1)) ** 8); sun_side(c)
def small(c, u, q, T):   # past every famous name, to the smallest one
    V = View(20 + 4 * u, 20, 1.6 + .07 * ease(u)); arena(c, V, T, 3, .04, 9.); x = lerp(-120, -44, ease(q / 1.9) * .96 + .04 * u); z = lerp(190, 40, ease(q / 1.9)); dark_one(c, V, T, x, z, a=.8, head=8 * ease((q - 1.7) / .4), **({k: v for k, v in strides(150 * ease(q / 1.9) if q < 1.9 else 0).items() if k != 'head'} if q < 1.9 else {})); [act(c, V, w, x_, d, T + x_, z_, lean=-8, nh=(18, 58), fh=(12, 54), hip=(-3, 43)) for w, x_, d, z_ in (('k_clerk', -150, 1, 120), ('k_baker', 128, -1, 150), ('k_dyer', 168, -1, 96))]
    V2 = aim(0, 76, 4.7 + .2 * u, 150); c.save(); c.translate(4 * 112, 0); w = .7 * np.sin(q * 34) * (q > 1.2); act(c, V2, 'tobin_back', w, 1, T, 0, (((255, 226, 160), .10), ((60, 30, 70), .10), ((40, 20, 60), .3)), 0, yaw=180, nh=(-9, 36.5), fh=(9, 36.5), head=-6 * ease((q - 1.5) / .5)); c.restore()
TX9 = 62.; CX9 = -62.; SL = 1.55
RAISE = [(0., dict(hip=(0, 45), lean=2, nh=(8, 60), fh=(15, 58), ang=-110, nf=(-10, 0), ff=(10, 0), head=6)), (.55, dict(hip=(-5, 44), lean=-10, nh=(-8, 98), fh=(4, 98), ang=142, nf=(-13, 0), ff=(11, 0), head=14)), (SL - .16, dict(hip=(-6, 43), lean=-12, nh=(-10, 99), fh=(2, 99), ang=150, nf=(-13, 0), ff=(11, 0), head=15)), (SL, dict(hip=(9, 39), lean=20, nh=(33, 68), fh=(38, 62), ang=12, nf=(-17, 0), ff=(23, 0), head=-4), 1), (SL + .3, dict(hip=(10, 38), lean=22, nh=(32, 60), fh=(37, 55), ang=-12, nf=(-17, 0), ff=(23, 0), head=-6)), (9., dict(hip=(10, 38), lean=22, nh=(32, 60), fh=(37, 55), ang=-12, nf=(-17, 0), ff=(23, 0), head=-6))]
def lifts(c, u, q, T):   # he lifts his sword. The Knight moves once
    a = q - SL; V = View(4 + 6 * u + 26 * ease(a / .3), 14, 1.52 + .18 * ease(q / SL) * (a < 0) + (.18 if a >= 0 else 0)); arena(c, V, T, 2.4, .03, 9.); p = seq(RAISE, q); tr = .8 * np.sin(q * 47) * (a < 0); act(c, V, 'corvin', CX9, 1, T, 0, **p, wind=.35 + .8 * (0 <= a < .3))
    if a < .02: k = ease(q / .7); act(c, V, 'tobin', TX9, -1, T, 0, nh=(lerp(15, 21, k), lerp(44, 78, k) + tr), fh=(lerp(4, 17, k), lerp(40, 75, k) + tr), ang=lerp(40, 88, k) + tr, hip=(-2, 43 - 2 * k), lean=-3 - 7 * k, nf=(-12, 0), ff=(10, 0), mood='oops_' if q < .9 else 'dread9', look=(.4, .9))
    else: dx, r, s = toss(a - .02, 250, 150, -92); act(c, V, 'tobin', TX9 + dx, -1, T, 0, **{**r, 'roll': -r['roll']}, mood='pain')
    with big(c) as pn:
        P_ = [(lambda z: (sword9((CX9,), z['nh'], z['ang'], 66), sword9((CX9,), z['nh'], z['ang'], 34)))(seq(RAISE, q - .011 * i)) for i in range(8)]; -.12 < a < .09 and FX.smear(pn, [V.at(o) for o, _ in P_], [V.at(i) for _, i in P_], ((20, 16, 50), (60, 70, 130), (150, 170, 230), (240, 246, 255)), .9)
        x, y = V.at((TX9 - 20, 90)); a >= 0 and (FX.star(pn, x, y, 40 * V.s, a / .24, FX.STAR, 5), FX.sparks(pn, x, y, 110 * V.s, a / .5, 22, 3), FX.ring(pn, *V.at((TX9 - 20, 1)), 190 * V.s, a / .6, .2, SAND9), cloud9(pn, *V.at((TX9 - 10, 3)), 74 * V.s, a / .7, 16, 3, .2, .2, SAND9, .3, .11)); 0 < a < .07 and FX.radial(pn, x, y, T, 60, 80)
        if a > 0: o = v2(TX9 - 14 + 90 * a, 92 + 250 * a - 280 * a * a); X, Y = V.at(o); pn.c.save(); pn.c.translate(X, Y); pn.c.scale(.97 * V.s, -.97 * V.s); pn.c.rotate(90 + 800 * a); crooked(AN.Pen(pn.c, -1, .5)); pn.c.restore()   # the crooked sword goes its own way
    OA.shake(.4 * (q > .5) * (a < 0) + OA.pulse(q, SL, 5.5, 4)); 0 <= a < .42 and OA.big_hit('focus', a, x, y)
LIE = dict(up9(dict(hip=(0, 45), nf=(-7, 3), ff=(9, 1), nh=(-3, 36), fh=(13, 54), lean=2, head=-4), -36.5), roll=-90)
def bowl(c, V, x, r, T, z=0.):   # his helmet, by itself
    with world(c, V, x, z) as p: p.c.translate(0, 9); p.c.rotate(r); p.c.scale(.8, .8); p.c.translate(0, -8); pot(p, 0., 0.)
def flat(c, u, q, T):   # on his back. The Knight says one quiet word
    V = aim(-22 + 4 * u, 66, 1.72 + .10 * ease(u), 134); arena(c, V, T, 5, .02, 9.); hs = ease(q / .9); act(c, V, 'tobin', 20, 1, T, 0, over=plate1('tin'), **{**LIE, 'roll': -90}, mood='pain' if q < .5 else 'up_', look=(.1, .9), wind=0); bowl(c, V, 74 - 20 * hs, 400 * (1 - hs) + 150, T, -8)
    b = ease((q - .55) / .8); act(c, V, 'corvin', -98, 1, T, 30, (((255, 226, 160), .06), ((14, 10, 40), .30), ((10, 8, 34), .45)), nh=(20, 66.6), fh=(-8, 44), ang=-90, lean=4 + 7 * b, head=8 + 12 * b, wind=.22)
    with big(c) as p: cloud9(p, *V.at((26, 2)), 80 * V.s, .30 + q / 1.3, 16, 6, .2, .2, SAND9, .3, .12); m = float(np.clip(1 - abs(q - 1.55) / .4, 0, 1)); X, Y = V.at((-66, 106), 30); [p.stroke([(X + 6 + 5 * i, Y - 5 - i), (X + 9 + 6 * i, Y), (X + 6 + 5 * i, Y + 6 + i)], 1.1, (236, 226, 246), .75 * m) for i in range(2)]   # a word, and we don't hear it
    sun_side(c, .2)
def last(c, u, q, T):   # the last thing he sees: everything lies on its side, and the sword is over her
    k = ease((q - .2) / .8); r = -17 + 3 * u; c.save(); c.translate(960, 540); c.rotate(r); c.scale(1.28, 1.28); c.translate(-960, -540); V = View(36, 10, 1.42 + .08 * u); arena(c, V, T, 2.5, .0, 9.); p = seq([(0., dict(RAISE[0][1], ang=-95)), (.25, dict(RAISE[0][1], ang=-95)), (1.0, RAISE[1][1]), (9., RAISE[2][1])], q); pole(c, V, 156, 44, T, 2 + 5 * u * u); act(c, V, 'elin', 124, -1, T, 10, mood='shock' if q < 1.1 else 'dread9', hip=(-4, 42), lean=-10 * k, nh=(12, 60), fh=(7, 62), look=(.4, .9), head=-8 * k); act(c, V, 'corvin', -6, 1, T, 10, **p, wind=.3); c.restore()
    with big(c) as p: v = ease((q - 1.0) / 1.2); rad_ = skia.Paint(Shader=skia.GradientShader.MakeRadial((250., 120.), 250., [C4((10, 4, 24), 0), C4((10, 4, 24), .35 + .45 * v)], [.45, 1.])); c.drawRect(skia.Rect.MakeLTRB(-40, -40, 520, 310), rad_)
def pole(c, V, x, z, T, a=0.):   # the great banner behind her. It leans a little more each time we look, and nobody says so
    with world(c, V, x, z) as p:
        p.c.rotate(a); p.part(p.path([(-3, 0), (3, 0), (2.4, 176), (-2.4, 176)]), 'wood', 1.6, .6); w = lambda y: 3 * np.sin(T * 2.3 + y * .05); p.part(p.path([(-30, 168), (30, 168), (30 + w(90), 92), (w(70), 76), (-30 + w(90), 92)]), 'red', 4, .8); p.part(p.path([(-33, 166), (33, 166), (33, 171), (-33, 171)]), 'gold', 1.2, .5); p.fill(p.path([(-13, 112), (-8, 134), (0, 141), (8, 134), (13, 112)], 1), M['gold'][3]); p.dot(0, 109, 3.4, M['gold'][3])
# ---- the bell
CRACK = [(8, 62), (3, 50), (11, 40), (5, 27), (13, 17), (9, 5), (16, -6)]
def bell(p, x, y, k, a, cr, T, glow=0.):   # y = where it hangs. cr 0..1 = how far the crack has come
    c = p.c; c.save(); c.translate(x, y); p.part(p.path([(-300, -26), (500, -26), (500, -6), (-300, -6)]), 'wood', 4, 1.2); c.scale(k, k); c.rotate(a); BR = ((46, 20, 18), (142, 84, 34), (214, 148, 60), (255, 224, 138)); q = p.path([(-9, 0), (9, 0), (17, 8), (25, 24), (29, 48), (38, 66), (44, 74), (-44, 74), (-38, 66), (-29, 48), (-25, 24), (-17, 8)], 1)
    c.save(); c.rotate(-1.9 * a); p.part(p.tube([(0, 40), (0, 76)], (2, 2.4)), 'steel', 1, .4); p.dot(0, 81, 7.4, (30, 14, 20)); p.dot(0, 81, 6.3, (96, 62, 58)); p.dot(-2, 79, 2.4, (196, 150, 120)); c.restore()
    p.stroke([(-7, -6), (0, -14), (7, -6)], 4.4, BR[0]); p.stroke([(-7, -6), (0, -14), (7, -6)], 2.6, BR[2]); p.part(q, BR, 6, 1.6); p.clip(q); [p.stroke([(-50, b), (0, b + 3), (50, b)], w, BR[i]) for b, w, i in ((58, 2.4, 1), (54, .9, 3), (22, 1.2, 1), (26, .7, 3))]; p.fill(p.path([(-19, 12), (-13, 12), (-21, 52), (-28, 56)], 1), (255, 244, 196), .75)
    for i in range(7): g = -24 + 8 * i; p.stroke([(g, 46), (g + 2, 38), (g + 5, 44), (g + 3, 49)], .8, BR[1])
    if cr > 0: n = len(CRACK) - 1; u = cr * n; i = int(min(n - 1, u)); L = CRACK[:i + 1] + [tuple(v2(*CRACK[i]) + (v2(*CRACK[i + 1]) - v2(*CRACK[i])) * (u - i))]; L = [(9, 76)] + L; glow > 0 and p.stroke(L, 5, (255, 200, 90), .7 * glow, 0); p.stroke(L, 1.9, (24, 8, 14), 1, 0); p.stroke([(a_ + .9, b_) for a_, b_ in L], .5, (255, 232, 160), .9, 0)
    c.restore(); c.restore()
swing = lambda q, a=15.: a * np.cos(q * 4.6) * np.exp(-.5 * q)
def toll(num, cr0, cr1, long_=1.6):
    def f(c, u, q, T):
        c.clear(C4((9, 5, 16))); c.save(); c.scale(4, 4); rad(c, 240, 150, 300, ('6a3430', '2c1428', '0a0612'), [0, .5, 1.]); c.restore(); look9.backdrop(c, 'tower'); s_ = f'#{num}'; NM.KIND[s_], NM.PLACE[s_] = 'sun', {}; NM.NOW[0] = NM.art(s_, q + .03, long_, rows=[str(num)], cx=1330 + 30 * (len(str(num)) > 1), cy=500, size=(820, 820, 560, 400)[len(str(num))], ang=-6) if q < long_ else None
        with big(c) as p: p.glow(160, 130, 200, (255, 180, 90), .55 * np.exp(-q * 2.2)); [p.c.drawCircle(160., 150., float(60 + 420 * (q - .12 * i)), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=float(5 * np.exp(-3 * q)), Color=C4((255, 214, 130), .7 * np.exp(-2.6 * q)))) for i in range(4) if q > .12 * i]; bell(p, 160, 44, 2.05, swing(q), lerp(cr0, cr1, ease(q / .35)), T, np.exp(-2.4 * q)); PL.bokeh(p, T, 0, (255, 200, 120), 24, .6)
        NM.put(c); OA.shake(4.5 * np.exp(-3.4 * q)); q < .1 and OA.POST.update(white=.9 - 9 * q)
    f.__name__ = f'toll{num}'; return f
bell1, bell2 = toll(1, 0., .0), toll(2, 0., .08)
# ---- the loft over the smithy: straw, a round window, one hatch
@look9.painted('loft')
def loft(c, V, T, n=0.):
    import contextlib
    with (soft(c, n) if n else contextlib.nullcontext()):
        c.save(); c.scale(4, 4); p = AN.Pen(c, -1, .5); WD = tuple(hx(z) for z in '2a1420 6a3c34 a0664a dca070'.split()); z = 120; yf = V.at((0, 0), z)[1]; s = V.s * PL.kz(z); c.clear(C4(WD[1])); x0 = V.cx - 280 / s
        for i in range(int(x0 // 22), int((V.cx + 280 / s) // 22) + 2): a, b = np.random.default_rng(i + 500).uniform(0, 1, 2); X, X2 = V.at((i * 22, 0), z)[0], V.at((i * 22 + 21.4, 0), z)[0]; p.fill(p.path([(X, -40), (X2, -40), (X2, yf), (X, yf)]), tuple(int(u + (v - u) * (.25 + .5 * a)) for u, v in zip(WD[1], WD[2]))); p.stroke([(X, -40), (X, yf)], .7, WD[0], .8, 0); Y = V.at((0, 20 + 120 * b), z)[1]; p.stroke([(X + 4 * s, Y), (X + 7 * s, Y - 14 * s), (X + 5 * s, Y - 30 * s)], .5, WD[0], .6); p.dot(X + 11 * s, V.at((0, 50 + 90 * b), z)[1], 1.5 * s, WD[0], .7, 2.6 * s)
        wx, wy = V.at((-30, 104), z); r = 27 * s; p.glow(wx, wy, 4.2 * r, (255, 214, 130), .8); q = p.path([(wx + r * np.cos(a), wy + r * np.sin(a)) for a in np.linspace(0, 6.283, 25)[:-1]], 1); p.stroke(q, 7 * s, WD[0]); p.stroke(q, 5 * s, WD[3]); p.fill(q, (255, 246, 210)); p.clip(q); grad(c, (wx - r, wy - r, wx + r, wy + r), ('9cd8f0', 'fff0c0', 'ffcf80')); p.dot(wx + 8 * s, wy + 9 * s, 9 * s, (255, 255, 240)); [p.fill(p.path([(wx - r, wy + r), (wx - r, wy + .55 * r), (wx - .5 * r, wy + .3 * r), (wx - .1 * r, wy + .62 * r), (wx + .5 * r, wy + .44 * r), (wx + r, wy + .7 * r), (wx + r, wy + r)], 1), (120, 150, 130)) for _ in (0,)]; c.restore(); p.stroke([(wx, wy - r), (wx, wy + r)], 2.4 * s, WD[0], 1, 0); p.stroke([(wx - r, wy), (wx + r, wy)], 2.4 * s, WD[0], 1, 0)
        for x in (-150, 78, 190): X, X2 = V.at((x, 0), 90)[0], V.at((x + 15, 0), 90)[0]; p.part(p.path([(X, -40), (X2, -40), (X2, V.at((0, 0), 90)[1]), (X, V.at((0, 0), 90)[1])]), WD, 4 * s, 1.)
        Y = V.at((0, 150), 90)[1]; p.part(p.path([(-40, Y - 9 * s), (520, Y - 9 * s), (520, Y + 9 * s), (-40, Y + 9 * s)]), WD, 4 * s, 1.); ROPE = V.at((120, 150), 88); [p.stroke([(ROPE[0] + 26 * i * s, Y), (ROPE[0] + 26 * i * s + 2 * np.sin(T + i), Y + (30 + 9 * i) * s)], .9 * s, M['straw'][1]) or p.part(p.path([(ROPE[0] + 26 * i * s + b * s, Y + (30 + 9 * i) * s + e * s) for b, e in HOOK[i]], 0), ('iron', 'steel')[i % 2], 1.3 * s, .6) for i in (0, 1)]
        grad(c, (-60, yf, 540, 330), ('7a4636', 'a86c4a', 'c48658')); [p.stroke([V.at((a, 0), z), V.at((a * 1.02, 0), -140)], .7, WD[0], .7, 0) for a in range(-400, 420, 34)]
        for i, (a, b, e) in enumerate(np.random.default_rng(3).uniform(0, 1, (60, 3))): X, Y = V.at((-190 + 330 * a, 0), 100 - 150 * b); g = A(20 * e - 10 + 60 * (i % 3 - 1)) * (6 + 6 * e) * V.s * PL.kz(100 - 150 * b); p.stroke([(X, Y), (X + g[0], Y - .3 * g[1])], .8 * V.s, M['straw'][1 + i % 3])
        beam(p, [(wx - r * .7, wy - r * .4), (wx + r * .7, wy - r * .7), (wx + 5.2 * r, 300), (wx + 1.4 * r, 300)], (255, 226, 150), .24, 5); c.restore()
HOOK = ([(-5, 0), (5, 0), (5, 5), (1.6, 5), (1.6, 22), (-1.6, 22), (-1.6, 5), (-5, 5)], [(-3, 0), (3, 0), (4, 20), (0, 26), (-4, 20)])
def straw(c, V, x, w, h, z=0., seed=1, part_=1):   # the heap he sleeps on
    with world(c, V, x, z) as p:
        j = np.random.default_rng(seed); top = [(-w + 2 * w * i / 14, h * (1 - abs(2 * i / 14 - 1) ** 2.4) * (.86 + .2 * j.uniform())) for i in range(15)]; q = p.path([(-w - 6, 0)] + top + [(w + 6, 0)], 1); p.part(q, 'hay', 4, 1.2)
        for a, b, e in j.uniform(0, 1, (int(w * 1.4), 3)): X = -w + 2 * w * a; Y = b * h * (1 - abs(2 * a - 1) ** 2.4); g = A(180 * e) * (4 + 6 * b); p.stroke([(X, Y), (X + g[0], Y + .5 * g[1])], .7, M['straw'][1 + int(3 * e) % 3])
BP = [(-5, 12), (5.6, 13.6), (-6, 13.6), (4.6, -2), (11, -4.4), (12.6, -9), (-5, -9)]
def rest9(r, k=.9): a = np.radians(r); return -min(x * np.sin(a) + y * np.cos(a) for x, y in BP) * k + .6   # how high its middle is when it lies on the floor, turned by r
def lace(p, a, b, sag=7.):   # she ties them together, so they cannot be lost one by one
    a, b = v2(*a), v2(*b); m = (a + b) / 2 - (0, sag); L = [a * (1 - t) ** 2 + 2 * m * t * (1 - t) + b * t * t for t in np.linspace(0, 1, 9)]; p.stroke(L, 1.9, M['leather'][0]); p.stroke(L, .9, M['cream'][2]); [p.dot(*z, 1.5, M['cream'][1]) for z in (a, b)]
def top9(x, y, r, k=.9): a = np.radians(r); return x + k * (-9 * np.sin(a)), y + k * 9 * np.cos(a)
def pair9(p, A_, B_, k=.9, sag=7.): boot9(p, *B_, k); lace(p, top9(*A_, k), top9(*B_, k), sag); boot9(p, *A_, k)
def boot9(p, x, y, r, k=1.):
    c = p.c; c.save(); c.translate(float(x), float(y)); c.rotate(float(r)); c.scale(k, k); p.part(p.path([(-5, 12), (4.4, 12), (4.6, -2), (11, -4.4), (12.6, -9), (-5, -9)], 1), 'leather', 1.7, .7); p.part(p.path([(-6, 13.6), (5.6, 13.6), (5.6, 8.6), (-6, 8.6)], 0), 'leather', .9, .5); p.stroke([(-5, -8.4), (12.4, -8.4)], 1.5, M['leather'][0], 1, 0); c.restore()
SIT = dict(hip=(0, 20), nf=(33, 12), ff=(38, 11), nh=(-14, 20), fh=(12, 24), lean=-10, wind=0)
BED = -74.
def wake(c, u, q, T):   # straw, morning sun, a bell
    V = aim(BED + 40, 27, 6.3 - .9 * ease(q / 1.8), 140); loft(c, V, T, 8); straw(c, V, BED + 6, 92, 15, 6, 2); o = q > .55
    act(c, V, 'tobinb', BED, -1, T, 0, AN.DAY, 0, **dict(up9(dict(hip=(0, 45), nf=(-7, 0), ff=(6, 0), nh=(6, 50), fh=(10, 47)), -27), roll=-88 if 1 else 0, head=-4, mood='sleep' if not o else 'shock' if q < 1.5 else 'hm', look=(.0, .5) if q < 1.1 else (.6, -.2) if q < 1.45 else (-.5, .6), wind=0)); straw(c, V, BED + 30, 66, 7, -14, 5)
    with big(c) as p: beam(p, [(90, -20), (210, -20), (420, 300), (190, 300)], (255, 226, 150), .2, 14); PL.bokeh(p, T, 0, (255, 232, 170), 40, .9)
TH = .55; BN = .88
THR = [(0., dict(nh=(6, 52), fh=(14, 62), lean=2)), (.18, dict(nh=(6, 52), fh=(14, 62), lean=2)), (TH - .1, dict(nh=(-12, 82), fh=(18, 64), lean=-9)), (TH, dict(nh=(30, 78), fh=(-6, 50), lean=12), 1), (TH + .35, dict(nh=(16, 58), fh=(7, 56), lean=4)), (1.6, dict(nh=(17, 64), fh=(-7, 50), lean=2)), (99., dict(nh=(17, 64), fh=(-7, 50), lean=2))]   # how she throws
HX9 = 62.; EH = 1.
def boots(c, u, q, T, first=True):   # ELIN: Up, sixty-four! Big day. Try not to die.
    L = 4; t0 = P2.AT.get(L, 0) if first else AT2; say = mouth(L, T - (t0 - P2.AT.get(L, 0))) if VOX_ else (q * 8 % 2 < 1); V = aim(-8 + 8 * ease((q - .6) / 1.2), 46, 2.25 + .14 * u, 142); loft(c, V, T, 1.5); straw(c, V, BED + 14, 76, 15, 10, 2)
    with world(c, V, HX9 - 4, 14) as p: p.fill(p.path([(-40, 3), (40, 3), (48, -7), (-48, -7)]), (40, 20, 26)); p.part(p.path([(-44, 3), (44, 3), (44, 5), (-44, 5)]), 'wood', .8, .4); p.part(p.path([(34, 5), (40, 46), (43, 46), (40, 5)]), 'wood', 1.2, .5)
    thr = seq(THR, q)
    c.save(); X0, Y0 = V.at((0, -3), 8); c.clipRect(skia.Rect.MakeLTRB(-200, -200, 2200, Y0 * 4)); act(c, V, 'elin', HX9, -1, T, 10, AN.DAY, 0, hip=(0, 12 + 1.2 * np.sin(q * 5) * (q > 1)), nf=(-4, -33), ff=(4, -33), **{k: ((v[0], v[1] - 33) if isinstance(v, tuple) else v) for k, v in thr.items() if k != 'lean'}, lean=thr['lean'], head=-4 + 3 * np.sin(q * 3.1), mood='talk_e' if say else 'warm' if q > 1 else 'joy', look=(.7, -.3)); c.restore()
    with world(c, V, HX9 - 4, 6) as p: p.part(p.path([(-50, -3.4), (50, -3.4), (52, -9), (-52, -9)]), 'wood', 1.4, .6)
    a = q - BN; r = ease((q - .1) / .4); hit_ = np.exp(-max(0, a) * 7) * (a > 0); w = dict(SIT, lean=-10 - 13 * hit_ + 9 * ease((a - .3) / .5), head=-16 * hit_ + 4, mood='hm' if a < 0 else 'laugh9' if False else 'pain' if a < .4 else 'hm' if q < 2.2 else 'unsure', look=(.7, .2), nh=(-14, 21) if a < .5 else (lerp(-14, 12, ease((a - .5) / .4)), lerp(21, 58, ease((a - .5) / .4)))); 
    if not first:   # he has heard this bell before: his eyes are on the hatch too early, he pulls his head in, and it does not help
        e9 = ease((q - .12) / .1); w.update(mood='dread9' if a < 0 or a > .4 else 'pain', look=(1., .15 if q < .3 else .3 * np.sin(q * 30)), **(dict(nh=(lerp(-14, 21, e9), lerp(21, 60, e9)), fh=(lerp(12, 15, e9), lerp(24, 62, e9)), lean=-10 - 9 * e9, head=-9 * e9) if a < 0 else dict(head=-16 * hit_ + 7)))
    act(c, V, 'tobinb', BED, 1, T, 0, AN.DAY, .34, **w); straw(c, V, BED + 34, 46, 9, -12, 5)
    hd = lambda t: (lambda z: (HX9 - z[0] * EH, (z[1] - 33) * EH))(seq(THR, t)['nh'])
    with world(c, V, 0, -4) as p:
        PR = []
        for i, (dt, dx, hh) in enumerate(((0., 0, 66), (.07, 8, 40))):
            t = q - TH - dt; f = BN - TH
            if t < 0: h = hd(min(q, TH)); PR.append((h[0] - 2 + 7 * i, h[1] - 13 + 2 * i, -14 + 30 * i + (40 * ease((q - .2) / .25))))
            elif t < f: k = t / f; h = hd(TH); PR.append((lerp(h[0], BED + 14 + dx, k), lerp(h[1], hh, k) + 26 * k * (1 - k), 360 * t / f + 90 * i * k))
            else: s = t - f; k = min(1, s / .42); R_ = (0, 88)[i]; rr = R_ + (-270, -250)[i] * (1 - k); g_ = rest9(rr) + 3.; yy = hh + 60 * s - 300 * s * s; tl = (60 + np.sqrt(3600 + 1200 * (hh - g_))) / 600; PR.append((BED + 12 + dx + (34 + 22 * i) * k, max(g_, yy) + (5 * np.sin(np.pi * np.clip((s - tl) / .16, 0, 1)) if s > tl else 0), rr))
        pair9(p, *PR, sag=7 if q > TH else 3)
    straw(c, V, BED + 62, 30, 5, -14, 8)   # the straw closes over their soles
    if 0 <= a < .3:
        with big(c) as p: FX.star(p, *V.at((BED + 11, 61)), 13 * V.s, a / .25, FX.STAR, 4)
    OA.shake(OA.pulse(q, BN, 1.4 if first else 2.2, 8))
    with big(c) as p: PL.bokeh(p, T, 0, (255, 232, 170), 34, .9)
def boots2(c, u, q, T): boots(c, u, q, T, False)
def dream(c, u, q, T):   # he feels his chest: nothing. A dream!
    V = aim(BED + 8, 53, 4.6 + .25 * ease(u), 140); loft(c, V, T, 7); straw(c, V, BED + 14, 76, 15, 10, 2); g = q > 1.05; pat = 3 * abs(np.sin(q * 11)) * (q < 1.)
    act(c, V, 'tobinb', BED, 1, T, 0, AN.DAY, .2, **dict(SIT, nf=(33, 12 + 5 * abs(np.sin((q - 1.05) * 9)) * g), ff=(38, 11 + 5 * abs(np.cos((q - 1.05) * 9)) * g), lean=-2 - 7 * ease((q - 1.05) / .3) + 1.6 * np.sin(q * 15 - .6) * g, nh=(11 + pat, 46 - (4 if int(q * 3.5) % 2 else 0)) if not g else (lerp(11, 24, ease((q - 1.05) / .3)), lerp(44, 78, ease((q - 1.05) / .3))), fh=(13, 40 + (5 if int(q * 3.5) % 2 else 0)) if not g else (lerp(13, 2, ease((q - 1.05) / .3)), lerp(42, 24, ease((q - 1.05) / .3))), head=14 if q < .9 else -9 + 2.5 * np.sin(q * 15), mood='hm' if q < .55 else 'shock' if q < 1.05 else 'laugh9' if q * 2 % 1 < .6 else 'goof', look=(.5, -1) if q < .95 else (.4, .3)))
    with big(c) as p: beam(p, [(60, -20), (200, -20), (420, 300), (150, 300)], (255, 226, 150), .2, 14); PL.bokeh(p, T, 0, (255, 232, 170), 40, .9)
def again(c, u, q, T):   # the same place, the same hour. And there it goes
    g = q - 1.25; k = ease((g - .25) / .9); V = aim(lerp(-14, -6, k), lerp(54, 77, k), lerp(1.75, 4.1, k), 142); VB = View(GW + lerp(70, 28, k), 16, lerp(1.25, 1.7, k)); arena(c, VB, T, 1.2 + 4 * k, .8 if g < 0 else .05, g); g > .7 and dark_one(c, VB, T, GW - 2 + 12 * (g - .7), 205 - 40 * (g - .7), a=1.5, **strides(30 * (g - .7))); c.saveLayer(None, None); blast(c, VB, g); c.restore()
    sw = np.sin(q * 5.2); act(c, V, 'broom9', 158, -1, T, 150, ang=-62 + 9 * sw, nh=(20 + 5 * sw, 54), fh=(9 + 4 * sw, 64), lean=12, mood='calm', nf=(-9, 0), ff=(9, 0)); g2 = max(0, g - .42); run = lambda dx, w: {**{k: v for k, v in P2.walk(dx / 44, w).items() if k in ('hip', 'nf', 'ff')}, 'lean': 21, 'nh': (20, 70), 'fh': (-8, 50), 'wind': .8}   # everybody else knows what to do
    for w, x, z, d, k_ in (('k_mason', -84, 40, -1, .0), ('k_miller', 62, 34, 1, .05), ('garrick', -50, 24, -1, .10)):
        dx = 230 * max(0, g2 - k_); act(c, V, w, x + dx * d, d if dx > 0 or w != 'k_miller' else -1, T, z, **(run(dx, w) if dx > 0 else dict(ang=70, nh=(20, 80), mood='proud_', head=-6) if w == 'garrick' and g < .1 else dict(nh=(6, 82), fh=(14, 84), hip=(-7, 41), lean=-12, mood='oops_', wind=.5) if w == 'garrick' else dict(nh=(14, 46), fh=(-3, 41)) if g < .1 else dict(nh=(18, 62), fh=(12, 60), lean=-10, hip=(-3, 43))), **({} if w != 'garrick' or dx <= 0 else dict(mood='oops_')))
    t = mouth(5, T) if VOX_ else 0 < q - 2.2 < .8; j = 5 * np.exp(-max(0, g) * 6) * (g > 0); act(c, V, 'tobin', 10, -1, T, 0, nh=(17, lerp(56, 46, ease(g / .4))) if g > 0 else (18 + 4 * np.sin(q * 9), 88), fh=(-2, 41), lean=-2 - j, mood=('goof' if g < .12 else 'hm' if g < .45 else 'small9' if t else 'dread9'), look=(.5, .1), head=-4 - j)
    OA.shake(OA.pulse(q, 1.25, 3.2, 3)); 0 <= g < .4 and OA.big_hit('press', g, *VB.at((GW, 46), 250))
AN.MOOD['small9'] = (1.34, -1.1, 1.5, 'small', 'gloom')
def title(c, u, q, T):   # struck by the bell: I DIED 999 TIMES. A thin crack runs through the bronze
    c.clear(C4((9, 5, 16))); c.save(); c.scale(4, 4); rad(c, 200, 120, 330, ('a8603c', '4a2038', '0c0716'), [0, .45, 1.]); c.restore(); look9.backdrop(c, 'tower'); c.save(); c.scale(4, 4); p = AN.Pen(c, -1, .6); PL.shafts(p, 240, -30, T, .10, (255, 200, 120)); p.glow(240, 120, 220, (255, 190, 90), .5 + .4 * np.exp(-2 * q)); cr = .08 + .62 * ease((q - 1.5) / 1.1); bell(p, 128, 44, 2.1, .8 * swing(q), cr, T, .25 + .7 * (1.4 < q < 2.8)); PL.bokeh(p, T, 0, (255, 210, 130), 36, .9); c.restore()
    for s_, r, o in (('#t3', 'TIMES', dict(cx=1375, cy=878, size=205, ang=-4)), ('#t2', '999', dict(cx=1335, cy=560, size=390, ang=-4)), ('#t1', 'I DIED', dict(cx=1310, cy=232, size=205, ang=-4))): NM.KIND[s_], NM.PLACE[s_] = 'sun', {}; e = q - {'#t1': .0, '#t2': .22, '#t3': .44}[s_]; NM.NOW[0] = NM.art(s_, e, 9., rows=[r], **o) if e > 0 else None; NM.put(c)
    OA.shake(4.5 * np.exp(-3.4 * q) + OA.pulse(q, .46, 2.4, 6) + .5 * (1.5 < q < 2.5)); q < .1 and OA.POST.update(white=.9 - 9 * q)
# ---- the clock
S9 = [('down', 1.35, down), ('look', max(2.3, d_(0) + .5), look), ('back', .65, back), ('gate', 2.75, gate), ('walks', max(4.1, d_(1) + .7), walks), ('small', max(2.5, d_(2) + .7), small), ('lifts', 2.25, lifts), ('flat', 2.5, flat), ('last', max(2.1, 1.15 + d_(3) + .06), last), ('bell1', 1.7, bell1), ('wake', 1.8, wake), ('boots', d_(4) + 1.3, boots), ('dream', 2.5, dream), ('again', 2.2 + d_(5) + .5, again), ('bell2', 1.05, bell2), ('boots2', d_(4) + 1.05, boots2), ('title', 3.7, title)]
NM9 = [s[0] for s in S9]; T09 = np.cumsum([0] + [s[1] for s in S9]); LEN9 = float(T09[-1]); st9 = lambda n: float(T09[NM9.index(n)]); n9 = lambda n: S9[NM9.index(n)][1]
AT2 = st9('boots2') + .55; SAY9 = [(st9('look') + .35, 0), (st9('walks') + .35, 1), (st9('small') + .45, 2), (st9('last') + 1.15, 3), (st9('boots') + .55, 4), (st9('again') + 2.2, 5), (AT2, 4)]; P2.AT.clear(); P2.AT.update({i: t for t, i in SAY9[:6]})
KEYW = {'died', 'first', 'sixty-three', 'me', 'die', 'no', 'why', 'fifty', 'lost'}; EMC = (255, 190, 60)
def cap9(c, s, col, t, dur):   # a subtitle: the word that matters gets bigger and golden when it is said, never so big that it touches its neighbours (17 apart)
    f = lambda z: skia.Font(PL.F_('AlegreyaSans-ExtraBold.ttf'), z); W_ = s.split(' '); hot = [w.strip('.,!?…|').lower().split('…')[-1] in KEYW for w in W_]; ct = lambda w, z: sum(f(z).measureText(q) for q in w); wd = [ct(w, 72 if h else 62) for w, h in zip(W_, hot)]; x = 960 - (sum(wd) + 17 * (len(W_) - 1)) / 2; n = 0
    for w, h, d in zip(W_, hot, wd):
        e = t - dur * n / max(1, len(s)); k = 72 * (1 + min(.15, 12 / d) * np.exp(-9 * max(0, e)) * (e >= 0)) if h else 62; x_ = x + d / 2; [PL.text(c, w, 'AlegreyaSans-ExtraBold.ttf', k, x_ + o_, 1030 + o_, fl, (8, 8, 22), 13 if not o_ else 15, a=al) for o_, fl, al in ((5, (8, 8, 22), .45), (0, EMC if h and e >= 0 else col, 1.))]; x += d + 17; n += len(w) + 1
def bloody():
    sys.modules['part1'] = sys.modules[__name__]; import gore9; gore9.dress(S9, {'flat': [(-3., 2, 0, 1, 1.5), (.02, 30, 14, 1, .8)], 'last': [(n9('last') - .13, .5, .45, 1, 1, 'splash')]}, {'flat': {'tobin': .6}}); import faces9; faces9.hero(S9, '1')
def final(T):
    i = min(len(S9) - 1, int(np.searchsorted(T09, T + 1e-6, 'right') - 1)); q = T - T09[i]; NM.NOW[0] = None; o = OA.shot(S9[i][2], q, S9[i][1], T, T, i)
    for t, j in SAY9:
        if t <= T < t + d_(j) + .25:
            P_ = P2.LINE[j]['text'].split('|'); n = np.cumsum([len(p) for p in P_]) / sum(map(len, P_)) * d_(j); s = P_[min(len(P_) - 1, int(np.searchsorted(n, T - t, 'right')))].strip(); S = AN.surface(); c = S.getCanvas(); c.drawImage(skia.Image.fromarray(np.dstack([o, np.full(o.shape[:2], 255, np.uint8)]), colorType=skia.kRGBA_8888_ColorType), 0, 0); i_ = min(len(P_) - 1, int(np.searchsorted(n, T - t, 'right'))); t_ = n[i_ - 1] if i_ else 0; cap9(c, s, INK9[P2.LINE[j]['who']], T - t - t_, n[i_] - t_); o = np.asarray(S.toarray())[..., 2::-1].copy()
    return o
def check(): a = sorted(SAY9); bad = [(x, y) for (t, x), (u, y) in zip(a, a[1:]) if t + d_(x) > u - .1]; print('ok' if not bad else ('voices overlap', bad), round(LEN9, 2), 's'); print([(n, round(float(t), 2)) for n, t in zip(NM9, T09)]); return bool(bad)
if __name__ == '__main__':
    bloody()
    k, A9 = sys.argv[1], sys.argv[2:]
    if k == 'check': sys.exit(check())
    if k == 'still': Image.fromarray(final(float(A9[0]))).save(A9[1])
    if k == 'sheet':
        W9 = A9[1:] or NM9; U = (.08, .32, .56, .80, .97); o = Image.new('RGB', (480 * len(U), 270 * len(W9))); [o.paste(Image.fromarray(final(st9(n) + n9(n) * u)).resize((480, 270), Image.LANCZOS), (480 * j, 270 * i)) for i, n in enumerate(W9) for j, u in enumerate(U)]; o.save(A9[0])
    if k == 'part': OA.LEN, OA.final = LEN9, final; OA.part(int(A9[0]), A9[1], int(A9[2]) if len(A9) > 2 else 4)
    if k == 'mix': import part1_score; part1_score.mix(A9[0], sys.modules['__main__'])
