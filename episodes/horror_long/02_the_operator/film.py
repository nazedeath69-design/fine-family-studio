# The Operator: timeline, shot plan, watermark, subtitles, render. Every shot hangs on a spoken line, so pictures follow the voices.
#   python3 film.py plan | times <shot> | still <shot> <sec> out.png | strip <shot> out.png [n] | sheet out.png | clip <shot> out.mp4 | srt | mix | frames | all
import sys, os, json, re, subprocess, importlib; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from engine.wpx import *
TMP = os.environ.get('HL_TMP', '/tmp/claude-0/s/391580751063/scratchpad/op/film'); SUBS = os.environ.get('HL_SUBS', '1') == '1'; OUT = f'{D}/the_operator{"" if SUBS else "_clean"}.mp4'; MARK = 'LifeOfTravelerOG'
LINES = json.load(open(f'{D}/lines.json')); _w = f'{D}/voice/words.json'
VO = json.load(open(_w)) if os.path.exists(_w) else []
VO += [VO[l['same']] if l.get('same', 999) < len(VO) else dict(file='', dur=len(l['text'].split()) / 2.4 + .3, words=[[w, k / 2.4, (k + 1) / 2.4 - .05] for k, w in enumerate(l['text'].split())]) for l in LINES[len(VO):]]   # estimate until the voices are recorded
for l, v in zip(LINES, VO):
    v['mute'] = {'tired': 1.38, 'sad': .79, 'determined': .79}.get(l.get('emo'), 0)   # vo.py puts the same sigh or breath before these lines; the mix silences it (no breathing noises), so mouths and subtitles start after it too
    if v['mute'] and v['words']: v['words'][0][1] = max(v['words'][0][1], v['mute'])
# ---- silence before each line (s); 1.1 unless the story needs more
GAP = [1.1] * len(LINES)
for i, g in {0: 1.6, 1: 1.2, 2: 1.6, 3: 2., 4: 2.2, 5: 7., 6: 1.8, 7: 1.2, 8: 2.4, 9: 1.8, 10: 1.6, 11: 1.8, 12: 2., 13: 1.6, 14: 2.6, 15: 2.4, 16: 1.6, 17: 4., 18: 3.6, 19: 2., 20: 1.4, 21: 4., 22: 2.4, 23: 5.,
             24: 5.5, 25: 2.6, 26: 4., 27: 4.5, 28: 2.6, 29: 8., 30: 2.2, 31: 4., 32: 4.5, 33: 9., 34: 6.5, 35: 7.5, 36: 3.6, 37: 4.5, 38: 1.6, 39: 5., 40: 2., 41: 2.8, 42: 3.6, 43: 5.5, 44: 2.4, 45: 3.4, 46: 6.5, 47: 1.8, 48: 1.6, 49: 1.4, 50: 4.6, 51: 2.8,
             52: 1.8, 53: 1.8, 54: 1.6, 55: 1.4, 56: 3.4, 57: 4.4, 58: 1.8, 59: 5., 60: 5., 61: 1.8, 62: 5., 63: 3.6, 64: 3., 65: 4.5, 66: 5.5, 67: 6., 68: 2.8, 69: 2.8, 70: 16., 71: 3., 72: 5., 73: 2.2, 74: 1.6, 75: 2.8, 76: 3., 77: 3., 78: 3.6,
             79: 11., 80: 4., 81: 13., 82: 12., 83: 4.5, 84: 2.4, 85: 3.6, 86: 3.4, 87: 2., 88: 3., 89: 2.4, 90: 4., 91: 2.6, 92: 3.6}.items(): GAP[i] = g
