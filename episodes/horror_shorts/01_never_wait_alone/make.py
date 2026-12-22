# Never Wait Alone: timeline -> frames -> captions/HUD -> sound -> MP4.   python3 make.py [frames|mix|all] | still <seconds> out.png
import sys, os, json, subprocess, shutil; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.join(D, '..'), os.path.join(D, '../cast')]
import numpy as np
from engine.px import *
from engine.short import mark
A = os.path.join(D, '../../../skills/fine-family-studio/assets/sfx/p1'); SR = 48000; TMP = os.environ.get('HS_TMP', '/tmp/hs01'); OUT = os.path.join(D, 'never_wait_alone_watermark.mp4')   # never_wait_alone.mp4 is the first version, without it
LINES = json.load(open(f'{D}/lines.json')); VO = json.load(open(f'{D}/voice/words.json'))   # per line: file, dur, words [[word,start,end]]
GAP = [.12, .22, .35, .40, 1.05, .40, .30, .45, .35, 1.75, 1.05, 1.75, .95]
T0 = []; t = 0
for g, v in zip(GAP, VO): t += g; T0.append(t); t += v['dur']
T1 = [a + v['dur'] for a, v in zip(T0, VO)]
OFF, ON = T0[3] + .75, T0[4] - .05          # lamp dies / comes back with somebody in the seat
cut = [('hook', 0), ('alone', T0[2] - .12), ('dark', T0[3] - .15), ('glance', T0[5] - .15), ('talk', T0[6] - .22), ('ask', T0[7] - .2), ('point', T0[8] - .1), ('trees', T1[8] - .15),
       ('arrive', T0[9] - .3), ('doors', T0[10] - .1), ('leave', T1[10] + .15), ('counting', T0[11] - .2), ('one', T0[12] - .45), ('end', T1[12] + .4)]
END = cut[-1][1] + 1.1; cut = [(n, round(a * FPS), round(b * FPS)) for (n, a), b in zip(cut, [c[1] for c in cut[1:]] + [END])]; NF = cut[-1][2]
S = {n: a / FPS for n, a, b in cut}
assert all(b - a >= 15 for _, a, b in cut), cut

def lampflick(t):   # dies in two slow dips, comes back the same way (under 3 changes per second)
    if t < OFF - .55: return 1
    if t < OFF - .35: return .45
    if t < OFF: return .9
    if t < ON: return 0
    return .55 if t < ON + .12 else 1
def shot(name, t, T, now):
    import wide, wren, passenger, bus, counter
    P = wide.parts()
    if 'swapped' not in P: P.update(me=wren.seated('calm'), look=wren.seated('look'), scared=wren.seated('scared'), bag=wren.bag(), him=passenger.seated('still'), swapped=1); P['calm'] = P['me']
    if name == 'hook': return counter.shot_hook(t, T)
    if name == 'alone': P['me'] = P['calm']; return wide.wide(now, 1, push=.9 * t / T)
    if name == 'dark':
        P['me'] = P['look'] if now > ON + .9 else P['scared'] if now > OFF else P['calm']; on = lampflick(now)
        img = wide.wide(now, on, him=now >= ON - .01, push=.9 - .5 * t / T)
        if on == 0: img = wide.eyes(img, 236, 262, np.clip((now - OFF - .45) * 4, 0, 1))
        return img
    if name == 'leave': P['me'] = P['scared']
    return getattr({'glance': wren, 'ask': wren, 'talk': passenger, 'point': passenger, 'arrive': bus, 'doors': bus, 'leave': bus}.get(name, counter), {'arrive': 'wide_arrive', 'leave': 'wide_leave'}.get(name, 'shot_' + name))(t, T)

# ---- text
CAP = []   # (start, end, who, [(word, start)]) in chunks of up to 3 words / 15 letters, never across a sentence end
for i, (l, v) in enumerate(zip(LINES, VO)):
    ws = [(w, T0[i] + a) for w, (_, a, b) in zip(l['text'].split(), v['words'])]; c = []; out = []
    for w in ws:
        if c and (len(c) == 3 or len(' '.join(x[0] for x in c)) + len(w[0]) > 14 or c[-1][0][-1] in '.,'): out.append(c); c = []
        c.append(w)
    out.append(c)
    for a, b in zip(out, out[1:] + [None]): CAP.append((a[0][1] - .03, b[0][1] - .03 if b else T1[i] + .15, l['who'], a))
