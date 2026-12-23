# The Operator: Wren's acting close-ups of chapters 7 to 11. He is stacked from the painted pieces of cast/wren.py, so the head, eyes, brows and hands can act by whole pixels.
# The receiver is always on screen LEFT. Front face: middle x 236, eyes y 128, chin y 205. Turned face: looks to screen right, eyes y 125.
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
import engine.wpx as _wpx
from engine.wpx import *
R = tall('wren'); sys.modules.setdefault('engine.px', _wpx._TALL['engine.px'])
S, crv, grow, shape, part, tone, step, lock, strand, tube, ink = (getattr(R, n) for n in 'S crv grow shape part tone step lock strand tube ink'.split())
_m = {}
def once(fn, *a):   # painted layers stay in memory after the first frame
    k = (fn, a)
    if k not in _m: _m[k] = fn(*a)
    return _m[k]
def over(img, parts):   # compose() in front of a finished picture
    k = np.zeros((H, W), bool)
    for L, dx, dy, _ in parts: k |= L.m[PAD - dy:PAD - dy + H, PAD - dx:PAD - dx + W] > 0
    return np.where(k[..., None], compose(parts), img)
def go(t, a, d=.3): return float(ease((t - a) / d))   # 0 -> 1, starting at a, d seconds long
def track(t, *keys):   # (second, value) keys, eased, in order
    v = keys[0][1]
    for (a, x), (b, y) in zip(keys, keys[1:]): v = x + (y - x) * go(t, a, b - a) if t >= a else v
    return v

# ------------------------------------------------------------------ c7_hand: his free hand comes down flat on the operator's desk
@cached
def desk():   # the desk from above: dark polished boards under a coat of dust, the logbook's corner, the cord that brought him here
    L = Layer(); r = np.random.default_rng(3); ys = [-PAD, 40, 108, 176, 250, H + PAD + 1]
    for j, y in enumerate(ys[:-1]): plank(L, -PAD, y, W + 2 * PAD, ys[j + 1] - y - 1, 'wood', .47 + .03 * (j % 2), 400 + j); L.put(L.rect(-PAD, ys[j + 1] - 1, W + 2 * PAD, 1), 'void', S(2))
    b = blobs(L.m.shape, 21, 46, 3); L.put((b + .16 * np.tile(BAYER, (2, 2))[:b.shape[0], :b.shape[1]] > .22) & (streaks(L.m.shape, 5, 4, 13) > -.3) & (b + .3 * L.xx / W > .2), 'wood2', np.clip(.50 + .14 * b, 0, .7))   # dust, in lying patches
    k = L.poly([(-30, -30), (150, -30), (128, 62), (-30, 34)]); L.put(L.poly([(-30, -24), (156, -24), (134, 68), (-30, 40)]), 'void', S(2)); part(L, k, 'paper', 5); tone(L, k & (L.xx + L.yy * .3 > 118), 6)   # logbook: the lower corner of a page
    for i in range(5): y = -22 + 14 * i; L.put(L.line([(-30, y), (140 - 3 * i, y + 22)], 1) & k & (streaks(L.m.shape, 9 + i, 5, 16) > -.4), 'sky', S(3))
    L.put(grow(L.line([(-30, 35), (128, 63), (150, -30)], 1)) & k, 'paper', S(3))
    c = crv([(-30, 214), (40, 196), (92, 214), (128, 250), (120, 300)], False, 14)
    L.put(sh(L.line(c, 5), 3, 5), 'void', S(2)); q = L.line(c, 5); L.put(q, 'void', S(3)); L.put(q & ~sh(q, 1, 2) & ((L.xx + L.yy).astype(int) % 9 < 6), 'metal', S(4))
    return L
@cached
def hand_l():   # hand_bench is his RIGHT hand, which holds the receiver; mirrored it is the left one (only the hand, never the figure). The sleeve runs on out of the picture
    L = Layer(); tube(L, [(-90, 370, 50), (30, 276, 34), (76, 240, 30)], 'red', 4, 1.3); h = lift(R.hand_bench(), 90, -76); k = h.m > 0
    for a in 'mse': getattr(L, a)[k] = getattr(h, a)[k]
    return flip(L)
