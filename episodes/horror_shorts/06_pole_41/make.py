# Never Hang Up First, Part 3 (Pole 41): timeline, question, pole counter and sound. Commands: see engine/short.py main()
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D] + [os.path.join(D, p) for p in ('../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
from engine.short import *
TMP = os.environ.get('HS_TMP', '/tmp/hs06'); OUT = f'{D}/pole_41.mp4'
L, VO, T0, T1 = timeline(D, [.12, .35, .45, .45, .35, .45, .95, .35, .35, .40, .55, .40, .45, .60, .50, .50, 1.05, 4.0])
word = lambda i, n: T0[i] + VO[i]['words'][n][1]   # when word n of line i starts
WH = T1[17] + .25                                   # somebody whistles
NOTE = 3.95                                         # the third note of the tune ends here (03_shadow/tune/lullaby_far.wav): never cut inside a note
cut = cuts([('call', 0), ('where', word(0, 5) - .10), ('walk', T0[1] - .20), ('prints', T0[2] - .20), ('ear', T0[3] - .35), ('child', T0[4] - .20), ('search', word(4, 7) - .10), ('follow', T0[5] - .20), ('gone', T0[6] - .20), ('note', T0[7] - .15), ('shoe', T0[9] - .20), ('behind', T0[10] - .40), ('feet', T0[11] - .20),
            ('plate', T0[12] - .25), ('dial', word(12, 7) - .10), ('edith', T0[14] - .25), ('shoes', T0[15] - .25), ('down', T0[16] - .45), ('bye', word(16, 2) - .12), ('dark', T1[16] + .30), ('ring', T1[16] + 1.75), ('listen', T0[17] - .35), ('other', WH - .05), ('last', WH + 1.9)], WH + NOTE)
S = {n: a / FPS for n, a, b in cut}; LEN = {n: (b - a) / FPS for n, a, b in cut}; NF = cut[-1][2]
CAP = [(a, min([b] + [x for x in S.values() if a + .1 < x]), *r) for a, b, *r in captions(L, VO, T0, T1) if not S['where'] - .05 <= a < S['walk'] - .3]   # the question itself stands there in big letters
MOD = dict(call='dial', note='dial', shoe='dial', plate='dial', dial='dial', edith='dial', shoes='dial', walk='woods', prints='woods', search='woods', follow='woods', gone='woods', feet='woods'); WIDE = ('walk', 'search', 'follow', 'gone')
art = lambda n: __import__('importlib').import_module(MOD.get(n, 'self'))
q = lambda n, *k: [(s - S[n], getattr(art(n), c)) for s, c in k]
WARP = dict(prints=q('prints', (word(2, 2), 'PSHOE'), (word(2, 5), 'PBARE')), child=q('child', (word(4, 6) + .05, 'ONCE')), follow=q('follow', (word(5, 6), 'STOP')), note=q('note', (T0[8] - .30, 'WIPE')), shoe=q('shoe', (word(9, 4), 'CLEAR')), feet=q('feet', (word(11, 5), 'FSHOE'), (word(11, 7), 'FBARE')),
            plate=q('plate', (word(12, 1) + .05, 'SEEN')), dial=q('dial', (T0[13] + .05, 'CAME')), where=q('where', (word(0, 9), 'NOW')), bye=q('bye', (word(16, 6), 'ONHOOK')), listen=q('listen', (T0[17], 'VOICE')))   # {shot: [(second in the edit, share of T in the art)]}
pts = lambda n: tuple(zip((0, 0), *WARP.get(n, []), (LEN[n], 1)))
at = lambda n, u: S[n] + float(np.interp(u, *pts(n)[::-1]))   # share of T in the art -> second in the video
def mouth(t):   # Edith's lips in the shot edith: 0 shut, 1 half, 2 open
    t += S['edith'] - T0[14]; k = next((j for j, x in enumerate(VO[14]['words']) if x[1] <= t < x[2]), None); return 0 if k is None else (1, 2, 1, 2, 2, 1, 0)[int((t - VO[14]['words'][k][1]) * 9 + k) % 7]
def shot(name, t, T): u = min(float(np.interp(t, *pts(name))) * T, T - .5 / FPS); f = getattr(art(name), name); return f(u, T, mouth) if name == 'edith' else f(u, T)
def big(img, y, text, col, t, size=24):   # one line of a question, coming up from below
    if t < 0: return img
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; f = fnt(size, True); d.text((round((W - d.textlength(text, f)) / 2), y + round(6 * (1 - min(1, t / .12)))), text, fill=col, font=f, stroke_width=3, stroke_fill=(5, 8, 14)); return np.array(im)
POLES = [('walk', '38'), ('search', '39'), ('follow', '40'), ('gone', '??'), ('plate', '41')]; SEEN = [(S[n] if n != 'plate' else at('plate', art('plate').SEEN), p) for n, p in POLES]
def counter(img, now):   # which pole he is at; warm when it changes, red where one is missing
    a, p = [x for x in SEEN if x[0] <= now][-1]; hot = now - a < .5; img = img.copy(); img[10:38, 10:100] = (img[10:38, 10:100] * .2).astype(np.uint8)
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; d.text((15, 20), 'POLE', fill=(206, 222, 220), font=fnt(8)); d.text((50, 15), p, fill=(255, 84, 66) if p == '??' else (255, 190, 96) if hot or p == '41' else (236, 240, 232), font=fnt(16)); return np.array(im)
def frame(i):
    name, a, b = next(c for c in cut if c[1] <= i < c[2]); t = (i - a) / FPS; now = i / FPS; img = shot(name, t, (b - a) / FPS).copy()
    if FAR + .25 <= now < S['gone'] or name == 'other': img = big(img, 360, '[ WHISTLING ]', (176, 214, 226), now - max(FAR + .25, a / FPS), 16)
    if S['walk'] <= now < S['edith'] and name != 'child': img = counter(img, now)
    if name in ('call', 'where'): img = big(big(img, 322, 'SO WHERE IS', (255, 214, 120), now - .25), 350, 'SHE NOW?', (255, 214, 120), now - .25); return caption(mark(img, 382), now, CAP, 298)
    if name == 'last': img = big(big(img, 304, 'WHO IS', (255, 214, 120), now - ASK), 332, 'WHISTLING?', (255, 214, 120), now - ASK); return mark(img, 364)
    y = 360 if name in WIDE or name == 'other' else 300
    return caption(mark(img, y + 22), now, CAP, y)
FAR = T1[5] - .20                                   # the first time somebody whistles, a long way off
ASK = WH + 2.1
def mix():
    N = round(NF / FPS * SR); bed, fx = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); E = f'{D}/../../horror_long'; Q = f'{D}/../../../skills/fine-family-studio/assets'
    A = lambda n: f'{D}/../01_never_wait_alone/sfx/{n}.mp3'; B = lambda n: f'{D}/../02_now_there_are_two/sfx/{n}.mp3'; O = lambda n: f'{E}/02_the_operator/sfx/{n}.mp3'
    END = NF / FPS; beat = load(f'{Q}/sfx/p1/heartbeat.mp3'); heart = lambda a, b, db: put(fx, beat[:round((b - a) * SR)], a, db, .3, .1)
    down = lambda t, db: (put(fx, load(O('hook'), .1, .5), t - .03, db - 3, .003, .2), put(fx, load(O('click'), 0, .5), t, db, .002, .25))   # a receiver on its hook: real recordings
    put(bed, load(A('wind'), 10, END), 0, -38, .02, .2); put(bed, load(A('drone'), 4, S['dial']), 0, -33, .02, 1.5)
    wire = np.concatenate([load(O('crackle'), 0, 10.4, af='highpass=f=400,lowpass=f=3200')] * 7)
    for n, a, b in cut:   # the open line, only close to the receiver; it is gone when she has hung up
        if a / FPS < S['down']: put(bed, wire[:round((b - a) / FPS * SR) + 2400], a / FPS, -48 if n in WIDE else -42, .02, .05, -.15)
    put(bed, load(B('strings'), 0, S['dial'] - S['ear']), S['ear'], -35, 4., .8); put(bed, load(f'{Q}/music/sad_piano_long.mp3', 0, S['dark'] - T0[13] + .4), T0[13] - .1, -27, .1, 1.)
    put(fx, load(A('boom'), 0, 1.8), 0, -23, .004, 1.4)
    for i in range(6): put(fx, load(O('toggle'), 0, .3), .03 + i * .2, -33, .002, .15)   # her lamps
    put(fx, load(A('hit'), .25, 2.2), S['where'] + .15, -30, .01, 1.8, .4)
    put(fx, load(O('run_mud'), .2, LEN['walk'] + .1, af='atempo=0.8,lowpass=f=5000'), S['walk'], -33, .05, .1); put(fx, load(O('bark'), 0, .8), S['walk'] + .3, -34, .05, .3, .3)
    for c, f, k in (('PSHOE', 'shoe', .1), ('PBARE', 'bare', .4)): put(fx, load(O(f), 1.0, .7), at('prints', getattr(art('prints'), c)), -27, .01, .3)
    put(bed, load(B('rain'), 5, LEN['child'] + .2), S['child'], -31, .05, .1); down(at('child', art('child').ONCE), -23); put(fx, load(A('boom'), 0, 1.6), S['search'], -27, .02, 1.2)
    st = at('follow', art('follow').STOP); put(fx, load(O('shoe'), 3.5, st - S['follow'], af='lowpass=f=1400'), S['follow'], -25, .05, .05, .3); heart(st, S['gone'], -30)   # her steps, not his; then nothing
    put(fx, load(f'{E}/03_shadow/tune/lullaby_far.wav', .22, 3.1, af='lowpass=f=2200,aecho=0.8:0.5:90|170:0.3|0.2'), FAR, -29, .1, .5, .5)
    put(fx, load(A('hit'), .25, 2.4), S['gone'], -26, .01, 2.); put(fx, load(O('swirl'), 0, 1.8), S['gone'] + .3, -33, .05, .4)
    put(fx, load(B('cloth'), 9, .7), at('note', art('note').WIPE) - .1, -30, .05, .3); put(fx, load(O('pencil'), 1., T1[8] - T0[8]), T0[8], -36, .1, .3)
    put(fx, load(f'{E}/01_the_passenger/sfx/leaves.mp3', 1, .9), S['shoe'] + .1, -28, .05, .3); put(fx, load(O('hook'), .1, .7), at('shoe', art('shoe').CLEAR) + .05, -33, .005, .4)
    put(fx, load(A('boom'), 0, 2.2), S['behind'] + .1, -23, .02, 1.6); put(fx, load(O('creak_slow'), 1, 1.4), S['behind'], -30, .05, .5, .4); heart(S['behind'], S['plate'], -28)
    for c, f in (('FSHOE', 'shoe'), ('FBARE', 'bare')): put(fx, load(O(f), 1.0, .9), at('feet', getattr(art('feet'), c)), -21, .01, .4)
    put(fx, load(B('cloth'), 9, .8), S['plate'], -31, .05, .3); put(fx, load(A('hit'), .25, 2.2), at('plate', art('plate').SEEN), -26, .01, 1.8)
    for i in range(8): put(fx, load(O('toggle'), 0, .3), T0[13] + .05 + i * .07, -34, .002, .15)
    down(at('bye', art('bye').ONHOOK), -20)   # she has put it down
    put(fx, load(B('rain'), 5, LEN['bye'] + .2), S['bye'], -33, .05, .1)
    for i in (13, 15): put(fx, load(f'{D}/voice/line{i + 1:02d}.wav', 0, 1.2, af='highpass=f=250'), T0[i], -20, .005, .1, -.05)   # a clean layer under the far line, so her two short lines can be understood
    put(fx, load(O('click'), 0, .6), at('dark', art('dark').OUT), -24, .002, .3); put(fx, load(A('boom'), 0, 2.), at('dark', art('dark').OUT), -29, .02, 1.5)
    bell = load(O('bell'), 0, 1.5, af='highpass=f=400,lowpass=f=4200'); put(fx, bell, S['ring'] + .10, -22, .01, .3, -.4)
    put(fx, load(O('creak_slow'), 1, 1.8), S['other'], -34, .1, .5)
    put(fx, load(f'{E}/03_shadow/tune/lullaby_far.wav', .18, NOTE), WH, -17, .02, .06, .15)   # the Whistler, loud and clear
    master(bed, fx, voices(D, L, VO, T0, N), TMP)
if __name__ == '__main__': main(__file__, frame, cut, mix, TMP, OUT)
