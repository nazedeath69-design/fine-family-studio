# The Counter up close: behind (the hook), reach (the long finger), two (it counts him).
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('..', '../cast', '../01_never_wait_alone')]
import numpy as np
from engine.px import *
import counter as C, wren as R
from counter import ease, settle, mix, chain, limbs, tf, once, FC, FACE, OLD
from wren import S, lay

# ---- the plate, repainted for every tilt (never rotated as a picture): same cracks, tallies and bark as counter.one_detail
def tex():
    s = Layer().m.shape; return streaks(s, 5, 8, 34, axis=0, keep=.3), blobs(s, 6, 30, 3), blobs(s, 8, 40, 2), blobs(s, 9, 12, 2), blobs(s, 15, 13, 2)
def local(L, rot, cx, cy):   # pixel -> place on the untilted plate
    c, s = np.cos(np.radians(rot)), np.sin(np.radians(rot)); x, y = L.xx - cx, L.yy - cy; return x * c + y * s, y * c - x * s
def head(rot, cx, cy, neck):   # neck: outline of the trunk below the plate, on the screen
    L = Layer(); hw, hh = FC[2:]; xl, yl = local(L, rot, cx, cy); u, v = xl / hw, yl / hh; r = np.random.default_rng(3); at = lambda pts, k=1: tf(pts, cx, cy, k, k, rot)
    q = np.clip(np.rint(yl + FC[1] + PAD), 0, L.m.shape[0] - 1).astype(int), np.clip(np.rint(xl + FC[0] + PAD), 0, L.m.shape[1] - 1).astype(int); g, n, w, e, _ = [a[q] for a in lay(tex)]
    for x, y, a, ln, b in ((-40, -104, 118, 60, 8), (-8, -118, 94, 70, 9), (36, -110, 62, 66, 8), (62, -88, 40, 52, 6), (-68, -80, 146, 50, 6)): (X, Y), = at([(x, y)]); branch(L, X, Y, a - rot, ln, b, 'near', int(x) + 90, .34, 3)
    rag = [(x * (hw + 17) + 3.5 * np.sin(i * 2.4) + 2 * np.sin(i * 5.1), y * (hh + 22) - 5 + 3 * np.sin(i * 3.3)) for i, (x, y) in enumerate(FACE)]
    j = L.poly(neck); t0 = lay(tex); X = L.xx - (neck[0][0] + neck[1][0]) / 2; h = np.maximum(0, L.yy - 330)   # the trunk stands still while the plate tilts; its ridges fan out over the shoulders
    L.put(j, 'near', np.clip(.30 + .16 * np.sin(X * 55 / (100 + h) + 3 * t0[2]) + .14 * t0[0] + .08 * t0[1] - .0010 * np.abs(X + 20), 0, 1)); L.rim(j, -1, -1, .34, -.2)
    k = L.poly(at(rag)); L.put(k, 'near', np.clip(.34 + .14 * np.sin(xl * .55 + 3 * w) + .14 * g + .08 * n - .0012 * np.abs(xl + 20), 0, 1)); L.rim(k & ~j, -1, -1, .34, -.2); L.add(sh(k, 2, 6) & ~k & j, -.2)
    k = L.poly(tf(FACE, cx, cy, hw, hh, rot)); G = lambda x, y, a, b: np.exp(-((u - x) / a) ** 2 - ((v - y) / b) ** 2)
    s = .80 - .16 * u - .10 * v - .20 * (u * u + v * v) - .24 * (G(-.42, -.20, .25, .15) + G(.42, -.20, .25, .15)) - .10 * (G(-.62, .34, .16, .3) + G(.62, .34, .16, .3)) + .07 * G(0, -.62, .5, .2) + .06 * (G(-.5, .16, .2, .13) + G(.5, .16, .2, .13)) - .10 * G(0, .58, .34, .07)
    L.put(k, 'pale', np.clip(s + .035 * g + .04 * n, .03, 1)); L.rim(k, -1, -1, .14, -.3); L.put(sh(k, -2, -2) & ~k, 'void', .1)
    for x, y, a, m in ((-.7, -.72, 300, 5), (.62, -.82, 240, 6), (.9, .05, 200, 5), (-.8, .4, 20, 4), (.2, .96, 100, 4), (-.1, -.98, 265, 4)):   # cracks
        P = [(x * hw, y * hh)]
        for i in range(m): a += r.normal(0, 26); d = 7 + r.random() * 6; P.append((P[-1][0] + d * np.cos(np.radians(a)), P[-1][1] - d * np.sin(np.radians(a))))
        P = at(P); c = (L.line(P[:3], 2) | L.line(P[2:], 1)) & k; L.add(c, -.42); L.add(sh(c, 1, 1) & ~c & k, .12)
    o = k & ~L.poly(tf(FACE, cx, cy, hw - 7, hh - 8, rot)) & (e > .35); L.put(o, 'near', .42); L.rim(o, 1, 1, .2, -.2)   # bark grown over the edge
    q = np.zeros(L.m.shape, bool)
    for p in OLD: q |= limbs(L, [(tf(p, cx, cy, hw, hh, rot), (2, 4, 1) if len(p) == 3 else (2, 3, 1))])
    q &= k; L.put(q, 'pale', .30); L.add(sh(q, 1, 1) & ~q & k, .11); L.add(sh(q, -1, -1) & ~q & k, -.10); return L