def caption(img, now, y=300):
    for a, b, who, ws in CAP:
        if a <= now < b:
            t = [w.upper() for w, _ in ws]; f = fnt(16, True); d = ImageDraw.Draw(Image.new('L', (4, 4))); wd = [d.textlength(w, f) for w in t]; sp = 7; x = round((W - sum(wd) - sp * (len(t) - 1)) / 2)
            im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'
            assert x > 4, t
            for i, (w, l) in enumerate(zip(t, wd)):
                now_on = now >= ws[i][1] - .03 and (i == len(ws) - 1 or now < ws[i + 1][1] - .03)
                col = ((255, 214, 120) if now_on else (244, 240, 226)) if who == 'hor' else ((255, 140, 60) if now_on else (196, 214, 214))
                d.text((x, y), w, fill=col, font=f, stroke_width=2, stroke_fill=(5, 8, 14)); x += round(l) + sp
            return np.array(im)
    return img
def arrow(img, x, y, c=(92, 214, 200)):
    for i in range(4): img[y + i:y + 7 - i, x + i] = c
    return img
def tag(img, x, y, tx, ty, text, t):   # typed label with a thin leader line to a ringed dot, like the reference
    if t < 0: return img
    c = (222, 236, 234); p = min(1, t / .25); im = Image.fromarray(img); d = ImageDraw.Draw(im); q = (tx + (x - tx) * p, ty + (y - ty) * p)
    d.line([(tx, ty), q], fill=c); d.rectangle([tx - 2, ty - 2, tx + 2, ty + 2], outline=c); im = np.array(im)
    return label(im, x + (3 if x > tx else -3 - round(ImageDraw.Draw(Image.new('L', (4, 4))).textlength(text, fnt(8)))), y - 6, text, c, n=(t - .2) * 28)
def hud(img, name, t, now):
    if name in ('hook', 'one', 'end'): return img
    clock = '3:00 AM' if now < OFF else '3:01 AM' if now < S['arrive'] else '3:13 AM'; n = 2 if ON <= now < S['leave'] else 1
    img = label(arrow(img, 14, 17), 21, 14, clock, n=(now - S['alone']) * 14); ch = min(abs(now - ON), abs(now - S['leave']))
    img = label(img, 14, 25, f'WAITING: {n}', (255, 168, 84) if ch < .9 else (150, 176, 180), n=(now - S['alone'] - .3) * 16)
    if name == 'alone': img = tag(img, 150, 246, 111, 268, 'ME', t - .7)
    if name == 'dark' and now > ON + .75: img = tag(img, 206, 232, 188, 250, '?', now - ON - .75)
    return img
def frame(i):
    name, a, b = next(c for c in cut if c[1] <= i < c[2]); t = (i - a) / FPS; now = i / FPS
    if name == 'end':
        img = np.zeros((H, W, 3), np.uint8); img[:] = (4, 6, 10); img = mark(img, 322, .8)
        return label(label(img, 78, 214, 'PART 2', (240, 90, 50), 24, True, n=99), 91, 246, 'NEVER WAIT ALONE', (150, 160, 160), 8) if t > .12 else img
    y = 368 if name in ('alone', 'dark', 'arrive', 'leave') else 282 if name == 'counting' else 300; return caption(mark(hud(shot(name, t, (b - a) / FPS, now).copy(), name, t, now), y + 22), now, y)   # wide shots: on the kerb, clear of hands and faces
def frames(k, n):   # worker k of n writes its share as a lossless chunk
    s, e = NF * k // n, NF * (k + 1) // n; os.makedirs(TMP, exist_ok=True)
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', 'pipe:0', '-c:v', 'libx264rgb', '-qp', '0', '-preset', 'veryfast', f'{TMP}/c{k}.mkv'], stdin=subprocess.PIPE)
    for i in range(s, e): f = frame(i); assert f.shape == (H, W, 3) and f.dtype == np.uint8, i; p.stdin.write(f.tobytes())
    p.stdin.close(); assert p.wait() == 0

