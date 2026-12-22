# Soundtrack for "The Forgotten Sandwich": its own hard drift-phonk loop, the made effects, and the cue list.
#   python3 sound.py  -> music/theme.wav, sfx/{sprout,steam,charge,blast}.wav, beats.js, cues.json      (then see render.sh)
import json, os, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
import phonk as P
from phonk import SR, N, BEAT, hz, lowpass, tt
# 128 BPM, 16 bars = 30 s, F minor with a flat second. Bar 0 starts at DROP; everything wraps, so it loops.
DROP = 2.4; rng = np.random.default_rng(11)
def at(bar, b): return DROP + (bar * 4 + b) * BEAT
def put(out, x, bar, b, g): P.put(out, x, at(bar, b), g)
from phonk import band, hard_kick, snare, lead, stab, swell
RIFFS = [[(0, 'F4'), (.5, 'F4'), (.75, 'C5'), (1.5, 'B4'), (2, 'G#4'), (2.25, 'F4'), (3, 'F#4'), (3.5, 'D#4')], [(0, 'F4'), (.75, 'F#4'), (1.25, 'F4'), (1.5, 'C4'), (2.25, 'D#4'), (2.75, 'F4'), (3.25, 'G#4'), (3.5, 'F#4')],
         [(0, 'F4'), (.5, 'F4'), (.75, 'C#5'), (1.5, 'C5'), (2, 'A#4'), (2.25, 'G#4'), (3, 'B4'), (3.5, 'C5')], [(0, 'F#4'), (.5, 'A#4'), (1.25, 'F#4'), (1.75, 'C#5'), (2.5, 'C5'), (3, 'G4'), (3.25, 'E4'), (3.5, 'C4')]]
ANSWERS = [[(1.25, 'C5'), (2.75, 'F5')], [(1, 'F5'), (3, 'C5')], [(1.25, 'F5'), (2.75, 'G#5')], [(1, 'F#5'), (2.25, 'C#5')]]
BASS = [[(0, 'F1', .7, 1), (.75, 'F1', .4, 1), (1.5, 'F1', .7, 2), (2.5, 'F1', .4, 1), (3.25, 'G#1', .6, .84)], [(0, 'F1', .7, 1), (.5, 'F1', .4, 1), (1.25, 'F1', .7, .75), (2.5, 'D#1', .6, 1.12), (3.5, 'F1', .3, 2)],
        [(0, 'C#1', .7, 1), (.75, 'C#1', .4, 1), (1.5, 'C#1', .7, 2), (2.5, 'C#1', .4, 1), (3.25, 'D#1', .6, 1.12)], [(0, 'F#1', .7, 1), (.5, 'F#1', .4, 1), (1.25, 'F#1', .7, .5), (2.5, 'C1', .6, 2), (3.5, 'C2', .3, .5)]]   # beat, note, length s, slide
KICKS = [(0, .75, 1.5, 2.5, 3.25), (0, .5, 1.25, 2.5, 3.5)]; HARD = (0, .5, 1, 1.5, 2, 2.5, 3, 3.5)   # beats; HARD: the beam drop
DIVE, CHARGE, BEAM, REWIND = 7, 10, (11, 12), 15   # bars: slime dive, Nib powers up, beam, days rewind (last bar = 0.525 to 2.4 s)
bells, low, drums, fx, ks = (np.zeros(N) for _ in range(5)); K, S, H, kicks = hard_kick(), snare(), P.hat(), []
BELL = {n: lead(hz(n)) for r in RIFFS + ANSWERS for _, n in r}
for bar in range(16):
    r, beam = bar % 4, bar in BEAM; strip = bar in (DIVE, CHARGE, REWIND)
    for b, n in RIFFS[r][::2] if bar in (CHARGE, REWIND) else RIFFS[r]: put(bells, BELL[n], bar, b, .25 if bar == CHARGE else .4 if strip else 1)
    if not strip and (bar >= 4 or bar in (1, 3)):
        for b, n in ANSWERS[r]: put(bells, BELL[n], bar, b, .5)
    if beam:   # fifth above the riff
        for b, n in RIFFS[r]: put(bells, P.cowbell(hz(n) * 1.498, .3, 3), bar, b, .45)
    if bar == DIVE: put(low, P.sub808(hz('F1'), 1.6, .75), bar, 0, .9)
    elif not strip:
        for b, n, d, s in BASS[r]: put(low, P.sub808(hz(n), d, s, 5), bar, b, 1)
        for b in ((1, 2.75) if beam else (2.75,) if r % 2 else (1,)): put(fx, stab(hz('F3' if r < 2 else 'C#3' if r == 2 else 'F#3')), bar, b, .6)
        for b in (1, 3): put(drums, S, bar, b, .8)
        for b in np.arange(.5, 4, 1): put(drums, H, bar, b, .5)
        for b in np.arange(3, 4, .125 if r == 3 else .25) if r % 2 or beam else (): put(drums, H, bar, b, .35)
    for b in (0, 2.5) if bar == DIVE else () if strip else HARD if beam else KICKS[bar % 2]:
        put(drums, K, bar, b, 1); put(ks, np.exp(-tt(.3) / .075), bar, b, 1); kicks.append(at(bar, b))
    if bar in (3, 9, 14): put(drums, K, bar, 3.75, .7)   # ghost pick-up
    if bar == DIVE: put(drums, S, bar, 2, .5)