def edges(rot, cx, cy, neck):   # bark and antler pixels that catch the embers
    B = lay(head, rot, cx, cy, neck); L = Layer(); k = B.m > 0; xl, yl = local(L, rot, cx, cy); hw, hh = FC[2:]; r = np.hypot(xl / hw, yl / hh); g = C.grain(L)
    L.put(k & ~sh(k, 0, -1) & (yl < 0) & (r > 1), 'wood', .86); lip = L.poly(tf(FACE, cx, cy, hw + 4, hh + 4, rot)) & ~L.poly(tf(FACE, cx, cy, hw, hh, rot)) & k
    L.put(lip & (lay(tex)[4] + .5 * g > -.12) & (r < 1.035 + .02 * g), 'wood', np.clip(.70 + .14 * g, 0, 1)); return L
def ember(L, rot, cx, cy, off, seed, bow, b):   # one burning stroke, cut from the top down; b = 0..1 of its length; off = pixels from the middle of the plate
    r = np.random.default_rng(seed); n = 26; Q = tf([(off + bow * np.sin(i * .23) + r.normal(0, .7), i * 5.2 - 66) for i in range(n)], cx, cy, 1, 1, rot); w = [2 + 9 * np.sin(np.pi * min(1, (i + 1.2) / (n + 1))) ** .55 + r.normal(0, .7) for i in range(n)]
    m = max(2, int(round(n * b))); q = limbs(L, [(Q[:m], w)]); L.put(sh(q, 1, 0) | sh(q, -1, 0) | sh(q, 0, 1), 'eye', .30, .30); L.put(q, 'eye', .57, .57)
    if m > 3: L.put(limbs(L, [(Q[1:m], [max(1, a - 4) for a in w[1:]])]) & q, 'eye', .72, .72); L.put(limbs(L, [(Q[2:m], [max(1, a - 8) for a in w[2:]])]) & q, 'eye', .95, .95)
    return Q[m - 1]
ONE, TWO = (-14, 51, 3), (11, 53, -1.5)   # where the two strokes stand

