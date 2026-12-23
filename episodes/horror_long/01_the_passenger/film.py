# The Passenger: timeline, shot plan, watermark, subtitles, render. Every shot hangs on a spoken line, so pictures follow the voices.
#   python3 film.py plan | times <shot> | still <shot> <sec> out.png | strip <shot> out.png [n] | sheet out.png | clip <shot> out.mp4 | srt | mix | frames | all
import sys, os, json, re, subprocess, importlib; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from engine.wpx import *
TMP = os.environ.get('HL_TMP', '/tmp/claude-0/s/391580751063/scratchpad/long/film'); SUBS = bool(os.environ.get('HL_SUBS')); OUT = f'{D}/the_passenger{"_subtitled" * SUBS}.mp4'; MARK = 'LifeOfTravelerOG'
LINES = json.load(open(f'{D}/lines.json')); _w = f'{D}/voice/words.json'
if os.path.exists(_w): VO = json.load(open(_w))
else: VO = [dict(file='', dur=len(l['text'].split()) / 2.4 + .3, words=[[w, k / 2.4, (k + 1) / 2.4 - .05] for k, w in enumerate(l['text'].split())]) for l in LINES]   # estimate until the voices are recorded
for l, v in zip(LINES, VO):
    v['mute'] = {'tired': 1.38, 'sad': .79, 'determined': .79}.get(l.get('emo'), 0)   # vo.py puts the same sigh or breath before these lines; the mix silences it (no breathing noises), so mouths and subtitles start after it too
    if v['mute'] and v['words']: v['words'][0][1] = max(v['words'][0][1], v['mute'])
    if l.get('fx') == 'counter': v['dur'] /= .84; v['words'] = [[w, a / .84, b / .84] for w, a, b in v['words']]   # the mix plays the Counter slower and deeper
# ---- silence before each line (s); 1.1 unless the story needs more
GAP = [1.1] * len(LINES)
for i, g in {0: 1.8, 2: 1.4, 3: 2.4, 4: 8.5, 5: 1.2, 6: 2.6, 7: 1.6, 8: 5., 9: 3.6, 11: 3.2, 12: 4.5, 13: 3.2, 14: 1.8, 16: .8, 17: 6.2, 18: 1.8, 19: 4.6, 20: 4.5, 22: 2.4, 23: 3.2, 24: 2., 25: 1.8, 26: 2.2, 27: 2.6, 28: 3.8, 29: 5.2, 30: 4.6, 31: 5., 32: 1.8, 33: 2., 34: 3.6, 35: 4., 36: 1.8,
             37: 4.6, 38: 1.6, 39: 5., 40: 2.6, 41: 2., 42: 3.6, 43: 4., 44: 2.2, 45: 2.8, 46: 2.8, 47: 5., 48: 1.6, 49: 2., 50: 2.6, 51: 3.6, 52: 1.6, 53: 1.4, 54: 5., 55: 1.4, 56: 8., 57: 1.6, 58: 2.8, 59: 2.6, 60: 4., 61: 4.5, 62: 1.8, 63: 8., 64: 1.8, 65: 3., 66: 5., 67: 5.5, 68: 5., 69: 3.5, 70: 1.6, 71: 2.8, 72: 7.5, 73: 5.5,
             74: 2.6, 75: 4.2, 76: 7.5, 77: 3.2, 78: 1.6, 79: 3., 81: 1.6, 82: 4., 83: 3.6, 84: 5.5, 85: 2.6, 86: 6., 87: 3.4, 88: 3.6, 89: 3., 90: 2.6, 91: 3.4}.items(): GAP[i] = g
