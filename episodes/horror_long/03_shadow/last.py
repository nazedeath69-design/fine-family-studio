# Scenes 11 and 12: the last piece, what was hidden in it, and who pulls him out.
from floor import *
from floor import _head
from road import last_view, tear
import avenue as AV, street3 as ST
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '01_the_passenger'))
N = tall('newcomer')
HITS = dict(c11_last=[('close', .62)], c11_lift=[('peel', .06), ('peel', .34)], c11_horns=[('grow', .08), ('grow', .40)], c11_found=[('close', .45)], c12_feel=[('cloth', .60), ('grip', .74)], c12_girl=[('chime', .03)], c12_drag=[('drag', .08), ('boot', .16), ('drag', .30), ('boot', .38), ('drag', .52), ('boot', .60), ('drag', .74), ('boot', .82)], c12_fuse=[('lever', .52)], c12_scrap=[('dark', .36)])
def c11_last(t, T, c): u = t / T; return last_view(t, u, grab=1., look=7, brimx=26, tight=ease(np.clip((u - .45) / .3, 0, 1)), f=1.)
def c11_lift(t, T, c): u = t / T; l = .75 * go(t, .04 * T, .62 * T); return last_view(t, u, grab=1., look=7 if u < .7 else 3, brimx=26, tight=1., lift_=l, clawy=-26 * l, fade=.6 * go(t, .45 * T, T))
def piece(t, horn, sway=1., zoom=1., grip=1., x=250, y=250, bright=1., hatty=None, eye=0., li=1.):   # near: the head of the shadow hanging from his fingers; horns; the hat over it
    V.begin(); m = last_piece(x, y, 1.02 * zoom, .8, t * 1.6 * sway, horn, hs=1.35); img = floor(90, 60, t, li=1.15 * bright, reach=300, zoom=1.3, shade=V.soft(sh(m, 34, 10), 6.) * .55); img = darken(img, m, .985, .8); e = m & ~sh(m, 1, 1); img = np.where(e[..., None], np.minimum(255, img.astype(int) + 26), img).astype(np.uint8)
    if hatty is not None:   # the brim right over it, and under the brim only dark, and two wet points looking down
        L = Layer(); p = Wh.Pen(L, x + 34, hatty, 2.5, -1, (-.6, .5), 1.); Wh.hat(p, (0, 0), 14 + 3 * np.sin(t * .9), eye); img = lay(darken(img, sh(seen(L), 4, 18), .5, 7.), L, np.clip(1.1 - (XX - 60) / 500, .55, 1.05) * bright)
    top = y - 236 * zoom; C = claw(x + 58 * zoom + 4, top - 26 * zoom, 1.75, 222 + 3 * np.sin(t * 1.1), .42 + .35 * grip, .7, arm=(x + 330, top - 150), light=(-.7, .1)); return lay(darken(img, sh(seen(C), -6, 9) & ~seen(C), .4, 2.), C, bright)
def c11_horns(t, T, c): u = t / T; return V.grade(piece(t, float(np.clip((u - .08) / .80, 0, 1)), .7, .84, x=236, y=278))
def c11_brim(t, T, c): u = t / T; return V.grade(piece(t, 1., .5, .68, x=206, y=296, hatty=-60 + 126 * go(t, 0, .5 * T), eye=float(np.clip((u - .45) / .25, 0, 1))))
def c11_found(t, T, c): u = t / T; g = go(t, .30 * T, .5 * T); return V.grade(piece(t, 1., .35, .68, 1 + .25 * g, x=206, y=296 - 8 * g, hatty=66 - 8 * go(t, .6 * T, T), eye=1.))
class _C:   # the bench shot of The Passenger, with its own clock
    def __init__(s, T): s.T = T
    def on(s, i): return .1 * s.T
    def off(s, i): return .9 * s.T
    def word(s, i, n): return .3 * s.T
    def mouth(s, i, t): return 0
