# Part 2 of SCRIPT_3.md, "The betrayal and the thousand years": the Demon King's hall, the lid, the training turned round, the last cup. Its own clock; people, places, light and the finished look come from the opening.
#   python3 part2_anime.py check | still T out.png | sheet out.png [shot ...] | part k out.mp4 [n] | mix out.wav        (voices first: speak.py pick)
import sys, json, subprocess, wave
import opening_anime as OA
from opening_anime import *
from king import king, table, cup, kettle, candle, hand_, CUP, ROBE, OAK, ASH, BEARD
D_ = os.path.dirname(os.path.abspath(__file__)); LINE = json.load(open(f'{D_}/lines.json')); DUR = json.load(open(os.environ.get('DUR') or f'{D_}/voice/dur.json')); BT = 60 / 151.999   # one beat of the training music
WORD = json.load(open(os.environ.get('WORD_') or f'{D_}/voice/word.json')); d_ = lambda i: DUR[i]
KX, TX, DX = 75., 4., -48.   # where the king sits, the table stands, and Dain
WARM = (((255, 200, 130), .10), ((60, 30, 70), .14), ((10, 8, 40), .40)); PALE = (((190, 220, 255), .20), ((60, 60, 120), .14), ((10, 14, 50), .40))
CELL_MAN = WARM[:2] + (((10, 8, 41), .40),); LOUD_ = (((200, 226, 255), .25), ((60, 80, 180), .10), ((10, 14, 50), .25)); __import__('places').RIM.update({CELL_MAN: (150, 176, 226), LOUD_: (150, 176, 226)})   # Dain in the cell: a thin edge keeps dark blue off dark blue. CELL_MAN = WARM with a name of its own, the hall has no edge
sm_ = lambda a, b, q: ease((q - a) / (b - a)); lerp = lambda a, b, u: a + (b - a) * u
aim = lambda x, y, s, sy=128.: View(x, (sy - GY) / s + y, s)   # the point (x, y) of the world in the middle of the picture
def seq(K, q):   # poses in time: (when, pose, snap). Hips first, the hands a little later; a snap is a blow
    i = max(0, min(len(K) - 2, sum(k[0] <= q for k in K) - 1)); a, b = K[i], K[i + 1]; u = np.clip((q - a[0]) / (b[0] - a[0]), 0, 1); f = (lambda v: v ** 2.2) if len(b) > 2 and b[2] else ease; o = dict(a[1])
    for k, v in b[1].items():
        w = float(f(np.clip(u / .85, 0, 1) if k in ('hip', 'lean', 'nf', 'ff') else np.clip((u - .15) / .85, 0, 1))); z = a[1].get(k, REST_.get(k, 0)); o[k] = v if isinstance(v, str) or v is None else tuple(np.array(z, float) * (1 - w) + np.array(v, float) * w) if isinstance(v, tuple) else z + (v - z) * w
    return o
REST_ = P(); KNEEL = P(hip=(0, 17), nf=(-15, 1), ff=(-11, 1), lean=4, nh=(14, 27), fh=(16, 26), prop=None); GUARD = P(hip=(0, 42), lean=6, nf=(-13, 0), ff=(15, 0), nh=(14, 50), fh=(23, 57), prop=None, twist=.2)
LOAD = dict(hip=(-6, 38), lean=-5, nh=(-14, 52), fh=(26, 56), nf=(-13, 0), ff=(15, 0), twist=-.9); PUNCH = dict(hip=(8, 40), lean=15, nh=(41, 60), fh=(-6, 46), nf=(-13, 0), ff=(15, 0), twist=.95)
# the kicks: the front foot stays where it is in GUARD, the hips go over it
CHAMB = dict(hip=(14, 47.5), lean=-9, nh=(18, 56), fh=(29, 60), nf=(26, 31), ff=(15, 0), twist=0.); KICK = dict(hip=(16, 48), lean=-32, nh=(2, 66), fh=(-8, 46), nf=(55, 62), ff=(15, 0), twist=-.6); LOW = dict(hip=(20, 25), lean=22, nh=(45, 8), fh=(31, 34), nf=(59, 2), ff=(15, 0), twist=.5); COIL = dict(LOW, hip=(16, 29), nf=(30, 9), twist=0.); RISE_ = dict(hip=(20, 48), lean=-7, nh=(32, 95), fh=(7, 44), nf=(27, 7), ff=(15, 0), twist=.8)
def lev(i, T):   # how open the mouth is that says line i
    t = T - AT.get(i, 1e9)
    if not 0 <= t < d_(i) or os.environ.get('DUR'): return 0.
    a, sr, mx = _wav(i); q = a[max(0, int((t - .03) * sr)):int((t + .05) * sr) + 1]; return float(np.clip(q.mean() / mx / .30, 0, 1)) if len(q) else 0.
@lru_cache(None)
def _wav(i): w = wave.open(f'{D_}/voice/{i:02d}.wav'); a = np.abs(np.frombuffer(w.readframes(w.getnframes()), np.int16)).astype(float); return a, w.getframerate(), a.max()
def kg(c, V, T, k=1., x=KX, z=0., sh=.4, **q): X, Y = V.at((x, 0), z); s = V.s * kz(z) * k; sh and FX.shadow(AN.Pen(c), (X + 6 * s) * 4, Y * 4, 90 * s * 4, sh); king(c, X, Y, s, T, **q)
@contextmanager
def world(c, V, x=0., z=0.): X, Y = V.at((x, 0), z); s = V.s * kz(z); c.save(); c.scale(4, 4); c.translate(X, Y); c.scale(s, -s); yield AN.Pen(c, -1, max(.35, .5 / s)); c.restore()
def pourer(rot, k=1.2, steam=0): return lambda p, h: kettle(p, h[0] - 3, h[1] - 4, k, rot)
def spout(h, rot, k=1.2): a = np.radians(rot); x, y = -17 * k, -4 * k; return v2(h[0] - 3 + x * np.cos(a) - y * np.sin(a), h[1] - 4 + x * np.sin(a) + y * np.cos(a))
def stream(p, a, b, T, w=1.): m = v2(a[0] - 1.5, (a[1] + b[1]) / 2); p.fill(p.tube([a, m + (.3 * np.sin(T * 30), 0), v2(b[0], b[1])], (.9 * w, .8 * w, .6 * w)), (176, 104, 48)); p.stroke([a, m + (.2, 0), b], .4 * w, (255, 214, 150))
def steam(p, x, y, T, a=.5, h=20): [p.stroke([(x + e + 2.2 * np.sin(T * 1.7 + e + j * .9), y + h * j / 5) for j in range(6)], 1.4, (255, 250, 240), a * .35 * (.6 + .4 * np.sin(T * 1.3 + e * 2))) for e in (-2.2, 1.8)]
def tea(p, T, n=2, x=TX, k=1., lit=1., bend=0., tea_=1, crack=0): table(p, x); [cup(p, x - 14 + 9 * i, 17, k * .92, tea_, crack and i == 0) for i in range(n)]; candle(p, x + 18, 17, T, .9, bend, lit)
def five(c, V, T, tone=HALL_, who=WHO5, **o):   # they stand on the left and look to the right
    A = dict(voss=(-244, 46, dict(nh=(12, 46), fh=(6, 50), prop=None, mood='focus')), seris=(-150, 52, dict(nh=(22, 58), ang=86, prop=1, mood='cold')), mirelle=(-292, 6, dict(nh=(16, 50), fh=(12, 46), prop=None, mood='worry')), aldric=(-98, 4, dict(nh=(24, 56), fh=(8, 46), ang=30, prop=1, mood="focus", lean=4)), dain=(-206, -20, dict(nh=(16, 46), prop=1, mood='calm')))
    for w in sorted(who, key=lambda w: -A[w][1]): x, z, p = A[w]; q = {**dict(P(), look=(.7, .2), wind=.12 + .1 * np.sin(T * 1.8 + x), blink=blink(T, abs(x))), **p, **o.get(w, {})}; man(c, V, w, x + q.pop('dx', 0), q.pop('d', 1), q, T, z, tone, .45, .2)
def left(c, V, who, x, y, ang, T, z=0., tone=WARM, flat=1.):   # a weapon nobody holds: in the floor or on it
    c.saveLayer(None, None)
    with world(c, V, x, z) as p: p.c.translate(0, y); p.c.scale(1, flat); p.c.rotate(ang); AN.weapon(p, who)
    AN.wash(c, tone, (0, 400), (0, 1000)); c.restore()
# ---- 1 the hall
def doors(c, u, q, T):
    c.clear(C4((5, 5, 14))); g = 150 * ease((q - .5) / 2.2) ** 1.5; shake(1.6 * (.5 < q < 2.4)); x0, x1 = 240 - g, 240 + g
    with big(c) as p:
        blocks(p, -20, -20, 500, 226, 58, 26, 5, .55); lit = p.path([(x0, -10), (x1, -10), (x1, 214), (x0, 214)]); p.fill(lit, (255, 224, 160)); p.clip(lit); rad(c, 240, 150, 210, ('fffbe6', 'ffe2a0', 'f0a050', '9a4a3c'), [0, .3, .7, 1.]); p.c.restore(); grad(c, (-20, 212, 500, 300), ('16122c', '0a0818')); g > 1 and beam(p, [(x0, 212), (x1, 212), (x1 + g * .9, 300), (x0 - g * .9, 300)], (255, 190, 110), .8, 6)
        for e in (-1, 1):   # two leaves of black iron, as high as a house
            a, b = (x0, x0 - 128) if e < 0 else (x1, x1 + 128); q_ = p.path([(a, -10), (b, -10), (b, 214), (a, 214)]); p.part(q_, tuple(hx(z) for z in '06060f 14142a 23234a 4c4c86'.split()), 6, 1.4); [p.part(p.path([(a + e * 12 * (1 if e > 0 else 1), y), (b - e * 10, y), (b - e * 10, y + 9), (a + e * 12, y + 9)]), 'iron', 1.5, .6) for y in (30, 104, 178)]; [p.dot(a + e * (22 + 24 * i), y + 4.5, 2, M['iron'][3]) for i in range(5) for y in (30, 104, 178)]; p.stroke([(a, -10), (a, 214)], 2.6, (255, 214, 140), min(1, g / 20), 0)
            r = p.path([v2(a + e * 34, 70) + A(w) * (13, 15) for w in range(0, 360, 20)], 1); p.stroke(r, 4.4, M['iron'][0]); p.stroke(r, 2.4, M['gold'][1])
    k = ease((q - 1.2) / 2.6); V = View(0, 24 - 24 * k, .62 + .30 * k)
    c.save(); c.clipRect(skia.Rect.MakeLTRB((x0 + 2) * 4 if k < .8 else -100, -100, (x1 - 2) * 4 if k < .8 else 2200, 1200))
    for who, x, z, y_ in (('mirelle', -86, 40, 40), ('voss', -44, 40, 35), ('seris', 46, 20, -30), ('aldric', 88, 0, -40), ('kaen', 0, 20, 25)): k > .02 and man(c, V, who, x, 1 if x <= 0 else -1, dict(walk(1.5 * q + abs(x) / 90, who), prop=1 if who in ('aldric', 'kaen', 'seris') else None, mood='grim', wind=.25), T, z, (((40, 16, 40), .75), ((30, 12, 40), .80), ((10, 6, 26), .92)), .55, 0., (4, 2, 14), min(1, k * 6))
    c.restore()
    with big(c) as p: bokeh(p, T, 0, (255, 210, 130), 34, .8 * ease(q)); p.glow(240, 130, 60 + 1.4 * g, (255, 200, 120), .7 * ease(q / 1.5))
