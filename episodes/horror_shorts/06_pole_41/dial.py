import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# Everything with the dial and with small things in his hands: call (frame 1), note, shoe, plate, dial, edith, shoes.
# The dial, her hair, her face, the tin plate and the mud are the film's own painters (film_art.art), drawn for our canvas; his hands are cast/wren.py's.
import numpy as np, wren, wide, face as F
from wren import S, crv, grow, shape, part, tone, step, tube, ease
from phone import got, R, _c
from film_art import art
# all in shares of T: the edit puts sounds and words on them
WIPE = .16                # note: his hand starts to wipe; all of it readable from WIPE + .24
CLEAR = .22               # shoe: his hand goes through the leaves
SEEN = .46                # plate: 41 is free, the hand is off it
CAME = .62                # dial: the child's words; ten holes light up one after another

# ------------------------------------------------------------------ tools
go = lambda u, a, b: float(ease((u - a) / (b - a)))
def cut(L, dx, dy):   # which part of a layer of any size is on the screen -> screen slices, layer slices
    h, w = L.m.shape; x, y = int(dx) - PAD, int(dy) - PAD; ys, xs = slice(max(0, y), min(H, y + h)), slice(max(0, x), min(W, x + w)); return (ys, xs), (slice(ys.start - y, max(ys.start, ys.stop) - y), slice(xs.start - x, max(xs.start, xs.stop) - x))
def blit(img, L, dx=0, dy=0, li=1.):   # a painted layer of any size onto the finished picture, lit like compose() does it
    a, b = cut(L, dx, dy); m = L.m[b]; k = m > 0; v = np.maximum(L.s[b] * (li[a] if isinstance(li, np.ndarray) else li), L.e[b]); i = np.clip(np.floor(v * 8 + (BAYER[a] - .5) * .3), 0, 7).astype(np.uint8); img[a][k] = RAMP[m[k], i[k]]; return img
def shade(img, L, dx, dy, f):   # its shadow
    a, b = cut(L, dx, dy); k = L.m[b] > 0; img[a][k] = (img[a][k] * f).astype(np.uint8); return img
def warm(img, f, col=(255, 170, 74), n=6, veil=.35):   # coloured light, f 0..1 for every pixel, in hard dotted bands; veil 1 = it covers what is behind it
    f = (np.floor(np.clip(f, 0, 1) * n + BAYER * .9) / n)[..., None]; return np.clip(img * (1 - veil * f) + np.array(col, np.float32) * f, 0, 255).astype(np.uint8)
def fogs(t, li=1.): return [(L, dx, dy, li) for L, dx, dy, _ in F.box_(t, (-46, 28, 160, 290), (-150, -14, 270, 420), 1, 0)[1:3]]
def drop(img, x, y, u, fall=300):   # u = seconds since it let go: gathers for .5 s before, falls
    if -.5 < u <= 0: img[y:y + 1 + (u > -.25), x] = (150, 196, 214)
    elif 0 < u < .8 and y + fall * u * u < H - 4: q = int(y + fall * u * u); img[q:q + 3, x] = (128, 176, 200)
    return img
def spark(img, x, y, g, r=24):   # brass catches the light: a small star in its bloom
    if g <= .03: return img
    img = bloom(img, x, y, r, (255, 190, 90), .6 * g, 4); n = R(r * .5 * g)
    for i in range(-n, n + 1):
        for yy, xx in ((y, x + i), (y + i, x)):
            if 0 <= yy < H and 0 <= xx < W: v = 1 - abs(i) / (n + 1); img[yy, xx] = img[yy, xx] * (1 - v) + np.array((255, 238, 190)) * v
    return img
def swept(path, rx, ry, seed):   # for every pixel: how far along its way (0..1) the hand has been when it passes; 9 = never
    g = blobs((H, W), seed, 6, 2); e = np.full((H, W), 9., np.float32)
    for q in np.linspace(1, 0, 90): x, y = path(q); e[((XX - x) / rx) ** 2 + ((YY - y) / ry) ** 2 < 1 + .25 * g] = q
    return e
def masked(L, gone): o = L.copy(); o.m[PAD:PAD + H, PAD:PAD + W][gone] = 0; return o
PALM = (262, 114)         # middle of the palm in palm_()
@cached
def palm_(): L = Layer(600, 520); wren._hand(L, (302, 150), 135, .92, 1, wren.FLAT, [(330, 178, 27), (376, 222, 32), (450, 300, 40), (570, 430, 48)], wren.CUFF, 83); return L   # wren.hand_flat_ground() with a longer sleeve: here it goes further to the left

# ------------------------------------------------------------------ the dial and her hair
HOLES = np.radians([-135 + 30 * i for i in range(10)])
def wheel(ang, r, cx, cy): return got(('wheel', ang, r, cx, cy), lambda: [art('dialop', 'near_dial', ang, g, cx + 105, cy, r) for g in (0, 10)])
def hair(cx, cy, r, half):   # her hair behind and in front of the dial, cut to the outline of a head and shoulders, half = its half width beside the dial
    def make():
        o = art('dialop', 'curtain', cx + 105, cy, r)
        for L in o:
            d = np.abs(L.xx - cx) + 1.6 * np.sin(L.yy / 19) + 1.2 * np.sin(L.yy / 7 + L.xx * .02); top = half * np.sqrt(np.clip(1 - ((cy - 8 - L.yy) / (half * 1.13)) ** 2, 0, 1)); L.m[d > np.where(L.yy < cy - 8, top, half + 3 * np.sin(L.yy / 47))] = 0
            n = R(cy + 2.1 * r) + PAD
            for i in range(n, L.m.shape[0]):   # the film's hair ends here: go on with the rows above, back and forth
                z = (i - n) % 120; z = n - 1 - min(z, 119 - z); L.m[i], L.s[i] = L.m[z], L.s[z]
            if L is o[0]:   # and more of it hangs down under the dial, darker and darker towards the middle
                hang = L.copy()
                for q in (46, 74, 100):
                    for sd in (-1, 1): m = sh(hang.m, sd * q, 0); k = (L.m == MATS['void']) & (m == MATS['coat']) & (L.yy > cy) & ((L.xx - cx) * sd < 6); L.m[k] = m[k]; L.s[k] = np.minimum(sh(hang.s, sd * q, 0)[k], .34)
            k = L.m > 0; L.put(k & ~sh(k, -1, 0), 'fog1', S(3)); L.put(k & ~sh(k, 1, 0), 'fog1', S(4)); L.put(k & ~sh(k, 0, 1), 'fog1', S(4))
        return o
    return got(('hair', cx, cy, r, half), make)
