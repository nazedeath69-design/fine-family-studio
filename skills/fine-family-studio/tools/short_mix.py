# Sound + encode for the Shorts cut, after short.py. Usage: python3 -I short_mix.py short.json [out.mp4]
# Needs: bed.wav (music + voices, no SFX: audio.py with its "# ambience" .. "# voices" block removed), framesv.map.json,
# short_map.json, short_cuts.json, and REAL recordings in sfx/ named by event kind: clash*.mp3, hit*.wav, bell*, boom*,
# whoosh*, draw*, riser* (optional; falls back to a reversed whoosh), plus short.json "ambience": {"file","start","dur","gain"}.
# Seams: the hook->first segment gets the xfade (short_cuts.json); every other seam is a HARD cut whose incoming sound
# leads the picture by 0.3 s (split edit). Masters to -14 LUFS, true peak <= -1.5 dBTP, then muxes.
import json, os, sys, glob, subprocess, wave, numpy as np
SR = 44100; C = json.load(open(sys.argv[1])); OUTMP4 = sys.argv[2] if len(sys.argv) > 2 else 'short.mp4'
def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
def trim(x, start=None, dur=None, thr=0.02):
    if start is None: x = x[np.argmax(np.abs(x).max(1) > thr * np.abs(x).max()):]
    else: x = x[int(start * SR):]
    if dur: x = x[:int(dur * SR)]
    f = min(len(x) // 4, int(.02 * SR)); x[-f:] *= np.linspace(1, 0, f)[:, None]
    return x / (np.abs(x).max() + 1e-9)
def kit(kind, dur=None):
    # episode sfx/ folder first, then the CC0 sounds bundled with the skill (assets/sfx)
    for d in ('sfx', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'sfx')):
        f = sorted(glob.glob(f'{d}/{kind}*.mp3') + glob.glob(f'{d}/{kind}*.wav'))
        if f: return [trim(load(p), dur=dur) for p in f]
    return []
bed = load('bed.wav'); SM = json.load(open('short_map.json')); CU = json.load(open('short_cuts.json')); n = len(SM)
LOG = json.load(open('framesv.map.json'))['log']; XF = CU['xf']; LEAD = 0.3
dur = n / 30 - XF; out = np.zeros((int((dur + .5) * SR), 2), np.float32)
def add(x, t, g=1.0):
    i = int(t * SR)
    if i < 0: x = x[-i:]; i = 0
    m = min(len(x), len(out) - i)
    if m > 0: out[i:i + m] += x[:m] * g
starts = [0] + CU['seams']; segs = list(zip(starts, starts[1:] + [n]))
for j, (a, b) in enumerate(segs):  # bed: crossfade under the xfade, split-edit lead on hard cuts
    lead = LEAD if j >= 2 or (j == 1 and not XF) else 0
    fin = .015 if j == 0 else (XF if (j == 1 and XF) else LEAD); fout = XF if (j == 0 and XF) else .015
    vt = SM[a][1] - lead; seg = bed[int(vt * SR):int((SM[a][1] + (b - a) / 30) * SR)].copy()
    i = int(fin * SR); seg[:i] *= np.linspace(0, 1, i)[:, None]; o = int(fout * SR); seg[-o:] *= np.linspace(1, 0, o)[:, None]
    add(seg, SM[a][0] - lead)
def when(s):
    r = []
    for j, (a, b) in enumerate(segs):
        if SM[a][2] <= s <= SM[b - 1][2]: r.append(next(SM[k][0] for k in range(a, b) if SM[k][2] >= s))
        elif j + 1 < len(segs) and 0 < s - SM[b - 1][2] <= .5: r.append(SM[segs[j + 1][0]][0] - .05)  # trimmed just after a cut: lands on the cut
    return r
K = {k: kit(k) for k in ('clash', 'hit', 'boom', 'draw')}
K['bell'] = kit('bell', 3.5); K['whoosh'] = kit('whoosh', .8)
K['riser'] = kit('riser') or [w[::-1].copy() for w in kit('whoosh')]
rr = {}
def one(kind):
    L = K.get(kind) or []
    if not L: return None
    rr[kind] = rr.get(kind, -1) + 1; return L[rr[kind] % len(L)]
PLAY = {'bell': [('bell', .55)], 'draw': [('draw', .6)], 'whoosh': [('whoosh', .5)], 'clash': [('clash', .75)],
        'hit': [('hit', .9), ('clash', .4)], 'thud': [('hit', .6)], 'block': [('clash', .6), ('hit', .5)], 'boom': [('boom', 1.0)]}
missing = set()
for e in LOG:
    for t in when(e['s']):
        for kind, g in PLAY.get(e['k'], []):
            x = one(kind)
            if x is None: missing.add(kind); continue
            add(x, t, g)
        if e['k'] in ('boom', 'stinger') and K['riser']:  # riser ends on the hit it announces
            r = K['riser'][0]; r = r[-int(.7 * SR):]; add(r, t - .7, .4)
fl = [e['s'] for e in LOG if e['k'] == 'flurry']; fe = [e['s'] for e in LOG if e['k'] == 'flurry_end']
for s0, s1 in zip(fl, fe):  # flurry: rapid real hits
    for s in np.arange(s0 + .05, s1, .17):
        for t in when(s):
            x = one('hit')
            if x is not None: add(x, t, .4 + .2 * ((s * 7) % 1))
A = C.get('ambience')
if A:
    rn = trim(load('sfx/' + A['file']), start=A.get('start', 0), dur=A.get('dur', 30))
    add(np.tile(rn, (int(np.ceil(len(out) / len(rn))) + 1, 1))[:len(out)], 0, A.get('gain', .35))
pk = np.abs(out).max(); out = np.tanh(out / pk * 1.1) / np.tanh(1.1) * .9
w = wave.open('short_mix.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
for k in sorted(missing): print('WARN no real recording for', k, '- add sfx/' + k + '*.mp3')
# master: one fixed gain to -14 LUFS, then a true-peak-safe limiter
I = float([l for l in subprocess.run(['ffmpeg', '-i', 'short_mix.wav', '-t', str(dur), '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr.splitlines() if l.strip().startswith('I:')][-1].split()[1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'short_mix.wav', '-t', f'{dur:.3f}', '-af',
                f'aresample=192000,volume={-14 - I:.2f}dB,alimiter=limit=0.56:attack=1:release=50:level=false,aresample=48000', '-c:a', 'pcm_s16le', 'master.wav'], check=True)
h = CU['hook_frames']
vf = (f"[0:v]split[x][y];[x]trim=end_frame={h},setpts=PTS-STARTPTS[a];[y]trim=start_frame={h},setpts=PTS-STARTPTS[b];"
      f"[a][b]xfade=transition={CU['xfade']}:duration={XF}:offset={h / 30 - XF:.4f},format=yuv420p[v]") if XF else "[0:v]format=yuv420p[v]"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', 'vout/f%05d.jpg', '-i', 'master.wav', '-filter_complex', vf, '-map', '[v]', '-map', '1:a',
                '-c:v', 'libx264', '-b:v', '12M', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', OUTMP4], check=True)
m = subprocess.run(['ffmpeg', '-i', OUTMP4, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr.splitlines()
print(OUTMP4, round(dur, 2), 's |', ' '.join(l.strip() for l in m if l.strip().startswith(('I:', 'Peak:'))))
