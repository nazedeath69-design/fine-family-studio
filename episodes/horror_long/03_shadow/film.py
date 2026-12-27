# It's Eating My Shadow (The Whistler, film 1): timeline, shot plan, watermark, subtitles, render. Every shot hangs on a spoken line, so pictures follow the voices.
#   python3 film.py plan | times <shot> | still <shot> <sec> out.png | strip <shot> out.png [n] | sheet out.png | clip <shot> out.mp4 | srt | mix | frames | all
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')   # many threads on small jobs only get in each other's way
import sys, os, json, re, subprocess, importlib; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from engine.wpx import *
TMP = os.environ.get('HL_TMP', '/tmp/claude-0/s/391580751063/scratchpad/wh/film'); SUBS = os.environ.get('HL_SUBS', '1') == '1'; OUT = f'{D}/its_eating_my_shadow{"" if SUBS else "_clean"}.mp4'; MARK = 'LifeOfTravelerOG'
LINES = json.load(open(f'{D}/lines.json')); _w = f'{D}/voice/words.json'
VO = json.load(open(_w)) if os.path.exists(_w) else [dict(file='', dur=len(l['text'].split()) / 2.4 + .3, words=[[w, k / 2.4, (k + 1) / 2.4 - .05] for k, w in enumerate(l['text'].split())]) for l in LINES]   # estimate until the voices are recorded
# ---- silence before each line (s): this is where the film happens. A line is late rather than early
GAP = dict(enumerate([.2, .4, 6.55, 6.2, 5.0, 4.4, .9, 1.1, 8.0, 5.0, 2.4, 9.6, 8.6, 1.0, 5.6, 25.0, 23.0, 3.4, 3.0, 4.8, 7.0, 1.3, 25.0, 11.0,
                      6.5, 3.4, 4.2, 23.0, 1.6, 6.0, 2.6, 2.8, 1.4, 1.4, 3.2, 5.4, 4.6, 29.0, 5.4, 33.0, 24.0, 19.5, 17.0, 11.0, 12.5, 7.6, 1.6, 12.0, 11.5, 4.0,
                      4.4, 11.0, 2.4, 14.0]))
