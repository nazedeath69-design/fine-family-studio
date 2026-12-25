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
    parts = [q for q in parts if abs(q[1]) < W + PAD and abs(q[2]) < H + PAD]
    for L, dx, dy, _ in parts: k |= sh(L.m, round(dx), round(dy))[PAD:PAD + H, PAD:PAD + W] > 0
    return np.where(k[..., None], compose(parts), img)
def go(t, a, d=.3): return float(ease((t - a) / d))   # 0 -> 1, starting at a, d seconds long
def track(t, *keys):   # (second, value) keys, eased, in order
    v = keys[0][1]
    for (a, x), (b, y) in zip(keys, keys[1:]): v = x + (y - x) * go(t, a, b - a) if t >= a else v
    return v

# ------------------------------------------------------------------ c7_hand: under the desk, his free hand beside her wet print
@cached
def boards():   # the floor under the desk from right above: old boards, dust in the cracks
    L = Layer(); ys = [-PAD, 34, 98, 168, 236, H + PAD + 1]
    for j, y in enumerate(ys[:-1]): plank(L, -PAD, y, W + 2 * PAD, ys[j + 1] - y - 2, 'wood2', .50 + .04 * (j % 2), 400 + j); L.put(L.rect(-PAD, ys[j + 1] - 2, W + 2 * PAD, 2), 'void', S(1))
    b = blobs(L.m.shape, 21, 46, 3); L.add((b > .22) & (streaks(L.m.shape, 5, 4, 13) > -.3), .07); return L
def c7_hand(t, T, c):   # forty-one hundreds. His hand comes down flat on the boards, and there is a print beside it, almost twice as long, still wet. One finger feels the water, and the hand draws back a little
    import exch_now as X; p = go(t, T * .06, T * .24); feel = go(t, T * .56, T * .12); back_ = go(t, T * .74, T * .16); h = 1 - p; dx, dy = round(64 * h - 5 * feel + 26 * back_), round(46 * h + 3 * feel + 12 * back_)
    L = once(R.hand_flat_ground); li = .62 + lamp(330, 40, 330, .62); o = once(boards).copy(); step(o, sh(L.m > 0, dx - round(3 + 20 * h), dy + round(4 + 26 * h)), -2)
    img = puddle(compose([(o, 0, 0, li)]), once(print_), t); img = over(img, [(L, dx, dy, .34 + .50 * li)]); return dust(X.warm(img, .24 * np.clip(1.1 - np.hypot((XX - 300) / 300, (YY - 110) / 190), 0, 1)), t, 14, 8)
def print_():   # her long bare right foot, 200 px, toes up to the right: heel, outer edge, ball, five toes -> mask (H, W)
    L = Layer(); a = np.radians(60); P = lambda u, v: (132 + u * np.cos(a) + v * np.sin(a), 118 - u * np.sin(a) + v * np.cos(a)); k = L.poly(crv([P(*q) for q in ((-92, 0), (-86, 15), (-66, 17), (-40, 14), (0, 18), (34, 25), (54, 20), (60, 0), (54, -20), (34, -25), (16, -14), (-20, 0), (-52, -13), (-76, -16), (-88, -11))]))
    for u, v, r in ((78, -17, 10.5), (82, -1, 7.5), (78, 11, 6.6), (70, 20, 6), (60, 27, 5.4)): k |= L.ell(*P(u, v), r, r)
    return k[PAD:PAD + H, PAD:PAD + W]
def puddle(img, m, t):   # water standing in it: dark, a broken bright rim towards the lamp, long gleams that slide slowly
    f = img.astype(np.float32); f[m] = f[m] * .40 + np.array((4, 9, 13)); q = once(streaks, (H, W), 44, 5, 16); e = m & ~sh(m, -1, 1) & (q > -.35); f[e] = f[e] * .5 + np.array((66, 82, 80)); g = m & (q > .2) & (np.abs((XX * .4 + YY - 7 * t) % 66 - 33) < 6); f[g] = f[g] * .6 + np.array((40, 54, 56)); return f.clip(0, 255).astype(np.uint8)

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
def dusty(t, parts, seed=4, lamps=1.): return dust(compose(A.EXCH(t, 0, lamps) + parts), t, seed=seed)
def boxed(t, parts, on=1., out=()): b = A.BOX(t, on, round(4 * np.sin(t * .35))); return compose(b[:3] + list(out) + b[3:] + parts)   # out = what stands outside: behind the glass and the red bars
def slide(t, T, a, b): return round(a + (b - a) * t / T)

