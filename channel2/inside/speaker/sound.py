# Soundtrack for "How a Speaker Works": hard phonk in F sharp minor with a flat second. Writes music, sfx, beats.js, cues.json.
import json, os, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
import phonk as P
from phonk import SR, N, BEAT, hz, lowpass, tt, band
P.BEAT = BEAT = 60 / 160; rng = np.random.default_rng(67); DROP = 2.2   # faster than the kit's 128
at = lambda bar, b=0: DROP + (bar * 4 + b) * BEAT
def put(out, x, bar, b, g): P.put(out, x, at(bar, b), g)
PEAK = (13, 14, 15); BUILD, FALL, INTRO = 12, 18, 19; DROPB, LAND = 13, 18.5   # bars, as in speaker.js
RIFFS = [[(0, 'F#4'), (.75, 'F#4'), (1.25, 'A4'), (1.5, 'F#4'), (2, 'G4'), (2.75, 'G4'), (3.25, 'F#4'), (3.5, 'E4')], [(0, 'F#4'), (.75, 'F#4'), (1.25, 'C#5'), (1.5, 'A4'), (2, 'C5'), (2.75, 'A4'), (3.25, 'G4'), (3.5, 'A4')],
         [(0, 'D5'), (.75, 'D5'), (1.25, 'C#5'), (1.5, 'A4'), (2, 'C#5'), (2.75, 'A4'), (3.25, 'G4'), (3.5, 'F#4')], [(0, 'G4'), (.75, 'G4'), (1.25, 'B4'), (1.5, 'D5'), (2, 'C#5'), (2.75, 'F4'), (3.25, 'G#4'), (3.5, 'F4')]]
ROOTS = [('F#1', 'F#1', 'G1', 'E1'), ('F#1', 'F#1', 'C2', 'A1'), ('D1', 'D1', 'C#1', 'A1'), ('G1', 'G1', 'C#1', 'C#1')]   # one per beat; the bass answers between the kicks and stops before the next one
KICKS = [(0, 1, 2, 2.75, 3.5), (0, 1, 1.75, 2.5, 3.25)]; HARD = np.arange(0, 4, .5)   # every kick throws the cone, and the cone throws Nib
bells, low, drums, fx, ks = (np.zeros(N) for _ in range(5)); K, S, H, O_H, kicks = P.hard_kick(), P.snare(), P.hat(), P.hat(.16), []
t = tt(.24); K = np.clip(1.5 * K * np.exp(-t / .16) + .5 * lowpass(P.grit(K, 4), 3000) * np.exp(-t / .06) + 1.1 * band(rng.standard_normal(len(t)), 1200, 4500) * np.exp(-t / .006), -1.3, 1.3)   # driven again, so the knock reads on a phone
BELL = {n: P.lead(hz(n), .24) for r in RIFFS for _, n in r}
def kick(bar, b, g=1): put(drums, K, bar, b, g); put(ks, np.exp(-(tt(.2) / .085) ** 3), bar, b, 1); kicks.append(at(bar, b))
for bar in range(20):
    r = bar % 4
    if bar == FALL: kick(bar, 2); put(low, P.sub808(hz('F#2'), .7, .5), bar, 2, 1); kick(bar, 3); put(drums, S, bar, 3, .8); [put(bells, BELL[n], bar, b, .8) for b, n in RIFFS[0] if b >= 2]; continue   # he drops through silence and lands on beat 2
    for b, n in RIFFS[r]:
        put(bells, BELL[n], bar, b, .45 if bar == BUILD else 1)
        if bar in PEAK: put(bells, P.cowbell(hz(n) * 1.498, .22, 3), bar, b, .5)
    if bar == BUILD: continue
    for q, n in enumerate(ROOTS[r]): [put(low, P.sub808(hz(n), d, 1 if q < 3 else (.75, 2, .75, 1.5)[r], 7), bar, q + b, 1) for b, d in (((.25, .095), (.75, .095)) if bar in PEAK else ((.5, .175),))]
    for b in (1, 3): put(drums, S, bar, b, .95)
    for b in np.arange(.5, 4): put(drums, O_H, bar, b, .5)
    for b in np.arange(0, 4, .25): put(drums, H, bar, b, .28)
    for b in ((0, 1.5, 2.75) if bar in PEAK else (3.5,)): put(fx, P.stab(hz(['F#3', 'F#3', 'D3', 'G3'][r]), .26), bar, b, .65)
    for b in HARD if bar in PEAK else KICKS[bar % 2]: kick(bar, b)