T0 = []; _t = 0
for g, v in zip(GAP, VO): _t += g; T0.append(_t); _t += v['dur']
T1 = [a + v['dur'] for a, v in zip(T0, VO)]; END = T1[-1] + 3.5
s = lambda i, o=0.: T0[i] + o                     # o seconds after line i starts
e = lambda i, o=0.: T1[i] + o                     # o seconds after line i ends
w = lambda i, n, o=-.1: T0[i] + VO[i]['words'][n][1] + o   # when word n of line i starts
# ---- the shots: (name, module that draws it, start)
CUT = [('c1_book', 'reading', 0), ('c1_wren', 'reading', s(2, -.5)), ('c1_dark', 'reading', e(2, .8)), ('title', 'film', e(3, .7)),
 ('c2_wide', 'stop', s(4, -3.2)), ('c2_rule', 'stop', w(4, 8)), ('c2_two', 'counter_w', s(5, -.5)), ('c2_wind', 'stop', s(7, -1.)), ('c2_hole', 'stop', e(7, 2.4)), ('c2_ticket', 'reading', s(9, -2.4)), ('c2_memory', 'tobias', s(10, -.3)), ('c2_page', 'reading', s(11, -2.6)),
 ('c3_road', 'bus_out', s(12, -3.)), ('c3_driver', 'bus_in', w(12, 13)), ('c3_watch', 'tobias', e(12, .1)), ('c3_elsie', 'people', s(13, -.5)), ('c3_steps', 'bus_in', s(14, -1.2)), ('c3_buttons', 'tobias', s(15, -.4)), ('c3_count', 'people', s(16, -.3)), ('c3_ticket', 'tobias', e(16, .4)), ('c3_read', 'counter_w', s(17, -1.8)), ('c3_still', 'counter_w', s(18, -.4)), ('c3_look', 'reading', s(19, -.6)),
 ('c4_rain', 'bus_out', s(20, -3.)), ('c4_wheel', 'bus_in', w(20, 9)), ('c4_crowd', 'bus_in', s(21, -.4)), ('c4_lights', 'stop', s(22, -1.6)), ('c4_door', 'bus_in', s(23, -2.2)), ('c4_mirror', 'bus_in', s(24, -.9)), ('c4_face', 'tobias', s(25, -.5)), ('c4_seat', 'bus_in', s(27, -1.8)), ('c4_nod', 'people', w(27, 6)), ('c4_tell', 'bus_in', s(28, -.5)), ('c4_away', 'stop', s(29, -3.6)), ('c4_nobody', 'bus_in', s(30, -1.4)),
 ('c5_morning', 'stop', s(31, -3.)), ('c5_case', 'people', w(31, 6)), ('c5_search', 'people', s(32, -.8)), ('c5_table', 'tobias', s(33, -1.)), ('c5_bench', 'reading', s(35, -2.4)),
 ('c6_walk', 'stop', s(37, -3.)), ('c6_sit', 'tobias', w(37, 16)), ('c6_dark', 'stop', s(38, -.4)), ('c6_face', 'counter_w', s(40, -1.6)), ('c6_run', 'stop', s(41, -.8)), ('c6_near', 'tobias', s(42, -2.2)), ('c6_two', 'counter_w', s(43, -2.6)), ('c6_gone', 'stop', s(44, -.8)), ('c6_wren', 'counter_w', s(45, -.9)), ('c6_paint', 'tobias', s(46, -1.4)),
 ('c7_seasons', 'stop', s(47, -3.4)), ('c7_people', 'people', s(48, -.6)), ('c7_bye', 'people', s(49, -.8)), ('c7_marks', 'counter_w', s(50, -1.4)), ('c7_bus', 'bus_out', s(51, -2.6)), ('c7_windows', 'bus_out', s(52, -.5)), ('c7_door', 'bus_in', s(53, -.5)),
 ('c8_boy', 'people', s(54, -3.4)), ('c8_boyclose', 'people', s(55, -.5)), ('c8_play', 'people', e(55, .4)), ('c8_bus', 'bus_out', w(56, 7)), ('c8_step', 'tobias', s(57, -.6)), ('c8_ask', 'people', s(58, -1.6)), ('c8_mirror', 'bus_in', s(59, -1.4)), ('c8_off', 'bus_out', s(60, -2.8)), ('c8_dawn', 'people', s(61, -2.8)), ('c8_fade', 'tobias', s(62, -.6)),
 ('c9_snow', 'counter_w', s(63, -5.6)), ('c9_frozen', 'reading', s(64, -.8)), ('c9_close', 'reading', s(65, -1.4)),
 ('c10_night', 'stop', s(66, -3.4)), ('c10_finger', 'reading', w(66, 9)), ('c10_page', 'reading', s(69, -2.4)), ('c10_watch', 'tobias', s(70, -.5)), ('c10_count', 'stop', s(71, -1.6)), ('c10_girl', 'people', s(73, -4.6)), ('c10_turn', 'reading', s(74, -1.6)), ('c10_sits', 'counter_w', e(74, .7)), ('c10_elsie', 'reading', s(75, -1.4)), ('c10_glow', 'counter_w', e(75, .6)), ('c10_it', 'counter_w', s(76, -1.)),
 ('c11_page', 'reading', s(77, -1.6)), ('c11_tired', 'tobias', s(78, -1.)), ('c11_boy', 'tobias', s(79, -1.8)), ('c11_hide', 'tobias', s(81, -.8)), ('c11_truth', 'reading', s(82, -1.6)), ('c11_left', 'reading', s(83, -1.8)), ('c11_laugh', 'people', s(84, -2.6)), ('c11_one', 'counter_w', s(85, -1.8)), ('c11_bus', 'bus_out', s(86, -4.6)), ('c11_seat', 'bus_in', s(87, -2.2)), ('c11_three', 'stop', s(88, -2.4)), ('c11_end', 'reading', s(89, -1.4)), ('black', 'film', e(90, 1.4))]