def c7_hand(t, T, c):   # silent: it hovers a moment, comes down, presses, and stays; the dust answers
    p = track(t, (0, 0.), (T * .10, 0.), (T * .34, 1.)); h = 1 - p; press = round(track(t, (T * .34, 0.), (T * .42, 1.), (T * .8, 1.), (T * .92, 0.))); dx, dy = round(22 * h), round(20 * h) + press
    li = .55 + lamp(190, 30, 330, .85); d = once(desk); L = once(hand_l); s = Layer(); k = sh(L.m > 0, dx + round(-3 - 26 * h), dy + round(5 + 34 * h)) & ~(sh(L.m, dx, dy) > 0)
    o = d.copy(); step(o, k, -2)
    img = compose([(o, 0, 0, li), (L, dx, dy, .60 + .5 * li)])
    a = t - T * .33; r = np.random.default_rng(8)   # specks of dust pushed out from under the fingers
    for i in range(34):
        x0, y0 = 218 + r.random() * 100, 100 + r.random() * 80; vx, vy, z = r.normal(-9, 9), r.normal(-4, 6), r.random()
        if a > 0: f = 1 - np.exp(-2.2 * a); x, y = int(x0 + vx * 3 * f), int(y0 + vy * 3 * f - 3 * a); img[y % H, x % W] = np.clip(img[y % H, x % W] + np.array((80, 66, 44)) * (1 - z * .5) * max(0, 1 - a / 1.9), 0, 255)
    return img

# ------------------------------------------------------------------ the figure, in pieces
import acts_a as A
FX, FY, QX, QY = 109, -46, 109, -56   # lift of the front face and of the turned one
def _lift(fn, dx, dy, *a): return lift(getattr(R, fn)(*a), dx, dy)
def pc(fn, *a, at=(0, 0)): b = (QX, QY) if fn[0] == 'q' or fn.endswith('_q') else (FX, FY); return once(_lift, fn, b[0] + at[0], b[1] + at[1], *a)
def flame(t): return 1 + .02 * np.sin(t * 9) + .012 * np.sin(t * 23)
def breath(t): return round(.5 + .5 * np.sin(t * 2.2))
FALL = np.where(((XX - 285) / 200) ** 2 + ((YY - 180) / 178) ** 2 < 1, 1, .81).astype(np.float32)   # edge of the lamp pool on the coat, one clean step: the face stays the brightest thing
def lids(t, base, *at):   # base lid with quick blinks at the given seconds
    for a in at:
        if a <= t < a + .19: return 'shut' if .06 <= t - a < .13 else 'half' if base != 'half' else 'shut'
    return base
def close(t, *keys):   # slow lids: (second, 'shut' | 'half' | 'low' | 'calm' | 'wide') keys, passing through every lid between two of them
    O = ['shut', 'half', 'low', 'calm', 'wide']; v = O.index(keys[0][1])
    for a, x in keys[1:]:
        if t >= a: n = O.index(x); v += min(abs(n - v), int((t - a) / .07) + 1) * (1 if n > v else -1)
    return O[v]
def cord(x, y, taut=None, out=-40, low=300):   # black cord from the receiver to the left; loose it hangs out of the picture, taut (px it drops on the way) it is one straight line
    L = Layer(); q = crv([(x, y), (x + 5, y + 16), (x - 8, y + 44), (x - 60, low)], False, 12) if taut is None else [(x, y), (out, y + taut)]
    L.put(L.line(q, 3), 'void', S(1)); L.put(L.line(q, 1), 'metal', S(4)); return L
HOLD = -48   # how much higher than on the tall screen he holds the receiver in front of him
def face(lid='calm', dx=0, dy=0, iris=1., brow='calm', lift_=0, mouth='calm', nod=0, x=0, br=0, li=1., arm=(0, 0), hold=None, ear=False, lean=0, px=0):
    """front face -> compose() parts. brow is moved by lift_ px (minus = up), the head by (lean, nod), the figure by x (small, moving), px = where he sits in the picture; arm = shift of the receiver from his ear, hold = (two hands, dx, dy) = the receiver in front of him instead"""
    h = (x + lean, nod, li); P = [(pc('f_back', at=(px, 0)), x, br, li), (pc('f_head', at=(px, 0)), *h), (pc('f_eyes', lid, dx, dy, iris, at=(px, 0)), *h), (pc('f_brows', brow, at=(px, 0)), h[0], nod + lift_, li), (pc('f_mouth', mouth, at=(px, 0)), *h), (pc('f_hat', at=(px, 0)), *h), (pc('f_body', at=(px, 0)), x, br, li * FALL)]
    if ear: P.append((pc('headset', at=(px, 0)), *h))
    return P + ([(pc('phone_hold', hold[0], at=(px - 12, HOLD)), x + hold[1], hold[2], li)] if hold else [(once(cord, FX + px + 84, FY + 260), x + lean + arm[0], nod + arm[1], li), (pc('phone_arm', at=(px, 0)), x + lean + arm[0], nod + arm[1], li)])
