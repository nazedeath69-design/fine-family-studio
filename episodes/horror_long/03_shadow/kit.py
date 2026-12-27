# Shared by every scene of film 1: Wren and what is left of him, his shadow, his face close up, the Whistler's hand and shadow, light on a finished picture.
# python3 kit.py out.png = sheet + self-check. Stages of his shadow: 0 whole, 1 left hand gone, 2 left arm gone, 3 left arm and right leg gone, 4 only the head
from town import *
from PIL import ImageFilter
import shadow as S                                    # his silhouette from the Shorts: S.whistler(...), S.stamp(M, sprite, x, y, flip)
bone = lambda L, P, w: np.any([L.line([tuple(a), tuple(b)], round(w * 2)) | L.ell(*b, w, w) for a, b in zip(P, P[1:])], 0)
def dead(p, d, stage, tied=False, sway=0.):           # pose of the skeleton with his left arm hanging (tied = bound to his chest from the ditch on) and, stage 3, his right leg dragged stiffly behind
    if stage == 0: return p
    p = p.copy(); I = B.I; a = 'f' if d > 0 else 'n'; lean = np.radians(p[I['lean']])
    if stage >= 2 or stage == 1 and tied: p[I[a + 'hx']], p[I[a + 'hy']] = (9, 13) if tied else (2 + sway - 6 * np.sin(lean), 26)
    if a == 'n' and p[I['open']] < 0 or a == 'f' and p[I['open']] > 0: p[I['open']] = 0
    return p
def limp(k, broom=True):                              # k 0..8, one round = 30 px of way at his size 1; right leg (near when he looks right) drags flat; a broom in his right hand. For d = 1
    u = k / 8; q = max(0, np.sin(2 * np.pi * u)); x = 11 * np.cos(2 * np.pi * u); return dead(B.P(0, 3 + 2 * q, 9 + 3 * q, 1, 1 + q, (-12 + 3 * q, 0, 4), (6 + .6 * x, 5 * q, 0), (13 + 3 * q, 15) if broom else (4, 22), (8, 14)), 1, 3, True)
@lru_cache(400)
def _sil(k, stage, z):
    L = B.figure(*k); m = L.m > 0; J = B.joints(*k); d = k[0]; g = dict(zip(B.N, k[1:])); far = 'f' if d > 0 else 'n'; T = np.array(J['neck']); hip = np.array(J['hip']); core = bone(L, [T + (0, 6), hip], 10) | (L.yy < T[1] + 9)
    if stage in (1, 2, 3):
        w, e, s_ = (np.array(J[far + c]) for c in 'wes'); c = L.xx * 0 > 1
        if stage == 1: v = (w - e) / max(1e-6, np.hypot(*(w - e))); c = L.ell(*(w + v * 6), 9, 9)
        else: c = bone(L, [s_, e, w, w + (w - e) * .8], 7) | L.ell(*(s_ + (0, 3)), 7, 7); core &= ~L.ell(*(s_ + (d * 2, 5)), 6, 8)
        m = m & (~c | (core if stage > 1 else False))
        if stage == 3: r = 'n' if d > 0 else 'f'; f, o = np.array(J[r + 'f']), np.array(J[('f' if r == 'n' else 'n') + 'f']); c = bone(L, [hip + (0, 12), (hip + f) / 2 + (d * 5, 0), f + (d * 6, 3)], 9); keep = bone(L, [hip, (hip + o) / 2 + (d * 5, 0), o], 6) | L.ell(*(o + (d * 3, 3)), 10, 6) | (L.yy < hip[1] + 6); m &= ~c | keep
    if stage == 4: m &= L.yy < T[1] + 2 + 2 * np.sin(L.xx * .9)
    if stage == 3: m &= ~((L.yy > hip[1] + 12) & (np.abs(L.xx - o[0]) > 15))   # no crumb of the shoe left behind
    ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0)); c = m[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]; h, w = c.shape
    return np.asarray(Image.fromarray(c.astype(np.uint8) * 255).resize((max(1, round(w * z)), max(1, round(h * z))), Image.BILINEAR)) > 127, round((xs[0] - PAD - 118) * z), round((ys[0] - PAD - 363) * z)
