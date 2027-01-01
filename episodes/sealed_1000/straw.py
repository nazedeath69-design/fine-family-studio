# "One straw", the start of part 5 of SCRIPT_3.md at 9:10: the spring contest. Gao's sword breaks on one straw of the broom, everybody cheers for Gao, Pim counts the pieces, and on the roof somebody counts, too.
#   Shots for part 5, made like luck.py: f(c, u, q, T), SHOTS_, SAY_, CUES_. python3 straw.py = the self-check (it needs the length of every line, see part4_anime.py)
#   The ring, world x: chalk 150 to each side, Dain comes in from the left, Gao from the right. Bo, Tik and Tok stand on the right, Pim on the left.
import contextlib
import temple as TE
from luck import sq, STAND, FISTS
from seasons import *
EVE = TE._yard(TE._day("('1c1c58', '5c3c84', 'd0707c', 'ffbc88')", ('(250, 160, 146)', '(160, 88, 128)'), ("'4c4074'", "'342e5c'"), "('8c84a8', 'b4a4bc', '8c7cac', '4c4078')", '4c2c5c a46c9c dca4c0 fcdce4', '(110, 92, 150)', 20, 0, sun='(255, 214, 160)', lit=1))   # the spring yard in the evening: blossom on the roof, no ice
LATE = (((255, 180, 130), .14), ((90, 50, 120), .26), ((20, 18, 70), .50)); FLAGS = ('red', 'must', 'teal', 'cream', 'plum')
AN.MOOD.update(tired=(.52, -.30, .1, 'line'), ow=(.86, -.75, .9, 'o'), hush=(1.25, -.35, 1.6, 'small'))
# ---- Gao's sword: broad, wider towards the tip, a cloud for a guard, a red tassel. x = up the blade from his fist, its edge looks to -y. It always breaks along the same lines
BLADE = [(7, 2.6), (30, 3.4), (48, 5.2), (57, 5.6), (64, -1.6), (54, -5.2), (38, -4.4), (22, -3.2), (7, -2.6)]; BREAK = (6., 21., 31., 42., 52., 66.)
JAG = [[(x + a * (0 < i < 5), y) for y, a in zip((9, 4.4, 2.4, .4, -1.8, -3.8, -9), np.random.default_rng(i + 3).uniform(-2.6, 2.6, 7))] for i, x in enumerate(BREAK)]
def bit(p, i, j=None):   # the blade between two breaks; i..j = more than one piece
    q = skia.Op(p.path(BLADE, 0), p.path(JAG[i] + JAG[i + 1 if j is None else j][::-1], 0), skia.PathOp.kIntersect_PathOp); p.part(q, 'steel', 0, 0); p.clip(q); p.fill(p.path([(0, .4), (50, .9), (70, -1.6), (60, -9), (0, -9)], 0), M['steel'][1]); p.stroke([(7, -1.9), (24, -2.4), (39, -3.5), (54, -4.3), (63, -1.4)], 1.1, (255, 255, 255)); p.stroke([(9, .9), (50, 1.7)], .8, M['sky2'][1])
    [p.stroke([(x, 1.), (x + 1.8, 2.8), (x + 3.4, 1.2)], .45, M['gold'][2]) for x in range(11, 50, 6)]; p.c.restore(); p.stroke(q, .7, M['steel'][0])
def sword(p, t=0., w=0., cut=0, ang=0.):   # cut: only the first piece is left in his hand. ang: so that the tassel knows where down is
    s_ = 2.2 * np.sin(t * 6) - 5 * w; p.c.save(); p.c.translate(-9, 0); p.c.rotate(float(-ang)); p.c.translate(9, 0); p.stroke([(-9, 0), (-13, -4 + .4 * s_), (-15 + .3 * s_, -10)], .8, M['red'][1]); p.part(p.path([(-13.4 + .3 * s_, -9), (-16.6 + .3 * s_, -9), (-18 + s_, -18), (-13 + s_, -18.6)]), 'red', .9, .5); p.c.restore()
    bit(p, 0, 1 if cut else 5); p.part(p.tube([(-8, 0), (5, 0)], (1.5, 1.6)), 'sky2', .9, .4); [p.stroke([(x, -1.4), (x + 1.4, 1.4)], .5, M['cream'][2]) for x in (-6, -3, 0, 3)]; p.part(p.path([v2(-9.4, 0) + A(a) * 2.5 for a in range(0, 360, 45)], 1), 'gold', .9, .5)
    p.part(p.path([(5, -7), (8.6, -6), (7.6, -3), (8.8, 0), (7.6, 3), (8.6, 6), (5, 7), (3.8, 3.4), (4.8, 0), (3.8, -3.4)], 1), 'gold', 1.2, .6)
# ---- the pieces: where each one leaves from, how it flies, where it stays. (x, z) at the end; sticks = point down in the ground
FLY = (dict(x=(-18, 28), h=78, v=205, r=(170, -540), z=-20, stick=0), dict(x=(-28, -122), h=80, v=250, r=(170, 620), z=16, stick=0), dict(x=(-38, 124), h=82, v=300, r=(170, -444), z=14, stick=1), dict(x=(-47, -26), h=83, v=265, r=(170, 640), z=-26, stick=0))
def pieces(c, V, t, near):   # t = seconds since it broke; near: the ones in front of the people, or the ones behind them
    for i, f in enumerate(FLY, 1):
        if (f['z'] < 0) != near: continue
        G = 560.; end = (f['v'] + np.sqrt(f['v'] ** 2 + 2 * G * (f['h'] - 2))) / G; k = min(1., t / end); s = min(t, end); y = max(8. if f['stick'] and k == 1 else 1.6, f['h'] + f['v'] * s - G * s * s / 2); m = (BREAK[i] + BREAK[i + 1]) / 2
        a = f['r'][0] + (f['r'][1] - f['r'][0]) * k; a = (-84 + 7 * np.sin(38 * (t - end)) * np.exp(-6 * (t - end)) if f['stick'] else round(f['r'][1] / 180) * 180 + 4) if k == 1 else a
        with world(c, V, lerp(*f['x'], k), f['z'] * min(1, 2.4 * k)) as p:
            k == 1 and p.fill(p.path([(8 * np.cos(w) + 2, .4 + 1.5 * np.sin(w)) for w in np.linspace(0, 6.28, 14)[:-1]], 1), (50, 40, 70), .3); c.translate(0, float(y)); c.rotate(float(a)); not f['stick'] and k == 1 and c.scale(1, .5); c.translate(float(-m), 0); bit(p, i)
        if 0 < t - end < .4:
            with big(c) as p: FX.puffs(p, *V.at((f['x'][1], 1), f['z']), 13 * V.s, (t - end) / .4, 6, i, 0, .3, DUST_, size=.24, flat=.35)
