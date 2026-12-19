"""compose_invasion_theme.py: "The Invasion", an original 50 s theme for the ruined city (scene 6, 4:34).
Composed from real recordings only (nothing synthesised): single hits are cut, retuned by resampling and arranged.
  braam  "Viking.wav" by Lost_Dream (CC BY), one braam at 1:43.98, pitched C2
  taiko  "TAIKOENS.wav" by xtrgamr (CC BY 4.0), one ensemble hit
  drone  "DarkwaterDrone.wav" by Sclolex (CC0)
72 BPM, C minor, 15 bars: ruins (drone alone) -> omen (lone braams, taiko heartbeat) -> march (war-drum pattern,
braam motif C Eb D G) -> swell (drum roll, motif climbs to Ab) -> final low C braam ringing out.
Run: python3 compose_invasion_theme.py <dir with the three sources> <out.wav>"""
import sys, os, subprocess, numpy as np
SR = 48000
src, out = sys.argv[1], sys.argv[2]
def load(f, a=0, d=None):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(a)] + (['-t', str(d)] if d else []) + ['-i', os.path.join(src, f), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()
    return x / (np.abs(x).max() + 1e-9)
def rate(x, semis):   # retune by resampling (pitch and length move together, like a tape)
    r = 2 ** (semis / 12); return np.interp(np.arange(0, len(x) - 1, r), np.arange(len(x)), x).astype(np.float32)
def fade(x, fo):
    n = min(len(x), int(fo * SR)); x = x.copy(); x[-n:] *= np.linspace(1, 0, n) ** 2; return x
braam = fade(load('D_viking_war.mp3', 103.95, 6.5), 2.0)
taiko = fade(load('H_taiko.mp3'), .05)
drone = load('G_darkwater_drone.mp3')
BEAT = 60 / 72; BAR = 4 * BEAT; L = 15 * BAR; N = int((L + 3) * SR)
mix = np.zeros(N, np.float32)
def put(x, t, g):
    i = int(t * SR); n = min(len(x), N - i); mix[i:i + n] += x[:n] * 10 ** (g / 20)
# drone bed: looped with crossfades, swells in over the ruins and stays under everything
d = np.zeros(N, np.float32); i = 0; xf = int(2 * SR)
while i < N:
    seg = drone[:min(len(drone), N - i)].copy()
    if i: seg[:xf] *= np.linspace(0, 1, xf); d[i - xf:i] *= np.linspace(1, 0, xf)
    d[i:i + len(seg)] += seg; i += len(seg) - xf if len(seg) == len(drone) else len(seg)
env = np.minimum(1, np.arange(N) / (4 * SR)); env[int((L - 1) * SR):] *= np.linspace(1, 0, N - int((L - 1) * SR)) ** 1.5
mix += d * env * 10 ** (-13 / 20)
# omen: lone braams on bars 3 and 5, taiko heartbeat (pitched down a 4th for weight) on beats 1 and 3
for b in (2, 4): put(braam, b * BAR, -6)
for b in range(2, 6):
    for k, g in ((0, -4), (2, -8)): put(rate(taiko, -5), b * BAR + k * BEAT, g)
# march: bars 7-12, war-drum pattern BOOM . BOOM-BOOM . | BOOM . . BOOM, motif C Eb D G(low) on each bar line
PAT = [(0, 0, -2), (1, -3, -9), (1.5, -3, -7), (2, -5, -3), (3.5, -3, -8)]
MOT = [0, 3, 2, -5, 0, 3]
for j, b in enumerate(range(6, 12)):
    for k, s, g in PAT: put(rate(taiko, s), b * BAR + k * BEAT, g)
    put(rate(braam, MOT[j]), b * BAR, -7)
# swell: bars 13-14, eighth-note roll rising in level, motif climbs to Ab and falls to G
for b in (12, 13):
    for k in range(8): put(rate(taiko, -3), b * BAR + k * BEAT / 2, -12 + 8 * ((b - 12) * 8 + k) / 15)
put(rate(braam, 8), 12 * BAR, -6); put(rate(braam, 7), 13 * BAR, -5)
# final: one low C braam (an octave down) with a heavy taiko, ringing out past the bar into silence
put(fade(rate(braam, -12), 3), 14 * BAR, -3); put(rate(taiko, -7), 14 * BAR, 0)
mix = mix[:int((L + 2.5) * SR)]; mix[-int(2.5 * SR):] *= np.linspace(1, 0, int(2.5 * SR)) ** 2
mix /= np.abs(mix).max() + 1e-9
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'loudnorm=I=-16:TP=-2', '-ar', str(SR), out], input=(mix * .9).astype(np.float32).tobytes(), check=True)
assert os.path.getsize(out) > SR, 'empty render'
print('wrote', out, f'{len(mix) / SR:.1f} s')
