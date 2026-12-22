# The bench at the stop, close from above: every tally mark is somebody who waited alone. Wren's hand slides along them to the last one, which still smokes.
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('..', '../cast', '../01_never_wait_alone')]
import numpy as np
from engine.px import *
import wren
S = wren.S; TR = 150; WW = W + TR          # how far the camera drifts along the bench, width of the painted bench
FX, FY = 184 + TR, 158                     # middle of the last mark, on the bench
ROWS = ((50, 60), (112, 92), (206, 82), (290, 86))   # planks (top, height); captions sit on the last one: worn smooth, hardly a mark on it
LETTERS = dict(A=[[(0, 1), (.5, 0), (1, 1)], [(.2, .65), (.8, .65)]], K=[[(0, 0), (0, 1)], [(.9, 0), (0, .55), (1, 1)]], E=[[(.9, 0), (0, 0), (0, 1), (1, 1)], [(0, .5), (.7, .5)]], M=[[(0, 1), (.05, 0), (.5, .6), (.95, 0), (1, 1)]],
               J=[[(.2, 0), (1, 0)], [(.7, 0), (.7, .8), (.35, 1), (0, .75)]], T=[[(0, 0), (1, 0)], [(.5, 0), (.5, 1)]], R=[[(0, 1), (0, 0), (.8, .1), (.8, .45), (0, .55), (1, 1)]])

def carve(L, k, new):   # cut a mask into the wood: dark groove, the wall that faces the lamp (lower left) lit. new 0 = worn away, 1 = cut last week
    lip = (sh(k, -1, 1) | sh(k, 0, 1)) & ~k; top = (sh(k, 1, -1)) & ~k
    wren.step(L, lip, 1 + round(1.4 * new)); wren.step(L, top, -1 if new > .3 else 0); wren.step(L, k, -1.6 - 1.4 * new)
    if new > .55: j = lip & (((L.xx + 2 * L.yy).astype(int) % 7) < 4); L.m[j] = MATS['wood']   # raw wood shows in the young ones
def tally(L, x, y, h, n, new, seed):   # n scratches; the fifth crosses the other four
    r = np.random.default_rng(seed); g = h * r.uniform(.21, .27); lean = r.uniform(-.16, .10) * h; w = (2.2 if h < 30 else 3.0) + .8 * new
    for i in range(min(n, 4)):
        a, b = x + i * g + r.normal(0, .8), y + r.normal(0, 1.6); q = [(a - lean / 2, b), (a + r.normal(0, .9), b + h * .5), (a + lean / 2, b + h + r.normal(0, 2))]
        k = wren.lock(L, q[::r.choice([-1, 1])], w, .2, .55); carve(L, k, new)
        if new > .5 and r.random() < .6: L.add(L.line([q[2], (q[2][0] + 1, q[2][1] + r.integers(2, 5))], 1), -.18)   # the point slipped
    if n > 4: carve(L, wren.lock(L, [(x - g * .8, y + h * r.uniform(.6, .85)), (x + 1.5 * g, y + h * .52), (x + 3.9 * g, y + h * r.uniform(.12, .35))], w, .2, .6), new)
    return 4 * g
def initial(L, x, y, h, c, new):
    k = np.zeros(L.m.shape, bool)
    for p in LETTERS[c]: k |= L.line([(x + a * h * .62, y + b * h) for a, b in p], 2 if h > 11 else 1)
    carve(L, k, new)
