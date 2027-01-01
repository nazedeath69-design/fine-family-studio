# The soundtrack: real recordings from the studio's library, each one's loudest point put on the frame it belongs to; two voices duck the drums. No breath noises.
import numpy as np, subprocess, os, functools
from scipy.signal import butter, sosfilt
D = os.path.dirname(os.path.abspath(__file__)); R = 48000; LIB = f'{D}/../../skills/fine-family-studio/assets'; HL = f'{D}/../horror_long'
F = dict(clash=f'{LIB}/sfx/clash1.mp3', ring1=f'{LIB}/sfx/hit1.wav', ring3=f'{LIB}/sfx/hit3.wav', body1=f'{LIB}/sfx/bodyhit1.mp3', body2=f'{LIB}/sfx/bodyhit2.mp3', fall=f'{LIB}/sfx/bodyfall.mp3', boom=f'{LIB}/sfx/boom.mp3', whoosh=f'{LIB}/sfx/pw_whoosh.wav', deep=f'{LIB}/sfx/whoosh.mp3', slam=f'{LIB}/sfx/pw_slam.wav', snow=f'{LIB}/sfx/snowhit.wav', gust=f'{LIB}/sfx/gust.wav', roll=f'{LIB}/sfx/p1/thunder_roll.mp3', crack=f'{LIB}/sfx/p1/ice_crack.mp3',
         wood1=f'{D}/../../episodes/horror_long/02_the_operator/sfx/wood1.mp3', wood2=f'{D}/../../episodes/horror_long/02_the_operator/sfx/wood2.mp3', wood3=f'{D}/../../episodes/horror_long/02_the_operator/sfx/wood3.mp3',
         plank=f'{HL}/02_the_operator/sfx/plank.mp3', broom=f'{HL}/02_the_operator/sfx/broom.mp3', night=f'{HL}/01_the_passenger/sfx/snow_night.mp3', drums=f'{LIB}/music/fight_drums.mp3', war=f'{LIB}/music/war_braams.mp3')
@functools.lru_cache(None)
def load(n): a = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', F.get(n, n), '-ac', '2', '-ar', str(R), '-f', 'f32le', '-'], check=True, capture_output=True).stdout, np.float32).reshape(-1, 2); return a / np.abs(a).max()
def put(m, t, a, db, peak=True):   # peak: the loudest point lands on t, otherwise the start does
    i = round(t * R) - (int(np.abs(a).max(1).argmax()) if peak else 0); a = a[max(0, -i):]; i = max(0, i); a = a[:max(0, len(m) - i)]; m[i:i + len(a)] += a * 10 ** (db / 20)
def fade(a, i=.01, o=.3): a = a.copy(); n, k = int(i * R), int(o * R); a[:n] *= np.linspace(0, 1, n)[:, None]; a[-k:] *= np.linspace(1, 0, k)[:, None] ** 1.5; return a
low = lambda a, f: sosfilt(butter(2, f, 'low', fs=R, output='sos'), a, axis=0).astype(np.float32)
# what is heard at which moment of the fight (seconds of fight.py, not of the film)
EV = [(.70, 'whoosh'), (.80, 'clash'), (1.18, 'ring3'), (1.5, 'cloth'), (1.92, 'step'), (2.27, 'step'), (2.94, 'whoosh'), (3.28, 'shin'), (3.72, 'fall'), (4.50, 'whoosh'), (4.56, 'chop'), (5.03, 'break'), (5.14, 'step'), (6.04, 'whoosh'), (6.48, 'whoosh'), (6.54, 'slap'), (6.99, 'slap'), (7.31, 'ring3'), (7.5, 'cloth'), (8.42, 'drop'), (8.44, 'whoosh'), (8.5, 'slap'), (9.42, 'blow'), (10.6, 'knees')]
def snap(a, pre=.006): i = int(np.abs(a).max(1).argmax()); a = a[max(0, i - int(pre * R)):].copy(); k = min(len(a), int(pre * R)); a[:k] *= np.linspace(0, 1, k)[:, None]; return a   # the recording without its run-in: the crack comes first
def hit(m, t, k, cut=lambda a: a):
    for n, dt, db in dict(whoosh=[('whoosh', 0, -13)], cloth=[('whoosh', 0, -22)], clash=[('clash', 0, -7), ('ring1', .05, -13)], ring3=[('ring3', 0, -15)], cut1=[('wood1', 0, -4), ('ring3', .01, -17)], cut2=[('wood2', 0, -4), ('ring3', .01, -19)], cut3=[('wood3', 0, -3), ('ring3', .01, -16)], chop2=[('plank', 0, -4), ('body2', 0, -11)], step=[('snow', 0, -12)], shin=[('body1', 0, -7), ('snow', .05, -13)], fall=[('fall', 0, -9), ('snow', .04, -8)], chop=[('plank', 0, -5), ('ring1', 0, -14), ('body2', 0, -9)], slap=[('body1', 0, -7)], drop=[('ring3', 0, -11), ('snow', .05, -10)], knees=[('fall', 0, -9), ('snow', 0, -8)],
                     **{'break': [('plank', 0, -3), ('crack', 0, -12), ('snow', .5, -15)], 'blow': [('boom', 0, -3), ('body1', 0, -3), ('slam', .02, -7), ('gust', .5, -6)], 'move': [('whoosh', -.03, -10), ('snow', .02, -10)]})[k]: put(m, t + dt, cut(load(n)), db)