# ------------------------------------------------------------------ chapter 8
def _worn(L, x, y):   # the operator's headset on the small Wren: band over the hat (its top at x, y), ear piece on screen right
    L = L.copy(); k = L.line([(x - 13, y + 17), (x - 12, y + 7), (x - 6, y + 1), (x, y - 1), (x + 6, y + 1), (x + 12, y + 7), (x + 13, y + 18)], 1); L.put(k, 'metal', S(5)); part(L, L.ell(x + 13, y + 21, 2.4, 4), 'metal', 3); return L
def him(pose, k=0):   # small, feet on y 236, middle x 240
    if pose == 'crawl': return lift(R.phone_crawl(k), 122, -127)
    return _worn(lift(R.phone_hide(k) if pose == 'hide' else R.phone_stand(k), 122, -127), 240, {'hide': 158}.get(pose, HAT))
HAT = 112
def c8_count(t, T, c):   # he comes out from under the desk. All the lamps burn. Left: nobody. Right: the chair, empty, while she says she never left it. His shoulders come down. Only then a round head comes up behind the chair, and sinks into it
    import exch_now as X, hide; a, e = c.on(114), c.off(114); cut = a - .75; q = t / cut; never = c.word(114, 7)
    if t < cut:
        u = go(q, .24, .70); x, y = round(219 + 118 * u), hide.FB - 3 + round(20 * u); p = hide.him(x, y, 'phone_hide', 'look' if q > .12 else 'left', 0) if q < .24 else hide.him(x, y, 'phone_crawl', int((x - 219) / 6) % 4)
        return hide.cord(hide.inn(t, 1, [(hide.shadow(x, y + 1, 28, 3), 0, 0, 1), (p, 0, 0, .8 + .12 * u)]), x - 7 + round(26 * u), y - 35 + round(22 * u))
    if t < never - .12:   # near: left, nobody. Then the whole head goes round to the right: her chair, and nobody in it
        turn = c.word(114, 2); b = breath(t); P = turned(lids(t, 'calm', turn + 1.), 8, -1, 1., 2, 3, 'shut', 0, 0, b, flame(t), ear=True, lean=round(4 * go(t, turn, .3)), px=-70) if t > turn else face(lids(t, 'calm', cut + .15, turn - .08), round(track(t, (cut + .15, 0), (cut + .3, -8))), 0, 1., 'uneasy', 0, 'calm', 0, 0, b, flame(t), ear=True, lean=-round(7 * go(t, cut + .15, .4)), px=-70)
        return dusty(t, [(once(X.chair_back, 0, 2), 128 + slide(t - cut, never - cut, 3, -3), 30, .8)] + P, 9, .7)
    k = 'right' if t < e + .15 else 'ear'; rel = round(track(t, (never + .5, 0), (never + .8, -1), (e, 1)))   # one long breath, only in the body
    r = T - e; her = 66 - round(92 * go(t, e + .10 * r, .36 * r)) + round(49 * go(t, e + .56 * r, .38 * r))
    img = X.room(t, .42, [(once(_her, 206), 0, her, .9)] * (t > e), 0, 2, dx=slide(t, T, 5, -5), lamps=1)
    return over(img, [(once(him, 'stand', k), -138, 34 + rel, .92)])
def _her(h):   # her back, black against the lamps: the round head, the long hair, the shoulders (cut where the chair hides her)
    import dialop as O; L = O.turn_head(0, h); L.m[L.yy > 236 - h + 112] = 0; return L
def _headback(L, x, y, r):   # her head over the back of a chair, from behind: round, hung with cables. (x, y) = middle
    import dialop as O; L.put(L.ell(x, y, r, r * 1.12) | L.rect(x - r, y, 2 * r, r * 2.6), 'void', S(1)); n = 7
    for i in range(-n, n + 1): u = i / n; O.cable(L, [(x + 2 * u, y - r * 1.1), (x + r * .62 * u, y - r * 1.02 + r * .16 * abs(u)), (x + r * 1.02 * u, y - r * .1), (x + r * 1.06 * u, y + r), (x + r * (1.02 + .08 * np.sin(i * 2.3)) * u, y + r * 2.6)], 4, 2 + i % 2, 5)
