import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# glass: the small handprint on OUR side of the pane, his face behind it (first picture of the video). one / shut / three: a voice counts, and the tall one comes nearer.
from contextlib import contextmanager
from functools import lru_cache
import face as F, glass as g1, box as B
import wren
from wren import S, BROW, crv, grow, step, lock, strand, shape
from face import got, go, bump, P_, E_, D_, lid, mood, breath, flick
# shares of T
THUMB, PALM, BLINK = .30, .42, .50       # glass: his eyes go from the fingers of the print to its palm / they are there / he blinks
YOUR, BACK = .72, (.735, .83)            # glass: the word "your", his eyes jump to us / he draws back
PRESS = .30                              # shut: he presses his eyes together harder
LEAN = (-.25, 1.10)                      # three: it bends further over the box all through the shot

# ---------------------------------------------------------------- the pane between him and us
PX, PY, PH = 194, 234, 112               # the print: middle and size
RX, RY = 253, 350                        # the bars nearest to us: left edge of the upright one, top edge of the cross bar
@lru_cache(None)
def _print():   # Part 1's print, seen from the other side of the glass: so its thumb is on the left. -> how much grease 0..1, and how free of reflections the glass must be round it
    keep = g1.PX, g1.PY, g1.PH
    try: g1.PX, g1.PY, g1.PH = W - 1 - PX, PY, PH; p = g1._print()[:H, ::-1]
    finally: g1.PX, g1.PY, g1.PH = keep
    p = .45 * p + .55 * np.minimum(np.maximum(p, sh(p, 0, 1)), np.maximum(p, sh(p, 0, -1)))   # so near, the fine lines of the skin are only just there
    return p, np.clip(np.hypot((XX - PX) / 62, (YY - PY) / 70) * 2.2 - 1.9, 0, 1)
@lru_cache(None)
def _bars():   # old red iron right before our eyes: warm on the edges the lamp reaches, cold where the night does
    L = Layer(); sp = L.m.shape; v, h = L.rect(RX, -PAD, 60, 560), L.rect(-PAD, RY, 330, 19); k = v | h; b, st = blobs(sp, 51, 20, 2), streaks(sp, 52, 4, 15); L.put(k, 'red', S(4)); step(L, k & (b > .70), 1); step(L, k & ((b < -.7) | (st < -.9)), -1)
    for a, n in ((0, 7), (1, 6), (2, 5)): L.s[L.rect(RX + a, -PAD, 1, 560) & k] = S(n); L.s[L.rect(-PAD, RY + a, RX + PAD + a, 1)] = S(n)
    for a, n in ((13, 3), (15, 2)): L.s[L.rect(-PAD, RY + a, RX + PAD, 19 - a) & h] = S(n)
    L.s[L.rect(RX + 12, -PAD, 40, 560)] -= 1 / 8; L.put(L.rect(-PAD, RY + 18, RX + PAD, 1) | L.rect(RX - 1, -PAD, 1, RY + PAD) | L.rect(RX - 1, RY + 19, 1, 200), 'void', S(3))
    q = k & (blobs(sp, 53, 13, 2) > .72); L.m[q] = MATS['wood2']; step(L, q, -1); L.add(sh(q, 0, 1) & ~q & k, .14); c = L.ell(RX + 9, RY + 9, 4, 4); L.put(grow(c) & ~c, 'red', S(2)); L.put(c, 'metal', S(4)); L.put(L.rect(RX + 6, RY + 9, 6, 1), 'void', S(2)); return L
@lru_cache(None)
def _streaks():   # light lying across the pane: thin slanting strokes, wider than the screen
    x = np.arange(W + 60)[None] + (np.arange(H)[:, None]) * .5; o = np.zeros((H, W + 60), np.float32); n = blobs(o.shape, 9, 16, 2)
    for a, w in ((62, 9), (76, 3), (330, 12), (348, 3), (470, 5)): o[np.abs(x - a) < w / 2] = 1
    return o * (n > -.3)
def pane(img, t):   # what the fog and the trees behind us do on the glass; nothing of it near the print
    p, free = _print(); o = B.drift(img, t * 2 + 3, B.MIST, .22, -40, 560, 5, (14, 9)); x = int(20 + 7 * t); o = B.mix(o, (150, 186, 196), _streaks()[:, x:x + W] * .20)
    return np.clip(img + (o.astype(np.float32) - img) * free[..., None], 0, 255)
