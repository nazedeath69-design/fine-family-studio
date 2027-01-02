# The darker style, a 20 second test (director, 2 Jan): Tobin against the Black Knight by moonlight. Same bones as the film, other drawing:
# thin lines, smaller heads and grown-up bodies, near-black shadows, a hard edge of moonlight on every figure, one glowing colour per fighter.
#   python3 dark9.py check | still T out.png | sheet out.png [n ...] | part k out.mp4 [n] | mix out.wav        pictures of the empty arena: art/night_arena.jpg
import sys, os, subprocess, numpy as np, skia
from PIL import Image
D9 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D9)
import part4
from part4 import AN, KIT, SR, K_, T_, K0, KUP, KDN, TRY, M, both, on2, pauldron, beak4, chain9, CK, pot, plate1, quilt, crooked, seq
from anime import C4, v2, A, unit, hx
import battle_fx as FX, rubble as RB
W, H, FPS = 1920, 1080, 24; lerp = lambda a, b, k: a + (b - a) * k; cl = lambda x: float(np.clip(x, 0, 1)); ease = lambda x: cl(x) ** 2 * (3 - 2 * cl(x)); out = lambda x: 1 - (1 - cl(x)) ** 3
INK, MOON, RED, ICE = (7, 6, 18), (196, 218, 255), (255, 58, 34), (150, 120, 255)
# ---- the style
class Thin(AN.Pen):
    def __init__(p, c, lx=-1., line=AN.LINE): super().__init__(c, lx, line * .52)
    def part(p, q, m, k=2., lit=.7, w=1., dk=0, inner=()): return super().part(q, m, k * 1.75, lit * .55, w, dk, inner)   # more shadow, a smaller light
AN.Pen = Thin; mixc = lambda a, b, k: tuple(int(x * (1 - k) + y * k) for x, y in zip(a, b)); night = lambda m: (INK, mixc(m[1], (14, 11, 36), .72), mixc(m[2], (44, 40, 92), .34), mixc(m[3], MOON, .35))
for k_ in list(M): M[k_] = night(M[k_])
for k_, v_ in list(SR.WHO3.items()): SR.WHO3[k_] = ((INK, mixc(v_[0][1], (46, 24, 62), .62), mixc(v_[0][2], (112, 100, 168), .34), v_[0][3]), *v_[1:])
AN.BUILD['tobin'] = (1.07, 1.02, .94, .80, .80, .90, .88, .665, 0); AN.BUILD['corvin'] = (1.42, 1.50, 1.34, 1.10, 1.06, 1.38, 1.18, .60, 0)
AN.IRIS['tobin'] = ('2c0206', 'ff3418', 'ffc46a'); AN.MOOD.update(cold9=(.66, 1.05, -.9, 'line'), set9=(.74, 1.15, -1., 'clench'), slit9=(.52, 1.5, -1.5, 'line'))
GLOW, EYES = [1., 1.], {}   # how bright the eyes burn: Tobin, the Knight.  EYES: where they are on the picture
def spot(p, who, x, y): q = p.c.getTotalMatrix().mapXY(float(x), float(y)); EYES[who] = (q.x(), q.y())
head_ = AN.head
def head9(p, who, *a, **k):
    r = head_(p, who, *a, **k)
    if who == 'tobin':   # the brim of the helmet throws its shadow over the eyes; they shine out of it
        p.fill(p.path([(-5.6, 6), (-5.6, -2.6), (-2, -3.9), (3.4, -4.3), (7.9, -3.5), (8.3, -1), (8.3, 2), (7, 7)], 1), (20, 8, 44), .50)
        [p.glow(x, -2.2, R * 3.6, RED, 1.1 * GLOW[0]) for x, R in ((.9, 2.2), (6.5, 1.5))]; g_ = min(1, GLOW[0]); [(p.dot(x, -2.3, rx, (255, 112, 44), .6 * g_, ry), [p.stroke([(x + rx * .42 * np.cos(z), -2.3 + ry * .42 * np.sin(z)), (x + rx * (.80 + .12 * (i % 2)) * np.cos(z), -2.3 + ry * (.80 + .12 * (i % 2)) * np.sin(z))], .07, ((150, 22, 14), (255, 150, 70))[i % 2], .45 * g_) for i, z in enumerate(np.linspace(0, 6.283, 23)[:-1])], p.dot(x, -2.3 - ry * .30, rx * .62, (255, 196, 96), .55 * g_, ry * .42), p.dot(x, -2.3, rx * .30, (70, 4, 12), .95 * g_, ry * .42), p.dot(x - rx * .34, -2.3 + ry * .42, rx * .2, (255, 246, 226), g_, ry * .17)) for x, rx, ry in ((1.2, 1.1, 1.7), (6.65, .7, 1.6)) if GLOW[0] > .1]; spot(p, who, 3.4, -2.2)
    return r
AN.head = head9
def beak9(p, w, t): beak4(p, w, t); p.fill(p.path([(1.6, .1), (6.2, 1.0), (9.6, .4), (6.4, -.5), (1.8, -1.3)], 1), (236, 228, 255), GLOW[1]); p.glow(4.8, 0, 8.5, ICE, 1.3 * GLOW[1]); spot(p, 'corvin', 4.8, 0)
KIT['corvin'] = {**KIT['corvin'], 'over': both(pauldron, on2(beak9), chain9)}
STAND = part4.K0 and dict(hip=(0, 45), lean=2, head=0, nh=(11, 47), fh=(-3, 41), nf=(-8, 0), ff=(8, 0), wind=.25, mood='calm')
SIDE = dict(tobin=RED, corvin=ICE)
class View:   # X of the world in the middle, pixels to a unit, where the ground is on the picture, how far the painting moves along
    def __init__(v, x, s, gy=930.): v.x, v.s, v.gy = float(x), float(s), float(gy)
    def at(v, X, h=0.): return W / 2 + (X - v.x) * v.s, v.gy - h * v.s