def turned(lid='calm', dx=0, dy=0, iris=1., raise_=0, knit=0, mouth='shut', nod=0, x=0, br=0, li=1., ear=False, lean=0, px=0):   # the same, turned to screen right
    h = (x + lean, nod, li); m = pc('q_smile', mouth, at=(px, 0)) if isinstance(mouth, int) else pc('q_mouth', mouth, at=(px, 0))
    P = [(pc('q_back', at=(px, 0)), x, br, li), (pc('q_head', at=(px, 0)), *h), (pc('q_eyes', lid, dx, dy, iris, at=(px, 0)), *h), (pc('q_brows', raise_, knit, at=(px, 0)), *h), (m, *h), (pc('q_hat', at=(px, 0)), *h), (pc('q_body', at=(px, 0)), x, br, li * FALL)]
    return P + [(pc('headset_q', at=(px, 0)), *h)] * ear + [(once(cord, QX + px + 118, QY + 262), x + lean, nod, li), (pc('phone_arm_q', at=(px, 0)), x + lean, nod, li)]
def dust(img, t, n=16, seed=4):   # motes in the lamp light, over the whole width
    for a, b, c, e in np.random.default_rng(seed).random((n, 4)):
        x, y = int((a * W + 7 * np.sin(t * (.3 + c * .6) + 9 * e) + 3 * t) % W), int((b * H - 4 * t * (c + .3)) % H); img[y, x] = np.clip(img[y, x] * .5 + np.array((120, 100, 66)) * (.6 + .4 * np.sin(t * 1.3 + 7 * e)), 0, 255)
    return img
def dusty(t, parts, seed=4): return dust(compose(A.EXCH(t) + parts), t, seed=seed)
def boxed(t, parts, on=1., out=()): b = A.BOX(t, on, round(4 * np.sin(t * .35))); return compose(b[:3] + list(out) + b[3:] + parts)   # out = what stands outside: behind the glass and the red bars
def slide(t, T, a, b): return round(a + (b - a) * t / T)

# ------------------------------------------------------------------ chapter 8
def c8_count(t, T, c):   # he does the sum: forty-one hundreds, forty-one nights. It comes to him slowly, and then he shuts his eyes on her name
    w = lambda n: c.word(63, n); know = w(7); fall = w(9); end = w(13)
    dx = track(t, (w(0) - .3, 4), (w(0) + .1, -5), (w(2), -5), (w(2) + .25, -2), (know - .1, -2), (know + .1, 0)); dy = track(t, (0, 4), (know - .1, 4), (know + .1, 0), (fall, 0), (fall + .4, 5))
    lid = lids(t, close(t, (0, 'low'), (know - .05, 'wide'), (fall, 'low'), (end, 'half'), (end + .35, 'shut')), T * .09, w(1) + .3)
    return dusty(t, face(lid, round(dx), round(dy), .92 if know <= t < fall else 1., 'uneasy', -round(track(t, (know - .1, 0), (know + .15, 4), (fall, 4), (fall + .8, 1))), 'uneasy' if t > know else 'calm', round(track(t, (fall, 0), (fall + .7, 2), (end, 2), (end + .8, 4))), slide(t, T, 3, -3), breath(t), flame(t), ear=True))
