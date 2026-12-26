import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# Wren's own shots: at the receiver (where, ear, behind, down, listen, last), the child long ago (child), the road (dark, ring), the other phone (other).
import face as F, box as B, wren
from face import got, go, bump, P_, E_, D_, lid, mood, breath, flick
from film_art import art
from two import paste
from wren import S, crv, ease
NOW = .72                 # where: "now"
ONCE = .62                # child: the line goes dead
ONHOOK = .70              # bye: the receiver is on its hook
GRIP = .34                # behind: she has stopped behind him
OFF, UP = .12, .62        # down: the receiver leaves his ear / he looks up
OUT = .45                 # dark: the lamp in the box goes out
LIT = .10                 # ring: the other lamp comes on
VOICE = .25               # listen: his own voice
SLIP = .30                # last: the eyes go to the corner

def face(t, Z, bg, ey, brow, mouth='uneasy', nod=0, arm=(0, 0), dim=(112, 196), body=1., cord=40, held=True):   # his face with the receiver, over whatever is behind him
    fl = flick(t); br = breath(t); z = Z[0]; C = lambda n: (D_(Z, *dim, n), 0, br, fl * body); H_ = lambda L: (L, 0, nod, fl)
    P = [C('f_back'), H_(P_(*Z, 'f_head')), H_(E_(*Z, 'f_eyes', *ey)), H_(E_(*Z, 'f_brows', brow)), H_(P_(*Z, 'f_mouth', mouth)), H_(P_(*Z, 'f_hat')), C('f_body')]
    img = paste(bg, P)
    if not held: return img
    a = D_(Z, *dim, 'phone_arm'); dx, dy = arm
    if abs(dx) > 23 or abs(dy) > 23: a = got(('arm', Z, dx, dy), lambda: F.lift_(a, dx, dy)); dx = dy = 0
    img = paste(img, [(a, dx, dy + nod, fl * body)]); return F.cord(img, 84.5 * z + Z[1] + arm[0], 261.3 * z + Z[2] + nod + arm[1], t, cord) if arm[1] < 90 else img

# ---------------------------------------------------------------- behind him: the woods at night, out of the box
@cached
def w_sky(): L = B.sky(150, 330); return L
@cached
def w_far(): return B.stand(Layer(), [(x, 420, w, 40 + (x * 7) % 90) for x, w in ((-10, 9), (18, 6), (52, 8), (88, 5), (120, 9), (150, 6), (186, 8), (214, 5), (246, 9), (280, 7))], 'fog2', .44, 135, 7)
@cached
def w_mid(): return B.stand(Layer(), [(x, 480, w, 60 + (x * 5) % 80) for x, w in ((4, 17), (72, 13), (170, 15), (232, 20))], 'fog3', .30, 135, 9)
def woods(t, v=0., x0=0):   # v = how fast he walks, px a second for the nearest trunks
    x = lambda k: int(np.clip(round(x0 + 20 * np.sign(v) - v * t * k), -23, 23)) if v else x0
    img = compose([(w_sky(), 0, 0, 1), (w_far(), x(.4), 0, 1), (w_mid(), x(1), 0, 1)]); return B.drift(img, t + 9, B.MIST, .5, 120, 400, 5, (13, 8))

# ---------------------------------------------------------------- where: the question, and she is right there
def dots(img, q, k):   # ten small amber lights in that long head: a dial
    x, y, a = 233 - 13 * q, 49 + 12 * q, np.radians(15 + 17 * q)
    for i in range(10):
        if i >= round(10 * k): break
        w = np.radians(-150 + 30 * i) + a; px, py = round(x + 8.5 * np.cos(w)), round(y + 8.5 * np.sin(w)); img[py:py + 2, px:px + 2] = (255, 176, 84)
    return bloom(img, round(x), round(y), 34, (255, 150, 60), .30 * k) if k else img
def where(t, T):
    u = t / T; Z = (1.2, -43, -8); z = Z[0]; q = round(48 * go(u, 0, 1.)) / 48; w = go(u, NOW, NOW + .1); G = F.box_(t, (-34, 40, 172, 290), (-150, -14, 194, 330, 466), 1, 0)
    img = compose([(got('pale', F._pale), 0, 0, 1), G[1], G[2], G[3], (got(('tall', q), lambda: F._tall(q)), 0, 0, 1)]); img = dots(img, q, go(u, .05, .55)); img = paste(img, G[4:])
    img = face(t, Z, img, (lid(13 + 1.5 * w, F.blink(t - .16 * T)), round(-1 * bump(u, .3, .6)), 0, round(.94 - .1 * w, 2)), mood(.4 + .5 * w), 'uneasy', round(-1.5 * bump(u, NOW, NOW + .2)))
    return F.motes(img, t)