def figure(c, V, who, X, d, T, h=0., dark=.55, moon=(-1, -1), side=1., rim=1., flat=None, **q):
    """recorded once, laid down with its own night on it: dark towards the feet, moonlight on one edge, its own colour on the other. flat = one colour only"""
    k = KIT[who]; b = who; p = {**STAND, 'prop': None, 'at': (X, 0), **{a: f for a, f in k.items() if a != 'hold'}, **q}
    if 'ang' in q: p.update(prop=1, hold=k['hold'])
    p = {**p, **{j: (p[j][0], p[j][1] + h) for j in ('hip', 'nh', 'fh', 'nf', 'ff')}} if h else p
    x, y = V.at(X); R = skia.PictureRecorder(); rc = R.beginRecording(skia.Rect.MakeWH(W, H)); old = M['skin']; M['skin'] = SR.WHO3[b][0]; AN.HOOD[0] = 0; AN.TONE[0] = (((60, 70, 130), .0), ((20, 16, 52), .0), ((8, 6, 24), .0)); AN.figure(rc, x, y, V.s, b, p, d, T); M['skin'] = old; P = R.finishRecordingAsPicture()
    one = lambda col, a=1.: skia.Paint(Alphaf=float(a), ColorFilter=skia.ColorFilters.Blend(C4(col), skia.BlendMode.kSrcIn))
    if not flat or flat == 'shade':   # his shadow on the floor, towards us, and the dark spot under him
        c.save(); m = skia.Matrix(); sh = -.5; c.translate(x, y); m.setAll(1, sh, 0, 0, -.20, 0, 0, 0, 1); c.concat(m); c.translate(-x, -y); c.saveLayer(None, skia.Paint(Alphaf=.55, ImageFilter=skia.ImageFilters.Blur(5, 5))); c.saveLayer(None, one((4, 3, 14))); c.drawPicture(P); c.restore(); c.restore(); c.restore()
        r = 30 * V.s * AN.BUILD[b][0] * (1 - .5 * cl(h / 80)); c.drawOval(skia.Rect.MakeLTRB(x - r, y - r * .13, x + r, y + r * .15), skia.Paint(AntiAlias=True, Color=C4((3, 2, 12), .6 * (1 - .7 * cl(h / 90))), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 7)))
    if flat and flat != 'shade': c.saveLayer(None, one(flat)); c.drawPicture(P); c.restore(); return P
    c.saveLayer(None, None); c.drawPicture(P); ht = 100 * AN.BUILD[b][0] * V.s
    c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=skia.GradientShader.MakeLinear([(0, y - h * V.s - ht), (0, y - h * V.s)], [C4((40, 44, 104), .10), C4((16, 12, 44), dark * .7), C4((6, 4, 20), dark * 1.3 if dark < .7 else .93)], [0, .5, 1.])))
    for col, (dx, dy), a, z in ((SIDE[b], (-moon[0], .25 * moon[1]), .9 * side, .75), (MOON, moon, 1. * rim, 1.)):   # the edge: the figure, minus itself moved away from the light
        if a <= 0: continue
        e = (1.1 + .90 * V.s ** .72) * z; c.saveLayer(None, skia.Paint(Alphaf=min(1., float(a)), BlendMode=skia.BlendMode.kSrcATop)); c.saveLayer(None, one(col)); c.drawPicture(P); c.restore(); c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kDstOut)); c.translate(-dx * e, -dy * e); c.drawPicture(P); c.restore(); c.restore()
    c.restore(); return P
# what is new on him: hair that gets out under the helmet, three old scratches, a long red scarf like on the thumbnail
M['sand'] = (INK, (88, 54, 62), (226, 184, 110), (255, 240, 196)); M['scarf'] = (INK, (74, 8, 26), (196, 30, 34), (255, 120, 84))
def shag(p, w, t): AN.locks(p, [((-7, 3), (-15, -5), 2.3, 1.2, 1.4), ((-8, 2), (-13.4, -11), 2.2, 1., 1.4), ((-6, 1), (-9, -13.4), 2., .6, 1.2)], 'sand', lambda k, z=0.: k * (.3 * np.sin(t * 4 + z) - w))
def scars(p, w, t): AN.locks(p, [((-3.4, 4), (-5.4, -4.6), 1.5, .5, .6), ((1.4, 5.2), (-.9, .9), 1.5, .8, .3), ((5, 5), (4.6, .6), 1.3, -.4, .3), ((8, 5), (9.6, -1.6), 1.3, -.8, .5)], 'sand', lambda k, z=0.: k * (.3 * np.sin(t * 4 + z) - .6 * w)); [p.stroke([(-2.6 + .8 * i, -3.9 - .7 * i), (.2 + .7 * i, -5.1 - .8 * i)], .2, (150, 40, 52), .9) for i in range(3)]
def p_smooth(P):   # more points on the same soft curve
    P = np.array(P); i = np.arange(len(P)); k = np.linspace(0, len(P) - 1, 5 * len(P)); from scipy.interpolate import CubicSpline; return [v2(*z) for z in CubicSpline(i, P)(k)]
def scarf(p, nk, U, sd, hc, hu, hs, hip, w, t, k, nh=None):   # two tails on the wind, and the thick roll round the neck
    for j, (L, am, o) in enumerate(((46, 5.5, 0.), (36, 4.5, 1.7))):
        a = np.radians(200 - 24 * min(1, abs(w)) + 9 * j); dr = -sd * max(.25, min(1, .25 + abs(w))) - U * .9 * (1 - min(1, abs(w)) * .86); dr = unit(dr); n = v2(-dr[1], dr[0]); P = [nk - sd * 3 - U * 1. + dr * L * i / 8 + n * am * (i / 8) ** .8 * np.sin(t * 9 - i * .85 + o) for i in range(9)]; ph = t * 6 + o; R_ = [(2.4 + 2.6 * min(1, i / 3)) * (.50 + .50 * abs(np.cos(ph - .55 * i))) * (1 - .15 * j) for i in range(9)]; e = P[-1] - P[-2]; e = unit(e); up_ = [b + n * r_ for b, r_ in zip(P, R_)]; lo = [b - n * r_ for b, r_ in zip(P, R_)]
        q = p.path(p_smooth(up_) + [P[-1] + e * 3.4 + n * R_[-1] * .9, P[-1] - e * .6, P[-1] + e * 2.2 - n * R_[-1]] + p_smooth(lo)[::-1], 0); p.part(q, 'scarf', 1.5, .8); p.clip(q); [p.stroke(p_smooth([b + n * r_ * f for b, r_ in zip(P, R_)][1:]), .45, M['scarf'][1], 1, 0) for f in (.35, -.3)]; p.c.restore()
def roll(p, nk, U, sd, hc, hu, hs, hip, w, t, k, nh=None):
    g = lambda a, b: nk + sd * a + U * b; q = p.path([g(-6.6, -.8), g(-5.6, 3.6), g(-.6, 4.0), g(5.2, 3.2), g(7.4, -.4), g(5.4, -4.4), g(-.4, -6.2), g(-5.6, -4.6)], 1); p.part(q, 'scarf', 2., .9); p.clip(q); [p.stroke([g(-6, a), g(0, a - 2.6), g(7, a - .6)], .7, M['scarf'][1]) for a in (2.4, -.6)]; p.stroke([g(-6, 1.4), g(0, -1.2), g(7, 1.)], .3, M['scarf'][3]); p.c.restore()
