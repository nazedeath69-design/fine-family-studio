# The second version of the film (director, 2 Jan: "remake the whole thing, you decide, make it better"): the same story in the darker style of dark9.py.
# Painted places (art/p_*.jpg) instead of drawn ones, thin lines, deep violet shadows, an edge of light on everybody, air in front of the lens. knights.py loads this, so every section has it.
import os, numpy as np, skia
from PIL import Image
import anime as AN, street as SR, opening_anime as OA, brand as BR
from anime import C4, M, v2, A, unit
ON = os.environ.get('LOOK9', '1') == '1'   # dark9.py switches it off
from staging import View
D9 = os.path.dirname(os.path.abspath(__file__)); INK = (10, 7, 22); cl = lambda x: float(np.clip(x, 0, 1)); mix = lambda a, b, k: tuple(a[i] * (1 - k) + b[i] * k for i in range(len(a))); mixi = lambda a, b, k: tuple(int(z) for z in mix(a, b, k))
# ---- line and colour
class Thin(AN.Pen):
    def __init__(p, c, lx=-1., line=AN.LINE): super().__init__(c, lx, line * .6)
    def part(p, q, m, k=2., lit=.7, w=1., dk=0, inner=()): return super().part(q, m, k * 1.45, lit * .7, w, dk, inner)   # more shadow, a smaller light
deep = lambda m: (INK, mixi(m[1], (30, 20, 66), .40), mixi(m[2], (92, 78, 140), .10), m[3])
if ON: AN.Pen = Thin
for k_ in list(M) if ON else (): M[k_] = deep(M[k_])
for k_, v_ in list(SR.WHO3.items()) if ON else (): SR.WHO3[k_] = ((INK, mixi(v_[0][1], (92, 40, 84), .30), *v_[0][2:]), *v_[1:])
# ---- the light of each place: dark over the figure, how much (head, feet), the edge and where it comes from, the other edge, what floats in the air
L = dict(arena=((34, 16, 52), .05, .52, (255, 214, 140), 1, (110, 120, 220), 'dust'), town=((34, 16, 52), .03, .42, (255, 206, 130), 1, (120, 130, 220), 'dust'), loft=((46, 18, 40), .04, .46, (255, 220, 140), -1, (200, 110, 90), 'dust'), smithy=((32, 10, 30), .10, .56, (255, 150, 60), -1, (90, 110, 200), 'ember'), cold=((14, 16, 48), .22, .66, (170, 200, 255), 1, (60, 70, 140), 'dust'),
    woods=((10, 34, 40), .08, .55, (206, 255, 170), -1, (60, 130, 150), 'leaf'), snow=((26, 34, 80), .06, .46, (226, 242, 255), -1, (110, 130, 220), 'snow'), lava=((34, 6, 24), .12, .30, (255, 120, 40), 1, (255, 70, 40), 'ember'), roofs=((44, 16, 54), .06, .50, (255, 190, 110), 1, (130, 110, 210), 'dust'), garden=((56, 24, 60), .03, .38, (255, 226, 170), 1, (220, 130, 190), 'petal'),
    hillday=((20, 26, 56), .04, .48, (255, 240, 190), 1, (110, 160, 210), 'dust'), hill=((40, 8, 46), .14, .66, (255, 150, 70), 1, (160, 70, 190), 'ember'), river=((24, 26, 60), .04, .44, (236, 246, 255), 1, (130, 150, 210), 'dust'), dusk=((44, 6, 40), .14, .66, (255, 120, 60), 1, (150, 60, 170), 'ember'), stars=((10, 12, 48), .22, .66, (190, 214, 255), 1, (90, 80, 190), 'dust'))
