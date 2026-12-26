import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../06_pole_41', '../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# All shots of Whistler Part 1. The lamps stand on OUR side of the road, so everybody's shadow stands big on the wall and overtakes him after each lamp. The Whistler is only ever a shadow.
import wren, face as F, woods as G, shadow as S
from functools import lru_cache
from face import P_, E_, D_, lid, mood, breath, flick, go, bump
from two import paste
# shares of T
STOP = .42                 # open, stop: he stands still, the big shadow doesn't
HANG = .45                 # leaves: they hang in the air
SECOND = .62               # lamps: the second shadow comes in
NEAR = .55                 # ear: the brim slides over his face
BEND = .45                 # stop: the big one stands still too, and bends down
CLOSE = .52                # hand: the fingers close
FREE = 9.                  # felt: it doesn't let go
LAMP = 340                 # way from lamp to lamp at zoom 1

# ---------------------------------------------------------------- the wall: painted once for every zoom, lit anew in every frame
TOP, BASE = 92, 322
@cached
def _wall(z):
    P = round(680 * max(z, .5) / 20) * 20; L = Layer(P, H); r = np.random.default_rng(11); per = lambda n: L.xx * 2 * np.pi * n / P; bh, bw = max(3, round(8 * z)), round(P / round(P / (20 * z)))
    row = np.floor((L.yy - TOP) / bh); col = (L.xx + (row % 2) * bw / 2) % P; b = np.floor(col / bw); v = np.random.default_rng(5).random((200, 400))[row.astype(int) % 200, b.astype(int) % 400]
    k = (L.yy >= TOP) & (L.yy < BASE); L.put(k, 'wood2', np.clip(.64 + .10 * (v - .5) + .05 * streaks(L.m.shape, 4, 3, 9), 0, 1)); seam = ((L.yy - TOP) % bh < 1) | (col % bw < 1); L.add(k & seam, -.17); L.add(k & sh(seam, 0, 1) & ~seam, .06)
    n = np.sin(per(3)) * np.sin(L.yy / (31 * z)) + .6 * np.sin(per(7) + L.yy / (17 * z)) + .35 * np.sin(per(19) + 2) * np.sin(L.yy / (9 * z) + 1); q = k & (n > .95); L.put(q, 'wood2', np.clip(.70 + .05 * blobs(L.m.shape, 8, 9), 0, 1)); L.add(q & ~sh(q, 0, -1), -.14)   # old plaster
    for x in range(20, P, round(97 * z) + 9): w = r.integers(2, 5) * max(1, round(z)); h = r.integers(30, 90) * z; L.add(L.rect(x, TOP, w, h) & k, -.13)      # rain marks under the coping
    L.add(k & (L.yy > BASE - 16 * z - 5 * np.sin(per(9))), -.10); c = L.rect(-PAD, TOP - 7, P + 2 * PAD, 8); L.put(c, 'metal', .58 + .05 * streaks(L.m.shape, 9)); L.add(c & (L.yy < TOP - 5), .14); L.add(L.rect(-PAD, TOP + 1, P + 2 * PAD, 2), -.2)
    for x in range(0, P, 170): Q = Layer(); foliage(Q, [(135 + a, TOP + b, 15, 9 + 5 * (a == 6)) for a, b in ((-16, -4), (14, -2), (6, 9))], 'leaf', x, base=.42, amp=.3); G.paste(L, Q, x - 135 + int(r.integers(-30, 30)), P)
    p = L.yy >= BASE; L.put(p, 'road', np.clip(.66 + .05 * streaks(L.m.shape, 14, 3, 12), 0, 1)); L.add(p & (L.yy < BASE + 2), -.3); L.add(p & (L.yy < BASE + 26) & (L.xx % round(P / round(P / (34 * z))) < 1), -.2)
    kb = (L.yy >= BASE + 26) & (L.yy < BASE + 33); L.put(kb, 'metal', .62); L.add(kb & (L.yy < BASE + 28), .14); L.put((L.yy >= BASE + 33), 'road', np.clip(.52 + .06 * streaks(L.m.shape, 15, 4, 16) - .0008 * (L.yy - BASE), 0, 1)); L.add((L.yy >= BASE + 33) & (L.yy < BASE + 36), -.2)
    for x in range(0, P, 24): Q = Layer(); tufts(Q, 126, 144, BASE + 1, 'grass', x, 3, 9, .4) if r.random() < .6 else None; G.paste(L, Q, x - 135, P)
    return L
