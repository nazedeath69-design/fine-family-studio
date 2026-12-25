import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# Wren's face in the phone box: ear (first picture of the video), cup, did, behind. And the red glazing bars with the fog behind him.
import numpy as np, hashlib, wren
from wren import S, part, tone, step, grow, lock, shape, strand, tube, ease, crv
from film_art import art
# all times are shares of T
VOICE, GAZE, HOLD, TELL = .03, .15, .41, .76                  # ear: the voice speaks, eyes widen / eyes go to the receiver / they come back to us / the only blink, while he tells
SLIDE, GLINT = (.16, .36), (.56, .80)                         # cup: the eye slides to the cup / something in the holes catches the light, once
STOP, BROWS, SWALLOW = .30, (.36, .56), (.60, .94)            # did: the eyes stop / brows / swallow
WAVER, CORNER, TURN = .22, (.44, .52), (.70, .80)             # behind: a first small look down / the eyes go to the corner / the head draws back, then begins to turn until the cut
_c = {}
def got(k, fn):
    if k not in _c: _c[k] = fn()
    return _c[k]

# ------------------------------------------------------------------ his locked parts, painted closer
class Close(Layer):   # a surface nearer to him: the same shapes in the same coordinates, z times as big, drawn anew in our one pixel size (never a scaled picture)
    def __init__(s, z, ox, oy): super().__init__(); s.z, s.ox, s.oy = z, ox, oy; s.xx, s.yy = (s.xx - ox) / z, (s.yy - oy) / z
    def poly(s, p): return super().poly([(x * s.z + s.ox, y * s.z + s.oy) for x, y in p])
    def line(s, p, w=1): return super().line([(x * s.z + s.ox, y * s.z + s.oy) for x, y in p], max(1, round(w * s.z * .7)))
def closer(z, ox, oy, name, *a):   # wren.<name>(*a) painted on such a surface
    if z == 1: return lift_(getattr(wren, name)(*a), ox, oy)
    f = name if callable(name) else getattr(wren, name); f = f if callable(name) else getattr(f, '__wrapped__', None) or next(c.cell_contents for c in f.__closure__ if getattr(c.cell_contents, '__name__', '') == name)
    keep = wren.Layer, wren.sh, wren.fur
    def fur_(L, path, w, seed, lit=lambda x, y: 5., ln=7, dens=1.6):
        P = Layer(); P.m, P.s, P.e = L.m, L.s, L.e; keep[2](P, [(x * z + ox, y * z + oy) for x, y in path], w * z, seed, lambda x, y: lit((x - ox) / z, (y - oy) / z), round(ln * z ** .7), dens * z ** .5)
    try:
        wren.Layer = lambda *q: Close(z, ox, oy); wren.fur = fur_
        wren.sh = lambda m, dx, dy: keep[1](m, *[v if abs(v) < 2 else round(v * z) for v in (int(dx), int(dy))])   # contours stay one pixel, shadows grow with him
        L = f(*a)
    finally: wren.Layer, wren.sh, wren.fur = keep
    o = Layer(); o.m, o.s, o.e = L.m, L.s, L.e; return o
def lift_(L, dx, dy):
    if not (dx or dy): return L
    o = Layer(); o.m, o.s, o.e = (sh(q, dx, dy) for q in (L.m, L.s, L.e)); return o

