import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../06_pole_41', '../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# All shots of Whistler Part 1. The lamps stand on OUR side of the road, so everybody's shadow stands big on the wall and overtakes him after each lamp. The Whistler is only ever a shadow.
import wren, face as F, woods as G, shadow as S, body as B
from functools import lru_cache
from PIL import ImageFilter
from engine import light as V
from face import P_, E_, D_, lid, mood, breath, flick, go, bump
from two import paste
# shares of T
STOP = .42                 # open: he stands still, the big shadow doesn't
SECOND = .62               # lamps: the second shadow comes in
NEAR = .55                 # ear: the brim slides over his face
CLOSE = .52                # hand: the fingers close
LAMP = 340                 # way from lamp to lamp at zoom 1

# ---------------------------------------------------------------- the wall: painted once for every zoom, lit anew in every frame
TOP, BASE = 92, 322
def _per(x, P): return lambda n, o=0.: np.sin(x * 2 * np.pi * n / P + o)   # waves that close over one round of the wall
def _damp(x, y, z, P):   # 0..1 where the wall is damp: it rises from the ground and runs down from the coping
    p = _per(x, P); n = .55 * p(5, 1.3) + .40 * p(13, .4) + .22 * p(31, 2.); return np.clip(1.4 * (np.exp(-np.maximum(BASE - y, 0) / (np.maximum(34 + 34 * n, 4) * z)) - .30) + .9 * np.clip(p(9, 2.2) + .6 * p(23) - .75, 0, 1) * np.exp(-np.maximum(y - TOP, 0) / (60 * z)), 0, 1) * (y >= TOP) * (y < BASE)
def _pool(x, y, z, P):   # 0..1 where water stands on the road
    p = _per(x, P); d = (y - BASE - 108 - 5 * p(2, 1.)) / 17.; e = (y - BASE - 47) / 5.; n = .35 * p(11, y * .13) + .22 * p(23, y * .3) + .15 * p(47, 1. - y * .2); return np.clip(np.maximum(.62 + .75 * p(3, .4) + n - d * d, .10 + .8 * p(5, 2.6) + n - e * e) * 4, 0, 1) * (y > BASE + 38)
@cached
def _wall(z):
    P = round(680 * max(z, .5) / 20) * 20; L = Layer(P, H); r = np.random.default_rng(11); per = lambda n: L.xx * 2 * np.pi * n / P; bh, bw = max(3, round(8 * z)), round(P / round(P / (20 * z)))
    row = np.floor((L.yy - TOP) / bh); col = (L.xx + (row % 2) * bw / 2) % P; b = np.floor(col / bw); v = np.random.default_rng(5).random((200, 400))[row.astype(int) % 200, b.astype(int) % 400]
    k = (L.yy >= TOP) & (L.yy < BASE); L.put(k, 'wood2', np.clip(.64 + .10 * (v - .5) + .05 * streaks(L.m.shape, 4, 3, 9), 0, 1)); seam = ((L.yy - TOP) % bh < 1) | (col % bw < 1); L.add(k & seam, -.17); L.add(k & sh(seam, 0, 1) & ~seam, .06)
    n = np.sin(per(3)) * np.sin(L.yy / (31 * z)) + .6 * np.sin(per(7) + L.yy / (17 * z)) + .35 * np.sin(per(19) + 2) * np.sin(L.yy / (9 * z) + 1); q = k & (n > .95); L.put(q, 'wood2', np.clip(.70 + .05 * blobs(L.m.shape, 8, 9), 0, 1)); L.add(q & ~sh(q, 0, -1), -.14)   # old plaster
    for x in range(20, P, round(97 * z) + 9): w = r.integers(2, 5) * max(1, round(z)); h = r.integers(30, 90) * z; L.add(L.rect(x, TOP, w, h) & k, -.13)      # rain marks under the coping
    L.add(k & (L.yy > BASE - 16 * z - 5 * np.sin(per(9))), -.10); c = L.rect(-PAD, TOP - 7, P + 2 * PAD, 8); L.put(c, 'metal', .58 + .05 * streaks(L.m.shape, 9)); L.add(c & (L.yy < TOP - 5), .14); L.add(L.rect(-PAD, TOP + 1, P + 2 * PAD, 2), -.2)
    for x in range(0, P, 170): Q = Layer(); foliage(Q, [(135 + a, TOP + b, 15, 9 + 5 * (a == 6)) for a, b in ((-16, -4), (14, -2), (6, 9))], 'leaf', x, base=.42, amp=.3); G.paste(L, Q, x - 135 + int(r.integers(-30, 30)), P)
    k = L.m == MATS['wood2']; brick = k & ~(q | sh(q, 1, 1) | sh(q, -1, -1)); q = np.random.default_rng(23); N = blobs(L.m.shape, 31, max(3, round(5 * z)), 2); chip = brick & (N > .86) & (seam | sh(seam, 0, 1) | sh(seam, 1, 0) | (N > .96)); L.add(chip, -.20); L.add(k & sh(chip, 0, 1) & ~chip, .10)   # broken edges; none in the plaster, there holes look like faces
    L.add(k & (np.random.default_rng(6).random((200, 400))[row.astype(int) % 200, b.astype(int) % 400] > .93) & ~seam, -.13)   # here and there a brick burnt darker
    for i in range(5):   # cracks: they climb from the ground or fall from the coping
        x = P * (i + q.uniform(.25, .75)) / 5; up_ = i % 2; y = BASE if up_ else TOP + 2; c = []
        for _ in range(int(q.integers(9, 17))): c.append((x, y)); x = np.clip(x + q.normal(0, 5 * z), 4, P - 4); y = y + (-1 if up_ else 1) * q.uniform(4, 9) * z
        g = L.line(c, 1) & k; L.add(g, -.30); L.add(sh(g, 1, 1) & k & ~g, .08); j = len(c) // 2; g = L.line([c[j], (c[j][0] + 9 * z, c[j][1] + 7 * z), (c[j][0] + 12 * z, c[j][1] + 16 * z)], 1) & k; L.add(g, -.24)
    L.add(k, -.12 * _damp(L.xx, L.yy, z, P)); L.add(k & (blobs(L.m.shape, 44, round(16 * z), 2) > .55), -.05)   # damp, soot
    p = L.yy >= BASE; L.put(p, 'road', np.clip(.66 + .05 * streaks(L.m.shape, 14, 3, 12), 0, 1)); L.add(p & (L.yy < BASE + 2), -.3); L.add(p & (L.yy < BASE + 26) & (L.xx % round(P / round(P / (34 * z))) < 1), -.2)
    kb = (L.yy >= BASE + 26) & (L.yy < BASE + 33); L.put(kb, 'metal', .62); L.add(kb & (L.yy < BASE + 28), .14); L.put((L.yy >= BASE + 33), 'road', np.clip(.52 + .06 * streaks(L.m.shape, 15, 4, 16) - .0008 * (L.yy - BASE), 0, 1)); L.add((L.yy >= BASE + 33) & (L.yy < BASE + 36), -.2)
    kb = (L.yy >= BASE + 26) & (L.yy < BASE + 33); L.add(kb & (blobs(L.m.shape, 51, 4, 1) > .75), -.16); rd = L.yy >= BASE + 36; L.add(rd & (streaks(L.m.shape, 61, 1, 3, keep=.9) > 0), .10)   # chipped kerb, loose grit
    for i in range(4):   # cracks in the asphalt, flat because we see it from the side
        x, y = P * (i + q.uniform(.1, .9)) / 4, BASE + 40 + q.uniform(0, 60); c = []
        for _ in range(9): c.append((x, y)); x = np.clip(x + q.uniform(3, 14) * z, 4, P - 4); y = np.clip(y + q.normal(0, 4), BASE + 38, H - 4)
        g = L.line(c, 1); L.add(g, -.22); L.add(sh(g, 0, 1) & ~g, .07)
    for x in range(0, P, 24): Q = Layer(); tufts(Q, 126, 144, BASE + 1, 'grass', x, 3, 9, .4) if r.random() < .6 else None; G.paste(L, Q, x - 135, P)
    return L
