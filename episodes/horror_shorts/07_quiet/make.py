# The Whistler, Part 1: timeline, question, the seven notes and sound. Commands: see engine/short.py main()
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D] + [os.path.join(D, p) for p in ('../06_pole_41', '../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
from engine.short import *
import wall as A, whistle as Q
TMP = os.environ.get('HS_TMP', '/tmp/hs07'); OUT = f'{D}/quiet.mp4'
L, VO, T0, T1 = timeline(D, [.10, 2.10, .30, .45, .30, .55, .95, .45, .70, .60, .60, .75, .95, .95, .60, .75])
word = lambda i, n: T0[i] + VO[i]['words'][n][1]   # when word n of line i starts
WH = T1[15] + 1.10; NOTE = 3.6                      # he walks away; his shadow doesn't
cut = cuts([('open_', 0), ('rewind', T1[0] + .55), ('walk', T0[1] - .45), ('fast', T0[2] - .15), ('relief', T0[3] - .20), ('losing', T0[4] - .10), ('leaves', T0[5] - .40), ('lamps', T0[6] - .30), ('hat', T0[8] - .30), ('turn', T0[9] - .25), ('ear', T0[10] - .30), ('stop', T0[11] - .30), ('far', T0[13] - .25), ('here', word(13, 6) - .15), ('hand', T0[14] - .35), ('felt', T0[15] - .35), ('stays', WH - .25)], WH + NOTE)
S = {n: a / FPS for n, a, b in cut}; LEN = {n: (b - a) / FPS for n, a, b in cut}; NF = cut[-1][2]
CAP = [(a, min([b] + [x for x in S.values() if a + .1 < x]), *r) for a, b, *r in captions(L, VO, T0, T1)]
q = lambda n, *k: [(s - S[n], getattr(A, c)) for s, c in k]
WARP = dict(open_=q('open_', (word(0, 2) + .12, 'STOP')), leaves=q('leaves', (word(5, 3) + .05, 'HANG')), lamps=q('lamps', (word(7, 5) - .10, 'SECOND')), ear=q('ear', (word(10, 5), 'NEAR')), stop=q('stop', (T0[12] - .25, 'BEND')), hand=q('hand', (word(14, 5) + .1, 'CLOSE')), felt=q('felt', (T1[15] + .45, 'FREE')))   # {shot: [(second in the edit, share of T in the art)]}
pts = lambda n: tuple(zip((0, 0), *WARP.get(n, []), (LEN[n], 1)))
at = lambda n, u: S[n] + float(np.interp(u, *pts(n)[::-1]))   # share of T in the art -> second in the video
def shot(name, t, T): return getattr(A, name)(min(float(np.interp(t, *pts(name))) * T, T - .5 / FPS), T)
def big(img, y, text, col, t, size=24):   # one line of a question, coming up from below
    if t < 0: return img
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; bold(d, round((W - d.textlength(text, fnt(size, True))) / 2), y + round(6 * (1 - min(1, t / .12))), text, size, col, 3); return np.array(im)

# ---------------------------------------------------------------- the whistle (whistle.py): which of the seven notes are left
ALIVE = [(S['walk'], (0, 1, 2, 3, 4, 5, 6)), (word(3, 4), (0, 2, 3, 5, 6)), (at('leaves', A.HANG), (0, 3, 5, 6)), (at('lamps', A.SECOND), (0, 3, 6)), (S['turn'], (0, 3)), (word(10, 3), (3,)), (word(11, 3), ()), (S['far'], tuple(range(7))), (S['here'], ()), (at('stays', A.HELD), (3,))]   # quiet = here: he hasn't left
LONG = Q.notes(ALIVE, S['walk'], S['turn'] - .4)
NEAR = [(word(10, 0) - .05, .85, 0), (word(10, 3) + .55, 1.5, 3), (at('stays', A.HELD), 1.5, 3)]
def frame(i):
    name, a, b = next(c for c in cut if c[1] <= i < c[2]); t = (i - a) / FPS; now = i / FPS; img = shot(name, t, (b - a) / FPS).copy(); Y = (255, 214, 120)
    if name == 'open_': img = big(big(img, 30, 'WHOSE SHADOW', Y, now + .2), 58, 'IS THAT?', Y, now + .2)
    elif name == 'rewind': img = big(img, 48, '10 MINUTES EARLIER', (214, 232, 236), t - .15, 16)
    else: img = Q.hud(img, now, ALIVE, LONG + NEAR)
    if name == 'stays' and now > ASK: return mark(big(big(img, 372, 'WHY DOES HE WANT', Y, now - ASK, 16), 394, 'MY SHADOW?', Y, now - ASK), 430)
    return caption(mark(img, 402), now, CAP, 372)
ASK = at('stays', A.HELD) - .35
STEP = [.18, .86, 1.54, 2.22, 2.90, 3.56, 4.26, 4.98]   # single steps in sneakers.mp3
def mix():
    N = round(NF / FPS * SR); bed, fx = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); E = f'{D}/../../horror_long'; K_ = f'{D}/../../../skills/fine-family-studio/assets'
    A1 = lambda n: f'{D}/../01_never_wait_alone/sfx/{n}.mp3'; B = lambda n: f'{D}/../02_now_there_are_two/sfx/{n}.mp3'; O = lambda n: f'{E}/02_the_operator/sfx/{n}.mp3'; P = lambda n: f'{E}/01_the_passenger/sfx/{n}.mp3'; X = lambda n: f'{D}/sfx/{n}.mp3'
    END = NF / FPS; beat = load(f'{K_}/sfx/p1/heartbeat.mp3'); heart = lambda a, b, db: put(fx, beat[:round((b - a) * SR)], a, db, .3, .1); hang = at('leaves', A.HANG)
    foot = [load(X('sneakers'), s - .05, .42) for s in STEP]
    def steps(a, b, z, v, db, t0=0.):   # one step of his is 26 z px of way
        n = 26 * z / v; [put(fx, foot[i % 8], a + t0 + i * n, db - (i % 2), .005, .12) for i in range(int((b - a - t0) / n) + 1) if a + t0 + i * n < b - .1]
    put(bed, load(P('wind_trees'), 8, hang - S['walk'] + .1), S['walk'], -33, .15, .06); put(bed, load(A1('drone'), 4, END), 0, -34, .02, 1.); put(bed, load(P('leaves'), 2, hang - S['leaves'] + .05, af='highpass=f=900'), S['leaves'], -36, .1, .03)
    st = at('open_', A.STOP); steps(0, st, A.Z, A.VW, -26, .12); put(fx, load(A1('boom'), 0, 2.), st, -21, .004, 1.4); put(fx, load(O('creak_slow'), 1, 1.6), st + .15, -31, .1, .6, .3)
    put(fx, load(X('rewind'), .4, LEN['rewind']), S['rewind'], -23, .02, .08)
    steps(S['walk'], S['fast'], A.Z, A.VW * 1.04, -27); steps(S['fast'], S['relief'], 1.95, 215, -25); steps(S['relief'], S['losing'], 1.32, 80, -32); steps(S['losing'], S['leaves'], A.Z, 62, -28); steps(at('stays', A.GO), S['stays'] + 2.6, A.Z, A.VW * 1.25, -29); steps(S['lamps'], S['hat'], A.Z, (A.LAMP + 40) / LEN['lamps'], -27)
    put(fx, load(A1('hit'), .25, 2.2), at('lamps', A.SECOND), -28, .01, 1.6, -.2); put(fx, load(A1('boom'), 0, 1.8), S['hat'] + .05, -25, .01, 1.2); put(fx, load(O('twist'), 0, 1.2), S['hat'] + .2, -34, .05, .3)
    put(fx, load(B('cloth'), 9, .7), S['turn'], -30, .03, .3); put(fx, load(f'{K_}/sfx/pw_hum.wav', 0, LEN['turn']), S['turn'], -36, .1, .2); heart(hang + .2, S['turn'], -31); heart(S['ear'], word(11, 3), -27)
    put(bed, load(B('strings'), 0, S['stop'] - S['lamps']), S['lamps'], -36, 3., .4)
    z = at('stop', A.STOP * .62); steps(S['stop'], z, A.Z, A.VW, -27); b = at('stop', A.BEND); put(fx, load(A1('boom'), 0, 2.2), b + .1, -22, .01, 1.6); put(fx, load(O('creak_slow'), .5, 2.4), b + .25, -26, .1, .6, .25); put(fx, load(B('bones'), 0, 1.4), b + .6, -33, .05, .5, .2)
    put(fx, load(f'{E}/03_shadow/tune/lullaby_far.wav', .22, LEN['far']), S['far'], -26, .05, .06); heart(S['here'], S['hand'], -28); put(fx, load(O('twist'), .2, 1.4), S['here'] + .1, -32, .05, .4, -.4)
    put(bed, load(B('strings'), 4, S['stays'] - S['hand']), S['hand'], -33, .6, .15); put(fx, load(O('rubber'), 0, .9), at('hand', A.CLOSE) - .1, -29, .03, .3); put(fx, load(A1('hit'), .25, 2.2), at('hand', A.CLOSE), -27, .01, 1.6)
    put(fx, load(B('cloth'), 9, .8), at('felt', A.FREE), -28, .02, .3); put(bed, load(P('wind_trees'), 20, END - S['stays'] + .4), S['stays'] - .4, -36, .4, .1); put(fx, load(O('rubber'), 0, .9), at('stays', A.HELD) - .15, -30, .03, .3); put(fx, load(A1('boom'), 0, 1.6), at('stays', A.HELD), -23, .01, 1.2); heart(ASK, END, -30)
    Q.play(fx, S['walk'], LONG, NEAR, [(0, 2), (word(3, 3), 2), (word(3, 6), -5), (S['leaves'], -7), (S['lamps'], -9), (S['turn'], -11)])
    master(bed, fx, voices(D, L, VO, T0, N), TMP)
if __name__ == '__main__': main(__file__, frame, cut, mix, TMP, OUT)
