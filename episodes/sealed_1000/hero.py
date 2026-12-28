# The five friends as storybook sprites (director's reference, 28 Dec 2026): stocky, chunky boots and hands, one big shape each, a dark line round every part,
# flat steps of shade instead of soft ones, cloth that never hangs still, one thing that shines. Same poses and same call as cast.fig, so every shot can use them.
# python3 hero.py out.png = sheet
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'sweeper'))
from cast import *
from cast import _bend
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter
import whistler
CLOCK = [0.]   # the film's time, set once per picture: cloth and embers move with it
_G = compose.__globals__
def ramp(**k):   # own colours: shadows lean to blue and violet, lights to yellow
    for n, c in k.items():
        if n not in MATS: MATS[n] = len(_G['RAMP']); _G['RAMP'] = np.vstack([_G['RAMP'], np.zeros((1, 8, 3), np.uint8)])
        _G['RAMP'][MATS[n]] = [[int(q[i:i + 2], 16) for i in (0, 2, 4)] for q in c.split()]
ramp(ink='140f26 140f26 140f26 1a1430 1a1430 1a1430 1a1430 1a1430', h_blue='10142b 1b2547 293a66 3a5486 4f73a3 6f97bb a3c2cf dfe9e0', h_red='2a0a1e 4a1228 741c30 a02a34 c8443a e06c48 f2a066 fbdc9c', h_gold='2e1420 5a2a24 8a4a26 b97428 dca03a f2c75a fbe68e fff8d2',
     h_plum='150a24 2a1240 431c5a 60297a 7f3f96 a260ac c892c4 eccfe2', h_leaf='0c1a1e 14302c 1f4a3a 306646 4a8450 74a45c a8c67a e0e8b0', h_white='2a2440 4c4668 74709a 9c9fc0 c4cbdc e2e6ea f6f4ee fffdf4', h_brown='1c0e18 361a22 55302c 77483a 986650 b98a68 d8b48c f2dcb8',
     h_steel='161a2c 2a3350 425274 627896 8a9fb4 b4c6cc dce6e2 fafcf4', h_skin='3a1424 6a2a34 9a4a42 c47458 e09a74 f2bd94 fcdcb8 fff2dc', h_coal='0e0c1c 1a1a30 2a2c48 3e4262 585e80 7c84a0 a8b0c0 dadfe2', h_black='0c0a1c 15142e 20224a 303a6c 4a5e98 7690bc b0c6d8 e8f0ee',
     h_blond='3a1e22 6a3c2a 9c6632 c99244 e6bc62 f6dc90 fdf0bc fffbe4', h_copper='2c0a18 561624 8a2a26 b8462a dc6c34 f29a4c fbc87c fff0c4', h_nut='1a0e1a 34202a 52343a 74504a 987060 ba9880 dcc4a8 f6ead2')
class Pen(whistler.Pen):   # the same pen, but it only works on the piece of the picture it draws on
    def mask(p, polys=(), dots=()):
        h, w = p.L.m.shape; o = np.zeros((h, w), bool); Q = [[tuple(v + PAD for v in p.at(q)) for q in P_] for P_ in polys]; C = [(*(v + PAD for v in p.at(c)), max(r * p.s, .433)) for c, r in dots]
        x = [a for P_ in Q for a, _ in P_] + [c[0] + e * c[2] for c in C for e in (-1, 1)]; y = [b for P_ in Q for _, b in P_] + [c[1] + e * c[2] for c in C for e in (-1, 1)]
        if not x: return o
        x0, x1, y0, y1 = max(0, int(min(x)) - 2), min(w, int(max(x)) + 3), max(0, int(min(y)) - 2), min(h, int(max(y)) + 3)
        if x1 <= x0 or y1 <= y0: return o
        im = Image.new('L', ((x1 - x0) * 3, (y1 - y0) * 3)); g = ImageDraw.Draw(im)
        for P_ in Q: g.polygon([((a - x0) * 3, (b - y0) * 3) for a, b in P_], fill=255)
        for a, b, r in C: g.ellipse([(a - x0 - r) * 3, (b - y0 - r) * 3, (a - x0 + r) * 3, (b - y0 + r) * 3], fill=255)
        o[y0:y1, x0:x1] = np.asarray(im.resize((x1 - x0, y1 - y0), Image.BOX)) > 96; return o
    def slope(p, k, r):   # -1 (away from the light) .. 1 (towards it), as if the part were round
        if not k.any(): return np.zeros(k.shape, np.float32)
        ys, xs = np.nonzero(k); z = int(r * 3) + 2; h, w = k.shape; a = slice(max(0, ys.min() - z), min(h, ys.max() + z + 1)), slice(max(0, xs.min() - z), min(w, xs.max() + z + 1)); b = gaussian_filter(k[a].astype(np.float32), float(r), truncate=3.)
        gy, gx = np.gradient(b); o = np.zeros(k.shape, np.float32); o[a] = -np.clip((gx * p.l[0] + gy * p.l[1]) * r * 2.6, -1, 1); return o
    def paint(p, k, mat, base, round_=5., amp=.22, grain=None, ink=True):
        if not k.any(): return k
        v = base + amp * p.slope(k, max(1.2, round_ * p.s)); v = v if grain is None else v + grain
        if ink: p.L.add(edge(k) & (p.L.m > 0), -.16)
        p.L.put(k, mat, np.clip(v * p.li, .02, .98)); return k
    def cel(p, k, mat, b=4, r=5., hi=.45, lo=-.30, ink=True, glow_=0.):   # flat steps: light, colour, shadow, deep shadow; and the dark line
        if not k.any(): return k
        g = p.slope(k, max(1.2, r * p.s)); v = (b + (g > hi) - (g < lo) * 1. - (g < -.8) + .5) / 8
        if ink: e = (edge(k) if p.s < 3.2 else rim_(k, 2)) & (p.L.m > 0); p.L.put(e, 'ink', .3) if p.s > .55 else p.L.add(e, -.2)
        p.L.put(k, mat, np.clip(v * p.li, .02, .98), glow_); return k
    def dot(p, q, w, h, mat, st, glow_=0., dx=0, dy=0):   # single pixels
        x, y = (int(round(float(v))) + PAD for v in p.at(q)); x += dx if p.d > 0 else -dx - w + 1; y += dy; b = slice(max(0, y), max(0, y + h)), slice(max(0, x), max(0, x + w)); p.L.m[b] = MATS[mat]; p.L.s[b] = np.clip((st + .5) / 8 * p.li, .02, .98); p.L.e[b] = glow_
def rim_(k, r=1):
    o = k
    for _ in range(r): o = grow(o)
    return o & ~k
edge = lambda k: (sh(k, 1, 0) | sh(k, -1, 0) | sh(k, 0, 1) | sh(k, 0, -1)) & ~k
def cr(P_, m=5, closed=True):   # a soft curve through the points
    P_ = [np.array(q, float) for q in P_]; N = len(P_); o = []
    for i in range(N if closed else N - 1):
        a, b, c, d = (P_[j % N] if closed else P_[min(max(j, 0), N - 1)] for j in (i - 1, i, i + 1, i + 2))
        for t in np.arange(m) / m: o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return o if closed else o + [P_[-1]]
def hang(a, l, w, t, m=6, stiff=1., ph=0., rest=6.):   # a strip of cloth from a: pulled back by the wind, a wave running down it, never through the ground
    o = [np.array(a, float)]
    for i in range(1, m + 1):
        u = i / m; g = np.radians(rest + 74 * np.tanh(.75 * w) * u ** .45 / stiff + (4 + 13 * min(1., abs(w))) * u * np.sin(t * 5.2 - 1.15 * i + ph)); q = o[-1] + np.array((-np.sin(g), -np.cos(g))) * l / m
        if q[1] < 1.6: q = np.array((q[0] - (1.6 - q[1]) * .9, 1.6))
        o.append(q)
    return o