L['ruin'] = ((12, 12, 46), .20, .60, (255, 206, 180), 1, (130, 110, 255), 'ember')
AS = None   # the same shots in another place
NOW = dict(l=None, V=None)
mixl = lambda a, b, k: (mix(a[0], b[0], k), a[1] * (1 - k) + b[1] * k, a[2] * (1 - k) + b[2] * k, mix(a[3], b[3], k), a[4] if k < .5 else b[4], mix(a[5], b[5], k), a[6] if k < .5 else b[6])
one = lambda col: skia.Paint(ColorFilter=skia.ColorFilters.Blend(C4(tuple(int(z) for z in col)), skia.BlendMode.kSrcIn))
def lit(c, draw, X, Y, k, ht, l=None):   # record a figure, lay it down with the night of the place on it and a hard edge of light
    l = l or NOW['l']
    if l is None: return draw(c)
    R = skia.PictureRecorder(); draw(R.beginRecording(skia.Rect.MakeLTRB(-4000, -4000, 6000, 5000))); P = R.finishRecordingAsPicture(); box = skia.Rect.MakeLTRB(X - 150 * k, Y - (ht + 90) * k, X + 150 * k, Y + 40 * k); c.saveLayer(box, None); c.drawPicture(P)
    c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=skia.GradientShader.MakeLinear([(0, Y - ht * k), (0, Y)], [C4(tuple(map(int, l[0])), l[1]), C4(tuple(map(int, l[0])), (l[1] + l[2]) * .38), C4(tuple(map(int, l[0])), l[2])], [0, .5, 1.])))
    e = .9 + .62 * k ** .72
    for col, s, a in ((l[5], -l[4], .55), (l[3], l[4], .95))[1 if k < 2.6 else 0:]:
        c.saveLayer(box, skia.Paint(Alphaf=a, BlendMode=skia.BlendMode.kSrcATop)); c.saveLayer(box, one(col)); c.drawPicture(P); c.restore(); c.saveLayer(box, skia.Paint(BlendMode=skia.BlendMode.kDstOut)); c.translate(-s * e, .8 * e); c.drawPicture(P); c.restore(); c.restore()
    c.restore()
fig_ = AN.figure
def figure(c, X, Y, s, who, q, d=1, t=0., lx=-1., alpha=1., tint=None):
    if tint or alpha < 1 or NOW['l'] is None: return fig_(c, X, Y, s, who, q, d, t, lx, alpha, tint)
    lit(c, lambda c_: fig_(c_, X, Y, s, who, q, d, t, lx, alpha, tint), X, Y - s * max(0, min(q['nf'][1], q['ff'][1])), s, 92 * AN.BUILD['dain' if who == 'kaen' else who][0])
if ON: AN.figure = figure
# ---- Tobin's new clothes: a long red scarf like on the thumbnail, hair that gets out under the helmet, three old scratches
def shag(p, w, t): AN.locks(p, [((-7, 3), (-15, -5), 2.3, 1.2, 1.4), ((-8, 2), (-13.4, -11), 2.2, 1., 1.4), ((-6, 1), (-9, -13.4), 2., .6, 1.2)], 'sand', lambda k, z=0.: k * (.3 * np.sin(t * 4 + z) - w))
def scars(p, w, t): AN.locks(p, [((-3.4, 4), (-5.4, -4.6), 1.5, .5, .6), ((1.4, 5.2), (-.9, .9), 1.5, .8, .3), ((5, 5), (4.6, .6), 1.3, -.4, .3), ((8, 5), (9.6, -1.6), 1.3, -.8, .5)], 'sand', lambda k, z=0.: k * (.3 * np.sin(t * 4 + z) - .6 * w)); [p.stroke([(-2.6 + .8 * i, -3.9 - .7 * i), (.2 + .7 * i, -5.1 - .8 * i)], .2, (150, 40, 52), .9) for i in range(3)]
def p_smooth(P):   # more points on the same soft curve
    P = np.array(P); i = np.arange(len(P)); k = np.linspace(0, len(P) - 1, 5 * len(P)); from scipy.interpolate import CubicSpline; return [v2(*z) for z in CubicSpline(i, P)(k)]