# ---- lines keep their number for good; lines 93 and up were added for the hunt (23 Dec), so the order they are heard in is written here
SEQ = [i for i in [1, 2, 0, *range(3, 23), 101, 23, 99, 102, 25, *range(27, 33), 93, 110, 109, 94, 96, 111, 97, 33, 103, 34, 104, 100, 37, 38, 39, 41, 112, 113, *range(43, 62), 114, *range(62, 70), 98, *range(70, 81), 95, 81, 82, 105, 106, 108, *range(83, 93)] if not LINES[i].get('cut')]   # cut lines keep their number: too much talk (director)
assert sorted(SEQ) == [i for i, l in enumerate(LINES) if not l.get('cut')]
GAP[1], GAP[2], GAP[0] = .9, 1.4, 1.8
for i, g in {101: 5.5, 23: 3.0, 99: 6.5, 102: 4.5, 25: 19.0, 27: 12.0, 32: 9.0, 93: 4.0, 110: 4.6, 109: 2.2, 94: 3.2, 96: 4.2, 111: 7.5, 97: 9.0, 33: 4.6, 103: 5.0, 34: 13.6, 104: 5.0, 100: 7.0, 37: 28.0, 112: 17.0, 113: 6.5, 43: 7.5, 46: 10.5, 57: 6.0, 60: 5.0, 65: 15.0, 66: 5.5, 68: 6.5, 98: 16.0, 70: 2.0, 79: 18.0, 95: 11.5, 81: 8.5, 105: 4.0, 106: 3.6, 108: 11.0, 83: 1.8, 86: 3.0, 90: 3.4}.items(): GAP[i] = g
for i, g in {5: 3.4, 6: 1.4, 12: 3.6, 14: 2.0, 15: 1.4, 17: 2.6, 101: 4.2, 23: 4.0, 33: 3.4, 34: 12.6, 100: 8.0, 43: 5.9, 60: 3.5, 114: 5.0, 65: 4.6, 68: 4.4, 98: 14.6, 71: 2.2, 77: 1.6, 79: 17.0,
             95: 34.0, 81: 2.4, 106: 4.4, 108: 11.0, 83: 2.8, 85: 3.8}.items(): GAP[i] = g   # fourth version (director, 25 Dec): IMPROVE.md