T0 = []; _t = 0
for i, v in enumerate(VO): _t += GAP[i]; T0.append(_t); _t += v['dur']
T1 = [a + v['dur'] for a, v in zip(T0, VO)]; END = T1[53] + 25.   # black, dragging, one note; then 15 s of a quiet picture for the end screen
s = lambda i, o=0.: T0[i] + o                     # o seconds after line i starts
e = lambda i, o=0.: T1[i] + o                     # o seconds after line i ends
w = lambda i, n, o=-.1: T0[i] + VO[i]['words'][n][1] + o   # when word n of line i starts
# ---- the shots: (name, module that draws it, start)
CUT = [('c1_last', 'road', 0), ('c1_near', 'road', s(1, -.12)), ('c1_fade', 'road', w(1, 5)), ('c1_rewind', 'road', e(1, .15)),
 ('c2_town', 'road', s(2, -3.6)), ('c2_along', 'road', e(2, .3)), ('c2_bite', 'road', e(3, .5)), ('c2_hand', 'road', s(4, -2.0)), ('c2_face', 'road', s(5, -1.6)), ('c2_run', 'road', e(7, .6)),
 ('c3_street', 'street3', s(8, -4.8)), ('c3_collar', 'street3', s(8, -.5)), ('c3_bulb', 'street3', e(8, 1.0)), ('c3_spin', 'street3', e(9, .3)), ('c3_unscrew', 'street3', e(10, .4)), ('c3_feel', 'street3', s(11, -5.2)), ('c3_prints', 'street3', e(11, .8)), ('c3_doors', 'street3', s(12, -2.4)),
 ('c4_keep', 'petrol', s(14, -4.0)), ('c4_chain', 'petrol', e(14, .6)), ('c4_lamps', 'petrol', e(14, 4.4)), ('c4_wall', 'petrol', s(15, -13.4)), ('c4_fuse', 'petrol', s(15, -9.0)), ('c4_dark', 'petrol', s(15, -3.6)), ('c4_machine', 'petrol', s(15, -1.3)), ('c4_reach', 'petrol', e(15, .5)), ('c4_plug', 'petrol', e(15, 4.6)), ('c4_past', 'petrol', s(16, -12.4)), ('c4_door', 'petrol', s(16, -2.4)),
 ('c5_room', 'kitchen', s(17, -2.4)), ('c5_board', 'kitchen', s(18, -1.4)), ('c5_wax', 'kitchen', s(19, -2.6)), ('c5_coats', 'kitchen', e(19, .8)), ('c5_family', 'kitchen', s(20, -1.6)), ('c5_slippers', 'kitchen', e(21, .8)), ('c5_hush', 'kitchen', e(21, 4.2)), ('c5_crack', 'kitchen', s(22, -13.0)), ('c5_sack', 'kitchen', s(22, -10.2)), ('c5_shades', 'kitchen', s(22, -.8)), ('c5_left', 'kitchen', s(23, -7.0)), ('c5_closes', 'kitchen', s(23, -2.4)),
 ('c6_back', 'kitchen', s(24, -5.6)), ('c6_switch', 'kitchen', s(25, -1.8)), ('c6_light', 'kitchen', e(25, .5)), ('c6_shoulder', 'kitchen', e(26, .8)), ('c6_hammer', 'kitchen', s(27, -15.4)), ('c6_out', 'kitchen', s(27, -11.2)),
 ('c7_ditch', 'ditch', s(27, -8.2)), ('c7_elsie', 'ditch', s(28, -.9)), ('c7_brim', 'ditch', s(29, -5.2)), ('c7_ask', 'ditch', s(29, -.6)), ('c7_sack', 'ditch', e(30, .8)), ('c7_nobody', 'ditch', s(34, -2.2)), ('c7_outline', 'ditch', e(34, 1.2)), ('c7_drop', 'ditch', s(36, -3.4)),
 ('c8_fold', 'chase', e(36, .7)), ('c8_run', 'chase', s(37, -20.4)), ('c8_chase', 'chase', s(37, -16.8)), ('c8_cart', 'chase', s(37, -9.0)), ('c8_roof', 'chase', s(37, -4.4)), ('c8_store', 'chase', s(38, -3.0)), ('c8_hold', 'cold', e(38, .4)), ('c8_flash', 'cold', s(39, -26.6)), ('c8_leg', 'cold', s(39, -16.0)), ('c8_shelf', 'cold', s(39, -11.6)),
 ('c9_hall', 'gym', s(39, -4.6)), ('c9_net', 'gym', e(39, .8)), ('c9_tie', 'gym', s(40, -16.4)), ('c9_lamp', 'gym', s(40, -11.0)), ('c9_sit', 'gym', s(40, -3.2)), ('c9_wait', 'gym', e(40, .9)), ('c9_fingers', 'gym', s(41, -8.8)), ('c9_drop', 'gym', s(41, -4.2)), ('c9_only', 'gym', e(41, 1.4)), ('c9_up', 'gym', s(42, -5.6)),
 ('c10_out', 'windows', e(42, 4.2)), ('c10_first', 'windows', e(43, .8)), ('c10_four', 'windows', s(44, -5.4)), ('c10_seen', 'windows', s(44, -1.4)), ('c10_town', 'windows', s(45, -5.6)), ('c10_pick', 'windows', e(46, .6)), ('c10_down', 'windows', s(47, -5.4)),
 ('c11_last', 'last', s(47, -1.6)), ('c11_lift', 'last', e(47, .5)), ('c11_horns', 'last', s(48, -6.2)), ('c11_brim', 'last', s(48, -2.2)), ('c11_bench', 'last', s(49, -2.0)), ('c11_found', 'last', s(50, -2.0)),
 ('c12_feel', 'last', e(50, .6)), ('c12_girl', 'last', s(51, -4.0)), ('c12_drag', 'last', e(52, .6)), ('c12_fuse', 'last', s(53, -8.6)), ('c12_out', 'windows', s(53, -6.2)), ('c12_scrap', 'last', s(53, -2.0)), ('black', 'film', e(53, .3)), ('c12_end', 'windows', e(53, 10.))]