def c8_us(t, T, c):   # his own voice in the receiver: he takes it from his ear and looks at it. He knows now who has been calling
    # first his free hand takes the operator's headset off, sideways and down
    a, d = c.on(69), c.word(69, 3); off = track(t, (d + .5, 0.), (d + 1.5, 1.))
    dx = track(t, (a - .1, 1), (a + .1, -5), (d + .5, -5), (d + .8, -8)); dy = track(t, (a - .1, 3), (a + .1, 1), (d + .5, 1), (d + 1.3, 5))
    lid = lids(t, close(t, (0, 'low'), (a - .05, 'calm'), (d + .05, 'wide'), (d + 1., 'low')), T * .12)
    x, y = [round(track(t, *((k * a, v) for k, v in q))) for q in (((.18, 0), (.40, 34), (.80, 150)), ((.18, 0), (.40, -10), (.80, 190)))]; m = slide(t, T, 0, 4)
    set_ = [(pc('headset', at=(24, 0)), m + x, y, flame(t)), (once(_hand_at, 136, 4), m + x, y, flame(t))] if t < .8 * a else []
    return dusty(t, face(lid, round(dx), round(dy), .8 if d < t < d + 1. else .95, 'uneasy', -round(track(t, (d, 0), (d + .15, 4), (d + 1.2, 4), (d + 2., 1))), 'uneasy' if t > d else 'calm', round(2 * off), slide(t, T, 0, 4), breath(t), flame(t), (round(-24 * off), round(16 * off)), lean=-round(2 * off), px=24) + set_, 7)

# ------------------------------------------------------------------ chapter 9
def her_back():   # near and dark at the right edge: the back of her head, black cables where hair should be
    import dialop as O; L = O.hair_back().copy()
    for i in range(-6, 7): O.cable(L, [(240 + i, 16), (240 + i * 5, 24), (240 + i * 9.5, 62), (240 + i * 9.8, 120), (240 + i * 9.4 + 3 * np.sin(i * 2), 190), (240 + i * 10, 300)], 7, 2 + i % 2, 5)
    return lift(L, 172, 6)
def her_face():   # outside the glass, bent down to him: only a dim round face in the fog
    import dialop; return lift(merge(dialop.hair_back(), dialop.face(), dialop.hair_front()), 128, -14)
def outside_her(t, li=.62, dx=0, dy=0): return [(once(her_face), dx, dy + breath(t * .5), li)]   # she never leaves the glass
def c9_say(t, T, c):   # he says it into the receiver and does not take his eyes off her
    w = lambda n: c.word(71, n); e = c.off(71); m = ('shut', 'small', 'mid')[c.mouth(71, t)] if t > w(2) - .05 else 'shut'
    if t > e: m = 'press'
    sw = round(np.interp(t, [T * .04, T * .08, T * .12, T * .16], [0, -1, 2, 0])); dn = w(5) - .35 < t < w(5) + .1   # one glance down at the mouthpiece, then back
    dx, dy = (-3, 5) if dn else (6, -3); lid = lids(t, 'low' if dn else 'wide' if t > e else 'calm', w(4) + .1)
    return dusty(t, turned(lid, dx, dy, .78 if t > e else .88, 2 * (t > w(6)), round(track(t, (0, 3), (w(2), 3), (w(2) + .3, 5), (e, 5), (e + .2, 8))), m, sw + (m == 'mid'), slide(t, T, -4, 2), breath(t), flame(t), lean=-round(track(t, (e, 0), (e + .4, 2))), px=-62) + [(once(her_back), slide(t, T, 5, 0), 0, 1.)], 9)
def c9_hear(t, T, c):   # only he can hear her: she reaches a hundred, and asks if anybody is there
    w = lambda n: c.word(73, n); a, b, h, q = c.on(74), c.word(74, 2), c.on(75), c.off(75); could = w(6) - .1
    dx = track(t, (0, 5), (could - .1, 5), (could + .15, -6), (b, -6), (b + .5, -2), (h, -2), (h + .1, -8), (q + .5, -8), (q + .75, 7)); dy = track(t, (0, -3), (could - .1, -3), (could + .15, 1), (w(11), 1), (w(11) + .5, 4), (h, 4), (h + .1, 0), (q + .5, 0), (q + .75, -3))
    lid = lids(t, close(t, (0, 'calm'), (w(11), 'low'), (a - .3, 'half'), (a + .1, 'shut'), (b + .5, 'half'), (b + 1., 'low'), (h, 'wide'), (q + .2, 'low'), (q + .55, 'calm')), w(2), w(9), q + .5)
    up_ = track(t, (could, 0), (could + .3, 2), (a, 2), (a + .5, 0), (b, 0), (b + .4, 4), (h, 4), (h + .1, 6), (q, 6), (q + .8, 2)); sw = np.interp(t, [b + 1.4, b + 1.6, b + 1.85, b + 2.1], [0, -1, 2, 0])
    return dusty(t, face(lid, round(dx), round(dy), .86 if h < t < q + .2 else 1., 'calm' if t < could else 'sad' if t > b else 'uneasy', -round(up_), 'calm' if t < could else 'press' if b + 1.4 < t < b + 2.2 or t > q + .2 else 'uneasy', round(track(t, (could, 0), (could + .5, 2), (h, 2), (h + .1, 0)) + sw), slide(t, T, -5, 5), 0 if h < t < q else breath(t), flame(t), lean=-round(track(t, (could, 0), (could + .6, 3), (h, 3), (h + .15, 1)))), 11)