@lru_cache(None)
def _wm(z):   # what it is, how light it is painted, which way it leans (twice), how open it lies to the night sky
    L = _wall(z); c = np.s_[PAD:PAD + H, PAD:L.m.shape[1] - PAD]; m, s = L.m[c], L.s[c]; y = np.arange(H)[:, None]; n = V.normals(np.hstack([s, s]) + .10 * np.sin(np.arange(2 * s.shape[1]) * 2 * np.pi * 9 / s.shape[1])[None] * np.sin(y / 23.), 5.); w = y < BASE
    ao = np.where(w, 1 - .55 * np.exp(-np.maximum(y - TOP, 0) / (9 * z)) * (y >= TOP) - .50 * np.exp(-np.maximum(BASE - y, 0) / (11 * z)), 1 - .60 * np.exp(-np.maximum(y - BASE, 0) / (5 * z)) - .55 * np.exp(-np.maximum(y - BASE - 33, 0) / 7) * (y >= BASE + 33))
    leaf = np.array(Image.fromarray(((m == MATS['leaf']) | (m == MATS['grass'])).astype(np.uint8) * 255).filter(ImageFilter.GaussianBlur(3))) / 255.; ao = ao * (1 - .55 * sh(leaf, 1, 3) * (m != MATS['leaf']))
    x = np.arange(m.shape[1])[None]; dm, wet = _damp(x, y, z, m.shape[1]), _pool(x, y, z, m.shape[1]); rough = V.ROUGH[m] + .22 * np.clip((s - .60) * 2, -1, 1) * (m == MATS['wood2']) * -1 + .10 * blobs(m.shape, 71, 7, 2); rough = np.clip(rough * (1 - .55 * dm), .2, 1); spec = V.SPEC[m] + .10 * dm   # worn bricks are smoother, damp ones shine
    return [np.hstack([q, q]).astype(q.dtype) for q in (m, s)] + [np.hstack([q, q]).astype(np.float32) for q in (rough, spec, wet)] + [n[0].astype(np.float32), n[1].astype(np.float32), np.hstack([ao, ao]).astype(np.float32)], m.shape[1]
@lru_cache(300)
def _cut(z, q, pose): return _paint(z, q, pose) if isinstance(q, tuple) else G.small(F.WREN + G.inspect.getsource(F.closer) + G.inspect.getsource(_paint) + G.inspect.getsource(_paint2) + repr(('free', z, q, pose)), lambda: _paint(z, q, pose))
def _paint(z, q, pose):
    old = wren.bmp                                                # eyes and pin are little hand-placed pictures: the same ones, enlarged in whole pixels
    def bmp(L, x, y, rows, key): h, w = len(rows), max(map(len, rows)); hh, ww = round(h * z), round(w * z); old(L, round(x * L.z + L.ox), round(y * L.z + L.oy), [''.join(rows[int((j + .5) * h / hh)].ljust(w, '.')[int((i + .5) * w / ww)] for i in range(ww)) for j in range(hh)], key)
    wren.bmp = bmp
    try: return _paint2(z, q, pose)
    finally: wren.bmp = old
def _paint2(z, q, pose):   # q: 0..63 walks, 100..107 runs, 200..205 runs towards us, -1 stands; body.key(...) = any pose of his skeleton
    if isinstance(q, tuple): L = F.closer(z, 135 - 118 * z, 340 - 363 * z, lambda: B.figure(*q, face=pose)); return tuple(x[PAD:, PAD:PAD + W].copy() for x in (L.m, L.s, L.e))
    L = F.closer(z, 135 - 118 * z, 340 - 363 * z, *(('_phone_run_front_free', q - 200, pose) if q >= 200 else ('_phone_run_free', q - 100, pose) if q >= 100 else ('_phone_walk_free', q / 8, pose) if q >= 0 else ('_standing_wide', pose))); return L.m[PAD:, PAD:PAD + W].copy(), L.s[PAD:, PAD:PAD + W].copy(), L.e[PAD:, PAD:PAD + W].copy()
