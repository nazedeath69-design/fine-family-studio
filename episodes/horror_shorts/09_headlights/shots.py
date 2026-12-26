# The shots of Whistler Part 3; light, road and cars come from car.py
from car import *
TWIST = .80                # switch: they turn it
HIT = .42                  # slam: Wren's hand has it
import chase as C, wren
ROW = [(-1.35, 4.6, 0), (-1.35, 8.2, 1), (-1.35, 12.6, 2), (-1.35, 18., 3), (-1.35, 25., 0)]      # the line of empty cars at the side of the road
def lights(t, T):   # an empty car; its lights come on, and it rolls
    u = t / T; f = .45 + .55 * go(t, 0, .30); z = 5. - 1.05 * go(u, .02, .98); img = car(road(t, light=beams(C0, [(-.75, z, f)])), -.75, z, on=f, t=t); return back_(leaf(img, t), t, x=214, rim=f)
def long(t, T):   # he has the light in his back: his shadow, all the way down the road
    u = t / T; g = go(u, .02, .92); img = road(t, back=1., shade=R.mine(C0, 0., zl=2.6 + 19 * g ** 2, t=t)); return back_(leaf(img, t), t, x=135, drop=26, dim=.62)
def rule(t, T):   # he listens. Nothing
    u = t / T; a = go(u, .42, .52); z, zy = (1.2, -10) if u < .47 else (1.42, -62); return R._face(t, T, -6 * (1 - a) + 8 * a, .45 + .5 * a, z, bg=A.blur(road(t, back=.5)), zy=zy, wet=False, turn=-5 * (1 - a) + 13 * a)
class _Z:   # draws everything k times as big, (ox, oy) in the top left corner
    def __init__(s, im, k, ox, oy): s.d, s.k, s.o = ImageDraw.Draw(im), k, np.array((ox, oy))
    def _p(s, P): return [tuple((np.array(p, float) - s.o) * s.k) for p in (P if np.ndim(P[0]) else [P[:2], P[2:]])]
    def __getattr__(s, n): return lambda P, **a: getattr(s.d, n)(s._p(P), **({**a, 'width': round(a['width'] * s.k)} if 'width' in a else a))
