# Magic circles (director's reference, 28 Dec 2026; our own designs). Nothing in them is decoration: each says whose power it is and how far it has come.
# A circle = rings that turn on their own and can float at different heights. Lines are drawn by the pixel after the tilt, so they stay sharp lying on a floor.
#   circle(img, name, x, y, r, t, grow=1., flat=1., lift=0., power=1., half=0, mask=None)
#   grow 0..1 = draws itself from the middle outwards; flat = height against width (1 = facing us, .18 = on the floor); lift = pixels between the lowest and the highest ring
#   half -1 = only what lies behind the middle, 1 = only what lies in front: draw -1, then the person, then 1.   python3 circles.py sheet out.png
import sys, os, subprocess; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sweeper"))
import numpy as np
from functools import lru_cache
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter
from cast import BAYER
P = lambda a, r: np.array((np.sin(np.radians(a)) * r, -np.cos(np.radians(a)) * r))   # 0 = up, clockwise
def seg(a, b): n = max(2, int(np.hypot(*(np.array(b) - a)) * 22)); return np.linspace(a, b, n)
def poly(*Q): return np.vstack([seg(a, b) for a, b in zip(Q, Q[1:])])
def arc(r, a0=0, a1=360, w=0., n=0, ph=0.):   # w, n = waves on it
    a = np.linspace(a0, a1, max(4, int(abs(a1 - a0) / 3) + 1)); q = r * (1 + w * np.sin(np.radians(a * n + ph))) if n else np.full(len(a), r); return np.stack([np.sin(np.radians(a)) * q, -np.cos(np.radians(a)) * q], 1)