def glass(t, T):   # we stand outside. It is on our side
    u = t / T; Z = (1.16, -48, -72); fl = flick(t); us = go(u, YOUR, YOUR + .025); wide = go(u, YOUR + .005, YOUR + .06); back = go(u, *BACK) + .22 * bump(u, BACK[1] - .03, BACK[1] + .10)
    see = go(u, -.10, .06); down = go(u, THUMB, PALM); q = lambda v: round(v * 1.16) / 1.16
    dx = q((8.5 * see - 1.5 * down + .8 * bump(u, .10, .20)) * (1 - us)); dy = q((3 * see + 2 * down) * (1 - us)); up = 12 + bump(u, .04, .28) + 3 * wide
    lean, nod = round(2 * go(u, 0, .4) - 5 * back), round(1.4 * go(u, .05, .45) - 3.4 * back); br = breath(t + .5, 2.3); C = lambda n: (D_(Z, 104, 120, n), round(-2 * back), br, li)
    li = got('li', lambda: 1 - .50 * B.hard(np.clip(np.maximum((np.hypot((XX - 98) / 1.1, YY - 120) - 78) / 90, 1.5 - np.hypot((XX - 204) / 50, (YY - 240) / 66)), 0, 1), 6)) * fl; H_ = lambda L: (L, lean, nod, li)
    P = F.box_(t, (-30, 40, 214, 290), (-60, 70, 186, 318, 450), 1, round(1 - 3 * u))
    P += [C('f_back'), H_(P_(*Z, 'f_head')), H_(E_(*Z, 'f_eyes', lid(up, blink(t, T)), dx, dy, round(.96 - .14 * wide, 2))), H_(E_(*Z, 'f_brows', mood(.4 * see + .6 * wide))), H_(P_(*Z, 'f_mouth', 'calm')), H_(P_(*Z, 'f_hat')), C('f_body'), (D_(Z, 104, 120, 'phone_arm'), lean, nod, li)]
    img = F.motes(F.cord(compose(P), 84 * 1.16 - 48 + lean, 262 * 1.16 - 72 + nod, t, 44), t); img = pane(img, t); p, _ = _print(); img += (np.array((236, 244, 232)) - img) * np.clip(p * 1.1, 0, .93)[..., None]
    return B.lay(np.clip(img, 0, 255).astype(np.uint8), got('bars', lambda: B.flat((_bars(), 0, 0, 1))))
def blink(t, T): return F.blink(t - BLINK * T)

# ---------------------------------------------------------------- the tall one
def skull(L, x, y, n, deg):   # a long head n high with its middle at (x, y); deg = how far the crown tips to the left
    c, q = np.cos(np.radians(deg)), np.sin(np.radians(deg)); return L.poly(crv([(x + (u * c + v * q) * n, y + (v * c - u * q) * n) for u, v in ((0, -.5), (.15, -.42), (.205, -.2), (.18, .1), (.11, .36), (0, .5), (-.11, .36), (-.18, .1), (-.205, -.2), (-.15, -.42))]))