@lru_cache(None)
def _wm(z): L = _wall(z); c = np.s_[PAD:PAD + H, PAD:L.m.shape[1] - PAD]; return [np.hstack([q[c], q[c]]) for q in (L.m, L.s)], L.m.shape[1] - 2 * PAD
@lru_cache(None)
def _cut(z, q, pose): return G.small(F.WREN + G.inspect.getsource(F.closer) + G.inspect.getsource(_paint) + G.inspect.getsource(_paint2) + repr(('free', z, q, pose)), lambda: _paint(z, q, pose))
def _paint(z, q, pose):
    old = wren.bmp                                                # eyes and pin are little hand-placed pictures: the same ones, enlarged in whole pixels
    def bmp(L, x, y, rows, key): h, w = len(rows), max(map(len, rows)); hh, ww = round(h * z), round(w * z); old(L, round(x * L.z + L.ox), round(y * L.z + L.oy), [''.join(rows[int((j + .5) * h / hh)].ljust(w, '.')[int((i + .5) * w / ww)] for i in range(ww)) for j in range(hh)], key)
    wren.bmp = bmp
    try: return _paint2(z, q, pose)
    finally: wren.bmp = old
def _paint2(z, q, pose):   # q: 0..63 walks, 100..107 runs, 200..205 runs towards us, -1 stands
    L = F.closer(z, 135 - 118 * z, 340 - 363 * z, *(('_phone_run_front_free', q - 200, pose) if q >= 200 else ('_phone_run_free', q - 100, pose) if q >= 100 else ('_phone_walk_free', q / 8, pose) if q >= 0 else ('_standing_wide', pose))); return L.m[PAD:, PAD:PAD + W].copy(), L.s[PAD:, PAD:PAD + W].copy(), L.e[PAD:, PAD:PAD + W].copy()
def _spr(z, q, pose):   # his painted cut-out with its ground point: middle 135, soles 340
    m, s, e = _cut(z, q, pose); return m, s, e
@lru_cache(None)
def _shade(z, q, pose):   # his shadow on the wall: 1.3 times as big as he is
    m = _spr(z, q, pose)[0] > 0; ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0)); g = Image.fromarray(m[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1].astype(np.uint8) * 255); k = 1.3
    return np.array(g.resize((round(g.width * k), round(g.height * k)), Image.BILINEAR)) > 127, round((xs[0] - 135) * k), round((ys[0] - 340) * k)