def _sitter():   # the big chair from behind, lower and to the left of his face, with somebody in it
    import exch_now as X; o = Layer(); _headback(o, 88, 48, 33); return merge(o, lift(X.chair_back(0, 2), -152, 62))
CLIMB = (((-20, 262), ((26, -8), (44, -30), (38, -92), (52, -140), (74, -186), (96, -206))), ((196, 280), ((-14, -26), (-22, -70), (-8, -120), (-32, -160), (-62, -196), (-82, -214))), ((60, 284), ((-6, -40), (10, -92), (-4, -140), (12, -190), (24, -222))))
def c8_sits(t, T, c):   # she explains the voice she uses. Behind him the chair is not empty any more, and the cables climb up to her by themselves. He feels it. He does not turn round
    import exch_now as X; a, v = c.on(68), c.word(68, 3); knows = c.word(68, 6); e = c.off(68)
    img = compose(A.EXCH(t, 0, .7)); img = over(img, [(once(_sitter), slide(t, T, -3, 1), 0, .96)])
    for i, (p0, st) in enumerate(CLIMB): img = X.feeler(img, (p0[0] + slide(t, T, -3, 1), p0[1]), st, np.clip((t / T - .04 - .10 * i) / .72, .05, 1), t + i, 3)
    dx = track(t, (a, 6), (a + .1, 3), (knows, 3), (knows + .1, -9), (e + .1, -9), (e + .25, 6)); lid = lids(t, close(t, (0, 'low'), (a, 'calm'), (knows, 'wide'), (e + .25, 'calm')), a * .5, e + .1)
    P = turned(lid, round(dx), round(track(t, (0, 4), (a, 4), (a + .2, 1))), .84 if t > knows else 1., round(2 * go(t, knows, .2)), round(track(t, (v, 1), (v + .4, 4), (knows, 4), (knows + .15, 8))), 'press' if t > v else 'shut', round(np.interp(t, [e + .3, e + .42, e + .55, e + .7], [0, -1, 2, 0])), 0, 0 if t > knows else breath(t), flame(t) * .97, ear=True, lean=round(2 * go(t, knows, .25)), px=84)
    return dust(over(img, P), t, seed=7)
def c8_us(t, T, c):   # one bar of light over his eyes and the receiver, all the rest dark. He pulls the headset off; the frightened voice is his own; and he looks at the thing it comes from
    a, d = c.on(69), c.word(69, 3); off = go(t, a * .30, a * .45); L = A.lay(A.slat, 126, -.30, 23, 262, .24, .98); far = A.lay(A.slat, 126, -.30, 23, 262, .34, .9); q = 1 - .12 * go(t, d, .4)
    dx = track(t, (a * .5, 1), (a * .62, -7), (d + 1.1, -7), (d + 1.25, 0)); dy = track(t, (a * .5, 2), (a * .62, 4), (d + 1.1, 4), (d + 1.25, 0)); lid = lids(t, close(t, (0, 'calm'), (a * .6, 'low'), (d, 'wide'), (d + .9, 'low'), (d + 1.25, 'calm')), a * .45, d + 1.15)
    P = face(lid, round(dx), round(dy), .8 if t > d else 1., 'uneasy', -round(track(t, (d, 0), (d + .15, 3))), 'press' if t > d else 'calm', round(track(t, (a * .5, 0), (a * .7, 2), (d + 1.1, 2), (d + 1.3, 0))), 0, breath(t), L * flame(t), hold=(0, 14 - round(6 * go(t, a * .5, .5)), 6 - round(10 * go(t, a * .5, .5))), px=26)
    if off < 1: P.insert(-1, (pc('headset', at=(26, 0)), round(270 * off), round(190 * off ** 3), L)); P.append((once(_free, 412, 156, 146, 'PINCH', .8), round(270 * off), round(190 * off ** 3), np.maximum(L, .62)))
    return dust(compose([(l, x, y, v * far * 1.1) for l, x, y, v in A.EXCH(t, 0, .7)] + [(once(_sitter), -14, 4, far)] + P), t, 26, 7)