def belt(t, T): return inside(t, T, 2.1, 142, 118, True)   # close: it pulls tight around a chest that isn't there, and breathes
def inside(t, T, z=1., ox=0, oy=0, tight=False):   # through the windscreen: two seats, a wheel that turns, and a fastened belt
    u = t / T; b = go(u, BELT, BELT + .07) if tight else 0.; br = b * (.5 + .5 * np.sin(t * 2.6)); img = np.zeros((H, W, 3), np.float32); img[:] = (10, 15, 23); v = np.clip(1.15 - np.hypot((XX - 135) / 190, (YY - 200) / 190), 0, 1); im = Image.fromarray(img.astype(np.uint8)); d = _Z(im, z, ox, oy); P = lambda c, *p: d.polygon(p, fill=c); E = lambda c, x, y, a, b_: d.ellipse([x - a, y - b_, x + a, y + b_], fill=c)
    P((26, 40, 50), (0, 90), (270, 90), (270, 330), (0, 330)); P((16, 26, 34), (96, 104), (174, 104), (170, 150), (100, 150))
    for x in (76, 206):   # the seats
        P((62, 40, 36), (x - 46, 318), (x + 46, 318), (x + 40, 172), (x + 30, 160), (x - 30, 160), (x - 40, 172)); P((84, 54, 46), (x - 38, 312), (x + 38, 312), (x + 33, 176), (x + 25, 166), (x - 25, 166), (x - 33, 176))
        for i in (-18, 0, 18): d.line([(x + i, 308), (x + i * .9, 178)], fill=(62, 40, 36), width=2)
        P((62, 40, 36), (x - 20, 156), (x + 20, 156), (x + 17, 124), (x - 17, 124)); P((84, 54, 46), (x - 16, 152), (x + 16, 152), (x + 14, 128), (x - 14, 128)); d.line([(x - 9, 156), (x - 9, 164)], fill=(120, 126, 130), width=2); d.line([(x + 9, 156), (x + 9, 164)], fill=(120, 126, 130), width=2)
    x = 206; q = np.linspace(0, 1, 24); bulge = (4 + 20 * b + 4 * br) * np.sin(np.pi * q); p = [(x + 42 - 74 * k - .3 * e, 160 + 128 * k + e) for k, e in zip(q, -bulge * .55)]; d.line(p, fill=(18, 20, 24), width=11); d.line(p, fill=(150, 156, 152), width=7); d.line([(a, c - 2) for a, c in p], fill=(196, 200, 190), width=1)   # over the chest that isn't there
    bulge = (3 + 9 * b + 2 * br) * np.sin(np.pi * q); p = [(x - 34 + 76 * k, 290 - 2 * k - e) for k, e in zip(q, bulge)]; d.line(p, fill=(18, 20, 24), width=11); d.line(p, fill=(150, 156, 152), width=7); d.rectangle([x - 42, 280, x - 28, 298], fill=(176, 36, 30)); d.rectangle([x - 40, 282, x - 30, 286], fill=(226, 90, 70))
    P((20, 26, 32), (0, 330), (0, 306), (60, 296), (210, 296), (270, 306), (270, 330)); w = 206; d.ellipse([w - 40, 262, w + 40, 338], outline=(12, 14, 18), width=9); d.ellipse([w - 38, 264, w + 38, 336], outline=(70, 78, 84), width=2); a = np.radians(5 + 48 * go(u, .06, .34) - 80 * go(u, .42, .70) + 40 * go(u, .76, .97)); d.line([(w - 34 * np.cos(a), 300 - 34 * np.sin(a)), (w + 34 * np.cos(a), 300 + 34 * np.sin(a))], fill=(40, 46, 52), width=8); E((52, 60, 66), w, 300, 10, 10)
    # the wheel turns: nobody is there
    P((40, 70, 78), (0, 480), (0, 330), (270, 330), (270, 480)); P((58, 98, 104), (0, 330), (270, 330), (270, 342), (0, 342)); [d.line([(135 + k * 30, 342), (135 + k * 46, 480)], fill=(32, 56, 64), width=2) for k in (-2, 2)]; P((40, 70, 78), (0, 90), (270, 90), (270, 0), (0, 0)); P((74, 116, 120), (0, 80), (270, 80), (270, 92), (0, 92)); P((40, 70, 78), (0, 90), (16, 90), (4, 330), (0, 330)); P((40, 70, 78), (270, 90), (254, 90), (266, 330), (270, 330))
    img = np.array(im).astype(np.float32); L = np.floor((.52 + .95 * v) * 8 + BAYER * .8) / 8; g = (np.abs(XX - 60 - (330 - YY) * .32 - 40 * u) < 16) & (YY > 92) & (YY < 330) & (not tight); img = img * L[..., None]; img[g] = img[g] * .86 + np.array((150, 176, 190)) * .10   # a slow reflection over the glass
    if not tight and u > .34: k = (u - .34) / .66; M = np.zeros((H, W), bool); S.stamp(M, S.whistler(1.02, round(k * 40) / 8 % 8, lean=34., head=8), round(-150 + 470 * k), 500); M &= (YY > 92) & (YY < 330); img[M] *= .30   # over the empty seats, for a moment: a hat
    return np.clip(img, 0, 255).astype(np.uint8)
def row(t, T):   # one after the other, down the whole line
    u = t / T; f = [1.] + [flare(u, a, .03) for a in (.16, .34, .46, .56)]; cs = [(x, z, a) for (x, z, _), a in zip(ROW, f)]; img = road(t, light=beams(C0, cs))
    for (x, z, k), a in list(zip(ROW, f))[::-1]: img = car(img, x, z, on=a, kind=k, t=t)
    return back_(leaf(img, t), t, x=206, rim=.6 + .4 * f[-1])
def longer(t, T):   # every light one step longer
    u = t / T; n = sum(go(u, a, a + .06) for a in (.12, .30, .48, .66)); img = road(t, back=.6 + .1 * n, shade=R.mine(C0, 0., zl=3.2 + 1.1 * n ** 2, t=t)); return back_(leaf(img, t), t, x=135, drop=26, dim=.62)