def sil(k, stage=0, z=1.): return _sil(k, stage, round(z * 20) / 20)   # k = B.key(d, pose). -> sprite (mask, x0, y0) with its ground point at (0, 0), for S.stamp()
@lru_cache(300)
def front(stage=0, la=35, ra=35, legs=9, tilt=0, z=1., bite=1., side=1):
    """his shadow from the front or behind, everything readable: hat, hair, fur collar, coat, scarf end, arms away from the body. THE sign of the film: use it whenever a lamp throws him onto ground or wall.
    la, ra = degrees his left / right arm is held out from hanging (0) to straight up (180); legs = half the distance of his feet; tilt = head px; bite 0..1 = how much of the piece this stage takes is already gone (1 = all);
    side 1: his left arm on screen right (he faces us), -1: on screen left (we see his back). -> sprite, about 137 px tall at z = 1, ground point (0, 0)"""
    L = Layer(200, 200); X, G = 100, 180; q = 2
    P = lambda *p: L.poly([(X + a, G - b) for a, b in p]); C = lambda a, b, r, r2=None: L.ell(X + a, G - b, r, r2 or r); limb = lambda pts, w: np.any([L.line([(X + a, G - b) for a, b in (u, v)], round(w * 2)) | C(*v, w) | C(*u, w) for u, v in zip(pts, pts[1:])], 0); T = tilt
    head = C(T, 111, 16, 17) | C(T, 118, 18.5, 17) | P((T - 20, 116), (T + 20, 116), (T + 19, 107), (T - 19, 107)) | P((T - 16, 108), (T - 21, 92), (T - 14, 99), (T - 11, 88), (T - 4, 100), (T + 5, 100), (T + 12, 89), (T + 14, 99), (T + 20, 93), (T + 17, 108)); fur = np.any([C(20 * np.cos(i * .57), 86 + 7 * np.sin(i * .57), 5.5 + (i % 3)) for i in range(11)], 0)
    body = P((-15, 98), (15, 98), (17, 84), (-17, 84)) | P((-17, 86), (17, 86), (20, 60), (22, 38), (-22, 38), (-20, 60)) | fur | limb([(-9, 82), (-14, 62)], 3)
    def arm(sd, a): r = np.radians(a); r2 = np.radians(a * 1.15 + 4); u = (sd * 15, 80); e = (u[0] + sd * 17 * np.sin(r), u[1] - 17 * np.cos(r)); w = (e[0] + sd * 14 * np.sin(r2), e[1] - 14 * np.cos(r2)); f = np.array((sd * np.sin(r2), -np.cos(r2))); n = np.array((-f[1], f[0])); H_ = np.any([limb([w, tuple(np.array(w) + f * (15 - abs(o) * .5) + n * o)], 1.9) for o in (-7.5, -2.7, 2.7, 7.5)], 0) | C(*(np.array(w) + f * 3), 4.6) | limb([w, tuple(np.array(w) + f * 5 - n * 7 * sd)], 1.6); return limb([u, e, w], 6), H_, w, u
    leg = lambda sd: limb([(sd * 8, 42), (sd * (legs + 1), 22), (sd * legs, 6)], 6.4) | P((sd * (legs - 5), 0), (sd * (legs + 13), 0), (sd * (legs + 11), 6), (sd * legs, 10), (sd * (legs - 6), 8))
    A, HA, w, u = arm(side, la); R, HR, _, _ = arm(-side, ra); LL, LR = leg(side), leg(-side); nz = blobs(L.m.shape, 5, 5, 2) * 3.5   # torn edge
    def gone(k, c, r):   # eaten from the outside in: everything farther from c than r is gone
        return k & (np.hypot(L.xx - (X + c[0]), L.yy - (G - c[1])) + nz < r) & (r > 0)
    f = lambda n, full: 1e3 if stage < n else full * (1 - bite) if stage == n else 0
    hand = gone(HA, w, f(1, 26)) ; Ak = gone(A, u, 1e3 if stage < 2 else 8 + 34 * (1 - bite) if stage == 2 else 8); Rl = gone(LR, (-side * 8, 42), 1e3 if stage < 3 else 7 + 44 * (1 - bite) if stage == 3 else 7)
    m = head | body | hand | Ak | R | HR | LL | Rl
    if stage >= 2 and (bite > .6 or stage > 2): m &= ~(np.hypot(L.xx - (X + side * 24), L.yy - (G - 77)) + nz < 8)
    if stage == 4: m = head | gone(m & ~head, (T, 100), 16 + 100 * (1 - bite))
    ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0)); c = m[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]; h, w_ = c.shape
    return np.asarray(Image.fromarray(c.astype(np.uint8) * 255).resize((max(1, round(w_ * z)), max(1, round(h * z))), Image.BILINEAR)) > 127, round((xs[0] - PAD - X) * z), round((ys[0] - PAD - G) * z)
