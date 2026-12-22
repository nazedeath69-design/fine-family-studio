# Wren's close-ups and the notebook. POV = we look down at the open book in his hands; REV = we look at him over its cover.
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from engine.wpx import *
import types
R = tall('wren'); CC = tall('counter_close'); S = R.S; tone, step, part, tube, shape, strand, grow, lock = R.tone, R.step, R.part, R.tube, R.shape, R.strand, R.grow, R.lock
wide = lambda f, **k: types.FunctionType(f.__code__, {**f.__globals__, 'H': H, 'W': W, 'XX': XX, 'YY': YY, 'BAYER': BAYER, **k}, f.__name__, f.__defaults__)   # a tool of the Shorts, on our canvas
smoke = wide(CC.smoke)
def mist(img, x, y, age, life=1.5, a=.46, skip=False):   # his breath from the Shorts, worked out only in the window it can reach
    if not 0 <= age < life: return img
    q = slice(max(0, int(y) - 56), max(1, int(y) + 32)), slice(max(0, int(x) - 32), max(1, int(x) + 84)); xx = XX[q]
    if not xx.size: return img
    out = img.copy(); out[q] = wide(R.mist, XX=xx, YY=YY[q], BAYER=BAYER[q], H=xx.shape[0], W=xx.shape[1])(img[q], x, y, age, life, a, skip if skip is False else skip[q]); return out
def motes(img, t, n=12, seed=4):   # dust in the lamp light
    for a, b, c, e in np.random.default_rng(seed).random((n, 4)): x, y = int((a * W + 6 * np.sin(t * (.4 + c) + 9 * e) + 4 * t) % W), int((b * H - 5 * t * (c + .3)) % H); img[y, x] = np.minimum(255, img[y, x] * .5 + np.array((120, 96, 58)) * (.6 + .4 * np.sin(t * 1.3 + 7 * e)))
    return img
_m = {}
def lay(fn, *a):   # painted layers stay in memory
    k = (fn, a)
    if k not in _m: _m[k] = fn(*a)
    return _m[k]
def at(L, dx, dy): o = Layer.__new__(Layer); o.__dict__ = dict(L.__dict__); o.m, o.s, o.e = (sh(q, int(dx), int(dy)) for q in (L.m, L.s, L.e)); return o
def moved(fn, dx, dy, *a):   # big slides are baked in: compose() only slides by PAD
    dx, dy = int(round(dx)), int(round(dy)); return (lay(fn, *a), dx, dy) if abs(dx) <= PAD and abs(dy) <= PAD else (at(lay(fn, *a), dx, dy), 0, 0)
def ramp(t, a, b): return float(ease((t - a) / max(1e-3, b - a)))
def flick(t): return 1 + .02 * np.sin(t * 9) + .012 * np.sin(t * 23)

# ------------------------------------------------------------------ handwriting: every word is ONE curved stroke, like a real pencil. x-height 1, y up
_o = [(.85, .82), (.5, 1), (.1, .6), (.15, .1), (.48, .02), (.85, .6)]
ABC = dict(a=_o + [(.92, .98), (.88, .25), (1.08, 0), (1.32, .25)], b=[(.15, .5), (.55, 1.8), (.42, 2.1), (.24, 1.7), (.2, .3), (.5, 0), (.85, .4), (.75, .9), (.55, .75), (1.05, .8)], c=[(.75, .78), (.5, 1), (.12, .6), (.17, .1), (.5, 0), (.92, .28)],
 d=_o + [(1., 2.1), (.9, .3), (1.08, 0), (1.32, .25)], e=[(.05, .32), (.70, .60), (.68, .97), (.36, 1.03), (.10, .52), (.28, .02), (.66, .04), (1., .32)], f=[(.1, .3), (.58, 1.6), (.52, 2.1), (.3, 1.9), (.25, .5), (.2, -.9), (.42, -.8), (.36, -.05), (.85, .3)],
 g=_o + [(.9, .95), (.8, -.6), (.5, -1.05), (.22, -.75), (.8, -.1), (1.25, .25)], h=[(.1, .4), (.5, 1.7), (.4, 2.1), (.2, 1.6), (.15, .02), (.22, .55), (.6, 1), (.85, .75), (.8, .2), (.98, 0), (1.22, .25)], i=[(.3, .98), (.25, .3), (.4, 0), (.68, .25)],
 j=[(.4, .95), (.35, -.6), (.1, -1), (-.1, -.7), (.4, -.1), (.75, .25)], k=[(.1, .4), (.5, 1.7), (.4, 2.1), (.2, 1.6), (.15, .02), (.2, .55), (.65, 1), (.7, .7), (.3, .5), (.7, .05), (1.05, .25)], l=[(.1, .4), (.5, 1.7), (.4, 2.1), (.2, 1.6), (.2, .3), (.4, 0), (.7, .25)],
 m=[(.1, .92), (.15, .02), (.3, .7), (.55, 1), (.66, .7), (.65, .02), (.8, .7), (1.05, 1), (1.2, .7), (1.16, .2), (1.34, 0), (1.56, .25)], n=[(.1, .92), (.15, .02), (.32, .7), (.6, 1), (.76, .7), (.72, .2), (.9, 0), (1.12, .25)],
 o=[(.6, .98), (.2, .8), (.1, .3), (.4, 0), (.76, .3), (.76, .8), (.5, .98), (.75, .84), (1.05, .84)], p=[(.15, .95), (.18, .2), (.05, -1), (.16, .2), (.42, .95), (.76, .8), (.7, .2), (.35, .02), (.7, 0), (1., .25)], q=_o + [(.9, .95), (.85, -1), (1.05, -.7), (1.2, .2)],
 r=[(.08, .6), (.24, 1.12), (.36, .9), (.62, .92), (.55, .3), (.7, 0), (.92, .25)], s=[(0, .12), (.30, .7), (.44, 1.16), (.50, .72), (.66, .34), (.42, -.02), (.10, .10), (.5, .0), (.96, .25)], t=[(.1, .4), (.4, 1.7), (.3, .4), (.45, 0), (.76, .25)],
 u=[(.1, .95), (.12, .3), (.35, 0), (.65, .4), (.76, .98), (.72, .25), (.9, 0), (1.15, .25)], v=[(.1, .95), (.3, .1), (.42, .02), (.7, .7), (.68, .98), (.98, .85)], w=[(.1, .95), (.15, .2), (.36, 0), (.56, .6), (.6, .95), (.6, .2), (.8, 0), (1.05, .6), (1., .98), (1.3, .85)],
 x=[(.1, .9), (.3, .8), (.6, .1), (.9, .2)], y=[(.1, .95), (.12, .3), (.35, .05), (.65, .4), (.76, .98), (.65, -.6), (.35, -1.05), (.1, -.75), (.7, -.1), (1.1, .25)], z=[(.1, .9), (.6, .95), (.1, .05), (.8, .1)])
CAP = dict(A=[[(0, 0), (.5, 1.2), (.95, 2), (1.1, 0), (1.25, .15)], [(.3, .75), (1.05, .8)]], E=[[(1, 1.8), (.5, 2), (.3, 1.5), (.7, 1.1), (.2, .7), (.25, .1), (.7, 0), (1.2, .4)]], F=[[(.2, 1.9), (1.2, 2)], [(.55, 1.95), (.45, .2), (.2, 0)], [(.3, 1), (.95, 1.05)]], G=[[(1, 1.7), (.6, 2), (.1, 1.2), (.4, 0), (1, .5), (.95, .9), (.6, .9)]],
 H=[[(.2, 2), (.12, 0)], [(1, 2), (.92, 0), (1.15, .1)], [(.15, 1), (1, 1.05)]], I=[[(.75, 1.9), (.3, 2), (.45, 1.6), (.4, .3), (.1, 0), (-.05, .25)]], M=[[(0, 0), (.25, 1.95), (.6, .4), (1.15, 1.95), (1.25, .1), (1.5, .15)]], N=[[(0, 0), (.2, 1.95), (.85, .1), (1, 2)]], S=[[(1, 1.7), (.6, 2), (.3, 1.5), (.9, .7), (.6, 0), (.1, .25)]],
 T=[[(0, 1.85), (.5, 2), (1.25, 1.95)], [(.65, 1.95), (.55, .2), (.25, 0)]], W=[[(0, 2), (.25, 0), (.7, 1.5), (.95, 0), (1.45, 2)]], Y=[[(.1, 2), (.2, 1.2), (.6, 1.1), (.95, 2), (.7, -.2), (.3, -.5)]], Q=[[(1, 1.7), (.6, 2), (.1, 1.2), (.4, 0), (1, .5), (.95, 1.5), (.7, 2)], [(.6, .5), (1.2, -.1)]])
