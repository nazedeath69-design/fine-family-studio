# Soundtrack for "How a Car Engine Works": hard phonk in E minor with a flat second. Writes music, sfx, beats.js, cues.json.
import json, os, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
import phonk as P
from phonk import SR, N, BEAT, hz, lowpass, tt, band
rng = np.random.default_rng(53); DROP = 2.4
at = lambda bar, b=0: DROP + (bar * 4 + b) * BEAT
def put(out, x, bar, b, g): P.put(out, x, at(bar, b), g)
PEAK = (11, 12); HALF = (13,); THIN = (10, 14, 15); DROPB, BACK, LAND = 11, 14.45, 29.95   # bars, as in engine.js
RIFFS = [[(0, 'E4'), (.75, 'E4'), (1.25, 'B4'), (2, 'F4'), (2.5, 'E4'), (3, 'G4'), (3.5, 'F4')], [(0, 'E4'), (.75, 'D4'), (1.25, 'E4'), (2, 'A#4'), (2.5, 'B4'), (3.25, 'G4'), (3.5, 'F4')],
         [(0, 'C5'), (.75, 'C5'), (1.25, 'G4'), (2, 'B4'), (2.5, 'A4'), (3, 'G4'), (3.5, 'E4')], [(0, 'F4'), (.5, 'A4'), (1.25, 'C5'), (2, 'B4'), (2.5, 'D#5'), (3, 'F#4'), (3.5, 'D#4')]]
BASS = [[(0, 'E1', .6, 1), (.75, 'E1', .4, 1), (2, 'F1', .6, .94), (3.5, 'E1', .3, 2)], [(0, 'E1', .6, 1), (.75, 'E1', .4, 2), (2, 'A#1', .6, .7), (3.25, 'G1', .4, .84)],
        [(0, 'C2', .6, .5), (.75, 'C2', .4, 1), (2, 'B1', .6, .5), (3.5, 'C2', .3, 1)], [(0, 'F1', .6, 1), (.75, 'F1', .4, 2), (2, 'B1', .7, .5), (3.5, 'B1', .3, .67)]]
KICKS = [(0, .75, 2, 2.75, 3.5), (0, .5, 1.25, 2, 3.25)]; HARD = (0, .5, 1, 1.5, 2, 2.5, 3, 3.5)   # every bang in the film sits on beat 0 or 2; at the drop, one cylinder per kick
bells, low, drums, fx, ks = (np.zeros(N) for _ in range(5)); K, S, H, kicks = P.hard_kick(), P.snare(), P.hat(), []
BELL = {n: P.lead(hz(n)) for r in RIFFS for _, n in r}
def kick(bar, b, g=1): put(drums, K, bar, b, g); put(ks, np.exp(-tt(.3) / .075), bar, b, 1); kicks.append(at(bar, b))
for bar in range(16):
    r = bar % 4
    for b, n in RIFFS[r][::2] if bar in THIN + HALF else RIFFS[r]:
        if bar == 14: continue
        put(bells, BELL[n], bar, b, .3 if bar in THIN else .75 if bar in HALF else 1)
        if bar in PEAK: put(bells, P.cowbell(hz(n) * 1.498, .3, 3), bar, b, .5)
    if bar in HALF: put(low, P.sub808(hz('E2'), 1.5, .5), bar, 0, .9); kick(bar, 0); kick(bar, 2.5); put(drums, S, bar, 2, .8); continue
    if bar in THIN: continue
    for b, n, d, s in BASS[r]: put(low, P.sub808(hz(n), d, s, 5), bar, b, 1)
    for b in (1, 3): put(drums, S, bar, b, .8)
    for b in np.arange(.5, 4, 1): put(drums, H, bar, b, .5)
    for b in np.arange(3, 4, .125 if r == 3 else .25) if r % 2 or bar in PEAK else (): put(drums, H, bar, b, .35)
    for b in ((1, 2.75) if bar in PEAK else (3,)): put(fx, P.stab(hz(['E3', 'E3', 'C3', 'F3'][r])), bar, b, .6)
    for b in HARD if bar in PEAK else KICKS[bar % 2]: kick(bar, b)