def meet(c, u, q, T):   # no army. One old man, and tea
    e = ease((q - .5) / 3.0); V = View(-150 + 160 * e, 26 + 6 * e, .86 + .06 * e); hall(c, V, T, .75)
    five(c, V, T, aldric=dict(mood='focus' if q < 2.2 else 'shock', dx=8 * ease(q)), dain=dict(mood='calm'), voss=dict(mood='focus' if q < 2 else 'worry'))
    h = (-52, 46); r = 12 + 16 * sm_(1.6, 2.4, q); kg(c, V, T, near=h, far=(-64, 28), hold=pourer(r), lid=.62, look=(-.6, -.7), tone=WARM)
    with world(c, V) as p:
        tea(p, T, 5, k=.8); a = spout(v2(*h) + (KX, 0), r); q > 2.3 and stream(p, a, (TX - 14, 24), T); steam(p, TX - 10, 27, T, .8)
    air(c, V, T)
def pour(c, u, q, T):   # five cups
    V = aim(6 - 5 * u, 30, 4.6 + .25 * u, 150)
    with soft(c, 10): hall(c, V, T, 1.)
    n = min(4, int(q / .52)); f = q / .52 - n; x = lerp(TX - 14 + 9 * max(0, n - 1), TX - 14 + 9 * n, ease(f / .35)) if n else TX - 14; h = (x + 27, 63); r = 40.
    with world(c, V) as p:
        table(p, TX, 58); [cup(p, TX - 14 + 9 * i, 17, .9, i < n or (i == n and f > .5)) for i in range(5)]; [steam(p, TX - 14 + 9 * i, 25, T + i, .8, 16) for i in range(n + 1)]; a = spout(h, r); f > .30 and stream(p, a, (TX - 14 + 9 * n, 25), T); kettle(p, h[0] - 3, h[1] - 4, 1.2, r); w = p.tube([(h[0] + 60, h[1] + 34), (h[0] + 34, h[1] + 14), (h[0] + 13, h[1] + 2)], (17, 14, 9)); p.part(w, ROBE, 5, 1.2); p.stroke([(h[0] + 17, h[1] + 13), (h[0] + 20, h[1] - 7)], 2.4, (196, 96, 50)); hand_(p, v2(*h), AN.unit(v2(-1, -.15)), 1.); candle(p, TX + 32, 17, T)
    with big(c) as p: bokeh(p, T, 0, (255, 200, 120), 30, .8)
def count(c, u, q, T):   # KING: Five cups. I was told four heroes and a shield.
    t = lev(18, T); V = aim(40, 138, 2.05 + .10 * u, 118)
    with soft(c, 7): hall(c, V, T, 1.)
    a = q > AT[18] - st2('count') + .9; kg(c, V, T, near=(-40, 60 + 3 * np.sin(T)), far=(-58, 26), hold=lambda p, h: cup(p, h[0] - 9, h[1] + 1, 1.3), lid=.62 if not a else .8, look=(-.9, -.4) if not a else (-1, .15), brow=.0 if not a else .7, talk=t, tilt=2 * np.sin(T * 1.1) - (3 if a else 0), tone=WARM, u=(-1, .1))
    with big(c) as p: p.glow(330, 300, 220, (255, 160, 70), .45); bokeh(p, T, 0, (255, 200, 120), 30, .8)
def party(c, u, q, T):   # "a shield" looks behind himself: who, me?
    V = View(-186 + 6 * u, 6, 1.36); hall(c, V, T, .7); five(c, V, T, WARM, aldric=dict(mood='focus' if q < .9 else 'sneer', look=(.7, 0) if q < 1. else (-.7, 0)), kaen=dict(mood='calm' if q < .5 else 'shock' if q < 1.1 else 'worry', look=(.6, .3) if not .5 < q < 1.1 else (-.8, 0), head=0 if not .5 < q < 1.1 else -6), mirelle=dict(mood='smile' if q > .7 else 'worry', look=(.4, 0)), seris=dict(mood='grim', look=(.2, -.7)), voss=dict(mood='guilt', look=(-.4, .8), head=9)); air(c, V, T)
def stand(c, u, q, T):   # ALDRIC: Stand right here, brother. Like always. And he does, because it is Aldric
    w = ease(q / 1.1); h = ease((q - 1.0) / .4); V = View(-142 + 4 * u, 22, 2.25 + .12 * u); hall(c, V, T, .8); t = lev(36, T); X, Y = V.at((-150, 0)); g = walk(1.5 * w, 'kaen'); g = g if w < .99 else P()
    with big(c) as p: FX.mcircle(p, 'lock', X, Y + 2, 112 * V.s, 0., 1., .24, .10 + .20 * ease((q - n_('stand') + .9) / .6))   # it is already drawn on the floor. Only the viewer sees it
    man(c, V, 'kaen', -196 + 46 * w, 1, dict(g, nh=(16, 46), prop=1, mood='calm' if q < 1.5 else 'smile', look=(.7, .3), wind=.15, blink=blink(T, 4)), T, 0, WARM, .5, 0.)
    left(c, V, 'aldric', -62, 42, -84, T, 14); man(c, V, 'aldric', -104, -1, dict(P(), nh=(lerp(12, 37, h), lerp(46, 57, h)), fh=(4, 42), prop=None, mood='smile' if q < d_(36) + .5 or t > .1 else 'cold', look=(.6, -.2), wind=.15, lean=2 + 4 * h), T, -4, WARM, .5, 0.); air(c, V, T)
def pity(c, u, q, T):   # KING: Oh. He doesn't know, does he?
    t = lev(19, T); a = ease((q - (AT[19] - st2('pity')) - .5) / .6); V = aim(48, 134, 3.0 + .25 * u, 122)
    with soft(c, 9): hall(c, V, T, 1.)
    kg(c, V, T, near=(-30, 30), far=(-50, 24), lid=.95 - .25 * a, look=(lerp(-.2, -1, a), .1 - .5 * a), brow=1.2, talk=t, tilt=-2 + 6 * a, tone=WARM)
    with big(c) as p: p.glow(330, 300, 240, (255, 160, 70), .45); bokeh(p, T, 0, (255, 200, 120), 30, .8)
def knows(c, u, q, T):   # he does
    V = View(-40, 0, 2.2)
    with soft(c, 9): hall(c, V, T, .8)
    face(c, 'aldric', 0, 8 - 4 * u, 1.02 + .05 * u, DIM(.30, .0, (10, 8, 34)), (255, 190, 100), **(dict(lid=.8, look=-3, mouth=0, brow=.4) if q < .8 else dict(lid=.55, look=6, mouth=0, brow=-.2) if q < 1.3 else dict(lid=.3, look=6, mouth=4, brow=-1.)))
    with big(c) as p: bokeh(p, T, 0, (255, 200, 110), 40, .9)
def circle(c, u, q, T):   # gold under his feet, and three people who don't look
    k = ease((q - .35) / 1.3); V = View(-150, 2, 1.34 + .06 * u); hall(c, V, T, .6); X, Y = V.at((-150, 0)); Y += 2; shake(.8 * k * (q < 1.8)); b = ease((q - .5) / .8)
    with big(c) as p: p.glow(X, Y, 150, (255, 170, 60), .5 * k); FX.mcircle(p, 'lock', X, Y, 112 * V.s, T * .25, k, .24, .7 + .7 * k)
    man(c, V, 'seris', -56 + 22 * b, 1, dict(P(), nh=(22, 58), ang=80, prop=1, mood='guilt', head=12 * b, look=(.6, -.8), wind=.2), T, 30, HALL_, .5, 0.); man(c, V, 'voss', -250 - 14 * b, -1, dict(P(), nh=(8, 40), fh=(3, 41), head=-20 * b, mood='guilt', prop=None, look=(.5, 1.), wind=.15), T, 30, HALL_, .5, 0.); man(c, V, 'mirelle', -214, 1, dict(P(), nh=(15, 48 + 20 * k), fh=(12, 46 + 18 * k), mood='worry' if q < 1.2 else 'shock', prop=None, look=(.5, -.6), wind=.2 + .2 * k), T, 40, HALL_, .5, 0.)
    man(c, V, 'aldric', -92 + 16 * b, -1, dict(P(), nh=(12, 42), fh=(6, 44), ang=-96, prop=1, mood='grim', look=(.6, 0), wind=.3 * k), T, 0, HALL_, .5, 0.); man(c, V, 'kaen', -150, 1, dict(P(), nh=(16, 46), prop=1, mood='calm' if q < .7 else 'shock', head=0 if q < .6 else 13, look=(.3, .2) if q < .6 else (.3, -1), wind=.1 + .6 * k), T, 0, tuple((a, b_ * (1 - .4 * k)) for a, b_ in HALL_), .5, 0.)
    with big(c) as p: beam(p, [(X - 100, Y), (X + 100, Y), (X + 116, Y - 160), (X - 116, Y - 160)], (255, 170, 60), .16 * k, 14); gather(p, X, Y - 20, -T, .28 * k, 190, ((255, 200, 90), (255, 226, 150), (255, 160, 60))); bokeh(p, T, 0, (255, 200, 110), 40, .8)
def gold(c, V, T, s=1.):   # the light of the circle from below, for the close views
    with soft(c, 9): hall(c, V, T, 1.)
    with big(c) as p: p.glow(240, 330, 280, (255, 170, 70), .6 * s)
def dface(line, who, F):   # a big face that says a line; F(q) = its feeling
    def f(c, u, q, T): gold(c, View(20, 0, 2.2), T); t = lev(line, T); k = F(q); k = dict(k, mouth=(1 if t < .5 else 2) if t > .18 else k.get('mouth', 0)); face(c, who, 0, 8 - 5 * u, 1 + .06 * u, DIM(.36, .0, (10, 8, 34)), (255, 190, 100), **k); p_ = [beam(p, [(-20, 290), (500, 290), (420, 130), (60, 130)], (255, 170, 70), .15, 24) or bokeh(p, T, 0, (255, 200, 110), 40, .9) for p in [AN.Pen(c, -1., .4)] if not c.save() < 0 and not c.scale(4, 4)]; c.restore()
    return f
