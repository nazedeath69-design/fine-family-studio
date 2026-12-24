import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# Wren with his back to the closing door of Bus 13 (hook); the bell nobody rang (bell) and his hand on it (ring).
import numpy as np, bus, seat, wren
from bus import rr, stamp, blank, bands, leaf_box
from wren import S, part, tone, step, grow, strand, lock, lay, ease, mist, skin_at
GLANCE, BACK, SHUT = (.36, .44), (.60, .68), .90   # hook: eyes go to the empty seat / come back to us / the door is as good as shut (share of T)
PRESS, SIGN = .45, .48                             # ring: finger pushes the bell / STOPPING lights up
_c = {}
def got(k, fn):
    if k not in _c: _c[k] = fn()
    return _c[k]

# ------------------------------------------------------------------ hook
VX, HY = 220, 26                                   # vanishing point of the bus behind him: aisle and lit seat on the right of his head
_far = [(q, (62, 115, 168, 221)) for q in (.24, .33, .46)]
ROWS = _far + [(.66, (56, 126, 195, 265)), (1., (115, 172, 214)), (1.25, (165,))]   # no hat right above his own
ROWS2 = _far + [(.66, (62, 115, 168, 221)), (1., (62, 115, 168)), (1.25, (62, 118))]
def hazed(L, a):   # figures far down the bus stand in lit dust: black cloth turns dark brown
    k = L.m == MATS['coat']; L.m[k] = MATS['wood']; L.s[k] = np.clip(L.s[k] * .62 + .16 * a, 0, 1); L.s[L.m == MATS['pale']] *= 1.25; return L
@cached
def cabin(VX, HY, rows, free):   # everything inside the bus in one layer, vanishing point (VX, HY); free = the lit seat stands in the aisle
    L = Layer(); sp = L.m.shape; st, g = blobs(sp, 401, 26, 3), streaks(sp, 402, 4, 18); X, Y = L.xx - VX, L.yy - HY
    D = np.stack([np.abs(X) / 262, Y / 216, -Y / 86, np.full(sp, .2)]); k, s = D.argmax(0), D.max(0); z, wx, wy = 1 / s, X / s, Y / s; far = np.clip((1 - s) / .8, 0, 1)
    wall, floor, ceil, back = (k == i for i in range(4)); side = wall | back
    L.put(side, 'glow', np.clip(.10 + .24 * far + .03 * st, 0, 1)); L.put(side & (np.abs(wy - 44) < 3), 'metal', .62)
    f = z % .62; q = wall & (wy > -60) & (wy < 34); L.put(q & (f > .06) & (f < .54), 'metal', .5); q &= (f > .10) & (f < .50) & (wy > -52) & (wy < 28); L.put(q, 'fog3', np.clip(.40 + .06 * st, 0, 1))
    L.put(ceil, 'glow', np.clip(.14 + .18 * far + .02 * g, 0, 1)); L.put(floor, 'wood', np.clip(.32 + .2 * far + .05 * g, 0, 1))
    r = floor & (np.abs(wx) < 30); L.put(r, 'red', np.clip(.30 + .2 * far + .03 * st, 0, 1)); L.add(floor & (np.abs(np.abs(wx) - 27) < 1.2 / s), .14)
    b = rr(L, VX - 17, HY - 19, 34, 7, 3); part(L, b, 'metal', 5); L.put(rr(L, VX - 15, HY - 17, 30, 4, 2), 'glow', .9, .9)
    for q, cols in rows:
        o = blank(); big = 1. if q > 1 else q; F = [seat.body(q), seat.head(big), seat.hat(q)]
        for X_ in cols[::-1]:
            for sg in (-1, 1):
                x, y = VX + sg * X_ * q, HY + 79 * q
                if x > W + 30 or x < -40 or (free and sg > 0 and q > .6): continue
                for n, f_ in enumerate(F): stamp(o, seat.flip(f_) if sg < 0 else f_, round(x) - seat.SC, round(y) - seat.SB + (n == 1 and q > 1))
        if q < 1: hazed(o, 1 - q)
        put(L, o, 0, 0)
    if free:
        for o in (seat.seat(), seat.seat_hat()): put(L, o, VX - 135, HY - seat.HY)
    return L
def put(L, o, dx, dy):
    m = sh(o.m, dx, dy); k = m > 0; L.m[k] = m[k]; L.s[k] = sh(o.s, dx, dy)[k]; L.e[k] = sh(o.e, dx, dy)[k]
