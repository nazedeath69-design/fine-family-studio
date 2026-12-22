# Soundtrack for "Inside the Keyboard": a hard phonk loop where every kick is a key slamming down, the made effects, and the cue list.
#   python3 sound.py          -> music/theme.wav, sfx/*.wav, beats.js, cues.json      (then see render.sh)
#   python3 sound.py mix.wav  -> run on the fresh mix, before ../cues.py: the mixer's compressor starts cold, so the first 2 s are replaced
#                                by the same 2 s from the second time round. The loop point sits inside the H slam, so its level must match.
# From earshot: sfx/src_key_*, step_*, crunch_*, splash, gurgle. Everything else is synthesized here.
import json, os, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
WRAP = 2.0
if len(sys.argv) > 1:
    x, sr = sf.read(sys.argv[1]); n, w, f = 30 * sr, int(WRAP * sr), sr // 20
    assert len(x) >= n + w, 'already joined or too short'
    i = int(np.argmax(np.abs(x) > 1e-4)); k = np.clip((w - np.arange(w)) / f, 0, 1); x[i:i + w] = x[n + i:n + i + w] * k + x[i:i + w] * (1 - k) if len(x) >= n + i + w else sys.exit('mix too short')
    sf.write(sys.argv[1], x, sr); sys.exit()
import phonk as P
from phonk import SR, N, BEAT, hz, lowpass, tt, band, hard_kick, snare, lead, stab, swell
# 128 BPM, 16 bars = 30 s, D minor with a flat second and a tritone. Bar 0 starts at DROP; everything wraps, so it loops.
DROP = 2.4; rng = np.random.default_rng(23)
def at(bar, b=0): return DROP + (bar * 4 + b) * BEAT
def put(out, x, bar, b, g): P.put(out, x, at(bar, b), g)
RUN, OLD, COFFEE, SHORT, CHARGE, BLAST, WIN, OPEN = 2, 4, 6, 8, 10, 11, 13, 15   # bars, as K in keyboard.js; OPEN = 0.525 to 2.4 s
REFIT, SLAM = at(WIN, 3), 29.95
RIFFS = [[(0, 'D4'), (.25, 'D4'), (1, 'G#4'), (1.5, 'G4'), (1.75, 'F4'), (2.5, 'D#4'), (3, 'D4'), (3.5, 'A3')], [(0, 'D4'), (.25, 'D4'), (1, 'A4'), (1.5, 'G#4'), (1.75, 'F4'), (2.5, 'G4'), (3.25, 'D#4'), (3.75, 'D4')],
         [(0, 'F4'), (.25, 'F4'), (1, 'D5'), (1.5, 'C5'), (1.75, 'A#4'), (2.5, 'A4'), (3, 'F4'), (3.5, 'G#4')], [(0, 'D#4'), (.25, 'D#4'), (1, 'A#4'), (1.5, 'A4'), (1.75, 'G4'), (2.5, 'D#4'), (3, 'G#4'), (3.5, 'C#4')]]
ANSWERS = [[(.5, 'D5'), (2, 'A4')], [(.5, 'F5'), (3, 'G#4')], [(.5, 'A#4'), (3.25, 'D5')], [(.5, 'G4'), (2.25, 'C#5')]]
BASS = [[(0, 'D1', .5, 1), (1, 'D1', .3, 1), (1.5, 'D1', .5, 1.41), (2.5, 'D1', .3, 1), (3, 'D1', .55, 2)], [(0, 'D1', .4, 1), (.75, 'D1', .5, 1), (1.75, 'D1', .4, 1.06), (2.5, 'F1', .3, 1), (3, 'D1', .6, .75)],
        [(0, 'A#1', .5, 1), (1, 'A#1', .3, 1), (1.5, 'A#1', .5, .5), (2.5, 'A#1', .3, 1), (3, 'C2', .55, .84)], [(0, 'D#1', .4, 1), (.75, 'D#1', .5, 2), (1.75, 'D#1', .4, 1), (2.5, 'D#1', .3, 1), (3, 'A1', .6, .67)]]   # beat, note, length s, slide
KICKS = {0: (0, 1, 1.5, 2.5, 3), 1: (0, .75, 1.75, 2.5, 3), RUN: (0, .5, 1, 2, 2.5, 3), RUN + 1: (0, .5, 1, 2, 2.5, 3.5), OLD: (0, 1.5, 2, 3.25), OLD + 1: (0, .75, 2, 3), COFFEE: (0, 1, 2, 2.75), COFFEE + 1: (0, 1, 2.25, 3),
         SHORT: (0, .5, 1, 2.25, 2.75, 3.25), SHORT + 1: (0, 1, 1.5, 2, 2.75, 3.25), CHARGE: (), BLAST: (0, .5, 1.25, 2, 2.5, 3.25), BLAST + 1: (0, .5, 1.25, 2, 2.75, 3.5), WIN: (0, 1.5), WIN + 1: (), OPEN: (0, 1.5, 2.5)}   # beats
