# The Whistler's tune, three versions: python3 tune.py  -> 1_lullaby.mp3, 2_calling.mp3, 3_walk_home.mp3, 4_lullaby_heavy.mp3 = the one we use (needs whistle_src.mp3)
# One breath of the real recording carries each phrase; it is read slower or faster so that it sings our notes, so lips and wobble stay real.
import numpy as np, subprocess, os
SR = 44100; os.chdir(os.path.dirname(os.path.abspath(__file__)))
SRC = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'whistle_src.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
TAKES = [(.22, 2.67, 1568), (16.91, 2.72, 1568), (13.4, 2.46, 1562)]   # start, length, pitch of the held notes
N = dict(zip('C C# D D# E F F# G G# A A# B'.split(), range(12)))
def _pitch(st, ln):   # slow drift of the singer (0.3 s average), so the notes are in tune and the quick wobble stays
    H, W = 441, 4096; w = np.hanning(W); o = []
    for i in range(int((st + ln) * SR / H) + 1):
        p = SRC[i * H:i * H + W]; m = np.abs(np.fft.rfft(np.pad(p, (0, W - len(p))) * w)); lo, hi = 125, 200; k = lo + np.argmax(m[lo:hi]); a, b, c = np.log(m[k - 1:k + 2] + 1e-9); o.append((k + .5 * (a - c) / (a - 2 * b + c - 1e-9)) * SR / W)
    x = np.arange(len(o)) * H + W / 2; o = np.array(o); k = np.hanning(31); i0 = max(0, int((st * SR - W / 2) / H) + 3); o[:i0] = o[i0]
    return x, np.convolve(np.pad(o, 15, 'edge'), k / k.sum(), 'valid')