def master(m, wav, lufs=-14):   # one gain for the whole film, then a limiter: a loudness "leveller" would lift the silence before a hit
    ff = lambda af, out: subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-y', '-f', 'f32le', '-ar', str(R), '-ac', '2', '-i', '-', '-af', 'highpass=f=28,acompressor=threshold=-14dB:ratio=1.8:attack=12:release=140' + af, *out], input=m.astype(np.float32).tobytes(), check=True, capture_output=True).stderr.decode()
    g = 0.
    for _ in range(3): lim = f',volume={g:.2f}dB,alimiter=limit=.77:attack=1:release=80:level=0'; g += lufs - float(ff(lim + ',ebur128', ['-f', 'null', '-']).split('Integrated loudness:')[1].split('I:')[1].split()[0])
    ff(f',volume={g:.2f}dB,alimiter=limit=.77:attack=1:release=80:level=0', ['-c:a', 'pcm_s16le', wav])
def louder(bed, m, v, part=.30):   # the director, 1 Jan 2027: music 30 %, everything else 70 %, so it is always heard under the effects. Returns (music, effects); under a voice the music keeps its place behind the words
    h = R // 50; n = len(bed) // h + 1; e = lambda x, w=40: np.convolve(np.sqrt(np.add.reduceat((x ** 2).mean(1), np.arange(0, len(x), h))[:n] + 1e-12), np.ones(w) / w, 'same'); b, f, t = e(bed), e(m), np.clip(e(v, 25) / .03, 0, 1); on = np.clip(b / .01, 0, 1)
    want = part / (1 - part) * f / (b + 1e-4); up = np.clip(want, 1.15, 2.4); dn = np.clip(up / np.maximum(want, 1e-6), .6, 1)   # the music comes up first; only what is still missing is taken off the effects
    k = np.arange(len(bed)) / h; g = lambda y: np.interp(k, np.arange(len(y)), 1 + (y - 1) * on * (1 - t))[:, None].astype(np.float32); bm, mm = bed * g(up), m * g(dn)
    busy = (on > .9) & (t < .1) & (f > .02); sh = lambda p, q: 100 * (e(p) / (e(p) + e(q)))[busy] if busy.any() else np.zeros(1); a, c = sh(bed, m), sh(bm, mm); print('music under effects: share %.0f %% before, %.0f %% now; below 25 %%: %.0f %% of the time before, %.0f %% now' % (np.median(a), np.median(c), 100 * (a < 25).mean(), 100 * (c < 25).mean())); return bm, mm
def reel(wav, length, hits): m = np.zeros((round(length * R), 2), np.float32); put(m, 0, fade(load('drums')[:len(m)], .02, 1.2), -13, False); [hit(m, t, k) for t, k in hits]; master(m, wav)
def film_mix(wav, length, T0, SAY, when, start):
    n = round(length * R); m = np.zeros((n, 2), np.float32); v = np.zeros((n, 2), np.float32); s = lambda t: int(t * R)
    put(m, 0, fade(load('night')[:n], .3, 1.), -17, False); [put(m, t, load('broom'), -20) for t in (.35, 1.25)]
    c = T0 + when(8.52); dr = load('drums')[:s(c + .25)]; a = s(T0 - .05); q = np.concatenate([low(dr[:a], 260) * .8, dr[a:]]); put(m, 0, fade(q, .6, .3), -13, False)       # the same drums: behind a wall at first, open when he strikes, gone when Kaen stops pretending
    b = T0 + start('hit'); rz = load('deep')[::-1]; put(m, b - .02 - len(rz) / R, fade(rz, .2, .01), -16, False)
    for t, k in EV: hit(m, b if k == 'blow' else T0 + when(t), k)
    mt = T0 + start('mountain'); put(m, mt + .25, load('crack'), -8); put(m, mt + .75, fade(load('roll')[:s(5)], .3, 2.5), -7, False); put(m, mt + 1.6, load('slam'), -10)
    e = T0 + start('mountain') + 4.9; put(m, e, fade(load('war')[:n - s(e)], 1., .6), -11, False)
    for (t, i) in SAY: put(v, t, fade(load(f'{D}/voice/{i:02d}.wav'), .005, .03), -3, False)
    env = np.convolve(np.abs(v).max(1)[::480], np.ones(24) / 24, 'same'); g = np.interp(np.arange(n), np.arange(len(env)) * 480, 1 - .55 * np.clip(env / .06, 0, 1)); master(m * g[:, None].astype(np.float32) + v, wav)
