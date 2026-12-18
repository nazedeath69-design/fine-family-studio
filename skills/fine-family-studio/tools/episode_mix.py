#!/usr/bin/env python3
"""Episode audio mixer: renders a whole part's music, ambience, SFX and (later) dialogue from one cue JSON.

usage: episode_mix.py cues.json out.wav [--sheet sheet.md] [--stems DIR]

cues.json = {"length": seconds, "lufs": -14, "voice": optional {"lines": "...json", "dir": "..."},
             "cues": [{"shot","t","d","layer","snd","g","fi","fo","loop","off","rate","desc","why"}, ...]}
  layer: MUS | AMB | SFX | MEME | ANIME | DLG    snd: path under assets/ (e.g. "music/family_theme.mp3", "sfx/p1/pigeons.mp3")
  d: seconds to play (default: the file's length once; with loop the file repeats with 1.5 s crossfades)
  g: gain dB (default 0)   fi/fo: fade in/out s   off: start offset in the file   rate: playback-rate resample
Each source file is peak-normalised to -3 dBFS (one-shots) or -6 dBFS RMS, crest held to 12 dB (MUS/AMB beds) before g is applied,
so g is a mix level, not a correction for how loud the download happened to be.
The master is brought to `lufs` integrated, then limited at -4 dBFS (check true peak on the export).
"""
import json, os, subprocess, sys, numpy as np

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, '..', 'assets')
BUS = {'MUS': 'music', 'AMB': 'ambience', 'SFX': 'sfx', 'MEME': 'sfx', 'ANIME': 'sfx', 'DLG': 'dialogue'}
_cache = {}


def load(rel):
    if rel in _cache: return _cache[rel]
    p = rel if os.path.isabs(rel) else os.path.join(ASSETS, rel)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).copy()
    _cache[rel] = a
    return a


def level(a, bed):
    if not len(a): return a
    if bed:  # beds: RMS to a fixed level so music and ambience sit at a known level before the mix gain
        r = np.sqrt(np.mean(a ** 2)) + 1e-9
        a = (a * (0.06 / r)).astype(np.float32)  # RMS -24 dBFS, then a smooth limiter holds the crest factor to 12 dB
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af',
                              'alimiter=limit=0.24:attack=5:release=250:level=0', '-f', 'f32le', '-'],
                             input=a.tobytes(), capture_output=True, check=True).stdout
        return np.frombuffer(raw, np.float32) * (0.5 / 0.06)  # back up: RMS about -6 dBFS (mix gains g of -10..-16 put beds at -16..-22)
    return a * (0.708 / (np.max(np.abs(a)) + 1e-9))  # one-shots: peak -3 dBFS