def bench(t, T): import counter_w; return counter_w.c10_it(t, T, _C(T))
@lru_cache(1)
def _snow(): n = blobs((H, W), 12, 30, 3) * .5 + blobs((H, W), 13, 6, 2) * .25; gy, gx = np.gradient(V.soft(n * 5, 1.5)); return np.clip(.62 + .20 * n - gx * .5 - gy * .5, .2, 1.1)
def c11_bench(t, T, c):   # the two of them in the snow; then only their shadows on it, and the two grow into one
    a = c.word(49, 5) - .15
    if t < a: return bench(t, a)
    q = t - a; V.begin(); g = ease(np.clip(q / (.62 * (T - a)), 0, 1)); l = np.clip(1.15 - np.hypot((XX - 240) / 330, (YY - 300) / 330), .12, 1.) * _snow(); m = lampshadow(front(0, 20, 20, 9, z=1.5), 168 + 46 * g, 296, 1.) | lampshadow(_elsie(), 336 - 84 * g, 306, 2.15); k = V.soft(m, 1.1) * .9; x = l * (1 - k) + .06
    v = np.floor(x * 14 + BAYER * .9) / 14; img = (v[..., None] * np.array((206, 214, 222)) + (1 - v[..., None]) * np.array((10, 18, 34))).clip(0, 255).astype(np.uint8); r = np.random.default_rng(6)
    for i in range(46): fx, fy = (r.uniform(0, W) + 9 * np.sin(t + i)) % W, (r.uniform(0, H) + t * r.uniform(24, 50)) % H; img[int(fy), int(fx)] = (232, 238, 246)
    return V.grade(img)
@lru_cache(1)
def _elsie():   # her shadow: narrow, two branching horns
    o = np.zeros((130, 90), bool); y, x = np.mgrid[0:130, 0:90]; o |= (np.abs(x - 45) < 12 + (y - 60).clip(0) * .12) & (y > 58); o |= np.hypot((x - 45) / 9, (y - 50) / 11) < 1; h = horns(1., 240, 130, .62); return o | np.pad(h[75:131, 195:285], ((0, 74), (0, 0)))[:130], -45, -129
# ---- scene 12
def dark_ground(t): return floor(-150, 30, t, li=.95, amb=.30, reach=240, zoom=1.15)
def reach_(t, T, u, seen_, pr, x):   # his good hand, away from the light; seen_ 0..1 = how far she has become visible round it
    img = dark_ground(t); V.begin(); hx, hy = x + 1.3 * np.sin(t * 2.3), 150 + 1.5 * np.sin(t * 1.7)
    if pr > 0:
        h, ins, w = ST.sleeve_field(hx + 62, hy, pr); r = np.hypot(XX - hx - 92, (YY - hy) * .8); img = ST.unseen(img, h, ins, w, r, min(1, .35 + pr), 30 + 92 * pr, t)
        if seen_ > 0:   # teal, quilted
            gy, gx = np.gradient(h); q = np.abs(((YY - hy + 7 * np.sin(XX * .05)) % 27) - 13.5) > 11.8; b = np.clip(.42 - gx * .16 - gy * .20 - .20 * q + .10 * np.clip(1 - np.abs(w), 0, 1), .08, .95); v = np.floor(b * 8 + (BAYER - .5) * .6).clip(0, 7).astype(int); cu = (YY - hy > 66); col = np.where(cu[..., None], RAMP[MATS['plum'], v], RAMP[MATS['metal'], v]); col = np.where((np.abs(w) > .95)[..., None], (6, 9, 16), col)
            k = (ins > .3) & (r < 24 + 330 * ease(seen_)); img = np.where(k[..., None], col, img).astype(np.uint8); e = k & (r > 14 + 330 * ease(seen_)); img = np.where((e & (BAYER < .5))[..., None], (190, 226, 250), img).astype(np.uint8)
    cu = round(6 * (.10 + .75 * pr)) / 6; hd = ST.hand(round(4 * np.sin(t * .9)), .86, ('flat', 'pinch', cu), ((-34, 6), (-90, 26), (-250, 100))); q = ST.mv(hd, hx - 240, hy - 135); img = darken(img, sh(seen(q), 4, 7) & ~seen(q), .4, 2.); return lay(img, q, np.clip(1.05 - (XX - 60) / 700, .62, 1.05))
