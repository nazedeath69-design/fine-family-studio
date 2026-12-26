# Identity lock for Wren, the main character of every horror Short.
#   python3 lock.py            fails if any pose of his no longer matches wren_lock.json pixel for pixel
#   python3 lock.py <episode>  the same, and fails if that episode does not star the locked Wren (his sprites, his voice)
#   python3 lock.py --relock   accept an approved redesign: rewrites wren_lock.json and wren_sheet.png
import sys, os, json, glob, re, hashlib; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.join(D, '..')]
import numpy as np, wren
from engine.px import *
def look(L): return RAMP[L.m, np.clip(np.floor(np.maximum(L.s, L.e) * 8), 0, 7).astype(int)]
def poses():
    o = {f'face {n.lower()}': L for n, L in wren.sheet_faces()}; o |= {f'seated {p}': wren.seated(p) for p in ('calm', 'scared', 'look', 'up')}
    o |= {f'standing_wide {p}': wren.standing_wide(p) for p in ('alone', 'reach')}
    o['head turned'] = wren.merge(wren.q_back(), wren.q_head(), wren.q_eyes(), wren.q_brows(), wren.q_mouth(), wren.q_hat(), wren.q_body())
    for l, m in zip(wren.LID, ('shut', 'press', 'small', 'mid', 'round')): o |= {f'ask {l}': wren.merge(wren.q_eyes(l), wren.q_mouth(m)), f'glance {l}': wren.merge(wren.f_eyes(l), wren.f_mouth('press'))}
    o |= {'looking up': wren.merge(wren.q_back(), *[wren.up_q(f) for f in (wren.q_head, wren.q_eyes, wren.q_brows, wren.q_hat)], wren.q_body())} | {f'smile {n}': wren.q_smile(n) for n in (1, 2, 3)} | {'hand on bench': wren.hand_bench()}
    return o | {'standing': wren.standing(), 'back': wren.back(), 'bag': wren.bag()}
def print_of(L): return hashlib.sha1(look(L).tobytes()).hexdigest()
def drift(want, P): return [n for n in want if n not in P or print_of(P[n]) != want[n]]
def stars(ep):   # what is missing for this episode to star the locked Wren
    src = '\n'.join(re.sub(r'#.*', '', open(f).read()) for f in glob.glob(f'{ep}/*.py') if not f.endswith('cast_sheet.py')); bad = []
    if os.path.exists(f'{ep}/wren.py'): bad.append('it has its own wren.py: delete it and import cast/wren.py')
    if os.path.exists(f'{ep}/engine'): bad.append('it has its own engine folder: delete it, the shared engine/ draws him')
    if not re.search(r"\bwren\.(shot_|seated|standing|sheet_faces|f_|back|phone_)|\bcloser\([^\n]*'_?(standing|phone_|back)|\bR\.(self_|_face)\(", src): bad.append('Wren is never drawn (no wren.seated / standing / shot_... in its scripts)')
    f = f'{ep}/lines.json'
    if not os.path.exists(f) or not any(l['who'] == 'hor' for l in json.load(open(f))): bad.append("Wren never speaks (no 'hor' line in lines.json)")
    return bad
def sheet(P):
    img = np.zeros((520, 720, 3), np.uint8); img[:] = (16, 24, 38)
    def paste(n, x, y, w, h, cx, cy):
        L = P[n]; q = (slice(cy + PAD, cy + PAD + h), slice(cx + PAD, cx + PAD + w)); k = L.m[q] > 0; img[y:y + h, x:x + w][k] = look(L)[q][k]
    global W; lab = []
    for i, n in enumerate(('calm', 'uneasy', 'terrified')): paste(f'face {n}', 3 + 239 * i, 26, 236, 270, 17, 30); lab.append((121 + 239 * i, 300, n.upper()))
    for i, n in enumerate(('seated calm', 'seated scared', 'seated look', 'seated up')): paste(n, 8 + 78 * i, 372, 76, 112, 62, 252); lab.append((46 + 78 * i, 490, n.split()[1].upper()))
    paste('standing_wide alone', 322, 356, 76, 128, 80, 236); paste('standing_wide reach', 402, 356, 92, 128, 64, 236); paste('back', 500, 384, 84, 100, 8, 300); paste('standing', 600, 312, 100, 172, 85, 230)
    lab += [(360, 490, 'STANDING'), (450, 490, 'REACH'), (542, 490, 'BACK'), (650, 490, 'FULL')]; o = img
    for x, y, t in lab + [(360, 6, 'WREN  -  LOCKED')]: o = label(o, round(x - ImageDraw.Draw(Image.new('L', (4, 4))).textlength(t, fnt(8, True)) / 2), y, t, (236, 220, 178), 8, True)
    save(o, f'{D}/wren_sheet.png', 3)
if __name__ == '__main__':
    P = poses(); J = f'{D}/wren_lock.json'; a = sys.argv[1:]
    if a == ['--relock']: json.dump({n: print_of(L) for n, L in P.items()}, open(J, 'w'), indent=1); sheet(P); print('locked', len(P), 'poses'); sys.exit()
    want = json.load(open(J)); bad = [f'{n}: no longer looks like the locked Wren' for n in drift(want, P)] + (stars(a[0]) if a else [])
    P['seated calm'].put(P['seated calm'].rect(100, 270, 1, 1), 'eye', .9); assert 'seated calm' in drift(want, P)   # self-check: one changed pixel is caught
    print('\n'.join(['WREN DRIFTED:'] + bad) if bad else f'Wren is locked: {len(want)} poses match' + (f', and he stars in {os.path.basename(os.path.abspath(a[0]))}' if a else '')); sys.exit(bool(bad))