@lru_cache(64)
def _front(spread, curl):   # the Whistler from the front, only for shadows on the road: hat far too wide, thin, arms down to the ground. Row 0 = feet
    q = 3; w, h = 300, 330; im = Image.new('L', (w * q, h * q)); d0 = ImageDraw.Draw(im)
    class D:
        def polygon(_, P, fill): d0.polygon([((150 + x) * q, (h - y) * q) for x, y in P], fill=fill)
        def ellipse(_, b, fill): d0.ellipse([(150 + b[0]) * q, (h - b[3]) * q, (150 + b[2]) * q, (h - b[1]) * q], fill=fill)
    d = D(); d.polygon([(-20, 196), (20, 196), (22, 120), (15, 96), (9, 112), (3, 88), (-4, 110), (-11, 92), (-20, 116)], 255)
    for x in (-1, 1): S._limb(d, [(x * 9, 122), (x * 13, 62), (x * 9, 4)], (8, 6, 4)); S._limb(d, [(x * 9, 4), (x * 20, 2)], (4, 2.5)); wr = np.array((x * (34 + 46 * spread), 78 + 6 * spread)); el = np.array((x * (40 + 14 * spread), 138.)); S._limb(d, [(x * 18, 190), el, wr], (8, 5.5, 4)); v = wr - el; S._hand(d, wr, np.degrees(np.arctan2(v[1], v[0])), curl, 1.1, 46)
    S._limb(d, [(-20, 190), (20, 190)], (9, 9)); S._limb(d, [(0, 190), (3, 222)], (7, 6)); d.ellipse((-10, 214, 16, 252), 255); t = [(-66, 236), (-50, 243), (-26, 250), (30, 252), (54, 246), (74, 236), (66, 235), (58, 239), (48, 234), (36, 241), (-30, 240), (-40, 234), (-50, 238), (-58, 232)]; d.polygon(t, 255); d.polygon([(-21, 248), (-17, 276), (-6, 284), (5, 279), (16, 286), (24, 274), (27, 249)], 255)
    return np.array(im.resize((w, h), Image.BOX))[::-1][:290] > 110
def _him(cam, z0, zl, w=3.2, x0=0., spread=0., curl=0.):   # he stands on the road where Wren's shadow ends
    m = _front(round(spread * 12) / 12, round(curl * 10) / 10); X, Z = R.ground(*cam.key()); k = (Z - z0) / zl; i = np.floor(np.clip(k, 0, 2) ** .55 * m.shape[0]).astype(int); j = np.floor((X - x0) / w * m.shape[1] + m.shape[1] / 2).astype(int); q = (k >= 0) & (i < m.shape[0]) & (j >= 0) & (j < m.shape[1]) & (YY > cam.hor + 1); o = np.zeros((H, W), bool); o[q] = m[i[q], j[q]]; return o
def waiting(t, T):   # at the far end of it, a hat; he comes a step nearer, and his arms open
    u = t / T; cam = Cam(120, 2.6); k = go(u, WAIT - .06, WAIT + .10); q = go(u, WAIT + .16, .97); m = R.mine(cam, 0., 1.35, 4.2, t=t); m = m | _him(cam, 6.6 - 1.2 * q, 1. + 8.5 * k, 3.6, 0., q) if k > .02 else m; return back_(leaf(road(t, cam, back=1., shade=m), t), t, x=135, drop=34, dim=.6)
def thought(t, T):   # his face, half in the light
    u = t / T; a = go(u, .55, .66); img = R._face(t, T, 4 - 11 * a, .6 + .4 * a, 1.42, bg=A.blur(road(t, back=.7)), wet=False, turn=5 - 13 * a); s = np.clip((XX - 150 + 30 * np.sin(YY / 60.)) / 60, 0, 1); return (img * (1 - .55 * np.floor(s * 5 + BAYER * .8) / 5)[..., None]).astype(np.uint8)
def run(t, T):   # back to the first car, straight into its light; behind him, at the end of his shadow, somebody comes along
    off = 5.2 * t; cam = Cam(C.HOR, C.EYE); m = R.mine(cam, .12, 1.95, 6.5, t=t) | _him(cam, 8.6 - .9 * t, 13., 4.2, .1, .5 + .5 * np.sin(t * 5), .1); img = C.street(t, off, [], m, wall=False, front=1.); return C.wren_(img, 146 + 3 * np.sin(t * 5), 446, 1.95, 200 + int(t * 11) % 6, 'scared', 1.05)
