import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# near: he keeps his eyes open and on us; a child counts on, and with every number the tall one is closer behind him.
import face as F, wren
from face import got, go, bump, P_, E_, D_, lid, mood, breath, flick
from print import upright, skull
from two import paste
from wren import S, crv
FOUR, FIVE, SIX = .10, .42, .74          # shares of T: the words. It is there on the word; the fog closes just before it
SOFT = .13                               # seconds the fog takes to close, and again to open
def hand(L):   # outside, flat on the glass over his shoulder: four fingers and a thumb, far too long
    k = L.ell(250, 92, 11, 13) | L.line([(256, 96), (300, 118)], 12)
    for p in ([(243, 88), (222, 66), (208, 38)], [(246, 82), (234, 50), (229, 17)], [(251, 80), (251, 46), (253, 11)], [(257, 84), (265, 56), (274, 28)], [(244, 98), (227, 101), (213, 92)]):
        k |= L.line(p, 5) | L.ell(*p[1], 3.6, 3.6) | L.ell(*p[2], 3, 4.5)
    return sh(k, -14, 0)   # all of it inside the picture
def bowed(L):   # it has come down to him: the same long head, now huge, tipped towards his ear, on its neck and shoulders
    k = skull(L, 231, 168, 116, 22) | L.poly(crv([(300, 236), (272, 240), (248, 247), (235, 262), (229, 300), (226, 400), (300, 400)]))
    for p in crv([(249, 208), (256, 226), (262, 250)], False): k |= L.ell(*p, 7.5, 7.5)
    return k
def stage(n):   # 1 a few steps away / 2 at the glass, as in ear / 3 bent down to him, a hand on the pane
    if n == 2: return F._tall(0)
    L = Layer()
    for f in ((lambda L: upright(L, 236, 268, 236),) if n < 2 else (bowed, hand)):
        k = f(L)
        L.put(k, 'void', S(1)); L.put(k & ~(sh(k, 1, 0) & sh(k, 0, 1)), 'fog1', S(7))
    if n < 2: L.m[(L.yy - 235) / 34 > np.pad(BAYER, PAD, 'wrap')] = 0   # its feet are lost in the fog
    return L
def near(t, T, look=0):
    u = t / T; Z = (1.16, -52, -2); z = Z[0]; fl = flick(t); d = [t - s * T + SOFT for s in (FOUR, FIVE, SIX)]; n = sum(q >= 0 for q in d); there = n and F.ease(min(1, min(map(abs, d)) / SOFT))   # before FOUR the window is empty: it has gone from where it stood
    fear = .4 * go(u, FIVE, FIVE + .06) + .6 * go(u, SIX, SIX + .06); dx = round(9 * max(look, go(u, SIX + .02, .95)) * z) / z
    br = breath(min(t, SIX * T), 3); nod = round(-bump(u, FIVE, FIVE + .12) - go(u, SIX, SIX + .05)); C = lambda n: (D_(Z, 112, 196, n), 0, br, fl); H_ = lambda L: (L, 0, nod, fl)   # from SIX on he holds his breath
    G = F.box_(t, (-46, 28, 160, 290), (-150, -14, 270, 420), 1, 0); wisp = got('wisp', lambda: blobs((H, W), 31, 34, 2)[..., None])
    img = compose([(got('pale', F._pale), 0, 0, 1), G[1], G[2]])
    if n: img = paste(img, [(got(('stage', n), lambda: stage(n)), 0, 0, 1)], there + wisp * there * (1 - there))
    img = paste(img, G[4:] + [C('f_back'), H_(P_(*Z, 'f_head')), H_(E_(*Z, 'f_eyes', lid(13 + round(2 * fear) / 2, F.blink(t - .24 * T)), dx, round(.5 * fear), round(.94 - .12 * fear, 2))), H_(E_(*Z, 'f_brows', mood(.5 + .5 * fear))), H_(P_(*Z, 'f_mouth', 'uneasy')), H_(P_(*Z, 'f_hat')), C('f_body'), H_(D_(Z, 112, 196, 'phone_arm'))])
    return F.motes(F.cord(img, 84.5 * z + Z[1], 261.3 * z + Z[2] + nod, t, 40), t)
def listen(t, T): return near(t, 40, go(t / T, .56, .68))   # the same place earlier on: he listens, and on 'ten' he looks at the window: nobody

if __name__ == '__main__':   # python3 near.py [folder]: contact sheets, the three words at full size, time, shape and type
    import time; from engine.short import caption, mark; O = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/087405508710/scratchpad/p7/near'; os.makedirs(O, exist_ok=True); T = 2.8; near(0, T); a, c = [], []
    for i in range(round(T * FPS)): b = time.time(); a.append(near(i / FPS, T)); c.append(time.time() - b)
    for i in (0, 40, 83): assert a[i].shape == (H, W, 3) and a[i].dtype == np.uint8 and np.array_equal(a[i], near(i / FPS, T))
    assert all((p != q).any() for p, q in zip(a, a[3:]))   # something always moves
    m = [p.mean() for p in a]; j = max(abs(p - q) for p, q in zip(m, m[1:])); assert j < 4, (j, np.round(m, 1))   # the whole picture never jumps in brightness
    assert not wren.f_mouth.cache_info().currsize and not wren.f_talk.cache_info().currsize   # nothing left in wren's own memory
    print('frame mean %.3f max %.3f' % (np.mean(c), max(c)), 'biggest step of the mean %.2f, light %.0f to %.0f' % (j, min(m), max(m)))
    at = lambda s: a[min(len(a) - 1, round(s * T * FPS))]; three = [at(FOUR + .08), at(FIVE + .08), at(.97)]; w = [('SIX.', 0)]
    save(np.hstack([a[0], *three]), f'{O}/sheet.png', 1); save(np.hstack([p[:270, 100:] for p in a[round(SIX * T * FPS) - 6:][:8]]), f'{O}/fade.png', 1); save(np.hstack([p[90:260, 20:] for p in a[-21::3]]), f'{O}/eyes.png', 1)
    for n, p in zip(('four', 'five', 'six'), three): save(p, f'{O}/{n}.png', 2)
    save(caption(mark(three[2], 322), 1, [(0, 9, dict(who='line'), w)], 300), f'{O}/cap.png', 2)
