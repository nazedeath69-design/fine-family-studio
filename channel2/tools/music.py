# Original music for channel 2 (the Muddles), synthesized here. Soft and warm on purpose: an electric-piano tone
# (two-operator FM with a decaying bell, low-passed), a round sine bass, no percussion, nothing bright or clicky.
#   python3 music.py outdir   -> day_theme.wav (warm major-7 chords, 80 BPM) and sneak_theme.wav (3 AM tiptoe, 70 BPM)
import sys, os
import numpy as np, soundfile as sf
SR = 48000
NOTE = {n: i for i, n in enumerate('C C# D D# E F F# G G# A A# B'.split())}
def hz(name): return 440 * 2 ** ((NOTE[name[:-1]] + 12 * (int(name[-1]) + 1) - 69) / 12)

def ep(freq, dur, vel=1.0, decay=1.6):   # electric piano: FM tine whose brightness fades fast, body fades slowly
    t = np.arange(int((dur + 1.2) * SR)) / SR
    index = 2.2 * np.exp(-t / .25) + .35
    y = np.sin(2 * np.pi * freq * t + index * np.sin(2 * np.pi * freq * t))
    y += .25 * np.sin(2 * np.pi * 2 * freq * t) * np.exp(-t / .4)
    env = np.minimum(1, t / .006) * np.exp(-t / decay)
    rel = np.clip((dur + 1.2 - t) / 1.2, 0, 1)                 # let go: a soft release, no cut
    return y * env * rel * vel * (1 + .03 * np.sin(2 * np.pi * 4.5 * t))   # faint tremolo

def bass(freq, dur):
    t = np.arange(int((dur + .4) * SR)) / SR
    return np.sin(2 * np.pi * freq * t) * np.minimum(1, t / .02) * np.exp(-t / 1.2) * np.clip((dur + .4 - t) / .4, 0, 1)

def place(track, x, t, g=1.0):
    i = int(t * SR); j = min(len(track), i + len(x)); track[i:j] += x[:j - i] * g

def lowpass(x, hz_):   # one-pole, run twice: takes the edge off everything above hz_
    a = np.exp(-2 * np.pi * hz_ / SR)
    for _ in range(2):
        y = np.empty_like(x); acc = 0.0
        for i, v in enumerate(x): acc = (1 - a) * v + a * acc; y[i] = acc
        x = y
    return x

def day_theme():
    b = 60 / 80; out = np.zeros(int((8 * 4 * b + 2.5) * SR))
    chords = [('F2', ['A3', 'C4', 'E4', 'G4']), ('E2', ['G3', 'B3', 'D4', 'E4']), ('D2', ['F3', 'A3', 'C4', 'E4']), ('C2', ['E3', 'G3', 'B3', 'D4'])] * 2
    mel = {0: 'C5', 1.5: 'A4', 4: 'B4', 5.5: 'G4', 8: 'A4', 9: 'C5', 12: 'G4', 14: 'E4',
           16: 'C5', 17.5: 'D5', 20: 'B4', 22: 'G4', 24: 'A4', 25.5: 'F4', 28: 'E4'}
    for bar, (root, ch) in enumerate(chords):
        t0 = bar * 4 * b
        place(out, bass(hz(root), 3.6 * b), t0, .16)
        for hit, vel in ((0, .55), (2.5, .35)):                         # chord on 1, a softer one on the and of 3
            for s, nm in enumerate(ch): place(out, ep(hz(nm), 1.6 * b, vel), t0 + hit * b + s * .018, .32)
    for beat, nm in mel.items(): place(out, ep(hz(nm), 1.2 * b, .5, 1.2), beat * b, .42)
    return out

def sneak_theme():
    b = 60 / 70; out = np.zeros(int((8 * 4 * b + 2.5) * SR))
    chords = [('A1', ['C4', 'E4', 'G4', 'B4']), ('F1', ['A3', 'C4', 'E4', 'G4']), ('D2', ['F3', 'A3', 'C4', 'E4']), ('E2', ['G#3', 'B3', 'D4', 'E4'])] * 2
    steps = ['A2', 'C3', 'E3', 'C3']                                    # soft tiptoe figure, one note per beat
    for bar, (root, ch) in enumerate(chords):
        t0 = bar * 4 * b
        place(out, bass(hz(root), 3.8 * b), t0, .15)
        for s, nm in enumerate(ch): place(out, ep(hz(nm), 3 * b, .4, 2.2), t0 + s * .03, .26)
        for k in range(4): place(out, ep(hz(steps[k]) * (1.335 if bar % 4 == 1 else 1), .25 * b, .45, .25), t0 + k * b, .5)
    return out

if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else '.'; os.makedirs(d, exist_ok=True)
    rng = np.random.default_rng(7)
    for name, f in (('day_theme', day_theme), ('sneak_theme', sneak_theme)):
        x = lowpass(f(), 5000)
        ir = rng.standard_normal(int(1.4 * SR)) * np.exp(-np.arange(int(1.4 * SR)) / (SR * .35))   # warm room
        x = x + .3 * np.convolve(x, lowpass(ir, 3000) / np.abs(ir).sum() * 60, 'full')[:len(x)]
        x /= np.abs(x).max() / .89
        assert np.isfinite(x).all() and len(x) > SR * 20
        sf.write(os.path.join(d, name + '.wav'), x.astype(np.float32), SR); print(name, round(len(x) / SR, 1), 's')
