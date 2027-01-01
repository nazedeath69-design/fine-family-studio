# The trailer Short (upright, 1080x1920): finished shots of the film drawn again for a phone, not cut out of the wide picture. python3 trailer_short.py check | still T out.png | sheet out.png | part k out.mp4 [n] | mix out.wav
import sys, os, re, json, inspect, subprocess, numpy as np, skia
from PIL import Image
import anime as AN, names as NA, brand as BR, opening_anime as OA, part2_anime as P2, team as TM
from anime import C4
W, H, FPS = 1080, 1920, 24; D_ = os.path.dirname(os.path.abspath(__file__)); BR.W_, BR.H_ = W, H; AN.surface = lambda w=W, h=H: skia.Surface(w, h); K0 = H / 1080
LINE = json.load(open(f'{D_}/lines.json')); DUR = json.load(open(os.environ.get('DUR') or f'{D_}/voice/dur.json')); GUESS = {32: 3.0, 33: 1.2, 34: 3.0, 35: 4.6}; WORD = json.load(open(f'{D_}/voice/word.json')); KN = WORD[35] + .17; d_ = lambda i: DUR[i] if i < len(DUR) else GUESS[i]
V_ = [K0, 960., 540.]; at = lambda x, y: ((x - V_[1]) * V_[0] + W / 2, (y - V_[2]) * V_[0] + H / 2)
def VS(): S = skia.Surface(W, H); c = S.getCanvas(); c.translate(W / 2, H / 2); c.scale(V_[0], V_[0]); c.translate(-V_[1], -V_[2]); return S
def upright(f):   # the same function, on a tall picture: only its canvas, the bleeding light and the dark corners change
    s = inspect.getsource(f)
    for a, b in (('S = AN.surface()', 'S = VS()'), ('; c.resetMatrix()', ''), ('c.drawImage(im, 0, 0, ', 'c.resetMatrix(); c.drawImage(im, 0, 0, '), ('MakeRadial((960, 540)', 'MakeRadial((540, 960)')): assert b == '' or a in s, a; s = s.replace(a, b)
    g = f.__globals__; g['VS'] = VS; exec(s, g); return g[f.__name__]
OA.shot, TM.anime_ = upright(OA.shot), upright(TM.anime_); hit_ = BR.hit; BR.hit = lambda o, k, age, x, y, *a, **q: hit_(o, k, age, *at(x, y), *a, **q)
text = OA.text; mute = lambda *a, **k: 0
# ---- the cut: length, where from, shot, second in the shot, speed, centre x from -> to, zoom from -> to (1 = the whole height)
SH = {n: (OA.DRAW[n], s[0]) for n, s in zip(OA.SHOT, OA.O.SHOTS)}; SH.update({s[0]: (s[2], s[1]) for s in P2.SHOTS2 if s[0] not in SH})
_s = inspect.getsource(OA.smile); _a = "'aldric', 0, 10 - 6 * u, 1 + .05 * u"; assert _a in _s; _e = dict(OA.__dict__); exec(_s.replace(_a, "'aldric', 0, -24 - 6 * u, 1.07 + .05 * u"), _e); SH['smile'] = (_e['smile'], SH['smile'][1])   # his face sits higher here, so that the words fit under his chin
g = lambda i, x=0.: d_(i) + x
CUT = [('smile', 1.45, .0, .78, (960, 960), (1.02, 1.10)), ('closing', 1.7, .05, 1., (930, 960), (1., 1.)), ('m999', g(0, .35) - 3.15, 0., 1.65, (960, 960), (1., 1.)),
       ('lid', g(1, .55), .75, 1., (890, 900), (1., 1.04)), ('kick0', 1.0, .85, 1., (780, 1000), (1., 1.)), ('duel', 1.5, .45, 1., (930, 930), (1., 1.)), ('wrong', 1.3, 1.1, 1., (740, 860), (1., 1.)),
       ('launch', 1.7, .55, 1., (900, 1050), (1., 1.)), ('cheer', g(32, .25) - 1.7, .1, .85, (1000, 1000), (1., 1.04)), ('sweep', g(33, .85), .35, 1., (640, 640), (1., 1.12)),
       ('seal', 1.0, .2, 1., (960, 960), (1., 1.)), ('turn', 1.75, .1, 1., (960, 960), (1., 1.)), ('stance', g(34, .5) - 2.75, .2, 1., (900, 900), (1.05, 1.15)),
       ('gaze', 1.0, .1, 1., (960, 960), (1., 1.08)), ('drive', .55, .18, 1., (900, 1050), (1., 1.)), ('lens', .32, 0., 1., (960, 960), (1., 1.)), ('core', .55, .03, 1., (1100, 1100), (1., 1.)), ('burst', 1.9, 0., 1., (1000, 900), (1., 1.)),
       ('knock', KN, .75, 2.0 / KN, (930, 930), (1., 1.12)), ('card', g(35, .55) - KN - .25, 0., 1., (960, 960), (1., 1.)), ('eyes', .5, .76, .64, (960, 960), (1., 1.06))]   # the last picture: his eyes open, and the Short starts again with the friend