DUST_ = tuple(hx(z) for z in '5c5a44 a49c78 d8d0a4 fbf6d8'.split())
# ---- the ring and the people round it
ZR = lambda a: 4 + 46 * np.sin(a)
def ring_(c, V, T, tone=SPRING_):   # chalk on the grass, a rope behind it, flags
    with big(c) as p:
        for r, col, al in ((1.012, (120, 122, 96), .5), (1., (255, 252, 240), .95)): P_ = [V.at((150 * r * np.cos(a), 0), ZR(a) * r) for a in np.linspace(0, 2 * np.pi, 61)]; [p.stroke(P_[i:i + 4], (2.2 + .5 * (i % 2)) * V.s, col, al, 0) for i in range(0, 60, 3)]
        A_ = np.linspace(.30, np.pi - .55, 8); top = [V.at((158 * np.cos(a), 22), ZR(a) + 4) for a in A_]
        for a, b in zip(top, top[1:]): m = (a[0] + b[0]) / 2, max(a[1], b[1]) + 3.4 * V.s; p.stroke([a, m, b], 2.3 * V.s, M['wood'][0]); p.stroke([a, m, b], 1.4 * V.s, M['red'][2])
        for a, t in zip(A_, top): b = V.at((158 * np.cos(a), 0), ZR(a) + 4); p.stroke([b, (t[0], t[1] - 3 * V.s)], 4.4 * V.s, M['wood'][0]); p.stroke([b, (t[0], t[1] - 3 * V.s)], 3. * V.s, M['wood'][2]); p.dot(t[0], t[1] - 3 * V.s, 2.6 * V.s, M['gold'][2])
def flags(c, V, T):   # two poles, a string of small flags
    with world(c, V, 0, 84) as p:
        w = lambda i: np.sin(T * 2.6 + i * .9); X = np.linspace(-262, 262, 27); Y = 116 + 26 * (X / 262) ** 2
        for x, col in ((-264, 'red'), (264, 'teal')): p.part(p.tube([(x, 0), (x, 160)], (2.4, 1.8)), 'wood', 1.6, .6); p.dot(x, 162, 3.6, M['gold'][2]); s = 1 if x < 0 else -1; e = [(x + s * (4 + 26 * k), 3 * np.sin(T * 3 - 4 * k) * k) for k in np.linspace(0, 1, 5)]; q = p.path([(a, 156 + b) for a, b in e] + [(a, 112 + b + 5 * (i % 2)) for i, (a, b) in enumerate(e[::-1])], 0); p.part(q, col, 3, 1); p.dot(x + s * 17, 136, 6.4, M['cream'][2]); p.dot(x + s * 17, 136, 3.8, M['gold'][2])
        p.stroke(list(zip(X, Y)), 1., M['wood'][0], 1, 0); [p.part(p.path([(a, y + .4), (a + 14, y + .2), (a + 7 + 2.4 * w(i), y - 15 + abs(w(i)))]), FLAGS[i % 5], 1.4, .5) for i, (a, y) in enumerate(zip(X[:-1] + 3, Y[:-1]))]
