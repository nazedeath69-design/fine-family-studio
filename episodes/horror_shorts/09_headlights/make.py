# The Whistler, Part 3: timeline, question, notes and sound. Commands: see engine/short.py main()
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D] + [os.path.join(D, p) for p in ('../08_umbrella', '../07_quiet', '../06_pole_41', '../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
from engine.short import *
import shots as A, whistle as Q
TMP = os.environ.get('HS_TMP', '/tmp/hs09'); OUT = f'{D}/headlights.mp4'
L, VO, T0, T1 = timeline(D, [.12, .40, .45, .50, .40, .55, .50, .50, .55, .55, .60, .95, .75, 1.35, .60])
word = lambda i, n: T0[i] + VO[i]['words'][n][1]
END = T1[14] + 3.0
cut = cuts([('lights', 0), ('long', T0[1] - .20), ('rule', T0[2] - .25), ('inside', T0[3] - .25), ('belt', T0[4] - .20), ('row', T0[5] - .30), ('longer', T0[6] - .25), ('waiting', T0[7] - .25), ('thought', T0[8] - .25), ('run', T0[9] - .25), ('switch', T0[10] - .25), ('needs', T0[11] - .25), ('slam', T0[12] - .30), ('off', word(12, 4) - .05), ('town', T0[13] - .30), ('know', T0[14] - .30)], END)
S = {n: a / FPS for n, a, b in cut}; LEN = {n: (b - a) / FPS for n, a, b in cut}; NF = cut[-1][2]
CAP = [(a, min([b] + [x for x in S.values() if a + .1 < x]), *r) for a, b, *r in captions(L, VO, T0, T1)]
q = lambda n, *k: [(s - S[n], getattr(A, c)) for s, c in k]
WARP = dict(belt=q('belt', (word(4, 6) - .05, 'BELT')), waiting=q('waiting', (word(7, 6) - .05, 'WAIT')), switch=q('switch', (word(10, 3) + .1, 'TOUCH'), (T1[10] + .20, 'TWIST')), slam=q('slam', (word(12, 1), 'HIT')), off=q('off', (word(12, 4) + .30, 'OFF')), town=q('town', (word(13, 7), 'BRUSH')), know=q('know', (T1[14] + .70, 'BACK')))
pts = lambda n: tuple(zip((0, 0), *WARP.get(n, []), (LEN[n], 1)))
at = lambda n, u: S[n] + float(np.interp(u, *pts(n)[::-1]))
def shot(name, t, T): return getattr(A, name)(min(float(np.interp(t, *pts(name))) * T, T - .5 / FPS), T)
def big(img, y, text, col, t, size=24):
    if t < 0: return img
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; bold(d, round((W - d.textlength(text, fnt(size, True))) / 2), y + round(6 * (1 - min(1, t / .12))), text, size, col, 3); return np.array(im)
DARK = at('off', A.OFF + .26); LIT = at('know', A.BACK)
ALIVE = [(0, (0, 3)), (S['long'], (3,)), (word(2, 3), ()), (DARK, (0, 1, 2, 3, 4, 5, 6)), (LIT, ())]   # quiet: he is here. The lights are out: far away again. Two lights: here
NEAR = [(.5, .9, 0), (S['long'] + .25, 1.5, 3)]; LONG = Q.notes(ALIVE, DARK + .1, LIT - .05); LONG = [(s, min(d, LIT - s), i) for s, d, i in LONG]
HE = word(11, 0)
def frame(i):
    name, a, b = next(c for c in cut if c[1] <= i < c[2]); t = (i - a) / FPS; now = i / FPS; img = shot(name, t, (b - a) / FPS).copy(); Y = (255, 214, 120)
    if name == 'lights': img = big(big(img, 30, 'WHO TURNED', Y, now + .2), 58, 'THEM ON?', Y, now + .2)
    else: img = Q.hud(img, now, ALIVE, NEAR + LONG, 34)
    if name == 'needs' and now - HE < 1.9: img = big(img, 62, 'HE DID', Y, now - HE, 32)
    if name == 'know' and now > SAY: return mark(big(big(img, 68, 'WILL THEY', Y, now - SAY), 96, 'LET ME IN?', Y, now - SAY), 456)
    y = 372 if name in ('inside', 'belt', 'switch', 'slam', 'run', 'off') else 308; return caption(mark(img, y + 24), now, CAP, y)
SAY = LIT + .75
def mix():
    N = round(NF / FPS * SR); bed, fx = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); E = f'{D}/../../horror_long'; K_ = f'{D}/../../../skills/fine-family-studio/assets'
    A1 = lambda n: f'{D}/../01_never_wait_alone/sfx/{n}.mp3'; B = lambda n: f'{D}/../02_now_there_are_two/sfx/{n}.mp3'; O = lambda n: f'{E}/02_the_operator/sfx/{n}.mp3'; P = lambda n: f'{E}/01_the_passenger/sfx/{n}.mp3'; Z = lambda n: f'{D}/../07_quiet/sfx/{n}.mp3'
    beat = load(f'{K_}/sfx/p1/heartbeat.mp3'); heart = lambda a, b, db: put(fx, beat[:round((b - a) * SR)], a, db, .3, .1); hum = load(f'{K_}/sfx/pw_hum.wav', 0, 8.)
    tog = lambda t, db=-20, pan=0.: put(fx, load(O('toggle'), 0, .4), t, db, .003, .1, pan)
    put(bed, load(P('wind_trees'), 4, END), 0, -30, .02, .05); put(bed, load(A1('drone'), 4, END), 0, -35, .02, .3); put(bed, load(P('leaves'), 0, 6.), S['long'], -36, .5, 1.)
    for a, b in ((0, S['rule']), (S['row'], S['thought']), (S['run'], S['switch']), (at('needs', .10), at('needs', .43)), (at('needs', .64), at('slam', A.HIT)), (S['off'], at('off', A.OFF)), (LIT, END)): put(bed, hum[:round((b - a) * SR)], a, -33, .05, .08)   # the lamps
    tog(.0); put(fx, load(O('creak_slow'), .5, 2.4), .5, -31, .2, .6, -.3); put(fx, load(A1('boom'), 0, 1.6), at('inside', .5), -29, .1, 1.); put(fx, load(A1('boom'), 0, 1.8), .02, -24, .004, 1.3); put(fx, load(A1('hit'), .25, 2.), S['long'] + .1, -28, .01, 1.5)
    put(bed, load(B('strings'), 0, S['run'] - S['inside']), S['inside'], -34, 2.5, .3); put(fx, load(B('cloth'), 9, .7), at('belt', A.BELT) - .05, -26, .01, .3, .3); put(fx, load(O('rubber'), 0, .9), at('belt', A.BELT) + .15, -28, .03, .3, .3); put(fx, load(O('creak_slow'), 1, 1.6), at('inside', .06), -30, .1, .5, .3)
    for i, u in enumerate((.16, .34, .46, .56)): tog(at('row', u), -23 - 1.5 * i, -.3 + .1 * i); put(fx, load(A1('boom'), 0, 1.2), at('row', u), -29, .004, .8, -.2)
    put(fx, load(A1('boom'), 0, 2.2), at('waiting', A.WAIT), -21, .05, 1.5); heart(S['waiting'] + .3, S['run'], -28)
    foot = [load(Z('sneakers'), s - .05, .42) for s in (.18, .86, 1.54, 2.22, 2.90, 3.56, 4.26, 4.98)]; n = 3 / 11; go_ = lambda a, b, db: [put(fx, foot[i % 8], a + i * n, db - i % 2, .005, .12) for i in range(int((b - a) / n))]; go_(S['run'], S['switch'], -23); go_(S['off'], S['town'], -23); heart(S['run'], S['switch'], -25); heart(S['slam'], S['town'], -25); put(bed, load(B('strings'), 2, S['slam'] - S['run']), S['run'], -31, .6, .2)
    tog(at('switch', A.TWIST), -19); put(fx, load(A1('boom'), 0, 1.4), at('switch', A.TWIST) + .05, -23, .004, 1.); tog(at('slam', A.HIT), -16); put(fx, load(A1('hit'), .25, 1.8), at('slam', A.HIT), -22, .004, 1.3)
    put(fx, load(O('twist'), 0, 1.4), at('switch', .06), -29, .1, .4, .2); put(fx, load(A1('hit'), .25, 2.4), at('switch', A.TOUCH), -23, .004, 1.6)
    for u in (.10, .64): tog(at('needs', u), -22); put(fx, load(A1('boom'), 0, 1.6), at('needs', u), -24, .004, 1.1)
    tog(at('needs', .43), -24)
    for i in range(4): tog(at('off', A.OFF + .07 * i), -19 - i, -.3 + .1 * i)
    for a, b in ((at('town', A.BRUSH), at('town', .96)), (S['know'], at('know', .40))): put(fx, load(P('paint'), 0, max(.5, b - a)), a, -28, .05, .2)
    tog(LIT, -20); put(fx, load(A1('boom'), 0, 2.2), LIT + .02, -21, .01, 1.5); heart(LIT, END, -28); Q.play(fx, DARK + .1, LONG, NEAR, [(0, 2), (S['town'], 1), (END, 1)])
    hush((bed, fx), at('switch', A.TOUCH), at('switch', A.TOUCH) - T1[9] - .05)
    master(bed, fx, voices(D, L, VO, T0, N), TMP)
if __name__ == '__main__': main(__file__, frame, cut, mix, TMP, OUT)