def turned(p): v = p.c.getTotalMatrix().mapVector(0, 1); return max(.16, min(1., .3 - 1.1 * v.y() / max(1e-6, np.hypot(v.x(), v.y()))))   # lying down, the long tails lie close
def scarf(p, nk, U, sd, hc, hu, hs, hip, w, t, k, nh=None):   # two tails on the wind, and the thick roll round the neck
    for j, (L, am, o) in enumerate(((46, 5.5, 0.), (36, 4.5, 1.7))):
        L *= turned(p)
        a = np.radians(200 - 24 * min(1, abs(w)) + 9 * j); dr = -sd * max(.25, min(1, .25 + abs(w))) - U * .9 * (1 - min(1, abs(w)) * .86); dr = unit(dr); n = v2(-dr[1], dr[0]); P = [nk - sd * 3 - U * 1. + dr * L * i / 8 + n * am * (i / 8) ** .8 * np.sin(t * 9 - i * .85 + o) for i in range(9)]; ph = t * 6 + o; R_ = [(2.4 + 2.6 * min(1, i / 3)) * (.50 + .50 * abs(np.cos(ph - .55 * i))) * (1 - .15 * j) for i in range(9)]; e = P[-1] - P[-2]; e = unit(e); up_ = [b + n * r_ for b, r_ in zip(P, R_)]; lo = [b - n * r_ for b, r_ in zip(P, R_)]
        q = p.path(p_smooth(up_) + [P[-1] + e * 3.4 + n * R_[-1] * .9, P[-1] - e * .6, P[-1] + e * 2.2 - n * R_[-1]] + p_smooth(lo)[::-1], 0); p.part(q, 'scarf', 1.5, .8); p.clip(q); [p.stroke(p_smooth([b + n * r_ * f for b, r_ in zip(P, R_)][1:]), .45, M['scarf'][1], 1, 0) for f in (.35, -.3)]; p.c.restore()
def roll(p, nk, U, sd, hc, hu, hs, hip, w, t, k, nh=None):
    g = lambda a, b: nk + sd * a + U * b; q = p.path([g(-6.6, -.8), g(-5.6, 3.6), g(-.6, 4.0), g(5.2, 3.2), g(7.4, -.4), g(5.4, -4.4), g(-.4, -6.2), g(-5.6, -4.6)], 1); p.part(q, 'scarf', 2., .9); p.clip(q); [p.stroke([g(-6, a), g(0, a - 2.6), g(7, a - .6)], .7, M['scarf'][1]) for a in (2.4, -.6)]; p.stroke([g(-6, 1.4), g(0, -1.2), g(7, 1.)], .3, M['scarf'][3]); p.c.restore()
def pot9(): import inspect, knights; e = dict(knights.__dict__); exec(inspect.getsource(knights.pot).replace('(2.2, 4)]', '(2.1, 6)]'), e); return e['pot']   # so near, the end of its rib would look out under the brim
def wear(KIT, both, on2, plate1, quilt, crooked): M['scarf'] = (INK, (74, 8, 26), (196, 30, 34), (255, 120, 84)); KIT['tobin'] = dict(under=both(scarf, quilt), over=both(plate1('tin'), roll, on2(shag), on2(scars), on2(pot9())), hold=crooked)
# ---- where a blade went: one soft curve, wide at the tip and gone at the tail, a light around it
def smear(p, O, I, cols, a=1.):
    if len(O) < 3: return
    O, I = (np.array(p_smooth(z)) for z in (O, I)); k = np.linspace(1, 0, len(O))[:, None] ** .8; glow = cols[2] if sum(cols[2]) < 640 else mixi(cols[2], (150, 120, 255), .6)
    for al, h, c_, b in ((.5, .8, glow, 6), (.85 * a, .8, glow, 0), (a, .34, cols[3], 0)): p.c.drawPath(p.path(np.vstack([O, (O + (I - O) * h * k)[::-1]]), 1), skia.Paint(AntiAlias=True, Color=C4(glow if b else c_, al), BlendMode=skia.BlendMode.kPlus if b else skia.BlendMode.kSrcOver, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, b) if b else None))
if ON: import battle_fx as FX; FX.smear = smear
# ---- the painted places
SAMP = skia.SamplingOptions(skia.CubicResampler.Mitchell()); BG = {}; FL = dict(arena=.80, arena2=.80)   # how far down the painting people stand
def art(n):
    if n not in BG: im = Image.open(f'{D9}/art/p_{n}.jpg').convert('RGB'); BG[n] = skia.Image.fromarray(np.dstack([np.asarray(im), np.full(im.size[::-1], 255, np.uint8)]), colorType=skia.kRGBA_8888_ColorType)
    return BG[n]
