# The Whistler, Part 1: timeline, question, the seven notes and sound. Commands: see engine/short.py main()
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D] + [os.path.join(D, p) for p in ('../06_pole_41', '../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
from engine.short import *
import wall as A, chase as C, whistle as Q
TMP = os.environ.get('HS_TMP', '/tmp/hs07'); OUT = f'{D}/quiet.mp4'
L, VO, T0, T1 = timeline(D, [.10, 1.75, .45, .55, 1.15, .45, .95, .55, .40, .45, .75, .80, .80, .80, .55, .55])
word = lambda i, n: T0[i] + VO[i]['words'][n][1]   # when word n of line i starts
cut = cuts([('open_', 0), ('rewind', T1[0] + .45), ('walk', T0[1] - .30), ('street_', T0[2] - .20), ('dash', T0[3] - .20), ('flee', T1[3] + .10), ('relief', T0[4] - .15), ('chase', T0[5] - .15), ('last', T0[6] - .20), ('hat', T0[7] - .30), ('turn', T0[8] - .25), ('ear', word(9, 2) - .10), ('stop', T0[10] - .30), ('far', T0[12] - .25), ('here', word(12, 6) - .15), ('hand', T0[13] - .35), ('felt', T0[14] - .30), ('pull', T0[15] - .25)], T1[15] + 3.3)
S = {n: a / FPS for n, a, b in cut}; LEN = {n: (b - a) / FPS for n, a, b in cut}; NF = cut[-1][2]
CAP = [(a, min([b] + [x for x in S.values() if a + .1 < x]), *r) for a, b, *r in captions(L, VO, T0, T1)]
q = lambda n, *k: [(s - S[n], c if isinstance(c, float) else getattr(A, c)) for s, c in k]
WARP = dict(open_=q('open_', (word(0, 2) + .12, 'STOP')), street_=q('street_', (word(2, 6), C.OUT)), chase=q('chase', (word(5, 5), C.K[0]), (word(5, 7), C.K[1]), (word(5, 9), C.K[2])), last=q('last', (word(6, 7) - .10, 'SECOND')), ear=q('ear', (word(9, 5), 'NEAR')), stop=q('stop', (T0[11] - .25, 'BEND')), hand=q('hand', (word(13, 5) + .1, 'CLOSE')), felt=q('felt', (T1[14] + .20, .5)), pull=q('pull', (word(15, 3), 'PULL')))   # {shot: [(second in the edit, share of T in the art)]}
pts = lambda n: tuple(zip((0, 0), *WARP.get(n, []), (LEN[n], 1)))
at = lambda n, u: S[n] + float(np.interp(u, *pts(n)[::-1]))   # share of T in the art -> second in the video
def shot(name, t, T): return getattr(C if name in ('street_', 'flee', 'chase') else A, name)(min(float(np.interp(t, *pts(name))) * T, T - .5 / FPS), T)
def big(img, y, text, col, t, size=24):   # one line of a question, coming up from below
    if t < 0: return img
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; bold(d, round((W - d.textlength(text, fnt(size, True))) / 2), y + round(6 * (1 - min(1, t / .12))), text, size, col, 3); return np.array(im)

# ---------------------------------------------------------------- the whistle (whistle.py): which of the seven notes are left
ALIVE = [(S['walk'], (0, 1, 2, 3, 4, 5, 6)), (word(4, 5), (0, 2, 3, 4, 5, 6)), (at('chase', C.K[0]), (0, 2, 3, 5, 6)), (at('chase', C.K[1]), (0, 3, 5, 6)), (at('chase', C.K[2]), (0, 3, 6)), (S['turn'], (0, 3)), (word(9, 3), (3,)), (word(10, 3), ()), (S['far'], tuple(range(7))), (S['here'], ())]   # quiet = here: he hasn't left
LONG = Q.notes(ALIVE, S['walk'], S['turn'] - .4)
NEAR = [(word(9, 0) - .05, .85, 0), (word(9, 3) + .55, 1.5, 3)]
def frame(i):
    name, a, b = next(c for c in cut if c[1] <= i < c[2]); t = (i - a) / FPS; now = i / FPS; img = shot(name, t, (b - a) / FPS).copy(); Y = (255, 214, 120)
    if name == 'open_': img = big(big(img, 30, 'WHOSE SHADOW', Y, now + .2), 58, 'IS THAT?', Y, now + .2)
    elif name == 'rewind': img = big(img, 48, '10 MINUTES EARLIER', (214, 232, 236), t - .15, 16)
    else: img = Q.hud(img, now, ALIVE, LONG + NEAR)
    if name == 'pull' and now > ASK: return mark(big(big(img, 372, 'WHY DOES HE WANT', Y, now - ASK, 16), 394, 'MY SHADOW?', Y, now - ASK), 430)
    return caption(mark(img, 402), now, CAP, 372)
ASK = at('pull', A.OFF) + .35
STEP = [.18, .86, 1.54, 2.22, 2.90, 3.56, 4.26, 4.98]   # single steps in sneakers.mp3
def mix():
    N = round(NF / FPS * SR); bed, fx = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); E = f'{D}/../../horror_long'; K_ = f'{D}/../../../skills/fine-family-studio/assets'
    A1 = lambda n: f'{D}/../01_never_wait_alone/sfx/{n}.mp3'; B = lambda n: f'{D}/../02_now_there_are_two/sfx/{n}.mp3'; O = lambda n: f'{E}/02_the_operator/sfx/{n}.mp3'; P = lambda n: f'{E}/01_the_passenger/sfx/{n}.mp3'; X = lambda n: f'{D}/sfx/{n}.mp3'
    END = NF / FPS; beat = load(f'{K_}/sfx/p1/heartbeat.mp3'); heart = lambda a, b, db: put(fx, beat[:round((b - a) * SR)], a, db, .3, .1)
    foot = [load(X('sneakers'), s - .05, .42) for s in STEP]
    def steps(a, b, z, v, db, t0=0., way=26):   # one step of his is way z px long
        n = way * z / v; [put(fx, foot[i % 8], a + t0 + i * n, db - (i % 2), .005, .12) for i in range(int((b - a - t0) / n) + 1) if a + t0 + i * n < b - .06]
    def lamp_off(t, db=-22, pan=0.): put(fx, load(O('toggle'), 0, .5), t - .02, db, .003, .2, pan); put(fx, load(A1('boom'), 0, 1.2), t, db - 3, .004, .9, pan)   # a switch, and the dark that falls
    put(bed, load(P('wind_trees'), 8, END - S['walk']), S['walk'], -34, .15, .3); put(bed, load(A1('drone'), 4, END), 0, -33, .02, 1.); hum = f'{K_}/sfx/pw_hum.wav'
    st = at('open_', A.STOP); steps(0, st, A.Z, A.VW, -26, .12); put(fx, load(A1('boom'), 0, 2.), st, -21, .004, 1.4); put(fx, load(O('creak_slow'), 1, 1.6), st + .15, -31, .1, .6, .3); put(fx, load(X('rewind'), .4, LEN['rewind']), S['rewind'], -23, .02, .08)
    steps(S['walk'], S['street_'], A.Z, A.VW * 1.04, -27); put(bed, load(hum, 0, S['dash'] - S['street_']), S['street_'], -38, .1, .1); o = at('street_', C.OUT); lamp_off(o, -21); lamp_off(o + .85, -18)
    steps(S['dash'], S['flee'], A.Z, 300, -23, 0, 46); steps(S['flee'], S['relief'], 1, 11, -23, 0, 3); steps(S['relief'], S['chase'], 1, 11, -30, 0, 3); steps(S['chase'], S['last'], 1, 11, -23, 0, 3); [lamp_off(S['dash'] + x, -26, -.4) for x in (.55, 1.65) if S['dash'] + x < S['flee']]
    [lamp_off(at('chase', k), -20 + 1.5 * i) for i, k in enumerate(C.K)]; heart(S['street_'] + .3, S['relief'], -29); heart(S['chase'], S['last'], -25); put(bed, load(B('strings'), 0, S['relief'] - S['street_'] + .2), S['street_'], -35, 1.2, .3); put(bed, load(B('strings'), 2, S['last'] - S['chase'] + .3), S['chase'], -30, .8, .4); put(fx, load(O('rubber'), 0, .9), at('chase', C.K[2]) + .1, -26, .03, .3)
    steps(S['last'], S['hat'], A.Z, 62, -27); put(bed, load(hum, 0, S['hand'] - S['last']), S['last'], -38, .2, .3); put(fx, load(A1('hit'), .25, 2.2), at('last', A.SECOND), -26, .01, 1.6, -.2); put(fx, load(A1('boom'), 0, 1.8), S['hat'] + .05, -25, .01, 1.2); put(fx, load(O('twist'), 0, 1.2), S['hat'] + .2, -34, .05, .3)
    put(fx, load(B('cloth'), 9, .7), S['turn'], -30, .03, .3); heart(S['ear'], word(10, 3), -27); put(bed, load(B('strings'), 0, S['stop'] - S['hat']), S['hat'], -35, 2., .4)
    z = at('stop', A.STOP * .62); steps(S['stop'], z, A.Z, A.VW, -27); b = at('stop', A.BEND); put(fx, load(A1('boom'), 0, 2.2), b + .1, -22, .01, 1.6); put(fx, load(O('creak_slow'), .5, 2.4), b + .25, -26, .1, .6, .25); put(fx, load(B('bones'), 0, 1.4), b + .6, -33, .05, .5, .2)
    put(fx, load(f'{E}/03_shadow/tune/lullaby_far.wav', .22, LEN['far']), S['far'], -26, .05, .06); heart(S['here'], S['hand'], -28); put(fx, load(O('twist'), .2, 1.4), S['here'] + .1, -32, .05, .4, -.4)
    put(bed, load(B('strings'), 4, END - S['hand']), S['hand'], -31, .6, .1); put(fx, load(O('rubber'), 0, .9), at('hand', A.CLOSE) - .1, -29, .03, .3); put(fx, load(A1('hit'), .25, 2.2), at('hand', A.CLOSE), -27, .01, 1.6); heart(S['felt'], END, -27)
    p, h, o = (at('pull', k) for k in (A.PULL, A.HEEL, A.OFF)); put(fx, load(A1('hit'), .25, 1.8), p, -21, .004, 1.2); put(fx, load(O('drag'), 0, .5), p, -23, .01, .2); put(fx, load(O('drag'), .5, .8), h, -26, .02, .4); put(fx, load(O('rubber'), 0, .9), h + .1, -26, .03, .3); put(fx, load(B('cloth'), 9, 1.4), o, -25, .03, .5, -.3); put(fx, load(A1('boom'), 0, 2.2), o, -20, .01, 1.4); [(put(fx, load(O('drag'), .5, .6), o + s, -24, .02, .3), put(fx, load(O('rubber'), 0, .9), o + s, -25, .03, .3)) for s in (.85, 1.55)]
    Q.play(fx, S['walk'], LONG, NEAR, [(0, 2), (word(4, 4), 2), (word(4, 5), -4), (S['chase'], -5), (S['last'], -9), (S['turn'], -11)])
    hush((bed, fx), at('pull', A.PULL), at('pull', A.PULL) - T1[14] - .05)
    master(bed, fx, voices(D, L, VO, T0, N), TMP)
if __name__ == '__main__': main(__file__, frame, cut, mix, TMP, OUT)
