# The Counter for the wide film: small sprites for stop.scene, the close plate that acts by turning, nodding and tilting, and its twelve shots.
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from engine.wpx import *
C, CW, CC, R = (tall(n) for n in ('counter', 'counter_wide', 'counter_close', 'wren')); TL = CW.Layer   # TL = the Shorts' tall layer
_c = {}
def once(fn, *a):
    k = (fn, a)
    if k not in _c: _c[k] = fn(*a)
    return _c[k]

# ---- small sprites. It sits the way Elsie sat: back straight, knees together, hands in its lap
SIT = list(CW.SEAT); SIT[4:14] = [(158, 268), (139, 293), (169, 288), (200, 268), (219, 293), (189, 288), (156, 285), (166, 360), (202, 285), (192, 360)]
def _body(snow, lean):
    L = TL(); J = [(x - lean * f, y + abs(lean) * f * .2) for (x, y), f in zip(SIT, (0, .55, .8, 1, .55, .3, 0, .55, .3, 0, 0, 0, 0, 0))]; CW.body(L, J, lap=1.); o = lift(L); return merge(o, _cap(o, 4, 0, 188, 3)) if snow else o
def _head(turn, marks, tilt, snow, lean):   # turn 1 = to Wren (left), 0 = to us, -1 = away to the right
    L = TL(); x, y = SIT[3]; x, y = x - 3 * turn - lean, y + abs(lean) * .2; cx, w, r = x - 5 * turn, 16 * (1 - .24 * abs(turn)), tilt - 9 * turn; CW.antlers(L, x, y - 21, 187)
    CW.bit(L, L.poly(C.tf(C.FACE, x + 2 * turn, y - 1, 19, 28, r)), .5, warm=.5); C.plate(L, cx, y, w, 24, r, .74)
    for i in range(marks):
        a = 0 if marks == 1 else (-.16, .18)[i]; q = L.line(C.tf([(a, -.44), (a + .03, 0), (a - .02, .46)], cx, y, w, 24, r), 1); L.put(R.grow(q), 'eye', .32, .32); L.put(q, 'eye', .57, .57); L.put(q & (np.abs(L.yy - y + 2) < 5), 'eye', .70, .70)
    o = lift(L); return merge(o, _cap(o, 3, 0, 118, 5)) if snow else o
def _cap(src, n, y0, y1, seed, lit=.74):   # snow on everything that faces the sky
    L = Layer(); k = src.m > 0; b = blobs(k.shape, seed, 7, 1); top = k & ~sh(k, 0, 1) & (L.yy >= y0) & (L.yy < y1); q = top | sh(top, 0, -1)
    for j in range(2, n + 1): q |= sh(top, 0, -j) & sh(top, 1, -j) & sh(top, -1, -j) & (b > -.9 + 1.2 * j / n)
    L.put(q, 'white', lit); L.put(q & ~sh(q, 0, -1), 'white', lit - .22); return L
def seated(turn=0., marks=2, tilt=0., snow=False, lean=0):   # -> (body, head) for stop.scene; turn 1 to Wren .. 0 to us .. -1 away; lean = pixels towards Wren
    return once(_body, bool(snow), round(lean)), once(_head, round(turn * 6) / 6, marks, round(tilt), bool(snow), round(lean))
def _stand(marks): L = CW._pose(CW.TREE, s=.5, hands='thin', toes=False, warm=0, cold=.62, hw=8, hh=11, lit=.80, roof=0, marks=marks); return lift(L)
def standing(marks=1): return once(_stand, marks)   # at the tree line: middle x 311, plate y 120, feet y 242

# ---- the big plate. A curved shield: turn, nod (radians) and tilt (degrees) are painted, never warped, so every crack and count moves over it as over a face
SX_, SY_ = np.sin(1.), np.sin(.9)
class Pose:
    def __init__(s, cx, cy, hw, hh, turn=0., nod=0., tilt=0.):
        a = np.radians(tilt); s.k, s.hw, s.hh, s.turn, s.nod, s.tilt = hw / 90, hw, hh, turn, nod, tilt; s.c, s.s = np.cos(a), np.sin(a); s.cx, s.cy = cx + round(.9 * hh * s.s), cy + round(.9 * hh * (1 - s.c))   # it tilts round its neck
    def scr(s, x, y): x, y = x * s.hw, y * s.hh; return s.cx + x * s.c - y * s.s, s.cy + x * s.s + y * s.c
    def at(s, pts, f=1.):   # plate coordinates (-1..1) -> screen; f < 1 = things that sit deeper (hood, antlers) and move less
        return [s.scr((np.sin(x + s.turn * f) - .5 * np.sin(s.turn * f)) / SX_, (np.sin(np.clip(y * .9 + s.nod * f, -1.5, 1.5)) - .5 * np.sin(s.nod * f)) / SY_) for x, y in pts]
    def local(s, L):   # pixel -> (u, v) on the screen, (x, y) on the plate
        X, Y = L.xx - s.cx, L.yy - s.cy; u, v = (X * s.c + Y * s.s) / s.hw, (Y * s.c - X * s.s) / s.hh
        return u, v, np.arcsin(np.clip(u * SX_ + .5 * np.sin(s.turn), -1, 1)) - s.turn, (np.arcsin(np.clip(v * SY_ + .5 * np.sin(s.nod), -1, 1)) - s.nod) / .9
