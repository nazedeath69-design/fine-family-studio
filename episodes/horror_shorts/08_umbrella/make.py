# The Whistler, Part 2: timeline, question, the notes that go out in the corner of your eye, and sound. Commands: see engine/short.py main()
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D] + [os.path.join(D, p) for p in ('../07_quiet', '../06_pole_41', '../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
from engine.short import *
import road as A, run as B_, whistle as Q
TMP = os.environ.get('HS_TMP', '/tmp/hs08'); OUT = f'{D}/umbrella.mp4'
L, VO, T0, T1 = timeline(D, [.12, .32, .22, .34, .38, .32, .38, .46, .32, .32, .34, .32, .42, .46, .46, .42, .36, .40, .55])
word = lambda i, n: T0[i] + VO[i]['words'][n][1]
END = T1[18] + 2.3
cut = cuts([('lamp', 0), ('runs', T0[1] - .20), ('blink', T0[3] - .25), ('away', T0[4] - .30), ('front', T0[6] - .15), ('hear', word(7, 3) - .15), ('shade', T0[8] - .25), ('point', T0[9] - .25), ('past', T0[10] - .30), ('note', T0[11] - .20), ('reach', T0[12] - .30), ('gone', T0[13] - .20), ('nobody', T0[14] - .30), ('many', T0[15] - .30), ('warn', T0[16] - .25), ('still', T0[17] - .30), ('mine_', T0[18] - .35)], END)
S = {n: a / FPS for n, a, b in cut}; LEN = {n: (b - a) / FPS for n, a, b in cut}; NF = cut[-1][2]
CAP = [(a, min([b] + [x for x in S.values() if a + .1 < x]), *r) for a, b, *r in captions(L, VO, T0, T1)]
q = lambda n, *k: [(s - S[n], c if isinstance(c, float) else getattr(A, c)) for s, c in k]
WARP = dict(blink=q('blink', (word(3, 1) + .30, 'SHUT')), shade=q('shade', (word(8, 5), 'LEGS')), point=q('point', (word(9, 4) + .1, 'LIFT')), past=q('past', (word(10, 4) - .05, 'PAST')), reach=q('reach', (word(12, 5) - .05, 'GRAB')), gone=q('gone', (word(13, 4) - .10, 'VANISH')), many=q('many', (word(15, 2) + .1, 'HARD')), away=q('away', (word(5, 1), B_.J[0]), (word(5, 4), B_.J[1]), (T1[5] - .15, B_.J[2])), front=q('front', (word(6, 4) - .02, B_.POP)), mine_=q('mine_', (word(18, 5) + .1, B_.GRIP)))
pts = lambda n: tuple(zip((0, 0), *WARP.get(n, []), (LEN[n], 1)))
at = lambda n, u: S[n] + float(np.interp(u, *pts(n)[::-1]))
def shot(name, t, T): return getattr(B_ if name in ('away', 'front', 'mine_') else A, name)(min(float(np.interp(t, *pts(name))) * T, T - .5 / FPS), T)
def big(img, y, text, col, t, size=24):
    if t < 0: return img
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; bold(d, round((W - d.textlength(text, fnt(size, True))) / 2), y + round(6 * (1 - min(1, t / .12))), text, size, col, 3); return np.array(im)
# he comes nearer all the time, and nobody in the picture says so until line 9
ALIVE = [(0, (0, 1, 2, 3, 4, 5, 6)), (S['blink'], (0, 2, 3, 5, 6)), (word(7, 5), (0, 3, 5, 6)), (S['shade'] + 1., (0, 3, 6)), (S['point'], (0, 3)), (S['past'], (3,)), (S['reach'], ())]   # and from then on he is here: silence
LONG = Q.notes(ALIVE, .3, S['past'] - .3); NEAR = [(word(11, 6) - .1, 1.5, 3)]
def frame(i):
    name, a, b = next(c for c in cut if c[1] <= i < c[2]); t = (i - a) / FPS; now = i / FPS; img = shot(name, t, (b - a) / FPS).copy(); Y = (255, 214, 120)
    if name == 'lamp': img = big(big(img, 30, 'WHO IS', Y, now + .2), 58, 'HOLDING IT?', Y, now + .2)
    else: img = Q.hud(img, now, ALIVE, LONG + NEAR, 34)
    if name == 'mine_' and now > SAY: return mark(big(big(img, 54, 'MY SHADOW', Y, now - SAY), 82, 'IS NEXT', Y, now - SAY), 328)
    y = 372 if name in ('shade', 'away', 'mine_') else 308; return caption(mark(img, y + 24), now, CAP, y)   # above his head: he stands at the bottom
SAY = at('mine_', B_.GRIP) + .75
def mix():
    N = round(NF / FPS * SR); bed, fx = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); E = f'{D}/../../horror_long'; K_ = f'{D}/../../../skills/fine-family-studio/assets'
    A1 = lambda n: f'{D}/../01_never_wait_alone/sfx/{n}.mp3'; B = lambda n: f'{D}/../02_now_there_are_two/sfx/{n}.mp3'; O = lambda n: f'{E}/02_the_operator/sfx/{n}.mp3'; P = lambda n: f'{E}/01_the_passenger/sfx/{n}.mp3'
    beat = load(f'{K_}/sfx/p1/heartbeat.mp3'); heart = lambda a, b, db: put(fx, beat[:round((b - a) * SR)], a, db, .3, .1); hard = at('many', A.HARD); thin = at('nobody', .5)
    put(bed, load(P('rain_out'), 3, thin + .7), 0, -27, .02, 1.); put(bed, load(P('rain_out'), 14, END - S['many'] + .2), S['many'] - .2, -29, .3, .05); put(bed, load(P('rain_out'), 30, END - hard + .3), hard - .3, -23, .7, .05); put(bed, load(A1('drone'), 4, END), 0, -35, .02, .3)
    for a, b in ((S['runs'], S['blink']), (at('front', B_.POP), S['hear']), (S['shade'], S['point']), (S['nobody'], thin)): put(bed, load(P('rain_shelter'), 5, b - a + .2), a - .1, -31, .1, .15)   # drops on the cloth
    put(fx, load(A1('boom'), 0, 1.8), .02, -26, .004, 1.3); put(fx, load(B('cloth'), 9, .5), at('blink', A.SHUT) - .15, -32, .05, .2); put(fx, load(A1('hit'), .25, 2.), at('blink', A.SHUT) + .12, -26, .01, 1.5)
    foot = [load(f'{D}/../07_quiet/sfx/sneakers.mp3', s0 - .05, .42) for s0 in (.18, .86, 1.54, 2.22, 2.90, 3.56, 4.26, 4.98)]; n = 3 / 11; [put(fx, foot[i % 8], S['away'] + i * n, -26 - i % 2, .005, .12) for i in range(int((S['front'] - S['away']) / n))]
    for i, j in enumerate(B_.J): put(fx, load(B('cloth'), 9, .5), at('away', j) - .1, -27, .05, .2, -.3); put(fx, load(A1('hit'), .25, 1.8), at('away', j), -25 + 1.5 * i, .01, 1.3)
    put(bed, load(B('strings'), 1, S['front'] - S['away'] + .5), S['away'], -31, .6, .5); put(fx, load(A1('hit'), .25, 2.2), at('front', B_.POP), -20, .004, 1.6); put(fx, load(A1('boom'), 0, 2.2), at('front', B_.POP), -21, .004, 1.6)
    put(bed, load(B('strings'), 0, S['reach'] - S['shade']), S['shade'], -35, 2.5, .3); put(fx, load(O('creak_slow'), 1, 1.8), at('point', A.LIFT) - .3, -31, .1, .6); heart(S['past'], S['reach'], -28); put(fx, load(A1('boom'), 0, 2.), at('note', .45), -25, .05, 1.5, -.3)
    put(fx, load(O('twist'), 0, 1.4), S['reach'] + .3, -30, .1, .4, .2); put(fx, load(O('rubber'), 0, .9), at('reach', A.GRAB) - .1, -27, .03, .3); put(fx, load(B('cloth'), 9, 1.6), at('reach', A.GRAB) + .35, -27, .05, .5); put(fx, load(A1('hit'), .25, 2.4), at('gone', A.VANISH), -24, .004, 1.8); put(fx, load(P('drops'), 0, 1.4), at('gone', A.VANISH) + .1, -28, .02, .5)
    put(bed, load(B('strings'), 4, END - S['nobody']), S['nobody'], -34, 1., .1); put(fx, load(A1('boom'), 0, 2.4), hard, -23, .01, 1.8); [put(fx, load(O('creak_slow'), .5 + i * .4, 1.), S['still'] + .05 + .16 * i, -33, .05, .4, p) for i, p in enumerate((-.4, .4, -.1, .2))]
    put(fx, load(A1('boom'), 0, 2.2), at('mine_', B_.GRIP), -20, .01, 1.4); put(fx, load(O('rubber'), 0, .9), at('mine_', B_.GRIP) - .1, -27, .03, .3); heart(S['still'] + .4, END, -26); heart(S['away'], S['front'], -25); heart(S['front'] + .5, S['hear'], -29); Q.play(fx, .3, LONG, NEAR, [(0, 1), (S['blink'], 0), (word(7, 5), -4), (S['shade'], -7), (S['point'], -10), (S['past'], -13)])
    for u in (.14, .27, .41): put(fx, load(O('rubber'), 0, .9), at('mine_', B_.GRIP + u), -26, .03, .3); put(fx, load(O('drag'), .5, .5), at('mine_', B_.GRIP + u), -25, .02, .3)
    [put(fx, load(A1('hit'), .25, .9), at('many', A.when(i)), -29 + i, .004, .6, (-.3, .3)[i % 2]) for i in range(7)]   # one hit for each of them
    hush((bed, fx), at('front', B_.POP), at('front', B_.POP) - T1[5] - .05)
    master(bed, fx, voices(D, L, VO, T0, N), TMP)
if __name__ == '__main__': main(__file__, frame, cut, mix, TMP, OUT)
