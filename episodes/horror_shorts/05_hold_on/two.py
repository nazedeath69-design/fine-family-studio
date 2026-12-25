import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# Two voices, both his: left (the frightened reflection speaks), right (the kind one speaks), both, torn. The real Wren never opens his mouth.
import numpy as np, wren
from face import P_, E_, D_, got, lids, blink, bump, go, breath, flick, box_, cord, motes, mood
from wren import S, strand
# all times are shares of T
MOUTH_L = [(0, 'uneasy'), (.12, 'half'), (.16, 'open'), (.27, 'half'), (.32, 'uneasy'), (.37, 'half'), (.41, 'open'), (.49, 'half'), (.55, 'uneasy')]   # Hold on
MOUTH_R = [(0, 'smile'), (.18, 'half'), (.21, 'open'), (.33, 'half'), (.39, 'smile'), (.44, 'half'), (.47, 'open'), (.57, 'half'), (.62, 'smile')]     # Hang up
BOTH, LOOK_L, LOOK_R, ALL = .50, .58, .69, .82                # both: the reflections' eyes go to him / his eyes left / right / all three look at us
SCARED, KIND = .30, .78                                       # torn: his eyes go left / right, and that reflection comes up
COLD, SOFT = ((98, 146, 136), .68, .86), ((78, 124, 200), .62, .78)   # tint, how much of it, how solid: the frightened one is clear, the kind one thinner and bluer
wren.BROW.setdefault('kind', ((-2, 0), (-2, 0)))

def kind_mouth(m):   # f_talk with the corners up: closed lips and a faint smile, or speaking. __wrapped__: f_talk's own memory would keep the first size and place for everybody
    c, y = wren.CX, 223
    if m != 'smile':
        L = wren.f_talk.__wrapped__(m); L.put(L.rect(c - 14, y - 1, 3, 2) | L.rect(c + 12, y - 1, 3, 2), 'skin', S(3)); return L
    L = wren.Layer(); L.put(strand(L, [(c - 14, y - 2), (c - 8, y + 1), (c, y + 2), (c + 8, y + 1), (c + 14, y - 2)]), 'skin', S(2)); L.put(L.rect(c - 16, y - 3, 2, 2) | L.rect(c + 15, y - 3, 2, 2), 'skin', S(3))
    L.put(L.rect(c - 4, y + 4, 9, 2), 'skin', S(7)); L.put(strand(L, [(c - 6, y + 8), (c, y + 9), (c + 6, y + 8)]), 'skin', S(4)); return L
def at(keys, u): return [m for s, m in keys if s <= u][-1]
def flip(k, L):   # mirror image, kept
    def make(): o = Layer.__new__(Layer); o.m, o.s, o.e = L.m[:, ::-1], L.s[:, ::-1], L.e[:, ::-1]; return o
    return got(('flip', k), make)
def paste(img, parts, a=1., tint=None, k=0.):   # painted layers on a finished picture; with a tint: as dark glass gives them back, see-through
    q = np.zeros((H, W), bool)
    for L, dx, dy, _ in parts: q |= L.m[PAD - dy:PAD - dy + H, PAD - dx:PAD - dx + W] > 0
    c = compose(parts).astype(np.float32)
    if tint: c = c * (1 - k) + c.mean(2, keepdims=True) / 128 * np.array(tint, np.float32) * k
    return np.where(q[..., None], np.minimum(255, img * (1 - a) + c * a), img).astype(np.uint8)
def mirror(img, who, z, x, oy, up, dx, dy, m, a=1., dyy=0, iris=1.):   # one of the two in the glass. x = middle of the face, dx = where the eyes go, both on the screen
    kind = who == 'kind'; Z = (z, round(W - 1 - x - wren.CX * z), oy); q = lambda v: round(v * z) / z; lid = 'shut' if up < 3 else lids(round(up))
    N = [(P_, 'f_back'), (P_, 'f_head'), (E_, 'f_eyes', lid, -q(dx), q(dy), iris), (E_, 'f_brows', 'kind' if kind else 'terrified'), (E_, kind_mouth, m) if kind else (E_, 'f_talk' if m in ('half', 'open') else 'f_mouth', m), (P_, 'f_hat'), (P_, 'f_body'), (P_, 'phone_arm')]
    tint, k, solid = SOFT if kind else COLD
    return paste(img, [(flip((Z, *n[1:]), n[0](*Z, *n[1:])), 0, dyy, 1.) for n in N], solid * a, tint, k)