def _tex(): s = Layer().m.shape; return streaks(s, 5, 8, 34, axis=0, keep=.3), blobs(s, 6, 30, 3), blobs(s, 8, 40, 2), blobs(s, 9, 12, 2), blobs(s, 15, 13, 2)
RAG = [(x * 1.19 + .035 * np.sin(i * 2.4) + .02 * np.sin(i * 5.1), y * 1.17 - .04 + .025 * np.sin(i * 3.3)) for i, (x, y) in enumerate(C.FACE)]
TWIG = ((-.44, -.86, 118, 60, 8), (-.09, -.97, 94, 70, 9), (.40, -.90, 62, 66, 8), (.69, -.72, 40, 52, 6), (-.76, -.66, 146, 50, 6))
CRACK = ((-.7, -.72, 300, 5), (.62, -.82, 240, 6), (.9, .05, 200, 5), (-.8, .4, 20, 4), (.2, .96, 100, 4), (-.1, -.98, 265, 4))
ONE, TWO = (-.155, 51, 3), (.122, 53, -1.5)   # the two strokes: x on the plate, seed, bow
def big(old, *pose): return once(_big, old, *pose)
def _big(old, *pose):   # -> (head Layer, warm edges Layer, plate mask)
    P = Pose(*pose); k_ = P.k; L = Layer(); r = np.random.default_rng(3); u, v, x, y = P.local(L); q = np.clip(np.rint(y * P.hh + 160), 0, L.m.shape[0] - 1).astype(int), np.clip(np.rint(x * P.hw + 260), 0, L.m.shape[1] - 1).astype(int); g, n, w, e, z = [a[q] for a in once(_tex)]
    for a, b, ang, ln, wd in TWIG: (X, Y), = P.at([(a, b)], .4); branch(L, X, Y, ang - P.tilt - 12 * P.turn, ln * k_ ** .8, wd * k_, 'near', int(a * 90) + 90, .40, 3)
    k = L.poly(P.at(RAG, .35)); L.put(k, 'near', np.clip(.36 + .15 * np.sin(x * 46 + 3 * w) + .14 * g + .08 * n - .10 * np.abs(u + .2), 0, 1)); L.rim(k, -1, -1, .34, -.2)
    f = P.at(C.FACE); k = L.poly(f); G = lambda a, b, c, d: np.exp(-((x - a) / c) ** 2 - ((y - b) / d) ** 2); L.put(R.grow(R.grow(k)) & ~k, 'void', .3)
    s = .82 - .16 * u - .10 * v - .20 * (u * u + v * v) - .24 * (G(-.42, -.20, .25, .15) + G(.42, -.20, .25, .15)) - .10 * (G(-.62, .34, .16, .3) + G(.62, .34, .16, .3)) + .07 * G(0, -.62, .5, .2) + .06 * (G(-.5, .16, .2, .13) + G(.5, .16, .2, .13)) - .10 * G(0, .58, .34, .07) - .16 * max(0, P.nod) * (1 - v)
    L.put(k, 'pale', np.clip(s + .035 * g + .04 * n, .03, 1)); L.rim(k, -1, -1, .14, -.3)
    for a, b, ang, m in CRACK:
        Q = [(a * 90, b * 124)]
        for i in range(m): ang += r.normal(0, 26); d = 7 + r.random() * 6; Q.append((Q[-1][0] + d * np.cos(np.radians(ang)), Q[-1][1] - d * np.sin(np.radians(ang))))
        Q = P.at([(i / 90, j / 124) for i, j in Q]); c = (L.line(Q[:3], 2 if k_ > .6 else 1) | L.line(Q[2:], 1)) & k; L.add(c, -.42); L.add(sh(c, 1, 1) & ~c & k, .12)
    o = k & ~L.poly(P.at([(a * .92, b * .935) for a, b in C.FACE])) & (e > .35); L.put(o, 'near', .42); L.rim(o, 1, 1, .2, -.2)
    if old: q = _old(L, P) & k; L.put(q, 'pale', .30); L.add(sh(q, 1, 1) & ~q & k, .11); L.add(sh(q, -1, -1) & ~q & k, -.10)
    E = Layer(); m = L.m > 0; rr = np.hypot(u, v); E.put(m & ~sh(m, 0, -1) & (v < 0) & (rr > 1), 'wood', .86); lip = R.grow(R.grow(R.grow(R.grow(k)))) & ~R.grow(R.grow(k)) & m; E.put(lip & (z + .5 * g > -.12), 'wood', np.clip(.70 + .14 * g, 0, 1)); return L, E, k
def _old(L, P): q = np.zeros(L.m.shape, bool); f = max(.5, P.k); return np.any([C.limbs(L, [(P.at(p), tuple(max(1, w * f) for w in ((2, 4, 1) if len(p) == 3 else (2, 3, 1))))]) for p in C.OLD], 0)
def olds(*pose): return once(_olds, *pose)
def _olds(*pose):   # all the old counts at once, glowing: warm as a lamp behind a door, not like embers. One Layer per group, so they can wake one after another
    P = Pose(*pose); o = []
    for j in range(4):
        L = Layer(); f = max(.5, P.k); it = [(P.at(p), tuple(max(1, w * f) for w in ((2, 4, 1) if len(p) == 3 else (2, 3, 1)))) for p in C.OLD[j * 5:j * 5 + 5]]; q = C.limbs(L, it); L.put(R.grow(q), 'glow', .34); L.put(q, 'glow', .56); L.put(L.mask(lambda d: [d.line([(round(a + PAD), round(b + PAD)) for a, b in pts[:-1] if 1] + [(round(pts[-1][0] + PAD), round(pts[-1][1] + PAD))], fill=255) for pts, _ in it]) & q, 'glow', .70); o.append(L)
    return o
def stroke(which, b, *pose, mat='eye'): return once(_stroke, which, round(b * 26), mat, *pose)
def _stroke(which, m, mat, *pose):   # one burning mark, cut from the top down
    L = Layer(); P = Pose(*pose); off, seed, bow = which; f = P.k; r = np.random.default_rng(seed); n = 26; m = max(2, m)
    Q = P.at([(off + (bow * np.sin(i * .23) + r.normal(0, .7)) / 90, (i * 5.2 - 66) / 124) for i in range(n)]); w = [f * (2 + 9 * np.sin(np.pi * min(1, (i + 1.2) / (n + 1))) ** .55 + r.normal(0, .7)) for i in range(n)]
    q = C.limbs(L, [(Q[:m], w)]); L.put(R.grow(q), mat, .30); L.put(q, mat, .57)
    if m > 3: L.put(C.limbs(L, [(Q[1:m], [max(1, a - 4 * f) for a in w[1:]])]) & q, mat, .72); L.put(C.limbs(L, [(Q[2:m], [max(1, a - 8 * f) for a in w[2:]])]) & q, mat, .95)
    return L
def lit(L, g):   # a glowing layer at strength g (0..1): it ignores the lamps
    o = Layer.__new__(Layer); o.__dict__ = dict(L.__dict__); o.e = L.s * g; o.m = np.where(o.e > .1, L.m, 0).astype(np.uint8); return o
def face(marks=2, glow=0., tilt=0, turn=0., nod=0., old=True): return once(_face, marks, round(glow * 8) / 8, round(tilt), turn, nod, old)
def _face(marks, glow, tilt, turn, nod, old):   # close-up plate in the middle of the screen, one Layer; glow = the old counts
    p = (240, 138, 78, 107, turn, nod, tilt); o = [big(old, *p)[0]]
    if glow: o += [lit(l, glow) for l in olds(*p)]
    return merge(*o, *[lit(stroke(s, 1, *p), 1) for s in (ONE, TWO)[:marks]])
def trunkish(*a): return once(_trunkish, *a)
def _trunkish(cx, y0, w0, y1, w1, seed):   # neck, shoulders and chest as an old tree: ridges fan out over the shoulders, dead twigs
    L = Layer(); g, n, w, *_ = once(_tex); for_ = [(0, w0), (.22, w0 * 1.02), (.36, w0 * 1.5), (.46, w1 * .78), (.60, w1 * .97), (1, w1)]; h = lambda f: y0 + (y1 - y0) * f
    r = np.random.default_rng(seed)
    for sd, f, a, ln, wd in ((-1, .47, 118, 46, 6), (-1, .60, 140, 38, 5), (1, .47, 66, 44, 6), (1, .58, 42, 42, 5)): branch(L, cx + sd * w1 * (.62 if f < .5 else .88), h(f), a, ln, wd, 'near', seed + int(a), .36, 3)
    pts = [(cx - x + r.normal(0, 2), h(f)) for f, x in for_] + [(cx + x + r.normal(0, 2), h(f)) for f, x in for_[::-1]]; k = L.poly(pts); X = (L.xx - cx) / np.interp(L.yy, [h(f) for f, _ in for_], [x for _, x in for_])
    L.put(k, 'near', np.clip(.32 + .17 * np.sin(X * 15 + 3 * w) + .14 * g + .08 * n - .08 * np.abs(X + .2), 0, 1)); L.rim(k, -1, -1, .34, -.2); return L