T0 = np.cumsum([0] + [c[1] for c in CUT]); LEN = float(T0[-1]); at_ = lambda n: float(T0[[c[0] for c in CUT].index(n)])
SAY = [(.12, 0), (at_('lid') + .15, 1), (at_('launch') + .15, 32), (at_('sweep') + .45, 33), (at_('seal') + .2, 34), (at_('gaze') + .1, 14), (at_('knock') + .25, 35)]
def card(T, q):   # his name for it, and where to find it
    S = AN.surface(); c = S.getCanvas(); c.clear(C4((9, 7, 20))); a = min(1, q / .12); k = 1 + .35 * np.exp(-q * 14); from places import FX, rad, big, gather, bokeh
    c.save(); c.translate(540, 760); c.scale(1.5, 1.5); c.translate(-960, -536)
    with big(c) as p: rad(c, 240, 134, 300, ('2a1a38', '120c22', '09071a'), [0, .5, 1]); FX.mcircle(p, 'lock', 240, 134, 78, T, 1, 1., .55 * a); gather(p, 240, 134, T, .3, 220, ((255, 200, 90), (255, 226, 150), (255, 160, 60)))
    c.restore(); c.save(); c.translate(540, 760); c.scale(k, k); c.translate(-540, -760); text(c, 'SEALED FOR', 'CinzelDecorative-Black.ttf', 84, 540, 640, (250, 240, 214), lw=14, a=a, track=6); text(c, '1,000 YEARS', 'CinzelDecorative-Black.ttf', 128, 540, 790, lw=20, line=(50, 14, 20), grad_=((255, 250, 210), (232, 142, 44)), a=a); c.restore(); BR.stamp(c, 540, 930, 60, q - .3)
    b = min(1, max(0, q - .25) / .12); k = 1 + .25 * np.exp(-max(0, q - .25) * 14); text(c, 'FULL VIDEO ON YOUTUBE', 'AlegreyaSans-ExtraBold.ttf', 62, 540, 1230, (222, 214, 200), lw=10, a=b, track=4); c.save(); c.translate(540, 1350); c.scale(k, k); c.translate(-540, -1350); text(c, 'PixelLifeBits', 'AlegreyaSans-ExtraBold.ttf', 160, 540, 1390, lw=20, line=(50, 14, 20), grad_=((255, 250, 210), (232, 142, 44)), a=b); c.restore()   # the channel, spelled as on YouTube
    return BR.print_(np.asarray(S.toarray())[..., 2::-1].copy())