has = lambda n: os.path.exists(f'{D9}/art/p_{n}.jpg')
def picture(c, V, n, a=1., blur=0., par=.34):
    im = art(n); gy = 4 * V.at((0, 0), 40)[1]; k = max(1920 / im.width(), 1920 / im.width() * (1.10 + .20 * (V.s - 1.2))); w, h = im.width() * k, im.height() * k; x = float(np.clip(960 - w / 2 - V.cx * V.s * 4 * par, 1980 - w, -60)) if w > 2040 else 960 - w / 2; y = float(np.clip(gy - h * FL.get(n, .82), 1140 - h, -60)) if h > 1200 else 540 - h / 2
    b = max(0., blur * 2.6, (V.s - 2.6) * 2.2); c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), SAMP, skia.Paint(Alphaf=float(a), ImageFilter=skia.ImageFilters.Blur(b, b, skia.TileMode.kClamp) if b > .6 else None))
    return gy
def fog(c, V, T, col, a, y):
    for u, e, g in np.random.default_rng(4).uniform(0, 1, (6, 3)):
        r = 300 + 420 * e; x = (u * 2700 + T * 16 * (1 + g) - V.cx * V.s * 2) % 2700 - 400; c.save(); c.translate(float(x), float(y - 20 + 70 * g)); c.scale(1, .17); c.drawCircle(0, 0, float(r), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((0, 0), float(r), [C4(tuple(map(int, col)), a * (.4 + .6 * g)), C4(tuple(map(int, col)), 0)]))); c.restore()
def painted(name, to=None, more=None, e0=0.):
    """name = the painting. to = a second painting it turns into with e (0..1, afternoon to sunset). more(c, V, T, **) = what is still drawn in it"""
    def deco(old):
        import inspect; takes = set(inspect.signature(old).parameters); rest = any(p.kind is p.VAR_KEYWORD for p in inspect.signature(old).parameters.values())
        def f(c, V, T, n=0., *a, e=e0, sun=1., li=1., **k):
            if name == 'river' and a: e, a = a[0], ()
            if AS and ON: NOW.update(l=L[AS], V=V); gy = picture(c, V, AS, 1., n); return fog(c, V, T, L[AS][5], .24, gy)
            d = to and e > .5; l = mixl(L[name], L[to], e) if to else L[name]; NOW.update(l=l, V=V); shown = [x for x in (name, to) if x and has(x)]
            if not ON or not shown or (to and len(shown) < 2): return old(c, V, T, n, *a, **{**k, **{n_: v for n_, v in (('e', e), ('sun', sun), ('li', li)) if n_ in takes or (rest and v < 1 and n_ != 'e')}})
            gy = picture(c, V, name if e < .999 or not to else to, 1., n); 0 < e < .999 and to and picture(c, V, to, e, n); sun < 1 and c.drawColor(C4((12, 6, 34), .46 * (1 - sun))); li < 1 and c.drawColor(C4((8, 5, 20), 1 - li))
            fog(c, V, T, mix(l[3], l[5], .55), .20, gy); more and more(c, V, T, n, *a, **k)
        f.__name__ = old.__name__; return f
    return deco