import inspect, knights; _e = dict(knights.__dict__); exec(inspect.getsource(knights.pot).replace('(2.2, 4)]', '(2.1, 6)]'), _e); pot = _e['pot']   # so near, the end of its rib would look out under the brim
KIT['tobin'] = dict(under=both(scarf, quilt), over=both(plate1('tin'), roll, on2(shag), on2(scars), on2(pot)), hold=crooked)
# ---- the place: a painting that lies far away and moves slowly, fog in front of it, sparks in the air, moonlight over everything
BG = {}
def art(n):
    if n not in BG:
        f = f'{D9}/art/night_{n}.jpg'
        im = Image.open(f).convert('RGB'); BG[n] = skia.Image.fromarray(np.dstack([np.asarray(im), np.full(im.size[::-1], 255, np.uint8)]), colorType=skia.kRGBA_8888_ColorType)
    return BG[n]
SAMP = skia.SamplingOptions(skia.CubicResampler.Mitchell())
FLOOR = .745   # how far down the painting the two stand
def place(c, V, T, dim=.0, blur=None, n='arena', par=.30, z0=1.14):
    im = art(n); k = W / im.width() * z0 * (1 + .30 * (V.s / 4.6 - 1)); k = max(k, W / im.width()); w, h = im.width() * k, im.height() * k; x = float(np.clip(W / 2 - w / 2 - V.x * V.s * par, W - w, 0)); y = float(np.clip(V.gy - h * FLOOR, H - h, 0))
    b = (max(0, V.s - 6) * .55 if blur is None else blur); c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), SAMP, skia.Paint(ImageFilter=skia.ImageFilters.Blur(b, b)) if b > .6 else None); dim and c.drawColor(C4((5, 4, 18), dim))
def fog(c, V, T, a=.30, seed=1, y0=0., col=(120, 132, 200), v=14):
    for i, (u, e, g) in enumerate(np.random.default_rng(seed).uniform(0, 1, (7, 3))):
        r = (300 + 420 * e); x = (u * 2700 + T * v * (1 + g) - V.x * V.s * (.5 + .3 * e)) % 2700 - 400; c.save(); c.translate(float(x), float(V.gy + y0 - 30 + 70 * g)); c.scale(1, .17); c.drawCircle(0, 0, float(r), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((0, 0), float(r), [C4(col, a * (.4 + .6 * g)), C4(col, 0)]))); c.restore()
def embers(c, V, T, n=46, col=(255, 110, 50), v=1., seed=3, big=1., a=1.):
    p = AN.Pen(c, -1, 1.)
    for u, e, g in np.random.default_rng(seed).uniform(0, 1, (n, 3)): x = (u * 2100 + (30 + 90 * g) * v * T + 30 * np.sin(T * 1.6 + 9 * e) - V.x * V.s * (.3 + g)) % 2100 - 90; y = (e * 1200 - (26 + 70 * g) * T * v) % 1200 - 60; r = (1. + 2.6 * g ** 2) * big; b = a * (.5 + .5 * np.sin(T * (3 + 4 * u) + 20 * e)); p.glow(x, y, 7 * r, col, .8 * b); p.dot(x, y, r, (255, 226, 190), b)
def near(c, V, T, k=1.9):   # broken stone right before the lens, black and soft: it makes the room deep
    f = lambda P, b: c.drawPath(AN.Pen(c).path([(W / 2 + (a - V.x) * V.s * k, V.gy + 250 - b_ * V.s * .5) for a, b_ in P], 0), skia.Paint(AntiAlias=True, Color=C4((6, 5, 18)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, b * 2.4)))
    f([(-178, -60), (-170, 70), (-142, 96), (-126, 58), (-112, 62), (-96, 20), (-84, -60)], 7); f([(92, -60), (104, 26), (122, 32), (134, 74), (160, 66), (176, 110), (200, -60)], 9)
# ---- blows
def smear(c, pts, col, hilt=.34, w=1.):   # where a blade went: wide at the tip, nothing at the tail, a hot edge, a light around it
    if len(pts) < 3: return
    O = np.array([a for a, _ in pts]); I_ = np.array([b for _, b in pts]); n = len(O); k = np.linspace(1, 0, n)[:, None] ** .8; p = AN.Pen(c, -1, 1.)
    for a, h_, cl_, bl in ((.50, hilt, col, 26), (.95, hilt, col, 0), (1., .5 * hilt, (255, 250, 240), 0)):
        q = p.path(np.vstack([O, (O + (I_ - O) * h_ * k * w)[::-1]]), 1); c.drawPath(q, skia.Paint(AntiAlias=True, Color=C4(cl_, a), BlendMode=skia.BlendMode.kPlus if bl else skia.BlendMode.kSrcOver, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, bl) if bl else None))
def tip(V, who, X, d, p, h=0., l=67.):   # point of the weapon and hand on the picture
    HT = AN.BUILD[who][0]; a = np.radians(p['ang']); x, y = p['nh']; return V.at(X + d * (x + l * np.cos(a)) * HT, (y + l * np.sin(a)) * HT + h), V.at(X + d * x * HT, y * HT + h)
def trail(c, V, who, d, f, q, n=9, dt=.012, l=None):   # f: time -> pose with X and h
    l = l or (67 if who == 'corvin' else 51); P = [tip(V, who, p.get('X', 0), d, p, p.get('h', 0), l) for p in (f(max(0, q - i * dt)) for i in range(n))]; L = sum(np.hypot(*(np.array(a[0]) - b[0])) for a, b in zip(P, P[1:])); L > 60 * V.s and smear(c, P, SIDE[who])
def spray(c, x, y, r, a, n=30, seed=1, ang=None, spread=75, col=RED, g=.9):   # thin needles of light, they fly, fall and go out
    if not 0 <= a < 1: return
    p = AN.Pen(c, -1, 1.); d = lambda w, u, k: v2(x, y) + w * r * (.35 + 1.2 * u) * out(k) + (0, g * r * k * k)
    for q, u, v in np.random.default_rng(seed).uniform(0, 1, (n, 3)):
        b = a * (1 + .7 * v)
        if b < 1: w = A(ang + spread * (2 * q - 1)) if ang is not None else A(360 * q); w = v2(w[0], -w[1]); h, t = d(w, u, b), d(w, u, max(0, b - .07 - .06 * v)); [p.stroke([t, h], w_ * (1 - .7 * b), c_, a_ * (1 - b) ** .6, 0) for w_, c_, a_ in ((7 + 5 * v, col, .55), (2.2 + 2.6 * v, (255, 240, 214), 1.))]
def clash(c, x, y, a, s=1., seed=1, col=RED, n=26, ang=None):   # steel on steel: a white star with two colours in it, sparks that fly and fall, one ring of light
    if not 0 <= a < .7: return
    p = AN.Pen(c, -1, 1.); C_ = (INK, col, (255, 214, 190), (255, 255, 255)); a < .2 and FX.star(p, x, y, 105 * s, a / .2, C_, seed, 9); spray(c, x, y, 330 * s, a / .6, int(n * 1.6), seed, ang, 75, col); a < .2 and p.glow(x, y, 620 * s * (1 - a * 3), col, .9 * (1 - a / .2)); a < .2 and p.glow(x, y, 420 * s, MOON, .7 * (1 - a / .2))
