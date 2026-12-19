#!/usr/bin/env python3
"""make_srt.py cues.json out.srt [--ass out.ass]: subtitles from the dialogue (DLG) cues, timed to each voice file.

Style (Netflix Timed Text Style Guide, BBC Subtitle Guidelines):
- at most 2 lines of 42 characters; breaks at punctuation or before a conjunction/preposition, balanced and bottom-heavy
- a long speech becomes several subtitles at sentence ends, each timed by its share of the characters
- on screen at least 5/6 s, longer when the reading speed would pass 17 characters/s and there is room; never overlapping,
  2 frames (0.083 s) apart
- a quick exchange (a short line answered within 0.3 s) is one subtitle with a dash per speaker
- story sounds a cue tags with cc='[...]' get a sound caption when no line is on screen
--ass also writes an ASS file for burned-in review copies: one colour per main character (BBC colour coding), soft box."""
import json, os, re, subprocess, sys
args = sys.argv[1:]; ass_out = None
if '--ass' in args: i = args.index('--ass'); ass_out = args[i + 1]; del args[i:i + 2]
cues_path, out = args
root = os.path.dirname(os.path.abspath(cues_path))
dur = lambda f: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
MAXC, CPS, MIND, GAP = 42, 17, 5 / 6, 2 / 30

def wrap(text):
    """one or two lines; prefer a break after punctuation, else before a small word, nearest the middle, bottom line longer"""
    if len(text) <= MAXC: return [text]
    w = text.split(' '); best = None
    for i in range(1, len(w)):
        a, b = ' '.join(w[:i]), ' '.join(w[i:])
        if len(a) > MAXC or len(b) > MAXC: continue
        cost = abs(len(a) - len(b)) + (0 if re.search(r'[.,;:!?—…]$', a) else 12 if w[i].lower() in
               {'and', 'but', 'or', 'so', 'to', 'of', 'in', 'on', 'at', 'for', 'with', 'the', 'a', 'that', 'if', 'when'} else 24) + (4 if len(a) > len(b) else 0)
        if best is None or cost < best[0]: best = (cost, [a, b])
    return best[1] if best else None

def chunks(text):
    """split a speech into subtitle-sized pieces at sentence ends (then at commas) so each fits 2 x 42"""
    if wrap(text): return [text]
    sent = re.split(r'(?<=[.!?…])\s+', text); out, cur = [], ''
    for s in sent:
        if cur and not wrap(cur + ' ' + s): out.append(cur); cur = s
        else: cur = (cur + ' ' + s).strip()
    out.append(cur)
    res = []
    for c in out:
        if wrap(c): res.append(c); continue
        parts = re.split(r'(?<=[,:;])\s+', c); cur = ''
        for p in parts:
            if cur and not wrap(cur + ' ' + p): res.append(cur); cur = p
            else: cur = (cur + ' ' + p).strip()
        res.append(cur)
    fin = []
    for c in res:   # last resort: halve at the word nearest the middle until it fits
        todo = [c]
        while todo:
            c = todo.pop(0)
            if wrap(c): fin.append(c); continue
            w = c.split(' '); k = min(range(1, len(w)), key=lambda i: abs(len(' '.join(w[:i])) - len(c) / 2))
            todo[:0] = [' '.join(w[:k]), ' '.join(w[k:])]
    k = 0
    while k + 1 < len(fin):   # rejoin neighbours that fit together (no orphan fragments)
        if wrap(fin[k] + ' ' + fin[k + 1]) and min(len(fin[k]), len(fin[k + 1])) < 30: fin[k:k + 2] = [fin[k] + ' ' + fin[k + 1]]
        else: k += 1
    return fin

L = sorted((c for c in json.load(open(cues_path))['cues'] if c['layer'] == 'DLG' and not c.get('mute')), key=lambda c: c['t'])
ev = []   # [start, natural end, text, speaker]
for c in L:
    who, text = c['desc'].split(': ', 1); a = c['t']; d = dur(os.path.join(root, c['snd']))
    parts = chunks(text); n = sum(len(p) for p in parts); t = a
    for p in parts:
        e = t + d * len(p) / n; ev.append([t, e + (.3 if p is parts[-1] else 0), p, who]); t = e
