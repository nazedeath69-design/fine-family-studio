# The trailer Short of film 2 (upright, 1080x1920): finished shots drawn again for a phone, as in sealed_1000/trailer_short.py, no blood bursts.   python3 trailer9.py check | still T out.png | sheet out.png | part k out.mp4 [n] | mix out.wav
import sys, os, inspect, numpy as np, skia
from PIL import Image
D9 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D9)
import part1, gore9; gore9.dress = lambda *a, **k: None   # a Short with blood can get an age limit: the film has it, its trailer does not
import part2, part3b, part4, part5, part7
from part1 import AN, OA, NM, PL, C4, hx, rad, big, bell, ease, lerp
import brand as BR
W, H, FPS = 1080, 1920, 24; BR.W_, BR.H_ = W, H; AN.surface = lambda w=W, h=H: skia.Surface(w, h); K0 = H / 1080; V_ = [K0, 960., 540.]; at = lambda x, y: ((x - V_[1]) * V_[0] + W / 2, (y - V_[2]) * V_[0] + H / 2)
def VS(): S = skia.Surface(W, H); c = S.getCanvas(); c.translate(W / 2, H / 2); c.scale(V_[0], V_[0]); c.translate(-V_[1], -V_[2]); return S
def upright(f):   # only its canvas, the bleeding light and the dark corners change
    s = inspect.getsource(f)
    for a, b in (('S = AN.surface()', 'S = VS()'), ('; c.resetMatrix()', ''), ('c.drawImage(im, 0, 0, ', 'c.resetMatrix(); c.drawImage(im, 0, 0, '), ('MakeRadial((960, 540)', 'MakeRadial((540, 960)')): assert b == '' or a in s, a; s = s.replace(a, b)
    g = f.__globals__; g['VS'] = VS; exec(s, g); return g[f.__name__]
OA.shot = upright(OA.shot); hit_ = BR.hit; BR.hit = lambda o, k, age, x, y, *a, **q: hit_(o, k, age, *at(x, y), *a, **q); put_ = NM.put
# ---- the lines: file, the words as they stand on the screen, the pieces of the recording that are used
DR = lambda n, i: part1.json.load(open(f'{D9}/voice{n}/dur.json'))[i]
L9 = {'first': ('', 0, 'So, this is the|first time I died.'), 'up': ('', 4, 'Up you get,|sixty-four!', 0., 1.72), 'try': ('', 4, 'Try not to die.', 3.50, 4.83), 'why': ('2', 3, 'Why me?'), 'nobody': ('3b', 0, 'I was nobody.|So I went looking|for everyone better than me.'),
      'met': ('3b', 2, 'Have we met?'), 'eleven': ('3b', 3, 'Eleven times.'), 'almost': ('4', 4, "You're almost ready.", 2.45, 4.60), 'what': ('4', 5, 'Ready for what?')}
WHO = {'up': 'elin', 'try': 'elin', 'met': 'ember', 'almost': 'corvin'}; L9 = {k: v if len(v) > 3 else (*v, 0., DR(*v[:2])) for k, v in L9.items()}; d_ = lambda k: L9[k][4] - L9[k][3]
# ---- the cut: length, second in the shot, speed, centre x from -> to, zoom from -> to, centre y; whip = (from, to) second of a fast turn of the camera
SH = {}
for n, m in (('', part1), ('2', part2), ('3b', part3b), ('4', part4), ('5', part5), ('7', part7)):
    S, T = (m.S9, m.T09) if n == '' else (m.S2, m.T2) if n == '2' else (getattr(m, f'R{n.upper()}').S, getattr(m, f'R{n.upper()}').T)
    for i, s in enumerate(S): SH.setdefault(s[0], (s[2], float(T[i + 1] - T[i]), float(T[i])))
