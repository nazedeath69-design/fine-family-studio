# What every horror Short needs around its shots: timeline, captions, HUD, parallel frame render, mix and master.
# An episode's make.py gives the lines, gaps, cuts, a frame function and a sound function (see 02_now_there_are_two/make.py).
import sys, os, re, json, subprocess
import numpy as np
from engine.px import *
SR = 48000

def timeline(D, GAP):   # -> lines, voice files with word times, start and end of every line
    L = json.load(open(f'{D}/lines.json')); VO = json.load(open(f'{D}/voice/words.json')); assert len(L) == len(VO) == len(GAP), (len(L), len(VO), len(GAP)); T0 = []; t = 0
    for l, v in zip(L, VO):   # voices() plays the Counter slower and deeper
        if l.get('fx') == 'counter': v['dur'] /= .84; v['words'] = [[w, x / .84, y / .84] for w, x, y in v['words']]
    for g, v in zip(GAP, VO): t += g; T0.append(t); t += v['dur']
    return L, VO, T0, [a + v['dur'] for a, v in zip(T0, VO)]
def cuts(cut, end):   # [(name, start second)] -> [(name, first frame, end frame)]
    c = [(n, round(a * FPS), round(b * FPS)) for (n, a), b in zip(cut, [x[1] for x in cut[1:]] + [end])]; assert all(b - a >= 15 for _, a, b in c), c; return c

# ---- text
def captions(L, VO, T0, T1):   # (start, end, line, [(word, start)]) in chunks of up to 3 words / 15 letters, never across a sentence end
    CAP = []
    for i, (l, v) in enumerate(zip(L, VO)):
        ws = [(w, T0[i] + a) for w, (_, a, b) in zip(l['text'].split(), v['words'])]; c = []; out = []
        for w in ws:
            if c and (len(c) == 3 or len(' '.join(x[0] for x in c)) + len(w[0]) > 14 or c[-1][0][-1] in '.,?'): out.append(c); c = []
            c.append(w)
        out.append(c)
        for p, q in zip(out, out[1:]):
            if len(q) == 1 and len(p) == 3 and p[-1][0][-1] not in '.,?': q.insert(0, p.pop())   # no word left alone
        for a, b in zip(out, out[1:] + [None]): CAP.append((a[0][1] - .03, b[0][1] - .03 if b else T1[i] + .15, l, a))
    return CAP
def bold(d, x, y, text, size, fill, sw, edge=(5, 8, 14)):   # bold letters; the font's own bold W is a blob with two ears, so W is the thin one drawn twice
    b, n = fnt(size, True), fnt(size); at_ = lambda i: x + d.textlength(text[:i], b); W_ = [i for i, c in enumerate(text) if c == 'W']; o = [(round(at_(i) + (d.textlength('W', b) - d.textlength('W', n)) / 2) + k, 'W', n) for i in W_ for k in (0, 1)]; o += [(round(at_(m.start())), m.group(), b) for m in re.finditer('[^W ]+', text)]
    for w in (sw, 0): [d.text((a, y), c, fill=edge if w else fill, font=f, stroke_width=w, stroke_fill=edge) for a, c, f in o]
def caption(img, now, CAP, y=300):
    for a, b, l, ws in CAP:
        if a <= now < b:
            t = [w.upper() for w, _ in ws]; f = fnt(16, True); d = ImageDraw.Draw(Image.new('L', (4, 4))); wd = [d.textlength(w, f) for w in t]; sp = 7; x = round((W - sum(wd) - sp * (len(t) - 1)) / 2)
            im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; assert x > 4, t
            for i, (w, n) in enumerate(zip(t, wd)):
                hot = now >= ws[i][1] - .03 and (i == len(ws) - 1 or now < ws[i + 1][1] - .03)
                col = ((255, 214, 120) if hot else (244, 240, 226)) if l['who'] == 'hor' and not l.get('fx') else ((120, 190, 255) if hot else (176, 204, 236)) if l.get('fx') == 'phone2' else ((250, 250, 250) if hot else (170, 176, 186)) if l.get('fx') == 'line' else ((120, 232, 170) if hot else (186, 222, 204)) if l.get('fx') == 'phone1' else ((255, 140, 60) if hot else (196, 214, 214))
                bold(d, x, y, w, 16, col, 2); x += round(n) + sp
            return np.array(im)
    return img
MARK = 'LifeOfTravelerOG'   # chosen by the director
def mark(img, y, a=.55):   # watermark: see-through with a dark edge, centred just under the captions, so cropping it out also cuts the captions. This font keeps the small letters
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; f = fnt(8, font='PressStart2P-Regular.ttf'); d.text((round((W - d.textlength(MARK, f)) / 2), y), MARK, fill=(250, 246, 232), font=f, stroke_width=1, stroke_fill=(5, 8, 14)); return (img * (1 - a) + np.array(im) * a).astype(np.uint8)
def arrow(img, x, y, c=(92, 214, 200)):
    for i in range(4): img[y + i:y + 7 - i, x + i] = c
    return img