def lean(L, deg, cx, cy, low=70):   # tilted head: the hair turns with it, but from `low` px under the middle it hangs straight down
    a = np.tan(np.radians(deg)); o = L.copy(); X = np.arange(L.m.shape[1]); Y = np.arange(L.m.shape[0]); dx = np.round(-a * np.minimum(Y - PAD - cy, low)).astype(int); dy = np.round(a * np.clip(X - PAD - cx, -90, 90)).astype(int)
    sy = np.clip(Y[:, None] - dy[None], 0, len(Y) - 1); sx = np.clip(X[None] - dx[:, None], 0, len(X) - 1)
    for n in 'mse': setattr(o, n, getattr(L, n)[sy, sx])
    return o
def spots(ang, deg, r, cx, cy): w = HOLES + np.radians(ang + deg); return (cx + .6 * r * np.sin(w)).astype(np.float32), (cy - .6 * r * np.cos(w)).astype(np.float32)
def far(xs, ys): return np.sqrt((XX[None] - xs[:, None, None]) ** 2 + (YY[None] - ys[:, None, None]) ** 2)   # from every hole to every pixel
def glow_(k, d, r):   # light of the burning holes on whatever is near them
    f = np.zeros((H, W), np.float32)
    for q, e in zip(k, d):
        if q > 0: e = np.maximum(0, 1 - e / r); f += q * e * e
    return f
def lit(img, D, k, d, r, dx, dy, li):   # the wheel with its holes k (ten times 0..1) burning
    blit(img, D[0], dx, dy, li)
    if k.max() > 0:
        hot = blit(img.copy(), D[1], dx, dy, np.maximum(li, .95)); w = np.zeros((H, W), np.float32)
        for q, e in zip(k, d): w[e < r * .185] = q
        img = (img + (hot.astype(np.float32) - img) * w[..., None]).astype(np.uint8)
    return img

# ------------------------------------------------------------------ call: frame 1 of the video
def call(t, T):
    u = t / T; cx, cy = 143, 190; r = 113 + R(3 * min(1, u)); nod = R(4 * ease(u)); n = 3.3 + u / .08; k = np.clip(n - np.arange(10), 0, 1) * (1 + .10 * np.sin(t * 6 + np.arange(10) * 2.2) * (np.arange(10) < n - 1)) ; k = np.minimum(1, k * .95)
    bg = compose([(got('pale', F._pale), 0, 0, 1.)] + F.box_(t, (-46, 28, 212, 340), (-150, 22, 270, 420), 1, 0)[1:])
    B, G = hair(cx, cy, 112, 131); D = [wheel(0, q, cx, cy) for q in range(113, 117)][r - 113]; d = far(*spots(0, 0, r, cx, cy + nod)); g = glow_(k, d, 68); img = blit(bg, B, 0, nod, .8 + .5 * g); img = lit(img, D, k, d, r, 0, nod, .74 + .16 * u + .20 * g); img = blit(img, G, 0, nod, .9 + .4 * g)
    out = np.hypot(XX - cx, YY - cy - nod) > r * .3; w = glow_(k, d, 115); img = warm(img, .16 * w * out)
    s = (0, 1, 0, 0, 1, 0, 0, 0, 1, 1)[int(t * 11) % 10]; A = wren.phone_hold(); x, y = -36 + R(3 * go(u, 0, .8)), -10 + s; shade(img, A, x + 5, y + 7, .5); gh = glow_(k, d, 160); img = blit(img, A, x, y, np.clip(.50 + .55 * gh, 0, 1.12)); a, b = cut(A, x, y); m = np.zeros((H, W), bool); m[a] = A.m[b] > 0
    img = np.where(m[..., None], warm(img, .20 * gh), img); img[296:] = (img[296:] * (1 - .35 * np.clip((YY[296:] - 296) / 20, 0, 1) * (XX[296:] > 30))[..., None]).astype(np.uint8)
    return F.motes(drop(img, 236, 262, t - .9), t)