_s = inspect.getsource(part1.look); _a = 'aim(4, 88, 5.0 +'; assert _a in _s and ', 158)' in _s; _e = dict(part1.__dict__); exec(_s.replace(_a, 'aim(4, 88, 4.3 +').replace(', 158)', ', 118)'), _e); SH['look'] = (_e['look'], *SH['look'][1:])   # his face higher, so that the words fit under his chin
B = part3b.B; BN, SL = part1.BN, part1.SL; I = (1., 1.)
CUT = [('down', .75, .45, 1., (860, 900), (1., 1.06)), ('look', 2.3, .0, 1., (913, 913), (1., 1.08)), ('lifts', .80, SL - .22, 1., (1230, 1400), I), ('#1', .85),
       ('boots', 1.95, .35, 1., (1490, 320), (1.25, 1.25), 640, (.25, .55)), ('boots', 1.45, 3.98, 1., (1490, 1490), (1.3, 1.4), 600), ('#12', .55),
       ('inside', .95, .55, 1., (960, 960), (1., 1.1)), ('points', 1.05, .15, 1., (330, 1330), I, 540, (.3, .6)), ('asks', 1.68, .5, 1., (420, 420), (1.1, 1.2), 560),
       ('ram1', 2 * B, B, 1., (1000, 1180), I), ('mag3', 2 * B, .8 * B, 1., (760, 780), I), ('tow1', 2 * B, B, 1., (720, 940), I), ('emb1', 2 * B, B, 1., (420, 1230), I, 540, (.12, .42)), ('gar2', 2 * B, .5 * B, 1., (940, 940), I),
       ('met8', 1.5, 0., 1., (700, 700), (1., 1.06)), ('eleven8', 1.5, .05, 1., (960, 960), (1., 1.06)), ('#600', .5),
       ('press2', .95, 1.7, 1., (800, 700), I), ('bench', .85, 1.9, 1., (680, 600), I), ('runs', .85, .75, 1.25, (860, 1000), I), ('apex', 1.15, .25, .9, (1550, 1550), (1., 1.06)), ('answer', .85, .24, 1., (730, 760), I), ('splits', 2.35, .25, .42, (990, 990), (1., 1.12)),
       ('readyw', 1.35, .05, 1., (1110, 1110), (1., 1.1)), ('over5', 1.1, .55, 1.2, (1170, 1170), (1., 1.15)), ('swords5', .85, .5, 1., (940, 940), (1., 1.05)), ('#999', .95), ('four7', .85, .85, 1., (780, 820), I), ('card', 2.75), ('wake', .5, .56, 1., (1000, 1000), (1., 1.05))]   # he wakes, and the Short starts again with the sword
NMS = [c[0] for c in CUT]; T0 = np.cumsum([0] + [c[1] for c in CUT]); LEN = float(T0[-1]); at_ = lambda n, k=0: float(T0[[i for i, x in enumerate(NMS) if x == n][k]])
SAY = [(.12, 'first'), (at_('boots') + .20, 'up'), (at_('boots', 1) + .02, 'try'), (at_('asks') + .02, 'why'), (at_('ram1') + .06, 'nobody'), (at_('met8') + .12, 'met'), (at_('eleven8') + .10, 'eleven'), (at_('splits') + .15, 'almost'), (at_('readyw') + .05, 'what')]
def fire(c, rows):   # letters of fire: (key, text, second, x, y, size)
    for k, s, q, x, y, z in rows:
        if q > 0: NM.KIND[k], NM.PLACE[k] = 'sun', {}; NM.NOW[0] = NM.art(k, q, 9., W, H, [s], x, y, z, -5.); put_(c)
    NM.NOW[0] = None
def dark(T, q, y, k, cr):   # the bell in the dark, on a tall picture
    S = AN.surface(); c = S.getCanvas(); c.clear(C4((9, 5, 16))); j = 26 * np.exp(-9 * q) * np.sin(q * 70); c.translate(0, j); c.save(); c.translate(540, 760); c.scale(1.9, 1.9); c.translate(-540, -540); c.save(); c.scale(4, 4); rad(c, 135, 135, 300, ('6a3430', '2c1428', '0a0612'), [0, .5, 1.]); c.restore(); c.restore()
    c.save(); c.scale(.5, .5)   # big() draws four units to one
    with big(c) as p: p.glow(270, y + 110, 330, (255, 180, 90), .5 * np.exp(-q * 2.2)); [p.c.drawCircle(270., y + 110., float(90 + 760 * (q - .12 * i)), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=float(7 * np.exp(-3 * q)), Color=C4((255, 214, 130), .7 * np.exp(-2.6 * q)))) for i in range(4) if q > .12 * i]; bell(p, 250, y, k, part1.swing(q), cr, T, np.exp(-2.4 * q)); PL.bokeh(p, T, 0, (255, 200, 120), 24, .6)
    c.restore(); return S, c
def ring(n, T, q):
    S, c = dark(T, q, 120, 4.1, .08 + .0009 * n if n > 1 else 0); fire(c, [(f'#{n}', str(n), q + .06, 560, 1290, (620, 620, 520, 430)[len(str(n))])]); q < .1 and c.drawColor(C4((255, 255, 250), .9 - 9 * q), skia.BlendMode.kPlus); return BR.print_(np.asarray(S.toarray())[..., 2::-1].copy())
def card(T, q):   # the film's name, and where to find it
    S, c = dark(T, q, 34, 1.9, .08 + .7 * ease(q / .8)); fire(c, [('#c1', 'I DIED', q + .06, 540, 655, 170), ('#c2', '999', q - .15, 540, 1010, 290), ('#c3', 'TIMES', q - .30, 540, 1325, 165)])
    b = min(1, max(0, q - .5) / .12); k = 1 + .25 * np.exp(-max(0, q - .5) * 14); OA.text(c, 'FULL VIDEO ON YOUTUBE', 'AlegreyaSans-ExtraBold.ttf', 62, 540, 1500, (222, 214, 200), lw=10, a=b, track=4); c.save(); c.translate(540, 1610); c.scale(k, k); c.translate(-540, -1610); OA.text(c, 'PixelLifeBits', 'AlegreyaSans-ExtraBold.ttf', 160, 540, 1650, lw=20, line=(50, 14, 20), grad_=((255, 250, 210), (232, 142, 44)), a=b); c.restore(); return BR.print_(np.asarray(S.toarray())[..., 2::-1].copy())