def onground(sprite, x, y, ang, ln=1., wd=1., far=0.):   # a silhouette lying on the ground: soles at (x, y), head pointing to ang (degrees, 0 = right, 90 = away from us), ln, wd = stretch; far > 0 narrows it with distance -> mask HxW
    m, a, b = sprite; h, w = m.shape; e = np.array((np.cos(np.radians(ang)), -np.sin(np.radians(ang)))); n = np.array((-e[1], e[0])); dx, dy = XX - x, YY - y; u = dx * e[0] + dy * e[1]; v = (dx * n[0] + dy * n[1]) / np.maximum(.05, 1 - far * np.maximum(u, 0)); u = u / np.maximum(.05, 1 - far * np.maximum(u, 0)) if far else u
    r, c = np.round(-u / ln - b).astype(int), np.round(v / wd - a).astype(int); g = (r >= 0) & (r < h) & (c >= 0) & (c < w); o = np.zeros((H, W), bool); o[g] = m[r[g], c[g]]; return o
def darken(img, mask, a=.8, r=1.): return (img * (1 - a * (V.soft(mask, r) if r else mask)[..., None])).astype(np.uint8)   # lay a shadow on a finished picture
def seen(L): return L.m[PAD:PAD + H, PAD:PAD + W] > 0
def lay(img, L, li=1., under=0.):   # a wide Layer on a finished picture; li number or HxW; under = soft dark behind it
    q = seen(L)
    if under: img = darken(img, sh(q, -3, 4) & ~q, under, 2.)
    return np.where(q[..., None], compose([(L, 0, 0, li)]), img)
FACE = {}
def face(lid='wide', look=0, up_=0, iris=.7, brows='terrified', mouth='wide', turn=0, x=0, y=0, flip_=False):
    """Wren's face close up from his locked pieces, on the wide canvas: middle x 240 + x, chin about y 215 + y. lid calm half wide shut; brows calm uneasy terrified; mouth calm uneasy press wide half open (talking: 'half', 'open'); look = eyes -8..8, up_ = down; turn = head px"""
    key = (lid, round(look), round(up_), iris, brows, mouth, round(turn), flip_)
    if key not in FACE:
        head = [wren.f_head(), wren.f_eyes(lid, round(look), round(up_), iris), wren.f_brows(brows), (wren.f_talk if mouth in ('half', 'open') else wren.f_mouth)(mouth), wren.f_hat()]; o = wren.merge(*head)
        if turn: o = _turn(o, round(turn))
        if len(FACE) > 60: FACE.clear()
        FACE[key] = wren.merge(wren.f_back(), o, wren.f_body())
    o = lift(FACE[key], 109 + round(x), -36 + round(y)); return flip(o) if flip_ else o