def hud(img, top, line, t, hot=False):   # clock and counter, typed on, on a darker patch; hot = the counter just changed
    x = max(78, 25 + round(ImageDraw.Draw(Image.new('L', (4, 4))).textlength(top, fnt(8)))); img = img.copy(); img[12:36, 10:x] = (img[12:36, 10:x] * .45).astype(np.uint8)
    img = label(arrow(img, 14, 17), 21, 14, top, n=t * 14); return label(img, 14, 25, line, (255, 168, 84) if hot else (206, 222, 220), n=(t - .3) * 16)
def tag(img, x, y, tx, ty, text, t):   # typed label with a thin leader line to a ringed dot
    if t < 0: return img
    c = (222, 236, 234); p = min(1, t / .25); im = Image.fromarray(img); d = ImageDraw.Draw(im); q = (tx + (x - tx) * p, ty + (y - ty) * p)
    d.line([(tx, ty), q], fill=c); d.rectangle([tx - 2, ty - 2, tx + 2, ty + 2], outline=c); im = np.array(im)
    return label(im, x + (3 if x > tx else -3 - round(ImageDraw.Draw(Image.new('L', (4, 4))).textlength(text, fnt(8)))), y - 6, text, c, n=(t - .2) * 28)

# ---- sound: real recordings only
def load(f, ss=0, d=None, af='anull'):
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(ss)] + (['-t', str(d)] if d else []) + ['-i', f, '-af', af, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(r, np.float32).reshape(-1, 2).copy(); assert len(x), f'{f} has nothing at {ss} s'; return x
def rms(x, db): e = np.sqrt(np.mean(x[np.abs(x).max(1) > .02 * np.abs(x).max()] ** 2)); return x * 10 ** (db / 20) / e
def put(bus, x, at, db=None, fi=.01, fo=.05, pan=0):   # lay a recording on a bus at a second, at an RMS level in dB, with fades
    N = len(bus); x = rms(x, db) if db is not None else x; n = len(x); e = np.minimum(1, np.minimum(np.arange(n) / SR / max(fi, 1e-3), np.arange(n)[::-1] / SR / max(fo, 1e-3)))[:, None]
    x = x * e * [1 - max(0, pan), 1 + min(0, pan)]; a = round(at * SR); s = max(0, -a); m = min(n, N - a); bus[max(0, a):a + m] += x[s:m]
def hush(buses, t, d=.55, lo=.03):   # the world holds its breath: beds and effects sink almost to nothing and come back at once at second t; the voice stays
    a, b, c = round((t - d) * SR), round((t - d + .18) * SR), round((t - .025) * SR)
    for x in buses: x[a:b] *= np.linspace(1, lo, b - a, dtype=np.float32)[:, None]; x[b:c] *= lo; n = min(240, len(x) - c); x[c:c + n] *= np.linspace(lo, 1, n, dtype=np.float32)[:, None]
VOICE = 'highpass=f=75,acompressor=threshold=-24dB:ratio=3:attack=5:release=90,equalizer=f=3200:t=q:w=1.2:g=2'
WIRE = 'highpass=f=300,highpass=f=300,acompressor=threshold=-28dB:ratio=5:attack=3:release=80:makeup=2,equalizer=f=1500:t=q:w=1:g=3,lowpass=f=3000,lowpass=f=3000'   # "fx": "phone", as in The Operator
FAR = dict(phone=(WIRE, -17, -.18), phone1=(WIRE, -17, -.35), phone2=(WIRE + ',lowpass=f=2400', -17.5, .4),   # voices in the receiver: (filter, level, side). phone2 = the second, softer one
           line=('highpass=f=350,highpass=f=350,lowpass=f=2800,lowpass=f=2800,equalizer=f=2200:t=q:w=1:g=3,aecho=0.9:0.5:61|97:0.14|0.08', -19, -.05))   # line = somebody far down the wire, every word clear
def voices(D, L, VO, T0, N):   # Wren dry and close, the stranger with a short echo, the Counter ("fx": "counter" in lines.json) deep and far
    vo = np.zeros((N, 2), np.float32)
    for l, v, t in zip(L, VO, T0):
        c = l.get('fx') == 'counter'; p = l.get('fx') in FAR; af = FAR[l['fx']][0] if p else VOICE + (',asetrate=48000*0.84,aresample=48000,aecho=0.8:0.4:70|130:0.25|0.12' if c else ',aecho=0.8:0.35:22:0.12' if l['who'] == 'str' else '')
        put(vo, load(f"{D}/voice/{v['file']}", af=af), t, -14 if c else FAR[l['fx']][1] if p else -17, .004, .02, FAR[l['fx']][2] if p else 0)
    return vo
def master(bed, fx, vo, TMP):   # beds and effects step back under the voice; -14 LUFS
    k = np.convolve(np.abs(vo).max(1), np.ones(4800) / 4800, 'same'); duck = 1 - .45 * np.clip(k / .05, 0, 1); k = np.convolve(duck, np.ones(9600) / 9600, 'same')[:, None]
    m = (bed + fx) * k + vo; m[-round(.03 * SR):] *= np.linspace(1, 0, round(.03 * SR))[:, None]; os.makedirs(TMP, exist_ok=True); m.astype(np.float32).tofile(f'{TMP}/mix.f32')
    src = ['-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', f'{TMP}/mix.f32']
    j = subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', *src, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(j[j.rindex('{'):])
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *src, '-af', f"volume={-14 - float(j['input_i'])}dB,alimiter=limit=0.74:level=0:attack=3:release=60", '-ar', str(SR), f'{TMP}/mix.wav'], check=True)