def far(L, dx, dy): o = Layer(); o.m, o.s, o.e = (sh(v, int(dx), int(dy)) for v in (L.m, L.s, L.e)); return o   # compose() only slides by PAD: longer moves go here
def over(img, parts):   # compose() in front of a finished picture
    k = np.zeros((H, W), bool)
    for L, dx, dy, _ in parts: dx, dy = int(round(dx)), int(round(dy)); k |= L.m[PAD - dy:PAD - dy + H, PAD - dx:PAD - dx + W] > 0
    return np.where(k[..., None], compose(parts), img)
# ---- air, snow, warm embers
def puff(img, x, y, age, life=1.6, a=.5, size=1., skip=None):   # one breath in hard steps, drifting up to the lamp
    if not 0 <= age < life: return img
    f = age / life; q = slice(max(0, int(y - 50)), min(H, int(y + 24))), slice(max(0, int(x - 20)), min(W, int(x + 80))); xx, yy = XX[q], YY[q]; d = np.zeros(xx.shape)
    for i in range(5): d = np.maximum(d, np.clip(1.25 - np.hypot(xx - x - ((10 + 9 * i) * f ** .7 + 3 * np.sin(i * 2.4 + 3 * f)) * size, (yy - y + ((6 + 5 * i) * f + 3 * np.cos(i * 1.7)) * size) * 1.35) / ((6 + (11 + 3 * (i % 3)) * f ** .6) * size), 0, 1))
    d = np.floor(d * 3 + BAYER[q] * .8) / 3 * a * min(1, f * 6) * (1 - f) ** .8
    if skip is not None: d = d * ~skip[q]
    img = img.copy(); img[q] = (img[q] + (np.array((186, 206, 208)) - img[q]) * np.clip(d, 0, 1)[..., None]).astype(np.uint8); return img
def snowfall(img, t, n, seed, v, big_=0, x0=0, x1=W, y1=H):   # slow flakes; big_ = how many of them are 2 px wide
    img = img.copy(); r = np.random.default_rng(seed)
    for i, (a, b, p, q) in enumerate(r.random((n, 4))):
        y = int((b * y1 + v * (.7 + .6 * q) * t) % y1); x = int(x0 + (a * (x1 - x0) + 7 * np.sin(t * (.5 + q) + 9 * p) - 5 * t) % (x1 - x0)); z = 1 + (i < big_); img[y:y + z, x:min(x1, x + z)] = ((226, 230, 226), (156, 176, 188), (113, 138, 155))[0 if i < big_ else 1 + i % 2]
    return img
def sparks(img, x, y, t, n=7, seed=2, h=60):
    for a, b, c in np.random.default_rng(seed).random((n, 3)):
        f = (t * (.25 + .25 * c) + a) % 1; X, Y = int(x + (b - .5) * 40 * f + 4 * np.sin(6 * f + 9 * a)), int(y - h * f)
        if 0 <= X < W and 0 <= Y < H and f < .85: img[Y, X] = ((255, 208, 120), (240, 128, 48), (138, 60, 34))[min(2, int(f * 3.4))]
    return img
def steps(x, n): return round(float(x) * n) / n   # poses are painted: move through n of them
def go(t, a, d): return float(ease((t - a) / d))
def quick(t, a, d): u = np.clip((t - a) / d, 0, 1); return float(ease(u) + .10 * np.sin(np.pi * np.clip((u - .55) / .45, 0, 1)))   # a bird's move: fast, a little too far, rest
def thing(pose, li, old=True, old_g=0., marks=(1., 1.), glow=1., body=None, bli=None, dx=0, dy=0, snow=None):   # part list of the big Counter; marks = how far each stroke is cut, glow = their strength
    L, E, _ = big(old, *pose); P = Pose(*pose); hot = np.clip(lamp(P.cx, P.cy + 10, 2.6 * P.hh, 1.2, .8, 1.2) * max(glow * bool(marks) * .55, np.max(old_g)), 0, 1); o = []
    if body: o.append((trunkish(*body), 0, 0, (li if bli is None else bli) + .3 * hot))
    o += [(L, dx, dy, li + .35 * hot * (np.max(old_g) == 0) + .10 * hot), (E, dx, dy, hot * (hot > .3))]
    for l, g in zip(olds(*pose) if np.max(old_g) > .1 else (), np.broadcast_to(old_g, 4)): o.append((lit(l, float(g)), dx, dy, 1))
    if snow: o.append((snow, dx, dy, li + .1))
    return o + [(lit(stroke(w, b, *pose), glow), dx, dy, 1) for w, b in zip((ONE, TWO), marks) if b > .02]

# ---- the places. The bus stop itself comes from stop.py
try: import stop
except Exception as x: stop = None; print('counter_w: stop.py is not ready, plain background:', x)
def scene(t, parts, **k):
    if stop: return stop.scene(t, parts=parts, **k)
    if 'bg' not in _c: P = tall('wide').parts(); g = Layer(); g.put(g.m == 0, 'fog2', .4); _c['bg'] = [g, lift(P['shelter']), lift(P['bench'])]
    return compose([(L, 0, 0, .9) for L in _c['bg']] + [(L, a, b, 1) for L, a, b in parts])
def near(t, on=1.):
    if stop and hasattr(stop, 'CLOSE'): return stop.CLOSE(t, on)
    return compose([(once(forest, 0), 0, 0, 1)])
@cached
def forest(i):
    L = Layer(); r = np.random.default_rng(60 + i)
    if i == 0:   # glowing mist, far trunks
        q = np.clip(1 - np.hypot((L.xx - 285) / 1.5, L.yy - 120) / 190, 0, 1); L.put(L.m == 0, 'fog1', np.clip(.12 + .80 * q ** .8 + .07 * blobs(L.m.shape, 14, 40, 3), 0, 1))
        for x in range(-12, W + 24, 31): trunk(L, x + int(r.integers(-9, 9)), -PAD, 236, int(r.integers(5, 11)), 'fog1', x + 99, .34, -1, r.integers(-5, 5))
        for x in (30, 118, 196, 402, 462): conifer(L, x, 236, int(r.integers(110, 190)), 46, 'fog1', x, .28)
    if i == 1:
        for x, w_ in ((18, 17), (84, 12), (146, 15), (214, 11), (404, 16), (452, 13)): trunk(L, x, -PAD, 262, w_, 'fog2', x, .30, -1, r.integers(-8, 8))
        for x, y, a in ((84, 60, 38), (146, 90, 205), (214, 40, 150), (18, 120, 25), (404, 70, 150), (452, 110, 160)): branch(L, x, y, a, 34, 3, 'fog2', x + y, .24, 3)
        foliage(L, [(x, y - r.integers(0, 14), 24, 18) for y in (246, 268) for x in range(-20, W + 24, 16)], 'fog2', 8, base=.25, amp=.25)
    if i == 2:   # the trunk it stands behind
        trunk(L, 366, -PAD, H + PAD, 58, 'near', 31, .50, -1, -6); branch(L, 340, 62, 150, 40, 5, 'near', 5, .32, 4); branch(L, 392, 190, 30, 34, 4, 'near', 9, .32, 3)
    if i == 3:   # black frame nearest to us
        trunk(L, 34, -PAD, H + PAD, 62, 'near', 32, .34, 1, 8); branch(L, 58, 70, 30, 46, 5, 'near', 12, .26, 4); foliage(L, [(20, -4, 60, 26), (110, -14, 50, 18), (452, -8, 60, 24)], 'leaf', 13, base=.20, amp=.26); foliage(L, [(x, 274, 34, 16) for x in range(-10, W + 20, 40)], 'near', 33, base=.34, amp=.3)
    return L

