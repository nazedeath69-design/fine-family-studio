# "She stood in front", section 8 of SCRIPT_3.md, the people's half: ri_ the thing rises and RUNA stands, ho_ he holds her, me_ he mends her. Between ho_ and me_ comes stars.py (po_).
#   f(c, u, q, T), SHOTS_, SAY_, CUES_ as everywhere. Lengths come from the voices. bare8 = DAIN without his scarf (it lies on RUNA from ho_scarf on).   python3 stands.py = self-check
from jubilee import *
from below8 import *
from dance import dark
from mender import run_
import mender as ME, temple as TE
TUNE7.update({(101, 1): 1.30, (102, 1): 2.10, (103, 1): 2.70})   # second part of a line: measured in the pauses of voice/*.wav, as in jubilee
AN.MOOD.update(numb=(1.02, -1.0, .9, 'frown'), numb_t=(1.02, -.95, .9, 'small'), numb_w=(1.0, -1.15, 1.0, 'wave', 'tear'), faint=(.52, -.55, .5, 'smile'), faint_t=(.52, -.55, .5, 'small'), gone=(0, -.25, .3, 'line'), wake=(.50, -.35, .5, 'smile'), wake_t=(.50, -.35, .5, 'small'), plead=(.95, -1.1, 1.1, 'small', 'tear'), brave=(.74, .75, -.5, 'line'), brave_t=(.74, .75, -.5, 'small'), happy=(0, -.9, .9, 'grin', 'tear'))
AT8 = lambda n: sys.modules['part8_anime' if 'part8_anime' in sys.modules else '__main__'].st8(n)
SNOW8 = tuple(hx(z) for z in '26305e 6a7cb4 a4b6e0 dfe9ff'.split()); COLD8 = tuple(hx(z) for z in '1a1a38 4a4a72 8a84a4 d8cfd8'.split()); HUM8 = (130, 128, 255)
# ---- the place: the same square, now under snow
def sq8(c, V, T, blur=0, mood='scared', li=0., do=None, show=0, bed=0., **k):   # show = the crowd near and in colour; li = how much cold light comes out of the ground behind them
    def f(): square8(c, V, T, do=do or HUSH7, mood=mood, snow_t=T * .8 + 9, **k); bed8(c, V, bed)
    def far():   # only snow: the people are far away and dark, the lanterns hardly burn
        with greyed(c, .55): sq7(c, V, T, do=HUSH7, mood='still', gap=(-999, 999), **k)
        with big(c) as p: h0, h1 = V.at((0, 130), 300)[1], V.at((0, 0), 110)[1]; c.drawColor(C4((12, 16, 54), .46)); c.drawRect(skia.Rect.MakeLTRB(-60, -60, 540, 400), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, float(h0)), (0, float(max(h1, h0 + 9)))], [C4((96, 112, 176), 0), C4((96, 112, 176), .40)])))
        bed8(c, V)
    f = f if show else far
    if blur:
        with soft(c, blur): f()
    else: f()
    if li > 0:
        with big(c) as p: p.glow(*V.at((150, 0), 90), 190 * V.s, HUM8, .55 * li)
def fl8(c, V, T, wind=5.): snow(c, V, T, wind)
# ---- RUNA lies. The crack runs from her shoulder to her heart, as a bowl cracks
def crack8(light=1., gold=0., T=0.):   # light 0..1 = what still shines out of it, gold 0..1 = how much of it is painted
    def f(p, nk, U, sd, hc, hu, hs, hip, w, t, *z):
        a, b = nk - sd * 3.6 - U * 2.2, hip + U * 14.5 + sd * 3.4; g = lambda u, e: a + (b - a) * u + v2(U[1], -U[0]) * 0 + unit(v2(-(b - a)[1], (b - a)[0])) * e
        L = [g(0, 0), g(.16, 1.), g(.34, -.7), g(.52, .9), g(.66, -.8), g(.84, .6), g(1, 0)]; B = ([L[1], g(.28, 3.8)], [L[2], g(.44, -3.4), g(.58, -4.2)], [L[3], g(.66, 3.9)]); fl = .9 + .1 * np.sin(t * 7) * np.sin(t * 4.3)
        gold < 1 and p.stroke(L, 5., (70, 46, 104), .22 + .2 * light, 0)
        for l in (L, *B):
            m = .7 if l is not L else 1.; p.stroke(l, 1.5 * m, (44, 18, 36), 1., 0); light > .01 and p.stroke(l, 1. * m, mix_((120, 62, 52), (255, 186, 84), min(1, light * 1.5)), 1, 0); light > .05 and p.stroke(l, .5 * m, mix_((190, 110, 70), (255, 252, 226), min(1, light * fl * 1.3)), 1, 0)
        if gold > 0:
            for l, t0, t1 in ((B[0], .2, .4), (B[1], .38, .62), (B[2], .6, .8), (L, 0., 1.)):
                n = len(l) - 1; s = np.clip((gold - t0) / (t1 - t0), 0, 1) * n; i = min(int(s), n - 1); q = l[:i + 1] + [l[i] + (l[i + 1] - l[i]) * (s - i)]; s > 0 and [p.stroke(q, w_, k_, 1, 0) for w_, k_ in ((1.25, (84, 34, 16)), (.85, (246, 180, 62)), (.34, (255, 246, 190)))]
    return f
def soot8(c, f, a=.20): c.saveLayer(None, None); f(); c.drawColor(C4((34, 28, 44), a), skia.BlendMode.kSrcATop); c.restore()
def laid(h, r, x, y): a = np.radians(r); return (float(x * np.cos(a) - y * np.sin(a)), float(h + x * np.sin(a) + y * np.cos(a)))   # a place in the world, seen from her hip, in the numbers of a pose that stands
@contextmanager
def flat8(sit=0):   # her skirt is cut for standing or sitting; on her back the legs are straight, so it falls as when she stands
    if sit: yield; return
    F = SR.WHO3['runa']; SR.WHO3['runa'] = (F[0], all_(lambda p, nk, U, sd, hc, hu, hs, hip, *a: TE.apron(p, nk, U, sd, hc, hu, hs, v2(hip[0], 40.) * 0 + LOW8(hip), *a), on_(TE.brushes)), *F[2:])
    try: yield
    finally: SR.WHO3['runa'] = F
class LOW8(np.ndarray):   # the same point, but it says it stands
    def __new__(k, h): return np.asarray(h, float).view(k)
    def __getitem__(s, i): return 40. if isinstance(i, int) and i == 1 else np.asarray(s)[i]
def lie(c, V, T, x=0., h=8.5, r=-84., light=1., gold=0., z=0., tone=NIGHT7, sh=.3, **p):   # on her back, head to the left. Numbers of the pose as if she stood
    q = {**dict(hip=(0, h), nf=laid(h, r, 47, -4.5), ff=laid(h, r, 46, -3), nh=(5, h - 5), fh=(4, h - 3), lean=0, bend=0, head=0, mood='gone', look=(.3, .2), blink=0, wind=.02, roll=r), **p}
    with flat8(r > -70): soot8(c, lambda: ru7(c, V, x, 1, dict(q, over=crack8(light, gold, T)), T, z, tone, sh=sh), .14); a = np.radians(r); g = max(light, .22 * (gold > 0))
    with big(c) as p: p.glow(*V.at((x + .84 * 22 * np.sin(a), .84 * (h + 22 * np.cos(a)) + 3), z), 34 * V.s, (255, 190, 100), .5 * g * (.92 + .08 * np.sin(T * 7)))