def _turn(L, A, cx=131, r=80):
    x = np.arange(L.m.shape[1]) - PAD - cx; v = x.astype(float)
    for _ in range(12): v = x - A * np.clip(1 - (v / r) ** 2, 0, 1)
    i = np.clip(np.round(v + cx + PAD).astype(int), 0, L.m.shape[1] - 1); o = L.copy(); o.m, o.s, o.e = L.m[:, i], L.s[:, i], L.e[:, i]; return o
def fear(t, look=0, f=1., talk=None, turn=0, x=0, y=0, shut=-9.):   # his frightened face, alive: f 0 uneasy, .5 lips pressed, 1 open mouth and trembling; talk = c.mouth(i, t) while he speaks aloud; shut = second he blinks
    tr = f > .55; dx = round(1.2 * (f - .3) * np.sin(t * 37)) if tr else 0; br = round(np.sin(t * (2 + 3 * f)) * (.8 + .7 * f)); m = ('press', 'half', 'open')[talk] if talk is not None else 'uneasy' if f < .4 else 'press' if f < .7 else 'wide'
    return face('shut' if 0 <= t - shut < .12 else 'calm' if f < .4 else 'wide', look, 0, .94 - .28 * f, 'uneasy' if f < .5 else 'terrified', m, turn, x + dx, y + br)
def figures(*F, li=1.):   # [(x, y, d, pose, face, z)] -> one Layer of full-body Wrens
    L = Layer(); [put_wren(L, x, y, B.key(d, p), f, z, li) for x, y, d, p, f, z in F]; return L
def claw(x, y, s, ang, curl=.2, spread=1., arm=None, li=1.1, light=(-.6, -.7), d=1):   # his hand big in the picture, wrist at (x, y), fingers pointing to ang; arm = elbow (x, y) on the screen, drawn as sleeve and bare wrist
    L = Layer(); p = Wh.Pen(L, x, y, s, d, light, li)
    if arm:
        e = np.array(((arm[0] - x) / s * d, (y - arm[1]) / s)); u = e / np.hypot(*e); p.paint(p.limb([e, u * 34], (12, 9)), 'coat', .5, 7, .28, Wh._tex(L, 11, .05)); p.paint(p.limb([u * 40, (0, 0)], (6, 4.8)), 'pale', .52, 4)
    p.hand((0, 0), ang, curl, spread, 46, .56); return outline(L)
def lampshadow(sprite, x, y, z, flip_=False):   # one silhouette sprite z times as big on a wall -> mask HxW
    m, a, b = sprite; h, w = m.shape; q = np.asarray(Image.fromarray(m.astype(np.uint8) * 255).resize((max(1, round(w * z)), max(1, round(h * z))), Image.BILINEAR)) > 127; return S.stamp(np.zeros((H, W), bool), (q, round(a * z), round(b * z)), x, y, flip_)
go = lambda t, a, b: float(ease((t - a) / max(1e-6, b - a)))   # 0..1 between seconds a and b
if __name__ == '__main__':
    img = np.full((H, W, 3), (150, 140, 120), np.uint8); o = np.zeros((H, W), bool); L = Layer()
    [S.stamp(o, front(st, 60, 45), 50 + 95 * st, 150) for st in range(5)]; img[o] = (12, 14, 26)
    for i in range(5): p = limp(2 * i) if i > 1 else dead(B.STAND, 1, 1 + i); B.check(1, p); put_wren(L, 50 + 95 * i, 262, B.key(1, p), 'scared', .75)
    img = lay(img, L); g = np.full((H, W, 3), (150, 140, 120), np.uint8); g[onground(front(0, 60, 45), 60, 200, 8, 2.2, 1.)] = (12, 14, 26); g[onground(front(2, 60, 45), 420, 60, 215, 1.4, 1., .001)] = (12, 14, 26)
    Image.fromarray(up(np.vstack([img, g]), 2)).save(sys.argv[1])
    a = [front(s, 60, 45)[0].sum() for s in range(5)]; assert a == sorted(a, reverse=True) and len(set(a)) == 5, a; print('ok', a)