# ------------------------------------------------------------------ dial: she bends down to him and listens
def woods_(): return got('woods', lambda: [wide.sky(), wide.woods(0), wide.woods(1)])
def tilted(deg): return got(('tilt', deg), lambda: ([lean(L, -deg, 146, 168) for L in hair(146, 168, 84, 106)], [wren.tilt(L, deg, 146, 168) for L in wheel(0, 88, 146, 168)]))
def dial(t, T):
    u = t / T; s = t - CAME * T; e = go(t, -.5, 1.7); sad = go(u, .36, .46) - go(s, -.15, .35); deg = R(2 * (1 + 7 * e + 2 * sad)) / 2; [tilted(i / 2) for i in range(1, 21)] if ('tilt', deg) not in _c else 0
    dy = R(-22 * (1 - e) + 7 * sad + 1.4 * np.sin(t * 1.3)); k = np.clip(s / .075 - np.arange(10), 0, 1); k = k * (.93 + .07 * np.sin(t * 4 + np.arange(10))); near = go(s, 0, 1.)
    sk, w0, w1 = woods_(); img = compose([(sk, 0, -90, .8), (w0, -R(3 * u), 0, .9), (w1, -R(7 * u), 0, .85)] + fogs(t, .85)); B, G = tilted(deg)[0]; D = tilted(deg)[1]
    d = far(*spots(0, -deg, 88, 146, 168 + dy)); g = glow_(k, d, 64); w = glow_(k, d, 160); img = warm(img, .16 * w); f = .72 + .10 * np.clip(1 - np.hypot(XX - 120, YY - 60) / 200, 0, 1)
    img = blit(img, B, 0, dy, f + .5 * g); img = lit(img, D, k, d, 88, 0, dy, f + .06 + .2 * g); img = blit(img, G, 0, dy, f + .1 + .5 * g); img = warm(img, .13 * glow_(k, d, 86) * (np.hypot(XX - 146, YY - 168 - dy) > 30))
    j = (0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0)[int(t * 9) % 11] * (s < 0); A = wren.phone_hold(); x, y = -34, R(-28 + 46 * (1 - go(t, -.2, 1.3)) + 1.2 * np.sin(t * 1.7)) + j; shade(img, A, x + 6, y + 8, .55); img = blit(img, A, x, y, np.clip(.66 + .42 * w, 0, 1.12)); a, b = cut(A, x, y); m = np.zeros((H, W), bool); m[a] = A.m[b] > 0; img = np.where(m[..., None], warm(img, .15 * w), img)
    for X, Y, a, per in ((62, 330, .7, 2.3), (231, 300, 1.8, 2.9)): drop(img, X, Y, (t - a) % per if t > a - .5 else -9); drop(img, X, Y, (t - a) % per - per)
    return F.motes(img, t, 9, 10 + 8 * (near > .5))

# ------------------------------------------------------------------ note
def writing(rows, xh, w=1.9, seed=5):   # Edith's hand, as in the film's log (01_the_passenger/reading.py: only its letters and its pencil) -> how much pencil on every pixel
    src = open(os.path.join(_d, '../../horror_long/01_the_passenger/reading.py')).read(); i = src.index('\n_o'); g = dict(np=np, R=wren, Image=Image, ImageDraw=ImageDraw, PAD=PAD); exec(src[i:src.index('\ndef bow')].split('\n# ------')[0], g)
    g['CAP'].update(B=[[(.15, 2), (.1, 0)], [(.05, 1.95), (.7, 2), (.8, 1.5), (.3, 1.1), (.9, .9), (.9, .2), (.4, 0), (.08, .05)]], C=[[(1.05, 1.65), (.7, 2), (.2, 1.5), (.1, .6), (.5, 0), (1.1, .35)]]); g['ABC']['c'] = [(.16, .62), (.34, .97), (.68, .86), (.36, .98), (.12, .55), (.24, .08), (.56, .02), (.95, .25)]; r = np.random.default_rng(seed)
    return g['pencil'](Layer().m.shape, [[(x + a * xh, y - b * xh) for a, b in q] for x, y, s in rows for q in g['words'](s, r, .06)[0]], w)
PX0, PX1, PY0, PY1 = 16, 252, 50, 284
ROWS = [(34, 106, 'Gone to'), (34, 157, 'fetch her.'), (34, 208, 'Back soon.'), (84, 256, 'E. Crane')]
@cached
def page():
    L = Layer(); sp = L.m.shape; n, f = blobs(sp, 21, 34, 3), blobs(sp, 22, 9, 2); tear = PY0 + 4 + 5 * np.sin(L.xx * .05 + 1) + 3 * np.sin(L.xx * .16) + 2 * np.sin(L.xx * .5) + 2 * np.sign(np.sin(L.xx * .9)); k = L.rect(PX0, PY0 - 14, PX1 - PX0, PY1 - PY0 + 14) & (L.yy >= tear) & ~(L.xx - PX0 + PY1 - L.yy < 9 + 2 * f) & (L.xx < PX1 - 1.5 * (f > .4))
    L.put(grow(k) & ~k, 'void', S(2)); L.put(k, 'paper', np.clip(.80 + .03 * n, 0, .93)); near = k & (L.yy < tear + 5 + 2 * f); L.put(near, 'white', S(6)); L.put(k & (L.yy < tear + 2), 'white', S(7))
    for y in range(110, 280, 51): step(L, k & (L.yy == y + 1), -1)   # the lines of the log
    for x, y, a, b in ((214, 86, 46, 34), (30, 246, 44, 40), (190, 268, 60, 22)):   # dried water, with darker rims
        d = np.hypot((L.xx - x) / a, (L.yy - y) / b) + .10 * n; q = k & (d < 1); step(L, q, -.55); step(L, q & (d > .94), -.9)
    step(L, k & ((np.abs(L.xx - 134 - 2 * np.sin(L.yy / 30)) < 1) | (np.abs(L.yy - 168) < 1)), -1); step(L, k & (np.abs(L.yy - 170) < 1), .6)   # it was folded
    c = writing(ROWS, 16.5); L.put(k & (c > .30), 'near', S(5)); L.put(k & (c > .55), 'near', S(2)); return L
