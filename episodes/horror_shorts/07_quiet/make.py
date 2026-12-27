# The Whistler, Part 1: timeline, question, the seven notes and sound. Commands: see engine/short.py main()
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D] + [os.path.join(D, p) for p in ('../06_pole_41', '../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
from engine.short import *
from engine import light as V, beat as BT
import wall as A, chase as C, whistle as Q
TMP = os.environ.get('HS_TMP', '/tmp/hs07'); OUT = f'{D}/quiet.mp4'
LEAD = [0, -.15, -.20, -.08, -.12, -.12, -.18, -.18, -.10, -.15, -.10, -.25, -.28]   # the cut comes this long before the line
L, VO, T0, T1 = timeline(D, BT.gaps(D, [.05, .30, .45, .32, .28, .32, .22, .30, .32, .90, 1.75, .55, 1.25], LEAD, .48, .72))
word = lambda i, n: T0[i] + VO[i]['words'][n][1]   # when word n of line i starts
END_ = BT.BEAT * round((T1[12] + .55) / BT.BEAT)
cut = cuts([(n, BT.half(t)) for n, t in [('open_', 0), ('loud', T0[1] - .15), ('dash', T0[2] - .20), ('losing', T0[3] - .08), ('chase', T0[4] - .12), ('last', T0[5] - .12), ('hat', T0[6] - .18), ('ear', T0[7] - .18), ('bend', T0[8] - .10), ('here', T0[9] - .15), ('grab', T1[9] + .12), ('hand', T0[10] - .10), ('pull', T0[11] - .25), ('again', T0[12] - .28)]], END_)   # every cut on a half beat
S = {n: a / FPS for n, a, b in cut}; LEN = {n: (b - a) / FPS for n, a, b in cut}; NF = cut[-1][2]
CAP = [(a, min([b] + [x for x in S.values() if a + .1 < x]), *r) for a, b, *r in captions(L, VO, T0, T1)]
q = lambda n, *k: [(s - S[n], c if isinstance(c, float) else getattr(A, c)) for s, c in k]
WARP = dict(open_=q('open_', (BT.on(word(0, 2) + .12), 'STOP')), loud=q('loud', (BT.on(word(1, 3) - .05), 'CALL'), (BT.on(T1[1] - .02), 'DARK')), chase=q('chase', (BT.on(word(4, 1)), C.K[0]), (BT.on(word(4, 3)), C.K[1]), (BT.on(word(4, 6)), C.K[2])), last=q('last', (BT.on(word(5, 6) - .10), 'SECOND')), ear=q('ear', (BT.on(word(7, 3) - .35), 'NEAR')), hand=q('hand', (BT.on(word(10, 3) + .1), 'CLOSE')), grab=q('grab', (BT.on(S['grab'] + A.GOT * LEN['grab']), 'GOT')), pull=q('pull', (BT.half(word(11, 3)), 'PULL')))   # {shot: [(second in the edit, share of T in the art)]}
pts = lambda n: tuple(zip((0, 0), *WARP.get(n, []), (LEN[n], 1)))
at = lambda n, u: S[n] + float(np.interp(u, *pts(n)[::-1]))   # share of T in the art -> second in the video
BT.order(WARP, pts)
def shot(name, t, T): return getattr(C if name in ('chase',) else A, name)(min(float(np.interp(t, *pts(name))) * T, T - .5 / FPS), T)
def big(img, y, text, col, t, size=24):   # one line of a question, coming up from below
    if t < 0: return img
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; bold(d, round((W - d.textlength(text, fnt(size, True))) / 2), y + round(6 * (1 - min(1, t / .12))), text, size, col, 3); return np.array(im)

# ---------------------------------------------------------------- the whistle (whistle.py): which of the seven notes are left
OFF1 = next(t for t in np.arange(0, 2, .01) if A.dash_way(t) > 138)   # he has passed the first lamp
ALIVE = [(S['loud'], (0, 1, 2, 3, 4, 5, 6)), (at('loud', A.DARK), (0, 2, 3, 4, 5, 6)), (S['dash'] + OFF1, (0, 2, 3, 5, 6)), (at('chase', C.K[0]), (0, 3, 5, 6)), (at('chase', C.K[1]), (0, 3, 6)), (at('chase', C.K[2]), (0, 3)), (S['ear'], (3,)), (word(8, 2), ())]   # one lost note = one dead lamp. Quiet = here: in the first picture he doesn't whistle either
LONG = Q.notes(ALIVE, S['loud'], S['ear'] - .1)
NEAR = [(word(7, 0) - .05, 1.1, 3), (word(7, 3) + .1, min(1.7, word(8, 2) - word(7, 3) - .1), 3)]
def frame(i):
    name, a, b = next(c for c in cut if c[1] <= i < c[2]); t = (i - a) / FPS; now = i / FPS; V.begin(); img = V.grade(shot(name, t, (b - a) / FPS)); Y = (255, 214, 120)
    if name == 'open_': img = big(big(img, 30, 'WHOSE SHADOW', Y, now + .2), 58, 'IS THAT?', Y, now + .2)
    else: img = Q.hud(img, now, ALIVE, LONG + NEAR)
    if name == 'hat': img = big(big(img, 58, 'WHOSE HAT', Y, t - .1), 86, 'IS THAT?', Y, t - .1)   # the second question, halfway
    return caption(mark(img, 402), now, CAP, 372)
STEP = [.18, .86, 1.54, 2.22, 2.90, 3.56, 4.26, 4.98]   # single steps in sneakers.mp3
def lands(name):   # the seconds in the film at which one of his feet comes down in this shot, read from the picture itself
    o, was, view, me = [], {}, A.view, []; A.view = lambda t, cam, z=1., m=None, *a, **k: (me.append(m), np.zeros((H, W, 3), np.uint8))[1]
    try:
        for i in range(round(LEN[name] * FPS)):
            shot(name, i / FPS, LEN[name]); g = dict(zip(A.B.N, me[-1][2][1:]))
            for f in ('nfl', 'ffl'): o += [S[name] + i / FPS] * (was.get(f, 0) >= 1 > g[f]); was[f] = g[f]
    finally: A.view = view
    return sorted(set(o))
def mix():
    N = round(NF / FPS * SR); bed, fx = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); E = f'{D}/../../horror_long'; K_ = f'{D}/../../../skills/fine-family-studio/assets'
    A1 = lambda n: f'{D}/../01_never_wait_alone/sfx/{n}.mp3'; B = lambda n: f'{D}/../02_now_there_are_two/sfx/{n}.mp3'; O = lambda n: f'{E}/02_the_operator/sfx/{n}.mp3'; P = lambda n: f'{E}/01_the_passenger/sfx/{n}.mp3'; X = lambda n: f'{D}/sfx/{n}.mp3'
    END = NF / FPS; beat = load(f'{K_}/sfx/p1/heartbeat.mp3', af='atempo=1.5'); heart = lambda a, b, db: put(fx, beat[:round((b - a) * SR)], a, db, .3, .1)
    foot = [load(X('sneakers'), s - .05, .42) for s in STEP]
    def steps(a, b, z, v, db, t0=0., way=26):   # one step of his is way z px long
        n = way * z / v; [put(fx, foot[i % 8], a + t0 + i * n, db - (i % 2), .005, .12) for i in range(int((b - a - t0) / n) + 1) if a + t0 + i * n < b - .06]
    walk = lambda n, db, b=1e9: [put(fx, foot[i % 8], a, db - (i % 2), .005, .12) for i, a in enumerate(q for q in lands(n) if q < b)]
    def lamp_off(t, db=-22, pan=0.): put(fx, load(O('toggle'), 0, .5), t - .02, db, .003, .2, pan); put(fx, load(A1('boom'), 0, 1.2), t, db - 3, .004, .9, pan)   # a switch, and the dark that falls
    put(bed, load(P('wind_trees'), 8, END), 0, -34, .02, .1); put(bed, load(A1('drone'), 4, END), 0, -33, .02, .1); hum = f'{K_}/sfx/pw_hum.wav'
    st = at('open_', A.STOP); steps(0, st, A.Z, A.VW, -23); put(fx, load(A1('boom'), 0, 2.), st, -20, .004, 1.4); put(fx, load(O('creak_slow'), 1, 1.6), st + .15, -29, .1, .6, .3)
    put(bed, load(hum, 0, LEN['loud']), S['loud'], -38, .1, .1); lamp_off(at('loud', A.DARK), -17, -.3); walk('dash', -22); lamp_off(S['dash'] + OFF1, -22, -.4); walk('losing', -29); put(fx, load(O('creak_slow'), .5, 1.8), word(3, 3), -28, .3, .3, -.3)
    steps(S['chase'], S['last'], 1, 11, -23, 0, 3); [lamp_off(at('chase', k), -20 + 1.5 * i) for i, k in enumerate(C.K)]; heart(S['dash'], S['losing'], -27); heart(S['chase'], S['last'], -25); put(fx, load(O('rubber'), 0, .9), at('chase', C.K[2]) + .1, -26, .03, .3)
    walk('last', -24); put(bed, load(hum, 0, S['here'] - S['last']), S['last'], -38, .2, .3); put(fx, load(O('drag'), .5, .32), lands('last')[-2], -25, .01, .2); put(fx, load(A1('hit'), .25, 2.2), at('last', A.SECOND), -26, .01, 1.6, -.2); put(fx, load(A1('boom'), 0, 1.8), S['hat'] + .05, -24, .01, 1.2); put(fx, load(O('twist'), 0, 1.2), S['hat'] + .2, -34, .05, .3)
    heart(S['ear'], word(8, 2), -27); b = T1[8] + .12; put(fx, load(A1('boom'), 0, 2.2), b, -21, .01, 1.4); put(fx, load(O('creak_slow'), .5, 1.8), b, -25, .1, .5, .25); put(fx, load(B('bones'), 0, 1.2), b + .3, -32, .05, .4, .2)
    heart(S['here'], S['hand'], -25); g = at('grab', A.GOT); walk('grab', -21, g); put(fx, load(O('rubber'), 0, .9), S['grab'] + .2, -24, .15, .2); put(fx, load(A1('hit'), .25, 1.6), g, -19, .003, 1.); put(fx, load(A1('boom'), 0, 1.8), g, -20, .004, 1.2); put(fx, load(B('cloth'), 9, .6), g, -23, .01, .3); put(fx, load(O('drag'), 0, .5), g, -23, .01, .2); put(fx, load(O('twist'), .2, 1.4), S['here'] + .1, -31, .05, .4, -.4)
    put(fx, load(O('rubber'), 0, .9), at('hand', A.CLOSE) - .1, -28, .03, .3); put(fx, load(A1('hit'), .25, 1.8), at('hand', A.CLOSE), -26, .01, 1.2); heart(S['again'], END, -25)
    p, h, o = (at('pull', k) for k in (A.PULL, A.HEEL, A.OFF)); put(fx, load(A1('hit'), .25, 1.8), p, -20, .004, 1.2); put(fx, load(O('drag'), 0, .5), p, -22, .01, .2); put(fx, load(O('drag'), .5, .8), h, -25, .02, .4); put(fx, load(O('rubber'), 0, .9), h + .1, -25, .03, .3); put(fx, load(B('cloth'), 9, 1.2), o, -25, .03, .5, -.3); put(fx, load(A1('boom'), 0, 1.8), S['again'], -21, .01, 1.2); put(fx, load(O('creak_slow'), 1, 1.6), S['again'] + .2, -28, .1, .4, .3)
    Q.play(fx, S['loud'], LONG, NEAR, [(0, 4), (S['dash'], 4), (S['losing'], -2), (word(3, 5), -6), (S['chase'], -6), (S['last'], -8), (S['hat'], -10)])
    vo = voices(D, L, VO, T0, N); mu = BT.music(N, [(0, BT.CALM, -26, None), (S['dash'], BT.DROP, -29, None), (S['losing'], None, -28, None), (S['chase'], None, -25, -32), (S['last'], None, -27, None), (S['hat'], None, -26, -34), (S['ear'], None, -29, None), (BT.half(T1[8]), 0, None, None), (S['here'], BT.CALM, -27, None), (g, BT.DROP, -27, -35), (S['hand'], None, -29, None), (p, BT.DROP, -26, -34), (S['again'], None, -28, -34)], END)   # it stops when he stops whistling, and comes back with the hand
    hush((bed, fx, mu), p, p - T1[10] - .05)
    master(bed + BT.under(mu, fx, vo), fx, vo, TMP)
if __name__ == '__main__': main(__file__, frame, cut, mix, TMP, OUT)
