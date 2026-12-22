# Phonk instruments shared by the "Inside" shorts: pure numpy, deterministic, original. Arrangements live in each episode.
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from music import SR, hz, lowpass
BEAT = 60 / 128; LEN = 30.0; N = int(LEN * SR)     # 16 bars of 4/4 at 128 BPM = exactly 30 s
rng = np.random.default_rng(3)
def tt(d): return np.arange(int(d * SR)) / SR
def put(out, x, t, g=1.0): np.add.at(out, (int(round(t * SR)) + np.arange(len(x))) % N, x * g)   # t in seconds; wraps past the end, so every loop is seamless
def cowbell(f, d=.32, drive=1.4):   # two detuned squares through a soft band
    t = tt(d); x = np.sign(np.sin(2 * np.pi * f * t)) + .8 * np.sign(np.sin(2 * np.pi * f * 1.504 * t)); x = lowpass(x, 3000); x -= lowpass(x, f * .7)
    return np.tanh(x * drive) * (.75 * np.exp(-t / .05) + .25 * np.exp(-t / .13)) * np.clip((d - t) / .03, 0, 1)
def sub808(f, d, slide=1, drive=3.2):   # slide: pitch multiple it glides to near the end
    t = tt(d); fr = f * (1 + 1.2 * np.exp(-t / .03)) * slide ** np.clip((t - d * .6) / (d * .25), 0, 1); return np.tanh(drive * np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t / (d * .8))) * np.clip((d - t) / .04, 0, 1)
def kick(drive=2.5): t = tt(.28); return np.tanh(drive * np.sin(2 * np.pi * np.cumsum(48 + 150 * np.exp(-t / .025)) / SR) * np.exp(-t / .1))
def clap(): t = tt(.26); n = rng.standard_normal(len(t)); n = lowpass(n, 4500) - lowpass(n, 700); return n * (np.exp(-t / .07) + sum((t > d) * np.exp(-np.clip(t - d, 0, 9) / .008) for d in (0, .012, .024)))
def hat(d=.05): t = tt(d); n = rng.standard_normal(len(t)); return (lowpass(n, 8000) - lowpass(n, 4500)) * np.exp(-t / (d * .26))
def grit(low, amt=5): g = np.tanh(amt * low + 1.2) - np.tanh(1.2); return g - lowpass(g, 110)   # bass harmonics a phone can play
def loop_lowpass(x, f): return lowpass(np.r_[x[-SR:], x], f)[SR:]
def room(x, wet=.22):
    n = int(.9 * SR); ir = lowpass(np.random.default_rng(7).standard_normal(n) * np.exp(-np.arange(n) / (SR * .22)), 3000); ir /= np.sqrt((ir ** 2).sum()); return x + wet * np.fft.irfft(np.fft.rfft(x) * np.fft.rfft(ir, N), N)
def write_beats(path, kicks):   # the page reads this and punches the picture on every kick
    open(path, 'w').write('const KICKS = ' + str(sorted(round(float(k) % LEN, 3) for k in kicks)) + ';   // written by the episode\'s sound script\n')
# ---- the hard kit ----
def band(x, lo, hi): x = lowpass(x, hi); return x - lowpass(x, lo)
def hard_kick():   # clicky knock, fast pitch drop, slammed into a flat top
    t = tt(.24); body = np.sin(2 * np.pi * np.cumsum(50 + 130 * np.exp(-t / .03) + 700 * np.exp(-t / .005)) / SR) * np.exp(-t / .11)
    return np.clip(5 * body + 1.6 * band(rng.standard_normal(len(t)), 900, 4000) * np.exp(-t / .004), -1, 1) * np.clip((.24 - t) / .05, 0, 1)
def snare():   # clap with a cracked drum under it
    c = clap(); t = np.arange(len(c)) / SR; return np.tanh(1.8 * c * np.exp(-t / .09) + 1.6 * np.sin(2 * np.pi * np.cumsum(185 + 160 * np.exp(-t / .012)) / SR) * np.exp(-t / .055))
def lead(f, d=.3):   # dirty bell: main, slightly sharp double, octave below, driven together
    x = cowbell(f, d, 3) + .6 * cowbell(f * 1.011, d, 3) + .7 * cowbell(f / 2, d, 3); return np.tanh(1.7 * x)
def stab(root, d=.34):   # short minor power stab that falls an octave
    t = tt(d); bend = 2 ** (-np.clip((t - .07) / (d - .07), 0, 1) ** 1.5); x = sum(2 * ((np.cumsum(root * m * bend) / SR) % 1) - 1 for m in (1, 1.007, 1.189, 1.498, 2)); return np.tanh(1.5 * band(x, 180, 1900)) * np.exp(-t / .16) * np.clip((d - t) / .04, 0, 1)
def swell(d, f0, f1, gate):   # riser: chopped noise opening up over a growling low tone; stops dead before the drop
    t = tt(d); u = t / d; n = rng.standard_normal(len(t)); n = (1 - u) * band(n, 200, 700) * 2 + u * band(n, 400, 2600); tone = np.tanh(3 * np.sin(2 * np.pi * np.cumsum(f0 * (f1 / f0) ** u) / SR))
    return (.9 * n + .5 * tone) * u ** 1.3 * (.45 + .55 * (1 - (t / (gate * BEAT)) % 1)) * np.clip((d - t) / .01, 0, 1)