def raw(T):
    i = min(len(CUT) - 1, int(np.searchsorted(T0, T + 1e-6, 'right') - 1)); n, l, q0, r, cx, z = CUT[i]; q = T - T0[i]; u = np.clip(q / l, 0, 1); u = u * u * (3 - 2 * u); V_[:] = K0 * (z[0] + (z[1] - z[0]) * u), cx[0] + (cx[1] - cx[0]) * u, 540.
    if n == 'card': return card(T, q)
    if n == 'launch': return TM.anime_(TM.at_('launch') + q0 + q * r)
    f, L = SH[n]; t = min(q0 + q * r, L - .01); OA.text = P2.text = mute; base = OA.st(n) if n in OA.DRAW else P2.st2(n)
    try: return OA.shot(f, t, L, base + t, base + t, i)
    finally: OA.text = P2.text = text
def words(o, T):
    for t, j in SAY:
        if j != 14 and T < at_('card') and t <= T < t + d_(j) + .25:
            P = LINE[j]['text'].split('|'); m = np.cumsum([len(p) for p in P]) / sum(map(len, P)); s = P[int(np.searchsorted(m, min(.999, (T - t) / d_(j))))].strip(); S = AN.surface(); c = S.getCanvas(); c.drawImage(BR._im(o), 0, 0); f = skia.Font(P2.OA.F_('AlegreyaSans-ExtraBold.ttf') if hasattr(OA, 'F_') else __import__('places').F_('AlegreyaSans-ExtraBold.ttf'), 82); R, l = [], ''
            for w in s.split():
                if l and f.measureText(l + ' ' + w) > 730: R.append(l); l = w
                else: l = (l + ' ' + w).strip()
            R.append(l); [text(c, r, 'AlegreyaSans-ExtraBold.ttf', 82, 540, (1450 if T < at_('closing') else 1330) + 92 * k, (255, 255, 255), (8, 8, 22), 18) for k, r in enumerate(R)]; o = np.asarray(S.toarray())[..., 2::-1].copy()
    q = T - at_('gaze') - .1
    return NA.light(o, 'FIRST STAR', q, 1.0, NA.art('FIRST STAR', q, 1.0, W, H, ['FIRST', 'STAR'], 540, 1500, 370, -8.)) if 0 <= q < 1.0 else o
final = lambda T: words(raw(T), T)
def check():
    bad = [(n, 'plays past the end of its shot') for n, l, q0, r, *_ in CUT if n in SH and q0 + l * r > SH[n][1] + .15] + [(n, 'too short') for n, l, *_ in CUT if l < .2] + [(a, b, 'voices overlap') for (t, a), (v, b) in zip(SAY, SAY[1:]) if t + d_(a) > v]
    25 <= LEN <= 35 or bad.append(('length', LEN)); print('FAULTS' if bad else 'ok', round(LEN, 2), 's', *bad, sep='\n'); return bool(bad)
def part(k, fn, n=4): s = inspect.getsource(OA.part); assert '1920x1080' in s; e = dict(OA.__dict__, LEN=LEN, final=final); exec(s.replace('1920x1080', '1080x1920'), e); e['part'](k, fn, n)
if __name__ == '__main__':
    k, A_ = sys.argv[1], sys.argv[2:]
    if k == 'check': sys.exit(check())
    if k == 'still': Image.fromarray(final(float(A_[0]))).save(A_[1])
    if k == 'sheet':   # two pictures of every cut (or of the cuts numbered)
        I = [int(x) for x in A_[1:]] or range(len(CUT)); P = [T0[i] + CUT[i][1] * u for i in I for u in (.2, .8)]; o = Image.new('RGB', (270 * 8, 480 * -(-len(P) // 8)))
        for j, t in enumerate(P): o.paste(Image.fromarray(final(float(t))).resize((270, 480), Image.LANCZOS), (270 * (j % 8), 480 * (j // 8)))
        o.save(A_[0])
    if k == 'part': part(int(A_[0]), A_[1], int(A_[2]) if len(A_) > 2 else 4)
    if k == 'mix': import trailer_score; trailer_score.mix(A_[0], sys.modules['__main__'])