HOVER = dict(t=[(6, 13, 12), (26, 27, 10.4), (46, 31, 8.6), (62, 26, 6.4)], i=[(50, 19, 8.8), (76, 24, 7.8), (95, 17, 7), (106, 5, 5.6)], m=[(54, 6, 8.8), (83, 7, 7.8), (103, -2, 7), (113, -16, 5.6)], r=[(48, -8, 8.6), (75, -11, 7.6), (92, -21, 6.8), (99, -34, 5.4)], p=[(40, -21, 8), (60, -28, 7), (73, -38, 6.2), (78, -49, 5)])
def _free(x, y, a, F='HOVER', s=.7):   # his free left hand, wrist at (x, y), fingers towards a degrees; the red sleeve comes up out of the lower right corner
    L = Layer(); f = HOVER if F == 'HOVER' else getattr(R, F); c, z = np.cos(np.radians(a)), np.sin(np.radians(a)); q = x - 36 * s * c, y + 36 * s * z
    R._hand(L, (x, y), a, s, 1, f, [(*q, 29 * s), (q[0] + 26, q[1] + 44, 36 * s), (q[0] + 52, 330, 48 * s)], R.CUFF, 85); return L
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
    return dusty(t, turned(lid, dx, dy, .78 if t > e else .88, 2 * (t > w(6)), round(track(t, (0, 3), (w(2), 3), (w(2) + .3, 5), (e, 5), (e + .2, 8))), m, sw + (m == 'mid'), slide(t, T, -4, 2), breath(t), flame(t), lean=-round(track(t, (e, 0), (e + .4, 2))), px=-62) + [(once(her_back), slide(t, T, 5, 0), 0, 1.)], 9, .55)
def c9_hear(t, T, c):   # over his shoulder: she listens, and hears nothing. Then close: but he can
    import dialop as O; w = lambda n: c.word(73, n); cut = w(4) - .12; q = c.off(73)
    if t < cut:   # her dial tries a little to one side and back, like a head that is cocked to hear better
        ang = round(track(t, (.25, 0), (w(1), 7), (w(2), 7), (cut, 0)) * 2) / 2; r = [(l, x + 78, y + 20, .84) for l, x, y, _ in O.big_parts(ang)]
        return dust(compose(A.EXCH(t, 0, .55) + r + A.behind(-128 + slide(t, cut, 0, 3), 10 + breath(t), .92)), t, 14, 11)
    k = go(t, cut, .5); L = np.where(np.hypot((XX - 214) / 150, (YY - 130) / (46 + 8 * k)) < 1, .98, np.where(np.hypot((XX - 214) / 168, (YY - 130) / (58 + 8 * k)) < 1, .62, .24)).astype(np.float32); u = w(8)
    dx = track(t, (w(5), 8), (w(5) + .1, -4), (u, -4), (u + .15, -7), (w(11), -7), (w(11) + .4, 0)); dy = track(t, (w(5), -3), (w(5) + .1, 1), (w(11), 1), (w(11) + .5, 5)); lid = lids(t, close(t, (0, 'calm'), (u, 'calm'), (w(11), 'low'), (q + .05, 'half'), (q + .3, 'shut')), w(5) - .06)
    return dust(compose([(l, x, y, v * .34) for l, x, y, v in A.EXCH(t, 0, .55)] + turned(lid, round(dx), round(dy), 1., round(2 * k), round(track(t, (cut, 2), (cut + .4, 5), (w(11), 5), (q, 7))), 'press' if t > w(11) else 'shut', round(3 * go(t, w(11), 1.)), 0, breath(t), L, lean=-round(3 * k), px=24)), t, 12, 11)
# ------------------------------------------------------------------ chapter 10
def drops(t, T):   # behind him the plugs fall out of the board, one after another, like slow rain
    import dialop as O; L = Layer()
    for i, x in enumerate((96, 34, 152, 440, 66, 124, 18, 170)):
        f = (t - T * (.03 + .115 * i)) / .8
        if 0 < f < 1: y = -10 + 330 * f * f; dx = round(5 * np.sin(6 * f + i)); O.cable(L, [(x + 9 - dx, y - 150), (x + dx, y - 80), (x, y)], 4, 3); O.plug(L, x, y, 180)
    return L
OUT = (0, .55, 0, 0, .55, 0, 0, .55)   # the rows of lamps that are still on, 0 = the top one
def amber(img, L, dx, dy, k):   # the holes of her dial burn through the blue of the room, as in c10_amber and c10_door
    q = sh((L.m == MATS['eye']) | (L.e > 0), dx, dy)[PAD:PAD + H, PAD:PAD + W]; ys, xs = np.where(q); x, y = xs.mean(), ys.mean(); img = np.where(q[..., None], compose([(L, dx, dy, 1.)]) * (1, .74, .42), img).astype(np.uint8)
    return bloom(bloom(img, x, y, 26, (255, 172, 66), .42 * k, 5), x, y, 70, (220, 130, 44), .16 * k, 5)