def shawl(c, V, T, x0, x1, k=1., h=14., dy=0.):   # his red scarf, spread over her
    c.saveLayer(None, None)
    with world(c, V, x0) as p:
        w = (x1 - x0) * k; X = np.linspace(0, 1, 9); top = [(w * a, dy + h * (1 - .30 * a) + .9 * np.sin(a * 11 + 1)) for a in X]; low = [(w * a + 2.5 * (a - .5) + 1.4 * np.sin(a * 17), dy + 1.3 + 1.1 * np.sin(a * 13 + 2) + .15 * np.sin(T * 2 + 6 * a)) for a in X][::-1]
        for z, m in ((w * 1.02, 1.), (-1.5, -1.)): p.part(p.tube([(z - 3 * m, dy + 5), (z + 2 * m, dy + 1.9), (z + 8 * m, dy + 1.3)], (3.2, 2.2, 1.5)), 'red', 1.2, .6)   # its two ends lie in the snow
        q = p.path(top + low, 1); p.part(q, 'red', 2.6, .9); p.folds(q, [[(w * (a + .05), dy + h), (w * a, dy + h * .55), (w * (a + b), dy + 1.5)] for a, b in ((.10, .05), (.27, -.03), (.50, .05), (.70, -.02), (.88, .03))], 'red', 2.2); p.clip(q); p.stroke([(0, dy + h * .62), (w * .35, dy + h * .5), (w * .7, dy + h * .52), (w, dy + h * .36)], .7, M['red'][1], .8); p.c.restore()
    AN.wash(c, NIGHT7, (0, float(4 * V.at((0, h))[1])), (0, float(4 * V.at((0, 0))[1]))); c.restore()
@contextmanager
def bare8():   # DAIN without his scarf: an open collar of the same blue, nothing in the wind. 2.6 = how figure() draws that one piece
    PT, D = AN.Pen.part, AN.CLOTH.drape; AN.Pen.part = lambda p, q, m, k=2., *a, **b: PT(p, q, 'blue' if m == 'red' and k == 2.6 else m, k, *a, **b); AN.CLOTH.drape = lambda who_, t, S, *a: [[v2(*z) for _ in P] for z, P in zip(S['roots'], D(who_, t, S, *a))] if who_[1] == 'scarf' else D(who_, t, S, *a)
    try: yield
    finally: AN.Pen.part, AN.CLOTH.drape = PT, D
@PL.lru_cache(8)
def blue_(who, k, PIC=PL._pic):   # his close-up with the scarf in the blue of his coat: the red one lies on her
    im, gl = PIC(who, k); a = im.toarray(colorType=skia.kRGBA_8888_ColorType).copy(); z = a[..., :3].astype(np.float32); m = (z[..., 1] < .45 * z[..., 0]) & (z[..., 0] > 40); m[:int((215 - PL.Y0) / PL.HH * len(a))] = False
    assert m.any(); z[m] = z[m][:, :1] * np.float32((.42, .62, 1.05)); a[..., :3] = np.clip(z, 0, 255); return skia.Image.fromarray(a, colorType=skia.kRGBA_8888_ColorType), gl
def arm8(nh, fh):   # the gold on his forearm without the chain: for shots where the chain would hang into the ground
    def f(p, nk, U, sd, hc, hu, hs, hip, *a): nh_, t = v2(*nh), hip + U * 27; S = t - sd * (2.8 - 5.2 * np.clip((nh[0] - fh[0]) / 46, -1, 1)) - U * 1.2; e, h = AN.bend_(S, nh_, 17., 16.6, -1); AN.seams_(p, e, h)
    return f
def dk(c, V, x, d, p, T, z=0., scarf=1, **k):   # DAIN here: nothing on his back, both hands free
    if p.get('cuff') == 0: p = {**p, 'over': arm8(p['nh'], p['fh'])}
    f = lambda: man(c, V, 'kaen', x, d, dict(P(), **{**dict(prop=None, cuff=1, wind=.10, blink=blink(T, 4), mood='numb'), **p}), T, z, NIGHT7, **k)
    if scarf: f()
    else:
        with bare8(): f()
KN8 = dict(hip=(0, 17), nf=(-15, 1), ff=(-11, 1)); EDGE8 = (190, 212, 255)
def pim8(c, V, T, x, d, mood='cry', z=6., **p): who(c, V, 'pim', x, d, dict(P(), **{**dict(prop=None, hip=(0, 15), nf=(-12, 1), ff=(-9, 1), lean=10, head=10, nh=(15, 22), fh=(17, 21), mood=mood, look=(.6, -.7), wind=.06, blink=0), **p}), T, z, NIGHT7, .3)
def brush8(p, x, y, a, k=1.):   # the thin one: a red handle, a tip that is gold. (x, y) = the tip, a = where the handle points
    p.c.save(); p.c.translate(float(x), float(y)); p.c.rotate(float(a)); p.c.scale(k, k); p.part(p.tube([(5.4, 0), (15, 0), (27, 0)], (.9, 1., .7)), 'red', .5, .3, .7); p.part(p.tube([(4, 0), (6, 0)], (1.1, 1.)), 'iron', .4, .3, .6); p.part(p.path([(0, 0), (2.4, 1.1), (4.6, .9), (4.6, -.9), (2.4, -1.1)], 1), 'gold', .5, .3, .7); p.c.restore()
def half8(c, V, x, z, s, rot, y=6.):   # one half of his old shield. s = which
    c.saveLayer(None, None)
    with world(c, V, x, z) as p:
        c.translate(0, float(y)); c.rotate(float(rot)); Z_ = [(2, 24), (-1, 13), (3, 6), (-2, -1), (2, -8), (-1, -15), (1, -24)]; q = p.path(Z_ + [(30 * s, -24), (30 * s, 24)], 0); p.clip(q); shield7(p); p.c.restore(); I_ = [v2(*a) for a in Z_[1:-1]]; p.stroke(I_, 1.6, (34, 18, 26), 1, 0); p.stroke([a + (.5 * s, 0) for a in I_], .6, (232, 190, 130), 1, 0)
    AN.wash(c, NIGHT7, (0, float(4 * V.at((0, 30), z)[1])), (0, float(4 * V.at((0, 0), z)[1]))); c.restore()
    with big(c) as p: X, Y = V.at((x, 0), z); k = V.s * kz(z); p.fill(p.path([(X + a * k, Y + b * k) for a, b in ((-22, 3), (-14, -2.4), (-2, -3.4), (10, -2.6), (21, 1), (20, 5), (-20, 6))], 1), SNOW8[1])
def bits8(c, V, x): half8(c, V, x - 22, 56, -1, 20, 15); half8(c, V, x + 14, 50, 1, -74, 18)
# ---- ri_. ALDRIC on the right, DAIN on the far left, PIM in the middle, and the hand over PIM
PX8, WX8 = 56., -330.
def wide8(c, V, T, **k): square8(c, V, T, do=HUSH7, **{**dict(mood='scared', snow_t=T * .8 + 9), **k})
def ri_hand(c, u, q, T):   # out of the split square comes a hand of black stone. Fingers first, higher and higher
    k = ease((q - .2) / 1.7); cl = ease((q - 1.9) / .6); shake(1.2 + 3.5 * np.sin(np.pi * np.clip(q / 2., 0, 1))); V = aim(-10, lerp(74, 128, ease(u)), lerp(1.16, .92, ease(u)), 146)
    def g_(k):
        with big(c) as p: p.glow(*V.at((-20, 40 + 150 * k), 230), 210 * V.s, COLDL[1], .6 * k)
    def it(): c.save(); c.clipRect(skia.Rect.MakeLTRB(-400, -900, 2400, float(4 * V.at((0, 2), 200)[1]))); dark8(c, V, -20, 20, 170, 70 * k, 220, .8); g_(k); k > 0 and hand8(c, V, T, -30 + 16 * cl, lerp(-190, 214, k) - 14 * cl, -152 + 20 * ease(q / 2.8) + 12 * cl, 1. - .42 * cl, 220, 1.1, sh=0); c.restore(); _dust8(c, V, (q - .3) % .9 if .3 < q < 2. else q - 1.2 if q > 2. else 0)
    wide8(c, V, T, mid=it, mood=('scared', 'oh_'))
    SI.al(c, V, 150, -1, dict(ON_, hip=(0, 43), lean=-6, nh=(14, 46), fh=(-10, 44), prop=None, mood='ashen', look=(.6, .9), wind=.3), T, age=1., gold=0.); pim8(c, V, T, PX8, -1, 'scared', 0, hip=(0, 44), nf=(-6, 0), ff=(6, 0), lean=-6, head=-12, look=(.3, 1.), nh=(12, 46), fh=(14, 44)); soot8(c, lambda: ru7(c, V, -96, 1, dict(**ON_, nh=(12, 50), fh=(8, 42), ang=0, prop=1, hold=on_arm, mood='scared', look=(.3, 1.), head=-10), T, -4))
