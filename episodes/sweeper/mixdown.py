# The soundtrack: real recordings from the studio's library, each one's loudest point put on the frame it belongs to; two voices duck the drums. No breath noises.
import numpy as np, subprocess, os, functools
from scipy.signal import butter, sosfilt
D = os.path.dirname(os.path.abspath(__file__)); R = 48000; LIB = f'{D}/../../skills/fine-family-studio/assets'; HL = f'{D}/../horror_long'
F = dict(clash=f'{LIB}/sfx/clash1.mp3', ring1=f'{LIB}/sfx/hit1.wav', ring3=f'{LIB}/sfx/hit3.wav', body1=f'{LIB}/sfx/bodyhit1.mp3', body2=f'{LIB}/sfx/bodyhit2.mp3', fall=f'{LIB}/sfx/bodyfall.mp3', boom=f'{LIB}/sfx/boom.mp3', whoosh=f'{LIB}/sfx/pw_whoosh.wav', deep=f'{LIB}/sfx/whoosh.mp3', slam=f'{LIB}/sfx/pw_slam.wav', snow=f'{LIB}/sfx/snowhit.wav', gust=f'{LIB}/sfx/gust.wav', roll=f'{LIB}/sfx/p1/thunder_roll.mp3', crack=f'{LIB}/sfx/p1/ice_crack.mp3',
         plank=f'{HL}/02_the_operator/sfx/plank.mp3', broom=f'{HL}/02_the_operator/sfx/broom.mp3', night=f'{HL}/01_the_passenger/sfx/snow_night.mp3', drums=f'{LIB}/music/fight_drums.mp3', war=f'{LIB}/music/war_braams.mp3')
@functools.lru_cache(None)
def load(n): a = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', F.get(n, n), '-ac', '2', '-ar', str(R), '-f', 'f32le', '-'], check=True, capture_output=True).stdout, np.float32).reshape(-1, 2); return a / np.abs(a).max()
def put(m, t, a, db, peak=True):   # peak: the loudest point lands on t, otherwise the start does
    i = round(t * R) - (int(np.abs(a).max(1).argmax()) if peak else 0); a = a[max(0, -i):]; i = max(0, i); a = a[:max(0, len(m) - i)]; m[i:i + len(a)] += a * 10 ** (db / 20)
def fade(a, i=.01, o=.3): a = a.copy(); n, k = int(i * R), int(o * R); a[:n] *= np.linspace(0, 1, n)[:, None]; a[-k:] *= np.linspace(1, 0, k)[:, None] ** 1.5; return a
low = lambda a, f: sosfilt(butter(2, f, 'low', fs=R, output='sos'), a, axis=0).astype(np.float32)
# what is heard at which moment of the fight (seconds of fight.py, not of the film)
EV = [(.70, 'whoosh'), (.80, 'clash'), (1.18, 'ring3'), (1.5, 'cloth'), (1.92, 'step'), (2.27, 'step'), (2.94, 'whoosh'), (3.28, 'shin'), (3.72, 'fall'), (4.50, 'whoosh'), (4.56, 'chop'), (5.03, 'break'), (5.14, 'step'), (6.04, 'whoosh'), (6.48, 'whoosh'), (6.54, 'slap'), (6.99, 'slap'), (7.31, 'ring3'), (7.5, 'cloth'), (8.42, 'drop'), (8.44, 'whoosh'), (8.5, 'slap'), (9.42, 'blow'), (10.6, 'knees')]
def hit(m, t, k):
    for n, dt, db in dict(whoosh=[('whoosh', 0, -13)], cloth=[('whoosh', 0, -22)], clash=[('clash', 0, -7), ('ring1', .05, -13)], ring3=[('ring3', 0, -15)], step=[('snow', 0, -12)], shin=[('body1', 0, -7), ('snow', .05, -13)], fall=[('fall', 0, -9), ('snow', .04, -8)], chop=[('plank', 0, -5), ('ring1', 0, -14), ('body2', 0, -9)], slap=[('body1', 0, -7)], drop=[('ring3', 0, -11), ('snow', .05, -10)], knees=[('fall', 0, -9), ('snow', 0, -8)],
                     **{'break': [('plank', 0, -3), ('crack', 0, -12), ('snow', .5, -15)], 'blow': [('boom', 0, -3), ('body1', 0, -3), ('slam', .02, -7), ('gust', .5, -6)], 'move': [('whoosh', -.03, -10), ('snow', .02, -10)]})[k]: put(m, t + dt, load(n), db)
def master(m, wav, lufs=-14):
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(R), '-ac', '2', '-i', '-', '-af', f'highpass=f=28,acompressor=threshold=-16dB:ratio=2.2:attack=8:release=140,loudnorm=I={lufs}:TP=-1.5:LRA=11,aresample={R}', '-c:a', 'pcm_s16le', wav], input=m.astype(np.float32).tobytes(), check=True)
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