# ---- the finger: bark skin shaded round every bone, swollen joints, a dark nail with an ember at its point
def finger(L, J, ws, base=.46, hot=1., rim=.88):
    tx = lay(tex)[0]
    def bone(a, b, w0, w1, v):
        k = limbs(L, [([a, b], (w0, w1))]); d = np.hypot(b[0] - a[0], b[1] - a[1]) + 1e-3; ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d; nx, ny = (uy, -ux) if ux < 0 else (-uy, ux)   # n = the side turned up
        if ny > 0: nx, ny = -nx, -ny
        X, Y = L.xx[k] - a[0], L.yy[k] - a[1]; al, ac = X * ux + Y * uy, X * nx + Y * ny; q = np.clip(np.rint(al) + 40, 0, 400).astype(int), np.clip(np.rint(ac) + 150, 0, 300).astype(int)
        L.m[k] = MATS['wood2']; L.s[k] = np.clip(v + .24 * np.clip(ac / (w0 / 2), -1, 1) + .15 * tx[q] + .09 * np.sin(ac * 1.25 + al * .05), .03, 1); return k
    A = np.zeros(L.m.shape, bool)
    for i in range(len(J) - 1): A |= bone(J[i], J[i + 1], ws[i], ws[i + 1], base)
    for (x, y), w in zip(J[1:-1], ws[1:-1]):   # knuckles
        k = L.ell(x, y, w * .58, w * .55) | L.ell(x + w * .12, y - w * .16, w * .46, w * .46); L.put(k, 'wood2', np.clip(base - .02 - .26 * (L.yy - y) / (w * .6) - .10 * (L.xx - x) / (w * .6) + .12 * C.grain(L), .05, 1)); A |= k
        L.add(L.mask(lambda dr: [dr.line([(round(X + PAD), round(Y + PAD)) for X, Y in ((x - w * .30, y + d + 1), (x, y + d - 1), (x + w * .34, y + d + 1))], fill=255) for d in (-3, 1, 4)]) & k, -.24)
    a, b = J[-2], J[-1]; n = [(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f) for f in (.42, .75, 1.06)]; w = ws[-2]; L.put(limbs(L, [(n, (w * .85, w * .7, 2))]), 'void', .3); L.put(limbs(L, [([(x, y - 1) for x, y in n], (w * .5, w * .38, 1))]), 'wood2', .42)
    A |= L.m > 0; e = A & ~(sh(A, 0, 1) & sh(A, 1, 0)); L.put(e & (L.m == MATS['wood2']), 'wood2', np.clip(rim - .22 * (tx < 0), 0, 1)); L.add(A & ~sh(A, 0, 2) & ~e, .10); o = R.grow(A) & ~A; L.put(o, 'void', .4)
    if hot > 0:
        x, y = n[-1]; f = [(b[0] + (a[0] - b[0]) * q, b[1] + (a[1] - b[1]) * q) for q in (.34, .16, -.06)]
        L.put(limbs(L, [(f, (3, 6, 5))]), 'eye', .44, .44 * hot); L.put(limbs(L, [(f[1:], (4, 4))]), 'eye', .70, .70 * hot); L.put(L.ell(x, y, 1.7, 1.7), 'eye', .95, .95 * hot)
    return A
def smoke(img, x, y, t, n=11, a=.34):   # a thin thread rising from an ember, in hard steps
    q = slice(max(0, int(y) - 56), max(1, int(y) + 4)), slice(max(0, int(x) - 16), max(1, int(x) + 22)); out, img, xx, yy, ba = img.copy(), img[q], XX[q], YY[q], BAYER[q]
    for i in range(n):
        f = (i + (t * 2.2) % 1) / n; X, Y = x + 5 * f * np.sin(5 * f - t * 1.7) + 3 * f, y - 5 - 44 * f; d = np.clip(1.3 - np.hypot((xx - X) * 1.2, yy - Y) / (1.2 + 3.2 * f), 0, 1); d = np.floor(d * 2 + ba * .9) / 2 * a * (1 - f); img = (img + (np.array((176, 176, 176)) - img) * np.clip(d, 0, 1)[..., None]).astype(np.uint8)
    out[q] = img; return out
def sparks(img, x, y, t, n=7, seed=2, h=60):
    r = np.random.default_rng(seed)
    for a, b, c in r.random((n, 3)):
        f = (t * (.35 + .3 * c) + a) % 1; X, Y = int(x + (b - .5) * 26 * f + 4 * np.sin(6 * f + 9 * a)), int(y - h * f)
        if 0 <= X < W and 0 <= Y < H and f < .85: img[Y, X] = ((255, 208, 120), (240, 128, 48), (138, 60, 34))[min(2, int(f * 3.4))]
    return img