def dust(c, V, X, a, r=40, seed=1, dx=0.):   # low, soft, lit from above by the moon
    if not 0 < a < 1: return
    for u, e, g in np.random.default_rng(seed).uniform(0, 1, (12, 3)):
        k = out(a); x, y = V.at(X + (2 * u - 1 + dx) * r * (.3 + .9 * k), r * (.05 + .22 * e + .20 * a * g)); R = r * V.s * (.16 + .18 * g) * (.5 + .7 * k)
        for col, o, m in (((34, 36, 70), 0, 1.), ((104, 116, 166), -.28, .68)): c.drawCircle(x, y + o * R, R * m, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y + o * R), R * m, [C4(col, .62 * (1 - a) ** .8), C4(col, .36 * (1 - a) ** .8), C4(col, 0)], [0, .55, 1.])))
def lines(c, T, ang=0., a=.5, n=46, col=(210, 222, 255), seed=0):   # speed: thin needles along the way
    p = AN.Pen(c, -1, 1.); c.save(); c.translate(W / 2, H / 2); c.rotate(ang)
    for u, e, g in np.random.default_rng(int(T * 24) * 7 + seed).uniform(0, 1, (n, 3)): x = (u - .5) * 2500; y = (e - .5) * 1500; l = 260 + 700 * g; abs(y) > 130 and p.fill(p.path([(x, y), (x + l / 2, y - 1. - 1.6 * g), (x + l, y), (x + l / 2, y + 1. + 1.6 * g)]), col, a * (.3 + .7 * g))
    c.restore()
def focus(c, x, y, T, a=.8, r0=330, col=INK, n=74):   # everything points at one place
    p = AN.Pen(c, -1, 1.)
    for i, (u, e) in enumerate(np.random.default_rng(int(T * 12)).uniform(0, 1, (n, 2))): w = 6.2832 * (i + .7 * u) / n; r = r0 * (1 + .8 * e); k = .006 + .016 * u; p.fill(p.path([(x + r * np.cos(w), y + r * .62 * np.sin(w)), (x + 2200 * np.cos(w - k), y + 2200 * np.sin(w - k)), (x + 2200 * np.cos(w + k), y + 2200 * np.sin(w + k))]), col, a)
CAM = dict(shake=0., flash=None, x=960., y=540.)   # what the finished picture still gets
def shake(k): CAM['shake'] = max(CAM['shake'], k)
def post(S, T, t):   # light that spills, dark corners, and for two pictures on a great blow only black, white and one colour
    im = S.makeImageSnapshot(); o = skia.Surface(W, H); c = o.getCanvas(); k = CAM['shake']; n = int(t * 24); dx, dy = k * np.sin(n * 2.4 + 1), k * np.cos(n * 3.1); z = 1 + .0022 * k; c.save(); c.translate(W / 2 + float(dx), H / 2 + float(dy)); c.scale(float(z), float(z)); c.translate(-W / 2, -H / 2); c.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear)); c.restore()
    g = skia.ColorFilters.Matrix([1.5, 0, 0, 0, -.86, 0, 1.5, 0, 0, -.86, 0, 0, 1.5, 0, -.86, 0, 0, 0, 1, 0]); im2 = o.makeImageSnapshot()
    for r, a in ((9, .40), (38, .46)): c.drawImage(im2, 0, 0, skia.SamplingOptions(), skia.Paint(Alphaf=a, BlendMode=skia.BlendMode.kPlus, ImageFilter=skia.ImageFilters.Blur(r, r, skia.TileMode.kClamp, skia.ImageFilters.ColorFilter(g))))
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((W / 2, H * .47), 1260., [C4((4, 3, 16), 0), C4((4, 3, 16), .10), C4((4, 3, 16), .74)], [0, .52, 1.])))
    a = o.toarray(colorType=skia.kRGB_888x_ColorType)[..., :3]
    if CAM['flash']:   # 'neg': the light turned round, in the colour of the one who strikes
        l = a.astype(np.float32) @ np.array((.3, .59, .11), np.float32); w = np.clip((l - 96) / 34, 0, 1)[..., None]; w = 1 - w; k_ = ((a[..., 0] > 110) & (a[..., 0] > 1.9 * a[..., 2]) & (a[..., 0] > 1.6 * a[..., 1]))[..., None]; a = np.where(k_, np.array(RED), w * np.array((250, 244, 236)) + (1 - w) * np.array((10, 4, 14))).astype(np.uint8)
    return a
# ---- the fight, on the beat of its music (142 a minute). q = seconds in the shot, T = seconds in the film
B = 60 / 142.; FR = 3 / 24.   # every blow stands still for three pictures
def stand(q, hits): return q - sum(min(max(q - h, 0), FR) for h in hits)   # the clock of the bodies: it stops on a blow
def eye_view(who, d, s, x, y, T, **q):   # the view that puts somebody's eyes at (x, y) of the picture
    V = View(0, s, 930); figure(skia.Surface(8, 8).getCanvas(), V, who, 0, d, T, flat=(0, 0, 0), **q); ex, ey = EYES[who]; return View((ex - x) / s, s, 930 + y - ey)
PLANT = dict(hip=(0, 45), lean=1, nh=(21, 66.6), fh=(17, 62), ang=-88, head=4, wind=.45)
KMID = dict(KUP, wind=.6)
GUARD9 = dict(TRY, hip=(-3, 38), lean=10, nf=(-17, 0), ff=(15, 0), nh=(16, 46), fh=(10, 41), ang=52, mood='cold9', wind=.5)
COIL = dict(T_['low'], hip=(-12, 29), lean=20, head=-16, nf=(-22, 0), ff=(15, 0), nh=(-22, 40), fh=(18, 40), ang=188, mood='set9', wind=.5)
RUNS = [dict(hip=(0, 34), lean=46, head=-34, nh=(-25, 38), fh=(-16, 44), ang=221, nf=(-34, 13), ff=(20, 3), mood='set9', wind=1.5), dict(hip=(0, 36), lean=46, head=-34, nh=(-25, 39), fh=(-18, 46), ang=222, nf=(17, 2), ff=(-31, 15), mood='set9', wind=1.5)]
PASS = dict(hip=(0, 41), lean=40, head=-30, nh=(-25, 41), fh=(-10, 50), ang=222, mood='set9', wind=1.3)   # between two long steps: up, one knee through under him
CYCLE = [(0, RUNS[0]), (.085, dict(PASS, nf=(4, 20), ff=(-6, 1))), (.17, RUNS[1]), (.255, dict(PASS, nf=(-6, 1), ff=(4, 20))), (.34, RUNS[0])]
def duel(c, V, T, who): [figure(c, V, *a[:3], T, **a[3]) for a in who]
def wide(c, q, u, T):
    V = View(-4 * u, 3.15 + .35 * u, 905); place(c, V, T); fog(c, V, T, .26); kx, tx = -112, 108; figure(c, V, 'corvin', kx, 1, T, **PLANT); figure(c, V, 'tobin', tx, -1, T, **GUARD9); fog(c, V, T, .30, 5, 46, v=34); embers(c, V, T, 40); near(c, V, T)