def dot(c, r, k=8): return np.array(c) + arc(r)[::max(1, 120 // k)]
rays = lambda n, r0, r1, c, ph=0., every=0, r2=0: [(seg(P(ph + i * 360 / n, r0), P(ph + i * 360 / n, r2 if every and i % every == 0 else r1)), c) for i in range(n)]
star = lambda n, k, r, c, ph=0.: [(seg(P(ph + i * 360 / n, r), P(ph + (i + k) * 360 / n, r)), c) for i in range(n)]
nodes = lambda n, r, z, c, ph=0.: [(dot(P(ph + i * 360 / n, r), z), c, 1) for i in range(n)]
# the letters of the temple: one stem, branches left or right, never both the same. Ours, no real alphabet
LET = [[((0, 0), (0, 4)), *b] for b in ([((0, 1), (2, 0))], [((0, 1), (2, 2)), ((0, 3), (-1, 4))], [((0, 0), (2, 1)), ((2, 1), (2, 3))], [((0, 2), (-2, 1)), ((0, 3), (2, 2))], [((0, 4), (2, 3)), ((0, 1), (-1, 0))], [((-1, 2), (2, 2))], [((0, 0), (-2, 1)), ((0, 2), (2, 3)), ((2, 3), (2, 4))])]
def letters(n, r, h, c, ph=0., skip=0):   # a band of n letters, h high, standing on the ring
    o = []
    for i in range(n):
        if skip and i % skip == 0: continue
        a = ph + i * 360 / n; u, v = P(a, 1), P(a + 90, 1); q = lambda x, y: u * (r + h * (.5 - y / 4)) + v * (h * x / 4); o += [(seg(q(*a_), q(*b_)), c) for a_, b_ in LET[(i * 5 + i // 7) % 7]]
    return o
def seven(c0, s, c, turn=0.):   # the sign of the seven branches: a stem and three on either side
    c0 = np.array(c0, float); A_, B_ = P(turn, 1), P(turn + 90, 1); q = lambda x, y: c0 + (B_ * x + A_ * y) * s; o = [(seg(q(0, -1), q(0, 1)), c)]
    for i, y in enumerate((-.55, -.1, .35)): o += [(poly(q(0, y), q(e * .55, y + .22), q(e * .55, y + .5)), c) for e in (-1, 1)]
    return o
def moon(c0, r, f, c):   # f = how full, -1 .. 1
    a = np.radians(np.linspace(0, 180, 14)); c0 = np.array(c0); L = np.stack([np.sin(a) * r, -np.cos(a) * r], 1); I = np.stack([np.sin(a) * r * f, -np.cos(a) * r], 1); return [(c0 + np.vstack([L, I[::-1]]), c, 1)]
def eye(r, h, c): x = np.linspace(-1, 1, 24); return [(np.stack([x * r, e * h * (1 - x * x)], 1), c) for e in (-1, 1)]
# colours: 0 dark 1 middle 2 bright 3 white, then the second colour 4 dark 5 bright
INKS = dict(lock=('6a3018 b0661e f0b040 fff0b8', '7a1c26 e0503c'), fire=('6a1424 b83a22 f88a34 ffeab0', '7a2060 f070a0'), moon=('26407a 5a86c8 a8d4f4 ffffff', '8a7a3a f4e08a'), aim=('1a4a34 3c9050 9cdc7c f4ffd8', '7a5a26 eec25a'), stars=('20306a 4a72c8 8cc8f8 ffffff', '6a5a30 ffe08a'), below=('5a1260 b0246a f0405e ffd0c0', '3a1050 a040c0'))
WHOSE = dict(lock=('THE SEAL', 'Aldric. a lock: the rings turn until they click'), fire=('SERIS', 'fire. the ring itself is burning'), moon=('MIRELLE', 'healing. the moon goes from new to full'), aim=('VOSS', 'the shot. four leaves close on one point'), stars=('SEVENFOLD', 'Dain. one star for every burned seal'), below=('WHAT KNOCKS', 'from under the temple. it points inwards'))
@lru_cache(None)
def rings(name, lit=1):   # -> layers (strokes, turns per second, height 0..1, starts at grow). From the middle outwards
    if name == 'lock':
        hole = [(dot((0, -.045), .055, 14), 3, 1), (poly((-.028, 0), (-.05, .13), (.05, .13), (.028, 0)), 3), (arc(.20), 2), (arc(.17), 1)]
        bits = [(np.vstack([poly(P(a - 13, .60), P(a - 13, d), P(a + 13, d), P(a + 13, .60)), arc(.60, a + 13, a + 360 / 7 - 13)]), 2) for i, a in enumerate(np.arange(7) * 360 / 7) for d in ((.70, .66, .72, .65, .70, .73, .67)[i],)]   # the teeth of a key, bent into a ring
        return [(hole, 0, 1., 0.), (star(7, 3, .47, 2) + star(7, 2, .47, 1) + [(arc(.47), 1)] + nodes(7, .47, .028, 3) + rays(7, .22, .30, 5), -.05, .75, .12), (bits + [(arc(.55), 1)] + rays(21, .55, .58, 1), .07, .5, .34), ([(arc(.78), 2), (arc(.93), 2), (arc(.955), 0)] + letters(42, .855, .085, 2, skip=6) + [x for i in range(7) for x in seven(P(i * 360 / 7, .855), .055, 5, i * 360 / 7)], -.03, .2, .55), (rays(84, .97, 1., 1, every=12, r2=1.07) + [(arc(1.), 1)] + [(poly(P(a - 3, 1.), P(a, 1.13), P(a + 3, 1.)), 2) for a in np.arange(7) * 360 / 7], .015, 0., .78)]
    if name == 'fire':
        fl = lambda n, r, h, c, w, ph=0: [(np.array([P(a + w * z * 360 / n, r + h * f) for z, f in ((-.5, 0), (-.56, .22), (-.40, .46), (-.05, .70), (.55, 1.), (.22, .66), (.26, .42), (.50, .24), (.5, 0))]), c) for a in ph + np.arange(n) * 360 / n]   # tongues that all lean one way
        return [([(poly((0, -.13), (.075, .02), (.045, .10), (-.045, .10), (-.075, .02), (0, -.13)), 3), (arc(.17), 2)], 0, 1., 0.), (star(3, 1, .46, 2) + star(3, 1, .46, 1, 60) + nodes(3, .46, .035, 5) + fl(9, .18, .13, 1, .9), .14, .7, .15), ([(arc(.50, w=.018, n=9), 2), (arc(.54), 0)] + letters(24, .61, .085, 5, skip=4), -.10, .45, .35), ([(arc(.70), 2), (arc(.73), 1)] + fl(14, .74, .20, 2, .95) + fl(14, .74, .10, 3, .5), .16, .2, .55), (fl(14, .98, .16, 1, .6, 12), -.12, 0., .75)]
    if name == 'moon':
        petal = lambda a, r0, r1, w, c: [(np.array([P(a + e * w * np.sin(np.pi * u), r0 + (r1 - r0) * u) for u in np.linspace(0, 1, 12)]), c) for e in (-1, 1)]
        return [(moon((-.015, 0), .11, .35, 3) + [(arc(.17), 2)], 0, 1., 0.), ([x for i in range(8) for x in petal(i * 45, .18, .46, 11, 2 if i % 2 == 0 else 1)] + nodes(8, .40, .014, 5), .05, .7, .14), ([(arc(.50), 2), (arc(.53), 0)] + letters(30, .60, .07, 1, skip=5), -.05, .5, .36), ([(arc(.68), 1), (arc(.92), 1)] + [x for i in range(8) for x in moon(P(i * 45, .80), .075, (1.01, .5, 0., -.5, -.95, -.5, 0., .5)[i] * (1 if i < 5 else 1), 3 if i in (3, 4, 5) else 2)] + [(arc(.80, i * 45 + 9, i * 45 + 36), 4) for i in range(8)], .035, .2, .55), ([(arc(.97), 2)] + rays(56, .98, 1.01, 1, every=7, r2=1.09), -.02, 0., .8)]
    if name == 'aim':
        leaf = lambda a, r0, r1, w, c: [(np.array([P(a + e * w * np.sin(np.pi * u ** .8), r0 + (r1 - r0) * u) for u in np.linspace(0, 1, 12)]), c) for e in (-1, 1)] + [(seg(P(a, r0), P(a, r1 - .04)), 0)]
        return [([(dot((0, 0), .03), 3, 1), (arc(.12), 3)] + rays(4, .05, .10, 5), 0, 1., 0.), ([x for i in range(4) for x in leaf(i * 90, .16, .50, 17, 2)] + [(arc(.32, i * 90 + 22, i * 90 + 68), 5) for i in range(4)], .06, .7, .15), ([(arc(.56), 2)] + rays(48, .56, .59, 1, every=4, r2=.63), -.08, .45, .35), ([(arc(.72), 1), (arc(.74), 0)] + [(poly(P(a - 7, .92), P(a, .76), P(a + 7, .92), P(a, .88), P(a - 7, .92)), 5) for a in (45, 135, 225, 315)] + letters(20, .82, .08, 1, 9), .05, .2, .55), ([(arc(1., i * 90 + 12, i * 90 + 78), 2) for i in range(4)] + rays(4, .94, 1.12, 3), 0., 0., .75)]
    if name == 'stars':
        S_ = [P(a, r) for a, r in ((0, .40), (52, .33), (98, .42), (150, .30), (205, .43), (256, .32), (308, .40))]; st = lambda c0, z, c: [(poly(*[np.array(c0) + P(i * 45, z if i % 2 == 0 else z * .3) for i in range(9)]), c, 1)]
        return [(seven((0, .01), .13, 3) + [(arc(.19), 2)], 0, 1., 0.), ([(seg(a, b), 1) for a, b in zip(S_, S_[1:] + S_[:1])] + [(seg(S_[i], S_[(i + 3) % 7]), 0) for i in range(7)] + [x for i, c in enumerate(S_) for x in (st(c, .075, 5) if i < lit else [(arc(.028) + c, 2)])], .02, .7, .14), ([(arc(.54), 2)] + rays(70, .54, .565, 1, every=10, r2=.60), -.04, .5, .36), ([(arc(.68), 1), (arc(.86), 1)] + letters(35, .77, .085, 2, skip=5) + [x for i in range(7) for x in (st(P(i * 360 / 7, .77), .07, 5) if i < lit else [(arc(.035) + P(i * 360 / 7, .77), 1)])], .03, .2, .55), ([(arc(1., i * 360 / 7 + 6, i * 360 / 7 + 45), 2) for i in range(7)] + [x for i in range(7) for x in st(P(i * 360 / 7, 1.), .05, 2)], -.015, 0., .78)]
    th = lambda n, r0, r1, w, c, ph=0.: [(poly(P(a - w, r0), P(a + w * .4, r1), P(a + w, r0)), c) for a in ph + np.arange(n) * 360 / n]   # below: every point turns to the middle, and the rings do not quite close
    return [(eye(.21, .11, 3) + [(poly((0, -.10), (.028, 0), (0, .10), (-.028, 0), (0, -.10)), 3), (arc(.09), 2)], 0, 1., 0.), (th(7, .52, .25, 9, 2) + [(arc(.52, 8, 340), 2), (arc(.55, 190, 520), 0)], -.09, .7, .14), (letters(28, .63, .09, 5, skip=4) + [(arc(.70, 20, 352), 1)], .06, .45, .36), (th(14, .92, .73, 5, 1) + [(arc(.92, 200, 535), 2)] + [(np.array([P(a + 5 * np.sin(k * 2.4), .92 + .03 * k) for k in range(6)]), 2) for a in (31, 118, 203, 287)], -.04, .2, .55), (th(21, 1.12, .97, 3, 0) + [(arc(1.12, 95, 440), 1)], .025, 0., .78)]
_hex = lambda s: [tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) for c in s.split()]
def circle(img, name, x, y, r, t, grow=1., flat=1., wide=1., lift=0., power=1., half=0, mask=None, lit=1, spin=1., lock=0., glow=1.):   # lock 0..1 = the rings come home to their marks and stand still
    if grow <= 0 or power <= 0: return img
    h, w = img.shape[:2]; a, b = INKS[name]; ink = _hex(a) + _hex(b); im = Image.new('P', (w, h), 0); g = ImageDraw.Draw(im); im.putpalette([0, 0, 0] + [v for c in ink for v in c])
    for strokes, sp, z, t0 in sorted(rings(name, lit), key=lambda q: q[2]):
        u = np.clip((grow - t0) / .24, 0, 1)
        if u <= 0: continue
        an = np.radians(((t * sp * 360 * spin + 180) % 360 - 180) * (1 - lock)); k = r * (.72 + .28 * (1 - (1 - u) ** 3)); M = np.array(((np.cos(an), -np.sin(an)), (np.sin(an), np.cos(an)))); y0 = y - lift * z
        for s in sorted(strokes, key=lambda q: (q[1] + 1) % 6 if q[1] < 4 else 5):
            q = s[0] @ M.T; full = len(s) > 2
            if not full and u < 1: q = q[:max(2, int(len(q) * u))]
            X, Y = x + q[:, 0] * k * wide, y0 + q[:, 1] * k * flat
            if half and full and (q[:, 1].mean() * half < 0): continue
            c = s[1] + 1; pts = list(zip(X.round(2), Y.round(2)))
            if full: g.polygon(pts, fill=c); g.line(pts + pts[:1], fill=c); continue
            if not half: g.line(pts, fill=c); continue
            run = []
            for p_, k_ in zip(pts, q[:, 1] * half >= -1e-9):
                if k_: run.append(p_)
                if (not k_ or p_ is pts[-1]) and len(run) > 1: g.line(run, fill=c)
                if not k_: run = []
    I = np.asarray(im); on = I > 0
    if mask is not None: on = on & mask
    if not on.any(): return img
    C = np.array([(0, 0, 0)] + ink, np.float32)[I] * on[..., None]; B = (BAYER if BAYER.shape == (h, w) else np.tile(BAYER, (h // BAYER.shape[0] + 1, w // BAYER.shape[1] + 1))[:h, :w])[..., None]
    halo = np.stack([gaussian_filter(C[..., i], 2., truncate=2.5) * .55 + gaussian_filter(C[..., i], 9., truncate=2.) * .9 for i in range(3)], -1) * power * glow; halo = np.floor(halo / 22 + B * .9) * 22
    if mask is not None: halo = halo * mask[..., None]
    o = np.clip(img + halo * (1 - img / 420.), 0, 255); k = on & (B[..., 0] < power * 1.25); o[k] = np.clip(C[k] * (.75 + .25 * min(power, 1.6)) + (power > 1) * 60 * (power - 1), 0, 255); return o.astype(np.uint8)
def flash(img, x, y, r, a, col=(255, 240, 200), n=8, flat=1.):   # the moment it is whole: long thin rays, a white middle
    if a <= 0: return img
    im = Image.fromarray(img); g = ImageDraw.Draw(im)
    for i in range(n): v = P(i * 360 / n, 1) * (1, flat); m = np.array((-v[1], v[0])) / np.hypot(*v); l = r * (1.45 if i % 2 == 0 else 1.05) * a; c = np.array((x, y)); g.polygon([tuple(c + m * 2.4 * a), tuple(c + v * l), tuple(c - m * 2.4 * a)], fill=col)
    return np.array(im)
BG = np.array((20, 22, 34), np.uint8)
def sheet():
    from sets import fnt
    im = np.full((6 * 236, 1160, 3), BG); y = 0; B1, B2 = fnt(8, font='PressStart2P-Regular.ttf'), fnt(12, font='PixelifySans.ttf')
    for i, n in enumerate(WHOSE):
        y = 236 * i; L = lambda a, *q, **k: circle(a, n, *q, **k); s = im[y:y + 236]; s = L(s, 118, 196, 96, 1.3, flat=.30, lift=124); 
        for j, (x, g) in enumerate(((290, .22), (468, .58))): s = L(s, x, 126, 84, 1.3 + .2 * j, grow=g)
        s = L(s, 672, 122, 98, 2.1, power=1.25); s = L(s, 985, 178, 150, 2.1, flat=.24); im[y:y + 236] = s
    p = Image.fromarray(np.repeat(np.repeat(im, 2, 0), 2, 1)); d = ImageDraw.Draw(p); f1, f2 = fnt(24, font='PressStart2P-Regular.ttf'), fnt(24, font='PixelifySans.ttf'); d.fontmode = '1'
    for i, (a, b) in enumerate(WHOSE.values()): d.text((1660, 472 * i + 22), a, fill=(240, 236, 224), font=f1, features=['-liga']); d.text((1660, 472 * i + 56), b, fill=(170, 176, 200), font=f2, features=['-liga'])
    return p
if __name__ == '__main__':
    if sys.argv[1] == 'sheet': sheet().save(sys.argv[2])