def c10_tight(t, T, c):   # the whole room: she stands, he looks up at her, the cord lies loose. It snaps tight and pulls him off his feet. Then close: both hands, and they hold
    snap = c.off(79) + .45; cut = snap + 1.15; w = lambda n: c.word(80, n); u = w(5) - .1
    if t < cut:
        import exch_now as X, dialop as O; n = min(9, int(max(0, t - snap) * 11)); x = -26 - (0 if t < snap else min(74, 8 + 8 * n)); go_ = t > snap; dx = slide(t, cut, 3, -3); her = 200
        img = X.room(t, .6, [(once(O.standing, her, 10), 24 + dx, (up_ := -20 - round(4 * go(t, snap + .3, .6))), .86)], None, dx=dx, lamps=OUT, tea=1.); img = amber(img, once(O.standing, her, 10), 24 + dx, up_, 1 + .05 * np.sin(t * 6) * np.sin(t * 1.7)); img = over(img, [(once(X.chair, 3, 0), 74 + dx, 0, .7)]); L = once(_small, 'stumble', n % 6) if go_ else once(_small, 'stand', 'right' if t < snap * .72 else 'ear')
        ex, ey = 240 + x + (-48 if go_ else -7), 165 if go_ else 157; p = [(-6, 158), (ex, ey)] if go_ else crv([(ex, ey), (ex - 5, ey + 34), (ex - 16, 226), (ex - 70, 231), (60, 226), (-10, 230)], False, 10)
        img = np.array(_wire(Image.fromarray(over(img, [(L, x, 0, .95)])), p, go_ and int(t * 30) % 2 and t < snap + .4)); return img
    two = cut; pull = track(t, (cut, 18.), (cut + .5, 6.), (T * .97, 9.)); shake = int(t * 7) % 2
    dx, dy = round(track(t, (cut, -8), (u, -8), (u + .2, 0))), round(track(t, (cut, 5), (u, 5), (u + .2, 0))); lid = lids(t, close(t, (cut, 'wide'), (cut + .7, 'calm'), (w(1), 'low'), (u, 'calm')), cut + .5, w(0) - .5)
    x = -round(pull * .4); hx, hy = -round(pull * .6), shake - round(3 * (1 - go(t, cut, .4))); x0, y0 = FX + 66 - 12 + 108 + x + hx, FY + HOLD + 322 + hy
    P = face(lid, dx, dy, .8 if t < cut + .5 else .95, 'terrified' if t < cut + .45 else 'firm' if t > u + .1 else 'uneasy', round(track(t, (u, 0), (u + .3, 1))), 'press', round(track(t, (cut, 3), (cut + .8, 1))), x, breath(t * 1.6), flame(t), hold=(1, hx, hy), lean=-round(pull * .12), px=66); return dust(compose(A.EXCH(t, 0, .55, (1, 4, 7)) + [(drops(t - cut, T - cut), 0, 0, 1.)] + P[:-1] + [(cord(x0, y0, -26), 0, 0, 1.), P[-1]]), t, seed=13)   # the cord runs behind his hands
def _small(f, k): return lift(getattr(R, 'phone_' + f)(k), 122, -127)   # small Wren, feet on y 236, middle x 240
def _wire(im, p, dy=0):   # black cord with a lit edge on the finished picture
    d = ImageDraw.Draw(im); p = [(round(a), round(b) + bool(dy)) for a, b in p]; d.line([(a, b + 1) for a, b in p], fill=(6, 8, 14), width=2); d.line(p, fill=(86, 108, 116), width=1); return im

