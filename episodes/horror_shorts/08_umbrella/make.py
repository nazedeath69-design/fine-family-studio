# The Whistler, Part 2: timeline, question, the notes that go out in the corner of your eye, and sound. Commands: see engine/short.py main()
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D] + [os.path.join(D, p) for p in ('../07_quiet', '../06_pole_41', '../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
from engine.short import *
import road as A, whistle as Q
TMP = os.environ.get('HS_TMP', '/tmp/hs08'); OUT = f'{D}/umbrella.mp4'
L, VO, T0, T1 = timeline(D, [.12, .40, .25, .55, .40, .45, .45, .55, .35, .40, .60, .75, .75, .55, .55, .60])
word = lambda i, n: T0[i] + VO[i]['words'][n][1]
END = T1[15] + 2.6
cut = cuts([('lamp', 0), ('runs', T0[1] - .20), ('blink', T0[3] - .25), ('cross', T0[4] - .20), ('shade', T0[5] - .25), ('point', T0[6] - .25), ('past', T0[7] - .30), ('note', T0[8] - .20), ('reach', T0[10] - .30), ('gone', T0[11] - .20), ('nobody', T0[12] - .30), ('many', T0[13] - .30), ('warn', T0[14] - .25), ('still', T0[15] - .30)], END)
S = {n: a / FPS for n, a, b in cut}; LEN = {n: (b - a) / FPS for n, a, b in cut}; NF = cut[-1][2]
CAP = [(a, min([b] + [x for x in S.values() if a + .1 < x]), *r) for a, b, *r in captions(L, VO, T0, T1)]
q = lambda n, *k: [(s - S[n], getattr(A, c)) for s, c in k]
WARP = dict(blink=q('blink', (word(3, 1) + .30, 'SHUT')), cross=q('cross', (word(4, 4) - .05, 'OVER')), shade=q('shade', (word(5, 5), 'LEGS')), point=q('point', (word(6, 4) + .1, 'LIFT')), past=q('past', (word(7, 4) - .05, 'PAST')), reach=q('reach', (word(10, 5) - .05, 'GRAB')), gone=q('gone', (word(11, 4) - .10, 'VANISH')), many=q('many', (word(13, 2) + .1, 'HARD')))
pts = lambda n: tuple(zip((0, 0), *WARP.get(n, []), (LEN[n], 1)))
at = lambda n, u: S[n] + float(np.interp(u, *pts(n)[::-1]))
def shot(name, t, T): return getattr(A, name)(min(float(np.interp(t, *pts(name))) * T, T - .5 / FPS), T)
def big(img, y, text, col, t, size=24):
    if t < 0: return img
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; bold(d, round((W - d.textlength(text, fnt(size, True))) / 2), y + round(6 * (1 - min(1, t / .12))), text, size, col, 3); return np.array(im)
# he comes nearer all the time, and nobody in the picture says so until line 9
ALIVE = [(0, (0, 1, 2, 3, 4, 5, 6)), (S['blink'], (0, 2, 3, 5, 6)), (S['cross'] + .8, (0, 3, 5, 6)), (S['shade'] + 1., (0, 3, 6)), (S['point'], (0, 3)), (S['past'], (3,)), (S['reach'], ())]
LONG = Q.notes(ALIVE, .3, S['past'] - .3); NEAR = [(word(9, 6) - .1, 1.5, 3), (END - 1.35, 1.35, 3)]; ALIVE += [(END - 1.35, (3,))]
def frame(i):
    name, a, b = next(c for c in cut if c[1] <= i < c[2]); t = (i - a) / FPS; now = i / FPS; img = shot(name, t, (b - a) / FPS).copy(); Y = (255, 214, 120)
    if name == 'lamp': img = big(big(img, 30, 'WHO IS', Y, now + .2), 58, 'HOLDING IT?', Y, now + .2)
    else: img = Q.hud(img, now, ALIVE, LONG + NEAR, 34)
    if name == 'still' and now > SAY: return mark(big(big(img, 54, 'HE IS', Y, now - SAY, 16), 76, 'BEHIND ME', Y, now - SAY), 328)
    return caption(mark(img, 330), now, CAP, 308)   # above his head: he stands at the bottom
SAY = T1[15] + .55
def mix():
    N = round(NF / FPS * SR); bed, fx = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); E = f'{D}/../../horror_long'; K_ = f'{D}/../../../skills/fine-family-studio/assets'
    A1 = lambda n: f'{D}/../01_never_wait_alone/sfx/{n}.mp3'; B = lambda n: f'{D}/../02_now_there_are_two/sfx/{n}.mp3'; O = lambda n: f'{E}/02_the_operator/sfx/{n}.mp3'; P = lambda n: f'{E}/01_the_passenger/sfx/{n}.mp3'; Z = lambda n: f'{D}/../07_quiet/sfx/{n}.mp3'
    beat = load(f'{K_}/sfx/p1/heartbeat.mp3'); heart = lambda a, b, db: put(fx, beat[:round((b - a) * SR)], a, db, .3, .1); hard = at('many', A.HARD); thin = at('nobody', .5)
    put(bed, load(P('rain_out'), 3, thin + .7), 0, -27, .02, 1.); put(bed, load(P('rain_out'), 14, END - S['many'] + .2), S['many'] - .2, -29, .3, .05); put(bed, load(P('rain_out'), 30, END - hard + .3), hard - .3, -23, .7, .05); put(bed, load(A1('drone'), 4, END), 0, -35, .02, .3)
    for a, b in ((S['runs'], S['blink']), (S['shade'], S['point']), (S['nobody'], thin)): put(bed, load(P('rain_shelter'), 5, b - a + .2), a - .1, -31, .1, .15)   # drops on the cloth
    put(fx, load(A1('boom'), 0, 1.8), .02, -26, .004, 1.3); put(fx, load(B('cloth'), 9, .5), at('blink', A.SHUT) - .15, -32, .05, .2); put(fx, load(A1('hit'), .25, 2.), at('blink', A.SHUT) + .12, -26, .01, 1.5)
    foot = [load(Z('sneakers'), s - .05, .42) for s in (.18, .86, 1.54, 2.22)]; [put(fx, foot[i % 4], S['cross'] + .06 + .30 * i, -27, .005, .12) for i in range(4)]; put(fx, load(A1('boom'), 0, 1.6), at('cross', A.OVER), -27, .01, 1.2)
    put(bed, load(B('strings'), 0, S['reach'] - S['shade']), S['shade'], -35, 2.5, .3); put(fx, load(O('creak_slow'), 1, 1.8), at('point', A.LIFT) - .3, -31, .1, .6); heart(S['past'], S['reach'], -28); put(fx, load(A1('boom'), 0, 2.), at('note', .45), -25, .05, 1.5, -.3)
    put(fx, load(O('twist'), 0, 1.4), S['reach'] + .3, -30, .1, .4, .2); put(fx, load(O('rubber'), 0, .9), at('reach', A.GRAB) - .1, -27, .03, .3); put(fx, load(B('cloth'), 9, 1.6), at('reach', A.GRAB) + .35, -27, .05, .5); put(fx, load(A1('hit'), .25, 2.4), at('gone', A.VANISH), -24, .004, 1.8); put(fx, load(P('drops'), 0, 1.4), at('gone', A.VANISH) + .1, -28, .02, .5)
    put(bed, load(B('strings'), 4, END - S['nobody']), S['nobody'], -34, 1., .1); put(fx, load(A1('boom'), 0, 2.4), hard, -23, .01, 1.8); [put(fx, load(O('creak_slow'), .5 + i * .4, 1.), S['still'] + .05 + .16 * i, -33, .05, .4, p) for i, p in enumerate((-.4, .4, -.1, .2))]
    put(fx, load(A1('boom'), 0, 2.2), at('still', .42), -22, .3, 1.4); heart(S['still'] + .4, END, -28); Q.play(fx, .3, LONG, NEAR, [(0, 1), (S['blink'], 0), (S['cross'], -4), (S['shade'], -7), (S['point'], -10), (S['past'], -13)])
    master(bed, fx, voices(D, L, VO, T0, N), TMP)
if __name__ == '__main__': main(__file__, frame, cut, mix, TMP, OUT)