P.write_beats(os.path.join(HERE, 'beats.js'), kicks)
put(fx, swell(3.75 * BEAT, 44, 175, .5), REWIND, 0, .8); put(fx, swell(3.75 * BEAT, 44, 175, .25), CHARGE, 0, .55)
for b in [0, 1, 1.5, 2, 2.25, 2.5, 2.75] + list(np.arange(3, 3.75, .125)): put(drums, S, CHARGE, b, .18 + .14 * b)   # snare build
for b in (3, 3.25, 3.5): put(drums, S, REWIND, b, .2 + .3 * (b - 3))
bells = P.room(bells, .16); body = np.tanh(2 * low); dirt = P.loop_lowpass(P.grit(np.clip(2.2 * low, -1, 1) + .5 * np.sin(4 * low), 4), 2600)   # clipped and folded 808: the part a phone plays
duck = 1 - .72 * np.clip(ks, 0, 1)
for b in (0, 1.5): i = int(at(BEAM[0], b) * SR); duck[i:i + int(.35 * SR)] *= np.linspace(.2, 1, int(.35 * SR))   # room for the two beam blasts
x = (.95 * bells + .2 * body + 1.15 * dirt + .75 * fx) * duck + .68 * drums; x -= .6 * P.loop_lowpass(x, 85)   # trim the sub: weight goes where phones play
x = np.tanh(1.3 * np.clip(1.25 * x, -1.6, 1.6)); x = P.loop_lowpass(x, 5200)   # clip, then tape
s = np.arange(N) / SR; x *= np.interp(s, [at(11, 0) - .01, at(11, 0), at(13, 0) - .02, at(13, 0)], [.84, 1, 1, .84])   # the beam bars hit hardest
x *= np.clip(np.minimum(s, 30 - s) / .004, 0, 1)   # 4 ms dip at the seam: the mixer's compressor starts cold, so its level differs there
x -= x.mean(); x /= np.abs(x).max() / .89
os.makedirs(os.path.join(HERE, 'music'), exist_ok=True); sf.write(os.path.join(HERE, 'music', 'theme.wav'), np.r_[x, x[:SR // 10]].astype(np.float32), SR)
t = np.arange(int(.7 * SR)) / SR; f = 170 + 260 * (t / .7) ** 1.6 + 9 * np.sin(2 * np.pi * 11 * t)   # sprout: a soft rubbery rise
s = np.sin(2 * np.pi * np.cumsum(f) / SR + .5 * np.sin(np.pi * np.cumsum(f) / SR)) * np.clip(t / .06, 0, 1) * np.clip((.7 - t) / .15, 0, 1); sf.write(os.path.join(HERE, 'sfx', 'sprout.wav'), (s * .5).astype(np.float32), SR)

t = tt(.5); h = rng.standard_normal(len(t)); sf.write(os.path.join(HERE, 'sfx', 'steam.wav'), ((lowpass(h, 6000) - lowpass(h, 1500)) * np.clip(t / .04, 0, 1) * np.exp(-t / .13) * .4).astype(np.float32), SR)   # steam puff
t = tt(1.9); f = 55 * 2 ** (2.2 * t / 1.9); c = sum(np.sin(2 * np.pi * np.cumsum(f * m) / SR) / m for m in (1, 1.005, 2, 3)) + .5 * lowpass(rng.standard_normal(len(t)), 2500) * t   # power-up: a rising hum
sf.write(os.path.join(HERE, 'sfx', 'charge.wav'), (c / 4 * (t / 1.9) ** 1.5 * np.clip((1.9 - t) / .04, 0, 1)).astype(np.float32), SR)
t = tt(.8); h = rng.standard_normal(len(t)); c = np.sin(2 * np.pi * np.cumsum(38 + 120 * np.exp(-t / .06)) / SR) * np.exp(-t / .25) + .9 * (lowpass(h, 1800) - lowpass(h, 150)) * np.exp(-t / .3) + .15 * np.sin(2 * np.pi * 220 * t + 6 * np.sin(2 * np.pi * 27 * t)) * np.exp(-t / .5)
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
sfx(21, './sfx/charge.wav', -8, 'Nib powers up'); sfx(23, './sfx/blast.wav', -3, 'beam right'); sfx(23.75, './sfx/blast.wav', -3, 'beam left', rate=.92)
for d in (.25, 3.5, 7, 10, 13.6, 17.6, 20.95, 25.6): sfx(d, './../sfx/label_pop.wav', -20, 'label pop')
for d in (4.75, 11.4, 13.0, 21.0): sfx(d, './sfx/steam.wav', -17, 'Nib blows his top')
for c in cues: assert os.path.exists(os.path.join(HERE, c['snd'])), c
json.dump(dict(length=30.05, lufs=-14, bus_ratio=1.5, cues=sorted(cues, key=lambda c: c['t'])), open(os.path.join(HERE, 'cues.json'), 'w'), indent=1); print(len(cues), 'cues')
