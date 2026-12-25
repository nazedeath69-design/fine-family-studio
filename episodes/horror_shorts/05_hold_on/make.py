# Never Hang Up First, Part 2 (Hold On): timeline, HUD and sound. Commands: see engine/short.py main()
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D] + [os.path.join(D, p) for p in ('../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
from engine.short import *
TMP = os.environ.get('HS_TMP', '/tmp/hs05'); OUT = f'{D}/hold_on.mp4'
L, VO, T0, T1 = timeline(D, [.02, .30, .45, .50, .50, .45, .30, .40, .35, .65, .55, .45])
word = lambda i, n: T0[i] + VO[i]['words'][n][1]   # when word n of line i starts
ASK = T0[10] + .75                                  # the choice comes up
cut = cuts([('glass', 0), ('listen', T0[1] - .15), ('count', word(1, 5) - .10), ('one', T0[2] - .20), ('shut', word(2, 1) - .06), ('three', word(2, 2) - .06), ('left', T0[3] - .20), ('right', T0[4] - .30), ('both', T0[5] - .20), ('torn', T0[6] - .20), ('beg', T0[7] - .20), ('soothe', T0[8] - .20), ('near', T0[9] - .50), ('hook', T0[10] - .40)], T1[11] + 1.0)
COUNT = [word(i, n) for i in (2, 9, 10) for n in range(3)] + [T0[11]]   # when the child says one to ten
S = {n: a / FPS for n, a, b in cut}; LEN = {n: (b - a) / FPS for n, a, b in cut}; NF = cut[-1][2]; CAP = [(a, min([b] + [x for x in S.values() if a + .1 < x]), *r) for a, b, *r in captions(L, VO, T0, T1)]
WIDE = ('count', 'one', 'three'); MOD = dict(glass='print', listen='near', count='print', one='print', shut='print', three='print', left='two', right='two', both='two', torn='two', beg='plead', soothe='plead', near='near', hook='hang')
art = lambda n: __import__('importlib').import_module(MOD[n])
q = lambda n, *k: [(s - S[n], getattr(art(n), c)) for s, c in k]
WARP = {'glass': q('glass', (word(0, 8), 'YOUR')), 'count': q('count', (word(1, 6), 'IT')), 'both': q('both', (word(5, 2), 'BOTH')), 'torn': q('torn', (word(6, 0) + .1, 'SCARED'), (word(6, 4), 'KIND')), 'near': q('near', (word(9, 0), 'FOUR'), (word(9, 1), 'FIVE'), (word(9, 2), 'SIX')), 'hook': q('hook', (ASK, 'ASK'), (T0[11], 'TEN'))}   # {shot: [(second in the edit, share of T in the art)]}: moments in the art that have to fall on a word
pts = lambda n: tuple(zip((0, 0), *WARP.get(n, []), (LEN[n], 1)))
at = lambda n, u: S[n] + float(np.interp(u, *pts(n)[::-1]))   # share of T in the art -> second in the video
def shot(name, t, T): return getattr(art(name), name)(min(float(np.interp(t, *pts(name))) * T, T - .5 / FPS), T)
def big(img, y, text, col, t):   # one of the two answers, in the colour of the voice that gives it
    if t < 0: return img
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; f = fnt(24, True); d.text((round((W - d.textlength(text, f)) / 2), y + round(6 * (1 - min(1, t / .12)))), text, fill=col, font=f, stroke_width=2, stroke_fill=(5, 8, 14)); return np.array(im)
def counter(img, now):   # how far she has counted; warm when it changes, red on ten
    n = sum(now >= c for c in COUNT); hot = n and now - COUNT[n - 1] < .35; img = img.copy(); img[10:38, 10:104] = (img[10:38, 10:104] * .35).astype(np.uint8)
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; d.text((15, 20), 'COUNT', fill=(206, 222, 220), font=fnt(8)); d.text((54, 15), f'{n}/10', fill=(255, 84, 66) if n == 10 else (255, 190, 96) if hot else (236, 240, 232), font=fnt(16)); return np.array(im)
def frame(i):
    name, a, b = next(c for c in cut if c[1] <= i < c[2]); t = (i - a) / FPS; now = i / FPS; img = shot(name, t, (b - a) / FPS).copy()
    if now >= S['listen']: img = counter(img, now)
    y = 360 if name in WIDE else 300
    if now >= ASK - .05: return caption(mark(big(big(img, 300, 'HANG UP', (120, 190, 255), now - ASK), 338, 'HOLD ON', (120, 232, 170), now - ASK - .35), 398), now, CAP, 376)   # her last numbers small under the choice
    return caption(mark(img, y + 22), now, CAP, y)
def mix():
    N = round(NF / FPS * SR); bed, fx = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); A = lambda n: f'{D}/../01_never_wait_alone/sfx/{n}.mp3'; B = lambda n: f'{D}/../02_now_there_are_two/sfx/{n}.mp3'; O = lambda n: f'{D}/../../horror_long/02_the_operator/sfx/{n}.mp3'; Q = f'{D}/../../../skills/fine-family-studio/assets/sfx/p1'
    END = NF / FPS; beat = load(f'{Q}/heartbeat.mp3'); heart = lambda a, b, db: put(fx, beat[:round((b - a) * SR)], a, db, .3, .1)
    put(bed, load(A('wind'), 10, END), 0, -40, .02, .4); put(bed, load(A('drone'), 4, END), 0, -33, .02, .4); wire = np.concatenate([load(O('crackle'), 0, 10.4, af='highpass=f=400,lowpass=f=3200')] * 4)
    for n, a, b in cut: put(bed, wire[:round((b - a) / FPS * SR) + 2400], a / FPS, -47 if n in ('glass', *WIDE) else -37, .02, .05, -.15)   # the open line, close when we are at the receiver
    put(bed, load(B('strings'), 0, END - S['listen']), S['listen'], -36, 4., .3)
    put(fx, load(O('palm'), 0, .9, af='lowpass=f=900'), 0, -24, .002, .4); put(fx, load(A('boom'), 0, 1.8), 0, -27, .01, 1.4)   # a small hand on the glass
    put(fx, load(A('hit'), .25, 2.2), at('glass', art('glass').YOUR) - .05, -29, .01, 1.8)
    put(fx, load(O('glass'), .07, .4, af='lowpass=f=2600'), S['left'], -33, .01, .3, -.3); put(fx, load(O('glass'), .07, .4, af='lowpass=f=2000'), S['right'], -34, .01, .3, .4); put(fx, load(A('boom'), 0, 2), at('both', art('both').BOTH), -28, .05, 1.5)
    heart(S['torn'], T0[11], -30)
    put(fx, load(A('boom'), 0, 2), at('count', art('count').IT), -26, .05, 1.5)   # there it is
    put(fx, load(O('glass'), .07, .4, af='lowpass=f=2600'), S['beg'], -31, .01, .3, -.3); put(fx, load(O('palm'), 0, .9, af='lowpass=f=900'), S['beg'] + .1, -29, .002, .4, -.3); put(fx, load(O('glass'), .07, .4, af='lowpass=f=2000'), S['soothe'], -34, .01, .3, .4)
    for i, k in enumerate(('FOUR', 'FIVE', 'SIX')): put(fx, load(A('hit'), .25, 2.2), at('near', getattr(art('near'), k)), -31 + 3 * i, .01, 1.8)
    put(fx, load(O('palm'), 0, .9, af='lowpass=f=900'), at('near', art('near').SIX) + .05, -25, .002, .4, .2); put(fx, load(O('creak_slow'), 1, 1.6), at('near', art('near').FIVE), -33, .05, .6, .2)
    put(fx, load(O('creak_slow'), 1, 1.2), S['one'], -36, .1, .5, -.2); put(fx, load(A('hit'), .25, 2.4), S['three'], -24, .01, 2.); put(fx, load(O('creak_slow'), 1, 1.6), S['three'] + .1, -28, .05, .6, .2)
    q = art('hook'); put(fx, load(B('cloth'), 9, .8), S['hook'] + .1, -36, .1, .3, .2); put(fx, load(O('hook'), .1, .9), at('hook', q.DIP), -25, .005, .4); put(fx, load(A('boom'), 0, 2.2), ASK, -28, .02, 1.6)
    put(fx, load(A('hit'), .25, 2.2), T0[11], -21, .01, .9); put(fx, load(O('palm'), 0, .9), T0[11], -20, .002, .4, .3); put(fx, load(O('creak_slow'), 1, .8), T0[11] - .5, -31, .1, .3, .4)   # ten: it is in here
    master(bed, fx, voices(D, L, VO, T0, N), TMP)
if __name__ == '__main__': main(__file__, frame, cut, mix, TMP, OUT)