CAP['1'] = [[(.2, 1.5), (.5, 1.9), (.4, 0)]]; CAP['3'] = [[(.1, 1.7), (.5, 2), (.8, 1.5), (.35, 1.1), (.85, .5), (.4, 0), (0, .3)]]
MARK = {'.': [[(.15, 0), (.25, .08)]], ',': [[(.2, .1), (.05, -.35)]], "'": [[(.25, 2.3), (.05, 1.5)]], '?': [[(.1, 1.7), (.5, 2), (.75, 1.5), (.4, .9), (.38, .5)], [(.36, .05), (.44, .1)]]}
def words(text, r, mess=0., scrawl=0.):   # -> strokes in x-height units, joined letter to letter; scrawl squashes the shapes until nobody can read them
    out = []; x = 0.
    for word in text.split(' '):
        run = []; dots = []; dy = r.normal(0, .10 * mess)
        for ch in word:
            k = 1 + r.normal(0, .05 + .10 * mess); v = 1 + r.normal(0, .04 + .10 * mess); dy += r.normal(0, .05 * mess); J = lambda pts: [(x + a * k * .86, dy + b * v * (1 - scrawl * .45 * (b < 1.2)) + r.normal(0, .02 + .05 * mess + .12 * scrawl)) for a, b in pts]
            if ch in ABC:
                g = ABC[ch]; run += J(g)
                if ch in 'ij': dots.append(J([(.42, 1.5), (.5, 1.56)]))
                if ch == 't': dots.append(J([(-.05, 1.12), (.75, 1.26)]))
                if ch == 'x': dots.append(J([(.75, .95), (.05, 0)]))
                x += g[-1][0] * k * .86
            else:
                if run and ch not in "'": out.append(run); run = []
                g = CAP.get(ch) or MARK[ch]; (dots if ch in MARK else out).extend(J(q) for q in g); x += (max(p[0] for q in g for p in q) + .12) * .86 * k * (ch not in "'")
        if run: out.append(run)
        out += dots; x += .85 + r.normal(0, .12 * mess)
    return out, x
def pencil(shape_, strokes, w=1.25):   # strokes in screen pixels -> how much of every pixel the pencil covers (0..1)
    im = Image.new('L', (shape_[1] * 4, shape_[0] * 4)); d = ImageDraw.Draw(im); q = lambda p: ((p[0] + PAD) * 4 + 2, (p[1] + PAD) * 4 + 2)
    for s in strokes:
        c = [q(p) for p in (R.crv(s, False, 6) if len(s) > 2 else s)]; d.line(c, fill=255, width=round(w * 4), joint='curve')
        for e in (c[0], c[-1]): d.ellipse([e[0] - w * 2, e[1] - w * 2, e[0] + w * 2, e[1] + w * 2], fill=255)
    return np.array(im, np.float32).reshape(shape_[0], 4, shape_[1], 4).mean((1, 3)) / 255

# ------------------------------------------------------------------ the open book from above
GX, PW, PY0, PY1, LS, XH = 240, 176, 24, 234, 20, 8.4   # gutter, page width, page top and bottom, line spacing, x-height
def bow(u): return -9 * np.sin(np.pi * np.clip(u, 0, 1) ** .62)
def base_y(side, n, x): return PY0 + 34 + n * LS + bow((x - GX) * side / PW)
def paper(L, side, seed, old=0.):   # one page, blank and ruled; old = thaw stains
    u = (L.xx - GX) * side / PW; b = bow(u).round(); k = (u > 0) & (u <= 1) & (L.yy >= PY0 + b) & (L.yy <= PY1 + b)
    s = .845 - .50 * np.exp(-u * 15) - .13 * np.exp(-u * 4) - .10 * np.clip(u - .55, 0, 1) - .03 * (L.yy - 130) / 100; n = blobs(L.m.shape, seed, 44, 2); f = blobs(L.m.shape, seed + 9, 15, 2)
    ed = np.minimum(np.minimum(L.yy - PY0 - b, PY1 + b - L.yy), (1 - u) * PW); s = s + .03 * n - .10 * np.clip(1 - ed / (9 + 5 * f), 0, 1); L.put(k, 'paper', np.clip(s, .1, 1))
    q = blobs(L.m.shape, seed + 30, 60, 2)
    if old: q = q + .10 * f - .5 * np.clip(1 - ed / 40, 0, 1) * old; j = k & (q < -.52); L.add(j, -.06); L.add(j & ~(sh(j, 1, 0) & sh(j, -1, 0) & sh(j, 0, 1) & sh(j, 0, -1)), -.07)   # one tide mark round the damp edges
    for i in range(9): L.add(k & ((L.yy - b).astype(int) == PY0 + 36 + i * LS) & (u > .015), -.115)
    L.add(k & ((L.yy == PY0 + b) | (u * PW > PW - 1)), .08); return k
def cover(L):   # brown cloth boards under the pages, worn at the corners, and the edges of all the other pages
    x0, x1 = GX - PW - 9, GX + PW + 9; g = streaks(L.m.shape, 5, 2, 7, 1, .5) + streaks(L.m.shape, 6, 2, 6, 0, .5); n = blobs(L.m.shape, 7, 22, 2)
    k = L.poly([(x0 + 3, PY0 - 7), (GX - 8, PY0 - 7), (GX, PY0 - 4), (GX + 8, PY0 - 7), (x1 - 3, PY0 - 7), (x1, PY0 - 4), (x1, PY1 + 9), (x1 - 3, PY1 + 12), (GX + 8, PY1 + 12), (GX, PY1 + 9), (GX - 8, PY1 + 12), (x0 + 3, PY1 + 12), (x0, PY1 + 9), (x0, PY0 - 4)])
    L.put(grow(k) & ~k, 'void', S(2)); L.put(k, 'wood', np.clip(.53 + .05 * g + .05 * n, 0, 1)); L.rim(k, 1, -1, .16, -.18)
    for sd in (-1, 1):   # stack of pages: thin lines stepping out
        for i in range(5, 0, -1):
            u = (L.xx - GX) * sd / (PW + i); b = bow(u * (PW + i) / PW).round(); q = (u > .01) & (u <= 1) & (L.yy >= PY0 + b + (i > 2)) & (L.yy <= PY1 + b + i); L.put(q, 'paper', .60 if i % 2 else .40)
def ink_on(L, k, side, lines, seed, mess=0., old=0.):   # lines: [(row, x from the page's left edge, text, scrawl)]
    r = np.random.default_rng(seed); px = GX + (4 if side > 0 else -PW); st = []
    for row, x0, text, sc in lines:
        w, n = words(text, r, mess * (1 if sc else .55), sc); slope = r.normal(0, .012 * mess); xh = XH * (1 + .06 * mess * r.normal())
        for q in w: p = [(px + x0 + (a + .30 * b) * xh, b * xh) for a, b in q]; st.append([(X, base_y(side, row, X) + slope * (X - px - x0) - Y) for X, Y in p])
    c = pencil(L.m.shape, st, 1.0 + .14 * mess); fade = blobs(L.m.shape, seed + 3, 9, 2)
    L.add(k & (c > .20), -.24); q = k & (c > .42 + .12 * fade); L.put(q, 'jean', S(3)); q = k & (c > .66 + .10 * fade); L.put(q, 'jean', S(2))
def blot(L, k, x, y, r0, seed):
    f = blobs(L.m.shape, seed, 8, 2); d = np.hypot(L.xx - x, L.yy - y) - r0 * (1 + .35 * f); q = k & (d < 0); L.add(k & (d < 3) & ~q, -.12); L.put(q, 'jean', S(2)); L.put(q & (d < -r0 * .45), 'jean', S(1))
FAKE = 'renumov wuene moreu nuver amuen wom euren umone vernu muor onewu renu mavero uner nomer wuren'.split()
def fake(row, x, n, seed, sc=1.): r = np.random.default_rng(seed); return (row, x, ' '.join(r.choice(FAKE) for _ in range(n)), sc)
PAGES = {   # name -> (left lines, right lines, mess, stains, blots)
 'last': ([fake(i, 12 + 4 * (i % 3), 3, 40 + i) for i in range(8)], [fake(0, 16, 3, 61), (1, 12, 'He has a red coat.', 0), (2, 14, 'He laughed at', 0), (3, 14, 'the sign.', 0), fake(3, 88, 1, 66), fake(4, 60, 2, 63), (5, 12, "There's one seat left.", 0), fake(6, 18, 3, 65), fake(7, 22, 1, 67)], 1., .9, ((-1, 60, 150, 6), (1, 150, 92, 4))),
 'first': ([], [(0, 12, 'If you found this,', 0), (1, 12, 'you are waiting.', 0), (2, 12, "I'm sorry.", 0), (4, 12, 'My name is', 0), (5, 12, 'Tobias Marsh.', 0), (6, 12, 'I used to', 0), (7, 12, 'drive the bus.', 0)], 0., .1, ()),
 'middle': ([fake(i, 12, 3, 80 + i, .8) for i in range(9)], [fake(i, 14, 3, 90 + i, .8) for i in range(9)], .2, .3, ()),
 'wrong': ([(0, 12, 'I have been wrong', 0), (1, 14, 'about all of it.', 0), fake(2, 16, 3, 101), fake(3, 12, 3, 102), fake(4, 18, 3, 103), fake(5, 14, 3, 104), fake(6, 16, 2, 105)], [(0, 14, 'It was counting.', 0), fake(1, 16, 3, 107), fake(2, 12, 3, 108), fake(3, 18, 3, 109), (5, 14, 'count to a hundred', 0), fake(6, 16, 3, 111), fake(7, 20, 2, 112)], 1.15, 1., ((-1, 120, 118, 8), (-1, 134, 126, 3), (1, 60, 150, 6), (1, 128, 60, 4))),
 'promise': ([(0, 12, 'So the rule was', 0), (1, 14, 'never for us.', 0), fake(2, 14, 3, 121), fake(3, 16, 3, 122), fake(4, 12, 3, 123), (6, 14, 'And I am so tired.', 0)], [fake(0, 14, 3, 125), fake(1, 14, 3, 126), (3, 14, 'Somebody', 0), (4, 20, 'has to stay.', 0), fake(6, 14, 2, 127)], 1., .8, ((1, 110, 60, 5), (-1, 80, 150, 5))),
 'truth': ([fake(i, 12 + 3 * (i % 2), 3, 130 + i) for i in range(7)], [(0, 14, 'Tell him the truth.', 0), (1, 14, 'I had one foot', 0), (2, 16, 'on the step,', 0), (3, 14, "and I didn't", 0), (4, 18, 'look back.', 0)], 1.1, .9, ((-1, 100, 110, 6),)),
 'stuck': ([fake(i, 12 + 3 * (i % 2), 3, 140 + i, .9) for i in range(8)], [], .5, .9, ((-1, 70, 100, 4),))}
