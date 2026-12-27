# The Whistler, Part 2: timeline, question, the notes that go out in the corner of your eye, and sound. Commands: see engine/short.py main()
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D] + [os.path.join(D, p) for p in ('../07_quiet', '../06_pole_41', '../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
from engine.short import *
from engine import light as V, beat as BT
import side as A, road as R, whistle as Q
TMP = os.environ.get('HS_TMP', '/tmp/hs08'); OUT = f'{D}/umbrella.mp4'
LEAD = [0, -.20, -.22, -.15, -.40, -.20, -.25, -.30, -.22, -.25, -.30, -.30]   # the cut comes this long before the line
L, VO, T0, T1 = timeline(D, BT.gaps(D, [.12, .30, .30, .28, .46, .40, .34, .50, 1.90, .34, .40, .42], LEAD, .15, .40))
word = lambda i, n: T0[i] + VO[i]['words'][n][1]   # when word n of line i starts
END_ = BT.BEAT * round((T1[11] + .30) / BT.BEAT)
cut = cuts([(n, BT.half(t)) for n, t in [('open_', 0), ('somebody', T0[1] - .20), ('dash', T0[2] - .22), ('flee', T0[3] - .15), ('front', T0[4] - .40), ('point', T0[5] - .20), ('past', T0[6] - .25), ('quiet', T0[7] - .30), ('gone', T0[8] - .22), ('nobody', T0[9] - .25), ('many', T0[10] - .30), ('again', T0[11] - .30)]], END_)   # every cut on a half beat
S = {n: a / FPS for n, a, b in cut}; LEN = {n: (b - a) / FPS for n, a, b in cut}; NF = cut[-1][2]
CAP = [(a, min([b] + [x for x in S.values() if a + .1 < x]), *r) for a, b, *r in captions(L, VO, T0, T1)]
q = lambda n, *k: [(s - S[n], c if isinstance(c, float) else getattr(A, c)) for s, c in k]; to = lambda n, u: BT.on(S[n] + u * LEN[n])   # a reveal inside a shot -> its nearest beat
WARP = dict(flee=q('flee', *[(to('flee', u), u) for u in A.LOOK]), point=q('point', (BT.on(word(5, 5) + .1), 'UP')), past=q('past', (BT.on(word(6, 1)), 'TURN')), quiet=q('quiet', (BT.half(S['quiet'] + A.TAKE * LEN['quiet']), 'TAKE')), gone=q('gone', (BT.on(word(8, 4) - .05), 'VANISH')), nobody=q('nobody', (BT.on(word(9, 5)), 'FADE')), many=q('many', (BT.on(word(10, 5) + .1), 'ALL')))   # {shot: [(second in the edit, share of T in the art)]}
pts = lambda n: tuple(zip((0, 0), *WARP.get(n, []), (LEN[n], 1)))
at = lambda n, u: S[n] + float(np.interp(u, *pts(n)[::-1]))   # share of T in the art -> second in the video
BT.order(WARP, pts)
def shot(name, t, T): return getattr(A, name)(min(float(np.interp(t, *pts(name))) * T, T - .5 / FPS), T)
def big(img, y, text, col, t, size=24):   # one line of a question, coming up from below
    if t < 0: return img
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; bold(d, round((W - d.textlength(text, fnt(size, True))) / 2), y + round(6 * (1 - min(1, t / .12))), text, size, col, 3); return np.array(im)
# the seven notes: they go out while he runs, and nobody in the picture says so until "The whistling had stopped". Quiet = here: in the first picture he doesn't whistle either
ALIVE = [(S['somebody'], (0, 1, 2, 3, 4, 5, 6)), (S['dash'] + .2, (0, 2, 3, 5, 6)), (at('flee', A.LOOK[0]), (0, 3, 5, 6)), (at('flee', A.LOOK[1]), (0, 3, 6)), (at('flee', A.LOOK[2]), (0, 3)), (S['front'] + .5, (3,)), (at('past', A.TURN), ())]
LONG = Q.notes(ALIVE, S['somebody'], S['front'] + .3); NEAR = [(S['point'] + .05, 1.5, 3)]
def frame(i):
    name, a, b = next(c for c in cut if c[1] <= i < c[2]); t = (i - a) / FPS; now = i / FPS; V.begin(); img = V.grade(shot(name, t, (b - a) / FPS)); Y = (255, 214, 120)
    if name == 'open_': img = big(big(img, 30, 'WHO IS', Y, now + .2), 58, 'HOLDING IT?', Y, now + .2)
    elif name != 'again': img = Q.hud(img, now, ALIVE, LONG + NEAR, 34)
    if name == 'quiet' and t < 2 * BT.BEAT: img = big(img, 44, 'WHERE IS HE?', Y, t - .1)   # the second question, halfway; it goes on a beat, and there he is
    return caption(mark(img, 402), now, CAP, 372)
STEP = [.18, .86, 1.54, 2.22, 2.90, 3.56, 4.26, 4.98]   # single steps in sneakers.mp3
def lands(name):   # the seconds in the film at which one of his feet comes down in this shot, read from the picture itself
    o, was, view, me = [], {}, A.view, []; A.view = lambda *a, **k: (me.append(k['me']), np.zeros((H, W, 3), np.uint8))[1]
    try:
        for i in range(round(LEN[name] * FPS)):
            shot(name, i / FPS, LEN[name]); g = dict(zip(A.B.N, me[-1][2][1:]))
            for f in ('nfl', 'ffl'): o += [S[name] + i / FPS] * (was.get(f, 0) >= 1 > g[f]); was[f] = g[f]
    finally: A.view = view
    return sorted(set(o))
def mix():
    N = round(NF / FPS * SR); bed, fx = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); E = f'{D}/../../horror_long'; K_ = f'{D}/../../../skills/fine-family-studio/assets'; END = NF / FPS
    A1 = lambda n: f'{D}/../01_never_wait_alone/sfx/{n}.mp3'; B = lambda n: f'{D}/../02_now_there_are_two/sfx/{n}.mp3'; O = lambda n: f'{E}/02_the_operator/sfx/{n}.mp3'; P = lambda n: f'{E}/01_the_passenger/sfx/{n}.mp3'
    beat = load(f'{K_}/sfx/p1/heartbeat.mp3', af='atempo=1.5'); heart = lambda a, b, db: put(fx, beat[:round((b - a) * SR)], a, db, .3, .1); hit = lambda t, db, d=1.8, pan=0.: put(fx, load(A1('hit'), .25, d), t, db, .004, d * .7, pan); boom = lambda t, db, d=2.: put(fx, load(A1('boom'), 0, d), t, db, .004, d * .7)
    foot = [load(f'{D}/../07_quiet/sfx/sneakers.mp3', s - .05, .42) for s in STEP]; wet = [load(P('drops'), .1 + .4 * i, .28) for i in range(3)]
    def walk(n, db):
        for i, a in enumerate(lands(n)): put(fx, foot[i % 8], a, db - i % 2, .005, .12); put(fx, wet[i % 3], a + .02, db - 9, .005, .15)   # a step, and the water it throws up
    thin = at('nobody', A.FADE); pour = at('many', A.HARD)
    put(bed, load(P('rain_out'), 3, thin + .8), 0, -27, .02, .9); put(bed, load(P('rain_out'), 14, END - thin), thin, -34, .3, .05); put(bed, load(P('rain_out'), 30, END - pour + .3), pour - .3, -24, .5, .05); put(bed, load(A1('drone'), 4, END), 0, -34, .02, .1)
    for n in ('open_', 'somebody', 'point'): put(bed, load(P('rain_shelter'), 5, LEN[n] + .2), max(0, S[n] - .1), -30, .05, .15)   # drops on the cloth
    boom(0, -23); put(fx, load(B('cloth'), 9, .5), at('open_', .32), -28, .05, .2, .3); put(fx, load(O('creak_slow'), 1, 1.4), at('somebody', .55), -30, .1, .5, -.2); hit(at('somebody', .10), -27)
    walk('dash', -21); walk('flee', -22); walk('front', -21); heart(S['dash'], S['front'], -25)
    for i, l in enumerate(A.LOOK): a = at('flee', l); hit(a, -24 + 1.5 * i, 1.3, -.3); put(fx, load(B('cloth'), 9, .5), a - .08, -27, .05, .2, -.3)
    p = S['front'] + .34; hit(p, -19, 2.); boom(p, -20); put(fx, load(O('drag'), .5, .4), p, -24, .01, .25); heart(S['point'], S['quiet'], -27); put(fx, load(O('creak_slow'), .5, 1.2), S['point'] + .15, -28, .1, .4, .3)
    hit(at('past', A.TURN), -25, 1.6, -.3); boom(S['quiet'] + .1, -22); put(fx, load(O('creak_slow'), .5, 1.8), S['quiet'] + .15, -25, .1, .5, -.3); g = at('quiet', A.TAKE); put(fx, load(O('rubber'), 0, .9), g - .75, -25, .2, .2); heart(S['quiet'] + BT.BEAT, g, -25)
    walk('quiet', -23); hit(g, -19, 1.6); boom(g, -20, 1.8); put(fx, load(B('cloth'), 9, .8), g, -23, .01, .4, .3); put(fx, load(O('twist'), .2, 1.2), g + .2, -28, .05, .4, -.3)
    v = at('gone', A.VANISH); hit(v, -23, 1.6); put(fx, load(P('drops'), 0, 1.3), v + .1, -24, .02, .4); put(fx, load(O('rubber'), 0, .9), S['nobody'] + .4, -28, .1, .3, -.3); put(fx, load(B('cloth'), 9, .8), at('nobody', .36), -26, .05, .3, -.4); boom(at('nobody', .40), -24); heart(S['nobody'] + BT.BEAT, S['many'], -27)
    [hit(at('many', A.when(i)), -28 + i, .7, (-.3, .3)[i % 2]) for i in range(7)]; boom(at('many', A.ALL), -22); [put(fx, load(O('creak_slow'), .5 + i * .4, 1.), at('many', A.ALL) + .10 * i, -30, .05, .4, x) for i, x in enumerate((-.4, .4, -.1, .2))]
    boom(S['again'], -22); put(fx, load(O('creak_slow'), 1, 1.6), at('again', .28), -26, .1, .4, -.4); hit(at('again', .62), -24, 1.2, -.3); heart(S['again'], END, -25)
    Q.play(fx, S['somebody'], LONG, NEAR, [(0, 3), (S['dash'], 1), (S['flee'], -3), (S['front'], -7), (S['point'], -9)]); vo = voices(D, L, VO, T0, N)
    mu = BT.music(N, [(0, BT.CALM, -26, None), (S['dash'], BT.DROP, -25, -33), (S['front'], None, -27, None), (S['point'], None, -28, None), (S['quiet'], 0, None, None), (g, BT.DROP, -24, -32), (S['gone'], None, -27, None), (S['nobody'], None, -28, None), (S['many'], None, -26, -33), (S['again'], None, -25, -32)], END)   # it stops with the whistle, and comes back when he takes the shadow
    hush((bed, fx, mu), g, .35)
    master(bed + BT.under(mu, fx, vo), fx, vo, TMP)
if __name__ == '__main__': main(__file__, frame, cut, mix, TMP, OUT)