def _dash(on, grip, turn, t):   # the light switch on the dashboard, very close
    im = Image.new('RGB', (W, H), (24, 38, 44)); d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 96], fill=(20, 24, 30)); d.rectangle([0, 96, W, 112], fill=(74, 116, 120)); d.rectangle([0, 112, W, 480], fill=(40, 70, 78)); [d.line([(0, y + 6 * np.sin(y)), (W, y + 8 * np.sin(y * 1.7))], fill=(36, 62, 70)) for y in range(118, 480, 9)]; d.rectangle([34, 150, 236, 330], fill=(24, 26, 30)); d.rectangle([38, 154, 232, 326], fill=(46, 50, 56))
    c, y = 135, 236; d.ellipse([c - 62, y - 62, c + 62, y + 62], fill=(20, 22, 26)); d.ellipse([c - 56, y - 56, c + 56, y + 56], fill=(112, 118, 122)); d.ellipse([c - 48, y - 48, c + 48, y + 48], fill=(74, 80, 86)); a = np.radians(-90 + turn); v = np.array((np.cos(a), np.sin(a))); n = np.array((-v[1], v[0])); d.polygon([tuple(np.array((c, y)) + p) for p in (v * 46 + n * 9, v * 46 - n * 9, -v * 40 - n * 12, -v * 40 + n * 12)], fill=(150, 156, 158)); d.line([tuple(np.array((c, y)) + v * 20), tuple(np.array((c, y)) + v * 43)], fill=(255, 226, 150) if on > .5 else (90, 60, 40), width=4)
    d.text((62, 158), 'OFF', font=fnt(16, True), fill=(150, 156, 150)); d.text((178, 158), 'ON', font=fnt(16, True), fill=(255, 220, 130) if on > .5 else (110, 100, 84)); return np.array(im)
def switch(t, T):   # nobody is in the car: long fingers of shadow lie on the switch
    u = t / T; g = go(u, .05, TOUCH - .06); c = go(u, TOUCH - .06, TOUCH + .05); tw = 84 * go(u, TWIST, TWIST + .07); on = u < TWIST + .05; base = _dash(float(on), 0, 42 - tw, t).astype(np.float32); m = Image.new('L', (W, H)); d = ImageDraw.Draw(m); w = np.array((330 - 150 * g, 400 - 120 * g)); el = np.array((420., 520.)); S._limb(d, [el, w], (24, 13)); v = w - el
    q = Image.new('L', (W * 2, H * 2)); S._hand(ImageDraw.Draw(q), w, np.degrees(np.arctan2(v[1], v[0])) + 6, .05 + .75 * c + .07 * c * np.sin(t * 7), 1.15, 118); k = (np.array(m) > 0) | (np.array(q)[:H, :W] > 0); lit = (1. if on else .42) * np.clip(1.25 - np.hypot(XX - 105, YY - 215) / 260, .25, 1.1); L = np.floor(np.where(k, .10, lit) * 9 + BAYER * .8) / 9; return np.clip(base * L[..., None] * np.array((1.05, .98, .82)), 0, 255).astype(np.uint8)
@lru_cache(1)
def _palm(): return wren.hand_hook()
def slam(t, T):   # Wren's own hand, and the switch goes round to OFF
    u = t / T; g = go(u, 0, HIT); q = go(u, HIT, HIT + .10); on = u < HIT + .08; img = _dash(float(on), 0, 42 - 84 * q, t).astype(np.float32) * np.array((1.05, .98, .82), np.float32) * np.clip(1.25 - np.hypot(XX - 105, YY - 215) / 260, .25, 1.1)[..., None] * (1. if on else .30); L = _palm(); dx, dy = int(-52 + 110 * (1 - g) - 16 * q), int(62 - 70 * (1 - g) + 10 * q); m, sh_, e = (np.zeros((H, W), a.dtype) for a in (L.m, L.s, L.e))
    ys = np.arange(H) - dy + PAD; xs = np.arange(W) - dx + PAD; ok = (ys >= 0) & (ys < L.m.shape[0]); m[ok] = L.m[ys[ok]][:, np.clip(xs, 0, L.m.shape[1] - 1)]; sh_[ok] = L.s[ys[ok]][:, np.clip(xs, 0, L.m.shape[1] - 1)]; k = m > 0; img[k] = RAMP[m, np.clip(np.floor(sh_ * (.95 if on else .45) * 8 + (BAYER - .5) * .3), 0, 7).astype(np.uint8)][k]; return np.clip(img, 0, 255).astype(np.uint8)