cut = [(n, m, round(a * FPS), round(b * FPS)) for (n, m, a), b in zip(CUT, [x[2] for x in CUT[1:]] + [END])]; NF = cut[-1][3]
assert all(b - a >= 30 for _, _, a, b in cut), [n for n, _, a, b in cut if b - a < 30]
S = {n: a / FPS for n, _, a, b in cut}; LEN = {n: (b - a) / FPS for n, _, a, b in cut}

class Ctx:   # what a shot may ask: everything in seconds from the start of that shot
    def __init__(s, a): s.a = a
    def on(s, i): return T0[i] - s.a          # line i starts
    def off(s, i): return T1[i] - s.a         # line i ends
    def word(s, i, n): return T0[i] + VO[i]['words'][n][1] - s.a
    def mouth(s, i, t):   # 0 shut, 1 half, 2 open: lips for whoever says line i on screen
        t = t + s.a - T0[i]; k = next((j for j, x in enumerate(VO[i]['words']) if x[1] <= t < x[2]), None)
        return 0 if k is None else (1, 2, 1, 2, 2, 1, 0)[int((t - VO[i]['words'][k][1]) * 9 + k) % 7]
_mod = {}
def shot(name, mod, t, T, a):
    if mod == 'film': return globals()[name](t, T)
    if mod not in _mod: _mod[mod] = importlib.import_module(mod)
    f = getattr(_mod[mod], name, None)
    if f is None: return label(np.full((H, W, 3), 40, np.uint8), 150, 120, f'{name}: not drawn yet', size=16)
    img = f(t, T, Ctx(a)); assert img.shape == (H, W, 3) and img.dtype == np.uint8, (name, img.shape, img.dtype); return img
def centre(img, y, t, col, size, bold=True): return label(img, round((W - ImageDraw.Draw(Image.new('L', (4, 4))).textlength(t, fnt(size, bold))) / 2), y, t, col, size, bold)
def title(t, T):
    img = np.zeros((H, W, 3), np.uint8); img[:] = (4, 6, 10); k = min(1, max(0, (t - .5) / 1.)) * min(1, max(0, (T - .4 - t) / .6))
    if k <= 0: return img
    im = img.copy(); im = centre(im, 112, 'THE PASSENGER', (240, 226, 186), 32); im = centre(im, 154, 'NEVER WAIT ALONE', (200, 74, 44), 16); return dissolve(img, im, k)
