# Music and picture on one grid: ominous phonk at 90 BPM = 20 frames a beat, 10 a half beat, 80 a bar. Only real recordings (music/CREDITS.md).
#   GAP = BT.gaps(D, GAP, LEAD, lo, hi)   before timeline(): moves the pauses between lines a little, so every cut (= start of line i + LEAD[i]) falls next to a half beat and the film can end on a beat; then cuts([(n, BT.half(t)) ...])
#   BT.on(t), BT.half(t)                   the nearest half beat (on: or quarter beat, if that is nearer to the word) for a reveal or a cut inside a line
#   mu = BT.music(N, [(second, first beat of the recording, dB, cowbell dB or None), ...], end)  then hush((bed, fx, mu), ...) and master(bed + BT.under(mu, fx, vo), fx, vo, TMP)
import os, json, numpy as np
from engine.short import load, put, SR
M = os.path.dirname(os.path.abspath(__file__)) + '/../music'; HALF = 1 / 3; BEAT = 2 / 3
LOUD = 1.35   # one knob for the music in every Short: about 17 dB under the voice (measured from 150 to 4000 Hz)
CALM, DROP = 0, 16   # beats in ominous.mp3: its quiet opening, and where the whole beat is in
half = lambda t: round(t / HALF) * HALF
def on(t): a = half(t); return a if abs(a - t) <= .1 else round(t / (HALF / 2)) * HALF / 2
def gaps(D, GAP, LEAD, lo, hi, least=.10):   # new pauses, as near to the wished ones as the beat allows. lo, hi = how long the film may go on after the last line's file ends
    dur = [v['dur'] for v in json.load(open(f'{D}/voice/words.json'))]; ways = [(0., GAP[0] + dur[0], [GAP[0]])]   # (cost, end of the line, pauses)
    for g, l, d in zip(GAP[1:], LEAD[1:], dur[1:]):
        new = {}
        for cost, t, o in ways:
            for e in (-.12, -.08, -.04, 0, .04, .08, .12):   # the cut may come a little earlier or later before the line; make.py rounds it to the same half beat
                for k in range(int((t + l) / HALF) - 1, int((t + l) / HALF) + 9):
                    s = k * HALF - l + e
                    if s - t >= least: x = (cost + abs(s - t - g) + abs(e) / 2 + .06 * (k % 2), s + d, o + [s - t]); q = round(x[1], 3); new[q] = min(new.get(q, x), x)
        ways = sorted(new.values())[:600]
    ends = [(c + (.4 if k % 4 else 0), o) for c, t, o in ways for k in range(80) if lo <= k * BEAT - t <= hi]; assert ends, 'no pauses fit the beat'; return min(ends)[1]
def order(WARP, pts): assert all(x < y for n in WARP for row in pts(n) for x, y in zip(row, row[1:])), {n: pts(n) for n in WARP}   # moving the reveals must not swap two of them or push one out of its shot
def music(N, SECT, end):   # first beat None = plays on from the section before; otherwise it starts there with a first beat of a bar of the recording
    r = lambda p, more='': f'aresample=48000,rubberband=pitch={2 ** (p / 12):.6f}{more}'
    low = load(f'{M}/ominous.mp3', af=r(7) + ',highpass=f=38,lowpass=f=140,lowpass=f=140'); mid = load(f'{M}/ominous.mp3', af=r(-5) + ',highpass=f=140,highpass=f=140,lowpass=f=5000')   # D minor -> A minor: the sub seven up (55 Hz), the rest five down, under the whistle
    bell = load(f'{M}/cowbell.mp3', af=r(-6, f':tempo={90 / 85:.6f}') + ',highpass=f=150,lowpass=f=3200'); n = round(8 * BEAT * SR); bell = np.resize(np.pad(bell, ((0, max(0, n - len(bell))), (0, 0)))[:n], (n * 8, 2))
    ref = mid[round(DROP * BEAT * SR):]; k = LOUD / np.sqrt((ref ** 2).mean()); lk = 1.9 * LOUD / np.sqrt((low[round(DROP * BEAT * SR):] ** 2).mean()); bk = 1.25 * LOUD / np.sqrt((bell ** 2).mean()); mu = np.zeros((N, 2), np.float32)
    a0 = b0 = 0
    for (a, b, db, cow), z in zip(SECT, [s[0] for s in SECT[1:]] + [end]):
        b = b0 + (a - a0) / BEAT if b is None else b; a0, b0 = a, b
        if db is None: continue   # no music here
        m = round((z - a) * SR); s = round(b * BEAT * SR); x = (low[s:s + m] * lk + mid[s:s + m] * k) * 10 ** (db / 20); assert len(x) >= m - 9, ('recording too short', a, b)
        if cow is not None: x = x + bell[:len(x)] * bk * 10 ** (cow / 20)
        put(mu, x, a, None, .004, .012)
    return mu
def box(x, n): c = np.cumsum(np.pad(x.astype(np.float64), (n // 2 + 1, n - n // 2 - 1))); return (c[n:] - c[:-n])[:len(x)] / n if n < len(c) else x * 0   # running mean, as np.convolve(x, ones(n) / n, 'same') but fast
def under(mu, fx, vo):   # the music steps back for a voice (4 dB, and 5 more in master) and for anything loud among the effects (up to 5 dB)
    env = lambda x, at_: np.clip(box(np.sqrt(np.maximum(0, box((x ** 2).mean(1), 2400))), 7200) / at_, 0, 1); return mu * ((1 - .37 * env(vo, .05)) * (1 - .44 * env(fx, .09)))[:, None].astype(np.float32)