# ------------------------------------------------------------------ chapter 10
def drops(t, T):   # behind him the plugs fall out of the board, one after another, like slow rain
    import dialop as O; L = Layer()
    for i, x in enumerate((96, 34, 152, 440, 66, 124, 18, 170)):
        f = (t - T * (.03 + .115 * i)) / .8
        if 0 < f < 1: y = -10 + 330 * f * f; dx = round(5 * np.sin(6 * f + i)); O.cable(L, [(x + 9 - dx, y - 150), (x + dx, y - 80), (x, y)], 4, 3); O.plug(L, x, y, 180)
    return L
def c10_tight(t, T, c):   # she is getting up, he follows her with his eyes; then the cord snaps tight and nearly takes the receiver out of his hand
    snap = c.off(79) + .5; two = snap + .55; w = lambda n: c.word(80, n); u = w(5) - .1; tight = t > snap
    pull = track(t, (snap, 0.), (snap + .08, 22.), (two, 20.), (two + .5, 6.), (T * .97, 9.)); shake = int(t * 7) % 2 if tight else 0
    if not tight: dx, dy, lid, brow, lf, m, iris = 6, round(track(t, (0, -2), (snap * .8, -6))), lids(t, 'wide', .5), 'uneasy', -round(track(t, (0, 0), (snap * .8, 4))), 'uneasy', .85
    else:
        dx, dy = round(track(t, (snap, -8), (u, -8), (u + .2, 0))), round(track(t, (snap, 5), (u, 5), (u + .2, 0))); lid = lids(t, close(t, (0, 'wide'), (two + .7, 'calm'), (w(1), 'low'), (u, 'calm')), two + .5, w(0) - .5)
        brow, lf, m, iris = ('terrified', 0, 'wide', .74) if t < two + .5 else ('firm' if t > u + .1 else 'uneasy', round(track(t, (u, 0), (u + .3, 1))), 'press', .95)
    x = -round(pull * .4); hx, hy = -round(pull * .6), round(track(t, (snap, 0), (snap + .08, -3), (two + .5, 0))) + shake; x0, y0 = FX + 66 - 12 + 108 + x + hx, FY + HOLD + 322 + hy
    P = face(lid, dx, dy, iris, brow, lf, m, round(track(t, (snap, 0), (snap + .1, 3), (two + .8, 1))), x, breath(t * (1.6 if tight else 1)), flame(t), hold=(int(t > two), hx, hy), lean=-round(pull * .12), px=66); return dusty(t, [(drops(t, T), 0, 0, 1.)] + P[:-1] + [(cord(x0, y0, -26 if tight else None), 0, 0, 1.), P[-1]], 13)   # the cord runs behind his hands

