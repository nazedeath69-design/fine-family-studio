# Original music for channel 2 (the Muddles), synthesized here: plucked strings (Karplus-Strong), bass, light percussion.
#   python3 music.py outdir   -> day_theme.wav (bright, C major) and sneak_theme.wav (3 AM tiptoe, D minor)
import sys, os
import numpy as np, soundfile as sf
SR = 48000
rng = np.random.default_rng(7)

def pluck(freq, dur, bright=.5, decay=.996):
    n = int(SR / freq); buf = rng.uniform(-1, 1, n); out = np.empty(int(dur * SR))
    for i in range(len(out)):   # Karplus-Strong: a noise burst through a damped averaging delay line
        out[i] = buf[i % n]
        buf[i % n] = decay * (bright * buf[i % n] + (1 - bright) * buf[(i + 1) % n])
    env = np.minimum(1, np.arange(len(out)) / (SR * .002))
    return out * env

def hat(dur=.05):
    x = rng.uniform(-1, 1, int(dur * SR)); x -= np.convolve(x, np.ones(4) / 4, 'same')   # crude high-pass
    return x * np.exp(-np.arange(len(x)) / (SR * .012)) * .35

def kick():
    t = np.arange(int(.18 * SR)) / SR
    return np.sin(2 * np.pi * (110 * t - 160 * t ** 2)) * np.exp(-t / .05) * .8

NOTE = {n: i for i, n in enumerate('C C# D D# E F F# G G# A A# B'.split())}
def hz(name):   # 'C4', 'G#3'
    return 440 * 2 ** ((NOTE[name[:-1]] + 12 * (int(name[-1]) + 1) - 69) / 12)

def place(track, x, t, g=1.0):
    i = int(t * SR); j = min(len(track), i + len(x)); track[i:j] += x[:j - i] * g

def day_theme():
    bpm = 116; b = 60 / bpm; bars = 8; out = np.zeros(int((bars * 4 * b + 1.5) * SR))
    chords = [['C3', 'E3', 'G3'], ['A2', 'C3', 'E3'], ['F2', 'A2', 'C3'], ['G2', 'B2', 'D3']] * 2
    mel = ['E4', 'G4', 'A4', 'G4', 'E4', None, 'C4', 'D4',  'E4', 'C4', 'A3', None, 'C4', 'E4', 'D4', None,
           'F4', 'A4', 'C5', 'A4', 'G4', None, 'F4', 'E4',  'D4', 'G4', 'B4', 'A4', 'G4', None, None, None] * 2
    for bar, ch in enumerate(chords):
        t0 = bar * 4 * b
        place(out, pluck(hz(ch[0]) / 2, 2 * b, .6, .995), t0, .55); place(out, pluck(hz(ch[0]) / 2, 2 * b, .6, .995), t0 + 2 * b, .45)
        for k in (1, 3):   # off-beat strummed chords, ukulele-like
            for s, nm in enumerate(ch): place(out, pluck(hz(nm) * 2, b, .45, .994), t0 + k * b + s * .012, .22)
        for k in range(4): place(out, kick(), t0 + k * b, .35 if k % 2 == 0 else 0); place(out, hat(), t0 + k * b + b / 2, .5)
    for i, nm in enumerate(mel):
        if nm: place(out, pluck(hz(nm) * 2, b * .9, .35, .993), i * b / 2, .3)
    return out

def sneak_theme():
    bpm = 96; b = 60 / bpm; bars = 8; out = np.zeros(int((bars * 4 * b + 1.5) * SR))
    walk = ['D2', 'F2', 'G2', 'G#2', 'A2', 'G#2', 'G2', 'F2']   # tiptoe bass, one note per beat, chromatic creep
    tops = ['A3', None, 'D4', None, 'C4', 'A3', None, 'F3']
    for bar in range(bars):
        t0 = bar * 4 * b
        for k in range(4):
            nm = walk[(bar * 4 + k) % 8]; place(out, pluck(hz(nm) * 2, b * .45, .7, .985), t0 + k * b, .7)   # short decay = pizzicato
            if (bar + k) % 2: place(out, hat(.03), t0 + k * b + b / 2, .25)
        for k, nm in enumerate(tops):
            if nm and bar % 2 == 1: place(out, pluck(hz(nm) * 2, b * .3, .6, .98), t0 + k * b / 2, .35)
    return out

if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else '.'; os.makedirs(d, exist_ok=True)
    for name, f in (('day_theme', day_theme), ('sneak_theme', sneak_theme)):
        x = f(); ir = rng.standard_normal(int(.9 * SR)) * np.exp(-np.arange(int(.9 * SR)) / (SR * .22))   # small room: no dead digital silence
        x = x + .25 * np.convolve(x, ir / np.abs(ir).sum() * 40, 'full')[:len(x)]; x /= np.abs(x).max() / .89
        assert np.isfinite(x).all() and len(x) > SR * 10
        sf.write(os.path.join(d, name + '.wav'), x.astype(np.float32), SR); print(name, round(len(x) / SR, 1), 's')
