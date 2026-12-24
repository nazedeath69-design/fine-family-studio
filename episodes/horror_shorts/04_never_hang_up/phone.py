import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# The phone in the box, close, three times: its clock that stays at 3:13 (clock), the rule on the torn card and the empty hook (card), the penny of 1958 (coin).
# Repainted for the tall frame after _front, _clock, _board, _cardpin, _bighook and _slot of The Operator (pbox.py): same objects, colours and light, drawn larger.
import numpy as np, wren
from wren import S, part, tone, step, grow, tube, ease
# all in shares of T: the edit puts sounds and words on them
TICKS = (.20, .56)                     # clock: the second hand jumps / jumps again, weaker
WORDS, HOOK = (.42, .68), .76          # card: the light slides over the words / the empty hook dips by itself
PUSH, WIPE = (.15, .33), .58           # coin: first push, second push (slips off at the end of it) / the thumb starts to wipe
WIPED, REST = .72, .82                 # coin: the year is clean / the hand is out of the way
_c = {}
def got(k, fn):
    if k not in _c: _c[k] = fn()
    return _c[k]
R = lambda v: int(np.floor(v + .5))

# ------------------------------------------------------------------ lettering of the phone and the card: strokes, one pixel fine, any size
_G = dict(N='0,1 0,0 1,1 1,0', E='1,0 0,0 0,1 1,1|0,.5 .8,.5', V='0,0 .5,1 1,0', R='0,1 0,0 .75,0 1,.16 1,.38 .75,.54 0,.54|.5,.54 1,1', H='0,0 0,1|1,0 1,1|0,.5 1,.5', A='0,1 .5,0 1,1|.2,.68 .8,.68', G='1,.2 .75,0 .25,0 0,.2 0,.8 .25,1 .75,1 1,.8 1,.54 .6,.54',
          U='0,0 0,.8 .25,1 .75,1 1,.8 1,0', P='0,1 0,0 .75,0 1,.16 1,.42 .75,.58 0,.58', F='1,0 0,0 0,1|0,.48 .8,.48', I='0,0 0,1', S='1,.17 .75,0 .25,0 0,.15 0,.35 .22,.47 .78,.53 1,.66 1,.85 .75,1 .25,1 0,.83', T='0,0 1,0|.5,0 .5,1', O='.25,0 .75,0 1,.2 1,.8 .75,1 .25,1 0,.8 0,.2 .25,0', C='1,.2 .75,0 .25,0 0,.2 0,.8 .25,1 .75,1 1,.8')
_G |= {'0': _G['O'], '1': '0,.2 .5,0 .5,1', '2': '0,.2 .25,0 .75,0 1,.18 1,.36 0,1 1,1', '3': '0,0 1,0 .45,.4 .8,.44 1,.6 1,.84 .75,1 .25,1 0,.84', '4': '.75,1 .75,0 0,.7 1,.7', '5': '1,0 0,0 0,.42 .75,.42 1,.58 1,.84 .75,1 0,1', '6': '.9,0 .5,0 0,.4 0,.84 .25,1 .75,1 1,.84 1,.6 .75,.44 .1,.44',
       '7': '0,0 1,0 .4,1', '8': '.25,0 .75,0 1,.14 1,.34 .75,.46 .25,.46 0,.34 0,.14 .25,0|.25,.46 0,.6 0,.86 .25,1 .75,1 1,.86 1,.6 .75,.46', '9': '.1,1 .5,1 1,.6 1,.16 .75,0 .25,0 0,.16 0,.4 .25,.56 .9,.56'}
