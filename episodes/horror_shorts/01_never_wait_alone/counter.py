# The Counter (the thing in the trees) and its four shots: hook, trees, counting, one.
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d, os.path.join(_d, '..')]
import numpy as np
from engine.px import *

# ---- helpers
def ease(x, a=0., b=1.): x = np.clip((x - a) / (b - a), 0, 1); return float(x * x * (3 - 2 * x))
def settle(x, a, b):   # small wind-up, move, overshoot, rest
    u = float(np.clip((x - a) / (b - a), 0, 1)); return ease(u, .1, .85) - .05 * np.sin(np.clip(u / .2, 0, 1) * np.pi) + .04 * np.sin(np.clip((u - .72) / .28, 0, 1) * np.pi)
def mix(a, b, f): return [(p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f) for p, q in zip(a, b)]
def chain(x, y, segs):   # [(length, angle)] -> joints; angle 90 = up
    o = [(x, y)]
    for n, a in segs: x += n * np.cos(np.radians(a)); y -= n * np.sin(np.radians(a)); o.append((x, y))
    return o
def limbs(L, items):   # one mask from many tapered, knuckled limbs: [(points, widths)]
    def draw(d):
        for pts, ws in items:
            for i, ((x0, y0), (x1, y1)) in enumerate(zip(pts, pts[1:])):
                a, b = ws[i] / 2, ws[i + 1] / 2; n = max(1e-3, np.hypot(x1 - x0, y1 - y0)); nx, ny = -(y1 - y0) / n, (x1 - x0) / n
                d.polygon([(round(X + PAD), round(Y + PAD)) for X, Y in ((x0 + nx * a, y0 + ny * a), (x1 + nx * b * .8, y1 + ny * b * .8), (x1 - nx * b * .8, y1 - ny * b * .8), (x0 - nx * a, y0 - ny * a))], fill=255)
                d.line([(round(x0 + PAD), round(y0 + PAD)), (round(x1 + PAD), round(y1 + PAD))], fill=255, width=max(1, round(min(a, b) * 1.6)))
                if i and a >= 1.5: r = a * 1.12; d.ellipse([round(x0 - r + PAD), round(y0 - r + PAD), round(x0 + r + PAD), round(y0 + r + PAD)], fill=255)
    return L.mask(draw)
_tex = {}
def grain(L):
    if L.m.shape not in _tex: _tex[L.m.shape] = streaks(L.m.shape, 77, 4, 17, axis=0, keep=.4)
    return _tex[L.m.shape]
def bark(L, k, base=.45, side=-1, rim=.62):   # bark-black skin with a cold 1 px edge so it never becomes a flat blob
    L.put(k, 'void', np.clip(base + .26 * grain(L), 0, 1)); e = k & ~sh(k, -side, 1); L.put(e, 'near', rim); L.put(k & ~sh(k, side, 0), 'void', .1)
def smooth(P, n=2):   # corner cutting, for outlines drawn big
    for _ in range(n): P = [(a[0] * q + b[0] * (1 - q), a[1] * q + b[1] * (1 - q)) for a, b in zip(P, P[1:] + P[:1]) for q in (.75, .25)]
    return P
FACE = smooth([(0, -1), (.42, -.97), (.78, -.76), (.97, -.34), (.92, .15), (.68, .6), (.32, .92), (.02, 1), (-.33, .9), (-.64, .62), (-.9, .18), (-.99, -.3), (-.8, -.74), (-.4, -.98)])
TALLY = [[(-.50, -.40), (-.47, 0), (-.51, .37)], [(-.19, -.46), (-.21, .02), (-.17, .40)], [(.11, -.42), (.14, .0), (.12, .36)], [(.43, -.45), (.41, .05), (.45, .33)], [(-.74, .24), (0, -.02), (.73, -.27)]]
OLD = [[(x + a * .36, y + b * .34) for a, b in st] for x, y in ((-.47, -.36), (.46, -.42), (-.50, .24), (.46, .16)) for st in TALLY]   # earlier counts: four dull groups round an empty middle
CROWN = [([(-.45, -.8), (-.85, -1.35), (-.75, -1.75), (-1.1, -2.2)], 0), ([(-.05, -.9), (-.12, -1.5), (.1, -1.95), (.02, -2.5)], 0), ([(.45, -.85), (.7, -1.3), (1.15, -1.55), (1.25, -2.1)], 0), ([(.7, -1.3), (.62, -1.7), (.8, -2.0)], 1), ([(-.12, -1.5), (-.4, -1.85), (-.42, -2.15)], 1)]   # its antlers of dead twigs
def tf(pts, cx, cy, hw, hh, rot=0):
    c, s = np.cos(np.radians(rot)), np.sin(np.radians(rot)); return [(cx + x * hw * c - y * hh * s, cy + x * hw * s + y * hh * c) for x, y in pts]
def plate(L, cx, cy, hw, hh, rot=0, light=1., ember=0., side=-1):   # the blank face with its old scratched counts; ember 0..1 = a faint glow breathing in them
    k = L.poly(tf(FACE, cx, cy, hw, hh, rot)); u, v = (L.xx - cx) / hw, (L.yy - cy) / hh
    L.put(k, 'pale', np.clip((.80 + side * u * .13 - .10 * v - .16 * (u * u + v * v)) * light, .05, 1)); L.rim(k, side, -1, .10, -.22)
    q = np.zeros(L.m.shape, bool)
    for p in OLD: q |= L.line(tf(p, cx, cy, hw, hh, rot), 1)
    q &= k; L.put(q, 'pale', .30)
    if ember > 0: L.put(q & (grain(L) >= 0), 'eye', .14 + .2 * ember, .2 * ember)
def hand(L, x, y, ang, ln, spread=50, curl=(0,) * 5, w=5, n=5):   # long branch fingers; ang = where it points, curl per finger in degrees per joint
    out = []
    for i in range(n):
        f = i / (n - 1) - .5; a = ang + f * spread; q = ln * (1 - .5 * abs(f - .06) ** 1.3 - (.22 if i == n - 1 else 0)); c = curl[i]
        out.append((chain(x + f * w * 1.5 * np.sin(np.radians(ang)), y + f * w * 1.5 * np.cos(np.radians(ang)), [(q * .42, a), (q * .33, a - f * 16 + c), (q * .30, a - f * 30 + c * 2.1)]), (w * .62, w * .60, w * .46, 1)))
    return out