kicks = sorted([at(b, k) % 30 for b, ks in KICKS.items() for k in ks] + [SLAM])
assert min(np.diff(kicks + [kicks[0] + 30])) >= .23 and not any(at(CHARGE) <= k < at(BLAST) - .01 or REFIT <= k < SLAM for k in kicks)
P.write_beats(os.path.join(HERE, 'beats.js'), kicks)
bells, low, drums, fx, pump = (np.zeros(N) for _ in range(5)); K, S, H = hard_kick(), snare(), P.hat()
BELL = {n: lead(hz(n)) for r in RIFFS + ANSWERS for _, n in r}
for k in kicks: P.put(drums, K, k); P.put(pump, np.exp(-tt(.3) / .075), k)
for bar in range(14):
    r, sneak, blast = bar % 4, bar in (OLD, OLD + 1), bar in (BLAST, BLAST + 1)
    if bar in (CHARGE, WIN): continue
    for b, n in RIFFS[r]: put(bells, BELL[n], bar, b, .6 if sneak else 1)
    if not sneak:
        for b, n in ANSWERS[r]: put(bells, BELL[n], bar, b, .5)
    for b, n, d, s in BASS[r]: put(low, P.sub808(hz(n), d, s, 5), bar, b, .75 if sneak else 1)
    for b in (1, 3): put(drums, S, bar, b, .45 if sneak else .8)
    for b in np.arange(.5, 4, 1): put(drums, H, bar, b, .3 if sneak else .5)
    if bar in (RUN, RUN + 1):   # galloping legs
        for b in np.arange(.25, 4, .5): put(drums, H, bar, b, .45)
    if blast:   # fifth above, two stabs, rolling hats
        for b, n in RIFFS[r]: put(bells, P.cowbell(hz(n) * 1.498, .3, 3), bar, b, .5)
        for b in (1.75, 3.75): put(drums, S, bar, b, .4)
        for b in np.arange(0, 4, .25): put(drums, H, bar, b, .35)
    if not sneak:
        for b in (0, 2) if blast else (2,): put(fx, stab(hz(('D3', 'D3', 'A#2', 'D#3')[r])), bar, b, .7)
# charge: a pedal note climbing by semitones, a doubling snare, a riser, then a gap
for i, b in enumerate(np.arange(0, 3.5, .5)): put(bells, lead(hz('D4') * 2 ** (i / 12)), CHARGE, b, .3 + .06 * i)
for b in [0, 1, 2, 2.5] + list(np.arange(3, 3.75, .125)): put(drums, S, CHARGE, b, .2 + .15 * b)
put(fx, swell(3.75 * BEAT, 37, 147, .5), CHARGE, 0, .8)
# comic tail at half time: a sagging line and a flat low stab. Then only a soft bell with each keycap that lands
for b, n in ((0, 'D4'), (.75, 'C#4'), (1.5, 'C4'), (2.25, 'B3')): put(bells, lead(hz(n), .4), WIN, b, .8)
put(drums, S, WIN, 1, .7); put(low, P.sub808(hz('D1'), .6, .84, 5), WIN, 0, 1); put(low, P.sub808(hz('G#1'), .55, .7, 5), WIN, 1.5, 1)
LANDS = [REFIT + .3 + .3 * i for i in (1, 2, 3, 4)]
for t, n in zip(LANDS, ('D4', 'F4', 'G4', 'G#4')): P.put(bells, P.cowbell(hz(n), .25, 1.4), t, .3)
# opening: the slam, three heavy kicks each with its own low note, a riser into the drop
for t, d in ((SLAM, .5), (at(OPEN) - 30, .6), (at(OPEN, 1.5) - 30, .4), (at(OPEN, 2.5) - 30, .5)): P.put(low, P.sub808(hz('D1'), d, 1, 5), t, .9)
P.put(bells, lead(hz('D4'), .4), SLAM, .8); P.put(bells, lead(hz('G#4'), .4), at(OPEN) - 30, .8); P.put(bells, lead(hz('D#4'), .4), at(OPEN, 1.5) - 30, .8)
P.put(fx, swell(1.75, 37, 147, .5), .6, .85)
for b in (3, 3.25, 3.5): put(drums, S, OPEN, b, .2 + .3 * (b - 3))