def raven(c, q, u, T):
    GLOW[1] = .15 + 1.15 * out((q - .28) / .18) + .5 * np.exp(-9 * max(0, q - .28)) * (q > .28); a = dict(PLANT, head=10 - 8 * ease(q / .5), wind=.5); V = eye_view('corvin', 1, 19 + 1.2 * u, 1010, 470, 0., **dict(a, head=3)); place(c, V, T, .25); fog(c, V, T, .3); figure(c, V, 'corvin', 0, 1, T, dark=.35, **a); embers(c, V, T, 26, ICE, .7, 8, 1.5)
def gaze(c, q, u, T):   # his eyes open, and the light in them draws a line
    o = .42; GLOW[0] = 0 if q < o else 1. + 1.5 * np.exp(-5 * (q - o)); a = dict(GUARD9, head=-2); V = eye_view('tobin', -1, 44 + 3 * u, 960, 560, 0., **a); place(c, V, T, .35, 26); figure(c, V, 'tobin', 0, -1, T, dark=.0, blink=1 if q < o else 0, **a)
    if q >= o: x, y = EYES['tobin']; k = np.exp(-4.5 * (q - o)); p = AN.Pen(c, -1, 1.); [p.fill(p.path([(x - 1500, y), (x, y - w), (x + 1500, y), (x, y + w)]), cl_, a_ * k) for w, cl_, a_ in ((26, RED, .55), (9, (255, 236, 220), .95))]
    embers(c, V, T, 20, big=2.2, seed=4)
def grip(c, q, u, T):   # the hand closes on the leather
    k = ease((q - .2) / .14); a = dict(GUARD9, ang=52 - 5 * k, nh=(16, 46 - .8 * k)); z, HT = 43 + 3 * u, AN.BUILD['tobin'][0]; V = View(-16 * HT + 60 / z, z, 560 + 46 * HT * z); place(c, V, T, .3, 22); figure(c, V, 'tobin', 0, -1, T, dark=.0, **a); shake(3.5 * np.exp(-12 * max(0, q - .3)) * (q > .3)); embers(c, V, T, 20, big=2., seed=6)
def lifts9(c, q, u, T):   # the great sword goes up into the moon
    a = seq([(0, PLANT), (.10, PLANT), (.62, KMID), (9, KMID)], q); V = View(18, 5.6 + .3 * u, 1010); place(c, V, T); fog(c, V, T, .25); figure(c, V, 'corvin', 0, 1, T, **a); trail(c, V, 'corvin', 1, lambda t: seq([(0, PLANT), (.10, PLANT), (.62, KMID), (9, KMID)], t), q, 4, .008); fog(c, V, T, .3, 5, 40, v=30); embers(c, V, T, 30, ICE, 1., 8); shake(1.5)
def dash(c, q, u, T):   # low over the floor, the blade drags sparks, his eyes leave a red line in the air
    w = .30; x = 120 if q < w else 120 - 250 * out((q - w) / (3 * B - w + .1)); r = q - w; V = View(x - 26 - 10 * u, 6.1, 950); place(c, V, T, .15, 3 if r < 0 else 9); fog(c, V, T, .25)
    if r < 0: a = dict(COIL, hip=(-12 - 3 * u, 29 - 8 * q)); shake(1.)
    else: lines(c, T, 0, .5); a = seq(CYCLE, r % .34); shake(3.)
    if r >= 0:
        p = AN.Pen(c, -1, 1.); ex, ey = V.at(x, 61); L = [(ex + i * 74, ey - 3 * np.sin(i * .7 + T * 6) * i ** .5) for i in range(int(min(13, 1 + r * 60)))]
        for w_, cl_, al in ((13, RED, .55), (4, (255, 220, 196), .95)): len(L) > 2 and p.fill(p.tube(L, np.linspace(w_, .4, len(L))), cl_, al)
    figure(c, V, 'tobin', x, -1, T, side=1.2, **a)
    if r >= 0: t_, _ = tip(V, 'tobin', x, -1, a, 0, 51); [spray(c, t_[0], min(t_[1], V.gy), 230, (q * 7 + m / 2) % 1, 16, int(q * 7 + m / 2) + 9 * m, 40, 34) for m in (0, 1)]; AN.Pen(c).glow(t_[0], min(t_[1], V.gy), 150, RED, .9); near(c, V, T, 2.4)
def first(c, q, u, T):   # a blade as long as he is tall goes over his head; he comes up under it
    h1, h2 = B, 2.5 * B; z = stand(q, (h2,)); f2 = h2; KX = -86; kw, ks, _ = K_[6]; kw = dict(kw, nh=(-20, 74)); ks = dict(ks, nh=(34, 72), fh=(28, 68), ang=-4)
    fk = lambda t: {**seq([(0, kw), (h1 - .16, kw), (h1 + .03, ks, 1), (h1 + .34, dict(ks, ang=-20)), (f2 - .06, dict(K0, hip=(0, 41), nh=(26, 56), fh=(21, 52), ang=48)), (f2 + .02, dict(K0, hip=(-7, 41), lean=-14, nh=(24, 62), fh=(19, 58), ang=70), 1), (9, dict(K0, hip=(-9, 41), lean=-16, nh=(22, 64), fh=(17, 60), ang=78))], t), 'X': KX - 10 * ease((t - f2) / .3)}
    dk = dict(T_['duck'], ang=188, nh=(-20, 26), fh=(18, 30)); up = T_['up']; ft = lambda t: {**seq([(0, dict(RUNS[0], ang=196)), (h1 - .1, dk), (h1 + .2, dk), (f2 - .12, dict(T_['low'], hip=(-4, 28), nh=(-18, 30), ang=198)), (f2, up, 1), (f2 + .3, dict(up, ang=84, hip=(9, 43))), (9, dict(up, ang=84, hip=(9, 43)))], t), 'X': lerp(64, 22, ease(t / h1)) if t < h1 else lerp(22, -4, ease((t - h1) / (f2 - h1)))}
    V = View(-22 - 4 * u, 4.55 + .25 * u, 930); place(c, V, T); fog(c, V, T, .24); a, b = fk(z), ft(z); figure(c, V, 'corvin', a['X'], 1, T, **{**{k: v for k, v in a.items() if k != 'X'}, 'wind': .7}); trail(c, V, 'corvin', 1, fk, z, 11); figure(c, V, 'tobin', b['X'], -1, T, **{**{k: v for k, v in b.items() if k != 'X'}, 'wind': .9, 'mood': 'set9'}); trail(c, V, 'tobin', -1, ft, z, 9)
    clash(c, *V.at(-42, 88), q - h2, 1.05, 4, RED, 30, 60); dust(c, V, b['X'] + 22, (q - h1) / .5, 18, 2, 1.); shake(3 * np.exp(-9 * max(0, q - h1)) * (q > h1) + 12 * np.exp(-9 * max(0, q - h2)) * (q >= h2)); CAM['flash'] = ('neg', RED) if 0 <= q - h2 < 2 / 24 - .002 else None; fog(c, V, T, .26, 5, 44, v=40); embers(c, V, T, 40, v=2.)