def raw(T):
    i = min(len(CUT) - 1, int(np.searchsorted(T0, T + 1e-6, 'right') - 1)); n, l, *X = CUT[i]; q = T - T0[i]; NM.NOW[0] = None
    if n == 'card': return card(T, q)
    if n[0] == '#': return ring(int(n[1:]), T, q)
    q0, r, cx, z = X[:4]; cy = X[4] if len(X) > 4 else 540; u = q / l; u = u * u * (3 - 2 * u); w = ease((q - X[5][0]) / (X[5][1] - X[5][0])) if len(X) > 5 else u; V_[:] = K0 * lerp(*z, u), lerp(*cx, w), cy; f, L, t0 = SH[n]; t = min(q0 + q * r, L - .01)
    NM.put = lambda *a, **k: None   # the attack's name is set for the tall picture, in words()
    try: return OA.shot(f, t, L, t0 + t, t0 + t, i)
    finally: NM.put = put_; NM.NOW[0] = None
def words(o, T):
    for t, j in [x for x in SAY if x[0] <= T][-1:]:   # only the newest line
        d = d_(j)
        if t <= T < t + d + .2 and not NMS[int(np.searchsorted(T0, T + 1e-6, 'right') - 1)][0] in '#c':
            P = L9[j][2].split('|'); two = j in ('first', 'up'); m = np.cumsum([len(p) for p in P]) / sum(map(len, P)); R = P if two else [P[int(np.searchsorted(m, min(.999, (T - t) / d)))]]; F = skia.Font(PL.F_('AlegreyaSans-ExtraBold.ttf'), 88); R = [y for x in R for y in wrap(F, x)]; S = AN.surface(); c = S.getCanvas(); c.drawImage(BR._im(o), 0, 0)
            for k, s in enumerate(R): OA.text(c, s, 'AlegreyaSans-ExtraBold.ttf', 88, 540, 1470 + 98 * k, part1.INK9[WHO.get(j, 'tobin')], (8, 8, 22), 19)
            o = np.asarray(S.toarray())[..., 2::-1].copy()
    q = T - at_('apex') - .1; l = CUT[NMS.index('apex')][1] - .1; return NM.light(o, part4.NAME4, q, l, NM.art(part4.NAME4, q, l, W, H, ['ONE MORE', 'TIME'], 540, 1480, 212, -7.)) if 0 <= q < l else o
def wrap(f, s, w=800):
    R = ['']
    for x in s.split(): R[-1:] = [(R[-1] + ' ' + x).strip()] if f.measureText(R[-1] + ' ' + x) <= w or not R[-1] else [R[-1], x]
    return R
final = lambda T: words(raw(T), T)
def check():
    bad = [(c[0], 'plays past the end of its shot') for c in CUT if c[0] in SH and c[2] + c[1] * c[3] > SH[c[0]][1] + .15] + [(a, b, 'voices overlap') for (t, a), (v, b) in zip(SAY, SAY[1:]) if t + d_(a) > v - .02]; 25 <= LEN <= 36 or bad.append(('length', LEN)); print('FAULTS' if bad else 'ok', round(LEN, 2), 's', *bad, sep='\n'); print([(n, round(float(t), 2)) for n, t in zip(NMS, T0)], [(round(t, 2), j, round(d_(j), 2)) for t, j in SAY]); return bool(bad)
def part(k, fn, n=4): s = inspect.getsource(OA.part); assert '1920x1080' in s; e = dict(OA.__dict__, LEN=LEN, final=final); exec(s.replace('1920x1080', '1080x1920'), e); e['part'](k, fn, n)
if __name__ == '__main__':
    k, A_ = sys.argv[1], sys.argv[2:]
    if k == 'check': sys.exit(check())
    if k == 'still': Image.fromarray(final(float(A_[0]))).save(A_[1])
    if k == 'sheet':   # two pictures of every cut (or of the cuts numbered)
        I_ = [int(x) for x in A_[1:]] or range(len(CUT)); P = [T0[i] + CUT[i][1] * u for i in I_ for u in (.2, .8)]; o = Image.new('RGB', (270 * 8, 480 * -(-len(P) // 8)))
        for j, t in enumerate(P): o.paste(Image.fromarray(final(float(t))).resize((270, 480), Image.LANCZOS), (270 * (j % 8), 480 * (j // 8)))
        o.save(A_[0])
    if k == 'part': part(int(A_[0]), A_[1], int(A_[2]) if len(A_) > 2 else 4)
    if k == 'mix': import trailer9_score; trailer9_score.mix(A_[0], sys.modules['__main__'])