def _dust8(c, V, f):
    if 0 < f < 1.1:
        with big(c) as p: [FX.puffs(p, *V.at((x, 4), 190), 34 * V.s, f / 1.1, 6, i, 0, .25, COLD8, size=.25, flat=.45) for i, x in enumerate((-130, -50, 40, 110))]; FX.chunks(p, V, -20, 30, f, 9, 5, .7, 4, BLK8[1:])
def ri_eye(c, u, q, T):   # a crown, and then an eye. Over the roofs, where there was only sky
    k = ease(q / 1.5); V = View(50, 102, .80 + .04 * u); o = ease((q - 1.7) / .45); shake(1.2 + 3 * np.exp(-4 * abs(q - 1.75))); wide8(c, V, T, mid=lambda: None, mood='scared'); c.save(); Y = V.at((0, 118), 300)[1]; c.clipRect(skia.Rect.MakeLTRB(-400, -900, 2400, float(4 * Y + 90))); it8(c, V, T, o, (lerp(.8, -.5, sm_(2.2, 2.6, q)), -.9), .5 * (q > 2.2), lerp(-330, 0, k), 1., 4 * (1 - k)); c.restore()
    near7(c, V, T, HUSH7, gap=(-20, 20)); q > 1.7 and dark(c, .12 * o)
def ri_all(c, u, q, T):   # they look at it. And then they all look at the one man who has always saved them
    V = aim(-4 + 8 * u, 88, 3.1 + .15 * u, 126); sq8(c, V, T, 7, show=1); dark(c, .25)
    for i, (w, x, z, t0) in enumerate((('weaver', -50, 22, .75), ('clerk', 46, 26, .95), ('gran', -16, 4, 1.15), ('mason', 20, 0, .85))): k = sm_(t0, t0 + .3, q); SR.body(c, V, T, w, x, z, 1, 'hear', NIGHT7, i=i, head=lerp(-16, 0, k), look=(lerp(.2, .9, k), lerp(1., 0, k)), mood='scared' if k < .5 else 'awe')
def ri_aldric(c, u, q, T):   # he sees that they look at him
    k = ease((q - .7) / .4); dark7(c, T)
    with greyed(c, .55): face(c, 'aldric', -6 * k, 7, 1.12 + .08 * u, DIM(.10, .36, (18, 14, 60)), (176, 180, 255), lid=1., look=lerp(-3, 5, k), brow=1.3, mouth=4 if q > .5 else 0)
SHOVE8 = .75
def ri_runs(c, u, q, T):   # ALDRIC RUNS. He pushes PIM aside, and the hand is already over her
    f = q - SHOVE8; x = 168 - 105 * q - 90 * max(0, f) ** 1.5; V = aim(lerp(74, 34, ease(u)), 62, 1.72, 150); shake(1.); wide8(c, V, T, gap=(-170, 230)); k = ease(f / .4) if f > 0 else 0; a = ease((q - .9) / 1.4)
    with big(c) as p: X, Y = V.at((40, 0)); p.fill(p.path([(X + 130 * V.s * a * np.cos(t), Y + 22 * V.s * a * np.sin(t)) for t in np.linspace(0, 6.28, 25)[:-1]], 1), (5, 5, 24), .55 * a)
    pp = dict(hip=(0, 44), nf=(-6, 0), ff=(6, 0), lean=-4, head=-10, look=(.3, 1.), nh=(12, 46), fh=(14, 44)) if f < 0 else sq([(0, dict(hip=(0, 44), lean=-4, head=-10, nf=(-6, 0), ff=(6, 0), nh=(12, 46), fh=(14, 44))), (.18, dict(hip=(-3, 34), lean=-34, nf=(6, 5), ff=(14, 2), nh=(20, 50), fh=(-20, 34))), (.42, dict(hip=(0, 10), lean=-22, bend=4, head=4, nf=(27, 1), ff=(23, 1), nh=(-16, 5), fh=(-19, 6))), (9, {})], f)
    r = dict(run_(q * 2.7), mood='fear', look=(.8, .2), wind=.9)
    if abs(f) < .22: r.update(nh=(26, 52), fh=(23, 48))
    SI.al(c, V, x, -1, dict(r, prop=None), T, 6, age=1., gold=0.)
    pim8(c, V, T, PX8 - 6 * k, -1 if f < 0 else 1, z=-4, **{**pp, 'mood': 'scared' if f < .8 else 'fear', 'look': (.3, 1.) if f < 0 else (-.5, .6) if f < .7 else (.2, 1.)})
    with big(c) as p: 0 < f < .6 and FX.puffs(p, *V.at((PX8 - 6, 1)), 24 * V.s, f / .6, 7, 2, .2, .3, SNOW8, size=.2, flat=.35)
def slab8(c, V, T, sag=0.):   # the side of a house that came loose; his hands are under it, forty people behind him
    with world(c, V, WX8, 16) as p: c.translate(0, -sag); q = p.path([(-128, 92), (-40, 88), (22, 90), (58, 102), (50, 130), (66, 168), (30, 226), (-20, 240), (-136, 232)], 0); p.part(q, 'stone_', 8, 1.8); p.clip(q); [p.stroke([(-136, y), (70, y + 2)], .9, M['stone_'][0], .6) for y in range(104, 240, 14)]; [p.stroke([(x + 9 * (i % 2), y), (x + 9 * (i % 2), y + 14)], .9, M['stone_'][0], .6) for i, y in enumerate(range(104, 232, 14)) for x in range(-130, 70, 22)]; w = p.path([(-84, 132), (-84, 176), (-52, 176), (-52, 132)]); p.fill(w, (20, 20, 50)); p.stroke(w, 3, M['stone_'][0]); p.c.restore(); p.part(p.path([(-140, 0), (-140, 96), (-112, 92), (-116, 46), (-108, 0)], 0), 'stone_', 5, 1.2)
HOLD8 = lambda T, **k: {**SI.bear7(0, 34 + .5 * np.sin(T * 19)), 'mood': 'heave', **k}
def under8(c, V, T): [SR.body(c, V, T, w, WX8 + x, z, 1, 'hear', NIGHT7, i=i, mood='scared', head=6) for i, (w, x, z) in enumerate((('weaver', -98, 34), ('lad', -74, 40), ('gran', -52, 30), ('lass', -84, 22), ('girl', -34, 36), ('miller', -62, 14)))]
def ri_far(c, u, q, T):   # DAIN is on the other side of the square, and he cannot let go. For the first time he is too far away
    V = aim(lerp(-286, -130, ease((q - .7) / 1.5)), lerp(92, 104, ease((q - .7) / 1.5)), lerp(1.3, .74, ease((q - .7) / 1.5)), 146); shake(.8); wide8(c, V, T); hand8(c, V, T, 20, lerp(330, 236, ease(u)), 0, 1., 0, 1.); pim8(c, V, T, PX8 - 6, 1, 'fear', 4, hip=(0, 10), lean=-22, nf=(27, 1), ff=(23, 1), nh=(-16, 5), fh=(-19, 6), look=(.2, 1.)); soot8(c, lambda: ru7(c, V, -34, 1, dict(P(), **{n: v for n, v in run_(q * 2.2).items() if n in ('hip', 'nf', 'ff')}, lean=14, nh=(15, 50), fh=(8, 46), ang=0, prop=1, hold=on_arm, mood='vow_s', look=(.9, .1), wind=.4), T, 0)) if q > 1.5 else None
    under8(c, V, T); slab8(c, V, T); SI.dn(c, V, WX8, 1, HOLD8(T, look=(.9, .1), head=-4), T, 2)