# who: colours; back, body, top, pad = what only this person wears (folk.py)
# who: colours (coat, trim, trousers, boots, hair), size of the body, how low the coat hangs (units), how wide it swings
WHO = dict(kaen=dict(coat='h_blue', trim='h_brown', tb=5, legs='h_coal', boots='h_brown', bb=3, hair='h_black', low=20, wide=1., belt='h_brown', iris=('h_gold', 5)), aldric=dict(hand='h_brown', coat='h_white', trim='h_gold', tb=5, legs='h_white', boots='h_gold', bb=3, hair='h_blond', low=23, wide=1.14, belt='h_red', iris=('h_blue', 4)),
           seris=dict(coat='h_plum', trim='h_copper', tb=5, legs='h_coal', boots='h_coal', bb=2, hair='h_copper', low=11, wide=.96, belt='h_red', iris=('h_leaf', 5)), voss=dict(coat='h_leaf', trim='h_brown', tb=5, legs='h_brown', boots='h_nut', bb=2, hair='h_nut', low=24, wide=1., belt='h_brown', iris=('h_gold', 3)),
           mirelle=dict(coat='h_white', trim='h_blue', tb=4, legs='h_blue', boots='h_brown', bb=4, hair='h_nut', low=9, wide=.98, belt='h_blue', iris=('h_blue', 5)))
