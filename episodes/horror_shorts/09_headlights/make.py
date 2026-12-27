# The Whistler, Part 3: timeline, question and answer, the notes in the corner of your eye, and sound. Commands: see engine/short.py main()
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D] + [os.path.join(D, p) for p in ('../08_umbrella', '../07_quiet', '../06_pole_41', '../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
from engine.short import *
from engine import light as V, beat as BT
import shots as A, whistle as Q
TMP = os.environ.get('HS_TMP', '/tmp/hs09'); OUT = f'{D}/headlights.mp4'
LEAD = [0, -.16, -.20, 0, -.20, -.22, -.25, -.28, -1.23, -.55, -.30, -.16]   # the cut comes this long before the line
L, VO, T0, T1 = timeline(D, BT.gaps(D, [0.1, 0.13, 0.12, 0.29, 0.29, 0.28, 0.33, 0.33, 1.25, 2.01, 0.38, 0.15], LEAD, .08, .36, bar=0))
word = lambda i, n: T0[i] + VO[i]['words'][n][1]   # when word n of line i starts
END_ = BT.BEAT * (1 + round((T1[11] + .22) / BT.BEAT))   # one beat more: the last line is quick, his shadow needs the time
cut = cuts([(n, BT.half(t)) for n, t in [('open_', 0), ('driver', T0[1] - .16), ('dash', T0[2] - .20), ('flee', T1[2] - .12), ('longer', word(3, 4) - .10), ('waiting', T0[4] - .20), ('catch', T0[5] - .22), ('back', T0[6] - .25), ('switch', T0[7] - .28), ('again', T0[8] - 1.23), ('slam', T1[8] + .02), ('dark', T0[9] - .55), ('away', word(9, 2) - .10), ('town', T0[10] - .30), ('know', T0[11] - .16)]], END_)   # every cut on a half beat
S = {n: a / FPS for n, a, b in cut}; LEN = {n: (b - a) / FPS for n, a, b in cut}; NF = cut[-1][2]
CAP = [(a, min([b] + [x for x in S.values() if a + .1 < x]), *r) for a, b, *r in captions(L, VO, T0, T1)]
q = lambda n, *k: [(s - S[n], c if isinstance(c, float) else getattr(A, c)) for s, c in k]; to = lambda n, u: BT.on(S[n] + u * LEN[n])   # a reveal inside a shot -> its nearest beat
WARP = dict(back=q('back', (to('back', A.TURN), 'TURN')), slam=q('slam', (to('slam', A.HIT), 'HIT'), (to('slam', A.WON), 'WON')), waiting=q('waiting', (BT.on(word(4, 6)), 'WAIT')), switch=q('switch', (BT.on(word(7, 3)), 'GRIP')), open_=q('open_', (BT.on(word(0, 6)), 'ROLL')), again=q('again', (BT.half(word(8, 0) + .12), 'IN'), (BT.on(word(8, 5)), 'NEED')), away=q('away', (BT.on(word(9, 4) - .10), 'BACKS')), dark=q('dark', (S['dark'] + BT.HALF / 2, 'FADE')), town=q('town', (BT.on(word(10, 6) + .20), 'BLACK')), know=q('know', (BT.on(word(11, 1) + .12), 'LAMP')))   # {shot: [(second in the edit, share of T in the art)]}
pts = lambda n: tuple(zip((0, 0), *WARP.get(n, []), (LEN[n], 1)))
at = lambda n, u: S[n] + float(np.interp(u, *pts(n)[::-1]))   # share of T in the art -> second in the video
BT.order(WARP, pts)
def shot(name, t, T): return getattr(A, name)(min(float(np.interp(t, *pts(name))) * T, T - .5 / FPS), T)
def big(img, y, text, col, t, size=24):   # one line of a question, coming up from below
    if t < 0: return img
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; bold(d, round((W - d.textlength(text, fnt(size, True))) / 2), y + round(6 * (1 - min(1, t / .12))), text, size, col, 3); return np.array(im)
# the seven notes: loud is far, quiet is close. They go out while the car drives him towards the end of his own shadow; without light they all come back
HAT = at('waiting', A.WAIT); OUT_ = at('dark', A.FADE); ALIVE = [(S['driver'], (0, 1, 2, 3, 4, 5, 6)), (S['dash'] + .25, (0, 1, 3, 4, 6)), (S['longer'], (0, 3, 6)), (S['longer'] + .55 * LEN['longer'], (3,)), (HAT, ()), (OUT_ + .10, (0, 1, 2, 3, 4, 5, 6))]
LONG = Q.notes(ALIVE, S['driver'], HAT); HOME = Q.notes(ALIVE, OUT_ + .10, NF / FPS)
def frame(i):
    name, a, b = next(c for c in cut if c[1] <= i < c[2]); t = (i - a) / FPS; now = i / FPS; V.begin(); img = V.grade(shot(name, t, (b - a) / FPS)); Y = (255, 214, 120)
    if name == 'open_': img = big(big(img, 24, 'WHO TURNED', Y, now + .2), 52, 'THEM ON?', Y, now + .2)
    elif name == 'again': img = big(img, 52, 'HE DID.', (255, 120, 92), now - at('again', A.IN) - .05)
    else: img = Q.hud(img, now, ALIVE, LONG + HOME, 34)
    if name == 'back': img = big(big(img, 46, 'WHY RUN', Y, t - .1), 74, 'AT IT?', Y, t - .1)   # the second question, halfway
    return caption(mark(img, 402), now, CAP, 372)
STEP = [.18, .86, 1.54, 2.22, 2.90, 3.56, 4.26, 4.98]   # single steps in sneakers.mp3
def lands(name):   # the seconds in the film at which one of his feet comes down in this shot, read from the picture itself
    o, was, view, me = [], {}, A.view, []; A.view = lambda t, cam, who, *a, **k: (me.append(who), np.zeros((H, W, 3), np.uint8))[1]
    try:
        for i in range(round(LEN[name] * FPS)):
            shot(name, i / FPS, LEN[name]); g = dict(zip(A.B.N, me[-1][2][1:]))
            for f in ('nfl', 'ffl'): o += [S[name] + i / FPS] * (was.get(f, 0) >= 1 > g[f]); was[f] = g[f]
    finally: A.view = view
    return sorted(set(o))
def mix():
    N = round(NF / FPS * SR); bed, fx = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); E = f'{D}/../../horror_long'; K_ = f'{D}/../../../skills/fine-family-studio/assets'; END = NF / FPS
    A1 = lambda n: f'{D}/../01_never_wait_alone/sfx/{n}.mp3'; B = lambda n: f'{D}/../02_now_there_are_two/sfx/{n}.mp3'; O = lambda n: f'{E}/02_the_operator/sfx/{n}.mp3'; P = lambda n: f'{E}/01_the_passenger/sfx/{n}.mp3'
    snd = lambda f, ss, d, t, db, fi=.05, fo=.3, pan=0.: put(fx, load(f, ss, d), t, db, fi, fo, pan); tog = lambda t, db: put(fx, load(O('toggle'), 0, .4), t, db, .003, .1)
    foot = [load(f'{D}/../07_quiet/sfx/sneakers.mp3', s - .05, .42) for s in STEP]
    def walk(n, db): [put(fx, foot[i % 8], a, db - i % 2, .005, .12) for i, a in enumerate(lands(n))]
    engine = lambda ss, a, b, db, fi=.05, fo=.08: put(bed, load(P('bus_idle'), ss, b - a), a, db, fi, fo)   # it runs as long as its lights burn; it stops with them
    put(bed, load(P('wind_trees'), 4, END), 0, -32, .02, .05); put(bed, load(P('leaves'), 0, min(6., END - OUT_)), OUT_, -34, .4, .5)
    tog(0., -18); engine(2, 0, S['driver'], -28, .02); put(bed, load(P('bus_inside'), 3, LEN['driver']), S['driver'], -27, .04, .08); snd(B('cloth'), 9, .5, S['driver'] + .08, -24, .01, .2, .2); snd(O('rubber'), 0, .9, S['driver'] + .25, -26, .05, .3)
    put(bed, load(A1('bus_away'), CHASE, S['waiting'] - S['dash'] + .1), S['dash'], -23, .05, .10); walk('dash', -20); walk('flee', -20); snd(O('drag'), .5, .4, S['dash'] + .28, -24, .01, .2, -.3)
    engine(9, S['waiting'], S['switch'], -33)
    walk('back', -20); snd(O('drag'), .5, .4, at('back', A.TURN), -24, .01, .2, .2)
    put(bed, load(P('bus_inside'), 8, S['again'] - S['switch']), S['switch'], -29, .05, .08); snd(O('rubber'), 0, .9, S['switch'] + .1, -25, .1, .3, .2)
    engine(15, S['again'], S['slam'], -30); a = at('again', A.IN)
    put(bed, load(P('bus_inside'), 12, OUT_ - S['slam']), S['slam'], -25, .05, .05); h = at('slam', A.HIT); snd(O('palm'), 0, .5, h, -19, .003, .2, .2); [tog(at('slam', A.HIT + .4 * k / 3), -25) for k in (1, 2)]; w = at('slam', A.WON); tog(w, -14)
    walk('away', -23)
    b = at('town', A.BLACK); snd(P('paint'), 0, max(.5, b - S['town'] - .1), S['town'] + .1, -25, .05, .15, -.2); l = at('know', A.LAMP); tog(l, -16)
    Q.play(fx, S['driver'], LONG, [], [(0, 2), (S['dash'], 1), (S['longer'], -5), (HAT, -9)]); Q.play(fx, OUT_ + .10, HOME, [], [(0, 3), (S['town'], 4), (END, 5)]); vo = voices(D, L, VO, T0, N)
    c = lambda *a: BT.cue(fx, *a); c('stab', .02, -22); c('swell', at('open_', A.ROLL), -24, .3); c('creak', S['driver'] + .35, -26); c('timpani', S['dash'] - .1, -25); c('stab', S['dash'], -20); c('swell', S['longer'] + .1, -25); c('stab', HAT, -17); c('creak', S['catch'] + .3, -25); c('swell', at('back', A.TURN), -24); c('stab', at('switch', A.GRIP), -21); c('riser', a - .71, -26); c('tadam', a, -15); c('timpani', w, -22); c('swell', b, -25); c('stab', l, -19)   # the director's effects, each on something you see
    mu = BT.music(N, [(0, BT.BOX, -26), (S['dash'], BT.DRUMS, -26, True), (S['waiting'], BT.BOX, -28), (S['back'], BT.DRUMS, -26, True), (S['switch'], BT.BOX, -28), (a, BT.DRUMS, -27, True), (S['dark'], None, 0), (S['away'], BT.BOX, -29), (S['town'], BT.BOX, -32)], END)
    hush((bed, fx, mu), a, .70)
    master(bed + BT.under(mu, fx, vo), fx, vo, TMP)
CHASE = 19.
if __name__ == '__main__': main(__file__, frame, cut, mix, TMP, OUT)