def c12_feel(t, T, c):
    u = t / T; hit = .60; x = 40 + 188 * (.45 * go(t, 0, .24 * T) + .55 * go(t, .32 * T, hit * T)); return V.grade(reach_(t, T, u, 0., .45 * go(t, hit * T, (hit + .03) * T) + .55 * go(t, .74 * T, .82 * T), x))
nc = lambda f, *a: lift(getattr(N, f)(*a), 142, -78)
def her(t, eyes='open', dx=0, dy=0, mouth='smirk', y=0, li=1., brow=0):
    b = round(.5 + .5 * np.sin(t * 1.6)); return [(nc('c_back'), 0, y + b, li), (nc('c_body'), 0, y, li), (nc('c_head'), 0, y + b, li), (nc('c_eyes', eyes, dx, dy), 0, y + b, li), (nc('c_brows', brow), 0, y + b, li), (nc('c_mouth', mouth), 0, y + b, li), (nc('c_glasses'), 0, y + b, li), (nc('c_hair'), 0, y + b, li)]
@lru_cache(1)
def _behind(): V.begin(); a = V.grade(AV.view((0, 1.6, 6., 140, 260.), 0., [(-1., 1.2, 9., .7)], None, amb=.34)); return np.asarray(Image.fromarray(a).filter(ImageFilter.GaussianBlur(3)))
def c12_girl(t, T, c):
    cut_ = min(.36 * T, c.on(51) + .9)
    if t < cut_: return V.grade(reach_(t, T, t / T, float(np.clip((t - .25) / (cut_ * .7), 0, 1)), 1., 228))
    q = t - cut_; talk = c.on(52) <= t <= c.off(52); m = ('smirk', 'small', 'small')[c.mouth(52, t)] if talk else 'smile' if t < c.on(52) - .5 else 'smirk'; bl = (t % 3.1) > 3.0; look = (0, 1) if t < c.on(52) - .6 else (-4, 2); img = _behind().copy(); V.begin(); a = float(np.clip(q / .5, 0, 1)); L = her(t, 'half' if bl else 'open', *look, m, 0, .84); full = compose(L, img) if False else None
    out = img
    for l, x, y, li in L: out = lay(out, ST.mv(l, x, y) if y or x else l, li)
    if a < 1: k = (out != img).any(2); e = k & ~(sh(k, 1, 0) & sh(k, -1, 0) & sh(k, 0, 1)); out = (img + (out.astype(float) - img) * a).astype(np.uint8); out = np.where((e & (BAYER < 1 - a))[..., None], (180, 214, 240), out).astype(np.uint8)
    lit_ = np.clip(1 - np.hypot((XX - 250) / 170, (YY - 262) / 130), 0, 1)[..., None] * np.array((16, 34, 52)) * (.9 + .1 * np.sin(t * 9)); return V.grade(np.clip(out + lit_, 0, 255).astype(np.uint8))   # her phone lights her from below
def c12_drag(t, T, c):   # backwards, out of the light; the hat looks straight through her
    u = t / T; V.begin(); jerk = sum(go(t, p * T, (p + .13) * T) for p in (.06, .28, .50, .72)); x = 190 + 27 * jerk; s_ = jerk % 1; on = 1.; img = AV.view((0., 1.5, 0., 104, 300.), t, [(-1.6, .8, 4.2, 1.5)], None, amb=.30); lx, ly, _ = AV.proj((0., 1.5, 0., 104, 300.), -1.6, .22, 4.2)
    L = Layer(); hx, hy = 96 + 10 * np.sin(t * .8), 40 + 5 * np.sin(t * 1.3); d = 1 if np.sin(u * 7.) > -.2 else -1; Wh.crawl(L, hx, 216, .74, 0., 1., .35, 0., round(10 * np.sin(u * 7)), d, (.4, -.6), 1.0, 1.); img = lay(darken(img, sh(seen(L), -6, 5) & ~seen(L), .4, 3.), L, lit(int(lx), int(ly), 260, .40, 1.05)); img = handlamp(img, int(lx), int(ly), 1., t)
    G = lift(N.standing(), round(x + 100 + 9 * s_) - 135, -140 + (2 if .2 < s_ < .7 else 0)); G.m[(G.yy > 216) & (G.xx > x + 100 + 30)] = 0; W_ = lying(round(x), 216, 1., 1); W2 = flip(W_) if False else W_; img = V.contact(img, x, 232, 78, 6); img = lay(img, G, np.clip(1.0 - (XX - 240) / 700, .72, 1.0)); return V.grade(lay(img, W2, np.clip(1.05 - (XX - 160) / 330, .42, 1.05)))