SPOT = [(w, x, 66 + 7 * (i % 3)) for i, (w, x) in enumerate(zip(('baker', 'girl', 'clerk', 'gran', 'mason', 'lass', 'weaver', 'miller', 'lad', 'dyer', 'clerk', 'girl', 'mason', 'weaver', 'lass', 'baker', 'miller', 'lad'), np.arange(-250, 262, 30)))]
CREW5 = (('pim', -140., 42.), ('tok', 232., 46.), ('tik', 205., 40.), ('bo', 174., 34.))
CHEER, WATCH, HUSH = ('up', 'clap', 'wave', 'hats', 'point'), ('hear', 'clap', 'talk', 'hear', 'point'), ('hear',)
def folk5(c, V, T, do=WATCH, fx=0., tone=SPRING_, **k):   # always the same people in the same places. fx = where they look
    if do is HUSH: k = dict(mood='hush') | k
    for i, (w, x, z) in enumerate(SPOT): n = do[(i * 2 + i // 5) % len(do)]; hop = 3.4 * max(0, np.sin(T * 6.4 + 2.1 * i)) * (do is CHEER) * (w not in ('gran', 'dyer')); SR.body(c, View(V.cx, V.cy + hop * kz(z), V.s) if hop else V, T, w, x, z, 1 if fx > x else -1, n, tone, .28, i=i, **k)
def crew(c, V, T, w, d, K, q, z=0., tone=SPRING_, **k): p = sq(K, q) if isinstance(K, list) else dict(K); x = p.pop('x'); p = {**dict(blink=blink(T, len(w) * 3 + ord(w[0]))), **p, **k}; who(c, V, w, x, d, p, T, z, tone)
def dain_(c, V, T, x, d, p, z=0., tone=SPRING_, **k): man(c, V, 'kaen', x, d, later({**P(), **p, 'mood': 'calm', 'blink': blink(T, 1), **k}, BRM(6), T), T, z, tone)
def armed(K, q, cut=0):
    p = sq(K, q) if isinstance(K, list) else dict(K); p.update(prop=1, hold=lambda P_, t=0., w=0.: sword(P_, t, w, cut, p['ang'])); return p
def place(c, V, T, do=WATCH, fx=0., skip=('bo', 'tok'), mood=None, **k):
    YARD['spring'](c, V, T); cherry(c, V, -330, 96, T); flags(c, V, T); folk5(c, V, T, do, fx, **k); ring_(c, V, T)
    for w, x, z in CREW5:
        if w not in skip: crew(c, V, T, w, 1 if fx > x else -1, dict(STAND, x=x, look=(.7, 0), mood=mood or ('joy' if do is CHEER else 'smile'), **({} if do is not CHEER else dict(nh=(8, 96 + 4 * np.sin(T * 9 + x)), fh=(18, 98 + 4 * np.sin(T * 9 + x + 2))))), 0, z)
IDLE = dict(nh=(14, 50), fh=(9, 38), ang=84, nf=(-9, 0), ff=(9, 0), hip=(0, 45), lean=2)   # the broom beside him like a stick
# ---- the shots
SPIN, STAMP = 1.75, 2.35
def s_yard(c, u, q, T):   # spring. Gao has a new sword, and everybody has to see it
    V = View(-4, 6, .90 + .06 * ease(u)); place(c, V, T, WATCH if q < STAMP else CHEER, 0, ())
    a = 90 - 360 * 2.5 * ease(q / SPIN); h = 6 * np.sin(np.pi * min(1, q / SPIN)); K = [(0, dict(STAND, x=6, nh=(26, 68), fh=(-10, 44), ang=90, mood='smug', nf=(-10, 0), ff=(11, 0))), (SPIN, dict(nh=(28, 72), hip=(1, 44))), (SPIN + .22, dict(hip=(-5, 38), lean=-6, nh=(-6, 72), nf=(-10, 0), ff=(4, 14), mood='angry')), (STAMP, dict(hip=(6, 40), lean=8, nh=(20, 86), fh=(-14, 40), nf=(-12, 0), ff=(20, 0), mood='shout'), 1), (STAMP + .5, dict(hip=(2, 43), lean=0, nh=(12, 92), mood='smug')), (9, {})]
    p = armed(K, q); p['ang'] = a if q < SPIN else sq([(SPIN, dict(ang=-810)), (SPIN + .22, dict(ang=-590)), (STAMP, dict(ang=-634), ), (9, {})], q)['ang']; crew(c, V, T, 'gao', -1, p, q, wind=.2)
    with big(c) as p_:
        if .15 < q < SPIN: g = lambda s, r: V.at((6 - (26 + 2 * s / SPIN + r * np.cos(np.radians(90 - 900 * ease(s / SPIN)))) * 1.07, (68 + 4 * s / SPIN + r * np.sin(np.radians(90 - 900 * ease(s / SPIN)))) * 1.07), 0); S = np.linspace(q, max(0, q - .10), 9); W_ = np.linspace(1, .05, 9); FX.smear(p_, [g(s, 63) for s in S], [g(s, 63 - 26 * w) for s, w in zip(S, W_)], AIR5, .7)
        FX.puffs(p_, *V.at((-16, 1), -4), 26 * V.s, (q - STAMP) / .5, 9, 3, 0, .3, DUST_, size=.2, flat=.35)
    shake(1.8 * np.exp(-max(0, q - STAMP) * 8) * (q >= STAMP)); petals(c, T, 26)
AIR5 = ((96, 130, 170), (170, 206, 236), (226, 240, 250), (255, 255, 255))
ASK = (.35, .95, 1.5)   # who is next? The point of the sword asks one after the other
def s_who(c, u, q, T):   # nobody
    V = aim(136 + 10 * ease(u), 56, 1.62 + .04 * u, 140); place(c, V, T, HUSH, 90, ('bo', 'tik', 'tok'), mood='unsure')
    for (w, x, z), t, m, k in zip(CREW5[:0:-1], ASK, ('worry', 'worry', 'hush'), (dict(nh=(16, 60), fh=(20, 58), head=-4), dict(nh=(10, 54), fh=(16, 56), look=(-.8, .2), head=-6), dict(nh=(6, 42), fh=(-3, 41), look=(-.6, 1), head=-12))):
        crew(c, V, T, w, -1, [(0, dict(STAND, x=x, mood='smile', look=(.8, 0))), (t, {}), (t + .16, dict(k, lean=-11, hip=(-5, 44), mood=m), 1), (9, {})], q, z)
    K = [(0, dict(STAND, x=62, nf=(-12, 0), ff=(13, 0), nh=(30, 62), fh=(-13, 47), ang=24, mood='smug', lean=4, look=(.8, 0)))] + [z for t, a, n in zip(ASK, (4, 9, 15), ((36, 62), (37, 64), (38, 66))) for z in ((t - .16, {}), (t, dict(ang=a, nh=n, lean=9, hip=(3, 43), mood='sneer'), 1), (t + .22, dict(ang=a + 3)))] + [(9, {})]
    crew(c, V, T, 'gao', 1, armed(K, q), q); petals(c, T, 20)
PUSH, STOP = .80, 1.95
def s_push(c, u, q, T):   # and there is somebody who only sweeps here
    V = aim(-148 + 22 * ease((q - PUSH) / 1.3), 52, 1.42, 146); f = q > PUSH; place(c, V, T, WATCH if not f else ('clap', 'hear', 'hats', 'point', 'clap'), -190 if q < PUSH + .3 else -90, ('pim', 'bo', 'tok'), **(dict(mood='laugh') if f else {})); crew(c, V, T, 'pim', 1 if q > PUSH + .5 else -1, dict(STAND, x=-140, mood='smile' if not f else 'worry', look=(.7, .2)), q, 46)
    for w, x, z, t in (('tok', -262, 14, PUSH - .06), ('bo', -246, 2, PUSH)):   # four hands: Tok and Bo, who did not dare it themselves. They stay on that side until the cheering
        p = sq([(0, dict(STAND, mood='smile', look=(.8, 0))), (t - .30, {}), (t - .10, dict(hip=(-4, 42), lean=-3, nh=(12, 60), fh=(16, 58), nf=(-12, 0), ff=(10, 0))), (t, dict(hip=(5, 42), lean=17, nh=(34, 58), fh=(36, 54)), 1), (t + .35, dict(hip=(0, 44), lean=2, nh=(12, 46), fh=(16, 48), mood='laugh')), (9, {})], q); crew(c, V, T, w, 1, {**p, 'x': x}, q, z)
    x = -202 + 112 * (1 - (1 - np.clip((q - PUSH) / (STOP - PUSH), 0, 1)) ** 1.7); s = RE.sweeping(q, T, PUSH - .1)
    if not f: p = {**s, 'mood': 'calm', 'look': (.4, -.7)}
    else:
        p = sq([(PUSH, {**{n: s[n] for n in ('nh', 'fh', 'ang', 'hip', 'lean', 'nf', 'ff')}, 'mood': 'shock', 'look': (.8, 0)}), (PUSH + .12, dict(hip=(7, 42), lean=24, bend=-8, nh=(24, 62), fh=(14, 52), ang=30, head=-14), 1), (PUSH + .6, dict(lean=15, nh=(18, 58), ang=60, fh=(-8, 52), hip=(3, 43))), (STOP + .1, dict(IDLE, bend=0, head=0, mood='unsure')), (STOP + .5, dict(look=(-.7, .1))), (STOP + .62, dict(mood='tired', look=(.8, 0))), (STOP + .85, dict(lean=17, head=9, hip=(-3, 44), look=(.6, -.6), nh=(16, 47))), (STOP + 1.1, dict(IDLE, head=0)), (9, {})], q)
        if q < STOP: w_ = walk((x + 90) / STRIDE - .22, 'kaen'); k = min(1, (q - PUSH) / .1); p.update({n: tuple(lerp(np.array(s[n]), np.array(w_[n]), k)) for n in ('nf', 'ff')})
        elif q < STOP + .15: w_ = walk(-.22, 'kaen'); k = ease((q - STOP) / .15); p.update({n: tuple(lerp(np.array(w_[n]), np.array(IDLE[n]), k)) for n in ('nf', 'ff')})
    dain_(c, V, T, x, 1, {k: v for k, v in p.items() if k not in ('prop', 'mood')}, -4, mood=p['mood'], wind=.1)
    with big(c) as p_: [FX.puffs(p_, *V.at((a, 1), -6), 16 * V.s, (q - t) / .45, 6, i, -.4, .3, DUST_, size=.2, flat=.3) for i, (t, a) in enumerate(((PUSH + .04, -206), (PUSH + .34, -160), (PUSH + .66, -118)))]
    petals(c, T, 22)
RUN, PLANT, BLOW = .72, 1.62, 1.96   # he runs, he plants his foot, the edge arrives
GX_ = 64.; HITG = dict(hip=(6, 42), lean=18, nh=(35, 73), fh=(26, 68), ang=10, nf=(-15, 0), ff=(20, 0), twist=.9, mood='rage', look=(.8, 0)); GUARD5 = dict(IDLE, nh=(18, 44), fh=(8, 36), ang=40, ff=(15, 0), lean=5, hip=(2, 44))
def s_charge(c, u, q, T):   # big and loud. And he turns his broom a little
    V = aim(lerp(48, 10, ease(q / 1.8)), 56, 1.13 + .29 * ease(q / 1.9), 148); place(c, V, T, WATCH, 0, mood='joy')
    x = lerp(150, GX_, np.clip((q - RUN) / (PLANT - RUN), 0, 1) ** 1.25)
    K = [(0, dict(FISTS, nh=(14, 60), fh=(6, 55), ang=76, mood='smug')), (.16, {}), (.58, dict(hip=(-9, 40), lean=-10, nh=(-20, 54), fh=(-10, 50), ang=150, nf=(-17, 0), ff=(13, 0), twist=-.9, mood='rage')), (RUN, dict(hip=(-2, 42), lean=12)), (PLANT - .06, dict(hip=(0, 43), lean=16, nh=(-16, 70), fh=(-6, 66), ang=160, mood='shout')), (PLANT + .06, dict(hip=(5, 42), lean=6, twist=-.2, ff=(22, 0), nf=(-15, 0), mood='rage')), (BLOW - .12, dict(hip=(6, 42), lean=9, nh=(4, 92), fh=(-2, 84), ang=122, twist=.4)), (BLOW, HITG, 1), (9, {})]
    p = armed(K, q)
    if RUN < q < PLANT: w_ = walk(-(x - GX_) / 54 + .02, 'gao'); k = min(1, (q - RUN) / .08, (PLANT - q) / .06); p.update({n: tuple(lerp(np.array(p[n]), np.array(w_[n]) * (1.08, 1.7), k)) for n in ('nf', 'ff')})
    g = sq([(0, dict(IDLE)), (BLOW - .52, {}), (BLOW - .10, GUARD5), (9, {})], q); dain_(c, V, T, -66, 1, g, -2, mood='calm' if q < .6 else 'tired', look=(.8, 0), blink=1.0 < q < 1.12, wind=.1)
    crew(c, V, T, 'gao', -1, {**p, 'x': x}, q, wind=.2 + .5 * (RUN < q < PLANT))
    with big(c) as p_:
        [FX.puffs(p_, *V.at((a, 1), -4), 20 * V.s, (q - t) / .45, 7, i, .5, .3, DUST_, size=.22, flat=.35) for i, (t, a) in enumerate(((RUN + .03, 158), (RUN + .36, 132), (RUN + .62, 104), (PLANT + .04, 40)))]
        if q > BLOW - .15: g_ = lambda s, r: (lambda o: V.at((GX_ - (o['nh'][0] + r * np.cos(np.radians(o['ang']))) * 1.07, (o['nh'][1] + r * np.sin(np.radians(o['ang']))) * 1.07), 0))(sq(K, s)); S = np.linspace(q, max(BLOW - .2, q - .10), 9); FX.smear(p_, [g_(s, 63) for s in S], [g_(s, 63 - 28 * w) for s, w in zip(S, np.linspace(1, .05, 9))], AIR5, .75)
    petals(c, T, 22)
MEET, TENSE, TICK, BURST = .55, 1.25, 1.62, 2.40   # the edge touches the straw, the straw has bent as far as it wants to, the first crack, the end of the sword
PX, PY = 264., 112.
def s_straw(c, u, q, T):   # very close, very slow: one edge, one straw
    V = View(-14, 34, 2.5); b = q - BURST
    with soft(c, 24): YARD['spring'](c, V, T)
    if 0 <= b < .11: c.drawColor(C4((26, 30, 84)))   # the picture of the blow
    dn = lerp(-64, 0, (np.clip(q / MEET, 0, 1)) ** .9) if q < MEET else 24 * (1 - (1 - np.clip((q - MEET) / (TENSE - MEET), 0, 1)) ** 2.4); dn += .7 * np.sin(q * 70) * (TENSE < q < BURST) * (.4 + (q > TICK)); back = 24 * np.exp(-max(0, b) * 5) * np.cos(max(0, b) * 22) if b >= 0 else max(0, dn) if q > MEET else 0.   # how far the straw is pushed down
    X, Y = PX, PY + back; w_ = [(186, 262), (212, 206), (236 - .10 * back, 158 + .3 * back), (X - 5 + .5 * back, Y + 11 - .1 * back), (X + 3 + .75 * back, Y - .5)]
    with big(c) as p:
        0 <= b < .3 and FX.radial(p, PX, PY, T, 50, 70, (255, 226, 150) if b < .11 else (255, 255, 255), .9 * (1 - b / .3))
    OA.upright(c, 186, 250, 6.4, broom, -22, 0, 100, t=T * .4, seals=6, w=.05)
    with big(c) as p: p.fill(p.tube([v2(*z) + (1.4, 1.6) for z in w_], (4.4, 4., 3.4, 2.7, 1.1)), (60, 36, 30), .30); p.part(p.tube(w_, (4.3, 3.8, 3.1, 2.4, .7)), 'hay', 1.3, .7)
    c.save(); c.scale(4, 4); c.translate(PX, PY + (dn if b < 0 else 24)); c.scale(-8.6, -8.6); c.rotate(-7); c.translate(-33.5, 3.95); p = AN.Pen(c, -1, .35)   # his sword: the hand is far outside on the right, its edge looks down
    if b < 0:
        sword(p, T * .4)
        if q > TICK: g = sum(ease((q - TICK - a) / .07) for a in (0, .26, .52)) / 3; cr_ = [(33.5, -3.9), (32.3, -2.6), (34.2, -1.2), (32.6, .3), (34.4, 1.7), (33, 3.7)]; n = max(2, int(round(1 + g * 5))); [(p.stroke(L, .62, M['steel'][0], 1, 0), p.stroke([v2(*z) + (.16, .1) for z in L], .2, (255, 255, 255), 1, 0)) for L in [cr_[:n]] + ([[(34.2, -1.2), (37, -.6), (39.4, -2)], [(32.3, -2.6), (29.6, -1.6), (27.6, -2.4)]] if g > .5 else []) + ([[(32.6, .3), (29.4, 1.4), (26, .6)], [(37, -.6), (40.6, 1.2), (43.4, .6)], [(34.4, 1.7), (37.6, 3.2)]] if g > .9 else [])]
    else:
        for i, (a, o, r) in enumerate(((-.7, .25, 30), (-.45, .9, -70), (.25, 1.25, 60), (.55, 1.05, -85), (1.1, .5, 45))): e = 1 - np.exp(-2.6 * b); m = (BREAK[i] + BREAK[i + 1]) / 2; c.save(); c.translate(float(m + 24 * a * e), float(24 * o * e - (0 if i else 0))); c.rotate(float(r * e)); c.translate(float(-m), 0); bit(p, i); c.restore()
    c.restore()
    with big(c) as p:
        if MEET < q < MEET + .3: FX.sparks(p, PX, PY + dn, 16, (q - MEET) / .3, 6, 2, ang=-60, spread=60)
        if q > TICK and b < 0: [FX.sparks(p, PX, PY + dn - 26 * i, 15, (q - TICK - a) / .22, 7, i + 3) for i, a in enumerate((0, .26, .52))]
        if b >= 0:
            FX.star(p, PX, PY + 4, 78, b / .20, seed=4, n=13); FX.sparks(p, PX, PY, 150, b / .7, 26, 5)
            for f, h, k in np.random.default_rng(8).uniform(0, 1, (20, 3)): r = (30 + 190 * h) * (1 - np.exp(-3 * b)); x, y = PX + r * np.cos(6.28 * f), PY + .8 * r * np.sin(6.28 * f) + 40 * b * b; p.part(p.path([v2(x, y) + A(120 * j + 200 * b * (k - .5) + 90 * f) * (2 + 4 * k) for j in range(3)]), 'steel', .5, .3)
    shake(3.2 * np.exp(-max(0, b) * 6) * (b >= 0)); petals(c, T * .3, 9)
def recoil(q):   # from the blow on: it runs back up his arms and through him
    s = np.sin(q * 62) * np.exp(-q * 2.6); K = [(0, dict(HITG, x=GX_, mood='shock')), (.09, dict(hip=(2, 43), nf=(-14, 3), lean=2, nh=(30, 84), fh=(20, 78), ang=58, head=-10, twist=.2), 1), (.24, dict(x=GX_ + 7, hip=(-7, 41), lean=-19, nh=(12, 92), fh=(4, 86), ang=102, nf=(-12, 9), ff=(13, 0))), (.40, dict(x=GX_ + 14, hip=(-7, 43), lean=-14, nf=(-19, 0), ff=(6, 0), nh=(14, 80))), (.62, dict(x=GX_ + 18, hip=(-4, 42), lean=-6, nf=(-19, 0), ff=(2, 0), nh=(18, 66), fh=(10, 58), ang=84)), (1.1, dict(hip=(0, 44), lean=2, head=5, nh=(20, 61), fh=(13, 55), ang=80, look=(.5, .1))), (9, {})]
    p = sq(K, q); p['nh'] = (p['nh'][0] + 2.2 * s, p['nh'][1] + 2.8 * s); p['fh'] = (p['fh'][0] - 2.2 * s, p['fh'][1] + 2.4 * s); p['head'] = p.get('head', 0) + 4 * s; return p
def s_break(c, u, q, T):   # fast again
    V = aim(6 + 6 * ease(u), 56, 1.42 - .06 * ease(u), 150); place(c, V, T, HUSH, 0, mood='hush'); pieces(c, V, q + .03, False)
    dain_(c, V, T, -66, 1, sq([(0, dict(GUARD5)), (.10, dict(ang=37, nh=(17, 43)), 1), (.35, dict(GUARD5)), (.8, {}), (1.3, IDLE), (9, {})], q), -2, mood='tired', look=(.8, 0), blink=.04 < q < .16, wind=.1 + .5 * np.exp(-q * 4)); crew(c, V, T, 'gao', -1, armed(recoil(q), q, 1), q, wind=.2 + .7 * np.exp(-q * 4)); pieces(c, V, q + .03, True)
    with big(c) as p: X, Y = V.at((-22, 82), -3); FX.star(p, X, Y, 24 * V.s, q / .16, seed=6); FX.sparks(p, X, Y, 62 * V.s, q / .5, 18, 4); FX.puffs(p, *V.at((GX_ + 30, 1), -4), 24 * V.s, (q - .36) / .45, 7, 3, .5, .3, DUST_, size=.22, flat=.35)
    shake(3.4 * np.exp(-q * 7)); petals(c, T, 22)
def s_still(c, u, q, T):   # nobody says anything. He looks at his broom, at him, at all of them
    V = aim(6, 52, 1.56 + .08 * ease(u), 146); place(c, V, T * .25, HUSH, 0, mood='hush'); pieces(c, V, 9, False)
    p = sq([(0, dict(IDLE, look=(.7, 1), head=-8, mood='worry')), (.75, {}), (.90, dict(look=(.9, 0), head=0, mood='oops')), (1.6, {}), (1.78, dict(look=(-.9, .1), head=-3, mood='unsure')), (9, {})], q); m = p.pop('mood'); dain_(c, V, T, -66, 1, p, -2, mood=m, blink=.80 < q < .90 or 1.66 < q < 1.76, wind=.05)
    crew(c, V, T, 'gao', -1, armed({**recoil(1.2 + q), 'mood': 'shock' if q < 1.2 else 'hush', 'look': (.4, .2)}, q, 1), q); pieces(c, V, 9, True); petals(c, T, 16)
DOWN5, OW = 1.55, 1.75
def s_ow(c, u, q, T):   # DAIN: Ow. A thousand years, and he never learned to act
    k = ease((q - .9) / .8); V = aim(lerp(-70, -76, k), lerp(40, 34, k), 2.05 + .75 * k + .06 * u, 146); place(c, V, T * .25, HUSH, -66, mood='hush'); pieces(c, V, 9, False); t = lev(76, T)
    p = sq([(0, dict(IDLE, mood='unsure', look=(.8, 0))), (.22, dict(look=(-.8, -.8), head=8, mood='calm')), (.42, dict(hip=(-2, 44), lean=10)), (.85, dict(hip=(-12, 27), lean=26, nh=(16, 38), fh=(-20, 26), ang=88)), (1.25, dict(hip=(-22, 14), lean=17, nh=(15, 32), fh=(-34, 10), ang=90)), (DOWN5, dict(hip=(-25, 9), lean=-2, head=0, look=(.8, 0))), (DOWN5 + .15, dict(fh=(-9, 27))), (OW + d_(76) + .35, dict(mood='tired')), (9, {})], q); p.pop('mood')
    p['nf'], p['ff'] = (-9 + 16 * ease((q - .22) / .2), 6 * np.sin(np.pi * np.clip((q - .22) / .2, 0, 1))), (9, 0); e = OW + d_(76)
    dain_(c, V, T, -66, 1, p, -2, mood='calm' if q < DOWN5 else 'ow' if t > .2 or OW <= q < OW + .12 else 'tired', blink=DOWN5 - .1 < q < DOWN5 + .06 or e + .30 < q < e + .42, wind=.02); pieces(c, V, 9, True); petals(c, T, 12)
def winner(c, V, T, q=9., tone=SPRING_):   # Gao on two pairs of shoulders, Dain on the ground, the pieces that nobody looks at
    pieces(c, V, 9, False); g = ease(q / .45); b = 2.6 * abs(np.sin(T * 7.2)); h = 82 * (.55 + .45 * g) + b; F0 = h - 27
    dain_(c, V, T, -66, 1, dict(IDLE, hip=(-25, 9), lean=-2, nf=(7, 0), ff=(9, 0), nh=(15, 32), fh=(-9, 27), ang=90), -2, tone, mood='tired', look=(.9, .4), wind=.02)
    for w, x, d in (('tok', 46, -1), ('bo', 14, 1)): k = AN.BUILD[w][0]; crew(c, V, T, w, d, dict(STAND, x=x, hip=(0, 41 + 3 * g + .8 * b), lean=-1, nf=(-10, 0), ff=(11, 0), nh=(9, 70 / k), fh=(13, 72 / k), mood='joy' if q > .4 else 'strain', head=-3), q, 8, tone)
    crew(c, V, T, 'gao', 1, armed(dict(STAND, x=26, hip=(0, h), lean=-3 + 3 * np.sin(T * 7.2), nf=(16, F0), ff=(22, F0 + 2), nh=(8 + 4 * np.sin(T * 7.2), h + 56), fh=(-14, h + 50 + 3 * np.sin(T * 7)), ang=88 + 8 * np.sin(T * 7.2), head=-6, mood='shock' if q < .35 else 'unsure' if q < .9 else 'joy', look=(.6, .3)), q, 1), q, 0, tone); pieces(c, V, 9, True)
def s_cheer(c, u, q, T):   # the winner
    V = aim(8, 72, 1.12 + .06 * ease(u), 138); place(c, V, T, CHEER, 10); winner(c, V, T, q)
    with big(c) as p: SR.fame.confetti(p, T, 46)
    petals(c, T, 20)
CNT = (.45, .80, 1.15, 1.50)
def fingers(n, nh): return lambda p, *a: [p.part(p.tube([v2(*nh) + (-1.6 + 1.5 * i, 2), v2(*nh) + (-3.2 + 2.4 * i, 8.6 - .7 * abs(i - 1.4))], (1.05, .85)), 'skin', .5, .3) for i in range(n)]
def s_pim(c, u, q, T):   # one, two, three, four
    V = aim(-10, 30, 3.5 + .15 * u, 138); n = sum(q >= t for t in CNT); tap = max(np.exp(-abs(q - t) * 14) for t in CNT)
    with soft(c, 7): YARD['spring'](c, V, T); folk5(c, V, T, CHEER, 60)
    up_ = q > CNT[3] + .3
    with world(c, V, 0, -6) as p:
        for i, (x, y, a) in enumerate(((6, 1.6, 4), (21, 1.4, 172), (-2, 1., -8), (30, 1.2, 14)), 1): m = (BREAK[i] + BREAK[i + 1]) / 2; p.fill(p.path([(x + 7 * np.cos(w), .3 + 1.3 * np.sin(w)) for w in np.linspace(0, 6.28, 14)[:-1]], 1), (50, 40, 70), .3)
    who(c, V, 'pim', -36, 1, dict(P(), prop=None, hip=(-6, 19), lean=17, nf=(-6, 0), ff=(8, 0), nh=(27, 38 + tap), fh=(25, 22 - 6 * tap), head=9 if not up_ else -8, mood='focus' if q < CNT[3] else 'small_' if not up_ else 'hush', look=(.7, -.9) if q % .35 < .2 and not up_ else (.8, .6) if up_ else (.8, .1), blink=CNT[3] + .2 < q < CNT[3] + .3, over=fingers(n, (27, 38 + tap))), T, 6, SPRING_)
    with world(c, V, 0, -6) as p:
        for i, (x, y, a) in enumerate(((6, 2., 4), (21, 1.8, 172), (-4, 1.4, -8), (32, 1.6, 14)), 1): m = (BREAK[i] + BREAK[i + 1]) / 2; c.save(); c.translate(x, y); c.rotate(a); c.scale(1, .5); c.translate(-m, 0); bit(p, i); c.restore()
    petals(c, T, 14)
AN.MOOD.update(small_=(1.0, .2, .6, 'small'))
# ---- the roof
RIDGE = lambda V: V.at((0, 0), 1e6)[1] + 3 - 131 * max(1., V.s / 1.3) * 1.02   # where the top of the roof is in the picture (places.yard)
@contextlib.contextmanager
def squint(k):   # one eye, the near one
    old = AN.eye; AN.eye = lambda p, x, y, w, h, op, slope, iris, lash, far=0: old(p, x, y, w, h, op * (1 if far else k), slope + (0 if far else .3 * (1 - k)), iris, lash, far)
    try: yield
    finally: AN.eye = old
def dark(c, a): c.drawColor(C4((14, 16, 58), a))
DARK_ = (((80, 60, 130), .45), ((30, 26, 84), .66), ((12, 12, 50), .80)); GLOOM_ = (((255, 170, 130), .12), ((60, 44, 120), .34), ((14, 14, 60), .62))
VOSS = dict(P(), prop=1, ang=97, nh=(12, 47), fh=(-7, 40), nf=(-9, 0), ff=(8, 0), hip=(0, 45), lean=3)
def s_roof(c, u, q, T):   # up, over the flags, over the roof. The day is over, and there is somebody
    k = ease(q / 1.7); V = View(lerp(-20, 26, k), lerp(22, 96, k), 1.5); d = ease((q - .1) / 1.0)
    if d < 1: YARD['spring'](c, V, T)
    if d > 0: c.saveLayer(None, skia.Paint(Alphaf=float(d))); EVE(c, V, T); c.restore()
    s = 1.25 * V.s / 1.5; W = View(0, (RIDGE(V) + 1.5 * s - GY) / s, s); W.cx = -(334 - 240) / s; c.saveLayer(None, skia.Paint(Alphaf=float(ease((q - 1.25) / .25)))); man(c, W, 'voss', 0, -1, dict(VOSS, mood='cold', look=(.7, -.6), head=5, wind=.7), T, 0, DARK_, 0); c.restore()   # behind everybody in the yard
    if k < .75: to = tuple((tuple(lerp(np.array(a), np.array(b), d)), lerp(e, f, d)) for (a, e), (b, f) in zip(SPRING_, LATE)); flags(c, V, T); folk5(c, V, T, CHEER, 10, to); winner(c, V, T, 9., to)
    dark(c, .16 * d)
SAYV = .75; NARROW = .30
def s_voss(c, u, q, T):   # VOSS: Nobody falls that well by accident
    V = View(26, 118, 1.7); EVE(c, V, T); t = lev(66, T); n = ease((q - NARROW) / .22); s = 6.2 + .5 * ease(u); W = View(-1, (128 - GY) / s + 91, s)
    with squint(1 - .52 * n): man(c, W, 'voss', 0, -1, dict(VOSS, mood='tv' if t > .2 else 'cold', look=(.8, -.5), head=4, wind=.55, blink=0), T, 0, GLOOM_, 0)
    dark(c, .12 + .26 * ease(u))
    e = SAYV + d_(66)
    with big(c) as p: [p.stroke([(x - 5 * z, y), (x - 8 * z, y + 26 * z)], .9 * z, (190, 206, 255), .7) for a, b, z in np.random.default_rng(4).uniform(.4, 1, (12, 3)) for g in [(q - e - .25 - .7 * (b - .4))] if g > 0 for x, y in [((a - .4) * 860 - 20 - 40 * g, 620 * g * z - 40)] if y < 290]
AN.MOOD.update(tv=(.58, .6, -.6, 'small'))
SHOTS_ = [('s_yard', 3.0, s_yard), ('s_who', 2.2, s_who), ('s_push', 3.15, s_push), ('s_charge', BLOW, s_charge), ('s_straw', 2.85, s_straw), ('s_break', 1.4, s_break), ('s_still', 2.4, s_still), ('s_ow', OW + d_(76) + .85, s_ow), ('s_cheer', 2.5, s_cheer), ('s_pim', 2.15, s_pim), ('s_roof', 2.5, s_roof), ('s_voss', SAYV + d_(66) + 1.1, s_voss)]
SAY_ = [('s_ow', OW, 76), ('s_voss', SAYV, 66)]
F_ = lambda n, a, b, dt, x: [(n, round(float(t), 2), x) for t in np.arange(a, b, dt)]   # the same sound again and again, until b
CUES_ = [*F_('s_yard', .15, SPIN - .1, .3, 'big blade spins, whoosh, a little faster in the middle'), ('s_yard', 0., 'crowd outside, glad and busy; cloth flags in the wind (runs under everything until the blow)'), ('s_yard', STAMP, 'boot stamps on dry ground, sword up, steel rings'), ('s_yard', STAMP + .08, 'crowd cheers'),
         *[('s_who', t, f'sword point stops in front of {w}, short steel swish; he shrinks back, cloth') for t, w in zip(ASK, ('Bo', 'Tik', 'Tok'))], ('s_who', .3, 'the crowd goes quiet, one cough'),
         *F_('s_push', .1, PUSH - .2, .5, 'broom stroke on dry ground, soft'), ('s_push', PUSH, 'four hands in his back, soft thud on cloth'), ('s_push', PUSH + .06, 'people laugh, to the end'), *[('s_push', PUSH + t, 'he stumbles, boot on dry ground') for t in (.1, .34, .66, 1.05)], ('s_push', STOP + .85, 'small polite bow, cloth'),
         ('s_charge', .2, 'sword goes back, leather creaks, low tone rises'), ('s_charge', .4, 'Gao shouts, until the blow'), *[('s_charge', RUN + t, 'heavy running step') for t in (.03, .26, .46, .66)], ('s_charge', PLANT, 'front boot stamps, hardest step'), ('s_charge', BLOW - .5, 'broom turns a little, tiny wooden creak'), ('s_charge', BLOW - .15, 'the blade comes, very big whoosh'),
         ('s_straw', 0., 'all sound drops away, only air, very slow and deep'), ('s_straw', MEET, 'edge touches one straw: tick, tiny and dry'), ('s_straw', MEET + .15, 'the straw bends, thin creak that climbs until +.7'), *[('s_straw', TICK + t, 'crack in steel, ' + w) for t, w in ((0, 'small'), (.26, 'longer'), (.52, 'all the way up'))], ('s_straw', BURST, 'the sword breaks: huge, bright steel burst, the hardest hit of the scene'), ('s_straw', BURST + .05, 'splinters ring in the air'),
         ('s_break', 0., 'normal speed again: second, shorter hit, steel'), ('s_break', .1, 'the handle hums and shakes in his hands, dies away until .9'), ('s_break', .36, 'he stumbles back, two steps'), ('s_break', 1.0, 'a piece falls on the ground, clink'), ('s_break', 1.12, 'a second piece, clink'), ('s_break', 1.21, 'a third piece, clink'), ('s_break', 1.31, 'the last one stays stuck in the earth, dull'),
         ('s_still', 0., 'nothing. A flag moves in the wind. No crowd until the cheering'), ('s_still', .8, 'he looks up, tiny comic tick'), ('s_still', 1.66, 'he looks at the others, the same tick, lower'),
         ('s_ow', .25, 'one careful step'), ('s_ow', .45, 'cloth, he sits down very slowly, a small wooden creak from the broom'), ('s_ow', DOWN5, 'he sits, very soft'),
         ('s_cheer', 0., 'everybody cheers at once, drum and flute'), ('s_cheer', .1, 'two men lift him, strain and laugh'), *F_('s_cheer', .5, 2.4, .43, 'crowd shouts in time'),
         ('s_pim', 0., 'the cheering is far away, muffled'), *[('s_pim', t, f'one small wooden note, number {i}, each a little higher') for i, t in enumerate(CNT, 1)], ('s_pim', CNT[3] + .32, 'she looks up: the notes stop on a question'),
         ('s_roof', .1, 'the camera rises, wind takes the crowd away until 1.4'), ('s_roof', 1.0, 'evening: crickets, one low string note that stays'), ('s_roof', 1.7, 'his cloak in the wind'), ('s_voss', NARROW, 'one eye narrows, bow string creaks under his hand'), ('s_voss', SAYV + d_(66) + .25, 'first drops of rain on roof tiles, more and more into the next scene'), ('s_voss', SAYV + d_(66) + .5, 'the low note stops')]
if __name__ == '__main__': n_ = {n: l for n, l, _ in SHOTS_}; assert all(0 <= t < n_[n] for n, t, _ in CUES_) and all(t + d_(i) <= n_[n] for n, t, i in SAY_) and len(CNT) == len(FLY) == len(BREAK) - 2, 'she counts every piece that flew'; print('ok', round(sum(n_.values()), 2), 's')