def _spr(z, q, pose):   # his painted cut-out with its ground point: middle 135, soles 340
    m, s, e = _cut(z, q, pose); return m, s, e
@lru_cache(300)
def _shade(z, q, pose):   # his shadow on the wall: 1.3 times as big as he is
    m = _spr(z, q, pose)[0] > 0; ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0)); g = Image.fromarray(m[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1].astype(np.uint8) * 255); k = 1.3
    return np.array(g.resize((round(g.width * k), round(g.height * k)), Image.BILINEAR)) > 127, round((xs[0] - 135) * k), round((ys[0] - 340) * k)
def spring(t, t0, f=2.2, d=5.): g = max(0., t - t0); return float(np.exp(-d * g) * np.sin(2 * np.pi * f * g)) if g else 0.   # weight that swings past the stop and settles
def sway(arrs, foot, h, lean):   # a finished picture leaned by a few px from the hips up; his head stays whole
    if abs(lean) < .5: return arrs
    y = np.arange(arrs[0].shape[0]); d = np.round(lean * np.clip((foot - y - .35 * h) / (.35 * h), 0, 1)).astype(int); ix = np.arange(arrs[0].shape[1])[None] - d[:, None]; k = (ix >= 0) & (ix < arrs[0].shape[1]); ix = np.clip(ix, 0, arrs[0].shape[1] - 1)
    return [np.where(k, a[y[:, None], ix], 0).astype(a.dtype) for a in arrs]
def step_(z, way): n = 52 * z; return int(way % n / n * 64)     # which of 64 moments of his stride, after that much way
def run_(z, way): return 100 + int(way / (11.5 * z)) % 8        # which of the 8 frames of his run
def wren_at(img, me, near, light, dim=1., f=1., rim=1.):   # Wren in a side view. me = (screen x, zoom, body.key(...), pose), soles on row 340; near = x of the lamp, light = how much of it he gets; rim = lamp behind him: brighter edge
    a, b, e = _spr(*me[1:]); dx = int(round(me[0])) - 135; img = V.contact(img, me[0], 341, 27 * me[1], 6)
    a, b, e = (sh(q[:H], dx, 0) for q in (a, b, e)); k = a > 0; b0 = b; b = b * V.body(k, 5 * me[1], near, 150, .16 * light) + V.gloss(a, b, 5 * me[1], near, 60) * light * (e == 0); b = np.where(a == MATS['red'], np.minimum(b, b0 + .06), b); img[k] = RAMP[a, np.clip(np.floor(np.maximum(b * (.60 + .42 * light * f) * dim, e) * 8 + (BAYER - .5) * .2), 0, 7).astype(np.uint8)][k]
    r = k & ~sh(k, 0, 1); img[r] = np.minimum(255, img[r] * .5 + np.array((250, 190, 104)) * (.12 + .5 * light) * rim).astype(np.uint8); return img
def view(t, cam, z=1., me=None, him=(), li=1., dim=1., extra=None, own=True, lamp0=0., post=True, sky=True, leaf=True, on=lambda n: 1.):
    """me = (screen x, walker zoom, stride 0..63, -1 or body.key(...), pose); him = [(sprite, screen x, strength)] shadows on the wall; extra(mask) = more shadow; lamps stand at lamp0 + n * LAMP * z in the world; on(n) = how bright lamp n still burns"""
    D = LAMP * z; cam = float(cam); img = G.night(150, 300).copy() if sky else np.zeros((H, W, 3), np.uint8)
    if sky: G.slide(img, 0, cam * .18, 1., 150); img = G.fog(img, t, .5, -20, 200, 5); G.slide(img, 1, cam * .4 + 60, .95, 150)
    Q_, P = _wm(z); x0 = int(cam) % P; m, s, rough, spec, wet, nx, ny, ao = (q[:, x0:x0 + W] for q in Q_); hi = np.zeros((H, W), np.float32); streak = 0.; cut = np.zeros((H, W), np.float32); n0 = round((cam + 135 - lamp0) / D); lit = np.zeros((H, W), np.float32); light_me = 0.
    if extra is not None: dark = V.shadow(extra, H if z > 1.5 else BASE, 330); cut = np.maximum(cut, dark)
    for n in (n0 - 1, n0, n0 + 1):
        lx = lamp0 + n * D - cam
        if not -260 < lx < W + 260: continue
        R = 178 * max(.62, z ** .5); pool = np.clip(1.12 - np.hypot((XX - lx) / R, (YY - 205) / (1.05 * R)), 0, 1) ** .8 * .92; gp = np.clip(1.1 - np.hypot((XX - lx) / (R * 1.05), (YY - 352) / 88.), 0, 1) ** .8 * .9; pool = np.where(YY < BASE, pool, gp) * V.facing((nx, ny), lx, 40.) * on(n); M = np.zeros((H, W), bool)
        if me:
            off = me[0] - lx
            if own and abs(off) < 230: S.stamp(M, _shade(*me[1:]), me[0] + off * .42, BASE + 4)
            light_me = max(light_me, np.clip(1.15 - abs(off) / R, 0, 1) * on(n))
        soft = 1 - .97 * V.shadow(M, BASE)
        for q, x, a in him: N = np.zeros((H, W), bool); S.stamp(N, q, x, BASE + 4); N = V.shadow(N, BASE); cut = np.maximum(cut, N); soft = np.minimum(soft, 1 - .97 * a * N)
        if extra is not None: soft = np.minimum(soft, 1 - .97 * dark)
        if on(n) > .01: hi += V.shine((nx, ny), lx, 70., rough, spec) * soft * pool * (YY < BASE + 34); px = 135 + (lx - 135) * (1.7 if post else 1.); streak = streak + on(n) * np.exp(-np.abs(XX - px + 1.5 * np.sin(YY * .9 + 3 * np.sin(YY * .21))) / (4 + 9 * rough + .05 * np.maximum(YY - BASE, 0))) * np.exp(-np.maximum(YY - BASE - 34, 0) / 70) * (YY > BASE + 34)
        lit = np.maximum(lit, pool * np.where(YY < BASE, soft, np.where(YY < BASE + 8, .5 + .5 * soft, 1)))
    f = flick(t) * li; v = s * (.30 * ao + .98 * lit * (.45 + .55 * ao) * f) * dim; k = m > 0; img[k] = RAMP[m, np.clip(np.floor(v * 8 + (BAYER - .5) * .3), 0, 7).astype(np.uint8)][k]
    kd = V.METAL[m][..., None]; img = V.to_srgb(V.to_lin(img) + (V.steps(hi * li * dim * f * 1.5, 12)[..., None] * (V.HAZE * (1 - kd) + kd * V.to_lin(img) * 6)))   # each material its own shine
    if not post:   # close: the lamp is above the picture, its light falls through the air behind whoever stands in front
        for n in (n0 - 1, n0, n0 + 1): img = V.air(img, V.beam(lamp0 + n * D - cam, -40, .15 * on(n) * li * dim, 0., .50, 240., cut)) if -200 < lamp0 + n * D - cam < W + 200 and on(n) > .01 else img
    if leaf: img = G.leaves(img, t, 3, 5)
    img = V.mirror(img, BASE + 34, wet, 1.5, .34)   # puddles give back the wall, not him: a scrap of red coat in the water would look like something else
    if me:
        img = wren_at(img, me, lamp0 + n0 * D - cam, light_me, dim, f)
    img = V.air(img, streak * (.035 + .30 * wet) * li * dim * f) if np.ndim(streak) else img   # the road: damp all over, water in the hollows
    if post:
        for n in (n0 - 1, n0, n0 + 1):   # the lamp posts, close to us: they slide faster than the wall
            px = int(round(135 + (lamp0 + n * D - cam - 135) * 1.7))
            if -60 < px < W + 60: img = lamppost(img, px, z, li * dim * flick(t) * on(n), t, cut)
    return img
