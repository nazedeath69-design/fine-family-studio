# The Whistler's seven notes, for every Short: a row of notes on the screen and the same notes in the sound. What is dark is not played, what is played is lit.
# ALIVE = [(second, slots that are left)]; NOTES = [(start, length, slot)]
from engine.px import *
from engine.short import put, SR
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); TUNE = f'{D}/../../horror_long/03_shadow/tune'
DUR = [d * 1.55 for d in (.95, .95, .5, 1.5, .95, .95, 2.3)]; OFF = [.1 + sum(DUR[:i]) + .75 * (i > 3) for i in range(7)]; PASS = OFF[6] + DUR[6] + .55
def alive(ALIVE, t): return ([()] + [k for a, k in ALIVE if a <= t])[-1]
def notes(ALIVE, t0, t1, n=5): return [x for x in ((t0 + PASS * p + OFF[i], DUR[i], i) for p in range(n) for i in range(7)) if x[2] in alive(ALIVE, x[0]) and x[0] < t1]   # whole passes over all shots from t0 to t1
def hud(img, now, ALIVE, NOTES, y0=58):
    a = [t for t, _ in ALIVE if t <= now][-1]; k = alive(ALIVE, now); prev = alive(ALIVE, a - .02); img = img.copy(); img[y0 - 22:y0 + 12, 58:212] = (img[y0 - 22:y0 + 12, 58:212] * .22).astype(np.uint8); snd = [i for s, d, i in NOTES if s <= now < s + d]
    for i in range(7):
        on = i in k; x, y = 68 + 20 * i, y0 - 2 * (i in snd); c = (255, 226, 150) if i in snd else (232, 168, 84) if on else (255, 84, 66) if i in prev and now - a < .5 and k else (52, 62, 76)
        img[y:y + 4, x:x + 6] = c; img[y + 1:y + 3, x - 1:x + 7] = c; img[y - 14:y + 1, x + 5:x + 7] = c; img[y - 14:y - 11, x + 5:x + 10] = c; img[y - 11:y - 9, x + 8:x + 11] = c
    return img
def play(bus, t0, passes, near, level):   # level = [(second, dB)], how loud he is: this is the rule of the story, it must be heard. passes = notes(...) from t0 on, the first pass far away, the others nearer; near = single notes, dry, in his right ear
    sys.path.insert(0, TUNE); w = os.getcwd(); import tune as TU; os.chdir(w); full = TU.tune('4_lullaby_heavy', (), 1.55); tt = np.arange(len(full)) / TU.SR   # sung once; a dark note is cut out of it
    only = lambda on: full * np.prod([np.clip(np.maximum(OFF[i] - tt, tt - OFF[i] - DUR[i]) / .025 + .5, 0, 1) for i in range(7) if i not in on] + [np.ones(len(tt))], 0)
    def lay(y, at_, db, pan=0., n=None):   # 44.1 -> 48 kHz
        y = np.stack([np.interp(np.arange(int(y.shape[1] * SR / TU.SR)) * TU.SR / SR, np.arange(y.shape[1]), c) for c in y], 1).astype(np.float32); y = y if n is None else y[:round(n * SR)]; put(bus, y / np.sqrt((y ** 2).mean()) * 10 ** (db / 20), at_, None, .01, .4, pan)
    out, bus = bus, np.zeros_like(bus)
    for p in range(9):
        s = t0 + PASS * p; mine = [x for x in passes if s <= x[0] < s + PASS]
        if mine: far = p == 0; y = TU.air(TU.filt(only({i for _, _, i in mine}), 90, 2600 if far else 4500), .5 if far else .25, 5. if far else 1.6, 1 + p); lay(y, s, -19, 0. if far else .25, max(a + d for a, d, _ in mine) - s + .5)
    out += bus * (10 ** (np.interp(np.arange(len(bus)) / SR, *zip(*level)) / 20))[:, None].astype(np.float32)
    for a, d, i in near: y = TU.filt(only({i}), 90, 6000)[int((OFF[i] - .03) * TU.SR):int((OFF[i] + d) * TU.SR)]; bus = out; lay(np.stack([y * .25, y]), a, -29 if i == 0 else -27, .3)
