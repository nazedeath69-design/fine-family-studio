# Soundtrack for "Inside the Toaster": hard phonk in C minor with a flat second. Writes music, sfx, beats.js, cues.json.
import json, os, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
import phonk as P
from phonk import SR, N, BEAT, hz, lowpass, tt, band
rng = np.random.default_rng(41); DROP = 2.4
at = lambda bar, b=0: DROP + (bar * 4 + b) * BEAT
def put(out, x, bar, b, g): P.put(out, x, at(bar, b), g)
SMOKE, STUCK, CHARGE, POP, LAND = 6, 8, 10, 11, 29.95; PEAK = (11, 12); HALF = (1, 13); THIN = (CHARGE, 14, 15)   # bars, as in toaster.js
RIFFS = [[(0, 'C5'), (.5, 'C5'), (1, 'G4'), (1.75, 'C#5'), (2.5, 'C5'), (3, 'D#5'), (3.5, 'C#5')], [(0, 'C5'), (.5, 'A#4'), (1, 'G4'), (1.75, 'G#4'), (2.5, 'G4'), (3.25, 'F4'), (3.5, 'D#4')],
         [(0, 'G#4'), (.5, 'G#4'), (1, 'D#5'), (1.75, 'C5'), (2.5, 'G#4'), (3, 'G4'), (3.5, 'G#4')], [(0, 'C#5'), (.5, 'C#5'), (1, 'F5'), (1.75, 'C#5'), (2.25, 'B4'), (2.75, 'D5'), (3.25, 'G4'), (3.5, 'B4')]]
BASS = [[(0, 'C2', .6, .5), (1, 'C1', .5, 1), (1.75, 'C#1', .5, 1), (2.5, 'C1', .6, 2)], [(0, 'C2', .6, .5), (1, 'C1', .5, 1), (1.75, 'G#1', .5, 1), (2.5, 'G1', .7, .9)],
        [(0, 'G#1', .6, 1), (1, 'G#1', .5, .5), (1.75, 'D#1', .5, 1), (2.5, 'G#1', .6, 1.12)], [(0, 'C#1', .6, 1), (1, 'C#1', .5, 2), (2.25, 'G1', .7, 1), (3.25, 'G1', .3, 2)]]
KICKS = [(0, 1, 1.75, 2.5, 3.5), (0, .5, 1.75, 2.5, 3.25)]; HARD = (0, .5, 1, 1.5, 2, 2.5, 3, 3.5)
bells, low, drums, fx, ks = (np.zeros(N) for _ in range(5)); K, S, H, kicks = P.hard_kick(), P.snare(), P.hat(), []
BELL = {n: P.lead(hz(n)) for r in RIFFS for _, n in r}
def kick(bar, b, g=1): put(drums, K, bar, b, g); put(ks, np.exp(-tt(.3) / .075), bar, b, 1); kicks.append(at(bar, b))
for bar in range(16):
    r = bar % 4
    for b, n in RIFFS[r][::2] if bar in THIN + HALF else RIFFS[r]:
        if bar == 14: continue
        put(bells, BELL[n], bar, b, .3 if bar in THIN else .75 if bar in HALF else 1)
        if bar in PEAK: put(bells, P.cowbell(hz(n) * 1.498, .3, 3), bar, b, .5)
    if bar in HALF: put(low, P.sub808(hz('C2'), 1.5, .5), bar, 0, .9); kick(bar, 0); kick(bar, 2.5); put(drums, S, bar, 2, .8); continue
    if bar in THIN: continue
    for b, n, d, s in BASS[r]: put(low, P.sub808(hz(n), d, s, 5), bar, b, 1)
    for b in (1, 3): put(drums, S, bar, b, .8)
    for b in np.arange(.5, 4, 1): put(drums, H, bar, b, .5)
    for b in np.arange(3, 4, .125 if r == 3 else .25) if r % 2 or bar in PEAK else (): put(drums, H, bar, b, .35)
    for b in ((1, 2.75) if bar in PEAK else (3,)): put(fx, P.stab(hz(['C3', 'C3', 'G#3', 'C#3'][r])), bar, b, .6)
    for b in HARD if bar in PEAK else KICKS[bar % 2]: kick(bar, b)