def ri_face(c, u, q, T):   # his face
    cold_(c, View(-300, 20, 2.), T); sh = .8 * np.sin(q * 47); k = sm_(.35, .55, q); face(c, 'dain', 3 + sh, 7 + 2 * u, .96 + .05 * ease(u), DIM(.24, .36, (10, 12, 50)), EDGE8, mend=1., lid=lerp(.7, 1.15, k), look=5, mouth=0 if k < .5 else 5, brow=lerp(-.6, 1.4, k))
    with big(c) as p: [p.dot(480 * a, (300 * b + 160 * T * (1 + k_)) % 300 - 10, .8 + 1.4 * k_, (150, 146, 170), .8) for a, b, k_ in R_(6).uniform(0, 1, (20, 3))]
STAND8 = dict(hip=(-3, 37), lean=14, nf=(-15, 0), ff=(16, 0), nh=(26, 46), fh=(18, 42))   # as he stood in front of the five, a thousand years ago
def shade8(c, V, x, a):   # the shadow of the hand on the ground
    with big(c) as p: X, Y = V.at((x, 0), -6); p.fill(p.path([(X + 140 * V.s * a * np.cos(t), Y + 15 * V.s * a * np.sin(t)) for t in np.linspace(0, 6.28, 31)[:-1]], 1), (5, 5, 24), .62 * a)
def runa8(c, V, T, x, d, p, z=0.): soot8(c, lambda: ru7(c, V, x, d, {**dict(ang=0, prop=1, hold=on_arm, mood='brave', wind=.3), **p}, T, z))
def ri_front(c, u, q, T):   # RUNA steps in front of PIM and lifts the old shield, the way he does it. She even stands like him
    k = ease(q / .7); a = ease((q - .75) / .6); V = aim(12, 52, 1.95 + .15 * ease(u), 142); shake(.8 + 1.2 * u); sq8(c, V, T, 2.5, show=1, gap=(-170, 230)); dark(c, .22 + .22 * ease(u)); shade8(c, V, 24, .55 + .3 * u); hand8(c, V, T, 20, lerp(196, 158, u), 0, 1., sh=0)
    pim8(c, V, T, PX8, -1, 'fear' if q < 1.4 else 'awe', 6, hip=(0, 12), lean=-4, nf=(-12, 1), ff=(-9, 1), nh=(15, 20), fh=(17, 19), look=(.6, .5)); w = run_(1.2 + q * 1.8); p0 = dict(hip=(0, 42), lean=12, nh=(16, 46), fh=(8, 42), nf=w['nf'] if q < .7 else (-10, 0), ff=w['ff'] if q < .7 else (10, 0)); p = {n: tuple(lerp(v2(*p0[n]), v2(*STAND8[n]), a)) if isinstance(p0[n], tuple) else lerp(p0[n], STAND8[n], a) for n in p0}
    runa8(c, V, T, lerp(-60, 14, k), 1 if q < .7 else -1, dict(p, yaw=ME.turn_(q, .7), mood='vow_s' if q < .8 else 'brave', look=(.8, .1) if q < .8 else (.6, .7), wind=.3 + .5 * u))
P100 = .45
def ri_not(c, u, q, T):   # RUNA: Not her.
    t = talk_(100, T); V = aim(4, 64, 3.9 + .3 * ease(u), 132); sq8(c, V, T, 11); dark(c, .28 + .25 * u); shake(1.); runa8(c, V, T, 14, -1, dict(STAND8, mood='brave_t' if t else 'brave', look=(.7, .8), wind=.9, head=-4, blink=0)); flying8(c, T)
def flying8(c, T):   # the wind of the hand drives the snow before it
    with big(c) as p: flakes(p, T * 2.2, 0, 70)
DOWN8 = .75
def ri_down(c, u, q, T):   # the hand comes down
    k = np.clip(q / DOWN8, 0, 1) ** 2.6; V = aim(18, 86, 1.22, 150); shake(1 + 4 * k); wide8(c, V, T, gap=(-170, 230)); dark(c, .15 + .35 * k); shade8(c, V, 24, .8 + .2 * k); pim8(c, V, T, PX8, -1, 'scared', 6, hip=(0, 11), lean=8, head=20, nh=(13, 24), fh=(15, 23)); runa8(c, V, T, 14, -1, dict(STAND8, look=(.5, 1.), wind=1.2, hip=(-3, 37 - 3 * k))); hand8(c, V, T, 20, lerp(190, 76, k), 0, 1., sh=0); flying8(c, T); w = np.clip((q - DOWN8 + .06) / .06, 0, 1); w > 0 and c.drawColor(C4((255, 255, 255), float(w)))
THIN8 = .9
def ri_thin(c, u, q, T):   # white, no sound. The dust grows thin: PIM has not a scratch. The shield lies in two pieces. And RUNA lies in the snow
    f = q - THIN8; e = ease((q - 2.2) / 2.2); V = aim(lerp(24, 6, e), lerp(38, 26, e), lerp(1.9, 2.7, e), 150); sq8(c, V, T, 4); bits8(c, V, 18); pim8(c, V, T, PX8 + 4, -1, 'scared' if q < 2.3 else 'hurt' if q < 3.3 else 'cry', 6, **(dict(hip=(0, 11), lean=10, head=22, nh=(13, 24), fh=(15, 23), blink=1) if q < 1.9 else dict(look=(.7, -.6), lean=6))); lie(c, V, T, 8, light=ease((q - 2.5) / .9), blink=1, mood='gone')
    fl8(c, V, T, 3)
    with big(c) as p: a = 1 - ease(f / 1.9); a > 0 and [p.c.drawCircle(float(-60 + 600 * x + 26 * f * (k - .3)), float(40 + 240 * y - 12 * f), float(60 + 60 * k), skia.Paint(AntiAlias=True, Color=C4((196, 200, 226), float(min(1, 1.5 * a) * .55)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 20.))) for x, y, k in R_(13).uniform(0, 1, (26, 3))]
    w = 1 - ease(f / .9); w > 0 and c.drawColor(C4((255, 255, 255), float(w)))
# ---- ho_
HX = -25.   # where he kneels; she lies in his arm, her head at his chest
def hold8(c, V, T, dp={}, rp={}, light=1., tr=0.):   # the two of them
    dk(c, V, HX, 1, dict(KN8, **{**dict(lean=15, head=20, nh=(31 + tr, 30), fh=(13, 22), look=(.5, -1), mood='numb'), **dp}), T); lie(c, V, T, 8, 8, -60, light, **{**dict(nf=laid(8, -60, 40, -6), ff=laid(8, -60, 37, -6), nh=(17, 27), fh=(3, 10), head=-4, mood='faint', look=(-.1, .7), sh=.0), **rp})
def ho_there(c, u, q, T):   # he is there. Only snow. RUNA: Look at that. I was a dain.
    t = talk_(101, T); V = aim(4, 34, 2.45 + .2 * ease(u), 142); sq8(c, V, T, 5); bits8(c, V, 18); pim8(c, V, T, 62, -1, 'hurt' if q < 1 else 'cry'); hold8(c, V, T, dict(mood='numb' if q < 2.2 else 'numb_w'), dict(mood='faint_t' if t else 'faint', blink=blink(T, 9)), 1.); fl8(c, V, T)