@cached
def smear():   # mud on it, thick over the words, thin at the top
    L = Layer(); sp = L.m.shape; b, g = blobs(sp, 41, 40, 3), blobs(sp, 42, 8, 2); p = page().m; k = (np.hypot((L.xx - 140) / 112, (L.yy - 178) / 84) + .30 * b + .06 * g < 1) & (p > 0); L.put(sh(k, 1, 2) & ~k & (p > 0), 'paper', S(3)); L.put(k, 'wood2', np.clip(.52 + .11 * g + .07 * b, .1, .8)); L.rim(k, -1, -1, .16, -.16); q = k & (g > .8); L.put(q & ~sh(q, 1, 1), 'metal', S(5)); return L
def bed(seed, n, big): return got(('bed', seed), lambda: art('pwoods', 'mud', seed, n, big))
def wipe_note(q): return 212 - 150 * (.5 - .5 * np.cos(q * 5 * np.pi)), 104 + 148 * q
def note(t, T):
    u = t / T; P, M = got('page', page), got('smear', smear); e = got('swept_n', lambda: np.where(YY < 92, np.minimum(swept(wipe_note, 56, 40, 43), .15), swept(wipe_note, 56, 40, 43))); a, b = WIPE * T, (WIPE + .24) * T; q = float(np.clip((t - a) / (b - a), 0, 1)); h = go(t, b + .48, b + 1.0); up_ = go(t, b + .8, b + 1.6)
    s = (0, 1, 0, 0, 0, 1, 0)[int(t * 8) % 7] * (h > .9); dy = -R(4 * up_) + s; li = (.80 + .16 * np.clip(1 - np.hypot(XX - 90, YY - 60) / 380, 0, 1) + .012 * np.sin(t * 3)).astype(np.float32)
    img = compose([(bed(11, 60, 17), 0, 0, .92)]); w = np.sin(XX / 13 + YY / 5 + t * 1.6) * np.sin(YY / 9 - t); m = (got(('bed', 11), None).m[PAD:PAD + H, PAD:PAD + W] == MATS['fog2']) & (w > .55); img[m] = np.minimum(255, img[m] + np.array((18, 30, 34), np.uint8))
    d = 4 + R(5 * up_); shade(img, P, d, d + 2, .42); Hu, Ho = wren.hand_strip('under'), wren.hand_strip('over'); hx, hy = R(-104 + 200 * (1 - h)), R(102 + 60 * (1 - h)) + dy
    if h > 0: blit(img, Hu, hx, hy, .84)
    img = blit(img, P, 0, dy, li + .10); img = blit(img, masked(M, e <= (q if t > a else -1)), 0, dy, li)
    k = P.m[PAD:PAD + H, PAD:PAD + W] == MATS['paper']; g = sh(k, 0, dy) & (np.abs(XX + YY * .5 - 60 - 330 * ((t * .23 + .2) % 1.25)) < 16) & (BAYER < .5); img[g] = np.minimum(255, img[g] * 1.05 + 5).astype(np.uint8)   # wet paper: a slow gleam
    if h > 0: a_, b_ = cut(Ho, hx, hy); shade(img, Ho, hx - 3, hy + 5, .72); blit(img, Ho, hx, hy, .90)
    if u < WIPE + .36:   # the flat hand: comes, wipes across, back, across, and goes
        x, y = wipe_note(q); o = 210 * (1 - go(t, -.35 * a, a) + go(t, b, b + .45)); Hf = got('palm', palm_); hx, hy = R(x - PALM[0] + o), R(y - PALM[1] + o * .8); shade(img, Hf, hx + 5, hy + 8, .5); blit(img, Hf, hx, hy, .88)
    for i in range(3): v = (t - .9 - 1.3 * i) % 3.9; X, Y = (70, 196, 120)[i], (268, 70, 60)[i]; q_ = np.hypot(XX - X, (YY - Y)) if v < .5 and t > .9 + 1.3 * i else None; img = img if q_ is None else warm(img, (np.abs(q_ - 1 - 13 * v) < 1) * (.5 - v), (220, 236, 240))   # drops from the trees
    return img