def lamppost(img, px, z, on, t=0., cut=None):
    w = max(2, round(3.2 * z)); img = img.copy(); a, b = max(0, px - w), min(W, px + w)
    if b > a: img[22:, a:b] = (9, 14, 22); img[22:, min(W - 1, max(0, px - w))] = (38, 52, 62)
    y, x = np.ogrid[:H, :W]; k = (np.abs(x - px) < 20 * z ** .5) & (y >= 14) & (y < 22); img[k] = (12, 18, 26); k = (np.abs(x - px) < 14 * z ** .5) & (y >= 22) & (y < 26); img[k] = np.array((30, 38, 48)) + np.array((225, 198, 128)) * min(1, on); return V.lamp(img, px, 24, 78, .5 * min(1, on), int(14 * z ** .5), t, cut)

# ================================================================ the shots on the wall
Z = 1.28; VW = 78.                                               # his size; his pace in px a second
def close_(t, T, stop, at_=0., pace=.36, fear=(.8, 1.), own=0.):   # the first picture, and the last: his face, and beside him on the wall a shadow in a hat. He stops; it walks on. at_ = px it is from where the first frame has it
    ts = stop * T; way = VW * min(t, ts); d = max(0, t - ts); a = go(t, ts, ts + .28); zz = (1.0, -54, 60); k = VW * t; hx = 66 + VW * pace * d + at_; bob = 3 * np.sin(k / 26 * np.pi); m = np.zeros((H, W), bool)
    S.stamp(m, S.whistler(1.16, round((k / 150 * 8) % 8 * 8) / 8, lean=30, head=round(4 + 3 * np.sin(k / 52 * np.pi)), reach=(96, 190 + round(4 * np.sin(k / 26 * np.pi))), curl=.25), hx, BASE + 196 + bob); e = m * 1.
    if own: o = np.zeros((H, W), bool); S.stamp(o, _shade(2.0, -1, 'look'), 14, BASE + 128); e = np.maximum(e, own * o)
    bg = view(t, way * .9, 2., None, extra=e, lamp0=205 + way * .9, li=1.25, leaf=False, post=False); b = round(2.4 * np.sin(way / 26 * np.pi) * (1 - a))
    w = spring(t, ts) if ts else 0; j = go(t, ts + .30, ts + .42) * (1 - .6 * go(t, ts + .5, ts + 1.1)) if ts else 0   # he stops: the head goes on a little, then the coat; the shadow moves without him: shoulders up
    return paste(bg, [(L, x, y + b, li) for L, x, y, li in act(scared(t, zz, 3 + 5 * a, fear[0] + (fear[1] - fear[0]) * a, 60, 236, .97, turn=4 * a), (7 * w - 2 * j, 2 * abs(w) + 2 * j), (4 * spring(t, ts + .06) if ts else 0, -4 * j))])
def open_(t, T): return close_(t, T, STOP)
def again(t, T):   # it comes out from behind him, to exactly where the first frame has it: it was there all the time
    return close_(t, T, 0., at_=round(-74 * (1 - go(t, .06 * T, .80 * T))) - VW * .36 * t, own=.6)
