# Soundtrack for "The Forgotten Sandwich": its own phonk loop, a soft "sprout" sound, and the cue list.
#   python3 sound.py  -> music/theme.wav, sfx/sprout.wav, cues.json      (then see render.sh)
import json, os, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(HERE, '..'))
import importlib.util
spec = importlib.util.spec_from_file_location('inside_music', os.path.join(HERE, '..', 'music.py')); M = importlib.util.module_from_spec(spec)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools')); import music as TOOLS; sys.modules['music'] = TOOLS; spec.loader.exec_module(M)
SR, N = M.SR, M.N
# phonk: 128 BPM, 16 bars = 30 s, F minor. Cowbell riff, sliding overdriven 808, half-time drums. Bar 1 starts at DROP; everything wraps, so it loops.
BEAT, DROP = 60 / 128, 2.4; rng = np.random.default_rng(3)
def put(out, x, beat, g): np.add.at(out, (int(round((DROP + beat * BEAT) * SR)) + np.arange(len(x))) % N, x * g)
def tt(d): return np.arange(int(d * SR)) / SR
def cowbell(f):   # two detuned squares through a soft band, short ring
    t = tt(.32); x = np.sign(np.sin(2 * np.pi * f * t)) + .8 * np.sign(np.sin(2 * np.pi * f * 1.504 * t)); x = M.lowpass(x, 3000); x -= M.lowpass(x, f * .7); return np.tanh(x * 1.4) * (.75 * np.exp(-t / .05) + .25 * np.exp(-t / .13)) * np.clip((.32 - t) / .03, 0, 1)
def sub808(f, d, slide=1):
    t = tt(d); fr = f * (1 + 1.2 * np.exp(-t / .03)) * slide ** np.clip((t - d * .6) / (d * .25), 0, 1); return np.tanh(3.2 * np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t / (d * .8))) * np.clip((d - t) / .04, 0, 1)
def kick(): t = tt(.28); return np.tanh(2.5 * np.sin(2 * np.pi * np.cumsum(48 + 150 * np.exp(-t / .025)) / SR) * np.exp(-t / .1))
def clap(): t = tt(.26); n = rng.standard_normal(len(t)); n = M.lowpass(n, 4500) - M.lowpass(n, 700); return n * (np.exp(-t / .07) + sum((t > d) * np.exp(-np.clip(t - d, 0, 9) / .008) for d in (.0, .012, .024)))
def hat(): t = tt(.05); n = rng.standard_normal(len(t)); return (M.lowpass(n, 8000) - M.lowpass(n, 4500)) * np.exp(-t / .013)
RIFFS = [[(0, 'F4'), (.75, 'F4'), (1.5, 'G#4'), (2, 'F4'), (2.75, 'C5'), (3.5, 'A#4')], [(0, 'G#4'), (.75, 'F4'), (1.5, 'D#4'), (2, 'F4'), (2.5, 'F4'), (3.25, 'C4')],
         [(0, 'C#5'), (.75, 'C5'), (1.5, 'G#4'), (2, 'A#4'), (2.75, 'G#4'), (3.5, 'F4')], [(0, 'G4'), (.5, 'G#4'), (1.25, 'G4'), (2, 'E4'), (2.75, 'C4'), (3.5, 'E4')]]
ROOTS = ['F1', 'F1', 'C#1', 'C1']; bells, low, drums = np.zeros(N), np.zeros(N), np.zeros(N)
for bar in range(16):
    r, thin = bar % 4, bar in (7, 10)                               # no drums: the slime dive, and Nib charging up
    last = bar == 15                                                # last bar holds the rewind: cowbell only, then the drop
    for b, n in RIFFS[r]: put(bells, cowbell(M.hz(n)), bar * 4 + b, 1)
    if bar >= 8 and r % 2 == 0:
        for b, n in RIFFS[r][::2]: put(bells, cowbell(M.hz(n) * 1.5), bar * 4 + b, .4)   # second voice in the back half
    f = M.hz(ROOTS[r]); put(low, sub808(f, 1.0), bar * 4, 1)
    if not last: put(low, sub808(f, .6), bar * 4 + 2.5, .9); put(low, sub808(f * 2, .32, .5), bar * 4 + 3.5, .7)
    if not thin and not last:
        for b in (0, .75, 2.5): put(drums, kick(), bar * 4 + b, 1)
        for b in np.arange(0, 4, .5): put(drums, hat(), bar * 4 + b, .5 if b % 1 else .3)
        if r == 3:
            for b in (3.5, 3.625, 3.75, 3.875): put(drums, hat(), bar * 4 + b, .3)
    if not last: put(drums, clap(), bar * 4 + 2, .55)
ks = np.zeros(N)
for bar in range(15):
    for b in () if bar in (7, 10) else (0, .75, 2.5): put(ks, np.exp(-tt(.25) / .07), bar * 4 + b, 1)