def pane(img, B, x):   # what lies on the glass in front of a reflection: the lamp's slanting streaks (x = where they cross the middle of the face), then the bars
    q = XX + .5 * (YY - 160) - x; k = ((np.abs(q) < 11) | (np.abs(q - 21) < 3)) & (YY < 300); img = img.copy(); img[k] = (img[k] * .84 + np.array((118, 158, 176)) * .16).astype(np.uint8); return paste(img, B[4:])
def edge(img, t, Z, dx=0):   # the real one, near us and out of the light: only the lamp's line on hat and shoulder
    br = breath(t); return paste(img, [(P_(*Z, n), dx, b, .42) for n, b in (('f_back', br), ('f_head', 0), ('f_hat', 0), ('f_body', br), ('phone_arm', 0))])

def left(t, T):   # Hold on
    u = t / T; B = box_(t, (-50, 12, 232, 330), (-60, 4, 300, 420), 1, round(1 - 2 * u)); m = at(MOUTH_L, u); s = bump(u, .08, .62)
    img = mirror(compose(B[:-1]), 'scared', 1.42, 104, -66, 14, 1.5 * s, 0, m, .94 + .06 * s, round(breath(t, 3.1) - 2 * s), .84)
    return motes(edge(pane(img, B, 150), t, (1.42, 141, -62)), t)
def right(t, T):   # Hang up
    u = t / T; B = box_(t, (-50, 30, 256, 330), (-60, 4, 300, 420), 2, round(1 - 2 * u)); m = at(MOUTH_R, u); s = bump(u, .08, .60)
    img = mirror(compose(B[:-1]), 'kind', 1.42, 164, -66, 6 * blink(t - .64 * T), -1.5 * s, 0, m, .94 + .06 * s, round(breath(t, 1.8) + 2 * s))
    return motes(edge(pane(img, B, 206), t, (1.42, -250, -40)), t)
def both(t, T):   # him, and two of him in the glass, each in his own pane
    u = t / T; fl = flick(t); B = box_(t, (-50, -12, 130, 272, 330), (-60, 2, 250, 400), 1, 0); g = compose(B[:-1])
    k = go(u, BOTH, BOTH + .05) - go(u, ALL, ALL + .05); pre = 1 - go(u, BOTH, BOTH + .05)
    a = mirror(g, 'scared', 1.06, 63, -88, 14 * blink(t - .16 * T), 8 * k - 4 * pre, 5 * k, 'uneasy', 1, breath(t + .8, 2.6), .84)
    b = mirror(g, 'kind', 1.06, 207, -88, 6 * blink(t - .32 * T), -8 * k + 4 * pre, 5 * k, 'smile', 1, breath(t + 1.7, 1.8))
    img = pane(np.where(XX[..., None] < 135, a, b), B, 236); a, b, c = go(u, LOOK_L, LOOK_L + .04), go(u, LOOK_R, LOOK_R + .05), go(u, ALL, ALL + .05); dx = round(-7 * a + 14 * b - 7 * c); dy = round(-2 * a + 2 * c)
    Z = (.86, 22, 74); br = breath(t); w = go(u, BOTH + .02, LOOK_L); nod = round(-bump(u, BOTH, BOTH + .12) + go(u, ALL, ALL + .1)); I = lambda n, *a: P_(*Z, n, *a); F = lambda L: (L, 0, nod, fl)
    img = paste(img, [(I('f_back'), 0, br, fl), F(I('f_head')), F(E_(*Z, 'f_eyes', 'shut' if blink(t - .06 * T) < .3 else lids(round(11 + 3 * w)), dx, dy, 1 - .12 * round(w, 1))), F(E_(*Z, 'f_brows', mood(.8 * w))), F(I('f_mouth', 'calm')), F(I('f_hat')), (I('f_body'), 0, br, fl), (I('phone_arm'), 0, nod, fl)])
    return motes(cord(img, 84 * .86 + 22, 262 * .86 + 74 + nod, t, 82), t)