def wide(c, w): return {'I': 0, '1': w // 2}.get(c, w)
def write(L, x, y, text, w, h, b, gap):   # mask of a line of text centred on x, top at y; w, h = letter without its stroke, b = stroke
    n = sum(b + gap + (wide(c, w) if c != ' ' else w // 2) for c in text) - gap; x = R(x - n / 2); m = np.zeros(L.m.shape, bool)
    for c in text:
        if c != ' ':
            for s in _G[c].split('|'): m |= L.line([(x + float(p) * wide(c, w) * (2 if c == '1' else 1), y + float(q) * h) for p, q in (v.split(',') for v in s.split())], 1)
        x += b + gap + (wide(c, w) if c != ' ' else w // 2)
    o = np.zeros_like(m)
    for i in range(b):
        for j in range(b):
            if b < 4 or (i in (0, b - 1)) + (j in (0, b - 1)) < 2: o |= sh(m, i, j)
    return o

# ------------------------------------------------------------------ what the three shots share
def rr(L, x, y, w, h, r):
    k = L.rect(x + r, y, w - 2 * r, h) | L.rect(x, y + r, w, h - 2 * r)
    for a in (x + r, x + w - 1 - r):
        for b in (y + r, y + h - 1 - r): k |= L.ell(a, b, r + .4, r + .4)
    return k
def wall(seams, tallies, seed):   # painted boards, rubbed and scratched; somebody has counted here
    L = Layer(); sp = L.m.shape; g = streaks(sp, seed, 8, 34, axis=0); b = blobs(sp, seed + 1, 40, 2); L.put(L.m == 0, 'wood2', np.clip(.66 - .00045 * L.yy + .055 * g + .07 * b, .04, .86))
    L.put((blobs(sp, seed + 2, 15, 3) > .82) & (g > -.4), 'wood2', S(3))   # paint gone
    for x in seams: k = L.rect(x, -PAD, 2, H + 2 * PAD); L.put(k, 'void', S(2)); L.put(sh(k, 2, 0), 'wood2', S(5)); step(L, sh(k, -1, 0), -1)
    r = np.random.default_rng(seed + 3)
    for x, y in tallies:
        for i in range(4): a = L.line([(x + i * 5 + r.integers(-1, 2), y + r.integers(0, 3)), (x + i * 5 - 1, y + 14 + r.integers(-1, 3))], 1); L.put(sh(a, 1, 0), 'wood2', S(1)); L.put(a, 'wood2', S(6))
        a = L.line([(x - 4, y + 11), (x + 19, y + 3)], 1); L.put(sh(a, 0, 1), 'wood2', S(1)); L.put(a, 'wood2', S(6))
    return L
def body(L, k, seed, n=30, quiet=(292, 342)):   # black bakelite: contour, shadow on the wall, a lit upper edge, a cold one below, scratches of thumbs and coins
    sp = L.m.shape; L.put(sh(k, 6, 9) & ~k, 'void', S(2)); part(L, k, 'coat', 4); b = blobs(sp, seed, 44, 2); L.s[k] = np.clip(.74 - .00035 * L.yy + .07 * b, .1, .9)[k]
    r = np.random.default_rng(seed + 1)
    for _ in range(n):
        x, y = r.integers(-10, W), r.integers(0, H)
        if not quiet[0] - 6 < y < quiet[1]: L.put(L.line([(x, y), (x + r.integers(4, 16), y - r.integers(-2, 7))], 1) & k, 'coat', S(6))
    for d, q in ((3, 7), (4, 5)): e = k & sh(k, 0, d) & ~sh(k, 0, d + 1); L.put(e, 'metal', S(q))
    for d, a in ((3, 1), (4, 0)):
        for sg in (1, -1): e = k & sh(k, sg * d, 0) & ~sh(k, sg * (d + 1), 0) & sh(k, 0, 4); L.put(e & (L.yy < 210), 'metal', S(4 + a)); L.put(e & (L.yy >= 210), 'sky', S(3 + a))
def screw(L, x, y, r=5, d=1):
    k = part(L, L.ell(x, y, r, r), 'metal', 5); L.rim(k, -1, -1, .2, -.25); L.put(L.line([(x - 3, y + 2 * d), (x + 3, y - 2 * d)], 1), 'void', S(1))
def dial(L, x, y, r, seed):   # finger wheel: turned steel, black holes with the numbers of the phone, a paper label in the hub
    a = np.arctan2(L.yy - y, L.xx - x); z = r / 112; r += .4; k = L.ell(x, y, r, r); L.put(L.ell(x + 5, y + 7, r + 3, r + 2) & ~k, 'void', S(1)); L.put(grow(k) & ~k, 'void', S(0))
    L.put(k, 'metal', np.clip(.56 + .20 * np.cos((a + 1.9) * 2) + .05 * blobs(L.m.shape, seed, 20, 2), .1, .9)); L.put(k & ~L.ell(x, y + 1.4, r, r), 'metal', S(7)); q = L.ell(x, y, r - 5, r - 5); L.put(q & ~L.ell(x, y, r - 7, r - 7), 'metal', S(2)); L.put(L.ell(x, y, r - 7, r - 7) & ~L.ell(x, y + 1, r - 7, r - 7), 'metal', S(6))
    for i in range(-4, 6):
        w = np.radians(-90 + i * 25); hx, hy = x + np.cos(w) * 80 * z, y + np.sin(w) * 80 * z; h = L.ell(hx, hy, 16 * z, 16 * z); L.put(grow(h) & ~h, 'metal', S(2)); L.put(h, 'void', S(1)); L.put(h & ~sh(h, 0, -2), 'metal', S(7)); L.put(h & ~sh(h, 0, 3), 'void', S(0))
        L.put(write(L, hx + 1, R(hy - 5 * z), str((5 + i) % 10), R(5 * z), R(9 * z), 2 if z < 1.4 else 3, 2) & h, 'paper', S(5))
    k = L.ell(x, y, 45 * z, 45 * z); L.put(k, 'void', S(1)); L.put(k & ~sh(k, 0, -1), 'metal', S(6)); k = L.ell(x, y, 42 * z, 42 * z); L.put(k, 'paper', np.clip(.60 + .10 * blobs(L.m.shape, seed + 1, 16, 2), .1, .8)); step(L, k & ~sh(k, 2, 3), -2)
    k = L.ell(x, y, 37 * z, 37 * z) & ~L.ell(x, y, 36 * z, 36 * z); L.put(k, 'red', S(4))
    for i, n in enumerate((20, 24, 16)): L.put(L.rect(x - n * z, y - (24 - 9 * i) * z, 2 * n * z, 2), 'wood', S(2))
def light(t, x, a=.86):   # the lamp of the box hangs over the picture and sways: warm above, blue-black below
    fl = 1 + .015 * np.sin(t * 9) + .01 * np.sin(t * 23); return .46 + .06 * fl + lamp(x + 24 * np.sin(t * .8), -40, 560, a * fl, sx=.8)
def dust(img, t, seed, n=16):   # specks that sink through the lamp light
    r = np.random.default_rng(seed)
    for a, b, c, e in r.random((n, 4)):
        x, y = int(a * W + 6 * np.sin(t * .6 + 7 * c)) % W, int(b * 290 + (4 + 6 * e) * t) % 290; f = .30 + .25 * np.sin(t * 1.1 + 7 * e); img[y, x] = (img[y, x] + (np.array((232, 190, 120)) - img[y, x]) * f).astype(np.uint8)
    return img
def on(L, dx=0, dy=0): return sh(L.m, dx, dy)[PAD:PAD + H, PAD:PAD + W]

# ------------------------------------------------------------------ clock: it has been 3:13 for an hour
CX, CY, CR = 135, 152, 88.4
def hand(L, w, ln, wd, tail):   # one hand of the clock, w in radians from twelve
    c, s = np.sin(w), -np.cos(w); P = lambda u, v: (CX + c * u - s * v, CY + s * u + c * v); return L.poly([P(-tail, wd * .7), P(ln * .72, wd), P(ln, 0), P(ln * .72, -wd), P(-tail, -wd * .7)]) | L.line([P(-tail, 0), P(ln, 0)], 1)
@cached
def clock_set():
    L = wall((6,), (), 121); body(L, rr(L, 14, 24, 243, 600, 26), 91, 34); x, y, r = CX, CY, CR; sp = L.m.shape
    for a in (32, 238):
        for b in (56, 268): screw(L, a, b)
    for q, m, n in ((346, 'void', 1), (348, 'coat', 7)): L.put(L.rect(18, q - 65, 235, 1), m, S(n))
    L.put(L.ell(x + 7, y + 11, r + 13, r + 12) & (L.yy < 281), 'void', S(2)); a = np.arctan2(L.yy - y, L.xx - x); v = .5 + .30 * np.cos(a + 2.2) + .12 * np.cos(a * 3 + .5)
    k = part(L, L.ell(x, y, r + 11, r + 11), 'metal', 5); L.s[k] = np.clip(v + .14, .12, .95)[k]; k = L.ell(x, y, r + 6, r + 6); L.put(k, 'metal', np.clip(1 - v, .1, .8)); L.put(L.ell(x, y, r + 1.6, r + 1.6), 'void', S(1))
    f = L.ell(x, y, r, r); L.put(f, 'paper', np.clip(.80 - .12 * np.hypot(L.xx - x, L.yy - y) / r + .06 * blobs(sp, 12, 24, 2), .1, .86)); step(L, f & ~sh(f, 3, 4), -2); step(L, f & (blobs(sp, 32, 17, 2) > .72), -1)
    for i in range(60):
        w = i * np.pi / 30; big = i % 5 == 0; n = 10 if big else 4; L.put(L.line([(x + np.sin(w) * (r - 4), y - np.cos(w) * (r - 4)), (x + np.sin(w) * (r - 4 - n), y - np.cos(w) * (r - 4 - n))], 3 if big else 1), 'wood', S(1))
    for i in range(1, 13): w = i * np.pi / 6; L.put(write(L, x + np.sin(w) * (r - 25), R(y - np.cos(w) * (r - 25) - 6), str(i), 6, 10, 2, 2), 'wood', S(1))
    dial(L, 135, 456, 112, 93)
    H_ = ((np.radians(96.5), 46, 4.6, 10), (np.radians(78), 68, 3.4, 11)); step(L, np.logical_or(*[sh(hand(L, *h), 3, 5) for h in H_]) & f, -2)   # hour and minute hand
    for h in H_: q = hand(L, *h); L.put(q, 'coat', S(2)); L.put(q & ~sh(q, 0, 1), 'metal', S(5))
    return L
def second(k):   # the red second hand, k degrees past the mark where it stopped
    L = Layer(); w = np.radians(222 + k); a, b = np.sin(w), -np.cos(w); q = L.line([(CX - 22 * a, CY - 22 * b), (CX + 82 * a, CY + 82 * b)], 1); q |= sh(q, 1, 0); q |= sh(q, 0, 1); q |= L.ell(CX - np.sin(w) * 20, CY + np.cos(w) * 20, 4, 4); L.put(sh(q, 3, 5) & L.ell(CX, CY, CR, CR), 'wood', S(3)); L.put(q, 'red', S(5)); L.put(q & ~sh(q, 0, 1), 'red', S(6))
    part(L, L.ell(CX, CY, 7.4, 7.4), 'metal', 3); L.put(L.ell(CX - .8, CY - 1, 4.4, 4.4), 'metal', S(6)); return L
def try_(q, a):   # q = seconds since the jump, a = how strong: trembles, run-up, jump, held for a moment, pulled back past the mark, settles
    if not -.42 < q < .75: return 0.
    k = np.interp(q, [-.16, -.05, 0, .04, .16, .24, .34, .46, .6], [0, -2.6 * a, -2.6 * a, 7 * a, 5.6 * a, -1.8 * a, .9 * a, -.4 * a, 0]); return k + (.9 * a * np.sin(q * 95) if q < -.05 or .04 < q < .16 else 0)
def clock(t, T):
    k = try_(t - TICKS[0] * T, 1.) + try_(t - TICKS[1] * T, .55); k = R(2 * k) / 2 or .5 * (np.sin(t * 5) > .93); dy = R(3 - 6 * ease(t / T)); li = light(t, 168); P = got('clock', clock_set)
    img = compose([(P, 0, dy, li), (got(('second', k), lambda: second(k)), 0, dy, .30 + li * .7)])
    m = np.hypot(XX - CX, YY - CY - dy) < CR - 1; u = XX - 92 - 40 * np.sin(t * .8 - .5) + (YY - 90 - dy) * .55   # the lamp slides over the glass
    for a, b, z in ((-20, 5, .20), (10, 15, .15)): q = m & (u > a) & (u < b); img[q] = (img[q] + (np.array((236, 232, 200)) - img[q]) * z).astype(np.uint8)
    return dust(img, t, 4)

# ------------------------------------------------------------------ card: the rule, and the hook that waits
tear = lambda u, w: w * (3.2 * np.sin(u * 9.1 + .6) + 2.1 * np.sin(u * 23. + 1.9) + 1.1 * np.sin(u * 61.) + 1.3 * np.sign(np.sin(u * 37. + .5)))   # the torn edge of the film's card (exch_now.tear)
@cached
def strip():
    L = Layer(); sp = L.m.shape; x, w, y1 = 17, 236, 162; n, f = blobs(sp, 21, 30, 3), blobs(sp, 22, 10, 2); e = 64 + np.round(tear(np.clip((L.xx - x) / w, 0, 1), 1.25)); k = L.rect(x, 30, w, y1 - 30) & (L.yy >= e); L.put(sh(k, 5, 7) & ~k, 'void', S(2)); L.put(grow(k) & ~k, 'void', S(2))
    ed = np.minimum(np.minimum(L.xx - x, x + w - 1 - L.xx), y1 - 1 - L.yy); L.put(k, 'paper', np.clip(.79 + .035 * n + .02 * f - .16 * np.clip(1 - ed / (7 + 4 * f), 0, 1), .2, .95)); step(L, k & (n > .5), -.5); near = L.yy - e < 2.6 + 1.2 * f; L.put(k & near, 'white', S(6)); L.put(k & (L.yy == e), 'white', S(7)); step(L, k & ~near & sh(k & near, 0, 1), -1)
    for a, b in ((6, 2), (10, 1)): L.put(k & ~near & (np.abs(L.xx - x - w / 2 + .5) <= w / 2 - a) & (L.yy < y1 - a) & ~((np.abs(L.xx - x - w / 2 + .5) <= w / 2 - a - b) & (L.yy < y1 - a - b)), 'red', S(4))
    for y, s in ((79, 'NEVER HANG'), (112, 'UP FIRST')): q = write(L, 135, y, s, 13, 22, 5, 3) & k; L.put(sh(q, 1, 1) & k, 'paper', S(4)); L.put(q, 'void', S(1)); L.put(q & (f > .8), 'coat', S(4))   # old print, a little rubbed
    for a in (x + 4, x + w - 5):
        for y in (y1 - 5, 84): L.put(L.rect(a - 1, y + 3, 1, 8) & k, 'wood', S(5)); q = part(L, L.ell(a, y, 2.6, 2.6), 'wood', 4); L.put(L.rect(a - 1, y - 1, 1, 1), 'metal', S(7))
    return L
@cached
def card_wall():
    L = wall((47, 156), [(14, 176), (90, 178), (8, 350), (56, 356), (104, 348), (150, 352), (12, 382), (62, 386), (110, 380), (18, 412), (68, 416), (116, 412), (8, 444), (56, 448), (106, 446), (152, 440)], 95); body(L, rr(L, 188, 192, 200, 600, 22), 191, 60); screw(L, 214, 216); screw(L, 214, 360); return L
@cached
def hook(d):   # forked nickel lever with its shadow; its prongs d pixels lower, the collar stays
    o = Layer(); z = 1.18; T = lambda *p: tube(o, [(30 + (x - 157) * z, 198 + (y - 144) * z, r * z) for x, y, r in p[:-1]], 'metal', p[-1], 2.2)
    T((230, 184, 5.4), (212, 178, 5), (190, 176, 4.6), (178, 168, 4.2), (174, 154, 3.8), (176, 146, 3.4), 4); T((312, 186, 6), (282, 188, 6), (252, 190, 5.6), (226, 190, 5.4), 5); T((230, 192, 5.6), (210, 200, 5.4), (184, 200, 5), (168, 192, 4.6), (161, 176, 4.2), (162, 166, 3.6), 5)
    q = o.copy(); s = R(1) if d > 0 else -1
    for i in range(1, abs(d) + 1):   # it turns in the collar: the further out, the lower
        c = o.xx < 190 - 160 * (i - .5) / abs(d) * .8
        for a in 'mse': getattr(o, a)[c] = sh(getattr(q, a), 0, i * s)[c]
    c = part(o, o.rect(186, 230, 11, 36), 'metal', 4); o.rim(c, -1, -1, .25, -.2); L = Layer(); k = sh(o.m > 0, 9, 13); L.put(k & (L.xx < 184), 'void', S(2)); return wren.merge(L, o)
def card(t, T):
    u = t / T; dy = R(2 - 4 * ease(u / (HOOK - .08))); li = light(t, 130); d = R(np.interp(t - HOOK * T, [0, .10, .34, .44, .52, .62], [0, 2, 2, -1, -1, 0])); g = ease((u - WORDS[0]) / (WORDS[1] - WORDS[0]))
    q = np.abs(XX + (YY - 100) * .35 - (-70 + 410 * g)); band = np.where(q < 26, .22, np.where(q < 44, .12, 0)) * (YY < 176)   # a bright bar crosses the words
    look = lamp(110, 236, 130, .26 * ease((u - .60) / .14)); img = compose([(got('wall', card_wall), 0, dy, li * .86 + band * .5 + look * .5), (got(('hook', d), lambda: hook(d)), 0, dy, .1 + li + look), (got('strip', strip), 0, dy, np.maximum(li, .98) * (1 + band))])
    k = on(got(('hook', d), lambda: hook(d)), 0, dy) == MATS['metal']; q = k & (np.abs(XX - 320 + 330 * ease((u - .50) / .20) + (YY - 230) * .4) < 4); img[q] = np.minimum(255, img[q].astype(int) + 54).astype(np.uint8); return dust(img, t, 8)

# ------------------------------------------------------------------ coin: a penny that never went down
SX, PX, PY, PA, PB = 86, 106, 166, 72, 70          # middle of the slot; middle of the penny, its half width and height
YY0 = 189                                          # top of the year
@cached
def plate():
    L = wall((258,), [(247, 150)], 131); body(L, rr(L, -80, 14, 322, 700, 26), 101, 50); sp = L.m.shape; b, g = blobs(sp, 102, 24, 2), streaks(sp, 103, 8, 30)
    for q, m, n in ((350, 'void', 1), (352, 'coat', 7)): L.put(L.rect(-PAD, q, 238 + PAD, 1), m, S(n))
    k = rr(L, 4, 40, 204, 246, 15); L.put(sh(k, 6, 9) & (L.xx < 242), 'void', S(1)); part(L, k, 'metal', 5); L.s[k] = np.clip(.68 - .0007 * L.yy - .0007 * L.xx + .05 * b + .05 * g, .1, .9)[k]; L.rim(k, 0, -1, .2, -.25); L.rim(k, -1, 0, .1, -.15); q = rr(L, 14, 50, 184, 226, 9); e = q & ~rr(L, 16, 52, 180, 222, 8); L.put(e, 'metal', S(2)); L.put(sh(e, 1, 1) & q & ~e, 'metal', S(7)); step(L, k & (blobs(sp, 104, 11, 2) > .74), -1)
    for x in (27, 185):
        for y in (63, 263): screw(L, x, y, 5, -1)
    q = write(L, 106, 58, 'ONE COIN', 8, 11, 3, 4); L.put(sh(q, 1, 1), 'metal', S(7)); L.put(q, 'void', S(2))
    s = rr(L, SX - 9, 84, 18, 168, 8); L.put(grow(grow(grow(s))) & ~s, 'metal', S(3)); L.put(sh(s, 3, 2) & ~s, 'metal', S(7)); L.put(s, 'void', S(0)); dial(L, 60, 596, 214, 107); return L
def penny_(L): return L.ell(PX, PY, PA, PB) & (L.xx >= SX)
@cached
def penny():
    L = Layer(); sp = L.m.shape; x, y = PX, PY; i_ = L.xx >= SX; f = penny_(L); r = L.ell(x - 7, y, PA, PB) & i_; q = f | r; L.put(sh(q, 8, 10) & i_ & (L.xx < 208), 'metal', S(1)); part(L, q, 'wood', 3); n = blobs(sp, 105, 16, 2); u = ((L.xx - x) * .8 - (L.yy - y) * .7) / PB
    v = np.clip(.54 + .15 * u + .05 * n, .15, .9); L.put(f, 'wood', np.clip(v + .13, 0, .93)); a = L.ell(x, y, PA - 5, PB - 5) & i_; L.put(a, 'wood', S(3)); a = L.ell(x, y, PA - 6, PB - 6) & i_; L.put(a, 'wood', v); L.add(a & ~sh(a, -1, 1), -.12)
    for w in np.arange(0, 6.28, .115): L.put(L.ell(x + np.cos(w) * (PA - 9), y + np.sin(w) * (PB - 9), 1, 1) & a, 'wood', S(6))   # beads
    h = L.poly([(x + p, y + q) for p, q in ((-13, -46), (-4, -51), (8, -51), (17, -47), (22, -40), (23, -32), (26, -27), (25, -23), (28, -16), (33, -9), (32, -6), (28, -5), (28, -2), (31, 0), (30, 3), (28, 4), (30, 7), (28, 10), (29, 15), (25, 19), (16, 19), (8, 14), (7, 22), (-40, 22), (-40, -30))]) & a   # a worn head, looking away from the slot
    L.put(h, 'wood', np.clip(v + .16, .1, .9)); L.rim(h, 1, -1, .12, -.3); L.put(grow(h) & ~h & a, 'wood', S(3)); hair = L.poly(wren.crv([(x - 22, y - 38), (x - 8, y - 50), (x + 8, y - 50), (x + 18, y - 44), (x + 14, y - 34), (x + 4, y - 26), (x - 2, y - 12), (x - 12, y - 2), (x - 26, y - 2)])) & h; step(L, hair, -1.6)
    for c in ([(-20, -34), (-6, -43), (12, -44)], [(-20, -27), (-6, -35), (9, -37)], [(-20, -20), (-8, -27), (3, -30)], [(-20, -12), (-10, -18), (-1, -22)], [(-20, -5), (-12, -9), (-5, -13)]): step(L, wren.strand(L, [(x + p, y + q) for p, q in c]) & hair, 2)
    for p, q, w, n in ((17, -25, 6, -4), (16, -28, 8, -1.5), (24, 2, 6, -4), (26, -6, 4, -1.5), (21, 10, 5, -1)): step(L, L.rect(x + p, y + q, w, 1) & h, n)   # eye, brow, mouth, nostril, chin
    step(L, L.ell(x + 1, y - 13, 3, 5) & ~L.ell(x + 2, y - 13, 2, 3) & h, -2)
    k = (L.yy > y + 17) & a; L.put(k, 'wood', np.clip(.86 + .04 * n - .010 * np.clip(L.yy - YY0 - 16, 0, 40), 0, .93)); q = write(L, SX + 39, YY0, '1958', 10, 16, 3, 3); L.put(sh(q, 1, 1) & a, 'wood', S(7)); L.put(q & a, 'void', S(2)); return L
@cached
def green():   # verdigris: thick over the year and the lower rim, in spots elsewhere
    L = Layer(); sp = L.m.shape; f = penny_(L); n, g = blobs(sp, 106, 9, 3), blobs(sp, 108, 5, 2); d = np.hypot((L.xx - PX) / PA, (L.yy - PY) / PB); low = L.yy > YY0 - 5 + 4 * n
    k = f & (low | (d > .80) & (n + .9 * (d - .9) * 5 > .45 + .004 * (L.yy - PY))); L.put(k, 'leaf', np.clip(.62 + .13 * n + .07 * g, 0, .84)); L.put(k & (g > .72), 'metal', S(6)); L.put(k & (g < -.85), 'leaf', S(3)); L.put(k & ~sh(k, 0, 1), 'leaf', S(6)); L.put(k & ~sh(k, 0, -1) & sh(f, 0, -2), 'wood', S(2)); return L
A_, B_ = (102, 211), (184, 194)                    # the wipe: thumb tip from the slot along the lower rim, out to the right
def tip(t, T):   # -> x, y of the thumb tip, how hard it presses 0..1, how far the hand is tipped down 0..6
    u = t / T; a, b = PUSH; w = .05 * np.sin(t * 9)
    K = [(0, 286, 186, 0, 0), (a - .055, 176, 168, 0, 0), (a - .02, 183, 167, 0, 0), (a, 168, 168, .6, 0), (a + .05, 166, 168, 1, 0), (a + .085, 173, 168, .3, 0), (b - .045, 186, 166, 0, 0), (b, 167, 168, .8, 0), (b + .055, 164, 169, 1, 0), (b + .068, 143, 180, .4, 1), (b + .08, 130, 191, 0, 2), (b + .12, 158, 184, 0, 2), (WIPE - .09, 132, 206, 0, 5), (WIPE - .015, *A_, .2, 6), (WIPE, *A_, .8, 6), ((WIPE + WIPED) / 2, 146, 211, 1, 6), (WIPED, *B_, .6, 5), (REST, 300, 196, 0, 2), (1, 300, 196, 0, 2)]
    i = max(j for j in range(len(K) - 1) if K[j][0] <= u); p, q = K[i], K[i + 1]; e = (u - p[0]) / (q[0] - p[0]); fast = b + .054 < p[0] < b + .07 or p[0] == WIPE or q[0] == WIPED; e = e if fast else ease(e); x, y, h, tu = [m + (n - m) * e for m, n in zip(p[1:], q[1:])]
    if h > .7 and u < b + .06: x += .8 * np.sin(t * 48) * (u > b)   # his thumb shakes with the effort
    return x + 20 * w * (h < .1), y + 14 * w * (h < .1), h, tu
def wiped(t, T):   # what the thumb has passed since WIPE: found from t alone, so any frame can be drawn on its own
    m = np.zeros((H, W), bool); n = got('wn', lambda: blobs((H, W), 109, 7, 2))
    if t > WIPE * T:
        for s in np.linspace(WIPE * T, min(t, WIPED * T), 26): x, y = tip(s, T)[:2]; e = max(.05, float(ease((t - s) / .13))); m |= ((XX - x - 1) / 17 / e) ** 2 + ((YY - y) / 29 / e) ** 2 < 1 + .16 * n
    return m
def coin(t, T):
    got('hands', lambda: [wren.hand_thumb(*k) for k in {(R(2 * h), R(q)) for _, _, h, q in (tip(i / 400, 1) for i in range(400))}])   # all poses with the first frame
    u = t / T; dy = 0; li = light(t, 120); x, y, h, tu = tip(t, T); tx, ty = wren.THUMB; hx, hy = R(x - tx), R(y - ty); H_ = wren.hand_thumb(R(2 * h), R(tu)); m = on(H_, hx, hy) > 0
    sha = np.where(sh(m, 7, 10), .55, 1); G = got('green', green); g = G.copy(); q = np.zeros(g.m.shape, bool); q[PAD:PAD + H, PAD:PAD + W] = wiped(t, T); g.m[q] = 0
    img = compose([(got('plate', plate), 0, dy, li * sha), (got('penny', penny), 0, dy, np.maximum(li, .9) * sha), (g, 0, dy, np.maximum(li, .9) * sha), (H_, hx, hy, np.maximum(li, .95))])
    r = np.random.default_rng(3)
    for a, b, c, e in r.random((46, 4)):   # green crumbs fall from the rim while he wipes
        s = WIPE * T + a * (WIPED - WIPE) * T; q = t - s
        if 0 < q < .7: x0, y0 = tip(s, T)[:2]; X, Y = int(x0 + 8 * b - 4 + (30 * c - 8) * q), int(y0 + 4 + 14 * e * q + 150 * q * q); z = 1 + (e > .6); img[Y:Y + z, X:X + z] = RAMP[MATS['leaf'], 5 + (c > .5)] if Y < 290 else img[Y:Y + z, X:X + z]
    q = ((on(got('penny', penny)) == MATS['wood']) | (on(got('plate', plate)) == MATS['metal']) & (YY < 290)) & ~m & (np.abs(XX - (-60 + 420 * ((u + .12) % 1)) + (YY - 160) * .5) < 6) & (BAYER < .6); img[q] = np.minimum(255, img[q] * 1.1 + np.array((34, 28, 18))).astype(np.uint8)
    return dust(img, t, 6)

if __name__ == '__main__':
    import time; from engine.short import caption, mark; O = '/tmp/claude-0/s/087405508710/scratchpad/p4/phone'; os.makedirs(O, exist_ok=True); names = sys.argv[1:] or ['clock', 'card', 'coin']
    for n, T in (('clock', 3.6), ('card', 3.4), ('coin', 4.6)):
        if n not in names: continue
        f = globals()[n]; a = time.time(); f(0, T); a0 = time.time() - a; fr, ts = [], []
        for t in (0, .25 * T, .5 * T, .75 * T, T - 1 / FPS): a = time.time(); i = f(t, T); ts.append(time.time() - a); assert i.shape == (H, W, 3) and i.dtype == np.uint8; fr.append(i)
        assert (f(.5 * T, T) == fr[2]).all(); f(.6 * T, T * 1.3); print(n, 'first %.1f' % a0, 'frames', np.round(ts, 3)); save(np.hstack(fr), f'{O}/{n}_sheet.png', 2)
        cap = [(0, 99, dict(who='hor'), [('THIRTEEN', 0), ('MINUTES', .3)])]; save(np.hstack([caption(mark(fr[k], 322), 1, cap, 300) for k in (2, 4)]), f'{O}/{n}_cap.png', 3)