hz = lambda n: 440 * 2 ** ((N[n[:-1]] + 12 * (int(n[-1]) - 4) - 9) / 12)
# phrases of (note, seconds); seven notes each
TUNES = {
    '1_lullaby':   [[('A5', .95), ('F5', .95), ('G5', .5), ('E5', 1.5)], [('F5', .95), ('D5', .95), ('C#5', 2.3)]],     # a cradle song that stops one note before home
    '2_calling':   [[('D5', .8), ('A5', 1.9)], [('G#5', .8), ('F5', 1.5)], [('E5', .7), ('D#5', .7), ('D5', 2.2)]],     # someone calling a name across a field, then sliding down
    '3_walk_home': [[('D5', .42), ('F#5', .42), ('A5', .85), ('B5', .42), ('A5', 1.1)], [('F5', .9), ('D5', 2.2)]],     # cheerful, until the sixth note is wrong
}
TUNES['4_lullaby_heavy'] = TUNES['1_lullaby']   # the director, 26 Dec 2026: slower, heavier, much creepier
HEAVY = dict(tr=-5, slide=.24, sag=.9)          # five half steps lower, lips slide slowly, the last note sinks
def phrase(notes, take, tr=0, slide=.085, sag=0, octave=0):
    st, ln, f0 = TAKES[take]; T = sum(d for _, d in notes); n = int((T + .12) * SR); t = np.arange(n) / SR
    f = np.zeros(n); g = np.ones(n); a = 0
    for i, (nn, d) in enumerate(notes):
        f[int(a * SR):] = np.log2(hz(nn)) + tr / 12 + octave
        if i: g *= 1 - .45 * np.exp(-((t - a) / .035) ** 2)      # the tongue between two notes
        a += d
    k = np.hanning(int(slide * SR)); k /= k.sum(); f = np.convolve(np.pad(f, len(k) // 2, 'edge'), k, 'valid')[:n]   # lips slide, they don't jump
    if sag: u = np.clip((t - (T - notes[-1][1] * .72)) / (notes[-1][1] * .72), 0, 1); f += -sag / 12 * u ** 2 + .22 / 12 * u * np.sin(2 * np.pi * 3.4 * t)   # a slow shake grows while it sinks
    f -= .055 * np.exp(-t / .06)                                 # and scoop up into the first note
    pos = np.cumsum(2 ** f / f0); px, pf = _pitch(st, ln)
    for _ in range(6): pos = np.cumsum(2 ** f / np.interp((st + .04) * SR + pos, px, pf)); assert pos[-1] < (ln - .08) * SR, ('breath too short', notes, pos[-1] / SR)
    y = np.interp(st * SR + .04 * SR + pos, np.arange(len(SRC)), SRC)
    return y / np.sqrt((y ** 2).mean()) * g * np.clip(t / .07, 0, 1) ** 1.3 * np.clip((T + .12 - t) / .32, 0, 1) ** 1.2
def filt(x, lo, hi):
    F = np.fft.rfft(x, 2 * len(x)); w = np.fft.rfftfreq(2 * len(x), 1 / SR); return np.fft.irfft(F / (1 + (w / hi) ** 4) / (1 + (lo / np.maximum(w, 1)) ** 4))[:len(x)]
def tune(name, drop=(), stretch=None):
    big = name == '4_lullaby_heavy'; stretch = stretch or (1.55 if big else 1.); out = np.zeros(int(20 * SR)); a = .1; k = 0
    for i, p in enumerate(TUNES[name]):
        p = [(n, d * stretch) for n, d in p]; y = phrase(p, i % 3, **HEAVY | dict(sag=.9 * i)) if big else phrase(p, i % 3); b = 0
        if big: y = y + .3 * phrase(p, (i + 1) % 3, **HEAVY | dict(sag=1.6 * i), octave=-1)[:len(y)]   # something larger whistles along, one octave below
        for n, d in p:
            if k in drop: s, e = int(b * SR), int((b + d) * SR); m = np.ones(len(y)); m[s:e] = 0; w = np.hanning(2205); y = y * np.convolve(m, w / w.sum(), 'same')
            b += d; k += 1
        s = int(a * SR); out[s:s + len(y)] += y; a += sum(d for _, d in p) + (.75 if big else .42)
    assert k == 7, name; return out[:int((a + .1) * SR)]
def air(x, wet, size, seed):   # open country: a few late echoes and a dark tail
    r = np.random.default_rng(seed); n = int(size * SR); t = np.arange(n) / SR; ir = r.standard_normal((2, n)) * np.exp(-t * 6.9 / size) * np.clip(t / .05, 0, 1)
    for c in (0, 1):
        ir[c] = filt(ir[c], 250, 1800); ir[c] /= np.sqrt((ir[c] ** 2).sum())
        for d, v in ((.31 + .02 * c, .5), (.58 - .03 * c, .3)): ir[c][int(d * SR)] += v
    L = len(x) + n; return np.stack([np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir[c], L), L) for c in (0, 1)]) * wet + np.pad(x, (0, n)) * (1 - wet)
def far_away(name): big = name == '4_lullaby_heavy'; return air(filt(tune(name), 90 if big else 200, 2600 if big else 3500), .5 if big else .42, 5. if big else 3.2, 1)
def demo(name):
    db = lambda v: 10 ** (v / 20)
    far = far_away(name); mid = air(filt(tune(name, (1, 4)), 90, 4500), .25, 1.6, 2) * db(-8); near = filt(tune(name, (1, 2, 3, 4, 5)), 90, 6000); near = np.stack([near * .35, near]) * db(-14)
    y = np.zeros((2, 60 * SR)); a = int(.5 * SR); E = 0
    for part, gap in ((far, -1.2), (mid, -.2), (near, .5)): y[:, a:a + part.shape[1]] += part; E = a + part.shape[1]; a = E + int(gap * SR)
    y = y[:, :E]; y *= db(-3) / np.abs(y).max()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-b:a', '256k', name + '.mp3'], input=y.T.astype(np.float32).tobytes(), check=True); print(name, round(y.shape[1] / SR, 1), 's')
if __name__ == '__main__':
    for n in TUNES: demo(n)
