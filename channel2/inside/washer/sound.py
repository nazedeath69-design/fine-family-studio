# Soundtrack for "Inside the Washing Machine": hard phonk in G minor with a flat second, the riff rocks like the drum. Writes music, sfx, beats.js, cues.json.
import json, os, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
import phonk as P
from phonk import SR, N, BEAT, hz, lowpass, tt, band
rng = np.random.default_rng(29); DROP = 2.4
at = lambda bar, b=0: DROP + (bar * 4 + b) * BEAT
def put(out, x, bar, b, g): P.put(out, x, at(bar, b), g)
FILL, WASH, DRAIN, RINSE, SPIN, FULL, BOOM, TAIL, LAND = 0, 2, 7, 8, 10, 11, 12, 13, 29.95   # bars, as in washer.js
RIFFS = [[(0, 'G4'), (.75, 'D5'), (1.5, 'G4'), (2, 'G#4'), (2.75, 'D#5'), (3.5, 'D5')], [(0, 'G4'), (.75, 'A#4'), (1.5, 'G4'), (2, 'F#4'), (2.75, 'C5'), (3.25, 'A#4'), (3.5, 'G#4')],
         [(0, 'D#4'), (.75, 'A#4'), (1.5, 'D#4'), (2, 'F4'), (2.75, 'C5'), (3.5, 'A#4')], [(0, 'G#4'), (.5, 'G#4'), (1.25, 'D#5'), (2, 'F#4'), (2.5, 'A4'), (3, 'D5'), (3.5, 'C5')]]
BASS = [[(0, 'G1', .8, 1), (1.5, 'G1', .4, 2), (2, 'G#1', .7, 1), (3.5, 'G1', .3, 2)], [(0, 'G1', .8, 1), (1.5, 'G1', .4, 1), (2, 'F#1', .7, 1.06), (3.25, 'A#1', .4, .84)],
        [(0, 'D#1', .8, 1), (1.5, 'D#1', .4, 2), (2, 'F1', .7, 1), (3.5, 'D#1', .3, 2)], [(0, 'G#1', .8, 1), (1.25, 'G#1', .4, .5), (2, 'D1', .8, 2), (3.5, 'D2', .3, .5)]]
KICKS = [(0, .75, 2, 2.75, 3.5), (0, .75, 1.5, 2, 3.25)]; HARD = (0, .5, 1, 1.5, 2, 2.5, 3, 3.5)
bells, low, drums, fx, ks = (np.zeros(N) for _ in range(5)); K, S, H, kicks = P.hard_kick(), P.snare(), P.hat(), []
BELL = {n: P.lead(hz(n)) for r in RIFFS for _, n in r}
def kick(bar, b, g=1): put(drums, K, bar, b, g); put(ks, np.exp(-tt(.3) / .075), bar, b, 1); kicks.append(at(bar, b))
for bar in range(16):
    r = bar % 4; peak = bar in (FULL, BOOM); half = bar in (DRAIN, TAIL); thin = bar in (SPIN, 14, 15)
    for b, n in RIFFS[r][::2] if thin or half else RIFFS[r]:
        if bar == 14 and b >= 2: continue
        put(bells, BELL[n], bar, b, .3 if thin else .7 if half else 1)
        if peak: put(bells, P.cowbell(hz(n) * 1.498, .3, 3), bar, b, .5)
        elif bar in (3, 5, 6, 9): put(bells, BELL[n], bar, b + .25, .28)   # wet echo while the drum turns
    if half: put(low, P.sub808(hz('G1'), 1.5, .75), bar, 0, .9); kick(bar, 0); kick(bar, 2.75); put(drums, S, bar, 2, .8); continue
    if thin: continue
    for b, n, d, s in BASS[r]: put(low, P.sub808(hz(n), d, s, 5), bar, b, 1)
    for b in (1, 3): put(drums, S, bar, b, .8)
    for b in np.arange(.5, 4, 1): put(drums, H, bar, b, .5)
    for b in np.arange(3, 4, .125 if r == 3 else .25) if r % 2 or peak else (): put(drums, H, bar, b, .35)
    for b in ((1, 2.75) if peak else (2.5,)): put(fx, P.stab(hz(['G3', 'G3', 'D#3', 'G#3'][r])), bar, b, .6)
    for b in HARD if peak else KICKS[bar % 2]: kick(bar, b)