def torn(t, T):   # his eyes, the receiver, and half a face at the edge of the pane on either side. He leans away from the one he looks at
    u = t / T; fl = flick(t); B = box_(t, (-60, -12, 272, 330), (-60, 12, 300, 420), 2, 0); z = 1.42
    l = go(u, SCARED - .06, SCARED + .05) - go(u, .50, .60); r = go(u, KIND - .10, KIND) - go(u, .94, 1.02); img = compose(B[:-1])
    if l > 0: img = mirror(img, 'scared', 1.15, -4, -60, 14, 5, 2, 'uneasy', l, breath(t, 3.1), .84)
    if r > 0: img = mirror(img, 'kind', 1.15, 275, -60, 6, -5, 2, 'smile', r, breath(t, 1.8))
    img = pane(img, B, 262); e0, e1, e2 = go(u, SCARED - .02, SCARED + .02), go(u, .52, .56), go(u, KIND - .02, KIND + .02)
    g = round((-8 * (e0 - e1) + 8 * e2) * z) / z; w = abs(g) / 8; X = round(30 * go(u, SCARED - .20, SCARED + .04) - 58 * go(u, .52, KIND)); br = breath(t); up = lids(round(11 + 2.4 * w)) if blink(t - .56 * T) > .3 else 'shut'
    def him(b):   # painted for a place b px to the right: a layer has only PAD px to spare
        Z = (z, -50 + b, -68); C = lambda n: D_(Z, 135 + b, 170, n); F = lambda L: (L, X - b, 0, fl)
        return [(C('f_back'), X - b, br, fl), F(P_(*Z, 'f_head')), F(E_(*Z, 'f_eyes', up, g, 0, 1 - .1 * round(w, 1))), F(E_(*Z, 'f_brows', mood(.3 + .6 * max(0, -g) / 8))), F(P_(*Z, 'f_mouth', 'calm')), F(P_(*Z, 'f_hat')), (C('f_body'), X - b, br, fl), (C('phone_arm'), X - b, 0, fl)]
    got('him', lambda: [him(b) for b in (-24, 0, 24)]); img = paste(img, him(24 * round(X / 24)))
    return motes(cord(img, 84 * z - 50 + X, 262 * z - 68, t, 52 + X), t, 5)

if __name__ == '__main__':   # python3 two.py [folder]: contact sheet, time of a frame, shape and type
    import time; O = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/087405508710/scratchpad/p5/two'; os.makedirs(O, exist_ok=True)
    assert at(MOUTH_L, .2) == at(MOUTH_R, .25) == 'open' and at(MOUTH_L, .9) == 'uneasy' and at(MOUTH_R, .9) == 'smile'
    first = left(0, 1.6)
    for f, T in ((left, 1.6), (right, 1.6), (both, 2.5), (torn, 3.2)):
        f(0, T); fr, ts = [], []
        for t in (0, .25 * T, .5 * T, .75 * T, T - 1 / FPS): a = time.time(); i = f(t, T); ts.append(time.time() - a); assert i.shape == (H, W, 3) and i.dtype == np.uint8; fr.append(i)
        n = []; tt = []
        for k in range(int(T * FPS)): a = time.time(); n.append(f(k / FPS, T)); tt.append(time.time() - a)
        d = [np.abs(a.astype(int) - b).mean() for a, b in zip(n, n[1:])]; assert all((a != b).any() for a, b in zip(n, n[3:])), f.__name__   # something always moves
        print(f.__name__, 'slowest %.3f s, mean %.3f' % (max(tt), np.mean(tt)), 'biggest step %.1f at %.2f T' % (max(d), np.argmax(d) / len(n)), 'mean light %.0f' % np.mean(n)); save(np.hstack(fr), f'{O}/{f.__name__}.png', 1)
    assert (left(0, 1.6) == first).all() and not wren.f_mouth.cache_info().currsize and not wren.f_talk.cache_info().currsize   # no closer painting left in wren's own memory