land = (LAND - DROP) / (4 * BEAT); kick(land, 0); put(low, P.sub808(hz('E2'), 1.2, .5), land, 0, 1); P.write_beats(os.path.join(HERE, 'beats.js'), kicks)
put(fx, P.swell(3.6 * BEAT, 41, 165, .5), 15, .15, .8); put(fx, P.swell(3.75 * BEAT, 41, 165, .25), 10, 0, .6)
for b in [0, 1, 1.5, 2, 2.25, 2.5, 2.75] + list(np.arange(3, 3.75, .125)): put(drums, S, 10, b, .18 + .14 * b)
for b in (3, 3.25, 3.5): put(drums, S, 15, b, .2 + .3 * (b - 3))
s = np.arange(N) / SR; bells = P.room(bells, .16)
body = np.tanh(2 * low); dirt = P.loop_lowpass(P.grit(np.clip(2.2 * low, -1, 1) + .5 * np.sin(4 * low), 4), 2600)
duck = 1 - .72 * np.clip(ks, 0, 1); i = int(at(DROPB) * SR); duck[i:i + int(.35 * SR)] *= np.linspace(.2, 1, int(.35 * SR))
x = (.95 * bells + .2 * body + 1.15 * dirt + .75 * fx) * duck + .68 * drums; x -= .6 * P.loop_lowpass(x, 85)
x = np.tanh(1.3 * np.clip(1.25 * x, -1.6, 1.6)); x = P.loop_lowpass(x, 5200); x *= np.interp(s, [at(DROPB) - .01, at(DROPB), at(13) - .02, at(13)], [.84, 1, 1, .84])
x *= np.clip(np.minimum(s, 30 - s) / .004, 0, 1); x -= x.mean(); x /= np.abs(x).max() / .89
os.makedirs(os.path.join(HERE, 'music'), exist_ok=True); sf.write(os.path.join(HERE, 'music', 'theme.wav'), np.r_[x, x[:SR // 10]].astype(np.float32), SR)

# ---- effects ----
def save(name, y, peak=.6): sf.write(os.path.join(HERE, 'sfx', name + '.wav'), (y / np.abs(y).max() * peak).astype(np.float32), SR)
def edge(t, a=.002, b=.05): return np.clip(t / a, 0, 1) * np.clip((t[-1] - t) / b, 0, 1)
noise = lambda t: rng.standard_normal(len(t))
ring = lambda t, parts: sum(g * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, g, d in parts)
def rumble(t, rate): return np.tanh(2.5 * np.sin(np.pi * (np.cumsum(rate) / SR % 1)) ** 6 * np.sin(2 * np.pi * np.cumsum(70 + rate) / SR) + .5 * np.sin(2 * np.pi * np.cumsum(rate * 2) / SR))   # exhaust pulses
t = tt(1.5); save('starter', (np.tanh(3 * np.sin(2 * np.pi * np.cumsum(150 + 45 * np.sin(2 * np.pi * 5.5 * t)) / SR)) * (.6 + .4 * np.sin(2 * np.pi * 5.5 * t)) + .4 * band(noise(t), 400, 1800) * (.5 + .5 * np.sin(2 * np.pi * 11 * t))) * edge(t, .03, .15), .5)
t = tt(1.4); save('suck', band(noise(t), 250, 1600) * np.sin(np.pi * (t / 1.4) ** .8) ** 1.5 * edge(t, .05, .2), .5)
t = tt(1.4); save('squeeze', (np.sin(2 * np.pi * np.cumsum(90 * 2 ** (1.7 * t / 1.4)) / SR) * (.7 + .3 * np.sin(2 * np.pi * 19 * t)) + .25 * band(noise(t), 300, 1200)) * (t / 1.4) ** 1.2 * edge(t, .05, .02), .45)
t = tt(1.2); save('bang', np.tanh(3 * (np.sin(2 * np.pi * np.cumsum(38 + 170 * np.exp(-t / .04)) / SR) * np.exp(-t / .3) + 1.2 * band(noise(t), 120, 2600) * np.exp(-t / .12) + .3 * band(noise(t), 100, 700) * np.exp(-t / .4))) * edge(t, .001, .2), .85)
t = tt(1.2); save('blow', (band(noise(t), 120, 1300) * np.exp(-t / .5) + .6 * rumble(t, 14 + 0 * t)) * edge(t, .04, .2), .55)
t = tt(4 * BEAT); save('rev', rumble(t, 22 + 95 * (t / t[-1]) ** 1.5) * (.35 + .65 * t / t[-1]) * edge(t, .1, .02), .6)
t = tt(8 * BEAT); save('redline', rumble(t, 118 + 14 * np.sin(2 * np.pi * t / (2 * BEAT))) * edge(t, .02, .1), .45)
t = tt(.12); save('valve', (sum(g * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, g, d in ((620, 1, .02), (1480, .5, .015))) + .4 * band(noise(t), 500, 3000) * np.exp(-t / .006)) * edge(t, .001, .02), .5)
cues = [dict(t=0, layer='MUS', snd='./music/theme.wav', g=-14, d=30.05, desc='phonk loop')]
def sfx(q, snd, g, desc, **k): cues.append(dict(t=round(float(q), 3), layer='SFX', snd=snd, g=g, desc=desc, **k))
W, O, Z, L = './sfx/', './../sfx/', './../sandwich/sfx/', './../washer/sfx/'
sfx(.88, W + 'starter.wav', -13, 'starter motor'); sfx(1.4, O + 'fill_squish.wav', -10, 'Nib is squashed')
sfx(at(0) + .02, W + 'valve.wav', -12, 'intake valve opens'); sfx(at(0) + .05, W + 'suck.wav', -12, 'suck', d=2.6, rate=.55); sfx(at(1.5), W + 'valve.wav', -12, 'intake valve shuts', rate=.85); sfx(at(1.5) + .1, W + 'squeeze.wav', -12, 'squeeze', rate=.53)
sfx(at(3), W + 'bang.wav', -3, 'BANG'); sfx(at(4.5), W + 'valve.wav', -12, 'exhaust valve opens'); sfx(at(4.5) + .03, W + 'blow.wav', -11, 'blow', rate=.6); sfx(at(6) - .2, O + 'fill_squish.wav', -14, 'squashed again', rate=1.1)
for b, g in ((7, -7), (8.5, -8), (9.5, -8)): sfx(at(b), W + 'bang.wav', g, 'bang', rate=1.12)
for b in (6, 6.5, 7.5, 8, 8.75, 9, 9.75): sfx(at(b), W + 'valve.wav', -16, 'valve tick', rate=1.1)
sfx(at(10), W + 'rev.wav', -9, 'pedal down'); sfx(at(10) + .02, Z + 'charge.wav', -13, 'Nib powers up'); sfx(at(DROPB), W + 'bang.wav', -3, 'four cylinders'); sfx(at(DROPB) + .05, W + 'redline.wav', -15, 'redline')
sfx(at(13), W + 'blow.wav', -10, 'blown out'); sfx(at(13.4), W + 'bang.wav', -5, 'backfire', rate=1.2); sfx(at(13.4) + .15, './../toaster/sfx/fall.wav', -17, 'over the car', rate=.62); sfx(at(14.25), W + 'suck.wav', -11, 'into the scoop', rate=1.5); sfx(0, L + 'flop.wav', -8, 'lands on the piston', rate=1.2)
for q in (.2, at(0) + .25, at(0) + 1.5, at(1.5) + .25, at(3) - .85, at(3) + 1.65, at(4.5) + .25, at(4.5) + 1.55, at(6) + .7): sfx(q, O + 'label_pop.wav', -19, 'label pop')
for c in cues: assert os.path.exists(os.path.join(HERE, c['snd'])), c
json.dump(dict(length=30.05, lufs=-14, bus_ratio=1.5, cues=sorted(cues, key=lambda c: c['t'])), open(os.path.join(HERE, 'cues.json'), 'w'), indent=1)
k = sorted(q % 30 for q in kicks); assert np.diff(k + [k[0] + 30]).min() > .2; print(len(cues), 'cues', len(k), 'kicks')
