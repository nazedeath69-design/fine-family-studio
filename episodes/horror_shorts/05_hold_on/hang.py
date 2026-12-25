import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# The last shot, the choice: the card, the empty hook, and his free hand over it. It doesn't come down, and it doesn't go away.
# On "Ten" the tall one is in the box: its hand lies on the wall beside his.
import numpy as np, wren, phone
from wren import ease, crv, S
from phone import got, R, on
# all in shares of T: the edit puts sounds and words on them
STOP, STILL = .30, .46                 # the hand stands over the hook / it has stopped trembling
ASK, DIP = .48, .62                    # from here the lower part is dark for the two lines / the hook comes up to his palm and stays
TEN = .76                              # the word: its long hand is down on the wall in exactly this frame
LEAD = .15                             # seconds before it that the fingertips show at the edge
UP, DOWN = -18, 12                     # card and hook moved apart, so the hand fits between them
HX, HY = -72, 64                      # where hand_hook() stands in the end

def hand(f):   # wren.hand_hook on a tall layer, mirrored: his right hand holds the receiver, so this is the left one, from the left; its fingers f pixels higher: the further out, the more, the palm stays
    W_ = wren.hand_hook(); L = Layer(480, H); n = W_.m.shape[0]
    for a in 'mse':
        q = getattr(W_, a); o = getattr(L, a); o[:n] = q
        for i in range(f): c = W_.xx[0] < 286 - 34 * i; o[:n, c] = sh(o[:n], 0, -1)[:, c]
        o[:] = o[:, ::-1].copy()
    return L
def tall(c):   # near.hand from close by: four fingers and a thumb, far too long, on a thin wrist and arm from the right; c = 0 flat .. 1 fingers hooked
    L = Layer(); hold = lambda p: [(p[0][0] + (x - p[0][0]) * (1 - .1 * c), p[0][1] + (y - p[0][1]) * (1 - .3 * c)) for x, y in p]
    def limb(p, rad):   # straight bones, a thick joint at every point between them
        k = L.m > 255
        for (x, y), (x2, y2), r, r2 in zip(p, p[1:], rad, rad[1:]):
            n = int(np.hypot(x2 - x, y2 - y))
            for i in range(n + 1): w = i / n; a = r + (r2 - r) * w - 1.2 * np.sin(np.pi * w) ** .6; k |= L.ell(x + (x2 - x) * w, y + (y2 - y) * w, a, a)
        return k
    def skin(k): L.put(k, 'void', S(2)); L.put(k & ~sh(k, -1, 0), 'fog1', S(3)); L.put(k & ~(sh(k, 1, 0) & sh(k, 0, 1)), 'fog1', S(7))   # near-black, a thin cold edge
    F = [([(266, 312), (272, 264), (271, 226), (265, 194)], (7, 6, 5.4, 3.8)), ([(256, 310), (260, 240), (261, 194), (255, 159)], (7, 6.4, 5.6, 4)),
         ([(244, 310), (246, 238), (242, 198), (231, 167)], (7, 6.4, 5.6, 4)), ([(233, 314), (234, 262), (224, 233), (202, 220)], (7, 5.6, 5.2, 3.8)), ([(240, 352), (225, 343), (213, 328), (207, 302)], (11, 7, 5.4, 3.8))]
    palm = L.poly(crv([(224, 308), (232, 300), (252, 296), (270, 300), (273, 320), (264, 348), (262, 366), (242, 366), (235, 350), (226, 328)]))
    skin(limb([(252, 356), (257, 394), (292, 476)], (10.5, 10, 12)))
    for p, r in F: skin(limb(hold(p), r))
    k = palm; L.put(sh(k, 0, 1) & k, 'void', S(2)); o = L.m > 0; L.put(k & ~(sh(o, 1, 0) & sh(o, 0, 1)), 'fog1', S(7))   # the back of the hand runs into the fingers without an edge
    for p, r in F:
        q = hold(p); (x, y), (x0, y0) = q[3], q[2]; d = np.hypot(x - x0, y - y0); L.put(L.ell(x - (x - x0) / d, y - (y - y0) / d, 1.7, 2.6 if y0 - y > abs(x - x0) else 1.7), 'fog1', S(5))   # nail
        for x, y in q[1:3]: L.put(L.line([(x - 2, y - 2), (x + 1, y - 2)]) | L.line([(x - 2, y + 1), (x + 1, y + 1)]), 'fog1', S(2))   # creases
    for p, r in F[:4]: x, y = p[0]; L.put(L.line([(x, y + 4), (252 + (x - 248) * .3, 346)]) & k, 'fog1', S(1)); L.put(L.line([(x - 4, y + 1), (x - 1, y - 2), (x + 3, y - 1)]), 'fog1', S(3))   # sinews and knuckles
    return L
