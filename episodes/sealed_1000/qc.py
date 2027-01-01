# The numbers of the production list (../sweeper/PRODUCTION_LIST.md, "Before it goes out"). python3 qc.py film.mp4
import sys, subprocess, re, numpy as np
from scipy.signal import butter, sosfilt
def run(*a): return subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', *a], capture_output=True, check=True)
def still(D, fps=24, least=1.):   # stretches in which nothing moves: (start, length) in seconds
    out = []; n = 0
    for i, d in enumerate([*D, 9.]):
        if d < .06: n += 1
        else: n >= least * fps and out.append((round((i - n) / fps, 2), round(n / fps, 2))); n = 0
    return out
def report(f):
    w, h = 96, 54; v = np.frombuffer(run('-i', f, '-vf', f'scale={w}:{h}:flags=area,format=gray', '-f', 'rawvideo', '-').stdout, np.uint8).reshape(-1, h, w).astype(np.float32); D = np.abs(np.diff(v, axis=0)).mean((1, 2)); cuts = [0] + [i + 1 for i in range(1, len(D) - 1) if D[i] > 14 and D[i] > 2.5 * max(D[i - 1], D[i + 1])] + [len(v)]; gap = sorted(((b - a) / 24, a / 24) for a, b in zip(cuts, cuts[1:]))[::-1]
    print(f'{len(v)} frames, {len(v) / 24:.2f} s, {len(cuts) - 1} hard cuts, middle shot {np.median(np.diff(cuts)) / 24:.1f} s; longest without a hard cut:', [(round(s, 1), round(g, 1)) for g, s in gap[:6]])
    print('nothing moves for a second or more (start, length):', still(D) or 'never')
    a = np.frombuffer(run('-i', f, '-f', 'f32le', '-ac', '2', '-ar', '48000', '-').stdout, np.float32).reshape(-1, 2); db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); loud = run('-i', f, '-map', '0:a', '-af', 'ebur128=peak=true', '-f', 'null', '-').stderr.decode().split('Summary:')[1]
    print('loudness', re.search(r'I:\s+(\S+)', loud)[1], 'LUFS, peak', re.search(r'Peak:\s+(\S+)', loud)[1], 'dBFS; on a phone with one speaker', round(db(a.mean(1)) - db(a), 1), 'dB (good: above -3)')
    e = np.sqrt((a ** 2).mean(1)[:len(a) // 480 * 480].reshape(-1, 480).mean(1)); L = 20 * np.log10(e + 1e-6); hits = []   # hundredths of a second
    for i in np.argsort(-L): (all(abs(i - j) > 300 for j in hits) and 60 < i) and hits.append(i)
    hits = hits[:12]; print('the loudest blows (second, how far the sound drops just before):', sorted((round(i / 100, 1), round(float(L[i] - L[i - 30:i].min()))) for i in hits))
if __name__ == '__main__': assert still([1] * 5 + [0] * 30 + [1]) == [(.21, 1.25)]; report(sys.argv[1])