def looped(a, n, xf=int(1.5 * SR)):
    if len(a) >= n: return a[:n]
    xf = min(xf, len(a) // 3)
    out = np.zeros(n, np.float32); pos = 0; ramp = np.linspace(0, 1, xf, dtype=np.float32)
    while pos < n:
        seg = a.copy()
        if pos > 0: seg[:xf] *= ramp; out[pos:pos + xf] *= 1  # crossfade: previous tail already faded below
        if pos + len(seg) < n: seg[-xf:] *= ramp[::-1]
        m = min(len(seg), n - pos); out[pos:pos + m] += seg[:m]
        pos += len(a) - xf
    return out


def render(cfg):
    N = int(cfg['length'] * SR); buses = {b: np.zeros(N, np.float32) for b in set(BUS.values())}
    for c in cfg['cues']:
        if c.get('mute'): continue
        a = load(c['snd'])
        if c.get('rate', 1) != 1:
            r = c['rate']; a = np.interp(np.arange(0, len(a) - 1, r), np.arange(len(a)), a).astype(np.float32)
        a = a[int(c.get('off', 0) * SR):]
        a = level(a, c['layer'] in ('MUS', 'AMB'))
        n = int(c['d'] * SR) if c.get('d') else len(a)
        a = looped(a, n) if c.get('loop') else a[:n].copy()
        n = len(a)
        fi, fo = int(c.get('fi', 0) * SR), int(c.get('fo', 0) * SR)
        if fi: a[:min(fi, n)] *= np.linspace(0, 1, min(fi, n), dtype=np.float32)
        if fo: a[-min(fo, n):] *= np.linspace(1, 0, min(fo, n), dtype=np.float32)
        a *= 10 ** (c.get('g', 0) / 20)
        s = int(c['t'] * SR); e = min(N, s + n)
        if e > s: buses[BUS[c['layer']]][s:e] += a[:e - s]
    return buses


def lufs(x):
    p = subprocess.run(['ffmpeg', '-v', 'info', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'ebur128=peak=true',
                        '-f', 'null', '-'], input=x.astype(np.float32).tobytes(), capture_output=True).stderr.decode()
    I = [l for l in p.splitlines() if l.strip().startswith('I:')][-1]
    return float(I.split()[1])


def master(mix, target):
    """gain to the target loudness, then ffmpeg's limiter with a -2 dB ceiling (leaves room for AAC/true-peak overshoot)"""
    # bus compressor first (3:1 above -28 dBFS, 30 ms / 400 ms): narrows the range between quiet rooms and storms
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af',
                          'acompressor=threshold=0.04:ratio=3:attack=30:release=400:knee=4', '-f', 'f32le', '-'],
                         input=mix.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
    mix = np.frombuffer(raw, np.float32)
    y = mix * 10 ** ((target - lufs(mix)) / 20)
    over = np.abs(y) > 0.63
    print(f'master: peak before limiter {20 * np.log10(np.abs(y).max() + 1e-9):+.1f} dBFS, {over.mean() * 100:.3f}% of samples limited')
    for _ in range(3):  # the limiter costs loudness: re-gain and re-limit until within 0.2 LU of the target
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af',
                              'alimiter=limit=0.63:attack=3:release=80:level=0', '-f', 'f32le', '-'],
                             input=y.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
        out = np.frombuffer(raw, np.float32); short = target - lufs(out)
        if short < .2: return out
        y = out * 10 ** (short / 20)
    return out


def sheet(cfg, path):
    rows = ['| Shot | Start | Dur | Layer | Sound | Level / mix | Story reason |', '|---|---|---|---|---|---|---|']
    for c in sorted(cfg['cues'], key=lambda c: c['t']):
        t = c['t']; d = c.get('d')
        flag = f" **[{c['layer']}]**" if c['layer'] in ('MEME', 'ANIME') else ''
        mix = f"{c.get('g', 0):+.0f} dB" + (f", fade in {c['fi']} s" if c.get('fi') else '') + (f", fade out {c['fo']} s" if c.get('fo') else '') + (', loop' if c.get('loop') else '')
        if c.get('mix'): mix += '; ' + c['mix']
        rows.append(f"| {c.get('shot', '')} | {int(t // 60)}:{t % 60:04.1f} | {d if d else 'one-shot'}{' s' if d else ''} | {c['layer']} | {c['desc']}{flag} (`{os.path.basename(c['snd'])}`) | {mix} | {c.get('why', '')} |")
    open(path, 'w').write(cfg.get('sheet_head', '') + '\n'.join(rows) + '\n')


if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1])); out = sys.argv[2]
    buses = render(cfg); mix = sum(buses.values())
    y = master(mix, cfg.get('lufs', -14))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', out], input=y.tobytes(), check=True)
    if '--sheet' in sys.argv: sheet(cfg, sys.argv[sys.argv.index('--sheet') + 1])
    if '--stems' in sys.argv:
        d = sys.argv[sys.argv.index('--stems') + 1]; os.makedirs(d, exist_ok=True)
        for b, a in buses.items():
            if np.any(a): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', os.path.join(d, b + '.wav')], input=a.astype(np.float32).tobytes(), check=True)
    print('wrote', out, 'cues', len(cfg['cues']))