# ---------------------------------------------------------------- ear: out on the way, the voice asks again
def ear(t, T):
    u = t / T; Z = (1.35, -48, -52); z = Z[0]; a = go(u, .12, .30); w = go(u, .34, .5); s = t * 2 * np.pi * 1.7; nod = round(1.6 * np.sin(s)); fl = flick(t); C = lambda n: (D_(Z, 130, 190, n), 0, nod, fl); H_ = lambda L: (L, 0, nod, fl)
    P = [C('q_back'), H_(P_(*Z, 'q_head')), H_(E_(*Z, 'q_eyes', lid(12 + 2 * w, F.blink(t - .7 * T)), round(-7 * a * z) / z, round(1.5 * a * z) / z, round(1 - .1 * w, 2))), H_(E_(*Z, 'q_brows', round(3 * w), round(5 * w))), H_(P_(*Z, 'q_mouth', 'shut')), H_(P_(*Z, 'q_hat')), C('q_body'), C('phone_arm_q')]
    return F.cord(paste(woods(t, 14), P), 118 * z + Z[1], 262 * z + Z[2] + nod, t, 96)

# ---------------------------------------------------------------- behind: she has caught up
@cached
def hair():   # long black cables round the dial, falling behind him
    L = Layer(); x, y = DX, DY; g = streaks(L.m.shape, 5, 3, 16, axis=0); k = L.ell(x, y + 4, 56, 62) | L.poly(crv([(x - 54, y), (x - 58, y + 90), (x - 50, y + 210), (x - 40, 480)], False) + [(330, 480), (330, y)])
    L.put(k, 'void', np.clip(.18 + .10 * g, .02, .5)); f = k & (np.round(L.xx + 5 * np.sin(L.yy / 34)) % 13 < 1) & (g > -.2); L.put(f, 'fog1', S(3)); L.put(k & ~sh(k, 1, 0), 'fog1', S(7)); L.put(k & ~sh(k, 0, 1), 'fog1', S(6)); return L
DX, DY = 214, 74          # the middle of her dial when she has come down to him
def behind(t, T):
    u = t / T; s = go(u, .0, GRIP); w = go(u, GRIP, GRIP + .12); Z = (1.1, -38, 40); z = Z[0]; q = round(24 * (1 - s)) / 24; n = 1 + int(6 * go(u, GRIP - .1, .95)); img = woods(t)
    x, y = round(110 * q), round(-60 * q); put = lambda L: F.lift_(L, x, y) if q else L
    img = paste(img, [(got(('hair', q), lambda: put(hair())), 0, 0, 1.)]); img = paste(img, [(got(('dial', q, n), lambda: put(art('dialop', 'near_dial', 0, n, DX, DY, 40, dx=0))), 0, 0, 1.)]); img = bloom(img, DX + x, DY + y, 80, (255, 160, 70), .12 + .035 * n)
    return face(t if u < GRIP else GRIP * T + .1 * (t - GRIP * T), Z, img, (lid(12 + 3 * w), round(8 * go(u, GRIP + .1, GRIP + .3) * z) / z, round(-2 * go(u, GRIP + .1, GRIP + .3)), round(.96 - .16 * w, 2)), mood(.3 + .7 * w), 'uneasy', round(-w), dim=(96, 230))

# ---------------------------------------------------------------- down: he may let go
def down(t, T):
    u = t / T; a = go(u, OFF, OFF + .34); b = go(u, UP, UP + .10); Z = (1.1, -14, 18); z = Z[0]
    return face(t, Z, woods(t), (lid(12 - 2.4 * a * (1 - b), F.blink(t - (UP - .02) * T)), round(-7 * a * (1 - b) * z) / z, round(5 * a * (1 - b) * z) / z, 1.), mood(.5 * (1 - b)), 'uneasy' if b < .5 else 'calm', round(3 * a * (1 - b)), (round(-46 * a), round(120 * a)), (125, 210))