# mood: how open the eyes, brows (inner end up +, down -), brows raised, mouth
FEELS = dict(calm=(1, 0, 0, 'line'), smile=(.9, .3, .8, 'smile'), angry=(.8, -1, -.4, 'grit'), fear=(1.3, 1, 1.4, 'open'), shout=(1.1, -.9, .2, 'shout'), pain=(.4, -.9, -.6, 'grit'), sad=(.75, 1, .2, 'line'), cold=(.7, -.6, -.2, 'line'), aim=(.8, -.7, -.3, 'line'), talk=(1, .1, .6, 'open'))
def visage(n, q, who, p, c):   # tall dark eyes with a coloured heart and one light, a brow that does the acting, a very small mouth
    if n.s > 3.2: return portrait(n, q, who, p, c)
    s = n.s; mood = p.get('mood') or ('fear' if p.get('eye', 1) > 1.25 and who != 'kaen' else 'calm'); mo, tilt, rise, mouth = FEELS[mood]; lx, ly = p.get('look', (.35, 0)); shut = p.get('blink') or p.get('eye', 1) < .15; o = max(1, round(s * .75)); hb = 1 if who in ('kaen', 'voss') else 3
    if who in ('kaen', 'voss') and mo <= 1: mo *= .84
    for e, w_ in ((1.5, 2.3), (6.5, 1.9)):
        c_ = q(e, .2); w = max(2, round(w_ * s)); h = max(1 if mo < .6 else 2, round(4. * s * mo)); x0, y0 = -(w // 2), -(h // 2); near = e < 4
        if shut or (mood == 'aim' and near): n.dot(c_, w + 1, o, 'ink', 3, dx=x0, dy=o)
        else:
            n.dot(c_, w + o, h, 'h_white', 6, .6, dx=x0 - (o if near else 0), dy=y0); n.dot(c_, w, h, 'ink', 3, dx=x0 + round(lx * .6), dy=y0)
            if h > 2: n.dot(c_, max(1, w - 1), max(1, h // 2), c['iris'][0], c['iris'][1], .55, dx=x0 + round(lx * .6) + (w > 2), dy=y0 + h - max(1, h // 2) - (h > 4)); n.dot(c_, o, o, 'h_white', 7, .95, dx=x0 + round(lx * .6) + (w > 2) * (w - o), dy=y0 + (h > 4) - round(ly * .5) * (h > 5))
            n.dot(c_, w + 1 + o, o, 'ink', 3, dx=x0 - (o if near else 0), dy=y0 - o)
            if who in ('seris', 'mirelle'): n.dot(c_, o, o, 'ink', 3, dx=x0 - 2 * o if near else x0 + w, dy=y0 - 2 * o + (s > 1.4))
        bw = max(3, round((w_ + 1.5) * s)); by = min(y0 - 2 * o - 1, -round(4.2 * s)) - round(rise * s * .9); inner = 1 if near else -1
        for a in range(bw): u = (a / max(1, bw - 1) * 2 - 1) * inner; n.dot(c_, 1, o, c['hair'], hb - 1 if hb > 1 else hb, dx=a - bw // 2, dy=by - round(tilt * u * s * 1.))
    n.dot(q(5., -3.), o, o, 'h_skin', 3); m = q(4.2, -5.9); w = max(2, round(2.6 * s)); x0 = -(w // 2)
    if mouth == 'line': n.dot(m, w, o, 'h_skin', 2, dx=x0)
    if mouth == 'smile': n.dot(m, w, o, 'h_skin', 1, dx=x0); n.dot(m, o, o, 'h_skin', 1, dx=x0 + w, dy=-o); n.dot(m, o, o, 'h_skin', 1, dx=x0 - o, dy=-o)
    if mouth == 'grit': n.dot(m, w + 2 * o, 2 * o + 1, 'ink', 3, dx=x0 - o, dy=-o); n.dot(m, w, o, 'h_white', 6, dx=x0, dy=0)
    if mouth in ('open', 'shout'): h = max(2, round((3.4 if mouth == 'shout' else 2.) * s)); w += mouth == 'shout'; n.dot(m, w, h, 'ink', 3, dx=x0, dy=-(h // 3)); h > 2 and n.dot(m, max(1, w - 2), o, 'h_red', 4, dx=x0 + 1, dy=h - h // 3 - o)
    if who in ('mirelle', 'seris', 'kaen'): b = max(2, round(2.2 * s)); n.dot(q(-.6, -2.8), b, o, 'h_skin', 3 if who != 'mirelle' else 2, dx=-b // 2)
    if who == 'voss' and s > .8: [n.dot(q(1.2, -2.6), o, o, 'h_skin', 7, dx=i, dy=i) for i in range(max(2, round(2.4 * s)))]
def portrait(n, q, who, p, c):   # the same face from close by: lid 0 .. 1, look in pixels of the old close-ups, mouth 0 shut 1 half 2 open 3 the smallest smile, brow + raised - pressed, power = gold in his eyes
    f = {**dict(lid=.6, look=0, mouth=0, brow=0., power=0.), **p.get('face', {})}; L = n.L; li = n.li; ST = lambda k, m, v, g=0.: L.put(k, m, (v + .5) / 8 * li, g); lid, br = f['lid'], f['brow']; lk = np.clip(f['look'] / 9, -1, 1); M = lambda *a: n.mask([cr([q(*b) for b in a], 5)]); mk, mv = c['iris']; hb = 1 if who == 'kaen' else 2; lid = lid * .8 if who == 'kaen' and lid < .8 else lid
    ST(M((5, .6), (6., -2.6), (5.2, -3.6), (3.6, -3.3), (4.6, -2)), 'h_skin', 4); ST(n.limb([q(3.9, -3.5), q(5.2, -3.7)], (.18, .22)), 'h_skin', 2); ST(n.limb([q(5.3, .2), q(5.7, -2)], (.16, .3)), 'h_skin', 6)
    for e, z in ((1.4, 1.), (6.6, .8)):
        near = e < 4; U = lambda a, b: q(e + a * z, .1 + b); h = .35 + 1.75 * lid; op = n.mask([cr([U(-2.1, .1), U(-1.3, h * .85), U(.2, h), U(1.5, h * .8), U(2.1, 0), U(1.2, -.9 - .5 * lid), U(-1., -.9 - .5 * lid)], 5)]) if lid > .06 else np.zeros_like(L.m, bool)
        if lid > .06:
            ST(op, 'h_white', 6); ST(op & ~sh(op, 0, 2), 'h_white', 4); g = U(.15 + .8 * lk, .25); I = op & n.mask([[g + (A(a) * (1.25 * z, 1.75)) for a in range(0, 360, 15)]]); ST(I, 'ink', 3); J_ = op & n.mask([[g + (A(a) * (.95 * z, 1.42)) for a in range(0, 360, 15)]]); y0 = n.at(g)[1] + PAD; ST(J_, mk, mv - 2 + 2 * f['power'], .3 + .5 * f['power']); ST(J_ & (L.yy > n.at(g)[1] + 1), mk, min(7, mv + f['power']), .45 + .5 * f['power']); ST(op & n.mask([[g + (A(a) * (.42, .7)) for a in range(0, 360, 30)]]), 'ink', 3); ST(op & n.mask([], [(g + n.d * np.array((-.45, 0)) + (0, .85), .42)]), 'h_white', 7, .95); ST(op & n.mask([], [(g + (.4, -.6), .2)]), 'h_white', 6, .7)
            ST((n.limb([U(-2.3, .1), U(-1.3, h * .85 + .1), U(.2, h + .15), U(1.6, h * .8 + .1), U(2.3, .1)], (.18, .42, .46, .4, .18))), 'ink', 3); ST(n.limb([U(-1., -1. - .5 * lid), U(1.1, -1. - .5 * lid)], (.12, .12)), 'h_skin', 3); ST(n.limb([U(-1.5, h + .9), U(.3, h + 1.15), U(1.7, h + .8)], (.1, .16, .1)), 'h_skin', 3)
        else: ST(n.limb([U(-2.1, .1), U(0, -.55), U(2.1, .1)], (.2, .34, .2)), 'ink', 3)
        i_ = 1 if near else -1; Y_ = 3.5 + 1.1 * max(br, -.5) + (.4 if lid > .7 else 0); ST(n.limb([U(-2.5 * i_, Y_ - .5), U(0, Y_ + .35 - .1 * br), U(2.2 * i_, Y_ + .1 + (.9 * br if br < 0 else .5 * br))], (.2, .5, .42)), c['hair'], hb)
    m = f['mouth']; u = .5 if m == 3 else 0
    if m in (0, 3): ST(n.limb([q(2.4, -5.9 + u * .4), q(4.2, -6.15), q(6.1, -5.9 + u)], (.14, .2, .14)), 'h_skin', 1); ST(n.limb([q(3.6, -7.1), q(4.9, -7.1)], (.12, .12)), 'h_skin', 3); u and ST(n.limb([q(6.3, -5.2), q(6.5, -5.7)], (.12, .16)), 'h_skin', 3)
    else: k = n.mask([cr([q(2.6, -5.6), q(4.3, -5.3), q(6., -5.6), q(5.4, -6.4 - .7 * m), q(4.2, -6.7 - .8 * m), q(3.1, -6.4 - .7 * m)], 5)]); n.cel(k, 'ink', 3, 1); ST(k & sh(~k, 0, max(1, round(.7 * n.s * .5))), 'h_white', 6); m > 1 and ST(k & n.mask([], [(q(4.2, -8.4), 1.2)]), 'h_red', 4)
    if who == 'kaen': ST(M((-1.6, -2.4), (.4, -2), (1., -3), (-.8, -3.5)), 'h_skin', 4)
def closeup(who, x=0, y=0, w=.15, zoom=6.4, d=1, **k):   # head and shoulders of the same person, the same clothes
    L = Layer(); hero(L, 240 + x - d * 4, 148 + y + 88 * zoom, zoom, who, P(hip=(0, 46), lean=1, head=-1, nh=(4, 30), fh=(6, 34), wind=w, behind=None, face=k), d); return L
star = lambda n, c, r, mat='h_gold', st=6, g=.8: (n.dot(c, 1, 1, mat, min(7, st + 1), g), r > 1 and [n.dot(c, 1, 1, mat, st - 1, g * .8, dx=a, dy=b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))])
def cloak(n, who, T, sd, up, w, t, l, mat, b, wide=1., lining=None, ragged=0, stiff=1.):   # its own chain on the outer and the inner edge; pattern and hem belong to one person only
    A0, B0 = T - sd * 9.5 * wide + up * 2, T + sd * 5 * wide + up * 1; O_ = hang(A0, l, w, t, stiff=stiff, rest=13); I_ = hang(B0, l * .95, w * .62, t, stiff=stiff, ph=-.7, rest=2); m = len(O_); at = lambda u, v: (lambda i, f: (O_[i] * (1 - f) + O_[min(i + 1, m - 1)] * f) * (1 - u) + (I_[i] * (1 - f) + I_[min(i + 1, m - 1)] * f) * u)(min(int(v * (m - 1)), m - 1), v * (m - 1) - min(int(v * (m - 1)), m - 1))
    N = 6 if ragged else 4; hem = [at(i / N, 1.) + np.array((0, (5.5 if ragged else 2.2) * (1 if i % 2 else -.4))) for i in range(N + 1)]; hem = [np.array((a, max(1.2, b_))) for a, b_ in hem]
    k = n.mask([cr(O_, 4, False) + (hem if ragged else cr(hem, 4, False)) + cr(I_[::-1], 4, False)]); n.cel(k, mat, b, 8, .5, -.2)
    dk = n.mask([cr([at(.52, v) for v in np.linspace(.04, 1, 6)], 3, False) + [at(1.1, 1.05), at(1.1, .02)]]) & k; n.cel(dk, lining or mat, max(0, b - 2), 9, .7, -.4, ink=False)   # the inside, seen past his back
    for u in (.17, .36): f = n.limb([at(u, v) for v in (.2, .5, .8, 1.)], (.3, .7, 1.1, 1.3)) & k; n.L.put(f, mat, (b - 1 + .5) / 8 * n.li)
    he = k & ~n.mask([cr(O_, 4, False)[:-1] + [h + np.array((0, 3.6)) for h in (hem if ragged else cr(hem, 4, False))] + cr(I_[::-1], 4, False)[1:]])
    if who == 'aldric':   # gold hem with sun rays climbing out of it
        n.L.put(he, 'h_gold', 5.5 / 8 * n.li); [n.L.put(n.mask([[at(u - .05, .97), at(u, .80), at(u + .05, .97)]]) & k & ~dk, 'h_gold', 4.5 / 8 * n.li) for u in (.06, .2, .34, .48)]; c = at(.26, .56); n.L.put(n.mask([], [(c, 3.4)]) & k & ~dk, 'h_gold', 5.5 / 8 * n.li)
    if who == 'seris':   # it burned once and never quite went out
        X = np.sin(np.arange(k.shape[1]) * 1.9 + int(t * 8) * 2.4) > -.2; n.L.put(he, 'h_copper', 3.5 / 8, .45); n.L.put(he & ~sh(he, 0, -1) & X, 'h_gold', 6.5 / 8, .85)
        for i in range(5): v = (t * .55 + i * .37) % 1; q = at((i * .23) % .9, .98) + np.array((-14 * w * v - 3 * np.sin(5 * v + i), 13 * v)); v < .85 and n.dot(q, 1, 1, 'h_gold' if v < .4 else 'h_copper', 6 if v < .4 else 4, .85 - .5 * v)
    if who == 'voss':   # sewn from leaves: rows of them, each with a lighter tip
        for r_, v in enumerate((.30, .50, .70, .90)):
            for i in range(5): u = (i + .5 * (r_ % 2)) / 4.6; c = at(u, v); f = n.mask([[c + (-3.4, 4), c + (3.4, 4), c + (2.6, -.5), c + (0, -4.4), c + (-2.6, -.5)]]) & k & ~dk; e = f & ~sh(f, 0, -1); n.L.put(f, mat, (b - .5 + (i + r_) % 2) / 8 * n.li); n.L.put(e, mat, (b - 1.5) / 8 * n.li)
    if who == 'mirelle':   # white outside, the night sky inside
        n.L.put(he, 'h_blue', 4.5 / 8 * n.li); [star(n, at(u, v), r_, 'h_gold', 6) for u, v, r_ in ((.62, .42, 1), (.74, .60, 2), (.60, .74, 1), (.84, .80, 1), (.70, .90, 1)) if n.s > .7]; [n.L.put(n.mask([], [(at(.24, v), 2.3)]) & ~n.mask([], [(at(.24, v) + (1.5 * e, .3), 2.)]) & k, 'h_blue', 4.5 / 8 * n.li) for v, e in ((.50, 1), (.66, .5), (.82, -1))]
    if who == 'kaen':   # mended four times, every patch from another coat
        for u, v, mt, z in ((.24, .58, 'h_leaf', 3.6), (.40, .84, 'h_red', 3.)): c = at(u, v); f = n.mask([[c + (-z, z), c + (z, z * .8), c + (z * .9, -z), c + (-z, -z * .8)]]) & k; n.cel(f, mt, 3, 2); n.s > .8 and [n.dot(c + g, 1, 1, 'h_nut', 6) for g in ((-z, z), (z, z), (z, -z), (-z, -z))]
    return at
def hero(L, x, y, s, who='kaen', p=REST, d=1, li=1., light=(-.5, -.8), aura=0.):   # see cast.fig: the same joints, the same units
    if who not in WHO: return fig(L, x, y, s, who, p, d, li, light, aura)
    if s < 4 and 'face' not in p: import puppet; return puppet.figure(L, x, y, s, who, p, d, li)   # painted pieces; the drawing below only for very big close-ups
    F = Layer(); o = _hero(F, x, y, s, who, p, d, li, light); k = F.m > 0; L.m[k], L.s[k], L.e[k] = F.m[k], F.s[k], F.e[k]; return o   # on a sheet of its own, so the dark line goes round this person only
def _hero(L, x, y, s, who, p, d, li, light):
    s = float(s); c = WHO[who]; n = Pen(L, x, y, s, d, light, li); t = CLOCK[0] + dict(aldric=.3, seris=.8, voss=1.3, mirelle=1.9).get(who, 0); w = p['wind']; hip = np.array(p['hip'], float); up = A(90 - p['lean']); sd = np.array((up[1], -up[0])); nk = hip + up * 30; T = hip + up * 26; W_ = c['wide']; coat, trim, tb = c['coat'], c['trim'], c['tb']; ST = lambda k, m, v, g=0.: L.put(k, m, (v + .5) / 8 * li, g)
    hu = A(90 - p['lean'] - p['head']); hs = np.array((hu[1], -hu[0])); q = lambda a, e: nk + hu * (10.6 + e * 1.12) + hs * a * 1.12; b = 4
    cape_ = None; lay_ = lambda a: np.array((a[0], max(1.6, a[1])))
    # ---- behind him
    bh = p.get('behind'); pk = bh is not None and getattr(bh, '__name__', '') == 'pack'
    if pk: bh(n, hip, up, sd, w)
    elif who == 'aldric': cloak(n, who, T, sd, up, w, t, 62, 'h_red', 4, 1.16)
    elif who == 'seris': cloak(n, who, T, sd, up, w, t, 58, 'h_plum', 3, 1., 'h_red')
    elif who == 'voss': cloak(n, who, T, sd, up, w, t, 52, 'h_leaf', 4, 1.06, None, 1)
    elif who == 'mirelle': cloak(n, who, T, sd, up, w, t, 60, 'h_white', 5, 1., 'h_blue')
    elif c.get('back'): c['back'](n, T, sd, up, w, t)
    elif bh: cloak(n, who, T, sd, up, w, t, 44, 'h_nut', 4, 1.)
    if who == 'seris': k = hang(q(-8, 2), 46, w * 1.1 + .1, t, 7, ph=.6, rest=16); n.cel(n.limb(k, (4., 6.4, 7., 6.4, 5.4, 4., 2.4, .4)), 'h_copper', 4, 4); [ST(n.limb([a + (e, 0) for a in k[1:7]], (.5,) * 6), 'h_copper', 6 if e < 0 else 2) for e in (-2.4, 2.)]; n.cel(n.limb([k[1] - (4.6, 0), k[1] + (4.6, 0)], (1.5, 1.5)), 'h_gold', 5, 1.5)
    if who == 'kaen': k = hang(q(-5, 8), 34, w * 1.2 + .15, t, 6, ph=1., rest=20); n.cel(n.limb(k, (3.4, 5., 5.2, 4.4, 3., 1.7, .3)), 'h_black', 3, 3); ST(n.limb([a - (1.6, 0) for a in k[1:6]], (.5,) * 5), 'h_black', 5)
    if who == 'voss':   # quiver
        a = T - sd * 11 + up * 9; v = up * .94 - sd * .34; n.cel(n.limb([a, a - v * 26], (4.6, 4.)), 'h_brown', 4, 3); n.cel(n.limb([a - sd * 4, a + sd * 4], (1.6, 1.6)), 'h_gold', 4, 1.5); [(n.cel(n.limb([a + sd * e, a + sd * e * 1.3 + v * (7 + i)], (.7, .7)), 'h_nut', 5, 1), n.cel(n.limb([a + sd * e * 1.25 + v * (5 + i), a + sd * e * 1.4 + v * (11 + i)], (2., 1.2)), 'h_white' if i % 2 else 'h_red', 5, 1.5)) for i, e in enumerate((-3, 0, 3))]
    def arm(h, o, dk):
        e, h = _bend(T + sd * o - up * 1.5, h, 17, 17, -1); v = (h - e) / max(1e-6, np.hypot(*(h - e))); m = np.array((-v[1], v[0])); a0 = T + sd * o - up * 1.5
        if who in ('seris', 'mirelle'):   # wide sleeves, open and heavy at the wrist
            z = e + v * 12; g = np.array((-.3 * w, -1.)) * (8.5 + 1.5 * np.sin(t * 5 + o)); u_ = m if m[1] > 0 else -m; k = n.limb([a0, e, z], (6., 5.8, 5.6)) | n.mask([cr([e + u_ * 5, z + u_ * 5.4, z - u_ * 5 + g, e + v * 3 - u_ * 4 + g * .7, e - u_ * 5.4])]); n.cel(k, coat, b - dk, 5); ST(n.mask([[z + v * 1.6 + u_ * 5.2, z - v * 1.6 + u_ * 5.4, z - v * 2.6 - u_ * 5 + g, z + v * .4 - u_ * 5 + g]]) & k, trim, tb - dk)
        else: n.cel(n.limb([a0, e, h - v * 5], (6.4 * W_, 5.5, 5.)), c.get('arm', coat if who != 'aldric' else 'h_white'), b - dk, 4); mt = dict(aldric='h_gold').get(who, c.get('cuffs', 'h_brown')); n.cel(n.limb([e + v * 5, h - v * 3.4], (5.2, 5.6)), mt, 4 - dk, 3); who == 'kaen' and [ST(n.limb([e + v * a - m * 5, e + v * (a + 1.6) + m * 5], (.5, .5)), 'h_nut', 6 - dk) for a in (7, 10.6)]; who == 'aldric' and ST(n.limb([e + v * 4.6 - m * 5.4, e + v * 4.6 + m * 5.4], (1., 1.)), 'h_red', 4 - dk)
        return e, h, v
    def fist(h, v, dk): n.cel(n.limb([h - v * 2.6, h + v * .6], (3.6, 4.2)), c.get('hand', 'h_skin'), 5 - dk, 3); s > .9 and [ST(n.limb([h + v * 2.6 + np.array((-v[1], v[0])) * a, h + v * .4 + np.array((-v[1], v[0])) * a], (.3, .3)), c.get('hand', 'h_skin'), 3 - dk) for a in (-1.4, 1.4)]
    e, h, v = arm(p['fh'], 6.5 * W_, 1); fist(h, v, 1)
    # ---- legs: big boots
    before = L.m > 0; legs = np.zeros_like(before)
    for f, o, dk in ((p['ff'], 4.4, 1), (p['nf'], -3.6, 0)):
        f = np.array(f, float) + (0, 3.5); kn, f = _bend(hip + sd * o, f, 23, 23, 1); v = (kn - f) / max(1e-6, np.hypot(*(kn - f))); tip = np.radians(-min(26., max(0., f[1] - 4) * 4)); R = lambda a, e_: f + np.array((np.cos(tip) * a - np.sin(tip) * e_, np.sin(tip) * a + np.cos(tip) * e_))
        k1 = n.cel(n.limb([hip + sd * o, kn, f + v * 8], (7.4, 6.4, 5.)), c['legs'], (3 if who not in ('aldric',) else 4) - dk, 4)
        k2 = n.cel(n.limb([f + v * 1, f + v * 13], (4.8, 5.6)), c['boots'], c['bb'] + 1 - dk, 3); k3 = n.cel(n.mask([cr([R(-5.4, 4), R(-5.6, -3.4), R(9.4, -3.4), R(10, -.4), R(6, 3), R(2.4, 6)], 4)]) & (L.yy < y + PAD * 0 + 1 + .5 if False else True), c['boots'], c['bb'] + 1 - dk, 3)
        ST(k3 & ~sh(k3, 0, -max(1, round(1.3 * s))), 'ink' if who != 'aldric' else 'h_brown', 3); k4 = n.cel(n.limb([f + v * 13.4 - (5.4, 0), f + v * 13.4 + (5.4, 0)], (2., 2.)), c['boots'] if who != 'kaen' else 'h_nut', min(6, c['bb'] + 2 - dk), 2)
        if who == 'aldric': n.cel(n.mask([cr([kn + (6, 5), kn + (8, -1), kn + (3, -6), kn + (-2, 0)])]), 'h_gold', 5 - dk, 3)
        if who == 'kaen': [ST(n.limb([f + v * a - (4.6, 0), f + v * (a + 2.4) + (4.6, 0)], (.6, .6)) & k2, 'h_nut', 6 - dk) for a in (4, 8)]
        legs |= k1 | k2 | k3 | k4
    # ---- the coat: open in front, swinging round the knees
    kx = (p['nf'][0] + p['ff'][0]) / 2; sp = abs(p['nf'][0] - p['ff'][0]) / 2; low = c['low'] * np.clip((hip[1] - 9) / 18, .14, 1) + max(0., hip[1] - 52); wave = lambda a: 1.4 * np.sin(a * .5 + t * 4.4); hem = lambda a: np.array((kx * .8 + a - (3 + 1.5 * abs(w)) * w, max(1.2, low + wave(a) + .012 * a * a)))
    kn = [(_bend(hip + sd * o_, np.array(f_, float) + (0, 3.5), 23, 23, 1), f_) for f_, o_ in ((p['nf'], -3.6), (p['ff'], 4.4)) if f_[1] < 26]; ed = [hip + sd * 10 * W_ + up * 4, hip - sd * 9.5 * W_ + up * 4, hip + sd * 12 * W_ - up * 2, hip - sd * 12 * W_ - up * 2] + [hem(a) for a in (14.5 * W_ + .42 * sp, 7, 0, -7, -15.5 * W_ - .42 * sp)]
    for (k_, f_), _ in kn: g = k_ + (f_ - k_) * np.clip((k_[1] - low) / max(4., k_[1] - f_[1]), 0, 1); ed += [k_ + (8.5, 1), k_ + (4, 7.5), k_ - (8, 0)] + ([(g[0] + 7.5, max(low, g[1])), (g[0] - 7.5, max(low, g[1]))] if low < 22 or hip[1] < 32 else [])
    sk = n.mask([hull(ed)]); op = n.mask([[hip + sd * 3.4 + up * 1, hem(9.5 + .30 * sp) - (0, 5), hem(-.5 - .10 * sp) - (0, 5)]]) & sk if hip[1] > 27 else np.zeros_like(sk); ST(op & ~legs, coat, 1); L.add(op & legs, -.10); pan = sk & ~op; n.cel(pan, coat, b, 8, .5, -.25)
    for a in (-10, -5): ST(n.limb([hip + sd * a * .75 - up * 5, hem(a * 1.15) + (0, 1)], (.3, 1.2)) & pan, coat, b - 1)
    r1 = max(1, round(1.5 * s)); tr = (pan & ~sh(pan, 0, -r1)) | (pan & grow(op)); ST(tr, trim, tb)
    if who == 'seris': ST(tr & (np.sin(L.xx * 1.4 + int(t * 8)) > .5), 'h_gold', 6, .7)
    if who == 'mirelle' and s > .7: [star(n, hem(a) + (0, e_), 1 + (i == 1), 'h_blue', 4, 0) for i, (a, e_) in enumerate(((-11, 8), (-5, 13), (12, 9)))]
    if who == 'kaen': g = hip - sd * 6 - up * 11; k = n.mask([[g + (-4, 4), g + (3.6, 4.6), g + (4, -4), g + (-3.6, -4.4)]]) & pan; n.cel(k, 'h_brown', 5, 2); s > .8 and [n.dot(g + a, 1, 1, 'h_white', 5) for a in ((-4, 2), (-4, -2), (4, 2), (4, -2), (0, 5), (0, -5))]
    # ---- body
    to = n.mask([cr([nk + sd * 5, T + sd * 10.5 * W_ + up * 0, T + sd * 10.5 * W_ - up * 10, hip + sd * 9.6 * W_ + up * 2, hip - sd * 9.6 * W_ + up * 2, T - sd * 10.5 * W_ - up * 10, T - sd * 10.5 * W_, nk - sd * 6], 4)]); n.cel(to, coat, b, 8, .5, -.3); fr = lambda a, e_: hip + sd * (a + 2.6) * W_ + up * e_
    ST(n.limb([fr(1.4, 24), fr(1, 14), fr(.6, 3)], (1.1, 1.1, 1.1)) & to, trim, tb)
    if who == 'aldric':   # a sun in armour
        n.cel(n.mask([cr([T + sd * 11.4 + up * 1, T + sd * 13 - up * 8, T + sd * 9 - up * 17, T - sd * 6 - up * 18, T - sd * 12 - up * 8, T - sd * 10 + up * 1], 4)]), 'h_gold', 4, 6, .4, -.25); u = T + sd * 3.4 - up * 7; [ST(n.mask([[u + A(a + 14) * 4, u + A(a) * (8 if a % 90 else 9.6), u + A(a - 14) * 4]]), 'h_gold', 6) for a in range(0, 360, 45)]; n.cel(n.mask([], [(u, 3.2)]), 'h_red', 4, 2)
        for a in (-8.5, 0, 8.5): n.cel(n.mask([cr([hip + sd * (a - 5) + up * 4, hip + sd * (a + 5) + up * 4, hip + sd * (a + 5.4) - up * 7, hip + sd * a - up * 12, hip + sd * (a - 5.4) - up * 7], 3)]), 'h_gold', 4 + (a == 0), 3)
    ba = n.limb([hip - sd * 10 * W_ + up * 4.4, hip + sd * 10.4 * W_ + up * 4.4], (2.3, 2.3)); n.cel(ba, c['belt'], 3 if c['belt'] != 'h_brown' else 4, 2); n.cel(n.limb([fr(.8, 4.4) - sd * .8, fr(.8, 4.4) + sd * .8], (2.7, 2.7)), 'h_gold', 5, 2)
    if who in ('kaen', 'mirelle', 'voss'):   # strap and bag
        n.cel(n.limb([T + sd * 8 - up * 1, hip - sd * 8 + up * 3], (1.5, 1.5)), 'h_brown', 4, 1.5)
        if who != 'voss': g = hip - sd * 9.4 - up * (3 + .8 * np.sin(t * 5)); z = 1.15 if who == 'mirelle' else .9; n.cel(n.mask([cr([g + np.array(a) * z for a in ((-7, 6), (6.4, 6), (7, -5), (4, -7.4), (-5, -7.4), (-7.6, -4))], 3)]), 'h_brown', 4, 4); n.cel(n.mask([cr([g + np.array(a) * z for a in ((-7.6, 7), (7, 7), (6.6, 0), (0, -2.6), (-7, 0))], 3)]), 'h_brown', 5, 3); n.cel(n.mask([], [(g + (0, -1.4), 1.6)]), 'h_gold', 6, 1); who == 'mirelle' and (n.L.put(n.limb([g + (-2.6, 4), g + (2.6, 4)], (.8, .8)) | n.limb([g + (0, 1.6), g + (0, 6)], (.8, .8)), 'h_white', 6.5 / 8 * li))
    if 'body' in c: c['body'](n, hip, T, nk, sd, up, W_, t, w, fr, hem)
    # ---- round the shoulders
    if who in ('seris', 'voss', 'mirelle') or (who == 'kaen' and bh and not pk):
        mt, mb = dict(seris=('h_red', 4), voss=('h_steel', 5), mirelle=('h_white', 5), kaen=('h_nut', 4))[who]; j = 2.6 if who in ('seris', 'voss') else .8; P_ = [T + sd * a * W_ - up * (e_ + j * (i % 2) + .5 * np.sin(t * 5 + i)) for i, (a, e_) in enumerate(((14.5, 3), (12.5, 8), (9, 10), (5, 11), (1, 11.6), (-3, 12), (-7, 12), (-11.5, 11), (-16.5, 6)))]
        k = n.mask([(cr(P_, 3, False) if j < 1 else P_) + [T - sd * 13 + up * 2.4, T - sd * 8 + up * 5, nk - sd * 5 + up * 1, nk + sd * 6, T + sd * 10 + up * 3]]); n.cel(k, mt, mb, 6, .45, -.3); e_ = k & ~sh(k, 0, -max(1, round(s))); ST(e_, mt if who != 'mirelle' else 'h_blue', mb - 2 if who != 'mirelle' else 4)
        for a in (-9.5, -3.5, 9): ST(n.limb([T + sd * a * .7 + up * 1, T + sd * a * W_ - up * 7], (.3, 1.)) & k, mt, mb - 1)
        u = T + sd * 6.4 - up * .6; n.cel(n.mask([], [(u, 2.4)]), 'h_gold', 5, 1.6); cape_ = k
        if who == 'voss': [ST(n.limb([T + sd * a - up * e_, T + sd * a - up * (e_ + 3)], (.4, .4)) & k, 'h_steel', 3) for a, e_ in ((-10, 3), (-5, 1), (-1, 4), (3, 2))]
    # ---- head
    n.cel(n.limb([nk - up * 2, nk + up * 4], (4.2, 4.)), c.get('flesh', 'h_skin'), 3, 2)
    if who == 'kaen':   # one red scarf, two long ends
        for i, (l_, r_) in enumerate(((40, 3.), (31, 3.6))): k = hang(T - sd * 7 + up * 4, l_, w * 1.5 + .75, t, 6, ph=i * 1.3, rest=26); n.cel(n.limb(k, (2.4, r_, r_ + .6, r_ + .4, r_, r_ - .4, r_ - 1.4)), 'h_red', 3 + i, 2.5); ST(n.limb([k[5], k[6]], (.6, 1.)), 'h_red', 6)
    if who == 'mirelle': n.cel(n.mask([cr([q(4, 15.4), q(-5, 16), q(-12, 9), q(-13.4, -2), q(-13, -12), q(-4, -14), q(3, -13), q(7, -10), q(9.8, -2), q(10.6, 8)], 4)]), 'h_white', 5, 7, .5, -.3)
    if who == 'voss': n.cel(n.mask([cr([q(4, 15), q(-5, 16), q(-12, 10), q(-13, -1), q(-10, -11), q(-2, -13), q(5, -11), q(9.4, -3), q(10.6, 8)], 4)]), 'h_leaf', 1, 7)
    if who in ('aldric', 'seris', 'kaen'): n.cel(n.mask([cr([q(6, 13), q(-3, 15.5), q(-9.6, 10), q(-10.4, 1), q(-9 - .6 * w, -8 if who != 'kaen' else -4), q(-3, -7), q(2, 0)], 4)]), c['hair'], 2 if who != 'kaen' else 1, 5)
    fc = n.mask([cr([q(*a) for a in ((-6, 7), (-6.2, -2), (-3.4, -7), (1.6, -9.6), (5.6, -9), (8.2, -5.4), (8.9, 1), (8.6, 7), (2, 11))], 4)]); n.cel(fc, c.get('flesh', 'h_skin'), 5, 5, .7, -.45); 'flesh' in c or ST(fc & ~sh(fc, 0, -max(1, round(1.4 * s))) & (n.slope(fc, 4 * s) < .3), 'h_skin', 4)
    if who in ('aldric', 'seris', 'kaen'): n.cel(n.mask([cr([q(-6.6, 2.6), q(-4, 2.4), q(-3.8, -1.2), q(-6, -2.6)], 3)]), 'h_skin', 4, 1.5)
    visage(n, q, who, p, c); hb = 4 if who in ('aldric', 'seris') else 2 if who == 'kaen' else 3
    if who == 'aldric':   # a lion's mane, swept back
        n.cel(n.mask([cr([q(9.6, 7), q(6, 7.4), q(1, 5.6), q(-3, 7), q(-5.4, 2), q(-7, -5), q(-11.6 - w, -10), q(-11, -3), q(-14.6 - 2 * w, -3.6), q(-12, 4), q(-15 - 2 * w, 6), q(-10.4, 11), q(-8, 16), q(0, 18), q(7, 16.4), q(11, 11)], 3)]), c['hair'], hb, 5, .4); [ST(n.limb([q(*a), q(*b_), q(*c_)], (.5, .6, .3)), c['hair'], 2) for a, b_, c_ in (((4, 15), (-2, 12), (-6, 6)), ((-2, 16), (-8, 11), (-10, 4)), ((8, 13), (3, 10), (-1, 8)))]
        for a, r_ in ((-6.5, 4.6), (-2, 6.6), (3, 7.6), (7.6, 5.6)): n.cel(n.mask([[q(a - 2.2, 11), q(a * 1.12, 12 + r_), q(a + 2.2, 11)]]), 'h_gold', 5, 1.5)
        n.cel(n.limb([q(-9.4, 9.6), q(0, 11.4), q(10, 9.6)], (1.5, 1.8, 1.5)), 'h_gold', 5, 1.5); n.cel(n.mask([], [(q(4, 11.2), 1.9)]), 'h_red', 5, 1)
    if who == 'kaen':
        n.cel(n.mask([cr([q(10.4, 6), q(8.6, 5), q(7.2, 9.4), q(4.6, 9.8), q(2.4, 5), q(.4, 8.6), q(-2, 4.2), q(-3.6, 6), q(-4., -4), q(-5.4 - w, -11.5), q(-7.6, -4), q(-10.4, 3), q(-9.6, 11), q(-3, 16.6), q(5, 16), q(10.2, 12)], 3)]), c['hair'], hb, 5, .4); [ST(n.limb([q(*a), q(*b_)], (.6, .5) if s < 3 else (.5, .08)), c['hair'], 5 if s < 3 else 4) for a, b_ in (((-6, 11), (-2.6, 13.6)), ((-1.4, 14), (2, 14.4)), ((3.4, 14), (6, 12.6)), ((-6.4, 0), (-5.8, -6)))]
        n.cel(n.mask([cr([q(-7, 15), q(-8.4, 20), q(-5, 24.4), q(.6, 24), q(2.4, 19.4), q(0, 15)], 3)]), c['hair'], hb, 3); n.cel(n.limb([q(-6.6, 16), q(.4, 16.4)], (1.5, 1.5)), 'h_red', 4, 1.5); [n.cel(n.limb([q(-6, 17), q(-10 - 3 * w, 20 + e_), q(-14 - 5 * w, 18 + 3 * e_)], (.8, 1.2, 1.)), 'h_red', 4, 1) for e_ in (-1, 1.4)]
        k = q(5.6, 6.2); o = max(1, round(s)); s < 3 and n.dot(k, o, 2 * o, 'h_gold', 6, .9, dy=-o)
        if s >= 3: k = q(4.6, 7.); [ST(n.mask([cr([k + np.array(a) * z for a in ((0, 2.2), (.9, .7), (1.1, -.5), (0, -1.4), (-1.1, -.5), (-.6, .7))], 4)]), 'h_gold', v, .5 + .06 * v) for z, v in ((1., 3), (.78, 5), (.42, 7))]
    if who == 'seris':
        n.cel(n.mask([cr([q(9.8, 8), q(7, 3.4), q(4.6, 7), q(1, 4.6), q(-2, 7), q(-4, 1), q(-5, -8), q(-8, -13 - w), q(-9.6, -5), q(-10.4, 4), q(-8, 12), q(4, 14)], 3)]), c['hair'], hb, 4, .4)
        cw = 5 * np.sin(t * 3.1) - 3 * w; n.cel(n.mask([cr([q(-10.6, 9), q(-8.6, 18), q(-7.4, 26), q(-9, 33), q(-15 + cw * .3, 36), q(-22 + cw * .6, 33 - .3 * cw), q(-17, 40), q(-7, 41.6), q(1, 34), q(6, 24), q(10, 11)], 4)]), 'h_plum', 4, 6, .45, -.25)
        [ST(n.limb([q(*a), q(*b_), q(*c_)], (.4, .9, .4)), 'h_plum', 2) for a, b_, c_ in (((-6, 27), (0, 29), (3, 27)), ((-8, 34), (-5, 36), (-1, 35.6)), ((-9.6, 17), (-3, 20), (2, 19)))]
        n.cel(n.mask([cr([q(-10.8, 10), q(0, 13), q(10.4, 10.6), q(9.4, 15.6), q(0, 17.6), q(-9.8, 15)], 4)]), 'h_red', 4, 2.5); n.cel(n.mask([cr([q(3, 12), q(7.6, 11.6), q(7.6, 16.6), q(3, 17)], 2)]), 'h_gold', 5, 1.5)
        br = n.mask([cr([q(-25, 3 - 2 * w), q(-16, 9.6), q(-4, 13), q(8, 12.6), q(18, 9.6), q(25, 5.6 + w), q(17, 5.4), q(8, 7.4), q(0, 7.6), q(-9, 5), q(-17, 1.6)], 4)]); n.cel(br, 'h_plum', 5, 3.5, .5, -.1); X = np.sin(L.xx * 1.7 + int(t * 8) * 2.) > .1; e_ = br & ~sh(br, 0, -1) & (np.sin(L.xx * .33) > -.1); ST(e_, 'h_copper', 5, .6); ST(e_ & X, 'h_gold', 6, .9)
        k = q(-22 + cw * .6, 33 - .3 * cw); ST(n.limb([k, k - (0, 5)], (.4, .4)), 'h_gold', 4); n.cel(n.mask([cr([k + a for a in ((0, -3.4), (2.6, -8), (0, -11), (-2.6, -8))], 3)]), 'h_gold', 6, 1.5, glow_=.8)   # one ember, hung on the tip: her first spell
    if who == 'voss':   # a hood with the ears of a fox, and two stag feathers
        n.cel(n.mask([cr([q(9.4, 8), q(6, 5), q(3, 7.6), q(-.6, 4), q(-3, 5.6), q(-4.6, -3), q(-6, 2), q(-5, 10), q(4, 12)], 3)]), c['hair'], 3, 3)
        for a, z in ((-9, 1.), (4.6, .86)): n.cel(n.mask([[q(a - 4.4, 12), q(a - 4.4 * z - .8 * w, 24.6 * z + 2.4 * (1 - z)), q(a + 5, 15)]]), 'h_leaf', 4, 3); ST(n.mask([[q(a - 2.6, 13.6), q(a - 3.4 * z - .8 * w, 21 * z + 2), q(a + 2.2, 15)]]), 'h_brown', 4)
        k = n.mask([cr([q(11.4, 8), q(10.4, 14), q(3, 18), q(-6, 17), q(-13.4, 10), q(-15.4 - 1.4 * w, 0), q(-12.6, -11), q(-5, -13.6), q(-5.6, -6), q(-6.6, 2), q(-4, 8.4), q(2, 11), q(8, 10)], 4)]); n.cel(k, 'h_leaf', 4, 5, .42, -.3); ST(k & grow(L.m == MATS['h_nut']), "h_brown", 5); [ST(n.limb([q(*a), q(*b_)], (.4, .7)), 'h_leaf', 2) for a, b_ in (((-3, 15), (-9, 6)), ((-9, 4), (-10, -6)))]
        for a, l_ in ((0, 15), (-3, 11)): g = q(-10, 6 + a); u = A(158 - 8 * w + 4 * np.sin(t * 4 + a) + a * 3) * (1, 1); n.cel(n.limb([g, g + u * l_ * .6, g + u * l_], (.9, 2.6, .4)), 'h_white' if a == 0 else 'h_red', 5, 2)
    if who == 'mirelle':
        n.cel(n.mask([cr([q(9.6, 7), q(6.4, 6.6), q(3, 9), q(-1.6, 5), q(-4, -2), q(-4.6, -8), q(-7, -4), q(-6.6, 6), q(-2, 12), q(7, 12)], 3)]), c['hair'], 4, 3, .4)
        k = n.mask([cr([q(11, 7), q(9.4, 13), q(3, 17), q(-5, 17), q(-12, 11.6), q(-14.4, 1), q(-15 - 1.6 * w, -11), q(-7, -13), q(-5.6, -8), q(-6.6, 0), q(-5.6, 7), q(-1, 11), q(5, 11.4)], 4)]); n.cel(k, 'h_white', 5, 6, .42, -.3); ST(k & sh(~k, -r1 * d, -r1) & n.mask([cr([q(12, 6), q(4, 13.4), q(-4, 12), q(-8.4, 4), q(-7.6, -14), q(-3, -14), q(-3, 8)], 3)]), 'h_blue', 4)
        g = q(3.4, 14.4); n.cel(n.mask([], [(g, 3.3)]) & ~n.mask([], [(g + (.6, 1.9), 2.7)]), 'h_gold', 6, 1.5, glow_=.6)   # a moon on her brow
    if 'top' in c: c['top'](n, q, t, w)
    hd_ = fc & (L.m == MATS['h_skin']); ST(hd_ & sh(~hd_ & (L.m > 0) & n.mask([[q(-9, 0), q(12, 0), q(12, 20), q(-9, 20)]]), 0, max(1, round(1.7 * s))) & (L.s > 5 / 8 * li) & (L.e == 0), 'h_skin', 4)   # the shadow his hair throws on the brow
    keep = L.m.copy(), L.s.copy(), L.e.copy(); headm = n.mask([], [(q(0, 2), 15)])
    # ---- what they hold, the near arm over it
    e, h = _bend(T - sd * 7.5 * W_ - up * 1.5, p['nh'], 17, 17, -1); v = A(p['ang'])
    if callable(p['prop']): p['prop'](n, h, v)
    if p['prop'] == 'broom':   # his broom, one paper seal for every star still asleep
        m = np.array((-v[1], v[0])); z = h + v * 32; n.cel(n.limb([h - v * 27, z], (1.8, 1.9)), 'h_brown', 5, 1); f = n.mask([[z - m * 2.6, z + v * 8 - m * 6.4, z + v * 22 - m * 10.4 - (2 * w, 0), z + v * 20 - m * 6, z + v * 23.4 - m * 3, z + v * 21 + m * .6, z + v * 23.4 + m * 4, z + v * 20 + m * 7, z + v * 22 + m * 10.4 - (2 * w, 0), z + v * 8 + m * 6.4, z + m * 2.6]]); n.cel(f, 'h_blond', 4, 4); [ST(n.limb([z + v * 6 + m * i * 1.4, z + v * 20 + m * i * 2.8 - (1.6 * w, 0)], (.4, .5)) & f, 'h_blond', 2) for i in (-2.4, -.8, .8, 2.4)]
        [n.cel(n.limb([z - m * (2.8 + .3 * a) + v * a, z + m * (2.8 + .3 * a) + v * a], (1.3, 1.3)), 'h_red', 4, 1) for a in (1.5, 5.5)]
        for i in range(p.get('seals', 0)): o = h + v * (8 + 3.3 * i); g = np.array((-.5 * w + .22 * np.sin(i * 1.7 + t * 4), -1.)); k = n.limb([o, o + g * 7.6], (1.7, 1.7)); n.cel(k, 'h_white', 6 - i % 2, 1); ST(n.limb([o + g * 2.4, o + g * 5.4], (.5, .5)), 'h_red', 4)
    e, h, u = arm(p['nh'], -7.5 * W_, 0)
    if cape_ is not None and e[1] < T[1] + 2: k = cape_ & n.limb([T - sd * 7.5 * W_, e], (8.6, 8.)); k |= edge(k) & cape_; [np.copyto(a_, b_, where=k) for a_, b_ in zip((L.m, L.s, L.e), keep)]; ST(edge(cape_) & n.limb([T - sd * 7.5 * W_, e], (9, 9)) & ~cape_ & (L.m > 0) & ~headm, 'ink', 3)   # the arm comes out from under the cape
    fist(h, u, 0)
    a0 = T - sd * 7.5 * W_
    if who == 'aldric': n.cel(n.mask([cr([a0 + sd * 6 + up * 4, a0 + up * 9, a0 - sd * 9 + up * 6, a0 - sd * 11.6 - up * 3, a0 - sd * 8 - up * 8, a0 + sd * 1 - up * 6.4, a0 + sd * 7 - up * 3], 4)]), 'h_gold', 5, 5, .4, -.2); ST(n.limb([a0 - sd * 9 - up * 6.4, a0 + sd * 1 - up * 5., a0 + sd * 6.6 - up * 2], (.9,) * 3), 'h_red', 4); n.cel(n.mask([], [(a0 - sd * 1.6 + up * 1.8, 2.5)]), 'h_red', 5, 1.5)
    if who == 'kaen': n.cel(n.mask([cr([T - sd * 9 + up * 3, nk - sd * 7 + up * 3.4, nk + sd * 2 + up * .4, nk + sd * 8 + up * 1.4, T + sd * 9.6 + up * 0, T + sd * 3 - up * 4.4, T - sd * 6 - up * 3], 4)]), 'h_red', 4, 3.5, .4, -.2); ST(n.limb([T - sd * 6 + up * 2, T + sd * 1 - up * .6, T + sd * 7 + up * 1], (.4, .7, .4)), 'h_red', 2)
    if 'pad' in c: c['pad'](n, a0, sd, up, e, h, u)
    if p.get('cuff'): z = h - u * 5; n.cel(n.limb([z + (0, 5), z - (0, 5)], (1.9, 1.9)), 'h_steel', 5, 1.5); [n.cel(n.limb([lay_(z + (-1.2 * w * i, -4 - 3.2 * i)), lay_(z + (-1.2 * w * i - .3, -5.4 - 3.2 * i))], (1.2, 1.2)), 'h_steel', 5 - i % 2, 1) for i in range(1, 5)]   # the broken chain of a thousand years
    k = L.m > 0; o = edge(k) if s < 3.2 else rim_(k, 2); L.put(o, 'ink', .3)
    return n.at(h + v * 50), n.at(h), n.at(h + v * 8)
if __name__ == '__main__':
    import party as Y
    bg = np.full((H, W, 3), (198, 200, 206), np.uint8); rows = []
    for r_, mk in enumerate((lambda i, w_: P(nh=(16, 52), fh=(-2, 38), wind=.12), lambda i, w_: P(nh=(24, 58), fh=(4, 44), wind=.9, hip=(2, 41), lean=12, nf=(-17, 0), ff=(16, 0), mood=('angry', 'shout', 'shout', 'aim', 'fear')[i]))):
        im = bg.copy(); CLOCK[0] = .4 + r_
        for i, w_ in enumerate(Y.KIT):
            L = Layer(); hero(L, 48 + i * 94, 252, 1.5 if len(sys.argv) < 3 else float(sys.argv[2]), w_, dict(mk(i, w_), ang=dict(aldric=62, voss=90, kaen=90).get(w_, 86), **({**Y.KIT[w_], **(dict(behind=Y.cape('jean')) if w_ == 'kaen' and r_ else {})})))
            q = seen(L); im[q] = compose([(L, 0, 0, 1.)])[q]
        rows.append(im)
    im = bg.copy()
    for a in (dict(who='aldric', x=-120, lid=.5, mouth=3, brow=-.1), dict(who='kaen', x=120, lid=.55, mouth=0, power=.6)): L = closeup(**a); q = seen(L) & ((XX < 240) if a['x'] < 0 else (XX >= 240)); im[q] = compose([(L, 0, 0, 1.)])[q]
    rows.append(im)
    Image.fromarray(up(np.vstack(rows), 3)).save(sys.argv[1])