def step_(z, way): n = 52 * z; return int(way % n / n * 64)     # which of 64 moments of his stride, after that much way
def run_(z, way): return 100 + int(way / (11.5 * z)) % 8        # which of the 8 frames of his run
def view(t, cam, z=1., me=None, him=(), li=1., dim=1., extra=None, own=True, lamp0=0., post=True, sky=True, leaf=True, on=lambda n: 1.):
    """me = (screen x, walker zoom, stride 0..63 or -1, pose); him = [(sprite, screen x, strength)] shadows on the wall; extra(mask) = more shadow; lamps stand at lamp0 + n * LAMP * z in the world; on(n) = how bright lamp n still burns"""
    D = LAMP * z; cam = float(cam); img = G.night(150, 300).copy() if sky else np.zeros((H, W, 3), np.uint8)
    if sky: G.slide(img, 0, cam * .18, 1., 150); img = G.fog(img, t, .5, -20, 200, 5); G.slide(img, 1, cam * .4 + 60, .95, 150)
    (m, s), P = _wm(z); x0 = int(cam) % P; m, s = m[:, x0:x0 + W], s[:, x0:x0 + W]; n0 = round((cam + 135 - lamp0) / D); lit = np.zeros((H, W), np.float32); light_me = 0.
    for n in (n0 - 1, n0, n0 + 1):
        lx = lamp0 + n * D - cam
        if not -260 < lx < W + 260: continue
        R = 178 * max(.62, z ** .5); pool = np.clip(1.12 - np.hypot((XX - lx) / R, (YY - 205) / (1.05 * R)), 0, 1) ** .8 * .92; gp = np.clip(1.1 - np.hypot((XX - lx) / (R * 1.05), (YY - 352) / 88.), 0, 1) ** .8 * .9; pool = np.where(YY < BASE, pool, gp) * on(n); M = np.zeros((H, W), bool)
        if me and own:
            off = me[0] - lx; q = _shade(me[1], me[2], me[3])
            if abs(off) < 230: S.stamp(M, q, me[0] + off * .42, BASE + 4)
            light_me = max(light_me, np.clip(1.15 - abs(off) / R, 0, 1) * on(n))
        soft = 1 - .97 * M * own
        for q, x, a in him: N = np.zeros((H, W), bool); S.stamp(N, q, x, BASE + 4); soft = np.minimum(soft, 1 - .97 * a * N)
        if extra is not None: soft = np.minimum(soft, 1 - .97 * extra)
        lit = np.maximum(lit, pool * np.where(YY < BASE, soft, np.where(YY < BASE + 8, .5 + .5 * soft, 1)))
    f = flick(t) * li; v = s * (.30 + .98 * lit * f) * dim; k = m > 0; img[k] = RAMP[m, np.clip(np.floor(v * 8 + (BAYER - .5) * .3), 0, 7).astype(np.uint8)][k]
    if leaf: img = G.leaves(img, t, 3, 5)
    if me:
        a, b, e = _spr(me[1], me[2], me[3]); dx = int(round(me[0])) - 135; g = np.clip((np.abs(XX - me[0]) / (26 * me[1])) ** 2 + ((YY - 341) / 5) ** 2, 0, 9) < 1; img[g] = (img[g] * .45).astype(np.uint8)
        a, b, e = (sh(q[:H], dx, 0) for q in (a, b, e)); k = a > 0; img[k] = RAMP[a, np.clip(np.floor(np.maximum(b * (.60 + .42 * light_me * f) * dim, e) * 8 + (BAYER - .5) * .2), 0, 7).astype(np.uint8)][k]
        r = k & ~sh(k, 0, 1); img[r] = np.minimum(255, img[r] * .5 + np.array((250, 190, 104)) * (.12 + .5 * light_me)).astype(np.uint8)
    if post:
        for n in (n0 - 1, n0, n0 + 1):   # the lamp posts, close to us: they slide faster than the wall
            px = int(round(135 + (lamp0 + n * D - cam - 135) * 1.7))
            if -60 < px < W + 60: img = lamppost(img, px, z, li * dim * flick(t) * on(n))
    return img
def lamppost(img, px, z, on):
    w = max(2, round(3.2 * z)); img = img.copy(); a, b = max(0, px - w), min(W, px + w)
    if b > a: img[22:, a:b] = (9, 14, 22); img[22:, min(W - 1, max(0, px - w))] = (38, 52, 62)
    y, x = np.ogrid[:H, :W]; k = (np.abs(x - px) < 20 * z ** .5) & (y >= 14) & (y < 22); img[k] = (12, 18, 26); k = (np.abs(x - px) < 14 * z ** .5) & (y >= 22) & (y < 26); img[k] = np.array((30, 38, 48)) + np.array((225, 198, 128)) * min(1, on); return bloom(img, px, 26, 78, (255, 190, 96), .5 * min(1, on))

# ================================================================ the shots on the wall
Z = 1.28; VW = 78.                                               # his size; his pace in px a second
GIANT = 1.16                                                     # so tall that the top of the wall cuts him off at the shoulders
def giant(way, **k): return S.whistler(GIANT, round((way / (150 * GIANT) * 8 + 4.) % 8 * 8) / 8, **k)
def _open(t, T, stop, he=None):   # he walks under a lamp and stands still; the big shadow beside him walks on
    ts = stop * T; way = VW * (min(t, ts) - ts) if t < ts + .001 else 0.; cam = way * .72 - 172; x = 108 + way * .28; me = (x, Z, step_(Z, way), 'look') if t < ts else (x, Z, -1, 'look' if t < ts + .35 else 'scared')
    hw = VW * (t - ts); return me, cam, x, hw
HOLD = dict(reach=(24, 196))                                      # his free hand up at the strap: in the first picture nobody sees the fingers
def open_(t, T):   # his own shadow comes out from under the big one, faint: he looks the other way
    me, cam, x, hw = _open(t, T, STOP); return view(t, cam, 1., me, [(giant(hw, **HOLD), x + 4 + max(0, hw), .93)], own=.5 * go(t, STOP * T + .5, STOP * T + 1.), on=ONLY)