def black(t, T): img = np.zeros((H, W, 3), np.uint8); img[:] = (4, 6, 10); return img
def mark(img, a=.5):   # the director wants the name on every video
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; f = fnt(8, font='PressStart2P-Regular.ttf'); d.text((W - 8 - round(d.textlength(MARK, f)), H - 15), MARK, fill=(250, 246, 232), font=f, stroke_width=1, stroke_fill=(5, 8, 14)); return (img * (1 - a) + np.array(im) * a).astype(np.uint8)
def frame(i):
    n, m, a, b = next(c for c in cut if c[2] <= i < c[3]); img = mark(shot(n, m, (i - a) / FPS, (b - a) / FPS, a / FPS)); return subtitle(img, i / FPS) if SUBS else img
def cues():   # subtitles: (start, end, text, who)
    o = []
    for i, (l, v) in enumerate(zip(LINES, VO)):
        ws = l['text'].split(); c = []; k0 = 0
        for k, x in enumerate(ws):
            c.append(x)
            if x[-1] in '.?' and len(' '.join(c)) > 24 or len(' '.join(c)) > 62 and len(ws) - k > 3 or k == len(ws) - 1: o.append((T0[i] + v['words'][k0][1], T0[i] + (v['words'][k + 1][1] if k + 1 < len(ws) else v['dur'] + .2) - .02, ' '.join(c).replace('call it it.', 'call it "it".'), 'counter' if l.get('fx') else l['who'])); c = []; k0 = k + 1
    return o
CUES = cues() if SUBS else []; INK = dict(hor=(250, 246, 232), tob=(255, 220, 150), els=(255, 206, 84), counter=(255, 140, 84))   # one colour per voice
def subtitle(img, t):   # HL_SUBS=1: burned into the picture, one or two lines, clear of the watermark
    q = next((x for x in CUES if x[0] <= t < x[1]), None)
    if q is None: return img
    f = fnt(16, font='PixelifySans.ttf'); im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; ws = q[2].split(); L = [q[2]]
    if d.textlength(q[2], f) > 300: L = min(([' '.join(ws[:k]), ' '.join(ws[k:])] for k in range(1, len(ws))), key=lambda p: max(d.textlength(x, f) for x in p))
    for j, x in enumerate(L): w = d.textlength(x, f); assert w < W - 16, x; d.text((round((W - w) / 2), 246 - 17 * (len(L) - j)), x, fill=INK.get(q[3], INK['hor']), font=f, stroke_width=2, stroke_fill=(5, 8, 14))
    return np.array(im)
def srt():
    f = lambda t: '%02d:%02d:%02d,%03d' % (t // 3600, t // 60 % 60, t % 60, t * 1000 % 1000)
    open(f'{D}/the_passenger.srt', 'w').write('\n'.join(f'{n + 1}\n{f(a)} --> {f(b)}\n{t}\n' for n, (a, b, t, _) in enumerate(cues())))
def encode(fr, fn, audio=None): 
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', 'pipe:0', '-vf', f'scale={W * K}:{H * K}:flags=neighbor:out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-threads', '1', '-preset', 'veryfast', '-crf', '16', '-g', '60', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', fn], stdin=subprocess.PIPE)
    for x in fr: p.stdin.write(x.tobytes())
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
    elif c == 'worker': k, n = int(A[0]), int(A[1]); os.makedirs(TMP, exist_ok=True); encode((frame(i) for i in range(NF * k // n, NF * (k + 1) // n)), f'{TMP}/c{k:02d}.mp4')
    elif c == 'mix': import sound; sound.mix(TMP)
    elif c in ('frames', 'all'):
        n = 4; ps = [subprocess.Popen([sys.executable, __file__, 'worker', str(k), str(n)]) for k in range(n)]; assert all([p.wait() == 0 for p in ps])
        if c == 'all': import sound; sound.mix(TMP)
        srt(); open(f'{TMP}/l.txt', 'w').write(''.join(f"file 'c{k:02d}.mp4'\n" for k in range(n)))
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{TMP}/l.txt', '-i', f'{TMP}/mix.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', OUT], check=True); print(OUT)
