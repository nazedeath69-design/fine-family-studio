# Chapter 5, behind the dead switchboard: cables, dust, wooden ribs, and one gap with the room and its window in it. c5_one, c5_two and c5_three are the SAME picture; only the lamps, and what stands at the window, change.
#   python3 power.py <shot> ...   strip of 8 and the time of a frame
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from engine.wpx import *
import acts_a as A, dialop as op, exch_now as xn
wren, S, part, tone, step, shape, tube, crv = op.ed._w, op.S, op.part, op.tone, op.step, op.shape, op.tube, op.crv
over, bloom, lay, ramp = op.over, op.bloom, xn.lay, xn.ramp
def cable(L, pts, w, seed=0, hi=5):   # exch_now.cable, also for wide layers
    if L.m.shape == lay(xn._gloss).shape: return xn.cable(L, pts, w, seed, hi)
    k = L.line(crv(pts, False, 9), max(1, round(w))); L.put(op.grow(k) & ~k, 'void', S(0)) if w >= 2 else None; L.put(k, 'near', S(2 if w < 2 else 1)); e = k & ~sh(k, -1, 1); L.put(e, 'fog3', np.where(np.sin(L.xx * .13 + L.yy * .09 + seed * 2.4) > -.2, S(hi if w >= 2 else 3), S(3))); return k