# ---- the two of them near: Wren turned to it on the left, the plate on the right
WX, WY = 14, -30   # lift of Wren's turned close-up
def wq(fn, *a, bow=0): return once(_wq, fn, bow, *a)
def _wq(fn, bow, *a): L = getattr(R, fn)(*a); return lift(R.tilt(L, bow, *R.UP[1:]) if bow else L, WX, WY)   # bow: his own tilt(), forward over the page
def wren_near(t, lid, dx, dy, iris=1., brow=0, knit=0, mouth='shut', hy=0, li=1., bow=0):
    br = round(.5 + .5 * np.sin(t * 2.4)); f = lambda n, *a: (wq(n, *a, bow=-round(bow)), 0, hy, li); return [(wq('q_back'), 0, br, li), f('q_head'), f('q_eyes', lid, dx, dy, iris), f('q_brows', brow, knit), f('q_mouth', mouth), f('q_hat'), (wq('q_body'), 0, br, li)]
def skin(parts): return (parts[1][0].m[PAD:PAD + H, PAD:PAD + W] > 0) | (parts[5][0].m[PAD:PAD + H, PAD:PAD + W] > 0)
def blink(t, base, at): return next(('shut' if .05 <= t - a < .12 else 'half' for a in at if 0 <= t - a < .18), base)
def book():   # the notebook on his knee, seen from the road: top edge of the pages, their light on the inside, brown cloth below
    L = Layer(); x, y = 252, 244; k = L.poly([(x - 66, y + 5), (x, y + 13), (x + 66, y + 3), (x + 80, y + 40), (x - 80, y + 40)]); L.put(k, 'wood', .5); g = streaks(L.m.shape, 4, 3, 9)
    for sd in (-1, 1):
        p = L.poly([(x, y + 9), (x + sd * 14, y), (x + sd * 38, y - 5), (x + sd * 62, y - 2), (x + sd * 74, y + 30), (x + sd * 40, y + 27), (x, y + 38)]); L.put(p, 'paper', np.clip(.74 - .10 * sd * (L.xx - x) / 60 + .04 * g, 0, 1)); L.rim(p, 0, -1, .14, -.2); L.add(p & (np.abs(L.xx - x) < 5), -.22)
        for j in range(4): l = L.line([(x + sd * 12, y + 8 + j * 6), (x + sd * 36, y + 2 + j * 6), (x + sd * (60 + j), y + 4 + j * 6)], 1) & p & (g > -.6) & (L.xx.astype(int) % 9 > 1); L.put(l, 'sky', .55)
    L.add(L.line([(x, y + 9), (x, y + 40)], 1), -.4); return outline(L)
def tap(J, ws):   # one long finger, painted on the Shorts' canvas and lifted
    F = TL(); CC.finger(F, J, ws, .46, 0); return lift(F, 170, 0)
def pair(t, wren_, thing_, bg=None, bk=0, extra=(), on=1.):
    fl = 1 + .02 * np.sin(t * 9) + .012 * np.sin(t * 23); img = snowfall(near(t, on) if bg is None else bg, t, 60, 5, 20); parts = list(thing_) + list(extra) + list(wren_)
    if bk is not None: parts.append((once(book), 0, bk, .98 * fl))
    return over(img, parts)