def come(q):   # q = seconds since TEN -> how far to the right it still is, how far off the wall 0..1, fingers hooked
    x = np.interp(q, [-LEAD, -.09, -.06, -.03, 0, .034, .067, .1], [66, 54, 40, 14, -2, -1, -1, 0]); return R(x), float(np.interp(q, [-.09, 0], [1, 0])), int(q < -.05)
def pose(t, T):   # -> x, y of the hand, how far the fingers are drawn back 0..2
    u = t / T; w = u / STOP; e = 1 - (1 - min(w, 1)) ** 2.4; x = HX - 122 * (1 - e)   # already on its way at t = 0
    y = HY - 6 - 12 * (1 - e) ** 4 + 8 * ease((w - .5) / .45) - 2 * ease((w - .97) / .25)   # glides in under the words, sinks a little too low, comes back
    k = (t - STOP * T) * 9; s = 0 <= k < (STILL - STOP) * T * 9 and (0, 1, 0, 0, 1, 0, 1, 0)[int(k) % 8]   # short shivers
    q = t - DIP * T - .10; f = np.interp(q, [0, .10, .75, 1.15], [0, 2, 2, 0]); g = ease((t - TEN * T - .10) / .22); f = max(f, 4 * g)   # its hand is there: his fingers draw back, and stay so
    return R(x - 7 * g) + s, R(y), R(f)
def visit(img, q, t, keep):   # cold light falls in with it, on the wall only; then its shadow, then the hand. keep = what lies before the wall
    x, up_, c = come(q); L = got(('tall', c), None); m = on(L, x, 0) > 0; g = ease((q + LEAD) / LEAD)
    a = np.floor(np.minimum(1, lamp(262, 262, 160, 1.7, .72, 1.25)) * 8 + BAYER * .9) / 8 * g * (.95 + .05 * np.sin(t * 2.1) + .02 * np.sin(t * 9))   # bands, as in bloom
    lit = np.clip(img + (np.array((112, 160, 176)) - img * .4) * a[..., None], 0, 255).astype(np.uint8); lit[keep] = img[keep]
    d = R(4 + 12 * up_); s = (on(L, x - d, d + 2) > 0) & ~keep; lit[s] = (lit[s] * .34).astype(np.uint8)
    a = compose([(L, x, 0, 1)]); lit[m] = a[m]; return lit
def hook(t, T):
    u = t / T; hx, hy, f = pose(t, T); d = R(np.interp(t - DIP * T, [-.12, 0, .22, .30, .40], [0, 1, -4, -4, -3])) if u > DIP - .1 else 0
    P, C = got('wall', phone.card_wall), got('strip', phone.strip); [got(('hook', i), lambda: phone.hook(i)) for i in range(-4, 2)]; [got(('hand', i), lambda: hand(i)) for i in range(5)]; [got(('tall', i), lambda: tall(i)) for i in range(2)]; K, A = got(('hook', d), None), got(('hand', f), None)   # every pose with the first frame
    li = phone.light(t, 130); pool = lamp(120 + 8 * np.sin(t * .8), 222, 170, .42); dark = 1 - (.18 + .18 * ease((u - ASK + .14) / .14)) * np.clip((YY - 278) / 22, 0, 1)
    m = on(A, hx, hy) > 0; far = np.where(sh(m, 9, 13), .42, 1); near = np.where(sh(m, 3, 5), .66, 1)   # his shadow: on the wall, on the hook that stands out from it
    parts = [(P, 0, DOWN, (li * .9 + pool) * dark * far), (K, 0, DOWN, (.1 + li + pool * .7) * near), (C, 0, UP, np.maximum(li, .98) * far), (A, hx, hy, np.maximum(li, .98))]; q = t - TEN * T; img = compose(parts)
    if q >= -LEAD - 1e-6: img = visit(img, q, t, m | (on(C, 0, UP) > 0) | (on(K, 0, DOWN) > 0))
    k = (on(K, 0, DOWN) == MATS['metal']) & ~m & (np.abs(XX - 210 + 230 * (t - DIP * T) / .5 + (YY - 240) * .4) < 5); img[k] = np.minimum(255, img[k].astype(int) + 54).astype(np.uint8)   # the lamp runs along the hook as it moves
    return phone.dust(img, t, 8, 22)