ask = dface(20, 'dain', lambda q: dict(lid=.85, brow=.8, look=4) if q < 1.7 else dict(lid=1., brow=1., look=0))
def beg(c, u, q, T):   # DAIN: Seris? Voss? One turns her back. The other one takes aim
    a = AT[37] - st2('beg') + WORD[37] - .25; f = q >= a; q2 = q - a; V = View(-104 - 4 * u, 14, 2.0) if not f else View(-196 + 5 * u, 14, 2.0 + .1 * ease(q2 / 1.5)); hall(c, V, T, .75); X, Y = V.at((-150, 0))
    with big(c) as p: p.glow(X, Y, 200, (255, 170, 60), .5); FX.mcircle(p, 'lock', X, Y + 2, 112 * V.s, T * .25, 1., .24, 1.3)
    if not f: away = q > .95; man(c, V, 'seris', -58, 1 if away else -1, dict(P(), nh=(20, 58), ang=82, prop=1, mood='guilt', head=4 if not away else 16, look=(.5, -1), wind=.3), T, 12, WARM, .5, 0.)
    else: pull = ease(q2 / .8); man(c, V, 'voss', -246, 1, dict(P(), hip=(-4, 38), lean=-4, nf=(-20, 0), ff=(18, 0), nh=(31, 62), fh=(lerp(18, -10, pull), 62), ang=82, prop=1, draw=pull > .15, mood='guilt' if q2 < .5 else 'cold', look=(.8, 0), wind=.25), T, 0, WARM, .5, 0.)
    man(c, V, 'kaen', -150, -1 if f else 1, dict(P(), nh=(16, 46) if not f else (12, 40), fh=(8, 44) if f else (26, 58), prop=1, mood='worry' if q < .8 else 'hurt' if q2 < .7 else 'shock', look=(.8, 0), lean=5 if not f else -5 * ease((q2 - .5) / .3), wind=.5, blink=blink(T, 3)), T, 0, WARM, .5, 0.)
    with big(c) as p: beam(p, [(X - 160, Y), (X + 160, Y), (X + 180, Y - 200), (X - 180, Y - 200)], (255, 170, 60), .14, 14); gather(p, X, Y - 20, -T, .22, 220, ((255, 200, 90), (255, 226, 150), (255, 160, 60))); bokeh(p, T, 0, (255, 200, 110), 40, .8)
def tear(c, y0, z, a, side=-1):   # one tear on a big face; a = how far it has run
    if a <= 0: return
    with big(c) as p: P_ = [v2(240 + side * z * (27 + 1.5 * np.sin(4 * v)), 150 + y0 + z * (-1 + 42 * v)) for v in np.linspace(0, min(1, a), 8)]; p.stroke(P_, 1.5 * z, (150, 200, 255), .45); p.stroke(P_, .6 * z, (255, 255, 255), .75); p.dot(*P_[-1], 2.2 * z, (170, 214, 255), .95, 2.9 * z); p.dot(P_[-1][0] - .6 * z, P_[-1][1] - .5 * z, .7 * z, (255, 255, 255))
def lock(c, u, q, T):   # ALDRIC walks round him while he says it: from his right to his left, where 'pinned' finds him. Six steps, as in the sound
    w = float(np.clip((q - .06) / 4.3, 0, 1)); f = 3 * w; x = -66 - 150 * w; by = x < -150; V = View(lerp(-118, -176, ease(w)), 8, 1.95); hall(c, V, T, .8); X, Y = V.at((-150, 0)); t = lev(21, T)
    with big(c) as p: p.glow(X, Y, 200, (255, 170, 60), .5); FX.mcircle(p, 'lock', X, Y + 2, 112 * V.s, T * .25, 1., .24, 1.3)
    man(c, V, 'mirelle', -72, -1, dict(P(), nh=(12, 48), fh=(8, 50), prop=None, mood='shock', look=(.6, -.4), wind=.25), T, 42, HALL_, .5, 0.); man(c, V, 'seris', -112, -1, dict(P(), nh=(22, 58), ang=86, prop=1, head=12, mood='guilt', look=(.5, -1), wind=.25), T, 42, HALL_, .5, 0.)   # they have gone round too
    by and left(c, V, 'dain', -112, 4, 0, T, -14, flat=.34); man(c, V, 'kaen', -150, -1 if by else 1, dict(P(), nh=(16, 46), prop=None if by else 1, mood='shock' if q < 2 else 'hurt', look=(.7, .1), wind=.5, blink=blink(T, 3)), T, 0, WARM, .5, 0.); g = walk(f, 'aldric'); g = g if 0 < w < 1 else P()
    man(c, V, 'aldric', x, -1 if w < 1 else 1, dict(g, nh=(9, 42), fh=(13 + 8 * t, 50 + 9 * t), ang=-98, prop=1, mood='sneer' if t < .3 else 'cold', look=(.7, 0), wind=.35, head=-3), T, -16, WARM, .5, 0.)
    with big(c) as p: beam(p, [(X - 160, Y), (X + 160, Y), (X + 180, Y - 200), (X - 180, Y - 200)], (255, 170, 60), .14, 14); gather(p, X, Y - 20, -T, .22, 220, ((255, 200, 90), (255, 226, 150), (255, 160, 60))); bokeh(p, T, 0, (255, 200, 110), 40, .8)
why = dface(22, 'dain', lambda q: dict(lid=.9, brow=1.2, look=0, mouth=0))
bitter = dface(23, 'aldric', lambda q: dict(lid=.55, brow=-.2, look=0) if q < 1.6 else dict(lid=.5, look=5, brow=-.7) if q < d_(23) - 1.0 else dict(lid=.62, look=0, brow=-1.4, mouth=4))
def memory(c, u, q, T):   # DAIN: I took every blow that was meant for you. Fire, arrows, stone: always he in front, always Aldric behind
    n = AT[38] - st2('memory') + WORD[38] - .1; k = n / 3; i = int(q / k); t = q - i * k; shake(3.5 * np.exp(-t * 4)); BACK = dict(P(), hip=(-4, 20), lean=-16, nf=(-22, 0), ff=(16, 0), nh=(6, 40), fh=(-20, 4), prop=None, mood='shock', wind=.8, look=(.8, .5))
    if i > 2: return why2(c, u, q - n, T)
    if i == 2: battle(c, .70 + .85 * t, 30, 8, 1.5, T, ('aldric', 'seris', 'voss', 'mirelle'), shake_=False); man(c, View(30, 8, 1.5), 'aldric', -46, 1, BACK, T, 0, GOLD_, .5, 0.); POST.pop('hit', None)
    else:
        V = View(0, 6, 1.9 + .1 * t); day(c, V, T); man(c, V, 'aldric', -62, 1, BACK, T, 0, GOLD_, .5, 0.)
        if i == 0:
            man(c, V, 'kaen', -8, 1, dict(P(), hip=(-6, 34), lean=16, nf=(-24, 0), ff=(16, 0), nh=(24, 46), fh=(16, 40), prop=1, mood='strain', wind=1.3, look=(.8, .2)), T, 0, GOLD_, .5, 0.); X, Y = V.at((27, 48))
            with big(c) as p:
                for a, b, z in np.random.default_rng(3).uniform(0, 1, (46, 3)): v = (T * (1.5 + z) + a) % 1; x = lerp(500, X + 6, min(1, v * 1.5)) - 200 * max(0, v - .667); e = 1 if b > .5 else -1; y = Y + (b - .5) * 70 * (1 - v) + e * 120 * max(0, v - .5) ** .7; x > X + 4 and FX.bolt(p, x, y, 8 + 7 * z, -1., e * .8 * (v > .6), T + a, FX.FIRE)
                p.glow(X + 10, Y, 150, (255, 150, 50), .9)
        else:
            man(c, V, 'kaen', -46, 1, dict(P(), hip=(0, 36), lean=10, nf=(-22, 0), ff=(18, 0), nh=(16, 78), fh=(6, 74), prop=1, mood='pain' if t < .25 else 'strain', wind=.9, look=(.6, .9)), T, 0, GOLD_, .5, 0.)
            with world(c, V) as p:
                for a, b, z in np.random.default_rng(8).uniform(0, 1, (26, 3)):   # arrows: into the shield and all round them, not one goes through
                    x = -120 + 240 * a; stop = 92 if -52 < x < -12 else 0 if x > 12 else None
                    if stop is None: continue
                    y = max(stop, 230 - 900 * max(0, t - .22 * b + .16)); d = AN.unit(v2(-.35, -1)); o_ = v2(x, y); p.stroke([o_ - d * 30, o_], 1.3, (40, 20, 30)); p.stroke([o_ - d * 30, o_ - d * 24], 3., (150, 40, 50)); y > stop and p.fill(p.path([o_ + d * 5, o_ + v2(d[1], -d[0]) * 2, o_ - v2(d[1], -d[0]) * 2]), (210, 214, 226))
    c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kMultiply, Color=C4((255, 222, 176)))); POST['white'] = .85 * np.exp(-t * 11)
def why2(c, u, q, T): gold(c, View(20, 0, 2.2), T); t = lev(38, T); e = ease(q / .8); face(c, 'dain', 0, 4, 1.08, DIM(.36, .0, (10, 8, 34)), (255, 190, 100), lid=1., brow=round(1.2 - 1.6 * e, 1), look=0, mouth=(6 if t > .6 else 5) if t > .18 else 4); tear(c, 4, 1.08, q / 1.2 + .15); tear(c, 4, 1.08, q / 1.2 - .5, 1)
thanks = dface(39, 'aldric', lambda q: dict(lid=.4, look=5, brow=.2, mouth=4) if q < .5 else dict(lid=.6, look=0, brow=.2, mouth=3) if q < WORD[39] + .3 else dict(lid=.5, look=0, brow=-1., mouth=3))
def scream(c, u, q, T):   # the lid is shut. DAIN: ALDRIC!
    a = AT[40] - st2('scream'); h = q - a; on = 0 < h < d_(40); e = ease(h / .25) * (h > 0); z = 1.0 + .30 * e + .05 * u; shake(.4 + 5 * on * np.exp(-max(0, h) * .8)); c.clear(C4((4, 5, 11)))
    with big(c) as p: p.glow(240, 150, 190, (60, 80, 170), .30); on and FX.radial(p, 240, 140, T, 50, 150, (120, 150, 255), .5)
    face(c, 'dain', 0, 2, z, DIM(.50 - .2 * e, .70 - .2 * e, (4, 5, 14)), (90, 124, 230), 1., **(dict(lid=.9, brow=1.2, mouth=7) if q < a * .55 else dict(lid=.6, brow=-.4, mouth=5) if h < 0 else dict(lid=1., brow=-1.4, mouth=6 if lev(40, T) > .10 else 5, power=.8) if on else dict(lid=.6, brow=-1.4, mouth=5, power=1.))); tear(c, 2, z, q / 1.1); tear(c, 2, z, q / 1.1 - .4, 1); POST['split'] = 7 * on * np.exp(-max(0, h) * 2)