def lock(c, q, u, T):   # steel on steel, and two faces that do not look away
    c.translate(960, 540); c.rotate(-6); c.translate(-960, -540)
    h = .5 * B; z = stand(q, (h,)); f = lambda t: seq([(0, KMID), (.05, KMID), (h, dict(KDN, nh=(32, 76), fh=(27, 79), ang=-16, lean=18, hip=(6, 42)), 1), (9, dict(KDN, nh=(33, 71), fh=(28, 74), ang=-17, lean=23, hip=(8, 40)))], t); g = dict(TRY, hip=(-3, 37), lean=-4, nf=(-20, 0), ff=(14, 0), nh=(20, 84), fh=(29, 92), ang=152, mood='set9'); k = ease((z - h) / .7); g = dict(g, hip=(-5, 37 - 4 * k), nh=(20, 84 - 5 * k), lean=-4 - 5 * k)
    V = View(-6, 7.0 + .5 * u, 1070 + 40 * u); place(c, V, T, .1); fog(c, V, T, .2); figure(c, V, "corvin", -62, 1, T, **{**f(z), "wind": .5}); trail(c, V, 'corvin', 1, lambda t: {**f(t), 'X': -62}, z, 9); figure(c, V, "tobin", 26, -1, T, **{**g, "wind": .8}); x, y = V.at(20, 98); clash(c, x, y, q - h, 1.2, 7, RED, 34)
    for i in range(3): a = ((q - h) * 2.6 + i / 3) % 1; q > h + .15 and spray(c, x, y, 190, a, 14, int((q - h) * 2.6 + i / 3) * 5 + i, 70 + 30 * i, 60)
    shake(13 * np.exp(-8 * max(0, q - h)) * (q >= h) + 1.6); embers(c, V, T, 30, v=1.6)
def thrown(c, q, u, T):   # the Knight sweeps him away; he turns in the air and lands on his feet
    h = B; l = 2.9 * B; z = stand(q, (h,)); kw, ks, _ = K_[8]; f = lambda t: {**seq([(0, kw), (h - .18, kw), (h, dict(ks, ang=22, nh=(33, 70), fh=(27, 66)), 1), (h + .3, dict(ks, ang=60)), (h + .55, dict(ks, ang=72)), (l + .15, KMID), (9, KMID)], t), 'X': -80}
    V = View(lerp(-10, 34, ease((z - h) / .6)), 4.2, 930); place(c, V, T); fog(c, V, T, .24); figure(c, V, 'corvin', -80, 1, T, **{**{k: v for k, v in f(z).items() if k != 'X'}, 'wind': .7}); trail(c, V, 'corvin', 1, f, z, 10); hold = dict(TRY, nh=(20, 58), fh=(12, 52), ang=120, lean=-4)
    if z < h: figure(c, V, 'tobin', 10, -1, T, mood='set9', wind=.4, **hold)
    else:
        t = (z - h) / (l - FR - h); k = cl(t); x = 10 + 92 * (1 - (1 - k) ** 1.5); y = 4 * 46 * k * (1 - k); s = max(0., z - (l - FR)); land = dict(hip=(-9, 26), lean=26, head=-20, nh=(-20, 44), fh=(20, 4), ang=176, nf=(-25, 0), ff=(16, 0)); air = dict(hip=(0, 44), lean=24, head=-10, nh=(-16, 60), fh=(20, 52), ang=170, nf=(-9, 15), ff=(12, 21))
        a = dict(air, roll=-360 * ease(k * 1.05)) if k < 1 else seq([(0, air | dict(nf=(-22, 0), ff=(14, 0), hip=(-6, 34))), (.09, land), (9, land)], s); figure(c, V, 'tobin', x + 22 * out(s / .5), -1, T, y if k < 1 else 0., mood='set9', wind=.9, **a); k >= 1 and [dust(c, V, x + 14 + 24 * out(s / .5) - 16 * i, (s - .07 * i) / .6, 24, 3 + i, .8) for i in (0, 1)]
    clash(c, *V.at(-4, 84), q - h, 1.25, 11, ICE, 30, 30); shake(13 * np.exp(-8 * max(0, q - h)) * (q >= h)); fog(c, V, T, .26, 5, 44, v=40); embers(c, V, T, 40, v=2.)
def slam(c, q, u, T):   # everything he has, into the floor. The place where Tobin stood is a hole
    h = B; z = stand(q, (h,)); dn = dict(K_[10][1], ang=-37); f = lambda t: {**seq([(0, KMID), (h - .13, dict(KMID, hip=(-3, 46), lean=-12)), (h, dn, 1), (h + .12, dict(dn, hip=(6, 32))), (9, dict(dn, hip=(6, 33)))], t), 'X': -66}
    V = View(-4 + 4 * u, 4.1 - .25 * ease((q - h) / .4), 900); place(c, V, T); fog(c, V, T, .2); a = q - h; X = 62
    if a >= 0: RB.crater(AN.Pen(c, -1, 1.), V9(V), X, a, 74, 4, 0, 0, .9, ((10, 8, 26), (36, 32, 72), (78, 78, 128), (190, 206, 246)))
    j = ease((z - h + .24) / .55); y = 78 * np.sin(min(1, j) * 1.57); ta = seq([(0, GUARD9), (h - .26, dict(GUARD9, hip=(-3, 27), lean=22)), (h - .05, dict(hip=(0, 46), lean=10, nh=(-12, 66), fh=(18, 76), ang=150, nf=(-10, -2), ff=(13, 24), mood='set9', wind=.2)), (9, dict(hip=(0, 46), lean=-10, nh=(-18, 72), fh=(20, 72), ang=158, nf=(-12, 10), ff=(14, 26), mood='set9', wind=-.1))], z)
    figure(c, V, 'tobin', 62 - 6 * j, -1, T, y, **ta); figure(c, V, "corvin", -66, 1, T, **{**{k: v for k, v in f(z).items() if k != "X"}, "wind": .9}); trail(c, V, 'corvin', 1, f, z, 12, .011)
    if a >= 0: RB.chunks(AN.Pen(c, -1, 1.), V9(V), X, 2, max(.02, z - h), 20, 9, 1.25, 6.5, ((16, 13, 38), (60, 58, 104), (150, 160, 210)), 0., 0); dust(c, V, X - 34, a / .9, 40, 5, -.6); dust(c, V, X + 40, a / .9, 44, 6, .6); clash(c, *V.at(X - 2, 6), a, 1.5, 13, ICE, 30, -90); FX.ring(AN.Pen(c, -1, 1.), *V.at(X, 1), 150 * V.s, a / .45, .2, (INK, ICE, (190, 190, 255), (235, 240, 255)), .1)
    shake(24 * np.exp(-6 * max(0, a)) * (a >= 0)); CAM['flash'] = ('neg', ICE) if 0 <= a < 2 / 24 - .002 else None; embers(c, V, T, 40, v=2.)