def rewind(t, T):   # the same seconds backwards, then on back along the wall
    a = .42 * T
    if t < a: q = int((1 - t / a) * 12) / 12; img = open_(q * 1.25, 1.9)
    else: b = 265 * (t - a); cam = -172 - VW * STOP * 1.9 * .72 - b; img = view(3 - t, cam, 1., (108 - VW * STOP * 1.9 * .28, Z, step_(Z, -b), 'look'), [(giant(-b - 60, **HOLD), 116 - .25 * b, .93 * max(0, 1 - (t - a) / .35))])
    y = (t * 210) % (H + 60) - 30; k = np.abs(YY - y) < 9; img = img.copy(); img[k] = np.roll(img, 5, 1)[k]; g = img.mean(2, keepdims=True); return (img * .55 + g * np.array((.40, .46, .50))).astype(np.uint8)
def walk(t, T): way = VW * 1.04 * t; return view(t, way + 60, 1., (112, Z, step_(Z, way), 'look' if t < T * .55 else 'left'), lamp0=250)
def fast(t, T):   # closer, and quicker now
    z = 1.95; way = 215 * t; return view(t, way + 20, 2., (128, z, step_(z, way), 'ground'), lamp0=360, leaf=False)
def relief(t, T):   # three quarters, walking: the whistle grows quieter and his shoulders come down
    u = t / T; z = 1.32; r = go(u, .30, .62); bob = round((3.4 - 2.2 * r) * np.sin(t * 2 * np.pi * (2.6 - 1.1 * u))); drop = round(5 * r); zz = (z, round(130 - 135 * z), -46); bg = blur(view(t, 60 * t + 40, 2., lamp0=330, post=False, leaf=False))
    fl = .92 + .16 * np.clip(1 - abs(60 * t + 40 + 135 - 330) / 260, 0, 1); H_ = lambda L: (L, 0, bob + round(2 * r), fl); C = lambda n: (D_(zz, 130, 200, n), 0, bob + drop, fl * .96); back = round(-6 * bump(u, .02, .34) * z) / z
    return F.motes(paste(bg, [C('q_back'), H_(P_(*zz, 'q_head')), H_(E_(*zz, 'q_eyes', lid(16 - 5 * r, F.blink(t - .55 * T)), back, 0, round(.80 + .18 * r, 2))), H_(E_(*zz, 'q_brows', round(5 - 5 * r), round(7 - 7 * r))), H_(E_(*zz, 'q_mouth', 'shut' if u > .42 else ('mid', 'small')[int(t * 5) % 2])), H_(P_(*zz, 'q_hat')), C('q_body')]), t)
