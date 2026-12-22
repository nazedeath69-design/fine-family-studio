# "Inside" theme: 30 s of soft electric piano, sine bass and a warm pad that follows the tooth story and loops 30 -> 0.
# One beat is 1 s, so every story mark in core.js falls on the half-beat grid. Notes and reverb wrap round the end: no loop seam.
#   python3 music.py   -> music/inside_theme.wav (the 30 s loop) and inside_theme_mix.wav (same, 0.1 s longer, used by cues.py)
import os, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'tools')); sys.dont_write_bytecode = True
from music import SR, hz, ep, bass, lowpass
LEN = 30.0; N = int(LEN * SR)
# start, bass, chord, pulse step (s), level. Pulse = the chord notes one at a time, very soft
CHORDS = [
    (.45, 'F2', 'A3 C4 E4 G4', .5, 1.0),                                              # candy lands
    (1.5, 'G2', 'B3 D4 G4 A4', .5, .8), (2.5, 'D2', 'A3 C4 F4', .5, .75),              # lift | glimpse of trouble
    (3.5, 'C2', 'G3 B3 E4 G4', .5, .85), (5, 'F2', 'A3 C4 E4 G4', .5, .85),            # calm
    (6.5, 'A1', 'G3 C4 E4', .5, .8), (8, 'F2', 'A3 C4 E4', .5, .8),                    # acid
    (9.5, 'D2', 'A3 C4 F4', .5, .85), (11, 'A#1', 'A3 D4 F4', .5, .85),                # enamel
    (12.5, 'G2', 'A#3 D4 F4', .5, .9), (14, 'D2', 'A3 C4 F4', .5, .9),                 # dentin
    (15.5, 'A#1', 'A#3 D4 F4 A4', .25, 1.0), (16.75, 'E2', 'A#3 D4 G4', .25, 1.1),     # nerve: peak
    (18, 'F2', 'A3 C4 F4', .5, .8), (19.5, 'C2', 'G3 C4 E4', .5, .8),                  # drill: easing
    (21, 'F2', 'A3 C4 E4 G4', .5, .85), (22, 'G2', 'B3 D4 G4', .5, .9), (23, 'A1', 'C4 E4 G4', .5, .9), (24, 'G2', 'C4 D4 G4', .5, .9),
    (24.5, 'C2', 'G3 C4 E4 G4', .5, 1.15),                                            # sealed: bright
    (26.5, 'F2', 'A3 C4 E4 G4', .5, .85), (28, 'C2', 'G3 C4 E4', .5, .75), (29, 'G2', 'C4 D4 G4', .5, .55),
]
MELODY = [(.45, 'C5'), (1.5, 'D5'), (2, 'G4'), (3.5, 'E5'), (4.5, 'B4'), (5, 'C5'), (6, 'G4'), (7, 'E4'), (8.5, 'C5'), (10, 'A4'), (11.5, 'F4'), (13, 'A#4'), (14.5, 'A4'),
          (16, 'F4'), (17, 'G4'), (18.5, 'A4'), (20, 'G4'), (21, 'A4'), (22, 'B4'), (23, 'C5'), (24, 'D5'), (24.5, 'E5'), (25, 'G5'), (25.5, 'C5'), (26.5, 'A4'), (27.5, 'C5'), (28, 'G4')]

def put(out, x, t, g):   # add x at t, wrapping past the end back to the start
    np.add.at(out, (int(t * SR) + np.arange(len(x))) % N, x * g)

def pad(freq, dur):      # slow quiet sines that keep the air filled between piano notes
    t = np.arange(int((dur + .8) * SR)) / SR
    env = np.clip(t / .5, 0, 1) * np.clip((dur + .8 - t) / .8, 0, 1)
    return (np.sin(2 * np.pi * freq * .998 * t) + np.sin(2 * np.pi * freq * 1.002 * t + 1)) * .5 * env

def theme():
    out = np.zeros(N)
    for i, (t0, root, ch, step, lv) in enumerate(CHORDS):
        dur = (CHORDS[i + 1][0] if i + 1 < len(CHORDS) else LEN + CHORDS[0][0]) - t0; notes = ch.split()
        put(out, bass(hz(root), dur), t0, .22 * lv)
        put(out, bass(hz(root) * 2, dur), t0, .07 * lv)                # an octave up so phones hear the bass line
        for s, n in enumerate(notes):
            put(out, ep(hz(n), dur, .45, 1.8), t0 + s * .018, .26 * lv)
            put(out, pad(hz(n), dur), t0, .05 * lv)
        for k in range(1, int(round(dur / step))):
            put(out, ep(hz(notes[k % len(notes)]), step * .6, .4, .45), t0 + k * step, .2 * lv * (.7 if step < .5 else 1))
    for t, n in MELODY: put(out, ep(hz(n), .9, .5, 1.2), t, .3)
    return out

def wrap_lowpass(x, f): return lowpass(np.r_[x[-SR:], x], f)[SR:]      # filter already settled at 0, so the ends meet

if __name__ == '__main__':
    x = wrap_lowpass(theme(), 3500)
    n = int(1.4 * SR); ir = np.random.default_rng(7).standard_normal(n) * np.exp(-np.arange(n) / (SR * .35))   # same warm room as tools/music.py
    ir = lowpass(ir, 3000) / np.abs(ir).sum() * 60
    x = x + .3 * np.fft.irfft(np.fft.rfft(x) * np.fft.rfft(ir, N), N)
    x -= x.mean(); x /= np.abs(x).max() / .89
    assert len(x) == N and np.isfinite(x).all() and abs(x[0] - x[-1]) < 2 * np.abs(np.diff(x)).max()
    os.makedirs(os.path.join(HERE, 'music'), exist_ok=True)
    sf.write(os.path.join(HERE, 'music', 'inside_theme.wav'), x.astype(np.float32), SR)
    sf.write(os.path.join(HERE, 'music', 'inside_theme_mix.wav'), np.r_[x, x[:SR // 10]].astype(np.float32), SR)   # for the mixer, whose bed limiter drops the last 5 ms
    print('inside_theme', len(x) / SR, 's')