# ------------------------------------------------------------------ chapter 11
def c11_know(t, T, c):   # back in the box. He catches himself, looks at her through the glass, and works it out
    w = lambda n: c.word(83, n); a = c.on(83); q = c.off(83); hard = max(0., 1 - t / (a + 1.))
    dx = track(t, (w(5) - .3, 0), (w(5), 7), (w(13) - .2, 7), (w(13), -7), (w(18), -7), (w(18) + .4, -3), (q - .1, -3), (q + .15, 0)); dy = track(t, (0, 4), (a, 4), (a + .3, 0), (w(5) - .3, 0), (w(5), -4), (w(13) - .2, -4), (w(13), 1), (w(18), 1), (w(18) + .4, 5), (q - .1, 5), (q + .15, 0))
    lid = lids(t, close(t, (0, 'shut'), (a * .55, 'half'), (a - .1, 'calm'), (w(18), 'low'), (w(22), 'half'), (q - .1, 'calm')), w(4), w(9), w(16))
    return boxed(t, face(lid, round(dx), round(dy), .9 if w(5) < t < w(13) else 1., 'uneasy' if t < a or w(13) < t < q else 'firm' if t > q else 'calm', -round(track(t, (w(5), 0), (w(5) + .3, 2), (w(13), 2), (w(22), 0), (w(22) + .3, 4), (q, 4), (q + .5, 0))), 'uneasy' if w(22) < t < q else 'press' if t > q else 'calm', round(track(t, (0, 4), (a, 0), (w(18), 0), (w(22), 2), (q, 2), (q + .2, 0))), slide(t, T, 4, -4), round((.5 + .5 * np.sin(t * (4.6 if hard else 2.2))) * (1 + 1.4 * hard)), flame(t), px=-56), out=[(once(her_face), slide(t, T, 3, -3), breath(t * .5), .62)])
def c11_hold(t, T, c):   # for a moment he can see it: the two of them talking. Then what it costs
    w = lambda n: c.word(85, n); s_, k = w(12), w(15)
    dx = track(t, (0, -4), (w(4) - .2, -4), (w(4) + .1, 5), (k, 5), (k + .3, -5)); dy = track(t, (0, 4), (w(4) - .2, 4), (w(4) + .1, 0), (s_, 0), (s_ + .5, -2), (k, -2), (k + .3, 4))
    smile = 0 if t < s_ or t > k + .35 else 2 if s_ + .35 < t < k + .1 else 1; lid = lids(t, close(t, (0, 'low'), (w(4) - .1, 'calm'), (s_ + .2, 'low'), (s_ + .7, 'calm'), (k, 'low')), w(8), k + 1.2, k + 3.)
    return boxed(t, turned(lid, round(dx), round(dy), 1., round(track(t, (w(4), 0), (w(4) + .3, 3), (k, 3), (k + .5, 0))), round(track(t, (0, 2), (s_, 2), (s_ + .4, 4), (k, 4), (k + .6, 6))), smile or ('press' if t > k + 1.2 else 'shut'), round(track(t, (k, 0), (k + .6, 2))), slide(t, T, -4, 4), breath(t), flame(t), px=-44), out=outside_her(t))
def c11_two(t, T, c):   # the kind voice says he may go home, and for a second he believes it
    w = lambda n: c.word(87, n); a, love, q = c.on(87), w(3), c.off(87)
    dx = track(t, (a, 0), (a + .15, -7), (q + .3, -7), (q + .6, 7)); dy = track(t, (a, 0), (a + .15, 1), (w(4), 1), (w(4) + .5, 4), (q + .3, 4), (q + .6, -5))
    lid = lids(t, close(t, (0, 'calm'), (love, 'wide'), (love + .5, 'low'), (w(5), 'half'), (w(6) + .2, 'shut'), (q + .35, 'calm')), a * .3)
    return boxed(t, face(lid, round(dx), round(dy), .9 if love < t < love + .5 else 1., 'uneasy' if t > a else 'calm', -round(track(t, (love - .1, 0), (love + .15, 4), (w(4), 4), (w(6), 0), (q + .4, 0), (q + .7, 4))), 'uneasy' if a < t < w(5) else 'calm', round(track(t, (w(4), 0), (w(6), 4), (q + .3, 4), (q + .6, 0))), slide(t, T, 2, -2), breath(t), flame(t), lean=-round(track(t, (w(4), 0), (w(6), 3), (q + .3, 3), (q + .6, 0))), px=6), out=outside_her(t, dx=34))