def needs(t, T):   # no light: nobody. Light: there he is, and the brighter it gets, the blacker he is
    u = t / T; p = .06 + .74 * go(u, .10, .15) - .74 * go(u, .43, .47) + .90 * go(u, .64, .70); cam = Cam(120, 2.6); q = go(u, .60, .95); m = R.mine(cam, 0., 1.35, 4.2, t=t) | _him(cam, 5.4 - .9 * q, 9.5, 3.6 + .6 * q, 0., 1., .5 * q); return back_(road(t, cam, back=p, shade=m if p > .16 else None), t, x=135, drop=34, dim=.35 + .28 * p, rim=p)
def off(t, T):   # he runs; behind him all the lights go out, one car after the other
    u = t / T; off_ = 5.2 * t; f = [1. - go(u, OFF + .07 * i, OFF + .07 * i + .03) for i in range(4)]; cam = Cam(C.HOR, C.EYE); cs = [(-1.2, 3.4 + 4. * i + off_ * .8, a) for i, a in enumerate(f)]; img = C.street(t, off_, [], None, wall=False, front=.16); b = beams(cam, cs); g = YY > C.HOR + 1; img[g] = np.clip(img[g] * (1 + 3.2 * np.floor(b * 8 + BAYER * .8)[g] / 8)[:, None], 0, 255).astype(np.uint8)
    for i, (x, z, a) in list(enumerate(cs))[::-1]: img = car(img, x, z, cam, on=a, kind=i % 4, dim=.42, t=t)
    return C.wren_(img, 160 + 3 * np.sin(t * 5), 446, 1.95, 200 + int(t * 11) % 6, 'scared', .55 + .35 * f[0])