def pitch(a, k): n = int(len(a) / k); i = np.linspace(0, len(a) - 1, n); return np.stack([np.interp(i, np.arange(len(a)), a[:, c]) for c in (0, 1)], 1).astype(np.float32)   # k < 1 = lower and longer
def straw_mix(wav, f):   # the sound of fight2.py ("One straw")
    A_ = f'{LIB}/sfx'; n = round(f.LEN * R); m = np.zeros((n, 2), np.float32); v = m.copy(); s = lambda t: int(t * R); w = f.when; st = f.start; go = lambda t, a, db, peak=True: put(m, t, a, db, peak)
    CON = [(w(t), k) for t, k in ((1.2, .5), (2.02, .9), (2.95, 1.), (3.72, .6), (4.08, .7), (4.42, .8))] + [(st('hit'), 1.), (w(6.0), 1.)]; bed = m.copy(); go = lambda t, a, db, peak=True: put(bed, t, a, db, peak)   # contacts (time, how hard); the bed (night, drums) is its own bus so it can step aside
    go(0, fade(load('night')[:n], .1, .8), -17, False); [go(t, fade(load('broom')[:s(.9)], .01, .3), -15, False) for t in (.0, w(.5), w(1.9), w(3.45))]
    d = load('drums'); a, b = st('seal'), st('straw'); go(0, fade(d[:s(a)], .02, .15), -14, False); go(a, fade(low(d[s(a):s(w(3.3))], 240), .1, .1), -14, False); go(w(3.3), fade(d[s(w(3.3)):s(b)], .02, .1), -12, False)   # the drums run on behind the wall while he explains, and stop dead for the straw
    h0 = st('hit'); x = np.arange(n) / R; g = np.ones(n)
    for t, k in CON: g = np.minimum(g, 1 - (.55 + .35 * k) * np.interp(x, [t - .16, t - .09, t + .05, t + .4], [0, 1, 1, 0]))   # quiet just before the hit, back after it
    m += bed * g[:, None].astype(np.float32); go = lambda t, a, db, peak=True: put(m, t, a, db, peak); tick = load('plank'); i = int(np.abs(tick).max(1).argmax()); tick = fade(sosfilt(butter(2, 1800, 'high', fs=R, output='sos'), tick[i:i + s(.05)], axis=0).astype(np.float32), .0005, .04); tick /= np.abs(tick).max(); sub = fade(low(load('boom'), 110)[:s(.5)], .001, .35); sub /= np.abs(sub).max()
    for t, k in CON: go(t, tick, -9 + 5 * k); t in (h0, w(6.0)) or go(t + .012, sub, -20 + 11 * k)   # crack on the frame, weight right behind it and through the freeze
    for t, q, db in ((.3, 1.25, -11), (1.0, .8, -15), (1.98, .72, -13), (2.9, 1.1, -18), (3.68, 1.2, -20), (4.05, 1.32, -14), (4.4, 1.12, -12), (5.76, .9, -10)): go(w(t) - .07, (lambda a: fade(a[:int(np.abs(a).max(1).argmax()) + s(.12)], .02, .1))(pitch(load('whoosh'), q)), db - 3)   # thin for steel, dull for straw; never the same twice
    for t, k in ((1.2, 'slap'), (2.02, 'shin'), (2.45, 'fall'), (2.95, 'chop2'), (3.72, 'cut1'), (4.08, 'cut2'), (4.42, 'cut3'),  (6.45, 'knees'), (7.62, 'knees')): hit(m, w(t), k, snap)
    for j in (0, 1): go(st('seal', j) + .55, fade(load(f'{HL}/01_the_passenger/sfx/match.mp3')[:s(2)], .02, .7), -9)
    go(w(3.02), low(load('boom'), 160), -7); go(st('straw') + .75, load('ring3'), -17); h = st('hit'); rz = load('deep')[::-1]; go(h - .1 - len(rz) / R, fade(rz, .2, .03), -15, False); go(h, snap(load('ring1')), -3); go(h, fade(snap(load('boom'))[:s(1.05)], .001, .5), 2); go(w(6.0), snap(load('boom')), -3); go(w(6.0), snap(load(f'{A_}/p1/glass_smash.mp3')), -8); go(w(6.0), snap(load('crack')), -6); go(w(6.0), fade(snap(load('slam'))[:s(.9)], .001, .5), -2); go(w(6.0) + .1, fade(load(f'{HL}/01_the_passenger/sfx/wind.mp3')[:s(2.4)], .25, 1.6), -10, False); [go(w(6.0) + t, load('ring3'), -19 - 2 * i) for i, t in enumerate((.9, 1.15, 1.32))]
    dr = load(f'{LIB}/music/threat_drone.mp3'); x = st('seal', 1); go(x, fade(dr[:n - s(x)], .8, .4), -11, False)
    kn = load(f'{HL}/02_the_operator/sfx/plank.mp3')
    for t in f.KNOCK: go(t, low(pitch(kn, .45), 500), -4); go(t, low(load('boom'), 120), -5); go(t + .03, load('snow'), -14)
    for t, i in f.SAY: put(v, t, fade(load(f'{D}/voice2/{i:02d}.wav'), .005, .03), -3, False)
    env = np.convolve(np.abs(v).max(1)[::480], np.ones(24) / 24, 'same'); g = np.interp(np.arange(n), np.arange(len(env)) * 480, 1 - .55 * np.clip(env / .06, 0, 1)); master(m * g[:, None].astype(np.float32) + v, wav)