@cached
def book(name):
    L = Layer(); cover(L); left, right, mess, old, bl = PAGES[name]; seed = 200 + 7 * list(PAGES).index(name)
    for sd, ln in ((-1, left), (1, right)):
        k = paper(L, sd, seed + sd, old)
        if sd < 0 and name == 'first': inside_cover(L, k)
        elif ln: ink_on(L, k, sd, ln, seed + 50 + sd, mess, old)
        for s_, x, y, r0 in bl:
            if s_ == sd: blot(L, k, GX + (0 if sd > 0 else -PW) + x, PY0 + y, r0, x)
    L.put(L.rect(GX - 1, PY0 + 1, 2, PY1 - PY0), 'wood', S(1)); return L
def inside_cover(L, k):   # brown end paper with the glued ticket
    L.put(k, 'wood', np.clip(L.s - .17 + .03 * streaks(L.m.shape, 8, 3, 9), .1, .84)); x, y = 102, 58
    q = L.poly([(x, y + 3), (x + 84, y - 3), (x + 88, y + 97), (x + 5, y + 103)]); L.put(sh(q, -2, 3) & ~q, 'wood', S(2)); n = blobs(L.m.shape, 77, 14, 2); L.put(q, 'paper', np.clip(.76 + .04 * n, 0, 1)); L.rim(q, 1, -1, .08, -.16)
    for i in range(8): L.put(L.ell(x + 5 + i * 11, y + 2.5 - i * .75, 2, 2) | L.ell(x + 10 + i * 11, y + 103 - i * .8, 2, 2), 'wood', S(3))   # punched edge
    fr = L.poly([(x + 7, y + 10), (x + 78, y + 5), (x + 81, y + 90), (x + 11, y + 95)]); fr2 = L.poly([(x + 9, y + 12), (x + 76, y + 7), (x + 79, y + 88), (x + 13, y + 93)]); L.put(fr & ~fr2, 'red', S(4))
    o = Layer(); o.text(x + 22, y + 13, 'ROUTE', 'red', S(3), 8); o.text(x + 21, y + 24, '13', 'red', S(4), 32, True); o.text(x + 14, y + 61, 'ONE WAY', 'red', S(3), 8, True); o.text(x + 15, y + 74, 'FULL FARE', 'red', S(3), 8); j = o.m > 0; L.m[j] = o.m[j]; L.s[j] = np.clip(o.s[j] + .06 * n[j], 0, 1)
    c = L.ell(x + 66, y + 84, 5, 5); L.put(c, 'wood', S(2)); L.add(sh(c, 1, 1) & ~c & q, .1)   # the hole of the punch
    j = q & (blobs(L.m.shape, 91, 26, 2) > .5); L.add(j, -.07)

# ------------------------------------------------------------------ what lies under the book: his knees, the snowy ground
@cached
def lap():
    L = Layer(); n = blobs(L.m.shape, 31, 36, 3); L.put(L.rect(-PAD, -PAD, W + 2 * PAD, H + 2 * PAD), 'white', np.clip(.40 + .10 * n, 0, 1))
    for sd, x0, x1 in ((-1, 118, 150), (1, 362, 330)):
        k = tube(L, [(x1, 330, 96), (x0 + sd * 4, 170, 92), (x0, 66, 78)], 'jean', 3.4, 1.8); R.coat_detail(L, k, [([(x0 - 60, 60), (x0 - 20, 40), (x0 + 40, 48)], 9), ([(x0 - 70, 120), (x0 - 50, 150), (x0 - 60, 200)], 9), ([(x0 + 60, 110), (x0 + 44, 150), (x0 + 58, 190)], 9)], [[(x0 + sd * 62, 20), (x0 + sd * 74, 120), (x0 + sd * 70, 290)]], 50 + sd)
    return L
@cached
def hand(sd):   # his left (-1) or right (1) hand holding the book open: thumb on the page, sleeve out of the lower corner
    L = Layer(); X = lambda x: x if sd < 0 else W - x; P = lambda *q: [(X(p[0]), p[1], *p[2:]) for p in q]
    k = tube(L, P((-60, 340, 46), (-14, 300, 42), (24, 264, 36)), 'red', 4, 1.6); R.coat_detail(L, k, [(P((-10, 268), (6, 290), (2, 320)), 9), (P((-30, 280), (-20, 310), (-26, 330)), 8)], [P((-60, 316), (-8, 280), (28, 250))], 61)
    f = tube(L, P((34, 262, 26), (50, 248, 24), (62, 236, 19)), 'skin', 5, 1.6)
    k = tube(L, P((46, 252, 21), (62, 234, 17.5), (76, 218, 13.4), (87, 204, 12.8), (97, 190, 12), (103, 180, 9.6), (105, 175, 7.6)), 'skin', 5, 2.1)
    j = L.poly(P((36, 250), (56, 228), (78, 232), (66, 254), (52, 268))) & (L.m == MATS['void']); L.put(j, 'skin', S(5 if sd > 0 else 4))
    for q in (((74, 212), (80, 217), (85, 223)), ((76, 208), (83, 213), (89, 219)), ((79, 205), (85, 209), (91, 214))): step(L, k & strand(L, P(*q)), -1)
    tone(L, k & L.ell(X(86), 206, 4, 3), 6 + (sd > 0)); q = lock(L, P((40, 262), (54, 246), (66, 230)), 6, 0, .4) & (f | k); step(L, q, -1)
    u, v = (L.xx - X(98)) * .53 * -sd - (L.yy - 187) * .85, (L.xx - X(98)) * .85 * -sd + (L.yy - 187) * .53   # along the thumb, across it
    n = k & ((u / 9.5) ** 4 + ((v - 1) / 7.6) ** 4 < 1); step(L, grow(n) & k & ~n, -1); L.put(n, 'skin', S(6)); tone(L, n & (u > 6.5), 7); tone(L, n & (np.abs(v - 3) < 1.6) & (u < 6) & (u > -5), 7); L.put(n & (u < -6.5), 'skin', S(7))
    o = Layer(); R.fur(o, P((8, 226), (24, 240), (42, 262), (52, 284)), 34, 14 + sd, lambda x, y: 4.4 + .9 * (sd > 0) - .03 * (y - 250), 8, 2.2); R.ink(o); o.m[o.m == MATS['white']] = MATS['paper']; q = sh(o.m > 0, -3 * sd, -2) & (L.m == MATS['skin']); step(L, q, -2)
    return merge(L, o)
@cached
def under(sd):   # the fingers under the cover: only their edge peeps out beside the book
    L = Layer(); X = lambda x: x if sd < 0 else W - x
    for y0, y1, r in ((232, 206, 10), (214, 186, 9.5)): tube(L, [(X(30), y0, r + 2), (X(50), y1 + 8, r), (X(58), y1, r)], 'skin', 4.6, 1.7)
    return L
@cached
def match_hand():   # right hand with a match, over the right page; the head of the match burns at (322, 150)
    L = Layer(); k = tube(L, [(560, 300, 50), (500, 262, 44), (462, 238, 38)], 'red', 4, 1.6); R.coat_detail(L, k, [([(492, 226), (486, 252), (500, 284)], 9), ([(520, 246), (512, 276), (524, 300)], 9)], [], 63)
    for p in ([(440, 226, 17), (414, 232, 13), (398, 224, 11), (404, 214, 9)], [(442, 214, 17), (408, 214, 13), (388, 206, 11), (392, 196, 9)]): tube(L, p, 'skin', 4.3, 1.9)
    b = tube(L, [(458, 230, 27), (438, 208, 23), (420, 198, 17)], 'skin', 5, 1.4); part(L, L.poly([(324, 151), (326, 149), (384, 184), (382, 187)]), 'paper', 5, False); L.put(L.ell(324, 150, 3, 2.6), 'void', S(3))
    i = tube(L, [(436, 198, 17), (408, 178, 13), (386, 172, 11.4), (370, 176, 9.4), (364, 180, 7)], 'skin', 5, 2.1); th = tube(L, [(436, 222, 15), (408, 210, 13), (388, 196, 11), (372, 187, 8.6)], 'skin', 5, 2.1)
    for K_, q in ((i, [(392, 162), (394, 172), (390, 182)]), (i, [(396, 162), (398, 172), (394, 182)]), (th, [(394, 190), (396, 199), (392, 207)])): step(L, K_ & strand(L, q), -1)
    n = shape(L, [(366, 184), (372, 180), (381, 185), (384, 191), (377, 193), (368, 189)]) & th; step(L, grow(n) & th & ~n, -1); L.put(n, 'skin', S(7)); L.put(n & L.ell(367, 186, 3, 3), 'white', S(6))
    o = Layer(); R.fur(o, [(446, 186), (458, 204), (470, 236), (462, 270)], 32, 19, lambda x, y: 5 - .03 * (y - 226), 8, 2.2); R.ink(o); o.m[o.m == MATS['white']] = MATS['paper']; return merge(L, o)