def limb(L, p, w): k = L.line(p, w); [np.logical_or(k, L.ell(*q, w / 2, w / 2), out=k) for q in p[1:-1]]; x, y = p[-1]; return k | L.ell(x, y, w * .6, w * .9) | L.line([(x, y), (x - w * .3, y + w * 2.2)], max(1, w // 2))
def upright(L, x, foot, h):   # a black coat, a long neck, a long head, thin arms down to its knees
    half = ((.012, .84), (.016, .775), (.034, .755), (.054, .735), (.058, .70), (.050, .60), (.052, .30), (.070, .05), (.074, 0)); k = L.poly([(x + u * h, foot - v * h) for u, v in half] + [(x - u * h, foot - v * h) for u, v in half[::-1]]) | skull(L, x, foot - .91 * h, .18 * h, 0)
    for e in (-1, 1): k |= limb(L, [(x + e * .046 * h, foot - .72 * h), (x + e * .076 * h, foot - .52 * h), (x + e * .072 * h, foot - .36 * h)], max(2, round(.022 * h)))
    return k
# three: back and coat | neck | near arm, its hand on the roof | far arm | middle of the head and how far it is tipped; at LEAN[0] and at LEAN[1]
FROM = ((224, 390), (217, 320), (212, 250), (213, 180), (208, 122), (197, 90), (181, 75), (166, 77), (157, 94), (162, 136), (171, 200), (171, 320), (168, 390)), ((174, 88), (158, 82), (144, 86), (132, 95)), ((166, 90), (147, 124), (156, 157)), ((203, 98), (223, 164), (221, 238)), (121, 95, 24)
TO = ((224, 390), (217, 320), (213, 250), (215, 186), (207, 131), (193, 99), (175, 84), (159, 88), (150, 106), (159, 144), (171, 206), (171, 320), (168, 390)), ((168, 98), (150, 94), (135, 101), (123, 113)), ((159, 100), (143, 131), (156, 157)), ((200, 106), (222, 170), (220, 244)), (112, 117, 44)
def bent(L, q):   # the same one, as near as the box, bowed over it
    back_, neck, arm, far, (x, y, a) = (np.add(p, np.subtract(o, p) * q) for p, o in zip(FROM, TO)); P = lambda p: [tuple(v) for v in p]
    return (L.poly(crv(P(back_))) & (L.yy < 345)) | np.logical_or.reduce([L.ell(*p, 5.6, 5.6) for p in crv(P(neck), False)]) | limb(L, P(arm), 8) | limb(L, P(far), 8) | skull(L, x, y, 60, a)
@lru_cache(None)
def _cloth(): return streaks(Layer().m.shape, 8, 4, 16, axis=0, keep=.5)
@lru_cache(None)
def _grass(x, y): L = Layer(); tufts(L, x - 24, x + 26, y + 3, 'grass', 4, 4, 13, .34, 1); return L
def thing(foot, draw, *a):   # -> (picture, mask), with a thin cold edge
    L = Layer(); k = draw(L, *a); L.put(k, 'near', .10 + .05 * _cloth()); L.put(k & (~sh(k, -1, 0) | ~sh(k, 0, 1)), 'fog1', S(6)); return B.flat((L, 0, 0, 1), (_grass(*foot), 0, 0, 1))
def _light(img, x, y, rx, ry, a): return B.mix(img, (118, 150, 166), B.hard(np.clip(1.25 - np.hypot((XX - x) / rx, (YY - y) / ry) + .18 * blobs((H, W), 77, 50, 3), 0, 1), 8) * a)   # the fog is light behind it
@lru_cache(None)
def _back(far): return _light(B.b_back(), *((206, 196, 62, 120, .66) if far else (160, 150, 130, 150, .66)))
@lru_cache(None)
def _trunk(sd):   # the two big trunks we look out between, without the boughs that would hang before it
    L = Layer(); x, y, w, a = ((-4, 446, 46, [(20, 24, 70)]), (268, 470, 58, [(8, 158, 74)]))[sd]; B.bare(L, x, y, w, 'near', 71 + sd, .30, a, 1 - 2 * sd); O = B.b_front(sd); k = (O.m > 0) & (O.yy > 330)
    L.m[k], L.s[k] = O.m[k], O.s[k]; return B.flat((L, 0, 0, .95 + lamp(B.BX, B.BF - 90, 210, .5)))
@contextmanager
def swapped(**k):   # Part 1's wide picture with some of its layers changed
    keep = {n: getattr(B, n) for n in k}
    try: [setattr(B, n, v) for n, v in k.items()]; yield
    finally: [setattr(B, n, v) for n, v in keep.items()]
IT = .45   # count, share of T: it is there
def wide(t, T, far, pic):
    back, glow = _back(far), B.glow
    def dark(img, *a): o = glow(img, *a); return np.where(pic[1][..., None], (img * .7 + o * .3).astype(np.uint8), o)   # the lamp hardly reaches its coat
    with swapped(b_back=lambda: back, b_thing=lambda: pic, b_trunk=_trunk, _bank=lambda u: (0, 0, 1, 1, 0.), glow=dark): return B.box(t, T, True)
def count(t, T):   # the promise: nobody there, and on IT a small dark stroke far down the road, the first of its steps towards the box
    a = go(t / T, IT, IT + .10); new = lambda: wide(t, T, True, got('dot', lambda: thing((214, 520), upright, 214, 264, 84))); old = lambda: wide(t, T, True, got('none', lambda: thing((214, 520), lambda L: np.zeros(L.m.shape, bool))))
    return old() if a <= 0 else new() if a >= 1 else B.mix(old(), new(), np.full((H, W), a))
def one(t, T): return wide(t, T, True, got('far', lambda: thing((207, 290), upright, 207, 292, 158)))
@lru_cache(64)
def _over(n): return thing((200, 346), bent, n / 24)
def three(t, T): return wide(t, T, False, _over(round(24 * go(t / T, *LEAN))))

# ---------------------------------------------------------------- shut
BROW.setdefault('squeeze', ((12, 5), (12, 5)))
def _tight():   # eyes pressed together: thick short lids that slant to the nose, folds at both corners, cheeks pushed up
    L = wren.Layer(); y = wren.EY
    for sd in (-1, 1):
        x = wren.CX + sd * 34; P = lambda u, v: (x + sd * u, y + v); L.put(shape(L, [P(-17, 6), P(-12, -10), P(0, -14), P(13, -11), P(19, 0), P(12, 12), P(0, 15), P(-11, 14)]), 'skin', S(5 if sd < 0 else 6))
        L.put(shape(L, [P(-15, 6), P(-11, -9), P(0, -8), P(11, -2), P(17, 1), P(2, 4)]), 'skin', S(4 if sd < 0 else 5)); L.put(shape(L, [P(-11, 13), P(0, 10), P(12, 7), P(10, 13), P(0, 16)]), 'skin', S(6 if sd < 0 else 7))
        L.put(lock(L, [P(-15, 10), P(-6, 8), P(6, 5), P(18, 1)], 5, .3, .7), 'void', S(2))
        for p in ([P(-13, 1), P(-5, -1), P(6, -4)], [P(-10, 17), P(0, 19), P(11, 16)]): L.put(strand(L, p), 'skin', S(3))
        for p in ([P(20, -3), P(25, -7)], [P(21, 2), P(27, 2)], [P(19, 7), P(24, 11)], [P(-17, 5), P(-22, 2)], [P(-17, 11), P(-23, 13)], [P(-28, -22), P(-30, -12)]): L.put(L.line(p, 1), 'skin', S(3))
    return L
def shut(t, T):   # he does not want to know. It stands behind him, far off
    u = t / T; Z = (1.1, -50, -8); fl = flick(t); p = go(u, PRESS - .12, PRESS + .08); br = breath(t, 4.); nod = round(1 + 2 * p); C = lambda n: (D_(Z, 95, 160, n), 0, br - round(2 * p), fl); H_ = lambda n, *a: ((E_ if n == 'f_brows' else P_)(*Z, n, *a), 0, nod, fl)
    G = F.box_(t, (-46, 16, 194, 262), (-60, 40, 206, 330, 450), 3, round(1 - 2 * u)); L = got('small', lambda: _small())
    P = G[:2] + [(L, 0, 0, 1)] + G[2:] + [C('f_back'), H_('f_head'), (E_(*Z, _tight), 0, nod, fl), H_('f_brows', 'squeeze'), H_('f_mouth', 'uneasy'), H_('f_hat'), C('f_body'), (D_(Z, 95, 160, 'phone_arm'), 0, nod, fl)]
    return F.motes(F.cord(compose(P), 84 * 1.1 - 50, 262 * 1.1 - 8 + nod, t, 30), t, 6)
def _small():
    L = Layer(); f = np.clip(1.1 - np.hypot((L.xx - 234) / 62, (L.yy - 130) / 100), 0, 1); L.put(f > 0, 'fog1', .16 + .56 * f); k = upright(L, 232, 209, 134); L.put(k, 'near', S(1)); L.put(k & (~sh(k, -1, 0) | ~sh(k, 0, 1)), 'fog1', S(6)); return L

if __name__ == '__main__':   # python3 print.py [folder]: contact sheets, first frame as on a phone, time, shape and type
    import time; from engine.short import caption, mark; O = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/087405508710/scratchpad/p5/print'; os.makedirs(O, exist_ok=True)
    y, x = np.where(_print()[0] > 0); print('print: x', x.min(), x.max(), 'y', y.min(), y.max()); assert y.min() > 170 and y.max() < 294 and x.max() < RX - 10   # under his eyes, above the caption, inside its pane
    for f, T in ((glass, 3.6), (one, 1.2), (shut, 1.2), (three, 1.3)):
        n = f.__name__; f(0, T); fr = [f(t, T) for t in (0, .25 * T, .5 * T, .75 * T, T - 1 / FPS)]; c = []; a = []
        for i in range(round(T * FPS)): b = time.time(); a.append(f(i / FPS, T)); c.append(time.time() - b)
        for q in (.8 * T, 1.25 * T):
            for t in (0, q / 2, q - 1 / FPS): i = f(t, q); assert i.shape == (H, W, 3) and i.dtype == np.uint8 and np.array_equal(i, f(t, q))
        assert all((p != q).any() for p, q in zip(a, a[3:])), n   # something always moves
        y = 356 if n in ('one', 'three') else 300; w = [("IT'S", 0), ('ON', 0), ('YOUR', 0)]; cap = caption(mark(fr[3], y + 22), 1, [(0, 9, dict(who='hor'), w)], y)
        print(n, 'frame mean %.3f max %.3f' % (np.mean(c), max(c))); save(np.hstack(fr), f'{O}/{n}.png', 1); save(cap, f'{O}/{n}_cap.png', 2); Image.fromarray(up(fr[0], 4)).resize((360, 640), Image.LANCZOS).save(f'{O}/{n}_360.png')
