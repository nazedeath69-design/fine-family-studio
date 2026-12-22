# Soundtrack for "How a Car Engine Works": hard phonk in E minor with a flat second. Writes music, sfx, beats.js, cues.json.
import json, os, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
import phonk as P
from phonk import SR, N, BEAT, hz, lowpass, tt, band
P.BEAT = BEAT = 60 / 160; rng = np.random.default_rng(53); DROP = 2.2   # faster than the kit's 128
at = lambda bar, b=0: DROP + (bar * 4 + b) * BEAT
def put(out, x, bar, b, g): P.put(out, x, at(bar, b), g)
PEAK = (13, 14, 15); BUILD, FALL, INTRO = 12, 18, 19; DROPB, LAND = 13, 18.5   # bars, as in engine.js
RIFFS = [[(0, 'E4'), (.5, 'E4'), (1, 'B4'), (1.5, 'E4'), (2, 'F4'), (2.5, 'E4'), (3, 'G4'), (3.5, 'F4')], [(0, 'E4'), (.5, 'D4'), (1, 'E4'), (1.75, 'A#4'), (2.25, 'B4'), (2.75, 'A#4'), (3.25, 'G4'), (3.5, 'F4')],
         [(0, 'C5'), (.5, 'C5'), (1, 'G4'), (1.5, 'C5'), (2, 'B4'), (2.5, 'A4'), (3, 'G4'), (3.5, 'E4')], [(0, 'F4'), (.5, 'A4'), (1, 'C5'), (1.5, 'A4'), (2, 'B4'), (2.5, 'D#5'), (3, 'F#4'), (3.5, 'D#4')]]
ROOTS = [('E1', 'E1', 'F1', 'G1'), ('E1', 'E1', 'A#1', 'G1'), ('C2', 'C2', 'B1', 'G1'), ('F1', 'F1', 'B1', 'B1')]   # one per beat; the bass answers between the kicks and stops before the next one
KICKS = [(0, 1, 2, 2.75, 3.5), (0, 1, 1.75, 2.5, 3.25)]; HARD = np.arange(0, 4, .5)   # every bang in the film sits on beat 0 or 2; at the drop, one cylinder per kick
bells, low, drums, fx, ks = (np.zeros(N) for _ in range(5)); K, S, H, O_H, kicks = P.hard_kick(), P.snare(), P.hat(), P.hat(.16), []
t = tt(.24); K = np.clip(1.5 * K * np.exp(-t / .16) + .5 * lowpass(P.grit(K, 4), 3000) * np.exp(-t / .06) + 1.1 * band(rng.standard_normal(len(t)), 1200, 4500) * np.exp(-t / .006), -1.3, 1.3)   # driven again, so the knock reads on a phone
BELL = {n: P.lead(hz(n), .24) for r in RIFFS for _, n in r}
def kick(bar, b, g=1): put(drums, K, bar, b, g); put(ks, np.exp(-(tt(.2) / .085) ** 3), bar, b, 1); kicks.append(at(bar, b))
for bar in range(20):
    r = bar % 4
    if bar == FALL: kick(bar, 2); put(low, P.sub808(hz('E2'), .7, .5), bar, 2, 1); kick(bar, 3); put(drums, S, bar, 3, .8); [put(bells, BELL[n], bar, b, .8) for b, n in RIFFS[0] if b >= 2]; continue   # he drops through silence and lands on beat 2
    for b, n in RIFFS[r]:
        put(bells, BELL[n], bar, b, .45 if bar == BUILD else 1)
        if bar in PEAK: put(bells, P.cowbell(hz(n) * 1.498, .22, 3), bar, b, .5)
    if bar == BUILD: continue
    for q, n in enumerate(ROOTS[r]): [put(low, P.sub808(hz(n), d, 1 if q < 3 else (.75, 2, .75, 1.5)[r], 7), bar, q + b, 1) for b, d in (((.25, .095), (.75, .095)) if bar in PEAK else ((.5, .175),))]
    for b in (1, 3): put(drums, S, bar, b, .95)
    for b in np.arange(.5, 4): put(drums, O_H, bar, b, .5)
    for b in np.arange(0, 4, .25): put(drums, H, bar, b, .28)
    for b in ((0, 1.5, 2.75) if bar in PEAK else (3.5,)): put(fx, P.stab(hz(['E3', 'E3', 'C3', 'F3'][r]), .26), bar, b, .65)
    for b in HARD if bar in PEAK else KICKS[bar % 2]: kick(bar, b)