kick(14, 0, .8); kick(14, 1.5, .5); kick((LAND - DROP) / (4 * BEAT), 0, 1); P.write_beats(os.path.join(HERE, 'beats.js'), kicks)
put(low, P.sub808(hz('G1'), 1.2, .5), (LAND - DROP) / (4 * BEAT), 0, 1)
put(fx, P.swell(3.6 * BEAT, 49, 196, .5), 15, .15, .8); put(fx, P.swell(3.75 * BEAT, 49, 196, .25), SPIN, 0, .6)
for b in [0, 1, 1.5, 2, 2.25, 2.5, 2.75] + list(np.arange(3, 3.75, .125)): put(drums, S, SPIN, b, .18 + .14 * b)
for b in (3, 3.25, 3.5): put(drums, S, 15, b, .2 + .3 * (b - 3))
s = np.arange(N) / SR; bells = P.room(bells, .16)
wet = np.interp(s, [at(4), at(4) + .3, at(DRAIN) - .2, at(DRAIN)], [0, 1, 1, 0]); bells += wet * (.8 * P.loop_lowpass(bells, 1400) * 1.5 - bells)   # under water
body = np.tanh(2 * low); dirt = P.loop_lowpass(P.grit(np.clip(2.2 * low, -1, 1) + .5 * np.sin(4 * low), 4), 2600)
duck = 1 - .72 * np.clip(ks, 0, 1); i = int(at(BOOM) * SR); duck[i:i + int(.35 * SR)] *= np.linspace(.2, 1, int(.35 * SR))   # room for the burst
x = (.95 * bells + .2 * body + 1.15 * dirt + .75 * fx) * duck + .68 * drums; x -= .6 * P.loop_lowpass(x, 85)
x = np.tanh(1.3 * np.clip(1.25 * x, -1.6, 1.6)); x = P.loop_lowpass(x, 5200); x *= np.interp(s, [at(FULL) - .01, at(FULL), at(TAIL) - .02, at(TAIL)], [.84, 1, 1, .84])
x *= np.clip(np.minimum(s, 30 - s) / .004, 0, 1); x -= x.mean(); x /= np.abs(x).max() / .89
os.makedirs(os.path.join(HERE, 'music'), exist_ok=True); sf.write(os.path.join(HERE, 'music', 'theme.wav'), np.r_[x, x[:SR // 10]].astype(np.float32), SR)

# ---- effects ----
def save(name, y, peak=.6): sf.write(os.path.join(HERE, 'sfx', name + '.wav'), (y / np.abs(y).max() * peak).astype(np.float32), SR)
def edge(t, a=.02, b=.05): return np.clip(t / a, 0, 1) * np.clip((t[-1] - t) / b, 0, 1)
noise = lambda t: rng.standard_normal(len(t))
def drops(d, n, lo=300, hi=900):   # water: many tiny rising blips
    y = np.zeros(int(d * SR))
    for q in rng.uniform(0, d - .09, n): u = tt(.08); f = rng.uniform(lo, hi); i = int(q * SR); y[i:i + len(u)] += np.sin(2 * np.pi * (f * u + f * 3 * u * u)) * np.exp(-u / .02) * rng.uniform(.3, 1)
    return y
t = tt(3.2); save('pour', (band(noise(t), 250, 1800) * .5 * (1 + .3 * np.sin(2 * np.pi * 5 * t)) + drops(3.2, 150) * .6) * edge(t, .15, .5))
t = tt(.95); save('slosh', (band(noise(t), 150, 1100) * np.sin(np.pi * t / t[-1]) ** 2 + drops(.95, 22, 220, 600) * .7) * edge(t))
t = tt(1.7); f = 420 - 240 * t / 1.7; save('gurgle', (np.sin(2 * np.pi * np.cumsum(f * (1 + .35 * np.sign(np.sin(2 * np.pi * (6 + 7 * t) * t)))) / SR) * (.5 + .5 * np.sin(2 * np.pi * (6 + 7 * t) * t)) + .3 * band(noise(t), 200, 900)) * edge(t, .1, .2), .5)
t = tt(4 * BEAT * 2); u = np.clip(t / (4 * BEAT), 0, 1); f = 40 + 150 * u; m = 2 * np.pi * np.cumsum(f) / SR; save('motor', np.tanh(2 * (np.sin(m) + .5 * np.sin(2 * m) + .3 * np.sin(3 * m))) * (.55 + .45 * np.sin(2 * np.pi * np.cumsum(2 + 9 * u) / SR)) * (.2 + .8 * u) * edge(t, .1, .02))   # spins up for a bar, holds for a bar
t = tt(1.0); save('burst', np.tanh(2 * (np.sin(2 * np.pi * np.cumsum(40 + 130 * np.exp(-t / .06)) / SR) * np.exp(-t / .28) + 1.1 * band(noise(t), 150, 2200) * np.exp(-t / .22))) * edge(t, .001, .1), .8)
t = tt(.45); save('flop', (np.sin(2 * np.pi * np.cumsum(60 + 90 * np.exp(-t / .03)) / SR) * np.exp(-t / .1) + .5 * band(noise(t), 200, 1500) * np.exp(-t / .07)) * edge(t, .001, .05), .7)   # wet cloth lands
t = tt(.35); save('clink', sum(np.sin(2 * np.pi * q * t) * np.exp(-t / d) for q, d in ((1210, .09), (1930, .06), (2740, .03))) * edge(t, .001, .03), .4)

cues = [dict(t=0, layer='MUS', snd='./music/theme.wav', g=-14, d=30.05, desc='phonk loop')]
def sfx(q, snd, g, desc, **k): cues.append(dict(t=round(float(q), 3), layer='SFX', snd=snd, g=g, desc=desc, **k))
W = './sfx/'; O = './../sfx/'
sfx(at(0) + .05, W + 'pour.wav', -15, 'water pours in'); sfx(at(0) + .85, W + 'flop.wav', -14, 'sock, coin and tissue drop in'); sfx(at(0) + .95, W + 'clink.wav', -17, 'coin')
for b in range(2, 10):
    if b != 7: sfx(at(b, .6), W + 'slosh.wav', -15 - b % 2 * 2, 'the drum swings', rate=[1, .9, 1.1][b % 3]); sfx(at(b, 2.6), W + 'slosh.wav', -17, 'and swings back', rate=[.88, 1.05, .95][b % 3])
for b in (3.2, 5.4, 8.6): sfx(at(b), W + 'clink.wav', -20, 'coin on the drum', rate=1.1)
sfx(at(4, 1.5), O + 'bubbling.wav', -20, 'bubbles', d=2.5, fi=.3, fo=.5); sfx(at(5) + .2, O + 'crumble.wav', -18, 'the tissue falls apart')
sfx(at(7) + .05, W + 'gurgle.wav', -13, 'drain'); sfx(at(8) - .1, W + 'pour.wav', -16, 'clean water', d=1.5, fo=.3, rate=1.1); sfx(at(9.5), W + 'gurgle.wav', -16, 'drain again', rate=1.15)
sfx(at(SPIN), W + 'motor.wav', -11, 'spin cycle winds up'); sfx(at(SPIN) + .5, './../sandwich/sfx/charge.wav', -11, 'Nib powers up'); sfx(at(BOOM), W + 'burst.wav', -3, 'he bursts out')
for i in range(3): sfx(at(BOOM) + .25 + i * .47, './../sandwich/sfx/steam.wav', -18, 'steam')
sfx(at(TAIL) + .18, O + 'boing.wav', -16, 'lands'); sfx(at(TAIL) + .5, O + 'sparkle.wav', -16, 'squeaky clean'); sfx(29.45, O + 'zoom_whoosh.wav', -19, 'jeans fall', d=.5, fo=.1); sfx(0, W + 'flop.wav', -6, 'the next jeans land')
for q in (.35, at(0) + .5, at(2) + .7, at(4) + .4, at(4) + 2.8, at(8) + .6): sfx(q, O + 'label_pop.wav', -19, 'label pop')
for c in cues: assert os.path.exists(os.path.join(HERE, c['snd'])), c
json.dump(dict(length=30.05, lufs=-14, bus_ratio=1.5, cues=sorted(cues, key=lambda c: c['t'])), open(os.path.join(HERE, 'cues.json'), 'w'), indent=1)
gaps = np.diff(sorted(k % 30 for k in kicks) + [min(k % 30 for k in kicks) + 30]); assert gaps.min() > .2, gaps.min(); print(len(cues), 'cues', len(kicks), 'kicks')
