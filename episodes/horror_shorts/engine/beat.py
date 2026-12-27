# Music and picture on one grid: 128.6 beats a minute = 14 frames a beat, 7 a half beat, 56 a bar. Music: nyctophobia.mp3 (CC BY 4.0). The six effects are the director's own file, not in the repo (music/CREDITS.md).
#   GAP = BT.gaps(D, GAP, LEAD, lo, hi)   before timeline(): moves the pauses between lines a little, so every cut (= start of line i + LEAD[i]) falls next to a half beat and the film can end on a beat; then cuts([(n, BT.half(t)) ...])
#   BT.half(t) (= on)                       the nearest half beat, for a reveal or a cut inside a line
#   mu = BT.music(N, [(second, BT.BOX | BT.DRUMS | None, dB), ...], end)  then hush((bed, fx, mu), ...) and master(bed + BT.under(mu, fx, vo), fx, vo, TMP);  BT.cue(fx, 'stab', second, dB)
import os, json, numpy as np
from engine.short import load, put, SR
M = os.path.dirname(os.path.abspath(__file__)) + '/../music'; BEAT = 14 / 30; HALF = BEAT / 2; MUSIC, SFX = f'{M}/nyctophobia.mp3', f'{M}/director_sfx.m4a'
LOUD = 1.55   # one knob for the music in every Short
BOX, DRUMS = 160, 32; LAYER = {BOX: (64, .85), DRUMS: (128, .85)}   # first beat in the file of the music box alone, and of the same tune over drums: how many beats, how loud
half = lambda t: round(t / HALF) * HALF
on = half
def gaps(D, GAP, LEAD, lo, hi, least=.10, bar=.4):   # bar = the price of not ending on a whole bar. new pauses, as near to the wished ones as the beat allows. lo, hi = how long the film may go on after the last line's file ends
    dur = [v['dur'] for v in json.load(open(f'{D}/voice/words.json'))]; ways = [(0., GAP[0] + dur[0], [GAP[0]])]   # (cost, end of the line, pauses)
    for g, l, d in zip(GAP[1:], LEAD[1:], dur[1:]):
        new = {}
        for cost, t, o in ways:
            for e in (-.09, -.06, -.03, 0, .03, .06, .09):   # the cut may come a little earlier or later before the line; make.py rounds it to the same half beat
                for k in range(int((t + l) / HALF) - 1, int((t + l) / HALF) + 13):
                    s = k * HALF - l + e
                    if s - t >= least: x = (cost + abs(s - t - g) + abs(e) / 2 + .06 * (k % 2), s + d, o + [s - t]); q = round(x[1], 3); new[q] = min(new.get(q, x), x)
        ways = sorted(new.values())[:600]
    ends = [(c + (bar if k % 4 else 0), o) for c, t, o in ways for k in range(80) if lo <= k * BEAT - t <= hi]; assert ends, 'no pauses fit the beat'; return min(ends)[1]
def order(WARP, pts): assert all(x < y for n in WARP for row in pts(n) for x, y in zip(row, row[1:])), {n: pts(n) for n in WARP}   # moving the reveals must not swap two of them or push one out of its shot
def music(N, SECT, end):   # SECT = [(second, layer or None, dB)]. The tune plays on from section to section; layer = BOX (the music box alone) or DRUMS (the same tune over drums). A 4th value True: a drum hit lands on that second
    x = load(MUSIC, af=f'rubberband=tempo={60 / BEAT / 140:.5f}:pitch={2 ** (1 / 12):.5f}:pitchq=quality'); at = lambda b: round((.013 * 140 * BEAT / 60 + b * BEAT) * SR)   # 140 beats a minute played 8 % slower, one semitone up: there it clashes least with the whistle
    k = {l: g * LOUD / np.sqrt((x[at(l):at(l + n)] ** 2).mean()) for l, (n, g) in LAYER.items()}; mu = np.zeros((N, 2), np.float32); b0 = a0 = 0.
    for (a, layer, db, *hit), z in zip(SECT, [s[0] for s in SECT[1:]] + [end]):
        b = b0 + (a - a0) / BEAT; b = 8 * round(b / 8) if hit else b; a0, b0 = a, b; b %= 32   # the tune repeats every 32 beats
        while layer is not None and z - a > .001:   # from the top again when the layer is over
            d = min(z - a, (LAYER[layer][0] - b) * BEAT); s = at(layer + b); put(mu, x[s:s + round(d * SR) + 2400] * k[layer] * 10 ** (db / 20), a, None, .012, .05); a += d; b = 0
    return mu
FX = dict(riser=(.1, 2.80, 2.76), stab=(2.92, 4.53, 2.95), timpani=(4.65, 6.75, 5.62), swell=(6.88, 8.69, 7.40), creak=(8.83, 11.36, 8.9), tadam=(11.48, 13.62, 11.68))   # the director's six effects: start, end, and the moment that has to hit
def cue(bus, name, t, db, pan=0.): a, b, c = FX[name]; put(bus, load(SFX, a, b - a), t - c + a, db, .004, .05, pan)
def box(x, n): c = np.cumsum(np.pad(x.astype(np.float64), (n // 2 + 1, n - n // 2 - 1))); return (c[n:] - c[:-n])[:len(x)] / n if n < len(c) else x * 0   # running mean, as np.convolve(x, ones(n) / n, 'same') but fast
def under(mu, fx, vo):   # the music steps back for a voice (4 dB, and 5 more in master) and for anything loud among the effects (up to 5 dB)
    env = lambda x, at_: np.clip(box(np.sqrt(np.maximum(0, box((x ** 2).mean(1), 2400))), 7200) / at_, 0, 1); return mu * ((1 - .37 * env(vo, .05)) * (1 - .44 * env(fx, .09)))[:, None].astype(np.float32)