# ------------------------------------------------------------------ her shoes: a neat old strap shoe, from above
OUT = [(0, 0), (.10, .015), (.138, .09), (.128, .24), (.118, .38), (.142, .55), (.168, .70), (.158, .84), (.105, .95), (.02, 1.), (-.06, .985), (-.118, .90), (-.142, .76), (-.130, .6), (-.105, .42), (-.112, .25), (-.128, .1), (-.09, .015)]   # (across, + = outer side; along, heel 0 .. toe 1)
IN = [(0, .045), (.078, .07), (.098, .18), (.088, .36), (.066, .50), (0, .555), (-.062, .50), (-.082, .36), (-.092, .18), (-.072, .07)]
def strap(L, x, y, s, a, sd=1, sq=1., high=0):   # s = length, a = where the toe points (degrees, 0 up, clockwise), sd 1 = the right shoe, sq = how flat we look at it, high = px of side wall under it. -> middle of the buckle
    c, n = np.cos(np.radians(a)), np.sin(np.radians(a)); P = lambda v, q: (x + s * (sd * v * c + (q - .5) * n), y + s * sq * (sd * v * n - (q - .5) * c)); G = lambda pts: shape(L, [P(*p) for p in pts]); k = G(OUT)
    if high:
        w = np.logical_or.reduce([sh(k, 0, i) for i in range(high + 3)]); part(L, w, 'void', 5); q = np.logical_or.reduce([sh(k, 0, i) for i in range(high)]); L.put(q, 'coat', S(3)); L.put(q & ~sh(q, 0, -2), 'coat', S(5)); L.put(q & ~k & sh(k, 0, 3) & (blobs(L.m.shape, 8, 14, 2) > -.1), 'fog2', S(4))
    else: part(L, grow(grow(k)), 'void', 5)
    L.put(grow(k) & ~k, 'void', S(1)); g = blobs(L.m.shape, 61, 12, 2); L.put(k, 'coat', S(4)); tone(L, k & ~sh(k, 5, 6), 5); tone(L, k & ~sh(k, -6, -5), 3); step(L, k & (g > .75), 1)
    tone(L, k & G([(.30, .66), (.10, .70), (-.10, .70), (-.30, .66), (-.3, .675), (-.10, .717), (.10, .717), (.30, .675)]), 2)   # seam of the toe cap
    e = k & sh(k, 3, 3) & ~sh(k, 5, 5); L.put(e & sh(k, -9, 0), 'fog1', S(5))   # wet edge towards the light
    q = shape(L, [P(v, z) for v, z in ((-.07, .80), (-.02, .765), (.035, .775), (.05, .82), (.0, .85), (-.05, .855))]); L.put(q & k, 'fog1', S(4)); q2 = shape(L, [P(v, z) for v, z in ((-.05, .80), (-.01, .782), (.02, .79), (.0, .82), (-.03, .825))]); L.put(q2 & k, 'fog1', S(7))
    o = G(IN); L.put(grow(grow(o)) & ~o & k, 'coat', S(6)); L.put(o, 'void', S(1)); i = o & sh(o, R(s * .02), R(s * .035)); L.put(i, 'wood2', S(3)); tone(L, i & sh(i, R(s * .02), R(s * .02)), 4); L.put(o & G([(.12, .34), (.12, .60), (-.12, .60), (-.12, .34)]), 'void', S(1))   # nobody in it
    b = L.poly([P(v, z) for v, z in ((-.118, .395), (0, .425), (.130, .395), (.128, .455), (0, .488), (-.114, .455))]); L.put(sh(b, 1, 3) & o, 'void', S(0)); part(L, b, 'coat', 5); tone(L, b & ~sh(b, 0, 2), 6); tone(L, b & ~sh(b, 0, -1), 3)
    for v in (-.06, -.03, 0): p = P(v, .447); L.put(L.ell(R(p[0]), R(p[1]), 1.2, 1.2), 'void', S(1))
    bx, by = P(.080, .428); bx, by = R(bx), R(by); r = max(4, R(s * .042)); q = L.rect(bx - r, by - r, 2 * r + 1, 2 * r + 1); L.put(grow(q) & ~q, 'void', S(1)); L.put(q, 'glow', S(3)); L.put(q & ~sh(q, 2, 2), 'glow', S(5)); L.put(L.rect(bx - r + 3, by - r + 3, 2 * r - 5, 2 * r - 5), 'void', S(2)); L.put(L.rect(bx - r + 2, by, 2 * r - 2, 2), 'glow', S(5)); return bx, by
SHOE = (130, 172, 190, -11)
@cached
def pit():   # between two roots; it lies in a hollow full of rain water
    L = art('pwoods', 'mud', 33, 26, 18); sp = L.m.shape; b = blobs(sp, 34, 26, 2); d = np.hypot((L.xx - 128) / 74, (L.yy - 176) / 128) + .09 * b; k = d < 1; L.put(k, 'road', np.clip(.20 + .05 * blobs(sp, 35, 9, 2), 0, 1)); L.put(k & (d > .93), 'road', S(3)); L.put(k & (d < .84) & (b < .1), 'fog3', S(3))
    for p in ([(26, 330, 12), (90, 372, 10), (150, 420, 9), (200, 500, 7)], [(40, -40, 15), (22, 60, 17), (30, 150, 16), (14, 250, 18), (24, 350, 20), (-6, 440, 22), (-20, 520, 24)], [(236, -40, 13), (222, 50, 14), (232, 140, 16), (222, 230, 17), (240, 330, 19), (268, 430, 22), (290, 500, 24)]):
        q = np.logical_or.reduce([L.ell(x + 7, y + 9, r, r) for x, y, r in crv(p, False, 14)]); step(L, q, -1.5); tube(L, p, 'wood2', 3, 2.2, (-.6, -.78))
    g = streaks(sp, 36, 5, 22, axis=0); q = L.m == MATS['wood2']; step(L, q & (g > .4), 1); step(L, q & (g < -.4), -1); n = blobs(sp, 37, 9, 2); q &= (n > .45) & (L.xx < 60); L.put(q, 'leaf', S(4)); L.put(q & (n > .75), 'leaf', S(5)); return L
@cached
def shoe_(): L = Layer(); return L, strap(L, *SHOE)
def leaves():   # what lies on it: (x, y, sprite), each one painted once
    r = np.random.default_rng(12); o = []
    for i in range(44):
        x, y = 130 + r.normal(0, 23), 82 + 178 * ((i * .618) % 1); x -= (y - 172) * .19; L = Layer(48, 48); a = r.uniform(0, 6.28); n = r.uniform(30, 43); c, s = np.cos(a), np.sin(a); P = lambda pts: [(24 + (p * c - q * s) * n, 24 + (p * s + q * c) * n) for p, q in pts]; mat, v = (('wood', 4), ('plum', 5), ('wood', 5), ('leaf', 4), ('wood2', 5))[i % 5]
        k = L.poly(P([(-.5, 0), (-.3, .19), (-.12, .15), (.05, .24), (.2, .14), (.5, 0), (.2, -.16), (.02, -.23), (-.14, -.14), (-.3, -.18)])); part(L, k, mat, v); tone(L, k & ~sh(k, 1, 2), v + 1); tone(L, k & ~sh(k, -1, -2), v - 1); tone(L, L.line(P([(-.66, 0), (.42, 0)]), 1) & k, v + 1)
        for p in (-.25, 0, .2): tone(L, (L.line(P([(p, 0), (p + .13, .15)]), 1) | L.line(P([(p, 0), (p + .13, -.15)]), 1)) & k, v - 1)
        o.append((x - 24, y - 24, L))
    return o