# ---- air in front of the lens and the last grade, over every shot that plays in a place
def air(c, V, T, kind, col):
    p = AN.Pen(c, -1, 1.); R = np.random.default_rng(11).uniform(0, 1, ({'snow': 90, 'dust': 30, 'ember': 44, 'leaf': 22, 'petal': 26}[kind], 4)); vx, vy = dict(snow=(-260, 190), dust=(14, -9), ember=(46, -74), leaf=(-70, 60), petal=(-90, 46))[kind]
    for a, b, g, h in R:
        x = (a * 2200 + vx * (.5 + g) * T + 34 * np.sin(T * 1.4 + 9 * h) - V.cx * V.s * (1 + 2 * g)) % 2200 - 140; y = (b * 1300 + vy * (.5 + g) * T) % 1300 - 110; r = 1.2 + 3. * g * g
        if kind in ('leaf', 'petal'): w = T * 2 + 9 * h; s = 5 + 9 * g; p.fill(p.path([(x + s * np.cos(w), y + s * np.sin(w)), (x + .5 * s * np.cos(w + 1.6), y + .5 * s * np.sin(w + 1.6)), (x - s * np.cos(w), y - s * np.sin(w)), (x + .5 * s * np.cos(w - 1.6), y + .5 * s * np.sin(w - 1.6))], 1), ((168, 206, 96), (214, 160, 70))[int(h > .5)] if kind == 'leaf' else (246, 168, 190), .8)
        elif kind == 'snow': p.dot(x, y, r * 1.5, (236, 244, 255), .35 + .5 * g)
        else: q = (.5 + .5 * np.sin(T * (2 + 3 * a) + 20 * h)) * (1. if kind == 'ember' else .5); p.glow(x, y, 6 * r, col, .7 * q); p.dot(x, y, r, (255, 238, 210), q)
shot_ = OA.shot
def shot(f, q, n, t, T, i):
    def g(c, u, q_, T_):
        NOW.update(l=None, V=None); f(c, u, q_, T_); l, V = NOW['l'], NOW['V']
        if l is None: return
        air(c, V, T_, l[6], tuple(map(int, l[3]))); c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kMultiply, Shader=skia.GradientShader.MakeRadial((960, 500), 1250, [C4(tuple(int(255 + (v - 255) * (z ** 2.2)) for v in (96, 80, 130))) for z in np.linspace(0, 1, 12)], list(map(float, np.linspace(0, 1, 12))))))
    g.__name__ = f.__name__; return shot_(g, q, n, t, T, i)
if ON: OA.shot = shot
_G = []
def finish(o):   # soft, deep, a fine grain; no more flat steps of light
    _G or _G.append(np.random.default_rng(3).normal(0, 1, (1180, 2020)).astype(np.float32)); x = o.astype(np.float32) / 255; l = x.mean(2, keepdims=True); x = x * (.82 + .24 * x) + (1 - np.clip(l / .3, 0, 1)) * (.012, .004, .030); a, b = np.random.default_rng(int(OA.HE.CLOCK[0] * 24)).integers(0, 90, 2); return (np.clip(x + .010 * _G[0][a:a + o.shape[0], b:b + o.shape[1], None], 0, 1) * 255).astype(np.uint8)
if ON: BR.print_ = finish
def backdrop(c, n, dim=.35, blur=3., z=1.06):   # a painting behind something that is not a place, like the bell
    if ON and has(n): im = art(n); w = 1920 * z; h = w * im.height() / im.width(); c.drawImageRect(im, skia.Rect.MakeXYWH(960 - w / 2, 540 - h / 2, w, h), SAMP, skia.Paint(ImageFilter=skia.ImageFilters.Blur(blur, blur, skia.TileMode.kClamp))); c.drawColor(C4((16, 6, 24), dim))
# ---- bodies with shape (director, 2 Jan): wider shoulders, a waist, thighs and calves, smaller heads. Heights stay, so every planned step and hit still fits
SHAPED = dict(tobin=(.97, 1.10, 1.04, .80, .88, 1.08, 1.10, .74, 0), elin=(1.0, .88, .88, .64, 1.06, .86, 1.0, .73, .62), corvin=(1.38, 1.70, 1.60, 1.04, 1.02, 1.52, 1.30, .62, 0), garrick=(1.15, 1.30, 1.24, .80, .84, 1.12, 1.06, .66, 0))
CUTS9 = dict(tobin=dict(ln=10, guard='leather'), elin=dict(ln=12, guard='leather'), corvin=dict(ln=15, guard='raven'), garrick=dict(ln=16, guard='gold'))   # shorter coats: the legs are seen; guards on the forearms
def shaped(on=1):
    AN.FORM[0] = on
    if on: AN.BUILD.update({k: v for k, v in SHAPED.items() if k in AN.BUILD}); [AN.WEAR[k].update(v) for k, v in CUTS9.items() if k in AN.WEAR]