P.write_beats(os.path.join(HERE, 'beats.js'), kicks)
put(fx, P.swell(3.75 * BEAT, 46, 185, .5), INTRO, 0, .5); put(fx, P.swell(3.75 * BEAT, 46, 185, .25), BUILD, 0, .7)
for b in [0, .5, 1, 1.5] + list(np.arange(2, 3, .25)) + list(np.arange(3, 3.75, .125)): put(drums, S, BUILD, b, .2 + .16 * b)
for b in (3.25, 3.5, 3.75): put(drums, S, INTRO, b, .7)
s = np.arange(N) / SR; bells = P.room(bells, .16)
body = np.tanh(2 * low); dirt = P.loop_lowpass(P.grit(np.clip(2.2 * low, -1, 1) + .5 * np.sin(4 * low), 4), 2600)
duck = 1 - .9 * np.clip(ks, 0, 1); i = int(at(DROPB) * SR); duck[i:i + int(.35 * SR)] *= np.linspace(.2, 1, int(.35 * SR))
x = .95 * bells + .25 * body + 1.4 * dirt + .75 * fx; x -= .6 * P.loop_lowpass(x, 85)
x = np.tanh(1.7 * np.clip(1.4 * x, -1.6, 1.6)) * duck   # crushed first, ducked after, so the kicks land in a real gap
x = np.tanh(1.2 * (.62 * x + .95 * drums)); x = P.loop_lowpass(x, 6500); x *= np.interp(s, [at(DROPB) - .01, at(DROPB), at(16) - .02, at(16)], [.88, 1, 1, .88])
x *= np.clip(np.minimum(s, 30 - s) / .004, 0, 1); x -= x.mean(); x /= np.abs(x).max() / .89
i, j = int(at(16, 1) * SR), int(at(17) * SR); x[i:j] = 1.25 * P.loop_lowpass(x, 420)[i:j]   # inside the ear: the song through flesh
os.makedirs(os.path.join(HERE, 'music'), exist_ok=True); sf.write(os.path.join(HERE, 'music', 'theme.wav'), np.r_[x, x[:SR // 10]].astype(np.float32), SR)

# ---- effects ----
def save(name, y, peak=.6): sf.write(os.path.join(HERE, 'sfx', name + '.wav'), (y / np.abs(y).max() * peak).astype(np.float32), SR)
def edge(t, a=.002, b=.05): return np.clip(t / a, 0, 1) * np.clip((t[-1] - t) / b, 0, 1)
noise = lambda t: rng.standard_normal(len(t))
ring = lambda t, parts: sum(g * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, g, d in parts)
t = tt(3.0); save('hum', np.tanh(2 * np.sin(2 * np.pi * 60 * t) + .6 * np.sin(2 * np.pi * 180 * t)) * (.5 + .5 * np.abs(np.sin(np.pi * t / .75))) * edge(t, .1, .3), .5)   # current swells with each push and pull
def shove(up): t = tt(.6); u = t / .6; return (np.sin(2 * np.pi * np.cumsum(70 * 2 ** (u if up else -u * .8)) / SR) + .35 * band(noise(t), 150, 700)) * np.sin(np.pi * u) ** 1.3
save('push', shove(True), .6); save('pull', shove(False), .6)
t = tt(1.4); save('boom', np.tanh(3 * (np.sin(2 * np.pi * np.cumsum(36 + 150 * np.exp(-t / .05)) / SR) * np.exp(-t / .4) + .7 * band(noise(t), 100, 1500) * np.exp(-t / .12))) * edge(t, .001, .3), .85)
t = tt(2.2); save('surf', band(noise(t), 200, 1500) * (.35 + .65 * t / 2.2) * (.7 + .3 * np.sin(2 * np.pi * 7 * t)) * edge(t, .1, .05), .5)
t = tt(.5); save('drum_skin', np.tanh(2 * np.sin(2 * np.pi * np.cumsum(130 + 90 * np.exp(-t / .03) + 14 * np.sin(2 * np.pi * 13 * t)) / SR)) * np.exp(-t / .14) * edge(t, .001, .1), .7)
cues = [dict(t=0, layer='MUS', snd='./music/theme.wav', g=-12, d=30.05, desc='phonk loop')]
def sfx(q, snd, g, desc, **k): cues.append(dict(t=round(float(q), 3), layer='SFX', snd=snd, g=g, desc=desc, **k))
W, O, Z, L = './sfx/', './../sfx/', './../sandwich/sfx/', './../washer/sfx/'
sfx(at(0) - .02, './../keyboard/sfx/zap_1.wav', -17, 'signal arrives'); sfx(at(0), W + 'hum.wav', -17, 'current'); sfx(at(2), W + 'hum.wav', -17, 'coil energised')
for b in (4, 5, 6, 7): sfx(at(b), W + 'push.wav', -10, 'coil pushed up'); sfx(at(b, 2), W + 'pull.wav', -11, 'coil pulled down')
sfx(at(8), W + 'boom.wav', -8, 'first real throw'); sfx(at(10), W + 'boom.wav', -8, 'louder')
for b in (8.25, 9, 9.5, 10.5, 11, 11.5): sfx(at(b), O + 'boing.wav', -20, 'Nib thrown', rate=.8)
sfx(at(BUILD), Z + 'charge.wav', -11, 'volume up, Nib powers up'); sfx(at(DROPB), W + 'boom.wav', -3, 'max volume'); sfx(at(14.5), Z + 'blast.wav', -9, 'launched'); sfx(at(14.5) + .05, W + 'surf.wav', -12, 'surfing the wave')
sfx(at(16), W + 'boom.wav', -7, 'hits the eardrum')
for b in (0, 1, 2, 2.75, 3.5): sfx(at(16, b), W + 'drum_skin.wav', -8, 'eardrum shakes')
sfx(at(17), O + 'boing.wav', -12, 'flung back', rate=.7); sfx(at(17) + .1, './../toaster/sfx/fall.wav', -16, 'falls', rate=.6); sfx(0, L + 'flop.wav', -8, 'lands on the cone', rate=1.2)
for q in (.2, at(0) + .35, at(0) + 1.65, at(2) + .3, at(2) + 1.65, at(4) + .25, at(4) + 1.6, at(4) + 3.1, at(4) + 4.6, at(8) + .5, at(8) + 3, at(13) + .3, at(16) + .2): sfx(q, O + 'label_pop.wav', -19, 'label pop')
for c in cues: assert os.path.exists(os.path.join(HERE, c['snd'])), c
json.dump(dict(length=30.05, lufs=-14, bus_ratio=1.5, cues=sorted(cues, key=lambda c: c['t'])), open(os.path.join(HERE, 'cues.json'), 'w'), indent=1)
k = sorted(q % 30 for q in kicks); assert np.diff(k + [k[0] + 30]).min() > .18; print(len(cues), 'cues', len(k), 'kicks')