def wipe_shoe(q): return 172 - 92 * np.sin(np.pi * min(1, q * 1.15)) + 60 * q, 92 + 178 * q
def shoe(t, T):
    u = t / T; a, b = CLEAR * T, (CLEAR + .26) * T; q = float(np.clip((t - a) / (b - a), 0, 1)); w = got('way_s', lambda: [(z, *wipe_shoe(z)) for z in np.linspace(0, 1, 60)]); S_, (bx, by) = got('shoe', shoe_); gl = np.exp(-((u - .66) / .07) ** 2) + .8 * np.exp(-((u - .88) / .06) ** 2)
    li = (.84 + .22 * np.clip(1 - np.hypot(XX - 100, YY - 120) / 260, 0, 1) + .015 * np.sin(t * 2.3)).astype(np.float32); img = compose([(got('pit', pit), 0, 0, li)]); m = (got('pit', None).m[PAD:PAD + H, PAD:PAD + W] == MATS['fog3']) & (np.sin(XX / 11 + YY / 4 + t * 2) * np.sin(YY / 8 - t * 1.4) > .6); img[m] = np.minimum(255, img[m] + np.array((16, 28, 32), np.uint8))
    shade(img, S_, 7, 9, .45); img = blit(img, S_, 0, 0, li + .06)
    for i, (x, y, L) in enumerate(got('leaves', leaves)):
        z = min(w, key=lambda p: np.hypot(p[1] - x - 24, 1.6 * (p[2] - y - 24)))[0]; s = max(0., t - a - z * (b - a)) if t > a else 0.; f = 1 - np.exp(-3.4 * s); x += (118 + 40 * (i % 3)) * f; y += (26 + 22 * (i % 4)) * f + (0 if s else .8 * np.sin(t * 5 + i) * (i % 4 == 0)); shade(img, L, x + 3, y + 4, .6); blit(img, L, x, y, .94)
    x, y = wipe_shoe(q); o = 200 * (1 - go(t, -.5 * a, a) + go(t, b, b + .5))
    if o < 199: Hf = got('palm', palm_); hx, hy = R(x - PALM[0] + o), R(y - PALM[1] + o * .8); shade(img, Hf, hx + 5, hy + 8, .5); blit(img, Hf, hx, hy, .88)
    img = spark(img, bx - 2, by - 3, gl * (u > CLEAR + .2)); return F.motes(drop(img, 214, 60, t - .7), t, 5, 8)