def calm(a):   # dots of the dithering (a pixel unlike its four alike neighbours) melt together: moving dots eat the data YouTube gives a Short, and the whole picture goes soft
    a = a.astype(np.float32)
    for _ in range(2):
        p = np.pad(a, ((1, 1), (1, 1), (0, 0)), 'edge'); n = np.stack([p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]]); m = n.mean(0); far = np.abs(a - m).max(2)
        a = np.where(((far > 1.5) & (far < 80) & ((n.max(0) - n.min(0)).max(2) < np.maximum(10, far * .8)))[..., None], (a + m) / 2, a)
    return a.clip(0, 255).astype(np.uint8)

# ---- command line of an episode: plan | still <sec> out.png | strip out.png <sec,sec,...> | frames | mix | all
def main(file, frame, cut, mix, TMP, OUT, n=4):
    NF = cut[-1][2]; c = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if c == 'plan': print('\n'.join(f'{m:9s} {a / FPS:6.2f} {b / FPS:6.2f}  {(b - a) / FPS:.2f}' for m, a, b in cut), f'\ntotal {NF / FPS:.2f}s')
    elif c == 'still': save(frame(round(float(sys.argv[2]) * FPS)), sys.argv[3], 3)
    elif c == 'strip': f = [frame(min(NF - 1, round(float(s) * FPS))) for s in sys.argv[3].split(',')]; f += [f[0] * 0] * (-len(f) % 8); Image.fromarray(np.vstack([np.hstack(f[i:i + 8]) for i in range(0, len(f), 8)])).save(sys.argv[2])
    elif c == 'worker':   # one share of the frames as a lossless chunk
        k = int(sys.argv[2]); os.makedirs(TMP, exist_ok=True)
        p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', 'pipe:0', '-c:v', 'libx264rgb', '-qp', '0', '-preset', 'veryfast', f'{TMP}/c{k}.mkv'], stdin=subprocess.PIPE)
        for i in range(NF * k // n, NF * (k + 1) // n): f = frame(i); assert f.shape == (H, W, 3) and f.dtype == np.uint8, i; p.stdin.write(f.tobytes())
        p.stdin.close(); assert p.wait() == 0
    else:
        if c in ('frames', 'all'): ps = [subprocess.Popen([sys.executable, file, 'worker', str(k)]) for k in range(n)]; assert all([p.wait() == 0 for p in ps])
        mix(); open(f'{TMP}/l.txt', 'w').write(''.join(f"file 'c{k}.mkv'\n" for k in range(n)))
        big = OUT.replace('.mp4', '_4k.mp4'); nn = lambda k: f'scale={W * k}:{H * k}:flags=neighbor:out_color_matrix=bt709:out_range=tv,format=yuv420p'
        enc = ['-map', '0:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart']
        r = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{TMP}/l.txt', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-i', f'{TMP}/mix.wav', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', 'pipe:0', '-filter_complex', f'[1:v]split[a][b];[a]{nn(K)}[s];[b]{nn(2 * K)}[l]', '-map', '[s]', *enc, OUT, '-map', '[l]', *enc, big], stdin=subprocess.PIPE)
        while len(q := r.stdout.read(H * W * 3)) == H * W * 3: p.stdin.write(calm(np.frombuffer(q, np.uint8).reshape(H, W, 3)).tobytes())
        p.stdin.close(); assert p.wait() == 0 and r.wait() == 0; print(OUT, big)