TOP = 9
def leaf(L, gl, x0, x1, sd, tex, gr):   # one door leaf from its hinge side to its rubber edge; two panels that unfold. sd 1 = its edge looks right
    n = 2; w = (x1 - x0) / n
    for j in range(n):
        x, r = round(x0 + j * w), round(x0 + (j + 1) * w) - round(x0 + j * w); lit = (j == (n - 1 if sd > 0 else 0)); base = .40 + (.05 if lit else -.05); s = min(8, max(3, r // 5)); gx, gw = x + s, r - 2 * s
        leaf_box(L, x, TOP, r, H - TOP, 'red', base, tex); leaf_box(L, x, TOP, 1, H, 'red', base + .2); leaf_box(L, x + r - 1, TOP, 1, H, 'void', .5)
        if gw > 1:
            leaf_box(L, gx - 1, TOP + 9, gw + 2, 254, 'void', .5); k = slice(TOP + 10 + PAD, TOP + 262 + PAD), slice(max(0, gx + PAD), max(0, gx + gw + PAD)); L.m[k] = 0; gl[k] = True
            for a in 'mse': z = getattr(L, a)[k]; o = getattr(gr, a)[k]; q = gr.m[k] > 0; z[q] = o[q]
            leaf_box(L, gx - 1, TOP + 262, gw + 2, 2, 'metal', .62); leaf_box(L, gx, 300, gw, 3, 'metal', .7)
    e = round(x1) - 5 if sd > 0 else round(x0); leaf_box(L, e, TOP, 5, H, 'void', .7); leaf_box(L, e + (4 if sd > 0 else 0), TOP, 1, H, 'metal', .72)
def lintel():
    L = Layer(); L.put(L.rect(-PAD, -PAD, W + 2 * PAD, PAD + TOP), 'red', np.clip(.46 + .05 * streaks(L.m.shape, 12, 6, 24), 0, 1)); L.put(L.rect(-PAD, TOP - 3, W + 2 * PAD, 3), 'metal', .6); L.add(L.rect(-PAD, TOP - 3, W + 2 * PAD, 1), .25); L.put(L.rect(-PAD, TOP, W + 2 * PAD, 1), 'void', .4); return L
def rim(parts, sg):   # the bus light catching his outline from behind, on one side; ragged like fur and wool
    s = wren.merge(*parts); M = s.m > 0; L = Layer(); n = (1.6 + 1.3 * blobs(M.shape, 12, 9, 1)).round(); k = M & ~sh(M, sg, 0) | M & (n > 1) & ~sh(M, 2 * sg, 0) | M & (n > 2) & ~sh(M, 3 * sg, 1); k |= M & ~sh(M, 0, 1) & ((L.xx - 113) * -sg > -10)
    L.put(k, 'glow', np.clip(.36 + .3 * s.s, 0, .7)); return L
def flakes(img, t, seed, n, v, big=.25):   # snow in front of the glass and in front of him: whole pixels, slow, slightly slanted
    r = np.random.default_rng(seed)
    for _ in range(n):
        a, b, p, q = r.random(4); y = int((b * (H + 20) + v * (.7 + .6 * q) * t) % (H + 20)) - 10; x = int((a * W + 7 * np.sin(t * .9 + 6.3 * p) - 5 * t) % W); s = 2 if q < big else 1
        if 0 <= y < H - 2: img[y:y + s, x:x + s] = RAMP[MATS['white'], 6 if s == 2 else 5]
WX, WY = -21, 40
def hook(t, T):
    u = t / T; fl = 1 + .02 * np.sin(t * 5.1) + .012 * np.sin(t * 13)
    c = np.clip(u / SHUT, 0, 1); c = c * (1.2 - .2 * c ** 2); over = np.sin(np.clip((u - SHUT) / .08, 0, 1) * np.pi)       # already moving at frame 1, slows, gives one pixel, settles
    xl, xr = 29 + 153 * c + round(over), 250 - 42 * c - round(over)
    P = got('hook', lambda: dict(cab=cabin(VX, HY, ROWS, True), top=lintel(), tex=.05 * blobs(Layer().m.shape, 5, 20, 3) + .03 * streaks(Layer().m.shape, 6, 5, 20, axis=0), gr=grime(), f=blobs((H, W), 41, 12, 3)))
    L = blank(); gl = np.zeros(L.m.shape, bool); leaf(L, gl, xl - 100 - 90 * c, xl, 1, P['tex'], P['gr']); leaf(L, gl, xr, xr + 26 + 60 * c, -1, P['tex'], P['gr']); s = slice(PAD, PAD + H), slice(PAD, PAD + W); gl = gl[s]
    li = (.80 + lamp(VX, 60, 230, .55) + lamp(VX + 2, 130, 70, .5, sy=1.4)) * fl
    img = compose([(P['cab'], 0, 0, li * np.where(gl, .8, 1))])
    fog = gl * bands(.62 + .24 * P['f'] + .05 * np.sin(t * .8), 6) * .62; img = np.clip(img * (1 - fog[..., None]) + np.array((176, 120, 58)) * fl * fog[..., None], 0, 255).astype(np.uint8)
    front = compose([(L, 0, 0, .98 + lamp(VX, 80, 200, .3)), (P['top'], 0, 0, .8)]); k = (L.m[s] > 0) | (P['top'].m[s] > 0); img[k] = front[k]
    flakes(img, t, 3, 22, 26, .2)
    # him
    a, b = ease((u - GLANCE[0]) / (GLANCE[1] - GLANCE[0])), ease((u - BACK[0]) / (BACK[1] - BACK[0])); g = a - b; firm = u > sum(BACK) / 2
    dx = round(9 * g - 1.2 * np.sin(np.clip((u - GLANCE[0] + .05) / .05, 0, 1) * np.pi)); hx = WX + round(2 * g); br = round(.5 + .5 * np.sin(t * 2.6)); sw = np.interp(u, [.74, .78, .82, .87], [0, -1, 2, 0]); hy = WY + round(max(0, sw))
    m = abs(u - sum(BACK) / 2); lid = 'shut' if m < .015 else 'half' if m < .035 else 'calm'
    look = [(lay(wren.f_back), WX, WY + br), (lay(wren.f_head), hx, hy), (lay(wren.f_hat), hx, hy), (lay(wren.f_body), WX, WY + br)]
    him = [(look[0][0], WX, WY + br, fl), (look[1][0], hx, hy, fl), (wren.f_eyes(lid, dx, 0, .86), hx, hy, fl), (wren.f_brows('firm' if firm else 'uneasy'), hx, hy, fl), (wren.f_mouth('press' if firm else 'uneasy'), hx, hy, fl), (look[2][0], hx, hy, fl), (look[3][0], WX, WY + br, fl * .92)]
    R = got(('rim', hx, hy, br), lambda: [rim(look, sg) for sg in (1, -1)]); him += [(R[0], 0, 0, (1.05 - .75 * c) * fl), (R[1], 0, 0, (1.1 - .3 * c) * fl)]
    k = np.zeros((H, W), bool)
    for l, x, y, _ in him[:1] + him[1:2] + him[5:7]: k |= sh(l.m, x, y)[s] > 0
    man = compose(him); img[k] = man[k]
    for b0 in (-.5, 1.1, 2.5): img = mist(img, 113 + 44, 226 + WY, t - b0, 1.5, a=.6, skip=skin_at(look[1][0], hx, hy))
    flakes(img, t, 9, 12, 44, .8); return img
def grime():   # dirt and shine on the glass, tall panes
    L = Layer(); sp = L.m.shape; gv = streaks(sp, 21, 6, 30, axis=0, keep=.6); d = blobs(sp, 22, 15, 3) + np.clip((L.yy - 200) / 60, 0, 1) * .8 + .3 * gv
    k = d > 1.05; L.put(k, 'wood', np.clip(.44 + .05 * gv, 0, 1))
    for a in (30, 38, 150, 236): L.put((np.abs(L.xx + (L.yy - 120) * .45 - a) < (2 if a != 38 else 1)) & (blobs(sp, a, 9) > -.3), 'paper', .62)
    return L

# ------------------------------------------------------------------ bell and ring: one framing, one clock (ring starts at second 0, bell ends there)
BX, BY = 100, 204                                  # middle of the push button
def mid(t, x): a, _, b, _ = fnt(16, True).getbbox(t); return round(x - (a + b) / 2)   # where a word starts to stand centred on x
def bell_set():   # chrome pole and the brass bell push nobody ever touched
    L = Layer(); sp = L.m.shape; st, g, gv = blobs(sp, 501, 9, 2), streaks(sp, 502, 2, 9), streaks(sp, 503, 6, 30, axis=0)
    k = part(L, L.rect(BX - 9, -PAD, 18, H + 2 * PAD), 'metal', 3)
    for x, w, n in ((-7, 3, 5), (-4, 2, 7), (-2, 3, 5), (5, 3, 1), (8, 1, 4)): tone(L, L.rect(BX + x, -PAD, w, H + 2 * PAD), n)
    step(L, k & (gv > .4), -1); step(L, k & (st > .8), -1)
    for y in (104, 278): c = part(L, rr(L, BX - 14, y, 28, 14, 3), 'metal', 4); L.rim(c, 0, -1); tone(L, L.rect(BX - 8, y + 2, 4, 10), 6); tone(L, L.ell(BX + 8, y + 7, 2.4, 2.4), 2)
    b = part(L, rr(L, BX - 46, 114, 92, 166, 13), 'wood', 4); L.put(b, 'wood', np.clip(.70 - .0022 * (L.xx - BX + 30) - .0008 * (L.yy - 114) + .05 * g + .04 * st, 0, 1)); L.rim(b, 0, -1, .22, -.25); L.rim(b, -1, 0, .15, -.2)
    q = rr(L, BX - 40, 120, 80, 154, 9); L.add(q & ~sh(q, 1, 1), -.22); L.add(q & ~sh(q, -1, -1), .16)
    for x, y in ((-39, 122), (33, 122), (-39, 265), (33, 265)): c = L.ell(BX + x + 3, y + 3, 3.4, 3.4); part(L, c, 'wood', 6); tone(L, L.line([(BX + x + 1, y + 5), (BX + x + 5, y + 1)], 1), 1)
    for y, t in ((123, 'BELL'), (247, 'STOP')):   # letters stamped into the brass, filled with old red enamel
        x = mid(t, BX); L.text(x + 1, y + 1, t, 'glow', .62, 16, True); L.text(x, y, t, 'void', S(2), 16, True)
    k = L.ell(BX, BY, 35, 35); part(L, k, 'wood', 6); L.rim(k, -1, -1, .2, -.3); a = L.ell(BX, BY, 31, 31); tone(L, a, 4); L.add(a & ~sh(a, 2, 3), -.3); tone(L, L.ell(BX, BY, 27, 27), 1)
    d = (blobs(sp, 505, 7, 2) + np.clip((132 - L.yy) / 14, 0, 1.2) + .9 * np.clip((L.yy - 236) / -50, -1, 0) > .85) & (L.m == MATS['wood']); L.put(d, 'white', np.clip(.44 + .06 * g, 0, 1))   # dust
    k = L.m > 0; o = k & ~sh(k, 0, 1) & (np.abs(L.xx - BX) > 10) & (np.abs(L.xx - BX) < 43) & (L.yy < 118); L.put(o | sh(o, 0, -1), 'white', S(5)); L.put(sh(o, 0, 1), 'white', S(4)); return L
def button(down):   # ivory button on its spring, grey with dust; pressed it sinks into the ring and the dust is gone where the finger was
    L = Layer(); y = BY - (0 if down else 4); st = blobs(L.m.shape, 511, 6, 2)
    if not down: part(L, L.ell(BX, BY, 23, 23) | L.rect(BX - 23, y, 47, 4), 'paper', 2)
    k = L.ell(BX, y, 23, 23); part(L, k, 'paper', 5); tone(L, k & ((L.xx - BX) + (L.yy - y) > 15), 4); tone(L, k & ((L.xx - BX) + (L.yy - y) < -17), 6); a = L.ell(BX, y, 17, 17); step(L, a & ~sh(a, 1, 1), -1); step(L, a & ~sh(a, -1, -1), 1)
    d = k & (st + .035 * (y - L.yy) > (.95 if down else .1)); L.put(d, 'white', S(5)); L.put(d & ~sh(d, 0, -1), 'white', S(4)); return L
def web(swing, torn):   # cobweb in the corner of pole and box, one long thread down over the button
    L = Layer(); A = (BX + 10, 62); c = (BX + 11, 113); w = lambda p, f: (p[0] + swing * f, p[1]); ends = [A, (BX + 20, 78), (BX + 31, 92), (BX + 42, 113)]; m = np.zeros(L.m.shape, bool)
    for i, e in enumerate(ends): m |= L.line([c, w(e, 0)], 1)
    for f in (.3, .5, .72, .92):
        p = [(c[0] + (e[0] - c[0]) * f, c[1] + (e[1] - c[1]) * f) for e in ends]
        for a, b in zip(p, p[1:]): m |= strand(L, [a, w(((a[0] + b[0]) / 2 - 2, (a[1] + b[1]) / 2 + 3), 1), b])
    m |= strand(L, [(BX + 40, 117), w((BX + 34, 150), 1), w((BX + 27, 176), 2), w((BX + 25, 192), 3)] if torn else [(BX + 40, 117), w((BX + 20, 160), 1), w((BX - 2, 186), 1), (BX - 24, 226)])
    L.put(m, 'white', S(5)); L.put(m & ((L.xx + L.yy).astype(int) % 7 < 2), 'white', S(7)); return L
def sign():   # STOPPING, dark
    L = Layer()
    for x in (126, 206): L.put(L.rect(x, -PAD, 4, PAD + 46), 'metal', .34); L.add(L.rect(x, -PAD, 1, PAD + 46), .2)
    k = part(L, rr(L, 104, 43, 124, 34, 5), 'metal', 3); L.rim(k, 0, -1, .25, -.2); k = rr(L, 108, 47, 116, 26, 3); L.put(k, 'void', S(2)); L.add(k & L.rect(108, 47, 116, 1), .2); return L
def letters(on):
    L = Layer(); x = mid('STOPPING', 166)
    if on: L.put(rr(L, 109, 48, 114, 24, 3), 'eye', S(2), S(2)); L.put(rr(L, 113, 51, 106, 18, 5), 'eye', S(3), S(3)); L.text(x, 49, 'STOPPING', 'eye', S(6), 16, True, glow=S(6))
    else: L.text(x, 49, 'STOPPING', 'eye', S(1), 16, True, glow=S(1))
    return L
def night():   # what the closing gap still shows of the stop: blue dark, a few trunks, snow on the ground
    L = Layer(); L.put(L.rect(204, -PAD, 120, H + 2 * PAD), 'sky', np.clip(.30 + .0011 * L.yy, 0, 1))
    for x, w in ((222, 5), (236, 3), (246, 7), (262, 4)): L.put(L.rect(x, -PAD, w, 400), 'fog2', .42)
    k = L.yy > 338 + 3 * np.sin(L.xx / 9); L.put(k & (L.xx >= 204), 'white', np.clip(.36 + .10 * streaks(L.m.shape, 531, 4, 16), 0, 1)); return L
def _bell(q, T=None):   # q = seconds, 0 = the cut between the two shots; T = length of ring, None while nobody has rung yet
    u = q / T if T else 0; on = u >= SIGN; age = q - PRESS * T if T else -1; down = age >= 0; fl = 1 + .02 * np.sin(q * 5.1) + .012 * np.sin(q * 13)
    P = got('bell', lambda: dict(cab=cabin(172, 60, ROWS2, True), set=bell_set(), up=button(0), dn=button(1), sign=sign(), off=letters(0), on=letters(1), night=night(), hand=wren.hand_bell(), tex=.05 * blobs(Layer().m.shape, 5, 20, 3)))
    d = round(1.3 * q); warm = lamp(168, 62, 210, .9) * ease((u - SIGN) / .06) if T else 0
    e0 = 231 + round(2.2 * min(q, .6)); e1 = 259 - round(1.6 * min(q, .6))                      # the gap goes on closing until the leaves lean on his sleeve
    A, B = blank(), blank(); x0 = 207
    leaf_box(A, x0 - 7, -PAD, 8, H + 2 * PAD, 'metal', .34); leaf_box(A, x0 - 7, -PAD, 1, H + 2 * PAD, 'metal', .62); leaf_box(A, x0 + 1, -PAD, e0 - x0 - 1, H + 2 * PAD, 'red', .38, P['tex']); leaf_box(A, x0 + 4, -PAD, 1, H + 2 * PAD, 'red', .20)
    leaf_box(A, e0 - 6, -PAD, 5, H + 2 * PAD, 'void', .6); leaf_box(A, e0 - 1, -PAD, 1, H + 2 * PAD, 'sky', .8); leaf_box(B, e1, -PAD, 6, H + 2 * PAD, 'void', .6); leaf_box(B, e1, -PAD, 1, H + 2 * PAD, 'sky', .7); leaf_box(B, e1 + 6, -PAD, W + PAD - e1 - 6, H + 2 * PAD, 'red', .30, P['tex'])
    img = compose([(P['cab'], d, 0, (.50 + lamp(172, 70, 130, .34) + .9 * warm) * fl), (P['night'], 0, 0, 1)]); n = img.copy(); flakes(n, q + 9, 21, 60, 30, .3); img[:, x0:] = n[:, x0:]
    near = (.62 + lamp(70, 150, 230, .62)) * fl * (1 - .06 * min(q, 0)); shake = 3 * np.sin(age * 26) * np.exp(-age * 5) if down else np.sin(q * 1.7)
    parts = [(A, 0, 0, near + .3 * warm), (P['set'], 0, 0, near), (P['dn'] if down else P['up'], 0, 0, near * 1.06), (web(round(shake), down), 0, 0, near), (P['sign'], 0, 0, .9), (P['on'] if on else P['off'], 0, 0, 1)]
    if T:
        far_ = 1 - ease((u - .04) / .28); pull = np.sin(np.clip((u - .37) / .08, 0, 1) * np.pi) ** 2; hover = 1 - ease((u - (PRESS - .05)) / .05); hx = round(150 * far_ + 25 * hover + 7 * pull * hover + (1 - far_) * hover * np.sin(q * 9)); hy = round(40 * far_ - 5 * hover - 2 * pull * hover)
        hm = sh(P['hand'].m, hx - 5, hy + 8)[PAD:PAD + H, PAD:PAD + W] > 0; on_ = P['set'].m[PAD:PAD + H, PAD:PAD + W] > 0; sha = np.where(hm & on_, .62, 1); parts = [(l, x, y, li * sha if l in (P['set'], P['dn'], P['up']) else li) for l, x, y, li in parts]
        parts.append((P['hand'], hx, hy, near * 1.04 + .15 * warm))
    parts.append((B, 0, 0, .8)); front = compose(parts); k = np.zeros((H, W), bool)
    for l, x, y, _ in parts: k |= (sh(l.m, x, y) if x or y else l.m)[PAD:PAD + H, PAD:PAD + W] > 0
    img[k] = front[k]
    r = np.random.default_rng(7)
    for a, b, c, e in r.random((14, 4)):   # dust hanging in the light
        x, y = int(20 + a * 185 + 5 * np.sin(q * .6 + 7 * c)), int((40 + b * 300 + (3 + 4 * e) * q) % 330); img[y, x] = np.maximum(img[y, x], RAMP[MATS['white'], 4 + (np.sin(q * 1.3 + 7 * e) > 0)])
    if 0 <= age < .9:   # 68 years of dust jump off
        for a, b, c, e in r.random((46, 4)):
            f = a * 2 * np.pi; R = 24 + 10 * b; x = int(BX + np.cos(f) * R + np.cos(f) * (18 + 50 * c) * (1 - np.exp(-3 * age))); y = int(BY + np.sin(f) * R + (np.sin(f) * 34 - 34 * e) * (1 - np.exp(-4 * age)) + 60 * age * age)
            if age < .35 + .55 * e: s = 2 if c > .5 and age < .4 else 1; img[y:y + s, x:x + s] = RAMP[MATS['white'], 7 - int(age * 4)]
    if on: img = bloom(img, 168, 61, 118, (255, 92, 40), .42 * ease((u - SIGN) / .06), 5)
    return img
def bell(t, T): return _bell(t - T)
def ring(t, T): return _bell(t, T)

if __name__ == '__main__':
    import time; O = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/087405508710/scratchpad/p3/door'; os.makedirs(O, exist_ok=True); rows = []
    for f, T in ((hook, 3.4), (bell, 2.4), (ring, 1.8)):
        a = time.time(); f(0, T); a0 = time.time() - a; fr = []; ts = []
        for t in (0, .25 * T, .5 * T, .75 * T, T - 1 / FPS): a = time.time(); i = f(t, T); ts.append(time.time() - a); assert i.shape == (H, W, 3) and i.dtype == np.uint8; fr.append(i)
        rows.append(np.hstack(fr)); f(T * .6, T * 1.3); print(f.__name__, 'first %.1f' % a0, 'frames', np.round(ts, 3))
    save(np.vstack(rows), f'{O}/sheet.png', 2); save(hook(0, 3.4), f'{O}/hook_0.png', 4)
    assert (bell(2.4, 2.4) == ring(0, 1.8)).all()   # ring starts on bell's last picture
