# Never Hang Up First, Part 1: timeline, HUD and sound. Commands: see engine/short.py main()
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D] + [os.path.join(D, p) for p in ('..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
from engine.short import *
TMP = os.environ.get('HS_TMP', '/tmp/hs04'); OUT = f'{D}/never_hang_up.mp4'
L, VO, T0, T1 = timeline(D, [.02, .55, .50, .85, .75, .65, 1.05, .75, .65])
word = lambda i, n: T0[i] + VO[i]['words'][n][1]   # when word n of line i starts
LOOK = T1[8] + .85                                   # he has turned: what he sees
cut = cuts([('ear', 0), ('cup', word(1, 5) - .08), ('box', T0[2] - .25), ('clock', T0[3] - .25), ('card', T0[4] - .3), ('did', T0[5] - .3), ('coin', T0[6] - .3), ('alone', T0[7] - .35), ('behind', T0[8] - .15), ('turn', LOOK), ('black', LOOK + 4.5)], LOOK + 5.2)
S = {n: a / FPS for n, a, b in cut}; LEN = {n: (b - a) / FPS for n, a, b in cut}; NF = cut[-1][2]; CAP = captions(L, VO, T0, T1)
WIDE = ('box', 'alone'); MOD = dict(ear='face', cup='face', did='face', behind='face', box='box', alone='box', clock='phone', card='phone', coin='phone', turn='glass')
WARP = {'coin': (word(6, 8) - S['coin'], .58), 'alone': (word(7, 6) - S['alone'], .62), 'card': (word(4, 3) - S['card'], .42)}   # {shot: (second in the edit, share of T in the art)}: a moment in the art that has to fall on a word
def shot(name, t, T):
    if name in WARP: s, q = WARP[name]; q *= T; t = t / s * q if t < s else q + (t - s) / (T - s) * (T - q)
    return getattr(__import__(MOD[name]), name)(min(t, T - .5 / FPS), T)
def frame(i):
    name, a, b = next(c for c in cut if c[1] <= i < c[2]); t = (i - a) / FPS; now = i / FPS
    if name == 'black': return np.zeros((H, W, 3), np.uint8)
    img = shot(name, t, (b - a) / FPS).copy()
    if now >= S['box']: img = hud(img, 'NIGHT 42', 'TIME: 3:13', now - S['box'], name == 'clock' and t < 1)   # it never changes
    y = 368 if name in WIDE else 300; return caption(mark(img, y + 22), now, CAP, y)
def mix():
    N = round(NF / FPS * SR); bed, fx = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); A = lambda n: f'{D}/../01_never_wait_alone/sfx/{n}.mp3'; B = lambda n: f'{D}/../02_now_there_are_two/sfx/{n}.mp3'; O = lambda n: f'{D}/../../horror_long/02_the_operator/sfx/{n}.mp3'; Q = f'{D}/../../../skills/fine-family-studio/assets/sfx/p1'
    END = NF / FPS; beat = load(f'{Q}/heartbeat.mp3'); heart = lambda a, b, db: put(fx, beat[:round((b - a) * SR)], a, db, .3, .1); at = lambda n, q: S[n] + q * LEN[n]
    ring = lambda t, db: put(fx, load(O('bell'), 0, 2.2, af='highpass=f=300,lowpass=f=1500,aecho=0.8:0.6:120|260|430:0.4|0.28|0.18'), t, db, .02, .8, .2)
    # beds: wind outside; the open line, close when we are at the receiver, thin when we are out in the fog; dread that stops when he turns round
    put(bed, load(A('wind'), 10, END), 0, -40, .02, .5); put(bed, load(A('drone'), 4, LOOK + .2), 0, -33, .02, .5); wire = np.concatenate([load(O('crackle'), 0, 10.4, af='highpass=f=400,lowpass=f=3200')] * 5)
    for n, a, b in cut: put(bed, wire[:round((b - a) / FPS * SR) + 2400], a / FPS, -46 if n in ('box', 'alone') else -36 if n in ('ear', 'cup', 'did', 'behind') else -41, .02, .05, -.15)
    put(bed, load(B('strings'), 0, LOOK - S['coin']), S['coin'], -36, 1.5, .25)
    # he has just picked it up; the bell of every other night
    put(fx, load(O('hook')), -.25, -27, .002, .3); ring(-1.3, -30); ring(at('box', .02), -29); put(fx, load(A('boom'), 0, 1.8), S['cup'], -27, .01, 1.4)
    import phone
    for q in phone.TICKS: put(fx, load(f'{Q}/clock_tick.mp3', 0, .5), at('clock', q), -25, .002, .2)   # the second hand tries
    put(fx, load(O('hook'), .1, .9), at('card', phone.HOOK), -25, .005, .4); put(fx, load(A('creak'), 3.25, .9), at('card', phone.HOOK) - .1, -33, .05, .3)
    put(fx, load(A('hit'), .25, 3), T1[5] - .1, -26, .01, 2.2)
    c = lambda q: S['coin'] + (WARP['coin'][0] * q / WARP['coin'][1] if q < WARP['coin'][1] else WARP['coin'][0] + (q - WARP['coin'][1]) / (1 - WARP['coin'][1]) * (LEN['coin'] - WARP['coin'][0]))
    for q in phone.PUSH: put(fx, load(O('coin'), .1, .35), c(q), -27, .004, .15)
    put(fx, load(B('cloth'), 9, .8), c(phone.WIPE), -34, .05, .3)
    put(fx, load(O('creak_slow'), 1, 2.6), word(7, 6) - .1, -28, .3, 1., -.35); put(fx, load(A('boom'), 0, 2), word(7, 6) + .15, -27, .05, 1.5)
    heart(S['alone'], LOOK - .1, -29)
    import glass
    put(fx, load(A('hit'), .25, 3), at('turn', glass.SEEN), -23, .15, 2.4); put(fx, load(A('boom'), 0, 2.4), at('turn', glass.SEEN) + .1, -23, .05, 1.8)
    master(bed, fx, voices(D, L, VO, T0, N), TMP)
if __name__ == '__main__': main(__file__, frame, cut, mix, TMP, OUT)