WREN = hashlib.sha1(open(wren.__file__, 'rb').read()).hexdigest()[:10]
@cached
def _kept(ver, z, ox, oy, name, *a): L = closer(z, ox, oy, name, *a); (z < 2 or 'back' not in name) and lit_edge(L, name); return L
def P_(z, ox, oy, name, *a): return got((z, ox, oy, name, a), lambda: _kept(WREN, z, ox, oy, name, *a))                # heavy parts: on disk
def E_(z, ox, oy, name, *a): return got((z, ox, oy, name, a), lambda: closer(z, ox, oy, name, *a))                     # eyes and brows: many states, quick to paint
def lit_edge(L, name):   # the lamp hangs in the roof: a warm line on everything that faces up, thin and thick like wool
    if name not in ('f_hat', 'q_hat', 'f_back', 'q_back', 'phone_arm', 'phone_arm_q'): return
    M = L.m > 0; n = 1 + (blobs(M.shape, 12, 9, 1) > -.2) + (blobs(M.shape, 14, 13, 1) > .35); first = np.cumsum(M, 0) * M     # only the topmost edge of the part
    k = M & (first > 1) & (first <= 1 + n); k &= np.isin(L.m, [MATS[m] for m in ('jean', 'white', 'red', 'sky', 'skin', 'paper')])
    L.put(k, 'glow', np.clip(.34 + .22 * L.s, 0, .62))
    if 'phone' in name: k = L.m == MATS['metal']; L.put(k & (~sh(k, 0, 1) | ~sh(k, 1, 0)) & sh(M, 1, 1), 'metal', S(6))   # black bakelite, so it reads against black hair
def mood(k, a='uneasy', b='terrified'):   # brows between two locked moods, k 0..1 in quarters
    k = round(k * 4) / 4; n = f'{a}>{b}{k}'; wren.BROW.setdefault(n, tuple(tuple(p + (q - p) * k for p, q in zip(*w)) for w in zip(wren.BROW[a], wren.BROW[b]))); return n
def lids(up): n = f'lid{up}'; wren.LID.setdefault(n, (up, 11 + (up > 12))); return n                                    # any opening between half and wide
def blink(q): return float(np.interp(q, (0, .06, .10, .22), (1, 0, 0, 1))) if 0 <= q < .22 else 1.                      # q = seconds since it began -> how far open
def lid(up, open_=1.): u = round(up * open_); return 'shut' if u < 3 else lids(u)
def flick(t): return 1 + .012 * np.sin(t * 5.1) + .008 * np.sin(t * 13)
def bump(u, a, b): return float(np.sin(np.clip((u - a) / (b - a), 0, 1) * np.pi))
def go(u, a, b): return float(ease((u - a) / (b - a)))
def breath(t, r=2.5): return round(.5 + .5 * np.sin(t * r))

# ------------------------------------------------------------------ behind him: the box from inside, empty glass, fog
@cached
def _glass(seed):   # the night behind the panes, no tree, nobody: dark on top, the fog lies low
    L = Layer(); L.put(L.m == 0, 'fog1', np.clip(.04 + .00045 * (L.yy + 24) + .04 * blobs(L.m.shape, seed, 90, 2), 0, 1)); return L