if __name__ == '__main__':
    import time; from engine.short import mark; O = '/tmp/claude-0/s/087405508710/scratchpad/p8/hang'; os.makedirs(O, exist_ok=True); T = 5.0; hook(0, T); fr, ts = [], []
    for t in (0, .15 * T, .3 * T, .5 * T, .65 * T, T - 1 / FPS): a = time.time(); i = hook(t, T); ts.append(time.time() - a); assert i.shape == (H, W, 3) and i.dtype == np.uint8; fr.append(i)
    assert (hook(.5 * T, T) == fr[3]).all() and max(ts) < .15, ts; a = [hook(k / FPS, T) for k in range(round(T * FPS))]; assert all((p != q).any() for p, q in zip(a, a[1:])), 'a frame stands still'
    hook(3, 6.2); print('ms', np.round(np.array(ts) * 1000)); save(np.hstack(fr[:3]), f'{O}/s1.png', 3); save(np.hstack(fr[3:]), f'{O}/s2.png', 3)
    save(np.hstack([a[k][120:290] for k in range(40, 50)]), f'{O}/run.png', 1); save(np.hstack([a[k][120:290] for k in range(88, 100, 2)]), f'{O}/dip.png', 1); Image.fromarray(fr[-1]).resize((360, 640), 0).save(f'{O}/w360.png')
    word = np.isin(on(phone.strip(), 0, UP), [MATS['void'], MATS['coat']]) & (YY > 58) & (YY < 126) & (XX > 30) & (XX < 240); assert word.sum() > 3000
    for k in range(round(T * FPS)): x, y, f = pose(k / FPS, T); L = got(('hand', f), None); m = sh(L.m, x, y)[PAD:PAD + H, PAD:PAD + W] > 0; assert not m[284:].any() and not (m & word).any(), k   # the words on the card and the edit's words stay free
    n = int(np.ceil(TEN * T * FPS)); n0 = int(np.ceil((TEN * T - LEAD) * FPS - 1e-6)); kept, TEN = TEN, 9; assert all((hook(k / FPS, T) == a[k]).all() for k in range(n0)), 'changed before the hand'; TEN = kept   # with TEN out of reach it is the old shot
    text = (XX >= 72) & (XX <= 198) & (YY >= 294) & (YY <= 412); rest = on(phone.strip(), 0, UP) > 0
    for k in range(n0, len(a)):
        q = k / FPS - TEN * T; x, _, c = come(q); m = on(got(('tall', c), None), x, 0) > 0; hx, hy, f = pose(k / FPS, T); own = on(got(('hand', f), None), hx, hy) > 0
        for dx, dy in ((0, 0), (2, 0), (-2, 0), (0, 2), (0, -2)): assert not (sh(m, dx, dy) & (rest | own | text | (on(got(('hook', -3), None), 0, DOWN) == MATS['metal']))).any(), k   # two pixels of air to the card, his hand, the hook, the edit's words
        assert q < .1 or x == 0, 'it does not stand still'
    ts = []
    for k in range(n0, n0 + 12): b = time.time(); hook(k / FPS, T); ts.append(time.time() - b)
    assert max(ts) < .15, ts; p = [pose(k / FPS, T) for k in range(n0, len(a))]; assert max(abs(i[0] - j[0]) for i, j in zip(p, p[1:])) <= 2, p   # his hand never jumps
    print('landed: frame', n, 'ms', round(max(ts) * 1000)); save(np.hstack([a[n0 - 1], a[n - 3], a[n], a[-1]]), f'{O}/ten.png', 2); save(np.hstack([a[k][130:, 150:] for k in range(n0, n + 9)]), f'{O}/ten_run.png', 1); Image.fromarray(a[n + 6]).resize((360, 640), 0).save(f'{O}/ten360.png')
