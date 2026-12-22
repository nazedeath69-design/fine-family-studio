# "Inside a cavity" soundtrack: an original drift-phonk loop, A phrygian, 128 BPM, 16 bars = 30 s. Beat 0 is the candy impact (0.45 s), as in GRID in core.js.
#   python3 phonk_theme.py  -> music/phonk_theme.wav (the loop + its first 0.1 s, for the mixer) and beats.js (kick times, the picture punches on them)
# Every bus is a 30 s ring and every filter is circular, so the end always runs into the start.
import os, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(HERE, '..', 'tools'))
import phonk as P
from phonk import SR, N, BEAT, hz, tt
START = .45
# chapters, in beats:  0 drop | 4 teaser | 6 sneaky | 13 acid | 19 enamel | 26 dentin | 32 toothache | 38 drill | 44 filling | 51 sealed | 56 victory | 61 riser | 64 = 0
def sec(b): return START + b * BEAT
def add(bus, x, b, g=1.0): P.put(bus, x, sec(b), g)
def pat(a, b, phases): return [q / 4 for q in range(round(a * 4), round(b * 4)) if q / 4 % 4 in phases]   # 16th grid; phase = beat in the bar
def band(x, lo=0, hi=1e9, order=3):   # circular zero-phase filter
    f = np.fft.rfftfreq(len(x), 1 / SR) + 1e-6; return np.fft.irfft(np.fft.rfft(x) / np.sqrt(1 + (lo / f) ** (2 * order)) / np.sqrt(1 + (f / hi) ** (2 * order)), len(x))
def fade(x, a=.002, r=.02): t = np.arange(len(x)) / SR; return x * np.clip(t / a, 0, 1) * np.clip((len(x) / SR - t) / r, 0, 1)

# ---- tougher instruments ----
def slam():   # kick: deep drop, a mid knock for phones, clipped flat
    t = tt(.3); f = 50 + 210 * np.exp(-t / .018); x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .13)
    return fade(np.clip(2.6 * x + 1.1 * np.sin(2 * np.pi * np.cumsum(330 + 900 * np.exp(-t / .008)) / SR) * np.exp(-t / .022), -1, 1), .0005, .06)
def growl(f, d, to=1.0, lfo=0):   # 808 that glides to `to` x pitch; lfo (Hz) chops it like a drill motor under load
    t = tt(d); fr = f * (1 + 1.5 * np.exp(-t / .025)) * to ** np.clip((t / d - .45) / .4, 0, 1); x = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t / (d * 1.3))
    if lfo: x *= .55 + .45 * np.sign(np.sin(2 * np.pi * lfo * t + .8 * np.sin(2 * np.pi * 3 * t)))
    return fade(np.tanh(4 * x), .002, .04)
def bell(n, d=.34, dirt=2.2):   # layered cowbell: the shared one, a detuned twin and an octave below, driven together
    f = hz(n); return np.tanh(dirt * (.6 * P.cowbell(f, d, 2) + .4 * P.cowbell(f * 1.012, d, 2) + .45 * P.cowbell(f / 2, d, 2.5)))
def snare():   # clap plus a low drum body
    c = P.clap(); t = tt(.26); return np.tanh(1.6 * c + .9 * np.sin(2 * np.pi * np.cumsum(185 + 120 * np.exp(-t / .015)) / SR) * np.exp(-t / .06))
def stab(notes, d):   # short dark power chord
    t = tt(d); return fade(np.tanh(1.5 * sum(np.sign(np.sin(2 * np.pi * hz(n) * k * t)) for n in notes for k in (1, 1.007)) * np.exp(-t / (d * .4))), .002, .05)