@cached
def fogwall(cx, cy, r, top, seed):   # glowing mist, brightest at the gap where the thing will stand
    L = Layer(); q = np.clip(1 - np.hypot((L.xx - cx) / .75, L.yy - cy) / r, 0, 1); L.put(L.m == 0, 'fog1', np.clip(.16 + (top - .16) * q ** .8 + .07 * blobs(L.m.shape, seed, 40, 3), 0, 1)); return L
_c = {}
def once(key, fn, *a):
    if key not in _c: _c[key] = fn(*a)
    return _c[key]
def drift(t, amp=.12):   # slow bands of fog moving through the light
    n = once('drift', lambda: blobs((H, W * 2), 9, 50, 2)); x = int(t * 9) % W; return 1 + amp * n[:, x:x + W]
def mistband(L, y0, y1, mat, shade, seed):   # fog bank: ordered dither, thicker as it goes down
    b = np.tile(BAYER[:4, :4], (L.m.shape[0] // 4 + 1, L.m.shape[1] // 4 + 1))[:L.m.shape[0], :L.m.shape[1]]
    L.put(np.clip((L.yy - y0) / (y1 - y0), 0, 1.01) + .22 * blobs(L.m.shape, seed, 30, 2) * (L.yy > y0 - 10) > b, mat, shade)

# ---- shot 1: the rule board
GLYPH = {'N': [[(0, 1), (.03, 0), (.95, 1), (1, 0)]], 'E': [[(1, .02), (0, 0), (.03, 1), (1, .97)], [(0, .5), (.8, .47)]], 'V': [[(0, 0), (.5, 1), (1, 0)]],
 'R': [[(0, 1), (.02, .02), (.7, 0), (.98, .22), (.72, .5), (.04, .54)], [(.45, .54), (1, 1)]], 'W': [[(0, 0), (.24, 1), (.5, .3), (.75, 1), (1, 0)]], 'A': [[(0, 1), (.5, 0), (1, 1)], [(.2, .68), (.8, .65)]],
 'I': [[(.5, 0), (.5, 1)]], 'T': [[(0, .02), (1, 0)], [(.5, 0), (.48, 1)]], 'L': [[(0, 0), (.02, 1), (1, .97)]], 'O': [[(.5 + .5 * np.sin(a), .5 - .5 * np.cos(a)) for a in np.linspace(0, 6.4, 15)]]}
BX, BY, BW, BH = 6, 70, 168, 220   # the board
@cached
def hook_wall():
    L = Layer()
    for j, y in enumerate(range(-24, 510, 37)): plank(L, -PAD, y, 206, 36, 'wood2', .60 - .06 * (j % 3), 300 + j); L.put(L.rect(-PAD, y + 36, 206, 1), 'void', .2)
    L.add(L.rect(BX - 2, BY + 5, BW + 8, BH + 5), -.26)                                     # its shadow on the wall
    k = L.poly([(BX + 2, BY), (BX + BW - 3, BY + 2), (BX + BW, BY + 5), (BX + BW - 1, BY + BH - 12), (BX + BW - 9, BY + BH - 1), (BX + 3, BY + BH), (BX, BY + BH - 4), (BX + 1, BY + 3)])
    n = blobs(L.m.shape, 12, 34, 3); g = streaks(L.m.shape, 13, 5, 20, axis=0, keep=.7); L.put(k, 'paper', np.clip(.70 + .05 * n + .03 * g, 0, 1))
    ed = np.minimum(np.minimum(L.xx - BX, BX + BW - L.xx), np.minimum(L.yy - BY, BY + BH - L.yy)); L.add(k & (ed < 5), -.10); L.add(k & (ed < 2), -.12)
    # paint
    r = np.random.default_rng(6); ink = np.zeros(L.m.shape, bool); hh = 52
    for word, x0, y0, w, gap in (('NEVER', 18, 85, 19, 12), ('WAIT', 20, 153, 21, 12), ('ALONE', 18, 221, 20, 11)):
        for ch in word:
            dy, dw = r.integers(-2, 3), {'W': 8, 'N': 3}.get(ch, 0); ww = w + dw if ch != 'I' else 8
            for st in GLYPH[ch]:
                P = [(x0 + a * ww + r.normal(0, .5), y0 + dy + b * hh + r.normal(0, .7)) for a, b in st]
                def brush(d):
                    for (ax, ay), (bx, by) in zip(P, P[1:]):
                        m = int(np.hypot(bx - ax, by - ay)) + 1; q0, q1 = r.uniform(3.0, 3.8, 2)
                        for i in range(m + 1):
                            f = i / m; q = q0 + (q1 - q0) * f; X, Y = ax + (bx - ax) * f + PAD, ay + (by - ay) * f + PAD; d.polygon([(X - q, Y + q * .5), (X - q * .3, Y - q), (X + q, Y - q * .5), (X + q * .3, Y + q)], fill=255)
                ink |= L.mask(brush)
            if r.random() < .28:                                                            # a run of paint
                X = x0 + r.choice([0, ww]); n0 = int(r.integers(5, 9)); ink |= L.rect(X, y0 + hh, 2, n0 - 3) | L.rect(X, y0 + hh, 1, n0) | L.ell(X + .5, y0 + hh + n0 - 3, 1.6, 2)
            x0 += ww + gap
    fl = blobs(L.m.shape, 19, 11, 3); ink &= (fl > -.80)                                      # flaked paint
    L.put(ink & k, 'red', np.clip(.56 + .06 * n + .08 * g, 0, 1)); L.rim(ink & k, -1, -1, .09, -.16); L.add(sh(ink, 1, 1) & ~ink & k, -.10)
    # peeling: rust islands with a lifted light lip
    pe = blobs(L.m.shape, 44, 20, 3) - np.clip(ed, 0, 30) * .035 - (L.rect(BX + 118, BY + 68, 60, 84)); q = k & (pe > .22); L.put(q, 'wood', np.clip(.50 + .12 * n + .1 * g, 0, 1)); L.rim(q, 1, 1, .16, -.2); L.add(k & sh(q, 1, 1) & ~q, .12); L.add(k & sh(q, -1, -1) & ~q, -.16)
    for x, y in ((BX + 8, BY + 8), (BX + BW - 9, BY + 9), (BX + 8, BY + BH - 9), (BX + BW - 16, BY + BH - 10)):   # nails and rust runs
        for i in range(26): L.add(L.rect(x - 1 + (i > 12), y + i, 3 - (i > 12) - (i > 20), 1) & k, -.22 + .007 * i)
        z = L.ell(x, y, 3.4, 3.4); L.put(z, 'metal', .55); L.rim(z, 1, -1, .3, -.3)
    c = L.line([(BX + 84, BY), (BX + 80, BY + 7), (BX + 85, BY + 13)], 1) | L.line([(BX, BY + 141), (BX + 9, BY + 138), (BX + 17, BY + 143), (BX + 23, BY + 141)], 1); L.add(c & k, -.35)
    # torn timetable low on the wall
    z = L.poly([(22, 352), (104, 349), (106, 440), (92, 452), (74, 444), (24, 451)]); L.add(sh(z, 2, 3), -.2); L.put(z, 'paper', .56); L.rim(z, 1, -1, .12, -.2); L.text(32, 356, 'NIGHT BUS', 'paper', .2, 8); L.text(32, 372, '13', 'red', .4, 16)
    for y in range(394, 440, 7): L.put(L.rect(32, y, 28, 1), 'paper', .3); L.put(L.rect(68, y, 22, 1), 'paper', .3)
    plank(L, 175, -PAD, 15, H + 2 * PAD, 'wood', .56, 5, vert=True); L.put(L.rect(190, -PAD, 1, H + 2 * PAD), 'void', .1); return L
@cached
def hook_woods():
    L = Layer()
    for x, w, s in ((196, 5, 1), (246, 8, 2), (262, 6, 3)): trunk(L, x, -PAD, 420, w, 'fog2', s, .42, -1, 3)
    for x, h, w in ((200, 120, 34), (240, 150, 40), (268, 170, 44)): conifer(L, x, 430, h, w, 'fog2', x, .34)
    for x, y, a in ((246, 100, 150), (262, 60, 160), (246, 40, 30)): branch(L, x, y, a, 26, 2, 'fog2', x + y, .32, 3)
    L.put(L.yy > 420, 'fog3', .2); foliage(L, [(x, y - x % 7, 18, 24) for y in (408, 440, 474) for x in range(192, 300, 12)], 'fog3', 5, base=.30, amp=.25); return L
def hook_front():
    L = Layer(); foliage(L, [(268, 4, 30, 26), (240, -10, 34, 18), (276, 40, 18, 22)], 'leaf', 13, base=.26, amp=.28); return L
def hook_thing():   # a dead snag beside the shelter... until the eyes open
    L = Layer(); k = limbs(L, [([(219, 150), (218, 176), (217, 204), (219, 232), (217, 330), (215, 520)], (12, 25, 21, 14, 24, 34))])
    k |= limbs(L, [([(x, y), (x + a, y - b), (x + a * 1.2, y - b * 2), (x + a * 2.1, y - b * 2.8)], (4, 3, 2, 1)) for x, y, a, b in ((215, 154, -5, 13), (221, 152, 3, 17), (225, 160, 9, 9), (221, 252, 10, 12), (213, 272, -8, 15))])
    bark(L, k, .5, -1, .5); return L
def hook_lamp():
    L = Layer(); L.put(L.rect(151, -PAD, 2, 46), 'void', .5); L.put(L.rect(149, 18, 6, 6), 'metal', .4)
    k = L.poly([(147, 23), (157, 23), (161, 28), (176, 40), (177, 43), (127, 43), (128, 40), (143, 28)]); L.put(k, 'metal', np.clip(.50 - .012 * (L.xx - 152) + .05 * blobs(L.m.shape, 3, 9), 0, 1)); L.rim(k, -1, -1, .2, -.2); L.put(L.rect(128, 42, 49, 2), 'glow', .55, .5)
    k = L.ell(152, 45, 8, 9) & (L.yy >= 44); L.put(k, 'glow', .97, .97); return outline(L)
MOTH = [["w.....w", "ww...ww", "www.www", ".wwbww.", "..wbw..", "...b..."], [".......", "w..b..w", "wwwbwww", ".wwbww.", "...b...", "......."], ["...b...", "..wbw..", ".wwbww.", "ww.b.ww", "w.....w", "......."]]
def moth(L, x, y, f):
    for j, row in enumerate(MOTH[(0, 1, 2, 1)[f % 4]]):
        for i, c in enumerate(row):
            if c != '.': L.put(L.rect(round(x) + i - 3, round(y) + j - 3, 1, 1), 'paper' if c == 'w' else 'wood', .85 if c == 'w' else .4, .8 if c == 'w' else .4)
def shot_hook(t, T=4.17):
    p = t / T; sw = 7 * np.cos(2 * np.pi * t / 3.4) * (1 - .3 * p); cx = 152 + sw; fl = 1 + .02 * np.sin(t * 9) + .015 * np.sin(t * 23)
    li = .24 + lamp(cx - sw * 3.2, 118, 250, 1.35 * fl, 1, 1.05); fog = drift(t); warm = lamp(cx, 60, 150, .25)
    A = Layer(); drag = ease(p, .70, .86); reach = settle(p, .60, .70) - ease(p, .88, .95); op = ease(p, .80, .87)
    claws = [(147 + (3, 0, 2, 7)[i], 147 + i * 15) for i in range(4)]; end = 35
    for i, (x, y) in enumerate(claws):   # four fresh grooves, cut toward the edge by a hand hooked round the post
        if drag > .03:
            q = limbs(A, [([(x, y), (x + (end - i * 2) * drag, y + 14 * drag)], (1, 1 + 6 * drag))]) & (A.xx < BX + BW - 1); A.put((sh(q, 0, 1) | sh(q, 1, 1)) & (A.xx < BX + BW - 1), 'white', .85); A.put(q, 'wood', .26)
    if reach > .02:
        it = []
        for i, (x, y) in enumerate(claws):
            x += (end - 12) * drag + 52 * (1 - reach); y += 11 * drag; it.append(([(210, 172 + i * 8 + 11 * drag), (max(x + 38, 186), y + 1), (x + 17, y - 6), (x, y)], (7, 8, 7, 1)))
        bark(A, limbs(A, it) & (A.xx < 190), .5, -1, .95)   # it reaches from behind the post
    M = Layer(); a = t * 2.1 + 2.4; moth(M, cx - 24 + 34 * np.cos(a) + 7 * np.sin(a * 2.7), 58 + 11 * np.sin(a * 1.6) + 4 * np.sin(a * 4.1), int(t * 15)); push = round(-3 * p)
    pr = [(once('hf', fogwall, 222, 190, 270, .84, 4), 0, 0, fog), (once('hw', hook_woods), push, 0, fog), (once('ht', hook_thing), round(push * .5), 0, 1), (once('hb', hook_wall), 0, 0, li), (A, 0, 0, li), (once('hfr', hook_front), round(-6 * p), 0, .9 + warm), (once('hl', hook_lamp), round(sw), 0, 1), (M, 0, 0, 1)]
    if op > .02:
        E = Layer(); ex = round(push * .5)
        for x in (211, 223): h = 1 + 5.6 * op; k = E.ell(x + ex, 180, 2.6, h); E.put(k, 'eye', .60, .60); E.put(E.ell(x + ex, 180, 1.2, h * .62), 'eye', .9, .9)
        pr.insert(3, (E, 0, 0, 1))
    img = bloom(compose(pr), cx, 48, 92, a=.30 * fl); img = bloom(img, cx, 48, 24, (255, 240, 190), .6 * fl, 3)
    return bloom(img, 217 + round(push * .5), 180, 26, (240, 110, 40), .40 * op) if op > .02 else img

# ---- shot 2: between the trunks
@cached
def trees_layer(i):
    L = Layer(); r = np.random.default_rng(60 + i)
    if i == 0:
        for x in (-6, 22, 48, 84, 176, 203, 228, 252, 280): trunk(L, x, -PAD, 400, int(r.integers(5, 10)), 'fog1', x + 99, .34, -1, r.integers(-5, 5))
        for x in (6, 66, 196, 246): conifer(L, x, 390, int(r.integers(110, 190)), 44, 'fog1', x, .28)
    if i == 1:
        for x, w in ((38, 15), (76, 11), (214, 17), (262, 13)): trunk(L, x, -PAD, 420, w, 'fog2', x, .30, -1, r.integers(-8, 8))
        for x, y, a in ((76, 60, 38), (214, 90, 205), (214, 40, 150), (38, 150, 25), (38, 80, 150), (262, 150, 160)): branch(L, x, y, a, 34, 3, 'fog2', x + y, .24, 3)
        foliage(L, [(x, y - r.integers(0, 14), 22, 20) for y in (412, 446, 482) for x in range(-20, 300, 15)], 'fog2', 8, base=.25, amp=.25)
    if i in (2, 3):
        x, w, l = ((18, 44, 1), (252, 48, -1))[i - 2]; trunk(L, x, -PAD, H + PAD, w, 'near', 30 + i, .50, l, 6 * l); branch(L, x + 14 * l, 84, 90 - 58 * l, 46, 5, 'near', 5 + i, .32, 4); branch(L, x + 14 * l, 380, 90 - 50 * l, 30, 4, 'near', 9 + i, .32, 3)
        foliage(L, [(x - 6 * l, -4, 46, 26), (x + 30 * l, -14, 40, 18)], 'leaf', 13 + i, base=.24, amp=.26); foliage(L, [(x, 474, 60, 22)], 'near', 33 + i, base=.36, amp=.3)
    return L
def shot_trees(t, T=1.6):
    p = t / T; e = p * .8 + .2 * ease(p); fog = drift(t + 3, .10); L = Layer()
    f1 = settle(p, .30, .84); f2 = settle(p, .34, .89); f3 = settle(p, .38, .94); sway = 1.2 * np.sin(t * 1.3)
    body = [([(166, -30), (163, 60), (167, 160), (163, 260), (170, 520)], (24, 21, 17, 20, 34))]
    tw = [([(160, 40), (178, 20), (184, 2), (198, -14)], (5, 4, 3, 1)), ([(170, 118), (184, 100), (188, 82), (201, 72)], (4, 3, 2, 1)), ([(168, 250), (182, 238), (187, 222)], (3, 2, 1))]
    bark(L, limbs(L, body + tw), .5, -1, .6)
    w = (118 + sway, 166 - 2 * f1); q = 5 + 4.5 * f1; arm = [([(160, 34), (138, 60), (106, 98), (112, 134), w], (15, 11, 12, 8, 8)), ([w, (w[0], w[1] + 10), (w[0], w[1] + 21)], (8, 2 * q + 1, 2 * q + 2)), ([(106, 102), (92, 94), (86, 80), (74, 74)], (5, 3, 2, 1))]
    fan = [(-9, -56, 58, 14, f3), (-7, -16, 88, 1, f2), (-2, -4, 104, 0, f1), (3, 8, 98, 0, f2), (8, 20, 76, 2, f3)]; it = []   # closed: a broken branch end; open: a hand
    for dx, a, n, k0, f in fan: n *= (1 if dx == -2 else .62 + .38 * f); a = 270 + a * (.1 + .9 * f) + dx * .5 * (1 - f); b = (1 if dx > -1 else -1) * 5 * f; it.append((chain(w[0] + dx * (.35 + .65 * f), w[1] + 21 - k0, [(n * .40, a), (n * .33, a - b), (n * .31, a - b * 2.2)]), (7, 6.5, 5.5, 1)))
    bark(L, limbs(L, arm + it), .5, -1, .7)
    pr = [(once('tf', fogwall, 118, 212, 290, 1., 14), 0, 0, fog), (once('t0', trees_layer, 0), 0, 0, fog), (once('t1', trees_layer, 1), round(-3 * e), 0, 1), (L, round(2 * e), 0, 1), (once('t2', trees_layer, 2), round(4 - 18 * e), round(5 * e), 1), (once('t3', trees_layer, 3), round(-4 + 18 * e), round(5 * e), 1)]
    return compose(pr)

# ---- shot 3: it unfolds and counts
def figure(L, J, ember=0., face=(16, 25), tilt=0, grip=0., part='body'):
    """J: hip chest neck head | shL elL wrL | shR elR wrR | kneeL footL kneeR footR"""
    hip, chest, neck, head, sl, el, wl, sr, er, wr, kl, fl, kr, fr = J
    if part == 'hand':   # the hand laid round the trunk, drawn over it
        if grip > .03: bark(L, limbs(L, [([(wr[0], wr[1] - 5 + i * 6), (wr[0] + 12 * grip, wr[1] - 11 + i * 7), (wr[0] + 24 * grip, wr[1] - 6 + i * 9), (wr[0] + (31 - 3 * abs(i - 1)) * grip, wr[1] + 5 + i * 10)], (4, 5, 4, 1)) for i in range(4)]), .5, -1, .9)
        return
    bark(L, limbs(L, [([hip, kl, fl], (10, 9, 6)), ([hip, kr, fr], (10, 9, 6)), ([sr, er, wr], (8, 8, 6)), ([er, (er[0] + 6, er[1] - 9), (er[0] + 5, er[1] - 18)], (4, 2, 1))] + [([(k[0], k[1] + dy), (k[0] + 6 * d, k[1] + dy - 7), (k[0] + 8 * d, k[1] + dy - 15)], (4, 2, 1)) for k, d, dy in ((kl, -1, 0), (kr, 1, 3), (kl, -1, 40))]), .4)
    (hx, hy), (cx, cy), (nx, ny) = hip, chest, neck; m = lambda f, o: (hx + (cx - hx) * f + o, hy + (cy - hy) * f)   # torso: a hunched trunk split down the middle
    it = [([sl, (nx - 13, ny - 1), (nx + 1, ny - 7), (nx + 14, ny - 2), sr], (10, 17, 19, 17, 10)), ([sl, (cx - 5, cy + 6), sr], (12, 24, 12)), ([neck, head], (13, 10)), ([(nx, ny - 2), (cx, cy + 6)], (46 if hy - ny > 140 else 32, 34))]
    it += [([m(1.05, -7), m(.75, -9), m(.45, -4), m(.2, -3), hip], (17, 11, 9, 9, 12)), ([m(1.05, 8), m(.8, 9), m(.5, 7), m(.24, 3), hip], (16, 12, 8, 9, 12)), ([m(.62, -6), m(.52, 6)], (3, 3))]
    for f, o, dx, dy, w in ((.93, 13, 13, -15, 6), (.70, -12, -13, -10, 5), (.52, 9, 11, -14, 5), (.34, -6, -9, -13, 4), (.80, 13, 8, 5, 4)): (x, y) = m(f, o * .7); it.append(([(x, y), (x + dx * .6, y + dy * .45), (x + dx, y + dy)], (w + 1, w - 1, 1 if f != .93 else 3)))
    for s0, d in ((sl, -1), (sr, 1)): it += [([(s0[0] - 2 * d, s0[1] + 3), (s0[0] + 3 * d, s0[1] - 12), (s0[0] + d, s0[1] - 22), (s0[0] + 8 * d, s0[1] - 34)], (8, 5, 3, 1)), ([(s0[0] + 3 * d, s0[1] - 12), (s0[0] + 10 * d, s0[1] - 17), (s0[0] + 13 * d, s0[1] - 25)], (3, 2, 1))]
    k = limbs(L, it); bark(L, k, .5)
    for o, a, b in ((-12, .98, .62), (-3, 1.12, .84), (5, 1.14, .9), (12, 1., .66), (-3, .4, .1), (4, .36, .12)): L.put(L.line([m(a, o), m((a + b) / 2, o * .9 + 1), m(b, o * .7)], 1) & k, 'near', .42)   # bark ridges
    a = np.degrees(np.arctan2(-(wl[1] - el[1]), wl[0] - el[0])); bark(L, limbs(L, [([sl, el, wl], (9, 8, 6)), ([el, (el[0] - 8, el[1] - 7), (el[0] - 12, el[1] - 16)], (4, 2, 1))] + hand(L, wl[0], wl[1], a - 4, 46, 46, (0, -5, -4, 3, 8), 5)), .5)
    bark(L, limbs(L, [(tf(p, *head, *face, tilt), ((5, 3, 2, 1), (2, 2, 1))[k0]) for p, k0 in CROWN]), .5)
    bark(L, L.poly(tf(FACE, head[0], head[1] - 1, face[0] + 3, face[1] + 4, tilt)), .5); plate(L, *head, *face, tilt, .92, ember)
J_HID = [(186, 300), (190, 250), (188, 232), (188, 214), (186, 246), (190, 280), (188, 300), (190, 246), (178, 226), (164, 216), (184, 330), (182, 360), (190, 330), (190, 360)]
J_PEEK = [(182, 300), (180, 246), (172, 226), (155, 206), (172, 240), (170, 276), (178, 262), (186, 242), (172, 212), (162, 202), (182, 330), (180, 360), (190, 330), (190, 360)]
J_FULL = [(130, 256), (127, 156), (124, 131), (121, 103), (104, 144), (80, 196), (86, 246), (147, 143), (158, 106), (161, 158), (114, 304), (120, 352), (140, 302), (136, 352)]
@cached
def count_layer(i):
    L = Layer(); r = np.random.default_rng(80 + i)
    if i == 0:
        for x in (-10, 14, 42, 66, 92, 164, 206, 232, 258, 284): trunk(L, x, -PAD, 345, int(r.integers(5, 10)), 'fog1', x + 50, .34, -1, r.integers(-5, 5))
        for x in (0, 54, 204, 244): conifer(L, x, 338, int(r.integers(120, 210)), 46, 'fog1', x, .28)
    if i == 1:
        for x, w in ((20, 16), (54, 11), (222, 15), (256, 18)): trunk(L, x, -PAD, 350, w, 'fog2', x, .30, -1, r.integers(-8, 8))
        for x, y, a in ((54, 70, 40), (54, 150, 160), (20, 110, 28), (222, 70, 30), (222, 130, 150), (256, 60, 150)): branch(L, x, y, a, 32, 3, 'fog2', x + y, .24, 3)
    if i == 2:
        trunk(L, 179, -PAD, 352, 32, 'fog3', 7, .46, -1, 5); branch(L, 192, 74, 40, 40, 5, 'fog3', 4, .26, 4); branch(L, 192, 236, 20, 20, 3, 'fog3', 8, .26, 2)
    if i == 3:   # fog bank, verge and wet road: the caption band stays empty
        mistband(L, 244, 292, 'fog1', .30, 3); mistband(L, 272, 316, 'fog2', .46, 6); L.put(L.yy > 344, 'road', np.clip(.42 + .07 * streaks(L.m.shape, 50, 5, 20), 0, 1)); tufts(L, -PAD, W + PAD, 347, 'fog3', 4, 3, 8, .4, 3)
    if i == 4:
        foliage(L, [(6, -4, 48, 28), (52, -14, 40, 18), (262, -6, 46, 30), (214, -16, 40, 16), (276, 36, 20, 26), (-6, 40, 18, 24)], 'leaf', 21, base=.26, amp=.3); return L
    return L
@cached
def wren_back():   # Wren on their feet, back to us, arms stiff at the sides (they got up for the bus)
    L = Layer(); x = 50; g = streaks(L.m.shape, 3, 4, 12, 0)
    for d in (-1, 1): k = L.poly([(x + d, 400), (x + d * 17, 400), (x + d * 15, 500), (x + d * 3, 500)]); L.put(k, 'jean', .5); L.rim(k, 1, -1, .16, -.2)
    k = L.poly([(x - 12, 351), (x + 12, 351), (x + 21, 357), (x + 22, 374), (x + 20, 390), (x + 23, 412), (x - 23, 412), (x - 20, 390), (x - 22, 374), (x - 21, 357)]); L.put(k, 'red', np.clip(.56 + .008 * (L.xx - x) + .05 * g, 0, 1)); L.rim(k, 1, -1, .2, -.22)
    for a in ([(x, 378), (x + 1, 412)], [(x - 13, 372), (x - 11, 385)], [(x + 12, 370), (x + 10, 384)], [(x - 9, 393), (x - 12, 408)], [(x + 8, 394), (x + 12, 406)]): L.add(L.line(a, 1), -.18)
    k = L.rect(x - 20, 388, 41, 3); L.add(k, -.16); L.add(L.rect(x - 20, 391, 41, 1), .14)                       # waist cord
    for d in (-1, 1):
        k = L.poly([(x + d * 17, 354), (x + d * 25, 359), (x + d * 29, 376), (x + d * 29, 393), (x + d * 20, 393), (x + d * 20, 376)]); L.put(k, 'red', np.clip((.62 if d > 0 else .46) + .05 * g, 0, 1)); L.rim(k, 1, -1, .2, -.28)
        for y in (371, 380): L.add(L.line([(x + d * 21, y), (x + d * 27, y + 3)], 1), -.16)
        k = L.rect(x + d * 25 - 5, 390, 10, 4); L.put(k, 'red', .36 if d < 0 else .48); k = L.ell(x + d * 24, 398, 4, 5); L.put(k, 'skin', .56 + .06 * d); L.rim(k, 1, -1, .14, -.24)
        for q in (-1, 1): L.add(L.rect(x + d * 24 + q, 399, 1, 4), -.16)                                           # fists
    k = L.poly([(x - 17, 355), (x + 17, 355), (x + 13, 370), (x + 4, 378), (x - 4, 378), (x - 13, 370)]); L.put(k, 'red', np.clip(.60 + .008 * (L.xx - x), 0, 1)); L.rim(k, 1, 1, .12, -.24); L.add(L.line([(x, 362), (x, 377)], 1), -.16)   # hood hanging down
    for i in range(-19, 20):                                                                                        # its fur edge, seen from outside: a thin rim
        y = round(356 - 5 * (i / 19) ** 2); L.put(L.rect(x + i, y, 1, 3 + (i // 2) % 2), 'white', float(np.clip(.66 + .008 * i, 0, 1)))
    for i in range(-13, 14): L.put(L.rect(x + i, 343 + (i * i) // 70, 1, 12), 'white' if (i + 16) // 5 % 2 else 'jean', .66 + .01 * i)   # striped scarf
    L.add(L.rect(x - 14, 344, 29, 4), -.2); k = L.poly([(x + 3, 352), (x + 11, 352), (x + 12, 381), (x + 4, 381)]); L.put(k, 'white', .68); L.put(k & (((L.yy - 352) // 5) % 2 == 1), 'jean', .66); L.rim(k, 1, 0, .14, -.2)   # its end hangs down the back
    for i in range(4, 12, 2): L.put(L.rect(x + i, 382, 1, 3), 'white', .6)
    for d in (-1, 1): k = L.ell(x + d * 17, 348, 4, 6); L.put(k, 'metal', .60 + .08 * d); L.rim(k, 1, -1, .24, -.25)   # headphones round the neck
    k = L.poly([(x - 14, 322), (x + 14, 322), (x + 16, 332), (x + 14, 341), (x + 9, 345), (x + 1, 347), (x - 8, 345), (x - 14, 341), (x - 16, 332)]) | L.line([(x + 14, 338), (x + 17, 343)], 1) | L.line([(x - 14, 338), (x - 17, 342)], 1)
    L.put(k, 'coat', np.clip(.56 + .014 * (L.xx - x) + .14 * g, 0, 1)); L.rim(k, 1, 0, .24, -.2)
    for a in ([(x - 7, 328), (x - 9, 341)], [(x, 328), (x - 1, 344)], [(x + 6, 328), (x + 8, 342)]): L.add(L.line(a, 1), .2)   # hair down to the nape
    k = L.ell(x, 323, 15, 17) & (L.yy <= 324); L.put(k, 'jean', np.clip(.60 + .013 * (L.xx - x) + .04 * g, 0, 1)); L.rim(k, 1, -1, .2, -.2); L.add(L.line([(x - 6, 309), (x - 9, 318)], 1) | L.line([(x + 4, 308), (x + 6, 318)], 1), -.12)
    k = L.rect(x - 16, 319, 33, 8); L.put(k, 'jean', np.clip(.68 + .01 * (L.xx - x), 0, 1)); L.rim(k, 1, -1, .14, -.2)
    for i in range(-14, 16, 3): L.add(L.rect(x + i, 320, 1, 6), -.16)
    return outline(L)
@cached
def count_bench():   # the lamp-lit backrest in front of us
    L = Layer()
    for j, y in enumerate((401, 420, 439)): plank(L, -PAD, y, W + 2 * PAD, 15, 'wood', .74 - .12 * j, 70 + j); L.add(L.rect(-PAD, y, W + 2 * PAD, 2), .14)
    L.put(L.yy >= 454, 'near', .2); plank(L, 214, 360, 17, 150, 'wood', .55, 71, vert=True); return L
def shot_counting(t, T=2.67):
    p = t / T; fog = drift(t + 8, .10); a = settle(p, .10, .24); b = settle(p, .34, .64); br = np.sin(t * 2.2)
    J = mix(mix(J_HID, J_PEEK, a), J_FULL, b); J[3] = (J[3][0], J[3][1] + .8 * br * b); glow = (.5 + .5 * np.sin(t * 2.6)) * ease(p, .62, .75); tilt = -20 * a * (1 - b) + 9 * ease(p, .66, .74) * 1.
    C, G = Layer(), Layer(); figure(C, J, glow, tilt=tilt); C.m[(C.xx > 186) | (C.yy > 320)] = 0; figure(G, J, grip=a, part='hand'); pool = lamp(115, 400, 150, .95, 1.5, .62); e = 1.5 * p; st = settle(p, .70, .86); gasp = ease(p, .62, .68) - ease(p, .70, .76)
    pr = [(once('cf', fogwall, 126, 150, 270, .95, 24), 0, 0, fog), (once('c0', count_layer, 0), 0, 0, fog), (once('c1', count_layer, 1), round(-e), 0, 1), (C, 0, 0, 1), (once('c2', count_layer, 2), 0, 0, 1), (G, 0, 0, 1), (once('c3', count_layer, 3), 0, 0, .92 * fog), (once('cw', wren_back), round(-2 * e) - 3 * st, 2 * st - gasp, np.maximum(.72, .36 + pool)), (once('cb', count_bench), round(-2 * e), 0, .34 + pool), (once('c4', count_layer, 4), round(-3 * e), 0, 1)]
    return compose(pr)

# ---- shot 4: "One."
FC = (126, 164, 90, 124)   # the plate: centre, half size
@cached
def one_head():
    L = Layer(); cx, cy, hw, hh = FC; g = streaks(L.m.shape, 5, 8, 34, axis=0, keep=.3); n = blobs(L.m.shape, 6, 30, 3)
    for x, y, a, q, w in ((-40, -104, 118, 60, 8), (-8, -118, 94, 70, 9), (36, -110, 62, 66, 8), (62, -88, 40, 52, 6), (-68, -80, 146, 50, 6)): branch(L, cx + x, cy + y, a, q, w, 'near', int(x) + 90, .34, 3)
    rag = [(x + 3.5 * np.sin(i * 2.4) + 2 * np.sin(i * 5.1), y + 3 * np.sin(i * 3.3)) for i, (x, y) in enumerate(tf(FACE, cx, cy - 5, hw + 17, hh + 22))]
    k = L.poly(rag) | L.poly([(cx - 40, 262), (cx + 40, 262), (cx + 48, 330), (cx + 84, 520), (cx - 84, 520), (cx - 48, 330)]); rd = np.sin((L.xx - cx) * .55 + 3 * blobs(L.m.shape, 8, 40, 2))   # bark ridges run round the plate
    L.put(k, 'near', np.clip(.34 + .14 * rd + .14 * g + .08 * n - .0012 * np.abs(L.xx - cx + 20), 0, 1)); L.rim(k, -1, -1, .34, -.2)
    k = L.poly(tf(FACE, cx, cy, hw, hh)); u, v = (L.xx - cx) / hw, (L.yy - cy) / hh; G = lambda x, y, a, b: np.exp(-((u - x) / a) ** 2 - ((v - y) / b) ** 2)
    s = .80 - .16 * u - .10 * v - .20 * (u * u + v * v) - .24 * (G(-.42, -.20, .25, .15) + G(.42, -.20, .25, .15)) - .10 * (G(-.62, .34, .16, .3) + G(.62, .34, .16, .3)) + .07 * G(0, -.62, .5, .2) + .06 * (G(-.5, .16, .2, .13) + G(.5, .16, .2, .13)) - .10 * G(0, .58, .34, .07)
    L.put(k, 'pale', np.clip(s + .035 * g + .04 * n, .03, 1)); return L
@cached
def one_detail():
    L = one_head().copy(); cx, cy, hw, hh = FC; k = L.poly(tf(FACE, cx, cy, hw, hh)); r = np.random.default_rng(3); L.rim(k, -1, -1, .14, -.3); L.put(sh(k, -2, -2) & ~k, 'void', .1)
    for x, y, a, n in ((-.7, -.72, 300, 5), (.62, -.82, 240, 6), (.9, .05, 200, 5), (-.8, .4, 20, 4), (.2, .96, 100, 4), (-.1, -.98, 265, 4)):   # hairline cracks from the edge
        X, Y = cx + x * hw, cy + y * hh
        for i in range(n):
            a += r.normal(0, 26); q = 7 + r.random() * 6; x1, y1 = X + q * np.cos(np.radians(a)), Y - q * np.sin(np.radians(a)); c = L.line([(X, Y), (x1, y1)], 2 if i < 2 else 1) & k; L.add(c, -.42); L.add(sh(c, 1, 1) & ~c & k, .12); X, Y = x1, y1
    e = k & ~L.poly(tf(FACE, cx, cy, hw - 7, hh - 8)) & (blobs(L.m.shape, 9, 12, 2) > .35); L.put(e, 'near', .42); L.rim(e, 1, 1, .2, -.2)   # bark grown over the edge
    q = np.zeros(L.m.shape, bool)
    for p in OLD: P = tf(p, cx, cy, hw, hh); q |= limbs(L, [(P, (2, 4, 1) if len(p) == 3 else (2, 3, 1))])
    q &= k; L.put(q, 'pale', .30); L.add(sh(q, 1, 1) & ~q & k, .11); L.add(sh(q, -1, -1) & ~q & k, -.10); return L
def one_edges():   # the pixels of bark and antler that face the fresh stroke: they catch its light
    B = once('oh', one_detail); L = Layer(); k = B.m > 0; cx, cy, hw, hh = FC; r = np.hypot((L.xx - cx) / hw, (L.yy - cy) / hh)
    down = k & ~sh(k, 0, -1) & (L.yy < cy); lip = L.poly(tf(FACE, cx, cy, hw + 4, hh + 4)) & ~L.poly(tf(FACE, cx, cy, hw, hh)); L.put(down & (r > 1), 'wood', .86); L.put(lip & (blobs(L.m.shape, 15, 13, 2) + .5 * grain(L) > -.12) & (r < 1.035 + .02 * grain(L)), 'wood', np.clip(.70 + .14 * grain(L), 0, 1)); return L
SX = FC[0] - 4
def stroke(L, b):   # the fresh one: burns from the top down, b = 0..1 of its length
    r = np.random.default_rng(51); n = 26; Q = [(SX + 3 * np.sin(i * .23) + r.normal(0, .7), 98 + i * 5.2) for i in range(n)]; w = [2 + 9 * np.sin(np.pi * min(1, (i + 1.2) / (n + 1))) ** .55 + r.normal(0, .7) for i in range(n)]
    m = max(2, int(round(n * b))); q = limbs(L, [(Q[:m], w)]); L.put(sh(q, 1, 0) | sh(q, -1, 0) | sh(q, 0, 1), 'eye', .30, .30); L.put(q, 'eye', .57, .57)
    L.put(limbs(L, [(Q[1:m], [max(1, a - 4) for a in w[1:]])]) & q, 'eye', .72, .72); L.put(limbs(L, [(Q[2:m], [max(1, a - 8) for a in w[2:]])]) & q, 'eye', .95, .95)
def finger(L, p):   # a fist comes up, one finger unhooks and straightens: one joint too many
    r = settle(p, .00, .28); c = settle(p, .12, .42); y = 372 + 150 * (1 - r); k0 = 1 - c; x0 = 188
    def skin(k, b): L.put(k, 'wood2', np.clip(b + .14 * grain(L), 0, 1)); L.put(k & ~sh(k, -2, 0), 'wood2', .14); e = k & ~sh(k, 2, 1); L.put(e, 'wood2', .88)
    skin(limbs(L, [([(x0 - 14, y + 34), (x0 - 6, y + 90), (x0 + 6, y + 190)], (50, 32, 34))]), .34)
    for i in (2, 1, 0): X = x0 - 18 - i * 15; Y = y + 6 + i * 6; skin(limbs(L, [([(X + 6, Y + 30), (X - 1, Y), (X + 1, Y + 34), (X + 9, Y + 42)], (14, 17, 14, 8))]), .50 - .04 * i)
    J = chain(x0 - 3, y + 50, [(102, 86), (66, 97 - 4 * k0), (58, 88 + 34 * k0), (56, 97 + 78 * k0)]); k = limbs(L, [(J, (21, 19, 17, 14, 6))])
    for q, w in zip(J[1:4], (13, 12, 10)): k |= L.ell(q[0], q[1], w, w * .8)
    skin(k, .52); o = (sh(k, -1, 0) | sh(k, 1, 0) | sh(k, 0, -1)) & ~k; L.put(o, 'void', .4)
    for q, w in zip(J[1:4], (8, 7, 5)):
        for d in (-4, -1, 3): L.add(L.line([(q[0] - w, q[1] + d), (q[0], q[1] + d + 2), (q[0] + w, q[1] + d)], 1) & k, -.26)
    a, b = J[3], J[4]; n = [(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f) for f in (.45, .8, 1.14)]; L.put(limbs(L, [(n, (11, 9, 2))]), 'void', .3); L.put(limbs(L, [(n, (7, 5, 0))]), 'wood2', .36)   # the nail
def blackout(L, d):   # ordered-dither dissolve to black
    b = np.tile(BAYER[:4, :4], (L.m.shape[0] // 4 + 1, L.m.shape[1] // 4 + 1))[:L.m.shape[0], :L.m.shape[1]]; L.put(b < d * 1.02, 'void', .15); return L
def shot_one(t, T=1.47):
    p = t / T; b = ease(p, .45, .60); dark = ease(p, .56, .82); fog = drift(t + 2, .1); dy = round(2 * np.sin(t * 1.6) + 2 * p); cx = SX; cy = 160 + dy; br = 1 + .04 * np.sin(t * 7)
    glow = lamp(cx, cy, 175, 1.15, .85, 1.1) * b * br; amb = 1 - dark; key = np.maximum((.70 + lamp(cx - 30, cy - 30, 230, .42)) * amb + .10 * dark, .05 + 1.05 * glow)
    F, S, X = Layer(), Layer(), Layer(); finger(F, p); hot = lamp(cx, cy + 20, 300, 1.35, .8, 1.2) * b * br
    pr = [(once('of', fogwall, 125, 150, 330, .75, 34), 0, 0, fog), (once('t1', trees_layer, 1), 0, 0, 1), (blackout(X, dark), 0, 0, 1), (once('oh', one_detail), 0, dy, key)]
    if b > .02: E = once('oe', one_edges).copy(); E.m[E.s * hot.max() * b < .12] = 0; pr.append((E, 0, dy, np.clip(hot, 0, 1))); stroke(S, b); pr.append((S, 0, dy, 1))
    pr.append((F, 0, 0, np.maximum(.95 * amb, .42 + hot))); img = compose(pr); return bloom(img, cx, cy, 120, (240, 100, 36), (.24 + .12 * dark) * b) if b > .02 else img

def standing(ember=0.):   # model sheet figure, as tall as the frame: feet y 440
    L = Layer(); J = [(134, 262), (133, 142), (134, 116), (136, 82), (106, 134), (78, 208), (88, 286), (160, 133), (188, 204), (180, 290), (118, 350), (124, 438), (152, 348), (147, 438)]
    figure(L, J, ember, (18, 28), 6); a = 276; bark(L, limbs(L, [([J[7], J[8], J[9]], (9, 8, 6))] + hand(L, *J[9], a, 60, 46, (0, -4, 0, 4, 8), 5)), .5)
    for x in (124, 147): bark(L, limbs(L, [([(x, 430), (x + d, 437), (x + d * 1.8, 440)], (5, 3, 1)) for d in (-9, -3, 5, 10)]), .5)
    return L

if __name__ == '__main__':
    import time; out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/087405508710/scratchpad/counter'; only = sys.argv[2:]; os.makedirs(out, exist_ok=True)
    for fn, T in ((shot_hook, 4.17), (shot_trees, 1.6), (shot_counting, 2.67), (shot_one, 1.47)):
        n = fn.__name__
        if only and n not in only: continue
        fn(0, T); ims = []; a = time.time()
        for i in range(8): ims.append(fn(min(i * T / 7, T - 1 / 30), T)); assert ims[-1].shape == (H, W, 3) and ims[-1].dtype == np.uint8
        print(n, 'frame %.3f s' % ((time.time() - a) / 8)); assert (fn(T / 2, T) == fn(T / 2, T)).all() and fn(1, T * 1.3).shape == (H, W, 3)
        for k, t in (('a', 0), ('b', T / 2), ('c', T - 1 / 30)): save(fn(t, T), f'{out}/{n}_{k}.png', 3)
        Image.fromarray(np.vstack([np.hstack(ims[:4]), np.hstack(ims[4:])])).save(f'{out}/{n}_strip.png')
    save(compose([(once('cf', fogwall, 126, 150, 270, .95, 24), 0, 0, 1), (standing(), 0, 0, 1)]), f'{out}/standing.png', 3)