def cold_(c, V, T, n=10): sq8(c, V, T, n)
def ho_mend(c, u, q, T):   # DAIN: Don't talk. I can mend it. You showed me. I can...
    t = talk_(102, T); w = P102 + part_(102, 1); cold_(c, View(40, 0, 2.2), T); sh = .5 * np.sin(q * 41) * ease(q / 2.)
    face(c, 'dain', 3 + sh, 7 + 2 * u, .96 + .05 * ease(u), DIM(.14, .32, (10, 14, 56)), EDGE8, mend=1., lid=.95 if q < w else .8, look=-3 if q < w * .5 else 0 if q < w else -4, mouth=(7 if t else 0), brow=1.2 if q < w else 1.4); ME.tear(c, 8, .985, (q - w - .2) / 1.8, 1); fl8(c, View(0, 0, 1), T)
def ho_break(c, u, q, T):   # RUNA: You always break them. You hold them too tight.
    t = talk_(103, T); b = P103 + part_(103, 1); V = aim(-4, 38, 3.1 + .12 * ease(u), 140); sq8(c, V, T, 12); hold8(c, V, T, dict(head=22), dict(mood='faint_t' if t else 'faint', look=(-.3, .9) if q < b + 2. else (.2, .5), blink=blink(T, 9)), .85 - .2 * u); fl8(c, V, T)
def big_hand(p, o, u, sk, sl, k=1., flip=1, curl=0.):   # a large hand that comes from o - u*..: wrist, back, four fingers, thumb. u = where the fingers point
    u = unit(v2(*u)); n = v2(-u[1], u[0]) * flip; o = v2(*o); F = lambda P_, r, m=sk: p.part(p.tube([o + (u * a + n * b) * k for a, b in P_], [z * k for z in r]), m, 3, 1.); F([(-420, -14), (-240, -7), (-120, -4), (-62, 0)], (44, 38, 30, 23), sl); F([(-64, 0), (-34, 2), (-8, 3)], (18, 21, 21)); [F([(-8, 15 - 10 * j), (14 - 5 * curl, 16 - 11 * j), (36 - 3 * abs(j - 1.3) - 17 * curl, 13 - 9 * j - 13 * curl)], (7.6, 7.2, 5.8)) for j in range(4)]; F([(-26, 17), (-4, 28), (16, 27)], (9, 8, 6.4))
def snowbed(c, T, y=196.):   # close to the ground: snow, and night behind it
    with big(c) as p: p.fill(p.path([(-20, y + 8), (90, y - 3), (220, y + 6), (350, y - 2), (500, y + 7), (500, 300), (-20, 300)], 1), SNOW8[1]); p.fill(p.path([(-20, y + 26), (120, y + 16), (270, y + 28), (400, y + 18), (500, y + 28), (500, 300), (-20, 300)], 1), SNOW8[0], .35); p.stroke(p.path([(-20, y + 8), (90, y - 3), (220, y + 6), (350, y - 2), (500, y + 7)], 1, False), 1.6, SNOW8[3], .8); [p.dot(480 * a, y + 12 + 70 * b, .7 + k, SNOW8[3], .7) for a, b, k in R_(4).uniform(0, 1, (60, 3))]
def ho_hand(c, u, q, T):   # her hand slides out of his, the brush falls in the snow
    V = aim(20, 26, 3.2, 150); sq8(c, V, T, 14); snowbed(c, T, 200); k = ease((q - .5) / 1.3) ** 1.5; f = np.clip((q - 1.05) / .42, 0, 1) ** 2; l = 1. if f >= 1 else 0; sk = SR.WHO3['runa'][0]
    c.save(); c.scale(4, 4); c.translate(240, 128); c.scale(1, -1); p = AN.Pen(c, -1, .8); tr = .7 * np.sin(q * 37)
    big_hand(p, (-16 + tr, -2), (1, -.10), 'skin', 'wrap', 1.05, 1, .15)   # his, below
    if f < 1: brush8(p, lerp(60, 74, f), lerp(16, -116, f), lerp(208, 168, f), 3.4)
    big_hand(p, (22 + 96 * k, 16 - 84 * k * k), (-1, -.22 + .9 * k), sk, 'milk', .82, -1, .1 + .35 * (1 - k)); [p.dot(*(v2(22 + 96 * k, 16 - 84 * k * k) + unit(v2(-1, -.22 + .9 * k)) * 26 + (0, 4 - 7 * j)), 2.6, (255, 206, 84), .9) for j in (0, 1)]
    F = lambda P_, r: p.part(p.tube([v2(-16 + tr, -2) + v2(*a) for a in P_], r), 'skin', 3, 1.); F([(-30, 22), (-4, 32), (20 + 6 * k, 26 + 5 * k)], (10, 9, 7)); c.restore()   # his thumb stays where her hand was
    if l:
        with big(c) as p: brush8(AN.Pen(c, 1, .8), 166 + 148, 246, -12 + 180, 3.4); g = (q - 1.47) / .5; 0 < g < 1 and FX.puffs(p, 286, 246, 44, g, 8, 2, 0, .3, SNOW8, size=.2, flat=.4)
    fl8(c, View(0, 0, 1), T)
def ho_dim(c, u, q, T):   # the light in the crack grows weak
    V = aim(-5, 17, 5.4, 138); sq8(c, V, T, 14); g = 1 - .82 * ease(q / 1.3); hold8(c, V, T, dict(nh=(20, 30)), dict(mood='gone', nh=(9, 6), head=-8), max(.14, g)); fl8(c, V, T)
def it8(c, V, T, open=1., look=(-.7, -.6), wide=0., y=0., k=1., rot=0., x=60, z=150.): dark8(c, V, x, 235 + y, 300 * k, 210 * k, z, .96); crown8(c, V, T, x, 318 + y, rot, z, 1.15 * k); eye8(c, V, T, x, 236 + y, 66 * k, open, look, z, 1., wide)   # an eye and a crown over the roofs, as in stars.rise8
def ho_scarf(c, u, q, T):   # he lays his red scarf over her and stands up
    a = ease((q - .2) / .8); b = ease((q - 1.5) / 1.0); r = sm_(2.3, 2.7, q); V = aim(0, lerp(38, 52, b), lerp(2.3, 1.95, b), 148); shake(5 * r * np.exp(-.9 * max(0, q - 2.4)) + .8 * r); sq8(c, V, T, 4, li=.35 + .65 * r); r > .01 and it8(c, View(V.cx - 20, V.cy + 92, V.s * .50), T, .9 * r, (-.5, -.9), .8 * r, 24 - 60 * (1 - r), z=90)
    bits8(c, V, 22); pim8(c, V, T, 60, -1, 'cry' if q < 2.4 else 'scared', look=(.6, -.7) if q < 2.4 else (-.3, .8)); lay = q > .55; p0 = dict(KN8, lean=26, head=10, nh=(lerp(18, 40, a), lerp(44, 20, a)), fh=(lerp(14, 34, a), lerp(44, 18, a)), look=(.6, -1), mood='numb_w'); p1 = dict(hip=(0, 45), nf=(-7, 0), ff=(7, 0), lean=2, head=3, nh=(9, 41), fh=(-3, 41))
    dp = {n: (tuple(lerp(v2(*p0[n]), v2(*p1[n]), b)) if isinstance(p1[n], tuple) else lerp(p0[n], p1[n], b)) for n in p1}; dk(c, V, -40, 1, dict(dp, mood='numb_w' if b < .3 else 'gone' if q < 2.9 else 'stern', look=(.5, -1) if q < 2.9 else (.9, .0), wind=.1 + .5 * r), T, 0, 0); lie(c, V, T, 10, light=.14); shawl(c, V, T, -14, 34, max(.12, a), 18.) if lay else None
    if not lay:
        with world(c, V, -40) as p: h = v2(*dp['nh']); o = 1.5 * np.sin(q * 6); [p.part(p.tube([h + (1 + 3 * i, 1), h + (2 + 5 * i + o * .5, -9), h + (1 + 6 * i + o, -22 + 5 * i)], (2.6, 3.6, 2.6)), 'red', 1.4, .7) for i in (1, 0)]
    fl8(c, V, T, 5 + 30 * r)