def held(c, u, q, T):   # MIRELLE runs; he holds her back
    V = View(-120 + 26 * ease(q), 14, 1.75); hall(c, V, T, .8); shake(1.6 * pulse(q, .55, 1., 3.)); pull = ease((q - .5) / .2); x = lerp(-240, -128, ease(q / .55) ** 1.0) - 7 * pull * np.exp(-3 * max(0, q - .55)); X, Y = V.at((-20, 0))
    with big(c) as p: p.glow(X, Y, 220, (255, 170, 60), .6); FX.mcircle(p, 'lock', X, Y, 100 * V.s, T * .3, 1., .24, 1.5)
    r = dict(walk(q * 3.2, 'mirelle', 1.), lean=22, nh=(27, 62), fh=(24, 56)) if q < .5 else P(hip=(0, 42), lean=26, nf=(-17, 0), ff=(10, 0), nh=(34, 60 + 1.5 * np.sin(T * 20)), fh=(-18, 44)); man(c, V, 'mirelle', x, 1, dict(r, prop=None, mood='cry', look=(.8, 0), wind=1.1 - .5 * pull), T, 0, WARM, .5, 0.)
    man(c, V, 'aldric', x - 48 + 14 * (1 - pull), 1, dict(P(), hip=(-6, 41), lean=-9 * pull, nf=(-20, 0), ff=(12, 0), nh=(30, 47), fh=(24, 44), prop=None, mood='strain', look=(.7, 0), wind=.5), T, 6, WARM, .5, 0.)
    with big(c) as p: beam(p, [(X - 120, Y), (X + 220, Y), (X + 240, Y - 220), (X - 150, Y - 220)], (255, 180, 70), .22, 14); bokeh(p, T, 0, (255, 200, 110), 40, .8)
def shut(c, u, q, T): closing(c, u, q * .80, T)
# ---- 2 under the lid
WALL_ = tuple(hx(z) for z in '07070f 12162a 1f2742 3f4f74'.split())
@lru_cache(8)
def _wall(li):
    r = skia.PictureRecorder(); c = r.beginRecording(skia.Rect.MakeLTRB(-400, -330, 400, 90)); p = AN.Pen(c, -1, .5); blocks(p, -330, -290, 330, -6, 50, 25, 3, li, WALL_); grad(c, (-330, -290, 330, -6), ('02020a', '02020a'), None, .0); blocks(p, -330, -6, 330, 80, 74, 15, 9, li * 1.15, WALL_); blocks(p, -330, -330, 330, -236, 80, 32, 4, li * .5, WALL_); p.fill(p.path([(-330, -8), (330, -8), (330, 2), (-330, -2)]), (4, 4, 12), .5); return r.finishRecordingAsPicture()
CELL_ = (4, 6, 18), (26, 33, 60), (60, 72, 112), (120, 138, 186)   # the broken floor of the prison
GL = dict(A=(((0, 0), (.5, 1), (1, 0)), ((.2, .4), (.85, .36))), L=(((0, 1), (.05, 0), (.9, .05)),), D=(((0, 0), (0, 1), (.85, .65), (.8, .3), (0, 0)),), R=(((0, 0), (.05, 1), (.85, .78), (.1, .48), (.95, 0)),), I=(((.35, 1), (.3, 0)),), C=(((.9, .92), (.1, .62), (.1, .3), (.92, .04)),), S=(((.9, .95), (.1, .7), (.88, .34), (.05, 0)),), E=(((.9, 1), (.05, .95), (0, 0), (.9, .04)), ((.02, .5), (.75, .54))), V=(((0, 1), (.45, 0), (1, 1)),), O=(((.5, 1), (0, .5), (.45, 0), (1, .48), (.5, 1)),))
NAMES = ('ALDRIC', 'SERIS', 'VOSS'); NX, NY, NW, NH = -208., 106., 15., 17.   # left edge, top line, width of a letter, height
CARVE = [(i, j, st_) for i, n in enumerate(NAMES) for j, l in enumerate(n) for st_ in GL[l]]
CPT = lambda i, j, a: (NX + j * NW + a[0] * NW * .68, -(NY - 25 * i - NH + a[1] * NH))
def carve(p, k=(1, 1, 1), hot=0.):   # three names, cut with a stone, gone over again every morning. k = how much of each name is there -> the point of the stone
    tip = None
    for i, n in enumerate(NAMES):
        S_ = [s for s in CARVE if s[0] == i]; m = k[i] * len(S_)
        for e, (_, j, P_) in enumerate(S_):
            f = min(1, m - e)
            if f <= 0: break
            q = [v2(*CPT(i, j, a)) for a in P_]; l = [np.hypot(*(b - a)) for a, b in zip(q, q[1:])]; r = f * sum(l); o = [q[0]]
            for a, b, w in zip(q, q[1:], l):
                if r <= 0: break
                o.append(a + (b - a) * min(1, r / w)); r -= w
            hot and FX.plus(p, p.path(o, 0, False), (0, 0, 0), 0); p.stroke(o, 2.7, (5, 5, 14), 1, 0); p.stroke([a + (.5, .8) for a in o], 1.0, (150, 158, 200), .8, 0); hot and p.stroke(o, 1.5, (255, 176, 60), hot, 0); tip = o[-1]
    return tip
HOLE = lambda r: [A(i * 360 / 26) * r * g for i, g in enumerate(np.random.default_rng(4).uniform(.62, 1.12, 26))]   # what his fist breaks out of the wall in 'wrong'
def patch(p): q = p.path([v2(66, -62) + a for a in HOLE(36)]); p.fill(q, (4, 4, 12)); p.clip(q); blocks(p, 28, -100, 104, -24, 15, 10, 21, 1.6, WALL_); p.c.restore(); p.stroke(q, 1.2, (5, 5, 14), .8, 0); [p.stroke([v2(66, -62) + A(a) * 36, v2(66, -62) + A(a + 6) * 49, v2(66, -62) + A(a - 3) * 61], .9, WALL_[0], 1, 0) for a in (20, 75, 130, 200, 260, 320)]   # filled again, with what lay there
def cell(c, V, T, warm=1., marks=0, li=1.55, pale=0., lamp=None, names=None, hot=0.):   # the hole he lives in for a thousand years; marks = how many days are on the wall
    X, Y = V.at((0, 0)); c.clear(C4((4, 5, 12))); c.save(); c.scale(4, 4); c.translate(X, Y); c.scale(V.s, V.s); c.drawPicture(_wall(li)); p = AN.Pen(c, -1, .4); T > st2('lesson') - .01 and patch(p); marks and tally(p, marks, .30 if li == 1.55 and marks > 4000 else 1.); (names or T > st2('names')) and carve(p, names or (1, 1, 1), hot); c.restore()
    with big(c) as p:
        x, y = lamp or V.at((TX + 18, 31)); f = 1 + .05 * np.sin(T * 13) + .04 * np.sin(T * 7.7); c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kMultiply, Shader=skia.GradientShader.MakeRadial((float(x), float(y)), 330. * max(.6, V.s) * f, [C4(tuple(lerp(a, b, warm) for a, b in zip(m, w))) for m, w in (((150, 170, 230), (255, 232, 200)), ((90, 104, 170), (190, 150, 170)), ((30, 34, 80), (56, 44, 96)))], [0, .45, 1.]))); warm > 0 and p.glow(x, y, 190 * V.s * f, (255, 140, 50), .42 * warm)
        if pale: a, b = V.at((-150, 236)); beam(p, [(a - 26 * V.s, b), (a + 26 * V.s, b), (a + 150 * V.s, b + 250 * V.s), (a - 10 * V.s, b + 250 * V.s)], (170, 206, 255), .5 * pale, 9)
def tally(p, n, al=1.):   # four strokes and one across; the numbers of years, not of days
    q, l = skia.Path(), skia.Path(); r = np.random.default_rng(5); k = 0
    for row in range(26):
        for col in range(58):
            if k >= n: break
            if -218 < -286 + col * 10.2 < -110 and 28 < 52 + row * 8.6 < 114: continue   # the names stand there
            x, y = -286 + col * 10.2 + r.uniform(-.8, .8), -(52 + row * 8.6) + r.uniform(-.5, .5)
            for i in range(5):
                if k >= n: break
                k += 1; a, b = ((x + 1.6 * i, y), (x + 1.6 * i + r.uniform(-.4, .4), y + 6)) if i < 4 else ((x - 1, y + 4.6), (x + 6.4, y + 1.2)); q.moveTo(*map(float, a)); q.lineTo(*map(float, b))
    for w, col, d in ((1.3, (6, 8, 20), 0), (.7, (210, 206, 214), -.2)): p.c.save(); p.c.translate(0, d); p.c.drawPath(q, skia.Paint(AntiAlias=True, Color=C4(col, al), Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap)); p.c.restore()
def lift(c, u, q, T):   # one finger; and then something knocks from below
    k = pulse(q, KNOCK, 14., 3.4, .02); lid(c, u, min(q, 2.55) if q < KNOCK else 2.5, T, ('rage', 'grim')); shake(k)
    with big(c) as p:
        for a, b, v in np.random.default_rng(4).uniform(0, 1, (60, 3)):   # the whole floor jumps, and all that lies on it
            s = q - KNOCK; h = 60 * (.4 + v) * s - 120 * s * s
            if 0 < s and h > 0: p.fill(p.path([v2(480 * a, 246 + 10 * b - h) + A(72 * i + 500 * s * v) * (1 + 2.4 * v) for i in range(5)]), (120, 134, 164))
        q > KNOCK and FX.ring(p, 200, 248, 260, (q - KNOCK) / .6, .10, COLD)
def beat3(T, t0, per=1.9): w = (T - t0) % per; return sum(np.exp(-max(0, w - a) * f) * (w >= a) for a, f in ((0, 9), (.24, 9), (.5, 4)))   # short, short, long
def deep(c, u, q, T):   # what is really down there: a second seal, as wide as a city
    e = ease((q - .3) / 3.6); y0 = -430 * e; b = beat3(q, 1.0, 2.2) * (q > 1); shake(.5 + 2.6 * b * (q > 1)); c.clear(C4((3, 3, 9)))
    with big(c) as p:
        c.save(); c.translate(0, y0); blocks(p, -20, 30, 500, 270, 62, 30, 11, .55, WALL_); grad(c, (-20, 150, 500, 280), ('03030900', '030309'), None, 0.); c.drawRect(skia.Rect.MakeLTRB(150, 96, 330, 168), skia.Paint(Color=C4((4, 5, 12)))); blocks(p, 150, 96, 330, 168, 26, 13, 3, .9, WALL_); p.glow(258, 146, 70, (255, 150, 60), .9)
        c.save(); c.translate(236, 166); c.scale(.30, -.30); p2 = AN.Pen(c, -1, 1.); tea(p2, T, 2); c.restore(); c.restore()
    V = View((240 - 236) / .30, (166 + y0 - GY) / .30, .30); kg(c, V, T, tone=WARM, sh=0); man(c, V, 'kaen', DX, 1, dict(P(), prop=None, mood='shock', wind=.1), T, 0, WARM, 0)
    with big(c) as p:
        c.save(); c.translate(0, y0); grad(c, (-20, 268, 500, 760), ('0a0c1c', '05060f', '14060f', '3a0c14'), [0, .3, .7, 1.]); r = np.random.default_rng(2); [p.fill(p.path([(x - w, 266), (x + w, 266), (x + w * .2, 290 + 70 * h), (x, 300 + 80 * h)]), (10, 12, 26)) for x, w, h in zip(np.arange(0, 500, 26), r.uniform(8, 20, 20), r.uniform(0, 1, 20))]
        Y = 602; p.glow(240, Y - 60, 300, (255, 90, 40), .75 + .5 * b); p.glow(240, Y + 40, 330, (220, 40, 24), .55 + .5 * b)
        for i in range(-9, 10):   # houses, towers and bridges of a city that stood here, small against it
            for e_, yy, m in ((1, Y - 66, .7), (-1, Y + 72, 1.5)): x = 240 + i * 29 * m ** .5 + 5 * r.uniform(-1, 1); h = r.uniform(14, 52) * m; w = r.uniform(5, 10) * m; e_ == 1 and (p.fill(p.path([(x - w, yy + 5), (x - w, yy - h), (x, yy - h - 8 * m * (i % 3 == 0)), (x + w, yy - h), (x + w, yy + 5)]), (9, 6, 16)), i % 2 and p.dot(x, yy - h * .5, .9, (255, 150, 70)))
        FX.mcircle(p, 'lock', 240, Y, 232 + 3 * b, T * .10, 1., .32, 1.2 + 1.2 * b); [FX.ring(p, 240, Y, 330, w, .32, FX.FIRE, .05) for w in [((q - 1.0) % 2.2 - .5) / .9] if 0 < w < 1 and q > 1]
        [p.dot(480 * a, Y + 120 - (180 * b_ + 26 * T * (1 + k_)) % 300, .5 + 1.1 * k_, (255, 150, 70), .8) for a, b_, k_ in r.uniform(0, 1, (60, 3))]; c.restore()