T0 = [1e6] * len(LINES); _t = 0
for i in SEQ: _t += GAP[i]; T0[i] = _t; _t += VO[i]['dur']
T1 = [a + v['dur'] for a, v in zip(T0, VO)]; END = T1[SEQ[-1]] + 13.5   # the last 11.5 s are a quiet picture for YouTube's end screen
s = lambda i, o=0.: T0[i] + o                     # o seconds after line i starts
e = lambda i, o=0.: T1[i] + o                     # o seconds after line i ends
w = lambda i, n, o=-.1: T0[i] + VO[i]['words'][n][1] + o   # when word n of line i starts
# ---- the shots: (name, module that draws it, start)
CUT = [('c1_ear', 'acts_a', 0), ('c1_box', 'pbox', s(0, -.7)), ('c1_clock', 'pbox', s(3, -.7)), ('c1_card', 'pbox', s(4, -1.)),
 ('c2_road', 'pwoods', e(4, 1.)), ('c2_joke', 'acts_a', s(6, -.8)), ('c2_two', 'acts_a', s(8, -.8)), ('c2_far', 'acts_a', s(12, -.8)), ('c2_rain', 'callers', s(14, -.6)), ('c2_who', 'acts_a', s(15, -.8)),
 ('c3_coin', 'pbox', s(17, -1.4)), ('c3_ask', 'acts_a', w(17, 11)), ('c3_wait', 'pbox', e(17, .4)), ('c3_said', 'acts_a', s(18, -.5)), ('c3_refl', 'acts_a', e(19, .5)), ('c3_cord', 'pbox', s(22, -.8)), ('c3_pull', 'pbox', e(22, .4)), ('c3_card', 'pbox', e(101, .5)), ('c3_door', 'pbox', s(23, -.4)),
 ('c4_walk', 'pwoods', s(99, -5.6)), ('c4_tracks', 'pwoods', s(99, -1.8)), ('c4_poles', 'pwoods', s(102, -3.4)), ('c4_cross', 'gap', e(102, .5)), ('c4_below', 'gap', s(25, -10.5)), ('c4_over', 'gap', s(25, -4.)), ('c4_behind', 'pwoods', s(25, -.8)), ('c4_pole', 'pwoods', s(27, -6.6)), ('c4_stop', 'acts_a', s(27, -.9)),
 ('c4_hang', 'pwoods', s(29, -6.)), ('c4_empty', 'pwoods', s(32, -7.6)),
 ('c4_quiet', 'hunt', s(93, -2.8)), ('c4_tall', 'hunt', e(93, .5)), ('c4_look', 'acts_a', e(110, .6)), ('c4_run', 'hunt', e(109, .5)), ('c4_feet', 'hunt', e(94, .3)), ('c4_near', 'hunt', s(96, -.6)),
 ('c5_ivy', 'exch_now', e(96, .4)), ('c5_shut', 'clues', s(111, -4.6)), ('c5_hush', 'hide', s(111, -.5)), ('c5_away', 'clues', s(97, -4.6)), ('c5_room', 'exch_now', e(97, .8)), ('c5_tea', 'exch_now', w(33, 21)), ('c5_coat', 'clues', s(34, -10.6)), ('c5_rule', 'exch_now', s(34, -3.2)), ('c5_log', 'exch_now', e(34, .7)),
 ('c5_back', 'power', s(100, -6.2)), ('c5_wire', 'clues', s(100, -1.6)), ('c5_one', 'power', e(100, .5)), ('c5_join', 'clues', s(37, -20.6)), ('c5_two', 'power', s(37, -17.2)), ('c5_dark', 'power', s(37, -13.)), ('c5_three', 'power', s(37, -9.4)), ('c5_set', 'acts_a', s(37, -5.)), ('c5_who', 'acts_a', s(37, -1.1)), ('c5_chair', 'exch_now', s(38, -.5)),
 ('c6_desk', 'edith', s(39, -1.2)), ('c6_plugs', 'exch_then', w(39, 16)), ('c6_smile', 'edith', s(41, -.8)),
 ('c6_door', 'clues', s(112, -15.8)), ('c6_dive', 'hide', s(112, -10.6)), ('c6_feet', 'hide', s(112, -7.4)), ('c6_voice', 'hide', s(112, -.8)), ('c6_bend', 'hide', s(113, -5.6)), ('c6_under', 'hide', s(113, -.6)),
 ('c7_rain', 'exch_then', s(43, -2.2)), ('c7_line', 'exch_then', w(43, 16)), ('c7_pell', 'edith', s(44, -1.5)), ('c7_light', 'exch_then', e(44, .7)), ('c7_coin', 'callers', s(46, -5.6)), ('c7_call', 'callers', s(46, -.6)), ('c7_ask', 'edith', s(48, -.5)), ('c7_forty', 'callers', s(49, -.6)), ('c7_hand', 'acts_b', e(49, .5)), ('c7_dear', 'edith', s(50, -1.6)), ('c7_boots', 'callers', s(51, -2.)),
 ('c7_under', 'hide', s(52, -1.4)), ('c7_busy', 'edith', w(52, 9)), ('c7_girl', 'edith', s(56, -1.4)), ('c7_dust', 'exch_now', e(56, .4)), ('c7_rude', 'callers', s(57, -1.3)), ('c7_plug', 'exch_then', e(58, .8)),
 ('c8_man', 'edith', s(60, -1.5)), ('c8_rings', 'pbox', w(61, 5)), ('c8_count', 'acts_b', s(114, -3.6)), ('c8_years', 'exch_then', s(65, -1.2)), ('c8_hair', 'edith', w(65, 15)), ('c8_lost', 'callers', s(66, -1.8)), ('c8_mute', 'callers', e(66, .3)), ('c8_sits', 'acts_b', s(68, -1.6)), ('c8_us', 'acts_b', s(69, -1.8)),
 ('c9_cord', 'exch_now', s(98, -13.1)), ('c9_turn', 'dialop', s(98, -8.1)), ('c9_face', 'dialop', s(98, -2.2)), ('c9_say', 'acts_b', s(71, -1.2)), ('c9_dial', 'dialop', e(71, .4)), ('c9_hear', 'acts_b', s(73, -.9)), ('c9_lean', 'dialop', e(73, .5)), ('c9_lamp', 'exch_now', s(76, -1.4)), ('c9_ends', 'pbox', w(76, 3)), ('c9_mist', 'pbox', e(77, .5)),
 ('c10_amber', 'dialop', s(79, -12.6)), ('c10_rise', 'dialop', s(79, -8.)), ('c10_tight', 'acts_b', w(79, 9)), ('c10_door', 'dialop', e(80, .5)), ('c10_woods', 'hunt', s(95, -29.3)), ('c10_run', 'dialop', s(95, -23.7)), ('c10_fall', 'hunt', s(95, -18.1)), ('c10_drag', 'chase2', s(95, -11.6)), ('c10_stride', 'gap', s(95, -7.4)), ('c10_glint', 'gap', s(95, -3.8)), ('c10_wait', 'chase2', s(95, -1.4)), ('c10_in', 'pbox', e(81, 1.)), ('c10_hand', 'dialop', s(82, -8.)), ('c10_print', 'pbox', s(82, -3.2)),
 ('c11_clues', 'clues', s(105, -.8)), ('c11_ask', 'acts_b', s(106, -2.6)), ('c11_shoe', 'dialop', e(106, .5)), ('c11_water', 'gap', s(108, -.9)), ('c11_know', 'acts_b', s(83, -.9)), ('c11_out', 'pbox', w(83, 8)), ('c11_cord', 'pwoods', e(83, .3)), ('c11_hold', 'acts_b', s(85, -.9)), ('c11_bent', 'dialop', s(86, -1.4)), ('c11_two', 'acts_b', s(87, -.9)), ('c11_hook', 'acts_b', s(90, -2.4)), ('c11_end', 'acts_b', s(91, -1.2)), ('black', 'film', e(91, 1.8)), ('c12_box', 'pbox', e(92, 2.))]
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
def title(img, t):   # over the first seconds of the road, so nobody waits in front of a black card
    k = min(1, max(0, (t - .2) / .7)) * min(1, max(0, (3.4 - t) / .6))
    if k <= 0: return img
    im = centre(img.copy(), 40, 'THE OPERATOR', (240, 226, 186), 32); im = centre(im, 82, 'NEVER HANG UP FIRST', (226, 92, 58), 16); return (img + (im.astype(float) - img) * k).round().astype(np.uint8)   # a real fade, no dots