# ================================================================== the plate: outside, room wall with the window, back of the board
GAP = (122, 14, 358, 206); WIN = (170, 22, 322, 184); MID, RAIL = 246, 80; HX = (208, 284)   # x0, y0, x1, y1; upright bar, cross bar; middle of each pane = where her hands lie
def _out():   # the clearing before the window
    L = Layer(); n = blobs(L.m.shape, 4, 60, 3); L.put(L.m == 0, 'fog1', np.clip(.34 + .0022 * (L.yy - 20) + .10 * n - .0016 * np.abs(L.xx - 212), 0, 1))
    for i, (x, w, m, v) in enumerate(((180, 4, 'fog1', .30), (196, 3, 'fog1', .33), (230, 4, 'fog1', .30), (262, 5, 'fog1', .28), (301, 4, 'fog1', .30), (176, 9, 'fog2', .30), (239, 8, 'fog2', .32), (273, 10, 'fog2', .30), (314, 13, 'fog3', .28))):
        trunk(L, x, -PAD, (156, 166, 174)[(m != 'fog1') + (m == 'fog3')], w, m, 30 + i, v, 1, (3, -2, 4, -3)[i % 4]); branch(L, x, 60 + 9 * (i % 5), (35, 145)[i % 2], 24, max(1, w // 4), m, 50 + i, v - .03, 2)
    k = L.yy > 166 + 1.5 * np.sin(L.xx / 9.); L.put(k, 'fog2', np.clip(.42 + .06 * n - .001 * np.abs(L.xx - 212), 0, 1)); tufts(L, 165, 330, 172, 'fog3', 8, 2, 7, .40, 3); return L
def _far():   # she, a long way off: only a shape with a pale collar and folded hands, one shoe, one bare foot
    h = 84; a = op.walk_front(0, h, 0, 0); L = Layer(); M = a.m > 0; Y = lambda f: 236 - h * (1 - f); L.put(M, 'void', S(1)); L.put(M & ~sh(M, 1, 0) & (L.yy > Y(.24)), 'fog3', S(4))
    L.put((a.m == MATS['white']) & M & (L.yy < Y(.3)), 'white', S(6)); L.put((a.m == MATS['pale']) & (L.yy > Y(.48)) & (L.yy < Y(.58)), 'pale', S(7)); return op.place(L, HX[0] + 2 - 240, 170 - 236)
def _body():   # she, at the glass: everything below the head. The head is above the frame, and stays there
    L = Layer(); z = .60; P = op.ed.frame(z, MID, 42); mat, n = op.ed.DRESS
    k = part(L, shape(L, [(MID - 34, 104), (MID + 34, 104), (MID + 44, 150), (MID + 54, 215), (MID - 54, 215), (MID - 44, 150)]), mat, 2); tone(L, k & (L.xx < MID - 22), 3); tone(L, k & (L.xx > MID + 26), 1)
    for i in range(-5, 6): q = L.line([(MID + 5 * i, 108), (MID + 9 * i, 215)], 1); step(L, k & q, -1); step(L, k & sh(q, 1, 0), 1)
    part(L, L.rect(MID - 6, -PAD, 13, 66), op.SK, 3); op.ed.b_body(L, P, z); L.put(L.line([(MID - 34, 107), (MID + 34, 107)], 3), 'coat', S(3)); step(L, L.m == MATS['white'], 0); op.ed.collar(L, P, z)
    for i, (a, b, c, w) in enumerate(((9, 15, 104, 3), (15, 23, 88, 4), (21, 29, 112, 3), (26, 37, 80, 4), (12, 18, 74, 3))):   # black cables where hair should hang
        for sd in (-1, 1): cable(L, [(MID + sd * a, -PAD), (MID + sd * (a + 3), 20), (MID + sd * b, 56), (MID + sd * (b - 3), c - sd * 5)], w, i * 2 + (sd > 0))
    for sd in (-1, 1):   # sleeves: out over the elbow and in to the glass
        k = tube(L, [(MID + sd * 47, 62, 10), (MID + sd * 57, 82, 10), (MID + sd * 53, 94, 9), (MID + sd * 40, 102, 8)], mat, 3 if sd < 0 else 2, 1.)
    return L
def _hand(sd):   # long grey hand flat on the pane, fingers spread and down. sd -1 = on screen left
    L = Layer(); x = MID + sd * 38; sd = -sd; T = lambda *p, n=5: tube(L, [(x + sd * a, b, r) for a, b, r in p], op.SK, n, .8, (-.3, -.9)); L.put(L.m < 0, 'pale', 0)
    k = part(L, L.poly([(x - 8, 107), (x + 8, 107), (x + 9, 115), (x - 9, 115)]), 'white', 4); tone(L, k & ~sh(k, 0, 2), 5); T((1, 116, 5.5), (0, 124, 6.4), n=3)
    for p in (((-6, 128, 4), (-17, 136, 3.4), (-24, 147, 2.8), (-26, 152, 2.3)), ((-7, 137, 3.5), (-11, 151, 2.9), (-14, 165, 2.6), (-14, 170, 2.2)), ((-1, 139, 3.6), (-2, 156, 3), (-2, 173, 2.7), (-2, 178, 2.2)), ((5, 138, 3.5), (8, 153, 2.9), (10, 168, 2.6), (10, 173, 2.2)), ((9, 134, 3.3), (17, 145, 2.7), (22, 156, 2.4), (23, 160, 2))): T(*p)
    k = part(L, L.ell(x + sd * 1, 131, 11, 11), op.SK, 5); T((1, 119, 6), (1, 126, 8), n=5); tone(L, L.ell(x - sd * 5, 130, 3.4, 5.5) | L.ell(x + sd * 6, 131, 3.4, 6) | L.ell(x + sd, 138, 7, 2.6), 6)
    for a, b in ((-26, 149), (-14, 166), (-2, 174), (10, 169), (23, 157)): L.put(L.ell(x + sd * a, b, 1.7, 3.2), op.SK, S(7))   # pressed pale against the glass
    for p in ([(-7, 126), (-2, 131), (-1, 138)], [(-6, 134), (1, 132), (9, 134)]): step(L, op.strand(L, [(x + sd * a, b) for a, b in p]), -2)
    return op.place(op.ink(L), 0, -10)
def _print(sd):   # what the wet hand leaves on the pane: the same hand -> two masks (H, W): wet, and the lines of the palm and the joints, where it hardly touched
    L = lay(_hand, sd); x = MID + sd * 38; palm = shape(L, [(x + a, b) for a, b in ((-6, 111), (6, 111), (10, 117), (12, 125), (11, 131), (0, 133), (-11, 131), (-12, 125), (-10, 117))]); k = (L.m == MATS[op.SK]) & (L.yy > 124) | palm; h = palm & (L.line(crv([(x - 9, 119), (x, 124), (x + 10, 120)], False), 2) | L.line(crv([(x - sd * 8, 126), (x - sd * 2, 121), (x - sd * 3, 113)], False), 1)) | (np.abs(L.yy - 151) < 1) | (np.abs(L.yy - 139) < 1); c = np.s_[PAD:PAD + H, PAD:PAD + W]; return k[c], (k & h)[c]
def _wall():   # the far wall of the room with the bare window: the frame hides whoever is taller than it
    L = Layer(); x0, y0, x1, y1 = WIN; g = streaks(L.m.shape, 3, 5, 24); n = blobs(L.m.shape, 6, 30, 3); n2 = blobs(L.m.shape, 9, 12, 2); L.put(L.m == 0, 'metal', np.clip(.40 + .06 * n, 0, 1)); j = n2 > .6; L.add(j, .07); L.add(j & ~sh(j, 0, -1), -.13)
    for x in range(-20, 520, 13): L.add(L.rect(x, 0, 1, 300) & (n > -.7), -.05)   # stripes of an old wallpaper
    k = L.yy > 176; L.put(k, 'wood2', np.clip(.44 + .05 * g - .10 * ((L.xx // 18) % 2 < .05), 0, 1)); L.put(L.rect(-PAD, 176, 560, 2), 'wood2', S(5))
    k = L.rect(x0 - 9, y0 - 9, x1 - x0 + 18, y1 - y0 + 18); L.put(sh(k, 3, 3), 'void', S(1)); L.put(k, 'wood2', np.clip(.56 + .05 * g, 0, 1)); L.rim(k, 1, 1, .16, -.16); L.rim(L.rect(x0 - 3, y0 - 3, x1 - x0 + 6, y1 - y0 + 6), 1, 1, -.2, .1)
    q = L.rect(x0 - 14, y1, x1 - x0 + 28, 6); L.put(sh(q, 2, 3), 'void', S(1)); L.put(q, 'wood2', S(5)); L.rim(q, 0, -1, .2, -.2)
    o = L.rect(x0, y0, x1 - x0, y1 - y0); L.m[o] = 0
    for k, a, b in ((L.rect(MID - 1, y0, 3, y1 - y0), 1, 0), (L.rect(x0, RAIL - 2, x1 - x0, 4), 0, 1)): L.put(k, 'wood2', S(4)); L.rim(k, a, b, .18, -.18)
    q = L.poly([(x0 - 14, 26), (x1 + 13, 14), (x1 + 14, 31), (x0 - 13, 44)]); L.put(sh(q, 1, 3), 'void', S(1)); L.put(q, 'wood2', np.clip(.46 + .07 * g, 0, 1)); L.rim(q, 0, -1, .2, -.24)   # the one board still nailed across
    for x, y in ((x0 - 8, 32), (x0 - 7, 37), (x1 + 8, 20), (x1 + 8, 25)): L.put(L.rect(x, y, 2, 2), 'void', S(1))
    for a, y in ((300, 96), (304, 60)):   # old streaks in the glass
        q = np.abs(L.xx - a - (y + 30 - L.yy) * .5) < 1.4; L.put(q & (np.abs(L.yy - y) < 13) & ((L.xx + L.yy) % 2 == 0) & o & (L.m == 0), 'fog3', S(6))
    return L
ROWS = tuple(range(26, 190, 23)); COLS = [6, 24, 42, 60, 78, 96, 384, 402, 420, 438, 456, 474]   # the lamps from behind, eight rows as on the front (exch_now)
def _back():   # the back of the board: ribs, laths, sockets with their wires, dust. One panel has fallen out
    L = Layer(); x0, y0, x1, y1 = GAP; g = streaks(L.m.shape, 41, 6, 30); gv = streaks(L.m.shape, 42, 6, 34, 0); n = blobs(L.m.shape, 43, 30, 3); out = ~L.rect(x0, y0, x1 - x0, y1 - y0); L.put(out, 'wood', np.clip(.34 + .05 * gv + .05 * n, 0, 1))
    for x in range(-18, 500, 24): L.put(L.rect(x, -PAD, 1, 330) & out, 'void', S(1))   # narrow boards
    for y in ROWS:
        k = L.rect(-PAD, y - 11, 560, 4) & out; L.put(k, 'wood2', S(3)); L.rim(k, 0, -1, .2, -.2); L.put(k & ~sh(k, 0, 1) & (g > -.4), 'white', S(4))   # lath with dust on it
        for x in COLS:
            k = L.ell(x, y, 5, 5); L.put(sh(k, 1, 2), 'void', S(1)); L.put(k, 'metal', S(3)); L.rim(k, 1, -1, .25, -.15); L.put(L.ell(x, y, 2.4, 2.4), 'void', S(1)); L.put(L.rect(x - 1, y + 5, 1, 4) | L.rect(x + 2, y + 5, 1, 4), 'glow', S(1))
    k = L.rect(-PAD, y1, 560, 90); L.put(k, 'wood', np.clip(.30 + .05 * g + .04 * n, 0, 1)); q = L.rect(-PAD, y1, 560, 6); L.put(q, 'wood2', S(4)); L.rim(q, 0, -1, .22, -.25); L.put(L.rect(-PAD, y1 - 1, 560, 2) & (g > -.6), 'white', S(4))
    for a in (x0 - 15, x1 + 1): k = L.rect(a, -PAD, 14, 330); L.put(sh(k, 3, 0) & out, 'void', S(1)); L.put(k, 'wood2', np.clip(.40 + .07 * gv, 0, 1)); L.rim(k, 1 if a < 200 else -1, 0, .2, -.2)   # the two ribs beside the gap
    k = L.rect(-PAD, -PAD, 560, PAD + y0); L.put(k, 'wood2', np.clip(.32 + .06 * g, 0, 1)); L.rim(k, 0, 1, .16, 0)
    for (a, b), d in (((x0, y0), 1), ((x1 - 1, y0), -1)):   # cobwebs in the corners
        pt = [(a + d * 34 * np.cos(q), b + 28 * np.sin(q)) for q in (.05, .45, .9, 1.4)]
        for p in pt: L.put(L.line([(a, b), p]), 'white', S(3))
        for f in (.35, .6, .85): L.put(L.line([(a + (p[0] - a) * f, b + (p[1] - b) * f) for p in pt]), 'white', S(3))
    return L
def _wires():   # what hangs before the board
    L = Layer(); r = np.random.default_rng(12)
    for i, x in enumerate(COLS):   # every socket has its thin wire into the bundle
        for j, y in enumerate(ROWS): b = 112 if x < 240 else 369; cable(L, [(x, y + 8), (x + (b - x) * .25, y + 14 + r.integers(0, 6)), (b, y + 9)], 1, i + j) if (i + j) % 3 else None
    for i, P in enumerate((((-30, 40), (40, 66), (90, 40), (112, -30)), ((104, -30), (108, 70), (100, 150), (112, 300)), ((116, -30), (113, 60), (119, 140), (106, 300)), ((370, -30), (374, 60), (366, 160), (378, 300)), ((380, -30), (377, 90), (385, 170), (368, 300)), ((520, 120), (450, 150), (400, 128), (372, 180)), ((110, -20), (150, 22), (206, 10), (240, -30)), ((374, -20), (340, 26), (300, 12), (286, -30)), ((-30, 222), (70, 236), (150, 216), (230, 240), (330, 222), (420, 240), (520, 220)), ((-30, 250), (90, 232), (200, 258), (320, 238), (520, 262)))): cable(L, P, (4, 6, 5, 6, 4, 3, 4, 3, 5, 4)[i], 60 + i, 6)
    for x, y in ((111, 44), (111, 132), (373, 88), (373, 168)): k = L.rect(x - 8, y, 16, 4); L.put(k, 'paper', S(3)); L.rim(k, 0, -1, .15, -.15)   # cloth tape round the bundles
    return L
def _glows():   # per row: how the light of its lamps falls on everything here, and the beads themselves
    F, B = [], []
    for y in ROWS: d = np.min([np.hypot(XX - x, YY - y) for x in COLS], 0); F.append((.42 * np.clip(1 - np.abs(YY - y) / 74, 0, 1) ** 1.5 + .8 * np.clip(1 - d / 26, 0, 1) ** 1.4).astype(np.float32)); B.append(d.astype(np.float32))
    return F, B
def plate(t, rows, guest=(), after=None, up=1.):
    """-> the picture behind the board. rows = brightness 0..1 of each of the eight lamp rows, guest = compose parts between the trees and the window, after(img, a) = drawn on the glass, up = how much farther the light carries"""
    rows = np.clip(np.array(rows, float), 0, 1); a = float(1 - np.prod(1 - .62 * rows)); F, B = lay(_glows); fl = 1 + .025 * np.sin(t * 8) + .02 * np.sin(t * 21); a *= fl * up
    pool = np.clip(1.25 - np.hypot((XX - MID) / 210, (YY - 110) / 170), .3, 1.2)   # the lamps shine out over the room and through the window
    img = compose([(lay(_out), 0, 0, .20 + .98 * a)]); img = op.fog(img, t + 20, .25 + .6 * a, 90, (112, 128, 122)) if a > .03 else img
    img = dissolve(img, over(img, [(L, dx, dy, q * (.05 + a)) for L, dx, dy, q in guest]), a * 2.6) if guest and a > .02 else img
    img = (img * (.24 + .76 * min(1, a * 1.7))).astype(np.uint8)   # without the lamps the night outside is only just there
    if after: img = after(img, a)
    img = over(img, [(lay(_wall), 0, 0, (.24 + .74 * a) * pool)]); fg = .30 + sum(f * r for f, r in zip(F, rows)) * .95 * up
    k = np.clip(a / up * 1.15, 0, 1); img = (img * (np.array((.62, .88, 1.12)) * (1 - k) + np.array((1.20, 1.0, .74)) * k)).clip(0, 255).astype(np.uint8)
    P = [(lay(_back), 0, 0, fg)] + [(lay(_wires), 0, 0, fg + .1)]
    f = over(img, P); m = lay(_front); f = np.where(m[..., None], (f * (np.array((.66, .92, 1.16)) * (1 - k) + np.array((1.14, .98, .80)) * k)).clip(0, 255), f).astype(np.uint8)
    for y, d, r in zip(ROWS, B, rows):   # the beads, seen through their sockets
        if r > .02:
            q = np.floor(np.clip(1 - d / 13, 0, 1) ** 1.5 * 4 + BAYER * .9) / 4 * .55 * r * fl; f = (f + (np.array((255, 158, 58)) - f * .5) * q[..., None]).clip(0, 255).astype(np.uint8)
            for e, col in ((2.5, (232, 132, 44)), (1.6, (255, 214, 120))): z = d < e; f[z] = (f[z] * (1 - r) + np.array(col) * r).astype(np.uint8)
    return xn.motes(f, t, .10 + .7 * k * pool, 60, 9, (222, 190, 140) if k > .3 else (130, 160, 176))
def wren_hands(k): return lift(wren.hands_wire(k), 0, 0)
def _front(): return (lay(_back).m[PAD:PAD + H, PAD:PAD + W] > 0) | (lay(_wires).m[PAD:PAD + H, PAD:PAD + W] > 0)
def _him(k): return op.place(wren_hands(k), 0, 112)

# ================================================================== the shots
def keys(t, *k): return float(np.interp(t, [a for a, _ in k], [b for _, b in k]))
def c5_one(t, T, c):   # the first row: weak, unsure. Far off between the trees somebody stands in the light. Out
    r = keys(t, (.10 * T, 0), (.13 * T, .5), (.17 * T, .5), (.21 * T, .12), (.25 * T, .12), (.32 * T, 1), (.74 * T, 1), (.77 * T, .35), (.80 * T, .35), (.83 * T, .8), (.87 * T, .8), (.92 * T, 0))
    return plate(t, [r] + [0] * 7, [(lay(_far), 0, 0, 1.)], up=1.6)
def c5_two(t, T, c):   # three rows. Both hands lie on the glass. Then she begins to bend down, and the light goes
    z = ramp(t, .86 * T, .94 * T); R = [ramp(t, a * T, (a + .07) * T) * (1 - z) for a in (.09, .18, .27)]; dy = round(16 * ramp(t, .48 * T, .97 * T)); s_ = round(4 * ramp(t, .5 * T, .95 * T))
    return plate(t + 7, R + [0] * 5, [(lay(_body), 0, dy, .92)] + [(lay(_hand, sd), 0, s_, .84) for sd in (-1, 1)])
RUNS = [(26, 143, 30, .10), (14, 161, 19, .25), (2, 168, 14, .0), (-10, 164, 17, .15), (-23, 151, 28, .30)]   # a, y, how far, when (part of the shot): one from every fingertip
def _runs(img, t, T, a):
    wet = np.array((176, 206, 186)) * (.10 + .95 * min(a, .9)); lit_ = np.array((255, 248, 214)) * (.06 + .94 * min(a, .9))
    for sd in (-1, 1):
        k, h = lay(_print, sd); q = k & ~h; img[q] = (img[q] * .35 + wet * .65).clip(0, 255).astype(np.uint8); q = h & (BAYER > .5); img[q] = (img[q] * .6 + wet * .4).clip(0, 255).astype(np.uint8); e = k & ~sh(k, -1, 1); img[e] = lit_.astype(np.uint8)
        for a_, y, n, w in RUNS:
            x = MID + sd * (38 + a_); u = float(np.clip((t / T - (w + .11 * (sd > 0)) * .8 + .15) / .85, 0, 1)); y2 = min(181, int(y + n * u ** 1.2))
            if y2 > y + 1: img[y:y2, x] = wet; img[y2 - 2:y2 + 1, x:x + 2] = lit_; img[y2 - 3, x] = lit_
    return img
def c5_three(t, T, c):   # joined: row after row comes on, and stays. Nobody. Only the two wet marks, running down
    return plate(t + 13, [ramp(t, .12 * T + .34 * i, .12 * T + .34 * i + .34) for i in range(8)], after=lambda img, a: _runs(img, t, T, a))

# ---- c5_dark: a bar of moon through the gap lies over his eyes; something goes past in front of it
def c5_dark(t, T, c):
    st = lambda a: ramp(t, a * T, (a + .13) * T); p = .30 * st(.10) + .25 * st(.32) + .25 * st(.54) + .30 * st(.76); X = -210 + 900 * p   # she walks in slow steps: go, stand, go, stand
    band = np.clip(1.35 - np.abs(YY - 132 - (XX - 240) * .03) / 26, 0, 1); body = np.clip((np.abs(XX - X) - 112) / 30, 0, 1); lit = band * body; li = .065 + .96 * lit + .55 * np.clip(1.1 - np.hypot((XX - 168) / 34, (YY - 172) / 40), 0, 1) + .62 * np.clip(1.5 - np.hypot((np.abs(XX - 241) - 35) / 19, (YY - 132) / 13), 0, 1) * (1 - lit)   # bar of moon, a little of it on the hand with the receiver, and his eyes even when the bar is gone
    lk = -8 if X < 120 else -4 if X < 215 else 2 if X < 300 else 6 if X < 400 else 8; hold = .42 < t / T < .50
    P = A.front(t, 'wide', lk, 0 if not hold else -1, 'up', 'press', .9, round(2 * ramp(t, .3 * T, .5 * T)), 0, x=0, li=li, br=0); img = compose([(lay(_dark), 0, 0, .55 + .25 * lit)] + P)
    k = np.zeros((H, W), bool); q = P[-1][0]; s_ = np.s_[PAD - P[-1][2]:PAD - P[-1][2] + H, PAD:PAD + W]; m = (q.m[s_] == MATS['metal']) | (q.m[s_] == MATS['near'])
    o = ramp(t, .44 * T, .70 * T); d = ramp(t, .84 * T, .90 * T); gx = -34 * (1 - o) - 8 * (1 - d) + 3 * np.sin(t * 6) * (1 - d); gy = 150 * (1 - o) + 5 * (1 - d) + 3 * np.sin(t * 4.3) * (1 - d)   # his free arm stretches out from the shoulder; the fingers feel about, and find the last wire by themselves
    img = over(img, [(lay(_wire3), -round(3 * d), 0, .95), (op.place(lay(_feel), round(gx), round(gy)), 0, 0, .74)])
    img = (img * np.array((.72, .98, 1.2))).clip(0, 255).astype(np.uint8); M = np.zeros((H, W), bool)
    for q, a, b, _ in P: M |= q.m[PAD - b:PAD - b + H, PAD - a:PAD - a + W] > 0
    e = M & ~sh(M, 2, 1) & (YY < 200) & (YY > 1); img[e] = np.maximum(img[e], (96, 140, 158)); e = m & ~sh(m, 1, 1); img[e] = np.maximum(img[e], (np.array((150, 204, 220)) * (.75 + .25 * lit[e][:, None])).astype(np.uint8))   # the receiver's rim
    return xn.motes(img, t, .06 + .8 * lit, 60, 31)
def _feel():   # his left arm, out to the side: sleeve from his shoulder, fur cuff, first finger stretched outward. Fingertip at about (459, 160)
    L = Layer(); wren._hand(L, (386, 170), 17, .62, 1, dict(t=[(8, 14, 11), (28, 26, 10), (48, 30, 8.4), (64, 28, 6.4)], i=[(48, 19, 8.8), (74, 20, 7.8), (94, 19, 7), (112, 16, 5.4)], m=[(50, 6, 8.8), (76, 5, 7.8), (92, 1, 7), (104, -4, 5.6)], r=[(46, -8, 8.6), (70, -11, 7.8), (84, -16, 7), (93, -22, 5.6)], p=[(38, -21, 8), (56, -27, 7.2), (66, -32, 6.2), (73, -38, 5)]), [(362, 181, 17), (338, 206, 23), (322, 262, 29), (316, 350, 32)], wren.CUFF, 86, 'imrp', 'i'); return L
def _wire3():   # the last loose end hangs down beside him: black rubber, then a hand's width of bare copper
    L = Layer(); cable(L, [(430, -40), (452, 30), (470, 82), (466, 116)], 7, 5, 7); k = L.line(crv([(466, 116), (463, 130), (459, 144), (461, 157)], False, 9), 3); L.put(op.grow(k) & (L.m == 0), 'void', S(0)); L.put(k, 'glow', S(3)); L.put(k & ~sh(k, 1, 0), 'glow', S(5)); return L
def _dark(): L = Layer(); g = streaks(L.m.shape, 42, 6, 34, 0); L.put(L.m == 0, 'near', np.clip(.24 + .06 * g, 0, 1)); return L

# ---- c5_back: on his stomach, in
def _tunnel():
    L = Layer(760, H); g = streaks(L.m.shape, 71, 6, 30); gv = streaks(L.m.shape, 72, 6, 34, 0); n = blobs(L.m.shape, 73, 34, 3); r = np.random.default_rng(3); L.put(L.m == 0, 'wood', np.clip(.32 + .05 * gv + .06 * n, 0, 1))
    for x in range(-20, 790, 22): L.put(L.rect(x, -PAD, 1, 330), 'void', S(1))
    for y in range(20, 180, 32):
        k = L.rect(-PAD, y - 13, 820, 4); L.put(k, 'wood2', S(3)); L.rim(k, 0, -1, .2, -.2); L.put(k & ~sh(k, 0, 1) & (g > -.4), 'white', S(4))
        for x in range(4, 780, 18): k = L.ell(x, y, 4.4, 4.4); L.put(sh(k, 1, 2), 'void', S(1)); L.put(k, 'metal', S(3)); L.rim(k, 1, -1, .25, -.15); L.put(L.ell(x, y, 2, 2), 'void', S(1)); cable(L, [(x, y + 5), (x + 3, y + 14), (x + r.integers(8, 20), y + r.integers(16, 26))], 1, x) if r.random() < .6 else None
    for x in (150, 330, 510, 690): k = L.rect(x, -PAD, 13, 250); L.put(sh(k, 3, 0), 'void', S(1)); L.put(k, 'wood2', np.clip(.40 + .07 * gv, 0, 1)); L.rim(k, -1, 0, .2, -.2)
    for i in range(9): y = r.integers(-10, 120); a = [(x, y + 26 * np.sin(x / 90. + i) + r.integers(-8, 9)) for x in range(-40, 800, 70)]; cable(L, a, int(r.integers(2, 6)), 200 + i, 6)
    k = L.yy > 200; L.put(k, 'wood2', np.clip(.40 + .05 * g + .06 * n, 0, 1)); L.put(k & ((L.yy == 214) | (L.yy == 238)), 'void', S(1)); L.put(L.rect(-PAD, 199, 820, 2), 'void', S(1)); j = k & (blobs(L.m.shape, 74, 12, 2) > .72); L.put(j, 'wood2', S(4))
    cable(L, [(-40, 236), (40, 228), (120, 233), (210, 226), (300, 232), (390, 226), (480, 231), (560, 224), (640, 228), (800, 222)], 2, 3, 7); return L
def _near():   # before the lens: a low beam he has to pass under, and cables
    L = Layer(980, H); g = streaks(L.m.shape, 81, 8, 34); k = L.rect(-PAD, 122, 1040, 26); L.put(sh(k, 0, 4), 'void', S(1)); L.put(k, 'wood2', np.clip(.24 + .06 * g, 0, 1)); L.rim(k, 0, -1, .2, -.15)
    for i, x in enumerate(range(-20, 1000, 74)): cable(L, [(x, 140), (x + 16, 156 + 6 * (i % 3)), (x + 44, 160 + 5 * (i % 2)), (x + 70, 142)], 2 + i % 3, 300 + i, 6)
    for i, x in enumerate((130, 420, 700)): cable(L, [(x, -40), (x + 8, 90), (x - 6, 180), (x + 14, 310)], 8, 320 + i, 6)
    k = L.yy > 256 + 3 * np.sin(L.xx / 40.); L.put(k, 'near', S(2)); return L
def _crawler(k): return lift(wren.phone_crawl(k), 0, 226 - 363)
def c5_back(t, T, c):
    n = int(t * 5.5); x = 24 + 7 * n; cam = round(8 + 26 * t); L = lay(_crawler, n % 4)   # one drawn step = 7 px, so his hands do not slide
    sun = np.clip(1.15 - np.hypot((XX + cam - 20) / 330, (YY - 190) / 120), 0, 1); slit = sum(np.clip(1 - np.abs(XX + cam - a + (YY - 150) * .7) / 13, 0, 1) for a in (150, 235, 330, 420, 520)) * np.clip((YY - 146) / 12, 0, 1); li = .24 + .40 * sun + .16 * slit
    img = compose([(lay(_tunnel), -cam, 0, li * np.where(YY < 146, .62, 1)), (L, x - cam, 0, .98 + .40 * sun + .45 * slit)]); M = op.place(L, x - cam, 0).m[PAD:PAD + H, PAD:PAD + W] > 0; img = xn.shine(img, slit * (.70 + .30 * sun) * (1 - .6 * M), .74); e = M & ~sh(M, 0, 1); img[e] = np.maximum(img[e], (130, 178, 196)); img = over(img, [(lay(_near), -round(cam * 1.8), 0, .42 + .3 * sun)])   # rim light from above
    return xn.motes(xn.night(img, .8), t, .12 + .8 * np.clip(slit + .5 * sun, 0, 1) * (YY > 146), 130, 5)

if __name__ == '__main__':
    sys.path.insert(0, D); import time, film; O = '/tmp/claude-0/s/391580751063/scratchpad/op/power/'
    for n in sys.argv[1:]:
        _, _, a, b = next(x for x in film.cut if x[0] == n); f = lambda: [film.frame(round(a + (b - 1 - a) * i / 7)) for i in range(8)]; t0 = time.time(); fr = f(); t1 = time.time(); f(); t2 = time.time()
        Image.fromarray(np.vstack([np.hstack(fr[:4]), np.hstack(fr[4:])])).save(f'{O}{n}.png'); print(n, 'build', round(t1 - t0, 1), 's, frame', round((t2 - t1) / 8 * 1000), 'ms')