def prison(c, u, q, T):   # KING: I am not the prisoner. I am the lid.
    t = lev(25, T); V = aim(44, 132, 2.5 + .2 * u, 122); cell(c, V, T, 1.); b = beat3(T, 0, 2.6); shake(.5 * b); kg(c, V, T, near=(-28, 30), far=(-50, 24), lid=.72, look=(-.8, .05), brow=.3, talk=t, tilt=1.5 * np.sin(T * .9), tone=(((255, 190, 120), .12), ((60, 30, 70), .22), ((10, 8, 40), .55)))
    with big(c) as p: p.glow(330, 320, 260, (220, 40, 24), .25 * b); bokeh(p, T, 0, (255, 170, 90), 22, .6)
def aura(p, X, Y, s, T, a, col=((60, 110, 255), (150, 210, 255), (235, 248, 255))):   # strength, when he does not hide it
    if a <= .02: return
    p.glow(X, Y - 46 * s, 130 * s * a, col[0], .8 * a)
    for i, (h, w, z) in enumerate(np.random.default_rng(6).uniform(0, 1, (30, 3))): v = (T * (1.2 + z) + h) % 1; x = X + (w - .5) * 78 * s; y = Y - 6 * s - 74 * s * v * a; l = 40 * s * a * (1 - v) * (.5 + z); FX.plus(p, p.tube([(x, y), (x + 4 * np.sin(T * 7 + i), y - l * .5), (x + (X - x) * .3, y - l)], (4.2 * s * (1 - v) + .2, 2.6 * s * (1 - v) + .1, .1)), col[1 + i % 2], .6 * a, 1.6)
def FIST(): return AT[26] - st2('loud') + d_(26) * .56   # when his fist hits the floor
def loud(c, u, q, T):   # DAIN (telling): It wakes when it hears strength. And I had never been so angry. He strikes the floor, and the floor breaks
    f = FIST(); h = q - f; n = ease((h - .12) / .7); a = .55 + .45 * n; V = View(-20, -106, .95); cell(c, V, T, .35, li=1.2); X, Y = V.at((-20, 0)); shake(.6 + 1.6 * n + 9 * np.exp(-max(0, h) * 5) * (h > 0))
    X1, Y1 = V.at((8, 0))
    with big(c) as p: aura(p, X, Y, V.s * 1.25, T, a); h > 0 and (RB.crater(p, V, 8, h, 96, 6, 0, .9 * np.exp(-h * 2.5), 1., CELL_), FX.ring(p, X1, Y1, 190 * V.s, h / .45, .22, COLD))
    stand_ = dict(P(), prop=None, head=-6, nh=(15, 42), fh=(-12, 42), hip=(0, 41), nf=(-13, 0), ff=(13, 0)); up_ = dict(stand_, hip=(-4, 42), lean=-14, nh=(-8, 92), fh=(20, 54), head=-10, ff=(20, 0), nf=(-20, 0)); down = dict(stand_, hip=(-6, 21), lean=50, nh=(29, 4), fh=(-20, 40), head=-14, ff=(20, 0), nf=(-30, 0))
    man(c, V, 'kaen', -20, 1, dict(seq([(0, stand_), (f - .62, stand_), (f - .16, up_), (f - .06, up_), (f, down, 1), (f + 9, down)], q), mood='rage' if n < .8 else 'shock', look=(.3, -.4), wind=.4 + .8 * a + 1.2 * np.exp(-max(0, h) * 3) * (h > 0), cuff=1), T, 0, LOUD_, .2, 0.)
    with big(c) as p: h > 0 and (FX.chunks(p, V, 8, 4, h, 30, 6, 1.15, 5.5, CELL_[:3], pit=58), FX.puffs(p, X1, Y1, 90 * V.s, h / .7, 20, 6, 0, .22, CELL_, size=.13, flat=.34), FX.star(p, *V.at((9, 5)), 34, h / .2, FX.LIGHT, 4))
    with big(c) as p:   # and through the floor, something opens an eye
        aura(p, X, Y, V.s, T, a * .4); y = 152.; r = np.random.default_rng(1); c.save(); c.clipRect(skia.Rect.MakeLTRB(-20, y + 12, 500, 300)); grad(c, (-20, y + 6, 500, 280), ('0a0612', '1e0812', '3c0c14')); w = .10 + .90 * n; e = p.path([(60, 218), (150, 218 - 40 * w), (250, 218 - 46 * w), (350, 218 - 36 * w), (424, 212), (340, 218 + 30 * w), (240, 218 + 38 * w), (140, 218 + 28 * w)], 1); FX.plus(p, e, (255, 60, 20), .8 * n + .1, 14); p.fill(e, (150, 20, 18)); p.clip(e); p.glow(244, 214, 100, (255, 170, 40), 1.); ix = 244 + 5 * np.sin(T * 3) * n; p.dot(ix, 214, 40, (255, 150, 30)); [p.stroke([v2(ix, 214) + A(g) * 14, v2(ix, 214) + A(g) * 38], 1.1, (255, 220, 110), .8, 0) for g in range(0, 360, 14)]; p.fill(p.path([(ix, 214 - 40), (ix + 9 - 5 * n, 214), (ix, 214 + 40), (ix - 9 + 5 * n, 214)], 1), (20, 2, 8)); p.dot(ix + 12, 200, 3.4, (190, 220, 255), a); c.restore()
        FX.mcircle(p, 'lock', 240, 216, 200, T * .12, 1., .30, .30 + .2 * n); c.restore(); B_ = 15 * (1 - np.exp(-max(0, h) * 14)); j = [(x, y + 10 + 4 * np.sin(x * .7) + 3 * np.sin(x * .23) + B_ * np.exp(-((x - X1) / 46) ** 2)) for x in range(-20, 510, 14)]; p.part(p.path([(-20, y + 3)] + [(500, y + 3)] + j[::-1], 0), WALL_, 2, 1.)
        for g, d, z in r.uniform(0, 1, (40, 3)): h = (T * (1 + z) + g) % 1; p.dot(480 * d, y + 6 - 50 * h * a, .8 + z, (170, 200, 255), (1 - h) * a)
def sky(c, u, q, T):   # DAIN (telling): Up there, they were already singing. He hears it, and something in him goes hard
    z = n_('sky'); b = 1 - .9 * ease((q - z + 1.5) / 1.1); c.clear(C4((10, 14, 34)))
    with big(c) as p: rad(c, 150, -20, 420, ('dcecff', '7ea4dc', '24407c', '0a1230'), [0, .25, .6, 1.]); beam(p, [(60, -20), (250, -20), (400, 290), (120, 290)], (210, 230, 255), .5 * b, 20)
    face(c, 'dain', 4, 6, 1.03 - .02 * u, DIM(.45 - .4 * b, .75 - .6 * b, (6, 8, 26)), (220, 238, 255), 1., lid=.95 if q < 1.5 else .7, look=-4 if q < 1.5 else 0, mouth=0 if q < 1.2 else 4, brow=1.2 if q < 1.5 else float(np.clip(1.2 - 3.2 * (q - 1.5), -1.4, 1.2)), power=.6 * ease((q - z + 1.6) / .8)); tear(c, 6, 1.03, (q - .5) / 1.6)
    with big(c) as p: [p.dot((480 * a + 14 * np.sin(T + 9 * k)) % 480, (300 * d + 26 * T * (.5 + k)) % 300 - 10, .7 + 1.6 * k, (245, 250, 255), .9 * b) for a, d, k in np.random.default_rng(3).uniform(0, 1, (50, 3))]
    POST['dim'] = float(1 - .85 * (1 - b))
def sugar(c, u, q, T):   # he sits down
    V = View(14, 12, 1.16 + .05 * u); cell(c, V, T, 1.)
    with big(c) as p: RB.crater(p, V, -142, 9., 62, 6, 0, 0., 1., CELL_)   # where his fist went in
    a = AT[27] - st2('sugar'); dn = ease((q - .2) / 1.1); f = ease((q - a + .3) / .6); t = lev(27, T)
    man(c, V, 'kaen', DX, 1, dict(seq([(0, dict(P(), prop=None, lean=3, head=6)), (1, dict(KNEEL, head=9))], dn), mood='sad' if q < a + .5 else 'calm', look=(.6, -.3) if q < a else (.7, .4), blink=blink(T, 4), wind=.05, cuff=1), T, 0, WARM, .45, -.4)
    h = (-55, 34 + 4 * f); kg(c, V, T, near=h, far=(-50, 24), hold=lambda p, h: (p.part(p.path([(h[0] - 13, h[1] - 2), (h[0] - 9, h[1] - 6), (h[0] - 4, h[1] - 3), (h[0] - 8, h[1] + 1)]), 'white', 1, .5)) if f > .3 else None, lid=.8, look=(-.9, -.1), brow=.9, talk=t, smile=.8, tilt=3 * f, tone=WARM)
    with world(c, V) as p: tea(p, T, 2); steam(p, TX - 14, 26, T); steam(p, TX - 5, 26, T + 2)
    with big(c) as p: bokeh(p, T, 0, (255, 190, 110), 26, .7)
