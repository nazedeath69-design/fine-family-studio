# Vertical 9:16 Shorts cut (master-prompt Phase 6). Usage, in the render folder after `NOCAP=1 DIR=framesv node cap.js`:
#   python3 -I short.py short.json        -> vout/fNNNNN.jpg, short_map.json, short_cuts.json (seams for the encode + audio)
# short.json: {"title": "...", "hook": {"from": s, "to": s, "text": ["LINE 1", "LINE 2"], "focus": ["ins","vil"]},
#              "segments": [[from_s, to_s], ...], "xfade": "pixelize"|null, "xf": 0.4}
# The 540x540 crop follows the SPEAKER: fitted to the speaker's whole on-screen range over the line, re-chosen only at a
# line start and only when the speaker would leave the frame; any reframe moves >= 120 px so it reads as a new shot.
import json, sys, os, textwrap
from PIL import Image, ImageDraw, ImageFont
C = json.load(open(sys.argv[1])); D = json.load(open('framesv.map.json'))
M, POS, LINES = D['map'], D['pos'], D['lines']
ALIAS = {'mina': 'min'}
COL = {'ins':'#9fb0ff','min':'#7fd6a0','pip':'#ffd166','gra':'#d0b08a','dot':'#7fa3d6','bri':'#ffa04a','vil':'#ff5a72','tou':'#5fe0e0','gua':'#c0c6d8','che':'#ffffff'}
NM = {'ins':'INSPECTOR FINE','min':'MINA','pip':'PIP','gra':'GRAMPS OTTO','dot':'DOT','bri':'BRICK','vil':'WARDEN TOCK','tou':'TOURIST','gua':'GUARD','che':'CHEF'}
CW, MARGIN, MINMOVE = 540, 70, 120
def frames(a, b): return [i for i, (vt, s) in enumerate(M) if a <= s <= b]
def line_at(s): return next((l for l in LINES if l[0] <= s <= l[1]), None)
def xs(ids, idx): return [POS[i][w] for i in idx for w in ids if w in POS[i]]
def fit(xv, cur=None):
    """crop x that keeps every x in xv inside the margins; None if they do not fit."""
    lo, hi = min(xv), max(xv)
    if hi - lo > CW - 2 * MARGIN: return None
    if cur is not None and cur + MARGIN <= lo and hi <= cur + CW - MARGIN: return cur      # already in frame: hold
    want = max(0, min(960 - CW, round((lo + hi) / 2 - CW / 2)))
    if cur is not None and 0 < abs(want - cur) < MINMOVE:                                    # no small reframes (jump cut)
        want = max(0, min(960 - CW, cur + (MINMOVE if want > cur else -MINMOVE)))
        if not (want + MARGIN <= lo and hi <= want + CW - MARGIN): want = max(0, min(960 - CW, round((lo + hi) / 2 - CW / 2)))
    return want
SCENES = D.get('scenes', [])
def scene_of(s): return sum(1 for t in SCENES if s >= t)
def crops(idx, focus):
    """crop x per frame of one segment. Reframe only at a line start or a page scene cut (both read as cuts)."""
    out, cur, warn = [], None, []
    lines = [l for l in LINES if any(l[0] <= M[i][1] <= l[1] for i in idx)]
    for n_, i in enumerate(idx):
        s = M[i][1]; L = line_at(s) or (lines[0] if cur is None and lines else None)
        new_line = L is not None and (cur is None or line_at(M[idx[n_ - 1]][1]) is not L)
        new_scene = n_ > 0 and scene_of(s) != scene_of(M[idx[n_ - 1]][1])
        if new_line or new_scene or cur is None:
            if new_scene: cur = None  # the page cut is a real cut: frame afresh
            sc = scene_of(s)
            if L:
                who = ALIAS.get(L[2], L[2]); li = [j for j in idx if L[0] <= M[j][1] <= L[1] and scene_of(M[j][1]) == sc]
                c = fit(xs([who], li) or [480], cur)
                if c is None: warn.append(f'{who} moves too far during "{L[3]}"'); c = fit(xs([who], li[:1]) or [480], cur)
            else:
                si = [j for j in idx if scene_of(M[j][1]) == sc]; c = fit(xs(focus, si[:30]) or [480], cur) or 210
            cur = c
        out.append(cur)
    # cutting-rhythm: cut in the silence, not on the word. A reframe at a line start moves back into the pause
    # before the line (up to 6 frames = 0.2 s), never into the previous line and never across a page scene cut.
    for k in range(1, len(out)):
        if out[k] == out[k - 1]: continue
        s = M[idx[k]][1]; L = line_at(s)
        if not (L and abs(s - L[0]) < .05) or scene_of(s) != scene_of(M[idx[k - 1]][1]): continue
        j = k
        while j > 0 and k - j < 6 and not line_at(M[idx[j - 1]][1]) and scene_of(M[idx[j - 1]][1]) == scene_of(s): j -= 1
        for q in range(j, k): out[q] = out[k]
    return out, warn
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', n)
fBig, fCap, fName, fTitle = F(70), F(60), F(38), F(40)
def text(d, xy, t, f, fill): d.text(xy, t, font=f, fill=fill, anchor='mm', stroke_width=max(3, f.size // 10), stroke_fill='#000')
H = C['hook']; segs = [(H['from'], H['to'], 'hook')] + [(a, b, '') for a, b in C['segments']]
os.makedirs('vout', exist_ok=True)
for f in os.listdir('vout'): os.remove('vout/' + f)
out, n, seams, warns, xf = [], 0, [], [], (C.get('xf', 0.4) if C.get('xfade') else 0)
for k, (a, b, tag) in enumerate(segs):
    idx = frames(a, b); assert idx, (a, b)
    cx, w = crops(idx, H.get('focus', ['ins'])) if tag != 'hook' else ([fit(xs(H.get('focus', ['ins']), idx)) or 210] * len(idx), [])
    warns += w; seams.append(n)
    for i, c in zip(idx, cx):
        s = M[i][1]
        im = Image.new('RGB', (1080, 1920), '#0a0c16')
        im.paste(Image.open(f'framesv/f{i:05d}.jpg').crop((c, 0, c + CW, 540)).resize((1080, 1080), Image.NEAREST), (0, 300))
        d = ImageDraw.Draw(im)
        if tag == 'hook':
            for j, t in enumerate(H['text'][:2]): text(d, (540, 170 + 85 * j), t, fBig, '#ffffff' if j == 0 else '#ffd166')
        else:
            text(d, (540, 215), C['title'], fTitle, '#ffd166')
            L = line_at(s)
            if L:
                who = ALIAS.get(L[2], L[2]); text(d, (540, 1420), NM.get(who, who.upper()), fName, COL.get(who, '#fff'))
                for j, ln in enumerate(textwrap.wrap(L[3], 22)[:2]): text(d, (540, 1490 + j * 72), ln, fCap, '#ffffff')
        im.save(f'vout/f{n:05d}.jpg', quality=92)
        out.append([n / 30 - (0 if k == 0 else xf), M[i][0], s, c]); n += 1
json.dump(out, open('short_map.json', 'w'))  # [short time, original video time, sim time, crop x]
json.dump({'seams': seams[1:], 'hook_frames': seams[1], 'xfade': C.get('xfade'), 'xf': xf, 'frames': n}, open('short_cuts.json', 'w'))
for w in warns: print('WARN', w)
assert n > 300, n
print('frames', n, 'dur', round(n / 30 - xf, 2), 'reframes', sum(1 for j in range(1, n) if out[j][3] != out[j - 1][3]) - len(segs) + 1)