class V9:   # the same view for the stones of rubble.py
    def __init__(s, V): s.V, s.s = V, V.s
    def at(s, q, z=0.): x, y = s.V.at(*q); return x, y - z * .16 * s.s
AIR9 = dict(hip=(0, 46), lean=-14, head=6, nh=(-24, 64), fh=(22, 74), ang=158, nf=(-16, 12), ff=(15, 26), mood='cold9', wind=.35)
def moon(c, x, y, r):   # as big as it only is for him
    g = lambda o, R, S, P, f=0: c.drawCircle(float(o[0]), float(o[1]), float(R), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((float(o[0]), float(o[1])), float(R), S, P), BlendMode=skia.BlendMode.kPlus if f else skia.BlendMode.kSrcOver)); g((x, y), r * 2.3, [C4((96, 112, 210), .6), C4((60, 70, 170), .26), C4((40, 40, 120), 0)], [.40, .58, 1.], 1); g((x, y), r, [C4((196, 204, 236)), C4((176, 188, 232)), C4((132, 146, 212))], [0, .72, 1.]); p = AN.Pen(c, -1, 1.); q = skia.Path(); q.addCircle(float(x), float(y), float(r)); p.clip(q)
    for a, b, k in ((-.45, -.35, .24), (.10, -.55, .13), (.42, -.10, .28), (-.15, .18, .17), (-.55, .30, .12), (.20, .55, .20), (.66, .44, .10), (-.05, -.12, .07)): p.dot(x + a * r, y + b * r, k * r, (150, 162, 214), .8, k * r * .9); p.dot(x + a * r + .03 * r, y + b * r + .03 * r, k * r * .86, (166, 178, 226), .9, k * r * .76)
    c.restore()
def apex(c, q, u, T):   # no sound. The moon, and him in it
    V = View(-3, 6.2 + .55 * u, 1120); place(c, View(0, 9, 930), T, .35, 9); moon(c, 960, 500, 400 + 26 * u); fog(c, View(0, 4.6, 930), T, .5, 3, -40, (30, 30, 84), 40); a = dict(AIR9, lean=-16 - 6 * ease(u), ang=158 + 12 * ease(u), nh=(-24 - 3 * ease(u), 64 - 4 * ease(u))); figure(c, V, 'tobin', 2, -1, T * .5, 26 + 5 * u, dark=.5, side=1.2, **a); embers(c, V, T * .35, 60, big=1.3, seed=12)
def ember(c, q, u, T):   # only the eye, and everything in the picture runs towards it
    GLOW[0] = .55 + .5 * u; a = dict(AIR9, mood='slit9'); V = eye_view('tobin', -1, 96 + 16 * u, 960, 600, 0., **a); place(c, V, T, .55, 30); figure(c, V, 'tobin', 0, -1, 0., dark=.0, **a); focus(c, *EYES['tobin'], T, .92, 700 - 130 * u); shake(1.5 + 4 * u)
CUTS = 7 / 24   # the line, and then the blow
AFTER = dict(T_['cut'], hip=(10, 29), lean=30, nh=(33, 32), fh=(-22, 42), ang=-8, nf=(-27, 0), ff=(20, 0), head=-14, mood='cold9', wind=1.)
def strike(c, q, u, T):   # black, one red line across it. Then he already stands behind the Knight
    a = q - CUTS
    if a < 0:
        c.drawColor(C4((4, 2, 10))); p = AN.Pen(c, -1, 1.); k = out(q / .13); w = 26 * (1 - .6 * cl(q / CUTS)); x0, y0, x1, y1 = 2050, 250, lerp(2050, -130, k), lerp(250, 860, k); n = v2(.27, .96)
        for m, cl_ in ((2.6, (120, 8, 20)), (1., RED), (.42, (255, 246, 236))): p.fill(p.path([(x0, y0), v2((x0 + x1) / 2, (y0 + y1) / 2) + n * w * m, (x1, y1), v2((x0 + x1) / 2, (y0 + y1) / 2) - n * w * m]), cl_)
        return
    scene_after(c, q, a, T)