def names_(c, u, q, T):   # DAIN (telling): I cut three names into the wall. And I read them every morning
    n = AT[42] - st2('names') + WORD[42] - .15; k = n / 3; i = int(q / k); t = (q - i * k) / k
    if i < 3:   # hurt, then furious, then cold: one name each
        K = tuple(1. if j < i else .15 + .85 * t if j == i else 0. for j in range(3)); s = 2.1 + .14 * i; S_ = [a for a in CARVE if a[0] == i]; V = aim(NX + 66, 66, s, 132); cell(c, V, T, .5, 0, lamp=(330, 210), names=K); m = K[i] * len(S_); e = min(len(S_) - 1, int(m)); g = CPT(i, S_[e][1], S_[e][2][min(len(S_[e][2]) - 1, int((m - e) * len(S_[e][2])))]); gx, gy = g[0], -g[1]; shake(1.2)
        man(c, V, 'kaen', gx + 29, -1, dict(P(), hip=(0, 43), lean=10, nh=(31, gy + 3 + 2 * np.sin(T * 40)), fh=(12, 40), nf=(-14, 0), ff=(12, 0), prop=None, cuff=1, mood=('cry', 'rage', 'cold')[i], look=(.8, .3), wind=.25), T, 0, WARM, 0)
        with big(c) as p: x, y = V.at((gx, gy)); [p.dot(x + 60 * (a - .5) * v, y + 70 * v * v + 6 * b, 1.4 * (1 - v) + .4, (190, 196, 224), 1 - v) for a, b, z in np.random.default_rng(int(T * 3)).uniform(0, 1, (12, 3)) for v in [(T * 2.4 + z) % 1]]
    else:   # and every morning after that
        w = q - n; d = .5 + .5 * np.cos(w * 9.) if w < 1.4 else 1.; V = aim(lerp(-158, -148, u), 74, 1.75, 138); cell(c, V, T, .15 + .75 * d, int(200 * ease(w / 1.4)), lamp=(330, 170), names=(1, 1, 1)); man(c, V, 'kaen', -92, -1, dict(P(), hip=(0, 45), nh=(11, 42), fh=(-6, 42), head=-6, prop=None, cuff=1, mood='cold', look=(.7, .5), wind=.06), T, 0, WARM, .45, .4)
# ---- 3 the training, turned round: every length is so many beats
def wake(c, u, q, T):   # knock: short, short, long
    ts = [BT * i for i in (2, 3, 4)]; h = max(pulse(q, t, 1., 9., .10) for t in ts); V = aim(16, 40, 2.3, 150); cell(c, V, T, .8, 0); s = q > ts[2] + .1; j = 8 * pulse(q, ts[2] + .1, 1., 5.)
    man(c, V, 'kaen', DX + 6, 1, dict(P(), hip=(0, 14 + j), nf=(-17, 1), ff=(-12, 1), lean=30 - 24 * ease((q - ts[2]) / .3), nh=(17, 17), fh=(20, 17), head=26 * (1 - s), mood='calm' if not s else 'shock', blink=0 if s else 1, look=(.7, .5), wind=.4 * j / 8, prop=None, cuff=1), T, 0, WARM, .45, -.4)
    with world(c, V) as p: tea(p, T, 2); y = 24 - 6.6 * h; hd = v2(TX + 40, y); p.part(p.tube([(TX + 92, 60), (TX + 66, 34), (TX + 53, y + 4)], (17, 14, 9)), ROBE, 5, 1.2); hand_(p, hd, AN.unit(v2(-1, -.55)), 1.15); [FX.ring(p, TX + 34, 17, 34, (q - t) / .3, .24, FX.STAR) for t in ts if 0 < q - t < .3]
    shake(1.4 * h * (q > ts[0] - .02))
def drip(p, x, y, r=2.2, sq=0.): q = p.path([(x, y + r * 2.2 * (1 - sq)), (x + r * .8, y + r * .5), (x + r * (1 + sq * .5), y - r * .3), (x, y - r * (1 - .3 * sq)), (x - r * (1 + sq * .5), y - r * .3), (x - r * .8, y + r * .5)], 1); p.part(q, ((20, 50, 110), (70, 130, 220), (150, 206, 255), (250, 254, 255)), r * .5, r * .24, .5); p.dot(x - r * .3, y + r * .2, r * .24, (255, 255, 255))
def wrong(c, u, q, T):   # a fist through a drop of water, and through the wall behind it
    t = 4 * BT; h = q - t; V = aim(16, 56, 2.5, 140); cell(c, V, T, .7, 0); shake(11 * np.exp(-max(0, h) * 4) * (h > 0)); p_ = seq([(0, GUARD), (t - .15, dict(GUARD, **LOAD)), (t, dict(GUARD, **PUNCH), 1), (t + 1.2, dict(GUARD, **PUNCH))], q)
    if h > -.12: man(c, V, 'kaen', -34, 1, dict(seq([(0, GUARD), (t - .15, dict(GUARD, **LOAD)), (t, dict(GUARD, **PUNCH), 1)], max(0, q - .06)), mood='rage'), T, 0, ((0, 0, 0),) * 0 or WARM, 0, alpha=.35)
    man(c, V, 'kaen', -34, 1, dict(p_, mood='focus' if h < -.1 else 'rage' if h < .5 else 'shock', wind=.1 if h < -.1 else 1.1 * np.exp(-max(0, h) * 1.4), look=(.8, 0), cuff=1), T, 0, WARM, .45, -.4)
    with world(c, V) as p:
        if h < 0: drip(p, 8, 60 + 300 * max(0, -h) ** 2 * 1.2)
        elif h < .5: [p.fill(p.path([v2(8, 60) + A(g) * (6 + 90 * h * k), v2(8, 60) + A(g + 5) * (10 + 110 * h * k), v2(8, 60) + A(g - 5) * (10 + 110 * h * k)]), (190, 226, 255), 1 - 2 * h) for g, k in zip(range(0, 360, 24), np.random.default_rng(1).uniform(.5, 1.3, 15))]
        if h > .03: W0 = v2(66, 62); r = 36 * min(1, h / .06); hole = p.path([W0 + a for a in HOLE(r)]); p.fill(hole, (3, 3, 8)); p.clip(hole); p.glow(*W0, 52, (255, 60, 24), 1.5 * ease((h - .4) / .5)); c.restore(); p.stroke(hole, 2.6, WALL_[3], 1, 0); [p.stroke([W0 + A(a) * r * .95, W0 + A(a + 6) * r * 1.35, W0 + A(a - 3) * r * 1.7], .9, WALL_[0], 1, 0) for a in (20, 75, 130, 200, 260, 320)]
    with big(c) as p: X, Y = V.at((66, 62)); h > .03 and (FX.chunks(p, V, 62, 50, h, 26, 3, 1.3, 6, CELL_[:3]), FX.puffs(p, X, Y, 150, h / .8, 14, 2, -.3, .3, ((30, 32, 52), (66, 72, 104), (112, 122, 160), (170, 182, 214)), size=.17)); p.glow(240, 330, 300, (230, 40, 24), .8 * ease((h - .4) / .5) * (.7 + .3 * np.sin(T * 9)))
    big_hit('echo', h, *V.at((10, 60)))
def lesson(c, u, q, T):   # KING: Your hate is loud, boy. Keep it. But pour the tea without a sound.
    t = lev(28, T); V = View(12, 12, 1.18 + .06 * u); cell(c, V, T, 1., 1); a = AT[28] - st2('lesson') + d_(28) * .55; g = ease((q - a) / .5); r = 24 * ease((q - a - .5) / .4); tr = .8 * np.sin(T * 34) * (g > .6); X_ = v2(DX, 0)
    h = (24, 38 + tr); man(c, V, 'kaen', DX, 1, dict(KNEEL, nh=(lerp(14, 27, g), lerp(27, 40, g) + tr), fh=(16, 26), lean=6 + 6 * g, mood='guilt' if q < a else 'strain', look=(.6, .5 if q < a else -.5), wind=.05, cuff=1), T, 0, CELL_MAN, .45, -.4)
    kg(c, V, T, near=(-40, 52), far=(-52, 24), hold=lambda p, h: cup(p, h[0] - 9, h[1] + 1, 1.2), lid=.78, look=(-.8, .0), brow=.6, talk=t, smile=.7, tilt=2 * np.sin(T * .8), tone=WARM, u=(-1, .1))
    with world(c, V) as p:
        tea(p, T, 1, tea_=g > .9); gx = v2(DX + 28, 41 + tr)
        if g > .3: c.save(); c.translate(2 * float(gx[0]), 0); c.scale(-1, 1); kettle(p, gx[0], gx[1] - 4, .8, r); c.restore(); tp = spout((gx[0] + 3, gx[1]), r, .8); a_ = v2(2 * gx[0] - tp[0], tp[1]); r > 14 and (stream(p, a_, (TX - 14 + 1.4 * np.sin(T * 21), 25), T, .8), [p.dot(TX - 14 + 9 * np.cos(k), 20 + 12 * abs(np.sin(T * 5 + k)), .7, (190, 120, 60)) for k in range(5)])
    with big(c) as p: bokeh(p, T, 0, (255, 190, 110), 26, .7)
def marks(n0, n1, s0, s1):   # the wall keeps count
    def f(c, u, q, T): e = ease(u); s = lerp(s0, s1, e); k = max(0, 4.8 - s) / 3.94; V = aim(lerp(-276, 0, k), lerp(57, 130, k), s, 135); cell(c, V, T, .8, int(n0 + (n1 - n0) * u ** 1.6), 1.9, lamp=(200 + 6 * np.sin(T * 2), 150))
    return f
def stomp(ok):   # a step: dust everywhere, or none
    def f(c, u, q, T):
        t = 2 * BT; h = q - t; V = aim(6, 14, 5.2, 165); cell(c, V, T, .8, 0); p_ = seq([(0, dict(GUARD, ff=(8, 15), hip=(-4, 45))), (t, dict(GUARD, ff=(19, 0), hip=(5, 41)), not ok), (t + 2, dict(GUARD, ff=(19, 0), hip=(7, 40)))], q); shake(0 if ok else 5 * pulse(q, t, 1., 5.)); man(c, V, 'kaen', -14, 1, dict(p_, wind=.1 if ok else .7, cuff=1), T, 0, WARM, .45, -.4)
        with big(c) as p:
            for a, b, k in np.random.default_rng(12).uniform(0, 1, (240, 3)): x, y = V.at((-60 + 130 * a, 0), -20 + 34 * b); d = np.clip((x - V.at((5, 0))[0]) / 160, -1, 1); up = 0 if ok or h < 0 else max(0, (90 * h - 90 * h * h) * (1 - abs(d)) * (.4 + k)); p.dot(x + (0 if ok or h < 0 else 60 * d * min(h, .8)), y - up, .7 + 1. * k, (206, 192, 196), .85)
            if not ok and h > 0: FX.puffs(p, *V.at((6, 2)), 190, h / 1.0, 18, 5, 0, .3, ((46, 40, 60), (110, 98, 112), (176, 162, 166), (226, 214, 206)), size=.2, flat=.4)
    return f
def kick(ok):   # the foot stops a hand's width from the flame
    def f(c, u, q, T):
        t = 3 * BT if not ok else 4 * BT; h = q - t; V = aim(14, 58, 2.5, 140); cell(c, V, T, 1. if ok or h < .05 else .3, 0); K = [(0, GUARD), (t - .3, dict(GUARD, **CHAMB)), (t, dict(GUARD, **KICK), 1), (t + (.5 if not ok else 3), dict(GUARD, **KICK)), (t + (.75 if not ok else 3.3), dict(GUARD, **CHAMB)), (t + 1.1 + 2.6 * ok, GUARD)]
        if 0 < h + .1 < .3: [man(c, V, 'kaen', -38, 1, dict(seq(K, q - b), mood='focus'), T, 0, WARM, 0, alpha=a) for b, a in ((.09, .18), (.05, .32))]
        man(c, V, 'kaen', -38, 1, dict(seq(K, q), mood='strain' if not ok and h < .2 else 'guilt' if not ok else 'calm', look=(.8, .3), wind=.8 * np.exp(-max(0, h) * 2) * (h > -.1) * (1 if not ok else .4), cuff=1), T, 0, WARM, .45, -.4)
        with world(c, V) as p:
            p.part(p.path([(25, 0), (45, 0), (40, 4), (37, 6), (37, 46), (33, 46), (33, 6), (30, 4)]), 'iron', 1.4, .6); p.part(p.path([(28, 46), (42, 46), (40, 49), (30, 49)]), 'iron', 1, .5); out = not ok and h > .02; candle(p, 35, 49, T if not ok else 0., 1., (9 * ease((h + .05) / .06) if not ok else 0), 0 if out else 1)
            if out: steam(p, 35, 60, T, 1.4, 34)
        if ok and 0 < h: big_hit('focus', h, *V.at((35, 62)), .6)
    return f