# quick exchanges -> one two-speaker subtitle
i, M = 0, []
while i < len(ev):
    x = ev[i]
    if i + 1 < len(ev):
        y = ev[i + 1]
        if y[3] != x[3] and len(x[2]) <= MAXC - 2 and len(y[2]) <= MAXC - 2 and y[0] - x[1] < .3 and x[1] - x[0] < 1.4:
            M.append([x[0], y[1], f'- {x[2]}\n- {y[2]}', x[3] + '+' + y[3]]); i += 2; continue
    M.append(x); i += 1
# timing: minimum duration and reading speed, without overlap
for j, x in enumerate(M):
    nxt = M[j + 1][0] - GAP if j + 1 < len(M) else 1e9
    want = max(x[1], x[0] + MIND, x[0] + len(x[2].replace('\n', ' ')) / CPS)
    x[1] = min(want, nxt)
    if x[1] - x[0] < MIND and j + 1 < len(M):   # still too short: start the next one a touch later if it has room
        nx = M[j + 1]; push = min(MIND - (x[1] - x[0]), max(0, nx[1] - nx[0] - MIND)); nx[0] += push; x[1] += push
# sound captions in the gaps
for c in json.load(open(cues_path))['cues']:
    if not c.get('cc'): continue
    a, b = c['t'], c['t'] + 1.6
    if all(b + GAP <= x[0] or a >= x[1] + GAP for x in M): M.append([a, b, c['cc'], 'cc'])
M.sort(key=lambda x: x[0])
for x in M:
    if '\n' not in x[2]: x[2] = '\n'.join(wrap(x[2]))
assert all(x[0] < x[1] for x in M) and all(M[k][1] <= M[k + 1][0] + 1e-6 for k in range(len(M) - 1)), 'overlap'
assert all(len(l) <= MAXC for x in M for l in x[2].split('\n')) and all(x[2].count('\n') <= 1 for x in M), 'too long'
ts = lambda t: '%02d:%02d:%02d,%03d' % (t // 3600, t % 3600 // 60, t % 60, round(t % 1 * 1000) % 1000)
open(out, 'w').write(''.join(f'{i + 1}\n{ts(a)} --> {ts(b)}\n{t}\n\n' for i, (a, b, t, w) in enumerate(M)))
fast = sum(len(x[2].replace('\n', ' ')) / (x[1] - x[0]) > 20 for x in M if x[3] != 'cc')
print(len(M), 'subtitles ->', out, f'({sum(x[3] == "cc" for x in M)} sound captions, {sum("+" in x[3] for x in M)} two-speaker, {fast} over 20 cps)')
if ass_out:
    # BBC-style colour per speaker (BGR in ASS): white, yellow, cyan, green first, then the friends and the villain
    COL = {'Fine': 'FFFFFF', 'Pip': '00FFFF', 'Mina': 'FFFF00', 'Gramps': '00FF00', 'Young Gramps': '00FF00', 'Dot': 'C8A0FF',
           'Brick': '60B4FF', 'Krell': '6E6EFF', 'cc': 'D0D0D0'}
    at = lambda t: '%d:%02d:%02d.%02d' % (t // 3600, t % 3600 // 60, t % 60, round(t % 1 * 100) % 100)
    def body(x):
        ws = x[3].split('+'); ls = x[2].split('\n')
        if len(ws) == 2: return '\\N'.join('{\\c&H%s&}%s' % (COL.get(w, 'FFFFFF'), l) for w, l in zip(ws, ls))
        s = '\\N'.join(ls); return ('{\\i1}' if x[3] == 'cc' else '') + '{\\c&H%s&}' % COL.get(x[3], 'FFFFFF') + s
    hdr = ('[Script Info]\nScriptType: v4.00+\nPlayResX: 1280\nPlayResY: 720\nWrapStyle: 2\n\n[V4+ Styles]\n'
           'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, '
           'ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n'
           'Style: Default,DejaVu Sans,34,&H00FFFFFF,&H00FFFFFF,&H60000000,&H60000000,1,0,0,0,100,100,0,0,3,3,0,2,80,80,40,1\n\n'
           '[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n')
    open(ass_out, 'w').write(hdr + ''.join(f'Dialogue: 0,{at(a)},{at(b)},Default,,0,0,0,,{body([a, b, t, w])}\n' for a, b, t, w in M))
    print('ASS ->', ass_out)