land = (LAND - DROP) / (4 * BEAT); kick(land, 0); put(low, P.sub808(hz('C2'), 1.2, .5), land, 0, 1); P.write_beats(os.path.join(HERE, 'beats.js'), kicks)
put(fx, P.swell(3.6 * BEAT, 52, 208, .5), 15, .15, .8); put(fx, P.swell(3.75 * BEAT, 52, 208, .25), CHARGE, 0, .6)
for b in [0, 1, 1.5, 2, 2.25, 2.5, 2.75] + list(np.arange(3, 3.75, .125)): put(drums, S, CHARGE, b, .18 + .14 * b)
for b in (3, 3.25, 3.5): put(drums, S, 15, b, .2 + .3 * (b - 3))
s = np.arange(N) / SR; bells = P.room(bells, .16)
body = np.tanh(2 * low); dirt = P.loop_lowpass(P.grit(np.clip(2.2 * low, -1, 1) + .5 * np.sin(4 * low), 4), 2600)
duck = 1 - .72 * np.clip(ks, 0, 1); i = int(at(POP) * SR); duck[i:i + int(.35 * SR)] *= np.linspace(.2, 1, int(.35 * SR))
x = (.95 * bells + .2 * body + 1.15 * dirt + .75 * fx) * duck + .68 * drums; x -= .6 * P.loop_lowpass(x, 85)
x = np.tanh(1.3 * np.clip(1.25 * x, -1.6, 1.6)); x = P.loop_lowpass(x, 5200); x *= np.interp(s, [at(POP) - .01, at(POP), at(13) - .02, at(13)], [.84, 1, 1, .84])
x *= np.clip(np.minimum(s, 30 - s) / .004, 0, 1); x -= x.mean(); x /= np.abs(x).max() / .89
os.makedirs(os.path.join(HERE, 'music'), exist_ok=True); sf.write(os.path.join(HERE, 'music', 'theme.wav'), np.r_[x, x[:SR // 10]].astype(np.float32), SR)

# ---- effects ----
def save(name, y, peak=.6): sf.write(os.path.join(HERE, 'sfx', name + '.wav'), (y / np.abs(y).max() * peak).astype(np.float32), SR)
def edge(t, a=.002, b=.05): return np.clip(t / a, 0, 1) * np.clip((t[-1] - t) / b, 0, 1)
noise = lambda t: rng.standard_normal(len(t))
ring = lambda t, parts: sum(g * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, g, d in parts)
t = tt(.45); save('clack', (ring(t, [(190, 1, .05), (430, .7, .06), (1130, .4, .05), (1770, .25, .07)]) + .7 * band(noise(t), 300, 2500) * np.exp(-t / .02)) * edge(t), .8)   # lever slams home
t = tt(.8); save('spring', np.sin(2 * np.pi * np.cumsum(260 + 60 * np.sin(2 * np.pi * 23 * t) * np.exp(-t / .3)) / SR) * np.exp(-t / .2) * edge(t), .5)
t = tt(1.3); save('ding', ring(t, [(1320, 1, .4), (2640, .3, .2), (3300, .12, .1)]) * edge(t), .4)
t = tt(4.0); pops = np.zeros(len(t))
for q in rng.uniform(0, 3.9, 90): u = tt(.02); i = int(q * SR); pops[i:i + len(u)] += band(noise(u), 500, 3500) * np.exp(-u / .003) * rng.uniform(.3, 1.6)
save('crackle', (pops + .12 * band(noise(t), 150, 700)) * edge(t, .4, .5), .5)
t = tt(.35); save('strain', np.tanh(2 * np.sin(2 * np.pi * np.cumsum(95 + 60 * t / .35 + 14 * np.sign(np.sin(2 * np.pi * 34 * t))) / SR)) * np.sin(np.pi * t / .35), .5)   # metal groans
t = tt(.9); save('fall', np.sin(2 * np.pi * np.cumsum(760 * 2 ** (-1.8 * t / .9)) / SR) * edge(t, .05, .05), .35)   # cartoon fall
cues = [dict(t=0, layer='MUS', snd='./music/theme.wav', g=-14, d=30.05, desc='phonk loop')]
def sfx(q, snd, g, desc, **k): cues.append(dict(t=round(float(q), 3), layer='SFX', snd=snd, g=g, desc=desc, **k))
W, O, Z = './sfx/', './../sfx/', './../sandwich/sfx/'
sfx(1.8, './../washer/sfx/flop.wav', -14, 'bread lands on the lifter', rate=1.3); sfx(at(0), W + 'clack.wav', -7, 'lever slams down'); sfx(at(0) + .05, W + 'spring.wav', -17, 'spring')
sfx(at(1) + .3, O + 'sparkle.wav', -19, 'mom?')
for b, g in ((2.5, -21), (4.6, -18), (6.6, -16), (8.2, -16)): sfx(at(b), W + 'crackle.wav', g, 'crackling heat')
for b in (3, 4.5, 6, 7.25): sfx(at(b), Z + 'steam.wav', -18, 'hot feet')
for b in (8.25, 8.75, 9.25, 9.6): sfx(at(b), W + 'strain.wav', -14, 'jammed lever', rate=.9 + (b % 1) * .3)
sfx(at(10) + .02, Z + 'charge.wav', -10, 'Nib powers up'); sfx(at(POP), './../washer/sfx/burst.wav', -4, 'launch'); sfx(at(POP), W + 'clack.wav', -8, 'lever flies up', rate=1.2); sfx(at(POP) + .06, W + 'ding.wav', -13, 'ding')
sfx(at(12.75), O + 'zoom_whoosh.wav', -15, 'hand reaches in'); sfx(at(13.25), './../washer/sfx/flop.wav', -10, 'grab', rate=1.5); sfx(at(13.35), O + 'zoom_whoosh.wav', -16, 'mom is gone', rate=1.2)
sfx(at(14.25), W + 'fall.wav', -16, 'he drops'); sfx(0, './../washer/sfx/flop.wav', -7, 'lands in the crumbs'); sfx(.05, O + 'crumble.wav', -18, 'crumbs settle')
for q in (at(0) + .15, at(1) + .3, at(2.5) + .5, at(4) + 1.1, at(8) + .5, at(13.25) + .15): sfx(q, O + 'label_pop.wav', -19, 'label pop')
for c in cues: assert os.path.exists(os.path.join(HERE, c['snd'])), c
json.dump(dict(length=30.05, lufs=-14, bus_ratio=1.5, cues=sorted(cues, key=lambda c: c['t'])), open(os.path.join(HERE, 'cues.json'), 'w'), indent=1)
k = sorted(q % 30 for q in kicks); assert np.diff(k + [k[0] + 30]).min() > .2; print(len(cues), 'cues', len(k), 'kicks')