def ho_king(c, u, q, T):   # the old king, his warm room, the cup: Loudly, if you can.
    t = talk_(104, T); e = ease(u); V = aim(lerp(26, 34, e), lerp(92, 98, e), lerp(1.06, 1.14, e), 142); SI.cell(c, V, T, .9)
    with world(c, V) as p: set_(p)
    kg(c, V, T, near=(-28, 28), far=(-50, 24), lid=.70, look=(-.9, -.2), brow=1.2, talk=t * .8, smile=1.1, tilt=4 + 2 * np.sin(T * .8), tone=WARM, sh=.2)
    with world(c, V) as p: table(p, TX); candle(p, TX + 18, 17, T, .9); cup(p, TX - 13, 17, 1.05, 1, 1); steam(p, TX - 13, 26, T, .5)
    with big(c) as p: bokeh(p, T, 0, (255, 190, 110), 26, .6); w = np.exp(-q * 6); w > .02 and c.drawColor(C4((255, 236, 200), float(w)))
# ---- me_
def sleeping8(c, V, T, light=.10, gold=0., x=6, pim=1, bits=1, **k):   # she under his scarf, PIM beside her, the two halves of the shield
    bits and bits8(c, V, x + 12)
    pim and pim8(c, V, T, x + 50, -1, k.pop('pm', 'hurt'), 8); lie(c, V, T, x, light=light, gold=gold, **k); shawl(c, V, T, x - 13, x + 34, 1., 18.)
def me_run(c, u, q, T):   # he runs, he falls
    f = q - 1.5; a = max(0, -f); x = -134 - 88 * a + 26 * a * a + 28 * ease(max(0, f) / .5); k = ease((q - .95) / .75); V = aim(lerp(x + 6, lerp(-112, -76, ease(u)), k), lerp(78, 50, k), lerp(3.2, 1.5, k), lerp(140, 150, k))   # near him at first: nobody sees how far it is
    shake(5 * np.exp(-5 * abs(f - .36)) * (f > .3)); sq8(c, V, T, lerp(9, 2, k), mood='still'); sleeping8(c, V, T, .10)
    if f < 0: p = dict(run_(q * 2.9), mood='plead', look=(.9, -.1), wind=.9)
    else: p = sq([(0, dict(hip=(0, 42), lean=32, nf=(-22, 8), ff=(6, 0), nh=(26, 48), fh=(20, 44), head=-16)), (.36, dict(hip=(0, 10), lean=66, nf=(-34, 3), ff=(-29, 1), nh=(33, 4), fh=(29, 3), head=-34)), (.7, dict(hip=(0, 9), lean=70, head=-10)), (9, {})], f); p.update(mood='pain' if f < .7 else 'plead', look=(.9, .1), wind=.3)
    k = min(1, q / .5) ** 2; X, Y = V.at((-214, 3 + 4 * k), 18); OA.upright(c, X, Y, .75 * V.s, PL.broom, 180 - lerp(4, 86, k), 0, 112, t=T, seals=0)   # he has let go of the broom
    dk(c, V, x, 1, dict(p, cuff=int(f < 0)), T, 0, 0)
    with big(c) as p: [FX.puffs(p, *V.at((x - 10, 1)), 16 * V.s, g, 5, i, -.3, .3, SNOW8, size=.22, flat=.4) for i in range(5) for g in [(q - .28 * i - .1) / .45] if 0 < g < 1 and f < 0]; 0 < f - .3 < .7 and [FX.puffs(p, *V.at((x + a, 1)), 20 * V.s, (f - .3) / .7, 6, i, 0, .3, SNOW8, size=.2, flat=.35) for i, a in enumerate((-38, 44))]
    fl8(c, V, T, 8)
def me_crawl(c, u, q, T):   # and crawls the last steps
    s = 42 * ease(q / 2.3); V = aim(lerp(-44, -24, ease(u)), 32, 1.9 + .45 * ease(u), 152); sq8(c, V, T, 5, mood='still'); sleeping8(c, V, T, .09 + .03 * np.sin(T * 3)); g = crawl8(s); x = -106 + s
    with big(c) as p: [p.fill(p.path([(a + 7 * V.s * np.cos(z), b + 1.6 * V.s * np.sin(z)) for z in np.linspace(0, 6.28, 13)[:-1]], 1), SNOW8[0], .5) for w in np.arange(-190, x - 12, 13) for a, b in [V.at((w, 0), 3 * (int(w) % 2))]]
    dk(c, V, x, 1, dict(g, cuff=0, mood='plead' if q > .8 else 'pain', look=(.9, .05), wind=.08), T, 0, 0); fl8(c, V, T)
def crawl8(s): p = SI.crawl(s, (22, 3)); w = 2 * np.pi * s / 26.; p['fh'] = (19 + 7 * np.sin(w), 3 + 4 * max(0., np.cos(w))); return {**p, 'head': -22}
def me_brush(c, u, q, T):   # her brush in the snow. His hand shakes, and then it does not
    V = aim(20, 20, 3.2, 150); sq8(c, V, T, 14, mood='still'); snowbed(c, T, 168); g = ease(q / .7); up = ease((q - .85) / .6); k = 1 - sm_(1.9, 2.25, q); tr = k * 4.2 * v2(np.sin(q * 43), .8 * np.cos(q * 51)) * (q > .5); o = v2(lerp(470, 252, g), lerp(300, 222, g) - 74 * up) + tr
    with big(c) as p: p.dot(222, 232, 40 * (1 - .5 * up), SNOW8[0], .45, 5); 
    c.save(); c.scale(4, 4); c.scale(1, -1); p = AN.Pen(c, -1, .8); z = v2(o[0] - 44, -o[1] + lerp(0, -10, up)) if up > 0 or q > .8 else v2(190, -228)
    F = lambda P_, r, m='skin': p.part(p.tube([v2(o[0], -o[1]) + v2(*a) for a in P_], r), m, 3, 1.); F([(250, -130), (130, -52), (62, -8)], (46, 36, 25), 'wrap'); F([(60, -6), (34, 6), (14, 10)], (19, 21, 18)); [F([(16, 20 - 11 * j), (-6, 19 - 11 * j), (-22, 10 - 9 * j)], (8.4, 7.8, 6.2)) for j in (3, 2, 1)]; brush8(p, *(z + (0, 0)), lerp(-4, 24, up), 3.6); F([(16, 21), (-6, 22), (-24, 12)], (8.6, 8, 6.4)); F([(22, -6), (4, -10), (-14, 1)], (9, 8.4, 6.4))
    [p.stroke([v2(o[0], -o[1]) + v2(*a) for a in l], w_, k_, 1, 0) for l in ([(78, -14), (52, 0), (40, 12), (22, 12)], [(52, 0), (36, -6)]) for w_, k_ in ((3.6, (84, 34, 16)), (2.4, (246, 180, 62)), (.9, (255, 246, 190)))]; c.restore()
    with big(c) as p: up > .1 and p.glow(*(z * (1, -1)), 30, (255, 206, 100), .5 * up)
    fl8(c, View(0, 0, 1), T)
LS8 = [(-84, 62), (-52, 34), (-34, 40), (-6, 6), (14, 14), (34, -22), (60, -30), (76, -56)]; BS8 = [[(-52, 34), (-58, 12), (-50, 2)], [(-6, 6), (8, -12), (2, -28)], [(34, -22), (50, -6), (64, -8)]]   # the crack, large
def cut8(L, a, b=1.):   # the part of a line between a and b
    L = [v2(*z) for z in L]; n = len(L) - 1; g = lambda s: L[min(int(s), n - 1)] + (L[min(int(s), n - 1) + 1] - L[min(int(s), n - 1)]) * (s - min(int(s), n - 1)); a, b = np.clip((a, b), 0, 1) * n; return [g(a)] + [L[i] for i in range(n + 1) if a < i < b] + [g(b)]