# ---- Wren, by his own layers, moved by whole pixels
def mv(fn, dx, dy, *a): return R.merge((fn(*a), dx, dy))   # big moves are baked in: compose() only slides by PAD
def face(dx, G, hy, br, fl, eyes, brows, mouth, li=1.):   # brows: a mood, or (left brow lift, right brow lift) on the calm brows
    b = [(lay(mv, half, dx, G, i), 0, hy - v, fl * li) for i, v in enumerate(brows)] if isinstance(brows, tuple) else [(lay(mv, R.f_brows, dx, G, brows), 0, hy, fl * li)]
    fall = np.where(((XX - dx - 178) / 205) ** 2 + ((YY - 230) / 178) ** 2 < 1, 1, .81).astype(np.float32)
    return [(lay(mv, R.f_back, dx, G), 0, br, fl * li), (lay(mv, R.f_head, dx, G), 0, hy, fl * li), (lay(mv, R.f_eyes, dx, G, *eyes), 0, hy, fl * li), *b, (lay(mv, R.f_mouth, dx, G, mouth), 0, hy, fl * li), (lay(mv, R.f_hat, dx, G), 0, hy, fl * li), (lay(mv, R.f_body, dx, G), 0, br, fl * li * fall)]
def half(i): L = R.f_brows('calm').copy(); L.m[(L.xx > R.CX) != i] = 0; return L
def rimlight(dx, G):   # his outline on the side of the thing: it catches the ember
    a = R.merge(lay(R.f_back), lay(R.f_head), lay(R.f_hat), lay(R.f_body)); k = a.m > 0; L = Layer(); q = k & ~sh(k, -1, 0) | k & ~sh(k, -2, 1); L.put(q & (L.xx > R.CX + 20), 'eye', .50); return R.merge((L, dx, G))

# ---- shot: behind him (the hook)
SB = (4, 36, 76, 60)   # the rule board
def sign():
    L = Layer(); x, y, w, h = SB; L.put(L.rect(x + 2, y + 3, w, h), 'void', .2); k = L.poly([(x + 1, y), (x + w - 2, y + 1), (x + w, y + 3), (x + w - 1, y + h - 2), (x + w - 5, y + h), (x, y + h - 1)])
    n = blobs(L.m.shape, 12, 20, 3); g = streaks(L.m.shape, 13, 4, 12, axis=0, keep=.7); L.put(k, 'paper', np.clip(.72 + .05 * n + .03 * g, 0, 1)); ed = np.minimum(np.minimum(L.xx - x, x + w - L.xx), np.minimum(L.yy - y, y + h - L.yy)); L.add(k & (ed < 3), -.12); L.rim(k, 1, -1, .10, -.2)
    r = np.random.default_rng(6); ink = np.zeros(L.m.shape, bool)
    for word, x0, y0, lw, gap in (('NEVER', 10, 41, 9, 5), ('WAIT', 13, 59, 11, 5), ('ALONE', 10, 77, 9, 5)):
        for ch in word:
            ww = {'W': lw + 4, 'I': 3, 'N': lw + 1}.get(ch, lw); dy = int(r.integers(-1, 2))
            for st in C.GLYPH[ch]: P = [(x0 + a * ww, y0 + dy + b * 13) for a, b in st]; ink |= L.line(P, 3)
            x0 += ww + gap
    L.put(ink & k, 'red', np.clip(.58 + .07 * n + .06 * g, 0, 1)); L.rim(ink & k, 1, -1, .10, -.16)
    pe = blobs(L.m.shape, 44, 12, 3) - np.clip(ed, 0, 30) * .06; q = k & (pe > .25) & ~R.grow(ink); L.put(q, 'wood', .46); L.rim(q, 1, 1, .16, -.2)
    for a, b in ((x + 4, y + 4), (x + w - 5, y + 4), (x + 4, y + h - 5)): z = L.ell(a, b, 1.8, 1.8); L.put(z, 'metal', .6); L.rim(z, 1, -1, .3, -.3); L.add(L.rect(a, b + 3, 1, 9) & k, -.2)
    return L