def snow(img, t, n=46, seed=3, wind=5., li=1., him=None):   # quiet flakes in three depths, whole pixels; him = compose parts they fall behind (he sits under the roof)
    old = img.copy() if him else None
    r = np.random.default_rng(seed)
    for i, (a, b, c, d) in enumerate(r.random((n, 4))):
        z = i % 3; v = (13, 20, 30)[z]; y = int((b * 300 + t * v * (.85 + .3 * c)) % 300) - 15; x = int((a * 500 + t * wind * (.6 + z * .3) + (4 + 3 * z) * np.sin(t * (.5 + c * .5) + d * 6.28)) % 500) - 10
        col = np.array(((104, 134, 150), (160, 184, 190), (226, 234, 226))[z]); w = 1 + (z == 2)
        if 0 <= y < H - 2 and 0 <= x < W - 2: q = img[y:y + w, x:x + w]; q[:] = np.maximum(q, (col * li).astype(np.uint8) if np.isscalar(li) else (col * min(1, .35 + li[y, x])).astype(np.uint8))
    for L, dx, dy, _ in him or (): k = sh(L.m, dx, dy)[PAD:PAD + H, PAD:PAD + W] > 0; img[k] = old[k]
    return img
def flame(img, x, y, t, k=1.):   # match flame in four hard colours
    if k <= 0: return img
    s_ = .8 * np.sin(t * 7.3) + .5 * np.sin(t * 12.1); h = (17 + 1.6 * np.sin(t * 8.7)) * k
    for wd, a, col in ((5.4, 1., (200, 84, 30)), (4.3, .86, (246, 156, 58)), (3., .66, (255, 222, 132)), (1.6, .38, (255, 250, 226))):
        f = (y + 3 - YY) / (h * a + 4); q = (f > 0) & (f < 1) & (np.abs(XX - x - s_ * f * f * 2.4) < wd * k ** .5 * np.clip(np.sin(np.pi * np.clip(f, 0, 1) ** .55), 0, 1)); img[q] = col
    q = (np.abs(XX - x) < 2) & (np.abs(YY - y - 1) < 2); img[q] = (64, 74, 140); return img