KEY = .60 + lamp(215, 20, 330, .62)   # lamp light on the thing: strongest on the side of the plate that faces him
def reading(t, p, ph, frozen, wr):   # p = how far it has leaned in, ph = its own clock
    q = steps(p, 28); n = int(ph // .9); beat = ph % .9 < .16; pose = (374 - round(26 * q), 118 + round(5 * q), 60, 84, round(-.22 - .22 * q, 3), round(.30 + .24 * q, 3), -round(9 * q)); dy = int(beat) + round(.6 * np.sin(ph * 1.7))
    fs = []
    for i, (x, h) in enumerate(((404, 0), (428, -7), (450, -3))):   # it counts on the fingers of one hand: one rises, the next one rises
        up_ = 9 if n % 3 == i else 0; x -= 170; y = 236 + h - up_; fs.append((once(tap, ((x + 22, 330), (x + 15, 276), (x + 9, y + 26 - up_), (x + 1, y + 6 - up_), (x - 9 + up_ // 2, y - 5 - 2 * up_)), (14, 13, 11, 9, 4)), 0, 0, .85))
    pu = .78 + .16 * np.sin(ph * 2.1); return pair(t, wr, thing(pose, KEY, glow=pu, body=(372, 176, 26, 330, 96, 5), dy=dy), extra=fs)

# ---- shots
def c2_two(t, T, c):   # on "that" it turns to us, then politely away; it counts on its fingers; he glances over, it notices
    a, b, d = c.word(5, 8), c.on(6) - 1., c.word(6, 10); turn = 1 - go(t, a - .1, 1.7) - go(t, b, 1.6) + 1.67 * go(t, d + .3, 1.5); tl = -4 * go(t, d + 1.6, .8)
    me = 'calm' if t < c.word(6, 6) else 'look' if t < d + 1.2 else 'calm' if t < d + 2.6 else 'look'; body, head = seated(turn, 2, tl, True); i = None if t < c.word(6, 2) or t > d else int((t - c.word(6, 2)) / .42) % 5
    fig = [(once(_tapped, i) if i not in (None, 4) else body, 0, 0), (head, 0, round(.5 + .5 * np.sin(t * 1.5)))]; img = scene(t, [(lift_bag(), 0, 0), (wsm(me), 0, 0), *fig], snow=True, weather='snow', push=t / T - .5)
    return puff(img, 218 + round(12 * t / T - 6), 166, t % 2.7 - .3, 1.4, .5, .42)
def _tapped(i):   # finger i of its left hand lifted by two pixels
    L = seated(0, 2, 0, True)[0].copy(); x = 169 - 7 + 4 * i + STOP[0]; k = L.rect(x, 180, 3, 22) & (L.m == MATS['wood2']); m, s = L.m.copy(), L.s.copy(); L.put(k, 'void', .06); j = sh(k, 0, -2); L.m[j] = sh(m, 0, -2)[j]; L.s[j] = np.clip(sh(s, 0, -2)[j] + .1, 0, 1); return L
def wsm(p): return once(_wsm, p)
def _wsm(p): L = lift(R.seated(p)); return merge(L, _cap(L, 2, 0, 152, 7, .8))
def lift_bag(): return once(_bag)
def _bag(): return lift(R.bag())
def c3_read(t, T, c):
    wr = wren_near(t, blink(t, 'low', (1.3, 4.6, 7.9)), 1 + int(t * 1.6) % 5, 8, hy=1, bow=8); img = reading(t, go(t, .8, T - 1.6), t - T + 90, 0, wr); return front(img, t, wr, True)
def c3_still(t, T, c):
    a = c.word(18, 5); q = t - a; ph = 90 + min(t, a); wr = wren_near(min(t, a + .5), *((blink(t, 'low', (.5,)), 1 + int(4 + t * 1.6) % 5, 8) if q < .7 else (blink(q, 'calm', (.7, 1.5)), 4, 1) if q < 1.5 else ('calm' if q < 2.6 else 'wide', 9, -1)), knit=0 if q < 2. else 3, hy=1 if q < .7 else 0, bow=8 - 2 * round(4 * go(q, .7, .7)))
    return front(reading(t, 1, ph, 1, wr), t, wr, q < 0)
def front(img, t, wr, breathe, n=26):
    if breathe:
        for b in np.arange(-.6, 14, 2.3): img = puff(img, 186, 203, t - b, 1.6, .55, .9, skin(wr))
    return snowfall(img, t, n, 9, 34, n // 2)
def c6_face(t, T, c):   # the plate comes out from behind the trunk, stops; "One."
    p = go(t, 0, c.on(40) - .1); q = steps(p, 14); one = np.clip((t - c.on(40) + .15) / .3, 0, 1); pose = (300, 112, 40, 57, round(.35 * (1 - q), 3), 0., round(-10 * q)); g = .50 + .10 * np.sin(t * 2.2) + .38 * one; dx = round(44 * (1 - p)); e = 5 * t / T; fog = .74 + .10 * np.roll(once(_drift), -int(t * 9), 1)[:, :W]
    h = far(once(grip), round(-22 * (1 - p)), 0); h.m[once(forest, 2).m == 0] = 0; hand = [(h, 0, 0, .75 + .3 * g)]; pr = [(once(forest, 0), 0, 0, fog), (once(forest, 1), round(-e), 0, .85)]; th = thing(pose, .74, False, 0., (1.,), g, (304, 148, 19, 300, 82, 5), dx=dx, dy=round(.6 * np.sin(t * 1.3))); th[0] = (th[0][0], dx, 0, .75); pr += th + [(once(forest, 2), 0, 0, .9)] + hand + [(once(forest, 3), round(-2.4 * e), 0, 1)]
    P = Pose(*pose); pr = [(far(L, a, b), 0, 0, l) if abs(a) > PAD else (L, a, b, l) for L, a, b, l in pr]; img = bloom(compose(pr), P.cx + dx - 6, P.cy, 78, (240, 100, 36), .40 * g); return sparks(img, P.cx + dx, P.cy - 20, t, 6)
def _drift(): a = blobs((H, W), 9, 50, 2); return np.hstack([a, a[:, ::-1]])
def grip():   # its hand round the trunk
    L = Layer()
    for i in range(4): CW.bit(L, [([(318, 172 + i * 9), (345, 158 + i * 12), (366, 161 + i * 14), (384 - 4 * abs(i - 1), 178 + i * 16)], (8, 10, 8, 1))], .58, 'wood2', 0, .80, own=True)
    return L
NEAR3 = ((236, 116, 52, 72), (238, 122, 64, 88), (240, 130, 77, 106))   # three painted distances
def c6_two(t, T, c):   # it comes closer, stops, thinks, and counts again
    a = c.on(43); s_ = .30 * a; b = np.clip((t - a + .35) / 1.1, 0, 1); tl = round(12 * quick(t, a - .95, .55))
    def at(i, tilt=0): pose = (*NEAR3[i], 0., round(.10 * (i == 2) * 1., 2), tilt); g = .62 + .3 * b + .05 * np.sin(t * 5); x, y, w_, h_ = NEAR3[i]; dy = round(.8 * np.sin(t * 1.4)); fog = .80 - .25 * b; P = Pose(*pose); return sparks(bloom(compose([(once(forest, 0), 24, 0, fog), (once(forest, 1), 0, 0, fog)] + thing(pose, .84 - .24 * b, False, 0., (1., b if i == 2 else 0), g, (x, y + h_ * .62, w_ * .36, y + h_ * .62 + 190 * w_ / 77, 1.65 * w_, 5), dy=dy) + [(once(forest, 3), -12, 0, 1)]), P.cx, P.cy, round(1.3 * h_), (240, 100, 36), (.22 + .16 * b)), P.cx, P.cy - 10, t, 8)
    i = 0 if t < s_ else 1 if t < 2 * s_ else 2; f = (t - (i + 1) * s_ + .3) / .3; A = at(i, tl if i == 2 else 0); return A if i == 2 or f <= 0 else dissolve(A, at(i + 1), f)
def c6_wren(t, T, c):   # he looks at it; it looks at its own knees, peeks, and looks at its knees again
    e_ = c.off(45); k = c.word(45, 2); peek = go(t, e_ - 1.1, .5) - quick(t, e_ + .15, .3); q = steps(peek, 6); pose = (366, 122, 60, 84, round(-.10 - .32 * q, 3), round(.62 - .34 * q, 3), round(5 - 7 * q)); s = go(t, k, .5)
    wr = wren_near(t, blink(t, 'low' if t < k else 'calm', (k - .1, 3.6, e_ - .3)), round(3 + 5 * s), round(8 - 9 * s), bow=8 - 2 * round(4 * s), brow=round(3 * go(t, c.word(45, 9), .4)), knit=2, mouth='press' if t > e_ else 'shut', hy=1 - round(s)); pu = .74 + .10 * np.sin(t * 1.8)
    return front(pair(t, wr, thing(pose, KEY, glow=pu, body=(366, 180, 26, 334, 96, 5), dy=round(.7 * np.sin(t * 1.3))), bk=round(12 * s)), t, wr, True)

# the bench plank, from above: every mark is somebody it found alone
M_ = tall('marks'); ROW = ((-14, 74), (62, 92), (156, 78), (236, 60)); FM = ((190, 124), (218, 126))   # planks (top, height); the two marks we see being cut
def plankbed():   # -> (bare Layer, full Layer, birth: which group a pixel belongs to)
    L = Layer(); s = L.m.shape; r = np.random.default_rng(12); L.put(L.m == 0, 'void', .2); st, fine, wear, sp = streaks(s, 5, 8, 40, keep=.62), streaks(s, 6, 3, 12, keep=.72), blobs(s, 7, 46, 2), blobs(s, 8, 17, 2); KN = ((66, 112, 3.2), (300, 90, 2.6), (404, 196, 3.6), (52, 214, 2.4), (238, 30, 3.)); f = M_.grain(s, 9, KN)
    for j, (y, h) in enumerate(ROW):
        k = L.rect(-PAD, y, W + 2 * PAD, h); L.put(k, 'wood2', np.clip((4.9 + .5 * wear + .45 * st + .3 * fine) / 8, 0, 1)); q = (f + j * 1.7) * 1.5 % 1 < .13; R.step(L, k & q, -.9); R.step(L, k & sh(q, 0, 1) & ~q, .45)
        v = k & (sp + .9 * (np.minimum(L.yy - y, y + h - L.yy) < 9) - .9 * (wear > .1) > .72); L.m[v] = MATS['roof']; R.step(L, v, -.4); R.step(L, v & ~sh(v, 0, 1), .9); R.step(L, sh(v, 0, 1) & ~v & k, -.8)
        for d, a in ((0, 1.3), (1, 1.6), (2, .6), (h - 1, -2.6), (h - 2, -1.7), (h - 3, -.8)): R.step(L, L.rect(-PAD, y + d, W + 60, 1), a)
        for x in range(-PAD, W + PAD, 7):
            if r.random() < .3: a = int(r.integers(3, 11)); R.step(L, L.rect(x, y, a, 2), -2.2); R.step(L, L.rect(x, y + 2, a, 1), 1)
        for _ in range(3): x, z = r.uniform(0, W - 60), y + r.uniform(.2, .8) * h; q = R.lock(L, [(x, z), (x + 24, z + r.normal(0, 1.5)), (x + 60, z + r.normal(0, 2))], 2.2, 0, .3); R.step(L, q, -2.2); R.step(L, sh(q, 0, 1) & ~q, .8)
    for x, y, a in KN: R.step(L, L.ell(x, y, 7, 4), -1); R.step(L, L.ell(x, y, 4.5, 2.6), -1.2)
    for x in (20, 262, 440):
        for y, h in ROW: z = y + h * .5; q = L.ell(x, z + 1, 6, 5); L.m[q] = MATS['wood']; R.step(L, q, -1.5); R.part(L, L.ell(x, z, 4, 4), 'metal', 4); L.put(L.ell(x + .8, z - .8, 2.6, 2.6), 'metal', .7); L.put(L.line([(x - 2, z + 1), (x + 2, z - 1)], 1), 'void', .3)
    bare = L.copy(); birth = np.full(s, 9999, int); n = 0; todo = []
    for j, (y, h) in enumerate(ROW):
        rows = 3 if j == 1 else 2; hh = (h - 10) / rows - 4
        for i in range(rows):
            x = -PAD + 9 * (i % 2) + 5 * j
            while x < W + 10:
                if any(abs(x + 11 - b) < 17 for b in (20, 262, 440)) and (i == 1 or rows == 2 and i == 0) or j == 1 and i in (1, 2) and 146 < x < 246: x += 9; continue
                z = y + 5 + i * (hh + 4); todo.append((np.hypot(x - 205, (z - 115) * 1.6) + r.uniform(0, 60), x, z, hh * r.uniform(.84, 1.05))); x += todo[-1][3] * 1.02 + r.uniform(6, 12)
    for i in (0, 1): _new(L, lambda: M_.carve(L, _cut(L, i, 1.), .95), birth, i)
    for n, (_, x, z, h) in enumerate(sorted(todo)): _new(L, lambda: M_.tally(L, x, z, h, 5 if r.random() < .86 else int(r.integers(2, 5)), .85 - .7 * n / len(todo), 100 + n), birth, n + 2)
    return bare, L, birth, len(todo) + 2
def _new(L, draw, birth, n): m, s = L.m.copy(), L.s.copy(); draw(); k = (L.m != m) | (L.s != s); birth[k & (birth == 9999)] = n
def _cut(L, i, f): x, y = FM[i]; Q = [(x + 3, y - 20), (x + 1, y), (x - 2, y + 22)]; q = [Q[0], ((Q[0][0] * 2 + Q[2][0]) / 3 + .5, y - 6), (x - .3, y + 8), Q[2]]; k = R.lock(L, q, 4.6, .2, .6); return k & (L.yy < y - 21 + 46 * f)
def c7_marks(t, T, c):   # one mark, then another, then the years go over the plank
    bare, full, birth, n = once(plankbed); a = c.on(50); cut = [np.clip((t - (.5 + i * 2.1)) / 1.15, 0, 1) for i in (0, 1)]; leave = go(t, 3.9, 1.0); z0, z1 = max(4.5, c.word(50, 4)), c.word(50, 22) + .2; f = np.clip((t - z0) / (z1 - z0), 0, 1); years = 2 + (n - 2) * f ** 1.6
    L = bare.copy(); k = birth < years if f > 0 else np.zeros(birth.shape, bool)
    for i in (0, 1):
        if cut[i] > 0: k |= (birth == i) & (L.yy < FM[i][1] - 21 + 46 * cut[i] + 2)
    L.m[k] = full.m[k]; L.s[k] = full.s[k]; now = t < z0; day = 0 if now or f >= 1 else (.5 - .5 * np.cos((t - z0) * 1.9)) * min(1, (t - z0) / 1.) * min(1, (z1 - t) / .6)   # days pass, softly
    sw = 5 * np.sin(t * 1.1); fl = 1 + .02 * np.sin(t * 9); dx = -round(10 * t / T); li = (.70 + lamp(200 + sw, 110, 330, .66, 1.2, 1)) * fl * (1 - .22 * day); pr = [(L, dx, 0, li)]; i = int(cut[0] >= 1 and t > 2.0); x, y = FM[i]
    img = compose(pr)
    if day > 0: img = (img * (1 - day * np.array((.30, .10, -.06)))).clip(0, 255).astype(np.uint8)
    # the finger comes from the upper right, cuts, lifts, sets down again, cuts, folds away
    m = go(t, 1.75, .7); y0 = FM[0][1] - 20 + 43 * cut[0]; y1 = FM[1][1] - 20 + 43 * cut[1]; tx, ty = (FM[0][0] + 2 - 4 * cut[0], y0) if m <= 0 else (FM[0][0] - 2 + 30 * m - 4 * cut[1], y0 + (y1 - y0 if cut[1] else (FM[1][1] - 20 - y0) * m) if not cut[1] else y1); up_ = 10 * np.sin(np.pi * m) if 0 < m < 1 else 0; come = 1 - go(t, -.5, .9); off = come + leave
    if off < 1:
        ox = round(180 * off) + dx; oy = round(-110 * off - up_); w = 1.2 * np.sin(t * 1.7); X, Y = round(tx) - 90, round(ty); J = [(X + 175, Y - 190), (X + 132, Y - 108), (X + 74 + w, Y - 66 - 2 * w), (X + 20, Y - 42), (X, Y)]; F = TL(); CC.finger(F, J, (30, 26, 22, 17, 5), .46, 1. if min(cut[i], 1 - cut[i]) > 0 else .6); G_ = lift(F, 90, 0); shd = Layer(); q = sh(G_.m > 0, 9, 15); k = np.zeros((H, W), bool); yy, xx = slice(PAD - oy, PAD - oy + H), slice(PAD - ox, PAD - ox + W)
        if 0 <= PAD - oy and PAD - ox >= 0: k = q[yy, xx][:H, :W]; img = np.where(_fit(k)[..., None], (img * .62).astype(np.uint8), img)
        G2 = far(G_, ox, oy); img = over(img, [(G2, 0, 0, .95 * fl)]); hx, hy = round(tx) + ox, round(ty) + oy; hot = .5 + .5 * (0 < cut[i] < 1)
        img = bloom(img, hx, hy, 34, (246, 116, 44), .45 * hot)
        if 0 < cut[i] < 1: img = sparks(img, hx, hy + 2, t * 2.2, 8, h=26)
    for i in (0, 1):   # a fresh cut smoulders, then goes cold
        g = np.clip(1 - (t - (.5 + i * 2.1) - 1.15) / 2.2, 0, 1) * (cut[i] > 0)
        if g > .05: x, y = FM[i]; img = bloom(img, x + dx, y - 20 + 43 * cut[i] * .6, 20, (255, 106, 34), .5 * g, 4)
    return img
def _fit(k): o = np.zeros((H, W), bool); o[:k.shape[0], :k.shape[1]] = k; return o

BR = (202, 148, 76, 104, 0., .16, 0)   # it bows so that he can reach
def snowcap(pose, n, seed): return once(_snowcap, pose, n, seed)
def _snowcap(pose, n, seed):   # a thin line on every twig, a soft mound on the crown
    P = Pose(*pose); o = _cap(big(True, *pose)[0], 2, -PAD, pose[1] - pose[3] * .62, seed, .86); k = o.poly(P.at(RAG, .35)); L = Layer(); x = L.xx[0]; top = np.where(k.any(0), k.argmax(0) - PAD, 999); u = (x - P.cx - P.hw * P.s * 1.1) / (P.hw * 1.02)
    th = (n * np.sqrt(np.clip(1 - u ** 2, 0, 1)) + 1.6 * np.sin(x / 5.3) + 1.1 * np.sin(x / 2.9 + 1)) * (np.abs(u) < .97); q = (L.yy >= top - th) & (L.yy <= top + 2 + 1.5 * np.sin(x / 4.1)) & (th > 1); L.put(q, 'white', np.clip(.90 - .16 * np.clip(u, -1, 1) - .05 * (L.yy - top + th) * .5, .4, .95)); L.put(q & ~sh(q, 0, -1), 'white', .55); L.put(q & ~sh(q, -1, 0) & (u > .3), 'white', .5); return merge(o, L)
def bodycap(body, n): return once(_bodycap, body, n)
def _bodycap(body, n): return _cap(trunkish(*body), 2, body[1] + 22, 300, 8, .80)
def c9_snow(t, T, c):
    z = c.on(63) - .7; return c9_brush(t, z) if t < z else dissolve(c9_brush(t, z), c9_know(t, T, c), (t - z) / .5) if t < z + .5 else c9_know(t, T, c)
def c9_brush(t, z):   # his hand, three careful strokes; the thing does not move at all
    u = t / z; K = ((0, -70, 150), (.13, -30, 60), (.20, -34, 8), (.28, -30, 6), (.40, 22, -10), (.47, 0, 10), (.52, -14, 16), (.64, 20, 14), (.71, 8, 24), (.75, 2, 30), (.86, 24, 34), (1., -40, 150)); tt = [k[0] for k in K]; j = max(0, min(len(K) - 2, int(np.searchsorted(tt, u, 'right')) - 1)); f = float(ease((u - tt[j]) / (tt[j + 1] - tt[j]))); hx, hy = (K[j][n] + (K[j + 1][n] - K[j][n]) * f for n in (1, 2)); hx -= 24
    cap = snowcap(BR, 13, 5).copy(); X, Y = cap.xx, cap.yy; gone = np.zeros(cap.m.shape, bool)
    for a, b, x0, x1, y0, y1 in ((.28, .40, 76, 155, 8, 52), (.52, .64, 94, 153, 40, 74), (.75, .86, 76, 157, 55, 130)):   # each stroke clears what the fingers pass over
        if u > a: gone |= (X < x0 + (x1 - x0) * np.clip((u - a) / (b - a), 0, 1) + 3 * np.sin(Y)) & (Y > y0 - 60 * (a < .3)) & (Y < y1)
    cap.m[gone] = 0; fl = 1 + .02 * np.sin(t * 9); li = .66 + lamp(150, 10, 330, .55); body = (202, 214, 32, 390, 124, 5); bg = snowfall(near(t), t, 70, 5, 20)
    hand = once(_hand); H2 = far(hand, round(hx), round(hy)); img = over(bg, thing(BR, li, glow=.62 + .05 * np.sin(t * 1.4), body=body, snow=cap) + [(bodycap(body, 7), 0, 0, li + .1)])
    r = np.random.default_rng(4)
    for a, b, x0, x1, y0 in ((.28, .40, 104, 172, 24), (.52, .64, 106, 164, 44), (.75, .86, 100, 158, 80)):   # what he brushed off comes down in soft lumps
        for i in range(44):
            f, v, w_ = r.random(3); q = (u - a - (b - a) * f) * z
            if q > 0: x, y = int(x0 + (x1 - x0) * f + 16 * v * q), int(y0 + 8 * w_ + 24 * q + 62 * q * q); g = 1 + (i % 3 > 0) + (i % 5 == 0) + (i % 11 == 0); 0 <= y < H - 3 and img.__setitem__((slice(y, y + g), slice(x, x + g + (i % 2))), ((226, 230, 226), (176, 192, 200))[i % 2])
    return snowfall(over(img, [(H2, 0, 0, fl)]), t, 26, 9, 34, 13)
def _hand(): return lift(R.hand_bench(), 24, -176)
def c9_know(t, T, c):   # "Someone else waiting. I knew who that was."
    a, b = c.word(63, 7), c.word(63, 10); q = steps(go(t, b + .3, 2.2), 16); pose = (366, 118, 60, 84, round(-.05 - .35 * q, 3), round(.34 - .20 * q, 3), round(-4 * q)); fear = go(t, a, .5); away = go(t, b, .5)
    wr = wren_near(t, blink(t, 'calm' if t < a else 'low' if t > b + .2 else 'wide', (a - .2, b + .1, b + 2.2)), round(8 - 7 * away), round(-1 + 5 * away), iris=round(1 - .1 * fear, 1), knit=round(4 * fear), mouth='press' if t > a else 'shut', hy=round(1.4 * away)); li = KEY; body = (366, 176, 26, 330, 96, 5); cap = snowcap(pose, 9, 5).copy(); cap.m[(cap.xx < 352) & (cap.yy < 120)] = 0; caps = [(bodycap(body, 6), 0, 0, li + .1)]
    return front(pair(t, wr, thing(pose, li, glow=.7 + .08 * np.sin(t * 1.6), body=body, snow=cap) + caps, bk=None), t, wr, True)

# from chapter 10 on: the same plate, but now we know who sits there
def sitter():   # shoulders to knees at 2.2 times the bench size, painted: arms close, hands folded in the lap, knees together
    L = Layer(); x, y = 240, 170; J = [(x, y + 92), (x, y + 4), (x, y - 26), (x, y - 40), (x - 47, y - 22), (x - 60, y + 34), (x - 16, y + 62), (x + 47, y - 22), (x + 60, y + 34), (x + 16, y + 62), (x - 24, y + 66), (x - 20, y + 190), (x + 24, y + 66), (x + 20, y + 190)]; CW.body(L, J, s=2.2, lap=.6, hands=False, toes=False, warm=.7, cold=.55)
    CW.bit(L, L.ell(x + 15, y + 60, 15, 9), .56, 'wood2', 0, .70, own=True)   # one hand under the other, long fingers together
    for k in range(3): CW.bit(L, [([(x + 4, y + 66 + k * 3), (x - 12 + k * 4, y + 76 + k * 3), (x - 15 + k * 5, y + 85 + k * 2)], (6, 5, 1))], .54, 'wood2', 0, .66, own=True)
    CW.bit(L, L.ell(x - 14, y + 57, 14, 10), .62, 'wood2', 0, .74, own=True)
    for k in range(4): CW.bit(L, [([(x - 9, y + 49 + k * 6), (x + 8, y + 51 + k * 7), (x + 21 - k * 2, y + 58 + k * 7), (x + 27 - k * 4, y + 67 + k * 6)], (7, 7, 6, 1))], .66, 'wood2', 0, .78, own=True)
    return L
FROST = (240, 92, 42, 59)
def frost(src, seed=8, y1=200): return once(_frost, src, seed, y1)
def _frost(src, seed, y1): L = Layer(); k = src.m > 0; b = blobs(k.shape, seed, 6, 2); q = k & ~sh(k, 0, 1) & (L.yy < y1) & (b > -.35); L.put(q, 'white', .80); L.put(sh(q, 0, 1) & k & (b > .3), 'white', .52); return L
def c10_sits(t, T, c):
    e_ = go(t, 0, T); pose = (*FROST, 0., .12, 0); L = once(sitter); li = .80 + lamp(210, 60, 300, .36); dy = -round(3 * e_); th = [(L, 0, dy, li), (frost(L), 0, dy, li + .1)] + thing(pose, .62 + lamp(190, 0, 300, .42), glow=.62 + .06 * np.sin(t * 1.8), dy=dy) + [(frost(big(True, *pose)[0]), 0, dy, li + .1)]
    return snowfall(over(near(t), th), t, 10, 4, 7)
def c10_glow(t, T, c):   # still; then the head tilts, like a bird; then every count wakes, one group after another, warm
    tl = 2 * round(6.5 * quick(t, .17 * T, .42)); pose = (240, 142, 75, 103, 0., 0., tl); a = .27 * T; g = np.array([np.clip((t - a - i * .055 * T) / (.12 * T), 0, 1) for i in (0, 1, 2, 3)]); g = ease(g) * (.94 + .06 * np.sin(t * 1.9 + np.arange(4))); G = float(g.mean()); P = Pose(*pose); li = .60 + lamp(190, 0, 330, .55) * (1 - .6 * G) + lamp(P.cx, P.cy + 6, 190, .13 * G, 1, 1.1); dy = round(.5 + .5 * np.sin(t * 1.5)) if t > .2 * T else 0
    fr = frost(big(True, *pose)[0], y1=70).copy(); fr.m[blobs(fr.m.shape, 21, 9, 2) < -1.1 + 2.3 * go(t, a + .1 * T, .5 * T)] = 0; body = (240, 214, 32, 390, 124, 5); th = thing(pose, li, old_g=g, marks=(), body=body, dy=dy, snow=fr); m = 'glow' if G > .5 else 'eye'
    th += [(lit(stroke(w, 1., *pose, mat=x), k), 0, dy, 1) for w in (ONE, TWO) for x, k in (('eye', .62 + .3 * G * (G < .5)), ('glow', G * (G >= .5) * .95)) if k > .1]; img = over((near(t) * (1 - .22 * G)).astype(np.uint8), th); img = bloom(img, P.cx, P.cy, 165, (255, 176, 92), .24 * G, 7)
    q = (t - .58 * T) / (.36 * T)   # the frost on it melts: one drop runs down where an eye would be
    return snowfall(img, t, 10, 4, 7)
def c10_it(t, T, c):   # wide and quiet: two on a bench
    e_ = c.off(76); a = c.on(76); turn = 1 - .5 * go(t, a + .4, 1.4) - .5 * go(t, e_ - .3, 1.3); me = 'look' if t < c.word(76, 4) else 'calm'; body, head = seated(turn, 2, 3 * go(t, a + .6, 1.) , True)
    return puff(scene(t, [(lift_bag(), 0, 0), (wsm(me), 0, 0), (body, 0, 0), (head, 0, round(.5 + .5 * np.sin(t * 1.3)))], snow=True, push=t / T - .5), 218 + round(12 * t / T - 6), 166, t % 2.9 - .2, 1.5, .5, .42)
def c11_one(t, T, c):   # head up, then round to the right: somebody is there
    a = c.on(85); u = steps(go(t, .25, a * .55), 14); s = steps(quick(t, a * .62, .55), 10); one = np.clip((t - a + .1) / .25, 0, 1); pose = (352, 120, 60, 84, round(-.08 + .62 * s, 3), round(.52 * (1 - u), 3), round(4 * (1 - u) + 5 * s)); wr = wren_near(t, blink(t, 'calm' if t < a * .62 else 'wide', (a * .5,)), round(5 + 4 * go(t, .6, .3)), -1, iris=.9, knit=3, mouth='shut' if t < a + .6 else 'small', hy=-round(u)); P = Pose(*pose)
    img = front(pair(t, wr, thing(pose, KEY, glow=.62 + .36 * one, body=(356, 180, 26, 334, 96, 5)), bk=None), t, wr, True); return bloom(img, P.cx, P.cy, 90, (240, 100, 36), .26 * one)

SHOTS = 'c2_two c3_read c3_still c6_face c6_two c6_wren c7_marks c9_snow c10_sits c10_glow c10_it c11_one'.split()
if __name__ == '__main__':
    O = '/tmp/claude-0/s/391580751063/scratchpad/long/counter_w'; os.makedirs(O, exist_ok=True); bg = Layer(); bg.put(bg.m == 0, 'fog1', .5)
    a = [compose([(bg, 0, 0, 1), (lift(R.seated('calm')), 0, 0, 1), *[(q, 0, 0, 1) for q in seated(*k)], (standing(1), 100, 0, 1)]) for k in ((1, 2), (0, 2), (-1, 2), (0, 2, 0, True), (1, 2, 0, False, 12))] + [compose([(bg, 0, 0, 1), (face(), 0, 0, 1)])]
    Image.fromarray(np.vstack([np.hstack(a[:3]), np.hstack(a[3:])])).save(f'{O}/exports.png')
    P = lambda *q: (240, 138, 78, 107, *q); T = []
    for p in (P(0, 0, 0), P(-.45, 0, 0), P(.45, 0, 0), P(0, .4, 0), P(0, 0, 14), (240, 138, 44, 62, -.3, 0, -8)):
        b = big(True, *p); T.append(compose([(bg, 0, 0, 1), (trunkish(240, 190, 34, 330, 120, 5), 0, 0, 1), (b[0], 0, 0, 1), *[(lit(l, 1. * (p[4] == 0)), 0, 0, 1) for l in olds(*p)], (lit(stroke(ONE, 1, *p), 1), 0, 0, 1), (lit(stroke(TWO, .6, *p), 1), 0, 0, 1)]))
    Image.fromarray(np.vstack([np.hstack(T[:3]), np.hstack(T[3:])])).save(f'{O}/big.png')
    import time, film; big_ = '-b' in sys.argv; sys.argv = [a for a in sys.argv if a != '-b']
    for n in sys.argv[1:]:   # python3 counter_w.py <shot>...: strip of 12 and the time of a frame
        _, _, a, b = next(x for x in film.cut if x[0] == n); T = (b - a) / FPS; x = film.Ctx(a / FPS); f = globals()[n]; t0 = time.time(); ims = [f(min(T * i / 11, T - 1 / FPS), T, x) for i in range(12)]; t1 = time.time(); [f(min(T * i / 11, T - 1 / FPS), T, x) for i in range(12)]; t2 = time.time()
        assert all(i.shape == (H, W, 3) and i.dtype == np.uint8 for i in ims); print(n, 'first 12: %.1f s, then %.0f ms a frame' % (t1 - t0, (t2 - t1) / 12 * 1000)); Image.fromarray(np.vstack([np.hstack(ims[i:i + 3]) for i in range(0, 12, 3)])).save(f'{O}/{n}.png')
        if big_: Image.fromarray(up(np.hstack([ims[2], ims[8]])[:, :], 2)).save(f'{O}/{n}_b.png')
        for q in (.72, 1.35):   # recorded voices will be shorter or longer
            y = type('X', (), dict(on=lambda s, i: x.on(i) * q, off=lambda s, i: x.off(i) * q, word=lambda s, i, n: x.word(i, n) * q, mouth=x.mouth))(); [f(T * q * z, T * q, y) for z in (0, .3, .62, .97)]