def wall(): return R.merge((lay(R.bg_boards), -102, 0))
BC, BN = (194, 140), ((150, 236), (232, 228), (252, 300), (284, 390), (300, 520), (120, 520), (140, 390), (146, 300))
def shot_behind(t, T=4.3):
    p = t / T; fl = 1 + .02 * np.sin(t * 9) + .012 * np.sin(t * 23); fog = C.drift(t + 3, .1); br = round(.5 + .5 * np.sin(t * 2.6)); dx = -44; G = 58
    a = (-9, *BC, BN); lx, ly = round(-6 * ease(p, .05, .9)), round(5 * ease(p, .05, .9) + 1.2 * np.sin(t * 1.3)); pu = 1 + .10 * np.sin(t * 2.1) + .04 * np.sin(t * 7.3)   # it leans in, the ember breathes
    cx, cy = BC[0] - 13 + lx, BC[1] + ly; glow = lamp(cx, cy, 170, 1.05, .85, 1.1) * pu; key = np.maximum(.60 + lamp(120, 60, 190, .30) * fl, .40 + glow * .7); hot = lamp(cx, cy + 20, 270, 1.3, .9, 1.2) * pu
    Z = Layer(); ember(Z, -9, *BC, *ONE, 1.); E = lay(edges, *a).copy(); E.m[E.s * hot.max() < .12] = 0; li = .30 + lamp(108, 60, 210, 1.15 * fl)
    go = ease(p, .10, .24); ex = round(5 + 4 * go); lid = 'shut' if .515 < p < .53 else 'half' if .507 < p < .54 else 'wide'; sw = np.interp(p, [.62, .67, .71, .76, .82], [0, -1, 2, 1, 0]); hy = round(max(0, sw))
    N = Layer()
    for i, (x, y, h) in enumerate(((258, 330, 74), (241, 334, 92), (224, 338, 84))):   # late in the shot: long fingers open behind his shoulder, one after the other
        f = settle(p, .50 + .07 * i, .80 + .07 * i); y += 118 * (1 - f)
        if f > .02: finger(N, chain(x, y + 200, [(200, 90), (h * .5, 97 - 4 * i), (h * .34, 112 + 14 * i * f + 40 * (1 - f)), (h * .36, 142 + 12 * i * f + 60 * (1 - f) + 2 * np.sin(t * 2 + i))]), (17, 15, 13, 10, 3), .40, 0)
    pr = [(once('of', C.fogwall, 125, 150, 330, .75, 34), 20, 0, fog), (once('t1', C.trees_layer, 1), 0, 0, 1), (lay(head, *a), lx, ly, key), (E, lx, ly, np.clip(hot, 0, 1)), (Z, lx, ly, 1), (N, 0, 0, .55 + .5 * glow), (lay(wall), 0, 0, li), (lay(sign), 0, 0, li * .92), (lay(mv, C.hook_lamp, -44, 0), 0, 0, 1)]
    pr += face(dx, G, hy, br, fl, (lid, ex, 0, .78), 'terrified', 'press' if .62 < p < .78 else 'uneasy'); pr.append((lay(rimlight, dx, G), 0, br, np.clip(hot * 1.2, 0, 1)))
    img = bloom(compose(pr), cx, cy, 120, (240, 100, 36), .22 * pu); img = bloom(img, 108, 48, 80, a=.28 * fl); img = bloom(img, 108, 48, 22, (255, 240, 190), .55 * fl, 3)
    for b0 in (-.6, 1.0, 2.6, 4.2, 5.8): img = R.mist(img, R.CX + dx + 48, 226 + G, t - b0, a=.6, skip=R.skin_at(lay(mv, R.f_head, dx, G), 0, hy))
    return R.motes(sparks(img, cx, cy - 20, t), t)

# ---- shot: it reaches for him
def warm(img, hot, k):   # ember light on him: colour in hard steps
    d = np.floor(np.clip(hot * 1.15, 0, 1) * 3 + BAYER * .5) / 3 * k; return np.clip(img * (1 + d[..., None] * np.array((.06, -.20, -.46))), 0, 255).astype(np.uint8)
