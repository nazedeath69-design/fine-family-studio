# Stay (Never Wait Alone, Part 3), second cut: starts with the thing getting up (plan: ../../V2.md). Art and sounds of the first cut. Commands: see engine/short.py main()
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(D, p) for p in ('..', '../..', '../../cast', '../../01_never_wait_alone', '../../02_now_there_are_two')]
from engine.px import *
from engine.short import *
import counter3, door, past, hats, reunion, leaving, wren
counter3.N = 52   # twice as many drawings of the getting up: it is slower here
TMP = os.environ.get('HS_TMP', '/tmp/hs03v2'); OUT = f'{D}/stay_v2.mp4'
L, VO, T0, T1 = timeline(D, [.03, .58, -.36, .10, .22, .22, .45, .45, .22, 1.02, .62, 1.10, 1.15, 1.55, .62])
word = lambda i, n: T0[i] + VO[i]['words'][n][1]   # when word n of line i starts
RING = word(14, 13) + .10                             # the phone, under "way."
cut = cuts([('rise', 0), ('count', T0[1] - .1), ('look', T0[2] - .1), ('count2', word(2, 4) - .01), ('left', T0[3] - .22), ('full', T0[4] - .2), ('away', T0[5] - .2), ('bus', T0[6] - .32), ('bell', T0[7] - .25), ('ring', T0[8] - .2),
            ('hats', T0[9] - .35), ('driver', T0[10] - .5), ('late', T0[11] - .9), ('hundred', T0[12] - .98), ('two', T0[13] - .38), ('road', T0[14] - .32)], RING + 1.45)
S = {n: a / FPS for n, a, b in cut}; LEN = {n: (b - a) / FPS for n, a, b in cut}; NF = cut[-1][2]; END = NF / FPS
CAP = captions(L, VO, T0, T1); CAP = [(a, min([b] + [a_ / FPS for x in T0 if a < x - .05 for _, a_, b_ in cut if a_ / FPS <= x < b_ / FPS]), l, w) for a, b, l, w in CAP]   # words never stay over the next line's shot
WIDE = ('rise', 'left', 'late', 'road')
RISE = [0, 1.05, 1.42, LEN['rise']], [.36, .58, .75, .96]; UP = lambda t: np.interp(t, *RISE)   # rise: enters where it pushes itself off the bench, at half the first cut's speed: its weight meets the beam on "stood", it stands on "up"
SAY = [T0[1] - S['count'], word(1, 1) - S['count']]  # the two strokes flare on the two numbers
COUNT = lambda t: np.interp(t, [0, *SAY, LEN['count']], [.04, *counter3.SAY, .50])
H = LEN['count2']; HUND = word(2, 8) + .30 - S['count2']; COUNT2 = lambda t: np.interp(t, [0, .55, HUND, H], [.50, .66, .955, 1])   # tilt first, then the old marks wake on "counting to a hundred"
OPEN = lambda t: .02 + .70 * max(0, 1 - t / 1.6) ** 1.4   # the door shot backwards: it opens behind him, he blinks, glances at it, looks at us
SEAT = word(4, 6) - S['full'] - .02; PRESS = word(8, 2) + .30 - S['ring']   # "There was one seat left"; the bell answers "So I did"
ROAD = 7.1; ENTER = max(0, leaving.LIGHT * ROAD - (word(14, 12) - S['road']))   # road at the pace of the first cut, entered later: the red light comes on with "one"
def bend(t, T, s, q): q *= T; return t / s * q if t < s else q + (t - s) / (T - s) * (T - q)   # a moment in the art (share q) falls on second s
def free(f, t, p): t = max(t, 1e-3); return f(t, t / p)   # share p of the art, while snow and breath keep their own clock
def shot(n, t, T):
    if n == 'rise': return counter3.rise(UP(t) * 2.3, 2.3)
    if n == 'count': return free(counter3.count, t + 1, COUNT(t))
    if n == 'count2': return free(counter3.count, t + 1 + S['count2'] - S['count'], COUNT2(t))
    if n == 'look': return counter3.snow(wren.shot_say(t - T, 2.3).copy(), t, 26, 9, 30, 6)   # Part 2: he looks up at it. Only the time before his mouth opens there
    if n == 'bus': return free(door.hook, t, OPEN(t))
    if n == 'road': return leaving.road(t + ENTER, ROAD)
    if n == 'full': t = bend(t, T, SEAT, .5)
    if n == 'ring': t = bend(t, T, PRESS, .45)
    return getattr({'left': past, 'full': past, 'away': past, 'bell': door, 'ring': door, 'hats': hats, 'driver': hats, 'late': reunion, 'two': reunion, 'hundred': counter3}[n], n)(min(t, T - .5 / FPS), T)
def frame(i):
    name, a, b = next(c for c in cut if c[1] <= i < c[2]); t = (i - a) / FPS; now = i / FPS; img = shot(name, t, (b - a) / FPS).copy()
    gone = S['left'] <= now < S['bus']; a = -9 if now < S['left'] else S['left'] if gone else S['bus'] if now < S['road'] else S['road']   # there on frame 1, typed again when the time changes
    img = hud(img, '68 YEARS AGO' if gone else 'NIGHT 42' if name == 'road' else 'NIGHT 41', '' if name == 'road' else f"WAITING: {1 if gone else 4 if now >= S['late'] else 3}", now - a, name == 'late' and t < 1.2)
    y = 360 if name in WIDE else 300; return caption(mark(img, y + 22), now, CAP, y)