def c11_hear(t, T, c):   # and then the other one asks if he is still there
    w = lambda n: c.word(89, n); a, q = c.on(89), c.off(89)
    dx = track(t, (a - .02, 6), (a + .1, -6), (q + .4, -6), (q + .9, 0)); dy = track(t, (a - .02, -3), (a + .1, 1), (w(3), 1), (w(3) + .5, 4)); lid = lids(t, close(t, (0, 'calm'), (a, 'wide'), (w(2), 'calm'), (w(4), 'low'), (q + .35, 'half'), (q + .7, 'shut')), a * .4)
    return boxed(t, turned(lid, round(dx), round(dy), .84 if a < t < w(2) else 1., round(track(t, (a, 0), (a + .1, 3), (q, 3), (q + .6, 0))), round(track(t, (0, 2), (a, 2), (a + .1, 6), (w(3), 6), (w(4), 8))), 'small' if a + .1 < t < w(1) + .2 else 'press' if t > w(4) else 'shut', round(track(t, (q + .3, 0), (q + .9, 3))), slide(t, T, 2, -2), breath(t) if t < a or t > q else 0, flame(t), px=-30), out=outside_her(t, dx=14))
@cached
def hook():   # the black wall phone of pbox at the right edge, its forked lever sticking out to the left, just as in c1_card
    import pbox; b, k = pbox._board(), pbox._bighook(); m = b.poly(crv([(300, 300), (298, 190), (304, 158), (322, 148), (400, 145), (540, 144)], False) + [(540, 300)])   # the outline of _board's phone
    return merge(lift(b, 0, 0, m), lift(k, 0, 0, grow(k.m == MATS['metal'])))
def _hand_at(dx, dy): return lift(R.hand_hook(), dx, dy)
def _hook_at(dx, dy): return lift(hook(), dx, dy)
def at_hook(dy, on): return [(once(_hook_at, 122, 6), 0, 0, 1.15 * on), (once(_hand_at, 94, dy), 0, 0, on)]
def c11_hook(t, T, c):   # his free hand comes up and stops above the hook; his eyes come to us
    w = lambda n: c.word(90, n); a = c.on(90); me = w(10) - .15; up_ = track(t, (T * .05, 0.), (a * .95, 1.)); dy = 3 + round(129 * (1 - up_)) + (int(t * 5) % 2 if w(5) < t < me else 0)
    ex = track(t, (0, 6), (w(5) - .2, 6), (w(5) + .1, 7), (me, 7), (me + .2, 0)); ey = track(t, (0, 6), (a, 4), (w(5) - .2, 4), (w(5) + .1, -4), (w(8) - .2, -4), (w(8), 4), (me, 4), (me + .2, 0))
    lid = lids(t, close(t, (0, 'low'), (w(5) - .1, 'calm'), (w(8) - .1, 'low'), (me, 'calm')), a + .8, me - .03)
    P = face(lid, round(ex), round(ey), 1., 'uneasy', -round(track(t, (a, 0), (a + .4, 2), (me, 2), (me + .4, 0))), 'press' if t > me else 'uneasy', round(track(t, (0, 2), (me, 2), (me + .3, 0))), 0, breath(t), flame(t), px=-64)
    return boxed(t, P + at_hook(dy, flame(t)), out=outside_her(t, .5, dy=-8))
def c11_end(t, T, c):   # he asks us. On "hold on" nothing moves. Then the lamp goes
    a, h, q = c.on(91), c.word(91, 6), c.off(91); still = t >= h - .1; b0 = q + .5 * (T - q)
    on = 1. if t < q + .15 * (T - q) else .72 if t < b0 else max(.10, .72 - 1. * (t - b0) / max(.2, (T - b0) * .6))   # it sinks once, holds, and dies away: only two changes of light
    u = t - c.on(90) + 2.4   # the clock of c11_hook runs on: the cut between the two is not seen
    lid = 'calm' if still else lids(t, 'calm', a * .35, c.word(91, 3) + .35)
    P = face(lid, 0, 0, 1., 'uneasy', -round(track(t, (c.word(91, 2) - .1, 0), (c.word(91, 2) + .3, 3))), 'press' if t < a else 'uneasy', 0, 0, 0 if still else breath(u), on * (1. if still else flame(u)), px=-64)
    img = boxed(u, P + at_hook(3, on), on, outside_her(u, .5 * on, dy=-8))
    return np.where((img.min(-1) > 110)[..., None] & (on < .5), img, img * min(1, .2 + .85 * on)).astype(np.uint8)   # the darkest fog of the palette is still blue: the night takes it too, all but the glint in his eyes