FA = [(246, 512), (257, 372), (247, 250), (215, 164), (177, 214)]   # the finger, arrived
FB = [(300, 650), (300, 510), (284, 408), (258, 330), (278, 392)]   # and before
FW = (32, 27, 23, 17, 6)
RC = (262, 128); RN = ((226, 236), (300, 236), (300, 520), (214, 520), (222, 360))
def burn(): L = Layer(); ember(L, -7, *RC, *ONE, 1.); return L
def shot_reach(t, T=4.6):
    p = t / T; fl = 1 + .02 * np.sin(t * 9) + .012 * np.sin(t * 23); br = round(.5 + .5 * np.sin(t * 2.8)); dx, G = -40, 19; d = 5 * (p - .5)
    f = .42 * settle(p, .02, .15) + .58 * settle(p, .17, .34); J = mix(FB, FA, f); w = np.sin(t * 1.9); J = [(x + .8 * i * w * .5, y + (1.1 * np.sin(t * 2.4 - i * .7) - 7 * np.sin(np.pi * np.clip((p - .15 - .012 * i) / .17, 0, 1))) * (i > 0)) for i, (x, y) in enumerate(J)]
    F = Layer(); finger(F, J, FW); tx, ty = J[-1]; pu = 1 + .12 * np.sin(t * 3.1) + .05 * np.sin(t * 8.7); hot = lamp(tx - 6, ty, 105, 1., 1, 1) * pu
    fear = ease(p, .16, .30); idea = p > .66; sw = np.interp(p, [.44, .48, .515, .55, .59], [0, -1, 2, 1, 0]); hy = round(max(0, sw)) - (.68 < p)
    fol = ease(p, .06, .32); lid = 'shut' if .645 < p < .665 else 'half' if .637 < p < .675 else 'calm' if idea or p < .1 else 'wide'
    if not idea: eyes = (lid, round(10 * ease(p, .05, .14) - 1 * ease(p, .26, .34)), round(-1 + 3 * fol), round(1 - .2 * fear, 1))
    else: q = ease(p, .76, .81); eyes = (lid, round(-3 + 11 * q), round(3 - 6 * q), 1.)   # looks away, thinks, then up at it
    brows = 'calm' if p < .1 else 'uneasy' if p < .2 else 'terrified' if not idea else (round(8 * settle(p, .70, .80)), round(-1 * ease(p, .68, .72)))
    mouth = 'calm' if idea and p > .72 else 'press' if idea or .44 < p < .58 else 'uneasy'
    skin = R.skin_at(lay(mv, R.f_head, dx, G), 0, hy); a = (-7, *RC, RN); pool = lamp(120, 60, 300, .8 * fl); near = hot > .34 + .06 * BAYER; li = np.where(near, 1.24, 1)
    pr = [(lay(R.bg_woods, 11), d * .4, 0, .75), (lay(head, *a), round(-3 * p), 0, .62 + .2 * hot + lamp(RC[0] - 14, RC[1], 120, .5) * pu), (lay(burn), round(-3 * p), 0, 1), (lay(wall), d, 0, .40 + pool * .7 + .3 * hot)] + face(dx, G, hy, br, 1, eyes, brows, mouth, li)
    pr += [(lay(rimlight, dx, G), 0, br, np.clip(lamp(tx, ty, 130, 1.5) * pu, 0, 1) * (hot > .15)), (F, 0, 0, np.maximum(.80, .55 + .8 * hot))]
    img = warm(bloom(compose(pr), RC[0] - 12, RC[1], 90, (240, 100, 36), .20 * pu), hot, skin | R.skin_at(lay(mv, R.f_hat, dx, G), 0, hy) | R.skin_at(lay(mv, R.f_body, dx, G), 0, br)); img = bloom(img, tx, ty, 78, (246, 116, 44), .42 * pu); img = bloom(img, tx, ty, 16, (255, 220, 150), .5 * pu, 3); img = smoke(img, tx, ty, t)
    for b0 in (-.7, .5, 1.5, 2.4, 3.4, 4.6): img = R.mist(img, R.CX + dx + 46, 230 + G, t - b0, 1.2, a=.5, skip=skin | R.skin_at(F, 0, 0))
    return R.motes(sparks(img, tx, ty, t, 5), t)

# ---- shot: "Two."
TN = ((98, 262), (156, 262), (152, 300), (160, 336), (176, 356), (198, 352), (214, 366), (238, 372), (262, 402), (280, 414), (288, 520), (-34, 520), (-30, 452), (-12, 428), (8, 420), (22, 392), (48, 384), (58, 362), (84, 350), (94, 318)); PV = 112   # it tilts round a point in its neck
SNAG = ((46, 386, 112, 44, 6), (14, 420, 128, 36, 5), (196, 354, 66, 40, 6), (236, 374, 48, 40, 5), (72, 364, 96, 22, 3))   # dead twigs on its shoulders
HANG = [(320, 420), (262, 366), (206, 346), (146, 350), (92, 378)]
def snags():
    L = Layer(); [branch(L, x, y, a, n, w, 'near', x + 7, .34, 3) for x, y, a, n, w in SNAG]; return L