def grain(shape, seed, knots):   # growth rings cut lengthwise: contour lines of a stretched height field, bending round the knots
    r = np.random.default_rng(seed); h, w = shape
    f = np.array(Image.fromarray(r.random((h // 13 + 3, w // 90 + 3)).astype(np.float32)).resize((w, h), Image.BICUBIC)) * 5
    yy, xx = np.mgrid[0:h, 0:w]
    for x, y, a in knots: f += a * np.exp(-np.hypot((xx - x - PAD) / 2.6, yy - y - PAD) / 8)
    return f + (yy * .11)

@cached
def bench():   # seat from above: back rest in the dark, four planks, front edge
    L = Layer(w=WW); r = np.random.default_rng(12); all_ = L.rect(-PAD, -PAD, WW + 2 * PAD, H + 2 * PAD); L.put(all_, 'void', S(1))
    st = streaks(L.m.shape, 5, 8, 40, keep=.62); fine = streaks(L.m.shape, 6, 3, 12, keep=.72); wear = blobs(L.m.shape, 7, 46, 2); sp = blobs(L.m.shape, 8, 17, 2)
    k = L.rect(-PAD, -PAD, WW + 2 * PAD, PAD + 24); L.put(k, 'wood2', np.clip(.30 + .06 * st, 0, 1)); L.add(L.rect(-PAD, 22, WW + 60, 2), -.18)     # lowest slat of the back rest
    KN = ((66, 88, 3.2), (300, 74, 2.6), (214, 262, 3.6), (22, 236, 2.4), (150, 352, 3.), (352, 342, 2.4), (394, 186, 2.8), (100, 150, 1.8))
    f = grain(L.m.shape, 9, KN)
    for j, (y, h) in enumerate(ROWS):
        k = L.rect(-PAD, y, WW + 2 * PAD, h); n = 4.35 + .25 * (j == 1) + .15 * (j == 3) + .55 * wear + .45 * st + .3 * fine
        L.put(k, 'wood2', np.clip((n + .5) / 8, 0, 1)); q = f + j * 1.7
        ln_ = (q * 1.5 % 1) < .13; wren.step(L, k & ln_, -.9); wren.step(L, k & sh(ln_, 0, 1) & ~ln_, .45)
        v = k & (sp + .9 * (np.minimum(L.yy - y, y + h - L.yy) < 9) - .9 * (wear > .1) > .62); L.m[v] = MATS['roof']; wren.step(L, v, -.4); wren.step(L, v & ~sh(v, 0, 1), .9); wren.step(L, sh(v, 0, 1) & ~v & k, -.8)     # the shelter's old green paint, left where nobody sat
        for d, a in ((0, 1.3), (1, 1.6), (2, .6)): wren.step(L, L.rect(-PAD, y + d, WW + 60, 1), a)
        for d, a in ((1, -2.6), (2, -1.7), (3, -.8)): wren.step(L, L.rect(-PAD, y + h - d, WW + 60, 1), a)
        for x in range(-PAD, WW + PAD, 7):   # chipped, rounded edges
            if r.random() < .3: a = int(r.integers(3, 11)); wren.step(L, L.rect(x, y, a, 2), -2.2); wren.step(L, L.rect(x, y + 2, a, 1), 1)
            if r.random() < .25: a = int(r.integers(4, 13)); L.put(L.rect(x, y + h - 2, a, 2), 'void', S(2))
        for _ in range(4):   # long drying cracks
            x, c = r.uniform(0, WW - 60), y + r.uniform(.2, .8) * h; p = [(x, c), (x + r.uniform(16, 30), c + r.normal(0, 1.5)), (x + r.uniform(40, 80), c + r.normal(0, 2))]; q = wren.lock(L, p, 2.2, 0, .3); wren.step(L, q, -2.2); wren.step(L, sh(q, 0, 1) & ~q, .8)
    for x, y, a in KN:   # knots
        wren.step(L, L.ell(x, y, 7, 4), -1); wren.step(L, L.ell(x, y, 4.5, 2.6), -1.2); wren.step(L, wren.strand(L, [(x - 5, y + 1), (x, y - 1), (x + 4, y + 1)]), -1.5); wren.step(L, L.rect(x - 4, y + 4, 9, 1), 1)
    for x in (30, 250, 402):   # bolts through every plank, with rust that ran out of them
        for j, (y, h) in enumerate(ROWS):
            c = y + h * .5 + (-14 if j == 1 else 0); q = L.ell(x, c + 1, 6, 5); L.m[q] = MATS['wood']; wren.step(L, q, -1.5)
            for a, n in ((0, 15), (2, 9), (-2, 7)): q = L.rect(x + a, c + 2, 1, n); L.m[q] = MATS['wood']; wren.step(L, q, -.8)
            wren.part(L, L.ell(x, c, 4, 4), 'metal', 4); L.put(L.ell(x + .8, c - .8, 2.6, 2.6), 'metal', S(5)); L.put(L.rect(x + 1, c - 3, 2, 1), 'metal', S(7)); L.put(L.line([(x - 2, c + 1), (x + 2, c - 1)], 1), 'void', S(2))
    k = L.yy > 398; L.put(k, 'road', np.clip(.34 + .05 * st + .10 * sp, 0, 1))   # paving far below, wet
    for x in range(-PAD, WW + PAD, 58): L.put(L.line([(x + 8, 398), (x, H + PAD)], 2), 'road', S(1))
    L.put(L.rect(-PAD, 440, WW + 60, 3), 'road', S(1)); L.put(L.rect(-PAD, 443, WW + 60, 1), 'road', S(4)); foliage(L, [(x, 470 + (x * 7) % 12, 26, 16) for x in range(-10, WW + 20, 31)], 'leaf', 6, base=.30, amp=.2)
    for x, y in ((60, 424), (178, 452), (262, 418), (330, 436), (402, 426)): wren.part(L, L.poly([(x - 7, y + 2), (x - 2, y - 3), (x + 6, y - 2), (x + 9, y + 1), (x + 2, y + 4)]), 'plum', 4); wren.step(L, L.line([(x - 6, y + 2), (x + 7, y)], 1), 1)
    k = L.rect(-PAD, 398, WW + 60, 16); L.add(k, -.14)
    y = 376; k = L.rect(-PAD, y, WW + 60, 24); L.put(k, 'wood2', np.clip((3.0 + .5 * st - (L.yy - y) * .10 + .5) / 8, .06, 1)); wren.step(L, L.rect(-PAD, y, WW + 60, 2), 2.4); L.put(L.rect(-PAD, y + 23, WW + 60, 2), 'void', S(2))   # front edge
    # the marks: hundreds, oldest on the left, row after row; right of the last one the wood is still empty
    seed = 100; let = list('KEAJTMRAEKT')
    for j, (h0, off) in enumerate(((21, 13), (23, 15), (24, 12), (0, 0))):
        if not h0: continue
        y0, ph = ROWS[j]; lines = 2 if ph < 70 else 3
        hh = (ph - 10) / lines - 4
        for i in range(lines):
            x = -PAD + 4 + 9 * (i % 2) + 5 * j; end = (WW + PAD, FX - 40, WW - 60 - 22 * i)[j]
            last = r.uniform(-60, 60)
            while x < end - 14:
                seed += 1; new = np.clip(.05 + .62 * (x / WW) + r.normal(0, .16) + .10 * (j == 1), 0, .8); h = hh * r.uniform(.84, 1.08); n = 5 if r.random() < .84 else int(r.integers(2, 5))
                if any(abs(x + 11 - b) < 17 for b in (30, 250, 402)) and i == 1: x += 9; continue   # nobody scratches over a bolt
                w = tally(L, x, y0 + 5 + i * (hh + 4) + r.normal(0, 1.5), h, n, new, seed); x += w + r.uniform(5, 10)
                if let and x - last > 55 and r.random() < .3 and x < end - 26: initial(L, x, y0 + 8 + i * (hh + 4) + r.uniform(0, 5), 13, let.pop(), new); last = x; x += 15
    for x, n, a in ((36, 5, .1), (92, 5, .05), (208, 4, .12), (268, 5, .2)): seed += 1; tally(L, x, 341 + seed % 4, 22, n, a, seed)     # a few nearly worn away under the captions
    # the last group: two from this autumn, and the new one beside them
    for i, a in enumerate((-22, -11)): carve(L, wren.lock(L, [(FX + a + 1, FY - 24 + 2 * i), (FX + a, FY), (FX + a - 2, FY + 23 - i)], 4.4, .2, .6), .95)
    k = fresh_mask(L); s = wren.grow(wren.grow(k)); wren.step(L, wren.grow(s) & ~s, -.7); wren.step(L, s & ~k, -2); L.put(k, 'void', S(1))
    for a, b, c in ((-7, 24, 2), (5, 27, 3), (9, 18, 2), (-4, 29, 1), (11, 25, 1), (3, 31, 2)): q = L.rect(FX + a, FY + b, c, 1); L.put(q, 'wood', S(6)); wren.step(L, sh(q, 0, 1), -2)   # curls of wood that came out of it
    return L
def fresh_mask(L): return wren.lock(L, [(FX + 2, FY - 26), (FX + .5, FY - 6), (FX - 2, FY + 24)], 5.6, .25, .6)
@cached
def ember():   # the fire that is still in the groove
    L = Layer(w=WW); k = fresh_mask(L); g = blobs(L.m.shape, 31, 6, 2); L.put(k, 'eye', np.clip(S(3) + .16 * g, .2, 1)); i = k & sh(k, 1, 0) & sh(k, -1, 0); L.put(i, 'eye', np.clip(S(4) + .22 * g, .3, 1))
    e = sh(k, -1, 1) & ~k; L.put(e, 'red', S(6)); L.put(sh(k, -2, 2) & ~k & ~e & (g > -.2), 'red', S(5)); L.put(sh(k, 1, 0) & ~k & (g > .1), 'red', S(4)); return L
def smoke(img, x, y, t, a=.8):   # two thin ribbons that curl up out of the scratch and fall apart
    d = np.zeros((H, W), np.float32); u = np.clip((y - YY) / 112, 0, 1)
    for i, (p, w) in enumerate(((0, 1.), (2.1, .7))):
        c = x + (4 - 8 * i) * u + (1 + 15 * u) * np.sin(u * 6.2 - t * 1.5 + p) * u ** .6 + 7 * u * u; r = (1.4 + 9 * u ** 1.3) * w
        d = np.maximum(d, np.clip(1.3 - np.abs(XX - c) / r, 0, 1) * (1 - u) ** 1.1 * (.72 + .28 * np.sin(u * 17 - t * 4 + p)))
    d = np.floor(d * (YY < y) * 4 + BAYER * .8) / 4 * a; return (img + (np.array((176, 170, 160)) - img) * np.clip(d, 0, 1)[..., None]).astype(np.uint8)
_c = {}; YP, XP = np.mgrid[-PAD:H + PAD, -PAD:W + PAD]
def shot_marks(t, T):
    if not _c: _c.update(b=bench(), e=ember(), h=wren.hand_bench())
    p = t / T; e = lambda a, b: wren.ease((p - a) / (b - a)); dx = -round(TR * (.12 * np.clip(p / .84, 0, 1) + .88 * e(0, .84)))
    come, stop, back = e(.10, .34), e(.80, .86), e(.89, .95); lift = round(5 * (1 - e(.28, .38)) + 1.6 * np.sin(np.pi * np.clip((p - .78) / .08, 0, 1)))   # reaches in, lands, rides along, lands again
    hx, hy = round(-168 * (1 - come) + 3 + 5 * stop - 3 * back), round(-5 + 96 * (1 - come) - lift - .5 + .5 * np.sin(t * 2.1) * (p < .74) + back)
    fl = 1 + .02 * np.sin(t * 9) + .012 * np.sin(t * 23); sw = 5 * np.sin(t * 1.1); li = (.68 + lamp(150 + sw, 165, 250, .66, 1.05, 1)) * fl; hand = wren.merge((_c['h'], hx, hy))
    fx = FX + dx; glow = .84 + .11 * np.sin(t * 2.3) + .05 * np.sin(t * 5.7)
    M = hand.m > 0; k = M & ~sh(M, -4, 1) & (hand.m != MATS['void']) & (np.hypot(XP - fx, YP - FY) < 44); hand.m[k] = MATS['red']; hand.s[k] = np.maximum(hand.s[k], S(6))   # its glow on the fingertips
    s = wren.skin_at(_c['h'], hx - 5 - lift, hy + 7 + lift) | wren.skin_at(_c['h'], hx - 3 - lift, hy + 4 + lift); li = li * np.where(s, .52, 1)
    img = compose([(_c['b'], dx, 0, li), (_c['e'], dx, 0, glow), (hand, 0, 0, fl)])
    img = bloom(img, fx, FY, 46, (255, 106, 34), .42 * glow, 5); img = smoke(img, fx, FY + 4, t)
    for i in range(3):   # a spark now and then
        a = (t * .42 + i * .41) % 1; x, y = int(fx + 7 * np.sin(4 * a + 2 * i) + 9 * a), int(FY - 8 - 62 * a)
        if 0 <= x < W: img[y, x] = RAMP[MATS['eye'], 5 - int(4 * a)]
    return wren.motes(img, t, seed=5)

if __name__ == '__main__':
    import time; O = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/087405508710/scratchpad/p2/marks/'; os.makedirs(O, exist_ok=True); T = 4.8
    b = time.time(); shot_marks(0, T); print('build %.1f s' % (time.time() - b))
    for i, t in enumerate((0, T / 2, T - 1 / 30)):
        a = time.time(); im = shot_marks(t, T); a = time.time() - a; assert im.shape == (H, W, 3) and im.dtype == np.uint8 and np.array_equal(im, shot_marks(t, T)); assert a < .15, a; print('frame %.3f s' % a); save(im, f'{O}/marks_{i}.png', 3)
    Image.fromarray(np.hstack([shot_marks(T * (k + .5) / 8, T) for k in range(8)])).save(f'{O}/strip.png')
