import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# The last shot, the choice: the card, the empty hook, and his free hand over it. It doesn't come down, and it doesn't go away.
import numpy as np, wren, phone
from wren import ease
from phone import got, R, on
# all in shares of T: the edit puts sounds and words on them
STOP, STILL = .30, .46                 # the hand stands over the hook / it has stopped trembling
ASK, DIP = .48, .62                    # from here the lower part is dark for the two lines / the hook comes up to his palm and stays
UP, DOWN = -18, 12                     # card and hook moved apart, so the hand fits between them
HX, HY = -72, 64                      # where hand_hook() stands in the end

def hand(f):   # wren.hand_hook on a tall layer, mirrored: his right hand holds the receiver, so this is the left one, from the left; its fingers f pixels higher: the further out, the more, the palm stays
    W_ = wren.hand_hook(); L = Layer(480, H); n = W_.m.shape[0]
    for a in 'mse':
        q = getattr(W_, a); o = getattr(L, a); o[:n] = q
        for i in range(f): c = W_.xx[0] < 286 - 34 * i; o[:n, c] = sh(o[:n], 0, -1)[:, c]
        o[:] = o[:, ::-1].copy()
    return L
def pose(t, T):   # -> x, y of the hand, how far the fingers are drawn back 0..2
    u = t / T; w = u / STOP; e = 1 - (1 - min(w, 1)) ** 2.4; x = HX - 122 * (1 - e)   # already on its way at t = 0
    y = HY - 6 - 12 * (1 - e) ** 4 + 8 * ease((w - .5) / .45) - 2 * ease((w - .97) / .25)   # glides in under the words, sinks a little too low, comes back
    k = (t - STOP * T) * 9; s = 0 <= k < (STILL - STOP) * T * 9 and (0, 1, 0, 0, 1, 0, 1, 0)[int(k) % 8]   # short shivers
    q = t - DIP * T - .10; f = np.interp(q, [0, .10, .75, 1.15], [0, 2, 2, 0])
    return R(x) + s, R(y), R(f)
def hook(t, T):
    u = t / T; hx, hy, f = pose(t, T); d = R(np.interp(t - DIP * T, [-.12, 0, .22, .30, .40], [0, 1, -4, -4, -3])) if u > DIP - .1 else 0
    P, C = got('wall', phone.card_wall), got('strip', phone.strip); [got(('hook', i), lambda: phone.hook(i)) for i in range(-4, 2)]; [got(('hand', i), lambda: hand(i)) for i in range(3)]; K, A = got(('hook', d), None), got(('hand', f), None)   # every pose with the first frame
    li = phone.light(t, 130); pool = lamp(120 + 8 * np.sin(t * .8), 222, 170, .42); dark = 1 - (.18 + .18 * ease((u - ASK + .14) / .14)) * np.clip((YY - 278) / 22, 0, 1)
    m = on(A, hx, hy) > 0; far = np.where(sh(m, 9, 13), .42, 1); near = np.where(sh(m, 3, 5), .66, 1)   # his shadow: on the wall, on the hook that stands out from it
    img = compose([(P, 0, DOWN, (li * .9 + pool) * dark * far), (K, 0, DOWN, (.1 + li + pool * .7) * near), (C, 0, UP, np.maximum(li, .98) * far), (A, hx, hy, np.maximum(li, .98))])
    k = (on(K, 0, DOWN) == MATS['metal']) & ~m & (np.abs(XX - 210 + 230 * (t - DIP * T) / .5 + (YY - 240) * .4) < 5); img[k] = np.minimum(255, img[k].astype(int) + 54).astype(np.uint8)   # the lamp runs along the hook as it moves
    return phone.dust(img, t, 8, 22)

if __name__ == '__main__':
    import time; from engine.short import mark; O = '/tmp/claude-0/s/087405508710/scratchpad/p5/hang'; os.makedirs(O, exist_ok=True); T = 4.8; hook(0, T); fr, ts = [], []
    for t in (0, .15 * T, .3 * T, .5 * T, .65 * T, T - 1 / FPS): a = time.time(); i = hook(t, T); ts.append(time.time() - a); assert i.shape == (H, W, 3) and i.dtype == np.uint8; fr.append(i)
    assert (hook(.5 * T, T) == fr[3]).all() and max(ts) < .15, ts; a = [hook(k / FPS, T) for k in range(round(T * FPS))]; assert all((p != q).any() for p, q in zip(a, a[1:])), 'a frame stands still'
    hook(3, 6.2); print('ms', np.round(np.array(ts) * 1000)); save(np.hstack(fr[:3]), f'{O}/s1.png', 3); save(np.hstack(fr[3:]), f'{O}/s2.png', 3)
    save(np.hstack([a[k][120:290] for k in range(40, 50)]), f'{O}/run.png', 1); save(np.hstack([a[k][120:290] for k in range(88, 100, 2)]), f'{O}/dip.png', 1); Image.fromarray(fr[-1]).resize((360, 640), 0).save(f'{O}/w360.png')
    word = np.isin(on(phone.strip(), 0, UP), [MATS['void'], MATS['coat']]) & (YY > 58) & (YY < 126) & (XX > 30) & (XX < 240); assert word.sum() > 3000
    for k in range(round(T * FPS)): x, y, f = pose(k / FPS, T); L = got(('hand', f), None); m = sh(L.m, x, y)[PAD:PAD + H, PAD:PAD + W] > 0; assert not m[284:].any() and not (m & word).any(), k   # the words on the card and the edit's words stay free