# ---- riffs (beat in the bar, note) ----
MAIN = [(0, 'A4'), (.5, 'A4'), (1, 'C5'), (1.25, 'A#4'), (1.75, 'A4'), (2.25, 'E4'), (2.5, 'G4'), (3, 'A#4'), (3.5, 'G4')]
TURN = [(0, 'A4'), (.5, 'A4'), (1, 'E5'), (1.25, 'D5'), (1.75, 'C5'), (2.25, 'A#4'), (2.5, 'A4'), (3, 'G4'), (3.25, 'A#4'), (3.5, 'E4')]
SNEAK = [(0, 'A4'), (.75, 'A#4'), (1.75, 'G4'), (2.5, 'E4')]
ACHE = [(0, 'A4'), (.25, 'A#4'), (.75, 'A4'), (1, 'D#5'), (1.5, 'D5'), (1.75, 'D#5'), (2.25, 'A4'), (2.5, 'A#4'), (3, 'D#4'), (3.5, 'E4')]
WIN = [(0, 'A4'), (.5, 'C5'), (.75, 'E5'), (1.25, 'D5'), (1.75, 'E5'), (2.25, 'G5'), (2.75, 'E5'), (3, 'D5'), (3.5, 'C5')]
bells, low, stabs, tops, kicks = (np.zeros(N) for _ in range(5)); KICKS = []
SLAM, SNARE = slam(), snare()
def riff(a, b, even, odd, g, harmony=0, **k):
    for q in range(round(a * 4), round(b * 4)):
        beat = q / 4
        for p, n in (odd if int(beat // 4) % 2 else even):
            if p == beat % 4:
                add(bells, bell(n, **k), beat, g)
                if harmony: add(bells, P.cowbell(hz(n) * 1.5, .3, 2.5), beat, g * harmony)
def kick(beats, g=1.0):
    for b in beats: add(kicks, SLAM, b, g); KICKS.append((b, g))
def bass(line, g=1.0):
    for b, n, d, *k in line: add(low, growl(hz(n), d * BEAT, *k), b, g)
def claps(beats, g=.6):
    for b in beats: add(tops, SNARE, b, g)
def hats(a, b, step=.5, g=.3):
    for b0 in np.arange(a, b, step): add(tops, P.hat(), b0, g * (1 if b0 % 1 else .6))
def roll(a, b, div, g=.35):   # hat roll that swells
    n = round((b - a) * div)
    for i in range(n): add(tops, P.hat(.04), a + i / div, g * (.5 + .5 * i / n))
def hit(b, notes, d=.5, g=.8): add(stabs, stab(notes, d), b, g)

HARD = (0, .75, 1.5, 2, 2.75, 3.5)
# 0 drop
riff(0, 4, MAIN, TURN, 1); kick(pat(0, 4, HARD)); claps((1, 3)); hats(0, 4); roll(3.5, 4, 8); hit(0, ('A2', 'E3', 'A3'), .7, 1)
bass([(0, 'A1', 1.4), (1.5, 'A1', .5), (2, 'G1', .7), (2.75, 'A#1', 1.2, .944)])
# 4 teaser: one stab, a long dive, a breath
kick((4, 4.75)); hit(4, ('A2', 'D#3', 'A3'), .8, 1.1); bass([(4, 'A1', 1.8, .6)]); claps((5,), .4); riff(5, 6, ACHE, ACHE, .7)
# 6 sneaky: thin and low, room for the sugar
riff(6, 13, SNEAK, SNEAK, .55, d=.2, dirt=1.2); kick(pat(6, 13, (0, 2.5)), .75); claps(pat(6, 13, (3,)), .25); hats(6.5, 13, 1, .22)
bass([(6, 'A1', .5), (8, 'A1', .7), (10.5, 'G1', .5), (12, 'A#1', .8, .944)], .6)
# 13 acid: the bass wakes up
riff(13, 19, SNEAK, MAIN, .75); kick([13] + pat(13.5, 19, (0, 1.5, 2.5)), .9); claps(pat(13, 19, (1, 3)), .4); hats(13, 19, .5, .28); roll(18, 19, 6)
bass([(13, 'A1', 1, .944), (14.5, 'A1', 1.3), (16, 'A1', 1.4), (17.5, 'C2', .5), (18, 'A#1', 1, .944)], .8); hit(13, ('A2', 'E3'), .4, .6)
# 19 enamel: gives way
riff(19, 26, MAIN, TURN, .85); kick([19] + pat(19.5, 26, (0, .75, 2, 2.5))); claps(pat(19, 26, (1, 3)), .5); hats(19, 26, .5, .32); roll(22.5, 23, 8); roll(25, 26, 8)
bass([(19, 'A1', .9), (20, 'A1', 1.4), (21.5, 'A#1', .5), (22, 'G1', 1.7, 1.189), (24, 'A1', 1.4), (25.5, 'C2', .5, .5)], .9); hit(19, ('A2', 'E3'), .45, .8)
# 26 dentin: heavier
riff(26, 32, TURN, MAIN, 1, .25); kick(pat(26, 32, HARD)); claps(pat(26, 32, (1, 3))); hats(26, 32, .5, .34); roll(29.5, 30, 8); roll(31, 32, 8, .45)
bass([(26, 'F1', 1.8, 1.26), (28, 'A1', 1.4), (29.5, 'A1', .5), (30, 'A#1', 1.9, .5)]); hit(26, ('F2', 'C3', 'F3'), .6, .9)
# 32 toothache: tritones, wall of 808
riff(32, 38, ACHE, ACHE, 1.1, .3, dirt=4); kick(pat(32, 38, HARD)); claps(pat(32, 38, (1, 3)), .7); hats(32, 38, .5, .3); roll(35.5, 36, 8); roll(37, 38, 8)
bass([(32, 'A1', .75), (32.75, 'A1', .75), (33.5, 'D#2', .5, .707), (34, 'A#1', .75), (34.75, 'A1', 1.2, .707), (36, 'A1', .75), (36.75, 'D#2', .7, .707), (37.5, 'A#1', .5, .944)], 1.2)
for b in (32, 33.5, 34.75, 36, 36.75, 37.5): hit(b, ('A2', 'D#3', 'A3'), .3, 1)
# 38 drill: half time, the 808 is the motor
kick((38, 40, 41.5, 43.5)); claps((42,), .8); hats(39, 44, 1, .25); hit(38, ('A2', 'E3', 'A#3'), .7, 1)
bass([(38, 'A1', 1.9, 1.335, 21), (40, 'A1', 1.45, .944, 27), (41.5, 'G1', 1.4, 1.5, 24), (43, 'A#1', .95, .7, 32)], 1.25)
riff(40, 44, [(0, 'A4'), (1.25, 'A#4'), (2.25, 'E4'), (3.5, 'D#4')], [], .85)
# 44 filling: layer by layer back up, then half a beat of nothing
riff(44, 48, SNEAK, SNEAK, .8); riff(48, 50.5, WIN, WIN, .9); kick(pat(44, 48, (0, 1, 2, 3)) + pat(48, 50.25, (0, .75, 1.5, 2)), .95); claps((45, 47, 49), .5); hats(44, 50, .5, .3)
bass([(44, 'F1', 1.9), (46, 'G1', 1.9), (48, 'A1', 1.4), (49.5, 'A#1', 1, 1.5)], .9); hit(44, ('F2', 'C3'), .4, .7); hit(46, ('G2', 'D3'), .4, .75); hit(48, ('A2', 'E3'), .4, .8)
for i in range(6): add(tops, SNARE, 49 + i / 4, .25 + .06 * i)
# 51 sealed: the biggest drop
riff(51, 56, WIN, WIN, 1.1, .45); kick([51, 51.5] + pat(52, 56, HARD)); claps([51] + pat(52, 56, (1, 3)), .75); hats(51, 56, .5, .38); roll(53.5, 54, 8); roll(55.5, 56, 12, .4)
bass([(51, 'A1', 1, 1.5), (52, 'F1', 1.4), (53.5, 'F1', .5), (54, 'G1', 1.9, 1.122)], 1.15)
hit(51, ('A2', 'E3', 'A3', 'C4'), .9, 1.2); hit(52, ('F2', 'C3', 'A3'), .7, 1); hit(54, ('G2', 'D3', 'B3'), .7, 1)
# 56 victory groove
riff(56, 61, WIN, WIN, 1, .25); kick(pat(56, 61, (0, .75, 2, 2.75))); claps(pat(56, 61, (1, 3)), .6); hats(56, 61, .5, .34); roll(59.5, 60, 8)
bass([(56, 'A1', 1.7), (58, 'G1', .7), (58.75, 'A#1', 1.2, .944), (60, 'F1', .95, 1.26)]); hit(56, ('A2', 'E3', 'C4'), .6, .8)
# 61 riser and fill; a sixteenth of air before the impact
kick((61, 62, 62.75, 63.25)); hit(61, ('A2', 'E3', 'A3'), .5, .8); bass([(61, 'A#1', 2.7, 2)], .8)
for i, b in enumerate([61.5, 62, 62.25, 62.5, 62.75] + [63 + k / 8 for k in range(6)]): add(tops, SNARE, b, .3 + .04 * i)
for b, n in ((61.5, 'A4'), (62, 'A#4'), (62.5, 'C5'), (63, 'D5'), (63.25, 'D#5'), (63.5, 'E5')): add(bells, bell(n), b, .85)
t = tt(2.75 * BEAT); k = t / t[-1]; w = P.rng.standard_normal(len(t)); add(tops, fade((P.lowpass(w, 1200) * (1 - k) + (P.lowpass(w, 3000) - P.lowpass(w, 500)) * k) * k ** 1.5, .01, .02), 61, .9)

# ---- mix: distort the bass, pump everything under the kick, clip the lot ----
pump = np.zeros(N)
for b, g in KICKS: t = tt(.3); add(pump, g * np.exp(-np.clip(t - .05, 0, 9) / .06), b)
pump = 1 - .72 * np.clip(pump, 0, 1)
dirt = band(np.tanh(6 * low + 1.1) - np.tanh(1.1), 200, 2400, 2)                                           # 808 harmonics, for phones
mids = P.room(band(bells, 350, 3800) + .16 * band(stabs, 110, 1800, 2), .18)
mix = (.25 * band(low, 36, 160, 2) + .62 * dirt + .78 * mids) * pump + .62 * band(kicks, 45) + .24 * band(kicks, 180, 4000, 2) + .55 * band(tops, 150, 6500)
x = band(mix, 34, 1e9, 2); x = .75 * np.clip(1.05 * x, -1, 1) + .25 * np.tanh(1.6 * x)
x = band(x, 0, 5800, 4); x -= x.mean()
d = np.minimum(np.arange(N), N - np.arange(N)) / SR; x *= 1 - .97 * np.exp(-(d / .008) ** 2)   # a 20 ms gate in the drum fill where the file ends: the mixer's compressor starts cold, so the join must be quiet
x *= .89 / np.abs(x).max()
assert len(x) == N and np.isfinite(x).all() and abs(x[0] - x[-1]) <= np.abs(np.diff(x)).max()
os.makedirs(os.path.join(HERE, 'music'), exist_ok=True); sf.write(os.path.join(HERE, 'music', 'phonk_theme.wav'), np.r_[x, x[:SR // 10]].astype(np.float32), SR)
times = []
for b in sorted(b for b, _ in KICKS):
    if not times or sec(b) - times[-1] >= .2: times.append(sec(b))
assert times[0] + 30 - times[-1] >= .2
P.write_beats(os.path.join(HERE, 'beats.js'), times); print('phonk_theme', N / SR, 's,', len(times), 'kicks')