def startled(p, t, t0, a=1.):   # head first, then shoulders and elbows, then the knees; he stays half crouched
    h, s_, k = (go(t, t0 + d, t0 + d + w) for d, w in ((.02, .05), (.06, .07), (.10, .10))); o = 1 - .5 * go(t, t0 + .35, t0 + .8); p = B.add(p, head=2 * a * h, nod=4 * a * h * o, shrug=4 * a * s_ * o, lean=9 * a * s_ * o, hy=8 * a * k * o, hx=-3 * a * k)
    q = p.copy(); q[B.I['nhx']:B.I['fhy'] + 1] = (13, 13, 13, 8); return B.mix(p, q, a * s_ * (1 - .35 * go(t, t0 + .35, t0 + .8)))
CALL, DARK = .46, .84                                            # loud: it lifts its head; its lamp goes out
def loud(t, T):   # a tall shadow in a hat walks into the light and stops, as high as the wall; we see it before he does
    u = t / T; w = 130 * (1 - go(u, 0, CALL)); s = S.whistler(.80, round((-w / 120 * 8) % 8 * 8) / 8, lean=round(56. + 9 * spring(t, CALL * T, 1.5, 3.5), 1), still=round(go(u, CALL - .04, CALL + .05), 1), head=round(18 * go(u, CALL, CALL + .10)), reach=(60 + round(16 * spring(t, CALL * T, 1.3, 3)), 130), sack=round(3 * np.sin(t * 3) - 14 * spring(t, CALL * T + .05, 1.2, 2.6)))   # the heavy sack swings on when he stops
    p = startled(startled(B.add(B.STAND, shrug=.6 * np.sin(t * 3), hx=1.5 * np.sin(t * 1.6)), t, CALL * T), t, DARK * T, .7)
    return view(t, 0, 1., (196, Z, B.key(1, p), 'look' if u < CALL + .10 else 'left' if u < DARK else 'scared'), [(s, 58 - w, .97)], lamp0=122, li=1.4, on=lambda n: (1 - go(u, DARK, DARK + .04)) if n == 0 else .9)
def fast(t, T):   # closer, and quicker now
    z = 1.95; way = 215 * t; return view(t, way + 20, 2., (128, z, step_(z, way), 'ground'), lamp0=360, leaf=False)