# ------------------------------------------------------------------ chapter 11
def outdoors(t, li=.9): return compose([(l, x, y, v * li) for l, x, y, v in A.BOX(t)])
def c11_ask(t, T, c):   # over her shoulder, through the wet glass. He looks up at her, and he is not frightened. He asks her something nobody has asked her
    a, b, e = c.on(106), c.word(106, 1), c.off(106); m = ('shut', 'small', 'mid')[c.mouth(106, t)]; soft = go(t, a - .9, .8); d = slide(t, T, 3, -3)
    dx = track(t, (a - 1.3, 2), (a - 1.15, 8), (b + .9, 8), (b + 1.05, 6), (e, 6), (e + .1, 8)); dy = track(t, (a - 1.3, 5), (a - 1.15, -5), (b + .9, -5), (b + 1.05, 6), (e, 6), (e + .1, -5))   # at her face; down at her feet; back up
    P = turned(lids(t, close(t, (0, 'low'), (a - 1.2, 'calm'), (e + .5, 'low')), a - 1.25, a - .15, e + .02), round(dx), round(dy), 1., round(3 * soft), round(5 - 2 * soft + 2 * go(t, e, .4)), m if a - .05 < t < e else 'shut', round(1 - 2 * soft), 0, breath(t), flame(t), lean=round(2 * soft), px=-66)
    img = bloom(outdoors(t, .95), 170, -10, 230, (255, 176, 92), .30, 6); img = A.outglass(over(img, P), t, .5, d, .16); return A.motes(over(img, [(once(her_back), 12 - d, 2 + breath(t * .5), .95)]), t, 5, 6)
def _up(fn, *a): return lift(R.up_q(getattr(R, fn), *a), QX - 40, QY)   # turned face, head leaned back
def _beyond():   # what he looks at: the wood past her, and one old pole that stands alone in the fog
    L = Layer(); k = L.poly([(362, -30), (369, -30), (331, 300), (320, 300)]) | L.poly([(330, 45), (386, 54), (385, 59), (329, 50)]) | L.poly([(334, 63), (379, 70), (378, 74), (333, 67)]); L.put(k, 'void', S(4)); L.put(k & ~sh(k, 1, 0), 'fog3', S(3)); return L
def c11_where(t, T, c):   # from low, by the phone: he looks up, past her, into the wood. She did go out that night
    w = lambda n: c.word(108, n); e = c.off(108); q = w(6) - .25; f = once(_up, 'phone_arm_q'); li = flame(t)
    dx = track(t, (w(1), 5), (w(1) + .15, 8), (q, 8), (q + .12, 4), (e + .1, 4), (e + .22, 9)); dy = track(t, (w(1), -4), (w(1) + .15, -1), (q, -1), (q + .12, 2), (e + .1, 2), (e + .22, -2)); lid = lids(t, close(t, (0, 'calm'), (w(3), 'low'), (q, 'calm'), (e + .22, 'wide')), w(1), q, e + .12)
    n = round(track(t, (w(3), 0), (w(5), 1), (q, 1), (q + .4, -1))); b = breath(t); kn = round(track(t, (0, 2), (q, 2), (q + .3, 5), (e, 5), (e + .3, 7)))
    P = [(once(_lift, 'q_back', QX - 40, QY), 0, b, li)] + [(once(_up, *g), 0, n, li) for g in (('q_head',), ('q_eyes', lid, round(dx), round(dy), .9 if t > e + .2 else 1.), ('q_brows', round(3 * go(t, q, .3)), kn), ('q_mouth', 'press' if t > e else 'shut'), ('q_hat',))] + [(once(_lift, 'q_body', QX - 40, QY), 0, b, li * FALL), (f, 0, n, li)]
    B = A.BOX(t, 1, round(4 * np.sin(t * .35))); fade = .9 - .5 * go(t, q, 1.4); B[2:2] = [(once(_beyond), slide(t, T, 4, -10), 0, fade)]; B[4:4] = [(once(lift, once(her_back), 52, 8), slide(t, T, 0, -4), breath(t * .5), .8)]; img = A.cord(compose(B + P), QX - 40 + 116, 216 + n, t); return A.motes(over(img, [(once(_hook_at, 112, 36), slide(t, T, 6, 0), 0, .72 * li)]), t, 10, 3)
def c11_know(t, T, c):   # the danger while he thinks: the empty hook, near; his free hand comes in from the right edge, high above the bar, and waits over it. She stands right behind the glass
    import dialop as O; w = lambda n: c.word(83, n); d = slide(t, T, 3, -3); up_ = go(t, .25, w(3) + .15); r = [(l, x + 62 + d, y - 4 + breath(t * .5), .66) for l, x, y, _ in O.big_parts(0)]; b = A.BOX(t, 1, -d); li = flame(t)
    P = turned(lids(t, 'low', w(1), w(6)), 8, 5, 1., 0, 5, 'press', 2, 0, breath(t), li, px=-132)
    return A.motes(compose(b[:2] + r + b[2:] + P + at_hook(-52 + round(8 * (1 - up_)), li, round(16 + 156 * (1 - up_)), -22)), t, 9, 13)