G8 = ((3.4, (84, 34, 16)), (2.3, (246, 180, 62)), (.9, (255, 246, 190)))
def me_paint(c, u, q, T):   # he paints: gold into the crack, from the shoulder to the heart
    V = aim(-16, 16, 5., 140); sq8(c, V, T, 14, mood='still'); k = ease(q / 2.5) * .97 + .03; z = 1. + .08 * u
    c.save(); c.scale(4, 4); c.translate(236, 142); c.scale(z, -z); p = AN.Pen(c, -1, .8); q_ = p.path([(-330, 60), (-196, 116), (-96, 104), (10, 84), (140, 74), (330, 60), (330, -190), (-330, -190)], 1); p.part(q_, 'milk', 12, 1.6); p.folds(q_, [[(-170, 104), (-130, 40), (-120, -30)], [(-96, 100), (-70, 78), (-20, 70)], [(180, 66), (150, 10), (160, -60)], [(-60, -130), (20, -90), (110, -100)]], 'milk', 7.)
    p.part(p.path([(60, 84), (96, 82), (176, -40), (230, -190), (150, -190), (120, -50)], 1), 'ochre', 7, 1.4); p.part(p.path([(-186, 122), (-150, 114), (-128, 70), (-150, 14), (-196, -10), (-214, 40)], 0), 'jade', 7, 1.4)   # the strap of her apron, her green collar
    p.part(p.path([(-330, 130), (-210, 126), (-176, 96), (-188, 60), (-220, 30), (-330, 24)], 1), 'ink_', 7, 1.4)   # her hair
    for l in (LS8, *BS8): p.stroke(l, 4.6, (60, 30, 40), .95, 0); p.stroke(l, 2.8, (176, 130, 96), 1, 0); p.stroke(l, 1., (255, 236, 196), .35 + .15 * np.sin(T * 5), 0)
    for l, a, b in ((BS8[0], .14, .34), (BS8[1], .42, .62), (BS8[2], .70, .88), (LS8, 0, 1)): s = np.clip((k - a) / (b - a), 0, 1); s > 0 and [p.stroke(cut8(l, 0, s), w_ * 1.9, k_, 1, 0) for w_, k_ in G8]
    t = cut8(LS8, 0, k)[-1]; brush8(p, *t, 46 + 3 * np.sin(q * 5), 4.); h = t + A(46) * 72; F = lambda P_, r, m='skin': p.part(p.tube([h + v2(*a) for a in P_], r), m, 3, 1.); F([(300, -60), (150, -6), (62, 8)], (50, 38, 26), 'wrap'); F([(62, 6), (36, 10), (16, 8)], (20, 22, 18)); [F([(20, 18 - 12 * j), (0, 18 - 12 * j), (-14, 8 - 10 * j)], (8.8, 8.2, 6.6)) for j in (3, 2, 1, 0)]; F([(26, 24), (8, 26), (-8, 16)], (9.4, 8.6, 6.6))
    R = [(250, -34), (176, -12), (120, 10), (76, 2), (40, 14), (8, 8)]; [p.stroke([h + v2(*a) for a in R], w_ * 1.3, k_, 1, 0) for w_, k_ in G8]; m = [cut8([h + v2(*a) for a in R], ((q * 1.1 + i / 4) % 1))[0] for i in range(4)]; [p.glow(*a, 22, (255, 216, 120), .7) for a in m]; p.glow(*t, 48, (255, 206, 100), .8); c.restore()
    with big(c) as p: FX.sparks(p, 236 + t[0], 142 - t[1], 34, (q * 1.3) % 1, 6, int(q * 1.3), cols=FX.STAR)
    fl8(c, View(0, 0, 1), T)
FL8 = (((200, 108), (206, 114), (204, 121), (209, 128)), ((206, 114), (212, 111)), ((210, 150), (216, 158), (213, 168), (221, 179), (219, 191)), ((216, 158), (224, 160), (228, 167)), ((213, 168), (206, 173), (208, 181)))   # as in places.face
def me_gold(c, u, q, T):   # the gold runs out of the lines in his own face
    cold_(c, View(40, 0, 2.2), T); k = [ease((q - .35) / .9), ease((q - .35) / .5), ease((q - .9) / 1.1), ease((q - .9) / .6), ease((q - 1.) / .6)]; x, y, z = 3, 6, .96 + .03 * u; e = q > 2.3
    PL._pic, old = blue_, PL._pic
    try: face(c, 'dain', x, y, z, DIM(.12, .28, (10, 14, 56)), EDGE8, mend=0., lid=.62 if not e else .8, look=-3, mouth=0, brow=.5 if q < 1.6 else 1.)
    finally: PL._pic = old
    c.save(); c.scale(4, 4); c.translate(240 + x, 150 + y); c.scale(z, z); c.translate(-240, -150); p = AN.Pen(c, -1, .3)
    for l, s in zip(FL8, k):
        if s < 1: m = cut8(l, s); p.glow(*m[0], 15, (255, 206, 100), .7 * (s > 0)); [p.stroke(m, w_, k_, 1, 0) for w_, k_ in ((2., (80, 30, 14)), (1.25, (246, 180, 62)), (.5, (255, 244, 180)))]
    for i, t0 in enumerate((1.1, 1.35, 1.6, 1.85)):   # drops of light, along the cheek and down the neck
        s = np.clip((q - t0) / .8, 0, 1); D = [(219, 190), (221, 202), (229, 212), (233, 222), (232, 262)]; 0 < s < 1 and (p.stroke(cut8(D, max(0, s - .22), s), 1.7, (255, 214, 110), 1, 1), p.glow(*cut8(D, 0, s)[-1], 15, (255, 200, 90), .8))
    c.restore(); ME.tear(c, 7, .975, (q - 2.1) / 1.4, 1); fl8(c, View(0, 0, 1), T)
BX8 = -48.
def bend8(c, V, T, **p): dk(c, V, BX8, 1, dict(KN8, **{**dict(lean=27, head=14, nh=(31, 24), fh=(26, 21), look=(.6, -1), mood='focus', cuff=0), **p}), T, 9, 0)
def me_arm(c, u, q, T):   # down his arm, into her
    V = aim(-22, 30, 2.7 + .14 * ease(u), 142); sq8(c, V, T, 8, mood='still'); k = ease(q / 1.9); bend8(c, V, T, mood='numb'); w = 1 - sm_(1.7, 2.2, q); sleeping8(c, V, T, .1 + .5 * k, .55 + .45 * k, pim=0, bits=0)
    with world(c, V, BX8, 4) as p:
        brush8(p, 30, 14.5, 84, .8); D = [(3, 46), (7, 42), (6, 38), (11, 34), (13, 30), (20, 28), (27, 27), (32, 25), (31, 14.5)]
        for i in range(5): s = (q * .9 + i / 5) % 1; z = cut8(D, 0, s)[-1]; p.glow(*z, 9, (255, 206, 100), .9 * w); p.stroke(cut8(D, max(0, s - .16), s), 1., (255, 222, 130), w)
    with big(c) as p: p.glow(*V.at((-19, 11)), 60 * V.s * k, (255, 200, 100), .45 * k * (.6 + .4 * w))
    fl8(c, V, T)
P107 = .5
def me_stay(c, u, q, T):   # DAIN: Stay? Nothing. Snow. One, two, three
    t = talk_(107, T); e = P107 + d_(107); V = aim(-14, 30, 2.5 + .22 * u, 148); sq8(c, V, T, 5, mood='still'); w = .28 * (1 - sm_(e, e + 1.2, q)); g = ease((q - e - 1.4) / .9); bend8(c, V, T, nh=(lerp(31, 28, g), lerp(23, 20, g)), lean=lerp(22, 30, g), head=lerp(6, 24, g), mood='numb_t' if t else 'numb' if q < e + 1. else 'numb_w' if g < .8 else 'gone', look=(.7, -.9)); sleeping8(c, V, T, w, 1.); fl8(c, V, T, 3)
