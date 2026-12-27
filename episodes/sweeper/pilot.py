# THE SWEEPER, pilot: hook, the 30 s fight (fight.py), the answer, the promise of the training. python3 pilot.py strip out.png | still T out.png | all out.mp4
from moves import *
import json, wave, film, mixdown as sound
FPS = 30; T0 = 7.0; END = T0 + LEN; MARK = 'THE SWEEPER'; LINE = json.load(open(f'{D}/lines.json')); DUR_ = json.load(open(f'{D}/voice/dur.json'))
SAY = [(.15, 0), (2.45, 1), (5.5, 2), (T0 + when(8.52) + .15, 3), (END + .3, 4), (END + 1.95, 5), (END + 4.45, 6)]; LENGTH = END + 9.7
def loud(i, t):   # 0 shut, 1, 2: the mouth follows the recording
    w = wave.open(f'{D}/voice/{i:02d}.wav'); a = np.abs(np.frombuffer(w.readframes(w.getnframes()), np.int16)).astype(float); r = w.getframerate(); q = a[max(0, int((t - .03) * r)):max(1, int((t + .05) * r))]; return 0 if not len(q) or t < 0 else int(q.mean() > .10 * a.max()) + int(q.mean() > .24 * a.max())
loud = lru_cache(None)(loud); said = {i: t for t, i in SAY}
def whole(u, T): V.begin(); img = view(20 - 10 * u, 0, T); return snow(V.grade(img), T, wind=30)
def ledge(u, T):   # alone up there: the same blow, over and over
    img = peakset(T); L = Layer(); k = MOVES[8][3]; t = (u * 3.1 % 1.0) + .1; a, x = body(L, k, t, 0, 1.15, 'kaen'); L = lift(L, -20, -5); return snow(V.grade(put(img, L, .8)), T, wind=90)
def shot(T):
    if T < 2.35: u = T / 2.35; return wide(.02 + .1 * u, 0, -2, 1.75 + .22 * ease(u), T)
    if T < 5.4: u = (T - 2.35) / 3.05; return close('kaen', u, T, .8, lid=.0 if 1.25 < T - 2.35 < 1.36 else .35, look=-4 * (u < .55), power=.35 * ease((u - .55) / .3), x=-14 + 10 * u, y=2 - 3 * u)
    if T < T0: u = (T - 5.4) / 1.6; return close('gao', u, T, lid=.5, look=3, mouth=loud(2, round(T - said[2], 3)), brow=-.9, x=16 - 12 * u)
    if T < END: return frame(T - T0)
    q = T - END
    if q < 1.7: return close('gao', q, T, .7, lid=1., look=-3, mouth=loud(4, round(T - said[4], 3)), brow=1., x=14 + 2 * q, y=6 + np.sin(T * 34))
    if q < 4.2: m = loud(5, round(T - said[5], 3)); return close('kaen', q, T, .8, lid=.45, look=3, mouth=min(m, 1) or 3 * (T > said[5] + DUR_[5]), power=.3, x=-14 + 5 * (q - 1.7))
    return whole((q - 4.2) / 2.2, T) if q < 6.4 else ledge(q - 6.4, T)
INKS = dict(nar=(246, 240, 222), gao=(255, 176, 150), kaen=(255, 222, 130))
def words(img, T):
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; f = fnt(16, font='PixelifySans.ttf'); tl = lambda x: d.textlength(x, f, features=['-liga'])
    for t, i in SAY:
        if t <= T < t + DUR_[i] + .25:
            ws = LINE[i]['text'].split(); half = [' '.join(ws)]
            if LINE[i]['text'].count('.') > 1 and tl(half[0]) > 420: a, b = (x.strip() for x in LINE[i]['text'].split('. ', 1)); half = [a + '.' if T < t + DUR_[i] * len(a) / len(LINE[i]['text']) else b]; ws = half[0].split()   # two sentences, one after the other
            if tl(half[0]) > 300: half = min(([' '.join(ws[:k]), ' '.join(ws[k:])] for k in range(1, len(ws))), key=lambda p: max(map(tl, p)))
            for j, x in enumerate(half): d.text((round((W - tl(x)) / 2), 246 - 17 * (len(half) - j)), x, fill=INKS[LINE[i]['who']], font=f, features=['-liga'], stroke_width=2, stroke_fill=(5, 8, 14))
    if T > LENGTH - 1.9: g = fnt(24, font='PixelifySans.ttf'); x = 'NEXT: THE MOUNTAIN'; d.text((round((W - d.textlength(x, g)) / 2), 40), x, fill=(255, 226, 140), font=g, stroke_width=2, stroke_fill=(5, 8, 14))
    f = fnt(8, font='PressStart2P-Regular.ttf'); d.text((W - 8 - round(d.textlength(MARK, f)), H - 15), MARK, fill=(210, 208, 194), font=f, stroke_width=1, stroke_fill=(5, 8, 14)); return np.array(im)
final = lambda T: words(shot(T), T)
if __name__ == '__main__':
    c, A_ = sys.argv[1], sys.argv[2:]
    if c == 'part': from film_out import part; part(LENGTH, final, int(A_[0]), A_[1])
    if c == 'still': Image.fromarray(up(final(float(A_[0])), 3)).save(A_[1])
    if c == 'strip': f = [final(t) for t in np.linspace(0, LENGTH - .1, 48)]; Image.fromarray(np.vstack([np.hstack(f[i:i + 6]) for i in range(0, 48, 6)])).save(A_[0])
    if c == 'mix': sound.film_mix(A_[0], LENGTH, T0, SAY, when, start)
    if c == 'all': check(); from film_out import render; render(__file__, 'pilot', LENGTH, final, A_[0], lambda wav: sound.film_mix(wav, LENGTH, T0, SAY, when, start))