DUEL = [(0, GUARD), (.7, dict(GUARD, **LOAD)), (1, dict(GUARD, **PUNCH), 1), (1.35, dict(GUARD, **PUNCH)), (1.7, dict(GUARD, **CHAMB)), (2, dict(GUARD, **KICK), 1), (2.35, dict(GUARD, **KICK)), (2.52, dict(GUARD, **CHAMB)), (2.78, dict(GUARD, **COIL)), (3, dict(GUARD, **LOW), 1), (3.2, dict(GUARD, **LOW)), (3.4, dict(GUARD, **COIL)), (3.6, dict(GUARD, **LOAD)), (3.75, dict(GUARD, **LOAD)), (4, dict(GUARD, **RISE_), 1), (4.4, dict(GUARD, **RISE_)), (5, GUARD)]
def duel(c, u, q, T):   # he fights an old man who never puts his cup down
    B2 = 2 * BT; t = q / B2; V = View(-2, 9, 1.42); cell(c, V, T, 1., 1400); n = [1, 2, 3, 4]; hits = [(-20 + 41, 60), (-20 + 55, 62), (-20 + 59, 6), (-20 + 32, 95)]; h = max([pulse(t, a, 1., 5., .06) for a in n]); shake(2.4 * h); i = min(3, max(0, int(t + .35) - 1)); f = v2(*hits[i]) + (9, 3 if i != 2 else 6)
    for b, a in ((.16, .16), (.09, .30)): man(c, V, 'kaen', -20, 1, dict(seq(DUEL, max(0, t - b)), mood='rage'), T, 0, WARM, 0, alpha=a)
    j = min(3, i + 1); w = ease((t - (i + 1) - .3) / .35) if i < 3 else 0; f = f * (1 - w) + (v2(*hits[j]) + (9, 3 if j != 2 else 6)) * w; kg(c, V, T, near=tuple(f - (KX, 0) + (3, 0)), far=(-66, 96), holdf=lambda p, h_: cup(p, h_[0] - 9, h_[1] + 1, 1.1), lid=.55, look=(-.9, -.1), brow=.4, smile=.9, tone=WARM, x=KX, u=(-1, .1), grip=0)
    man(c, V, 'kaen', -20, 1, dict(seq(DUEL, t), mood='strain' if t % 1 > .8 or t % 1 < .2 else 'focus', wind=.7, look=(.8, .3), cuff=1), T, 0, WARM, .45, -.4)
    with big(c) as p: [(FX.star(p, *V.at(a), 20, (t - k_) * B2 / .16, seed=k_), FX.ring(p, *V.at(a), 46, (t - k_) * B2 / .3, 1., FX.STAR)) for a, k_ in zip(hits, n) if 0 < (t - k_) * B2 < .3]
def forms(c, u, q, T):   # years of it. Slower and slower, until nothing moves but him
    V = View(0, 8, 1.75); cell(c, V, T, .9, 2600); t = 5.0 * ease(u) * .98
    for b, a in ((.55, .10), (.40, .16), (.26, .24), (.13, .36)): man(c, V, 'kaen', -6 - 60 * b, 1, dict(seq(DUEL, max(0, t - b)), mood='calm'), T, 0, WARM, 0, alpha=a)
    man(c, V, 'kaen', 0, 1, dict(seq(DUEL, t), mood='calm', blink=1, wind=.2, cuff=1), T, 0, WARM, .45, -.4)
def drop(c, u, q, T):   # the fist stops against it. The drop sits down on his hand
    t = 4 * BT; h = q - t; e = ease((q - 1.) / 3.); V = aim(lerp(10, 26, e), lerp(56, 62, e), lerp(2.6, 6.4, e), 135); cell(c, V, T, .8, 0); p_ = seq([(0, GUARD), (t - .15, dict(GUARD, **LOAD)), (t, dict(GUARD, **PUNCH), 1), (t + 9, dict(GUARD, **PUNCH))], q)
    man(c, V, 'kaen', -14, 1, dict(p_, mood='calm', blink=0, wind=.5 * np.exp(-max(0, h) * 3) * (h > -.1), look=(.8, 0), cuff=1), T, 0, WARM, .45, -.4); X, Y = v2(-14, 0) + F2.grip(dict(GUARD, **PUNCH)) + (6.2, .4)
    with world(c, V) as p: drip(p, X, Y + 340 * max(0, -h) ** 2, 2.2, .35 * np.exp(-max(0, h) * 5) * np.sin(h * 40) if h > 0 else 0.)
    if h > 0: big_hit('focus', h, *V.at((X, Y)), .7)
def quiet(c, u, q, T):   # he pours. Not a sound
    V = View(12, 12, 1.18 + .05 * u); cell(c, V, T, 1., 4600); g = ease(q / .7); r = 24 * ease((q - .6) / .5); a = ease((q - 1.9) / .7)
    man(c, V, 'kaen', DX, 1, dict(KNEEL, nh=(lerp(14, 27, g), lerp(27, 40, g)), lean=6 + 4 * g, mood='calm' if a < .5 else 'smile', look=(.6, -.5) if a < .5 else (.7, .4), wind=.05, cuff=1), T, 0, CELL_MAN, .45, -.4)
    kg(c, V, T, near=(-30, 30), far=(-52, 24), lid=.2 + .6 * a, look=(-.8, -.5), brow=.6 + .7 * a, smile=.4 + a, tilt=4 * a, tone=WARM)
    with world(c, V) as p: tea(p, T, 1); gx = v2(DX + 28, 41); c.save(); c.translate(2 * float(gx[0]), 0); c.scale(-1, 1); kettle(p, gx[0], gx[1] - 4, .8, r); c.restore(); tp = spout((gx[0] + 3, gx[1]), r, .8); r > 14 and p.stroke([(2 * gx[0] - tp[0], tp[1]), (TX - 14, 25)], .9, (200, 130, 70)); steam(p, TX - 14, 27, T)
    with big(c) as p: bokeh(p, T, 0, (255, 190, 110), 26, .7)
# ---- 4 the last cup
def thin(p, V, T, a, x=KX): [p.dot(X, Y, .6 + 1.3 * k, (236, 220, 214), a * (1 - v)) for g, b, k in np.random.default_rng(9).uniform(0, 1, (70, 3)) for v in [(T * (.18 + .2 * k) + g) % 1] for X, Y in [V.at((x - 60 + 130 * b + 10 * np.sin(T + 9 * g), 20 + 150 * g + 70 * v))]]
def set_(p, cushion=0.):   # the same things in every shot of the last cup, behind him: the teapot, and under him a red cushion. cushion = how much of him lies on it
    kettle(p, TX + 2, 40, 1., 0); q_ = p.path([(KX - 44, 0), (KX - 48, 7), (KX - 30, 12), (KX + 24, 12), (KX + 44, 7), (KX + 42, 0)], 1); p.part(q_, ((40, 14, 24), (92, 30, 44), (146, 54, 60), (214, 120, 100)), 4, 1.2); p.stroke([(KX - 30, 9), (KX, 7.4), (KX + 28, 9)], .8, (60, 18, 30)); h = 4.4 * cushion; h > .2 and p.part(p.path([(KX - 24, 11), (KX - 8, 11 + h), (KX + 12, 10.6 + h), (KX + 24, 11)], 1), ASH, 1.6, .5, .5)
def last(c, u, q, T):   # he is thin as smoke. He pushes it over: it has a crack. Close, on the cup and who it is for
    V = aim(-12, 36, 2.75 + .15 * ease(u), 140); cell(c, V, T, .9, 5200); f = ease((q - 1.0) / 1.3); x = lerp(TX + 6, TX - 14, f); man(c, V, 'kaen', DX, 1, dict(KNEEL, mood='worry', look=(.7, .3) if q < 1.4 else (.6, -.5), wind=.05, cuff=1, blink=blink(T, 5)), T, 0, CELL_MAN, .45, -.4)
    with world(c, V) as p: set_(p)
    kg(c, V, T, near=(x - KX + 14, 25), far=(-36, 24), lid=.55, look=(-.8, -.3), brow=1., smile=.6, tilt=5, lean=6, tone=PALE, alpha=.74, sh=.15, u=(-1, -.1))
    with world(c, V) as p: table(p, TX); candle(p, TX + 18, 17, T, .8); cup(p, x, 17, 1.05, 1, 1); steam(p, x, 26, T, .6)
    with big(c) as p: thin(p, V, T, .8); bokeh(p, T, 0, (255, 190, 110), 22, .6)
def bye1(c, u, q, T):
    t = lev(29, T); V = aim(46, 134, 2.4 + .2 * u, 122); cell(c, V, T, .8); kg(c, V, T, near=(-28, 28), far=(-50, 24), lid=.62, look=(-.9, -.1), brow=1.2, talk=t * .8, smile=.5, tilt=4 + 2 * np.sin(T * .8), tone=PALE, alpha=.80 - .10 * u, sh=0)
    with big(c) as p: thin(p, V, T, 1.); bokeh(p, T, 0, (255, 190, 110), 22, .6)
def bye2(c, u, q, T):   # the same words, but past Dain, who hears them
    t = lev(30, T); V = aim(18, 120, 1.9 + .1 * u, 122); cell(c, V, T, .8); kg(c, V, T, near=(-28, 28), far=(-50, 24), lid=.7, look=(-.9, -.4), brow=1.2, talk=t * .8, smile=1.1, tilt=4 + 2 * np.sin(T * .8), tone=PALE, alpha=.74 - .10 * u, sh=0)
    with big(c) as p: thin(p, V, T, 1.); bokeh(p, T, 0, (255, 190, 110), 22, .6)
    man(c, aim(-7, 54, 3.3 + .1 * u, 186), 'kaen', -47, 1, dict(KNEEL, head=-8, mood='sad', look=(.8, .9), wind=.05, cuff=1, blink=blink(T, 5)), T, 0, CELL_MAN, 0)
def grains(c, V, q):   # each grain leaves when the line has reached it
    with big(c) as p:
        for a, b, k in np.random.default_rng(14).uniform(0, 1, (260, 3)):
            h0 = 215 * b; t0 = 1.3 + 2.6 * float(np.interp((250 - h0) / 280, [0, 1], [.12, .9])); s = q - t0
            if 0 < s < 3: wd = 42 if h0 > 130 else 78; x, yy = V.at((KX - 26 - wd + 2 * wd * a - 40 * s * (.4 + k) + 7 * np.sin(4 * s + 9 * a), h0 + 34 * s * (.3 + k))); p.dot(x, yy, (.8 + 1.7 * k) * max(0, 1 - s / 3), (238, 224, 216) if k < .7 else (255, 206, 120), .95)
