# The gap of pole 41. For everybody: hollow(t, dx) = the flooded hollow in the wood, wide. Then the shots c4_cross, c4_below, c4_over.
# World coordinates = the screen at dx 0 (dx = camera, -140..200, bigger = further right). Left bank: soles y 190, x < 88 (pole 40 at x 30). Right bank: soles y 190, x > 404 (pole 42 at x 470).
# The fallen pole 41 lies from (72, 192) to (352, 202) and stops short of the right bank. Water from y 198 (far shore) down, at the pole y 209.
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); L_ = os.path.dirname(D); sys.path[:0] = [p for p in (D, L_) if p not in sys.path]; sys.path.append(f'{L_}/01_the_passenger')
_keep = sys.path[:]; import stop as P; sys.path[:] = _keep   # stop.py puts its own folder first: film.py and sound.py exist in both
from engine.wpx import *
from stop import once, trunk, fog, over, strip_view, place
import pwoods as PW   # only used inside functions: pwoods may import us
wren = P.wren; WL, SHORE, SOLE = 209, 198, 190; OX, WW, HH = 160, 860, H + 40   # OX: layer x of world x 0
A, B = 72, 352   # ends of the fallen pole
def world(): return Layer(WW, HH)
def _off(p): return [(x + OX, y) for x, y in p]
def ptop(x, dip=0.): return 192 + (x - A) * 10 / 280 + dip * np.clip((x - A) / 280, 0, 1)   # upper edge of the fallen pole; dip = how far its free end is pressed down

# ---------------------------------------------------------------- painted once
def edge(y, side): d = np.maximum(0, y - SOLE); return (88 + 3 * np.sin(y / 5.) - .10 * d + 7 * np.sin(d / 17.) if side < 0 else 404 - 3 * np.sin(y / 4.) + .06 * d - 8 * np.sin(d / 15.))   # where a bank ends at height y
@cached
def _banks():
    L = world(); X = L.xx - OX; g, b = streaks(L.m.shape, 61, 4, 17), blobs(L.m.shape, 9, 14, 2); top = SOLE - 3 + 1.6 * np.sin(X / 13) + 1.2 * np.sin(X / 5.3); r = np.random.default_rng(41)
    for sd in (-1, 1):
        e = edge(L.yy, sd); land = (X * sd > e * sd) & (L.yy > top); d = (e - X) * -sd
        L.put(land, 'fog3', np.clip(.24 + .05 * g + .07 * b - .0022 * np.maximum(0, L.yy - SOLE), 0, 1)); L.put(land & (L.yy < top + 12 + 3 * np.sin(X / 9)), 'grass', np.clip(.40 + .08 * g, 0, 1))
        face = land & (d < 15 + 5 * np.sin(L.yy / 7)) & (L.yy > top + 5); L.put(face, 'near', np.clip(.44 + .10 * b + .05 * g, 0, 1)); L.add(land & (d < 1.5), .22)   # washed-out earth, wet edge
        for i in range(9):   # roots that reach out of the earth and down into the water
            y = SOLE + 4 + i * 7 + int(r.integers(0, 4)); x = edge(y, sd) - sd * -14; n = int(r.integers(8, 24)); q = wren.crv(_off([(x, y - 4), (x - sd * 12, y), (x - sd * (14 + n * .5), y + n * .4), (x - sd * (13 + n * .7), y + n)]), False)
            k = L.line(q, 3 - (i % 3 == 2) * 2); L.put(k, 'near', .58); L.rim(k, 0, -1, .26, -.12)
        for x in range(-150, 690, 5):
            if (x < 84 if sd < 0 else x > 408): PW.tufts(L, x + OX, x + OX + 5, SOLE - 1 + (x * 7) % 5, 'grass' if x % 3 else 'fog3', x + 999, 2, 8, .42)
        for _ in range(150):
            x, y = int(r.integers(-150, 80) if sd < 0 else r.integers(412, 690)), int(r.integers(SOLE - 1, HH)); L.put(L.rect(x + OX, y, int(r.integers(2, 5)), 1), 'plum' if r.random() < .3 else 'grass', r.uniform(.3, .52))   # fallen leaves
    return L
SMALL = {'4': ('.....###.', '....####.', '...##.##.', '..##..##.', '.##...##.', '##....##.', '#########', '#########', '......##.', '......##.', '......##.'), '0': ('..#####..', '.#######.', '##.....##', '##.....##', '##.....##', '##.....##', '##.....##', '##.....##', '##.....##', '.#######.', '..#####..'),
         '2': ('.######..', '########.', '##....##.', '......##.', '.....###.', '....###..', '...###...', '..###....', '.###.....', '########.', '########.')}
def plate(L, x, y, n):   # the small tin number plate, 33 x 21 px, middle (x, y) in layer pixels
    k = L.rect(x - 16, y - 10, 33, 21); L.put(sh(k, 1, 2), 'void', .3); L.put(k, 'pale', .80); L.rim(k, 0, -1, .2, -.2); L.put(L.rect(x - 14, y + 8, 5, 2), 'wood', .6)
    for i, q in enumerate(n): wren.bmp(L, x - 10 + 12 * i, y - 6, SMALL[q], {'#': ('coat', 1)})
@cached
def _poles():   # 40 and 42, still standing
    L = world()
    for x, n, w in ((30, '40', 1), (470, '42', 0)): PW.pole_(L, x + OX, SOLE + 2, 190, 'near', .52, 9, w); plate(L, x + OX, 50, n); PW.tufts(L, x + OX - 12, x + OX + 13, SOLE + 1, 'grass', x, 4, 12, .4)
    return L
@cached
def _bigtrees():   # two dark trunks that frame the hollow
    L = world()
    for x, w, s_ in ((-54, 34, 3), (-128, 26, 4), (536, 36, 6), (640, 28, 7)): trunk(L, x + OX, -PAD, SOLE + 3, w, 'near', s_, .46, -1, 4)
    return L
def _sag(x0, y0, x1, y1, n): return wren.crv(_off([(x0, y0), (x0 + (x1 - x0) * .22, y0 + n * .72), (x0 + (x1 - x0) * .5, y0 + n), (x0 + (x1 - x0) * .78, y0 + n * .72), (x1, y1)]), False)
def _cord():   # the cord he follows: over the left bank, down into the water, up again on the other side
    L = world()
    for q in (_off([(x, SOLE - 1 + round(1.6 * np.sin(x / 9.))) for x in range(-160, 91, 3)]), _off([(x, SOLE - 1 + round(1.6 * np.sin(x / 9.))) for x in range(402, 690, 3)]), _sag(90, SOLE - 1, 402, SOLE - 1, 26)): k = L.line(q, 1); L.put(sh(k, 0, -1) & ~k, 'fog2', .85); L.put(k, 'void', .3)
    return L