cut = [(n, m, round(a * FPS), round(b * FPS)) for (n, m, a), b in zip(CUT, [x[2] for x in CUT[1:]] + [END])]; NF = cut[-1][3]
assert all(b - a >= 30 for _, _, a, b in cut), [n for n, _, a, b in cut if b - a < 30]
S = {n: a / FPS for n, _, a, b in cut}; LEN = {n: (b - a) / FPS for n, _, a, b in cut}

GLIMPSE = [('c9_up', .50, .64), ('c8_roof', .80, .92), ('c8_chase', .64, .69), ('c8_run', .80, .98)]
def calm(a):   # as in horror_shorts/engine/short.py: dots of the dithering (a pixel unlike its four alike neighbours) melt together; moving dots make YouTube's version go soft
    a = a.astype(np.float32)
    for _ in range(2):
        p = np.pad(a, ((1, 1), (1, 1), (0, 0)), 'edge'); n = np.stack([p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]]); m = n.mean(0); far = np.abs(a - m).max(2)
        a = np.where(((far > 1.5) & (far < 80) & ((n.max(0) - n.min(0)).max(2) < np.maximum(10, far * .8)))[..., None], (a + m) / 2, a)
    return a.clip(0, 255).astype(np.uint8)
class Ctx:   # what a shot may ask: everything in seconds from the start of that shot
    def __init__(s, a): s.a = a
    def on(s, i): return T0[i] - s.a          # line i starts
    def off(s, i): return T1[i] - s.a         # line i ends
    def word(s, i, n): return T0[i] + VO[i]['words'][n][1] - s.a
    def glimpse(s, u):   # the rewind: moments of the film itself, last one first, running backwards
        n, a, b = GLIMPSE[min(len(GLIMPSE) - 1, int(u * len(GLIMPSE)))]; k = u * len(GLIMPSE) % 1; m = next(x[1] for x in cut if x[0] == n); return shot(n, m, (b + (a - b) * k) * LEN[n], LEN[n], S[n])
    def mouth(s, i, t):   # 0 shut, 1 half, 2 open: lips for whoever says line i on screen
        t = t + s.a - T0[i]; k = next((j for j, x in enumerate(VO[i]['words']) if x[1] <= t < x[2]), None)
        return 0 if k is None else (1, 2, 1, 2, 2, 1, 0)[int((t - VO[i]['words'][k][1]) * 9 + k) % 7]
def module(n): sys.path.insert(0, D); m = importlib.import_module(n); sys.path.remove(D); return m   # our folder first: the Shorts have files with the same names
_mod = {}
def shot(name, mod, t, T, a):
    if mod == 'film': return globals()[name](t, T)
    if mod not in _mod: _mod[mod] = module(mod)
    f = getattr(_mod[mod], name, None)
    if f is None: return label(np.full((H, W, 3), 40, np.uint8), 150, 120, f'{name}: not drawn yet', size=16)
    img = f(t, T, Ctx(a)); assert img.shape == (H, W, 3) and img.dtype == np.uint8, (name, img.shape, img.dtype); return img