# ---------------------------------------------------------------- child: long ago, a yellow raincoat, one coin
def coat(P):   # her shoulders go on to the edge of the picture; folds, the seam down the back
    L = Layer(); k = L.poly(crv([(120, 366), (84, 372), (56, 392), (42, 430), (36, 520)], False) + crv([(206, 520), (200, 430), (186, 392), (158, 372), (120, 366)], False)); wren.part(L, k, 'glow', 3); wren.tone(L, k & (L.xx > 150), 4); wren.tone(L, k & (L.xx < 74), 2)
    for p, w, d in (([(119, 368), (121, 420), (118, 500)], 1.2, -2), ([(84, 392), (92, 430), (82, 470)], 6, -1), ([(158, 388), (152, 430), (164, 476)], 7, -1), ([(168, 392), (163, 430), (174, 476)], 3, 1), ([(60, 420), (70, 452), (62, 490)], 5, -1), ([(126, 380), (128, 440), (125, 500)], 2, 1)): wren.step(L, k & wren.lock(L, p, w, .4, .6), d)
    r = np.random.default_rng(8)
    for x, y in zip(r.integers(44, 200, 40), r.integers(380, 480, 40)): L.put(L.rect(x, y, 1, 2) & k, 'white', S(7))
    q = P.copy(); q.m[372 + PAD:, 90 + PAD:] = 0; o = wren.merge(L, (q, 0, 0)); return o
@cached
def boards(seed):   # the wall under the phone
    L = Layer()
    for i in range(9): plank(L, -PAD + i * 36, 236, 36, 270, 'wood2', .40, seed + i, True)
    L.put(L.rect(-PAD, 234, W + 2 * PAD, 4), 'red', S(4)); L.put(L.rect(-PAD, 238, W + 2 * PAD, 3), 'void', S(1)); return L
def child(t, T):
    u = t / T; o = go(u, ONCE, ONCE + .10); G = lambda m, f, *a, dx=-93, dy=24: art(m, f, *a, dx=dx, dy=dy); li = .36 + (.66 - .34 * o) * (lamp(150, 0, 420, 1.25) + .30); toe = round(5 * o) + (1 if np.sin(t * 5) > .6 and not o else 0)
    img = compose([(G('pbox', '_in_out'), 0, 0, .9)]); r = np.random.default_rng(3)
    for a, b, c in r.random((90, 3)): x, y = int(a * W), int((b * H + t * (520 + 200 * c)) % H); img[y:y + 9, x] = np.minimum(255, img[y:y + 9, x].astype(int) + 46)
    img = paste(img, [(G('pbox', *q), 0, 0, li) for q in (('_in_wall', 'then', 0), ('_in_card', 'then', 1), ('_in_hook', 1), ('_in_phone', 'then'))] + [(boards(3), 0, 0, li * .8 + .5)])
    P = got('girl', lambda: wren.merge(*[(art('callers', f, dx=-84, dy=112), 0, 0) for f in ('cord_', 'e_behind', 'e_ear')]).copy()); q = got('girl2', lambda: coat(P)); img = paste(img, [(q, 0, toe, li + .18)]); return bloom(img, 150, 0, 170, (255, 196, 110), .34 * (1 - .7 * o))