def c11_hold(t, T, c):   # for a moment he can see it: the two of them talking. Then, from outside, what it costs. All the time the other hand waits over the hook, and sinks
    w = lambda n: c.word(85, n); k = w(9); e = c.off(85); cut = k - .12; h = round(-40 + 16 * t / T), round(14 - 6 * t / T)
    if t >= cut:
        g = go(t, w(16), .4); L = lids(t, close(t, (0, 'calm'), (w(11), 'low'), (w(16), 'calm'), (e + .5, 'low')), cut + .5, w(16) - .08, e + .45)
        P = face(L, round(track(t, (w(11), -5), (w(11) + .1, -6), (w(16), -6), (w(16) + .12, 0), (e + .4, 0), (e + .5, 6))), round(track(t, (w(11), 2), (w(11) + .1, 6), (w(16), 6), (w(16) + .12, 0), (e + .4, 0), (e + .5, 5))), 1., 'uneasy', -round(3 * g), 'press' if t > w(14) else 'uneasy', round(2 - 2 * g + 2 * go(t, e + .4, .6)), 0, breath(t), flame(t), hold=(0, 0, round(2 - 3 * go(t, w(11), .3) + 2 * go(t, w(14), .3))), px=-32)
        img = bloom(over(outdoors(t, .95), P + at_hook(h[0], flame(t), h[1], -4)), 240, -10, 230, (255, 176, 92), .30, 6); return A.outglass(img, t, .5, slide(t - cut, T - cut, 3, -3))
    dx = track(t, (0, 7), (w(4) - .2, 7), (w(4) + .1, 8), (w(8), 8), (w(8) + .2, 7)); dy = track(t, (0, 5), (w(4) - .2, 5), (w(4) + .1, -3), (w(8), -3), (w(8) + .2, 5)); lid = lids(t, close(t, (0, 'low'), (w(4) - .1, 'calm'), (w(8), 'low')), w(6))
    return boxed(t, turned(lid, round(dx), round(dy), 1., round(track(t, (w(4), 0), (w(4) + .3, 3), (w(8), 3), (w(8) + .3, 0))), round(track(t, (0, 3), (w(4), 2), (w(8), 2), (w(8) + .3, 6))), 'press' if t < w(4) else 'shut', round(track(t, (w(8), 0), (w(8) + .4, 2))), 0, breath(t), flame(t), px=-68) + at_hook(h[0], flame(t), h[1]), out=outside_her(t, .56, dy=-16))
def c11_two(t, T, c):   # the kind voice says he may go home, and for a second he believes it; the hand sinks towards the hook. Runs on into c11_hook without a jump
    w = lambda n: c.word(87, n); a, love, q = c.on(87), w(3), c.off(87); u = t - T
    dx = track(t, (a, 0), (a + .15, -7), (q + .3, -7), (q + .6, 6)); dy = track(t, (a, 0), (a + .15, 1), (w(4), 1), (w(4) + .5, 4), (q + .3, 4), (q + .6, 6))
    lid = lids(t, close(t, (0, 'calm'), (love, 'wide'), (love + .5, 'low'), (w(5), 'half'), (w(6) + .2, 'shut'), (q + .35, 'low')), a * .3)
    return boxed(u, face(lid, round(dx), round(dy), .9 if love < t < love + .5 else 1., 'uneasy', -round(track(t, (love - .1, 0), (love + .15, 4), (w(4), 4), (w(6), 0))), 'uneasy' if a < t < w(5) or t > q + .4 else 'calm', round(track(t, (w(4), 0), (w(6), 4), (q + .3, 4), (q + .6, 2))), 0, breath(u), flame(u), lean=-round(track(t, (w(4), 0), (w(6), 3), (q + .3, 3), (q + .6, 0))), px=-64) + at_hook(round(-24 + 12 * go(t, a, q - a)), flame(u), round(8 - 4 * go(t, a, q - a))), out=outside_her(u, .5, dy=-16))