@lru_cache(8)
def _vig(): return np.clip(1.1 - np.hypot((XX - 135) / 300, (YY - 210) / 380), .3, 1)[..., None]
def blur(img): a = np.array(Image.fromarray(img).resize((W // 6, H // 6), Image.BOX).resize((W, H), Image.BICUBIC)); a = (a // 10) * 10; return (a * .62 * _vig()).astype(np.uint8)   # the wall out of focus behind a face, in flat steps
def losing(t, T):   # he feels safe; behind him long fingers come along the wall
    u = t / T; way = 62 * t; k = go(u, .10, .85); return view(t, way + 20, 1., (196, Z, step_(Z, way), 'look'), [(S.whistler(1.3, 0., still=1., lean=62., reach=(112 + 10 * np.sin(t * 3).round(1), 128), curl=round(.18 + .16 * np.sin(t * 4), 1), open_=1.2), -196 + 86 * k, .95)], lamp0=190)
ONLY = lambda n: float(n == 0)                                   # the last lamp that burns
def dash(t, T):   # he runs; every lamp he has passed goes out
    v = 300.; way = v * t; x = 128; w = way + 40; return view(t, way, 1., (x, Z, run_(Z, way), 'alone'), lamp0=70, on=lambda n: 1 - go(w + 88 - 70 - n * LAMP, 118, 150), leaf=False)
def last(t, T):   # the last lamp: he comes into its light, out of breath; it throws two shadows
    v = 62.; way = v * t; k = go(t / T, SECOND - .10, SECOND + .16); s = S.whistler(.86, round((way / 129 * 8) % 8 * 8) / 8, reach=(70, 150), curl=.1); return view(t, way, 1., (118, Z, step_(Z, way), 'left' if t / T < .3 else 'look' if t / T < SECOND + .1 else 'ground'), [(s, 118 - 175 + 80 * k, .96 * k)], lamp0=140 + v * T * .62, on=ONLY, leaf=False)
def hat(t, T):   # close: a woollen hat, and behind it one with a brim
    u = t / T; k = go(u, .05, .7); m = np.zeros((H, W), bool); a, x, y = _shade(2.35, -1, 'look'); S.stamp(m, (a, x, y), 208, BASE + 172); S.stamp(m, S.whistler(1.95, 0., still=1., lean=34 + 5 * round(k * 8) / 8, head=round(16 * k), reach=(20, 60)), -170 + 34 * k, BASE + 408); return view(t, 0, 2., None, extra=m * 1., lamp0=120, leaf=False, post=False, on=ONLY)
def turn(t, T):   # he looks back: only the lamp, and the dark behind it
    u = t / T; z = 1.5; img = np.zeros((H, W, 3), np.uint8); d = np.hypot((XX - 140) / 1., (YY - 150) / 1.15); g = np.clip(1 - d / 300, 0, 1) ** 2.1; q = np.floor(g * 14 + BAYER * .8) / 14; img = np.clip(np.array((8, 13, 22)) + q[..., None] * np.array((214, 150, 78)), 0, 255).astype(np.uint8)
    img = G.fog(img, t, .22, 60, 480, 5, (14, 5)); k = np.abs(XX - 140) < 3; img[(YY > 160) & k] = (10, 14, 20); img[(np.abs(XX - 140) < 24) & (YY > 138) & (YY < 148)] = (14, 18, 24); img[(np.abs(XX - 140) < 17) & (YY >= 148) & (YY < 155)] = (255, 244, 206); img = bloom(img, 140, 152, 150 + round(5 * np.sin(t * 5)), (255, 214, 140), .85)
    L = F.got(('bk', z), lambda: F.closer(z, 118 - 50 * z, 470 - 412 * z, 'back')); L2 = L; dx = round(-9 + 9 * go(u, 0, .35)); c = compose([(L2, dx, breath(t), .62)]); m = sh(L.m, dx, breath(t))[PAD:PAD + H, PAD:PAD + W] > 0; img[m] = c[m]; e = m & ~sh(m, 0, 2); img[e] = (238, 176, 98); return F.motes(img, t)
def scared(t, zz, look, fear, cx=130, cy=200, li=.92, turn=0, shut=-1.):   # his face in close-ups of all three parts, only from locked pieces. look = eyes -8..8; fear 0..1: 0 uneasy, .5 lips pressed, 1 wide eyes, open mouth, trembling; turn = head, whole px; shut = second he blinks
    z = zz[0]; f = round(fear * 8) / 8; tr = f > .55; dx = round(1.2 * (f - .4) * np.sin(t * 37)) if tr else 0; dy = round(.8 * (f - .4) * np.sin(t * 29 + 1)) if tr else 0; br = round((.5 + .5 * np.sin(t * (2.5 + 6 * f))) * (1 + 1.4 * f)); C = lambda n: (D_(zz, cx, cy, n), 0, br, li * .98)
    m = 'uneasy' if f < .4 else 'press' if f < .65 else 'half' if f < .85 or np.sin(t * 9) > .8 else 'wide'; e = (lid(13 + 4 * f, F.blink(t - shut)), round(look * z) / z, 0, round(.94 - .30 * f, 2)); bk = mood(.3 + .95 * f); turn = round(turn)
    H_ = [P_(*zz, 'f_head'), E_(*zz, 'f_eyes', *e), E_(*zz, 'f_brows', bk), E_(*zz, 'f_talk' if m == 'half' else 'f_mouth', m), P_(*zz, 'f_hat')]
    if turn: H_ = [F.got(('scared', zz, turn, e, bk, m), lambda: F.turn_(F.wren.merge(*H_), turn, 131 * z + zz[1], 80 * z))]
    return [C('f_back'), *[(L, dx + round(turn * .2), dy + (br > 1), li) for L in H_], C('f_body')]
def ear(t, T):   # very close. One note is left; he looks left, right; the edge of a hat slides over his face
    u = t / T; zz = (1.42, round(135 - 135 * 1.42), -62); a = go(u, NEAR, NEAR + .12); d = go(u, .04, .10) - 2 * go(u, .26, .32); bg = blur(view(t, 0, 2., lamp0=120, post=False, leaf=False)); img = paste(bg, scared(t, zz, -7 * d * (1 - a) + 7 * a, .5 + .25 * go(u, .26, .32) + .25 * a, li=1., turn=-7 * d * (1 - a)))
    x = np.arange(W); e = -70 + 276 * a + round(3 * np.sin(t * 1.7)) + 22 * np.sin((x - 40) / 270 * np.pi) - .16 * (W - x)   # the torn brim of a hat, from above
    for c, w, h in ((40, 8, 12), (118, 5, 9), (205, 12, 17)): e = e - h * np.clip(1 - np.abs(x - c) / w, 0, 1)
    m = np.arange(H)[:, None] < e; img = img.copy(); img[m] = (img[m] * (.34, .38, .50)).astype(np.uint8); return F.motes(img, t)
def stop(t, T):   # the first picture again: it was never his. Then it stands still, turns round, and bends down over him
    ts = STOP * .62 * T; tb = BEND * T; me, cam, x, hw = _open(t, T, ts / T); w = VW * 1.25 * (min(t, tb) - ts) if t > ts else VW * (t - ts); b = go(t / T, BEND + .10, .90); q = round(b * 30) / 30; k = round((VW * 1.25 * (tb - ts) / (150 * GIANT) * 8 + 4) % 8 * 8) / 8
    if t < tb: g = giant(w, **HOLD)
    else: g = S.whistler(GIANT, k, still=round(min(1, (t - tb) / .3) * 6) / 6, lean=34 + 52 * q, head=round(10 * q), reach=(24 + 100 * q, 196 - 116 * q), sack=round(3 * np.sin(t * 2.4)))
    if t > tb + .16: g = S.flip(g)
    return view(t, cam, 1., me, [(g, x + 4 + max(0, w) + 122 * go(t, tb, tb + .7), .95)], on=ONLY)
def far(t, T):   # loud = far away: he small, and a long way back, under another lamp, the hat
    way = 52 * t; s = S.whistler(.40, round((way / 60 * 8) % 8 * 8) / 8); return view(t, way * .6, .5, (206 + way * .15, .62, step_(.62, way), 'look'), [(s, 46 + way * .2, .95)], lamp0=36)
def here(t, T):   # quiet = here: the long chin comes down beside him
    u = t / T; k = round(go(u, 0, .75) * 24) / 24; zz = (1.0, 56, 44); m = np.zeros((H, W), bool); S.stamp(m, S.whistler(1.5, 0., still=1., lean=34 + 6 * k, head=round(14 * k), reach=(20, 60)), -132 + 26 * k, BASE + 312); bg = view(t, 0, 2., None, extra=m * 1., lamp0=110, leaf=False, post=False)
    a = go(u, .22, .32); return paste(bg, scared(t, zz, -8 * a, .6 + .4 * a, 150, 230, .95, turn=5 * (1 - a) - 6 * a))
def _draw(fn, q=2):   # limbs in screen pixels -> mask
    im = Image.new('L', (W * q, H * q)); d0 = ImageDraw.Draw(im)
    class D:
        def polygon(_, P, fill): d0.polygon([(x * q, y * q) for x, y in P], fill=fill)
        def ellipse(_, b, fill): d0.ellipse([v * q for v in b], fill=fill)
    fn(D()); return np.array(im.resize((W, H), Image.BOX)) > 110
def hand(t, T):   # on the wall: the shadow of his hand, and long fingers that close round it; above it the hat
    u = t / T; a = go(u, .02, .42); c = round(go(u, CLOSE - .08, CLOSE + .12) * 12) / 12; dy = round(np.sin(t * 2)); m = np.zeros((H, W), bool); S.stamp(m, _shade(1.75, -1, 'reach'), 274, BASE + 90 + dy); w = np.array((166, 236 + dy)); h = np.array((-34 + 144 * a, 268 - 30 * a))
    def limbs(d):
        S._limb(d, [w + (14, -1), w], (8, 7)); S._hand(d, w, 178, .10 + .12 * c, 1.1, 20)                        # his: small, five fingers
        S._limb(d, [(-60, 330), h - (6, -5), h], (15, 9, 8)); S._hand(d, h, -8, .10 + .5 * c, -1.1 + .4 * c, 66)
    m |= _draw(limbs); S.stamp(m, S.whistler(1.35, 0., still=1., lean=40, head=round(6 + 8 * go(u, .5, .8)), reach=(-30, 40)), -122, BASE + 186); return view(t, 0, 2., None, extra=m * 1., lamp0=120, leaf=False, post=False)
def felt(t, T):   # nobody there, and his arm is held out all the same; then it falls
    u = t / T; f = u > FREE; x = 158; g = go(u, FREE, FREE + .2); me = (x, Z, -1, 'reach' if not f else 'left'); s = S.whistler(.98, 0., still=1., lean=62., head=10, reach=(96 - 40 * g, 148 - 10 * g), curl=.9 * (1 - g)); return view(t, 0, 1., me, [(s, x - 176 - 60 * g, .95 * (1 - g))], lamp0=x + 40)
PULL, HEEL, OFF = .16, .34, .52   # pull: the first tug; he digs his heels in; his shadow is stretched
def lean_(img, bg, x, z, k):   # Wren held by the hand, leaning away from the pull: whole rows shifted, soles stay put
    m, s, e = _spr(z, -1, 'reach' if k is not None else 'scared'); d = np.round((np.clip(340 - np.arange(H), 0, 200) / 122 / z) ** 1.3 * 40 * (k or 0)).astype(int); m, s, e = (np.stack([sh(q[y:y + 1], d[y], 0)[0] for y in range(H)]) for q in (m[:H], s[:H], e[:H])); dx = int(round(x)) - 135; m, s, e = (sh(q, dx, 0) for q in (m, s, e)); q = m > 0; img = img.copy()
    img[q] = RAMP[m, np.clip(np.floor(np.maximum(s * bg, e) * 8 + (BAYER - .5) * .2), 0, 7).astype(np.uint8)][q]; r = q & ~sh(q, 0, 1); img[r] = np.minimum(255, img[r] * .5 + np.array((250, 190, 104)) * .55).astype(np.uint8); return img
def _drawn(sprite, w):   # a shadow pulled w px to the left; its feet stay where they are
    m, a, b = sprite; w = round(w); o = np.zeros((m.shape[0], m.shape[1] + w), bool); up = np.clip((-b - np.arange(len(m))) / -b, 0, 1) ** 1.3
    for y, r in enumerate(m): s = w - round(w * up[y]); o[y, s:s + len(r)] = r
    return o, a - w, b
def pull(t, T):   # the shadow is tugged, and he goes with it; he digs his heels in, and his shadow stretches: it holds on to his feet
    a = go(t, PULL * T, PULL * T + .16); c = go(t, HEEL * T, HEEL * T + .30); g = t - OFF * T; w = 40 * go(g, 0, .22) + 34 * go(g, .85, 1.05) + 26 * go(g, 1.55, 1.75) + 2 * np.sin(t * 31) * (g > 0); d = 62 * a + 20 * c + .12 * w + 3 * np.sin(t * 34) * c; x = 200 - d
    q = S.whistler(1.0, 0., still=1., lean=round(58. - 22 * a - 14 * c), head=10, reach=(98, 148), curl=.9, sack=round(6 * bump(t, PULL * T, PULL * T + .6))); img = view(t, 0, 1., None, [(_drawn(_shade(Z, -1, 'reach'), max(0, w)), x, .97), (q, x - 178 - .5 * w, .96)], lamp0=140, on=ONLY, leaf=False)
    r = np.random.default_rng(2)
    for i in range(26):   # dust from his heels
        s0 = PULL * T + r.uniform(0, .16) if i < 15 else HEEL * T + r.uniform(0, .3); u = (t - s0) / r.uniform(.3, .6); px, vy = r.uniform(-4, 22), r.uniform(8, 26)
        if 0 < u < 1: G.dots(img, np.array([0, 1, 0, 1]) + int(200 - 62 * go(s0, PULL * T, PULL * T + .16) + px + 16 * u), np.array([0, 0, 1, 1]) + int(BASE + 17 - vy * u * (1.6 - u)), (150, 138, 120), .8 * (1 - u))
    return lean_(img, .92, x, Z, None if t < PULL * T * .0 else .25 * a + .75 * c + .003 * w)
if __name__ == '__main__':
    import time; O = sys.argv[1]; names = sys.argv[2].split(',') if len(sys.argv) > 2 else 'open_ rewind walk dash relief last hat turn ear stop far here hand felt pull'.split(); rows = []
    for n in names: a = time.time(); fr = [globals()[n](T * u, T) for T in (3.,) for u in (.02, .3, .5, .65, .8, .97)]; print(n, round((time.time() - a) / 6 * 1000), 'ms'); rows.append(np.hstack(fr))
    for i in range(0, len(rows), 4): Image.fromarray(np.vstack(rows[i:i + 4])).save(f'{O}{i // 4}.png')