P.write_beats(os.path.join(HERE, 'beats.js'), kicks)
put(fx, P.swell(3.75 * BEAT, 41, 165, .5), INTRO, 0, .5); put(fx, P.swell(3.75 * BEAT, 41, 165, .25), BUILD, 0, .7)
for b in [0, .5, 1, 1.5] + list(np.arange(2, 3, .25)) + list(np.arange(3, 3.75, .125)): put(drums, S, BUILD, b, .2 + .16 * b)
for b in (3.25, 3.5, 3.75): put(drums, S, INTRO, b, .7)
s = np.arange(N) / SR; bells = P.room(bells, .16)
body = np.tanh(2 * low); dirt = P.loop_lowpass(P.grit(np.clip(2.2 * low, -1, 1) + .5 * np.sin(4 * low), 4), 2600)
duck = 1 - .9 * np.clip(ks, 0, 1); i = int(at(DROPB) * SR); duck[i:i + int(.35 * SR)] *= np.linspace(.2, 1, int(.35 * SR))
x = .95 * bells + .25 * body + 1.4 * dirt + .75 * fx; x -= .6 * P.loop_lowpass(x, 85)
x = np.tanh(1.7 * np.clip(1.4 * x, -1.6, 1.6)) * duck   # crushed first, ducked after, so the kicks land in a real gap
x = np.tanh(1.2 * (.62 * x + .95 * drums)); x = P.loop_lowpass(x, 6500); x *= np.interp(s, [at(DROPB) - .01, at(DROPB), at(16) - .02, at(16)], [.88, 1, 1, .88])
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
t = tt(12 * BEAT); save('redline', rumble(t, 118 + 14 * np.sin(2 * np.pi * t / (2 * BEAT))) * edge(t, .02, .1), .45)
t = tt(.12); save('valve', (sum(g * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, g, d in ((620, 1, .02), (1480, .5, .015))) + .4 * band(noise(t), 500, 3000) * np.exp(-t / .006)) * edge(t, .001, .02), .5)
cues = [dict(t=0, layer='MUS', snd='./music/theme.wav', g=-12, d=30.05, desc='phonk loop')]
def sfx(q, snd, g, desc, **k): cues.append(dict(t=round(float(q), 3), layer='SFX', snd=snd, g=g, desc=desc, **k))
W, O, Z, L = './sfx/', './../sfx/', './../sandwich/sfx/', './../washer/sfx/'
sfx(.88, W + 'starter.wav', -13, 'starter motor'); sfx(1.4, O + 'fill_squish.wav', -10, 'Nib is squashed')
sfx(at(0) + .02, W + 'valve.wav', -12, 'intake valve opens'); sfx(at(0) + .05, W + 'suck.wav', -12, 'suck', d=2.6, rate=.55); sfx(at(2), W + 'valve.wav', -12, 'intake valve shuts', rate=.85); sfx(at(2) + .1, W + 'squeeze.wav', -12, 'squeeze', rate=.485)
sfx(at(4), W + 'bang.wav', -3, 'BANG'); sfx(at(6), W + 'valve.wav', -12, 'exhaust valve opens'); sfx(at(6) + .03, W + 'blow.wav', -11, 'blow', rate=.6); sfx(at(8) - .2, O + 'fill_squish.wav', -14, 'squashed again', rate=1.1)
for b, g in ((9, -7), (10.5, -8), (11.5, -8)): sfx(at(b), W + 'bang.wav', g, 'bang', rate=1.12)
for b in (8, 8.5, 9.5, 10, 10.75, 11, 11.75): sfx(at(b), W + 'valve.wav', -16, 'valve tick', rate=1.1)
sfx(at(BUILD), W + 'rev.wav', -9, 'pedal down'); sfx(at(BUILD) + .02, Z + 'charge.wav', -13, 'Nib powers up'); sfx(at(DROPB), W + 'bang.wav', -3, 'four cylinders'); sfx(at(DROPB) + .05, W + 'redline.wav', -17, 'redline')
sfx(at(16), W + 'blow.wav', -10, 'blown out'); sfx(at(16.5), W + 'bang.wav', -5, 'backfire', rate=1.2); sfx(at(16.5) + .15, './../toaster/sfx/fall.wav', -17, 'over the car', rate=.5); sfx(at(17.95), W + 'suck.wav', -11, 'into the scoop', rate=1.5); sfx(0, L + 'flop.wav', -8, 'lands on the piston', rate=1.2)
for q in (.2, at(0) + .25, at(0) + 1.5, at(2) + .25, at(4) - .85, at(4) + 1.65, at(6) + .25, at(6) + 1.55, at(8) + .7): sfx(q, O + 'label_pop.wav', -19, 'label pop')
for c in cues: assert os.path.exists(os.path.join(HERE, c['snd'])), c
json.dump(dict(length=30.05, lufs=-14, bus_ratio=1.5, cues=sorted(cues, key=lambda c: c['t'])), open(os.path.join(HERE, 'cues.json'), 'w'), indent=1)
k = sorted(q % 30 for q in kicks); assert np.diff(k + [k[0] + 30]).min() > .18; print(len(cues), 'cues', len(k), 'kicks')