def centre(img, y, t, col, size, bold=True): return label(img, round((W - ImageDraw.Draw(Image.new('L', (4, 4))).textlength(t, fnt(size, bold))) / 2), y, t, col, size, bold)
def words(img, t, T, *rows, y=26, size=24, fin=.12, fout=.35):   # big words over a picture: rows of (text, colour)
    k = min(1, max(0, t / fin)) * min(1, max(0, (T - t) / fout))
    if k <= 0: return img
    im = img
    for j, (x, col) in enumerate(rows): f = fnt(size, True); q = Image.fromarray(im); d = ImageDraw.Draw(q); d.fontmode = '1'; d.text((round((W - d.textlength(x, f)) / 2), y + j * (size + 4)), x, fill=col, font=f, stroke_width=3, stroke_fill=(5, 8, 14)); im = np.array(q)
    return (img + (im.astype(float) - img) * k).round().astype(np.uint8)
def black(t, T): img = np.zeros((H, W, 3), np.uint8); img[:] = (4, 6, 10); return img
def mark(img, a=.5):   # the director wants the name on every video
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; f = fnt(8, font='PressStart2P-Regular.ttf'); d.text((W - 8 - round(d.textlength(MARK, f)), H - 15), MARK, fill=(250, 246, 232), font=f, stroke_width=1, stroke_fill=(5, 8, 14)); return (img * (1 - a) + np.array(im) * a).astype(np.uint8)
def frame(i):
    n, m, a, b = next(c for c in cut if c[2] <= i < c[3]); t = (i - a) / FPS; img = shot(n, m, t, (b - a) / FPS, a / FPS)
    if n in ('c1_last', 'c1_fade'): img = words(img, t - .15 * (n == 'c1_last'), (b - a) / FPS, ('WHY MY SHADOW?', (255, 214, 120)))
    elif n == 'c2_town': img = words(img, t - .5, 2.6, ('ONE HOUR EARLIER', (240, 226, 186)), size=16, y=30)
    img = mark(img); return subtitle(img, i / FPS) if SUBS else img
def cues():   # subtitles: (start, end, text, who)
    o = []
    for i, (l, v) in enumerate(zip(LINES, VO)):
        ws = l['text'].split(); c = []; k0 = 0
        for k, x in enumerate(ws):
            c.append(x)
            if x[-1] in '.?' and len(' '.join(c)) > 17 or len(' '.join(c)) > 62 and len(ws) - k > 3 or k == len(ws) - 1: o.append((T0[i] + v['words'][k0][1], T0[i] + (v['words'][k + 1][1] if k + 1 < len(ws) else v['dur'] + .2) - .02, ' '.join(c), 'phone' if l.get('fx') == 'phone' else l['who'])); c = []; k0 = k + 1
    for j, (a, b, *r) in enumerate(o): o[j] = (a, next((x / FPS for _, _, x, _ in cut if b - .3 < x / FPS < b), b), *r)   # a line that ends just after a cut leaves with the picture
    return sorted(o)
CUES = cues() if SUBS else []; INK = dict(hor=(250, 246, 232), old=(236, 196, 140), wom=(196, 206, 255), man=(176, 190, 206), boy=(176, 214, 206), els=(255, 206, 84), gir=(255, 160, 120), phone=(150, 222, 206))   # one colour per voice
def subtitle(img, t):   # burned in unless HL_SUBS=0: into the picture, one or two lines, clear of the watermark
    q = next((x for x in CUES if x[0] <= t < x[1]), None)
    if q is None: return img
    f = fnt(16, font='PixelifySans.ttf'); im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; ws = q[2].split(); L = [q[2]]
    NL = ['-liga']; tl = lambda x: d.textlength(x, f, features=NL)   # no joined fi and fl: 'first' looked like 'hrst'
    if tl(q[2]) > 300: L = min(([' '.join(ws[:k]), ' '.join(ws[k:])] for k in range(1, len(ws))), key=lambda p: max(map(tl, p)))
    for j, x in enumerate(L): w = tl(x); assert w < W - 16, x; d.text((round((W - w) / 2), 246 - 17 * (len(L) - j)), x, fill=INK.get(q[3], INK['hor']), font=f, features=NL, stroke_width=2, stroke_fill=(5, 8, 14))
    return np.array(im)