def raised(k):   # her arm on its way to the hook, k 0 .. 1; the sleeve goes on to the edge of the picture
    dx, dy = round(23 * k), round(-157 * k); a = art('callers', 'e_ear', dx=-84 + dx, dy=112 + dy); L = Layer(); q = L.poly(crv([(4 + dx, 440 + dy), (2 + dx, 520), (92, 520), (66 + dx, 440 + dy)], False)); wren.part(L, q, 'glow', 3); wren.tone(L, q & (L.xx < 24 + dx), 2)
    for y in (478, 420, 366): wren.step(L, q & wren.lock(L, [(8 + dx, y + 40 + dy // 2), (34 + dx, y + 46 + dy // 2), (70 + dx, y + 34 + dy // 2)], 6, 0, .4), -1)
    return wren.merge(L, (a, 0, 0))
def bye(t, T):   # the same box, the same child: she reaches up and puts the receiver on its hook
    u = t / T; k = round(12 * ease(go(u, .16, ONHOOK))) / 12; G = lambda m, f, *a, dx=-93, dy=24: art(m, f, *a, dx=dx, dy=dy); li = .36 + .66 * (lamp(150, 0, 420, 1.25) + .30); dn = go(u, ONHOOK, ONHOOK + .06)
    img = compose([(G('pbox', '_in_out'), 0, 0, .9)]); r = np.random.default_rng(3)
    for a, b, c in r.random((90, 3)): x, y = int(a * W), int((b * H + t * (520 + 200 * c)) % H); img[y:y + 9, x] = np.minimum(255, img[y:y + 9, x].astype(int) + 46)
    img = paste(img, [(G('pbox', *q), 0, 0, li) for q in (('_in_wall', 'then', 0), ('_in_card', 'then', 1), ('_in_hook', 0 if dn else 1), ('_in_phone', 'then'))] + [(boards(3), 0, 0, li * .8 + .5)])
    q = got('girl3', lambda: coat(art('callers', 'e_behind', dx=-84, dy=112))); toe = -round(6 * k * (1 - .5 * dn))
    img = paste(img, [(q, 0, toe, li + .18), (got(('arm', k), lambda: raised(k)), 0, round(2 * dn), li + .18)]); return bloom(img, 150, 0, 170, (255, 196, 110), .34)

# ---------------------------------------------------------------- the road again
def kiosk(on, z=B.BZ, x=B.BX, foot=B.BF):   # the box of now, nobody in it, the torn card gone
    b, f = art('pbox', 'outside_parts', 'now', 0, on, z, 0); f = B.noprint(f, z); return B.flat((b, x - 135, foot - 236, 1.04), (f, x - 135, foot - 236, 1.06))
def back(): return F.lift_(wren.back(), 138, 68)
FX, FY = 57, 280          # where the other box stands, up the road
def farbox():   # another red box, lit, further up the road: roof, side, plinth, the black phone behind the panes, its light on the wet road
    L = Layer(); x, y = FX - 12, FY - 56; k = L.rect(x, y, 19, 56); L.put(k, 'red', S(3)); L.put(L.rect(x, y, 2, 56), 'red', S(4)); L.put(L.poly([(x + 19, y), (x + 25, y + 2), (x + 25, y + 54), (x + 19, y + 56)]), 'red', S(1))
    L.put(L.poly([(x - 1, y), (x + 2, y - 4), (x + 10, y - 6), (x + 19, y - 4), (x + 26, y + 1), (x + 26, y + 3), (x - 1, y + 2)]), 'red', S(4)); L.put(L.rect(x - 1, y + 1, 21, 1), 'red', S(1)); L.put(L.rect(x + 3, y + 4, 13, 4), 'glow', S(6), .8)
    for i in range(3):
        for j in range(6): L.put(L.rect(x + 3 + i * 5, y + 11 + j * 7, 4, 6), 'glow', S(6 if j < 3 else 5), .85 - .09 * j)
    for j in range(6): L.put(L.poly([(x + 21, y + 12 + j * 7), (x + 23, y + 12 + j * 7), (x + 23, y + 17 + j * 7), (x + 21, y + 17 + j * 7)]), 'glow', S(4), .45)
    p = L.rect(x + 7, y + 17, 6, 14) & (L.m == MATS['glow']); L.put(p, 'coat', S(1)); L.put(L.rect(x - 2, y + 56, 29, 2), 'road', S(4)); L.put(L.rect(x - 2, y + 58, 29, 1), 'void', S(1))
    for j in range(13): w = 8 - j // 2; L.put(L.rect(x + 9 - w + (j * 5) % 3, y + 61 + j * 3, 2 * w, 1), 'glow', S(4), .5 - .035 * j)
    return B.flat((L, 0, 0, 1.))
def road(t, on, far):
    img = B.b_back().copy(); img = B.drift(img, t + 5, B.MIST, .46, B.HZ - 90, B.BF - 12, 5, (14, 8)); f = 1 + .03 * np.sin(t * 2.3)
    if on < 1: img = (img * (.72 + .28 * on)).astype(np.uint8)
    if far: img = B.glow(img, FX, FY - 32, 62 + 3 * np.sin(t * 3), .38 * far, 1.1); q = B.lay(img, got('farbox', farbox)); img = (img + (q.astype(np.float32) - img) * far).astype(np.uint8)
    lit = got('k1', lambda: kiosk(1.)); dark_ = got('k0', lambda: kiosk(0.))
    img = B.lay(img, lit if on > .5 else dark_)
    if on: img = B.glow(img, B.BX, B.BF - 100, 150, .46 * f * on, 1.1); img = B.glow(img, B.BX - 12, B.BF - 168, 34, .34 * on)
    img = B.wet(img, B.BF + 4, B.b_wet(), t); img = B.drift(img, t * 1.5 + 40, B.FOG, .36, B.BF - 30, B.BF + 62, 6, (12, 7))
    img = B.lay(img, B.b_trunk(0)); return paste(img, [(got('back', back), 0, breath(t, 2.2), .8 + .15 * on)])
def dark(t, T): u = t / T; return road(t, 1 - round(4 * go(u, OUT, OUT + .16)) / 4, 0)   # nobody touches it
def ring(t, T): u = t / T; return road(t + 1.6, 0, round(6 * go(u, LIT, LIT + .10)) / 6)
def listen(t, T):   # that is his own voice
    u = t / T; w = go(u, VOICE, VOICE + .15); Z = (1.2, -30, 6); return face(t, Z, night(t), (lid(12 + 3 * w), 0, 0, round(.96 - .2 * w, 2)), mood(w), 'uneasy', round(-1.6 * w), held=False, dim=(125, 200))
def night(t): img = woods(t + 3); return bloom(img, 40, 150, 90, (255, 120, 70), .22 + .03 * np.sin(t * 3))
def last(t, T):   # somebody whistles behind him; he does not turn round
    u = t / T; s = go(u, SLIP, SLIP + .14); Z = (1.45, -64, -46); z = Z[0]; r = go(u, .1, 1.)
    img = night(t + 2); return face(t if u < SLIP else SLIP * T + .3 * (t - SLIP * T), Z, img, (lid(15), round(10 * s * z) / z, round(1.0 * s), round(.80 - .06 * r, 2)), mood(1.), 'uneasy', round(-1 - s), held=False, dim=(130, 180))

# ---------------------------------------------------------------- other: the receiver hangs off its hook, nobody there, and the same rule
def gleam(k):   # black bakelite in lamp light: a warm edge above and left, a cold one on the right
    L = art('pbox', '_recv', 1., k, dx=-105, dy=190); m = L.m > 0; L.s[m] = np.clip(L.s[m] + .16, 0, 1); L.put(m & ~sh(m, 1, 1), 'glow', S(5)); L.put(m & ~sh(m, -1, 0), 'fog1', S(7)); c = L.line(crv([(135, 212), (130, 222), (139, 226), (135, 234)], False), 3); L.put(c & ~m, 'coat', S(4)); return L
def other(t, T):
    a = 7 * np.exp(-.10 * t) * np.sin(t * 2.6 + .8); G = lambda *q, dx=-119, dy=24: art('pbox', *q, dx=dx, dy=dy); fl = flick(t); li = .30 + .8 * (lamp(135, 0, 380, 1.2) + .1) * fl
    img = compose([(G('_in_out'), 0, 0, .9)]); img = B.drift(img, t, B.MIST, .4, 60, 300, 5, (13, 8)); img = paste(img, [(G(*q), 0, 0, li) for q in (('_in_wall', 'now', 0), ('_in_hook', 1), ('_in_phone', 'now'))] + [(boards(5), 0, 0, li * .8 + .75)])
    img = paste(img, [(got('card2', lambda: art('pbox', '_in_card', 'now', 1, dx=-105, dy=20)), 0, 0, li)])
    k = round((t * 1.1) * 2) / 2 % 4; L = gleam(k); R_ = got(('rock', k, round(a)), lambda: wren.tilt(L, round(a), 135, 60))
    return paste(img, [(R_, 0, 0, li + .35)])
if __name__ == '__main__':   # python3 self.py [folder] [shots]
    import time; O = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/087405508710/scratchpad/p9/self'; os.makedirs(O, exist_ok=True)
    for n, T in dict(where=1.9, ear=1.7, child=2.2, behind=1.6, down=2.5, bye=2.1, dark=1.5, ring=2.2, listen=1.6, other=2., last=3.4).items():
        if len(sys.argv) > 2 and n not in sys.argv[2:]: continue
        f = globals()[n]; f(0, T); c = []; fr = []
        for i in range(round(T * FPS)): a = time.time(); fr.append(f(i / FPS, T)); c.append(time.time() - a)
        assert all((p != q).any() for p, q in zip(fr, fr[3:])), n; assert np.array_equal(fr[5], f(5 / FPS, T)); print(n, 'mean %.3f max %.3f' % (np.mean(c), max(c)))
        save(np.hstack([fr[round(q * (len(fr) - 1))] for q in (0, .25, .5, .75, 1)]), f'{O}/{n}.png', 1)