def scene_after(c, q, a, T):
    s = 3.3 + .30 * ease(a / 2.2); V = View(-6, s, 905); place(c, V, T); fog(c, V, T, .24); g = a - 1.55 * B; kn = ease((a - 2.5 * B) / .5); st = dict(K0, hip=(0, 41 - 20 * kn), lean=10 + 12 * kn, head=10 + 16 * kn, nh=(24, 46 + 13 * kn), fh=(lerp(10, 21, kn), 40 + 13 * kn), ang=-30 - 32 * kn, nf=(-13 - 6 * kn, 1.5 * kn), ff=(13, 0), wind=.25 + .9 * np.exp(-3 * a)); KX, TX = 62, -78; GLOW[1] = 1 - .75 * cl(g / .6)
    figure(c, V, 'corvin', KX, 1, T, **st); slide = 16 * (1 - out(a / .5)); figure(c, V, 'tobin', TX + slide, -1, T, side=1.2, **AFTER); p = AN.Pen(c, -1, 1.)
    if a < .42: k = 1 - a / .42; p0, p1 = V.at(150, 150), V.at(-170, 34); m = v2(*p0) * .5 + v2(*p1) * .5; n = v2(.35, .94); [p.fill(p.path([p0, m + n * w * k, p1, m - n * w * k]), cl_, al) for w, cl_, al in ((58, RED, .55), (22, (255, 150, 110), .9), (9, (255, 250, 240), 1.))]
    if g > 0:   # a moment late: the cut shows
        o = V.at(KX + 4, 92); k = out(g / .10) * (1 - ease((g - .25) / .6)); d_ = v2(.90, -.42); [p.fill(p.path([v2(*o) - d_ * 190 * k, v2(*o) + v2(.42, .90) * w * k, v2(*o) + d_ * 190 * k, v2(*o) - v2(.42, .90) * w * k]), cl_, al) for w, cl_, al in ((20, RED, .8), (8, (255, 244, 230), 1.))]; [p.fill(p.tube([v2(*o) + w * (60 + 560 * u) * out(k / .7) + (0, 760 * k * k) for k in (max(0, g - .05), g - .02 if g > .02 else 0, g)], np.array((.15, .7, 1.)) * (3 + 8 * v) * (1 - cl(g / 1.1))), (128, 6, 20) if v < .7 else (196, 18, 30)) for w, u, v in ((v2(np.cos(e), -np.sin(e)), u, v) for e, u, v in np.random.default_rng(21).uniform((.3, 0, 0), (1.5, 1, 1), (60, 3)))]; g < .18 and p.glow(*o, 520, RED, .8 * (1 - g / .18)); RB.chunks(p, V9(V), KX + 6, 88, g, 8, 31, .7, 3.6, ((12, 10, 30), (52, 54, 96), (150, 162, 214)), 0., 0)
    dust(c, V, TX + 40, a / .9, 34, 15, .9); kn > .6 and dust(c, V, KX + 4, (a - 2.5 * B - .3) / .8, 30, 17); shake(20 * np.exp(-6 * a) + 9 * np.exp(-9 * max(0, g)) * (g > 0)); CAM['flash'] = ('neg', RED) if 0 <= a < 2 / 24 - .002 else None; fog(c, V, T, .28, 5, 46, v=34); embers(c, V, T, 54); near(c, V, T)
def falls(c, q, u, T): scene_after(c, q, 2 * B - CUTS + q, T)
def cracked(c, q, u, T):   # the raven's face breaks, and the light behind it goes out
    CK[0] = .72 * cl((q - .22) / .62); GLOW[1] = (1.1 - .95 * ease((q - .3) / .75)) * (.75 + .25 * np.sin(q * 46) * (q > .3)); a = dict(K0, hip=(0, 24), lean=18, head=8 + 8 * ease(q / 1.), nh=(24, 57), fh=(20, 51), ang=-61, wind=.2); V = eye_view('corvin', 1, 20 + 1. * u, 1000, 500, 0., **dict(a, head=8)); place(c, V, T, .3); fog(c, V, T, .3); figure(c, V, 'corvin', 0, 1, T, dark=.35, **a); embers(c, V, T, 34, RED, 1., 8, 1.5); shake(3 * (.22 < q < .84)); x, y = EYES['corvin']; .22 < q < .9 and spray(c, x + 30, y - 120 + 380 * CK[0], 130, (q * 5) % 1, 9, int(q * 5), 90, 120, ICE)
def last(c, q, u, T):   # he breathes out. He does not look back for long
    k = ease(q / .7); GLOW[0] = 1.3 - 1.0 * ease((q - .5) / 1.); br = 1.2 * np.sin(q * 3.4); a = dict(hip=(0, 44), lean=5 - 4 * k + .4 * br, head=8 - 9 * k, nh=(14, 42 + .5 * br), fh=(-5, 40), ang=-58, mood='cold9', wind=.62); V = eye_view('tobin', -1, 10.5 + .6 * u, 860, 400, 0., **dict(a, lean=1, head=-1)); W_ = View(-120, 3.3, 905); place(c, W_, T, .05, 5); figure(c, W_, 'corvin', -12, 1, T, dark=.75, side=.4, hip=(0, 20), lean=26, head=24, nh=(24, 59), fh=(21, 53), ang=-62, nf=(-19, 1.5), ff=(13, 0), wind=.3); fog(c, V, T, .45, 2, -140); figure(c, V, 'tobin', 0, -1, T, dark=.35, side=1.1, **a); embers(c, V, T, 60, big=1.5)
CUT = [(wide, 6), (raven, 3), (gaze, 3), (grip, 2), (lifts9, 2), (dash, 3), (first, 4), (lock, 3), (thrown, 4), (slam, 3), (apex, 3), (ember, 1.5), (strike, 2), (falls, 3), (cracked, 2.5), (last, 4)]
L_ = [round(n * B * FPS) / FPS for _, n in CUT]; T0 = np.concatenate([[0], np.cumsum(L_)]); LEN = float(T0[-1]); at_ = {f.__name__: float(t) for (f, _), t in zip(CUT, T0)}
def final(T):
    i = int(np.clip(np.searchsorted(T0, T + 1e-4, 'right') - 1, 0, len(CUT) - 1)); q = T - T0[i]; AN.CLOTH.scene(('dark', i if CUT[i][0] is not falls else i - 1)); CAM.update(shake=0., flash=None); GLOW[:] = [1., 1.]; CK[0] = 0; EYES.clear(); S = skia.Surface(W, H); CUT[i][0](S.getCanvas(), float(q), float(q / L_[i]), float(T)); o = post(S, T, T); k = cl((LEN - T) / .4) * cl(T / .25 + .15); return o if k == 1 else (o * k).astype(np.uint8)
def part(k, fn, n=4):
    N = round(LEN * FPS); p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', 'pipe:0', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-threads', '1', '-preset', 'medium', '-crf', '15', '-g', '48', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', fn], stdin=subprocess.PIPE)
    AN.CLOTH.warm(final, N * k // n / FPS); [p.stdin.write(final(i / FPS).tobytes()) for i in range(N * k // n, N * (k + 1) // n)]; p.stdin.close(); assert p.wait() == 0
if __name__ == '__main__':
    k, A_ = sys.argv[1], sys.argv[2:]
    if k == 'check': assert abs(sum(L_) - LEN) < 1e-6 and 19 < LEN < 21.5; [final(t + .01) for t in T0[:-1]]; print('ok', round(LEN, 2), 's', {a: round(b, 2) for a, b in at_.items()})
    if k == 'still': Image.fromarray(final(float(A_[0]))).save(A_[1])
    if k == 'sheet':   # four pictures of every cut (or of the cuts numbered)
        I_ = [int(x) for x in A_[1:]] or range(len(CUT)); P = [T0[i] + L_[i] * u for i in I_ for u in (.08, .36, .62, .92)]; o = Image.new('RGB', (640 * 4, 360 * -(-len(P) // 4)))
        for j, t in enumerate(P): o.paste(Image.fromarray(final(float(t))).resize((640, 360), Image.LANCZOS), (640 * (j % 4), 360 * (j // 4)))
        o.save(A_[0])
    if k == 'part': part(int(A_[0]), A_[1], int(A_[2]) if len(A_) > 2 else 4)
    if k == 'mix': import dark9_score; dark9_score.mix(A_[0], sys.modules['__main__'])