# ------------------------------------------------------------------ plate
ONE = ([(.18, .22), (.55, 0)], [(.55, 0), (.55, 1)])
FOUR = ([(.72, 1), (.72, 0)], [(.72, 0), (.02, .70)], [(.02, .70), (1, .70)])
PY = 88                   # the film's plate has its middle at y 104
@cached
def stump():   # what is left of the pole: the plate, and over it the place where it broke
    L = art('pwoods', '_bark', '41', dy=PY, put=dict(NUM={'4': FOUR, '1': ONE})); X = L.xx; r = np.random.default_rng(12).integers(0, 30, 90); c = np.clip((X + PAD) // 6, 0, 89).astype(int); top = 70 + r[c] + (X % 6) * 1.7 + .12 * np.abs(X - 90); L.m[L.yy < top] = 0; k = L.m > 0; f = blobs(L.m.shape, 9, 12, 2); g = streaks(L.m.shape, 61, 4, 17, axis=0); q = k & (L.yy < top + 20 + 9 * f); L.put(q, 'wood2', np.clip(.70 + .13 * g - .0013 * np.abs(X - 90), 0, 1)); L.put(q & (X % 6 < 1), 'void', S(2)); L.put(grow(k) & ~k, 'void', S(2))
    q = k & (f > .74 - .0012 * (L.yy - 330)) & (L.yy > 330) & (L.m == MATS['wood2']); L.put(q, 'leaf', S(3)); L.put(q & sh(q, 1, 2), 'leaf', S(4)); return L
@cached
def muck():
    L = Layer(); sp = L.m.shape; b, g = blobs(sp, 51, 34, 3), blobs(sp, 52, 7, 2); k = np.hypot((L.xx - 135) / 100, (L.yy - 104 - PY) / 66) + .26 * b + .05 * g < 1
    for x, y, n in ((74, 226, 60), (112, 236, 84), (160, 232, 50), (196, 224, 70)): k |= L.line([(x, y), (x + 1, y + n)], 5) | L.ell(x + 1, y + n, 3.6, 5)   # it runs down
    L.put(sh(k, 2, 3) & ~k, 'void', S(3)); L.put(k, 'wood2', np.clip(.52 + .11 * g + .05 * b, .1, .8)); L.rim(k, -1, -1, .18, -.16); q = k & (g > .8); L.put(q & ~sh(q, 1, 1), 'metal', S(5)); return L
def wipe_plate(q): return 212 - 150 * (.5 - .5 * np.cos(q * 2 * np.pi)), 160 + 56 * q + 14 * np.sin(np.pi * q)
def plate(t, T):
    u = t / T; a, b = .06 * T, SEEN * T - .22; q = float(np.clip((t - a) / (b - a), 0, 1)); e = got('swept_p', lambda: swept(wipe_plate, 50, 42, 53)); sk, w0, w1 = woods_(); li = (.92 + .20 * np.clip(1 - np.hypot(XX - 110, YY - 170) / 210, 0, 1)).astype(np.float32)
    img = compose([(sk, 0, 0, .8), (w0, R(2 - 4 * u), 0, 1.), (w1, R(4 - 8 * u), 0, .95)] + fogs(t, .95)); img = blit(img, got('stump', stump), 0, 0, li); img = blit(img, masked(got('muck', muck), (e <= q) & (t > a)), 0, 0, li); r = np.random.default_rng(4); c = RAMP[MATS['wood2']]
    for z, p, n, v in r.random((26, 4)):   # crumbs of mud
        s = t - a - z * (b - a); x, y = wipe_plate(z); x += 70 * p - 36; y = int(y + 14 + 260 * max(0, s) ** 2); x = int(x); n = 2 + int(3 * n)
        if s > 0 and y < H - 6: img[y:y + n - 1, max(0, x):x + n] = c[2]; img[y, max(0, x):x + n - 1] = c[4]
    g = (np.abs(XX - 135) < 74) & (np.abs(YY - 104 - PY) < 44) & (np.abs(XX + YY * .5 - (120 + 260 * go(u, SEEN + .06, .98))) < 9) & (BAYER < .6) & (u > SEEN + .06); img[g] = np.minimum(255, img[g] * 1.1 + 22).astype(np.uint8)   # light runs over the wet tin
    x, y = wipe_plate(q); o = 215 * (1 - go(t, -.24 * T, a) + go(t, b, b + .42))
    if o < 214: Hf = got('palm', palm_); hx, hy = R(x - PALM[0] + o), R(y - PALM[1] + o * .8); shade(img, Hf, hx + 5, hy + 7, .5); blit(img, Hf, hx, hy, .92)
    return drop(drop(img, 92, 236, t - 1.05), 178, 236, t - 1.6)

# ------------------------------------------------------------------ edith: where the dial was
EZ, EX, EY = 1.42, 135, 276          # size, middle, the pit of her neck
def lady(): fr = (EZ, EX + 105, EY, 0); return [art('edith', '_back', *fr, True), art('edith', '_face', *fr), art('edith', '_front', *fr)]   # her head without eyes and mouth
def talk_(t): return (0, 1, 2, 1, 0, 1, 2, 2, 1, 0, 1, 1)[int(t * 8) % 12] if .15 < t < 2.5 else 0
@cached
def haze(): L = Layer(); b = blobs(L.m.shape, 71, 70, 3); L.put(L.m == 0, 'fog1', np.clip(.80 - .0012 * L.yy - .20 * np.clip(np.hypot((L.xx - 135) / 170, (L.yy - 170) / 250), 0, 1) + .09 * b, .1, .95)); return L
def edith(t, T, mouth=None):
    u = t / T; o = int((mouth or talk_)(t)); lid = 'shut' if 0 <= t - .56 * T < .10 else 'half' if 0 <= t - .56 * T < .17 else None; br = R(.8 + .8 * np.sin(t * 2.1)); hd = R(1.4 * np.sin(t * 1.1 + .4))
    [got(('look', q, l), lambda: art('edith', '_look', EZ, EX + 105, EY, 0, 'sorry', q, 0, 0, l, put=dict(MOODS=dict(sorry=(1, 5, 'soft', 'kind'))))) for q in range(3) for l in (None, 'half', 'shut')]; bk, fc, fro = got('lady', lady); bod, col = got('body', lambda: (art('edith', '_body', EZ, EX + 105, EY), art('edith', '_collar', EZ, EX + 105, EY)))
    img = compose([(got('haze', haze), 0, 0, 1.), (woods_()[1], R(3 - 6 * u), 0, 1.25)] + fogs(t + 20, 2.4)); d = np.hypot((XX - 135) / 1., (YY - 150) / 1.12); img = warm(img, .95 * np.clip(1.1 - d / (215 + 5 * np.sin(t * 1.4)), 0, 1), (246, 206, 146), 9, 1)
    a = u / .5
    if a < 1:   # the ten lights of the dial go out into the fog
        r = 98 + 34 * a; img = warm(img, (1 - a) * np.clip(1 - far((EX + r * np.sin(HOLES)).astype(np.float32), (160 - r * np.cos(HOLES) - 22 * a).astype(np.float32)).min(0) / (23 + 12 * a), 0, 1), (255, 128, 34))
    li = (.90 + .22 * np.clip(1 - np.hypot(XX - 70, YY - 120) / 230, 0, 1) + .012 * np.sin(t * 2.6)).astype(np.float32); lo = (li * np.clip(1.06 - (YY - 290) / 420, .6, 1)).astype(np.float32); keep = img.copy()
    for L, dy, l in ((bod, br, lo), (bk, hd, li), (fc, hd, li), (got(('look', o, lid), None), hd, li), (fro, hd, li), (col, br, lo)): blit(img, L, 0, dy, l)
    v = np.clip((YY - 352 + 10 * np.sin(XX / 26 + t * .9) + 5 * np.sin(XX / 9 - t * 1.3)) / 84, 0, 1); img = np.where((BAYER < v)[..., None], keep, img)   # below, she is only fog
    if lid is None:   # wet eyes
        for sd in (-1, 1):
            x, y = R(EX + sd * 22.5 * EZ), R(EY + (106 + 6.6 - 186) * EZ) + hd
            for z in range(-9, 10): q = y - (abs(z) > 5) - (abs(z) > 8); img[q:q + 2, x + z] = ((250, 252, 246), (196, 218, 226))[int(z + t * 5) % 7 > 3]
            img[y - 5:y - 3, x + 3:x + 6] = (255, 246, 226)
    img = warm(img, .10 * np.clip(1 - d / 190, 0, 1), (255, 196, 120))
    for i, (p, q, z, w) in enumerate(np.random.default_rng(6).random((16, 4))): x, y = int(p * W + 9 * np.sin(t * (.4 + z) + 7 * w)) % W, int((q * 420 - (9 + 12 * z) * t) % 420); img[y:y + 1 + (z > .6), x] = (255, 236, 190)
    return img

# ------------------------------------------------------------------ shoes: side by side
GY = 212
@cached
def moss():
    L = Layer(); sp = L.m.shape; b, g = blobs(sp, 81, 36, 3), blobs(sp, 82, 7, 2); e = GY + 6 * np.sin(L.xx / 37 + 1) + 3 * np.sin(L.xx / 11); k = L.yy > e; L.put(k, 'leaf', np.clip(.72 - .0010 * (L.yy - GY) + .10 * b + .10 * g, .1, .92)); L.put(k & (g > .62), 'grass', np.clip(.70 - .0014 * (L.yy - GY), 0, 1)); L.put(k & (g < -.80), 'leaf', S(2))
    r = np.random.default_rng(83)
    for _ in range(420):   # moss is short: small dabs that get larger towards us
        x, y = r.integers(-PAD, W + PAD), GY + 4 + 270 * r.random() ** 1.2; n = 1 + int((y - GY) / 70); v = .74 - .0014 * (y - GY) + r.normal(0, .06); L.put(L.rect(x, y, n + 1, n) & k, 'grass' if r.random() < .3 else 'leaf', float(np.clip(v, .1, .9))); L.put(L.rect(x, y + n, n + 1, 1) & k, 'leaf', S(1))
    tufts(L, -20, 290, lambda x: GY + 8 + 6 * np.sin(x / 37 + 1) + 3 * np.sin(x / 11), 'grass', 84, 3, 9, .5, 3); return L
@cached
def pair():
    L = Layer(); q = [strap(L, 135 + sd * 38, 240, 182, 180 + sd * 3, -sd, .62, 11) for sd in (-1, 1)]; return L, q
def shoes(t, T):
    u = t / T; P, B = got('pair', pair); f = 1 - .45 * go(u, .2, 1); sk, w0, w1 = woods_(); up_ = 70 * ease(u * .9)
    img = compose([(got('haze', haze), 0, 0, .92), (w0, 0, -40, 1.2)] + fogs(t + 40, 2.4)); d = np.hypot((XX - 135) / 1.0, (YY - 150 + up_) / 1.5); img = warm(img, f * np.clip(1.05 - d / 170, 0, 1), (250, 212, 150), 9, 1)
    li = (.78 + .40 * f * np.clip(1 - np.hypot((XX - 135) / 1.3, YY - 235) / 190, 0, 1)).astype(np.float32); img = blit(img, got('moss', moss), 0, 0, li); s = np.clip(1.25 - np.hypot((XX - 139) / 92, (YY - 268) / 50), 0, 1); img = (img * (1 - .62 * np.floor(np.minimum(1, s * 1.8) * 4 + BAYER * .9) / 4.9)[..., None]).astype(np.uint8); img = blit(img, P, 0, 0, li + .12)
    img = warm(img, .20 * f * np.clip(1 - np.hypot(XX - 135, (YY - 226) / .8) / 120, 0, 1), (255, 206, 130))
    w = np.zeros((H, W), np.float32)
    for i in range(5):   # warm wisps go up from them
        a = (t * .30 + i * .23) % 1.2; x = 135 + 34 * np.sin(i * 2.4) + 12 * np.sin(t * .9 + i * 2 + a * 3); y = 205 - 190 * a; w += np.sin(np.pi * min(1, a / 1.2)) * np.clip(1 - np.hypot((XX - x - 7 * np.sin(YY / 17 + t + i)) / (15 + 22 * a), (YY - y) / 52), 0, 1)
    img = warm(img, .26 * f * w, (255, 232, 180), 6, .8)
    for p, q, z, w in np.random.default_rng(8).random((22, 4)): x, y = int(135 + (p - .5) * 170 + 8 * np.sin(t * (.6 + z) + 7 * w)), int((q * 260 - (16 + 22 * z) * t) % 260); img[y:y + 1 + (z > .6), x] = (255, 236, 186)
    for i, (x, y) in enumerate(B): img = spark(img, x, y, .55 * np.exp(-((u - .34 - .2 * i) / .09) ** 2), 14)
    return img

SHOTS = dict(call=2.0, note=4.6, shoe=2.4, plate=2.0, dial=5.4, edith=3.0, shoes=2.0)
if __name__ == '__main__':   # python3 dial.py [names]: sheets, checks, time
    import time; O = '/tmp/claude-0/s/087405508710/scratchpad/p9/dial'; os.makedirs(O, exist_ok=True)
    for n in sys.argv[1:] or SHOTS:
        f, T = globals()[n], SHOTS[n]; b = time.time(); f(0, T); b0 = time.time() - b; a, c = [], []
        for i in range(round(T * FPS)): b = time.time(); a.append(f(i / FPS, T)); c.append(time.time() - b)
        for i in (0, len(a) // 2, len(a) - 1): assert a[i].shape == (H, W, 3) and a[i].dtype == np.uint8 and np.array_equal(a[i], f(i / FPS, T)), n
        assert all((p != q).any() for p, q in zip(a, a[3:])), n; f(.6 * T, T * 1.3); m = [p.mean() for p in a]; j = max(abs(p - q) for p, q in zip(m, m[1:])); assert j < 5, (n, 'the whole picture jumps', j)
        print(n, 'first %.1f s' % b0, 'ms mean %.0f max %.0f' % (1000 * np.mean(c), 1000 * max(c)), 'light %.0f..%.0f step %.1f' % (min(m), max(m), j)); save(np.hstack([a[round(q * (len(a) - 1))] for q in (0, .2, .4, .6, .8, 1)]), f'{O}/{n}.png', 1); [save(a[round(q * (len(a) - 1))], f'{O}/{n}_{i}.png', 2) for i, q in enumerate((0, .5, 1))]