WIDE = lamp(260, 100, 330, 1., 1.15, 1.)   # the lamp's own soft light, under the brighter spot where he reads
def hands_book(page='middle', light=(300, 110, 260, 1.1), amb=.22, t=0., dy=0, tremble=0, hands=(1, 1), over=(), top=(), dim=1., hx=(0, 0), hy=(0, 0), li=None):
    """Finished picture: the open notebook in Wren's hands, seen from above. page = a name in PAGES; light = (x, y, radius, power) of the lamp pool; amb = light outside it; dy = whole-pixel drift;
    tremble = pixels; hands = which hands are there (left, right); over / top = extra compose parts under / above the hands [(Layer, dx, dy, light or None)]; hx, hy = whole-pixel moves of each hand; li = a finished light array instead"""
    lx, ly, r, p = light; li = (amb + .32 * WIDE + lamp(lx, ly, r, p - .10, 1.15, 1.)) * dim * flick(t) if li is None else li; br = round(.5 + .5 * np.sin(t * 1.9 + .8)); a = round(.5 + .5 * np.sin(t * 1.9 + .3)); q = int(tremble and np.sin(t * 17) * np.sin(t * 2.3) > .45)
    ex = lambda P: [(L, x, y + dy + br, li if l is None else l) for L, x, y, l in P]; h = [(sd, x, y) for sd, k, x, y in zip((-1, 1), hands, hx, hy) if k]
    return compose([(lay(lap), 0, dy // 2, li * .7)] + [(*moved(under, x, dy + br + max(0, y), sd), li * .9) for sd, x, y in h] + [(lay(book, page) if isinstance(page, str) else page, 0, dy + br, li)] + ex(over)
                   + [(*moved(hand, x, dy + a + y + (q if sd > 0 else 0), sd), li) for sd, x, y in h] + ex(top), .5)

# ------------------------------------------------------------------ the other side: Wren over the cover of the book
@cached
def wall():   # the shelter's back boards, the post, the woods
    L = Layer(); r = np.random.default_rng(6); L.put(L.rect(-PAD, -PAD, W + 2 * PAD, H + 2 * PAD), 'fog1', np.clip(.30 + .0012 * L.yy + .12 * blobs(L.m.shape, 11, 60, 2), 0, 1))
    for m, n, w0, w1, v in (('fog1', 4, 10, 18, .30), ('fog2', 3, 18, 28, .36), ('fog3', 2, 30, 44, .36)):
        for i in range(n):
            x = 352 + (i + r.uniform(.2, .8)) * 150 / n; trunk(L, x, -PAD, H + PAD, int(r.integers(w0, w1)), m, int(r.integers(1e6)), v, 1, r.integers(-8, 8), False)
            if m != 'fog3': branch(L, x, r.integers(30, 150), r.choice([25, 40, 145, 160]), 60, 5, m, int(r.integers(1e6)), v - .05, 3)
    foliage(L, [(x, 262 - r.integers(0, 30), r.integers(24, 40), r.integers(16, 30)) for x in range(350, W + 24, 20)], 'fog3', 16, base=.34, amp=.26, dens=.4)
    xs = [-24, 11, 48, 84, 121, 156, 194, 229, 266, 303, 338]
    for j, x in enumerate(xs[:-1]):
        plank(L, x, -PAD, xs[j + 1] - x - 1, H + 2 * PAD, 'wood2', .47 - .05 * (j % 3) + .012 * j, 300 + j, vert=True); L.put(L.rect(xs[j + 1] - 1, -PAD, 1, H + 2 * PAD), 'void', S(2))
        for _ in range(2):
            a, b = x + r.integers(9, 24), r.integers(0, H)
            for q in (9, 6): k = L.ell(a, b, q * .55, q); L.add(k & ~L.ell(a, b, q * .55 - 1, q - 1), -.12)
            L.add(L.ell(a, b, 2, 3), -.3)
        for q in (x + 8, xs[j + 1] - 9): L.put(L.ell(q, 34, 1.6, 1.6), 'metal', S(2)); L.add(L.rect(q, 36, 1, 8), -.12)
    plank(L, 338, -PAD, 26, H + 2 * PAD, 'wood', .52, 71, vert=True); L.put(L.rect(363, -PAD, 2, H + 2 * PAD), 'void', S(2)); return L
def wren(name, a, dx, dy): return lift(getattr(R, name)(*a), dx, dy)   # one of his locked layers, moved whole
FDX, FDY, QDX, QDY = 109, -48, 104, -50   # his place on our screen: front face (eyes at 206/274, 126), turned face
def face(eyes=('calm', 0, 0, 1.), brow='calm', mouth='calm', hy=0, br=0, li=1., x=0, y=0, turned=False, spark=1.):   # compose parts, back to front. hy moves the head, br the shoulders; spark = the light in his eyes
    p, dx, dy = ('q', QDX + x, QDY + y) if turned else ('f', FDX + x, FDY + y); g = lambda n, *a: lay(wren, f'{p}_{n}', a, dx, dy); e = g('eyes', *eyes)
    if spark < 1: e = e.copy(); k = e.e > 0; e.s[k] = .30 + (e.s[k] - .30) * spark; e.e = e.e * spark * (spark > .05)
    b = g('brows', *brow) if turned else g('brows', brow)
    return [(g('back'), 0, br, li), (g('head'), 0, hy, li), (e, 0, hy, li), (b, 0, hy, li), (g('mouth', mouth), 0, hy, li), (g('hat'), 0, hy, li), (g('body'), 0, br, li)]
@cached
def boards(w):   # the open covers from outside: w = how wide one half looks (92 open, 9 shut)
    L = Layer(); g = streaks(L.m.shape, 5, 2, 7, 1, .5) + streaks(L.m.shape, 6, 2, 6, 0, .5); n = blobs(L.m.shape, 7, 22, 2); back = 7 * (1 - w / 92)
    for sd in (-1, 1):
        X = lambda x: GX + sd * x; k = L.poly([(X(3), 150), (X(6 + w), 156 + back), (X(6 + w), 268 - back), (X(3), 276)]); pg = L.poly([(X(2), 146), (X(w + 3), 152 + back), (X(w + 3), 160 + back), (X(2), 156)])
        L.put(grow(k | pg) & ~k, 'void', S(2)); L.put(pg & ~k, 'paper', .80); L.put(pg & ~k & (L.yy.astype(int) % 2 == 0), 'paper', .62)
        L.put(k, 'wood', np.clip((.60 if sd > 0 else .50) + .05 * g + .05 * n - .0012 * (L.yy - 150), 0, 1)); L.rim(k, sd, -1, .15, -.16)
        c = L.poly([(X(w - 8), 156 + back), (X(6 + w), 156 + back), (X(6 + w), 172 + back)]) & k; L.add(c, -.13); L.add(k & L.line([(X(w - 8), 156 + back), (X(6 + w), 172 + back)], 1), -.2)   # cloth corner
    k = L.poly([(GX - 8, 150), (GX - 5, 147), (GX + 5, 147), (GX + 8, 150), (GX + 8, 276), (GX - 8, 276)]); L.put(grow(k) & ~k, 'void', S(2)); L.put(k, 'wood', np.clip(.46 + .06 * g + .10 * np.cos((L.xx - GX - 2) / 5), 0, 1))
    for y in (166, 170, 256): L.add(k & (L.yy == y), .16); L.add(k & (L.yy == y + 1), -.16)
    return L
@cached
def grip(sd):   # his hand round the outer edge of the cover, seen from outside: four fingers with their nails to us
    L = Layer(); X = lambda x: x if sd > 0 else W - x; P = lambda *q: [(X(p[0]), p[1], *p[2:]) for p in q]; li = 5 + (sd > 0) * .5
    k = tube(L, P((430, 350, 44), (398, 304, 40), (376, 268, 33)), 'red', 4, 1.6); R.coat_detail(L, k, [(P((396, 268), (384, 292), (392, 318)), 9)], [], 66)
    b = tube(L, P((372, 262, 25), (354, 236, 24), (344, 212, 18)), 'skin', li, 1.4)
    for y, x1, r_ in ((250, 304, 8.4), (233, 294, 9.4), (215, 290, 9.8), (197, 297, 9.2)):
        k = tube(L, P((348, y + 5, r_ + 3), (334, y + 1, r_ + 1.2), (318, y - 1, r_), (x1 + 8, y + 1, r_ * .9), (x1, y + 3, r_ * .72)), 'skin', li, 2.1)
        for q in (-3, 0, 3): step(L, k & strand(L, P((331 + q, y - r_ * .7), (332 + q, y), (331 + q, y + r_ * .7))), -1)
        n = k & (((L.xx - X(x1 + 3)) / 7.4) ** 4 + ((L.yy - y - .5) / 5.6) ** 4 < 1); step(L, grow(n) & k & ~n, -1); L.put(n, 'skin', S(6)); L.put(n & ((L.yy - y) < -1) & ((L.yy - y) > -4), 'skin', S(7)); L.put(n & (np.abs(L.xx - X(x1 - 3)) < 2), 'skin', S(7))
    o = Layer(); R.fur(o, P((348, 288), (366, 276), (386, 260), (396, 240)), 32, 24 + sd, lambda x, y: 4.2 + .9 * (sd > 0) - .03 * (y - 260), 8, 2.2); R.ink(o); o.m[o.m == MATS['white']] = MATS['paper']; return merge(L, o)
def cov(w=92, dy=0, li=1., a=(0, 0)):   # the book in both hands, as compose parts
    w = min(92, round(w / 3) * 3); return [(*moved(boards, 0, dy, w), li)] + [(*moved(grip, -sd * (92 - w), dy + q, sd), li) for sd, q in zip((-1, 1), a)]
def reading(t, k=1.): q = t * .62 % 1; return int(-4 + 2 * (q * 5.8 // 1)) if q < .86 else -4   # his eyes jump along a line and back

# ------------------------------------------------------------------ a leaf that turns, the ice, the long finger
@cached
def cloth():   # the shut front cover, lying on the right
    L = Layer(); g = streaks(L.m.shape, 5, 2, 7, 1, .5) + streaks(L.m.shape, 6, 2, 6, 0, .5); n = blobs(L.m.shape, 7, 22, 2); k = L.poly([(GX, PY0 - 6), (GX + PW + 6, PY0 - 6), (GX + PW + 9, PY0 - 3), (GX + PW + 9, PY1 + 8), (GX + PW + 6, PY1 + 11), (GX, PY1 + 11)])
    L.put(k, 'wood', np.clip(.60 + .05 * g + .06 * n - .10 * np.exp(-((L.xx - GX - 14) / 5) ** 2), 0, 1)); L.rim(k, 1, -1, .14, -.18)
    for a in ([(GX + PW - 22, PY0 - 6), (GX + PW + 9, PY0 + 26)], [(GX + PW - 22, PY1 + 11), (GX + PW + 9, PY1 - 20)]): q = L.line(a, 1); L.add(q & k, -.2); L.add(sh(q, -1, 1) & k, .1)
    return L
TURN = 14
def leaf(a, b, n):   # leaf n of TURN: book a on the way to book b. a = 'cloth': the cover itself opens
    A, B = lay(cloth) if a == 'cloth' else lay(book, a), lay(book, b); th = np.pi * n / TURN; c = np.cos(th); o = Layer(); lid_ = a == 'cloth'; w = PW + 9 if lid_ else PW
    lft = o.xx < GX; o.m[~lft] = B.m[~lft]; o.s[~lft] = B.s[~lft]
    if not lid_: o.m[lft] = A.m[lft]; o.s[lft] = A.s[lft]
    if n >= TURN: return B
    src = A if c >= 0 else B; sg = 1 if c >= 0 else -1; far = int(round(w * abs(c))); lift_ = 40 * np.sin(th)
    if not lid_ and far > 6:   # its shadow on the page below
        k = (o.xx - GX) * sg; k = (k > 0) & (k < far + 16) & (o.yy > PY0) & (o.yy < PY1) & (o.m > 0); o.add(k, -.13)
    for i in range(1, far + 1):
        u = i / far; X = GX + sg * i + PAD - (sg < 0); q = GX + sg * int(round(u * (w - 1) + 1)) + PAD - (sg < 0); dy = -int(round(lift_ * np.sin(u * np.pi / 2) ** 1.3)); m = sh(src.m[:, q:q + 1], 0, dy)[:, 0]; v = sh(src.s[:, q:q + 1], 0, dy)[:, 0]
        if not lid_: k = (np.arange(len(m)) - PAD - dy >= PY0 - 10) & (np.arange(len(m)) - PAD - dy <= PY1 + 1) & (m != MATS['wood']); m = m * k
        k = m > 0; o.m[k, X] = m[k]; o.s[k, X] = np.clip(v[k] - .16 * np.sin(th) * (1 - .6 * u) + .05 * (i > far - 2), .05, 1)
    return ink_edge(o)
def ink_edge(L): k = L.m > 0; L.put(grow(k) & ~k, 'void', S(2)); return L
TIP = (322, 128)   # where the finger will rest on the frozen page
@cached
def ice():   # frost ferns over the last leaf: they grow in from its edges, glassy between
    L = Layer(); P = lay(book, 'stuck'); pg = (P.m == MATS['paper']) & (L.xx > GX + 2) & (L.xx < GX + PW) & (L.yy > PY0 - 6) & (L.yy < PY1 - 1); n = blobs(L.m.shape, 55, 34, 3); f = blobs(L.m.shape, 56, 9, 2)
    ed = np.minimum(np.minimum(L.xx - GX, GX + PW - L.xx), np.minimum(L.yy - PY0 + 6, PY1 - L.yy)); v = n * .55 + .85 - ed / 62; k = pg & (v > .05)
    b = np.tile(BAYER[:4, :4], (L.m.shape[0] // 4 + 1, L.m.shape[1] // 4 + 1))[:L.m.shape[0], :L.m.shape[1]]; g = np.floor(np.clip(v + .3, 0, 1.2) * 5 + b * .9) / 5; q = pg & (v + .5 > b * 1.1); L.put(q, 'white', np.clip(P.s - .26 + .05 * f, .2, 1))
    j = pg & (g > .5) & ((L.xx + 2 * L.yy).astype(int) % 5 < 3); L.put(j, 'sky', np.clip(P.s + .0 + .05 * f, .2, 1)); j = pg & (g > .75); L.put(j, 'sky', np.clip(P.s + .10 + .06 * f, .2, 1)); j = pg & (g > 1.); L.put(j, 'white', np.clip(P.s - .12 + .05 * f, 0, 1))   # thin rime, blue glass, thick white
    r = np.random.default_rng(12); F = Layer()
    for i in range(44):   # ferns: a spine and paired side needles
        s_ = r.integers(4); x, y, a = ((GX + 4, r.uniform(PY0, PY1), 0), (GX + PW, r.uniform(PY0, PY1), 180), (r.uniform(GX, GX + PW), PY0 - 4, 270), (r.uniform(GX, GX + PW), PY1, 90))[s_]; a += r.uniform(-38, 38); ln = int(r.uniform(26, 74))
        for d in range(0, ln, 1):
            a += r.normal(0, 1.4); x += np.cos(np.radians(a)); y -= np.sin(np.radians(a)); F.put(F.rect(round(x), round(y), 1, 1), 'white', S(6))
            if d % 5 == 2:
                m = (ln - d) * .30 + 2
                for g in (-52, 52): F.put(F.line([(x, y), (x + m * np.cos(np.radians(a + g)), y - m * np.sin(np.radians(a + g)))], 1), 'white', S(5))
    j = (F.m > 0) & pg; L.m[j] = F.m[j]; L.s[j] = F.s[j]; L.put(sh(j, 1, 1) & ~j & pg & (L.m > 0), 'fog1', S(4))
    for x, y in ((262, 60), (300, 206), (402, 84), (388, 196), (350, 44), (276, 150)): L.put(L.rect(x - 2, y, 5, 1) | L.rect(x, y - 2, 1, 5), 'white', S(7))   # glints
    return L
@cached
def thaw(): return np.hypot(Layer().xx - TIP[0], (Layer().yy - TIP[1]) * 1.12) + 11 * blobs(Layer().m.shape, 58, 26, 2) + 4 * blobs(Layer().m.shape, 59, 7, 1)
def frozen(rad, x=0, y=0):   # -> compose parts: the ice, melted in a ring of rad pixels round TIP + (x, y), with wet paper inside
    I = lay(ice)
    if rad <= 0: return [(I, 0, 0, None)]
    d = sh(lay(thaw), x, y) if x or y else lay(thaw); d = np.where(d == 0, 999, d) if x or y else d; o = I.copy(); k = d < rad; o.m[k] = 0; w = Layer(); P = lay(book, 'stuck'); q = k & (d > rad - 26) & (I.m > 0); w.m[q] = P.m[q]; w.s[q] = np.clip(P.s[q] - .11, 0, 1)
    j = (d >= rad) & (d < rad + 2.2) & (I.m > 0); o.m[j] = MATS['white']; o.s[j] = S(7); j = (d >= rad + 2.2) & (d < rad + 4) & (I.m > 0); o.m[j] = MATS['sky']; o.s[j] = S(4); return [(w, 0, 0, None), (o, 0, 0, None)]
def drops(img, t, t0, t1, dy=0):   # meltwater that runs down the page in stops and starts
    for i, (x, y, d, v) in enumerate(((306, 150, .0, 26), (338, 158, .7, 34), (322, 166, 1.3, 22), (290, 142, 1.9, 30), (356, 150, 2.3, 26), (314, 176, 2.9, 30))):
        a = t - t0 - d
        if a <= 0 or t > t1 + .8: continue
        p = v * (a + .28 * np.sin(a * 3.1 + i)) ; X = x + int(np.sin(p * .09 + i) * 1.6); Y = int(min(PY1 - 8, y + max(0, p))) + dy; top = int(max(y + dy, Y - 26))
        if Y >= PY1 - 9 + dy: continue
        c = img[top:Y, X]; img[top:Y, X] = (c * .74).astype(np.uint8); img[Y - 1:Y + 2, X:X + 2] = (150, 196, 204); img[Y - 1, X] = (255, 244, 214); img[Y + 1, X + 1] = (70, 104, 124)
    return img
def _tex():
    s_ = Layer().m.shape; return (streaks(s_, 5, 8, 34, axis=0, keep=.3),)
bark = types.FunctionType(CC.finger.__code__, {**CC.finger.__globals__, 'tex': _tex, 'lay': lay}, 'finger', CC.finger.__defaults__)   # the Shorts' own bark finger, painted on our wide layer
FAR, OVER, REST, FOLD = [(850, 40), (735, 14), (630, 22), (566, 40), (528, 78), (508, 120)], [(690, 26), (572, 4), (458, 14), (390, 32), (350, 70), (329, 106)], [(690, 34), (572, 10), (458, 20), (388, 36), (346, 82), (TIP[0] + 1, TIP[1] - 2)], [(740, 60), (625, 30), (512, 30), (448, 46), (438, 88), (466, 112)]
FWID = (42, 36, 31, 27, 20, 7)
def long_finger(J, hot): L = Layer(); bark(L, J, FWID, .44, hot, .84); return L

# ------------------------------------------------------------------ the shots
def path(t, keys):   # keys [(time, x, y)] -> eased place between them
    keys = sorted(keys)
    for (a, x0, y0), (b, x1, y1) in zip(keys, keys[1:]):
        if t < b: f = ramp(t, a, b); return x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
    return keys[-1][1:]
def sway(t): return 9 * np.sin(t * 1.15)   # the lamp on its wire
def row(side, n, x): return GX + (0 if side > 0 else -PW) + x, PY0 + 24 + n * LS   # screen place of a word: page side, line, x on the page
def breath(img, t, x, y, times, skip=False, a=.6, life=1.5):
    for b in times: img = mist(img, x, y, t - b, life, a, skip)
    return img
def room(t, on=1.): return (.40 + lamp(338 + sway(t), -20, 330, .95)) * on   # lamp on the wall behind him
def on_him(t, on=1., x=0): return np.where(((XX - x - 300) / 215) ** 2 + ((YY - 150) / 165) ** 2 < 1, 1, .81).astype(np.float32) * on * flick(t)
def skin(p, hy=0): return sh(p[1][0].m, 0, int(hy))[PAD:PAD + H, PAD:PAD + W] > 0
def lids(t, *blinks):   # blinks at these seconds -> lid name or None
    for b in blinks:
        q = t - b
        if 0 <= q < .20: return 'shut' if .06 <= q < .13 else 'half'

def c1_book(t, T, c):
    A, B = c.word(0, 6) - .15, c.on(1) - .35   # match over the page | his face over the book | the page again, under the lamp
    up_ = ramp(t, c.word(0, 3), c.word(0, 3) + 1.3); burn = ramp(t, .6, .95)
    if t < .6: return np.zeros((H, W, 3), np.uint8)
    if t < A:
        fx, fy = path(t, [(.6, 18, 26), (1.5, 6, 6), (c.word(0, 2), -22, -26), (A, 36, -34)]); fx, fy = round(fx + 1.5 * np.sin(t * 1.9)), round(fy + np.sin(t * 2.7)); X, Y = 324 + fx, 147 + fy
        big = burn * (1 + .35 * np.exp(-((t - .85) / .16) ** 2)) * (1 + .05 * np.sin(t * 11) + .04 * np.sin(t * 17)); li = .03 + lamp(X - 4, Y, 210, 1.18, 1.15, 1) * big + up_ * (.10 + lamp(330 + sway(t), 40, 300, .5))
        img = compose([(lay(lap), 0, 0, li * .7), (lay(under, -1), 0, 0, li), (lay(book, 'last'), 0, 0, li), (lay(hand, -1), 0, round(.5 + .5 * np.sin(t * 1.9 + .8)), li), (*moved(match_hand, fx, fy), np.maximum(li, .8 * big))])
        img = bloom(img, X, Y - 6, 95, (255, 150, 60), .30 * big); return motes(flame(img, X, Y, t, big), t)
    if t < B:
        q = t - A; em = 1 + .04 * np.sin(t * 11) + .03 * np.sin(t * 17); lid = lids(q, .55 * (B - A)) or 'low'; br = round(.5 + .5 * np.sin(t * 2 + .8)); d = 6 * (q / (B - A) - .5)
        li = (.30 + .16 * up_ + lamp(240, 178, 165, .92, 1.15, 1.) * em); p = face((lid, reading(q), 5, 1.), 'calm', 'calm', 0, br, li)
        img = compose([(lay(wall), d, 0, .24 + .5 * up_ * room(t))] + p + cov(92, 2, .34 + .30 * up_, (br, 0))); img = bloom(img, 240, 158, 120, (255, 160, 70), .16 * em)
        return motes(breath(img, t, 296, 176, (A - .3, A + 1.6, A + 3.4), skin(p) | (YY > 148), .5), t)
    red, sign = row(1, 1, 100), row(1, 2.5, 70); x, y = path(t, [(B, 268, 70), (c.word(1, 3), 285, 74), (c.word(1, 5), *red), (c.word(1, 6) + .5, *red), (c.word(1, 9), *sign), (c.off(1), *sign), (T + 1, sign[0], sign[1] + 26)])
    return motes(hands_book('last', (x + .35 * sway(t), y, 122, 1.14), .10, t, round(-5 * (t - B) / (T - B)), 1), t)

def c1_wren(t, T, c):
    u = c.on(2) + .1; look = t > u + .10; lid = lids(t, u, T - 1.0) or ('calm' if look else 'low'); br = round(.5 + .5 * np.sin(t * 2.1 + .8)); dn = ramp(t, u - .3, u + 1.2)
    p = face((lid, 0 if look else reading(t), 0 if look else 5, 1.), 'uneasy' if t > c.off(2) else 'calm', 'press' if t > c.off(2) else 'calm', round(1 - dn), br, on_him(t) * (.84 if dn < .5 else 1))
    img = compose([(lay(wall), 3 * (t / T - .5), 0, room(t))] + p + cov(92, 34 + round(40 * dn), .85, (br, br))); return motes(breath(img, t, 292, 178, (u + .7, u + 2.6), skin(p)), t)

def c1_dark(t, T, c):
    out = c.off(3) - .35; k = 1 - .75 * ramp(t, .9, 1.1) * (1 - ramp(t, 1.25, 1.5)) * .5; k *= 1 - ramp(t, out, T - .15); x, y = path(t, [(0, 330, 110), (c.word(3, 2), *row(1, 5, 92)), (T, row(1, 5, 92)[0], row(1, 5, 92)[1] + 4)])
    return motes(hands_book('last', (x + .4 * sway(t), y, 122, 1.14), .10, t, 0, 1, dim=k), t) if k > .02 else np.zeros((H, W, 3), np.uint8)

def c2_ticket(t, T, c):
    a, b = .35, c.on(9) - .25; n = int(round(TURN * ramp(t, a, b))); hold = ramp(t, b - .1, b + .9); g = c.word(9, 11); x, y = path(t, [(0, 330, 110), (b, 210, 100), (c.word(9, 2), 146, 104), (T, 150, 112)])
    rub = ramp(t, g - .5, g + .5); bk = lay(leaf, 'cloth', 'first', n) if n else lay(shut_)
    img = hands_book(bk, (x + .5 * sway(t), y, 235, 1.06), .24, t, 0, 0, hx=(round(-90 * (1 - hold) + 4 * rub), 0), hy=(round(110 * (1 - hold) - 6 * rub - 1.4 * rub * np.sin(t * 3.2)), 0))
    return snow(img, t, 60, li=.4 + lamp(x, y, 260, .7))
@cached
def shut_():
    L = lay(cloth).copy(); q = lay(book, 'first'); k = (L.xx > GX + PW + 2) & (q.m > 0) & (L.m == 0) | (L.yy > PY1 + 8) & (L.xx >= GX) & (L.m == 0) & (q.m > 0); L.m[k] = q.m[k]; L.s[k] = q.s[k]; return ink_edge(L)

def c2_page(t, T, c):
    W_ = lambda n: c.word(11, n); keys = [(0, 150, 112), (W_(0), *row(1, 0, 40)), (W_(3), *row(1, 0, 110)), (W_(4), *row(1, 1, 50)), (W_(6), *row(1, 1, 100)), (W_(8), *row(1, 2, 50)), (W_(9), *row(1, 4, 60)), (W_(12), *row(1, 5, 60)), (W_(13) + .3, *row(1, 5, 100)), (W_(16), *row(1, 6, 60)), (W_(18), *row(1, 7, 70)), (T, *row(1, 7, 90))]
    x, y = path(t, keys); img = hands_book('first', (x + .25 * sway(t), y, 235 - 88 * ramp(t, 0, W_(1)), 1.08), .22, t, round(4 - 8 * t / T)); img = snow(img, t + 9, 40, li=.3 + lamp(x, y, 200, .6)); k = ramp(t, c.off(11) + .1, T - .05)
    return dissolve(img, evening(), k) if k > 0 else img
_ev = {}
def evening():   # the warm light of the next picture, in hard bands
    if 0 not in _ev:
        C = np.array([(74, 52, 84), (124, 66, 82), (176, 88, 74), (222, 124, 66), (246, 168, 82), (255, 206, 122), (246, 168, 82), (160, 86, 62), (84, 52, 56)], float); f = YY / H * 8 + (BAYER - .5) * .8; _ev[0] = C[np.clip(np.round(f), 0, 8).astype(int)].astype(np.uint8)
    return _ev[0]

@cached
def plate():   # the edge of the pale face: the Shorts' own plate, moved onto our canvas
    return lift(CC.head(-8, 126, 150, ((90, 250), (170, 250), (200, 520), (60, 520))), 330, -10)
def c3_look(t, T, c):
    go = c.word(19, 1); a = ramp(t, go, go + .35); inn = ramp(t, .04 * T, .92 * T); fear = t > go + .3; lid = lids(t, go - .05) or ('wide' if fear else 'low' if t < go else 'calm'); br = round(.5 + .5 * np.sin(t * 2.4 + .8)) if not fear else 0
    p = face((lid, round(-1 + 7 * a), round(4 * (1 - a)), .84 if fear else 1.), (2 * fear, 6 * fear), 'press' if fear else 'shut', 0, br, on_him(t, x=-10), x=-34, turned=True)
    bk = cov(92, 64, .85); img = compose([(lay(wall), -2 * t / T, 0, room(t))] + p + bk + [(*moved(plate, 112 - 102 * inn, round(2 * np.sin(t * .9))), .62 + lamp(400, 20, 260, .35))])
    return breath(snow(motes(img, t), t, 34, him=p + bk), t, 260, 182, (-.4, go - 1.3), skin(p))

def c5_bench(t, T, c):
    s0 = c.word(35, 1); w = round(92 - 83 * ramp(t, s0 - .2, s0 + 1.5)); up_ = c.off(35) + .5; seat = c.word(36, 5); br = round(.5 + .5 * np.sin(t * 1.9 + .8)); a = ramp(t, up_, up_ + .4) - 1.; g = ramp(t, seat - .25, seat + .1) - ramp(t, seat + 1.5, seat + 1.8)
    low = 1 - ramp(t, up_ - .1, up_ + .25); lid = lids(t, 1.1, s0 + 1.7, up_ - .05, c.on(36) + .5, seat + 1.45, T - .5) or ('low' if low > .5 else 'calm'); y = 58 - round(8 * ramp(t, s0, s0 + 1.4)) + round(100 * ramp(t, s0 + 1.9, s0 + 3.6))
    p = face((lid, round(9 * g - 3 * (1 - g) * (low < .5)) if low < .5 else 0, round(6 * low + 1 * (low < .5)), 1.), 'uneasy' if t > s0 + 1.6 else 'calm', 'press' if s0 < t < s0 + 2.4 else 'uneasy' if t > up_ else 'calm', round(2 * low), br, on_him(t))
    img = compose([(lay(wall), 5 * (t / T - .5), 0, room(t))] + p + (bk := cov(w, y, .92, (br, br)))); return breath(snow(img, t, 80, wind=9, him=p + bk), t, 292, 180, [.5 + 2.9 * i for i in range(8)], skin(p), .8, 1.9)

def c9_frozen(t, T, c):
    w1 = c.word(64, 8); b0 = max(.3, c.word(64, 3)); q = t - b0 - .8; r_ = 30 * ramp(q, 0, .9) * (1 - ramp(q, 1.7, 4.2)); tear = ramp(t, w1 + .4, w1 + 1.) - ramp(t, c.word(64, 16), c.word(64, 16) + .5); x, y = path(t, [(0, 300, 120), (w1, 330, 120), (w1 + 1.4, 372, 150), (T, 344, 116)])
    img = hands_book('stuck', (x + .5 * sway(t), y, 230, 1.06), .22, t, 0, 1, over=frozen(r_, 4, 14), hx=(0, round(-8 * tear - 2 * tear * np.sin(t * 5))), hy=(0, round(-10 * tear)))
    for b in (b0, b0 + 1.1, c.off(64) + .1): img = mist(img, 292, 262, t - b, 2.2, .85); img = mist(img, 312, 226, t - b - .25, 2., .7)
    return snow(img, t, 40, li=.3 + lamp(x, y, 230, .7))

def c9_close(t, T, c):
    f = ramp(t, .08 * T, .60 * T); w = round(92 - 83 * f); br = round(.5 + .5 * np.sin(t * 1.8 + .8)); aw = c.word(65, 6); lid = lids(t, .25 * T, aw - .1) or ('low' if t < aw else 'calm'); a = ramp(t, aw, aw + .4)
    p = face((lid, round(-8 * a), round(6 * (1 - a) + a), 1.), 'uneasy', 'press' if t > aw else 'calm', 1, br, on_him(t))
    img = compose([(lay(wall), 14 + 3 * t / T, 0, room(t, .9))] + [(L, dx, dy, li) for L, dx, dy, li in p] + (bk := cov(w, 40 + round(8 * f + 104 * ramp(t, .66 * T, .95 * T)), .9, (br, br)))); return breath(snow(img, t + 5, 80, wind=4, him=p + bk), t, 292, 180, (.4, 3.1, 5.8), skin(p), .8, 1.9)

def pose(t, keys):   # finger: keys [(time, joints)]
    for (a, P), (b, Q) in zip(keys, keys[1:]):
        if t < b: f = ramp(t, a, b); return [(x0 + (x1 - x0) * f, y0 + (y1 - y0) * f) for (x0, y0), (x1, y1) in zip(P, Q)]
    return keys[-1][1]
def c10_finger(t, T, c):
    hov, touch = c.on(67) - .7, c.off(67) + .1; op = c.on(68) - 1.7; bye = op + .5; gone = c.off(68) + .1; n = int(round(TURN * ramp(t, op + .5, op + 1.9)))
    J = pose(t, [(.8, FAR), (hov, OVER), (touch - .5, OVER), (touch, REST), (bye - .4, REST), (bye + 1.9, FOLD), (bye + 2.3, FOLD), (gone + .3, [(x + 150, y - 14) for x, y in FOLD])]); still = 1 - ramp(t, touch - .4, touch) + ramp(t, bye, bye + .4); J = [(x + .5 * i * np.sin(t * 1.1 - i * .5) * still, y + 1.3 * np.sin(t * 1.5 - i * .7) * (i > 1) * still) for i, (x, y) in enumerate(J)]
    tx, ty = J[-1]; pu = 1 + .10 * np.sin(t * 2.3) + .04 * np.sin(t * 6.1); near = lamp(tx, ty + 6, 175, 1.05, 1.1, 1.) * pu; rad = 150 * ramp(t, touch + .25, op + .7) ** 1.25 if t > touch else 0
    pool = lamp(270 + sway(t), 90, 270, .58); li = np.maximum(.24 + pool, .18 + near); after = ramp(t, bye + .6, gone); li = li + after * lamp(250 + sway(t), 110, 250, .36); stiff = ramp(t, hov - 1.6, hov - .9); lit = np.clip(np.maximum(.62 + .4 * pool, .50 + .75 * near), 0, 1.15)
    pg = lay(leaf, 'stuck', 'wrong', n) if n else 'stuck'; hold = ramp(t, op + .2, op + .7) - ramp(t, op + 1.9, op + 2.6)
    ov = [] if n else frozen(rad); F = long_finger(J, float(pu)) if tx < W + 30 or J[-3][0] < W + 40 else None
    img = hands_book(pg, amb=0, t=t if stiff < .5 else 0, tremble=stiff > .5 and t < op, over=ov, hx=(0, round(4 * stiff + 26 * hold)), hy=(0, round(6 * stiff + 26 * hold)), li=li)
    if t > touch: img = drops(img, t, touch + 1.1, op + .6)
    for i in range(9):   # steam where the ice turns to water
        b = touch + .5 + i * .62
        if b < op + 1.4: img = mist(img, TIP[0] - 46 + 27 * (i % 4), TIP[1] + 6 + 14 * (i % 3), t - b, 1.9, .5)
    if F is not None:
        fm = F.m[PAD:PAD + H, PAD:PAD + W] > 0; off = 5 + round(12 * (1 - ramp(t, touch - .5, touch))); sd = sh(fm, -off // 2, off); img[sd & ~fm] = (img[sd & ~fm] * .62).astype(np.uint8)
        fi = compose([(F, 0, 0, lit)]); img = np.where(fm[..., None], fi, img)
    if tx < W + 60: img = bloom(img, tx, ty, 84, (246, 116, 44), .40 * pu); img = bloom(img, tx, ty, 17, (255, 220, 150), .5 * pu, 3); img = smoke(img, tx, ty, t) if 4 < tx < W - 24 and ty > 20 else img
    return snow(img, t, 16, wind=2, li=.25)

def c10_page(t, T, c):
    x, y = path(t, [(0, 250, 110), (c.on(69), *row(-1, .5, 60)), (c.word(69, 8), *row(-1, 1, 100)), (c.word(69, 10), *row(-1, 4, 90)), (c.word(69, 16), *row(1, 0, 60)), (c.off(69), *row(1, 1, 90)), (T, *row(1, 5, 84))])
    return snow(hands_book('wrong', (x + .35 * sway(t), y, 150, 1.08), .17, t, round(3 - 6 * t / T), 1), t, 14, wind=2, li=.3)

def c10_turn(t, T, c):
    dn = ramp(t, .2, c.on(74) + .7); e1 = c.word(74, 1) + .15; tn = c.word(74, 5) + .1; q = t - tn; br = round(.5 + .5 * np.sin(t * 2. + .8)); glow = lamp(500, 150, 230, .42) * ramp(t, tn, T); bg = [(lay(wall), round(4 * (.5 - t / T)), 0, room(t) + glow)]; bk = cov(92, round(8 + 68 * dn), .85, (br, br)); lk = ramp(t, e1, e1 + .8)
    def a(): return face((lids(t, e1 - .2) or ('shut' if q > -.06 else 'half' if q > -.14 else 'low' if t < e1 else 'calm'), round(9 * lk), round(5 * (1 - lk)), 1.), 'uneasy' if t > e1 else 'calm', 'calm', round(2 * (1 - lk)), br, on_him(t) + glow * .5, x=-6 + round(4 * ramp(t, e1 + .4, tn)))
    def b(): v = ramp(q, .35, T - tn - .2); return face(('shut' if q < .12 else 'half' if q < .20 else lids(t, tn + 1.5) or 'calm', round(3 + 3 * v), 0, 1.), (0, round(4 * v)), 'shut', 0, br, on_him(t) + glow * .5, x=-20 + round(3 * ramp(q, 0, .8)), turned=True)
    p = a() if q < 0 else b(); img = compose(bg + p + bk); s_ = skin(p)
    if -.10 <= q < .10: img = dissolve(compose(bg + a() + bk), compose(bg + b() + bk), (q + .10) / .20)
    return breath(snow(img, t, 18, wind=2, him=p + bk), t, 292 - 30 * (q > 0), 180, (.6, 3.2, tn + .8, tn + 3.2), s_, .7, 1.8)

def c10_elsie(t, T, c):
    m = c.mouth(75, t); go = c.on(75); br = round(.5 + .5 * np.sin(t * 2. + .8)); glow = lamp(500, 150, 250, .42); after = t > c.off(75); p = face((lids(t, .45) or 'calm', 6, 0, 1.), (2, 6), 'small' if after and t < c.off(75) + .16 else ('shut', 'small', 'mid')[m], -round(ramp(t, go - .5, go)), br, on_him(t) + glow * .5, x=-17, turned=True)
    bk = cov(92, 76, .85, (br, br)); return breath(snow(compose([(lay(wall), -2, 0, room(t) + glow)] + p + bk), t + 7.6, 18, wind=2, him=p + bk), t, 274, 180, (go - .02,), skin(p), .8, 1.6)

def c11_page(t, T, c):
    a, b = .35, c.on(77) + .1; n = int(round(TURN * ramp(t, a, b))); W_ = lambda n: c.word(77, n); hold = ramp(t, 0, .35) - ramp(t, b, b + .7); x, y = path(t, [(0, 300, 110), (b, *row(-1, 0, 70)), (W_(6), *row(-1, 1, 60)), (W_(9), *row(-1, 3, 90)), (W_(15), *row(1, 1, 80)), (W_(20), *row(1, 3, 60)), (c.off(77), *row(1, 4, 80)), (T, *row(-1, 6, 90))])
    return snow(hands_book(lay(leaf, 'wrong', 'promise', n), (x + .35 * sway(t), y, 150, 1.08), .18, t, 0, 1, hx=(0, round(28 * hold)), hy=(0, round(30 * hold))), t, 14, wind=2, li=.3)

def c11_truth(t, T, c):
    W_ = lambda n: c.word(82, n); x, y = path(t, [(0, 200, 90), (c.on(82), *row(-1, 2, 90)), (W_(12), *row(-1, 6, 90)), (W_(14), *row(1, 0, 40)), (W_(17), *row(1, 0, 110)), (W_(18), *row(1, 1, 60)), (W_(22), *row(1, 2, 60)), (W_(26), *row(1, 3, 70)), (c.off(82), *row(1, 4, 60)), (T, *row(1, 7, 88))])
    return snow(hands_book('truth', (x + .3 * sway(t), y, 132, 1.08), .16, t, round(4 - 8 * t / T), 1), t, 14, wind=2, li=.3)

def c11_left(t, T, c):
    u = c.on(83) + .15; look = t > u + .1; two = c.word(83, 7); dim = 1 - .75 * ramp(t, two, c.off(83) + .4); hear = t > T - .75; lid = lids(t, u, c.word(83, 5) + .2) or ('low' if not look else 'calm'); br = round(.5 + .5 * np.sin(t * 1.5 + .8)) * (t < c.off(83))
    p = face((lid, 8 if hear else 0, 0 if hear else 2 if look else 6, 1.), 'uneasy' if t > two else 'calm', 'press' if t > c.off(83) else 'calm', 0 if hear or look else 2, br, on_him(t) * (1 if dim > .6 else .84), spark=dim if not hear else .8)
    img = compose([(lay(wall), 3 * (t / T - .5), 0, room(t) * (.72 + .28 * dim))] + p + (bk := cov(92, 72, .85 * (.8 + .2 * dim), (br, br)))); return breath(snow(img, t, 18, wind=2, him=p + bk), t, 292, 180, (.6, 3.4, c.off(83) + .3), skin(p), .7, 1.8)

def c11_end(t, T, c):
    W_ = lambda n: c.word(89, n); l, r_, us = W_(5) - .1, W_(7) + .15, c.off(89) + .35; dx = -9 if l < t < r_ else 9 if r_ <= t < us else 0; lid = lids(t, l - .1, r_ - .12, us - .1, c.on(90) - .7) or 'calm'; o0 = c.off(90) + .2
    on = 1 - ramp(t, o0, o0 + .5); buzz = 1 - .14 * (c.on(90) - 1.5 < t < c.on(90) - 1.35); sp = 1 - ramp(t, o0 + .45, o0 + .9); br = round(.5 + .5 * np.sin(t * 1.9 + .8)) * (t < o0)
    if sp <= .02 and on <= .02: return np.zeros((H, W, 3), np.uint8)
    p = face((lid, dx, 0, 1.), 'uneasy' if t > r_ else 'calm', 'press' if t > us else 'calm', 0, br, on_him(t) * on * buzz, spark=sp)
    img = bloom(compose([(lay(wall), 3 * (t / T - .5), 0, room(t) * on * buzz)] + p), 240, 330, 190, (255, 176, 88), .16 * on); img = snow(img, t, 24, wind=3, li=float(on), him=p) if on > .05 else img
    return breath(img, t, 292, 180, (.7, 3.5, 6.2) if t < o0 else (), skin(p), .7, 1.8)
if __name__ == '__main__':   # self-check: every shot of this module draws at start, middle and end, and says how long a frame takes
    import time, film
    for n, m, a, b in film.cut:
        if m == 'reading' and (not sys.argv[1:] or n in sys.argv[1:]):
            for q in (a, (a + b) // 2, b - 1): film.frame(q)
            z = time.time(); [film.frame(a + (b - a) * i // 12) for i in range(12)]; z = time.time(); [film.frame(a + (b - a) * i // 12) for i in range(12)]; print(n, 'ms per frame', round((time.time() - z) / 12 * 1000))