def beam():   # the shelter's roof beam above it, lit from below
    L = Layer(); plank(L, -PAD, -PAD, W + 2 * PAD, 34, 'wood', .50, 9); L.add(L.rect(-PAD, 4, W + 2 * PAD, 6), .12)
    for x in range(-10, W + PAD, 46): plank(L, x, -PAD, 12, 40, 'wood', .40, x + 40, vert=True)
    return L
def shot_two(t, T=1.9):
    p = t / T; b = ease(p, .12, .42); sway = 1.2 * np.sin(t * 1.6); tilt = 2 * round((-1.5 * ease(p, .42, .47) + 13.5 * settle(p, .46, .66)) / 2); fog = C.drift(t + 2, .1); dy = round(2 * p + sway)
    cx, cy = FC[0] + round(PV * np.sin(np.radians(tilt))), FC[1] + round(PV * (1 - np.cos(np.radians(tilt)))); a = (tilt, cx, cy, TN); pu = 1 + .05 * np.sin(t * 7); Z = Layer(); ember(Z, tilt, cx, cy, *ONE, 1.)
    if b > .02: ember(Z, tilt, cx, cy, *TWO, b)
    pw = .62 + .38 * b; dark = ease(p, .10, .45); glow = lamp(cx, cy + dy, 180, 1.05, .85, 1.1) * pw * pu; key = np.maximum(.96 - .32 * dark + lamp(cx - 30, cy - 30, 230, .22) * (1 - dark), .10 + glow); hot = lamp(cx, cy + 20, 300, 1.35, .8, 1.2) * pw * pu
    E = lay(edges, *a).copy(); E.m[E.s * hot.max() < .12] = 0; amb = 1 - .45 * dark
    F = Layer(); c = ease(p, .50, .72); J = mix(HANG, [(330, 424), (276, 366), (222, 340), (166, 346), (124, 384)], c); J = [(x, y + 1.3 * np.sin(t * 2.2 - i * .7) * (i > 0)) for i, (x, y) in enumerate(J)]; finger(F, J, FW); tx, ty = J[-1]
    pr = [(once('of', C.fogwall, 125, 150, 330, .75, 34), 0, 0, fog * amb), (once('t1', C.trees_layer, 1), 0, 0, amb), (lay(snags), 0, dy, amb), (lay(head, *a), 0, dy, key), (E, 0, dy, np.clip(hot, 0, 1)), (Z, 0, dy, 1), (lay(beam), 0, 0, .55 + .35 * hot), (F, 0, 0, np.maximum(.72 * amb, .30 + .8 * hot))]
    img = bloom(compose(pr), cx, cy + dy, 125, (240, 100, 36), (.20 + .16 * b) * pu); img = bloom(img, tx, ty, 40, (246, 116, 44), .4); return sparks(smoke(img, tx, ty, t), cx + 8, cy + dy, t, 8)

if __name__ == '__main__':
    import time; out = '/tmp/claude-0/s/087405508710/scratchpad/p2/counter_close'; os.makedirs(out, exist_ok=True)
    for fn, T in ((shot_behind, 4.3), (shot_reach, 4.6), (shot_two, 1.9)):
        n = fn.__name__
        if sys.argv[1:] and n not in sys.argv[1:]: continue
        a = time.time(); ims = [fn(min(i * T / 11, T - 1 / 30), T) for i in range(12)]; b = time.time(); ims2 = [fn(min(i * T / 11, T - 1 / 30), T) for i in range(12)]; f = (time.time() - b) / 12
        print(n, 'build %.1f s, frame %.3f s' % (b - a - 12 * f, f)); assert f < .15
        for x, y in zip(ims, ims2): assert x.shape == (H, W, 3) and x.dtype == np.uint8 and (x == y).all()
        for q in (.7, 1.4): fn(T * q * .6, T * q)
        for i, t in enumerate((0, T / 2, T - 1 / 30)): save(fn(t, T), f'{out}/{n}_{i}.png', 3)
        Image.fromarray(np.vstack([np.hstack(ims[:6]), np.hstack(ims[6:])])).save(f'{out}/{n}_strip.png')