@cached
def _front():   # reeds and ferns at the lens
    L = world()
    for x, n in ((-90, 26), (-46, 30), (-8, 20), (440, 18), (482, 28), (530, 30), (586, 24)): foliage(L, [(x + OX, 272 - n // 3, 26, n // 2)], 'near', x + 500, base=.34, amp=.3, dens=.5); [L.put(L.line(wren.crv(_off([(x + a, 276), (x + a * 1.3, 262 - n * .4), (x + a * 1.9, 250 - n)]), False), 1), 'near', .5) for a in (-9, -3, 4, 10)]
    return L

# ---------------------------------------------------------------- the fallen pole: a real round stem, its bark turns when it rolls
def _bark():
    a, b = streaks((48, WW), 5, 5, 26), blobs((48, WW), 6, 11, 2); f = np.linspace(0, 1, 8)[:, None]; b[:8] = b[:8] * f + b[-1:] * (1 - f); return a, b
def fallen(roll=0., dip=0., Y0=165):   # roll in degrees, + = its near side turns up. -> Layer; everything under y WL is under water
    L = Layer(WW, 80); a, b = once(_bark); R = np.radians(roll)
    def arm(x, l):
        cy = ptop(x, dip) + 7 - Y0; u = np.array((-7 - 3 * np.sin(R), -l * np.cos(1.05 - 1.6 * R)))
        for s_ in (-1, 1):
            q = np.array((x, cy)) + u * s_; k = L.line(_off([(x, cy), tuple(q)]), 4); L.put(wren.grow(k) & ~k, 'void', .3); L.put(k, 'near', .74); L.rim(k, -1, -1, .2, -.15); c = L.rect(round(q[0]) + OX - 1, round(q[1]) - 3 * s_ - 1, 3, 4); L.put(c, 'pale', .6) if s_ > 0 else None
    arm(337, 34); arm(322, 26)
    y = L.yy[:, :1]; x = L.xx[0] - OX; r = 7.6 - (x - A) * .004; cy = np.round(ptop(x, dip)) + 7 - Y0; v = (y - cy) / r; k = (np.abs(v) <= 1) & (x >= A) & (x < B - 3 * np.abs(np.sin(v * 5 + 1)))
    th = np.arcsin(np.clip(v, -1, 1)) + R; iy = np.round(th * 48 / (2 * np.pi)).astype(int) % 48; ix = np.clip(x + OX, 0, WW - 1).astype(int)[None]; ix = np.broadcast_to(ix, iy.shape); g, mo = a[iy, ix], b[iy, ix]
    L.put(wren.grow(k) & ~k, 'void', .3); L.put(k, 'wood2', np.clip(.40 - .17 * v + .09 * g, .06, .8)); L.put(k & (mo > .52), 'grass', np.clip(.40 - .19 * v + .10 * g, .06, .62)); L.put(k & (v < -.78), 'fog2', np.clip(.86 + .1 * g, 0, 1))
    px, py, h = 262 + OX, round(ptop(268, dip) - Y0 + 25 - 9 * np.sin(R)), max(2, round(5 * abs(np.cos(R * .8))))   # its tin plate hangs by one nail, down in the water
    L.put(L.line([(px + 5, py - h), (px + 9, ptop(268, dip) - Y0 + 12)], 1), 'void', .2); k = L.poly([(px - 8, py - h + 2), (px + 8, py - h - 1), (px + 9, py + h - 1), (px - 7, py + h + 2)]); L.put(wren.grow(k) & ~k, 'void', .1); L.put(k, 'white', .74); L.rim(k, 0, -1, .16, -.2); L.put(k & (L.xx < px - 1) & (L.yy > py), 'grass', .5); L.add(k & (L.yy.astype(int) == py - 1), -.12)
    o = world(); q = np.s_[Y0:Y0 + L.m.shape[0]]
    for n in 'mse': getattr(o, n)[q] = getattr(L, n)
    return o

# ---------------------------------------------------------------- water
DEEP = np.array((4, 10, 17), np.float32)
def ripple(rings, t, flat=.30):   # rings: (x, y, seconds when it began, strength) in screen pixels -> where a ring's lit front edge is, its dark back edge, and how far it pushes the reflection
    hi = np.zeros((H, W), bool); lo = hi.copy(); push = np.zeros((H, W), int)
    for x, y, t0, st in rings:
        for j in range(3):
            a = t - t0 - j * .28; life = 1.1 + 1.1 * st
            if not 0 < a < life: continue
            r = 4 + (26 + 22 * st) * a ** .8; y0, y1, x0, x1 = max(0, int(y - r * flat) - 2), min(H, int(y + r * flat) + 4), max(0, int(x - r) - 2), min(W, int(x + r) + 4)
            if y0 >= y1 or x0 >= x1: continue
            b = np.s_[y0:y1, x0:x1]; d = np.hypot(XX[b] - x, (YY[b] - y) / flat); k = d < r; e = k & ~sh(k, 0, 1); f = k & ~sh(k, 0, -1); keep = BAYER[b] < 1.25 * (1 - a / life); hi[b] |= (e | f) & keep; lo[b] |= (sh(e, 0, 1) | sh(f, 0, 1)) & keep; push[b][k & (d >= r - 7)] += (2 if st > .5 else 1) * (-1) ** j
    return hi, lo, push
def water(img, mid, mk, t, wet, rings=(), calm=1., under=None, SHORE=SHORE, WL=WL, near=.58):   # img = finished picture, its rows above the water are mirrored. mid, mk = picture and mask of what stands in it; wet = where water is; under = (picture, mask) seen through it
    Y_, X_ = YY[SHORE:], XX[SHORE:]; dep = (Y_ - SHORE) / (H - SHORE); hi, lo, push = (q[SHORE:] for q in ripple(rings, t)); ys = np.arange(SHORE, H)[:, None]
    off = np.round((.6 + 1.9 * dep) * (np.sin(Y_ * (1.25 - .75 * dep) + t * 1.3) * calm + .5 * np.sin(Y_ * .37 - t * .7 + X_ * .010))).astype(int) + push; xs = np.clip(X_.astype(int) + off, 0, W - 1)
    far = img[np.clip(2 * SHORE - ys, 0, H - 1), xs].astype(np.float32); y2 = np.clip(2 * WL - ys, 0, H - 1); k2 = mk[y2, xs] & (ys > WL); q = far * (.60 - .34 * dep)[..., None]; q[k2] = mid[y2, xs][k2] * near
    q = q * (.92 - .26 * dep)[..., None] + DEEP * .5
    if under is not None: u, ku = under[0][SHORE:], under[1][SHORE:] & (ys >= WL); q[ku] = q[ku] * .42 + u[ku] * .40
    s_ = np.sin(X_ * .055 + np.sin(Y_ * 1.7) * 9 + t * (.5 + .3 * np.sin(Y_ * 2.3))) * np.sin(X_ * .021 - t * .35 + Y_ * 1.9); k = (s_ > .80 - .06 * dep) & (ys * 7 % 3 == 0); q[k] = q[k] * 1.15 + 9   # long slow lines of sky on the water
    q[lo] *= .55; q[hi] = q[hi] * .8 + np.array((44, 69, 81)); w = wet[SHORE:]; o = img.copy(); o[SHORE:][w] = np.clip(q[w], 0, 255).astype(np.uint8); return o
def view(L, dx):   # the part of a world layer that is on screen
    o = Layer.__new__(Layer); c = slice(dx + OX, dx + OX + W + 2 * PAD); assert -OX <= dx <= WW - W - OX, dx
    for a in 'mse': setattr(o, a, getattr(L, a)[:H + 2 * PAD, c])
    return o
def _on(L): return L.m[PAD:PAD + H, PAD:PAD + W] > 0
def hollow(t, dx=0, parts=(), front=(), rings=(), roll=0., dip=0., calm=1., cord=True, light=1., cam=2300, reeds=True):
    """-> finished picture (H, W, 3): the flooded hollow, pole 40 left, the fallen 41 across the black water, 42 right. dx = camera -160..220, any number.
    parts = layers in SCREEN pixels that stand on a bank or on the pole (they are mirrored in the water), front = layers in front of everything but the reeds, rings = [(x, y, start, strength 0..1)] in WORLD pixels, roll / dip = how the fallen pole lies, calm = 0 still water .. 2 restless.
    cam = where in the endless woods it lies (pwoods camera at dx 0)."""
    dx = int(round(dx)); img = fog(compose(PW.woods_parts(cam + dx, light, -46) + [(view(once(_bigtrees), dx), 0, 0, .8 * light), (view(once(_poles), dx), 0, 0, .9 * light)]), t, .7, 100)
    pole = view(once(fallen, round(roll / 3) * 3, round(dip)), dx); ln = [(view(once(_cord), dx), 0, 0, 1.)] if cord else []; me = [(L, 0, 0, .84 * light) for L in parts]
    std = ln + [(pole, 0, 0, .95 * light)]; pic = compose(std); mk = _on(pole); ku = mk | _on(ln[0][0]) if ln else mk; mid = pic
    for L, *_ in me: mk = mk | _on(L)
    if me: mid = np.where(_on(pole)[..., None], pic, 0); mid = over(mid, me)
    x = np.arange(W) + dx; wet = YY > SHORE + 1.5 * np.sin(x / 19) + np.sin(x / 7); img = water(img, mid, mk, t, wet, [(x - dx, y, *q) for x, y, *q in rings], calm, (pic, ku))
    q = np.s_[SHORE - 1:SHORE + 4]; k = wet[q]; img[q][k] = (img[q][k] * .7 + np.array((70, 104, 122)) * .3).astype(np.uint8)   # mist lies on the far edge of the water
    dry = ku & (YY < WL); img[dry] = pic[dry]; k = _on(pole)[WL - 1]; img[WL][k] = (66, 104, 118)   # the water's bright lip along the pole
    img = over(img, [(view(once(_banks), dx), 0, 0, .95 * light)] + me + [(L, 0, 0, 1.) for L in front]); img = fog(img, t + 30, .30, 170)
    return over(img, [(place(once(_front), -round(dx * 1.7) - OX, 0), 0, 0, .8)]) if reeds else img

# ---------------------------------------------------------------- Wren on the pole. x = his middle, y = his soles
def _man(pose, deg, sink):
    fn, *a = pose
    if fn == 'phone_balance' and a[0] % 1:   # between two of his poses only the legs go on (as pwoods does it for the walk): the shoe on the wood stays where it is
        k = int(a[0]); keep = wren._stride; wren._stride = lambda p, *q: keep(p + (a[0] - k) / 4, *q)
        try: L = wren._phone_balance.__wrapped__(k % 4)
        finally: wren._stride = keep
    else: L = getattr(wren, fn)(*[int(q) if isinstance(q, float) else q for q in a])
    if sink:   # knees give: everything above the hem goes down over his own legs
        o = L.copy(); q = L.yy < 324
        for n in 'mse': getattr(o, n)[q] = 0
        t = L.copy(); t.m[~q] = 0; L = wren.merge(o, (t, 0, sink))
    if deg: L = wren.tilt(L, deg, 118, 362)
    return lift(L, 240 - 118, PW.FEET - 363)
def man(pose, x, y, deg=0, sink=0): return place(once(_man, tuple(pose), round(deg), int(sink)), round(x) - 240, round(y) - PW.FEET)
def line_(L, pts):   # the receiver's cord: black, with a moonlit edge
    k = L.line(wren.crv(pts, False) if len(pts) > 2 else pts, 1); L.put(sh(k, -1, 0) & ~k, 'fog1', .75); L.put(k, 'void', .3); return L
def key(t, *P):   # soft movement through (time, value) points
    for (a, u), (b, v) in zip(P, P[1:]):
        if t < b: return u + (v - u) * float(ease((t - a) / max(1e-6, b - a)))
    return P[-1][1]
def damp(t, f=7.5, d=1.7): return 0. if t <= 0 else float(np.sin(f * t) * np.exp(-d * t))   # what a rolling trunk does after a push

# ---------------------------------------------------------------- close to the trunk: it turns
@cached
def _bigbark(): a = streaks((420, WW), 15, 14, 90); return a, blobs((420, WW), 16, 46, 3), blobs((420, WW), 17, 9, 2)
def roll_close(t, roll, sink, rings, cx):   # roll in degrees, sink = px deeper; cx = where his cord hangs down
    img = fog(compose(PW.woods_parts(2620, .62, -30)), t, 1.3, 20); wl = 158; r = 66; cy = 124 + sink; L = Layer(); a, b, f = once(_bigbark); y = L.yy[:, :1]; v = (y - cy - np.round(3 * np.sin(L.xx / 90) + 1.5 * np.sin(L.xx / 31))) / r; k = np.abs(v) <= 1; th = np.arcsin(np.clip(v, -1, 1)) + np.radians(roll); iy = np.round(th * r).astype(int) % 420; ix = np.broadcast_to((np.arange(L.m.shape[1]) + 100)[None], iy.shape); g, mo, fi = a[iy, ix], b[iy, ix], f[iy, ix]
    L.put(wren.grow(k) & ~k, 'void', .3); L.put(k, 'wood2', np.clip(.40 - .22 * v + .10 * g + .05 * fi, .05, .8)); L.put(k & (g < -.8), 'near', .3); m2 = k & (mo + .25 * fi > .42); L.put(m2, 'grass', np.clip(.44 - .22 * v + .16 * fi, .06, .7)); L.rim(m2, 0, -1, .12, -.10); L.put(k & (v < -.93 + .03 * fi), 'fog2', np.clip(.88 + .1 * g, 0, 1))
    pl = Layer(); X, Y = 318 + round(roll * .35), 200 + sink - round(roll * .36); q = pl.poly([(X - 34, Y - 13), (X + 31, Y - 20), (X + 34, Y + 17), (X - 31, Y + 23)]); pl.put(pl.line([(X + 20, Y - 18), (330, cy + 40)], 2), 'metal', .4); pl.put(wren.grow(q) & ~q, 'void', .2); fi2 = once(_bigbark)[2][:L.m.shape[0], :L.m.shape[1]]; pl.put(q, 'white', np.clip(.70 + .05 * fi2, 0, 1)); pl.rim(q, 0, -1, .14, -.2); pl.add(q & (fi2 + (pl.yy - Y) / 30 > .5), -.16); [pl.add(q & pl.line(p, 2), -.24) for p in ([(X - 17, Y - 7), (X - 20, Y + 1)], [(X - 8, Y + 4), (X - 8, Y + 12)], [(X + 10, Y - 6), (X + 9, Y - 1)])]
    C = Layer(); line_(C, [(cx - 6, -20), (cx - 3, 60), (cx, 130), (cx + 1, wl + 22)]); line_(C, [(cx - 5, -20), (cx - 2, 60), (cx + 1, 130), (cx + 2, wl + 22)])
    pic = compose([(L, 0, 0, .95)]); u = compose([(L, 0, 0, .7), (pl, 0, 0, .95)]); img = np.where(_on(L)[..., None], pic, img); wet = YY >= wl + np.round(1.2 * np.sin(XX / 23 + t * 3) + np.sin(XX / 9 - t * 2)); w = water(img, pic, _on(L) & (YY < wl), t, wet, rings, 1.6, (u, _on(L) | _on(pl)), wl - 3, wl, .5)
    e = wet & ~sh(wet, 0, 1); w[e] = (88, 130, 146); e = sh(e, 0, 1); w[e] = (24, 48, 62); return fog(over(w, [(C, 0, 0, 1.)]), t + 9, .3, 180)

# ---------------------------------------------------------------- the shots
STEP = 38.   # px a second on the wood
def c4_cross(t, T, c):   # out on the trunk; it turns under him; one knee; on
    s = t * 8 / T; a, b, up_, go = 2.7, 3.6, 5.6, 6.05   # the close picture from a to b; he gets up at up_, walks on at go
    if a <= s < b:   # the trunk turns: first a creak's worth, then all at once
        u = (s - a) / (b - a); ro = 5 * float(ease(u / .35)) + 52 * float(ease((u - .38) / .5)); return roll_close(s, ro, round(5 * float(ease((u - .3) / .4))), [(150, 172, a + .42, .9), (330, 176, a + .5, 1.), (cxx := 118, 176, a - .5, .4)], cxx - round(9 * float(ease((u - .45) / .5))))
    xa = 58 + STEP * a; way = lambda q: float(np.mean(np.interp(q + np.linspace(-.15, .15, 7), (-1, 0, 1, a + 1), (-104, -20, 64, 64 + (xa - 64) / (a - 1) * a))))   # he comes in from the left, where c4_poles has just shown the empty bank; slower on the wood
    rings = [(way(q) - 6, 212, q, .25) for q in (1.3, 1.62, 1.94, 2.26)]
    if s < a:
        x = way(s); k = x / 9 % 4; on = float(ease((x - 74) / 24)); dip = 2 * on * (.6 + .4 * np.sin(s * 2 * np.pi * STEP / 18)); roll = 4 * on * np.sin(s * 4.2); q = s - .10; deg = 3 * on * np.sin(q * 4.2 + 2.2); y = SOLE + 1 if x < 76 else ptop(x, dip) + 1; pose, sink = ('phone_balance', int(k * 2) / 2), 0
        dx = key(s, (0, 14), (.3, 14), (a, -6)); sw = -4 * on * np.sin((s - .3) * 4.2); hx, hy = x - 5, y - 78
    else:
        q = s - b; f = s >= up_; xs = xa + 6; x = xs + 5 * float(ease(q / .5)) + STEP * 1.25 * max(0, s - go) - STEP * 1.25 * max(0, s - 7.72); roll = 30 * np.cos(5.6 * q) * np.exp(-1.5 * q) if q < 2.6 else 0; roll += 5 * np.sin((s - go) * 4) * (s > go); knee = .92
        dip = 3 + 2 * np.sin(5 * q) * np.exp(-q) + 4 * float(ease((q - knee + .08) / .1)) * np.exp(-2.2 * max(0, q - knee)) - 1.5 * float(ease((s - up_) / .4)); y = ptop(x, dip) + 1; rings += [(xs - 24, 214, b - .2, 1.), (xs + 34, 213, b - .05, .8), (xs + 4, 214, b + knee, 1.), (xs + 40, 214, b + knee + .1, .7), (xs - 6, 213, up_ + .1, .4)] + [(xs + 47 * z, 213, go + z, .25) for z in (.4, .8, 1.2)]
        dx = key(s, (b, -6), (8, 34)); sink = 0; deg = 0
        if q < knee:   # back, the arm goes up; forward, the arm goes down; back again, and the knees give
            deg = key(q, (0, -15), (.10, -18), (.38, 15), (.46, 16), (.70, -9), (knee, -2)); pose = ('phone_balance', 0 if q < .2 else 1 if q < .28 else 2 if q < .54 else 3 if q < .64 else 0); sink = round(key(q, (0, 0), (.5, 0), (.68, 4), (knee, 17)))
        elif s < up_: pose = ('phone_crouch', 'alone' if s < up_ - .75 else 'look'); deg = 2.4 * damp(q - knee, 9, 3); x += 4
        elif s < go: sink = round(key(s, (up_, 18), (up_ + .1, 14), (go, 0))); pose = ('phone_balance', 1); deg = 4 * np.sin((s - up_) * 7) * (1 - (s - up_) / (go - up_))
        elif s < 7.72: pose = ('phone_balance', int((x - xs - 5) / 9 * 2 + 2) / 2 % 4); deg = 3 * np.sin((s - go) * 4 + 2.2)
        else: pose = ('phone_balance', 1); sink = round(2 * float(ease((s - 7.74) / .15)))
        cr = pose[0] == 'phone_crouch'; lean = np.tan(np.radians(deg)); hx, hy = (x + 3, y - 48) if cr else (x - 5 - 77 * lean, y - 78 + sink); sw = 11 * np.cos(5.6 * (q - .28)) * np.exp(-1.2 * q) if q < 3 else 3 * np.sin((s - go) * 4)
    dx = round(dx); X = x - dx; L = Layer(); wx = X - 13 + sw * .5; ed = bool(x - 13 < 91); line_(L, [(hx - dx, hy), (hx - dx - 4 + sw * .35, hy + 26), (X - 13 + sw, y - 14), (wx, SOLE + 1 if ed else 219)] + [(X - 40, SOLE), (X - 70, SOLE + 1)] * ed); rings += [(x - 13, 219, int(s / .9) * .9, .15)] * (not ed)
    him = PW.him(*PW.gait('phone_walk', x + 104), x=round(X), dy=SOLE + 1 - PW.FEET) if s < a and x < 70 else man(pose, X, y, deg, sink)   # on the bank he just walks
    return hollow(s, dx, [him, L], (), rings, roll, dip, 1. if s < a else 1.8)

W0 = (374, 112)   # where the cord goes into the water, seen from above
def _trees(): return (compose(PW.woods_parts(2450, .60, -20))[::-1] * .8).astype(np.uint8)
def _face(lid, dx, dy, brow, mouth, nod): return flip(lift(wren.phone_front(lid, -dx, dy, brow, mouth, 1, 0, nod), 109, -42))   # his mirror image in the water: the only place where he may be mirrored
def _log():   # the edge of the trunk under his feet, from above
    L = Layer(); a, b, f = (q[60:60 + L.m.shape[0], 50:50 + L.m.shape[1]] for q in once(_bigbark)); v = L.yy - 244 - 2 * np.sin(L.xx / 40); k = v > 0; L.put(k, 'wood2', np.clip(.20 + .010 * v + .09 * a, .05, .5)); L.put(k & (b > .4), 'grass', .36); L.put(k & (v < 1.5), 'fog2', .7); return L
def above(t, face, at=0, tight=0., wild=1., rings=(), glint=0.):   # from above: his face on the black water, the cord goes down through it. at = px the face has come nearer (up), tight 0 slack .. 1 drawn tight, glint 0..1
    hi, lo, push = ripple(rings, t, .72); y_ = YY[:, :1]; w = np.sin(y_ * .115 - t * 1.1) + .5 * np.sin(y_ * .27 + t * 1.7); xs = np.clip(XX.astype(int) + np.round((1.3 + 2.4 * wild) * w * (.55 + .0025 * y_) + 1.1 * np.sin(y_ * .9 - t * 2.6 + XX * .013)).astype(int) + push * 2, 0, W - 1); ys = np.clip(YY.astype(int) + np.round((.8 + wild) * np.sin(y_ * .2 + t * 1.4)).astype(int), 0, H - 1)
    im = over(once(_trees), [(place(once(_face, *face), 0, at), 0, 0, .74)])[ys, xs].astype(np.float32); d = np.clip(np.hypot((XX - 236) / 250, (YY - 120) / 170), 0, 1); q = im * np.array((.62, .74, .80)) * (.92 - .40 * d)[..., None] + DEEP * 1.1
    s_ = np.sin(XX * .040 + np.sin(y_ * 1.3) * 8 + t * .6) * np.sin(XX * .017 - t * .4 + y_ * 1.7); z = YY.astype(int) * 7 % 5 < 2; k = (s_ > .84 - .08 * wild) & z; q[k] = q[k] * .62 + np.array((20, 38, 48)); k = (s_ < -.88 + .08 * wild) & ~z; q[k] = q[k] * .45 + DEEP * .6   # the water breaks the picture: lines of sky, lines of black
    x, y = W0; U = Layer(); g = 1 - tight; line = [(x, y), (x + 12 + 16 * g, y + 26), (x + 18 - 8 * g, y + 54), (x + 24 + 6 * g, y + 84)]; m = _on2(U.line(wren.crv(line, False), 2)) & (BAYER > (YY - y) / 105); q[m] = q[m] * .2 + np.array((1, 4, 8)); e = sh(m, -1, 0) & ~m; q[e] = q[e] * .6 + np.array((26, 48, 58))   # under water it is only a dim line that goes down and down
    if glint > 0:   # something small, like brass
        v = min(1., glint * 1.3); gx, gy = x + 26, y + 82; B = ((0, 0, 1.), (1, 0, .9), (0, 1, .8), (2, 0, .55), (0, 2, .5), (3, 0, .35), (3, 1, .3), (0, 3, .3), (1, 3, .22), (2, 3, .2))
        for a, b, u in B[:3 + int(7 * glint)]: q[gy + b, gx + a] = q[gy + b, gx + a] * (1 - v * u) + np.array((240, 186, 96)) * v * u
    q[lo] *= .6; q[hi] = q[hi] * .8 + np.array((44, 72, 84)); img = np.clip(q, 0, 255).astype(np.uint8); C = Layer()
    if glint > 0: img = P.bloom(img, x + 27, y + 83, 11, (200, 130, 50), .30 * glint, 3)
    f = 221 + at + face[5]; m = _on2(C.line(wren.crv([(286, f), (304 + 10 * g, f + 2 + 14 * g), (344 + 8 * g, 168 + 10 * g), (x, y)], False), 1))[ys, xs]; img[m] = (4, 9, 15); e = sh(m, -1, 0) & ~m; img[e] = (30, 54, 66)
    q = C.line(wren.crv([(x, y), (x + 34, y - 26 + 22 * g), (x + 78, y - 62 + 16 * g), (x + 130, y - 104)], False), 3); C.put(wren.sh(q, 0, -1) & ~q, 'fog1', .9); C.put(q, 'void', .4); return over(img, [(C, 0, 0, 1.), (once(_log), 0, 0, .8)])
def _on2(k): return k[PAD:PAD + H, PAD:PAD + W]
def c4_below(t, T, c):   # his own face in the water; two pulls; something glints; the cord is free
    s = t * 6.5 / T; a, b = 2.15, 4.25; p1 = 1.5
    if s < a:
        j = float(ease((s - p1) / .10)); q = max(0, s - p1); face = ('calm', 3, 3, 'calm', 'calm', 0) if s < .75 else ('half' if .75 <= s < .84 else 'calm', 7, -1, 'uneasy', 'calm', 0) if s < p1 + .06 else ('wide', 6, 0, 'terrified', 'press', 6)
        return above(s, face, round(-4 - 12 * j + 5 * float(ease((q - .3) / .4))), j, .25 + 1.3 * j * np.exp(-q), [(*W0, .1, .3), (*W0, .95, .3), (*W0, p1, 1.), (*W0, p1 + .14, 1.)])
    if s < b:   # the first pull has turned him round; the second one brings him to his knees, right over the water
        q = s - a; p2 = .92; f = q >= .40; j = float(ease((q - p2) / .12)); e = float(ease((q - p2 - .1) / .9)); dx = round(34 - 10 * q / (b - a)); dip = 3 + 4 * float(ease((q - .36) / .1)) * np.exp(-1.5 * max(0, q - .4)) + 3 * j; roll = -10 * float(ease(q / .3)) + 9 * damp(q - .4, 6, 1.6) - 14 * j - 6 * e
        x = 249 - 6 * float(ease(q / .3)) - 5 * j; y = ptop(x, dip) + 1; pose, deg, sink, h = (('phone_stumble', 0 if q < .12 else 1), 9 * float(ease(q / .2)), round(7 * float(ease((q - .16) / .22))), (70, 292)) if not f else (('phone_fallen',), 1 + 8 * j + 5 * e, 0, (62, 334))
        L0 = once(_man, tuple(pose), round(deg), int(sink)); m = MATS['metal']; z = np.argwhere(L0.m[:, :L0.m.shape[1] // 2] == m); lx = z[:, 1].min(); z = z[z[:, 1] < lx + 7]; hx, hy = lx - PAD + round(x) - 240 + 2, z[:, 0].max() - PAD + round(y) - PW.FEET - 8   # where his receiver is just now
        X = hx - dx; wx = X - 26 - 4 * j; L = Layer(); k = L.line([(X, hy), (wx, 224)], 1); L.put(sh(k, -1, 0) & ~k, 'fog1', .9); L.put(k, 'void', .2)
        return hollow(s, dx, [man(pose, x - dx, y, deg, sink), L], (), [(wx + dx, 224, a + z_, w_) for z_, w_ in ((-.3, 1.), (.1, .5), (p2, 1.), (p2 + .16, 1.), (p2 + .5, .6))] + [(x - 34, 214, a + .42, 1.), (x + 30, 214, a + .44, .8)], roll, dip, 2.)
    q = s - b; free = 1.42; g = float(ease((q - .42) / .25)) * (1 - float(ease((q - .95) / .22))); j = 1 - float(ease((q - free) / .22)); lid = 'shut' if 1.62 < q < 1.72 else 'wide' if q < free else 'calm'
    return above(s, (lid, 7 if q > .3 else 4, 3 if q > .3 else 0, 'terrified' if q < free + .3 else 'uneasy', 'press', 10), round(-26 + 10 * float(ease((q - free - .1) / .5))), j, 1.1 * np.exp(-1.6 * q) + .7 * float(ease((q - free) / .1)) * np.exp(-2 * max(0, q - free)), [(*W0, b - .5, 1.), (*W0, b + free, .9), (*W0, b + free + .15, .4)], g)

def c4_over(t, T, c):   # two steps, the jump, down on one knee; he looks back; the water closes and is smooth
    s = t * 3.2 / T; r0, j0, j1 = .22, .64, 1.08; x0, xj, xl = 292, 334, 434
    if s < r0: x, pose, sink, h = x0, ('phone_balance', 1), round(9 * float(ease(s / .16))), 0
    elif s < j0: u = (s - r0) / (j0 - r0); x = x0 + (xj - x0) * u; pose, sink, h = ('phone_run', int(u * 4 + 2) % 8), 0, 0
    elif s < j1: u = (s - j0) / (j1 - j0); x = xj + (xl - xj) * u; h = 84 * u * (1 - u); sink = 0; pose = ('phone_run', 7 if u < .8 else 0)
    elif s < j1 + .07: x, pose, sink, h = xl, ('phone_run', 1), 9, 0
    elif s < 1.72: x, pose, sink, h = xl + 3, ('phone_crouch', 'alone' if s < 1.45 else 'left'), 0, 0
    else: x, pose, h = xl + 3, ('phone_stand', 'look' if s < 2.85 else 'right'), 0; sink = round(12 * (1 - float(ease((s - 1.72) / .28))))
    fly = j0 <= s < j1; dip = 3 * (s < j0) + 6 * float(ease((s - j0 + .08) / .08)) * np.exp(-3 * max(0, s - j0)) * np.cos(9 * max(0, s - j0)); roll = 4 * np.sin(s * 5) * (s < j0) + 16 * damp(s - j0, 7, 1.5); gy = ptop(x, dip) + 1 if s < j0 else (ptop(xj, 5) + 1) * (1 - min(1, (s - j0) / (j1 - j0))) + SOLE * min(1, (s - j0) / (j1 - j0)); y = gy - h
    dx = round(key(s, (0, 66), (.3, 70), (1.25, 118), (3.2, 112))); X = x - dx; off = {'phone_run': (3, -77 + (1, 3, 0, -3)[pose[1] % 4] if len(pose) > 1 and pose[0] == 'phone_run' else -77), 'phone_crouch': (3, -48), 'phone_stand': (-11 if s < 2.85 else -7, -79), 'phone_balance': (-6, -78)}[pose[0]]; hx, hy = X + off[0], y + off[1] + sink
    lag = key(s, (0, x0 - 14), (.35, x0 - 10), (1.25, 372), (1.9, 380), (3.2, 380)); L = Layer(); wy = 219; land = x > 404
    line_(L, [(hx, hy), (hx - 5, hy + 30), (X - 16, y - 8 - 6 * fly), (lag - dx, wy)] if not land else [(hx, hy), (hx - 5, hy + (24 if pose[0] == 'phone_crouch' else 46)), (X - 18, SOLE - 1), (405 - dx, SOLE + 1), (398 - dx, SOLE + 10), (lag - dx, wy)])
    return hollow(s, dx, [man(pose, X, y, 3 * damp(s - j1 - .07, 10, 4) if pose[0] == 'phone_crouch' else 0, sink), L], (), [(x0 + 4, 214, .1, .4), (xj - 2, 215, j0 - .05, .8), (380, 219, 1.2, .4)], roll, dip, .5 + 1.3 * (1 - float(ease((s - 1.) / 1.6))))

# ---------------------------------------------------------------- chapter 10: how tall she is, and what lies at pole 41
FT, SHX, BAX = 84, 468, 64   # length of her foot; where her left shoe stands on the right bank and her bare right foot comes down on the left one (ankle, world x)
def giant(t, shoe, bare, bx):   # her legs and the end of the skirt, walking left. shoe, bare = (ankle x, sole y, pitch) on the screen; bx = her hip, far above the picture
    import dialop; L = Layer(); an = []
    for kind, (x, y, a) in ((0, bare), (1, shoe)):   # the bare foot is the far one
        if not -90 < x < W + 90: an.append((x, y - 24)); continue
        G = Layer(); q = dialop.foot_side(G, W - x, y, FT, a, bool(kind)); G = flip(G); ax, ay = W - q[0], q[1]; an.append((ax, ay)); u = (bx - ax) / (ay + 300); m = 'coat' if kind else 'pale'
        k = G.poly([(ax - 10, ay + 3), (ax + 11, ay + 3), (ax + 14 + u * 110, ay - 110), (ax - 14 + u * 110, ay - 110)]) & (G.m == 0); G.put(k, m, .40 if kind else .46); G.put(k & ~sh(k, 4, 0), m, .60); G.put(k & ~sh(k, -4, 0), m, .28); G.put(wren.grow(k) & ~k & (G.m == 0), 'void', .2); L = merge(L, G)
    (xl, yl), (xr, yr) = sorted(an); yl, yr = yl - 13, yr - 13; X, Y = L.xx, L.yy; e = lambda x, y, o: x + o + (bx + 2.4 * o - x - o) * np.clip((y - Y) / (y + 300), -.1, 1)
    l, r = e(xl, yl, -24), e(xr, yr, 26); u = np.clip((X - xl) / max(40, xr - xl), 0, 1); f = (X - l) / np.maximum(1, r - l); d = xr - xl
    hem = yl + (yr - yl) * u - min(58, .17 * d) * (4 * u * (1 - u)) ** .7 + 2.2 * np.sin(f * 31 + t * 1.6) + 1.2 * np.sin(f * 67); k = (X > l) & (X < r) & (Y < hem)
    g = f + .012 * np.sin(Y / 46 - t * 1.5); v = (g * 13 + .30 * np.sin(g * 23)) % 1; s = .50 + .24 * np.cos(2 * np.pi * v) - .16 * (f > .72) - .10 * np.clip((Y - hem + 20) / 20, 0, 1)   # heavy box pleats, wet at the hem
    L.put(wren.grow(k) & ~k, 'void', .15); L.put(k, 'near', np.clip(s, .08, .9)); L.put(k & (v < .06), 'void', .3); L.put(k & (Y > hem - 2), 'fog3', .62); L.put(k & (X < l + 2), 'fog3', .66); return L, (xl, xr)
def c10_stride(t, T, c):   # low over the water: one step from bank to bank, and he is small under it
    import hunt; s = t * 3.6 / T; dn, off = 2.2, 2.62; dx = round(key(s, (0, 40), (3.0, -8), (3.6, -10)))   # dn = the bare foot is down, off = the shoe leaves the right bank
    q = np.clip((s + .15) / (dn + .1), 0, 1); w = q + .5 * q * (1 - q) * (2 * q - 1) * -1; bx_ = 660 + (BAX - 660) * float(ease(w)); lift_ = 104 * np.sin(np.pi * np.clip(q, 0, 1) ** 1.45) ** .8 if s < dn - .05 else 0
    bare = (bx_ - dx, 189 - lift_, key(s, (0, 28), (1.15, 14), (1.9, -13), (dn - .05, -11), (dn + .22, 0)))
    z = max(0., s - off); shoe = (SHX - 210 * float(ease(z / 1.5)) - dx, 193 - 62 * float(ease(z / 1.05)), key(s, (0, 0), (1.0, 0), (off, 30), (3.6, 20)))
    L, (xl, xr) = giant(s, shoe, bare, key(s, (-1.2, 640), (dn + .3, 262), (4.6, 40)) - dx); hit = max(0., s - dn)
    x = 212 - 72 * s / 3.6 - 4 * np.sin(s * 5); dip = 2 + 3 * float(ease(hit / .1)) * np.exp(-2.4 * hit) * np.cos(8 * hit); y = ptop(x, dip) + 1; C = hunt.cordline(Layer(), x - dx - 56, y - 29, 150, 0)
    F = Layer(); rings = [(98, 214, dn + .02, 1.), (150, 232, dn + .10, 1.), (150, 232, dn + .55, .9), (270, 238, dn + .22, 1.), (386, 226, dn + .30, .8), (x - 30, 214, 0, .4)] + [(212 - 72 * a / 3.6 - 30, 214, a, .45) for a in (.7, 1.45, 2.9)]
    for i, a in enumerate((.05, .16, .30, .46, .64)):   # water runs off the shoe and drops
        b = off + a; x0, y0 = SHX - 210 * float(ease(a / 1.5)) - 30 + 9 * (i % 3), 196 - 62 * float(ease(a / 1.05)); g = s - b; yy = y0 + 210 * g * g; hx = x0 - dx
        if g > 0 and yy < 222: F.put(F.rect(round(hx), round(yy) - 3, 1, 4), 'fog1', .95)
        if x0 < 400: rings.append((x0, 222, b + ((222 - y0) / 210) ** .5, .35))
    img = hollow(s, dx, [L, man(('phone_fallen',), x - dx, y), C], [F], rings, 4 * np.sin(s * 5) + 8 * damp(hit, 7, 1.6), dip, 1.1 + 1.2 * np.exp(-1.5 * hit) * (hit > 0), cord=False)
    a = .34 * np.clip((XX - xl + 40) / 60, 0, 1) * np.clip((xr + 40 - XX) / 60, 0, 1) * np.clip((YY - SHORE) / 8, 0, 1); return (img * (1 - a)[..., None]).astype(np.uint8)   # her shadow goes over the water

@cached
def _stump():   # close: what is left of pole 41 on the bank, its roots go down into the water
    L = Layer(); r = np.random.default_rng(4); f = blobs(L.m.shape, 9, 14, 2); g = streaks(L.m.shape, 61, 4, 17); X, Y = L.xx, L.yy
    k = (Y + .62 * X < 128 + 8 * np.sin(X / 17) + 3 * np.sin(X / 5)); L.put(k, 'near', np.clip(.40 + .10 * f + .06 * g, 0, 1)); L.rim(k, 0, 1, .22, 0); L.put(k & (Y + .62 * X < 84 + 9 * f), 'grass', np.clip(.40 + .08 * g, 0, 1))
    def root(p, r0, r1):   # round, thinner and thinner, light from above left
        q = np.array(wren.crv(p, False)); n = 160; q = np.stack([np.interp(np.linspace(0, len(q) - 1, n), np.arange(len(q)), z) for z in q.T], 1); D, V = np.full(X.shape, 9., np.float32), np.zeros(X.shape, np.float32)
        for i, (a, b) in enumerate(q): w = r0 + (r1 - r0) * (i / n) ** .7 + .9 * np.sin(i * .11); d = np.hypot(X - a, Y - b) / w; c = d < D; D[c] = d[c]; V[c] = ((Y - b) * .8 + (X - a) * .6)[c] / w
        k = D < 1; L.put(wren.grow(k) & ~k, 'void', .2); L.put(k, 'near', np.clip(.52 - .26 * V + .10 * g + .05 * f, .1, .95)); L.put(k & (V < -.72), 'fog3', .66)
    for p, a, b in (([(100, 84), (190, 30), (300, 26), (392, 78)], 8, 2), ([(96, 92), (180, 60), (262, 70), (312, 130)], 10, 2), ([(60, 104), (50, 160), (80, 214), (70, 292)], 13, 5), ([(96, 100), (150, 92), (190, 116), (204, 190)], 11, 2), ([(84, 106), (124, 140), (146, 180), (150, 250)], 12, 3)): root(p, a, b)
    c = (X // 5).astype(int); j = np.random.default_rng(12).integers(0, 22, 200)[c % 200]; top = 24 + j + (X % 5) * 1.4 + .30 * np.abs(X - 76); hw = 32 + np.maximum(0, Y - 74) ** 1.5 * .09; v = (X - 84) / hw; k = (np.abs(v) < 1) & (Y > top) & (Y < 112 + 5 * np.sqrt(np.clip(1 - v * v, 0, 1)))   # it broke off: long splinters
    L.put(wren.grow(k) & ~k, 'void', .2); L.put(k, 'wood2', np.clip(.44 - .22 * v + .12 * g, .05, .8)); L.put(k & (Y < top + 10 + 8 * f), 'wood2', np.clip(.72 - .14 * v + .12 * g, 0, 1)); L.put(k & (X % 5 < 1) & (Y < top + 26), 'void', .3); L.put(k & (f > .7) & (Y > 62), 'grass', np.clip(.40 - .1 * v, 0, 1)); return L
def pool(t, rings, wild):   # black water from above with the wood in it -> float picture, and where each pixel looks (for what lies under it)
    hi, lo, push = ripple(rings, t, .6); y_ = YY[:, :1]; w = np.sin(y_ * .115 - t * 1.1) + .5 * np.sin(y_ * .27 + t * 1.7); ox = np.round((.7 + 2.6 * wild) * w * .8 + .5 * np.sin(y_ * .5 - t * 2.2)).astype(int) + push * 2; oy = np.round((.5 + wild) * np.sin(y_ * .2 + t * 1.4)).astype(int)
    xs, ys = np.clip(XX.astype(int) + ox, 0, W - 1), np.clip(YY.astype(int) + oy, 0, H - 1); q = once(_trees)[ys, xs].astype(np.float32) * np.array((.42, .52, .58)) + DEEP
    s_ = np.sin(XX * .040 + np.sin(y_ * 1.3) * 8 + t * .6) * np.sin(XX * .017 - t * .4 + y_ * 1.7); k = (s_ > .86 - .08 * wild) & (YY.astype(int) * 7 % 5 < 2); q[k] = q[k] * .62 + np.array((20, 38, 48)); return q, xs, ys, hi, lo
def _buckle():   # 0 nothing, 1 dark edge, 2 brass, 3 its lit side: a small square buckle with its pin, lying a little askew
    x, y = XX - 240, YY - 134; u, v = x + .22 * y, y - .12 * x; o = np.maximum(np.abs(u) - 7, 0) ** 2 + np.maximum(np.abs(v) - 5, 0) ** 2; fr = lambda e: ((o < (6 + e) ** 2) & (o > (2.6 - e) ** 2) | (o == 0) * 0 > 0) | ((np.abs(v) < 1.2 + e) & (u > -12) & (u < 7 + e))
    k = fr(0); return np.where(k, np.where(~sh(k, 1, 1) | ~sh(k, 0, 1), 3, 2), np.where(fr(1.3), 1, 0)).astype(np.uint8)
def spark(img, x, y, g, r=26):   # brass catches the light: a small star and its warm bloom, g 0..1
    if g <= .02: return img
    img = P.bloom(img, x, y, r, (230, 156, 60), .55 * g, 4); n = round(r * .42 * g)
    for i in range(-n, n + 1): v = (1 - abs(i) / (n + 1)); [img.__setitem__((yy, xx), (img[yy, xx] * (1 - v) + np.array((255, 226, 150)) * v).astype(np.uint8)) for yy, xx in ((y, x + i), (y + i, x))]
    return img
def c10_glint(t, T, c):   # the rings go to sleep between the roots; something small lies there, and once it shines
    s = t * 2.4 / T; wild = 1.1 * np.exp(-2.2 * s); g = key(s, (.7, 0), (1.15, 1), (1.45, .75), (1.7, 1), (2.3, .12)); q, xs, ys, hi, lo = pool(s, [(420, 190, -.9, 1.), (420, 190, -.35, 1.), (300, 200, -.2, .7)], wild)
    B = once(_buckle)[ys, xs]; v = .40 + .60 * g
    for n, col in ((1, (30, 20, 16)), (2, (196, 126, 48)), (3, (255, 208, 112))): q[B == n] = q[B == n] * (1 - v) + np.array(col) * v
    q[lo] *= .6; q[hi] = q[hi] * .8 + np.array((44, 72, 84))
    img = np.clip(q, 0, 255).astype(np.uint8); img = over(img, [(once(_stump), 0, 0, .95)]); return spark(fog(img, s + 9, .25, 0), 230, 125, g, 34)

@cached
def _lens(): L = Layer(); trunk(L, 240, -PAD, H + PAD, 62, 'near', 55, .30, -1, 5); return L
def c11_water(t, T, c):   # nobody. We come nearer: only what is close to us moves aside; for a moment, brass
    a = float(ease(t / T)) * .55 + .45 * t / T; b = c.off(108) + .35; g = key(t, (b, 0), (b + .35, 1), (b + .65, .7), (b + .85, 1), (b + 1.35, 0)); x, y = 108, 217
    img = spark(hollow(t, 10, calm=.35, cord=False, reeds=False), x - 10, y, g, 24); F = once(_front); L = place(F, -OX - 10 - round(4 + 30 * a), round(14 * a)); R = place(F, -OX - 10 + round(4 + 30 * a), round(14 * a)); m = PAD + W // 2; L.m[:, m:] = 0; R.m[:, :m] = 0
    return over(img, [(L, 0, 0, .8), (R, 0, 0, .8), (place(once(_lens), round(-222 - 62 * a), 0), 0, 0, .55), (place(once(_lens), round(226 + 54 * a), 0), 0, 0, .55)])