def srt():
    f = lambda t: '%02d:%02d:%02d,%03d' % (t // 3600, t // 60 % 60, t % 60, t * 1000 % 1000)
    open(f'{D}/its_eating_my_shadow.srt', 'w').write('\n'.join(f'{n + 1}\n{f(a)} --> {f(b)}\n{t}\n' for n, (a, b, t, _) in enumerate(cues())))
def encode(fr, fn, audio=None): 
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', 'pipe:0', '-vf', f'scale={W * K}:{H * K}:flags=neighbor:out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-threads', '1', '-preset', 'veryfast', '-crf', '16', '-g', '60', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', fn], stdin=subprocess.PIPE)
    for x in fr: p.stdin.write(calm(x).tobytes())
    p.stdin.close(); assert p.wait() == 0
if __name__ == '__main__':
    c, A = sys.argv[1], sys.argv[2:]; at = lambda n: next(x for x in cut if x[0] == n)
    if c == 'plan': print('\n'.join(f'{n:12s} {m:10s} {a / FPS:7.2f} {(b - a) / FPS:6.2f}' for n, m, a, b in cut), f'\ntotal {NF / FPS / 60:.2f} min, {len(cut)} shots')
    elif c == 'times': n, m, a, b = at(A[0]); print(n, 'T =', round((b - a) / FPS, 2)); [print(f'  line {i} {T0[i] - a / FPS:6.2f} to {T1[i] - a / FPS:6.2f}  {l["who"]}: {l["text"]}') for i, l in enumerate(LINES) if T1[i] > a / FPS and T0[i] < b / FPS]
    elif c == 'still': save(frame(at(A[0])[2] + round(float(A[1]) * FPS)), A[2], 3)
    elif c == 'strip': n, m, a, b = at(A[0]); k = int(A[2]) if len(A) > 2 else 8; f = [frame(round(a + (b - 1 - a) * i / (k - 1))) for i in range(k)]; f += [f[0] * 0] * (-k % 4); Image.fromarray(np.vstack([np.hstack(f[i:i + 4]) for i in range(0, len(f), 4)])).save(A[1])
    elif c == 'sheet': f = [frame((a + b) // 2)[::2, ::2] for _, _, a, b in cut]; f += [f[0] * 0] * (-len(f) % 8); Image.fromarray(np.vstack([np.hstack(f[i:i + 8]) for i in range(0, len(f), 8)])).save(A[0])
    elif c == 'clip': n, m, a, b = at(A[0]); encode((frame(i) for i in range(a, b)), A[1])
    elif c == 'srt': srt()
    elif c == 'mix': import sound; sound.mix(TMP)
    elif c in ('frames', 'all'):   # frames [shot ...]: draws the named shots again and every shot not drawn yet, then joins them
        from concurrent.futures import ThreadPoolExecutor; os.makedirs(TMP, exist_ok=True); f = {n: f'{TMP}/{n}_{a}_{b}.mp4' for n, _, a, b in cut}; [os.path.exists(f[n]) and os.remove(f[n]) for n in A]
        def one(n): subprocess.run([sys.executable, __file__, 'clip', n, f[n] + '.tmp.mp4'], check=True); os.replace(f[n] + '.tmp.mp4', f[n]); print(n, flush=True)
        with ThreadPoolExecutor(4) as p: list(p.map(one, sorted((n for n in f if not os.path.exists(f[n])), key=lambda n: -LEN[n])))
        if c == 'all': import sound; sound.mix(TMP)
        srt(); open(f'{TMP}/l.txt', 'w').write(''.join(f"file '{x}'\n" for x in f.values()))
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{TMP}/l.txt', '-i', f'{TMP}/mix.wav', '-c:v', 'copy', '-af', 'aresample=192000,alimiter=limit=.74:level=disabled:attack=2:release=60,aresample=48000', '-c:a', 'aac', '-aac_coder', 'fast', '-b:a', '320k', '-movflags', '+faststart', OUT], check=True); print(OUT)