# ---- sound: real recordings only (credits: sfx/CREDITS.md, skills/fine-family-studio/assets/sfx/CREDITS.md)
def load(f, ss=0, d=None, af='anull'):
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(ss)] + (['-t', str(d)] if d else []) + ['-i', f, '-af', af, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, 2).copy()
def rms(x, db): e = np.sqrt(np.mean(x[np.abs(x).max(1) > .02 * np.abs(x).max()] ** 2)); return x * 10 ** (db / 20) / e
def mix():
    N = round(NF / FPS * SR); bed, fx, vo = (np.zeros((N, 2), np.float32) for _ in range(3)); X = lambda n: f'{D}/sfx/{n}.mp3'; P1 = lambda n: f'{A}/{n}.mp3'
    def put(bus, x, at, db=None, fi=.01, fo=.05, pan=0):
        x = rms(x, db) if db is not None else x; n = len(x); e = np.minimum(1, np.minimum(np.arange(n) / SR / max(fi, 1e-3), np.arange(n)[::-1] / SR / max(fo, 1e-3)))[:, None]
        x = x * e * [1 - max(0, pan), 1 + min(0, pan)]; a = round(at * SR); s = max(0, -a); m = min(n, N - a); bus[max(0, a):a + m] += x[s:m]
    one = S['one']   # everything stops dead here: the last word lands in silence
    put(bed, load(X('crickets'), 5, OFF + .1), 0, -37, .05, .12)                                   # the crickets stop with the light, and never come back
    put(bed, load(X('wind'), 10, one), 0, -41, .5, .04); put(bed, load(X('drone'), 4, one - ON), ON, -36, 2.5, .04); put(bed, load(X('drone'), 60, one - S['leave']), S['leave'], -28, 2, .04)
    put(bed, load(X('bulb'), 3, OFF), 0, -42, .05, .02); put(bed, load(X('bulb'), 0, S['trees'] - ON), ON, -40, .003, .3)
    put(fx, load(X('boom'), 0, 4), 0, -26, .005, 1.5); put(fx, load(X('owl')), S['alone'] + .5, -31, .05, .5, .4)
    put(fx, load(X('bulb'), 0, .25), OFF - .02, -30, .001, .1); put(fx, load(X('creak'), 0, 1.6), OFF + .35, -27, .05, .3, .3); put(fx, load(X('hit'), .25, 3.2), ON - .05, -19, .05, 2)
    put(fx, load(P1('heartbeat'), 0, S['point'] - S['glance']), S['glance'], -29, .3, .4)
    put(fx, load(X('bush'), 6, 1.8), S['trees'] - .1, -27, .2, .5, .5); put(fx, load(X('whisper')), S['trees'] - .9, -29, .3, .5, -.3)
    put(fx, load(X('bus_arrive'), 17.5, 4.2), S['arrive'] - 1.2, -20, 1.2, .5, .3); put(fx, load(X('bus_away'), 13.1, 1.1), S['doors'] - .25, -20, .01, .5)
    put(fx, load(X('bus_door')), S['leave'] - 1.55, -21, .01, .2); put(fx, load(X('bus_away'), 15, 6), S['leave'] - .35, -25, .3, 3, -.3)
    put(fx, load(X('whispers'), 4, one - S['counting']), S['counting'], -31, 1.6, .03); put(fx, load(X('creak'), 1.5, 3), S['counting'] + .5, -26, .1, .6, .3)
    put(fx, load(X('boom'), 0, 5), T1[12] + .05, -20, .005, 2.5); put(fx, load(P1('heartbeat'), 0, one - S['counting']), S['counting'], -26, .3, .03)
    base = 'highpass=f=75,acompressor=threshold=-24dB:ratio=3:attack=5:release=90,equalizer=f=3200:t=q:w=1.2:g=2'
    for i, v in enumerate(VO):
        last = i == len(VO) - 1; af = base + (',asetrate=48000*0.84,aresample=48000,aecho=0.8:0.4:70|130:0.25|0.12' if last else ',aecho=0.8:0.35:22:0.12' if LINES[i]['who'] == 'str' else '')
        put(vo, load(f"{D}/voice/{v['file']}", af=af), T0[i], -17 if not last else -14, .004, .02)
    k = np.convolve(np.abs(vo).max(1), np.ones(4800) / 4800, 'same'); duck = 1 - .45 * np.clip(k / .05, 0, 1); k = np.convolve(duck, np.ones(9600) / 9600, 'same')[:, None]
    m = (bed + fx) * k + vo; m[-round(.03 * SR):] *= np.linspace(1, 0, round(.03 * SR))[:, None]
    os.makedirs(TMP, exist_ok=True); m.astype(np.float32).tofile(f'{TMP}/mix.f32')
    src = ['-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', f'{TMP}/mix.f32']
    j = subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', *src, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(j[j.rindex('{'):])
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *src, '-af', f"volume={-14 - float(j['input_i'])}dB,alimiter=limit=0.8:level=0:attack=3:release=60", '-ar', str(SR), f'{TMP}/mix.wav'], check=True)
def mux(n):
    open(f'{TMP}/l.txt', 'w').write(''.join(f"file 'c{k}.mkv'\n" for k in range(n)))
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{TMP}/l.txt', '-i', f'{TMP}/mix.wav', '-vf', f'scale={W * K}:{H * K}:flags=neighbor:out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '15',
                    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', OUT], check=True)
if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if c == 'plan': print('\n'.join(f'{n:9s} {a / FPS:6.2f} {b / FPS:6.2f}  {(b - a) / FPS:.2f}' for n, a, b in cut), f'\ntotal {NF / FPS:.2f}s')
    elif c == 'still': save(frame(round(float(sys.argv[2]) * FPS)), sys.argv[3], 3)
    elif c == 'worker': frames(int(sys.argv[2]), int(sys.argv[3]))
    else:
        if c in ('frames', 'all'):
            frame(0); ps = [subprocess.Popen([sys.executable, __file__, 'worker', str(k), '4']) for k in range(4)]; assert all([p.wait() == 0 for p in ps])
        mix(); mux(4); print(OUT)