@cached
def _bank(seed, thr, v):   # drifting fog, wider than the screen: long low veils that thin out in dots
    L = Layer(W + 110, H); h, w = L.m.shape; a = blobs((h * 2, w), seed, 150, 3)[::2] - .9 * np.clip((250 - L.yy) / 260, 0, 1) - thr
    n = np.floor(a * 3.2 + np.tile(BAYER[:4, :4], (h // 4 + 1, w // 4 + 1))[:h, :w] * 1.1); L.put(n >= 1, 'fog1', S(v)); L.put(n >= 2, 'fog1', S(v + 1)); return L
def _shine(MULL, TRAN):   # the lamp and old wiping marks on the inside of the panes
    L = Layer(); r = np.random.default_rng(3)
    for i, x in enumerate(MULL[:-1]):
        for y, y1 in zip(TRAN, TRAN[1:]):
            q = L.rect(x + 11, y + 10, MULL[i + 1] - x - 13, y1 - y - 13); a = r.integers(16, 60)
            if r.random() < .45: continue
            for o, w in ((a, 6), (a + 11, 2)): L.put(q & (np.abs(L.xx - x - o - (y1 - L.yy) * .5) < w / 2) & (blobs(L.m.shape, 9, 14, 1) > -.35), 'fog1', S(3))
    return L
def box_(t, MULL, TRAN, seed=1, dx=0, night=1.):   # parts for compose(). MULL = left edges of the upright bars, TRAN = top edges of the cross bars, both on our screen
    F = got((MULL, TRAN), lambda: art('acts_a', '_frame', put=dict(MULL=tuple(x + 105 for x in MULL), TRAN=TRAN))); o = []
    for s_, thr, v, sp in ((5, -.02, 2, 6.), (6, .22, 3, 11.)):
        B = got(('bank', s_), lambda: _bank(s_, thr, v)); x = min(108, int(20 * seed + sp * t)); L = Layer.__new__(Layer); L.m, L.s, L.e = (q[:, x:x + W + 2 * PAD] for q in (B.m, B.s, B.e)); o.append((L, 0, 0, night))
    return [(got(('glass', seed), lambda: _glass(seed)), 0, 0, night), *o, (got(('sh', MULL, TRAN), lambda: _shine(MULL, TRAN)), dx, 0, night), (F, dx, 0, (.60 + got('warm', lambda: lamp(135, -40, 330, .75))) * flick(t))]
def cord(img, x, y, t, to):   # the black cord from the receiver down out of the picture, breathing with him
    x1 = to + 1.5 * np.sin(t * .9); q = np.linspace(0, 1, 20); X = x + (x1 - x) * q ** 1.6 + 7 * np.sin(np.pi * q); Y = y + (H + 6 - y) * q; im = Image.fromarray(img); d = ImageDraw.Draw(im); p = list(zip(X.round(), Y.round())); c = lambda m, n: tuple(int(v) for v in RAMP[MATS[m], n])
    d.line([(a + 1, b) for a, b in p], fill=c('void', 1), width=6); d.line(p, fill=c('metal', 1), width=4); d.line([(a + 1, b) for a, b in p], fill=c('metal', 4), width=1); return np.array(im)
def motes(img, t, seed=4, n=12):   # dust in the lamp light
    for a, b, c, e in np.random.default_rng(seed).random((n, 4)): x, y = int((a * W + 6 * np.sin(t * (.4 + c) + 9 * e) + 4 * t) % W), int((b * 290 - 5 * t * (c + .3)) % 290); img[y, x] = np.minimum(255, img[y, x] * .5 + np.array((120, 96, 58)) * (.6 + .4 * np.sin(t * 1.3 + 7 * e)))
    return img
def D_(Z, cx, cy, name):   # a part of his clothes outside the pool of lamp light: whole ramp steps darker, so the cloth stays clean and the face the brightest thing
    def make():
        return dim_(P_(*Z, name).copy(), cx, cy)
    return got(('dim', Z, cx, cy, name), make)
def dim_(L, cx, cy):
    k = (L.m > 0) & (L.m != MATS['skin']); [step(L, k & (((L.xx - cx) / rx) ** 2 + ((L.yy - cy) / ry) ** 2 > 1), -1) for rx, ry in ((165, 180), (205, 245))]; return L

# ------------------------------------------------------------------ ear
EZ = (1.2, -43, -8)                                                            # his place: left and lower, so the window on screen right is free
@cached
def _pale():   # the fog in the lamp light, lighter round the one who stands in it
    L = Layer(); b = blobs(L.m.shape, 23, 60, 3); d = np.hypot((L.xx - 232) / 105, (L.yy - 110) / 190); L.put(L.m == 0, 'fog1', np.clip(.74 - .40 * d + .07 * b, .06, .80)); return L
def _tall(q):   # outside, close to the glass: long coat, long neck, long head bent down to him. q 0..1 = how far it has leaned
    L = Layer(); x, y, a, r = 233 - 13 * q, 49 + 12 * q, np.radians(15 + 17 * q), 1 + .14 * q; s_, k_ = np.sin(a), np.cos(a); c = lambda *p: crv(list(p), False)
    X, Y = ((L.xx - x) * k_ - (L.yy - y) * s_) / r, ((L.xx - x) * s_ + (L.yy - y) * k_) / r                  # the head's own axes: the crown sinks towards him, the chin stays at the neck
    M = np.abs(X) < np.interp(Y, (-30, -28, -24, -17, -7, 6, 15, 21, 26, 29, 31), (0, 5, 9, 12.2, 13.4, 12.8, 11.8, 10.6, 8.4, 5, 0))                                     # long and narrow, with a jaw
    p = c((x + 10 * s_, y + 10 * k_), (x + 32 * r * s_, y + 32 * r * k_), (242 - q, 108), (241, 124))
    for i, (u, v) in enumerate(p): M |= L.ell(u, v, 5.6 + 3.4 * (i / len(p)) ** 3, 5.6)
    M |= L.poly(c((233, 100), (230, 108), (222, 112), (212, 116), (208, 124), (207, 142), (209, 200), (207, 300), (203, 420)) + c((276, 420), (270, 300), (267, 200), (268, 142), (267, 124), (263, 116), (255, 112), (250, 108), (248, 100)))
    L.put(M, 'void', S(1)); L.put(M & ~(sh(M, 1, 0) & sh(M, 0, 1)), 'fog1', S(7)); return L
def ear(t, T):   # his mouth is shut, and his own voice speaks. Behind him, at the glass, stands somebody; he has not noticed
    u = t / T; Z = EZ; z = Z[0]; fl = flick(t); w = go(u, VOICE, VOICE + .05); back = go(u, HOLD, HOLD + .05); calm = go(u, HOLD + .06, HOLD + .2)
    g = go(u, GAZE, GAZE + .04) - back; over = bump(u, GAZE + .035, GAZE + .09) - bump(u, HOLD + .045, HOLD + .10)
    dx = round((-7.5 * g - .7 * over + .7 * bump(u, GAZE - .035, GAZE)) * z) / z; dy = round(1.4 * g) / z; up = 13 + 1.6 * w - .8 * calm
    op = blink(t - TELL * T); iris = round(.92 - .08 * w + .03 * calm, 2)
    nod = round(-2 * bump(u, VOICE, VOICE + .10) + 1.4 * go(u, GAZE, GAZE + .08) - 1.4 * go(u, HOLD, HOLD + .1) + 1.2 * bump(u, TELL - .04, TELL + .12)); lean = round(2 * go(u, GAZE - .01, GAZE + .09) - 1.4 * go(u, HOLD, HOLD + .12))   # he shrinks from the receiver
    br = breath(t); C = lambda n: D_(Z, 122, 196, n); H_ = lambda n, *a: (P_(*Z, n, *a), lean, nod, fl)
    P = box_(t, (-34, 40, 172, 290), (-150, -14, 194, 330, 466), 1, 0); q = round(48 * go(u, -.10, 1.05)) / 48
    P[:4] = [(got('pale', _pale), 0, 0, 1), P[1], P[3], (got(('tall', q), lambda: _tall(q)), 0, 0, 1)]   # nothing lies over the black one but the bars
    P += [(C('f_back'), 0, br, fl), H_('f_head'), (E_(*Z, 'f_eyes', lid(up, op), dx, dy, iris), lean, nod, fl), (E_(*Z, 'f_brows', mood(.75 + .25 * w - .25 * calm)), lean, nod, fl), H_('f_mouth', 'uneasy'), H_('f_hat'), (C('f_body'), 0, br, fl), (C('phone_arm'), round(lean * .5), nod, fl)]
    return motes(cord(compose(P), 84.5 * z + Z[1] + round(lean * .5), 261.3 * z + Z[2] + nod, t, 50), t)

# ------------------------------------------------------------------ cup
CUP_A, CUP_B = (52, 178), (69, 250)                                                 # in his own coordinates: ear cup and mouth cup of the receiver, held a little off his ear and turned to us
def _plate(L, A, B):   # the open side of the ear cup: a rim, a sunk black plate -> the holes in it as [(x, y)] on the screen, middle first
    d = np.subtract(B, A) / np.hypot(*np.subtract(B, A)); U, V = (L.xx - A[0]) * d[0] + (L.yy - A[1]) * d[1], (L.xx - A[0]) * d[1] - (L.yy - A[1]) * d[0]; e = lambda a, b, v: (U / a) ** 2 + ((V - v) / b) ** 2 <= 1; M = 'metal'
    wall = part(L, e(16.4, 11.6, 4.5), M, 2); part(L, e(16.4, 11.4, 7.5), M, 3); r = e(16.4, 11.4, 7.5); i = e(13.6, 9.2, 7.8); tone(L, r & ~i & (sh(~r, 0, 2) | sh(~r, 1, 2)), 6); tone(L, r & ~i & (sh(~r, 0, -2) | sh(~r, 1, -1)), 1)
    L.put(i, M, S(1)); L.put(i & ~sh(i, 0, 3), 'void', S(2)); L.put(i & ~sh(i, 0, -2), M, S(4)); p = e(12.2, 8., 7.2); L.put(p, M, S(2)); tone(L, p & ~sh(p, 0, 1), 4); o = []
    for r_ in range(-6, 7):   # a filled cluster in rows, like a pepper pot
        for c in range(-6, 7):
            u, v = (c + .5 * (r_ % 2)) * 3.05, r_ * 2.05
            if (u / 11.) ** 2 + (v / 7.) ** 2 < .92: x = A[0] + u * d[0] + (v + 7.2) * d[1]; y = A[1] + u * d[1] - (v + 7.2) * d[0]; o.append((round(x * L.z + L.ox), round(y * L.z + L.oy), float(np.hypot(u / 11, v / 7))))
    return sorted(o, key=lambda k: k[2])
def pit(L, x, y, r=2): k = np.hypot(L.xx * L.z + L.ox - x, (L.yy * L.z + L.oy - y)) <= r + .3; L.put(k, 'void', S(0)); L.put((sh(k, 0, 1) | sh(k, 1, 1)) & ~k, 'metal', S(4))
def _cup_paint(Z):
    z, ox, oy = Z; keep = wren._handset
    holes = []
    def handset(L, A, B, open_=0): keep(L, A, B, 0); holes.extend(_plate(L, A, B)); [pit(L, x, y) for x, y, _ in holes]
    wren._handset = handset
    try: L = closer(z, ox, oy, _cup_arm)
    finally: wren._handset = keep
    lit_edge(L, 'phone_arm'); n = (L.m == MATS['skin']) & (L.s == S(7)) & (L.xx > 50); step(L, n & ~sh(n, 0, -2), -1); step(L, n & sh(n, 0, 3) & sh(n, 0, -4) & ~sh(n, 4, 0), -1); return dim_(L, 190, 110), holes
def _ear():   # his ear, bare between the hair and the cup
    L = wren.Layer(); k = part(L, shape(L, [(76, 188), (72, 197), (65, 196), (58, 186), (53, 172), (55, 159), (63, 153), (71, 157), (76, 168)]), 'skin', 5); rim_ = shape(L, [(73, 182), (67, 188), (60, 176), (60, 164), (66, 160), (73, 166)]); tone(L, rim_, 4)
    tone(L, shape(L, [(74, 180), (69, 184), (65, 176), (66, 168), (72, 170)]), 2); tone(L, lock(L, [(58, 180), (56, 168), (59, 159), (66, 156)], 1.6, .5), 6); tone(L, k & (L.xx > 74), 3)
    for p, w in (([(80, 128), (74, 146), (72, 170), (77, 204)], 6), ([(66, 136), (62, 150), (62, 166)], 4)): h = part(L, lock(L, p, w), 'coat', 3); tone(L, h & ~sh(h, -1, 0), 5)
    return L
def _big_eye(Z, up, dx, dy, iris):   # f_eyes close enough to see what is in it: fibres of the iris, the lamp behind a glazing bar, a wet lower lid
    z, ox, oy = Z; L = closer(z, ox, oy, 'f_eyes', lids(up), dx, dy, iris); x, y = 97 * z + ox, 174 * z + oy; ix, iy = x + dx * z, y + (dy - 1) * z; X, Y = L.xx - ix, L.yy - iy; a = np.arctan2(Y, X); r = np.hypot(X / 9.6, Y / 11.6) / iris / z
    n = np.random.default_rng(6).choice([-1, 0, 0, 1], 64)[np.floor((a + np.pi) / 2 / np.pi * 64).astype(int) % 64]; I = L.m == MATS['wood']; step(L, I & (r > .50) & (r < .86), 0); L.s[I & (r > .5)] = np.clip(L.s + n / 8, S(1), S(6))[I & (r > .5)]; L.put(I & (np.abs(r - .52) < .04), 'wood', S(1))
    g = L.e > 0; c = g & ~((sh(g, 1, 0) & sh(g, 0, 1)) | (sh(g, -1, 0) & sh(g, 0, 1)) | (sh(g, 1, 0) & sh(g, 0, -1)) | (sh(g, -1, 0) & sh(g, 0, -1))); L.e[c] = 0; L.s[c] = S(4); L.put(g & (np.abs(X - 4 * z) < 1), 'red', S(3)); L.put(g & (np.abs(Y + 5 * z) < .6), 'red', S(3))
    w = (L.m == MATS['white']) & (L.e == 0) & (L.s > S(4) + .01) & ~g; tone(L, w, 5); tone(L, w & (((L.xx - x - 17 * z) / (11 * z)) ** 2 + ((L.yy - y + z) / (10 * z)) ** 2 < 1), 6)
    c = (L.m == MATS['plum']); L.put(c & ~L.ell(x + 15.2 * z, y + 4 * z, 1.7 * z, 1.2 * z), 'white', S(5))
    w = (L.m == MATS['white']) & (L.e == 0) & (L.yy > y + 4 * z); L.put(w & ~sh(w, 0, -2), 'white', S(6)); L.put(w & ~sh(w, 0, -1), 'plum', S(6))
    return L
def _cup_arm():
    L = wren.Layer(); tube(L, [(24, 224, 14), (16, 244, 13), (10, 262, 14)], 'skin', 4, 1.4); wren._grip(L, CUP_A, CUP_B); wren._sleeve(L, [(12, 264, 19), (-4, 304, 25), (-34, 364, 30)], [(-4, 248), (14, 255), (32, 258)], [([(3, 280), (-5, 300), (1, 316)], 8), ([(17, 286), (9, 308), (15, 330)], 7)], 71); return L
def _tired(Z):   # the skin that close: a shadow under the eye, more freckles
    L = P_(*Z, 'f_head').copy(); z, ox, oy = Z; x, y = 97 * z + ox, 174 * z + oy; r = np.random.default_rng(15); sk = L.m == MATS['skin']
    k = sk & L.ell(x - 2, y + 9 * z, 15 * z, 8 * z) & ~L.ell(x - 1, y + 4 * z, 17 * z, 9.5 * z); step(L, k, -1)
    for a, b, c, d in r.random((26, 4)): u, v = x - 34 + 100 * a, y + 48 + 34 * b + 10 * a; q = L.rect(round(u), round(v), 2 + (c > .5), 2) if d > .4 else L.rect(round(u), round(v), 1, 1); step(L, q & sk, -1)
    return L
def cup(t, T):   # much closer: the holes his voice comes out of, and one eye
    u = t / T; Z = (2.7, -66, -352); fl = flick(t); s = go(u, *SLIDE); fear = go(u, GLINT[1] - .06, GLINT[1] + .04)
    dx = round((-8 * s + .9 * bump(u, SLIDE[0] - .08, SLIDE[0] + .03) - .7 * bump(u, SLIDE[1] - .02, SLIDE[1] + .10)) * 3) / 3; dy = round(2.4 * s * 3) / 3
    ey = (round(11 + 2.6 * fear), dx, dy, round(1 - .12 * fear, 2)); C = lambda n: D_(Z, 190, 110, n)
    A, holes = got('cup', lambda: _cup_paint(Z)); br = breath(t); hx = round(1.2 * np.sin(t * 1.9))
    P = box_(t, (-60, 12, 200, 300), (-60, 96, 250, 400), 2, round(2 - 4 * u))
    P += [(C('f_back'), 0, br, fl), (got('cuphead', lambda: _tired(Z)), 0, 0, fl), (got(('eye', Z, ey), lambda: _big_eye(Z, *ey)), 0, 0, fl), (E_(*Z, 'f_brows', mood(.6 * fear)), 0, 0, fl), (P_(*Z, 'f_hat'), 0, 0, fl), (got('ear', lambda: closer(*Z, _ear)), 0, 0, fl), (C('f_body'), 0, br, fl), (A, hx, br, fl)]
    img = cord(compose(P), 75 * 2.7 - 66 + hx, 262 * 2.7 - 352 + br, t, 112); a, b = GLINT; f = (u - a) / (b - a)
    if 0 < f < 1:   # it comes up, looks about, and is shut
        e = min(1, f / .3) * min(1, (1 - f) / .12); gx, gy = 80 + hx + 10 * go(f, .25, .7), 128 + br - 5 * go(f, .25, .7)
        for x, y, _ in holes:
            n = e * (1.4 - np.hypot(x + hx - gx, y + br - gy) / 12)
            if n > .15: q = int(min(6, 7 * n)); k = np.hypot(XX - x - hx, YY - y - br) <= (1.5 if q > 3 else 1.1); img[k] = RAMP[MATS['white'], q + 1]
    return motes(img, t, 5)

# ------------------------------------------------------------------ did
def did(t, T):   # three quarters: he hears it
    u = t / T; Z = (1.6, -72, -138); fl = flick(t); q = min(u, STOP) / STOP; k = go(u, *BROWS); wide = go(u, STOP - .02, STOP + .08); s0, s1 = SWALLOW; sw = float(np.interp((u - s0) / (s1 - s0), (0, .18, .5, .75, 1), (0, -1.4, 3, 1.4, 0)))
    dx = round((6 - 4 * ease(q) - 5 * go(u, STOP - .07, STOP)) * 1.6) / 1.6; dy = round((2.5 - 2.5 * go(u, STOP - .07, STOP)) * 1.6) / 1.6
    br = breath(t + .4) if u < STOP else breath(STOP * T + .4); nod = round(sw); C = lambda n: D_(Z, 130, 170, n); H_ = lambda n, *a: (P_(*Z, n, *a), 0, nod, fl); X = round(-2 * go(u, STOP, STOP + .12))
    P = box_(t, (-40, 60, 236, 330), (-60, 108, 262, 416), 2, round(2 - 4 * u), .95)
    P += [(C('q_back'), 0, br, fl)] + [(l, x + X, y, li) for l, x, y, li in (H_('q_head'), (E_(*Z, 'q_eyes', lid(10 + 3.4 * wide, blink(t - (s0 + .02) * T)), dx, dy, round(1 - .14 * wide, 2)), 0, nod, fl), (E_(*Z, 'q_brows', round(3 * bump(u, STOP, BROWS[1] + .1) * 2) / 2, round(6 * k * 1.6) / 1.6), 0, nod, fl), H_('q_mouth', 'shut'), H_('q_hat'))]
    P += [(C('q_body'), 0, br + round(.8 * max(0, sw)), fl), (C('phone_arm_q'), X, nod, fl)]
    return motes(cord(compose(P), 118 * 1.6 - 72 + X, 262 * 1.6 - 138 + nod, t, 96), t, 8)

# ------------------------------------------------------------------ behind
def turn_(L, A, cx, r):   # the head turned a little round its own axis: every column of pixels moves, the middle by A, the edges not at all
    x = np.arange(L.m.shape[1]) - PAD - cx; d = lambda v: A * np.clip(1 - (v / r) ** 2, 0, 1); v = x.astype(float)
    for _ in range(12): v = x - d(v)
    i = np.clip(np.round(v + cx + PAD).astype(int), 0, L.m.shape[1] - 1); o = Layer.__new__(Layer); o.m, o.s, o.e = L.m[:, i], L.s[:, i], L.e[:, i]; return o
def behind(t, T):   # he does not dare. The glass behind him is empty
    u = t / T; Z = (1.1, -36, 12); fl = flick(t); c = go(u, *CORNER); wv = bump(u, WAVER, WAVER + .16); wide = go(u, CORNER[1] - .02, CORNER[1] + .10); a0, a1 = TURN
    dx = round((9 * c - 1.2 * bump(u, CORNER[0] - .05, CORNER[0] + .01) + .8 * bump(u, CORNER[1] - .01, CORNER[1] + .07) - 2 * wv) * 1.1) / 1.1; dy = round(2.5 * wv * 1.1) / 1.1
    A = round(-1.6 * bump(u, a0, a1 + .04) + 15 * max(0, (u - a1 + .03) / (1.03 - a1)) ** 1.7); op = blink(t - (WAVER - .10) * T); up = 11 + 3 * wide
    br = breath(t) if u < CORNER[1] else breath(CORNER[1] * T); nod = round(1.3 * wv + bump(u, a0, a1 + .1)); C = lambda n: D_(Z, 105, 190, n); bk = mood(.25 + .75 * wide)
    ey = (lid(up, op), dx, dy, round(1 - .18 * wide, 2))
    head = got(('head', A, ey, bk), lambda: turn_(wren.merge(P_(*Z, 'f_head'), E_(*Z, 'f_eyes', *ey), E_(*Z, 'f_brows', bk), P_(*Z, 'f_mouth', 'uneasy'), P_(*Z, 'f_hat')), A, 131 * 1.1 - 36, 80 * 1.1))
    P = box_(t, (-50, 26, 214, 300), (-60, 38, 158, 292, 412), 3, round(1 - 3 * u), .8)
    P += [(C('f_back'), 0, br, fl), (head, round(A * .12), nod, fl), (C('f_body'), 0, br, fl), (C('phone_arm'), round(A * .25), nod, fl)]
    return motes(cord(compose(P), 84 * 1.1 - 36 + round(A * .25), 262 * 1.1 + 12 + nod, t, 40), t, 6)

if __name__ == '__main__':   # python3 face.py [folder]: contact sheet, time of a frame, shape and type
    import time; O = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/087405508710/scratchpad/p4/face'; os.makedirs(O, exist_ok=True); rows = []
    for f, T in ((ear, 2.3), (cup, 2.9), (did, 1.8), (behind, 2.5)):
        f(0, T); fr, ts = [], []
        for t in (0, .25 * T, .5 * T, .75 * T, T - 1 / FPS): a = time.time(); i = f(t, T); ts.append(time.time() - a); assert i.shape == (H, W, 3) and i.dtype == np.uint8; fr.append(i)
        for q in (.7, 1.4): assert f(T * q * .99, T * q).shape == (H, W, 3)
        n = [f(k / FPS, T) for k in range(int(T * FPS))]; assert all((a != b).any() for a, b in zip(n, n[3:])), f.__name__   # something always moves
        rows.append(np.hstack(fr)); print(f.__name__, 'slowest %.3f s' % max(ts))
    save(np.vstack(rows), f'{O}/sheet.png', 1)