def mix():
    N = round(END * SR); bed, fx = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); X = lambda n: f'{D}/../sfx/{n}.mp3'; A = lambda n: f'{D}/../../01_never_wait_alone/sfx/{n}.mp3'; B = lambda n: f'{D}/../../02_now_there_are_two/sfx/{n}.mp3'; P = lambda n: f'{D}/../../../horror_long/01_the_passenger/sfx/{n}.mp3'; Q = f'{D}/../../../../skills/fine-family-studio/assets'
    beat = load(f'{Q}/sfx/p1/heartbeat.mp3'); heart = lambda a, b, db: put(fx, beat[:round((b - a) * SR)], a, db, .3, .1); at = lambda n, q: S[n] + q * LEN[n]
    # beds: cold wind; dread until the memory; rain 68 years ago; the bus; the piano comes in with "Sorry I'm late"
    put(bed, load(A('wind'), 10, S['left'] + .2), 0, -41, .02, .4); put(bed, load(P('snow_night'), 10, END - S['bus']), S['bus'], -42, .4, .04); put(bed, load(A('drone'), 4, S['left'] + .3), 0, -32, .02, .6)
    put(bed, load(P('rain_shelter'), 10, S['bus'] - S['left'] + .3), S['left'] - .15, -29, .3, .4); put(bed, load(P('bus_idle'), 1, S['bus'] - S['left']), S['left'], -35, .6, .5)
    put(bed, load(P('bus_idle'), 3, S['late'] - S['bus'] + .4), S['bus'], -37, .15, .7); put(bed, load(B('strings'), 0, S['late'] - T1[9] + 1.9), T1[9] - 1.4, -34, 1, .8)
    put(bed, load(f'{Q}/music/sad_piano_long.mp3', 0, RING - S['late'] + .5), S['late'] - .1, -24, .02, 1.4)
    # it gets up from frame 1: wood, bones, its antlers against the beam
    z = lambda p: float(np.interp(p, *RISE[::-1]))   # second at which the art is at share p
    put(fx, load(A('hit'), .25, 2.2), -.1, -25, .002, 1.4); put(fx, load(B('bench'), 0, 1.3), -.05, -28, .01, .4, .3); put(fx, load(B('bones'), 0, 1.7), .02, -26, .01, .5, .3); put(fx, load(A('creak'), 3.25, .9), z(.46), -27, .02, .2, .2); put(fx, load(A('boom'), 0, 1.6), z(.6), -25, .005, 1.2); heart(.9, S['left'], -29)
    # the count: each stroke flares, each old group wakes
    for a in SAY: put(fx, load(B('sizzle')), S['count'] + a, -31, .01, .3)
    for i, q in enumerate(counter3.WAKE): put(fx, load(B('sizzle')), S['count2'] + float(np.interp(q, [.66, .955], [.55, HUND])), -36 + i, .04, .3, (-.3, .3, -.3, .3)[i])
    put(fx, load(A('boom'), 0, 1.6), S['left'] - .02, -28, .005, 1.2)
    # the bus: its door opens; the bell nobody rang
    put(fx, load(P('bus_open')), S['bus'] - .10, -25, .02, .3); put(fx, load(A('hit'), .25, 1.8), S['bus'] - .1, -29, .002, 1.4)
    ding = S['ring'] + PRESS - .06; put(fx, load(X('bus_bell'), 0, T0[9] + .1 - ding), ding, -17, .002, .6); put(fx, load(X('bus_bell'), 0, T0[9] + .1 - ding, af='lowpass=f=2600,aecho=0.7:0.6:180|340:0.35|0.2'), ding + .04, -32, .01, .6); heart(S['bus'] + .8, S['ring'] + PRESS - .1, -30)
    # the bell and the coats leave room for "Every hat turned": Whisper misheard it in the first cut
    put(fx, load(X('coats'), 0, 2.2), word(9, 2) + .30, -33, .1, .6); put(fx, load(X('coats'), 4, 1.6), at('hats', .43), -36, .1, .5, -.4); put(fx, load(A('boom'), 0, 1.6), word(9, 2) + .45, -27, .005, 1.2); put(fx, load(B('cloth'), 9, 1.1), at('hats', .66), -27, .05, .4)
    put(fx, load(B('cloth'), 6, 1.), at('driver', .44), -30, .05, .3)
    # off the bus, the bench, the road
    put(fx, load(X('snow_steps'), 2, 1.6), S['late'] - .35, -29, .03, .3); put(fx, load(B('bench'), 0, 1.3), at('two', .1), -31, .05, .4, .2); put(fx, load(B('cloth'), 3, .9), at('two', .60), -33, .05, .3, .2)
    for i, (q, s) in enumerate(zip((.057, .143, .23, .316, .402, .488, .574, .66), (.92, 1.66, 2.50, 3.18, 4.14, 5.24, 6.40, 7.36))):
        if q * ROAD > ENTER: put(fx, load(X('snow_steps'), s - .1, .45), S['road'] + q * ROAD - ENTER - .05, -30 - 1.1 * i, .01, .12, .08 * (-1) ** i)
    put(fx, load(f'{D}/../../../horror_long/02_the_operator/sfx/bell.mp3', 0, 2.2, af='highpass=f=300,lowpass=f=1500,aecho=0.8:0.6:120|260|430:0.4|0.28|0.18'), RING, -23, .02, .8, .25)
    n = round(.3 * SR); bed[-n:] *= np.linspace(1, 0, n)[:, None]; fx[-n:] *= np.linspace(1, 0, n)[:, None]
    master(bed, fx, voices(D, L, VO, T0, N), TMP); os.replace(f'{TMP}/mix.wav', f'{TMP}/m.wav'); subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', f'{TMP}/m.wav', '-af', 'volume=-0.2dB', f'{TMP}/mix.wav'], check=True)   # room for the peaks AAC adds
if __name__ == '__main__': main(__file__, frame, cut, mix, TMP, OUT)