n = int(.9 * SR); ir = M.lowpass(rng.standard_normal(n) * np.exp(-np.arange(n) / (SR * .22)), 3000); ir /= np.sqrt((ir ** 2).sum()); bells += .22 * np.fft.irfft(np.fft.rfft(bells) * np.fft.rfft(ir, N), N)
grit = np.tanh(5 * low + 1.2) - np.tanh(1.2); grit -= M.lowpass(grit, 110)   # 808 harmonics, so the bass line is heard on a phone
x = np.tanh(1.1 * ((.95 * bells + .26 * low + .3 * grit) * (1 - .45 * np.clip(ks, 0, 1)) + .62 * drums)); x = M.wrap_lowpass(x, 9000)   # everything ducks under the kick, then light tape drive
x -= x.mean(); x /= np.abs(x).max() / .89
os.makedirs(os.path.join(HERE, 'music'), exist_ok=True); sf.write(os.path.join(HERE, 'music', 'theme.wav'), np.r_[x, x[:SR // 10]].astype(np.float32), SR)
t = np.arange(int(.7 * SR)) / SR; f = 170 + 260 * (t / .7) ** 1.6 + 9 * np.sin(2 * np.pi * 11 * t)   # sprout: a soft rubbery rise
s = np.sin(2 * np.pi * np.cumsum(f) / SR + .5 * np.sin(np.pi * np.cumsum(f) / SR)) * np.clip(t / .06, 0, 1) * np.clip((.7 - t) / .15, 0, 1); sf.write(os.path.join(HERE, 'sfx', 'sprout.wav'), (s * .5).astype(np.float32), SR)

t = tt(.5); h = rng.standard_normal(len(t)); sf.write(os.path.join(HERE, 'sfx', 'steam.wav'), ((M.lowpass(h, 6000) - M.lowpass(h, 1500)) * np.clip(t / .04, 0, 1) * np.exp(-t / .13) * .4).astype(np.float32), SR)   # steam puff
t = tt(1.9); f = 55 * 2 ** (2.2 * t / 1.9); c = sum(np.sin(2 * np.pi * np.cumsum(f * m) / SR) / m for m in (1, 1.005, 2, 3)) + .5 * M.lowpass(rng.standard_normal(len(t)), 2500) * t   # power-up: a rising hum
sf.write(os.path.join(HERE, 'sfx', 'charge.wav'), (c / 4 * (t / 1.9) ** 1.5 * np.clip((1.9 - t) / .04, 0, 1)).astype(np.float32), SR)
t = tt(.8); h = rng.standard_normal(len(t)); c = np.sin(2 * np.pi * np.cumsum(38 + 120 * np.exp(-t / .06)) / SR) * np.exp(-t / .25) + .9 * (M.lowpass(h, 1800) - M.lowpass(h, 150)) * np.exp(-t / .3) + .15 * np.sin(2 * np.pi * 220 * t + 6 * np.sin(2 * np.pi * 27 * t)) * np.exp(-t / .5)
sf.write(os.path.join(HERE, 'sfx', 'blast.wav'), (np.tanh(c) * .7 * np.clip((.8 - t) / .1, 0, 1)).astype(np.float32), SR)   # beam blast: boom and rush
cues = [dict(t=0, layer='MUS', snd='./music/theme.wav', g=-14, d=30.05, desc='phonk loop')]
MARKS = [(0, 0), (2.4, 2.4)] + [(a, DROP + b * BEAT) for a, b in ((6, 8), (9, 14), (12.5, 22), (16.5, 30), (20.5, 39), (24.5, 47), (28, 55))] + [(30, 30)]   # story time -> beat grid, as in sandwich.js
def sfx(t, snd, g, desc, **k):
    t = float(np.interp(t, *zip(*MARKS))); cues.append(dict(t=round(t, 3), layer='SFX', snd=snd, g=g, desc=desc, **k))
sfx(1.5, './sfx/rewind.wav', -17, 'days rewind')
sfx(2.45, './sfx/nib_steps.wav', -22, 'Nib strolls in', d=1.75, fo=.2)
sfx(4.7, './../sfx/boing.wav', -14, 'the spore touches down')
for d in (5.75, 8.75, 12.25, 16.25, 20.25, 24.25, 27.3): sfx(d, './sfx/day_whoosh.wav', -21, 'days fly by')
sfx(6.2, './sfx/sprout.wav', -20, 'Nib hops as threads sprout'); sfx(7.6, './sfx/sprout.wav', -24, 'threads spread', rate=.85)
sfx(9.25, './sfx/nib_steps.wav', -23, 'Nib wades through fuzz', d=2.3, fo=.2)
for i, d in enumerate((12.7, 13.0, 13.35, 21.0, 21.4)): sfx(d, './sfx/sprout.wav', -20 - i % 3, 'a spore tower shoots up', rate=[1.2, 1, 1.35, .7, .8][i])
sfx(16.8, './../sfx/bubbling.wav', -18, 'rotten juice bubbles', d=2.9, fi=.2, fo=.5); sfx(17.2, './../sfx/fill_squish.wav', -16, 'squelch'); sfx(19.2, './../sfx/fill_squish.wav', -18, 'squelch', rate=.9)
sfx(25.2, './../sfx/crumble.wav', -17, 'bread dries out'); sfx(26.6, './sfx/sprout.wav', -21, 'flag goes up', rate=1.5); sfx(28, './../sfx/sparkle.wav', -17, 'home, sweet home')
sfx(21, './sfx/charge.wav', -15, 'Nib powers up'); sfx(23, './sfx/blast.wav', -9, 'beam right'); sfx(23.75, './sfx/blast.wav', -10, 'beam left', rate=.92)
for d in (.25, 3.5, 7, 10, 13.6, 17.6, 20.95, 25.6): sfx(d, './../sfx/label_pop.wav', -20, 'label pop')
for d in (4.75, 11.4, 13.0, 21.0): sfx(d, './sfx/steam.wav', -17, 'Nib blows his top')
for c in cues: assert os.path.exists(os.path.join(HERE, c['snd'])), c
json.dump(dict(length=30.05, lufs=-14, bus_ratio=1.5, cues=sorted(cues, key=lambda c: c['t'])), open(os.path.join(HERE, 'cues.json'), 'w'), indent=1); print(len(cues), 'cues')