def black(t, T): img = np.zeros((H, W, 3), np.uint8); img[:] = (4, 6, 10); return img
def mark(img, a=.5):   # the director wants the name on every video
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; f = fnt(8, font='PressStart2P-Regular.ttf'); d.text((W - 8 - round(d.textlength(MARK, f)), H - 15), MARK, fill=(250, 246, 232), font=f, stroke_width=1, stroke_fill=(5, 8, 14)); return (img * (1 - a) + np.array(im) * a).astype(np.uint8)
def frame(i):
    n, m, a, b = next(c for c in cut if c[2] <= i < c[3]); img = shot(n, m, (i - a) / FPS, (b - a) / FPS, a / FPS); img = mark(title(img, (i - a) / FPS) if n == 'c2_road' else img); return subtitle(img, i / FPS) if SUBS else img
def cues():   # subtitles: (start, end, text, who)
    o = []
    for i, (l, v) in enumerate(zip(LINES, VO)):
        if l.get('cut'): continue
        ws = l['text'].split(); c = []; k0 = 0
        for k, x in enumerate(ws):
            c.append(x)
            if x[-1] in '.?' and len(' '.join(c)) > 17 or len(' '.join(c)) > 62 and len(ws) - k > 3 or k == len(ws) - 1: o.append((T0[i] + v['words'][k0][1], T0[i] + (v['words'][k + 1][1] if k + 1 < len(ws) else v['dur'] + .2) - .02, ' '.join(c), l['fx'] if l.get('fx', '').startswith('phone') else l['who'])); c = []; k0 = k + 1
    for j, (a, b, *r) in enumerate(o): o[j] = (a, next((x / FPS for _, _, x, _ in cut if b - .3 < x / FPS < b), b), *r)   # a line that ends just after a cut leaves with the picture
    return sorted(o)
CUES = cues() if SUBS else []; INK = dict(hor=(250, 246, 232), edi=(255, 190, 170), els=(255, 206, 84), pel=(176, 190, 206), phone=(150, 222, 206), phone2=(188, 206, 255))   # one colour per voice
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
    open(f'{D}/the_operator.srt', 'w').write('\n'.join(f'{n + 1}\n{f(a)} --> {f(b)}\n{t}\n' for n, (a, b, t, _) in enumerate(cues())))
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