def c11_hear(t, T, c):   # and then the other one asks if he is still there
    w = lambda n: c.word(89, n); a, q = c.on(89), c.off(89)
    dx = track(t, (a - .02, 6), (a + .1, -6), (q + .4, -6), (q + .9, 0)); dy = track(t, (a - .02, -3), (a + .1, 1), (w(3), 1), (w(3) + .5, 4)); lid = lids(t, close(t, (0, 'calm'), (a, 'wide'), (w(2), 'calm'), (w(4), 'low'), (q + .35, 'half'), (q + .7, 'shut')), a * .4)
    return boxed(t, turned(lid, round(dx), round(dy), .84 if a < t < w(2) else 1., round(track(t, (a, 0), (a + .1, 3), (q, 3), (q + .6, 0))), round(track(t, (0, 2), (a, 2), (a + .1, 6), (w(3), 6), (w(4), 8))), 'small' if a + .1 < t < w(1) + .2 else 'press' if t > w(4) else 'shut', round(track(t, (q + .3, 0), (q + .9, 3))), slide(t, T, 2, -2), breath(t) if t < a or t > q else 0, flame(t), px=-30), out=outside_her(t, dx=14))
@cached
def hook():   # the black wall phone of pbox at the right edge, its forked lever sticking out to the left, just as in c1_card
    import pbox; b, k = pbox._board(), pbox._bighook(); m = b.poly(crv([(300, 300), (298, 190), (304, 158), (322, 148), (400, 145), (540, 144)], False) + [(540, 300)])   # the outline of _board's phone
    return merge(lift(b, 0, 0, m), lift(k, 0, 0, grow(k.m == MATS['metal'])))
def _hook_at(dx, dy): return lift(hook(), dx, dy)
def at_hook(dy, on, dx=0, x=0): return [(once(_hook_at, 122, 18), x, 0, 1.15 * on), (once(_free, 420, 106, 196), x + dx, dy + 30, on)]   # drawn 30 px high, so the sleeve still reaches the bottom edge when the hand is up; dy 0: a finger's breadth above the hook; dx = how far the hand is still to the right of it, x = hook and hand together
def c11_hook(t, T, c):   # his free hand sinks on until it is a finger's breadth above the hook; his eyes come to us
    w = lambda n: c.word(90, n); a = c.on(90); me = w(10) - .15; n = round(track(t, (0, 0), (a, 2), (w(5), 6), (me, 12))); dy = -12 + n + (int(t * 5) % 2 if w(5) < t < me else 0)
    ex = track(t, (0, 6), (w(5) - .2, 6), (w(5) + .1, 7), (me, 7), (me + .2, 0)); ey = track(t, (0, 6), (a, 4), (w(5) - .2, 4), (w(5) + .1, -4), (w(8) - .2, -4), (w(8), 4), (me, 4), (me + .2, 0))
    lid = lids(t, close(t, (0, 'low'), (w(5) - .1, 'calm'), (w(8) - .1, 'low'), (me, 'calm')), a + .8, me - .03)
    P = face(lid, round(ex), round(ey), 1., 'uneasy', -round(track(t, (a, 0), (a + .4, 2), (me, 2), (me + .4, 0))), 'press' if t > me else 'uneasy', round(track(t, (0, 2), (me, 2), (me + .3, 0))), 0, breath(t), flame(t), px=-64)
    return boxed(t, P + at_hook(dy, flame(t), 4 - n // 3), out=outside_her(t, .5, dy=-16))
def c11_end(t, T, c):   # he asks us. On "hold on" nothing moves. Then the lamp goes
    a, h, q = c.on(91), c.word(91, 6), c.off(91); still = t >= h - .1; b0 = q + .5 * (T - q)
    on = 1. if t < q + .15 * (T - q) else .72 if t < b0 else max(.10, .72 - 1. * (t - b0) / max(.2, (T - b0) * .6))   # it sinks once, holds, and dies away: only two changes of light
    u = t - c.on(90) + 2.4   # the clock of c11_hook runs on: the cut between the two is not seen
    lid = 'calm' if still else lids(t, 'calm', a * .35, c.word(91, 3) + .35)
    P = face(lid, 0, 0, 1., 'uneasy', -round(track(t, (c.word(91, 2) - .1, 0), (c.word(91, 2) + .3, 3))), 'press' if t < a else 'uneasy', 0, 0, 0 if still else breath(u), on * (1. if still else flame(u)), px=-64)
    img = boxed(u, P + at_hook(round(7 * min(1, max(0, t) / h)), on), on, outside_her(u, .5 * on, dy=-16))
    return np.where((img.min(-1) > 110)[..., None] & (on < .5), img, img * min(1, .2 + .85 * on)).astype(np.uint8)   # the darkest fog of the palette is still blue: the night takes it too, all but the glint in his eyes