@lru_cache(8)
def _vig(): return np.clip(1.1 - np.hypot((XX - 135) / 300, (YY - 210) / 380), .3, 1)[..., None]
def blur(img): a = np.array(Image.fromarray(img).resize((W // 6, H // 6), Image.BOX).resize((W, H), Image.BICUBIC)); a = (a // 10) * 10; return (a * .62 * _vig()).astype(np.uint8)   # the wall out of focus behind a face, in flat steps
def losing(t, T):   # the whistle grows quieter and he feels safe; behind him, without a sound, long fingers come along the wall
    u = t / T; way = 62 * t; k = .5 * u + .5 * go(u, .02, .95); y = 1 - .75 * go(t, .2, 1.8); return view(t, way + 20, 1., (196, Z, B.key(1, B.walk(way / (52 * Z) * 8, 4 + 9 * y, y)), 'look'), [(S.whistler(1.06, 0., still=1., lean=80., head=round(10 + 14 * k), reach=(190 + round(6 * np.sin(t * 5)), 128), curl=round(.18 + .16 * np.sin(t * 6), 1), open_=1.2), -196 + 118 * k, .97)], lamp0=150 + way * .6, li=1.3)
ONLY = lambda n: float(n == 0)                                   # the last lamp that burns
PUSH = .17                                                       # dash: seconds he crouches before he is off
K0 = 2.4                                                         # where in his stride he pushes off: the rear foot still on the ground
def dash_way(t): g = max(0., t - PUSH); return 300. * (g - .11 * (1 - np.exp(-g / .11)))
def dash(t, T):   # he runs, and it runs after him: huge, bent forward, its hand almost on him; every lamp he has passed goes out
    way = dash_way(t); x = 158; dn = go(t, 0, .11); fw = go(t, PUSH, PUSH + .10); p = B.mix(B.mix(startled(B.STAND, 9, 0), B.COIL, dn), B.run(K0 + way / (11.5 * Z), 27 - 10 * go(t, PUSH + .1, PUSH + .8)), fw); w = way + 40; g = S.whistler(1.04, round((way / 156 * 8) % 8 * 8) / 8, lean=82., head=26, reach=(196 + round(8 * np.sin(t * 13)), 132), curl=round(.12 + .12 * np.sin(t * 17), 1), sack=round(6 * np.sin(t * 11)))
    return view(t, way, 1., (x, Z, B.key(1, p), 'scared' if t < PUSH - .03 else 'alone'), [(g, -106 + 26 * go(t / T, 0, .8), .97)], lamp0=70, li=1.25, on=lambda n: 1 - go(w + 48 - 70 - n * LAMP, 150, 190), leaf=False)
BRAKE = .34                                                      # last: seconds from the braking step to standing still
def stopping(t, t1, v, way):   # he runs, and at t1 the heel goes down that stops him. way = px he has come, v = his speed
    if t < t1: o = go(t, t1 - .16, t1); return B.add(B.run((v * (t - t1)) / (11.5 * Z), 15 - 9 * go(t, t1 - .15, t1)), nfx=10.5 * o, nfl=4 * np.sin(np.pi * min(1, o * .98)))   # reaches far ahead for the step that will stop him
    ad = (way - v * t1) / Z; a, e = go(t, t1, t1 + .12), go(t, t1 + .06, t1 + BRAKE); far = (B.mix(-21, 9, e), 17 * (1 - e) + 6 * np.sin(np.pi * e), 72 * (1 - e) ** 2)   # the heel goes down far ahead of him and stays there; his body comes over it
    return B.P(-6 + 5 * e, 4 + 7 * np.sin(np.pi * min(1, e * .7)), B.mix(6, -13, a), -2 * a, a, (23.5 - ad, 0, -18 * (1 - go(t, t1 + .05, t1 + .14))), far, (-15 + 26 * a, 16 - 6 * a), (17, 12 - 10 * a), a, flare=1 - .8 * e)
def last(t, T):   # the last lamp: he comes into its light, out of breath; it throws two shadows
    v = 170.; te = SECOND * T - .25; t1 = te - BRAKE / 2; g = float(np.clip(t - t1, 0, BRAKE)); way = v * (min(t, t1) + g - g * g / (2 * BRAKE)); k = go(t / T, .12, SECOND + .06); pant = np.sin((t - te) * 9)
    s = S.whistler(.94, round((t * 4) % 8 * 8) / 8 if t < te else 2., lean=66., head=round(8 + 14 * go(t / T, SECOND, SECOND + .1)), reach=(150, 150), curl=.1)
    p = stopping(t, t1, v, way)
    if t >= t1:
        rest = B.knee(B.knee(B.add(B.PANT, hy=1.5 * pant, lean=2.5 * pant, shrug=1 + pant), 'n'), 'f'); rest[B.I['nfx']], rest[B.I['ffx']] = 23.5 - v * BRAKE / 2 / Z, 9
        up = B.add(B.STAND, shrug=3 + .8 * pant, hy=4 + .7 * pant, lean=-4 + pant, nod=1); up[B.I['nfx']], up[B.I['ffx']] = rest[B.I['nfx']], 9; up[B.I['nhx']:B.I['fhy'] + 1] = (10, 17, 13, 12)
        p = B.mix(B.mix(p, B.add(rest, lean=9 * spring(t, te + .26, 1.6, 5)), go(t, te + .02, te + .30)), up, go(t / T, SECOND + .11, SECOND + .20))
    return view(t, way, 1., (118, Z, B.key(1, p), 'alone' if t < te else 'look' if t / T < SECOND + .14 else 'left'), [(s, 118 - 300 + 122 * k, .96)], lamp0=64 + v * te, li=1.4, on=ONLY, leaf=False)
def hat(t, T):   # close: a woollen hat, and behind it one with a brim
    u = t / T; k = go(u, .05, .7); m = np.zeros((H, W), bool); a, x, y = _shade(2.35, -1, 'look'); S.stamp(m, (a, x, y), 208, BASE + 172); S.stamp(m, S.whistler(1.95, 0., still=1., lean=34 + 5 * round(k * 8) / 8, head=round(16 * k), reach=(20, 60)), -170 + 34 * k, BASE + 408); return view(t, 0, 2., None, extra=m * 1., lamp0=120, li=1.4, leaf=False, post=False, on=ONLY)
def scared(t, zz, look, fear, cx=130, cy=200, li=.92, turn=0, shut=-1.):   # his face in close-ups of all three parts, only from locked pieces. look = eyes -8..8; fear 0..1: 0 uneasy, .5 lips pressed, 1 wide eyes, open mouth, trembling; turn = head, whole px; shut = second he blinks
    z = zz[0]; f = round(fear * 8) / 8; tr = f > .55; dx = round(1.2 * (f - .4) * np.sin(t * 37)) if tr else 0; dy = round(.8 * (f - .4) * np.sin(t * 29 + 1)) if tr else 0; br = round((.5 + .5 * np.sin(t * (2.5 + 6 * f))) * (1 + 1.4 * f)); C = lambda n: (D_(zz, cx, cy, n), 0, br, li * .98)
    m = 'uneasy' if f < .4 else 'press' if f < .65 else 'half' if f < .85 else 'wide'; e = (lid(13 + 4 * f, F.blink(t - shut)), round(look * z) / z, 0, round(.94 - .30 * f, 2)); bk = mood(.3 + .95 * f); turn = round(turn)
    H_ = [P_(*zz, 'f_head'), E_(*zz, 'f_eyes', *e), E_(*zz, 'f_brows', bk), E_(*zz, 'f_talk' if m == 'half' else 'f_mouth', m), P_(*zz, 'f_hat')]
    if turn: H_ = [F.got(('scared', zz, turn, e, bk, m), lambda: F.turn_(F.wren.merge(*H_), turn, 131 * z + zz[1], 80 * z))]
    o = [C('f_back'), *[(L, dx + round(turn * .2), dy + (br > 1), li) for L in H_], C('f_body')]; on_ = lambda p: sh(p[0].m, p[1], p[2])[PAD:PAD + H, PAD:PAD + W] > 0
    head = np.any([on_(p) for p in o[1:-1]], 0); coat = on_(o[-1]); lx = 262 if cx < 100 else 20 if cx > 140 else 60; under = .34 * V.soft(coat, 5 * z); behind = .40 * V.soft(head, 6 * z)
    F_ = [V.body(on_(o[0]), 9 * z, lx, 10, .12) * (1 - behind), V.body(head, 16 * z, lx, 10, .12) * (1 - under), V.body(coat, 12 * z, lx, 10, .14) * (1 - .30 * V.soft(sh(head, 0, round(9 * z)), 5 * z))]
    def lit_(i, L, x, y, l):   # the light on this piece, with the shine of its cloth, skin or metal
        f = l * F_[0 if i == 0 else 2 if i == len(o) - 1 else 1]; c = np.s_[PAD:PAD + H, PAD:PAD + W]; m, s = sh(L.m, x, y)[c], sh(L.s, x, y)[c]; return f + V.gloss(m, s, (9, 16, 12)[0 if i == 0 else 2 if i == len(o) - 1 else 1] * z, lx, 60) / np.maximum(s, .25)
    return [(L, x, y, lit_(i, L, x, y, l)) for i, (L, x, y, l) in enumerate(o)]
def act(parts, head=(0, 0), coat=(0, 0)): return [(L, x + round(d[0]), y + round(d[1]), li) for i, (L, x, y, li) in enumerate(parts) for d in [coat if i == len(parts) - 1 else head]]   # shoulders rise, the head lags or shoots ahead
def ear(t, T):   # very close. One note is left; he looks left, right; the edge of a hat slides over his face
    u = t / T; zz = (1.42, round(135 - 135 * 1.42), -62); a = go(u, NEAR, NEAR + .12); d = go(u, .04, .10) - 2 * go(u, .26, .32); bg = blur(view(t, 0, 2., lamp0=120, post=False, leaf=False)); img = paste(bg, act(scared(t, zz, -7 * d * (1 - a) + 7 * a, .5 + .25 * go(u, .26, .32) + .25 * a, li=1., turn=-7 * d * (1 - a)), (-3 * a, 4 * a), (0, -5 * a)))   # the brim comes: he pulls his head in
    x = np.arange(W); e = -70 + 276 * a + round(3 * np.sin(t * 1.7)) + 22 * np.sin((x - 40) / 270 * np.pi) - .16 * (W - x)   # the torn brim of a hat, from above
    for c, w, h in ((40, 8, 12), (118, 5, 9), (205, 12, 17)): e = e - h * np.clip(1 - np.abs(x - c) / w, 0, 1)
    m = V.steps(V.soft((np.arange(H)[:, None] < e) * 1., 2.4) ** 2, 6).clip(0, 1)[..., None]; return F.motes((img * (1 - m * (1 - np.array((.34, .38, .50))))).astype(np.uint8), t)
def bend(t, T):   # quiet: it comes up behind him without a sound, and bends right down over him
    u = t / T; b = go(u, .12, .86); q = round(b * 30) / 30; return view(t, 0, 1., (186, Z, B.key(1, B.add(B.mix(startled(B.add(B.STAND, shrug=.6 * np.sin(t * 3)), t, .22 * T, .6), B.COWER, go(u, .36, .80)), hx=1.1 * np.sin(t * 33) * (u > .5), nod=np.sin(t * 27) * (u > .5))), 'look' if u < .3 else 'scared'), [(S.whistler(1.16, 4. - 4 * go(u, 0, .2), still=go(u, .05, .25), lean=round(34 + 52 * q, 1), head=round(10 * q), reach=(24 + 118 * q, 196 - 116 * q), sack=round(3 * np.sin(t * 2.4))), -96 + 66 * go(u, 0, .3), .97)], lamp0=104, li=1.3, on=ONLY)
def here(t, T):   # quiet = here: the long chin comes down beside him
    u = t / T; k = round(go(u, 0, .75) * 24) / 24; zz = (1.0, 56, 44); m = np.zeros((H, W), bool); S.stamp(m, S.whistler(1.5, 0., still=1., lean=34 + 6 * k, head=round(14 * k), reach=(20, 60)), -132 + 26 * k, BASE + 312); bg = view(t, 0, 2., None, extra=m * 1., lamp0=110, li=1.25, leaf=False, post=False)
    a = go(u, .22, .32); c = go(u, .46, .80); img = paste(bg, act(scared(t, zz, -8 * a, .6 + .4 * a, 150, 230, .95, turn=5 * (1 - a) - 6 * a), (9 * c - 3 * spring(t, .22 * T, 2.6, 6), 2 * c), (5 * c, -4 * a - 2 * c)))   # he shrinks from the fingers, head first
    f = go(u, .42, .80); h = np.array((-150 + 208 * f, 330 - 34 * f)); g = _draw(lambda d: (S._limb(d, [(-120, 400), h], (22, 13)), S._hand(d, h, -24 - 5 * np.sin(t * 7), .06 + .10 * f, -1.2, 118)))   # the shadow of its fingers slides up over him
    g = V.soft(np.array(Image.fromarray(g).convert('L').filter(ImageFilter.MaxFilter(7))) / 255., 1.6)[..., None]; return (img * (1 - g * (1 - np.array((.26, .30, .42))))).astype(np.uint8)
def _draw(fn, q=2):   # limbs in screen pixels -> mask
    im = Image.new('L', (W * q, H * q)); d0 = ImageDraw.Draw(im)
    class D:
        def polygon(_, P, fill): d0.polygon([(x * q, y * q) for x, y in P], fill=fill)
        def ellipse(_, b, fill): d0.ellipse([v * q for v in b], fill=fill)
    fn(D()); return np.array(im.resize((W, H), Image.BOX)) > 110
GOT = .52                                                        # grab: the hand has him
def held(k, x, z=Z):   # where the hand of his shadow is on the wall
    a, b = B.tip(k, 'f' if k[0] < 0 else 'n'); return np.array((x + 1.3 * z * a, BASE + 4 - 1.3 * z * b))
def braced(t): return B.add(B.BRACE, hx=2.2 * np.sin(t * 9), hy=1.5 * np.sin(t * 9 + 1), lean=3.5 * np.sin(t * 9 + .6), nod=np.sin(t * 23) * .8)   # he strains against it
def grab(t, T):   # he bolts. A hand as long as he is shoots along the wall and closes on the hand of his shadow; he is stopped dead: legs and hips run on under him, then he swings round and holds against it
    tc = GOT * T; a = go(t, .10 * T, tc) ** 1.6; b = go(t, tc, tc + .06); way = 200 * min(t, tc); x = 226 - 200 * (tc - min(t, tc)) - 26 * go(t, tc + .12, tc + .5); turn = t > tc + .19
    p = B.mix(B.mix(B.run(way / (11.5 * Z), 19), B.SNAP, b), B.add(B.SNAP, lean=-7, nod=3, hy=6, ffl=-9, ffp=26, hx=-3), go(t, tc + .06, tc + .19)) if not turn else B.mix(B.add(B.BRACE, lean=13, hx=8, nod=2), braced(t), go(t, tc + .19, tc + .36)); k = B.key(-1 if turn else 1, p)
    w = held(k, x - 4) if b >= 1 else held(B.key(1, B.SNAP), x - 4); h = np.array((-70 + (w[0] - 36 + 70) * a, 150 + (w[1] - 150) * a)); c = round(.8 * go(t, tc - .06, tc + .10), 1); m = np.zeros((H, W), bool)
    if b: S.stamp(m, _shade(Z, k, 'reach'), x - 4, BASE + 4)
    def limbs(d): S._limb(d, [(-90, 100), h - (70, 26 - 8 * b), h], (24, 15, 11)); S._hand(d, h, -10 - 6 * np.sin(t * 9) * (1 - b), .05 - c, -1.2, 92 - 34 * b)
    return view(t, 0, 1., (x, Z, k, 'reach' if turn else 'alone'), extra=(m | _draw(limbs)) * 1., own=not b, lamp0=128, li=1.3, on=ONLY, leaf=False)
def hand(t, T):   # close: the long fingers shut round the hand of his shadow and begin to draw it away; above it the hat
    u = t / T; a = 1.; p = 20 * go(u, CLOSE + .1, .98) + 1.5 * np.sin(t * 31) * (u > CLOSE); c = .72 + round(.28 * go(u, CLOSE - .08, CLOSE + .12) * 12) / 12; dy = round(np.sin(t * 2)); m = np.zeros((H, W), bool); S.stamp(m, _shade(1.75, -1, 'reach'), 274 - p, BASE + 90 + dy); w = np.array((166 - p, 236 + dy)); h = np.array((-34 + 144 * a - p, 268 - 30 * a))
    def limbs(d):
        S._limb(d, [w + (14, -1), w], (8, 7)); S._hand(d, w, 178, .10 + .12 * c, 1.1, 20)                        # his: small, five fingers
        S._limb(d, [(-60, 330), h - (6, -5), h], (15, 9, 8)); S._hand(d, h, -8, .05 - .72 * c, -1.2, 60)
    m |= _draw(limbs); S.stamp(m, S.whistler(1.35, 0., still=1., lean=40, head=round(6 + 8 * go(u, .5, .8)), reach=(-30, 40)), -122 + 22 * go(u, 0, CLOSE), BASE + 186); return view(t, 0, 2., None, extra=m * 1., lamp0=120, li=1.3, leaf=False, post=False)
PULL, HEEL, OFF = .16, .34, .52   # pull: the first tug; he digs his heels in; his shadow is stretched
def _drawn(sprite, w):   # a shadow pulled w px to the left; its feet stay where they are
    m, a, b = sprite; w = round(w); o = np.zeros((m.shape[0], m.shape[1] + w), bool); up = np.clip((-b - np.arange(len(m))) / -b, 0, 1) ** 1.3
    for y, r in enumerate(m): s = w - round(w * up[y]); o[y, s:s + len(r)] = r
    return o, a - w, b
def pull(t, T):   # the shadow is tugged, and he goes with it; he digs his heels in, and his shadow stretches: it holds on to his feet
    a = go(t, PULL * T, PULL * T + .16); c = go(t, HEEL * T, HEEL * T + .30); g = t - OFF * T; w = 40 * go(g, 0, .22) + 34 * go(g, .85, 1.05) + 26 * go(g, 1.55, 1.75) + 2 * np.sin(t * 31) * (g > 0); d = 40 * a + 14 * c + .12 * w + 3 * np.sin(t * 34) * c; x = 200 - d
    y = bump(t, PULL * T, PULL * T + .34); j = sum(bump(g, k, k + .34) for k in (0, .85, 1.55)); p = B.mix(B.mix(braced(t), B.YANK, y), B.add(B.HEELS, nod=np.sin(t * 27) * .8, lean=1.5 * np.sin(t * 34), hy=np.sin(t * 34)), c); p = B.add(B.mix(p, B.YANK, .42 * j), ffx=-1.5 * j, nfl=5 * np.sin(np.pi * c))   # the jerk takes his chest first; he throws his hips back and down behind his heels; every tug lifts him out of it, and he sinks back
    k = B.key(-1, p); sd = _drawn(_shade(Z, k, 'reach'), max(0, w)); hd = held(k, x); hd[0] -= max(0, w) * np.clip((BASE + 4 - hd[1]) / -sd[2], 0, 1) ** 1.3; ry = round(BASE + 4 - hd[1] - 9)
    q = S.whistler(1.0, 0., still=1., lean=round(86. - 6 * a - 5 * c), head=24, reach=(158, ry), curl=.55, sack=round(6 * bump(t, PULL * T, PULL * T + .6))); img = view(t, 0, 1., (x, Z, k, 'reach'), [(sd, x, .97), (q, hd[0] - 160, .96)], own=False, lamp0=120, li=1.35, on=ONLY, leaf=False)
    r = np.random.default_rng(2)
    for i in range(26):   # dust from his heels
        s0 = PULL * T + r.uniform(0, .16) if i < 15 else HEEL * T + r.uniform(0, .3); u = (t - s0) / r.uniform(.3, .6); px, vy = r.uniform(-4, 22), r.uniform(8, 26)
        if 0 < u < 1: G.dots(img, np.array([0, 1, 0, 1]) + int(200 - 62 * go(s0, PULL * T, PULL * T + .16) + px + 16 * u), np.array([0, 0, 1, 1]) + int(BASE + 17 - vy * u * (1.6 - u)), (150, 138, 120), .8 * (1 - u))
    return img
if __name__ == '__main__':
    import time; O = sys.argv[1]; names = sys.argv[2].split(',') if len(sys.argv) > 2 else 'open_ loud dash losing last hat ear bend here grab hand pull again'.split(); rows = []
    for n in names: a = time.time(); fr = [globals()[n](T * u, T) for T in (3.,) for u in (.02, .3, .5, .65, .8, .97)]; print(n, round((time.time() - a) / 6 * 1000), 'ms'); rows.append(np.hstack(fr))
    for i in range(0, len(rows), 4): Image.fromarray(np.vstack(rows[i:i + 4])).save(f'{O}{i // 4}.png')