REACH = dict(KNEEL, nh=(34, 25), fh=(33, 23), lean=24, head=9)   # both hands at the cup on the table
def ash_(c, u, q, T):   # a big hand on his hair, and then nobody. Dain reaches for the cup
    V = View(6, 10, 1.24); cell(c, V, T, .75, 5200); w = ease((q - 1.3) / 2.6); y = lerp(250, -30, w)   # above this line he is already gone
    man(c, V, 'kaen', DX, 1, dict(seq([(0, dict(KNEEL, lean=8, head=8)), (3.9, dict(KNEEL, lean=8, head=8)), (4.95, REACH)], q), mood='sad' if q < 1.2 else 'hurt', look=(.7, .5 if q < 3.9 else -.6), wind=.05 + .15 * w, cuff=1), T, 0, CELL_MAN, .45, -.4)
    with world(c, V) as p: set_(p, ease((q - 3.) / 1.))
    X0_, Y_ = V.at((KX, y)); c.save(); P0 = [(-20, 290), (500, 290)] + [(x, Y_ + 7 * np.sin(x * .09 + T * 3) + 4 * np.sin(x * .31)) for x in range(500, -21, -10)]; q_ = skia.Path(); q_.addPoly([skia.Point(float(a) * 4, float(b) * 4) for a, b in P0], True); c.clipPath(q_, True); kg(c, V, T, near=(-84, 84), far=(-50, 24), lid=.3, look=(-.9, -.3), brow=1.2, smile=1., tilt=7, lean=12, tone=PALE, alpha=.72, sh=0, x=KX - 26, u=(-1, -.35), grip=0); c.restore()
    with world(c, V) as p: kettle(p, TX + 2, 40, 1., 0); table(p, TX); candle(p, TX + 18, 17, T, .8, -3 * w); cup(p, TX - 14, 17, 1.05, 1, 1)
    grains(c, V, q)
def alone(c, u, q, T):   # DAIN (telling): They sent me down there to kill him. The picture runs on from the one before: he takes the cup to him
    e = ease(u); V = View(6 + 10 * e, 10 + 4 * e, 1.24 - .05 * e); cell(c, V, T, .75 - .05 * e, 5200); h = ease((q - .1) / .9); D_K = seq([(0, REACH), (1, dict(KNEEL, nh=(17, 34), fh=(20, 33), lean=9, head=13))], h); man(c, V, 'kaen', DX, 1, dict(D_K, mood='sad', look=(.4, -1), wind=.04, cuff=1, blink=blink(T, 5)), T, 0, CELL_MAN, .45, -.4)
    with world(c, V) as p: set_(p, 1.); table(p, TX); candle(p, TX + 18, 17, T, .8, -3 * (1 - h)); g = v2(DX, 0) + F2.grip(D_K); k = ease(h / .3); cup(p, *(v2(TX - 14, 17) * (1 - k) + (g + (3.4, -1)) * k), lerp(1.05, .95, k), 1, 1)
    grains(c, V, q + n_('ash'))
    with big(c) as p: bokeh(p, T, 0, (255, 190, 110), 22, .6 * e)
def friend(c, u, q, T):   # He was the best friend I ever had
    V = View(40, 0, 2.2)
    with soft(c, 9): cell(c, V, T, .9)
    e = q > .9; face(c, 'dain', 4, 8 - 4 * u, 1.02 + .05 * u, DIM(.18, .42, (8, 8, 30)), (255, 190, 110), lid=.5 if not e else .62, look=-3 if not e else 0, mouth=0 if q < n_('friend') - 1.9 else 3, brow=1.1 if q < n_('friend') - 1.7 else .8)
def three(c, u, q, T):   # DAIN (telling): And I had three old friends
    V = aim(-140, 80, 1.9 + .25 * ease(u), 138); cell(c, V, T, .45, 5200, lamp=(340, 170), hot=.9 * ease((q - .6) / 1.2)); man(c, V, 'kaen', -88, -1, dict(P(), hip=(0, 45), nh=(lerp(12, 34, ease((q - .3) / .7)), lerp(42, 84, ease((q - .3) / .7))), fh=(-6, 42), lean=5, prop=None, cuff=1, mood='cold', look=(.8, .4), wind=.1), T, 0, WARM, .45, .4)
def cold(c, u, q, T):   # left to visit
    c.clear(C4((4, 5, 11)))
    with big(c) as p: p.glow(240, 200, 230, (255, 120, 40), .30)
    face(c, 'dain', 0, 4 - 4 * u, 1.10 + .07 * u, DIM(.42, .60, (4, 5, 16)), (255, 170, 80), mend=1., **(dict(lid=0., brow=0., mouth=0) if q < .16 else dict(lid=.5, brow=-1.2, mouth=0, power=1.))); POST['dim'] = float(np.clip((n_('cold') - q) / .6, 0, 1))
KNOCK = 2.65; N8 = 4 * BT
SHOTS2 = [('doors', 4.2, doors), ('meet', 4.6, meet), ('pour', 2.7, pour), ('count', d_(18) + 1.0, count), ('party', 1.9, party), ('stand', d_(36) + 1.7, stand), ('pity', d_(19) + 1.5, pity), ('knows', 1.9, knows), ('circle', 2.9, circle), ('ask', d_(20) + .8, ask), ('beg', d_(37) + 1.5, beg), ('lock', d_(21) + .8, lock), ('why', d_(22) + 1.6, why), ('bitter', d_(23) + .9, bitter), ('memory', d_(38) + 1.2, memory), ('thanks', d_(39) + 1.0, thanks), ('pinned', 1.65, pinned), ('held', 1.7, held), ('shut', 2.3, shut),
          ('scream', d_(40) + 1.7, scream), ('lift', 4.2, lift), ('deep', 5.2, deep), ('prison', d_(25) * .62 + .9, prison), ('loud', d_(26) + .9, loud), ('sky', d_(41) + 1.6, sky), ('sugar', d_(27) + 3.0, sugar), ('names', d_(42) + 1.3, names_),
          ('wake', 8 * BT, wake), ('wrong', 8 * BT, wrong), ('lesson', BT * round((d_(28) + 1.7) / BT), lesson), ('m10', 4 * BT, marks(2, 10, 5.2, 4.8)), ('dust0', 6 * BT, stomp(0)), ('kick0', 6 * BT, kick(0)), ('m100', 4 * BT, marks(10, 260, 4.2, 2.2)), ('duel', 10 * BT, duel), ('m999', 8 * BT, marks(260, 5200, 2.2, .86)), ('forms', 12 * BT, forms), ('drop', 12 * BT, drop), ('dust1', 6 * BT, stomp(1)), ('kick1', 9 * BT, kick(1)), ('quiet', 4.0, quiet),
          ('last', 3.6, last), ('bye1', d_(29) + .7, bye1), ('bye2', d_(30) + .8, bye2), ('ash', 5.0, ash_), ('alone', d_(31) * .55 + 1.4, alone), ('friend', d_(31) * .45 + 1.2, friend), ('three', WORD[43] + .5, three), ('cold', d_(43) - WORD[43] + 1.9, cold)]
NM = [s[0] for s in SHOTS2]; T0_ = np.cumsum([0] + [s[1] for s in SHOTS2]); LEN2 = float(T0_[-1]); st2 = lambda n: float(T0_[NM.index(n)]); n_ = lambda n: SHOTS2[NM.index(n)][1]
SAY2 = [(st2('count') + .35, 18), (st2('stand') + 1.0, 36), (st2('pity') + .55, 19), (st2('ask') + .25, 20), (st2('beg') + .3, 37), (st2('lock') + .3, 21), (st2('why') + .7, 22), (st2('bitter') + .3, 23), (st2('memory') + .3, 38), (st2('thanks') + .55, 39), (st2('held') + .55, 24), (st2('scream') + 1.0, 40), (st2('prison') - d_(25) * .38 + .3, 25), (st2('loud') + .35, 26), (st2('sky') + .6, 41), (st2('sugar') + 1.7, 27), (st2('names') + .3, 42), (st2('lesson') + .5, 28), (st2('bye1') + .25, 29), (st2('bye2') + .2, 30), (st2('alone') + 1.0, 31), (st2('three') + .5, 43)]; AT = {i: t for t, i in SAY2}
TUNE7 = {}   # (line, part) -> second it begins; filled by jubilee, stands and after
INK2 = dict(nar=(255, 255, 255), seris=(224, 200, 255), dain=(150, 200, 255), aldric=(255, 224, 120), king=(236, 190, 150), mirelle=(190, 226, 255))
def final2(T):
    i = min(len(SHOTS2) - 1, int(np.searchsorted(T0_, T + 1e-6, 'right') - 1)); q = T - T0_[i]; o = OA.shot(SHOTS2[i][2], q, SHOTS2[i][1], T, T, i)
    for t, j in SAY2:
        if t <= T < t + d_(j) + .25:
            P_ = LINE[j]['text'].split('|'); n = np.cumsum([len(p) for p in P_]) / sum(map(len, P_)); n = [TUNE7.get((j, k + 1), x * d_(j)) for k, x in enumerate(n[:-1])]; s = P_[int(np.searchsorted(n, T - t, 'right'))].strip(); S = AN.surface(); c = S.getCanvas(); c.drawImage(skia.Image.fromarray(np.dstack([o, np.full(o.shape[:2], 255, np.uint8)]), colorType=skia.kRGBA_8888_ColorType), 0, 0); text(c, s, 'AlegreyaSans-ExtraBold.ttf', 62, 960, 1030, INK2[LINE[j]['who']], (8, 8, 22), 13); o = np.asarray(S.toarray())[..., 2::-1].copy()
    return o
def check2(): bad = [(a, b) for (t, a), (u, b) in zip(SAY2, SAY2[1:]) if t + d_(a) > u - .1]; print('ok' if not bad else ('voices overlap', bad), round(LEN2, 2), 's'); print([(n, round(float(t), 2)) for n, t in zip(NM, T0_)]); return bool(bad)
if __name__ == '__main__':
    k, A_ = sys.argv[1], sys.argv[2:]
    if k == 'check': sys.exit(check2())
    if k == 'still': Image.fromarray(final2(float(A_[0]))).save(A_[1])
    if k == 'sheet':   # three pictures of every shot named
        W = A_[1:] or NM; o = Image.new('RGB', (1920, 360 * len(W))); [o.paste(Image.fromarray(final2(st2(n) + n_(n) * u)).resize((640, 360), Image.LANCZOS), (640 * j, 360 * i)) for i, n in enumerate(W) for j, u in enumerate((.12, .55, .92))]; o.save(A_[0])
    if k == 'part': OA.LEN, OA.final = LEN2, final2; OA.part(int(A_[0]), A_[1], int(A_[2]) if len(A_) > 2 else 4)
    if k == 'mix': import part2_score; part2_score.mix(A_[0], sys.modules['__main__'])