P108 = 1.
def me_crooked(c, u, q, T):   # RUNA: ...It's crooked. First one eye, then the words
    t = talk_(108, T); V = aim(-24, 11, 5.6 + .2 * u, 146); sq8(c, V, T, 13, mood='still'); o = q > .45; sleeping8(c, V, T, 0, 1., pim=0, bits=0, mood='wake_t' if t else 'gone' if not o else 'wake', look=(.1, -.5) if q < P108 + d_(108) * .6 else (-.2, .9), head=6 * sm_(.3, .9, q)); fl8(c, V, T, 3)
def me_pim(c, u, q, T):   # PIM is the first who cries
    V = aim(51, 31, 5.4, 138); sq8(c, V, T, 10, mood='still'); k = sm_(.5, .8, q); pim8(c, V, T, 56, -1, 'awe' if q < .35 else 'hurt' if q < .8 else 'cry', 0, look=(.7, -.3), head=-4 - 8 * k, lean=6 - 3 * k, nh=(13, 23 + 2 * k), hip=(0, 15 + .6 * np.sin(q * 17) * k)); fl8(c, V, T, 3)
def me_all(c, u, q, T):   # then half a million people
    V = aim(-10, lerp(44, 62, ease(u)), lerp(1.75, 1.12, ease(u)), 156); sq8(c, V, T, 0, show=1, bed=.8, mood=('happy', 'cry', 'relief', 'happy'), do=('hold', 'hear', 'hold', 'up') if q > .5 else HUSH7); k = ease((q - .2) / .5); bend8(c, V, T, lean=20, head=12, mood='happy' if q > .7 else 'numb_w', nh=(30, 21)); lie(c, V, T, 6, light=0, gold=1., mood='wake', look=(-.1, .9), head=8); shawl(c, V, T, -7, 40, 1., 18.); pim8(c, V, T, lerp(56, 40, k), -1, 'cry' if q < 1 else 'happy', -4, lean=lerp(8, 24, k), nh=(lerp(15, 20, k), 20), fh=(lerp(17, 21, k), 18)); fl8(c, V, T, 3)
# ---- the list
P101, P102, P103, P104 = .8, .3, .35, .75
SHOTS_ = [('ri_hand', 2.8, ri_hand), ('ri_eye', 3., ri_eye), ('ri_all', 2., ri_all), ('ri_aldric', 1.5, ri_aldric), ('ri_runs', 2.5, ri_runs), ('ri_far', 2.7, ri_far), ('ri_face', 1.5, ri_face), ('ri_front', 2.4, ri_front), ('ri_not', P100 + d_(100) + .3, ri_not), ('ri_down', .95, ri_down), ('ri_thin', 5., ri_thin),
          ('ho_there', P101 + d_(101) + .7, ho_there), ('ho_mend', P102 + d_(102) + .3, ho_mend), ('ho_break', P103 + d_(103) + .4, ho_break), ('ho_hand', 2.5, ho_hand), ('ho_dim', 1.5, ho_dim), ('ho_scarf', 4., ho_scarf), ('ho_king', P104 + d_(104) + .6, ho_king),
          ('me_run', 2.5, me_run), ('me_crawl', 2.5, me_crawl), ('me_brush', 2.7, me_brush), ('me_paint', 2.7, me_paint), ('me_gold', 2.8, me_gold), ('me_arm', 2.3, me_arm), ('me_stay', P107 + d_(107) + 3.1, me_stay), ('me_crooked', P108 + d_(108) + .6, me_crooked), ('me_pim', 1.6, me_pim), ('me_all', 3., me_all)]
SAY_ = [('ri_not', P100, 100), ('ho_there', P101, 101), ('ho_mend', P102, 102), ('ho_break', P103, 103), ('ho_king', P104, 104), ('me_stay', P107, 107), ('me_crooked', P108, 108)]
def _c(n, *L): return [(n, round(a, 2), w) for a, w in L]
CUES_ = [*_c('ri_hand', (0., 'MUSIC: none. Very deep ground tone, stone under the city, until the white of "ri_down"'), (.3, 'stone pushes through stone, slow, growing; gravel runs down'), (2., 'five stone fingers close a little: dry cracks')),
         *_c('ri_eye', (0., 'something huge slides up behind houses, roof tiles fall'), (1.7, 'two rows of stones part: grinding, then a cold hollow breath of wind'), (2.2, 'the eye turns: one short stone scrape')),
         *_c('ri_all', (.2, 'half a million people hold still; only cloth'), (.85, 'many heads turn, cloth and shoes')), *_c('ri_aldric', (.6, 'one step back, iron on stone')),
         *_c('ri_runs', (0., 'iron boots, fast, away'), (SHOVE8, 'two iron hands push a small body, cloth; she lands on snow'), (1.2, 'air is pressed down from above, slowly rising')),
         *_c('ri_far', (0., 'a house wall groans on two hands, people whimper behind him'), (1., 'all this grows far and thin: wind over an empty square')), *_c('ri_face', (.4, 'mortar trickles; his heart, twice')),
         *_c('ri_front', (0., 'light quick boots'), (.7, 'she stops, one foot is set'), (1., 'a leather strap is pulled tight, wood and iron come up')), *_c('ri_not', (0., 'the wind of the hand, deep, near; quiet under her voice')),
         *_c('ri_down', (0., 'the air howls down'), (DOWN8 - .04, 'ALL SOUND AWAY, hard cut, no hit')), *_c('ri_thin', (0., 'nothing at all'), (1.6, 'very soft: snow, dust that settles'), (2.9, 'one thin clear tone, as when a bowl gets a crack; it stays')),
         *_c('ho_there', (0., 'MUSIC: one instrument alone, very slow, the tune of the yard. Snow. Nothing else')), *_c('ho_mend', (0., 'snow, his breath')), *_c('ho_break', (0., 'snow')), *_c('ho_hand', (.9, 'cloth, a hand slides out of a hand'), (1.47, 'a small brush falls in snow: one soft tap')), *_c('ho_dim', (0., 'the thin tone from "ri_thin" fades, almost gone')),
         *_c('ho_scarf', (.3, 'a scarf is laid down, cloth'), (1.5, 'he stands up'), (2.35, 'behind him a stone roar, deep and wide, everything trembles; the music goes on as if it did not hear it')), *_c('ho_king', (0., 'the old cell, a candle; warm, near'), (P104 + d_(104) + .2, 'a cup is set down')),
         *_c('me_run', (0., 'boots in snow, running, uneven; no music'), (.45, 'the broom falls flat behind him, wood on snow'), (1.8, 'he falls: soft heavy thump, snow')), *_c('me_crawl', (.1, 'hands and knees in snow, one after the other')), *_c('me_brush', (.7, 'wood lifted out of snow'), (.85, 'the brush trembles in his fingers, tiny rattle'), (2.1, 'the rattle stops')),
         *_c('me_paint', (0., 'MUSIC: the tune of the yard again, very soft; a brush on cloth, slow, one warm tone that grows with the line')), *_c('me_gold', (.35, 'gold runs: like warm glass, very soft')), *_c('me_arm', (0., 'the same, nearer, then it sinks away'), (1.9, 'the warm tone ends')),
         *_c('me_stay', (P107 + d_(107), 'nothing. Snow. One, two, three seconds; the music has stopped')), *_c('me_crooked', (.45, 'a breath in, small')), *_c('me_pim', (.75, 'PIM cries out loud, alone')), *_c('me_all', (.4, 'half a million people begin to cry and laugh, far away first, then everywhere; music, full and warm'))]
if __name__ == '__main__':
    n_ = {n: l for n, l, _ in SHOTS_}; assert all(t + d_(i) < n_[n] for n, t, i in SAY_), 'a line is longer than its shot'; assert all(0 <= t < n_[n] for n, t, _ in CUES_)
    for k in ('ri', 'ho', 'me'): print(k, round(sum(l for n, l in n_.items() if n[:2] == k), 2), 's')