bells = P.room(bells, .16); body = np.tanh(2 * low); dirt = P.loop_lowpass(P.grit(np.clip(2.2 * low, -1, 1) + .5 * np.sin(4 * low), 4), 2600)   # clipped and folded 808: the part a phone plays
duck = 1 - .72 * np.clip(pump, 0, 1); i = int(at(BLAST) * SR); duck[i:i + int(.35 * SR)] *= np.linspace(.2, 1, int(.35 * SR))   # room for the blast
x = (.95 * bells + .2 * body + 1.15 * dirt + .75 * fx) * duck
for bar, b, n in ((SHORT, 1.5, 6), (SHORT, 3.5, 4), (SHORT + 1, .5, 4), (SHORT + 1, 2.25, 4), (SHORT + 1, 3.5, 4)):   # short circuit: a 1/32 slice sticks and repeats
    i, w = int(at(bar, b) * SR), int(BEAT / 8 * SR); g = x[i:i + w] * np.clip(np.minimum(np.arange(w), w - np.arange(w)) / (.003 * SR), 0, 1)
    for j in range(n): x[i + j * w:i + (j + 1) * w] = g * (1 if j % 2 else 1.3)
x += .68 * drums; x -= .6 * P.loop_lowpass(x, 85)   # trim the sub: weight goes where phones play
x = np.tanh(1.3 * np.clip(1.25 * x, -1.6, 1.6)); x = P.loop_lowpass(x, 5200)   # clip, then tape
s = np.arange(N) / SR; under = np.interp(s, [at(COFFEE) + .25, at(COFFEE) + .6, at(SHORT) - .12, at(SHORT)], [0, 1, 1, 0])   # ears under coffee
x = x * (1 - under) + 1.3 * P.loop_lowpass(x, 900) * under
x *= np.interp(s, [at(BLAST) - .01, at(BLAST), at(WIN) - .02, at(WIN)], [.84, 1, 1, .84])   # the blast bars hit hardest
x -= x.mean(); x /= np.abs(x).max() / .89
def save(p, y): sf.write(os.path.join(HERE, p), np.asarray(y, np.float32), SR)
os.makedirs(os.path.join(HERE, 'music'), exist_ok=True); save('music/theme.wav', np.r_[x, x[:int((WRAP + .1) * SR)]])

# ---- effects ----
def norm(y): return .7 * y / np.abs(y).max()
def ends(y, a=.001, r=.04): t = np.arange(len(y)) / SR; return y * np.clip(t / a, 0, 1) * np.clip((t[-1] - t) / r, 0, 1)
def clack(i, deep=1., ping=1.):   # a real key take over a wooden thock and a short inharmonic spring ping
    r, _ = sf.read(os.path.join(HERE, f'sfx/src_key_{i + 1}.wav')); r = r if r.ndim == 1 else r.mean(1); t = tt(.3); r = np.r_[r, np.zeros(len(t))][:len(t)]; f = [1, .93, 1.06, .97, 1.1][i] / deep
    thock = sum(g * np.sin(2 * np.pi * np.cumsum(f * m * (1 + .5 * np.exp(-t / .006))) / SR) * np.exp(-t / d) for m, g, d in ((168, 1, .05), (395, .9, .032), (730, .6, .018)))
    spring = sum(np.sin(2 * np.pi * f * m * t) * np.exp(-t / .045) for m in (1130, 1510, 1985)) * np.clip((t - .012) / .004, 0, 1)
    return ends(norm(band(norm(r), 90, 4200) + .75 * thock + .07 * ping * spring))
def later(n, *hits):   # hits: (time, sound, gain)
    y = np.zeros(int(n * SR))
    for t, h, g in hits: a = int(t * SR); h = h[:len(y) - a]; y[a:a + len(h)] += g * h
    return y