# ---------------------------------------------------------------- the town
HOUSES = [(-52, 96, 118, 0), (52, 84, 156, 1), (142, 92, 128, 2), (240, 110, 168, 3)]                 # x, width, height, colour; the ground at y 330
WALL = [(46, 52, 62), (58, 48, 52), (44, 56, 58), (54, 52, 60)]
def _panes(x, w, h): return [(x + w * (.22 + .5 * i) - 11, 330 - h + 26 + 46 * j, 23, 30) for j in range(int((h - 50) // 46)) for i in range(2)]
@cached
def _town():
    im = Image.new('RGB', (W + 80, H), (0, 0, 0)); d = ImageDraw.Draw(im); r = np.random.default_rng(5)
    for x, w, h, c in HOUSES:
        x += 40; k = WALL[c]; top = 330 - h; d.rectangle([x, top, x + w, 330], fill=k); [d.line([(x, y), (x + w, y)], fill=tuple(int(v * .86) for v in k)) for y in range(top, 330, 5)]; d.polygon([(x - 7, top), (x + w + 7, top), (x + w * .5, top - 44)], fill=(26, 28, 38)); d.line([(x - 7, top), (x + w * .5, top - 44), (x + w + 7, top)], fill=(74, 88, 108), width=2); d.rectangle([x + w * .68, top - 46, x + w * .80, top - 14], fill=(30, 32, 42)); d.rectangle([x + w * .40, 288, x + w * .62, 330], fill=(22, 22, 28)); d.rectangle([x + w * .43, 292, x + w * .59, 330], fill=(40, 34, 36))
        for a, b, e, f in _panes(x, w, h):
            d.rectangle([a - 3, b - 3, a + e + 2, b + f + 3], fill=(86, 88, 92)); d.rectangle([a, b, a + e - 1, b + f], fill=(5, 5, 8))
            for i in range(5): yy = b + 2 + i * 6 + r.integers(0, 3); d.line([(a, yy), (a + e - 1, yy + r.integers(-2, 3))], fill=(16, 17, 22), width=2)
            for i in range(3): xx = a + r.integers(1, e - 1); d.line([(xx, b + f), (xx, b + f + r.integers(5, 15))], fill=(6, 6, 9), width=1 + int(r.integers(0, 2)))
    return np.array(im)
def paint_(img, x, y, w, h, a, lit=1.):   # a lit window that somebody paints black from inside, stroke by stroke; a = 0..1
    img = img.copy(); X, Y = (XX - x) / w, (YY - y) / h; k = (X >= 0) & (X < 1) & (Y >= 0) & (Y < 1); n = 7; s = np.clip(np.floor(Y * n), 0, n - 1); e = .035 * np.sin(YY * 1.7) + .03 * np.sin(YY * .6); p = np.where(s % 2 < 1, X, 1 - X) + e; done = p < (a * n - s) * 1.12; glow = np.array((250, 196, 96)) * (.72 + .28 * (1 - np.hypot(X - .5, Y - .55)))[..., None] * lit; ink_ = np.array((8, 8, 12)) + np.array((14, 15, 20)) * (np.sin(YY * 2.1 + s) > .4)[..., None]; img[k] = np.where(done[..., None], ink_, glow)[k].astype(np.uint8); return img
def town(t, T):   # every window is black. The last one is just being painted
    u = t / T; img = G.night(150, 300).copy().astype(np.float32) * .55; q = _town()[:, 40:40 + W]; m = q.any(2); img[m] = q[m]; img[330:] = np.array((22, 28, 36)) * (1 - .3 * ((YY[330:] - 330) / 150)[..., None]); img = np.clip(img, 0, 255).astype(np.uint8); a = go(u, BRUSH, .96); x, y, w, h = [p for p in _panes(*HOUSES[1][:3])][1]; x, y = int(x), int(y); img = paint_(img, x, y, w, h + 1, a); img[y + h // 2, x:x + w] = (86, 88, 92); li = 1 - a; img = bloom(img, x + w // 2, y + h // 2, 62, (255, 184, 84), .75 * li) if li > .03 else img
    e = np.clip(1 - np.abs(XX - x - 12) / (16 + (YY - 330) * .34), 0, 1) * (YY > 330) * np.clip(1.1 - (YY - 330) / 170, 0, 1); img = np.clip(img + (np.floor(e * 5 + BAYER * .9) / 5)[..., None] * np.array((64, 44, 18)) * li, 0, 255).astype(np.uint8); return back_(leaf(G.fog(img, t, .5, 250, 420, 6), t, 6), t, x=196, rim=.2 + .3 * li)
def know(t, T):   # close: the last strokes. Then two lights come on in the black glass
    u = t / T; img = np.zeros((H, W, 3), np.uint8); img[:] = WALL[1]; k = (YY % 14 < 1); img[k] = (46, 38, 42); img = (img * np.clip(1.1 - np.hypot((XX - 135) / 260, (YY - 210) / 300), .3, 1)[..., None]).astype(np.uint8); x, y, w, h = 48, 62, 174, 262; img[y - 12:y + h + 12, x - 12:x + w + 12] = (104, 106, 110); img[y - 12:y - 9, x - 12:x + w + 12] = (150, 152, 154); a = go(u, .0, .42); img = paint_(img, x, y, w, h, .42 + .62 * a)
    s = int(np.clip((.42 + .62 * a) * 7, 0, 6.99)); f = ((.42 + .62 * a) * 7) % 1; bx = x + w * (f if s % 2 < 1 else 1 - f); by = y + (s + .5) * h / 7
    if u < .40: b = (np.abs(XX - bx) < 5) & (np.abs(YY - by) < 21); img[b] = (52, 44, 40); b = (np.abs(XX - bx) < 14) & (np.abs(YY - by - 30) < 10) & (YY < y + h); img[b] = (30, 24, 24)   # the brush behind the glass, against the light
    img[y + h // 2 - 4:y + h // 2 + 4, x:x + w] = (104, 106, 110); img[y:y + h, x + w // 2 - 4:x + w // 2 + 4] = (104, 106, 110); [img.__setitem__((slice(y + h, y + h + 14 + 11 * (i * 7 % 4)), slice(x + 9 + i * 27, x + 12 + i * 27)), (8, 8, 12)) for i in range(7)]
    g = flare(u, BACK, .03)
    if g > 0:
        for q in (-34, 34): lx, ly = 135 + q, 238; e = np.hypot(XX - lx, YY - ly) < 9; img[e] = (img[e] * (1 - g) + np.array((255, 250, 226)) * g).astype(np.uint8); img = bloom(img, lx, ly, 74, (255, 232, 170), .8 * g)
        k = go(u, BACK + .06, BACK + .20); M = np.zeros((H, W), bool); S.stamp(M, S.whistler(1.02, round(k * 16) / 8 % 8, still=1. - .6 * (k < 1), lean=34., head=8, reach=(96, 170 - 20 * k), curl=round(.1 + .1 * np.sin(t * 3), 1)), -190 + 226 * k, 470); img = np.clip(img * (1 + .35 * g), 0, 255).astype(np.uint8); img[M] = (13, 13, 17)   # and across the wall, him
    img = back_(img, t, z=1.3, x=214, drop=20, dim=.62 + .15 * g, rim=.25 + .6 * g)   # Wren stands before it
    return img