def c12_fuse(t, T, c):   # the woman behind the black window: one lever, the whole street
    u = t / T; V.begin(); L = Layer(); r = np.random.default_rng(3); L.put(L.m == 0, 'wood', np.clip(.24 + .05 * streaks(L.m.shape, 4), 0, 1)); k = L.rect(150, 26, 180, 200); L.put(k, 'metal', np.clip(.36 + .05 * blobs(L.m.shape, 4, 9, 2), 0, 1)); L.add(k & ~sh(k, 3, 3), .2); L.add(k & ~sh(k, -3, -3), -.16); [L.put(L.ell(x, y, 4, 4), 'metal', .6) for x in (162, 318) for y in (38, 214)]
    for i in range(4): L.put(L.rect(172 + 38 * i, 172, 24, 36), 'white', .6); L.put(L.rect(176 + 38 * i, 180, 16, 20), 'glow', .55 if u < .52 else .12)
    a = -1.05 + 2.1 * float(np.clip((u - .44) / .08, 0, 1)) - .10 * go(t, .1 * T, .4 * T) * (u < .44); s_ = L.rect(214, 52, 52, 104); L.put(s_, 'near', .2); px, py = 240, 104; ex, ey = px, py + 62 * np.sin(a); L.put(L.line([(px - 16, py), (ex - 16, ey)], 8), 'metal', .66); L.put(L.line([(px + 16, py), (ex + 16, ey)], 8), 'metal', .66); q = L.rect(ex - 30, ey - 7, 60, 14); L.put(q, 'red', .5); L.add(q & ~sh(q, 0, 3), .25)
    img = compose([(L, 0, 0, 1.)]); f = np.clip(1.2 - np.hypot((XX - 90) / 330, (YY - 60) / 240), .10, 1.1) * (1 if u < .52 else .32); img = (img * f[..., None] * np.array((1.05, .92, .78) if u < .52 else (.7, .9, 1.3))).clip(0, 255).astype(np.uint8)
    h = ST.hand(120, .86, ('flat', 'fist', 1.), ((-30, 6), (30, 60), (110, 190)), 1); h.m[h.m == MATS['red']] = MATS['plum']; h.m[(h.m == MATS['white']) | (h.m == MATS['paper'])] = MATS['plum']; g = go(t, 0, .20 * T); return V.grade(lay(img, ST.mv(h, ex - 240 + 26 + 60 * (1 - g), ey - 135 + 52 + 110 * (1 - g)), .82 if u < .52 else .34))
def c12_scrap(t, T, c):   # the last second of the lamp: what he holds
    u = t / T; b = 1. if u < .30 else .45 if u < .33 else .9 if u < .36 else 0.
    if not b: return np.full((H, W, 3), (3, 4, 9), np.uint8)
    V.begin(); img = floor(120, 80, t, li=1.1 * b, reach=230, zoom=1.3); L = np.zeros((H, W), bool); w = 3 * np.sin(t * 5); q = Layer(); L = q.poly([(214, 96), (246, 92), (258 + w, 140), (238 + w, 156), (228 + w, 146), (206 + w, 164), (200 + w, 128)])[PAD:PAD + H, PAD:PAD + W] | sh(horns(1., 240, 150, .8), -4, -16) & (XX > 236)
    img = darken(darken(img, sh(L, 26, 14), .45, 4.), L, .985, .7); C = claw(312, 66, 2.1, 196, .72, .35, arm=(540, -70), light=(-.7, .1)); return V.grade(lay(darken(img, sh(seen(C), -6, 9) & ~seen(C), .4, 2.), C, b))