C = [clack(i) for i in range(5)]
for i, c in enumerate(C): save(f'sfx/clack_{i + 1}.wav', c)
save('sfx/capdrop.wav', norm(later(.34, (0, C[2], 1), (.075, C[4], .4), (.125, C[0], .22))))   # a keycap lands, two small bounces
t = tt(.55); boom = np.sin(2 * np.pi * np.cumsum(46 + 90 * np.exp(-t / .04)) / SR) * np.exp(-t / .16)
save('sfx/slam.wav', ends(np.tanh(1.4 * later(.55, (0, clack(1, 1.35, 1.6), 1.3), (0, boom, .8), (.012, C[3], .5)))))   # the new H goes home
for i in range(3):   # electric zap: a buzzing arc that breaks up
    t = tt([.3, .22, .4][i]); buzz = np.sign(np.sin(2 * np.pi * np.cumsum(110 * [1, 1.33, .8][i] * (1 + .3 * np.sin(2 * np.pi * 17 * t))) / SR)); gate = np.repeat(rng.random(len(t) // 380 + 1) > .35, 380)[:len(t)]; gate = lowpass(gate.astype(float), 900)
    save(f'sfx/zap_{i + 1}.wav', ends(norm(band((buzz * .7 + 1.2 * rng.standard_normal(len(t)) * (buzz > 0)) * gate, 250, 2600) * np.exp(-t / (len(t) / SR * .5)))))

# ---- cues ----
cues = [dict(t=0, layer='MUS', snd='./music/theme.wav', g=-14, d=30 + WRAP + .05, desc='phonk loop')]
def sfx(t, snd, g, desc, **k):
    t = round(float(t), 3); cues.append(dict(t=t, layer='SFX', snd=snd, g=g, desc=desc, **k))
    if t < WRAP: cues.append(dict(cues[-1], t=round(t + 30, 3), desc=desc + ' (second time round)'))
def level(t): return -17 if t < DROP or at(OLD) <= t < at(COFFEE) else -15
for i, k in enumerate(kicks):   # keys bottom out 45 ms after the kick, so the clack answers it. No keys are left on the board from the blast on
    if at(CHARGE) <= k: continue
    sfx(k + .03, f'./sfx/clack_{i * 3 % 5 + 1}.wav', level(k) + (-1.5, 0, -1)[i % 3], 'key slams')
for i, t in enumerate(np.arange(at(RUN) + .05, at(OLD) - .3, BEAT / 4)): sfx(t, f'./sfx/step_{i % 4 + 1}.wav', -16.5 - 2 * (i % 2), 'tiny feet on the steel plate', d=.12, fo=.05, rate=1.45 + .1 * (i % 3))
for i, b in enumerate((.25, .75, 1.25, 2.5, 3.0, 3.75, 4.5, 5.25, 5.75, 6.5, 7.25)): sfx(at(OLD, b), f'./sfx/crunch_{i % 3 + 1}.wav', -13 - 1.5 * (i % 2), 'old crumbs crunch', rate=[.8, .95, .7][i % 3])
sfx(at(COFFEE), './sfx/splash.wav', -6, 'coffee crashes in'); sfx(at(COFFEE) + .35, './sfx/gurgle.wav', -9, 'coffee fills the case', rate=.8, d=3.2, fi=.15, fo=.4); sfx(at(COFFEE + 1), './../sfx/bubbling.wav', -16, 'bubbles', d=1.8, fi=.1, fo=.3)
for i, b in enumerate((0, 1.5, 2, 3.5, 4.5, 5.25, 6.25, 7.5)): sfx(at(SHORT, b), f'./sfx/zap_{i % 3 + 1}.wav', -7.5 - 1.5 * (i % 3 == 1), 'short circuit', rate=[1, 1.1, .9, 1.2][i % 4])
for i, b in enumerate((.5, 1.5, 2.5, 3)): sfx(at(CHARGE, b), f'./sfx/zap_{i % 3 + 1}.wav', -13, 'arcs run into Nib', rate=1 + .1 * i)
sfx(at(CHARGE), './../sandwich/sfx/charge.wav', -8, 'Nib powers up'); sfx(at(BLAST), './../sandwich/sfx/blast.wav', -3, 'blast: the H key goes', rate=.88); sfx(at(BLAST + 1), './../sandwich/sfx/blast.wav', -7, 'second push', rate=1.05); sfx(at(BLAST) + .1, './sfx/splash.wav', -9, 'coffee blown out', rate=1.15)
for i, d in enumerate((1, -1, 2, -2, 3)): sfx(at(BLAST) + .12 + abs(d) * BEAT / 2 + (d > 0) * BEAT / 4, f'./sfx/clack_{i + 1}.wav', -9, 'a key pops off', rate=1.3 + .08 * i)   # popT in keyboard.js
sfx(at(WIN), './../sfx/boing.wav', -11, 'Nib lands, pleased')
for i, t in enumerate(LANDS): sfx(t, './sfx/capdrop.wav', -13 - i, 'new keycaps clatter in', rate=[.92, 1, 1.07, 1.15][i])
sfx(SLAM, './sfx/slam.wav', -4, 'the new H slams down')
for b in (DROP + .5, DROP + 2.1, at(RUN) + .4, at(OLD) + .5, at(COFFEE) + .5, at(SHORT) + .3): sfx(b, './../sfx/label_pop.wav', -20, 'label pop')
for c in cues: assert os.path.exists(os.path.join(HERE, c['snd'])), c
json.dump(dict(length=30 + WRAP + .05, lufs=-14, bus_ratio=1.5, cues=sorted(cues, key=lambda c: c['t'])), open(os.path.join(HERE, 'cues.json'), 'w'), indent=1); print(len(cues), 'cues', len(kicks), 'kicks')
