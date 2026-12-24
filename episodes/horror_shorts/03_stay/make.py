# Stay (Never Wait Alone, Part 3): timeline, HUD and sound. Commands: see engine/short.py main()
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D] + [os.path.join(D, p) for p in ('..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
from engine.short import *
TMP = os.environ.get('HS_TMP', '/tmp/hs03'); OUT = f'{D}/stay.mp4'
L, VO, T0, T1 = timeline(D, [.15, .25, .50, 1.0, .40, .55, .45, .40, .50, .45, 1.45, .40, 1.25, 1.3, 1.90, .75, .80])
word = lambda i, n: T0[i] + VO[i]['words'][n][1]   # when word n of line i starts
SEAT = word(6, 6)                                    # "There was one seat left"
cut = cuts([('hook', 0), ('rise', T0[2] - .25), ('count', T0[3] - .55), ('left', T0[5] - .35), ('full', T0[6] - .25), ('away', T0[7] - .2), ('bell', T0[8] - .25), ('ring', T0[9] - .25), ('hats', T0[10] - .5), ('driver', T0[11] - .2),
            ('late', T0[12] - 1.05), ('hundred', T0[13] - 1.1), ('two', T0[14] - .4), ('home', T0[15] - .35), ('road', T0[16] - .4)], T1[16] + 3.2)
S = {n: a / FPS for n, a, b in cut}; LEN = {n: (b - a) / FPS for n, a, b in cut}; NF = cut[-1][2]; CAP = captions(L, VO, T0, T1)
WIDE = ('rise', 'left', 'late', 'home', 'road')
MOD = dict(hook='door', bell='door', ring='door', rise='counter3', count='counter3', hundred='counter3', left='past', full='past', away='past', hats='hats', driver='hats', late='reunion', two='reunion', home='leaving', road='leaving')
PRESS = T1[9] - S['ring'] - .05                      # the bell answers the last word
WARP = {'full': (SEAT - S['full'] - .1, .5), 'ring': (PRESS, .45)}       # {shot: (second in the edit, share of T in the art)}: a moment in the art that has to fall on a word
STEPS = (.92, 1.66, 2.50, 3.18, 4.14, 5.24, 6.40, 7.36); HATS = (.38, .66); HAT_ON = .44; RESTS = .60
def shot(name, t, T):
    f = getattr(__import__(MOD[name]), name)
    if name in WARP: s, q = WARP[name]; q *= T; t = t / s * q if t < s else q + (t - s) / (T - s) * (T - q)
    return f(min(t, T - .5 / FPS), T)
def frame(i):
    name, a, b = next(c for c in cut if c[1] <= i < c[2]); t = (i - a) / FPS; T = (b - a) / FPS; now = i / FPS; img = shot(name, t, T).copy()
    if name != 'hook':
        past = name in ('left', 'full', 'away'); a = S['left'] if past else S['rise'] if now < S['left'] else S['bell'] if now < S['road'] else S['road'] - 9   # typed again when the time changes
        img = hud(img, '68 YEARS AGO' if past else 'MORNING' if name == 'home' else 'NIGHT 42' if name == 'road' else 'NIGHT 41', f"WAITING: {1 if past else 2 if name in ('home', 'road') else 4 if now >= S['late'] else 3}", now - a, name in ('late', 'home') and t < 1)
    y = 368 if name in WIDE else 300; return caption(mark(img, y + 22), now, CAP, y)
def mix():
    N = round(NF / FPS * SR); bed, fx = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); X = lambda n: f'{D}/sfx/{n}.mp3'; A = lambda n: f'{D}/../01_never_wait_alone/sfx/{n}.mp3'; B = lambda n: f'{D}/../02_now_there_are_two/sfx/{n}.mp3'; P = lambda n: f'{D}/../../horror_long/01_the_passenger/sfx/{n}.mp3'; Q = f'{D}/../../../skills/fine-family-studio/assets'
    END = NF / FPS; beat = load(f'{Q}/sfx/p1/heartbeat.mp3'); heart = lambda a, b, db: put(fx, beat[:round((b - a) * SR)], a, db, .3, .1); at = lambda n, q: S[n] + q * LEN[n]
    # beds: cold wind; dread until the memory; rain 68 years ago; the bus; the piano comes in with "Sorry I'm late"
    put(bed, load(A('wind'), 10, S['left'] + .2), 0, -41, .02, .4); put(bed, load(P('snow_night'), 10, END - S['bell']), S['bell'], -42, .4, .04); put(bed, load(A('drone'), 4, S['left'] + .3), 0, -32, .02, .6)
    put(bed, load(P('rain_shelter'), 10, S['bell'] - S['left'] + .3), S['left'] - .15, -29, .3, .4); put(bed, load(P('bus_idle'), 1, S['bell'] - S['left']), S['left'], -35, .6, .5)
    put(bed, load(P('bus_idle'), 0, S['rise'] + .1), 0, -33, .02, .3); put(bed, load(P('bus_idle'), 3, S['late'] - S['bell'] + .4), S['bell'], -36, .4, .7); put(bed, load(B('strings'), 0, S['late'] - S['hats'] + .5), S['hats'], -34, 1, .8)
    put(bed, load(f'{Q}/music/sad_piano_long.mp3', 0, at('road', .56) - S['late'] + 1.2), S['late'] - .1, -24, .02, 1.8)
    # hook: the door folds; it stands up
    put(fx, load(A('hit'), .25, 3.2), -.1, -23, .002, 2); put(fx, load(A('creak'), 1, 2.2), .25, -32, .05, .4, .3); put(fx, load(A('bus_door')), at('hook', .9) - 1.05, -25, .02, .2); heart(1., S['rise'], -30)
    put(fx, load(B('bench'), 0, 1.3), at('rise', .05), -28, .05, .4, .3); put(fx, load(B('bones'), 0, 1.7), at('rise', .28), -27, .05, .5, .3); put(fx, load(A('creak'), 3.25, .9), at('rise', .46), -27, .02, .2, .2); put(fx, load(A('boom'), 0, 2), at('rise', .6), -25, .005, 1.4)
    # the count: each stroke flares, each old group wakes
    import counter3
    for q in counter3.SAY: put(fx, load(B('sizzle')), at('count', q), -31, .01, .3)
    for i, q in enumerate(counter3.WAKE): put(fx, load(B('sizzle')), at('count', q), -36 + i, .04, .3, (-.3, .3, -.3, .3)[i])
    heart(S['count'], S['left'], -29); put(fx, load(A('boom'), 0, 1.6), S['left'] - .02, -28, .005, 1.2)
    # the bell nobody rang
    put(fx, load(X('bus_bell')), S['ring'] + PRESS - .06, -17, .002, .3); put(fx, load(X('bus_bell'), af='lowpass=f=2600,aecho=0.7:0.6:180|340:0.35|0.2'), S['ring'] + PRESS - .02, -30, .01, .5)
    put(fx, load(X('coats'), 0, 2.2), at('hats', .06), -32, .1, .6); put(fx, load(X('coats'), 4, 1.6), at('hats', .2), -35, .1, .5, -.4); put(fx, load(A('boom'), 0, 1.6), at('hats', HATS[0]), -26, .005, 1.2); put(fx, load(B('cloth'), 9, 1.1), at('hats', HATS[1]), -27, .05, .4)
    put(fx, load(B('cloth'), 6, 1.), at('driver', HAT_ON), -30, .05, .3); heart(S['bell'], S['ring'] + PRESS - .1, -30)
    # off the bus, the bench, home, the road
    put(fx, load(X('snow_steps'), 2, 1.6), S['late'] - .35, -29, .03, .3); put(fx, load(B('bench'), 0, 1.3), at('two', .1), -31, .05, .4, .2); put(fx, load(B('cloth'), 3, .9), at('two', RESTS), -33, .05, .3, .2)
    put(fx, load(P('bus_open')), at('home', .28) - .9, -28, .05, .2); put(fx, load(A('bus_away'), 13, LEN['home'] * .6 + 1.4), at('home', .44), -28, .15, 1.2)
    for i, q in enumerate((.057, .143, .23, .316, .402, .488, .574, .66)): put(fx, load(X("snow_steps"), STEPS[i] - .1, .45), at('road', q) - .05, -30 - 1.1 * i, .01, .12, .08 * (-1) ** i)
    ring = lambda t, db: put(fx, load(f'{D}/../../horror_long/02_the_operator/sfx/bell.mp3', 0, 2.2, af='highpass=f=300,lowpass=f=1500,aecho=0.8:0.6:120|260|430:0.4|0.28|0.18'), t, db, .02, .8, .25)
    ring(at('road', .57), -26); ring(at('road', .57) + 2.05, -23)
    master(bed, fx, voices(D, L, VO, T0, N), TMP)
if __name__ == '__main__': main(__file__, frame, cut, mix, TMP, OUT)
